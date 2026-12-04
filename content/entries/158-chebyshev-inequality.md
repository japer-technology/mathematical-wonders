---
id: '158'
slug: chebyshev-inequality
title: Chebyshev’s inequality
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
  latex: P(|X-\mu |\ge k\sigma) \le 1/k^{2}
  source: P(|X-μ|≥kσ) ≤ 1/k²
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: a real-valued random variable with finite mean and finite positive variance
    status: unverified
  - symbol: μ
    meaning: the mean of X, equal to the expectation E[X]
    status: unverified
  - symbol: σ
    meaning: the standard deviation of X, the positive square root of the variance
    status: unverified
  - symbol: σ²
    meaning: the variance of X, the expected value of the squared deviation from μ
    status: unverified
  - symbol: k
    meaning: a positive real number, the deviation measured in units of standard deviations
    status: unverified
  - symbol: P
    meaning: probability, evaluated under the distribution of X
    status: unverified
connection: "variance ↔ a distribution-free ceiling on tail probability"
payoff: "A distribution-free ceiling on tail probabilities using variance alone, valid for every variable with one"
connections:
  - '152'
  - '151'
sources: []
status: editorial-review
accessibility:
  spoken: The probability that a random variable lies at least k standard deviations from its mean is at most one divided by k squared, whatever its distribution, provided the variance exists.
  equations:
    - alt: The probability that X lies at least k standard deviations from its mean equals the probability that the squared deviation is at least k squared times the variance, which Markov’s inequality bounds by the variance divided by that threshold, leaving one over k squared.
      note: derives the inequality by applying Markov’s inequality to the squared deviation
  status: auto
editorial:
  imported: false
  word_count: 1290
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
    - the priority sequence is documented by Seneta's tricentenary history (recorded as seneta2013); the 1853 and 1867 primary texts themselves have not been read for this edition
    - the purpose of Des valeurs moyennes is confirmed by Chebyshev's own 1874 statement, quoted second-hand from Seneta 2013
    - the one-sided refinement is Cantelli's, Atti del Congresso Internazionale dei Matematici 6 (1928) 47-59, proposed for the bibliography (cantelli1928) (added 2026-11-27)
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

A bound that knows nothing about a distribution ought to be weak, and this one
usually is. At two standard deviations it permits a quarter of the probability to
sit in the tails, where a normal distribution leaves less than a twentieth. The
inequality is not trying to be accurate. It is trying to be true at once for
every random variable whose variance exists.

That double character is the point. The same statement that gives a useless
answer for a bell curve gives the only answer available for a distribution
nobody has described, and there it is sharp: some variables meet the bound
exactly. Why such a tool is worth having is most of what variance is for.

### The expression

An inequality between two numbers: a probability on the left, a function of $k$
on the right. It is not an identity, and it names no distribution. The
quantifier runs over every random variable $X$ with finite mean $\mu$ and
finite, strictly positive variance $\sigma^2$, and over every $k>0$.

Two conditions are easy to lose. The variance must exist, which excludes
variables whose tails make $E[X^2]$ infinite; about those the statement is
silent. And the content sits at $k>1$, since below that the right side is at
least $1$ and the inequality says nothing. Both tails are bounded at once; a
sharper one-sided version costs more structure.

### The meaning

Variance is an average of squared distance, and the inequality turns it into a
frequency by a budget argument. A deviation of size $k\sigma$ contributes
$k^2\sigma^2$ to the average of squared deviations. If such deviations happened a
fraction $p$ of the time, that average would be at least $pk^2\sigma^2$, so
$p\le1/k^2$.

Read that way, the result is bookkeeping, not bell curves: each excursion is
expensive, so expensive excursions are rare. Shape never enters the ledger, only
the total; that is why the argument survives the loss of every distributional
assumption except the second moment. Both sides are also unchanged when $X$ is
rescaled by a positive constant, so the statement concerns position measured in
standard deviations.

### The symbols

$X$ is a real-valued random variable and $\mu=E[X]$ is its mean. The constant
case $\sigma=0$ is excluded, since the inequality is then vacuous rather than
false. The variance is $\sigma^2=E[(X-\mu)^2]$ and $\sigma$ is its positive
square root, so $\sigma$ carries the units of $X$ while $k$ carries none. Here
$k$ is a dimensionless multiple of the standard deviation, $P$ is probability
under the law of $X$, and $|X-\mu|\ge k\sigma$ is the event that $X$ lies in
either tail. The front-matter table records each symbol.

### The discovery

The inequality is usually attached to Pafnuty Chebyshev, who published it in
1867. The attachment is not exclusive: Irénée-Jules Bienaymé had printed an
equivalent argument in 1853, which is why French texts call it the
Bienaymé–Chebyshev inequality. Priority is not something this entry can settle
without primary sources.

Chebyshev’s use for it is clearer. He wanted a limit theorem for averages that
did not presuppose a distribution, and the inequality supplied one, because it
needs nothing but the variance. His student Andrey Markov extended the method
under wider conditions. The result entered the textbooks as a lemma, which is
about what it is; its standing comes from what the lemma allowed.

### The insight

Let $Y$ be nonnegative with finite mean. Markov’s inequality says
$P(Y\ge a)\le E[Y]/a$, which is close to a tautology and is the whole engine. The
step that yields Chebyshev is the choice of $Y$: apply Markov to $(X-\mu)^2$ with
threshold $k^2\sigma^2$. Squaring is increasing on nonnegative numbers, so the
event $(X-\mu)^2\ge k^2\sigma^2$ is exactly $|X-\mu|\ge k\sigma$, and the variance
cancels out of the answer.

Nothing else about $X$ is used, so nothing else can appear. That is strength and
limitation together: the bound is universal because its proof is blind, and loose
because symmetry, bounded support and independence have all been discarded.

Equality requires the squared deviation to sit at $0$ or at $k^2\sigma^2$ and
nowhere between, which a continuous distribution cannot manage: the exact cases
are discrete.

### The demonstration

Apply Markov’s inequality to the squared deviation:

$$
P(|X-\mu|\ge k\sigma)=P\bigl((X-\mu)^2\ge k^2\sigma^2\bigr)
\le\frac{E[(X-\mu)^2]}{k^2\sigma^2}=\frac{1}{k^2}.
$$

Now build a variable that meets the bound. Let $X$ be $0$ with probability $3/4$
and $+1$ or $-1$ with probability $1/8$ each. Its mean is $0$ and its second
moment is $2\cdot\frac18\cdot1=\frac14$, so $\sigma=\frac12$ and $2\sigma=1$.
The event $|X|\ge1$ has probability $2/8=1/4$, which equals $1/k^2$ at $k=2$.
Equality, not approximation.

The recipe generalises: mass $1/(2k^2)$ at each of $\pm k\sigma$ and the
remainder at the mean gives variance $\sigma^2$ and tail probability exactly
$1/k^2$.

A normal distribution shows the other side of the ledger. At $k=2$ its two-sided
tail is $0.0455$ against a bound of $0.25$. At $k=3$ it is $0.0027$ against
$0.111$, a factor of $41$. At $k=4$ it is $0.000063$ against $0.0625$, a factor
of about a thousand. Every comparison is a valid bound and a poor estimate.

The one-sided case deserves separating, since the two-sided bound pays for a
symmetry it does not need. Cantelli’s inequality gives
$P(X-\mu\ge k\sigma)\le1/(1+k^2)$, attained by putting mass $1/(1+k^2)$ at
$\mu+k\sigma$ and the rest at $\mu-\sigma/k$. At $k=1$ the two-sided bound is
vacuous while this one already says one half.

### The significance

The historical consequence is still the standard proof of the weak law of large
numbers. For independent observations with a common mean and variance, the sample
mean has variance $\sigma^2/n$, so
$P(|\bar X_n-\mu|\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)$. With $\sigma=2$,
$n=100$ and $\varepsilon=1$ the bound is $0.04$: a hundred observations hold the
average within one unit of its mean with probability at least $0.96$, with no
assumption about the shape of the distribution.

The practical consequence is sample-size planning that survives a surprise, at a
price visible in that $0.04$. The structural consequence is a ladder. Markov uses
the first moment, Chebyshev the second, and the exponential bounds use the whole
moment generating function. Each rung adds a hypothesis and buys a stronger
conclusion; the mechanism does not change.

### The connections

The derivation above is Markov’s inequality — the one-line tail bound a mean
alone supports — applied to $(X-\mu)^2$; the two bounds differ by one substitution.
**[152](#w152)** takes this inequality as its standard proof, since the variance
of a sample mean shrinks like $1/n$ and the bound then tends to zero.
**[151](#w151)** supplies the contrast that measures the price of universality:
at two, three and four standard deviations the normal tails are smaller than this
bound by factors of five, forty and a thousand.

### The reflection

Calling the inequality weak misses what it is for. It states the constraint that
a finite variance imposes and nothing else, so the gap between it and the truth
measures how much structure the variance fails to capture. Where that gap closes,
the distribution has been pushed into its worst possible shape, and no further
argument will improve the guarantee.
