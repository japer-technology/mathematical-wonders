---
id: '180'
slug: green-functions
title: Green’s functions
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
  latex: L G(x,x')=\delta (x-x')
  source: L G(x,x′)=δ(x-x′)
  confidence: high
  notes: []
symbols:
  - symbol: x
    meaning: the observation point, where the solution is evaluated
    status: unverified
  - symbol: x'
    meaning: the source point, where the delta is concentrated
    status: unverified
  - symbol: L
    meaning: a linear differential operator acting in the observation variable
    status: unverified
  - symbol: L^{*}
    meaning: the formal adjoint of L, used in the defining identity for the delta
    status: unverified
  - symbol: δ
    meaning: the Dirac delta, a distribution rather than a function, defined by its action on test functions
    status: unverified
  - symbol: G(x,x')
    meaning: the Green's function, the response at x to a unit point source at x prime
    status: unverified
  - symbol: f
    meaning: the source density in the equation being solved
    status: unverified
  - symbol: u
    meaning: the solution of the equation with source f
    status: unverified
  - symbol: ξ
    meaning: the source point in the one-dimensional demonstration
    status: unverified
connection: "one point source ↔ the solution for every source"
payoff: "A two-point function that solves an equation for every source with one integral"
connections:
  - '178'
  - '181'
  - '182'
sources: []
status: editorial-review
accessibility:
  spoken: 'Applying the operator to the Green’s function of two positions gives a spike concentrated at the source point and nothing anywhere else.'
  equations:
    - alt: 'G of x and xi equals x times one minus xi when x is at most xi, and xi times one minus x when x is at least xi; equivalently the smaller of x and xi minus their product.'
      note: the Dirichlet kernel on the unit interval
    - alt: 'u of x equals the integral from zero to one of G of x and xi, which evaluates to x times one minus x divided by two.'
      note: the solution obtained by integrating the kernel against a constant source
  status: auto
editorial:
  imported: false
  word_count: 1025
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
    - the 1828 essay and Thomson’s revival were checked against the recorded work and external accounts; the Crelle reprint of 1850–1854 is now recorded in the bibliography as green1850
    - the distributional reading of the delta source needs review by a mathematician working with distributions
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

A point source is an impossibility taken seriously. Put a finite charge into a
space of no width and the density is infinite; no function has that graph. Yet
the response of a linear system to such a source is a perfectly ordinary
function of two positions, and once that function is known the response to any
source is one integral away.

Green’s function is that response. It splits a differential equation into two
questions that are usually tangled: what the operator does, and what this
problem asks of it. The first is answered once, by a function of two points;
the second is answered by an integral.

### The expression

The displayed equation defines a distribution, with boundary conditions
attached. $L$ is a linear differential operator acting in the variable $x$,
$\delta$ is the Dirac delta, $x'$ is the source point and $x$ the observation
point; in more than one dimension both are vectors.

The content is not pointwise. The delta is defined by what it does to a test
function, so $LG=\delta(x-x')$ is shorthand for a statement about integrals:
for every smooth $\phi$ supported away from the boundary,
$\int G(x,x')L^{*}\phi(x)\,dx=\phi(x')$.

Two conditions complete the problem: $L$ has smooth coefficients, and the
boundary conditions are homogeneous and imposed on $G$ as a function of $x$.
Without them $G$ is not unique, since any solution of the homogeneous equation
may be added. The equation is a definition; the representation formula that
follows is a theorem.

### The meaning

$G$ is an inverse. If $L$ were a matrix, solving $Lu=f$ would be $u=L^{-1}f$.
In the continuous case the two matrix indices become two points and the
inverse becomes a kernel: $u(x)=\int G(x,x')f(x')dx'$.

$G$ is an influence function. It says how much a unit source at $x'$ lifts the
solution at $x$. Double the source and the lift doubles; two sources give the
sum. Linearity does the work, and the boundary conditions are already inside
$G$.

And $G$ is reciprocal. For a self-adjoint $L$ with the same boundary
conditions in both slots, $G(x,x')=G(x',x)$. A charge at $A$ measured at $B$
gives the same potential as a charge at $B$ measured at $A$. The agreement is
a theorem, and it fails once the operator stops being self-adjoint.

### The symbols

$x$ is where the solution is evaluated and $x'$ where the source sits; in one
dimension both are numbers on an interval, in three they are vectors. $L$ is
the operator, $L^{*}$ its formal adjoint, $\delta$ the delta. $G(x,x')$ is the
kernel, $f$ the source density, $u$ the solution.

$\xi$ is the source point in the demonstration, and $\min(x,\xi)$ is the
smaller of the two. Signs must be fixed once. With $L=-d^2/dx^2$ the Dirichlet
kernel below is positive; with $L=d^2/dx^2$ it is negative, and the jump
condition changes sign with it.

### The discovery

George Green published the idea in 1828 in a self-published essay on
electricity and magnetism, printed at Nottingham by subscription. He was a
miller; the essay sold poorly and was largely ignored until William Thomson
took it up in the 1840s. The technique is in the essay, applied to
electrostatics: a singular solution of the homogeneous equation, matched
across the source point.

The name came later, and so did the delta. Green had no delta function: he
worked with a function that solves the homogeneous equation on each side of
the source and obeys a jump condition across it. Reading the modern equation
without the jump condition loses the mechanism. Dates and the Thomson episode
need primary-source checks.

### The insight

The delta is a functional, and the equation is an integration by parts in
disguise. Let $L$ be self-adjoint on functions satisfying the boundary
conditions, and let $u$ solve $Lu=f$ with those conditions. If $LG=\delta$ at
$x'$ with the same conditions, self-adjointness gives
$\int(LG)u=\int G(Lu)=\int Gf$, the boundary terms cancelling because both
functions satisfy the same conditions. The left side is $u(x')$ by the
defining property of the delta, so $u(x')=\int G(x,x')f(x)\,dx$.

Two consequences follow without further work. The formula is a reciprocity
theorem: the left side does not care which variable is called which, so $G$
must be symmetric. And $G$ exists exactly when $L$ is invertible, which fails
at the eigenvalues of the associated Sturm–Liouville problem, where the
resolvent has poles.

### The demonstration

Take the Dirichlet problem on $(0,1)$ for $L=-d^2/dx^2$: $-G''=\delta(x-\xi)$
with $G(0)=G(1)=0$.

Away from $\xi$ the equation is $G''=0$, so $G$ is linear on each side: $ax+b$
for $x<\xi$ and $cx+d$ for $x>\xi$. The boundary conditions give $b=0$ and
$c+d=0$. Two conditions at $\xi$ finish it. Continuity gives $a\xi=c\xi+d$.
Integrating across $\xi$ gives $G'(\xi+)-G'(\xi-)=-1$, since the integral of
$-G''$ over a small interval is $-1$. With $d=-c$ and $a=c+1$ these give
$(c+1)\xi=c\xi-c$, hence $c=-\xi$, $a=1-\xi$ and $d=\xi$. Therefore

$$
G(x,\xi)=\begin{cases}x(1-\xi), & x\le\xi,\\ \xi(1-x), & x\ge\xi,\end{cases}
=\min(x,\xi)-x\xi .
$$

The closed form on the right shows the symmetry at sight and gives
$G(\xi,\xi)=\xi(1-\xi)$, so $G(1/2,1/2)=1/4$. The jump is checkable directly:
at $\xi=1/2$ the left derivative is $1/2$, the right derivative is $-1/2$, and
the difference is $-1$.

Now the payoff. With $f=1$,

$$
u(x)=\int_0^1G(x,\xi)\,d\xi=\frac{x^2(1-x)}{2}+\frac{x(1-x)^2}{2}=\frac{x(1-x)}{2}.
$$

Differentiating twice gives $-u''=1$, and $u(0)=u(1)=0$. Numerically
$u(0.2)=0.08$, $u(0.5)=0.125$ and $u(0.75)=0.09375$, matching the closed form
to ten decimal places. The boundary conditions were used once, to build $G$,
and never again: that is the practical gain.

### The significance

Electrostatics is the historical case. For $L=-\nabla^2$ in free space,
$G=1/(4\pi|x-x'|)$, so Coulomb’s law and the method of images become
statements about the kernel of a domain: a charge above a grounded plane is
equivalent to a mirror charge below it.

Numerically, discretising $G$ on the boundary rather than in the interior
reduces a three-dimensional problem to a two-dimensional one, which is why
exterior acoustic problems are computed by boundary elements.

In operator theory, $(L-\lambda)^{-1}$ has $G$ as its kernel and poles at the
eigenvalues, so spectral theory and Green’s functions are two descriptions of
one object.

### The connections

**[178](#w178)** turns the operator into division, and the transform of $G$ is
the reciprocal of the transformed operator: transfer function and Green’s
function are one object seen in two domains.

**[181](#w181)** is the operator itself. For $L=-\nabla^2$ the kernel turns
boundary data into interior values, and that is what solving Laplace’s
equation in a domain amounts to.

**[182](#w182)** is the equation the kernel solves when the source is not a
point; the representation $u=\int Gf$ is Poisson’s solution operator, and the
jump argument here is the one that pins down a point-charge potential.

### The reflection

Solving a linear differential equation twice is redundant. The operator and
its boundary conditions determine one kernel, and every source is then an
integral against it. The price is that the kernel belongs to the domain:
change the boundary and it must be rebuilt, which is why the method of images
is a catalogue of shapes rather than a single formula.
