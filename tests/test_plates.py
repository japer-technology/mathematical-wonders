"""Tests for the drawings: a mark must draw something.

The failure this guards against is silent. A rectangle with zero or negative
size is a valid XML element that renderers drop without complaint, so a family
that walks a path and hands the corners over in the wrong order produces a
plate that is empty in every format at once — PDF, HTML, EPUB, Word — and no
stage reports anything wrong. One such plate (014, the Fibonacci tiling) shipped
blank until a reader noticed.

Run with:  python -m unittest discover -s tests
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

PLATES = ROOT / "design" / "plates"
EMBLEMS = ROOT / "design" / "emblems"

SIZE = re.compile(r'\s(?:width|height)="(-?[\d.]+)(?:mm|px)?"')


class TestPlates(unittest.TestCase):
    def test_no_rectangle_is_degenerate(self):
        """Every <rect> must enclose an area; a zero side draws nothing."""
        bad = []
        for path in sorted(PLATES.glob("*.svg")):
            text = path.read_text(encoding="utf-8")
            for rect in re.findall(r"<rect\b[^>]*>", text):
                width = re.search(r'\bwidth="(-?[\d.]+)"', rect)
                height = re.search(r'\bheight="(-?[\d.]+)"', rect)
                if width and float(width.group(1)) <= 0:
                    bad.append(f"{path.name}: width {width.group(1)}")
                if height and float(height.group(1)) <= 0:
                    bad.append(f"{path.name}: height {height.group(1)}")
        self.assertEqual(bad, [], "degenerate rectangles: " + ", ".join(bad[:6]))

    def test_every_plate_has_a_drawing(self):
        """A mark is at least one stroke or fill, not an empty <g>."""
        empty = [p.name for p in sorted(PLATES.glob("*.svg"))
                 if not re.search(r"<(path|rect|circle|line|polyline|polygon|text)\b",
                                  p.read_text(encoding="utf-8"))]
        self.assertEqual(empty, [], "plates with no drawing: " + ", ".join(empty))

    def test_every_part_has_a_full_emblem_and_a_screen_one(self):
        numerals = re.findall(r'numeral: "?([IVXLC]+)"?',
                              (ROOT / "content" / "parts.yaml").read_text(encoding="utf-8"))
        missing = []
        for numeral in numerals:
            for suffix in ("", "-small"):
                path = EMBLEMS / f"part-{numeral}{suffix}.svg"
                if not path.exists():
                    missing.append(path.name)
        self.assertEqual(missing, [], "missing emblems: " + ", ".join(missing))


if __name__ == "__main__":
    unittest.main()
