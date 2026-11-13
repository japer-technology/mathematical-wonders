---
id: '150'
slug: poisson-distribution
title: Poisson distribution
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
  latex: P(X=k)=e^{-\lambda}\lambda ^{k}/k!
  source: P(X=k)=e^{-λ}λ^k/k!
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: the number of events counted in a fixed interval
    status: unverified
  - symbol: k
    meaning: a particular count, a non-negative integer
    status: unverified
  - symbol: λ
    meaning: the expected number of events in the interval, equal to the rate multiplied by the length of the interval
    status: unverified
  - symbol: e
    meaning: the base of natural logarithms, approximately 2.71828
    status: unverified
  - symbol: k!
    meaning: the factorial of k, the product of all integers from 1 to k, with 0! defined as 1
    status: unverified
  - symbol: ℕ₀
    meaning: the non-negative integers, the support of the distribution
    status: unverified
connection: "a rate of rare events ↔ a distribution of counts"
connections:
  - '149'
  - '151'
  - '063'
sources: []
status: draft
accessibility:
  spoken: The probability that X equals k is e to the power minus lambda, times lambda to the power k, divided by k factorial.
  equations:
    - alt: With a thousand trials at three in a thousand, the binomial gives zero point zero four nine six for no events and zero point two two four one five for two, while the Poisson with lambda three gives zero point zero four nine seven nine and zero point two two four zero four.
      note: binomial against Poisson at lambda equals three
    - alt: The probability of two events equals nine halves times e to the minus three, which equals the probability of three events.
      note: the two modes when lambda is a whole number
  status: auto
editorial:
  imported: false
  word_count: 1082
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
    - the context of Poisson’s 1837 book and the later naming by Bortkiewicz in 1898 await a check against the recorded works
    - the horse-kick dataset is cited as a standard illustration without its original table
    - an independent probability review is required for the limit argument in the insight section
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

Count the alpha particles a gram of radium emits in a short window, the calls
reaching a switchboard in a minute, or the misprints on a page. None of these
has a natural number of trials. There is no n to fix and no p to estimate,
only a rate, and yet one number determines the entire distribution of counts.
The Poisson law produces it as a limit of the binomial in which the
opportunities multiply without bound while the chance at each shrinks, so that
the product of the two stays fixed. What survives the limit is a formula
containing only that product.

### The expression

The display is a probability mass function, and its support is infinite: k
runs through the non-negative integers, so the mass function must sum to one
over an infinite series. The parameter λ is the expected count in the
interval, which is what “rate” means here.

Each part has a job. The factor $e^{-\lambda}$ normalises the series, since
$\sum_{k\ge0}\lambda^{k}/k!=e^{\lambda}$. The factor $\lambda^{k}/k!$ is the
weight of the count k, and the factorial grows fast enough to make the series
converge. The conditions are those of a Poisson process: events in disjoint
intervals are independent, the rate is constant in time, two events cannot
occur at the same instant, and the distribution of the count depends only on
the length of the interval. If the rate is r per unit time and the interval
has length t, then $\lambda=rt$.

### The meaning

λ is both the mean and the scale. Doubling the window doubles λ and shifts the
distribution, but its shape relative to the mean stays put. The Poisson is
what many opportunities, each unlikely, look like when the opportunities are
too numerous to count.

That economy is also the model’s blind spot. At a given λ it cannot
distinguish a thousand trials at one in a thousand from a million trials at
one in a million. When that distinction matters, as it does in insurance
underwriting, the Poisson is the wrong description even when it fits the
counts.

### The symbols

X is the count of events in the interval and k is a value it takes, a
non-negative integer. λ is the expected count, positive, measured in events
per interval; it is a number, not a rate per unit time unless the interval has
unit length. e is the base of natural logarithms. k! is the factorial of k,
the product of the integers from 1 to k, with $0!=1$ because an empty product
is 1. The support is written ℕ₀. The notation $X\sim\mathrm{Poisson}(\lambda)$
records the distribution.

### The discovery

Poisson’s name attaches to a book of 1837 on the probability of judicial
decisions, where the law appears as a limit of the binomial in a problem about
convictions. The distribution was incidental to the book’s argument and drew
little attention for decades.

Bortkiewicz, in 1898, gave it the name “law of small numbers” and illustrated
it with counts of soldiers killed by horse kicks in Prussian army corps, a
table that became the standard demonstration. The counts are usually quoted
without the caveats that belong to them, and the original should be consulted
before any of its numbers are repeated. The use of the law for arrivals,
decays and failures belongs to the twentieth century, when the Poisson process
became an object of study in its own right.

### The insight

The limit is a product of three convergences, each elementary and each taken
at fixed k. Put $p=\lambda/n$ in the binomial and divide the combinatorial
factor by $n^{k}$: what remains is $n(n-1)\cdots(n-k+1)/n^{k}$, which tends to
1 and leaves $\lambda^{k}/k!$. The factor $(1-\lambda/n)^{n}$ tends to
$e^{-\lambda}$, and the leftover $(1-\lambda/n)^{-k}$ tends to 1. Multiply
them and the Poisson formula appears.

What matters is what the limit forgets. Only the product survives; n and p
vanish separately. That is why one law describes radium decays and misprints
alike, and why no Poisson count can recover the number of opportunities that
produced it.

### The demonstration

Numbers make the limit concrete. Take $n=1{,}000$ and $p=0.003$, so
$\lambda=np=3$. The binomial gives $P(X=0)=(0.997)^{1000}\approx0.04956$
against $e^{-3}\approx0.04979$ for the Poisson. At $k=2$ the two values are

$$
P_{\mathrm{Bin}}(X=2)\approx0.22415,
\qquad
P_{\mathrm{Pois}}(X=2)\approx0.22404,
$$

which agree to three decimal places where the mass is concentrated.

When λ is a whole number the distribution has two modes. At $\lambda=3$,

$$
P(X=2)=\frac{9}{2}e^{-3}=P(X=3),
$$

because the ratio $P(X=k)/P(X=k-1)$ equals $\lambda/k$, which exceeds 1 while
$k<\lambda$ and falls below it afterwards. For λ = 3 the ratio is exactly 1 at
k = 3. In numbers, the successive ratios are 3, 3/2, 1 and 3/4 as k runs from
1 to 4, rising while the count is below the rate and falling once it is above.

Both moments equal λ. The mean follows from the series by shifting the index:
$\sum k\lambda^{k}/k!=\lambda\sum\lambda^{k-1}/(k-1)!=\lambda e^{\lambda}$,
and multiplying by $e^{-\lambda}$ leaves λ. The same shift gives
$E[X(X-1)]=\lambda^{2}$, so the variance is
$\lambda^{2}+\lambda-\lambda^{2}=\lambda$.

Counts from independent sources add. If X has rate 2 and Y has rate 3, the
convolution over all ways of splitting a total of 4 gives 0.17547, which is
exactly the Poisson value at λ = 5.

### The significance

The Poisson is the default model for counts of arrivals and rare events:
calls, component failures, particles, insurance claims, misprints, mutations.
Additivity makes it the natural count law inside a Poisson process, and that
process is the scaffolding of queueing theory and of continuous-time Markov
chains.

Its most useful property in practice is the one most often violated. Variance
equals mean, so a dataset whose variance sits well above its mean is
overdispersed and the model is misspecified. Insurance claims and biological
counts usually are, which is why the negative binomial is preferred there. A
model that predicts the shape of its own failure is worth more than one that
merely fits.

### The connections

**[149](#w149)** is the parent: the Poisson is the binomial limit taken with
np held fixed. **[151](#w151)** takes over when λ is large, since the
standardised count approaches the normal. **[063](#w063)** supplies Stirling’s
approximation, which turns k! into the exponential factors that make the
Poisson’s large-k behaviour readable.

### The reflection

The law is a statement about what can be counted when the opportunities cannot
be. Its authority comes not from fitting everything but from saying, in one
line, how much variation a pure rate should produce — and therefore what it
means when the data vary more.
