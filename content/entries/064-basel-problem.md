---
id: '064'
slug: basel-problem
title: Basel problem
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
  latex: \sum _{n\ge 1} 1/n^{2} = \pi ^{2}/6
  source: Σ_{n≥1} 1/n² = π²/6
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: n
    meaning: a positive integer, the index of summation on the left-hand side
    status: unverified
  - symbol: 'Σ'
    meaning: the sum of the terms indexed by n, taken as the limit of partial sums
    status: unverified
  - symbol: π
    meaning: the ratio of a circle’s circumference to its diameter, approximately 3.14159
    status: unverified
  - symbol: p
    meaning: a prime number in the Euler product, running over 2, 3, 5, 7 and so on
    status: unverified
  - symbol: ζ(2)
    meaning: the Riemann zeta function evaluated at s equal to 2, which is the sum in the display
    status: unverified
  - symbol: N
    meaning: a cut-off in the partial sum, used to show how slowly the series converges
    status: unverified
connection: "a sum of reciprocals of squares ↔ the circle constant"
payoff: "The coefficient-comparison technique that finds circles hiding in an integer sum, the seed of analytic number theory"
connections:
  - '090'
  - '054'
  - '011'
sources: []
status: editorial-review
accessibility:
  spoken: The sum, over all positive integers n, of one divided by n squared equals pi squared divided by six.
  equations:
    - alt: The product over primes p of one minus one over p squared, all raised to the power minus one, equals pi squared over six.
      note: the Euler product reading of the same value
    - alt: Sine x divided by x equals the product over n at least one of one minus x squared divided by n squared pi squared, which equals one minus the sum over n at least one of one over n squared pi squared, all times x squared, plus terms of order x to the fourth.
      note: expanding the sine product to expose the coefficient of x squared
    - alt: Sine x divided by x equals one minus x squared over six, plus x to the fourth over one hundred and twenty, minus further terms.
      note: the Taylor series of sine x over x
  status: auto
editorial:
  imported: false
  word_count: 1244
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
    - the 1644 date for Mengoli's posing of the problem appears in secondary accounts, but his own publication is the Novae quadraturae arithmeticae of 1650; the 1644 source needs checking before publication (key mengoli1650, added 2026-11-27)
    - Euler's announcement of December 1735 and the 1740 publication are recorded in research/references.bib, as is the Bernoulli treatise, but the primary texts have not been consulted directly
    - the sine product is used without justifying the passage from a finite to an infinite product, which is the step Euler himself did not supply
    - the natural-density reading of the coprime claim is stated in the prose; the result is verified (Cesàro 1883; earlier as a density statement by Dirichlet 1849), and a bibliography entry (key cesaro1883 added 2026-11-27)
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

Add the reciprocals of the squares and something odd happens. The sum creeps
upward: $1$ after one term, $1.4636$ after five, $1.5498$ after ten, $1.6350$
after a hundred, and it never passes $1.65$. Its exact value is
$\pi^2/6=1.644934\ldots$, a number built from circles, produced by a sum over the
integers in which no circle appears.

The Basel problem is the question of why. The identity is exact rather than a
numerical coincidence, and any proof of it has to explain what a circle is doing
in a sum of reciprocals.

### The expression

The expression is an exact identity between an infinite series and a constant.
The series is the limit of its partial sums, and it converges because
$1/n^{2}$ is summable: the terms decay faster than the harmonic terms, and
comparison with $\int_1^\infty x^{-2}dx=1$ gives convergence, with the tail after
$N$ terms smaller than $1/N$.

The exponent two is the boundary case that works. With exponent one the harmonic
series diverges, so the identity sits exactly at the transition. $\pi^2/6$ is the
value at $2$ of the Riemann zeta function, written $\zeta(2)$; nothing in the
notation presupposes that value, and the identity is a theorem, not a definition.

### The meaning

Two readings matter. The first is analytic: the sum is the value at $x=1$ of the
power series $\sum x^{n}/n^{2}$, so the identity describes one function at one
point.

The second is arithmetic, and it is the surprising one. Euler’s product turns the
same sum into a product taken over the primes,

$$
\prod_{p}\Bigl(1-\frac{1}{p^2}\Bigr)^{-1}=\frac{\pi^2}{6}.
$$

Rearranged, $\prod_p p^2/(p^2-1)=\pi^2/6$: a product taken over the primes equals
a circle constant. The sum over all integers and the product over primes are the
same number, which is unique factorisation restated as an identity between an
infinite series and an infinite product.

### The symbols

$n$ is a positive integer, the index of summation; the sigma runs from $1$ to
infinity in the sense of a limit of partial sums. $\pi$ is the ratio of a
circle’s circumference to its diameter. $p$ is a prime in the Euler product,
which runs over $2,3,5,7,\ldots$. $\zeta(2)$ is the Riemann zeta function at
$s=2$, where $\zeta(s)=\sum n^{-s}$ converges for $s>1$. $N$ is the cut-off in a
partial sum. The front-matter table gives each symbol with this reading.

### The discovery

The problem was posed by Pietro Mengoli in 1644 and named for Basel, where the
Bernoulli brothers worked on it and failed; Jakob Bernoulli left it open in the
Ars Conjectandi, published posthumously in 1713. Euler, then in his twenties,
announced the value in 1735 and generalised it almost immediately.

His argument was not a proof by the standards of the next century. It treated
$\sin x/x$ as an infinite polynomial with known roots, factored it as one would
factor a polynomial, and read off the coefficient of $x^2$. The step from finite
to infinite products needs justification that Euler did not supply, and he was
criticised for it; he checked the value numerically against the series and
carried on. Proofs acceptable by modern standards came later, through Fourier
series and through the partial fractions of the cotangent.

### The insight

The insight is that a sum over all positive integers can appear as a coefficient
in a power series. If a function has a product representation whose factors are
indexed by those same integers, expanding the product collects the whole infinite
sum into a single coefficient.

For $\sin x/x$ the roots are the multiples of $\pi$, so the product is
$\prod_n(1-x^{2}/(n^{2}\pi^{2}))$, and expanding gives
$1-\bigl(\sum 1/(n^{2}\pi^{2})\bigr)x^{2}+\cdots$. Taylor’s series for the same
function gives $1-x^{2}/6+\cdots$. Two expansions of one function, one
coefficient, one equation.

### The demonstration

Compare coefficients. Expanding the product,

$$
\frac{\sin x}{x}=\prod_{n\ge1}\Bigl(1-\frac{x^2}{n^2\pi^2}\Bigr)
=1-\Bigl(\sum_{n\ge1}\frac{1}{n^2\pi^2}\Bigr)x^2+O(x^4),
$$

because the coefficient of $x^2$ in the product is minus the sum of the
individual $x^2$ coefficients. Taylor’s series for the same function is

$$
\frac{\sin x}{x}=1-\frac{x^2}{6}+\frac{x^4}{120}-\cdots,
$$

so $\sum 1/(n^{2}\pi^{2})=1/6$ and $\sum 1/n^{2}=\pi^{2}/6$.

The next coefficient does the same work again. Expanding to $x^{4}$ gives
$\sum_{m<n}1/(m^{2}n^{2}\pi^{4})=1/120$, and since
$(\sum 1/n^{2})^{2}=\sum 1/n^{4}+2\sum_{m<n}1/(m^{2}n^{2})$, the two coefficients
combine to give $\sum 1/n^{4}=\pi^{4}/90$. One comparison of coefficients
therefore settles two series at once.

The identity can be checked numerically, and the check also shows how slowly the
series converges. Partial sums give $1.549768$ at $N=10$, $1.634984$ at $N=100$,
$1.643935$ at $N=1000$ and $1.644834$ at $N=10^{4}$, against
$\pi^2/6=1.644934$. The error after $N$ terms is about $1/N$, so four more
digits cost ten thousand more terms.

The Euler product converges faster. Over primes up to $1000$ the product
$p^2/(p^2-1)$ is $1.6447252$; over primes up to $10^{5}$ it is $1.6449327$,
against $1.6449341$. Both routes approach the same number, one through all the
integers and one through the primes.

### The significance

$\zeta(2)$ opened the zeta function. Euler’s method extends to every even
argument: $\zeta(2k)$ is a rational multiple of $\pi^{2k}$, with the rational
number given by a Bernoulli number. The odd values behave differently, and
$\zeta(3)$ was not proved irrational until 1978.

The arithmetic reading has consequences of its own. Since
$\sum n^{-2}=\prod(1-p^{-2})^{-1}$, the probability that two integers chosen at
random are coprime is $1/\zeta(2)=6/\pi^2=0.607927$, in the sense of natural
density. That is a statement about primes derived from a statement about circles,
and it is the first instance of a pattern that runs through analytic number
theory.

### The connections

**[090](#w090)** is the Euler product that turns the series into a product over
primes, and the value at $s=2$ is the simplest case where that product has a
closed form. **[054](#w054)** supplies the second expansion in the coefficient
comparison: the Taylor series of $\sin x/x$ is where the $1/6$ comes from.
**[011](#w011)** marks the boundary, since the harmonic series diverges while the
squares converge, and the comparison test that separates them is what the Basel
series needs before its value can be asked for.

### The reflection

The identity is exact, and it is also a warning about numerical evidence. Ten
thousand terms give four correct decimal places; $\pi^2/6$ is not an
extrapolation from those terms but a theorem about two expansions of one
function. What Euler found was a way to make a sum over the integers appear as a
coefficient, and every later closed form for $\zeta(2k)$ is the same trick
applied to a product expansion.
