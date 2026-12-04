---
id: '058'
slug: lhopital-rule
title: L’Hôpital’s rule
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
  kind: mixed
  latex: \lim f/g = \lim f' /g' \text{under suitable conditions}
  source: lim f/g = lim f′/g′ under suitable conditions
  confidence: high
  notes: []
symbols:
  - symbol: f
    meaning: the numerator function, differentiable on a punctured neighbourhood of the point
    status: verified
  - symbol: g
    meaning: the denominator function, differentiable and nonzero near the point but at the point itself
    status: verified
  - symbol: a
    meaning: the point at which the two limits are taken
    status: verified
  - symbol: x
    meaning: the variable approaching a, written x tends to a
    status: verified
  - symbol: f′
    meaning: the derivative of the numerator, whose ratio to the derivative of the denominator is compared
    status: verified
  - symbol: g′
    meaning: the derivative of the denominator, required to be nonzero near the point
    status: verified
  - symbol: L
    meaning: the common limiting value, when it exists
    status: verified
connection: "two vanishing quantities ↔ the ratio of their rates"
payoff: "The Cauchy mean value argument behind the rule, and the growth hierarchy it reveals among powers, logarithms and exponentials"
connections:
  - '049'
  - '053'
  - '054'
sources:
- lhopital1696
- cauchy1823
status: editorial-review
accessibility:
  spoken: The limit of f over g equals the limit of f prime over g prime, provided both functions vanish or both grow without bound and the second limit exists.
  equations:
    - alt: The difference f of x minus f of a, divided by the difference g of x minus g of a, equals the derivative of f at an intermediate point c divided by the derivative of g at that same point.
      note: Cauchy’s mean value theorem, the engine of the proof
  status: auto
editorial:
  imported: false
  word_count: 1034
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
  - mathematical review by the author not yet recorded
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: the 1694 arrangement (letter of 17 March 1694, a stipend of 300 livres) and the first appearance of the rule in Bernoulli's letter of 22 July 1694 confirmed via the published correspondence (Springer chapter; secondary account); Cauchy's proof located in the Addition of the 1823 Résumé des leçons (cauchy1823); bib addition proposed for the Bernoulli correspondence (spiess1955)"
  - the oscillation example in the demonstration was re-derived and checked; independent mathematical review remains open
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

Put $x=0$ into $\sin x/x$ and the expression becomes $0/0$, which is not a
number but a stand-off. The ratio of two vanishing quantities can settle
anywhere: $x/x$ tends to $1$, $x^2/x$ to $0$, $x/x^2$ blows up. L’Hôpital’s
rule resolves the stand-off by comparing the rates at which the two quantities
vanish, using derivatives instead of algebra. It is a workhorse of first-year
calculus and a frequent source of error, because the conditions that make it
work are exactly the ones a hurried calculation skips.

### The expression

Its content is conditional. Suppose $f$ and $g$ are differentiable on a
punctured neighbourhood of $a$, with $g'(x)\neq0$ there. Suppose either that
both functions tend to $0$ at $a$, or that both grow without bound. If the
limit of $f'/g'$ exists, finite or infinite, then the limit of $f/g$ exists
and the two are equal.

Four clauses carry the weight: differentiability, a nonvanishing derivative in
the denominator, one of the two indeterminate forms, and the existence of the
limit of the quotient of derivatives. For some functions $f/g$ has a limit
while $f'/g'$ oscillates without one, and the rule says nothing about them.

### The meaning

The rule is a comparison of first-order behaviour. Near $a$, a differentiable
function is approximately its tangent, so $f(x)\approx f'(a)(x-a)$ and
$g(x)\approx g'(a)(x-a)$; the common factor cancels and the ratio tends to
$f'(a)/g'(a)$. When both derivatives vanish as well, the same argument applies
one level down, which is why the rule can be iterated.

The picture is a race between two quantities heading for the same place. What
decides the ratio is not where they are going but how fast they get there.
Taylor’s theorem makes the same comparison with more terms and fewer
surprises; the rule is its first-order shadow.

### The symbols

$f$ and $g$ are the numerator and denominator, differentiable on a punctured
neighbourhood of $a$, which means on an interval around $a$ with $a$ itself
removed. $x$ is the variable tending to $a$, and $f'$ and $g'$ are the
derivatives, each evaluated at the running value of $x$ rather than at $a$.
The requirement $g'(x)\neq0$ keeps the quotient of derivatives defined near
the point. The labels $0/0$ and $\infty/\infty$ name forms, not quotients: no
division is taking place, and the notation is a shorthand for the pair of
limits.

### The discovery

The rule is named for Guillaume de l’Hôpital, who published it in 1696 in
Analyse des infiniment petits, the first textbook of the differential
calculus. The mathematics was not his. Johann Bernoulli had been engaged by
the Marquis in 1694 to supply mathematical discoveries in exchange for a
stipend, and the rule appears in their correspondence; the book presents the
rule itself without acknowledgement, though its preface does thank Leibniz and
the Bernoullis in general terms.

The attribution has been contested ever since, and the name “Bernoulli’s rule”
is used in some countries. Cauchy gave a rigorous proof in the 1820s using the
mean value theorem, and the infinite case entered the theorem through later
nineteenth-century treatments. It is a rare case where the historical record
is not thin but awkward.

### The insight

Everything follows from Cauchy’s mean value theorem applied to the pair. For
$x$ near $a$, provided $g(x)\neq g(a)$, there is a point $c$ between $a$ and
$x$ with

$$
\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(c)}{g'(c)}.
$$

In the $0/0$ case the left side is $f(x)/g(x)$. As $x$ tends to $a$, the
intermediate point $c$ is squeezed towards $a$ as well, so the ratio of
functions is trapped by a ratio of derivatives at a point converging to $a$.
If the derivative ratio settles, the function ratio has nowhere else to go.

Every hypothesis has a job. $g'(x)\neq0$ keeps the right side defined,
$g(x)\neq0$ near $a$ keeps the left side defined, and the existence of the
limit of $f'/g'$ closes the trap. Without it the left side can behave well
while the right side oscillates, which is why the implication runs one way
only.

### The demonstration

Apply the rule twice to $(e^x-1-x)/x^2$ at the origin. Numerator and
denominator both vanish, and the quotient of derivatives is $(e^x-1)/(2x)$,
which is still $0/0$ at $0$. A second application gives $e^x/2$, which tends
to $1/2$. So the original limit is $1/2$, and a Taylor expansion confirms it:
$e^x=1+x+x^2/2+\cdots$, so the quotient is $1/2+O(x)$.

The same procedure on $(\sin x-x)/x^3$ takes three steps: $(\cos x-1)/(3x^2)$,
then $-\sin x/(6x)$, then $-\cos x/6$, whose limit is $-1/6$. The Taylor
series $x-x^3/6+\cdots$ gives the same number, and the agreement is no
accident: each step strips one order from both expansions.

A proof sketch for the $0/0$ case runs as follows. Extend $f$ and $g$ by
setting $f(a)=g(a)=0$. On the interval between $a$ and $x$ the pair satisfies
Cauchy’s mean value theorem, so $f(x)/g(x)=f'(c)/g'(c)$ for some $c$ strictly
between them. As $x$ tends to $a$, so does $c$; if $f'/g'$ tends to $L$, then
$f/g$ tends to the same $L$. The proof is short because the mean value theorem
has already done the work.

The failure is worth seeing. Let $f(x)=x^2\sin(1/x)$ for $x\neq0$ and
$f(0)=0$, and let $g(x)=x$. Then $f(x)/g(x)=x\sin(1/x)$, which tends to $0$.
But $f'(x)=2x\sin(1/x)-\cos(1/x)$, so $f'/g'$ oscillates between values near
$-1$ and $1$ and has no limit. Applying the rule here produces no answer, and
concluding that the original limit fails would be wrong. The rule is an
implication, not an equivalence.

### The significance

Its practical role is to settle ratios that appear when a formula is evaluated
at a degenerate point: the efficiency of a cycle, the behaviour of a
thermodynamic coefficient at a critical point, the small-angle limit of a
pendulum. Each is a $0/0$ or $\infty/\infty$ form that a derivative converts
into a number.

Its conceptual role is comparative growth. Repeated application gives the
hierarchy in which $\ln x$ grows slower than any positive power and any power
grows slower than $e^x$, which is the vocabulary of asymptotic analysis and of
the complexity estimates attached to algorithms. A comparison of functions
near a point becomes a comparison of their rates, and that is why the notation
for asymptotic order can be manipulated with derivatives.

### The connections

**[049](#w049)** defines the limit that the rule computes; the theorem
replaces one limit with another of the same kind, which is why it can be
applied repeatedly. **[053](#w053)** is the proof engine: Cauchy’s mean value
theorem applied to the pair produces the intermediate point that traps the
ratio. **[054](#w054)** explains what repeated application is doing, since
each step compares the next term of two Taylor expansions.

### The reflection

The rule is a theorem with a narrow door. It converts one limit into another
only when the second exists, and it is silent when the derivative ratio
oscillates. Used with that condition in view, it is a sharp instrument; used
as a reflex, it produces confident answers to questions that were never well
posed.
