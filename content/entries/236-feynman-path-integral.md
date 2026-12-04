---
id: '236'
slug: feynman-path-integral
title: Feynman path integral
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
  - quantum-mechanics
  - particle-physics
expression:
  kind: mixed
  latex: '\text{amplitude} = \sum _{paths} e^{iS[path]/\hbar}'
  source: amplitude = Σ_paths e^{iS[path]/ħ}
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: S[x]
    meaning: the action functional of a path x of t
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant, h divided by two pi
    status: unverified
  - symbol: L
    meaning: the Lagrangian along the path, taken here as one half m x-dot squared minus the potential
    status: unverified
  - symbol: t_0, t_1
    meaning: the initial and final times of the propagation
    status: unverified
  - symbol: x_0, x_1
    meaning: the initial and final positions of the path
    status: unverified
  - symbol: ε
    meaning: the width of one time slice in the discretised construction
    status: unverified
  - symbol: N
    meaning: the number of time slices, taken to infinity in the limit
    status: unverified
  - symbol: K
    meaning: the propagator, the amplitude for a particle to travel between two spacetime points
    status: unverified
  - symbol: Z
    meaning: the partition function, obtained from the path integral by continuing to imaginary time
    status: unverified
connection: "a sum over all paths ↔ the classical path of least action"
payoff: "Why the classical path is selected by interference alone, neighbouring phases agreeing while all others cancel"
connections:
  - '199'
  - '227'
  - '229'
sources: []
status: editorial-review
accessibility:
  spoken: The amplitude for a particle to travel between two points is the sum over all paths of e to the power i times the action of that path divided by h bar.
  equations:
    - alt: The action of a path is the integral from t zero to t one of the Lagrangian, with respect to time.
      note: defines the action entering the weight
    - alt: The propagator from the initial point to the final point equals the integral over an intermediate position of the propagator to that position times the propagator from it to the final point.
      note: composition property of the propagator
    - alt: The classical action for a free particle equals m times the square of the displacement, divided by twice the elapsed time.
      note: free-particle action
    - alt: The free propagator equals the square root of m divided by two pi i h bar T, times the exponential of i m times the displacement squared divided by two h bar T.
      note: exact free-particle kernel
    - alt: With two time slices, the amplitude is the product of the two prefactors times the integral over x one of the exponential of i m over two h bar epsilon, times the sum of the two squared displacements.
      note: one step of the time-slicing construction
  status: auto
editorial:
  imported: false
  word_count: 1069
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
    - the path-integral measure and the time-slicing limit are described informally and need a rigorous treatment
    - the numerical examples use a free particle only and do not test an interacting theory
    - the imaginary-time connection has been checked against Feynman and Hibbs 1965 (chapter 10), which is now recorded in the bibliography (key feynmanhibbs1965)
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

Two slits produce fringes, and the standard explanation adds two amplitudes, one for
each route. The electron does not go through one slit or the other, and the pattern
is not the sum of the two single-slit patterns. The natural next question is why
only two routes: a particle could wander, double back and arrive by any path at all.

Feynman’s answer was to take that literally. Assign to each path a complex number of
unit modulus, with phase equal to the action along the path divided by $\hbar$, and
add them. The sum reproduces the Schrödinger equation, and its stationary-phase
approximation reproduces classical mechanics.

### The expression

The expression defines an amplitude as a sum over paths. It is a formal object until
a measure is supplied. For a path $x(t)$ running from $(x_0,t_0)$ to $(x_1,t_1)$,
the action is

$$
S[x]=\int_{t_0}^{t_1}L(x,\dot x,t)\,dt,
$$

and the contribution of the path is $e^{iS[x]/\hbar}$, a complex number of modulus
one. The amplitude is the sum of these numbers over all paths with the given
endpoints, and the probability is the squared modulus, in agreement with the Born
rule.

The definition requires care. The number of paths is uncountable, the phases
oscillate rather than decay, and the normalisation depends on the slicing. The
standard construction divides the time interval into $N$ slices of width
$\varepsilon$, integrates over the $N-1$ intermediate positions, and takes
$N\to\infty$ with a factor fixed at each slice.

### The meaning

The object being summed is an amplitude, not a probability. Amplitudes add and
cancel; probabilities do not. Two paths that arrive with opposite phases contribute
nothing, and a family of neighbouring paths with nearly equal phases contributes a
great deal. Interference is the normal case, and the classical world is the special
case in which the phases vary so fast that only a narrow bundle of paths survives.

That bundle is centred on the path that makes the action stationary. This is the
content of the classical limit, and it is why the principle of least action appears
in a quantum theory: it is the stationary-phase condition of the sum, not a separate
axiom.

### The symbols

$S[x]$ is the action functional of a path $x(t)$. $\hbar$ is the reduced Planck
constant. $L$ is the Lagrangian, taken here as $\tfrac12m\dot x^2-V(x)$ for a
particle of mass $m$. $t_0$ and $t_1$ are the initial and final times, and $x_0$ and
$x_1$ the initial and final positions. $\varepsilon$ is the width of one time slice
and $N$ the number of slices. $K$ is the propagator, the amplitude for propagation
between two spacetime points, and $Z$ is the partition function obtained by
continuing to imaginary time.

### The discovery

Dirac had the essential formula in 1933, in a paper on the Lagrangian in quantum
mechanics: the transformation function between two times is proportional to
$e^{iS/\hbar}$ for an infinitesimal interval. The remark was not developed into a
calculus.

Feynman developed it. His 1942 thesis treated the principle of least action in
quantum mechanics, and his 1948 paper set out the space-time approach in full, with
the sum over paths, the time-slicing construction and the perturbation expansion
that became Feynman diagrams. The formulation was extended to quantum
electrodynamics, and the 1965 Nobel Prize in Physics recognised Feynman, Schwinger
and Tomonaga for that work.

The priority and the dates above are **unverified for publication**, as those works have not yet been checked in detail.

### The insight

The mechanism is the composition of amplitudes. Split the interval at an intermediate
time $t'$ and sum over the intermediate position:

$$
K(x_1,t_1;x_0,t_0)=\int K(x_1,t_1;x,t')\,K(x,t';x_0,t_0)\,dx .
$$

Every path from the start to the finish passes through exactly one position at $t'$,
so the identity holds. It is also the semigroup property of quantum evolution, and
differentiating it with respect to time gives the Schrödinger equation. The path
integral is not a new mechanics; it is the Schrödinger equation written as a
convolution of infinitesimal kernels.

The second half is stationary phase. Far from the classical path, a small
deformation changes the action by an amount large compared with $\hbar$, and the
phase winds through many turns, so the contributions cancel. Near the classical path
the action is stationary and the contributions add. The width of the contributing
bundle is of order $\sqrt{\hbar}$.

### The demonstration

Take a free particle of mass $m$, with $L=\tfrac12m\dot x^2$. The classical path
between $(x_0,0)$ and $(x,T)$ has constant velocity, and its action is

$$
S_{\text{cl}}=\frac{m(x-x_0)^2}{2T}.
$$

The exact kernel is

$$
K(x,T;x_0,0)=\left(\frac{m}{2\pi i\hbar T}\right)^{1/2}
\exp\left(\frac{i m(x-x_0)^2}{2\hbar T}\right).
$$

The time-slicing construction reproduces it in one step. With two slices of width
$\varepsilon=T/2$, the amplitude is the product of the two prefactors times

$$
\int\exp\left[\frac{i m}{2\hbar\varepsilon}
\bigl((x_1-x_0)^2+(x-x_1)^2\bigr)\right]dx_1 .
$$

The exponent is quadratic in $x_1$, with stationary point $x_1=(x_0+x)/2$.
Evaluating the Gaussian integral gives the same form with $2\varepsilon=T$, and
iterating gives the general $N$-slice result.

The size of the phase decides whether interference matters. For an electron
travelling one micrometre in one nanosecond, $S_{\text{cl}}/\hbar=4.32$ radians:
the phase is of order one and neighbouring paths interfere strongly. For a one-gram
bead travelling the same distance in the same time,
$S_{\text{cl}}/\hbar=4.7\times10^{27}$ radians. A change of path by a fraction of a wavelength shifts that phase
by an enormous number of turns, and the contributions cancel everywhere except near
the stationary path.

The double-slit geometry makes the interference measurable. Electrons of $50$
kiloelectronvolts have a de Broglie wavelength of $5.36$ picometres. With a slit
separation of $1.0$ micrometre and a screen $1.0$ metre away, the fringe spacing is
$5.36$ micrometres, which is comfortably resolvable. The fringes are the sum over
paths made visible.

### The significance

The path integral is the working language of quantum field theory. Feynman diagrams
are terms in its perturbation expansion; gauge theories are defined by integrals over
field configurations with a gauge-fixing procedure; lattice QCD evaluates the
integral numerically on a spacetime lattice. The formulation makes the Lagrangian
the primary object and symmetries manifest, which is why it is preferred for
theories with constraints and for spontaneous symmetry breaking.

It also unifies quantum mechanics with statistical mechanics. Continuing to
imaginary time, $t\to-i\tau$, turns the weight $e^{iS/\hbar}$ into the positive
weight $e^{-S_E/\hbar}$, and the path integral becomes the partition function of a
statistical system.

### The connections

**[199](#w199)** is the principle of least action, which emerges here as the
stationary-phase condition. **[227](#w227)** is the Schrödinger equation, which the
path integral reproduces through the composition property. **[229](#w229)** is the
superposition principle, of which the sum over paths is the infinite-dimensional
case.

### The reflection

The sum over paths is sometimes described as a particle taking every route at once.
The mathematics says something narrower: the amplitude is computed by adding a phase
for every route, and the routes that survive are those whose phases agree. The
classical path is not privileged by nature; it is selected by interference.
