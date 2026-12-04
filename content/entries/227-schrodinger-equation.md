---
id: '227'
slug: schrodinger-equation
title: Schrödinger equation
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
  latex: i\hbar \partial \psi /\partial t = \hat{H}\psi
  source: iħ ∂ψ/∂t = Ĥψ
  confidence: high
  notes: []
symbols:
  - symbol: ψ
    meaning: the wave function, a complex-valued function of position and time
    status: unverified
  - symbol: Ĥ
    meaning: the Hamiltonian operator, which represents the total energy of the system
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant, 1.054571817 times ten to the minus 34 joule seconds
    status: unverified
  - symbol: i
    meaning: the imaginary unit, whose square is minus one
    status: unverified
  - symbol: t
    meaning: time
    status: unverified
  - symbol: ∇²
    meaning: the Laplacian, the sum of second partial derivatives in the three spatial directions
    status: unverified
  - symbol: V
    meaning: the potential energy as a function of position
    status: unverified
  - symbol: m
    meaning: the mass of the particle
    status: unverified
  - symbol: E
    meaning: an energy eigenvalue of the Hamiltonian
    status: unverified
  - symbol: U(t)
    meaning: the operator that carries the state from time zero to time t
    status: unverified
connection: "the rate of change of a quantum state ↔ its energy operator"
payoff: "How a postulated equation governs a complex amplitude, the imaginary unit keeping probability conserved as states rotate"
connections:
  - '225'
  - '102'
  - '236'
sources: []
status: editorial-review
accessibility:
  spoken: The rate at which a quantum state changes in time, multiplied by the imaginary unit and the reduced Planck constant, equals the energy operator applied to that state.
  equations:
    - alt: The Hamiltonian equals minus h bar squared over two m times the Laplacian, plus the potential energy V as a function of position.
      note: the Hamiltonian operator for one particle in a potential
    - alt: The rate of change of the probability density plus the divergence of the probability current equals zero.
      note: local conservation of probability
    - alt: The nth energy equals n squared times pi squared times h bar squared, divided by two times the mass times the well width squared.
      note: infinite square well energies used in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1026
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
    - the four 1926 communications have been checked against the originals, but the bibliography records only the first; the time-dependent equation appears in the fourth communication
    - the Hamilton-Jacobi motivation is taken from secondary accounts and needs a primary-source record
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

Newton’s second law answers where a particle will be. The Schrödinger equation
answers a different question: how a complex number attached to every point of
space changes with time. It is first order in time, so the state now fixes the
state later; it is linear, so sums of solutions are solutions; and it contains the
imaginary unit, so its solutions are rotating phases rather than real vibrations.
Those three properties are the whole of non-relativistic quantum mechanics in
embryo. The equation is a postulate, not a derivation, and everything from the
hydrogen spectrum to the transistor is computed from it.

### The expression

The equation is a linear partial differential equation relating the first time
derivative of $\psi$ to the action of an operator on $\psi$. For one particle in a
potential, that operator is

$$
\hat{H}=-\frac{\hbar^{2}}{2m}\nabla^{2}+V(\mathbf{x}),
$$

the kinetic term plus the potential energy.

Its kind is an equation of motion for the state. It is postulated rather than
derived from classical mechanics. What motivates it is the substitution
$E\to i\hbar\partial/\partial t$ and $\mathbf{p}\to-i\hbar\nabla$ applied to
$E=p^{2}/2m+V$, and that substitution is a heuristic: it fixes the equation only up
to terms that vanish on plane waves. The conditions are non-relativistic speeds, a
fixed number of particles, and a Hermitian Hamiltonian, which keeps the energies
real. When $V$ does not depend on time, separation of variables gives
$\hat{H}\psi=E\psi$, the time-independent form whose solutions are the stationary
states.

### The meaning

The Hamiltonian generates time translation. In classical mechanics the same
function generates the flow through Hamilton’s equations; in quantum mechanics it
acts on the state, and the factor $i\hbar$ converts a generator into a rate of
change. Because $\hat{H}$ is Hermitian, its eigenvalues are real and the operator
$U(t)=\exp(-i\hat{H}t/\hbar)$ is unitary, so the norm of the state is preserved.

The conservation is local as well as global. With probability density
$\rho=|\psi|^{2}$ and current $\mathbf{j}=(\hbar/m)\operatorname{Im}(\psi^{*}\nabla\psi)$,
the equation implies

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf{j}=0,
$$

so probability flows from place to place instead of appearing or disappearing.

### The symbols

$i$ is the imaginary unit. $\hbar$ is the reduced Planck constant,
$1.054571817\times10^{-34}$ joule seconds. $\psi$ is complex-valued and defined
over space; $|\psi|^{2}$ is a probability density, not a probability. $\hat{H}$ is a
linear operator built from the momentum operator $\hat{\mathbf{p}}=-i\hbar\nabla$
and the potential $V$; the hat marks an operator, and dropping it is a convention
rather than a different object. $\nabla^{2}$ is the Laplacian, $m$ the mass, $E$ an
eigenvalue of $\hat{H}$ in the time-independent case, and $U(t)$ the evolution
operator. The symbols $\rho$ and $\mathbf{j}$ denote the density and current of the
previous paragraph.

### The discovery

Erwin Schrödinger published the equation in a series of papers in 1926 under the
title “Quantisierung als Eigenwertproblem”, quantisation as an eigenvalue problem.
He came to it from de Broglie’s matter waves and from the Hamilton–Jacobi form of
classical mechanics, and he first read $\psi$ as a distribution of charge rather
than as an amplitude. Werner Heisenberg’s matrix mechanics had appeared in 1925 and
looked like a different theory; the two were shown to be equivalent in 1926. Max
Born supplied the probability interpretation in the same year. Schrödinger shared
the 1933 Nobel Prize with Paul Dirac, whose relativistic equation followed in 1928.
The sequence of papers and the extent of Schrödinger’s own interpretive views need
primary sources.

### The insight

The equation says that energy generates time translation, written so that the
generator is Hermitian. A Hermitian operator has real eigenvalues and generates a
unitary one-parameter group; the relevant theorem is Stone’s. Once $\hat{H}$ is
fixed by the physics of the system, the form of the evolution follows from the
requirement that the inner product be preserved. The imaginary unit is not
decoration. Without it the exponential of a Hermitian operator would not be
unitary, the norm would drift, and probability would leak away. With it, the
generator is the observable energy and the flow is a rotation in Hilbert space.

### The demonstration

Take a free particle and a plane wave $\psi=\exp(i(kx-\omega t))$. The left side is
$i\hbar(-i\omega)\psi=\hbar\omega\psi$. The right side, with $V=0$, is
$-(\hbar^{2}/2m)(ik)^{2}\psi=(\hbar^{2}k^{2}/2m)\psi$. The equation holds for every
$x$ and $t$ only if $\hbar\omega=\hbar^{2}k^{2}/2m$, which is the non-relativistic
energy–momentum relation with $E=\hbar\omega$ and $p=\hbar k$. This does not derive
the equation, but it shows that the equation, the Planck relation and the de
Broglie relation are consistent. For an electron with wavelength 0.50 nanometres,
$k=1.2566\times10^{10}$ per metre, $p=1.3252\times10^{-24}$ kilogram metres per
second, and $E=p^{2}/2m=9.639\times10^{-19}$ joules, or 6.016 electronvolts. Then
$\omega=E/\hbar=9.141\times10^{15}$ radians per second, and $\hbar\omega$ returns
6.016 electronvolts.

Confine the particle to $0\le x\le L$ between infinite walls. The solutions vanish
at both walls, which allows only those half-wavelengths that fit a whole number of
times into $L$, and the energies are

$$
E_n=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}}.
$$

With $L=1$ nanometre, $E_1=0.376$ electronvolts, $E_2=1.504$ and $E_3=3.384$. The
transition from $n=2$ to $n=1$ releases 1.128 electronvolts, a photon of 1099
nanometres. Shrinking the well to 0.2 nanometres multiplies every level by 25,
which puts the ground state at 9.40 electronvolts, the scale of chemical binding.

Finally, the norm is conserved. Differentiating $\int|\psi|^{2}\,dx$ gives
$\int(\psi^{*}\partial_t\psi+\psi\,\partial_t\psi^{*})\,dx$. Substituting the
equation and its conjugate turns the integrand into
$(i/\hbar)\bigl(\psi(\hat{H}\psi)^{*}-\psi^{*}\hat{H}\psi\bigr)$, and Hermiticity
makes the bracket vanish. The steps are differentiate, substitute, and use the
symmetry of the operator; no boundary term survives for a normalisable state.

### The significance

Every quantitative prediction about atoms, molecules and solids comes from this
equation or an approximation to it. Molecular orbital theory, band structure and
the calculation of reaction rates all begin with a Hamiltonian. The scanning
tunnelling microscope measures the exponential tail of $\psi$ inside a barrier, so
its vertical resolution is a measurement of a decay constant that the equation
supplies. The linearity of the equation is what makes superposition a principle
rather than an accident, and its non-relativistic character is what Dirac repaired
in 1928, a repair that predicted antimatter.

### The connections

**[225](#w225)** supplies $E=\hbar\omega$, which becomes the eigenvalue condition: a
stationary state of energy $E$ carries the phase factor $\exp(-iEt/\hbar)$.
**[102](#w102)** is the eigenvalue equation itself, and the time-independent
Schrödinger equation is that equation with $\hat{H}$ as the operator. **[236](#w236)**
reformulates the same evolution as a sum over paths, with each path weighted by
$\exp(iS/\hbar)$.

### The reflection

The equation does not say what a measurement will find. It says how the amplitude
that governs the probabilities changes between measurements, and it makes the
energy of the system the thing that moves that amplitude along. Whether the
amplitude describes a physical field or a state of knowledge is a question the
equation leaves open.
