---
id: '095'
slug: modularity-theorem
title: Modularity theorem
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
  latex: 'L(E,s)=L(f,s)\quad(E\ \text{modular},\ f\ \text{a modular form})'
  source: elliptic curves over ℚ ↔ modular forms
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: E
    meaning: an elliptic curve over the rationals, written in Weierstrass form
    status: unverified
  - symbol: ℚ
    meaning: the field of rational numbers
    status: unverified
  - symbol: N
    meaning: the conductor of E, recording the primes of bad reduction and their type
    status: unverified
  - symbol: p
    meaning: a prime number, used both as a modulus and as an index
    status: unverified
  - symbol: aₚ
    meaning: p plus one minus the number of points of E over the field with p elements
    status: unverified
  - symbol: q
    meaning: the formal variable of a Fourier series, equal to e to the power two pi i tau
    status: unverified
  - symbol: τ
    meaning: a point of the upper half-plane, the argument of a modular form
    status: unverified
  - symbol: f
    meaning: a cusp form of weight 2 and level N whose coefficients match the point counts of E
    status: unverified
  - symbol: X_0(N)
    meaning: the modular curve parametrising elliptic curves with a cyclic subgroup of order N
    status: unverified
connection: "point counts on a cubic ↔ Fourier coefficients of a modular form"
connections:
  - '091'
  - '094'
  - '096'
sources: []
status: draft
accessibility:
  spoken: Every elliptic curve defined over the rational numbers has the same sequence of point counts as some modular form, prime by prime.
  equations:
    - alt: a p equals p plus one minus the number of points of the curve over the field with p elements.
      note: definition of the point-count discrepancy used throughout
    - alt: q times the product over n of one minus q to the n, all squared, times one minus q to the eleven n, all squared, equals q minus two q squared minus q cubed plus two q to the fourth plus q to the fifth and so on, with coefficients negative two, negative one, one, negative two and four at the second, third, fifth, seventh and thirteenth powers.
      note: the level-eleven eta product expanded far enough to compare with the point counts
  status: auto
editorial:
  imported: false
  word_count: 1146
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
    - the point counts and eta-product coefficients in the demonstration were computed during this edit and need independent re-derivation
    - the conductor and discriminant of the example curve need checking against a curated elliptic-curve database
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Count the points of $y^{2}+y=x^{3}-x^{2}-10x-20$ over the fields with 2, 3, 5, 7
and 13 elements. Including the point at infinity the counts are 5, 5, 5, 10 and
10. Subtract each from $p+1$ and the discrepancies are $-2$, $-1$, $1$, $-2$ and
$4$. Now expand $q\prod(1-q^{n})^{2}(1-q^{11n})^{2}$ and read the coefficients of
$q^{2}$, $q^{3}$, $q^{5}$, $q^{7}$ and $q^{13}$: they are $-2$, $-1$, $1$, $-2$
and $4$. The two lists agree. One comes from counting solutions of a cubic over
finite fields, the other from multiplying power series, and nothing in either
recipe mentions the other.

### The expression

The source string is “elliptic curves over $\mathbb{Q}$ ↔ modular forms”, and the
arrow is shorthand for a precise theorem. For an elliptic curve $E$ over
$\mathbb{Q}$ with conductor $N$ there is a cusp form $f$ of weight 2 and level
$N$, an eigenform for the Hecke operators, whose coefficients match the point
counts: $a_{p}(f)=a_{p}(E)$ at every prime of good reduction, with conventions
at the rest. Equivalently, there is a non-constant morphism $X_{0}(N)\to E$
defined over $\mathbb{Q}$.

The arrow is not a bijection. Isogenous curves share a form, so the theorem
matches isogeny classes of curves with newforms. It was a conjecture for four
decades and is now a theorem: semistable curves in 1995, all curves over
$\mathbb{Q}$ in 2001.

### The meaning

An elliptic curve carries a sequence of integers, one for each prime, and a
modular form carries a sequence of Fourier coefficients. The theorem says the two
sequences are one sequence. That is not a coincidence of definitions:
both objects produce a two-dimensional representation of the Galois group of
$\mathbb{Q}$, and such a representation is determined by the traces of its
Frobenius elements, which are the $a_{p}$.

The geometric form is the stronger statement. $X_{0}(N)$ parametrises elliptic
curves with a cyclic subgroup of order $N$, so a morphism $X_{0}(N)\to E$ says
that $E$ is covered by such pairs, and the curve is parametrised by its own
moduli space.

### The symbols

$E$ is an elliptic curve over $\mathbb{Q}$: a smooth projective cubic of genus 1
with a rational point. $N$ is its conductor, recording the primes of bad
reduction and their type. $p$ is a prime and $a_{p}$ is $p+1$ minus the number of
points of $E$ over the field with $p$ elements. $q$ is the formal variable of a
Fourier series, $q=e^{2\pi i\tau}$, with $\tau$ in the upper half-plane. $f$ is a
cusp form and $X_{0}(N)$ the modular curve of level $N$.

### The discovery

The conjecture is credited to Yutaka Taniyama, who raised a version of it in
1955, and to Goro Shimura; Weil’s name is often added for a sharper formulation.
The early evidence was indirect. Curves with complex multiplication were known to
be modular through the work of Eichler and Shimura, and numerical checks
accumulated.

The proof came from outside. In the mid-1980s Frey saw that a solution of
Fermat’s equation would give a curve too unramified to be modular, and Ribet’s
level-lowering theorem of 1986 made the argument precise. Wiles announced the
semistable case in June 1993, repaired a gap with Taylor, and published in 1995.
Breuil, Conrad, Diamond and Taylor removed the semistable condition in 2001. The
method, modularity lifting, then proved more than the statement it was built for.

### The insight

The mechanism is the L-function. Attach to $E$ the Dirichlet series built from
its $a_{p}$, and to $f$ the series with the same coefficients; the theorem says
they are one series. Two facts finish the argument: an elliptic curve over
$\mathbb{Q}$ is determined up to isogeny by its L-function, by Faltings’ theorem
of 1983, and a normalised eigenform is determined by its coefficients. Matching
coefficients therefore forces the objects to coincide.

What makes the matching possible is a shared functional equation. Both series
satisfy one with the same conductor and the same gamma factors, and the converse
theorem of Hecke and Weil says that a Dirichlet series with the right functional
equation and continuation comes from a modular form. The conductor appears on
both sides, as level and as conductor.

### The demonstration

For $E:y^{2}+y=x^{3}-x^{2}-10x-20$, counting is finite: for each $x$ in the
field with $p$ elements the right side is a fixed element, and the quadratic in
$y$ has 0, 1 or 2 solutions. Including the point at infinity,

$$
a_{p}=p+1-\#E(\mathbb{F}_{p}).
$$

At $p=2$ the count is 5, so $a_{2}=-2$; at $p=3$ the count is 5, so $a_{3}=-1$;
at $p=5$ the count is 5, so $a_{5}=1$; at $p=7$ the count is 10, so $a_{7}=-2$;
at $p=13$ the count is 10, so $a_{13}=4$. Hasse’s bound $|a_{p}|\leq 2\sqrt{p}$
allows 2.83, 3.46, 4.47, 5.29 and 7.21 at those primes, none near the limit.

On the other side, the eta product

$$
\begin{aligned}
q\prod_{n\ge 1}(1-q^{n})^{2}(1-q^{11n})^{2}
={}& q - 2q^{2} - q^{3} + 2q^{4} + q^{5} + 2q^{6} - 2q^{7} + 0q^{8}\\
& - 2q^{9} - 2q^{10} + q^{11} - 2q^{12} + 4q^{13} + \cdots
\end{aligned}
$$

has coefficients $-2$, $-1$, $1$, $-2$ and $4$ at $q^{2}$, $q^{3}$, $q^{5}$,
$q^{7}$ and $q^{13}$, matching the counts. The curve has discriminant $-11^{5}$,
so its conductor is 11, which is also the level of the product; the two sides
agree on where the arithmetic degenerates as well as on the coefficients.

Five agreements are evidence, not proof. The theorem converts a finite match into
an identity of L-functions, and only the proof licenses that step.

### The significance

Modularity gave Fermat’s Last Theorem, the consequence usually named. The larger
one is the method: modularity lifting is now standard in the arithmetic of Galois
representations and is the prototype for results in the Langlands programme,
where the theorem is the case for two-dimensional representations.

There are corollaries about the numbers themselves. Hasse’s bound puts $a_{p}$ in
an interval of length $4\sqrt{p}$; the theorem shows that their distribution is
governed by a symmetry group. The Sato–Tate conjecture, proved for elliptic
curves over $\mathbb{Q}$ in the 2000s, says the normalised values $a_{p}/2\sqrt{p}$
follow a semicircle law. The statement never mentions modular forms; the proof
runs through them.

### The connections

**[091](#w091)** treats the functional equation of the zeta function; the
L-function of a modular form satisfies one of the same shape, and the converse
theorem turns that symmetry into modularity. **[094](#w094)** is Fermat’s Last
Theorem, whose proof is the famous application: the Frey curve would be
semistable, hence modular, hence impossible. **[096](#w096)** concerns
partitions, whose generating function is an eta product of the kind above.

### The reflection

The theorem does not say that curves are secretly analytic. It says the arithmetic
of a curve is exhausted by its L-function: curves with the same point counts at
every prime are isogenous, and every such sequence arises from a modular form.
What is ruled out is a curve whose arithmetic is not of this type. Numerical
agreement never ruled it out; the proof did.
