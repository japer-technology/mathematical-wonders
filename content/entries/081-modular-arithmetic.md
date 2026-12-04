---
id: 081
slug: modular-arithmetic
title: Modular arithmetic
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
  latex: a \equiv b (\bmod n)
  source: a ≡ b (mod n)
  confidence: high
  notes: []
symbols:
  - symbol: a
    meaning: an integer whose residue is under discussion
    status: verified
  - symbol: b
    meaning: a second integer, congruent to a exactly when n divides a minus b
    status: verified
  - symbol: n
    meaning: the modulus, a positive integer that fixes the congruence
    status: verified
  - symbol: k
    meaning: the integer witness in the equation a minus b equals k times n
    status: verified
  - symbol: u, v
    meaning: a second pair of integers used to show that congruent inputs give congruent outputs
    status: verified
  - symbol: ℤ/nℤ
    meaning: the ring of residue classes modulo n, with addition and multiplication inherited from the integers
    status: verified
connection: "a remainder on division ↔ a finite ring in which arithmetic still works"
payoff: "The exact boundary of the quotient trick: addition and multiplication survive discarding quotients, division works only for divisors coprime to the modulus"
connections:
  - '084'
  - '082'
  - '096'
sources:
  - gauss1801
status: editorial-review
accessibility:
  spoken: A is congruent to b modulo n, which means that n divides the difference a minus b.
  equations:
    - alt: Forty-seven plus twenty-five equals seventy-two, which is six times twelve, and the sum of the residues eleven and one also equals twelve.
      note: shows that addition respects the congruence
    - alt: Eleven hundred and seventy-five equals twelve times ninety-seven plus eleven, so the product of forty-seven and twenty-five leaves remainder eleven modulo twelve.
      note: shows that multiplication respects the congruence
  status: auto
editorial:
  imported: false
  word_count: 1206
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
    - checked in verification wave - the congruence notation, its reflexivity and transitivity, the residue classes and the compatibility of addition and multiplication were verified against the Clarke translation of the Disquisitiones Arithmeticae (articles 1-8); the worked arithmetic in the demonstration was recomputed independently
    - the ISBN-10 check-digit claim is correct as mathematics (the weights one through ten are all coprime to eleven, and adjacent weights differ by one) but still lacks a standards reference in research/references.bib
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

Eleven and forty-seven are different numbers. For every question about
multiples of twelve they answer alike, because both leave remainder eleven. A
congruence is a deliberate loss of information: the quotient is discarded and
only the remainder kept. What makes the loss worth making is that addition and
multiplication survive it. A calculation on two small remainders gives the
remainder of the same calculation on the original numbers, however large those
were.

That survival is not automatic. It is a property of the map that winds the
number line into a circle of circumference $n$, and it fails for division
whenever the divisor shares a factor with $n$. Where exactly it holds, and
where it stops, is the whole content of the idea.

### The expression

The displayed relation is a definition rather than an equation to be solved.
It asserts that $n$ divides the difference $a-b$, and the notation for that
assertion is $a\equiv b \pmod n$. Three integers are involved: two numbers and
a modulus. The modulus must be a positive integer. The case $n=1$ is legal but
degenerate: every integer is then congruent to every other.

Read as a relation, $\equiv$ is an equivalence relation: it is reflexive,
symmetric and transitive. It therefore partitions the integers into residue
classes, one for each remainder $0,1,\ldots,n-1$. Read as an operation, “mod”
returns the least non-negative member of a class. The two readings share a
symbol and are routinely confused; the relation is the older and the one used
here.

### The meaning

Picture the integers wound around a circle marked at $n$ equally spaced
points. Counting forward past $n$ returns to the start. Two integers that land
on the same mark are congruent, and arithmetic on the circle is arithmetic on
remainders.

The picture earns its keep because of what it preserves. If $a$ and $u$ land
together, and $b$ and $v$ land together, then $a+b$ and $u+v$ land together,
and $ab$ and $uv$ land together. Any member of a class may replace any other
without changing the answer. That is what allows a machine with thirty-two-bit
words to add without checking for overflow: the hardware is performing
arithmetic on a circle of circumference $2^{32}$.

### The symbols

$a$ and $b$ are integers, not necessarily positive; negative numbers have
residue classes too, and $-1\equiv11\pmod{12}$. $n$ is the modulus, a positive
integer fixed for the discussion. $k$ is the integer witness in the
definition, so that $a-b=kn$.

$\mathbb{Z}/n\mathbb{Z}$ is the set of residue classes with addition and
multiplication inherited from the integers; it is a commutative ring with
identity. The notation $\gcd(a,n)$ appears below. When $\gcd(a,n)=1$ the class
of $a$ has a multiplicative inverse, and a congruence may be divided by $a$.

### The discovery

Gauss gave the notation its modern form in the Disquisitiones Arithmeticae of
1801. The symbol $\equiv$ and the parenthetical “mod” are his. The underlying
ideas are older: remainder problems with several divisors appear in Chinese
sources, and Fermat and Euler both worked with remainders without a notation
for them.

The split between the relation and the operator is later still, and belongs to
computation as much as to mathematics: programming languages needed a function
returning a remainder and took the same word for it. The notation, at least,
has a date and an author.

### The insight

The mechanism is compatibility. The map that sends an integer to its remainder
is not injective and cannot be inverted, but it commutes with addition and
multiplication. Whenever a map commutes with the operations, an equation
between large objects becomes an equation between their images, and the images
are finite.

That is why a congruence can be checked by computing with small numbers, and
why the failure of compatibility matters. Division is not an operation of
$\mathbb{Z}/n\mathbb{Z}$; it is multiplication by an inverse, and an inverse
exists only for classes coprime to $n$. Once that condition fails, the map
stops carrying division across and cancellation becomes invalid.

### The demonstration

Work modulo $12$. Since $47-11=36=3\cdot12$, the integers $47$ and $11$ are
congruent modulo $12$. Add $25$, which leaves remainder $1$. The sum is a
multiple of $12$, and the residues agree:

$$
47+25=72=6\cdot12,\qquad 11+1=12\equiv0\pmod{12}.
$$

Multiplication behaves the same way. Here $47\cdot25=1175$, and

$$
1175=12\cdot97+11,
$$

so the product is congruent to $11$, matching $11\cdot1=11$.

A larger instance shows the use. The product $1234\cdot5678$ equals
$7\,006\,652$. Summing digits reduces an integer modulo $9$, because
$10\equiv1$: $1234$ gives $10\equiv1$ and $5678$ gives $26\equiv8$, so the
product must be congruent to $8$ modulo $9$. The digit sum of $7\,006\,652$ is
$26$, also congruent to $8$. The check does not prove the multiplication, but
it catches most single-digit slips cheaply.

Cancellation is where the structure shows its edge. Modulo $12$, $2\cdot3=6$
and $2\cdot9=18$, and $18-6=12$, so the two products are congruent. Cancelling
the common factor would give $3\equiv9$, which is false. The factor $2$ shares
a divisor with the modulus and has no inverse. For a coprime factor,
cancellation is safe: $5\cdot5=25\equiv1$, so $5$ is its own inverse modulo
$12$, and multiplication by $5$ can be undone.

### The significance

Congruences turn divisibility questions into equations in a finite ring, and
that conversion is the working method of computational number theory. A
checksum is the simplest case. The older ISBN-10 standard chooses its tenth
digit so that a weighted sum of the ten digits is $0$ modulo $11$, which
detects any single mistyped digit and any swap of two adjacent digits.

At larger scale the same idea underlies hashing, linear congruential
generators and the arithmetic inside RSA, where every operation is performed
modulo a product of two primes. A residue modulo $n$ needs about $\log_2 n$
bits, so the numbers in a long computation never outgrow the modulus.

The algebraic reading matters as much as the computational one. Once
$\mathbb{Z}/n\mathbb{Z}$ is available, divisibility becomes a question about
the structure of a finite ring, and the Chinese remainder theorem splits that
ring into simpler factors.

### The connections

**[084](#w084)** uses the congruence relation as its language: the Chinese
remainder theorem says that a system of congruences with pairwise coprime
moduli has exactly one solution modulo their product, which is a statement
about the ring $\mathbb{Z}/n\mathbb{Z}$. **[082](#w082)** is the first
substantial theorem stated entirely in congruences, and its proof is an
argument about the nonzero classes. **[096](#w096)** applies the same
vocabulary to a finer question, the residues of the partition function, where
Ramanujan found that the partition number of $5n+4$ is always divisible by
$5$.

### The reflection

A congruence is exact arithmetic on a quotient, not an approximation. The
remainder is what survives when the quotient is forgotten, and the survival of
addition and multiplication is a theorem rather than a convention. What fails
— division by a non-unit — fails for a reason that can be stated, and that
statement is where ring theory begins.