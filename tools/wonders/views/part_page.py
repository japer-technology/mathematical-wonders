"""One page per part: the sixteen wonders, in order, with their dates."""
from __future__ import annotations

from pathlib import Path

from . import _html

SPEC = {
    "id": "part-page",
    "grain": "part",
    "form": ("html",),
    "inputs": ("chronology.display",),
    "outputs": ("html/parts/*/index.html",),
    "cost": "generated",
    "gate": "16 pages, each listing its wonders",
}


def _row(ctx, entry) -> str:
    record = ctx.record(entry.id)
    date = ""
    if record is not None and record.chronology.get("status") != "unknown":
        date = _html.escape(str(record.chronology.get("display") or ""))
    return (f'<li><span class="part-row">'
            f'<a href="{ctx.href(f"w/{entry.id}/")}">{entry.id} · {_html.escape(entry.title)}</a>'
            f'<span class="part-date">{date}</span></span>'
            f'<span class="part-summary">{_html.escape(_html.plain(entry.summary or ""))}</span></li>')


def render(ctx) -> list[Path]:
    written: list[Path] = []
    for part in ctx.book.parts:
        numeral = part["numeral"]
        entries = ctx.book.entries_in(numeral)
        if not entries:
            continue
        items = "\n      ".join(_row(ctx, e) for e in entries)
        emblem = _html.inline_svg(
            _html.DESIGN / "emblems" / f"part-{numeral}.svg",
            f"The sixteen marks of Part {numeral}, arranged in a ring.")
        emblem_html = (f'<figure class="part-emblem">\n    {emblem}\n  </figure>'
                       if emblem else "")
        body = f"""<article class="part">
  <p class="entry-number">Part {_html.escape(numeral)}</p>
  <h1>{_html.escape(str(part.get('title', '')))}</h1>
  {emblem_html}
  <p class="part-intro">Sixteen wonders, in the order the book presents them.</p>
  <ol class="part-list">
      {items}
  </ol>
  <nav class="entry-nav" aria-label="Parts">
    <a href="../../catalogue.html">Catalogue</a>
    <a href="../../index.html">Read the book</a>
  </nav>
</article>"""
        canonical = ctx.url(f"parts/{part['slug']}/")
        html_text = _html.page(
            ctx, title=f"Part {numeral} · {part.get('title', '')} — {ctx.book.title}",
            description=f"Part {numeral} of {ctx.book.title}: {part.get('title', '')}.",
            canonical=canonical, depth=2, body=body,
        )
        target = ctx.site / "parts" / part["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html_text, encoding="utf-8", newline="\n")
        written.append(target)
    return written
