---
id: '107'
slug: cholesky-decomposition
title: Cholesky decomposition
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
  kind: math
  latex: A=LL^{\top}
  source: A=LLᵀ
  confidence: medium
  notes:
    - 'left in math mode as variables: LL'
symbols:
  - symbol: A
    meaning: a real symmetric positive-definite matrix of order n
    status: verified
  - symbol: L
    meaning: the lower triangular factor, with zero entries above the diagonal and positive diagonal entries
    status: verified
  - symbol: Lᵀ
    meaning: the transpose of L, which is upper triangular
    status: verified
  - symbol: l_jk
    meaning: the entry in row j and column k of L, zero when j is less than k
    status: verified
  - symbol: n
    meaning: the order of A and of L
    status: verified
  - symbol: x
    meaning: an arbitrary nonzero vector in the quadratic form x transpose A x
    status: verified
  - symbol: z
    meaning: a vector of independent unit-variance entries in the statistical reading
    status: verified
connection: "a symmetric positive-definite matrix ↔ a triangular square root"
payoff: "The half-cost square root of a symmetric positive definite matrix, whose failure at a specific entry doubles as a test"
connections:
  - '105'
  - '104'
  - '103'
sources:
  - cholesky1924
  - golub2013
  - hornjohnson2013
status: editorial-review
accessibility:
  spoken: The symmetric positive-definite matrix A equals L times L transpose, where L is lower triangular with a positive diagonal and is unique under that convention.
  equations:
    - alt: A is the three by three symmetric matrix with rows four, two, two; two, five, one; and two, one, five.
      note: the matrix used in the worked example
    - alt: L is the three by three lower triangular matrix with rows two, zero, zero; one, two, zero; and one, zero, two.
      note: the Cholesky factor of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1306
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
    - checked in verification wave - Cholesky died on 31 August 1918 and the method was published by Commandant Benoit in the Bulletin geodesique, volume 2 (1924), pages 67-77, matching the recorded basis; claims c1 and c3 were verified against Golub and Van Loan, Matrix Computations, fourth edition (the Cholesky factorisation theorem and its breakdown behaviour); claim c2 was verified against Horn and Johnson, Matrix Analysis (Sylvester’s criterion and the eigenvalue characterisation); the worked arithmetic in the demonstration was recomputed independently
    - the flop counts (n cubed over three against two n cubed over three) and the backward-stability claim were checked against Golub and Van Loan but still lack an independent numerical review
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

Elimination on a symmetric matrix spends roughly half its arithmetic
recomputing numbers that the symmetry already fixes. Cholesky’s method keeps
only that half. In exchange it acquires a property that ordinary elimination
lacks: the quantities it divides by, and the quantities it puts under a square
root, are all positive when the matrix is positive definite, and the run fails
at a specific entry when the matrix is not. The failure is information rather
than a wrong answer returned quietly, so the factorisation is a decomposition
and a test at once.

### The expression

For a real symmetric positive-definite matrix there is a lower triangular $L$
with positive diagonal entries for which $A=LL^{\top}$, and $L$ is unique.
Symmetric means $A^{\top}=A$, and positive definite means $x^{\top}Ax>0$ for
every nonzero $x$. Requiring the diagonal to be positive is what removes the
ambiguity; without it, each diagonal entry could be negated independently.

The condition can be tested before factorising. A symmetric matrix
is positive definite exactly when all its eigenvalues are positive, and exactly
when all its leading principal minors are positive. The second test is what
elimination performs implicitly, since the leading minors are the products of
the pivots.

A positive semidefinite matrix with a zero eigenvalue has no factor with a
positive diagonal, because some pivot would be zero; an indefinite matrix has no
real factor at all.

### The meaning

Completing the square removes one cross term from a quadratic form; the Cholesky
factor performs that removal for all variables at once. The identity
$x^{\top}Ax=\|L^{\top}x\|^2$ says that the change of variable $y=L^{\top}x$
turns the form into a plain sum of squares. Unlike a rotation, the change
respects an order: $y_1$ depends only on $x_1$, $y_2$ only on $x_1$ and $x_2$,
and so on.

That order is why the factor matters in statistics. If $z$ has independent
entries of unit variance and $x=Lz$, the covariance of $x$ is $LL^{\top}=A$. The
factor manufactures correlated data from independent noise, and $l_{jj}^2$ is
the variance of variable $j$ that remains once the first $j-1$ variables are
accounted for.

### The symbols

$A$ is the symmetric positive-definite matrix of order $n$. $L$ is lower
triangular, with $l_{jk}=0$ when $j<k$ and $l_{jj}>0$; $L^{\top}$ is its
transpose. $x$ is any nonzero vector in the quadratic form, and $z$ is a vector
of independent unit-variance entries in the statistical reading. The identity
uses the ordinary Euclidean norm.

### The discovery

André-Louis Cholesky was a French artillery officer and geodesist working on the
least-squares adjustment of triangulation networks, where the normal equations
are symmetric and positive definite by construction. He died in 1918 before the
work appeared in print; the method was published in 1924, in a geodesy
bulletin, through the efforts of a colleague. The attribution is a convenience
rather than a verdict, since closely related elimination appears in earlier
geodetic writing and the record of priority is not settled. The publication
details were checked against the recorded works on 2026-11-27: Cholesky died on
31 August 1918 and Commandant Benoit published the method in the Bulletin
géodésique 2 (1924), 67–77.

The statisticians’ name, the square-root method, describes the factor rather
than its discoverer.

### The insight

Symmetric elimination never destroys the structure it starts with. Eliminating
the first variable from a symmetric matrix subtracts a rank-one multiple of a
vector from the trailing block; the result, called the Schur complement, is
again symmetric and again positive definite. The reason is that the quadratic
form restricted to the remaining coordinates is the original form minimised
over the first coordinate. Induction follows: every pivot is positive, every
square root is real, and the process terminates.

Positivity does more than make the algorithm legal. It removes the need for
pivoting, because every entry of $L$ satisfies $l_{kj}^2\le a_{kk}$: the
diagonal entry $a_{kk}$ is the sum of squares of row $k$ of $L$, so no entry of
the factor exceeds the square root of the largest diagonal entry of $A$.
Cholesky is backward stable as written, on any symmetric positive-definite
matrix, in any variable order.

### The demonstration

Here is a three-by-three case:

$$
A=\begin{pmatrix}4&2&2\\2&5&1\\2&1&5\end{pmatrix}.
$$

The first pivot is $a_{11}=4$, so $l_{11}=2$. Dividing the rest of the first
column by it gives $l_{21}=1$ and $l_{31}=1$. The trailing block then loses $1$
from each diagonal entry and $1$ from its off-diagonal entry, leaving a
two-by-two block with diagonal $4,4$ and off-diagonal $0$. Hence $l_{22}=2$,
$l_{32}=0$ and $l_{33}=\sqrt{4}=2$, so

$$
L=\begin{pmatrix}2&0&0\\1&2&0\\1&0&2\end{pmatrix}.
$$

Multiplying out confirms the identity entry by entry: the diagonal of
$LL^{\top}$ is $4$, $1+4$ and $1+0+4$, while the off-diagonal entries are
$2\cdot1=2$, $2\cdot1=2$ and $1\cdot1+2\cdot0+0\cdot2=1$. The determinant is a
free check: $\det A=(2\cdot2\cdot2)^2=64$.

A single vector tests the change of variable. With $x=(1,1,1)$,
$L^{\top}x=(4,2,2)$, whose squared length is $24$; directly,
$x^{\top}Ax=4+5+5+2(2+2+1)=24$.

The contrast is decisive. For the symmetric matrix with rows $(1,2)$
and $(2,1)$, the first pivot is $1$ and the second is $1-4=-3$. The algorithm
stops there, and the eigenvalues $3$ and $-1$ explain why: the matrix is
indefinite, so no real triangular square root exists.

The same numbers read as statistics. If $z$ has independent unit-variance
entries, then $x=Lz$ writes each variable as a combination of common factors:
$l_{21}=1$ is the covariance between the second variable and the first factor,
and $l_{22}^2=4$ is the variance the second keeps once that factor is removed.
The zero $l_{32}$ says the third variable does not use the second factor at all.

### The significance

Cholesky needs about $n^3/3$ floating-point
operations against $2n^3/3$ for LU, and half the storage, since only $L$ is
formed and only the lower triangle of $A$ is read. It is also more accurate
than forming the normal equations and inverting them.

Simulation is the second use. Drawing $z$ from independent standard normal
entries and setting $x=Lz$ produces a vector with covariance $A$ exactly, so one
triangular solve turns white noise into a correlated field. Gaussian process
regression, Kalman filtering and correlated scenario generation all rest on
that step, and all need a positive-definite covariance, which the factorisation
verifies as it goes.

### The connections

**[105](#w105)** presents LU decomposition; on a symmetric positive-definite
matrix the two coincide with $U=L^{\top}$, and the work halves because the upper
factor is never formed. **[104](#w104)** gives Gram–Schmidt, and the two meet on
the Gram matrix: if $A=QR$ then $A^{\top}A=R^{\top}R$, so the $R$ of the QR
factorisation is the Cholesky factor of $A^{\top}A$, and its diagonal is the
sequence of Cholesky pivots. **[103](#w103)** states the spectral theorem, which
factorises the same matrix as $Q\Lambda Q^{\top}$; the spectral form
diagonalises, the Cholesky form keeps the variable order, and both exist because
the eigenvalues are positive.

### The reflection

Calling $L$ a square root of $A$ is accurate and slightly misleading. Square
roots exist for many matrices with no Cholesky factor, and they are rarely
unique. What the triangular form adds is a direction of causation: the first
coordinate is fixed before the second, the second before the third, and each
diagonal entry measures the variance that survives that ordering.
