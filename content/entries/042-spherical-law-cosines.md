---
id: '042'
slug: spherical-law-cosines
title: Spherical law of cosines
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
  latex: \cos c = \cos a \cos b + \sin a \sin b \cos C
  source: cos c = cos a cos b + sin a sin b cos C
  confidence: high
  notes: []
symbols:
  - symbol: a, b, c
    meaning: the three sides of the spherical triangle, each measured as the angle it subtends at the centre of the sphere
    status: unverified
  - symbol: C
    meaning: the angle at the vertex opposite side c, measured between the two great-circle arcs that meet there
    status: unverified
  - symbol: A, B
    meaning: the angles at the vertices opposite sides a and b
    status: unverified
  - symbol: R
    meaning: the radius of the sphere when it is not the unit sphere
    status: unverified
connection: "the distance between two points on a sphere ↔ the angle at the centre of the sphere"
payoff: "The dot-product derivation that makes great-circle distances a one-line computation for navigation"
connections:
  - '036'
  - '041'
  - '131'
sources: []
status: editorial-review
accessibility:
  spoken: The cosine of side c equals cosine a times cosine b plus sine a times sine b times cosine of the angle C, so a spherical triangle is solved from its sides measured as angles.
  equations:
    - alt: The position vector of the first vertex is sine b, zero, cosine b, and of the second is sine a cosine C, sine a sine C, cosine a.
      note: the two unit vectors placed at the vertex opposite side c
    - alt: Multiplying components of the two unit vectors gives cosine c equals cosine a cosine b plus sine a sine b cosine C, which is the spherical law of cosines.
      note: the dot product that yields the formula
  status: auto
editorial:
  imported: false
  word_count: 1207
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
    - the attribution of the first statement of the spherical law of cosines is contested and needs primary sources
    - the haversine rearrangement is verified against Van Brummelen's Heavenly Mathematics (key vanbrummelen2013, added 2026-11-27); a period navigation manual would complete the sourcing
    - the numerical examples were recomputed independently and agree with the entry
    - the formula and the spherical Pythagoras case rest on vanbrummelen2009; the flat-limit expansion, the dot-product derivation and the excess formula were verified by computation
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

A triangle on a sphere can have three right angles. Cut an octant from a globe
with the three coordinate planes: the vertices sit on the three axes, every side
is a quarter of a great circle, and every angle is a right angle. Euclidean
geometry forbids that: here the angles sum to 270 degrees.
The spherical law of cosines makes such a triangle calculable. It relates three
sides and one angle as the planar law does, with one extra term carrying the
curvature.

### The expression

A relation among four of the six parts of a spherical triangle: three sides and
one angle. The sides are measured as angles, each being the angle its arc
subtends at the centre, so $a$, $b$ and $c$ lie between $0$ and $\pi$ rather than
being lengths. $C$ is the angle at the vertex opposite side $c$, measured between
the two arcs that meet there.

The form displayed assumes a unit sphere; for radius $R$, replace each side by
$a/R$ and so on. When $C$ is a right angle the last term vanishes and the relation
becomes $\cos c=\cos a\cos b$, a spherical Pythagoras. For small sides the
formula collapses to the planar law.

### The meaning

On a sphere the distance between two points is the angle between the radii drawn
to them, so length and angle become the same kind of quantity. That collapse is
the source of the formula’s shape: it relates four angles and nothing else. The
term $\sin a\sin b\cos C$ measures how far the two arcs lean apart, and when they
meet at a right angle it disappears, leaving the two cosines multiplied alone.

The computational reading is direct: given two sides and the included angle, the
formula returns the third side, and rearranged it returns an angle from three
sides. Two coordinates in, a distance out.

### The symbols

$a$, $b$ and $c$ are the sides, each an angle at the centre of the sphere,
opposite the vertices $A$, $B$ and $C$ respectively. $C$ is the angle at the
vertex opposite side $c$; the capital and lower case distinguish an angle of the
triangle from a side, and the distinction is not decorative, since both are
measured in the same units. $A$ and $B$ are the other two angles, and $R$ is the
radius when the sphere is not the unit sphere. The front-matter table records
each symbol with its status.

### The discovery

This formula grew out of astronomy rather than geometry. The sky presents
spherical triangles whether one wants them or not: the horizon, the meridian and
the path of a star cut one out. The earliest systematic tool was Menelaus’s
theorem for spherical triangles, which returns one arc from three others and
served for a millennium. A relation equivalent to the law of cosines appears in
the medieval Islamic astronomical tradition and entered Latin Europe with the
recovery of astronomy in the fifteenth century.

Attribution of the first statement is disputed, and the chain of transmission is
long enough that a single name would misrepresent it. The doubt is recorded in
the gaps.

### The insight

The formula is a dot product. Two points on the unit sphere are unit vectors, and
the cosine of the angle between them is their dot product. Written in the
coordinates adapted to one vertex, that dot product produces one term from the
aligned components and one from the perpendicular ones, and the second term is
where the angle $C$ enters.

The same observation explains the flat limit. Coordinates on a sphere are built
from sines and cosines, so every metric statement on the sphere is a trigonometric
identity, and the law of cosines belongs to the same family as the angle-addition
formulas. Curvature enters through the product $\sin a\sin b$; expanding for small
sides turns the relation into the planar law plus corrections of order $a^{2}b^{2}$.

### The demonstration

Put the vertex opposite $c$ at the north pole. Let the other two vertices be at
distances $b$ and $a$ from it, with azimuths differing by $C$. In Cartesian
coordinates on the unit sphere they are

$$
u=(\sin b,\ 0,\ \cos b),
\qquad
v=(\sin a\cos C,\ \sin a\sin C,\ \cos a).
$$

Both are unit vectors separated by the central angle $c$, so $u\cdot v=\cos c$.
Multiplying components gives

$$
\cos c=\sin a\sin b\cos C+\cos a\cos b,
$$

which is the formula. The derivation uses only the dot product and the placement
of the two points.

Now a triangle with $a=60^{\circ}$, $b=80^{\circ}$ and $C=40^{\circ}$. The first
term is $\cos 60^{\circ}\cos 80^{\circ}=0.086824$ and the second is
$\sin 60^{\circ}\sin 80^{\circ}\cos 40^{\circ}=0.653335$. Their sum is
$0.740159$, so $c=42.255^{\circ}$. A planar triangle with sides 60 and 80 and the
same included angle has third side $51.439^{\circ}$, nearly ten degrees longer: on
a sphere the third side is pulled in.

With $C=90^{\circ}$ the cosine term drops out. At $a=40^{\circ}$ and
$b=60^{\circ}$ this gives $\cos c=0.766044\times0.5=0.383022$, so
$c=67.479^{\circ}$ against a planar $72.111^{\circ}$. For an equilateral triangle
with all sides $60^{\circ}$, the same formula at each vertex gives $\cos A=1/3$,
so $A=70.5288^{\circ}$ and the angles sum to $211.586^{\circ}$. The excess is
$31.586^{\circ}$, or $0.5513$ radians, which is also the area on the unit sphere.

### The significance

Navigation is the direct descendant: a great-circle distance is this formula
applied to two latitudes and a difference of longitudes, which is how a route
across an ocean is planned. The haversine rearrangement computes the same
quantity in a form that stays accurate at short distances, where subtracting two
nearly equal cosines loses digits.

Geodesy and astronomy use it at different scales, since the shape of the Earth
and the positions of stars are both problems about angles on a sphere. The
formula also settled a conceptual question. A triangle with three right angles
contradicts the Euclidean angle sum, and the sphere served for centuries as the
standing proof that the fifth postulate is a choice rather than a necessity.

### The connections

**[036](#w036)**, the planar law of cosines, is the limit of this one as the
sphere grows without bound, and the two share their structure: a product of
cosines plus a correction for the included angle. **[041](#w041)**, the
angle-addition formulas, supply the algebra, since the spherical relation expands
a cosine of a difference of two angles. **[131](#w131)**, the Gauss–Bonnet
theorem, closes the loop: on a sphere the excess over two right angles equals the
area divided by $R^{2}$, and this formula computes the angles that produce it.

### The reflection

Curvature is usually introduced as a property of a surface seen from outside.
Here it appears as a number in the third side of a triangle, measurable with a
sextant. The difference between spherical and planar geometry is a term
proportional to $\sin a\sin b\cos C$, which vanishes exactly when the surface is
flat.
