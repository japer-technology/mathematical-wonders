---
id: 086
slug: quadratic-reciprocity
title: Quadratic reciprocity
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
  latex: (p/q)(q/p)= (-1)^{((p-1)(q-1))/4}
  source: (p/q)(q/p)= (-1)^{((p-1)(q-1))/4}
  confidence: high
  notes: []
symbols:
  - symbol: p, q
    meaning: distinct odd primes
    status: unverified
  - symbol: (p/q)
    meaning: the Legendre symbol, plus one if p is a square modulo q and minus one if not
    status: unverified
  - symbol: (q/p)
    meaning: the same symbol with the roles of the two primes exchanged
    status: unverified
  - symbol: a
    meaning: a general integer numerator, used in Euler’s criterion
    status: unverified
  - symbol: (p−1)(q−1)/4
    meaning: the exponent that records the sign, an integer because both factors are even
    status: unverified
connection: "squares modulo one prime ↔ squares modulo another"
payoff: "The rule that two squareness questions about distinct primes answer alike, with a correction visible in the residues modulo four"
connections:
  - '082'
  - '085'
  - '122'
sources:
  - legendre1785
  - gauss1801
status: editorial-review
accessibility:
  spoken: The Legendre symbol of p over q times the Legendre symbol of q over p equals minus one raised to the power p minus one times q minus one, divided by four.
  equations:
    - alt: The Legendre symbol of a over p is congruent modulo p to a raised to the power p minus one, divided by two.
      note: Euler’s criterion, linking the symbol to a power
    - alt: The Legendre symbol of thirteen over one hundred and one equals the symbol of one hundred and one over thirteen, which equals the symbol of ten over thirteen, which equals the product of the symbols of two and five over thirteen, which is minus one times minus one, namely plus one.
      note: a reduction chain using reciprocity and multiplicativity
  status: auto
editorial:
  imported: false
  word_count: 1258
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
    - Legendre's 1785 statement and Gauss's April 1796 proof are confirmed by secondary accounts; page-level details remain unchecked in references.bib
    - the count of Gauss's published proofs is usually given as six and should be checked against the collected works
    - Euler's statement of the law (E552, Opuscula analytica 1783, pages 64 to 84) and Euler's criterion (Theoremata circa divisores numerorum, Novi Commentarii, volume 1, 1750, pages 20 to 48) are now recorded in references.bib
    - the lattice double count follows Eisenstein's 1844 proof (Journal für die reine und angewandte Mathematik, volume 28, pages 246 to 248), now recorded in references.bib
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

Is $5$ a square modulo $13$? The squares modulo $13$ are $1,3,4,9,10,12$, and
$5$ is not among them. The question looks like a property of $5$ tested
against $13$. Quadratic reciprocity says it is equally a property of $13$
tested against $5$, with a sign that depends only on the two residues modulo
$4$. The two answers are linked, and the link is exact.

This is the first reciprocity law and the model for everything later called
one. It converts a question about one prime into a question about a smaller
one, and iterating the conversion gives an algorithm.

### The expression

The expression is a theorem about the Legendre symbol $(p/q)$, defined for an
odd prime $q$ and an integer $p$ not divisible by $q$: it is $+1$ if $p$ is a
square modulo $q$ and $-1$ if not. The displayed identity relates $(p/q)$ to
$(q/p)$ for distinct odd primes.

The exponent is an integer, because $p-1$ and $q-1$ are both even. It is even
unless both primes are $3$ modulo $4$, so the sign is $+1$ except in that one
case. The theorem has two halves: a symmetry, and a correction visible in the
residues modulo $4$ alone.

Two supplementary laws are needed in practice. For the prime $-1$,
$(-1/p)=(-1)^{(p-1)/2}$, so $-1$ is a square exactly when $p\equiv1\pmod4$.
For the prime $2$, $(2/p)=(-1)^{(p^2-1)/8}$, so $2$ is a square exactly when
$p\equiv\pm1\pmod8$.

### The meaning

For each pair of odd primes, record whether the first is a square modulo the
second. The table of answers, rows indexed by $p$ and columns by $q$, is
symmetric after flipping the entries where both indices are $3$ modulo $4$.
That is why the result is called reciprocity rather than a criterion: the
relation “is a square modulo” is almost symmetric in its two arguments, and
the obstruction is identified exactly.

The symmetry is not visible in the definition. Nothing in the arithmetic of
$q$ refers to $p$, and nothing in the arithmetic of $p$ refers to $q$. The
theorem says the two computations nevertheless agree, up to a sign that can be
read off at a glance.

### The symbols

$p$ and $q$ are distinct odd primes. $(p/q)$ is the Legendre symbol: $+1$ if
$p$ is a quadratic residue modulo $q$, $-1$ if it is a non-residue, and $0$ if
$q$ divides $p$, a case excluded here.

The exponent $(p-1)(q-1)/4$ counts the pairs $(i,j)$ with $1\le i\le(p-1)/2$
and $1\le j\le(q-1)/2$; that count is where the factor $4$ comes from. The
symbol $(a/n)$ for composite $n$ is the Jacobi symbol, multiplicative in the
numerator, and it is what a computation actually evaluates.

### The discovery

Euler stated a version of the law and could not prove it in general. Legendre
gave it its modern form in 1785 and attempted a proof; his argument needed a
theorem on primes in arithmetic progressions that was not then available.
Gauss found a proof in 1796, published one in the Disquisitiones Arithmeticae
of 1801, and called the result the golden theorem. He returned to it for
decades, publishing further proofs.

The number of proofs is itself a fact about the theorem: each exposes a
different mechanism, and the variety suggests a statement at a junction rather
than the end of a chain.

### The insight

The mechanism is a double count. Take the lattice points $(i,j)$ with
$1\le i\le(p-1)/2$ and $1\le j\le(q-1)/2$. No point lies on the line $qj=pi$,
because $qj=pi$ with $i<p$ and $j<q$ would force $p\mid j$ and $q\mid i$,
which the ranges forbid.

Counting the points below the line by columns gives a sum of floor functions,
and Gauss’s lemma identifies the parity of that sum with the exponent in
$(q/p)$. Counting the same points by rows gives the corresponding sum for
$(p/q)$, whose parity is the exponent in $(p/q)$. The two counts together
account for every point, and the total is $(p-1)(q-1)/4$. Multiplying the two
symbols multiplies the two signs, and the product of the signs is the sign of
the total count.

Gauss’s lemma supplies the step from parity to symbol: $(a/p)$ is the parity
of the number of multiples of $a$ whose least residues exceed $p/2$. Geometry
and arithmetic meet in that count.

### The demonstration

Modulo $13$, the six squares listed above omit $5$, so $(5/13)=-1$. Modulo $5$
the squares are $1$ and $4$, and $13\equiv3$ is not one, so $(13/5)=-1$. The
product is $+1$, and the exponent is $(5-1)(13-1)/4=12$, so the right side is
$(-1)^{12}=+1$.

A second check carries a minus sign: $(3/7)=-1$, since the squares modulo $7$
are $1,2,4$, while $(7/3)=(1/3)=+1$. The exponent is $(3-1)(7-1)/4=3$, and
$(-1)^3=-1$.

Euler’s criterion explains where the symbol comes from:

$$
\left(\frac{a}{p}\right)\equiv a^{(p-1)/2}\pmod p.
$$

It is Fermat’s theorem with the exponent halved, and it reduces every Legendre
symbol to a power. For $a=2$ and $p=13$ it gives $2^6=64\equiv-1$, matching
the supplementary law.

The reduction is what makes the theorem useful. To evaluate $(13/101)$, note
that $101\equiv1\pmod4$, so no sign is incurred and the symbol equals
$(101/13)$. Then $101\equiv10\pmod{13}$, and

$$
\begin{aligned}
\left(\frac{13}{101}\right)&=\left(\frac{101}{13}\right)=\left(\frac{10}{13}\right)\
&=\left(\frac{2}{13}\right)\left(\frac{5}{13}\right)=(-1)(-1)=+1.
\end{aligned}
$$

So $13$ is a square modulo $101$. The theorem certifies that the roots exist
without producing them; they are $35$ and $66$.

### The significance

Reciprocity turns the evaluation of $(a/p)$ into a Euclidean algorithm on the
pair $(a,p)$: each step replaces the larger number by its remainder, and the
sign is tracked through the residues modulo $4$. The computation is polynomial
in the number of digits. The Jacobi-symbol version is a standard subroutine in
factoring algorithms, where the primes admitted to the factor base are exactly
those for which a symbol is $+1$, and in primality testing, where the
Solovay–Strassen test compares a power with a symbol.

Its influence was structural. The question “how does a prime split in a number
field?” generalises “is $p$ a square modulo $q$?”, and the answers are
reciprocity laws — cubic, quartic, and eventually the Artin reciprocity
theorem and class field theory. The quadratic case is the one that can be
stated in elementary terms.

### The connections

**[082](#w082)** gives Euler’s criterion, which turns the Legendre symbol into
a power and makes the theorem provable. **[085](#w085)** supplies the pairing
argument behind the supplementary law for $(-1/p)$. **[122](#w122)**
identifies the Legendre symbol as the quadratic character of the
multiplicative group of a finite field, which is the setting in which the
symbol is best understood as a homomorphism.

### The reflection

Quadratic reciprocity is exact, elementary to state and not obvious: it
asserts a symmetry between two primes that no local computation reveals. The
sign that corrects the symmetry is the only obstruction, and it is visible in
the residues modulo $4$. Later reciprocity laws keep the shape and lose the
simplicity; the quadratic case remains the one where the mechanism can be seen
at once.