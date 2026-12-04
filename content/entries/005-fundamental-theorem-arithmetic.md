---
id: '005'
slug: fundamental-theorem-arithmetic
title: Fundamental theorem of arithmetic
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
  latex: n = p_{1}^{a_{1}} p_{2}^{a_{2}} \cdot \cdot \cdot p_{k}^{a_{k}}
  source: n = p₁^{a₁} p₂^{a₂} ··· pₖ^{aₖ}
  confidence: high
  notes: []
symbols:
  - symbol: n
    meaning: the integer greater than one that is being factorised
    status: unverified
  - symbol: p_{i}
    meaning: one of the distinct primes occurring in the factorisation, conventionally listed in increasing order
    status: unverified
  - symbol: a_{i}
    meaning: the positive exponent attached to the prime p sub i
    status: unverified
  - symbol: k
    meaning: the number of distinct primes that divide n
    status: unverified
  - symbol: N
    meaning: the norm on the ring of numbers a plus b root minus five, equal to a squared plus five b squared
    status: unverified
connection: "a whole number ↔ a list of prime powers"
payoff: "The understanding that unique factorisation is a theorem about division, not multiplication, and fails in some number systems"
connections:
  - '003'
  - '004'
  - '006'
sources: []
status: editorial-review
accessibility:
  spoken: Every whole number greater than one equals a product of distinct primes, each raised to a positive power, and that list of primes with their exponents is determined by the number itself.
  equations:
    - alt: p times b times x, plus a times b times y, equals b.
      note: the multiple-of-p step inside the proof of Euclid’s lemma
    - alt: Six equals two times three, and also equals one plus root minus five times one minus root minus five.
      note: the two factorisations in the larger ring
  status: auto
editorial:
  imported: false
  word_count: 1044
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
    - the uniqueness statement’s location in the Disquisitiones (article 16) is standard but has not been checked against the text itself
    - Kummer’s 1847 memoir (Journal für die reine und angewandte Mathematik 35, 327–367) is verified and recorded (kummer1847); the Dedekind ideals passage is supported by dedekind1871
    - the counterexample ring is verified by direct computation; a citable presentation of it (dedekind1871, Dedekind’s later supplement) is now in the bibliography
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

Six factors as 2·3, and in the ordinary integers that is the end of the matter.
In a slightly larger system it is not: 6 also equals
$(1+\sqrt{-5})(1-\sqrt{-5})$, and none of those four factors can be broken
further. The fundamental theorem of arithmetic says the first situation is the
general one. The second shows the claim is a theorem about a particular
system, not a tautology about multiplication.

### The expression

The displayed equation is a normal form: $n$ equals a product of powers of
distinct primes. It carries only the existence half of the theorem; uniqueness
is a statement about quantifiers, not about the shape of the product. Every
integer greater than 1 has such a factorisation, and the primes and exponents
are determined by $n$.

Here $n$ exceeds 1, the $p_{i}$ are distinct primes written in increasing
order, and the $a_{i}$ are positive integers. Listing the primes in order
removes the freedom to permute, so the string is literally unique rather than
unique up to rearrangement. For $n=1$ the product is empty and $k=0$, a
convention that keeps the statement uniform.

### The meaning

A factorisation is an address. Every integer above 1 has one and no two share
it. In that address book multiplication becomes addition, since exponents add
place by place. Divisibility becomes comparison: $a$ divides $b$ exactly when
every exponent in $a$ is at most the matching exponent in $b$. The greatest
common divisor is the coordinate-wise minimum and the least common multiple
the maximum.

The gain is that questions about multiplication become questions about
vectors of non-negative integers, which can be compared. Counting divisors
becomes multiplying one more than each exponent, so
$360 = 2^{3}\cdot 3^{2}\cdot 5$ has $4\cdot 3\cdot 2 = 24$ of them.

### The symbols

$n$ is the integer being factored, greater than 1. $p_{1}$ through $p_{k}$ are
the distinct primes that occur, conventionally in increasing order, and $k$ is
how many there are. The exponents $a_{1}$ through $a_{k}$ are positive
integers; an exponent of 1 is allowed and usually left unwritten. The dots
stand for the multiplication of the factors the pattern generates, so the
expression is a template. The number 1 is not prime, and the convention
matters: were 1 admitted, any number of copies could be inserted and
uniqueness would collapse.

### The discovery

Euclid supplies both ingredients in the Elements. Book VII shows that every
composite number is measured by some prime, which gives existence by descent,
and the same book contains the lemma that a prime dividing a product divides
one of the factors. Euclid does not state uniqueness separately in the modern
form. Whether he saw it as a claim needing proof is disputed; the explicit
statement is much later and is usually credited to Gauss, who gives it in the
Disquisitiones Arithmeticae of 1801.

Uniqueness is easy to use and easy to overlook, and its failure stays
invisible until someone works in a system where it happens.
Kummer met it while working with cyclotomic integers on Fermat’s last theorem;
the repair, in Dedekind’s hands, became the theory of ideals.

### The insight

Uniqueness is not a property of multiplication. It is a consequence of
division. The engine is the lemma: if $p$ is prime and $p$ divides $ab$, then
$p$ divides $a$ or $p$ divides $b$. The proof runs through the greatest common
divisor. If $p$ does not divide $a$, then $\gcd(p,a)=1$, since the only
divisors of $p$ are 1 and $p$. The Euclidean algorithm gives integers $x$ and
$y$ with $px+ay=1$. Multiply by $b$:

$$
pbx + aby = b.
$$

Both terms on the left are multiples of $p$: the first visibly, the second
because $p$ divides $ab$. So $p$ divides $b$. Every link is load-bearing.
Primality converts a failure to divide into a coprimality, the algorithm
converts coprimality into a linear combination, and multiplication by $b$
carries the conclusion across. Remove the algorithm and the chain breaks, as
it does in the ring of numbers $a+b\sqrt{-5}$.

### The demonstration

Begin with uniqueness, by minimal counterexample. Suppose some integer above 1
has two factorisations into primes that differ beyond order, and let
$n$ be the smallest. Write $n=p_{1}\cdots p_{r}=q_{1}\cdots q_{s}$. The prime
$p_{1}$ divides the product on the right, so by the lemma it divides some
$q_{j}$. Both are prime, so $p_{1}=q_{j}$. Cancel that factor. The remaining
integer is smaller than $n$ and still has two factorisations differing beyond
order, since otherwise the original lists would have agreed. That contradicts
the choice of $n$.

Now the counterexample ring. In the numbers $a+b\sqrt{-5}$ with integers $a$
and $b$, define the norm $N(a+b\sqrt{-5})=a^{2}+5b^{2}$. It is multiplicative.
And

$$
6 = 2\cdot 3 = (1+\sqrt{-5})(1-\sqrt{-5}).
$$

If 2 factored as $xy$ with neither factor a unit, then $4=N(2)=N(x)N(y)$ with
both norms integers above 1, so both would equal 2. But $a^{2}+5b^{2}=2$ has
no integer solution: $b=0$ forces $a^{2}=2$, and $b=\pm1$ already exceeds 2.
So 2 is irreducible. The same count rules out 3, whose norm is 9 and whose
factors would need norms 3 and 3. And $N(1+\sqrt{-5})=6$, so a factorisation
would need norms 2 and 3, neither of which exists.

So 6 has two decompositions into irreducibles with no common factor. The
theorem fails here because 2 is irreducible but not prime: it divides 6
without dividing either factor.

### The significance

In the integers the theorem reorganises arithmetic. The exponent of a prime in
$n$ becomes a function $v_{p}(n)$ that turns multiplication into addition, and
most elementary divisibility results are statements about those functions. The
Euler product is the same fact in analytic dress: expanding
$\prod_{p}(1-p^{-s})^{-1}$ produces each term $n^{-s}$ exactly once, which is
unique factorisation used as a generating identity.

Outside the integers the theorem is a dividing line. Rings where it holds are
unique factorisation domains; rings where it fails need a measure of the
failure, which ideal theory supplies. RSA depends on a modulus with exactly
two prime factors, and its security rests on the asymmetry between multiplying
them and recovering them, which presupposes that the factorisation is unique.

### The connections

**[003](#w003)** gives the other normal form of elementary arithmetic: a
numeral in base $b$ is unique because its digits are confined to a range, while
a prime factorisation is unique for a subtler reason. **[004](#w004)**
supplies the engine, since Euclid’s lemma follows from producing $px+ay=1$
with the Euclidean algorithm. **[006](#w006)** uses the existence half
directly, because Euclid’s proof of endless primes needs a prime divisor of
one more than a product of the list.

### The reflection

What the theorem forbids is a second address. The prohibition is provable
because the integers come with a division algorithm, and it holds only for
systems that inherit one or something equivalent. That turned a fact about
counting into a question about the structure of number systems, and the
question has not closed.
