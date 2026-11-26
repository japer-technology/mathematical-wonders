"""Write build/reports/formula-fill-report.md: what each statement entry now shows."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "reports" / "formula-fill-report.md"
entries = {}
for path in sorted((ROOT / "content" / "entries").glob("*.md")):
    front = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
    entries[front["id"]] = (front, path.name)

rows = []
for eid, (front, name) in entries.items():
    expr = front.get("expression") or {}
    if expr.get("notes") and any("formalised here" in str(n) for n in expr.get("notes") or []):
        rows.append((eid, front["title"], expr.get("latex") or "", str(expr.get("source") or "")))

lines = [
    "# Formula fill: the statement entries",
    "",
    f"{len(rows)} wonders that displayed a verbal proposition now display a formula.",
    "In each, `expression.source` is unchanged (AGENTS.md section 5.3); the formula",
    "was added as `expression.latex`, `kind` moved from `statement` to `math`, and the",
    "front-matter note records that the formalisation is new.",
    "",
    "| id | wonder | was | now displays |",
    "|:--|:--|:--|:--|",
]
for eid, title, latex, source in rows:
    src = source if len(source) <= 70 else source[:67] + "…"
    tex = latex if len(latex) <= 110 else latex[:107] + "…"
    lines.append(f"| {eid} | {title} | {src} | `{tex}` |")
lines += [
    "",
    "Prose that said \"verbal proposition\" or \"no canonical formula\" was reconciled in",
    "thirteen entries (016, 019, 032, 060, 084, 091, 128, 171, 202, 218, 233, 237, 243) so",
    "that no entry argues against the page it prints.",
    "",
    "Symbols added where the formula introduced one: chi(G) in 032, J in 202.",
    "",
]
OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print(f"{OUT.relative_to(ROOT)}  {len(rows)} rows")
