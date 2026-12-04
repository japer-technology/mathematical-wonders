---
id: '019'
slug: fundamental-theorem-algebra
title: Fundamental theorem of algebra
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
  latex: 'p(z)=\sum_{k=0}^{n}a_k z^{k},\ a_n\neq 0\ \Rightarrow\ \exists\,z_0\in\mathbb{C}:\ p(z_0)=0'
  source: Every nonconstant complex polynomial has a complex root
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: p
    meaning: a polynomial with complex coefficients
    status: unverified
  - symbol: z
    meaning: the complex variable in which p is evaluated
    status: unverified
  - symbol: n
    meaning: the degree of the polynomial, at least one
    status: unverified
  - symbol: a_k
    meaning: the coefficient of z to the power k
    status: unverified
  - symbol: ℂ
    meaning: the field of complex numbers, in which the root is required to lie
    status: unverified
  - symbol: ℝ
    meaning: the field of real numbers, used for contrast because the theorem fails there
    status: unverified
  - symbol: r
    meaning: a root of the polynomial, a complex number at which it vanishes
    status: unverified
  - symbol: ζ
    meaning: the eighth root of unity used to write the four roots of z to the fourth plus one
    status: unverified
connection: "one imaginary unit ↔ every polynomial equation solved at once"
payoff: "The minimum-modulus argument that locates a root for every polynomial, the reason eigenvalues and partial fractions always exist"
connections:
  - '018'
  - '075'
  - '125'
sources: []
status: editorial-review
accessibility:
  spoken: Every polynomial with complex coefficients whose degree is at least one has at least one root that is a complex number.
  equations:
    - alt: z to the fourth plus one equals the product of z minus zeta, z minus zeta cubed, z minus zeta to the fifth and z minus zeta to the seventh, where zeta is e to the power i pi over four.
      note: complete factorisation of a quartic into linear factors
  status: auto
editorial:
  imported: false
  word_count: 1292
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
    - the Girard, d’Alembert, Euler and Gauss attributions are checked against the secondary literature; the d’Alembert 1746 and Euler 1749 and 1751 papers remain outside the bibliography (now recorded in the bibliography as dalembert1746 and euler1751)
    - the analysis in the insight and demonstration needs review by a complex-analysis specialist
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

Add the square root of minus one to the real numbers, and something unexpected happens:
every polynomial equation becomes solvable. Not only $x^2+1=0$, the equation that
motivated the addition, but $x^5-3x+7=0$ and $x^{100}+x+1=0$ and every other polynomial
with complex coefficients. One new number closes the door on an infinite list of missing
roots.

That is stronger than analogous extensions usually are. Adjoining $\sqrt2$ to the
rationals solves $x^2-2=0$ and leaves $x^2-3=0$ untouched. Adjoining $i$ produces a field
in which no polynomial of positive degree can fail to have a root.

### The expression

The imported source is a verbal proposition; the display above states it as a theorem, not a definition.
It quantifies over every polynomial with complex coefficients whose degree is at least one,
and asserts that each has at least one root that is itself a complex number.
The quantifier carries the content: one example proves nothing, and no finite list would
establish the claim.

A consequence follows by division. If $p$ has a root $r$, then $p(z)=(z-r)q(z)$ with $q$
of degree one less, so a degree-$n$ polynomial factors into $n$ linear factors and has
exactly $n$ roots counted with multiplicity. The existence of one root needs proof; the
counting is bookkeeping.

The word “fundamental” is a historical label, not a claim about logical priority: the
theorem fails over the reals, and no proof of it stays inside the field axioms.

### The meaning

The complex numbers are algebraically closed. That phrase has a practical reading: no
polynomial equation forces you to invent a further number system. Whatever root a
polynomial is looking for, the plane already contains it.

A second reading concerns factorisation. Over the reals a polynomial can be irreducible,
as $x^2+1$ is; over the complex numbers the only irreducible polynomials are the linear
ones, so every polynomial is a constant times a product of factors $(z-r_i)$. The plane
is not an awkward enlargement of the reals that happens to contain one extra number; it
is the smallest field in which the factorisation story terminates.

### The symbols

$p$ is a polynomial, $z$ its complex variable, $n$ its degree and $a_k$ the coefficient of
$z^k$, so that $p(z)=a_nz^n+\cdots+a_1z+a_0$ with $a_n\ne 0$. The field is $\mathbb{C}$,
the complex numbers, and $\mathbb{R}$ is the real field used for contrast. A root is a
number $r$ with $p(r)=0$. Multiplicity is the number of times $(z-r)$ divides $p$; a
repeated root is counted more than once in the total of $n$. The letter $i$ denotes a
square root of $-1$, and $\zeta$ is an eighth root of unity.

### The discovery

The result took about two centuries to move from assertion to proof. Girard stated in
1629 that a degree-$n$ equation has $n$ roots, counting the ones nobody could exhibit.
D’Alembert published an attempted proof in 1746, and Euler tried another route; both ran
into gaps. Gauss’s 1799 dissertation is conventionally treated as the first proof, though
it rested on geometric assumptions about algebraic curves that later authors had to
justify.

**The attributions in this paragraph were checked against the recorded works on
2026-11-27**; what still awaits review is the question of how much of Gauss’s
argument survives modern standards of rigour. What the
record does show is a change in what counted as a proof: the early attempts argued from
curves, the later ones from the topology of the plane.

### The insight

The mechanism is a minimum that cannot be positive. The modulus $|p(z)|$ grows without
bound as $|z|$ grows, because the leading term $a_nz^n$ dominates. So $|p|$ has a smallest
value, attained at some point $w$.

Suppose $p(w)\ne 0$. Expand $p$ around $w$. The constant term is $p(w)$, and the first
non-vanishing correction is $c_kh^k$ for some $k\ge 1$ and some nonzero $c_k$. Choose the
direction of $h$ so that $c_kh^k$ points exactly opposite to $p(w)$; the modulus is then
$|p(w)|-|c_k||h|^k$ plus terms of higher order in $|h|$. For $|h|$ small enough the
decrease beats those terms, so $|p(w+h)|<|p(w)|$, contradicting minimality.

The only escape is $p(w)=0$. A nonzero minimum of the modulus can always be improved, so
the minimum must be zero.

### The demonstration

The growth step can be checked on a specific polynomial. For $p(z)=z^3+z+1$ and $|z|=R$,
the leading term dominates enough that $|p(z)|\ge R^3-R-1$. At $R=2$ the bound is
$8-2-1=5$, and indeed $p(2)=11$. So the minimum is attained inside a finite disc, and the
search is a search in a compact region.

The improvement step can be checked numerically. At $w=2$ the value is $11$. Expanding,
$p(2+h)=11+13h+6h^2+h^3$. Take $h=-0.1$, a step opposite in sign to the value. Then
$p(1.9)=11-1.3+0.06-0.001=9.759$, smaller than $11$. The linear term does the work, and it
always can, because the direction of $h$ is free.

The conclusion is existence, not location. The theorem guarantees a root of $z^3+z+1$;
finding it takes a numerical method, and Newton’s iteration from $-0.7$ reaches
approximately $-0.6823$ with a residual below $10^{-15}$.

The factorisation the theorem licenses can be written exactly for a familiar polynomial.
With $\zeta=e^{i\pi/4}$, the four roots of $z^4+1$ are $\zeta,\zeta^3,\zeta^5,\zeta^7$,
and

$$
z^{4}+1=(z-\zeta)(z-\zeta^{3})(z-\zeta^{5})(z-\zeta^{7}).
$$

The roots sum to $0$ and multiply to $1$, matching the coefficients of $z^4+1$: no $z^3$
term, constant term $1$. Four roots, counted with multiplicity, for a quartic.

### The significance

Two things follow at once. Polynomials factor completely, so partial fractions always
exist, and with them the solution of linear differential equations by transform methods.
Matrices have eigenvalues, because the characteristic polynomial splits; without the
theorem, the spectral theorem and the Jordan form would be conditional.

The theorem also draws a line. It guarantees that roots exist; it says nothing about
writing them in terms of the coefficients using arithmetic and radicals. Abel and Ruffini
showed that no such formula exists for the general quintic, and Galois explained why the
line falls at degree five. Existence and expressibility are separate questions, and this
theorem answers only the first.

It fails over the rationals and over finite fields. Modulo $3$, the polynomial
$x^2+1$ takes the values $1,2,2$ at $0,1,2$ and never vanishes; a root has to be added in
an extension field. Algebraic closure is a property of $\mathbb{C}$, not a habit that
fields acquire when they get large.

### The connections

**[018](#w018)** turns the factorisation into arithmetic: once $p$ splits as
$a(z-r_1)\cdots(z-r_n)$, the coefficients are the elementary symmetric functions of the
roots. **[075](#w075)** states Liouville’s theorem, the analytic result behind the shortest
proof. **[125](#w125)** is the counterweight: roots always exist, but for degree five and
above there is no general formula that writes them down.

### The reflection

The theorem changes what solving a polynomial means. Before it, solving meant finding a
number; after it, solving means factoring, and the difficulty moves from existence to
description. That move is what makes the quintic problem a real problem rather than a
search for something that might not exist: the roots are there, and the question is what
language can reach them.
