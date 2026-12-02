---
id: '165'
slug: shannon-channel-capacity-theorem
title: Shannon channel-capacity theorem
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
  latex: C=\max_{p(x)} I(X;Y),\qquad C_{\text{Gaussian}}=B \log _{2}(1+S/N)
  source: C=B log₂(1+S/N)
  confidence: high
  notes:
    - the display has been extended editorially with the general capacity definition; the source string records the Gaussian-channel formula alone
symbols:
  - symbol: C
    meaning: the channel capacity in bits per second, the largest rate at which error can be made arbitrarily small
    status: unverified
  - symbol: B
    meaning: the bandwidth of the channel in hertz
    status: unverified
  - symbol: S
    meaning: the average signal power, measured over the band
    status: unverified
  - symbol: N
    meaning: the noise power falling within the same band, in the same units as S
    status: unverified
  - symbol: S/N
    meaning: the signal-to-noise power ratio, a dimensionless number, not a decibel figure
    status: unverified
  - symbol: N₀
    meaning: the noise power per hertz, so that N equals N₀ times B when the noise is flat
    status: unverified
  - symbol: I(X;Y)
    meaning: the mutual information between channel input and output, the quantity the capacity definition maximises
    status: unverified
  - symbol: p(x)
    meaning: a distribution over channel inputs, the object the maximisation runs over
    status: unverified
connection: "noise and bandwidth ↔ a hard ceiling on reliable bits per second"
payoff: "The formula saying how many reliable bits per second a noisy band-limited channel can carry"
connections:
  - '162'
  - '164'
  - '166'
sources: []
status: editorial-review
accessibility:
  spoken: Capacity is the largest mutual information between channel input and output over all input distributions; for the band-limited Gaussian channel it equals the bandwidth in hertz times the base-two logarithm of one plus the signal-to-noise power ratio.
  equations:
    - alt: "Three thousand hertz times the base-two logarithm of one thousand and one is about twenty-nine thousand nine hundred and two bits per second."
      note: evaluation for a voice-grade line at thirty decibels
    - alt: "As the bandwidth grows without limit, the capacity tends to the signal power divided by the noise power per hertz, multiplied by the base-two logarithm of e, which is about one point four four two seven times that ratio."
      note: the wideband limit of the formula
  status: auto
editorial:
  imported: false
  word_count: 1146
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
  - the sphere-packing argument is a heuristic sketch, checked here for internal consistency, and still needs a check against a rigorous converse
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

A telephone line hisses, a radio signal fades, a disk surface has defects. Every
channel corrupts what passes through it, so a natural guess is that reliable
communication must either slow down until each bit can be repeated, or accept a
permanent rate of error. Shannon’s theorem says neither is required. Below a
threshold rate, a channel carries information with an error probability as small
as you like, at full speed.

The threshold is the channel capacity. For the band-limited channel with
Gaussian noise it has a closed form, and that formula is what engineers quote
when they ask how far a design sits from the best possible.

### The expression

The displayed formula is the capacity of one specific channel: a band-limited
link with additive white Gaussian noise, average signal power $S$, and noise
power $N$ spread across the band $B$. The general theorem is broader. It defines
capacity as the largest mutual information between input and output over all
input distributions, and the Gaussian formula is what that maximisation yields
for this channel.

The conditions are part of the result. The signal is confined to bandwidth $B$,
the noise is Gaussian and flat within it, the transmitter obeys an average power
constraint, and the receiver may filter as it pleases. In that setting capacity
is measured in bits per second, and $S/N$ is a power ratio rather than a figure
in decibels.

### The meaning

Each hertz of bandwidth buys $\log_2(1+S/N)$ bits per second. The logarithm is
the part worth remembering: at a high ratio, doubling the power adds exactly one
bit per hertz, while doubling the bandwidth doubles the rate. Power is
logarithmically useful and bandwidth is linearly useful, which is why a weak
signal can still be fast when there is spectrum to spare.

At a low ratio the two become nearly interchangeable. When $S/N$ is small,
$\log_2(1+S/N)$ is close to $1.44\,S/N$, so capacity grows in proportion to
signal power and the bandwidth hardly matters.

### The symbols

$C$ is the capacity in bits per second. $B$ is the bandwidth in hertz, $S$ the
average signal power, and $N$ the noise power in the same band, so that $S/N$ is
dimensionless. $N_0$ denotes the noise power per hertz, with $N=N_0B$ when the
noise is flat across the band.

The unit follows from the base of the logarithm: base two gives bits per second
when $B$ is in hertz. Decibels measure the same ratio on a different scale, and a
tenfold change in power is ten decibels.

### The discovery

Shannon proved the coding theorem for discrete channels in 1948, and treated the
band-limited Gaussian channel in a paper published the following year. The
formula is therefore a corollary of the general statement, obtained by
maximising mutual information over inputs and finding that a Gaussian input
achieves the maximum.

The consequence for practice was immediate. Before the theorem, a telegraph or
telephone link was designed by filtering, margin and experience. After it, a link
had a number attached to it, and a design could be judged by how far below that
number it ran. The division of the two papers needs checking against the
originals.

### The insight

The mechanism is counting spheres. Over $n$ channel uses the transmitted signal
is a point in $n$-dimensional space, and the noise adds a random vector whose
typical length is about $\sqrt{nN}$. Reliable communication means choosing
messages whose noise spheres do not overlap, so that the received point
identifies which one was sent.

Signal plus noise has typical length $\sqrt{n(S+N)}$, so a noise sphere fills a
fraction of the available volume of order $\bigl(N/(S+N)\bigr)^{n/2}$. The number
of non-overlapping spheres therefore grows like $\bigl((S+N)/N\bigr)^{n/2}$, and
the bits per dimension are $\tfrac12\log_2(1+S/N)$. This is a heuristic, not the
proof, but it explains the shape of the answer: a logarithm, because the count
of spheres grows exponentially, and a factor of one half, because a real
dimension carries half a bit at the sphere-packing limit.

### The demonstration

A voice-grade line has $B=3000$ Hz and a signal-to-noise ratio of $1000$, which
is 30 decibels. Then

$$
C=3000\log_2(1001)\approx 3000(9.967)=29\,902 \text{ bit/s},
$$

just under 30 kilobits per second.

Doubling the power, to 33 decibels or a ratio of $2000$, gives
$3000\log_2(2001)\approx 32\,900$ bit/s. The extra 3 decibels bought about 3
kilobits per second, which is one bit per hertz: the logarithm behaving as the
previous section said it would. A rise from 30 to 40 decibels, a tenfold
increase, is worth rather more, $3000\log_2(10\,001)\approx 39\,864$ bit/s, or
about 3.32 bits per hertz.

The formula reads backwards as well. To carry 56 kilobits per second at the same
30-decibel ratio would need a bandwidth of $56\,000/9.967\approx 5618$ Hz. A
service of that speed does not fit into a standard voice band at that ratio
without more spectrum or a cleaner line.

Two limits matter. At $B=1$ Hz and $S/N=1$, zero decibels, the
capacity is exactly one bit per second, a useful calibration. And as the
bandwidth grows without limit while the noise power per hertz stays fixed,

$$
\lim_{B\to\infty}B\log_2\left(1+\frac{S}{N_0B}\right)
=\frac{S}{N_0}\log_2 e\approx1.4427\,\frac{S}{N_0}.
$$

With $S/N_0=1$ the capacity approaches $1.4427$ bit/s: it is $1.000$ at $B=1$,
$1.375$ at $B=10$, $1.436$ at $B=100$, and within a thousandth of the limit by
$B=1000$. Bandwidth alone cannot make a channel arbitrarily fast. Once the noise
is spread thin, the total noise power is what settles the answer.

### The significance

The theorem gave digital communication a target and a vocabulary. Every standard
since, from voice-band modems to digital subscriber lines to Wi-Fi and cellular,
is specified in terms of a spectral efficiency in bits per second per hertz and
compared with the bound for its bandwidth and noise. A design far below the bound
is leaving something unused; one near it is understood to be at the limit.

The theorem also predicted the shape of the solution. It is an existence
statement: codes approach capacity, but the theorem does not say how to build
them. Closing that gap took decades, and happened only when long blocks with
iterative decoding, in turbo codes and low-density parity-check codes, were shown
to come close to the bound at practical lengths.

### The connections

**[162](#w162)** defines the mutual information that capacity maximises.
**[164](#w164)** is the matching result for compression, giving the smallest
average length a source needs where this gives the largest rate a channel
carries. **[166](#w166)** supplies the factor of two that turns dimensions into
hertz, since a band-limited channel provides two independent samples per hertz
per second.

### The reflection

Capacity describes what a channel can be made to do, not what any particular
receiver does. It marks the boundary between rates where error can be driven to
zero and rates where it cannot, and it does so without naming a single code.
Everything built afterwards is an attempt to live near that boundary cheaply.
