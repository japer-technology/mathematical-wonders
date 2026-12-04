---
id: '188'
slug: lorenz-equations
title: Lorenz equations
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
  latex: '\dot{x}=\sigma (y-x), \dot{y}=x(\rho -z)-y, \dot{z}=xy-\beta z'
  source: ẋ=σ(y-x), ẏ=x(ρ-z)-y, ż=xy-βz
  confidence: medium
  notes:
    - 'left in math mode as variables: xy'
symbols:
  - symbol: x
    meaning: the amplitude of the convective motion, positive or negative according to the direction of rotation
    status: unverified
  - symbol: y
    meaning: the difference in temperature between the rising and descending parts of the fluid
    status: unverified
  - symbol: z
    meaning: the departure of the vertical temperature profile from a straight line
    status: unverified
  - symbol: t
    meaning: time, measured in units set by the thermal relaxation of the layer
    status: unverified
  - symbol: σ
    meaning: the Prandtl number, the ratio of viscous to thermal diffusion
    status: unverified
  - symbol: ρ
    meaning: the Rayleigh number divided by its critical value, so that convection begins above one
    status: unverified
  - symbol: β
    meaning: a geometric parameter of the convection cell
    status: unverified
  - symbol: C±
    meaning: the pair of nonzero fixed points, which exist only when rho exceeds one
    status: unverified
connection: "three deterministic equations ↔ error growth that destroys prediction"
payoff: "The explanation of how a deterministic system can still destroy predictions from rounding-level error"
connections:
  - '185'
  - '187'
  - '189'
sources: []
status: editorial-review
accessibility:
  spoken: The rate of change of x equals sigma times the difference of y and x; the rate of change of y equals x times the difference of rho and z, minus y; the rate of change of z equals x y minus beta z.
  equations:
    - alt: The two nonzero fixed points have all three coordinates equal to plus or minus the square root of beta times rho minus one, except the third, which is rho minus one.
      note: the fixed points that exist above the convection threshold
    - alt: The divergence of the vector field is minus sigma minus one minus beta, so volumes contract at a constant rate.
      note: the volume-contraction identity
  status: auto
editorial:
  imported: false
  word_count: 1200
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
    - Lorenz’s recollection of the rounded printout needs a primary source before it is printed as history
    - the demonstration’s linearisation at the origin and the insight section’s saddle account were corrected on 2026-11-27 after verification; the characteristic polynomial has constant term −720 with eigenvalues −22.83, −2.667 and +11.83 (two contracting, one expanding)
    - the Saltzman 1962 paper that supplies the seven-equation convection model is in the bibliography (added 2026-11-27) (J. Atmos. Sci. 19, 329–341)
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

In 1963 a meteorologist at MIT reran a forecast from a printed list of numbers
rather than from the values stored inside the machine. The printout carried
three decimal places where the machine held six. The new run began almost
identically, then diverged, and within a few simulated weeks its weather had
nothing to do with the first forecast.

Nothing had failed: no noise, no error in the arithmetic, no bug. The
equations were deterministic, and the same three numbers always led to the
same next three. Yet two starting points that agreed to six decimal places
produced different futures. Edward Lorenz had found a system that is
determined and unpredictable at the same time, and the discovery reorganised
how prediction itself was understood.

### The expression

The displayed expression is a system of three coupled first-order ordinary
differential equations. It is autonomous: the right side contains no explicit
time, so the rule for change depends only on the current state. The dots are
derivatives with respect to time, and the nonlinearity is quadratic, entering
through the products $xz$ and $xy$.

The three parameters are not variables. $\sigma$, $\rho$ and $\beta$ are fixed
numbers that describe the fluid, and changing one moves the system through
different behaviour. The system is a severe truncation of a model of
convection, not a model of the atmosphere, and Lorenz did not claim otherwise.

### The meaning

The variables are amplitudes, not positions. $x$ measures how fast the fluid
is turning, $y$ the temperature difference between the rising and falling
parts of the layer, and $z$ how far the vertical temperature profile has been
distorted from a straight line.

Each equation has the same shape: a driving term, a coupling term and a
damping term. $x$ is driven by $y$ and damped by itself. $y$ is driven by $x$
and by the product $xz$, and damped. $z$ is produced by $xy$ and damped by
$\beta$. The product terms are what allow one variable to amplify another, and
without them the system would settle to a fixed point and stay there.

### The symbols

$x$, $y$ and $z$ are the three state variables, functions of $t$. $\sigma$ is
the Prandtl number, $\rho$ is the Rayleigh number divided by its critical
value, and $\beta$ is a geometric aspect ratio of the convection cell.

The standard parameter values, and the ones used below, are $\sigma=10$,
$\rho=28$ and $\beta=8/3$. $C_{\pm}$ denotes the two nonzero fixed points that
appear once $\rho$ exceeds one.

### The discovery

Barry Saltzman had derived a system of seven ordinary differential equations
for thermal convection in 1962, by expanding the fluid fields in a few modes.
Lorenz kept three of them, on the grounds that the others changed little, and
published the result in the Journal of the Atmospheric Sciences in 1963 under
the title “Deterministic nonperiodic flow”.

The rounding story comes from Lorenz’s own later recollections, and it is
reported here as his account rather than as a laboratory record. The wider
audience arrived later: a 1972 talk asked whether the flap of a butterfly’s
wings in Brazil could set off a tornado in Texas, and the phrase outlived the
talk. The term strange attractor entered circulation with Ruelle and Takens in
1971, and was applied to Lorenz’s set afterwards.

### The insight

Two effects combine. The linear part of the system is a saddle: near the
origin two directions contract, at rates near $22.8$ and $2.7$, while one
direction expands at a rate near $11.8$. Expansion alone would send
every orbit to infinity. The quadratic terms prevent that by folding the
expanding direction back into the contracting ones, which is why the motion
stays inside a bounded region for ever.

The fold is what makes the motion non-repeating. Volumes shrink everywhere,
because the divergence of the field is a negative constant, so the attractor
occupies no volume at all. Yet the orbit never closes, so the attractor is not
a curve or a surface either. It is a set of zero volume and non-integer
dimension, and orbits on it separate at a rate that does not depend on where
they start.

### The demonstration

The fixed points are found by setting the right sides to zero. The origin
always qualifies. Solving the remaining two equations gives

$$
C_{\pm}=\left(\pm\sqrt{\beta(\rho-1)},\ \pm\sqrt{\beta(\rho-1)},\ \rho-1\right),
$$

which for $\rho=28$ and $\beta=8/3$ is $(\pm 8.485,\pm 8.485,27)$; the points
exist only while $\rho>1$, since the square root must be real.

Volume contraction is immediate. The divergence of the field is the sum of the
three diagonal entries of its Jacobian,

$$
\nabla\cdot F=-\sigma-1-\beta=-13.667,
$$

so a small volume shrinks like $e^{-13.667t}$ and halves every $0.051$ time
units. The flow is dissipative in the strict sense.

Linearising at the origin gives the polynomial
$\lambda^{3}+13.667\lambda^{2} -240.667\lambda-720$, with roots $-22.83$,
$-2.667$ and $11.83$: a saddle. At $C_{\pm}$ the eigenvalues are $-13.85$ and
$0.094\pm 10.19i$, an unstable spiral, so orbits are pushed out from around
each fixed point and pulled towards the other.

Two trajectories started at $(1,1,1)$ and $(1,1,1+10^{-8})$ and integrated
with a fourth-order Runge–Kutta step differ by $5.6$ in state space by $t=30$.
Renormalising the separation every $0.01$ time units over $400$ time units
gives a largest Lyapunov exponent of $0.89$, so an error grows by a factor of
ten every $2.6$ time units and a perturbation of $10^{-8}$ becomes of order
one in about $21$ time units.

### The significance

The practical consequence is ensemble forecasting. A single deterministic run
has no skill beyond the time it takes for initial uncertainty to grow to the
size of the phenomenon, so weather centres run many perturbed starts and
report the spread. The spread is the forecast, as much as the mean is.

The other consequence is conceptual. If a model with three variables and no
noise can be unpredictable, then unpredictability is not evidence of a
complicated cause. It also sets a limit that better instruments cannot remove:
reducing the initial error by a factor of a thousand buys only a fixed
interval of extra horizon, because the gain is logarithmic.

### The connections

**[185](#w185)** is where the equations come from: the Lorenz system is a
truncation of the Boussinesq convection equations, themselves Navier–Stokes
coupled to heat conduction. **[187](#w187)** is the discrete counterpart, one
variable and one quadratic, showing the same sensitivity in a map rather than
a flow. **[189](#w189)** defines the exponent that turns “sensitive” into a
number, and the value $0.89$ computed above is that number for these
parameters.

### The reflection

The equations are not a failed forecast. They are a correct statement about a
system whose error growth is built into its geometry, and the failure belongs
to the expectation that determinism implies predictability. What can be
predicted is the rate at which prediction is lost, and that rate is a property
of the attractor rather than of the instrument.
