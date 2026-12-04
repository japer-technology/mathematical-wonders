---
id: '022'
slug: generating-functions
title: Generating functions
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
  latex: A(x)=\sum a_{n}x^{n}
  source: A(x)=Σ aₙxⁿ
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: A(x)
    meaning: the generating function of the sequence, a formal power series in x
    status: unverified
  - symbol: a_n
    meaning: the nth term of the sequence, which is the coefficient of x to the power n
    status: unverified
  - symbol: x
    meaning: an indeterminate, or a complex variable when convergence is being discussed
    status: unverified
  - symbol: n
    meaning: the index, a non-negative integer, and also the size being counted
    status: unverified
  - symbol: k
    meaning: a summation index, or the size of one part in a combinatorial product
    status: unverified
  - symbol: "[x^n]"
    meaning: the coefficient extraction operator, applied to a series to return a sub n
    status: unverified
connection: "a sequence of counts ↔ one algebraic object"
payoff: "The dictionary from combinatorial constructions to algebraic equations, and the singularity analysis that yields asymptotic counts"
connections:
  - '012'
  - '021'
  - '024'
sources: []
status: editorial-review
accessibility:
  spoken: A of x equals the sum of a sub n times x to the power n, over all non-negative integers n.
  equations:
    - alt: The product of the series with coefficients a sub n and the series with coefficients b sub n equals the series whose coefficient of x to the power n is the sum of a sub k times b sub n minus k over k from zero to n.
      note: multiplication of series is convolution of their coefficient sequences
  status: auto
editorial:
  imported: false
  word_count: 1061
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
    - the Euler 1748 and Laplace 1812 attributions are checked against the recorded works; the Flajolet–Sedgewick 2009 book remains outside the bibliography (now recorded in the bibliography as flajolet2009)
    - p of 100 equal to 190569292 was verified by direct computation and the asymptotic estimate is within five per cent; a citable table source remains outside the bibliography (now recorded in the bibliography as hardyaramanujan1918)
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

Counting problems often produce sequences with no obvious formula. The number of ways to
write $100$ as a sum of positive integers is $190{,}569{,}292$, and the number for $101$ is
not obtained from it by any elementary step. Yet both numbers sit as coefficients of one
power series, and manipulating that series answers questions no direct enumeration could
reach.

The device is to stop treating a sequence as a list and start treating it as the
coefficients of a polynomial with infinitely many terms. Once that translation is made,
adding sequences becomes adding series, and combining independent choices becomes
multiplying them. The exponent records size, so the algebra of series mirrors the
combinatorics of counting.

### The expression

The display defines a formal power series from a sequence. $A(x)$ is not a function to be
evaluated at a number, in the strict reading; it is a bookkeeping object whose coefficient
of $x^n$ is $a_n$. The sum is formal, and convergence is not required.

Two readings are available and both are useful. In the analytic reading, $x$ is a real or
complex variable, the series has a radius of convergence, and the behaviour of $A$ near its
singularities determines the growth of $a_n$. In the formal reading, $x$ is an
indeterminate and no question of convergence arises; this is the reading that applies over
finite fields and to sequences that grow too fast for any radius of convergence.

A variant is often needed. The exponential generating function divides $a_n$ by $n!$, the
right choice when the objects counted are labelled; the ordinary series is right for
unlabelled objects.

### The meaning

The exponent is a label, not a magnitude. Writing $a_nx^n$ stores the index $n$ in the
power of $x$, so that powers add when series multiply and the indices therefore add.
Multiplication of series is convolution of sequences:

$$
\left(\sum a_nx^n\right)\left(\sum b_nx^n\right)=\sum_n\left(\sum_{k=0}^{n}a_kb_{n-k}\right)x^n.
$$

That identity is the engine of the method. If $a_k$ counts ways to build one part of size
$k$ and $b_{n-k}$ counts ways to build the rest, the product counts ways to build the whole,
because every split of $n$ into $k$ and $n-k$ is considered once. Independent choices become
multiplication, and the exponent does the arithmetic of sizes.

### The symbols

$A(x)$ is the generating function, $x$ the indeterminate, and $a_n$ the coefficient of
$x^n$, which is the $n$th term of the sequence. The notation $[x^n]A(x)$ means that
coefficient, and it is used to state answers. $k$ is a summation index, or the size of a
part in a combinatorial product. The factor $n!$ appears only in the exponential variant.
The sequence is indexed from $n=0$ unless stated otherwise, so the constant term is $a_0$.

### The discovery

Euler used the device systematically in the Introductio of 1748, where the partition
generating function $\prod_{k\ge1}(1-x^k)^{-1}$ appears as a tool for proving identities
about partitions. The name is Laplace’s, from the Théorie analytique des probabilités of
1812, where generating functions organise sums of independent random variables.

**These dates were checked against the recorded works on 2026-11-27**, and so
was the claim about the naming. The
twentieth century added the formal theory and the asymptotic machinery; Flajolet and
Sedgewick’s analytic combinatorics, published as a book in 2009, turned the correspondence
between combinatorial constructions and series operations into a systematic method rather
than a collection of individual techniques.

### The insight

The method works because size is additive and independence is multiplicative. A
combinatorial construction that assembles an object from independent parts translates into
an algebraic equation for the generating function, and the equation can be solved even when
the counting problem cannot.

Three entries in the dictionary carry most of the weight. A sequence of parts, each of any
allowed size, gives $1/(1-S(x))$, where $S(x)$ counts the allowed parts. An unordered
collection gives $\prod(1-x^k)^{-1}$ over the allowed sizes, Euler’s partition product. A
structure that splits into a left and a right part of the same kind gives
$C(x)=1+xC(x)^2$, the Catalan equation, whose solution is $C(x)=(1-\sqrt{1-4x})/(2x)$.

None of these translations is an approximation. Each is an identity between formal series,
and the coefficient of $x^n$ on both sides counts the same objects.

### The demonstration

Start with the simplest case. The series $1/(1-x)=1+x+x^2+\cdots$ has every coefficient
equal to $1$. Cubing it counts triples: the coefficient of $x^4$ in $(1-x)^{-3}$ is the
number of triples of non-negative integers with sum $4$, which is $\binom{6}{2}=15$. Direct
enumeration confirms $15$ triples, from $(4,0,0)$ through $(0,0,4)$. The multiplication did
the counting.

The Fibonacci numbers show how a recurrence becomes an equation. Let $F(x)=\sum F_nx^n$ with
$F_0=0$ and $F_1=1$. Multiplying $F_n=F_{n-1}+F_{n-2}$ by $x^n$ and summing over $n\ge2$
gives $F(x)-x=xF(x)+x^2F(x)$, so $F(x)=x/(1-x-x^2)$. Expanding the denominator as a
geometric series and collecting terms produces $0,1,1,2,3,5,8,13,21$, the Fibonacci
sequence.

Partitions show the method reaching a number that enumeration cannot. The product
$\prod_{k\ge1}(1-x^k)^{-1}$ expands to $\sum p(n)x^n$, where $p(n)$ counts the partitions of
$n$. The first values are $p(4)=5$ and $p(5)=7$; at $n=100$ the coefficient is
$190{,}569{,}292$. The series does exactly what the definition says — choosing how many
parts of each size to take — and extracting one coefficient is a finite computation even
though the product is infinite.

### The significance

The first consequence is asymptotic. Singularities of $A(x)$ control the growth of $a_n$,
and for partitions the analysis gives $p(n)\sim e^{\pi\sqrt{2n/3}}/(4n\sqrt3)$. At $n=100$
this estimate is about $1.99\times10^{8}$ against the true $1.91\times10^{8}$, within five
per cent, and the relative error tends to zero. A counting problem with no formula has an
excellent formula after all, in the limit.

The second is algorithmic. Multiplying two polynomials is convolution, so fast polynomial
multiplication is the same problem as fast series arithmetic; the fast Fourier transform
makes both run in $O(n\log n)$ and underlies fast algorithms for division, composition and
coefficient extraction.

The third is structural. Probability generating functions turn sums of independent
variables into products, which is why the distribution of a sum is the convolution of
distributions. In statistical mechanics the partition function is a generating function in
disguise, with energy in the role of the exponent; the same algebra computes averages and
fluctuations.

### The connections

**[012](#w012)** is the binomial theorem, the simplest generating-function identity:
$(1+x)^n=\sum\binom{n}{k}x^k$ records the counts of subsets by size. **[021](#w021)**
supplies recurrences, which generating functions convert into algebraic equations; the
Fibonacci series above is the standard example. **[024](#w024)** is the Catalan equation
$C=1+xC^2$, where a generating function is solved rather than merely written down.

### The reflection

A generating function does not make a hard count easy automatically; it changes the
question. Instead of asking how many objects of size $n$ exist, it asks for one algebraic
object that contains all the answers, and then uses algebra to extract them. The method’s
power and its limit are the same fact: it sees only what the size-additive structure
records. Counting problems whose structure is not additive in that way need a different
device.
