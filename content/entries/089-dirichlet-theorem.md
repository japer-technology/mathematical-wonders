---
id: '089'
slug: dirichlet-theorem
title: Dirichlet’s theorem
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: mixed
  latex: \gcd (a,d)=1 \Rightarrow \text{infinitely many primes} a+nd
  source: gcd(a,d)=1 ⇒ infinitely many primes a+nd
  confidence: medium
  notes:
    - 'left in math mode as variables: nd'
symbols:
  - symbol: a
    meaning: the residue class that the primes are required to occupy, an integer coprime to d
    status: unverified
  - symbol: d
    meaning: the modulus of the progression, a positive integer
    status: unverified
  - symbol: n
    meaning: the non-negative index in the progression a plus n d
    status: unverified
  - symbol: p
    meaning: a prime number, the object being counted
    status: unverified
  - symbol: gcd(a,d)
    meaning: the greatest common divisor of a and d, required to equal one
    status: unverified
  - symbol: φ(d)
    meaning: Euler’s totient, the number of residue classes modulo d that are coprime to d
    status: unverified
  - symbol: χ
    meaning: a Dirichlet character modulo d, a multiplicative function that is periodic with period d
    status: unverified
  - symbol: L(s,χ)
    meaning: the Dirichlet L-series formed from a character, the analytic object whose behaviour at s equals one drives the proof
    status: unverified
  - symbol: P
    meaning: the product of the primes in the supposed finite list used in the elementary argument
    status: unverified
  - symbol: k
    meaning: the number of primes in that supposed finite list
    status: unverified
connection: "a residue class modulo d ↔ infinitely many primes inside it"
connections:
  - '081'
  - '090'
  - '006'
sources: []
status: draft
accessibility:
  spoken: If a and d have no common factor greater than one, then the numbers a, a plus d, a plus two d, and so on, contain infinitely many prime numbers.
  equations:
    - alt: N equals four times the product of the listed primes, minus one, which is congruent to three modulo four.
      note: the constructed number in the elementary proof for primes three modulo four
    - alt: One minus one third plus one fifth minus one seventh, continuing without end, equals pi divided by four.
      note: the value at one of the Dirichlet L-series modulo four
  status: auto
editorial:
  imported: false
  word_count: 1139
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
    - the 1837 date and the description of Dirichlet’s introduction of characters rest on secondary sources recorded in research/references.bib (added 2026-11-27)
    - the statement that the case of modulus four can be settled elementarily needs checking against a standard textbook treatment
    - the prime counts modulo four at each range should be recomputed independently of the script used here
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

List the primes in two columns according to their remainder on division by four.
The first column begins 5, 13, 17, 29, 37, 41; the second begins 3, 7, 11, 19,
23, 31. Neither column empties, and neither thins away to nothing. This is not
obvious. A residue class is a rigid linear pattern, and the primes are the
numbers that escape every such pattern, so one expects the classes to be filled
unevenly, and over a short range they are. Dirichlet proved that every admissible
class receives an infinite share.

### The expression

The statement is an implication with a universal quantifier: for every positive
integer $d$ and every integer $a$ with $\gcd(a,d)=1$, the progression
$a,\,a+d,\,a+2d,\dots$ contains infinitely many primes. It is a theorem, proved
in 1837, not a conjecture and not an asymptotic formula. The hypothesis is
exactly what the conclusion needs. If $a$ and $d$ share a factor $g>1$, then
every term $a+nd$ is divisible by $g$, so at most one term can be prime, namely
$g$ itself when $g$ is prime. When the hypothesis holds, no term has a fixed
divisor, and the progression is free to contain primes indefinitely.

### The meaning

The theorem is a statement about how the primes are spread across residue
classes, not about individual primes. Among the $\varphi(d)$ classes coprime to
$d$, none is singled out: each contains infinitely many primes, and each carries
the same Dirichlet density, $1/\varphi(d)$, meaning that the primes are shared
equally when each is weighted by $1/p$. The mental picture is a sieve that has
already removed the classes sharing a factor with $d$. The theorem does not say
which terms are prime, and it gives no bound on where the first prime of a class
appears.

### The symbols

$a$ is the residue class, and $d$ is the modulus. The index $n$ runs through the
non-negative integers, so $a+nd$ is the general term. $\gcd(a,d)$ is the greatest
common divisor, and the hypothesis is that it equals $1$. $\varphi(d)$ counts the
classes coprime to $d$, hence the number of progressions the theorem covers for a
given modulus. A character $\chi$ is a multiplicative function on the integers,
periodic with period $d$ and zero on classes sharing a factor with $d$. The
series $L(s,\chi)=\sum\chi(n)n^{-s}$ is the analytic object built from it, and
$p$ always denotes a prime.

### The discovery

Dirichlet proved the theorem in 1837 by inventing the instrument that still
carries his name: characters of the multiplicative group modulo $d$, and the
series formed from them. The proof needs one arithmetic input that is not
obvious, that $L(1,\chi)$ is nonzero for every non-principal character. Special
cases had been handled earlier by Euclid-style arguments, and the case $d=4$ can
still be settled that way, as the demonstration shows. The general case resisted
elementary treatment because a residue class is not a multiplicative set; the
characters express its indicator as a finite sum of multiplicative functions.

### The insight

The one idea is that a residue class can be isolated by averaging characters. The
indicator of $n\equiv a\pmod d$ is
$(1/\varphi(d))\sum_\chi\bar\chi(a)\chi(n)$. Apply this to the primes and take
logarithms of Euler products:
$\log L(s,\chi)=\sum_p\sum_k\chi(p)^k/(k\,p^{ks})$. For the principal character
the sum grows like $\log(1/(s-1))$ as $s\to1$. For every other character,
$L(1,\chi)\neq0$ keeps $\log L(s,\chi)$ bounded. The principal term survives, the
others cannot cancel it, and the sum over primes in the class diverges. That
gives infinitely many primes in the class, and the stronger fact that the sum of
their reciprocals diverges too.

### The demonstration

Take $d=4$ and $a=3$. Suppose that $p_1,\dots,p_k$ are all the primes congruent
to $3$ modulo $4$, and set

$$
N=4p_1p_2\cdots p_k-1\equiv3\pmod4.
$$

At least one prime factor of $N$ is congruent to $3$ modulo $4$, since a product
of numbers all congruent to $1$ would be congruent to $1$. That factor is not
among the $p_i$, because $N\equiv-1\pmod{p_i}$ for each $i$. The list was
therefore incomplete, and there are infinitely many primes congruent to $3$
modulo $4$.

For $a=1$ the argument needs one more fact. Suppose that $p_1,\dots,p_k$ are all
the primes congruent to $1$ modulo $4$, and set $M=(2P)^2+1$, where
$P=p_1p_2\cdots p_k$. Any odd prime $q$ dividing $M$ satisfies
$(2P)^2\equiv-1\pmod q$, so $-1$ is a quadratic residue modulo $q$. By Euler’s
criterion this forces $q\equiv1\pmod4$. And $q$ is new, since
$M\equiv1\pmod{p_i}$ for every $i$. So infinitely many primes are congruent to
$1$ modulo $4$ as well.

The analytic mechanism is visible even here. The character modulo $4$ is $1$ on
$1$, $-1$ on $3$ and $0$ on the even numbers, and its series at $1$ is the
Leibniz series

$$
1-\frac13+\frac15-\frac17+\cdots=\frac{\pi}{4},
$$

which is nonzero. That nonvanishing is exactly the input the general proof needs;
the two elementary arguments reach the same conclusion by other means.

The counts show how the classes fill. Up to $100$ the split is $11$ and $13$ in
favour of the class $3$; up to $1000$ it is $80$ and $87$; up to one million,
$39175$ and $39322$. The second class leads at every range
computed. That is an empirical observation, not a theorem, and both classes are
infinite regardless.

### The significance

Dirichlet’s theorem is the founding result of analytic number theory. It
introduced characters and $L$-series, and its argument, a finite group acting on
the primes through a multiplicative function, became the template for the prime
number theorem in arithmetic progressions and for later density theorems. It also
supplies concrete guarantees. Because infinitely many primes are $1$ modulo $4$,
the congruence $x^2\equiv-1$ is solvable modulo infinitely many primes, which is
not something a finite search could establish.

Dirichlet’s theorem gives infinitude; the stronger statement that each class
receives its due share of the primes below $x$ came later, with the prime number
theorem in arithmetic progressions. That quantitative form is what a computation
uses when it needs a prime in a prescribed class and wants to know how many
candidates to expect.

### The connections

**[081](#w081)** supplies the arithmetic of residue classes, the setting in which
the question is posed. **[090](#w090)** is the Euler product; Dirichlet’s proof
replaces each factor by a character-twisted version, and the argument turns on
the value of the resulting series at $s=1$. **[006](#w006)** proves that there
are infinitely many primes at all, which is the case $d=1$ of Dirichlet’s
theorem, and the elementary arguments above are its direct descendants.

### The reflection

The hypothesis $\gcd(a,d)=1$ is the exact boundary of the theorem, and the proof
shows why: the admissible classes are the units of a finite ring, and their
characters are what remain after the non-units are removed. Dirichlet added no
stronger sieve. He found a way of averaging over the classes so that the primes
could be counted one class at a time, and that averaging has been extended
repeatedly and never replaced.
