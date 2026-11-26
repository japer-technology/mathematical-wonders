---
id: '112'
slug: perron-frobenius-theorem
title: Perron–Frobenius theorem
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
  latex: 'A>0\ \Rightarrow\ \exists!\,\lambda>0,\ v>0:\ Av=\lambda v'
  source: positive matrix ⇒ dominant positive eigenvalue/eigenvector
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: A
    meaning: a square matrix of order n whose entries are positive, or non-negative and irreducible
    status: unverified
  - symbol: a_ij
    meaning: the entry in row i and column j of A
    status: unverified
  - symbol: n
    meaning: the order of the matrix A
    status: unverified
  - symbol: Q
    meaning: the generator of a continuous-time Markov chain, used in the connection to the matrix exponential
    status: unverified
  - symbol: ρ
    meaning: the Perron root, the positive eigenvalue of largest modulus, equal to the spectral radius for a non-negative matrix
    status: unverified
  - symbol: λ
    meaning: any eigenvalue of A, so that the dominance statement compares rho with the modulus of lambda
    status: unverified
  - symbol: v
    meaning: a right eigenvector for rho, chosen with all entries positive
    status: unverified
  - symbol: w
    meaning: a left eigenvector for rho, also chosen positive, normalised so that w transpose v equals one
    status: unverified
  - symbol: k
    meaning: a positive integer exponent in the iteration by powers of A
    status: unverified
connection: "entrywise positivity ↔ a unique dominant growth rate"
connections:
  - '102'
  - '103'
  - '110'
sources: []
status: draft
accessibility:
  spoken: If every entry of a square matrix is positive, then it has one real positive eigenvalue larger in size than all the others, and its eigenvector has no negative entries.
  equations:
    - alt: A is the two by two matrix with rows one, two and three, two, and the vector with entries two and three is an eigenvector with eigenvalue four, since A times it equals the vector eight, twelve.
      note: the eigenvector check in the worked example
    - alt: The limit matrix is two by two, with both entries in the first row equal to two fifths and both entries in the second row equal to three fifths.
      note: the rank-one limit of the scaled powers
  status: auto
editorial:
  imported: false
  word_count: 1153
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
    - Perron’s 1907 paper and Frobenius’s 1912 paper have not yet been checked
    - the PageRank and demographic applications need sources before they are stated as anything more than instances
    - the irreducible and periodic cases need independent mathematical review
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

A positive matrix moves mass between components and scales it, but it never
cancels a term or reverses a sign. That single restriction settles the long-run
behaviour completely. One real eigenvalue is larger in modulus than all the
others, and its eigenvector has no negative entries, so repeated multiplication
drives every positive starting vector towards that direction. Nothing
comparable holds for general matrices, whose eigenvalues may tie in modulus or
wander anywhere in the complex plane.

### The expression

The front-matter expression is a sentence with an arrow in it, and the arrow
compresses a hypothesis and three separate claims. Written out: if $A$ is a
square matrix all of whose entries are strictly positive, then $A$ has a real
eigenvalue $\rho>0$ with $\rho>|\lambda|$ for every other eigenvalue $\lambda$;
$\rho$ is simple, of algebraic multiplicity one; and the matching eigenvector
$v$ can be chosen with all entries strictly positive, as can a left eigenvector
$w$.

The hypotheses have a second standard form. If $A$ is only non-negative, the
conclusion survives provided $A$ is irreducible: for every pair of indices
$i,j$, some power $A^k$ has a positive entry in position $(i,j)$.
Irreducibility replaces strict positivity and allows zeros without letting the
matrix split into independent blocks. Under it the inequality becomes
$\rho\ge|\lambda|$, with equality possible for other eigenvalues when the matrix
is periodic.

Without irreducibility, a non-negative matrix still has $\rho$ as an eigenvalue,
but the eigenvector may have zeros and other eigenvalues may reach modulus
$\rho$. The arrow in the source string is a summary, not a statement.

### The meaning

Positivity means every component influences every other in a single step, so no
part of the state can hide. The Perron root $\rho$ is the asymptotic growth
rate: along the dominant direction the state is multiplied by $\rho$ at each
step, and the normalised iterates $A^kx/\rho^k$ converge to a multiple of $v$
for any positive starting vector $x$. The other eigenvalues govern the
transient, decaying like $(|\lambda|/\rho)^k$, so the ratio of the
second-largest modulus to $\rho$ is the convergence rate of power iteration.

The eigenvector $v$ is a distribution of shares, not a size. Scaling it does not
change the direction, and in applications its entries are normalised to sum to
one. When $A$ is stochastic, with each column summing to one, $\rho=1$ and $v$
is the stationary distribution.

### The symbols

$A$ is the square matrix of order $n$, with entries $a_{ij}$. $\rho$ is the
Perron root, the eigenvalue of largest modulus; for a non-negative matrix it
equals the spectral radius $\max_i|\lambda_i|$. $\lambda$ ranges over all
eigenvalues. $v$ and $w$ are right and left eigenvectors for $\rho$, so
$Av=\rho v$ and $w^{\top}A=\rho w^{\top}$. $k$ is a positive integer exponent.

### The discovery

Oskar Perron proved the theorem for strictly positive matrices in 1907. Georg
Frobenius extended it in 1912 to non-negative irreducible matrices and described
the periodic case, which is why the result carries both names. This passage is **unverified for publication**: the attributions are standard,
but the recorded works have not yet been checked against them.

The applications arrived from several directions. Demographic models use
non-negative matrices whose entries are birth and survival rates, and the Perron
root is the long-run growth rate of the population; input–output economics uses
the same structure. The best-known recent use is ranking: the PageRank vector
is the Perron vector of a link matrix made positive by a damping term.

### The insight

A maximum principle, visible in a ratio, forces the result. Suppose $x$ is a
positive vector and consider the components of $Ax$. Every term in each sum is
positive, so no component can shrink through cancellation; it shrinks only if
the entries of $x$ it draws on are small. Comparing the ratios $(Ax)_i/x_i$, the
smallest cannot decrease as the operation is repeated, and it is bounded above
by $\rho$, so it converges. The limiting vector is the eigenvector.

The geometric version is cleaner. Normalise positive vectors to have sum one:
they form a simplex, and multiplication by a positive matrix maps that simplex
strictly into its interior. Measured in a projective metric, the map is a
contraction, so it has a unique fixed point. Positivity is what makes the
contraction strict, forbidding the boundary behaviour that would allow two
limiting directions.

### The demonstration

A small positive example that is not symmetric:

$$
A=\begin{pmatrix}1&2\\3&2\end{pmatrix},\qquad
A\begin{pmatrix}2\\3\end{pmatrix}=\begin{pmatrix}8\\12\end{pmatrix}=4\begin{pmatrix}2\\3\end{pmatrix}.
$$

Its trace is $3$ and its determinant is $-4$, so
$p_A(\lambda)=\lambda^2-3\lambda-4=(\lambda-4)(\lambda+1)$, with eigenvalues $4$
and $-1$. The Perron root is $\rho=4$, which exceeds $|-1|=1$, and $v=(2,3)$ has
positive entries. The other eigenvector is $(1,-1)$, with eigenvalue $-1$, and
it changes sign: the direction that grows is the only one positive everywhere.

The Collatz–Wielandt bounds are visible in the row sums. They are $3$ and $5$,
and the theorem gives $\min_i\sum_j a_{ij}\le\rho\le\max_i\sum_j a_{ij}$, so
$3\le4\le5$. The column sums are both $4$, which is not an accident: a common
column sum means the all-ones vector is a left eigenvector with eigenvalue $4$.

Iteration shows the convergence. $A^2$ has rows $(7,6)$ and $(9,10)$, $A^3$ has
rows $(25,26)$ and $(39,38)$, and $A^4$ has rows $(103,102)$ and $(153,154)$.
Dividing by $4^4=256$ gives $0.402,0.398,0.598,0.602$, close to

$$
\frac{vw^{\top}}{w^{\top}v}=\begin{pmatrix}2/5&2/5\\3/5&3/5\end{pmatrix},
$$

with $w=(1,1)$ and $w^{\top}v=5$. The limit has rank one: every column is a
multiple of $v$, so the starting vector has been forgotten. From $(1,0)$ the
fourth iterate is $(103,153)$, whose component ratio $153/103\approx1.485$ is
already near $3/2$, the ratio of the entries of $v$; one more step gives
$615/409\approx1.504$.

### The significance

Markov chains are the clearest case. A positive stochastic matrix has $\rho=1$,
and its Perron vector is the stationary distribution; the second eigenvalue
controls how fast the chain mixes. A two-state chain with rows $(0.9,0.2)$ and
$(0.1,0.8)$ has stationary vector $(2/3,1/3)$ and second eigenvalue $0.7$, so
after ten steps the deviation from stationarity has shrunk by about
$0.7^{10}\approx0.028$.

The theorem also makes the spectral radius computable: for any induced matrix
norm $\rho(A)\le\|A\|$, and Gelfand’s formula gives
$\rho(A)=\lim_k\|A^k\|^{1/k}$.

### The connections

**[102](#w102)** gives the eigenvalue equation, and Perron–Frobenius supplies
what that equation alone cannot: a real eigenvalue, strictly dominant, with a
one-signed eigenvector, all from the entrywise hypothesis.
**[103](#w103)** proves the spectral theorem for symmetric matrices, where an
orthonormal eigenbasis exists; Perron–Frobenius proves something complementary,
a single eigenvector whose entries all have one sign, guaranteed by positivity
rather than by symmetry. **[110](#w110)** exponentiates a generator: a
continuous-time Markov chain has transition matrix $e^{Qt}$, positive for
$t>0$, and its Perron vector at $\rho=1$ is the stationary distribution the flow
approaches.

### The reflection

The theorem is a statement about what cannot happen. Because no term can change
sign, no component can hide, and the direction of greatest growth is forced to
be visible in every coordinate at once. The price is exact: remove the
hypothesis and the guarantee goes with it, as the two-by-two example shows,
where the second eigenvalue sits at $-1$ with an eigenvector that changes sign.
