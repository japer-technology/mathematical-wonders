---
id: '036'
slug: law-of-cosines
title: Law of cosines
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
  latex: c^{2}=a^{2}+b^{2}-2ab \cos C
  source: c²=a²+b²-2ab cos C
  confidence: medium
  notes:
  - 'left in math mode as variables: ab'
symbols:
  - symbol: a, b, c
    meaning: the side lengths, with c opposite the angle C and a, b the sides that enclose C
    status: unverified
  - symbol: C
    meaning: the interior angle between the sides of lengths a and b
    status: unverified
  - symbol: cos
    meaning: the cosine function, taking an angle and returning the ratio of adjacent side to hypotenuse in a right triangle with that angle
    status: unverified
  - symbol: θ
    meaning: a general angle between two vectors, used where no triangle is drawn
    status: unverified
connection: "the angle between two sides ↔ the length of the third"
payoff: "The dimensional insight that the correction term is an area, generalising to covariance and the metric tensor"
connections:
  - '033'
  - '035'
  - '042'
sources: []
status: editorial-review
accessibility:
  spoken: The square of one side of a triangle equals the sum of the squares of the other two sides, minus twice their product times the cosine of the angle between them.
  equations:
    - alt: c squared equals b minus a cosine C, all squared, plus a sine C squared, which expands to b squared minus two a b cosine C plus a squared times the sum of cosine squared C and sine squared C.
      note: the coordinate derivation of the law
  status: auto
editorial:
  imported: false
  word_count: 1228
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
    - verified 2026-11-27; Euclid II.12 and II.13 state the obtuse and acute cases, and every demonstration number (6.2450, 10.4403, 104.48 degrees and the coordinate checks) was recomputed and is correct
    - the Islamic-tradition transmission claim in the discovery section is general and remains uncited
    - the dating of Euclid (c. 300 BCE) is the conventional attribution recorded in the bibliography, not independently established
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

Two sides of a triangle and the angle between them determine the third side
completely, but not by adding. With sides 5 and 7 the third side can be
anything between 2 and 12, and the angle selects one value from that range.
The law of cosines is the selection rule: Pythagoras with a correction that
measures how far the angle has been opened or closed.

When the angle is right the correction vanishes and the Pythagorean theorem
returns. Open the angle past a right angle and the correction changes sign, so
the third side is longer than the Pythagorean value. That sign change is the
whole content of the obtuse case, which Euclid had to state as a separate
proposition.

### The expression

$c^2=a^2+b^2-2ab\cos C$ is an equation between areas. $a$ and $b$ are two side
lengths, $C$ is the angle between them, and $c$ is the side opposite $C$. The
term $2ab\cos C$ is the correction, and its size depends on both lengths as
well as on the angle.

It holds for every triangle, with $0<C<\pi$. At a right angle $\cos C=0$ and
the term disappears. For an obtuse angle $\cos C$ is negative, the correction
is added, and $c^2>a^2+b^2$. Rearranged it solves for the angle,
$\cos C=(a^2+b^2-c^2)/(2ab)$, which turns three measured lengths into an
angle.

The data the equation consumes are two sides and the angle between them; what
it produces is the third side, and the rearrangement turns the same equation
into a tool for angles. It is a theorem, not a definition of the cosine: the
cosine comes from trigonometry and the equation says what geometry the three
lengths must satisfy.

### The meaning

Read the correction as a projection. Put side $b$ along a line and side $a$ at
angle $C$ to it. The far end of $a$ has a component $a\cos C$ along the
direction of $b$ and $a\sin C$ across it, and Pythagoras applied to those
perpendicular components gives the third side. The cosine term is the shadow
one side casts on the other, counted twice because the algebra of a difference
produces it twice.

The same equation reappears, unchanged, in vector spaces: the squared length
of $u-v$ is $|u|^2+|v|^2-2|u||v|\cos\theta$. The law of cosines is the
geometric reading of an algebraic expansion, and it holds wherever an inner
product exists.

### The symbols

$a$, $b$, $c$ are side lengths, with $c$ opposite the angle $C$. $C$ is the
interior angle between the sides of lengths $a$ and $b$. $\cos$ is the cosine,
which takes an angle and returns the ratio of adjacent side to hypotenuse in a
right triangle with that angle, extended by convention to angles beyond a
right angle.

$\theta$ is used below for a general angle between two vectors, where no
triangle is drawn. The statement is symmetric in $a$ and $b$ but not in $c$,
because the angle is attached to the pair.

### The discovery

Euclid proves the result twice, and neither proof contains a cosine. Book II,
Proposition 12 handles the obtuse case and Proposition 13 the acute case, both
stated as claims about squares built on a line cut into segments: the square
on the side opposite the obtuse angle exceeds the squares on the other two
sides by twice the rectangle contained by one side and the projection of the
other.

The cosine is absent because there was no cosine; the projection carries its
work. Once the trigonometric functions were tabulated, in the Islamic
astronomical tradition and then in Europe, the two Euclidean propositions
collapsed into one equation. The name “law of cosines” is modern; the content
is Book II.

### The insight

The mechanism is that a perpendicular dropped from one vertex produces two
right triangles, and Pythagoras applied to both, followed by
$\sin^2+\cos^2=1$, produces the correction automatically. Nothing new is
needed.

The second half of the insight is dimensional. The correction is a product of
three things — both sides and the cosine — which is what makes it an area. A
correction proportional to the angle alone would be dimensionally wrong; the
cross term must scale with both lengths, because it is the area of a rectangle
with those sides and a shape factor supplied by the angle.

### The demonstration

Put the vertex at the origin, side $b$ along the horizontal axis, and let the
other side end at $(a\cos C,\,a\sin C)$ while the first ends at $(b,0)$. The
third side is the distance between those points:

$$
c^2=(b-a\cos C)^2+(a\sin C)^2
=b^2-2ab\cos C+a^2\left(\cos^2C+\sin^2C\right).
$$

Since $\cos^2C+\sin^2C=1$, this is the law. The derivation uses Pythagoras for
the distance and the Pythagorean identity to collapse the squares; nothing
else.

Numbers test it. With $a=5$, $b=7$ and $C=60^\circ$, the correction is
$2\cdot5\cdot7\cdot\tfrac12=35$, so $c^2=25+49-35=39$ and $c=6.2450$. The
coordinates give the same value exactly: the far vertex is at
$(3.5,\,6.0622)$, and the squared distance from $(5,0)$ to it is
$1.5^2+6.0622^2=2.25+36.75=39$.

Change the angle to $120^\circ$ and the sign flips: $c^2=74+35=109$, so
$c=10.4403$. The coordinates now give $(-3.5,\,6.0622)$ and a squared distance
of $8.5^2+36.75=109$. At $C=90^\circ$ the correction is zero, and $a=3$, $b=4$
gives $c=5$: the Pythagorean case is the fixed point of the family.

The formula also classifies. For sides 2, 3 and 4, the angle opposite the side
of length 4 satisfies $\cos C=(4+9-16)/12=-0.25$, so $C=104.5^\circ$: a
negative cosine is the arithmetic form of $4^2>2^2+3^2$.

### The significance

Every computation of a distance from two others taken at an angle uses this
equation: trilateration, the plane table, the resultant of two forces, the
distance between two points given in polar coordinates. In statistics the same
algebra gives the variance of a sum of correlated variables, with the cosine
replaced by a correlation and the correction becoming the covariance.

In linear algebra the equation defines the angle between two vectors, and the
Cauchy–Schwarz inequality says the cosine stays within $[-1,1]$. In
differential geometry, written for infinitesimal displacements, it is the
metric tensor.

### The connections

**[033](#w033)** is the case $C=90^\circ$, and the correction measures how far
a triangle is from that case. **[035](#w035)** is the companion rule: it
covers the data this equation cannot use directly, and the two together solve
every triangle. **[042](#w042)** is the spherical version, where the
correction is built from sines rather than cosines of the sides and reduces to
this equation only for triangles small compared with the radius.

### The reflection

The law of cosines is Pythagoras with a memory of the angle. What it adds is
not a new theorem but a new term, and the term makes visible the shape of the
space: a triangle on a sphere obeys a different correction, and the difference
is curvature.
