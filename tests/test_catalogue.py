"""Tests for the catalogue: identity, structure, and preservation.

Run with:  python -m unittest discover -s tests
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from wonders.loader import load_book, split_front_matter, first_sentences  # noqa: E402


class TestCatalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()

    def test_exactly_256_entries_in_order(self):
        ids = [entry.id for entry in self.book.entries]
        self.assertEqual(ids, [f"{n:03d}" for n in range(1, 257)])

    def test_ids_and_slugs_are_unique(self):
        self.assertEqual(len({e.id for e in self.book.entries}), 256)
        self.assertEqual(len({e.slug for e in self.book.entries}), 256)

    def test_filenames_match_identity(self):
        for entry in self.book.entries:
            self.assertEqual(entry.path.name, f"{entry.id}-{entry.slug}.md")

    def test_sixteen_parts_of_sixteen(self):
        self.assertEqual(len(self.book.parts), 16)
        for part in self.book.parts:
            self.assertEqual(len(self.book.entries_in(part["numeral"])), 16)

    def test_every_entry_has_a_title_and_prose(self):
        for entry in self.book.entries:
            self.assertGreaterEqual(len(entry.title), 3, entry.id)
            self.assertGreater(len(entry.body.split()), 20, entry.id)

    def test_every_entry_declares_its_expression_kind(self):
        for entry in self.book.entries:
            self.assertIn(entry.kind, {"math", "mixed", "statement", "absent"}, entry.id)
            if entry.kind in ("math", "mixed"):
                self.assertTrue(entry.latex, entry.id)
            else:
                self.assertTrue(entry.source_form, entry.id)

    def test_formulae_have_spoken_descriptions(self):
        for entry in self.book.entries:
            if entry.kind in ("math", "mixed"):
                self.assertTrue(entry.meta["accessibility"]["spoken"], entry.id)

    def test_connections_resolve(self):
        for entry in self.book.entries:
            for target in entry.meta.get("connections", []):
                self.assertIn(target, self.book.by_id, entry.id)

    def test_statements_are_not_given_fake_latex(self):
        for entry in self.book.entries:
            if entry.kind == "statement":
                self.assertIsNone(entry.latex, entry.id)

    def test_google_is_not_a_source_of_truth(self):
        """Imported entries must carry provenance back to the archive."""
        for entry in self.book.entries:
            if entry.meta["editorial"].get("imported"):
                self.assertIn("source_sha256", entry.meta["provenance"], entry.id)

    def test_imported_prose_still_matches_the_archive(self):
        archive = (ROOT / "archive" / "original-import"
                   / "256_Mathematical_Wonders.md").read_text(encoding="utf-8-sig")
        import re
        squashed = re.sub(r"\s+", " ", archive)
        for entry in self.book.entries:
            if not entry.meta["editorial"].get("imported"):
                continue
            for paragraph in entry.body.split("\n\n"):
                text = re.sub(r"\s+", " ", paragraph).strip()
                if len(text) < 40:
                    continue
                self.assertIn(text, squashed, entry.id)


class TestHelpers(unittest.TestCase):
    def test_front_matter_split(self):
        meta, body = split_front_matter("---\nid: '001'\n---\n\nHello.\n")
        self.assertEqual(meta["id"], "001")
        self.assertEqual(body.strip(), "Hello.")

    def test_first_sentences_keeps_it_short(self):
        text = ("This is the first sentence. " * 40).strip()
        self.assertLessEqual(len(first_sentences(text, limit=120)), 121)


if __name__ == "__main__":
    unittest.main()
