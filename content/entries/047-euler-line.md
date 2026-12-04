---
id: '047'
slug: euler-line
title: Euler line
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
  latex: 'O,\ G,\ H\ \text{collinear}'
  source: O, G, N, H are collinear
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: O
    meaning: the circumcentre, the point equidistant from the three vertices
    status: unverified
  - symbol: G
    meaning: the centroid, the average of the three vertex positions and the meeting point of the medians
    status: unverified
  - symbol: H
    meaning: the orthocentre, the common point of the three altitudes
    status: unverified
  - symbol: N
    meaning: the nine-point centre, the midpoint of the segment from O to H
    status: unverified
  - symbol: R
    meaning: the circumradius, the common distance from O to each vertex
    status: unverified
  - symbol: a, b, c
    meaning: position vectors of the three vertices measured from a chosen origin
    status: unverified
connection: "four different centres ↔ one line with a fixed ratio"
payoff: "The coordinate choice that makes the orthocentre, centroid and nine-point centre fall out of one vector equation"
connections:
  - '043'
  - '035'
  - '033'
sources: []
status: editorial-review
accessibility:
  spoken: For any triangle that is not equilateral, the circumcentre, the centroid, the nine-point centre and the orthocentre all lie on a single straight line, with the centroid one third of the way from the circumcentre to the orthocentre.
  equations:
    - alt: h equals a plus b plus c, and the dot product of h minus a with b minus c equals the square of the length of b minus the square of the length of c, which is zero.
      note: the vector proof that the sum of the vertex vectors is the orthocentre
    - alt: Two minus three halves squared plus zero minus one squared equals one quarter plus one, which equals five quarters.
      note: the check that a side midpoint lies on the nine-point circle
  status: auto
editorial:
  imported: false
  word_count: 1204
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
    - the date and place of Euler’s publication are now recorded in euler1767; the nine-point circle attribution still needs checking against Feuerbach’s 1822 text
    - the parallel drawn between the vector argument and the modern catalogue of triangle centres needs an independent check, now recorded in the bibliography as kimberling1998
    - claims c1, c2 and c4 now rest on euler1767 and feuerbach1822; claims c3 and c5 lack bibliography sources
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

Draw the perpendicular bisectors of a triangle’s sides, join each vertex to the
opposite midpoint, and drop the three altitudes. The three constructions give
three points, and nothing in their definitions suggests a relation. Add a fourth.
The nine points made from the side midpoints, the feet of the altitudes and the
midpoints of the segments from each vertex to the orthocentre all lie on one
circle, so that circle has a centre. For every triangle that is not equilateral,
the four centres lie on a single straight line, and the spacing along it never
varies: the centroid is one third of the way from the circumcentre to the
orthocentre, and the nine-point centre is the midpoint of that segment. Whatever
the angles and side lengths, the four keep the same relative distances.

### The expression

The statement is a proposition, not an equation: four named points of a triangle
are collinear. It quantifies over every non-degenerate, non-equilateral triangle
in the Euclidean plane. The exclusion is essential. In an equilateral triangle
all four constructions return the same point, a single point does not determine
a line, and the assertion becomes vacuous rather than false.

What it asserts is existence: a line containing all four points. It does not name
the line or give a formula. Formulas appear only after coordinates are chosen,
which is why the verbal form is the honest one. The content is an incidence fact;
every algebraic version is a consequence.

### The meaning

A triangle in the plane has six coordinates; three describe its shape and size,
three its placement. All four centres are functions of those six numbers, and the
theorem says the functions are affinely dependent: the orthocentre is not a new
feature of the triangle but a fixed combination of the circumcentre and the
centroid, $H = O + 3(G-O)$. That is why the ratio is universal.

Treat the triangle as a rigid body. $G$ is its balance point, $O$ is where the
perpendicular bisectors agree, and $H$ is already determined by those two. Move a
vertex and all four points move, but the line through them only turns and
rescales.

### The symbols

$O$ is the circumcentre, equidistant from the three vertices at distance $R$,
the circumradius. $G$ is the centroid, the average of the vertex positions and
the meeting point of the medians. $H$ is the orthocentre, where the altitudes
meet. $N$ is the nine-point centre, the midpoint of $OH$; it is the centre of the
nine-point circle of radius $R/2$, which passes through the three side midpoints,
the three feet of the altitudes, and the three midpoints of the segments joining
each vertex to $H$. In the coordinate argument the vertices are $A$, $B$, $C$ and
their position vectors from a chosen origin are $a$, $b$, $c$. Capitals denote
points and lower-case letters vectors.

### The discovery

Euler published the collinearity in the 1760s; the exact paper, its date and its
place of publication need checking against the collected works, and the recorded works have not yet been checked against them. What the record shows is the order
of events. Euler’s result was a line through three points. The nine-point circle
is a nineteenth-century object — Feuerbach’s work of the 1820s is the usual
reference — and its centre was fitted onto a line that already existed.

That order matters: the statement in this book names four points, but two were
added to a result complete without them, and listing all four is a modern
convenience.

### The insight

The mechanism is a choice of origin. Put it at the circumcentre and write $a$,
$b$, $c$ for the vertex vectors. Because the three vertices lie on the same
circle, $|a| = |b| = |c| = R$, and that one fact does the work. Set
$h = a+b+c$. Then

$$
(h-a)\cdot(b-c) = (b+c)\cdot(b-c) = |b|^{2} - |c|^{2} = 0,
$$

so the line from $A$ to $h$ is perpendicular to $BC$: $h$ lies on the altitude
from $A$. Cycling the letters puts it on the other two altitudes, so $h$ is the
orthocentre. The centroid, meanwhile, is $g = (a+b+c)/3$ by definition. Hence
$h = 3g$. Collinearity and the ratio $1:2$ are one equation, and the nine-point
centre is $h/2$.

### The demonstration

Take a triangle with small integer coordinates: $A=(0,0)$, $B=(4,0)$ and
$C=(1,3)$.

The centroid is the average, $G=(5/3,1)$. The circumcentre lies on the
perpendicular bisector of $AB$, the line $x=2$. The bisector of $AC$ has slope
$-1/3$ and passes through $(1/2,3/2)$, so it meets $x=2$ at $O=(2,1)$, and
$R^{2}=5$. The altitude from $C$ is the vertical line $x=1$; the altitude from
$A$ has slope $1$ because $BC$ has slope $-1$. They meet at $H=(1,1)$. All three
points have second coordinate $1$, so they are collinear, and $OG = 2-5/3 = 1/3$
while $GH = 5/3-1 = 2/3$.

The vector identity gives the same numbers. Measured from $O$, the vertices are
$(-2,-1)$, $(2,-1)$ and $(-1,2)$; the sum is $(-1,0)$, which is $H-O$, and one
third of it is $(-1/3,0)$, which is $G-O$.

The nine-point centre is the midpoint of $OH$, so $N=(3/2,1)$, and the nine-point
radius should be $R/2=\sqrt{5}/2$. The side midpoints are $(2,0)$, $(1/2,3/2)$
and $(5/2,3/2)$, and

$$
(2-3/2)^{2}+(0-1)^{2} = 1/4+1 = 5/4,
$$

with the same value for the other two. The circle of radius $\sqrt{5}/2$ about
$N$ passes through all three, as required. The extended law of sines agrees:
$BC=3\sqrt{2}$ and $\sin A=3/\sqrt{10}$, so $BC/\sin A=2\sqrt{5}=2R$.

### The significance

Two things follow. The nine-point circle has radius $R/2$ and centre halfway
along $OH$, so its existence is a consequence of the line rather than a separate
discovery; Feuerbach’s theorem, that it touches the incircle and the three
excircles, concerns a circle whose centre the line supplies. And the vector
argument is a template: any point produced as a fixed affine combination of the
vertices can be tested for collinearity by linear algebra. Kimberling’s
encyclopedia of triangle centres is largely a catalogue of these combinations,
and the Euler line is the first non-trivial line in it.

### The connections

**[043](#w043)** gives Ceva’s criterion for three cevians to meet, which is what
certifies that the altitudes have a common point at all: in the triangle above
the feet divide the sides in ratios $2$, $3/2$ and $1/3$, whose product is $1$.
**[035](#w035)** carries the extended law of sines $a/\sin A = 2R$, and the same
$R$ fixes the nine-point radius at half its value. **[033](#w033)** is the
distance formula: locating $O$ by requiring equal distances to the three
vertices is Pythagoras applied three times.

### The reflection

The theorem’s content is a ratio, not an alignment. Many points fall on a line by
accident of a diagram; here the spacing is fixed for every triangle, so $O$, $G$
and $H$ carry only two independent pieces of information between them. No
triangle can disturb the proportions.
