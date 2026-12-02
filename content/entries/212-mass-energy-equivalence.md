---
id: '212'
slug: mass-energy-equivalence
title: Mass–energy equivalence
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
  latex: E=mc^{2}
  source: E=mc²
  confidence: medium
  notes:
    - 'left in math mode as variables: mc'
symbols:
  - symbol: E
    meaning: the rest energy of a body, the energy it has in a frame where it is at rest
    status: unverified
  - symbol: m
    meaning: the invariant mass of the body, the same number in every frame
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum, the conversion factor between mass and energy
    status: unverified
  - symbol: γ
    meaning: the Lorentz factor, which multiplies the rest energy for a moving body
    status: unverified
  - symbol: p
    meaning: the magnitude of a body’s relativistic momentum
    status: unverified
  - symbol: Δm
    meaning: the mass defect of a reaction, the drop in total rest mass between reactants and products
    status: unverified
  - symbol: M, M′
    meaning: the mass of a radiating body before and after it emits energy E
    status: unverified
connection: "inertia ↔ energy content"
payoff: "Why mass is a measure of confined energy, so a hot brick is heavier and a nucleus lighter than its parts"
connections:
  - '213'
  - '210'
  - '202'
sources: []
status: editorial-review
accessibility:
  spoken: Energy equals mass times the speed of light squared, so a body at rest still has an energy proportional to its mass.
  equations:
    - alt: The rest energy of the body before emission equals its rest energy after emission plus the energy carried away, so the new mass equals the old mass minus the emitted energy divided by the speed of light squared.
      note: rest-frame energy balance for a radiating body
    - alt: In a frame where the body moves, the two pulses have energies gamma times half the emitted energy times one plus or minus beta, their energies sum to gamma times the emitted energy and their momenta sum to gamma times the energy times the speed divided by the speed of light squared.
      note: Doppler-shifted pulses in the moving frame
    - alt: Two hundred million electronvolts divided by the speed of light squared equals three point five seven times ten to the minus twenty-eight kilograms.
      note: mass defect of a single uranium fission
  status: auto
editorial:
  imported: false
  word_count: 1279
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
    - an English translation of the September 1905 paper should be recorded before any quotation from it is used, since the entry paraphrases the argument (the original is in the bibliography as einstein1905d)
    - the 1930s mass-defect confirmations have been checked against Cockcroft and Walton 1932 (Nature 129, 649), which is now recorded in the bibliography (key cockcroftwalton1932)
    - the numerical mass defect uses a round figure of 200 MeV per fission and should be checked against evaluated nuclear data
    - the claim about the proton mass budget needs a particle-physics review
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

One gram of matter, converted entirely, would release about
$9.0\times10^{13}\ \mathrm{J}$ — the output of a gigawatt power station running
for a day. The equation behind that number is not a recipe for conversion. It
is a statement about inertia: a body’s resistance to acceleration is fixed by
its total energy content, including the energy locked in its internal
structure. A hot brick is heavier than a cold one, and a nucleus is lighter
than its separated parts.

The factor $c^2$ is the exchange rate, and it is large because the speed of
light is large. Nothing in the derivation needs nuclear physics. The result
follows from conservation of energy and momentum together with the Doppler
shift.

### The expression

$E=mc^2$ relates two properties of one system; it does not describe a process.
$E$ is the rest energy, the energy the body has in a frame where it is at
rest. $m$ is its invariant mass, the same number in every frame. $c^2$
converts kilograms into joules, and it is a constant of nature rather than a
property of the body.

Read literally, it says a body at rest still has energy, proportional to its
mass. For a moving body the relation becomes $E=\gamma mc^2$, and the rest
energy is the case $p=0$ of $E^2=p^2c^2+m^2c^4$. The equation assumes an
isolated system, and a mass $m$ that includes every internal contribution:
thermal, chemical, nuclear, and the energy of any field it carries.

### The meaning

The equation says that mass is not a count of substance. It is a measure of
energy in the rest frame, with a conversion factor. A hot brick is heavier
than a cold one, and a nucleus lighter than its separated protons and
neutrons. These differences are usually too small to weigh, but nuclear
physics measures them.

It also says that mass is not conserved separately. In a reaction the total
energy is conserved, and the rest masses of the products need not add up to
the rest mass of the reactants. The difference appears as kinetic energy or
radiation. Chemistry treated mass as conserved because its energy changes are
a few parts in $10^9$ at most.

### The symbols

$E$ is energy in joules, $m$ is mass in kilograms, and $c$ is the speed of
light. $\gamma$ is the Lorentz factor of the body’s motion, and $p$ is the
magnitude of its momentum. $M$ and $M^{\prime}$ are the masses before and
after the body emits energy $E$. $\Delta m$ is a mass defect, the drop in
total rest mass across a reaction.

The $m$ here is the invariant mass, not the obsolete “relativistic mass”
$\gamma m$. The invariant mass is a label of the system; $\gamma m$ changes
with the observer and adds nothing that $E$ and $p$ do not carry.

### The discovery

The equation is a corollary, not a starting point. Einstein had just built
the kinematics in June 1905; in September he asked a narrower question: does
the inertia of a body depend on its energy content?
The argument considered a body emitting two equal pulses in opposite
directions, and concluded that its mass falls by the emitted energy divided by
$c^2$.

Einstein wrote the conclusion in words, as a body losing energy $L$ losing
mass $L/c^2$. The compact form $E=mc^2$ belongs to later exposition. Nuclear
experiments in the 1930s confirmed that reaction products fall short of the
starting masses by the amount the released energy requires. The details of the
1905 paper were checked against the recorded works on 2026-11-27.

### The insight

Confine energy and it acquires inertia. Picture a massless box with light
bouncing inside. In the box’s rest frame the photons carry energy but their
momenta cancel. In a frame where the box moves, the forward-going photons are
Doppler-shifted to higher energy than the backward-going ones, so their
momenta no longer cancel, and the box must carry the difference. Extra
momentum at a given velocity means extra mass, and the amount is exactly
$E/c^2$.

The same bookkeeping applies to any confined energy: the kinetic energy of
quarks in a proton, the stress in a compressed spring, the heat in a brick.
Mass is the rest-frame account of energy that cannot escape. That is why the
equation is universal in its scope and so small in its everyday effects.

### The demonstration

Take a body of mass $M$ at rest, which emits two pulses of light, each of
energy $E/2$, in opposite directions. Symmetry keeps the body at rest. Energy
conservation in this frame gives

$$
Mc^2 = M^{\prime}c^2 + E
\quad\Longrightarrow\quad
M^{\prime} = M-\frac{E}{c^2}.
$$

The mass must drop, whether or not the body is otherwise unchanged. To see
that this is consistent in every frame, view the same event from a frame in
which the body moves at speed $v$. The pulses are now Doppler-shifted, with
energies and momenta

$$
E_{\pm}=\gamma\frac{E}{2}(1\pm\beta), \qquad
\sum E_{\pm}=\gamma E, \qquad
\sum p_{\pm}=\frac{\gamma Ev}{c^2}.
$$

Before emission the body had energy $\gamma Mc^2$ and momentum $\gamma Mv$.
After emission it has energy $\gamma Mc^2-\gamma E=\gamma M^{\prime}c^2$ and
momentum $\gamma Mv-\gamma Ev/c^2=\gamma M^{\prime}v$, using the $M^{\prime}$
above. Both are exactly what a body of mass $M^{\prime}$ moving at $v$ should
carry. The energy and momentum books close in both frames, and they close only
if the mass falls by $E/c^2$.

Now numbers. A fission of uranium-235 releases about
$200\ \mathrm{MeV}=3.204\times10^{-11}\ \mathrm{J}$, so

$$
\Delta m=\frac{3.204\times10^{-11}}{8.988\times10^{16}}\ \mathrm{kg}
=3.57\times10^{-28}\ \mathrm{kg},
$$

against a nucleus of $3.90\times10^{-25}\ \mathrm{kg}$: roughly one part in a
thousand of the mass becomes energy. A gram of matter altogether would give
$9.0\times10^{13}\ \mathrm{J}$.

### The significance

Fission reactors and the Sun both run on this arithmetic. The Sun radiates
$3.83\times10^{26}\ \mathrm{W}$, which costs it
$3.83\times10^{26}/c^2=4.26\times10^9\ \mathrm{kg}$ of mass every second,
converted in the fusion of hydrogen into helium. Particle physics uses the
same relation in reverse: a photon of more than $1.022\ \mathrm{MeV}$ can
create an electron and a positron, because that is $2m_ec^2$.

The equation also redistributes where mass comes from. The rest masses of the
quarks supply only about one per cent of a proton’s mass; the rest is the
energy of the gluon field that binds them. Most of the mass of ordinary matter
is confined energy, not substance.

### The connections

**[213](#w213)** is the general relation, of which this equation is the case
of zero momentum; setting $p=0$ in $E^2=p^2c^2+m^2c^4$ returns $E=mc^2$.
**[210](#w210)** supplies the invariant whose timelike component is energy, so
that the rest energy is the length of the energy–momentum four-vector.
**[202](#w202)** explains why energy, rather than mass, is the quantity with a
conservation law: it is the charge associated with symmetry under time
translation.

### The reflection

The equation removes a distinction that once looked fundamental. Mass is not
the amount of stuff in a body but the rest-frame measure of its energy, and
energy is conserved where mass is not. What survives is a single bookkeeping
rule, with $c^2$ setting the exchange rate between the two columns.