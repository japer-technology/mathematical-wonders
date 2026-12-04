---
id: '231'
slug: canonical-commutation-relation
title: Canonical commutation relation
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
  latex: '[x,p]=i\hbar'
  source: '[x,p]=iħ'
  confidence: high
  notes: []
symbols:
  - symbol: x
    meaning: the position operator for one Cartesian coordinate, acting as multiplication by the coordinate in the position representation
    status: verified
  - symbol: p
    meaning: the momentum conjugate to x, acting as minus i h bar times the derivative with respect to x in the position representation
    status: verified
  - symbol: '[A,B]'
    meaning: the commutator of two operators, defined as A B minus B A
    status: verified
  - symbol: ħ
    meaning: the reduced Planck constant, h divided by two pi, equal to 1.054571817 times ten to the minus thirty-four joule seconds
    status: verified
  - symbol: i
    meaning: the imaginary unit, whose square is minus one
    status: verified
  - symbol: '1'
    meaning: the identity operator, often left unwritten on the right-hand side of the relation
    status: verified
  - symbol: ψ
    meaning: a wavefunction in the common domain of the two operator products
    status: verified
  - symbol: Δx, Δp
    meaning: the standard deviations of position and momentum in a given state
    status: verified
connection: "the order of position and momentum ↔ the size of quantum uncertainty"
payoff: "Why the Hilbert space must be infinite-dimensional, one trace argument ruling out any finite version of the relation"
connections:
  - '230'
  - '227'
  - '201'
sources:
  - heisenberg1925
  - born1925
  - dirac1925
status: editorial-review
accessibility:
  spoken: The commutator of position with momentum equals i times h bar, where h bar is Planck’s constant divided by two pi and the right-hand side is a multiple of the identity operator.
  equations:
    - alt: Applying the commutator to a test function gives x times minus i h bar psi prime, minus minus i h bar times the derivative of x psi, which simplifies to i h bar psi because the two derivative terms cancel.
      note: verifies the relation in the position representation
    - alt: The product of the uncertainties in position and momentum is at least h bar divided by two.
      note: uncertainty relation derived from the commutator
  status: auto
editorial:
  imported: false
  word_count: 1028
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
    - the Born–Jordan paper (Z. Phys. 34, 858–888, 1925) is verified to contain the commutation relation pq minus qp equals h over two pi i, and Dirac’s 1925 paper (Proc. R. Soc. A 109, 642–653) to identify the commutator with the Poisson bracket up to ih over two pi; both checked through secondary studies of the papers
    - the derivation is checked only in the position representation, and the domain questions for unbounded operators need a functional-analysis review
    - the Stone–von Neumann theorem (Stone 1930, PNAS 16, 172–175; von Neumann 1931, Math. Ann. 104, 570–578) is verified against secondary accounts; the bibliography entries are now recorded (stone1930, vonneumann1931); the claim basis stays unverified pending a page-level check
    - every demonstration number (the h bar over two bound, the electron and bead velocity spreads, the six-times-ten-to-the-eight-year figure) was recomputed and matches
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

A classical state is a point in phase space. Give a particle’s position and
momentum and, in principle, you have said everything about it. Quantum mechanics
keeps the two words but changes their grammar: position and momentum become
operators, and the operators refuse to commute. Apply them in one order and then
the other, and the difference is not zero.

That refusal is the smallest complete statement of the quantum departure from
classical mechanics. It does not mention measurement or observers. It says that
$xp$ and $px$ are different operators and names the size of the difference. The
uncertainty relation and the spectrum of the harmonic oscillator follow from that
line.

### The expression

The relation is an operator identity on the Hilbert space of a particle moving in
one dimension. The commutator is $[A,B]=AB-BA$, and the identity states that
$[x,p]$ equals $i\hbar$ times the identity operator. It is not an equation to be
solved for a number, and it does not hold for arbitrary operators called position
and momentum; it defines what those names mean for a conjugate pair.

Two conditions belong to the statement. The pair must be conjugate: $x$ is a
Cartesian coordinate and $p$ its momentum. And the identity holds on the domain
where both products are defined; the operators are unbounded, so the domain is a
real qualification rather than a formality.

In the position representation, where $p$ acts as $-i\hbar\,d/dx$, the identity
becomes a statement about differentiation.

### The meaning

A commutator measures the failure of two operations to be interchangeable.
Rotations about different axes fail to commute; so do position and momentum. If
two operators do not commute they cannot be simultaneously diagonalised, and no
state can be sharp in both.

There is a second reading. In classical mechanics the Poisson bracket of position
and momentum is $1$; the quantum relation replaces that bracket by a commutator
divided by $i\hbar$. Classical phase space, whose points are states, becomes a
space in which a point is replaced by a cell of area $h$.

### The symbols

$x$ is the position operator, multiplication by the coordinate. $p$ is its
conjugate momentum. $[A,B]$ means $AB-BA$. $\hbar$ is $h/2\pi$, equal to
$1.054571817\times10^{-34}$ joule seconds. $i$ is the imaginary unit, and the
right-hand side is $i\hbar$ times the identity operator, not a number acting on
one state. $\psi$ is a wavefunction in the common domain of the two products.
$\Delta x$ and $\Delta p$ are standard deviations in a given state.

### The discovery

The relation belongs to the first months of quantum mechanics. Heisenberg’s 1925
paper replaced classical variables by arrays whose multiplication depends on
order; Born recognised the arrays as matrices. In the paper Born wrote with Jordan
that year, the commutator appears with the value $i\hbar$, and Dirac’s paper of
1925 identified it with the Poisson bracket up to that factor.

The Stone–von Neumann theorem, proved around 1930, later showed that in
exponentiated form an irreducible representation of the relation for finitely many
degrees of freedom is unique up to unitary equivalence. That is a theorem: the
kinematics of a finite collection of particles has essentially one representation.

The dates above are
**unverified for publication**.

### The insight

Momentum generates translations. Let $T(a)$ shift the coordinate by $a$. For
small $a$, $T(a)\psi(x)=\psi(x-a)\approx\psi(x)-a\,\psi^{\prime}(x)$, which with
$p=-i\hbar\,d/dx$ is $(1-ia p/\hbar)\psi$. So $e^{-iap/\hbar}$ translates by $a$,
and differentiating $T(a)^{-1}xT(a)=x+a$ with respect to $a$ at $a=0$ returns the
commutator.

Read that way, the relation says that a change of origin costs a shift in
momentum. The two operators are tied because one generates the changes that the
other labels. The uncertainty relation is then not a separate principle but the
geometry of two operators that cannot share eigenvectors.

The second idea is an obstruction. If $x$ and $p$ were finite matrices, the trace
of their commutator would vanish, because
$\operatorname{tr}(xp)=\operatorname{tr}(px)$. The trace of $i\hbar$ times the
identity is $i\hbar n$ for $n\times n$ matrices, which is not zero.

### The demonstration

Take the position representation, $p=-i\hbar\,d/dx$, and a smooth test function
$\psi$. Then

$$
[x,p]\psi=x(-i\hbar\psi^{\prime})-(-i\hbar)(x\psi)^{\prime}
=-i\hbar x\psi^{\prime}+i\hbar\psi+i\hbar x\psi^{\prime}=i\hbar\psi .
$$

The two derivative terms cancel and the identity survives. This is a proof for the
represented operators on a suitable domain, not a derivation of the relation from
something more basic.

The trace argument rules out a finite-dimensional version. Suppose $x$ and $p$
were $n\times n$ matrices. Cyclicity gives $\operatorname{tr}(xp-px)=0$, while the
right-hand side gives $\operatorname{tr}(i\hbar I)=i\hbar n$. Since $\hbar$ is not
zero and $n\geq1$, the contradiction is immediate. The Hilbert space must be
infinite-dimensional, and at least one operator must be unbounded.

The bound on the spreads follows from the algebra. Write the deviations as
$A=x-\langle x\rangle$ and $B=p-\langle p\rangle$, so that
$(\Delta x)^2=\langle A^2\rangle$ and $(\Delta p)^2=\langle B^2\rangle$.
Cauchy–Schwarz gives
$\langle A^2\rangle\langle B^2\rangle\geq|\langle AB\rangle|^2$, and
$AB=\tfrac12\{A,B\}+\tfrac12[A,B]$ with $[A,B]=i\hbar$. The anticommutator has a
real expectation and the commutator an imaginary one, so
$|\langle AB\rangle|\geq\hbar/2$ and

$$
\Delta x\,\Delta p\geq\frac{\hbar}{2}.
$$

An electron confined to a region of width $1.0\times10^{-9}$ metre has
$\Delta p\geq\hbar/(2\Delta x)=5.27\times10^{-26}$ kilogram metre per second.
Dividing by the electron mass, $9.109\times10^{-31}$ kilogram, gives a velocity
spread of $5.79\times10^{4}$ metres per second. A one-gram bead confined to a
micrometre has $\Delta p\geq5.27\times10^{-29}$ kilogram metre per second, a
velocity spread of $5.27\times10^{-26}$ metres per second, and would take about
$6\times10^{8}$ years to move one nanometre. One inequality covers both cases; the
difference is the mass.

### The significance

The commutator is the working definition of canonical quantisation. A classical
system in Hamiltonian form is quantised by promoting coordinates and momenta to
operators and imposing the relation; the procedure produces the Schrödinger
equation for a particle and, in field theory, the commutation relations of the
fields. It also produces the harmonic oscillator spectrum without a differential
equation, since the ladder operators built from $x$ and $p$ raise and lower the
energy by $\hbar\omega$ and the algebra fixes the ground state at $\hbar\omega/2$.

The relation also makes the classical limit a limit on $\hbar$, not a change in
the laws. A body whose action is enormous compared with $\hbar$ occupies a state
so narrow in phase space that the noncommutativity is unmeasurable. The
correspondence principle is a statement about that ratio.

### The connections

**[230](#w230)** states the uncertainty relation, which the algebra here implies
with the constant $\hbar/2$. **[227](#w227)** uses the position representation in
which $p=-i\hbar\,d/dx$, the form that turns the commutator into a differential
operator. **[201](#w201)** gives Hamilton’s equations, whose Poisson brackets are
the classical objects that this relation replaces.

### The reflection

The relation does not say that measurement disturbs a particle. It says that the
two quantities are not simultaneously definable, because the operators that
represent them do not commute. The disturbance stories illustrate a fact that the
algebra states exactly, and the algebra is what survives when the illustrations
are replaced by better experiments.
