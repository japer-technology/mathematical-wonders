# 07 · Maintenance manual

How to work on this book now that its master is exploded into one file per
wonder, and how to keep the system healthy for years.

## 1. The master is now 256 files

There is no longer a single manuscript to edit. The 125 KB file you delivered was
split into `content/entries/NNN-slug.md` — one wonder per file — and the split is
lossless: a validator check re-reads the archive and refuses the build if a single
paragraph has drifted.

```
content/entries/067-euler-identity.md      ← you edit this
build/machine/book.md                      ← generated; never edit
```

Editing the generated file is the one thing that will waste your time: the next
build overwrites it. The rule is simple — **if it is under `build/`, it is
output.**

Why explode it at all: two editors no longer collide, a diff shows exactly which
wonder changed, each file carries its own metadata, and an assistant can be told
"rewrite 067" without touching 255 other entries.

## 2. The editing loop

```bash
make proof ID=067     # ~3 s: just that wonder, in the real page design
make watch ID=067     # the same, rebuilt on every save until Ctrl+C
make validate         # 1,550 structural checks, a few seconds
make all              # ~1 min: every book format (posters are separate)
```

`make all` deliberately leaves posters out: 256 posters at four sizes take far
longer than the book itself. `make posters-all` builds them, and
`make all POSTERS=1` includes them in a full run.

`make proof` writes `build/proof/067-euler-identity.pdf` and `.html`. The page
design is identical to the book's, so what you see there is what prints. One
difference: cross-references to other wonders appear as plain text, because in a
proof the other wonders are not present. Use
`--formats pdf,html,docx` (or `make proof` then `python wonders.py proof 067
--formats docx`) when you need the Word view too.

A sensible rhythm: edit, `make proof`, read it, fix, and only run `make all` when
a batch feels finished. Nothing in the source is affected by building.

## 3. Anatomy of a wonder

```markdown
---
id: '067'                        # permanent. Never change it.
slug: euler-identity             # matches the filename after the id.
title: Euler's identity
part: {numeral: V, slug: complex-numbers, title: Complex Numbers & Complex Analysis}
discipline: complex analysis
themes: [constants, rotation, exponential]      # lowercase-with-hyphens
expression:
  kind: math                     # math | mixed | statement | absent
  latex: 'e^{i\pi}+1=0'          # what the book typesets
  source: 'e^{iπ}+1=0'           # verbatim from your manuscript. Never edit.
  confidence: high               # high | medium | low | none
  notes: []                      # why the grade; what a reviewer must check
symbols:
  - {symbol: e, meaning: Euler's number, status: verified}
connections: ['066', '068']      # ids of related wonders; validator checks they exist
sources: [euler1748, cotes1714]  # keys in research/references.bib; validator checks them
status: editorial-review         # see §7
accessibility:
  spoken: e to the power i pi, plus one, equals zero.
  equations:                     # only if the body has extra display equations
    - {alt: "what the second display shows"}
  status: auto                   # auto | reviewed | missing
editorial:
  imported: false                # false = hand-authored. Migration will never overwrite it.
  gaps: ["..." ]                 # what is still missing. Keep this honest.
---

### The wonder
### The expression
### The meaning
### The symbols
### The discovery
### The insight
### The demonstration
### The significance
### The connections
### The reflection
```

The ten headings are the editorial standard (`02-style-guide.md`), not a
requirement of the build: the 253 imported entries use your three run-in labels
instead, and they typeset perfectly well.

Two fields carry most of the weight:

- `expression.source` is your original string. It is the audit trail. Even when
  `latex` replaces it on the page, `source` stays.
- `editorial.imported` protects your work: `false` means "this is hand-authored,
  do not re-import over it".

## 4. Where to change what

| You want to change | Edit | Then |
|:--|:--|:--|
| A wonder's prose | `content/entries/NNN-*.md` body | `make proof ID=NNN` |
| A wonder's formula | that file's `expression.latex` | `make proof ID=NNN` |
| Add a symbol definition | that file's `symbols` | `make validate` |
| Add a cross-reference | `connections` **and** a sentence in *The connections* | `make validate` |
| Add a citation | `research/references.bib`, then `sources` in the entry | `make validate` |
| Add a diagram | `design/figures/`, then `![alt text](../design/figures/x.svg)` | `make validate` |
| Title, subtitle, author, ISBN, licence | `book.yaml` | `make all` |
| Trim size, margins, leading | `book.yaml` → `profiles` | `make all`, then re-proof one wonder |
| Book typography, part openers, running heads | `design/theme.typ` | `make proof ID=067` |
| Posters | `design/poster.typ` | `make posters ID=067` |
| Covers | `design/cover.typ` | `make all` (recomputes the spine) |
| Website look and structure | `templates/book.css`, `templates/html.html` | `make web` |
| Word styles | `tools/make_reference_docx.py`, then run it with `--force` | `make word` |
| Ebook styling | `templates/epub.css` | `make epub` |
| A part's title or introduction | `content/parts.yaml` | `make all` |
| Preface, reading guide, epilogue | `content/front-matter/`, `content/back-matter/` | `make all` |

## 5. The six common jobs

**a. Deepen one wonder.** Open the entry, replace the three run-in paragraphs
with the ten-part treatment, fill `symbols`, `sources`, `connections`, add the
history you can cite, move `status` to `editorial-review`, and remove the gaps you
have actually closed. `make proof ID=NNN`.

**b. Fix a formula.** Change `expression.latex` only. If the fix changes what the
author originally wrote, say so in `expression.notes` — that field exists to
record exactly this. `make proof` renders the page; `make validate` checks the
braces and the stray characters.

**c. Add a source.** Append an entry to `research/references.bib`, quote details
you have checked, and add the key to the wonder's `sources`. If a detail is
unverified, say so in the BibTeX `note` — the bibliography deliberately prints
those warnings nowhere, so the note is for maintainers, not readers.

**d. Add a figure.** Put an SVG in `design/figures/`, reference it with alt text
from the entry body, and run `make validate`. Missing files and missing alt text
are errors, not warnings. The print PDF embeds vector art at full resolution; the
EPUB and HTML copy the file next to the page.

**e. Change the design.** Everything visual is in `design/` and `templates/`. No
design change should ever require editing `content/`. If it does, the design has
leaked into the content and that is a bug: file it, do not work around it.

**f. Change the book's identity.** `book.yaml` feeds the title page, PDF
metadata, DOCX properties, EPUB package, HTML `<head>` and both covers. Change it
once, rebuild, and check the colophon page and the cover.

## 6. Adding or removing wonders

The count is an invariant, not a setting. `256` is asserted in three places:
the validator's expected id range, the preface (16 × 16), and the title. Adding a
257th wonder is therefore an editorial decision with three consequences:

1. `tools/wonders/validate.py` → `range(1, 257)` becomes the new range.
2. The preface's arithmetic claim must change, or the book stops being 16 × 16.
3. `book.yaml` → `title`, and the covers, must change.

If you do expand, add the new entry with the next free id, never renumber
existing ones: `#w067` anchors appear in posters, links and any printed
cross-reference.

Removing a wonder is the same decision in reverse. Retire the id; do not reuse it
for a different subject, or every existing reference to `067` silently becomes a
reference to something else.

## 7. Status discipline

`draft → math-review → history-review → editorial-review → design-review →
author-approved → publication-ready`

- Move a status when the work it names has been done, not when it has been
  scheduled.
- `author-approved` and `publication-ready` are yours alone. The validator
  refuses them until the entry has a symbol table, sources, and a reviewed
  accessibility description.
- An assistant may take an entry to `editorial-review` and no further. This is
  written into `AGENTS.md` so it survives changes of tool.

## 8. Release checklist

1. `make validate` → zero errors, and `make test` → all tests pass.
2. `make all` → every format rebuilt from the same source.
3. Proof the print PDF on paper at 100%: running heads, folios, equation spacing.
4. `epubcheck` on a machine with Java (`docs/03-publishing.md` §4).
5. `veraPDF` on `build/pdf/…-a-2b.pdf` if archival deposit matters.
6. Open the DOCX in Word: headings in the navigation pane, equations editable.
7. Confirm ISBN, publisher and licence in `book.yaml`; rebuild.
8. Confirm `base_url` and `app_url` resolve; changing either requires
   regenerating the QR codes and posters before a print run.
9. Recompute the cover against the printer's current template (the spine formula
   assumes 0.0572 mm/page for 60# white offset).
10. Tag the release: `git tag -a v1.0.0 -m "First edition"`.
11. Keep the tagged commit. It is the only thing that can rebuild this exact book.

## 9. Troubleshooting

Errors met during this build, with the cause:

| Symptom | Cause | Fix |
|:--|:--|:--|
| `label <w067> does not exist` | a cross-reference to a wonder that is not in the document — normally in a one-wonder proof | proofs flatten links automatically; in the book, check the `#wNNN` target exists |
| `the argument 'content' is positional` | pandoc template passing a Typst positional parameter by name | position it, or give the parameter a default (`design/book.typ.tpl`) |
| `expected "a4"… found array` | `page(paper:)` takes a named size, not a pair of lengths | use `width:`/`height:` (`design/theme.typ`) |
| `unexpected argument: fill` on `outline` | Typst's outline has no leader-fill parameter in 0.15 | style the outline with show rules instead |
| `PDF/UA-1 error: missing alt text` | inline mathematics has no alternative text | expected; PDF/UA is not achieved (`docs/03-publishing.md` §5) |
| page mostly blank after a proposition | a `100%` height inside the quote block | height must come from content (`design/theme.typ`) |
| table runs off the page | pandoc wraps tables in `#figure`, which cannot break | `unwrap_table_figures` in `build.py` |
| `Cevas theorem` in a heading | Typst parses `’` into a smartquote element | `plain()` must return the character (`design/theme.typ`) |
| `make: command not found` | GNU make is not on Windows by default | `winget install ezwinports.make`, or use `python wonders.py` (`docs/README.md`) |
| build prints "no alt text for N equation(s)" | a body display equation has no `accessibility.equations` entry | add one, or accept an untagged PDF |

## 10. What the system deliberately does not do

- **No automatic index.** Human term selection; the searchable catalogue covers
  the digital editions.
- **No PDF/X.** Typst has no PDF/X mode; the documented alternatives are in
  `docs/03-publishing.md` §2.
- **No PDF/UA-1.** Blocked by inline mathematics without alt text; demonstrated
  rather than faked.
- **No translation tooling.** The content model is translation-ready; nothing
  translates.
- **No proofreading.** The validator checks structure, references and
  notation — never whether a mathematical claim is true.

## 11. Committed binary growth

Decision recorded 2026-12-04: the poster matrix (`build/posters`, about
640 MB) is committed in full. It is affordable at this size, and the matrix
is a product of the book. The threshold to revisit is the next doubling —
another size, another format, or the edition programme filling
`build/editions/` — at which point the matrix should move to a release
artefact regenerated from the plate masters rather than a committed tree.

## 12. Handover

- A human editor starts at `docs/README.md`, then `02-style-guide.md`.
- An AI assistant starts at `AGENTS.md`. It is tool-agnostic and states the
  sources of truth, the voice, the accuracy rules, and the status ceiling an
  agent may not cross.
- A typesetter needs `design/DESIGN.md` and `design/theme.typ`.
- A publisher needs `docs/03-publishing.md` and `book.yaml`.

Every one of those documents is expected to drift. When a number in a document
disagrees with `make status` or `build/reports/validation.md`, the build is right
and the document is a bug.
