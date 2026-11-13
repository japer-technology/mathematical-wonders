"""Reading paths: what to read before what, and what each wonder unlocks.

The records carry two facts that no page currently uses: a difficulty from one to
five, and a list of prerequisites.  Together they form a directed graph, and this
view is that graph turned into something a reader can follow: starting points,
chains that climb, and bands by difficulty with the requirements shown.

Cycles are reported, not hidden.  If two records claim each other as
prerequisites, the page says so and the ordering falls back to difficulty and
year rather than inventing a sequence.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from . import _html

SPEC = {
    "id": "reading-paths",
    "grain": "corpus",
    "form": ("html",),
    "inputs": ("facets.difficulty", "facets.prerequisites?"),
    "outputs": ("html/paths/index.html",),
    "cost": "generated",
    "gate": "acyclic or cycles reported; every path entry links onward",
}

BANDS = ((2, "First steps", "no specialist machinery assumed"),
         (3, "The main road", "one solid idea at a time"),
         (4, "Further in", "comfort with the book's notation assumed"),
         (5, "At the edge", "the argument is the point, not the result"))


def _graph(ctx):
    entries = {e.id: e for e in ctx.book.entries}
    diff: dict[str, int] = {}
    prereq: dict[str, list[str]] = {}
    for entry in ctx.book.entries:
        record = ctx.record(entry.id)
        facets = record.facets if record is not None else {}
        diff[entry.id] = int(facets.get("difficulty") or 3)
        prereq[entry.id] = [p for p in (facets.get("prerequisites") or []) if p in entries]
    succ: dict[str, list[str]] = defaultdict(list)
    for eid, reqs in prereq.items():
        for p in reqs:
            succ[p].append(eid)
    for key in succ:
        succ[key].sort()
    return entries, diff, prereq, succ


def _cycles(entries, prereq) -> list[list[str]]:
    """Tarjan, iteratively, so a long chain cannot blow the stack."""
    index: dict[str, int] = {}
    low: dict[str, int] = {}
    on_stack: dict[str, bool] = {}
    stack: list[str] = []
    out: list[list[str]] = []
    counter = 0
    for root in sorted(entries):
        if root in index:
            continue
        work = [(root, 0)]
        while work:
            node, child_index = work.pop()
            if child_index == 0:
                index[node] = low[node] = counter
                counter += 1
                stack.append(node)
                on_stack[node] = True
            children = prereq.get(node, [])
            if child_index < len(children):
                work.append((node, child_index + 1))
                child = children[child_index]
                if child not in index:
                    work.append((child, 0))
                elif on_stack.get(child):
                    low[node] = min(low[node], index[child])
                continue
            if low[node] == index[node]:
                component = []
                while True:
                    popped = stack.pop()
                    on_stack[popped] = False
                    component.append(popped)
                    if popped == node:
                        break
                if len(component) > 1:
                    out.append(sorted(component))
                elif component and component[0] in prereq.get(component[0], []):
                    out.append(component)          # a self-prerequisite is a cycle too
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[node])
    return sorted(out)


def _depth(entries, prereq) -> dict[str, int]:
    """Longest prerequisite chain behind each wonder; cycles counted as depth 0."""
    depth: dict[str, int] = {}

    def visit(node, trail):
        if node in depth:
            return depth[node]
        if node in trail:
            return 0
        trail.add(node)
        best = 0
        for p in prereq.get(node, []):
            best = max(best, 1 + visit(p, trail))
        trail.discard(node)
        depth[node] = best
        return best

    for eid in sorted(entries):
        visit(eid, set())
    return depth


def _chain(start, succ, diff, limit=12):
    chain = [start]
    seen = {start}
    current = start
    while len(chain) < limit:
        options = [x for x in succ.get(current, []) if x not in seen]
        if not options:
            break
        options.sort(key=lambda x: (diff.get(x, 3), x))
        current = options[0]
        seen.add(current)
        chain.append(current)
    return chain


def _row(ctx, eid, entries, diff, prereq, succ, depth):
    entry = entries[eid]
    requires = prereq.get(eid, [])
    unlocks = len(succ.get(eid, []))
    bits = []
    if requires:
        bits.append("needs " + ", ".join(
            f'<a href="{_html.escape(ctx.href(f"w/{p}/"))}">{p}</a>' for p in requires))
    if unlocks:
        bits.append(f"unlocks {unlocks}")
    if depth.get(eid, 0):
        bits.append(f"depth {depth[eid]}")
    meta = " · ".join(bits) or "no prerequisites, no dependents"
    return (f'<li><span class="rp-diff" aria-label="difficulty {diff.get(eid, 3)} of 5">'
            f'{diff.get(eid, 3)}</span>'
            f'<a href="{_html.escape(ctx.href(f"w/{eid}/"))}">{eid} · {_html.escape(entry.title)}</a>'
            f'<span class="rp-meta">{meta}</span></li>')


def render(ctx) -> list[Path]:
    entries, diff, prereq, succ = _graph(ctx)
    cycles = _cycles(entries, prereq)
    depth = _depth(entries, prereq)
    roots = sorted(e for e in entries if not prereq.get(e))
    leaves = sorted(e for e in entries if not succ.get(e))

    cycle_note = ""
    if cycles:
        blocks = "".join(
            "<li>a cycle between " + ", ".join(
                f'<a href="{_html.escape(ctx.href(f"w/{e}/"))}">{e}</a>' for e in component) + "</li>"
            for component in cycles)
        cycle_note = (f'<section class="rp-cycles"><h2>Cycles</h2>'
                      f'<p>{len(cycles)} set{"" if len(cycles) == 1 else "s"} of records require each '
                      f'other. They are listed here rather than resolved by preference.</p>'
                      f'<ul>{blocks}</ul></section>')

    chains = []
    for root in sorted(roots, key=lambda e: (-depth.get(e, 0), diff.get(e, 3), e))[:5]:
        chain = _chain(root, succ, diff)
        if len(chain) >= 3:
            chains.append((root, chain))
    chain_blocks = "".join(
        '<ol class="rp-chain">' + "".join(
            f'<li><a href="{_html.escape(ctx.href(f"w/{e}/"))}">{e} · {_html.escape(entries[e].title)}</a></li>'
            for e in chain) + "</ol>"
        for _, chain in chains)

    bands = []
    for level, title, note in BANDS:
        members = sorted((e for e in entries if diff.get(e) == level),
                         key=lambda e: (depth.get(e, 0), e))
        if not members:
            continue
        items = "".join(_row(ctx, e, entries, diff, prereq, succ, depth) for e in members)
        bands.append(f'<section class="rp-band"><h2>{title} <span>difficulty {level} · {note} · '
                     f'{len(members)} wonders</span></h2><ul class="rp-list">{items}</ul></section>')

    body = f"""<article class="paths">
  <p class="entry-number">Ordering view · reading paths</p>
  <h1>Reading paths</h1>
  <p class="lead">{len(entries)} wonders, {sum(len(v) for v in prereq.values())} prerequisite links,
  {len(roots)} starting points and {len(leaves)} ends. Difficulty is a judgement recorded in
  the records, not a measurement; the prerequisite links are the book's own claim about
  what has to come first.</p>

  <section class="rp-start">
    <h2>Where to start</h2>
    <p>These wonders require nothing else in the book. They are the entrances.</p>
    <ul class="rp-list">{''.join(_row(ctx, e, entries, diff, prereq, succ, depth) for e in roots[:16])}</ul>
  </section>

  <section class="rp-chains">
    <h2>Chains</h2>
    <p>Five paths that climb, each beginning at a wonder with no prerequisites and
    following the dependency the book records.</p>
    {chain_blocks}
  </section>

  {''.join(bands)}

  {cycle_note}

  <nav class="entry-nav" aria-label="Ordering views">
    <a href="{ctx.href('timeline/')}">Timeline</a>
    <a href="{ctx.href('people/')}">People index</a>
    <a href="{ctx.href('graph/')}">Connection graph</a>
  </nav>
</article>"""

    html_text = _html.page(
        ctx,
        title=f"Reading paths — {ctx.book.title}",
        description=f"{len(roots)} starting points and five chains through the prerequisites recorded for each wonder.",
        canonical=ctx.url("paths/"), depth=1, body=body, page_class="wide",
    )
    target = ctx.site / "paths" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html_text, encoding="utf-8", newline="\n")
    return [target]
