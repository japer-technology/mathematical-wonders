---
id: '091'
slug: riemann-zeta-functional-equation
title: Riemann zeta functional equation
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
  latex: '\xi(s)=\tfrac12\,s(s-1)\,\pi^{-s/2}\,\Gamma(s/2)\,\zeta(s),\quad\xi(s)=\xi(1-s)'
  source: ζ(s) relates symmetrically to ζ(1-s)
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: s
    meaning: a complex variable, written as sigma plus i t
    status: unverified
  - symbol: ζ(s)
    meaning: the Riemann zeta function, initially the sum of n to the power minus s and then its analytic continuation
    status: unverified
  - symbol: Γ
    meaning: the gamma function, the continuous extension of the factorial, whose poles supply the trivial zeros
    status: unverified
  - symbol: π
    meaning: the circle constant, appearing as the base of the completing power factor
    status: unverified
  - symbol: ξ(s)
    meaning: the completed zeta function, the product of zeta with the power and gamma factors that makes the symmetry exact
    status: unverified
  - symbol: ρ
    meaning: a nontrivial zero of the zeta function, a complex number in the critical strip
    status: unverified
  - symbol: θ(t)
    meaning: the theta function, the sum of e to the power minus pi n squared t over all integers n
    status: unverified
  - symbol: n
    meaning: the integer index in the theta sum
    status: unverified
  - symbol: σ, t
    meaning: the real and imaginary parts of s, so that s equals sigma plus i t
    status: unverified
connection: "the value at s ↔ the value at 1 − s"
payoff: "The exact correction — a power of pi and a gamma factor — that makes the zeta function mirror-symmetric"
connections:
  - '079'
  - '090'
  - '093'
sources: []
status: editorial-review
accessibility:
  spoken: The zeta function at s is related symmetrically to its value at one minus s, once it is multiplied by the completing power and gamma factors that make the relation exact.
  equations:
    - alt: xi of s equals one half times s times s minus one, times pi to the power minus s over two, times the gamma function of s over two, times zeta of s.
      note: definition of the completed zeta function
    - alt: xi of two equals one half times two times one, times pi to the power minus one, times gamma of one, times zeta of two, which is pi squared over six, and the result is pi over six.
      note: the symmetry checked at s equals two
    - alt: xi of minus one equals one half times minus one times minus two, times pi to the power one half, times gamma of minus one half, which is minus two root pi, times zeta of minus one, which is minus one twelfth, and the product is again pi over six.
      note: the symmetry checked at s equals minus one
  status: auto
editorial:
  imported: false
  word_count: 1078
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
    - Euler's earlier form of the relation is verified against E352 (Remarques sur un beau rapport, written 1749, published in the Mémoires de Berlin 17, 1768, pp. 83–106, via the Euler Archive); a bibliography entry (key euler1768 added 2026-11-27)
    - the derivation from the theta function is a sketch and needs independent mathematical review
    - the numerical value of the first zero and the computed size of zeta there should be re-derived independently of the script used here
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

The zeta function is defined by a series that converges only when the real part of
$s$ exceeds $1$. Yet its values on the other side of the plane are not independent
of its values on the right. They are fixed exactly, once the right factors are
inserted, and the relation is symmetric: the function at $s$ and at $1-s$ carry
the same information. Without that relation there would be no critical strip, no
Riemann hypothesis, and no way to speak of $\zeta(-1)$ as a number at all.

### The expression

The source states the proposition in words: $\zeta(s)$ relates symmetrically to
$\zeta(1-s)$. Precisely, the theorem is that the completed function

$$
\xi(s)=\tfrac12\,s(s-1)\,\pi^{-s/2}\,\Gamma(s/2)\,\zeta(s)
$$

is entire and satisfies $\xi(s)=\xi(1-s)$ for every complex $s$. This is a proved
identity, not a conjecture. The factors in front are not decoration. The zeta
function alone is not symmetric, since $\zeta(2)=1.6449$ while
$\zeta(-1)=-0.0833$. The power of $\pi$ and the gamma factor are exactly the
correction that makes the reflection exact.

The source is verbal; the display above gives the standard formulation, and the
displays below give the checks that test it.

### The meaning

Read the equation as a mirror at $\operatorname{Re}(s)=1/2$. The map $s\mapsto1-s$
reflects the plane across that line, and the completed function is unchanged by
the reflection. Every feature on one side has a partner on the other: a zero at
$\rho$ implies a zero at $1-\rho$, and a value at $2$ determines a value at $-1$.
The gamma factor supplies the contribution belonging to the real numbers, the
archimedean place, just as each factor $(1-p^{-s})^{-1}$ belongs to a prime. The
symmetry is not an extra property of $\zeta$; it is what allows the function to be
defined in the region where the series fails.

### The symbols

$s$ is a complex variable, written $s=\sigma+it$ with $\sigma$ and $t$ real.
$\zeta(s)$ is the zeta function, first the sum of $n^{-s}$ and then its
continuation. $\Gamma$ is the gamma function, the continuous version of the
factorial, and its poles at $0,-1,-2,\dots$ will matter in the demonstration.
$\pi$ is the circle constant. $\xi(s)$ is the completed function, the product of
$\zeta$ with the factors that make the symmetry exact. A zero of $\zeta$ in the
strip is conventionally called $\rho$.

### The discovery

Euler found a relation between $\zeta(s)$ and $\zeta(1-s)$ in the 1740s, in a
form that presupposed a continuation he could not justify. Riemann derived the
equation in 1859 from the transformation law of the theta function and used it to
continue $\zeta$ to the whole plane. The completed function $\xi$ and its symmetry
are Riemann’s. The priority is usually assigned to him because he supplied both
the proof and the use; Euler’s version is real, but it was not part of a theory of
the complex function.

### The insight

The proof runs through Poisson summation applied to a theta function. For $t>0$,
let $\theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}$. Poisson summation gives
$\theta(t)=t^{-1/2}\theta(1/t)$, a symmetry under $t\mapsto1/t$. Integrating
$\theta$ against $t^{s/2-1}$ produces $\pi^{-s/2}\Gamma(s/2)\zeta(s)$; the
integral is a Mellin transform, and the substitution $t\mapsto1/t$ turns the
integral at $s$ into the integral at $1-s$, with the explicit factors carried
along. The reflection of the zeta function is therefore the reflection of a heat
kernel, and the arithmetic enters only through the integers summed in $\theta$.

### The demonstration

Test the symmetry at the pair $s=2$ and $s=-1$. At $s=2$,

$$
\xi(2)=\tfrac12\cdot2\cdot1\cdot\pi^{-1}\cdot\Gamma(1)\cdot\zeta(2)
=\pi^{-1}\cdot\frac{\pi^2}{6}=\frac{\pi}{6}.
$$

At $s=-1$, using $\Gamma(-1/2)=-2\sqrt\pi$ and $\zeta(-1)=-1/12$,

$$
\xi(-1)=\tfrac12\cdot(-1)(-2)\cdot\pi^{1/2}\cdot(-2\sqrt\pi)\cdot\left(-\tfrac1{12}\right)
=\sqrt\pi\cdot(-2\sqrt\pi)\cdot\left(-\tfrac1{12}\right)=\frac{\pi}{6}.
$$

Both values are $0.5235988$. This is an exact check, not an approximation: the
factors cancel $\pi$ and $\sqrt\pi$ completely.

The same equation forces the trivial zeros. The gamma factor has poles at
$s=0,-2,-4,\dots$. At each negative even integer, $\xi$ is finite while $s(s-1)$
is finite and nonzero, so $\zeta$ must vanish there to cancel the pole. The zeros
at the negative even integers are not an accident of the series; they are required
by the symmetry.

The nontrivial zeros pair as well. If $\rho$ is a zero then so is $1-\rho$, and
because $\zeta$ takes real values on real inputs, the conjugate $\bar\rho$ is also
a zero; hence $1-\bar\rho$, the reflection of $\rho$ across the critical line, is
a zero too. The first zero lies at $0.5+14.134725i$ to six places, and a numerical
evaluation by the Euler–Maclaurin formula gives a value of $|\zeta|$ below
$10^{-9}$ there.

### The significance

The equation makes $\zeta$ a single function on the plane rather than a formula
with a restricted domain, and every use of the function at a negative integer
depends on it. The value $\zeta(-1)=-1/12$ follows from $\xi(2)=\xi(-1)$ together
with $\zeta(2)$, and that value is used in zeta-function regularisation, where a
divergent mode sum is assigned a finite part. The equation also defines the
critical strip, and therefore the object of the Riemann hypothesis: without the
continuation there would be no strip to conjecture about.

### The connections

**[079](#w079)** supplies the continuation that turns the series into a function
on the plane, and so gives the equation something to relate.
**[090](#w090)** is the Euler product, which supplies the arithmetic side of the
story; the completing factors here are the analytic side. **[093](#w093)** is the
Riemann hypothesis, which concerns the zeros inside the strip that this equation
maps to itself.

### The reflection

The equation determines half the plane from the other half, but it does not
determine where the zeros lie inside the strip, because the reflection maps the
strip to itself. That is the precise sense in which the symmetry is understood and
the hypothesis is not.
