---
id: '181'
slug: laplace-equation
title: Laplace equation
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
  latex: \nabla ^{2}u=0
  source: ∇²u=0
  confidence: high
  notes: []
symbols:
  - symbol: ∇²
    meaning: the Laplacian, the sum of the second partial derivatives in each coordinate direction
    status: unverified
  - symbol: ∇
    meaning: the gradient, so that the Laplacian is the divergence of the gradient
    status: unverified
  - symbol: u
    meaning: the unknown function, called harmonic when its Laplacian vanishes
    status: unverified
  - symbol: x, y, z
    meaning: Cartesian coordinates on the domain
    status: unverified
  - symbol: r, θ
    meaning: polar coordinates in the plane, used for the disc example
    status: unverified
  - symbol: Ω
    meaning: the domain on which the equation is posed
    status: unverified
  - symbol: ∂Ω
    meaning: the boundary of the domain, where the data is imposed
    status: unverified
  - symbol: n
    meaning: the outward unit normal to a surface, used in flux statements
    status: unverified
connection: "a fixed rim ↔ a surface with no interior peak"
connections:
  - '072'
  - '182'
  - '183'
sources: []
status: draft
accessibility:
  spoken: 'The sum of the second derivatives of the potential in every direction is zero, so the function equals its own average around every point.'
  equations:
    - alt: 'In polar coordinates the Laplacian is the second derivative in r, plus one over r times the first derivative in r, plus one over r squared times the second derivative in theta.'
      note: the polar form of the Laplacian used in the disc example
    - alt: 'u of x and y equals sine hyperbolic of pi y divided by sine hyperbolic of pi, times sine of pi x.'
      note: the harmonic function on the unit square with boundary data on one side
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - the eighteenth-century origin of the equation and the attribution of the mean value property to Gauss need primary-source checks
    - the convergence of the averaging iteration is asserted without a proof and needs review
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

A soap film stretched across a bent wire has no choice about its shape. It
settles, and the surface has a strange property: the height at each interior
point is the average of the heights on any small circle round it. Nothing in
the middle can be higher than everything near it.

That averaging forbids peaks. If the film had an interior maximum, the average
on a small circle round it would be lower than the value at the centre,
contradicting the property, so the highest point must lie on the wire. The
equation behind this is one line long, and its consequences — the shape
determined by the rim, the absence of interior extrema — follow from the same
fact.

### The expression

$\nabla^2u=0$: the sum of the second partial derivatives in each coordinate
direction is zero. It is a second-order linear homogeneous partial
differential equation, the homogeneous member of the Poisson family.

The divergence form is the physical reading, $\nabla\cdot(\nabla u)=0$, which
says the flux of the gradient through any closed surface is zero: nothing is
created or absorbed inside.

$u$ must be twice differentiable on a domain $\Omega$, and a boundary
condition must be supplied — values on $\partial\Omega$ for Dirichlet, the
normal derivative for Neumann, or a mixture. The equation alone has infinitely
many solutions, every linear function among them, so the boundary data belongs
to the problem.

Solutions are called harmonic. That is a definition; the mean value property,
the maximum principle and uniqueness are theorems.

### The meaning

Three descriptions coincide, and their coincidence is the content. The
equation says the curvature in perpendicular directions cancels. The averaging
property says the value at a point is fixed by its surroundings rather than by
anything local. In two dimensions, being the real part of a holomorphic
function makes them shadows of analytic ones.

The consequence is negative. A harmonic function has no interior maximum or
minimum unless it is constant, so a boundary value problem has at most one
solution and the interior is not free.

### The symbols

$\nabla^2$ is the Laplacian and $\nabla$ is the gradient, so
$\nabla^2=\nabla\cdot\nabla$. $u$ is the unknown function; $x$, $y$ and $z$
are Cartesian coordinates; $r$ and $\theta$ are polar coordinates in the
plane, with $u_{rr}$ the second derivative in $r$.

$\Omega$ is the domain and $\partial\Omega$ its boundary. $n$ is the outward
unit normal, used wherever a flux appears. $\Delta$ is an alternative symbol
for the Laplacian, common in physics, and some authors attach a sign to it, so
the convention should be checked when the equation is quoted with a source
term.

### The discovery

The equation is older than its name. It appears in eighteenth-century work on
fluid motion and on the figure of the Earth, and Laplace used it
systematically for the gravitational potential in the 1780s, which is how the
name attached. The mean value property came later, from Gauss in the 1840s,
and it changed the subject: a statement about derivatives became a statement
about averages, which made the maximum principle and the uniqueness theorem
accessible.

The complex reading arrived with Riemann and the Cauchy–Riemann equations, and
the variational reading — harmonic functions minimise the Dirichlet energy —
is nineteenth-century too. Dates and attributions need bibliography checks.

### The insight

Take a harmonic $u$ and a ball of radius $r$ about a point. The divergence
theorem applied to $\nabla u$ over the ball gives
$\oint_{\partial B}\nabla u\cdot n\,dS=\int_B\nabla^2u\,dV=0$. On a sphere the
left side is the rate of change of the average of $u$ with respect to $r$
times the surface area, so the average is independent of $r$. As $r\to0$ it
tends to the value at the centre, and the mean value property follows.

The converse runs by Taylor expansion: averaging over a small sphere cancels
the first-order term by symmetry and leaves $u$ plus $(r^2/6)\nabla^2u$ in
three dimensions. If the average equals the centre value for every $r$, that
coefficient vanishes.

The maximum principle then costs nothing. At an interior maximum the value is
at least as large as every average around it, so equality holds, $u$ is
constant nearby, and connectedness does the rest.

### The demonstration

Two boundary value problems. On the unit disc with boundary data
$\cos2\theta$, try $u=r^2\cos2\theta$. In polar coordinates the Laplacian is

$$
u_{rr}+\frac{1}{r}u_r+\frac{1}{r^2}u_{\theta\theta}.
$$

Here $u_{rr}=2\cos2\theta$, $u_r=2r\cos2\theta$ so $u_r/r=2\cos2\theta$, and
$u_{\theta\theta}=-4r^2\cos2\theta$ so the last term is $-4\cos2\theta$. The
sum is $2+2-4=0$. At $r=1$ the boundary value is $\cos2\theta$ as required,
and at the centre $u=0$, which is the average of $\cos2\theta$ round the
circle.

On the unit square, take $u=0$ on three sides and $u(x,1)=\sin\pi x$. Then

$$
u(x,y)=\frac{\sinh(\pi y)}{\sinh\pi}\sin(\pi x).
$$

Each factor is harmonic in its own variable: the second derivative of
$\sin(\pi x)$ is $-\pi^2\sin(\pi x)$ and that of $\sinh(\pi y)$ is
$+\pi^2\sinh(\pi y)$, so the two cancel. The boundaries check as well: $y=0$
gives $\sinh0=0$; $x=0$ or $1$ gives $\sin0=\sin\pi=0$; $y=1$ gives the factor
one.

At the centre, $\sinh(\pi/2)/\sinh\pi=2.30130/11.54874=0.19927$. The value
lies between $0$ and $1$, as the maximum principle requires, and well below
the maximum of the boundary data.

### The significance

Steady heat is the original case. A plate with fixed edge temperatures has a
harmonic temperature field, and the method that replaces each grid value by
the average of its four neighbours converges to it, since the discrete
equation is the discrete averaging property.

Electrostatics follows: in a charge-free region the potential is harmonic, so
the field between conductors is fixed by their voltages alone.

Complex analysis supplies a method. Real and imaginary parts of holomorphic
functions are harmonic, so a conformal map carries a Laplace problem from a
difficult domain to an easy one, and aerofoil flows are computed this way.

Minimal surfaces close the circle. A soap film minimises area, and for small
slopes the area functional is the Dirichlet energy plus higher-order terms,
whose minimiser is harmonic.

### The connections

**[072](#w072)** supplies the examples: differentiating the Cauchy–Riemann
relations shows that $u_{xx}+u_{yy}=0$, so every holomorphic function gives a
pair of harmonic functions, and on a simply connected domain every harmonic
function has a conjugate.

**[182](#w182)** adds the source term. The deviation of the spherical average
from the centre value is then proportional to the source density, and
Laplace’s equation is the case $f=0$.

**[183](#w183)** supplies the dynamics. Its steady state is Laplace’s
equation, so every harmonic function is a possible equilibrium temperature
profile, and the heat equation is the route by which a profile becomes one.

### The reflection

Laplace’s equation contains no time. It says the interior of a region is not
free: once the rim is fixed, every interior value is determined, and none can
exceed the rim. That is a constraint rather than a process, and it is why the
equation appears wherever a system has stopped moving but has not stopped
being shaped by its boundaries.
