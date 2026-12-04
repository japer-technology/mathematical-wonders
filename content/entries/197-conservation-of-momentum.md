---
id: '197'
slug: conservation-of-momentum
title: Conservation of momentum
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
  kind: mixed
  latex: \sum p = \text{constant}
  source: Σp = constant
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
- symbol: p
  meaning: the momentum of one body, mass times velocity, in kilogram metres per second
  status: unverified
- symbol: m
  meaning: the mass of a body in kilograms
  status: unverified
- symbol: v
  meaning: the velocity of a body in metres per second
  status: unverified
- symbol: Σ
  meaning: the sum over every body in the system
  status: unverified
- symbol: i
  meaning: the index labelling a body in the sum
  status: unverified
- symbol: P
  meaning: the total momentum of the system
  status: unverified
- symbol: M
  meaning: the total mass of the system in kilograms
  status: unverified
- symbol: V_cm
  meaning: the velocity of the centre of mass
  status: unverified
- symbol: V
  meaning: the velocity of a second inertial frame relative to the first
  status: unverified
- symbol: F
  meaning: a force in newtons
  status: unverified
- symbol: F₂₁, F₁₂
  meaning: the force exerted by body 2 on body 1, and the force exerted by body 1 on body 2
  status: unverified
- symbol: t
  meaning: the time in seconds
  status: unverified
connection: "internal forces ↔ an unchanging total motion"
payoff: "Why direction makes the difference: a vector sum survives collisions that destroy scalar energy, fixed by what internal forces cannot do"
connections:
- '196'
- '198'
- '202'
sources: []
status: editorial-review
accessibility:
  spoken: "The vector sum of the momenta of all the parts of an isolated system stays constant."
  equations:
  - alt: The rate of change of the first momentum equals the force of body two on body one, and the rate of change of the second momentum equals the force of body one on body two, which is its negative.
    note: the third law applied to two bodies
  - alt: The total momentum equals zero point three zero times four point zero plus zero point two zero times minus three point zero, which equals one point two zero minus zero point six zero, or plus zero point six zero kilogram metres per second.
    note: the puck collision in SI units
  equations:
    - alt: "The pair of third laws: the derivative of p one is the force F two one, and the derivative of p two is F one two, equal to minus F two one."
    - alt: "The worked momentum: P equals zero point three zero times four point zero plus zero point two zero times minus three point zero, which is one point two zero minus zero point six zero, giving plus zero point six zero kilogram metres per second."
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
  - the attributions to Descartes (Principia philosophiae, 1644) and Huygens (De motu corporum ex percussione, completed 1656, published 1703) are verified against standard accounts; the primary sources (descartes1644, huygens1703) are recorded in research/references.bib (added 2026-11-27)
  - the field-momentum claim matches Maxwell's 1865 paper, now recorded as the basis for claim c5; review by a mathematical physicist remains before publication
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

Two ice pucks meet. One travels at 4.0 m/s, the other at 3.0 m/s the opposite
way; they stick together and slide off at 1.2 m/s. Most of the kinetic energy
is gone — 3.3 joules to 0.36 — as heat and sound. The total momentum is
exactly what it was.

A quantity that survives a collision in which motion is visibly destroyed is
doing something energy cannot, and the reason is direction: equal and opposite
changes cancel in the sum, while the scalar total of kinetic energy can only
shrink in such a crash. Momentum asks
where the motion is going; energy asks how much there is.

### The expression

Σp = constant is an equation with a word in it, and the word carries the
conditions. The sum runs over every part of an isolated system, and it is a
vector sum: three scalar equations, one per direction. Constant means constant
in time, not the same in every frame. Change to a frame moving at velocity V
and every momentum shifts by −mV, so the total shifts by −MV; the law says the
total does not change, not that it has a particular value.

The isolation clause is the substantive one. Internal forces cancel in pairs
and cannot alter the total; an external force can. A ball thrown upward has
constant horizontal momentum and changing vertical momentum, and the Earth
supplies the difference, which is why the law is stated for a closed system
rather than for a body.

### The meaning

Momentum is the motion of the centre of mass. Write P = MV_cm: the total is
the mass of everything times the velocity of the point that balances it.
Internal forces — a spring releasing, an explosion, a collision — move the
parts relative to that point but cannot move the point itself. A person
walking along a boat sees the boat slide the other way, and the pair’s centre
of mass stays put.

The model is a conversation with no external audience. Whatever the parts say
to each other, the centre of mass hears none of it and keeps its straight
line.

### The symbols

p is the momentum of one body, mv, in kg m s⁻¹ or equivalently newton seconds;
bold or arrow notation marks a vector, and the three components are conserved
separately. The index i labels the bodies, and Σ means add over all of them. P
is the total momentum, M the total mass and V_cm the velocity of the centre of
mass; F is a force in newtons. Lower case belongs to a part, upper case to the
whole.

### The discovery

Descartes proposed that the total quantity of motion was conserved but summed
the sizes mv without regard to direction, which fails as soon as two bodies
move oppositely. Huygens, working on collisions in the 1650s and 1660s, kept
the signs and found rules that hold in any uniformly moving frame. Newton made
the cancellation an axiom, the third law, in the Principia of 1687; Noether’s
theorem of 1918 derived it from invariance under shifts of position.

The sequence is often flattened: the conservation law came first as an
empirical rule, the third-law explanation second, the symmetry explanation
last. Each account is more general than the one before.

### The insight

The cancellation is the whole mechanism. For two bodies the third law says the
force of 1 on 2 is minus the force of 2 on 1, at the same instant, so

$$
\frac{d\mathbf p_1}{dt} = \mathbf F_{21}, \qquad
\frac{d\mathbf p_2}{dt} = \mathbf F_{12} = -\mathbf F_{21},
$$

and the derivative of the sum vanishes. Add bodies and the argument repeats
pair by pair, each internal force appearing twice with opposite signs, so that
$d(\sum_i \mathbf p_i)/dt = \sum_i \mathbf F_i^{\text{ext}}$.

What matters is how little the cancellation needs: not the magnitude of the
force, not its distance dependence, not whether the collision is elastic. That
is why momentum conservation outlives situations in which energy conservation
fails, and why it was found before the forces were understood.

### The demonstration

Take the pucks: masses 0.30 kg and 0.20 kg, velocities +4.0 m/s and −3.0 m/s
along a line. Before the collision

$$
P = (0.30)(4.0) + (0.20)(-3.0) = 1.20 - 0.60 = +0.60\ \mathrm{kg\,m\,s^{-1}}.
$$

They stick, so the mass is 0.50 kg and the pair moves at 0.60/0.50 = +1.20
m/s, giving 0.50 × 1.20 = +0.60 again. The kinetic energy is not conserved: it
falls from 3.30 J to 0.36 J, and the missing 2.94 J is the heat and sound of
the impact.

Now change frames. An observer moving at +2.0 m/s sees +2.0 and −5.0 before,
and −0.80 after. The total is (0.30)(2.0) + (0.20)(−5.0) = −0.40 before and
(0.50)(−0.80) = −0.40 after. Conserved in the second frame too, with a value
that differs from the first by MV = (0.50)(2.0) = 1.00 kg m s⁻¹. The law is
frame-independent; the constant is not.

A scale check: 0.60 kg m s⁻¹ is a 0.60 kg ball at 1 m/s, while a 1,200 kg car
at 13.4 m/s carries 1.6 × 10⁴ kg m s⁻¹, twenty-six thousand times more.
Momentum weights motion by inertia, which is why a bullet and a truck behave
so differently.

### The significance

Momentum conservation is the accounting behind every collision calculation. It
is also how unseen particles are found: in a decay the observed momenta must
add to the parent’s, and a shortfall in the vector sum is evidence that
something escaped. The neutrino entered physics this way, and collider
analyses reconstruct the mass of a short-lived particle from its decay
products, which appear as a peak in the distribution.

At larger scales the law forces a change in what a force is. If a charge here
pushes a charge there and the force takes time to arrive, the two do not
cancel at the same instant, and momentum appears to disappear in between.
Maxwell’s equations restore the balance by giving the field its own momentum.
The price is that Σp must include a term nobody can point at.

### The connections

**[196](#w196)** is the scalar companion, conserved under a different symmetry
and lost in inelastic collisions, where momentum survives. **[198](#w198)**
applies the argument to rotations, with r × p conserved under a change of
orientation rather than of position. **[202](#w202)** states the general
result: momentum is what translation invariance produces, and the third-law
derivation is the case where the invariance is visible in pairwise forces.

### The reflection

Momentum conservation does not say that motion is indestructible. Two pucks
can stop each other, and a rocket can trade its own motion for the motion of
its exhaust. What cannot happen is a change in the total from inside the
system, and the reason is a symmetry rather than a force: the laws do not care
where the system is.
