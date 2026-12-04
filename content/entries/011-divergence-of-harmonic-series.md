---
id: '011'
slug: divergence-of-harmonic-series
title: Divergence of the harmonic series
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - numbers
  - proof
  - infinity
expression:
  kind: math
  latex: 1 + 1/2 + 1/3 + \cdot \cdot \cdot = \infty
  source: 1 + 1/2 + 1/3 + ··· = ∞
  confidence: high
  notes: []
symbols:
  - symbol: Hₙ
    meaning: the nth partial sum, one plus one half up to one over n
    status: unverified
  - symbol: n
    meaning: the number of terms in a partial sum
    status: unverified
  - symbol: ∞
    meaning: shorthand for the statement that the partial sums exceed every bound, not a number attained
    status: unverified
  - symbol: k
    meaning: the label of a doubling block in the grouping argument
    status: unverified
  - symbol: M
    meaning: an arbitrary positive bound in the formal statement of divergence
    status: unverified
  - symbol: γ
    meaning: the Euler–Mascheroni constant, about 0.5772, in the asymptotic estimate for the partial sums
    status: unverified
connection: "terms that vanish ↔ a total without bound"
payoff: "The doubling-block grouping in which each block contributes at least a half, however small its terms become"
connections:
  - '010'
  - '006'
  - '064'
sources: []
status: editorial-review
accessibility:
  spoken: 'One plus one half plus one third and so on, continuing without end, diverges; the partial sums grow beyond every bound you can name.'
  equations:
    - alt: The sum of one over j, for j running from two to the k minus one plus one up to two to the k, is at least two to the k minus one multiplied by one over two to the k, which is one half.
      note: lower bound for one doubling block
  status: auto
editorial:
  imported: false
  word_count: 1158
  sections:
    - the-wonder
    - the-expression
    - the-meaning
    - the-symbols
    - the-discovery
    - the-insight
    - the-demonstration
    - the-significance
    - the-connections
    - the-reflection
  gaps:
    - the Oresme attribution was checked against the Stanford Encyclopedia of Philosophy and MacTutor; the grouping argument is Question 2 of the Questiones super geometriam Euclidis (c. 1350), and the first published proof is Mengoli's of 1650, so the entry's probable-rather-than-settled wording remains apt
    - Euler's 1737 paper was checked against the Euler Archive record for E72; presented to the St Petersburg Academy in 1737 and published in 1744 in Commentarii, volume 9, pages 160-188, with Theorem 19 stating the divergence of the reciprocals of the primes
    - the partial sums were recomputed; H four is 2.083333, H eight is 2.717857, H thirty is 3.994987, H thirty-one is 4.027245, H one thousand is 7.485471 and H one thousand and twenty-four is 7.509176; the crossing of twenty lies near 2.7 times ten to the eighth terms
    - "the grouping bound in the demonstration was written with a strict inequality that holds only for m at least two; the body now reads H of 2 to the m at least 1 plus m over 2 with equality only at m equal to one (fixed on 2026-11-27)"
    - spoken descriptions are machine-authored and need review by a screen-reader user
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

### The wonder

Four terms take the sum past 2. Twenty-seven more take it past 4. Passing 20
takes roughly two hundred and seventy million terms. The sum never stops
growing, although every term is smaller than the one before it and the terms
approach zero.

That is the puzzle, and it is not a paradox. Terms can shrink towards nothing
and still accumulate without bound, because there are always more of them. The
harmonic series is the case where the shrinking of the terms and the growth in
their number are balanced exactly, which is why it sits on the boundary between
convergence and divergence.

### The expression

The line is not an equation between numbers. The symbol $\infty$ on the right
is shorthand for a statement about the partial sums: for every bound $M$ there
is an $n$ with $H_n > M$. The left-hand side does not name a real number, and
the equality records a divergence rather than an evaluation.

This is where the entry parts company with its neighbour on convergent series.
There the left-hand side names a limit. Here there is no limit, only a sequence
that outgrows every candidate. Writing the result as an equation is a
convenience of notation; the content is a quantifier over bounds.

### The meaning

Convergence is decided not by the size of individual terms but by how many
terms there are of each size. The harmonic series has terms near $1/n$ at
every scale, and their number grows in step with the scale.

A rule of thumb follows. To double the harmonic total you must square the
number of terms, because the sum grows like a logarithm. The sequence creeps:
the first thousand terms reach about 7.49, the first million about 14.39, and
the first billion about 21.3.

### The symbols

$H_n$ is the nth partial sum, the sum of the reciprocals from 1 to $n$, and
$n$ is a positive integer. The symbol $\infty$ is not a value but a shorthand
for unboundedness. In the grouping argument $k$ labels a block and $2^k$ is
the index at the end of that block. $M$ is an arbitrary bound in the formal
statement, and $\gamma$ is the Euler–Mascheroni constant, about 0.5772, which
appears in the asymptotic estimate. The front-matter table records each
symbol.

### The discovery

The standard attribution is to Nicole Oresme, writing in the fourteenth
century, whose grouping argument is the one reproduced below. That attribution
rests on manuscript scholarship this entry has not checked, and it should be
treated as probable rather than settled.

The name comes from music. A vibrating string divides into segments whose
lengths stand in the ratios 1, 1/2, 1/3, and so on, and the pitches of those
segments are the harmonics. The divergence became a standard example in the
seventeenth century, and Euler used the series in 1737 to prove something
stronger than Euclid: the sum of the reciprocals of the primes diverges too.

### The insight

Group the terms after the first into blocks of doubling length: 1/2 alone,
then 1/3 and 1/4, then 1/5 through 1/8, and so on. The block running from
$2^{k-1}+1$ to $2^k$ contains $2^{k-1}$ terms, and each of them is at least
$1/2^k$. So the block sums to at least $2^{k-1}/2^k = 1/2$.

Every block contributes at least a half, and the blocks never end. The
mechanism is now visible. Doubling the length of a block halves the size of
the terms inside it, and the two effects cancel. Nothing drives the block sums
towards zero, so the running total has no bound.

### The demonstration

The block bound is the engine of the proof:

$$
\sum_{j=2^{k-1}+1}^{2^{k}} \frac{1}{j}
\;\ge\; 2^{k-1}\cdot\frac{1}{2^{k}} = \frac{1}{2}.
$$

Adding the bounds for $k = 1, 2, \ldots, m$ gives $H_{2^m} \ge 1 + m/2$, with
equality only at $m = 1$. At
$m = 10$ the bound says only that $H_{1024}$ is at least $6$, while the true value is
$7.509176$. The proof is designed to be unbeatable rather than accurate.

Small cases show how slowly the sum moves. $H_4 = 2.083333$, and
$H_8 = 2.717857$, so the sum passes 2 at the fourth term. It passes 4 only at the
thirty-first, where $H_{31} = 4.027245$ while $H_{30} = 3.994987$. By a
thousand terms it has reached $7.485471$.

The integral comparison explains the pace and gives bounds that are easy to
use. On the interval from $k$ to $k+1$ the function $1/x$ is at most $1/k$, so
integrating gives $\ln(n+1) < H_n$; on the interval from $k-1$ to $k$ it is at
least $1/k$, which gives $H_n \le 1 + \ln n$. The sum therefore grows like a
logarithm, and any $n$ with $H_n > 20$ must exceed $e^{19}$, about
$1.8 \times 10^{8}$. The sharper estimate $H_n \approx \ln n + \gamma$ puts the
crossing near $2.7 \times 10^{8}$ terms.

### The significance

The harmonic series fixes the boundary of the $p$-series. The integral test
shows that the sum of $1/n^s$ converges when $s > 1$ and diverges when
$s \le 1$, and the case $s = 1$ is the edge. Squares have summable reciprocals;
the first powers do not.

Two consequences are worth naming. Euler’s divergence of the reciprocals of
the primes strengthens Euclid’s theorem from a statement about existence to a
statement about density: the primes are numerous enough that their reciprocal
sum still diverges, unlike the squares. In the analysis of algorithms the
partial sums count repeated events. Collecting all $n$ coupons takes about
$nH_n$ trials in expectation, and the expected number of comparisons in
quicksort is about $2n\ln n$. A physical instance is the stacking of blocks:
$n$ blocks can overhang the edge of a table by $(1/2)H_n$ block lengths, and
that overhang has no bound as $n$ grows.

### The connections

**[010](#w010)** is the contrast that makes the point. Geometric terms shrink
fast enough that their sum converges, while harmonic terms shrink too slowly;
the comparison test turns the contrast into a theorem. **[006](#w006)** proves
that there are infinitely many primes by a congruence. Euler’s argument goes
further, using the divergence of this series together with the Euler product to
show that the reciprocals of the primes diverge. **[064](#w064)** is the Basel
problem, where the exponent is 2 and the sum is finite, namely $\pi^2/6$.

### The reflection

The harmonic series is the exact rate at which shrinking terms stop being
summable. One power of $n$ in the denominator is not enough, and no smaller
power will do either: every exponent above one gives a finite total, and every
exponent at or below one gives an infinite one.
