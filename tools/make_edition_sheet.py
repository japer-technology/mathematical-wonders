"""One page from every trim, side by side, at a common height.

The art editions are 27 PDFs in as many directories, which makes the set easy to
build and hard to look at. This writes a single contact sheet so the ladder can
be read in one glance: the shape of each page is its trim, the note beside it is
the typographic spec that trim solved.

    python tools/make_edition_sheet.py           # build/reports/editions-ladder.png

It reads build/editions/manifest.json, so run `make editions` first. Page 18 is
the first body page in every trim — the front matter is 17 pages by construction
(see tools/wonders/edition.py), so one page number works across the whole ladder.
"""
import json
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build" / "editions"
OUT = ROOT / "build" / "reports" / "editions-ladder.png"
FONT = "C:/Windows/Fonts/segoeui.ttf"
BOLD = "C:/Windows/Fonts/segoeuib.ttf"

PAGE_INDEX = 17          # the 18th page: the first body page in every trim
THUMB_H = 340
COLS = 3
CELL_W, CELL_H = 700, THUMB_H + 110
PAD = 28
HEADER_H = 104


def main() -> int:
    manifest = json.loads((BUILD / "manifest.json").read_text(encoding="utf-8"))

    rows = (len(manifest) + COLS - 1) // COLS
    width = PAD * 2 + COLS * CELL_W
    height = HEADER_H + PAD + rows * CELL_H + PAD
    sheet = Image.new("RGB", (width, height), "#ffffff")
    draw = ImageDraw.Draw(sheet)
    f_head = ImageFont.truetype(BOLD, 38)
    f_sub = ImageFont.truetype(FONT, 20)
    f_name = ImageFont.truetype(BOLD, 26)
    f_meta = ImageFont.truetype(FONT, 19)

    draw.text((PAD, 26), "256 Mathematical Wonders — the art editions: every trim, one page",
              font=f_head, fill="#111111")
    draw.text((PAD, 74), f"{len(manifest)} trims from the same manuscript. Page 18 of each, "
                         "at equal height; each PDF is build/editions/<trim>/<trim>.pdf",
              font=f_sub, fill="#555555")

    for index, spec in enumerate(manifest):
        name = spec["name"]
        pdf_path = BUILD / name / f"{name}.pdf"
        if not pdf_path.exists():
            continue
        doc = pdfium.PdfDocument(str(pdf_path))
        page = doc[min(PAGE_INDEX, len(doc) - 1)]
        _, page_h = page.get_size()
        thumb = page.render(scale=THUMB_H / page_h).to_pil().convert("RGB")

        col, row = index % COLS, index // COLS
        x = PAD + col * CELL_W
        y = HEADER_H + PAD + row * CELL_H

        draw.rectangle((x, y, x + thumb.width + 1, y + thumb.height + 1), outline="#bbbbbb")
        sheet.paste(thumb, (x + 1, y + 1))

        tx = x + thumb.width + 22
        draw.text((tx, y + 2), spec["label"], font=f_name, fill="#111111")
        pages = spec.get("pages_actual", spec["pages"])
        spine = spec.get("spine_actual_mm", spec["spine_mm"])
        detail = [
            f"{round(spec['w'])} × {round(spec['h'])} mm",
            f"{pages} pp · {spec['tier']} · {spec['per']}/page",
            f"spine {spine} mm · {spec.get('bytes', 0) / 1e6:.1f} MB",
            name,
        ]
        for line_index, line in enumerate(detail):
            draw.text((tx, y + 40 + line_index * 30), line, font=f_meta,
                      fill="#333333" if line_index < 3 else "#888888")
        doc.close()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT)
    print(f"{OUT.relative_to(ROOT)}  {sheet.width}×{sheet.height}px  "
          f"{OUT.stat().st_size / 1e6:.2f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
