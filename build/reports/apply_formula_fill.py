"""Apply build/reports/formula-fill.json to the statements in content/entries.

Only the expression block is touched: kind statement -> math, latex null -> the
LaTeX string, and the old 'verbal proposition' note reworded. Nothing else in the
file changes, and expression.source is never touched.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
FILL = json.loads((ROOT / "build" / "reports" / "formula-fill.json").read_text(encoding="utf-8"))
NOTE = ("'formalised here as the standard statement; the imported source string "
        "is kept unchanged'")
DRY = "--dry" in sys.argv


def edit(text: str, latex: str) -> str:
    quoted = latex.replace("'", "''")          # YAML single-quoted scalar
    lines = text.split("\n")
    start = next(i for i, line in enumerate(lines) if line.rstrip() == "expression:")
    end = next(i for i in range(start + 1, len(lines)) if lines[i] and not lines[i].startswith(" "))
    block = lines[start:end]
    changed = []
    for index, line in enumerate(block):
        if line.startswith("  kind: statement"):
            block[index] = line.replace("kind: statement", "kind: math")
            changed.append("kind")
        elif line.startswith("  kind: math"):
            changed.append("kind")
        elif line.startswith("  latex:"):
            block[index] = f"  latex: '{quoted}'"
            changed.append("latex")
        elif re.match(r"^\s+- 'verbal proposition", line):
            indent = re.match(r"^(\s+)", line).group(1)
            block[index] = f"{indent}- {NOTE}"
            changed.append("note")
    if "kind" not in changed or "latex" not in changed:
        raise SystemExit(f"expression block not in the expected shape: {changed}")
    return "\n".join(lines[:start] + block + lines[end:])


def main() -> int:
    for eid, latex in sorted(FILL.items()):
        path = next((ROOT / "content" / "entries").glob(f"{eid}-*.md"))
        text = path.read_text(encoding="utf-8")
        new = edit(text, latex)
        if DRY:
            import difflib
            print("".join(difflib.unified_diff(text.splitlines(True), new.splitlines(True),
                                              f"a/{path.name}", f"b/{path.name}", n=1)))
            continue
        path.write_text(new, encoding="utf-8", newline="")
        front = yaml.safe_load(new.split("---", 2)[1])
        assert front["expression"]["kind"] == "math", path.name
        assert front["expression"]["latex"] == latex, path.name
    print(f"{len(FILL)} entries updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
