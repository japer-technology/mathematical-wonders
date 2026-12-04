---
id: '041'
slug: angle-addition-formulas
title: Angle-addition formulas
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
  latex: \cos (a+b)=\cos a \cos b-\sin a \sin b
  source: cos(a+b)=cos a cos b-sin a sin b
  confidence: high
  notes: []
symbols:
  - symbol: a, b
    meaning: two rotation angles, real numbers, measured in radians in the analytic uses of the formula
    status: unverified
  - symbol: cos a
    meaning: the horizontal coordinate of the unit vector at angle a
    status: unverified
  - symbol: sin a
    meaning: the vertical coordinate of the unit vector at angle a
    status: unverified
  - symbol: θ
    meaning: a general rotation angle, used for the rotation matrix R of theta
    status: unverified
  - symbol: i
    meaning: the imaginary unit, used in the exponential form of the same identity
    status: unverified
connection: "adding two angles ↔ composing two rotations"
payoff: "The identity that combines two sinusoids into one with a phase shift, explaining why circuits answer at the driving frequency"
connections:
  - '040'
  - '069'
  - '167'
sources: []
status: editorial-review
accessibility:
  spoken: The cosine of a plus b equals cosine a times cosine b minus sine a times sine b, so the cosine of a combined rotation is built from the cosines and sines of the two rotations.
  equations:
    - alt: Rotating the unit vector with coordinates cosine b and sine b through angle a gives the vector with coordinates cosine a cosine b minus sine a sine b, and sine a cosine b plus cosine a sine b, which are the cosine and sine of a plus b.
      note: the rotation derivation of both addition formulas
    - alt: The cosine of twice a equals cosine squared a minus sine squared a, which equals one minus twice sine squared a.
      note: the double-angle specialisation
  status: auto
editorial:
  imported: false
  word_count: 1229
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
    - the route from chord tables to the modern function form needs a historian's check before the discovery section leaves draft
    - the attribution of the first published sine and cosine addition rules awaits a check against the sources the entry names; the Ptolemy and Euler ends are now verified against ptolemy1984 and euler1748
    - the claim about amplitude-modulation sidebands should be confirmed against a radio-engineering source
    - claims c2 and c5, the rotation-matrix reading and the single-sinusoid rewriting, lack bibliography sources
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

Set $a=0.4$ and $b=1.1$ radians. The cosine of $a$ is $0.921061$ and the cosine
of $b$ is $0.453596$, so adding the two cosines gives $1.374657$; the cosine of
$a+b=1.5$ is $0.070737$. The naive rule is not slightly wrong but wrong by a
factor of nineteen, and on the other side of zero. Something must govern the
combination all the same, because turning a plane through $a$ and then through
$b$ is a single turn through $a+b$, with a single cosine. The formula is the
bookkeeping of that composition.

### The expression

This is an identity in two variables, one of a family of four that also covers
$\sin(a+b)$, $\cos(a-b)$ and $\sin(a-b)$. Its right-hand side is a sum of two
products, each pairing one part of the first rotation with one part of the
second. The cosine of a sum does not use the cosines alone; it uses the full
coordinate pair of each angle, with opposite signs, while the companion formula
for the sine uses the same products with a plus between them.

The identity holds for all real $a$ and $b$, and any consistent angular unit
works, though the calculus built on it assumes radians. It is a relation rather
than a definition: it says how the cosine of a sum is assembled, not what
$\cos a$ is by itself.

### The meaning

Turning by $a$ and then by $b$ is the same as turning by $a+b$. The formula is
what that sentence becomes when rotations are written as coordinates: multiply
the two rotation matrices, and the top-left entry of the product is
$\cos a\cos b-\sin a\sin b$, which must therefore be $\cos(a+b)$. Addition of
angles is multiplication of rotations, and the identity is the visible arithmetic
of that fact.

A second reading runs the other way. Rearranged, the formula turns a product into
a sum: $\cos a\cos b$ is half of $\cos(a-b)+\cos(a+b)$. Multiplying two
oscillations therefore produces rates at their sum and their difference, which is
why a modulated radio signal occupies a band rather than a single frequency.

### The symbols

$a$ and $b$ are angles, not points: real numbers whose size is the amount of
rotation. $\cos a$ and $\sin a$ are the horizontal and vertical coordinates of
the unit vector at angle $a$, so the pair $(\cos a,\ \sin a)$ is a point on the
unit circle. $\theta$ is a general rotation angle, used for the matrix
$R(\theta)$. $i$ is the imaginary unit, which appears when the identity is
written as a law of exponents. The front-matter table lists each of these with
the status the entry can defend.

### The discovery

The substance is ancient and the written form is modern, which makes discovery
unusually slippery here. In the chord-table tradition running from Greek
astronomy through Indian and Islamic astronomy to the Latin West, astronomers
needed exactly this rule to compute one table entry from entries already known.
Ptolemy’s second-century chord constructions contain relations equivalent to the
difference formula, though stated for chords rather than sines and cosines.

The algebraic shape on display belongs to the eighteenth-century calculus of
functions, when sine and cosine became functions of a real variable rather than
lengths in a diagram. The proof by rotation is later still: for a thousand years
the rule was a computational device before it was explained as a statement about
composition. The priority chain awaits a check against the sources the entry names, which this entry does
not yet have.

### The insight

The mechanism is that the map sending an angle to its rotation is a homomorphism:
rotating by $a$ and then by $b$ is rotating by $a+b$. Once that is granted the
identity is forced, because a rotation matrix has only two independent entries
and the product of two of them is again a rotation matrix. No triangle is needed.

The rest of the subject follows from this one fact. Setting $b=a$ gives the
double-angle formulas. Setting $b=-a$ gives $\cos 0=1$ on the left and
$\cos^{2}a+\sin^{2}a$ on the right, which is the Pythagorean identity.
Forming the difference quotient for the cosine, with the limits
$(\cos h-1)/h\to0$ and $(\sin h)/h\to1$, gives the derivative of the cosine.

### The demonstration

Rotate the unit vector $u=(\cos b,\ \sin b)$ through $a$. A rotation through $a$
sends $(x,y)$ to $(x\cos a-y\sin a,\ x\sin a+y\cos a)$, so

$$
u \mapsto (\cos a\cos b-\sin a\sin b,\ \sin a\cos b+\cos a\sin b).
$$

The result is the unit vector at angle $a+b$, so its first coordinate is
$\cos(a+b)$ and its second is $\sin(a+b)$; reading them off gives the identity
and its sine companion at once. The derivation uses only the definition of
rotation and the definition of the functions as coordinates.

Numbers test it. With $a=0.4$ and $b=1.1$, the product $\cos a\cos b$ is
$0.417790$ and $\sin a\sin b$ is $0.347053$, whose difference $0.070737$ matches
$\cos 1.5$ to six decimal places. The companion formula gives
$0.389418\times0.453596+0.921061\times0.891207=0.997495$, which is $\sin 1.5$.

Two specialisations show how much the identity carries:

$$
\cos 2a=\cos^{2}a-\sin^{2}a=1-2\sin^{2}a,
$$

and at $a=0.4$ both forms give $0.696707$. At $b=\pi/2$ the formula reads
$\cos(a+\pi/2)=-\sin a$, the quarter turn that converts a cosine into a sine.

### The significance

The formula makes a single frequency survive a linear system. A combination
$A\cos\omega t+B\sin\omega t$ rewrites as one sinusoid $R\cos(\omega t-\phi)$
with $R=\sqrt{A^{2}+B^{2}}$, which is this identity read from right to left. That
is why an AC circuit driven at one frequency responds at that frequency, with a
phase that can be carried as a complex number.

The product form has a matching consequence. Amplitude modulation of a carrier at
$f_{c}$ by a tone at $f_{m}$ puts power at $f_{c}-f_{m}$ and $f_{c}+f_{m}$ and
none at the carrier, because a product of two sinusoids is a sum at the sum and
difference frequencies.

### The connections

**[040](#w040)**, the Pythagorean identity, is the case $b=-a$: the cosine of
zero is one, and the right-hand side collapses to $\cos^{2}a+\sin^{2}a$.
**[069](#w069)**, De Moivre’s theorem, is the iterated form, since multiplying
$n$ factors of $\cos\theta+i\sin\theta$ applies this rule $n-1$ times and leaves
$\cos n\theta+i\sin n\theta$. **[167](#w167)**, the Fourier transform, rests on
the product-to-sum reading: a product of sinusoids decomposes into a sum at
shifted frequencies, which is why convolution in one domain becomes
multiplication in the other.

### The reflection

The formula is not a curiosity about angles. It is the multiplication table of
the circle, and every technique that treats an oscillation as an object — Fourier
series, impedance, modulation — is using it, usually without writing it down. The
minus sign records that a rotation has an orientation, and that composing two of
them adds the orientations.
