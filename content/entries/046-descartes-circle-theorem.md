---
id: '046'
slug: descartes-circle-theorem
title: Descartes’ circle theorem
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
  latex: (k_{1}+k_{2}+k_{3}+k_{4})^{2} = 2(k_{1}^{2}+k_{2}^{2}+k_{3}^{2}+k_{4}^{2})
  source: (k₁+k₂+k₃+k₄)² = 2(k₁²+k₂²+k₃²+k₄²)
  confidence: high
  notes: []
symbols:
  - symbol: k₁, k₂, k₃, k₄
    meaning: the signed curvatures of the four mutually tangent circles, each the reciprocal of a signed radius
    status: unverified
  - symbol: k
    meaning: a single curvature, written without a subscript when the argument is general
    status: unverified
  - symbol: r
    meaning: an ordinary radius, always positive, so that a curvature is plus or minus one over r
    status: unverified
  - symbol: d
    meaning: the distance between the centres of two circles, compared with a sum of radii to test tangency
    status: unverified
  - symbol: s
    meaning: the semiperimeter of the triangle formed by the centres of three mutually tangent circles
    status: unverified
connection: "tangency ↔ a quadratic in reciprocal radii"
payoff: "The move to curvatures that makes four-circle tangency an exact quadratic, generating exactly listable Apollonian packings"
connections:
  - '033'
  - '037'
  - '038'
sources: []
status: editorial-review
accessibility:
  spoken: The sum of the four curvatures, squared, equals twice the sum of the four squared curvatures, where each curvature is the reciprocal of a circle’s signed radius.
  equations:
    - alt: Two plus two plus three minus one, all squared, equals thirty-six, and twice the sum of four, four, nine and one is also thirty-six.
      note: the worked configuration of three inner circles and one enclosing circle
    - alt: The unknown fourth curvature squared, minus twice the sum of two, two and three times that curvature, plus twice the sum of four, four and nine minus the square of seven, equals zero.
      note: the quadratic obeyed by a circle tangent to three given ones
  status: auto
editorial:
  imported: false
  word_count: 1152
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
    - the attribution to Descartes’ 1643 correspondence and the priority of the later restatements need checking against primary sources
    - the sphere-packing and integer-curvature claims need an independent number-theory review, now recorded in the bibliography as lagarias2002 and graham2003
    - claim c6 now rests on koebe1907; claims c1 to c5 lack bibliography sources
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

Three coins pushed together so that each touches the other two leave a curved
triangular gap, and the coin that fills it has a radius a little under a sixth
of theirs. Assign each circle the reciprocal of its radius, and the condition
for four circles to be mutually tangent becomes one quadratic equation among
four numbers. It is an identity, not an estimate: it holds at every scale. It
also runs backwards. Fix three tangent circles and the equation becomes a
quadratic in the fourth curvature, so that curvature has at most two possible
values — the circle wedged into the gap, and the circle that swallows the other
three.

### The expression

The formula is an identity among four numbers. Each $k_i$ is the signed
curvature of one circle, the reciprocal of its radius, taken negative when the
circle encloses the other three instead of lying beside them. The square of the
total curvature equals twice the sum of the four squared curvatures. No centre,
angle or distance appears: tangency has become arithmetic.

It applies only to configurations that exist: the circles touch pairwise at
distinct points, no two are concentric, and the enclosing circle carries the
negative sign. There the equation is an equality. A line counts as a circle of
curvature zero, and the identity survives it.

### The meaning

Curvature measures how sharply a circle turns, and it is the variable in which
tangency is simplest, because tangency compares radii. Two circles are
externally tangent exactly when the distance between their centres equals the
sum of their radii; divide through by the radii and the condition becomes one
on curvatures.

The identity then reads as a constraint: the admissible quadruples lie on a cone
in four dimensions. In practice it is a tool: three circles determine the fourth,
and the determination is mild — a quadratic, so two answers. The positive root
is the circle in the gap, the negative root the circle around the outside.

### The symbols

$k_1$ to $k_4$ are signed curvatures, the sign recording orientation: the
enclosing circle is negative, the three inside it positive. $r$ is the ordinary
radius, always positive, so a curvature is $\pm 1/r$. Unsubscripted $k$ is any
one curvature; in the quadratic of the demonstration $k_4$ is the unknown. $d$
is the distance between two centres, tested against a sum of radii. In the
connection to Heron’s formula, $s$ is the semiperimeter of the triangle of
centres. Curvature has units of inverse length, and the identity is homogeneous
of degree two, so it survives a change of units.

### The discovery

The relation is usually attributed to René Descartes, in correspondence with
Princess Elisabeth of Bohemia in 1643. The date and the wording need checking
against the letters, and the recorded works have not yet been checked against them. It then
left the record for a long stretch, and was rediscovered more than once before
the chemist Frederick Soddy published a verse version in *Nature* in 1936 and
called the curvature a bend. The circles are still sometimes named after him.
Which of the earlier restatements has priority is a question this entry does not
settle.

### The insight

Why curvature rather than radius? Write tangency as a statement about squared
distances: circles with signed radii $r_i$ and $r_j$ and centres $c_i$ and
$c_j$ touch when $|c_i-c_j|^2 = (r_i+r_j)^2$. The right side is quadratic in the
radii and the left is quadratic in the coordinates, so the six equations, one
for each pair, are quadratic throughout. Eliminating the centres between them
leaves a condition on the four curvatures alone, quadratic at lowest degree.
This is a sketch; the elimination is asserted, not carried out.

Two properties pin that condition down. It must be symmetric, because no circle
is distinguished, and homogeneous of degree two, because doubling every
curvature preserves the statement. Symmetric homogeneous quadratics in four
variables are spanned by two expressions, $\sum k_i^2$ and $(\sum k_i)^2$, so
the survivor is a fixed mixture. One configuration fixes it: two parallel lines
and two equal circles between them, curvatures $k$, $k$, $0$, $0$. There
$(\sum k)^2 = 4k^2$ and $2\sum k^2 = 4k^2$, so the constant is $2$.

### The demonstration

Begin with a configuration. Take the unit circle, two circles of radius $1/2$
centred at $(1/2,0)$ and $(-1/2,0)$, and one of radius $1/3$ centred at
$(0,2/3)$. The half-circles are $1$ apart, and $1/2+1/2=1$. Each is $5/6$ from
the third centre, and $1/2+1/3=5/6$. Each is $1/2$ from the origin, and
$1-1/2=1/2$; the third is $2/3$ from it, and $1-1/3=2/3$.

The curvatures are $2$, $2$, $3$ and $-1$, and the identity gives

$$
(2+2+3-1)^{2}=36=2(4+4+9+1),
$$

so the configuration passes.

Drop the enclosing circle and ask which circle touches all three inner ones.
With $k_4$ the unknown curvature,

$$
k_4^{2}-2(2+2+3)k_4+\left(2(4+4+9)-(2+2+3)^{2}\right)=0,
$$

that is $k_4^{2}-14k_4-15=0$, whose roots are $15$ and $-1$. The root $-1$
returns the unit circle. The root $15$ is a circle of radius $1/15$ centred at
$(0,4/15)$, and its tangencies can be checked without the formula: the distance
to $(1/2,0)$ is $\sqrt{1/4+16/225}=17/30$, and $1/2+1/15=17/30$; the distance
to $(0,2/3)$ is $2/3-4/15=2/5$, and $1/3+1/15=2/5$. It lies inside the unit
circle because $4/15+1/15=1/3<1$.

Replacing one curvature by the other root continues the process. From
$(2,2,3,-1)$, replacing the enclosing circle gives $15$; replacing a circle of
curvature $2$ gives $2(2+3-1)-2=6$. Starting from integers, the arithmetic never
leaves them, which is the observation behind the integral Apollonian packings.

### The significance

Because the fourth curvature comes from the other three by a fixed rule, an
integer quadruple generates further integer quadruples indefinitely, and the
resulting gasket is one of the few fractal packings whose curvatures can be
listed exactly rather than estimated. A 2003 paper by Graham, Lagarias,
Mallows, Wilks and Yan studied which integers occur. In three dimensions the
same argument gives $(\sum k)^2 = 3\sum k^2$ for five mutually tangent spheres;
Koebe’s theorem adds that every planar graph is the tangency graph of some
circle packing.

### The connections

**[033](#w033)** supplies the distance formula behind every tangency test
here: the three equations relating the centres are Pythagoras applied three
times. **[037](#w037)** gives the area of the triangle of centres from its
three side lengths, which are $r_1+r_2$, $r_2+r_3$ and $r_3+r_1$; with
$s = r_1+r_2+r_3$ the area is $\sqrt{r_1r_2r_3s}$, which for the configuration
above is $\sqrt{1/9}=1/3$, matching half the base times the height.
**[038](#w038)** defines area in terms of $r$, while the theorem uses the
reciprocal: curvature is the reciprocal of the length that the area formula
squares.

### The reflection

The identity does not turn circles into numbers. It shows that four circles
which touch have only three degrees of freedom among their curvatures, and
that the fourth is fixed by a quadratic whose coefficients are the other three.
The gap between three coins is not a shape to be estimated; it is the positive
root of an equation.
