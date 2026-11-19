# Plan: from a finished manuscript to a computable corpus

**Status:** programme proposal for author decision
**Prepared:** 11 November 2026
**Programme A status:** delivered 12 November 2026 — 256 records, schema, loader and gate; see `content/resources/README.md`.
**Programme B status:** phase 1 delivered 12 November 2026 — six views, 528 pages,
citations, sitemap, search index, dataset. Phase 2 delivered 13 November 2026 —
four ordering views (timeline, people index, connection map, reading paths),
532 pages, 1,564 files; `views --check` reports zero problems. Phase 3 opened
13 November 2026 with the two single-file editions: the static offline book
(5.7 MB, no requests, no script) and `mw.html` (6.2 MB), the application that
answers the QR vocabulary — `w`, `pt`, `a`, `y`, `q`, `fc`, with `pl` and `wr`
reserved. See `docs/10-web-and-views.md`.
**Reads with:** [`README.md`](README.md) · [`00-overview.md`](00-overview.md) ·
[`print-form.md`](print-form.md)
**Supersedes nothing.** The track documents remain the detailed specifications.
This document sequences them, supplies the layer they all silently assume, and
says what to build, in what order, and what to decline.

---

## 1. The diagnosis in one page

The corpus is finished. 256 entries, 16 parts, 284,286 words, 830 printed pages,
1,293 automated checks, 15,858 MathML expressions, 256 stable ids. Nothing in
this plan rewrites a word of it.

The brainstorm adds nine products: a code, a page, a menu of destinations, an
authored query, applications, profession lenses, plates, a chronology, and a
lineage. Each document specifies its product well. None specifies **what data the
product needs**, and that omission is why the estimates run to hundreds of hours.

Read the cost tables as a diagnostic:

| Proposal | Per-entry work | The work is |
|:--|:--|:--|
| Destination menu | 30–60 min | choosing and recording an exit |
| Wolfram query | 20–40 min | authoring and testing a query |
| Profession lens | 2–4 h | writing a second treatment |
| Plate | minutes + curation | choosing a rule and a parameter |
| Date and lineage | 30–45 min | finding a defensible date |
| Entry page | generated | nothing, once the template exists |

Four of the five authored rows are **the same fact typed into a different
document** — an exit, a query, a plate parameter, a date. The fifth, the lens,
is a genuine second treatment, and it is the only one that should be written by
hand. Done per product, the corpus pays for the same fact four times. Done once,
in a record, every product is a query over the record.

> **Programme A — augment the record.** One machine-readable record per wonder,
> holding the outward-facing facts no reader of the book needs: when, who, where,
> what can be computed, what may be claimed, what it looks like, who it is for.
>
> **Programme B — compile the views.** A registry of views, each a pure function
> of the records. Pages, timelines, maps, graphs, plates, cards, audio,
> notebooks, quizzes, datasets, appendices, feeds — all compiled, none authored
> twice.

The order is forced. A view compiled from an empty record produces 256 empty
pages. A record authored with no view is a database nobody reads. Programme A
comes first because it is the smaller half and because it is the half that makes
the second half finite.

### 1.1 What "every possible permutation" means, precisely

The phrase is exact once it is given axes. A view is a point in this space:

| Axis | Values | Count |
|:--|:--|--:|
| **Facet** — what selects and orders | part, discipline, theme, era, person, place, symbol, expression kind, claim kind, difficulty, prerequisite, connection degree, destination kind, profession, plate motif, source type, language, open status | 18 |
| **Form** — what is emitted | page, table row, index entry, timeline mark, map point, graph node, card, poster, plate, audio, notebook, quiz item, dataset record, feed item, citation, appendix line | 16 |
| **Grain** — at what scale | corpus, part, entry, claim or symbol | 4 |

1,152 cells. Most are meaningless. The programme builds **29** of them (§4.3) and
declines the rest on grounds stated per cell. The point of the axes is not to
build 1,152 things; it is to make "can we produce X?" a question with a mechanical
answer, and to make a new view a day of work rather than a project.

The rule that keeps this honest:

> **A view may re-present a fact. It may not become the only place a fact lives.**

Every fact has exactly one home: the entry (what the reader reads) or the record
(what a product needs). A view that writes a fact back into itself is a second
source of truth, and this repository is built to refuse those.

---

## 2. What exists, and what it gives us

| Already there | Where | What it supplies |
|:--|:--|:--|
| 256 entries, 16 parts, permanent ids | `content/entries/` | The key for every URL, code, file and dataset row |
| Strict front matter, schema-enforced | `catalogue/schema/entry.schema.json` | Statement, expression, symbols, connections, sources, accessibility |
| A machine index | `catalogue/export/catalogue.json` | Everything a page needs without parsing prose |
| One-command builds | `Makefile`, `wonders.py` | PDF ×3, DOCX, EPUB, HTML, text, posters, covers |
| A validator with 1,290 checks | `tools/wonders/validate.py` | A place to enforce every new invariant |
| MathML in HTML and EPUB | `build.py`, `templates/` | Accessible mathematics with no scripts |
| Stable anchors `#w001`…`#w256` | `build.py` | Deep links that already resolve |
| Three kinds of entry | `kind: math / statement / absent` | The register's first distinction |
| Accessibility blocks | `accessibility.spoken`, `.equations` | Audio and alt text without re-authoring |

Two gaps in that table matter more than the rest:

1. **Front matter is closed.** The schema sets `additionalProperties: false`, so
   `chronology:`, `explore:` or `plate:` cannot be added to an entry without
   changing the contract for the printed book. The record must live beside the
   entry, not inside it.
2. **Only 15 bibliography records exist** for 256 entries. Dates, lineage,
   citations and citation export all rest on `research/references.bib`. Until it
   grows, those three views can only render `unknown` — honestly, but emptily.

---

## 3. Programme A — augment the record

### 3.1 Three layers, one record

| Layer | Home | Holds | Who reads it |
|:--|:--|:--|:--|
| **Statement** | entry front matter (exists) | title, part, expression, symbols, connections, sources, accessibility | the book, every format |
| **Fact** | `content/resources/NNN-slug.yaml` (new) | chronology, people, places, claims, facets, exits, licence | every view |
| **Product** | the same file, separate block | plate, app, audio, quiz, card copy | the specific view |

One file per wonder, matching the entry's naming, so a change to a wonder and a
change to its record are reviewed in one diff.

### 3.2 Why a sidecar and not more front matter

| Reason | Consequence |
|:--|:--|
| The entry schema is closed and printed | Adding `chronology:` to 256 entries changes what the book's contract means, for data the book never prints |
| The record is volatile; the entry is not | A dead link is fixed in the record without touching a reviewed entry |
| The record is reviewable as data | A date audit is a diff over 256 small files, not over 284,000 words |
| The entry must stay publishable alone | `make pdf` never needs the record to succeed |

The cost is a second file per wonder. It is paid once and it buys the whole of
Programme B.

### 3.3 The record, field by field

The full schema is in Appendix A. The rules that matter:

| Block | Fields | Rule |
|:--|:--|:--|
| `chronology` | `first`, `last`, `precision`, `display`, `status`, `basis`, `region`, `also[]` | No date without a basis. No precision the evidence cannot carry. Five statuses: attested, attributed, traditional, disputed, unknown |
| `people` | `name`, `role`, `work`, `basis` | A role is one of author, independent, populariser, critic, translator. No role, no entry |
| `places` | `name`, `role`, `lat`, `lon` | Coordinates only where a map is wanted; a region name is enough for the appendix |
| `claims` | `id`, `text`, `kind`, `scope`, `basis`, `status` | The register (§3.5). Every derivative that asserts something quotes from here |
| `facets` | `discipline`, `themes[]`, `era`, `difficulty`, `prerequisites[]`, `open_problem` | Controlled vocabularies (§3.6). This is what makes permutation views possible |
| `exits` | `primary`, `secondary[]` — each `kind`, `label`, `target`, `identifier`, `verified` | One primary. Identifier preferred over URL. `verified` is a date, not a boolean |
| `licence` | a licence key | Per-field override; defaults from `book.yaml` |

Three prohibitions, each enforceable by the validator:

1. **No field may duplicate the entry.** `title`, `expression`, `symbols`,
   `connections`, `sources` are forbidden keys. The record points at the entry; it
   does not copy it.
2. **No fact without provenance.** Every block carries `provenance: authored |
   extracted | imported` and every fact carries a `basis`: a bibliography key, a
   stable identifier, or the word `unverified`.
3. **No product without a fallback.** A record may name an app, a plate or an
   audio file; the view must render correctly when that asset is absent.

### 3.4 Drafting 256 records without 256 blank pages

The honest problem: a record written from scratch is 30–45 minutes per entry, and
that is 128–192 hours before a single view ships.

The plan's answer is **machine-drafted, human-signed**:

| Step | What happens | Provenance written |
|:--|:--|:--|
| 1 | A drafting pass reads the entry's `discovery`, `significance` and claim sentences and proposes a record: dates, people, places, candidate exits, claim list, facets | `extracted` |
| 2 | The drafting pass proposes a bibliography key for each `basis`; missing keys are reported, not invented | `extracted` |
| 3 | A human review pass (or an agent with the entry and the sources open) confirms, corrects, and flips fields to | `authored` |
| 4 | A view may render `extracted` fields **only** in a page marked *provisional*; print and the public site require `authored` | gate |

This is the difference between a six-month programme and a two-week down-payment.
It also keeps the book's accuracy rule intact: extraction proposes, a reviewer
disposes, and the record remembers which was which.

### 3.5 The claim register

Every entry already distinguishes theorem from conjecture in prose. The register
makes that distinction **machine-readable**, so a derivative cannot overstate it:

```yaml
claims:
  - id: c2
    text: the duality is a conjecture, supported but unproved
    kind: conjecture          # definition | theorem | proof-sketch | conjecture |
                              # empirical | model | analogy
    scope: asymptotically AdS spacetimes in the large-N limit
    basis: maldacena1998
    status: attested
```

Rules:

- A card, quiz item, audio script, poster or lens may assert **only** a claim in
  the register, with its `kind` preserved.
- A view that needs a claim not in the register fails its build, loudly.
- `conjecture` and `model` may never be rendered with the typography of a
  theorem. This is the corpus's oldest rule, moved from prose into a check.

### 3.6 Controlled vocabularies

Facets are useless if `themes` are free text. Today they are. The plan freezes
four small vocabularies and maps the existing values into them:

| Vocabulary | Size | Source | Migration |
|:--|--:|:--|:--|
| `discipline` | 16 | one per part, plus `theoretical physics` for 256 | direct |
| `themes` | 40–60 | the union of current values, clustered by hand once | a mapping table, `content/vocab/themes.yaml` |
| `era` | 8 | ancient, medieval, early modern, enlightenment, 19th c., modern, contemporary, timeless | derived from `chronology.first` |
| `difficulty` | 5 | 1 reads in five minutes; 5 needs a first-year course | editorial judgement, recorded as such |

The migration is a report before it is a change: `wonders.py vocab --report`
prints every unmapped theme, so nothing is silently coerced.

### 3.7 Coverage tiers

Not every wonder earns every field. Three tiers, from the brainstorm, made
concrete:

| Tier | Entries | Record completeness | Cost |
|:--|--:|:--|--:|
| **Generated** | 256 | chronology, people, facets, licence, exits (identifier only) | machine draft + review |
| **Earned** | 60–120 | plus a primary exit, a claim register, a plate rule, a verified query | 30–60 min each |
| **Flagship** | 6–13 | plus an app, a lens, audio, a quiz, a notebook | 1–3 days each |

A record declares its tier. A view that needs more than the tier supplies reports
the gap instead of inventing a value.

---

## 4. Programme B — compile the views

### 4.1 Views are functions

```
content/entries/NNN-slug.md ─┐
content/resources/NNN.yaml   ├─► Record ─► view.render(records, ctx) ─► build/…
catalogue/export/*.json      │
research/references.bib      ┘
```

A view is a Python module under `tools/wonders/views/` with a `SPEC` and a
`render()`. It reads records. It writes only its declared outputs. It never reads
another view's output, and it never reads the prose directly — if a view needs a
piece of prose, that piece belongs in the record.

### 4.2 The view contract

Six rules, each one checkable:

1. **Declared inputs.** `SPEC["inputs"]` names record fields. A record missing
   one is reported by `wonders.py views --coverage`, not skipped silently.
2. **Declared outputs.** A view writes inside its own directory under `build/`.
   Anything else is an error.
3. **Determinism.** Same records, byte-identical output. No clock, no random, no
   dict ordering. Build stamps use `SOURCE_DATE_EPOCH` and the source hash.
4. **No-JS reading path.** Every HTML view reads with scripts disabled; an
   interactive is an enhancement, never the content.
5. **Fallback.** Every asset reference degrades to something readable: a plate to
   its alt text, an app to its expression, audio to the entry's `spoken` text.
6. **Provenance stamp.** Every output records the edition, the commit and the
   record hashes it was built from, so a page can state which printing it matches.

`make views` builds everything; `make views-check` rebuilds into a temporary
directory and diffs — a non-deterministic view fails the build.

### 4.3 The registry

Twenty-nine views. `cost` is `generated` (no authoring) or `authored` (a human
writes something once, then it is compiled).

| # | View | Grain | Form | Inputs | Cost | Gate |
|--:|:--|:--|:--|:--|:--|:--|
| 1 | `entry-page` | entry | HTML, two paths | statement + exits + chronology + claims | generated | resolves without JS |
| 2 | `part-page` | part | HTML | statement, chronology | generated | 16 pages, each lists 16 |
| 3 | `catalogue-table` | corpus | HTML + JSON | facets | generated | filter by 6 facets |
| 4 | `search-index` | corpus | JSON | title, summary, symbols, people, themes | generated | < 300 KB, no server |
| 5 | `citation` | entry | BibTeX, RIS, JSON-LD | people, chronology, book.yaml | generated | parses; matches printed entry |
| 6 | `statement-index` | claim | HTML | claim kind | generated | conjecture never styled as theorem |
| 7 | `symbol-glossary` | symbol | HTML + print | symbols | generated | every symbol has one home |
| 8 | `timeline` | corpus | HTML + SVG + print | chronology | generated | two panels, break drawn |
| 9 | `people-index` | person | HTML | people | generated | one page per named person |
| 10 | `place-map` | place | SVG + HTML | places, chronology | generated | coordinates only where defensible |
| 11 | `connection-graph` | entry | SVG + JSON | connections | generated | deterministic layout |
| 12 | `reading-paths` | corpus | HTML | difficulty, prerequisites | generated | acyclic; no dead ends |
| 13 | `prerequisite-dag` | entry | SVG | prerequisites | generated | cycles reported, not hidden |
| 14 | `plate` | entry | SVG, PNG | plate rule + params | authored rule, generated art | one visual system |
| 15 | `card` | entry | PDF, PNG | claims, plate | generated | 85 × 55 mm, legible at A6 |
| 16 | `poster` | entry | PDF, SVG, PNG | statement, expression | generated | exists; extend with licence |
| 17 | `audio` | entry | MP3 + feed | claims, accessibility | generated + review | listening test |
| 18 | `notebook` | entry | .ipynb | expression, worked example | authored | executes in CI |
| 19 | `quiz` | entry | HTML, JSON | claims | authored seed, generated form | every answer cites a claim |
| 20 | `offline-edition` ✅ | corpus | single HTML, everything inline | the whole book | generated | opens from `file://`, no requests |
| 21 | `dataset` | corpus | CSV, JSON, schema, DOI | all facts | generated | schema-valid; versioned |
| 22 | `date-line` | entry | print | chronology | generated | only where `authored` |
| 23 | `chronology-appendix` | corpus | print | chronology | generated | 4–6 pages |
| 24 | `lineage-strip` | part | print | people | generated | 16 strips |
| 25 | `qr-block` | entry | print, SVG | exits | generated | scan test on paper |
| 26 | `errata-feed` | corpus | Atom, HTML | errata | generated | one entry, one feed item |
| 27 | `sitemap` | corpus | XML | canonical URLs | generated | 256 + 16 + 5 |
| 28 | `link-health` | corpus | report | exits | generated | 403/429 ≠ broken |
| 29 | `edition-manifest` | corpus | JSON | book.yaml, git sha | generated | every output traceable |

### 4.4 What each class of view really costs

| Class | Views | Engineering | Authoring | Notes |
|:--|:--|--:|--:|:--|
| Reference | 1–7 | 4–6 days | none | The MVP. Ships before any code is printed |
| Ordering | 8–13 | 4–6 days | the date audit | Needs Programme A's fact layer |
| Produced | 14–21 | 3–5 weeks | 60–120 entries × 30–60 min | Where the cost lives |
| Print | 22–25 | 3–4 days | the audit | Cheap once the audit exists |
| Ops | 26–29 | 2–3 days | none | The difference between a site and a maintained site |

### 4.5 The site, concretely

`build_html()` today is one Pandoc pass over the whole book, then anchor
rewriting. Per-entry pages need one more pass: render each entry's markdown
fragment through the same template, with the record supplying the menu.

| Route | Source | Notes |
|:--|:--|:--|
| `/mw/` | `book.yaml` front matter | exists |
| `/mw/w/<id>/` | entry page | the short path the code carries |
| `/mw/wonders/<id>-<slug>/` | the same page | canonical, declared by `<link rel="canonical">` |
| `/mw/parts/<slug>/` | part page | 16 |
| `/mw/catalogue/` | catalogue table | exists, extended with facets |
| `/mw/timeline/`, `/mw/people/`, `/mw/places/`, `/mw/graph/` | ordering views | 4 |
| `/mw/about/`, `/mw/about/errata` | authored | 2 |
| `/mw/apps/<slug>/` | applications | 20 planned |
| `/mw/for/<profession>/<id>/` | lenses | 3 pilot |

Rules already settled in `qr/04` and kept: no database, no runtime JS required,
one canonical URL, stable fragments, `lang="en-AU"`, MathML not images.

### 4.6 Applications: the one place per-entry code is allowed

An app is a model the reader operates. Three tiers, from the entry map:

| Tier | What it is | Runtime | Build | Count |
|:--|:--|:--|:--|--:|
| T1 | inline SVG + one range input + numbers | ~40 lines JS | generated from a manifest | 14 |
| T2 | canvas, several parameters, presets | a module | authored once per family | 5 |
| T3 | a real model (option pricing, N-body) | a small library | authored | 1–2 |

Every app: a static fallback, keyboard and numeric input, no autoplay, no
third-party script, `prefers-reduced-motion`, and a maths review recorded in the
manifest. Apps are the highest-value and least scalable item in the programme;
cap them.

### 4.7 Errata as an input, not an afterthought

```yaml
# content/errata.yaml
- id: '067'
  edition: 1
  date: 2026-11-11
  severity: correction      # correction | clarification | typo
  text: The Peirce quotation is reported at second hand; the primary source is not established.
```

Rendered three ways: on the entry page, as a feed, and (optionally) as a printed
errata page in the next impression. A correction is written once.

### 4.8 Print derivatives

The printed book gains only what the record already knows and a page can carry:

| Change | Pages | Depends on | Recommendation |
|:--|--:|:--|:--|
| Date line (`1748 · Berlin`) | 0 | `authored` chronology | ship when the audit covers a part |
| Chronology appendix | 4–6 | full audit | ship; strongest per page of any change |
| Part-opener lineage strip | ~8 | `people` | pilot one part |
| QR block | ~12–16 | exits + pages live | per part in v1; per entry only if the proof reads cleanly |
| Plate | 33–80 | visual system | **decline for print** in v1 (§7) |

---

## 5. What the brainstorm does not yet have

Stated plainly, because the plan must be honest about its own gaps. Fourteen
missing pieces, each with where it lands:

| # | Missing | Why it matters | Where it lands |
|--:|:--|:--|:--|
| 1 | A data model | Every product re-types the same facts | §3, Appendix A |
| 2 | Controlled vocabularies | 256 free-text `themes` cannot be faceted | §3.6 |
| 3 | A claim register | Derivatives could overstate a conjecture | §3.5 |
| 4 | A view registry and contract | "Add a view" is otherwise a project | §4.2–4.3 |
| 5 | Errata format | Corrections have nowhere to live | §4.7 |
| 6 | Edition stamping | A page cannot say which printing it matches | §4.2, rule 6 |
| 7 | Citation export | A reader cannot cite the book | view 5 |
| 8 | Audio pipeline | `spoken` exists; the audio does not | view 17 |
| 9 | Notebooks | Computational entries are not reproducible | view 18 |
| 10 | Quizzes | The most-used feature in the study cited in `00-overview` | view 19 |
| 11 | Offline bundle | A page with no signal is a blank page | view 20 |
| 12 | A dataset release with a DOI | The corpus is not citable as data | view 21 |
| 13 | A licence matrix | Text, plates, audio, dataset and code have different terms | §8, decision 6 |
| 14 | Link health and archival snapshots | Companion sites die of link rot | view 28 |

Two more are deliberately out of scope for v1, and should be written down as
declined rather than forgotten: **translation** (the corpus is 284,000 words of
idiomatic British prose; machine translation would traduce the voice) and
**print-on-demand variants** (the cover spine already changes with page count; a
second trim size multiplies every layout decision).

---

## 6. Architecture

### 6.1 Files

```
content/
  entries/NNN-slug.md            unchanged
  resources/NNN-slug.yaml        new  · one record per wonder
  vocab/themes.yaml              new  · the mapping table
  errata.yaml                    new  · corrections
  apps/<slug>.yaml               new  · app manifests (T1)
catalogue/schema/
  entry.schema.json              unchanged
  resource.schema.json           new  · the record contract
tools/wonders/
  records.py                     new  · Entry + Resource → Record
  views/__init__.py              new  · registry, coverage, check
  views/*.py                     new  · 29 modules
  apps/                          new  · T2/T3 app sources
design/plates/                   new  · plate rules and assets
build/…                          generated, never edited
```

### 6.2 Commands

```bash
make views                 # every view, every format
make views-check           # determinism + coverage + link health
make site                  # build/html, both URL paths
make dataset               # build/dataset/wonders.{csv,json}, schema, manifest
make cards ID=067          # one card; --all for the corpus
make audio ID=067          # one narration; --part V for sixteen
make notebooks             # execute every notebook, then emit
make record-draft ID=067   # propose a record from the entry (extracted)
make record-check          # schema, provenance, forbidden keys, coverage
make validate              # existing 1,290 checks + the new ones
```

### 6.3 New validator rules

Added to `validate.py`, failing the build:

1. every record validates against `resource.schema.json`;
2. no record contains a forbidden duplicate key;
3. every `basis` resolves to a bibliography key or is `unverified`;
4. every view's declared inputs exist for every record it renders;
5. no output is non-deterministic;
6. no external link is unverified for more than 180 days;
7. every `conjecture` and `model` claim is rendered with its kind in every view
   that repeats it;
8. every plate, card and audio file named in a record exists, or the view
   degrades as declared.

---

## 7. What I recommend, ranked

The plan is a menu; this is the order I would actually execute it in, and what I
would decline.

### Do now — two weeks, no author decision beyond the base URL

1. **Freeze the base and the URL scheme.** One line in `book.yaml`, one named
   owner, ten-year registration. Nothing else can be printed until this exists.
2. **Schema + loader + registry.** `resource.schema.json`, `records.py`, three
   views (entry page, sitemap, citation). This is the whole architecture in
   miniature and it either works or it does not.
3. **Records for the 13 finished entries**, authored, not extracted. They are the
   template every later record is judged against.
4. **Per-entry pages for all 256**, generated layer only: title, expression,
   symbols, connections, sources, next/previous. No authored extras. This is the
   MVP and it makes the code printable the day you decide to print it.

**Exit test:** 256 canonical URLs resolve; `make views-check` is green; every page
reads with JavaScript disabled; the 13 records validate.

### Do next — six weeks, the fact layer

5. **The date audit in waves of 32**, machine-drafted and human-signed. The
   appendix and the timeline are the two strongest print/digital additions per
   hour spent, and both are impossible without it.
6. **Bibliography growth** for the entries whose dates and people are now
   asserted. This is the real cost of accuracy and it cannot be skipped.
7. **Timeline, people index, map, graph.** Four views, all compiled.
8. **Chronology appendix + date lines in print.** 4–6 pages, no new design.

**Exit test:** every printed date has `status` and `basis`; no timeline point
without a record; the appendix fits its six pages.

### Pilot, then decide with evidence

9. **Six applications** — 010, 014, 037, 067, 146, 187. One per part of the book
   that a control genuinely serves. If these six are not clearly better than the
   prose, stop.
10. **Twelve plates**, one visual system, contact sheet review. Plates on screen
    and on posters; **not in the printed book** (47 pages for a text-only design
    that already works).
11. **Three QR codes in a printed proof**, per part, at 20 mm. Scan on paper, six
    devices. If it reads as furniture, print one at the front and none per entry.
12. **Three audio entries** and **ten notebooks**, both measured against the time
    they save a reader rather than the cost they add.
13. **One part's quizzes** (16 entries), seeded from claims.

### Defer

14. **Wolfram|Alpha API embedding.** Licence, no public price, third-party
    dependency in the critical path. Link out; embed nothing.
15. **Six profession lenses.** Highest liability, lowest scale: each needs a
    named practitioner reviewer. Pilot three; cap at three until reviewed.
16. **256 audio entries.** 256 × ~10 min ≈ 43 hours of audio and ≈ 1.2 GB. Part
    level (16 × ~40 min) gives most of the value for a quarter of the space.

### Decline for v1

17. **Plates in the printed book**, **full lineage panels in print** (~64 pages),
    **translation**, **accounts, comments, CMS, AI chat, per-entry social**,
    **a video channel**. Each turns a companion into a product with its own
    obligations, and the book must be able to ship without any of them.

---

## 8. Work programme

| Phase | Scope | Output | Estimate | Exit test |
|:--|:--|:--|--:|:--|
| **P0** Foundations | Base URL, schema, loader, registry, three views, 13 records | `make views` green on 13 | 4–5 days | Every record validates; every view declares its inputs |
| **P1** Reference layer | 256 entry pages, part pages, sitemap, citation, search index, dataset v0 | The MVP site | 4–6 days | 256 canonical URLs; no-JS read path; 0 broken links |
| **P2** Fact layer | Dates, people, places, bib growth, in waves of 32 | Timeline, people, map, graph; print appendix | 40–60 h review + 8 days build | Every printed date has status and basis |
| **P3** Produced objects | Plates (12 → 256), cards, 3 audio, 10 notebooks, 1 part of quizzes, offline bundle, QR pilot | Assets + a scan test | 4–6 weeks | Contact sheet passes; every app has a fallback; scan ≥ 95% |
| **P4** Applications | 6 pilot apps (T1/T2), then 20 | `/mw/apps/` | 3–5 weeks | Maths review + keyboard test per app |
| **P5** Lenses | 3 pilot lenses with practitioner review | `/mw/for/` | 2 weeks | Reviewer named; scope note present |
| **P6** Release engineering | Edition stamping, errata, dataset DOI, licence, hosting, link sweep | A maintained site | 1 week + ongoing | Quarterly sweep logged; owner named |

**Total:** 6–9 months part-time for everything; **two weeks** for P0 + P1, which is
the part that changes what the book is. Phases 3–5 are parallelisable and
stoppable. Every phase's exit test is executable, so this can be run by an agent
in batches exactly as the corpus programme was.

### 8.1 Dependency graph

```
P0 ──► P1 ──► P2 ──┬──► P3 (plates, cards, audio, dataset)
                   ├──► P4 (apps need records, not dates)
                   └──► P5 (lenses need claims + exits)
P6 runs from P1 onward, and gates the first printing of a code
```

---

## 9. Quality gates and invariants

The programme is only as good as what it refuses. These are the refusals:

1. **One home per fact.** A view that becomes the only place a fact lives is a
   defect, however convenient.
2. **No product without provenance.** `extracted` data never reaches print or the
   public site; it reaches a page marked *provisional*.
3. **No claim stronger than its register entry.** A conjecture is never styled as
   a theorem, in any format, by any view.
4. **No code without a destination that exists.** Print gate: pages live, domain
   funded, owner named, tombstone policy written.
5. **No page that needs a script to be read.**
6. **No determinism, no release.** A view whose output changes between identical
   builds is a bug, not a feature.
7. **No link without a health record.** 403 and 429 are recorded as unverified,
   not broken; the quarterly sweep is evidence, not intention.
8. **No silent omission.** A record missing a field produces a coverage report,
   never a quietly shorter page.
9. **No second source of truth.** The record points at the entry; the site is a
   build artefact; the dataset is compiled from both.

---

## 10. Costs, space and maintenance

| Item | Size | Note |
|:--|--:|:--|
| Current `build/` | ~40 MB | PDFs dominate |
| 256 entry pages + assets | 15–25 MB | MathML is heavy; assets shared |
| 256 plates (SVG) | 5–15 MB | Rule-generated, one per entry |
| Cards, corpus | 5–10 MB | PDF, 85 × 55 mm |
| Audio, 13 flagship | ~60 MB | ~5 MB each at speech bitrates |
| Audio, 16 part-level | ~300 MB | 40 min per part |
| Audio, all 256 | ~1.2 GB | The reason to decline it |
| Dataset + schema | 2–3 MB | CSV, JSON, JSON-LD |
| **Total, recommended scope** | **~150–200 MB** | Before audio at part level |

Maintenance is the real cost, and it is per-link, not per-page: a quarterly sweep
of 60 primary exits, a yearly archive snapshot, and a named owner. A site with 256
pages and no owner decays faster than a printed book, which is the one advantage
paper has.

---

## 11. Decisions the author still owns

Each with a recommended default, so work can start before the answer arrives.

| # | Decision | Recommendation |
|--:|:--|:--|
| 1 | Base URL and ten-year ownership | `https://ericmourant.xyz/mw`, registered ten years, owner named in `book.yaml` |
| 2 | Is the site part of the first edition or a following product? | Part of it, but never a dependency: the book ships without it |
| 3 | Does a page carry the full entry text? | No. Summary, expression, extras. The book remains the place to read the argument |
| 4 | QR coverage | Per part in print; per entry in the digital PDF; decide after the pilot |
| 5 | Plates in print? | Not in v1. Screen and posters only |
| 6 | Licence matrix | Text: all rights reserved or CC BY-NC-ND; dataset: CC BY 4.0; code: MIT; plates: CC BY-NC-SA; audio: same as text |
| 7 | Wolfram\|Alpha | Link out with an authored, tested query. No embedding, no licence |
| 8 | Profession lenses | Three, reviewed, capped until a practitioner signs each |
| 9 | Audio scope | Flagship 13 first; part level if listeners ask |
| 10 | Who maintains it | A named owner and a quarterly hour, written into the colophon |

---

## 12. Definition of done

The programme is complete when all of the following are true, and not before:

- every one of the 256 entries has a record that validates, with provenance on
  every fact;
- every view in the registry builds deterministically from those records, and
  `make views-check` is green;
- every entry has a canonical URL that resolves without JavaScript, and the
  printed code (where printed) decodes to it on paper;
- every claim a derivative asserts exists in the register with its kind intact;
- the printed book carries, at most, a date line, a chronology appendix, a QR
  block and a colophon note that the record already supports;
- the dataset is released, versioned and citable;
- errata, link health and the edition stamp have a named owner;
- and no fact in the system lives in two places.

---

## Appendix A — the resource record

```yaml
schema_version: 3
id: '067'
slug: euler-identity
tier: flagship                 # generated | earned | flagship
provenance: authored           # authored | extracted | imported

chronology:
  first: 1748
  last: 1748
  precision: year              # year | decade | century | millennium | unknown
  display: '1748'
  status: attested             # attested | attributed | traditional | disputed | unknown
  basis: euler1748             # a bibliography key, an identifier, or "unverified"
  region: Berlin
  also:
    - first: 1714
      who: Roger Cotes
      basis: cotes1714
      status: attested
      note: the logarithm form of the same relation

people:
  - name: Leonhard Euler
    role: author               # author | independent | populariser | critic | translator
    work: Introductio in analysin infinitorum
    basis: euler1748

places:
  - name: Berlin
    role: written              # written | born | taught | published
    lat: 52.52
    lon: 13.40

claims:
  - id: c1
    text: e to the power i pi, plus one, equals zero
    kind: theorem              # definition | theorem | proof-sketch | conjecture |
                               # empirical | model | analogy
    scope: the case x = pi of Euler's formula, for every complex x
    basis: euler1748
    status: attested

facets:
  discipline: complex-analysis
  themes: [constants, rotation, exponential]
  era: enlightenment
  difficulty: 2                # 1-5, editorial judgement
  prerequisites: ['066', '041']
  open_problem: false

exits:
  primary:
    kind: compute              # compute | read | look | cite | play
    label: Try e^(i pi) + 1
    target: https://www.wolframalpha.com/input?i=e%5E%28i+pi%29%2B1
    identifier: null
    verified: '2026-11-11'
  secondary:
    - kind: read
      label: Wikipedia, Euler's identity
      target: https://en.wikipedia.org/wiki/Euler%27s_identity
      identifier: Q204819
      verified: '2026-11-11'

app:
  tier: 1
  manifest: content/apps/euler-rotator.yaml

plate:
  rule: spiral-unit-circle
  params: {turns: 1, samples: 720}
  asset: design/plates/067.svg
  alt: The exponential spiral e to the power i t completing one turn of the unit circle.

audio:
  voice: en-AU
  duration_s: 0
  source_hash: ''

quiz:
  - q: What is e to the power i pi?
    answer: '-1'
    kind: numeric
    from: c1

licence: text-default          # per-field override of the book default
```

Field rules, in one table:

| Field | Type | Required at tier | Rule |
|:--|:--|:--|:--|
| `first`, `last` | int | generated | Astronomical numbering; 1 BCE is 0; never display a year 0 |
| `precision` | enum | generated | Controls rounding and the hedge |
| `status` | enum | generated | One of five; printed as A/C/T/D/U |
| `basis` | string | generated | Bibliography key, stable identifier, or `unverified` |
| `people[].role` | enum | generated | No role, no entry |
| `claims[].kind` | enum | earned | The only vocabulary a derivative may assert from |
| `facets.themes` | list | generated | From `content/vocab/themes.yaml` only |
| `facets.difficulty` | 1–5 | earned | Recorded as judgement, not measurement |
| `exits.primary` | object | earned | Exactly one; identifier preferred; `verified` is a date |
| `app`, `plate`, `audio`, `quiz` | objects | flagship | Absent is valid; the view degrades |

## Appendix B — the view module

```python
# tools/wonders/views/timeline.py
SPEC = {
    "id": "timeline",
    "grain": "corpus",
    "form": ("html", "svg"),
    "inputs": ("chronology.first", "chronology.precision", "chronology.status"),
    "outputs": ("build/site/timeline/index.html", "build/site/assets/timeline.svg"),
    "cost": "generated",
    "gate": "every point has a record; two panels; break drawn",
}

def render(records, ctx):
    """Return a list of written paths. Deterministic. No clock, no random."""
```

Adding a view is therefore: one module, one registry entry, one gate in
`views-check`. That is the property the whole plan exists to buy.

## Appendix C — estimates by entry

| Work | Minutes per entry | Corpus |
|:--|--:|--:|
| Machine draft of a record | ~2 (amortised) | 8 h |
| Review and sign a record | 20–30 | 85–128 h |
| Primary exit, verified | 10–30 | 43–128 h |
| Claim register | 10–15 | 43–64 h |
| Plate rule and curation | 5–20 | 21–85 h |
| Quiz, one part | — | 16 h per part |
| Notebook | 30–60 | 20–40 h (40 entries) |
| Lens | 120–240 | 6–12 h per lens |
| Application (T1/T2) | — | 0.5–3 days each |

The numbers that matter: the record review and the bibliography are the
programme. Everything else is compilation, and compilation is cheap.
