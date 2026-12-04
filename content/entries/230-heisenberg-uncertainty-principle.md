---
id: '230'
slug: heisenberg-uncertainty-principle
title: Heisenberg uncertainty principle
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
  latex: \Delta x \Delta p \ge \hbar /2
  source: Δx Δp ≥ ħ/2
  confidence: high
  notes: []
symbols:
  - symbol: Δx
    meaning: the standard deviation of position in the state being described
    status: unverified
  - symbol: Δp
    meaning: the standard deviation of momentum in the same state
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant, 1.054571817 times ten to the minus 34 joule seconds
    status: unverified
  - symbol: "[x̂, p̂]"
    meaning: the commutator of the position and momentum operators, equal to i h bar
    status: unverified
  - symbol: σ
    meaning: the width parameter of a Gaussian wave packet, equal to its position spread
    status: unverified
  - symbol: ψ
    meaning: the wave function of the state
    status: unverified
  - symbol: ΔE
    meaning: the standard deviation of energy in a state
    status: unverified
  - symbol: Δt
    meaning: a time scale for change, not an operator standard deviation
    status: unverified
connection: "sharpness in position ↔ spread in momentum"
payoff: "Why the uncertainty bound is a limit on possession rather than on measurement, set by the commutator alone"
connections:
  - '231'
  - '167'
  - '226'
sources: []
status: editorial-review
accessibility:
  spoken: The spread in position multiplied by the spread in momentum is at least the reduced Planck constant divided by two.
  equations:
    - alt: The momentum-space wave function is proportional to e to the power minus sigma squared p squared over h bar squared.
      note: Fourier transform of the Gaussian packet used in the demonstration
    - alt: The momentum spread equals h bar divided by twice the position spread.
      note: minimum-uncertainty width of the Gaussian packet
  status: auto
editorial:
  imported: false
  word_count: 1159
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
    - Weyl’s proof and Robertson’s generalisation need primary-source records; recorded as weyl1928 (Gruppentheorie und Quantenmechanik, first edition, S. Hirzel, Leipzig, 1928) and robertson1929 (Physical Review 34, 163–164)
    - the account of error–disturbance relations is compressed and needs a quantum-optics review
    - claims c1 and c3 now carry bases kennard1927 and heisenberg1927; c2 and c4 remain unsourced (proposals are robertson1929 and mandelstam1945, Journal of Physics USSR 9, 249–254), and the confinement estimate of c5 needs a textbook record (proposal is heisenberg1930, The Physical Principles of the Quantum Theory)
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

An electron confined to a region the size of an atom cannot be at rest. Narrow the
region and its momentum must spread more widely; there is a floor on the product of
the two spreads, fixed at half the reduced Planck constant. The limit is not a
statement about clumsy instruments. It is a statement about what a state can
possess at once, and it is why atoms have a size, why helium stays liquid at
absolute zero, and why a short pulse must contain a range of frequencies.

### The expression

$\Delta x\,\Delta p\ge\hbar/2$ is an inequality, and it is a theorem: it follows
from the commutation relation between position and momentum, under stated
assumptions about the state. $\Delta x$ and $\Delta p$ are standard deviations, not
measurement errors and not ranges. Both are computed in the same state, so the
inequality compares two properties of one preparation.

The general form, due to Robertson, is
$\Delta A\,\Delta B\ge\frac{1}{2}|\langle[A,B]\rangle|$ for any two observables. For
position and momentum the commutator is $[\hat{x},\hat{p}]=i\hbar$, so the right side
is $\hbar/2$ for every state. The bound is state-independent, which is why the
relation is quoted as a universal constant rather than as a property of a particular
apparatus.

The energy–time relation has a different status. Time is a parameter in quantum
mechanics, not an operator with a commutator, so $\Delta t$ must be defined as a
lifetime or a time scale for change. The precise version is the Mandelstam–Tamm
inequality, and it is not the same statement as the position–momentum bound.

### The meaning

Position and momentum are Fourier conjugates. A function narrow in $x$ has a broad
transform in $k$, and the inequality is the quantitative form of that bandwidth
theorem. The physics enters because the state is a function of position and the
momentum operator is a derivative, so the width of the transform is the width of the
momentum distribution. Nothing in the statement refers to observation. A narrow wave
packet is a superposition of many momenta, and that is all the inequality says.

### The symbols

$\Delta x$ and $\Delta p$ are standard deviations,
$\sqrt{\langle x^{2}\rangle-\langle x\rangle^{2}}$ and the same for $p$. $\hbar$ is
the reduced Planck constant. $[\hat{x},\hat{p}]$ is the commutator
$\hat{x}\hat{p}-\hat{p}\hat{x}$. $\sigma$ is the width parameter of a Gaussian wave
packet and equals $\Delta x$ for that state. $\Delta E$ and $\Delta t$ denote an
energy spread and a time scale, with the caveat of the previous section.

### The discovery

Werner Heisenberg stated the relation in 1927, in a paper that argued from thought
experiments about measurement: to locate an electron you must scatter light from it,
and the light transfers an uncontrolled momentum. The argument is heuristic, and its
details depend on the instrument imagined. The inequality itself was proved in the
same period by Earle Kennard and by Hermann Weyl, as a statement about the spreads of
a state rather than about disturbance. Howard Robertson generalised it to arbitrary
observables in 1929.

The distinction still matters. Heisenberg’s microscope concerns what a measurement
does to a system; the proved inequality concerns what a state contains. Later work
made the error–disturbance version precise, but the textbook inequality is the
state-spread version. The historical sequence needs primary sources.

### The insight

The commutator is the source. Two observables that commute can be simultaneously
sharp, because they share an eigenbasis. Two that do not commute cannot, and the
commutator measures the obstruction. For position and momentum the commutator is a
constant multiple of the identity, so the obstruction is the same for every state and
no preparation can reduce the bound. The Gaussian saturates it, which is why the
coherent states of the harmonic oscillator, including its ground state, sit exactly
on the floor.

### The demonstration

Take a Gaussian packet
$\psi(x)=(2\pi\sigma^{2})^{-1/4}\exp(-x^{2}/4\sigma^{2})$. Its squared modulus is a
Gaussian of standard deviation $\sigma$, so $\Delta x=\sigma$. The Fourier transform
is another Gaussian,

$$
\tilde{\psi}(p)\propto\exp\!\left(-\frac{\sigma^{2}p^{2}}{\hbar^{2}}\right),
$$

whose squared modulus has standard deviation $\hbar/(2\sigma)$. Therefore

$$
\Delta p=\frac{\hbar}{2\sigma},
$$

and the product $\Delta x\,\Delta p=\sigma\cdot\hbar/(2\sigma)=\hbar/2$ exactly. The
Gaussian is the state that attains the bound.

The numbers show what the bound costs. For $\sigma=1.0$ nanometre,
$\Delta p=5.27\times10^{-26}$ kilogram metres per second, and the mean kinetic
energy of a packet at rest is $\Delta p^{2}/2m=1.53\times10^{-21}$ joules, or 9.5
millielectronvolts. Squeezing the packet to 0.05 nanometres raises the momentum
spread to $1.05\times10^{-24}$ and the energy to $6.10\times10^{-19}$ joules, 3.81
electronvolts, the scale of chemical binding. An electron cannot be confined to a
tenth of a nanometre without paying electronvolts, and the size of an atom is the
compromise between that cost and the Coulomb attraction.

A diffraction experiment shows the same scale in another apparatus. A slit of width
100 micrometres passes light of 500 nanometres into a spread of angles of order
$\lambda/a=5.0\times10^{-3}$ radians, and the momentum spread is of order $h/a$.
That is the Fourier relation again, and it is a check on the magnitude of the effect
rather than a derivation of the inequality.

### The significance

Atomic size and stability follow. An electron falling towards a nucleus would
localise, and localising raises its momentum and its kinetic energy; the balance
between that cost and the Coulomb attraction sets the Bohr radius, 0.053 nanometres.
Zero-point energy follows the same way. Helium remains liquid at zero pressure down
to absolute zero because the zero-point motion of its atoms is comparable to the weak
attraction between them, so no crystal forms.

In measurement, squeezed light used in gravitational-wave detectors reduces the
uncertainty in one quadrature at the expense of the other, and the trade is this
inequality at work.

### The connections

**[231](#w231)** states the commutator $[\hat{x},\hat{p}]=i\hbar$ from which the
bound follows. **[167](#w167)** gives the Fourier transform whose bandwidth property
is the mathematical content of the inequality. **[226](#w226)** turns a spread in
momentum into a spread in de Broglie wavelengths, so a localised particle has no
single wavelength to speak of.

### The reflection

The inequality is not a limit on measurement. It is a limit on possession: a state
cannot hold a sharp position and a sharp momentum at once, and the shortfall is fixed
by the commutator rather than by the skill of the observer. Making one sharper makes
the other broader in the same state, before any instrument is switched on.
