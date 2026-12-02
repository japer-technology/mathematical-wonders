---
id: '035'
slug: law-of-sines
title: Law of sines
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
  latex: a/\sin A = b/\sin B = c/\sin C = 2R
  source: a/sin A = b/sin B = c/sin C = 2R
  confidence: high
  notes: []
symbols:
  - symbol: a, b, c
    meaning: the side lengths, with a opposite angle A, b opposite B and c opposite C
    status: unverified
  - symbol: A, B, C
    meaning: the interior angles at the three vertices, measured in degrees or radians
    status: unverified
  - symbol: R
    meaning: the radius of the circumscribed circle, so 2R is its diameter
    status: unverified
  - symbol: sin
    meaning: the sine function, applied to an angle
    status: unverified
connection: "an angle ↔ the chord it cuts from a circle"
payoff: "The circumcircle reading that lets one angle and one length fix a whole triangle, enabling measurement across uncrossable distances"
connections:
  - '036'
  - '039'
  - '044'
sources: []
status: editorial-review
accessibility:
  spoken: Each side of a triangle divided by the sine of its opposite angle gives the same number, and that number is twice the radius of the circumscribed circle.
  equations:
    - alt: One half times b times c times sine A equals a b c divided by four R, which rearranges to sine A equals a divided by two R.
      note: identifies the common ratio with the circumdiameter
  status: auto
editorial:
  imported: false
  word_count: 1140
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
    - the attributions to Nasir al-Din al-Tusi and the printing history of De triangulis need primary-source checking beyond the bibliographic records
    - claims c4 and c5, the triangulation principle and the two-solution case, lack bibliography sources, though the two-solution arithmetic was rechecked in this pass and agrees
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

A surveyor on a river bank needs the distance to a tree on the far side and
cannot cross. She lays a baseline along her own bank, measures its length,
measures the angles at its two ends, and computes the distance. The instrument
is a ratio between a length and the sine of an angle, and the ratio has the
same value for all three sides of the triangle.

Two things are surprising. Sines are numbers between zero and one and lengths
are not, so trading one against the other needs an exchange rate; the
circumcircle supplies it. And the common ratio is not a property of the
triangle’s shape: scale the triangle up and every side grows, every sine stays
the same, and the ratio grows in step with the scale.

### The expression

$a/\sin A=b/\sin B=c/\sin C=2R$ is a chain of equal ratios. Each fraction
pairs a side with the sine of the angle opposite it: side $a$ with angle $A$,
and so round the triangle. The chain asserts two things at once, that the
three fractions are equal and that their common value is twice the
circumradius.

It is an identity about every non-degenerate triangle in the Euclidean plane,
and it presupposes the sine. The angles may be written in degrees or radians;
the sine of a given angle is a fixed number either way, and the ratio is
dimensionless.

When $C$ is a right angle, $\sin C=1$ and the chain gives $c=2R$: the
hypotenuse is a diameter of the circumcircle. The law of sines contains the
theorem of Thales as its right-angled case.

### The meaning

Every triangle has a circumcircle and every side is a chord of it. A chord
that subtends angle $A$ at the circumference has length $2R\sin A$; divide by
$\sin A$ and the diameter appears. The common ratio is therefore not a
property of the triangle at all but of the circle the triangle sits on.

The mental model: the three fractions are three ways of measuring one circle.
Each divides a chord by the sine of the angle it subtends, and the quotient is
the diameter.

The obtuse case needs one sentence. A chord seen from the other arc subtends
the supplementary angle, whose sine is the same, so the identity survives
without a special case.

### The symbols

$a$, $b$, $c$ are side lengths, with $a$ opposite the vertex $A$ and the angle
$A$. The convention is not optional: the fraction $a/\sin A$ is meaningful
only when the numerator is the side opposite the angle in the denominator.

$R$ is the circumradius, so $2R$ is the circumdiameter. $A$, $B$, $C$ are the
interior angles, each between zero and a straight angle, so their sines are
positive and the fractions are positive. $\sin$ is the sine function.

### The discovery

The history of the rule is a history of tables. Greek astronomy used chords,
not sines: Ptolemy’s table, in the second century, gives chord lengths in a
circle of radius 60, and a chord subtending angle $\theta$ has length
$2R\sin(\theta/2)$ in modern notation. The sine entered as half a chord, and
the word descends from a Sanskrit term for half-chord by way of Arabic; the
factor of 2 in $2R$ records that a sine is a half-chord set against the radius.

The ratio form for plane and spherical triangles is set out in Nasir al-Din
al-Tusi’s thirteenth-century treatise on the complete quadrilateral, which
gathered the spherical trigonometry of his predecessors into a system. The
plane case is a corollary there, and the spherical case was the one astronomy
needed. In Europe the rule reached print through Regiomontanus’s De
triangulis, written in the 1460s and published in the 1530s.

### The insight

The mechanism is the inscribed angle theorem: a chord subtends the same angle
from every point on the same arc. A triangle inscribed in a circle is three
chords, each seen from the opposite vertex at a fixed angle, and one circle
measures all three.

Turned round, a side and its opposite angle determine the circumcircle. The
pair fixes a diameter, and the law says that all three pairs fix the same one.
That is why the rule reaches distances that cannot be measured: an angle and a
nearby length fix a diameter, and the diameter fixes everything else in the
triangle.

### The demonstration

Drop the altitude from $C$ to $AB$ and call its length $h$. In the right
triangle at $A$, $h=b\sin A$; in the right triangle at $B$, $h=a\sin B$. The
same segment gives both, so $b\sin A=a\sin B$ and therefore
$a/\sin A=b/\sin B$. Repeating from another vertex gives the third ratio.

To identify the common value, write the area twice, as $\tfrac12bc\sin A$ and
as $abc/(4R)$:

$$
\tfrac12bc\sin A=\frac{abc}{4R}
\qquad\Longrightarrow\qquad
\sin A=\frac{a}{2R}.
$$

Numbers test the chain. Take $A=40^\circ$, $B=65^\circ$ and $a=7$. Then
$C=75^\circ$ and $2R=7/\sin40^\circ=10.8901$, so $R=5.4450$. The remaining
sides are $b=2R\sin65^\circ=9.8698$ and $c=2R\sin75^\circ=10.5190$. Each
fraction returns the same value to four decimal places: $9.8698/\sin65^\circ$
and $10.5190/\sin75^\circ$ both give $10.8901$.

The rule does not always determine a triangle. With $a=7$, $b=9$ and
$A=40^\circ$, $\sin B=9\sin40^\circ/7=0.82644$, and that equation has two
solutions in the valid range: $B=55.73^\circ$ or $B=124.27^\circ$. Both leave
a positive $C$, and both give triangles satisfying the data, with $c=10.8356$
in the first case and $c=2.9532$ in the second. One set of measurements, two
triangles.

### The significance

Triangulation is the direct consequence: a network of triangles in which one
measured length and a chain of angles determine every other length. The great
meridian surveys of the eighteenth and nineteenth centuries used exactly this,
and the same principle gives stellar parallax, where the Earth’s orbit is the
baseline and a star’s shift against the background is the angle.

The spherical form was the working tool of navigation, because a ship’s
position is a spherical triangle problem. Closer to home, the rule explains
why a side and its opposite angle set the scale of the whole figure: measure
one of each and the circumcircle is known, so every other side follows from
its angle.

### The connections

**[036](#w036)** is the companion law: it handles two sides and the included
angle, the case where the sine rule is silent. **[039](#w039)** supplies the
circle, since each side is a chord and the common ratio is the diameter of the
circle whose circumference that entry computes. **[044](#w044)** uses the sine
rule as its proof technique, applying it in the small triangles cut by a
transversal to obtain the ratio form of Menelaus’s theorem.

### The reflection

The law of sines is usually memorised as a method for solving triangles. Its
content is narrower and better: an angle and its opposite side fix a circle,
and three such pairs cannot fix three different circles. The triangle supplies
the chords; the circle supplies the constant.
