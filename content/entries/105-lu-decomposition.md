---
id: '105'
slug: lu-decomposition
title: LU decomposition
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
  latex: A=LU
  source: A=LU
  confidence: medium
  notes:
    - 'left in math mode as variables: LU'
symbols:
  - symbol: A
    meaning: the square matrix being factorised
    status: unverified
  - symbol: L
    meaning: the unit lower triangular factor, with ones on its diagonal
    status: unverified
  - symbol: U
    meaning: the upper triangular factor produced by elimination
    status: unverified
  - symbol: P
    meaning: the permutation matrix recording any row exchanges, when they are needed
    status: unverified
  - symbol: n
    meaning: the number of rows and columns of A
    status: unverified
  - symbol: a_{ij}
    meaning: the entry in row i and column j of A
    status: unverified
  - symbol: m_{ij}
    meaning: the multiplier used to clear position i, j at the j-th pivot
    status: unverified
  - symbol: b
    meaning: the right-hand side vector
    status: unverified
  - symbol: x
    meaning: the solution vector
    status: unverified
  - symbol: y
    meaning: the intermediate vector in the forward solve, equal to U x
    status: unverified
connection: "elimination ↔ a reusable pair of triangular matrices"
connections:
  - '097'
  - '100'
  - '107'
sources: []
status: draft
accessibility:
  spoken: A square matrix factors into a unit lower triangular matrix multiplied by an upper triangular matrix, whenever its leading pivots are nonzero.
  equations:
    - alt: The matrix with rows two, one, one; four, three, three; two, three, five.
      note: the matrix being factorised
    - alt: The unit lower triangular matrix with rows one, zero, zero; two, one, zero; one, two, one, beside the upper triangular matrix with rows two, one, one; zero, one, one; zero, zero, two.
      note: the two computed factors
  status: auto
editorial:
  imported: false
  word_count: 1013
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
    - the attribution to Turing in 1948 and the Doolittle and Crout variants await a check against the recorded works
    - the leading-principal-minor condition for existence needs independent mathematical review
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Elimination throws information away. Each step computes a multiplier, uses it
to clear an entry, then discards it; only the surviving triangular array is
kept. The surprising fact about LU decomposition is that the discarded numbers
are the answer. Collected in the right order they form a second triangular
matrix, and the two together reconstruct the original.

That reconstruction is what makes repeated solving cheap. A bridge frame
analysed under a hundred load cases has one stiffness matrix and a hundred
right-hand sides; factorising once and substituting a hundred times costs a
fraction of a hundred eliminations.

### The expression

The displayed equation is a factorisation: a square matrix $A$ is written as a
product $A=LU$, where $L$ is lower triangular with ones on its diagonal and
$U$ is upper triangular. The convention that $L$ is unit triangular fixes the
factors uniquely when they exist.

Existence has a condition. The factorisation without row exchanges exists
exactly when every leading principal minor of $A$ is nonzero, which is the
statement that elimination never needs to swap rows. When a pivot vanishes, a
permutation is required and the identity becomes $PA=LU$, with $P$ recording
the exchanges. For a symmetric positive definite matrix the factors can be
made transposes of each other, which is the Cholesky form.

### The meaning

$U$ is the staircase that elimination produces. $L$ is the receipt: its entry
below the diagonal is the multiplier that was used to clear that position.
Reading $L$ down a column gives the multipliers that cleared that column, one
for each row below the pivot.

Solving then splits in two. Write $Ax=b$ as $LUx=b$, set $y=Ux$, solve $Ly=b$
by forward substitution, and solve $Ux=y$ by back substitution. Each
triangular solve costs about $n^2$ operations against $n^3/3$ for the
factorisation, so the saving on a second right-hand side is substantial.

### The symbols

$A$ is the $n\times n$ matrix being factorised, with entries $a_{ij}$. $L$ is
unit lower triangular: $l_{ij}=0$ for $i<j$ and $l_{ii}=1$. $U$ is upper
triangular: $u_{ij}=0$ for $i>j$. The multiplier $m_{ij}$ is the ratio of the
entry in row $i$ to the $j$-th pivot when column $j$ is cleared, and it
becomes the entry $l_{ij}$.

The vectors $b$ and $x$ are the right-hand side and the solution, and $y=Ux$
is the intermediate vector of the forward solve. When rows must be exchanged,
$P$ is the permutation matrix that performs them, so that $PA$ is the matrix
actually factorised.

### The discovery

The idea is as old as elimination, but its statement as a factorisation is a
twentieth-century development. Two bookkeeping variants carry the names of
Myrick Doolittle and Prescott Crout, differing in whether the unit diagonal is
assigned to $L$ or to $U$.

Alan Turing’s 1948 paper on rounding errors in matrix processes gave the
factorisation its modern form, with row interchanges for stability and an
analysis of how errors propagate. That paper is also why the subject is taught
as numerical linear algebra rather than as a chapter of algebra. The
attribution details here still need checking against the sources.

### The insight

The mechanism is that elementary row operations compose without interfering.
Clearing column $j$ is left multiplication by a unit lower triangular matrix
$E_j$ whose off-diagonal entries are the multipliers; its inverse is the same
matrix with those entries negated.

Applying the inverses in reverse order multiplies them together. Because
$E_j^{-1}$ differs from the identity only in column $j$, below the diagonal,
and the later factors have zeros there, the product is unit lower triangular
with every multiplier in its original place. That product is $L$, while the
accumulated effect of the operations is $U$, so
$A=E_1^{-1}\cdots E_s^{-1}U=LU$.

### The demonstration

The bookkeeping is easiest to see on a small matrix:

$$
A=\begin{pmatrix}2&1&1\\4&3&3\\2&3&5\end{pmatrix}.
$$

Subtracting twice the first row from the second changes $(4,3,3)$ to
$(0,1,1)$; subtracting the first row from the third changes $(2,3,5)$ to
$(0,2,4)$; subtracting twice the new second row from the third leaves
$(0,0,2)$. The multipliers are $m_{21}=2$, $m_{31}=1$ and $m_{32}=2$, and the
factors are

$$
L=\begin{pmatrix}1&0&0\\2&1&0\\1&2&1\end{pmatrix},\qquad
U=\begin{pmatrix}2&1&1\\0&1&1\\0&0&2\end{pmatrix}.
$$

Multiplying returns $A$: the second row of $LU$ is
$2\cdot(2,1,1)+(0,1,1)=(4,3,3)$ and the third is
$1\cdot(2,1,1)+2\cdot(0,1,1)+1\cdot(0,0,2)=(2,3,5)$, as required. The diagonal
of $U$ multiplies to $4$, which is the determinant of $A$.

Now solve $Ax=b$ with $b=(7,19,23)$. Forward substitution in $Ly=b$ gives
$y=(7,5,6)$, and back substitution in $Ux=y$ gives $x_3=3$, then $x_2=2$, then
$x_1=1$. Substitution of $(1,2,3)$ into $A$ returns $(7,19,23)$.

A second right-hand side reuses $L$ and $U$ unchanged. Only the two triangular
solves are repeated, about $2n^2$ operations against $n^3/3$ for the
factorisation, which is the point of keeping the receipt.

### The significance

The factorisation is the standard way to solve many systems with one matrix.
Implicit time-stepping in a simulation reuses one factorisation across
hundreds of steps while only the right-hand side changes, a nonlinear solver
can reuse the factors of a Jacobian for several iterations, and a structural
model with many load cases is factorised once and solved repeatedly.

It also exposes structure that a bare matrix hides. Symmetry and positive
definiteness permit the Cholesky form, which halves the storage and the work.
Sparsity survives a good ordering of rows and columns, and the fill-in created
by elimination is the central cost in finite-element software. The
determinant, the inverse and the rank all fall out of the factors.

### The connections

**[097](#w097)** performs the elimination that this entry records, and its
multipliers are exactly the entries of $L$.

**[100](#w100)** defines the determinant; for a factorised matrix it is the
product of the diagonal entries of $U$, with a sign change for each row
exchange.

**[107](#w107)** is the symmetric case: when $A$ is positive definite the
factors can be chosen as $L$ and $L^{\mathsf T}$, which is Cholesky’s
decomposition.

### The reflection

Elimination is usually described as a way of destroying a matrix until it
becomes solvable. The factorisation shows that nothing was destroyed: the
operations were being recorded, and the record is as valuable as the result. A
matrix, once factored, is a description of an operator rather than a single
problem.