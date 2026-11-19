# 06 · Migration map

Where every delivered file went, and what changed on the way. Nothing was
deleted; `git mv` carried each file's history into `archive/`.

## 1. Files

| Delivered file | Now | Treatment |
|:--|:--|:--|
| `README.md` | `README.md` (front door), brief in `docs/brief.md` | The mission brief, preserved verbatim and moved off the front page. |
| `256_Mathematical_Wonders.md` | `archive/original-import/256_Mathematical_Wonders.md` | Moved, byte-identical. SHA-256 `93aa0745…b8eb7af6` |
| `256_Mathematical_Wonders.docx` | `archive/original-import/256_Mathematical_Wonders.docx` | Moved, byte-identical. SHA-256 `03b66fd8…9210370b66` |
| `20_beautiful_equations_and_hidden_connections.md` | `archive/original-import/20_beautiful_equations_and_hidden_connections.md` | Moved, byte-identical. SHA-256 `394ef67e…ed861560a5a` |

The DOCX was not used as a source: it is a Word export of the Markdown and
contains no material the Markdown lacks (verified: no embedded media, identical
text). It is kept as delivered.

## 2. Content

| Original location | New location | Rule |
|:--|:--|:--|
| `256_…md` § Preface | `content/front-matter/preface.md` | Verbatim |
| `256_…md` § How to read this book | `content/front-matter/how-to-read.md` | Verbatim |
| `256_…md` § I–XVI headings + intro paragraphs | `content/parts.yaml` | Numeral, title and intro verbatim; slug and discipline added |
| `256_…md` § 001–256 | `content/entries/NNN-slug.md` | One file per wonder |
| `256_…md` § Epilogue | `content/back-matter/epilogue.md` | Verbatim |

## 3. What happened to an individual entry

Old (one section of a 2,193-line file):

```markdown
## 067. Euler's identity

**The form**  
`e^{iπ}+1=0`

**What it says.** Setting x=π in Euler's formula collapses five fundamental
constants into one exact statement. …

**The hidden connection.** e, i, π, 1 and 0 ↔ one relation.

**Why it matters.** Its importance is not decorative beauty alone: …
```

New (`content/entries/067-euler-identity.md`, front matter abbreviated):

```markdown
---
id: '067'
slug: euler-identity
title: Euler's identity
part: {numeral: V, slug: complex-numbers, title: Complex Numbers & Complex Analysis}
expression:
  kind: math
  latex: 'e^{i\pi}+1=0'
  source: 'e^{iπ}+1=0'
  confidence: high
  notes: [verbatim conversion of the author's notation]
status: draft
---

**What it says.** Setting x=π in Euler's formula collapses five fundamental
constants into one exact statement. …

**The hidden connection.** e, i, π, 1 and 0 ↔ one relation.

**Why it matters.** Its importance is not decorative beauty alone: …
```

Three transformations, all reversible from the archive:

1. **The formula left the body** and became `expression.source` (verbatim) plus
   `expression.latex` (converted). A renderer emits the display from the front
   matter, so the formula exists once.
2. **Structural facts were added** — id, slug, part, discipline, themes, status,
   accessibility, gaps. None of these is a claim about mathematics or history;
   they are addresses and bookkeeping.
3. **Nothing else changed.** The three prose paragraphs are byte-identical apart
   from line endings. `check_preservation` in the validator re-reads the archive
   and fails the build if any paragraph stops matching.

## 4. Entry naming

`NNN-slug.md`, where `NNN` is the permanent identity and `slug` is a readable
transliteration of the title:

| Title | File |
|:--|:--|
| Viète's formulas | `018-viete-formulas.md` |
| Ceva's theorem | `043-cevas-theorem.md` |
| L'Hôpital's rule | `058-lhopital-rule.md` |
| Pólya enumeration theorem | `028-polya-enumeration-theorem.md` |
| Schrödinger equation | `227-schrodinger-equation.md` |
| AdS/CFT correspondence | `256-ads-cft-correspondence.md` |

Accents are transliterated, apostrophes dropped, and titles truncated at 52
characters. The `id` field, not the filename, is authoritative.

## 5. Reversibility

The import can be repeated at any time:

```bash
python wonders.py migrate --force
```

It rewrites entries whose front matter says `editorial.imported: true` and skips
every hand-authored entry (`editorial.imported: false`). The three exemplars are
protected by that flag, so a re-import can never overwrite authored work.
