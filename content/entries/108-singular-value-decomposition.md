---
id: '108'
slug: singular-value-decomposition
title: Singular value decomposition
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
  latex: 'A=U\Sigma V^{*}'
  source: A=UΣV*
  confidence: high
  notes:
    - Σ is confirmed as the diagonal singular-value matrix, not a summation sign
    - the star denotes transpose for real matrices and conjugate transpose for complex matrices
symbols:
  - symbol: A
    meaning: an arbitrary m by n real or complex matrix
    status: unverified
  - symbol: U
    meaning: an orthogonal or unitary matrix of left singular vectors
    status: unverified
  - symbol: Σ
    meaning: the rectangular diagonal matrix containing non-negative singular values
    status: unverified
  - symbol: V
    meaning: an orthogonal or unitary matrix of right singular vectors
    status: unverified
  - symbol: V*
    meaning: the transpose of V in the real case or its conjugate transpose in the complex case
    status: unverified
  - symbol: σᵢ
    meaning: the i-th singular value, conventionally ordered from largest to smallest
    status: unverified
  - symbol: m, n
    meaning: the row and column counts of the matrix A
    status: unverified
  - symbol: A*
    meaning: the transpose of A in the real case or its conjugate transpose in the complex case
    status: unverified
  - symbol: vᵢ, uᵢ
    meaning: respectively matching right and left singular vectors
    status: unverified
  - symbol: I
    meaning: the identity matrix in the worked decomposition
    status: unverified
connection: "an arbitrary linear map ↔ independent orthogonal stretches"
payoff: "The reduction of any linear map, however rectangular or singular, to independent orthogonal stretches"
connections:
  - '102'
  - '103'
  - '109'
sources: []
status: editorial-review
accessibility:
  spoken: A equals U Sigma V star, where U and V star change orthonormal coordinate systems and Sigma stretches along perpendicular directions.
  equations:
    - alt: A star A applied to v sub i equals sigma sub i squared times v sub i.
      note: eigenvalue equation used to construct singular vectors
    - alt: A is the two by two matrix with first row one one and second row one minus one.
      note: matrix used in the worked decomposition
    - alt: U is one over square root two times the matrix with rows one one and one minus one; Sigma is square root two times the two by two identity matrix; V is the identity matrix.
      note: factors for the worked singular-value decomposition
  status: auto
editorial:
  imported: false
  word_count: 792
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
    - beltrami1873 in the bibliography lacks its page range 98 to 106
    - claims c1 to c5 await recorded sources; hornjohnson2013, golub2013, eckart1936 and mirsky1960 are now recorded in the bibliography
    - the spoken descriptions need review by a screen-reader user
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

A matrix can shear a square into a slanted parallelogram, flatten a three-dimensional
shape onto a plane, or mix thousands of measurements so thoroughly that no input
direction looks special. The singular value decomposition says that none of this
complexity is irreducible. Every linear map can be read as a change of orthogonal
coordinates, a collection of independent stretches, and another change of
orthogonal coordinates.

The claim holds even when the matrix is rectangular, singular or badly behaved for
ordinary diagonalisation. That is its practical force. Eigenvectors can fail to give
a usable basis for a general matrix; singular vectors do not.

### The expression

For every $m\times n$ matrix $A$, there are orthogonal matrices in the real case,
or unitary matrices in the complex case, for which the displayed decomposition holds.
Read the product from right to left. $V^{*}$ chooses orthonormal input directions.
$\Sigma$ stretches or shrinks them by non-negative amounts and may discard some
by assigning stretch zero. $U$ chooses orthonormal output directions. The middle
matrix is rectangular when $A$ is rectangular, but its only possible nonzero
entries lie on the main diagonal.

### The meaning

A singular value is the amount by which the map stretches one specially chosen
perpendicular direction. The largest singular value is the greatest stretch applied
to any unit input vector. A zero singular value records a direction that the map
sends to zero; the number of nonzero singular values is the rank of the matrix. The directions are intrinsic to the map: unlike a QR factorisation, nothing in the answer depends on the order in which the columns arrive.

This turns a matrix from a table of coupled coefficients into a geometric machine.
One orthonormal basis identifies the directions the machine pays attention to.
Another identifies their output directions. Between them, nothing is mixed: each
chosen axis is simply scaled.

### The symbols

$A$ is the original linear map. $U$ contains the left singular vectors, the
orthonormal directions in the output space. $V$ contains right singular vectors in
the input space. $V^{*}$ means transpose for real matrices and conjugate transpose
for complex matrices. $\Sigma$ is the diagonal-shaped matrix of singular values
$\sigma_1\geq\sigma_2\geq\cdots\geq0$. The capital sigma is a matrix, not a
summation sign.

### The discovery

This historical paragraph is **unverified for publication** because the works behind it have not yet been checked in detail. Work by Beltrami,
Jordan and others in the nineteenth century anticipated the decomposition, while
its modern matrix form became central to numerical analysis in the twentieth
century. Exact priority, terminology and the history of low-rank approximation
need checked sources before this entry can advance.

The mathematics does not depend on that history. Its decisive step is the spectral
theorem for the self-adjoint matrix $A^{*}A$, which is why the decomposition belongs
as much to the theory of eigenvalues as to matrix computation.

### The insight

The matrix $A^{*}A$ is self-adjoint and positive semidefinite. It therefore has an
orthonormal basis of eigenvectors, and all its eigenvalues are non-negative. If

$$
A^{*}A v_i=\sigma_i^2 v_i,
$$

then, for every positive $\sigma_i$, the vector
$u_i=Av_i/\sigma_i$ has length one. The equation becomes $Av_i=\sigma_i u_i$:
$A$ sends a right singular direction to the matching left singular direction,
scaled by its singular value.

Choose the remaining basis vectors in the null spaces and collect them into $U$
and $V$. The individual equations assemble into $A=U\Sigma V^{*}$. The hard part
has been transferred to a matrix with the symmetry that ordinary spectral theory
can handle.

### The demonstration

Consider

$$
A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

Its columns are perpendicular and both have length $\sqrt{2}$, so
$A^{T}A=2I$. Take

$$
U=\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad \Sigma=\begin{pmatrix}\sqrt{2}&0\\0&\sqrt{2}\end{pmatrix},
\qquad V=I.
$$

The matrix $U$ is orthogonal, and $U\Sigma V^{T}=A$. In this case the map is a
rotation or reflection encoded by $U$, followed by the same stretch in both
orthogonal directions. More typical matrices have unequal singular values, which
turn a circle into an ellipse with unequal axes.

### The significance

Keeping the $k$ largest singular values gives a best rank-$k$ approximation in the
spectral and Frobenius norms and, more generally, in every unitarily invariant
norm. In plain terms, it retains the directions that carry most of the action and
discards directions with small effect. That supports image compression, noise
reduction and low-rank latent-factor models.

The decomposition also diagnoses inverse problems. Dividing by a small singular
value magnifies errors, so a matrix may have an inverse in principle but behave
unreliably with measured data. Singular values make that instability visible before
a calculation is trusted.

### The connections

**[102](#w102)** introduces eigenvalues, while **[103](#w103)** supplies the
spectral theorem used on $A^{*}A$. **[109](#w109)**, principal component analysis,
uses the same orthogonal directions to identify large-variance features of a data
set. The SVD is the broader factorisation that still works when the data matrix is
rectangular.

### The reflection

The singular value decomposition does not claim that a matrix is simple in its
given coordinates. It says that complexity caused by a poor choice of perpendicular
axes can be separated from the map’s genuine distortions. What remains after the
coordinate changes is a short list of stretches.
