---
id: '151'
slug: normal-distribution
title: Normal distribution
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
  - probability
  - statistics
expression:
  kind: math
  latex: f(x)=1/(\sigma \sqrt{2\pi}) e^{-(x-\mu)^{2}/(2\sigma ^{2})}
  source: f(x)=1/(σ√(2π)) e^{-(x-μ)²/(2σ²)}
  confidence: high
  notes: []
symbols:
  - symbol: f
    meaning: the probability density function of the distribution
    status: unverified
  - symbol: x
    meaning: a real argument of the density
    status: unverified
  - symbol: μ
    meaning: the mean, which is also the median and the mode
    status: unverified
  - symbol: σ
    meaning: the standard deviation, a positive scale parameter
    status: unverified
  - symbol: σ²
    meaning: the variance of the distribution
    status: unverified
  - symbol: π
    meaning: the ratio of a circle’s circumference to its diameter
    status: unverified
  - symbol: e
    meaning: the base of natural logarithms
    status: unverified
  - symbol: Z
    meaning: the standardised variable, X minus μ divided by σ, which has mean zero and variance one
    status: unverified
connection: "a sum of small independent effects ↔ a bell-shaped density"
connections:
  - '062'
  - '149'
  - '153'
sources: []
status: draft
accessibility:
  spoken: The density at x is one over sigma times the square root of two pi, multiplied by e to the power minus x minus mu squared, divided by two sigma squared.
  equations:
    - alt: I squared equals the double integral of e to the minus x squared plus y squared over two, which in polar coordinates becomes the integral from zero to two pi of the integral from zero to infinity of e to the minus r squared over two times r, and this equals two pi.
      note: the polar-coordinate evaluation of the normalising integral
  status: auto
editorial:
  imported: false
  word_count: 1090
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
    - the attributions to de Moivre, Laplace, Gauss and the later spread of the name normal await a check against the recorded works
    - the claim that the Gaussian is the only stable law with finite variance is stated without its proof
    - an independent probability review is required for the polar-coordinate argument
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

The function $e^{-x^{2}}$ has no elementary antiderivative. Every integral of
it between finite limits has to be computed numerically. Yet its integral over
the whole real line is exactly √π, and adding a factor of one half in the
exponent gives √(2π). That constant is not a convention chosen for
convenience; it is forced, and the argument needs a step into two dimensions.
The same function, shifted and stretched by two parameters, is the density
that measurement errors and sample averages approach, and the reason they
approach it is a theorem about sums.

### The expression

The display is a probability density, not a probability. A probability is an
integral of the density over an interval:
$P(a\le X\le b)=\int_{a}^{b}f(x)\,dx$. The parameters are a location μ and a
scale σ > 0.

Each part does a job. The exponent $-(x-\mu)^{2}/(2\sigma^{2})$ measures
squared distance from the centre in units of σ, so the curve is the same shape
for every choice of parameters, shifted by μ and stretched horizontally by σ.
The constant $1/(\sigma\sqrt{2\pi})$ makes the total area equal to one, which
is the requirement for a density. There is no elementary formula for the
cumulative distribution, which is why tables exist and why statements are made
in multiples of σ.

### The meaning

The quadratic exponent is the whole story. A linear exponent would give an
exponential distribution, with a sharp edge at its lowest value; a quartic
would give tails too thin to survive as a model of error. The square produces
a curve with no edge, a finite variance, and tails that thin out quickly but
never vanish.

Standardising, $Z=(X-\mu)/\sigma$, puts every member of the family onto one
curve. The familiar rule that about 68 per cent of the mass lies within one
standard deviation, 95 per cent within two and 99.7 per cent within three is
then a property of that single curve. It is a statement about the density, not
a law of nature, and it is only as good as the assumption that the data come
from the family.

### The symbols

f is the density; x is its real argument. μ is the mean, and for this
distribution also the median and the mode. σ is the standard deviation and σ²
the variance. π and e are the usual constants. Z is the standardised variable,
with mean 0 and variance 1, and its density is usually written φ with
cumulative distribution Φ.

### The discovery

De Moivre found the curve in 1733 as an approximation to the binomial, in work
on games of chance, and folded it into a later edition of his book rather than
announcing a new law of error. Laplace generalised it in the 1810s into a
limit theorem for sums of small errors, which is the central limit theorem in
its first form. Gauss gave it lasting use in 1809, in the least-squares
estimation of astronomical orbits.

The name “normal” is a nineteenth-century label, and the curve was in use
before Gauss, whose name attached to it through the method rather than the
discovery. Nineteenth-century writers then applied it to human measurements,
which is an empirical claim about particular data and not a theorem. These
attributions await a check against the recorded works before the paragraph can stand as
history.

### The insight

Two mechanisms hold the family together, one algebraic and one analytic.

The algebraic one is that squaring turns a product into a sum. To integrate
$e^{-x^{2}}$ you square the integral; the square becomes a double integral of
$e^{-(x^{2}+y^{2})}$, and polar coordinates turn the exponent into a single
variable. The constant √(2π) comes from the angular integral.

The analytic one is stability. The Fourier transform of a Gaussian is a
Gaussian, so convolving two of them gives another, and averaging keeps the
family closed. The central limit theorem says that among distributions with
finite variance this is the only shape with that property, so any sum of small
independent contributions is driven towards it.

### The demonstration

Evaluate the normalising constant. Let
$I=\int_{-\infty}^{\infty}e^{-x^{2}/2}\,dx$. Then

$$
I^{2}=\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}e^{-(x^{2}+y^{2})/2}\,dx\,dy
=\int_{0}^{2\pi}\int_{0}^{\infty}e^{-r^{2}/2}\,r\,dr\,d\theta
=2\pi .
$$

The radial integral is $\int_{0}^{\infty}re^{-r^{2}/2}dr=1$ and the angular
integral contributes 2π, so $I=\sqrt{2\pi}$. Dividing by $\sigma\sqrt{2\pi}$
therefore makes the density integrate to one: the substitution
$x=\mu+\sigma z$ turns $\int f(x)\,dx$ into
$\frac{1}{\sqrt{2\pi}}\int e^{-z^{2}/2}dz=1$.

The same computation produces the tail figures. Integrating the standard
density from −1 to 1 gives 0.6827, from −2 to 2 gives 0.9545, and from −3 to 3
gives 0.9973. Numerical quadrature of the density with μ = 2 and σ = 1.5, over
twelve standard deviations either side of the mean, returns 1 to within
$10^{-12}$.

Standardisation can be checked just as directly. With μ = 2 and σ = 1.5 the
interval from 0.5 to 3.5 is exactly one standard deviation either side of the
mean, and its probability is 0.6827, the same figure as the interval from −1
to 1 for the standard normal. Two different curves, one number, because the
substitution is exact rather than approximate.

The constant also appears in the gamma function. Substituting $t=x^{2}/2$ into
the definition of $\Gamma$ gives $\Gamma(1/2)=\sqrt{\pi}$, and the normalising
constant can be written $\sqrt{2\pi}=\sqrt{2}\,\Gamma(1/2)$. The same area is
being read in two notations.

### The significance

The density is the fundamental solution of the heat equation, which is why
diffusion and measurement error share a shape, and it is the ground-state
wavefunction of the harmonic oscillator. In statistics it gives the sampling
distribution of averages, and therefore standard errors, confidence intervals,
and the t and F distributions built from ratios of normal quantities.

It is not universal. Sums of variables with infinite variance converge to
other stable laws, and data that are skewed or heavy-tailed need different
models even when a normal fit looks acceptable in the middle. The theorem
describes a limit, and a limit can be a poor guide in the tail, which is where
risk is measured.

### The connections

**[153](#w153)** states the theorem that makes the density universal, since
standardised sums of independent variables converge to it. **[149](#w149)** is
the distribution it first approximated, de Moivre’s curve being the binomial’s
limit. **[062](#w062)** contains the gamma function, whose value at one half
is the normalising constant written another way.

### The reflection

The bell curve is neither a law of nature nor a default. It is the shape that
survives averaging when the variance is finite, which is a precise condition
and a narrow one. Its authority comes from that theorem, and it stops where
the theorem’s hypotheses stop.
