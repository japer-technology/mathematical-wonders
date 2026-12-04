---
id: '020'
slug: lagrange-interpolation
title: Lagrange interpolation
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: P(x)=\sum y_{i} L_{i}(x)
  source: P(x)=Σ yᵢ Lᵢ(x)
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: P
    meaning: the interpolating polynomial, of degree at most n
    status: unverified
  - symbol: x
    meaning: the variable in which P and the basis polynomials are evaluated
    status: unverified
  - symbol: y_i
    meaning: the prescribed value at the node x sub i
    status: unverified
  - symbol: L_i
    meaning: the ith Lagrange basis polynomial, equal to one at its own node and zero at the others
    status: unverified
  - symbol: x_i, x_j
    meaning: the interpolation nodes, assumed pairwise distinct
    status: unverified
  - symbol: n
    meaning: the degree bound, one less than the number of data points
    status: unverified
  - symbol: δ_ij
    meaning: the Kronecker delta, one when the indices agree and zero otherwise
    status: unverified
connection: "a finite table of values ↔ one exact polynomial through it"
payoff: "The dimension-count proof that evaluation is an isomorphism, the engine of Shamir secret sharing"
connections:
  - '022'
  - '054'
  - '166'
sources: []
status: editorial-review
accessibility:
  spoken: P of x equals the sum over i of y sub i times L sub i of x, where each L sub i is one at its own node and zero at every other node.
  equations:
    - alt: L sub i of x equals the product over j not equal to i of x minus x sub j, divided by x sub i minus x sub j.
      note: definition of the ith Lagrange basis polynomial
  status: auto
editorial:
  imported: false
  word_count: 1084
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
    - verified 2026-11-27; Lagrange 1795 (fifth lecture of the Leçons élémentaires, École Normale), Waring 1779 (Phil. Trans. 69, 59-67) and the Runge error figures (recomputed; 1.045, 3.663, 14.39) all check out; the discovery section misnames the 1795 work and needs a body fix
    - the Newton divided-difference attribution rests on secondary accounts (Meijering 2002; Handbook of Numerical Analysis vol. 3); a primary-text reading remains open
    - the claim about Indian astronomical interpolation rules is broad and remains uncited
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

Five measurements at five different times determine a curve exactly. Not
approximately, and not after a least-squares fit: there is one polynomial of degree at
most four through the five points, and it can be written down in closed form. That is a
stronger promise than regression makes, and a more fragile one. Given many equally
spaced points, the same construction can produce a curve that swings wildly between
them, by amounts that grow with the number of points.

### The expression

The display defines a polynomial as a weighted sum. The weights $y_i$ are the data
values; the functions $L_i$ are built from the node coordinates alone, each a product of
$n$ linear factors over a constant. The result is the unique polynomial of degree at most
$n$ taking the value $y_i$ at each $x_i$.

The construction requires the nodes to be distinct. If two coincide, one denominator in
the product vanishes and the formula is undefined — not inconvenient but meaningless: two
different values at the same input cannot both be matched. Nothing else is required: the
nodes need not be equally spaced, and the coefficients need not be real. The formula is
valid over any field, which is why it survives translation into coding theory.

### The meaning

Each $L_i$ is a switch. It equals $1$ at its own node and $0$ at every other node, so
multiplying it by $y_i$ contributes the right value at $x_i$ and nothing anywhere else.
The polynomial $P$ is the superposition of the switches, one per data point.

The mental model is a change of basis. Polynomials of degree at most $n$ form a vector
space of dimension $n+1$. The usual basis is $1,x,x^2,\ldots,x^n$, in which the
coefficients are the coordinates. The Lagrange basis is another basis of the same space,
chosen so that the coordinates of a polynomial are its values at the nodes. Interpolation
converts value coordinates into coefficient coordinates, and it is invertible because
both sets have $n+1$ members.

### The symbols

$P$ is the interpolating polynomial and $x$ the variable. There are $n+1$ data points, so
the degree bound is $n$. The nodes are $x_0,\ldots,x_n$, assumed distinct, and the data
are $y_0,\ldots,y_n$, their required values. $L_i$ is the $i$th basis polynomial, a
product over every index $j$ except $i$. The symbol $\delta_{ij}$ denotes the Kronecker
delta, equal to $1$ when $i=j$ and $0$ otherwise; the defining property of the basis is
$L_i(x_j)=\delta_{ij}$.

### The discovery

The formula is named after Joseph-Louis Lagrange, who published it in 1795 in
the fifth lecture of the Leçons élémentaires sur les mathématiques, delivered
at the École Normale. Edward Waring had printed the same construction in
1779, and Newton’s earlier work on divided differences contains the same interpolation in
a different arrangement. Interpolation from tables is older than all of them: second-order
rules for computing sines appear in Indian astronomical texts more than a thousand years
before the European formula.

**These dates and the priority question await a check against the recorded works**, and the attribution
to Waring in particular should be checked against the original memoir. The mathematics is
not in doubt; the credit is.

### The insight

The centre of the argument is a dimension count, not the formula. Evaluation at the $n+1$
nodes is a linear map from the space of polynomials of degree at most $n$ to the space of
$n+1$-tuples of values. Its kernel is trivial, because a nonzero polynomial of degree at
most $n$ cannot have $n+1$ distinct roots. Source and target both have dimension $n+1$, so
a linear map with trivial kernel is an isomorphism.

Existence, uniqueness and the formula’s shape follow at once. The Lagrange polynomials are
the images of the standard basis vectors under the inverse map. Writing them out is the
same as inverting a matrix whose entries are powers of the nodes; that Vandermonde matrix
has determinant the product of the differences $x_j-x_i$ over all pairs, nonzero exactly
when the nodes are distinct.

### The demonstration

Interpolate the three points $(0,3)$, $(1,5)$ and $(2,9)$. With nodes $0,1,2$ the basis
polynomials are

$$
L_0=\frac{(x-1)(x-2)}{2},\qquad L_1=-x(x-2),\qquad L_2=\frac{x(x-1)}{2}.
$$

Each equals $1$ at its own node and $0$ at the other two: at $x=1$, for instance, $L_0=0$,
$L_1=1$ and $L_2=0$.

The interpolating polynomial is $P=3L_0+5L_1+9L_2$. Expanding,
$3(x^2-3x+2)/2-5(x^2-2x)+9(x^2-x)/2$ collects to $x^2+x+3$. The data came from that
polynomial, so recovery is exact, and it is: $P$ also reproduces values not used in the
construction, such as $P(3)=15$ and $P(1/2)=15/4$.

Uniqueness is a one-line argument. If $Q$ is another polynomial of degree at most two
through the same three points, then $P-Q$ has degree at most two and vanishes at $0$, $1$
and $2$. A nonzero polynomial of degree two has at most two roots, so $P-Q$ is zero.

The failure mode is equally instructive. Interpolating $1/(1+25x^2)$ on $[-1,1]$ at
equally spaced nodes gives errors that grow with the number of nodes rather than
shrinking. Sampled at a thousand points, the largest deviation is about $1.05$ with nine
nodes, $3.66$ with thirteen, and $14.4$ with seventeen. More data, more accuracy is not a
theorem; here it is false. Placing the nodes at Chebyshev points rather than uniformly
keeps the error bounded.

### The significance

Interpolation is the reason a secret can be split. In Shamir’s scheme a secret is the
constant term of a random polynomial of degree $k-1$, and each share is a point on its
graph. Any $k$ shares determine the polynomial and hence the secret; $k-1$ shares leave
the constant term free, so they reveal nothing. The security is information-theoretic,
and it rests entirely on the uniqueness proved above.

The same fact powers error-correcting codes. A Reed–Solomon codeword is the evaluation of
a polynomial at many points; a corrupted message is a set of values that no low-degree
polynomial fits, and decoding is interpolation with a tolerance for bad data. Because the
formula works over finite fields, the codes can be built over alphabets a computer can
handle. Numerical integration uses the same machinery: Newton–Cotes rules are exact for
polynomials up to their degree of construction.

### The connections

**[022](#w022)** is the mirror image: a generating function stores a sequence in the
coefficients of a series, while interpolation recovers coefficients from values at chosen
points. **[054](#w054)** builds a polynomial from derivative data at one point, where this
entry builds one from value data at many points. **[166](#w166)** applies the same
principle to signals: samples at discrete times determine a band-limited function, just as
values at nodes determine a polynomial.

### The reflection

The formula is exact, and its exactness is a statement about dimension, not about data. It
says that $n+1$ numbers can pin down an element of an $(n+1)$-dimensional space, and no
more. Whether the resulting element describes anything between the nodes is a separate
question, decided by where the nodes were placed. Interpolation is a change of
coordinates; approximation is a choice of coordinates, and the two should not be confused.
