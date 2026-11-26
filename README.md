# 256 Mathematical Wonders

A book of 256 mathematical expressions — one per wonder, in sixteen parts — and
the workshop that produces it. The prose lives in `content/entries/`; every
edition is generated from there, so no format is ever edited by hand.

**Current state:** 256 entries, 284,286 words, 16 parts. The print edition is
852 pages at 156 × 234 mm; the digital edition is 1,052 pages at A5. The same
manuscript produces the print PDF, the digital and archival PDFs, the Word
edition, EPUB 3, the website, a plain-text edition, posters, a single-file
offline book, and `mw.html` — the book as one application.

## Build it

```bash
make setup          # once: Python environment, pinned dependencies, Word styles
make validate       # 1,293 structural checks — run before you commit
make proof ID=067   # one wonder in the real page design, about two seconds
make all            # every publication format
```

`make all` builds every book format and the views. Posters are separate —
`make posters-all`, or `make all POSTERS=1` to include them.

`make editions` renders the art editions: the same manuscript at every trim
declared in `book.yaml` — 27 of them, from a 60 × 90 mm miniature to a
500 × 700 mm giant — one PDF per trim under `build/editions/<trim>/`, with the
typographic spec it solved and a manifest of page counts and spine widths.

Typst and Pandoc must be on `PATH` (`winget install Typst.Typst`,
`winget install JohnMacFarlane.Pandoc`). On Windows, `make` comes from
`winget install ezwinports.make`; every target has a `python wonders.py ...`
equivalent listed in [`docs/README.md`](docs/README.md).

Outputs land in `build/`, one directory per format, never mixed with the
sources.

## Where things live

| Path | What it is |
|:--|:--|
| `content/entries/` | the book: one file per wonder, YAML facts and Markdown prose |
| `content/resources/` | the record layer: dates, people, claims and bases, one per wonder |
| `research/references.bib` | the bibliography every historical claim is measured against |
| `design/`, `templates/` | typography, colour, cover, page design, stylesheets |
| `tools/wonders/` | the pipeline: loader, validator, builders, views |
| `docs/` | the map, the architecture, the publishing record |
| `archive/original-import/` | the author's manuscripts, byte-identical and never edited |
| `build/` | generated publications and reports |

## Read next

- [`docs/README.md`](docs/README.md) — the map, and the exact command for every target.
- [`AGENTS.md`](AGENTS.md) — operating rules for anyone, human or machine, editing the book.
- [`docs/01-architecture.md`](docs/01-architecture.md) — how the pipeline works and why these tools.
- [`docs/brief.md`](docs/brief.md) — the original brief, preserved verbatim.

© 2026 Eric Mourant +AI.
