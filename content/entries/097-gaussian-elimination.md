---
id: 097
slug: gaussian-elimination
title: Gaussian elimination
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
  latex: 'U=E_k\cdots E_1 A\quad(U\ \text{upper triangular})'
  source: row operations ⇒ echelon form
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: A
    meaning: the coefficient matrix of a linear system, with m rows and n columns
    status: unverified
  - symbol: a_{ij}
    meaning: the entry in row i and column j of A
    status: unverified
  - symbol: m, n
    meaning: the number of equations and the number of unknowns
    status: unverified
  - symbol: U
    meaning: the row echelon form reached at the end of the reduction
    status: unverified
  - symbol: E_k
    meaning: the elementary matrix that performs the k-th row operation
    status: unverified
  - symbol: b
    meaning: the column vector of constants on the right-hand side
    status: unverified
  - symbol: x
    meaning: the column vector of unknowns
    status: unverified
connection: "simultaneous constraints ↔ a staircase read from the bottom up"
connections:
  - '099'
  - '100'
  - '105'
sources: []
status: draft
accessibility:
  spoken: Any system of linear equations can be reduced, by adding multiples of one equation to another, to a staircase form that is then solved from the bottom upwards.
  equations:
    - alt: The coefficient matrix has rows one, two, one; two, five, three; one, four, six, and the right-hand side is four, ten, eleven.
      note: the worked system in matrix form
    - alt: After elimination the coefficient matrix is upper triangular with rows one, two, one; zero, one, one; zero, zero, three, and the transformed right-hand side is four, two, three.
      note: the echelon form of the worked system
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - the dating and content of the fang cheng chapter need checking against a scholarly edition of the Nine Chapters
    - the naming history of Gaussian and Gauss–Jordan elimination awaits a check against the recorded works before it can be treated as settled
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

Three equations in three unknowns can be solved by adding one equation to
another until a variable disappears. That is a schoolroom trick, and it is
easy to miss what it guarantees. The same few moves, applied in a fixed order,
will reduce any finite linear system to a staircase: a last line containing
one unknown, the line above containing two, and so upward. Nothing in the
coefficients can prevent this, provided the moves include exchanging two
equations when the natural pivot vanishes.

The guarantee, not the speed, is the wonder. A procedure that always
terminates on a problem whose answer nobody can guess differs in kind from a
formula that works when the numbers are friendly, and its failures are
informative.

### The expression

The claim is a proposition about matrices, not an equation. For any matrix $A$
with entries in a field, and any right-hand side $b$, finitely many elementary
row operations produce a matrix in row echelon form. Three operations are
allowed: exchange two rows, scale a row, and add a multiple of one row to
another. Each is reversible, so the solution set is unchanged at every step.

A matrix is in row echelon form when each nonzero row begins with a pivot
placed strictly right of the pivot above, and every all-zero row sits at the
bottom. The entries must lie in a field, since clearing a column divides by
the pivot. A zero pivot is handled by exchanging rows; a column that is zero
below the pivot line is skipped. The process stops because the pivot position
moves strictly rightwards and a finite matrix has finitely many columns.

### The meaning

A row of the augmented matrix is one constraint. Elimination does not solve a
constraint; it replaces it with another that the same unknowns must satisfy,
chosen so that one unknown drops out. The solution set is fixed in advance,
and the algorithm changes only the language used to describe it.
Geometrically, three equations describe three planes, and elimination tilts
them without moving their common intersection.

Each row of the staircase then fixes one new unknown, and back substitution
reads them in the only order that works. A column without a pivot marks an
unknown that nothing pins down, so the general solution carries a parameter
for it.

### The symbols

$A$ is the coefficient matrix, $m$ rows for equations and $n$ columns for
unknowns; $a_{ij}$ is the entry in row $i$ and column $j$, with indices from
$1$. The vector $b$ holds the constants, $x$ collects the unknowns, and the
system is written $Ax=b$. The augmented matrix sets $A$ and $b$ side by side,
and every row operation touches both.

$U$ is the final echelon form and $E_k$ the elementary matrix performing the
$k$-th operation, so the reduction reads $E_s\cdots E_1A=U$. A pivot is the
first nonzero entry of a nonzero row.

### The discovery

The procedure is older than its name. The fang cheng chapter of the Chinese
Nine Chapters on the Mathematical Art sets out elimination on counting-rod
arrays, with rules for subtracting columns whose entries carry opposite signs;
the compilation is usually placed around the first century, though the dating
is unsettled.

Carl Friedrich Gauss used the same reduction in his 1809 treatise on celestial
motion, fitting orbits by least squares, and later writers attached his name
to it. The label records a famous user rather than an inventor.

The modern subject begins with rounding. In the 1960s J. H. Wilkinson showed
that the computed answer is the exact answer to a slightly perturbed problem,
a property called backward stability, which is why the method is trusted where
no exact solution can be written down. These historical claims still need
bibliographic support.

### The insight

The mechanism is a monotone advance. Each step selects a column, clears the
entries below the pivot, and abandons that column for good. Row and column
indices both increase, so no step undoes an earlier one and the process cannot
cycle. Termination is forced by the shape of the array, not by luck with the
numbers.

When the advance stalls, the stall is information. A column with no nonzero
entry below the pivot line cannot receive a pivot by any exchange, so the
algorithm moves on, and the corresponding unknown is free. The number of
pivots is the rank, and every legal sequence produces that same number, though
the intermediate arrays differ. The staircase is a property of the matrix, not
of the route through it.

### The demonstration

Take the system $x+2y+z=4$, $2x+5y+3z=10$ and $x+4y+6z=11$, with

$$
A=\begin{pmatrix}1&2&1\\2&5&3\\1&4&6\end{pmatrix},\qquad b=\begin{pmatrix}4\\10\\11\end{pmatrix}.
$$

Subtracting twice the first row from the second turns the second row into
$(0,1,1)$ and its right-hand side into $2$; subtracting the first row from the
third gives $(0,2,5)$ and $7$. Subtracting twice the new second row from the
third leaves

$$
U=\begin{pmatrix}1&2&1\\0&1&1\\0&0&3\end{pmatrix},\qquad c=\begin{pmatrix}4\\2\\3\end{pmatrix}.
$$

The pivots are $1$, $1$ and $3$. From the bottom, $3z=3$ gives $z=1$; then
$y+z=2$ gives $y=1$; then $x+2y+z=4$ gives $x=1$. Substitution checks the
answer: $1+2+1=4$, $2+5+3=10$, $1+4+6=11$.

The multipliers were $2$, $1$ and $2$, and the pivots multiply to $3$, the
determinant of $A$: a theorem in disguise, taken up under **[100](#w100)**.

Two cases test it. No row of $U$ is zero, so there is exactly one solution. A
final row of $0=5$ would leave no solution, since no values of the unknowns
make it true. A final row of $0=0$ carries no information: $z$ is free, and
the solutions form a line.

### The significance

The reduction is the inner loop of computational science. Structural analysis
of a bridge frame, circuit simulation and least-squares fitting all end in a
linear system solved by an organised version of this staircase. Its cost is
known in advance, $n^3/3$ operations for an $n\times n$ matrix, which is why
problems with millions of unknowns are planned around it.

The pivot count is the rank, the product of the pivots is the determinant up
to sign, and solving with each unit vector on the right produces the inverse.
Elimination therefore reports whether a system has one solution, none or
infinitely many.

### The connections

**[099](#w099)** turns the pivot count into a theorem: pivots give the rank,
pivot-free columns give the nullity, and the two add to the number of columns.

**[100](#w100)** defines the determinant, which elimination computes as the
product of the pivots, with a sign change for each exchange.

**[105](#w105)** keeps the multipliers instead of discarding them, collecting
them into a unit lower triangular matrix so that $A=LU$.

### The reflection

Elimination is usually taught as a way to find $x$. Its more durable product
is a normal form: every matrix can be carried to a staircase whose shape is
fixed by the matrix rather than by the order of the steps. That invariant, the
rank, is what the rest of the subject keeps returning to.