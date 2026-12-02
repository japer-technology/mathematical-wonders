---
id: '068'
slug: polar-representation
title: Polar representation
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
  latex: z = re^{i\theta}
  source: z = re^{iθ}
  confidence: medium
  notes:
  - 'left in math mode as variables: re'
symbols:
  - symbol: z
    meaning: a nonzero complex number, the point being described
    status: unverified
  - symbol: r
    meaning: the modulus of z, its distance from the origin, a non-negative real number
    status: unverified
  - symbol: θ
    meaning: the argument of z, the angle from the positive real axis to the ray through z, measured in radians
    status: unverified
  - symbol: e
    meaning: the base of the natural exponential, about 2.71828
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with square equal to minus one
    status: unverified
  - symbol: '|z|, arg z'
    meaning: the modulus r and the angle θ, written as functions of z when the representation is being set up
    status: unverified
connection: "a point in the plane ↔ a distance and a turn"
payoff: "The reading of multiplication as composing distance with turn, so coordinates and products share one compact form"
connections:
  - '066'
  - '069'
  - '071'
sources: []
status: editorial-review
accessibility:
  spoken: z equals r times e to the power i theta, where r is the distance from the origin and theta is the angle turned from the positive real axis.
  equations:
    - alt: Three plus four i times one plus i equals minus one plus seven i; the modulus of the product is the square root of fifty, about seven point zero seven one, and its angle is about one point seven one three radians.
      note: describes the worked multiplication
  status: auto
editorial:
  imported: false
  word_count: 1208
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
  - the Wessel and Argand dates are verified; Gauss's memoir was presented in April 1831 and published in 1832, and the record's secondary date is corrected accordingly, with the bibliography entry recorded (added 2026-11-27)
  - the characterisation of multiplication as every rotation-dilation fixing the origin is correct (such a map has matrix ((a, -b), (b, a)), hence is multiplication by a + i b), but the entry still asserts it without proof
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

Two complex numbers can be added by adding their coordinates, which is the
easiest operation in the subject. Multiplying the same pair requires the four-term
expansion $ac-bd+i(ad+bc)$, which is easy to get wrong and tells you nothing
about what happened. Neither form of a complex number makes both operations
transparent. Written as a distance and an angle, multiplication becomes obvious
and addition becomes the awkward one. The polar form is the representation that
chooses multiplication, and the choice is what made the complex numbers useful in
every subject where things rotate — the subjects **[066](#w066)** surveys.

### The expression

$z=re^{i\theta}$ is a parametrisation rather than an equation to be solved. It
asserts that every nonzero complex number can be written as a non-negative real
number $r$ times a point $e^{i\theta}$ on the unit circle. Two conditions come
with it. The number $z$ must not be zero, because $r=0$ leaves the angle with
nothing to describe; and the angle is fixed only up to a whole number of turns, so
$\theta$ and $\theta+2\pi$ give the same point. Fixing a range for $\theta$, such
as $-\pi<\theta\le\pi$, makes the description unique and is called choosing a
branch.

### The meaning

A complex number in polar form is an instruction rather than a position: go out a
distance $r$ from the origin, then turn through an angle $\theta$ from the
positive real axis. Multiplying two such instructions composes them. The distances
multiply because two scalings compose by multiplying, and the angles add because
two turns compose by adding. Division runs the composition backwards: divide the
distances and subtract the angles.

Read that way, the geometry of the plane and the algebra of the field are the same
subject. Every rotation about the origin combined with a scaling is multiplication
by some complex number, and every multiplication is such a rotation and scaling.
There are exactly two parameters available, one for size and one for turning, and
they are the two parameters of the operation.

### The symbols

$z$ is the complex number being described, assumed nonzero. $r$ is its modulus,
written $|z|$, a non-negative real number equal to $\sqrt{x^2+y^2}$ when
$z=x+iy$. $\theta$ is its argument, written $\arg z$, measured in radians
anticlockwise from the positive real axis. $e$ is the base of the natural
exponential and $i$ the imaginary unit, so that $e^{i\theta}$ is the point of the
unit circle at angle $\theta$. The angle is a real number, not a complex one, and
the modulus is never negative: a negative $r$ would only repeat a representation
already available with $\theta+\pi$.

### The discovery

The plane picture of complex numbers was found several times within a generation,
which is usually a sign that an idea was overdue. Caspar Wessel, a Danish
surveyor, presented it to the Royal Danish Academy in 1797, in a paper written for
the practical purpose of computing with directed segments. Jean-Robert Argand
published a small book on the geometric representation in 1806, and his name
became attached to the diagram. Gauss used the plane interpretation in print in
the 1830s and gave it the authority that made it standard.

The priority is therefore genuinely contested, and the dates above are the
conventional ones. What is not contested is the effect: once a complex number is a
point, the modulus and the angle are not auxiliary notation but the natural
coordinates of the object.

### The insight

The mechanism is that a rotation about the origin and a scaling about the origin
commute with each other, and together they form a two-parameter family. Polar
coordinates name that family directly, so the algebraic rule for multiplication
and the geometric rule for composing similarities become the same rule. Nothing
has to be proved twice.

The consequence is a pair of laws that hold for all nonzero complex numbers:
$|zw|=|z|\,|w|$ and $\arg(zw)=\arg z+\arg w$, the second understood modulo
$2\pi$. The first says that the plane’s scaling behaves multiplicatively; the
second says that angles are additive. Every later result about powers, roots and
logarithms of complex numbers is a consequence of these two lines.

### The demonstration

Take $z_1=3+4i$ and $z_2=1+i$. In rectangular form the product is
$(3+4i)(1+i)=3+3i+4i+4i^2=-1+7i$. Now compare the two descriptions.

For $z_1$ the modulus is $\sqrt{9+16}=5$ and the angle is
$\arctan(4/3)\approx0.9273$ radians, about $53.13^\circ$. For $z_2$ the modulus is
$\sqrt{2}\approx1.4142$ and the angle is $\pi/4\approx0.7854$ radians, exactly
$45^\circ$. The product should then have modulus $5\sqrt{2}=\sqrt{50}\approx7.0711$
and angle $0.9273+0.7854=1.7127$ radians.

$$
(3+4i)(1+i)=-1+7i,\qquad |-1+7i|=\sqrt{50},\qquad \arg(-1+7i)\approx1.7127.
$$

Both predictions hold: $\sqrt{1+49}=\sqrt{50}$, and the angle of $-1+7i$ is
$98.13^\circ$, which is $53.13^\circ+45^\circ$. The product lies in the second
quadrant, which is why its angle is $98.13^\circ$ rather than the $-81.87^\circ$
that a naive arctangent of $7/(-1)$ would return. The rectangular calculation and
the polar prediction agree, and only the second explains why.

A shorter check uses a pure rotation. Multiply $i$ by $i$: the distances are $1$
and $1$, the angles are $\pi/2$ and $\pi/2$, so the product has modulus $1$ and
angle $\pi$, which is $-1$. The rule reproduces $i^2=-1$ from lengths and turns
alone.

### The significance

The representation explains why complex numbers, and not some other algebraic
curiosity, are the natural language of two-dimensional rotation. A rotation by
$\theta$ is multiplication by $e^{i\theta}$; composing two rotations is
multiplying two numbers. Phase, the quantity that appears wherever waves superpose,
is an angle in this sense.

Engineering takes the representation literally, on the rotation picture **[066](#w066)**
supplies. In alternating-current analysis a sinusoid is drawn as a rotating
vector and specified by its amplitude and phase,
which are $r$ and $\theta$; a filter or amplifier is then described by how it
changes each of the two across frequencies. The same bookkeeping appears in
optics, in control theory and in the plotting of any transfer function by
magnitude and phase.

### The connections

**[066](#w066)**, Euler’s formula, is the identity that makes the notation work:
it says the point at angle $\theta$ on the unit circle is $e^{i\theta}$.
**[069](#w069)**, De Moivre’s theorem, is this multiplication rule applied $n$
times over, giving powers by multiplying the angle. **[071](#w071)** shows the
cost of the representation: because the angle is defined only up to $2\pi$, the
logarithm built from it cannot be a single-valued function.

### The reflection

The polar form does not reveal a hidden property of complex numbers. It changes
which operation is easy to see, and in doing so it shows that the plane’s rotations
and the field’s multiplications are one structure described twice. A representation
that makes everything easy at once does not exist; the practical skill is knowing
which one a problem is asking for.
