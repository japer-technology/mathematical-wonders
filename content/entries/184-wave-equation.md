---
id: '184'
slug: wave-equation
title: Wave equation
part:
  numeral: XII
  slug: differential-equations
  title: Differential Equations, Nonlinearity & Chaos
discipline: differential equations
themes:
  - differential-equations
  - dynamics
  - chaos
expression:
  kind: math
  latex: '\partial ^{2}u/\partial t^{2}=c^{2}\nabla ^{2}u'
  source: ∂²u/∂t²=c²∇²u
  confidence: high
  notes: []
symbols:
  - symbol: u
    meaning: the displacement of the medium, or any other quantity carried by the wave, at position x and time t
    status: unverified
  - symbol: t
    meaning: time, the variable in which the equation is second order
    status: unverified
  - symbol: x
    meaning: position in space, a single coordinate on a string and a vector in two or three dimensions
    status: unverified
  - symbol: c
    meaning: the propagation speed, in metres per second, set by the medium rather than by the initial disturbance
    status: unverified
  - symbol: ∇²
    meaning: the Laplacian, the sum of the second partial derivatives in the spatial variables
    status: unverified
  - symbol: f, g
    meaning: arbitrary profile functions of one variable, one travelling in each direction
    status: unverified
  - symbol: ξ, η
    meaning: the characteristic coordinates x minus c t and x plus c t
    status: unverified
connection: "a plucked shape ↔ two profiles sliding apart at fixed speed"
payoff: "The prediction that wave profiles travel at a fixed speed without changing shape"
connections:
  - '183'
  - '179'
  - '180'
sources: []
status: editorial-review
accessibility:
  spoken: The second rate of change of displacement in time equals the wave speed squared times the Laplacian of displacement, so curvature in space produces acceleration in time.
  equations:
    - alt: u of x and t equals f of x minus c t plus g of x plus c t, a sum of one profile travelling right and one travelling left.
      note: d’Alembert’s general solution in one dimension
    - alt: u of x and t equals one half of the quantity f of x minus c t plus f of x plus c t, for a string released from rest.
      note: the solution for zero initial velocity
  status: auto
editorial:
  imported: false
  word_count: 1085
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
    - the Euler and Daniel Bernoulli roles in the priority dispute are verified against published accounts but have no entries in research/references.bib (keys euler1748, dbernoulli1753 proposed)
    - the small-amplitude derivation from tension and linear density is asserted, not carried out
    - the factorisation, propagation-speed and initial-data claims c3, c4 and c5 have no bibliography entry (key evans2010 proposed)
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

Pluck a guitar string and the disturbance reaches the bridge without changing
shape. A shout crosses a valley and arrives as a shout, not as a smear of
sound. A radio signal carries its modulation for a thousand kilometres and the
modulation survives. Three substances, one line of mathematics, and a
signature none of them could have been expected to share: the profile is
preserved.

Preservation separates this equation from its neighbour. A warm patch in a
metal bar blurs because the heat equation has one time derivative; a plucked
string does not blur because the wave equation has two. That difference in
order decides whether detail is destroyed as it spreads or carried intact.

The second derivative also imposes a speed limit. A point stays exactly still
until the disturbance reaches it, and nothing arrives late.

### The expression

The displayed expression is a second-order linear hyperbolic partial
differential equation. On a string it reads $u_{tt}=c^{2}u_{xx}$; in three
dimensions the Laplacian collects the three spatial second derivatives. The
left side is the acceleration at a fixed point; the right side is the
curvature, scaled by the square of the wave speed.

Three conditions belong to the statement. The speed $c$ is constant, so the
medium is uniform. The equation is undamped, so no energy is removed as the
wave travels. And the coefficient of the time derivative must be positive;
with the opposite sign the equation would be elliptic, like Laplace’s, and
would carry no wave at all.

A second time derivative requires two pieces of initial data: displacement and
velocity. The equation is also symmetric under $t\to -t$, which is why a film
of a wave looks equally plausible played backwards.

### The meaning

Curvature is acceleration. Where the string bends, the tension on the two
sides of a small segment points in slightly different directions, and the
resultant pull is proportional to the curvature. The segment accelerates
towards the inside of the bend.

The consequence is that a bend does not stay where it is. It moves to where
the neighbouring bend is, and the whole profile translates. In one dimension
the operator factors into two first-order pieces, one for each direction of
travel, and each piece carries a profile without altering it. In three
dimensions that factorisation fails, but the characteristic cone survives, and
signals still travel at $c$ and never faster.

### The symbols

$u$ is the displacement of the medium from equilibrium, at position $x$ and
time $t$. $c$ is the wave speed in metres per second, fixed by tension and
linear density for a string and by permittivity and permeability for light.
$\nabla^2$ is the Laplacian, applied to the spatial coordinates alone.

$f$ and $g$ are arbitrary profile functions of a single argument, one for each
direction. $\xi=x-ct$ and $\eta=x+ct$ are the characteristic coordinates; a
function of $\xi$ alone is constant along the line $x-ct=\text{constant}$.

### The discovery

The equation was integrated in general before its physics was settled.
d’Alembert published a memoir on the vibrating string in 1747 in which he
obtained the travelling-profile solution and so solved the first partial
differential equation of any consequence. He then restricted the admissible
initial shapes to curves smooth enough for his method to work.

That restriction started an argument. Euler allowed a broader class of initial
curves; Daniel Bernoulli argued that every motion of the string was a
superposition of its harmonics. Settling the question required a definition of
what a function is. The dispute is usually treated as the beginning of the
analysis that Fourier completed half a century later. The dates and the
priority order need checking against the published memoirs.

### The insight

Factor the operator. In one dimension,

$$
\partial_{t}^{2}-c^{2}\partial_{x}^{2}
=\left(\partial_{t}-c\partial_{x}\right)\left(\partial_{t}+c\partial_{x}\right),
$$

and the equation says that the product applied to $u$ is zero. In
characteristic coordinates $\xi=x-ct$ and $\eta=x+ct$ the equation collapses
to $\partial^{2}u/\partial\xi\partial\eta=0$, whose general solution is a sum
of a function of $\xi$ and a function of $\eta$.

That is the whole mechanism. The equation does not describe a shape evolving
at a place; it describes two shapes sliding through each other, one to the
left and one to the right, each blind to the other. Finite propagation speed,
sharp wavefronts and the method of characteristics all follow from this
factorisation.

### The demonstration

Put a triangular pulse on an infinite string, centred at the origin, of height
$0.01$ metres and half-width $0.25$ metres, and release it from rest. With no
initial velocity the solution is

$$
u(x,t)=\tfrac{1}{2}\left[f(x-ct)+f(x+ct)\right].
$$

At $t=0$ the two terms are equal and add to $f(x)$, and the time derivative
cancels, so both initial conditions hold. Substituting any function of $x-ct$
into the equation confirms the rest.

Take a string of linear density $0.01$ kilograms per metre under $100$
newtons, so that $c=\sqrt{100/0.01}=100$ metres per second. After $0.002$
seconds the front has moved $0.2$ metres. At the centre,
$u(0)=0.5\,[f(-0.2)+f(0.2)]=0.5\,[0.002+0.002]=0.002$ metres: the peak has
already fallen to a fifth of its height. At $x=0.3$,
$u=0.5\,[f(0.1)+f(0.5)]=0.5\,[0.006+0]=0.003$ metres. At $x=0.5$ the value is
zero, because the leading edge has reached only $0.45$ metres and the
disturbance has not arrived.

The area under the profile is $0.0025$ square metres at the start, and
numerical integration returns the same value at $t=0.002$ and at $t=0.02$. The
pulse has split into two half-height copies carrying half the area each, and
each copy keeps its triangular shape exactly.

### The significance

Finite propagation makes the equation computable. Information moves along
characteristics, so a numerical scheme must respect them: a step with
$\Delta t$ larger than $\Delta x/c$ lets the numerical wave outrun the
physical one, and the result grows without bound. That is the
Courant–Friedrichs–Lewy condition.

The same structure organises seismology. Compression waves and shear waves
travel at different speeds through rock, and the interval between their
arrivals at a station locates the earthquake. In three dimensions a sharp
pulse stays sharp; in two dimensions it leaves a wake behind it, which is why
a flat pond carries ripples after a single stone.

### The connections

**[183](#w183)** shares the Laplacian and differs in the order of the time
derivative; that single change turns smoothing into propagation.
**[179](#w179)** supplies the normal modes of a finite string, the
eigenfunctions of the same spatial operator with fixed ends, whose
superposition gives the standing waves of a musical instrument.
**[180](#w180)** gives the retarded Green’s function, which for this equation
is supported on the light cone and is zero wherever a signal could not yet
have arrived.

### The reflection

What the equation asserts is not that waves exist but that a particular
factorisation holds, and every qualitative feature follows from it: the speed,
the two directions, the sharp fronts, the need for two initial conditions. A
medium that satisfies the factorisation cannot transmit a disturbance faster
than $c$, and no ingenuity in the source changes that.
