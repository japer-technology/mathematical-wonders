---
id: '191'
slug: mandelbrot-set
title: Mandelbrot set
part:
  numeral: XII
  slug: differential-equations
  title: Differential Equations, Nonlinearity & Chaos
discipline: differential equations
themes:
  - differential-equations
  - dynamics
  - chaos
expression:
  kind: math
  latex: z_{n+1}=z_{n}^{2}+c
  source: zₙ₊₁=zₙ²+c
  confidence: high
  notes: []
symbols:
  - symbol: z_n
    meaning: the nth iterate of the quadratic map, a complex number
    status: unverified
  - symbol: c
    meaning: a complex parameter, and the point of the parameter plane being classified
    status: unverified
  - symbol: n
    meaning: the iteration count, starting at zero
    status: unverified
  - symbol: M
    meaning: the Mandelbrot set, the set of parameters c for which the orbit of zero stays bounded
    status: unverified
  - symbol: z^*
    meaning: a fixed point of the map for a given c, solving z equals z squared plus c
    status: unverified
  - symbol: θ
    meaning: the angle parameter tracing the boundary of the main cardioid
    status: unverified
connection: "one quadratic rule ↔ a parameter plane with borders that never straighten"
connections:
  - '187'
  - '190'
  - '132'
sources: []
status: draft
accessibility:
  spoken: Each new value of z is the previous value squared plus the constant c, and the set is made of those c for which this never runs away.
  equations:
    - alt: The absolute value of z squared plus c is at least the square of the absolute value of z minus the absolute value of c, which is at least the square of the absolute value of z minus two, and that exceeds the absolute value of z when z is outside the disc of radius two.
      note: the escape lemma, showing that a modulus above two forces divergence
    - alt: z star equals one minus the square root of one minus four c, all divided by two.
      note: the fixed point of the map for a given c, from which the multiplier is read
    - alt: c of theta equals e to the power i theta divided by two, minus e to the power two i theta divided by four.
      note: traces the boundary of the main cardioid, where the fixed point multiplier has modulus one
  status: auto
editorial:
  imported: false
  word_count: 1075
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
    - the attribution of the earliest computer pictures needs a primary check; the claims about Douady, Hubbard and Shishikura await a check against the recorded works
    - the current status of the MLC conjecture needs checking against the latest literature before the entry advances
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Probably the most reproduced image in mathematics is not a picture of one solution. It
is a picture of every solution at once. Each point $c$ in the plane stands for a
different equation, $z\mapsto z^2+c$, and the point is drawn according to what the
orbit of zero does there: remain bounded, or escape. The result has fjords, filaments
and miniature copies of itself, and no formula for its edge.

Compression is the point. One line of arithmetic, applied repeatedly to complex
numbers, encodes an infinite catalogue of dynamical behaviour, and the boundary
between escape and confinement is exactly where that behaviour changes.

### The expression

The equation is a difference equation, iterated rather than solved. $z_n$ and $c$ are
complex numbers, $n$ counts steps from zero, and the convention is $z_0=0$. The set
consists of those $c$ for which the sequence stays bounded.

Testing one starting point would be arbitrary except that $0$ is the critical point,
where the derivative $2z$ vanishes. A theorem of the subject states that the critical
orbit stays bounded exactly when the filled Julia set of $z^2+c$ is connected. So a
single test on zero classifies the whole family, and the picture is a statement about
connectivity rather than about any one trajectory.

### The meaning

Keep two planes apart. In the $z$-plane, a fixed $c$ gives a dynamical system and its
orbits. In the $c$-plane, each point is a different system, so the set is a catalogue
of what systems do. A point inside belongs to some region where an attracting cycle
exists; a point outside escapes.

The bulbs hanging off the body are not ornament. Each is a parameter region in which
some period is attracting, and a boundary is where that attraction is lost. Reading
the picture is reading a classification.

### The symbols

$z_n$ is the nth iterate, a complex number. $c$ is the parameter, also complex, and
it is the point being classified. $n$ runs from zero upward. The set is usually
written $M$, and membership means the orbit of zero is bounded, equivalently that the
filled Julia set is connected. The multiplier of a fixed point $z^*$ is $2z^*$, the
derivative there; its modulus decides whether the fixed point attracts. The escape
radius two is not a convention but a consequence of the arithmetic.

### The discovery

Benoit Mandelbrot studied the set in 1980 and gave it a place in a programme about
scale-invariant geometry. The name came later, and the mathematics that made the
picture rigorous came from Adrien Douady and John Hubbard, whose 1982 work proved the
set connected and described its complement.

Earlier computer plots exist, and the attribution of the first picture is unsettled;
this part of the account needs checking before it is published as history. What is not
in doubt is the shift the picture caused: a parameter plane became a visible object.

### The insight

The escape lemma does the work. Suppose $|c|\le2$ and $|z|>2$. Then

$$
|z^2+c|\ge|z|^2-|c|\ge|z|^2-2>|z|,
$$

because $|z|^2-2>|z|$ whenever $|z|>2$. Once an orbit leaves the disc of radius two
it never returns, and its modulus grows at least as fast as the square at each step.

That gives a finite test: iterate until either the modulus exceeds two, which settles
the question, or a preset number of steps passes without escape. The whole set lies in
the disc $|c|\le2$, and every image of it is produced by testing that one inequality.

The second mechanism is the multiplier. A fixed point attracts when $|2z^*|<1$, and
the boundary of that condition carves out the main body of the set. The bulbs are the
same argument applied to cycles of higher period.

### The demonstration

Escape first. For $c=1$ the orbit is $0,1,2,5,26,677,\ldots$: it reaches modulus two
at the second step, passes it at the third, and diverges immediately. For $c=0.3$
escape happens at step 12; for $c=0.26$ it takes 30 steps, the first hint that the
boundary near $c=1/4$ is delicate.

Confinement next. For $c=0$ the orbit is fixed at zero. For $c=-1$ it cycles
$0,-1,0$. For $c=i$ it cycles $-1+i,-i,-1+i$. None escapes, and each belongs to a
small region of the picture.

Now the main cardioid. Solve $z=z^2+c$ for the fixed point, taking the branch that
tends to zero as $c$ does:

$$
z^*=\frac{1-\sqrt{1-4c}}{2}.
$$

The multiplier is $2z^*$, so the fixed point attracts when $|2z^*|<1$. That inequality
is the interior of a cardioid, traced by

$$
c(\theta)=\frac{e^{i\theta}}{2}-\frac{e^{2i\theta}}{4}.
$$

At $\theta=0$ this gives $c=1/4$, where the multiplier is $+1$. At $\theta=\pi$ it
gives $c=-3/4$, where the multiplier is $-1$, and that is the point where the
period-two bulb attaches. At $c=-1/2$ the multiplier is $-0.732$, of modulus $0.732$,
so the fixed point still attracts.

Finally the period-two bulb. Its cycle points satisfy $z^2+z+1+c=0$, so their product
is $1+c$ and the multiplier of the cycle is $4(1+c)$. The cycle attracts when
$|4(1+c)|<1$, which is the disc $|c+1|<1/4$. At its centre, $c=-1$, the orbit is
exactly $0,-1,0$ with multiplier zero, as stable as a cycle gets.

### The significance

Two rigorous results stand out, and it matters which is which. Connectedness is a
theorem: Douady and Hubbard proved the set is connected, by building a conformal map
from its complement to the exterior of the unit disc. The boundary has Hausdorff
dimension two, a theorem of Mitsuhiro Shishikura. Whether the set is locally connected
— the MLC conjecture — is not settled, and should not be described as though it were.

The practical legacy is the escape-time algorithm, an early and influential use of
iteration count as colour, and the visual vocabulary of fractal geometry that followed
the pictures into other sciences.

### The connections

**[187](#w187)** gives the logistic map, which is the real slice of this family under
$c=r(2-r)/4$: the parameter $r=4$ corresponds to $c=-2$, and $r=0$ to $c=0$.
**[190](#w190)** places the period-doubling cascade on the real axis, where it
accumulates at $c\approx-1.401155$. **[132](#w132)** states the Jordan curve theorem,
which draws the inside/outside distinction for a simple closed curve; the boundary
here does separate the plane, but it is not a curve in that sense, and whether it is
locally connected is the open question above.

### The reflection

The set is fixed by one inequality and one iteration. What remains open is not its
definition but its local geometry: the boundary separates the plane, and nobody has
settled whether it does so at every scale in the manner a curve would.
