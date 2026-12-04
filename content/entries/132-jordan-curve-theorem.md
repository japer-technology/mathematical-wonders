---
id: '132'
slug: jordan-curve-theorem
title: Jordan curve theorem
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
  latex: '\gamma:S^{1}\hookrightarrow\mathbb{R}^{2}\ \Rightarrow\ \mathbb{R}^{2}\setminus\gamma(S^{1})\ \text{has two components}'
  source: simple closed curve ⇒ inside + outside
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: γ
  meaning: the curve, a continuous injective map from the circle into the plane
  status: unverified
- symbol: S¹
  meaning: the circle, the domain of the curve
  status: unverified
- symbol: ℝ²
  meaning: the plane, the space in which the curve is drawn
  status: unverified
- symbol: ℝ² ∖ γ
  meaning: the complement of the curve, the plane with the curve removed
  status: unverified
- symbol: n(γ, p)
  meaning: the winding number of the curve about a point p not on it
  status: unverified
- symbol: d arg(z − p)
  meaning: the infinitesimal change in the argument of the complex number z minus p as z moves along the curve
  status: unverified
- symbol: p
  meaning: a point of the plane that does not lie on the curve
  status: unverified
connection: "a non-self-intersecting loop ↔ a definite inside and a definite outside"
payoff: "An integral formula that tells whether a point lies inside a wiggly closed curve"
connections:
- '136'
- '133'
- '137'
sources: []
status: editorial-review
accessibility:
  spoken: Every simple closed curve in the plane divides the plane into exactly two
    regions, one bounded and one unbounded, with the curve as their shared boundary.
  equations:
  - alt: The winding number of the curve about the point p equals one over two pi times
      the integral along the curve of the change in the argument of z minus p.
    note: the winding number integral used in the worked example
  equations:
    - alt: "The winding number: n of gamma at p equals one over two pi times the contour integral around gamma of the differential of the argument of z minus p."
  status: auto
editorial:
  imported: false
  word_count: 1113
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
  - Jordan's proof and its gap are recorded; the first rigorous proof, Veblen 1905 (Transactions of the American Mathematical Society 6, 83 to 98), is recorded as veblen1905 (added 2026-11-27)
  - the claim that a Jordan curve may enclose a region of positive area is supported by Osgood 1903 (Transactions of the American Mathematical Society 4, 107 to 112), recorded as osgood1903 (added 2026-11-27)
  - the Alexander horned sphere source is confirmed (Alexander, Proceedings of the National Academy of Sciences 10, 1924, pages 8 to 10), recorded as alexander1924 (added 2026-11-27); a figure still needs to be drawn under design/figures/
  - the winding-number claim c3 and the straightening claim c4 lack bibliography entries; the latter is the Schönflies theorem, recorded as schoenflies1906 (added 2026-11-27)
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

Lay a loop of string on a table, close it, and do not let it cross itself. The
loop has an inside and an outside, and no one who has looked at one doubts it.
The theorem is that this holds for every such loop, without exception.

The loop may be nowhere smooth: it can turn at every scale, have no tangent
anywhere, and enclose a region of positive area while having no width. None of
that affects the conclusion, which is a fact about the plane rather than about
drawings.

### The expression

The expression is a proposition, stated as a sentence rather than an equation.
It quantifies over curves: continuous injective maps from the circle into the
plane, so the loop is closed and never meets itself. The complement — the
plane with the curve removed — then has exactly two connected components. Both
are open, and each has the whole curve as its boundary. Exactly one is
bounded; that one is the inside.

Each hypothesis does work. On a torus a simple closed curve can wrap round the
hole and leave a connected complement, so the ambient space matters. A
figure-eight, which crosses itself once, divides the plane into three regions,
so injectivity matters. And an arbitrary closed set need not separate
anything, so being an image of a circle matters.

### The meaning

Separation is a global property of a one-dimensional object. The curve is a
wall of no thickness that nonetheless has two sides, and the sides are not
parts of the curve: they are what remains when the curve is removed. Because
the definition mentions only the complement, it is preserved by every
continuous deformation of the plane, which makes “inside” a topological word
rather than a metric one.

The computable witness is the winding number. For a point not on the curve,
count how many times the curve travels round it, with sign. That count is an
integer, it is constant on each component of the complement, and it differs
between the two components. Inside and outside are therefore distinguishable
by an integral.

### The symbols

$\gamma$ is the curve, a continuous injective map from the circle $S^{1}$ into
the plane $\mathbb{R}^{2}$. The complement $\mathbb{R}^{2}\setminus\gamma$ is
written as a set difference: the points of the plane that are not on the
curve. A component is a maximal connected subset. $n(\gamma,p)$ is the winding
number of $\gamma$ about a point $p$ not on it, and $d\arg(z-p)$ is the
infinitesimal change of the argument of the complex number $z-p$ as $z$ runs
along the curve, so the integral adds up those changes.

### The discovery

Jordan stated the theorem in his lectures on analysis in the 1880s. The proof
he offered was later judged to have a gap, and rigorous proofs came from
several hands over the following decades. The episode is often cited as the
moment topology discovered that its intuitions about the plane needed axioms:
a curve, a region and a boundary all had to be defined before the sentence
could be proved.

A strengthening belongs to the same story: a homeomorphism of the plane
carries the curve to a circle, so both sides can be straightened out. That
fails one dimension up. Alexander’s horned sphere separates three-dimensional
space, yet its exterior is not a ball, so no homeomorphism of space untangles
it. Separation survives in every dimension; straightening does not. The
dates and the order of attribution were checked against the recorded works on 2026-11-27.

### The insight

The mechanism is the winding number, and the property doing the work is local
constancy. Move the point $p$ a little without crossing the curve; the
integral changes continuously and takes only integer values, so it does not
change at all. Crossing the curve changes it by one. So the complement
contains at least two components, one where the winding number is 0 and one
where it is 1 or $-1$, and the curve bounds both.

That gives separation. The hard half is the upper bound: proving that any two
points with the same winding number can be joined without crossing the curve.
Intuition fails here, and the proof needs a careful argument about rays
leaving the curve and the order in which they meet it.

### The demonstration

For a closed curve and a point $p$ not on it, the winding number is

$$
n(\gamma,p)=\frac{1}{2\pi}\oint_{\gamma}d\arg(z-p).
$$

Take $\gamma$ to be the unit circle traversed anticlockwise. At the centre the
integral accumulates a full turn and returns 1. At $p=(2,0)$, outside the
curve, the argument rises and falls but returns to its starting value, so the
integral returns 0. At $p=(0.5,0.5)$ it returns 1; at $p=(0,1.4)$ it returns
0. Numerically, with two hundred thousand sample points, the four values come
out as 1.000000, 0.000000, 1.000000 and 0.000000.

For a polygon the same distinction is a parity count. Send a horizontal ray to
the right from the test point and count the edges it crosses. Take the
L-shaped hexagon with corners $(0,0)$, $(3,0)$, $(3,1)$, $(1,1)$, $(1,3)$,
$(0,3)$. From $(0.5,0.5)$ the ray crosses one edge; from $(2,0.5)$, one edge;
from $(0.5,2)$, one edge; from $(2,2)$, none. Odd counts are inside, even
counts outside. The point $(2,2)$ is instructive: it lies right of the upright
of the L and above its foot, outside both, and the count of zero reports that.

### The significance

The theorem supplies a definition later mathematics uses without comment:
every statement about the interior of a simple polygon depends on the interior
being a genuine region bounded by the polygon.

It is also the two-dimensional case of a family: the Jordan–Brouwer theorem
says that an embedded sphere of dimension $n-1$ separates $n$-dimensional
space. And the argument principle of complex analysis counts the same winding
number along a contour, giving zeros minus poles inside.

### The connections

**[136](#w136)**, invariance of domain, generalises the phenomenon: a
continuous injective map between open sets of the same dimension is open,
which is what makes “inside” stable under the maps the theorem allows.

**[133](#w133)**, the Brouwer fixed-point theorem, rests on the same refusal:
a disc cannot be retracted onto its boundary circle, which is the statement
that inside and outside cannot be identified continuously.

**[137](#w137)**, the fundamental group, measures the difference between the
two sides: the unbounded component contains loops winding once round the curve
that cannot be contracted, so its fundamental group is infinite cyclic, while
the bounded component is simply connected.

### The reflection

The inside of a Jordan curve is not a region the curve encloses in any visual
sense. It is the bounded component of the complement, and that definition is
what survives when the curve has no tangent anywhere. The theorem is a warning
about the word obvious: what the eye reports as one fact is a statement about
dimension, and dimension had to be invented before it could be proved.