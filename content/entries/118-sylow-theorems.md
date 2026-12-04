---
id: '118'
slug: sylow-theorems
title: Sylow theorems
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
  latex: 'n_p\equiv 1\ (\mathrm{mod}\ p),\quad n_p\mid m'
  source: prime-power divisors ⇒ constrained subgroups
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: p
  meaning: a prime number dividing the order of the group
  status: unverified
- symbol: a
  meaning: the exponent of p in the factorisation of the group order
  status: unverified
- symbol: m
  meaning: the part of the group order coprime to p, so that the order is p to the a times m
  status: unverified
- symbol: n_{p}
  meaning: the number of Sylow p-subgroups of the group
  status: unverified
- symbol: P
  meaning: a Sylow p-subgroup, a subgroup of order p to the a
  status: unverified
- symbol: N_{G}(P)
  meaning: the normaliser of P in G, the elements that conjugate P to itself
  status: unverified
connection: "the prime factorisation of a group order ↔ guaranteed subgroups and their count"
payoff: "The repair of Lagrange's converse where the arithmetic is strongest: top prime-power subgroups exist, and their count obeys a congruence"
connections:
- '114'
- '117'
- '123'
sources: []
status: editorial-review
accessibility:
  spoken: If a prime power divides the order of a finite group exactly, the group contains a subgroup of that order, all such subgroups are conjugate, and their number is congruent to one modulo the prime and divides the remaining factor.
  equations:
  - alt: The number of Sylow p-subgroups is congruent to one modulo p and divides m, the part of the group order coprime to p.
    note: the two arithmetic constraints of the third Sylow theorem
  equations:
    - alt: "The Sylow count conditions: n sub p is congruent to one modulo p, and n sub p divides m."
  status: auto
editorial:
  imported: false
  word_count: 1138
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
  - the 1872 date and the scope of Sylow’s original statements were checked against the paper (Mathematische Annalen 5, 584–594, containing all three theorems)
  - the Frobenius attribution now carries basis frobenius1887; the bibliography entry now carries volume 101 and pages 273 to 299, and the companion proof paper (Journal für die reine und angewandte Mathematik 100, 1887, 179–181) is noted there
  - the wielandt1959 bibliography entry has the wrong journal and title; the paper is Archiv der Mathematik 10 (1959) 401–402, Ein Beweis für die Existenz der Sylowgruppen, and the entry has been corrected in the bibliography
  - claims c4 and c5 are verified by direct computation but carry no bibliography basis; dummitfoote2004 is now recorded in the bibliography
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

The converse of Lagrange’s theorem is false, and the smallest witness has order
12. The alternating group on four letters has no subgroup of order 6, although 6
divides 12. Divisibility is a filter that lets too much through.

Sylow’s theorems repair the converse exactly where the arithmetic is strongest.
For the top power of a prime dividing the group order, the converse holds: a
subgroup of that order always exists. The number of such subgroups is itself
constrained by a congruence, and that constraint is often enough to prove one of
them normal.

### The expression

Three theorems, usually stated together. Let $|G|=p^{a}m$ with $p$ prime and $p$
not dividing $m$. Then $G$ has a subgroup of order $p^{a}$, called a Sylow
$p$-subgroup; any two Sylow $p$-subgroups are conjugate; and their number $n_{p}$
satisfies

$$
n_{p}\equiv1\pmod{p}\qquad\text{and}\qquad n_{p}\mid m.
$$

These are theorems, proved for all finite groups. The first is an existence claim
where Lagrange gives only a necessary condition. The second says the Sylow
subgroups form a single conjugacy class. The third turns a count into arithmetic.

### The meaning

A Sylow $p$-subgroup is the largest piece of $p$-power symmetry a group can hold.
The order factorises, and Sylow says the top power of each prime is realised by an
actual subgroup rather than merely permitted by arithmetic. These subgroups are
the prime components into which the structure theory decomposes a group.

The congruence is a fixed-point statement in disguise. Conjugation makes $G$ act
on the set of its Sylow $p$-subgroups, and a Sylow subgroup acting on that set
must fix one of them. Counting that fixed point gives $n_{p}\equiv1\pmod{p}$.

### The symbols

$p$ is a prime, $a$ is a positive integer, and $m$ is the part of $|G|$ coprime to
$p$, so $|G|=p^{a}m$. A Sylow $p$-subgroup is written $P$ and has order $p^{a}$.
The number of them is $n_{p}$. The normaliser $N_{G}(P)$ is the set of elements
$g$ with $gPg^{-1}=P$, and $n_{p}=[G:N_{G}(P)]$ because the conjugates of $P$
correspond to the cosets of its normaliser.

A subgroup of order $p^{b}$ with $b\le a$ is called a $p$-subgroup. The Sylow
subgroups are the maximal $p$-subgroups, and every $p$-subgroup lies inside one.

### The discovery

Sylow published the theorems in 1872, when groups were still groups of
substitutions, so the original statements concern permutations rather than
abstract groups. Translating them took the rest of the century. Frobenius
simplified the proofs, and in the twentieth century Wielandt gave the short
argument from the fixed-point congruence that textbooks now use.

The date was checked against the original paper (Mathematische Annalen 5,
1872, 584–594), and so were the later attributions, on 2026-11-27. What the
theorems did, independently of their proofs, was to derive the existence of
structure from the arithmetic of an order; later results about finite groups
followed that shape.

### The insight

The engine is a fact about $p$-groups acting on finite sets: the number of fixed
points is congruent to the size of the set modulo $p$, because every other orbit
has size divisible by $p$. That is Lagrange applied to orbit sizes.

Apply it to a Sylow $p$-subgroup $P$ acting by conjugation on the set of all
Sylow $p$-subgroups, which has $n_{p}$ elements. The fixed points are the Sylow
subgroups that $P$ normalises, and an argument on orders shows that only $P$
itself qualifies: if $P$ normalises $Q$ then $PQ$ is a $p$-subgroup containing
the maximal $p$-subgroup $P$, so $PQ=P$ and $Q=P$. Hence
$n_{p}\equiv1\pmod{p}$.

The divisibility comes from a different description. Since $P$ sits inside its
normaliser, the tower law gives that $n_{p}=[G:N_{G}(P)]$ divides $[G:P]=m$.

### The demonstration

$A_{4}$, the twelve even permutations of four letters, has order
$12=2^{2}\cdot3$. Enumerating its subgroups by order gives one of order 1, three
of order 2, four of order 3, one of order 4, none of order 6, and one of order
12.

The Sylow counts match the congruences. For $p=3$, $n_{3}$ divides 4 and is 1
modulo 3, so $n_{3}$ is 1 or 4; the enumeration gives 4. For $p=2$, $n_{2}$
divides 3 and is 1 modulo 2, so $n_{2}$ is 1 or 3; the enumeration gives 1, the
Klein four-group.

The missing subgroup of order 6 is the point. Lagrange’s theorem permits it,
Sylow says nothing about it because 6 is not a prime power, and the enumeration
confirms that it does not exist.

A sharper use of the congruence settles every group of order 15. With
$|G|=3\cdot5$, $n_{3}$ divides 5 and is 1 modulo 3, so $n_{3}=1$; and $n_{5}$
divides 3 and is 1 modulo 5, so $n_{5}=1$. Both Sylow subgroups are therefore
normal. They intersect trivially, their product has order 15, and normal
subgroups with trivial intersection commute element by element, so $G$ is the
direct product of a group of order 3 and a group of order 5. Both are cyclic, so
$G$ is cyclic.

### The significance

One consequence is often quoted: $A_{5}$ has six Sylow 5-subgroups.
Conjugation gives a homomorphism from $A_{5}$ into $S_{6}$, and since $A_{5}$ is
simple and the action is non-trivial, the homomorphism is injective. The smallest
non-abelian simple group acts faithfully on six letters, and that action is not
the one on five letters that defines it.

More generally the congruence is the standard test for non-simplicity. If
$n_{p}=1$ for any prime, the Sylow subgroup is normal and the group is not
simple. A few congruences dispose of most candidate orders, which is why these
theorems are the first tool in any attempt to classify groups of a given order.

### The connections

**[114](#w114)** states the divisibility that Sylow partially reverses, and its
proof uses Lagrange’s theorem on orbit sizes. **[117](#w117)** supplies the
congruence for a $p$-group acting on a finite set, the same modular argument in a
different setting. **[123](#w123)** decomposes a finite abelian group into the
direct product of its Sylow subgroups, at which point these theorems become a
structure theory rather than a counting tool.

### The reflection

Classification is not what these theorems offer, and they do not claim it. They
show that an order constrains subgroup structure far more than divisibility alone
suggests, and that the constraint is arithmetic throughout: existence from a
prime power, count from a congruence, conjugacy from a single orbit. Every later
structure theory of finite groups begins by extracting those subgroups and
asking how they intersect.
