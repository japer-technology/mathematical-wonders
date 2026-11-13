// Pandoc template: markdown -> typst -> PDF.
// The paths are relative to the generated file in build/typst/, which is why
// the import climbs two directories to reach design/theme.typ.
#import "../../design/theme.typ": book

#book(
  (
    title: "256 Mathematical Wonders",
    subtitle: "Beautiful connections that reveal how mathematics, information and reality fit together",
    short-title: "256 Mathematical Wonders",
    author: "Eric Mourant +AI",
    edition: "First edition",
    year: "2026",
    rights: "All rights reserved.",
    isbn: "",
    publisher: "",
    language: "en",
    description: "A curated journey through 256 mathematical expressions, principles and constructions, tracing what they say, why they were discovered, and how they connect to one another.",
    paper: (width: 156mm, height: 234mm),
    margin: (
      inside: 22mm,
      outside: 18mm,
      top: 20mm,
      bottom: 22mm,
    ),
    font-size: 10pt,
    leading: 0.62em,
  ),
  [
= V. Complex Numbers & Complex Analysis
<part-v>
The invention of the imaginary unit enlarged the number system and unexpectedly unified rotation, oscillation, exponentials and geometry. Complex analysis then revealed a world far more rigid and elegant than real-variable calculus.

== 067. Euler's identity
<w067>
#figure($ e^(i pi) + 1 = 0 $, alt: "e to the power i pi, plus one, equals zero.", supplement: none)

=== The wonder
<the-wonder>
Five symbols that were discovered separately, centuries apart, in different branches of inquiry, meet in one line and cancel each other out. The number $e$ grew out of compound interest and the calculus of growth. The number $i$ was invented to solve equations that had no solutions. The number $pi$ was the oldest of them, measured in rope and clay before it was ever written as a symbol. Add one and you get nothing at all. The identity is not a coincidence and not quite a discovery either: it is what happens when you ask what raising a number to an imaginary power could possibly mean, and then answer the question honestly.

=== The expression
<the-expression>
It is the special case $x = pi$ of Euler's formula $e^(i x) = cos x + i sin x$. Substitute $pi$ and the sine vanishes, the cosine becomes $- 1$, and the exponential turns into a statement about the two identities of arithmetic.

=== The meaning
<the-meaning>
Raising $e$ to a real power is a story about growth: $e^x$ is the function whose rate of change equals its value. Raising $e$ to an imaginary power is a story about turning. As $x$ increases, $e^(i x)$ walks around the unit circle in the complex plane, starting at $1$ and moving anticlockwise. At $x = pi$ it has walked exactly halfway round and arrived at $- 1$.

So the identity is not a numerical curiosity. It is a statement that exponential growth and rotation are the same operation viewed in different directions: the real part of the exponent pushes you outward, the imaginary part carries you around.

=== The symbols
<the-symbols>
$e$ is Euler's number, approximately $2.71828$, defined as the limit of $\(1 + 1\/n\)^n$ and characterised as the base for which the exponential is its own derivative. $i$ is the imaginary unit, a formal object with $i^2 = - 1$. $pi$ is the ratio of a circle's circumference to its diameter, approximately $3.14159$. $1$ and $0$ are the multiplicative and additive identities.

A note on the famous description of the identity as joining "five fundamental constants": $1$ and $0$ are not constants in the sense that $e$ and $pi$ are. They are the two identities that make arithmetic work, and $i$ is a formal unit, not a measured quantity. The line is beautiful for its compression, not because it unites five equally weighty discoveries.

=== The discovery
<the-discovery>
Euler's formula appears in the #emph[Introductio in analysin infinitorum] of 1748, where Euler expands $e^(i x)$ and $e^(- i x)$ in series and reads the trigonometric functions off the sums. He did not write the identity in the form above. The compact arrangement $e^(i pi) + 1 = 0$ is a later, pedagogical presentation of a corollary; the substance is the formula.

Euler was not quite first to the underlying relation. Roger Cotes, in #emph[Logometria] (1714), had already observed that $log\(cos theta + i sin theta\)= i theta$ --- the same circle, entered from the logarithm side. What Euler supplied was the general and usable form, together with the machinery that made complex exponentials ordinary working tools.

The reputation of the identity is modern. In 1988 David Wells asked the readers of #emph[The Mathematical Intelligencer] to rank twenty-four famous theorems by beauty; this one came first. The ranking is a survey of taste, not a measurement, but it recorded something real: mathematicians find compression beautiful.

=== The insight
<the-insight>
The exponential is the unique function with $f' = f$ and $f\(0\)= 1$. Rotation by an angle also has a generator --- a first-order change that, repeated infinitesimally, produces the rotation. In the complex plane that generator is multiplication by $i$. Two functions with the same infinitesimal behaviour and the same starting value must be the same function. That is the whole content of the formula: the exponential of an imaginary number is rotation because rotation is what the equation $f' = i f$ describes.

Once you see it, the identity is a tautology dressed for a wedding. That is precisely why it is worth looking at: the wedding clothes are two thousand years of separate mathematics.

=== The demonstration
<the-demonstration>
Write the exponential as a power series and separate the terms with and without an $i$:

#figure($ e^(i x) = sum_(n = 0)^oo frac(\(i x\)^n, n !) = (1 - frac(x^2, 2 !) + frac(x^4, 4 !) - dots.h.c) + i (x - frac(x^3, 3 !) + frac(x^5, 5 !) - dots.h.c) $, alt: "e to the power i x equals the sum from n equals zero to infinity of i x to the power n over n factorial, which separates into the series for cosine plus i times the series for sine", supplement: none)

The two brackets are the Maclaurin series for $cos x$ and $sin x$. So $e^(i x) = cos x + i sin x$, and at $x = pi$ the cosine is $- 1$ and the sine is $0$.

The series converge for every complex $x$, so nothing here depends on a picture of the plane. The picture is a consequence, not an assumption.

=== The significance
<the-significance>
Complex exponentials are the working language of oscillation. An alternating current is a rotating phasor; a radio signal is a complex exponential; the stationary states of a quantum system evolve by multiplying by $e^(- i E t\/ℏ)$. Fourier analysis, control theory, signal processing and quantum mechanics all become tractable because differentiation acts on $e^(i omega t)$ by simple multiplication.

The identity itself changes nothing. Its importance is diagnostic: it marks the point where arithmetic, geometry, and analysis were found to be one subject.

=== The connections
<the-connections>
It is a special case of #strong[066], Euler's formula, and it is the reason #strong[068] --- the polar representation of complex numbers --- is useful. #strong[069], De Moivre's theorem, is the same rotation statement restricted to integer multiples; #strong[070], the roots of unity, is what rotation does when it must return to where it began.

=== The reflection
<the-reflection>
A reported remark of Benjamin Peirce, after proving the identity to a class, was that it is "absolutely paradoxical; we cannot understand it, and we don't know what it means, but we have proved it". The honest position is less mystical: we know exactly what it means. What it defeats is not understanding but the expectation that such different things --- growth, circles, and the square root of minus one --- should have anything to do with one another.

],
)
