---
id: 083
slug: euler-theorem
title: Euler’s theorem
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
  latex: a^{\varphi (n)} \equiv 1 (\bmod n)
  source: a^{φ(n)} ≡ 1 (mod n)
  confidence: high
  notes: []
symbols:
  - symbol: n
    meaning: the modulus, a positive integer that need not be prime
    status: unverified
  - symbol: a
    meaning: an integer coprime to n
    status: unverified
  - symbol: φ(n)
    meaning: Euler’s totient, the number of residues from 1 to n that are coprime to n
    status: unverified
  - symbol: gcd(a, n)
    meaning: the greatest common divisor of a and n, required here to equal 1
    status: unverified
  - symbol: (ℤ/nℤ)×
    meaning: the multiplicative group of units modulo n, whose order is φ(n)
    status: unverified
  - symbol: λ(n)
    meaning: the Carmichael function, the least exponent valid for every unit at once
    status: unverified
connection: "a count of coprime residues ↔ the period of every unit"
payoff: "The exact price of generalising from primes to composite moduli: the exponent becomes the count of coprime residues"
connections:
  - '082'
  - '084'
  - '122'
sources:
  - euler1763
  - lagrange1770
  - rivest1978
status: editorial-review
accessibility:
  spoken: A raised to the power phi of n is congruent to one modulo n, whenever a and n share no common factor greater than one.
  equations:
    - alt: Three to the fourth power is eighty-one, which equals eight times ten plus one, so the remainder modulo ten is one.
      note: verifies the theorem at n equals ten and a equals three
    - alt: Seven to the two hundred and twenty-second power equals seven to the fourth power, all raised to the fifty-fifth power, times seven squared, which is congruent to one times forty-nine, hence nine modulo ten.
      note: exponent reduction using phi of ten equals four
  status: auto
editorial:
  imported: false
  word_count: 1035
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
    - euler1763 is confirmed as E271, Novi Commentarii, volume 8, pages 74 to 104, Theorem 11; the volume and page details should be recorded in references.bib
    - the Carmichael-exponent claim is verified against RFC 8017 (PKCS number 1 version 2.2), now recorded in references.bib
    - the Carmichael function itself is documented in Carmichael 1910, Bulletin of the AMS, volume 16, pages 232 to 238, now recorded in references.bib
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

Take the modulus $10$ and the four residues that share no factor with it:
$1,3,7,9$. Raise any of them to the fourth power and the last digit is $1$.
The pattern survives a modulus that is not prime, and the exponent is not
$n-1$ but the count of residues coprime to $n$. Euler’s theorem says this is
not an accident of the decimal system.

It is the general form of Fermat’s little theorem, and the generalisation
costs one condition: the base must be coprime to the modulus. Drop that
condition and the statement fails, as $6^4=1296$ shows modulo $10$.

### The expression

For $n\ge1$ and $\gcd(a,n)=1$, $a^{\varphi(n)}\equiv1\pmod n$. Here $\varphi$
is Euler’s totient function, counting the integers from $1$ to $n$ that are
coprime to $n$. The condition $\gcd(a,n)=1$ is exactly the condition that $a$
have a multiplicative inverse modulo $n$.

The exponent is a count, not a period. It is often not the least exponent that
works. Modulo $10$ the base $3$ has $3^4\equiv1$, and no smaller positive
power returns to $1$; the base $9$ has order $2$. The theorem offers one
exponent valid for every unit at once, which is what makes it useful.

### The meaning

The units modulo $n$, meaning the residues coprime to $n$, form a group under
multiplication, and $\varphi(n)$ is its size. Euler’s theorem says that
raising to the power $\varphi(n)$ acts as the identity on this group. In a
finite group of size $m$ the powers of any element cycle through a subgroup
whose size divides $m$, so the $m$-th power is the identity. That is the whole
content.

The restriction to units is what keeps the set closed. A residue sharing a
factor with $n$ cannot be inverted, and repeated multiplication may settle on
a fixed point: modulo $10$ the powers of $6$ are $6,6,6,\ldots$.

### The symbols

$n$ is a positive integer, the modulus; it need not be prime and need not be
squarefree. $a$ is an integer coprime to $n$. $\varphi(n)$ counts the residues
$k$ with $1\le k\le n$ and $\gcd(k,n)=1$; for a prime $p$ it equals $p-1$, and
for a product of distinct primes $pq$ it equals $(p-1)(q-1)$.

$(\mathbb{Z}/n\mathbb{Z})^{\times}$ is the group of units, of order
$\varphi(n)$. The notation $\lambda(n)$ below is the Carmichael function, the
least exponent that works for every unit simultaneously; it divides
$\varphi(n)$ and is sometimes strictly smaller.

### The discovery

Euler extended Fermat’s congruence to composite moduli in work published in
the 1760s, and the totient function is his. The symbol $\varphi$ is later than
the idea, and the name “Euler’s theorem” is later still. The extension was not
a casual generalisation: it required isolating the residues that behave well
under multiplication, which is the step that turns a fact about primes into a
fact about a group.

The modern proof is a one-line application of Lagrange’s theorem, which
recasts the statement as a fact about the order of a subgroup. The theorem
therefore has two readings, one in remainders and one in groups, and the
second is the one that travels.

### The insight

The mechanism is that the units form a finite group, and every element of a
finite group has finite order dividing the size of the group. Once that is
seen, Fermat’s theorem is the case $n=p$, Euler’s is the general case, and
both follow from a counting principle with no arithmetic in it.

The counting principle is short. The powers of $a$ form a subgroup whose size
is the order of $a$; the subgroup partitions the group into cosets of equal
size; so its size divides the whole. That divisibility is what supplies the
exponent.

### The demonstration

Modulo $10$ the units are $1,3,7,9$ and $\varphi(10)=4$. For $a=3$,

$$
3^4=81=8\cdot10+1,
$$

so the remainder is $1$. For $a=7$, $7^4=2401=240\cdot10+1$. The non-unit
$a=6$ shows the condition at work: $6^4=1296\equiv6$, not $1$.

Modulo $12$ the units are $1,5,7,11$ and $\varphi(12)=4$. The base $5$ gives
$5^4=625=52\cdot12+1$, again $1$. The base $2$ is not a unit, and
$2^4=16\equiv4$.

Modulo $14$ the units are $1,3,5,9,11,13$, so $\varphi(14)=6$, and
$3^6=729=52\cdot14+1$. Neither $12$ nor $14$ is prime, and $12$ is not even
squarefree; what the theorem requires is that the base be a unit, not that the
modulus have any particular shape.

The practical form of the theorem is exponent reduction. To find $7^{222}$
modulo $10$, write $222=4\cdot55+2$; then

$$
7^{222}=\left(7^{4}\right)^{55}\cdot7^{2}\equiv1\cdot49\equiv9\pmod{10},
$$

so the last digit is $9$. The exponent $222$ is never computed, only divided
by $\varphi(10)$.

With a larger modulus the saving is starker. Since $\varphi(100)=40$,
$3^{40}\equiv1\pmod{100}$, and $3^{1234}$ reduces to $3^{34}$, because
$1234=40\cdot30+34$. That residue is $69$, so the last two digits of
$3^{1234}$ are $69$.

### The significance

RSA is built on the theorem. Choose primes $p$ and $q$, set $n=pq$ and
$\varphi(n)=(p-1)(q-1)$, choose $e$ coprime to $\varphi(n)$, and publish $n$
and $e$. The private exponent $d$ satisfies $ed\equiv1\pmod{\varphi(n)}$, so
that $(m^e)^d=m^{ed}\equiv m$ for every message $m$ coprime to $n$. The case
where $m$ shares a factor with $n$ is handled by the Chinese remainder
theorem, checking the congruence modulo $p$ and modulo $q$ separately.
Security is believed to rest on the difficulty of factoring $n$, not on the
theorem.

A second consequence is sharper than the theorem itself. The exponent that
works for every unit need not be $\varphi(n)$; it can be the least common
multiple of the orders of the units, which is the Carmichael function
$\lambda(n)$. For an RSA modulus $\lambda(n)=\operatorname{lcm}(p-1,q-1)$,
which divides $\varphi(n)$ and is smaller whenever $p-1$ and $q-1$ share a
factor. Implementations that use $\lambda$ obtain the same correctness with a
shorter private exponent.

### The connections

**[082](#w082)** is the case $n=p$, since $\varphi(p)=p-1$. **[084](#w084)**
decomposes $\mathbb{Z}/n\mathbb{Z}$ into components modulo the prime powers,
and the unit group decomposes with it, which is how $\varphi$ is computed in
practice. **[122](#w122)** carries the same counting argument into finite
fields, whose multiplicative groups have order $q-1$ and are cyclic.

### The reflection

Euler’s theorem is a statement about the size of a group wearing the clothes
of a statement about remainders. The clothes are useful, because they make the
result computable. The group is what makes it true, and recognising the group
is what turns a trick into a method.