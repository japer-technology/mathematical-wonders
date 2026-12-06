# Start here

This repository is the book and the workshop that produces it. This page is the
map; the original brief is [`brief.md`](brief.md).

## Read in this order

| Document | What it answers |
|:--|:--|
| [`00-audit.md`](00-audit.md) | What was delivered, what it contained, what is missing, what was preserved |
| [`01-architecture.md`](01-architecture.md) | How the system works and why these tools were chosen |
| [`02-style-guide.md`](02-style-guide.md) | The editorial standard: voice, structure, accuracy, citation |
| [`03-publishing.md`](03-publishing.md) | What each output is, which standards are actually met, printer profiles |
| [`04-editorial-status.md`](04-editorial-status.md) | The gap register as it stood before the writing programme — retired snapshot (29 October 2026); live figures: `make status` |
| [`05-progress.md`](05-progress.md) | What was built, phase by phase, and what is deliberately unfinished |
| [`06-migration-map.md`](06-migration-map.md) | Where every delivered file went, and what changed on the way |
| [`07-maintenance.md`](07-maintenance.md) | **How to work on the book now**: edit, proof, rebuild, release, troubleshoot |
| [`08-corpus-enhancement-plan.md`](08-corpus-enhancement-plan.md) | The proposal that produced the current entries — superseded, kept as a record |
| [`09-image-system.md`](09-image-system.md) | **What an image may be, how big, and what each page size carries** — measured, with the fill order and the drawing brief |
| [`10-web-and-views.md`](10-web-and-views.md) | The view layer: entry and part pages, citations, sitemap, search index, dataset — and how to add a view |
| [`11-closing-the-two-worklists.md`](11-closing-the-two-worklists.md) | The proposal for closing the two standing worklists (sources-check, spoken review) — awaits decision |
| [`brainstorm/00-overview.md`](brainstorm/00-overview.md) | What the programme is: digital resources first, with the few print-form changes priced separately |
| [`brainstorm/plan.md`](brainstorm/plan.md) | **The programme that sequences all of it**: augment the record, compile the views, with gates and costs |
| [`../design/DESIGN.md`](../design/DESIGN.md) | Typography, colour, grid, poster and cover specifications |
| [`../AGENTS.md`](../AGENTS.md) | Operating instructions for AI assistants |

## Do this

```bash
make setup      # once: Python environment, pinned dependencies, Word styles
make proof ID=067   # one wonder, real page design, ~3 s
make status     # what exists, and how big it is
make validate   # 1,550 checks: structure, notation, references, records, artefacts, layout
make test       # 117 unit tests for the build and view layers
make all        # every publication format
```

On Windows, `make` comes from `winget install ezwinports.make`; every target has
an exact equivalent if you would rather not install it:

| Target | Equivalent |
|:--|:--|
| `make setup` | `uv venv .venv --python python` then `uv pip install --python .venv/Scripts/python -e ".[qa]"` and `.venv/Scripts/python tools/make_reference_docx.py --force` |
| `make proof ID=067` | `python wonders.py proof 067` |
| `make validate` | `python wonders.py validate` |
| `make test` | `.venv/Scripts/python -m unittest discover -s tests` |
| `make all` | `python wonders.py build all` |
| `make book` | `python wonders.py build pdf` |
| `make web` | `python wonders.py build web` |
| `make epub` | `python wonders.py build epub` |
| `make word` | `python wonders.py build word` |
| `make text` | `python wonders.py build text` |
| `make qr` | `python wonders.py qr` |
| `make catalogue` | `python wonders.py catalogue` |
| `make records` | `python wonders.py records`; `make record-check` audits the records |
| `make views` | `python wonders.py views`; `make views-check` proves coverage and determinism |
| `make clean` | removes generated artefacts (sources and catalogue untouched) |
| `make posters ID=067` | `python wonders.py posters --ids 067 --sizes A4,A3,A2,square --formats pdf,svg,png` |
| `make editions` | `python wonders.py edition` — every trim in `book.yaml` (add `EDITIONS=a6,a4` for a subset) |
| `make editions-sheet` | `python tools/make_edition_sheet.py` — `build/reports/editions-ladder.png`, one page from every trim |
| `make status` | `python wonders.py status` |
| `make app-check` | `python tools/check_app.py` (needs Chrome, Chromium or Edge) |

Typst and Pandoc must be on `PATH` (both install with `winget`: `Typst.Typst`,
`JohnMacFarlane.Pandoc`).

Outputs land in `build/`, organised by format, never mixed in with the sources:

```
build/pdf/       print, digital and PDF/A-2b interiors, print cover
build/docx/      Word edition with native equations and drawings
build/epub/      EPUB 3 and its cover artwork
build/html/      the site and its searchable catalogue
build/text/      portable plain-text edition
build/reports/   validation and editorial-audit reports
build/posters/   posters by file type and size, plus their data   (make posters-all)
build/machine/   the assembled manuscript and exports             (make all)
build/typst/     the generated Typst sources                     (make all)
build/qr/        the printed QR codes and their manifest         (make all)

# Not committed — generated on demand. The art editions are rebuilt and
# attached to each GitHub Release; the other folders regenerate as their
# commands run.
build/editions/  the art editions, one PDF per trim     (make editions)
build/fit/       the per-trim measurements              (fit.py)
build/proof/     one-wonder proofs                      (make proof ID=067)
build/probe/     temporary render probes
```

## The three things worth knowing first

1. **`content/entries/` is the book.** One file per wonder; YAML facts, Markdown
   prose. Everything else in the repository is either a tool or an artefact.
2. **`archive/original-import/` is the author's manuscripts, byte-identical.**
   A validator check proves the migrated text still matches it paragraph by
   paragraph, and fails the build if it stops.
3. **Every wonder is now at the intended standard** — 256 entries, 262,155 words,
   ten sections each, all at `editorial-review` pending independent review. What
   comes next is the record layer described in `brainstorm/plan.md`, which turns
   those facts into pages, timelines, plates and a dataset without re-authoring
   them.
