---
id: '215'
slug: geodesic-equation
title: Geodesic equation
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
  latex: d^{2}x^\mu /d\tau ^{2} + \Gamma ^\mu _{\alpha \beta}(dx^\alpha /d\tau)(dx^\beta /d\tau)=0
  source: d²x^μ/dτ² + Γ^μ_{αβ}(dx^α/dτ)(dx^β/dτ)=0
  confidence: medium
  notes:
    - 'left in math mode as variables: dx'
symbols:
  - symbol: xᵘ
    meaning: the coordinates of an event, with the index mu running from 0 to 3
    status: unverified
  - symbol: τ
    meaning: proper time along a timelike worldline, the reading of a clock carried on it
    status: unverified
  - symbol: Γᵘ_αβ
    meaning: the Christoffel symbols of the metric, forty independent components in four dimensions
    status: unverified
  - symbol: g_μν
    meaning: the metric tensor, from whose first derivatives the Christoffel symbols are built
    status: unverified
  - symbol: α, β
    meaning: coordinate indices summed from 0 to 3 by the Einstein convention
    status: unverified
  - symbol: λ
    meaning: an affine parameter used in place of proper time along a null path
    status: unverified
connection: "free fall ↔ the straightest available path in a curved geometry"
payoff: "How the Christoffel term cancels the bending that coordinates introduce, making free fall mean zero acceleration in the geometry itself"
connections:
  - '210'
  - '214'
  - '216'
sources: []
status: editorial-review
accessibility:
  spoken: The second derivative of the coordinates with respect to proper time, plus the Christoffel symbol contracted with the two velocity components, equals zero.
  equations:
    - alt: Gamma mu alpha beta equals one half of the inverse metric g mu sigma times the sum of the alpha derivative of g beta sigma, the beta derivative of g alpha sigma, and minus the sigma derivative of g alpha beta.
      note: definition of the Christoffel symbols from the metric
    - alt: The second derivative of theta with respect to the affine parameter minus sine theta times cosine theta times the square of the derivative of phi equals zero.
      note: the geodesic equation on the unit sphere
    - alt: The second derivative of the radius with respect to time equals minus G M divided by the square of the radius.
      note: Newtonian limit of the radial geodesic equation
  status: auto
editorial:
  imported: false
  word_count: 1011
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
    - the reduction from the full geodesic equation to Newtonian motion is checked for radial motion only
    - the Christoffel symbols for the two-sphere are quoted without showing every metric derivative
    - the 1913 Einstein–Grossmann attribution is verified (the Entwurf derives the point-particle equation of motion from the variational principle and its Newtonian limit); the 1938 Einstein–Infeld–Hoffmann argument still needs a primary source; Christoffel’s 1869 memoir (Crelle 70, 46–70) is in the bibliography (added 2026-11-27)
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

The geodesic equation has the shape of Newton’s second law with a term bolted
on. That term is built from the Christoffel symbols, and it is not a force. It
records how the coordinate grid bends, and subtracting it leaves a statement
true in every chart at once: a freely falling body does not accelerate in the
geometry’s own sense.

The trade is the point. Newton needed a force reaching across empty space and
acting instantly. Einstein needs a metric and its first derivatives, and
gravity becomes a statement about which curves are straight.

### The expression

It is a system of four second-order ordinary differential equations, one per
coordinate, written as one tensor equation. $d^{2}x^{\mu}/d\tau^{2}$ is the
coordinate acceleration of a worldline parametrised by proper time. The second
term is quadratic in the four-velocity $dx^{\alpha}/d\tau$, with forty
independent coefficients in four dimensions: sixty-four components reduced by
symmetry in the lower index pair.

The equation holds for the Levi-Civita connection of the metric: torsion-free,
metric-compatible, fixed by $g_{\mu\nu}$ and its first derivatives. It applies
to timelike paths when $\tau$ is proper time, and to null paths when the
parameter is affine, since proper time does not advance along a light ray. No
mass appears anywhere. A dust grain and a photon obey the same equation.

### The meaning

A geodesic is what a straight line becomes when space is allowed to curve. On a
page the shortest path between two points is a segment; on a sphere it is an
arc of a great circle. The geodesic equation is the local form of that
statement: at each point the tangent is parallel-transported along itself, so
the path never turns relative to the geometry it inhabits.

The Christoffel term is a correction, not an influence. Coordinates are
arbitrary labels, and a curve that looks bent in one chart may look straight in
another. The term removes exactly the bending introduced by the chart. A
latitude circle at sixty degrees north is a good curve, but it is not a
straight one.

### The symbols

$x^{\mu}$ are the coordinates of an event, $\mu = 0,1,2,3$, with $0$ the time
index. $\tau$ is proper time, the reading of a clock carried along the path.
The Christoffel symbols come from the metric by

$$
\Gamma^{\mu}_{\alpha\beta}
= \frac{1}{2}g^{\mu\sigma}
\left(\partial_{\alpha}g_{\beta\sigma}
+ \partial_{\beta}g_{\alpha\sigma}
- \partial_{\sigma}g_{\alpha\beta}\right),
$$

where $g^{\mu\sigma}$ is the inverse metric and $\partial_{\alpha}$ means
differentiation with respect to $x^{\alpha}$. The indices $\alpha$ and $\beta$
are summed from $0$ to $3$, while $\mu$ is free. The signature is
$(-,+,+,+)$, so a timelike interval has $ds^{2}<0$. Along a null path,
$\lambda$ replaces $\tau$ as an affine parameter.

### The discovery

The equation was not new in 1915. Christoffel introduced the symbols in the
1860s, and the differential equations of geodesics belonged to Riemannian
geometry before general relativity existed. Einstein and Marcel Grossmann gave
those equations a physical reading in their 1913 collaboration: the metric
became the gravitational field, and the geodesic became the path of a freely
falling body.

Those attributions are unverified here. Einstein, Infeld and Hoffmann later
argued in 1938 that the equations of motion follow from the field equations for
sufficiently concentrated bodies, so that free fall need not be postulated at
all.

### The insight

The mechanism is a cancellation. Under a change of coordinates the second
derivative $d^{2}x^{\mu}/d\tau^{2}$ does not transform as a vector. It picks up
a term containing second derivatives of the old coordinates with respect to the
new ones, multiplied by the square of the four-velocity. The Christoffel
symbols transform with an inhomogeneous term of the same shape, and the two
cancel. What remains is a genuine vector, so a vanishing left side means the
same thing in every chart.

That cancellation is why the equation can exist, and it fixes the
interpretation: the Christoffel term is the residue of differentiating in
curved coordinates, not a physical push. A second fact completes the argument.
Contracting with the metric turns the equation into the Euler–Lagrange
equation of the length functional
$\int\sqrt{-g_{\mu\nu}dx^{\mu}dx^{\nu}}$, so the path of greatest proper time
between two events and the path of zero acceleration coincide.

### The demonstration

Take the unit sphere, $ds^{2}=d\theta^{2}+\sin^{2}\theta\,d\varphi^{2}$. The
non-zero symbols follow from a single differentiation:
$\Gamma^{\theta}_{\varphi\varphi} = -\frac{1}{2}\partial_{\theta}(\sin^{2}\theta) = -\sin\theta\cos\theta$,
and $\Gamma^{\varphi}_{\theta\varphi}=\cot\theta$. The $\theta$ equation is

$$
\frac{d^{2}\theta}{d\lambda^{2}}
- \sin\theta\cos\theta\left(\frac{d\varphi}{d\lambda}\right)^{2}=0.
$$

On the equator the coefficient $\sin\theta\cos\theta$ vanishes, so constant
$\theta$ with $\varphi=\omega\lambda$ satisfies the equation exactly: the
equator is a geodesic. At $\theta=60^{\circ}$ the coefficient is $0.4330$, so
fixed latitude requires $d^{2}\theta/d\lambda^{2}=0.4330\,\omega^{2}$, which is
not zero. With $\omega=1$ radian per unit $\lambda$ the residual is $0.433$ per
unit $\lambda^{2}$. The small circle is not a geodesic, and the Christoffel
term measures the push needed to keep it one.

For the second check, the Schwarzschild metric gives
$\Gamma^{r}_{tt}=(GM/r^{2})(1-r_{s}/r)$ in units with $c=1$. Slow motion has
$dt/d\tau\approx1$ and negligible $dr/d\tau$, so

$$
\frac{d^{2}r}{dt^{2}}=-\frac{GM}{r^{2}}.
$$

At the Earth’s surface the right side is $9.82\ \mathrm{m\,s^{-2}}$, the
measured acceleration of free fall. Applied instead to a null path grazing the
Sun, and integrating along the path, the same machinery gives a deflection of
$4GM/(bc^{2})=8.49\times10^{-6}$ radians, or $1.75$ arcseconds, for impact
parameter $b$ equal to the solar radius. That is the value the 1919 eclipse
expeditions reported, to their accuracy.

### The significance

Once the metric is the only gravitational field, this equation is the working
tool of every relativistic calculation involving motion. Ephemerides integrate
it for the planets. The Shapiro delay is the difference in coordinate time
along two null geodesics. The black-hole images published in 2019 and 2022 are
reconstructions of where such geodesics end. Each is a measurement rather than
a proof, but they agree with one equation across a wide range of field
strength.

Because no mass appears in it, the weak equivalence principle is built in: all
bodies fall on the same geodesics.

### The connections

**[210](#w210)** defines the spacetime interval, and the geodesic is the curve
that makes that interval stationary between two events. **[214](#w214)** states
the equivalence principle, which licenses the identification of free fall with
geodesic motion. **[216](#w216)** supplies the metric: the field equations fix
$g_{\mu\nu}$, and the Christoffel symbols are its first derivatives.

### The reflection

The equation does not say why a given mass distribution produces a given
metric. It says that once the metric is fixed, the trajectory is not a further
choice. Geometry determined by one equation and motion by another is the
architecture of general relativity in miniature, and it is what let the theory
be written down at all.
