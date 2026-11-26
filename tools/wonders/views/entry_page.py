"""One page per wonder, at both the short and the readable path.

The page is generated from the entry and its record: the expression, the mark,
the date, the body exactly as the book prints it, the symbol table, the
connections, the citation, and the neighbouring wonders.  It reads without
scripts; mathematics is MathML, and the plate is inline SVG so it inherits the
page's colour in either theme.
"""
from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import yaml

from . import _html

DESIGN = Path(__file__).resolve().parents[3] / "design"

SPEC = {
    "id": "entry-page",
    "grain": "entry",
    "form": ("html",),
    "inputs": ("chronology.display", "facets.themes"),
    "outputs": ("html/w/*/index.html", "html/wonders/*/index.html"),
    "cost": "generated",
    "gate": "resolves without JavaScript; canonical URL declared",
}


def _expression(entry) -> str:
    expression = entry.expression or {}
    kind = expression.get("kind")
    latex = (expression.get("latex") or "").strip()
    source = (expression.get("source") or "").strip()
    if kind in ("math", "mixed") and latex:
        return f'<div class="entry-expression">{_html.display_math(latex)}</div>'
    if source:
        return f'<div class="entry-expression proposition">{_html.escape(source)}</div>'
    return ""


@lru_cache(maxsize=1)
def _captions() -> dict[str, str]:
    path = DESIGN / "plate-captions.yaml"
    if not path.exists():
        return {}
    return {str(k): str(v) for k, v in (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).items()}


@lru_cache(maxsize=256)
def _plate_markup(entry_id: str) -> str:
    """The wonder's mark, inline, sized by the stylesheet."""
    caption = _captions().get(entry_id, "")
    if not caption:
        return ""            # a mark without a caption is not placed
    return _html.inline_svg(DESIGN / "plates" / f"{entry_id}.svg", caption)


def _plate(entry) -> str:
    caption = _captions().get(entry.id, "")
    svg = _plate_markup(entry.id)
    if not svg:
        return ""
    return (f'<figure class="entry-plate">\n    {svg}\n'
            f'    <figcaption>{_html.escape(caption)}</figcaption>\n  </figure>')


def _symbols(entry) -> str:
    rows = entry.meta.get("symbols") or []
    if not rows:
        return ""
    body = "\n".join(
        f"      <tr><td><code>{_html.escape(str(s.get('symbol', '')))}</code></td>"
        f"<td>{_html.escape(str(s.get('meaning', '')))}</td></tr>"
        for s in rows
    )
    return (f'<section class="entry-symbols">\n'
            f'    <h2>Symbols at a glance</h2>\n'
            f'    <table>\n      <thead><tr><th>Symbol</th><th>Meaning</th></tr></thead>\n'
            f'      <tbody>\n{body}\n      </tbody>\n    </table>\n  </section>')


def _connections(ctx, entry) -> str:
    ids = entry.meta.get("connections") or []
    if not ids:
        return ""
    items = []
    for cid in ids:
        other = ctx.book.by_id.get(cid)
        if other is None:
            continue
        items.append(f'<li><a href="{ctx.href(f"w/{cid}/")}">{cid}</a> · '
                     f'{_html.escape(other.title)}</li>')
    if not items:
        return ""
    return ('<section class="entry-next">\n    <h2>Connected wonders</h2>\n    <ul>\n      '
            + "\n      ".join(items) + "\n    </ul>\n  </section>")


def _sources(ctx, entry) -> str:
    from . import _bib
    record = ctx.record(entry.id)
    if record is None:
        return ""
    catalogue = _bib.load()
    items = []
    for key in _bib.keys_for(record):
        item = catalogue.get(key)
        if item is None:
            continue
        items.append(f"<li>{_bib.format_html(item)}</li>")
    if not items:
        return ""
    return ('<section class="entry-sources">\n    <h2>Sources</h2>\n    <ul>\n      '
            + "\n      ".join(items) + "\n    </ul>\n  </section>")


def _nav(ctx, entry) -> str:
    index = ctx.book.entries.index(entry)
    prev = ctx.book.entries[index - 1] if index > 0 else None
    nxt = ctx.book.entries[index + 1] if index + 1 < len(ctx.book.entries) else None
    left = (f'<a rel="prev" href="{ctx.href(f"w/{prev.id}/")}">← {prev.id} {_html.escape(prev.title)}</a>'
            if prev else "<span></span>")
    right = (f'<a rel="next" href="{ctx.href(f"w/{nxt.id}/")}">{nxt.id} {_html.escape(nxt.title)} →</a>'
             if nxt else "<span></span>")
    return f'<nav class="entry-nav" aria-label="Neighbouring wonders">{left}{right}</nav>'


def _date(ctx, entry) -> str:
    record = ctx.record(entry.id)
    if record is None:
        return ""
    chron = record.chronology
    if chron.get("status") == "unknown":
        return ""
    display = _html.escape(str(chron.get("display") or ""))
    region = (chron.get("region") or "").strip()
    label = f"{display}"
    if region:
        label += f" · {_html.escape(region)}"
    return f'<p class="entry-date"><time>{label}</time></p>'


def _render(ctx, entry) -> list[Path]:
    body_html = _html.markdown_to_html(entry.body)
    # Internal anchors become real routes on a single-entry page.
    body_html = re.sub(r'href="#w(\d{3})"', lambda m: f'href="{ctx.href(f"w/{m.group(1)}/")}"', body_html)

    canonical = ctx.url(f"wonders/{entry.id}-{entry.slug}/")
    part = entry.part
    title = f"{entry.id} · {entry.title} — {ctx.book.title}"
    page_body = f"""<article class="entry">
  <p class="entry-number">Wonder {entry.id} · Part {_html.escape(str(part.get('numeral', '')))} · {_html.escape(str(part.get('title', '')))}</p>
  <h1>{_html.escape(entry.title)}</h1>
  {_date(ctx, entry)}
  {_expression(entry)}
  {_plate(entry)}
  <div class="entry-body">
{body_html}
  </div>
  {_symbols(entry)}
  {_sources(ctx, entry)}
  {_connections(ctx, entry)}
  <section class="entry-cite">
    <h2>Cite this entry</h2>
    <p><a href="cite.bib">BibTeX</a> · <a href="cite.json">JSON-LD</a> · canonical URL <a href="{_html.escape(canonical)}">{_html.escape(canonical)}</a></p>
  </section>
  {_nav(ctx, entry)}
</article>"""

    html_text = _html.page(
        ctx, title=title, description=entry.summary or entry.title,
        canonical=canonical, depth=2, body=page_body,
    )

    written: list[Path] = []
    for route in (f"w/{entry.id}", f"wonders/{entry.id}-{entry.slug}"):
        target = ctx.site / route / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html_text, encoding="utf-8", newline="\n")
        written.append(target)
    return written


def render(ctx) -> list[Path]:
    entries = list(ctx.book.entries)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda e: _render(ctx, e), entries))
    return [path for group in results for path in group]
