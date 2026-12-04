---
id: '114'
slug: lagrange-theorem
title: Lagrange’s theorem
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
  kind: mixed
  latex: '|H| \text{divides} |G|'
  source: '|H| divides |G|'
  confidence: high
  notes: []
symbols:
- symbol: G
  meaning: the finite group, with order written |G|
  status: verified
- symbol: H
  meaning: a subgroup of G, with order written |H|
  status: verified
- symbol: '[G:H]'
  meaning: the index of H in G, the number of left cosets
  status: verified
- symbol: gH
  meaning: the left coset of H obtained by multiplying every element of H by g on the left
  status: verified
- symbol: e
  meaning: the identity element of G
  status: verified
connection: "an internal substructure ↔ a divisibility condition on one integer"
payoff: "A filter, not a converse: subgroup sizes divide the group order, yet divisibility alone guarantees nothing"
connections:
- '116'
- '118'
- '082'
sources:
- lagrange1770
- dummitfoote2004
status: editorial-review
accessibility:
  spoken: The order of a subgroup always divides the order of the finite group that contains it, so a group with fifteen elements can have subgroups of one, three, five or fifteen elements and no others.
  equations:
  - alt: The six permutations of three letters split into three disjoint pairs, the subgroup fixing one letter, the pair consisting of the transposition swapping one and three together with the three-cycle, and the pair consisting of the other transposition together with the other three-cycle.
    note: the left coset decomposition of the symmetric group on three letters
  equations:
    - alt: "The left-coset partition of S three: the set e and the transposition one two, together with the coset one three and one two three, together with the coset two three and one three two."
  status: auto
editorial:
  imported: false
  word_count: 1044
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
  - checked in verification wave - the 1770–71 memoir (Reflexions sur la resolution algebrique des equations, Nouveaux Memoires de l’Academie Royale des Sciences et Belles-Lettres de Berlin, printed in two parts) was verified against secondary accounts; Lagrange’s result is the divisibility of the number of values of a rational function under permutations by n factorial, the recognised special case; claims c1-c5 were verified against Dummit and Foote, Abstract Algebra, third edition, section 3.2 (Theorem 8 and its corollaries); the S3 cosets, the D8 subgroup counts, the A4 counterexample and the arithmetic were recomputed independently
  - the exact statement and wording of Lagrange’s 1770–71 result still need checking against the memoir itself
  - the index-two normality argument is sketched rather than written out in full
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

Divisibility is a duller constraint than it looks. A group with fifteen elements
can have subgroups of one, three, five or fifteen elements, and of no other size:
not two, not four, not six. That is a claim about a single integer, the order of
the group, and it reaches into the internal anatomy without any knowledge of what
the operation is. The theorem is short enough to prove in a paragraph and strong
enough to turn a family of existence questions into arithmetic.

The constraint runs one way only: divisibility is necessary, not sufficient, and
the failure is not a technicality, since a group of order twelve can have no
subgroup of order six at all. What Lagrange’s theorem supplies is a filter, and
knowing that it is only a filter is what makes the Sylow theorems look like
progress rather than repetition.

### The expression

The statement is a divisibility condition on two integers, and it is the shadow
of an equality. For a finite group $G$ and a subgroup $H$, the cosets of $H$
partition $G$ into blocks of equal size, so $|G|=|H|\cdot[G:H]$, where the index
$[G:H]$ counts the blocks. Divisibility follows because the index is a whole
number.

Both hypotheses matter. $G$ must be finite, since the argument counts cosets.
And $H$ must be a subgroup, closed under the operation and under inverses, not
merely a subset that happens to contain the identity.

### The meaning

$H$ is a tile and left multiplication slides it around. For each $g$ the set
$gH$ is $H$ moved by $g$, and the move is a bijection, so every translate has
the same size. Two translates are either identical or disjoint, because if $gH$
and $kH$ share an element then $k^{-1}g$ lies in $H$ and the two cosets
coincide. The translates therefore cover $G$ exactly once, and $|G|$ is a whole
number of tiles.

That is the whole content: a partition into equal blocks. The theorem is not
really about divisibility. It is about the existence of a partition, and
divisibility is the arithmetic trace of it.

### The symbols

$G$ is the finite group and $|G|$ is its order. $H$ is a subgroup, and $|H|$ is
its order. The index $[G:H]$ is the number of left cosets; the theorem is what
makes $[G:H]=|G|/|H|$ an identity between integers rather than a definition
assumed in advance.

A left coset $gH$ is the set of products $gh$ with $h$ in $H$. It is not usually
a subgroup: it contains the identity only when $g$ lies in $H$. Right cosets
$Hg$ reverse the order of multiplication, and in a non-abelian group the two
families can differ.

### The discovery

Lagrange’s name is on the theorem because of a memoir of 1770–71 on the
resolution of equations, where he studied how many distinct values a function of
the roots can take under permutations. In modern language his result says that
the order of the relevant permutation group divides the factorial of the number
of letters. The general statement about an abstract group could not be made
until the group concept existed, and the index terminology arrived later.

So the attribution is to a special case that later became a theorem about
everything. The dates and the exact wording were checked against secondary
accounts on 2026-11-27; reading the memoir itself remains the open item.

### The insight

The mechanism is an equivalence relation. Declare $a$ and $b$ equivalent when
$a^{-1}b$ lies in $H$. Reflexivity uses the identity of $H$, symmetry uses
inverses in $H$, and transitivity uses closure: if $a^{-1}b$ and $b^{-1}c$ lie
in $H$ then so does their product $a^{-1}c$. Three clauses do one job each, and
associativity is not needed until the sizes are compared.

The equivalence classes are the left cosets. If $b=ah$ with $h$ in $H$ then
$a^{-1}b=h$, so $b$ lies in $aH$; conversely every element of $aH$ is equivalent
to $a$. One class, one coset. The partition is then automatic, and the equal
sizes come from the bijection $h\mapsto ah$.

### The demonstration

In $S_{3}$, the six permutations of three letters, let $H$ be the two-element
subgroup fixing the third letter, $H=\{e,(12)\}$. Multiplying on the left by each
element of $G$ and collecting the results gives

$$
S_{3}=\{e,(12)\}\cup\{(13),(123)\}\cup\{(23),(132)\}.
$$

The three blocks are disjoint, each has two elements, and together they account
for all six. The index is $3$ and $6=2\cdot3$, which is the theorem in this case.
Right multiplication gives a different partition, since $H(13)=\{(13),(132)\}$
rather than $\{(13),(123)\}$, so the cosets in the theorem must be consistently
left or consistently right. The count is the same either way.

A second check shows how much the theorem constrains. Enumerating every subset
of the eight-element symmetry group of the square that forms a subgroup produces
orders $1,2,4,8$ only: one subgroup of order $1$, five of order $2$, three of
order $4$, one of order $8$. Every order divides $8$, and Lagrange’s theorem
rules out $3$, $5$, $6$ and $7$ in advance.

The theorem also settles a structural question at index two. If $[G:H]=2$ there
are exactly two left cosets, $H$ and its complement, and exactly two right
cosets, which must be those same two sets. Hence $gH=Hg$ for every $g$ and $H$
is normal. Half of a finite group is always a normal subgroup, a fact the
quotient constructions of this part rely on.

### The significance

The immediate use is Fermat’s little theorem. The nonzero residues modulo a
prime $p$ form a group of order $p-1$ under multiplication, so the subgroup
generated by any $a$ has order dividing $p-1$, and $a^{p-1}=1$. A statement
about permutations of roots becomes a statement about powers of integers.

The theorem also makes the order of an element a divisor of $|G|$, forces every
group of prime order to be cyclic, and narrows the search for subgroups: for a
group of order $n$, only divisors of $n$ need be tried. None of those uses needs
the full strength of the theorem; all of them need the partition.

### The connections

**[116](#w116)** generalises the count, since the cosets of a stabiliser are the
fibres of the orbit map and orbit–stabiliser is this theorem applied to an
action rather than to a subgroup. **[118](#w118)** recovers part of the converse
that Lagrange’s theorem lacks, guaranteeing a subgroup of order $p^{a}$ whenever
$p^{a}$ divides $|G|$ exactly. **[082](#w082)** is the arithmetic payoff, because
Fermat’s little theorem is this theorem applied to the multiplicative group of a
finite field.

### The reflection

What the theorem leaves open is the converse. A divisor of $|G|$ need not be the
order of any subgroup, and the gap between those two statements is where a large
part of finite group theory lives. What it does settle is exact: a subgroup is a
tile, and a group is tiled by any of its subgroups.
