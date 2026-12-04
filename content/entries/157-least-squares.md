---
id: '157'
slug: least-squares
title: Least squares
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
  - statistics
expression:
  kind: math
  latex: \hat{\beta}=(A^{\top}A)^{-1}A^{\top}y
  source: null
  confidence: high
  notes:
    - authored display; this entry replaces the wonder formerly at this ID under the author-approved selection swap recorded in docs/selection-swaps.md (2026-12-02); no imported source string exists
symbols:
  - symbol: A
    meaning: the design matrix, one row per observation and one column per candidate direction
    status: verified
  - symbol: y
    meaning: the vector of observations
    status: verified
  - symbol: β
    meaning: the vector of coefficients to be chosen
    status: verified
  - symbol: β̂
    meaning: the fitted coefficients, the least squares solution
    status: verified
  - symbol: r
    meaning: the residual vector y minus A beta-hat, what the model leaves unexplained
    status: verified
connection: "noisy observations ↔ the closest point in the subspace the model allows"
payoff: "The geometric picture of estimation as projection: the fitted model is the closest point in the plane the data columns span"
connections:
  - '106'
  - '109'
  - '151'
sources:
  - legendre1805
  - gauss1809
status: editorial-review
accessibility:
  spoken: "Beta hat equals A transpose A, inverse, times A transpose y: the coefficients for which the fitted values form the closest point of the model's column space to the observed vector y."
  equations:
    - alt: "The normal equations: A transpose A beta equals A transpose y, which state that the residual is perpendicular to every column of A."
      note: the same requirement as a linear system
  status: auto
editorial:
  imported: false
  word_count: 890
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
    - new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
    - mathematical review by the author not yet recorded
    - the legendre1805 and gauss1809 record details were checked against published records on 2026-12-04; the priority dispute remains for the author's adjudication; the Gauss–Markov optimality claims are recorded as standard results without a source
    - spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---
### The wonder

Three points almost never lie on a line, yet the line is what we want: data
arrive scattered, and the model must cut through the scatter. The moment a rule
is demanded, geometry answers. Least squares chooses the line that minimises
the sum of squared vertical distances, and the surprise is that this choice is
a projection: the fitted line passes through the point of the data’s plane
that lies closest to the observations. Estimation, it turns out, is the
geometric operation of dropping a perpendicular.

### The expression

The displayed formula is the solution of the minimisation in one compact line.
The model writes the observations $y$ as a combination of the columns of $A$
— the candidate directions — with coefficients $β$. Least squares chooses the
$β$ that minimises the squared length of the residual $y-Aβ$, and when the
columns of $A$ are independent the unique answer is
$\hat{β}=(A^{⊤}A)^{-1}A^{⊤}y$. The same requirement written as a linear system
is the normal equations, $A^{⊤}Aβ=A^{⊤}y$, which say the residual is
perpendicular to every column of $A$.

### The meaning

The geometry is the content. The columns of $A$ span a plane inside the space
of observations, and the fitted values $A\hat{β}$ are the point of that plane
closest to $y$: the residual $r=y-A\hat{β}$ is the perpendicular dropped from
$y$ to the plane. Pythagoras in the observation space then separates the
variation: the squared length of $y$ is the squared length of the fitted part
plus the squared length of the residual. “Best” is not an aesthetic judgement;
it is the shortest distance, and orthogonality is the signature that the
minimum has been reached.

### The symbols

$A$ is the design matrix, one row per observation and one column per candidate
direction. $y$ is the vector of observations. $β$ is the vector of coefficients
to be chosen, and $\hat{β}$ the fitted choice. $r=y-A\hat{β}$ is the residual
vector, what the model leaves unexplained. $A^{⊤}$ is the transpose of $A$, and
$A^{⊤}Aβ=A^{⊤}y$ the normal equations.

### The discovery

The method has two fathers and a dispute. Adrien-Marie Legendre published it in
1805 as a method for fitting orbits to observations. Carl Friedrich Gauss had
used the same principle privately in 1801 to recover the asteroid Ceres from a
handful of observations, and developed the theory in his 1809 treatise, which
is recorded in the bibliography. The priority argument between the two men is
a matter of record and is noted here without adjudication. The claim that
Gauss used the method in 1801 rests on later accounts and is unverified for
publication.

### The insight

Why squares? Squaring is differentiable, which turns “minimise” into “solve
linear equations”, but the deeper reason is Pythagorean. The residual vector
decomposes the observation into a fitted part in the model’s plane and an
unexplained part perpendicular to it, and squared lengths then add: the sum of
squared residuals is the squared distance from $y$ to the plane. Among the usual
distances on vectors, only the Euclidean one behaves this way. Least squares
is the Euclidean geometry of estimation.

### The demonstration

Fit $β_0+β_1x$ to the three points $(0,1)$, $(1,2)$, $(2,4)$. The design matrix
has columns $(1,1,1)$ and $(0,1,2)$; the normal equations are $3β_0+3β_1=7$ and
$3β_0+5β_1=10$, giving $β_0=5/6$ and $β_1=3/2$. The fitted line is
$y=5/6+3x/2$, and the residuals are $1/6$, $-1/3$, $1/6$.

Check the orthogonality. Against the first column:
$1/6-1/3+1/6=0$. Against the second: $0·(1/6)+1·(-1/3)+2·(1/6)=0$. The residual
is perpendicular to both directions, so no adjustment of the line can reduce
the sum of squares — moving the fitted point moves the hypotenuse while the
perpendicular already connects the two. The minimum sum is $1/36+4/36+1/36
=1/6$.

### The significance

Least squares became the hinge between linear algebra and statistics. When
errors are modelled as independent and identically distributed, the least
squares estimator has optimality properties that statistical theory names and
proves — claims recorded here as standard results, unverified against the
bibliography. Computationally, the method is a job for the factorisations of
Part VII: the QR decomposition solves the normal equations stably, and the
singular value decomposition generalises the formula to matrices of any rank.
The same minimisation over directions, applied to covariance, is principal
component analysis. Most of applied mathematics — regression, filtering,
smoothing — is least squares wearing different clothes.

### The connections

**[106](#w106)** is the stable engine: QR solves the normal equations without
forming the unstable product. **[109](#w109)** asks the same projection
question of the data’s own directions of spread. **[151](#w151)** supplies the
probabilistic setting — Gaussian errors — in which least squares is the
likelihood maximiser, a standard result recorded without a source here.

### The reflection

The entry sits between two attitudes to data. The algebraic attitude wants an
answer that fits; the statistical attitude wants to know how much the answer
can be trusted. Least squares supplies the first in closed form and hands the
second its geometry: the residual, perpendicular to everything the model can
say, is precisely the part of the data the model did not explain, and every
measure of trust begins by measuring that.
