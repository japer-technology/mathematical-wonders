---
id: '093'
slug: riemann-hypothesis
title: Riemann hypothesis
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: mixed
  latex: '\text{Every nontrivial zero of }\zeta(s)\text{ has }\operatorname{Re}(s)=\frac{1}{2}'
  source: nontrivial zeros of ζ(s) have Re(s)=1/2
  confidence: high
  notes:
    - the source statement is preserved; the LaTeX makes its universal quantifier and the fraction explicit
symbols:
  - symbol: ζ(s)
    meaning: the Riemann zeta function, initially the sum of n to the power minus s over positive integers n, then analytically continued
    status: verified
  - symbol: s
    meaning: a complex variable, usually written as σ plus i t
    status: verified
  - symbol: Re(s)
    meaning: the real part of the complex number s
    status: verified
  - symbol: ρ
    meaning: a nontrivial zero of the zeta function when used in an explicit formula
    status: verified
  - symbol: n, p
    meaning: respectively a positive integer in the defining series and a prime in the Euler product
    status: verified
  - symbol: σ, t
    meaning: the real and imaginary coordinates when a zero is written as rho equals sigma plus i t
    status: verified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: verified
  - symbol: x
    meaning: a positive real parameter in the schematic explicit-formula terms
    status: verified
connection: "complex zeros ↔ the size of fluctuations in prime distribution"
payoff: "An exact statement of an unproved claim: nontrivial zeros on one line would cap the fluctuation of the primes"
connections:
  - '090'
  - '091'
  - '092'
sources:
  - riemann1859
  - hadamard1896
  - valleepoussin1896
status: editorial-review
accessibility:
  spoken: Every nontrivial zero of the Riemann zeta function zeta of s has real part one half.
  equations:
    - alt: zeta of s equals the sum over positive integers n of one divided by n to the power s, initially for complex s whose real part is greater than one.
      note: defines the starting series for the zeta function
    - alt: zeta of s equals the product over primes p of one minus p to the power minus s, all raised to the power minus one, when the real part of s is greater than one.
      note: Euler product relating the zeta function to primes
    - alt: x to the power rho equals x to the power sigma times e to the power i t log x, where rho equals sigma plus i t.
      note: separates the magnitude and oscillatory factors
    - alt: The magnitude of x to the power rho equals x to the power sigma.
      note: explains why a zero’s real part controls its contribution
  status: auto
editorial:
  imported: false
  word_count: 1008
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
    - checked in verification wave - the 1859 paper (Monatsberichte der Koeniglich Preussischen Akademie, November 1859) was consulted in transcription; it states the hypothesis (all roots of xi real), gives the trivial zeros at the negative even integers and locates the nontrivial zeros in the critical strip; the 1896 Hadamard and de la Vallee Poussin proofs of the prime number theorem, which did not use the hypothesis, were verified
    - the conditional error-bound claim has no recorded source in research/references.bib yet; a von Koch 1901 bibliography entry is proposed
    - an independent number-theory review is required for the explicit-formula discussion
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

Prime numbers look like interruptions. The gaps between them stretch and contract
without a simple repeating pattern, even though every whole number is assembled
from primes. The Riemann hypothesis says that this apparent disorder is controlled
by a hidden line in the complex plane. If every relevant zero of one analytic
function lies precisely on that line, then the irregularity of the primes is far
smaller than the worst cases otherwise permitted.

It remains a hypothesis. Numerical checks, however extensive, are evidence about
particular zeros. The statement concerns all of them. No proof or disproof is known,
so this entry gives a mathematical explanation of the claim, not a demonstration
that the claim is true.

### The expression

For complex numbers $s$ with real part greater than $1$, the zeta function begins
as a convergent series,

$$
\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s}.
$$

It can then be continued to almost the whole complex plane. Its “trivial” zeros
are the negative even integers. The nontrivial zeros lie in the critical strip
$0<\operatorname{Re}(s)<1$. The Riemann hypothesis asserts that every one of
those nontrivial zeros has real part exactly $1/2$. The vertical line
$\operatorname{Re}(s)=1/2$ is therefore called the critical line.

The word “every” carries the burden. Finding zeros on the line does not establish
the hypothesis unless there is also an argument that no zero can ever occur off it.

### The meaning

The complex plane separates a number into a horizontal coordinate, its real part,
and a vertical coordinate, its imaginary part. The hypothesis makes a rigid claim
about horizontal position while allowing infinitely many vertical positions. It does
not say that zeros are equally spaced or easy to predict. It says their wandering is
confined to one vertical track.

Why should zeros of a complex function concern primes? The answer begins with
Euler’s product:

$$
\zeta(s)=\prod_{p}\bigl(1-p^{-s}\bigr)^{-1}
\qquad\text{when }\operatorname{Re}(s)>1,
$$

where the product is over primes. Unique factorisation makes the product and series
the same function. Analytic information about that function can therefore be
translated into information about the counting of primes.

### The symbols

$\zeta(s)$ is the zeta function and $s$ is a complex input, often written as
$s=\sigma+it$. The notation $\operatorname{Re}(s)$ means the horizontal
coordinate $\sigma$. When an explicit formula sums over zeros, a zero is commonly
called $\rho$. The term “nontrivial” excludes the zeros at $-2,-4,-6,\ldots$;
it does not mean that the remaining zeros are easy or unimportant.

### The discovery

Bernhard Riemann
formulated the hypothesis in his 1859 paper on the number of primes. Later work
proved the prime number theorem without proving the hypothesis, and modern number
theory has established many conditional consequences from it. The wording of
Riemann’s original conjecture and the 1896 proofs of Hadamard and de la Vallée
Poussin were checked against the recorded works on 2026-11-27.

The survival of the question is itself instructive. The statement is elementary to
write once the zeta function is known, yet it lies beyond techniques that have
settled many nearby questions about primes.

### The insight

Prime counts can be expressed through a weighted counting function and then
related to the zeros of $\zeta(s)$. In a schematic explicit formula, the main term
is $x$ and the corrections involve quantities of the form $x^\rho/\rho$, one for
each nontrivial zero $\rho$. The omitted terms matter for a precise theorem, but
the mechanism is already visible: the farther right a zero lies, the larger its
contribution can be.

The functional equation pairs a nontrivial zero $\rho$ with $1-\rho$, and complex
conjugation pairs it with $\overline{\rho}$, the complex conjugate of $\rho$.
Together, these symmetries also give $1-\overline{\rho}$, the reflection of
$\rho$ across the critical line. Under the hypothesis, that reflected zero is
$\rho$ itself; the functional-equation partner $1-\rho$ can still be a distinct
conjugate zero.

### The demonstration

Write a nontrivial zero as $\rho=\sigma+it$. For positive $x$,

$$
x^\rho=x^{\sigma+it}=x^\sigma e^{it\log x}.
$$

The factor $e^{it\log x}$ has magnitude $1$, so

$$
\left|x^\rho\right|=x^\sigma.
$$

This calculation does not prove the Riemann hypothesis. It shows why the real part
of a zero governs its effect in an explicit formula. If every zero has
$\sigma=1/2$, each oscillatory term has the square-root scale $\sqrt{x}$ before
cancellation among many terms is considered. A zero farther to the right would
permit a larger fluctuation in the prime-counting error.

That is the bridge from a geometric line in the complex plane to a quantitative
claim about primes. The line is not an aesthetic convention; it is where the
possible error terms change scale.

### The significance

The hypothesis is a central organising conjecture because many statements across
number theory take a cleaner, sharper form when it is assumed. It would refine our
control of the error in prime-counting approximations, bound related arithmetic
functions, and settle many conditional estimates at once. It would not make primes
fall into a simple sequence. Their local gaps and patterns would remain irregular.

Its practical reputation is often overstated. Modern public-key cryptography does
not wait for a proof of the Riemann hypothesis, and a proof would not by itself
make factoring easy. The significance is mathematical: it locates the strongest
plausible regularity behind the global distribution of primes.

### The connections

**[090](#w090)** gives the Euler product, which turns prime factorisation into the
zeta function. **[091](#w091)** develops the functional equation responsible for
the symmetry around the critical line. **[092](#w092)** states the prime number
theorem, the average law whose remaining error is where the hypothesis enters.

### The reflection

The Riemann hypothesis asks for discipline rather than a formula for the next
prime. It says that every deviation from the average is governed by oscillations of
one constrained size. The primes remain unpredictable one by one, but the
hypothesis proposes a precise limit on how wild their collective deviation can be.
