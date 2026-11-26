---
id: '159'
slug: chernoff-bounds
title: Chernoff bounds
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
  latex: 'P(S_n\ge a)\le\exp\left(-\sup_{t>0}\left(ta-\log\mathbb{E}e^{tS_n}\right)\right)'
  source: tail probabilities ≤ exponentially small bounds
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: X_i
    meaning: the i-th of n independent real-valued random variables being summed
    status: unverified
  - symbol: S_n
    meaning: the sum of the n random variables, written X one plus up to X n
    status: unverified
  - symbol: n
    meaning: the number of independent terms in the sum
    status: unverified
  - symbol: a
    meaning: the threshold whose exceedance is the upper tail event
    status: unverified
  - symbol: t
    meaning: a positive dial chosen by the proof, not a quantity of the problem
    status: unverified
  - symbol: M_n(t)
    meaning: the moment generating function of the sum, the expectation of e to the power t times the sum
    status: unverified
  - symbol: D(x‖p)
    meaning: the relative entropy in nats between a Bernoulli law with success probability x and one with success probability p
    status: unverified
  - symbol: μ
    meaning: the mean of a single summand, or of a single observation
    status: unverified
connection: "a moment generating function ↔ the exponential rate of a large deviation"
connections:
  - '157'
  - '153'
  - '149'
sources: []
status: draft
accessibility:
  spoken: The probability that a sum of independent random variables exceeds a threshold by a fixed fraction of its mean is at most a quantity that falls exponentially in the number of terms, with an exponent that can be computed from the moment generating function.
  equations:
    - alt: The probability that the sum is at least a is at most exp of minus the supremum over positive t of t times a minus the logarithm of the moment generating function of the sum at t, where that moment generating function is the expected value of e to the power t times the sum.
      note: the general shape of every Chernoff bound
    - alt: The probability that the sum is at least a equals the probability that e to the power t times the sum is at least e to the power t times a, which by Markov’s inequality is at most e to the minus t times a multiplied by the expectation of e to the power t times the sum.
      note: the Markov step in the derivation
    - alt: e to the t equals x times one minus p, divided by p times one minus x, where x is a divided by n.
      note: the optimal tilt for a sum of Bernoulli variables
  status: auto
editorial:
  imported: false
  word_count: 1148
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
    - the attribution to Chernoff in 1952, and the earlier appearance of the same argument in Lundberg and Cramér, rest on secondary accounts and await a check against the recorded works
    - the identity between the optimised exponent and n times the relative entropy is verified numerically here and needs independent mathematical review
    - Hoeffding’s bounded-variable corollary is quoted without a source and its constant needs checking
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

A thousand fair coins land heads six hundred times with probability about one
part in seven billion. Told only the variance, Chebyshev’s inequality can say no
more than one part in forty. The gap is eight orders of magnitude, and no amount
of care with the inequality closes it.

What closes it is a change of function. Replace the sum by its exponential and
the tail stops being a statement about spread and becomes a statement about a
rate: it decays like $e^{-cn}$, with $c$ computed from the distribution. The
Chernoff bounds are the family that makes this precise.

### The expression

The source statement is verbal, and that is accurate: there is no single Chernoff
inequality, only a family, one for each distribution or class of distributions.
What the family shares is a shape. For a sum $S_n$ and a threshold $a$ above its
mean,

$$
P(S_n\ge a)\le\exp\Bigl(-\sup_{t>0}\bigl(ta-\log M_n(t)\bigr)\Bigr),
\qquad M_n(t)=E\bigl[e^{tS_n}\bigr].
$$

The condition is that $M_n(t)$ be finite for $t$ in an interval around zero,
which fails for distributions whose tails make every exponential moment
infinite. The parameter $t$ belongs to the proof, not to the problem: the
inequality holds at every $t>0$, so the best bound takes the largest exponent. A
lower tail repeats the argument with $t<0$.

### The meaning

The bound prices a rare event. Under the governing law the event is unusual;
under a reweighted law tilted towards large values it would be ordinary. The
cheapest such tilt costs a fixed number of nats per observation, and the
probability of the event is exponentially small in the number of observations, at
that rate, up to a factor growing slower than exponentially. The exponent is a
relative entropy, so the price is a distance between two laws: the one that
governs the experiment and the one that would make the surprise typical.

That is where the difference from Chebyshev lies. Chebyshev prices a deviation in
standard deviations, a second-moment currency, and its answer shrinks like
$1/n$. This bound prices it in nats, and information adds across independent
observations, so the price compounds.

### The symbols

The variables $X_i$ are independent and real, $S_n$ is their sum, $n$ the number
of terms and $a$ the threshold. The dial $t$ is a positive real chosen by the
proof. $M_n(t)=E[e^{tS_n}]$ is the moment generating function of the sum, which
factorises over independent summands. $D(x\,\|\,p)$ is the relative entropy, in
nats, between Bernoulli laws with success probabilities $x$ and $p$, and $\mu$ is
the mean of one summand. The front-matter table records each.

### The discovery

Herman Chernoff published the bound in 1952, in a paper on the efficiency of
tests built from sums of observations. The argument was not new. Exponential
moments had already served in actuarial risk theory, in Lundberg’s work of the
1920s, and in Cramér’s large-deviation theorem of the late 1930s.

What 1952 supplied was a clean statement for the binomial and an argument that
the exponent is asymptotically exact, which is why the name attached itself to
the family rather than to the device. Hoeffding’s 1963 paper added the
bounded-variable form now standard in algorithm analysis. The chronology awaits a check against the recorded works before it can be called settled.

### The insight

Markov’s inequality needs a nonnegative variable. Take $e^{tS_n}$, positive for
every real $t$, and it applies at once:
$P(e^{tS_n}\ge e^{ta})\le e^{-ta}E[e^{tS_n}]$. Two properties of the exponential
do the work: it is positive, so Markov is available, and it turns addition into
multiplication, since $e^{t(X+Y)}=e^{tX}e^{tY}$, so the expectation of the
exponential of a sum factorises over independent summands.

That factorisation is the whole point. It makes the logarithm of $M_n$ a sum of
$n$ comparable terms, so the exponent is proportional to $n$. A second moment
cannot manage this: the variance of a sum also adds, which is why Chebyshev works
at all, but it yields order $1/n$.

The last piece is the freedom to choose $t$. Each value is a different tilt, and
the best puts the threshold at the centre of the tilted law. There the exponent
becomes a relative entropy, which is why the rate carries information-theoretic
meaning and not merely analytic convenience.

### The demonstration

For $t>0$ and a threshold above the mean, one line gives the bound:

$$
P(S_n\ge a)=P\bigl(e^{tS_n}\ge e^{ta}\bigr)\le e^{-ta}E\bigl[e^{tS_n}\bigr].
$$

Let the summands be Bernoulli with success probability $p$, so $S_n$ is binomial
and $M_n(t)=(1-p+pe^t)^n$. The exponent is
$\varphi(t)=-ta+n\log(1-p+pe^t)$, whose derivative vanishes at
$pe^t/(1-p+pe^t)=x$, with $x=a/n$. Solving,

$$
e^{t}=\frac{x(1-p)}{p(1-x)},
$$

and substituting back gives $\varphi(t)=-nD(x\,\|\,p)$.

Take $p=1/2$, $n=1000$ and $a=600$, so $x=0.6$. The optimal tilt has $e^t=1.5$
and $D(0.6\,\|\,0.5)=0.0201355$ nats. The two routes can be checked at that
value: $-600(0.4055)+1000\log 1.25$ is $-243.28+223.14$, or $-20.14$, which is
$-1000D$. So the bound is $e^{-20.1355}=1.80\times10^{-9}$. The exact tail is
$1.36\times10^{-10}$: the bound is about thirteen times the truth, not thirteen
orders of magnitude. The exponent is nearly right and only the prefactor is
missing.

Chebyshev at the same point gives $0.025$, since $600$ lies $6.32$ standard
deviations from $500$ and $1/6.32^2$ is $0.025$. Against $1.36\times10^{-10}$
that is an error of eight orders of magnitude. The gap between the two columns is
the gap between a second moment and an exponential moment.

### The significance

The exponent, not the constant, carries into applications, because it fixes how
fast the sample size must grow. Estimating a proportion to within one percentage
point with failure probability one in a million needs about $73{,}000$
observations by Hoeffding’s corollary, and the $1/\varepsilon^2\log(1/\delta)$
scaling is forced by the exponential form rather than by any algorithm.

The same arithmetic underlies randomised streaming algorithms, which must hold
for every input rather than an average one; load balancing, where $n$ balls in
$n$ bins reach maximum load of order $\log n/\log\log n$; and dimension
reduction, where a random projection preserves every distance to within
$1\pm\varepsilon$ once the target dimension is of order $\log n/\varepsilon^2$.
Each asks for a sum of independent contributions to exceed a fixed fraction of
its mean, the regime where this bound applies and the central limit theorem does
not reach.

### The connections

**[157](#w157)** supplies the inequality the argument runs on; only the variable
it is applied to changes. **[153](#w153)** covers the neighbouring regime: the
central limit theorem describes deviations of order $\sqrt{n}$ and says nothing
reliable about deviations of order $n$. **[149](#w149)** is the worked case
above, and explains why the exponent is a relative entropy between the observed
fraction and the success probability.

### The reflection

The content of a Chernoff bound is its exponent, and the exponent is a distance
between two laws: the one governing the experiment and the one that would make
the rare event ordinary. A tail probability therefore measures how far the data
must be reweighted before the surprise becomes typical. That is why the bound
survives a change of distribution, and why the rate is worth computing.
