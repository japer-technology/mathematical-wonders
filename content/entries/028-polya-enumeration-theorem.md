---
id: 028
slug: polya-enumeration-theorem
title: Pólya enumeration theorem
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: 'Z_G(x_1,\ldots,x_n)=\frac{1}{|G|}\sum_{g\in G}x_1^{c_1(g)}\cdots x_n^{c_n(g)}'
  source: cycle structure + generating functions ⇒ pattern counts
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: G
    meaning: the group acting on the set of positions
    status: unverified
  - symbol: g
    meaning: an element of the group, ranging over all of them in the average
    status: unverified
  - symbol: c_k(g)
    meaning: the number of cycles of length k in the permutation induced by g
    status: unverified
  - symbol: a_k
    meaning: a formal variable standing for one cycle of length k
    status: unverified
  - symbol: Z(G)
    meaning: the cycle index, the average of the cycle monomials over the group
    status: unverified
  - symbol: m
    meaning: the number of colours in the palette
    status: unverified
  - symbol: t
    meaning: a marker for a distinguished colour in the substituted generating function
    status: unverified
connection: a molecule’s symmetry ↔ its isomers
payoff: "The separation of symmetry from palette that lets one cycle index answer many colouring questions by substitution"
connections:
  - '022'
  - '027'
  - '116'
sources: []
status: editorial-review
accessibility:
  spoken: The cycle structure of each symmetry, combined with a generating function that records the palette, yields the number of patterns of each kind.
  equations:
  - alt: Z of D six equals one twelfth of the sum of a one to the sixth, plus three a one squared a two squared, plus four a two cubed, plus two a three squared, plus two a six.
    note: the cycle index of the dihedral group of the hexagon
  - alt: Z of D six with each a sub k replaced by one plus t to the k equals one plus t plus three t squared plus three t cubed plus three t to the fourth plus t to the fifth plus t to the sixth.
    note: the substituted cycle index whose coefficients count patterns by chlorine number
  equations:
    - alt: "The cycle-index polynomial of the dihedral group D six: one twelfth of a one to the sixth plus three a one squared a two squared plus four a two cubed plus two a three squared plus two a six."
    - alt: "The substituted generating function: the cycle index evaluated at one plus t equals one plus t plus three t squared plus three t cubed plus three t to the fourth plus t to the fifth plus t to the sixth."
  status: auto
editorial:
  imported: false
  word_count: 1068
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
  - verified 2026-11-27; Pólya 1937 (Acta Math. 68, 145-254) and Redfield 1927 (Amer. J. Math. 49(3), 433-455); the cycle index, the substituted polynomial and the dichlorobenzene count were recomputed, and the graph counts 1, 2, 4, 11, 34 were confirmed by exhaustive enumeration
  - the claim that the cycle-index polynomial appeared earlier in nineteenth-century work on permutation groups remains uncited
  - the induced action on pairs of vertices that counts graphs is described but not carried out in the body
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

Benzene with two chlorine atoms has three isomers. The two chlorines can sit on
adjacent carbons, on carbons separated by one, or on opposite carbons. The
chemistry is not doing the counting. The six carbon positions form a hexagon,
the symmetry group of the hexagon acts on them, and the isomers are the orbits
of two-element subsets under that action.

Ask how many patterns contain exactly three substituents of a given kind, and
one polynomial gives the answer: the symmetry contributes its cycle structure,
the palette contributes a generating function, and the two are combined to
count patterns.

### The expression

The source line is a verbal summary rather than an equation: cycle structure,
plus generating functions, gives pattern counts. It should be read as the
statement of a theorem. The left of the arrow names the two inputs, the cycle
type of each symmetry and a generating function that records the palette, and
the right names the output, the number of patterns of each kind read off as
coefficients.

The theorem quantifies over a finite group acting on a finite set of
positions, a palette of colours carrying weights, and a colouring of those
positions. It asserts that the number of orbits with a given weight profile
depends on the action only through the census of cycle types.

### The meaning

A colouring is fixed by a symmetry exactly when it is constant on each cycle
of that symmetry’s permutation of the positions. If a symmetry has $c$ cycles,
the number of colourings it fixes from a palette of $m$ colours is $m^c$, and
Burnside’s lemma gives the number of orbits as the average of $m^c$.

Pólya’s refinement keeps track of what each position carries instead of merely
counting colours. A cycle of length $L$ holding a colour of weight $w$
contributes $w^L$, because the colour is repeated $L$ times. Replacing $m$ by
a generating function in which each colour contributes its weight turns the
average into a polynomial whose coefficients count orbits by weight profile.

### The symbols

$G$ is the group acting on the set of positions, and $g$ is an element of it.
$c_k(g)$ is the number of cycles of length $k$ in the permutation that $g$
induces on the positions, and the multiset of these numbers is the cycle type
of $g$. $a_k$ is a formal variable standing for one cycle of length $k$.

$Z(G)$ is the cycle index: the average over the group of the monomials
$\prod_k a_k^{c_k(g)}$. $m$ is the number of colours, $t$ is a marker for a
distinguished colour, and $[t^k]$ denotes the coefficient of $t^k$ in a
polynomial.

### The discovery

Pólya’s paper appeared in 1937 in Acta Mathematica, and its title names
chemical compounds alongside groups and graphs: the application was part of
the motivation, not an afterthought. The polynomial that averages cycle types
had appeared earlier in nineteenth-century work on permutation groups. Pólya’s
contribution was the substitution that turns it into a counting device for
weighted patterns.

A comparable method had been published by J. Howard Redfield in 1927 and went
largely unnoticed for decades. Here the chemical problem supplied the audience
that the abstract version had lacked.

### The insight

The theorem rests on a separation of concerns. The symmetry group knows
nothing about colours; its whole effect on colourings is captured by how it
permutes positions, and for counting purposes that effect is captured by cycle
lengths. Once the cycles are known the palette can be chosen freely, and the
choice enters only through a substitution.

That is why one computation serves many questions. The cycle index is a
property of the action, and the substitution is a property of the palette.
Change the palette from two colours to three, or from colours to weights, and
the cycle index is unchanged. This separability is the practical content of
the theorem.

### The demonstration

The hexagon with two substituents makes the mechanism visible. The dihedral
group of the hexagon has 12 elements: the identity; two rotations by 60 and
300 degrees, each a single 6-cycle; two rotations by 120 and 240 degrees, each
two 3-cycles; one half-turn, which is three 2-cycles; three reflections
through opposite vertices, each fixing two positions and swapping two pairs;
and three reflections through opposite edges, each three 2-cycles. The cycle
index is

$$
Z(D_6)=\frac{1}{12}\left(a_1^6+3a_1^2a_2^2+4a_2^3+2a_3^2+2a_6\right).
$$

The census checks: $1+3+4+2+2=12$ elements.

To count patterns with two substituents, put $a_k=1+t^k$, where $t$ marks a
chlorine. A cycle of length $k$ contributes 1 when it is empty and $t^k$ when
it is filled. The average becomes

$$
Z(D_6;1+t)=1+t+3t^2+3t^3+3t^4+t^5+t^6.
$$

The coefficient of $t^2$ is 3, the number of dichlorobenzenes. The constant
term counts the unsubstituted ring, and the coefficients are symmetric because
a pattern and its complement are exchanged by the same group.

The coefficient can be checked term by term. From $a_1^6=(1+t)^6$ comes 15;
from $4a_2^3=4(1+t^2)^3$ comes 12; from $3a_1^2a_2^2=3(1+t)^2(1+t^2)^2$ comes
9; the terms in $a_3$ and $a_6$ contribute nothing at $t^2$. The total is 36,
and $36/12=3$.

### The significance

The theorem’s first use was chemical: counting substitution patterns on a
fixed molecular skeleton, which is a question about orbits of colourings. Its
reach extends wherever a finite symmetry acts on a finite set, to necklaces
and bracelets, and to graphs counted up to isomorphism.

The graph count is the largest instance. A graph on $n$ labelled vertices is a
colouring of the pairs of vertices with two colours, and relabelling the
vertices induces an action on those pairs. The cycle index of that induced
action gives the number of graphs on $n$ vertices up to isomorphism, which
begins 1, 2, 4, 11, 34 for $n$ from 1 to 5.

### The connections

**[027](#w027)** is the special case in which every colour has weight 1.
Setting each $a_k$ to $m$ in the cycle index returns Burnside’s average, so
Pólya’s theorem contains the lemma and adds the refinement. **[022](#w022)**
supplies the generating function that the substitution inserts, and the
coefficient extraction that reads the answer off. **[116](#w116)** is the
underlying counting fact, since the number of colourings fixed by an element
is determined by its cycles, and the orbit sizes that the average divides by
come from orbit–stabiliser.

### The reflection

Pólya’s theorem counts orbits of colourings, which is narrower than it sounds
and wider than it looks. It is narrower because the objects must be colourings
of a fixed set of positions; counting trees or polyhedra requires encoding
them as colourings first, and the encoding is often the hard part. It is wider
because the cycle index is indifferent to what the positions mean, so one
polynomial answers questions in chemistry, in graph theory and in the design
of experiments.
