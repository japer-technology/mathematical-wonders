---
id: '187'
slug: logistic-map
title: Logistic map
part:
  numeral: XII
  slug: differential-equations
  title: Differential Equations, Nonlinearity & Chaos
discipline: differential equations
themes:
  - differential-equations
  - dynamics
  - chaos
expression:
  kind: math
  latex: x_{n+1} = r x_{n}(1-x_{n})
  source: xₙ₊₁ = r xₙ(1-xₙ)
  confidence: high
  notes: []
symbols:
  - symbol: xₙ
    meaning: the population in generation n, expressed as a fraction of the largest population the environment supports
    status: unverified
  - symbol: xₙ₊₁
    meaning: the population in the following generation
    status: unverified
  - symbol: r
    meaning: the growth parameter, between zero and four, counting the offspring produced at low density
    status: unverified
  - symbol: n
    meaning: the generation number, a non-negative integer
    status: unverified
  - symbol: f
    meaning: the map taking x sub n to x sub n plus one
    status: unverified
  - symbol: x^*
    meaning: a fixed point of the map, satisfying f of x star equals x star
    status: unverified
  - symbol: f′(x*)
    meaning: the multiplier, the derivative at a fixed point or the product of derivatives around a cycle
    status: unverified
connection: "one quadratic rule ↔ a cascade of period doublings into chaos"
payoff: "The cascade mechanism, period doubling with shrinking parameter gaps, that generates chaos from one quadratic rule"
connections:
  - '188'
  - '189'
  - '190'
sources: []
status: editorial-review
accessibility:
  spoken: Each generation equals the growth parameter times the previous generation times one minus the previous generation.
  equations:
    - alt: The nonzero fixed point is one minus one over r, and its multiplier is two minus r.
      note: the fixed point and its stability
    - alt: The two-cycle points are r plus one plus or minus the square root of r minus three times r plus one, all divided by two r.
      note: the closed form for the period-two orbit
  status: auto
editorial:
  imported: false
  word_count: 1040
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
    - the Ulam–von Neumann and Metropolis–Stein–Stein attributions are verified against published sources but have no entries in research/references.bib (keys ulam1947, metropolis1973 proposed)
    - the invariant-interval claim c2 has no bibliography entry (key strogatz2015 proposed)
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

A population grows until it runs out of room, and the rule for next year’s
numbers is two multiplications and a subtraction. Set the growth parameter low
and the population settles to a steady value. Raise it a little and the
population begins to alternate between two values, then four, then eight.
Raise it further and the sequence stops repeating at all, though it stays
inside a fixed interval and never diverges.

No random number enters the calculation. Every term is determined exactly by
the one before it. The unpredictability is not noise added to a simple law; it
is produced by the law. That is the whole surprise of the logistic map, and it
is why a rule an ecologist might write on the back of an envelope became one
of the standard examples of deterministic chaos.

### The expression

The displayed expression is a first-order recurrence, not a differential
equation. Time is counted in whole generations, and the state is a single
number. The map takes an interval into itself: for $0\le r\le 4$ and
$0\le x_0\le 1$, every later value stays in $[0,1]$, so the iteration is
bounded. If $r$ exceeds four, some orbits leave the interval and the
population model loses its meaning.

The rule is a parabola with a maximum of $r/4$ at $x=1/2$. For $0<r<1$ the
only fixed point in the interval is zero, and it is stable: the population
dies out. At $r=1$ a nonzero fixed point appears, and the interesting
behaviour begins above $r=3$.

### The meaning

$x_n$ is the population as a fraction of the largest number the environment
can sustain. The parameter $r$ counts how many offspring each individual would
produce if there were no crowding at all. The factor $(1-x_n)$ is the
crowding: at $x_n=1$ the habitat is full and nothing survives to the next
generation.

The map is a feedback loop with a one-step delay. Nothing is remembered beyond
the previous value, which is why the model is so small; and nothing is linear,
which is why the loop can oscillate and then break up. Composition is where
the complexity lives: two steps of a curved map are not two steps of a
straight one.

### The symbols

$x_n$ is the population fraction in generation $n$, and $x_{n+1}$ the fraction
in the next. $r$ is the growth parameter, and $n$ runs over the non-negative
integers. $f(x)=rx(1-x)$ is the map, and $x^*$ denotes a fixed point, a value
with $f(x^*)=x^*$.

For a cycle, the multiplier is the product of $f'$ around the cycle. When its
absolute value is below one the cycle attracts nearby orbits; when it exceeds
one the cycle repels them.

### The discovery

The continuous version of the model is much older than the discrete one.
Verhulst proposed the logistic differential equation in 1838 as a description
of population growth limited by resources, and the name stuck to the shape.

The discrete map was studied for other reasons. It was used as a source of
pseudo-random numbers by Ulam and von Neumann in the 1940s, and Metropolis,
Stein and Stein enumerated its periodic orbits in 1973. Robert May’s short
paper in Nature in 1976 made the ecological point that a one-line model with a
single parameter could produce a period-doubling cascade, and that paper is
what put the map in front of a wide audience. Feigenbaum’s universality result
followed in 1978. The dates and the priority order need checking against the
published record.

### The insight

A fixed point is stable when the map contracts near it, which in one dimension
means $|f'(x^*)|<1$. For the logistic map $f'(x)=r(1-2x)$, so the nonzero
fixed point $x^*=1-1/r$ carries the multiplier

$$
x^{*}=1-\frac{1}{r},\qquad f'(x^{*})=2-r .
$$

That multiplier passes through $-1$ exactly at $r=3$.

What happens at that moment is the mechanism of the whole entry. The fixed
point does not merely become unstable; a two-cycle is born around it, and the
two-cycle inherits the stability the fixed point has lost. The same thing then
happens to the cycle: its multiplier falls to $-1$, a four-cycle appears, and
so on. Each step doubles the period, the parameter intervals shrink by a
factor approaching $4.669$, and the accumulation point is near $r=3.5699$.

### The demonstration

At $r=3.2$ the nonzero fixed point is $1-1/3.2=0.6875$ and its multiplier is
$2-3.2=-1.2$. Since the absolute value exceeds one, the fixed point repels.
The two-cycle satisfies a quadratic whose roots are

$$
x=\frac{r+1\pm\sqrt{(r-3)(r+1)}}{2r},
$$

which at $r=3.2$ gives $x_1=0.799455$ and $x_2=0.513045$. Substituting
confirms the cycle: $3.2\times 0.513045\times 0.486955=0.799455$, and one more
step returns the first value. Its multiplier is the product
$f'(x_1)f'(x_2)=4+2r-r^2=0.16$, so this cycle attracts.

The same formula explains the next bifurcation. $4+2r-r^2$ equals $1$ at
$r=3$, where the cycle is born out of the fixed point, and $-1$ at
$r=1+\sqrt{6}$, which is $3.4495$. Above that value the two-cycle repels. At
$r=3.5$ the cycle is exactly $6/7$ and $3/7$, and the multiplier is
$4+7-12.25=-1.25$: unstable, with a four-cycle in its place.

At $r=3.8$ there is no cycle to check. Iterating from $0.4$ and from
$0.4+10^{-9}$ separates the two orbits by $1.9\times 10^{-7}$ after ten steps,
by $6.2\times 10^{-6}$ after twenty, by $4.8\times 10^{-4}$ after thirty and
by $3.9\times 10^{-2}$ after forty. Averaging $\log|f'|$ over 200,000
iterations gives a Lyapunov exponent of $0.431$. An error grows by a factor of
$10^{9}$ in $\ln(10^{9})/0.431\approx 48$ steps, after which the two orbits
have nothing to do with each other.

### The significance

May’s paper changed how populations were modelled, because it showed that
agreement with a short series of counts does not identify the mechanism: a
simple model can fit and still be chaotic, and a chaotic model can look stable
for a while. The same caution applies to any nonlinear fit.

The cascade itself turned out to be measurable. Period doubling was observed
in a convecting fluid in a small cell, with ratios of successive parameter
intervals close to Feigenbaum’s $4.669$, and the map became the standard
training example for the vocabulary of chaos: attractors, bifurcation
diagrams, Lyapunov exponents.

### The connections

**[188](#w188)** is the continuous-time counterpart, three coupled equations
whose orbits also separate exponentially inside a bounded region.
**[189](#w189)** defines the Lyapunov exponent used above as a limit, and the
value $0.431$ computed here is that quantity for $r=3.8$. **[190](#w190)**
takes the ratio between successive bifurcation intervals and shows that it is
the same for every map with a quadratic maximum.

### The reflection

The cascade is not a property of the logistic formula. It belongs to the
shape: a single hump, a quadratic maximum, an interval mapped into itself.
That is why the same ratio of $4.669$ turns up in systems that share none of
the biology, and why this one-line model is worth more than the population it
was invented to describe.
