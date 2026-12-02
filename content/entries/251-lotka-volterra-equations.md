---
id: '251'
slug: lotka-volterra-equations
title: Lotka–Volterra equations
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: statistical mechanics and complexity
themes:
  - entropy
  - emergence
  - information
expression:
  kind: math
  latex: \dot{x}=\alpha x-\beta xy, \dot{y}=\delta xy-\gamma y
  source: ẋ=αx-βxy, ẏ=δxy-γy
  confidence: medium
  notes:
    - 'left in math mode as variables: xy'
symbols:
  - symbol: x
    meaning: prey population density, or its biomass, at time t
    status: unverified
  - symbol: y
    meaning: predator population density at time t
    status: unverified
  - symbol: α
    meaning: per-capita growth rate of the prey in the absence of predators
    status: unverified
  - symbol: β
    meaning: attack rate, the prey killed per predator per unit prey density per unit time
    status: unverified
  - symbol: δ
    meaning: conversion efficiency, the predator growth produced per prey eaten
    status: unverified
  - symbol: γ
    meaning: per-capita death rate of the predators in the absence of prey
    status: unverified
  - symbol: t
    meaning: time, in the units set by the rates
    status: unverified
  - symbol: H
    meaning: a conserved quantity whose level curves are the orbits
    status: unverified
connection: "two coupled populations ↔ a closed orbit in the phase plane"
payoff: "The division the model forces: period belongs to parameters, amplitude to history, so the cycle explains less than it appears to"
connections:
  - '186'
  - '201'
  - '253'
sources: []
status: editorial-review
accessibility:
  spoken: The rate of change of the prey equals alpha times the prey minus beta times prey times predator, and the rate of change of the predator equals delta times prey times predator minus gamma times predator.
  equations:
    - alt: H equals delta x minus gamma times the logarithm of x, plus beta y minus alpha times the logarithm of y.
      note: the conserved quantity for the classical two-species system
    - alt: The time derivative of H equals delta x-dot minus gamma x-dot over x plus beta y-dot minus alpha y-dot over y, which expands into six terms that cancel in pairs.
      note: verification that H is constant along solutions
  status: auto
editorial:
  imported: false
  word_count: 1078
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
    - checked 2026-11-27; Lotka 1925 and Volterra 1926 were verified, the memoir pagination (ser. 6, vol. 2, pp. 31-113, September 1926) was confirmed via named secondary accounts, and the Adriatic fisheries motivation was verified via D'Ancona's statistics as described in the secondary literature; a key for an account of that history is now recorded (israel1999)
    - checked 2026-11-27; the conserved quantity, the eigenvalues, the time averages and the period computations were reproduced numerically
    - the claim that the neutral centre is non-generic should be checked against a text on planar dynamical systems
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

Two species share a pond. The prey breed, the predators eat them, and the predators
starve when the prey run out. Write the simplest two equations that express this and
something unexpected appears: the populations do not settle. They circle. Neither
equation mentions a clock or a period, yet the pair produces a rhythm whose amplitude
depends on where you start rather than on the parameters.

That last fact is the strange one. A pendulum with friction ends at rest, a chemical
reaction reaches equilibrium, but this model neither settles nor winds down. It orbits
forever on a closed curve chosen by its initial condition. Whether that counts as a
prediction or as an artefact is the question the model leaves behind.

### The expression

A pair of coupled first-order ordinary differential equations, quadratic in the unknowns
and autonomous: the right-hand sides contain no explicit time. Autonomy has two
consequences. Solutions can be drawn as curves in the plane of $x$ and $y$ without
solving for time, and the long-run behaviour is a property of that plane.

The structure is mass action. The prey grow exponentially at rate $\alpha$ when no
predator is present, and lose at a rate $\beta xy$ proportional to both densities. The
predators gain $\delta xy$ from the same encounters and die at a constant per-capita
rate $\gamma$. Conditions: a closed system, no carrying capacity, no delay, no space,
continuous breeding and complete mixing. This is a model, not a law, and every one of
those omissions matters later.

### The meaning

The product $xy$ does the work. It says the chance of an encounter is the product of two
densities, the same assumption that gives a second-order rate law in chemistry. The
equations then form a loop: prey make predators, predators destroy prey, and fewer
predators let the prey recover.

The loop contains a delay. Predators grow fastest when prey are abundant, which is
precisely when the prey population has begun to fall. That lag is what turns a stable
equilibrium into a cycle.

### The symbols

$x$ and $y$ are prey and predator densities. $\alpha$ is the prey growth rate, $\beta$
the attack rate, $\delta$ the conversion efficiency and $\gamma$ the predator death
rate. $\beta$ and $\delta$ are deliberately different: eating one prey does not make one
predator. $t$ is time in the units set by the rates, and $H$ is the conserved quantity
introduced below.

### The discovery

Alfred Lotka in 1925 and Vito Volterra in 1926 reached the equations independently and
from different directions, Lotka through physical chemistry and demography, Volterra
through the mathematics of populations. The joint name is a later conflation, and the
system is also called the predator–prey equations.

Volterra’s motivation is usually described as a fisheries question: the proportion of
predatory fish in Adriatic catches was reported to rise during the First World War, when
fishing effort fell. That story is commonly repeated and needs a source check. The
equations do not depend on it.

### The insight

The system has a hidden conservation law. Multiply the first equation by
$\delta-\gamma/x$ and the second by $\beta-\alpha/y$, then add. Every term cancels in
pairs, and the sum is the derivative of

$$
H=\delta x-\gamma\ln x+\beta y-\alpha\ln y .
$$

So $H$ is constant along every solution, and the orbits are its level curves. That is why
they close: a bounded level curve of a smooth function in the plane must be a closed
loop, and a solution cannot leave the level set it started on.

The consequence is a centre, not an attractor. Different initial conditions give
different loops, so the amplitude is not predicted by the parameters, and a small
perturbation moves the system to a neighbouring loop rather than back to the original.

### The demonstration

Differentiate $H$ along a solution:

$$
\frac{dH}{dt}=\delta\dot x-\frac{\gamma\dot x}{x}+\beta\dot y-\frac{\alpha\dot y}{y}
=(\delta\alpha x-\delta\beta xy-\gamma\alpha+\gamma\beta y)
+(\beta\delta xy-\beta\gamma y-\alpha\delta x+\alpha\gamma).
$$

The six terms cancel in pairs: $\delta\alpha x$ against $\alpha\delta x$, $\delta\beta
xy$ against $\beta\delta xy$, and $\gamma\alpha$ against $\alpha\gamma$.

Numerically, take $\alpha=\gamma=1$ and $\beta=\delta=0.1$, so the interior rest point
lies at $x=\gamma/\delta=10$ and $y=\alpha/\beta=10$. Starting at $(10.5,10)$ and
integrating with a fourth-order Runge–Kutta step of $0.0002$ over sixty time units, $H$
varies by less than $10^{-13}$, which is round-off rather than drift. The orbit returns
to its starting height after $6.2844$ time units, against the small-oscillation
prediction $2\pi/\sqrt{\alpha\gamma}=6.2832$.

Start further out and the period lengthens: $6.50$ from $(15,6)$, $6.82$ from $(20,5)$
and $7.83$ from $(30,3)$. Linearising about the rest point gives eigenvalues
$\pm i\sqrt{\alpha\gamma}$, a pure imaginary pair, which is the algebraic signature of a
centre.

The time averages are exact. From $\dot y/y=\delta x-\gamma$, integrating over one period
gives $\ln y(T)-\ln y(0)=\delta\int x\,dt-\gamma T=0$, so the mean of $x$ over a period is
$\gamma/\delta=10$. The numerical orbits give $10.0002$ for both means. A predator–prey
system spends its time so that the average prey density is exactly the value at which the
predators break even.

### The significance

The model founded mathematical ecology and remains the standard first example of
nonlinear population dynamics. Its descendants include fisheries models, host–parasite
systems and the SIR equations of epidemiology, where the susceptible–infective
interaction has the same product form. Adding diffusion to the reaction terms produces
travelling waves; adding a carrying capacity produces damped oscillations instead of
neutral ones.

That contrast is the model’s main lesson. The neutral cycle is fragile: give the prey a
logistic self-limitation and the rest point acquires a negative trace, so the centre
becomes a spiral sink and the cycle decays. Cycles that persist in the field, such as
the hare and lynx records, need a mechanism that sustains them.

### The connections

**[186](#w186)** adds diffusion to reaction terms of exactly this kind, turning a
well-mixed cycle into a spatial pattern or a travelling wave. **[201](#w201)** gives
Hamilton’s equations; because $H$ is conserved, this system is a one-degree-of-freedom
conservative flow on level sets, with the same geometry as a Hamiltonian system.
**[253](#w253)** gives the Nash equilibrium, and the replicator equation of evolutionary
game theory has this system’s form, with its interior rest point playing the part of the
mixed equilibrium.

### The reflection

These equations show how easily a model can produce a rhythm without explaining it. The
period belongs to the parameters; the amplitude belongs to history. That division is what
later work had to repair, and it is why the neutral cycle is taught as a warning as much
as an example.
