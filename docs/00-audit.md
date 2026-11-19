# 00 · Repository audit

What was delivered, what it contains, what is missing, and what must never be
lost. Written before anything was moved; the numbers are measured, not estimated.

## 1. Inventory as delivered

| File | Size | What it is |
|:--|--:|:--|
| `README.md` | 21,909 B | The mission brief, now preserved verbatim in `docs/brief.md`; `README.md` is the front door. |
| `256_Mathematical_Wonders.md` | 125,436 B | The manuscript: 256 entries in 16 parts, plus preface, reading guide and epilogue. |
| `256_Mathematical_Wonders.docx` | 84,553 B | A Word export of the same text. No embedded images (`word/media` count: 0). |
| `20_beautiful_equations_and_hidden_connections.md` | 9,457 B | An earlier sampler: twenty equations, with LaTeX delimiters. |

Git history: two commits. No branches, no tags, no CI, no build scripts, no
tooling of any kind. The repository was a folder of documents.

All four files were moved to `archive/original-import/` with `git mv`, so their
history follows them, and their SHA-256 digests are recorded in the migration
report (`catalogue/export/migration-report.json`).

## 2. What the manuscript actually contains

- **256 entries, numbered 001–256, with no gaps and no duplicates.** Sixteen
  parts of sixteen, matching the preface's claim that 256 = 16 × 16 = 2⁸.
- **Every entry is structurally identical**: a heading, an optional formula, and
  exactly three labelled paragraphs — *What it says*, *The hidden connection*,
  *Why it matters*.
- **The formula is stored as a backtick code span**, not as mathematics:
  `e^{iπ}+1=0`. The file contains zero `$$` blocks, zero `\[ … \]` blocks and
  zero LaTeX environments, so no typesetting engine could render it.
- **255 of 256 entries carry a formula**; `001. Peano axioms` carries none.
- **12,436 words** in total, or about 49 words per entry — roughly a paragraph.
- **No** citations, bibliography, footnotes, figures, images, symbol tables,
  derivations, worked examples, or cross-references between entries.
- **No** duplicate or contradictory entries were found.

The second file, `20_beautiful_equations…`, uses proper LaTeX delimiters and
covers twenty subjects that all appear in the 256-entry collection: Euler's
identity, Euler's formula, Noether's theorem, Einstein's field equation,
mass–energy equivalence, the Schrödinger equation, Maxwell's equations, the
spacetime interval, the Euler characteristic, the Fourier transform, Bayes's
theorem, the central limit theorem, the law of large numbers, Shannon entropy,
Boltzmann entropy, the Planck relation, the de Broglie wavelength, the
Heisenberg uncertainty principle, Gauss's law, and the fundamental theorem of
calculus. It is an earlier seed of the same book, not a separate work, and it
overlaps the main manuscript. It has been **archived, not merged**: merging would
have duplicated text and risked overwriting the author's later phrasing.

## 3. What was missing

| Requirement (README) | State on arrival |
|:--|:--|
| One authoritative source per fact | Partly: one file, but no structured metadata at all |
| Canonical catalogue with permanent IDs, symbols, history, sources, status | Absent |
| Typesettable mathematics | Absent — notation was code spans |
| Any publication output other than a Word file | Absent |
| Ten-part chapter structure (wonder, expression, meaning, symbols, discovery, insight, demonstration, significance, connections, reflection) | Absent; entries have three prose fields |
| Historical attribution and citations | Absent in all 256 entries |
| Symbol explanations | Absent in all 256 entries |
| Accessibility descriptions | Absent |
| Design system | Absent |
| Build, validation, CI | Absent |
| Agent instructions | Absent |

## 4. What must be preserved

1. **Every sentence the author wrote.** The body text of all 256 entries is
   carried into `content/entries/` unchanged, including its typographic quotes
   and its British spelling. A validator check re-reads the archive and confirms
   that each paragraph still appears verbatim; it fails the build if one does
   not.
2. **The selection and ordering of the 256 wonders.** Not one was added,
   removed, renumbered or reordered. The sixteen parts and their introductory
   paragraphs are carried over word for word.
3. **The author's notation, as written.** Each entry keeps the original formula
   string in `expression.source`, even where a LaTeX rendering now sits beside it.
4. **The delivered files themselves**, at their original bytes, in
   `archive/original-import/`.

## 5. Judgements made during the audit

- **The manuscript is complete in structure and incomplete in depth.** All 256
  entries exist; none has the history, sources or worked example that a book of
  this ambition needs. This is recorded per entry in `editorial.gaps` rather than
  quietly fixed, because filling 253 gaps is an authorial act, not a migration.
- **The notation has to be converted** or nothing can be typeset. It was
  converted mechanically and graded: 194 entries convert at high confidence, 62
  are flagged for review (mostly because a capital sigma might name a matrix
  rather than a sum, or because a verbal statement sits inside a formula).
- **Seventy-two "formulas" are not formulas.** They are verbal propositions —
  *every planar map is 4-colourable*. Manufacturing LaTeX for them would
  misrepresent the author, so they are typeset as propositions from their
  original text.
- **The 1,529 recorded gaps are the real backlog.** They are enumerated in
  `04-editorial-status.md`, not hidden.

## 6. Where the project stands after this work

| | Before | After |
|:--|--:|--:|
| Entries with structured metadata | 0 | 256 |
| Entries with typesettable mathematics | 0 | 184 (72 statements + 1 with no formula are typeset as prose) |
| Publication formats | 1 (Word, by hand) | 8 (print PDF, digital PDF, PDF/A-2b, DOCX, EPUB 3, HTML + catalogue, plain text, posters + covers) |
| Automated checks | 0 | 1,543 |
| Words | 12,436 | 15,499 |
| Entries at `editorial-review` or beyond | 0 | 3 |
