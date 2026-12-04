---
id: '135'
slug: hairy-ball-theorem
title: Hairy-ball theorem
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
  latex: '\nexists\,v:S^{2}\to TS^{2}\ \text{continuous, nowhere zero}'
  source: no nowhere-zero continuous tangent vector field on even-dimensional spheres
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: S^{n}
    meaning: the unit n-sphere, the set of points at distance one from the origin in n plus one dimensional space
    status: unverified
  - symbol: m
    meaning: a non-negative integer, so that 2m is the even dimension named in the statement
    status: unverified
  - symbol: v
    meaning: a continuous tangent vector field on a sphere, assigning a tangent vector to each point
    status: unverified
  - symbol: x
    meaning: a point of the sphere, and also one coordinate of a point in three-space
    status: unverified
  - symbol: χ
    meaning: the Euler characteristic of a closed surface, equal to 2 for every even-dimensional sphere
    status: unverified
  - symbol: p
    meaning: a point of the three-sphere, written with four coordinates
    status: unverified
connection: "a continuous field of arrows lying flat on a sphere ↔ a forced point where the arrows vanish"
payoff: "The accounting rule that turns a field's zero count into the surface's own Euler characteristic"
connections:
  - '129'
  - '134'
  - '140'
sources:
- hopf1927
- poincare1881
status: editorial-review
accessibility:
  spoken: No continuous field of arrows lying flat on an even-dimensional sphere can avoid vanishing somewhere, so at least one point must carry the zero arrow.
  equations:
    - alt: The field on the sphere assigns to the point with coordinates x, y and z the vector with components minus y, x and zero, which is tangent everywhere and vanishes only at the two poles.
      note: rotation field used in the worked example
    - alt: The field on the three-sphere assigns to the point with coordinates p one to p four the vector with components minus p two, p one, minus p four and p three, which is tangent everywhere and never vanishes on the sphere.
      note: shows that odd-dimensional spheres can be combed
  status: auto
editorial:
  imported: false
  word_count: 1026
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
    - "wave 4 verification (2026-11-27): Hopf's paper was checked from the printed text (received 11 August 1925, published Math. Ann. 96, 1927, 225-250); the paper credits Poincare with the surface case and Brouwer with the sphere case; the record's submission year is 1925, and the popular citation year 1926 explains the display"
    - the origin and first appearance of the name hairy-ball theorem are not established here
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

Weather maps draw wind as a field of arrows lying flat against the Earth.
Wherever you look, the arrow points along the ground and never into the sky. The
hairy-ball theorem says that some point of the globe must carry the zero arrow,
and it says so without knowing anything about air.

The local picture gives no warning. Over a patch small enough to sit inside a
disc, all the arrows can point the same way. What cannot be done is the whole
sphere at once, and the reason is not clumsy combing. The sphere carries a
number, its Euler characteristic, whose value is 2; a field with no zeros would
force that number to be 0.

### The expression

The expression is a proposition, not an equation. It quantifies over all
even-dimensional spheres $S^{2m}$ and asserts that every continuous tangent
vector field on such a sphere has at least one zero. The word every does the
work: one field that happens to have a zero proves nothing, and a field on
$S^{3}$ with no zero would not touch the claim about $S^{2}$, because the
dimension is part of the hypothesis.

Two conditions are easy to miss. The field must be tangent, so the arrows lie in
the plane touching the sphere at each point, and continuous, so they cannot jump
across an invisible seam. Parity is essential: odd-dimensional spheres can be
combed, and so can the torus, whose Euler characteristic is 0.

### The meaning

A tangent field chooses, at every point, a direction and a length inside the
tangent plane, without discontinuity. Read it as a flow: each point is pushed
along its arrow, and the push varies smoothly. A zero is where the flow stalls.

The theorem is then about accounting. Each zero has an integer index, recording
how many times the arrows wind around it: a source or a sink counts as $+1$, a
saddle as $-1$. The sum over all zeros depends only on the surface. For a sphere
it is $2$, and a field with no zeros would have sum $0$.

### The symbols

$S^{n}$ is the unit sphere in $\mathbb{R}^{n+1}$, so $S^{2}$ is the globe and
$S^{3}$ its three-dimensional analogue; $m$ is a non-negative integer and $2m$
the even dimension in the statement. $\mathbf{v}$ is the field, a continuous
assignment of a tangent vector $\mathbf{v}(x)$ to each point $x$, with tangency
meaning $\mathbf{v}(x)\cdot x = 0$. The index of an isolated zero is found by
restricting the field to a small circle around it and counting the winding of
the arrow. $\chi$ is the Euler characteristic, and the statement that the index
sum equals $\chi$ is the Poincaré–Hopf theorem.

### The discovery

The index of a singular point of a planar flow, and the sum of the indices, go
back to Poincaré’s work on differential equations in the 1880s. Hopf proved the
general theorem for manifolds in 1926, and the criterion that a closed manifold
admits a nowhere-zero field exactly when its Euler characteristic vanishes is
named after him. The two-dimensional case, the one the nickname invokes, was
within reach of Brouwer’s degree theory a decade earlier.

The name itself is a twentieth-century joke whose first appearance is unverified
here, so the 1926 date should be treated as provisional until those works are checked.

### The insight

Consider what happens to zeros while the field changes continuously. A zero of
index $+1$ cannot disappear, because the winding on a small circle around it is
an integer and an integer cannot vary continuously. Zeros can move, and a pair
of opposite indices can collide and annihilate, since $+1$ and $-1$ add to $0$.
What is impossible is a change in the total.

That is the mechanism: the total index is conserved, and Poincaré–Hopf identifies
the conserved value with a number computed from the surface alone. A field with
no zeros has total index $0$, so a surface with Euler characteristic 2 admits no
such field. The argument never inspects a particular combing, which is why no
amount of care evades it. It is the prototype of an obstruction argument.

### The demonstration

Take the sphere $S^{2}$ and the field that rotates each point about the vertical
axis,

$$
\mathbf{v}(x,y,z)=(-y,\,x,\,0).
$$

The dot product with $(x,y,z)$ is $-xy+xy+0=0$, so the field is tangent
everywhere, and it vanishes only where $x=y=0$, which on the sphere means the
two poles. Near the north pole use the chart
$(u,v)\mapsto(u,\,v,\,\sqrt{1-u^{2}-v^{2}})$; the field reads $(-v,\,u)$, a
quarter-turn rotation, of winding number $+1$. Near the south pole the
orientation-preserving chart
$(u,v)\mapsto(u,\,-v,\,-\sqrt{1-u^{2}-v^{2}})$ makes the field read $(v,\,-u)$,
again a quarter turn and again index $+1$. The indices sum to 2, which is
$\chi(S^{2})$.

The odd case shows why parity matters. On $S^{3}$, embedded in $\mathbb{R}^{4}$,
put

$$
\mathbf{v}(p_1,p_2,p_3,p_4)=(-p_2,\,p_1,\,-p_4,\,p_3).
$$

The dot product with $p$ is $-p_1p_2+p_1p_2-p_3p_4+p_3p_4=0$, so the field is
tangent, and it vanishes only at the origin, which is not on the sphere. So
$S^{3}$ combs perfectly, and the difference is arithmetic: $\chi(S^{n})$ is $2$
for even $n$ and $0$ for odd $n$.

### The significance

The index sum makes a geometric question numerical, and the number can be
computed from a triangulation or from the critical points of a height function.
That is the prototype of obstruction theory: a local construction that cannot be
globalised, with the failure measured by a cohomology class. For the tangent
bundle the class is the Euler class, whose evaluation on the fundamental class is
exactly $\chi$.

The consequences reach outside topology. A steady horizontal wind on a spherical
planet must have a stagnation point, whatever drives it, provided the flow is
continuous and stays on the surface; real wind is neither. In cartography and
computer graphics, a continuous field of tangent frames on a sphere must have
singularities, which is why every spherical map projection carries seams or
poles.

### The connections

**[129](#w129)** defines the Euler characteristic, and the index sum is one of
the two ways that number earns its keep. **[134](#w134)** is the other
degree-theoretic theorem about spheres, and its proof counts preimages of a map
of spheres in the same spirit. **[140](#w140)** explains Poincaré
duality, which makes the Euler class a well-defined element of $H^{n}(M)$ rather
than a numerical accident of one field.

### The reflection

The theorem does not say that combing a sphere is difficult. It says that the
count of zeros is fixed before any combing begins. The cowlick is not a failure
of technique; it is the sphere reporting its own Euler characteristic.
