---
id: '003'
slug: positional-number-systems
title: Positional number systems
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
  latex: '... d_{2}d_{1}d_{0} = \sum d_{k} b^{k}'
  source: '... d₂d₁d₀ = Σ dₖ bᵏ'
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: b
    meaning: the base of the system, an integer of at least two
    status: unverified
  - symbol: d_{k}
    meaning: the digit in position k, counted from zero at the rightmost place, with 0 ≤ d_k < b
    status: unverified
  - symbol: k
    meaning: the index of a position, which is also the exponent of the base attached to that position
    status: unverified
  - symbol: Σ
    meaning: the summation sign, instructing the reader to add one term for every position the numeral occupies
    status: unverified
  - symbol: n
    meaning: the number of digits in the numeral, so that the highest position is n − 1
    status: unverified
  - symbol: x
    meaning: a real number introduced in the demonstration of the repeating-numeral boundary case
    status: unverified
connection: "a digit’s position ↔ the power of the base it carries"
payoff: "An explanation of why ten signs can name numbers of any size and why 0.1 is inexact in binary"
connections:
  - '004'
  - '005'
  - '081'
sources: []
status: editorial-review
accessibility:
  spoken: A numeral built from digits d nought, d one, d two and onward, written in base b, stands for the sum of each digit multiplied by b raised to the power of that digit’s position, with the rightmost position counted as zero.
  equations:
    - alt: n equals q times b plus d nought, where d nought is a remainder lying between zero and b minus one.
      note: the general step of the repeated-division conversion
    - alt: Two thousand and twenty-six equals five times seven cubed, plus six times seven squared, plus two times seven, plus three.
      note: checks the base-seven numeral 5623
    - alt: The sum over k from one upward of b minus one divided by b to the k equals b minus one over b, times one over one minus one over b, which equals one.
      note: shows that the repeating largest digit names exactly one
  status: auto
editorial:
  imported: false
  word_count: 1147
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
    - the Babylonian, Chinese and Mayan accounts of place value rest on boyer2011, a general history; primary-source records and dates are still wanted before the discovery section can be treated as final
    - the Latin transmission of al-Khwarizmi's Indian reckoning is verified against Crossley and Henry 1990, the translation of Cambridge University Library Ms. Ii.vi.5 (key crossleyhenry1990, added 2026-11-27); the Arabic original and the earlier Latin chain remain lost
    - the floating-point example is checked against binary64 - nought point one is not exactly one tenth and nought point one plus nought point two misses nought point three; a printed reference (key goldberg1991, added 2026-11-27) would complete the sourcing
    - the claims in the demonstration were recomputed and agree with the entry (base-seven conversion of 2026, the repeating-numeral series, the digit-range argument)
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

Two strings of the same seven digits, 1000000 and 0000001, name a million and
one. Nothing in the shapes distinguishes them; only the position of the single
1 does the work. Ten signs, reused and repositioned, name numbers of any size:
twice the quantity costs at most one more digit, where a tally costs twice as
many marks. So a written number can be far shorter than the thing it counts.

### The expression

The left side, $d_{2}d_{1}d_{0}$, is a numeral in some base $b$, and the
equation is a definition rather than an identity: the string is not the
product of its digits. The right side sums one term per position, each a digit
multiplied by the base raised to that position’s power, and the ellipsis marks
the higher places left unwritten.

Two conditions are folded in. Every digit must lie between 0 and $b-1$, and
the base must be an integer of at least 2; drop the first and a string would
have more than one value, drop the second and the places would not separate. A
third is convention: leading zeros are suppressed, so 007 and 7 are two
strings for one number.

### The meaning

A positional numeral is a polynomial in the base, evaluated at the base.
Digits are coefficients, places are powers. Addition is addition of
polynomials, with carrying as the rewrite that replaces $b$ units in one place
by one unit in the next; multiplication is a convolution of coefficient lists,
followed by carrying. Both work in any base because neither uses anything
special about ten.

The same reading gives the most useful fact about the notation: shifting every
digit one place left multiplies the number by $b$. Long multiplication and
long division are elaborations of that shift.

### The symbols

$b$ is the base, an integer of at least 2; ten is a habit, not a requirement.
$d_{k}$ is the digit in position $k$, between 0 and $b-1$. Position 0 is the
rightmost place, so $d_{0}$ is the units digit, $d_{1}$ counts the base and
$d_{2}$ its square. The index $k$ doubles as the exponent of the base in that
position. The capital sigma is a summation sign, not a variable: it adds one
term for every position, from 0 to $n-1$, where $n$ counts the digits.

### The discovery

Place value was invented more than once, and the versions differ over the
empty place. Babylonian scribes wrote sexagesimal numbers on clay in the early
second millennium BCE, with a sign’s value set by its column but no sign for an
absent column; readers supplied it from context. Chinese counting rods gave a
decimal system in which a gap did the work of a zero, and the Maya a
vigesimal one with a shell glyph.

The decimal system reached Europe through Indian mathematics by way of Arabic.
Brahmagupta, writing in the seventh century, set out rules for calculating
with zero as a number. The treatises that carried the system westward are
associated with al-Khwarizmi, whose account of Indian reckoning survives only
in Latin; his Latinised name is the root of the word algorithm. The dates need
checking against editions, not summaries.

### The insight

The mechanism is the separation of a digit’s value from its place. Once a
numeral is a sum of terms $d_{k}b^{k}$, each digit carries its own scale in
the exponent, and the base is the only thing the positions share, so the same
ten signs serve at every scale.

The digit range is the second half. A digit allowed to reach $b$ would be
indistinguishable from a carry into the next place. Restricting every digit to
0 through $b-1$ makes the sum a canonical name; uniqueness follows from the
uniqueness of the remainder on division by $b$.

### The demonstration

Take 2026 and ask for its base-7 numeral. Divide repeatedly by 7, keeping the
remainders. The general step is

$$
n = qb + d_{0}, \qquad 0 \le d_{0} < b,
$$

with the remainder as the next digit and the quotient as what remains to
convert. The divisions run 2026 = 7·289 + 3, 289 = 7·41 + 2, 41 = 7·5 + 6,
5 = 7·0 + 5. Reading the remainders backwards gives 5623, so the numeral is
$5623_{7}$.

The check is the definition, with the powers evaluated:

$$
2026 = 5\cdot 7^{3} + 6\cdot 7^{2} + 2\cdot 7 + 3.
$$

Five 343s give 1715, six 49s give 294, two 7s give 14, and adding 3 returns
2026. Each division extracted the units digit and shifted the number down one
place, which is the definition run backwards. A remainder of 7 or more would
have spilled into the next place.

The edge of the digit range matters as much as its interior. In base 10, let
$x = 0.999\ldots$, so $10x = 9.999\ldots$ and $9x = 9$, giving $x = 1$. In
base $b$ the same computation says that a numeral with the largest digit in
every place after the point equals 1:

$$
\sum_{k\ge 1}\frac{b-1}{b^{k}} = \frac{b-1}{b}\cdot\frac{1}{1-\frac{1}{b}} = 1.
$$

The series converges, so the subtraction is sound. This is why canonical form
must exclude the repeating expansion: otherwise 1 and 0.999… would be two
strings for one number.

### The significance

Binary arithmetic is this arithmetic with $b=2$; it suits electronics
because a circuit either conducts or does not. Hexadecimal sits beside it
because 16 = 2⁴, so one hexadecimal digit is exactly four binary digits.

A fixed number of digits names only $b^{n}$ strings, so every machine word has
a largest value and a smallest step; overflow and rounding belong to the
representation, not to arithmetic. And because 10 has prime factors 2 and 5
while 2 has only 2, the fraction 1/10 has no finite binary expansion. In
double precision, 0.1 is not exactly one tenth, and 0.1 + 0.2 misses 0.3 in
the last bits.

### The connections

**[004](#w004)** uses the division step above as its engine: the Euclidean
algorithm is division with remainder repeated, and the sequence of remainders
carries the information. **[005](#w005)** proves a uniqueness theorem of a
harder kind. That a numeral in a given base is unique follows from the digit
range in a line or two; that a prime factorisation is unique took two
millennia to state properly. **[081](#w081)** records that the units digit of
a number in base $b$ is its remainder on division by $b$, so reading from the
right is reading residues.

### The reflection

A base is a choice of unit, not a fact about numbers. Change it and the same
integer gets a different string, while terminating and recurring expansions
trade places: one third is 0.1 in base 3 and recurs in base 10, and one fifth
is 0.2 in base 10 but recurs in base 3. What survives every choice is the
polynomial.
