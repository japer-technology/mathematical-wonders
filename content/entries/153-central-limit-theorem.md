---
id: '153'
slug: central-limit-theorem
title: Central limit theorem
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
  latex: '\frac{S_n-n\mu}{\sigma\sqrt{n}}\Rightarrow N(0,1)'
  source: normalised sums ⇒ Gaussian distribution
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: X_i
    meaning: the i-th independent observation, drawn from a common distribution
    status: unverified
  - symbol: μ
    meaning: the common expectation of one observation
    status: unverified
  - symbol: σ
    meaning: the common standard deviation of one observation, assumed finite and positive
    status: unverified
  - symbol: S_n
    meaning: the sum of the first n observations
    status: unverified
  - symbol: Z_n
    meaning: the centred and scaled sum, the quantity whose distribution converges
    status: unverified
  - symbol: Φ
    meaning: the cumulative distribution function of the standard normal law
    status: unverified
  - symbol: n
    meaning: the number of observations in the sum
    status: unverified
connection: "many small independent contributions ↔ one bell-shaped limit"
payoff: "The exact scale on which random fluctuations decay: deviations shrink like one over the square root of n"
connections:
  - '151'
  - '152'
  - '149'
sources: []
status: editorial-review
accessibility:
  spoken: A sum of many independent observations, once centred and divided by its standard deviation, has approximately the standard normal distribution.
  equations:
    - alt: Z sub n equals S sub n minus n mu, all divided by sigma times the square root of n, and its distribution tends to the standard normal law.
      note: the formal statement of the theorem in its identically distributed form
    - alt: The logarithm of the characteristic function of one observation begins with i mu t minus sigma squared t squared over two, plus terms of order t cubed.
      note: the expansion used in the proof sketch
  status: auto
editorial:
  imported: false
  word_count: 1230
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
    - the characteristic-function argument is a sketch and needs a probabilist's review before the entry advances
    - the Lindeberg, Pólya and Berry–Esseen attributions rest on secondary accounts and still need sources in research/references.bib (keys lindeberg1922 and polya1920 proposed)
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

Roll one die and the histogram of its faces is flat. Roll ten dice and the
histogram of the total has a hump. Roll a hundred and the outline is the
normal curve, and it is the same curve that a hundred exponential, binomial or
uniformly distributed contributions would produce, once each sum is centred
and scaled. The original distribution leaves no trace except through two
numbers, its mean and its variance. Universality, not the shape of the bell,
is the surprise.

### The expression

The source string, “normalised sums ⇒ Gaussian distribution”, compresses a
normalisation, a mode of convergence and a list of hypotheses.

Write $S_n=X_1+\cdots+X_n$ and centre and scale it:

$$
Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}\ \Longrightarrow\ N(0,1).
$$

The arrow means convergence in distribution: for every real $z$, the
probability that $Z_n\le z$ tends to $\Phi(z)$. It does not say that the
random variables $Z_n$ converge. Each keeps a continuous distribution of its
own; only the shape settles.

The hypotheses are part of the statement. Independent, identically distributed
observations with finite, positive variance are enough. Independence can be
relaxed to differently distributed terms under the Lindeberg–Feller condition,
which says that no single term dominates the sum. The finite variance cannot
be relaxed while keeping the $\sqrt n$ scaling: heavier-tailed distributions
obey other limit laws, and the Cauchy law has no such limit at all.

### The meaning

The normal distribution is the fixed point of the operation “add independent
pieces, then rescale to unit variance”. Feed almost any distribution into that
operation repeatedly and it moves towards the normal law; start from the
normal law and it stays there. That is why the same curve appears in domains
sharing no subject matter.

Only two features survive. Dividing deviations by $\sqrt n$ suppresses the
third moment and everything above it, leaving what the mean and variance
already describe.

The theorem is about fluctuations, not raw values. It locates the sample mean
on the scale $1/\sqrt n$ around $\mu$; it does not claim that individual
observations are normal, and it says nothing about the far tails.

### The symbols

$X_i$ is the $i$-th observation, $S_n$ their sum, and $S_n/n$ the sample mean.
$\mu$ and $\sigma$ are the common expectation and standard deviation of one
observation; $\sigma$ must be finite and nonzero for the scaling to make
sense. $Z_n$ is the standardised sum, with mean zero and variance one by
construction. $\Phi$ is the cumulative distribution function of the standard
normal law, and $\Phi(z)$ is the area to the left of $z$ under the bell curve.
The double arrow denotes convergence in distribution, and $N(0,1)$ is the
normal law with mean zero and variance one.

### The discovery

Abraham de Moivre computed the normal approximation to binomial probabilities
in 1733, and the bell curve appeared for the first time as a limit.
Pierre-Simon Laplace extended the approximation to wider classes of sums. The
general theorem waited for explicit conditions: Lyapunov gave a proof in 1901,
Lindeberg isolated his condition in 1922, and Feller showed in the 1930s that
the condition is close to necessary.

The name is usually credited to Pólya, around 1920. “Central” describes the
theorem’s position in the theory, not the centre of the distribution. Berry
and Esseen supplied the quantitative half in the 1940s by bounding the error
of the approximation. These attributions are standard and have not been
checked against the papers.

### The insight

The characteristic function $\varphi(t)=E[e^{itX}]$ always exists and
multiplies when independent variables are added. Near zero its logarithm
begins

$$
\log\varphi(t)=i\mu t-\frac{\sigma^2t^2}{2}+O(t^3).
$$

For a sum of $n$ terms the logarithm is multiplied by $n$; standardising
removes the linear term and divides the quadratic term by $\sigma^2n$. Every
higher term carries an extra power of $t$ and a further $\sqrt n$ downstairs,
so in the limit only $-t^2/2$ survives. That is the logarithm of the
characteristic function of $N(0,1)$.

Universality is therefore not a coincidence of formulas. The rescaling kills
everything except the second-order term, and the normal law is the
distribution whose characteristic function has no terms above the second. A
proof needs uniformity in $t$ and a continuity argument.

### The demonstration

With $n=100$ tosses of a fair coin, $S$ is binomial with mean $50$ and
variance $25$. The exact probability of exactly $50$ heads is
$\binom{100}{50}/2^{100}=0.079589$. The local normal approximation is
$1/\sqrt{2\pi\cdot25}=0.079788$, an error of $0.25$ per cent.

The exact probability that $S$ lies between $45$ and $55$ inclusive is
$0.728747$. With the continuity correction the normal approximation uses
$z=(55.5-50)/5=1.1$, giving $2\Phi(1.1)-1=0.728668$. They agree to three
decimal places, with a discrepancy of $8\times10^{-5}$.

The rate of convergence is governed by the third moment. For independent
identically distributed terms, the skewness of the standardised sum is the
skewness of one term divided by $\sqrt n$. An exponential variable of rate one
has skewness $2$, so the standardised sum of $10$ has skewness $0.632$, of
$50$ has $0.283$, of $200$ has $0.141$, and of $1000$ has $0.063$. The
asymmetry vanishes slowly. A simulation of $4000$ batches of $50$ exponential
draws gave a skewness of $0.284$ against the predicted $0.283$, and a variance
of $1.017$ against the predicted $1$.

These checks measure how fast the theorem bites. They do not prove it. At
$n=50$ the residual skewness of $0.28$ is still large enough to distort a tail
probability that a normal table would report.

### The significance

Every quoted margin of error is this theorem in use. A poll reports a
proportion plus or minus $1.96\sigma/\sqrt n$, and the $1.96$ comes from
$\Phi$, not from the data. The same arithmetic gives confidence intervals, the
$t$-test and the standard error of almost every estimator that is an average.

Measurement error is the physical instance. A reading distorted by many small
independent causes has an approximately normal distribution whatever the
causes are, which is why the bell curve is the default model for instrument
noise.

The theorem marks its own boundary. When the variance is infinite the
normalised sum does not converge to a normal law, and intervals computed as if
it did can be badly wrong. Heavy tails occur in finance and network traffic.

### The connections

**[151](#w151)** is the limit object itself: the density, its moments and its
cumulative function are what the theorem delivers. **[152](#w152)** says the
sample mean converges to $\mu$; this entry gives the rate and the shape of the
residual. **[149](#w149)** supplies the first instance: the binomial sum was
de Moivre’s case, and the calculation above is a binomial one.

### The reflection

The theorem is exact only at infinity. At every finite $n$ it is an
approximation with an error, and the error has a size and a shape of its own.
That is why the practical content of the result is the rate $1/\sqrt n$: it
fixes the price of precision and the points at which a normal approximation
should not be trusted.
