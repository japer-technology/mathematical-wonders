"""Render one page of a built edition, to check what the template actually put there."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import build as B  # noqa: E402
from wonders import edition, loader  # noqa: E402

OUT = ROOT / "build" / "fit"


def main() -> int:
    book = loader.load_book()
    data = edition._project(book)
    import os
    size = os.environ.get("SIZE", "royal")
    spec = edition.solve(next(s for s in edition.sizes(book) if s["name"] == size))

    payload = {"data": data, "spec": spec}
    (OUT / f"{size}-check.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    (OUT / f"{size}-check.typ").write_text(
        '#import "/design/edition.typ": edition\n'
        f'#let p = json("/build/fit/{size}-check.json")\n'
        "#edition(p.data, p.spec)\n", encoding="utf-8", newline="\n")

    page = os.environ.get("PAGE", "73")
    target = OUT / f"{size}-page-{page}.png"
    cmd = [B.find_tool("typst"), "compile", str(OUT / f"{size}-check.typ"), str(target),
           "--root", str(ROOT), "--ppi", "150", "--pages", page]
    done = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        print(done.stderr[-3000:], file=sys.stderr)
        return 1
    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
