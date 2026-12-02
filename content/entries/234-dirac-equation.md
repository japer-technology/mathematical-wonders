---
id: '234'
slug: dirac-equation
title: Dirac equation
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
  latex: '(i\gamma ^\mu \partial _\mu -m)\psi =0'
  source: '(iγ^μ∂_μ-m)ψ=0'
  confidence: high
  notes: []
symbols:
  - symbol: γ^μ
    meaning: the four Dirac matrices, which anticommute according to the Minkowski metric
    status: verified
  - symbol: ∂_μ
    meaning: the four-gradient, the derivative with respect to the spacetime coordinate x to the mu
    status: verified
  - symbol: ψ
    meaning: the four-component Dirac spinor
    status: verified
  - symbol: m
    meaning: the mass of the particle described by the field
    status: verified
  - symbol: i
    meaning: the imaginary unit, whose square is minus one
    status: verified
  - symbol: x^μ
    meaning: the spacetime coordinate, with time as the zeroth component
    status: verified
  - symbol: η^{μν}
    meaning: the Minkowski metric, with signature plus minus minus minus
    status: verified
  - symbol: α, β
    meaning: the matrices of Dirac’s original form, related to the gamma matrices by gamma zero equals beta and gamma i equals beta alpha i
    status: verified
  - symbol: g
    meaning: the gyromagnetic ratio, equal to two for the Dirac equation at lowest order
    status: verified
connection: "a first-order wave equation ↔ spin and antimatter"
payoff: "How little freedom relativity leaves an equation: the matrix dimension is where the new physics has to live"
connections:
  - '235'
  - '233'
  - '213'
sources:
  - dirac1928a
  - dirac1928b
  - dirac1931
  - anderson1933
  - codata2022
status: editorial-review
accessibility:
  spoken: Open bracket i gamma mu, the derivative with respect to x mu, minus the mass, close bracket, applied to the four-component spinor psi, equals zero, in units where h bar and the speed of light are one.
  equations:
    - alt: The product of i gamma mu partial mu with itself equals minus one half of the anticommutator of gamma mu and gamma nu, times the second derivative, which reduces to minus the wave operator when the anticommutator equals twice the metric.
      note: shows why the gamma matrices must anticommute
    - alt: Applying the Dirac operator and its conjugate gives minus the wave operator plus m squared, acting on psi, which vanishes when the Dirac equation holds.
      note: each component satisfies the Klein-Gordon equation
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
    - Dirac’s two 1928 papers, the 1930 sea paper (Proc. R. Soc. A 126, 360–365), the 1931 anti-electron paper and Anderson’s 1933 positron paper were checked against publisher records and secondary accounts; a bibliography entry for the 1930 sea paper is proposed
    - the electron g-factor 2.00231930436 and the anomaly (g−2)/2 = 0.00116 are the CODATA 2022 values (codata2022); the body’s sentence mislabelled the anomaly as the difference; it now distinguishes g minus 2 equals 0.00232 from the anomaly (g minus 2) over 2 equals 0.00116 (fixed on 2026-11-27)
    - the plane-wave numbers (1.123 MeV, 0.612 MeV, 0.890c) and the squaring of the Dirac operator were recomputed and match
    - the natural-units convention and metric signature are stated in prose, because the expression itself does not encode them
    - the derivation of g equals two from the nonrelativistic limit is summarised rather than carried out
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

Schrödinger’s equation is first order in time and second order in space. Relativity
treats time and space as coordinates of one object, and an equation that
distinguishes them cannot be Lorentz invariant in any transparent way. Replacing the
kinetic energy by its relativistic expression gives the Klein–Gordon equation,
which is second order in time and whose conserved density is not positive.

Dirac looked for an equation first order in time and first order in space, whose
solutions would have a positive conserved density. The square root of a sum of
squares is not a polynomial, and taking it seriously forces the coefficients to be
matrices. The matrices turned out to carry spin, and their eigenvalues turned out to
carry antimatter.

### The expression

The equation is a linear first-order partial differential equation for a
four-component field. In the form displayed, units are chosen so that $\hbar=1$ and
$c=1$; restoring them gives $(i\hbar\gamma^\mu\partial_\mu-mc)\psi=0$. The index
$\mu$ runs from $0$ to $3$, $\partial_\mu$ is the derivative with respect to the
spacetime coordinate $x^\mu$, and the repeated index is summed.

The $\gamma^\mu$ are four constant $4\times4$ matrices, not numbers. They satisfy
$\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$, where $\eta$ is the Minkowski metric
with signature $(+,-,-,-)$. $\psi$ is a four-component spinor and $m$ is the mass.
The equation is therefore a system of four coupled equations, and its solutions are
vectors in a four-dimensional space that mixes under Lorentz transformations.

The equation describes a free particle. Coupling to electromagnetism replaces
$\partial_\mu$ with $\partial_\mu+ieA_\mu$, the minimal substitution.

### The meaning

The Dirac operator is a square root of the wave operator. Squaring a first-order
operator produces a second-order one, and the cross terms cancel when the gamma
matrices anticommute. The equation is first order, its square is the Klein–Gordon
equation, and every component of $\psi$ satisfies the relativistic wave equation.

The four components are not four particles. Two describe the spin states of the
particle, and two describe the spin states of its antiparticle. Spin is not inserted
by hand; it comes from the representation theory of the Lorentz group, because the
smallest objects that transform consistently under boosts and rotations are
spinors.

### The symbols

$\gamma^\mu$ are the four Dirac matrices, obeying
$\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$. $\partial_\mu$ is the four-gradient.
$\psi$ is the Dirac spinor, $m$ the mass, and $i$ the imaginary unit.
$x^\mu=(ct,\mathbf{x})$ is the spacetime coordinate and $\eta^{\mu\nu}$ the metric.
$\alpha$ and $\beta$ are the matrices of Dirac’s original form, with
$\gamma^0=\beta$ and $\gamma^i=\beta\alpha^i$, and $g$ is the gyromagnetic ratio.

### The discovery

Dirac published the equation in 1928, in two papers in the Proceedings of the Royal
Society; he was twenty-five when the first appeared. The equation gave the electron
a spin of one-half and a magnetic moment with $g=2$, neither put in by hand, and it
gave the hydrogen spectrum its fine structure.

The negative-energy solutions appeared at once and were not welcome. Dirac spent two
years on them, proposing in 1930 that the filled negative-energy states form a sea
and that a hole in the sea is a positive particle. Identifying the hole with the
proton failed on mass grounds, and by 1931 he had predicted a particle with the
electron’s mass and the opposite charge. The positron was found in 1932. The
publication details above were checked against the recorded works on
2026-11-27.

### The insight

The central idea is that the Clifford algebra is forced. Suppose the equation is to
be first order, of the form $i\gamma^\mu\partial_\mu\psi=m\psi$. Applying the
operator twice must give the Klein–Gordon equation, because a free particle
satisfies $E^2=p^2+m^2$. The product of the operator with itself is

$$
(i\gamma^\mu\partial_\mu)(i\gamma^\nu\partial_\nu)
=-\tfrac12\{\gamma^\mu,\gamma^\nu\}\partial_\mu\partial_\nu,
$$

so the cross terms cancel only if the anticommutator is proportional to the metric.
The gamma matrices are the smallest matrices that satisfy the requirement, and their
dimension fixes the number of components of the field.

The same algebra fixes the spin. The commutator
$\sigma^{\mu\nu}=\tfrac{i}{2}[\gamma^\mu,\gamma^\nu]$ generates Lorentz
transformations on the spinor, and its eigenvalues are the spin-½ representation.

### The demonstration

Apply the operator and its conjugate to a solution:

$$
(i\gamma^\mu\partial_\mu-m)(i\gamma^\nu\partial_\nu+m)\psi
=-\bigl(\eta^{\mu\nu}\partial_\mu\partial_\nu+m^2\bigr)\psi
=-(\Box+m^2)\psi .
$$

If the Dirac equation holds, the left side vanishes, so $(\Box+m^2)\psi=0$. Each
component of the spinor obeys the Klein–Gordon equation, and the Dirac equation is a
consistent first-order refinement of it.

A plane wave $\psi=u\,e^{-ip\cdot x}$ turns the equation into
$(\gamma^\mu p_\mu-m)u=0$. Multiplying by $(\gamma^\nu p_\nu+m)$ gives
$(p^2-m^2)u=0$, so $p^2=m^2$, which is $E^2=p^2c^2+m^2c^4$ in ordinary units.

The numbers follow. For an electron at rest the two energies are $\pm0.511$
megaelectronvolts. For a momentum of $1.000$ MeV/$c$, the energy is
$\sqrt{1.000^2+0.511^2}=1.123$ MeV, a kinetic energy of $0.612$ MeV and a speed of
$0.890c$. The negative branch is not an artefact to be discarded; it is the subject
of entry 235.

The magnetic moment is the sharpest quantitative success. In the nonrelativistic
limit the equation reduces to the Pauli equation for a two-component spinor, with a
magnetic moment $\mu=(e/m)S$, which is $g=2$ in the standard notation. The measured
value for the electron is $g=2.00231930436$. The difference from 2 is
$0.00232$, and half of that, $0.00116$, is the
anomalous magnetic moment, accounted for by quantum electrodynamics rather than by
the Dirac equation alone.

### The significance

The equation is the prototype for every relativistic wave equation of a fermion. It
predicted the positron, explained the electron’s spin and magnetic moment, and gave
the fine structure of hydrogen before either spin or the positron was observed. Its
four-component structure is why the Standard Model’s fermions are organised in
spinor representations of the Lorentz group, and its gamma matrices appear in every
calculation of quantum electrodynamics.

It also changed what prediction means in theoretical physics. The equation was not
fitted to the positron; the positron was inferred from the equation’s structure, and
the inference was confirmed four years later. That episode became the model for
trusting a mathematically forced consequence.

### The connections

**[235](#w235)** follows the negative-energy solutions to the prediction of the
positron. **[233](#w233)** explains why the Dirac field, being of half-integer spin,
must be quantised with anticommutators. **[213](#w213)** gives the relativistic
energy–momentum relation that the plane-wave solutions satisfy.

### The reflection

The equation is often presented as a triumph of ingenuity. It is better read as a
constraint. Relativity and a positive probability density leave almost no freedom,
and the little that remains — the dimension of the gamma matrices, the number of
components, the sign of the energy — is where the new physics lives.
