---
id: '109'
slug: principal-component-analysis
title: Principal component analysis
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
  latex: 'v_1=\arg\max_{\lVert v\rVert=1}\operatorname{Var}(Xv)'
  source: principal directions = eigenvectors of covariance
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: X
    meaning: the n by p data matrix after each column has been centred by subtracting its mean
    status: verified
  - symbol: S
    meaning: the p by p sample covariance matrix, equal to X transpose X divided by n minus one
    status: verified
  - symbol: v_k
    meaning: the k-th eigenvector of S, a unit vector giving the k-th principal direction
    status: verified
  - symbol: λ_k
    meaning: the eigenvalue belonging to v_k, equal to the sample variance of the data along that direction
    status: verified
  - symbol: n, p
    meaning: the number of observations and the number of variables
    status: verified
  - symbol: t_k
    meaning: the score vector X v_k, holding the coordinates of the observations along the k-th direction
    status: verified
connection: "a cloud of data points ↔ the eigenvectors of its covariance matrix"
payoff: "The closed answer to a search problem: eigenvectors of the covariance matrix are the directions of greatest spread"
connections:
  - '103'
  - '108'
  - '107'
sources:
  - pearson1901
  - hotelling1933
  - hornjohnson2013
status: editorial-review
accessibility:
  spoken: The principal directions of a data set are the eigenvectors of its covariance matrix, and the variance along each direction is the matching eigenvalue.
  equations:
    - alt: S is one third of the two by two matrix with both diagonal entries five and both off-diagonal entries four.
      note: the covariance matrix of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1060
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
    - checked in verification wave - Pearson 1901 (Philosophical Magazine, series 6, volume 2, pages 559-572) and Hotelling 1933 (Journal of Educational Psychology, volume 24, pages 417-441 and 498-520) were verified against the recorded works and secondary accounts; the variance-maximisation claims were verified against Horn and Johnson, Matrix Analysis, section 4.2 (Rayleigh-Ritz and Courant-Fischer); the worked arithmetic in the demonstration was recomputed independently
    - the statistical reading needs review by a statistician, since the entry proves a theorem about a matrix and not a claim about a population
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

A cloud of points in twenty dimensions cannot be seen, and a table of twenty
columns cannot be read. One response is to ask for the direction along which
the cloud is longest, then the longest direction perpendicular to it, and to
stop when the remaining directions are short. The procedure sounds as though it
needs a search over all possible directions. It has a closed answer instead:
the directions are the eigenvectors of the covariance matrix, and the squared
lengths are its eigenvalues. The singular value decomposition of the data
matrix carries this answer out; it does not ask the question or change it.

### The expression

The entry’s expression is a sentence, not a formula, and it quantifies over a
specific object: the sample covariance matrix of a data set. Take $n$
observations of $p$ variables, arrange them as an $n\times p$ matrix $X$, and
subtract from each column its mean. The covariance matrix is
$S=X^{\top}X/(n-1)$, of size $p\times p$ and symmetric. The proposition says
that the directions of greatest variance are the eigenvectors
$v_1,\dots,v_p$ of $S$, ordered by eigenvalues
$\lambda_1\ge\cdots\ge\lambda_p\ge0$, and that the variance of the data along
$v_k$ is $\lambda_k$.

It is a theorem, short to prove, not a conjecture or a modelling assumption.
What it does not say matters as much: it does not say the directions are
statistically meaningful, stable under resampling, or expressed in comparable
units. It describes one matrix; interpreting its eigenvectors is a separate
judgement.

### The meaning

The covariance matrix records how each pair of variables moves together, and
its eigenvectors are directions in the space of variables, not in the sample.
Along an eigenvector the data vary without any accompanying variation in the
perpendicular directions, so the cloud is a set of nested ellipsoids whose axes
are the eigenvectors and whose axis lengths are the square roots of the
eigenvalues. The trace of $S$ is the total variance, and the ratio of the first
$k$ eigenvalues to the trace is the fraction carried by the first $k$
components.

That ratio is why the method is used, and why it is dangerous. Variables
measured in different units can be dominated by whichever column has the
largest numerical spread, and rescaling the columns changes the eigenvectors.

### The symbols

$X$ is the $n\times p$ data matrix after centring, with one row per observation.
$S$ is the $p\times p$ sample covariance matrix, with divisor $n-1$; using $n$
multiplies the eigenvalues by $n/(n-1)$ and leaves the eigenvectors unchanged.
$v_k$ is the $k$-th eigenvector, a unit vector in $\mathbb{R}^p$, and
$\lambda_k$ its eigenvalue, a variance. The score $t_k=Xv_k$ holds the
coordinates of the observations along that direction.

### The discovery

Karl Pearson described the method in 1901, as the problem of finding the line or
plane of closest fit to a system of points in many dimensions. Harold Hotelling
gave it the form and the name used now in 1933, in a paper on analysing a
complex of statistical variables. The same construction appears in probability
as the Karhunen–Loève expansion, and in numerical analysis as the singular value
decomposition of the data matrix, which is how it is computed. The
attributions were checked against the recorded works on 2026-11-27: Pearson’s
1901 paper (Philosophical Magazine, series 6, volume 2, 559–572) and
Hotelling’s 1933 paper (Journal of Educational Psychology 24, 417–441 and
498–520) match the dates stated here.

What changed after 1933 was not the mathematics but the cost. The method became
routine when data sets with thousands of columns became routine.

### The insight

The argument is variational, and it explains the ordering rather than merely
asserting it. Among unit vectors $v$, the quantity $v^{\top}Sv$ is the variance
of the data projected onto $v$. Maximising it subject to $v^{\top}v=1$ gives,
by a Lagrange multiplier, $Sv=\lambda v$: a stationary direction must be an
eigenvector, and the multiplier is the variance achieved. The largest eigenvalue
therefore gives the largest possible projected variance, and no search is
needed.

The second direction solves the same problem on the subspace perpendicular to
the first. That restriction makes the eigenvectors nested, and it is where
symmetry is used: because $S$ is symmetric, the spectral theorem supplies an
orthonormal basis, so the perpendicular subspace is spanned by the remaining
eigenvectors.

### The demonstration

Four observations of two variables: $(1,1)$, $(2,3)$, $(3,2)$ and $(4,4)$. Each
column has mean $2.5$, so the centred rows are $(-1.5,-1.5)$, $(-0.5,0.5)$,
$(0.5,-0.5)$ and $(1.5,1.5)$. Summing squares gives $5$, $5$ and $4$, so

$$
S=\frac{1}{3}\begin{pmatrix}5&4\\4&5\end{pmatrix}.
$$

Its trace is $10/3$ and its determinant is $25/9-16/9=1$, so the eigenvalues
satisfy $\lambda^2-(10/3)\lambda+1=0$, which factors as
$(\lambda-3)(\lambda-1/3)=0$. The eigenvalues are $3$ and $1/3$, with
eigenvectors $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$. Multiplying confirms the
first pair: $S(1,1)^{\top}/\sqrt2=(3,3)^{\top}/\sqrt2$, which is $3$ times the
vector, and the second eigenvalue follows from the trace, $10/3-3=1/3$.

The first component carries $3/(10/3)=9/10$ of the total variance. Projecting
confirms the eigenvalue: the scores along $(1,1)/\sqrt2$ are $-3/\sqrt2$, $0$,
$0$ and $3/\sqrt2$, whose squares sum to $9$, and dividing by $3$ gives $3$.
Along $(1,-1)/\sqrt2$ the scores are $0$, $-1/\sqrt2$, $1/\sqrt2$ and $0$,
whose squares sum to $1$, giving $1/3$. The two score vectors are orthogonal,
which is the statement that the components are uncorrelated.

Geometrically, the points lie near the line $y=x$ and their scatter about it is
small: the cloud is an ellipse with axis ratio $\sqrt{3/(1/3)}=3$. Two numbers
replace eight.

### The significance

Reduction of dimension is the direct use. Keeping the first $k$ components
gives the best rank-$k$ linear summary in the least-squares sense, a fact that
follows from the singular value decomposition of $X$ rather than from the
eigen-decomposition alone. Image sets, spectra, gene expression tables and
sensor arrays are handled this way.

The second use is diagnostic. A covariance matrix whose eigenvalues decay
quickly describes data that are effectively low-dimensional, and that
observation is often more informative than the components themselves.

The limitation follows from the theorem’s exactness. Variance is not the same as
information: a direction of large variance may be dominated by noise or by a
choice of units, and a direction of small variance may carry the signal.

### The connections

**[103](#w103)** supplies the spectral theorem, which guarantees the
orthonormal eigenbasis on which everything depends. **[108](#w108)** gives the
singular value decomposition, and the two are the same computation seen from
different sides: the decomposition of the centred data matrix
$X=U\Sigma V^{\top}$ has right singular vectors equal to the eigenvectors of
$S$, with $\sigma_k^2=(n-1)\lambda_k$. **[107](#w107)** factorises the same
covariance matrix as $S=LL^{\top}$; Cholesky’s factor orders the variables and
whitens them, while the eigen-decomposition rotates them.

### The reflection

Principal component analysis answers one question: which linear directions
carry the most variance in this sample, measured in these units. The answer is a
theorem about a matrix, and it is exact. The question usually asked of it —
which directions mean something — is not a question about a matrix, and no
eigenvector can settle it.
