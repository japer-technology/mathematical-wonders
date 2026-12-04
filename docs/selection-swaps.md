# Selection swaps: candidates for author decision

Status: **proposal, not instruction.** This document follows the recommendation
in [`docs/critique-openai-6.1-sol.md`](critique-openai-6.1-sol.md) §4 and §9:
any change to the selection goes to the author as a small, explicit set, with
the benefit and loss of each choice explained. Nothing here changes an entry.
No ID is renumbered, reused or silently reassigned without the author's
explicit, per-swap approval.

## The constraint the swaps operate under

The book is fixed at 256 entries in sixteen parts of sixteen, and the
catalogue schema states that IDs are permanent and never reused. A new wonder
therefore cannot simply be inserted; it displaces one. Three mechanics are
available, and the author must choose one before any swap is executed:

1. **Retire-and-add with new IDs.** The displaced entry is removed from the
   collection; the new wonder receives a new ID inside the same part. Parts
   become uneven (one holds fifteen, its neighbour holds sixteen) unless the
   author rebalances the grid, which touches many parts at once.
2. **Replacement in place.** The new wonder takes the displaced entry's slot
   and ID. This is the cleanest editorial outcome, but it is the one the
   schema and AGENTS.md warn against, so it requires the author's explicit
   instruction per swap.
3. **Growth.** Expand past 256. This abandons the 16×16 design and the
   book's subtitle promise; not recommended.

The author's call here matters more than any individual candidate below.

## Candidate 1 — Linear programming and duality

**What it adds:** a new relationship between a proposed solution and a bound
that *certifies* its optimality. Connects algorithms, geometry, economics and
proof; gives the programmer-reader the distinction between finding a good
answer and knowing no better answer exists. Jensen (156) and variational
mechanics do not cover it.

**Home:** Part VII (Linear Algebra), where the geometry of linear constraints
already lives.

**Removal nomination (primary):** 101 Cramer's rule. The critique names it as
the entry most exposed to the opportunity-cost test; its conceptual link to
determinants is the only thing it has that 100 (Determinant) and 097
(Elimination) do not.

**Alternative removal:** 107 Cholesky decomposition — useful, but its job
(economical factorisation of symmetric positive-definite matrices) is the
most special-purpose of the decomposition cluster.

**Benefit:** one new *kind of thinking* (certificates of optimality) against
one closely related matrix procedure.
**Loss:** Cramer's rule has historical resonance and a genuine conceptual
pivot (determinants as explicit formulas); Cholesky is a working tool for
practitioners.

## Candidate 2 — Max-flow/min-cut (networks)

**What it adds:** a dedicated centre for paths, capacities, connectivity and
trees; a constructive flow paired with an obstruction that proves no larger
flow exists. The critique's preferred choice for the network slot (the
matrix-tree theorem is the alternative candidate and is not proposed as a
second swap — one network entry, not two).

**Home:** Part II (Algebra, Combinatorics & Discrete Structure).

**Removal nomination (primary):** 025 Vandermonde's identity. A single
convolution identity; its content is already exercised inside 012 (Binomial
theorem) and 013 (Pascal's triangle), and its payoff is the weakest of the
part.

**Alternative removal:** 024 Catalan numbers — elegant, but its recurrence
overlaps 013 and its applications (bracketings, trees) are the very material
a networks entry would treat properly.

**Benefit:** a whole missing kind of discrete structure enters the book.
**Loss:** Vandermonde is a clean one-sitting proof; its loss is small but real.

## Candidate 3 — Least squares (projection and inference)

**What it adds:** the question of fitting an imperfect model to noisy
observations — projection, orthogonality, estimation and numerics in one
entry. Gives QR (106) and SVD (108) a shared task on which their different
strengths can be shown, and gives Part X a real statistical-estimation
moment.

**Home:** Part X (Probability & Statistics), which the critique finds
"stronger as a probability selection than as a statistics selection".

**Removal nomination (primary):** 148 Tower property of expectation. A
bookkeeping identity whose content sits inside 147 (Law of total
probability); its separate place is hard to defend against a fitting entry.

**Alternative removal:** 157 Markov's inequality — the weakest of the three
concentration inequalities (158 and 159 supersede it in reach).

**Benefit:** projection and estimation gain the dedicated centre the critique
calls the book's most consequential missing bridge.
**Loss:** the tower property is a one-line device used throughout 152–154;
moving it into 147's body is the obvious compensation.

## Candidate 4 — Error-correcting codes

**What it adds:** a constructive counterpart to the capacity theorem (165):
the reader can encode a short message, damage it, and recover it. Connects
finite fields (122), linear algebra, distance and information theory — the
one entry in the collection the reader can *perform* at a desk.

**Home:** Part XI (Information & Computation).

**Removal nomination (primary):** 163 Kullback–Leibler divergence. Its
content is a rate function for 164 (Source coding); as a standalone wonder
it is the part's most specialised quantity.

**Alternative removal:** 168 Convolution theorem — a working theorem for 167
and 169 that could be absorbed into the Fourier entry.

**Benefit:** coding against errors enters the book; 165 gains its
constructive complement.
**Loss:** KL divergence is a genuinely distinct concept (asymmetric
distance); absorbing it into 164 is feasible but costs it its name.

## Candidate 5 — Cantor's diagonal argument

**What it adds:** the dedicated encounter with different sizes of infinity —
a short argument proving that a proposed enumeration cannot contain
everything it claims to. Prepares 171–176 without identifying those
different theorems with one another.

**Home:** Part I (Numbers & Foundations), where infinity first appears.

**Removal nomination (primary):** 013 Pascal's triangle. Its identities are
derived from 012's binomial theorem; the critique's test ("this entry earns
a separate place because…") is hardest to pass here.

**Alternative removal:** 015 Golden ratio — a fine subject, but its
mathematics is one quadratic equation; the payoff field already records that
the entry must separate mathematics from cultural claims.

**Benefit:** the most famous missing surprise of elementary mathematics
enters the book.
**Loss:** Pascal's triangle is visual and beloved; its loss is mostly
cosmetic since every identity survives inside 012.

## Decision table

| Candidate | Enters part | Displaces (primary / alternative) |
|:--|:--|:--|
| 1 LP duality | VII | 101 Cramer / 107 Cholesky |
| 2 Max-flow/min-cut | II | 025 Vandermonde / 024 Catalan |
| 3 Least squares | X | 148 Tower / 157 Markov |
| 4 Error-correcting codes | XI | 163 KL / 168 Convolution |
| 5 Cantor diagonal | I | 013 Pascal / 015 Golden ratio |

None of these five candidates duplicates another's demonstration; the
critique's caution that max-flow and duality must not be given the same
proof is respected (max-flow is constructive-against-obstruction; LP duality
is certificate-against-value).

## Decision (recorded 2026-12-02, author-approved)

All five swaps were accepted with the editor's recommended removals and the
replace-in-place mechanics: the new wonder takes the displaced entry's slot
and ID, on the author's explicit instruction, because the book is unpublished
and no external references exist to break. AGENTS.md records this as the one
authorised exception to ID permanence.

| New wonder | ID | Replaces | Part |
|:--|:--|:--|:--|
| Linear programming duality | 101 | Cramer's rule | VII |
| Max-flow/min-cut theorem | 025 | Vandermonde's identity | II |
| Least squares | 157 | Markov's inequality | X |
| Error-correcting codes | 168 | Convolution theorem | XI |
| Cantor's diagonal argument | 013 | Pascal's triangle | I |

Content absorbed before removal: Pascal's triangle and Vandermonde's identity
now live in 012 (with the hypergeometric normalisation pointed at 149);
Markov's inequality remains as the derivation inside 158 and by name in 031
and 159; the convolution theorem now lives in 167 and is cited from 166, 169
and 178; Cramer's rule is named and stated, with its 1750 attribution and a
bibliography record (cramer1750), in the connections section of 100. The displaced entries remain in
`archive/original-import/256_Mathematical_Wonders.md` and in git history.

Status: implemented and validated. Remaining review debt (recorded in each
new entry's `editorial.gaps`): mathematical and historical review by the
author. The bibliography records for the new entries' historical claims were
added and their details checked against published records on 2026-12-04
(cantor1874, cantor1891, ford1956, menger1927, elias1956, legendre1805,
gauss1809, hamming1950, kantorovich1939, gale1951); the Dantzig 1947, von
Neumann and Golay 1949 attributions still need keys.
