"""Tests for assembly and validation.

The assembly test is the contract between the catalogue and every writer: if it
passes, all 256 wonders reached the manuscript in order, with their headings,
anchors, formulae and glossary.

Run with:  python -m unittest discover -s tests
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import build, validate  # noqa: E402
from wonders.loader import load_book  # noqa: E402


class TestAssembly(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.source = build.assemble(cls.book)
        cls.text = cls.source.read_text(encoding="utf-8")

    def test_all_entries_reach_the_manuscript(self):
        headings = re.findall(r"(?m)^## (\d{3})\. ", self.text)
        self.assertEqual(headings, [f"{n:03d}" for n in range(1, 257)])

    def test_every_entry_has_a_stable_anchor(self):
        for n in range(1, 257):
            self.assertIn(f"{{#w{n:03d}}}", self.text)

    def test_sixteen_parts_exposed(self):
        parts = re.findall(r"(?m)^# ([IVX]+)\. ", self.text)
        self.assertEqual(len(parts), 16)

    def test_formulae_are_typesettable_latex(self):
        self.assertGreaterEqual(self.text.count("$$"), 300)

    def test_every_wonder_displays_a_formula(self):
        """Each entry opens with a displayed formula, or a quoted proposition.

        The 72 wonders that once offered a verbal proposition in place of an
        equation now carry a formalisation, so the quoted form is allowed but
        not required — what is not allowed is an entry that opens with neither.
        """
        sections = re.split(r"(?m)^## (\d{3})\. ", self.text)[1:]
        missing = []
        for number, chunk in zip(sections[0::2], sections[1::2], strict=True):
            opening = chunk.split("### ", 1)[0]
            if "$$" not in opening and "> *" not in opening:
                missing.append(number)
        self.assertEqual(missing, [], "entries opening with no formula: " + ", ".join(missing))

    def test_glossary_and_sources_present(self):
        self.assertIn("# Glossary of mathematical symbols", self.text)
        self.assertIn("| Symbol | Read as | Uses |", self.text)
        self.assertIn("# Sources", self.text)

    def test_no_unconverted_unicode_in_maths(self):
        blocks = re.findall(r"\$\$\n(.*?)\n\$\$", self.text, re.S)
        self.assertGreater(len(blocks), 100)
        for block in blocks:
            stray = [c for c in block if ord(c) > 127]
            self.assertFalse(stray, f"stray characters {stray} in {block[:40]}")

    def test_bibliography_math_survives_assembly(self):
        """Titles that carry maths must not be flattened: the writer keeps
        $...$ spans verbatim, so the assembled Sources must still contain
        the LaTeX commands and no residue like `fracm1x`."""
        self.assertIn(r"\frac{m}{1}x", self.text)
        self.assertIn(r"\mathbb{Q}", self.text)
        self.assertIn(r"\theta^n", self.text)
        self.assertNotIn("fracm1x", self.text)
        self.assertNotIn("mathbbQ", self.text)


class TestEpubOpf(unittest.TestCase):
    """The OPF post-processing that keeps the EPUB epubcheck-clean."""

    def test_svg_property_declared_on_manifest_items(self):
        from wonders.build import _declare_svg_property
        opf = (
            '<package version="3.0">\n'
            "<metadata><dc:publisher></dc:publisher></metadata>\n"
            "<manifest>"
            '<item id="ch003_xhtml" href="text/ch003.xhtml" media-type="application/xhtml+xml" properties="mathml"/>'
            '<item id="ch004_xhtml" href="text/ch004.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'
            "</manifest>"
            '<spine><itemref idref="ch003_xhtml"/><itemref idref="ch004_xhtml"/>'
            '<itemref idref="nav"/></spine>'
            "</package>"
        )
        out = _declare_svg_property(opf, {"EPUB/text/ch003.xhtml",
                                          "EPUB/text/ch004.xhtml"})
        self.assertIn('properties="svg mathml"', out)
        self.assertIn('<item id="ch004_xhtml" href="text/ch004.xhtml" '
                      'media-type="application/xhtml+xml" properties="svg" />', out)
        # the nav item is untouched: no svg, its own property intact
        self.assertIn('<item id="nav" href="nav.xhtml" '
                      'media-type="application/xhtml+xml" properties="nav"/>', out)
        # the empty publisher element is dropped, version and spine untouched
        self.assertNotIn("<dc:publisher>", out)
        self.assertIn('version="3.0"', out)
        self.assertIn('<itemref idref="ch003_xhtml"/>', out)


class TestProof(unittest.TestCase):
    """The single-wonder proof must contain that wonder and nothing else."""

    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.entry = cls.book.by_id["067"]
        cls.source = build.proof_source(cls.book, cls.entry)

    def test_only_one_wonder(self):
        headings = re.findall(r"(?m)^## \d{3}\. ", self.source)
        self.assertEqual(len(headings), 1)

    def test_target_anchor_present(self):
        self.assertIn("{#w067}", self.source)

    def test_equation_present(self):
        self.assertIn("e^{i\\pi}+1=0", self.source)

    def test_part_front_matter_present(self):
        self.assertIn("# V. Complex Numbers", self.source)

    def test_internal_links_flatten(self):
        source = "#link(<w068>)[068]"
        self.assertEqual(build.flatten_internal_links(source), "068")


class TestValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.report = validate.run_validation()

    def test_no_errors(self):
        errors = [f for f in self.report.findings if f.level == "error"]
        self.assertEqual(errors, [], "\n".join(f"{f.rule}: {f.message} ({f.where})"
                                               for f in errors))

    def test_checks_actually_ran(self):
        self.assertGreater(self.report.checks, 1000)

    def test_catalogue_export_is_complete(self):
        from wonders.loader import catalogue
        payload = catalogue(self.book)
        self.assertEqual(len(payload["entries"]), 256)
        first = payload["entries"][0]
        for key in ("id", "title", "part", "expression", "status", "summary"):
            self.assertIn(key, first)
        json.dumps(payload)  # serialisable without a custom encoder

    def test_schema_rejects_a_broken_entry(self):
        import jsonschema
        schema = json.loads((ROOT / "catalogue" / "schema" / "entry.schema.json")
                            .read_text(encoding="utf-8"))
        broken = {"id": "9", "slug": "Bad Slug", "title": "x", "part": {},
                  "expression": {"kind": "formula"}, "status": "finished",
                  "editorial": {}}
        with self.assertRaises(jsonschema.ValidationError):
            jsonschema.validate(broken, schema)

    def test_plain_body_strips_math_and_markup(self):
        from wonders.loader import plain_body
        body = ("### The wonder\n\nA value $x + 1$ and a display\n\n"
                "$$\n\\frac{1}{2}\n$$\n\n**bold** and [a link](https://example.com).\n")
        out = plain_body(body)
        self.assertNotIn("frac", out)
        self.assertNotIn("$", out)
        self.assertNotIn("**", out)
        self.assertNotIn("(https://example.com)", out)
        self.assertIn("A value and a display", out)
        self.assertIn("bold and a link", out)
        # wrapped inline math also strips
        self.assertNotIn("x", plain_body("word $x +\n1$ tail"))
        self.assertIn("word tail", plain_body("word $x +\n1$ tail"))


if __name__ == "__main__":
    unittest.main()
