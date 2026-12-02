---
id: '168'
slug: convolution-theorem
title: Convolution theorem
part:
  numeral: XI
  slug: information-computation
  title: Information & Computation
discipline: information and computation
themes:
  - information
  - computation
  - complexity
expression:
  kind: math
  latex: F{f*g}=F{f}F{g}
  source: F{f*g}=F{f}F{g}
  confidence: high
  notes: []
symbols:
  - symbol: f, g
    meaning: the two functions being combined, either of which may be a signal and the other a system’s response
    status: unverified
  - symbol: "*"
    meaning: the convolution operator, not ordinary multiplication
    status: unverified
  - symbol: τ
    meaning: the dummy integration variable that runs over the offsets between the two functions
    status: unverified
  - symbol: t
    meaning: the point at which the convolved function is evaluated
    status: unverified
  - symbol: ω
    meaning: angular frequency in radians per second, the variable of the transformed functions
    status: unverified
  - symbol: F{·}
    meaning: the Fourier transform operator applied to a function, producing a function of frequency
    status: unverified
  - symbol: h, H
    meaning: the impulse response of a linear system and its transform, the transfer function
    status: unverified
connection: "smearing in time or space ↔ multiplication in frequency"
payoff: "The trick of replacing messy smearing with one multiplication per frequency"
connections:
  - '167'
  - '169'
  - '180'
sources: []
status: editorial-review
accessibility:
  spoken: The Fourier transform of the convolution of two functions equals the product of their separate Fourier transforms.
  equations:
    - alt: The convolution of f with g at t equals the integral over the whole line of f of tau times g of t minus tau, with respect to tau.
      note: definition of convolution
    - alt: The Fourier transform of f convolved with g at angular frequency omega equals the transform of f at omega multiplied by the transform of g at omega.
      note: the convolution theorem
  status: auto
editorial:
  imported: false
  word_count: 1111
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
    - the attribution of the theorem is left deliberately unnamed, and a first-publication source is now recorded in the bibliography (dominguez2015, IEEE Pulse 6(1), 38–49)
    - the chronology basis boyer2011 is a general history and does not pin the theorem's date; dominguez2015 is now recorded in the bibliography as the better basis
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

Clap once in an empty hall and the microphone records the clap followed by a
smear of reflections. Speak a sentence in the same hall and every sound in it
is smeared the same way. The room adds nothing of its own; it applies one
fixed operation to whatever arrives. Recovering the dry signal looks like an
un-mixing problem, because each echo overlaps its neighbours.

The convolution theorem says it is not un-mixing at all. Change to frequency
and the hall’s action collapses to one complex number per frequency. Multiply,
and the whole smear is accounted for; divide, and it is gone.

### The expression

The identity relates two operations, not two numbers. Convolution combines two
functions into a third,

$$
(f*g)(t)=\int_{-\infty}^{\infty} f(\tau)\,g(t-\tau)\,d\tau,
$$

and the transform of that combination is the ordinary product of the separate
transforms,

$$
\mathcal{F}\{f*g\}(\omega)=\mathcal{F}\{f\}(\omega)\,\mathcal{F}\{g\}(\omega).
$$

Both statements hold when the two transforms exist, which absolute
integrability of $f$ and $g$ secures. Constants depend on the convention: with
$1/2\pi$ on the inverse transform, as in the previous entry, the product
formula needs no extra factor. Move that constant and a $\sqrt{2\pi}$ appears.
Nothing else changes.

### The meaning

Convolution is smear and add. Hold $g$ fixed, reverse it, slide it across $f$,
and at each offset record the total overlap. The value at $t$ mixes a whole
neighbourhood of $f$, weighted by $g$. That is why the operation is awkward:
every output depends on many inputs, and the dependence shifts as $t$ moves.

In frequency the mixing stops. Each frequency passes through unchanged in
shape, scaled by the complex number $\mathcal{F}\{g\}(\omega)$ and delayed by
its argument. Frequencies do not exchange energy. A convolution is a diagonal
operator in the Fourier basis, and the theorem states that diagonality. It is
the same structure as diagonalising a symmetric matrix, with the exponentials
playing the part of eigenvectors.

### The symbols

$f$ and $g$ are the two functions being combined; either may be a signal and
the other a system’s response. $*$ denotes convolution, not multiplication.
$\tau$ is the integration variable, a dummy offset, and $t$ is the point at
which the combined function is evaluated. $\omega$ is angular frequency.
$\mathcal{F}$ is the transform operator, so $\mathcal{F}\{f\}$ is a function
of $\omega$ while $f$ is a function of $t$. When $g$ is a system’s response to
a single impulse it is written $h$, and its transform $H(\omega)$ is the
transfer function.

### The discovery

The operation is older than its name. Sums of independent random variables
force it: if $X$ and $Y$ have densities $f$ and $g$, the density of $X+Y$ is
their convolution. Optics meets it as the blurring of an image by a finite
aperture, and differential equations meet it as the response to a distributed
source.

The theorem’s attribution is genuinely unsettled. Versions appear in
nineteenth-century work on the Laplace and Fourier transforms, and the result
was rediscovered in probability, in optics and in electrical engineering under
different names. This paragraph is **unverified for publication**: the works that would name a first publication have not yet been examined, and
the honest statement is that the result has several independent lineages.

What is not in doubt is the twentieth-century consequence. Once the transform
could be computed quickly, convolution by multiplication became routine, and
the theorem moved out of analysis and into equipment.

### The insight

A complex exponential is an eigenfunction of translation. Shift
$e^{i\omega t}$ in time and it returns scaled by a constant,
$e^{-i\omega\tau}$, with its shape intact. A convolution is a weighted sum of
shifts, so it acts on each exponential by multiplying it by the sum of those
constants. That sum is exactly $\mathcal{F}\{g\}(\omega)$.

The general statement is worth putting plainly: an operator that commutes with
translation is a convolution, and every such operator is diagonal in the
Fourier basis. The theorem is therefore not a trick about integrals. It
identifies the basis in which a whole class of operators becomes arithmetic.

### The demonstration

Take $f=g=1$ on $[0,1]$ and zero elsewhere. The convolution is the overlap
length of two unit intervals offset by $t$: it equals $t$ for $0\le t\le1$,
$2-t$ for $1<t\le2$, and zero outside. The result is a triangle of height 1
and area 1.

The transform of one rectangle is $(1-e^{-i\omega})/(i\omega)$, whose modulus
is $2|\sin(\omega/2)|/\omega$. The theorem predicts that the triangle’s
transform has modulus $(2\sin(\omega/2)/\omega)^2$ and phase $e^{-i\omega}$.

Check at $\omega=1$. Direct quadrature of the triangle gives $0.4968-0.7736i$,
with modulus $0.9194$. The product formula reproduces the same complex number
to within the quadrature error, which is of order $10^{-12}$. At $\omega=\pi$
the predicted modulus is $(2/\pi)^2\approx0.4053$ and the predicted phase is
$-1$, so the transform should be real and negative; the direct integral
returns $-0.4053$ with no imaginary part. Both routes agree.

A second check uses Gaussians. Convolving $e^{-at^2}$ with $e^{-bt^2}$ gives a
Gaussian whose exponent has $c=ab/(a+b)$. For $a=1$ and $b=2$ this gives
$c=2/3$. The input variances are $1/(2a)=0.5$ and $1/(2b)=0.25$, and
$1/(2c)=0.75$ is their sum. The product of the two transforms reproduces the
transform of the convolved Gaussian exactly, so the theorem is what makes
variances add.

### The significance

Linear systems are described this way. A circuit, a lens, a loudspeaker or a
room responds to an impulse with a fixed $h$, and its response to any input is
$f*h$. In frequency that response is multiplication by $H(\omega)$, so
designing a filter means choosing a curve: pass these frequencies, attenuate
those, shift the phase here. The design happens on paper because of this
identity.

Probability uses the same identity. Densities of independent sums convolve, so
their characteristic functions multiply, and the central limit theorem follows
by expanding the logarithm of that product. Computation uses it too:
convolving two sequences of length $n$ directly costs $n^2$ steps, while
transforming, multiplying and inverting costs of order $n\log n$, which is why
the theorem is applied rather than admired.

### The connections

**[167](#w167)** defines the transform whose behaviour this identity
describes. **[169](#w169)** is the algorithm that makes the multiplication
route cheaper than the direct one, turning a statement about integrals into a
practical method. **[180](#w180)** uses the same structure for differential
equations: the response to a source is the convolution of that source with a
Green’s function, and the transform turns the convolution into division.

### The reflection

The theorem says where a problem is simple, and it says so exactly.
Convolution is not difficult because the operation is deep; it is difficult
because time is the wrong coordinate for it. Where the transfer function
vanishes, the loss is real: multiplying by zero destroys information, and no
inverse transform can restore what the room never recorded.
