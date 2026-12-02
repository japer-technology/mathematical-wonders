---
id: '012'
slug: binomial-theorem
title: Binomial theorem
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
  latex: (x+y)^{n} = \sum C(n,k)x^{n-k}y^{k}
  source: (x+y)ⁿ = Σ C(n,k)x^{n-k}yᵏ
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: x, y
    meaning: the two terms of the binomial, treated as commuting numbers, indeterminates or ring elements
    status: unverified
  - symbol: n
    meaning: the exponent, a non-negative integer equal to the number of factors
    status: unverified
  - symbol: k
    meaning: the index of summation, equal to the exponent of y in each term
    status: unverified
  - symbol: C(n,k)
    meaning: the binomial coefficient, the number of k-element subsets of an n-element set
    status: unverified
  - symbol: Σ
    meaning: summation over the integer index k from 0 to n
    status: unverified
connection: "a power of a sum ↔ a count of subsets"
payoff: "The generalisation to fractional exponents that lets one series compute square roots and define the binomial distribution"
connections:
  - '022'
  - '149'
sources: []
status: editorial-review
accessibility:
  spoken: x plus y, all raised to the power n, equals the sum over k from zero to n of C of n and k, times x to the power n minus k, times y to the power k.
  equations:
    - alt: x plus y to the fifth power equals x to the fifth, plus five x to the fourth times y, plus ten x cubed times y squared, plus ten x squared times y cubed, plus five x times y to the fourth, plus y to the fifth.
      note: the expansion used in the demonstration
    - alt: One times thirty-two, plus five times sixteen times three, plus ten times eight times nine, plus ten times four times twenty-seven, plus five times two times eighty-one, plus one times two hundred and forty-three, equals three thousand one hundred and twenty-five, which is five to the fifth power.
      note: numerical check with x equal to two and y equal to three
  status: auto
editorial:
  imported: false
  word_count: 1141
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
    - the priority relations among the medieval Chinese, Persian and Arabic accounts of the coefficients await a check against the recorded works
    - the combinatorial proof was checked during this review and is sound; its basis pascal1665 remains marked details-unchecked in the bibliography
    - claims c1–c4 now carry basis pascal1665 and c5 carries bernoulli1713; the Chinese triangle of the same era remains unsourced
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

Multiply five copies of $(x+y)$ together and collect the terms. The coefficient
of $x^{3}y^{2}$ comes out as $10$, and the multiplication itself gives no hint
of where that number came from. It came from counting: of the five factors,
two must supply a $y$, and there are ten ways to choose which two. The
binomial theorem says that this is not a coincidence of small powers. In every
expansion of $(x+y)^{n}$, each coefficient counts a class of choices, so a
statement about algebra is also a statement about subsets.

### The expression

Read from left to right, the display asserts that the expanded form of
$(x+y)^{n}$ has exactly the coefficients shown. It holds for every non-negative
integer $n$ and every pair of commuting quantities $x$ and $y$, and more
generally in any commutative ring. The sum runs over the integer index $k$ from
$0$ to $n$, and $C(n,k)$ is the binomial coefficient $n!/(k!(n-k)!)$, with
$0!=1$. Outside the range $0\le k\le n$ the coefficient is taken to be $0$, a
convention that lets the formula be written without case distinctions. Read
from right to left, it can serve as a definition of the coefficients. The
commutativity hypothesis is not decoration: for matrices the identity fails,
because $xy$ and $yx$ need not be equal.

### The meaning

Expanding a power means multiplying $n$ copies of the same binomial and
collecting like terms. Each copy contributes either $x$ or $y$, so every term
in the product is a word of length $n$ in two letters. Words with the same
number of $y$'s collapse into one term. What remains is a count of words, and a
word with $k$ copies of $y$ is determined by choosing which $k$ positions hold
it. The formula is a census of binary choices, written in the language of
powers. The addition rule behind Pascal’s triangle is what that census looks
like when it is organised row by row.

### The symbols

$x$ and $y$ are the two terms of the binomial. They may be numbers,
indeterminates, or elements of a commutative ring. $n$ is the exponent
and counts the factors. $k$ is the exponent of $y$ in a term and runs through
the integers from $0$ to $n$. $C(n,k)$ is the binomial coefficient, the number
of $k$-element subsets of an $n$-element set; the notation is a convenience,
and the source string uses it in place of the two-line bracket. $\Sigma$ marks
a sum over the stated range. Two conventions do quiet work: $0!=1$, and
$C(n,k)=0$ when $k$ lies outside the range.

### The discovery

Binomial coefficients were tabulated long before anyone wrote the expansion
with a summation sign. Al-Karaji, working in Baghdad in the early eleventh
century, described the numbers and their addition rule, and Chinese sources of
the same era arranged them in the triangle that now carries Pascal’s name.
Pascal’s treatise on that triangle was written in 1654 and published after his
death. Newton, in the 1660s, extended the expansion to fractional and negative
exponents, which turned a finite identity into an infinite series and made it a
tool of calculus. The priority relations among the medieval sources remain
contested; the publication dates were checked against the recorded works on
2026-11-27.

### The insight

The mechanism is distributivity, read slowly. When $n$ factors are multiplied
out, no term is created or destroyed: every selection of one letter from each
factor appears exactly once. Collecting like terms does not change the total;
it groups the selections by how many $y$'s they contain. So the coefficient of
$x^{n-k}y^{k}$ is the number of ways to choose the $k$ factors that supply $y$.
That is the number of $k$-element subsets of an $n$-element set, which is
$C(n,k)$ by definition. Nothing else is needed. The algebraic identity and the
counting statement are one sentence in two vocabularies, and either can be
proved first.

### The demonstration

Take $n=5$. Multiplying out gives

$$
(x+y)^{5}=x^{5}+5x^{4}y+10x^{3}y^{2}+10x^{2}y^{3}+5xy^{4}+y^{5},
$$

and the coefficients are $C(5,0)$ through $C(5,5)$, namely $1,5,10,10,5,1$.
The middle coefficient is the informative one: there are $C(5,2)=10$ ways to
choose which two of the five factors contribute $y$, and the term $x^{3}y^{2}$
collects exactly those ten products.

Substituting $x=2$ and $y=3$ tests the expansion numerically:

$$
1\cdot32+5\cdot16\cdot3+10\cdot8\cdot9+10\cdot4\cdot27+5\cdot2\cdot81+1\cdot243=3125=5^{5}.
$$

The six terms add to $32+240+720+1080+810+243$, which is $3125$, and the left
side is $(2+3)^{5}$.

Two specialisations expose the counting content. Setting $x=y=1$ gives
$\sum C(n,k)=2^{n}$, the number of subsets of an $n$-element set; for $n=5$
both sides are $32$. Setting $x=1$ and $y=-1$ gives
$\sum(-1)^{k}C(n,k)=0$ for $n\ge1$, so a non-empty finite set has equally many
subsets of even and odd size. Neither specialisation proves the theorem; each
is a consequence that can be checked independently. The second fails at $n=0$,
where the empty set has one subset and the alternating sum is $1$.

The proof is the counting argument of the previous section, compressed into a
sentence: the coefficient of $x^{n-k}y^{k}$ is the number of selections of $k$
factors, and that number is $C(n,k)$ by the definition of the coefficient. An
induction on $n$ using the addition rule gives the same result. The counting
argument is shorter because it does not need the rule, only the definition.

### The significance

The identity is where elementary algebra becomes a counting tool. It gives the
binomial distribution: if a coin with probability $p$ of heads is tossed $n$
times, the probability of exactly $k$ heads is $C(n,k)p^{k}(1-p)^{n-k}$, and
the theorem evaluated at $x=p$ and $y=1-p$ shows that these probabilities sum
to $1$. It also gives the leading terms in the expansion of $(x+h)^{n}$, which
is what makes the derivative of $x^{n}$ equal to $nx^{n-1}$. Newton’s
fractional version extends both uses: the series for $(1+x)^{1/2}$ computes
square roots, and the general binomial series is one of the standard power
series of calculus.

### The connections

Arranged as a triangle, the same coefficients obey an addition rule: each entry
is the sum of the two above it, with ones along the edges, so the whole table
can be built with additions alone, and the row sums are $2^{n}$. Multiplying two
expansions of this kind gives Vandermonde’s identity — the coefficients of
$(1+x)^{m}(1+x)^{n}$ are the convolutions of the two rows — and that identity is
what normalises the hypergeometric distribution in **[149](#w149)**.
**[022](#w022)** treats $(1+x)^{n}$ as the generating function of a row, so the
theorem becomes a rule for multiplying generating functions.

### The reflection

What the theorem establishes is an exact dictionary, not a resemblance. A power
of a sum can be computed by counting subsets, and a counting problem can be
solved by expanding a polynomial. The dictionary has a boundary: it is exact
for finite $n$, and Newton’s extension to infinite series needs convergence
arguments that the finite identity does not supply. Confusing the two is how
the binomial theorem gets credited with results that belong to analysis.
