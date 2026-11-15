---
id: '013'
slug: pascal-triangle
title: Pascal’s triangle
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - numbers
  - proof
  - infinity
expression:
  kind: math
  latex: C(n,k)=C(n-1,k-1)+C(n-1,k)
  source: C(n,k)=C(n-1,k-1)+C(n-1,k)
  confidence: high
  notes: []
symbols:
  - symbol: n
    meaning: the row index, counted from 0, so that row n has n+1 entries
    status: unverified
  - symbol: k
    meaning: the position in the row, from 0 to n, and the number of elements chosen
    status: unverified
  - symbol: C(n,k)
    meaning: the entry in row n at position k, the binomial coefficient n!/(k!(n−k)!)
    status: unverified
  - symbol: C(n−1,k−1), C(n−1,k)
    meaning: the two adjacent entries in the row above, whose sum gives C(n,k)
    status: unverified
  - symbol: C(n,0), C(n,n)
    meaning: the boundary values along the edges, both equal to 1
    status: unverified
connection: "an addition rule ↔ a table of binomial coefficients"
connections:
  - '012'
  - '002'
  - '024'
sources: []
status: draft
accessibility:
  spoken: C of n and k equals C of n minus one and k minus one, plus C of n minus one and k, for every n at least one and every k between one and n minus one.
  equations:
    - alt: C of n and k equals n minus one factorial divided by k minus one factorial times n minus k factorial, plus n minus one factorial divided by k factorial times n minus k minus one factorial, which equals n factorial divided by k factorial times n minus k factorial.
      note: the induction step proving the factorial formula
    - alt: The sum of C of i and three, for i from three to six, equals one plus four plus ten plus twenty, which equals thirty-five, and that is C of seven and four.
      note: the hockey-stick identity checked on rows 3 to 6
  status: auto
editorial:
  imported: false
  word_count: 1117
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
    - the priority relations among the Chinese, Persian and Arabic sources await a check against the sources the entry names
    - the induction step and the row-sum argument need independent mathematical review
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

The triangle is usually drawn as a pyramid, but its rule is local: each entry
is the sum of the two entries above it, with ones along the edges. From that
rule alone come the binomial coefficients, the row sums and a family of
identities that look unrelated until each is read as a count. The interesting
question is not what the triangle contains but why one addition rule can encode
so much. The answer is that the rule is a decomposition: every object counted
by an entry splits into two cases, and the two cases are counted by the entries
above.

### The expression

The display is a recurrence, not an identity between two closed expressions.
It defines $C(n,k)$ for $1\le k\le n-1$ from the two entries in the row above,
and it needs boundary values to start: $C(n,0)=C(n,n)=1$ for every $n\ge0$.
With those values the rule generates the whole array, row by row, and the array
is unique because each new entry is determined by earlier ones. Read as a
statement about binomial coefficients already defined by factorials, it is a
theorem; read as a construction, it is a definition. The two readings agree
because the boundary values and the recurrence pin down the same table.

### The meaning

Each entry records a number of selections. The two entries above it correspond
to a split of those selections into two classes: those that include a
particular element and those that do not. Adding them is not an algebraic trick
but a partition of a set into two disjoint parts. That is what makes the
triangle a tool rather than a decoration: it is a picture of a two-case
argument, repeated at every scale. A row is the record of that argument for
sets of a fixed size, and the symmetry of a row records that choosing $k$
elements is the same as choosing which $n-k$ to leave out.

### The symbols

$n$ is the row index, counted from $0$ in this entry, so row $n$ has $n+1$
entries. $k$ is the position in the row, from $0$ to $n$, and also the number
of elements chosen. $C(n,k)$ is the entry, the binomial coefficient equal to
$n!/(k!(n-k)!)$; the source string uses this notation rather than the two-line
bracket. The right-hand side uses the row above, so the equation is meaningful
only for $n\ge1$ and $1\le k\le n-1$; at the edges the boundary values
$C(n,0)=C(n,n)=1$ apply instead. Some accounts number rows from $1$, which
shifts every index by one; the values are the same.

### The discovery

Rows of the triangle appear in Chinese, Persian and Indian sources centuries
before Pascal. The Chinese tradition attributes the earliest surviving account
to Jia Xian in the eleventh century, known through Yang Hui’s treatise of the
thirteenth, and Omar Khayyam wrote of the array in Persia in the same period.
Al-Karaji described the addition rule in Baghdad. Pascal’s contribution was a
systematic treatise, written in 1654 and published posthumously, which used the
triangle to organise problems in probability and to run inductive arguments.
The name “Pascal’s triangle” is a later convention. The priority claims among
the earlier sources are contested in detail, and the dating here awaits a check against the sources the entry names before it can be treated as settled.

### The insight

The rule is the two-case split applied to subsets. A $k$-element subset of
$\{1,\dots,n\}$ either contains $n$ or does not. If it does, the remaining
$k-1$ elements form a subset of $\{1,\dots,n-1\}$; if it does not, the whole
subset is a $k$-element subset of $\{1,\dots,n-1\}$. The two classes are
disjoint and exhaustive, so their sizes add. Every identity the triangle
satisfies can be traced to a choice of how to split a class of objects. The
hockey-stick identity, for instance, splits $(k+1)$-element subsets of
$\{1,\dots,m+1\}$ according to their largest element, and the sum falls out.

### The demonstration

Build the first rows. Row $0$ is $1$; row $1$ is $1,1$; row $2$ is $1,2,1$;
and the rule continues to give row $6$ as $1,6,15,20,15,6,1$. Check one
interior entry: $C(6,3)=C(5,2)+C(5,3)=10+10=20$. The edges are $1$ because
there is exactly one empty subset and one full subset in every row.

The factorial formula follows from the recurrence by induction. Assume
$C(n-1,j)=(n-1)!/(j!(n-1-j)!)$ for every $j$. Then

$$
C(n,k)=\frac{(n-1)!}{(k-1)!(n-k)!}+\frac{(n-1)!}{k!(n-k-1)!}
=\frac{(n-1)!\bigl((n-k)+k\bigr)}{k!(n-k)!}=\frac{n!}{k!(n-k)!},
$$

because multiplying the first fraction by $k/k$ and the second by
$(n-k)/(n-k)$ puts both over the common denominator $k!(n-k)!$. The base case
$n=0$ is $C(0,0)=1=0!/(0!0!)$. That proves the formula for every entry of the
triangle, not only the ones checked by hand.

Row sums follow the same way. Each entry of row $n-1$ contributes to two
entries of row $n$, so the sum doubles at every step, from $1$ at row $0$ to
$2^{n}$ at row $n$; row $6$ sums to $64$. The hockey-stick identity can be
checked on the same rows:

$$
\sum_{i=3}^{6}C(i,3)=1+4+10+20=35=C(7,4).
$$

The displayed identity is the case $k=3$, $m=6$: subsets of $\{1,\dots,7\}$ of
size $4$, grouped by their largest element. If the largest element is $i+1$,
the other three are chosen from $\{1,\dots,i\}$, which gives $C(i,3)$; summing
over $i=3,\dots,6$ counts every such subset once.

### The significance

The recurrence turns a counting problem into a table lookup, and the table is
built with additions only. That matters when the numbers are large: an
algorithm that fills the first $n$ rows uses no factorials and no division, and
its entries are exact integers at every step. The same rule also generates
structure that is not numerical. Colour an entry black when it is odd and white
when it is even, and the triangle shows a jagged approximation to a fractal.
Row $6$ has four odd entries, row $7$ has eight, and in general row $n$ has
$2^{s}$ odd entries, where $s$ is the number of ones in the binary expansion
of $n$.

### The connections

**[012](#w012)** states the binomial theorem, whose coefficients are exactly
this triangle’s rows; the addition rule here is that theorem read row by row.
**[002](#w002)** is mathematical induction, which supplies the proof method
used above: the recurrence is the induction step and the boundary values are
the base case. **[024](#w024)** counts Catalan numbers, and the Catalan number
of index $n$ is $C(2n,n)-C(2n,n+1)$, a difference of two adjacent entries in
row $2n$; for $n=3$ that is $20-15=5$.

### The reflection

The triangle is not evidence that simple rules always generate complexity. It
is a case where the rule and the objects being counted have the same shape: an
addition of two disjoint classes. When a recurrence lacks that interpretation,
it still generates numbers, but its identities have to be proved some other
way, and the picture stops being an explanation.
