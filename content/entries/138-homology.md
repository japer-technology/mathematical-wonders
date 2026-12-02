---
id: '138'
slug: homology
title: Homology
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
  latex: H_{n}(X)
  source: Hₙ(X)
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: a topological space, described by a chosen decomposition into cells or simplices
    status: unverified
  - symbol: n
    meaning: a non-negative integer, the dimension of the chains being considered
    status: unverified
  - symbol: C_{n}
    meaning: the abelian group of n-chains, formal sums of n-dimensional pieces with integer coefficients
    status: unverified
  - symbol: ∂
    meaning: the boundary homomorphism, lowering dimension by one and satisfying partial composed with partial equals zero
    status: unverified
  - symbol: Z_{n}
    meaning: the group of n-cycles, the kernel of the boundary map
    status: unverified
  - symbol: B_{n}
    meaning: the group of n-boundaries, the image of the boundary map from one dimension higher
    status: unverified
  - symbol: b_{n}
    meaning: the n-th Betti number, the rank of the free part of the n-th homology group
    status: unverified
connection: "closed loops that do not bound ↔ integer linear algebra"
payoff: "A recipe that computes hole counts from integer matrices, independent of any chosen triangulation"
connections:
  - '129'
  - '137'
  - '140'
sources: []
status: editorial-review
accessibility:
  spoken: The n-th homology group of a space is the group of closed n-dimensional pieces that are not themselves the boundary of anything, taken modulo the ones that are.
  equations:
    - alt: The chain complex of the tetrahedron surface runs from the integers to the fourth power, through the boundary map to the integers to the sixth power, through the next boundary map to the integers to the fourth power, and then to zero.
      note: chain complex of the worked example
    - alt: The Euler characteristic equals four minus six plus four, which is two, and also equals one minus zero plus one, which is two.
      note: the cell count and the Betti number count agree
  status: auto
editorial:
  imported: false
  word_count: 1119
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
    - the Noether 1925 attribution now rests on weibel1999, whose entry in the bibliography records the report and the Göttingen lectures; a primary source for the lectures would still be welcome
    - the agreement of simplicial, singular and cellular homology follows from the Eilenberg-Steenrod uniqueness theorem; the bibliography has the 1945 PNAS announcement (eilenbergsteenrod1945) but not their 1952 book Foundations of Algebraic Topology, where the full theorem appears
    - the second complement to Poincaré's Analysis situs (Proceedings of the London Mathematical Society 32, 1900) is in the bibliography (added 2026-11-27) alongside poincare1895 and poincare1904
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

Take the surface of a tetrahedron: four triangles, six edges, four corners. Ask
how many holes it has, and the question sounds as though it needs a picture and
a judgement. It does not. Write the two matrices that record which triangles have
which edges and which edges have which corners, take their ranks, and the answer
falls out: both ranks are three, and the surface has one two-dimensional hole and
none of dimension one.

The wonder is that this works at all, and that it works the same way for every
triangulation of the same shape. A finite computation with integer matrices
produces an answer that depends only on the space, not on the subdivision, not on
the coordinates, not on a metric.

### The expression

$H_{n}(X)$ is the n-th homology group, defined from a chain complex: a sequence
of abelian groups $C_{n}$ of n-chains together with boundary homomorphisms
$\partial_{n}:C_{n}\to C_{n-1}$ satisfying
$\partial_{n-1}\circ\partial_{n}=0$. Then
$H_{n}=\ker\partial_{n}/\operatorname{im}\partial_{n+1}$. The kernel consists of
cycles, the image of boundaries, and the quotient counts cycles that are not
boundaries.

The definition is a quotient of groups, so the composite must vanish for the
question to make sense; that is what $\partial^{2}=0$ supplies. For a simplicial
complex each $C_{n}$ is free abelian on the n-simplices, and the boundary matrices
have entries in $0$, $1$ and $-1$, so everything reduces to integer linear
algebra.

### The meaning

A cycle is a closed object: an edge path with no endpoints, a closed surface with
no border. A boundary is a cycle that is the edge of something one dimension
higher. Homology identifies cycles that differ by boundaries, so its classes are
closed but not filled in. $H_{1}$ counts independent loops that fail to bound,
$H_{2}$ counts enclosed cavities, $H_{0}$ counts connected components.

The quotient also keeps torsion. A loop that goes twice round a one-sided circle
in the projective plane bounds a patch, while a single traversal does not; over
the integers this shows up as $H_{1}(\mathbb{RP}^{2})\cong\mathbb{Z}/2$. The
Betti number sees none of that.

### The symbols

$X$ is a topological space, $n$ a non-negative integer, and $C_{n}(X)$ the free
abelian group on the n-dimensional pieces of a chosen decomposition.
$\partial_{n}$ is the boundary map; on a simplex with vertices $v_{0}$ to
$v_{n}$ it gives the alternating sum of the faces, omitting one vertex at a time.
$Z_{n}=\ker\partial_{n}$ is the group of cycles and
$B_{n}=\operatorname{im}\partial_{n+1}$ the group of boundaries. $b_{n}$ is the
rank of $H_{n}$, the n-th Betti number, and $\mathbb{Z}/2$ the two-element group.

### The discovery

Homology grew out of Poincaré’s analysis situs, where incidence numbers between
cells were introduced to compute the numbers Betti had studied for surfaces.
Poincaré’s treatment was combinatorial, and the group-theoretic
formulation came later; it is usually credited to a suggestion of Emmy Noether
around 1925 that the Betti numbers be defined as ranks of quotient groups rather
than as counts of independent cycles.

The axioms that make homology unique were isolated by Eilenberg and Steenrod in
1945, and they show that simplicial, singular and cellular homology agree where
all three are defined. Those dates are unverified here.

### The insight

Everything follows from $\partial^{2}=0$. It says that the boundary of a boundary
is empty, so every boundary is a cycle and the quotient makes sense. It also says
that the boundary maps form a chain whose images sit inside the kernels of the
next map, and that nesting is what forces the ranks to satisfy the Euler–Poincaré
relation.

The computability comes from the same place. Over a field, homology is determined
by the ranks of the boundary matrices, and the alternating sum of those ranks
telescopes to the alternating sum of the numbers of cells. So the Euler
characteristic can be computed by counting cells, without computing a homology
group at all, and the answer does not depend on the subdivision. Over the integers
the matrices have a finer invariant, the Smith normal form, and the torsion is
read from its diagonal.

### The demonstration

Triangulate the surface of a tetrahedron: four vertices, six edges, four
triangular faces, no solid. Orient each edge from the lower-indexed vertex to the
higher, and each face by the order of its vertices. The chain complex is

$$
0\longrightarrow\mathbb{Z}^{4}\xrightarrow{\partial_{2}}\mathbb{Z}^{6}\xrightarrow{\partial_{1}}\mathbb{Z}^{4}\longrightarrow 0.
$$

The map $\partial_{1}$ sends an edge to head minus tail, so its image is spanned
by differences of vertices and its rank is three. The kernel of $\partial_{1}$
therefore has dimension $6-3=3$: it consists of the closed edge combinations. The
map $\partial_{2}$ sends a face to the signed sum of its three boundary edges, and
its rank is also three. Since $\partial_{1}\partial_{2}=0$, the image of
$\partial_{2}$ lies inside the kernel of $\partial_{1}$, and equal dimensions make
the two subspaces equal.

Hence $H_{1}=0$: every closed path on the surface bounds a patch. Also
$H_{0}=\mathbb{Z}$ because the surface is connected, and
$H_{2}=\ker\partial_{2}=\mathbb{Z}$ because no 3-simplices exist and the kernel
has dimension $4-3=1$. The Betti numbers are $1$, $0$ and $1$, and

$$
\chi=4-6+4=2=1-0+1.
$$

The count of cells and the count of holes agree, as the Euler–Poincaré formula
requires. For the circle, one vertex and one edge give $\partial_{1}=0$, so
$H_{1}=\mathbb{Z}$ and the single loop is detected.

### The significance

Homology is the reason holes became computable. Before it a hole was something one
pointed at in a drawing; after it a hole is a class in a finitely generated
abelian group, and two spaces can be compared group by group. The Euler–Poincaré
formula turns the Euler characteristic from a combinatorial accident into a
topological invariant, which is what lets it be computed from any cell
decomposition.

The construction propagates. With coefficients in a field the groups are vector
spaces and the ranks are the Betti numbers; with integer coefficients torsion
appears; with $\mathbb{Z}/2$ coefficients the orientation bookkeeping disappears.
Singular homology extends the construction to any space, and persistent homology
applies it to finite point clouds by tracking when classes are born and die as a
parameter grows.

### The connections

**[129](#w129)** defines the Euler characteristic, and the Euler–Poincaré formula
is the statement that its alternating sum of Betti numbers equals the alternating
count of cells. **[137](#w137)** defines the fundamental group, whose
abelianisation is $H_{1}$ by the Hurewicz theorem. **[140](#w140)** states
Poincaré duality, which constrains the Betti numbers of a closed oriented
manifold to be symmetric and is proved with the same chain-level machinery.

### The reflection

Homology is a lossy compression with a precise specification: it keeps what
linear algebra can see of a shape and discards the rest. What is discarded
includes knotting, since a trefoil and a circle have complements with the same
homology, and the theory of knot invariants exists to recover part of what is
thrown away.
