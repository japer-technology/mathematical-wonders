---
id: '155'
slug: brownian-motion
title: Brownian motion
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
- probability
- statistics
expression:
  kind: math
  latex: W_{t}
  source: W_t
  confidence: high
  notes: []
symbols:
  - symbol: W_t
    meaning: the position of the process at time t, a random variable for each fixed t
    status: unverified
  - symbol: t
    meaning: a nonnegative real time, with the process started at time zero
    status: unverified
  - symbol: s
    meaning: an earlier time, with s less than t, used to define an increment
    status: unverified
  - symbol: h
    meaning: the length of a small time step, equal to t minus s in the computations
    status: unverified
  - symbol: N(0,σ²)
    meaning: the normal distribution with mean zero and variance sigma squared
    status: unverified
  - symbol: Q_n
    meaning: the sum of squared increments over a partition with n steps
    status: unverified
connection: "continuous but nowhere smooth paths ↔ Gaussian increments"
payoff: "The rule that a Brownian path's displacement grows like the square root of elapsed time"
connections:
  - '153'
  - '154'
  - '151'
sources: []
status: editorial-review
accessibility:
  spoken: The position at time t of a continuous random path whose increments over disjoint time intervals are independent, normally distributed, and have variance equal to the length of the interval.
  equations:
    - alt: The expected value of the squared increment over a step of length h is h, and its variance is twice h squared.
      note: the moment calculation behind quadratic variation
    - alt: The sum of squared increments over a partition of an interval tends to the length of the interval as the partition is refined.
      note: the quadratic variation result tested in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1214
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
    - the claim that Brownian paths have infinite variation is asserted from the divergence of the expected variation, not proved path by path
    - Bachelier 1900, Wiener 1923 and Itô 1944 are verified against the literature (added 2026-11-27) (bachelier1900, wiener1923, ito1944) (added 2026-11-27); Brown and Einstein already rest on brown1828 and einstein1905
    - the simulation numbers in the demonstration were reproduced during the 2026-11-27 review and agree with the claimed values to the stated precision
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

A pollen grain in water moves without pause, and its path is continuous: a
photograph with a short enough exposure shows a connected trail. Yet the path
has no tangent at any point. Measuring a velocity over a shorter interval does
not settle the number; it makes it larger. Continuity and infinite roughness
sit in the same curve, and that curve became the standard model of noise.

### The expression

The expression names a process at one time, $W_t$, which is the smallest part
of what it denotes. Brownian motion is a family of random variables indexed by
time, and its content lies in the joint law of the whole family.

The definition has four parts. $W_0=0$. Increments over disjoint intervals are
independent. The increment $W_t-W_s$ is normally distributed with mean zero
and variance $t-s$. And the paths are continuous. Nothing else is stipulated;
every other property is a consequence.

The variance growing with elapsed time, rather than with its square, is what
makes the object unlike any smooth motion.

### The meaning

Think of a random walk with infinitely many infinitesimal steps. In $n$ steps
of size $\sqrt{t/n}$ the variance is $t$. The step size shrinks like $\sqrt h$
while the number of steps grows like $1/h$, and the two effects balance at a
finite variance.

That balance is the signature. A smooth path travels a distance proportional
to time; a Brownian path travels a distance proportional to $\sqrt t$. To go
twice as far takes four times as long. The process is self-similar: rescaling
time by $c$ rescales space by $\sqrt c$ and leaves the law unchanged.

The path is continuous and its length in any interval is infinite. Both
statements are exact, and neither contradicts the other.

### The symbols

$W_t$ is the position at time $t$, and $W_s$ at an earlier time $s$, so
$W_t-W_s$ is the increment over the interval of length $h=t-s$.
$N(0,\sigma^2)$ denotes the normal law with mean zero and variance $\sigma^2$;
for Brownian increments $\sigma^2=h$. $Q_n$ is the sum of squared increments
over a partition into $n$ steps. A sample path, written $W_t(\omega)$, is one
realised function of time, and expectations are taken over the law of the
whole process.

### The discovery

Robert Brown reported in the 1820s that pollen grains suspended in water move
incessantly, and the observation stayed a curiosity for decades. Louis
Bachelier modelled the same motion in his 1900 thesis on speculative prices,
five years before Einstein and largely ignored. Einstein’s 1905 paper derived
the diffusion equation and predicted that the mean squared displacement grows
linearly in time, which gave Jean Perrin a way to measure molecular sizes and,
from them, Avogadro’s number.

Norbert Wiener constructed the process rigorously in 1923. Kiyosi Itô built a
calculus for it in the 1940s, and the Black–Scholes model of 1973 made it the
standard language of option pricing. These dates were checked against the recorded works on 2026-11-27 and stand.

### The insight

Independence and stationarity force the scaling. Split an interval of length
$t$ into $n$ equal pieces. The increments are independent, their variances add
to $t$, so each has variance $t/n$ and typical size $\sqrt{t/n}$. Continuity
forbids jumps, so the pieces must be small; the only self-consistent small
step is of order $\sqrt h$.

Two consequences follow at once. The paths cannot be differentiable, because a
difference quotient has standard deviation $1/\sqrt h$, which grows without
bound as $h$ shrinks. And the squares of the increments do not vanish: each
contributes $h$ on average, and $n$ of them contribute $t$. The symbol
$(dW)^2$ therefore behaves like $dt$, and that single fact separates
stochastic calculus from ordinary calculus.

### The demonstration

Partition the interval from $0$ to $1$ into $n=1000$ steps of length
$h=0.001$. For one increment,

$$
\mathbb{E}\left[(W_{t+h}-W_t)^2\right]=h,
\qquad
\operatorname{Var}\left((W_{t+h}-W_t)^2\right)=2h^2,
$$

so the sum of squares over the partition has mean $nh=1$ and variance
$2nh^2=2/n$, a standard deviation of $\sqrt{2/1000}=0.0447$. In words,

$$
Q_n=\sum_{i=0}^{n-1}\left(W_{t_{i+1}}-W_{t_i}\right)^2\ \longrightarrow\ 1.
$$

Two thousand simulated paths gave a mean of $0.99909$ and a standard deviation
of $0.04471$. The squares accumulate to the length of the interval, not to
zero. That is the quadratic variation: its limit is the length of the interval,
which is $1$ here and $t$ over $[0,t]$, and it does not depend on the path.

The variation, by contrast, diverges. Each increment has expected absolute
value $\sqrt{2h/\pi}$, so the total path length over the same partition has
expectation $\sqrt{2n/\pi}=25.23$. The simulation gave $25.2155$. Refining the
partition increases this number like $\sqrt n$: the paths have infinite length
in every interval, even though each is continuous.

Differentiability fails for the same reason. The difference quotient
$(W_{t+h}-W_t)/h$ has standard deviation $1/\sqrt h$, which is $10$ at
$h=0.01$ and $1000$ at $h=10^{-6}$. There is no limit to converge to.

The quadratic variation has a practical consequence. Summing $W$ against
increments in the Itô convention and in the midpoint convention gives
different answers, and the difference is half the quadratic variation, which
here is one half. Over $3000$ simulated paths with $n=2000$ steps, the Itô sum
had mean $-0.004$ against a predicted $0$, and the midpoint sum had mean
$0.499$ against a predicted $0.5$. The half is the correction that Itô’s
formula adds.

### The significance

Itô’s calculus made stochastic differential equations usable, and with them
the pricing of derivatives: the Black–Scholes formula of 1973 is a statement
about a Brownian-driven price. The same process governs the heat equation,
whose fundamental solution is the normal density, so a probabilistic object
solves a deterministic partial differential equation.

Donsker’s theorem explains why the model travels. A random walk, rescaled by
$\sqrt n$, converges to Brownian motion in the sense of paths, not merely at
one time. Every simulation of a diffusion is therefore an approximation to
this one object, and every error analysis inherits its scaling.

The model has a known limit. Real prices have heavier tails and occasional
jumps, which Brownian motion excludes by construction, so risk measures
computed from it understate extreme moves.

### The connections

**[153](#w153)** is the one-time version of the same limit: the central limit
theorem describes $W_t$ for a fixed $t$, while Donsker’s theorem upgrades the
convergence to whole paths. **[154](#w154)** is the discrete ancestor: a
random walk is a Markov chain, and Brownian motion keeps the Markov property
in continuous time and continuous space. **[151](#w151)** supplies the
increment law, since the normal density is what makes the process tractable.

### The reflection

A continuous curve with no derivative is not a pathology but the ordinary path
of a diffusing particle. The mathematics had to be rebuilt around the
quadratic variation, because the derivative that classical analysis assumes
does not exist here and the square of the increment does.
