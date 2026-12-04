---
id: '117'
slug: class-equation
title: Class equation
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
  latex: '|G|=|Z(G)|+\sum [G:C_{G}(x_{i})]'
  source: '|G|=|Z(G)|+Σ [G:C_G(xᵢ)]'
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
- symbol: G
  meaning: a finite group, with order written |G|
  status: unverified
- symbol: Z(G)
  meaning: the centre of G, the elements that commute with every element
  status: unverified
- symbol: C_{G}(x)
  meaning: the centraliser of x in G, the elements that commute with x
  status: unverified
- symbol: '[G:C_{G}(x)]'
  meaning: the index of the centraliser, equal to the size of the conjugacy class of x
  status: unverified
- symbol: x_{i}
  meaning: one chosen representative from each conjugacy class with more than one element
  status: unverified
- symbol: g^{-1}xg
  meaning: the conjugate of x by g, the element x looks like after relabelling by g
  status: unverified
connection: "a partition into conjugacy classes ↔ divisibility of the group order"
payoff: "Counting as a weapon: splitting the group order by conjugacy classes forces every prime-power group to have a centre"
connections:
- '116'
- '118'
- '126'
sources:
- burnside1897
- serre1977
status: editorial-review
accessibility:
  spoken: The order of a finite group equals the size of its centre plus a sum of indices, one index for each conjugacy class containing more than one element.
  equations:
  - alt: The size of the centre is congruent to the order of the group modulo p, so for a group whose order is a power of p the centre has size divisible by p.
    note: the congruence that drives the p-group argument
  equations:
    - alt: "The congruence from the class equation: the size of the centre of G is congruent to the size of G, which is congruent to zero modulo p."
  status: auto
editorial:
  imported: false
  word_count: 1161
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
  - "wave 4 verification (2026-11-27): the 1897 first edition was checked (§26 states the class equation); Burnside's 1904 p^a q^b proof used character theory, not the class equation, so the discovery section's sentence that the class equation was the tool was corrected on 2026-11-27 to state that Burnside's 1904 proof ran through character theory"
  - the classification of groups of order p cubed is quoted, not proved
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

A group with 343 elements has a centre of size at least 7. That is a claim about
multiplication in a group nobody has written out, and it follows from counting.
The class equation splits the order of a finite group into one piece for each
conjugacy class, then reads the split modulo a prime. Almost nothing about the
multiplication is used; the arithmetic of the pieces does the work.

The consequence is not decorative. It forces every group of prime-power order to
have a non-trivial centre, which in turn forces every group of order $p^{2}$ to
be abelian.

### The expression

The equation is an identity among integers. A finite group acts on itself by
conjugation, sending $x$ to $g^{-1}xg$, and the orbits of that action are the
conjugacy classes. An element is fixed by the whole action exactly when it
commutes with everything, so the singleton classes are the central elements.
Adding up the class sizes gives
$|G|=|Z(G)|+\sum_{i}[G:C_{G}(x_{i})]$, with one representative $x_{i}$ from each
class of size greater than one.

The sum runs over classes, not over elements, and each term is the index of a
centraliser, which is also the size of that class. The identity asserts nothing
beyond a partition: the pieces are disjoint and they exhaust $G$.

### The meaning

Conjugation is a change of point of view inside the group. Two elements are
conjugate when some inner relabelling carries one to the other, and a class is
the set of elements that look alike from every viewpoint. The centre holds the
elements that look alike from every viewpoint because they do not move at all.

So $|G|$ is a sum of integers each dividing $|G|$, and exactly $|Z(G)|$ of them
equal 1. That is a constraint on the arithmetic shape of the group, obtained
without any hypothesis about how the operation behaves.

### The symbols

$G$ is a finite group and $|G|$ is its order. $Z(G)$ is the centre, the set of
elements commuting with everything. For an element $x$, the centraliser
$C_{G}(x)$ is the subgroup of elements commuting with $x$; it always contains
$x$ and the centre. The index $[G:C_{G}(x)]$ is the number of cosets of the
centraliser, which equals the number of conjugates of $x$.

The elements $x_{i}$ are representatives, one from each class with more than one
element. The conjugate $g^{-1}xg$ is what $x$ becomes after relabelling by $g$.

### The discovery

The equation is not attached to a single discovery. It is the bookkeeping of
conjugacy classes, which became standard in the 1890s as permutation groups gave
way to abstract ones. Burnside’s 1897 textbook states it, and Burnside proved the
$p^{a}q^{b}$ theorem in 1904 — though that proof ran through character theory,
not the class equation, which took over the argument only in later treatments.

The date and the exact scope of that theorem were checked against the recorded
works on 2026-11-27. What is not in doubt is the proof’s shape: it produces a
non-trivial centre, quotients it away, and repeats.

### The insight

Everything turns on a congruence. Every term $[G:C_{G}(x_{i})]$ divides $|G|$ by
Lagrange’s theorem. If $|G|=p^{a}$ and the class is not central, its size exceeds
1, so the index is a positive power of $p$ and is divisible by $p$. Reducing the
equation modulo $p$ kills the sum and kills $|G|$, leaving
$|Z(G)|\equiv0\pmod{p}$.

The centre contains the identity, so $|Z(G)|\ge1$, and a positive multiple of
$p$ is at least $p$. That is the whole argument, and it never inspects a single
product.

Why the reduction is legitimate deserves a word. The equation is an identity
between integers, so it may be reduced modulo any integer at all. The terms that
survive the reduction are those whose size is not divisible by $p$, and inside a
$p$-group only the singleton classes survive. Everything else cancels, and what
is left is a statement about the centre alone.

### The demonstration

Three small groups can be checked by hand, with every conjugacy class
enumerated.

For $S_{3}$ the classes are the identity, the three transpositions and the two
3-cycles, so $6=1+3+2$. The centraliser of a transposition is $\{e,(12)\}$, of
order 2, giving index 3; the centraliser of a 3-cycle is the subgroup it
generates, of order 3, giving index 2.

For the symmetries of the square the class sizes are $1,1,2,2,2$, the two
singletons being the identity and the half-turn, so $8=2+2+2+2$. For the
quaternion group the classes are $\{1\}$, $\{-1\}$, $\{i,-i\}$, $\{j,-j\}$ and
$\{k,-k\}$, and again $8=2+2+2+2$. In both cases the centre has order 2, and the
equation records it.

Now the argument that makes the equation useful. Let $|G|=p^{2}$. Every
non-central class has size divisible by $p$, so

$$
|Z(G)|\equiv|G|\equiv0\pmod{p},
$$

and the centre is non-trivial. If $|Z(G)|=p^{2}$ then $G$ is abelian. If
$|Z(G)|=p$, then $G/Z(G)$ has order $p$ and is cyclic, say generated by the coset
of $a$. Every element is then $a^{k}z$ with $z$ central, and two such elements
commute, since $a^{m}z_{1}\cdot a^{n}z_{2}=a^{m+n}z_{1}z_{2}=a^{n}z_{2}\cdot
a^{m}z_{1}$. That makes $G$ abelian, contradicting $|Z(G)|=p$. The only
possibility left is $|Z(G)|=p^{2}$, so $G$ is abelian.

### The significance

From here it follows that $p$-groups are solvable. A non-trivial centre
supplies a normal subgroup, the quotient is a smaller $p$-group, and induction
builds a chain of normal subgroups with abelian factors. Groups of order $p^{2}$
are abelian, a non-abelian group of order $p^{3}$ has centre of order $p$, and
the classification of small $p$-groups starts from these cases.

The equation also counts conjugacy classes, and for a finite group over the
complex numbers that count is the number of irreducible characters. The doorway
into representation theory opens here.

### The connections

**[116](#w116)** supplies the derivation, since the conjugacy class of $x$ is
the orbit of $x$ under conjugation and its size is the index of the stabiliser,
which is the centraliser. **[118](#w118)** applies the same congruence to a
$p$-group acting on a set, which is what makes the Sylow count
$n_{p}\equiv1\pmod{p}$. **[126](#w126)** begins with the count of classes,
because the number of irreducible characters of a finite group equals the number
of conjugacy classes.

### The reflection

The equation is a partition, and its power comes from the fact that partitions
can be read modulo a prime. No insight into the multiplication is used, only the
sizes of the pieces and the fact that each divides the whole.
