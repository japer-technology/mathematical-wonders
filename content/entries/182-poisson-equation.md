---
id: '182'
slug: poisson-equation
title: Poisson equation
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
  latex: \nabla ^{2}\varphi =f
  source: ∇²φ=f
  confidence: high
  notes: []
symbols:
  - symbol: φ
    meaning: the potential, a scalar field whose curvature encodes the source
    status: unverified
  - symbol: f
    meaning: the source density, given in advance and measured per unit volume
    status: unverified
  - symbol: ∇²
    meaning: the Laplacian, the divergence of the gradient
    status: unverified
  - symbol: ρ
    meaning: charge density in electrostatics, or mass density in gravitation
    status: unverified
  - symbol: ε₀
    meaning: the permittivity of free space in the electrostatic convention
    status: unverified
  - symbol: G
    meaning: Newton’s constant of gravitation
    status: unverified
  - symbol: q
    meaning: a point charge, the source of the Coulomb potential
    status: unverified
  - symbol: r
    meaning: distance from a point source
    status: unverified
  - symbol: x, x'
    meaning: the field point and the source point, vectors in three dimensions
    status: unverified
  - symbol: δ
    meaning: the Dirac delta, a distribution describing a source concentrated at a point
    status: unverified
connection: "a distribution of source ↔ the curvature of a potential"
connections:
  - '180'
  - '181'
  - '204'
sources: []
status: draft
accessibility:
  spoken: 'The sum of the second derivatives of the potential equals the source density at that point, so the curvature of the potential records how much source is there.'
  equations:
    - alt: 'The integral of the gradient of phi dotted with the outward normal over the boundary equals the integral of the source density over the region inside.'
      note: the flux form obtained by integrating over a region
    - alt: 'Phi of x equals x squared over two minus x over two, which is x times x minus one, all divided by two.'
      note: the one-dimensional solution with a constant source
    - alt: 'Phi of x equals the integral over space of the source density at x prime, divided by minus four pi times the distance from x to x prime.'
      note: the superposition of point-source potentials
  status: auto
editorial:
  imported: false
  word_count: 1154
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
    - Poisson’s original memoir and its relation to Gauss’s flux law await a check against the recorded works
    - the sign conventions for gravitational and electrostatic potentials are stated but need a physics review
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

Laplace’s equation forbids interior peaks. Its solutions are averages of their
surroundings, so a maximum in the middle of a region is impossible unless the
function is constant. Add one symbol on the right-hand side and the
prohibition lifts: peaks become not only possible but forced, and their size
is read off the source.

Poisson’s equation is that one symbol. It says the curvature of a potential at
each point is proportional to the amount of source there, so a distribution of
matter or charge determines a field by local bookkeeping. Every statement
about a field being created by something is a statement of this shape.

### The expression

$\nabla^2\varphi=f$: a second-order linear inhomogeneous partial differential
equation, with the unknown $\varphi$ on the left and the data $f$ on the
right. Laplace’s equation is the case $f=0$.

Sign conventions must be fixed before the equation means anything. In
electrostatics with $E=-\nabla\varphi$ and $\nabla\cdot E=\rho/\varepsilon_0$
it reads $\nabla^2\varphi=-\rho/\varepsilon_0$. In gravitation with
$g=-\nabla\varphi$ and $\nabla\cdot g=-4\pi G\rho$ it reads
$\nabla^2\varphi=+4\pi G\rho$. Both are Poisson’s equation; the difference is
the convention for the potential’s sign, and the physics sits in the
constants.

Conditions complete it: $\varphi$ twice differentiable, $f$ integrable, and a
boundary condition, since without one the solution is determined only up to a
harmonic function.

### The meaning

The right picture is local and average-based. In three dimensions the average
of $\varphi$ over a sphere of radius $r$ exceeds the centre value by about
$r^2\nabla^2\varphi/6$. So the equation says that where $f>0$ the potential
lies below the average of its neighbours, and the deficit grows with the
source.

That is Laplace’s averaging property with an error term attached. Laplace says
the average is exact; Poisson says the discrepancy is the source. Nothing else
changes: the equation is still about constraint, but the constraint is now
local and non-zero.

A second reading is a conservation law: since $\nabla^2\varphi$ is
$\nabla\cdot(\nabla\varphi)$, the field’s divergence is the source density,
and integrating over a region converts a statement about points into one about
surfaces.

### The symbols

$\varphi$ is the potential and $f$ the source density. $\nabla^2$ is the
Laplacian, the divergence of the gradient. $\rho$ is charge density in
electrostatics or mass density in gravitation, $\varepsilon_0$ the
permittivity of free space, $G$ Newton’s constant, $q$ a point charge and $r$
distance from it.

$x$ is the field point and $x'$ the source point, both vectors in three
dimensions. $\delta$ is the delta, a distribution rather than a function. Note
the units: $f$ carries those of $\varphi$ divided by length squared, which is
why the same equation serves a potential in volts and a temperature in kelvin.

### The discovery

The history of the equation is the history of converting a statement about
surfaces into a statement about points. Poisson wrote it in the 1810s, in work
on electricity and on the attraction of spheroids, as the equation satisfied
by the potential inside a body of given density. In that form it is a local
rewrite of what later became Gauss’s flux law, and the two are equivalent once
the divergence theorem is available.

The solution by a singular kernel came from Green in 1828; the distributional
reading, in which a point-source potential is literally the inverse of the
Laplacian, came in the twentieth century and made the older manipulations
rigorous. Exact dates, and the relation between Poisson’s and Gauss’s
formulations, await a check against the recorded works.

### The insight

Integrate over any region and the equation stops being local:

$$
\oint_{\partial\Omega}\nabla\varphi\cdot\mathbf{n}\,dS
=\int_{\Omega}f\,dV.
$$

The flux of the gradient through a closed surface depends only on the total
source inside, not on how that source is arranged. This is why a symmetric
shell exerts no force inside it, and why a point charge’s field falls off as
$1/r^2$ in three dimensions: the same flux crosses spheres of every radius,
and the area grows as $r^2$.

The point source is where the equation becomes an identity. In three
dimensions $1/r$ is harmonic away from the origin, and its flux through a
sphere of radius $R$ is $4\pi R^2\cdot(-1/R^2)=-4\pi$, independent of $R$.
Hence $\nabla^2(1/r)=-4\pi\delta$, and the potential of a point charge
follows: $\nabla^2(q/4\pi\varepsilon_0r)=-(q/\varepsilon_0)\delta$. The
singular solution is pinned down by its flux rather than by its values, which
is the same argument used to build a Green’s function.

### The demonstration

The one-dimensional case is short enough to do in full. On $(0,1)$ with
$\varphi(0)=\varphi(1)=0$ and $f=1$, integrating twice gives
$\varphi=x^2/2+bx+c$; the boundary conditions force $c=0$ and $b=-1/2$, so

$$
\varphi(x)=\frac{x^2}{2}-\frac{x}{2}=\frac{x(x-1)}{2}.
$$

Then $\varphi''=1$, both endpoints vanish, and the minimum is $-1/8$ at
$x=1/2$. The sign is consistent with the averaging reading: the source is
positive, and the solution sits below the average of its endpoints, which is
zero.

The same answer comes out of the kernel. For $\varphi''=f$ the Dirichlet
kernel is $-\min(x,\xi)(1-\max(x,\xi))$, and integrating it against $f=1$
reproduces $x(x-1)/2$; the values $-0.08$, $-0.125$ and $-0.09375$ at $x=0.2$,
$0.5$ and $0.75$ agree with the closed form. Two routes, one answer, and the
kernel generalises.

In three dimensions a point charge gives $\varphi=q/(4\pi\varepsilon_0r)$,
whose flux through a sphere of radius $R$ is $q/\varepsilon_0$ and whose
Laplacian is $-(q/\varepsilon_0)\delta$. Linearity then assembles a continuous
distribution:

$$
\varphi(x)=\int_{\mathbb{R}^3}\frac{f(x')}{-4\pi\,|x-x'|}\,dx'.
$$

Away from $x'=x$ the kernel is harmonic, so the only contribution to the
Laplacian comes from the singular point, where the delta supplies $f(x)$.

### The significance

Newtonian gravitation is the first application. The field of any mass
distribution solves the equation, and the shell theorem is a corollary of the
flux form.

Electrostatics is the second: capacitance and the method of images are Poisson
problems with fixed boundary values, and the potential between conductors is
determined by the whole configuration of charge and conductor.

In fluid mechanics the pressure of an incompressible flow satisfies
$\nabla^2p=-\rho\,\nabla\cdot(u\cdot\nabla u)$. Pressure is not a state
variable there; it is the multiplier enforcing $\nabla\cdot u=0$, and a
Poisson solve computes it at every step of a projection method.

### The connections

**[180](#w180)** is the inverse operator. The Green’s function of the
Laplacian is exactly what Poisson’s equation needs, and knowing $G$ and being
able to solve the equation are the same thing.

**[181](#w181)** is the case $f=0$, and the maximum principle used to prove
uniqueness is Laplace’s rather than Poisson’s: the inhomogeneous equation
inherits its boundary behaviour from the homogeneous one.

**[204](#w204)** is the flux form of the same statement. The divergence
theorem converts one into the other, and the differential version is what
fixes the $1/r^2$ fall-off in three dimensions.

### The reflection

Poisson’s equation is not a law about potentials but the local form of a
statement about flux: a field cannot be created anywhere without leaving a
trace in the curvature of whatever potential generates it. Read left to right
it predicts a field from a source; read right to left it recovers a source
from the shape of a potential.
