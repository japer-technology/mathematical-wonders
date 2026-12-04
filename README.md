# [Mathematical Wonders](https://ericmourant.xyz/mw/mw.html) by [Eric Mourant](https://ericmourant.xyz) [+AI](https://plus-artificial-intelligence.org)

[![build](https://github.com/japer-technology/mathematical-wonders/actions/workflows/build.yml/badge.svg)](https://github.com/japer-technology/mathematical-wonders/actions/workflows/build.yml)

A book of 256 mathematical expressions — one per wonder, in sixteen parts — and
the workshop that produces it. The prose lives in `content/entries/`; every
edition is generated from there, so no format is ever edited by hand.

<img src="build/epub/cover.png" alt="Cover of 256 Mathematical Wonders" width="320">

**Current state:** 256 entries, 309,361 words, 16 parts, all at
`editorial-review`. The print edition is 872 pages at 156 × 234 mm; the digital
edition is 1,069 pages at A5. The same manuscript produces the print PDF, the
digital and archival PDFs, the Word edition, EPUB 3, the website, a plain-text
edition, posters, a single-file offline book, and `mw.html` — the book as one
application.

## Read it

| Edition | File |
|:--|:--|
| Digital PDF (A5) | [`build/pdf/256-mathematical-wonders-digital.pdf`](build/pdf/256-mathematical-wonders-digital.pdf) |
| Print PDF (156 × 234 mm) | [`build/pdf/256-mathematical-wonders-print.pdf`](build/pdf/256-mathematical-wonders-print.pdf) |
| EPUB 3 | [`build/epub/256-mathematical-wonders.epub`](build/epub/256-mathematical-wonders.epub) |
| HTML site | [`build/html/index.html`](build/html/index.html) |
| One-file application | [`build/html/mw.html`](build/html/mw.html) |
| Plain text | [`build/text/256-mathematical-wonders.txt`](build/text/256-mathematical-wonders.txt) |

## Build it

```bash
make setup          # once: Python environment, pinned dependencies, Word styles
make validate       # 1,294 structural checks — run before you commit
make test           # 117 unit tests
make proof ID=067   # one wonder in the real page design, about two seconds
make all            # every publication format
```

`make all` builds every book format and the views. Posters are separate —
`make posters-all`, or `make all POSTERS=1` to include them.

`make editions` renders the art editions: the same manuscript at every trim
declared in `book.yaml` — 27 of them, from a 60 × 90 mm miniature to a
500 × 700 mm giant — one PDF per trim under `build/editions/<trim>/`, with the
typographic spec it solved and a manifest of page counts and spine widths.
Posters are committed in full under `build/posters/` — sixteen folders of
256, one file per wonder per size. The art editions are not committed:
`make editions` builds them, and the release workflow attaches them to each
GitHub Release.

Typst and Pandoc must be on `PATH` (`winget install Typst.Typst`,
`winget install JohnMacFarlane.Pandoc`). CI pins Typst 0.15.1 and Pandoc 3.13;
use the same versions when a build must match the published artefacts. Python
3.10 or newer is required; `make setup` uses `uv` when it is installed and a
standard virtual environment otherwise. On Windows, `make` comes from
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

## Licence

Two licences, two halves:

- **The publishing system** — `tools/`, `tests/`, `wonders.py`, `Makefile`,
  `pyproject.toml`, `.github/`, `catalogue/schema/` — is [MIT](LICENSE).
- **The book** — `content/`, `design/`, `templates/`, `research/`, `archive/`,
  `docs/`, `book.yaml`, and everything under `build/` — is © Eric Mourant +AI,
  licensed under
  [CC BY-NC-ND 4.0](LICENSE-CC-BY-NC-ND-4.0.txt): share it with attribution, but
  not commercially, and not in adapted form — translations included — without
  permission.

## Read next

- [`docs/README.md`](docs/README.md) — the map, and the exact command for every target.
- [`AGENTS.md`](AGENTS.md) — operating rules for anyone, human or machine, editing the book.
- [`docs/01-architecture.md`](docs/01-architecture.md) — how the pipeline works and why these tools.
- [`docs/brief.md`](docs/brief.md) — the original brief, preserved verbatim.
- [`CITATION.cff`](CITATION.cff) — how to cite the book.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — how to propose a change.

© 2026 Eric Mourant +AI. Licensed as above.
