---
id: 085
slug: wilson-theorem
title: Wilson’s theorem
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
  latex: '(p-1)!\equiv-1\ (\mathrm{mod}\ p)\iff p\ \text{prime}\ (p>1)'
  source: (p-1)! ≡ -1 (mod p) iff p is prime
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: p
    meaning: a prime; the interesting case is odd p
    status: unverified
  - symbol: (p−1)!
    meaning: the product of the integers from 1 to p minus 1, that is, of all nonzero residues
    status: unverified
  - symbol: n
    meaning: an integer greater than 1, tested in the converse direction
    status: unverified
  - symbol: a^{-1}
    meaning: the multiplicative inverse of a modulo the stated modulus
    status: unverified
  - symbol: x
    meaning: a nonzero residue, in the pairing argument
    status: unverified
connection: "a factorial modulo p ↔ the definition of primality"
payoff: "An exact characterisation: the congruence holds for primes and fails for every composite, so primality is a property of the residue system"
connections:
  - '082'
  - '081'
  - '086'
sources: []
status: editorial-review
accessibility:
  spoken: The factorial of p minus one is congruent to minus one modulo p exactly when p is a prime number greater than one.
  equations:
    - alt: Six factorial equals seven hundred and twenty, which equals seven times one hundred and two plus six, so the remainder modulo seven is six, the same as minus one.
      note: verifies the theorem at p equals seven
  status: auto
editorial:
  imported: false
  word_count: 1108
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
    - "the list of known Wilson primes is verified against Costa, Gerbicz and Harvey, Math. Comp. 83 (2014) 3071-3091 (doi:10.1090/S0025-5718-2014-02800-7): only 5, 13 and 563, with none below 2 times 10 to the 13; a bibliography entry is still to be added"
    - the Leibniz manuscript attribution rests on Dickson's History of the Theory of Numbers (1919), which dates a Leibniz manuscript of the observation to 1682; a bibliography entry is still to be added
    - the Berlin volume carrying Lagrange's proof is dated 1771 and appeared in print in 1773; the display dates are kept, but the print year deserves a footnote in the entry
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

Seven is prime, and $6!=720$ leaves remainder $6$ modulo $7$ — that is, $-1$.
Six is composite, and $5!=120$ leaves remainder $0$ modulo $6$. The factorial
of $p-1$ apparently knows whether $p$ is prime, and it knows in the sharpest
way: the congruence holds for primes and fails for every composite modulus.

That is a characterisation, not merely a test. Both directions are true, so
the congruence is logically equivalent to primality. It is also useless as a
practical test, since computing $(n-1)!$ costs more than trial division. Its
value is theoretical: it exhibits primality as an arithmetic property of the
residue system rather than a statement about divisors.

### The expression

The source is a verbal statement with two directions, and both are needed.
First: if $p$ is prime then $(p-1)!\equiv-1\pmod p$. Second: if $n>1$ is an
integer and $(n-1)!\equiv-1\pmod n$, then $n$ is prime.

The restriction $n>1$ is not decoration. Modulo $1$ every integer is congruent
to every other, so the congruence holds and $1$ is not prime; without the
restriction the converse fails. At the other end $p=2$ is covered, since
$1!=1\equiv-1\pmod2$: the two residues differ by $2$.

The symbol $-1$ denotes the residue $p-1$, not a negative integer. The
congruence is a statement about a product of $p-1$ factors, each of which is a
unit modulo $p$.

### The meaning

Among the nonzero residues modulo $p$, multiplication by a residue either
moves it or fixes it. The residues that are their own inverses solve
$x^2\equiv1$, and modulo a prime there are exactly two, $1$ and $-1$.
Everything else comes in pairs $\{x,x^{-1}\}$ whose product is $1$.

So the product of all $p-1$ residues is the product of the self-inverse ones,
since each pair contributes $1$. That product is $-1$. The factorial is the
same product written in increasing order. The theorem describes the shape of
the multiplication table, not the size of $720$.

### The symbols

$p$ is a prime; the interesting case is odd $p$, where $1$ and $-1$ are
distinct residues. $(p-1)!$ is the product $1\cdot2\cdots(p-1)$, which is the
product of every nonzero residue modulo $p$.

$n$ is the integer tested in the converse direction. The notation $a^{-1}$
means the multiplicative inverse of $a$ modulo the modulus in question, which
exists exactly when $\gcd(a,n)=1$. The expression $p-1$ also names the residue
$-1$; the two readings are the same integer modulo $p$, which is the point of
the theorem.

### The discovery

Edward Waring published the statement in 1770 in his Meditationes Algebraicae
and attributed it to John Wilson, a former student of his at Cambridge. Wilson
seems not to have proved it. Lagrange supplied proofs of both directions in
1771, which is why the result is sometimes called the Wilson–Lagrange theorem.
Leibniz’s unpublished papers are said to contain the observation, which would
put it a century earlier.

The converse is the part that makes the statement a characterisation, and it
is often the part omitted in retellings. Without it the result is a property
of primes; with it, the property defines them.

### The insight

The mechanism is an involution. The map $x\mapsto x^{-1}$ on the nonzero
residues pairs each element with its inverse. The only elements left unpaired
satisfy $x=x^{-1}$, that is $x^2\equiv1$. Modulo a prime, $x^2-1=(x-1)(x+1)$
has exactly two roots, because a prime cannot divide a product without
dividing a factor.

Hence the product of all the residues is the product of the fixed points,
which is $-1$. The same argument works in any finite abelian group with a
single element of order two; what is special to the prime case is that the
roots of $x^2=1$ are so few.

### The demonstration

For $p=7$ the residues pair as $1\cdot6\equiv-1$, $2\cdot4=8\equiv1$ and
$3\cdot5=15\equiv1$. Multiplying the three results gives $-1$. Directly,

$$
6!=720=7\cdot102+6\equiv-1\pmod7,
$$

so the remainder is $6$, which is $-1$ modulo $7$.

For a composite modulus the factorial collapses. Modulo $6$ the product
$5!=120$ is a multiple of $6$ and the remainder is $0$. Modulo $9$,
$8!=40320=9\cdot4480$, again $0$. The reason is structural. A composite $n>4$
is either $n=ab$ with $1<a<b<n$, in which case both factors occur separately
among the factors of $(n-1)!$, or $n=p^2$ with $p\ge3$, in which case $p$ and
$2p$ both occur and $p^2$ divides the product. The case $n=4$ escapes that
argument and fails directly: $3!=6\equiv2\pmod4$.

A generalisation due to Gauss replaces the factorial by the product of the
units. That product is $-1$ modulo $n$ exactly for $n=1,2,4,p^k,2p^k$ with $p$
an odd prime, and $+1$ otherwise. Modulo $8$ the units are $1,3,5,7$ and their
product is $105\equiv1$. Modulo $9$ the units are $1,2,4,5,7,8$ and their
product is $2240=9\cdot248+8\equiv-1$.

### The significance

As a primality test the theorem is exact and useless: $(n-1)!$ has about
$n\log n$ digits, so the cost grows faster than any polynomial in the input
size. Its value is structural. It gives an exact characterisation of primes by
a congruence and became the model for later ones. The gap between exactness
and efficiency is why primality testing developed on a separate track, through
Fermat’s congruence, Miller–Rabin rounds, and at last a deterministic
polynomial-time test.

Its proof technique is reused more often than its statement. The pairing
argument gives the supplementary law $(-1/p)=(-1)^{(p-1)/2}$ of quadratic
reciprocity, and Gauss’s combinatorial proofs of reciprocity run through the
same pairing of residues. The theorem also defines a rare family of primes:
$p$ is a Wilson prime when $p^2$ divides $(p-1)!+1$, and the only known
examples are $5$, $13$ and $563$.

### The connections

**[082](#w082)** shares the group of nonzero residues and a proof by permuting
it. **[081](#w081)** is the congruence language in which the statement is
written. **[086](#w086)** uses Wilson’s theorem to derive the supplementary
law for $(-1/p)$, and its reciprocity proofs pair residues exactly as above.

### The reflection

Wilson’s theorem says that the residue $-1$ is forced by the multiplication
table of a prime field, and that the forcing is exact enough to characterise
primes. The characterisation is of no computational use, which is the point:
primality has many equivalent definitions, and the work lies in finding one
that can be checked quickly.