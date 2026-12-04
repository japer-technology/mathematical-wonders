---
id: '116'
slug: orbit-stabiliser-theorem
title: Orbit–stabiliser theorem
part:
  numeral: VIII
  slug: algebra-symmetry
  title: Algebra, Symmetry & Structure
discipline: abstract algebra
themes:
- groups
- symmetry
- abstract-algebra
expression:
  kind: math
  latex: '|G|=|\operatorname{Orb} (x)|\cdot |\operatorname{Stab} (x)|'
  source: '|G|=|Orb(x)|·|Stab(x)|'
  confidence: high
  notes: []
symbols:
- symbol: G
  meaning: the finite group whose elements are the symmetries being counted
  status: unverified
- symbol: X
  meaning: the set on which the group acts, such as the vertices of a cube
  status: unverified
- symbol: x
  meaning: a chosen point of X whose orbit and stabiliser are being counted
  status: unverified
- symbol: 'Orb(x)'
  meaning: the orbit of x, the set of all points reachable from x by group elements
  status: unverified
- symbol: 'Stab(x)'
  meaning: the stabiliser of x, the subgroup of elements that leave x fixed
  status: unverified
- symbol: 'g·x'
  meaning: the point reached from x by applying the group element g
  status: unverified
connection: "motion available to a point ↔ symmetry left over at that point"
payoff: "The trade-off: symmetry spent moving a point is symmetry no longer holding it still, and the two multiply to the group's size"
connections:
- '114'
- '117'
- '027'
sources:
- burnside1897
status: editorial-review
accessibility:
  spoken: For a finite group acting on a set, the order of the group equals the number of places a chosen point can be moved to, multiplied by the number of group elements that leave that point where it is.
  equations:
  - alt: Twenty-four equals eight times three, equals six times four, equals twelve times two, equals four times six, equals three times eight, the five ways the twenty-four rotations of a cube split into an orbit size and a stabiliser size.
    note: five actions of the cube's rotation group
  equations:
    - alt: "The worked orbit-stabiliser count: twenty-four equals eight times three, equals six times four, equals twelve times two, equals four times six, equals three times eight."
  status: auto
editorial:
  imported: false
  word_count: 1116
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
  - "wave 4 verification (2026-11-27): the 1897 first edition was checked at §104 Theorem I (orbit-stabiliser in transitive-group form) and §26; the absence of a single originating paper is consistent with the entry's account and the Frobenius 1887 attribution of the counting lemma"
  - the body-diagonal stabiliser is described in words and checked by computation, not proved geometrically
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

A cube has a vertex that rotation can carry to any of eight places, and three
rotations leave it where it started. Multiply: $8\times3=24$, the number of
rotations of the cube. The same arithmetic works for the faces, $6\times4$; for
the edges, $12\times2$; and for the pairs of opposite faces, $3\times8$. One
identity is doing all of that, on five different sets.

The pattern is a trade-off. Symmetry spent moving a point around is symmetry no
longer available to hold it still, and the two quantities multiply to the size of
the group. Nothing is lost and nothing is counted twice.

### The expression

$|G|=|\operatorname{Orb}(x)|\cdot|\operatorname{Stab}(x)|$ is a theorem about a
finite group acting on a set. $G$ is finite, $X$ is a set, and each element of
$G$ gives a bijection of $X$ in a way that respects composition, with the identity
acting trivially. For a chosen point $x$, the orbit is the set of all images
$g\cdot x$, and the stabiliser is the set of elements that fix $x$.

The stabiliser is a subgroup, closed under products and inverses, so Lagrange’s
theorem applies to it. The orbit is a subset of $X$ and not of $G$, and that is
where the theorem adds something to Lagrange: the index of the stabiliser is also
the number of points in the orbit.

### The meaning

The orbit map $g\mapsto g\cdot x$ runs from the group to the set, and the theorem
describes its fibres. Every point of the orbit is hit by the same number of group
elements, namely $|\operatorname{Stab}(x)|$, so the group is spread evenly over
the orbit. Counting the group means counting the target and multiplying by the
fibre size.

The trade-off has a physical reading. A point with a large stabiliser is hard to
move, so its orbit is small; a point with no symmetry at all is carried
everywhere, so its orbit is as large as the group. The product stays fixed.

### The symbols

$G$ is the finite group acting on the set $X$. A point of $X$ is written $x$, and
$g\cdot x$ is the point it is carried to by $g$. The orbit
$\operatorname{Orb}(x)$ collects all the $g\cdot x$, and the stabiliser
$\operatorname{Stab}(x)$ collects the elements with $g\cdot x=x$. Vertical bars
denote cardinality, so $|G|$ is the order of the group and
$|\operatorname{Orb}(x)|$ is the number of points in the orbit.

The action is a homomorphism from $G$ into the symmetric group of $X$, and the
stabiliser is the set of elements whose permutation fixes $x$.

### The discovery

There is no paper to cite for this theorem, and that is worth saying rather than
disguising. The result is the meeting point of two ideas that arrived separately:
the decomposition of a group into cosets, which Lagrange’s theorem already counts,
and the idea of a group acting on a set, which became standard late in the
nineteenth century. Burnside’s 1897 textbook presents the theorem in recognisable
form and uses it for the counting that now bears his name.

Calling it a discovery may be the wrong description. It is a structural identity
that became visible once both halves existed, and its attribution is **diffuse**
in the literature.

### The insight

The fibres of the orbit map are cosets. Suppose $g\cdot x=h\cdot x$. Then
$h^{-1}\cdot(g\cdot x)=x$, and because the action respects composition,
$(h^{-1}g)\cdot x=x$, so $h^{-1}g$ lies in the stabiliser. That is exactly the
condition for $g$ and $h$ to lie in the same left coset of
$\operatorname{Stab}(x)$.

So the orbit map induces a bijection between the left cosets of the stabiliser
and the points of the orbit. The orbit size is the index of the stabiliser, and
Lagrange’s theorem turns that index into $|G|/|\operatorname{Stab}(x)|$.
Multiplying through gives the theorem.

The one idea is that the fibre over $x$ is a coset.

### The demonstration

Take the 24 rotations of the cube and let them act on five different sets of
features. Composing all 24 rotations explicitly gives the following counts.

A chosen vertex has orbit 8, and the rotations fixing it are the identity and the
two 120-degree turns about the body diagonal through it, so $8\cdot3=24$. A
chosen face has orbit 6 and stabiliser 4, the rotations about its axis. A chosen
edge has orbit 12 and stabiliser 2, the identity and the half-turn about the axis
through that edge and its opposite. A pair of opposite faces has orbit 3 and
stabiliser 8. A body diagonal has orbit 4 and stabiliser 6.

$$
24=8\cdot3=6\cdot4=12\cdot2=4\cdot6=3\cdot8
$$

The body-diagonal case is the one that catches people out. Only three rotations
fix a diagonal by turning about it; three more, the half-turns about axes
perpendicular to it, exchange its two ends and so preserve the diagonal as a
set. Those three supply the six, and without them the product would be 12 rather
than 24.

### The significance

The theorem makes every orbit size divide $|G|$ immediately, which is what allows
Burnside’s lemma to be an exact average rather than an approximation. Applied to
the conjugation action it gives the class equation, since the orbit of an element
is its conjugacy class and its stabiliser is its centraliser. Applied to the
action on the cosets of a subgroup it returns Lagrange’s theorem.

The computational use is broader. Counting distinct colourings, molecular
substitution patterns or graphs up to isomorphism all begin by naming a group
action and then asking for orbit sizes, and each orbit size is an index.

### The connections

**[114](#w114)** is the special case: let $G$ act on the left cosets of $H$, and
the orbit of the coset $H$ is everything while the stabiliser is $H$, so the
theorem reduces to $|G|=|H|\cdot[G:H]$. **[117](#w117)** is the theorem applied to
conjugation, where the orbits are conjugacy classes and the stabilisers are
centralisers. **[027](#w027)** counts pairs of a group element and a point it
fixes, and grouping those pairs by orbit is this theorem applied at each point,
which is why Burnside’s average comes out exact.

### The reflection

The theorem is an equality, not an inequality, and the difference matters. An
inequality would say that a large orbit leaves little symmetry; the equality says
exactly how much is left. That precision is what makes it usable in both
directions, to compute a stabiliser from an orbit count or an orbit count from a
stabiliser.
