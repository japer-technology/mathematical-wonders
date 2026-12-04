---
id: '133'
slug: brouwer-fixed-point-theorem
title: Brouwer fixed-point theorem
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
  latex: \text{continuous} f:B^{n}\to B^{n} \Rightarrow \exists x, f(x)=x
  source: continuous f:Bⁿ→Bⁿ ⇒ ∃x, f(x)=x
  confidence: high
  notes: []
symbols:
- symbol: Bⁿ
  meaning: the closed unit ball in n-dimensional Euclidean space, the points with norm at most one
  status: unverified
- symbol: Sⁿ⁻¹
  meaning: the boundary sphere of the ball, the points with norm exactly one
  status: unverified
- symbol: f
  meaning: a continuous map of the ball into itself
  status: unverified
- symbol: x
  meaning: a point of the ball, and the fixed point whose existence is asserted
  status: unverified
- symbol: r
  meaning: the retraction to the boundary sphere built when f is assumed to have no fixed point
  status: unverified
- symbol: t
  meaning: the positive distance along the ray from f of x through x to the boundary
  status: unverified
- symbol: d
  meaning: the displacement x minus f of x, the direction of the ray in the retraction construction
  status: unverified
connection: "continuity of a self-map ↔ the unavoidable stationary point"
payoff: "A tool that proves equilibria exist without ever constructing one"
connections:
- '132'
- '134'
- '137'
sources: []
status: editorial-review
accessibility:
  spoken: Every continuous map of a closed ball into itself has at least one point that
    the map leaves exactly where it was.
  equations:
  - alt: The retraction point equals x plus t times the displacement from f of x to x, where t is the positive number that puts the result on the boundary sphere.
    note: the retraction formula used in the worked example
  equations:
    - alt: "The retraction construction: r of x equals x plus t times d, with t greater than zero chosen so that the absolute value of r of x equals one."
  status: auto
editorial:
  imported: false
  word_count: 1052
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
  - the date and publication of Brouwer's paper were checked (Mathematische Annalen 71, 1911, 97–115); earlier special cases are due to Poincaré (1886), Bohl (1904) and Hadamard (1910)
  - the worked retraction example contained an arithmetic slip, corrected on 2026-11-27; the image of (0.4, 0.1) under the stated map is (0.53, 0.32), giving d = (-0.13, -0.22), t ≈ 4.874 and r(x) ≈ (-0.234, -0.972)
  - the claim that any compact convex body may replace the ball needs a stated homeomorphism argument (radial projection from an interior point); munkres2000 is now recorded in the bibliography
  - claim c4 is verified directly from the counterexample's construction and carries no bibliography basis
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

Stir a cup of coffee and let it settle. When the surface comes to rest, at
least one point of it is exactly where it was before the stirring began. This
is not a claim about coffee: it is a theorem about any continuous map of a
disc into itself, and the point it promises is not found by watching the
liquid.

The disc matters. Rotate a circle by a quarter turn and no point stays put, so
the statement fails on the boundary alone. What forces a fixed point is the
solid interior.

### The expression

The expression is a mixed statement: symbols for the map, words for the
hypothesis. For every continuous map $f$ from the closed unit ball $B^{n}$
into itself, there is a point $x$ with $f(x)=x$.

Three things are quantified. The map is arbitrary among continuous self-maps:
it need not be linear, injective or differentiable. The ball is the closed
unit ball in $n$ dimensions. And the conclusion is existence only — it says
neither where the fixed point is nor that there is just one.

The hypotheses can be relaxed in one direction and not in another. Any compact
convex body will do in place of the ball, since it is homeomorphic to one.
Continuity cannot be dropped: rotate every nonzero point of the disc a quarter
turn about the centre, and send the centre to $(1,0)$. That map has no fixed
point anywhere, and its only defect is a jump at the origin.

### The meaning

A continuous map cannot tear the space it acts on, and the fixed point is what
that prohibition costs. Deform the identity gradually into $f$; at every stage
some point must be stationary, and at the end one of them is still stationary.

The equivalent formulation is more useful. A retraction of the ball onto its
boundary sphere would fix every boundary point and send everything else to the
boundary — flattening the solid ball onto its skin without tearing. None
exists, and the fixed-point theorem and the no-retraction theorem are the same
statement in different clothes.

### The symbols

$B^{n}$ is the closed unit ball in $n$-dimensional Euclidean space, the set of
points with $|x|\le 1$, and $S^{n-1}$ is its boundary sphere. $f$ is the
continuous self-map whose fixed point is at issue, and $x$ a point of the
ball. In the retraction construction $r$ is the map to the boundary, $t$ is
the positive parameter locating a point on a ray, and $d=x-f(x)$ is the
displacement from a point to its image.

### The discovery

Brouwer proved the general theorem in 1911, and the result carries his name
because of that paper rather than because nothing was known before it: special
cases had been obtained earlier by others. The no-retraction formulation came
with the same circle of ideas and turned out to generalise better.

**The dates, the priority and the earlier special cases were checked against
the recorded works on 2026-11-27.** What is not in doubt is the reception: the theorem gave topology a
clean example of an existence result no construction could supply, and became
a test case for later methods.

### The insight

Suppose $f$ has no fixed point. For each $x$ the points $f(x)$ and $x$ are
distinct, and the ray from $f(x)$ through $x$ continues to the boundary sphere
at a unique point $r(x)$. Because $f$ is continuous and $f(x)\ne x$
everywhere, $r$ is continuous; and if $x$ is on the sphere then $r(x)=x$,
since the ray leaves through the point it started from.

So a map without a fixed point would produce a continuous retraction of the
ball onto its boundary. No such retraction exists: if one did, the identity
map of the sphere would factor through the ball, and the $(n-1)$-dimensional
homology of the sphere would factor through the homology of the ball, which is
zero in that degree. A nontrivial group cannot pass through a trivial one.

### The demonstration

In one dimension the theorem is the intermediate value theorem. Let $f$ map
$[0,1]$ into itself and put $g(x)=f(x)-x$. Then $g(0)=f(0)\ge 0$ and
$g(1)=f(1)-1\le 0$, so $g$ vanishes somewhere, and that point is fixed. The
argument uses nothing but continuity.

The retraction formula can be written down explicitly. For $x$ with $f(x)\ne
x$, put $d=x-f(x)$ and

$$
r(x)=x+t\,d,\qquad t>0\ \text{chosen so that}\ |r(x)|=1 .
$$

Take $f(x,y)=(1/2+3y/10,\ 2/5-x/5)$, a map of the disc into itself: the
largest value of $|f|$ on the unit circle is about $0.911$. Its fixed point
solves two linear equations, $x=1/2+3y/10$ and $y=2/5-x/5$, which give
$x=31/53$ and $y=15/53$. Then $x^{2}+y^{2}=1186/2809\approx0.4222$,
comfortably inside the disc. The linear part has entries no larger than $0.3$
in absolute value, so the map is a contraction and the fixed point is unique.

Now watch the retraction at work. At $x=(0.4,0.1)$ the map gives
$f(x)=(0.53,0.32)$, so $d=(-0.13,-0.22)$. The condition $|r|=1$ reads
$(0.4-0.13t)^{2}+(0.1-0.22t)^{2}=1$, whose positive root is $t\approx4.874$,
placing $r(x)$ at $(-0.234,-0.972)$ on the circle. On the boundary $t=0$ and
nothing moves, which is exactly the property a retraction must have.

The annulus shows what the hypothesis is doing: a quarter turn about the
centre maps the ring $1\le|x|\le2$ to itself and fixes no point of it, so a
ring with a hole is not interchangeable with a disc.

### The significance

Existence without construction is the theorem’s practical legacy. Nash’s
existence theorem for equilibria uses Kakutani’s set-valued extension of it,
and the same fixed-point machinery produces solutions of differential
equations and convergence guarantees in numerical analysis where no closed
form is available.

It also opened the counting question: Lefschetz’s fixed-point theorem replaces
bare existence with a sum of traces on homology, so the count can be estimated
from algebraic data.

### The connections

**[132](#w132)**, the Jordan curve theorem, supplies the separation that makes
the two-dimensional argument work: without a definite inside and outside there
is no retraction to rule out.

**[134](#w134)**, the Borsuk–Ulam theorem, implies this one, and the
derivation is short enough to be a standard exercise: apply Borsuk–Ulam to a
map built from $f$ and the identity to obtain a point where they agree.

**[137](#w137)**, the fundamental group, is where the two-dimensional proof
actually lives: the circle’s fundamental group is infinite cyclic, the disc’s
is trivial, and a retraction would force the first to inject into the second.

### The reflection

The theorem guarantees a point without producing one, and that is its strength
and its limit. A numerical method can find a fixed point, but only the theorem
says there is one to find; conversely, the theorem says nothing about how many
there are, where they lie, or whether a small change in the map moves them
far. Existence and computability are different questions, and this is one of
the cleanest places to see the difference.