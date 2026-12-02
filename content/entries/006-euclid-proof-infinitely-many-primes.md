---
id: '006'
slug: euclid-proof-infinitely-many-primes
title: Euclid’s proof of infinitely many primes
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - numbers
  - proof
  - infinity
expression:
  kind: math
  latex: N = p_{1}p_{2}\cdot \cdot \cdot p_{n} + 1
  source: N = p₁p₂···pₙ + 1
  confidence: high
  notes: []
symbols:
  - symbol: N
    meaning: the integer formed by multiplying a finite list of primes and adding one
    status: unverified
  - symbol: p₁, …, pₙ
    meaning: the distinct primes in the finite list, taken in increasing order
    status: unverified
  - symbol: pᵢ
    meaning: the i-th prime of the list, where the index i runs from 1 to n
    status: unverified
  - symbol: n
    meaning: the number of primes in the list, a natural number at least one
    status: unverified
  - symbol: S
    meaning: an arbitrary finite set of primes, used to state the general step
    status: unverified
  - symbol: q
    meaning: a prime divisor of N, which the argument shows lies outside S
    status: unverified
connection: "a finite list of primes ↔ a prime that the list omits"
payoff: "The realisation that a congruence trick about remainders doubles as the template for Cantor's diagonal argument"
connections:
  - '005'
  - '004'
  - '089'
sources: []
status: editorial-review
accessibility:
  spoken: For any finite list of distinct primes, the product of the list plus one has a prime factor that is not on the list.
  equations:
    - alt: Thirty thousand and thirty-one equals fifty-nine multiplied by five hundred and nine.
      note: factorisation of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1141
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
    - "Book IX, Proposition 20 was checked against Heath's translation (euclid1908): the proposition reads 'Prime numbers are more than any assigned multitude of prime numbers', takes the least number measured by the assigned primes, adds a unit, and separates the prime and composite cases, so the entry's least-common-multiple wording is confirmed"
    - the worked numbers were recomputed; 2 times 3 times 5 times 7 times 11 times 13 equals 30030, 30031 equals 59 times 509, and 3, 7, 31, 211, 2311 are prime while 30031 is composite
    - the comparison with Cantor's diagonal argument and Turing's computable functions remains an editorial judgement and needs mathematical review
    - the bound q at most N and the n log n scale of the prime number theorem rest on standard results (hadamard1896); Bertrand's postulate is cited from the recorded bibliography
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

Take any finite list of primes. Multiply them and add one. The result leaves
remainder one on division by every prime on the list, so none of them divides
it, and its prime factors must come from outside. A finite collection of
primes has been used to exhibit a prime that the collection does not contain.

The proof runs in a few lines and needs nothing beyond division with
remainder. What repays attention is the shape of its conclusion. It does not
name the missing prime or say how to find it. It says
that no list can be complete, and it establishes that by arithmetic performed
on the list itself.

### The expression

$N = p_1p_2\cdots p_n + 1$ is a construction, not an identity. Read from left
to right, it multiplies a finite list of primes and adds one.
The right-hand side is a recipe; the left-hand side names its output. Nothing
is asserted equal to anything already known.

Two conditions work quietly. The primes must be distinct, so that the product
is their least common multiple; Euclid’s version uses that multiple, which
for distinct primes is the same number. The list must be finite, since $n$ is
a natural number. Nothing claims that $N$ is prime: only that it has a prime
factor outside the list.

### The meaning

A product of primes is a number that each of those primes divides. Adding one
moves it off that position by the smallest step available: every $p_i$
divides the product, and none divides $N$, because $N$ minus the product is
$1$ and no prime divides $1$.

The image is a wall and a single pace beyond it. The listed primes account
for every factor of the product; the plus one puts the new number where none
of them can reach. Any factorisation of $N$ must draw on primes the list
never mentioned, and the argument does not need to know which. It needs one
fact: every integer above one has a prime factor, which is the existence half
of the fundamental theorem of arithmetic and not its uniqueness.

### The symbols

$p_1,\ldots,p_n$ are distinct primes, listed in increasing order by
convention, with $n$ a natural number at least $1$. The index $i$ runs from
$1$ to $n$. $N$ is the integer produced, and it exceeds every $p_i$ because
the product is at least $2$. The string $p_1p_2\cdots p_n$ denotes a product,
not a decimal numeral. The congruence $N \equiv 1 \pmod{p_i}$ is the compact
form of the remainder claim, and the front-matter table records each symbol.

### The discovery

The earliest surviving proof is Euclid’s, in Book IX of the Elements,
Proposition 20. Its wording differs from the modern one. Euclid does not say
that the primes form an infinite set; he says that prime numbers are more
than any assigned multitude, takes the least number measured by the assigned
primes, adds a unit, and then separates two cases according to whether the
result is prime or composite. The hypothesis of a completed infinity is
avoided; the conclusion refuses every proposed bound.

Whether Euclid was first cannot be settled from the surviving record. His
version became the standard one, the modern reductio is a later repackaging,
and the integers obtained by iterating the construction are called Euclid
numbers.

### The insight

The mechanism is a congruence. Rather than ask which primes divide $N$, the
proof fixes the remainder of $N$ modulo each listed prime, and that remainder
is $1$ every time. Remainders survive subtraction, so a prime dividing both
$N$ and the product would divide their difference, which is $1$.

A question about factorisation has become a question about residues modulo
finitely many primes, and the answer arrives without any factoring. The same
move, building an object from a list that the list cannot account for,
reappears in Cantor’s diagonal argument. The resemblance is structural rather
than genealogical: both refuse a claimed enumeration by producing a witness
against it.

### The demonstration

Run the construction on the first six primes. Their product is
$2\cdot3\cdot5\cdot7\cdot11\cdot13 = 30030$, so $N = 30031$. Division by
each listed prime leaves remainder one. Yet

$$
30031 = 59 \times 509,
$$

and both factors are prime. Neither is on the list. The construction has
produced two new primes rather than one, and it produced them without a
search.

The first five numbers of this primorial form are prime themselves: $3$, $7$,
$31$, $211$, $2311$. The sixth is the composite above. Hence the conclusion
concerns a prime factor rather than $N$: the construction sometimes yields a
prime and sometimes not, and the argument is unaffected.

The general step, stated in full. Let $S$ be a finite set of primes and
put $N = \prod_{p \in S} p + 1$. Since $N > 1$, it has a prime divisor $q$.
For each $p \in S$, the prime $p$ divides the product, so if it also divided
$N$ it would divide $N - \prod_{p\in S}p = 1$, which is impossible. Hence $q$
lies outside $S$, and since $S$ was arbitrary, no finite set contains every
prime.

### The significance

The argument supplies a bound as a by-product: the new prime $q$ is at most
$N$, so the next prime after $p_n$ is no larger than $p_1\cdots p_n + 1$. The
bound is honest and nearly useless, since it grows far faster than the truth.
The prime number theorem, proved in 1896, puts the $n$th prime at the scale
$n\log n$; Bertrand’s postulate gives a prime between $n$ and $2n$ for every
$n > 1$.

The proof also fixes a template. To show that a set cannot be listed, build
from the list an object the list omits. Cantor applied the pattern to real
numbers and Turing to computable functions. Euclid’s version is the oldest
surviving instance, and the only one that needs no diagonal.

Nor does the proof say anything about distribution: how many primes lie below
a given bound. Dirichlet’s theorem goes further in another
direction: every admissible arithmetic progression contains infinitely many
primes.

### The connections

**[005](#w005)** supplies the step the proof leans on: every integer above
one has a prime factor, so $N$ cannot be prime-free even when its factors are
unknown. **[004](#w004)** gives the Euclidean algorithm, whose first
subtraction shows that consecutive integers are coprime, so
$\gcd(p_1\cdots p_n, N) = 1$. **[089](#w089)** is Dirichlet’s theorem on
primes in arithmetic progressions, the strongest statement in this part of
the book about where primes are found rather than merely that they exist.

### The reflection

The proof does not locate the next prime, and it was never meant to. It
establishes that any finite account of the primes is incomplete, and it does
so by arithmetic performed on that account, so the incompleteness belongs to
the numbers rather than to the search.
