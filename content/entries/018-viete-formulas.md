---
id: '018'
slug: viete-formulas
title: Viète’s formulas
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
  latex: r_{1}+r_{2} = -b/a, r_{1}r_{2} = c/a
  source: r₁+r₂ = -b/a, r₁r₂ = c/a
  confidence: high
  notes: []
symbols:
  - symbol: r₁, r₂
    meaning: the two roots of the quadratic, counted with multiplicity
    status: unverified
  - symbol: a
    meaning: the leading coefficient of ax²+bx+c, required to be nonzero
    status: unverified
  - symbol: b
    meaning: the coefficient of the linear term
    status: unverified
  - symbol: c
    meaning: the constant term
    status: unverified
  - symbol: e_k
    meaning: the kth elementary symmetric function of the roots, the sum of all products of k distinct roots
    status: unverified
  - symbol: n
    meaning: the degree of the general polynomial whose coefficients the formulas describe
    status: unverified
  - symbol: λ
    meaning: an eigenvalue, used when the formulas are applied to a characteristic polynomial
    status: unverified
connection: "visible coefficients ↔ the hidden roots, up to their order"
payoff: "The matching of coefficients after factorisation, which explains why eigenvalues sum to the trace and multiply to the determinant"
connections:
  - '017'
  - '019'
  - '102'
sources: []
status: editorial-review
accessibility:
  spoken: r one plus r two equals minus b over a, and r one times r two equals c over a, where r one and r two are the roots of a x squared plus b x plus c.
  status: auto
editorial:
  imported: false
  word_count: 1095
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
    - "the Viète, Girard and Newton attributions were checked against secondary accounts: Viète's relations are in De aequationum recognitione et emendatione, completed by 1593 and published posthumously in 1615 (ed. Alexander Anderson); the 1591 Isagoge is the founding treatise of symbolic algebra, so the body sentence about publishing the relations in 1591 was corrected on 2026-11-27 (completed by 1593, published posthumously in 1615)"
    - Girard's Invention nouvelle en l'algèbre (1629) asserts the degree-n pattern, matching the recorded girard1629
    - Newton's Arithmetica universalis (Cambridge, 1707, edited by William Whiston) is real and contains the general relations; a bibliography record is proposed (newton1707) and the attribution stays unverified until it lands
    - the worked numbers were recomputed; the quadratic, the cubic with roots 1, 2, 3, the sum of squares and the 2-by-2 matrix example all agree
    - the matrix paragraph needs a linear-algebra review to confirm the characteristic-polynomial convention used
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

A quadratic carries its roots’ collective behaviour in plain sight. For $x^2-7x+12$
the roots are $3$ and $4$, and the coefficients announce their sum and their product
before anyone solves anything: the sum is $7$, the product $12$. That is a small
observation with a long reach. It says the coefficients are not arbitrary numbers
wrapped around an unknown. They are the roots, seen through a lens that records only
the combinations the roots cannot tell apart.

### The expression

The display is a pair of equations, joined by a comma and read as a conjunction. Both
hold for the same two numbers. The first says their sum is $-b/a$; the second says
their product is $c/a$. Together they are a pair of identities about the roots of
$ax^2+bx+c=0$, valid whenever $a\ne 0$ and the coefficients lie in a field.

They are not a method for finding the roots. Two numbers with a known sum and product
are the roots of a determined quadratic, but recovering the numbers needs the
quadratic formula or a factorisation. The identities translate in one direction only:
from the hidden pair to the visible coefficients. Their general form equates each
coefficient of a degree-$n$ polynomial with an elementary symmetric function of the
roots, with alternating signs.

### The meaning

Write the polynomial as $a(x-r_1)(x-r_2)$ and expand. The coefficients that appear are
the sum and the product. That is the whole mechanism, but the point of view it opens
is larger than the calculation. Swapping $r_1$ and $r_2$ changes nothing in the
expanded form, so every coefficient is invariant under that swap. Any information the
coefficients carry about the roots must be symmetric information.

The converse is true and harder: every symmetric polynomial expression in the roots
can be rewritten in terms of the coefficients. So the coefficients are a complete
record of the roots up to ordering, and no symmetric question about them is out of
reach without solving the equation. A question that is not symmetric — which root is
larger, say — is invisible to the coefficients and needs the roots themselves.

### The symbols

$r_1$ and $r_2$ are the two roots, counted with multiplicity, so a repeated root
appears twice. $a$, $b$ and $c$ are the coefficients of $ax^2+bx+c$, with $a\ne 0$. In
the general form $n$ is the degree and $e_k$ the $k$th elementary symmetric function,
the sum of all products of $k$ distinct roots; thus $e_1=r_1+\cdots+r_n$ and
$e_n=r_1\cdots r_n$. The sign $(-1)^k$ alternates because each factor $(x-r_i)$
contributes one minus sign.

### The discovery

François Viète stated the relations in a treatise completed by 1593 and
published posthumously in 1615 (De aequationum recognitione et emendatione,
ed. Alexander Anderson); his 1591 Isagoge is the founding treatise of the
new symbolic analysis. His statement was limited by the conventions of his time: he worked with
positive quantities and did not admit negative roots, so the general pattern was
visible only in the cases his notation could express. Albert Girard extended the
statement in 1629 to roots of either sign and asserted the degree-$n$ pattern
explicitly. Newton’s textbook of algebra, published in 1707, stated the general
relations alongside the power-sum identities now named after him; the general
root–coefficient rule itself is usually credited to Girard.

These dates and attributions were checked against the recorded works on
2026-11-27, and so was the claim that the naming convention is later than the
mathematics. What is not
in doubt is the direction of travel: the identities became more general as the number
system and the notation widened, not as the algebra was discovered.

### The insight

The mechanism is coefficient comparison after factorisation. A monic quadratic with
roots $r_1$ and $r_2$ is divisible by both $(x-r_1)$ and $(x-r_2)$, hence by their
product, and since the degrees agree it equals that product. A non-monic quadratic
equals $a$ times it. Expanding and matching the coefficients of $x$ and of the
constant term gives both identities at once.

What makes this an insight rather than a computation is the asymmetry it exposes. The
roots determine the coefficients exactly. The coefficients determine the roots only as
an unordered set. The map from pairs to coefficients is many-to-one, and its fibres are
the two orderings of the same pair. The theory of symmetric functions, the
discriminant, and Galois’s analysis of which permutations of roots can be reached all
grow from that loss of information.

### The demonstration

Take $2x^2-7x+3=0$, so $a=2$, $b=-7$, $c=3$. The identities predict a sum of $7/2$ and
a product of $3/2$. The roots are $3$ and $1/2$: their sum is $7/2$ and their product
is $3/2$. Both checks pass.

The identities also work in reverse as a construction. To build a quadratic with roots
$3+\sqrt2$ and $3-\sqrt2$, compute the sum $6$ and the product $9-2=7$. The polynomial
$x^2-6x+7$ has those roots; substituting $x=3+\sqrt2$ gives
$9+6\sqrt2+2-18-6\sqrt2+7=0$.

For a cubic the pattern needs three numbers. The polynomial $x^3-6x^2+11x-6$ has roots
$1$, $2$ and $3$. Their sum is $6$, the sum of the three pairwise products is
$2+3+6=11$, and the product is $6$, matching the coefficients with signs $+$, $-$, $+$.
Expanding $(x-1)(x-2)(x-3)$ reproduces $-6+11x-6x^2+x^3$.

A symmetric quantity that is not itself a coefficient can still be reached from the
coefficients. For the roots of $x^2-5x+6$, which are $2$ and $3$, the sum of squares is
$4+9=13$. Viète gives the same number without finding the roots:
$(r_1+r_2)^2-2r_1r_2=25-12=13$. The discriminant has the same origin:
$(r_1-r_2)^2=(r_1+r_2)^2-4r_1r_2=25-24=1$, which agrees with
$(b^2-4ac)/a^2=(25-24)/1=1$.

### The significance

Viète’s formulas are the reason a polynomial can be specified by its roots, which is
how filter designs, control laws and error-correcting codes are written down: an
engineer chooses where the roots should sit and reads the coefficients off the
identities. They also explain a fact about matrices that otherwise looks coincidental.
For a $2\times2$ matrix the characteristic polynomial is
$\lambda^2-(\operatorname{tr}A)\lambda+\det A$, so the eigenvalues sum to the trace and
multiply to the determinant. For the matrix $A$ with rows $(4,1)$ and $(2,3)$ the trace
is $7$ and the determinant $10$; the eigenvalues are $5$ and $2$.

The deeper consequence is structural. The coefficients are the roots modulo
permutation, so the study of polynomial equations is the study of a symmetric
situation. Galois theory begins here, by asking which permutations of the roots can be
produced by rearranging them inside expressions the coefficients cannot distinguish.

### The connections

**[017](#w017)** supplies the roots these identities describe, and the discriminant that
measures their separation. **[019](#w019)** proves that $r_1$ and $r_2$ always exist, so
the identities are never vacuous. **[102](#w102)** applies the same identities to a
characteristic polynomial, where the sum and product of the eigenvalues become the
trace and the determinant.

### The reflection

The formulas are often taught as a shortcut for checking a solution. Their real content
is a statement about what a coefficient can know. A coefficient is a symmetric function
of the roots, and the symmetric functions are exactly the information that survives
when the roots are shuffled. Everything a polynomial can say about its own solutions is
said in that language; everything else requires leaving the coefficients behind.
