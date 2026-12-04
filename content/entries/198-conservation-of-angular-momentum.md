---
id: '198'
slug: conservation-of-angular-momentum
title: Conservation of angular momentum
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
  latex: '\frac{dL}{dt}=0'
  source: L = constant
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: L
    meaning: the total angular momentum of the system about a chosen point, a vector in kilogram metre squared per second
    status: unverified
  - symbol: r
    meaning: the position vector from the chosen reference point to the particle or body
    status: unverified
  - symbol: p
    meaning: the linear momentum of the particle, mass times velocity
    status: unverified
  - symbol: τ
    meaning: the torque, the moment of the force about the chosen point
    status: unverified
  - symbol: I
    meaning: the moment of inertia about the axis of rotation, in kilogram metre squared
    status: unverified
  - symbol: ω
    meaning: the angular velocity about that axis, in radians per second
    status: unverified
  - symbol: m
    meaning: the mass of a particle or body, in kilograms
    status: unverified
  - symbol: h
    meaning: the specific angular momentum, angular momentum per unit mass, equal to twice the area swept per unit time
    status: unverified
connection: "a skater drawing in her arms ↔ a planet sweeping equal areas"
payoff: "Why one conserved vector fixes both how fast a body spins and the direction its axis must keep, from shape changes alone"
connections:
  - '197'
  - '195'
  - '202'
sources: []
status: editorial-review
accessibility:
  spoken: The total angular momentum of an isolated system, measured about a fixed point, does not change with time.
  equations:
    - alt: L equals I one times omega one, which is four point zero times two point zero, which is eight point zero kilogram metre squared per second.
      note: angular momentum of the skater before drawing in her arms
    - alt: I two times omega two equals one point six times omega two, which equals eight point zero, so omega two is five point zero radians per second.
      note: conservation of angular momentum after the moment of inertia changes
    - alt: The area swept per unit time equals h over two, which is two point two three times ten to the fifteenth square metres per second.
      note: Kepler’s equal-area law as angular momentum conservation
  status: auto
editorial:
  imported: false
  word_count: 1107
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
    - the attribution of the vector formulation to eighteenth-century rigid-body mechanics awaits a check against the primary texts; Euler’s Theoria motus corporum solidorum (1765) is not in the bibliography
    - the claim that internal torques cancel needs a careful statement of the strong form of Newton’s third law, which the entry currently assumes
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

A skater draws her arms in and spins faster. Nothing pushed her and nothing
touched her, yet her rotation rate rose from two radians per second to five.
What changed was the arrangement of her mass around the axis. The quantity
that stayed fixed while everything else changed is angular momentum.

One conserved vector does both jobs. It fixes how fast a body turns as its
shape changes, and it fixes the direction its axis must keep: a gyroscope
points at a star, the planets stay in nearly one plane, and a falling cat
lands on its feet with nothing to push
against. The statement is one line long; the difficulty is in believing it.

### The expression

Read as a sentence rather than an equation, the imported line says that for an
isolated system, measured about a fixed point, the total angular momentum does
not change with time. It quantifies over a system, a reference point and all
later times. It defines no quantity and has no solution.

Its content is conditional. If the net external torque about the chosen point
is zero, the angular momentum about that point is constant. That implication
is a theorem of Newtonian mechanics, resting on the third law applied to
internal forces, and it holds in any theory whose action is rotationally
invariant. It is not a theorem of pure mathematics. It is a physical law,
tested by whether the systems it describes behave this way.

### The meaning

Angular momentum measures quantity of rotation. For one particle it is mass
times speed times the perpendicular distance from the reference point; for a
rigid body about a fixed axis it is $I\omega$. The moment of inertia is not a
property of the body alone: it depends on the axis and on how far the mass
lies from it. That is exactly why the skater can change her rotation rate. She
changes $I$, and $L$ holds.

Because $L$ is a vector, conservation has three components. It fixes an axis
as well as a magnitude, which is why a gyroscope resists tipping: tipping
would turn $L$, and turning $L$ requires a torque. It also means the
proposition must name its reference point: the vectors about the Earth and
about the Sun differ.

### The symbols

$L$ is the total angular momentum about the chosen point, in kilogram metre
squared per second. $r$ is the position vector from that point, $p=mv$ the
linear momentum, and $\mathbf{r}\times\mathbf{p}$ is perpendicular to both.
$\tau$ is the torque about the same point, the moment of the force. For a
rigid body about a fixed axis, $I$ is the moment of inertia and $\omega$ the
angular velocity, with $L=I\omega$. The specific angular momentum $h=L/m$
appears when only the geometry matters.

### The discovery

The result is older than its name. Newton’s Principia proves, as the first
proposition of Book I, that a body moving under a force directed at a fixed
point sweeps out equal areas in equal times: the conservation law in geometric
dress, stated before there was a symbol for it. The vector form arrived with
the eighteenth-century treatment of rigid bodies.

The explanation arrived much later. Noether’s theorem of 1918 showed that
rotational invariance of the action yields a conserved angular momentum. An
account that dates the discovery to a single paper is therefore misleading:
the law was used, geometrically and then algebraically, for a century before
anyone could say why it had to hold.

### The insight

The mechanism is a missing lever arm. Take torques about the origin, so that
$\tau=\mathbf{r}\times\mathbf{F}$. For a force directed along the radius, $F$
is parallel to $r$, the cross product vanishes, and the torque is zero. A
central force cannot tell one direction from another: it pushes along the line
joining the bodies, and a line through the reference point cannot turn
anything about it.

The same fact appears in the Lagrangian language as a cyclic coordinate. If
the potential depends only on $r$, the angle does not appear in the
Lagrangian, and the momentum conjugate to the angle is conserved. That
momentum is the angular momentum, and conservation becomes the statement that
the law does not privilege one direction in space.

### The demonstration

With no external torque, $I\omega$ is fixed. Take the skater’s moment of
inertia about the vertical axis as $4.0$ kg m$^{2}$ at an angular velocity of
$2.0$ rad s$^{-1}$:

$$
L=I_1\omega_1=4.0\times2.0=8.0\ \text{kg m}^{2}\ \text{s}^{-1}.
$$

Drawing her arms in reduces the moment of inertia to $1.6$ kg m$^{2}$, so

$$
I_2\omega_2=1.6\,\omega_2=8.0
\quad\Longrightarrow\quad
\omega_2=5.0\ \text{rad s}^{-1}.
$$

The rotation rate rises by the factor by which the moment of inertia fell.
Angular momentum is conserved; kinetic energy is not. Rotational energy
$\tfrac12I\omega^{2}$ goes from $8.0$ J to $20.0$ J, an increase of $12$ J,
supplied by the muscles as they pull the arms inward against the outward
tendency of the rotating mass. The conservation law constrains the
redistribution, not the energy budget.

The orbital version is the same arithmetic. For a body of mass $m$ in a
central field, the area swept per unit time is
$\tfrac12|\mathbf{r}\times\mathbf{v}|$, that is $|\mathbf{L}|/(2m)$. For the
Earth, $r=1.496\times10^{11}$ m and $v=2.978\times10^{4}$ m s$^{-1}$ give
$h=4.455\times10^{15}$ m$^{2}$ s$^{-1}$ and

$$
\frac{dA}{dt}=\frac{h}{2}=2.23\times10^{15}\ \text{m}^{2}\ \text{s}^{-1},
$$

which over a sidereal year accumulates to $7.03\times10^{22}$ m$^{2}$, equal
to $\pi r^{2}$ to the accuracy of the figures used.

### The significance

Kepler’s second law is this proposition in astronomical form, and it holds for
any central force, not only the inverse square. Gyroscopes exploit the vector
character: a spinning rotor keeps its axis because turning the axis needs a
torque. A cloud collapsing under its own gravity conserves its angular
momentum, so it flattens into a disk, which is why planetary systems and
accretion disks are flat.

The law also constrains bodies that are not rigid. A falling cat has zero
angular momentum about its centre of mass, yet lands on its feet by changing
shape in sequence, turning its front and rear halves against each other.
Nothing external supplied the rotation; the zero total was redistributed.

### The connections

**[197](#w197)** is the same theorem for translations: momentum is conserved
when the laws do not depend on where the system is, angular momentum when they
do not depend on its orientation. **[195](#w195)** is the orbital consequence,
since the equal-area law is constant angular momentum written geometrically.
**[202](#w202)** supplies the general argument: continuous rotational symmetry
of an action produces exactly this conserved quantity, and the same machinery
produces energy and linear momentum from the other symmetries.

### The reflection

The law does not make rotation free, and it does not conserve energy. It says
that in an isolated system the total quantity of rotation is fixed, so a
change of shape that alters the moment of inertia must show up as a change of
spin rate, and a change of axis requires an external torque. The skater pays
for her extra energy in muscle, and the books balance only when that payment
is counted.
