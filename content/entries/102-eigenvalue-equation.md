---
id: '102'
slug: eigenvalue-equation
title: Eigenvalue equation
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
  latex: Av=\lambda v
  source: Av=λv
  confidence: medium
  notes:
  - 'left in math mode as variables: Av'
symbols:
  - symbol: A
    meaning: an n by n matrix acting on column vectors
    status: unverified
  - symbol: v
    meaning: a nonzero vector, called an eigenvector, that the map sends to a multiple of itself
    status: unverified
  - symbol: λ
    meaning: the scalar multiple, called the eigenvalue, allowed to be complex
    status: unverified
  - symbol: I
    meaning: the identity matrix, so that A minus lambda I subtracts lambda from each diagonal entry
    status: unverified
  - symbol: det
    meaning: the determinant, which turns the singularity condition into a polynomial
    status: unverified
  - symbol: n
    meaning: the number of rows and columns of A, and the degree of the characteristic polynomial
    status: unverified
  - symbol: k
    meaning: a positive integer exponent in expressions for powers of A
    status: unverified
connection: "a direction the map cannot bend ↔ a scalar the map multiplies by"
connections:
- '100'
- '103'
- '111'
sources: []
status: draft
accessibility:
  spoken: A times v equals lambda times v, where v is a nonzero vector that the matrix only stretches, and lambda is the stretch factor.
  equations:
    - alt: The characteristic polynomial of the two by two matrix is two minus lambda squared minus one, which equals lambda squared minus four lambda plus three, which factors as lambda minus one times lambda minus three.
      note: the characteristic polynomial of the worked example
    - alt: A to the fifth power equals P times the diagonal matrix with entries two hundred and forty-three and one, times the inverse of P, which equals the two by two matrix with rows one hundred and twenty-two, one hundred and twenty-one and one hundred and twenty-one, one hundred and twenty-two.
      note: the diagonalised fifth power
  status: auto
editorial:
  imported: false
  word_count: 1126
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
  - the attribution of the term Eigenwert to Hilbert awaits a check against the recorded works before it can advance
  - the claim that Cauchy treated the symmetric case in 1829 needs a primary source check
  - the stability and decoupling remarks in the significance section need review by a differential equations specialist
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

Push a vector through a typical linear map and both its length and its direction
change, because every coordinate is mixed with every other. A few directions
escape the mixing: the map sends them to multiples of themselves. On those
lines the whole matrix reduces to a single number. Finding them is the
difference between studying a transformation and studying a list of scalars,
which is why vibration analysis, stability theory and the ranking of web pages
all arrive at the same equation.

### The expression

The equation is a condition, not an identity. It holds for particular pairs: a
scalar $\lambda$ and a nonzero vector $v$. The zero vector is excluded because
it satisfies the equation for every $\lambda$ and would say nothing.

The equation is linear in $v$ once $\lambda$ is fixed, and that is how it is
solved. Rewrite it as $(A-\lambda I)v=0$. A nonzero solution exists exactly
when $A-\lambda I$ is singular, which is to say $\det(A-\lambda I)=0$. That
determinant is a polynomial in $\lambda$ of degree $n$, the characteristic
polynomial; its roots are the eigenvalues, and for each root the eigenvectors
are the nonzero vectors in the kernel of $A-\lambda I$.

Over the complex numbers the polynomial has $n$ roots counted with
multiplicity, so every complex matrix has an eigenvalue. Over the reals it may
have none: a quarter turn fixes no direction.

### The meaning

An eigenvector is a direction the map cannot bend. It may stretch it, reverse
it or annihilate it, and the eigenvalue is the factor. In a basis of
eigenvectors the matrix is diagonal, and the map becomes $n$ independent
scalings.

Iteration then costs nothing: $A^kv=\lambda^kv$. The long-run behaviour of
repeated application is a competition decided by the largest modulus. A
negative eigenvalue alternates sign at each step; a complex eigenvalue of
modulus one rotates; a zero eigenvalue destroys the direction outright.

### The symbols

$A$ is an $n\times n$ matrix over the real or the complex numbers. The vector
$v$ is nonzero and is written as a column. The scalar $\lambda$ is the
eigenvalue, real or complex. $I$ is the identity matrix of the same size, so
that $A-\lambda I$ subtracts $\lambda$ from each diagonal entry. The symbol
$\det$ is the determinant, which turns the matrix condition into a polynomial
equation. The integer $n$ is the size of the matrix and the degree of that
polynomial, and $k$ is a positive integer in expressions for powers.

### The discovery

Eigenvalues arrived through mechanics rather than algebra. The principal axes
of a rotating body and the normal modes of a vibrating string are eigenvalue
problems in disguise, and Cauchy’s treatment of the secular inequalities of
the planets in 1829 is where the symmetric case took recognisably modern form;
the phrase secular equation survives from that setting. The German Eigenwert,
“own value”, entered through Hilbert’s work on integral equations at the start
of the twentieth century. “Eigen” means “own”, which describes the object
better than “characteristic” does: the value belongs to the map, not to the
coordinate system.

These attributions are unverified for publication.

### The insight

The equation looks like one condition in two unknowns, and it is not linear in
the pair, since $\lambda v$ is a product. The escape is to eliminate $v$
first. For fixed $\lambda$ the equation is linear in $v$, and a nonzero
solution exists only when the matrix is singular. So the eigenvalues are the
roots of a polynomial, and only afterwards does the eigenvector question
become linear again.

That is the reduction which makes the problem finite: a condition on
infinitely many vectors becomes one polynomial equation of degree $n$.

Two consequences follow. First, eigenvalues belong to the map and not to the
coordinates: if $B=P^{-1}AP$, then
$\det(B-\lambda I)=\det(P^{-1}(A-\lambda I)P)=\det(A-\lambda I)$, by
multiplicativity of the determinant. Second, if the eigenvectors form a basis,
then $A=PDP^{-1}$ with $D$ diagonal, and any power of $A$ acts on each
eigenvector by the corresponding power of $\lambda$.

### The demonstration

The matrix $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ has characteristic
polynomial

$$
\det(A-\lambda I)=(2-\lambda)^2-1=\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3),
$$

so the eigenvalues are $3$ and $1$. For $\lambda=3$ the matrix $A-3I$ is
$\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$, whose kernel is spanned by $(1,1)$.
For $\lambda=1$ the matrix $A-I$ is $\begin{pmatrix}1&1\\1&1\end{pmatrix}$,
with kernel spanned by $(1,-1)$. Multiplication confirms both: $A(1,1)=(3,3)$
and $A(1,-1)=(1,-1)$.

Two checks come free. The trace is $4$, the sum $3+1$ of the eigenvalues; the
determinant is $3$, their product. Both are Viète’s relations applied to the
characteristic polynomial, and both hold for every square matrix over the
complex numbers once eigenvalues are counted with algebraic multiplicity.

Because the eigenvectors are independent, $A=PDP^{-1}$ with $P$ having them as
columns and $D=\operatorname{diag}(3,1)$. Then

$$
A^5=P\begin{pmatrix}243&0\\0&1\end{pmatrix}P^{-1}
=\begin{pmatrix}122&121\\121&122\end{pmatrix},
$$

which agrees with multiplying $A$ by itself five times.

Not every real matrix has a real eigenvalue. The quarter turn
$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ sends every nonzero vector to a
perpendicular one, so no direction survives. Its characteristic polynomial is
$\lambda^2+1$, with roots $i$ and $-i$, and over the complex numbers the
equation holds: $R(1,-i)=(i,1)=i(1,-i)$. The rotation is a scaling by $i$ in a
complex direction.

### The significance

Systems of linear differential equations are solved this way. If $du/dt=Au$
and $u(0)$ is an eigenvector, then $u(t)=e^{\lambda t}v$ solves the system,
because the equations decouple in the eigenbasis. A general initial condition
is a combination of such modes, so the solution is a sum of exponentials whose
rates are the eigenvalues.

Stability follows from the same fact. An equilibrium of a nonlinear system is
judged by the eigenvalues of its Jacobian: when every eigenvalue has negative
real part, small disturbances decay, and when any has positive real part they
grow.

In data analysis the covariance matrix is symmetric, so its eigenvectors are
orthogonal, and projecting data onto the leading ones is principal component
analysis.

### The connections

**[100](#w100)** supplies the determinant that turns $Av=\lambda v$ into the
polynomial $\det(A-\lambda I)=0$; without that step the eigenvalue problem
would not be finite.

**[103](#w103)** is the special case where the answers are as good as they can
be. For a symmetric matrix the spectral theorem gives real eigenvalues and an
orthonormal basis of eigenvectors, so the diagonalisation is not merely
possible but stable under small perturbations.

**[111](#w111)**, the Cayley–Hamilton theorem, says that every matrix
satisfies its own characteristic polynomial. The eigenvalues are exactly its
roots, so the polynomial both finds them and annihilates $A$.

### The reflection

The absence of a real eigenvector is not a defect in the matrix. Over the
reals it is a rotation, and the absence is a fact about the scalars rather
than about the map: over the complex numbers the same map has eigenvalues and
a full set of eigenvectors. The equation asks which directions a map
preserves, and the field decides whether an answer exists.
