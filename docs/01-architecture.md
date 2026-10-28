# 01 · Architecture

One authoritative manuscript. Many professional publications. No duplicated
content anywhere.

## 1. The shape of the system

```
archive/original-import/     the author's delivered files, byte-identical, never edited
        │  (one-way import, migrate.py)
        ▼
content/entries/NNN-slug.md  one file per wonder: YAML facts + Markdown narrative
content/parts.yaml           the sixteen parts: numeral, title, discipline, intro
content/front-matter/        preface, reading guide   (verbatim from the import)
content/back-matter/         epilogue                 (verbatim from the import)
book.yaml                    title, author, edition, trim, profiles, status ladder
research/references.bib      every citation key the catalogue resolves
        │
        ├─► catalogue/export/catalogue.json   derived, machine-readable
        │
        ▼  assemble()
build/machine/book.md        the single assembled manuscript
        │
        ├─ pandoc ──► DOCX   (native Word equations, real Word styles)
        ├─ pandoc ──► EPUB 3 (MathML, nav document, cover)
        ├─ pandoc ──► HTML 5 (MathML, site + searchable catalogue)
        ├─ pandoc ─► typst ─► PDF   (print, digital, PDF/A-2b)
        ├─ python ──► plain text    (portable notation, no engine required)
        └─ typst ───► posters, covers (A4/A3/A2/square, PDF/SVG/PNG)
```

Every arrow after `book.md` is one command in `tools/wonders/build.py`. There is
no second copy of any sentence, formula or metadata field anywhere in the tree.

## 2. Toolchain decision

The brief asked for an evaluation of Pandoc, LaTeX, Typst, Quarto, MathJax/KaTeX,
MathML and Python automation. The decision:

| Option | Verdict |
|:--|:--|
| **Pandoc** | **Chosen as the hub.** It is the only tool that reads one Markdown source and writes native OMML (Word), MathML (EPUB/HTML) and Typst in a single pass. It also owns the conversion of LaTeX mathematics into every one of those dialects. |
| **Typst** | **Chosen as the typesetter** for PDF and posters. A single 40 MB binary, no package database, no multi-gigabyte install, first-class mathematics, sub-second compiles on a 300-page book, and native PNG/SVG/PDF export for posters. |
| **LuaLaTeX** | Rejected. It offers the highest possible print control and PDF/X tooling, but costs a 1–5 GB TeX distribution, a fragile font/subset configuration, and minutes per build. For a book whose author works on Windows with a tight system drive, that is the wrong trade. The design does not depend on TeX: if a printer later demands PDF/X-1a, a LaTeX backend can be added beside the Typst one without touching content. |
| **Quarto** | Rejected. It is a superset of Pandoc aimed at notebooks and reports; its project model would add a layer between the author and the manuscript for no gain here. |
| **KaTeX / MathJax** | Rejected as the default for EPUB/HTML. Both require JavaScript; an e-reader or a browser with scripting off would lose the mathematics. **MathML** is emitted instead, with the LaTeX source embedded in `<annotation encoding="application/x-tex">`, so the page is accessible, script-free and still machine-readable. KaTeX remains available as an opt-in via Pandoc's `--katex` if a deployment prefers it. |
| **Python** | **Chosen as the conductor**: migration, catalogue, validation, assembly, posters, covers, and every shell invocation. |

Why Typst over LaTeX in one sentence: the whole build, from four files to eight
publication formats, runs in about two minutes on the author's machine, and the
page design lives in a 250-line file that can be restyled without reinstalling
anything.

## 3. Why one file per wonder

A single 125 KB manuscript file is pleasant to read and miserable to work on: two
editors conflict on every paragraph, an agent rewriting entry 200 reflows the
whole diff, and there is no natural place for structured metadata.

One file per wonder gives: a stable identity (`067-euler-identity.md`), a diff
that touches only the entry being edited, machine-readable front matter, and a
natural unit for an AI agent to review or rewrite. The cost is 256 files and the
need for an assembler — both paid once, in `assemble()`.

`build/machine/book.md` is regenerated on every build and is the only place a
single-file reading copy exists. It is never edited by hand.

## 4. The entry contract

Front matter holds facts; the body holds prose. The split matters: a poster, a
catalogue page or an EPUB metadata record needs the facts without parsing
sentences, and a reader needs the prose without YAML.

```yaml
id: '067'                       # permanent, 001-256, never reused
slug: euler-identity
title: Euler's identity
part: {numeral: V, slug: complex-numbers, title: Complex Numbers & Complex Analysis}
expression:
  kind: math                    # math | mixed | statement | absent
  latex: 'e^{i\pi}+1=0'         # canonical, typesettable
  source: 'e^{iπ}+1=0'          # verbatim from the import, never edited
  confidence: high              # high | medium | low | none
  notes: [...]                  # why the grade, what to check
symbols: [...]                  # symbol, meaning, status
connections: ['066', '068']     # ids; referential integrity enforced
sources: [euler1748, cotes1714] # keys that must exist in references.bib
status: editorial-review        # one rung on the ladder
accessibility: {spoken: ..., equations: [...], status: auto}
editorial: {imported: false, gaps: [...]}
```

`catalogue/schema/entry.schema.json` is the enforceable version of this contract,
and the validator applies it to all 256 entries.

**One fact, one home.** The formula is in `expression.latex` and nowhere else —
each renderer emits the display from there. The same is true of the title, the
part, the spoken description and the citation keys. The only deliberate
duplication is `expression.source`, which exists precisely to preserve the
author's original string beside the conversion.

## 5. Notation: classification before conversion

`tools/wonders/notation.py` converts ASCII/Unicode shorthand into LaTeX in a
single pass that also *decides what kind of thing it is looking at*:

| Kind | Meaning | Treatment |
|:--|:--|:--|
| `math` | a formula | display LaTeX |
| `mixed` | a formula with words in it | verbatim words wrapped in `\text{}` |
| `statement` | a verbal proposition using symbols | typeset as a pull-quote proposition, never as a fake equation |
| `absent` | no formula given | nothing displayed; recorded as an editorial gap |

Each conversion returns the original string, a confidence grade and the reasons
for it. `high` means every character was mapped by the symbol tables and no
prose was left in math mode. `medium` means something needs a human eye — most
often a capital sigma that might name a matrix rather than a sum. `low` would
block a release; after tuning there are none.

This is why 72 of the author's "formulas" are *not* typeset as equations: they
are sentences like "every planar map is 4-colourable". Rendering them as
mathematics would have been a fabrication dressed as fidelity.

## 6. Cross-format consistency

| Concern | Mechanism |
|:--|:--|
| Every format shows the same 256 entries | all writers consume `book.md` |
| Every link works in every format | explicit anchors `{#w067}` in the assembled Markdown, so PDF, EPUB, HTML and Word all get the same destination |
| Mathematics survives everywhere | LaTeX → OMML (Word) / MathML (EPUB, HTML) / Typst math (PDF) by one converter (texmath inside Pandoc) |
| Design changes do not touch prose | `design/theme.typ` (book), `design/poster.typ`, `design/cover.typ`, `templates/*.css` |
| Metadata changes once | `book.yaml` feeds the title page, PDF metadata, DOCX properties, EPUB package, HTML `<head>` and both covers |

## 7. Trade-offs accepted

1. **Word equations are native but not identical to the PDF.** Pandoc's OMML is
   editable and structurally correct; some fine spacing differs from Typst. This
   is reported, not hidden — see `03-publishing.md`.
2. **The print PDF is not PDF/X.** Typst writes PDF/A-2b on request but not
   PDF/X-1a or PDF/X-4; a printer that requires those needs the documented
   alternative (a LaTeX profile, or conversion via Ghostscript with a colour
   profile). No file here claims a standard it has not passed.
3. **PDF/UA is not achieved.** Typst refuses to tag the document because inline
   mathematics carries no alternative text, and inventing alt text for every
   *x* and *n* would be worse than admitting the gap. The HTML and EPUB editions
   are the accessible versions; see `03-publishing.md` §5.
4. **No automatic index.** An index needs human term selection; a generated one
   would be noise. The table of contents and the searchable catalogue do the work
   an index would do for a book of this shape.
5. **Posters are typographic, not pictorial.** No generative imagery: the design
   system's premise is that the formula is the artwork.

## 8. Failure behaviour

- Every build failure raises `BuildError` with the failing command and the tail
  of its stderr — a missing font, a bad label or an unbalanced brace names
  itself.
- `make validate` exits non-zero only on errors; warnings are decisions, notes
  are information.
- Nothing is written into `content/` by a build. The only writer of entries is
  the migration tool, and it refuses to overwrite a hand-authored entry
  (`editorial.imported: false`).
