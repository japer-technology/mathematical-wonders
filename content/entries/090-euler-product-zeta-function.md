---
id: '090'
slug: euler-product-zeta-function
title: Euler product for the zeta function
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: math
  latex: \zeta (s)=\prod _{p}(1-p^{-s})^{-1}
  source: ζ(s)=∏ₚ(1-p^{-s})^{-1}
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: s
    meaning: a complex variable, restricted to real part greater than one where the series and product converge
    status: unverified
  - symbol: p
    meaning: a prime number, the index of the product
    status: unverified
  - symbol: ζ(s)
    meaning: the Riemann zeta function, the sum of n to the power minus s over positive integers n
    status: unverified
  - symbol: n
    meaning: a positive integer, the index of the series on the right-hand side
    status: unverified
  - symbol: ∏
    meaning: the product taken over every prime, in any order because the product converges absolutely
    status: unverified
  - symbol: Re(s)
    meaning: the real part of the complex number s, the quantity that decides convergence
    status: unverified
connection: "a sum over all integers ↔ a product over primes"
connections:
  - '005'
  - '064'
  - '093'
sources: []
status: draft
accessibility:
  spoken: zeta of s equals the product, taken over every prime p, of one minus p to the power minus s, all raised to the power minus one.
  equations:
    - alt: The product over primes up to five of one plus p to the power minus s plus p to the power minus two s and so on equals the sum of n to the power minus s over those integers whose prime factors are all at most five.
      note: the finite expansion that proves the identity term by term
    - alt: The product over primes below one hundred of one minus p to the power minus two, all raised to the power minus one, equals one point six four one nine four five, slightly below pi squared over six.
      note: the numerical check at s equals two
  status: auto
editorial:
  imported: false
  word_count: 1016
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
    - the 1737 publication date and the description of Euler’s use of the identity rest on secondary sources recorded in research/references.bib (added 2026-11-27)
    - the numerical values for the partial product and for the sum of reciprocal primes should be recomputed independently of the script used here
    - the appeal to Mertens’ theorem and its constant needs its recorded source checked before publication
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Two expressions that appear unrelated give the same number. The sum of $1/n^2$
over the positive integers and the product of $(1-p^{-2})^{-1}$ over the primes
both equal $\pi^2/6$. The sum ranges over every integer, while the product
touches only the primes. The equality says that the multiplicative structure of
the integers is completely determined by the primes, and it turns a question
about primes into a question about a single analytic function. Stop the product
at primes below 100 and the value is 1.641945, against 1.644934 for the full sum.

### The expression

The identity holds between a Dirichlet series and an infinite product, for
complex $s$ with real part greater than 1, where both sides converge absolutely.
The product runs over all primes, and each factor is a geometric series in
$p^{-s}$. It is exact rather than approximate, and absolute convergence makes the
order of the factors irrelevant. For real $s>1$ every factor is positive, so the
product is an ordinary limit of finite products with no conditional convergence
to worry about. At $s=1$ both sides diverge, and that shared divergence carries
information of its own.

### The meaning

Each factor chooses an exponent for one prime: $1+p^{-s}+p^{-2s}+\cdots$.
Multiplying the factors chooses an exponent for every prime at once, and unique
factorisation says that every positive integer corresponds to exactly one such
choice. The product is a generating function for the integers, indexed by their
prime factorisations. The pole at $s=1$ is the harmonic series in disguise, and
its strength sets the scale for everything that follows. Read from right to left,
the product speaks only about primes; read from left to right, the series speaks
about all integers. The identity is the dictionary between the two vocabularies,
and every later argument in the subject consults it.

### The symbols

$s$ is a complex variable, and $\operatorname{Re}(s)>1$ is the half-plane in
which the series and the product both converge. $p$ runs over the primes, in any
order, since absolute convergence makes the product independent of arrangement.
$\zeta(s)$ is the Riemann zeta function, defined on that half-plane by the sum
over positive integers $n$. The symbol $\prod$ denotes the product over all
primes. The exponent $-s$ is written as a power of $p$, not of $n$, which is what
makes each factor a geometric series.

### The discovery

Euler published the identity in 1737 and used it to give a new proof that there
are infinitely many primes: a finite product of finite factors would stay finite
at $s=1$, while the harmonic series diverges. Riemann, in 1859, took the step
Euler had not, treating $s$ as a complex variable and using the product to
connect the zeros of the function with the distribution of primes. The letter
$\zeta$ and the systematic study of the complex function are Riemann’s; the
identity itself is Euler’s, and it is older than the notation that now carries
it.

### The insight

The mechanism is unique factorisation, applied term by term. Expanding the
product produces one term $n^{-s}$ for each way of writing $n$ as a product of
prime powers, and the fundamental theorem of arithmetic says there is exactly one
way, so the coefficient of $n^{-s}$ is $1$. Nothing analytic is hidden in the
identity. Its power lies in what it permits: differentiate the logarithm to
isolate the primes, let $s\to1$ to weigh them, and continue to complex $s$ to
reach the zeros.

### The demonstration

Expand a finite product over the primes up to $5$:

$$
\prod_{p\le5}\left(1+p^{-s}+p^{-2s}+\cdots\right)
=\sum_{n\ \text{5-smooth}}n^{-s},
$$

where the sum runs over integers whose prime factors are all at most $5$. Every
such integer appears exactly once, because its factorisation is unique; an
integer with a prime factor $7$ is absent. Letting the cutoff grow, every fixed
$n$ eventually appears, and the coefficient of $n^{-s}$ is $1$ in the limit. That
is the whole proof.

The numerical check at $s=2$ shows how fast the product converges. Over primes
below $100$,

$$
\prod_{p<100}\left(1-p^{-2}\right)^{-1}=1.641945\ldots,
$$

while $\pi^2/6=1.644934\ldots$, a difference of $0.002989$. The missing terms are
$n^{-2}$ for integers all of whose prime factors exceed $100$, so the smallest is
$101^{-2}$ and the tail is less than $\sum_{n>100}n^{-2}<1/100=0.01$. The
observed difference sits comfortably inside that bound.

At $s=1$ the identity becomes a statement about the primes themselves. The
harmonic series diverges, so the product cannot stay finite, and the sum of $1/p$
over the primes must diverge. The divergence is slow: the sum over primes below
one million is $2.887328$, while $\log\log 10^6+0.261497=2.887289$. That constant
is Mertens’, and the agreement to four decimal places checks his theorem
numerically; it does not prove it.

### The significance

The identity is the door through which analysis enters number theory. Dirichlet
twisted it by a character to prove his theorem on primes in progressions; Riemann
and his successors studied the continuation and the zeros; the prime number
theorem is proved by controlling the function near the line
$\operatorname{Re}(s)=1$. Each of those results begins by expanding a product
over primes into a sum over integers, or by reversing that step. The identity
also yields the sieve heuristic: if divisibility by distinct primes were
independent, the chance that a number near $x$ survives every prime up to $x$
would be $\prod_{p\le x}(1-1/p)$, which behaves like $e^{-\gamma}/\ln x$, the
density of the primes.

### The connections

**[005](#w005)** states the fundamental theorem of arithmetic, which is the
entire content of the identity once the geometric series is expanded.
**[064](#w064)** evaluates the sum at $s=2$ as $\pi^2/6$, which is the number the
partial product above is compared against. **[093](#w093)** is the Riemann
hypothesis, a statement about the zeros of the function this product defines; the
product is how the primes reach the zeros in the first place.

### The reflection

The product shows that the primes determine $\zeta$ completely, and the zeros
show that $\zeta$ determines the distribution of the primes. The implication runs
both ways, but not with equal difficulty. Recovering the function from the primes
is formal; recovering the primes from the function is the hard direction, and it
is not finished.
