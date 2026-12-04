---
id: '115'
slug: cayley-theorem
title: Cayley’s theorem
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
  latex: 'G\hookrightarrow S_{|G|}'
  source: every group ≅ a permutation group
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: G
  meaning: an arbitrary group, written multiplicatively
  status: unverified
- symbol: e
  meaning: the identity element of G
  status: unverified
- symbol: '|G|'
  meaning: the order of G, written n in the counting argument
  status: unverified
- symbol: L_{g}
  meaning: left multiplication by g, the map sending x to gx
  status: unverified
- symbol: Sym(G)
  meaning: the group of all bijections of G to itself, with composition as its operation
  status: unverified
- symbol: S_{n}
  meaning: the symmetric group on n symbols, isomorphic to Sym(G) when G has n elements
  status: unverified
connection: "an abstract group ↔ a concrete group of rearrangements"
payoff: "The collapse of the abstract and the concrete: every group is permutations, with the group itself as the set permuted"
connections:
- '113'
- '126'
- '128'
sources:
- cayley1854
status: editorial-review
accessibility:
  spoken: Every group is isomorphic to a group of permutations of some set, because each element can be read as the rearrangement that multiplies every element of the group on the left.
  equations:
  - alt: The four left translations of the integers modulo four are the identity, the four-cycle, the double transposition and the reversed four-cycle.
    note: the left regular representation of the cyclic group of order four
  equations:
    - alt: "The four left multiplications in the cyclic group of order four: L zero is the identity, L one is the cycle zero one two three, L two swaps zero with two and one with three, L three is the cycle zero three two one."
  status: auto
editorial:
  imported: false
  word_count: 1129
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
  - "wave 4 verification (2026-11-27): the paper record (Phil. Mag., ser. 4, vol. 7, 1854, pp. 40-47) and the DSB account (vol. III, pp. 162-170) confirm the abstract definition and the permutation-group theorem; the paper's wording was checked through these accounts, not read line by line from the scan"
  - the claim that the minimal faithful degree is a genuine invariant is asserted without proof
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

A group of order 6 sits inside a group of order 720. A group of order 1000 sits
inside one of order 1000!, a number with 2568 digits. Cayley’s theorem says this
always happens, and the embedding is neither delicate nor clever: it uses the
group itself as the set being permuted.

The claim is that abstract and concrete are the same thing. Every group, however
it was defined — by a multiplication table, by generators and relations, by
matrices — is isomorphic to a group of permutations of some set. The axioms lose
nothing, and nothing extra is smuggled in.

### The expression

What is asserted here is a proposition rather than a formula: every group is
isomorphic to a permutation group. Made precise, it says that for every group $G$
there is a set $X$ and an injective homomorphism from $G$ into the symmetric group
$\operatorname{Sym}(X)$ of all bijections of $X$. Cayley’s proof takes $X=G$, so
the embedding lands in $\operatorname{Sym}(G)$, a group of order $|G|!$.

Two features of that statement are worth separating. It is an existence claim,
so it says nothing about which set is used, or whether a smaller one would serve.
And it says isomorphic to a subgroup of a symmetric group, not equal to one: the
image of the map is a permutation group, and $G$ is a copy of it.

### The meaning

The mental model is a multiplication table read by rows. Each row records what
multiplication by one element does to the whole group: it permutes the columns.
A row is therefore a permutation of $|G|$ symbols, and the theorem says the rows
themselves form a group that copies $G$ exactly. Abstraction and concreteness
are two descriptions of one object, not two kinds of object.

Put less mechanically, an element of a group is a move, and a move can always be
watched by the way it rearranges the group’s own elements.

### The symbols

$G$ is the group, $e$ its identity and $n=|G|$ its order.
$\operatorname{Sym}(G)$ is the group of all bijections from $G$ to itself under
composition; when $G$ has $n$ elements it is the symmetric group $S_{n}$, of
order $n!$. For a fixed $g$, the map $L_{g}$ is left multiplication,
$L_{g}(x)=gx$. The homomorphism is $\varphi(g)=L_{g}$, and its image
$\varphi(G)$ is the subgroup of $\operatorname{Sym}(G)$ that the theorem
identifies with $G$.

### The discovery

Cayley mentioned the result in passing in the same 1854 paper that proposed an
abstract definition of a group, which makes theorem and concept almost
simultaneous. That timing is part of why the remark looked less urgent than it
does now: if the only groups anyone had were permutation groups, saying that
every group is one was close to a tautology. Its content appeared later, when
groups given by generators and relations, or by matrices, made the claim
substantive.

The attribution to Cayley is standard, and the date is **unverified here**; what
the paper says exactly should be read before this paragraph is treated as
settled.

### The insight

Fix $g$. The map $L_{g}$ has inverse $L_{g^{-1}}$, since
$L_{g^{-1}}(L_{g}(x))=g^{-1}gx=x$ and likewise in the other order, so $L_{g}$ is
a bijection of $G$ and an element of $\operatorname{Sym}(G)$.

Composition behaves: $L_{g}\circ L_{h}$ sends $x$ to $g(hx)=(gh)x$, which is
$L_{gh}$. So $\varphi$ is a homomorphism. It is injective because $L_{g}(e)=g$:
if $L_{g}=L_{h}$ then $g=L_{g}(e)=L_{h}(e)=h$.

That is the whole proof. The group acts on itself, and the action is faithful:
the only element that fixes every element is the identity.

### The demonstration

Written additively, $G=\mathbb{Z}/4$ has elements $0,1,2,3$; let
$L_{g}(x)=g+x$ modulo $4$. The four translations are

$$
L_{0}=\mathrm{id},\quad L_{1}=(0\,1\,2\,3),\quad L_{2}=(0\,2)(1\,3),\quad
L_{3}=(0\,3\,2\,1).
$$

Composing them reproduces the addition table, $L_{g}\circ L_{h}=L_{g+h}$, and
the four permutations are distinct. The image is a cyclic subgroup of order 4
inside $S_{4}$, which has order 24, so the embedding is far from surjective. No
smaller degree would work: $S_{1}$ and $S_{2}$ have fewer than four elements, and
Lagrange’s theorem rules out a subgroup of order 4 inside $S_{3}$ of order 6.

A non-abelian case shows the mechanism is not an artefact of commutativity. For
the quaternion group $Q_{8}=\{1,i,j,k,-1,-i,-j,-k\}$, left multiplication by $i$
permutes the eight symbols as $(1\,i\,-1\,-i)(j\,k\,-j\,-k)$, and the eight
permutations obtained this way are distinct and closed under composition. The
image is a group of order 8 inside $S_{8}$, of order 40320.

The waste is worth noticing. The construction sends $S_{3}$, a group of order 6,
into $S_{6}$ of order 720, although $S_{3}$ is already a group of permutations of
three letters. The theorem guarantees a faithful representation, not an
economical one.

### The significance

The theorem licenses computation. Since every finite group is a permutation
group, algorithms that manipulate permutations — Schreier–Sims for subgroup
chains, orbit computations, backtrack searches — apply to a group given only by
a multiplication table. Computer algebra systems exploit exactly this.

It also set the pattern that representation theory generalises: Cayley embeds
$G$ in the permutations of a set, and the linear version embeds $G$ in invertible
matrices over a field. And it explains why the nineteenth-century definition of
a group as a permutation group was not a limitation. Nothing was lost. The
smallest $n$ for which $G$ embeds in $S_{n}$ is a genuine invariant, and
Lagrange’s theorem gives the first constraint on it, since $|G|$ must divide
$n!$.

### The connections

**[113](#w113)** supplies the axioms the proof consumes, and it uses three of
them in order: closure to land back in $G$, associativity to make $\varphi$ a
homomorphism, inverses to produce $L_{g^{-1}}$. **[126](#w126)** replaces
bijections of a set with linear maps of a vector space, the same embedding
strategy in a richer category. **[128](#w128)** is the categorical
generalisation: for a group regarded as a one-object category, the left regular
representation is the Yoneda embedding.

### The reflection

The theorem does not say that every group is the symmetry group of some familiar
object. It says that every group acts faithfully on something, namely on itself,
and that this is enough. Abstraction was never a departure from permutations; it
was a way of forgetting which permutations, and Cayley shows the forgetting is
reversible.
