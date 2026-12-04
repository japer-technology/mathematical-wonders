---
id: '167'
slug: fourier-transform
title: Fourier transform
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
  latex: f(t) \leftrightarrow F(\omega)
  source: f(t) ↔ F(ω)
  confidence: high
  notes: []
symbols:
  - symbol: t
    meaning: the variable of the original description, seconds for a sound and metres along a row of pixels for an image
    status: unverified
  - symbol: ω
    meaning: angular frequency in radians per second, equal to 2π times the ordinary frequency in hertz
    status: unverified
  - symbol: f(t)
    meaning: the signal or function as it varies with t
    status: unverified
  - symbol: F(ω)
    meaning: the complex amplitude at angular frequency ω, whose modulus gives that frequency’s strength and whose argument gives its phase
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
  - symbol: δ(ω)
    meaning: the Dirac delta, a distribution concentrated at zero rather than an ordinary function
    status: unverified
connection: "a waveform ↔ the list of frequencies it contains"
payoff: "A lossless translation between a waveform and its frequency list, with energy conserved"
connections:
  - '166'
  - '183'
sources: []
status: editorial-review
accessibility:
  spoken: A signal and its spectrum are one quantity described two ways, the function of time corresponding to the function of frequency.
  equations:
    - alt: F of omega equals the integral from minus infinity to infinity of f of t times e to the power minus i omega t, with respect to t.
      note: the forward transform
    - alt: f of t equals one over two pi times the integral from minus infinity to infinity of F of omega times e to the power i omega t, with respect to omega.
      note: the inverse transform
    - alt: The integral over the whole line of e to the power i times omega prime minus omega, all times t, equals two pi times the Dirac delta at omega prime minus omega.
      note: orthogonality of the complex exponentials, read as a distribution identity
    - alt: F of omega equals two sine omega divided by omega, the transform of a rectangular pulse of half-width one.
      note: worked example
  status: auto
editorial:
  imported: false
  word_count: 1061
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
    - the Lagrange objection is corroborated by secondary accounts but has no source in research/references.bib (key grattan1972 proposed)
    - the transform pair of claim c2 and the theorems c1, c3 and c6 have no bibliography entry (key korner1988 proposed)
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

A clarinet and a violin playing the same note at the same loudness produce
recordings that look nothing alike. Plotted against time, the two pressure
traces are different squiggles. Plotted against frequency, the difference is
plain: the clarinet concentrates its energy in the odd harmonics, the violin
spreads it across many more. Neither plot is the sound itself. Each is a
complete description, and a rule converts one into the other with nothing
lost.

That rule is the Fourier transform. The conversion is exact, runs both ways,
and solves heat flow as readily as alternating-current circuits.

### The expression

The displayed pair is a correspondence, not an equation to be solved. $f$ and
$F$ are two functions carrying one quantity of information, one indexed by
time, the other by angular frequency. The double arrow reads “is the Fourier
transform of”, and points both ways because the relation is symmetric up to a
constant.

For an absolutely integrable $f$, the forward transform is

$$
F(\omega)=\int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,dt,
$$

and the inverse is

$$
f(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty} F(\omega)\,e^{i\omega t}\,d\omega .
$$

The factor $1/2\pi$ is bookkeeping: it may sit on the forward transform, split
as $1/\sqrt{2\pi}$ on each side, or stay here. What cannot move is the minus
sign, which distinguishes analysis from synthesis. Constants and single
oscillations are handled by limits, or by reading the integrals as
distributions.

### The meaning

Read the inverse as a recipe. Each frequency contributes a complex exponential
$e^{i\omega t}$, whose real part is a cosine and whose imaginary part a sine.
$F(\omega)$ says how much of that oscillation to use and how far to shift it;
the integral adds the lot.

The transform is then a change of coordinates in a space of functions. The
exponentials play the part that $(1,0)$ and $(0,1)$ play in the plane: a
basis, with $F(\omega)$ the coordinates of $f$ in it. That basis is infinite
and its vectors cannot be normalised, which is why the coefficients come from
an integral. The geometry survives, so energy is conserved: the integral of
$|f|^2$ over time equals $1/2\pi$ times the integral of $|F|^2$ over
frequency.

### The symbols

$t$ indexes the original description: seconds for a sound, metres along a row
of pixels for an image. $\omega$ is angular frequency in radians per second,
related to ordinary frequency $\nu$ in hertz by $\omega=2\pi\nu$. $f(t)$ is
the signal; $F(\omega)$ is complex, its modulus giving the strength of that
frequency and its argument the phase relative to $t=0$. $i$ is the imaginary
unit. Capitals on the frequency side are a convention, not a change of type.

### The discovery

Fourier’s problem was heat in a solid, not sound. In work presented to the
Paris Academy in 1807 and developed in his 1822 book on heat conduction, he
claimed that an arbitrary function on an interval could be expanded in sines
and cosines. The claim met resistance, attributed in later accounts to
Lagrange, who doubted that smooth oscillations could represent a function with
a corner. Fourier was right that the expansion is general and wrong about how
rough a function could be; sufficient conditions arrived later, with Dirichlet
among those who supplied them.

This historical paragraph was checked on 2026-11-27: the dates are
conventional and the recorded works confirm them.

The integral form is the limit of the series as the interval grows without
bound, and that step belongs to later writers, as do the notation and the
convergence theory.

### The insight

The mechanism is orthogonality. Over an interval of length $P$, the integral
of $e^{i\omega' t}$ against $e^{-i\omega t}$ is $P$ when the frequencies agree
and zero when they differ by a nonzero multiple of $2\pi/P$. As $P$ grows the
surviving cases crowd together and the integral becomes a spike at
$\omega'=\omega$. With the Dirac delta, a distribution rather than a function,

$$
\int_{-\infty}^{\infty} e^{i(\omega'-\omega)t}\,dt
  = 2\pi\,\delta(\omega'-\omega).
$$

Multiply $f$ by $e^{-i\omega t}$ and integrate. Every component at another
frequency contributes zero; the component at $\omega$ contributes its own
coefficient, scaled by $2\pi$. The forward transform is a projection onto one
axis of an orthogonal basis, repeated for every axis.

### The demonstration

Take a rectangular pulse, $f(t)=1$ for $|t|<1$ and $0$ elsewhere. The forward
integral collapses to a finite range,

$$
F(\omega)=\int_{-1}^{1} e^{-i\omega t}\,dt=\frac{2\sin\omega}{\omega},
$$

with $F(0)=2$ as a limit; that value is the area of the pulse.

Check four frequencies. At $\omega=0$ the formula gives $2$, the area. At
$\omega=\pi/2$ it gives $4/\pi\approx1.273$. At $\omega=1$ it gives
$2\sin 1\approx1.683$. At $\omega=\pi$ it gives zero, because the oscillation
completes half a period across the pulse and the two halves cancel. Numerical
quadrature of the original integral confirms all four values.

Now run the inverse at $t=0$, where the answer must be $f(0)=1$. The
reconstruction is $(1/2\pi)\int 2\sin\omega/\omega\,d\omega$ over the whole
line. Quadrature on a symmetric window returns $1.056$ at $W=10$, $0.995$ at
$W=100$, $0.9996$ at $W=1000$ and $1.00006$ at $W=10000$. Convergence is slow,
and not because of the arithmetic: $|F(\omega)|$ falls off only as $1/\omega$,
so the tail beyond $W$ contributes an amount of order $1/W$. A jump in $f$
forces slow decay in $F$, and every reconstruction of a sharp edge inherits
the overshoot.

At $t=\pm1$ the same discontinuity shows up again: the reconstruction
converges to $1/2$, the average of the two one-sided values. The pair is exact
between jumps and needs a convention at them.

### The significance

Differentiation becomes multiplication: transforming $\mathrm{d}f/\mathrm{d}t$
gives $i\omega F(\omega)$, so a linear differential equation becomes algebraic
and is solved by division. Fourier’s heat problem is the original instance;
the wave and diffusion equations fall the same way.

Instruments that record spectra perform the transform physically. An X-ray
diffraction pattern encodes the magnitudes of the Fourier transform of the
electron density, and a magnetic
resonance scanner records spatial frequencies of tissue. Both rebuild a
picture by inverse transform, and both lose the phase, which is why
crystallographers need heavy-atom replacement.

Most of the energy in a photograph sits in a narrow band, so small
coefficients can be quantised coarsely or discarded, which is what compression
formats exploit.

### The connections

**[166](#w166)** says when the transform can be inverted from samples: a
signal whose spectrum vanishes above a cutoff is fixed by its values at
uniformly spaced instants. The transform’s signature property is the
convolution theorem: convolution in time becomes multiplication in frequency,
so a system that applies one fixed response to every input — a hall, a
circuit, a lens — acts by multiplication on the spectrum, and filtering
becomes choosing a curve. **[183](#w183)** is the problem that produced the
method: heat creeping along a bar, solved by separating variables.

### The reflection

The transform adds no information and removes none. What it changes is
locality. A pulse confined to a short interval has a transform spread over
every frequency, and a signal containing one frequency extends over all time.
Both descriptions cannot be sharp at once. That trade is a theorem about the
transform, not a shortcoming of instruments.