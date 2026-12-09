"""mw.html — the book as one application.

One file, no ceiling.  The shell paints immediately; behind it sits a data
island carrying every wonder, its rendered mathematics, its record and its
people; a router reads the query string and renders the view that answers it.

The routes are the QR vocabulary: ``?w=067`` for a wonder, ``?pt=5`` for a
part, ``?a=leonhard-euler`` for a person, ``?y=1748`` for a year, ``?fc`` for
the cover, with ``?pl`` and ``?wr`` reserved for plates and Wolfram resources
and answering honestly until those records exist.

This is the one artefact in the project that requires a script, which is why
the static offline edition exists beside it: the application for scanning and
exploring, the single static file for reading, printing and archiving.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..records import load_records
from . import offline
from .. import marks
from .people_index import _people

SPEC = {
    "id": "app",
    "grain": "corpus",
    "form": ("html",),
    "inputs": (),
    "outputs": ("html/mw.html",),
    "cost": "generated",
    "gate": "one file; every route answers offline; no external request",
}

ENTRY = re.compile(r'<h2 id="w(\d{3})">(.*?)</h2>', re.S)
HEAD = re.compile(r'<h1 id="([^"]+)">(.*?)</h1>', re.S)

APP_CSS = """
/* ---------- the application ---------- */
body.app { background: var(--paper); }
.app-top {
  display: flex; align-items: center; gap: 1rem 1.4rem; flex-wrap: wrap;
  padding: .7rem 1.1rem; border-bottom: 1px solid var(--hairline);
  position: sticky; top: 0; background: var(--paper); z-index: 5;
}
.app-brand {
  font-size: .82rem; letter-spacing: .16em; text-transform: uppercase;
  text-decoration: none; color: var(--ink);
}
.app-top .app-search { margin: 0 0 0 auto; flex: 0 1 18rem; }
.app-search input {
  width: 100%; font: inherit; font-size: .9rem; padding: .42rem .7rem;
  background: transparent; color: var(--ink);
  border: 1px solid var(--hairline); border-radius: 2px;
}
.app-search input:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
.app-main { max-width: 42rem; margin: 0 auto; padding: 1.6rem 1.15rem 5rem; }
.app-kicker {
  font-size: .74rem; letter-spacing: .16em; text-transform: uppercase;
  color: var(--muted); margin: 0 0 1rem;
}
.app-title { font-size: 1.95rem; line-height: 1.12; margin: 0 0 .7rem; padding: 0; border: 0; }
.app-emblem { margin: .4rem 0 1.4rem; text-align: center; color: var(--ink); }
.app-emblem svg { width: min(100%, 18rem); height: auto; }
.app-date { font-size: .84rem; color: var(--muted); margin: 0 0 2rem; }
.app-basis { color: var(--muted); }
.app-body > h3 { margin-top: 2rem; }
.app-people { list-style: none; padding: 0; display: flex; flex-wrap: wrap; gap: .4rem .9rem; }
.app-people a { text-decoration: none; border-bottom: 1px solid var(--hairline); }
.app-pager {
  display: flex; justify-content: space-between; gap: 1rem;
  margin-top: 3rem; padding-top: 1rem; border-top: 1px solid var(--hairline);
  font-size: .9rem;
}
.app-home { text-align: center; margin: 1.4rem 0 3rem; }
.app-cover { width: min(52%, 13rem); height: auto; border: 1px solid var(--hairline); margin-bottom: 1.4rem; }
.app-booktitle { font-size: 2rem; margin: 0 0 .5rem; padding: 0; border: 0; }
.app-subtitle { font-style: italic; color: var(--muted); margin: 0 0 .6rem; }
.app-author { font-size: .95rem; margin: 0 0 1.2rem; }
.app-hint { font-size: .8rem; color: var(--muted); }
.app-part { margin: 2.4rem 0; }
.app-part h2 { font-size: 1.05rem; letter-spacing: .04em; margin: 0 0 .6rem; }
.app-numeral { color: var(--muted); font-weight: normal; margin-right: .4rem; }
.app-entrylist { list-style: none; margin: 0; padding: 0; }
.app-entrylist li {
  display: flex; gap: .8rem; align-items: center;
  padding: .28rem 0; border-bottom: 1px solid var(--hairline);
  font-size: .95rem;
}
.app-mark { flex: 0 0 2.4rem; }
.app-mark svg { width: 2.4rem; height: auto; display: block; }
.app-chapter { margin: .1rem 0 1rem; }
.app-chapter svg { width: 7rem; height: auto; display: block; }
.app-entrylist a { text-decoration: none; flex: 1; }
.app-entrylist a:hover { text-decoration: underline; }
.app-n { color: var(--muted); font-variant-numeric: tabular-nums; margin-right: .7rem; }
.app-small { font-size: .84rem; color: var(--muted); font-style: italic; }
.app-d { color: var(--muted); font-size: .82rem; font-variant-numeric: tabular-nums; }
.app-coverpage { text-align: center; }
.app-coverpage img { width: min(80%, 22rem); height: auto; border: 1px solid var(--hairline); }
.app-note { border-left: 2px solid var(--accent); padding-left: 1rem; color: var(--muted); }
@media (max-width: 48rem) {
  .app-top {
    display: grid;
    grid-template-columns: 1fr auto;
    align-items: center;
    gap: .5rem .75rem;
  }
  .app-brand { grid-column: 1; }
  .app-top .site-tools { grid-column: 2; }
  .app-top .app-search { grid-column: 1 / -1; grid-row: 2; margin: 0; flex: none; }
}
@media (max-width: 26rem) {
  .app-top { gap: .35rem .5rem; }
  .app-brand { font-size: .72rem; letter-spacing: .1em; }
  .app-top .site-tools { gap: .3rem; }
}
@media print {
  .app-top { position: static; }
  .app-search, .app-pager { display: none; }
}
"""

APP_JS = r"""
(function () {
  var D = JSON.parse(document.getElementById('mw-data').textContent);
  var E = {}, P = {}, A = {};
  D.entries.forEach(function (e) { E[e.n] = e; });
  D.parts.forEach(function (p) { P[p.s] = p; });
  D.people.forEach(function (p) { A[p.i] = p; });
  var view = document.getElementById('view');

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function href(o) {
    var u = new URLSearchParams();
    Object.keys(o).forEach(function (k) { if (o[k] !== '' && o[k] != null) u.set(k, o[k]); });
    var s = u.toString();
    return s ? '?' + s : location.pathname;
  }
  function setTitle(t) { document.title = t ? t + ' · ' + D.book.title : D.book.title; }
  function show(html) { view.innerHTML = html; }
  function mark(e) {
    return '<span class="app-mark" aria-hidden="true">' + (e.svg || '') + '</span>';
  }
  function dateLine(e) {
    if (!e.d) return '<p class="app-date">Date not recorded in the record</p>';
    return '<p class="app-date">' + esc(e.d) +
      (e.st ? ' · <span class="app-basis">' + esc(e.st) + (e.b ? ' · ' + esc(e.b) : '') + '</span>' : '') +
      '</p>';
  }

  function missing(kind, value) {
    show('<h1 class="app-title">Nothing at that address</h1>' +
      '<p class="app-note">No ' + esc(kind) + ' matches “' + esc(value) + '”.</p>' +
      '<p><a href="' + href({}) + '">Back to the contents</a></p>');
    setTitle('Not found');
  }

  function entryView(n) {
    var e = E[n];
    if (!e) return missing('wonder', n);
    var i = D.order.indexOf(n);
    var prev = i > 0 ? E[D.order[i - 1]] : null;
    var next = i < D.order.length - 1 ? E[D.order[i + 1]] : null;
    var people = (e.pp || []).length
      ? '<section><h2>People</h2><ul class="app-people">' + e.pp.map(function (p) {
          return '<li><a href="' + href({ a: p.a }) + '">' + esc(p.n) + '</a></li>';
        }).join('') + '</ul></section>'
      : '';
    show('<article>' +
      '<p class="app-kicker">Wonder ' + e.n + ' · Part ' + esc(e.pn) + ' · ' + esc(e.pt) + '</p>' +
      '<h1 class="app-title">' + esc(e.t) + '</h1>' + dateLine(e) +
      '<div class="app-body">' + e.h + '</div>' + people +
      '<nav class="app-pager">' +
      (prev ? '<a href="' + href({ w: prev.n }) + '">← ' + esc(prev.t) + '</a>' : '<span></span>') +
      (next ? '<a href="' + href({ w: next.n }) + '">' + esc(next.t) + ' →</a>' : '<span></span>') +
      '</nav></article>');
    setTitle(e.n + '. ' + e.t);
  }

  function partView(key) {
    var p = P[key];
    if (!p && /^\d+$/.test(key)) {
      var idx = parseInt(key, 10) - 1;
      if (D.parts[idx]) p = D.parts[idx];
    }
    if (!p) return missing('part', key);
    var list = D.entries.filter(function (e) { return e.p === p.s; });
    show('<p class="app-kicker">Part ' + esc(p.n) + '</p><h1 class="app-title">' + esc(p.t) + '</h1>' +
      '<div class="app-emblem">' + (p.em || '') + '</div>' +
      '<p class="app-date">' + list.length + ' wonders</p><ol class="app-entrylist">' +
      list.map(function (e) {
        return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) +
          '<br><span class="app-small">' + esc(e.sm) + '</span></a><span class="app-d">' + esc(e.d || '—') + '</span></li>';
      }).join('') + '</ol>');
    setTitle('Part ' + p.n + '. ' + p.t);
  }

  function personView(key) {
    var p = A[key];
    if (!p) return missing('person', key);
    var list = p.w.map(function (n) { return E[n]; }).filter(Boolean);
    show('<p class="app-kicker">People</p><h1 class="app-title">' + esc(p.n) + '</h1>' +
      '<p class="app-date">' + list.length + (list.length === 1 ? ' wonder names them' : ' wonders name them') + '</p>' +
      '<ol class="app-entrylist">' + list.map(function (e) {
        return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) + '</a>' +
          '<span class="app-d">' + esc(e.d || '—') + '</span></li>';
      }).join('') + '</ol>');
    setTitle(p.n);
  }

  function yearView(y) {
    var list = D.entries.filter(function (e) { return e.d === y; });
    var near = D.entries.filter(function (e) {
      return e.d && e.d !== y && Math.abs(parseInt(e.d, 10) - parseInt(y, 10)) <= 3;
    }).slice(0, 12);
    show('<p class="app-kicker">Year</p><h1 class="app-title">' + esc(y) + '</h1>' +
      (list.length
        ? '<p class="app-date">' + list.length + (list.length === 1 ? ' wonder carries this date' : ' wonders carry this date') + '</p><ol class="app-entrylist">' +
          list.map(function (e) {
            return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) + '</a></li>';
          }).join('') + '</ol>'
        : '<p class="app-note">No wonder carries the date ' + esc(y) + '.</p>') +
      (near.length ? '<h2>Nearby</h2><ol class="app-entrylist">' + near.map(function (e) {
        return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) + '</a><span class="app-d">' + esc(e.d) + '</span></li>';
      }).join('') + '</ol>' : ''));
    setTitle('The year ' + y);
  }

  function searchView(q) {
    var needle = (q || '').toLowerCase();
    var hits = D.entries.filter(function (e) {
      return (e.t + ' ' + e.sm + ' ' + e.n).toLowerCase().indexOf(needle) !== -1;
    });
    show('<p class="app-kicker">Search</p><h1 class="app-title">' + (q ? esc(q) : 'Everything') + '</h1>' +
      '<p class="app-date">' + hits.length + (hits.length === 1 ? ' wonder' : ' wonders') + '</p>' +
      '<ol class="app-entrylist">' + hits.map(function (e) {
        return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) +
          '<br><span class="app-small">' + esc(e.sm) + '</span></a><span class="app-d">' + esc(e.d || '—') + '</span></li>';
      }).join('') + '</ol>');
    setTitle('Search');
  }

  function coverView() {
    show('<div class="app-coverpage">' + (D.cover ? '<img alt="Front cover of the book" src="' + D.cover + '">' : '') +
      '<p class="app-hint">Front cover</p></div>');
    setTitle('Cover');
  }

  function pendingView(what, value, code) {
    show('<p class="app-kicker">Reserved</p><h1 class="app-title">' + esc(what) + '</h1>' +
      '<p class="app-date">' + esc(code) + '=' + esc(value) + '</p>' +
      '<p class="app-note">This address is reserved and answered honestly: the ' +
      what.toLowerCase() + ' layer has not been built yet. When it exists, this code will ' +
      'carry it without any printed code changing.</p>' +
      '<p><a href="' + href(value && !isNaN(+value) ? { w: value } : {}) + '">Open the wonder instead</a></p>');
    setTitle(what);
  }

  function backView(key) {
    var b = (D.back || {})[key];
    if (!b) return missing('section', key);
    show('<p class="app-kicker">Reference</p><h1 class="app-title">' + esc(b.t) + '</h1>' + b.h);
    setTitle(b.t);
  }

  function homeView() {
    var parts = D.parts.map(function (p) {
      var list = D.entries.filter(function (e) { return e.p === p.s; });
      return '<section class="app-part"><h2><span class="app-numeral">' + esc(p.n) + '</span>' + esc(p.t) +
        '</h2><div class="app-chapter">' + (p.ems || p.em || '') + '</div><ol class="app-entrylist">' + list.map(function (e) {
          return '<li>' + mark(e) + '<a href="' + href({ w: e.n }) + '"><span class="app-n">' + e.n + '</span>' + esc(e.t) +
            '</a><span class="app-d">' + esc(e.d || '—') + '</span></li>';
        }).join('') + '</ol></section>';
    }).join('');
    var back = (D.backorder || []).length
      ? '<section class="app-part"><h2><span class="app-numeral">·</span>Reference</h2><ol class="app-entrylist">' +
        D.backorder.map(function (k) {
          return '<li><a href="' + href({ g: k }) + '">' + esc(D.back[k].t) + '</a></li>';
        }).join('') + '</ol></section>'
      : '';
    show('<header class="app-home">' +
      (D.cover ? '<img class="app-cover" alt="Front cover of the book" src="' + D.cover + '">' : '') +
      '<h1 class="app-booktitle">' + esc(D.book.title) + '</h1>' +
      '<p class="app-subtitle">' + esc(D.book.subtitle) + '</p>' +
      '<p class="app-author">' + esc(D.book.author) + '</p>' +
      '<p class="app-hint">Scan a code, or open an address such as <code>?w=067</code>, ' +
      '<code>?a=leonhard-euler</code>, <code>?y=1748</code>, <code>?pt=5</code>.</p>' +
      '</header>' + parts + back);
    setTitle('');
  }

  function render(p) {
    var w = p.get('w');
    if (w) return entryView(String(w).padStart(3, '0'));
    if (p.get('pt') !== null) return partView(p.get('pt'));
    if (p.get('a') !== null) return personView(p.get('a'));
    if (p.get('y') !== null) return yearView(p.get('y'));
    if (p.get('q') !== null) return searchView(p.get('q'));
    if (p.get('pl') !== null) return pendingView('Plates', p.get('pl'), 'pl');
    if (p.get('wr') !== null) return pendingView('Wolfram resources', p.get('wr'), 'wr');
    if (p.get('fc') !== null || p.get('bc') !== null || p.get('sp') !== null) return coverView();
    if (p.get('g') !== null) return backView(p.get('g'));
    return homeView();
  }

  function go(params) {
    var qs = new URLSearchParams(params).toString();
    history.pushState(null, '', qs ? '?' + qs : location.pathname);
    render(new URLSearchParams(qs));
    window.scrollTo(0, 0);
  }

  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href^="?"]') : null;
    if (!a) return;
    ev.preventDefault();
    var qs = a.getAttribute('href').slice(1);
    history.pushState(null, '', '?' + qs);
    render(new URLSearchParams(qs));
    window.scrollTo(0, 0);
  });

  document.addEventListener('submit', function (ev) {
    var f = ev.target.closest ? ev.target.closest('.app-search') : null;
    if (!f) return;
    ev.preventDefault();
    var input = f.querySelector('input');
    go({ q: input.value.trim() });
  });

  window.addEventListener('popstate', function () {
    render(new URLSearchParams(location.search.slice(1)));
    window.scrollTo(0, 0);
  });

  render(new URLSearchParams(location.search.slice(1)));
})();
"""


def _carve(html: str) -> str:
    """Rewrite in-page wonder anchors to app routes.

    The rendered book links connections as ``href="#wNNN"``, which resolves
    on the single-page edition but not inside the application, where one
    wonder is rendered at a time. The application's router answers
    ``?w=NNN``, so the anchors are rewritten before the bodies are embedded.
    """
    return re.sub(r'href="#w(\d{3})"', r'href="?w=\1"', html)


def _split(html: str) -> tuple[dict[str, str], list[str], dict[str, dict], list[str]]:
    """Carve the rendered book into entry bodies and back-matter sections."""
    hits = list(ENTRY.finditer(html))
    if not hits:
        return {}, [], {}, []
    bodies: dict[str, str] = {}
    order: list[str] = []
    for i, hit in enumerate(hits):
        start = hit.end()
        if i + 1 < len(hits):
            end = hits[i + 1].start()
        else:
            tail = html.find("<h1", start)
            end = tail if tail > 0 else len(html)
        bodies[hit.group(1)] = _carve(html[start:end])
        order.append(hit.group(1))

    back: dict[str, dict] = {}
    backorder: list[str] = []
    tail_start = html.find("<h1", hits[-1].end())
    if tail_start > 0:
        tail = html[tail_start:]
        heads = list(HEAD.finditer(tail))
        for i, head in enumerate(heads):
            start = head.end()
            end = heads[i + 1].start() if i + 1 < len(heads) else len(tail)
            key = head.group(1)
            back[key] = {"t": re.sub(r"<[^>]+>", "", head.group(2)).strip(),
                         "h": _carve(tail[start:end])}
            backorder.append(key)
    return bodies, order, back, backorder


def _island(ctx, bodies, order, back, backorder) -> dict:
    records = {r.id: r for r in load_records(ctx.book)}
    people = _people(ctx)

    by_entry: dict[str, dict[str, str]] = {}
    persons = []
    for row in people:
        key = row["anchor"][2:] if row["anchor"].startswith("p-") else row["anchor"]
        ids = sorted({a["entry"].id for a in row["entries"]})
        persons.append({"i": key, "n": row["name"], "w": ids})
        for entry_id in ids:
            by_entry.setdefault(entry_id, {})[key] = row["name"]

    entries = []
    for e in ctx.book.entries:
        record = records.get(e.id)
        chron = (record.data.get("chronology") or {}) if record else {}
        entries.append({
            "n": e.id,
            "t": e.title,
            "s": e.slug,
            "p": e.part["slug"],
            "pn": e.part["numeral"],
            "pt": e.part["title"],
            "d": str(chron.get("display") or ""),
            "st": str(chron.get("status") or ""),
            "svg": marks.mark(e.id, small=True),
            "b": str(chron.get("basis") or ""),
            "sm": e.summary,
            "h": bodies.get(e.id, ""),
            "pp": [{"a": k, "n": v} for k, v in sorted(by_entry.get(e.id, {}).items())],
        })

    parts, seen = [], set()
    for e in ctx.book.entries:
        if e.part["slug"] not in seen:
            seen.add(e.part["slug"])
            parts.append({"s": e.part["slug"], "n": e.part["numeral"],
                          "t": e.part["title"],
                          "em": marks.emblem(str(e.part["numeral"])),
                          # The contents list shows the wreath at a thumbnail;
                          # the part page shows the printed drawing.
                          "ems": marks.emblem(str(e.part["numeral"]), small=True)})

    config = ctx.book.config
    return {
        "book": {
            "title": config.get("title", ""),
            "subtitle": str(config.get("subtitle", "")),
            "author": config.get("author", ""),
            "edition": str(config.get("edition", "")),
            "year": str(config.get("year", "")),
            "base": ctx.base_url,
        },
        "cover": offline.cover_data(),
        "parts": parts,
        "entries": entries,
        "people": persons,
        "order": order,
        "back": back,
        "backorder": backorder,
    }


SHELL = """<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>256 Mathematical Wonders</title>
<meta name="author" content="Eric Mourant +AI">
<meta name="description" content="The book as one file: every wonder, its mathematics, its date and its people, answering to the addresses a QR code carries.">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#fbf8f2">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#14161a">
<style>
{styles}
</style>
<script>
{site_script}
</script>
</head>
<body class="app">
<header class="app-top">
  <a class="app-brand" href="?">256 Mathematical Wonders</a>
  <form class="app-search" role="search">
    <input type="search" name="q" placeholder="Search the 256" aria-label="Search the wonders">
  </form>
  <div class="site-tools">
    <button id="accent-toggle" type="button" aria-label="Shuffle highlight colour" title="Shuffle highlight colour">◉</button>
    <button id="theme-toggle" type="button" aria-label="Switch colour theme" title="Switch colour theme">◑</button>
  </div>
</header>
<main id="main" class="app-main">
  <div id="view" aria-live="polite">
    <p class="app-hint">Loading the book…</p>
  </div>
  <noscript>
    <p class="app-note">This application needs JavaScript. The same book is available
    without it: <a href="{base}/">the site</a>, and
    <a href="{base}/offline/256-mathematical-wonders.html">a single offline file</a>
    that needs no script, no network and no fonts.</p>
  </noscript>
</main>
<script type="application/json" id="mw-data">{data}</script>
<script>
{script}
</script>
</body>
</html>
"""


def render(ctx) -> list[Path]:
    html = offline.book_html(ctx)
    bodies, order, back, backorder = _split(html)
    island = _island(ctx, bodies, order, back, backorder)

    styles = (offline.TEMPLATES / "book.css").read_text(encoding="utf-8") + APP_CSS
    site_script = (offline.TEMPLATES / "site.js").read_text(encoding="utf-8")
    data = json.dumps(island, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    target = ctx.site / "mw.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    shell = (SHELL.replace("{styles}", styles)
                  .replace("{site_script}", site_script)
                  .replace("{data}", data)
                  .replace("{script}", APP_JS)
                  .replace("{base}", ctx.base_url.rstrip("/")))
    target.write_text(shell, encoding="utf-8", newline="\n")
    return [target]
