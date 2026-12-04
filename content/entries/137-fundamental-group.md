---
id: '137'
slug: fundamental-group
title: Fundamental group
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
  latex: \pi _{1}(X)
  source: π₁(X)
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: a topological space, the space whose loops are being classified
    status: unverified
  - symbol: x₀
    meaning: the basepoint, the point at which every loop starts and ends
    status: unverified
  - symbol: ω
    meaning: a loop, a continuous map from the closed interval into the space with both endpoints at the basepoint
    status: unverified
  - symbol: '[ω]'
    meaning: the homotopy class of the loop, its equivalence class under deformation fixing the endpoints
    status: unverified
  - symbol: ω₁∗ω₂
    meaning: the concatenation of two loops, first one then the other, each at double speed
    status: unverified
  - symbol: f_{*}
    meaning: the homomorphism of fundamental groups induced by a continuous map f
    status: unverified
  - symbol: F₂
    meaning: the free group on two generators, the fundamental group of a wedge of two circles
    status: unverified
connection: "loops in a space ↔ words in a group"
payoff: "The ability to distinguish spaces by testing whether loops round different holes commute"
connections:
  - '138'
  - '142'
  - '144'
sources: []
status: editorial-review
accessibility:
  spoken: The fundamental group of a space collects the loops that start and end at one chosen point, counting two loops as the same when one can be slid continuously into the other, and multiplying by running one loop after another.
  equations:
    - alt: The fundamental group of the circle is isomorphic to the integers, with the winding number giving the correspondence.
      note: the computation proved in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1215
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
    - the date and content of Poincaré's 1895 memoir were checked (Analysis situs, Journal de l'École Polytechnique, second series, volume 1, pages 1–123; the fundamental group is defined in section 12)
    - the attribution of the word problem is verified (Dehn posed it in 1911, Mathematische Annalen 71, 116–144; Novikov proved its undecidability in 1955, independently of Boone); dehn1911, novikov1955 and boone1959 are now recorded in the bibliography
    - claims c2 to c6 now carry basis hatcher2002, whose first chapter covers the fundamental group, van Kampen's theorem and covering spaces; the individual theorem locations within the book were not checked page by page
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

Put two loops on a figure-eight, one around each lobe, and traverse them in
turn. Going round the left lobe and then the right is not the same as going
round the right and then the left: no continuous sliding of the string turns one
into the other. That is an algebraic fact about a shape, and it is stated without
any mention of distance or curvature.

The collection of all loops in a space is an unwieldy object. Quotient it by the
relation one can be deformed into the other and something discrete appears,
often a group with a finite presentation, sometimes a group for which no decision
procedure exists. The fundamental group is the first of the topological
invariants that keep track of order.

### The expression

$\pi_{1}(X)$ is the fundamental group, and it is not a number but a functor: to
a space with a chosen basepoint it assigns a group. The elements are homotopy
classes of loops based at the basepoint, written $[\omega]$ for a loop
$\omega:[0,1]\to X$ with $\omega(0)=\omega(1)=x_{0}$. The product is
concatenation: traverse the first loop at double speed, then the second. The
identity is the class of the constant loop, the inverse is the reversed loop, and
a loop whose class is the identity is called null-homotopic.

The basepoint matters less than it seems. A path from $x_{0}$ to $x_{1}$
conjugates $\pi_{1}(X,x_{0})$ to $\pi_{1}(X,x_{1})$, so for a path-connected
space the group is determined up to isomorphism. What is not harmless is
forgetting the non-abelian structure, which no abelian invariant retains.

### The meaning

Think of a string laid in the space, with homotopy as the freedom to slide it
without cutting it or lifting it off. A loop that can be pulled to a point is
trivial; one that cannot is caught on a hole. The group records which
combinations of loops are caught and which cancel.

The picture generalises the winding number of a curve about a point. There a
single integer says how often the curve goes round; here a word in generators
says which way the loop goes round which hole, and in which order.

### The symbols

$X$ is a topological space and $x_{0}$ a chosen point of it. $\omega$ is a loop,
a continuous map of the closed interval with both endpoints at $x_{0}$, and
$[\omega]$ its class under homotopy that keeps the endpoints fixed.
$\omega_{1}*\omega_{2}$ is the concatenation. A continuous map $f:X\to Y$
induces a homomorphism $f_{*}:\pi_{1}(X,x_{0})\to\pi_{1}(Y,f(x_{0}))$, and the
assignment is functorial: $(g\circ f)_{*}=g_{*}\circ f_{*}$. $F_{2}$ is the free
group on two generators, and $\mathbb{Z}$ the integers.

### The discovery

Poincaré introduced the group in his 1895 memoir on analysis situs, and the name
is his. The idea had a precursor in monodromy: Riemann had already attached a
permutation group to a covering of the sphere by tracking how the branches of an
algebraic function permute around branch points. Poincaré turned the idea into an
invariant of the space itself.

The subject then grew through covering space theory and the Seifert–van Kampen
theorem. The word problem for finitely presented groups, posed by Dehn in 1911,
was shown to be undecidable by Novikov in 1955 (announced 1952), with Boone
proving it independently in 1959; the attribution was checked on 2026-11-27.

### The insight

The mechanism is path lifting. If $p:\tilde{X}\to X$ is a covering map and
$\tilde{x}_{0}$ lies over $x_{0}$, every loop in $X$ based at $x_{0}$ lifts to a
unique path in $\tilde{X}$ starting at $\tilde{x}_{0}$, and the endpoint of the
lift depends only on the homotopy class of the loop. So the group of $X$ is
computed from the way loops act on the fibre of a covering, which for the
universal cover is a set in bijection with the group itself.

For the circle the universal cover is the line, and the endpoint of the lift is
the winding number. One observation converts a question about deforming loops
into a question about integers.

### The demonstration

Let $\omega_{n}(t)=(\cos 2\pi nt,\,\sin 2\pi nt)$ on $[0,1]$, a loop on the
circle with winding number $n$. Winding numbers add under concatenation, so
$[\omega]\mapsto\mathrm{wind}(\omega)$ is a homomorphism from $\pi_{1}(S^{1})$
to $\mathbb{Z}$. It is surjective because $\omega_{n}$ has winding $n$ for every
integer, negative ones included.

It is injective for a reason that uses the covering. Suppose $\omega$ has winding
zero. Lift it to a path $\tilde{\omega}$ in the line starting at 0; the endpoint
is the winding number, so $\tilde{\omega}(1)=0$ and the lift is a closed loop in
the line. The line is contractible, so the lift is homotopic to a constant path,
and composing that homotopy with the exponential map gives a homotopy from
$\omega$ to the constant loop. Hence

$$
\pi_{1}(S^{1})\cong\mathbb{Z}.
$$

The same lifting argument, with the plane covering the torus, gives
$\pi_{1}(T^{2})\cong\mathbb{Z}\oplus\mathbb{Z}$: a loop is recorded by the two
winding numbers it makes around the two circles. Compare the figure-eight, a
wedge of two circles, where van Kampen gives the free group $F_{2}$. It is not
commutative: the words $ab$ and $ba$ are different elements. Its abelianisation
is $\mathbb{Z}\oplus\mathbb{Z}$, the same as the torus, so the two spaces have
isomorphic $H_{1}$ and different fundamental groups.

### The significance

The group turned topology into algebra. A question about whether two spaces are
homeomorphic can sometimes be settled by a computation with generators and
relations, and the computation is often finite even when the space is not.
Covering spaces are classified by subgroups of the group, so the lattice of
subgroups encodes the ways a space can be unwrapped, with the universal cover
corresponding to the trivial subgroup. This is the exact analogue of the Galois
correspondence, and Grothendieck turned the analogy into a theorem.

The group also reorganises older material. A knot is studied through the
fundamental group of its complement, which separates the trefoil from the unknot.
The Poincaré conjecture is a statement about which three-manifolds have trivial
fundamental group. And a closed surface is determined up to homeomorphism by its
fundamental group, which gives the classification of surfaces an algebraic proof
beside the combinatorial one.

### The connections

**[138](#w138)** defines homology, and the Hurewicz theorem says $H_{1}$ is the
abelianisation of $\pi_{1}$; the figure-eight and the torus are the standard pair
that shows the difference. **[142](#w142)** uses the fundamental group of a knot
complement as its principal invariant, computed from a diagram by the Wirtinger
presentation. **[144](#w144)** states the Poincaré conjecture, whose hypothesis
is that this group is trivial.

### The reflection

The fundamental group does not measure how large a space is, or how curved. It
measures which loops can be untangled, and in what order. That is enough to
separate a sphere from a torus, a trefoil from a circle, and one three-manifold
from another.
