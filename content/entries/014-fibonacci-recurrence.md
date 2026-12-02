---
id: '014'
slug: fibonacci-recurrence
title: Fibonacci recurrence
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
  latex: F_{n} = F_{n-1} + F_{n-2}
  source: Fₙ = Fₙ₋₁ + Fₙ₋₂
  confidence: high
  notes: []
symbols:
  - symbol: Fₙ
    meaning: the nth Fibonacci number
    status: unverified
  - symbol: n
    meaning: the index, a non-negative integer
    status: unverified
  - symbol: F₀, F₁
    meaning: the initial values, 0 and 1 in this entry, which the recurrence does not determine
    status: unverified
  - symbol: Fₙ₋₁, Fₙ₋₂
    meaning: the two preceding terms, read by the rule
    status: unverified
  - symbol: φ, ψ
    meaning: the two roots of r squared equals r plus one, approximately 1.618 and minus 0.618
    status: unverified
connection: "a two-term rule ↔ exponential growth at an irrational rate"
payoff: "The closed form that turns the recurrence into a nearest-integer formula and reveals its hidden characteristic equation"
connections:
  - '015'
  - '021'
  - '004'
sources: []
status: editorial-review
accessibility:
  spoken: F sub n equals F sub n minus one plus F sub n minus two, with F sub zero equal to zero and F sub one equal to one.
  equations:
    - alt: The matrix with first row one, one and second row one, zero, raised to the tenth power, equals the matrix with first row eighty-nine, fifty-five and second row fifty-five, thirty-four, whose entries are F eleven, F ten, F ten and F nine.
      note: matrix form of the recurrence at n equal to ten
    - alt: phi to the tenth power minus psi to the tenth power, all divided by the square root of five, equals fifty-five, which is F ten.
      note: exact evaluation of Binet's formula at n equal to ten
  status: auto
editorial:
  imported: false
  word_count: 1073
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
    - the Indian prosody attribution awaits a source in the bibliography (now recorded in the bibliography as singh1985)
    - the tiling count for c5 needs a citable source in the bibliography (now recorded in the bibliography as graham1994)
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

A rule that looks at only the last two terms can still produce exponential
growth. Start with $1$ and $1$, add, and the sequence runs
$1,1,2,3,5,8,13$. Nothing in the instruction mentions a growth rate, yet the
ratio of consecutive terms settles towards $1.618\ldots$, and that number is
fixed by the rule rather than by the starting values. The Fibonacci recurrence
is the simplest case of a general fact about linear recurrences: a finite
memory plus linearity produces a characteristic equation, and the roots of
that equation control the growth.

### The expression

The display is a definition by recursion, and it is incomplete without initial
values. This entry uses $F_{0}=0$ and $F_{1}=1$, so that $F_{2}=1$, $F_{3}=2$
and so on; some texts start at $F_{1}=F_{2}=1$ and shift every index by one.
With either convention the recurrence determines a unique sequence, because
each new term is computed from two earlier ones and the computation never
needs a value that has not already been fixed. The equation applies for
$n\ge2$. It is not a closed formula, and by itself it says nothing about how
fast the sequence grows.

### The meaning

The pair of consecutive terms is the state of the system. Knowing
$(F_{n-1},F_{n})$ determines $(F_{n},F_{n+1})$ by a fixed linear map, so the
sequence is the orbit of a point under repeated application of that map, and
the two initial values are the coordinates of the starting point. This is why
the sequence has a memory of exactly two terms and no more: the state has two
components, and the map discards everything earlier. The recurrence is a
machine for turning a pair into the next pair.

### The symbols

$F_{n}$ is the $n$th term, with $n$ a non-negative integer. $F_{0}$ and
$F_{1}$ are the initial values; they are part of the definition, not
consequences of it, and changing them changes the sequence while leaving the
recurrence intact. $F_{n-1}$ and $F_{n-2}$ are the two preceding terms, the
ones the rule reads. $\varphi$ and $\psi$ are the two roots of $r^{2}=r+1$,
used in the closed form: $\varphi=(1+\sqrt5)/2\approx1.618$ and
$\psi=(1-\sqrt5)/2\approx-0.618$. The ellipsis in $1.618\ldots$ marks a decimal
that does not terminate.

### The discovery

Leonardo of Pisa, called Fibonacci, introduced the sequence in the Liber Abaci
of 1202 as a model of rabbit breeding: a pair produces a new pair each month,
and a new pair begins producing after one month. The model is a simplification
of the biology, and the sequence is more durable than the husbandry. The
nickname “Fibonacci” is a later coinage. Earlier Indian prosodic texts count
arrangements of long and short syllables by the same recursion, and the
priority is discussed in the specialist literature; this entry does not settle
it. The closed form is named after Binet, though de Moivre had it a century
earlier.

### The insight

Linearity is the mechanism. If two sequences both satisfy the recurrence, so
does any linear combination of them, because the recurrence adds two terms with
constant coefficients. The solutions therefore form a two-dimensional vector
space, and two independent solutions determine all the others. A geometric
sequence $r^{n}$ solves the recurrence exactly when $r^{2}=r+1$. That quadratic
has two roots, so the general solution is a combination of $\varphi^{n}$ and
$\psi^{n}$, with the coefficients fixed by $F_{0}$ and $F_{1}$. Growth is
governed by the larger root; the smaller one decays. The rule is called a
linear recurrence of order two because the order counts its memory, and
linearity is what makes the solutions a vector space rather than a set.

### The demonstration

Write out the first terms: $F_{0}=0$, $F_{1}=1$, $F_{2}=1$, $F_{3}=2$,
$F_{4}=3$, $F_{5}=5$, $F_{6}=8$, $F_{7}=13$, $F_{8}=21$, $F_{9}=34$,
$F_{10}=55$. Four claims about the sequence can be checked against this list.

First, Cassini’s identity: $F_{n+1}F_{n-1}-F_{n}^{2}=(-1)^{n}$. At $n=6$ the
left side is $13\cdot5-8^{2}=65-64=1$, and $(-1)^{6}=1$. At $n=7$ it is
$21\cdot8-13^{2}=168-169=-1$, and $(-1)^{7}=-1$. The identity is exact, and the
sign alternation is visible in the two checks.

Second, the recurrence can be written as a matrix acting on a pair:

$$
\begin{pmatrix}1&1\\1&0\end{pmatrix}^{10}
=\begin{pmatrix}89&55\\55&34\end{pmatrix}
=\begin{pmatrix}F_{11}&F_{10}\\F_{10}&F_{9}\end{pmatrix},
$$

which is verified by induction on the exponent: the top-left entry of the $n$th
power satisfies the recurrence in $n$, starts at $1$ for $n=0$ and $1$ for
$n=1$, and therefore equals $F_{n+1}$.

Third, Binet’s formula, $(\varphi^{n}-\psi^{n})/\sqrt5$, gives an integer for
every $n$. At $n=10$ the exact computation is

$$
\frac{\varphi^{10}-\psi^{10}}{\sqrt5}=\frac{56320\sqrt5/1024}{\sqrt5}=55=F_{10}.
$$

The two powers have the same rational part and opposite multiples of $\sqrt5$,
so the subtraction cancels the rational part and leaves an integer multiple of
$\sqrt5$. None of these checks proves Binet’s formula. The proof is that both
sides satisfy the same recurrence and agree at $n=0$ and $n=1$, which forces
them to agree everywhere.

Fourth, the ratio of consecutive terms. $89/55=1.61818\ldots$ departs from
$\varphi$ by about $0.00015$, and the previous ratio $55/34$ departs in the
opposite direction by about $0.00039$, a factor near $0.382$. That factor is
$1/\varphi^{2}$, the rate at which the $\psi^{n}$ term shrinks relative to
$\varphi^{n}$.

### The significance

The closed form turns a recursive definition into a statement about size.
Because $|\psi|<1$, the term $\psi^{n}$ tends to $0$, so $F_{n}$ is the nearest
integer to $\varphi^{n}/\sqrt5$ for every $n\ge0$; at $n=10$ that quotient is
$55.0036\ldots$, whose nearest integer is $55$. The recurrence also counts
things: $F_{n+1}$ is the number of ways to tile a strip of length $n$ with
squares and dominoes, since the first tile is either a square, leaving a strip
of length $n-1$, or a domino, leaving one of length $n-2$. That is the
recurrence again, with the same initial values.

### The connections

**[015](#w015)** derives the golden ratio as the positive root of the same
quadratic, and gives the closed form used here. **[021](#w021)** treats general
linear recurrences, for which this sequence is the standard example and the
characteristic equation the general method. **[004](#w004)** describes the
Euclidean algorithm, whose slowest case is a pair of consecutive Fibonacci
numbers: the quotients are all $1$ until the final step, so the remainders
shrink as slowly as the algorithm allows.

### The reflection

A recurrence with two terms of memory is not a formula for the $n$th term; it
is a rule for producing one. The closed form shows that the rule and the
geometry of the golden ratio are one fact seen twice. The exponential rate is a
property of the rule rather than of the seeds: change the seeds and the same
rate survives, change the coefficients and it does not.
