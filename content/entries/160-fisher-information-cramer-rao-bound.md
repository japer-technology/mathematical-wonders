---
id: '160'
slug: fisher-information-cramer-rao-bound
title: Fisher information and Cramér–Rao bound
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
  latex: '\operatorname{Var} (\hat{\theta}) \ge 1/I(\theta)'
  source: Var(θ̂) ≥ 1/I(θ)
  confidence: high
  notes: []
symbols:
  - symbol: θ
    meaning: the unknown real parameter of the model, fixed across the sample
    status: unverified
  - symbol: θ̂
    meaning: an estimator of θ, a statistic computed from the sample alone
    status: unverified
  - symbol: I(θ)
    meaning: the Fisher information, the variance of the score under the model with parameter θ
    status: unverified
  - symbol: Var
    meaning: variance, taken under the model with the stated parameter value
    status: unverified
  - symbol: E_θ
    meaning: expectation under the distribution indexed by θ
    status: unverified
  - symbol: ℓ(θ)
    meaning: the log-likelihood of the observed sample, the logarithm of the density at the data
    status: unverified
  - symbol: U
    meaning: the score, the derivative of the log-likelihood with respect to θ
    status: unverified
  - symbol: f(x;θ)
    meaning: the density or mass function of one observation at value x, indexed by θ
    status: unverified
  - symbol: n
    meaning: the number of independent observations in the sample
    status: unverified
connection: "the curvature of a likelihood ↔ the smallest variance an unbiased estimator can reach"
payoff: "A floor on estimator variance showing that halving uncertainty costs four times the observations"
connections:
  - '151'
  - '153'
  - '148'
sources: []
status: editorial-review
accessibility:
  spoken: The variance of any unbiased estimator of a parameter is at least one divided by the Fisher information that the data carry about that parameter.
  equations:
    - alt: The expected value of the score is zero, because the derivative with respect to the parameter of the integral of the density equals the derivative of the constant one.
      note: the score has mean zero
    - alt: The expected value of the score multiplied by the estimator equals the derivative with respect to the parameter of the estimator’s expectation, which is the derivative of the parameter itself, hence one.
      note: unbiasedness gives unit covariance
    - alt: One equals the squared covariance between the score and the estimator, which is at most the variance of the score multiplied by the variance of the estimator, that is, the Fisher information times that variance.
      note: the Cauchy–Schwarz step that yields the bound
    - alt: The information about the mean of a normal distribution with known standard deviation equals the expected squared deviation divided by the fourth power of the standard deviation, which reduces to one over the variance.
      note: works the normal case for the mean
  status: auto
editorial:
  imported: false
  word_count: 1114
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
    - Cramér's 1946 book is verified as the independent statement of the bound but has no entry in research/references.bib yet (key cramer1946 proposed)
    - the regularity conditions are stated informally and need a precise formulation, including the version of the differentiation condition assumed, before mathematical review
    - the uniform-distribution counterexample computes correctly, but a citation for the standard treatment of non-regular models is still missing (key cramer1946 proposed)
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

Halving the uncertainty of an average costs four times the observations. Every
measurement programme meets this arithmetic, and it is not a property of
instruments. It is a theorem about how much a probability distribution can say
about its own parameter, and the quantity that sets the price is called
information.

The theorem has an edge, and the edge matters. It constrains unbiased estimators,
and only those; a biased one can have smaller mean squared error. Reading the
bound correctly means seeing both what it forbids and whom it forbids it to.

### The expression

An inequality between the variance of an estimator and the reciprocal of a
functional of the model. The parameter $\theta$ is fixed and unknown, $\hat\theta$
is a statistic computed from $n$ observations, and the inequality must hold at
every $\theta$ in an open set.

Three conditions carry the proof. The estimator must be unbiased,
$E_\theta[\hat\theta]=\theta$. The density must be regular: its support cannot
depend on $\theta$, differentiation under the integral sign must be legitimate,
and $0<I(\theta)<\infty$. And the variance must be finite. The statement is a
floor, not a construction. It says that no unbiased estimator does better; it does
not say that one exists which reaches the floor.

### The meaning

Fisher information measures the curvature of the log-likelihood. If the
log-likelihood is sharply peaked at the true parameter, two nearby values produce
distributions different enough for the data to tell them apart. If it is flat,
they do not. The variance of the score is that sharpness turned into a number,
and its reciprocal is the smallest variance an unbiased estimator can have, so
information is precision in the literal sense of one over variance.

Two consequences follow from the definition. Information adds over independent
observations, because scores add and their variances add, so $n$ observations
carry $nI(\theta)$ and the standard error falls like $1/\sqrt{n}$. And
information belongs to the experiment rather than to the analyst: a better design
raises it before any data are collected.

### The symbols

$\theta$ is the unknown real parameter and $\hat\theta$ its estimator, a function
of the sample alone. The density of one observation is $f(x;\theta)$, its
logarithm is $\ell(\theta)=\log f(X;\theta)$, and the score
$U(\theta)=\partial_\theta \ell(\theta)$ is the derivative of the log-likelihood.
$I(\theta)=E_\theta[U(\theta)^2]$ is the Fisher information, and
$\operatorname{Var}_\theta$ is variance under the model with parameter $\theta$.
The sample size is $n$. Every symbol appears in the front-matter table with its
status.

### The discovery

Ronald Fisher introduced the information quantity in 1922, in a paper on the
mathematical foundations of theoretical statistics, where it measured how much a
sample reveals about a parameter. The variance bound came later and twice over:
C. R. Rao published it in 1945 and Harald Cramér in 1946, which is why the names
appear in that order and why either order is defensible.

The two decades between the concept and the inequality are worth noticing. Fisher
was concerned with the asymptotic behaviour of estimators; a finite-sample floor
needed a separate argument, and the argument turned out to be a covariance
inequality of a kind statisticians already had. Both priority claims need the
bibliographic record checked.

### The insight

The bound is Cauchy–Schwarz applied to two quantities that unbiasedness ties
together. The score has mean zero, and its covariance with any unbiased estimator
is exactly one. Neither fact is obvious, but both are short to prove, and once
they are in place the rest is immediate: a squared covariance cannot exceed the
product of the variances.

The conceptual content is a statement about tracking. An unbiased estimator must,
on average, move with the data exactly as fast as the likelihood moves; that is
what a unit covariance means. It cannot move faster, because a correlation cannot
exceed one. The information is the speed of the likelihood, and the bound says
the estimator’s variance is at least one over that speed.

### The demonstration

Write $U$ for the score of the whole sample. Its mean is zero, because the
density integrates to one:

$$
E_\theta[U]=\int \partial_\theta f(x;\theta)\,dx
=\partial_\theta\int f(x;\theta)\,dx=0.
$$

For an unbiased estimator the covariance with the score is one, since

$$
E_\theta[U\hat\theta]=\partial_\theta E_\theta[\hat\theta]=1
$$

and $\hat\theta$ does not depend on $\theta$. Cauchy–Schwarz then gives

$$
1=\operatorname{Cov}(U,\hat\theta)^2
\le\operatorname{Var}(U)\operatorname{Var}(\hat\theta)
=I(\theta)\operatorname{Var}(\hat\theta).
$$

In the normal case with $\sigma$ known and $\theta=\mu$, the derivative of the
log-likelihood is $(x-\mu)/\sigma^2$, so

$$
I(\mu)=E\left[\left(\frac{X-\mu}{\sigma^2}\right)^{2}\right]
=\frac{\sigma^2}{\sigma^4}=\frac{1}{\sigma^2}.
$$

For $n$ observations the information is $n/\sigma^2$ and the floor is
$\sigma^2/n$, which the sample mean attains exactly. With $\sigma=2$ and $n=25$
both sides equal $0.16$. Here the bound is not a limitation but a description.

The regularity condition is not decoration. Take the uniform law on $[0,\theta]$,
where the support moves with the parameter and the differentiation above is
illegitimate. The formal calculation gives $I=1/\theta^2$ and a floor of
$\theta^2$, yet $(n+1)M/n$, where $M$ is the largest observation, is unbiased
and has variance $\theta^2/(n(n+2))$, which for $n=10$ and $\theta=1$ is
$1/120$, far below $1$.
The bound fails where its hypotheses fail, and the failure teaches something: the
maximum of a sample of uniforms converges at rate $1/n$, not $1/\sqrt{n}$.

### The significance

For regular models the floor is asymptotically attainable. The maximum
likelihood estimator is asymptotically normal with variance $1/(nI(\theta))$, so
the bound describes the limiting variance of the standard method rather than a
barrier that good estimators merely approach.

The bound also turns experimental design into an optimisation. Where the
information depends on where observations are taken, maximising $I$ is the same
as minimising the variance of the eventual estimate, and the calculation can be
done before any data arrive. In physics the same structure returns as the quantum
Cramér–Rao bound, with the state in place of the density.

The caveat is worth keeping. Unbiasedness is a choice, and a biased estimator
with smaller mean squared error is not a counterexample. The bound constrains a
class, and it is honest only when the class is named.

### The connections

**[151](#w151)** is the case where the bound is attained exactly, with
information $1/\sigma^2$ and variance $\sigma^2/n$. **[153](#w153)** explains why
the floor is reached in the limit: applied to the score, the central limit
theorem gives the maximum likelihood estimator its normal law with that variance.
**[148](#w148)** is the tower property, the conditioning identity that makes the
scores of distinct observations uncorrelated, and so makes information add across
a sample.

### The reflection

Information is a property of the experiment, and precision is something the data
permit rather than something an estimator achieves. The bound converts a question
about what can be known into a number with units of inverse variance, and the
number is fixed before the first observation is taken.
