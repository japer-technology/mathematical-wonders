# 05 · Progress record

What was done, in the seven phases the brief specified, with what is verified and
what is not. This is the engineering log; the writing backlog lives in
`04-editorial-status.md`.

## Phase 1 — Audit

- Read all four delivered files; measured structure rather than trusting the
  preface. Result: 256 entries, 001–256 with no gaps, sixteen parts of sixteen,
  every entry in the same four-field shape, 12,436 words, zero citations, zero
  images, zero formulas in typesettable form.
- Recorded SHA-256 for each original. → `docs/00-audit.md`,
  `catalogue/export/migration-report.json`.

## Phase 2 — Design

- Chose the architecture (one entry per wonder → assembled Markdown → six
  writers) and the toolchain (Pandoc as hub, Typst as typesetter, Python as
  conductor). Trade-offs recorded, including the reasons LaTeX, Quarto and
  KaTeX were rejected. → `docs/01-architecture.md`.
- Fixed the entry contract and wrote it as a JSON Schema.
- Wrote the editorial standard and the agent instructions. → `docs/02-style-guide.md`,
  `AGENTS.md`.

## Phase 3 — Migration

- `git mv` of all four delivered files into `archive/original-import/`.
- Parser for the manuscript's four-field grammar; split into 256 entry files,
  sixteen part records, preface, reading guide, epilogue.
- Notation converter written and tuned against the real data: three
  classifications (`math`, `mixed`, `statement`), symbol tables for Greek,
  relations, operators, superscripts and subscripts, with a confidence grade and
  reasons per entry.
- Verified: 256 files, ids contiguous, slugs unique, prose byte-identical to the
  archive (validator check `preserve.text`).

## Phase 4 — Working pipeline

- Assembler produces `build/machine/book.md` (141 KB) from the catalogue.
- Eight outputs build: print PDF, digital PDF, PDF/A-2b, DOCX, EPUB 3, HTML +
  catalogue page, plain text, posters and covers.
- Typst book template: title page, colophon, contents, part openers, wonder
  headings, propositions, equation blocks, running heads and folios.
- Word reference document generated with real styles and print-profile margins.
- Poster system: one layout, two registers (paper and nocturne), four sizes,
  three formats, equation scale computed from formula length.
- Cover system: ebook artwork and a print wrap whose spine is computed from the
  actual page count.
- Defects found and fixed by looking at rendered pages: a `100%`-height rule that
  inflated every page containing a proposition (270 pages, then 111), typst
  smart quotes disappearing from heading text, table figures that could not
  break across pages, and a heading layout where number and title collided on one
  line.

## Phase 5 — Catalogue integration

- All 256 entries carry structured metadata, a canonical expression, a spoken
  description, and an explicit gap list.
- Three wonders written to the full ten-part standard: 001 Peano axioms, 067
  Euler's identity, 256 AdS/CFT correspondence — 3,280 words, 15 sourced
  references, symbol tables, connections, and labelled conjectures.
- The other 253 preserved verbatim and marked `draft`.

## Phase 6 — Quality and automation

- Validator: 1,293 checks over catalogue integrity, schema conformance,
  notation, accessibility, references, style, statuses, preservation and the
  built artefacts themselves. Current state: **0 errors, 0 warnings, 653 notes.**
- Report written to `build/reports/validation.md` and `.json` after every run.
- One GitHub Actions workflow builds and validates on push, and uploads the
  publications.
- Pinned dependencies in `pyproject.toml`; `make setup` from a clean checkout.

## Phase 7 — Editorial readiness

- Gap register, per-part word counts, notation review list, and a ranked set of
  next actions. → `docs/04-editorial-status.md`.
- Decisions that belong to the author are separated from work an agent may do.

## Measured state

**Early snapshot.** These figures date from the first complete build, before the
writing programme; they are kept as a record, not as current fact. Run
`make status` for today's sizes.

| | Value |
|:--|--:|
| Entries | 256 (16 parts × 16) |
| Words | 15,499 |
| Formats built | 8 |
| Automated checks | 1,293 (0 errors) |
| Print PDF | 107 pages, 1.21 MB, 156 × 234 mm |
| Digital PDF | hyperlinked, bookmarked, searchable |
| Archival PDF | PDF/A-2b, XMP `pdfaid:part = 2` |
| Word equation objects | 667 |
| MathML expressions | 295 (HTML), 295 (EPUB) |
| Build time | 5.9 s for every format; 1.5 s for a single-wonder proof |

These figures are a snapshot of the build at the time of writing. `make status` prints the current sizes, and `build/reports/validation.md` reports the current artefact counts.

## What is deliberately unfinished

1. **PDF/UA-1.** Blocked by inline mathematics without alt text; demonstrated and
   documented rather than faked (`docs/03-publishing.md` §5).
2. **EPUBCheck.** Not run: no JVM on this machine. The command that closes the gap
   is in the publishing document.
3. **The review ladder.** All 256 entries are written to the ten-section
   standard (284,286 words), but 253 still carry `draft` until the claim-check
   register, the math and history reviews and the spoken-description hearing
   recorded in `11-closing-the-two-worklists.md` are worked through.
4. **No index.** Requires human term selection; the searchable catalogue serves
   the same need for the digital editions.
5. **Poster art direction.** One typographic family exists; expression-specific
   variants are designed but not yet commissioned.

## Reproducing everything

```bash
make setup     # once: Python environment, pinned dependencies, Word styles
make all       # every format
make validate  # 1,293 checks
make status    # what exists, and its size
```

A clean checkout plus those three commands reproduces every file in `build/`.

## Toolchain installed for this work

| Tool | Version | Source |
|:--|:--|:--|
| Typst | 0.15.1 | `winget install Typst.Typst` (user scope) |
| Pandoc | 3.13 | `winget install JohnMacFarlane.Pandoc` (user scope) |
| GNU Make | 4.4.1 | `winget install ezwinports.make` (user scope) |
| Python | 3.11.16 | existing, pinned in `.venv` by `uv` |
| Python packages | PyYAML 6.0.3, jsonschema 4.26.0, pypdf 6.21.4, pillow 13.0.0, python-docx 1.2.0, resvg-py 0.5.0, pypdfium2 5.14.0 (QA only) | `pyproject.toml`, exact pins |

No TeX distribution was installed. Everything that would have needed one is
produced by Typst or Pandoc.
