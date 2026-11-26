"""The drawings in the Word edition.

Word cannot be handed an SVG through python-docx, so each drawing is rasterised
once into ``build/docx/img/`` and cached against its source. The rasteriser is
resvg, a Rust SVG renderer with a small Python binding; it honours the drawing's
``currentColor`` (which resolves to black, the ink the page prints) and needs
the root width/height stripped — resvg rejects the millimetre units the design
files carry, while the viewBox says everything the aspect ratio needs.

The marks go where a reader of the printed page expects them: a wonder's plate
under its formula, a part's emblem under its heading.
"""
from __future__ import annotations

import re
from pathlib import Path

from . import marks

DESIGN = Path(__file__).resolve().parents[2] / "design"

PLATE_PX = 600
EMBLEM_PX = 900

# "253. Nash equilibrium" and "I. Numbers & Foundations" — pandoc's headings.
WONDER = re.compile(r"^(\d{3})\.\s")
PART = re.compile(r"^([IVXLC]+)\.\s")


def _raster(svg_path: Path, png_path: Path, width: int) -> Path | None:
    """The drawing as a PNG, reused while the drawing is unchanged."""
    if not svg_path.exists():
        return None
    if png_path.exists() and png_path.stat().st_mtime >= svg_path.stat().st_mtime:
        return png_path
    try:
        import resvg_py
    except ImportError:  # pragma: no cover - build reports it plainly
        raise RuntimeError(
            "the Word edition needs resvg-py to draw the marks: "
            "uv pip install --python .venv/Scripts/python.exe resvg-py"
        ) from None
    svg = svg_path.read_text(encoding="utf-8")
    svg = re.sub(r'\s(?:width|height)="[^"]*"', "", svg, count=2)
    data = resvg_py.svg_to_bytes(svg_string=svg, width=width)
    png_path.parent.mkdir(parents=True, exist_ok=True)
    png_path.write_bytes(bytes(data))
    return png_path


def _figure_after(doc, anchor, png: Path, width_mm: float, caption: str = "") -> None:
    """A centred picture, and its caption, immediately after ``anchor``."""
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Mm, Pt

    picture = doc.add_paragraph()
    picture.alignment = WD_ALIGN_PARAGRAPH.CENTER
    picture.add_run().add_picture(str(png), width=Mm(width_mm))
    anchor._p.addnext(picture._p)
    if not caption:
        return
    note = doc.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = note.add_run(caption)
    run.italic = True
    run.font.size = Pt(9)
    picture._p.addnext(note._p)


def add_marks(docx_path: Path, book, cache: Path) -> int:
    """Draw every plate and emblem into the document; return how many went in."""
    from docx import Document

    doc = Document(str(docx_path))
    captions = marks.captions()
    added = 0
    # Take a snapshot: inserting paragraphs must not disturb the walk.
    for para in list(doc.paragraphs):
        style = para.style.name if para.style is not None else ""
        text = (para.text or "").strip()

        if style == "Heading 1":
            match = PART.match(text)
            if not match:
                continue
            numeral = match.group(1)
            png = _raster(DESIGN / "emblems" / f"part-{numeral}.svg",
                          cache / f"emblem-{numeral}.png", EMBLEM_PX)
            if png:
                _figure_after(doc, para, png, 62)
                added += 1
            continue

        if style != "Heading 2":
            continue
        match = WONDER.match(text)
        if not match:
            continue
        entry_id = match.group(1)
        png = _raster(DESIGN / "plates" / f"{entry_id}.svg",
                      cache / f"w{entry_id}.png", PLATE_PX)
        if not png:
            continue
        # The formula paragraph sits between the heading and the prose; the
        # plate belongs under the formula, as on the page.
        anchor = para
        later = para._p.getnext()
        if later is not None:
            from docx.text.paragraph import Paragraph

            following = Paragraph(later, para._parent)
            if "oMath" in following._p.xml:
                anchor = following
        _figure_after(doc, anchor, png, 52, captions.get(entry_id, ""))
        added += 1

    doc.save(str(docx_path))
    return added
