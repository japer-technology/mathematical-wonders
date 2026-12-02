---
id: '179'
slug: sturm-liouville-theory
title: Sturm–Liouville theory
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
  latex: -(py')' +qy=\lambda wy
  source: -(py′)′+qy=λwy
  confidence: medium
  notes:
  - 'left in math mode as variables: py, qy, wy'
symbols:
  - symbol: x
    meaning: position on the interval from a to b
    status: verified
  - symbol: y
    meaning: the eigenfunction, a function of x satisfying the equation and the boundary conditions
    status: verified
  - symbol: y'
    meaning: the derivative of y with respect to x
    status: verified
  - symbol: p(x)
    meaning: the coefficient differentiated together with y prime, positive on the interval
    status: verified
  - symbol: q(x)
    meaning: a potential term, continuous but of either sign
    status: verified
  - symbol: w(x)
    meaning: the weight, positive, measuring how much medium sits at each point
    status: verified
  - symbol: λ
    meaning: the eigenvalue, the constant by which the operator multiplies an eigenfunction
    status: verified
  - symbol: λₙ, yₙ
    meaning: the nth eigenvalue and its eigenfunction, ordered with lambda increasing to infinity
    status: verified
  - symbol: n
    meaning: the mode index, which also counts the interior zeros of the eigenfunction
    status: verified
  - symbol: a, b
    meaning: the endpoints of the interval, where the boundary conditions are imposed
    status: verified
connection: "two boundary conditions ↔ a discrete set of allowed frequencies"
payoff: "The reason boundary conditions select a discrete, orthogonal set of allowed frequencies"
connections:
  - '103'
  - '183'
  - '184'
sources:
- sturm1836
- liouville1836
- fourier1822
status: editorial-review
accessibility:
  spoken: 'Minus the derivative of p times the derivative of y, plus q times y, equals lambda times w times y: a stiffness term, a potential, and a weight, all scaled by an eigenvalue.'
  equations:
    - alt: 'The eigenfunctions are sine of n pi x and the eigenvalues are n squared pi squared, for n equal to one, two, three and so on.'
      note: the spectrum of the Dirichlet problem on the unit interval
    - alt: 'The integral of the square of y prime from zero to one, divided by the integral of y squared, equals one third divided by one thirtieth, which is ten.'
      note: the Rayleigh quotient evaluated at the trial function x times one minus x
    - alt: 'The boundary term at a and b equals lambda n minus lambda m times the weighted integral of the product of the two eigenfunctions.'
      note: the identity that forces orthogonality
  status: auto
editorial:
  imported: false
  word_count: 1146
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
    - checked in wave 4 - Sturm 1836 (JMPA 1, 106-186) and Liouville 1836 (JMPA 1, 253-265) read against the numdam scans; Liouville's memoir states infinitely many real eigenvalues, weighted orthogonality and the zero-count; the Rayleigh quotient example recomputed (ten against pi squared 9.8696, an excess of 1.3 per cent)
    - the Rayleigh minimisation principle needs a named source (Rayleigh's Theory of Sound, proposed)
    - the body said Fourier wrote the sine series two decades earlier, in 1822, which is fourteen years; the body now says fourteen years (fixed on 2026-11-27)
    - the body said the two 1836 papers were written independently, but Liouville's memoir builds on Sturm's; the body now says so (fixed on 2026-11-27)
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

A guitar string clamped at both ends will not sound at any pitch you ask for.
It sounds at a discrete set, decided by the clamps as much as by the string.
The wave equation inside the string admits a continuum of spatial shapes at a
continuum of frequencies; two boundary conditions discard all but a countable
family.

Sturm–Liouville theory is the general form of that selection: a second-order
equation in a self-adjoint shape, with boundary conditions, produces a
discrete sequence of eigenvalues and a family of eigenfunctions orthogonal
with respect to a weight. Musical notes and confined energies are countable
for this reason.

### The expression

The displayed equation is an eigenvalue problem, not an equation to be solved
once for a single $y$. For each $\lambda$ it is linear and homogeneous, so
$y=0$ always solves it; a nontrivial solution exists only for special
$\lambda$, the eigenvalues, and the corresponding functions are the
eigenfunctions.

Each part has a job. $p>0$ is differentiated together with $y'$, and writing
$-(py')'$ rather than $-p\,y''-p'\,y'$ is what makes the operator symmetric.
$q$ is a potential; $w>0$ is the weight, placed on the right because the
eigenfunctions are orthogonal with respect to $w$.

The hypotheses define the regular case: $p$, $q$ and $w$ continuous, $p$ and
$w$ strictly positive on $[a,b]$, and two separated boundary conditions. For
that case the theory is a theorem, not a heuristic.

### The meaning

An eigenfunction is a shape the operator does not distort, only scales. The
operator differentiates twice and reassembles; most functions come out changed
in shape, and a few come out multiplied by a constant.

The weight $w$ measures how much medium sits at each point — density for a
string, heat capacity for a rod. Orthogonality with weight,
$\int w\,y_ny_m=0$, is independence in the sense of energy rather than in the
sense of pointwise values.

The family is also complete: any reasonable function with the right boundary
behaviour expands in these modes, and the symmetric matrix case is the
finite-dimensional shadow of that theorem.

### The symbols

$x$ is position on $[a,b]$; $y$ is the eigenfunction and $y'$ its derivative
in $x$. The functions $p$, $q$ and $w$ are given, with $p$ and $w$ strictly
positive: $p$ is stiffness or diffusivity, $q$ a potential, $w$ the weight.
$\lambda$ is the eigenvalue.

$\lambda_n$ and $y_n$ are the nth eigenvalue and eigenfunction, ordered so
that $\lambda_1<\lambda_2<\cdots$ and $\lambda_n\to\infty$; the index $n$ also
counts the interior zeros of $y_n$, which is Sturm’s oscillation theorem.
$(f,g)_w$ denotes $\int wfg\,dx$, the inner product in which the
eigenfunctions are orthogonal.

### The discovery

Two papers in one journal volume in 1836, from two
colleagues in Paris. Sturm and Liouville were both working on heat conduction
in bars whose properties vary along their length, and each found that the
eigenfunction expansion survives when the coefficients are not constant;
Liouville’s memoir builds on Sturm’s and cites it.
Fourier had written the sine series fourteen years earlier, in 1822, without a
general justification. What Sturm and Liouville supplied was the reason: the
expansion exists because the operator is self-adjoint, not because sines are
convenient.

The operator formulation, with its Hilbert space and spectral theorem, came in
the twentieth century and made their computation a special case. Dates need
checking.

### The insight

The whole theory is one integration by parts, and the boundary conditions are
what make it work. Take two eigenfunctions and form the difference of the two
equations multiplied crosswise. The $q$ terms cancel, and integrating the $p$
terms by parts leaves a boundary term and nothing else:

$$
\bigl[-(p\,y_n'\,y_m-p\,y_m'\,y_n)\bigr]_a^b
=(\lambda_n-\lambda_m)\int_a^b w\,y_ny_m\,dx .
$$

The boundary term vanishes, because at each endpoint $y$ and $py'$ satisfy the
same linear relation for both eigenfunctions, so the determinant of the two
pairs is zero. Hence $(\lambda_n-\lambda_m)\int w\,y_ny_m=0$. Distinct
eigenvalues give orthogonal eigenfunctions; taking $m=n$ and allowing complex
$\lambda$ gives real eigenvalues.

The lesson is precise: the boundary conditions do not merely select solutions
from a family already there. They make the operator symmetric, and symmetry
produces both the reality of the spectrum and the orthogonality of the modes.

### The demonstration

The Dirichlet problem on $(0,1)$ with $p=1$, $q=0$ and $w=1$ reads
$-y''=\lambda y$ with $y(0)=y(1)=0$. For $\lambda=k^2>0$ the solutions are
$A\cos kx+B\sin kx$; the condition at $0$ forces $A=0$, and the condition at
$1$ forces $\sin k=0$, so $k=n\pi$. For $\lambda\le0$ the solutions are
exponential or linear and cannot vanish at both ends. The spectrum is
therefore

$$
y_n(x)=\sin(n\pi x),\qquad \lambda_n=n^2\pi^2,\qquad n=1,2,3,\dots
$$

Orthogonality is checkable by quadrature: the integral of
$\sin(3\pi x)\sin(5\pi x)$ is $0$, and that of $\sin^2(3\pi x)$ is $1/2$. The
first vanishes because the product is a difference of cosines at whole
multiples of $2\pi x$.

The Rayleigh quotient turns the eigenvalue into a minimisation. For this
operator $\lambda_1$ is the least value of $\int y'^2/\int y^2$ over nonzero
admissible $y$. Take $y=x(1-x)$, whose derivative is $1-2x$. Then

$$
\frac{\int_0^1 y'^2\,dx}{\int_0^1 y^2\,dx}=\frac{1/3}{1/30}=10,
$$

against $\pi^2=9.8696$. The trial function is not an eigenfunction, so the
inequality is strict and the excess of $1.3$ per cent measures how far it sits
from the true mode.

### The significance

Fourier series are the case $p=w=1$, $q=0$, and the choice between sine and
cosine series is a choice of boundary condition rather than of convenience:
clamped ends give sines, insulated ends give cosines, and mixed ends give a
shifted spectrum.

Normal modes follow. The eigenvalues are squared frequencies, so a string’s
second harmonic has twice the frequency of the first and a node at the
midpoint, which is why touching a guitar string there suppresses the
fundamental and leaves the octave.

The time-independent Schrödinger equation on an interval is a regular problem
of this kind, so confinement to a finite region produces discrete energies, a
consequence of the boundary conditions rather than an extra postulate.

For a tapered rod, no elementary formula exists, but the theory still
guarantees real eigenvalues and a complete orthogonal family: the numbers must
be computed, not doubted.

### The connections

**[103](#w103)** is the finite-dimensional case. A symmetric matrix has real
eigenvalues and an orthogonal eigenbasis, and the vanishing boundary term here
plays the role that symmetry plays there.

**[183](#w183)** expands its solution in these eigenfunctions, and each mode
decays at the rate $\lambda_n$; orthogonality is what lets the coefficients be
extracted one at a time.

**[184](#w184)** uses the same functions as normal modes, with the eigenvalues
appearing as squared frequencies, so the nodal pattern of a vibrating string
is a level set of such an eigenfunction.

### The reflection

On the whole real line, $-y''=\lambda y$ has the solutions $e^{ikx}$ for every
real $k$ and no eigenvalues at all: there is no boundary to quantise anything.
The countable spectrum is a product of the interval and the conditions at its
ends; the ends of the string are where a continuum is cut down to a scale.
