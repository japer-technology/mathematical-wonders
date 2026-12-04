---
id: '121'
slug: rings-and-ideals
title: Rings and ideals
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
  latex: (R,+,\times)
  source: (R,+,×)
  confidence: high
  notes: []
symbols:
- symbol: R
  meaning: the underlying set of the ring, whose elements are added and multiplied
  status: unverified
- symbol: +
  meaning: the addition, which makes R an abelian group with identity 0 and inverses written minus a
  status: unverified
- symbol: ×
  meaning: the multiplication, which is associative and distributes over addition on both sides
  status: unverified
- symbol: '0'
  meaning: the additive identity, the element that leaves every element unchanged under addition
  status: unverified
- symbol: '1'
  meaning: the multiplicative identity, assumed present in this entry
  status: unverified
- symbol: I
  meaning: an ideal, an additive subgroup closed under multiplication by every element of R
  status: unverified
- symbol: rI
  meaning: the set of products r times i with i in I, required to lie inside I
  status: unverified
- symbol: R/I
  meaning: the quotient ring whose elements are the cosets a plus I
  status: unverified
connection: "setting a subset to zero ↔ a new ring with the same operations"
payoff: "The arithmetic parallel to normal subgroups: collapsing an ideal builds a smaller ring, and factorisation changes with the ring"
connections:
- '119'
- '122'
- '120'
sources: []
status: editorial-review
accessibility:
  spoken: A ring is a set with an addition making it an abelian group and an associative multiplication distributing over that addition, and an ideal is a subset closed under addition and under multiplication by any element of the ring.
  equations:
  - alt: For every r in R and every i in I, the products r i and i r both lie in I.
    note: the two absorption conditions defining a two-sided ideal
  - alt: The product of the cosets a plus I and b plus I expands to a b plus a I plus I b plus I.
    note: the expansion that shows both absorption conditions are needed
  - alt: A is the matrix with rows one zero and zero zero; B is the matrix with rows one one and zero one.
    note: the two matrices used to show that a left ideal need not be two-sided
  - alt: Six equals two times three, and also equals one plus the square root of minus five times one minus the square root of minus five.
    note: the two factorisations of six in the ring of integers adjoined the square root of minus five
  equations:
    - alt: "The absorption property: r times I is contained in I, and I times r is contained in I."
    - alt: "The quotient-ring product: a plus I times b plus I equals a b plus a I plus I b plus I."
    - alt: "The two example matrices: A with first row one, zero and second row zero, zero; B with first row one, one and second row zero, one."
    - alt: "The non-unique factorisation: six equals two times three, and also equals one plus square root of minus five times one minus square root of minus five."
  status: auto
editorial:
  imported: false
  word_count: 1021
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
  - the demonstration's ideal factorisation of six was corrected on 2026-11-27; the second grouping now reads P Q times P-bar Q-bar, which is what makes the two groupings differ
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

In the integers, $6$ factors as $2\cdot3$, and no other factorisation into
irreducibles exists. Adjoin $\sqrt{-5}$ to the integers and the same number
acquires a second: $6=(1+\sqrt{-5})(1-\sqrt{-5})$, with all four factors
irreducible. Nothing has been miscalculated: the ring has changed, and with it
the meaning of factorisation.

A ring is what remains of arithmetic when only the laws of addition and
multiplication are kept. An ideal is the subset that must be collapsed to
build a smaller ring from a larger one. Together they do for arithmetic what
normal subgroups do for groups, with one extra subtlety forced by the presence
of two operations rather than one.

### The expression

$(R,+,\times)$ is a structure, not an equation: a set with two operations.
$(R,+)$ must be an abelian group, with identity $0$ and inverse $-a$ for each
$a$. The multiplication is associative and has an identity $1$ in the
convention used here; it need not commute, and it need not have inverses.

The two operations are tied by distributivity, $a(b+c)=ab+ac$ and
$(a+b)c=ac+bc$, and by nothing else. An ideal is an additive subgroup $I$ of
$R$ satisfying

$$
rI\subseteq I
\qquad\text{and}\qquad
Ir\subseteq I
$$

for every $r$ in $R$. When only the first holds, $I$ is a left ideal; when
both hold it is two-sided, and $R/I$ is then a ring with the operations
inherited from $R$.

### The meaning

The ring axioms are thin, and that thinness is the point: integer arithmetic,
polynomial arithmetic, matrix arithmetic and clock arithmetic all satisfy
them, so a theorem proved from the axioms holds in all four settings at once.

An ideal is a set you may declare to be zero. Declaring $n$ to be zero in the
integers leaves the arithmetic of remainders modulo $n$; declaring a whole
ideal to be zero leaves the quotient ring. What has to be checked is that the
declaration is consistent with multiplication, which is what the two
absorption conditions state.

### The symbols

$R$ is the ring, $0$ and $1$ are its additive and multiplicative identities,
and $-a$ is the additive inverse of $a$. An ideal is written $I$, and $rI$
denotes the set of products $ri$. The quotient $R/I$ consists of the cosets
$a+I$, added and multiplied by the rules $(a+I)+(b+I)=(a+b)+I$ and
$(a+I)(b+I)=ab+I$.

Examples are $\mathbb{Z}$ with the ideals $n\mathbb{Z}$, the polynomial ring
$\mathbb{Z}[x]$ with the ideal generated by $x$, and the field
$\mathbb{Z}/p\mathbb{Z}$ obtained from a prime $p$.

### The discovery

Ideals entered mathematics through a failure. Algebraic number theorists in
the mid-nineteenth century found that rings of algebraic integers need not
have unique factorisation; Kummer introduced ideal numbers to restore it.
Dedekind replaced them with sets: in his treatment of algebraic number fields,
usually dated to 1871, an ideal is a subset of the ring rather than a number
adjoined to it, and unique factorisation returns at the level of ideals.

The abstract definition of a ring, and the general theory of ideals in it,
dates from the 1920s, when the axioms were separated from the examples. The
dates here are provisional and need checking against the original texts.

### The insight

Suppose $I$ is an additive subgroup and the cosets are to be multiplied by the
rule $(a+I)(b+I)=ab+I$. Expanding the left side by distributivity gives

$$
(a+I)(b+I)=ab+aI+Ib+I.
$$

The answer is the coset $ab+I$ exactly when the two middle terms lie inside
$I$, that is, when $aI\subseteq I$ and $Ib\subseteq I$. Distribution puts a
term with $a$ on the left of $b$ and a term with $b$ on the right of $a$, so
both conditions appear whether or not the ring commutes.

That is why ideals carry two absorption laws. An additive subgroup alone is
enough to form cosets, and nothing more; multiplication descends precisely
when the subgroup absorbs products on both sides. In a commutative ring the
laws coincide, which is why the asymmetry stays invisible until matrices are
in view.

### The demonstration

The ring of $2\times2$ matrices over the rationals supplies the
counterexample. Let $L$ be the set of matrices whose second column is zero. It
is an additive subgroup, and left multiplication keeps that column zero, so
$L$ is a left ideal; right multiplication does not. With

$$
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
B=\begin{pmatrix}1&1\\0&1\end{pmatrix},
$$

the product $BA$ has second column zero and lies in $L$, while
$AB=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ does not. So $L$ is a left ideal
that is not two-sided, and the additive quotient is not a ring.

In $\mathbb{Z}[\sqrt{-5}]$ define the norm $N(a+b\sqrt{-5})=a^{2}+5b^{2}$,
which is multiplicative. Then $N(2)=4$, $N(3)=9$ and $N(1\pm\sqrt{-5})=6$. If
$2$ factored as a product of two non-units, their norms would multiply to $4$
and one of them would have norm $2$; but $a^{2}+5b^{2}=2$ has no integer
solution. The same argument rules out norm $3$, so $2$, $3$ and
$1\pm\sqrt{-5}$ are all irreducible, and

$$
6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5})
$$

is a genuine failure of unique factorisation.

Ideals repair it. Put $P=(2,1+\sqrt{-5})$ and $Q=(3,1+\sqrt{-5})$. In
$P\cdot Q$ the combination $3(1+\sqrt{-5})-2(1+\sqrt{-5})=1+\sqrt{-5}$
appears, and every generator is a multiple of $1+\sqrt{-5}$, so
$P\cdot Q=(1+\sqrt{-5})$. Similarly $P^{2}$ is generated by $4$,
$2+2\sqrt{-5}$ and $-4+2\sqrt{-5}$; the combination
$(2+2\sqrt{-5})-(-4+2\sqrt{-5})=6$ together with $4$ gives $2$, and every
generator is a multiple of $2$, so $P^{2}=(2)$. Writing $\overline{P}$ and
$\overline{Q}$ for the conjugate ideals, the two factorisations of $6$ become
$P^{2}Q\overline{Q}$ and $PQ\cdot\overline{P}\,\overline{Q}$, which is the same list of
prime ideals grouped two ways.

### The significance

In algebraic number theory the repair generalises. The ring of integers of a
number field need not have unique factorisation of elements, but its ideals do
factor uniquely into prime ideals, and the class group measures how far the
elements fall short.

In algebraic geometry an ideal of a polynomial ring cuts out a set of common
zeros. Over the complex numbers, maximal ideals of $\mathbb{C}[x,y]$
correspond to points of the plane, so geometry becomes ring theory; the
dictionary between ideals and varieties begins scheme theory.

Finite fields come from the same construction: $\mathbb{Z}/p\mathbb{Z}$ is a
field because $(p)$ is maximal, and $\mathbb{F}_{p}[x]/(f)$ is a field when
$f$ is irreducible. Cyclic error-correcting codes are ideals in a quotient
ring of polynomials, which is how ideals reach data transmission.

### The connections

**[119](#w119)** supplies the pattern: the kernel of a ring homomorphism is an
ideal, and $R/\ker\varphi$ is isomorphic to the image, exactly as for groups.
**[122](#w122)** is the quotient $\mathbb{Z}/p\mathbb{Z}$ and its polynomial
generalisations, where a maximal ideal produces a field. **[120](#w120)** is
the additive half of the story, since every ideal is first a normal subgroup
of the additive group.

### The reflection

The step from groups to rings costs one condition and buys a dictionary. A
normal subgroup is a subgroup stable under conjugation; an ideal is a subgroup
stable under multiplication by everything. The extra demand is not
bureaucracy. It is the distributive law asserting itself, and it is why rings
can be cut into smaller rings while an arbitrary subset of a ring cannot.
