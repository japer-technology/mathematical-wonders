---
id: '207'
slug: bernoulli-equation
title: Bernoulli equation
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
  kind: mixed
  latex: 'p + \tfrac{1}{2} \rho v^{2} + \rho gh = \text{constant}'
  source: p + ½ρv² + ρgh = constant
  confidence: medium
  notes:
  - 'left in math mode as variables: gh'
symbols:
- symbol: p
  meaning: the static pressure of the fluid, in pascals
  status: unverified
- symbol: ρ
  meaning: the fluid density, in kilograms per cubic metre
  status: unverified
- symbol: v
  meaning: the flow speed along the streamline, in metres per second
  status: unverified
- symbol: g
  meaning: the gravitational acceleration, about 9.81 metres per second squared near the Earth’s surface
  status: unverified
- symbol: h
  meaning: the height above a chosen reference level, in metres
  status: unverified
- symbol: s
  meaning: the distance measured along a streamline, in metres
  status: unverified
- symbol: constant
  meaning: a quantity fixed along one streamline, though not necessarily the same on different streamlines
  status: unverified
connection: "flow speed ↔ pressure and height along a streamline"
payoff: "The budget reading of pressure, speed and height along a streamline, and exactly which assumptions the trade needs"
connections:
- '196'
- '185'
- '208'
sources: []
status: editorial-review
accessibility:
  spoken: The pressure plus one half the density times the speed squared plus the density times the gravitational acceleration times the height equals a constant along a streamline.
  equations:
  - alt: Density times speed times the rate of change of speed along the streamline equals minus the rate of change of pressure minus density times gravity times the rate of change of height.
    note: Euler’s equation along a streamline, before integration
  - alt: The pressure at one point plus one half rho v-one squared plus rho g h-one equals the same three terms at a second point.
    note: Bernoulli equation between two points on a streamline
  - alt: The speed at the narrow section is the area ratio twelve over four times one point two, which is three point six metres per second, and the pressure drop is one half times nine hundred and ninety-eight times the difference of the squared speeds, which is five point seven kilopascals.
    note: Venturi example
  equations:
    - alt: "The differential form along a streamline: rho v times d v over d s equals minus d p over d s minus rho g times d h over d s."
    - alt: "Bernoulli's equality between two points: p one plus one half rho v one squared plus rho g h one equals p two plus one half rho v two squared plus rho g h two."
    - alt: "The worked flow: v two equals the area ratio A one over A two times v one, which is three point six metres per second, and the pressure drop is five point seven kilopascals."
  status: auto
editorial:
  imported: false
  word_count: 1207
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
  - the attribution of the streamline integral to Bernoulli rather than to Euler needs primary-source checking
  - the claim that Bernoulli’s equation does not by itself explain aerodynamic lift is stated without a full aerodynamic argument
  - the derivation assumes constant density, which fails for gases above roughly a third of the speed of sound
  - claims c2 to c5 now carry basis batchelor1967 (An Introduction to Fluid Dynamics, Cambridge University Press, 1967) and c6 carries babinsky2003 (How do wings work?, Physics Education 38, 497-503); both added 2026-11-27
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

Where a pipe narrows, the water speeds up. The gauge at the narrow section
reads a lower pressure, not a higher one. That is the wrong way round from the
intuition that faster flow pushes harder, and it is the everyday face of an
equation that trades pressure against speed and height.

The trade is exact, but it is a budget rather than a law of nature. It holds
along a streamline in a fluid that is steady, inviscid and incompressible, and it
fails when any of those words stops applying. Much of what is said about
aerodynamic lift uses the equation outside that budget.

### The expression

The display is an integral of the equations of motion, not a general identity.
Each term has the units of pressure, which is energy per unit volume: $p$ is the
static pressure, $\tfrac12\rho v^2$ the dynamic pressure, and $\rho gh$ the
hydrostatic pressure from height.

Four conditions are built in. The flow must be steady, so the velocity at a point
does not change with time; inviscid, so no energy is lost to friction between
layers; incompressible, so $\rho$ is constant; and along a streamline, because the
derivation follows one fluid element rather than the whole field.

The constant is fixed along a streamline. Different streamlines may carry
different constants; only when the flow is irrotational is a single constant
valid across the whole flow.

### The meaning

Three pressures that exchange. Bring a fluid to rest and only $p+\rho gh$
remains, which is the ordinary rule that pressure rises with depth. Keep the
height fixed and speed the fluid up, and the pressure must fall. Raise the fluid
and the other two terms must pay for it.

The picture is a fluid element carrying a fixed budget of energy per unit volume.
Pressure is the energy stored in being squeezed, motion the energy of movement,
height the energy of position. The equation says the total is conserved as the
element moves, provided nothing is lost to friction.

### The symbols

$p$ is the pressure in pascals, $\rho$ the density in kilograms per cubic metre,
$v$ the speed along the streamline and $g$ the gravitational acceleration, about
$9.81$ m/s². $h$ is height above a reference level, and the constant changes if
that level is moved.

The symbol $s$ in the derivation is the distance along the streamline; the
derivative $dv/ds$ measures how the speed changes as one moves along the path.

### The discovery

Daniel Bernoulli published the result in his *Hydrodynamica* of 1738, in a form
that related pressure, speed and height in a flowing fluid. Euler’s equations of
fluid motion came later, in the 1750s, and the streamline integral is a first
integral of them for steady, inviscid flow. The equation is named for Bernoulli
even though the derivation most textbooks give is Euler’s.

The attribution matters less than the conditions. Eighteenth-century hydraulics
was a science of pipes and channels; applying the equation to wings and weather
came much later and required the theory of circulation. The historical record
was checked on 2026-11-27; the Bernoulli-versus-Euler attribution remains a recorded gap.

### The insight

Take a thin streamtube along a streamline and apply Newton’s second law to the
fluid inside it. If the pressure falls downstream, the upstream push exceeds the
downstream push, so the net pressure force accelerates the element. Gravity may
help or hinder. Dividing by volume and writing the acceleration along the path as
$v\,dv/ds$ gives the equation of motion along the streamline.

Integrating that equation is the whole proof. The pressure gradient does work on
the element as it moves, and the work appears as kinetic energy; gravity does
work too, and it appears as height. Bernoulli’s equation is the work–energy
theorem for a fluid element, written per unit volume. Nothing in it refers to
time, which is why the steady assumption is enough.

### The demonstration

For steady, inviscid, incompressible flow along a streamline, Euler’s equation
in the direction of motion is

$$
\rho v\frac{dv}{ds}=-\frac{dp}{ds}-\rho g\frac{dh}{ds},
$$

where $h$ is height above the reference level. Every term is an exact derivative
with respect to $s$, so integrating from point 1 to point 2 gives

$$
p_1+\tfrac12\rho v_1^2+\rho g h_1
=
p_2+\tfrac12\rho v_2^2+\rho g h_2 .
$$

Now send water through a horizontal pipe that narrows from $12$ cm² to $4.0$ cm²,
entering at $v_1=1.2$ m/s. Continuity of volume flow gives $A_1v_1=A_2v_2$, so

$$
v_2=\frac{A_1}{A_2}v_1=3.6\ \text{m s}^{-1},
\qquad
p_1-p_2=\tfrac12\rho(v_2^2-v_1^2)=5.7\ \text{kPa},
$$

using $\rho=998$ kg/m³ for water. The narrow section runs at three times the speed
and about $5.7$ kPa below the wide section, a head of $0.59$ m of water on a
manometer. No pump is present; the pressure energy has been converted into
kinetic energy.

The same integral gives Torricelli’s result. For a tank with a small hole a depth
$h$ below the surface, the surface pressure and the exit pressure are both
atmospheric, and the surface speed is negligible, so $v=\sqrt{2gh}$. At
$h=0.80$ m this is $3.96$ m/s, independent of the density of the liquid and of
the size of the hole, as long as the hole is small and the flow stays inviscid.

Both examples test the equation rather than restating it: the Venturi number
follows from continuity plus the integral, and the Torricelli number from the
same integral with different boundary terms.

### The significance

A pitot tube faces the flow and brings the fluid to rest at its tip; the
difference between stagnation pressure and static pressure is $\tfrac12\rho v^2$,
so the tube measures speed. In air of density $1.2$ kg/m³ at $30$ m/s that
difference is $540$ Pa. The same principle drives the Venturi meter and the
carburettor.

The equation also marks where fluid mechanics stops being simple. In a gas above
roughly a third of the speed of sound, density changes along the streamline and
the incompressible form fails. In a viscous fluid, the sum decreases downstream
as energy is dissipated. A wing is not explained by the equation alone: it relates
speed to pressure, but the speed field comes from the circulation that the wing’s
shape and angle of attack generate.

### The connections

**[196](#w196)** is conservation of energy, of which this is the per-unit-volume
statement for a fluid element. **[185](#w185)** is the Navier–Stokes equation,
whose inviscid, steady form integrates to Bernoulli’s equation along a
streamline. **[208](#w208)** is the Reynolds number, which estimates whether the
inviscid assumption is tenable in a given flow.

### The reflection

The equation is a budget, and a budget only balances while nothing is spent. In
a real pipe the sum falls from one section to the next, and the fall is the
energy that viscosity turns into heat. Bernoulli’s equation describes the part of
fluid motion that is reversible; the rest is where the subject becomes harder.
