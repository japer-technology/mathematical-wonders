---
id: '131'
slug: gauss-bonnet-theorem
title: Gauss–Bonnet theorem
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
  kind: mixed
  latex: \int K dA + \text{boundary terms} = 2\pi \chi
  source: ∫ K dA + boundary terms = 2πχ
  confidence: medium
  notes:
  - 'left in math mode as variables: dA'
symbols:
- symbol: K
  meaning: the Gaussian curvature of the surface at a point
  status: unverified
- symbol: dA
  meaning: the area element of the surface, so that the curvature is integrated over area
  status: unverified
- symbol: k_g
  meaning: the geodesic curvature of the boundary curve, its bending measured within the surface
  status: unverified
- symbol: ds
  meaning: the element of arc length along the boundary
  status: unverified
- symbol: ∂M
  meaning: the boundary of the surface M
  status: unverified
- symbol: χ
  meaning: the Euler characteristic of the surface
  status: unverified
- symbol: g
  meaning: the genus, the number of handles, with χ equal to two minus twice the genus
  status: unverified
- symbol: δ_v
  meaning: the angle defect at a vertex v of a polyhedron, a full turn minus the face angles meeting there
  status: unverified
- symbol: R
  meaning: the radius of the sphere in the geodesic-triangle example
  status: unverified
connection: "curvature spread over a surface ↔ the number of holes it encloses"
payoff: "A way to predict a closed surface's total curvature from its hole count alone"
connections:
- '129'
- '130'
- '141'
sources: []
status: editorial-review
accessibility:
  spoken: The total of Gaussian curvature over a surface, plus the turning of its
    boundary measured within the surface, equals two pi times the Euler characteristic.
  equations:
  - alt: The integral of Gaussian curvature over the surface equals two pi times the
      Euler characteristic minus the sum of the angle defects at the vertices.
    note: the defect identity derived from a triangulation
  - alt: The area of a geodesic triangle equals the square of the sphere’s radius multiplied
      by the amount by which its three angles exceed pi.
    note: the spherical triangle formula used in the worked example
  equations:
    - alt: "The Gauss-Bonnet equality: the integral of the Gaussian curvature over the surface equals two pi times the Euler characteristic, minus the sum of the angle defects."
    - alt: "The triangle-area form: the area A equals R squared times alpha plus beta plus gamma minus pi."
  status: auto
editorial:
  imported: false
  word_count: 1064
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
  - the attribution of the geodesic-triangle case to Gauss (Disquisitiones generales, 1827) and of the boundary extension to Bonnet (1848) was checked against the recorded works and confirmed
  - the curvature formula for the standard torus is quoted without deriving it from the metric; the formula itself was checked and is correct
  - claims c1 and c5 carry no bibliography basis; dyck1888 and docarmo1976 are now recorded in the bibliography
  - the corner terms of the triangulation derivation are implicit rather than written out; the derivation itself was checked and the cancellation is correct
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

Take a sphere and deform it: dent one side, pull out a bulge, flatten a patch.
The Gaussian curvature at a point swings wildly, and no two points need agree.
Add up all the curvature over the surface, and the total is $4\pi$, exactly as
for the perfect sphere.

Do the same to a torus and the total is exactly 0, however lumpy it is made.
Curvature can be moved, concentrated or cancelled, but its total is fixed
before the deformation begins, and what fixes it is a count of holes.

### The expression

The expression is an identity, not a definition. On the left, Gaussian
curvature $K$ is integrated over the surface against the area element $dA$,
and a second integral runs along the boundary, measuring how the boundary
curve bends within the surface. On the right sits $2\pi$ times the Euler
characteristic.

For a closed surface the second integral is absent, and the statement is that
the total curvature is $2\pi\chi$. When a boundary is present its geodesic
curvature $k_g$ enters, measured with respect to the surface rather than to
the surrounding space. The surface must be compact, orientable and smooth
enough for curvature to exist, with a piecewise smooth boundary; a polyhedral
corner needs its own angle term, which is how the older statement about
polyhedra fits inside this one.

### The meaning

Curvature behaves like a conserved charge with a bookkeeping rule. Each patch
carries a density, $K\,dA$, which may be rearranged at will. The total is not
free: $4\pi$ on the sphere, 0 on the torus, $-4\pi$ on a surface with two
handles.

That sentence reads as a set of prohibitions. A surface with genus at least 2
must have negative curvature somewhere, because its total is negative. Only
the sphere, among closed orientable surfaces, admits a metric with $K>0$
everywhere.

The discrete version is easier to see: on a polyhedron the curvature sits at
the vertices as an angle defect, so a cube’s corner is short of a full turn by
$\pi/2$ and eight such corners account for $4\pi$.

### The symbols

$K$ is Gaussian curvature and $dA$ the area element of the surface. The symbol
$\partial M$ denotes the boundary of the surface $M$, $k_g$ its geodesic
curvature, and $ds$ arc length along it. $\chi$ is the Euler characteristic
and $g$ the genus, so $\chi=2-2g$ for a closed orientable surface. $\alpha$,
$\beta$, $\gamma$ are the interior angles of a geodesic triangle on a sphere
of radius $R$, and $\delta_v$ is the angle defect at a vertex $v$.

### The discovery

Gauss proved the local statement for geodesic triangles in the same memoir of
1827 that contains the Theorema Egregium: the excess of the angles over $\pi$,
times the square of the radius, is the area. That is already an integral of
curvature, on a special region.

Bonnet extended the account to a boundary curve that is not geodesic, which is
where the geodesic curvature term enters. The global version, with $\chi$ on
the right, required the nineteenth century’s slow clarification of what a
surface is and when two count as the same. The attributions and dates in that
sequence were checked against the recorded works on 2026-11-27; the theorem’s
internal logic does not depend on them.

### The insight

The mechanism is that curvature is a derivative. The quantity $K\,dA$ is the
exterior derivative of a one-form built from the surface’s connection, so its
integral over a region equals an integral over the boundary. This is a
Stokes-type statement, and the $k_g$ term is the boundary term Stokes
predicts.

The elementary version is more convincing. Triangulate into $F$ triangles, $E$
edges and $V$ vertices, and add all the angles. Each triangle contributes
$\pi$ plus the curvature inside it, so the sum is $\pi F+\int_M K\,dA$. Each
vertex contributes a full turn minus its defect, so the same sum is $2\pi
V-\sum_v\delta_v$. Two relations close the argument: every edge belongs to two
triangles, so $3F=2E$, and Euler gives $V-E+F=\chi$, hence $F=2V-2\chi$.
Substituting turns $\pi F$ into $2\pi V-2\pi\chi$, and the vertex terms
cancel:

$$
\int_M K\,dA=2\pi\chi-\sum_v\delta_v .
$$

For a polyhedron the smooth curvature vanishes and the defects carry the whole
total.

### The demonstration

Take a sphere of radius $R$ and three geodesic arcs meeting at interior angles
$\alpha$, $\beta$, $\gamma$. The region is a disc, so $\chi=1$ and the
boundary is geodesic, which kills the $k_g$ term. Gauss–Bonnet then reads

$$
A=R^{2}\left(\alpha+\beta+\gamma-\pi\right).
$$

The octant of the unit sphere is bounded by three great circles meeting at
right angles, so the bracket is $\pi/2$ and the predicted area is $\pi/2$, one
eighth of $4\pi$. With $R=2$ the same triangle has area $4\cdot\pi/2=2\pi$,
one eighth of $16\pi$.

Now count defects. A cube has eight corners, each with three right angles:
$\delta=2\pi-3\pi/2=\pi/2$ at every one, so the total is $4\pi=2\pi\chi$. A
tetrahedron has four corners with three angles of $\pi/3$, so $\delta=\pi$ and
the total is again $4\pi$. The defect sum answers a topological question with
local angle measurements.

A torus shows the cancellation directly. On the standard torus with tube
radius $a$ and centre distance $R$, the curvature is
$K=\cos\varphi/(a(R+a\cos\varphi))$ at angle $\varphi$ round the tube, and the
area element is $a(R+a\cos\varphi)\,d\varphi\,d\theta$. Their product is
$\cos\varphi\,d\varphi\,d\theta$, which integrates to 0 over the full ranges
of $\varphi$ and $\theta$: positive on the outer half, negative on the inner
half, exactly balanced.

### The significance

The theorem constrains which shapes are possible: among closed orientable
surfaces only the sphere admits positive curvature everywhere, and every
surface of genus 2 or more must bend negatively somewhere.

It also opened a route from geometry to algebraic topology: the curvature
integrand is the prototype of a characteristic class, the Euler class that
integrates to $\chi$, and later constructions express other invariants as
curvature integrals.

In physics the same identity organises string perturbation theory, where the
sum over worldsheet topologies is weighted by $\chi=2-2g$. In computing, the
defect formula is the standard curvature estimator on a triangle mesh, and on
a polyhedron it is exact.

### The connections

**[129](#w129)** supplies the right-hand side: $\chi$ is computed as $V-E+F$,
and the same integer that answers a question about corners and faces is what
the curvature integral must equal.

**[130](#w130)**, the Theorema Egregium, makes the left-hand side legitimate:
$K$ is intrinsic, so the integral depends only on the metric, not on how the
surface sits in space.

**[141](#w141)**, the generalised Stokes theorem, is the machine underneath:
the boundary integral of geodesic curvature is a Stokes boundary term, and
Gauss–Bonnet is the case where the result is a purely topological number.

### The reflection

Curvature cannot be ironed out of a sphere, only redistributed. A closed
surface admits a flat metric precisely when its Euler characteristic is zero,
which is why the torus can be drawn as a flat parallelogram and the sphere
cannot be flattened at all. The theorem turns a local measurement into a
census.