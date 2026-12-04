---
id: 099
slug: rank-nullity-theorem
title: Rank–nullity theorem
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
  latex: \dim V = \operatorname{rank} T + \operatorname{nullity} T
  source: dim V = rank T + nullity T
  confidence: high
  notes: []
symbols:
  - symbol: V
    meaning: the domain vector space, assumed finite-dimensional
    status: verified
  - symbol: W
    meaning: the codomain vector space, not assumed finite-dimensional
    status: verified
  - symbol: T
    meaning: a linear map from V to W
    status: verified
  - symbol: ker T
    meaning: the kernel of T, the set of vectors it sends to zero
    status: verified
  - symbol: im T
    meaning: the image of T, the set of values it takes
    status: verified
  - symbol: rank T
    meaning: the dimension of the image of T
    status: verified
  - symbol: nullity T
    meaning: the dimension of the kernel of T
    status: verified
  - symbol: n
    meaning: the dimension of V, equal to the number of columns of a matrix for T
    status: verified
connection: "what a map preserves ↔ what it collapses"
payoff: "The accounting that predicts solution sets: none, one, or a family whose size is fixed in advance"
connections:
  - '097'
  - '098'
  - '108'
sources:
  - boyer2011
status: editorial-review
accessibility:
  spoken: The dimension of the domain equals the rank of the linear map plus the dimension of its kernel.
  equations:
    - alt: A three by four matrix whose rows are one, two, zero, one; zero, one, one, one; one, three, one, two.
      note: the matrix used to test the theorem
    - alt: The general solution is the vector with entries minus two x two minus x four, x two, minus x two minus x four, and x four.
      note: the kernel written with two free parameters
  status: auto
editorial:
  imported: false
  word_count: 1145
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
    - checked in verification wave - the nineteenth-century dating is consistent with Sylvester’s law of nullity of 1884, which introduced the rank and nullity vocabulary; the matrix arithmetic in the demonstration (rank two, a kernel spanned by two vectors, a particular solution) was recomputed independently; claims c1-c5 were verified by recomputation only, with no recorded source in the bibliography yet
    - a precise first attribution of the theorem as a named statement still needs checking against nineteenth- and twentieth-century sources; a Sylvester 1884 bibliography entry is proposed
    - the proof sketch needs independent mathematical review before the entry advances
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

A linear map can flatten a three-dimensional space onto a plane, and something
is destroyed when it does: an entire direction is crushed to a point. The
rank–nullity theorem says that nothing else is lost. The dimension of what
survives plus the dimension of what is crushed equals the dimension of the
space you started with.

That accounting is exact, not an inequality, and it holds for every linear map
between finite-dimensional spaces. It is also why questions about linear
equations have answers of only three kinds: none, one, or a family whose size
the theorem predicts in advance.

### The expression

The statement is a theorem about a linear map $T$ from $V$ to $W$, with $V$ of
finite dimension over a field. The rank of $T$ is the dimension of its image,
the set of values it actually takes. The nullity is the dimension of its
kernel, the set of vectors it sends to zero. The theorem asserts that these
two numbers add to the dimension of $V$.

The hypothesis that matters is linearity, together with finite dimension of
$V$. Nothing is assumed about the dimension of $W$: the image lies inside $W$,
but its size is governed by $V$. For a matrix with $n$ columns the same
statement reads that the number of pivot columns plus the number of free
columns equals $n$.

### The meaning

A linear map partitions its domain into fibres, one for each point of the
image. The fibre over a value $Tv$ is the translate $v+\ker T$: every vector
that differs from $v$ by something the map cannot see. The image indexes the
fibres, the kernel measures the size of each one, and the theorem says their
dimensions add to the dimension of the whole space.

The mental picture is a projection onto a screen. The screen’s dimension is
the rank, the direction of the light is the kernel, and together they account
for the dimension of the room. Degrees of freedom split into visible and
invisible, and none vanishes without a trace.

### The symbols

$V$ and $W$ are vector spaces over a common field, and $T:V\to W$ is linear,
meaning $T(u+v)=Tu+Tv$ and $T(cu)=cTu$. The kernel $\ker T$ is the set of $u$
with $Tu=0$; the image $\operatorname{im}T$ is the set of values $Tv$. The
rank is $\dim(\operatorname{im}T)$ and the nullity is $\dim(\ker T)$. The
letter $n$ denotes $\dim V$.

If $T$ is given by an $n$-column matrix $A$, the kernel is the null space of
$A$, the image is its column space, and the rank is the number of pivots in
elimination.

### The discovery

The matrix version is a nineteenth-century fact about determinants and
simultaneous equations, expressed in the language of rank once that word
entered the vocabulary. The version for abstract linear maps belongs to the
twentieth-century axiomatic treatment, when kernels and images replaced arrays
of coefficients as the primary objects.

A precise first statement is hard to attribute, and the record here needs
checking before the entry advances. What is clear is that the identity became
central only when linear algebra was taught as the study of maps rather than
the manipulation of determinants.

### The insight

The mechanism is basis extension, and it settles the whole theorem in one
move. Start with a basis $u_1,\ldots,u_k$ of the kernel and extend it to a
basis $u_1,\ldots,u_k,w_1,\ldots,w_r$ of $V$; finite dimension guarantees the
extension. Then the images $Tw_1,\ldots,Tw_r$ form a basis of the image.

They span, because any $v$ is a combination of the extended basis and the
kernel part dies under $T$. They are independent, because a relation
$\sum b_j Tw_j=0$ says that $\sum b_j w_j$ lies in the kernel, hence is a
combination of the $u_i$, and the extended basis is independent. So $r$ is the
rank, $k$ is the nullity, and $k+r=\dim V$.

### The demonstration

The count is tested on a matrix rather than assumed. Let

$$
A=\begin{pmatrix}1&2&0&1\\0&1&1&1\\1&3&1&2\end{pmatrix}.
$$

The third row is the sum of the first two, and the first two are not multiples
of each other, so elimination produces two pivots and the rank is $2$. The
first two columns are independent, and the third and fourth are combinations
of them: the third is $c_2-2c_1$ and the fourth is $c_1+c_3$. The column space
therefore has dimension $2$.

Solving $Ax=0$ with $x_2$ and $x_4$ free gives

$$
x=(-2x_2-x_4,\;x_2,\;-x_2-x_4,\;x_4),
$$

so the kernel is spanned by $(-2,1,-1,0)$ and $(-1,0,-1,1)$. Each is sent to
zero, and neither is a multiple of the other, so the nullity is $2$. The count
is $2+2=4$, the number of columns, exactly as the theorem requires.
Consistency behaves the same way: with $b=(1,0,1)$ the vector $(1,0,0,0)$ is a
particular solution, and every other solution differs from it by an element of
the kernel, so the solutions form a plane in four dimensions.

### The significance

The identity settles what a linear system can look like. A system $Ax=b$ with
$n$ unknowns has a solution exactly when $b$ lies in the column space, and
when it does, the solution set is a translate of the kernel, so its dimension
is the nullity. If there are more unknowns than equations, the nullity is at
least $n-m>0$ and a solution can never be unique.

It also reaches into analysis. The solutions of a homogeneous linear
differential equation of order $n$ form an $n$-dimensional vector space, which
is a rank–nullity statement about the operator that sends a function to the
left-hand side of the equation. The singular value decomposition is the same
bookkeeping in a numerical dress, with the rank equal to the number of nonzero
singular values.

### The connections

**[097](#w097)** produces the two numbers: the pivots of elimination give the
rank, and the columns without a pivot give the nullity.

**[098](#w098)** supplies the dimension theory being counted, in particular
the extension of an independent list to a basis.

**[108](#w108)** sharpens the count for non-square matrices: the rank is the
number of nonzero singular values, and the kernel is spanned by the right
singular vectors whose singular value is zero.

### The reflection

Rank–nullity is an accounting identity rather than an inequality, and its
exactness is what makes it useful: there is no slack to absorb a mistake. It
also explains why a linear system with more unknowns than equations is never
uniquely solvable, however many equations are added.