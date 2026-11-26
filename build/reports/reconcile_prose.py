"""Reconcile prose that still says 'verbal proposition' after the formula fill.

Each replacement must occur exactly once; the script refuses to guess.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENTRIES = ROOT / "content" / "entries"

EDITS = {
    "016": [(
        "The source is a verbal proposition, not an equation, and it quantifies over\n"
        "finite collections.",
        "The imported source is a verbal proposition; the display above gives it as a formula.\n"
        "It quantifies over finite collections.",
    )],
    "019": [(
        "The entry’s expression is a verbal proposition, to be read as a theorem, not a definition.",
        "The imported source is a verbal proposition; the display above states it as a theorem, not a definition.",
    )],
    "060": [(
        "The expression is a verbal proposition, not an equation: it names a\nconstruction, not a theorem.",
        "The imported source is a verbal proposition: it names a construction, not a theorem,\nand the display above writes that construction as a supremum.",
    )],
    "084": [(
        "The displayed source is a verbal proposition, not an equation, and it should\nbe read as one.",
        "The imported source is a verbal proposition; the display above states it as a congruence.",
    )],
    "091": [(
        "Because the source is verbal, this entry displays no canonical formula. The\ndisplays below give the standard formulation and the checks that test it.",
        "The source is verbal; the display above gives the standard formulation, and the\ndisplays below give the checks that test it.",
    )],
    "218": [(
        "The canonical expression is a verbal proposition, not a formula, and it needs a\nmetric before it can be calculated.",
        "The imported source is a verbal proposition; the display above is the stationary-field\nform, and it needs a metric before it can be calculated.",
    )],
    "233": [(
        "The expression is a verbal proposition with two implications: integer spin implies\n"
        "bosonic statistics, and half-integer spin implies fermionic statistics.",
        "The imported source is a verbal proposition with two implications: integer spin implies\n"
        "bosonic statistics, and half-integer spin implies fermionic statistics. The display above\n"
        "writes both as a single exchange phase.",
    )],
    "243": [(
        "The expression is a verbal proposition: an inequality quantifying over\nsystems, processes and times.",
        "The imported source is a verbal proposition: an inequality quantifying over systems,\nprocesses and times. The display above states it in symbols.",
    )],
    "032": [(
        "- verbal proposition retained because its graph-theoretic form is clearer in prose than as a stand-alone formula",
        "- formalised here as chi(G) <= 4 for planar G; the imported source stays verbal because its graph-theoretic form is clearer in prose",
    )],
    "128": [(
        "- verbal proposition retained; the formal natural-isomorphism statement is deliberately not promoted to a canonical formula in this pilot",
        "- formalised here as the natural isomorphism; the imported source stays verbal",
    )],
    "171": [(
        "- verbal proposition retained because the approximation sign records a thesis about an informal concept, not a proved equality of formal definitions",
        "- formalised here with an approximation sign because the thesis relates an informal concept to a formal one and is not a proved equality",
    )],
    "202": [(
        "- verbal proposition retained because its exact mathematical form depends on the variational system, the symmetry and boundary terms",
        "- formalised here for a mechanical action; the exact conserved current still depends on the symmetry and the boundary terms",
    )],
    "237": [(
        "- verbal proposition retained because the precise inequality depends on a specified experimental scenario and assumptions",
        "- formalised here as the CHSH inequality; the precise bound still depends on the experimental assumptions",
    )],
}


def main() -> int:
    for eid, edits in sorted(EDITS.items()):
        path = next(ENTRIES.glob(f"{eid}-*.md"))
        text = path.read_text(encoding="utf-8")
        for old, new in edits:
            count = text.count(old)
            if count != 1:
                raise SystemExit(f"{path.name}: {count} matches for {old[:50]!r}")
            text = text.replace(old, new)
        path.write_text(text, encoding="utf-8", newline="")
        print(f"{path.name}: {len(edits)} edit(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
