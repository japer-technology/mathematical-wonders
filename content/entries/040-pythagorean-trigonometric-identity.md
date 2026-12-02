---
id: '040'
slug: pythagorean-trigonometric-identity
title: Pythagorean trigonometric identity
part:
  numeral: III
  slug: geometry-trigonometry
  title: Geometry & Trigonometry
discipline: geometry
themes:
  - geometry
  - trigonometry
expression:
  kind: math
  latex: \sin ^{2}x+\cos ^{2}x=1
  source: sin²x+cos²x=1
  confidence: high
  notes: []
symbols:
  - symbol: x
    meaning: an angle, measured in radians when the identity is used analytically
    status: unverified
  - symbol: sin x
    meaning: the vertical coordinate of the point at angle x on the unit circle
    status: unverified
  - symbol: cos x
    meaning: the horizontal coordinate of the point at angle x on the unit circle
    status: unverified
  - symbol: '1'
    meaning: the square of the radius of the unit circle, and the square of the hypotenuse of the reference triangle
    status: unverified
  - symbol: t
    meaning: a real parameter in the hyperbolic analogue, where the difference of squares replaces the sum
    status: unverified
connection: "the two coordinates of a point on a circle ↔ the legs of a right triangle with hypotenuse one"
payoff: "The reading that sine squared plus cosine squared is rotation preserving length, a fingerprint distinguishing Euclidean from hyperbolic geometry"
connections:
  - '033'
  - '041'
  - '036'
sources: []
status: editorial-review
accessibility:
  spoken: The square of the sine of an angle plus the square of its cosine equals one, for every angle.
  equations:
    - alt: The derivative of sine squared x plus cosine squared x is two sine x cosine x minus two cosine x sine x, which is zero everywhere, so the function is constant and equal to its value one at zero.
      note: the differentiation argument
    - alt: Squaring the sine series gives x squared minus x to the fourth over three plus higher terms, squaring the cosine series gives one minus x squared plus x to the fourth over three plus higher terms, and the two add to one.
      note: the coefficient check from the power series
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - the claim that the identity appears in substance in Ptolemy's chord constructions is checked against ptolemy1984 - the chord-table relation for supplementary angles is the identity in chord form
    - the role of the identity in the history of function notation is asserted in outline and needs a reviewer with a history-of-mathematics background
    - the hyperbolic comparison is verified symbolically and numerically (cosh squared t minus sinh squared t equals one); the remark that the minus sign is why a Lorentz interval is not a distance has not been checked against a relativity source
    - the power-series coefficients, the differentiation argument and the numerical examples were recomputed and agree with the entry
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

A right triangle with hypotenuse one has legs equal to the cosine and the sine
of an acute angle, and Pythagoras forces the sum of their squares to be one. The
identity outlives the triangle. Its proof needs an acute angle; the statement is
true at 200 degrees, at $-3$ radians, at a million degrees, where no such
triangle exists. What survives the extension is not a fact about triangles but a
statement about a point moving on a circle, which is where the two functions
live.

### The expression

This is an identity rather than an equation to be solved: it holds for every
value of $x$, not for a privileged few. The notation needs one remark, because
$\sin^{2}x$ is not $\sin(x^{2})$. The exponent applies to the value of the
function, so $\sin^{2}x$ means $(\sin x)^{2}$, and the same convention governs
$\cos^{2}x$.

The conditions are modest but they exist. $x$ is a real angle, and the calculus
that the identity supports is written in radians. The identity also holds for
complex $x$, because both sides are power series that agree term by term, which
is already a hint that its content is algebraic rather than pictorial. The
number $1$ is the square of the radius; for a circle of radius $R$ the same
argument gives $R^{2}(\cos^{2}x+\sin^{2}x)=R^{2}$.

### The meaning

The point with coordinates $(\cos x,\ \sin x)$ lies on the unit circle, and the
identity is exactly the statement that it does. Two numbers appear, but only one
degree of freedom is present: the equation removes the other. Sine and cosine
are therefore not independent measurements of an angle. Knowing one determines
the other up to sign, and the sign is the quadrant.

There is a second reading. The identity is what licenses the parametrisation of
the circle by a single variable: it guarantees that the map sending $x$ to
$(\cos x,\ \sin x)$ lands on the circle. That the map covers the whole circle
and repeats every $2\pi$ are separate theorems, but without the identity there
would be nothing to parametrise.

### The symbols

$x$ is the angle, measured in radians when the identity is differentiated or
integrated. $\sin x$ and $\cos x$ are the vertical and horizontal coordinates of
the point at that angle on the unit circle. The constant $1$ is the square of
the radius, and equally the square of the hypotenuse of the reference triangle.
The parameter $t$ appears only in the hyperbolic comparison, where the sum of
squares becomes a difference. The front-matter table lists all five with the
status the entry can defend.

### The discovery

The identity has no single discoverer, and the reason is that it is Pythagoras
translated into the language of functions. The translation, not the theorem, is
the historical event. Before sine and cosine were functions of a continuous
variable, the same relation lived among chords of a circle: the chord tables in
Ptolemy’s astronomy, from the second century, are built from relations that do
the same work for supplementary angles. The modern form depends on the unit
circle becoming the definition of the two functions, a convention that settled
only in the eighteenth and nineteenth centuries.

So the honest account is an accretion rather than a discovery, and the specific
claims are recorded in the gaps.

### The insight

The identity is the statement that rotation preserves length. The point
$(\cos x,\ \sin x)$ is where $(1,0)$ arrives after a rotation through $x$, and
the sum of squared coordinates is the quantity that rotation leaves alone. The plus sign is not a
detail of notation; it is the signature of the quadratic form. A geometry with a
different signature produces a different identity, and the standard example is
the hyperbolic one, $\cosh^{2}t-\sinh^{2}t=1$, where a minus replaces the plus.

That contrast is the intellectual centre. The identity is a fingerprint of
Euclidean geometry written in coordinates: it says that the circle is the set
where a sum of squares is constant. In the hyperbolic version the constant set
is a different curve, and the minus sign is the reason a Lorentz interval is not
a distance. Changing one sign changes the geometry.

### The demonstration

Differentiate. Let $f(x)=\sin^{2}x+\cos^{2}x$. At $x=0$ the value is $0+1=1$, and
the chain rule gives

$$
f'(x)=2\sin x\cos x-2\cos x\sin x=0
$$

for every $x$. A function with zero derivative on an interval is constant, so
$f(x)=1$ everywhere. That is a proof, given the derivative rules for sine and
cosine, and those rules come from the power series rather than from the picture.

The series show why the cancellation had to happen. Writing
$\sin x=x-x^{3}/6+x^{5}/120-\cdots$ and
$\cos x=1-x^{2}/2+x^{4}/24-\cdots$, squaring term by term gives

$$
\sin^{2}x=x^{2}-\frac{x^{4}}{3}+\frac{2x^{6}}{45}-\cdots,
\qquad
\cos^{2}x=1-x^{2}+\frac{x^{4}}{3}-\frac{2x^{6}}{45}+\cdots,
$$

and every coefficient beyond the constant cancels in pairs. The identity is an
algebraic consequence of the series, not of any diagram.

Numbers make the same point. At $x=0.7$ the sine is $0.644218$ and the cosine is
$0.764842$; their squares are $0.415016$ and $0.584984$, which sum to $1.000000$.
If $\sin x=3/5$ then $\cos x=4/5$, and $9/25+16/25=1$: the 3-4-5 triangle with
its hypotenuse rescaled to one. For the hyperbolic contrast take $t=1$, where
$\cosh t=1.543081$ and $\sinh t=1.175201$; then $2.381098-1.381098=1$, the same
constant with the opposite sign.

### The significance

Three consequences are concrete. The first is integration: because
$\sqrt{1-x^{2}}$ becomes $\cos\theta$ under the substitution $x=\sin\theta$, the
square root is replaced by a cosine, which is how the area of a circle and the
length of an arc are computed in the calculus.

The second is that $(\cos x,\ \sin x)$ is a unit vector. Rotation matrices
therefore preserve length, and a rotation in a graphics pipeline or in a
rigid-body calculation cannot stretch what it turns. The third is measurement:
the average of $\sin^{2}x$ over a full period is $1/2$, so a sinusoid of
amplitude $A$ has root-mean-square value $A/\sqrt{2}$. That number, not $A$, is
what a mains supply rating quotes.

### The connections

**[033](#w033)**, the Pythagorean theorem, is the identity with the hypotenuse
fixed at one; conversely, scaling any right triangle to hypotenuse one turns
Pythagoras into this identity. **[041](#w041)**, the angle-addition formulas,
contains it as a special case: put $b=-a$ in the cosine formula and the right
side collapses to $\cos^{2}a+\sin^{2}a$. **[036](#w036)**, the law of cosines,
supplies the other direction: applied to two unit sides with included angle
$a-b$, it gives a chord length whose square, expanded with the addition formula,
is $(\cos a-\cos b)^{2}+(\sin a-\sin b)^{2}$.

### The reflection

An identity true for every angle is a statement about a set, not about a
triangle. It says that of the two numbers $\sin x$ and $\cos x$ only one is
free, and that the freedom is a single angle. Nearly every simplification in
trigonometry is an exploitation of that redundancy, which is why the shortest
proof is also the most revealing: differentiate, and watch the two terms cancel.
