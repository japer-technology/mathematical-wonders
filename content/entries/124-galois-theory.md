---
id: '124'
slug: galois-theory
title: Galois theory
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
  latex: '|\operatorname{Gal}(L/K)|=[L:K]'
  source: polynomial roots ↔ symmetry group
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: K
  meaning: the base field, whose elements are treated as known
  status: unverified
- symbol: L
  meaning: the larger field containing all the roots being studied
  status: unverified
- symbol: L/K
  meaning: the extension, read L over K, with L containing K
  status: unverified
- symbol: Gal(L/K)
  meaning: the Galois group, the field automorphisms of L that fix every element of K
  status: unverified
- symbol: '[L:K]'
  meaning: the degree of the extension, the dimension of L as a vector space over K
  status: unverified
- symbol: M
  meaning: an intermediate field with K contained in M contained in L
  status: unverified
- symbol: H
  meaning: a subgroup of the Galois group
  status: unverified
- symbol: L^{H}
  meaning: the fixed field of H, the elements of L that every automorphism in H leaves alone
  status: unverified
- symbol: ω
  meaning: a primitive cube root of unity, satisfying omega squared plus omega plus one equals zero
  status: unverified
connection: "the roots of a polynomial ↔ the group of their admissible permutations"
payoff: "The dictionary between intermediate fields and subgroups that turns polynomial questions into computable group questions"
connections:
- '116'
- '122'
- '125'
sources: []
status: editorial-review
accessibility:
  spoken: Galois theory assigns to a field extension the group of automorphisms fixing the base field, and for a finite Galois extension the intermediate fields correspond one to one with the subgroups of that group.
  equations:
  - alt: The order of the Galois group of a finite Galois extension equals the degree of the extension.
    note: the counting identity that makes the correspondence possible
  - alt: x cubed minus two equals x minus the cube root of two, times x minus omega times the cube root of two, times x minus omega squared times the cube root of two.
    note: the factorisation of the cubic used in the demonstration
  equations:
    - alt: "The degree equality: the size of the Galois group of L over K equals the degree of the extension L over K."
    - alt: "The three conjugate roots: cube root of two, omega times cube root of two, and omega squared times cube root of two."
  status: auto
editorial:
  imported: false
  word_count: 1057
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
  - the claim that x to the fifth minus x minus one has Galois group the symmetric group is standard but unproved here
  - the Artin and Noether attribution lacks bibliography entries; recorded as noether1918galois (Mathematische Annalen 78, 221 to 229) and artin1942 (added 2026-11-27)
  - the abstract formulation is now dated to Noether's 1918 paper (Gleichungen mit vorgeschriebener Gruppe; 1917 in some catalogues) and to Artin's treatment of the 1920s; the body was corrected on 2026-11-27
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

The polynomial $x^{3}-2$ has three roots and only one is real. No equation
with rational coefficients can single out the real root from the other two:
any statement true of one is true of all three. That inability is not a gap in
knowledge of the roots. It is a symmetry, and the symmetries of the roots form
a group.

Galois theory turns that observation into a dictionary. Questions about the
polynomial become questions about the group, and the group can be computed.
Whether the roots can be written with radicals, and how many fields lie
between the rationals and the splitting field, are answered by inspecting
subgroups.

### The expression

Two statements, usually packaged together. The first defines the group: for a
field extension $L$ over $K$, $\operatorname{Gal}(L/K)$ is the set of
automorphisms of $L$ fixing every element of $K$, with composition as the
operation.

The second is the correspondence. When $L/K$ is finite and Galois, the map
sending an intermediate field $M$ to $\operatorname{Gal}(L/M)$ is a bijection
onto the subgroups of $\operatorname{Gal}(L/K)$, reversing inclusions. Under
it $[L:M]=|\operatorname{Gal}(L/M)|$, and $M$ is normal over $K$ exactly when
$\operatorname{Gal}(L/M)$ is normal. The third statement is the pay-off: a
polynomial is solvable by radicals over $K$ exactly when its Galois group is
solvable.

### The meaning

The Galois group records the renamings of the roots that no algebraic relation
can detect. A permutation belongs only if every polynomial relation with
coefficients in $K$ that holds among the roots still holds after the renaming.
The group measures ambiguity: the larger it is, the less the base field can
say about individual roots.

The correspondence is a dictionary between two lattices: intermediate fields
ordered by inclusion on one side, subgroups ordered by inclusion and read
upside down on the other. Knowing the subfields and knowing the subgroups are
the same knowledge, and the degree of an extension is the order of the
corresponding group.

### The symbols

$K$ is the base field and $L$ the larger field, with $L/K$ read as L over K.
The degree $[L:K]$ is the dimension of $L$ over $K$. The group
$\operatorname{Gal}(L/K)$ consists of automorphisms of $L$ fixing $K$
pointwise.

An intermediate field is written $M$, and $H$ is a subgroup of the Galois
group. The fixed field $L^{H}$ is the set of elements every automorphism in
$H$ leaves alone. The extension is Galois when $K$ is exactly the fixed field
of the whole group, and $\omega$ is a primitive cube root of unity.

### The discovery

Galois wrote the theory in a memoir of 1831, rejected by the Academy of
Sciences and published in 1846 by Liouville after its author’s death. The word
groupe appears there in something close to its modern sense, applied to
permutations of roots rather than abstract elements.

The negative result came earlier: Ruffini argued against the general quintic
in 1799 and Abel proved it in 1824. Galois supplied the reason, which is
structural rather than computational. The abstract formulation, with
automorphisms of arbitrary fields and the correspondence stated as a theorem,
belongs to Noether’s 1918 paper on equations with prescribed groups and to
Artin’s abstract treatment of the 1920s. The dates here are provisional.

### The insight

Automorphisms are rigid. An automorphism of $L$ fixing $K$ is determined by
what it does to generators of $L$ over $K$, and it must send a root of a
polynomial over $K$ to another root of the same polynomial. So it permutes the
roots, and not arbitrarily.

That gives the inequality $|\operatorname{Gal}(L/K)|\le[L:K]$, since a degree
$n$ extension has at most $n$ embeddings into an algebraic closure. Galois
extensions are exactly those for which the bound is attained, and then

$$
|\operatorname{Gal}(L/K)|=[L:K].
$$

The two constructions, subgroup to fixed field and field to group, are inverse
on that class. The inverse direction is a counting argument: for a finite
group $H$ of automorphisms, the degree of $L$ over $L^{H}$ is at least $|H|$,
with equality in the Galois case. Degrees and orders match because both count
the same thing.

### The demonstration

Take $x^{3}-2$ over $\mathbb{Q}$. It is Eisenstein at $2$, hence irreducible
and $[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$. Let $\omega$ be a primitive cube
root of unity, so $\omega^{2}+\omega+1=0$ and
$[\mathbb{Q}(\omega):\mathbb{Q}]=2$. The splitting field is
$L=\mathbb{Q}(\sqrt[3]{2},\omega)$; since $\omega$ is not real while
$\mathbb{Q}(\sqrt[3]{2})$ is, adjoining it doubles the degree, so
$[L:\mathbb{Q}]=6$.

The roots are

$$
\sqrt[3]{2},\qquad \omega\sqrt[3]{2},\qquad \omega^{2}\sqrt[3]{2},
$$

and every permutation of the three occurs as an automorphism, so
$\operatorname{Gal}(L/\mathbb{Q})$ is the symmetric group on three letters, of
order six, matching the degree.

Now list both sides. The group $S_{3}$ has six subgroups: the trivial one,
three of order $2$ generated by a transposition, one of order $3$ generated by
a three-cycle, and the whole group. The field $L$ has six intermediate fields:
$\mathbb{Q}$, $\mathbb{Q}(\omega)$, the three cubic fields
$\mathbb{Q}(\omega^{k}\sqrt[3]{2})$, and $L$.

The match is in reverse. The whole group fixes $\mathbb{Q}$; the subgroup of
order $3$ fixes $\mathbb{Q}(\omega)$, and indeed $[L:\mathbb{Q}(\omega)]=3$;
each subgroup of order $2$ fixes one of the cubic fields, and
$[L:\mathbb{Q}(\sqrt[3]{2})]=2$; the trivial subgroup fixes all of $L$.

The normality clause is visible too. The subgroup of order $3$ is normal in
$S_{3}$, and $\mathbb{Q}(\omega)/\mathbb{Q}$ is normal, being the splitting
field of $x^{2}+x+1$. A subgroup of order $2$ is not normal, and
$\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ is not either: it contains one root of
$x^{3}-2$ and not the other two.

### The significance

The quintic is the famous consequence, but the statement is often blurred: not
every quintic fails. The polynomial $x^{5}-2$ has splitting field of degree
$5\cdot4=20$ and a solvable group, so its roots can be written with radicals.
The polynomial $x^{5}-x-1$ has group $S_{5}$, not solvable because $A_{5}$ is
simple, and its roots cannot.

The same dictionary settles a construction problem. A regular $n$-gon is
constructible with compass and straightedge exactly when $\varphi(n)$ is a
power of two, because constructing it is a tower of quadratic extensions and
the Galois group of the cyclotomic field is the multiplicative group modulo
$n$.

The correspondence also outgrew its origin: covering spaces of a connected
space correspond to subgroups of its fundamental group in the same
inclusion-reversing way. What Galois found for roots became a pattern for
symmetry.

### The connections

**[116](#w116)** explains why an irreducible polynomial has a transitive
Galois group on its roots, so orbit–stabiliser forces the degree to divide the
group order. **[122](#w122)** gives the case where everything is explicit:
over a finite field the Galois group is cyclic, generated by Frobenius.
**[125](#w125)** is the negative result this theory explains: the unsolvable
quintic is unsolvable because its group is not solvable.

### The reflection

The theorem does not say which polynomials have solvable groups, or offer a
formula when one exists. It converts both questions into a finite computation
inside a group of permutations. The gain is a decision procedure rather than a
method of solution, which is why the insolubility of the quintic became a
theorem rather than a suspicion.
