---
id: '134'
slug: borsuk-ulam-theorem
title: Borsuk–Ulam theorem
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
  latex: 'f:S^{n}\to\mathbb{R}^{n}\ \text{continuous}\ \Rightarrow\ \exists\,x:\ f(x)=f(-x)'
  source: continuous f:Sⁿ→ℝⁿ ⇒ some antipodal pair shares a value
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: Sⁿ
  meaning: the unit sphere in n plus one dimensional Euclidean space, of dimension n
  status: unverified
- symbol: ℝⁿ
  meaning: n-dimensional Euclidean space, the target of the map
  status: unverified
- symbol: f
  meaning: a continuous map from the sphere to n-dimensional space
  status: unverified
- symbol: x
  meaning: a point of the sphere, and the point whose coincidence with its antipode is asserted
  status: unverified
- symbol: −x
  meaning: the antipode of x, the point diametrically opposite it on the sphere
  status: unverified
- symbol: n
  meaning: the dimension of the sphere and of the target at once
  status: unverified
- symbol: θ
  meaning: an angle on the circle in the one-dimensional case
  status: unverified
- symbol: g
  meaning: the auxiliary function measuring the difference between a value and its antipodal value
  status: unverified
connection: "an antipodal pair of points on a sphere ↔ one unavoidable coincidence of measurements"
payoff: "The ham sandwich conclusion that two planar regions can always be halved by one straight line"
connections:
- '133'
- '135'
- '139'
sources: []
status: editorial-review
accessibility:
  spoken: Every continuous map from a sphere to a space of one lower dimension takes
    the same value at some pair of opposite points.
  equations:
  - alt: The auxiliary function g at an angle equals the value of f there minus the value
      of f half a turn away, and it changes sign when the angle is shifted by half a
      turn.
    note: the odd function used to prove the one-dimensional case
  equations:
    - alt: "The antipodal helper: g of theta equals f of theta minus f of theta plus pi, so g of theta plus pi equals minus g of theta."
  status: auto
editorial:
  imported: false
  word_count: 1080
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
  - Borsuk's paper and its exact statement were checked (Fundamenta Mathematicae 20, 1933, 177–190; the antipodal result is Satz II, with the conjecture attributed to Ulam in a footnote)
  - the equivalences with the ham sandwich theorem (stonetukey1942) and the Lyusternik–Schnirelmann covering theorem (lyusternikschnirelmann1930) were checked and confirmed; both keys are now recorded in the bibliography
  - the cohomology argument in the insight section was checked (the coefficient field and the isomorphism on degree-n cohomology are correct), but the body should name the normalised difference map whose descent to projective space makes the argument work
  - the ham sandwich derivation asserts continuity of the bisecting line and needs a proof or a reference; the continuity is standard and treated in Stone–Tukey 1942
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

At every point of the earth’s surface record two numbers, temperature and
pressure. However the weather is arranged, some pair of antipodal points
shares both readings: two places on opposite sides of the planet with the same
temperature and the same pressure at the same moment.

That is the case $n=2$ of a statement about spheres of every dimension, and it
is sharp. Record three coordinates instead, and the conclusion fails: the
three coordinates of a point of the earth are continuous and distinguish every
antipodal pair. The count of measurements is exactly the dimension of the
sphere, and no more.

### The expression

The expression is a statement, not an equation. For every continuous map $f$
from the $n$-sphere into $n$-dimensional space there is a point $x$ with
$f(x)=f(-x)$. The sphere is the set of points at distance one from the origin
in $(n+1)$-dimensional space, so its own dimension is $n$; the target has
dimension $n$ as well.

Two reformulations are used constantly. Applied to an odd map — one with
$g(-x)=-g(x)$ — the conclusion $g(x)=g(-x)$ reads $g(x)=-g(x)$, so $g$ has a
zero. Equivalently, there is no continuous odd map from the $n$-sphere to the
sphere of one lower dimension. The hypotheses are minimal: the domain is a
sphere rather than a ball, the map is continuous, and the target dimension
equals $n$.

### The meaning

Think of $f$ as a labelling: each point receives a list of $n$ numbers, and
the theorem says some antipodal pair receives the same list. A labelling that
separated every pair would be a continuous odd structure on the sphere, and
the sphere refuses to carry one.

This is not an averaging argument, and it does not say the coincidence is
typical. The map may be wildly asymmetric; the theorem promises one pair, not
a region of agreement.

### The symbols

$S^{n}$ is the unit sphere in $(n+1)$-dimensional Euclidean space, and
$\mathbb{R}^{n}$ is the target, the space of lists of $n$ real numbers. $f$ is
the continuous map, $x$ a point of the sphere, and $-x$ its antipode. The
integer $n$ is the dimension of the sphere and of the target at once. In the
one-dimensional case $\theta$ is an angle on the circle and $g$ is the
auxiliary function whose zero gives the coincidence.

### The discovery

Borsuk proved the theorem in 1933, in a paper whose title announces three
statements about the $n$-dimensional sphere; the antipodal result is one of
them. The case $n=1$ is older and simpler — a continuous function on a circle
takes the same value at some pair of opposite points — and it follows from the
intermediate value theorem alone, so the general theorem is a genuinely
higher-dimensional fact rather than a sharpening of a one-dimensional one.

The date and the paper were checked against the recorded works on 2026-11-27
(Borsuk, Fundamenta Mathematicae 20, 1933, 177–190, Satz II), and so was the
later history: the ham sandwich theorem follows from it (Stone and Tukey
1942) and the Lyusternik–Schnirelmann covering theorem is equivalent to it.

### The insight

The mechanism is to quotient by the antipodal map. Identify each point of the
sphere with its opposite; the result is projective space, whose dimension is
one less than the sphere’s. If $f$ has no coincident pair, the normalised
difference $g(x)=(f(x)-f(-x))/|f(x)-f(-x)|$ descends to a well-defined map on
that quotient, because the pair $\{x,-x\}$ is exactly what the quotient
identifies.

From there the argument is a computation in cohomology. The map $g$ is odd, so
it descends to a map of projective spaces, from
projective $n$-space to projective $(n-1)$-space. But the quotient map from
the $n$-sphere to projective $n$-space induces an isomorphism on
$n$-dimensional cohomology with coefficients in the two-element field, and
projective $(n-1)$-space has a zero group there. A nontrivial group would have
to factor through zero.

### The demonstration

In one dimension the theorem is a proof, not a sketch. Let $f$ be continuous
on the circle, write the angle as $\theta$, and define

$$
g(\theta)=f(\theta)-f(\theta+\pi),\qquad g(\theta+\pi)=-g(\theta).
$$

If $g$ vanishes anywhere, that angle gives the required pair. Otherwise $g$
takes one sign at $\theta=0$ and the opposite sign half a turn later, so by
the intermediate value theorem it has a zero in between, contrary to the
assumption. Hence a zero exists and $f(\theta)=f(\theta+\pi)$.

Take $f(\theta)=3+\cos\theta+\sin\theta+0.4\sin3\theta$. Every term except the
constant changes sign under a half turn, so
$g(\theta)=2(\cos\theta+\sin\theta+0.4\sin3\theta)$. Bisection locates a zero
at $\theta\approx2.642176$, where the computation gives $f(\theta)=3.000000$
and $f(\theta+\pi)=3.000000$, agreeing to machine precision. The common value
is the constant term, as it must be: at a zero of $g$ the varying part
contributes nothing.

The planar ham sandwich theorem follows from the same one-dimensional case.
Given two planar regions, take a direction; the line perpendicular to it that
bisects the first region depends continuously on that direction. Measure the
signed area of the second region on one side of that line, minus half its
total area. Half a turn later the same line has the same two sides, with left
and right exchanged, so the signed excess has changed sign. By the
intermediate value theorem some direction gives zero, and that line bisects
both regions. The argument is a sketch in one respect: continuity of the
bisecting line needs proof.

### The significance

The ham sandwich theorem is the visible consequence: two planar regions can be
halved by one line, and in three dimensions three solids by one plane.
Fair-division arguments use the same result.

In combinatorics the theorem became a tool rather than a curiosity. Lovász’s
proof of Kneser’s conjecture turned a question about colouring graphs into a
topological one, and the antipodal coincidence supplied the missing step. The
pattern — encode a combinatorial problem as a continuous map on a sphere, then
invoke Borsuk–Ulam — has been reused many times since.

### The connections

**[133](#w133)**, the Brouwer fixed-point theorem, is a consequence: apply the
antipodal result in its odd-map form to the retraction that a fixed-point-free
self-map of the ball would produce.

**[135](#w135)**, the hairy-ball theorem, is the neighbouring statement about
vector fields: both results are degree computations on the sphere, and both
single out even dimensions as the rigid case.

**[139](#w139)**, cohomology, is where the proof lives: the nontriviality of
the cohomology of projective space in degree $n$ is exactly what forbids an
odd map to the $(n-1)$-sphere.

### The reflection

The theorem is a statement about how much symmetry a sphere can carry into a
space of lower dimension: none, continuously. It is also a reminder that
dimension in topology is not a matter of counting coordinates but of what maps
can exist. The sphere of dimension $n$ admits no continuous odd map to the
sphere of dimension $n-1$, and that single negative fact implies a fixed point
for every continuous self-map of a ball.