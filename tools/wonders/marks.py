"""The drawings from design/, inlined into assembled HTML.

One place decides how a drawing becomes markup: the plate a wonder carries, the
emblem a part carries, and the decoration pass that puts them into the book
HTML and the single-file edition. Both are drawn in currentColor, so they take
the page's ink in either theme; the drawing's own millimetre size is dropped and
the stylesheet sizes them.

Nothing here imports the rest of the package: build.py and the view layer both
use it, and the view layer already imports build.
"""
from __future__ import annotations

import html as _html
import re
from functools import lru_cache
from pathlib import Path

import yaml

DESIGN = Path(__file__).resolve().parents[2] / "design"


@lru_cache(maxsize=1)
def captions() -> dict[str, str]:
    """The authored captions, by entry id. A mark without one is not placed."""
    path = DESIGN / "plate-captions.yaml"
    if not path.exists():
        return {}
    return {str(k): str(v) for k, v in
            (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).items()}


def clean(path: Path, label: str) -> str:
    """A drawing's markup, sized and coloured by the page, named for a reader."""
    if not path.exists():
        return ""
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    open_tag = re.search(r"<svg\b[^>]*>", svg, re.S)
    if not open_tag:
        return ""
    tag = open_tag.group(0)
    tag = re.sub(r'\s(?:width|height)="[^"]*"', "", tag)
    tag = re.sub(r'\sstyle="[^"]*"', "", tag)
    if re.search(r'\saria-label="[^"]*"', tag):
        tag = re.sub(r'\saria-label="[^"]*"', f' aria-label="{_html.escape(label, quote=True)}"', tag, count=1)
    else:
        tag = tag.replace("<svg", f'<svg aria-label="{_html.escape(label, quote=True)}"', 1)
    if " role=" not in tag:
        tag = tag.replace("<svg", '<svg role="img"', 1)
    return (svg[:open_tag.start()] + tag + svg[open_tag.end():]).strip()


def mark(entry_id: str, small: bool = False) -> str:
    """Just the wonder's drawing, for a list row; the caption stays the title.

    ``small`` takes the 14 mm master, whose strokes were weighted for display at
    a couple of centimetres — the 40 mm master's hairlines disappear there.
    """
    caption = captions().get(entry_id, "")
    if not caption:
        return ""
    name = f"{entry_id}-small.svg" if small else f"{entry_id}.svg"
    return clean(DESIGN / "plates" / name, caption)


def plate(entry_id: str) -> str:
    """The wonder's mark as a figure, or nothing when it has no caption."""
    svg = mark(entry_id)
    if not svg:
        return ""
    return (f'<figure class="entry-plate">\n{svg}\n'
            f'<figcaption>{_html.escape(captions()[entry_id])}</figcaption>\n</figure>')


def emblem(numeral: str, small: bool = False) -> str:
    """The part's emblem: a ring of that part's sixteen marks.

    ``small`` takes the variant drawn for a screen: the ring and the marks
    carry the stroke weight they would need printed at a tenth of the size, or
    the wreath reads as a smudge at thumbnail size.
    """
    name = f"part-{numeral}-small.svg" if small else f"part-{numeral}.svg"
    svg = clean(DESIGN / "emblems" / name,
                f"The sixteen marks of Part {numeral}, arranged in a ring.")
    if not svg:
        return ""
    return f'<figure class="part-emblem">\n{svg}\n</figure>'


def decorate(html: str, part_slugs: dict[str, str]) -> str:
    """Put every mark and emblem into assembled book HTML.

    ``part_slugs`` maps a heading slug (``part-i``) to the numeral (``I``).
    A wonder's plate follows its formula — the first paragraph after the
    ``<h2 id="wNNN">`` heading — so the page reads title, formula, mark.
    """
    def plate_sub(match: re.Match) -> str:
        return match.group(0) + "\n" + plate(match.group("id"))

    html = re.sub(
        r'(<h2 id="w(?P<id>\d{3})">[^<]*</h2>\s*(?:<p>.*?</p>)?)',
        plate_sub, html, flags=re.S)

    def emblem_sub(match: re.Match) -> str:
        numeral = part_slugs.get(match.group("slug"))
        return match.group(0) + ("\n" + emblem(numeral) if numeral else "")

    html = re.sub(
        r'<h1 id="part-(?P<slug>[a-z0-9-]+)">[^<]*</h1>',
        emblem_sub, html, flags=re.S)
    return html


def decorate_sections(html: str, part_slugs: dict[str, str]) -> str:
    """The same, for XHTML that pandoc has already wrapped in sections.

    In the EPUB every entry is ``<section id="w253" class="level2">`` with an
    unadorned ``<h2>`` inside, and every part ``<section id="part-i">`` with an
    ``<h1>``; the ids live on the section, so the heading pattern differs.
    """
    def plate_sub(match: re.Match) -> str:
        return match.group(0) + "\n" + plate(match.group("id"))

    html = re.sub(
        r'<section id="w(?P<id>\d{3})"[^>]*>\s*<h2>[^<]*</h2>',
        plate_sub, html)

    def emblem_sub(match: re.Match) -> str:
        numeral = part_slugs.get(match.group("slug"))
        return match.group(0) + ("\n" + emblem(numeral) if numeral else "")

    html = re.sub(
        r'<section id="part-(?P<slug>[a-z0-9-]+)"[^>]*>\s*<h1>[^<]*</h1>',
        emblem_sub, html)
    return html
