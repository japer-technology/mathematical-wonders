"""The timeline: every dated wonder, on an axis that admits the gaps.

Two panels, because the corpus is not one distribution.  Before 1500 there are
seventeen dated wonders spread over two thousand years; after 1500 there are two
hundred and twenty-eight, ninety-two of them in the twentieth century alone.  A
single linear axis would crush the first panel and bury the second, so the panels
carry different scales and say so.

Within a panel the horizontal axis is the year and the vertical is only stacking:
marks that would collide are lifted, so the height of the band is a density, not a
value.  Nothing is drawn that is not in a record.  A wonder with no date is listed
as undated rather than placed at a guess, and the table beneath the figure carries
every fact the figure encodes.
"""
from __future__ import annotations

from pathlib import Path

from . import _html

SPEC = {
    "id": "timeline",
    "grain": "corpus",
    "form": ("html", "svg"),
    "inputs": ("chronology.display", "chronology.status", "chronology.precision"),
    "outputs": ("html/timeline/index.html", "html/timeline/timeline.svg"),
    "cost": "generated",
    "gate": "every mark has a record; two panels; each scale is labelled",
}

WIDTH = 960
LEFT = 58
RIGHT = 24
BIN = 6.0        # px of horizontal space per stacking slot
RISE = 5.2       # px each stacked mark is lifted


def _dated(ctx):
    rows = []
    for entry in ctx.book.entries:
        record = ctx.record(entry.id)
        if record is None:
            continue
        chron = record.chronology
        rows.append({
            "entry": entry,
            "record": record,
            "year": chron.get("first"),
            "display": str(chron.get("display") or "unknown"),
            "status": str(chron.get("status") or "unknown"),
            "precision": str(chron.get("precision") or "unknown"),
            "region": str(chron.get("region") or ""),
        })
    dated = sorted((r for r in rows if r["year"] is not None),
                   key=lambda r: (r["year"], r["entry"].id))
    undated = sorted((r for r in rows if r["year"] is None),
                     key=lambda r: r["entry"].id)
    return dated, undated


def _mark(x, y, status, href, label, size=4.0):
    """One wonder.  Shape and fill both encode status, so colour is never alone."""
    head = f'<a href="{_html.escape(href)}"><title>{_html.escape(label)}</title>'
    s = size
    if status == "attested":
        shape = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" class="tl-attested"/>'
    elif status == "attributed":
        shape = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" class="tl-attributed"/>'
    elif status == "disputed":
        shape = (f'<rect x="{x - s:.1f}" y="{y - s:.1f}" width="{2 * s}" '
                 f'height="{2 * s}" class="tl-disputed"/>')
    elif status == "traditional":
        shape = (f'<path d="M{x:.1f},{y - s:.1f} L{x + s:.1f},{y + s:.1f} '
                 f'L{x - s:.1f},{y + s:.1f} Z" class="tl-traditional"/>')
    else:
        shape = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s / 2}" class="tl-unknown"/>'
    return head + shape + "</a>"


def _panel(rows, low, high, ticks, title, href, top, tick_every=None):
    """One panel: a year axis with marks stacked where they collide."""
    x0, x1 = LEFT, WIDTH - RIGHT
    span = high - low

    def x_of(year):
        return x0 + (year - low) / span * (x1 - x0)

    axis_y = top + 8
    parts = [f'<text x="{x0}" y="{top - 4}" class="tl-panel-title">{_html.escape(title)}</text>']
    parts.append(f'<line x1="{x0}" y1="{axis_y}" x2="{x1}" y2="{axis_y}" class="tl-axis-line"/>')
    for tick in ticks:
        x = x_of(tick)
        parts.append(f'<line x1="{x:.1f}" y1="{axis_y}" x2="{x:.1f}" y2="{axis_y + 5}" class="tl-axis-line"/>')
        parts.append(f'<text x="{x:.1f}" y="{axis_y + 18}" text-anchor="middle">{_html.escape(_year_label(tick))}</text>')

    bins: dict[int, int] = {}
    marks = []
    deepest = 0
    for row in rows:
        year = row["year"]
        if year < low or year > high:
            continue
        x = x_of(year)
        slot = int((x - x0) // BIN)
        level = bins.get(slot, 0)
        bins[slot] = level + 1
        deepest = max(deepest, level + 1)
        y = axis_y - 7 - RISE * level
        label = f'{row["entry"].id} · {row["entry"].title} · {row["display"]} · {row["status"]}'
        marks.append(_mark(x, y, row["status"], href(row["entry"]), label))
    height = 26 + RISE * deepest
    return "".join(parts) + "".join(marks), int(height)


def _year_label(year: int) -> str:
    if year < 0:
        return f"{abs(year)} BCE"
    return "1 CE" if year == 0 else str(year)


def _legend() -> str:
    items = [
        ("attested", "a surviving document attests the date"),
        ("attributed", "the conventional attribution"),
        ("disputed", "contested in the literature"),
        ("traditional", "legend, not evidence"),
    ]
    out = "".join(
        f'<li><span class="tl-key tl-key-{status}" aria-hidden="true"></span>{status} — {meaning}</li>'
        for status, meaning in items)
    return f'<ul class="tl-legend">{out}</ul>'


def _table(dated, href) -> str:
    rows = []
    for row in dated:
        entry = row["entry"]
        basis = str(row["record"].chronology.get("basis") or "")
        cell = ("<code>unverified</code>" if basis in ("", "unverified")
                else f"<code>{_html.escape(basis)}</code>")
        region = f' · {_html.escape(row["region"])}' if row["region"] else ""
        rows.append(
            f'<tr><td class="tl-year">{_html.escape(row["display"])}</td>'
            f'<td><a href="{_html.escape(href(entry))}">{entry.id} · {_html.escape(entry.title)}</a>{region}</td>'
            f'<td>{_html.escape(row["status"])}</td>'
            f'<td>{_html.escape(row["precision"])}</td>'
            f'<td>{cell}</td></tr>')
    return ('<table class="tl-table"><thead><tr><th>Date</th><th>Wonder</th>'
            '<th>Status</th><th>Precision</th><th>Basis</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table>")


def _undated(undated, href) -> str:
    if not undated:
        return ""
    items = "".join(
        f'<li><a href="{_html.escape(href(r["entry"]))}">{r["entry"].id} · '
        f'{_html.escape(r["entry"].title)}</a></li>' for r in undated)
    return (f'<section class="tl-undated"><h2>Without a date</h2>'
            f'<p>{len(undated)} wonders carry no defensible date in the record. They are not '
            f'placed on the axis at a guess; they wait here until the research is done.</p>'
            f'<ul>{items}</ul></section>')


def render(ctx) -> list[Path]:
    dated, undated = _dated(ctx)
    href = lambda entry: ctx.href(f"w/{entry.id}/")

    early = [r for r in dated if r["year"] < 1500]
    late = [r for r in dated if r["year"] >= 1500]

    panel_a, height_a = _panel(
        early, -2100, 1560, [-2000, -1500, -1000, -500, 0, 500, 1000, 1500],
        f"Before 1500 — {len(early)} wonders", href, top=30)
    panel_b, height_b = _panel(
        late, 1490, 2010, list(range(1500, 2001, 50)),
        f"1500 to the present — {len(late)} wonders", href, top=30)

    gap = 34
    height = 16 + height_a + gap + height_b + 16
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img"
  style="width:100%;height:auto"
  aria-label="Timeline in two panels. Before 1500: {len(early)} wonders. 1500 to the present: {len(late)} wonders. Each mark is a wonder; the table below lists them all.">
  <style>
    .tl-axis-line {{ stroke: #c9c1b4; stroke-width: 1; }}
    .tl-panel-title {{ font: 600 10px system-ui, sans-serif; fill: #6d665d; letter-spacing: .14em; text-transform: uppercase; }}
    text {{ font: 11px system-ui, sans-serif; fill: #6d665d; }}
    .tl-attested {{ fill: #7c1f24; stroke: none; }}
    .tl-attributed {{ fill: none; stroke: #7c1f24; stroke-width: 1.4; }}
    .tl-disputed {{ fill: none; stroke: #2f5d8a; stroke-width: 1.4; }}
    .tl-traditional {{ fill: #b08a3e; stroke: none; }}
    .tl-unknown {{ fill: #8d857a; stroke: none; }}
    a:hover circle, a:focus circle {{ stroke: #171512; stroke-width: 1.6; }}
    @media (prefers-color-scheme: dark) {{
      .tl-axis-line {{ stroke: #3a424b; }}
      text {{ fill: #b9c0c7; }}
      .tl-panel-title {{ fill: #8d949c; }}
      .tl-attested {{ fill: #e0797f; }}
      .tl-attributed {{ stroke: #e0797f; }}
      .tl-disputed {{ stroke: #7aa7d4; }}
      .tl-traditional {{ fill: #d8ab57; }}
      .tl-unknown {{ fill: #9aa2aa; }}
      a:hover circle, a:focus circle {{ stroke: #eae6dc; }}
    }}
  </style>
  <g transform="translate(0,10)">{panel_a}</g>
  <g transform="translate(0,{10 + height_a + gap})">{panel_b}</g>
</svg>"""

    counts = {}
    for row in dated:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    summary = ", ".join(f"{counts[s]} {s}" for s in
                        ("attested", "attributed", "disputed", "traditional") if s in counts)

    body = f"""<article class="timeline">
  <p class="entry-number">Ordering view · chronology</p>
  <h1>The timeline</h1>
  <p class="lead">{len(dated)} of {len(ctx.book.entries)} wonders carry a date in the record:
  {summary}. The panels have different scales — two thousand years above, five hundred
  below — because the corpus does. A date's status is the historical standing of the date
  itself, not the strength of the evidence behind the result; the basis column names the
  work that carries it.</p>
  <figure class="tl-figure">
    {svg}
    <figcaption>Horizontal position is the year; height is only stacking, so a tall band
    means many wonders in a short span. Filled circles are attested dates, open circles
    attributed, squares disputed, triangles traditional. Every mark links to its wonder.</figcaption>
  </figure>
  {_legend()}
  <section class="tl-list">
    <h2>In order</h2>
    <div class="tl-scroll">
    {_table(dated, href)}
    </div>
  </section>
  {_undated(undated, href)}
  <nav class="entry-nav" aria-label="Ordering views">
    <a href="{ctx.href('people/')}">People index</a>
    <a href="{ctx.href('graph/')}">Connection map</a>
    <a href="{ctx.href('paths/')}">Reading paths</a>
  </nav>
</article>"""

    html_text = _html.page(
        ctx,
        title=f"The timeline — {ctx.book.title}",
        description=f"{len(dated)} dated wonders in chronological order, with the status and basis of every date.",
        canonical=ctx.url("timeline/"), depth=1, body=body, page_class="wide",
    )

    written: list[Path] = []
    for route, text in (("timeline/index.html", html_text), ("timeline/timeline.svg", svg)):
        target = ctx.site / route
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
        written.append(target)
    return written
