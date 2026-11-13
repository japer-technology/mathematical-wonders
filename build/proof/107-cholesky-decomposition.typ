// Pandoc template: markdown -> typst -> PDF.
// The paths are relative to the generated file in build/typst/, which is why
// the import climbs two directories to reach design/theme.typ.
#import "../../design/theme.typ": book

#book(
  (
    title: "256 Mathematical Wonders",
    subtitle: "Beautiful connections that reveal how mathematics, information and reality fit together",
    short-title: "256 Mathematical Wonders",
    author: "Eric Mourant +AI",
    edition: "First edition",
    year: "2026",
    rights: "All rights reserved.",
    isbn: "",
    publisher: "",
    language: "en",
    description: "A curated journey through 256 mathematical expressions, principles and constructions, tracing what they say, why they were discovered, and how they connect to one another.",
    paper: (width: 156mm, height: 234mm),
    margin: (
      inside: 22mm,
      outside: 18mm,
      top: 20mm,
      bottom: 22mm,
    ),
    font-size: 10pt,
    leading: 0.62em,
  ),
  [
= VII. Linear Algebra
<part-vii>
Linear algebra is the mathematics of vectors, transformations and dimensions. It is also the hidden machinery of modern science, engineering, statistics, graphics and machine learning.

== 107. Cholesky decomposition
<w107>
#figure($ A = L L^top $, alt: "The symmetric positive-definite matrix A equals L times L transpose, where L is lower triangular with a positive diagonal and is unique under that convention.", supplement: none)

=== The wonder
<the-wonder>
Elimination on a symmetric matrix spends roughly half its arithmetic recomputing numbers that the symmetry already fixes. Cholesky's method keeps only that half. In exchange it acquires a property that ordinary elimination lacks: the quantities it divides by, and the quantities it puts under a square root, are all positive when the matrix is positive definite, and the run fails at a specific entry when the matrix is not. The failure is information rather than a wrong answer returned quietly, so the factorisation is a decomposition and a test at once.

=== The expression
<the-expression>
For a real symmetric positive-definite matrix there is a lower triangular $L$ with positive diagonal entries for which $A = L L^top$, and $L$ is unique. Symmetric means $A^top = A$, and positive definite means $x^top A x > 0$ for every nonzero $x$. Requiring the diagonal to be positive is what removes the ambiguity; without it, each diagonal entry could be negated independently.

The condition can be tested before factorising. A symmetric matrix is positive definite exactly when all its eigenvalues are positive, and exactly when all its leading principal minors are positive. The second test is what elimination performs implicitly, since the leading minors are the products of the pivots.

A positive semidefinite matrix with a zero eigenvalue has no factor with a positive diagonal, because some pivot would be zero; an indefinite matrix has no real factor at all.

=== The meaning
<the-meaning>
Completing the square removes one cross term from a quadratic form; the Cholesky factor performs that removal for all variables at once. The identity $x^top A x = parallel L^top x parallel^2$ says that the change of variable $y = L^top x$ turns the form into a plain sum of squares. Unlike a rotation, the change respects an order: $y_1$ depends only on $x_1$, $y_2$ only on $x_1$ and $x_2$, and so on.

That order is why the factor matters in statistics. If $z$ has independent entries of unit variance and $x = L z$, the covariance of $x$ is $L L^top = A$. The factor manufactures correlated data from independent noise, and $l_(j j)^2$ is the variance of variable $j$ that remains once the first $j - 1$ variables are accounted for.

=== The symbols
<the-symbols>
$A$ is the symmetric positive-definite matrix of order $n$. $L$ is lower triangular, with $l_(j k) = 0$ when $j < k$ and $l_(j j) > 0$\; $L^top$ is its transpose. $x$ is any nonzero vector in the quadratic form, and $z$ is a vector of independent unit-variance entries in the statistical reading. The identity uses the ordinary Euclidean norm.

=== The discovery
<the-discovery>
André-Louis Cholesky was a French artillery officer and geodesist working on the least-squares adjustment of triangulation networks, where the normal equations are symmetric and positive definite by construction. He died in 1918 before the work appeared in print; the method was published in 1924, in a geodesy bulletin, through the efforts of a colleague. The attribution is a convenience rather than a verdict, since closely related elimination appears in earlier geodetic writing and the record of priority is not settled. This passage is #strong[unverified for publication].

The statisticians' name, the square-root method, describes the factor rather than its discoverer.

=== The insight
<the-insight>
Symmetric elimination never destroys the structure it starts with. Eliminating the first variable from a symmetric matrix subtracts a rank-one multiple of a vector from the trailing block; the result, called the Schur complement, is again symmetric and again positive definite. The reason is that the quadratic form restricted to the remaining coordinates is the original form minimised over the first coordinate. Induction follows: every pivot is positive, every square root is real, and the process terminates.

Positivity does more than make the algorithm legal. It removes the need for pivoting, because every entry of $L$ satisfies $l_(k j)^2 lt.eq a_(k k)$: the diagonal entry $a_(k k)$ is the sum of squares of row $k$ of $L$, so no entry of the factor exceeds the square root of the largest diagonal entry of $A$. Cholesky is backward stable as written, on any symmetric positive-definite matrix, in any variable order.

=== The demonstration
<the-demonstration>
Here is a three-by-three case:

#figure($ A = mat(delim: "(", 4, 2, 2; 2, 5, 1; 2, 1, 5) . $, alt: "A is the three by three symmetric matrix with rows four, two, two; two, five, one; and two, one, five.", supplement: none)

The first pivot is $a_11 = 4$, so $l_11 = 2$. Dividing the rest of the first column by it gives $l_21 = 1$ and $l_31 = 1$. The trailing block then loses $1$ from each diagonal entry and $1$ from its off-diagonal entry, leaving a two-by-two block with diagonal $4\,4$ and off-diagonal $0$. Hence $l_22 = 2$, $l_32 = 0$ and $l_33 = sqrt(4) = 2$, so

#figure($ L = mat(delim: "(", 2, 0, 0; 1, 2, 0; 1, 0, 2) . $, alt: "L is the three by three lower triangular matrix with rows two, zero, zero; one, two, zero; and one, zero, two.", supplement: none)

Multiplying out confirms the identity entry by entry: the diagonal of $L L^top$ is $4$, $1 + 4$ and $1 + 0 + 4$, while the off-diagonal entries are $2 dot.op 1 = 2$, $2 dot.op 1 = 2$ and $1 dot.op 1 + 2 dot.op 0 + 0 dot.op 2 = 1$. The determinant is a free check: $det A =\(2 dot.op 2 dot.op 2\)^2 = 64$.

A single vector tests the change of variable. With $x =\(1\,1\,1\)$, $L^top x =\(4\,2\,2\)$, whose squared length is $24$\; directly, $x^top A x = 4 + 5 + 5 + 2\(2 + 2 + 1\)= 24$.

The contrast is decisive. For the symmetric matrix with rows $\(1\,2\)$ and $\(2\,1\)$, the first pivot is $1$ and the second is $1 - 4 = - 3$. The algorithm stops there, and the eigenvalues $3$ and $- 1$ explain why: the matrix is indefinite, so no real triangular square root exists.

The same numbers read as statistics. If $z$ has independent unit-variance entries, then $x = L z$ writes each variable as a combination of common factors: $l_21 = 1$ is the covariance between the second variable and the first factor, and $l_22^2 = 4$ is the variance the second keeps once that factor is removed. The zero $l_32$ says the third variable does not use the second factor at all.

=== The significance
<the-significance>
Cholesky needs about $n^3\/3$ floating-point operations against $2 n^3\/3$ for LU, and half the storage, since only $L$ is formed and only the lower triangle of $A$ is read. It is also more accurate than forming the normal equations and inverting them.

Simulation is the second use. Drawing $z$ from independent standard normal entries and setting $x = L z$ produces a vector with covariance $A$ exactly, so one triangular solve turns white noise into a correlated field. Gaussian process regression, Kalman filtering and correlated scenario generation all rest on that step, and all need a positive-definite covariance, which the factorisation verifies as it goes.

=== The connections
<the-connections>
#strong[105] presents LU decomposition; on a symmetric positive-definite matrix the two coincide with $U = L^top$, and the work halves because the upper factor is never formed. #strong[104] gives Gram--Schmidt, and the two meet on the Gram matrix: if $A = Q R$ then $A^top A = R^top R$, so the $R$ of the QR factorisation is the Cholesky factor of $A^top A$, and its diagonal is the sequence of Cholesky pivots. #strong[103] states the spectral theorem, which factorises the same matrix as $Q Lambda Q^top$\; the spectral form diagonalises, the Cholesky form keeps the variable order, and both exist because the eigenvalues are positive.

=== The reflection
<the-reflection>
Calling $L$ a square root of $A$ is accurate and slightly misleading. Square roots exist for many matrices with no Cholesky factor, and they are rarely unique. What the triangular form adds is a direction of causation: the first coordinate is fixed before the second, the second before the third, and each diagonal entry measures the variance that survives that ordering.

],
)
