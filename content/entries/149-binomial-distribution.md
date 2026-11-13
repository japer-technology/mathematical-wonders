---
id: '149'
slug: binomial-distribution
title: Binomial distribution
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
  latex: P(X=k)=C(n,k)p^{k}(1-p)^{n-k}
  source: P(X=k)=C(n,k)p^k(1-p)^{n-k}
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: the number of successes in n trials
    status: unverified
  - symbol: k
    meaning: a particular count of successes, an integer from 0 to n
    status: unverified
  - symbol: n
    meaning: the number of trials, fixed in advance
    status: unverified
  - symbol: p
    meaning: the probability of success on a single trial
    status: unverified
  - symbol: C(n,k)
    meaning: the binomial coefficient, the number of ways to choose k items from n, equal to n factorial divided by k factorial times n minus k factorial
    status: unverified
  - symbol: 1−p
    meaning: the probability of failure on a single trial, often written q
    status: unverified
connection: "a repeated yes-or-no trial ↔ a count with a fixed distribution"
connections:
  - '013'
  - '150'
  - '151'
sources: []
status: draft
accessibility:
  spoken: The probability that X equals k is the number of ways to choose k successes from n trials, multiplied by p to the power k and by one minus p to the power n minus k.
  equations:
    - alt: The probability of fourteen successes in twenty trials at seven tenths is about zero point one nine one six, and the probability of seven successes is about zero point zero zero one zero.
      note: worked values for n equals twenty and p equals zero point seven
    - alt: The sum over k from zero to n of the binomial coefficient times p to the k times one minus p to the n minus k equals p plus one minus p, all to the n, which is one.
      note: normalisation by the binomial theorem
  status: auto
editorial:
  imported: false
  word_count: 1051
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
    - the dates for Bernoulli’s Ars Conjectandi and de Moivre’s approximation await a check against the recorded works before they are stated as settled
    - the pre-European history of the binomial coefficients is asserted in outline only and needs a source
    - an independent probability review is required for the moment calculations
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

A player who makes seventy per cent of her free throws takes twenty. Fourteen
successes is an ordinary evening; seven would be a surprise. The probability
of each outcome is fixed by just two numbers, the count of attempts and the
success rate, once the attempts are assumed independent and identical. What
makes the result worth a second look is where the arithmetic comes from. The
factor that turns a rate into a distribution is a binomial coefficient, the
same number that counts how many ways there are to choose which shots go in.

### The expression

The display is a probability mass function. It gives the probability that the
success count X takes each integer value k from 0 to n.

Reading the pieces in order: C(n,k) counts the ways to choose which k trials
succeed. The factor $p^{k}$ is the probability that those particular trials
succeed, and $(1-p)^{n-k}$ is the probability that the rest fail.
Multiplication is licensed by independence, and the coefficient is licensed by
the fact that every arrangement with the same count has the same probability.
Four conditions are being assumed: a fixed number of trials, two possible
outcomes per trial, the same success probability throughout, and independence
between trials. Remove any one and the formula no longer applies.

### The meaning

The binomial is the distribution of a sum of independent indicators. Write
$X=I_{1}+\cdots+I_{n}$, where $I_{j}$ is 1 when trial j succeeds and 0
otherwise. Each indicator has mean p and variance p(1−p), and independence
lets the variances add, so the mean and variance of X follow without any
manipulation of factorials.

The Galton board makes the shape visible. Each ball takes n left-or-right
decisions, and the bins fill in proportion to the number of paths reaching
them, which is the binomial coefficient. The coefficients supply the shape; p
supplies the tilt.

### The symbols

X is the number of successes, a random variable taking values 0 to n. k is one
such value. n is the number of trials, fixed in advance. p is the success
probability on each trial, between 0 and 1, and 1−p is the failure
probability, often written q. C(n,k) is the binomial coefficient
$n!/(k!(n-k)!)$, with 0! taken as 1. The notation $X\sim\mathrm{Bin}(n,p)$
records that X has this distribution.

### The discovery

The coefficients are far older than the probability. They appear in Chinese
and Islamic mathematics centuries before there was a calculus of chance, and
Pascal’s treatise on the triangle gave them their modern study. The
probability arrives with Jakob Bernoulli’s Ars Conjectandi, published in 1713,
which proved that the observed proportion of successes converges to p as n
grows. That was the first law of large numbers, and it was established for
this distribution.

De Moivre went further in the 1730s, showing that the binomial’s shape
approaches a smooth curve as n grows, which is the normal approximation before
the normal distribution had a name. The label “binomial distribution” is later
still. These dates await a check against the recorded works before they can be treated as
settled.

### The insight

Independence converts a count into a product. For a specified sequence of
successes and failures the probability is a product of n factors, each equal
to p or to 1−p, so it depends only on how many of each the sequence contains.
Every sequence with k successes therefore carries the same probability,
$p^{k}(1-p)^{n-k}$. The distribution is then a counting problem: multiply that
common probability by the number of sequences.

This is why the binomial theorem belongs here rather than in a separate
chapter. Summing the formula over k is expanding $(p+(1-p))^{n}$, so the total
is 1 and normalisation comes free. The same expansion yields the mean and the
variance by differentiation, for anyone who prefers algebra to indicators.

### The demonstration

Take $n=20$ and $p=0.7$, so the mean count is 14. The formula gives

$$
P(X=14)=\binom{20}{14}(0.7)^{14}(0.3)^{6}\approx0.1916,
\qquad
P(X=7)=\binom{20}{7}(0.7)^{7}(0.3)^{13}\approx0.0010.
$$

The ratio is about 188, so the count at the mean is nearly two hundred times
as likely as a count seven below it. That asymmetry is a property of the skew
for $p\neq1/2$, not an arithmetical accident.

The coefficient pulls the other way. Fourteen successes can be arranged in
38,760 ways and seven in 77,520, so the smaller count has twice as many
arrangements; the probability factor $(0.7/0.3)^{7}\approx376.6$ more than
makes up the difference. Fourteen is also the most likely single count, since
$(n+1)p=14.7$ and the mode of a binomial is the integer part of that product.

Normalisation is a single line of algebra:

$$
\sum_{k=0}^{n}\binom{n}{k}p^{k}(1-p)^{n-k}=(p+(1-p))^{n}=1.
$$

The moments follow from the indicator decomposition. With
$X=I_{1}+\cdots+I_{20}$ and $E[I_{j}]=0.7$, the mean is $20\times0.7=14$; with
$\operatorname{Var}(I_{j})=0.7\times0.3=0.21$ and independence, the variance
is $20\times0.21=4.2$, so the standard deviation is about 2.05.

The lower tail is thin. Summing the mass function from 0 to 10 gives
$P(X\le10)\approx0.048$, about one sequence in twenty-one. A run that far
below the mean is unusual but not extraordinary, which is the practical reason
a single sample of twenty cannot settle whether a player’s rate really is
seventy per cent.

### The significance

The binomial sits behind polling margins, acceptance sampling, clinical trial
counts and the null distribution of the sign test. A poll of 1,000 voters with
$p=0.5$ has standard deviation $\sqrt{1000\times0.25}\approx15.8$ voters,
which is 1.6 percentage points; two standard deviations come to about 3.1
points. The familiar margin of error is this standard deviation in disguise.

The distribution is also the parent of two others. Let n grow with np held
fixed and the Poisson law emerges; let n grow with p fixed away from 0 and 1
and the normal density emerges. Both limits are treated in their own entries,
and both start here.

### The connections

**[013](#w013)** presents the coefficients as a triangle, which is the
counting half of the formula. **[150](#w150)** takes the limit with n large
and p small at fixed np and obtains the Poisson law. **[151](#w151)** takes
the limit with p fixed and obtains the density de Moivre first saw.

### The reflection

The formula is short because independence does the work and leaves only a
count behind. Where independence fails, in infections within households or
votes within districts, the binomial still supplies the vocabulary but not the
answer, and the coefficients are no longer enough.
