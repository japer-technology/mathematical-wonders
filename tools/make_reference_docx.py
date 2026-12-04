"""Build templates/reference.docx: the Word style sheet every DOCX uses.

Pandoc copies styles from a reference document, so the Word edition inherits
real Word styles (Heading 1/2/3, Quote, Normal) rather than ad-hoc formatting.
Editors and proofreaders can then restyle the whole book from the style pane.

Usage: python tools/make_reference_docx.py [--force]
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
TARGET = TEMPLATES / "reference.docx"

INK = RGBColor(0x17, 0x15, 0x12)
ACCENT = RGBColor(0x7C, 0x1F, 0x24)
MUTED = RGBColor(0x6D, 0x66, 0x5D)
SERIF = "Libertinus Serif"


def pandoc() -> str:
    import shutil
    found = shutil.which("pandoc")
    if found:
        return found
    candidate = Path.home() / "AppData/Local/Pandoc/pandoc.exe"
    if candidate.exists():
        return str(candidate)
    raise SystemExit("pandoc not found")


def _normalise_zip(path: Path) -> None:
    """Rewrite a DOCX with fixed zip timestamps so rebuilds are byte-stable."""
    temporary = path.with_name(path.name + ".tmp")
    with zipfile.ZipFile(path) as source, zipfile.ZipFile(temporary, "w") as target:
        for info in source.infolist():
            entry = zipfile.ZipInfo(info.filename, date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = info.compress_type
            entry.external_attr = info.external_attr
            entry.internal_attr = info.internal_attr
            entry.create_system = info.create_system
            target.writestr(entry, source.read(info.filename))
    temporary.replace(path)


def build(force: bool = False) -> Path:
    if TARGET.exists() and not force:
        print(f"{TARGET} already exists (use --force to rebuild)")
        return TARGET
    TEMPLATES.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "base.docx"
        with base.open("wb") as handle:
            subprocess.run([pandoc(), "--print-default-data-file", "reference.docx"],
                           stdout=handle, check=True)
        document = Document(str(base))

        def set_font(style, size=None, bold=None, italic=None, color=None,
                     caps=None, spacing=None):
            style.font.name = SERIF
            if size is not None:
                style.font.size = Pt(size)
            if bold is not None:
                style.font.bold = bold
            if italic is not None:
                style.font.italic = italic
            if color is not None:
                style.font.color.rgb = color
            if caps is not None:
                style.font.all_caps = caps
            if spacing is not None:
                # character spacing in twentieths of a point
                style.element.get_or_add_rPr().append(
                    _spacing_element(spacing))

        from docx.oxml import OxmlElement

        def _spacing_element(value: int):
            element = OxmlElement("w:spacing")
            element.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val",
                        str(value))
            return element

        styles = document.styles

        normal = styles["Normal"]
        set_font(normal, size=10.5, color=INK)
        paragraph = normal.paragraph_format
        paragraph.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        paragraph.line_spacing = 1.16
        paragraph.space_after = Pt(6)
        paragraph.widow_control = True

        title = styles["Title"]
        set_font(title, size=30, bold=False, color=INK)

        subtitle = styles["Subtitle"]
        set_font(subtitle, size=13, italic=True, color=MUTED)

        h1 = styles["Heading 1"]
        set_font(h1, size=22, bold=False, color=INK)
        h1.paragraph_format.space_before = Pt(28)
        h1.paragraph_format.space_after = Pt(12)
        h1.paragraph_format.keep_with_next = True
        h1.paragraph_format.page_break_before = True

        h2 = styles["Heading 2"]
        set_font(h2, size=15, bold=False, color=INK)
        h2.paragraph_format.space_before = Pt(20)
        h2.paragraph_format.space_after = Pt(6)
        h2.paragraph_format.keep_with_next = True
        h2.paragraph_format.page_break_before = True

        h3 = styles["Heading 3"]
        set_font(h3, size=9, bold=False, color=ACCENT, caps=True)
        h3.paragraph_format.space_before = Pt(14)
        h3.paragraph_format.space_after = Pt(4)
        h3.paragraph_format.keep_with_next = True

        for name in ("Quote", "Block Text"):
            if name in [style.name for style in styles]:
                quote = styles[name]
                set_font(quote, italic=True, color=INK)
                quote.paragraph_format.left_indent = Cm(1.0)
                quote.paragraph_format.space_before = Pt(8)
                quote.paragraph_format.space_after = Pt(8)

        if "Body Text" in [style.name for style in styles]:
            body = styles["Body Text"]
            set_font(body, size=10.5, color=INK)
            body.paragraph_format.space_after = Pt(6)

        for section in document.sections:
            section.top_margin = Cm(2.0)
            section.bottom_margin = Cm(2.2)
            section.left_margin = Cm(2.2)
            section.right_margin = Cm(1.8)
            section.page_width = Cm(15.6)
            section.page_height = Cm(23.4)

        document.save(str(TARGET))
        _normalise_zip(TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return TARGET


if __name__ == "__main__":
    build(force="--force" in sys.argv)
