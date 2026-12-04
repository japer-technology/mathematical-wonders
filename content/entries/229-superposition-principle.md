---
id: '229'
slug: superposition-principle
title: Superposition principle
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
  latex: \psi = a\psi _{1}+b\psi _{2}
  source: ψ = aψ₁+bψ₂
  confidence: high
  notes: []
symbols:
  - symbol: ψ
    meaning: the state of the system, a vector in a complex vector space
    status: unverified
  - symbol: ψ₁
    meaning: one state of the system, taken as a basis vector in the two-dimensional example
    status: unverified
  - symbol: ψ₂
    meaning: a second state, orthogonal to the first in the example
    status: unverified
  - symbol: a
    meaning: a complex coefficient multiplying the first state
    status: unverified
  - symbol: b
    meaning: a complex coefficient multiplying the second state
    status: unverified
  - symbol: ρ
    meaning: the density matrix of a mixture, used to contrast a mixture with a superposition
    status: unverified
  - symbol: δ
    meaning: the Kronecker delta, equal to one when the indices agree and zero otherwise
    status: unverified
  - symbol: k
    meaning: the wavenumber of the interfering waves, two pi divided by the wavelength
    status: unverified
connection: "two possible states ↔ one state that interferes"
payoff: "Why states add as vectors rather than as probabilities, so removing one path can raise a count"
connections:
  - '227'
  - '228'
  - '232'
sources: []
status: editorial-review
accessibility:
  spoken: A quantum state can be formed by adding a complex multiple of one state to a complex multiple of another, and the result is again a possible state.
  equations:
    - alt: The squared modulus of the sum equals the squared modulus of a plus the squared modulus of b plus twice the real part of a star times b times the overlap of the two states.
      note: interference cross term used in the insight section
  status: auto
editorial:
  imported: false
  word_count: 1095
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
    - the claim that superposition entered as a corollary of linearity rather than as a separate postulate needs a history-of-physics source
    - the two-slit numbers are illustrative and are not tied to a specific published experiment
    - the 1960s electron two-slit demonstrations have been checked against Jonsson 1961 (Zeitschrift fur Physik 161, 454-474), which is now recorded in the bibliography (key jonsson1961)
    - the density-matrix account of mixtures is attributed to von Neumann's 1932 book, which is now recorded in the bibliography (key vonneumann1932)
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

Open two slits and a particle can arrive where closing one of them would have let
it through. At a point that was a minimum, blocking a path raises the count.
Nothing in a classical account of alternatives does that: probabilities add, so
removing a possibility cannot increase what remains. The superposition principle is
the rule that makes the reversal possible. States add as vectors rather than as
probabilities, and a sum of two vectors can cancel.

### The expression

$\psi=a\psi_1+b\psi_2$ states that a linear combination of two states of a system
is again a state. The coefficients are complex numbers. When $\psi_1$ and $\psi_2$
are orthonormal, normalisation requires $|a|^{2}+|b|^{2}=1$, so the coefficients
are not probabilities but amplitudes whose squared moduli sum to one.

The principle is structural: it makes the state space a complex vector space, and
it holds because the Schrödinger equation is linear and homogeneous. It is not a
claim that a particle occupies both alternatives. It is a claim about which vectors
are permitted descriptions, and the physical content appears only when two
amplitudes are combined and then squared.

### The meaning

A basis is a choice of question. The same vector can be definite in one basis and a
superposition in another, so being in a superposition is a relation between a state
and a basis rather than an absolute property. A mixture is a different object: a
classical probability distribution over states, described by a density matrix whose
off-diagonal entries vanish in that basis. A superposition keeps the off-diagonal
entries, and those entries are what interfere.

### The symbols

$\psi$, $\psi_1$ and $\psi_2$ are state vectors. $a$ and $b$ are complex
coefficients; their squared moduli give the probabilities of the corresponding
outcomes when a measurement is made in that basis. The relative phase is the
argument of $b/a$, and it is the quantity a mixture does not have.
$\langle\psi_i|\psi_j\rangle=\delta_{ij}$ records orthonormality, and $\rho$
denotes a density matrix when a mixture is being contrasted with a superposition.
$k$ is the wavenumber of the interfering waves.

### The discovery

The word comes from optics, where displacements of a medium add. In quantum
mechanics the principle arrived with Schrödinger’s linear wave equation in 1926,
and it became a structural axiom in Dirac’s transformation theory of 1926–27 and in
von Neumann’s formulation of 1932. No single experiment discovered it. Two-slit
interference of electrons, demonstrated in the 1960s, became its canonical
illustration after the formalism was already in place, which is why the history
reads as a mathematical property being recognised as a physical principle.

### The insight

Interference is the observable signature. For two states,

$$
|\psi|^{2}=|a|^{2}+|b|^{2}
+2\operatorname{Re}\bigl(a^{*}b\langle\psi_1|\psi_2\rangle\bigr),
$$

and the cross term vanishes when the states are orthogonal, when one amplitude is
zero, or when the relative phase makes the product purely imaginary. If the state is
written in a basis where it is a simple sum, the cross term is absent; it reappears
in any basis that mixes the two. Superposition is therefore visible not as a
deviation in one basis but as a relation between two. A change of basis mixes
amplitudes, and mixed amplitudes can cancel.

### The demonstration

Take $a=3/5$ and $b=4/5$. Then $|a|^{2}=9/25=0.36$ and $|b|^{2}=16/25=0.64$, which
sum to one. Measured in the basis $\psi_{\pm}=(\psi_1\pm\psi_2)/\sqrt{2}$, the
amplitude for the plus outcome is $(a+b)/\sqrt{2}=(7/5)/\sqrt{2}$, so
$P_+=(49/25)/2=49/50=0.98$. The minus outcome has amplitude
$(a-b)/\sqrt{2}=(-1/5)/\sqrt{2}$ and probability $1/50=0.02$. The state has not been
touched. A 36–64 split in one basis is a 98–2 split in another, and both statements
are exact.

In a two-slit experiment the amplitude at a point $y$ on the screen is proportional
to $e^{ikr_1}+e^{ikr_2}$, with $r_1$ and $r_2$ the distances from the slits. The
intensity is $4\cos^{2}(k(r_1-r_2)/2)$, which vanishes where the path difference is
an odd number of half wavelengths. With light of 500 nanometres, slits 0.10
millimetres apart and a screen 1.00 metre away, the fringe spacing is
$\lambda D/d=5.0\times10^{-3}$ metres, or 5 millimetres. At a maximum the path
difference is one wavelength, 500 nanometres.

If the two amplitudes had magnitudes 1 and 0.8, the maximum would be
$(1.8)^{2}=3.24$ and the minimum $(0.2)^{2}=0.04$, a visibility of
$(3.24-0.04)/(3.24+0.04)=0.976$. If the which-path information were recorded, the
pattern would become the sum of the two single-slit patterns and the fringes would
disappear. That is the difference between a superposition and a mixture, and it is
an experimental difference, not a matter of taste.

### The significance

Quantum computing rests on the principle. A register of $n$ qubits is described by
$2^{n}$ amplitudes, and an algorithm arranges for the amplitudes of wrong answers to
cancel while the correct ones add; Grover’s search and Shor’s period finding are
interference engineered on purpose. Atomic clocks and interferometers use the same
addition to compare phases. Chemistry uses it more quietly: hybrid orbitals are
superpositions of atomic orbitals, which is why methane’s four bonds are equivalent
and tetrahedral rather than one $s$ and three $p$ bonds.

Decoherence explains why the effect is hard to see at macroscopic scales. Once the
environment records which alternative occurred, the cross term moves into
correlations between system and environment, and no measurement on the system alone
can recover it. The superposition has not been destroyed in the formalism; its
interference has been exported.

### The connections

**[227](#w227)** is the linear equation whose solutions can be added, and
superposition is what that linearity means physically. **[228](#w228)** squares the
sum, and the cross term in the square is interference. **[232](#w232)** marks a
limit: for identical fermions only antisymmetric combinations occur, so the Pauli
principle restricts which superpositions the state space contains.

### The reflection

The principle is often described as a particle being in two places at once. The
mathematics says something narrower: the state is a vector, and vectors add.
Everything observable about superposition follows from that addition, including the
fact that a second addition can undo it.
