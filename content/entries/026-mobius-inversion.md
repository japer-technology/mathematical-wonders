---
id: '026'
slug: mobius-inversion
title: Möbius inversion
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: g(n)=\sum _{d|n} f(d) \iff f(n)=\sum _{d|n} \mu (d)g(n/d)
  source: g(n)=Σ_{d|n} f(d) ⇔ f(n)=Σ_{d|n} μ(d)g(n/d)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: n, d
    meaning: positive integers, with d running over the divisors of n
    status: unverified
  - symbol: f, g
    meaning: functions from the positive integers to a ring of numbers
    status: unverified
  - symbol: μ
    meaning: the Möbius function, zero on non-squarefree arguments and otherwise minus one to the number of prime factors
    status: unverified
  - symbol: d | n
    meaning: the relation that d divides n without remainder
    status: unverified
  - symbol: ⇔
    meaning: the assertion that the two displayed statements are equivalent
    status: unverified
connection: divisor sums ↔ the terms they were built from
payoff: "The one-identity cancellation that lets a sum over divisors be reversed, extending to any finite poset"
connections:
  - '022'
  - '023'
  - 083
sources: []
status: editorial-review
accessibility:
  spoken: 'Summing a function over the divisors of a number can be undone: the original value is recovered by a signed sum over the same divisors, weighted by the Möbius function.'
  equations:
  - alt: Twelve minus six minus four plus zero plus two plus zero equals four.
    note: the inversion applied to the totient of twelve
  equations:
    - alt: "The worked Möbius sum: twelve minus six minus four plus zero plus two plus zero equals four."
  status: auto
editorial:
  imported: false
  word_count: 1259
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
  - verified 2026-11-27; the Möbius 1832 paper (Crelle 9, 105-123), the totient divisor sum, the inversion examples at n equal twelve and the Dirichlet-series identity were recomputed and match
  - the equivalence between the prime number theorem and the growth of the partial sums of the Möbius function is stated without proof and remains basis unverified
  - the historical priority of the totient divisor-sum relation is not checked against a primary text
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

The divisors of 12 are 1, 2, 3, 4, 6 and 12. Add the totients of those
divisors, the counts of numbers coprime to each, and the total is 1 + 1 + 2 +
2 + 2 + 4 = 12: the number you started from. The relation
$n=\sum_{d|n}\varphi(d)$ holds for every positive integer, and it determines
the totient from the number rather than the number from the totient.

A sum over divisors looks like a one-way process, since it mixes the values of
a function into a new function, and mixing usually destroys information.
Möbius inversion says that for divisor sums nothing is lost. The recovery is
exact, and the recipe is a function with values in $\{-1,0,1\}$ whose only job
is to cancel.

### The expression

The displayed statement is a biconditional between two universally quantified
claims. The left-hand claim defines $g$ from $f$: for every $n$, $g(n)$ is the
sum of $f$ over the divisors of $n$. The right-hand claim recovers $f$ from
$g$: for every $n$, $f(n)$ is a signed sum of values of $g$ at the quotients
$n/d$. The arrow asserts that either claim implies the other, so the map from
$f$ to $g$ is a bijection on functions of a positive integer, with an explicit
inverse.

Each sum is finite, so no convergence question arises. The content is not the
existence of an inverse, which follows from the triangular character of the
sums, but the explicit closed form of that inverse.

### The meaning

Divisibility organises the positive integers into a partial order, with $d$
below $n$ when $d$ divides $n$. Summing over divisors is the analogue of
integration over that order, and $\mu$ is the analogue of differentiation: the
signed weight that undoes the accumulation. On the order of subsets the same
role is played by $(-1)^{|T\setminus S|}$, and the resulting inversion is
inclusion–exclusion.

The function $\mu$ is a parity detector. It is zero when $n$ has a repeated
prime factor, and otherwise $+1$ or $-1$ according to whether $n$ has an even
or an odd number of prime factors. A sum weighted by $\mu$ keeps only the
squarefree divisors, with alternating signs, and the alternation makes the sum
collapse.

### The symbols

$n$ is a positive integer, and $d$ runs over its positive divisors, written
$d\mid n$. The functions $f$ and $g$ map the positive integers to a ring of
numbers, usually the integers or the complex numbers. $\mu$ is the Möbius
function: $\mu(1)=1$; $\mu(n)=0$ if a square greater than 1 divides $n$; and
$\mu(n)=(-1)^k$ if $n$ is a product of $k$ distinct primes.

The notation $\sum_{d|n}$ is a finite sum over divisors, not a sum over all
$d$ with a condition attached. The symbol $\Leftrightarrow$ means that the two
statements are equivalent, not that one is a definition and the other a
consequence; the expression asserts both directions.

### The discovery

Möbius introduced the function in an 1832 paper on inverting series, and the
inversion formula carries his name for that reason. The idea was not new in
substance: inclusion–exclusion had been in use for a century, and the relation
between $n$ and the sum of its totients was already known. What Möbius
supplied was the function itself and the general claim that a divisor sum can
be undone.

The later history is where the function acquired its importance. The identity
$\sum\mu(n)n^{-s}=1/\zeta(s)$ makes $\mu$ the coefficient sequence of the
reciprocal of the zeta function, so inversion converts a statement about
primes into one about all integers. The prime number theorem is equivalent to
an assertion about the growth of the partial sums of $\mu$.

### The insight

The whole formula rests on one identity: $\sum_{d|m}\mu(d)$ equals 1 when
$m=1$ and 0 otherwise. Everything else is a change in the order of summation.

Substitute the definition of $g$ into the claimed inverse and collect terms by
the divisor of $f$ that they contain. The double sum becomes
$\sum_{e|n}f(e)\sum_{d\mid n/e}\mu(d)$. The inner sum is a statement about the
quotient $n/e$, and by the identity it vanishes unless that quotient is 1. So
the only surviving term is $e=n$, with coefficient 1, and the result is
$f(n)$.

The same computation run backwards proves the other direction. The shape
recurs whenever a partially ordered set has enough structure for a Möbius
function to exist: an inversion formula is always a statement that a kernel
sums to a delta on the diagonal.

### The demonstration

Take $n=12$ and $f(d)=\varphi(d)$. The divisors are 1, 2, 3, 4, 6 and 12, and
their totients are 1, 1, 2, 2, 2 and 4, summing to 12. The inversion formula
predicts $\varphi(12)=\sum_{d|12}\mu(d)(12/d)$. Since $\mu$ takes the values
$1,-1,-1,0,1,0$ on those divisors, the terms are $12,-6,-4,0,2,0$.

$$
12-6-4+0+2+0=4.
$$

The value agrees with the product formula $\varphi(12)=12(1-1/2)(1-1/3)=4$,
which is computed without any divisor sum. The two routes share no arithmetic
step, so the agreement tests the inversion rather than restating it.

The same check works for the sum-of-divisors function. With $f(d)=d$, $g(n)$
is $\sigma(n)$, and $\sigma(12)=28$. Inverting gives $28-12-7+0+3+0=12$,
recovering $f(12)=12$. The two examples test different things: an inversion
against an independent formula, and a sum against the function that generated
it.

The inner cancellation can also be seen at $n=12$, $e=4$: the divisors of 3 are
1 and 3, and $\mu(1)+\mu(3)=1-1=0$.

### The significance

In number theory, $\mu$ is the coefficient sequence of $1/\zeta(s)$, so
inversion converts sums over primes into sums over integers. In algebra, the
cyclotomic polynomials satisfy $x^n-1=\prod_{d|n}\Phi_d(x)$, and inversion
gives $\Phi_n(x)$ as a product of terms $(x^d-1)$ raised to the powers
$\mu(n/d)$.

In combinatorics the same inversion runs on any finite partially ordered set.
The number of connected labelled graphs on $n$ vertices, for instance, is
recovered from the total count of labelled graphs by inversion over the
lattice of set partitions, because every graph splits uniquely into connected
components.

### The connections

**[023](#w023)** is the same inversion on a different order: on the Boolean
lattice of subsets the Möbius function is $(-1)^{|T\setminus S|}$, and the
inversion formula becomes inclusion–exclusion with its alternating signs.
**[083](#w083)** states Euler’s theorem, whose totient is the function
inverted here: the relation $n=\sum_{d|n}\varphi(d)$ is what determines
$\varphi$, and Euler’s theorem is what makes $\varphi$ the right modulus for
exponentiation. **[022](#w022)** supplies the Dirichlet series that turn
divisor sums into products, since the series for $g$ is the product of
$\zeta(s)$ with the series for $f$.

### The reflection

The formula is often presented as a trick for divisor sums, and that
presentation undersells it. What it shows is that a summation with a
triangular structure can be inverted by a kernel that sums to a delta, and
that the kernel is unique once the order is fixed. Divisor sums are the case
where the kernel can be written in closed form, which is why they are the case
that gets taught.
