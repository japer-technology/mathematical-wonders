---
id: '208'
slug: reynolds-number
title: Reynolds number
part:
  numeral: XIII
  slug: mechanics-fields
  title: Mechanics, Fields & Classical Physics
discipline: classical physics
themes:
- physics
- mechanics
- fields
expression:
  kind: math
  latex: '\operatorname{Re} =\rho vL/\mu'
  source: Re=ρvL/μ
  confidence: medium
  notes:
  - 'left in math mode as variables: vL'
symbols:
- symbol: Re
  meaning: the Reynolds number, a dimensionless ratio of inertial to viscous effects
  status: unverified
- symbol: ρ
  meaning: the fluid density, in kilograms per cubic metre
  status: unverified
- symbol: v
  meaning: the characteristic flow speed, in metres per second
  status: unverified
- symbol: L
  meaning: the characteristic length of the flow, such as a pipe diameter or a body length, in metres
  status: unverified
- symbol: μ
  meaning: the dynamic viscosity of the fluid, in pascal seconds
  status: unverified
- symbol: ν
  meaning: the kinematic viscosity, equal to μ divided by ρ, in square metres per second
  status: unverified
- symbol: U
  meaning: a representative speed used in the scaling argument, in metres per second
  status: unverified
connection: "size and speed of a flow ↔ the relative weight of inertia and viscosity"
payoff: "How one dimensionless ratio places a bacterium and a wing on a single scale, licensing wind-tunnel models"
connections:
- '185'
- '197'
- '207'
sources: []
status: editorial-review
accessibility:
  spoken: The Reynolds number equals the density times the flow speed times the characteristic length, divided by the dynamic viscosity of the fluid.
  equations:
  - alt: The ratio of density times speed squared divided by length to viscosity times speed divided by length squared equals density times speed times length divided by viscosity.
    note: ratio of the inertial and viscous terms in the momentum equation
  - alt: The Reynolds number for a bacterium two micrometres long moving at thirty micrometres per second in water is six point zero times ten to the minus five.
    note: low-Reynolds-number example
  - alt: The Reynolds number for water at half a metre per second in a pipe of twenty millimetres diameter is one point zero times ten to the fourth.
    note: pipe-flow example
  equations:
    - alt: "The ratio defining the Reynolds number: inertia rho U squared over L, divided by viscosity mu U over L squared, equals rho U L over mu."
    - alt: "The microorganism check: Re equals one thousand times three point zero times ten to the minus five times two point zero times ten to the minus six, all over one point zero times ten to the minus three, which is six point zero times ten to the minus five."
    - alt: "The water-pipe check: Re equals nine hundred and ninety-eight times zero point five zero times zero point zero two zero, over one point zero times ten to the minus three, which is one point zero times ten to the fourth."
  status: auto
editorial:
  imported: false
  word_count: 1189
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
  - the critical Reynolds number for pipe flow is quoted as a range and depends on disturbance level; it needs an engineering source
  - the dynamic-similarity argument omits surface roughness, compressibility and surface tension
  - the Purcell 1977 and Stokes 1851 references are recorded in research/references.bib (added 2026-11-27); claim c5 and the Stokes and Purcell attributions stay basis-unverified until they are added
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

A bacterium swims through water as if through treacle, stopping almost the
instant it stops beating its flagellum. A whale, in the same water, coasts for
its own length and more. The fluid has not changed; the ratio of the creature’s
size and speed to the fluid’s viscosity has.

That ratio is the Reynolds number, and its usefulness comes from having no
units. Divide it out and a pipe, a wing and a bacterium can be compared on one
scale. Two flows with the same number and the same geometry are the same flow,
which is why a model in a wind tunnel can stand in for an aircraft.

### The expression

The display is a definition, not a law of nature. It names a dimensionless group
built from four quantities: density, speed, a length and viscosity. Nothing in
it is dynamical by itself; the physics enters when the group is compared with the
terms of the momentum equation.

The length $L$ is characteristic, and the choice must be stated: a pipe diameter,
a wing chord, the length of a body. Change the choice and the number changes, so
a Reynolds number without a stated length is not a well-defined quantity. The
viscosity $\mu$ is the dynamic viscosity, in pascal seconds; the kinematic
viscosity $\nu=\mu/\rho$ replaces it when density is absorbed.

### The meaning

The number compares two tendencies. Inertia keeps a fluid element moving on its
current path; viscosity pulls neighbouring layers into agreement and damps
differences. Large $Re$ means inertia wins: disturbances persist, eddies survive
and can grow, and the flow may become turbulent. Small $Re$ means viscosity wins:
motion stops as soon as the driving stops, streamlines are reversible, and
mixing is slow.

The transition is not a sharp constant of nature. It depends on the geometry and
on how disturbed the incoming flow already is.

### The symbols

$Re$ is the Reynolds number, a pure number. $\rho$ is density in kg/m³, $v$ the
characteristic speed in m/s, $L$ the characteristic length in metres and $\mu$
the dynamic viscosity in Pa·s. For water at room temperature, $\mu$ is about
$1.0\times10^{-3}$ Pa·s and $\rho$ about $1000$ kg/m³, so $\nu$ is about
$1.0\times10^{-6}$ m²/s.

$U$ appears only in the scaling argument, as a representative speed; it plays the
same role as $v$ in the definition.

### The discovery

Osborne Reynolds’s experiments of 1883 sent a thread of dye into water flowing
through a glass pipe. At low speeds the dye stayed in a straight line; at higher
speeds it broke into eddies and filled the pipe. The change was not gradual, and
Reynolds connected it with the ratio of inertial to viscous effects.

The group was later named for him, and the critical value for pipe flow became a
standard engineering number, quoted as a range rather than a single figure
because it depends on inlet conditions and wall roughness. The early history of
the ratio, including similar quantities used by Stokes, needs source records
before this account can be treated as final.

### The insight

Write the momentum equation for a fluid and estimate its terms. The convective
acceleration $\rho(u\cdot\nabla)u$ has size $\rho U^2/L$: density times speed
squared divided by length. The viscous term $\mu\nabla^2u$ has size $\mu U/L^2$.

Their ratio is

$$
\frac{\rho U^2/L}{\mu U/L^2}=\frac{\rho UL}{\mu},
$$

which is the Reynolds number. The mechanism is therefore bookkeeping on the
Navier–Stokes equation: divide the equation by the viscous scale and one
dimensionless coefficient remains in front of the inertial term. Every flow with
the same coefficient and the same geometry satisfies the same dimensionless
equation, so it has the same dimensionless solution. That is dynamic similarity,
and it is a theorem about the equation rather than a rule of thumb.

### The demonstration

A bacterium is a body of length $L=2.0\ \mu$m moving at
$v=3.0\times10^{-5}$ m/s through water:

$$
Re=\frac{(1000)(3.0\times10^{-5})(2.0\times10^{-6})}{1.0\times10^{-3}}
=6.0\times10^{-5}.
$$

Now take water at $0.50$ m/s in a pipe of diameter $20$ mm:

$$
Re=\frac{(998)(0.50)(0.020)}{1.0\times10^{-3}}=1.0\times10^{4}.
$$

In both cases the units cancel: (kg/m³)(m/s)(m)/(Pa·s) is a pure number, since a
pascal is a kilogram per metre per second squared. That cancellation is what
makes the two flows comparable at all.

The two flows differ by eight orders of magnitude. For comparison, blood in the
aorta ($\rho=1060$, $v=0.30$ m/s, $L=0.025$ m, $\mu=3.5\times10^{-3}$ Pa·s) gives
$Re\approx2.3\times10^{3}$, near the transitional range; air over a wing
($\rho=1.2$, $v=70$ m/s, chord $1.5$ m, $\mu=1.8\times10^{-5}$ Pa·s) gives
$Re\approx7.0\times10^{6}$.

Dynamic similarity follows from the same algebra. A one-tenth-scale model tested
in the same fluid must run at ten times the speed to match the prototype’s
Reynolds number, so a prototype at $1.0$ m/s needs $10$ m/s at the model. That is
often impractical, which is why wind tunnels are pressurised, water tunnels are
used for submarines, and ship models are tested by Froude number instead, a
choice that deliberately does not match the Reynolds number.

### The significance

The number organises pipe design, valve sizing and heat exchangers, where the
transition from laminar to turbulent flow changes the pressure drop from
proportional to speed to roughly proportional to its square. It explains the drag
crisis of a smooth sphere at a few hundred thousand, and why dimples on a golf
ball lower drag by tripping the boundary layer. It sets the scale for turbulence
modelling, where atmospheric flows reach $10^{8}$ and no computer resolves every
eddy.

At the other end it explains a mode of swimming. In the Stokes regime, at
Reynolds numbers well below one, a reciprocal motion, one that looks the same
played backwards, produces no net displacement; Purcell called this the scallop
theorem. A bacterium therefore cannot swim by opening and closing a hinge. It
uses a helical flagellum that rotates continuously, because only a non-reciprocal
motion can make progress in a world where viscosity dominates.

### The connections

**[185](#w185)** is the Navier–Stokes equation, and the Reynolds number is the
coefficient left in front of its inertial term after non-dimensionalisation.
**[197](#w197)** is conservation of momentum, whose flux is the convective term
that $Re$ compares with viscosity. **[207](#w207)** is Bernoulli’s equation,
which assumes the viscosity away; $Re$ estimates how far that assumption can be
trusted.

### The reflection

The number does not predict a flow on its own. Geometry, roughness, free-stream
disturbance and compressibility all enter, and two flows with equal $Re$ but
different shapes are not the same flow. What it does is locate a flow on a single
axis, from the treacle world of the bacterium to the thin, eddying air over a
wing.
