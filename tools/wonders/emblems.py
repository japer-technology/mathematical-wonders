"""The sixteen part emblems.

A part's emblem is its own sixteen marks, laid on a ring at the size they will be
printed. Nothing is added: the emblem is a composition of the part's wonders, so
a reader who knows the book can read the part from its wreath.

    python tools/wonders/emblems.py

Writes design/emblems/part-<numeral>.svg.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import yaml  # noqa: E402

import plate_all as A  # noqa: E402
import plate_pilot as P  # noqa: E402

ROOT = P.ROOT
OUT = ROOT / "design" / "emblems"

VIEW = 520.0          # emblem units
RING = 200.0          # radius on which the marks sit
MARK_MM = 15.0        # printed size of one mark inside the emblem
SCALE = 0.76          # 100-unit mark field -> emblem units
DETAIL = "full"
# The same wreath, drawn for a screen a tenth of the print size: a stroke that
# holds at 15 mm on paper vanishes at 30 mm on a screen, so the small variant
# takes the stroke weight the mark would carry if it were printed at 5.5 mm.
MARK_MM_SMALL = 5.5
RING_SMALL = 2.0


def elements(kind, title: str, ident: str, mark_mm: float = MARK_MM) -> str:
    """One mark's drawing, without its own <svg> wrapper."""
    svg = P.svg(kind, DETAIL, mark_mm, title, ident)
    # Drop the XML declaration first: it also ends in ">", so splitting before
    # removing it leaves the mark's own <svg> element in the fragment.
    svg = re.sub(r"<\?xml[^>]*\?>", "", svg, count=1).strip()
    inner = svg.split(">", 1)[1]
    return re.sub(r"</svg>\s*$", "", inner.strip())


def emblem(entries: list[tuple[str, str, object]], mark_mm: float = MARK_MM,
           ring_width: float = 0.8) -> str:
    # The ring the marks sit on, as a hairline: it makes the wreath read as one
    # object rather than sixteen things that happen to be near each other.
    body = [f'<circle cx="{VIEW/2:.1f}" cy="{VIEW/2:.1f}" r="{RING:.1f}" '
            f'fill="none" stroke="currentColor" stroke-width="{ring_width}" opacity="0.25"/>']
    n = len(entries)
    for i, (ident, title, kind) in enumerate(entries):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        x = VIEW / 2 + RING * math.cos(ang)
        y = VIEW / 2 + RING * math.sin(ang)
        body.append(
            f'<g transform="translate({x:.2f} {y:.2f}) scale({SCALE}) '
            f'translate(-50 -50)" aria-label="{title}">{elements(kind, title, ident, mark_mm)}</g>')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VIEW:.0f} {VIEW:.0f}" '
            f'width="{VIEW:.0f}" height="{VIEW:.0f}" role="img" '
            f'style="color:#111">\n' + "\n".join(body) + "\n</svg>\n")


def main() -> int:
    all_marks = {m[0]: (m[1], m[4]) for m in P.MARKS}
    for ident, title, fam, _params, _floor in A.SPEC:
        all_marks[ident] = (title, A.FAMILIES[fam](**_params))

    parts = yaml.safe_load((ROOT / "content" / "parts.yaml").read_text(encoding="utf-8"))
    by_part: dict[str, list[str]] = {}
    for f in sorted((ROOT / "content" / "entries").glob("*.md")):
        d = yaml.safe_load(f.read_text(encoding="utf-8").split("---")[1])
        by_part.setdefault(d["part"]["numeral"], []).append(d["id"])

    OUT.mkdir(parents=True, exist_ok=True)
    for part in parts:
        numeral = part["numeral"]
        ids = sorted(by_part.get(numeral, []))
        if len(ids) != 16:
            raise SystemExit(f"part {numeral} has {len(ids)} wonders, expected 16")
        rows = [(i, all_marks[i][0], all_marks[i][1]) for i in ids]
        (OUT / f"part-{numeral}.svg").write_text(emblem(rows), encoding="utf-8", newline="\n")
        (OUT / f"part-{numeral}-small.svg").write_text(
            emblem(rows, MARK_MM_SMALL, RING_SMALL), encoding="utf-8", newline="\n")
        print(f"part {numeral:>3}  {len(ids)} marks  {part['title']}")
    print(f"{len(parts)} emblems -> design/emblems/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
