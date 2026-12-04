---
id: '196'
slug: conservation-of-energy
title: Conservation of energy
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
  latex: '\frac{dE}{dt}=0'
  source: total energy = constant in an isolated system
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: E
  meaning: the total energy of the system in joules
  status: unverified
- symbol: K
  meaning: the kinetic energy, one half m v squared, in joules
  status: unverified
- symbol: U
  meaning: the potential energy, a function of position whose gradient gives the force
  status: unverified
- symbol: W
  meaning: the work done by a force along a path, the integral of force with respect to displacement
  status: unverified
- symbol: Q
  meaning: the heat transferred into or out of the system
  status: unverified
- symbol: m
  meaning: the mass in kilograms
  status: unverified
- symbol: v
  meaning: the speed in metres per second
  status: unverified
- symbol: x
  meaning: the displacement along the line of motion, in metres
  status: unverified
- symbol: s
  meaning: the integration variable along the path, a dummy name for position
  status: unverified
- symbol: ẋ, ẍ
  meaning: the first and second time derivatives of x, that is velocity and acceleration
  status: unverified
- symbol: F
  meaning: the force in newtons
  status: unverified
- symbol: g
  meaning: the gravitational field strength at the Earth’s surface, about 9.81 metres per second squared
  status: unverified
- symbol: h
  meaning: a height in metres
  status: unverified
- symbol: t
  meaning: the time in seconds
  status: unverified
connection: "motion, heat and field energy ↔ one conserved total"
payoff: "The endpoint trick energy makes possible: comparing two states of a system without reconstructing the path between them"
connections:
- '195'
- '197'
- '202'
sources: []
status: editorial-review
accessibility:
  spoken: "In an isolated system the total energy stays constant, though it may pass between motion, heat, chemical binding and field energy."
  equations:
  - alt: The mass times the velocity times the acceleration equals the force at that position times the velocity.
    note: Newton’s second law multiplied by velocity
  - alt: One half m x-dot squared minus one half m x-dot-nought squared equals the integral of the force from x-nought to x.
    note: the work-energy integral along the path
  equations:
    - alt: "The one-line derivation: m x-dot x-double-dot equals F of x times x-dot."
    - alt: "The integrated form: one half m x-dot squared minus one half m x-dot-zero squared equals the integral from x-zero to x of F of s d s."
  status: auto
editorial:
  imported: false
  word_count: 1256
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
  - the remark about energy in a general curved spacetime is standard and correct as stated but awaits a dedicated relativity review before the entry advances
  - the beta-decay and neutrino dates are verified against history-of-physics accounts (Pauli's letter of 4 December 1930; Cowan et al., Science 124 (1956) 103–104); neither source is yet recorded in research/references.bib
  - the Leibniz, Joule and Pauli attributions are verified but their primary sources (leibniz1686, joule1850, pauli1930) are recorded in research/references.bib (added 2026-11-27)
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

A pendulum set swinging in a closed room slows and stops. Nothing has left the
room. The motion has not been destroyed so much as dispersed, into the air,
the pivot and the floor, and if those small warmings could be added up the sum
would equal the energy the bob started with.

That is the claim: not that motion persists, but that a quantity computed from
motion, height, heat and field can be added up and found unchanged. The claim
earns its keep as a shortcut: two states can be compared directly, because
the total depends only on the state itself and not on the route that joined
them. You cannot
point at energy. You can point at a moving mass or a hot wire, compute a
number for each, and convert between them at fixed rates.

### The expression

The canonical line is a proposition, not an equation. It quantifies over
systems and over times: for an isolated system the total energy at one moment
equals the total at any later moment, whatever rearrangements occur between
them. Written as E(t₁) = E(t₂) it would look like an equation, but the
definitions are the content.

Three qualifications belong to it. The system must be isolated, with no work
done on it and no heat crossing its boundary. The accounting must include
every form the energy can take, and the list has grown: heat, chemical
binding, fields, rest mass. And the statement is exact only where the physics
does not single out a moment. In a general curved spacetime there is no global
conserved energy, only a local law; a total needs a timelike symmetry.

### The meaning

The model is a ledger with several columns and fixed exchange rates. Raising
one kilogram by one metre costs 9.81 joules. Heating one kilogram of water by
one kelvin costs about 4,184 joules, and those two rates are what make the
columns commensurable.

The practical use is that the ledger turns a question about mechanism into a
question about endpoints. A bead on a wire, a steam engine, a discharging
capacitor: for each, the total is fixed, so the difference between two states
can be computed without following the path between them. Energy is a scalar
and depends on where a system is, not how it got there. No other conserved
quantity does this work: momentum fixes a direction and
angular momentum an axis, but only the energy ledger prices one state
against another without asking what happened in between.

### The symbols

E is the total energy in joules; K is kinetic energy, ½mv², and U is potential
energy, a function of position whose gradient gives the force. m is mass in
kilograms, v speed in metres per second, g the field strength at the Earth’s
surface, about 9.81 m s⁻², and h a height in metres. W is work, the integral
of force along a path, and Q is heat. A subscript 0 marks an initial value. A
joule is a kg m² s⁻², and every term in the sum must carry it.

### The discovery

The history is an accretion, not an event. Leibniz argued in the 1680s that
mv², not mv, was the quantity conserved in collisions, and the argument ran
for half a century against the Cartesians, who counted mv. The resolution was
that both are conserved, in different circumstances: mv is a vector and
survives every collision, while mv² is a scalar and survives only elastic
ones. The word energy is a nineteenth-century coinage. Joule’s paddle-wheel
measurements in the 1840s gave the exchange rate between work and heat a
number, Helmholtz stated the general principle in 1847, and Noether’s 1918
theorem explained why it holds.

The dates are standard and not yet checked against the recorded works.

### The insight

The mechanism is a multiplication. Take Newton’s second law for one particle
in one dimension, $m\ddot x = F(x)$, and multiply both sides by the velocity:

$$
m\dot x\ddot x = F(x)\dot x.
$$

The left side is a total derivative, $d(\tfrac12 m\dot x^{2})/dt$. That is
where kinetic energy comes from: the derivative of ½v² is v times the
acceleration. Integrate in time:

$$
\tfrac12 m\dot x^{2} - \tfrac12 m\dot x_0^{2} = \int_{x_0}^{x} F(s)\,ds.
$$

If F is minus the gradient of a potential U, the integral is U(x₀) − U(x), and
½mẋ² + U(x) takes the same value at both ends. Two ideas do the work: the
inertial term integrates to a function of speed, the force to a function of
position. Where no such function exists — friction, say — the derivation
stops: the energy has gone into microscopic motion the one-particle
description left out.

### The demonstration

A block of mass 2.0 kg is released from rest and slides 1.5 m down a plane
inclined at 30°, with coefficient of kinetic friction 0.25. Gravity
contributes the weight times the drop in height, and the block falls 1.5 sin
30° = 0.75 m, so ΔU = −mgh = −(2.0)(9.81)(0.75) = −14.7 J.

Friction opposes the motion with magnitude μmg cos 30° = 0.25 × 2.0 × 9.81 ×
0.866 = 4.25 N over 1.5 m, removing 6.37 J. The kinetic energy at the bottom
should be 14.7 − 6.37 = 8.34 J, and the speed √(2 × 8.34/2.0) = 2.89 m/s. The
units close: newtons times metres are joules, and joules per kilogram are m²
s⁻², whose square root is m s⁻¹.

The bookkeeping closes too: 8.34 J of motion plus 6.37 J of heat equals the
14.7 J of height that was spent. Without friction the same calculation gives
14.7 J and 3.83 m/s, and the 6.37 J gap between the two kinetic energies is
the friction work. Bring the block to rest against a stop and the 8.34 J
reappears as heat and deformation there; the sum is still 14.7 J.

### The significance

Once heat was included, energy conservation became the first law of
thermodynamics, and with it came a prohibition: no device can deliver work
without drawing on an equivalent store. Its second use is as a constraint on
theory. When beta decay appeared to lose energy around 1930, Pauli proposed an
unseen particle rather than a failure of the law, and the neutrino was
detected in 1956. The choice was reasonable, since a law that has survived
every other test is a strong prior, but it shows that the law can always be
defended by enlarging the list of forms.

### The connections

**[195](#w195)** derives the orbital relation whose energy integral gives the
vis-viva formula; **[197](#w197)** is the companion statement for momentum,
which holds under a different symmetry and survives collisions in which
kinetic energy does not. **[202](#w202)** gives the reason: energy is the
quantity associated with invariance under shifts of time, so the constancy
proved here is an instance of a general theorem.

### The reflection

The statement is exact and nearly empty at once. It says a sum is constant,
and nothing about which processes occur: a swinging pendulum and a stopped one
both conserve energy, and no total will tell you which comes next. What it
does is narrow the possible transitions to those that balance — a constraint
rather than a prediction — and to price the final state from the initial one
without pricing the journey between them.
