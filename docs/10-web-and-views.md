# 10 · The view layer

**Status:** built — Programme B, phase 1 and phase 2
**Prepared:** 12 November 2026
**Last revised:** 13 November 2026 — ordering views added
**Reads with:** [`brainstorm/plan.md`](brainstorm/plan.md) ·
[`../content/resources/README.md`](../content/resources/README.md)

## 1. What a view is

A view is a function from the manuscript and its records to files:

```
content/entries/NNN-slug.md ─┐
content/resources/NNN.yaml   ├─► Record ─► render(ctx) ─► build/…
book.yaml                    │
```

It is not a template that a person edits, and not a second place where a fact
lives. Every page, citation, dataset row and sitemap entry is compiled from the
same two sources the book is printed from, so a correction to an entry reaches
every format at once.

The rule the layer enforces:

> A view may re-present a fact. It may not become the only place a fact lives.

## 2. What exists now

| View | Grain | Writes | Notes |
|:--|:--|:--|:--|
| `entry-page` | entry | `build/html/w/<id>/`, `build/html/wonders/<id>-<slug>/` | Full body, expression, date, symbols, connections, citation, neighbours |
| `part-page` | part | `build/html/parts/<slug>/` | Sixteen wonders with dates and summaries |
| `sitemap` | corpus | `build/html/sitemap.xml` | One canonical URL per wonder |
| `citation` | entry | `cite.bib`, `cite.json`, `build/citations/wonders.bib` | BibTeX and schema.org JSON-LD |
| `search-index` | corpus | `build/html/search.json` | 256 entries, no server, under 400 KB |
| `dataset` | corpus | `build/dataset/wonders.{csv,json}`, `schema.json` | One row per wonder plus a data dictionary |
| `timeline` | corpus | `build/html/timeline/` | 251 dated wonders in two panels, with status and basis |
| `people-index` | person | `build/html/people/` | 402 people, every wonder that names them, letter anchors |
| `connection-graph` | entry | `build/html/graph/` | 551 links; part across, date down; hubs table |
| `reading-paths` | corpus | `build/html/paths/` | 54 entrances, five chains, four difficulty bands |
| `offline-edition` | corpus | `build/html/offline/256-mathematical-wonders.html` | The whole book in one file: 5.7 MB, no requests of any kind |
| `app` | corpus | `build/html/mw.html` | The book as an application: 6.2 MB, every route answers offline |

Two route families exist and neither redirects. `/mw/w/<id>/` is the short route
inside the site; `/mw/wonders/<id>-<slug>/` is the canonical URL declared by
`<link rel="canonical">`. `mw.html` is a third way in — one file that answers the
QR vocabulary directly — but no code has been printed yet, so which of the three
a printed code will carry is still open.

**Navigation is relative; addresses are absolute.** The renderers write links
from the page to its neighbour — `../../w/014/index.html` — while canonical
tags, the sitemap and the printed QR codes keep the full
`https://ericmourant.xyz/mw/...` form. One pass (`views.relativise`) rewrites
the links after the pages are built, and points directory routes at their
`index.html`, because a browser opening a file does not serve one for a bare
directory. Without it the site only worked when served under `/mw`: from the
filesystem every part page, timeline row and catalogue entry led to a page that
did not exist.

## 3. The contract

Every view module declares a `SPEC` and a `render(ctx)`:

```python
SPEC = {
    "id": "timeline",
    "grain": "corpus",
    "form": ("html", "svg"),
    "inputs": ("chronology.first", "chronology.precision"),
    "outputs": ("html/timeline/index.html",),
    "cost": "generated",
    "gate": "every point has a record",
}

def render(ctx) -> list[Path]:
    ...
```

`wonders.py views --check` enforces five properties, and fails the build if any
is broken:

1. **Coverage** — every record has every field a view declares it needs; a gap is
   reported, never silently skipped. An input path is dotted
   (`chronology.display`), descends into lists (`people.name` means *some* person
   has a name), may carry the prefix `entry.` when the fact belongs to the entry
   rather than the record (`entry.connections`), and may end in `?` when absence
   is legitimate — a root wonder has no prerequisites, and three records name no
   person at all.
2. **Determinism** — two builds into two temporary directories are byte
   identical. No clock, no randomness, no unordered iteration.
3. **Declared outputs** — a view that writes nothing where it promised is a
   failure.
4. **Internal links** — every `href` under our own prefix, and every relative
   link, resolves to a generated file.
5. **Seeding** — a temporary build is seeded with `index.html`,
   `catalogue.html` and `assets/` so relative links are checked against the real
   site.

## 4. Adding a view

1. Create `tools/wonders/views/<name>.py` with `SPEC` and `render(ctx)`.
2. Return every path you wrote, so the build can count and check them.
3. If the view needs a record field, add its dotted path to `SPEC["inputs"]` —
   that is how coverage is measured.
4. Register the module in `views/__init__.py::_modules()`.
5. Run `python wonders.py views --check`; it must report zero problems.

A view that needs a fact the records do not hold is telling you to add the fact
to the record, not to parse the prose a second time.

## 5. The pages

Each entry page carries: the wonder number and part, the title, the date from
the record (omitted when the date is unknown), the canonical expression as
MathML, the wonder's mark and its caption, the full body exactly as the book
prints it, the symbol table, the declared connections, the citation links and
the neighbouring wonders.

The mark is the same drawing the editions print, inlined as SVG rather than
linked: it is drawn in `currentColor`, so it follows the page ink in either
theme, and it costs no second request. The caption is both the visible note and
the drawing's accessible name. Each part page carries the part emblem the same
way — a ring of that part's sixteen marks.

Every other HTML surface carries them too, from the same two files in
`design/`: the reading page (`index.html`) puts each wonder's plate under its
formula and each part's emblem under its heading; the catalogue puts a thumb at
the head of every row; the single-file offline edition embeds all 272 drawings
inside itself; and the application carries them everywhere it lists a wonder or
a part — a mark beside every row, the part's wreath above its sixteen entries.

It reads with JavaScript disabled, uses the same stylesheet as the site, and
sets `lang="en-AU"`. The full body is deliberate: the HTML edition already
publishes the same generated text, so a page per wonder is a second route into
one artefact, not a second book.

### The ordering views

Four pages that reorder the same 256 wonders, each showing the dimension it uses
and nothing else.

| Page | Horizontal | Vertical | What it refuses to do |
|:--|:--|:--|:--|
| `/timeline/` | the year | stacking only | place an undated wonder at a guess |
| `/people/` | — (A–Z by surname) | — | invent a life date |
| `/graph/` | the part of the book | the date | imply that proximity means similarity |
| `/paths/` | — | difficulty band | hide a prerequisite cycle |

The timeline's panels carry different scales (two thousand years above, five
hundred below) because the corpus does; a tall band is density, not a value. The
people index merges a bare surname into the one full name with that surname and
leaves ambiguous surnames alone. The connection map is a projection: part across,
date down, an axis break at 1600, so a line that crosses the page is a connection
that also crosses a part or a century. The reading paths build the prerequisite
graph, report any cycle rather than resolving it by preference, and give every
band entry its requirements and its dependents.

All four read without JavaScript and without images: the SVG is a convenience,
and every fact it encodes appears in a table or a list beneath it.

### The offline edition

One file, 5.7 MB, carrying all 256 wonders, their mathematics and the stylesheet
inside itself. It opens from a USB stick, a phone with no signal, or a reader
fifty years from now with nothing but a browser.

Its guarantee is a property that can be tested, and is: the file contains no
`<script>`, no `<link>`, no `src` pointing outside itself, no `@import` and no
web font. Mathematics is MathML — 15,872 expressions — so it needs no
typesetting script either. The cover is embedded as a data URI; nothing else is
an image, because nothing else in the book is.

Pandoc renders it from the same assembled manuscript as every other format, so
it cannot drift from the printed book. The temporary builds used by
`views --check` read the cover from the real build root, which makes the file
that is checked byte-identical to the file that ships.

### The application

`mw.html` is the book as one application, and the address a QR code carries. It
is deliberately larger than the static file and deliberately more capable: the
shell paints first, a data island behind it holds all 256 entries, their
rendered mathematics, their records and their people, and a router answers the
query string.

| Route | Answers with |
|:--|:--|
| `?w=067` | the wonder: number, part, title, date and basis, full text, people, neighbours |
| `?pt=5` | a part: its sixteen wonders with dates and summaries |
| `?a=leonhard-euler` | a person: every wonder that names them |
| `?y=1748` | a year: the wonders carrying that date, and nearby years |
| `?q=fourier` | a search over titles and summaries |
| `?fc`, `?bc`, `?sp` | the front cover, back cover and spine |
| `?pl=067`, `?wr=067` | reserved: answered honestly until plates and exits exist |

Every link in the application is a real address, so a reader can bookmark a
wonder, share a person, or paste `?y=1748` into a message. Back and forward work
because navigation pushes history state rather than rewriting the document.

This is the one artefact that requires a script. The static offline edition
exists beside it for reading, printing and archiving, and the `<noscript>` block
points at both it and the site.

## 6. Deliberately absent

| Not built | Why | Where it belongs |
|:--|:--|:--|
| Place map | Only eleven places carry a name, and none carries coordinates that could be defended | After the place audit |
| Applications, audio, quizzes | They need authored assets and a review | Programme B, phase 3 |
| QR codes in print | They need a live destination and a scan test | Print gate |
| Client-side search UI | `search.json` exists; wiring it into the catalogue is a design decision | After the catalogue review |

## 7. Commands

```bash
make views          # build the site and every view
make views-check    # coverage, determinism, outputs, internal links
python wonders.py views --only entry-page
python wonders.py views --check
make app-check      # drives mw.html in a real browser, every route
```

A full build is `make all`, which now runs the views after the printed formats.
