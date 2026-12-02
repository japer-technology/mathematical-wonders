---
id: '202'
slug: noether-theorem
title: Noether’s theorem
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
  latex: '\delta S=0\ \text{under a continuous symmetry}\ \Rightarrow\ \exists\,J:\ \frac{dJ}{dt}=0'
  source: continuous symmetry ⇒ conserved quantity
  confidence: medium
  notes:
    - formalised here for a mechanical action; the exact conserved current still depends on the symmetry and the boundary terms
symbols:
  - symbol: J
    meaning: the conserved quantity the symmetry supplies, a current in time
    status: verified
  - symbol: S
    meaning: the action, an integral whose stationary paths describe the system
    status: verified
  - symbol: L
    meaning: the Lagrangian function appearing in the action
    status: verified
  - symbol: qᵢ
    meaning: the i-th generalised coordinate of a mechanical system
    status: verified
  - symbol: pᵢ
    meaning: the momentum conjugate to qᵢ, defined as the partial derivative of L with respect to q-dot-i
    status: verified
  - symbol: H
    meaning: the Hamiltonian quantity associated with time-translation symmetry in the mechanical setting
    status: verified
  - symbol: t, t₁, t₂
    meaning: time and the initial and final times that bound the action integral
    status: verified
  - symbol: i
    meaning: the index labelling generalised coordinates in a sum
    status: verified
  - symbol: q̇ᵢ, ẋ, ẍ
    meaning: first and second time derivatives of the relevant coordinate or displacement
    status: verified
  - symbol: m, k, x, E
    meaning: respectively the mass, spring stiffness, displacement from equilibrium and mechanical energy in the ideal oscillator example
    status: verified
connection: "continuous invariance of an action ↔ a conservation law"
payoff: "Why conservation is a consequence of laws that refuse to privilege a place, time or direction, predicted before any motion is solved"
connections:
  - '196'
  - '197'
  - '199'
  - '200'
sources:
  - noether1918
status: editorial-review
accessibility:
  spoken: >-
    Every continuous symmetry of a physical system carries with it a conserved
    quantity.
  equations:
    - alt: S of q equals the integral from t one to t two of L of q, q dot, and t with respect to t.
      note: action for a mechanical system
    - alt: The time derivative of the sum over i of q-dot-i times p-i minus L equals minus the partial derivative of L with respect to time.
      note: derivation of energy conservation from time-translation symmetry
    - alt: L equals one half m x dot squared minus one half k x squared.
      note: Lagrangian for the ideal mass-and-spring system
    - alt: E equals one half m x dot squared plus one half k x squared.
      note: energy of the ideal mass-and-spring system
    - alt: The derivative of the oscillator energy equals x dot times open parenthesis m x double dot plus k x close parenthesis, which is zero by the equation of motion.
      note: worked time-translation example
  status: auto
editorial:
  imported: false
  word_count: 958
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
    - the 1918 paper (Invariante Variationsprobleme, presented by Klein on 26 July 1918, Nachrichten Göttingen, pp. 235–257) and the two theorems were checked against the paper’s own statements, via English renderings (Kosmann-Schwarzbach 2011; arXiv:1902.01989); claims c1 and c4 now rest on noether1918
    - the mechanical derivations (dH/dt equals minus the partial time derivative of L, and the oscillator example) were recomputed and are correct
    - an independent mathematical-physics review is still required for the assumptions and field-theory terminology
    - the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication details
    - the display-equation descriptions need review by a screen-reader user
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

Energy, momentum and angular momentum can look like three separate facts, each
announced on its own authority. One belongs to motion through time, one to
motion through space, and one to turning. Noether’s theorem says there is one
reason all three hold: the laws of a system do not change when time is
shifted, space is shifted or the system is rotated. Each refusal to privilege
a time, a place or a direction leaves a trace, and the trace is the conserved
quantity.

The statement is not a loose claim that every visual symmetry preserves something.
It concerns a system described by an action and a continuous family of
transformations. Under those assumptions, a symmetry produces a quantity that does
not change along a physical trajectory, or a conserved current in a field theory.

### The expression

For mechanics, the action of a path $q(t)$ is written

$$
S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt.
$$

The path taken by the system makes this action stationary under small allowed
variations. Noether’s first theorem applies when a continuous transformation of the
coordinates and, if necessary, of time leaves the action unchanged up to a boundary
term. It then supplies a conserved expression.

The compact source line “continuous symmetry implies conserved quantity” is useful
only if these qualifications stay attached. Discrete symmetries require different
arguments, and gauge symmetries lead to Noether’s second theorem and identities
among equations rather than simply one ordinary conserved number per symmetry.

### The meaning

A continuous symmetry can be adjusted by an arbitrarily small parameter. Shift the
clock by a little amount; move a laboratory a little distance; rotate an apparatus
by a small angle. If the action gives the same physical rule after each such shift,
the theorem translates that invariance into a conservation law.

Time-translation symmetry gives an energy-like conserved quantity. Spatial
translation gives linear momentum. Rotation gives angular momentum. These familiar
examples are not three independent miracles. They are three ways an action can fail
to distinguish one position, time or direction from another.

### The symbols

$S$ is the action, and $L$ is its Lagrangian integrand. The coordinates $q_i$ may
be positions, angles or any other variables used to describe the system; $\dot q_i$
is a time derivative. The conjugate momentum is
$p_i=\partial L/\partial\dot q_i$. The quantity
$H=\sum_i\dot q_i p_i-L$ is the Hamiltonian expression. For the usual mechanical
Lagrangian of kinetic minus potential energy, it agrees with total energy.

### The discovery

Emmy Noether published
“Invariant Variation Problems” in 1918 (Nachrichten von der Königlichen
Gesellschaft der Wissenschaften zu Göttingen, 235–257, presented by Klein on
26 July 1918). The paper contains two theorems: the first
connects finite-parameter continuous symmetries with conservation laws, while the
second concerns symmetries depending on arbitrary functions and the identities they
imply. Both theorems were checked against the paper’s own statements on
2026-11-27.

The distinction between the two theorems matters. Popular accounts usually mean the
first theorem when they say “Noether’s theorem”, but the second is indispensable in
gauge theories and in the modern treatment of constraints.

### The insight

The Euler–Lagrange equations tell a stationary path how to move. Along such a path,
differentiate the Hamiltonian expression:

$$
\frac{d}{dt}\left(\sum_i\dot q_i p_i-L\right)
=-\frac{\partial L}{\partial t}.
$$

If $L$ has no explicit time dependence, the right side vanishes, so $H$ is
conserved. This is time-translation symmetry made algebraic. Other infinitesimal
changes of the coordinates produce other combinations of the momenta and fields;
the shared calculation is an integration by parts followed by the Euler–Lagrange
equations.

The theorem therefore does not discover conservation after solving a motion. It
predicts the conserved quantity from a symmetry of the formulation before any
particular trajectory is known.

### The demonstration

Take a mass $m$ on an ideal spring of stiffness $k$, with displacement $x$ from
equilibrium. Its Lagrangian is

$$
L=\frac12m\dot x^2-\frac12kx^2,
$$

which contains no explicit $t$. The Euler–Lagrange equation, with $\ddot x$ the
second time derivative, is $m\ddot x+kx=0$. The associated energy $E$ is

$$
E=\frac12m\dot x^2+\frac12kx^2.
$$

Differentiate it along a solution:

$$
\frac{dE}{dt}=m\dot x\ddot x+kx\dot x
=\dot x(m\ddot x+kx)=0.
$$

The final zero is the equation of motion. The calculation displays Noether’s
claim in its simplest form: the absence of a preferred time in the Lagrangian
becomes constancy of an energy along the motion.

### The significance

Noether’s theorem is a construction tool, not merely an explanation of familiar
laws. Physicists use symmetry to determine which interactions a theory may contain,
to derive conserved currents and charges, and to test whether an approximation has
silently broken a required invariance. In field theory, local conservation laws are
expressed as vanishing divergences of currents.

The theorem also supplies a warning. Energy conservation is not a standalone rule
to be pasted onto every calculation. Its form depends on the action, boundary
conditions and symmetry. When those assumptions fail or are changed, the conserved
quantity can change with them.

### The connections

**[199](#w199)** introduces the stationary-action principle that Noether’s theorem
requires, and **[200](#w200)** gives the Euler–Lagrange equations used in the
calculation. **[196](#w196)** and **[197](#w197)** are the energy and momentum
conservation laws explained by time and space translation symmetry; rotation
symmetry supplies the third, angular momentum, by the same argument.

### The reflection

Noether’s theorem changes the question from “what stays the same?” to “what can
the laws not notice?” Conservation is then not an added bookkeeping rule. It is the
mathematical consequence of a law that refuses to privilege one continuous choice
over another.
