---
id: '193'
slug: newton-second-law
title: Newton’s second law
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
  latex: F=ma
  source: F=ma
  confidence: medium
  notes:
    - 'left in math mode as variables: ma'
symbols:
  - symbol: F
    meaning: the net force on the body, the vector sum of every force acting on it, measured in newtons
    status: unverified
  - symbol: m
    meaning: the inertial mass of the body in kilograms, the quantity that resists acceleration
    status: unverified
  - symbol: a
    meaning: the acceleration of the body in metres per second squared, a vector with magnitude and direction
    status: unverified
  - symbol: t
    meaning: time in seconds, the independent variable against which the motion is differentiated
    status: unverified
  - symbol: p
    meaning: the momentum of the body, mass times velocity, whose rate of change equals the net force
    status: unverified
  - symbol: g
    meaning: the local gravitational field strength, about 9.81 metres per second squared near the Earth’s surface
    status: unverified
  - symbol: T
    meaning: the tension in the string of the pulley example, in newtons
    status: unverified
connection: "a net force on a body ↔ the acceleration it produces"
payoff: "How a force law plus Newton's second law becomes a differential equation whose solution is the entire future path"
connections:
  - '194'
  - '197'
  - '200'
sources: []
status: editorial-review
accessibility:
  spoken: The net force on a body equals that body’s mass multiplied by the acceleration the force produces.
  equations:
    - alt: m one times g minus T equals m one times a, and T minus m two times g equals m two times a.
      note: the two-body force balance in the pulley example
    - alt: a equals m one minus m two times g divided by m one plus m two, which is one point nine six metres per second squared, and T equals two times m one times m two times g divided by m one plus m two, which is twenty three point five newtons.
      note: solution of the pulley example
  status: auto
editorial:
  imported: false
  word_count: 1209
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
    - the attribution of the algebraic form to Euler’s Mechanica of 1736 needs a check against the original text; the recorded euler1736 key is Euler’s number-theory memoir, not the Mechanica, and the Mechanica (Euler Archive E015, St Petersburg 1736) is in the bibliography (added 2026-11-27)
    - the paraphrase of Newton’s second law should be compared with the 1687 Latin and a published translation before publication
    - Mach’s critique is verified as Die Mechanik in ihrer Entwickelung (Brockhaus, 1883) but the work is in the bibliography (added 2026-11-27)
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

One line connects the push of a hand to the fall of a planet. Put the force on
the left, the product of mass and acceleration on the right, and the same
arithmetic covers a braking car, a football and a satellite. The equation does
not know what body it is applied to, and that indifference is the point.

The line is not quite what it appears to be. Read one way it defines what
mechanics means by force; read another it makes a claim that can fail. Near
the speed of light, in a rotating frame, or while a rocket burns fuel, the
three-symbol version needs qualification.

### The expression

The displayed line is a law of motion, not an identity. It applies to a
particular body when three conditions hold: the frame is inertial, the mass is
constant, and $F$ is the vector sum of the forces on that body.

Written out, it is a vector equation in scalar clothing. Force and
acceleration point the same way; mass is the positive number that scales one
into the other. The more general statement is that force equals the rate of
change of momentum, $F=dp/dt$, and the displayed form is the case of constant
mass. A rocket changes mass as it burns, and the short form applied to it
without care gives the wrong acceleration.

### The meaning

Mass is an exchange rate between force and acceleration. Double the net force
on a given body and its acceleration doubles; double the mass and, at the same
force, the acceleration halves. That is the whole content, and it says little
about mechanisms. The equation does not say where forces come from. It says
that whatever they are, they add as vectors and produce acceleration in
proportion.

The deeper consequence is determinism at the level of the instant.
Acceleration is the second derivative of position, so the law is a
second-order differential equation. Position and velocity at one moment, with
a rule for the forces, fix the whole future path.

### The symbols

$F$ is the net force in newtons, where one newton is one kilogram metre per
second squared. $m$ is the inertial mass in kilograms, the quantity that
resists acceleration rather than the weight, which is itself a force. $a$ is
the acceleration in metres per second squared, a vector carrying both
magnitude and direction. $t$ is time in seconds, and $p=mv$ is momentum, so
that $F=dp/dt$ reads as the rate of change of momentum. $g$ is the local field
strength, 9.81 m s$^{-2}$ near the Earth’s surface, and $T$ is the tension in
the pulley example.

### The discovery

Newton published the second law in the Principia of 1687, as the middle one of
three laws of motion. His wording is a proportionality rather than an
equation: the change of motion — his term for mass times velocity — is
proportional to the impressed force and lies along the line of that force. The
compact algebraic form is usually credited to Leonhard Euler’s Mechanica of
1736. That attribution, and the exact relation between Newton’s phrasing and
the modern equation, need source records before this paragraph can be treated
as final.

The law’s status was disputed for two centuries. Ernst Mach argued that the
equation defines force rather than discovering anything about nature, since
any observed motion can be fitted by defining a suitable force. The modern
answer is that the law is empirical when combined with claims about which
forces exist.

### The insight

The idea that makes the rest work is that a force law plus the second law is a
differential equation, and the equation, not the force, is what gets solved.
Gravitation supplies a force depending on position; substituting it gives a
second-order equation for the orbit. Every later branch inherits the pattern:
write the interactions, apply the law, solve.

A second consequence hides in the same line. In free fall the only force is
weight, and weight is proportional to mass. The mass cancels, so all bodies
fall with the same acceleration, a fact Newton checked with pendulums of
different materials. The cancellation looks like an accident of two formulas.
Einstein treated it as a clue, and it became the equivalence principle.

### The demonstration

Take two masses hanging from an ideal pulley, $3.0$ kg on one side and $2.0$
kg on the other, with a light inextensible string and $g=9.81$ m s$^{-2}$.
Apply the law to each body separately. With $T$ the tension and $a$ the common
magnitude of acceleration,

$$
m_1g-T=m_1a,\qquad T-m_2g=m_2a.
$$

Adding the two equations eliminates the tension and leaves

$$
a=\frac{(m_1-m_2)g}{m_1+m_2}=1.962\ \text{m s}^{-2},\qquad
T=\frac{2m_1m_2g}{m_1+m_2}=23.54\ \text{N}.
$$

Each body’s equation holds. For the heavier mass, $m_1g-T=29.43-23.54=5.89$ N,
and $m_1a=3.0\times1.962=5.89$ N. For the lighter, $T-m_2g=23.54-19.62=3.92$
N, and $m_2a=2.0\times1.962=3.92$ N.

The tension is 23.54 N, below the 29.43 N weight of the heavier mass, so that
body accelerates downward. It is above the 19.62 N weight of the lighter mass,
so that body accelerates upward. Neither falls freely, and the heavier one
does not simply win. The single equation had to be applied twice, with the
constraint of one string linking the two accelerations. That is how the law is
used in practice: a system of equations, not a formula for one unknown.

### The significance

With a force law in hand, the second law turns astronomy into calculation.
Newton used it with his law of gravitation to derive Kepler’s elliptical
orbits and period relation. Engineering inherits the same equation: a brake, a
bridge bearing or a rocket trajectory is designed by calculating forces and
the accelerations they produce.

The law also marks its own limit. Electromagnetism predicts a fixed speed for
light, and the second law is not invariant under the frames that keep it
fixed. Resolving the conflict produced special relativity, in which the
momentum form survives and the acceleration form does not.

### The connections

**[194](#w194)** supplies the force that this law turns into motion; the two
together yield closed orbits, and neither alone predicts them.
**[197](#w197)** is what the second law becomes for a collection of bodies:
summed over a system, the internal forces cancel in pairs and the total
momentum responds only to an external force. **[200](#w200)** recovers the
same content from an action principle, where the force is replaced by the
derivative of a potential and the equation of motion falls out of a
variational condition.

### The reflection

What the equation asserts is narrower than its reputation. It says that
acceleration is proportional to net force at every instant, with a constant of
proportionality belonging to the body. Because that same constant appears in
the weight, free fall is universal. The law is therefore less a claim that
forces cause motion than a statement about the currency in which motion is
priced, and the exchange rate is the same for every body.
