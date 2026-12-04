---
id: '122'
slug: finite-fields
title: Finite fields
part:
  numeral: VIII
  slug: algebra-symmetry
  title: Algebra, Symmetry & Structure
discipline: abstract algebra
themes:
- groups
- symmetry
- abstract-algebra
expression:
  kind: math
  latex: GF(p^{n})
  source: GF(pⁿ)
  confidence: medium
  notes:
  - 'left in math mode as variables: GF'
symbols:
- symbol: p
  meaning: a prime number, the characteristic of the field
  status: unverified
- symbol: n
  meaning: a positive integer, the degree of the field over its prime field
  status: unverified
- symbol: q
  meaning: the number of elements, equal to p to the power n
  status: unverified
- symbol: GF(pⁿ)
  meaning: the field with p to the power n elements, unique up to isomorphism
  status: unverified
- symbol: 𝔽_p
  meaning: the prime field, consisting of the residue classes modulo p
  status: unverified
- symbol: f(x)
  meaning: an irreducible polynomial of degree n over F_p, used to build the larger field
  status: unverified
- symbol: ω
  meaning: a root of the polynomial x squared plus x plus one, used to build the field with four elements
  status: unverified
- symbol: σ
  meaning: the Frobenius map sending each element to its p-th power
  status: unverified
connection: "a finite set of elements ↔ full field arithmetic"
payoff: "The counting argument that a finite field's size must be a prime power, ruling out six elements without a search"
connections:
- '121'
- '123'
- '124'
sources: []
status: editorial-review
accessibility:
  spoken: The Galois field with p to the n elements is the unique field of that size, built by adjoining a root of an irreducible polynomial of degree n to the integers modulo p.
  equations:
  - alt: In characteristic p, the p-th power of a sum equals the sum of the p-th powers.
    note: the Frobenius identity
  - alt: Omega squared equals omega plus one, the relation that defines multiplication in the field with four elements.
    note: the defining relation of the field with four elements
  - alt: x to the fourth minus x equals x times x plus one times x squared plus x plus one, over the field with two elements.
    note: the factorisation whose roots are exactly the four elements of the field with four elements
  equations:
    - alt: "The freshman's dream: a plus b, all to the p, equals a to the p plus b to the p."
    - alt: "The relation in the four-element field: omega squared equals omega plus one."
    - alt: "The factorisation over the two-element field: x to the fourth minus x equals x times x plus one times x squared plus x plus one."
  status: auto
editorial:
  imported: false
  word_count: 1008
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
  - the 1830 date and the Galois attribution are checked against galois1830; the 1893 Moore attribution still needs Moore's Chicago congress paper, recorded as moore1893 (added 2026-11-27)
  - the existence of GF(p to the n) for general n is standardly credited to Serret's 1866 Cours d'algèbre supérieure, which the entry does not name; the credit line for the converse should be reconciled with that genealogy before publication
  - the arithmetic of the field with four elements has been independently rechecked (omega times omega equals omega plus one, omega times omega plus one equals one, omega plus one squared equals omega, and x to the fourth minus x equals x times x plus one times x squared plus x plus one); the text still omits a full multiplication table
  - the structure claims c1 to c5 rest on standard finite-field theory; a textbook citation, proposed as Lidl and Niederreiter 1997, is in the bibliography (added 2026-11-27)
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

There is no field with six elements, and the reason is a counting argument
rather than an exhaustive search. A finite field must contain a copy of the
integers modulo some prime, and must then be a vector space over that copy.
Vector spaces have bases, bases have lengths, and the length is an integer, so
the size is forced to be a power of a prime.

That rules out $6$, $10$, $12$ and every other size that is not a prime power.
It does not by itself produce a field, and the smallest case shows why: there
are four elements, four is a prime power, and one of the two natural ways to
put arithmetic on four symbols fails.

### The expression

$GF(p^{n})$ is the field with $p^{n}$ elements, where $p$ is prime and $n$ is
a positive integer. The letters stand for Galois field, and $\mathbb{F}_{q}$
with $q=p^{n}$ denotes the same object. For $n=1$ the field is the integers
modulo $p$, written $\mathbb{F}_{p}$ or $\mathbb{Z}/p\mathbb{Z}$.

For $n>1$ take an irreducible polynomial $f$ of degree $n$ over
$\mathbb{F}_{p}$ and form $\mathbb{F}_{p}[x]/(f)$. The class of $x$ is a root
of $f$, and the field consists of all polynomials in that root of degree less
than $n$. Every choice of irreducible $f$ gives the same field.

### The meaning

Compare the two structures that can be put on four symbols. In
$\mathbb{Z}/4\mathbb{Z}$ the element $2$ satisfies $2\cdot2=0$, so it has no
inverse and the ring is not a field. In $GF(4)$ the element $1$ satisfies
$1+1=0$, so the additive group is not a four-cycle at all but a pair of
two-cycles.

A finite field is a vector space over its prime field, with $n$ the dimension.
Addition is coordinatewise and carries no remainder; multiplication is
polynomial multiplication reduced modulo a chosen irreducible. The pair is the
exact analogue of clock arithmetic, with a polynomial in the role of the
modulus.

### The symbols

$p$ is the characteristic: the smallest positive integer whose repeated sum of
$1$ gives $0$, always a prime. $n$ is the degree of the field over its prime
field, and $q=p^{n}$ is the number of elements. $\mathbb{F}_{p}$ is the prime
field.

$f(x)$ is an irreducible polynomial of degree $n$ over $\mathbb{F}_{p}$, and
the quotient $\mathbb{F}_{p}[x]/(f)$ is the field. The element $\omega$ in the
demonstration is a root of $x^{2}+x+1$. The map $\sigma$ sends $a$ to $a^{p}$
and is called the Frobenius map.

### The discovery

Galois described these fields in 1830, in work on the theory of numbers and on
which polynomials are solvable modulo a prime. Adjoining a root of an
irreducible polynomial of degree $n$ to the integers modulo $p$ produces a
field with $p^{n}$ elements, and different irreducible polynomials of the same
degree give the same field in different coordinates.

The converse question, whether every finite field arises this way and whether
the field of a given size is unique, is usually credited to E. H. Moore in
1893. The name Galois field and the abbreviation GF come from later textbooks.
Dates and attributions here are provisional and need checking against the
originals.

### The insight

The characteristic gives finite fields a special map. In a field of
characteristic $p$, the binomial coefficients in the expansion of $(a+b)^{p}$
are all divisible by $p$ except the two ends, so

$$
(a+b)^{p}=a^{p}+b^{p}.
$$

The rule $a\mapsto a^{p}$ therefore preserves sums as well as products: it is
a field homomorphism, and on a finite field an injective homomorphism is
automatically bijective. Its fixed points are the roots of $x^{p}-x$, of which
there are at most $p$, and all of $\mathbb{F}_{p}$ qualifies, so the fixed
field is the prime field.

Iterating gives $\sigma^{n}(a)=a^{p^{n}}=a$ for every $a$ in $GF(p^{n})$, and
no smaller power works except on the prime field. So $\sigma$ has order $n$
and generates the whole automorphism group. A finite field is rigid: its
subfields and automorphisms are determined by $p$ and $n$.

### The demonstration

Build the field with four elements as $\mathbb{F}_{2}[x]/(x^{2}+x+1)$. The
polynomial has no root in $\mathbb{F}_{2}$, since $0$ and $1$ both give $1$,
so it is irreducible. Write $\omega$ for the class of $x$, so that

$$
\omega^{2}=\omega+1.
$$

The four elements are $0$, $1$, $\omega$ and $\omega+1$. Multiplying, using
$\omega^{2}=\omega+1$ and the fact that $1+1=0$:

$\omega\cdot\omega=\omega+1$, then
$\omega(\omega+1)=\omega^{2}+\omega=(\omega+1)+\omega=1$, and
$(\omega+1)^{2}=\omega^{2}+1=(\omega+1)+1=\omega$. So $\omega^{3}=1$ and the
nonzero elements are $1,\omega,\omega^{2}$, a cyclic group of order three.

The Frobenius map sends $\omega$ to $\omega^{2}=\omega+1$ and fixes $0$ and
$1$. Applying it twice returns $\omega$, so $\sigma$ has order $2$, which is
the degree $n$. Every element satisfies $a^{4}=a$: clear for $0$ and $1$, true
for $\omega$ because $\omega^{3}=1$, and true for $\omega+1$ because its
square is $\omega$ and its fourth power is $\omega^{2}=\omega+1$.

That is the factorisation

$$
x^{4}-x=x(x+1)(x^{2}+x+1)
$$

over $\mathbb{F}_{2}$, whose four roots are exactly the four elements. The
general statement is the same: $x^{q}-x$ is the product of $x-a$ over all $a$
in $GF(q)$.

The failed alternative: in $\mathbb{Z}/4\mathbb{Z}$ the product $2\cdot2$ is
$0$, and $2b$ is $0$ or $2$ for every $b$, so $2$ has no inverse. Four symbols
admit a field, but not with the addition of the integers modulo four.

### The significance

Digital hardware supplies the standard use. Addition in characteristic two is
bitwise exclusive or, so $GF(256)$ is arithmetic on a byte: addition is one
machine instruction, and multiplication is polynomial multiplication reduced
modulo a fixed polynomial of degree eight. The Advanced Encryption Standard
works in exactly this field, and Reed–Solomon codes on compact discs and
satellite links evaluate polynomials over fields of size $2^{m}$.

Public-key cryptography uses both kinds. Elliptic curves over $\mathbb{F}_{p}$
and over fields of size $2^{m}$ give the group law on which key exchange
rests, and security depends on the size of the field rather than on how its
elements are written.

The structural consequence is completeness. For every prime power $q$ there is
a field of order $q$, and for no other $q$ is there one; two fields of the
same order are isomorphic. Few classifications in algebra are this clean, and
it is what makes the phrase “the field with $q$ elements” legitimate.

### The connections

**[121](#w121)** supplies the construction, since $GF(p^{n})$ is the quotient
of a polynomial ring by an irreducible polynomial. **[123](#w123)** describes
the additive group of $GF(p^{n})$, which is a product of $n$ copies of the
cyclic group of order $p$. **[124](#w124)** explains why the Frobenius map
matters: it generates the Galois group, so finite fields are where the Galois
correspondence is completely explicit.

### The reflection

The finite case is more rigid than the infinite one. There is no choice of
field with $256$ elements, only a choice of how to write one down, and
different choices are related by an isomorphism. What looks like a family of
objects indexed by a polynomial is a single object indexed by a prime power.
