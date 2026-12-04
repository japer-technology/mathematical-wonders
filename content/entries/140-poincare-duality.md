---
id: '140'
slug: poincare-duality
title: Poincaré duality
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
  latex: H_{k}(M) \leftrightarrow H^{n-k}(M)
  source: H_k(M) ↔ H^{n-k}(M)
  confidence: high
  notes: []
symbols:
  - symbol: M
    meaning: a closed connected oriented manifold, the space on which the duality holds
    status: unverified
  - symbol: n
    meaning: the dimension of the manifold, a non-negative integer
    status: unverified
  - symbol: k
    meaning: an integer between zero and n, the dimension of the homology group on the left
    status: unverified
  - symbol: '[M]'
    meaning: the fundamental class, the top-dimensional homology class determined by the orientation
    status: unverified
  - symbol: ∩
    meaning: the cap product, pairing a cohomology class with a homology class and lowering degree
    status: unverified
  - symbol: b_{k}
    meaning: the k-th Betti number, the rank of the free part of the k-th homology group
    status: unverified
connection: "holes of dimension k ↔ holes of dimension n minus k"
payoff: "The ability to predict one half of a manifold's hole structure from the other half"
connections:
  - '129'
  - '139'
  - '141'
sources: []
status: editorial-review
accessibility:
  spoken: On a closed oriented manifold of dimension n, the holes of dimension k and the holes of dimension n minus k are matched one for one, and the matching is given by intersecting cycles that meet in finitely many points.
  equations:
    - alt: Capping with the fundamental class gives a map from the cohomology group in degree n minus k to the homology group in degree k.
      note: the map that realises the duality
    - alt: The Euler characteristic is the alternating sum of the Betti numbers, and it equals zero when the dimension is odd because the terms cancel in pairs.
      note: numerical consequence of the symmetry of Betti numbers
  status: auto
editorial:
  imported: false
  word_count: 1058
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
    - the 1892/1895 dating was checked on 2026-11-27; no 1893 paper appears in the standard bibliography; the preliminary note is dated 1892 (Comptes rendus 115, 633-636), the memoir 1895
    - Poul Heegaard's 1898 dissertation, which found the error, is now recorded in research/references.bib as heegaard1898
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

On a closed oriented surface, holes come in pairs of complementary dimension. A
torus has two independent loops and one cavity; a sphere has no loops and one
cavity; a surface of genus two has four loops and one cavity. There is a rule
behind the examples, and it is exact: the k-th homology and the (n−k)-th
cohomology of a closed oriented n-manifold are the same group.

The rule is not a coincidence. It is forced by the existence of a fundamental
class, one top-dimensional class representing the whole manifold, and by the fact
that two cycles of complementary dimension in a closed n-manifold meet in finitely
many points. Poincaré duality says that this intersection pairing is perfect.

### The expression

For a closed, connected, oriented manifold $M$ of dimension $n$, and for each
integer $k$, there is an isomorphism between $H_{k}(M;\mathbb{Z})$ and
$H^{n-k}(M;\mathbb{Z})$. The map is the cap product with the fundamental class,

$$
-\cap[M]:H^{n-k}(M;\mathbb{Z})\longrightarrow H_{k}(M;\mathbb{Z}).
$$

The hypotheses are not decoration. Closed means compact without boundary;
connected makes the fundamental class a single generator rather than one per
component; oriented means a consistent choice of orientation across the manifold.
Without orientability the statement survives with $\mathbb{Z}/2$ coefficients and
fails with $\mathbb{Z}$.

### The meaning

The cap product has a geometric reading. A class in $H^{n-k}$ measures
(n−k)-chains, and in a closed oriented manifold every such measurement is realised
by intersecting with a k-cycle. Duality then says that the manifold is a closed
arena in which holes of complementary dimension are bound to meet.

A useful picture: a 1-cycle and a 1-cycle in a surface meet in points; a 0-cycle
and a 2-cycle in a three-manifold meet in points; a k-cycle and an (n−k)-cycle in
an n-manifold meet in points, and the count is the pairing. Homology describes the
holes, cohomology describes the ways of cutting across them, and duality says the
two descriptions have the same size.

### The symbols

$M$ is a closed connected oriented manifold of dimension $n$, and $k$ is an integer
between 0 and $n$. $H_{k}(M;\mathbb{Z})$ is the k-th homology group with integer
coefficients, and $H^{n-k}(M;\mathbb{Z})$ the (n−k)-th cohomology group.
$[M]\in H_{n}(M;\mathbb{Z})$ is the fundamental class, the generator determined by
the orientation. $\cap$ is the cap product, pairing a cohomology class with a
homology class and lowering degree. $\mathbb{Z}/2$ denotes the two-element field,
used when the manifold is not orientable.

### The discovery

Poincaré stated the duality in his work on analysis situs of the early 1890s,
announced in a note of 1892 and developed in the memoir of 1895, and
the first proof was wrong. Heegaard found the error and Poincaré returned to the
question in later supplements; the corrected treatment is one reason the memoir is
remembered as the founding document of algebraic topology rather than as a
collection of results.

The formulation in terms of the cap product and the fundamental class is due to
Lefschetz, writing in the 1920s, and it made the theorem provable in the generality
it now has. The exact sequence of papers and the nature of Poincaré’s error are
unverified here.

### The insight

The fundamental class is what makes the theorem possible. In a closed oriented
n-manifold the top homology group is infinite cyclic, and its generator is the sum
of all the top-dimensional cells with the signs given by the orientation. Every
top-dimensional cycle is a multiple of that one class, so the manifold has exactly
one top-dimensional class.

Capping with it turns a measurement into an object. In the cell picture, a cochain
that measures (n−k)-cells corresponds to a chain on the dual cell decomposition,
whose k-cells are the duals of those (n−k)-cells, and capping with the whole
manifold performs that transfer. The theorem says the transfer is invertible: no
information is lost, so the two groups have the same size. The proof is a
computation with the chain complex of a triangulation, but the reason it can work
is the uniqueness of the fundamental class.

### The demonstration

Check the statement on the torus, where $n=2$. Its Betti numbers are $b_{0}=1$,
$b_{1}=2$ and $b_{2}=1$, so the homology groups are $\mathbb{Z}$, $\mathbb{Z}^{2}$
and $\mathbb{Z}$ in degrees 0, 1 and 2. Since they are free, the cohomology groups
are their duals, and duality demands $H_{0}\cong H^{2}$, $H_{1}\cong H^{1}$ and
$H_{2}\cong H^{0}$. Substituting, $\mathbb{Z}\cong\mathbb{Z}$,
$\mathbb{Z}^{2}\cong\mathbb{Z}^{2}$ and $\mathbb{Z}\cong\mathbb{Z}$. All three
hold.

Now break orientability and watch it fail. For the projective plane with integer
coefficients, $H_{0}=\mathbb{Z}$, $H_{1}=\mathbb{Z}/2$ and $H_{2}=0$. The universal
coefficient theorem gives $H^{1}$ as the direct sum of
$\operatorname{Hom}(\mathbb{Z}/2,\mathbb{Z})$, which is zero because a homomorphism
from a two-element group to the integers must be trivial, and
$\operatorname{Ext}(\mathbb{Z},\mathbb{Z})$, which is also zero. So duality would
require $H_{1}\cong H^{1}$, that is $\mathbb{Z}/2\cong 0$, which is false. With
$\mathbb{Z}/2$ coefficients the same computation gives $\mathbb{Z}/2$ in all three
degrees, and duality holds. Orientability is exactly what the fundamental class
needs.

A numerical consequence follows. Duality gives $b_{k}=b_{n-k}$, so when $n$ is odd
the Betti numbers cancel in pairs in the alternating sum:

$$
\chi(M)=\sum_{k=0}^{n}(-1)^{k}b_{k}=0.
$$

Every closed odd-dimensional manifold has Euler characteristic zero.

### The significance

Duality halves the work. To know the cohomology of a closed oriented manifold it
suffices to know its homology, and the two lists of Betti numbers are mirror
images, so a computation in one degree gives a computation in the complementary
degree for free. In dimension four the pairing on middle-degree classes is the
intersection form, the central invariant in the classification of four-manifolds
with trivial fundamental group: Freedman’s work used the form over the integers,
and Donaldson’s used its definiteness to rule out most forms for smooth
manifolds.

The theorem also generalises in ways that inherit its role. Manifolds with boundary
have Poincaré–Lefschetz duality, pairing homology with relative cohomology;
non-orientable manifolds have the $\mathbb{Z}/2$ version; sheaves on a manifold have
Verdier duality, the same statement in the language of derived categories. Each
time a single top-dimensional object makes measurement and intersection
interchangeable.

### The connections

**[139](#w139)** defines cohomology, and the cup product is the multiplication that
duality turns into the intersection pairing. **[141](#w141)** is the generalised
Stokes theorem, which pairs a form with the fundamental class: the same evaluation,
written analytically. **[129](#w129)** defines the Euler characteristic, whose
symmetry $b_{k}=b_{n-k}$ forces it to vanish when the dimension is odd.

### The reflection

Poincaré duality is a conservation law for holes. In a closed oriented manifold a
hole of dimension k and a hole of dimension n−k are two descriptions of one
pairing, and neither can exist without the other. The shape is not a list of
independent features but an algebra in which every feature has a complement.
