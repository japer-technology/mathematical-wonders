---
id: '066'
slug: euler-formula
title: Euler’s formula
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
  latex: e^{ix}=\cos x+i \sin x
  source: e^{ix}=cos x+i sin x
  confidence: high
  notes: []
symbols:
  - symbol: e
    meaning: the base of the natural exponential, about 2.71828, the number whose exponential is its own derivative
    status: verified
  - symbol: i
    meaning: the imaginary unit, with square equal to minus one
    status: verified
  - symbol: x
    meaning: a real exponent, an angle in radians and also an arc length on the unit circle
    status: verified
  - symbol: cos x, sin x
    meaning: the cosine and sine of the angle x, the horizontal and vertical coordinates of a point on the unit circle
    status: verified
  - symbol: E(x)
    meaning: the auxiliary product of e to the power i x with cosine x minus i sine x, used to prove the identity
    status: verified
connection: "growth at its own rate ↔ uniform motion round a circle"
payoff: "The exponential reread as continuous rotation: distance travelled along the circle becomes a point, with cosine and sine as coordinates"
connections:
  - '067'
  - '068'
  - '167'
sources:
- euler1748
- euler1749
status: editorial-review
accessibility:
  spoken: e to the power i x equals cosine x plus i sine x, so an imaginary exponent traces the unit circle.
  equations:
    - alt: The derivative of e to the power i x times cosine x minus i sine x equals i e to the power i x times the same bracket plus e to the power i x times minus sine x minus i cosine x, and the two terms cancel to zero.
      note: describes the constancy argument in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1044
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
  - the impedance and quantum examples are stated without derivation and need a physics review
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: the formula located at section 138 of the Introductio (1748) via a facsimile of the first edition and its translations; the Leibniz and Bernoulli positions confirmed from Euler's own account (E807, written 1749, printed 1751); note that the body had said Euler expanded both sides as series; it now describes the section-138 argument through infinitesimal limits (fixed on 2026-11-27)"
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

Every real power of $e$ runs away. $e^{10}$ is about twenty-two thousand, and
$e^{100}$ is about $2.7\times10^{43}$, a number with no physical counterpart.
An imaginary power does the opposite: $e^{ix}$ stays exactly one unit from the
origin for every real $x$, so $e^{1000000i}$ is still a point on the unit circle.
Nothing in the definition of the exponential prepares a reader for that. The
formula that reconciles the two behaviours says that runaway growth and bounded
rotation are one function, read along different axes.

### The expression

This is an identity in one real variable, true for every value of $x$. The left
side is an exponential whose exponent is purely imaginary; the right side is a
complex number assembled from the cosine and sine of the same number. There is
nothing to solve and nothing approximate. Both sides have modulus one, so the
formula is a statement about position on a circle.

The variable must be measured in radians. In degrees the identity fails by the
factor $\pi/180$, because the derivative of the sine is a cosine only when the
argument is an arc length. That is a condition on the formula, not a convention
of typesetting.

### The meaning

$e^{ix}$ is where you arrive after walking a distance $x$ anticlockwise around
the unit circle from $(1,0)$. The real part of that position is $\cos x$; the
imaginary part is $\sin x$. The exponential has been re-read as a machine that
converts distance travelled into a point, and the trigonometric functions are its
two coordinates.

That makes the identity a dictionary rather than a curiosity. Adding distances on
the circle corresponds to multiplying positions: walk $x$, then walk $y$, and you
stand where a single walk of $x+y$ would have put you. Multiplication of complex
numbers is addition of angles, and the exponential is the map that turns one into
the other. The general multiplication rule, radii and angles together, is
**[068](#w068)**'s subject.

### The symbols

$e$ is the base of the natural exponential, about $2.71828$, the number whose
exponential is its own derivative. $i$ is the imaginary unit, with $i^2=-1$. The
letter $x$ is a real number, an angle in radians and simultaneously an arc length
on the unit circle; the identity extends to complex arguments, but nothing here
needs them. $\cos x$ and $\sin x$ are the circular functions. The expression
$e^{ix}$ means the exponential series evaluated at the complex number $ix$, so
the left side is defined by the same rule as $e^{2}$ or $e^{-1}$.

### The discovery

The formula settled an argument about logarithms before it was a formula about
circles. Leibniz held that the logarithm of $-1$ had to involve imaginary
quantities. Johann Bernoulli held that it was zero, on the ground that
$(-1)^2=1$, so twice the logarithm of $-1$ is the logarithm of $1$, which
vanishes. Euler resolved the dispute by showing that the logarithm has infinitely
many values, differing by multiples of $2\pi i$, and that the imaginary part is
an angle.

He published the identity in the *Introductio in analysin infinitorum* of 1748,
deriving it in section 138 through the infinitesimal limit $(1+iv/j)^j$ and the
multiple-angle formulas. The later shift was from
identity to definition. When Cauchy and his contemporaries built complex analysis
in the 1820s, $e^{iz}$ had to be defined for a complex variable before it could be
compared with anything, and the series definition made the comparison automatic.

The dates above are conventional and need checking against primary sources.

### The insight

Multiplication by $i$ is a quarter turn, so the equation $f'=if$ says something
geometric: the velocity of a moving point is its position turned through a right
angle, with the same speed. A motion whose velocity is always perpendicular to its
position, and never changes speed, is motion in a circle. The exponential is the
only function that satisfies that equation and starts at $1$. It must therefore
be the point that travels round the unit circle at unit speed.

Once the picture is in place the identity is forced. Its content is that the
exponential carries addition of distances to multiplication of positions. The
modulus one, the period $2\pi$ and the addition formulas for sine and cosine are
all corollaries of that single sentence.

### The demonstration

Let $E(x)=e^{ix}(\cos x-i\sin x)$, and differentiate with the product rule, using
$\mathrm{d}e^{ix}/\mathrm{d}x=ie^{ix}$, which follows from differentiating the
exponential series term by term. Then

$$
E'(x)=ie^{ix}(\cos x-i\sin x)+e^{ix}(-\sin x-i\cos x)=0,
$$

because $i(\cos x-i\sin x)=\sin x+i\cos x$, which cancels the second bracket
exactly. So $E$ is constant, and $E(0)=1$. Hence
$e^{ix}(\cos x-i\sin x)=1$ for every $x$. The second factor is never zero, since
its modulus is $\sqrt{\cos^2x+\sin^2x}=1$, so dividing gives
$e^{ix}=\cos x+i\sin x$.

The division used $\cos^2x+\sin^2x=1$, the Pythagorean identity. That is where the
circle enters an argument otherwise built only from derivatives.

The numbers agree. At $x=1$ both sides equal $0.5403+0.8415i$ to four decimal
places: the cosine and sine of one radian are $0.5403$ and $0.8415$. At
$x=\pi/2$ both sides equal $i$, and at $x=\pi$ both equal $-1$.

Comparing real parts in $e^{i(x+y)}=e^{ix}e^{iy}$ gives
$\cos(x+y)=\cos x\cos y-\sin x\sin y$. The trigonometric addition formula is
therefore the multiplication table of the circle, not a separate fact to be
memorised.

### The significance

Setting $x=\omega t$ turns uniform rotation into a function of time, and
differentiation with respect to $t$ becomes multiplication by $i\omega$. That one
fact converts linear differential equations with sinusoidal forcing into
algebraic equations. Impedance is the resulting bookkeeping: a capacitor of
capacitance $C$ has impedance $1/(i\omega C)$, an inductor has $i\omega L$, and a
circuit is then solved as if it were a network of resistors.

Fourier analysis is the other inheritance. The functions $e^{inx}$ are orthogonal
over a period, so a periodic signal is a sum of them, and differentiation acts on
each term by multiplying by $in$. In quantum mechanics a state of definite energy
$E$ evolves by multiplication by $e^{-iEt/\hbar}$. In each case the reason is the
same: the exponential turns a translation in time into a multiplication, and
multiplication is easier.

### The connections

**[067](#w067)**, Euler’s identity, is this formula at $x=\pi$, where the cosine
is $-1$ and the sine vanishes. **[068](#w068)**, the polar representation, is the
same statement in coordinates: every nonzero complex number is a modulus and an
angle, and the angle enters through this exponential. **[167](#w167)**, the
Fourier transform, uses $e^{-2\pi i\xi t}$ as its kernel, which is this circle map
used as a weight.

### The reflection

The formula did not add a new object to mathematics. It identified two objects
that had been defined separately — the exponential by a series, the sine and
cosine by a circle — and the identification was forced by a differential
equation. Any function that grows at its own rate, once the rate is imaginary,
must go round in a circle. The surprise is not that the identity holds but that
the two definitions were ever kept apart.
