---
id: '119'
slug: first-isomorphism-theorem
title: First isomorphism theorem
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
  latex: G/\ker \varphi \cong im \varphi
  source: G/ker φ ≅ im φ
  confidence: medium
  notes:
  - 'left in math mode as variables: im'
symbols:
- symbol: G
  meaning: the domain group whose elements are being mapped
  status: unverified
- symbol: H
  meaning: the codomain group that contains the image of the map
  status: unverified
- symbol: φ
  meaning: a group homomorphism from G to H, so that the image of a product is the product of the images
  status: unverified
- symbol: ker φ
  meaning: the kernel, the set of elements of G that the map sends to the identity of H
  status: unverified
- symbol: im φ
  meaning: the image, the set of values the map actually takes in H
  status: unverified
- symbol: G/ker φ
  meaning: the quotient group whose elements are the cosets of the kernel
  status: unverified
- symbol: 1_H
  meaning: the identity element of the codomain group H
  status: unverified
- symbol: ≅
  meaning: isomorphic, meaning related by a bijection that preserves the group operation
  status: unverified
connection: "a map’s loss of information ↔ the quotient by its kernel"
payoff: "The reversal of a construction: every quotient is the image of some map, and every normal subgroup someone's kernel"
connections:
- '120'
- '099'
- '121'
sources:
- noether1927
- waerden1930
status: editorial-review
accessibility:
  spoken: The quotient of a group by the kernel of a homomorphism is isomorphic to the image of that homomorphism, so the group modulo everything the map forgets is exactly what the map sees.
  equations:
  - alt: The kernel of phi is the set of elements g of G whose image under phi is the identity of H.
    note: defines the kernel
  - alt: Phi of g prime equals phi of g times phi of k, which equals phi of g, when g prime is g times an element k of the kernel.
    note: shows the map is constant on each coset of the kernel
  - alt: Phi of t equals e to the power two pi i t, a map from the real line onto the unit circle.
    note: the exponential map used in the demonstration
  - alt: e to the power two pi i times two point seven equals e to the power two pi i times zero point seven, because the two inputs differ by the integer two.
    note: numerical check that two numbers in the same coset have the same image
  equations:
    - alt: "The kernel of phi: the set of group elements g with phi of g equal to the identity of H."
    - alt: "The coset independence check: phi of g prime equals phi of g times phi of k, which equals phi of g."
    - alt: "The example homomorphism from the real line to the circle: phi of t equals e to the two pi i t."
    - alt: "The worked wrap-around: e to the two pi i times two point seven equals e to the two pi i times zero point seven plus two, which equals e to the two pi i times zero point seven."
  status: auto
editorial:
  imported: false
  word_count: 1247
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
  - "wave 4 verification (2026-11-27): the attribution to Noether (1927, Math. Ann. 96, 26-61) and the route through van der Waerden's Moderne Algebra (1930) were checked against the Wikipedia account of the paper and the textbook (secondary); the primary texts were not read line by line"
  - "the claim that the numbering of the isomorphism theorems varies between textbooks is confirmed by the Wikipedia comparison of van der Waerden and Durbin against other textbooks (secondary); a survey of editions remains open"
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

A homomorphism can destroy information, and it does so in a disciplined way.
Everything the map cannot see is gathered into one subgroup; everything it can
see is its image. The theorem says those two collections are not merely
related but the same structure, so a single quotient holds the whole of what
the map preserves.

That has a practical face. Quotient groups are usually introduced as a
construction and justified by examples. The theorem turns the construction
around: every quotient is the image of a map, and every normal subgroup is
somebody’s kernel.

### The expression

The relation is an isomorphism of groups, not a bijection of underlying sets.
It asserts that the quotient of $G$ by the kernel of $\varphi$ is isomorphic
to the image: there is a bijection between cosets $g\ker\varphi$ and values
$\varphi(g)$ that respects the operation.

$G$ and $H$ may be any groups, finite or infinite, abelian or not. The map
must be a homomorphism, so $\varphi(gh)=\varphi(g)\varphi(h)$ for all $g$ and
$h$ in $G$. The kernel,

$$
\ker\varphi=\{g\in G:\varphi(g)=1_H\},
$$

is then automatically a normal subgroup, and that automatic normality is what
makes the quotient available at all. The image is a subgroup of $H$, but it
need not be normal in $H$.

### The meaning

Think of $\varphi$ as an instrument with fixed resolution. Two elements are
indistinguishable exactly when they differ by an element of the kernel, and
the quotient $G/\ker\varphi$ is the set of distinctions the instrument can
make. The theorem says it reads that quotient faithfully: nothing is forgotten
twice and nothing is invented.

A second way to say it uses injectivity. A map fails to be injective because
several inputs share an output; the repair is to stop counting those inputs
separately. Quotienting by the kernel performs exactly that repair, the
smallest that works. Surjectivity is repaired by shrinking the target to
the image. Do both, and an arbitrary homomorphism becomes an isomorphism.

### The symbols

$G$ is the domain and $H$ the codomain. The map $\varphi$ is a homomorphism,
and $\ker\varphi$ is the set of elements it sends to $1_H$, the identity of
$H$. The kernel contains the identity of $G$ and is closed under
multiplication and inverses; it is normal, meaning
$g(\ker\varphi)g^{-1}=\ker\varphi$ for every $g$ in $G$.

The image is the set of values actually taken. The quotient $G/\ker\varphi$
has as its elements the cosets $g\ker\varphi$, each the full preimage of one
value $\varphi(g)$. The symbol $\cong$ means isomorphic: a bijection
preserving multiplication.

### The discovery

The statement belongs to the period when quotient groups and homomorphisms
became separate, named objects, which is the 1920s rather than the 1830s. It
is usually credited to Emmy Noether and reached a wide readership through van
der Waerden’s Moderne Algebra. Numbering the isomorphism theorems is a later
textbook convention, and the numbering differs between books, so “first”
describes a place in a chapter, not a logical priority.

The content could not be stated earlier in this form, because the quotient
group is part of the statement. Galois and his successors handled permutation
groups and their coset decompositions; the general theorem waits for the
abstract group. The attribution is provisional and needs checking against the
primary literature.

### The insight

The mechanism is that $\varphi$ is constant on cosets. If $g'=gk$ with $k$ in
the kernel, then

$$
\varphi(g')=\varphi(g)\varphi(k)=\varphi(g),
$$

so every element of the coset $g\ker\varphi$ has the same image, and the rule
$g\ker\varphi\mapsto\varphi(g)$ is a function rather than a relation with
choices.

It is a homomorphism because $\varphi$ is. It is injective because a coset
that lands on $1_H$ consists of elements the map kills, which is to say it is
the kernel itself, the identity of the quotient. It is surjective onto the
image by construction. The principle is worth naming: an injective map is a
quotient by its kernel, and a surjective map is a restriction of its target.
Every homomorphism is a quotient map followed by an isomorphism followed by an
inclusion.

### The demonstration

Take the additive group of real numbers and the circle of complex numbers of
modulus one under multiplication. The map

$$
\varphi(t)=e^{2\pi i t}
$$

is a homomorphism, since $e^{2\pi i(s+t)}=e^{2\pi i s}e^{2\pi i t}$. Its
kernel is the set of $t$ with $e^{2\pi i t}=1$, exactly the integers, and its
image is the whole circle. The theorem therefore reads
$\mathbb{R}/\mathbb{Z}\cong S^{1}$: the line modulo the integers is the
circle.

The arithmetic is easy to check. The numbers $2.7$ and $0.7$ differ by $2$, an
integer, so they lie in the same coset, and

$$
e^{2\pi i\cdot 2.7}=e^{2\pi i(0.7+2)}=e^{2\pi i\cdot 0.7}.
$$

A numerical evaluation agrees to about $10^{-15}$, the floating-point form of
an exact identity. Two numbers in different cosets, say $0.3$ and $0.8$, give
different points of the circle.

The pattern repeats in linear algebra. The determinant is a homomorphism from
the invertible $2\times2$ real matrices to the nonzero reals. Its kernel is
the matrices of determinant $1$, and its image is all of
$\mathbb{R}^{\times}$, since the diagonal matrix with entries $d$ and $1$ has
determinant $d$. Two matrices lie in the same coset exactly when their
determinants agree: the matrix with rows $(2,1)$ and $(1,1)$ has determinant
$1$ and represents the identity coset, while the diagonal matrix with entries
$3$ and $1$ represents $3$.

### The significance

The theorem is the reason quotient constructions can be recognised and not
only built. Given a normal subgroup $N$, the quotient map $G\to G/N$ has
kernel $N$, so every normal subgroup is a kernel. Given a homomorphism, its
kernel is the complete list of what it forgets. The two descriptions match,
and the match lets a proof move between them.

Rank–nullity is the same theorem for vector spaces. For a linear map
$T:V\to W$, $V/\ker T$ is isomorphic to $\operatorname{im}T$, and dimensions
give $\dim V=\dim\ker T+\dim\operatorname{im}T$. For finite groups the
corresponding count is $|G|=|\ker\varphi|\cdot|\operatorname{im}\varphi|$,
since the cosets of the kernel are the fibres of the map.

One more consequence: finite groups of coprime order admit only the trivial
homomorphism between them, since the image has order dividing both orders.

### The connections

**[120](#w120)** builds the quotient that stands on the left of the
isomorphism; without a group structure on the cosets there is nothing to
compare. **[099](#w099)** is the same statement for vector spaces, where the
isomorphism turns into the rank–nullity equation. **[121](#w121)** carries the
pattern to rings, with the kernel an ideal rather than a normal subgroup.

### The reflection

What the theorem rules out is the hope that a homomorphism loses information
in a scattered way. The loss is always one normal subgroup, the surviving
structure is always the quotient by it, and the map between them is always an
isomorphism. That leaves a single question open about any homomorphism: which
normal subgroup is its kernel. Everything else about the map follows from the
answer.
