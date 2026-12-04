---
id: '100'
slug: determinant
title: Determinant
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
  latex: \det A
  source: det A
  confidence: high
  notes: []
symbols:
  - symbol: A
    meaning: an n by n matrix of numbers, taken here over the real numbers
    status: unverified
  - symbol: n
    meaning: the number of rows of A, equal to its number of columns
    status: unverified
  - symbol: a_ij
    meaning: the entry in row i and column j of A, with indices running from 1 to n
    status: unverified
  - symbol: σ
    meaning: a permutation of the indices 1 to n
    status: unverified
  - symbol: S_n
    meaning: the set of all n factorial permutations of n indices
    status: unverified
  - symbol: sgn(σ)
    meaning: plus one for an even permutation and minus one for an odd one
    status: unverified
  - symbol: M_ij
    meaning: the minor left after deleting row i and column j of A
    status: unverified
  - symbol: b
    meaning: the right-hand side vector of a square system A x equals b
    status: verified
  - symbol: A_j
    meaning: the matrix A with column j replaced by b, in Cramer’s rule
    status: verified
  - symbol: I
    meaning: the identity matrix, whose determinant is one
    status: unverified
connection: "signed volume of a parallelepiped ↔ a sum of signed products of entries"
payoff: "One scalar that answers four questions at once: independence, unique solution, orientation, volume scale"
connections:
- '099'
- '101'
- '105'
sources:
- cramer1750
status: editorial-review
accessibility:
  spoken: The determinant of the square matrix A, the signed factor by which A scales volume.
  equations:
    - alt: The determinant of A equals the sum over all permutations sigma of the sign of sigma times the product of the entries selected by sigma, one from each row and each column.
      note: the permutation definition
    - alt: The determinant of A equals the sum over j from one to n of minus one to the power i plus j, times the entry in row i and column j, times the determinant of the minor obtained by deleting row i and column j.
      note: the cofactor expansion along row i
    - alt: The three by three example matrix has rows one, two, three; four, five, six; seven, eight, ten.
      note: the matrix used in the six-term example
    - alt: The six signed terms are fifty minus eighty minus one hundred and five minus forty-eight plus eighty-four plus ninety-six, which sum to minus three.
      note: the six-term permutation sum
  status: auto
editorial:
  imported: false
  word_count: 1114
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
  - Cramer’s rule, the determinantal formula displaced from the former 101, is named and stated here with its 1750 attribution (cramer1750, record details checked 2026-12-04); no worked example is given, matching the displaced entry's practical caution
  - Seki's 1683 Kai Fukudai no Hō is confirmed by the secondary literature (Osada 2018) and recorded (seki1683, added 2026-11-27); the Leibniz correspondence entry (leibniz1693) remains marked details-unchecked
  - the uniqueness theorem is stated with a proof sketch; the argument was checked during this review and is sound, but the printed treatment remains a sketch
  - the numerical remark about small determinants and conditioning is mathematically correct (the determinant of c times A is c to the n times the determinant of A) but has not been signed off by a numerical analyst
  - Cayley's 1858 memoir now carries the basis cayley1858; Sylvester's 1850 coining of the word matrix is recorded (sylvester1850, added 2026-11-27)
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

Ask four questions about a square array of numbers. Are its columns
independent? Has the system it encodes exactly one solution? Does the
transformation preserve orientation or reverse it? By what factor does it
multiply volume? One number answers all four, and it is built by adding and
subtracting products of the entries. Nothing in that construction mentions
volume, so the agreement needs an argument.

At zero the number turns destructive: the columns become dependent, the
solution is lost, and volumes collapse. Something that fails so abruptly is
doing real work.

### The expression

The displayed expression applies a function to a matrix; the subject here is
the function itself, a rule giving one scalar to every square matrix. Two
definitions are in use, and they agree. The first sums over permutations:

$$
\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\,
a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}.
$$

Each permutation takes one entry from each row and column; the sign is $+1$
for an even permutation and $-1$ for an odd one. The second expands along row
$i$:

$$
\det A=\sum_{j=1}^{n}(-1)^{i+j}a_{ij}\det M_{ij},
$$

where $M_{ij}$ is what remains after deleting row $i$ and column $j$, one size
smaller, so the rule recurses to $1\times1$ matrices.

Only a square matrix maps a space to itself, so only there is the volume
question well posed. Entries may lie in any field, though the examples here
are real. The empty $0\times0$ determinant is $1$, the empty product.

### The meaning

A matrix sends the standard basis vectors to its columns and the unit cube to
the parallelepiped they span. The determinant is the signed volume of that
parallelepiped: the magnitude is the factor by which volume is multiplied, the
sign records whether orientation survived.

In one dimension, multiplication by $a$ stretches the line by $a$, and a
negative $a$ turns it around. In two dimensions the determinant of the matrix
with columns $(a,c)$ and $(b,d)$ is $ad-bc$, the signed area of the
parallelogram. In three it is the volume of a slanted box.

Zero is the value that matters. The image has no $n$-dimensional volume: the
cube is flattened, distinct inputs share an output, and no inverse exists.
Collapse of volume and failure of invertibility are one event.

### The symbols

$A$ is an $n\times n$ matrix over a field, here the real numbers. The integer
$n$ counts rows and, the matrix being square, columns, and $a_{ij}$ sits in
row $i$ and column $j$.

$\sigma$ is a permutation of $1,\dots,n$, and $S_n$ is the set of all $n!$ of
them. The sign $\operatorname{sgn}(\sigma)$ is $+1$ for an even permutation
and $-1$ for an odd one. The minor $M_{ij}$ is the $(n-1)\times(n-1)$ matrix
left by deleting row $i$ and column $j$. $I$ is the identity, with $\det I=1$.

### The discovery

Determinants came before matrices. They began as expressions written out for
eliminating unknowns from equations: in the late seventeenth century Gottfried
Leibniz and, independently, Seki Takakazu in Japan studied such expressions
and the sign patterns they produce. The matrix became an object in its own
right only in the nineteenth century, with Arthur Cayley and James Joseph
Sylvester; Cauchy had used the French word “déterminant” in a memoir of 1812.

Once the array was the object and the determinant a function of it, questions
about equations became questions about one scalar. These attributions were
checked against the recorded works on 2026-11-27; what could not be sourced is recorded in the gaps.

### The insight

The permutation sum looks like a formula someone chose. It is forced by three
requirements: linearity in each column, alternation, and normalisation, the
identity having determinant $1$.

Exactly one function on $n\times n$ matrices satisfies all three, and it is
that sum. Write each column as a sum of basis vectors; multilinearity expands
the determinant into terms choosing one basis vector per column. A term that
repeats a basis vector has two equal columns and dies by alternation. The
survivors choose each basis vector once, which is a permutation, and its sign
is fixed by the swaps it needs.

Two rules follow: adding a multiple of one column to another changes nothing,
and swapping columns flips the sign. Multiplicativity,
$\det(AB)=\det A\det B$, follows from the same uniqueness: $A\mapsto\det(AB)$
is alternating and multilinear in the columns of $A$, so it equals $\det A$
times a constant, namely $\det B$.

### The demonstration

Take the matrix with columns $(3,2)$ and $(1,4)$, so
$A=\begin{pmatrix}3&1\\2&4\end{pmatrix}$. The two-term Leibniz sum gives
$3\cdot4-1\cdot2=10$, the cofactor expansion agrees, and $10$ is the area of
the parallelogram spanned by the columns.

For a case in which all six terms survive, let

$$
B=\begin{pmatrix}1&2&3\\4&5&6\\7&8&10\end{pmatrix}.
$$

Every entry is nonzero. The six permutations contribute

$$
\begin{aligned}
\det B={}&1\cdot5\cdot10-2\cdot4\cdot10-3\cdot5\cdot7\\
&-1\cdot6\cdot8+2\cdot6\cdot7+3\cdot4\cdot8\\
={}&50-80-105-48+84+96=-3,
\end{aligned}
$$

and the cofactor expansion along the first row gives
$1(50-48)-2(40-42)+3(32-35)=-3$. The three minus signs belong to the
transpositions, the permutations that swap one pair and fix the third index.

The parallelepiped spanned by the three columns has volume $3$; the minus sign
says the ordered triple of columns is left-handed. Two checks remain. The
matrix with columns $(1,2)$ and $(2,4)$ has determinant $4-4=0$, its columns
parallel, and $(2,-1)$ sent to zero. And $\det(2A)=4\det A=40$, because both
columns are doubled: the determinant is linear in each column, not in the
matrix.

### The significance

The determinant measures every change of coordinates. In the
change-of-variables formula for multiple integrals the integrand carries the
absolute value of a Jacobian determinant, the local volume factor; for polar
coordinates that determinant is $r$, which is where the familiar $r$ in the
area element comes from.

Multiplicativity gives the determinant a structural role. The matrices of
determinant $1$ form the special linear group, exactly the maps that preserve
volume and orientation, and the determinant is a homomorphism onto the nonzero
scalars with that group as kernel.

One caution: a small determinant does not mean a nearly singular matrix, since
scaling all entries by $c$ scales the determinant by $c^n$. Software tests
invertibility with singular values instead.

### The connections

**[099](#w099)**, the rank–nullity theorem, says that rank plus nullity equals
the number of columns. A nonzero determinant is exactly full rank with trivial
null space, so rank–nullity explains why a zero determinant forces a nonzero
vector into the kernel.

An explicit solution formula, Cramer’s rule, shows the determinant as an
algorithm. For a square system $Ax=b$ with $\det A\neq 0$, the $j$th unknown
is $\det(A_j)/\det(A)$, where $A_j$ is $A$ with column $j$ replaced by $b$ —
each unknown is a ratio of two determinants. Gabriel Cramer published the
rule in 1750 in an appendix to his treatise on algebraic curves; practical
solving uses elimination instead, because the formula costs far more work
than it saves once the system grows beyond a handful of unknowns.

**[105](#w105)**, LU decomposition, is how the determinant is computed.
Elimination gives a triangular matrix, and the determinant is the product of
the pivots with a sign for each row swap.

### The reflection

It is tempting to read the determinant as a measure of matrix size, as a
length measures a vector. It is not. Doubling one row doubles it; doubling all
$n$ rows multiplies it by $2^n$; and enormous entries can give determinant
zero. It measures one specific thing, the signed volume scale, and every other
use of it restates that measurement in the language of equations.
