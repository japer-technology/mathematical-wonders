---
id: '239'
slug: higgs-mechanism
title: Higgs mechanism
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
  latex: 'M=g\,\langle\phi\rangle'
  source: spontaneous symmetry breaking + Higgs field ⇒ masses
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: φ
    meaning: the scalar field, a complex doublet with four real components in the electroweak theory
    status: unverified
  - symbol: 'V(φ)'
    meaning: the scalar potential, whose shape decides whether the vacuum breaks the symmetry
    status: unverified
  - symbol: μ²
    meaning: the coefficient of the quadratic term in the potential; negative in the broken vacuum
    status: unverified
  - symbol: λ
    meaning: the quartic self-coupling of the scalar field
    status: unverified
  - symbol: v
    meaning: the vacuum expectation value of the scalar field, 246.22 GeV
    status: unverified
  - symbol: g
    meaning: the SU(2) gauge coupling
    status: unverified
  - symbol: g′
    meaning: the U(1) hypercharge gauge coupling
    status: unverified
  - symbol: W±, Z
    meaning: the massive gauge bosons of the weak interaction
    status: unverified
  - symbol: h
    meaning: the physical Higgs boson, the radial excitation of the scalar field
    status: unverified
  - symbol: θ_W
    meaning: the weak mixing angle, with tangent equal to the ratio of the two gauge couplings
    status: unverified
connection: "a symmetry of the equations ↔ a property of the vacuum"
payoff: "How mass can arise from the vacuum choosing a direction, with Goldstone modes becoming polarisations in exact bookkeeping"
connections:
  - '234'
  - '238'
  - '240'
sources: []
status: editorial-review
accessibility:
  spoken: Spontaneous symmetry breaking in a gauge theory with a scalar field gives the gauge bosons mass, because the vacuum chooses a direction and the would-be Goldstone modes become their longitudinal polarisations.
  equations:
    - alt: The potential is mu squared times the modulus of phi squared, plus lambda times the modulus of phi to the fourth. Its minimum sits at the modulus of phi equal to v over root two, with v equal to the square root of minus mu squared over lambda.
      note: scalar potential and its minimum
    - alt: The mass-squared matrix is v squared over four times the two-by-two matrix with entries g squared, minus g g prime, minus g g prime and g prime squared. Its eigenvalues are the Z mass squared and zero.
      note: neutral gauge-boson mass matrix
  status: auto
editorial:
  imported: false
  word_count: 1172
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
    - the numerical values in the demonstration are a reconstruction from measured masses, not a prediction, and scheme dependence of the couplings is not treated
    - the metastability estimate depends on the top quark mass and on higher-order corrections not reviewed here
    - the bib needs guralnik1964, anderson1963, pdg2022 and degrassi2012 keys; the naming convention still rests on secondary accounts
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

A gauge symmetry forbids mass. The photon is massless because a term
$m^2A_\mu A^\mu$ is not invariant under
$A_\mu\mapsto A_\mu+\partial_\mu\alpha$, and the same prohibition covers the
$W$ and $Z$ bosons of the weak interaction. Yet they weigh 80.377 and 91.188
GeV, roughly a hundred times the proton. The resolution is not to break the
symmetry in the equations but to hide it in the vacuum: the ground state does
not share the symmetry of the Lagrangian. The mechanism also requires a scalar
boson, found in 2012 at 125 GeV.

### The expression

The entry’s line is a proposition, not an equation. It quantifies over a gauge
theory with a scalar field whose potential has a ring of degenerate minima
away from zero, coupled to the gauge bosons. Under those conditions the vacuum
selects one point on the ring, gauge bosons coupled to the broken generators
acquire a mass proportional to the field’s expectation value, and the would-be
Goldstone bosons become their longitudinal polarisations. In the electroweak
theory the group is $SU(2)\times U(1)$ and the scalar is a complex doublet.
The statement is a mechanism rather than a theorem about nature: its abelian
version can be proved, while its application to the electroweak theory is a
model confirmed by experiment.

### The meaning

Before any measurement the potential has a circle of lowest points and none is
preferred. The field must sit somewhere, and any choice breaks the symmetry.
Physics is then organised around the choice: displacements along the circle
cost no energy at long wavelength, while displacements across it cost energy.
A gauge field coupled to the resulting current cannot stay massless, because
its longitudinal polarisation is the Goldstone mode in disguise. Mass is the
energy stored in the configuration that polarisation requires, not a substance
added to the particle.

### The symbols

$\phi$ is the scalar field, a complex doublet with four real components in the
electroweak theory. $V(\phi)=\mu^2|\phi|^2+\lambda|\phi|^4$ is its potential,
with $\mu^2<0$ and $\lambda>0$; $v=\sqrt{-\mu^2/\lambda}$ is the vacuum
expectation value. The couplings are $g$ for $SU(2)$ and $g^{\prime}$ for
$U(1)$. $W^\pm$ and $Z$ are the massive gauge bosons, $h$ the surviving
scalar, and $\theta_W$ the weak mixing angle with $\tan\theta_W=g^{\prime}/g$.
The Fermi constant $G_F$ fixes $v$ through $v=(\sqrt{2}G_F)^{-1/2}$.

### The discovery

Three groups published the idea in 1964: Robert Brout with François Englert,
Peter Higgs, and Gerald Guralnik with Carl Hagen and Tom Kibble. Higgs’s paper
is the one that also noted the surviving scalar. The physics had an earlier
condensed-matter version: Philip Anderson argued in 1963 that a superconductor
gives its gauge field an effective mass, and the Meissner effect is the
phenomenon. The name “Higgs mechanism” is a community convention, not a
verdict on priority; the 2013 Nobel Prize went to Englert and Higgs. This
account rests on secondary sources and needs primary records.

### The insight

Goldstone’s theorem says that a spontaneously broken continuous global
symmetry produces a massless scalar for each broken generator. Gauged, those
scalars do not appear in the spectrum, and the reason is bookkeeping. A
massless gauge boson has two polarisations; a massive one has three; a complex
scalar has two real components. Before: $2+2=4$. After: $3+1=4$. The would-be
Goldstone mode becomes the third polarisation, and the remaining component is
the Higgs boson. The symmetry survives in the Lagrangian and in the algebra of
observables; what fails is the invariance of the vacuum. That distinction is
the content of the word “spontaneous”.

### The demonstration

In the abelian model a complex scalar of charge one couples to a $U(1)$ field.
Its potential is

$$
V(\phi)=\mu^2|\phi|^2+\lambda|\phi|^4,\qquad
|\phi|_{\min}=\frac{v}{\sqrt{2}},\qquad
v=\sqrt{-\frac{\mu^2}{\lambda}}.
$$

Write $\phi=(v+\rho)e^{i\xi}/\sqrt{2}$. The kinetic term $|D_\mu\phi|^2$
contains $\frac{1}{2}(gv)^2A_\mu A^\mu$, so the gauge boson acquires mass
$gv$; the phase $\xi$ drops out of the potential and supplies the longitudinal
polarisation; the radial field $\rho$ has mass $\sqrt{2\lambda}\,v$. The same
algebra, with the doublet normalisation of the electroweak theory, produces
the factor of two in $m_W=gv/2$. The numbers then follow from measured masses,
in a reconstruction rather than a prediction. The Fermi constant gives
$v=246.22$ GeV. The measured $W$ mass, 80.377 GeV, gives $g=2m_W/v=0.6529$.
The measured $Z$ mass, 91.188 GeV, fixes $g^{\prime}=0.3498$ through the
neutral mass matrix

$$
\mathcal{M}^2=\frac{v^2}{4}
\begin{pmatrix} g^2 & -gg^{\prime}\\ -gg^{\prime} & g^{\prime2}\end{pmatrix},
$$

whose eigenvalues are $8315.178$ and $0$ GeV²: the $Z$ at 91.188 GeV and a
photon that stays massless because the determinant vanishes. The measured
Higgs mass, 125.25 GeV, gives $\lambda=m_h^2/(2v^2)=0.1294$ and
$\mu^2=-\lambda v^2=-(88.57\ \text{GeV})^2$, so the potential at its minimum
is $-1.189\times10^{8}$ GeV⁴. The second derivative of the potential at that
minimum is $2\lambda v^2$, which is exactly $m_h^2$: the measured scalar mass
and the measured $v$ leave no freedom in $\lambda$. The count of degrees of
freedom is four before and four after: two polarisations plus two scalar
components become three plus one.

### The significance

The mechanism made the electroweak theory calculable, and its predictions were
met: the $W$ and $Z$ were found at CERN in 1983 with the masses the theory
required, and the scalar was found at 125 GeV in 2012. Precision measurements
of $Z$ couplings had already constrained the scalar’s mass before it was seen.
Two problems remain open. Why the scalar mass is so far below the Planck scale
is the hierarchy problem, with no accepted answer. And with the measured
couplings the quartic term runs to negative values near $10^{10}$ GeV, which
makes the vacuum metastable rather than stable, a calculation subject to
theoretical uncertainties.

### The connections

**[238](#w238)**, Yang–Mills theory, describes the massless gauge bosons that
the mechanism has to make heavy. **[240](#w240)**, the Standard Model
Lagrangian, contains the scalar sector as one of its parts and the Yukawa
couplings through which the same field gives fermions mass. **[234](#w234)**,
the Dirac equation, supplies the mass term $m\bar\psi\psi$ that a Yukawa
coupling reproduces once $\phi$ acquires its expectation value.

### The reflection

The mechanism does not add mass to a theory that lacked it. It changes what
the vacuum is, and mass follows from the change. That is why one Lagrangian
can describe a world of massless gauge bosons and a world of heavy ones: the
difference lies not in the equations but in which of their solutions we
inhabit.
