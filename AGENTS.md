# AGENTS.md — operating instructions for AI assistants

This repository is a book and the workshop that produces it. Read this file
before changing anything. It is written for any LLM coding or writing harness;
nothing here depends on a particular provider or tool.

## 1. What this repository is

`content/entries/*.md` holds 256 wonders. Each file is one intellectual object:
structured facts in YAML front matter, narrative in the Markdown body. Every
published format — print PDF, digital PDF, archival PDF/A, Word, EPUB, HTML,
plain text, posters, cover — is generated from those files plus `book.yaml`.

The pipeline is: entries → `build/machine/book.md` → format writers.
Nothing else is a source of truth.

## 2. Sources of truth

| Fact | Where it lives | Never |
|:--|:--|:--|
| Title, author, edition, ISBN | `book.yaml` | duplicate in an entry |
| A wonder's title, number, part | its entry front matter | renumber by hand |
| Its formula | `expression.latex` | paste a second copy into the body |
| History, meaning, significance | its entry body | copy between entries |
| Bibliography | `research/references.bib` | invent a reference |
| Design (type, colour, spacing) | `design/` and `templates/` | hard-code styling in content |
| What was originally delivered | `archive/original-import/` | edit it, ever |

`archive/original-import/` is the immutable record of the author's manuscript.
`catalogue/export/catalogue.json` and `build/` are derived: edit the source, not
the artefact.

## 3. Voice

Write for an intelligent reader who is not a specialist: concrete, unhurried,
allergic to hype. Short declarative sentences carry the argument; longer ones
carry the qualifications. British spelling (`colour`, `centre`, `organise`).

Do not use: "delve", "tapestry", "testament to", "it is important to note",
"navigate the complexities", "ever-evolving", "game-changer", "seamlessly",
"leverage", "utilize", "in today's world", empty superlatives. The validator
flags these.

Do not open with a definition. Open with the thing that makes the result worth
looking at, then earn the definition.

## 4. Accuracy rules

1. **Never invent history, attribution, dates, page numbers or quotations.** If a
   source is not in `research/references.bib` with details you can defend, write
   the claim as unverified and add a gap.
2. **Label the epistemic status of every claim.** A proof is a proof; an analogy
   is an analogy; a conjecture is not a theorem. Say which one you are giving.
3. **Do not present a conjecture as established.** AdS/CFT is the standing
   example: the entry must not read as if the duality were proved.
4. **Flag second-hand quotations** and cite where you found them.
5. **When notation is uncertain, keep the author's original string** in
   `expression.source` and record the doubt in `expression.notes`.
6. **Automated checks cannot certify mathematics.** Passing `make validate`
   means the structure is sound, not that a theorem is true.

## 5. Editing one wonder

1. Open `content/entries/NNN-slug.md`.
2. Change the front matter for facts, the body for prose.
3. Keep `expression.source` exactly as imported; put new notation in
   `expression.latex`.
4. If you cannot keep the source string, you are not editing — you are
   rewriting, and that needs the author's agreement.
5. Add or update `symbols` for any new symbol, with `status: unverified` unless
   you have checked it.
6. Record what is still missing in `editorial.gaps`.
7. Run `make proof ID=NNN` while you write — and `make watch ID=NNN` to have it
   rebuild on every save — then `make validate` and fix every error before you
   finish.

## 6. Status transitions

`draft → math-review → history-review → editorial-review → design-review →
author-approved → publication-ready`

- An agent may move an entry **up to `editorial-review`** and no further.
- **Never set `author-approved` or `publication-ready`.** Those are the author's
  decisions; the validator rejects them without symbols, sources and a reviewed
  accessibility description.
- Move a status only when the work that status names has actually been done, and
  say in `editorial.gaps` what remains.

## 7. Adding a diagram

1. Put the source under `design/figures/` (SVG or a Typst file), never inline
   binary art in an entry.
2. Reference it from the body with alt text:
   `![Alt text describing the figure](../design/figures/name.svg)`.
3. Alt text states what the figure shows, not that it is a figure.
4. Run `make validate`: broken references and missing alt text are errors.

## 8. Reviewing a wonder

Work through this list and record the outcome in the front matter:

- Does the displayed formula match the prose that explains it?
- Is every symbol defined, including ones a reader would think obvious?
- Is each historical claim attributable to something in `references.bib`?
- Is any claim stated more strongly than its evidence?
- Does the demonstration actually demonstrate, or does it restate?
- Do the connections point at real entries, and are they stated in
  `connections` as well as in prose?
- Does the entry avoid repeating another entry's paragraph?

## 9. Regenerating the outputs

```bash
make validate      # structural and artefact checks
make proof ID=067  # one wonder, in the real page design (seconds)
make all           # every format
make book          # PDFs and cover
make web           # site + catalogue page
make posters ID=067
```

Never hand-edit files under `build/` or `catalogue/export/`. If an output is
wrong, the input is wrong.

**No folder may hold more than 1,000 entries.** GitHub will not render a
directory listing past that limit, and a release zip unpacks into the same
shape. Anything that multiplies by wonder — sizes, formats, editions — goes
into subfolders by file type: posters live at `build/posters/<fmt>/<size>/`,
one file per wonder per folder. `make validate` fails if any folder in the
repository or its generated tree crosses the limit, so split the output rather
than letting it accumulate.

## 10. Non-negotiable safety

- Do not delete, rename or rewrite `archive/original-import/`.
- Do not run destructive git operations (`reset --hard`, `checkout --`,
  force-push) on the author's work.
- Do not renumber entries. IDs are permanent and external references use them.
  Sole recorded exception: on 2026-12-02 the author approved five
  replace-in-place selection swaps (docs/selection-swaps.md) that reassigned
  IDs 013, 025, 101, 157 and 168 to new wonders. No further reassignments
  unless the author approves them explicitly and they are recorded there.
- Do not bulk-rewrite prose across entries without the author's explicit
  instruction; propose the change instead.
- If a task would change more than a handful of entries, write the proposal in
  `docs/` first, then act on approval.
