# A critique of the build, post-swap (4 December 2026)

The build under review is the state of the repository at commit `ea795cc1`,
the third and final commit of the 2–3 December programme: the implementation
of the earlier critique's recommendations, the five author-approved selection
swaps, the rebuilt plate system, and the completed poster matrix.

The strongest thing that can be said about this build is that it verifies.
Every check the project can run mechanically passes, and every arithmetic
claim in the five new entries that I could check by hand is correct. The
weakest thing that can be said is that the build's own record — the documents
that say what was done, the commit messages that say who did it, and the
addresses baked into the artefacts — is the least reliable layer. The
mathematics is better than the paperwork around it.

My judgement: the build should stand as the working state of the book, but
three corrections to the record should be made before the next work package
starts, and one decision about the baked web address must precede any release
of anything public.

## Scope and standard

This critique examines: the five swapped entries and the four entries said to
have absorbed displaced content; the claims made in `docs/selection-swaps.md`
and in the commit messages of `44e0989e`, `d0ae3db2` and `ea795cc1`; the poster
matrix and plate system; the search index and web catalogue; the citation
export; and the editorial status documents. It is a critique of the build and
its record, not a line-by-line mathematical audit of 256 entries.

The following were verified by execution during this review, not assumed:
`make validate` (1,293 checks, 0 errors, 0 warnings, 651 notes); `make test`
(116 tests, all pass, 81.7 s); `make status` (256 wonders, 286,347 words, 993
recorded gaps, all 256 at `editorial-review`); a clean-tree rebuild of the EPUB
and Word outputs (see finding M2); DNS and HTTP probing of the baked web
address (finding H1); and hand-checking of every worked example in the five
new entries, including the parity arithmetic of the Hamming demonstration and
the orthogonality check in the least-squares demonstration.

Nothing is changed by this document. Where a correction to a record is
recommended, it is proposed for author decision, exactly as the swap
procedure required.

## 1. What the build gets right

### The five demonstrations are correct

Each of the five new entries contains a worked example that carries the
entry's claim. All five were checked independently:

- **013, Cantor's diagonal argument.** The 1874/1891 attribution split is
  right (the nested-intervals argument of 1874, the diagonal argument of
  1891), and the treatment of the double-expansion ambiguity is the correct
  one: choosing digits from {1, 8} rather than the raw decimal alphabet is
  precisely what keeps the disagreement genuine. The worked diagonal
  (3, 0, 2, 1 → 0.1118…) is consistent with the stated rule.
- **025, max-flow/min-cut.** The five-unit flow is feasible (all five edges
  run at or below capacity; conservation holds at every junction), and the
  cut S = {s} of capacity 5 is genuinely saturated by it. The
  construction-meets-obstruction reading is the theorem, not a metaphor for
  it. The attribution layer (Ford–Fulkerson 1956, the Elias–Feinstein–Shannon
  paper of the same year, Menger 1927) is accurate, and all of it is honestly
  marked details-unchecked.
- **101, linear programming duality.** The vertex enumeration of the worked
  quadrilateral is correct, the dual candidate y = (1, 1) is feasible and
  values at 9, and the weak-duality chain is the right two-step argument. The
  entry correctly keeps strong duality as the theorem and weak duality as the
  one-line fact.
- **157, least squares.** The fitted line (β₀ = 5/6, β₁ = 3/2) is correct, the
  residuals (1/6, −1/3, 1/6) are right, and the two orthogonality checks are
  exactly the normal equations evaluated on the example. The 1801 Gauss claim
  is explicitly labelled unverified, which is the correct epistemic posture.
- **168, error-correcting codes.** The entire encode–damage–recover sequence
  was recomputed: parity bits (0, 1, 0), codeword 0110011, one-bit damage in
  position 6, syndrome 110 = 6, recovery of 1011. Every step is right, and
  the demonstration is genuinely performable at a desk, which is what the
  entry promises.

### The payoffs are differentiated

All 256 entries carry a `payoff` sentence, and no two sentences in the
collection are identical. This is the mechanical face of the earlier
critique's "this entry earns a separate place because…" test, and it passes
at the level of the sentence. The two entries most at risk of collapsing into
one another — 025 and 101, both construction-meets-certificate results — do
hold apart: one is a network obstruction, the other a price vector. The
distinction is visible in the demonstrations, not merely asserted in the
front matter.

### The epistemic record is honest where it is weakest

The hedges demanded of the frontier entries exist: 223 opens with "as far as
classical general relativity", 255 says plainly "It is a conjecture, not a
theorem" in both its opening and its payoff, and 256 carries eight uses of
conjectural language. The preface now states the physics-heavy emphasis and
the corresponding omissions as a declared choice. The new bibliography keys
are marked details-unchecked, and the five new entries record in
`editorial.gaps` that mathematical and historical review by the author has
not yet happened. None of this is cosmetic; it is the book's accuracy rules
being followed at the points where they are most likely to be broken.

### The displaced content mostly found real homes

Pascal's triangle and Vandermonde's identity live in 012, with the
hypergeometric pointer to 149 intact; Markov's inequality survives as the
derivation inside 158 and by name in 031; the convolution theorem sits in 167
and is cited from 166, 169 and 178. The displaced files themselves were
deleted rather than left to rot, `archive/original-import/` is untouched, and
the search index and sitemap carry no residue of the removed titles. One of
the five absorptions did not happen; that is finding H2.

### The pipeline holds

The poster matrix is complete and correctly capped: PDF and SVG each across
six sizes (A2, A3, A4, square, t-shirt, t-shirt-white) at 256 files, PNG
across three, plus 256 data records and 256 light plates — 16 folders of 256,
no folder above the repository's cap. The nine display repairs identified in
the earlier critique are real: 061 now states the full theorem with its
hypotheses, 217 now displays the metric rather than a radius, 240 now
displays a schematic Lagrangian rather than a bare symbol. The format outputs
were rebuilt after the swaps and contain the new titles.

## 2. Findings, in order of consequence

### H1 — Every externally facing artefact points at a domain that does not exist

`book.yaml` sets the base address to `japer.tools`. The sitemap, the QR-code
generator (`tools/wonders/qr.py`), and all 256 records in the citation export
(`build/citations/wonders.bib`, e.g. `https://japer.tools/wonders/013-cantor-diagonal-argument/`)
inherit it. A probe of that host during this review returned DNS failure
(curl exit 6, "Could not resolve host").

The domain may be intended but unregistered, or registered but not yet in
DNS. Either way, the state of the tree is that every QR code, every exported
citation, and the sitemap point at nothing. This does not block printing the
book; it blocks everything the book points outward at. The decision is the
author's: register and point `japer.tools`, or change `book.yaml` to an
existing estate domain and regenerate the web, QR and citation outputs.

### H2 — The Cramer's rule absorption recorded in the swap log never happened

`docs/selection-swaps.md` states that "Cramer's determinantal formula is
described without a dedicated entry inside 100." `100-determinant.md`
contains no mention of Cramer at all — verified by search across the whole
file, including the discovery section on eliminating unknowns, which is the
natural home for it. The displaced content now exists only in
`archive/original-import/` and git history. The commit message for `44e0989e`
is accurate on this point (it lists only four absorption destinations), so
the commit and the record document disagree with each other, and the record
is the one that is wrong.

Two repairs are possible and it is the author's choice which: a short
paragraph in 100 stating the determinantal formula for the solution of a
linear system (it belongs there conceptually), or an amendment to
`selection-swaps.md` recording that the formula was dropped deliberately. A
third state — the record promising something that does not exist — should not
survive the next work package.

### H3 — The status register is dead and still pointed at

`docs/04-editorial-status.md` describes 253 entries at draft with 15,499
words, as of 29 October. The tree holds 256 entries at `editorial-review`
with 286,347 words. The document's own banner flags it as a pre-writing
snapshot, and `docs/README.md` correctly labels it historical — but
`docs/05-progress.md` still directs the writing backlog to it as if it were
the living register, so the two documents point in different directions at
the same file. Meanwhile no document at all records the 2–3 December
programme: the swaps, the critique implementation, the plate rebuild and the
poster matrix. The progress record ends on 27 November, one work package
before the most consequential change the collection has undergone.

The authoritative figures exist — `make status` prints them — but a reader of
the docs tree cannot find them. The fix is small: retire 04 as history with
an explicit pointer, write the missing December record into 05, and let the
generated status report be the register.

### H4 — The gate to publication is review debt, and it is universal

The validation report's notes are the honest measure of what remains:
`a11y.review` on all 256 entries (every spoken description is machine
authored and unreviewed), `notation.review` on 132 entries (medium-confidence
notation conversion, the class that the 29 October register said to clear
with twenty minutes of work and which has since grown), and empty
`review_confirmed` fields throughout. The five new entries carry more of this
debt than their neighbours: every symbol is `status: unverified`, every
bibliography record is details-unchecked, and the mathematical review by the
author that `editorial.gaps` promises has not begun. Passing `make validate`
and `make test` proves the structure is sound, not that the mathematics is
right — AGENTS.md says exactly this — and the build's own record currently
makes it easy to forget it. This is not a defect of the swap work; it is the
standing state of the book, and the swaps added five more entries to the
queue rather than clearing any.

### M1 — Commit messages misstate their own contents

Five consecutive commits are named "Go", and between them they carry the
entire critique response: one of them (`522536d5`) touches all 256 entries,
makes 24 display changes, and contains every one of the nine display repairs.
The commit that names the repairs (`44e0989e`) says "Nine display repairs
(001, 061, 165, 185, 217, 228, 240, 250)" — eight IDs listed; the ninth is
067, which the same wave did repair. The work is real and well executed; the
attribution layer that AGENTS.md's auditability ethos depends on is not.
History that cannot be read at a glance cannot be reviewed at a glance, and
in a repository whose entire discipline is traceability — every fact to a
source, every change to a record — five uninformative messages covering the
largest editorial change since import is a genuine process defect. Future
commits deserve messages that name the entries changed and the decisions
taken; whether the existing five are worth rewriting the history for is the
author's call and should not be done without explicit approval.

### M2 — Rebuilds are not byte-stable

Rebuilding the EPUB and Word outputs on a clean tree (`make epub`, `make
word`) modified both files: identical sizes (7,258,422 and 4,681,466 bytes)
but different bytes, because the archive writers embed build timestamps. The
claim in `docs/05-progress.md` that a clean checkout plus the three commands
reproduces every file in `build/` is therefore false byte for byte, and every
format refresh will dirty the tree and demand a commit even when the content
is unchanged. The fix is standard: fixed entry timestamps in the EPUB and
DOCX writers, verified by two consecutive builds hashing equal. Until then,
"refresh the outputs" and "no content change" cannot be told apart from git
status alone.

### M3 — Web search cannot find material the swaps relocated

The search index (`build/html/search.json`) carries between 130 and 362
characters of body text per entry. The five displaced titles — Pascal's
triangle, Vandermonde's identity, Markov's inequality, Cramer's rule, the
convolution theorem — produce zero hits anywhere in the index, although all
five concepts still live in the book, in their new homes. The swaps removed
the entries whose titles carried those terms, and the shallow index never
picks up the absorbed sections that now carry them. A reader of the web
catalogue searching for "Pascal" will conclude the book does not contain
Pascal's triangle. The remedy is either a deeper text window for the absorbed
sections or a full-body index; as it stands the catalogue's search is weaker
than the book it describes.

### L1 — Empty poster directories linger

`build/posters/pdf/A1` and `build/posters/svg/A1` exist on disk, contain
nothing, and were never tracked by git. They are debris from an abandoned
size and should be deleted; the matrix itself is complete without them.

### L2 — An untracked file sits in the docs tree

`docs/thoughts-openai-6-instant.md` is untracked. It is the author's scratch
material and this document does not touch it, but the tree is only as clean
as it claims to be once the file is either committed or removed.

### L3 — The binary matrix is now the largest thing in the repository

`build/` is 752 MB, of which the poster matrix is 640 MB, and `.git` is
610 MB. Every future regeneration of the matrix at any size will be committed
again, and history will retain every prior version. This is affordable today
and indefensible indefinitely. Before the matrix grows further — more sizes,
more formats — the honest options are regenerating posters from the plate
masters rather than committing them, or accepting the growth knowingly and
revisiting the decision at the next doubling.

### L4 — Two content-level nits in the new entries

In 013, the reflection attributes the uncountability of the reals to their
completeness ("the decimals fill in all the gaps"). The decimal form of the
argument does use completeness, but the diagonal method itself generalises to
power sets without it; as written, one sentence could teach a reader the
wrong thing about what the argument needs. In 157, "No other distance
behaves this way" states the uniqueness of the Euclidean projection property
more categorically than the mathematics warrants for a general reader. Both
are one-sentence adjustments for the author's review pass, not defects.

## 3. The five new entries, one line each

| ID | Entry | Demonstration (verified) | Historical layer |
|:--|:--|:--|:--|
| 013 | Cantor's diagonal argument | Correct; {1, 8} subtlety handled properly | 1874/1891 split right; reception deliberately omitted |
| 025 | Max-flow/min-cut | Correct; flow 5 meets cut 5 | Ford–Fulkerson, EFS 1956, Menger 1927; all details-unchecked |
| 101 | LP duality | Correct; dual (1, 1) certifies primal 9 | Kantorovich, Gale–Kuhn–Tucker keyed; Dantzig 1947 and von Neumann still need keys |
| 157 | Least squares | Correct; residuals orthogonal, minimum 1/6 | Legendre 1805 keyed; Gauss 1801 claim flagged unverified |
| 168 | Error-correcting codes | Correct end to end; syndrome names position 6 | Hamming 1950, Shannon 1948 keyed; Golay 1949 still needs a key |

The five entries sit at 869–978 words against the book's mean of about 1,118.
They are the shorter for being the most concrete: the demonstration carries
each entry, which is the right trade at this point in the book.

## 4. Recommended order

1. **Resolve the Cramer record (H2).** Either write the determinantal formula
   into 100's discovery section or amend `selection-swaps.md` to say it was
   dropped. The author's call on content; the record must match reality
   either way.
2. **Decide the web address (H1).** Register and point `japer.tools`, or
   change `book.yaml` to an existing domain and regenerate web, QR and
   citation outputs. Nothing public should be produced before this is done.
3. **Repair the documents (H3).** Mark 04 as retired history, record the
   December programme in 05, point both at `make status` as the live
   register.
4. **Fix the reproducibility claim (M2).** Fixed timestamps in the EPUB and
   DOCX writers, then two consecutive builds hashing equal before the next
   output refresh.
5. **Queue the review debt (H4).** The five new entries go first for the
   author's mathematical and historical review, since they carry the most
   unverified material per word; the authored spoken descriptions across all
   256 are the true critical path to `publication-ready` and belong in the
   next work package's plan.
6. **Restore search coverage (M3).** Widen the indexed text for absorbed
   sections, or index the full bodies.
7. **Hygiene (L1–L3).** Delete the empty A1 directories, decide the untracked
   file, and record a decision on committed poster growth.
8. **Commit discipline (M1).** Messages that name the entries changed and the
   decisions taken; whether to rewrite the five "Go" messages is a separate
   author decision, not one this document recommends unilaterally.

**Overall judgement:** the build is strong where it is hardest to fake —
the demonstrations are right, the epistemic hedges are in place, the
differentiation is real, and the pipeline verifies clean. Its failures are
concentrated in the record that surrounds the build: one absorption promised
but not delivered, one address baked into every outward-facing artefact that
resolves to nothing, one status register that describes a book from five
weeks ago, and a commit history that cannot be read. The next work package
should begin by making the record true, because the book itself already
mostly is.

## Remediation (4 December 2026)

Every finding above was subsequently addressed in the tree; the working record
lives in `docs/05-progress.md`, under "Critique remediation". Dispositions:

| Finding | Disposition |
|:--|:--|
| H1 dead baked address | `book.yaml` restored to `ericmourant.xyz/mw` (the documented ten-year home); `japer.tools` confirmed unregistered by RDAP; web, QR and citation outputs regenerated; site upload recorded as the release step |
| H2 missing Cramer absorption | Rule named and stated in 100 with key `cramer1750`; `selection-swaps.md` corrected |
| H3 dead status register | 04 retired with banner; December programme recorded in 05; both point at `make status` |
| H4 review debt | All new bibliography details checked against published records; five entries' symbols verified; five spoken descriptions hand-authored; author review and 251 spoken descriptions queued |
| M1 "Go" commits | Left as they stand (history rewrite is the author's call); message standard recorded in 05 |
| M2 byte-stability | EPUB/DOCX writers stamp fixed dates; Typst compiles `date: none`; two builds hash equal |
| M3 shallow search | Full plain body text indexed in `search.json` and the catalogue page |
| L1 empty A1 dirs | Deleted |
| L2 untracked file | Left untouched — the author's scratch file; committing it is his call |
| L3 binary growth | Decision recorded in `07-maintenance.md` |
| L4 content nits | Fixed in 013 (completeness remark) and 157 (distance claim) |

This document now stands as the record of the critique; the tree carries its
answers.
