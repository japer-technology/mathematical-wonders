---
id: 038
slug: area-of-circle
title: Area of a circle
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
  latex: A=\pi r^{2}
  source: A=πr²
  confidence: high
  notes: []
symbols:
  - symbol: A
    meaning: the area enclosed by the circle, measured in square units
    status: unverified
  - symbol: r
    meaning: the radius, the distance from the centre to the circle
    status: unverified
  - symbol: π
    meaning: the constant ratio of a circumference to its diameter, the same number in both formulas
    status: unverified
  - symbol: C
    meaning: the circumference, equal to π times the diameter, so 2πr by the definition of π
    status: unverified
  - symbol: n
    meaning: the number of sides of the regular polygon used to bound the disk
    status: unverified
connection: "a length scale ↔ the area it sweeps out"
payoff: "The derivative link that area grows at rate equal to circumference, explaining why one constant serves both formulas"
connections:
  - '039'
  - '045'
  - '048'
sources: []
status: editorial-review
accessibility:
  spoken: The area of a circle equals pi times the square of its radius.
  equations:
    - alt: Forty-eight times the sine of three point seven five degrees equals three point one three nine three five, and ninety-six times the tangent of one point eight seven five degrees equals three point one four two seven one, so pi lies between them.
      note: the inscribed and circumscribed 96-gon bounds for the unit disk
  status: auto
editorial:
  imported: false
  word_count: 1199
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
    - the dates for Lambert (1761) and Lindemann (1882) are checked against the recorded works (lambert1761, lindemann1882); the Jones 1706 adoption of the symbol pi rests on Cajori's history (cajori1928) and the original text has not been inspected
    - the polygon bounds and the difference quotient were recomputed independently and agree with the entry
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

π enters geometry as a ratio of lengths: a circle’s circumference divided by
its diameter. It then appears, unchanged, in a formula for an area, where
lengths are multiplied rather than divided. Nothing forces the same constant
into both places. For a square the constants in the two formulas are
unrelated, since the formulas measure different things; for the circle one
number governs both, and that is a theorem.

The sharing has a reason: the area of a disk grows at a rate given by its
circumference, so the two formulas are one statement and its derivative. It
also explains why π is hard: it is defined by a length that cannot be laid
against a straight edge, so every value of it is a limit.

### The expression

$A=\pi r^2$: $A$ is the area enclosed, $r$ the radius, and $\pi$ the constant
defined as circumference divided by diameter. It is a theorem about the
Euclidean plane, not a definition of π and not a definition of area. Both of
those exist independently, and the formula says they meet.

It holds for every positive $r$. Enlargement forces the shape of the formula:
doubling $r$ multiplies $A$ by four, so any area must be a constant times a
length squared, and the only question is the constant. Measured against the
radius it is π; measured against the diameter it is π/4, and the π is the
same.

### The meaning

Cut the disk into many thin sectors and lay them alternately point up and
point down. The result is a ragged parallelogram of height $r$ whose base is
half the circumference, $\pi r$. As the sectors get thinner the raggedness
shrinks and the area tends to $\pi r^2$.

Two ideas are packed into the picture. Area scales as the square of length,
which is why the formula has $r^2$. And the constant is fixed by the
circumference, which is why the same π appears twice. The rearrangement is not
yet a proof; the classical way to make it one is to bound the disk between
inscribed and circumscribed polygons.

### The symbols

$A$ is the area enclosed by the circle, in square units. $r$ is the radius,
the distance from the centre to the circle. $C=2\pi r$ is the circumference,
and π is defined as $C/d$, where $d=2r$ is the diameter; that definition is
what makes $C=2\pi r$ true by convention rather than by proof.

$n$ is the number of sides of the approximating regular polygon. The word
“circle” is used here for the disk, as it usually is when area is at issue;
the curve itself has length but no area.

### The discovery

Euclid proves that circles are to one another as the squares on their
diameters, in Book XII of the Elements, by exhaustion: inscribed polygons
approximate the disk from inside, and similar polygons are in the ratio of the
squares of corresponding sides. The statement is the modern formula with the
constant left unnamed.

Archimedes went further. In the Measurement of a Circle he proved that a
disk’s area equals that of a right triangle whose base is the circumference
and whose height is the radius, which is $A=\tfrac12Cr$. He also bounded π
between $3\tfrac{10}{71}$ and $3\tfrac17$ using inscribed and circumscribed
96-gons, keeping every square root between rational bounds.

The symbol π was used for the ratio by William Jones in 1706 and made standard
by Euler’s adoption of it. Lambert proved the number irrational in 1761;
Lindemann proved it transcendental in 1882.

### The insight

The mechanism is that the area of a disk grows at a rate equal to its
circumference. Add a thin ring of thickness $\epsilon$ to a disk of radius $r$
and the extra area is about $2\pi r\epsilon$: the ring’s area is its length
times its thickness to first order. So the derivative of $A$ is $C$, and with
$C=2\pi r$ fixed by the definition of π, the area is $\pi r^2$ plus a constant
that vanishes at $r=0$.

That is why the two formulas share a constant: they are one fact
differentiated. The exponent 2 in $r^2$ and the factor 2 in $2\pi r$ are the
same 2 seen from either side. The relation holds for any shape, which is why
the derivative of $\tfrac43\pi r^3$ is $4\pi r^2$, the surface area of a
sphere.

### The demonstration

Bound the unit disk between regular 96-gons. The inscribed polygon has area
$(n/2)\sin(2\pi/n)$ and the circumscribed polygon has area $n\tan(\pi/n)$, so

$$
48\sin3.75^\circ=3.13935<\pi<96\tan1.875^\circ=3.14271.
$$

A small case checks the formula: a regular hexagon of side 1 has area
$6\cdot\tfrac{\sqrt3}{4}=2.598$, which is what $(n/2)\sin(2\pi/n)$ gives at
$n=6$. Both numbers above come from side lengths alone, and the gap between
them is under 0.004. Archimedes’ bounds, $3.14085<\pi<3.14286$, come from the
same 96-gons with every square root kept between rational bounds.

Now the exact link. Take the triangle with base $C=2\pi r$ and height $r$: its
area is $\tfrac12\cdot2\pi r\cdot r=\pi r^2$. Archimedes’ proposition says
that every disk has that triangle’s area, so the substitution is legitimate
and gives the formula without a limit. The polygons prove the proposition; the
proposition converts circumference into area.

Finally the derivative check. At $r=3$, $A=9\pi=28.27433$. The difference
quotient over a step of 0.0001 in the radius is $18.8499$, and $2\pi r=6\pi$
is $18.8496$: the rate of growth is the circumference.

### The significance

π appears wherever a length scale meets a rotation. The Gaussian integral
$\int e^{-x^2}\,dx$ equals $\sqrt{\pi}$, which is why the normal distribution
carries $1/\sqrt{2\pi}$; a small-angle pendulum has period $2\pi\sqrt{L/g}$;
the Bessel zeros that describe a drumhead are asymptotically spaced by π. Each
is a place where a circle is hidden in a problem that does not look circular.

Two consequences are not numerical. The square–cube law: areas grow as the
square of length while volumes grow as the cube, so a scaled-up body has
proportionally less surface, which constrains how large animals can be. And
squaring the circle is impossible: Lindemann’s theorem shows that π is not the
root of any polynomial with rational coefficients.

### The connections

**[039](#w039)** gives the circumference, and the two entries are related by
differentiation: the derivative of this entry’s area is that entry’s formula.
**[045](#w045)** computes areas by counting lattice points, which works for
polygons and cannot touch a circle, whose boundary is a curve; the circle is
where counting becomes a limit. **[048](#w048)** classifies the lengths
constructible with straightedge and compass, and π is not among them.

### The reflection

The formula is exact and π is not a number anyone can write down. Both hold at
once because the formula relates areas to a ratio rather than to a decimal:
doubling the radius quadruples the area exactly, whatever π turns out to be.
