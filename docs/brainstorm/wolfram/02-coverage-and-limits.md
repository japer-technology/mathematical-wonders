# Coverage: where Wolfram|Alpha fits, and where it does not

**Status:** measured structure, estimated fit, audit proposed  
**Prepared:** 11 November 2026  
**Source of counts:** `catalogue/export/catalogue.json`, generated from
`content/entries/`

## 1. What the corpus actually contains

| Measure | Count | How measured |
|:--|--:|:--|
| Entries | 256 | `catalogue.json` |
| Expressions of kind `math` | 166 | `expression.kind` |
| Expressions of kind `statement` | 72 | As above; these carry no LaTeX at all |
| Expressions of kind `mixed` | 18 | As above; these contain prose inside the formula |
| Parts | 16 | `book.yaml` / catalogue |
| Titles containing "theorem" | 62 | Title scan |
| Titles containing "equation" | 24 | Title scan |
| Titles containing "law" | 14 | Title scan |
| Titles containing "principle" | 10 | Title scan |
| Titles containing "formula" | 6 | Title scan |
| Titles containing "identity" | 3 | Title scan |

The important number is 72. Nearly a third of the book states a result and then
explains it, with no canonical formula to compute. Those entries can still have a
Wolfram Alpha link — `Riemann hypothesis` returns a reference page — but they will
never have a query that computes something the entry does not already say.

The 18 `mixed` entries are worse than they look: their LaTeX contains English
inside `\text{...}` (`\text{for every} S`, `\text{under suitable conditions}`).
They are statements wearing a formula’s clothes, and no mechanical translation
will produce a working query from them.

So the ceiling is 184 entries with a formula, of which many are statements of
named results. Anything above that ceiling is not a query problem; it is a
different destination.

## 2. Four tiers of fit

| Tier | What the reader would get | How to recognise the entry | Count |
|:--|:--|:--|--:|
| A. Computes directly | A number, a plot, a sequence | A constant, a specific evaluation, an integer sequence | Not yet counted |
| B. Computes once values are supplied | The formula tried on a case | A geometric formula, a physical law, a system | Not yet counted |
| C. Reference only | A definition, a history, a statement | A named theorem or conjecture | Not yet counted |
| D. Nothing useful | Nothing a computation would add | Proofs, methods, formalism such as AdS/CFT | Not yet counted |

The A–D counts are deliberately blank. A full audit is needed, and the rubric is
in §6. Estimating them from the titles would be guessing with a table around it,
which is the failure this repository was built to avoid.

## 3. Part by part

Judgement, not measurement. The structural counts are real; the fit column is an
editorial reading of the titles and expressions in each part.

| Part | Title | math | mixed | statement | Wolfram fit | Example entry |
|:--|:--|--:|--:|--:|:--|:--|
| I | Numbers & Foundations | 14 | 1 | 1 | Good: series, sequences, induction as a pattern | 010 Infinite geometric series |
| II | Algebra, Combinatorics & Discrete Structure | 9 | 2 | 5 | Good: roots, coefficients, generating functions | 017 Quadratic formula |
| III | Geometry & Trigonometry | 12 | 0 | 4 | Strong: the engine draws the figure | 037 Heron’s formula |
| IV | Calculus & Real Analysis | 12 | 3 | 1 | Strong: limits, derivatives, series | 050 The derivative |
| V | Complex Numbers & Complex Analysis | 12 | 0 | 4 | Strong for values; partial for contours | 067 Euler’s identity |
| VI | Number Theory | 8 | 2 | 6 | Good: modular arithmetic, primality, Diophantine cases | 082 Fermat’s little theorem |
| VII | Linear Algebra | 10 | 1 | 5 | Good: determinants, systems, eigenvalues | 101 Cramer’s rule |
| VIII | Algebra, Symmetry & Structure | 6 | 1 | 9 | Weak: groups and actions do not compute usefully | 114 Lagrange’s theorem |
| IX | Topology & Deep Geometry | 6 | 2 | 8 | Mixed: characteristic works; curvature does not | 129 Euler characteristic |
| X | Probability & Statistics | 10 | 2 | 4 | Strong: named distributions are first-class | 146 Bayes’ theorem |
| XI | Information & Computation | 8 | 0 | 8 | Mixed: entropy is ambiguous as a query | 161 Shannon entropy |
| XII | Differential Equations, Nonlinearity & Chaos | 14 | 0 | 2 | Good: transforms and closed-form solutions | 178 Laplace transform |
| XIII | Mechanics, Fields & Classical Physics | 11 | 2 | 3 | Good with units supplied | 193 Newton’s second law |
| XIV | Relativity, Gravity & Cosmology | 13 | 0 | 3 | Mixed: numeric cases yes; tensors no | 210 Spacetime interval |
| XV | Quantum Mechanics & Particle Physics | 10 | 1 | 5 | Mixed: relations compute; formalism does not | 225 Planck relation |
| XVI | Entropy, Emergence, Life & Frontiers | 11 | 1 | 4 | Mixed: laws with units yes; frontiers no | 241 Ideal gas law |

The pattern: the further the part moves from quantities a person can name, the
less there is to compute. That is not a defect in the book. It is a limit of the
instrument, and the companion site exists partly to cover it.

## 4. What Wolfram|Alpha cannot do

| Cannot | Consequence for the book |
|:--|:--|
| Prove anything | It computes instances. A theorem needs the entry’s argument |
| Cite a source | No history, no attribution, no page numbers |
| Record doubt | It reports "current evidence" on a conjecture, never its status as unproved |
| Reproduce our notation | Its input and output use its own conventions |
| Work offline | A library copy with no phone has nothing |
| Guarantee stability | Queries, URLs and pods can change without notice |
| Handle formal or structural mathematics | Homotopy, categories, AdS/CFT have no useful input |
| Show its work without Pro | Steps are a paid feature; the main result is free |

The third row is the one to watch. A reader who scans a code beside a conjecture
and sees a confident-looking page may conclude that the conjecture is settled.
If the corpus carries codes for entries like 093, the prose and the page must say
plainly what kind of claim is being computed.

## 5. Better destinations for the tail

Some entries need an exploration route that is not a computation. Every one of
these must have its terms checked before it is printed; none is assumed here.

| Reader’s need | Destination | Note |
|:--|:--|:--|
| A sequence’s terms and properties | OEIS | Sequences are indexed and citable; check reuse terms |
| A definition, carefully stated | MathWorld | Wolfram-owned; check permission before quoting |
| A special function’s exact behaviour | DLMF | Free, authoritative, citable |
| The original paper | arXiv, journal DOI | Prefer the DOI; it is the permanent identifier |
| A curve to drag | Desmos, GeoGebra | Embedding terms differ; both need a key or a licence check |
| Motion | A Manim clip rendered at build time | No runtime dependency; works in EPUB video and on the page |
| A historical source | Internet Archive, Wikisource | Check the edition and the scan’s provenance |
| A proof assistant’s version | Lean, Isabelle | Only for entries where formalisation is the point |

The companion site can hold several of these per entry. Wolfram Alpha is one row
in that table, not the whole answer.

## 6. The audit that replaces guesswork

A rubric, one entry at a time, ten minutes each. It produces the A–D tier and the
query, or records that there is none.

1. Does the entry have a formula at all? (If `statement`, stop; tier D or C.)
2. Is the formula a value, an equation, or a definition?
3. If values were supplied, would a computation show something the entry’s
   demonstration does not?
4. Does the engine already have a page for the named result? (Tier C.)
5. Would the first pod be a picture, a number, or a restatement?
6. Write the query. Does it parse? Does the interpretation match?
7. Record: tier, query, `checked`, and one sentence on what the reader sees.

Output: `build/reports/wolfram-coverage.json`, plus a table in this folder once
the audit exists. Time: 256 × 10 minutes is about 43 hours, which is why it
belongs inside the writing programme rather than before it. An entry being
rewritten to the exemplar standard is the natural moment to decide its tier.

## 7. What to expect

A reasonable outcome, stated in advance so the result can be judged against it:

- **30–50 entries** with a query that genuinely computes something new.
- **80–120 entries** with a reference link that is honest but thin.
- **The rest** better served by a picture, a source, or nothing.

If the audit returns fewer than thirty tier-A/B entries, the printed code becomes
hard to justify as a per-entry feature. It may still be worth one code at the
front of the book, pointing at the companion site, with the site carrying the
exploration for whoever wants it. That is the fallback, and it is not a failure.

## 8. Open questions

1. Is tier C worth printing? A link to a definition the entry already gives may
   add nothing but furniture.
2. Should the audit run before the writing programme or alongside it? Alongside
   is cheaper; before is more honest about the scale.
3. Do we want one destination per entry or several? Several is better for the
   reader and worse for the page’s visual calm.
4. Who owns the judgement in tier B — the writer, the mathematician, or the
   author? It is the same judgement as "does the demonstration demonstrate".
