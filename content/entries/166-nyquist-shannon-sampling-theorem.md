---
id: '166'
slug: nyquist-shannon-sampling-theorem
title: Nyquist–Shannon sampling theorem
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
  latex: f_{s} > 2f_{max}
  source: f_s > 2f_max
  confidence: high
  notes: []
symbols:
  - symbol: f_s
    meaning: the sampling frequency in hertz, the number of samples taken per second
    status: unverified
  - symbol: f_max
    meaning: the highest frequency present in the signal, so that nothing above it has any power
    status: unverified
  - symbol: T
    meaning: the interval between samples in seconds, equal to one over the sampling frequency
    status: unverified
  - symbol: x(t)
    meaning: the continuous waveform before sampling
    status: unverified
  - symbol: x[n]
    meaning: the value of the waveform at the sample instant n times T
    status: unverified
  - symbol: sinc
    meaning: the interpolation function sine of pi u divided by pi u, which is one at zero and zero at every other integer
    status: unverified
  - symbol: W
    meaning: the bandwidth of a channel in hertz, used in the historical statement of Nyquist’s rate
    status: unverified
connection: "a continuous waveform ↔ a finite list of samples"
connections:
  - '167'
  - '168'
  - '165'
sources: []
status: draft
accessibility:
  spoken: A signal can be reconstructed exactly from evenly spaced samples whenever the sampling frequency is greater than twice the highest frequency the signal contains.
  equations:
    - alt: "The cosine of two pi times two thousand two hundred times n over two thousand five hundred equals the cosine of two pi times minus three hundred times n over two thousand five hundred, which is the same as the cosine of two pi times three hundred times n over two thousand five hundred."
      note: the aliasing identity for a tone above half the sampling rate
    - alt: "x of t equals the sum over all integers n of x of n times the sinc of t minus n T, all divided by T, where the sinc of u is the sine of pi u divided by pi u."
      note: the ideal reconstruction formula
  status: auto
editorial:
  imported: false
  word_count: 1098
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
  - the 1928, 1933, 1949 and earlier interpolation sources await a check against the recorded works before this account can be treated as final
  - the reconstruction figures were computed here by truncating a sinc series and need an independent check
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

A compact disc stores 44,100 numbers per second for each channel and is expected
to reproduce a symphony. A violin’s waveform is continuous: between any two
instants it takes every intermediate value, so a finite list of samples cannot,
on the face of it, contain the curve. The sampling theorem explains why it can.
If the waveform has no content above a highest frequency $f_{max}$, then samples
taken faster than $2f_{max}$ determine it everywhere, including at the instants
between the samples.

The condition is not a technical detail to be tidied away later. It is the whole
content of the result, and the strictness of the inequality is where the
difficulty lives.

### The expression

The displayed inequality is the hypothesis of the theorem rather than the theorem
itself. The full statement has two halves. If a signal contains no frequencies
above $f_{max}$, its values at the instants $n/f_s$ determine it completely, and
the reconstruction is a sum of shifted sinc functions. And if $f_s\le 2f_{max}$
the determination fails: two different band-limited signals can produce exactly
the same samples.

The conditions are ideal. The signal must be observed for all time, the samples
must be exact values rather than measurements, and the reconstruction must use an
ideal low-pass filter. Every real converter violates all three, which is where
the engineering lives rather than where the theorem is wrong.

### The meaning

Sampling makes copies. Multiplying a signal by a train of impulses repeats its
spectrum at intervals of $f_s$ in frequency, so the original band appears again
and again along the frequency axis. If the copies do not overlap, one of them can
be isolated with a low-pass filter and the original is recovered exactly. If they
overlap, the overlap is permanent: the copies have been added together, and no
filter can separate them again.

The factor of two comes from the width of that copy. A real signal occupies a
band from $-f_{max}$ to $+f_{max}$, a width of $2f_{max}$, so the copies must be
spaced at least that far apart.

### The symbols

$f_s$ is the sampling frequency in hertz, and $T=1/f_s$ is the interval between
samples in seconds. $f_{max}$ is the highest frequency present in the signal.
$x(t)$ is the continuous waveform and $x[n]$ its value at $t=nT$. The
reconstruction uses the sinc function,
$\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)$, which is one at zero and zero at
every other integer.

The Nyquist rate is $2f_{max}$. The Nyquist frequency, confusingly, is often used
for $f_s/2$ instead, the highest frequency a given sampling rate can represent.
In the history below, $W$ denotes the bandwidth of a telegraph channel in hertz.

### The discovery

Nyquist published the rate that bears his name in 1928, in an analysis of
telegraph transmission: a channel of bandwidth $W$ can carry at most $2W$
independent values per second. The interpolation formula appears earlier, in
Whittaker’s work of 1915, and Kotelnikov stated a sampling theorem in Russian in
1933. Shannon gave the information-theoretic form in 1949, which is why the
result carries several names and no single discoverer.

What Shannon added was not the interpolation but the interpretation: the samples
are the channel symbols, and $2W$ is the number of real numbers per second a
band-limited channel can carry. Priority here is genuinely disputed, and the
details above await a check against the recorded works.

### The insight

The mechanism is the convolution theorem. Sampling in time is multiplication by a
comb of impulses, and multiplication in time corresponds to convolution in
frequency with a comb. Convolving a spectrum with a comb produces shifted copies
of it, spaced by $f_s$.

That single fact carries the theorem. No overlap means exact reconstruction by
filtering; overlap means aliasing, in which a frequency above $f_s/2$ takes on
the identity of a lower one. The strict inequality is needed because at
$f_s=2f_{max}$ the copies touch, and touching is enough to lose information at
the boundary.

### The demonstration

A 2200 Hz tone sampled at 2500 Hz is under-sampled: the rate is below twice the
tone’s frequency. Its samples are

$$
\cos\!\left(2\pi\cdot2200\cdot\frac{n}{2500}\right)
=\cos\!\left(2\pi\cdot(2200-2500)\cdot\frac{n}{2500}\right)
=\cos\!\left(2\pi\cdot300\cdot\frac{n}{2500}\right),
$$

because subtracting $f_s$ from the frequency shifts the phase by $2\pi n$, which
leaves the cosine alone. Every sample of the 2200 Hz tone is a sample of a 300 Hz
tone. No reconstruction can tell which was sent: the high frequency has folded,
and the fold is exact rather than approximate.

The strictness of the inequality is visible at the boundary. Sample
$\sin(2\pi f_{max}t)$ at exactly $2f_{max}$: the samples fall at
$t=n/(2f_{max})$, and the sine is zero at every one of them. A signal that is not
zero has the same samples as one that is.

Reconstruction can be checked numerically. Let $x(t)=\cos(2\pi\cdot3t)$ and sample
at 10 Hz, so that $T=0.1$ s and the samples begin $1$, $-0.309$, $-0.809$,
$0.809$, $0.309$. The interpolation formula

$$
x(t)=\sum_{n=-\infty}^{\infty}x[n]\,\operatorname{sinc}\!\left(\frac{t-nT}{T}\right)
$$

at $t=0.05$ s, halfway between two samples, with 401 terms, gives $0.587781$
against a true value of $0.587785$. The error of about four parts in a million
comes from truncating the series, not from the theorem, and it falls slowly, as
sinc tails do.

### The significance

The theorem is why every digital medium works. Audio is sampled at rates chosen
above twice the highest frequency anyone claims to hear; images are sampled on
grids chosen above twice the finest detail the optics can deliver. The rate is
not a quality setting to be raised for its own sake: once it exceeds $2f_{max}$,
further samples carry no new information about the signal.

It also locates the cost. What cannot be represented is everything above
$f_{max}$, so a converter must be preceded by an analogue filter that removes the
content which would otherwise fold down into the band of interest. A digital
recording is settled partly by that filter and partly by the word length; the
sample rate merely has to be high enough.

### The connections

**[167](#w167)** supplies the frequency picture in which sampling is a
replication of the spectrum. **[168](#w168)** is the convolution theorem that
makes the replication exact. **[165](#w165)** uses the same bandwidth $B$ as
$f_{max}$ here, and counts two independent samples per hertz per second for
exactly this reason.

### The reflection

The theorem does not say that sampling loses nothing. It says what is lost,
everything above $f_{max}$, and that below it nothing is. A digitised signal is
therefore not an approximation to the original in the way a sketch approximates a
face; it is the original, restricted to a band, and the restriction happened
before the first sample was taken.
