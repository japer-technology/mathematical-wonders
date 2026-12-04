---
id: '139'
slug: cohomology
title: Cohomology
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
  latex: H^{n}(X)
  source: Hⁿ(X)
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: a topological space, the space being measured
    status: unverified
  - symbol: n
    meaning: a non-negative integer, the degree of the cochains being considered
    status: unverified
  - symbol: C^{n}
    meaning: the group of n-cochains, homomorphisms from n-chains to the integers
    status: unverified
  - symbol: δ
    meaning: the coboundary, the dual of the boundary map, raising degree by one
    status: unverified
  - symbol: α, β
    meaning: cohomology classes, the things multiplied by the cup product
    status: unverified
  - symbol: ∪
    meaning: the cup product, combining a class of degree p with one of degree q into a class of degree p plus q
    status: unverified
  - symbol: Hom, Ext
    meaning: the two functors appearing in the universal coefficient theorem
    status: unverified
connection: "measuring holes ↔ multiplying the measurements"
payoff: "A multiplication on hole measurements that separates spaces which share identical hole counts"
connections:
  - '138'
  - '140'
  - '141'
sources: []
status: editorial-review
accessibility:
  spoken: The n-th cohomology group of a space consists of the ways of assigning a number to every closed n-dimensional piece, counting two assignments as the same when they agree on pieces that bound, and the classes can be multiplied.
  equations:
    - alt: A short exact sequence runs from the Ext group of the homology one degree below, into the cohomology group, and onto the Hom group of the homology group in the same degree, ending at zero.
      note: universal coefficient sequence
    - alt: In the wedge of the two spheres the square of the degree-two class is pulled back from the two-sphere, whose fourth cohomology group is zero, so the square vanishes.
      note: the ring difference between the two spaces
  status: auto
editorial:
  imported: false
  word_count: 1049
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
    - the cup-product attributions are verified — Alexander, On the connectivity ring of an abstract space, Ann. of Math. 37, 1936, 698–708; Kolmogorov, Homologiering des Komplexes und des lokal-bikompakten Raumes, Mat. Sb. 1(43):5, 1936, 701–706; Whitney, On products in a complex, Ann. of Math. 39, 1938. Čech 1932 and de Rham 1931 are recorded in research/references.bib; keys alexander1936, kolmogorov1936, whitney1938 added 2026-11-27
    - the mod-2 ring computation for the projective plane is standard and re-derived here, but a citable source (hatcher2002, Hatcher, Algebraic Topology) is now in the bibliography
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

Two spaces can have the same holes in every dimension and still be different
spaces. The complex projective plane and the wedge of a 2-sphere with a 4-sphere
each have one hole in dimension 2 and one in dimension 4, and no others, so their
homology groups agree exactly. They are not homotopy equivalent. The difference
appears when holes are multiplied: in the projective plane two degree-2 classes
multiply to the degree-4 class, and in the wedge they multiply to nothing.

Cohomology is the invariant that carries the multiplication. Its groups agree with
homology’s wherever both are defined, but the product is new information. That is
why the subject exists: the ring remembers intersections that the groups forget.

### The expression

$H^{n}(X)$ is the n-th cohomology group, defined from cochains: homomorphisms from
n-chains to the integers, with a coboundary $\delta$ dual to $\partial$, and
$H^{n}=\ker\delta^{n}/\operatorname{im}\delta^{n-1}$. For spaces whose homology is
finitely generated there is also a formula in terms of homology, the universal
coefficient sequence, which splits:

$$
0\longrightarrow\operatorname{Ext}\bigl(H_{n-1}(X),\mathbb{Z}\bigr)\longrightarrow H^{n}(X;\mathbb{Z})\longrightarrow\operatorname{Hom}\bigl(H_{n}(X),\mathbb{Z}\bigr)\longrightarrow 0.
$$

The splitting is not canonical, which is the first sign that cohomology is more
than the dual of homology.

The product is the cup product, a map $H^{p}(X)\times H^{q}(X)\to H^{p+q}(X)$,
associative and graded-commutative in the sense that
$\alpha\cup\beta=(-1)^{pq}\beta\cup\alpha$. With it, the direct sum of all the
cohomology groups becomes a ring.

### The meaning

A homology class is an object; a cohomology class is a measurement of objects. A
cochain assigns a number to each chain, and it descends to cohomology when it
gives the same answer on chains that differ by a boundary. So $H^{n}(X)$ is the
group of ways to measure n-dimensional holes, and the pairing with $H_{n}$ is
evaluation.

Once classes are measurements they can be multiplied: measure the front half of a
simplex with one class and the back half with another, then add over all simplices.
That is the cup product, and its geometric content is intersection. On a surface,
two degree-1 classes multiply to a class whose value on the fundamental class is
the signed number of intersections of the two curves.

### The symbols

$X$ is a topological space and $n$ a non-negative integer. $C^{n}(X)$ is the group
of n-cochains, the homomorphisms from $C_{n}(X)$ to $\mathbb{Z}$. $\delta^{n}$ is
the coboundary, defined by $(\delta^{n}\varphi)(c)=\varphi(\partial_{n+1}c)$; it
raises degree, where $\partial$ lowers it. $\alpha$ and $\beta$ are cohomology
classes, $\cup$ is the cup product, and $\operatorname{Hom}$ and
$\operatorname{Ext}$ are the two functors in the universal coefficient theorem.
$\mathbb{CP}^{2}$ is the complex projective plane and $S^{2}\vee S^{4}$ the wedge
of the two spheres.

### The discovery

Cohomology appeared in the 1930s from several directions at once. Čech constructed
a theory for arbitrary spaces; de Rham proved that on a smooth manifold the closed
forms modulo exact forms compute the same groups, which gave analysis a topological
meaning; and the cup product was defined independently by Alexander and by
Kolmogorov in the middle of the decade. Whitney’s work on products and the later
axiomatic treatment consolidated the subject.

The chronology is crowded and the attributions are easy to garble; the dates
here were checked against the recorded works on 2026-11-27 and stand.

### The insight

Contravariance is the first half of the mechanism. A continuous map $f:X\to Y$
pulls cochains back, giving $f^{*}:H^{n}(Y)\to H^{n}(X)$, so cohomology is a
contravariant functor where homology is covariant. The second half is that cochains
have a product, compatible with pullback:
$f^{*}(\alpha\cup\beta)=f^{*}\alpha\cup f^{*}\beta$.

Put the halves together and the ring becomes a tool for proving non-existence. If a
space retracts onto a subspace, the retraction pulls classes back injectively, and
any relation holding in the ring of the subspace must hold in the ring of the whole
space. In the wedge of spheres the retraction onto the 2-sphere forces the square
of the degree-2 class to vanish. In the projective plane there is no such
retraction, and the square is the top class.

### The demonstration

Compare $X=\mathbb{CP}^{2}$ with $Y=S^{2}\vee S^{4}$. Both have
$H_{0}=H_{2}=H_{4}=\mathbb{Z}$ and all other homology groups zero. Since the groups
are free, the universal coefficient theorem gives $H^{0}=H^{2}=H^{4}=\mathbb{Z}$
for both, so the cohomology groups also agree. The rings do not.

Let $\alpha$ generate $H^{2}(\mathbb{CP}^{2})$. The standard computation gives
$H^{*}(\mathbb{CP}^{2})\cong\mathbb{Z}[\alpha]/(\alpha^{3})$, so $\alpha\cup\alpha$
is a generator of $H^{4}$ and evaluates on the fundamental class to 1. In $Y$,
let $\alpha=p^{*}(\beta)$, where $\beta$ generates $H^{2}(S^{2})$ and
$p:Y\to S^{2}$ is the retraction. Then

$$
\alpha\cup\alpha=p^{*}(\beta\cup\beta)=0,
$$

because $\beta\cup\beta$ lies in $H^{4}(S^{2})$, which is zero. So the same
groups carry different rings, and the rings separate the two spaces.

A smaller computation shows the product over $\mathbb{Z}/2$. For the projective
plane the cochain complex has one group in each of degrees 0, 1 and 2, all equal to
$\mathbb{Z}/2$. The single 2-cell is attached along the square of the 1-cell, so its
boundary is twice the 1-cell, which is zero mod 2, and every coboundary vanishes.
Thus $H^{0}=H^{1}=H^{2}=\mathbb{Z}/2$, and the square of the degree-1 generator
evaluates to 1 on the 2-cell. The ring is $\mathbb{Z}/2[\alpha]/(\alpha^{3})$, and
that nonzero square records that the projective line is one-sided: its mod-2
self-intersection is odd.

### The significance

Cohomology is where characteristic classes live. The Euler class of the tangent
bundle, the Stiefel–Whitney classes of a real bundle and the Chern classes of a
complex one are cohomology classes, natural in the bundle, and their products give
characteristic numbers that constrain the geometry. The hairy-ball theorem is the
statement that the Euler class of the tangent bundle of the sphere is nonzero, and
a complex line bundle over a space is classified by its first Chern class, an
element of the second cohomology group.

The de Rham theorem makes the ring analytic: on a smooth manifold the cup product
becomes the wedge product of differential forms, and integration pairs forms with
cycles. That is the bridge which lets Stokes’s theorem be read as a statement about
cohomology. Sheaf cohomology extends the same algebra from spaces to local data,
and it is the language in which modern algebraic geometry states its vanishing
theorems.

### The connections

**[138](#w138)** defines homology, whose groups this entry dualises; the universal
coefficient theorem is the precise sense in which the duality is not exact.
**[140](#w140)** states Poincaré duality, which pairs $H^{k}$ with $H^{n-k}$ by the
cup product and so turns the ring into a statement about intersections.
**[141](#w141)** is the generalised Stokes theorem, the analytic face of the same
pairing.

### The reflection

Cohomology is not homology with the indices reversed. The groups may be dual, but
the product is an extra layer of structure, and it is the layer that sees how holes
meet. A space is not determined by its list of holes but by the algebra those holes
generate.
