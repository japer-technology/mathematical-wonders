---
id: '050'
slug: the-derivative
title: The derivative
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
  latex: f' (x)=\lim _{h\to 0}[f(x+h)-f(x)]/h
  source: f′(x)=lim_{h→0}[f(x+h)-f(x)]/h
  confidence: high
  notes: []
symbols:
- symbol: f
  meaning: the function being differentiated, real-valued on an open interval containing x
  status: unverified
- symbol: x
  meaning: the point at which the rate of change is taken
  status: unverified
- symbol: h
  meaning: the step in the input, a real number near zero but never equal to zero
  status: unverified
- symbol: f'(x)
  meaning: the derivative of f at x, the limit of the difference quotient
  status: unverified
- symbol: m
  meaning: the number multiplying h in the linear approximation of f near x
  status: unverified
- symbol: r(h)
  meaning: the remainder in the linear approximation, with r(h) divided by h tending to zero
  status: unverified
connection: "a change over an interval ↔ the rate at a single instant"
payoff: "The linear-approximation definition that measures error size, generalising to matrices and operators in higher dimensions"
connections:
- '053'
- '057'
- '058'
sources: []
status: editorial-review
accessibility:
  spoken: The derivative of f at x equals the limit, as the step h tends to zero, of the change in f over that step divided by the step.
  equations:
  - alt: The quantity two plus h cubed minus eight, all divided by h, equals twelve plus six h plus h squared.
    note: the difference quotient of the worked example, simplified
  equations:
    - alt: "The worked difference quotient: the quantity two plus h cubed minus eight, all over h, equals twelve h plus six h squared plus h cubed, all over h, which simplifies to twelve plus six h plus h squared."
  status: auto
editorial:
  imported: false
  word_count: 1135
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
  - the single worked example is a cubic, so a second function, differentiated by the product or quotient rule, would test the definition further
  - the prime notation is now cited to Cajori (1928), who records it in the Théorie des fonctions analytiques of 1797; the related notation Euler used in 1770 is not mentioned in the entry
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

Draw a curve and the eye supplies a tangent at almost every point. The eye is
wrong at a corner. The function $|x|$ is continuous at the origin, has a
tangent at every other point, and has none there, and no amount of careful
drawing settles which points are which. Deciding needs a number, and the
number is a limit of ratios whose numerator and denominator both vanish. The
derivative is that limit.

### The expression

What is displayed is a definition, and the fraction on the right is not a
computation to be carried out but the object being defined. The numerator
$f(x+h)-f(x)$ is the change in output over a step $h$; the denominator is
the step itself; their ratio is the average rate of change over an interval
of length $|h|$. Letting $h$ tend to zero turns that average into a rate at
a point.

The limit is two-sided. The step may approach zero through positive or
negative values, and the two quotients must agree; when they do not, as for
$|x|$ at $0$, the derivative does not exist. The definition also requires
$f$ to be defined on an open interval around $x$; differentiability then
forces continuity there, and the converse fails.

### The meaning

The derivative is the number $m$ for which
$f(x+h)=f(x)+mh+r(h)$, with $r(h)/h$ tending to zero. That is the definition
rearranged, and it is the more useful form: near $x$ the function is a
straight line plus an error that vanishes faster than the step. The tangent
line is the graph of that linear part, so the geometry follows from the
approximation rather than the other way round.

Read that way, differentiation answers the question a scientist asks. If the
input moves by a small amount, how much does the output move, to first
order? The leftover is what a second derivative measures.

### The symbols

$f$ is the function, real-valued on an open interval containing $x$. $h$ is
the step, a real number near zero but never zero. $f'(x)$ is the derivative
at $x$: a number once $x$ is fixed, a function of $x$ across the interval.
The prime is Lagrange’s notation; $df/dx$ is Leibniz’s and $\dot f$ Newton’s.
The limit symbol carries its usual meaning, and the two-sided requirement is
what makes the definition a statement about a whole neighbourhood of $x$.
The front-matter table records each symbol.

### The discovery

Newton and Leibniz reached differentiation independently in the 1660s and
1670s, with different notation and different concerns. Newton’s fluxions
treated quantities as flowing and their rates as velocities; the tract De
Analysi circulated in manuscript from 1669 and was printed in 1711.
Leibniz’s Nova methodus pro maximis et minimis, published in the Acta
Eruditorum in 1684, presented a calculus of differentials, and his notation
proved the more durable. The priority dispute that followed settled nothing
about the mathematics. The definition above belongs to the nineteenth
century, when limits replaced infinitesimals, and the prime notation is
Lagrange’s, from the end of the eighteenth century.

### The insight

Differentiability is a statement about the size of the error in a linear
approximation. Write the change as $\Delta f=f(x+h)-f(x)$. The derivative
exists exactly when $\Delta f=mh+r(h)$ for some number $m$ and some
remainder with $r(h)/h$ tending to zero; the quotient in the definition is
then $m+r(h)/h$, whose limit is $m$.

That formulation does what the quotient cannot. It separates the first-order
part from the rest, so the error can be estimated rather than merely asserted
to vanish. And it generalises without change: in several variables $m$
becomes a matrix, the Jacobian, and in infinite dimensions a linear operator.
The quotient is a formula for the real line; the linear approximation defines
the derivative wherever a norm exists.

### The demonstration

Differentiate $f(x)=x^{3}$ at $x=2$ from the definition. The quotient is

$$
\frac{(2+h)^{3}-8}{h}
=\frac{8+12h+6h^{2}+h^{3}-8}{h}
=12+6h+h^{2},
$$

and as $h$ tends to zero this tends to $12$. Numerically the quotient is
$12.61$ at $h=0.1$, $12.0601$ at $h=0.01$ and $12.006001$ at $h=0.001$. The
excess over $12$ is $6h+h^{2}$, which is exactly the error the linearisation
makes and which shrinks with the step.

The corner case fails for a reason the algebra makes visible. At $x=0$ the
quotient for $|x|$ is $h/h=1$ when $h>0$ and $(-h)/h=-1$ when $h<0$. Two
one-sided limits, two different numbers, no limit. Continuity at $0$ is not
in question, since $|h|$ tends to $0$; differentiability is a strictly
stronger demand.

A physical instance attaches units to the same computation. If $s(t)=t^{3}$
metres at $t$ seconds, the average speed between $2$ and $2+h$ seconds is
$12+6h+h^{2}$ metres per second, and the speed at $t=2$ is $12$ metres per
second, a limit of averages.

### The significance

Newton’s second law is written with a second derivative, and the notation is
not decoration. Force determines acceleration, which is a rate of change of a
rate of change, and the equation only makes sense once both derivatives
exist. Every differential equation in this book inherits that requirement.

In computation the derivative makes root-finding and optimisation possible.
Newton’s method replaces a curve by its tangent and solves a linear equation;
gradient descent replaces a surface by its tangent plane. Both are the
linearisation above used as an algorithm, and both stall at exactly the
points where the definition fails.

Measurement supplies a third use. When a computed quantity depends on an
input known only to within a tolerance, the derivative converts the input
error into an output error. That conversion is why instrument specifications
quote a sensitivity alongside an accuracy.

### The connections

**[053](#w053)** turns the derivative into a statement about an interval:
the mean value theorem guarantees a point where the instantaneous rate
equals the average rate, which is what lets a bound on $f'$ control $f$.
**[057](#w057)** carries the definition into several variables, where the
number $m$ becomes the Jacobian matrix. **[058](#w058)** uses derivatives to
evaluate limits of quotients, replacing a ratio of vanishing quantities by a
ratio of their derivatives.

### The reflection

The derivative answers a question about a neighbourhood using data at a
point, and it is exact only in the limit. Every use of it is therefore an
approximation with a stated error, and the value of calculus rests on that
error being small enough to ignore or bound. The linearisation is not a
simplification of the function; it is the part that survives when the step
is taken to zero.
