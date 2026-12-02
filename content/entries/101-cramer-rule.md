---
id: '101'
slug: cramer-rule
title: Cramer’s rule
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
  latex: x_{i} = \det A_{i} / \det A
  source: xᵢ = det Aᵢ / det A
  confidence: high
  notes: []
symbols:
  - symbol: A
    meaning: the n by n matrix of coefficients in the system
    status: unverified
  - symbol: b
    meaning: the column of right-hand sides, with n entries
    status: unverified
  - symbol: x
    meaning: the column of n unknowns solving the system
    status: unverified
  - symbol: A_i
    meaning: the matrix A with its i-th column replaced by b
    status: unverified
  - symbol: det
    meaning: the determinant, a scalar attached to each square matrix
    status: unverified
  - symbol: n
    meaning: the number of equations and of unknowns
    status: unverified
  - symbol: i
    meaning: a column index running from 1 to n
    status: unverified
  - symbol: a_1, a_2, ..., a_n
    meaning: the columns of A, taken in order, each a column vector
    status: unverified
connection: "each unknown of a linear system ↔ a ratio of two signed volumes"
payoff: "The answer written down first, with no intermediate variables and no decisions about rows"
connections:
- '100'
- '105'
- '108'
sources: []
status: editorial-review
accessibility:
  spoken: x sub i equals the determinant of A sub i divided by the determinant of A, where A sub i is the coefficient matrix with its i-th column replaced by the right-hand side.
  equations:
    - alt: The right-hand side b equals x one times the first column of A, plus x two times the second column, and so on up to x n times the last column.
      note: writing the right-hand side in the columns of A
    - alt: The three by three coefficient matrix has rows two, one, zero; one, three, one; zero, one, two, and the right-hand side is the column one, two, three.
      note: the three by three worked example
  status: auto
editorial:
  imported: false
  word_count: 1134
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
  - the sentence claiming the general statement waited for nineteenth-century determinants conflicts with Kosinski 2001 and needs the author’s decision
  - the finite-field remark in the significance section needs a review by an algebraist
  - claims c2 to c5 await recorded sources; hornjohnson2013 and trefethen1997 are now recorded in the bibliography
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

Gaussian elimination solves a linear system by stages: subtract, substitute,
repeat, until the answer appears at the end of a chain of choices. Cramer’s
rule writes the answer down first. Each unknown is a quotient of two
determinants, with no intermediate variables and no decisions about which row
to use. The formula is a poor way to compute anything large, and a very good
way to see what a solution is: a ratio of volumes, and a rational function of
the data.

### The expression

Cramer’s rule is a proposition about square systems, not a definition. Let $A$
be an $n\times n$ matrix with $\det A\neq0$, let $b$ be a column of $n$
numbers, and let $A_i$ be the matrix obtained from $A$ by replacing column $i$
with $b$. Then the system $Ax=b$ has exactly one solution, and its $i$-th
entry is $\det A_i/\det A$.

The condition is $\det A\neq0$, equivalently that the columns of $A$ are
linearly independent. When it fails the quotient is undefined, and the system
has either no solution or infinitely many. The rule does not distinguish those
two cases, and does not pretend to.

### The meaning

In the plane the rule has an immediate picture. Solving $Ax=b$ means writing
$b$ in the basis formed by the two columns. Both determinants, $\det A_1$ and
$\det A$, measure parallelograms on the same base $a_2$: one on $b$ and $a_2$,
one on $a_1$ and $a_2$. The quotient is therefore a ratio of heights, the
signed distance of $b$ from the line through $a_2$ divided by that of $a_1$.
That ratio is exactly the coordinate of $b$ along $a_1$ in the frame formed by
the two columns.

In higher dimensions the same reading survives. Each quotient compares the
volume of a parallelepiped with one edge replaced by $b$ to the volume of the
original. The rule turns a coordinate into a fraction of the total volume.

### The symbols

$A$ is the $n\times n$ matrix of coefficients, $b$ the column of right-hand
sides, and $x$ the column of unknowns. $A_i$ is the modified matrix, of the
same size as $A$, with column $i$ replaced by $b$. The index $i$ runs from $1$
to $n$, and $x_i$ is the $i$-th entry of $x$.

$\det$ is the determinant, a scalar for each square matrix. The quotient
$\det A_i/\det A$ lies in the same field as the entries, which may be the
rationals, the reals, the complex numbers, or a finite field.

### The discovery

The rule is named after Gabriel Cramer, who published it in 1750 in a treatise
on algebraic curves, where the problem was to pass a curve through prescribed
points. Priority is not clean. Colin Maclaurin’s Treatise of Algebra,
published in 1748, contains the rule for two and three unknowns, and the
general statement is in Cramer’s own appendix, which defines the general
determinant and states the rule for any number of unknowns (Kosinski 2001).

What the rule did for the subject is easier to defend than the priority.
Writing the solution as a ratio of determinants made those determinants worth
studying in their own right, and the expansion of $\det A_i$ along its
replaced column is the first systematic use of cofactors. These attributions
were checked against the recorded works on 2026-11-27.

### The insight

The mechanism is one line of linear algebra. Suppose $Ax=b$ with
$\det A\neq0$, and write $b$ in terms of the columns of $A$:

$$
b=x_1a_1+x_2a_2+\cdots+x_na_n.
$$

Replace column $i$ of $A$ by this expression. The determinant is linear in
that column, so $\det A_i$ becomes a sum of $n$ determinants. In every term
except the $i$-th, two columns coincide and the determinant vanishes. What
remains is $x_i\det A$, and dividing gives the rule.

That is the whole proof, and it explains the shape of the formula as well as
its condition. No elimination, no pivots. The rule is multilinearity applied
to the one column that changes.

The matrix form is the adjugate. Since $A^{-1}=\operatorname{adj}(A)/\det A$,
the solution is $x=\operatorname{adj}(A)b/\det A$, and the $i$-th entry of
$\operatorname{adj}(A)b$ is exactly the cofactor expansion of $\det A_i$ along
column $i$. Cramer’s rule is the inverse formula read one coordinate at a
time.

### The demonstration

The two by two case is $3x+y=5$ with $2x+4y=6$. The coefficient determinant is
$3\cdot4-1\cdot2=10$. Replacing the first column by $(5,6)$ gives
$5\cdot4-1\cdot6=14$, so $x=14/10=7/5$. Replacing the second gives
$3\cdot6-5\cdot2=8$, so $y=8/10=4/5$. Substitution confirms both:
$3(7/5)+4/5=25/5=5$ and $2(7/5)+4(4/5)=30/5=6$. The quotient also has the
geometric reading promised above: $14/10$ is the ratio of the heights of
$(5,6)$ and $(3,2)$ above the line spanned by $(1,4)$.

For a three by three case, let

$$
A=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix},
\qquad b=\begin{pmatrix}1\\2\\3\end{pmatrix}.
$$

Expanding $\det A$ along the first row gives $2(6-1)-1(2-0)=8$. The three
replaced matrices have determinants $4$, $0$ and $12$, so $x=4/8=1/2$, $y=0$,
$z=12/8=3/2$. Checking the second equation: $1/2+0+3/2=2$, as required. Every
answer is a ratio of integers, and no fraction appears until the final
division.

The arithmetic also shows the cost. This system needed four determinants of
size three. For $n=20$ the rule demands twenty-one determinants of size
twenty, which by the permutation definition is about $5\times10^{19}$
multiplications, against roughly $3\times10^{3}$ for elimination. The formula
is exact and, at that size, useless.

### The significance

The rule earns its place as a formula rather than an algorithm. It exhibits
each unknown as a rational function of the entries with the single denominator
$\det A$, so the dependence on the data is visible without solving anything:
the solution varies continuously with the coefficients, and when the entries
and the right-hand side are integers with $\det A=\pm1$, the solution is
integral.

Because the derivation uses nothing but a field, the same quotients solve a
square system modulo a prime, provided the determinant is not zero there.
Numerically, though, the rule is the wrong instrument: the determinant of a
large, well-conditioned matrix can be tiny, so the quotient is formed from two
small numbers and cancels badly, while elimination costs $n^3/3$ operations
and keeps the error under control.

### The connections

**[100](#w100)** defines the determinant; Cramer’s rule is that function’s
multilinearity applied to a single column, written out as a quotient.

**[105](#w105)** is the method that replaced it. Elimination factors $A$ into
triangular matrices and solves by substitution in $O(n^3)$ operations rather
than in the factorial time the determinants cost.

**[108](#w108)** explains why the rule is numerically fragile. The singular
values measure distance from singularity, and the determinant does not:
singular values $10^{-3}$ and $10^{3}$ give determinant $1$ and a badly
conditioned system.

### The reflection

Cramer’s rule is worth keeping because it answers a different question from
elimination. Elimination finds the numbers; the rule says what the numbers
are, as ratios of volumes and as rational functions of the coefficients. Its
denominator is the single quantity that decides whether the question has an
answer at all.
