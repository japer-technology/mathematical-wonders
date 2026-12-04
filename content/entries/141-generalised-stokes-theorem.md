---
id: '141'
slug: generalised-stokes-theorem
title: Generalised Stokes theorem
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
  latex: \int _{\partial M} \omega = \int _{M} d\omega
  source: ∫_{∂M} ω = ∫_M dω
  confidence: high
  notes: []
symbols:
  - symbol: M
    meaning: the region integrated over, an oriented manifold with boundary of dimension n
    status: unverified
  - symbol: ∂M
    meaning: the boundary of M, of dimension n minus one, carrying the orientation induced by an outward normal
    status: unverified
  - symbol: ω
    meaning: a smooth differential form of degree n minus one on M, the integrand on the left
    status: unverified
  - symbol: dω
    meaning: the exterior derivative of omega, a form of degree n, the integrand on the right
    status: unverified
  - symbol: d
    meaning: the exterior derivative operator, which raises the degree of a form by one
    status: unverified
  - symbol: n
    meaning: the dimension of the region M
    status: unverified
connection: "an integral over a region ↔ an integral over the region’s boundary"
payoff: "The reason four classical theorems are one, and a way to trade region integrals for rim integrals"
connections:
  - '131'
  - '139'
  - '140'
sources: []
status: editorial-review
accessibility:
  spoken: The integral of omega over the boundary of M equals the integral of d omega over M; that is, a form integrated over a region’s edge equals its exterior derivative integrated over the whole region.
  equations:
    - alt: The integral over the boundary of the unit square of x with respect to y equals the integral from zero to one of one with respect to t, which is one, and equals the area of the square.
      note: the worked example on the unit square
    - alt: The integral round the unit circle of minus y with respect to x plus x with respect to y equals the integral from zero to two pi of one with respect to t, which is two pi, twice the area of the disc.
      note: the circulation example on the disc
  status: auto
editorial:
  imported: false
  word_count: 1175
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
    - the Thomson–Stokes 1854 transmission is documented in Katz (1979), but that source is now in research/references.bib (key katz1979, added 2026-11-27)
    - the general form is usually credited to Goursat (1917), building on Volterra (1889) and Poincaré (1899); the entry's attribution to Cartan compresses several partial statements and needs a history review
    - the partition-of-unity step in the proof sketch is asserted rather than carried out
    - claims c1 to c4 lack a supporting source; a modern manifolds textbook (key lee2012, added 2026-11-27) would close them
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

Stretch a soap film across a wire loop and let a fluid flow past. The
circulation around the wire equals the total vorticity through the film, and
the film’s shape does not enter the answer. Replace the flat film with a
bulging bag: the number holds, though the bag’s area and curvature change
wildly.

Odder still, the same sentence with nouns substituted is the fundamental
theorem of calculus, Green’s theorem, the divergence theorem and the classical
Stokes theorem.

### The expression

The displayed statement is an identity between two integrals, true for every
admissible form, not an equation to be solved. $M$ is an oriented manifold of
dimension $n$ with boundary, and $\omega$ a smooth form of degree $n-1$. On
the left $\omega$ is integrated over $\partial M$, of dimension $n-1$; on the
right its exterior derivative $d\omega$, of degree $n$ like the region itself,
is integrated over $M$.

The hypotheses matter. $M$ must be orientable, and $\partial M$ carries the
induced orientation: an outward normal first, then a positive basis of the
boundary. Smoothness makes $d\omega$ exist; compact support makes the
integrals converge. Without orientability neither side has a sign.

### The meaning

Differentiating inside and integrating over the rim are two accounts of one
operation. The exterior derivative raises a form’s degree by one; the boundary
lowers a region’s dimension by one. Each moves so as to preserve the pairing
between them: whatever the derivative does inside is accounted for, exactly,
at the edge.

The accounting is cancellation. On one cell the identity is the fundamental
theorem of calculus along a single coordinate, so the derivative’s integral
becomes a difference on two opposite faces. Add the cells and every interior
face is crossed twice, in opposite directions, and annihilates.

### The symbols

$M$ is the region, oriented, with boundary, of dimension $n$. $\partial M$ is
its boundary with the orientation just described. $\omega$ is a form of degree
$n-1$, locally a sum of terms $f\,dx_{i_1}\wedge\cdots\wedge dx_{i_{n-1}}$.
$d$ differentiates the coefficient and wedges: $d(f\,dx_I)=df\wedge dx_I$.
$d\omega$ is the resulting form of degree $n$. The two integral signs are
taken over the boundary and the interior respectively.

### The discovery

The name preserves an accident. The story usually told is that William Thomson
sent the result to Stokes in a letter and Stokes set it as a Cambridge prize
examination question in 1854, so the name stuck to the examiner. That
transmission needs the journal record; read the paragraph as unverified.

The general form has another lineage: Élie Cartan built the exterior calculus
from the 1890s onward, and with it this statement. Calling that one discovery
misrepresents the case, since the derivative, the wedge product and the
orientation conventions had to exist first.

### The insight

The theorem is not proved by finding a deep fact. It is proved by noticing
that $d$ was defined to make the statement true on a box. Take $M$ to be the
unit cube and $\omega=f\,dx_2\wedge\cdots\wedge dx_n$. Then
$d\omega=(\partial f/\partial x_1)\,dx_1\wedge\cdots\wedge dx_n$, and
integrating over the cube leaves the one-dimensional integral of
$\partial f/\partial x_1$ at each fixed value of the other coordinates. That is
the fundamental theorem of calculus, returning $f$ at the faces $x_1=1$ and
$x_1=0$ with opposite signs.

Gluing finishes the job: a shared face is crossed in opposite directions by
its two cells, so the contributions cancel, and the antisymmetry of the wedge
product is what makes the signs match. Applying the theorem twice gives
$\int_{\partial\partial M}\omega=0$, so $d^2=0$ and $\partial\partial M$ empty
are one fact from two sides.

### The demonstration

Take the unit square $M=[0,1]^2$ with the standard orientation and
$\omega=x\,dy$. Its derivative is $d\omega=dx\wedge dy$, so the right-hand
side is the area, $1$. Traverse the boundary anticlockwise: along the bottom
edge $y=0$ and $dy=0$, along the left edge $x=0$, along the top edge $dy=0$
again. Only the right edge contributes, where $x=1$ and $y$ runs from $0$ to
$1$:

$$
\int_{\partial M}x\,dy=\int_0^1 1\,dt=1 .
$$

Swapping the two variables gives $\omega=y\,dx$, whose right-hand side is $-1$
because $dy\wedge dx=-dx\wedge dy$; three edges again vanish, and the top
edge, traversed from $x=1$ to $x=0$, supplies $\int_1^0 1\,dx=-1$. The
agreement depends on the anticlockwise convention; reverse it and every sign
changes.

The classical reading is circulation. On the unit disc $D$ take
$\omega=-y\,dx+x\,dy$. Then $d\omega=2\,dx\wedge dy$ and the right-hand side
is twice the area, $2\pi$. On the boundary $x=\cos t$ and $y=\sin t$, so
$\omega=(\sin^2t+\cos^2t)\,dt=dt$, and

$$
\int_{\partial D}\omega=\int_0^{2\pi}dt=2\pi .
$$

Interior cancellation can be watched directly. Split the square along the
diagonal from $(0,0)$ to $(1,1)$: the lower triangle has boundary integral
$0+1-1/2$, the upper one $1/2+0+0$. The diagonal gives $-1/2$ to one and
$+1/2$ to the other, so the internal pieces annihilate. Shared edges cancel:
the theorem in miniature.

### The significance

Once forms exist, the theorem stops being a calculation and becomes part of
what integration on a manifold means. De Rham’s theorem converts it into an
invariant: closed forms modulo exact ones reproduce the cohomology of the
space, and the integral is the pairing that proves it. A closed form whose
integral over some cycle is nonzero cannot be exact, so integration detects
holes no local inspection can find.

For a smooth map between closed oriented manifolds of equal dimension, the
integral of a pulled-back volume form is the degree of the map times the
integral, which turns counting preimages into integration. Chern and Weil
showed invariant polynomials in a curvature form are closed, so their
integrals are topological; Gauss–Bonnet is the first case.

### The connections

**[131](#w131)**, Gauss–Bonnet, is a Stokes theorem in disguise: the curvature
of a closed surface integrates to $2\pi\chi$, and the usual proof pushes the
calculation to the boundary of a three-dimensional thickening where the extra
term is exact. **[139](#w139)** develops cohomology, which the identity turns
into an analytic object, since a closed form with a nonzero period cannot be
exact. **[140](#w140)**, Poincaré duality, is the same pairing read backwards,
because integrating over a boundary and integrating the derivative over the
chain agree.

### The reflection

What the theorem rules out is more useful than what it computes. Any quantity
that can be written as an exterior derivative integrates to a boundary term,
so it is blind to every change in the interior that leaves the boundary alone.
Flux through a closed surface is zero; a curl has no divergence; a loop
integral of a gradient vanishes.
