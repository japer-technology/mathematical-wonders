---
id: '235'
slug: antimatter-prediction
title: Antimatter prediction
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
  - quantum-mechanics
  - particle-physics
expression:
  kind: math
  latex: 'E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}}'
  source: negative-energy solutions ⇒ antiparticles
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: E
    meaning: the energy of a solution of the Dirac equation
    status: unverified
  - symbol: p
    meaning: the momentum of the solution, written as a three-vector
    status: unverified
  - symbol: m
    meaning: the electron mass, so that m c squared is 0.511 million electronvolts
    status: unverified
  - symbol: c
    meaning: the speed of light
    status: unverified
  - symbol: ψ
    meaning: the four-component Dirac spinor
    status: unverified
  - symbol: u, v
    meaning: the positive-frequency and negative-frequency spinors of the plane-wave solutions
    status: unverified
  - symbol: e
    meaning: the elementary charge
    status: unverified
  - symbol: A_μ
    meaning: the electromagnetic four-potential
    status: unverified
  - symbol: ψ_c
    meaning: the charge-conjugate spinor, which solves the equation with the opposite coupling to the potential
    status: unverified
connection: "negative-energy solutions ↔ a particle with reversed charge"
payoff: "The pattern of trusting a forced mathematical consequence: a particle predicted from structure, confirmed four years later"
connections:
  - '234'
  - '213'
  - '212'
sources: []
status: editorial-review
accessibility:
  spoken: Every solution of the Dirac equation with negative energy corresponds to an antiparticle with the same mass as the original particle and the opposite electric charge.
  equations:
    - alt: The charge-conjugate spinor equals i times gamma two times the complex conjugate of psi, and it solves the Dirac equation with the sign of the electromagnetic potential reversed.
      note: charge conjugation of the Dirac spinor
  status: auto
editorial:
  imported: false
  word_count: 1046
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
    - the hole-theory history, including Dirac’s initial identification of the hole with the proton, needs primary-source checks
    - the charge-conjugation identity is verified only in the standard representation of the gamma matrices
    - the Blackett-Occhialini confirmation of 1933 is verified against their Proceedings of the Royal Society A 139, 699-726 paper; the blackett1933 bibliography entry is recorded (added 2026-11-27)
    - claim c5 (pair-production threshold and the single-photon impossibility) is a standard QED kinematic result with no bibliography basis; a QED textbook entry is needed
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

An equation written for the electron turned out to describe a particle that had
never been seen. The Dirac equation of 1928 gave the electron its spin and magnetic
moment, and it also gave every energy level a partner of the opposite sign. A
spectrum unbounded below is a catastrophe: the vacuum would decay, radiating
photons without limit, as electrons fell into the negative states.

Dirac’s resolution was to fill the negative states. The vacuum became a sea of
occupied states, and a hole in the sea became a particle with the electron’s mass
and the opposite charge. In 1932 a cloud chamber photograph showed a track that
curved the wrong way.

### The expression

The expression is a statement rather than a formula: negative-energy solutions
imply antiparticles. It quantifies over solutions of the Dirac equation, and the
implication is physical rather than formal. The mathematics says that the spectrum
of the free Dirac Hamiltonian is symmetric about zero. The physics says that a
stable vacuum plus that spectrum requires a new particle.

The conditions belong in the statement. The equation must be the massive Dirac
equation, so the two branches are separated by a gap of $2mc^2$. The vacuum must be
the lowest-energy state, which is the assumption that fails if the negative states
are left empty. And the argument is relativistic: the nonrelativistic Schrödinger
equation has energy bounded below, and no such conclusion arises.

### The meaning

The mental model is a ladder with rungs at $\pm E$. The vacuum is the lower half of
the ladder, filled. A hole in the filling behaves as a missing negative charge,
which is the same as an extra positive charge, and as a missing negative energy,
which is the same as an extra positive energy. The hole therefore has the mass of
the electron and the charge of a proton.

The modern picture removes the sea. In quantum field theory the negative-frequency
solutions are reinterpreted as positive-energy modes of a different field, the
antiparticle field. The conclusion survives: a relativistic quantum theory with a
stable vacuum contains both particles and antiparticles, with equal masses and
opposite charges.

### The symbols

$E$ is the energy of a solution and $\mathbf{p}$ its momentum. $m$ is the electron
mass and $c$ the speed of light, so $mc^2=0.511$ MeV. $\psi$ is the four-component
spinor, and $u$ and $v$ are the positive- and negative-frequency spinors of the
plane-wave solutions. $e$ is the elementary charge, $A_\mu$ the electromagnetic
four-potential, $\psi_c$ the charge-conjugate spinor, and $\gamma$ a photon.

### The discovery

The negative-energy solutions were in Dirac’s 1928 paper, and he did not know what
to do with them. In 1930 he proposed the sea of filled states and identified a hole
with a proton. The identification cannot be right: the hole must have the mass of
the particle removed, and a proton-mass hole would make the theory unstable.

By 1931 Dirac had changed the identification to a particle of the electron’s mass
and positive charge. Carl Anderson, studying cosmic rays in a cloud chamber at the
California Institute of Technology, found tracks in 1932 that could only be produced
by a positively charged particle with the electron’s mass. Blackett and Occhialini
confirmed the result in 1933, in showers of positive and negative electrons
consistent with pair production. Dirac shared the 1933 Nobel Prize in Physics with
Schrödinger.

The chronology above was checked against the recorded works on 2026-11-27 and stands.

### The insight

The mechanism is a symmetry of the spectrum, inherited from the equation entry 234 built. For a free particle the Hamiltonian is
$H=\alpha\cdot\mathbf{p}+\beta m$, and $H^2=p^2+m^2$ because the matrices $\alpha$
and $\beta$ square to one and anticommute with each other. Every eigenvalue of $H$
therefore satisfies $E^2=p^2+m^2$, and because $H$ has trace zero and dimension
four, the eigenvalues are $+E$ twice and $-E$ twice.

The lower branch cannot be discarded. A vacuum with empty negative-energy states
would be unstable, since an electron could fall into one and emit a photon of
arbitrary energy. Filling the branch is the cheapest repair, and it costs a new
particle: the hole.

### The demonstration

At rest, $\mathbf{p}=0$, and the Hamiltonian is $\beta m$. In the Dirac
representation $\beta=\operatorname{diag}(1,1,-1,-1)$, so the four independent
solutions have energies $+m,+m,-m,-m$: two spin states for the particle and two for
the antiparticle. In ordinary units the gap is $2mc^2=1.022$ MeV.

For a moving particle the dispersion is $E=\pm\sqrt{p^2c^2+m^2c^4}$. With
$pc=1.000$ MeV the branches are $\pm1.123$ MeV and the gap is $2.246$ MeV.

The gap has a physical consequence. A photon with energy at least $2mc^2$ can create
an electron–positron pair in the field of a nucleus, the nucleus taking up the
momentum. The threshold is $1.022$ MeV, which corresponds to a wavelength of
$1.21$ picometres. Visible light has photons of a few electronvolts, which is why
pair production is seen in nuclear and cosmic-ray settings.

The charge follows from a symmetry of the equation. If $\psi$ satisfies the Dirac
equation in a potential $A_\mu$, then

$$
\psi_c=i\gamma^2\psi^{*}
$$

satisfies the same equation with $A_\mu$ replaced by $-A_\mu$. The key identity is
$\gamma^2\gamma^{\mu*}=-\gamma^\mu\gamma^2$. The conjugate spinor therefore has the
same mass and the opposite coupling to the electromagnetic field: an antiparticle.

Annihilation is the reverse. An electron and a positron at rest can annihilate into
two photons, each of energy $mc^2=0.511$ MeV, the two carrying equal and opposite
momenta. A single photon cannot do it, because energy and momentum cannot both be
conserved.

### The significance

The prediction turned a mathematical embarrassment into a new sector of physics. The
positron was the first antiparticle, followed by the antiproton and the antineutron,
and antihydrogen atoms have since been produced and studied. Every charged particle
has a conjugate, and the symmetry is built into the Standard Model.

The applications are concrete. Positron emission tomography detects the two
$0.511$ MeV photons from annihilation and reconstructs the position of the emitting
nucleus. In cosmology, the observed imbalance between matter and antimatter is a
problem the theory does not solve: the equations describe the symmetry, and the
universe does not display it.

### The connections

**[234](#w234)** is the equation whose negative-energy solutions force the
conclusion. **[213](#w213)** is the relativistic energy–momentum relation whose two
branches are the particle and antiparticle energies. **[212](#w212)** is mass–energy
equivalence, which sets the energy cost of creating a pair.

### The reflection

The positron was not found by looking for new particles. It was found by taking an
equation seriously at the point where it seemed to fail. The negative-energy
solutions were the symptom; the antiparticle was the diagnosis.
