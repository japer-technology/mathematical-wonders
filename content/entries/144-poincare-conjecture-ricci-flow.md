---
id: '144'
slug: poincare-conjecture-ricci-flow
title: Poincaré conjecture and Ricci flow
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
  latex: '\pi_1(M)=1,\ M\ \text{closed},\ \dim M=3\ \Rightarrow\ M\cong S^{3}'
  source: simply connected closed 3-manifold ⇒ 3-sphere
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: M
    meaning: a closed three-manifold, the space under discussion
    status: unverified
  - symbol: π_1(M)
    meaning: the fundamental group of M, the group of loops based at a point counted up to contraction
    status: unverified
  - symbol: S^3
    meaning: the three-sphere, the set of unit vectors in four-dimensional space
    status: unverified
  - symbol: g(t)
    meaning: a one-parameter family of Riemannian metrics on M, evolving under Ricci flow
    status: unverified
  - symbol: Ric
    meaning: the Ricci curvature tensor of the metric, the trace of the Riemann curvature
    status: unverified
  - symbol: R
    meaning: the scalar curvature, the trace of the Ricci tensor
    status: unverified
  - symbol: t
    meaning: the flow parameter, not a spatial coordinate
    status: unverified
connection: "a loop-shrinking condition ↔ the whole shape of a three-dimensional space"
payoff: "A procedure, run-cut-cap-repeat on Ricci flow, that settles a century-old shape question"
connections:
  - '137'
  - '138'
  - '140'
sources: []
status: editorial-review
accessibility:
  spoken: If a closed three-dimensional space has the property that every loop inside it can be shrunk to a point, then that space is the three-dimensional sphere.
  equations:
    - alt: The derivative of the square of the radius with respect to the flow parameter is minus four, so the square of the radius at time t is the initial square minus four t.
      note: the shrinking round sphere under Ricci flow
  status: auto
editorial:
  imported: false
  word_count: 1281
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
    - the sequence from Poincaré’s 1904 complement through Smale (1961), Freedman (1982), Hamilton (1982) and Perelman (2002–2003) is verified against the literature; Smale, Freedman and Hamilton have no recorded source in research/references.bib
    - the account of Ricci flow with surgery compresses Perelman’s three preprints into a paragraph and needs mathematical review
    - 'geometrisation is verified as stated: the eight-geometry decomposition is Thurston’s conjecture proved in Perelman’s preprints, and the classification of closed three-manifolds follows; the verification expositions (Cao–Zhu, Morgan–Tian, Kleiner–Lott) are not recorded in research/references.bib'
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

In two dimensions the question is easy and old: a closed surface on which
every loop shrinks to a point is a sphere. In three dimensions it held out for
a century, and the answer needed an equation no nineteenth-century topologist
would have written.

The difficulty is the mismatch. The hypothesis is about loops, one-dimensional
probes; the conclusion is about the whole space, and nothing in simple
connectivity records where that space is curved or how large it is.

### The expression

The source line is an implication, and its terms need separating. A
three-manifold is a space locally homeomorphic to three-dimensional Euclidean
space, so the local model is fixed and all the freedom is global. Closed means
compact and without boundary, which excludes ordinary three-space
$\mathbb{R}^3$. Simply connected means every loop contracts to a point inside
the space, equivalently $\pi_1(M)$ is trivial. The conclusion is that $M$ is
homeomorphic to the three-sphere $S^3$, the unit sphere in four-dimensional
space.

The name is historical: the statement was a conjecture from 1904 until the
proof was accepted in the 2000s, and the title keeps the old word.

### The meaning

The mental model is that simple connectivity is a statement about
one-dimensional probes. A loop is a map of a circle into the space; the
hypothesis says every such map extends to a disc. The conclusion says
something far stronger about the whole object.

Dimension three is where the hypothesis becomes strong enough, and dimension
four shows why that is not automatic. There are infinitely many simply
connected closed four-manifolds — $S^2\times S^2$ and the complex projective
plane are already different — so no loop condition can pin a four-manifold
down. In three dimensions there is no comparable supply of examples, and the
question becomes whether the supply is exactly one.

### The symbols

$M$ is a closed three-manifold. $\pi_1(M)$ is its fundamental group, the group
of loops based at a point counted up to contraction, so simple connectivity is
the assertion that this group is trivial. $S^3$ is the three-sphere. In the
flow, $g(t)$ is a family of metrics on $M$ indexed by $t$, $\operatorname{Ric}$
is the Ricci tensor and $R$ its trace, the scalar curvature. The parameter $t$
measures the flow, not distance.

### The discovery

Poincaré posed the question in 1904, in the fifth of his complements to
analysis situs, after constructing a three-manifold with the homology of a
sphere but a different fundamental group. That example is why the hypothesis
is stated in terms of loops rather than homology: he had already guessed that
homology might suffice, and his own construction refuted the guess.

The higher dimensions came first. Smale settled dimensions five and above in
1961 and Freedman dimension four in 1982, both receiving Fields medals.
Dimension three resisted, because the available techniques either needed room
to manoeuvre or could not control singularities. Hamilton introduced Ricci
flow in 1982; Perelman’s preprints of 2002 and 2003 supplied the missing
control, and verification took several years through other mathematicians’
expositions. Who proved what was checked against the recorded works on 2026-11-27; the division of credit as stated matches the literature.

### The insight

Ricci flow is a heat equation for metrics: $\partial_t g=-2\operatorname{Ric}$
deforms the metric in the direction that averages curvature out. The flow is
invariant under changes of coordinates, so it moves the geometry without
moving the topology; if it can be run to a canonical metric, the topology is
read off from the limit.

Two obstructions appear. Curvature can blow up in finite time, and a manifold
can collapse to something of lower dimension. Hamilton’s analysis showed that
the typical singularity in three dimensions is a neck, a tube of nearly round
cross-section pinching off. Perelman’s move was to cut the neck, cap the two
ends, and restart the flow — surgery — together with monotone quantities that
rule out the collapse surgery cannot repair. The result is a procedure rather
than an estimate: run, cut, cap, repeat, and show the process must end at a
round sphere.

### The demonstration

Take $M$ to be the round three-sphere of radius $r$, with $g=r^2g_0$ for the
unit round metric $g_0$. Its Ricci tensor is $\operatorname{Ric}=(2/r^2)g$ and
its scalar curvature $R=6/r^2$. Under Ricci flow,

$$
\frac{d}{dt}r^{2}=-4,\qquad r(t)^{2}=r_0^{2}-4t,
$$

so the sphere shrinks and vanishes at $t=r_0^2/4$. With $r_0=1$ the end comes
at $t=1/4$; the scalar curvature, $6/r^2$, has doubled by $t=1/8$ and reached
$60$ at $t=0.225$.

The volume gives an independent check. For the round sphere
$\operatorname{Vol}=2\pi^2r^3$, so $dV/dt=-12\pi^2r$. The general identity
$dV/dt=-\int R\,dV=-RV$ gives $-(6/r^2)(2\pi^2r^3)=-12\pi^2r$, the same value.

The curvature does not merely change; it diverges. Differentiating
$R=6/(r_0^2-4t)$ gives $dR/dt=24/(r_0^2-4t)^2$, which is $\tfrac{2}{3}R^2$,
and the general identity $\partial_tR=\Delta R+2|\operatorname{Ric}|^2$
produces the same value because $\operatorname{Ric}=(R/3)g$ on a round
three-sphere. That blow-up at $t=r_0^2/4$ is the simplest singularity the
three-dimensional flow can make, and the surgery apparatus exists to deal with
its relatives.

This is why the normalised flow is used. Subtracting the average curvature,
$\partial_tg=-2\operatorname{Ric}+\tfrac{2}{3}Rg$, makes the round sphere a
fixed point, since $-4/r^2+4/r^2=0$. A sphere that shrinks to nothing says
nothing about topology; a fixed point does.

Both hypotheses carry weight. $\mathbb{R}^3$ is simply connected but not
compact, and it is not a sphere. $S^2\times S^1$ is closed but not simply
connected, since its universal cover is $S^2\times\mathbb{R}$ and
$\pi_1=\mathbb{Z}$. And $\mathbb{RP}^3$ is closed and not simply connected,
being a two-fold quotient of $S^3$.

### The significance

Geometrisation is the larger result. Every closed three-manifold splits along
spheres and tori into pieces carrying one of eight geometries, and the
Poincaré conjecture is the case where there is nothing to split. The
classification of closed three-manifolds is therefore complete: each is
assembled from a finite list of geometric types. Dimension four has no such
statement, the homeomorphism problem there being undecidable.

Ricci flow outgrew its problem. It is now a standard tool in Riemannian
geometry: the differentiable sphere theorem of Brendle and Schoen uses a
variant to show that a sufficiently pinched manifold is a sphere. Perelman’s
monotone functionals became objects of interest independently of any
conjecture.

### The connections

**[137](#w137)** is where the hypothesis lives: simple connectivity is
triviality of the fundamental group, the theorem’s only topological input.
**[138](#w138)** supplies the cautionary example, since the Poincaré homology
sphere has the homology of $S^3$ and a fundamental group of order $120$, which
is why homology could not settle the question. **[140](#w140)**, Poincaré
duality, is why that example is possible at all: duality forces the homology
of a three-manifold with $H_1=0$ to match the sphere’s, so no homological
invariant can see the difference.

### The reflection

The conjecture was never about picturing a three-sphere. It asked whether a
property of loops could determine a space, and the answer arrived as an
equation that deforms the space’s shape until its topology is exposed. The
border between topology and analysis in dimension three sits somewhere neither
Poincaré nor Hamilton first looked.
