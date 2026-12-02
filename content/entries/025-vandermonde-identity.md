---
id: '025'
slug: vandermonde-identity
title: Vandermonde’s identity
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
  latex: C(m+n,r)=\sum C(m,k)C(n,r-k)
  source: C(m+n,r)=Σ C(m,k)C(n,r-k)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: m, n
    meaning: the sizes of the two pools being chosen from
    status: unverified
  - symbol: r
    meaning: the size of the selection
    status: unverified
  - symbol: k
    meaning: 'the summation index: the number of items taken from the first pool'
    status: unverified
  - symbol: C(a,b)
    meaning: the binomial coefficient a choose b, taken as zero outside 0 ≤ b ≤ a
    status: unverified
  - symbol: Σ
    meaning: a finite sum over integer values of the index
    status: unverified
connection: choosing from two pools ↔ the convolution of binomial coefficients
payoff: "The product-of-polynomials view that explains why the hypergeometric distribution's probabilities sum to one"
connections:
  - '012'
  - '013'
  - '022'
sources: []
status: editorial-review
accessibility:
  spoken: The number of ways to choose r objects from m plus n objects equals the sum, over k, of the ways to choose k from m multiplied by the ways to choose r minus k from n.
  equations:
  - alt: Four plus thirty plus forty plus ten equals eighty-four, which equals C of nine choose three.
    note: the four-term expansion at m equals five, n equals four, r equals three
  status: auto
editorial:
  imported: false
  word_count: 1140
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
  - the 1772 memoir and the Zhu Shijie attribution are checked against the secondary literature; the memoir itself remains outside the bibliography (now recorded in the bibliography as vandermonde1772)
  - the extension to complex parameters is asserted and not proved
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

Nine people sit on a hiring panel, five of them women and four men, and a
subcommittee of three can be chosen in eighty-four ways. Count instead by how
many women are on it: none, one, two or three. The four counts are 4, 30, 40
and 10, and they add to 84. The two computations are not independent
calculations that happen to agree; they are one count organised in two ways,
and the identity recording the agreement is the simplest case of a
convolution.

The identity says that the binomial coefficients of a sum are the convolution
of the binomial coefficients of the parts, and that statement survives the
loss of the counting interpretation. It holds for exponents that are not whole
numbers, where the committee story no longer applies.

### The expression

$C(m+n,r)=\sum_k C(m,k)C(n,r-k)$ is an identity between two expressions for
one integer. The left counts the $r$-element subsets of an $(m+n)$-element
set. The right counts the same subsets by how many elements come from a
specified $m$-element part: if $k$ come from that part, then $r-k$ come from
the other part of size $n$, the two choices are independent, so their counts
multiply, and the sum adds over $k$.

The source omits the limits. Read literally, $k$ runs over all integers with
the convention $C(a,b)=0$ when $b<0$ or $b>a$, so only $\max(0,r-n)\le
k\le\min(m,r)$ contributes. The identity requires $m$, $n$ and $r$ to be
non-negative integers in this reading; the algebraic version below extends it.

### The meaning

Two pictures are useful. The first is a split census: a selection has a
profile, meaning how many items it takes from each pool, and the identity sums
over profiles. The second is algebraic and travels further. $C(m,k)$ is the
coefficient of $x^k$ in $(1+x)^m$, so the right-hand side is the coefficient
of $x^r$ in $(1+x)^m(1+x)^n$, which is $(1+x)^{m+n}$. Comparing coefficients
gives the identity without counting anything.

The second picture explains the word convolution. Multiplying two series
replaces the product of their coefficients by a sum over the ways of splitting
the index. This identity is the case where both series are powers of the same
binomial, which is why the answer collapses to a single coefficient.

### The symbols

$m$ and $n$ are the sizes of the two pools, and $r$ is the size of the
selection. $k$ is the summation index, the number of items taken from the
first pool; it is a bound variable, so renaming it changes nothing. $C(a,b)$
is the binomial coefficient $a!/(b!\,(a-b)!)$, defined as zero outside $0\le
b\le a$, and $\Sigma$ denotes a finite sum whose limits are supplied by that
convention.

In the general form the two upper parameters may be complex, and the binomial
coefficient is then defined by a ratio of gamma functions. The counting
interpretation is lost in that extension, but the identity is not.

### The discovery

The name is a convenience rather than a record. Alexandre-Théophile
Vandermonde’s 1772 memoir is where the nineteenth century found the identity,
and his name attached to it. The convolution itself is older, and many
references call it the Chu–Vandermonde identity after Zhu Shijie’s Siyuan
yujian of 1303, where the corresponding array appears. Both attributions
describe a transmission rather than a moment of discovery.

An identity of this kind is not discovered once, because it can be proved in
several ways and written in several notations; it becomes visible whenever
someone multiplies two expansions of a binomial and compares coefficients. The
eponym records which table a later reader happened to be using.

### The insight

The mechanism is that a product of polynomials convolves its coefficient
sequences. The coefficient of $x^k$ in $(1+x)^m$ records a choice of $k$ items
from the first pool, and the coefficient of $x^{r-k}$ in $(1+x)^n$ records a
choice of $r-k$ from the second. Their product records a pair of choices, and
summing over $k$ collects every pair whose sizes total $r$. Since the product
is $(1+x)^{m+n}$, the coefficient of $x^r$ is $C(m+n,r)$.

Once the identity is seen as coefficient comparison, extensions follow. The
exponents need not be integers, since the binomial series $(1+x)^{\alpha}$ is
defined by its coefficients and the same convolution holds wherever it
converges. And the identity becomes the model for the convolution theorem: a
product of generating functions adds the indices.

### The demonstration

Take $m=5$, $n=4$ and $r=3$. The four contributing terms are $C(5,0)C(4,3)=4$,
$C(5,1)C(4,2)=30$, $C(5,2)C(4,1)=40$ and $C(5,3)C(4,0)=10$.

$$
4+30+40+10=84=C(9,3).
$$

Terms outside the range vanish by the convention: $k=4$ would need $C(4,-1)$,
and $k=-1$ would need $C(5,-1)$, both zero. The same sum appears as the
coefficient of $x^3$ in $(1+x)^5(1+x)^4=(1+x)^9$, where the right-hand side
gives $C(9,3)=84$ directly.

The boundary values test the convention rather than the arithmetic. At $r=0$
the sum has one non-zero term, $C(5,0)C(4,0)=1$, matching $C(9,0)$. At $r=9$
the only term is $C(5,5)C(4,4)=1$, matching $C(9,9)$. At $r=10$ every term
vanishes, and $C(9,10)=0$.

Setting $m=1$ gives $C(n+1,r)=C(n,r)+C(n,r-1)$, which is Pascal’s rule for
building the triangle. The triangle’s additive rule is the smallest case of
the convolution, not a separate fact about binomial coefficients.

A case small enough to list tests the same arithmetic. With $m=n=2$ and $r=2$
the sum is $1+4+1=6$, and a four-element set has six two-element subsets.

### The significance

In probability the identity is what makes the hypergeometric distribution a
distribution. If a population of $m$ marked and $n$ unmarked items is sampled
$r$ at a time, the probability of exactly $k$ marked items is
$C(m,k)C(n,r-k)/C(m+n,r)$, and the identity is precisely the statement that
these probabilities sum to 1. Sampling without replacement and Fisher’s exact
test rest on that normalisation.

In algebra the same convolution gives the addition formula for binomial
series, which is how the identity survives where the committee story fails. In
the theory of generating functions it is the prototype: the coefficient
sequence of a product is the convolution of the coefficient sequences, which
is why multiplying generating functions is the standard way to combine
independent choices.

### The connections

**[012](#w012)** is the theorem that produces the coefficients, since the
binomial theorem identifies $C(m,k)$ as the coefficient of $x^k$ in $(1+x)^m$,
and the identity is what comparing coefficients in a product looks like.
**[013](#w013)** contains the smallest case: putting $m=1$ reduces the
convolution to Pascal’s rule, so the triangle’s construction is this identity
with one factor of degree one. **[022](#w022)** develops the general principle
that a product of generating functions convolves coefficients, of which this
identity is the cleanest example.

### The reflection

The identity is usually stated as a fact about choosing subsets, and that
reading is the least general one. Read as coefficient comparison, it is a
statement about multiplication, and it holds wherever the binomial coefficient
can be defined: for negative exponents, for real exponents, for complex ones.
The committee is an illustration of the algebra rather than its foundation.
