---
id: '043'
slug: ceva-theorem
title: Ceva’s theorem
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
  latex: (AF/FB)(BD/DC)(CE/EA)=1
  source: (AF/FB)(BD/DC)(CE/EA)=1
  confidence: medium
  notes:
    - 'left in math mode as variables: AF, BD, CE, DC, EA, FB'
symbols:
  - symbol: A, B, C
    meaning: the vertices of the triangle
    status: unverified
  - symbol: D
    meaning: the point where the cevian from A meets the line BC
    status: unverified
  - symbol: E
    meaning: the point where the cevian from B meets the line CA
    status: unverified
  - symbol: F
    meaning: the point where the cevian from C meets the line AB
    status: unverified
  - symbol: AF, FB
    meaning: directed lengths along the side AB, from A to F and from F to B
    status: unverified
  - symbol: α, β, γ
    meaning: masses placed at A, B and C whose balance points give the three ratios
    status: unverified
connection: "three lines through a point ↔ one product of side ratios"
payoff: "The mass-point balance that unifies medians, altitudes and bisectors as cases of one product condition"
connections:
  - '044'
  - '047'
  - '035'
sources: []
status: editorial-review
accessibility:
  spoken: The ratios AF over FB, BD over DC and CE over EA multiply to one exactly when the three lines from the vertices meet at a single point.
  equations:
    - alt: Three fifths times four thirds times five quarters equals one, so the three cevians through the point one comma one are concurrent.
      note: the worked example
  status: auto
editorial:
  imported: false
  word_count: 1130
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
    - the Andalusian precedent is verified against Hogendijk 1995 (key hogendijk1995, added 2026-11-27); the Istikmal survives in fragments and a direct inspection of the manuscript text is still wanted
    - the claim that the trigonometric form appears in the European tradition shortly after 1678 needs a named source; the entry does not assert that Ceva's own book contains it
    - the barycentric proof sketch was reviewed and found sound; the worked triangle, the mass model and the converse case were recomputed and agree with the entry
    - the theorem and its corollaries were verified by recomputation; the book itself (ceva1678) has not been inspected page by page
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

Choose a point on each side of a triangle and join each to the opposite vertex. The
three lines usually miss one another and enclose a small triangle in the middle;
concurrency looks like a coincidence that ought to be rare. Ceva’s theorem says
the lines meet exactly when a product of three ratios equals one. It also
explains, in a single stroke, why the medians meet, why the altitudes meet and
why the angle bisectors meet, three facts that look unrelated until the product
is written down.

### The expression

This is a criterion rather than an identity: the equation is the condition under
which three cevians are concurrent, so it holds for a particular triangle only
when the three points have been chosen to satisfy it. Stated in both directions,
it is an if-and-only-if.

$D$, $E$ and $F$ lie on the lines $BC$, $CA$ and $AB$, not necessarily on the
segments, and the ratios are ratios of directed lengths. With all three points
inside their segments every ratio is positive; when the point of concurrence lies
outside the triangle, two ratios are negative and the product is still one. The
capitals denote segment lengths, not coordinates.

### The meaning

The durable model is mass points. Place a mass at each vertex. If $F$ is the
balance point of the masses at $A$ and $B$, then $AF/FB$ is the ratio of the mass
at $B$ to the mass at $A$. Each of the three factors is therefore a quotient of
two masses, and the product runs around the triangle and cancels.

Read in logarithms, the same statement says that the three signed displacements
add to zero. Each ratio is determined by the other two, which is why one equation
is enough: the triple of ratios has two degrees of freedom, and so does a point
in the plane.

### The symbols

$A$, $B$ and $C$ are the vertices. $D$ is where the line from $A$ meets $BC$, $E$
is where the line from $B$ meets $CA$, and $F$ is where the line from $C$ meets
$AB$. The notation $AF$ means the directed length from $A$ to $F$ along the line
$AB$, so $AF/FB$ is negative exactly when $F$ lies outside the segment. The
quantities $\alpha$, $\beta$ and $\gamma$ are the masses at $A$, $B$ and $C$ used
in the demonstration. The front-matter table lists each symbol with its status.

### The discovery

Giovanni Ceva published the theorem in 1678 in a book on straight lines, and his
name has attached to it ever since. The attribution is not the whole story. A
statement equivalent to it is reported in an eleventh-century Andalusian
compilation, and the trigonometric version, with ratios of sines in place of
ratios of lengths, appears in the same European tradition shortly afterwards.

What Ceva contributed was less a single fact than a method. The criterion turned
each concurrence problem into an arithmetic check, so the centres of a triangle
could be found rather than guessed. The earlier attribution rests on a manuscript
tradition, and this entry records the doubt rather than settling it.

### The insight

Count dimensions. A point in the plane has two coordinates. A triple of positive
numbers with product one also has two degrees of freedom, since the third is
fixed by the other two. The map sending a point to its triple of ratios therefore
relates two two-dimensional sets, and a single equation is exactly the right
number of conditions. Concurrency is not rare; it is as common as points are.

The proof is shorter than the counting argument. Assign masses $\alpha$, $\beta$,
$\gamma$ to the vertices in proportion to the barycentric coordinates of the
point of concurrence. Each cevian is then the line along which two masses
balance, so each ratio is a quotient of two masses, and the product telescopes to
one. Nothing in that argument depends on the shape of the triangle.

### The demonstration

Take $A=(0,0)$, $B=(4,0)$ and $C=(0,3)$, and choose the interior point
$P=(1,1)$. The line $CP$ meets $AB$ where $y=0$, which is $F=(3/2,0)$, so
$AF/FB=(3/2)/(5/2)=3/5$. The line $AP$ is $y=x$ and meets $BC$, whose equation is
$3x+4y=12$, at $(12/7,12/7)$; measuring along $BC$ from $B$ gives
$BD/DC=4/3$. The line $BP$ meets $CA$ at $E=(0,4/3)$, so
$CE/EA=(5/3)/(4/3)=5/4$. The product is

$$
\frac{3}{5}\times\frac{4}{3}\times\frac{5}{4}=1,
$$

as the theorem requires.

The mass model explains the numbers. The barycentric coordinates of $P$ are
$(5:3:4)$, since $5A+3B+4C=(12,12)$ and dividing by the total mass $12$ returns
$(1,1)$. Then $AF/FB=\beta/\alpha=3/5$, $BD/DC=\gamma/\beta=4/3$ and
$CE/EA=\alpha/\gamma=5/4$, and the three quotients cancel in pairs.

The medians are the simplest case: each ratio is one, the product is one, and
the common point is the centroid, here $(4/3,1)$. The converse is easy to see by
moving one point. Keep $D$ and $E$ and move $F$ to $(1,0)$, so that $AF/FB=1/3$. The product becomes
$(1/3)(4/3)(5/4)=5/9$, which is not one, and indeed the three lines no longer
pass through a common point. A single ratio carries the whole condition.

### The significance

Ceva’s theorem classifies the triangle centres. The centroid corresponds to equal
ratios, the incentre to the ratios of the side lengths, and the symmedian point to
their squares. Each centre is a point whose three cevians satisfy the product
condition, so the theorem is why a list of centres exists rather than a heap of
separate coincidences.

The trigonometric form, with ratios of sines in place of ratios of lengths, is
what proves that the altitudes are concurrent: the altitude from $A$ makes angles
$90^{\circ}-B$ and $90^{\circ}-C$ with the two adjacent sides, so its sine ratio
is $\cos B/\cos C$, and the three ratios cancel. In computation the mass triples are barycentric
coordinates, and interpolating a colour or a depth across a triangle on a screen
is done by exactly these weights.

### The connections

**[044](#w044)**, Menelaus’s theorem, is the companion statement: three points on
one line satisfy the same product with $-1$ in place of $1$, and the two theorems
are dual, one governing points on a line and the other lines through a point.
**[047](#w047)**, the Euler line, collects centres that Ceva’s theorem produces,
the centroid from the medians and the orthocentre from the altitudes.
**[035](#w035)**, the law of sines, gives the trigonometric form of the criterion,
since the ratios of sines come from applying the sine rule in the six small
triangles around the point.

### The reflection

Ceva’s theorem is usually taught as a test for concurrence. It is better read as
a statement that the three ratios are not independent: the vertices carry three
weights, each ratio is a quotient of two of them, and the product is one because
the weights cancel. A triangle has no room for three unrelated ratios, and the
theorem is the bookkeeping of that shortage.
