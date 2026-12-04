---
id: '206'
slug: lorentz-force
title: Lorentz force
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
  latex: 'F=q(E+v\times B)'
  source: F=q(E+v×B)
  confidence: high
  notes: []
symbols:
- symbol: F
  meaning: the force on the charge, in newtons
  status: unverified
- symbol: q
  meaning: the charge, in coulombs, counted with sign
  status: unverified
- symbol: E
  meaning: the electric field at the position of the charge, in volts per metre
  status: unverified
- symbol: v
  meaning: the velocity of the charge, in metres per second
  status: unverified
- symbol: B
  meaning: the magnetic field at the position of the charge, in tesla
  status: unverified
- symbol: ×
  meaning: the vector cross product, whose result is perpendicular to both factors
  status: unverified
- symbol: m
  meaning: the mass of the charged particle, in kilograms
  status: unverified
- symbol: r
  meaning: the radius of the circular orbit in a uniform magnetic field, in metres
  status: unverified
- symbol: T
  meaning: the period of that circular orbit, in seconds
  status: unverified
connection: "electric and magnetic fields ↔ the trajectory of a charged particle"
payoff: "How a force that does no work still fixes every charged-particle path, bending without changing speed"
connections:
- '193'
- '196'
- '203'
sources: []
status: editorial-review
accessibility:
  spoken: The force on a charge equals the charge multiplied by the electric field plus the cross product of its velocity with the magnetic field.
  equations:
  - alt: The magnitude of the magnetic force, q v B, equals m v squared divided by r, so the radius r equals m v divided by q B; for a proton at one million metres per second in one tesla this is one point zero four times ten to the minus two metres.
    note: circular motion in a uniform magnetic field, with the worked value
  - alt: The period equals two pi m divided by q B, which is six point five six times ten to the minus eight seconds.
    note: cyclotron period for the same proton
  equations:
    - alt: "The radius calculation: q v B equals m v squared over r, so r equals m v over q B, which with the proton numbers is one point zero four times ten to the minus two metres."
    - alt: "The period calculation: T equals two pi m over q B, which with the proton numbers is six point five six times ten to the minus eight seconds."
  status: auto
editorial:
  imported: false
  word_count: 1024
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
  - the attribution of the force law to Lorentz rather than to Heaviside or others needs primary-source checking
  - the statement that the force follows from a Lagrangian is given without deriving the Euler–Lagrange equations
  - relativistic corrections to the circular motion are mentioned but not calculated
  - the Coulomb 1785 memoir and a standard electrodynamics textbook are missing from research/references.bib (proposed in the claim-check report); claims c2-c6 and the Coulomb attribution stay basis-unverified until then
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

A magnetic field cannot speed a charge up or slow it down. The force it exerts is
always perpendicular to the velocity, so it does no work, and the kinetic energy
of the particle never changes. Yet that same force can hold a proton in a circle
for hours, wind an electron beam into a storage ring, and turn the armature of a
motor.

A force that changes nothing about the energy and everything about the direction
is a strange object. It is also the reason electric and magnetic fields can be
distinguished in the first place: one does work on a charge, the other only turns
it.

### The expression

The display is a force law. It defines the force on a point charge in terms of
the fields at the charge’s position, and it is not derived from Maxwell’s
equations; it is a separate postulate, needed to say how fields act on matter.

The bracket has two terms. The electric part $qE$ is parallel to the field and
does work as the charge moves. The magnetic part $q(v\times B)$ is perpendicular
to both the velocity and the field, and its magnitude is $|q|vB\sin\theta$, where
$\theta$ is the angle between $v$ and $B$. The force is assumed to act on a point
charge, with the fields evaluated at its position; radiation reaction, the small
force exerted by the charge’s own emitted field, is left out.

### The meaning

Two fields, two jobs. The electric field pushes a charge along the field line and
changes its speed. The magnetic field pushes sideways, at right angles to the
motion, and changes only the direction. In a uniform magnetic field the result is
a circle, or a helix if the velocity has a component along the field; an electric
field with a component along the same direction accelerates the particle along
the axis while the magnetic field winds the motion around it.

### The symbols

$F$ is the force in newtons, $q$ the charge in coulombs with its sign, $E$ the
electric field in volts per metre, $v$ the velocity in metres per second and $B$
the magnetic field in tesla. The symbol $\times$ is the vector cross product, not
ordinary multiplication: it produces a vector perpendicular to both factors.

In the circular-orbit calculation, $m$ is the particle’s mass, $r$ the orbit
radius in metres and $T$ the period in seconds.

### The discovery

The force law carries Lorentz’s name because it emerged from his electron theory
of the 1890s, in which matter was supposed to contain charged particles whose
motion through the ether produced electromagnetic effects. The magnetic term had
appeared earlier in the work of Heaviside and others, and the electric term is
implicit in Coulomb’s law.

The modern reading is cleaner than the history. The force follows from a
Lagrangian in which the potentials appear as $qA\cdot v-q\phi$, with $A$ the
vector potential and $\phi$ the scalar potential; varying that Lagrangian gives
the two terms above. How the law came to be named, and what exactly Lorentz
added, needs the primary sources; this entry does not yet cite them.

### The insight

The cross product is the whole mechanism. Since $v\times B$ is perpendicular to
$v$, the magnetic force has no component along the direction of motion, so its
power $F\cdot v$ is zero and the speed is constant. The force acts as a
constraint that bends the path without changing how fast the particle travels.

That constraint has a stiffness proportional to the field. For motion
perpendicular to a uniform $B$, the magnetic force supplies exactly the
centripetal force, so $|q|vB=mv^2/r$. The radius grows with speed and shrinks
with field strength, and the period $2\pi m/(|q|B)$ does not contain the speed at
all. A particle that gains energy and moves faster travels a larger circle in the
same time, which is the principle of the cyclotron.

### The demonstration

A proton of mass $m=1.673\times10^{-27}$ kg and charge
$q=1.602\times10^{-19}$ C moves at $v=1.0\times10^{6}$ m/s perpendicular to a
uniform field $B=1.00$ T. The magnetic force provides the centripetal force:

$$
|q|vB=\frac{mv^2}{r}
\quad\Longrightarrow\quad
r=\frac{mv}{|q|B}
=\frac{(1.673\times10^{-27})(1.0\times10^{6})}{(1.602\times10^{-19})(1.00)}
=1.04\times10^{-2}\ \text{m}.
$$

The orbit radius is about a centimetre. The period is independent of $v$:

$$
T=\frac{2\pi m}{|q|B}
=\frac{2\pi(1.673\times10^{-27})}{(1.602\times10^{-19})(1.00)}
=6.56\times10^{-8}\ \text{s},
$$

a frequency of $15.2$ MHz. That frequency is the cyclotron frequency, and it is
the reason a fixed-frequency accelerating cavity can keep pushing the same bunch
of protons turn after turn, provided relativistic mass increase is small enough
to be neglected.

The work done by the magnetic force is zero at every instant, since
$F\cdot v=q(v\times B)\cdot v=0$. A velocity selector uses both terms. With
$E=2.0\times10^{4}$ V/m perpendicular to $B=0.050$ T, a charge of either sign
feels zero net force when $|q|E=|q|vB$, that is at $v=E/B=4.0\times10^{5}$ m/s.
Slower and faster particles are deflected away, so the device passes a chosen
speed. Sent into a region with the same field and no electric field, such a
proton circles with radius $mv/(|q|B)=8.4$ cm.

### The significance

The mass spectrometer separates ions by the radius of their circular path, which
depends on mass-to-charge ratio. The cyclotron and the synchrotron hold particles
in rings by the same force, with magnetic fields strong enough to bend beams of
very high momentum. The magnetron in a microwave oven uses the force to make
electrons spiral in a cavity. The Hall effect, auroral particles spiralling along
the Earth’s field, and the magnetic confinement of plasma in a tokamak all belong
to the same equation.

The law also marks a boundary in mechanics. A velocity-dependent force cannot be
written as minus the gradient of a scalar potential energy, so the usual
energy methods need adjusting: the magnetic field enters through the vector
potential, and the momentum conjugate to position is $mv+qA$, not $mv$.

### The connections

**[193](#w193)** supplies the framework: this force is the $F$ in $F=dp/dt$, and
the circular orbit is Newton’s second law with a centripetal acceleration.
**[196](#w196)** is conservation of energy, which explains why the magnetic term
can do no work while the electric term can. **[203](#w203)** gives the fields
that appear in the brackets: the force law says how matter responds to fields
whose own behaviour Maxwell’s equations prescribe.

### The reflection

A force that does no work is not a weak force. It fixes the shape of every
charged-particle trajectory in a magnetic field, from the spiral of an auroral
electron to the ring of a collider, while leaving the speed untouched. The energy
of the particle is set elsewhere; the field decides only where it goes.
