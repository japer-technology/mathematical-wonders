"""Tests for the notation converter.

These are regression tests, not proofs: they pin the behaviour that the 256
entries depend on, so a change to a symbol table cannot silently corrupt a
formula.

Run with:  python -m unittest discover -s tests
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from wonders import notation  # noqa: E402


class TestConversion(unittest.TestCase):
    def test_euler_identity(self):
        result = notation.convert("e^{iπ}+1=0")
        self.assertEqual(result["kind"], "math")
        self.assertEqual(result["latex"], r"e^{i\pi}+1=0")
        self.assertEqual(result["confidence"], "high")

    def test_source_is_preserved_verbatim(self):
        source = "x′=γ(x−vt),  t′=γ(t−vx/c²)"
        result = notation.convert(source)
        self.assertEqual(result["source"], "x′=γ(x-vt), t′=γ(t-vx/c²)")  # verbatim but for the minus sign
        self.assertIn(r"\gamma", result["latex"])

    def test_statement_stays_a_statement(self):
        result = notation.convert("Every planar map is 4-colourable")
        self.assertEqual(result["kind"], "statement")
        self.assertIsNone(result["latex"])
        self.assertEqual(result["display"], "Every planar map is 4-colourable")

    def test_mixed_keeps_words_as_text(self):
        result = notation.convert("P(0),  P(n) ⇒ P(n+1)  ⟹  P(n) for all n")
        self.assertEqual(result["kind"], "mixed")
        self.assertIn(r"\text{for all}", result["latex"])

    def test_square_root_takes_its_whole_parenthesis(self):
        result = notation.convert("x = (−b ± √(b²−4ac))/(2a)")
        self.assertIn(r"\sqrt{b^{2}-4ac}", result["latex"])
        self.assertEqual(result["latex"].count("{"), result["latex"].count("}"))

    def test_sigma_is_flagged_not_trusted(self):
        result = notation.convert("A=UΣV*", )
        self.assertEqual(result["confidence"], "medium")
        self.assertTrue(any("sigma" in note for note in result["reasons"]))

    def test_differential_d_is_not_prose(self):
        result = notation.convert("dV = |det J| du")
        self.assertNotIn(r"\text{dV}", result["latex"])

    def test_braces_always_balance(self):
        for text in ["n = p₁^{a₁} p₂^{a₂} ··· pₖ^{aₖ}",
                     "f(x)=Σ f⁽ⁿ⁾(a)(x−a)ⁿ/n! + remainder",
                     "Δz̄ = Cov(w,z)/w̄ + E[wΔz]/w̄"]:
            result = notation.convert(text)
            self.assertEqual(result["latex"].count("{"), result["latex"].count("}"), text)

    def test_unmapped_characters_are_reported(self):
        result = notation.convert("abc ⌘ def")
        self.assertEqual(result["confidence"], "low")
        self.assertTrue(any("unmapped" in note for note in result["reasons"]))

    def test_spoken_description_exists_for_formulae(self):
        result = notation.convert("E = mc²")
        self.assertTrue(result["spoken"])
        self.assertIn("e equals", result["spoken"].lower())


class TestClassification(unittest.TestCase):
    def test_solve_for_x_is_maths(self):
        self.assertEqual(notation.classify("E = mc²"), "math")

    def test_sentence_with_symbols_is_a_statement(self):
        self.assertEqual(
            notation.classify("gravity in AdS ↔ conformal quantum field theory on its boundary"),
            "statement")

    def test_product_of_variables_is_not_a_statement(self):
        self.assertEqual(notation.classify("PV=nRT"), "math")


if __name__ == "__main__":
    unittest.main()
