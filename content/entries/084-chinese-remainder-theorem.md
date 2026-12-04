---
id: 084
slug: chinese-remainder-theorem
title: Chinese remainder theorem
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
  latex: 'x\equiv a_i\ (\mathrm{mod}\ m_i),\ (m_i,m_j)=1\ \Rightarrow\ \exists!\,x\ (\mathrm{mod}\ \textstyle\prod_i m_i)'
  source: x mod coprime moduli ↔ unique x mod their product
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: x
    meaning: the unknown integer, determined modulo M rather than as an integer
    status: verified
  - symbol: m_i
    meaning: the i-th modulus, a positive integer; the moduli are pairwise coprime
    status: verified
  - symbol: a_i
    meaning: the prescribed remainder modulo the modulus m_i
    status: verified
  - symbol: M
    meaning: the product of all the moduli
    status: verified
  - symbol: M_i
    meaning: the cofactor M divided by m_i
    status: verified
  - symbol: Φ
    meaning: the map from a residue modulo M to the tuple of its residues modulo each m_i
    status: verified
connection: "several remainders ↔ one integer modulo the product"
payoff: "The assurance that separate remainders, gathered one modulus at a time, reconstruct a unique integer with nothing left over"
connections:
  - '081'
  - '083'
  - '020'
sources:
  - gauss1801
  - martzloff1997
  - qin1247
status: editorial-review
accessibility:
  spoken: If x satisfies several congruences whose moduli are pairwise coprime, then x is determined uniquely modulo the product of those moduli.
  equations:
    - alt: The map Phi sends a residue modulo M to the tuple of its residues modulo m one through m k, and it preserves addition and multiplication.
      note: states the ring homomorphism used in the proof
    - alt: x equals two times thirty-five times two, plus three times twenty-one times one, plus two times fifteen times one; the sum is one hundred and forty plus sixty-three plus thirty, which is two hundred and thirty-three.
      note: the explicit construction for moduli three, five and seven
  status: auto
editorial:
  imported: false
  word_count: 1211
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
    - checked in verification wave - the Sunzi Suanjing example (remainders two, three and two modulo three, five and seven, with answer twenty-three) and the disputed third-to-fifth-century dating were verified against Martzloff 1997 and a secondary account of the dating debate; Qin Jiushao’s general algorithm of 1247 (Shushu jiuzhang) was verified; the pairwise-coprime theorem and the gcd compatibility condition were verified against Gauss, Disquisitiones Arithmeticae articles 32-36 (Clarke translation); the worked arithmetic was recomputed independently
    - the estimate that recombination is about four times faster for RSA decryption still needs a measured reference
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

A single integer modulo $105$ has $105$ possible values. Three remainders —
modulo $3$, $5$ and $7$ — have $3\cdot5\cdot7=105$ possible combinations. The
counts agree, and the agreement is not a coincidence of these three numbers:
when the moduli share no factor, the remainders determine the integer
completely. Local information, gathered one modulus at a time, reconstructs a
global object with nothing left over.

The theorem is one of the oldest in the subject and one of the most reusable.
Its statement is a sentence about congruences; its content is an isomorphism
of rings, and that version travels to polynomials, to modules and to codes.

### The expression

The imported source is a verbal proposition; the display above states it as a congruence. It says: given a system $x\equiv a_i\pmod{m_i}$ for
$i=1,\ldots,k$, with the moduli $m_i$ pairwise coprime, there is exactly one
solution modulo the product $M=m_1m_2\cdots m_k$.

Three conditions are packed into that sentence. The moduli must be pairwise
coprime, which is stronger than having no factor common to all of them. The
congruences must be simultaneous, one value of $x$ satisfying every one. And
the conclusion has two halves, existence and uniqueness, neither of which is
obvious in advance.

When the moduli are not pairwise coprime a solution may still exist, but only
under a compatibility condition. For each pair, $\gcd(m_i,m_j)$ must divide
$a_i-a_j$. Without that, there is no solution at all.

### The meaning

The right mental picture is a coordinate system. A residue modulo $105$ can be
written as a triple — its residue modulo $3$, modulo $5$ and modulo $7$ — and
every triple occurs exactly once. The single cycle of length $105$ is the same
object as the grid of cycles of lengths $3$, $5$ and $7$.

That is stronger than saying the remainders determine the number. It says the
determination is a bijection, so arithmetic can be done coordinate by
coordinate: add two residues modulo $105$ by adding their triples, multiply
them by multiplying their triples. One computation on a large cycle becomes
three on small ones.

### The symbols

$x$ is the unknown integer; the theorem determines it modulo $M$, not as an
integer, and any representative of the class serves. The $m_i$ are the moduli,
positive integers, pairwise coprime. The $a_i$ are the prescribed remainders,
arbitrary integers.

$M$ is the product of the moduli. $M_i$ is the cofactor $M/m_i$, the product
of all the moduli except the $i$-th. By construction $M_i$ is divisible by
every $m_j$ with $j\ne i$, and coprime to $m_i$. The inverse of $M_i$ modulo
$m_i$ is written $M_i^{-1}$ and exists for that reason.

### The discovery

The problem of recovering a number from several remainders is recorded in the
Sunzi Suanjing, a Chinese text whose date is disputed but usually placed
between the third and fifth centuries. Its example uses the moduli $3$, $5$
and $7$ and has answer $23$ — the example worked below. A general algorithm
appears in Qin Jiushao’s Mathematical Treatise in Nine Sections of 1247.

The modern statement, with the coprimality condition and the ring isomorphism,
is due to Gauss, who gives it in the Disquisitiones Arithmeticae of 1801. The
name by which it is known in Europe is a later label, and it records the route
by which the problem reached European mathematics rather than its origin.

### The insight

The clean mechanism is counting rather than construction. Consider the map

$$
\Phi:\mathbb{Z}/M\mathbb{Z}\longrightarrow
\mathbb{Z}/m_1\mathbb{Z}\times\cdots\times\mathbb{Z}/m_k\mathbb{Z},
\qquad x\longmapsto(x\bmod m_1,\ldots,x\bmod m_k).
$$

It is a ring homomorphism, because reduction modulo each $m_i$ is one. If
$\Phi(x)=0$ then every $m_i$ divides $x$; pairwise coprimality gives
$M\mid x$, so the kernel is trivial and the map is injective. Both sides have
$M$ elements, and an injective map between finite sets of the same size is
bijective.

That is the whole proof. The construction with cofactors and inverses is a
formula for the inverse map, useful in computation, but the theorem does not
need it.

### The demonstration

Solve $x\equiv2\pmod3$, $x\equiv3\pmod5$, $x\equiv2\pmod7$. The moduli are
pairwise coprime and $M=105$.

Take $M_1=35$, $M_2=21$, $M_3=15$. Their residues modulo the matching moduli
are $35\equiv2\pmod3$, $21\equiv1\pmod5$ and $15\equiv1\pmod7$, so the
inverses are $2$, $1$ and $1$; indeed $2\cdot2=4\equiv1\pmod3$. Then

$$
x=2\cdot35\cdot2+3\cdot21\cdot1+2\cdot15\cdot1=140+63+30=233.
$$

Each term is divisible by the two moduli it does not address, so the sum
carries the right residue modulo each $m_i$. Since $233=2\cdot105+23$, the
solution is $23$ modulo $105$. Check: $23=7\cdot3+2$, $23=4\cdot5+3$ and
$23=3\cdot7+2$.

A second example with two moduli: $x\equiv1\pmod4$ and $x\equiv2\pmod3$. Here
$M=12$, $M_1=3$ and $M_2=4$, with inverses $3$ modulo $4$ and $1$ modulo $3$.
The construction gives $x=1\cdot3\cdot3+2\cdot4\cdot1=17\equiv5\pmod{12}$, and
indeed $5\equiv1\pmod4$ and $5\equiv2\pmod3$.

The failure without coprimality is worth seeing. The system $x\equiv2\pmod4$,
$x\equiv1\pmod6$ has no solution: the first congruence makes $x$ even and the
second makes it odd. In the formula, $\gcd(4,6)=2$ does not divide $2-1=1$,
which is the compatibility condition failing.

### The significance

The theorem is a computational instrument. Arithmetic modulo a large number
can be split into arithmetic modulo its prime-power factors, done in parallel,
and recombined. This is the residue number system used in signal processing,
where addition and multiplication carry no carries between channels. RSA
decryption uses the same split: computing modulo each prime factor separately
and recombining is about four times faster than working modulo $n$ directly.

The algebraic version is more general. For coprime ideals $I$ and $J$ in a
commutative ring, $R/IJ\cong R/I\times R/J$; the integer theorem is the case
$R=\mathbb{Z}$. Applied to the polynomial ring $k[x]$, it says that specifying
a polynomial modulo $(x-a_1)\cdots(x-a_n)$ is the same as specifying its
values at the points $a_i$. That is Lagrange interpolation, and the theorem
explains why interpolation and the remainder theorem have the same proof.

### The connections

**[081](#w081)** is the setting: congruences are what the theorem solves.
**[083](#w083)** makes the construction effective, since the inverse of $M_i$
modulo $m_i$ can be computed as $M_i^{\varphi(m_i)-1}$, or by the extended
Euclidean algorithm. **[020](#w020)** is the polynomial case, where the
theorem becomes Lagrange interpolation.

### The reflection

The theorem is a statement about information as much as about numbers: $k$
remainders whose moduli are coprime carry exactly as much as one remainder
modulo their product, and the translation between the two descriptions is
effective. Coprimality is the condition under which nothing is lost, and the
compatibility condition for other moduli measures precisely what survives.