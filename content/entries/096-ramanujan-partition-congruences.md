---
id: '096'
slug: ramanujan-partition-congruences
title: Ramanujan partition congruences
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
  latex: 'p(5n+4)\equiv 0\ (\mathrm{mod}\ 5)'
  source: p(5n+4) ≡ 0 (mod 5), etc.
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: p(n)
    meaning: the number of partitions of the non-negative integer n, with p(0) taken as 1
    status: unverified
  - symbol: n
    meaning: a non-negative integer, indexing both the partition and the arithmetic progression
    status: unverified
  - symbol: m
    meaning: a prime modulus, in particular 5, 7 or 11
    status: unverified
  - symbol: k
    meaning: the index of a factor in the infinite products
    status: unverified
  - symbol: q
    meaning: the formal variable of a power series, equal to e to the power two pi i tau
    status: unverified
  - symbol: η(τ)
    meaning: the Dedekind eta function, q to the one twenty-fourth times the product of one minus q to the k
    status: unverified
  - symbol: r
    meaning: the rank of a partition, its largest part minus its number of parts
    status: unverified
connection: "partition counts ↔ vanishing residues modulo 5, 7 and 11"
payoff: "Three exact divisibility laws for partition counts, discovered by Ramanujan where no pattern was visible"
connections:
  - '022'
  - '081'
  - '095'
sources: []
status: editorial-review
accessibility:
  spoken: The number of partitions of five n plus four is always a multiple of five, and similar statements hold for seven and eleven with their own offsets.
  equations:
    - alt: The sum over n of p of five n plus four times q to the n equals five times the product over k of one minus q to the five k, all to the fifth power, divided by the product of one minus q to the k, all to the sixth power.
      note: Ramanujan’s identity that makes the factor five visible
    - alt: Five times the series one plus six q plus twenty-seven q squared plus ninety-eight q cubed plus three hundred and fifteen q to the fourth equals five plus thirty q plus one hundred and thirty-five q squared plus four hundred and ninety q cubed plus one thousand five hundred and seventy-five q to the fourth.
      note: coefficient comparison giving p of four, nine, fourteen, nineteen and twenty-four
  status: auto
editorial:
  imported: false
  word_count: 1297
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
    - the 1919 paper and the 1954 proof are checked (Proc. Camb. Philos. Soc. 19, 207-210; Proc. London Math. Soc. (3) 4, 84-106); Dyson's 1944 Eureka paper, Ono's 2000 Annals paper and Ahlgren and Boylan's 2003 Inventiones paper now recorded (added 2026-11-27)
    - the eta-product identity and its expansion are verified against computation (the coefficients 5, 30, 135, 490, 1575 match p(4) through p(24)), but the proof of the identity itself is not reproduced in the entry
    - the discovery section's Dyson sentence was corrected on 2026-11-27; the rank explains the 7 case, and only the 11 case needed the new statistic, the crank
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

The partitions of four are 4, 3 + 1, 2 + 2, 2 + 1 + 1 and 1 + 1 + 1 + 1, so
$p(4)=5$. At nine the count is 30, at fourteen 135, at nineteen 490, at
twenty-four 1575: every count at those indices is divisible by 5. The same
happens with 7 at 5, 12, 19 and 26, and with 11 at 6, 17 and 28. Partitions are
shapes, not multiples of anything, and the counts grow irregularly, with
$p(100)=190{,}569{,}292$. There is no visible reason for the number of shapes of
size $5n+4$ to be a multiple of 5, yet Ramanujan found three such laws.

### The expression

Three congruences hold for every integer $n\geq 0$: $p(5n+4)\equiv 0\pmod 5$,
$p(7n+5)\equiv 0\pmod 7$ and $p(11n+6)\equiv 0\pmod{11}$. Each says that the
partition count in one residue class modulo the prime is divisible by that prime.
The “etc.” of the source string covers more: there are further congruences modulo
powers of 5, 7 and 11, and later work found infinitely many for other moduli,
though not of this one-progression shape.

The three primes share a compact description: for $m=5,7,11$, the count
$p(n)$ is divisible by $m$ whenever $24n\equiv 1\pmod m$. The check is short:
$24\cdot 4=96\equiv 1$ modulo 5, $24\cdot 5=120\equiv 1$ modulo 7, and
$24\cdot 6=144\equiv 1$ modulo 11. The 24 is not decorative; it is the exponent
in the discriminant $q\prod(1-q^{n})^{24}$. The pattern stops at 13:
$24\cdot 6\equiv 1$ modulo 13, but $p(6)=11$ is not divisible by 13.

### The meaning

Partitions of $n$ are the integer points of a cone: non-increasing sequences of
positive integers summing to $n$. The count grows almost exponentially, and
nothing in the definition suggests periodicity.

The periodicity comes from the generating function. The identity
$\sum p(n)q^{n}=1/\prod(1-q^{k})$ turns counting into extracting coefficients of
a product, and a product can be manipulated modulo a prime. The key collapse is
$(1-q)^{m}\equiv 1-q^{m}\pmod m$, which follows from the binomial theorem because
every intermediate binomial coefficient is divisible by $m$. Applied to every
factor, it replaces $\prod(1-q^{k})^{m}$ by $\prod(1-q^{mk})$. The infinite
product, read modulo $m$, becomes sparse, and for 5, 7 and 11 the surviving
coefficients miss whole residue classes.

### The symbols

$p(n)$ is the number of partitions of the non-negative integer $n$, with $p(0)=1$
by convention. $n$ indexes both the partition and the arithmetic progression. $m$
is a prime modulus and $k$ indexes the infinite products. $q$ is a formal
variable, so the identity is between formal power series; $|q|<1$ makes it
converge analytically as well. $\eta(\tau)$ is the Dedekind eta function,
$q^{1/24}\prod(1-q^{k})$ with $q=e^{2\pi i\tau}$, and $r$ is the rank of a
partition, its largest part minus its number of parts.

### The discovery

Ramanujan published the three congruences in 1919, in a short paper on $p(n)$.
The patterns were found empirically in a table of values computed by MacMahon;
the paper supplies proofs by q-series identities. The discovery was inductive and
the justification deductive, and the two should not be confused.

The search for the reason became a programme. In 1944 Freeman Dyson, then an
undergraduate, defined the rank of a partition and observed that for $n=5m+4$
the ranks fall into five classes of equal size. He conjectured that the rank
would also explain the 7 case, and that a similar statistic — which he named
the crank — would explain the 11 case.
Atkin and Swinnerton-Dyer proved the rank conjecture in 1954; Andrews and Garvan
found the crank in 1988. In 2000 Ken Ono proved that for every prime $m\geq 5$
there are infinitely many congruences $p(An+B)\equiv 0\pmod m$.

### The insight

The mechanism is the collapse of the eta product modulo $m$. Since each factor
satisfies $(1-q^{k})^{m}\equiv 1-q^{mk}$, the whole product satisfies
$\prod(1-q^{k})^{m}\equiv\prod(1-q^{mk})$, which is the q-series form of
$\eta(\tau)^{m}\equiv\eta(m\tau)$. Dividing by that product leaves an identity in
which the coefficients of the relevant residue class carry an explicit factor
$m$. The divisibility is exact because the factor is present in an identity
between power series with integer coefficients, not inferred from numerical
evidence.

The exponent 24 enters here. The generating function is $q^{-1/24}/\eta(\tau)$,
so the arithmetic of the coefficients is tied to the residues of $24n$ modulo
$m$. For $m=5,7,11$ the class $24n\equiv 1$ is the one in which the factor $m$
survives. For $m=13$ the collapse still happens, but no factor 13 appears in the
resulting identity, and $p(6)=11$ shows it.

### The demonstration

Ramanujan’s identity for the 5 case is

$$
\sum_{n\ge 0} p(5n+4)q^{n}
= 5\,\frac{\prod_{k\ge 1}(1-q^{5k})^{5}}{\prod_{k\ge 1}(1-q^{k})^{6}}.
$$

The quotient on the right is a power series with integer coefficients, since it
is a ratio of series with constant term 1. Expanding it gives

$$
5\left(1+6q+27q^{2}+98q^{3}+315q^{4}+\cdots\right)
= 5+30q+135q^{2}+490q^{3}+1575q^{4}+\cdots,
$$

and the coefficients are $p(4)$, $p(9)$, $p(14)$, $p(19)$ and $p(24)$. The factor
5 is not cancelled by the quotient, so every coefficient on the left is a
multiple of 5. That proves the first congruence, conditional on the identity,
which is itself proved by manipulating eta products and is taken as a lemma
here.

The combinatorial witness is separate. The rank of a partition is its largest
part minus its number of parts. For $n=4$ the five partitions have ranks 3, 1, 0,
$-1$ and $-3$, one in each residue class modulo 5. For $n=9$ the thirty
partitions split into five classes of six. Atkin and Swinnerton-Dyer proved that
this holds for every $n=5m+4$, so the divisibility is visible in the objects, not
only in the generating function.

### The significance

Ramanujan’s three congruences are the visible part of a general phenomenon.
Ono’s theorem shows that congruences exist for every prime modulus at least 5, in
infinitely many progressions, though not the simple ones Ramanujan found. The
methods are those of modular forms of half-integral weight, a theory that grew
partly out of the attempt to understand $p(n)$.

There is a structural consequence too. Rademacher’s exact formula for $p(n)$ is a
convergent series whose terms come from the modular transformation of $\eta$. The
same transformation law produces the exact formula and the congruences, which is
why a sequence defined by counting shapes is governed by the arithmetic of a
lattice. The counts remain irregular; the residues do not.

### The connections

**[022](#w022)** introduces generating functions; the partition identity is the
standard case in which a combinatorial count becomes a coefficient, and the
congruences are what that translation buys. **[081](#w081)** sets out modular
arithmetic, the language in which the three statements are written.
**[095](#w095)** is the modularity theorem; the eta product above is a modular
form of weight 1/2, governed by the same transformation laws as the weight-2
forms there.

### The reflection

The congruences do not come from a formula for $p(n)$. They come from the
modularity of the generating function, which constrains coefficients without
computing them. A sequence can be unpredictable term by term and rigid in its
residues, and the rigidity belongs to the function, not the shapes being counted.
