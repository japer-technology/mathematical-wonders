---
id: '189'
slug: lyapunov-exponent
title: Lyapunov exponent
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
  latex: '|\delta x(t)|\approx e^{\lambda t}|\delta x(0)|'
  source: '|δx(t)|≈e^{λt}|δx(0)|'
  confidence: high
  notes: []
symbols:
  - symbol: δx(t)
    meaning: the difference between two solutions at time t, or a tangent vector carried along one reference solution; a scalar for a one-dimensional map, a vector for a system
    status: unverified
  - symbol: δx(0)
    meaning: the same difference at the initial time, small enough for the linear approximation to hold
    status: unverified
  - symbol: λ
    meaning: the Lyapunov exponent, the average rate of exponential separation; one number per direction, collected into the Lyapunov spectrum
    status: unverified
  - symbol: t
    meaning: time for a flow, and an integer count of iterations for a map
    status: unverified
  - symbol: N
    meaning: the number of iterations over which the average defining the exponent is taken
    status: unverified
  - symbol: f'(x_n)
    meaning: the derivative of the map at the point visited on the nth step, the local stretching factor
    status: unverified
  - symbol: e
    meaning: the base of natural logarithms, a convention that fixes the units of the exponent
    status: unverified
connection: "a measurement error ↔ the date at which a forecast stops working"
payoff: "The number that converts an error's growth rate into the date a forecast stops working"
connections:
  - '187'
  - '188'
  - '177'
sources: []
status: editorial-review
accessibility:
  spoken: The size of a small error after time t is approximately e to the power lambda t times its original size, where a positive lambda means the error grows exponentially.
  equations:
    - alt: Lambda equals the limit, as N grows without bound, of one over N times the sum, from n equals zero to N minus one, of the natural logarithm of the absolute value of the derivative of f at x sub n.
      note: defines the exponent as a time average of logarithmic stretching factors
    - alt: Four times the square of sine of pi theta, times the square of cosine of pi theta, equals the square of sine of two pi theta.
      note: the trigonometric identity that conjugates the logistic map at r equals four to the doubling map
    - alt: The product of the absolute derivatives along N steps equals the absolute value of h prime at theta sub N divided by h prime at theta sub zero, times two to the power N.
      note: telescoping identity behind the exact value log two
  status: auto
editorial:
  imported: false
  word_count: 1279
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
    - the 1968 multiplicative ergodic theorem attribution rests on the recorded Transactions of the Moscow Mathematical Society entry, which was not read in the original
    - claim c6 still lacks a recorded source; Shimada and Nagashima 1979, Progress of Theoretical Physics 61, 1605–1616, now recorded in the bibliography as shimada1979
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

Two solutions of the same equation, starting $10^{-10}$ apart, can end
up doing entirely different things. In the logistic map at $r=4$ the gap reaches
$0.67$ by the thirty-third iteration, after which the two trajectories may as well
have been chosen at random. Nothing in the rule is random. It is one line of
arithmetic, identical for both starting points.

The Lyapunov exponent measures this loss. It is not a description of how complicated
the motion looks; it is the average rate at which an infinitesimal error is stretched,
and it converts a vague worry about sensitivity into a number that can be estimated
from data and used to date the horizon of a forecast.

### The expression

The relation in the front matter is an asymptotic law, not an identity. It gives the
leading behaviour of an infinitesimal difference between two solutions as time grows,
and the approximation sign carries three concessions.

The difference must be small enough for the linearisation around the reference orbit
to hold; once it is comparable with the attractor, the formula says nothing. At any
fixed finite time the growth fluctuates, so the relation gives a trend rather than a
value. And the claim concerns typical initial conditions with respect to an invariant
measure: a stable cycle carries its own exponent, which need not match the one
governing a random start.

For a flow, $\lambda$ has units of inverse time; for a map it is dimensionless,
quoted per step.

### The meaning

Stretching compounds: two steps multiply an error by two local factors. Logarithms
turn that product into a sum, which is why the exponent uses a log: it is
the mean of the log of the stretching factor, weighted by how often the orbit visits
each region.

Picture two nearby points pulled apart at a rate that varies from place to place, with
$\lambda$ reporting the long-run average. Positive $\lambda$ means the system forgets
its initial condition at a fixed exponential rate. Negative $\lambda$ means nearby
solutions collapse onto an attractor, and $|\lambda|$ sets how fast transients die. At
$\lambda=0$ the motion is neither chaotic nor strongly attracting; the doubling time of
an error, $\ln 2/\lambda$, is one step when $\lambda=\ln 2$.

### The symbols

$\delta x(t)$ is the difference between two solutions at time $t$, or a tangent vector
carried along one reference solution: a scalar for a one-dimensional map, a vector in
$\mathbb{R}^n$ for a system of $n$ equations. $\delta x(0)$ is that difference at the
initial time, and its size is the scale that must be small. $\lambda$ is the exponent,
one per direction, the collection being the Lyapunov spectrum. $t$ is time for a flow
and an iteration count for a map. $N$ is the number of steps averaged. The bars denote
a norm; the limit does not depend on which. $e$ is the base of natural logarithms, a
convention that fixes the units of $\lambda$.

### The discovery

The name belongs to Aleksandr Lyapunov, whose 1892 memoir on stability introduced
characteristic exponents for linear systems, where the exponent measured whether a
perturbation of an equilibrium decays or grows.

The modern object differs in kind. In 1968 Valery Oseledets proved the multiplicative
ergodic theorem, which supplies a full set of exponents for almost every initial
condition with respect to an invariant measure. Lyapunov’s exponents describe an
equilibrium; Oseledets’s describe a typical orbit, and only the second notion applies
to a chaotic attractor. Both attributions rest on secondary accounts here and need a
primary check.

### The insight

Differentiate the flow along a solution. The result is a linear equation for the
displacement, the variational equation, and its solutions come from composing Jacobian
matrices along the orbit. The separation after $N$ steps is a product of $N$ matrices.

Logs turn that product into a sum, and a sum along an orbit is a time average.
Birkhoff’s ergodic theorem equates a time average along a typical orbit with the space
average under the invariant measure, provided the measure is ergodic. That step makes
the exponent a property of the system rather than of one trajectory, and it explains
the exceptions: a coexisting periodic orbit carries its own measure and its own
exponent.

### The demonstration

For a one-dimensional map,

$$
\lambda=\lim_{N\to\infty}\frac{1}{N}\sum_{n=0}^{N-1}\ln|f'(x_n)|.
$$

Taking $f(x)=4x(1-x)$ and averaging over 400,000 iterations from $x_0=0.123456789$
gives $\lambda=0.693144$, against $\ln 2=0.693147$. The same run at $r=2.5$
converges to the fixed point $x^*=0.6$, where $f'(x^*)=-0.5$, and returns
$\lambda=-0.693148$, matching $\ln 0.5=-0.693147$.

The value $\ln 2$ at $r=4$ can be derived rather than measured. Put
$x=\sin^2(\pi\theta)$. Then

$$
f(x)=4\sin^2(\pi\theta)\cos^2(\pi\theta)=\sin^2(2\pi\theta),
$$

so the substitution turns $f$ into the doubling map $\theta\mapsto2\theta$ modulo
one. Composing derivatives along an orbit gives the telescoping identity

$$
\prod_{n=0}^{N-1}|f'(x_n)|=\left|\frac{h'(\theta_N)}{h'(\theta_0)}\right|2^{N},
$$

where $h(\theta)=\sin^2(\pi\theta)$. Taking logs, dividing by $N$ and letting $N$
grow sends the boundary term to zero, because $h'$ appears only at the two ends. The
average is therefore $\ln 2$ exactly. Numerically, forty iterations from
$x_0=0.123456789$ give a product of $1.6492\times10^{12}$ on the left and
$1.6491\times10^{12}$ on the right, agreeing to four significant figures.

The payoff is a forecast horizon. An error of $10^{-10}$ amplified at rate $\ln 2$
reaches unit size after $\ln(10^{10})/\ln 2=33.2$ iterations. The numerical run
agrees in order of magnitude: from $x_0=0.123456789$ and a twin $10^{-10}$ away,
the gap at $n=33$ is $0.96$; at $n=34$ the twin has crossed the critical point and
the gap has collapsed to $0.065$. The linear estimate breaks down exactly when the
two orbits stop being close.

### The significance

A forecast horizon becomes arithmetic. If a model has $\lambda=0.9$ per day, an
initial error of $10^{-3}$ shortens the useful horizon to $\ln(10^{3})/0.9\approx7.7$
days, and a tenfold better measurement buys $2.6$ more. Better data help, but the
gain is logarithmic.

The classical Lorenz parameters give a largest exponent near $0.9$ per unit time, a
numerical estimate that moves with $\sigma$, $\rho$ and $\beta$. Double precision
carries round-off near $10^{-16}$, so even a perfect model has a horizon near
$16\ln 10/\lambda$, about $41$ time units at that rate. Numerical chaos is the same
exponent acting on a different error.

### The connections

**[187](#w187)** sets out the logistic map, used here to obtain $\lambda=\ln 2$ at
$r=4$ by exact conjugacy. **[188](#w188)** gives the Lorenz equations, whose largest
exponent is positive and whose horizon is measured in fractions of a time unit.
**[177](#w177)** states the Picard–Lindelöf theorem, whose uniqueness clause is what
makes two nearby trajectories a fair comparison; the variational equation behind the
exponent is a linear system under the same existence theory.

### The reflection

The exponent does not say that a system is disorderly. It says that the map from
initial condition to future state stretches distances at a definite average rate, and
that the rate belongs to an invariant measure rather than to the equation alone. Two
attractors can coexist, each with its own exponent: “the” Lyapunov exponent of a
system is shorthand for a list indexed by measure.
