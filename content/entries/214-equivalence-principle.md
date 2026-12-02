---
id: '214'
slug: equivalence-principle
title: Equivalence principle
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
  latex: 'm_i=m_g'
  source: locally, uniform acceleration ≈ uniform gravity
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: a
    meaning: the acceleration of a reference frame, as felt by an observer inside it
    status: unverified
  - symbol: g
    meaning: the local strength of the gravitational field, about 9.81 metres per second squared at the Earth’s surface
    status: unverified
  - symbol: h
    meaning: the height difference between the emission and reception of a photon in the redshift argument
    status: unverified
  - symbol: ν, Δν
    meaning: the frequency of a photon and the change in that frequency between emission and reception
    status: unverified
  - symbol: Φ
    meaning: the gravitational potential, with a difference ΔΦ equal to gh in a uniform field
    status: unverified
  - symbol: Γ
    meaning: the connection coefficients, which can be set to zero at a point by a suitable choice of coordinates
    status: unverified
  - symbol: R
    meaning: the curvature tensor, which no change of coordinates can remove
    status: unverified
  - symbol: mi, mg
    meaning: the inertial and gravitational masses of a body, whose equality is the weak form of the principle
    status: unverified
connection: "acceleration ↔ gravity, locally"
payoff: "What survives the identification of gravity with acceleration: only tidal variation, which becomes curvature"
connections:
  - '215'
  - '218'
  - '216'
sources: []
status: editorial-review
accessibility:
  spoken: Locally, a uniform acceleration is indistinguishable from a uniform gravitational field, so no experiment confined to a small laboratory can tell the two apart.
  equations:
    - alt: The fractional change in frequency equals minus gravity times height divided by the speed of light squared, which equals minus the change in gravitational potential divided by the speed of light squared.
      note: gravitational redshift derived from the equivalence principle
    - alt: The deflection predicted by the equivalence principle alone is twice the gravitational constant times the solar mass divided by the solar radius times the speed of light squared, which is zero point eight eight arcseconds; the full theory gives one point seven five arcseconds.
      note: light bending, principle versus full theory
  status: auto
editorial:
  imported: false
  word_count: 1151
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
    - the historical discussion of Galileo and Eötvös needs primary and secondary sources before it can be trusted
    - the statement distinguishes the weak and strong forms only briefly and needs a review for the precise formulations
    - the light-deflection calculation is a heuristic order-of-magnitude argument and should be replaced or backed by a derivation
    - the Einstein 1911 light-deflection paper, the Pound-Rebka 1960 measurement and the Eötvös 1890 and 1922 papers are missing from research/references.bib (proposed in the claim-check report); claims c3-c6 stay basis-unverified until they are added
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

Inside a freely falling lift, a released pen hangs where it was released.
Gravity has not been switched off; the floor is falling at the same rate as
the pen. Reverse the experiment: a lift accelerating in deep space, far from
any mass, feels exactly like a gravitational field to anyone inside, for as
long as the field is uniform.

That equivalence is the seed of general relativity. It is also a statement
about a small region rather than a global one, and the qualification is where
the physics lives.

### The expression

There is no equation, because the proposition is qualitative. It says that a
uniform acceleration and a uniform gravitational field are locally
indistinguishable: any experiment confined to a small enough laboratory, and
using any physics other than gravity, gives the same result in both.

Three qualifications matter. Local means the laboratory is small enough that
the field does not vary appreciably across it. Uniform means a real field is
never uniform, and the variation is exactly what the principle cannot remove.
Non-gravitational means it covers rulers, clocks, atoms and light, not a
gravimeter, which would register the field directly.

The mathematical form is a statement about coordinates. Around any event there
are coordinates in which the connection coefficients $\Gamma$ vanish at that
event, so freely falling particles move in straight lines to first order. No
coordinate change can also make the curvature $R$ vanish there, because
curvature is a tensor.

### The meaning

Gravity stops being a force. A force produces an acceleration proportional to
a charge divided by a mass; gravity produces an acceleration independent of
mass, so the mass cancels and no local experiment can tell a field from a
frame. The natural state of a body is free fall; the ground is what
accelerates.

The lift also shows why the principle cannot be global. Two pens released side
by side in a real gravitational field drift towards one another, because the
field points towards the centre of the Earth; in an accelerating lift they
stay parallel. That relative acceleration, the tidal field, is the part of
gravity no choice of frame removes, and it is what general relativity encodes
as curvature.

### The symbols

For a statement entry the symbols belong to the arguments, not to one formula.
$a$ is a frame’s acceleration, $g$ the local field strength, about
$9.81\ \mathrm{m\,s^{-2}}$ at the Earth’s surface, and $h$ a height difference.
$\nu$ is a frequency and $\Delta\nu$ its change; $\Phi$ is a gravitational
potential, with $\Delta\Phi=gh$ in a uniform field. $\Gamma$ and $R$ are the
connection and the curvature, the two objects that separate what coordinates
can remove from what they cannot. $m_i$ and $m_g$ are the inertial and
gravitational masses whose equality underlies the whole argument.

### The discovery

The story that Galileo dropped weights from the Leaning Tower has thin
documentation, and the claim it illustrates is better supported by later
experiment. Loránd Eötvös and his collaborators used a torsion balance in the
early twentieth century to compare gravitational and inertial mass for
different materials, and found no difference at the precision available.

Einstein reported that the thought of a freely falling observer came to him in
1907. He used the principle in 1911 to argue that light must fall and that
clocks at different heights must run at different rates, and the full theory
followed in 1915. These attributions were checked against the recorded works on 2026-11-27; what could not be sourced is recorded in the gaps.

### The insight

The mechanism is the cancellation of mass. Newtonian gravity gives an
acceleration $GM/r^2$ for every body, because the force is proportional to
gravitational mass and the response to inertial mass; when the two are equal,
the body’s composition disappears from the trajectory. That cancellation lets
gravity be rewritten as geometry. If every body follows the same path through
a region, the path can be attributed to the region rather than to the bodies.

The second half of the insight is that the geometry must be curved. A single
freely falling frame removes gravity at one point, but neighbouring frames
disagree about the removal, and the disagreement is tidal. Curvature measures
that disagreement, and the field equations are equations for it.

### The demonstration

Take the lift seriously. A photon of frequency $\nu$ is emitted at the floor
and received at height $h$. In the freely falling frame the photon travels in
a straight line at $c$ while the receiver accelerates upward at $g$. The
flight takes $t\approx h/c$, so at reception the receiver moves at $v=gt=gh/c$
away from the point of emission. The Doppler shift for a receding receiver is
$\Delta\nu/\nu=-v/c$, hence

$$
\frac{\Delta\nu}{\nu}=-\frac{gh}{c^2}=-\frac{\Delta\Phi}{c^2}.
$$

For the $22.5\ \mathrm{m}$ tower used in the Pound–Rebka experiment,
$g=9.81\ \mathrm{m\,s^{-2}}$ gives $\Delta\nu/\nu=2.46\times10^{-15}$. At the
$14.4\ \mathrm{keV}$ gamma-ray line of iron-57 that is a shift of
$3.5\times10^{-11}\ \mathrm{eV}$, or $8.5\ \mathrm{kHz}$: small, and measured.

The same principle predicts the bending of light by the Sun, but only half of
it. A photon passing at distance $R$ falls for a time of order $R/c$ and
acquires a transverse velocity of order $(GM/R^2)(R/c)=GM/(Rc)$; the
deflection is twice that,

$$
\Delta\theta=\frac{2GM}{Rc^2}=0.88\ \text{arcseconds},
$$

whereas the full theory gives $4GM/(Rc^2)=1.75$ arcseconds, because spatial
curvature contributes as much as the time effect. The eclipse measurements of
1919 were consistent with the larger value. The principle fixes the form of
the effect, not its size: a metric theory can satisfy it and still differ by a
factor of two.

### The significance

The principle does not determine the field equations. Many metric theories of
gravity satisfy it, and what singles out general relativity is the particular
relation between curvature and energy–momentum. Tests of the principle
therefore constrain a whole class of theories, not one.

Its practical reach includes satellite navigation, where clocks at altitude
run fast by roughly $45\ \mu\mathrm{s}$ a day relative to the ground, and
gravimetry, where the local value of $g$ reads the density beneath it. Both
are applications of the same identification of gravity with a metric. Torsion
balance and satellite tests have confirmed the equality of the two masses to
about one part in $10^{15}$.

### The connections

**[215](#w215)** turns the principle into a differential equation: free fall
is motion along a geodesic, and the principle is the statement that such
frames exist at every event. **[218](#w218)** is the redshift consequence
worked out in the demonstration, applied to a clock held at fixed height.
**[216](#w216)** describes the curvature that survives every change of frame,
which is the part of gravity the principle cannot remove.

### The reflection

The principle’s content is a negative statement with a positive consequence.
No local experiment can detect a uniform gravitational field, so gravity is
not a field in the manner of electromagnetism but the shape of the arena. What
survives the choice of frame is curvature, and curvature is what the theory is
about.