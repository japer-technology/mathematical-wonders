---
id: '044'
slug: menelaus-theorem
title: Menelaus’ theorem
part:
  numeral: III
  slug: geometry-trigonometry
  title: Geometry & Trigonometry
discipline: geometry
themes:
  - geometry
  - trigonometry
expression:
  kind: math
  latex: '\frac{AF}{FB}\cdot\frac{BD}{DC}\cdot\frac{CE}{EA}=-1'
  source: product of directed side ratios = -1
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: A, B, C
    meaning: the vertices of the triangle
    status: unverified
  - symbol: D
    meaning: the point where the transversal meets the line BC
    status: unverified
  - symbol: E
    meaning: the point where the transversal meets the line CA
    status: unverified
  - symbol: F
    meaning: the point where the transversal meets the line AB
    status: unverified
  - symbol: h_A, h_B, h_C
    meaning: the perpendicular distances from the three vertices to the transversal
    status: unverified
connection: "three points on one line ↔ a product of directed side ratios"
payoff: "The distance-projection proof showing a straight line cannot cut all three sides internally, recorded in the minus sign"
connections:
  - '043'
  - '042'
  - '035'
sources: []
status: editorial-review
accessibility:
  spoken: Three points on the three sidelines of a triangle are collinear exactly when the product of their directed side ratios equals minus one.
  equations:
    - alt: Three halves times two times minus one third equals minus one, so the three crossings of the transversal lie on one straight line.
      note: the worked example
  status: auto
editorial:
  imported: false
  word_count: 1074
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
    - the relation between the planar and spherical forms in Menelaus's own text needs a source checked against the Greek or Arabic tradition
    - the computational statement about determinant tests is asserted in outline and needs a reference
    - claims c1 and c4 now rest on hartshorne2000 and menelaus1758; claims c2, c3 and c5 lack bibliography sources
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

Draw a line across a triangle. It can meet two sides from the inside, but it
cannot meet all three. To reach the third side it has to pass beyond a vertex,
and the meeting point falls on the extension. Menelaus’s theorem says that for
any line meeting the three sidelines, the product of three directed ratios is
exactly $-1$. The minus sign is not a technicality. It is the theorem stating
that a straight line cannot enter and leave a triangle through all three of its
sides, and the algebra carries that fact.

### The expression

This entry’s expression is a proposition rather than a formula: the source string
states in words that the product of directed side ratios is $-1$. It quantifies
over a triangle, a line meeting the three sidelines but no vertex, and the three
intersections. Each ratio is formed from the two pieces into which the
intersection divides a side, and the three are multiplied in the order that runs
around the triangle. It is a theorem, proved below.

Directed lengths carry the content. With ordinary positive lengths the statement
degrades to “the product of the absolute values is one”, which loses the
information about which crossings lie outside. If the line is parallel to one
side, the third point recedes to infinity, its ratio tends to $-1$, and the
limiting form still holds.

### The meaning

The three ratios are not independent. Choose the line’s crossings on two sides
and the third is forced, so a line through a triangle is pinned down by two
numbers rather than three. That is the same shortage of freedom that Ceva’s
theorem exploits for concurrence, with a sign reversed.

The sign is the topological half of the statement. A line that cuts through the
triangle has exactly one crossing on an extension; a line that misses the
triangle has all three there. In both cases the number of negative ratios is odd,
which is why the product is negative rather than positive, and why the theorem
distinguishes a line from the three points it happens to pass through.

### The symbols

The three corners of the triangle are $A$, $B$ and $C$. The transversal meets
$AB$ at $F$, $BC$ at $D$ and $CA$ at $E$; the order of the letters in each ratio
follows the side, not the alphabet. $AF$ means the directed length from $A$ to
$F$, with the convention that $AF/FB$ is negative when $F$ lies outside the
segment $AB$. The quantities $h_A$, $h_B$ and $h_C$ are
the perpendicular distances from the three vertices to the transversal, used in
the proof. The front-matter table lists each symbol with its status.

### The discovery

Menelaus of Alexandria, writing around the end of the first century, stated the
theorem for spherical triangles. That is the version astronomy needed: arcs on
the celestial sphere, four of them known and one wanted. The planar statement is
a special case, and in the ancient sources it appears as a lemma rather than as a
result of independent interest.

The theorem then had a long second life in the Islamic astronomical tradition,
where it was the standard instrument for computing one arc from others, before
the law of cosines displaced it. Its modern name is a later attribution, and the
route by which the planar case reached European geometry is not well documented
in the sources this entry can consult. The gaps record that.

### The insight

Project the three vertices onto the transversal. Let the perpendicular distances
be $h_A$, $h_B$ and $h_C$. Two right triangles share the angle at $F$, so
$AF/FB=h_A/h_B$; the same argument at $D$ gives $BD/DC=h_B/h_C$, and at $E$,
$CE/EA=h_C/h_A$. Each vertex contributes one distance to a numerator and one to a
denominator, so the three ratios telescope to one in absolute value.

The single idea, then, is that a ratio of lengths along a side is a ratio of
distances to the line. That converts a statement about three specific points into
a statement about three distances, and distances cancel because there are only
three of them. The sign is supplied separately, by counting how many crossings
lie outside their segments.

### The demonstration

The line $x+y=3$ crosses all three sidelines of the triangle with corners
$(0,0)$, $(5,0)$ and $(0,2)$. On $AB$ it meets at $F=(3,0)$, so $AF/FB=3/2$. On
$CA$ it meets at $E=(0,3)$, beyond $C$, so $CE/EA=-1/3$. On $BC$, parametrised as
$(5-5s,\ 2s)$, the equation gives $5-3s=3$, so $s=2/3$ and $D=(5/3,4/3)$, which
lies between $B$ and $C$; the directed ratio is $BD/DC=s/(1-s)=2$. The product is

$$
\frac{3}{2}\times2\times\left(-\frac{1}{3}\right)=-1,
$$

which is the theorem’s value.

The distance check reproduces the magnitudes. The line has normal length
$\sqrt{2}$, so $h_A=3/\sqrt{2}$, $h_B=2/\sqrt{2}$ and $h_C=1/\sqrt{2}$. The
ratios of distances are $3/2$, $2$ and $1/3$, whose product is $1$; the missing
minus sign is exactly the one contributed by $E$ lying beyond $C$.

Move the line and the ratios change, but not the product. That is the content of
the theorem: the product is an invariant of the configuration, and the position of
the line is encoded in the individual factors while the product stays fixed, so
one equation covers every transversal.

### The significance

In astronomy the spherical form was the working tool for roughly a millennium.
It returns one arc of a spherical triangle from four others, which is what
position finding on the celestial sphere requires, and the spherical law of
cosines can be derived from it. The planar law of cosines follows in the limit of
small triangles.

In geometry the theorem is the dual partner of Ceva’s. Ceva’s criterion governs
three lines through a point, Menelaus’s governs three points on a line, and the
two products differ only in sign. In computation the same condition reappears as
a determinant: three points are collinear exactly when a signed area vanishes,
which is how a program tests collinearity without computing any ratio at all.

### The connections

**[043](#w043)**, Ceva’s theorem, is the companion result: the same product with
$1$ in place of $-1$, three lines through a point instead of three points on a
line, and the two statements are dual in the projective sense. **[042](#w042)**,
the spherical law of cosines, descends from Menelaus’s spherical theorem, which
was the instrument astronomers used before the cosine rule existed.
**[035](#w035)**, the law of sines, gives the trigonometric form of the theorem,
in which the ratios of sides become ratios of sines of the angles at the vertices.

### The reflection

Menelaus’s theorem is usually taught as a test for collinearity. Its content is
stronger: a line is determined by where it crosses three sidelines, and those
three crossings cannot be chosen freely. The minus sign is the geometric residue
of that constraint, and it says what a drawing shows only after a second look: no
straight line cuts all three sides of a triangle from within.
