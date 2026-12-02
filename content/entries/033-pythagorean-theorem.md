---
id: '033'
slug: pythagorean-theorem
title: Pythagorean theorem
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
  latex: a^{2}+b^{2}=c^{2}
  source: a²+b²=c²
  confidence: high
  notes: []
symbols:
  - symbol: a, b
    meaning: the lengths of the two legs, the sides meeting at the right angle
    status: unverified
  - symbol: c
    meaning: the length of the hypotenuse, the side opposite the right angle
    status: unverified
  - symbol: h
    meaning: the length of the altitude dropped from the right angle to the hypotenuse
    status: unverified
  - symbol: p, q
    meaning: the lengths of the two segments into which that altitude divides the hypotenuse
    status: unverified
connection: "a square corner ↔ an equation between three areas"
payoff: "The decomposition of a right triangle into two scaled copies of itself, the engine behind every distance formula"
connections:
  - '034'
  - '036'
  - '042'
sources: []
status: editorial-review
accessibility:
  spoken: The square on the longest side of a right triangle equals the sum of the squares on the two shorter sides.
  equations:
    - alt: a squared equals c times p, and b squared equals c times q, where p and q are the two parts of the hypotenuse.
      note: the projection relations that carry the similarity proof
  status: auto
editorial:
  imported: false
  word_count: 1141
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
    - the attribution to Pythagoras is checked against Burkert 1972 (key burkert1972, added 2026-11-27), which documents that the reports are centuries late; the dating of Plimpton 322 rests on neugebauer1945 and has not been independently re-examined
    - the equivalence of the theorem with the parallel postulate is verified against Hartshorne's account (key hartshorne2000, added 2026-11-27); the entry states it in outline and would be strengthened by a fuller citation
    - the Euclidean propositions I.47, I.48 and VI.8 carry the theorem, the converse and the projection relations (euclid1908) and are now checked against the record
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

Three rods of length 3, 4 and 5 close into a triangle with a square corner.
Draw the square on each edge and the two smaller ones together hold exactly as
much area as the largest. The right angle was the only input; the areas were
the output. An angular condition has become an equation between areas, and
nothing in the definition of a right angle mentions area.

The conversion is also a test of the surface. On a sphere, the triangle with
corners at the north pole and at two equatorial points a quarter-turn apart
has three right angles and three equal sides, and the squares on two sides
come to twice the square on the third. The theorem fails there. It holds
exactly where parallels behave.

### The expression

$a^2+b^2=c^2$ is an equation between three areas, written in lengths. $a$ and
$b$ are the sides meeting at the right angle; $c$ is the side opposite it, the
hypotenuse. Squaring a length gives the area of the square on that side, so
the two smaller squares exactly fill the largest.

Nothing in the display states that the angle is right; the figure carries
that. Read as a claim about three positive numbers, the equation is false more
often than true. Read as a theorem, it says that if the angle between the
sides of lengths $a$ and $b$ is right, the equation holds. The converse is a
theorem too: if three lengths satisfy it, the angle between the two shorter
sides is right.

### The meaning

Length squared is area and length cubed is volume; the exponent records what
kind of quantity is being measured. For perpendicular directions those areas
add with no correction. Open one arm through an angle and a correction
appears, proportional to its cosine.

The mental model is interference. Perpendicular displacements do not
interfere, and the area each sweeps out adds cleanly to the other;
displacements at any other angle interfere by exactly the term the cosine law
supplies. Coordinates say the same thing in another notation: a point named by
two numbers sits at distance from the origin equal to the square root of the
sum of their squares, and the theorem is what licenses that formula.

### The symbols

$a$ and $b$ are the lengths of the legs, adjacent to the right angle. $c$ is
the hypotenuse, opposite the right angle and always the longest side.
Lower-case letters are matched to the upper-case letters of the opposite
vertices: side $a$ joins vertices $B$ and $C$.

$c^2$ is an area, not a length, measured in square units; if the lengths are
in metres then so are all three terms. In the demonstration $h$ is the
altitude to the hypotenuse, and $p$, $q$ are the parts into which it divides
the hypotenuse.

### The discovery

The earliest surviving proof is Proposition 47 of Book I of Euclid’s Elements,
with the converse as Proposition 48. Euclid cuts the square on each leg along
lines related to the altitude and shows that the pieces fit into the square on
the hypotenuse — a proof by area, because there was no algebra of symbols to
use.

Older evidence exists without proof. Plimpton 322, a Babylonian tablet from
roughly the eighteenth century BCE, lists numbers among which several
Pythagorean triples appear, though what the table was for is still argued; the
Chinese Zhoubi Suanjing contains the 3-4-5 relation.

The name is later than the theorem: the attribution to Pythagoras rests on
reports written centuries after his death, and no contemporary document
connects him with it.

### The insight

The mechanism is similarity. The altitude from the right angle splits the
triangle into two smaller triangles, each similar to the original because each
shares one angle with it and has a right angle of its own.

Similarity scales lengths by one factor and areas by its square. The small
triangle whose hypotenuse is the leg $a$ is a copy scaled by $a/c$, so its
area is $(a/c)^2$ of the whole; the other is scaled by $b/c$. The two fill the
whole, so the squared factors add to one, and multiplying by $c^2$ gives the
theorem.

The idea is that a right triangle contains two scaled copies of itself; once
that is seen, the result stops being a coincidence about three squares.

### The demonstration

Take the 3-4-5 triangle and compute what the similarity proof relies on. The
altitude to the hypotenuse is $h=ab/c=12/5=2.4$. It divides the hypotenuse
into $p=a^2/c=9/5=1.8$ and $q=b^2/c=16/5=3.2$, whose sum is 5. The altitude
relation $h^2=pq$ checks out as $2.4^2=5.76$ and $1.8\times3.2=5.76$.

The projection relations are the content of the proof, and the numbers satisfy
them:

$$
a^2=cp,\qquad b^2=cq.
$$

Here $5\times1.8=9$ and $5\times3.2=16$, and the two segments add to the
hypotenuse; adding the relations gives $a^2+b^2=c(p+q)$, which is $c^2$.

A second check uses a rearrangement. Four copies of the triangle, each of area
6, sit inside a square of side $a+b=7$. They occupy 24 of the 49 square units
and leave a tilted square of area 25 whose side is the hypotenuse. So
$49=24+25$, which is $(a+b)^2=2ab+c^2$ with the numbers substituted.

The converse is the test. For sides 5, 12 and 13, $25+144=169$, so the angle
between the sides of length 5 and 12 is right. For sides 2, 3 and 4,
$4+9=13<16$, so the angle opposite the side of length 4 is obtuse: the cosine
law gives $\cos C=-3/12=-0.25$, and $C$ is about $104.5^\circ$. Comparing
$a^2+b^2$ with $c^2$ sorts every triangle into right, acute or obtuse.

### The significance

Coordinates make the theorem a tool. Once points have coordinates, the
distance between them is computed by subtracting coordinates and applying the
theorem to the differences; the distance formula in the plane and in three
dimensions is the theorem in components, and in $n$ dimensions it is adopted
as a definition.

Physics inherits the pattern: velocity components give squared speed as a sum
of squares, and the invariant interval of relativity is that sum with one sign
reversed. The uses are old and current: a 3-4-5 triangle checks a right angle
with a tape measure.

### The connections

**[034](#w034)** states the parallel postulate, and over Euclid’s other axioms
that postulate is equivalent to the theorem of this entry: a plane in which
one fails is a plane in which the other fails. **[036](#w036)** generalises
the equation to any angle by adding a correction that vanishes at a right
angle. **[042](#w042)** performs the same generalisation on a sphere, where
the correction takes another form and the Pythagorean equation becomes false.

### The reflection

The theorem is usually taught as a fact about triangles. It is better read as
a fact about perpendicular directions, with the triangle the smallest figure
in which that fact can be seen: the 3-4-5 triangle is a witness, not the
subject.
