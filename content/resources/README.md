# Resource records

One record per wonder, beside its entry. The entry holds what a reader reads;
the record holds what a product needs and the book does not print — when the
result appeared, who is named, what may be claimed about it, which facets it
belongs to, and (later) where a reader can go next.

```
content/entries/067-euler-identity.md      the prose and the printed facts
content/resources/067-euler-identity.yaml  the outward-facing record
```

## Rules

1. **Never repeat a field the entry owns.** `title`, `expression`, `symbols`,
   `connections`, `sources`, `discipline`, `status` and `part` belong to the
   entry. The schema rejects them here, because two homes for one fact is the
   failure this repository exists to avoid.
2. **Every fact carries a `basis`.** A key from `research/references.bib`, a
   stable identifier, or the literal string `unverified`. An unknown date is
   `status: unknown` — never a guess.
3. **`provenance` says who is answerable.** `extracted` is a machine draft and
   may not reach print. `authored` means the record has been read against its
   entry, field by field; it does **not** claim a source exists, which is why
   `basis` is recorded separately.
4. **The claim register is binding.** A page, card, quiz, audio script or lens
   may assert only a claim listed in `claims`, with its `kind` intact. A
   conjecture is never rendered as a theorem in any view.
5. **Status and basis are two axes.** `status` is the historical standing of the
   date (does a document attest it? is the attribution conventional, legendary,
   contested?). `basis` is whether *this repository* has recorded the source.
   A date can be attested and still have `basis: unverified`; `record-check`
   reports those as notes, and the bibliography programme closes them.
6. **Absent is valid.** `exits`, `plate`, `app`, `audio` and `quiz` are optional;
   a view must render correctly when they are missing.

## Checking

```bash
python wonders.py records                 # coverage by tier, provenance, era, part
python wonders.py record-check            # schema, provenance, traceability, sources
python wonders.py record-check --ids 067  # one wonder
python wonders.py record-draft 067        # print a starting skeleton
```

`record-check` is part of `make validate`. Errors block the build; warnings are
judgements, and the ones that matter are `chronology.traceable`,
`people.traceable` and `claims.traceable`, which catch a fact that came from the
author's memory rather than the entry.

## The date model

`first` and `last` are integers in astronomical numbering (1 BCE is 0, 2 BCE is
−1). `precision` is one of `year`, `decade`, `century`, `millennium`, `unknown`;
`display` is the exact string a page or appendix prints. `status` is one of
`attested`, `attributed`, `traditional`, `disputed`, `unknown`, and the printed
chronology abbreviates them A, C, T, D, U.

An independent second discovery goes in `also`, with its own who, basis and
status. Two entries that disagree about a date are a data problem, not a
formatting one.
