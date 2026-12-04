---
id: '069'
slug: de-moivre-theorem
title: De Moivre’s theorem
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
  latex: (\cos \theta +i \sin \theta)^{n} = \cos n\theta +i \sin n\theta
  source: (cos θ+i sin θ)ⁿ = cos nθ+i sin nθ
  confidence: high
  notes: []
symbols:
  - symbol: θ
    meaning: a real angle in radians, the argument of the unit complex number on the left
    status: verified
  - symbol: n
    meaning: an integer exponent, positive on the main statement and allowed to be zero or negative
    status: verified
  - symbol: i
    meaning: the imaginary unit, with square equal to minus one
    status: verified
  - symbol: cos θ, sin θ
    meaning: the horizontal and vertical coordinates of the point of the unit circle at angle theta
    status: verified
  - symbol: cos nθ, sin nθ
    meaning: those coordinates after the angle has been multiplied by n
    status: verified
connection: "raising to a power ↔ multiplying an angle"
payoff: "A rule that turns integer powers into angle multiplication, reducing n multiplications to one"
connections:
  - '041'
  - '066'
  - '070'
sources:
- demoivre1707
- demoivre1730
status: editorial-review
accessibility:
  spoken: The quantity cosine theta plus i sine theta, raised to the power n, equals cosine n theta plus i sine n theta.
  equations:
    - alt: Expanding cosine theta plus i sine theta cubed gives cosine cubed theta minus three cosine theta sine squared theta, plus i times three cosine squared theta sine theta minus sine cubed theta.
      note: describes the binomial expansion used in the demonstration
    - alt: The square root of three plus i has modulus two and angle pi over six, so its sixth power has modulus sixty-four and angle pi, which is minus sixty-four.
      note: describes the sixth-power computation
  status: auto
editorial:
  imported: false
  word_count: 1065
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
  - the Chebyshev approximation remark needs a numerical-analysis review to confirm the error-spreading claim; the equioscillation property is the standard account
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: the 1707 note (Philosophical Transactions 25, no. 309, 2368-2371) and the 1730 Miscellanea Analytica (Lemma 1) confirmed against secondary accounts (Encyclopedia of Mathematics; Fraser, CMS 2008); bib addition proposed to complete the volume and page data for demoivre1707"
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

Expand $(\sqrt{3}+i)^6$ by the binomial theorem and you face seven terms, four
powers of $\sqrt{3}$ and a good deal of cancellation before the imaginary part
disappears. Notice instead that $\sqrt{3}+i$ has modulus $2$ and angle thirty
degrees. The sixth power has modulus $2^6$ and angle six times thirty, so it is
$64$ at a half turn, which is $-64$. The expansion and the rotation are the same
calculation, and only one of them is short. De Moivre’s theorem is the statement
that licenses the short one.

### The expression

An identity in two variables: a real angle $\theta$ and an integer $n$. The left
side raises a point of the unit circle to a whole-number power. The right side
multiplies the angle by the same $n$ and reads off the coordinates of the point
that results. It holds for every real $\theta$ when $n$ is an integer, including
$n=0$ and negative $n$.

The restriction to integers matters. If $n$ is replaced by $1/2$, the right side
gives one square root and silently omits the other, so the equality is no longer
an identity but one choice among several. The theorem is a statement about
repeated multiplication, and repetition only makes sense a whole number of times.

### The meaning

Raising a unit complex number to a power is repeating a rotation. Two rotations by
$\theta$ make a rotation by $2\theta$; $n$ of them make a rotation by $n\theta$.
The theorem says nothing more than that, in symbols, but the compression is
considerable: an operation defined by $n$ multiplications is computed by one
multiplication of angles.

The other reading is exponential. Since the unit circle is $e^{i\theta}$, the
theorem is the law of exponents restricted to integer powers,
$(e^{i\theta})^n=e^{in\theta}$. What looks like a trigonometric identity is the
the group law of the circle written out in sine and cosine — an exponential
reading that **[066](#w066)** develops in full.

### The symbols

$\theta$ is a real angle measured in radians, the argument of the unit complex
number on the left. The letter $n$ is an integer; the same $n$ appears as an
exponent on the left and as a multiplier of the angle on the right, and that
double role is the whole content of the theorem. $i$ is the imaginary unit with
$i^2=-1$. $\cos\theta$ and $\sin\theta$ are the coordinates of the point at angle
$\theta$ on the unit circle, so that $\cos\theta+i\sin\theta$ is that point. Read
from right to left, the identity says that the point at angle $n\theta$ is the
$n$-th power of the point at angle $\theta$.

### The discovery

Abraham De Moivre was a French Protestant exile working in London, and the result
carries his name because he published it first, not because he was the only person
to see it. The formula for integer powers appears in a note of 1707 and again, in
more developed form, in his *Miscellanea Analytica* of 1730. He used it to express
$\cos n\theta$ as a polynomial in $\cos\theta$ and to attack equations of high
degree, which was the practical business of the period.

Euler’s formula of 1748 — **[066](#w066)** — absorbed the theorem into a larger
statement about
exponentials, from which it follows in one line. The name “De Moivre’s theorem”
is a later convention, and the publication history is less tidy than the
textbook version suggests. The dates in this paragraph are the conventional ones
and need checking against the sources.

### The insight

On the unit circle, multiplication adds angles. That single fact, once accepted,
makes the theorem inevitable: an $n$-fold product adds the angle $n$ times, and
there is nothing left to prove. The intellectual work is therefore not in the
proof but in the recognition that a power of a complex number is a rotation
counted $n$ times.

The theorem also explains an otherwise baffling identity among binomial
coefficients. Expand the left side and the coefficients $1,3,3,1$ appear attached
to powers of cosine and sine; the theorem asserts that this mess collapses into
two terms. The collapse is a real constraint on those coefficients, and it is what
produces the multiple-angle formulas.

### The demonstration

Expand the cube by the binomial theorem and collect real and imaginary parts.
With $c=\cos\theta$ and $s=\sin\theta$,

$$
(c+is)^3=c^3+3ic^2s-3cs^2-is^3=\left(c^3-3cs^2\right)+i\left(3c^2s-s^3\right).
$$

The theorem says the same number equals $\cos3\theta+i\sin3\theta$, so the two
parts must match. Using $s^2=1-c^2$ in the real part gives
$\cos3\theta=4c^3-3c$; using $c^2=1-s^2$ in the imaginary part gives
$\sin3\theta=3s-4s^3$. At $\theta=0.4$ radians, $4\cos^3\theta-3\cos\theta$ equals
$0.36236$ and $\cos1.2$ equals $0.36236$. The identity survives the arithmetic.

Now the sixth power. Write $\sqrt{3}+i$ in polar form: its modulus is
$\sqrt{3+1}=2$ and its angle is $\pi/6$. Hence

$$
\left(\sqrt{3}+i\right)^6=2^6e^{6i\pi/6}=64e^{i\pi}=-64.
$$

The binomial route would have produced the same answer through six powers of
$\sqrt{3}$ and a cancellation of every imaginary term. The polar route produced it
by multiplying $2$ six times and multiplying $\pi/6$ by six.

The integer condition can be tested by trying to break it. Take $n=1/2$ and
$\theta=2\pi$. The right side reads $\cos\pi+i\sin\pi=-1$, while the left side is
meant to be a square root of $e^{2\pi i}=1$. The value $-1$ is indeed a square root
of $1$, so the formula has not lied; it has silently chosen one branch. Taking
$\theta=0$ instead gives $+1$. For integer $n$ the ambiguity cancels, because
$e^{2\pi i n}=1$; for fractional $n$ it survives, and the identity becomes a
statement about one choice among several.

### The significance

The multiple-angle formulas are the first harvest. Because the expansion of
$(\cos\theta+i\sin\theta)^n$ has real part $\cos n\theta$, that cosine is a
polynomial of degree $n$ in $\cos\theta$ alone: $4x^3-3x$ for $n=3$, and
$16x^5-20x^3+5x$ for $n=5$. These are the Chebyshev polynomials, and because
they oscillate evenly between $-1$ and $1$ on that interval, truncating their
series spreads the approximation error evenly instead of piling it up at the ends.

The second harvest is roots. Set the target to one and you get **[070](#w070)**'s
roots of unity; keep the target general and the theorem still delivers. Running
the theorem backwards divides an angle by
$n$, which solves $z^n=w$ for every nonzero $w$ and produces $n$ answers rather
than one. The third is structural: the functions $e^{in\theta}$ for integer $n$
are the basis of Fourier series, and the theorem is what makes their products
behave predictably.

### The connections

**[041](#w041)**, the angle-addition formulas, is the case $n=2$ of this theorem,
obtained by expanding a product of two unit complex numbers. **[066](#w066)**,
Euler’s formula, contains the theorem as the integer case of the law of exponents.
**[070](#w070)**, the roots of unity, is the theorem read backwards: the equation
$z^n=1$ asks which angles survive multiplication by $n$ and return to a full turn.

### The reflection

The theorem is a trigonometric identity only in its clothing. Its content is that
the unit circle is a group under multiplication and that raising to a power is the
integer action on that group. Once that is seen, the multiple-angle formulas stop
being facts to remember and become the arithmetic of angles written in the
coordinates of the plane.
