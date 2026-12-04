---
id: 098
slug: vector-spaces-bases
title: Vector spaces and bases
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
  latex: v = \sum c_{i}e_{i}
  source: v = Σ cᵢeᵢ
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: v
    meaning: a vector of the space, the object being described
    status: unverified
  - symbol: e_i
    meaning: the i-th vector of the chosen ordered basis
    status: unverified
  - symbol: c_i
    meaning: the coefficient of e_i, that is, the i-th coordinate of v
    status: unverified
  - symbol: n
    meaning: the dimension of the space, hence the number of basis vectors
    status: unverified
  - symbol: F
    meaning: the field of scalars, usually the real or complex numbers
    status: unverified
  - symbol: Σ
    meaning: summation over the index i from 1 to n
    status: unverified
  - symbol: '[v]_B'
    meaning: the tuple of coordinates of v relative to the ordered basis B
    status: unverified
connection: "arrows, polynomials and signals ↔ one list of coordinates"
payoff: "The deal that makes abstraction pay: choose a basis freely, but its size is fixed by the space alone"
connections:
  - '097'
  - '099'
  - '104'
sources: []
status: editorial-review
accessibility:
  spoken: Every vector in a finite-dimensional space equals a sum of scalar multiples of the chosen basis vectors, and those scalars are its coordinates in that basis.
  equations:
    - alt: The polynomial three plus five x plus two x squared equals zero times one, plus one times one plus x, plus two times one plus two x plus x squared, which comes back to three plus five x plus two x squared.
      note: the worked expansion in the second basis
    - alt: The column three, five, two equals the three by three upper triangular matrix with rows one, one, one; zero, one, two; zero, zero, one, multiplied by the column zero, one, two.
      note: change of basis matrix acting on the coordinates
  status: auto
editorial:
  imported: false
  word_count: 1067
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
    - the axiomatic-definition attribution is confirmed by secondary sources, but the primary texts of Grassmann 1844 and Peano 1888 remain unconsulted
    - claims c1 to c4 await recorded sources; axler2015 is now recorded in the bibliography
    - claim c5 and the Hamel entry now have hamel1905 recorded in the bibliography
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

A polynomial of degree at most five and an arrow in the plane have nothing in
common except the way they add and scale. Add two polynomials and the result
is a polynomial; multiply one by a number and it stays one. The same holds for
arrows, for solutions of a homogeneous linear differential equation, for sound
signals and for matrices of a fixed size. Once the shared rules are isolated,
a theorem proved from those rules alone holds in every one of those settings
at once.

The price is the interesting part. To compute with an abstract vector one must
choose a basis, and the basis is not given by the space. What the space does
fix is how many basis vectors any basis must contain.

### The expression

The displayed identity is an expansion, not an equation to be solved. Fix a
vector space $V$ over a field $F$, a finite ordered basis $(e_1,\ldots,e_n)$
and a vector $v$. Then $v$ is a sum of scalar multiples of the basis vectors,
and the scalars $c_i$ are unique.

Two conditions do the work. The basis must span $V$, so that an expansion
exists for every $v$, and it must be linearly independent, so that the
expansion is unique. Independence is what forbids a second list of
coefficients: subtracting one expansion from another gives a relation among
the $e_i$, and independence forces every coefficient in that relation to be
zero. The sum is finite by definition; an infinite sum would need a notion of
convergence, which a bare vector space does not supply.

### The meaning

A basis is a set of directions from which every other direction can be
assembled by stretching and adding. The vector is the object; the list of
coefficients is a description of it, and the description depends on the
directions chosen. Change the basis and the same vector receives a different
list.

This is the move made in coordinate geometry, raised to a principle. Questions
about vectors become questions about lists of numbers, which can be computed
with. A clumsy basis can make a simple object look complicated, so the choice
matters even though the theorems do not depend on it. Dimension is the part of
the description that no choice can alter.

### The symbols

$V$ is the vector space and $F$ the field of scalars, usually the real or
complex numbers. The vectors $e_1,\ldots,e_n$ form the ordered basis; the
order matters because it fixes which coordinate is first. The scalar $c_i$ is
the coefficient of $e_i$, and the index $i$ runs from $1$ to $n$, the
dimension of $V$. The summation sign $\Sigma$ abbreviates the finite sum.

Square brackets write the coordinate tuple: $[v]_B=(c_1,\ldots,c_n)$ is the
coordinate tuple of $v$ relative to the basis $B$. The span of a set is the
collection of all its linear combinations, and a list is independent when no
nontrivial combination of it is zero.

### The discovery

The ideas arrived before the axioms. Hermann Grassmann’s Ausdehnungslehre of
1844 treated linear combinations, independence and dimension geometrically, in
a notation that few contemporaries read. Giuseppe Peano gave an axiomatic
account of vector spaces over the real numbers in 1888, and the definition
over an arbitrary field settled in the early twentieth century, when algebra
reorganised itself around structures rather than around the number systems it
had grown from.

The reach of the definition became clearer once it was separated from
geometry. Georg Hamel showed in 1905 that the real numbers, viewed as a vector
space over the rationals, have a basis, necessarily uncountable, and that the
result needs a choice principle. The vocabulary took longer to settle than the
ideas, and the historical record here still needs checking.

### The insight

The mechanism is exchange. Suppose a spanning list has $n$ vectors and an
independent list has $m$ vectors with $m>n$. Take the first independent
vector. It is a combination of the spanning list, so one of those spanning
vectors can be replaced by it without losing the span. Repeat: each
independent vector replaces a spanning one, and after $n$ steps the spanning
list is exhausted while independent vectors remain. Those leftovers would then
be combinations of the vectors already inserted, contradicting independence.

So an independent list can never be longer than a spanning list, and any two
bases of the same space have the same length. That is why dimension is well
defined, and why the expansion above has exactly $n$ coefficients.

### The demonstration

Take $V$ to be the polynomials of degree at most two, with basis
$B=(1,x,x^2)$, and let $p(x)=3+5x+2x^2$. A second basis is
$C=(1,\,1+x,\,1+2x+x^2)$. Writing $p=a+b(1+x)+c(1+2x+x^2)$ and comparing
coefficients gives $c=2$ from the $x^2$ term, then $b+2c=5$, then $a+b+c=3$,
so $(a,b,c)=(0,1,2)$.

$$
p(x)=0\cdot1+1\cdot(1+x)+2\cdot(1+2x+x^2)=3+5x+2x^2.
$$

These coordinates differ from $(3,5,2)$, the coordinates in $B$, and both
describe the same polynomial. The change of basis is recorded by the matrix
whose columns are the $C$-vectors written in $B$:

$$
\begin{pmatrix}3\\5\\2\end{pmatrix}
=\begin{pmatrix}1&1&1\\0&1&2\\0&0&1\end{pmatrix}
\begin{pmatrix}0\\1\\2\end{pmatrix}.
$$

Independence of $C$ follows from the same comparison: $a+b(1+x)+c(1+x)^2=0$
forces $c=0$, then $b=0$, then $a=0$. Three independent vectors in a space of
dimension three form a basis, so every polynomial of degree at most two has
coordinates in $C$.

The same idea appears in the plane. Relative to the basis $((1,1),(1,-1))$,
the vector $(7,3)$ has coordinates $(5,2)$, because $5(1,1)+2(1,-1)=(7,3)$; in
the standard basis its coordinates are $(7,3)$.

### The significance

Choosing a basis turns a vector problem into arithmetic, and the choice can
decide whether the arithmetic is short or long. The Fourier expansion of a
signal uses a basis of sines and cosines, the discrete cosine transform behind
JPEG is a change of basis, and a polynomial interpolant is a vector written in
the basis of Lagrange polynomials. In each case the object stays the same and
the work is done in coordinates.

The idea also gives a way to prove things without coordinates. A statement
about dimensions, kernels and images can be checked once for abstract spaces
and then applied to function spaces, sequence spaces and finite fields without
repeating the argument.

### The connections

**[097](#w097)** supplies the test: putting vectors into a matrix and
eliminating decides whether they are independent, and how many of them a basis
needs.

**[099](#w099)** is the dimension theorem for maps between these spaces, and
its proof extends a basis of a kernel to a basis of the whole space.

**[104](#w104)** takes a basis and improves it, turning any independent list
into an orthonormal one without changing the span.

### The reflection

A basis is a choice the space does not make; what the space does determine is
how many vectors any basis must contain. Coordinates are a language rather
than an object, and the discipline of linear algebra consists in knowing which
statements survive a change of language.