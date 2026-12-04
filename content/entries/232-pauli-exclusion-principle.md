---
id: '232'
slug: pauli-exclusion-principle
title: Pauli exclusion principle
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
  latex: '\Psi(\ldots,x_i,\ldots,x_j,\ldots)=-\Psi(\ldots,x_j,\ldots,x_i,\ldots)'
  source: no two identical fermions share the same complete quantum state
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: ψ
    meaning: the two-particle wavefunction, a function of the coordinates of both particles
    status: unverified
  - symbol: x₁, x₂
    meaning: the position and spin labels of the first and second particle
    status: unverified
  - symbol: φ_a, φ_b
    meaning: one-particle states labelled by the quantum numbers a and b
    status: unverified
  - symbol: a, b
    meaning: complete sets of one-particle quantum numbers, including spin projection
    status: unverified
  - symbol: n, ℓ, m_ℓ
    meaning: the principal, orbital and magnetic quantum numbers of a one-electron state
    status: unverified
  - symbol: m_s
    meaning: the spin projection quantum number, equal to plus or minus one half for an electron
    status: unverified
  - symbol: E_F
    meaning: the Fermi energy, the energy of the highest occupied one-particle state at zero temperature
    status: unverified
  - symbol: n_e
    meaning: the number density of conduction electrons in a metal
    status: unverified
connection: "a sign under particle exchange ↔ the filling of shells and the volume of matter"
payoff: "Why exclusion is a fact about determinants: two identical rows make the wavefunction vanish, no dynamics needed"
connections:
  - '233'
  - '227'
  - '245'
sources: []
status: editorial-review
accessibility:
  spoken: No two identical fermions may occupy the same complete quantum state, where a complete state specifies every quantum number of the particle, including its spin projection.
  equations:
    - alt: The two-particle wavefunction equals one over the square root of two, times the product of phi a at x one and phi b at x two, minus the product of phi b at x one and phi a at x two.
      note: antisymmetric two-particle wavefunction
  status: auto
editorial:
  imported: false
  word_count: 1070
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
    - the reproduction of the periodic table ignores the Madelung ordering rule, which needs its own treatment
    - the stability-of-matter and white-dwarf claims need a mathematical-physics and astrophysics review
    - claim c3 now carries basis pauli1925; the antisymmetry claims c1–c2 rest on Heisenberg’s and Dirac’s 1926 papers and Slater’s 1929 determinant paper, recorded as heisenberg1926, dirac1926 and slater1929 (added 2026-11-27)
    - the copper Fermi energy of claim c4 is standard tabulated data (Ashcroft and Mermin, Solid State Physics, Table 2.1, gives 7.00 eV); recorded as ashcroft1976, and the white-dwarf claim c5 as fowler1926 (Monthly Notices of the Royal Astronomical Society 87, 114–122)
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

Carbon has six electrons. Two fill the lowest orbital, and the remaining four
occupy the second shell and give carbon its four bonds. Electrostatics alone does not
dictate that arrangement. Two electrons repel each other, but repulsion would not
prevent both from sitting in the lowest orbital, and it produces no shells.

What produces the shells is a rule about identity. Electrons are indistinguishable,
and the wavefunction of a system of electrons must change sign when two are
exchanged. Applied to the available states, that requirement forbids double
occupancy and forces the filling pattern chemistry observes.

### The expression

The expression is a statement, not a formula: no two identical fermions share the
same complete quantum state.

“Identical” means of the same species: two electrons, two protons, two atoms of
the same isotope. An electron and a muon are not identical. “Fermions” names the
particles of half-integer spin; entry 233
explains why that class obeys exclusion. “Complete quantum state” means a full
specification of the one-particle state, including spin projection. Two electrons
may share an orbital if their spin projections differ.

The mathematical form is a symmetry condition on the many-particle wavefunction.
For two particles the allowed functions are antisymmetric under exchange; for $N$
particles the wavefunction changes sign under every transposition of two labels.

### The meaning

The mental model is a list of boxes. Each one-particle state is a box, and a
fermion may occupy a box once or not at all; a boson may occupy it any number of
times. The world becomes a filling problem: put the particles in the lowest
available boxes, subject to the rule, and read off the pattern.

The rule is not a force. It exerts no push and appears in no force law; it
constrains which wavefunctions are allowed. Its dynamical effects come from
kinetic energy. Squeeze a gas of fermions into a smaller volume and the filled
boxes rise in energy. That costs pressure, and the pressure exists at zero
temperature.

### The symbols

$\psi$ is the two-particle wavefunction, a function of the coordinates $x_1$ and
$x_2$. $\phi_a$ and $\phi_b$ are one-particle states labelled by the quantum
numbers $a$ and $b$, which may include spin. $n$, $\ell$ and $m_\ell$ are the
principal, orbital and magnetic quantum numbers, and $m_s$ is the spin projection.
$E_F$ is the Fermi energy and $n_e$ the conduction-electron density.

### The discovery

Pauli proposed the rule in 1925, trying to explain why atomic shells close at
particular numbers. His statement used the four quantum numbers of an electron in
an atom: no two electrons may agree in all four.

The phrasing in terms of wavefunction symmetry came with the new mechanics.
Heisenberg’s treatment of helium in 1926 and Dirac’s paper of the same year on
many-electron systems imposed antisymmetry on the wavefunction, and the
determinant form, now named after Slater, made the bookkeeping mechanical. Edmund
Stoner had proposed in 1924 that a subshell with orbital quantum number $\ell$
holds $2(2\ell+1)$ electrons; Pauli’s rule supplied the reason.

Why fermions obey the rule had to wait for relativistic theory: the spin–statistics
theorem of 1940, the subject of entry 233. The
attributions above were checked against the recorded works on 2026-11-27 and stand.

### The insight

Antisymmetrisation is a determinant. For $N$ particles occupying states
$\phi_1,\dots,\phi_N$, the correctly antisymmetrised wavefunction is the
determinant of the matrix whose $i$-th row is $\phi_i$ evaluated at the
coordinates of the $j$-th particle. A determinant with two identical rows is
zero. Exclusion is therefore a fact about linear dependence, not a dynamical
effect.

The determinant also explains correlations that appear without interaction.
Expand it and the wavefunction is a sum of products with alternating signs. Two
electrons with the same spin cannot be at the same point, because the terms that
would place them there cancel. The region of reduced probability around each
electron is the exchange hole, or Fermi hole, which keeps same-spin electrons
apart.

### The demonstration

Start with two particles in one-particle states $\phi_a$ and $\phi_b$, and
antisymmetrise:

$$
\psi(x_1,x_2)=\frac{1}{\sqrt2}
\bigl(\phi_a(x_1)\phi_b(x_2)-\phi_b(x_1)\phi_a(x_2)\bigr).
$$

If $a=b$ the two terms are equal and $\psi=0$ everywhere: a state with both
particles in the same one-particle state does not exist. If $a\neq b$ the state is
normalised, and exchanging $x_1$ with $x_2$ multiplies it by $-1$.

The same construction for $N$ electrons is a Slater determinant. For two electrons
in the same spatial orbital $\phi$ with opposite spins, the determinant does not
vanish, because the spin labels make the one-particle states different. That is
why helium’s ground state holds two electrons in the $1s$ orbital, one with
$m_s=+1/2$ and one with $m_s=-1/2$.

The counting follows. A subshell of orbital quantum number $\ell$ has $2\ell+1$
values of $m_\ell$ and two spin projections for each, so it holds $2(2\ell+1)$
electrons: $2$ for $s$, $6$ for $p$, $10$ for $d$, $14$ for $f$. A shell of
principal quantum number $n$ holds at most $2n^2$: $2$ for $n=1$, $8$ for $n=2$,
$18$ for $n=3$. The periods of the periodic table are these capacities in filling
order: $2$, then $8$ twice, then $18$ twice, then $32$ twice.

The Fermi energy gives the counting a numerical face. In copper the conduction
electron density is about $8.5\times10^{28}$ per cubic metre. Filling states up to
the Fermi momentum $p_F=\hbar(3\pi^2n_e)^{1/3}$ gives
$E_F=p_F^2/(2m_e)=7.05$ electronvolts, about $82000$ kelvin. The electron gas is
therefore degenerate at room temperature: almost all states below $E_F$ are
filled, and only a thin layer near the surface responds.

### The significance

The periodic table is the most direct consequence: the row lengths and the
chemical behaviour of the groups follow from the capacity $2(2\ell+1)$ and the
filling order. The same counting governs the stability of matter. Dyson showed
that a system of charged bosons has no lower bound on its energy, while the
fermionic case is stable; exclusion is what prevents the electrons in bulk matter
from collapsing into the lowest orbital.

Degeneracy pressure is the astrophysical face of the rule. A white dwarf is
supported against gravity by the pressure of its degenerate electron gas, and a
neutron star by the corresponding pressure of neutrons. The same principle
controls the electrical behaviour of metals and the shell structure of the
nucleus, where protons and neutrons fill separate sets of levels.

### The connections

**[233](#w233)** derives the rule from the spin–statistics theorem, which
identifies half-integer spin as the fermionic case. **[227](#w227)** is the
equation whose multi-particle solutions must be antisymmetrised; the rule is a
condition on those solutions, not a term in the equation. **[245](#w245)** is the
partition function of a fermion gas, whose occupation numbers are restricted to
$0$ and $1$.

### The reflection

The rule is a sign. Nothing in it pushes or pulls, and no force appears in its
statement. Yet the sign is enough to give matter its volume, to arrange the
elements in rows and to hold up a star.
