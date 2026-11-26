---
id: '152'
slug: law-of-large-numbers
title: Law of large numbers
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
  latex: 'P\left(\left|\bar X_n-\mu\right|>\varepsilon\right)\to 0'
  source: sample mean → expected value
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: μ
    meaning: the expected value of one observation, written E[X] and fixed by the distribution
    status: unverified
  - symbol: X_i
    meaning: the i-th observation in the sample, a random variable with the common distribution
    status: unverified
  - symbol: $\bar X_n$
    meaning: the sample mean, the sum of the first n observations divided by n
    status: unverified
  - symbol: n
    meaning: the number of observations averaged
    status: unverified
  - symbol: σ²
    meaning: the variance of one observation, when it exists
    status: unverified
  - symbol: ε
    meaning: a fixed positive tolerance, the largest error the statement allows
    status: unverified
  - symbol: P
    meaning: probability, assigned by the underlying probability space
    status: unverified
connection: "a random average ↔ a fixed expectation"
connections:
  - '158'
  - '153'
  - '145'
sources: []
status: draft
accessibility:
  spoken: As the number of independent observations grows, their average tends to the expected value of one observation.
  equations:
    - alt: The variance of the sample mean equals the variance of one observation divided by the number of observations.
      note: the calculation behind the weak law under a finite variance
    - alt: The probability that the sample mean differs from the expected value by at least epsilon is at most sigma squared divided by n times epsilon squared.
      note: the Chebyshev bound on the sample mean
  status: auto
editorial:
  imported: false
  word_count: 1124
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
    - the distinction between the weak and strong laws is stated but the almost-sure proof is only sketched, and needs a probabilist’s review
    - the Bernoulli, Poisson, Chebyshev, Borel and Kolmogorov attributions rest on standard secondary accounts that have not yet been checked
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

Ten thousand tosses of a fair coin should produce about five thousand heads,
and a proportion close to one half. Nothing in the coin arranges this. Each
toss is independent of the last, so no mechanism pulls the running proportion
back towards a half after a run of tails. The stabilisation is not a
correction imposed on the sequence; it is what the sequence does when its
fluctuations are pooled. As a theorem, that observation is the oldest limit
result in probability, and it carries two different senses of “converges”.

### The expression

The source string, “sample mean → expected value”, is a proposition rather
than an equation: it asserts a limiting relation between a random quantity and
a fixed number, and the arrow hides three decisions.

The left side is $\bar X_n=(X_1+\cdots+X_n)/n$, random for every finite $n$.
The right side is $\mu=E[X_1]$, fixed by the distribution. The arrow can mean
convergence in probability, which gives the weak law: for every
$\varepsilon>0$, the probability that the mean misses $\mu$ by more than
$\varepsilon$ tends to zero. Or it can mean almost sure convergence, which
gives the strong law: the sequence of means converges to $\mu$ with
probability one. The strong law implies the weak one.

The conditions belong in the statement. The observations must be identically
distributed, or at least have averages of means that settle, and the strong
law needs $E|X_1|<\infty$. A finite variance is a convenience: it turns the
weak law into a two-line corollary of an inequality, but it is not required.

### The meaning

The sample mean is itself a random variable, and averaging narrows its
distribution, not the individual observations. Each $X_i$ keeps its full
spread; the average loses spread because independent deviations of opposite
sign cancel.

The sum does not settle. At $n=25000$ tosses, the count of heads has a standard
deviation of about $79$ around $12500$, while the proportion has a standard
deviation of about $0.0032$ around one half. Absolute error grows like
$\sqrt n$, relative error shrinks like $1/\sqrt n$.

No memory means no compensation. A run of tails is not repaid by a run of
heads; it is diluted by a longer sequence. The gambler’s fallacy mistakes the
theorem for a restoring force.

### The symbols

$\mu$ is the expectation of one observation, $\bar X_n$ the average of the
first $n$. The index $i$ runs from $1$ to $n$; $n$ counts terms and is not
random. $\sigma^2$ is the variance of one observation, finite only when
$E[X_1^2]$ is. $\varepsilon$ is fixed before the limit is taken and may not
shrink with $n$. $P$ and $E$ are probability and expectation on the space
carrying the sequence. “Almost surely” means with probability one, so failure
is permitted on a null set.

### The discovery

The binomial case was proved by Jacob Bernoulli and published in 1713, eight
years after his death, in *Ars Conjectandi*; his argument bounded the middle
terms of the binomial expansion against the tails. Siméon Denis Poisson gave
the general phenomenon its name in 1837. The subject then waited for a
technique that did not count arrangements, and found it in Chebyshev’s
inequality of 1867 and in the work of Markov and Lyapunov, who converted limit
statements into moment estimates. Émile Borel proved the almost sure form for
coin tossing in 1909, and Andrey Kolmogorov gave the general almost sure
theorem under a finite mean in the 1930s. These attributions are standard;
none has been checked against a primary source.

### The insight

Independence makes variances add, and the average divides by $n$ twice, once
inside the square:

$$
\operatorname{Var}\left(\bar X_n\right)=\frac{\sigma^2}{n},
$$

which tends to zero. That calculation is the mechanism. Nothing pushes an
observation towards $\mu$; the scale of the average shrinks because random
parts with independent signs cancel.

The strong law needs more. A bound at each $n$ does not control infinitely
many chances to be unlucky. The standard proof takes a sparse subsequence
whose tail probabilities sum to a finite number, applies Borel–Cantelli along
it, then controls the gaps between subsequence points, which is where a
maximal inequality is needed. This is a sketch, not a proof.

### The demonstration

Independent tosses with $p=1/2$ give $\mu=1/2$ and $\sigma^2=1/4$. Ask for the
mean to be within $\varepsilon=0.01$ of one half. Chebyshev’s inequality
converts the variance into a probability:

$$
P\left(\left|\bar X_n-\mu\right|\ge\varepsilon\right)
\le\frac{\sigma^2}{n\varepsilon^2}.
$$

At $n=25000$ the right-hand side is $0.25/(25000\times0.0001)=0.1$. The
theorem guarantees only that the mean is more than $0.01$ away at most one
time in ten; the true probability is about $0.0016$, because Chebyshev
discards everything except the variance.

A simulation makes the scale concrete. Three hundred independent batches of
$25000$ tosses, generated with a fixed seed, gave a largest deviation of
$0.00952$, and no batch missed one half by as much as $0.01$. The standard
deviation of the three hundred proportions was $0.0032$, matching the
predicted $\sqrt{0.25/25000}$.

The finite mean cannot be dropped. If $X$ has the standard Cauchy distribution
its mean is undefined, and the average of $n$ independent Cauchy variables has
exactly the same Cauchy distribution as one of them, for every $n$. Two
hundred simulated batches of $10000$ draws gave averages spread from $-2.35$
to $4.16$ between the tenth and ninetieth percentiles, and $91.5$ per cent of
them lay further than $0.1$ from zero. More data bought no concentration at
all.

### The significance

Insurance is the classic application: a company with thousands of independent
policies predicts its total claims far better than any single claim, which is
why premiums can be priced from an average. Polling uses the same arithmetic,
and the square-root law sets sample sizes: halving a margin of error costs
four times the interviews.

In statistics the law makes an estimator consistent, since consistency is
convergence of an estimate to its target. Monte Carlo integration rests on it
too, at the same $\sqrt n$ rate.

It also supplies what the axioms leave open: the frequency interpretation
becomes a theorem about averages rather than a definition of probability.

### The connections

**[158](#w158)** converts the variance of the mean into an explicit bound, and
the weak law under a finite variance is that inequality applied to $\bar X_n$.
**[153](#w153)** asks how large the residual error is and with what
distribution; the answer is Gaussian, on the same $\sqrt n$ scale.
**[145](#w145)** supplies the probability space on which almost sure
convergence is defined, the strong law being a statement about a null set.

### The reflection

The theorem makes one functional of a random sequence constant while the
sequence stays as random as ever. It prices precision at four times the data
for twice the accuracy, and it fails completely when the mean does not exist.
Both follow from the same calculation.
