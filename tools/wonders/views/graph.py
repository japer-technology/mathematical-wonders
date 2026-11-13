"""The connection map: 256 wonders and the links the book draws between them.

Position is not a physical relaxation.  Across the page sits the part of the
book; down the page the date, with the years before 1600 compressed so that the
modern corpus is not a smear at the foot.  A line between two wonders is
therefore a connection that also crosses a boundary — a part, a century, or
both.  That makes the picture a projection rather than a portrait: it answers
"where do the links run?", which a force layout answers only by accident, and it
is identical on every build because it is computed, not simulated.

The SVG is a convenience.  The tables below it are the view: hubs, the largest
connected component, and the links that cross a part boundary.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path

from . import _html

SPEC = {
    "id": "connection-graph",
    "grain": "entry",
    "form": ("html", "svg"),
    "inputs": ("entry.connections",),
    "outputs": ("html/graph/index.html", "html/graph/graph.svg"),
    "cost": "generated",
    "gate": "deterministic layout; every edge is a link the book prints",
}

ERA_COLOUR = {
    "ancient": "#8c5a2b",
    "medieval": "#6b6f2f",
    "early-modern": "#2f6b5d",
    "enlightenment": "#2f5d8a",
    "nineteenth-century": "#6b3f8a",
    "modern": "#7c1f24",
    "contemporary": "#b08a3e",
    "unclassified": "#8d857a",
}
ERA_ORDER = list(ERA_COLOUR)

NUMERALS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII",
            "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI"]

WIDTH, HEIGHT = 1000, 1000
LEFT, RIGHT, TOP, BOTTOM = 66, 26, 58, 64
BREAK = 1600          # the year at which the vertical scale changes gear
UPPER_SHARE = 0.32    # what fraction of the height the years before BREAK get


def _edges(ctx):
    seen = set()
    out = []
    for entry in ctx.book.entries:
        for other in entry.meta.get("connections") or []:
            if other == entry.id or other not in ctx.book.by_id:
                continue
            pair = tuple(sorted((entry.id, other)))
            if pair in seen:
                continue
            seen.add(pair)
            out.append(pair)
    return sorted(out)


def _components(n: int, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    groups: dict[int, list[int]] = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return sorted(groups.values(), key=len, reverse=True)


def render(ctx) -> list[Path]:
    entries = sorted(ctx.book.entries, key=lambda e: e.id)
    ids = [e.id for e in entries]
    index = {eid: i for i, eid in enumerate(ids)}
    edges = [(index[u], index[v]) for u, v in _edges(ctx)]
    n = len(entries)

    degree = Counter()
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1

    numerals = sorted({str(e.part.get("numeral")) for e in entries},
                      key=lambda s: NUMERALS.index(s) if s in NUMERALS else 99)
    column = {numeral: i for i, numeral in enumerate(numerals)}
    span = (WIDTH - LEFT - RIGHT) / max(len(numerals), 1)
    column_x = {numeral: LEFT + span * (i + 0.5) for numeral, i in column.items()}

    years = [(ctx.record(e.id).year if ctx.record(e.id) else None) for e in entries]
    known = [y for y in years if y is not None] or [0]
    low, high = min(known), max(known)
    usable = HEIGHT - TOP - BOTTOM

    def y_of(year):
        if year is None:
            return TOP + usable + 24
        if year <= BREAK:
            frac = (year - low) / max(BREAK - low, 1)
            return TOP + usable * UPPER_SHARE * frac
        frac = (year - BREAK) / max(high - BREAK, 1)
        return TOP + usable * UPPER_SHARE + usable * (1 - UPPER_SHARE) * frac

    # deterministic scatter within a column so coincident dates stay visible
    counters: Counter = Counter()
    xs, ys = [], []
    for i, entry in enumerate(entries):
        numeral = str(entry.part.get("numeral"))
        k = counters[numeral]
        counters[numeral] += 1
        dx = ((k * 7) % 11 - 5) * 1.5
        dy = ((k * 5) % 7 - 3) * 2.2
        xs.append(column_x[numeral] + dx)
        ys.append(y_of(years[i]) + dy)

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" '
           f'style="width:100%;height:auto" '
           f'aria-label="Connection map of {n} wonders and {len(edges)} links. '
           f'Across: the part of the book. Down: the date. A table of hubs follows.">',
           '<style>'
           '.cg-rule line{stroke:#e3dbcd;stroke-width:.8}'
           '.cg-rule .cg-break{stroke:#b9ad99;stroke-width:1.5}'
           '.cg-rule text{font:10px system-ui,sans-serif;fill:#6d665d}'
           '.cg-edges line{stroke:#b7ad9c;stroke-width:.6;stroke-opacity:.38}'
           '.cg-nodes circle{stroke:#fbf8f2;stroke-width:.7}'
           '.cg-label{font:9px system-ui,sans-serif;fill:#6d665d}'
           '@media (prefers-color-scheme:dark){'
           '.cg-rule line{stroke:#262d34}'
           '.cg-rule .cg-break{stroke:#3d464f}'
           '.cg-rule text{fill:#98a0a8}'
           '.cg-edges line{stroke:#3a424b}'
           '.cg-nodes circle{stroke:#14161a}'
           '.cg-label{fill:#98a0a8}'
           '}'
           '</style>']

    svg.append('<g class="cg-rule">')
    for numeral in numerals:
        x = column_x[numeral]
        svg.append(f'<line x1="{x:.1f}" y1="{TOP - 12}" x2="{x:.1f}" y2="{HEIGHT - BOTTOM + 8}"/>')
        svg.append(f'<text x="{x:.1f}" y="{TOP - 22}" text-anchor="middle">{numeral}</text>')
    ancient_ticks = [-2000, -1000, 1, 500, 1000]
    modern_ticks = [t for t in range(1600, 1961, 50) if t <= high]
    if high > 1960:
        modern_ticks.append(high)
    for tick in ancient_ticks + modern_ticks:
        y = y_of(tick)
        label = f"{abs(tick)} BCE" if tick < 0 else ("1 CE" if tick == 1 else str(tick))
        klass = "cg-break" if tick == BREAK else ""
        svg.append(f'<line x1="{LEFT - 8}" y1="{y:.1f}" x2="{WIDTH - RIGHT}" y2="{y:.1f}" class="{klass}"/>')
        svg.append(f'<text x="{LEFT - 12}" y="{y + 3:.1f}" text-anchor="end">{label}</text>')
    svg.append(f'<text x="{LEFT - 12}" y="{TOP + usable + 27:.1f}" text-anchor="end" '
               f'class="cg-undated">undated</text>')
    svg.append("</g>")

    svg.append('<g class="cg-edges">')
    for u, v in edges:
        svg.append(f'<line x1="{xs[u]:.1f}" y1="{ys[u]:.1f}" x2="{xs[v]:.1f}" y2="{ys[v]:.1f}"/>')
    svg.append("</g>")

    svg.append('<g class="cg-nodes">')
    for i, entry in enumerate(entries):
        record = ctx.record(entry.id)
        era = record.era if record is not None else "unclassified"
        radius = 3.0 + 0.9 * degree.get(i, 0) ** 0.5
        display = record.chronology.get("display", "unknown") if record else "unknown"
        label = f"{entry.id} · {entry.title} · {display} · {era}"
        svg.append(
            f'<a href="{_html.escape(ctx.href(f"w/{entry.id}/"))}">'
            f'<title>{_html.escape(label)}</title>'
            f'<circle cx="{xs[i]:.1f}" cy="{ys[i]:.1f}" r="{radius:.1f}" '
            f'fill="{ERA_COLOUR.get(era, ERA_COLOUR["unclassified"])}"/></a>'
        )
    for i, entry in enumerate(entries):
        if degree.get(i, 0) >= 6:
            svg.append(f'<text x="{xs[i] + 7:.1f}" y="{ys[i] + 3:.1f}" class="cg-label">{entry.id}</text>')
    svg.append("</g></svg>")
    svg_text = "".join(svg)

    groups = _components(n, edges)
    hubs = sorted(range(n), key=lambda i: (-degree.get(i, 0), ids[i]))[:12]
    cross = sum(1 for u, v in edges if entries[u].part.get("numeral") != entries[v].part.get("numeral"))
    era_counts = Counter((ctx.record(e.id).era if ctx.record(e.id) else "unclassified") for e in entries)

    hub_rows = "".join(
        f'<tr><td class="cg-degree">{degree.get(i, 0)}</td>'
        f'<td><a href="{_html.escape(ctx.href(f"w/{ids[i]}/"))}">{ids[i]} · {_html.escape(entries[i].title)}</a></td>'
        f'<td>{_html.escape(str(entries[i].part.get("numeral", "")))}</td></tr>' for i in hubs
    )
    legend = "".join(
        f'<li><span class="cg-key" style="background:{ERA_COLOUR[era]}"></span>'
        f'{era} · {era_counts[era]}</li>' for era in ERA_ORDER if era_counts.get(era))

    body = f"""<article class="graph">
  <p class="entry-number">Ordering view · connections</p>
  <h1>The connection map</h1>
  <p class="lead">{n} wonders, {len(edges)} links, {len(groups)} connected
  component{'' if len(groups) == 1 else 's'}. A line joins two wonders when either entry names
  the other in its connections. Across the page is the part of the book; down the page is
  the date, with the years before 1600 compressed into the upper third. {cross} of the
  {len(edges)} links cross a part boundary, which is the reason to draw it: the book's
  argument does not run along its own table of contents.</p>
  <figure class="cg-figure">
    {svg_text}
    <figcaption>Each dot is a wonder: part across, date down, size by number of links,
    colour by era. Only hubs are labelled; every dot links to its entry.</figcaption>
  </figure>
  <ul class="cg-legend">{legend}</ul>

  <section class="cg-hubs">
    <h2>Hubs</h2>
    <table><thead><tr><th class="cg-degree">Links</th><th>Wonder</th><th>Part</th></tr></thead>
    <tbody>{hub_rows}</tbody></table>
  </section>

  <p class="cg-note">The largest component holds {len(groups[0])} wonders. The picture is
  computed from the records on every build, never drawn by hand, and identical each time.</p>

  <nav class="entry-nav" aria-label="Ordering views">
    <a href="{ctx.href('timeline/')}">Timeline</a>
    <a href="{ctx.href('people/')}">People index</a>
    <a href="{ctx.href('paths/')}">Reading paths</a>
  </nav>
</article>"""

    html_text = _html.page(
        ctx,
        title=f"The connection map — {ctx.book.title}",
        description=f"{n} wonders and {len(edges)} links: part across, date down.",
        canonical=ctx.url("graph/"), depth=1, body=body, page_class="wide",
    )

    written: list[Path] = []
    for route, text in (("graph/index.html", html_text), ("graph/graph.svg", svg_text)):
        target = ctx.site / route
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
        written.append(target)
    return written
