---
id: '106'
slug: qr-decomposition
title: QR decomposition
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
  latex: A=QR
  source: A=QR
  confidence: medium
  notes:
    - 'left in math mode as variables: QR'
symbols:
  - symbol: A
    meaning: the m by n real matrix being factorised, with m at least n and independent columns
    status: unverified
  - symbol: Q
    meaning: an m by n matrix whose columns are orthonormal, so that Q transpose Q is the n by n identity
    status: unverified
  - symbol: R
    meaning: an n by n upper triangular matrix, with positive diagonal entries under the standard convention
    status: unverified
  - symbol: m, n
    meaning: the row and column counts of A, with m at least n
    status: unverified
  - symbol: q_j
    meaning: the j-th column of Q, one of the orthonormal directions the factorisation builds
    status: unverified
  - symbol: a_k
    meaning: the k-th column of A, the column being orthogonalised at stage k
    status: unverified
  - symbol: r_jk
    meaning: the entry in row j and column k of R, the coefficient of q_j in the expansion of the k-th column of A
    status: unverified
  - symbol: Qᵀ
    meaning: the transpose of Q
    status: unverified
  - symbol: I
    meaning: the identity matrix, of order n in the relation Q transpose Q equals I
    status: unverified
connection: "a matrix ↔ orthogonal directions plus a triangular record"
payoff: "A factorisation that names the independent directions and records how nearly each column was already spanned"
connections:
  - '104'
  - '105'
  - '108'
sources: []
status: editorial-review
accessibility:
  spoken: The matrix A equals Q times R, where Q has perpendicular unit columns and R is upper triangular with a positive diagonal.
  equations:
    - alt: A is the two by two matrix with first row four, one and second row three, two.
      note: the matrix used in the worked example
    - alt: Q is one fifth of the two by two matrix with first row four, minus three and second row three, four; R is the two by two matrix with first row five, two and second row zero, one.
      note: the factors of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1156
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
    - the orthogonalisation attribution rests on gram1883 and schmidt1907, both marked details-unchecked in the bibliography; the earlier Laplace and Cauchy uses remain unsourced
    - Householder 1958, Kublanovskaya 1961 and Francis 1961 are verified against the literature and recorded (householder1958, kublanovskaya1961, francis1961, added 2026-11-27); the floating-point claims (backward stability, operation counts) remain unsourced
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

A matrix acting on a vector mixes the input coordinates, and the output says
nothing about which input directions the matrix treats as independent. Factor
the matrix into two pieces and that information becomes explicit. One piece
changes coordinates without altering lengths; the other records, column by
column, how much of each column was already available from its predecessors.
The diagonal entries of that record are distances, so they measure how nearly
the columns failed to be independent. That is why the factorisation serves
diagnosis as much as solution.

### The expression

$A=QR$ is an identity between matrices, not an approximation. Take $A$ real,
$m\times n$, with $m\ge n$ and independent columns. Then $Q$ is $m\times n$
with orthonormal columns, so $Q^{\top}Q=I_n$, and $R$ is $n\times n$ upper
triangular: $r_{jk}=0$ whenever $j>k$. Making the diagonal of $R$ positive
fixes the pair uniquely.

The thin form gives $Q$ as many columns as $A$. The full form takes $Q$ square,
its extra columns spanning the orthogonal complement of the column space of
$A$, with the extra rows of $R$ zero.

If the columns of $A$ are dependent, no factor with a positive diagonal exists:
the procedure meets a column that adds nothing new. Permuting columns and
allowing a zero diagonal reports the rank.

### The meaning

Read the product from the right. $R$ expresses each column of $A$ in the basis
formed by the columns of $Q$, and the triangular shape says column $k$ uses
only $q_1,\dots,q_k$. So $Q$ is a basis built in step with $A$, and $R$
records the change of basis: entries above the diagonal are projections onto
directions already found, and $r_{kk}$ is the length of the part of column $k$
that was new.

Unlike the singular value decomposition, the split depends on the order of the
columns. The nesting it induces does not.

### The symbols

$A$ is the matrix, with $m$ rows and $n$ columns. $Q$ holds the orthonormal
directions, so $q_j^{\top}q_k=0$ for $j\ne k$ and $q_j^{\top}q_j=1$. $R$ holds
the coefficients, with $r_{jk}$ multiplying $q_j$ in the expansion of column
$k$ of $A$. $Q^{\top}$ is the transpose of $Q$ and $I$ the identity. Note that
$Q^{\top}Q=I_n$ does not give $QQ^{\top}=I_m$ when $m>n$; the second product is
a projection.

### The discovery

The computational content is older than the name. The orthogonalisation now
called Gram–Schmidt carries the names of Jørgen Pedersen Gram, whose treatment
appeared in 1883, and Erhard Schmidt, whose version appeared in 1907; Laplace
and Cauchy had used the same construction earlier. This passage is **unverified for publication**: the sources the entry names have not
yet been checked against those attributions, and the dates still need checking
against the original papers.

The identity, and the letters $Q$ and $R$, belong to twentieth-century
numerical analysis. Householder’s reflexions, published in the late 1950s, made
the factorisation stable without pivoting. In 1961 the QR algorithm appeared,
independently in the work of Vera Kublanovskaya and John Francis, and made the
factorisation the standard route to eigenvalues.

### The insight

Projection in a fixed order does the work. To build column $k$, subtract
from $a_k$ its components along $q_1,\dots,q_{k-1}$; the remainder is
orthogonal to everything already chosen, so normalising it gives $q_k$, and the
subtracted coefficients are $r_{1k},\dots,r_{k-1,k}$. The length of the
remainder becomes $r_{kk}$.

Two consequences follow. The first $k$ columns of $Q$ span the same subspace as
the first $k$ columns of $A$, so the factorisation tracks a nested sequence of
subspaces. And an error in $q_k$ leaves $q_1,\dots,q_{k-1}$ untouched, which is
why subtracting each projection as soon as it is computed behaves better in
floating point than the textbook ordering. The conditioning is preserved too:
$R$ inherits the singular values of $A$, so no step of the factorisation
squares a condition number.

### The demonstration

Take

$$
A=\begin{pmatrix}4&1\\3&2\end{pmatrix}.
$$

The first column is $(4,3)$, of length $5$, so $q_1=(4/5,3/5)$. The coefficient
of $q_1$ in the second column is $r_{12}=q_1^{\top}a_2=(4\cdot1+3\cdot2)/5=2$.
Subtracting that projection leaves $(1-8/5,\,2-6/5)=(-3/5,4/5)$, of length $1$,
so $r_{22}=1$ and $q_2=(-3/5,4/5)$. Hence

$$
Q=\frac{1}{5}\begin{pmatrix}4&-3\\3&4\end{pmatrix},
\qquad
R=\begin{pmatrix}5&2\\0&1\end{pmatrix}.
$$

Multiplying back, the first column of $QR$ is $5q_1=(4,3)$ and the second is
$2q_1+q_2=(1,2)$, so $QR=A$ exactly.

Three checks read the factors, not the product. The entry $r_{11}=5$ is
the length of the first column, and $r_{22}=1$ is the distance from the second
column to the line through the first. Pythagoras confirms the split,
$r_{12}^2+r_{22}^2=4+1=5=|a_2|^2$, and $\det A=8-3=5=\det R$, since
$\det Q=16/25+9/25=1$.

Geometrically, $Q$ rotates the plane by the angle with cosine $4/5$, and $R$
then stretches by $5$ along one axis and by $1$ along the other. The unit
square maps to a rectangle of area $5$, which is $\det A$ again.

The triangular form makes systems easy. For $b=(5,5)$, $Q^{\top}b=(7,1)$, and
back substitution gives $x_2=1$ and then $x_1=1$.

If a third column $a_1+a_2=(5,5)$ were appended, its coefficients along $q_1$
and $q_2$ would be $7$ and $1$, and the remainder zero. There would be nothing
to normalise: rank deficiency announces itself as a vanishing diagonal entry,
not as a wrong answer.

### The significance

Least squares is the immediate application: minimising $\|Ax-b\|$ becomes
minimising $\|Rx-Q^{\top}b\|$, whose first $n$ components back substitution can
send to zero while the rest is a fixed residual. With Householder
transformations the computation is backward stable, costs about $2mn^2$
operations, and never forms the normal equations.

The QR algorithm is the larger consequence. From $A_0=A$, factor $A_k=Q_kR_k$
and set $A_{k+1}=R_kQ_k=Q_k^{\top}A_kQ_k$. Each step is an orthogonal
similarity, so eigenvalues do not move, and the iterates converge to triangular
form in the complex case and to two-by-two block triangular form in the real
case. Refined with shifts, that is how general eigenvalues have been computed
since the 1960s.

Krylov methods reuse the geometry: Arnoldi’s process orthonormalises
$b,Ab,A^2b,\dots$, which is a QR factorisation of the Krylov matrix in disguise,
and the triangular factor supplies the Hessenberg matrix whose eigenvalues
approximate those of $A$.

### The connections

**[104](#w104)** gives the Gram–Schmidt process, the same orthogonalisation
written as arithmetic; its coefficients are the entries of $R$ and its residual
lengths are the diagonal. **[105](#w105)** is the sibling factorisation: LU also
triangularises, but by row operations that can grow entries, and it exists only
when the leading principal minors are nonzero, whereas QR needs only
independent columns. **[108](#w108)** follows from orthogonality: since
$A^{\top}A=R^{\top}R$, the matrix $A$ and the small triangular $R$ share their
singular values, so a singular value decomposition of $A$ can be read off one of
$R$.

### The reflection

The factorisation does not say that a matrix is a rotation followed by a stretch
in the coordinates it was written in. It says that some length-preserving
change of basis makes the remaining action triangular, and that this basis can
be built one column at a time. The triangle records order: which direction came
first, what was already spanned, how much was genuinely new. A procedure that
answers that question while solving the system does two jobs with one set of
numbers.
