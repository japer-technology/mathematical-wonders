"""Tests for poster content: notation conversion and the data every poster needs.

The conversion rule is deliberately conservative: a symbol is turned into Typst
mathematics only when the result is certain, and printed as the author wrote it
otherwise.  These tests pin both halves of that rule, and pin the promise that
every poster carries its connections and its symbols.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import poster_text  # noqa: E402
from wonders.build import poster_data  # noqa: E402
from wonders.loader import load_book  # noqa: E402


class TestToMath(unittest.TestCase):
    def test_subscripts_and_superscripts(self):
        self.assertEqual(poster_text.to_math("d_{k}"), "d_(k)")
        self.assertEqual(poster_text.to_math("S^{n-1}"), "S^(n-1)")
        self.assertEqual(poster_text.to_math("a_k"), "a_k")

    def test_nested_braces_resolve_innermost_first(self):
        self.assertEqual(poster_text.to_math("e^{-x^{2}}"), "e^(-x^(2))")

    def test_commands_become_typst_names(self):
        self.assertEqual(poster_text.to_math(r"2\pi"), "2 pi")
        self.assertEqual(poster_text.to_math(r"\bar X_n"), "bar(X)_n")
        self.assertEqual(poster_text.to_math(r"\sqrt{-5}"), "sqrt(-5)")
        self.assertEqual(poster_text.to_math(r"\hbar"), "planck")

    def test_dollar_wrapper_is_a_delimiter(self):
        self.assertEqual(poster_text.to_math("$\\pi$"), "pi")
        self.assertEqual(poster_text.to_math(r"$\bar X_n$"), "bar(X)_n")

    def test_letter_runs_are_separated_not_guessed(self):
        self.assertEqual(poster_text.to_math("dt"), "d t")
        self.assertEqual(poster_text.to_math("a_{ij}"), "a_(i j)")
        self.assertEqual(poster_text.to_math("Δm"), "Δ m")

    def test_uncertain_notation_is_refused(self):
        self.assertIsNone(poster_text.to_math(r"F{·}"))
        self.assertIsNone(poster_text.to_math("{ , }"))
        self.assertIsNone(poster_text.to_math(r"\frac{1}{2}"))
        self.assertIsNone(poster_text.to_math(r"\begin{matrix}a&b\end{matrix}"))

    def test_parts_split_text_from_maths(self):
        parts = poster_text.parts("The number $e$ grows without bound")
        self.assertEqual(parts[0], {"t": "The number "})
        self.assertEqual(parts[1]["m"], "e")
        self.assertEqual(parts[1]["raw"], "e")
        self.assertEqual(parts[2], {"t": " grows without bound"})

    def test_parts_keep_an_uncertain_segment_as_written(self):
        parts = poster_text.parts("a shape like $F{·}$ here")
        self.assertEqual(parts[1], {"t": "$F{·}$"})


class TestPosterData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.figures = [poster_data(cls.book, entry, "") for entry in cls.book.entries]

    def test_every_poster_carries_connections(self):
        for figure in self.figures:
            self.assertTrue(figure["connections"], f"{figure['id']} has no connections")
            for link in figure["connections"]:
                self.assertIn(link["id"], self.book.by_id)
                self.assertTrue(link["title"].strip(), link["id"])
                self.assertNotEqual(link["id"], figure["id"])

    def test_every_poster_carries_its_symbols(self):
        for figure in self.figures:
            self.assertTrue(figure["symbols"], f"{figure['id']} has no symbols")
            for symbol in figure["symbols"]:
                self.assertTrue(symbol["s"].strip(), figure["id"])
                self.assertTrue(symbol["d"].strip(), f"{figure['id']} {symbol['s']}")

    def test_every_poster_carries_its_hidden_connection(self):
        for figure in self.figures:
            self.assertTrue(figure["connection"].strip(), figure["id"])

    def test_summary_parts_survive_conversion(self):
        for figure in self.figures:
            self.assertTrue(figure["summaryParts"], figure["id"])
            joined = "".join(part.get("t", "") for part in figure["summaryParts"])
            self.assertNotIn("$", joined, f"{figure['id']} still prints a dollar sign")


if __name__ == "__main__":
    unittest.main()
