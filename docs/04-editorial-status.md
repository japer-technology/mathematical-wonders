# 04 · Editorial status and gap register

> **Retired as the live register on 4 December 2026.** The figures below
> describe the catalogue as it stood on 29 October 2026, before the writing
> programme. Today's figures come from `make status` and
> `build/reports/validation.md`; the current backlog is recorded in
> `docs/05-progress.md`.

> **Snapshot, 29 October 2026.** These figures describe the catalogue before the
> writing programme: 253 summaries of about 48 words each. Every entry has since
> been written to the full ten-section standard (284,286 words, 1,117 recorded
> gaps). For today's figures run `make status` and `python wonders.py records`;
> for the current programme see `brainstorm/plan.md`.

Every deficiency is recorded here rather than quietly repaired. Numbers are
generated from the catalogue, not estimated.

## 1. Where the 256 wonders stand

| Status | Count | Meaning |
|:--|--:|:--|
| `draft` | 253 | Imported verbatim; no history, sources, symbols or worked example |
| `math-review` | 0 | — |
| `history-review` | 0 | — |
| `editorial-review` | 3 | 001, 067, 256: full ten-part treatment, sourced, symbols defined |
| `design-review` | 0 | — |
| `author-approved` | 0 | Reserved for the author |
| `publication-ready` | 0 | Reserved for the author |

Total: 15,499 words across 256 entries — an average of 61 words. The three
exemplars account for 3,280 of those words; the other 253 average 48 words each.

## 2. The gap register

1,529 gaps are recorded across the catalogue. They fall into six classes, plus seven notes specific to the three exemplars:

| Gap | Entries | What closing it requires |
|:--|--:|:--|
| Historical origin and attribution not researched | 253 | Read the primary sources; write *The discovery* |
| No citations or sources recorded | 253 | Populate `sources` against `references.bib` |
| Symbol table not authored | 253 | Define every symbol in `symbols` and in prose |
| Worked example or demonstration not authored | 253 | Add *The demonstration* |
| Connections to other entries not specified | 253 | Choose real connections; state them in `connections` |
| Derivation or proof not authored | 181 | Add a proof or a proof sketch, labelled as such |
| Verbal statement; confirm whether a canonical formula exists | 72 | Decide: proposition, or formula? |
| Review by the author not yet recorded | 4 | Three mathematical, one historical; the author reads the exemplars |
| Entry-specific review notes in the exemplars | 7 | Peirce attribution, Peano's axiom numbering, parameter conventions, a missing figure |

The first five are the same deficiency seen five ways: **the entries are
summaries, not chapters.** Closing them is a writing programme of roughly
280,000 words at the exemplar's length (about 1,100 words × 253), not an engineering
task.

## 3. Per-part state

| Part | Title | Entries | Words | Notes |
|:--|:--|--:|--:|:--|
| I | Numbers & Foundations | 16 | 1,853 | contains exemplar 001 |
| II | Algebra, Combinatorics & Discrete Structure | 16 | 858 | |
| III | Geometry & Trigonometry | 16 | 809 | |
| IV | Calculus & Real Analysis | 16 | 795 | |
| V | Complex Numbers & Complex Analysis | 16 | 1,842 | contains exemplar 067 |
| VI | Number Theory | 16 | 772 | |
| VII | Linear Algebra | 16 | 713 | |
| VIII | Algebra, Symmetry & Structure | 16 | 757 | |
| IX | Topology & Deep Geometry | 16 | 760 | |
| X | Probability & Statistics | 16 | 735 | |
| XI | Information & Computation | 16 | 766 | |
| XII | Differential Equations, Nonlinearity & Chaos | 16 | 750 | |
| XIII | Mechanics, Fields & Classical Physics | 16 | 746 | |
| XIV | Relativity, Gravity & Cosmology | 16 | 704 | |
| XV | Quantum Mechanics & Particle Physics | 16 | 772 | |
| XVI | Entropy, Emergence, Life & Frontiers | 16 | 1,867 | contains exemplar 256 |

Eleven parts average under 50 words per wonder. Part XIV is the thinnest at 44
words per entry; the two exemplar parts show what the target looks like.

## 4. Notation reviews outstanding

62 conversions are graded `medium` and carry a note. None is wrong in a way that
breaks typesetting — all compile and render — but each deserves a glance:

**Capital sigma read as a sum (22 entries).** The converter assumes `Σ` means
`\sum`. In `A=UΣV*` (108) it names a matrix of singular values. Check: 003, 012,
020, 022, 025, 026, 027, 028, 036, 043, 051, 052, 054, and the rest listed in
`build/reports/validation.json`.

**Letter runs left as variables (40 entries).** Products such as `dt`, `dx`,
`GM`, `nRT`, `rSV` are correctly left as mathematics, but a human should confirm
none of them is prose. Examples: 051, 052, 059, 062, 073, 131, 178, 188, 200,
204, 209, 217, 224, 241, 254.

**One entry with no formula.** 001 originally had none; the exemplar supplies the
induction schema in `expression.latex` and keeps the author's words in
`expression.source`.

## 5. Priorities, in order

**P0 — before anyone outside the author reads it**

1. Proof the print PDF on paper. Running heads, folios, and the widow/orphan
   behaviour around equations are the things screenshots hide.
2. Decide the status of the 72 verbal statements: proposition, or formula? Half a
   day of judgement, and it fixes what 28% of the book looks like.

**P1 — the writing programme**

3. Bring ten entries to exemplar depth, one per part, chosen for spread rather
   than fame. That establishes whether the ten-part structure survives contact
   with a crystallography entry as well as it does with Euler.
4. Then batches of eight, reviewed in the loop described in `AGENTS.md` §8. At
   the exemplar's length the whole book is about 280,000 words.

**P2 — notation and history hygiene**

5. Clear the 22 sigma entries by hand. This is 20 minutes and removes the only
   class of conversion that can be substantively wrong.
6. Replace mechanical `spoken` descriptions with authored ones for the entries
   as they reach `editorial-review`; `accessibility.status: auto` is a debt.

**P3 — design and production**

7. Commission or draw the diagrams the exemplars want (256 asks for a
   boundary/bulk figure; the demonstration in 001 wants a number-line diagram).
8. Add an index if the book is to be sold as a reference work; it needs human
   term selection.
9. Fill ISBN, publisher and licence in `book.yaml` when those decisions are made.

## 6. Decisions only the author can make

| Decision | Why it cannot be automated |
|:--|:--|
| Voice and depth of the rewritten entries | The book is primarily for its author; the exemplars are a proposal, not a standard |
| Whether the 72 verbal statements get formulae | A matter of what the book is: a catalogue of expressions, or of results |
| Selection and ordering | Not one entry was added, removed or reordered; any change should be argued |
| Whether the 20-equation sampler is superseded or mined | It overlaps 20 entries and contains phrasing the main manuscript later replaced |
| ISBN, imprint, licence, price | Commercial facts that do not exist yet |
| Which witness quotations are reliable enough to keep | The Peirce remark is reported, not documented |

## 7. The recommended next move

Write entry 002 (*Mathematical induction*) to exemplar depth. It sits beside 001,
it is short, and its history is unusually well documented — so it tests the
system on a case where the answer is known, before the writing programme commits
to an approach across 253 entries.
