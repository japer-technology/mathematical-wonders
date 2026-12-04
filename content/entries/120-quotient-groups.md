---
id: '120'
slug: quotient-groups
title: Quotient groups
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
  latex: G/N
  source: G/N
  confidence: high
  notes: []
symbols:
- symbol: G
  meaning: the original group, whose elements are being lumped into blocks
  status: unverified
- symbol: N
  meaning: a normal subgroup of G, the set of elements declared equivalent to the identity
  status: unverified
- symbol: gN
  meaning: the left coset of N formed by multiplying every element of N by g on the left
  status: unverified
- symbol: G/N
  meaning: the quotient group whose elements are the cosets of N, read G modulo N
  status: unverified
- symbol: e
  meaning: the identity element of G, which belongs to N and labels the identity coset
  status: unverified
- symbol: '[G:N]'
  meaning: the index of N in G, the number of distinct cosets, which is the order of the quotient
  status: unverified
- symbol: π
  meaning: the quotient map sending each element g to its coset gN
  status: unverified
- symbol: gNg^{-1}=N
  meaning: the normality condition, holding for every g in G exactly when N is normal
  status: unverified
connection: "ignoring a subgroup ↔ a smaller group with the same operation"
payoff: "The exact condition that clock arithmetic needs: the ignored subgroup must be normal, or the operation does not survive"
connections:
- '119'
- '081'
- '114'
sources: []
status: editorial-review
accessibility:
  spoken: G modulo N is the group whose elements are the cosets of the normal subgroup N, added or multiplied by operating on representatives.
  equations:
  - alt: The product of the coset g N with the coset k N is the coset of the product g k.
    note: defines the operation on cosets
  - alt: g times n one times k times n two equals g k times k inverse times n one times k, times n two.
    note: the calculation that shows where normality is needed
  - alt: The left cosets of the two-element subgroup are the subgroup itself, the pair containing the transposition swapping one and three together with the three-cycle, and the pair containing the other transposition together with the other three-cycle.
    note: the left coset decomposition of the symmetric group on three letters by a non-normal subgroup
  equations:
    - alt: "The product rule for cosets: g N times k N equals g k N."
    - alt: "The well-definedness check: g n one times k n two equals g k times k inverse n one k times n two, which lies in the coset g k N."
    - alt: "The worked example with H equal to e and the transposition one two: the coset one three H is one three and one two three; the coset two three H is two three and one three two."
  status: auto
editorial:
  imported: false
  word_count: 1244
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
  - the discovery section's setting was corrected on 2026-11-27; the quotient concept first appears clearly in Hölder's 1889 Mathematische Annalen 34 paper (pp. 26-56) on reducing algebraic equations, not in his later groups-of-small-order papers
  - the Galois claim is supported by the 1831 memoir published in 1846 (galois1846 in the bibliography) per the standard accounts, but the memoir itself has not been read against the claim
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

Five o’clock plus nine hours is two o’clock. The arithmetic is correct, yet
none of the numbers behaves like an ordinary integer: the sum is $14$, read as
$2$ on a twelve-hour dial. The clock does not compute with hours. It computes
with hours *up to whole turns*, and the whole turns have been declared
invisible.

A quotient group is that move made general and exact. Something is declared
equivalent to the identity, the group is cut into the resulting blocks, and
the operation is carried down to them. The surprise is that the move is not
always legal. Only subgroups of a particular kind survive it, and the
condition that singles them out is not visible in the clock at all.

### The expression

$G/N$ denotes the set of left cosets of $N$ in $G$, equipped with the
multiplication

$$
(gN)(kN)=gkN,
$$

in which representatives are multiplied in $G$ and the result is read as a
coset. The set of cosets can be formed for any subgroup. It carries a group
structure exactly when $N$ is normal, meaning $gNg^{-1}=N$ for every $g$ in
$G$.

When that holds, $G/N$ is a group with identity the coset $N$ and with
$(gN)^{-1}=g^{-1}N$. Its order is the index $[G:N]$, so for a finite group
$|G/N|=|G|/|N|$ by Lagrange’s theorem. The map $\pi$ sending $g$ to $gN$ is a
homomorphism with kernel $N$.

### The meaning

A quotient is a change of resolution. At full resolution the elements of $G$
are distinct and the multiplication table is large; at the resolution of $G/N$
an entire block is one pixel. The group law on pixels says: choose
representatives, multiply them, report the block that contains the answer.

Normality is the licence to ignore the choice. If two representatives of the
same block can give answers in different blocks, there is no group law on the
blocks at all. The condition says that this cannot happen.

### The symbols

$G$ is the group being quotiented and $N$ is a normal subgroup of it. An
element of $G/N$ is written $gN$ and called a left coset: the set of products
$gn$ with $n$ in $N$. The identity of the quotient is the coset $eN=N$, which
is also written $N$ or $1$.

The index $[G:N]$ is the number of distinct cosets and therefore the order of
$G/N$. The quotient map $\pi:G\to G/N$ sends each element to its coset and is
a homomorphism with kernel $N$. The condition $gNg^{-1}=N$ says that
conjugating $N$ by any element returns $N$; equivalently $gN=Ng$ for every
$g$.

### The discovery

The construction is usually credited to Otto Hölder, who introduced it in an
1889 paper on reducing algebraic equations to chains of simpler ones, where
the quotient appears as a tool for
building larger groups from smaller ones. A version of the idea is visible
earlier, in Galois’s decomposition of a permutation group into cosets of a
distinguished subgroup, though he had no abstract group to quotient.

The modern formulation, with normality stated once and the quotient defined as
a set of cosets, belongs to the 1920s, when the vocabulary of homomorphism,
kernel and quotient settled into its present shape. The dates and the priority
here are provisional and need checking against the original papers.

### The insight

Everything rests on one line of algebra. Take $g$ and $k$ in $G$, and elements
$n_{1}$ and $n_{2}$ of $N$. Then

$$
(gn_{1})(kn_{2})=gk\,(k^{-1}n_{1}k)\,n_{2}.
$$

The right-hand side lies in the coset $gkN$ for every choice of $n_{1}$ and
$n_{2}$ exactly when $k^{-1}n_{1}k$ lies in $N$ for every $k$. That is the
normality condition, and it is forced by the single requirement that the
product of two blocks be a block.

The asymmetry of the formula is the point. The element $n_{1}$ arrives on the
left of $k$ and must be moved past it, and moving it past conjugates it. If
$N$ is normal, conjugation does nothing visible and the obstruction
disappears. If $N$ is not normal, some conjugate falls outside $N$, and the
block product depends on the representatives chosen.

### The demonstration

The six permutations of three letters give the smallest instructive case. Let
$A_{3}=\{e,(123),(132)\}$ be the even ones. This subgroup has index two, and
there are exactly two cosets: $A_{3}$ itself and the set of odd permutations
$\{(12),(13),(23)\}$. The product of two odd permutations is even, so the two
blocks multiply by the rule even times even gives even, odd times odd gives
even, and mixed products give odd. That is a group of order two, and
$S_{3}/A_{3}$ is a copy of it.

Now take the two-element subgroup $H=\{e,(12)\}$, which is not normal. Its
left cosets are

$$
H=\{e,(12)\},\quad (13)H=\{(13),(123)\},\quad (23)H=\{(23),(132)\},
$$

while its right cosets are $H$, $H(13)=\{(13),(132)\}$ and
$H(23)=\{(23),(123)\}$. The two partitions differ, which already shows that
something has gone wrong.

The failure can be watched directly. The elements $(13)$ and $(123)$ share a
left coset, so they should be interchangeable. Multiplying each on the right
by $(13)$ gives $(13)(13)=e$, which lies in $H$, and $(123)(13)=(23)$, which
lies in the other coset $(23)H$. One block, two representatives, two different
answers.

So $S_{3}/H$ exists as a set of three blocks and carries no group structure,
while $S_{3}/A_{3}$ is a group. The difference between the cases is exactly
normality.

### The significance

Modular arithmetic is the case $G=\mathbb{Z}$, $N=n\mathbb{Z}$. Every subgroup
of the integers is of that form, all are normal because the group is abelian,
and the quotient is the arithmetic of remainders. The opening clock is
$\mathbb{Z}/12\mathbb{Z}$.

Every group has a canonical abelian quotient. The commutator subgroup $[G,G]$,
generated by the elements $aba^{-1}b^{-1}$, is normal, and $G/[G,G]$ is
abelian; a homomorphism from $G$ to an abelian group kills commutators and so
factors through it. For $S_{3}$, $[G,G]=A_{3}$ and the abelianisation is again
the two-element group.

Quotients also organise structure rather than merely compute with it. A group
with no proper nontrivial normal subgroup has no nontrivial quotient, and the
simple groups are exactly those with nothing to quotient by. Building a group
up from simple quotients, one normal subgroup at a time, is the strategy
behind the classification of finite simple groups.

### The connections

**[119](#w119)** explains why every quotient deserves the name: a normal
subgroup is always a kernel, so $G/N$ is the image of a homomorphism.
**[081](#w081)** is the same construction in the integers, where the cosets of
$n\mathbb{Z}$ are the residue classes. **[114](#w114)** supplies the count,
since the number of cosets is the index and the order of $G/N$ is $|G|/|N|$.

### The reflection

A quotient is not a subgroup and should not be read as one. It is the original
group seen through a coarser equivalence, and the equivalence is allowed only
when the group operation descends to it. What normality measures is precisely
whether the descent works, and the calculation with $k^{-1}n_{1}k$ is the
whole justification for the definition.
