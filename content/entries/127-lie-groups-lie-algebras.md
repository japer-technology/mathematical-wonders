---
id: '127'
slug: lie-groups-lie-algebras
title: Lie groups and Lie algebras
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
  latex: '[X,Y]=XY-YX'
  source: continuous symmetries ↔ infinitesimal generators
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: G
    meaning: the Lie group, a group that is also a smooth manifold
    status: unverified
  - symbol: 𝔤
    meaning: the Lie algebra of G, the tangent space at the identity with its bracket
    status: unverified
  - symbol: X, Y
    meaning: elements of the Lie algebra, read as infinitesimal generators of one-parameter subgroups
    status: unverified
  - symbol: '[X,Y]'
    meaning: the Lie bracket, measuring how far the flows of X and Y fail to commute
    status: unverified
  - symbol: exp
    meaning: the exponential map from the algebra to the group, integrating a generator to a one-parameter subgroup
    status: unverified
  - symbol: J₁, J₂, J₃
    meaning: a basis of the algebra of rotations, the three infinitesimal rotations about the coordinate axes
    status: unverified
  - symbol: θ
    meaning: an angle in radians, the parameter of a one-parameter rotation subgroup
    status: unverified
connection: "a continuous family of symmetries ↔ a finite-dimensional algebra of generators"
payoff: "The correspondence between a curved symmetry group and the linear algebra at its identity, where brackets measure non-commutation"
connections:
  - '110'
  - '202'
  - '116'
sources: []
status: editorial-review
accessibility:
  spoken: Every continuous group of symmetries is determined near its identity by a finite-dimensional vector space of infinitesimal generators, whose bracket records how two flows fail to commute, and the exponential map returns the group from those generators.
  equations:
    - alt: The product of the flow of X for time t, the flow of Y for time t, the reverse flow of X and the reverse flow of Y equals the identity plus t squared times the bracket of X and Y, plus terms of order t cubed.
      note: the group commutator whose second-order term is the bracket
    - alt: J one is the three by three matrix with first row zero, zero, zero; second row zero, zero, minus one; third row zero, one, zero. J two has first row zero, zero, one; second row zero, zero, zero; third row minus one, zero, zero. J three has first row zero, minus one, zero; second row one, zero, zero; third row zero, zero, zero.
      note: the basis of infinitesimal rotations used in the demonstration
    - alt: The bracket of J one with J two is J three, the bracket of J two with J three is J one, and the bracket of J three with J one is J two.
      note: the cyclic commutation relations of so(3)
    - alt: The exponential of theta times J three equals the identity plus sine theta times J three plus one minus cosine theta times J three squared, which is the three by three matrix with first row cosine theta, minus sine theta, zero; second row sine theta, cosine theta, zero; third row zero, zero, one.
      note: the closed form of the rotation by theta about the third axis
  status: auto
editorial:
  imported: false
  word_count: 1145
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
    - the attributions to Lie and Cartan are now checked against lie1888 and cartan1894; Killing's classification paper (Mathematische Annalen 31 to 36, 1888 to 1890) is recorded as killing1888 (added 2026-11-27)
    - the physics statements about gauge fields and the Standard Model are summaries without sources
    - the claims c1 to c5 rest on textbook Lie theory; a citation, proposed as Hall 2003, is in the bibliography (added 2026-11-27)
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

A circle has a symmetry for every angle, and there are as many of those as
there are real numbers. A finite group can be written out in a multiplication
table; this one cannot be written out at all. Yet it is determined by a small
linear object: a vector space with one extra operation. The same holds for
every continuous family of symmetries, from the rotations of space to the
gauge groups of particle physics.

What makes this worth attention is that the small object is linear. Questions
about a curved, non-linear group become questions about vectors and brackets,
which can be computed.

### The expression

The source string states a correspondence, not an equation. On one side is a
Lie group $G$: a group that is also a smooth manifold, with multiplication and
inversion smooth maps. On the other is its Lie algebra $\mathfrak{g}$, which
as a set is the tangent space at the identity and which carries a bracket.

Three things have to be said about $\mathfrak{g}$. It is a vector space, of
the same dimension as $G$. It carries a bilinear, antisymmetric bracket
obeying the Jacobi identity. And the bracket is not imposed from outside: it
is the derivative of the group’s multiplication, so a homomorphism of Lie
groups differentiates to a homomorphism of Lie algebras.

The correspondence is local, with one global qualification: the algebra
determines the group near the identity, and determines the simply connected
group outright, every other group with that algebra being a quotient by a
discrete subgroup.

### The meaning

A generator is a velocity. Every rotation passes through the identity, and the
derivative there of a one-parameter family of rotations is an angular
velocity, an axis together with a rate. The possible velocities form a vector
space, and each of them integrates back into a one-parameter subgroup.

The bracket measures the failure of two flows to commute. Follow the flow of
$X$ for a short time, then the flow of $Y$, then backwards along each. If the
flows commute the composition returns to the identity; if they do not,
something is left over, a flow in the direction $[X,Y]$. The algebra is
therefore not a flattened copy of the group. It is a copy that remembers, in
one bilinear operation, how the group twists.

### The symbols

$G$ is the Lie group, a manifold with a group structure. The algebra
$\mathfrak{g}$ is the tangent space $T_{e}G$ at the identity $e$, equipped
with the bracket $[\,\cdot,\cdot\,]$; for a group of matrices it is the
commutator $[X,Y]=XY-YX$. Elements $X$ and $Y$ of $\mathfrak{g}$ are
infinitesimal generators. The map $\exp:\mathfrak{g}\to G$ integrates a
generator to the one-parameter subgroup $t\mapsto\exp(tX)$. The matrices
$J_{1},J_{2},J_{3}$ form a basis of the algebra of rotations, and $\theta$ is
an angle in radians.

### The discovery

Sophus Lie came to continuous groups from differential equations. Through the
1870s and 1880s he studied families of transformations depending continuously
on parameters, aiming to do for differential equations what Galois had done
for algebraic ones: classify by symmetry and reduce accordingly.

The classification of the algebras came next. Wilhelm Killing, working in the
1880s, found the list of simple Lie algebras over the complex numbers — four
infinite families and five exceptions — and Élie Cartan’s thesis of 1894 put
the result on a firm footing. The modern definition of a Lie group as a
manifold with smooth operations is a twentieth-century formulation, later than
the objects it describes.

Dates, and the division of credit between Killing and Cartan, need checking
against the original papers.

### The insight

The mechanism is differentiation. Take two generators and form the group
commutator of their flows:

$$
\exp(tX)\exp(tY)\exp(-tX)\exp(-tY)=I+t^{2}[X,Y]+O(t^{3}).
$$

The first-order terms cancel, because the four linear parts add to zero. What
survives at second order is the bracket. So the bracket is forced by the group
law, and the group law near the identity is likewise forced by the bracket,
through the series that composes exponentials.

Differentiation is lossless only locally, and that is the exact content of the
correspondence. A path through the group and its velocity at the identity
carry the same information in a neighbourhood of $e$, and no more.

### The demonstration

Take the rotation group of three-dimensional space and its algebra, the
$3\times3$ skew-symmetric matrices. The three infinitesimal rotations about
the coordinate axes form a basis:

$$
J_{1}=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},\quad
J_{2}=\begin{pmatrix}0&0&1\\0&0&0\\-1&0&0\end{pmatrix},\quad
J_{3}=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}.
$$

Their brackets are the cyclic relations

$$
[J_{1},J_{2}]=J_{3},\qquad [J_{2},J_{3}]=J_{1},\qquad [J_{3},J_{1}]=J_{2},
\qquad [J_{i},J_{i}]=0.
$$

Direct multiplication confirms them: each product $J_{i}J_{j}$ has a single
nonzero entry, cancelled by the opposite entry of $J_{j}J_{i}$.

Now integrate one generator. Since $J_{3}^{3}=-J_{3}$, the powers of $J_{3}$
repeat with period four, and the exponential series collapses to a closed
form:

$$
\exp(\theta J_{3})=I+\sin\theta\,J_{3}+(1-\cos\theta)J_{3}^{2}
=\begin{pmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\ 0&0&1\end{pmatrix}.
$$

At $\theta=\pi/2$ this is the matrix sending the first basis vector to the
second, a quarter turn about the third axis, as it should be. Every
one-parameter subgroup of rotations arises this way, and the three dimensions
of the algebra match the three degrees of freedom of a rotation.

The same algebra belongs to a second group. $\mathrm{SU}(2)$, the unit
quaternions, has the same three-dimensional algebra and covers
$\mathrm{SO}(3)$ twice: a rotation through $2\pi$ is the identity in one group
and minus the identity in the other.

### The significance

The first consequence is that symmetry became calculable. Lie’s programme
reduced a differential equation by finding a continuous family of
transformations that leaves it unchanged; each generator supplies a change of
variables that removes one variable, and the reduction of order follows.

The second is physics. A gauge theory is built from a Lie group and its
algebra: the gauge field is an algebra-valued connection, and the structure
constants of the algebra fix how its components interact. The Standard Model’s
gauge group is a product of Lie groups, and its particle content is a list of
representations.

The third is geometry. A homogeneous space is a quotient $G/H$ of a Lie group
by a closed subgroup, and the sphere is $\mathrm{SO}(3)/\mathrm{SO}(2)$.
Curvature and holonomy live in this language too.

### The connections

**[110](#w110)** gives the matrix exponential, which for a matrix group is
exactly the map $\exp$ used here; differentiating it at zero returns the
generator. **[202](#w202)** turns a continuous symmetry into a conserved
quantity, and the infinitesimal generator is the object Noether’s construction
uses. **[116](#w116)** appears in continuous form: for a Lie group acting on a
manifold, the orbit is $G/H$ with $H$ the stabiliser, and the dimensions add,
$\dim G=\dim H+\dim(G/H)$.

### The reflection

The algebra is the group linearised, and linearisation has one blind spot. It
cannot see the fundamental group. $\mathrm{SO}(3)$ and $\mathrm{SU}(2)$ share
an algebra and differ by a double cover, so the continuous data determine the
group only up to that discrete ambiguity. Everything smooth is captured; the
topology is what remains.
