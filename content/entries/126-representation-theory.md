---
id: '126'
slug: representation-theory
title: Representation theory
part:
  numeral: VIII
  slug: algebra-symmetry
  title: Algebra, Symmetry & Structure
discipline: abstract algebra
themes:
- groups
- symmetry
- abstract-algebra
expression:
  kind: math
  latex: '\rho:G\to GL(V)'
  source: group elements ↦ matrices
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: G
    meaning: the group whose elements are being represented
    status: unverified
  - symbol: k
    meaning: the field of scalars, taken as the complex numbers for the finite groups discussed here
    status: unverified
  - symbol: V
    meaning: the vector space on which the group acts, of dimension d
    status: unverified
  - symbol: GL(V)
    meaning: the group of invertible linear maps from V to itself
    status: unverified
  - symbol: ρ
    meaning: the representation itself, a homomorphism from G into GL(V)
    status: unverified
  - symbol: ρ(g)
    meaning: the invertible matrix, or linear map, assigned to the group element g
    status: unverified
  - symbol: χ(g)
    meaning: the character of g, defined as the trace of ρ(g) and independent of the basis chosen
    status: unverified
  - symbol: d
    meaning: the degree of a representation, the dimension of V; dᵢ are the degrees of the irreducible ones
    status: unverified
  - symbol: ⊕
    meaning: direct sum, the operation by which a representation is built from smaller invariant pieces
    status: unverified
connection: "an abstract group ↔ a family of matrices that multiplies the same way"
payoff: "The linear stage on which an abstract group acts, decomposing into irreducible pieces with traces as shadows"
connections:
  - '113'
  - '115'
  - '103'
sources: []
status: editorial-review
accessibility:
  spoken: A representation assigns to each element of a group an invertible matrix, so that multiplying two group elements corresponds exactly to multiplying their two matrices, and the identity element corresponds to the identity matrix.
  equations:
    - alt: The averaged inner product of u and v is one over the order of the group, times the sum over all group elements of the inner product of rho of g applied to u with rho of g applied to v.
      note: the averaging device in the insight section
    - alt: The matrix of the transposition one two has first row minus one and one, second row zero and one; the matrix of the three-cycle one two three has first row zero and minus one, second row one and minus one.
      note: the two generators of the two-dimensional representation of S3
    - alt: The product of those two matrices is the matrix of the transposition two three, with first row one and zero, second row one and minus one.
      note: the homomorphism condition checked on two generators
    - alt: One sixth of the sum of one times four, three times zero and two times one equals one, which shows that the character of the two-dimensional representation is irreducible.
      note: the character inner product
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
    - the statement that two representations of a finite group with the same character are isomorphic is used without proof and needs the orthogonality relations; a textbook citation, recorded as serre1977 (added 2026-11-27), is in the bibliography (added 2026-11-27)
    - the chemical and particle-physics examples are named without sources
    - the complete-reducibility claims c2 and c3 rest on Maschke's theorem, recorded as maschke1899 (Mathematische Annalen 52, 363 to 368, added 2026-11-27)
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

Turn an equilateral triangle by a third of a turn. The triangle returns to
itself, and so does the plane, but no point of the plane returns to where it
was. The same holds for the two reflections and the identity, so the six
symmetries of the triangle become six matrices that multiply exactly as the
symmetries compose.

What makes this more than a trick is how much survives. A multiplication table
is a closed book: it says what the products are and nothing more. Matrices
bring a whole apparatus — kernels, eigenvalues, traces — and that apparatus
measures the group rather than the particular matrices chosen. Change the
basis and the matrices change; the trace does not.

### The expression

The source string is a definition of the central object. A representation of a
group $G$ on a vector space $V$ over a field $k$ is a homomorphism
$\rho:G\to\operatorname{GL}(V)$; equivalently, a linear action of $G$ on $V$,
giving each $g$ an invertible map $\rho(g)$ with $\rho(gh)=\rho(g)\rho(h)$ and
$\rho(e)=I$.

Each condition does work. The map must preserve the group law, so it is a
homomorphism, not merely a function on the elements. The scalars must form a
field, since invertibility is a field notion. The dimension of $V$ is the
degree. The representation is faithful when $\rho$ is injective, and two
representations are equivalent when an invertible linear map carries one to
the other. Nothing requires lengths or angles to be preserved.

### The meaning

The mental model is a stage on which the group acts. Elements are verbs, the
vector space is the set of states they move, and the homomorphism condition
says that doing $g$ and then $h$ is doing $gh$.

A linear stage can be cut into pieces. An invariant subspace is one the group
moves inside itself, and a representation with none is irreducible. For a
finite group over the complex numbers every representation is a direct sum of
irreducibles, so the irreducibles are the atoms. Each atom also casts a
numerical shadow: the character $\chi(g)$, the trace of $\rho(g)$, one number
per element, unchanged when the basis changes.

### The symbols

$G$ is the group, written multiplicatively, with identity $e$. The field $k$
holds the scalars; for the finite groups here it can be taken as $\mathbb{C}$.
The space $V$ has dimension $d$, and $\operatorname{GL}(V)$ is the group of
invertible linear maps of $V$ to itself; once a basis is chosen it is the
group of invertible $d\times d$ matrices. The map $\rho$ is the representation
and $\rho(g)$ the matrix attached to $g$. The character
$\chi(g)=\operatorname{tr}\rho(g)$ is constant on conjugacy classes. The
symbol $\oplus$ denotes direct sum, and $d_{i}$ runs over the degrees of the
distinct irreducible representations.

### The discovery

The subject was built twice, for different reasons. Ferdinand Georg Frobenius
created the character theory of finite groups in the 1890s, taking up a
question from Dedekind about the group determinant. Burnside used characters
in 1904 to prove that a group whose order has at most two prime factors is
solvable. Meanwhile the symmetries of atoms and of differential equations were
being studied as groups acting on spaces of states, the route by which the
same ideas entered physics.

The vocabulary is later than the theorems. “Representation” renders the German
Darstellung, and the definition as a homomorphism into a general linear group
belongs to the twentieth-century axiomatic account. Dates and attributions
need checking against the originals.

### The insight

The mechanism is an average. Start with any inner product on $V$; nothing in
the definition supplies one. Average it over the group:

$$
\langle u,v\rangle_{G}=\frac{1}{|G|}\sum_{g\in G}\langle \rho(g)u,\rho(g)v\rangle .
$$

The average is unchanged when $u$ and $v$ are both moved by $\rho(h)$, because
multiplying every group element by $h$ only permutes the terms of the sum. The
averaged product is invariant.

That alone does the work. If $W$ is invariant, its orthogonal complement with
respect to an invariant inner product is invariant too, since every $\rho(g)$
preserves the orthogonal relation. Every invariant subspace therefore has an
invariant partner, and induction splits the representation into irreducibles.
Over $\mathbb{C}$, a short further argument forces any group-commuting map
between irreducibles to be zero or a scalar.

### The demonstration

Let $G$ be the six permutations of three letters acting on
$V=\{(x_{1},x_{2},x_{3}):x_{1}+x_{2}+x_{3}=0\}$ by permuting coordinates, with
basis $u=(1,-1,0)$ and $v=(0,1,-1)$. The transposition $(12)$ and the
three-cycle $(123)$ act by

$$
\rho(12)=\begin{pmatrix}-1&1\\0&1\end{pmatrix},
\qquad
\rho(123)=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}.
$$

Their product is the matrix of $(23)$:

$$
\rho(12)\rho(123)=\begin{pmatrix}1&0\\1&-1\end{pmatrix}=\rho(23).
$$

That is the homomorphism condition tested on two generators; it holds for
every pair.

The character takes the value $2$ at the identity, $0$ at each of the three
transpositions (trace $-1+1$) and $-1$ at each of the two three-cycles (trace
$0-1$). Its inner product with itself is therefore

$$
\langle\chi,\chi\rangle=\frac{1}{6}\left(1\cdot 2^{2}+3\cdot 0^{2}+2\cdot(-1)^{2}\right)=1,
$$

and a character of norm $1$ is exactly an irreducible one. This plane is
therefore irreducible, and the permutation representation on $\mathbb{R}^{3}$
is that plane plus the trivial line spanned by $(1,1,1)$, since $3=1+2$. The
other two irreducibles are the trivial character and the sign, both of degree
$1$, and $1^{2}+1^{2}+2^{2}=6=|G|$.

### The significance

The most immediate use is counting what symmetry forbids. In chemistry a
molecule’s symmetry group acts on its vibrational modes, and decomposition
into irreducibles sorts the modes into types; which of them can absorb
infrared or Raman light is decided by which irreducible pieces occur, with the
character table as the working tool.

In physics the same decomposition labels states. Hadrons were sorted into
multiplets of $\mathrm{SU}(3)$ before the quark model explained why, and every
field in the Standard Model sits in a representation of the gauge group, which
fixes its allowed interactions.

Inside mathematics the effect is structural. The irreducible representations
of the circle group are the functions $x\mapsto e^{inx}$, so Fourier series is
this theory applied to one particular group. Character orthogonality also
gives a linear-algebra proof of Burnside’s theorem, and the same machinery
reappears in the Langlands programme.

### The connections

**[113](#w113)** supplies the axioms that $\rho$ must preserve: because $\rho$
is a homomorphism, every identity derived from associativity and inverses
holds for the matrices as well. **[115](#w115)** embeds a group in
permutations of itself, and applying that construction with permutation
matrices gives the regular representation, which contains every irreducible as
a summand. **[103](#w103)** explains the abelian case: commuting unitary
operators can be diagonalised in a common basis, so every irreducible
representation of an abelian group has degree one.

### The reflection

The translation is exact in a way that can be checked. Characters separate
representations, their squared degrees add up to the order of the group, and a
group is abelian precisely when all of its irreducibles have degree one. What
the matrices see is not a shadow of the group but a linear record of it, and
the record is what makes symmetry computable.
