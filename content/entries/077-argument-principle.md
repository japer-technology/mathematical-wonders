---
id: '077'
slug: argument-principle
title: Argument principle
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
  latex: \Delta \arg f = 2\pi (Z-P)
  source: Δarg f = 2π(Z-P)
  confidence: high
  notes: []
symbols:
  - symbol: f
    meaning: a function meromorphic on and inside the contour, with no zeros or poles on it
    status: unverified
  - symbol: γ
    meaning: a simple closed contour, traversed anticlockwise
    status: unverified
  - symbol: Δarg f
    meaning: the total change in the argument of f as z travels once around the contour, measured continuously
    status: unverified
  - symbol: Z
    meaning: the number of zeros of f inside the contour, counted with multiplicity
    status: unverified
  - symbol: P
    meaning: the number of poles of f inside the contour, counted with multiplicity
    status: unverified
  - symbol: z
    meaning: the complex variable that traces the contour
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
  - symbol: π
    meaning: the ratio of a circle’s circumference to its diameter
    status: unverified
connection: "winding around the origin ↔ the count of zeros and poles"
payoff: "The mechanism behind the count: a winding number cannot change gradually, so it must jump exactly when zeros or poles are crossed"
connections:
  - '070'
  - '071'
  - '076'
sources: []
status: editorial-review
accessibility:
  spoken: The change in the argument of f around a closed contour equals two pi times the number of zeros of f inside the contour minus the number of poles.
  equations:
    - alt: The contour integral of f prime divided by f equals the change in the logarithm of f around the contour, and that change equals i times the change in the argument of f, because the change in the log modulus returns to its starting value.
      note: the logarithmic-derivative identity that proves the principle
  status: auto
editorial:
  imported: false
  word_count: 1177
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
    - the argument is treated as a continuous function along the contour without a formal construction
    - Rouché’s theorem is stated as a corollary and not proved in full; the 1862 memoir is recorded (rouche1862, added 2026-11-27)
    - the Nyquist application is described in outline and needs an engineering review before publication; the basis now points at nyquist1928
    - "no single date is recorded here: the principle is Cauchy's geometric reading of the residue calculus, and the entry dates Rouché’s test to the 1860s without claiming a first statement of the principle itself"
    - the Cauchy attributions now rest on cauchy1831, whose own bibliography note says details unchecked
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

Follow a closed curve in the plane and watch its image under $f$. The image is
another closed curve, and it may loop around the origin several times, or not at
all. The number of loops is an integer, so it cannot change gradually; it can
only jump when the image passes through the origin, which happens exactly when
$f$ has a zero or a pole on the original curve. The argument principle turns
that observation into an equation. The winding number of the image equals the
number of zeros inside minus the number of poles.

### The expression

The display is an identity between two counts. On the left, $\Delta\arg f$ is
the total change in the argument of $f(z)$ as $z$ travels once around $\gamma$,
measured continuously so that it may exceed $2\pi$. On the right, $Z$ counts the
zeros of $f$ inside $\gamma$ and $P$ counts its poles, each with multiplicity.

The hypotheses are that $\gamma$ is a simple closed contour traversed
anticlockwise, that $f$ is meromorphic on and inside $\gamma$, and that $f$ has
neither a zero nor a pole on $\gamma$ itself. The last condition is what allows
the argument to be defined continuously all the way round. Without it the image
curve would pass through the origin and the winding number would be undefined.

### The meaning

A zero is a place where the image curve can cross the origin, and a simple zero
makes it cross once in the positive sense. A pole does the opposite: near a pole
the function is large, and the image sweeps around the origin in the negative
sense. Multiplicity multiplies the effect, so a double zero adds two turns.

Read backwards, the identity is a counting device. If you can draw the image
curve, or compute how its argument changes, you learn how many zeros lie inside
without solving for them. That is how the principle is used in practice, and it
is why it appears in root-location arguments in engineering as well as in
existence proofs in analysis.

### The symbols

$f$ is the function, meromorphic inside $\gamma$; $z$ traces the contour;
$\Delta\arg f$ is an accumulated change of argument, not a principal value, so it
is a real number that can be any integer multiple of $2\pi$. $Z$ and $P$ are
non-negative integers counting zeros and poles with multiplicity. “Meromorphic”
means analytic except at isolated poles. The winding number of the image about
the origin is $\Delta\arg f$ divided by $2\pi$.

### The discovery

The principle is Cauchy’s, and it is the geometric reading of his residue
calculus. Rouché’s theorem, proved in the 1860s, turned it into a practical test
for counting zeros by comparing two functions on a contour. In the twentieth
century the same winding count became the Nyquist criterion for feedback
stability, where the contour is a large semicircle in the right half-plane and
the question is whether an amplifier will oscillate.

These attributions need checking against primary sources before publication.

### The insight

Everything here follows from the logarithmic derivative. Writing
$\frac{d}{dz}\log f=\frac{f'}{f}$, the integral of $f'/f$ around the contour
measures the total change in $\log f$. The real part of that change is the
change in $\log|f|$, which returns to its starting value because $|f|$ is
single-valued. The imaginary part is the change in argument. So

$$
\oint_\gamma\frac{f'}{f}\,dz=\Delta\log f=i\,\Delta\arg f.
$$

On the other side, $f'/f$ has a simple pole at each zero and each pole of $f$,
with residue equal to the multiplicity, positive at a zero and negative at a
pole. The residue theorem then gives $\oint f'/f\,dz=2\pi i(Z-P)$. Comparing the
two expressions gives the principle. The whole content is that differentiating a
logarithm turns a multiplicative count into an additive one.

### The demonstration

Begin with $p(z)=z^3-1$ on the circle $|z|=2$. All three zeros, the cube roots
of unity, lie inside, and there are no poles, so the principle predicts a change
of $6\pi$: three full turns.

The prediction can be checked without evaluating $p$ anywhere. As $z$ runs
around $|z|=2$, the value $z^3$ runs three times around the circle of radius
$8$, and $p(z)=z^3-1$ runs three times around the circle of radius $8$ centred
at $-1$. That circle encloses the origin, since its centre is one unit away and
its radius is eight, so the winding number is three.

Shrink the contour to $|z|=1/2$. No zero lies inside, and the image is the
circle of radius $1/8$ centred at $-1$, which does not enclose the origin. The
argument changes by zero, matching $Z-P=0$.

A case where a zero and a pole cancel is more instructive. For
$f(z)=(z-1)/(z+1)$ on $|z|=2$, one zero and one pole lie inside, so $Z-P=0$ and
the argument must return to its starting value. The image of $|z|=2$ is the
circle with centre $5/3$ and radius $4/3$: the ends of its diameter are
$f(2)=1/3$ and $f(-2)=3$, and the origin lies outside because $5/3>4/3$. The
image curve never encircles the origin, and the count confirms what the geometry
shows.

### The significance

Rouché’s theorem follows in one step. If $|g(z)|<|f(z)|$ on $\gamma$, then $f+g$
and $f$ have the same number of zeros inside, because writing
$f+g=f(1+g/f)$ makes the factor $1+g/f$ stay inside the disk of centre $1$ and
radius $1$, so it contributes no winding.

Applied to $p(z)=z^5+3z+1$ on the unit circle, $|z^5+1|\le2$ while $|3z|=3$, so
$p$ has as many zeros inside as $3z$ does: exactly one. The other four lie
outside, and no root was computed to establish that.

In engineering the same bookkeeping becomes the Nyquist criterion: the number of
unstable closed-loop poles is read off from how many times a frequency-response
curve encircles a point. The mathematics is the argument principle, and the
application is whether a feedback loop settles or oscillates.

### The connections

**[070](#w070)**, the roots of unity, supplies the cleanest example: $z^n-1$ has
$n$ zeros inside any circle larger than one, and its image winds $n$ times.
**[071](#w071)**, the complex logarithm, is where the $2\pi$ comes from, since
the argument is the imaginary part of a logarithm and each zero adds one period
of it. **[076](#w076)**, the residue theorem, is the tool that converts the
count into an integral of $f'/f$.

### The reflection

The principle is an exact correspondence between a discrete count and a
continuous motion. It does not estimate the number of roots; it computes it.
What makes that possible is that the argument cannot change by a fraction of a
turn while the curve avoids the origin, so the topology of the image already
contains the algebra of the zeros.
