---
id: '037'
slug: heron-formula
title: Heron’s formula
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
  latex: A=\sqrt{s(s-a)(s-b)(s-c)}
  source: A=√[s(s-a)(s-b)(s-c)]
  confidence: high
  notes: []
symbols:
  - symbol: A
    meaning: the area of the triangle in square units
    status: unverified
  - symbol: a, b, c
    meaning: the side lengths, with a opposite the vertex A by convention
    status: unverified
  - symbol: s
    meaning: the semiperimeter, half the sum of the three sides, so 2s equals a plus b plus c
    status: unverified
  - symbol: r
    meaning: the inradius, the radius of the circle inscribed in the triangle
    status: unverified
connection: "three edge lengths ↔ the enclosed area"
payoff: "The recognition that squared area is a symmetric polynomial in squared sides, generalising to simplex volumes in any dimension"
connections:
  - '033'
  - '036'
  - '035'
sources: []
status: editorial-review
accessibility:
  spoken: The area of a triangle equals the square root of the semiperimeter times the three amounts by which the semiperimeter exceeds each side.
  equations:
    - alt: Sixteen times the area squared equals four a squared b squared minus the square of a squared plus b squared minus c squared, which factorises as the product of a plus b plus c, minus a plus b plus c, a minus b plus c, and a plus b minus c.
      note: the identity that connects the cosine law to the four semiperimeter factors
  status: auto
editorial:
  imported: false
  word_count: 1245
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
    - verified 2026-11-27; the Metrica manuscript was identified in Constantinople in 1896 by Richard Schöne (edition 1903) and Brahmagupta's cyclic form is in the Brahmasphutasiddhanta (c. 628); the 16 A squared identity, the 13-14-15 demonstration and the degenerate case were all recomputed
    - whether Heron discovered the formula or recorded an older result remains unsettled, as the body says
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

A triangle built from three rigid rods cannot change its shape. Push a corner
and the whole figure turns; nothing else moves, because the three lengths
leave no freedom. The area is therefore already fixed by the three lengths,
before any angle is measured or any altitude drawn. The question is how to
extract it.

Heron’s formula answers with a square root of a product of four lengths, none
of which is a side of the triangle. The semiperimeter and its three excesses
over the sides encode the shape so completely that the area falls out. The
formula also knows when the data are impossible: for sides 1, 2 and 3.5 the
product under the root is negative, and there is no triangle at all.

### The expression

$A=\sqrt{s(s-a)(s-b)(s-c)}$, with $s=\tfrac12(a+b+c)$. $A$ is the area, $a$,
$b$, $c$ are the side lengths, and $s$ is the semiperimeter. The radicand is a
product of four lengths, so it has dimensions of length to the fourth; the
square root brings it back to an area.

The formula requires the strict triangle inequality, each side less than the
sum of the other two, which is the same as saying that $s-a$, $s-b$ and $s-c$
are all positive. It is symmetric in the three sides, as the area must be:
permuting $a$, $b$ and $c$ permutes the factors and changes nothing. It is a
theorem, not a definition, and the proof is where the work lies: nothing in
the expression resembles a triangle.

### The meaning

Each factor has a geometric name. The tangent length from the vertex opposite
side $a$ to the incircle is $s-a$: the two tangents from a vertex are equal,
and solving the three resulting linear relations gives the three excesses. So
the four factors are the semiperimeter and the three tangent lengths, and the
area is the square root of their product.

That gives the reading of a nearly flat triangle: one tangent length goes to
zero, the product goes to zero, and the area with it. A triangle that barely
closes encloses almost nothing. In the same language the area is $rs$, with
$r$ the inradius.

### The symbols

$A$ is the area in square units. $a$, $b$, $c$ are the side lengths, with $a$
opposite the vertex $A$ by the usual convention; the formula does not depend
on which side is called $a$. $s$ is the semiperimeter, half the sum of the
sides, so $2s=a+b+c$. $r$ is the inradius, the radius of the inscribed circle.

The square root is the positive one. Area is non-negative, and the radicand is
non-negative exactly when the three lengths form a triangle.

### The discovery

Heron of Alexandria’s Metrica contains the formula with a proof and a
numerical example, and the work is usually dated to the first century. It
survived through quotation and Arabic transmission until a manuscript came to
light in Constantinople in the 1890s, so a rule familiar to every surveyor was
for centuries known at second hand.

The generalisation belongs to Brahmagupta, who in the seventh century gave the
area of a cyclic quadrilateral as the square root of $(s-a)(s-b)(s-c)(s-d)$.
Heron’s formula is the case $d=0$. For a general quadrilateral it fails, and
instructively: four sides do not determine a quadrilateral, because it can
flex, so no function of the four sides can give its area.

The name is a convenience: whether Heron discovered the formula or recorded an
older result the surviving text does not settle.

### The insight

The mechanism is that $16A^2$ is a symmetric polynomial in the squared sides,
and the square root is the only irrational step. That polynomial can be
written three ways: as $4a^2b^2-(a^2+b^2-c^2)^2$, as the product
$(a+b+c)(-a+b+c)(a-b+c)(a+b-c)$, and as a Gram determinant of two side
vectors. The first shows that it comes from the cosine law, the second that it
factorises into the semiperimeter factors, the third that it generalises to
any dimension.

Once the area is a product of factors with fixed sum, the extremal question
becomes algebra. For a fixed perimeter $2s$, the three factors $s-a$, $s-b$,
$s-c$ have fixed sum $s$, so their product is at most $(s/3)^3$, with equality
when the triangle is equilateral.

### The demonstration

Start with 13-14-15, the standard test case because the answer is an integer.
The semiperimeter is 21, the excesses are 8, 7 and 6, the product is
$21\cdot8\cdot7\cdot6=7056$, and the square root is 84.

A check that does not use the formula: the altitude to the side of length 14
has length $2A/14=12$, and it divides that side into $\sqrt{13^2-12^2}=5$ and
$\sqrt{15^2-12^2}=9$, which sum to 14. The triangle is two Pythagorean
triangles, 5-12-13 and 9-12-15, glued along the altitude.

The algebraic identity behind the formula comes from the cosine law. Since
$2A=ab\sin C$ and $\cos C=(a^2+b^2-c^2)/(2ab)$, squaring the first and
eliminating $\cos C$ gives

$$
16A^2=4a^2b^2-(a^2+b^2-c^2)^2=(a+b+c)(-a+b+c)(a-b+c)(a+b-c).
$$

For 13-14-15 the middle expression is $4\cdot169\cdot196-140^2=132496-19600$,
which is 112896, and the right-hand expression is $42\cdot16\cdot14\cdot12$,
which is also 112896. Since $16\cdot84^2=112896$, the identity holds.

The formula also reports failure. For sides 1, 2 and 3.5, $s=3.25$ and the
factors are $3.25$, $2.25$, $1.25$ and $-0.25$; the product is negative and no
real area exists. The sign of the product is the triangle inequality in
disguise. With a fixed perimeter of 42, the equilateral triangle of side 14
has $s=21$ and product $21\cdot7^3=7203$, giving an area of 84.87, which is
larger than the 84 of 13-14-15: the maximum is where the factors are equal.

### The significance

The formula is why a plot of land can be measured from its boundary alone,
which is what “surveyor’s formula” records. Its modern descendants
are the Cayley–Menger determinant, which gives the volume of a simplex from
its edge lengths in any dimension, and the rearranged versions used in
floating-point code: the naive product loses most of its significant digits
for a needle-shaped triangle, and a careful rearrangement avoids the
cancellation.

There is a negative lesson too. Since four sides do not determine a
quadrilateral, no four-factor formula can give its area; the cyclic
quadrilateral, where the maximum is attained, is the exception, which is why
Brahmagupta’s formula needs the extra hypothesis.

### The connections

**[033](#w033)** sits inside the demonstration: 13-14-15 is two Pythagorean
triangles, so the altitude check is the theorem of that entry.
**[036](#w036)** supplies the equivalent algebraic form, since eliminating
$\cos C$ between the cosine law and $2A=ab\sin C$ produces the identity
displayed above. **[035](#w035)** supplies the circumradius, and Heron’s
formula rearranges into $R=abc/(4A)$: the two entries compute the same
triangle’s two radii from the same three lengths.

### The reflection

Three lengths fix a triangle’s area, and the formula shows how little of the
triangle it needs: no angle, no altitude, no orientation. What it needs is the
slack in the triangle inequality, and the square root of the product turns
that slack into an area.
