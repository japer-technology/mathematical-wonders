# 05 · Progress record

What was done, in the seven phases the brief specified, with what is verified and
what is not. This is the engineering log; the live figures come from
`make status` and `build/reports/validation.md`, and the remaining backlog is
recorded below.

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

- Validator: 1,294 checks over catalogue integrity, schema conformance,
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
| Automated checks | 1,294 (0 errors) |
| Print PDF | 107 pages, 1.21 MB, 156 × 234 mm |
| Digital PDF | hyperlinked, bookmarked, searchable |
| Archival PDF | PDF/A-2b, XMP `pdfaid:part = 2` |
| Word equation objects | 667 |
| MathML expressions | 295 (HTML), 295 (EPUB) |
| Build time | 5.9 s for every format; 1.5 s for a single-wonder proof |

These figures are a snapshot of the build at the time of writing. `make status` prints the current sizes, and `build/reports/validation.md` reports the current artefact counts.

## What is deliberately unfinished

1. **PDF/UA-1.** Blocked by inline mathematics without alt text; demonstrated and
   documented rather than faked (`docs/03-publishing.md` §5). EPUBCheck, by
   contrast, has been run against the EPUB and passes clean
   (`docs/03-publishing.md` §4).
2. **The review ladder.** All 256 entries are written to the ten-section
   standard (309,361 words) and sit at `editorial-review`. What remains is the
   author's mathematical and historical review, and the spoken-description
   hearing across all 256 entries recorded in
   `11-closing-the-two-worklists.md`; the five swapped entries (013, 025, 101,
   157, 168) go first.
3. **No index.** Requires human term selection; the searchable catalogue serves
   the same need for the digital editions.
4. **Poster art direction.** One typographic family exists; expression-specific
   variants are designed but not yet commissioned.

## December programme: critique response and selection swaps (2-3 December 2026)

- Implemented the recommendations of `docs/critique-openai-6.1-sol.md`: 256
  differentiated payoff sentences; nine display repairs (001, 061, 067, 165,
  185, 217, 228, 240, 250) with every `expression.source` untouched; the
  preface's statement of the physics-heavy emphasis; epistemic hedges in the
  openings of 223, 224, 255 and 256.
- Five author-approved selection swaps, replace-in-place, recorded in
  `docs/selection-swaps.md`: 013 Cantor's diagonal argument, 025
  max-flow/min-cut, 101 linear programming duality, 157 least squares, 168
  error-correcting codes. Displaced content absorbed into 012, 149, 158 and
  167; Cramer's rule re-homed in 100 on 2026-12-04.
- Plate system rebuilt (design/plates, plates.yaml, captions, fit sheet);
  poster matrix completed: PDF and SVG across six sizes, PNG across three —
  16 folders of 256 plus data and plates-light. T-shirt chest prints completed
  for all 256 in PDF.
- EPUB, Word and plain-text outputs rebuilt from the post-swap manuscript;
  `make validate` 0 errors, `make test` 116 OK.

## Critique remediation (4 December 2026)

Fixes applied against `docs/critique-deepseek-4-pro.md`, finding by finding:

- **H1 (dead baked address):** `book.yaml` now points at
  `https://ericmourant.xyz/mw` and `https://ericmourant.xyz/mw/mw.html` — the
  documented ten-year home (`brainstorm/plan.md`); `japer.tools` is
  unregistered (RDAP 404 on 2026-12-04), so the undocumented change made in a
  December commit was reverted. Web, QR codes and citations regenerated from
  the new address. Uploading the built site (including `mw.html`) remains a
  release step on the author's own infrastructure.
- **H1 revisited (2026-12-04, afternoon):** the author registered `japer.tools`
  and deployed the single-file edition at `https://www.japer.tools/mw.html`
  (the apex does not resolve, so the `www` form is mandatory). `app_url`
  moved accordingly; all 256 QR codes regenerated and verified — every code
  decodes to `https://www.japer.tools/mw.html?w=NNN` at 300 dpi (256 of 256,
  no foreign payloads). Book PDFs, art editions and posters rebuilt from the
  new codes. `base_url` still names `ericmourant.xyz/mw`.
- **H2 (Cramer's rule missing):** the rule is named and stated, with its 1750
  attribution and key (cramer1750), in 100's connections section;
  `selection-swaps.md` now says what exists.
- **H3 (dead status register):** 04 is marked retired; this document now
  carries the December work; both point at `make status` for live figures.
- **H4 (review debt):** bibliography details for every new key were checked
  against published records on 2026-12-04 (cantor1874, cantor1891, ford1956,
  menger1927, elias1956, legendre1805, gauss1809, hamming1950,
  kantorovich1939, gale1951) and the entries' gaps updated; the symbols of the
  five new entries were verified; their spoken descriptions were
  hand-authored. The author's mathematical and historical review, the
  remaining spoken descriptions across the other 251 entries, and the three
  missing attribution keys (Dantzig 1947, von Neumann, Golay 1949) stand as
  the recorded backlog.
- **M1 (commit messages):** the five "Go" commits are left as they stand —
  rewriting history is the author's call. The standard going forward: commit
  messages name the entries changed and the decisions taken.
- **M2 (byte-stability):** the EPUB and DOCX writers now stamp fixed dates and
  zip timestamps; the Typst templates compile with a fixed edition-year date
  (the archival PDF/A profile requires a document date). Verified by two
  consecutive builds hashing equal.
- **M3 (search):** the search index and the catalogue page now index the full
  plain body text, so the displaced titles are findable again.
- **L1-L4:** the empty A1 poster directories are deleted; the two content nits
  are fixed in 013 and 157; the poster-matrix growth decision is recorded in
  `07-maintenance.md`; `docs/thoughts-openai-6-instant.md` remains untracked
  and untouched — it is the author's scratch file, and whether to commit it is
  his call.

## Deep-review fixes (4 December 2026)

A deep post-commit audit of the remediation found and fixed three further
defects:

- **Word edition ran every heading on.** The reference styles lacked page
  breaks, so part and wonder headings flowed after the previous chapter's last
  entry. `make_reference_docx.py` now sets page-break-before on Heading 1 and
  Heading 2; the reference document and the Word edition are rebuilt.
- **The print book's part openers carried no emblem.** The image system
  (09-image-system.md §9) assigns each part a wreath printed at 52 % of the
  text width; the Typst theme never drew it. The level-1 show rule now places
  the part's emblem under the accent rule, matching the HTML, EPUB and Word
  editions.
- **references.bib was structurally broken in 106 records.** The verification
  waves had inserted their notes after the record's closing brace, leaving a
  stray `},` and an orphaned note; no parser check caught it because the
  validator only greps keys. All 106 records are repaired, the brace balance
  now closes at zero, and the duplicate cramer1750 key introduced in the
  remediation is removed (the original record, details checked, stands).
  Verified: 785 records, unique keys, balanced braces, and the Sources
  sections of the text edition render the repaired records correctly.

Also verified in this pass: the catalogue search finds the displaced material
in a real browser (Pascal 8 hits, Cramer 1, Vandermonde 2); the PDF part
openers sit alone at the top of fresh pages; the EPUB archive is structurally
valid (mimetype first and stored, manifest hrefs resolve, fixed identifier and
dates); the DOCX carries 272 drawn marks; and the archival PDF declares
PDF/A-2b (pdfaid part 2, conformance B).

## Reproducing everything

```bash
make setup     # once: Python environment, pinned dependencies, Word styles
make all       # every format
make validate  # 1,294 checks
make status    # what exists, and its size
```

A clean checkout plus those three commands reproduces every file in `build/`
byte-for-byte: the EPUB, DOCX, PDF, cover, poster and HTML writers all stamp
fixed dates and identifiers (verified by two consecutive builds hashing equal
on 2026-12-04).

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
