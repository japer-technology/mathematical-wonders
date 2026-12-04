---
id: '201'
slug: hamilton-equations
title: Hamilton’s equations
part:
  numeral: XIII
  slug: mechanics-fields
  title: Mechanics, Fields & Classical Physics
discipline: classical physics
themes:
  - physics
  - mechanics
  - fields
expression:
  kind: math
  latex: \dot{q}=\partial H/\partial p, \dot{p}=-\partial H/\partial q
  source: q̇=∂H/∂p, ṗ=-∂H/∂q
  confidence: high
  notes: []
symbols:
  - symbol: q
    meaning: a generalised coordinate, or the list of them, giving the configuration
    status: unverified
  - symbol: p
    meaning: the momentum conjugate to q, defined as the partial derivative of the Lagrangian with respect to velocity
    status: unverified
  - symbol: H
    meaning: the Hamiltonian, a function on phase space, equal to the sum of p times q-dot minus L
    status: unverified
  - symbol: t
    meaning: time in seconds, along which the phase-space point moves
    status: unverified
  - symbol: ∂H/∂p, ∂H/∂q
    meaning: partial derivatives of the Hamiltonian with respect to momentum and position
    status: unverified
  - symbol: m, k
    meaning: the mass and spring stiffness in the oscillator example
    status: unverified
  - symbol: ω
    meaning: the angular frequency of the oscillator, the square root of k over m
    status: unverified
  - symbol: E
    meaning: the numerical value of the Hamiltonian for a particular orbit, the energy of that orbit
    status: unverified
connection: "a mechanical state ↔ a point moving in phase space"
payoff: "Why area-preserving flow explains both energy constancy and the counting used by statistical mechanics, from one geometric structure"
connections:
  - '200'
  - '199'
  - '192'
sources: []
status: editorial-review
accessibility:
  spoken: q dot equals the partial derivative of H with respect to p, and p dot equals minus the partial derivative of H with respect to q.
  equations:
    - alt: d H equals q dot d p minus p dot d q minus the partial derivative of L with respect to t, times d t.
      note: differential of the Hamiltonian obtained by Legendre transform
    - alt: H equals p squared divided by two m plus one half k x squared, which for these values is p squared over two plus two x squared.
      note: Hamiltonian of the harmonic oscillator, with the numbers inserted
    - alt: x of t equals zero point one zero cosine two t, and p of t equals minus zero point two zero sine two t.
      note: phase-space trajectory of the oscillator
    - alt: The area of the phase-space ellipse equals pi times x zero times p max, which equals two pi E over omega, which is zero point zero six two eight joule seconds.
      note: area enclosed by one oscillator orbit
  status: auto
editorial:
  imported: false
  word_count: 1037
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
    - the dating and titles of Hamilton’s two papers are verified (Phil. Trans. R. Soc. 124 (1834) 247–308 and 125 (1835) 95–144); the body's British Association date was corrected to the 1834 Edinburgh BAAS report (pp. 513–518) on 2026-11-27
    - the attribution of the term symplectic to twentieth-century geometry needs a citable source
    - Liouville’s phase-volume theorem is verified as the 1838 note (J. Math. Pures Appl. 3, 342–349); the bibliography’s liouville1836 is a different memoir and the 1838 note is in the bibliography (added 2026-11-27)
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

Mechanics usually describes a system by where it is and how fast it is going.
Hamilton’s equations describe it by where it is and what momentum it carries,
and then treat those two as independent coordinates of one space. Doubling the
number of variables looks like a cost. It buys a geometry.

In that space the state of a system is a single point, and its history is a
curve that never crosses itself. The equations say that the velocity of the
point is fixed by the slope of one function, and that the resulting flow
preserves area. Almost everything else in the subject is a consequence of
that one structure: a single flow that keeps its level and its area.

### The expression

The displayed pair is a set of first-order differential equations: two for
each degree of freedom, one for each coordinate and one for its momentum.
Together they define a vector field on phase space, and solving them means
following its flow. For a system with $n$ coordinates there are $2n$
equations, against $n$ second-order equations in the Lagrangian form.

The two descriptions agree when the relation between velocity and momentum can
be inverted, which requires the second derivative of the Lagrangian with
respect to velocity to be invertible. The Hamiltonian itself is defined by the
Legendre transform $H=\sum_i p_i\dot q_i-L$, and when $L$ is kinetic minus
potential energy, $H$ is the total energy. When $L$ depends explicitly on
time, $H$ generally does not coincide with the energy and is not conserved.

### The meaning

Phase space is the set of all possible states, with position on one axis and
momentum on another. A point is a state; a curve is a history. Determinism,
which sounded like a statement about causes, becomes a statement about curves:
through each point of phase space passes exactly one trajectory.

The Hamiltonian is a height function over that space, and the flow runs along
its level sets. That is why the energy is constant without any separate
argument: the motion is constructed to stay on one level. The same flow
preserves area — more generally volume, in higher dimensions — and that
is what lets statistical mechanics count states in a region of phase space and
trust that the count means something. One geometric structure, the
Hamiltonian flow, does both jobs: energy constancy and the counting used by
statistical mechanics are two readings of the same object.

### The symbols

$q$ is a generalised coordinate or the whole list of them, and $p$ is its
conjugate momentum, defined as $\partial L/\partial\dot q$. The conjugate
momentum is not always mass times velocity: for a charged particle in a
magnetic field it includes a term from the vector potential, which is why the
momentum in Hamilton’s equations must be defined rather than assumed. $H$ is
the Hamiltonian, a function of $q$ and $p$ only. $t$ is time. In the
oscillator example, $m$ is the mass, $k$ the stiffness, $\omega=\sqrt{k/m}$
the angular frequency and $E$ the numerical value of $H$ on an orbit.

### The discovery

Hamilton presented his method to the British Association in 1834 and developed
it in two papers on dynamics in the following years. His aim was a single
characteristic function from which every orbit could be extracted, and the
paired equations were a step towards it. Jacobi turned the idea into a
workable technique for solving problems by finding a complete solution of the
resulting partial differential equation.

The geometric reading came much later. The preservation of area, the structure
of canonical transformations and the invariant that gives the subject its
modern name were clarified in the twentieth century, and Hamiltonian mechanics
became a branch of geometry as much as of physics. The equations themselves
were unchanged throughout; what changed was what mathematicians saw in them.

### The insight

The mechanism is the Legendre transform, and its sign pattern is where the
asymmetry between the two equations comes from. Define
$p=\partial L/\partial\dot q$ and $H=p\dot q-L$ for one coordinate.
Differentiating,

$$
dH=\dot q\,dp-\dot p\,dq-\frac{\partial L}{\partial t}\,dt .
$$

The terms in $d\dot q$ have cancelled: that is what the transform is for.
Reading off the coefficients of $dp$ and $dq$ gives
$\dot q=\partial H/\partial p$ and $\dot p=-\partial H/\partial q$. The minus
sign is not a convention that could be chosen the other way; it is the price
of exchanging the roles of velocity and momentum.

### The demonstration

The smallest test case is a mass of $1.0$ kg on a spring of stiffness $4.0$ N
m$^{-1}$, released from rest at $x=0.10$ m. The Hamiltonian is

$$
H=\frac{p^{2}}{2m}+\tfrac12kx^{2}=\frac{p^{2}}{2}+2x^{2},
$$

and the equations give $\dot x=p$ and $\dot p=-4x$. The solution is

$$
x(t)=0.10\cos 2t,\qquad p(t)=-0.20\sin 2t,
$$

with $\omega=2.0$ rad s$^{-1}$. Substituting both into $H$ gives
$0.02\sin^{2}2t+0.02\cos^{2}2t=0.020$ J at every time, so the orbit is the
level set $H=0.020$ J and the energy is conserved without any separate proof.

The orbit is an ellipse with semi-axes $0.10$ m and $0.20$ kg m s$^{-1}$, and
its area is

$$
A=\pi\,x_{0}\,p_{\max}=\pi(0.10)(0.20)=0.0628\ \text{J s}
=\frac{2\pi E}{\omega}.
$$

The same number comes out of the line integral $\oint p\,dx$ along one period:
with $p\,dx=p\dot x\,dt=(0.04\sin^{2}2t)\,dt$ and period $\pi$, the integral
is $0.04\pi/2=0.0628$. The area is preserved because the divergence
$\partial\dot x/\partial x+\partial\dot p/\partial p$ equals
$\partial^{2}H/\partial x\partial p-\partial^{2}H/\partial p\partial x$, which
vanishes for any smooth $H$. That is Liouville’s theorem in its smallest
instance.

### The significance

Hamiltonian form is the bridge from mechanics to statistical mechanics,
because a preserved phase-space volume is what makes a microcanonical ensemble
well defined. It is also the bridge to quantum mechanics: the Poisson bracket
of two quantities becomes their commutator, and the Hamiltonian becomes the
operator that generates time evolution.

It is a practical tool as well. Numerical integrators built to respect the
symplectic structure keep the oscillator’s ellipse bounded over long runs,
where a naive Euler method spirals outward and invents energy. In celestial
mechanics the same structure underlies the KAM theorem, which describes which
orbits survive small perturbations.

### The connections

**[200](#w200)** gives the second-order equations that this pair replaces, and
the Legendre transform between them is the step derived above.
**[199](#w199)** is the action principle from which both forms descend.
**[192](#w192)** is the KAM theorem, which is a statement about what happens
to Hamiltonian orbits under perturbation and would be unstateable without the
phase-space picture.

### The reflection

The equations do not add a force law or a conservation principle. They change
what the subject is about: from bodies responding to forces to a flow on a
space with a preserved area. Energy conservation then stops being an extra
fact about the world and becomes a property of the flow, visible in the level
sets; the counting that statistical mechanics depends on is a property of the
same flow, visible in its area preservation.
