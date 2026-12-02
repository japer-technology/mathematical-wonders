---
id: '216'
slug: einstein-field-equations
title: Einstein field equations
part:
  numeral: XIV
  slug: relativity-gravity
  title: Relativity, Gravity & Cosmology
discipline: relativity and gravitation
themes:
  - relativity
  - gravity
  - cosmology
expression:
  kind: math
  latex: G_{\mu \nu}+\Lambda g_{\mu \nu}=(8\pi G/c^{4})T_{\mu \nu}
  source: G_{μν}+Λg_{μν}=(8πG/c⁴)T_{μν}
  confidence: high
  notes: []
symbols:
  - symbol: G_μν
    meaning: the Einstein tensor, built from the Ricci tensor and the curvature scalar
    status: unverified
  - symbol: R_μν
    meaning: the Ricci tensor, a trace of the Riemann curvature tensor
    status: unverified
  - symbol: R
    meaning: the curvature scalar, the metric trace of the Ricci tensor
    status: unverified
  - symbol: g_μν
    meaning: the metric tensor, the ten unknown functions the equations solve for
    status: unverified
  - symbol: T_μν
    meaning: the stress-energy tensor, density and flux of energy and momentum
    status: unverified
  - symbol: Λ
    meaning: the cosmological constant, a constant with units of inverse length squared
    status: unverified
  - symbol: G
    meaning: Newton’s constant of gravitation
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: μ, ν
    meaning: coordinate indices running from 0 to 3
    status: unverified
connection: "energy and momentum ↔ the curvature of spacetime"
payoff: "Why energy conservation is forced by a curvature identity, leaving only one constant that the Newtonian limit fixes"
connections:
  - '215'
  - '217'
  - '222'
sources: []
status: editorial-review
accessibility:
  spoken: The Einstein tensor plus the cosmological constant times the metric equals eight pi G divided by the fourth power of the speed of light, all times the stress-energy tensor.
  equations:
    - alt: The Einstein tensor equals the Ricci tensor minus one half the curvature scalar times the metric.
      note: definition of the Einstein tensor
    - alt: The Laplacian of the Newtonian potential equals four pi G times the density.
      note: Poisson equation recovered from the time-time component
    - alt: The time derivative of the density plus three times the expansion rate times the density plus pressure over the speed of light squared equals zero.
      note: conservation law for a perfect fluid in an expanding universe
  status: auto
editorial:
  imported: false
  word_count: 1145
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
    - the weak-field reduction is carried out only for dust in the Newtonian gauge, not for a general source
    - the Einstein-Hilbert priority relation has been checked against published scholarship (Hilbert submitted on 20 November 1915, Einstein presented on 25 November), but no history-of-physics source is yet recorded in the bibliography
    - the claim that six components propagate is stated without counting the constraints in detail
    - the curvature radius was rechecked on 2026-11-27; one over the square root of 1.03 times 10 to the minus 22 per square metre is about 10 to the 11 metres, two thirds of an astronomical unit; the body now says so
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

The constant in front of these equations is $2.1\times10^{-43}$. Spacetime is
stiff beyond any laboratory material: the entire Earth bends it by less than
one part in a billion, and the Sun by two parts in a million. A theory that
describes the fall of an apple and the orbit of the Moon with one constant that
small is doing something unusual with the word “curvature”.

The equations are also fewer than they look. Written as one line, they are ten
coupled equations for ten unknown functions, and four of them are not
independent. They do not say how matter moves. They say how much curvature a
given distribution of energy demands, and leave the motion to a separate
equation.

### The expression

The expression is a tensor equation: both sides are symmetric, rank-two
tensors, so it stands for ten equations. The left side is geometry. The right
side is source. The factor $8\pi G/c^{4}$ is not decoration; it is the
conversion that makes an energy density on the right produce an inverse length
squared on the left, which is what curvature measures.

Conditions belong to the statement. $\Lambda$ must be constant, not a field.
The connection must be the Levi-Civita one. The equation is local: it relates
the curvature at an event to the energy at that same event, and global
structure such as a horizon or a cosmological model comes from solving the
resulting differential equations with boundary conditions.

### The meaning

The equation is a budget, not a mechanism. At each point it says: the way
volumes of freely falling particles begin to converge or diverge is fixed by
the energy density and momentum flux there. Change the matter and the geometry
must respond at the same point, with no delay and no medium in between.

The familiar summary that matter tells spacetime how to curve, and spacetime
tells matter how to move, splits the theory in two. This entry is the first
half. The second half is the geodesic equation, and the split is not arbitrary:
once the metric is known, the trajectories follow, but the metric itself has to
be found from the matter.

### The symbols

$G_{\mu\nu}$ is the Einstein tensor, defined by

$$
G_{\mu\nu}=R_{\mu\nu}-\frac{1}{2}R\,g_{\mu\nu},
$$

where $R_{\mu\nu}$ is the Ricci tensor, $R$ the curvature scalar, and
$g_{\mu\nu}$ the metric. $\Lambda$ is the cosmological constant, with units of
inverse length squared. $T_{\mu\nu}$ is the stress-energy tensor: $T_{00}$ is
energy density, $T_{0i}$ momentum flux, and $T_{ij}$ stress. $G$ is Newton’s
constant and $c$ the speed of light. The indices $\mu$ and $\nu$ run from $0$
to $3$, and the signature is $(-,+,+,+)$.

### The discovery

Einstein presented the completed theory to the Prussian Academy in four short
papers in November 1915. The final paper contains the equations in the form
used here. Hilbert submitted a paper with the same equations in the same month,
and the question of priority has been argued by historians ever since; this
account takes no position beyond noting that both derivations were in circulation
at once.

Two later episodes changed how the equation was read. Einstein added $\Lambda$
in 1917 to allow a static universe, then the expansion found by Friedmann in
1922 and Lemaître in 1927 made the term unnecessary. It returned in 1998, when
measurements of distant supernovae indicated that the expansion is
accelerating. Those dates and attributions are unverified here.

### The insight

The mechanism is an identity. The contracted Bianchi identity says that
$\nabla^{\mu}G_{\mu\nu}$ vanishes for any metric whatsoever. It is not an
assumption about matter but a fact about curvature. Since the left side is
automatically divergence-free, the right side must be as well, and that forces
$\nabla^{\mu}T_{\mu\nu}=0$: energy and momentum conservation is a consistency
condition on the theory, not a separate law.

The second mechanism is dimensional. Any multiple of $T_{\mu\nu}$ would be
allowed by symmetry, so the coefficient has to be fixed from outside. The
Newtonian limit does it, and the result is $8\pi G/c^{4}$. The $8\pi$ is the
fingerprint of three spatial dimensions: it appears because the trace of the
spatial part of the equation contributes, and a different number of dimensions
would give a different constant.

### The demonstration

Take a weak, static field with $g_{00}=-(1+2\Phi/c^{2})$, where $\Phi$ is the
Newtonian potential. The only Christoffel symbols that matter are
$\Gamma^{i}_{00}=\partial_{i}\Phi/c^{2}$, so the time-time Ricci component is
$R_{00}\approx\nabla^{2}\Phi/c^{2}$ and the curvature scalar is
$R\approx2\nabla^{2}\Phi/c^{2}$. Hence $G_{00}\approx2\nabla^{2}\Phi/c^{2}$.

For dust at rest, $T_{00}=\rho c^{2}$ and the trace is $T=-\rho c^{2}$, so the
field equation gives

$$
\frac{2\nabla^{2}\Phi}{c^{2}}
=\frac{8\pi G}{c^{4}}\rho c^{2},
\qquad\text{that is,}\qquad
\nabla^{2}\Phi=4\pi G\rho .
$$

This is Poisson’s equation, and the coefficient is not adjustable: it is what
the $8\pi G/c^{4}$ was chosen to produce. For the Earth, whose mean density is
$5514\ \mathrm{kg\,m^{-3}}$, the right side is $4.62\times10^{-6}$ s$^{-2}$. The
corresponding $G_{00}$ is $1.03\times10^{-22}$ m$^{-2}$, a curvature radius of
about $10^{11}$ m, or two thirds of an astronomical unit.

The divergence identity gives a second, independent check. For a perfect fluid
in an expanding universe it reads

$$
\dot{\rho}+3H\left(\rho+\frac{p}{c^{2}}\right)=0 .
$$

For pressureless matter this is $\dot{\rho}+3H\rho=0$, whose solution is
$\rho\propto a^{-3}$: density falls as the cube of the scale factor, as
dilution requires. Conservation here is not an extra assumption laid on top of
the theory. It is what the geometry requires of the source, and it is what makes
the expanding solutions consistent.

### The significance

Ten equations with four identities leave six independent components for the
metric. Four of those are constraints on initial data; the remaining two
describe propagation, and they carry the two polarisations of a gravitational
wave. That is why the theory predicts radiation with exactly two states and no
more.

The equation also made specific structures calculable rather than arguable.
Schwarzschild solved it for a spherical vacuum within weeks of its publication.
Binary pulsar timing, the images of black-hole shadows, and the acoustic peaks
in the cosmic microwave background are all fits of measured data to solutions
of this one equation, with $G$ and the cosmological parameters as the free
numbers.

### The connections

**[217](#w217)** is the first exact solution, the metric outside a spherical
mass, obtained from these equations with $T_{\mu\nu}=0$. **[215](#w215)** is
the other half of the theory: once the metric is fixed here, free fall follows
from the geodesic equation. **[222](#w222)** treats the $\Lambda$ term on its
own, including why a constant added to the left side acts like an energy of
empty space.

### The reflection

The theory has one adjustable constant, and the Newtonian limit fixes it. That
is why general relativity is a prediction rather than a fit: change $8\pi G/c^{4}$
and the perihelion of Mercury moves. The curvature of spacetime is not an
interpretation placed on the equations afterwards; it is what the left side
measures, and the smallness of the constant is the only reason the word sounds
strange.
