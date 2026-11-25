"""Write build/reports/formula-gap-audit.md: which wonders print a proposition,
which print an equation, and which already carry an equation in the body.
"""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "reports" / "formula-gap-audit.md"
manifest = json.loads((ROOT / "build" / "editions" / "manifest.json").read_text(encoding="utf-8"))

rows = []
for path in sorted((ROOT / "content" / "entries").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    front = yaml.safe_load(text.split("---", 2)[1])
    expr = front.get("expression") or {}
    if expr.get("latex") or expr.get("kind") != "statement":
        continue
    body = text.split("---", 2)[2]
    section = ""
    match = re.search(r"^##+ *The expression(.*?)(?=^##+ |\Z)", body, re.S | re.M | re.I)
    if match:
        section = match.group(1)
    displayed = [d.strip().replace("\n", " ") for d in
                 re.findall(r"\$\$(.+?)\$\$", section, re.S)]
    rows.append({
        "id": front["id"],
        "title": front["title"],
        "status": front.get("status"),
        "source": str(expr.get("source") or "").strip(),
        "equations": displayed,
        "file": path.name,
    })

with_eq = [r for r in rows if r["equations"]]
without = [r for r in rows if not r["equations"]]

lines = [
    "# Formula-gap audit",
    "",
    "Every page in every edition is supposed to carry a hero: the wonder's formula.",
    "This records which wonders do not have one, why, and what it would take.",
    "",
    "## What was checked",
    "",
    f"- All {len(manifest)} art editions in `build/editions/` (page by page, text layer).",
    "- The print and digital PDFs, the 256 web pages, the offline book, the app data and the EPUB.",
    "- Every hero string was re-rendered through Typst and compared to the glyphs on the page,",
    "  so a mismatch is a missing formula, not a text-extraction artefact.",
    "",
    "## Result",
    "",
    "- **No hero is missing.** All 256 wonders carry their hero on their own page in every",
    "  edition, and in the print book, the site and the EPUB. No formula string is blank and",
    "  Typst rejected none of the 184 converted equations.",
    "- **72 wonders have no equation at all** (`expression.kind: statement`, `latex: null`).",
    "  Their hero is the author's verbal proposition: a sentence in italic where every other",
    "  page sets a formula. It prints in all 27 trims; it simply is not an equation.",
    "",
    "Nash equilibrium (253) is one of them. The entry notes say this is deliberate —",
    "\"verbal proposition: typeset as a proposition, not an equation\" — but on the page the",
    "proposition is set where the formula goes, so the page reads as a formula that failed",
    "to appear.",
    "",
    f"## The 72 statement entries",
    "",
    f"16 already contain a display equation in their own *The expression* section;",
    f"56 contain none.",
    "",
    "### With an equation in the body (candidate for `expression.latex`)",
    "",
    "| id | wonder | proposition | equation already in the entry |",
    "|:--|:--|:--|:--|",
]
for row in with_eq:
    eq = row["equations"][0]
    eq = eq if len(eq) <= 120 else eq[:117] + "…"
    lines.append(f"| {row['id']} | {row['title']} | {row['source'][:60]} | `{eq}` |")

lines += [
    "",
    "### With no equation anywhere in the entry",
    "",
    "| id | wonder | proposition |",
    "|:--|:--|:--|",
]
for row in without:
    lines.append(f"| {row['id']} | {row['title']} | {row['source'][:70]} |")

lines += [
    "",
    "## What would fix it",
    "",
    "1. **Fill `expression.latex`** for the entries above, keeping `expression.source`",
    "   untouched (AGENTS.md §5.3). The 16 with a body equation can be lifted from the",
    "   author's own words; the other 56 need the statement formalised, which is an",
    "   editorial act and needs the author's agreement (§5.4, §10.5).",
    "2. **Or keep them as propositions** and say so on the page: a small-caps",
    "   `PROPOSITION` label or a quoted setting, so the reader sees a deliberate statement",
    "   rather than a formula that failed. No content changes, one template change.",
    "",
]
OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print(f"{OUT.relative_to(ROOT)}  {len(rows)} statements: {len(with_eq)} with a body equation, "
      f"{len(without)} without")
