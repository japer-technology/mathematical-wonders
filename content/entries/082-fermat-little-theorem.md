---
id: 082
slug: fermat-little-theorem
title: Fermat’s little theorem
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
  latex: a^{p-1} \equiv 1 (\bmod p)
  source: a^{p-1} ≡ 1 (mod p)
  confidence: high
  notes: []
symbols:
  - symbol: p
    meaning: a prime modulus
    status: unverified
  - symbol: a
    meaning: an integer not divisible by p, the base of the power
    status: unverified
  - symbol: p − 1
    meaning: the exponent, equal to the number of nonzero residues modulo p
    status: unverified
  - symbol: ord_p(a)
    meaning: the least positive k for which a to the k is congruent to 1 modulo p
    status: unverified
  - symbol: (p−1)!
    meaning: the product of the nonzero residues, used in the permutation proof
    status: unverified
connection: "a prime modulus ↔ a fixed period in the powers of every base"
payoff: "The view that the theorem is a fact about the size of a finite group, not about powers"
connections:
  - '081'
  - '083'
  - '114'
sources:
  - fermat1640
  - euler1736
status: editorial-review
accessibility:
  spoken: A raised to the power p minus one is congruent to one modulo p, for a prime p that does not divide a.
  equations:
    - alt: Two to the twelfth power equals four thousand and ninety-six, which equals thirteen times three hundred and fifteen plus one.
      note: verifies the theorem at p equals thirteen and a equals two
    - alt: Three, six, two, five, one, four — the residues from one to six, each multiplied by three and reduced modulo seven, listed in a new order.
      note: shows the permutation of nonzero residues
    - alt: Two raised to the three hundred and fortieth power is congruent to one modulo three hundred and forty-one, although three hundred and forty-one is composite.
      note: the pseudoprime counterexample to the converse
  status: auto
editorial:
  imported: false
  word_count: 1015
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
    - the 1640 letter and Euler's 1736 proof are checked against secondary accounts; the letter should still be read against the Œuvres de Fermat and the 1736 paper against the Euler Archive before publication
    - 341 as the smallest base-2 pseudoprime and 561 as the smallest Carmichael number are verified against OEIS A001567 and A002997, but no printed source is in references.bib yet (recorded as crandall2005 in the bibliography)
    - the Leibniz manuscript proof rests on Mahnke, Bibliotheca Mathematica, series 3, volume 13, 1912 to 1913, pages 29 to 61, now recorded in references.bib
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

Modulo $7$ the powers of $3$ run $3,2,6,4,5,1$ and then repeat. Six
multiplications and the sequence is home, without anyone having asked it to
return. The stopping point is not a property of $3$; it is a property of $7$.
Change the base and the sequence changes, but for a prime modulus it always
comes back to $1$ within $p-1$ steps.

Fermat noticed this and said so in a letter, without proof. The statement
looks like a curiosity about powers. It is a statement about the size of a
finite group, and the group is the set of nonzero residues under
multiplication.

### The expression

The displayed congruence is a theorem with a hypothesis. Let $p$ be prime and
let $a$ be an integer not divisible by $p$; then $a^{p-1}\equiv1\pmod p$. Both
conditions are needed. If $p$ divides $a$ the left side is $0$ and the right
side is $1$, and the congruence fails.

An equivalent form drops the restriction: $a^p\equiv a\pmod p$ for every
integer $a$. The version with exponent $p-1$ is the one that generalises to
composite moduli, and the one that matters in computation, because for a base
not divisible by $p$ it allows the exponent to be reduced modulo $p-1$ without
changing the value.

### The meaning

The nonzero residues modulo a prime form a closed system under multiplication:
the product of two of them is again nonzero, since a prime cannot divide a
product without dividing a factor. The system is finite, with $p-1$ members.
The theorem says that every member has finite order, and that the order
divides $p-1$.

The last clause carries the weight. It does not say that $p-1$ is the least
exponent that works. Modulo $7$ the base $2$ returns to $1$ after three steps,
since $2^3=8\equiv1$, while the base $3$ needs all six. The theorem supplies a
ceiling, not an exact period, and the gap between the two is the subject of
primitive-root theory.

### The symbols

$p$ is a prime; the examples use odd primes, but $p=2$ is allowed and the
congruence then reads $a\equiv1\pmod2$ for odd $a$. $a$ is any integer not
divisible by $p$; it may be negative or larger than $p$, since only its
residue matters.

$p-1$ is the exponent, equal to the number of nonzero residues. The order of
$a$ modulo $p$, written $\operatorname{ord}_p(a)$, is the least positive $k$
with $a^k\equiv1$; the theorem says this $k$ divides $p-1$. The factorial
$(p-1)!$ appears in the proof and again in Wilson’s theorem.

### The discovery

Fermat stated the result in a letter of 1640 to Frénicle de Bessy and supplied
no proof. Euler published one in 1736, and Leibniz had left an equivalent
argument in manuscript, so priority depends on what counts as publication. The
name “little theorem” is a later label, introduced to distinguish it from the
statement now called Fermat’s Last Theorem, which is a different and far
harder claim.

The result became a template. Euler’s extension to composite moduli, and
Lagrange’s theorem on the order of a subgroup, both recast it as a statement
about a finite group rather than a trick with factorials.

### The insight

Multiply the $p-1$ nonzero residues by $a$ and reduce. The list that results
has $p-1$ entries, none of them zero, and no two equal: if $ax\equiv ay$ then
$a(x-y)\equiv0$, and since $a$ is invertible, $x\equiv y$. A list of $p-1$
distinct nonzero residues is therefore the whole set, in some order.

So the product of the list is unchanged. On one side it is $a^{p-1}(p-1)!$; on
the other it is $(p-1)!$. The factorial is invertible modulo $p$, because none
of its factors is divisible by $p$, so it cancels and leaves $a^{p-1}\equiv1$.
The theorem is a counting argument: multiplication by $a$ permutes a finite
set.

### The demonstration

Take $p=13$ and $a=2$. Direct computation gives $2^{12}=4096$, and

$$
2^{12}=4096=13\cdot315+1,
$$

so the remainder is $1$. The same check at $p=7$, $a=3$ gives
$3^6=729=7\cdot104+1$.

The permutation can be watched at $p=7$, $a=3$. The residues $1$ to $6$,
multiplied by $3$ and reduced, become

$$
3,\ 6,\ 2,\ 5,\ 1,\ 4,
$$

which is the original list in another order. Multiplying the six entries gives
$3^6\cdot6!$ on one side and $6!$ on the other. Since $6!=720\equiv6$, the
common factor cancels and $3^6\equiv1$.

The converse is false, and the failure is instructive. The number
$341=11\cdot31$ is composite, yet

$$
2^{340}\equiv1\pmod{341}.
$$

Such a number is a Fermat pseudoprime to base $2$. A primality test that
checks only this congruence accepts $341$, which is why practical tests use
several bases or a stronger condition.

### The significance

Repeated squaring makes $a^{p-1}\bmod p$ cheap even when $p$ has hundreds of
digits: about $\log_2 p$ multiplications rather than $p$ of them. That single
algorithmic fact puts the theorem inside every implementation of modular
exponentiation, and so inside RSA, Diffie–Hellman and the signature schemes
built on them.

It also gives the first primality test built on a congruence, and the first
demonstration that such a test can fail in a structured way. Carmichael
numbers are composite $n$ for which $a^{n-1}\equiv1$ for every $a$ coprime to
$n$, defeating the test at all bases at once; the smallest is
$561=3\cdot11\cdot17$. The repair is to test the stronger condition used in a
Miller–Rabin round, which the same group structure supplies.

### The connections

**[081](#w081)** supplies the notation and the arithmetic; without congruence
the theorem cannot be stated. **[083](#w083)** removes the restriction to
prime moduli by replacing $p-1$ with the count of residues coprime to $n$.
**[114](#w114)** explains why the exponent is $p-1$: the nonzero residues form
a group of that order, and Lagrange’s theorem says the order of any element
divides it.

### The reflection

The theorem is not really about primes. It is about what finite size does to
repeated multiplication: in a finite group some power of every element is the
identity, and the exponent can be bounded by the size of the group. Fermat’s
observation is the case where the group is the multiplicative group of a prime
field, whose size can be counted by inspection.