---
id: '233'
slug: spin-statistics-theorem
title: Spin–statistics theorem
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
  latex: '\text{exchange phase}=(-1)^{2s}'
  source: integer spin ⇒ bosons; half-integer spin ⇒ fermions
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: s
    meaning: the spin quantum number, so that the spin angular momentum has magnitude square root of s times s plus one, times h bar
    status: unverified
  - symbol: P
    meaning: the exchange operator that swaps the labels of two identical particles
    status: unverified
  - symbol: η
    meaning: the eigenvalue of the exchange operator, plus one for bosons and minus one for fermions
    status: unverified
  - symbol: ψ
    meaning: the quantum field, evaluated at spacetime points in the locality condition
    status: unverified
  - symbol: x, y
    meaning: spacetime points at which the field or its commutator is evaluated
    status: unverified
  - symbol: '[ , ]'
    meaning: the commutator of two field operators, used for integer-spin fields
    status: unverified
  - symbol: '{ , }'
    meaning: the anticommutator of two field operators, used for half-integer-spin fields
    status: unverified
  - symbol: J
    meaning: the rotational quantum number of the hydrogen molecule, restricted to odd or even values by the nuclear spin state
    status: unverified
connection: "a particle’s spin ↔ whether it may share a quantum state"
payoff: "Why quantising a field with the wrong statistics cannot be patched: energy becomes unbounded or causality fails"
connections:
  - '232'
  - '234'
  - '245'
sources: []
status: editorial-review
accessibility:
  spoken: Particles with integer spin are bosons, and particles with half-integer spin are fermions, so the spin of a particle fixes whether it obeys the exclusion principle.
  equations:
    - alt: The three triplet spin states are up up, the symmetric combination of up down and down up, and down down; each is unchanged by exchange.
      note: symmetric triplet states of two spin-half particles
    - alt: The first rotational excitation energy of the hydrogen molecule equals h bar squared divided by the moment of inertia, which is 2.43 times ten to the minus twenty-one joule, or 15.2 millielectronvolts.
      note: rotational spacing used to display the ortho-para split
  status: auto
editorial:
  imported: false
  word_count: 1214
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
    - the link between a full rotation and particle exchange is presented as a heuristic, and the field-theoretic proof needs specialist review
    - the two-dimensional anyon exception is verified against wilczek1982 (Quantum Mechanics of Fractional-Spin Particles, Physical Review Letters 49, 957-959); a bibliography entry is recorded (added 2026-11-27), and the fractional quantum Hall realisation still needs an independent check
    - the Ehrenfest-Oppenheimer argument of 1931 is verified against their Physical Review 37, 333-338 paper; the ehrenfest1931 bibliography entry is recorded (added 2026-11-27)
    - the ortho-para hydrogen claim (c4) is verified against dennison1927 (A note on the specific heat of the hydrogen molecule, Proceedings of the Royal Society A 115, 483-486); a bibliography entry is recorded (added 2026-11-27)
    - claim c3 (the exchange eigenvalues) is an elementary quantum-mechanics argument with no bibliography basis; a quantum-mechanics textbook key is recorded (griffiths2004, added 2026-11-27)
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

Spin is angular momentum, measured in units of $\hbar$ and taking integer or
half-integer values. Statistics is a counting rule: whether two identical particles
may occupy the same state. The two ideas sit in different parts of physics, and in
nonrelativistic quantum mechanics they are independent. A consistent theory of
spin-½ bosons can be written down.

Relativity ties them together. In a Lorentz-invariant theory with positive energy
and causal propagation, a particle of half-integer spin cannot be a boson, and a
particle of integer spin cannot be a fermion. The connection is not an extra
assumption; it is a consistency condition.

### The expression

The imported source is a verbal proposition with two implications: integer spin implies
bosonic statistics, and half-integer spin implies fermionic statistics. The display above
writes both as a single exchange phase. It is a
theorem of relativistic quantum field theory, not a definition, although every
known particle conforms to it.

The assumptions belong in the statement. Spacetime is four-dimensional Minkowski
space. The theory is Lorentz invariant, its energy is bounded below, and fields
commute or anticommute at spacelike separation, the condition that makes causal
propagation possible. The particle is described by a field of definite spin, and
the vacuum is invariant under the Lorentz group. Remove any assumption and the
conclusion can fail: in two spatial dimensions, particles of intermediate
statistics exist.

### The meaning

The mental model is a loop. Exchanging two identical particles twice is a loop in
the configuration space of the pair. In three spatial dimensions that loop can be
contracted to a point, so the double exchange returns the state to itself, and the
single exchange can only multiply it by $+1$ or $-1$. Those two signs are the two
statistics.

Spin enters because a rotation by $2\pi$ is not the identity for a spinor. A
spin-½ object returns to itself with a minus sign after a full turn; a spin-1
object returns unchanged. Exchanging two particles is, in a heuristic picture, a
relative half-turn of one about the other, so the sign of the exchange follows the
sign of the rotation. The picture is a heuristic; the theorem shows it is forced.

### The symbols

$s$ is the spin quantum number, so that the magnitude of the spin angular momentum
is $\sqrt{s(s+1)}\,\hbar$; it takes values $0,\tfrac12,1,\tfrac32,\dots$. $P$ is
the exchange operator, which swaps the labels of two identical particles, and
$\eta$ is its eigenvalue. $\psi$ is the field operator, evaluated at the spacetime
points $x$ and $y$. $[\,,\,]$ and $\{\,,\,\}$ are the commutator and anticommutator,
and $J$ is a rotational quantum number.

### The discovery

The connection was suspected before it was proved. Ehrenfest and Oppenheimer argued
in 1931 that the symmetry of a molecule’s wavefunction under exchange of its nuclei
is tied to the nuclear spin.

Pauli proved the theorem in 1940. His argument used the requirement that the energy
be bounded below and that the theory be Lorentz invariant. Fierz had reached
related conclusions in 1939, and later proofs derived the result from the CPT
theorem together with Lorentz invariance.

The exceptions came later. In two spatial dimensions the exchange loop cannot
always be contracted, and particles with fractional statistics, called anyons, are
possible; they are realised in fractional quantum Hall systems. The dates above
were checked against the recorded works on 2026-11-27 and stand.

### The insight

The theorem is a consistency condition on quantisation. A field of given spin can
be quantised with commutators, which makes it bosonic, or with anticommutators,
which makes it fermionic. Only one choice gives a Hamiltonian bounded below and a
causal theory, and the spin of the field selects which.

The mechanism has a compact expression. A rotation by $2\pi$ acts on a field of
spin $s$ as multiplication by $(-1)^{2s}$. Exchanging two identical particles acts
on a two-particle state by the same factor. If the field is quantised with the
wrong rule, the two signs disagree, and the disagreement appears as a
negative-energy contribution that cannot be removed. Positivity of energy and the
sign of the exchange are one requirement seen from two sides.

### The demonstration

Begin with the exchange operator. Exchanging two identical particles twice is the
identity, so $P^2=I$. If $P$ is unitary its eigenvalues have modulus one, and
$P^2=I$ forces $\eta^2=1$. Hence $\eta=\pm1$.

Spin supplies the sign in a worked case. Two spin-½ particles have four spin
states. The triplet

$$
|\uparrow\uparrow\rangle,\qquad
\frac{1}{\sqrt2}\bigl(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle\bigr),
\qquad|\downarrow\downarrow\rangle
$$

is symmetric under exchange, and the singlet
$\frac{1}{\sqrt2}(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)$ is
antisymmetric. The count is $3+1=4$, and exactly one state changes sign.

The hydrogen molecule makes the sign visible in a spectrum. The two protons are
spin-½, so the molecular wavefunction is a product of a spin part and a rotational
part, and the whole must be antisymmetric under exchange of the protons. In the
triplet the spin part is symmetric, so the rotational part must be antisymmetric:
only odd $J$ are allowed. In the singlet the spin part is antisymmetric, so only
even $J$ are allowed. The two species are ortho- and para-hydrogen, and the three triplet spin states
and the one singlet carry statistical weights in the ratio $3:1$.

The rotational spacing follows from the moment of inertia. For H$_2$ the
internuclear distance is about $0.74$ ångström and the reduced mass is half the
proton mass, $8.36\times10^{-28}$ kilogram. Then $I=\mu r^2=4.58\times10^{-48}$
kilogram metre squared, and

$$
E_1-E_0=\frac{\hbar^2}{I}=2.43\times10^{-21}\ \text{joule}
=15.2\ \text{millielectronvolts},
$$

about $176$ kelvin when divided by Boltzmann’s constant. The gap is small enough to
be thermally populated at room temperature, which is why the two species
interconvert slowly and why the conversion releases heat when liquid hydrogen is
prepared.

### The significance

The theorem explains why the periodic table works. Electrons are spin-½, so they
are fermions, so they fill orbitals rather than piling into the lowest one. It also
explains why bosons do the opposite: photons, phonons and helium-4 atoms can share
a state, which is what makes lasers, superfluidity and Bose–Einstein condensation
possible.

In field theory the theorem constrains model building. A theorist who writes a
Lagrangian with a spin-½ field and quantises it with commutators finds that the
energy is unbounded below or that causality fails; the failure is not an error to
be patched but a sign that the model is inconsistent. The same logic underlies the
CPT theorem and the existence of antiparticles.

### The connections

**[232](#w232)** states the exclusion principle, the fermionic half of the
statement here. **[234](#w234)** is the Dirac equation, whose spin-½ field must be
quantised with anticommutators. **[245](#w245)** is the partition function, where
the two statistics appear as different restrictions on occupation numbers.

### The reflection

The theorem adds no force and no new quantum number. It says that spin, spacetime
and positive energy are not independent choices, and that a theory treating them as
independent is inconsistent. The sign that separates a boson from a fermion is the
sign of a full rotation.
