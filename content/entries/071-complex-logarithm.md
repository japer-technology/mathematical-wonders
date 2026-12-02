---
id: '071'
slug: complex-logarithm
title: Complex logarithm
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
- complex-numbers
- analysis
expression:
  kind: math
  latex: \log z = \ln |z| + i(\arg z + 2\pi k)
  source: log z = ln|z| + i(arg z + 2πk)
  confidence: high
  notes: []
symbols:
  - symbol: z
    meaning: a nonzero complex number, the input of the logarithm
    status: verified
  - symbol: '|z|'
    meaning: the modulus of z, its distance from the origin, a positive real number
    status: verified
  - symbol: arg z
    meaning: any one angle from the positive real axis to the ray through z, in radians
    status: verified
  - symbol: ln
    meaning: the ordinary real natural logarithm, applied to the positive number modulus of z
    status: verified
  - symbol: k
    meaning: an arbitrary integer, counting how many whole turns the angle may be increased by
    status: verified
  - symbol: i
    meaning: the imaginary unit, with square equal to minus one
    status: verified
connection: "the inverse of the exponential ↔ an angle counted only up to whole turns"
payoff: "A precise view of ambiguity: infinitely many logarithms, evenly spaced, measuring the hole that forces branch cuts"
connections:
  - '068'
  - '077'
  - '079'
sources:
- euler1749
- riemann1851
status: editorial-review
accessibility:
  spoken: The logarithm of z equals the natural logarithm of the modulus of z plus i times the argument of z plus two pi k, for any integer k.
  equations:
    - alt: e to the power ln of the modulus of z plus i times theta plus two pi k equals the modulus of z times e to the power i theta times e to the power two pi i k, which equals z.
      note: verifies that every value of the formula is a logarithm
    - alt: The integral around the unit circle of dz over z equals the integral from zero to two pi of i e to the power i t over e to the power i t dt, which equals two pi i.
      note: the loop integral that forces the multivaluedness
  status: auto
editorial:
  imported: false
  word_count: 1145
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
  - mathematical review by the author not yet recorded
  - the claim that no continuous logarithm exists on the punctured plane was re-derived (loop integral of dz over z); a topology review note remains desirable
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: Euler's paper E807 (written 1749, printed 1751 in Mémoires de l'Académie de Berlin 5, 139-179) confirms the multivalued logarithm and documents both sides of the Leibniz-Bernoulli dispute; Riemann's 1851 dissertation introduced the multi-sheeted surface construction, and the log's infinite-sheeted surface is the standard example (secondary accounts); bib addition proposed to complete the data for euler1749"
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

The most useful property of a logarithm is that it turns multiplication into
addition. For complex numbers that property survives, but only up to a term of
$2\pi i$: the rule $\log(zw)=\log z+\log w$ is true, and it can also be false,
depending on which values are chosen. The failure is not a flaw in the notation.
It measures a hole in the plane. A logarithm of $z$ is a number whose exponential
is $z$, and since the exponential repeats every full turn, the question has
infinitely many answers, evenly spaced along a vertical line. Complex analysis
spends a great deal of effort managing that ambiguity, and the management is
where branch cuts, winding numbers and Riemann surfaces enter the subject.

### The expression

The formula is a definition of a multivalued object, or a family of definitions,
one for each integer $k$. The real part $\ln|z|$ is a single real number. The
imaginary part is an angle, and an angle is defined only once a whole number of
turns is fixed. Two conditions come with the formula: $z$ must not be zero,
because no power of $e$ is zero; and $\arg z$ must be fixed to one particular
choice before the formula produces numbers, since otherwise the expression
contains two separate ambiguities.

Choosing $k=0$ and restricting the angle to $-\pi<\arg z\le\pi$ produces the
principal value, usually written $\operatorname{Log} z$. That choice is a
convention, not a discovery, and it has a visible cost: it jumps by $2\pi i$ as
$z$ crosses the negative real axis.

### The meaning

The logarithm reports two things about a point: how far out it is, and how far
round. Distance is measured on a multiplicative scale, so it becomes the ordinary
logarithm of the modulus. Turning is measured in radians, so it becomes the angle.
Multiplication of points multiplies the distances and adds the angles; the
logarithm converts that into addition of the two real components, which is exactly
what a logarithm is supposed to do.

The price is that the report on turning cannot be made continuous everywhere. Walk
once around the origin and the angle increases by $2\pi$ even though you have
returned to the same point. A single-valued angle would have to jump somewhere,
and the jump is the branch cut.

### The symbols

$z$ is a nonzero complex number. $|z|$ is its modulus, a positive real number, so
that $\ln|z|$ is the ordinary natural logarithm of a positive number and needs no
complex interpretation. $\arg z$ is any angle from the positive real axis to the
ray through $z$, measured in radians; the notation deliberately leaves the choice
open. $k$ is an arbitrary integer, and adding $2\pi k$ to the angle is the same as
adding $2\pi i k$ to the logarithm. $i$ is the imaginary unit. Capitalised
$\operatorname{Log}$ and $\operatorname{Arg}$, where they appear, mean the
principal single-valued choices.

### The discovery

The multivalued logarithm began as an embarrassment and ended as a subject. Euler
established in the middle of the eighteenth century that the logarithm of a
negative or imaginary number is not a paradox but an infinite family, and that the
imaginary part is an angle. That answer was arithmetically satisfactory and
geometrically puzzling: a function that returns infinitely many values at each
point does not fit the definition of a function at all.

The resolution came from geometry. Riemann’s dissertation of 1851 replaced the
plane by a surface spread over it, on which the logarithm becomes single-valued
because each sheet carries a different number of completed turns. The
infinite-sheeted surface of the logarithm is the standard example of that
construction, and the surface it produces is a helix. The dates here were
checked against the recorded works on 2026-11-27.

### The insight

The exponential wraps the plane onto the punctured plane, infinitely many times.
A logarithm is an attempt to unwrap it, and the attempt can only succeed locally.
Globally there is an obstruction, and the obstruction is countable: it is the
number of times a closed path goes round the origin.

That is the idea that makes the whole subject cohere. The ambiguity in the
logarithm is not an artefact of a badly chosen formula. It is the winding number
of the path along which the logarithm is being continued, and any formula that
hid it would be wrong about the topology. What looks like a defect in a function
is a measurement of the space it lives on.

### The demonstration

First, check that every value in the family is genuinely a logarithm.
Exponentiating the formula gives

$$
e^{\ln|z|+i(\theta+2\pi k)}=|z|\,e^{i\theta}e^{2\pi i k}=|z|\,e^{i\theta}=z,
$$

since $e^{2\pi i k}=1$ for every integer $k$. The family is therefore not an
approximation; each member is exact.

Second, watch the product rule fail. Take the principal value and the numbers
$-1$ and $i$. Then $\operatorname{Log}(-1)=i\pi$ and $\operatorname{Log}(i)=i\pi/2$,
so the sum is $3\pi i/2$. But their product is $-i$, whose principal logarithm is
$-i\pi/2$. The two sides differ by $2\pi i$, which is a permitted ambiguity rather
than an error.

Third, see why no continuous single-valued choice can exist. Parameterise the unit
circle by $z=e^{it}$ and integrate:

$$
\oint_{|z|=1}\frac{\mathrm{d}z}{z}
=\int_0^{2\pi}\frac{ie^{it}}{e^{it}}\,\mathrm{d}t
=\int_0^{2\pi}i\,\mathrm{d}t=2\pi i.
$$

If a continuous logarithm $L$ existed on a neighbourhood of the circle, then
$\mathrm{d}z/z=\mathrm{d}L$, and the integral of an exact differential around a
closed loop would be zero. It is not zero. The contradiction is the proof.

### The significance

Every practical use of the complex logarithm is a branch choice. A programming
library returns the principal value and puts the cut on the negative real axis;
crossing that axis flips the imaginary part by $2\pi$, and simulations that ignore
the flip produce phase errors of a full turn.

The deeper consequence is the residue $2\pi i$. The integral just computed is the
prototype of the residue theorem, and its general form counts zeros and poles of a
function by integrating a logarithmic derivative. Winding numbers, the argument
principle and the classification of singularities all descend from the same
observation: the logarithm of a complex number remembers how many times a path went
round.

### The connections

**[068](#w068)**, the polar representation, is where the angle comes from, so the
ambiguity of the logarithm is the ambiguity of the polar angle in another form.
**[077](#w077)**, the argument principle, turns that ambiguity into a counting
tool by integrating a logarithmic derivative around a contour. **[079](#w079)**,
analytic continuation, uses the logarithm as its standard example of a function
whose value after continuation depends on the path taken.

### The reflection

A single-valued logarithm on the punctured plane would make the integral of
$\mathrm{d}z/z$ around the circle vanish, and with it every winding number. The
multivaluedness is therefore not a blemish to be repaired but the exact measure of
what the plane loses when a point is removed. The logarithm is the function that
notices the hole.
