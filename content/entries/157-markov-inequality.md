---
id: '157'
slug: markov-inequality
title: Markov’s inequality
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
  latex: P(X\ge a) \le E[X]/a
  source: P(X≥a) ≤ E[X]/a
  confidence: high
  notes: []
symbols:
  - symbol: X
    meaning: a nonnegative random variable with finite expectation
    status: unverified
  - symbol: a
    meaning: a positive threshold, the value whose exceedance is being bounded
    status: unverified
  - symbol: E[X]
    meaning: the expectation of X, the only feature of the distribution the bound uses
    status: unverified
  - symbol: P
    meaning: probability with respect to the law of X
    status: unverified
  - symbol: μ
    meaning: the mean of X, written E[X] and used in the centring that produces Chebyshev’s inequality
    status: unverified
connection: "a mean ↔ a bound on how often a variable exceeds a threshold"
connections:
  - '158'
  - '159'
  - '152'
sources: []
status: draft
accessibility:
  spoken: The probability that a nonnegative random variable is at least a is at most its expectation divided by a.
  equations:
    - alt: The expectation of X equals the integral from zero to infinity of the probability that X is at least t.
      note: the layer-cake identity used to show what the bound sees
    - alt: a times the indicator of the event that X is at least a is at most X, for every outcome.
      note: the pointwise comparison that proves the inequality
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - the sharpness argument is stated for two-point laws only and needs a general tightness statement reviewed
    - the Markov, Chebyshev, Bienaymé and Erdős attributions rest on secondary accounts that have not yet been checked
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

An insurer knows that the average claim is £400. What can it say about the
chance of a claim above £4000? With no further information, at most one in
ten. A single number about the centre of a distribution caps a probability far
out in the tail. Markov’s inequality is that cap, and it is the strongest
statement a mean alone can support. The proof takes one line, and the
looseness of the result is part of its content: every sharper bound must
assume something the mean does not know.

### The expression

This is an inequality between a tail probability and a ratio of two numbers.
Three conditions are built in: $X$ is nonnegative, $a$ is positive, and $E[X]$
is finite. Nothing else is assumed, not independence, not a variance, not
symmetry.

The inequality is one-sided. It bounds $P(X\ge a)$ from above and says nothing
about $P(X\le-a)$ unless the variable is nonnegative. When $a\le E[X]$ the
right side is at least one and the statement is true and empty; the content
lies in the regime $a>E[X]$.

A strict version replaces the event by $X>a$, and both forms hold. The
difference is a set of probability zero in the continuous case, and matters
only for discrete laws.

### The meaning

The mean is a weighted average, so if a fraction $p$ of the probability sits
at or above $a$, the mean is at least $pa$. Rearranged, $p\le\mu/a$. A small
mean forces a thin tail, not because the tail is directly constrained, but
because a heavy tail would drag the mean upwards.

The same fact has an integral form. The mean is the area under the tail:

$$
\mathbb{E}[X]=\int_0^\infty P(X\ge t)\,dt.
$$

Markov’s inequality says the integrand is at most $\mathbb{E}[X]/t$ at every
$t$, the sharpest pointwise statement that uses only the integral’s value.

The bound is therefore a constraint on a distribution rather than a summary of
it. It is tight for a two-point law and loose for almost everything else.

### The symbols

$X$ is a nonnegative random variable, so $X\ge0$ for every outcome, and $a$ is
a positive threshold chosen by the user of the bound. $\mu=E[X]$ is its mean,
the same quantity written $E[X]$ inside the display. $P$ is probability under
the law of $X$. The indicator $\mathbf{1}\{X\ge a\}$ is the random variable
that equals one when the event occurs and zero otherwise, and it is what turns
an event into something that can be averaged.

### The discovery

The bound carries Andrey Markov’s name, and it belongs to the method of
moments that Chebyshev built and his students extended. Chebyshev’s own
inequality of 1867 is the special case obtained by applying the argument to
$(X-\mu)^2$, and a version of the same comparison appears in Bienaymé’s work
of 1853.

Markov used the inequality in the 1880s and 1890s to push limit theorems
beyond independent sequences, which is how the general first-moment bound
acquired his name rather than Chebyshev’s. The same comparison became the
first tool of the probabilistic method, proving that an object with a required
property exists when the expected number of failures is below one. These
attributions are standard and have not been checked against the papers for
this edition.

### The insight

The proof is one comparison, valid outcome by outcome:

$$
a\,\mathbf{1}\{X\ge a\}\le X.
$$

When $X<a$ the left side is zero; when $X\ge a$ it is $a$, which is at most
$X$ by the definition of the event. Taking expectations and dividing by $a>0$
gives the inequality, with no further hypothesis used.

That comparison is also a template. Pick any nonnegative function $g$ whose
expectation can be computed and any set $A$; then
$P(X\in A)\le E[g(X)]/\inf_{A}g$. Markov takes $g(x)=x$ on $[a,\infty)$,
Chebyshev takes $g(x)=(x-\mu)^2$ on the two tails, and Chernoff takes
$g(x)=e^{tx}$. Each is the same inequality with a different choice of what to
average.

No bound of this kind can be improved without extra assumptions. A two-point
distribution attains equality, so any claim that uses only the mean is
defeated by that distribution.

### The demonstration

Roll a fair die, so $E[X]=3.5$, and ask for the chance of at least $5$. Markov
gives $3.5/5=0.7$, while the exact probability is $1/3$. The bound is valid
and useless.

An exponential variable of rate one shows how the gap behaves. At $a=2$ the
exact tail is $e^{-2}=0.1353$ and the bound is $0.5$. At $a=10$ the exact tail
is $4.54\times10^{-5}$ and the bound is $0.1$. The bound decays like $1/a$
while the truth decays exponentially, so the ratio is unbounded.

Sharpness is easy to see. Let $X=10$ with probability $0.1$ and $X=0$
otherwise. Then $E[X]=1$, and $P(X\ge10)=0.1=E[X]/10$ exactly. For any $a>\mu$
a two-point law attains the bound, so no constant below one can appear.

The integral form can be checked on the same die. Summing the tail
probabilities over the integers gives $(6+5+4+3+2+1)/6=3.5$, which is the
mean. The identity explains what the bound sees and what it ignores: it knows
the area under the tail function, not the shape of the tail.

Extra information improves the bound, but not always. Chebyshev applied to the
exponential at $a=3$ gives $P(X\ge3)\le P(|X-1|\ge2)\le1/4=0.25$, against
Markov’s $1/3$ and the true $0.0498$. The optimised Chernoff bound at $a=3$ is
$3e^{-2}=0.406$, worse than Markov. At $a=10$ the same Chernoff bound is
$1.23\times10^{-3}$, far better than Markov’s $0.1$. Sharper is a property of
the regime, not of the method.

### The significance

The weak law of large numbers is a corollary. Apply Chebyshev, which is Markov
applied to a square, to the sample mean, and the probability of an error
larger than $\varepsilon$ falls like $1/n$. That was the first general route
to the law, and it is still the shortest.

In the analysis of algorithms the bound justifies the phrase “expected running
time”. If the expectation is $T$, the chance of exceeding $10T$ is at most one
tenth, whatever the distribution of running times. In the probabilistic method
the same step proves existence: if the expected number of bad objects is below
one, some object has none.

Every stronger concentration inequality refines this one. Hoeffding, Azuma and
Bernstein each add structure — boundedness, independence, a variance proxy —
and each addition buys faster decay than $1/a$.

### The connections

**[158](#w158)** is Markov applied to $(X-\mu)^2$, which converts a first
moment into a second and produces the $1/k^2$ tail. **[159](#w159)** is Markov
applied to $e^{tX}$, which turns a tail into a moment-generating function and
yields exponential decay. **[152](#w152)** uses the first of these to prove
the weak law, so the limit theorem rests on this one-line comparison.

### The reflection

A mean constrains a distribution without describing it. The inequality is
sharp for exactly one shape, the two-point law, which is why any statement
about a tail that uses only the mean can be matched, and never beaten, by a
distribution with all its mass at two points.
