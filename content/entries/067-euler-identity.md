---
id: '067'
slug: euler-identity
title: Euler’s identity
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
  - constants
  - rotation
  - exponential
expression:
  kind: math
  latex: 'e^{i\pi}+1=0'
  source: 'e^{iπ}+1=0'
  confidence: high
  notes:
    - verbatim conversion of the author’s notation
symbols:
  - symbol: e
    meaning: Euler’s number, the base of the natural exponential, about 2.71828
    status: verified
  - symbol: i
    meaning: the imaginary unit, defined by i² = −1
    status: verified
  - symbol: π
    meaning: the circle constant, the ratio of circumference to diameter
    status: verified
  - symbol: '1'
    meaning: the multiplicative identity
    status: verified
  - symbol: '0'
    meaning: the additive identity
    status: verified
connection: "e, i, π, 1 and 0 ↔ one relation"
payoff: "The concentrated special case: one line where five foundational constants meet"
connections:
  - '066'
  - '068'
  - '069'
  - '070'
sources:
  - euler1748
  - cotes1714
  - wells1988
  - kasner1940
status: editorial-review
accessibility:
  spoken: e to the power i pi, plus one, equals zero.
  equations:
    - alt: "e to the power i x equals the sum from n equals zero to infinity of i x to the power n over n factorial, which separates into the series for cosine plus i times the series for sine"
      note: describes the additional display inside this entry
  status: auto
editorial:
  imported: false
  word_count: 1086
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
    - the Peirce quotation is reported at second hand and needs a primary source before publication
    - "'five fundamental constants' is rhetorical: 1 and 0 are identities, not measured constants. The text says so explicitly; check the author is content with that correction"
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---

### The wonder

Five symbols that were discovered separately, centuries apart, in different
branches of inquiry, meet in one line and cancel each other out. The number $e$
grew out of compound interest and the calculus of growth. The number $i$ was
invented to solve equations that had no solutions. The number $\pi$ was the
oldest of them, measured in rope and clay before it was ever written as a
symbol. Add one and you get nothing at all. The identity is not a coincidence and
not quite a discovery either: it is what happens when you ask what raising a
number to an imaginary power could possibly mean, and then answer the question
honestly.

### The expression

It is the special case $x=\pi$ of Euler’s formula
$e^{ix}=\cos x+i\sin x$. Substitute $\pi$ and the sine vanishes, the cosine
becomes $-1$, and the exponential turns into a statement about the two
identities of arithmetic.

### The meaning

Raising $e$ to a real power is a story about growth: $e^{x}$ is the function
whose rate of change equals its value. Raising $e$ to an imaginary power is a
story about turning. As $x$ increases, $e^{ix}$ walks around the unit circle in
the complex plane, starting at $1$ and moving anticlockwise. At $x=\pi$ it has
walked exactly halfway round and arrived at $-1$.

So the identity is not a numerical curiosity. Its force is concentration: one
growth constant, one circle constant, one invented unit and the two identities
of arithmetic, all in one line, meeting at the moment the walk is halfway
round. That growth and rotation are two faces of one operation is the lesson of
**[066](#w066)**; here only the meeting of the five matters.

### The symbols

$e$ is Euler’s number, approximately $2.71828$, defined as the limit of
$(1+1/n)^n$ and characterised as the base for which the exponential is its own
derivative. $i$ is the imaginary unit, a formal object with $i^2=-1$. $\pi$ is
the ratio of a circle’s circumference to its diameter, approximately $3.14159$.
$1$ and $0$ are the multiplicative and additive identities.

A note on the famous description of the identity as joining "five fundamental
constants": $1$ and $0$ are not constants in the sense that $e$ and $\pi$ are.
They are the two identities that make arithmetic work, and $i$ is a formal unit,
not a measured quantity. The line is beautiful for its compression, not because
it unites five equally weighty discoveries.

### The discovery

Euler’s formula appears in the *Introductio in analysin infinitorum* of 1748,
where Euler expands $e^{ix}$ and $e^{-ix}$ in series and reads the trigonometric
functions off the sums. He did not write the identity in the form above. The
compact arrangement $e^{i\pi}+1=0$ is a later, pedagogical presentation of a
corollary; the substance is the formula.

Euler was not quite first to the underlying relation. Roger Cotes, in
*Logometria* (1714), had already observed that
$\log(\cos\theta+i\sin\theta)=i\theta$ — the same circle, entered from the
logarithm side. What Euler supplied was the general and usable form, together
with the machinery that made complex exponentials ordinary working tools.

The reputation of the identity is modern. In 1988 David Wells asked the readers
of *The Mathematical Intelligencer* to rank twenty-four famous theorems by
beauty; this one came first. The ranking is a survey of taste, not a measurement,
but it recorded something real: mathematicians find compression beautiful.

### The insight

The exponential is the unique function with $f'=f$ and $f(0)=1$. Rotation by an
angle also has a generator — a first-order change that, repeated infinitesimally,
produces the rotation. In the complex plane that generator is multiplication by
$i$. Two functions with the same infinitesimal behaviour and the same starting
value must be the same function. That is the whole content of the formula: the
exponential of an imaginary number is rotation because rotation is what the
equation $f'=if$ describes.

Once you see it, the identity is a tautology dressed for a wedding. That is
precisely why it is worth looking at: the wedding clothes are two thousand years
of separate mathematics. The rotation machinery that earns the tautology is
**[066](#w066)**’s work; on display here is only the guest list.

### The demonstration

Write the exponential as a power series and separate the terms with and without
an $i$:

$$
e^{ix}=\sum_{n=0}^{\infty}\frac{(ix)^n}{n!}
=\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots\right)
+i\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\right)
$$

The two brackets are the Maclaurin series for $\cos x$ and $\sin x$. So
$e^{ix}=\cos x+i\sin x$, and at $x=\pi$ the cosine is $-1$ and the sine is $0$.

The series converge for every complex $x$, so nothing here depends on a picture
of the plane. The picture is a consequence, not an assumption.

### The significance

Complex exponentials are the working language of oscillation, but that working
life belongs to the general formula rather than its special case; **[066](#w066)**
is where the machinery is put to work. The catalogue that follows is the
formula’s achievement. An alternating current is a rotating phasor; a radio
signal is a complex exponential; the
stationary states of a quantum system evolve by multiplying by $e^{-iEt/\hbar}$.
Fourier analysis, control theory, signal processing and quantum mechanics all
become tractable because differentiation acts on $e^{i\omega t}$ by simple
multiplication.

The identity itself changes nothing. Its importance is diagnostic: it marks the
point where arithmetic, geometry, and analysis were found to be one subject.

### The connections

It is a special case of **[066](#w066)**, Euler’s formula, and it is the reason
**[068](#w068)** — the polar representation of complex numbers — is useful.
**[069](#w069)**, De Moivre’s theorem, is the same rotation statement restricted
to integer multiples; **[070](#w070)**, the roots of unity, is what rotation does
when it must return to where it began.

### The reflection

A reported remark of Benjamin Peirce, after proving the identity to a class, was
that it is "absolutely paradoxical; we cannot understand it, and we don’t know
what it means, but we have proved it". The honest position is less mystical: we
know exactly what it means. What it defeats is not understanding but the
expectation that such different things — growth, circles, and the square root of
minus one — should have anything to do with one another.
