---
id: '094'
slug: fermat-last-theorem
title: Fermat’s Last Theorem
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: math
  latex: 'x^{n}+y^{n}=z^{n},\ xyz\neq 0\ \Rightarrow\ n\le 2'
  source: xⁿ+yⁿ=zⁿ has no positive integer solutions for n>2
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: x, y, z
    meaning: the positive integer bases in the equation, with z on the sum side
    status: unverified
  - symbol: n
    meaning: the exponent, an integer greater than 2
    status: unverified
  - symbol: p
    meaning: an odd prime used as an exponent after the reduction to prime exponents
    status: unverified
  - symbol: ℚ
    meaning: the field of rational numbers
    status: unverified
  - symbol: E
    meaning: an elliptic curve over the rationals, in particular the Frey curve built from a hypothetical solution
    status: unverified
  - symbol: N
    meaning: the conductor of an elliptic curve, the integer recording the primes of bad reduction
    status: unverified
connection: "a schoolroom equation ↔ the modularity of elliptic curves"
payoff: "The scale of the problem: a claim a schoolchild can state whose proof required the modularity of elliptic curves"
connections:
  - '033'
  - '082'
  - '095'
sources: []
status: editorial-review
accessibility:
  spoken: For every whole-number exponent greater than two, no two positive whole-number powers of that exponent can add up to a third power of the same exponent.
  equations:
    - alt: x squared equals two p q; y squared equals p squared minus q squared; z equals p squared plus q squared.
      note: the parametrisation of the primitive Pythagorean triple used in the descent for the fourth power
    - alt: x over two, all squared, equals r s times the quantity r squared plus s squared.
      note: the step where a product of three coprime factors has to be a product of three squares
  status: auto
editorial:
  imported: false
  word_count: 1053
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
    - the descent for n = 4 has been checked step by step and is sound; a reviewer should still confirm the parametrisation conventions against Fermat's original account
    - the nineteenth-century cases (Euler n = 3, Legendre–Dirichlet n = 5, Germain's criterion, Kummer's regular primes) still need primary sources; the 1986–1995 route is verified (Frey 1986, Ribet 1990, Wiles 1995, Taylor–Wiles 1995) with proposed bibliography keys frey1986, ribet1990, taylor1995
    - Faltings's 1983 finiteness theorem is verified (Invent. Math. 73, 349–366); a bibliography entry (key faltings1983 added 2026-11-27)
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

Nine plus sixteen is twenty-five: two squares can make a third, and multiplying
by any square gives infinitely many such triples. Cubes give nothing. One plus
eight is nine, not a cube, and checking small cases turns up nothing. Fermat
wrote in the margin of his Diophantus that no exponent above two works, and that
his proof was too long to fit there. The claim is short enough for a school
exercise; the proof took three and a half centuries and needed a language that
did not exist in 1637.

### The expression

The expression is a proposition, not an equation: for every integer $n$ greater
than 2, there are no positive integers $x$, $y$ and $z$ with $x^{n}+y^{n}=z^{n}$.
One counterexample would refute it, so a proof must exclude infinitely many
triples at once. It was a conjecture until 1995 and is now a theorem.

Two reductions organise the problem. If $d$ divides $n$, a solution for $n$ gives
one for $d$, since $x^{n}=(x^{n/d})^{d}$; every integer above 2 is divisible by 4
or by an odd prime, so the theorem follows from the exponent 4 and the odd prime
exponents. Separately, positivity is essential: with zero allowed, $1+0=1$
satisfies every exponent.

### The meaning

Over the reals the equation describes a surface: choose $x$ and $y$, and $z$
follows. Over the rationals it is thinner, and the thinness changes at $n=2$. The
conic $x^{2}+y^{2}=z^{2}$ has infinitely many rational points, all generated from
one by drawing lines of rational slope. For $n\geq 3$ the curve has genus 1 at
$n=3$ and at least 3 from $n=4$ on. Mordell’s theorem applies to the first case
and makes the rational points finitely generated; Faltings’ theorem applies to
the rest and makes them finite.

Finiteness is not emptiness. Faltings’ 1983 theorem already bounds the number of
primitive solutions; the claim is that the number is zero. That gap is the whole
difficulty.

### The symbols

$x$, $y$ and $z$ are the positive integer bases; the statement is symmetric in
$x$ and $y$ but not in $z$. $n$ is the exponent. $p$ is an odd prime exponent,
not the $p$ of Fermat’s little theorem. $\mathbb{Q}$ is the field of rational
numbers. $E$ is an elliptic curve over $\mathbb{Q}$, in particular the Frey
curve, and $N$ is its conductor, the integer recording the primes of bad
reduction and their severity.

### The discovery

The note is usually dated 1637 and survives because Fermat’s son Samuel printed
his father’s Diophantus in 1670, margin included. Fermat claimed a proof; none
appears in his papers. Whether he had one cannot be known, and the proof
eventually given is a different kind of argument, not a completion of a classical
one.

The cases came slowly. Fermat settled $n=4$ by descent. Euler published a proof
for $n=3$ in 1770 with a step that assumes unique factorisation among numbers
$a+b\sqrt{-3}$, which fails and was repaired later. Legendre and Dirichlet
settled $n=5$ in 1825. Sophie Germain’s criterion covered every odd prime $p$ for
which $2p+1$ is also prime, including 5, 11, 23 and 29. Kummer proved the theorem
for regular primes, those not dividing the class number of the cyclotomic field;
37 is the smallest irregular prime, so his method stops there. Frey’s observation
in the mid-1980s, Ribet’s level-lowering by 1986, and Wiles’s 1993 announcement,
repaired with Taylor and published in 1995, completed the route.

### The insight

The proof does not attack the equation. From a solution $a^{p}+b^{p}=c^{p}$ it
builds the Frey curve $y^{2}=x(x-a^{p})(x+b^{p})$. Its discriminant
$16(abc)^{2p}$ is a $2p$-th power up to the factor 16; the curve is semistable,
and its mod $p$ representation is unramified outside $2p$.

Ribet’s theorem says that if such a representation were modular it would come
from a weight-2 form of level 2, and that space is zero-dimensional. Wiles and
Taylor proved that every semistable curve over $\mathbb{Q}$ is modular.
Contradiction. The mechanism is a change of category: an impossibility in
arithmetic becomes an emptiness in a space of automorphic forms.

Kummer’s route had the same shape. The class number measures how far the
cyclotomic integers are from unique factorisation, and the equation is obstructed
exactly when that measure is divisible by the exponent. In both cases the
equation is not solved; it is converted into a defect in a structure that has
already been classified.

### The demonstration

The case $n=4$ is provable, and the proof shows both the reach and the limit of
descent. It is enough to show that $x^{4}+y^{4}=z^{2}$ has no positive solution,
since a solution with $z^{4}$ would give one with $z^{2}$ in place of $z$.

Take a solution with $z$ minimal. Then $x$ and $y$ are coprime, since a common
divisor would divide $z$ and could be removed. They are not both odd: odd fourth
powers are 1 modulo 16, two of them sum to 2, and no square is 2 modulo 16. So
$x$ is even.

Now $(x^{2})^{2}+(y^{2})^{2}=z^{2}$ is a primitive triple with even leg $x^{2}$,
so for coprime $p>q>0$ of opposite parity,

$$
x^{2}=2pq,\qquad y^{2}=p^{2}-q^{2},\qquad z=p^{2}+q^{2}.
$$

Since $q^{2}+y^{2}=p^{2}$ is another primitive triple and $q$ is even, there are
coprime $r>s>0$ with $q=2rs$, $y=r^{2}-s^{2}$ and $p=r^{2}+s^{2}$. Then

$$
\left(\frac{x}{2}\right)^{2}=rs\left(r^{2}+s^{2}\right).
$$

The three factors are pairwise coprime, so each is a square: $r=u^{2}$, $s=v^{2}$
and $r^{2}+s^{2}=w^{2}$. Hence $u^{4}+v^{4}=w^{2}$ is a new solution, and
$w^{2}=p<z$. That contradicts the minimality of $z$, and the descent closes.

A check for $a<b<120$ finds no $a^{4}+b^{4}$ that is a square. That is evidence,
not proof. The argument does not generalise: turning a product of three coprime
factors into three squares depends on this shape, and no such chain closes for
$n=3$ or $n=5$, where arithmetic in rings without unique factorisation is needed.

### The significance

The theorem is now a corollary of a theorem about elliptic curves, and the tools
outlived the problem. Kummer’s ideal numbers became Dedekind domains and class
groups. Frey’s construction and Ribet’s level-lowering turned Diophantine
equations into questions about Galois representations, a move since applied to
equations of the shape $x^{p}+y^{p}=Dz^{p}$. The Taylor–Wiles method became a
general technique for proving that representations are automorphic. The exponent
is no longer the interesting variable; the curve attached to a putative solution
is.

### The connections

**[033](#w033)** treats $n=2$, where a complete parametrisation exists; the
contrast with the emptiness above is this entry in miniature. **[082](#w082)** is
Fermat’s other theorem: modulo $p$ the $p$-th power map is additive, so the
Fermat equation collapses to $x+y\equiv z$, while over the integers the same
operation is intractable. **[095](#w095)** states the modularity theorem that
supplies the contradiction.

### The reflection

The margin was too small for a reason unrelated to the length of a proof. The
statement uses only addition and exponentiation; the proof needs a theory of the
objects those operations generate. The equation was never the right object, and
the right object was a curve whose existence the equation forbids.
