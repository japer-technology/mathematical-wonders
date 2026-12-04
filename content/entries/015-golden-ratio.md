---
id: '015'
slug: golden-ratio
title: Golden ratio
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
  latex: \varphi = (1+\sqrt{5})/2, \varphi ^{2}=\varphi +1
  source: φ = (1+√5)/2, φ²=φ+1
  confidence: high
  notes: []
symbols:
  - symbol: φ
    meaning: the golden ratio, the positive root of x squared equals x plus one
    status: unverified
  - symbol: ψ
    meaning: the other root of the same quadratic, equal to one minus phi, approximately minus 0.618
    status: unverified
  - symbol: √5
    meaning: the positive square root of five, the discriminant of the quadratic
    status: unverified
  - symbol: n
    meaning: a positive integer index in the series and in the continued fraction
    status: unverified
  - symbol: x
    meaning: the variable of the map x maps to one plus one over x
    status: unverified
connection: "self-similarity of a length ↔ the growth rate of a recurrence"
payoff: "The fixed-point reading of x equals one plus one over x, and a clear separation of its mathematics from cultural claims"
connections:
  - '014'
  - '007'
  - '088'
sources: []
status: editorial-review
accessibility:
  spoken: phi equals one plus the square root of five, all divided by two, and phi squared equals phi plus one.
  equations:
    - alt: phi squared equals one plus the square root of five, squared, divided by four, which equals six plus two root five over four, which equals three plus root five over two, which equals phi plus one.
      note: exact verification of the defining identity
    - alt: The sum from n equals one to infinity of phi to the power minus n equals phi inverse divided by one minus phi inverse, which equals phi.
      note: geometric series with ratio phi inverse
  status: auto
editorial:
  imported: false
  word_count: 1185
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
    - Euclid's extreme and mean ratio (Book VI, definition 3, with the construction in II.11) and Book XIII, Proposition 8, which cuts a pentagon diagonal in extreme and mean ratio with the greater segment equal to the side, were checked against Heath's translation (euclid1908)
    - Pacioli's De divina proportione was checked; printed in Venice in 1509 by Paganino Paganini, and the modern label golden section is a nineteenth-century term (Wolff 1833, Ohm 1835), both as the entry says
    - the worked numbers were recomputed; phi squared equals phi plus one, one over phi equals phi minus one (about 0.618), the geometric series sums to phi, the fixed-point derivative has magnitude about 0.382, and the pentagon diagonal over the side equals two times the cosine of 36 degrees, which is phi
    - the fixed-point convergence argument was recomputed and holds; an independent mathematical review is still wanted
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

A number that equals its own reciprocal plus one is forced to be irrational,
and forced to be approximately $1.618$. That is the whole of the golden
ratio’s mathematical content, and it is enough to generate the regular
pentagon, the continued fraction of all ones and the growth rate of the
Fibonacci sequence. The cultural claims about architecture and beauty are a
separate matter: they are empirical claims about particular objects, and the
algebra does not establish them. This entry keeps the two apart, because the
algebra is exact and the cultural claims are not.

### The expression

The display states two things at once. The first is a definition: $\varphi$ is
the positive root of $x^{2}-x-1=0$, written out with the quadratic formula. The
second is an identity, $\varphi^{2}=\varphi+1$, which is the defining equation
rearranged. The pair is redundant by design: the value and the equation are two
views of one number. The quadratic has a second root,
$\psi=(1-\sqrt5)/2\approx-0.618$, and the identity holds for $\psi$ as well.
The positive root is selected because a ratio of lengths is positive; the
negative root solves the equation but is not a ratio.

### The meaning

Self-similarity is the model. A rectangle with sides in ratio $\varphi$ can be
cut into a square and a smaller rectangle similar to the original; the smaller
rectangle has the same shape, so the operation can be repeated without end.
Algebraically the same statement is $\varphi=1+1/\varphi$, which says that
adding a unit length to the shorter side converts it into the longer one. The
number is a fixed point of a transformation, and that is why it appears
wherever a process reproduces its own shape at a smaller scale. The fixed point
is attracting, which is a separate and checkable property.

### The symbols

$\varphi$ is the golden ratio, the positive root of $x^{2}=x+1$. $\psi$ is the
other root, negative and equal to $1-\varphi$. $\sqrt5$ is the positive square
root of five, which appears because the quadratic formula has discriminant
$1+4=5$. $n$ is a positive integer index in the series and in the continued
fraction. The notation $x\mapsto1+1/x$ names the map that sends a positive
number to one plus its reciprocal; $\varphi$ is its fixed point. The ellipsis
in $1.618\ldots$ marks a non-terminating decimal.

### The discovery

Euclid’s Elements contains the division of a line in extreme and mean ratio,
which is this ratio stated geometrically; the construction is there, but the
ratio is not singled out as a number with a name. The label “golden section” is
usually traced to the nineteenth century, and the Greek letter came later
still. Luca Pacioli’s De divina proportione, printed in the early sixteenth
century, gave the ratio a theological reading that the mathematics does not
require. The attribution of the modern name and the details of Pacioli’s text
await a check against the sources the entry names before this paragraph can be treated as final; the
mathematics does not depend on them.

### The insight

The mechanism is the equation $x^{2}=x+1$. Divide by $x$ and it becomes
$x=1+1/x$, which says that $\varphi$ is unchanged by the map
$x\mapsto1+1/x$. Substituting the right-hand side into itself repeatedly gives
the continued fraction $1+1/(1+1/(1+\cdots))$; truncating it gives ratios of
consecutive Fibonacci numbers. The same equation makes $\varphi$ a fixed point,
and the derivative of the map there is $-1/\varphi^{2}$, whose magnitude is
about $0.382$ and less than $1$. That inequality is why the iteration
converges, and it sets the rate: each step reduces the error by roughly that
factor.

### The demonstration

Start with the definition and check the identity exactly. Since
$\varphi=(1+\sqrt5)/2$,

$$
\varphi^{2}=\frac{(1+\sqrt5)^{2}}{4}=\frac{6+2\sqrt5}{4}
=\frac{3+\sqrt5}{2}=\varphi+1.
$$

The same computation run backwards gives $\varphi-1=1/\varphi$: multiplying
$\varphi$ by $\varphi-1$ gives $\varphi^{2}-\varphi=1$. So the reciprocal of
$\varphi$ is $\varphi-1\approx0.618$, the identity that makes the continued
fraction repeat.

The geometric series with ratio $1/\varphi$ sums to $\varphi$:

$$
\sum_{n=1}^{\infty}\varphi^{-n}
=\frac{\varphi^{-1}}{1-\varphi^{-1}}=\varphi,
$$

because $1-\varphi^{-1}=2-\varphi=1/\varphi^{2}$ and
$\varphi^{-1}\cdot\varphi^{2}=\varphi$. Numerically the partial sums are
$0.618034$, $1.000000$, $1.236068$ and $1.381966$, climbing towards
$1.61803398\ldots$ without reaching it.

Irrationality follows from the same quadratic. If $\varphi$ were rational, the
rational root theorem applied to $x^{2}-x-1$ would make it $\pm1$; but
$1-1-1=-1$ and $1+1-1=1$, so neither value is a root. A monic quadratic with
integer coefficients therefore has no rational root here, and $\varphi$ is
irrational. The argument is exact and does not rely on the decimal expansion.

The Fibonacci ratios can be checked on the same footing: $1/1$, $2/1$, $3/2$,
$5/3$, $8/5$, $13/8$, $21/13$, $34/21$, $55/34$, $89/55$. The values approach
$1.618$ from alternating sides, and the error contracts by a factor near
$-0.382$ at each step, which is $-1/\varphi^{2}$ again.

The continued fraction supplies one more check. Its truncations are $1$, $2$,
$3/2$, $5/3$, $8/5$ and $13/8$, which are exactly the ratios of consecutive
Fibonacci numbers. Each truncation is the previous one inverted and increased
by one, which is exactly the map $x\mapsto1+1/x$ applied over and over.

### The significance

Because $\varphi$ is the dominant root, it governs every sequence that
satisfies the same recurrence, not only Fibonacci’s: the Lucas numbers, and any
process whose state updates by adding two previous values. In geometry the
ratio appears in the regular pentagon, where the ratio of the diagonal to the
side is exactly this number, and in the coordinates of the regular icosahedron
and dodecahedron. Those are theorems about those figures. The claim that a
particular building uses the ratio is a measurement claim about the building,
and it is settled by measurement, not by the algebra.

### The connections

**[014](#w014)** gives the recurrence whose growth rate this number is, and the
closed form that connects the two. **[007](#w007)** proves that $\sqrt2$ is
irrational, and the argument here is the same in kind: $\varphi$ is a root of a
monic quadratic with integer coefficients and has no rational root.
**[088](#w088)** treats continued fractions, and $\varphi$ is the standard
example of a quadratic irrational whose expansion is periodic with the shortest
possible period, a single repeated one; its convergents are the ratios of
consecutive Fibonacci numbers.

### The reflection

The golden ratio is exact and its cultural reputation is not. What survives of
the reputation is the part that can be derived: the self-similarity, the
continued fraction and the growth rate. Those are consequences of one quadratic
equation, and they hold for any figure or sequence that satisfies it. The rest
depends on measurements of particular objects, and measurements can be wrong.
