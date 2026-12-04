---
id: '052'
slug: fundamental-theorem-calculus
title: Fundamental theorem of calculus
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: \int _{a}^{b} f' (x)dx = f(b)-f(a)
  source: ∫ₐᵇ f′(x)dx = f(b)-f(a)
  confidence: medium
  notes:
  - 'left in math mode as variables: dx'
symbols:
- symbol: a, b
  meaning: the endpoints of the interval, with a less than b by convention
  status: unverified
- symbol: x
  meaning: the variable of integration, and the upper limit in the accumulation function
  status: unverified
- symbol: t
  meaning: a dummy variable used for the integration variable when x is the upper limit
  status: unverified
- symbol: f
  meaning: a function differentiable on the interval, whose derivative is being integrated
  status: unverified
- symbol: f'
  meaning: the derivative of f, the integrand on the left-hand side
  status: unverified
- symbol: dx
  meaning: the differential recording the variable of integration and the limiting width of the pieces
  status: unverified
- symbol: F
  meaning: the accumulation function, the integral of f from a to x
  status: unverified
connection: "an accumulated rate ↔ the net change between two endpoints"
payoff: "The telescoping observation that sums of differences collapse, making differentiation and integration inverses and computation possible"
connections:
- '053'
- '056'
- '059'
sources: []
status: editorial-review
accessibility:
  spoken: The integral from a to b of f prime of x with respect to x equals f of b minus f of a.
  equations:
  - alt: The sum from i equals one to n of three times two i over n, squared, times two over n, equals twenty-four over n cubed times the sum of the first n squares, which equals four times n plus one times two n plus one, divided by n squared.
    note: the Riemann sum for the worked example, summed in closed form
  - alt: The integral from zero to two of three x squared with respect to x equals x cubed evaluated between zero and two, which is eight minus zero, which is eight.
    note: the same integral evaluated with an antiderivative
  equations:
    - alt: "The Riemann-sum approximation: the sum from i equals one to n of three times two i over n, all squared, times two over n, equals twenty-four over n cubed times the sum of i squared, which equals four times n plus one times two n plus one, over n squared."
    - alt: "The exact integral: the integral from zero to two of three x squared equals x cubed evaluated between zero and two, which is eight."
  status: auto
editorial:
  imported: false
  word_count: 1009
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
  - the claim that the theorem was used as a technique before it was stated as a theorem needs a history-of-mathematics source
  - the Volterra example is verified against Volterra’s 1881 memoir in the Giornale di Matematiche (volume 19); a bib entry is recorded (added 2026-11-27)
  - the dates for Leibniz’s integral sign (manuscripts 1675, print 1686) are standard but rest on no recorded source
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

Sweep a vertical line under the parabola $y=x^{2}$ from $0$ to $x$ and track
the area it has passed. The area is $x^{3}/3$. Differentiate that and the
height of the curve returns, $x^{2}$. Nothing in the two questions suggested
a connection: one asks for a slope at a point, the other for a total
accumulated over an interval. The fundamental theorem says the two
operations are inverse, and the proof is one observation about a sum whose
terms cancel.

### The expression

What is asserted is a theorem, and it is one half of the theorem: integrating
a derivative over an interval recovers the net change in the original
function. The integrand on the left is a derivative, not an arbitrary
function, and that is what makes the right side a pair of endpoint values
rather than a new function of $x$.

The hypotheses matter: $f$ differentiable on $[a,b]$ with $f'$ Riemann
integrable there, which is automatic when $f'$ is continuous. The other half
of the theorem is the one used to differentiate integrals. If
$F(x)=\int_{a}^{x}f(t)\,dt$, then $F'(x)=f(x)$ at every point where $f$ is
continuous. Read together, the halves say that differentiation and
integration undo one another, up to the constant an indefinite integral is
allowed to carry.

### The meaning

An integral accumulates a rate; the theorem says the accumulation of a rate
returns the net change. Picture a running total whose increments are
$f'(x)\,dx$. As the sweep moves, each increment is added, and at the end the
intermediate values have cancelled in pairs, leaving only what happened at
the two ends.

That cancellation explains the shape of every application. Distance is the
accumulation of speed, the change in a population is the accumulation of its
growth rate, and the work done by a force is the accumulation of force along
a path. In each case the integral answers how much in total, and the theorem
answers it from the endpoints of an antiderivative.

### The symbols

$a$ and $b$ are the endpoints, with $a<b$ by convention; reversing them
changes the sign of the integral. $x$ is the variable of integration, and
also the upper limit in the accumulation function, so $t$ is used for the
dummy variable when both appear in one expression. $f'$ is the derivative of
$f$ and the integrand. $dx$ records the variable and the limiting width of
the pieces being summed. The front-matter table lists these symbols.

### The discovery

Barrow’s Lectiones geometricae, published in 1670, contains the inverse
relation between tangents and areas in geometric form; Barrow held the
Lucasian chair at Cambridge before Newton, and Newton learned the problem
from him. Newton’s De Analysi, circulated from 1669, and Leibniz’s calculus
of 1684 turned the relation into a method. Leibniz’s integral sign appears
in his manuscripts in 1675 and in print in 1686.

The name is later than the result. For a century and a half the theorem was
a technique rather than a theorem, used by writers who could not have stated
its hypotheses. Cauchy’s lectures of the 1820s gave it a proof from limits.
The dates need checking against the sources; the priority claims are
contested in detail though not in outline.

### The insight

Telescoping. Take a partition $a=x_0<x_1<\cdots<x_n=b$. Then
$f(b)-f(a)$ equals the sum of the increments
$f(x_i)-f(x_{i-1})$ over the subintervals, because every interior value
appears twice with opposite signs. By the mean value theorem each increment
equals $f'(c_i)(x_i-x_{i-1})$ for some $c_i$ inside that subinterval, so the
sum is a Riemann sum for $f'$. Refining the partition makes the sums
converge to the integral, and the identity survives the limit.

The mechanism generalises. Differentiation is a difference and integration
is a sum, and the two are inverse because summing differences always
telescopes. The theorem is the statement that this algebraic triviality
survives the passage to a limit, which is the only part that needs proof.

### The demonstration

Compute $\int_{0}^{2}3x^{2}\,dx$ twice.

By Riemann sums, with $n$ equal subintervals and sample points at the right
endpoints,

$$
\sum_{i=1}^{n}3\left(\frac{2i}{n}\right)^{2}\frac{2}{n}
=\frac{24}{n^{3}}\sum_{i=1}^{n}i^{2}
=\frac{4(n+1)(2n+1)}{n^{2}},
$$

which is $9.24$ at $n=10$, $8.1204$ at $n=100$ and $8.012004$ at $n=1000$.
The limit is $8$.

By the theorem, an antiderivative of $3x^{2}$ is $x^{3}$, so

$$
\int_{0}^{2}3x^{2}\,dx=\left[x^{3}\right]_{0}^{2}=8-0=8.
$$

The routes agree and the second takes one line. The first is not wasted,
because it shows why they agree. Choose the sample point in each subinterval
at the mean-value point $c_i$; then each term $3c_i^{2}(x_i-x_{i-1})$ is
exactly $x_i^{3}-x_{i-1}^{3}$, and the sum equals $8$ for every $n$, not
merely in the limit. Any other choice of sample points converges to the same
number, which is what the integrability of $f'$ supplies.

### The significance

Antiderivatives replaced limits of sums as the way integrals are computed.
Every table of integrals and every substitution rests on the theorem: it
licenses a search for a function whose derivative is the integrand instead
of a computation with partitions. Without it the integral would remain a
definition and never become a tool.

Differential equations inherit the same licence. Solving $dy/dt=g(t)$ is
integration, and the theorem identifies the solution with an antiderivative.
Probability uses the other half: a density is the derivative of its
distribution function, so the theorem converts between the two descriptions
of a random variable.

The hypotheses are not decoration. Volterra, in the 1880s, constructed a
differentiable function with a bounded derivative that is not Riemann
integrable. For such a function the left side of the identity has no value
while the right side does. That failure is one reason the Riemann integral
was later replaced by the Lebesgue integral, where the theorem holds under
weaker conditions.

### The connections

**[053](#w053)** is the tool in the proof: the mean value theorem turns each
increment into a derivative times a width, which is what makes the Riemann
sum equal the telescoping total. **[056](#w056)** is the theorem applied to a
product, which yields integration by parts as the integral of the product
rule. **[059](#w059)** constructs the Riemann integral that the identity is
about, and its limit of sums is what the demonstration computes with.

### The reflection

Two operations invented for different purposes turned out to be inverse, and
the reason is an algebraic fact with a proof rather than a coincidence to be
admired: sums of differences telescope. The theorem is that fact surviving a
limit, and its content is that accumulating a rate and differentiating an
accumulation are one relation read in two directions.
