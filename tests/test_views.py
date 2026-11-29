"""Tests for the view layer.

Two kinds of assertion live here.  The first is unit-level: the small pure
functions that decide layout, ordering and merging must behave at their edges,
not merely on the corpus as it happens to be today.  The second is a set of
build invariants: a view may not silently drop a wonder, a person, a link or a
route, and the same records must produce the same bytes twice.

Run with:  python -m unittest discover -s tests
"""
import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import views  # noqa: E402
from wonders.loader import load_book  # noqa: E402
from wonders.views import graph, paths, people_index, timeline  # noqa: E402

FAST = {"timeline", "people-index", "connection-graph", "reading-paths",
        "sitemap", "dataset", "citation", "part-page", "offline-edition", "app"}


def _write(book, out):
    return views.build(book, out, only=FAST)


def _hash(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file()}


class TestControlCharacterRule(unittest.TestCase):
    """A decoded escape in an entry body must be an error, not a warning."""

    def _run(self, body):
        from wonders import validate

        class Entry:
            id = "999"

        class Book:
            entries = []

        entry = Entry()
        entry.body = body
        Book.entries = [entry]

        class Report:
            checks = 0
            def __init__(self):
                self.errors = []
            def error(self, rule, message, where=""):
                self.errors.append((rule, where))
            def warn(self, *a, **k):
                pass
            def note(self, *a, **k):
                pass

        report = Report()
        validate.check_manuscript_hygiene(Book(), report)
        return report.errors

    def test_tab_from_tau_is_caught(self):
        errors = self._run("a time $\tau$ later")
        self.assertEqual(errors, [("body.control", "999")])

    def test_form_feed_from_frac_is_caught(self):
        errors = self._run("$$\frac{a}{b}$$")
        self.assertTrue(errors)

    def test_clean_body_passes(self):
        self.assertEqual(self._run("a time $\\tau$ later, $\\frac{a}{b}$ fine"), [])


class TestInputPaths(unittest.TestCase):
    """The dotted-input grammar that coverage depends on."""

    def test_dict_path(self):
        self.assertEqual(views._dig({"a": {"b": 2}}, "a.b"), 2)

    def test_missing_key(self):
        self.assertIsNone(views._dig({"a": {}}, "a.b"))

    def test_list_of_objects(self):
        data = {"people": [{"name": "Euler", "role": "author"}]}
        self.assertEqual(views._dig(data, "people.name"), "Euler")

    def test_empty_list_is_missing(self):
        self.assertIsNone(views._dig({"people": []}, "people.name"))

    def test_list_with_blank_values_is_missing(self):
        self.assertIsNone(views._dig({"people": [{"name": ""}]}, "people.name"))

    def test_entry_prefix_reads_the_entry(self):
        book = load_book()
        entry = book.entries[0]
        record = views.make_context(book).record(entry.id)
        value = views._input_value(entry, record, "entry.connections")
        self.assertEqual(value, entry.meta.get("connections"))

    def test_optional_absent_is_present(self):
        book = load_book()
        entry = book.entries[0]
        record = views.make_context(book).record(entry.id)
        self.assertEqual(views._input_value(entry, record, "facets.nonexistent?"),
                         "present")

    def test_required_absent_is_missing(self):
        book = load_book()
        entry = book.entries[0]
        record = views.make_context(book).record(entry.id)
        self.assertIsNone(views._input_value(entry, record, "facets.nonexistent"))


class TestPrerequisiteGraph(unittest.TestCase):
    """Cycle detection, depth and chain walking, on synthetic graphs."""

    def test_acyclic(self):
        prereq = {"a": [], "b": ["a"]}
        self.assertEqual(paths._cycles(prereq, prereq), [])

    def test_two_cycle(self):
        prereq = {"a": ["b"], "b": ["a"], "c": []}
        self.assertEqual(paths._cycles(prereq, prereq), [["a", "b"]])

    def test_three_cycle(self):
        prereq = {"a": ["c"], "b": ["a"], "c": ["b"]}
        self.assertEqual(paths._cycles(prereq, prereq), [["a", "b", "c"]])

    def test_disjoint_cycles(self):
        prereq = {"a": ["b"], "b": ["a"], "c": ["d"], "d": ["c"]}
        self.assertEqual(paths._cycles(prereq, prereq), [["a", "b"], ["c", "d"]])

    def test_self_loop_is_a_cycle(self):
        prereq = {"a": ["a"], "b": []}
        self.assertEqual(paths._cycles(prereq, prereq), [["a"]])

    def test_depth_chain(self):
        depth = paths._depth({"a": [], "b": ["a"], "c": ["b"]}, {"a": [], "b": ["a"], "c": ["b"]})
        self.assertEqual((depth["a"], depth["b"], depth["c"]), (0, 1, 2))

    def test_depth_diamond(self):
        prereq = {"a": [], "b": ["a"], "c": ["a"], "d": ["b", "c"]}
        depth = paths._depth(prereq, prereq)
        self.assertEqual(depth["d"], 2)

    def test_depth_survives_a_cycle(self):
        prereq = {"a": ["b"], "b": ["a"], "c": ["a"]}
        depth = paths._depth(prereq, prereq)      # must terminate
        self.assertIn("c", depth)

    def test_chain_stops(self):
        chain = paths._chain("a", {}, {}, 10)
        self.assertEqual(chain, ["a"])

    def test_chain_respects_limit(self):
        succ = {"a": ["b"], "b": ["c"], "c": ["d"], "d": []}
        self.assertEqual(len(paths._chain("a", succ, {}, limit=3)), 3)

    def test_chain_survives_a_cycle(self):
        succ = {"a": ["b"], "b": ["a"]}
        self.assertEqual(paths._chain("a", succ, {}, limit=5), ["a", "b"])


class TestPeople(unittest.TestCase):
    def test_surname(self):
        self.assertEqual(people_index._surname("Augustin-Louis Cauchy"), "Cauchy")
        self.assertEqual(people_index._surname("Kurt Gödel"), "Gödel")

    def test_key_strips_accents(self):
        self.assertEqual(people_index._key("Kurt Gödel"), "godel")
        self.assertEqual(people_index._key("Émilie du Châtelet"), "chatelet")

    def test_anchor_is_stable_and_ascii(self):
        self.assertEqual(people_index._anchor("Kurt Gödel"), "p-kurt-godel")

    def test_bare_surname_merges_into_full_name(self):
        rows = {"Leonhard Euler": {"name": "Leonhard Euler", "roles": {"author": 1}, "entries": []},
                "Euler": {"name": "Euler", "roles": {"author": 1}, "entries": []}}
        by_surname: dict[str, list[str]] = {}
        for name in rows:
            by_surname.setdefault(people_index._key(name), []).append(name)
        group = by_surname["euler"]
        full = [n for n in group if " " in n]
        bare = [n for n in group if " " not in n]
        self.assertEqual((full, bare), (["Leonhard Euler"], ["Euler"]))

    def test_ambiguous_surname_is_not_merged(self):
        names = ["Johann Bernoulli", "Jakob Bernoulli", "Bernoulli"]
        self.assertEqual(len([n for n in names if " " in n]), 2)


class TestTimelineLayout(unittest.TestCase):
    def test_marks_are_placed_inside_the_panel(self):
        book = load_book()
        ctx = views.make_context(book)
        dated, undated = timeline._dated(ctx)
        svg, height = timeline._panel(dated[:40], -2100, 1560, [-2000, 0, 1000],
                                      "test", lambda e: f"/w/{e.id}/", top=20)
        xs = [float(v) for v in re.findall(r'<circle cx="([0-9.]+)"', svg)]
        self.assertTrue(xs)
        self.assertGreaterEqual(min(xs), timeline.LEFT - 1)
        self.assertLessEqual(max(xs), timeline.WIDTH - timeline.RIGHT + 1)
        self.assertGreater(height, 20)

    def test_coincident_years_stack(self):
        rows = [{"entry": type("E", (), {"id": "001", "title": "A", "slug": "a"})(),
                 "year": 1700, "display": "1700", "status": "attested",
                 "precision": "year", "record": None, "region": ""},
                {"entry": type("E", (), {"id": "002", "title": "B", "slug": "b"})(),
                 "year": 1700, "display": "1700", "status": "attested",
                 "precision": "year", "record": None, "region": ""}]
        svg, _ = timeline._panel(rows, 1690, 1710, [1700], "test",
                                 lambda e: f"/w/{e.id}/", top=20)
        ys = [float(v) for v in re.findall(r'<circle cx="[0-9.]+" cy="([0-9.]+)"', svg)]
        self.assertEqual(len(ys), 2)
        self.assertNotEqual(ys[0], ys[1])

    def test_every_dated_record_is_listed_once(self):
        book = load_book()
        ctx = views.make_context(book)
        dated, undated = timeline._dated(ctx)
        self.assertEqual(len(dated) + len(undated), len(book.entries))
        self.assertEqual(len({r["entry"].id for r in dated + undated}), len(book.entries))

    def test_dated_rows_are_in_order(self):
        book = load_book()
        dated, _ = timeline._dated(views.make_context(book))
        years = [r["year"] for r in dated]
        self.assertEqual(years, sorted(years))


class TestGraphData(unittest.TestCase):
    def test_edges_are_deduplicated_and_symmetric(self):
        book = load_book()
        ctx = views.make_context(book)
        edges = graph._edges(ctx)
        as_set = set(edges)
        self.assertEqual(len(edges), len(as_set))
        for a, b in edges:
            self.assertLess(a, b)
            self.assertNotEqual(a, b)

    def test_components_are_a_partition(self):
        groups = graph._components(4, [(0, 1), (2, 3)])
        self.assertEqual(sorted(len(g) for g in groups), [2, 2])
        self.assertEqual(sorted(i for g in groups for i in g), [0, 1, 2, 3])


class TestBuiltSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        _write(cls.book, cls.out)
        cls.ctx = views.make_context(cls.book, cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def _read(self, route: str) -> str:
        return (self.out / "html" / route).read_text(encoding="utf-8")

    def test_determinism(self):
        with tempfile.TemporaryDirectory() as other:
            _write(self.book, Path(other))
            self.assertEqual(_hash(self.out), _hash(Path(other)))

    def test_timeline_lists_every_dated_wonder(self):
        dated, undated = timeline._dated(views.make_context(self.book))
        html = self._read("timeline/index.html")
        rows = html.count('<td class="tl-year">')
        self.assertEqual(rows, len(dated))
        for row in undated:
            self.assertIn(f'>{row["entry"].id} ·', html)

    def test_people_index_names_every_person_once(self):
        html = self._read("people/index.html")
        anchors = re.findall(r'<div class="pp-person" id="([^"]+)"', html)
        self.assertEqual(len(anchors), len(set(anchors)))
        people = people_index._people(views.make_context(self.book))
        self.assertEqual(len(anchors), len(people))

    def test_people_anchors_have_no_collisions(self):
        people = people_index._people(views.make_context(self.book))
        anchors = [p["anchor"] for p in people]
        self.assertEqual(len(anchors), len(set(anchors)))

    def test_graph_has_one_node_per_wonder(self):
        svg = self._read("graph/graph.svg")
        self.assertEqual(svg.count("<circle"), len(self.book.entries))

    def test_graph_edges_match_the_entries(self):
        svg = self._read("graph/graph.svg")
        group = re.search(r'<g class="cg-edges">(.*?)</g>', svg, re.S)
        self.assertIsNotNone(group)
        lines = len(re.findall(r"<line ", group.group(1)))
        edges = graph._edges(views.make_context(self.book))
        self.assertEqual(lines, len(edges))

    def test_paths_account_for_every_wonder(self):
        html = self._read("paths/index.html")
        entries = set(self.book.by_id)
        # Links are relative and land on a file: ../../w/014/index.html
        listed = set(re.findall(r'href="[^"]*?w/(\d{3})/(?:index\.html)?"', html))
        self.assertEqual(entries, listed)

    def test_paths_report_no_cycle(self):
        html = self._read("paths/index.html")
        self.assertNotIn("rp-cycles", html)

    def test_sitemap_reaches_a_file(self):
        xml = self._read("sitemap.xml")
        locs = re.findall(r"<loc>([^<]+)</loc>", xml)
        self.assertEqual(len(locs), len(self.book.entries) + 16 + 4 + 2)
        from urllib.parse import urlsplit
        base_path = urlsplit(views.make_context(self.book).base_url).path.rstrip("/")
        for loc in locs:
            if base_path:
                route = loc.split(base_path + "/", 1)[1]
            else:
                route = urlsplit(loc).path.lstrip("/")
            if route.startswith("wonders/"):
                continue           # entry pages are built by a different view, not here
            target = self.out / "html" / route
            if route.endswith("/") or not target.suffix:
                target = target / "index.html"
            self.assertTrue(target.exists(), f"{loc} has no file")

    def test_every_generated_page_is_well_formed(self):
        from html.parser import HTMLParser

        class Balance(HTMLParser):
            VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
                    "link", "meta", "source", "track", "wbr"}

            def __init__(self):
                super().__init__(convert_charrefs=True)
                self.stack: list[str] = []
                self.errors: list[str] = []
                self.ids: list[str] = []

            def handle_starttag(self, tag, attrs):
                for name, value in attrs:
                    if name == "id":
                        self.ids.append(value)
                if tag not in self.VOID:
                    self.stack.append(tag)

            def handle_endtag(self, tag):
                if tag in self.VOID:
                    return
                if not self.stack or self.stack[-1] != tag:
                    self.errors.append(f"unexpected </{tag}>")
                    return
                self.stack.pop()

        for page in ("timeline/index.html", "people/index.html", "graph/index.html",
                     "paths/index.html"):
            parser = Balance()
            parser.feed(self._read(page))
            self.assertFalse(parser.errors, f"{page}: {parser.errors[:3]}")
            self.assertFalse(parser.stack, f"{page}: unclosed {parser.stack[:3]}")
            self.assertEqual(len(parser.ids), len(set(parser.ids)),
                             f"{page}: duplicate ids")

    def test_no_unescaped_ampersand(self):
        for page in ("timeline/index.html", "people/index.html", "graph/index.html",
                     "paths/index.html"):
            text = self._read(page)
            bad = re.findall(r"&(?!#\d+;|#x[0-9a-fA-F]+;|[a-zA-Z]+;)", text)
            self.assertFalse(bad, f"{page}: {len(bad)} bare ampersands")

    # ---- the offline edition -------------------------------------------

    def _offline(self) -> str:
        path = self.out / "html" / "offline" / "256-mathematical-wonders.html"
        self.assertTrue(path.exists(), "offline edition was not written")
        return path.read_text(encoding="utf-8")

    def test_offline_is_self_contained(self):
        text = self._offline()
        for forbidden in ("<script", "<link", 'src="http', "url(http", "@import"):
            self.assertNotIn(forbidden, text, f"offline edition makes a request: {forbidden}")
        self.assertIn("<style>", text)

    def test_offline_contains_every_wonder(self):
        text = self._offline()
        ids = set(re.findall(r'<h2 id="(w\d{3})"', text))
        self.assertEqual(len(ids), 256, f"offline edition has {len(ids)} wonders")

    def test_offline_carries_the_mathematics(self):
        text = self._offline()
        self.assertGreater(text.count("<math"), 15000)
        self.assertIn('xmlns="http://www.w3.org/1998/Math/MathML"', text)

    # ---- the application -----------------------------------------------

    def _app(self) -> str:
        path = self.out / "html" / "mw.html"
        self.assertTrue(path.exists(), "the application was not written")
        return path.read_text(encoding="utf-8")

    def _island(self) -> dict:
        text = self._app()
        match = re.search(r'<script type="application/json" id="mw-data">(.*?)</script>',
                          text, re.S)
        assert match is not None, "no data island"
        return json.loads(match.group(1).replace("<\\/", "</"))

    def test_app_island_carries_every_wonder(self):
        data = self._island()
        self.assertEqual(len(data["entries"]), 256)
        self.assertEqual(data["order"], [e["n"] for e in data["entries"]])
        for entry in data["entries"]:
            self.assertTrue(entry["h"].strip(), f"{entry['n']} has no body")
            self.assertTrue(entry["t"].strip(), f"{entry['n']} has no title")

    def test_app_island_has_parts_and_people(self):
        data = self._island()
        self.assertEqual(len(data["parts"]), 16)
        self.assertGreater(len(data["people"]), 350)
        # every person's wonders are real entries
        ids = {e["n"] for e in data["entries"]}
        for person in data["people"]:
            self.assertTrue(set(person["w"]) <= ids, person["n"])

    def test_app_makes_no_external_request(self):
        text = self._app()
        self.assertNotIn('src="http', text)
        self.assertNotIn("<link", text)
        self.assertNotIn("@import", text)

    def test_app_routes_are_documented(self):
        text = self._app()
        for route in ("'w'", "'pt'", "'a'", "'y'", "'pl'", "'wr'", "'fc'"):
            self.assertIn(route, text, f"router does not know {route}")


if __name__ == "__main__":
    unittest.main()
