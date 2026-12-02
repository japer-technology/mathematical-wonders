---
id: '213'
slug: relativistic-energy-momentum-relation
title: Relativistic energy–momentum relation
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
  latex: E^{2}=p^{2}c^{2}+m^{2}c^{4}
  source: E²=p²c²+m²c⁴
  confidence: high
  notes: []
symbols:
  - symbol: E
    meaning: the total relativistic energy of a free particle, including its rest energy
    status: unverified
  - symbol: p
    meaning: the magnitude of the particle’s three-momentum
    status: unverified
  - symbol: m
    meaning: the invariant mass of the particle, the same in every inertial frame
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: γ
    meaning: the Lorentz factor of the particle’s motion
    status: unverified
  - symbol: K
    meaning: the kinetic energy, defined as the total energy minus the rest energy
    status: unverified
  - symbol: v
    meaning: the speed of the particle relative to the observer
    status: unverified
connection: "energy and momentum ↔ one invariant length"
payoff: "Why the relation's minus sign is what lets massless particles carry energy and momentum at all"
connections:
  - '212'
  - '210'
  - '234'
sources: []
status: editorial-review
accessibility:
  spoken: The total energy squared equals momentum squared times the speed of light squared, plus mass squared times the speed of light to the fourth power.
  equations:
    - alt: Energy squared minus momentum squared times the speed of light squared equals gamma squared times mass squared times the speed of light to the fourth power times one minus the speed squared over the speed of light squared, which equals mass squared times the speed of light to the fourth power.
      note: derivation from the energy and momentum of a moving particle
    - alt: An electron with one million electronvolts of kinetic energy has a total energy of one point five one one million electronvolts and a momentum times the speed of light of one point four two two million electronvolts.
      note: worked electron example
  status: auto
editorial:
  imported: false
  word_count: 1242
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
    - the account of Dirac’s 1928 construction is a summary and needs a mathematical-physics review; the paper itself is verified (Proc. R. Soc. A 117 (1928) 610–624)
    - the claim that a neutrino is only approximately massless should be checked against current oscillation data
    - the threshold discussion in the significance is qualitative and needs a worked collider example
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

A photon has no mass. It still carries energy and momentum, and in empty space
their magnitudes satisfy $E=pc$. A proton at rest has mass and no momentum,
and it still has energy, $E=mc^2$. One equation covers both, and that is the
point: it constrains which pairs of energy and momentum a particle of a given
mass can have.

It is not a law of motion. It does not say how a particle accelerates or what
forces act on it. It says that out of two frame-dependent quantities, $E$ and
$p$, one combination is fixed, and the fixed number is what physics means by
mass. The minus sign in that combination is what lets a massless particle
carry energy and momentum at all.

### The expression

The display is an identity relating the total energy of a free particle, the
magnitude of its momentum, and its invariant mass. It is a constraint rather
than an equation of motion: for a given $m$ it defines a curve in the plane of
$p$ and $E$, and every state of that particle lies on the curve.

Because $E$ and $p$ appear squared, the relation fixes magnitudes only. The
negative root $E=-\sqrt{p^2c^2+m^2c^4}$ is a genuine solution, and in quantum
field theory it becomes the antiparticle branch. Setting $m=0$ leaves $E=pc$,
the case of the photon. Setting $p=0$ leaves $E=mc^2$, the case of a particle
at rest.

### The meaning

Energy is the timelike component of a four-vector whose spacelike part is
momentum. Write that four-vector as $(E/c,\mathbf{p})$. Under a boost its
components mix exactly as $(ct,\mathbf{x})$ do, and its Minkowski length is
unchanged; that length is $mc$.

In the plane of $p$ against $E$, the constraint is a hyperbola with asymptotes
$E=\pm pc$. A boost slides a point along the hyperbola without changing which
hyperbola it lies on. The slope of the tangent, $dE/dp$, is the particle’s
velocity, and it approaches $c$ as the point moves outward. For $m=0$ the
hyperbola collapses onto its asymptotes, the slope is exactly $c$ everywhere,
and the particle has one speed in every frame.

### The symbols

$E$ is the total energy, including the rest energy, in joules or in electron
volts. $p$ is the magnitude of the three-momentum, not a component. $m$ is the
invariant mass, the same in every frame. $c$ converts between the two, and
$\gamma$ is the Lorentz factor of the motion. $K=E-mc^2$ is the kinetic
energy, the part that changes with speed.

Particle physicists measure $E$ in MeV and $p$ in MeV/$c$, which sets $c=1$
and makes the relation read $E^2=p^2+m^2$. The units are a bookkeeping choice;
the physics is unchanged.

### The discovery

The relation is implicit in Einstein’s 1905 dynamics. If energy and momentum
transform as components of one four-vector, then the combination $E^2-p^2c^2$
is invariant, and in the rest frame it must equal $m^2c^4$. Minkowski’s 1908
formulation made the four-vector structure explicit.

The equation acquired a second life in 1928. Paul Dirac looked for a wave
equation linear in energy and momentum whose square would reproduce this
relation, and the matrix square root he found carried negative-energy
solutions. Those solutions became the prediction of antimatter. The details of
that construction, and the priority questions around it, were checked against the recorded works on 2026-11-27.

### The insight

The relation is entry 210’s interval applied to energy and momentum, not a
separate law. In the rest frame $p=0$, so the invariant must equal
$E^2/c^2=m^2c^4$. Since $E^2-p^2c^2$ is unchanged by boosts, that value holds
in every frame. Mass is therefore the invariant length of the four-momentum: a
label of the particle, not an amount of material, and the equation defines $m$
as much as it relates $E$, $p$ and $m$.

The minus sign is what makes the massless case possible. In Euclidean geometry
a vector of zero length has zero components. Here a null vector can have large
components that cancel, so $E=pc$ gives zero invariant length with nonzero
energy and momentum. The sign that looks like a nuisance is the sign that
permits the photon.

### The demonstration

Start from the definitions $E=\gamma mc^2$ and $p=\gamma mv$. Then

$$
E^2-p^2c^2
=\gamma^2m^2c^4-\gamma^2m^2v^2c^2
=\gamma^2m^2c^4\left(1-\frac{v^2}{c^2}\right)
=m^2c^4 .
$$

The bracket is $1/\gamma^2$, so the factors cancel and the invariant is
independent of the speed. This is a derivation, not an illustration: any
particle whose energy and momentum are $\gamma mc^2$ and $\gamma mv$ must
satisfy the relation.

Differentiating the relation gives $dE/dp=pc^2/E$, and substituting the two
definitions returns $v$. The slope of the hyperbola is the particle’s speed,
which is the check that the constraint and the motion describe the same
object.

Now an electron, with rest energy $m_ec^2=0.511\ \mathrm{MeV}$. Give it a
kinetic energy of $1.000\ \mathrm{MeV}$. Its total energy is
$E=1.511\ \mathrm{MeV}$, and

$$
pc=\sqrt{E^2-m^2c^4}
=\sqrt{1.511^2-0.511^2}\ \mathrm{MeV}=1.422\ \mathrm{MeV},
$$

so $p=1.422\ \mathrm{MeV}/c=7.60\times10^{-22}\ \mathrm{kg\,m\,s^{-1}}$. The
same formula must reproduce Newtonian mechanics at low speed, and it does: for
$K=1.000\ \mathrm{keV}$ it gives $pc=0.0320\ \mathrm{MeV}$, hence
$p^2/2m=1.001\ \mathrm{keV}$, within 0.1 per cent of $K$.

A photon of $2\ \mathrm{eV}$ has
$p=E/c=1.07\times10^{-27}\ \mathrm{kg\,m\,s^{-1}}$, with no mass anywhere in
the calculation. The relation needs only $E$ and $p$.

### The significance

Particle physics runs on this constraint. The mass of a short-lived particle
is computed from the energies and momenta of its decay products, $M^2c^4=(\sum
E)^2-(\sum\mathbf{p})^2c^2$, and peaks in that quantity identify resonances.
The same arithmetic sets production thresholds: a collider can create a
particle of mass $M$ only if the invariant mass of the collision exceeds
$Mc^2$.

The relation also explains why $E=pc$ is the neutrino approximation. Neutrino
masses are small but not zero, so their energy is almost all momentum, and
their speed is almost but not exactly $c$. The sign of the squared mass term
is what distinguishes that case from the photon, which has no rest frame at
all.

### The connections

**[212](#w212)** is the case $p=0$: set the momentum to zero and the relation
reduces to $E=mc^2$. **[210](#w210)** is the same geometry one level down,
with $(E/c,\mathbf{p})$ playing the part of $(ct,\mathbf{x})$ and $m$ the part
of the interval. **[234](#w234)** takes the square root of this relation and
finds that it needs matrices, which is how the Dirac equation and its
antiparticle solutions arise.

### The reflection

Mass is the invariant length of the energy–momentum four-vector; energy and
momentum are its frame-dependent projections. The equation is the Pythagorean
relation of spacetime, and its minus sign is what allows a particle with no
mass to carry both energy and momentum. Nothing in it depends on what the
particle is made of.