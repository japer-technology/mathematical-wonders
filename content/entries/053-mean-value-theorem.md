---
id: '053'
slug: mean-value-theorem
title: Mean value theorem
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
  latex: f' (c)=[f(b)-f(a)]/(b-a)
  source: f′(c)=[f(b)-f(a)]/(b-a)
  confidence: high
  notes: []
symbols:
- symbol: f
  meaning: the function, continuous on the closed interval from a to b and differentiable inside it
  status: unverified
- symbol: a, b
  meaning: the endpoints of the interval, with a less than b
  status: unverified
- symbol: c
  meaning: a point strictly between a and b whose existence the theorem asserts
  status: unverified
- symbol: f'
  meaning: the derivative of f, evaluated at the interior point c
  status: unverified
- symbol: '[f(b)-f(a)]/(b-a)'
  meaning: the average rate of change, the slope of the chord joining the endpoints of the graph
  status: unverified
connection: "an average over an interval ↔ a derivative at one instant inside it"
payoff: "The chord-tilting reduction to Rolle that converts interval averages into pointwise derivative facts, licensing monotonicity arguments"
connections:
- '052'
- '054'
- '177'
sources: []
status: editorial-review
accessibility:
  spoken: There is a point c strictly between a and b at which the derivative of f equals the change in f from a to b divided by the length of the interval.
  equations:
  - alt: g of x equals f of x minus the chord, that is, minus f of a plus the fraction f of b minus f of a over b minus a, times x minus a.
    note: the auxiliary function that reduces the theorem to Rolle’s theorem
  equations:
    - alt: "The auxiliary function g of x equals f of x minus the secant line f of a plus the quotient f of b minus f of a over b minus a, times x minus a."
  status: auto
editorial:
  imported: false
  word_count: 1117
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
  - the car in the opening is illustrative, and a measured speed trace would make the connection to enforcement concrete
  - the Lipschitz bound and the two hypothesis-failure examples are standard textbook material with no bibliography entry yet; a modern real-analysis reference is in the bibliography (added 2026-11-27)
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

A car covers 120 kilometres in two hours, so its average speed is 60
kilometres an hour. The mean value theorem licenses the next sentence: at
some instant during the journey the speedometer read exactly 60. That is not
a platitude about averages. A car that averaged 60 without ever reading 60
would have to move from below 60 to above 60 without passing through it,
and a speedometer needle does not jump. The theorem is the bridge from a
fact about an interval to a fact about an instant, and most inequalities in
analysis cross that bridge.

### The expression

The statement is an existence claim, not a formula for a number. It says
that some point $c$ strictly inside the interval has derivative equal to the
chord slope, and it says nothing about where that point is or how to find
it. The content is the guarantee.

Two hypotheses carry it: $f$ continuous on the closed interval $[a,b]$, and
differentiable on the open interval $(a,b)$. The asymmetry is deliberate.
Continuity is needed at the endpoints because the chord uses $f(a)$ and
$f(b)$; differentiability is needed only inside, because the conclusion
concerns an interior point. Both hypotheses are essential, as the failures
below show.

### The meaning

A derivative cannot avoid its own average. If the chord slope is $m$, the
function cannot rise faster than $m$ at every point, since that would carry
it past $f(b)$; nor can it rise slower than $m$ everywhere, since that would
leave it short. Somewhere it matches.

The useful reading is comparative. The theorem converts information about
$f'$ into information about $f$, and the conversion is an equality at an
unknown point rather than an estimate. That is why it proves inequalities
and uniqueness statements instead of computing values: what it delivers is
the existence of a witness, and the witness can then be used without ever
being located.

### The symbols

$f$ is a real-valued function on the interval. $a$ and $b$ are its
endpoints, with $a<b$. The letter $c$ names the interior point whose
existence is asserted; it is a bound variable, not a constant of the
problem. $f'$ is the derivative of $f$, and the fraction on the right is the
average rate of change. The front-matter table records the same symbols.

### The discovery

Rolle stated a special case in 1691, for polynomials and in algebraic
language, at a time when the derivative had not been separated from the
algebra of equations. Lagrange made the general statement the foundation of
his calculus in the Théorie des fonctions analytiques of 1797, deriving
Taylor series from it and trying to do without limits altogether. Cauchy’s
Résumé of 1823 gave the theorem in the form above, with continuity and
differentiability as explicit hypotheses.

The order is worth noticing: the result was used as a foundation before its
hypotheses were stated. What looks like a lemma in a modern course was, for
Lagrange, the principle on which the subject rested. The dates and the
wording of the original statements need checking against the sources.

### The insight

Subtract the chord. Define

$$
g(x)=f(x)-\left(f(a)+\frac{f(b)-f(a)}{b-a}(x-a)\right).
$$

Then $g(a)=g(b)=0$, and $g'(x)=f'(x)-m$ where $m$ is the chord slope. Rolle’s
theorem applied to $g$ gives a point $c$ with $g'(c)=0$, which is exactly
$f'(c)=m$. The arbitrary chord has been tilted to the horizontal, and the
general case has become the special case.

Rolle in turn rests on compactness. A continuous function on a closed
bounded interval attains a maximum. If it is not constant, the maximum is
interior, and at an interior maximum the difference quotients from the left
and from the right have opposite signs; if the derivative exists there, it
must be zero. The mechanism is that a continuous function on a closed
interval has somewhere to turn around.

### The demonstration

Take $f(x)=x^{2}$ on $[1,3]$. The chord slope is $(9-1)/(3-1)=4$, and
$f'(c)=2c$; setting $2c=4$ gives $c=2$, inside the interval. Here the
witness can be found because the derivative is monotone; in general it
cannot.

Two failures mark the hypotheses. On $[-1,1]$ the function $|x|$ is
continuous, and its chord slope is $0$, but its derivative is $1$ to the
right of the origin and $-1$ to the left, never $0$: differentiability
fails at the interior point. The function $1/x$ on $[-1,1]$ has chord slope
$1$ and derivative $-1/x^{2}$, which is negative everywhere; continuity on
the closed interval fails at the origin, and with it the conclusion.

A consequence used constantly is the Lipschitz bound. For any two points,
$\sin x-\sin y=\cos(c)(x-y)$ with $|{\cos c}|\le1$, so
$|{\sin x-\sin y}|\le|x-y|$. At $x=1$ and $y=1.2$ the left side is $0.0906$
and the right side is $0.2$, and the first is below the second as the
bound requires.

### The significance

The sign of the derivative decides monotonicity, and this theorem is the
proof. If $f'>0$ throughout an interval, then for any $x<y$ the difference
$f(y)-f(x)$ equals $f'(c)(y-x)$ with the first factor positive and the
second positive, so $f(y)>f(x)$. Every increasing-decreasing analysis, every
first-derivative test for a maximum, and every uniqueness argument that
begins “suppose there were two solutions” runs on that consequence.

The same bound is what makes existence theory for differential equations
work. A derivative bounded by $M$ gives $|f(x)-f(y)|\le M|x-y|$, a Lipschitz
condition, and a Lipschitz condition is what contracts the Picard iteration
to a single fixed point. The theorem also supplies the error term in
Taylor’s theorem, where it is applied repeatedly rather than once.

### The connections

**[052](#w052)** uses the theorem to prove the fundamental theorem of
calculus: each increment of a telescoping sum is a derivative times a width.
**[054](#w054)** iterates it, since Taylor’s theorem is this statement
applied to a remainder that has been made to vanish at one more point.
**[177](#w177)** needs the Lipschitz bound that a bounded derivative
supplies, which is how this local statement becomes an existence theorem for
solutions of a differential equation.

### The reflection

The theorem does not say where the instant is. It says that a statement
about an interval has a consequence at a point, and that is enough to turn
inequalities about derivatives into inequalities about functions. The
witness is unnamed and unusable as a number, and the arguments that use it
never need it as one.
