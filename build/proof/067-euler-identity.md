---
title: "256 Mathematical Wonders"
subtitle: "Beautiful connections that reveal how mathematics, information and reality fit together"
short_title: "256 Mathematical Wonders"
author: "Eric Mourant +AI"
edition: "First edition"
edition_number: "1"
year: "2026"
lang: "en-AU"
publisher: ""
rights: "All rights reserved."
isbn: ""
keywords:
  - mathematics
  - history of mathematics
  - popular science
  - equations
  - philosophy of mathematics
description: "A curated journey through 256 mathematical expressions, principles and constructions, tracing what they say, why they were discovered, and how they connect to one another."
subject: "Mathematics / History & Philosophy"
toc-title: "Contents"
---

# V. Complex Numbers & Complex Analysis {#part-v}

The invention of the imaginary unit enlarged the number system and unexpectedly unified rotation, oscillation, exponentials and geometry. Complex analysis then revealed a world far more rigid and elegant than real-variable calculus.

## 067. Euler’s identity {#w067}

$$
e^{i\pi}+1=0
$$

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

So the identity is not a numerical curiosity. It is a statement that exponential
growth and rotation are the same operation viewed in different directions: the
real part of the exponent pushes you outward, the imaginary part carries you
around.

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
of separate mathematics.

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

Complex exponentials are the working language of oscillation. An alternating
current is a rotating phasor; a radio signal is a complex exponential; the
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
