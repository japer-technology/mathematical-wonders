---
id: '060'
slug: lebesgue-integral
title: Lebesgue integral
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: '\int f\,d\mu=\sup\left\{\int s\,d\mu:\ 0\le s\le f,\ s\ \text{simple}\right\}'
  source: integrate by values and measurable sets
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: f
    meaning: a nonnegative measurable function on a measure space
    status: verified
  - symbol: μ
    meaning: a measure on the space, assigning a size to each measurable set
    status: verified
  - symbol: A_k
    meaning: the level set where the function lies between two consecutive heights
    status: verified
  - symbol: 1_A
    meaning: the indicator function of a set A, equal to one on the set and zero outside
    status: verified
  - symbol: a.e.
    meaning: almost everywhere, that is, except on a set of measure zero
    status: verified
  - symbol: L¹
    meaning: the space of integrable functions, with functions equal almost everywhere identified
    status: verified
connection: "the size of a level set ↔ the value of an integral"
payoff: "The range-slicing viewpoint that buys closure under countable limits, the completeness probability theory is built on"
connections:
  - '059'
  - '061'
  - '145'
sources:
- lebesgue1902
status: editorial-review
accessibility:
  spoken: The integral is built by grouping the points where the function takes similar values, measuring the size of each group, and adding each height multiplied by the measure of its group.
  equations:
    - alt: The integral of a nonnegative function equals the integral over height from zero to infinity of the measure of the set of points where the function exceeds that height.
      note: the layer-cake form of the construction
  status: auto
editorial:
  imported: false
  word_count: 1206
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
  - mathematical review by the author not yet recorded
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: thesis details confirmed (Annali di Matematica Pura ed Applicata (3) 7 (1902), 231-359, doi 10.1007/BF02420592); the earlier range-partitioning work of Borel and Jordan confirmed via MacTutor; claims c2-c5 verified by recomputation against standard accounts; bib addition proposed to complete the volume and page data for lebesgue1902"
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

A loaf sliced vertically gives slices of equal thickness and unequal crust;
sliced horizontally, slices of equal crust and unequal thickness. Riemann’s
integral slices the domain, cutting the interval into pieces of equal width
and asking how high the function stands on each. Lebesgue’s integral slices
the range, asking how much of the domain stands at each height, measuring that
part, and adding. The change of axis looks like bookkeeping. It decides which
functions can be integrated at all, and whether a limit of integrable
functions is integrable.

### The expression

The imported source is a verbal proposition: it names a construction, not a theorem,
and the display above writes that construction as a supremum. To integrate a nonnegative function, partition
its range into bands between consecutive heights. For each band take the set
of points where the function falls in it, measure that set, multiply by a
height from the band, and add. The integral is the supremum over all finite
bandings.

What the construction quantifies over is the function’s values, not its
domain. That is why the sets matter: the recipe needs each level set to have a
measure, which is the requirement that the function be measurable. The
proposition is a definition, so it cannot be false. What can be false, and is
a theorem, is that the construction agrees with the Riemann integral whenever
the latter exists, and that it behaves well under limits.

### The meaning

The integral depends on the function only through the sizes of its level sets.
Two functions that differ on a set of measure zero have the same level sets up
to null sets, so they have the same integral; in the space of integrable
functions they are the same element. Point values carry no weight, and a
single bad point cannot break an integral.

The picture is a stack of horizontal slabs. Each slab has a height and a
footprint, the footprint is a measurable set, and the measure supplies its
size. A function that jumps at every rational can still have modest slabs if
the wild part occupies no area.

### The symbols

$f$ is a nonnegative measurable function; a general function is split into
positive and negative parts and integrated piece by piece. $\mu$ is the
measure, with $\mu(A)$ the size of a measurable set $A$. Each $A_k$ is a level
set, the part of the domain where $f$ lies in a given band of values. $1_A$ is
the indicator of $A$, equal to $1$ on $A$ and $0$ elsewhere; finite sums of
multiples of indicators are the simple functions from which the construction
is built. Almost everywhere, abbreviated a.e., means except on a set of
measure zero. $L^1$ is the resulting space of integrable functions.

### The discovery

Henri Lebesgue presented the construction in his doctoral thesis of 1902,
Intégrale, longueur, aire. The idea of partitioning the range had appeared in
special cases before, but the general theory of measurable sets, and with it
the class of functions the construction could reach, was his.

The convergence theorems followed quickly and changed the subject: monotone
and dominated convergence gave conditions under which a limit and an integral
may be exchanged, and the completeness of the resulting spaces turned
integration into functional analysis rather than a collection of techniques.

### The insight

Closure under countable operations is the hinge. The measure is countably
additive, so the integral of a limit of simple functions can be computed band
by band, and the bands are countable. Monotone limits are then free: if the
functions increase to a limit, their integrals increase to the integral of the
limit, because each level set of the limit is a countable union of level sets
of the approximants.

Riemann’s definition has no such closure. It demands a single number that
works for every partition at once, a uniformity over the domain that a
pointwise limit can destroy. Lebesgue’s definition asks only that the level
sets be measurable, a property preserved under countable operations, so the
class of integrable functions is closed under the needed limits.

### The demonstration

A step function shows the recipe plainly. Let $f=1$ on the interval from $0$
to $1/2$ and $f=2$ on the rest of $[0,1]$. The level sets are the two halves,
each of measure $1/2$, and the sum is
$1\cdot\tfrac{1}{2}+2\cdot\tfrac{1}{2}=3/2$.

One way to state the construction, used constantly in proofs, is the
layer-cake identity:

$$
\int f\,d\mu=\int_0^\infty \mu(\{x:f(x)>t\})\,dt.
$$

For $f(x)=x$ on $[0,1]$ the set where $f>t$ has measure $1-t$ for $0\le t<1$
and measure $0$ above, so the right side is $\int_0^1(1-t)\,dt=1/2$, which is
the value direct integration gives. The identity is an equivalent description,
not a second definition.

Now take Dirichlet’s function: $f=1$ on the rationals in $[0,1]$ and $0$
elsewhere. For $0\le t<1$ the set where $f>t$ is the rationals in the
interval, which has measure zero, so every level set contributes nothing and
the integral is $0$. The Riemann integral of the same function does not exist,
because every interval contains both rationals and irrationals.

The gain appears with a sequence. Enumerate the rationals in $[0,1]$ as
$q_1,q_2,\ldots$ and let $f_n$ be the indicator of the first $n$ of them. Each
$f_n$ is integrable with integral $0$, and $f_n$ increases pointwise to
Dirichlet’s function, whose integral is also $0$. Monotone convergence
licenses the passage to the limit. Riemann’s theory has no integral for the
limit function.

### The significance

Completeness is the deepest consequence. The space $L^1$ is complete in its
norm, so a Cauchy sequence of integrable functions has an integrable limit;
Fourier series and the solution of partial differential equations rely on that
guarantee. Without it, limits of approximations could leave the space.

Probability was rebuilt on the same foundation. A random variable is a
measurable function, its expectation is a Lebesgue integral, and the
convergence theorems say when limiting distributions may be passed through
expectations. The Kolmogorov axioms are axioms for a measure, which is not a
coincidence of vocabulary.

The theory also licenses what applied mathematics does without comment:
differentiating under an integral sign, interchanging sums and integrals,
discarding sets of measure zero.

### The connections

**[059](#w059)** is the theory this one replaces: Riemann’s definition
partitions the domain and demands uniformity over partitions, while this one
partitions the range. **[061](#w061)** is the payoff, a theorem that would be
false for the Riemann integral and is true here. **[145](#w145)** builds
probability as a measure space, so that expectation is exactly the integral
defined here.

### The reflection

The Lebesgue integral is not a better approximation to area. It is a
definition of integral built so that the space of integrable functions is
complete and the limit operations of analysis stay inside the theory. The cost
is that integrability now means measurability rather than continuity, and the
gain is that almost every theorem about limits can be stated without a
separate hypothesis of uniform convergence.
