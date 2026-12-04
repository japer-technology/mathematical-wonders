---
id: '130'
slug: gauss-theorema-egregium
title: Gauss’s Theorema Egregium
part:
  numeral: IX
  slug: topology
  title: Topology & Deep Geometry
discipline: topology
themes:
- topology
- geometry
- invariants
expression:
  kind: math
  latex: 'K\ \text{determined by}\ E,\ F,\ G'
  source: Gaussian curvature is intrinsic
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: K
  meaning: the Gaussian curvature at a point of a surface, the product of the two principal curvatures
  status: unverified
- symbol: κ₁, κ₂
  meaning: the principal curvatures at a point, the largest and smallest bending of curves through it
  status: unverified
- symbol: E, F, G
  meaning: the coefficients of the first fundamental form, the inner products of the coordinate tangent vectors
  status: unverified
- symbol: L, M, N
  meaning: the coefficients of the second fundamental form, built from the unit normal
  status: unverified
- symbol: r
  meaning: the geodesic radius of a small disc drawn on a surface
  status: unverified
- symbol: s
  meaning: arc length along a meridian of a surface of revolution
  status: unverified
- symbol: θ
  meaning: the angle around the axis of a surface of revolution
  status: unverified
- symbol: R
  meaning: the radius of a sphere or of the generating circle of a torus
  status: unverified
connection: "how a surface bends in space ↔ what a ruler laid on the surface can measure"
payoff: "The reason a flat map of the earth cannot preserve every distance"
connections:
- '131'
- '129'
- '144'
sources: []
status: editorial-review
accessibility:
  spoken: The Gaussian curvature of a surface can be determined entirely from measurements
    of distance and angle made within the surface itself.
  equations:
  - alt: The area of a small geodesic disc equals pi times the square of its radius,
      multiplied by one minus the curvature times the square of the radius divided by
      twelve.
    note: the area test for curvature, to leading order
  - alt: The metric of a surface of revolution equals the square of the arc length element
      plus the square of the radius of the circle of latitude times the square of the
      angle element.
    note: the metric used in the worked example
  - alt: The Gaussian curvature equals minus one over the radius of latitude, multiplied
      by the second derivative of that radius with respect to arc length.
    note: the curvature formula for a surface of revolution
  equations:
    - alt: "The small-disc area: A equals pi r squared times one minus K r squared over twelve."
    - alt: "The line element of the surface of revolution: d s squared plus r of s squared times d theta squared."
    - alt: "The curvature formula: K equals minus one over r times the second derivative of r with respect to s."
  status: auto
editorial:
  imported: false
  word_count: 1082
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
  - the date and title of Gauss's memoir were checked (presented to the Royal Society of Göttingen on 8 October 1827 and printed in 1828, Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores 6, 99–146)
  - the derivation of the area formula for a geodesic disc is quoted to leading order; the expansion was checked numerically against the exact spherical value and agrees to six significant figures, but a full formal derivation remains to be shown
  - the worked example omits the Christoffel symbol calculation that produces the curvature formula; the formula itself was checked and is correct
  - claim c3 carries no bibliography basis; docarmo1976 is now recorded in the bibliography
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

A sheet of paper is flat, and it stays flat in the only sense a printer cares
about: you can roll it into a cylinder or twist it into a cone without
stretching it anywhere. You cannot wrap it smoothly round a ball. Nothing in
the paper’s own measurements forbids the attempt — every patch of paper is
indistinguishable from every other patch — and yet the ball refuses it.

The obstruction is a curvature the paper can compute from inside itself. Gauss
thought that surprising enough to give the result the name it still carries:
the remarkable theorem.

### The expression

The expression is a proposition rather than an equation: Gaussian curvature is
intrinsic. It quantifies over smooth surfaces in space and says that a
quantity defined by how a surface sits there coincides with one determined by
its metric.

The proposition is a theorem, proved, not a conjecture: an identity between
two definitions that look independent. The extrinsic definition measures how
the surface bends in space: cut it with planes through a point, record each
resulting curve’s curvature, and multiply the largest by the smallest. The
intrinsic definition uses only the first fundamental form — the rule giving
the length of every curve on the surface and the angle between two. Gauss’s
theorem says the second determines the first.

Two surfaces that are locally isometric, agreeing in every length and angle,
therefore have equal curvature at corresponding points, provided both are
smooth enough for second derivatives to exist.

### The meaning

Curvature becomes a local measurement of area. On a sphere both principal
curvatures are positive, so $K>0$: a small region has less area than a flat
one of the same radius. On a saddle one curvature is positive and one
negative, so $K<0$: there is more area than flat. On a cylinder one principal
curvature is zero, so $K=0$, and the same holds on a cone away from its tip,
which is why paper rolls into both without protest.

The measurement that makes this operational is a disc. Draw a circle of
geodesic radius $r$ and measure the area $A$ it encloses. To leading order

$$
A=\pi r^{2}\left(1-\frac{K r^{2}}{12}\right).
$$

The shortfall or excess is proportional to curvature, so a two-dimensional
surveyor with a tape measure can determine the curvature of its world and
needs nothing outside it.

### The symbols

$K$ is the Gaussian curvature at a point, and $\kappa_1$, $\kappa_2$ are the
principal curvatures there, with $K=\kappa_1\kappa_2$. The coefficients $E$,
$F$, $G$ of the first fundamental form are the inner products of the
coordinate tangent vectors of a parametrisation; $L$, $M$, $N$ belong to the
second fundamental form, built from the unit normal, and in those terms
$K=(LN-M^{2})/(EG-F^{2})$. The symbol $r$ is a geodesic radius measured along
the surface, while $s$ is arc length along a meridian of a surface of
revolution and $\theta$ the angle around its axis.

### The discovery

Gauss presented the theorem in October 1827 and it was printed in 1828, in a
Latin memoir on the general theory of curved surfaces, and the name he gave it
is still in use. The date and title were checked against the recorded works on
2026-11-27; the attribution to Gauss was never in doubt.

What the theorem did to geometry is easier to describe than to date. Curvature
had been a property of a surface within space; afterwards it was a property of
a metric, which needs no surrounding space to be defined. Riemann extended the
idea to spaces of any dimension, and general relativity made it physical: the
curvature of spacetime is intrinsic, and no embedding space is needed.

### The insight

The mechanism is an elimination. The Christoffel symbols, which say how to
differentiate a vector field along the surface, are built from the metric
coefficients and their first derivatives, so an inhabitant can compute them.
The second fundamental form is defined extrinsically, using the normal; but
its determinant can be rewritten in terms of the metric, the Christoffel
symbols and their derivatives. The normal drops out of the final expression,
and what remains depends on the metric alone.

In geodesic normal coordinates the metric is Euclidean to first order at the
chosen point, and curvature appears at second order as the coefficient of the
quadratic term. Curvature is the obstruction to flattening a metric beyond
first order, and an obstruction stated in the metric is intrinsic by
construction.

### The demonstration

Parametrise a surface of revolution by arc length $s$ along a meridian and
angle $\theta$ around the axis. If $r(s)$ is the radius of the circle of
latitude at height $s$, the metric is

$$
ds^{2}+r(s)^{2}\,d\theta^{2}.
$$

Nothing in it refers to the axis. For a metric of this shape the Gaussian
curvature is

$$
K=-\frac{1}{r}\frac{d^{2}r}{ds^{2}}.
$$

Three checks. A sphere of radius $R$ has $r(s)=R\cos(s/R)$, so $r''=-r/R^{2}$
and $K=1/R^{2}$. A cylinder has $r$ constant, so $K=0$. A cone has $r$ falling
linearly with $s$, so $r''=0$ and again $K=0$, which is why a flat sheet
becomes a cone without stretching.

The same curvature can be measured by area. On a sphere of radius 2, a
geodesic disc of radius 0.2 has area $2\pi R^{2}(1-\cos(0.2/R))=0.12555902$,
while $\pi r^{2}(1-r^{2}/(12R^{2}))=0.12555899$. The two agree to six
significant figures. Inverting the leading formula on the measured area
returns $K=0.2499$, against the true value $1/R^{2}=0.25$.

### The significance

Map-making is the immediate casualty. A sphere of radius $R$ has $K=1/R^{2}$
everywhere, a plane has $K=0$, and an isometry preserves $K$, so no flat map
of the earth can preserve all distances. Every projection must distort
lengths, areas or angles; the theorem says why the choice cannot be avoided.

Engineering is the second. A sheet with $K=0$ bends without stretching, which
is why paper forms cylinders and cones easily and why a curved shell resists
bending: changing $K$ requires stretching the material, and stretching costs
energy.

The third consequence is general: the theorem licensed the study of spaces
whose curvature is defined by their own metric, with no embedding in a larger
one. Riemannian geometry is that study.

### The connections

**[131](#w131)**, Gauss–Bonnet, integrates this curvature: the total of $K$
over a closed surface equals $2\pi\chi$, so the local quantity has a
topological sum.

**[129](#w129)** supplies that sum’s value from a count of cells, and the
genus which fixes the count also fixes how much curvature the surface must
carry.

**[144](#w144)** follows the line further: Ricci flow evolves a metric by its
own curvature, a procedure that presupposes curvature belongs to the metric
rather than to a picture.

### The reflection

After the theorem, “curved” is a statement about a ruler rather than about a
picture. An inhabitant of a surface can measure $K$ and so tell a sphere from
a plane; it cannot tell whether its world is embedded in a larger space, or
how. That distinction separates nineteenth-century geometry from what
followed.