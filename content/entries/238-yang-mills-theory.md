---
id: '238'
slug: yang-mills-theory
title: Yang–Mills theory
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
  latex: F=dA+A\wedge A
  source: F=dA+A∧A
  confidence: medium
  notes:
  - 'left in math mode as variables: dA'
symbols:
  - symbol: A
    meaning: the gauge potential, a connection one-form taking values in the Lie algebra of the gauge group
    status: unverified
  - symbol: F
    meaning: the field strength, a Lie-algebra-valued two-form; the curvature of the connection
    status: unverified
  - symbol: d
    meaning: the exterior derivative, which raises the degree of a differential form by one
    status: unverified
  - symbol: '∧'
    meaning: the wedge product of differential forms, with the Lie-algebra product taken between the coefficients
    status: unverified
  - symbol: T^a
    meaning: generators of the gauge group, with the adjoint index a running over the dimension of the algebra
    status: unverified
  - symbol: f^{abc}
    meaning: the structure constants of the group, defined by the commutator of two generators
    status: unverified
  - symbol: g
    meaning: the gauge coupling constant, absorbed into the normalisation of the potential in this convention
    status: unverified
  - symbol: A_μ^a
    meaning: the component of the potential along spacetime direction μ and generator a
    status: unverified
connection: "local gauge symmetry ↔ self-interacting force fields"
payoff: "Why the quadratic term is compulsory: no linear expression can transform covariantly for a nonabelian group"
connections:
  - '234'
  - '239'
  - '240'
sources: []
status: editorial-review
accessibility:
  spoken: F equals d A plus A wedge A, the curvature two-form built from a nonabelian gauge connection, whose quadratic term makes the field carry its own charge.
  equations:
    - alt: One divided by the strong coupling at scale Q equals one divided by 0.1179, plus seven divided by two pi times the natural logarithm of Q over 91.19 GeV. At Q equal to one thousand GeV the right side is 11.15, giving a coupling of 0.0897.
      note: one-loop running of the strong coupling, evaluated in the text
  status: auto
editorial:
  imported: false
  word_count: 1298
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
    - the claim that Pauli reached a similar construction in unpublished work rests on second-hand accounts and needs a primary source; the secondary accounts of Pais (1986) and Enz (2002) are verified (added 2026-11-27)
    - the covariance check in the demonstration is a numerical test on a two-dimensional slice, not a general proof
    - the one-loop running quoted here omits quark-threshold and two-loop corrections
    - the strong coupling value 0.1179 and the one-loop running follow the Particle Data Group review (Workman et al., PTEP 2022, 083C01), (added 2026-11-27) there
    - Wilson’s 1974 lattice paper (Physical Review D 10, 2445) and the Clay problem statement of Jaffe and Witten are verified (added 2026-11-27) there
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

Maxwell’s theory needs one symbol for the field, $F=dA$, and the resulting
equations are linear: light passes through light without bending it.
Yang–Mills theory adds a single term, and the field becomes its own source.
Gluons scatter off gluons. The field between a quark and an antiquark does not
spread like a Coulomb field but holds its strength along a tube. That term is
also why the quantum theory remains unconstructed: the Clay Mathematics
Institute lists a four-dimensional Yang–Mills theory with a mass gap among its
open problems.

### The expression

The display is a definition, not an equation of motion. It builds a field
strength $F$ from a gauge potential $A$: $A$ is a one-form with values in the
Lie algebra of a gauge group, $d$ differentiates forms, and $\wedge$
multiplies them. Because the coefficients do not commute, $A\wedge A$ is not
zero; in the commutator convention it equals $\frac{1}{2}[A,A]$. The result is
the curvature of a connection. On a nontrivial bundle the formula holds patch
by patch, with gauge transformations gluing the patches, so $A$ is not one
global one-form. For an abelian group the quadratic term vanishes and the
definition collapses to $F=dA$. Electrodynamics is the special case, and
everything distinctive lives in the term that disappears there.

### The meaning

A gauge field is a rule for comparing nearby copies of an internal space.
Carry a vector around a small closed loop and it returns rotated. $F$ measures
the rotation per unit area. In electromagnetism the rotation is multiplication
by a phase, phases commute, and the curvature is linear in the potential. In a
nonabelian theory the rotations do not commute, and their failure to commute
contributes to the curvature. So the field carries the charge it couples to: a
gluon carries colour, gluons attract gluons, and the classical equations are
nonlinear before any quantum correction is added.

### The symbols

$A$ is the potential, a connection one-form with components
$A=A_\mu^aT^a\,dx^\mu$. $F$ is the field strength, with components
$F=\frac{1}{2}F_{\mu\nu}^aT^a\,dx^\mu\wedge dx^\nu$. The letter $d$ is the
exterior derivative and $\wedge$ the wedge product. The matrices $T^a$ are
generators, normalised by $[T^a,T^b]=f^{abc}T^c$, so $f^{abc}$ are the
structure constants; the index $a$ runs over the adjoint representation, from
$1$ to $8$ for $SU(3)$. The coupling is $g$, absorbed into the normalisation
of $A$ in this convention, which is why no $g$ appears in the display.
Spacetime indices are $\mu$ and $\nu$; colour indices are $a,b,c$.

### The discovery

In 1954 Chen-Ning Yang and Robert Mills asked what happens if the phase
freedom of quantum mechanics is allowed to vary independently at every point.
Making the symmetry local forced a nonabelian potential and the quadratic term
with it; the paper appeared in Physical Review that year. Wolfgang Pauli is
reported to have reached a similar structure in unpublished work and to have
raised the mass objection at a seminar. That account is second-hand and needs
a primary source. The objection was serious: the equation predicts massless
gauge bosons, while the short range of the nuclear force demanded heavy ones.
The theory waited until spontaneous symmetry breaking supplied the masses and
’t Hooft showed in 1971 that the quantum theory could be renormalised. A
second life began in 1973, when asymptotic freedom made an $SU(3)$ version
credible for the strong interaction.

### The insight

Why the quadratic term is compulsory can be seen from what $F$ has to do.
Under a gauge transformation $A\mapsto UAU^{-1}+UdU^{-1}$, the derivative $dA$
does not transform homogeneously: it picks up a piece containing $dU$. The
product $A\wedge A$ transforms inhomogeneously in exactly the compensating
way, so the unwanted pieces cancel and $F\mapsto UFU^{-1}$. That covariance is
what allows an invariant action, built as $\operatorname{tr}F\wedge*F$, and it
is also what forces the nonlinearity. No expression linear in $A$ and its
first derivative can transform covariantly for a nonabelian group; the
quadratic term is the smallest addition that works. The same term makes the
Bianchi identity $DF=0$ hold with $D=d+[A,\cdot\,]$. Gauge symmetry, in other
words, does not merely permit the self-interaction. It requires it.

### The demonstration

Two calculations test the claim. First, covariance, on an explicit $SU(2)$
configuration. Work on a two-dimensional slice with coordinates $(t,x)$, take
generators $T^a=-\frac{i}{2}\sigma^a$ so that $[T^1,T^2]=T^3$, and set
$A_0=T^1$, $A_1=2T^2$, both constant. In components,
$F_{01}=\partial_0A_1-\partial_1A_0+[A_0,A_1]$. The derivatives vanish, yet
$F_{01}=2T^3$: a constant nonabelian potential is not a pure gauge, and the
naive curl reports no field at all. Now transform with $U=\exp(0.7x\,T^3)$.
The transformed potential has an $x$-dependent direction, and its naive curl
is no longer zero; the largest entry is $0.350$ in the normalisation used
here. Recomputing the full expression gives $F^{\prime}_{01}=2T^3$, agreeing
with $UF_{01}U^{-1}$ to $5\times10^{-11}$, which is the accuracy of the
numerical derivative rather than a physical residual. The invariant trace
agrees too: $\operatorname{tr}(F_{01}F_{01})=-2$ before and after. The
quadratic term is doing the work.

Second, the quantum consequence. For $SU(3)$ with $n_f$ quark flavours the
one-loop coefficient is $b=11-\frac{2}{3}n_f$, so six flavours give $b=7$. The
coupling falls as the scale rises:

$$
\frac{1}{\alpha_s(Q)}=\frac{1}{0.1179}+\frac{7}{2\pi}
\ln\frac{Q}{91.19\ \text{GeV}}.
$$

At $Q=1$ TeV the logarithm is $2.395$ and the right side is
$8.482+2.668=11.150$, so $\alpha_s\approx0.090$ against the measured $0.1179$
at the $Z$ mass. The eleven comes from the gluon loop, and it is the
self-coupling in $A\wedge A$ that produces it; the quark term would cancel it
only beyond about sixteen flavours.

### The significance

Quantum chromodynamics is the $SU(3)$ case. Its eight gauge bosons are the
gluons, its charge is colour, and its coupling falls with energy, which is why
high-energy scattering looks like free quarks while low-energy experiments see
only hadrons. Wilson’s 1974 lattice formulation computes the confining
potential numerically, since perturbation theory cannot reach that regime. The
electroweak theory is a Yang–Mills theory whose symmetry is hidden by a Higgs
field. The open problem is stated precisely: construct a quantum Yang–Mills
theory on four-dimensional space and prove that its energy spectrum has a gap
above the vacuum. Neither has been established for any compact simple gauge
group.

### The connections

**[234](#w234)**, the Dirac equation, supplies the matter: a quark is a Dirac
field in the fundamental representation of $SU(3)$, and the potential enters
through the covariant derivative $D_\mu=\partial_\mu+A_\mu$. **[239](#w239)**,
the Higgs mechanism, answers the mass problem that stalled the theory, giving
the $W$ and $Z$ bosons mass from a scalar condensate. **[240](#w240)**, the
Standard Model Lagrangian, assembles three gauge groups into one object whose
gauge sector consists of field strengths of this kind.

### The reflection

The extra term changes what a field is. In electrodynamics a field propagates
through space and is bent by charge; in Yang–Mills theory it carries the
charge it responds to, so it bends itself. Confinement and the mass gap follow
from that self-reference, and so does the weakening of the interaction at
short distances. One quadratic product, two regimes, and a definition that has
outrun its own proof.
