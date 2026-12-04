---
id: '024'
slug: catalan-numbers
title: Catalan numbers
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
  latex: C_{n} = (1/(n+1)) C(2n,n)
  source: Cₙ = (1/(n+1)) C(2n,n)
  confidence: high
  notes: []
symbols:
  - symbol: C_n
    meaning: the nth Catalan number, with C_0 equal to 1
    status: unverified
  - symbol: n
    meaning: a non-negative integer indexing the sequence
    status: unverified
  - symbol: C(2n,n)
    meaning: the binomial coefficient 2n choose n, the count of n-element subsets of a 2n-element set
    status: unverified
  - symbol: C(x)
    meaning: the generating function of the sequence, used in the insight and the demonstration
    status: unverified
connection: a polygon’s triangulations ↔ a single sequence of counts
payoff: "The binary split into left and right parts that one recurrence explains across bracketing, tree and path problems"
connections:
  - '012'
  - '021'
  - '022'
sources: []
status: editorial-review
accessibility:
  spoken: The nth Catalan number equals the number of ways to choose n objects from two n objects, divided by n plus one.
  equations:
  - alt: C sub n equals the sum from i equals zero to n minus one of C sub i times C sub n minus one minus i.
    note: the first-return recurrence
  - alt: C of six choose three minus C of six choose two equals twenty minus fifteen, which equals five, and also equals one quarter of C of six choose three.
    note: the reflection count at n equals three
  equations:
    - alt: "The Catalan recurrence: C sub n equals the sum from i equals zero to n minus one of C sub i times C sub n minus one minus i."
    - alt: "The worked check: C of six choose three minus C of six choose two equals twenty minus fifteen, which is five, equal to one quarter of C of six choose three."
  status: auto
editorial:
  imported: false
  word_count: 1058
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
  - verified 2026-11-27; Euler's 1751 letter to Goldbach, Segner 1758 (Novi Comment. 7, 203-210) and Catalan 1838 (J. Math. Pures Appl. 3, 508-516); all demonstration arithmetic recomputed and correct
  - the Euler-Goldbach letter is now recorded in the bibliography as euler1751goldbach; the record basis stays unverified pending a page-level check
  - the generating-function solution of the Catalan recurrence is quoted without its full derivation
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

A convex hexagon can be cut into four triangles by three diagonals that do not
cross, and there are fourteen ways to do it. The same fourteen appears when
four pairs of brackets are balanced, and again when a route crosses a
four-by-four grid without rising above its diagonal. The sequence 1, 1, 2, 5,
14, 42, 132 counts all three at once.

What makes the sequence worth attention is not the number of its appearances
but the reason for them. One object splits the remainder into a left part and
a right part, and each part is an instance of the same kind of object. A
counting problem with that recursive skeleton is forced to produce these
numbers, whatever its subject matter.

### The expression

$C_n=(1/(n+1))C(2n,n)$ is a closed form: it gives the nth term directly,
without computing the earlier ones. The right-hand side uses $C(2n,n)$ for the
binomial coefficient, the number of ways to choose $n$ objects from $2n$. The
left-hand side uses $C_n$ for the Catalan number. The same letter therefore
denotes two different functions in one line, a defect of the notation
inherited from the source.

The formula holds for $n\ge 0$ with the convention $C_0=1$, and the division
by $n+1$ leaves a whole number. That it does is a theorem rather than a
definition, and the demonstration shows where the divisibility comes from.

### The meaning

Take all routes from $(0,0)$ to $(n,n)$ on a square grid, moving only right
and up. There are $C(2n,n)$ of them, one for each arrangement of $n$ rights
among $2n$ steps. Impose a rule: the route may never rise above the diagonal.
The Catalan number counts the routes that obey it, so the formula says that
exactly one route in $n+1$ survives.

That fraction is independent of $n$, which is the surprising part. A rule that
looks local, since whether the next step is allowed depends on how far the
route has climbed, cuts the population by a fixed proportion. The proportion
is not estimated; it is obtained by pairing each bad route with a route of a
different shape.

### The symbols

$n$ is a non-negative integer, the index of the sequence; the nth Catalan
number is $C_n$, and the sequence begins $C_0=1$. The expression $C(2n,n)$ is
the binomial coefficient $(2n)!/(n!\,n!)$, the number of $n$-element subsets
of a $2n$-element set, equivalently the number of lattice routes with $n$
steps of each kind.

The denominator $n+1$ records the ratio by which the diagonal constraint
reduces the count; it is not a normalising constant chosen for convenience. The
body also uses $C(x)$ for the generating function, and the distinction between
$C_n$, $C(2n,n)$ and $C(x)$ is carried by the argument rather than the letter.

### The discovery

Three names attach to the sequence and none of them to the formula in its
displayed form. Leonhard Euler posed the problem of counting triangulations of
a convex polygon; Johann Andreas Segner answered it with a recurrence in the
1750s; Eugène Charles Catalan took the sequence up in 1838, and his name
stayed. The naming records the point at which the sequence became an object of
study, not the point at which it was first seen.

A sequence that answers several counting problems is found several times, once
per problem, and the eponym settles on whichever appearance the
nineteenth-century literature made canonical. The closed form is not the shape
in which the problem was first solved; the recurrence came first.

### The insight

The reason one sequence serves so many structures is a decomposition every
Catalan object admits. Take a balanced string of $n$ pairs of brackets. Its
first symbol is an opening bracket with a unique partner. The material between
the pair is itself a balanced string, and so is the material after it; if the
inner string has $i$ pairs, the outer material has $n-1-i$. Hence

$$
C_n=\sum_{i=0}^{n-1}C_iC_{n-1-i}.
$$

Triangulations decompose the same way, at the triangle sitting on a fixed
edge; lattice paths at their first return to the diagonal; binary trees at the
root. The decomposition is not an analogy between the structures but a shared
grammar, and any structure with that grammar is counted by the same sequence.
The closed form comes separately, from solving $C(x)=1+xC(x)^2$, whose
solution is $(1-\sqrt{1-4x})/(2x)$.

### The demonstration

The formula can be tested at $n=3$, the smallest case where the arithmetic is
not trivial. All routes from $(0,0)$ to $(3,3)$ number $C(6,3)=20$. A route is
bad if it touches the line one step above the diagonal. Reflect the part of a
bad route after its first touch in that line: the endpoint $(3,3)$ becomes
$(2,4)$, and the reflected path is a route from $(0,0)$ to $(2,4)$, of which
there are $C(6,2)=15$. The correspondence is a bijection, so the good routes
number $20-15=5$.

$$
C(6,3)-C(6,2)=20-15=5=\frac{1}{4}C(6,3).
$$

At $n=4$ the formula gives $C(8,4)/5=70/5=14$. The recurrence gives
$C_0C_3+C_1C_2+C_2C_1+C_3C_0=5+2+2+5=14$, and the hexagon has fourteen
triangulations, so the three counts agree.

The example does not by itself show that the division is always exact; the
reflection argument does. It defines a bijection for every $n$, so
$C(2n,n)-C(2n,n-1)$ counts the good routes, and the remaining step is the
ratio $C(2n,n-1)/C(2n,n)=n/(n+1)$, which follows from the factorials in one
line.

### The significance

Two consequences follow. The Catalan numbers grow like
$4^n/(n^{3/2}\sqrt{\pi})$, so the number of triangulations of a polygon grows
exponentially in its side count with a polynomial correction. And structures
defined by a binary recursive decomposition are counted by these numbers
whatever the objects are, so one computation answers questions in parsing, in
tree shape and in the combinatorics of non-crossing partitions.

In computer science the number of shapes of a binary tree with $n$ internal
nodes is $C_n$, which is why the number of distinct expression trees over a
binary operator grows at that rate. In algebra, the associahedron is a
polytope whose vertices are the triangulations of a polygon.

### The connections

**[021](#w021)** is the general theory of the recurrence: the relation
$C_n=\sum C_iC_{n-1-i}$ is a convolution recurrence, and its solution by
generating functions is what that entry describes. **[022](#w022)** turns the
recurrence into the quadratic equation $C(x)=1+xC(x)^2$ and reads the closed
form off the solution. **[012](#w012)** contains the central binomial
coefficients $C(2n,n)$ that appear in the formula, and the Catalan number is
the difference between two neighbouring entries of a single row of that
triangle.

### The reflection

The Catalan numbers are not evidence that unrelated problems secretly
coincide. They are evidence that a particular recursive form is common, and
that counting depends on form rather than on subject matter. Two structures
share a count when they share a decomposition, and the way to prove that they
do is to exhibit the bijection, not to observe that the first few terms agree.
