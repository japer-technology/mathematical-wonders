---
id: 039
slug: circumference-of-circle
title: Circumference of a circle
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
  latex: C=2\pi r
  source: C=2πr
  confidence: high
  notes: []
symbols:
  - symbol: C
    meaning: the circumference, the length of the closed circular curve
    status: unverified
  - symbol: r
    meaning: the radius, the distance from the centre to any point of the circle
    status: unverified
  - symbol: d
    meaning: the diameter, twice the radius
    status: unverified
  - symbol: π
    meaning: the constant ratio of circumference to diameter, a pure number
    status: unverified
  - symbol: θ
    meaning: an angle at the centre measured in radians, so that arc length equals r times theta
    status: unverified
  - symbol: n
    meaning: the number of sides of the regular polygons used to bracket the circumference
    status: unverified
  - symbol: R
    meaning: the radius of a sphere on whose surface a circumference is measured
    status: unverified
connection: "the distance around a circle ↔ the distance across it"
payoff: "The similarity argument that the ratio is constant, and the warning that it presupposes the parallel postulate"
connections:
  - '038'
  - '034'
  - '042'
sources: []
status: editorial-review
accessibility:
  spoken: The circumference of a circle equals two times pi times its radius, so every circle has the same ratio of circumference to diameter.
  equations:
    - alt: The perimeter of a regular n-sided polygon inscribed in a circle of radius one is less than the circumference, which is less than the perimeter of the circumscribed n-sided polygon.
      note: the Archimedean bracket, halved to bound pi
    - alt: The ratio of circumference to twice the radius on a hyperbolic surface equals pi times the hyperbolic sine of r divided by r, which exceeds pi and grows with r.
      note: the demonstration of curvature dependence
  status: auto
editorial:
  imported: false
  word_count: 1035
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
    - the hyperbolic and spherical circumference formulas were recomputed in the claim-check pass; a citable differential-geometry source (docarmo1976) (added to the bibliography 2026-11-27)
    - the Wallis-style link between scale invariance and the fifth postulate rests on standard accounts; a dedicated foundations source is still wanted
    - Lambert’s 1761 memoir and Jones’s 1706 Synopsis have been verified against published sources, but the bibliography keys (lambert1761, jones1706) (added to the bibliography 2026-11-27)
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

Wrap a string once around a coin, then once around a barrel hoop, and compare
each length with the width it crossed. The ratios agree, to whatever precision
the string allows. Nothing in the definition of a circle promises that. A circle
is the set of points at a fixed distance from a centre, and nothing in that
description mentions distance *along* the curve. The formula $C=2\pi r$ records
the promise being kept, and its interest lies in how much must be true of the
plane before it can be kept at all.

### The expression

An equation between three quantities, with an unusual logical shape: half
definition, half theorem. Read as a definition, it introduces $\pi$ as the ratio
of circumference to twice the radius for one given circle. Read as a theorem, it
asserts that the same number works for every circle in the plane. The second
reading carries the content, and it is the one that can fail.

The conditions matter. The curve must be a circle in the Euclidean plane, and
$C$ must be the whole curve, not an arc. The formula says nothing about ellipses
or about circles drawn on a curved surface. It fixes the value only up to the
definition of $\pi$; the decimal $3.14159\ldots$ is a separate result, obtained
by approximation rather than by algebra.

### The meaning

The useful model is scaling. Double the radius and every length in the figure
doubles, so the circumference doubles and the ratio does not move; a formula
that survives every rescaling must be linear in $r$. Compare the area, which
scales as the square: doubling the radius doubles the rim but quadruples the
surface inside it.

Read through radians, the same formula says something else. An arc of radius $r$
subtending angle $\theta$ has length $r\theta$; put $\theta=2\pi$ and it closes
into the whole circumference. The constant therefore converts between angle and
length, which is why a full turn is $2\pi$ radians.

### The symbols

$C$ is the circumference. $r$ is the radius, the distance from the centre to any
point, and $d=2r$ is the diameter. $\pi$ is the ratio $C/d$, a pure number with
no units. $\theta$ is an angle at the centre in radians, so that arc length
equals $r\theta$. In the demonstration, $n$ counts the sides of a regular
polygon about a circle of radius one, and $R$ is the radius of a sphere. The
front-matter table records each of these with the status the entry can defend.

### The discovery

Archimedes, in the third century BCE, did not measure a circle. He trapped it
between two regular polygons of ninety-six sides, compared their perimeters with
the diameter, and concluded that the ratio lies between $223/71$ and $22/7$. The
method — bound from both sides, then show the bounds can be tightened — is the
ancestor of every later estimate.

The symbol is younger than the number. William Jones used $\pi$ in 1706, and
Euler’s adoption made it standard. Lambert proved irrationality in 1761 and
Lindemann transcendence in 1882, settling the squaring of the circle in the
negative. These attributions are the standard ones; the entry cannot yet cite
records for them and records the gap.

### The insight

The mechanism is similarity. Two circles are the same shape at different sizes,
and a rescaling multiplies every length by the same factor, so a ratio of two
lengths is untouched. The argument is so short that it looks like none at all,
and the question is what it assumes: that enlarging a figure preserves its
shape, so that a triangle grows without its angles changing. That is not a
universal truth of geometry. It is tied to Euclid’s fifth postulate, and in
hyperbolic geometry, where the postulate fails, no two similar triangles of
different size exist.

There the circumference grows exponentially with the radius, so the ratio to the
diameter is not constant at all; it starts above $\pi$ and climbs without limit.
The formula is therefore a flatness detector. It holds where the fifth postulate
holds, and the size of its failure measures curvature.

### The demonstration

Take a circle of radius one, so that the circumference is
$2\pi=6.283185\ldots$. A regular $n$-gon inscribed in it has side
$2\sin(\pi/n)$ and a circumscribed one has side $2\tan(\pi/n)$, so the
perimeters bracket the circumference:

$$
2n\sin\frac{\pi}{n} < 2\pi < 2n\tan\frac{\pi}{n}.
$$

For $n=6$ the bounds are $6$ and $6.928203$; for $n=12$, $6.211657$ and
$6.430781$; for $n=96$, $6.282064$ and $6.285429$. The true value sits inside
the last interval, as it must. Halving gives $3.141032 < \pi < 3.142715$, a
little sharper than Archimedes’ rational bounds and far sharper than a hexagon
can offer. As $n$ grows, $\sin(\pi/n)$ and $\tan(\pi/n)$ both approach $\pi/n$, and
the gap between the bounds falls roughly as $1/n^{2}$.

Now measure the same quantity on a curved surface. On a sphere of radius $R$, a
circle of geodesic radius $r$ has circumference $2\pi R\sin(r/R)$; in the
hyperbolic plane of curvature $-1$ it has circumference $2\pi\sinh r$. Dividing
by $2r$,

$$
\frac{C(r)}{2r}=\pi\frac{\sinh r}{r}.
$$

At $r=1$ the factor is $\sinh 1=1.175201$ and the ratio is $3.692003$, about
17.5 per cent above $\pi$. The formula is not approximately true there with a
small error attached; it is false, and the failure grows with the radius.

### The significance

One consequence is practical. Because the ratio is constant, a wheel’s rolling
distance is proportional to its radius times the number of turns, and every
odometer and gear train rests on that proportionality. The radian version,
$s=r\theta$, makes angular velocity multiplied by radius equal linear speed.

The other is structural. The formula makes $2\pi$ the natural period of anything
periodic: Fourier series run on a period of $2\pi$ in the natural variable, and
the same constant appears in the normal density and in Stirling’s approximation.
Those appearances follow from the exponential function having period $2\pi i$,
which is this formula rewritten in complex notation.

### The connections

**[038](#w038)**, the area of a circle, is the closest relative: thickening a
disc by a ring of width $dr$ adds area $C\,dr$, so the circumference is the
derivative of the area with respect to the radius. **[034](#w034)**, Euclid’s
parallel postulate, is the hidden premise, since the constancy of the ratio is a
property of flat geometry. **[042](#w042)**, the spherical law of cosines,
carries the comparison onto a sphere, where the circumference falls short of
$2\pi r$.

### The reflection

The formula’s content is a refusal: the Euclidean plane has no internal scale,
so every circle is the same circle enlarged and the factor cancels. Curvature
breaks the refusal. On a sphere the ratio is $\pi\sin(r/R)/(r/R)$; in the
hyperbolic plane it is $\pi\sinh r/r$; only in the flat case is it independent
of the radius.
