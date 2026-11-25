"""Which item makes one page overflow, and by how much?

Composes a single wonder at a single trim through the real template — the same
wrapper `one_page.py` uses — then varies one thing at a time and counts pages.
One page means the plan survived the render; two pages means it spilled.

    python tools/wonders/plan_probe.py 074 a3
"""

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

WRAPPER = '''#import "/design/edition.typ": plate

#let page-data = json("/build/fit/probe.json")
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
'''


def pages_for(spec: dict, entry: dict, plan: dict) -> int:
    (OUT / "probe.json").write_text(
        json.dumps({"spec": spec, "entry": entry, "plan": plan}, ensure_ascii=False),
        encoding="utf-8")
    (OUT / "probe.typ").write_text(WRAPPER, encoding="utf-8", newline="\n")
    pdf = OUT / "probe.pdf"
    done = subprocess.run(
        [B.find_tool("typst"), "compile", str(OUT / "probe.typ"), str(pdf), "--root", str(ROOT)],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        print(done.stderr[-1200:], file=sys.stderr)
        return -1
    from pypdf import PdfReader
    return len(PdfReader(str(pdf)).pages)


def main() -> int:
    ident = sys.argv[1] if len(sys.argv) > 1 else "074"
    size = sys.argv[2] if len(sys.argv) > 2 else "a3"

    book = loader.load_book()
    data = edition._project(book)
    spec = edition.solve(next(s for s in edition.sizes(book) if s["name"] == size))
    entry = next(e for e in data["entries"] if e["id"] == ident)
    plan = dict(data["plans"].get(size, {}).get(ident, {}))
    items = list(plan.get("items", []))
    image = float(plan.get("image_mm", 0) or 0)

    n = pages_for(spec, entry, plan)
    print(f"{ident} at {size}: {n} page(s) | {len(items)} items | image {image:.0f} mm")

    for drop in items:
        trial = dict(plan)
        trial["items"] = [i for i in items if i != drop]
        m = pages_for(spec, entry, trial)
        print(f"   without {drop:12} -> {m} page(s)")

    if n == 1:
        print("   page holds: nothing to fix")
        return 0

    if image > 14:
        lo, hi = 14.0, image
        while hi - lo > 1.0:
            mid = (lo + hi) / 2
            trial = dict(plan)
            trial["image_mm"] = mid
            if pages_for(spec, entry, trial) == 1:
                hi = mid
            else:
                lo = mid
        print(f"   image must fall to ~{hi:.0f} mm (planned {image:.0f} mm) "
              f"-> overshoot ~{image - hi:.0f} mm")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
