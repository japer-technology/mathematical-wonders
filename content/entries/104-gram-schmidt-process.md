---
id: '104'
slug: gram-schmidt-process
title: Gram–Schmidt process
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
  latex: '\{v_i\}\ \text{independent}\ \Rightarrow\ \{q_i\}\ \text{orthonormal},\ \operatorname{span}\{q_i\}=\operatorname{span}\{v_i\}'
  source: independent vectors ⇒ orthonormal basis
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: v_k
    meaning: the k-th input vector of the list, assumed linearly independent
    status: unverified
  - symbol: q_k
    meaning: the k-th orthonormal vector produced by the process
    status: unverified
  - symbol: w_k
    meaning: the intermediate vector left after the earlier components are removed
    status: unverified
  - symbol: ⟨u,v⟩
    meaning: the inner product of two vectors
    status: unverified
  - symbol: ‖v‖
    meaning: the length of v, the square root of the inner product of v with itself
    status: unverified
  - symbol: span
    meaning: the set of all linear combinations of a list of vectors
    status: unverified
  - symbol: n
    meaning: the number of vectors in the list
    status: unverified
  - symbol: r_{jk}
    meaning: the coefficient of q_j in the expansion of v_k, an entry of R
    status: unverified
  - symbol: Q, R
    meaning: the orthogonal and upper triangular factors in the matrix form
    status: unverified
connection: "skew directions ↔ perpendicular rulers"
payoff: "The trade: one square root per vector buys perpendicular rulers, after which every coordinate is a single inner product"
connections:
  - '098'
  - '106'
  - '103'
sources: []
status: editorial-review
accessibility:
  spoken: Every linearly independent list of vectors can be converted into an orthonormal basis that spans the same nested subspaces at every step.
  equations:
    - alt: The inner product of w k with q i equals the inner product of v k with q i minus the sum over j below k of the inner product of v k with q j times the inner product of q j with q i, which equals the inner product of v k with q i minus itself, namely zero.
      note: the orthogonality computation
    - alt: q one is one over root two times the column one, one, zero; q two is one over root six times the column one, minus one, two; q three is one over root three times the column minus one, one, one.
      note: the three orthonormal vectors of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1008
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
    - the Gram 1883 and Schmidt 1907 papers are recorded in research/references.bib (page ranges confirmed as Crelle 94, 41–73 and Math. Ann. 63, 433–476); the primary texts have not been consulted directly
    - Laplace's earlier orthogonalisation is located in the Théorie analytique des probabilités (1812; the elimination appears in the first supplement of 1816, p. 497ff); Cauchy's earlier use is asserted but no specific memoir has been identified, and it needs checking against Hald (1998) or Cheney–Kincaid
    - the stability remark about classical versus modified Gram–Schmidt is verified against Björck (1967) and Rice (1966); a bibliography entry (key bjorck1967 added 2026-11-27)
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

Finding the coordinate of a vector in a basis means solving a linear system.
In an orthonormal basis there is nothing to solve: each coefficient is a
single inner product. The Gram–Schmidt process is the conversion that buys
this convenience from any basis at all, and it does so without changing the
subspaces spanned along the way.

The construction is one step repeated. Take the next vector, subtract its
shadow on each direction already fixed, and what remains is perpendicular to
all of them. The price is a square root per vector; the gain is that every
projection, every least-squares fit and every coordinate calculation
afterwards becomes a dot product.

### The expression

The claim is a proposition about a construction. Given linearly independent
vectors $v_1,\ldots,v_n$ in a space with an inner product, there are
orthonormal vectors $q_1,\ldots,q_n$ such that, for every $k$, the first $k$
of the $q$ span the same subspace as the first $k$ of the $v$.

The construction is recursive. At stage $k$, subtract from $v_k$ its component
along each earlier $q_j$, then divide by the length of what is left.

The hypotheses are not decoration. Independence ensures that the remainder is
never the zero vector, since a zero remainder would express $v_k$ as a
combination of its predecessors. The inner product must be positive definite,
so that a nonzero vector has a positive length.

### The meaning

Each step removes from a vector everything that the directions already chosen
can account for. What survives is the part of the vector that points outside
their span, and dividing by its length makes it a unit vector. The process is
a sequence of shadow-castings, each one reducing the unexplained part.

Because only multiples of earlier vectors are subtracted, the span of the
first $k$ vectors never changes. The process is a change of basis at each
stage, and the change is triangular: the $k$-th new vector depends on the
first $k$ old ones and no others. That triangular shape is what later becomes
the matrix $R$.

### The symbols

The vectors $v_1,\ldots,v_n$ are the input list, assumed independent; the
vectors $q_1,\ldots,q_n$ are the orthonormal output. The intermediate vector
$w_k$ is $v_k$ with its earlier components removed, so
$q_k=w_k/\lVert w_k\rVert$. The inner product is written $\langle u,v\rangle$
and the length $\lVert v\rVert=\sqrt{\langle v,v\rangle}$.

The index $k$ runs from $1$ to $n$, and $j$ runs over the earlier stages,
$1\le j<k$. The span of a list is the set of all its linear combinations. In
the matrix form, $Q$ has the $q_j$ as columns, $R$ is upper triangular, and
$r_{jk}$ is the coefficient of $q_j$ in $v_k$.

### The discovery

The procedure carries two names attached by later writers. Jørgen Pedersen
Gram published an orthogonalisation for series expansions in 1883, and Erhard
Schmidt gave the version for integral equations in 1907; the same elimination
of components appears earlier in least-squares work by Laplace and Cauchy,
which is why the attribution is less clean than the name suggests.

The numerical history is separate and more recent. In exact arithmetic the
classical and modified forms of the process agree; in floating point they do
not, and the modified ordering loses orthogonality far more slowly.
Householder reflections, which reach the same factorisation by another route,
became the standard choice for computation. These attributions still need
bibliographic checking.

### The insight

The engine is one identity. Suppose the earlier vectors are orthonormal and
set $w_k=v_k-\sum_{j<k}\langle v_k,q_j\rangle q_j$. Then for each $i<k$,

$$
\langle w_k,q_i\rangle=\langle v_k,q_i\rangle
-\sum_{j<k}\langle v_k,q_j\rangle\langle q_j,q_i\rangle
=\langle v_k,q_i\rangle-\langle v_k,q_i\rangle=0.
$$

The sum collapses because $\langle q_j,q_i\rangle$ is zero unless $j=i$. The
subtraction therefore removes exactly the components along the earlier
directions and nothing else, and the coefficient $\langle v_k,q_j\rangle$ is
the signed length of the shadow that $v_k$ casts on $q_j$. Independence then
guarantees that $w_k$ is nonzero.

### The demonstration

Apply the process to $v_1=(1,1,0)$, $v_2=(1,0,1)$ and $v_3=(0,1,1)$ in
ordinary three-dimensional space. The first vector has length $\sqrt2$, so
$q_1=(1,1,0)/\sqrt2$. Subtracting the component of $v_2$ along $q_1$ leaves
$(1,0,1)-\frac12(1,1,0)=(\frac12,-\frac12,1)$, of length $\sqrt{3/2}$, so
$q_2=(1,-1,2)/\sqrt6$. Repeating for $v_3$ removes $\frac12(1,1,0)$ and
$\frac16(1,-1,2)$, leaving $(-\frac23,\frac23,\frac23)$, of length $2/\sqrt3$,
so $q_3=(-1,1,1)/\sqrt3$.

$$
q_1=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\\0\end{pmatrix},\quad
q_2=\frac{1}{\sqrt6}\begin{pmatrix}1\\-1\\2\end{pmatrix},\quad
q_3=\frac{1}{\sqrt3}\begin{pmatrix}-1\\1\\1\end{pmatrix}.
$$

The pairwise inner products are $1-1+0=0$, $-1+1+0=0$ and $-1-1+2=0$, and each
vector has length $1$. The spans are preserved:
$v_2=\frac{1}{\sqrt2}q_1+\frac{3}{\sqrt6}q_2$, with no $q_3$ term, exactly as
the triangular structure predicts. The plane spanned by $v_1$ and $v_2$ has
equation $x-y-z=0$, and $q_1$ and $q_2$ satisfy it while $q_3$ does not.

Collecting the coefficients gives the factorisation $A=QR$, whose diagonal
entries are $\sqrt2$, $\sqrt{3/2}$ and $2/\sqrt3$. A dependent list fails at
the step where it becomes dependent: with $v_3=v_1+v_2$ the remainder is zero,
and no unit vector can be produced.

### The significance

The factorisation is the numerical form of the process, and it is how least
squares is solved in practice: a QR factorisation of a tall matrix reduces a
regression to two triangular solves, with better accuracy than forming the
normal equations. Householder reflections compute the same $Q$ and $R$ without
ever materialising an ill-conditioned intermediate basis.

The process also manufactures the classical orthogonal polynomials.
Orthogonalising $1,x,x^2,\ldots$ with respect to the inner product
$\int_{-1}^{1}f(x)g(x)\,dx$ produces the Legendre polynomials, and other
weights produce the Chebyshev, Laguerre and Hermite families. Each is a
Gram–Schmidt output, and each is why a differential equation can be solved by
expanding in a series of orthogonal functions.

### The connections

**[098](#w098)** defines the bases this process rewrites; Gram–Schmidt shows
that an orthonormal basis is available whenever a basis is.

**[106](#w106)** records the same work in matrix form, $A=QR$, with $Q$
orthogonal and $R$ upper triangular.

**[103](#w103)** uses the result: the spectral theorem promises an orthonormal
eigenbasis, and orthogonalising within each eigenspace supplies one when
eigenvalues repeat.

### The reflection

The process does not make a basis prettier; it shows that perpendicular
coordinates are available in any inner-product space, at the cost of one
projection per earlier direction. What it preserves is the flag of nested
subspaces, and that preservation is what makes the triangular factor $R$
possible.