---
id: '057'
slug: change-of-variables-jacobians
title: Change of variables and Jacobians
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: dV = |\det J| du
  source: dV = |det J| du
  confidence: medium
  notes:
  - 'left in math mode as variables: dV, du'
symbols:
  - symbol: Φ
    meaning: the coordinate map from the new variables to the old ones
    status: unverified
  - symbol: u
    meaning: the coordinates in the new or parameter domain, written u equals u one to u n
    status: unverified
  - symbol: x
    meaning: the coordinates in the old domain, equal to the image of u under the map
    status: unverified
  - symbol: J
    meaning: the derivative matrix of the map, with entry partial x i by partial u j in row i and column j
    status: unverified
  - symbol: det J
    meaning: the determinant of that derivative matrix
    status: unverified
  - symbol: dV
    meaning: the volume element in the old coordinates, equal to dx one through dx n
    status: unverified
  - symbol: du
    meaning: the volume element in the new coordinates, equal to du one through du n
    status: unverified
connection: "a coordinate change ↔ the stretching of volume"
payoff: "The local-linearisation proof that the determinant is the volume scale, underlying density transformations and sampling methods"
connections:
  - '100'
  - '145'
  - '062'
sources: []
status: editorial-review
accessibility:
  spoken: A small volume element in the new coordinates becomes, in the old coordinates, that volume multiplied by the absolute value of the determinant of the derivative matrix.
  equations:
    - alt: The integral over the image region of f of x equals the integral over the parameter region of f of the map of u, multiplied by the absolute value of the determinant of the derivative of the map.
      note: the integrated form of the substitution theorem
    - alt: The derivative matrix of the polar coordinate map has cosine theta and minus r sine theta in its first row, and sine theta and r cosine theta in its second row.
      note: the Jacobian matrix for polar coordinates
    - alt: The integral over theta from zero to two pi and over r from zero to one of r equals two pi times one half, which is pi, the area of the unit disc.
      note: the disc area computed with the Jacobian factor
  status: auto
editorial:
  imported: false
  word_count: 1274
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
  - the date of Jacobi’s memoir is now checked against jacobi1841; the earlier use of substitutions in Euler’s calculus texts is now recorded in the bibliography as euler1768calc
  - claim c4 now rests on billingsley1995; claims c1, c2, c3 and c5 lack a multivariable-calculus source, now recorded in the bibliography as marsden2012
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

Describe the unit disc in polar coordinates and integrate the constant 1 over
it in the obvious way. The angle runs from $0$ to $2\pi$, the radius from $0$
to $1$, and the answer comes out as $2\pi$. The area of the disc is $\pi$. The
missing factor is the radius, and it is not a correction added by hand to
rescue the calculation. It is the local area scale of the coordinate map, and
the rule that produces it applies to every smooth change of variables in every
dimension.

### The expression

$dV=|\det J|\,du$ is the local form of the substitution theorem. An
infinitesimal volume element in the new coordinates $u$ corresponds to a
volume element in the old coordinates $x$, scaled by the absolute value of the
determinant of the derivative matrix. Integrated over a region, the statement
becomes an equality of integrals:

$$
\int_{\Phi(U)} f(x)\,dx=\int_U f(\Phi(u))\,|\det J_\Phi(u)|\,du.
$$

The hypotheses carry weight. The map must be continuously differentiable,
injective on the interior of its domain, and its Jacobian must be nonzero
except on a set of measure zero. Where the determinant vanishes the map
collapses dimension, and where injectivity fails the same point is counted
more than once.

### The meaning

The derivative of a map at a point is its best linear approximation. A linear
map sends the unit cube to a parallelepiped, and the volume of that
parallelepiped is the absolute determinant. Since an integral is a limit of
sums over small boxes, a change of coordinates only has to get box volumes
right, locally, and the determinant does that.

The picture is an exchange rate. The new coordinates measure lengths
differently from point to point; $|\det J|$ is the rate at which area is
bought, and it varies from place to place. In polar coordinates the rate is
the radius. Near the origin a small change in angle sweeps almost no area,
while far out the same change sweeps a great deal.

### The symbols

$\Phi$ is the coordinate map from the new variables $u=(u_1,\ldots,u_n)$ to
the old ones $x=(x_1,\ldots,x_n)$. $J$ is its derivative, the matrix whose
entry in row $i$ and column $j$ is $\partial x_i/\partial u_j$; for two
variables it is often written $\partial(x,y)/\partial(u,v)$. $\det J$ is the
determinant of that matrix and $|\det J|$ its absolute value. $dV$ stands for
$dx_1\cdots dx_n$ and $du$ for $du_1\cdots du_n$. In one dimension the
determinant is just the derivative, and the rule reduces to the substitution
familiar from first-year calculus.

### The discovery

The one-variable substitution rule is older than its notation: it is implicit
in the chain rule and in the integral tables of the eighteenth century, and
Euler’s calculus texts use substitutions freely. The multi-variable factor is
named after Carl Gustav Jacob Jacobi, whose memoir on functional determinants
appeared in 1841 and treated the determinant of a system of partial
derivatives as an object in its own right.

The notation $\partial(x,y)/\partial(u,v)$ came later and varies between
traditions. Some texts write $J$ for the matrix and others for its
determinant, a persistent source of confusion in the classroom. The theorem
itself was sharpened in the twentieth century by measure theory, which
supplied the exact hypotheses about null sets.

### The insight

Local linearisation plus additivity does the work. Split the region into small
boxes in the new coordinates. On each box the map is nearly linear, so the
image is nearly a parallelepiped whose volume is $|\det J|$ times the volume
of the box. Sum the contributions and pass to the limit: the integral over the
image is the integral over the domain of the composed integrand, weighted by
the local volume factor.

Two details follow from this picture rather than from the formula. The
absolute value appears because volume is positive, while the determinant
carries orientation: a map with negative determinant reverses it, and an
oriented integral would keep the sign. The determinant is the right object
because volume scales multiplicatively under composition, and determinants
multiply.

### The demonstration

Polar coordinates are the standard test. Let $x=r\cos\theta$ and
$y=r\sin\theta$. The derivative matrix is

$$
J=\begin{pmatrix}\cos\theta & -r\sin\theta\\ \sin\theta & r\cos\theta\end{pmatrix},
$$

whose determinant is $r\cos^2\theta+r\sin^2\theta=r$. Hence
$dx\,dy=r\,dr\,d\theta$, and the area of the unit disc is

$$
\int_0^{2\pi}\int_0^1 r\,dr\,d\theta=2\pi\cdot\tfrac{1}{2}=\pi.
$$

Omitting the factor gives $2\pi$, the value the naive count produces. The
radius is doing real work near the origin, where the coordinate grid is
degenerate and a range of angles collapses onto a single point.

A linear map shows the same rule without calculus. Take $(x,y)=(2u+v,u+3v)$,
whose matrix has determinant $6-1=5$. The unit square maps to the
parallelogram with vertices $(0,0)$, $(2,1)$, $(3,4)$ and $(1,3)$, and the
shoelace formula gives it area $5$. A shear such as $(u+v,v)$ has determinant
$1$ and preserves area, though it changes lengths and angles.

Injectivity is not decoration. Let $(x,y)=(u^2,v)$ on the square with
$-1\le u,v\le1$. The determinant is $2u$, which vanishes on the line $u=0$,
and the map is two-to-one elsewhere. The formula integrates $2|u|$ over the
square and returns $4$; the image is the rectangle $0\le x\le1$,
$-1\le y\le1$, of area $2$. The factor of two is the multiplicity of the
covering, and the hypothesis of injectivity is what excludes it.

### The significance

Spherical coordinates carry the same determinant into physics. There
$dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, and the factor governs the
separation of the hydrogen wavefunctions and the volume $4\pi R^3/3$ of a
ball.

In probability the rule governs densities. If $X$ has density $f_X$ and
$Y=\Phi(X)$, then $Y$ has density
$f_X(\Phi^{-1}(y))/|\det J_\Phi(\Phi^{-1}(y))|$, a quotient that looks like a
correction but is the statement that probability mass is conserved. The same
computation underlies sampling: to draw from a complicated distribution, draw
uniformly and push the sample through a map whose Jacobian is known.

In geometry, the volume element of a metric is $\sqrt{|\det g|}$ times the
coordinate volume, which is the Jacobian of the map from coordinate space to
the manifold. A change of coordinates in general relativity is an exercise in
this rule.

### The connections

**[100](#w100)** develops the determinant as the factor by which a linear map
multiplies volume, which is exactly the quantity the Jacobian supplies
locally. **[145](#w145)** builds probability on measure, and the density
transformation above is the change-of-variables formula applied to that
measure. **[062](#w062)** uses the substitution $t=-\ln u$ to turn the gamma
integral into one over the unit interval, a change of variables that removes
the infinite range.

### The reflection

An integral is a property of a region and a function, not of the coordinates
used to describe them. The Jacobian is what makes the descriptions agree; when
it is forgotten the answer is wrong by a factor that varies from place to
place. The rule is therefore less a formula for computation than a statement
that volume is geometric, and that every coordinate system must pay the
exchange rate.
