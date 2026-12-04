---
id: '185'
slug: navier-stokes-equations
title: Navier–Stokes equations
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
  latex: \rho (\partial v/\partial t+v\cdot \nabla v)=-\nabla p+\mu \nabla ^{2}v+f,\qquad \nabla \cdot v=0
  source: ρ(∂v/∂t+v·∇v)=-∇p+μ∇²v+f
  confidence: high
  notes:
    - the display has been completed editorially with the incompressibility condition; the source string records the momentum equation alone
symbols:
  - symbol: v
    meaning: the fluid velocity, a vector with one component per spatial dimension
    status: unverified
  - symbol: ρ
    meaning: the fluid density, taken constant for an incompressible fluid
    status: unverified
  - symbol: p
    meaning: the pressure, a scalar field that adjusts to keep the flow incompressible
    status: unverified
  - symbol: μ
    meaning: the dynamic viscosity in pascal seconds, measuring resistance to shear
    status: unverified
  - symbol: f
    meaning: the body force per unit volume, such as gravity or a rotating-frame force
    status: unverified
  - symbol: ∇
    meaning: the gradient operator, so that v dot nabla is the directional derivative along the flow
    status: unverified
  - symbol: ν
    meaning: the kinematic viscosity, equal to mu divided by rho
    status: unverified
  - symbol: Re
    meaning: the Reynolds number, the dimensionless ratio of inertial to viscous effects
    status: unverified
  - symbol: ∇·v
    meaning: the divergence of the velocity field; zero for an incompressible flow
    status: unverified
connection: "Newton’s law for a fluid parcel ↔ a nonlinearity that moves energy between scales"
payoff: "The one term, self-transport, that explains turbulence and keeps a Millennium Problem open"
connections:
  - '183'
  - '188'
  - '193'
sources: []
status: editorial-review
accessibility:
  spoken: Density times the sum of the local acceleration and the convective acceleration equals minus the pressure gradient plus viscosity times the Laplacian of velocity plus a body force, and the divergence of the velocity is zero.
  equations:
    - alt: After dividing by density, the acceleration of a fluid parcel plus its convective term equals minus the pressure gradient plus one over the Reynolds number times the Laplacian of velocity.
      note: the dimensionless form that isolates the Reynolds number
    - alt: The velocity profile is U times one minus y squared over h squared, the pressure falls linearly as p zero minus G x, and G equals two mu U over h squared.
      note: the plane Poiseuille solution used in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1237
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
    - Navier's and Stokes's derivations check against navier1822 and stokes1845 (read 1822 and 1845, published 1827 and 1849); Euler's 1757 memoir is verified but has no entry in research/references.bib yet (key euler1757 proposed)
    - the open status of the three-dimensional problem was checked against the official Clay statement (Fefferman), but the record has no bibliography entry for it (key fefferman2006 proposed)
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

A tap opened a little way releases water in a smooth glassy column. Opened
further, the column begins to waver, then to break into eddies, then into a
churn that never repeats. The fluid has not changed. The speed has.

One equation covers both regimes and fits on a single line. It is Newton’s
second law written for a fluid parcel that is itself moving, and it has been
in continuous use for aeroplanes, weather forecasts and pipelines for well
over a century. What it has never had is a proof that, started from smooth
data in three dimensions, it produces a smooth solution that continues for all
time. That question is one of the Clay Mathematics Institute’s Millennium
Prize Problems, and it remains open.

### The expression

The displayed expression is a vector equation: three scalar equations in three
dimensions, written as one. The left side is the density multiplied by the
acceleration of a fluid parcel. The right side lists the forces per unit
volume that produce it — the pressure gradient, the viscous term, and a body
force.

The display is the momentum balance for an incompressible Newtonian fluid, and
it is not the whole system. Incompressibility requires a second condition,
$\nabla\cdot v=0$, which does not appear in the line above. The pressure is
not an independent physical input either: it adjusts itself at every instant
so that the velocity field stays divergence-free. A compressible flow needs
the full continuity equation and an equation of state as well.

The equation is nonlinear because of the term $v\cdot\nabla v$, and that term
is the source of every difficulty.

### The meaning

Follow a small parcel of fluid and ask how its velocity changes. That is not
the same as asking how the velocity changes at a fixed point, because the
parcel moves into places where the flow is already different. The material
derivative, $\partial v/\partial t+v\cdot\nabla v$, adds the change due to
motion to the change due to time.

Read that way the equation is ordinary mechanics. Mass times acceleration
equals the sum of forces. The peculiarity is that the velocity appears on both
sides: the field is transported by itself, so a fast region can drag its
neighbours along and amplify a small disturbance.

### The symbols

$v$ is the velocity vector, $x$ the position and $t$ the time. $\rho$ is the
density, constant for an incompressible fluid, and $p$ is the pressure. $\mu$
is the dynamic viscosity, in pascal seconds, and $f$ collects body forces per
unit volume.

$\nabla$ is the gradient; $v\cdot\nabla$ is the directional derivative along
the flow, and $\nabla^2v$ is the Laplacian applied to each component.
$\nu=\mu/\rho$ is the kinematic viscosity, in square metres per second, and
$Re$ is the Reynolds number built from a length scale, a speed and $\nu$.

### The discovery

The inviscid version is Euler’s, from 1757: momentum balance with pressure
alone, and no friction. Claude-Louis Navier added a term proportional to the
Laplacian of velocity in a memoir read in 1822, justifying it with a molecular
model of the fluid. George Gabriel Stokes derived the same term in 1845 from a
continuum assumption about stress, and the modern form is close to his. The
double name is a later convention, and the historical records need checking
before the dates are printed.

What matters for the mathematics is the gap between the derivation and the
analysis. The equation was written down, used and trusted long before anyone
could say what class of solutions it admits.

### The insight

Divide by the density, drop the body force, and rescale lengths by $L$, speeds
by $U$ and time by $L/U$. The equation rearranges into

$$
\frac{\partial v}{\partial t}+v\cdot \nabla v=-\nabla p+\frac{1}{Re}\nabla^{2}v,
\qquad Re=\frac{\rho UL}{\mu},
$$

with $p$ now standing for pressure divided by density. Every constant except
one has disappeared. The behaviour of a given geometry depends on the Reynolds
number alone, which is why a model aircraft in a wind tunnel can stand in for
a full-size one.

The balance also explains turbulence. At small $Re$ the Laplacian dominates:
it diffuses momentum, smooths gradients and keeps solutions tame. At large
$Re$ the nonlinear term dominates and transfers energy from large eddies to
small ones, until gradients are sharp enough for viscosity to act. The
transfer across scales is the mechanism, and it is why the equation’s
solutions look nothing like their initial data at high speed.

### The demonstration

Take flow between two parallel plates, driven by a pressure gradient, and try
the steady profile

$$
u(y)=U\left(1-\frac{y^{2}}{h^{2}}\right),\qquad p=p_{0}-Gx,\qquad G=\frac{2\mu U}{h^{2}},
$$

with $v=(u(y),0,0)$. Nothing depends on time or on $x$, so
$\partial v/\partial t$ vanishes and $v\cdot\nabla v=u\,\partial_{x}v=0$: the
nonlinear term is exactly zero, which is why this flow has a closed form. The
Laplacian gives $u''(y)=-2U/h^{2}$ in the $x$ component and zero in the
others, and $-\nabla p$ is $(G,0,0)$. The momentum equation in $x$ reads
$0=G-2\mu U/h^{2}$, satisfied by the definition of $G$; the other two
components read $0=0$. Incompressibility holds because
$\partial u/\partial x=0$.

Now put in water: $\mu=1.0\times 10^{-3}$ pascal seconds, half-gap $h=5$
millimetres, centreline speed $U=0.1$ metres per second. Then
$G=2(1.0\times 10^{-3})(0.1)/(5\times 10^{-3})^{2}=8$ pascals per metre, so
the pressure falls by 80 pascals over ten metres, about eight millimetres of
water head. The Reynolds number with $D=2h$ is
$10^{3}\times 0.1\times 0.01/10^{-3}=10^{3}$, below the few thousand at which
pipe flow becomes turbulent.

### The significance

Weather and climate models integrate these equations with rotation and
stratification added; aircraft designers integrate them over complex geometry
with a turbulence model standing in for the scales they cannot resolve. Both
practices rest on the equation, not on a theorem about it.

That is the odd position of the subject. The two-dimensional case has a global
existence and uniqueness theory. The three-dimensional case does not, and the
prize problem asks whether a solution can develop a singularity in finite
time. Meanwhile the equations are solved numerically every day, in a regime
where their solutions are not known to exist.

### The connections

**[183](#w183)** supplies the viscous term: $\mu\nabla^2v$ is a diffusion
operator applied to momentum, and with the nonlinear term dropped the equation
becomes a heat equation for velocity. **[188](#w188)** takes the convection
equations derived from this one and truncates them to three variables, which
is where the Lorenz system comes from. **[193](#w193)** is the same law for a
single particle; this entry is that law written for a continuum, with the
material derivative replacing ordinary acceleration.

### The reflection

The compactness of the equation is misleading. What it compresses is not a
simple rule but a feedback loop, in which the velocity field carries itself
and moves energy to smaller and smaller scales. Whether that loop can
concentrate enough energy to break a smooth solution is a question about the
equation, not about water, and it is still unanswered.
