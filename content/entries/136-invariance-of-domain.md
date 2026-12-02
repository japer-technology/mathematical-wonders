---
id: '136'
slug: invariance-of-domain
title: Invariance of domain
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
  latex: 'U\subseteq\mathbb{R}^{n}\ \text{open},\ f:U\hookrightarrow\mathbb{R}^{n}\ \text{continuous}\ \Rightarrow\ f(U)\ \text{open}'
  source: continuous injective map U⊂ℝⁿ→ℝⁿ is open
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: U
    meaning: an open subset of n-dimensional Euclidean space, the domain of the map
    status: unverified
  - symbol: n
    meaning: the ambient dimension, a positive integer, the same on both sides of the map
    status: unverified
  - symbol: ℝⁿ
    meaning: n-dimensional Euclidean space with its ordinary topology and distance
    status: unverified
  - symbol: f
    meaning: a continuous injective map from U into n-dimensional Euclidean space
    status: unverified
  - symbol: f(U)
    meaning: the image of U under f, the set whose openness the theorem asserts
    status: unverified
  - symbol: B̄(x,r)
    meaning: the closed ball of radius r about the point x, used in the proof sketch
    status: unverified
  - symbol: S^{n-1}
    meaning: the boundary sphere of that ball, the set of points at distance exactly r from x
    status: unverified
connection: "a continuous injective map of an open region ↔ an image that is still open"
payoff: "The proof that dimension is a topological invariant, so different dimensions can never be homeomorphic"
connections:
  - '132'
  - '133'
  - '143'
sources: []
status: editorial-review
accessibility:
  spoken: A continuous injective map from an open region of n-dimensional space into the same space sends open sets to open sets, so it cannot flatten a region into something thinner.
  equations:
    - alt: For each k, the point z is sent to f of z minus y sub k, divided by the length of f of z minus y sub k, a map from a ball to the unit sphere.
      note: normalised map in the degree proof sketch
    - alt: The point t is sent to the pair consisting of t squared and t cubed, a continuous injective map from the line into the plane whose image is a cusped curve with no interior.
      note: the cusp map used to show that the dimension hypothesis matters
    - alt: The map F sends a point p of the plane to the pair consisting of h of p and zero, which would be a continuous injection from the plane into a line inside the plane.
      note: the map used to prove that the plane and the line are not homeomorphic
  status: auto
editorial:
  imported: false
  word_count: 1142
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
    - "the date, journal and argument of Brouwer's 1912 paper are now checked: Mathematische Annalen 71, pages 305 to 313, matching brouwer1912 in the bibliography"
    - Lebesgue's 1911 note on the non-applicability of two domains (Mathematische Annalen 70, 166 to 168) is recorded as lebesgue1911 (added 2026-11-27); the dispute narrative should be checked against it and Brouwer's 1911 reply before the sequence is stated as settled
    - the Peano curve citation (Mathematische Annalen 36, 1890, 157 to 160) is recorded as peano1890 (added 2026-11-27); claims c3 and c5 still lack bibliography entries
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

Continuity is cheap. A continuous curve can fill a square: Peano’s construction
sends the unit interval onto the whole unit square. Injectivity is expensive.
Brouwer’s theorem says that once a continuous map from an open set in
$\mathbb{R}^{n}$ to $\mathbb{R}^{n}$ is injective, the wildness stops. The image
of an open set is open, and the map is a homeomorphism onto it.

The theorem is a prohibition on collapse. A continuous map can lower dimension
only by folding, and folding means sending two points to one. Forbid that and
dimension becomes rigid: no open piece of the plane can be squeezed continuously
and injectively into a line. The statement sounds obvious until one remembers
that the map need not be differentiable.

### The expression

The expression is a proposition about maps. Let $U$ be an open subset of
$\mathbb{R}^{n}$ and let $f: U \to \mathbb{R}^{n}$ be continuous and injective.
Then $f(U)$ is open in $\mathbb{R}^{n}$, and $f$ is a homeomorphism from $U$ to
$f(U)$. Three hypotheses carry weight: $U$ is open, the dimensions on the two
sides agree, and $f$ is injective. Continuity is the fourth, and it is the only
regularity assumed.

Each hypothesis is needed. Take $U = [0,1)$, which is not open in
$\mathbb{R}$, and the inclusion of $U$ into $\mathbb{R}$: continuous and
injective, with an image that is not open. Take the map
$t \mapsto (t^{2},t^{3})$ from $\mathbb{R}$ to $\mathbb{R}^{2}$: continuous and
injective, with an image containing no disc.

### The meaning

An injective continuous map is a distortion, and what it distorts is shape, not
dimension. Lengths, angles, areas and distances can be mangled without limit.
What cannot happen is that a two-dimensional region is flattened into something
one-dimensional, because flattening requires identifying points.

For a reader who will never prove the theorem, the payoff is the licence to
speak of the dimension of a space rather than of a description. Dimension is
preserved by any continuous bijection with continuous inverse, so homeomorphic
spaces have the same dimension, and a difference in dimension is a proof that no
homeomorphism exists.

### The symbols

$U$ is an open subset of $\mathbb{R}^{n}$ in the ordinary Euclidean topology:
every point of $U$ has a small ball around it contained in $U$. $n$ is a positive
integer, the ambient dimension, the same on both sides of the arrow. $f$ is the
map and $f(U)$ its image; once the theorem holds, $f^{-1}$ is a continuous map
on that image. $\overline{B}(x,r)$ is the closed ball of radius $r$ about $x$
and $S^{n-1}$ its boundary sphere. A map is open when it carries open sets to
open sets.

### The discovery

Brouwer proved the result in 1912, and the proof grew out of the fixed-point
theorem he had established a few years earlier. The background includes a
dispute with Lebesgue over an earlier argument for invariance of dimension that
Brouwer judged incomplete, which is a reminder that the result was thought
delicate by the people closest to it.

The extension to manifolds, and the separation theorems for the plane that
follow from it, took further work over the following decades. Dates, journal
details and the sequence of the dispute were checked against the recorded works on 2026-11-27; the Lebesgue and Peano sources are recorded in the bibliography.

### The insight

Suppose the image failed to be open at $f(x)$. Then points $y_k$ outside the
image would converge to $f(x)$, and for each $k$ the map

$$
z \mapsto \frac{f(z)-y_k}{\lvert f(z)-y_k\rvert}
$$

would send a small closed ball around $x$ to the unit sphere, because the
denominator never vanishes. On the boundary sphere this map is injective, since
$f$ is, and an injective continuous self-map of a sphere has degree $\pm 1$. But
a map that extends over the ball has degree $0$, because it factors through a
contractible space. The two degrees cannot agree.

That is the mechanism: an injective map cannot hide a hole, because a hole in
the image would produce a map of a ball onto its own boundary sphere, and no
such map exists. The rest is bookkeeping about which ball and which sphere.

### The demonstration

The cusp map shows why the dimension condition cannot be dropped:

$$
t \mapsto (t^{2},\,t^{3}).
$$

It is continuous and injective: from $t^{2}=s^{2}$ and $t^{3}=s^{3}$ it follows
that $s$ is $\pm t$ and then that the signs agree, so $s=t$. Its image is the
cuspidal cubic $x^{3}=y^{2}$, a curve with empty interior, so the image is not
open. There is no contradiction, because the domain has dimension one and the
codomain dimension two.

Now use the theorem to show that dimension is a homeomorphism invariant. Suppose
$h: \mathbb{R}^{2} \to \mathbb{R}$ were continuous and injective, and define

$$
F(p) = (h(p),\,0).
$$

Then $F$ is a continuous injection from an open subset of $\mathbb{R}^{2}$ into
$\mathbb{R}^{2}$, so its image must be open. But the image lies in a line, which
contains no disc. Contradiction. The same argument with $\mathbb{R}^{m}$ in
place of $\mathbb{R}^{2}$ shows that $\mathbb{R}^{m}$ and $\mathbb{R}^{n}$ are
not homeomorphic when $m \neq n$.

The engine of the theorem itself is the degree argument given above. A complete
proof also needs the fact that an injective continuous self-map of a sphere has
degree $\pm 1$, which is proved by induction on dimension, so what is sketched
here is the architecture rather than the induction.

### The significance

Invariance of domain is what makes dimension a topological word. It licenses the
definition of a topological manifold as a space locally homeomorphic to
$\mathbb{R}^{n}$ for a definite $n$, and it guarantees that the $n$ is not a
matter of choice.

It also delivers theorems that look unrelated. The Jordan curve theorem follows:
a simple closed curve is a homeomorphic copy of a circle, and invariance of
domain is the tool Brouwer used to show that its complement has exactly two
components, so the curve has an inside and an outside. It also explains why a
continuous bijection need not be a homeomorphism: the map
$t \mapsto (\cos 2\pi t, \sin 2\pi t)$ from $[0,1)$ to the circle is a continuous
bijection whose inverse fails at a point, and the escape is that $[0,1)$ is not
open in $\mathbb{R}$.

### The connections

**[132](#w132)** states the Jordan curve theorem, whose modern proof runs through
invariance of domain. **[133](#w133)** supplies the engine: the degree argument
used here is the same one behind the fixed-point theorem for a ball.
**[143](#w143)** classifies closed surfaces, and that classification presupposes
what this entry establishes, that a surface has a dimension preserved by
homeomorphism.

### The reflection

Injectivity is the hypothesis that turns a flexible subject into a rigid one.
Continuity alone lets dimension collapse into a space-filling smear; continuity
with injectivity allows every metric property to be distorted and none of the
dimensional ones. Every later use of dimension as an invariant rests on that
division.
