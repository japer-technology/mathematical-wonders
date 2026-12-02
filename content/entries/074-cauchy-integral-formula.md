---
id: '074'
slug: cauchy-integral-formula
title: Cauchy integral formula
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
  - complex-numbers
  - analysis
expression:
  kind: math
  latex: f(a)=1/(2\pi i) \oint f(z)/(z-a) dz
  source: f(a)=1/(2πi) ∮ f(z)/(z-a) dz
  confidence: medium
  notes:
    - 'left in math mode as variables: dz'
symbols:
  - symbol: f
    meaning: a function analytic on and inside the contour
    status: unverified
  - symbol: a
    meaning: the interior point whose value the formula recovers
    status: unverified
  - symbol: z
    meaning: the complex variable of integration, running around the contour
    status: unverified
  - symbol: γ
    meaning: a simple closed contour, traversed anticlockwise, that encloses the point a
    status: unverified
  - symbol: dz
    meaning: the complex differential dx plus i dy
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
  - symbol: π
    meaning: the ratio of a circle’s circumference to its diameter
    status: unverified
  - symbol: n
    meaning: the order of the derivative in Cauchy’s differentiation formula
    status: unverified
connection: "values on a boundary circle ↔ the value at its centre"
payoff: "The boundary-to-interior principle: average values on a circle determine an analytic function everywhere inside"
connections:
  - '073'
  - '075'
  - '054'
sources:
  - cauchy1831
status: editorial-review
accessibility:
  spoken: f of a equals one divided by two pi i, all multiplied by the integral around the contour of f of z divided by z minus a, with respect to z.
  equations:
    - alt: z squared plus one, divided by z minus one, equals z plus one plus two divided by z minus one.
      note: partial fractions used to check the worked example
    - alt: The nth derivative of f at a equals n factorial divided by two pi i, times the contour integral of f of z divided by z minus a to the power n plus one.
      note: Cauchy’s differentiation formula, obtained by differentiating under the integral
  status: auto
editorial:
  imported: false
  word_count: 1087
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
    - the Taylor expansion is described rather than derived term by term
    - the differentiation-under-the-integral step needs a formal justification that the entry only sketches
    - the history of the mean value reading remains unchecked; the reading is a direct corollary of the 1831 formula, but who first drew it out is not established
    - the maximum modulus principle claim has no source recorded yet and its attribution needs a check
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

A circle drawn around a point carries enough information to fix the value at that
point. For a real continuous function this is false in the plainest way: knowing
the temperature around the rim of a cup says nothing about the temperature at
the centre. For an analytic function it is true, and the formula that makes it
true is an average with equal weights. The value at the centre is the mean of
the boundary values. That one fact forces a whole family of consequences, among
them that an analytic function cannot have a maximum of its modulus in the
interior of its domain unless it is constant.

### The expression

The display is an identity expressing $f(a)$ as an integral over a contour that
surrounds $a$. It is a representation formula: the right-hand side is built from
values of $f$ on the boundary and from the kernel $1/(z-a)$, which depends on
position rather than on $f$.

The conditions are exact. The function must be analytic on and inside a simple
closed contour $\gamma$, the point $a$ must lie inside $\gamma$, and $\gamma$
must be traversed anticlockwise. If $f$ has a singularity inside, the formula
fails; if $a$ lies outside, the integrand is analytic throughout the interior
and the integral is zero by the previous theorem. The formula is therefore a
statement about what happens when the one point where the integrand misbehaves
is enclosed.

### The meaning

Set $z=a+re^{i\theta}$ on a circle of radius $r$ centred at $a$. Then
$dz/(z-a)=i\,d\theta$, and the formula becomes
$f(a)=\frac{1}{2\pi}\int_0^{2\pi}f(a+re^{i\theta})\,d\theta$: the value at the
centre is the average of the values on the circle. The average is over the
circle, not over the disk, and it holds at every radius small enough to fit
inside the domain.

Averaging is incompatible with a strict interior maximum. If $f(a)$ were larger
in modulus than every nearby value, it could not equal their average. Hence the
maximum modulus principle, the standard first consequence of this formula and
the reason analytic functions are so tightly constrained.

### The symbols

$f$ is analytic on and inside $\gamma$; $a$ is the point whose value is being
recovered; $z$ is the variable of integration. $i$ is the imaginary unit and
$\pi$ the circle constant, so $2\pi i$ is the circumference of the unit circle
multiplied by $i$, the factor that appears whenever a contour encloses one
singularity. $dz$ is the complex differential. Many texts exchange the roles of
$z$ and $a$; the source string keeps $a$ for the interior point, and this entry
follows it. The integer $n$ appears only in the differentiation formula, where it
counts derivative order.

### The discovery

Cauchy obtained the formula in the early 1830s, a few years after the integral
theorem, and used it to expand analytic functions in power series. The mean
value reading came later and made the rigidity visible. In modern practice the
formula is close to a definition: some texts define analytic functions by an
integral representation of this kind and then derive the Cauchy–Riemann
equations from it.

The formula also made the subject computational. Once a value can be written as
a contour integral, evaluating it becomes a matter of locating singularities,
and that is the shape most of nineteenth-century complex analysis takes.

The dates in this paragraph are unverified pending a check against the recorded works.

### The insight

The kernel $1/(z-a)$ is the derivative of $\log(z-a)$. So the formula is the
residue theorem in embryo, and $f(a)$ is the residue of $f(z)/(z-a)$ at $a$. That
is the mechanism: dividing by $z-a$ converts a value into a coefficient, and a
contour integral converts a coefficient into $2\pi i$ times itself.

The representation also explains why analytic functions have derivatives of
every order. Differentiating under the integral sign with respect to $a$ brings
down another factor of $z-a$ in the denominator and never exhausts the smoothness
of $f$ on the boundary, which is a closed bounded set. There is no step at which
the process must stop.

### The demonstration

Set $f(z)=z^2+1$, $a=1$, and let $\gamma$ be the circle $|z|=2$. The formula
predicts $f(1)=2$ and therefore an integral of $4\pi i$.

Compute directly by partial fractions. Division gives

$$
\frac{z^2+1}{z-1}=z+1+\frac{2}{z-1},
$$

which can be checked by multiplying back, since $(z-1)(z+1)+2=z^2+1$. The
integrals of $z$ and of $1$ around a closed contour vanish by the integral
theorem, and $\oint dz/(z-1)=2\pi i$ around a circle enclosing $1$. So the
integral is $2\cdot2\pi i=4\pi i$, agreeing with $f(1)\cdot2\pi i$.

Averaging gives a second check with no contour at all. On the
circle $|z-1|=2$, write $z=1+2e^{i\theta}$. The average of $z^2+1$ over
$\theta$ is the average of $1+4e^{i\theta}+4e^{2i\theta}+1$; both exponential
terms average to zero over a full turn, leaving $2$, which is $f(1)$.

The differentiation formula is the same statement one order up. Carrying the
derivative under the integral gives

$$
f^{(n)}(a)=\frac{n!}{2\pi i}\oint_\gamma\frac{f(z)}{(z-a)^{n+1}}\,dz.
$$

For the example, $n=1$ gives the residue of $(z^2+1)/(z-1)^2$ at $1$, which is
the derivative of $z^2+1$ there, namely $2$. So $f'(1)=2$, as it must be.

### The significance

The formula produces the Taylor series. Expanding the kernel in powers of
$(w-a)$ for a point $w$ near $a$ and integrating term by term gives
$f(w)=\sum f^{(n)}(a)(w-a)^n/n!$, with radius of convergence at least the
distance from $a$ to the nearest singularity. That is why analytic functions
equal their Taylor series, a property with no real analogue: a smooth real
function can have a Taylor series at the origin that vanishes identically while
the function itself does not.

It also feeds the estimates that come next. Cauchy’s inequality bounds the
$n$-th derivative by $n!M(r)/r^n$, where $M(r)$ is the maximum of $|f|$ on the
circle of radius $r$. Liouville’s theorem is the case $n=1$ with $r$ sent to
infinity.

### The connections

**[073](#w073)**, the Cauchy integral theorem, is the ingredient: the proof
applies it to a quotient with the singularity removed. **[075](#w075)**,
Liouville’s theorem, is the resulting estimate read at infinite radius.
**[054](#w054)**, Taylor’s theorem, gives the real-variable version, which needs
a remainder term because a smooth real function need not equal its series.

### The reflection

The formula reverses the direction in which information usually flows. Instead
of computing an interior value from local behaviour, it computes it from a
distant boundary. Analyticity is exactly the condition under which the interior
has no independent degrees of freedom, and the kernel is the instrument that
reads the boundary. The relation is not a constraint but a determination: the
boundary does not limit the interior, it fixes it.
