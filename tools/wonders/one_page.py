"""One wonder on one real page: the end-to-end proof of the image chain.

    python tools/wonders/one_page.py --id 067 --size royal
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import build as B  # noqa: E402
from wonders import edition, loader  # noqa: E402

OUT = ROOT / "build" / "fit"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render one wonder on one page")
    parser.add_argument("--id", default="067")
    parser.add_argument("--size", default="royal")
    parser.add_argument("--ppi", type=int, default=300)
    args = parser.parse_args(argv)

    book = loader.load_book()
    data = edition._project(book)
    entry = next(e for e in data["entries"] if e["id"] == args.id)
    spec = next(s for s in edition.sizes(book) if s["name"] == args.size)
    spec = edition.solve(spec)

    OUT.mkdir(parents=True, exist_ok=True)
    plans = data.get("plans", {}).get(args.size, {}).get(args.id, {})
    (OUT / "one-page.json").write_text(
        json.dumps({"spec": spec, "entry": entry, "plan": plans}, ensure_ascii=False),
        encoding="utf-8")

    (OUT / "one-page.typ").write_text('''#import "/design/edition.typ": plate

#let page-data = json("/build/fit/one-page.json")
#let s = page-data.spec
#let d = page-data.entry
#let plan = page-data.plan

#set page(
  width: s.w * 1mm, height: s.h * 1mm,
  margin: (inside: s.gutter * 1mm, outside: s.mout * 1mm,
           top: s.mtop * 1mm, bottom: s.mbot * 1mm),
  fill: white,
)
#set text(font: "Libertinus Serif", size: s.body * 1pt, fill: rgb("#111111"))
#set par(justify: false, leading: 0.62 * s.body * 1pt)

#plate(d, s, plan: plan)
''', encoding="utf-8", newline="\n")

    target = OUT / f"one-page-{args.id}-{args.size}.png"
    cmd = [B.find_tool("typst"), "compile", str(OUT / "one-page.typ"), str(target),
           "--root", str(ROOT), "--ppi", str(args.ppi)]
    done = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        print(done.stderr[-3000:], file=sys.stderr)
        return 1

    print(f"{target}")
    print(f"mark {entry['image'] or '(none)'} at {spec.get('image_mm')} mm")
    print(f"caption {'yes' if entry['caption'] else 'no'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
