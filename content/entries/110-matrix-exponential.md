---
id: '110'
slug: matrix-exponential
title: Matrix exponential
part:
  numeral: VII
  slug: linear-algebra
  title: Linear Algebra
discipline: linear algebra
themes:
  - linear-algebra
  - matrices
  - eigenvalues
expression:
  kind: mixed
  latex: e^{At}=\sum (At)^{n}/n!
  source: e^{At}=Σ (At)ⁿ/n!
  confidence: medium
  notes:
    - 'left in math mode as variables: At'
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: A
    meaning: a fixed square matrix of order n, the generator of the flow
    status: unverified
  - symbol: t
    meaning: a real scalar parameter, usually a time
    status: unverified
  - symbol: s
    meaning: a second real parameter, so that the flows at times s and t compose
    status: unverified
  - symbol: n
    meaning: the index of summation in the series, and also the order of A
    status: unverified
  - symbol: I
    meaning: the identity matrix, used because the zero-th power of A is defined to be I
    status: unverified
  - symbol: λ
    meaning: an eigenvalue of A, so that the matching eigenvalue of the exponential is e to the power lambda t
    status: unverified
  - symbol: x(t)
    meaning: a state vector evolving under the differential equation x dot equals A x
    status: unverified
connection: "a linear differential equation ↔ a matrix power series"
payoff: "One power series that contains the entire continuous-time behaviour of every linear system, decay and oscillation included"
connections:
  - '102'
  - '111'
  - '100'
sources: []
status: editorial-review
accessibility:
  spoken: The exponential of A times t equals the sum over n of A t raised to the power n, divided by n factorial.
  equations:
    - alt: The derivative with respect to t of e to the power A t equals A times e to the power A t, obtained by differentiating the series term by term.
      note: the defining differential equation
    - alt: N is the two by two matrix with first row zero, one and second row zero, zero; its exponential at time t is the two by two matrix with first row one, t and second row zero, one.
      note: the nilpotent example
    - alt: A is the nilpotent matrix with a one above the diagonal, B is its transpose, e to the A times e to the B is the matrix with rows two, one and one, one, while e to the A plus B is approximately the matrix with rows one point five four three, one point one seven five and one point one seven five, one point five four three.
      note: the non-commuting counterexample
  status: auto
editorial:
  imported: false
  word_count: 1027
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
    - the priority history of the exponential in Lie theory awaits a check against the recorded works
    - the scaling-and-squaring account is supported by the Moler and Van Loan survey; an independent numerical review remains
    - claims c1, c2, c4 and c6 are now based on hall2003; claims c3 and c5 await recorded sources; hirsch1974 and hornjohnson2013 are now recorded in the bibliography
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

A number can be exponentiated one term at a time because its powers make sense.
A square matrix has powers too, so the same series can be written for it, and
it converges for every matrix and every value of the parameter. The object it
produces is not a curiosity: it is the map that carries an initial state to the
state at a later time for any linear system of differential equations. One
power series therefore contains the whole continuous-time behaviour of a linear
system, decay and oscillation included.

### The expression

$e^{At}=\sum_{n\ge0}(At)^n/n!$ is a definition, with $A^0=I$, and the content
of the entry is that the definition is legitimate and useful. The sum is taken
among square matrices of a fixed size, with entries real or complex, and $t$ is
a scalar parameter, usually a time. Convergence is absolute and uniform on
bounded intervals, because $\|(At)^n\|/n!$ is bounded by
$(\|A\|\,|t|)^n/n!$, whose sum is $e^{\|A\|\,|t|}$; the series therefore defines
a continuous matrix-valued function of $t$.

Two warnings belong here. The exponential is not applied entry by entry:
$e^{At}$ is not the matrix with entries $e^{a_{ij}t}$. And the series is defined
only for square matrices, since $A^n$ requires a product of $A$ with itself.

### The meaning

The exponential is a flow. For each $t$, $e^{At}$ is a linear map on state
space, and column $j$ of $e^{At}$ is the state at time $t$ of a system that
started at the $j$-th basis vector. The family satisfies
$e^{As}e^{At}=e^{A(s+t)}$ for all $s,t$, because $As$ and $At$ commute, so
moving forward by $s$ and then by $t$ is the same as moving forward by $s+t$.
Each member is invertible, with inverse $e^{-At}$, so the flow can be run
backwards.

The determinant measures volume. Since $\det e^{At}=e^{t\operatorname{tr}A}$,
every volume expands or contracts at one rate fixed by the trace, and a
divergence-free system preserves volume.

### The symbols

$A$ is a fixed square matrix of order $n$, the generator of the flow. $t$ and
$s$ are real parameters, the times. $n$ indexes the terms of the series as well
as counting the rows of $A$; context distinguishes the two. $I$ is the
identity, needed because $A^0=I$. $\lambda$ is an eigenvalue of $A$, and $x(t)$
is a state vector evolving under $\dot x=Ax$.

### The discovery

The series is old: the exponential of a linear substitution appears in
nineteenth-century work on differential equations and in Lie’s theory of
one-parameter groups, where $e^{At}$ is the group element generated by the
infinitesimal transformation $A$. This passage is **unverified for
publication**; the attributions are standard, but the recorded works have not yet been checked against the dates.

What is modern is the understanding of how badly the definition behaves in
computation. A survey by Cleve Moler and Charles Van Loan, published in 1978
and revised in 2003, collected nineteen methods and found that most fail on
some ordinary matrices. The series that defines the object is among the least
reliable ways to evaluate it.

### The insight

The exponential converts an infinitesimal rule into a finite one. Differentiate
the series term by term:

$$
\frac{d}{dt}e^{At}=\sum_{n\ge1}\frac{A^nt^{n-1}}{(n-1)!}=A\,e^{At}.
$$

The same computation with the factor on the left gives $e^{At}A$, since $A$
commutes with its own powers. Hence $x(t)=e^{At}x(0)$ solves $\dot x=Ax$, and
uniqueness for linear equations makes it the only solution. Solving the system
is replaced by evaluating one function.

The same mechanism explains the limits. Because the exponent is a matrix
product, $e^{A+B}=e^Ae^B$ requires $AB=BA$. When the matrices do not commute,
the discrepancy is measured by commutators, and the correct formula is the
Baker–Campbell–Hausdorff expansion.

### The demonstration

First, a nilpotent matrix. Since $N^2=0$, the series stops after two terms, so

$$
N=\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
e^{Nt}=I+Nt=\begin{pmatrix}1&t\\0&1\end{pmatrix},
$$

which is exact for every $t$, not an approximation.

Second, a rotation generator. With $J$ the matrix with rows $(0,-1)$ and
$(1,0)$, we have $J^2=-I$, and separating even and odd powers gives
$e^{Jt}=(\cos t)I+(\sin t)J$. At $t=\pi/2$ this is $J$ again, a quarter turn,
and $\det e^{Jt}=\cos^2t+\sin^2t=1$ matches $e^{t\operatorname{tr}J}=e^0$.

Third, the failure of the additive rule. Let $A$ and $B$ be the two elementary
matrices with a single $1$ off the diagonal:

$$
A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
B=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
e^{A}e^{B}=\begin{pmatrix}2&1\\1&1\end{pmatrix},\quad
e^{A+B}\approx\begin{pmatrix}1.543&1.175\\1.175&1.543\end{pmatrix}.
$$

The two results differ in the first decimal place, $2$ against $1.543$. Since
$A+B$ is the matrix with rows $(0,1)$ and $(1,0)$, whose square is $I$, its
exponential is $(\cosh1)I+(\sinh1)(A+B)$; the entries are $\cosh1\approx1.543$
and $\sinh1\approx1.175$. The reason for the mismatch is visible in the
products: $AB$ has its $1$ in the top left corner and $BA$ has it in the bottom
right, so the matrices do not commute.

### The significance

Linear systems of differential equations are the first application: $\dot x=Ax$
is solved by one matrix exponential, and inhomogeneous systems by integrating it
against the forcing. Control theory uses the same object as the state-transition
matrix, and discretising a controller at sample time $\Delta t$ requires
$e^{A\Delta t}$.

Probability supplies the second. A continuous-time Markov chain has a generator
$Q$ whose off-diagonal entries are transition rates, and the matrix of
transition probabilities over time $t$ is $e^{Qt}$.

Numerically, the definition is not the method. Software uses scaling and
squaring with Padé approximants: choose $s$ so that $A/2^s$ is small, evaluate a
rational approximation there, and square the result $s$ times.

### The connections

**[102](#w102)** gives the eigenvalue equation, and the exponential respects it:
$Av=\lambda v$ implies $e^{At}v=e^{\lambda t}v$, so the flow along an
eigenvector is a scalar exponential. **[111](#w111)** is the reason the
exponential is computable in finite terms: Cayley–Hamilton reduces every power
of $A$ of order $n$ or more to lower ones, so $e^{At}$ is a polynomial in $A$
of degree at most $n-1$. **[100](#w100)** gives the determinant, and
$\det e^{At}=e^{t\operatorname{tr}A}$ ties the two together: volume change
depends only on the trace.

### The reflection

The matrix exponential is a dictionary between two structures: the additive
algebra of matrices and the multiplicative group of invertible maps. Linearity
of the differential equation becomes linearity of the flow. What the dictionary
does not preserve is addition in the exponent, and nearly every mistake in the
subject is a failure to notice which operation is being translated.
