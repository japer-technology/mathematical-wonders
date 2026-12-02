---
id: '200'
slug: euler-lagrange-equation
title: Euler–Lagrange equation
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
  latex: d/dt(\partial L/\partial \dot{q})-\partial L/\partial q=0
  source: d/dt(∂L/∂q̇)-∂L/∂q=0
  confidence: medium
  notes:
    - 'left in math mode as variables: dt'
symbols:
  - symbol: L
    meaning: the Lagrangian, a function of coordinates, velocities and time, usually kinetic minus potential energy
    status: unverified
  - symbol: q
    meaning: a generalised coordinate, or the vector of all of them, describing the configuration
    status: unverified
  - symbol: q̇
    meaning: the generalised velocity, the time derivative of the coordinate
    status: unverified
  - symbol: t
    meaning: time in seconds, the single independent variable of the mechanical problem
    status: unverified
  - symbol: ∂L/∂q̇
    meaning: the partial derivative of the Lagrangian with respect to velocity, the conjugate momentum
    status: unverified
  - symbol: d/dt
    meaning: the total time derivative, taken along the actual path so that q and q̇ vary with time
    status: unverified
  - symbol: V
    meaning: the potential energy as a function of position
    status: unverified
  - symbol: r, θ
    meaning: polar coordinates, radius and angle, used for the central-force example
    status: unverified
  - symbol: m
    meaning: the mass of the particle or body
    status: unverified
connection: "a whole path made stationary ↔ a differential equation obeyed at each instant"
payoff: "How a single scalar function plus differentiation replaces forces, with constraints handled by the choice of coordinates alone"
connections:
  - '199'
  - '193'
  - '201'
sources: []
status: editorial-review
accessibility:
  spoken: The total time derivative of the partial derivative of the Lagrangian with respect to velocity, minus the partial derivative with respect to position, equals zero.
  equations:
    - alt: m times x double dot equals minus the derivative of the potential V with respect to x.
      note: the Euler–Lagrange equation for a particle in a potential
    - alt: R equals v squared times sine of two theta divided by g, which is four hundred times zero point eight six six divided by nine point eight one, equal to thirty five point three metres.
      note: range of the projectile from the solved equations of motion
    - alt: m r double dot equals m r theta dot squared minus the derivative of V with respect to r, and the time derivative of m r squared theta dot equals zero.
      note: radial and angular equations for motion in a central potential
  status: auto
editorial:
  imported: false
  word_count: 1238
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
    - the division of credit checks against the record (Euler 1744; Lagrange's letter to Euler of 12 August 1755, published 1762; Mécanique analytique 1788), but the Lagrange sources have no entries in research/references.bib yet (keys lagrange1762 and lagrange1788 proposed)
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

Write down the kinetic energy, subtract the potential energy, and
differentiate. That recipe produces the orbit of a planet, the shape of a
hanging chain, the path of a light ray and the equations of a field, and it
never mentions a force. The quantity it differentiates is a single function of
position, velocity and time.

The equation that results is ordinary in form and extraordinary in reach: one
differential equation for the path, obtained from a statement about the whole
path, and the same in every one of those cases. The physics enters only
through the single function that is fed in; the machinery that turns it into
motion is always the same differentiation.

### The expression

The displayed line is a second-order differential equation, or a system of
them, one for each generalised coordinate. It is the local form of the
stationarity condition: the total time derivative of the partial derivative of
$L$ with respect to velocity equals the partial derivative of $L$ with respect
to position.

It applies when $L$ is a smooth function of $q$, $\dot q$ and $t$, when the
endpoints of the motion are fixed, and when the coordinates are independent,
so that constraints have already been used up in choosing them. One further
condition is usually passed over in silence: the second derivative of $L$ with
respect to velocity must be invertible. If it is not, the equation cannot be
solved for the accelerations.

### The meaning

The equation is Newton’s second law with the bookkeeping done in whatever
coordinates fit the problem. The partial derivative with respect to velocity
is the momentum conjugate to that coordinate; the partial derivative with
respect to position is the generalised force. Read that way, the equation says
that the rate of change of conjugate momentum equals the generalised force.

Its practical advantage is that constraint forces never appear. A bead on a
wire, a pendulum with a rigid rod, a rolling coin: choose coordinates that
already respect the constraint, and the forces holding the constraint do no
work and drop out of the calculation.

### The symbols

$L$ is the Lagrangian, a scalar function of $q$, $\dot q$ and $t$, in joules.
$q$ may stand for one coordinate or for the whole list. $\dot q$ is the time
derivative of $q$. The symbol $\partial$ marks a partial derivative, holding
the other arguments fixed, while $d/dt$ is the total derivative along the
path, which differentiates everything that depends on time. The distinction
matters: $\partial L/\partial\dot q$ is a function of $q$, $\dot q$ and $t$,
and $d/dt$ of it produces the acceleration. $V$ is the potential energy, and
$r$ and $\theta$ are polar coordinates in the central-force example.

### The discovery

Euler solved the general problem of extremising an integral in his treatise on
the calculus of variations of 1744, and the equation carries his name for that
reason. Lagrange arrived at the same condition from a different direction in
the 1750s, and his analytical mechanics of 1788 rebuilt the whole subject on
it. The book is famous for containing no diagrams: the geometry is all in the
algebra.

The equation was not invented for mechanics. It belongs to the calculus of
variations, where it answers questions about curves of shortest length or
least area, and it entered physics because motion turned out to be a
variational problem.

### The insight

The mechanism has two steps. First, the variation of the action produces a
term containing the derivative of the variation. Moving the time derivative
off that variation and onto the partial derivative of $L$ is an integration by
parts, and the boundary term it creates vanishes because the variation is zero
at both ends of the interval. Second, the remaining integral is an arbitrary
function times a bracket, and it can vanish for every choice only if the
bracket vanishes everywhere.

The order of the equation follows from the same structure. Since $L$ depends
on velocity, $\partial L/\partial\dot q$ is itself a function of $q$, $\dot q$
and $t$; differentiating it once with respect to time brings in $\ddot q$. One
time derivative applied to a first-derivative dependence is exactly a
second-order equation, which is why mechanics needs two initial conditions per
coordinate.

### The demonstration

For a particle of mass $m$ in a potential $V(x)$, take
$L=\tfrac12m\dot x^{2}-V(x)$. The partial derivative with respect to velocity
is $m\dot x$, its time derivative is $m\ddot x$, and the partial derivative
with respect to position is $-V^{\prime}(x)$. The condition becomes

$$
m\ddot x=-V^{\prime}(x),
$$

which is Newton’s second law with the force written as minus the gradient of a
potential.

In two dimensions with gravity, $L=\tfrac12m(\dot x^{2}+\dot y^{2})-mgy$, and
the two equations are $\ddot x=0$ and $\ddot y=-g$. Launching at $20$ m
s$^{-1}$ and $30°$ above the horizontal gives $v_x=17.32$ and $v_y=10.00$ m
s$^{-1}$, so the flight lasts $2.039$ s and the range is

$$
R=\frac{v^{2}\sin 2\theta}{g}=\frac{(20)^{2}(0.866)}{9.81}=35.3\ \text{m}.
$$

The same coordinates give the same answer as Newtonian bookkeeping: nothing is
gained yet except the method.

The gain appears when the coordinates change. In polar coordinates a central
potential gives $L=\tfrac12m(\dot r^{2}+r^{2}\dot\theta^{2})-V(r)$. The angle
does not appear in $L$, so its conjugate momentum is conserved, and the radial
equation reads

$$
m\ddot r=mr\dot\theta^{2}-V^{\prime}(r),\qquad
\frac{d}{dt}\left(mr^{2}\dot\theta\right)=0 .
$$

The centrifugal term was not inserted by hand. It came out of differentiating
$r^{2}\dot\theta^{2}$ with respect to $r$, and the conserved quantity came out
of the missing angle. For a circular orbit at $r=7.0\times10^{6}$ m about the
Earth, the two terms balance at $v^{2}/r=8.13$ m s$^{-2}$, giving $v=7.55$ km
s$^{-1}$ and a period of $97$ minutes.

### The significance

The equation is the working tool of every branch of mechanics that has to
handle constraints. Robotics, multibody dynamics and spacecraft control all
solve it numerically. In field theory the same condition applied to a
Lagrangian density produces the Klein–Gordon equation, Maxwell’s equations and
the equations of the Standard Model.

It also reorganises geometry. The geodesic equation of general relativity,
which says that free bodies follow the straightest available paths in curved
spacetime, is the Euler–Lagrange equation of a metric. And because the
equation follows from stationarity of an action, it is the object that
Noether’s theorem acts on: symmetries of $L$ become conservation laws.

### The connections

**[199](#w199)** states the variational condition from which this equation is
derived. **[193](#w193)** is the special case for a single particle in a
potential, recovered exactly as the worked example shows. **[201](#w201)**
transforms the same content into Hamilton’s first-order equations by replacing
velocities with conjugate momenta.

### The reflection

The equation does not add a new law of nature to Newton’s. It removes
something: the forces, which are replaced by a single scalar function and a
rule for differentiating it. What remains when the forces are gone is geometry
in configuration space, and the motion is the curve that makes a certain
integral stationary along it.
