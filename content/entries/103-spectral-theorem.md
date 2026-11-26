---
id: '103'
slug: spectral-theorem
title: Spectral theorem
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
  latex: 'A=A^{*}\ \Rightarrow\ A=U D U^{*}'
  source: self-adjoint operator ⇒ orthogonal eigenbasis
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: V
    meaning: the finite-dimensional inner-product space on which the operator acts
    status: unverified
  - symbol: T
    meaning: a self-adjoint linear operator on V
    status: unverified
  - symbol: T^{*}
    meaning: the adjoint of T, defined by the inner product
    status: unverified
  - symbol: A
    meaning: a real symmetric matrix representing T in an orthonormal basis
    status: unverified
  - symbol: λ_i
    meaning: the i-th eigenvalue of T, all of them real
    status: unverified
  - symbol: v_i
    meaning: the i-th eigenvector, with Tv_i equal to λ_i v_i
    status: unverified
  - symbol: Q
    meaning: the orthogonal matrix whose columns are the orthonormal eigenvectors
    status: unverified
  - symbol: D
    meaning: the diagonal matrix of eigenvalues
    status: unverified
  - symbol: δ_{ij}
    meaning: the Kronecker delta, one when i equals j and zero otherwise
    status: unverified
connection: "symmetry of an operator ↔ perpendicular directions it cannot mix"
connections:
  - '102'
  - '108'
  - '109'
sources: []
status: draft
accessibility:
  spoken: Every self-adjoint operator on a finite-dimensional inner-product space has an orthonormal basis of eigenvectors, and every eigenvalue of such an operator is real.
  equations:
    - alt: The symmetric matrix with rows one, two, zero; two, one, zero; zero, zero, three.
      note: the worked matrix
    - alt: The symmetric matrix with rows one, two, zero; two, one, zero; zero, zero, three equals Q times the diagonal matrix with entries three, three, minus one times the transpose of Q, where Q has columns one over root two, zero, one over root two; one over root two, zero, minus one over root two; zero, one, zero.
      note: the spectral decomposition of the worked matrix
    - alt: The quadratic form x one squared plus four x one x two plus x two squared plus three x three squared equals three y one squared plus three y two squared minus y three squared, where y is Q transpose times x.
      note: diagonalised quadratic form
  status: auto
editorial:
  imported: false
  word_count: 1050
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
    - the attributions to Cauchy in 1829 and Hermite in 1855 need primary-source checking
    - the variational step in the proof sketch needs independent mathematical review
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

Set a rigid body spinning. It turns steadily about some axes and wobbles about
others, and the steady axes are perpendicular to one another. The quantity
behind that behaviour is a symmetric matrix, the inertia tensor, and its
symmetry is what supplies the three perpendicular directions. A matrix that is
not symmetric need not have perpendicular eigenvectors at all.

The spectral theorem generalises the observation. Any self-adjoint operator on
a finite-dimensional space with an inner product has an orthonormal basis of
eigenvectors, and all of its eigenvalues are real. Nothing about the entries
needs to be pleasant; the symmetry alone forces the geometry.

### The expression

The claim is a theorem, not an identity, and it has two parts. Let $V$ be a
finite-dimensional inner-product space over the real or complex numbers, and
let $T$ be self-adjoint, meaning $T=T^{*}$, where the star denotes the adjoint
taken with respect to the inner product. Then $V$ has an orthonormal basis
consisting of eigenvectors of $T$, and every eigenvalue of $T$ is real.

In matrix language, a real symmetric matrix satisfies $A=QDQ^{\mathsf T}$ with
$Q$ orthogonal and $D$ diagonal, and a complex Hermitian matrix satisfies
$A=UDU^{*}$ with $U$ unitary. The hypothesis is self-adjointness, not symmetry
of the entries in an arbitrary basis; the two agree only when the basis is
orthonormal.

### The meaning

An operator mixes directions: it sends a vector to a combination of many.
Self-adjointness says the mixing is symmetric, in the sense that the inner
product of $u$ with $Tv$ equals the inner product of $Tu$ with $v$. Symmetric
mixing cannot shear one direction into another while leaving the perpendicular
plane untouched.

Diagonalisation is therefore a change to the coordinates the operator itself
prefers. In that basis the operator is a pure scaling, one factor per axis,
and a quadratic form becomes a weighted sum of squares. The eigenvalues are
the weights, and their signs say whether the form curves upward or downward
along each axis.

### The symbols

$V$ is the inner-product space, of dimension $n$, and $\langle u,v\rangle$ is
its inner product. The adjoint $T^{*}$ satisfies
$\langle Tu,v\rangle=\langle u,T^{*}v\rangle$ for all $u$ and $v$; in an
orthonormal basis of a real space it is the transpose. The scalars $\lambda_i$
are eigenvalues and the vectors $v_i$ the corresponding eigenvectors, so
$Tv_i=\lambda_i v_i$.

$Q$ has the orthonormal eigenvectors as columns, so $Q^{\mathsf T}Q=I$, and
$D$ is the diagonal matrix of eigenvalues. The symbol $\delta_{ij}$ is $1$
when $i=j$ and $0$ otherwise, which writes orthonormality as
$\langle v_i,v_j\rangle=\delta_{ij}$.

### The discovery

The finite-dimensional result grew out of the study of quadratic forms rather
than operators. Cauchy proved in 1829 that a real symmetric matrix has real
eigenvalues, and Hermite extended the statement to complex Hermitian matrices
in 1855. The operator formulation, with an abstract inner product and an
adjoint, is a twentieth-century arrangement of those facts.

The name records what happened next. In infinite dimensions the eigenvalues of
a self-adjoint operator need not form a discrete list; they become a spectrum,
and the theorem becomes a statement about a projection-valued measure.
Hilbert’s work on integral equations and von Neumann’s operator theory
produced that version in the first decades of the twentieth century. The
attributions above still need bibliographic checking.

### The insight

Two short computations carry the algebraic half. For an eigenvector $v$ with
eigenvalue $\lambda$, self-adjointness gives
$\lambda\langle v,v\rangle=\langle Tv,v\rangle$ and
$\langle Tv,v\rangle=\langle v,Tv\rangle=\overline{\lambda}\langle v,v\rangle$,
so $\lambda=\overline{\lambda}$ and the eigenvalue is real. For eigenvectors
$u$ and $v$ with distinct eigenvalues $\lambda$ and $\mu$,
$\lambda\langle u,v\rangle=\langle Tu,v\rangle$ and
$\langle Tu,v\rangle=\langle u,Tv\rangle=\mu\langle u,v\rangle$, so
$(\lambda-\mu)\langle u,v\rangle=0$ and the eigenvectors are orthogonal.

What remains is existence: a self-adjoint operator must have at least one
eigenvector. Over the complex numbers this follows from the fundamental
theorem of algebra applied to the characteristic polynomial. Over the reals it
needs an argument, and the variational one is the cleanest.

### The demonstration

The variational step first. Let $A$ be real symmetric and let
$f(x)=x^{\mathsf T}Ax$ on the unit sphere. The sphere is compact, so $f$
attains a maximum $\lambda$ at some unit vector $u$. Lagrange multipliers give
$\nabla f=2Au=2\lambda u$, so $Au=\lambda u$: the maximiser is an eigenvector
and $\lambda$ is its eigenvalue.

Now a case with a repeated eigenvalue, where the theorem has real content. Let

$$
A=\begin{pmatrix}1&2&0\\2&1&0\\0&0&3\end{pmatrix}.
$$

The vectors $w_1=(1,1,0)$ and $w_2=(0,0,1)$ satisfy $Aw_1=3w_1$ and
$Aw_2=3w_2$, while $w_3=(1,-1,0)$ satisfies $Aw_3=-w_3$. The three are
pairwise orthogonal, so normalising them gives an orthonormal eigenbasis and

$$
A=QDQ^{\mathsf T},\qquad
Q=\begin{pmatrix}1/\sqrt2&0&1/\sqrt2\\1/\sqrt2&0&-1/\sqrt2\\0&1&0\end{pmatrix},
\quad D=\begin{pmatrix}3&0&0\\0&3&0\\0&0&-1\end{pmatrix}.
$$

Multiplying out returns $A$ exactly. The eigenvalue $3$ appears twice, and the
two-dimensional eigenspace it describes still has an orthonormal basis because
any basis of a subspace can be orthogonalised. The quadratic form follows the
same splitting: with $y=Q^{\mathsf T}x$,

$$
x^{\mathsf T}Ax=x_1^2+4x_1x_2+x_2^2+3x_3^2=3y_1^2+3y_2^2-y_3^2.
$$

At $x=(1,2,3)$ both sides give $40$; at $x=(2,-1,0)$ both give $-3$.

### The significance

Symmetric matrices are classified by their eigenvalues, and the theorem is
what makes the classification possible. Sylvester’s law of inertia says that a
real quadratic form reduces to a sum of squares with coefficients $1$, $-1$
and $0$, and that the counts of each are invariant; the spectral theorem
sharpens this by showing that the coefficients can be taken to be the
eigenvalues themselves.

The theorem also underwrites the vocabulary of physics. A quantum observable
is represented by a self-adjoint operator so that its possible measured values
are real, and the orthogonal eigenbasis is what makes the possible outcomes
mutually exclusive. In data analysis a covariance matrix is symmetric, and its
orthonormal eigenvectors are the principal directions of variation.

### The connections

**[102](#w102)** defines the eigenvalue equation that this theorem guarantees
can be solved completely, with no missing directions.

**[108](#w108)** drops the square and symmetric hypotheses: every matrix has a
singular value decomposition, and for a symmetric matrix the singular values
are the absolute values of the eigenvalues.

**[109](#w109)** applies the theorem to a covariance matrix, where the
orthonormal eigenvectors are the principal components and the eigenvalues
their variances.

### The reflection

The theorem is a statement about what symmetry forbids. A self-adjoint
operator cannot shear one eigendirection into another, cannot have a complex
eigenvalue, and cannot be short of eigenvectors. The orthonormal basis is not
a convenient choice imposed on the operator; it is the structure the operator
already has.