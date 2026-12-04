---
id: '228'
slug: born-rule
title: Born rule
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
  latex: P(x)=|\psi (x)|^{2},\qquad P(a)=|\langle a|\psi \rangle |^{2}
  source: P = |ψ|²
  confidence: high
  notes:
    - the display has been extended editorially to show the continuous density and discrete-outcome forms side by side; the source string records the compact form alone
symbols:
  - symbol: P
    meaning: a probability density in the continuous case, or a probability for a discrete outcome
    status: unverified
  - symbol: ψ
    meaning: the normalised wave function of the system
    status: unverified
  - symbol: "|ψ|²"
    meaning: the squared modulus of the wave function, equal to psi star times psi
    status: unverified
  - symbol: x
    meaning: position, or the position vector in three dimensions
    status: unverified
  - symbol: d³x
    meaning: the volume element in three-dimensional space
    status: unverified
  - symbol: ⟨a|ψ⟩
    meaning: the inner product of the eigenstate for outcome a with the state, a complex amplitude
    status: unverified
  - symbol: a
    meaning: an eigenvalue of the observable being measured, hence a possible outcome
    status: unverified
  - symbol: φ
    meaning: a relative phase between two amplitudes
    status: unverified
connection: "a complex amplitude ↔ the frequency of an observed outcome"
payoff: "Why probability is the squared length of a projection, phases dropping out of results while still directing interference"
connections:
  - '229'
  - '145'
  - '103'
sources: []
status: editorial-review
accessibility:
  spoken: The probability density of finding the particle at a point is the squared modulus of the wave function there, and the probability of a discrete outcome a is the squared modulus of the inner product of its eigenstate with the state.
  equations:
    - alt: The probability of outcome a equals the squared modulus of the inner product of the eigenstate a with the state psi.
      note: discrete form of the rule used in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1135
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
    - the bibliographic details of Born's 1926 paper are verified, but the exact wording of the footnote that introduced the statistical interpretation still needs the primary text
    - Gleason's theorem has been checked against the 1957 paper (Journal of Mathematics and Mechanics 6, 885-893), which is now recorded in the bibliography (key gleason1957)
    - the entry's account of Gleason's theorem needs a mathematical review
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

A wave function can be negative where it is real and imaginary everywhere else; a
probability can be neither. The Born rule says that the quantity compared with an
observed frequency is the squared modulus, a non-negative real number. That step
discards the phase from the answer while keeping it in the calculation, because
amplitudes add before they are squared. It is the only place in quantum mechanics
where a deterministic equation yields a random outcome, and every prediction the
theory makes passes through it.

### The expression

$P=|\psi|^{2}$ is a probability density, not a probability. In one dimension the
probability of finding the particle in an interval is the integral of $|\psi|^{2}$
over that interval; in three dimensions the volume element is $d^{3}x$, and
$|\psi|^{2}$ carries units of inverse volume. For a discrete observable with
orthonormal eigenstates,

$$
P(a)=\left|\langle a|\psi\rangle\right|^{2}.
$$

Normalisation, the statement that the density integrates to one, is what makes the
numbers add up.

The status of the rule matters. It is a postulate, not a theorem of the formalism,
and attempts to derive it from decision theory or from the structure of entangled
states remain programmes. What can be proved is narrower. Gleason’s theorem shows
that any probability assignment on the projections of a Hilbert space of dimension
three or more, additive on orthogonal families, has this form.

### The meaning

The state is a vector; a measurement basis is a set of orthogonal directions; the
rule projects the vector onto each direction and squares the length. Probability is
therefore geometry, the squared length of a projection. Phase fixes relative
orientation and governs interference, but it cancels from the magnitude of any
single projection. The rule is consistent with a whole basis at once: the squared
lengths of the projections onto a complete orthonormal set sum to the squared
length of the vector. That is Pythagoras in Hilbert space, and it is why the
probabilities add to one.

### The symbols

$P$ is a probability density in the continuous case and a probability in the
discrete case. $\psi$ is the normalised state. $|\psi|^{2}$ means $\psi^{*}\psi$,
the product of the wave function with its complex conjugate. $x$ is position and
$d^{3}x$ the volume element. $\langle a|\psi\rangle$ is the inner product of the
eigenstate belonging to the outcome $a$ with the state; it is a complex number, and
its squared modulus is the probability of that outcome. $\phi$ is a relative phase
between two amplitudes.

### The discovery

Max Born introduced the rule in 1926, in a paper on the quantum mechanics of
collision processes. He was trying to interpret Schrödinger’s wave function, and he
proposed that the square of its amplitude gives the probability of a scattering
outcome. The general statement for any observable followed with Dirac’s
transformation theory and with von Neumann’s formulation of the theory in 1932.
Born received the 1954 Nobel Prize in Physics for the statistical interpretation.
The exact wording of his 1926 proposal, and how far it anticipated the general rule,
need primary-source checking.

### The insight

Why the square rather than the modulus? Probability must be a non-negative real
scalar, and the modulus is already non-negative, so that requirement alone does not
choose. What chooses is additivity over alternatives. If a state is decomposed in
an orthonormal basis, the total probability must be the sum over the parts, and the
assignment with that property, independent of which basis is used, is the squared
norm. Gleason’s theorem turns the argument into a proof for Hilbert spaces of
dimension three or more. Dimension two is the exception: other measures exist, and
extra assumptions are needed to exclude them.

### The demonstration

Take a state $\psi=(1/\sqrt{3})\psi_1+i\sqrt{2/3}\,\psi_2$ with orthonormal
$\psi_1$ and $\psi_2$. The rule gives $P_1=|1/\sqrt{3}|^{2}=1/3$ and
$P_2=|i\sqrt{2/3}|^{2}=2/3$. The factor $i$ does not change the magnitude, so the
phase leaves no trace in this basis, and the two probabilities sum to one.

Change the question. Let $\psi=(\psi_1+e^{i\phi}\psi_2)/\sqrt{2}$ and measure in the
basis $\psi_{\pm}=(\psi_1\pm\psi_2)/\sqrt{2}$. The amplitude for the plus outcome
is $(1+e^{i\phi})/2$, so $P_+=\cos^{2}(\phi/2)$ and $P_-=\sin^{2}(\phi/2)$. At
$\phi=0$ the plus outcome is certain. At $\phi=\pi/3$, $P_+=0.75$ and $P_-=0.25$.
At $\phi=\pi$, $P_+=0$. In the original basis, by contrast, $P_1=P_2=1/2$ for every
value of $\phi$. The state has not changed; only the question asked of it has, and
the phase that was invisible in one basis decides the outcome in another.

A continuous example tests the normalisation. The Gaussian
$\psi(x)=(2\pi\sigma^{2})^{-1/4}\exp(-x^{2}/4\sigma^{2})$ has
$|\psi|^{2}=(2\pi\sigma^{2})^{-1/2}\exp(-x^{2}/2\sigma^{2})$, whose integral over
the line is one. The probability of finding the particle within one standard
deviation of the centre is $\operatorname{erf}(1/\sqrt{2})=0.683$. That number
follows from the density alone and is the same for every Gaussian, however wide.

### The significance

Every quantitative prediction of quantum mechanics passes through this rule:
cross-sections at a collider, the intensities of spectral lines, tunnelling rates,
the readout of a qubit. The discovery of the Higgs boson was a comparison of event
counts with Born-rule predictions, and a quantum computer’s answer is a Born-rule
sample. An experiment that records 1000 events in a channel predicted at
probability 0.1 will see about 100, with a spread near 10, because repeated
measurements are multinomial; the rule fixes the spread as well as the mean. The
rule also has a structural consequence for signalling. Summing the
probabilities over the outcomes at one station removes any dependence on the setting
chosen at the other, which is why entanglement cannot carry a message faster than
light.

### The connections

**[229](#w229)** supplies the amplitudes that the rule squares, and the cross term
in $|a+b|^{2}$ is the whole of interference. **[145](#w145)** gives the axioms a
probability measure must satisfy; the Born rule produces such a measure on the
outcomes of any measurement. **[103](#w103)** guarantees that a Hermitian observable
has an orthonormal eigenbasis, so the projections the rule uses are well defined.

### The reflection

The rule supplies frequencies, not a moment of collapse. Those frequencies are what
experiments count, and no experiment has yet found a deviation from the squared
modulus. Whether the wave function also describes something that happens between
measurements is a question the rule leaves open.
