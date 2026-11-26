---
id: '156'
slug: jensen-inequality
title: Jensen’s inequality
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
  latex: '\varphi\ \text{convex}\ \Rightarrow\ \varphi(\mathbb{E}X)\le\mathbb{E}\varphi(X)'
  source: φ(E[X]) ≤ E[φ(X)] for convex φ
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: φ
    meaning: a convex real-valued function defined on an interval containing the values of X
    status: unverified
  - symbol: X
    meaning: a random variable whose expectation and whose transformed expectation both exist
    status: unverified
  - symbol: E
    meaning: expectation with respect to the law of X
    status: unverified
  - symbol: μ
    meaning: the expectation of X, the point at which the function is evaluated on the left
    status: unverified
  - symbol: Var(X)
    meaning: the variance of X, which sets the size of the gap to second order
    status: unverified
  - symbol: G
    meaning: a sub-sigma-algebra representing information available, used in the conditional form
    status: unverified
connection: "curvature of a function ↔ the gap between two kinds of average"
connections:
  - '148'
  - '160'
  - '161'
sources: []
status: draft
accessibility:
  spoken: For a convex function phi, phi applied to the expectation of X is at most the expectation of phi applied to X.
  equations:
    - alt: A convex function at any point lies above its tangent line at that point, so phi of x is at least phi of mu plus phi prime of mu times x minus mu.
      note: the supporting-line inequality that proves Jensen’s inequality
    - alt: The gap between the expected value of phi of X and phi of the expected value of X is approximately one half of phi double prime at mu times the variance of X.
      note: the second-order size of the gap
    - alt: The Kullback–Leibler divergence between p and q equals one half of log two thirds plus one half of log two, which is 0.143841 and is nonnegative.
      note: the Gibbs inequality computed in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1109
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
    - the equality conditions are stated informally and need a measure-theoretic check, including the case where the expectation is infinite
    - the 1906 date and the journal for Jensen’s paper rest on a secondary account that is not yet recorded as a bibliography entry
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

The numbers 1 and 3 have average 2, and the average of their squares is 5,
which is larger than 4. Squaring after averaging and averaging after squaring
are different operations, and for the square the order matters in a fixed
direction. Jensen’s inequality says the same holds for every convex function,
and that the size of the discrepancy measures how much the function bends. The
observation is short enough to state in one line, and it governs the bias of
nonlinear estimators and the sign of every information inequality.

### The expression

This is an inequality between two numbers computed from the same random
variable $X$ and the same function $\varphi$. On the left the function is
applied to the mean; on the right the mean is taken of the function. Convexity
of $\varphi$ is the hypothesis: for any two points, the chord joining them
lies above the graph.

The inequality holds when $\varphi$ is convex on an interval containing the
support of $X$ and $E[X]$ is finite. If $E[\varphi(X)]$ is infinite, the
inequality is true and empty. Equality holds when $X$ is constant, or when
$\varphi$ is affine on the smallest interval carrying the mass; for strictly
convex $\varphi$ the second case collapses to the first.

A conditional form is often what gets used: for any random variable $Y$,
$E[\varphi(X)\mid Y]\ge\varphi(E[X\mid Y])$ holds pointwise.

### The meaning

Convexity is a statement about tangents. At any point the graph has a
supporting line that touches it there and lies below it everywhere, and
averaging that line against the distribution of $X$ gives the inequality at
once: the linear term washes out and what remains is curvature.

The gap is therefore not an error to be discarded. For a twice differentiable
$\varphi$ it is approximately $\tfrac12\varphi''(\mu)\operatorname{Var}(X)$,
which makes the inequality a statement that dispersion costs something when
the function is convex, and saves something when it is concave. Risk aversion,
the bias of a transformed estimator and the sign of entropy inequalities are
all this one gap.

### The symbols

$\varphi$ is convex on an interval $I$, meaning that
$\varphi((1-t)x+ty)\le(1-t)\varphi(x)+t\varphi(y)$ for $t$ between $0$ and
$1$. $X$ is a random variable taking values in $I$, and $E$ is expectation
with respect to its law. $\mu=E[X]$ is the point where $\varphi$ is evaluated
on the left. $\varphi''(\mu)$ is the curvature at the mean, which may be zero.
$\operatorname{Var}(X)$ is the variance, and $G$ denotes the information
available in the conditional form, a sub-sigma-algebra of the underlying
space.

### The discovery

Johan Jensen published the inequality in 1906, in a paper on convex functions
and inequalities between mean values. Special cases were already known,
particularly for power functions, but Jensen’s contribution was the general
statement for a convex function together with the terminology that made
convexity a working hypothesis rather than a collection of examples.

The result moved from analysis into probability during the twentieth century,
when expectation became an integral over a probability space and the
inequality became a tool for bounding transformed averages. Its later career
is unusually wide for a one-line statement: information theory, statistics,
economics and optimisation each use it as a primitive. The attribution to
Jensen is standard and has not been checked against the original paper for
this edition.

### The insight

The single idea is the supporting line. Convexity means that at every interior
point $\mu$ there is an affine function $\ell$ with $\ell(\mu)=\varphi(\mu)$
and $\ell(x)\le\varphi(x)$ for every $x$ in the interval:

$$
\varphi(x)\ge\varphi(\mu)+\varphi'(\mu)(x-\mu).
$$

Substitute $X$ for $x$, take expectations, and use monotonicity: the
expectation of the right side is $\varphi(\mu)$, since the linear term
averages to zero. That is the whole proof, and its only inputs are the tangent
inequality and the fact that expectation preserves order.

With two-point support, the inequality is exactly the chord condition that
defines convexity, so the probabilistic statement and the geometric definition
coincide. The equality cases and the second-order expansion follow from how far
the graph sits above its tangent.

### The demonstration

Let $X$ take the values $1$ and $3$ with probability one half each, and let
$\varphi(x)=x^2$. Then $E[X]=2$, so $\varphi(E[X])=4$, while
$E[\varphi(X)]=(1+9)/2=5$. The gap is $1$.

The gap has a formula. Expanding about the mean,

$$
\mathbb{E}\bigl[\varphi(X)\bigr]-\varphi\bigl(\mathbb{E}[X]\bigr)
\approx\tfrac12\varphi''(\mu)\operatorname{Var}(X),
$$

and here $\varphi''=2$ and $\operatorname{Var}(X)=1$, so the right side is $1$
exactly; a quadratic has no higher terms to neglect.

Reverse the curvature and the inequality reverses. With $\varphi=\log$ and the
same $X$, $\log 2=0.693147$ while $(\log 1+\log 3)/2=0.549306$, so the concave
case gives the opposite sign. The same numbers test $\varphi(x)=1/x$, which is
convex on the positive reals: $E[1/X]=(1+1/3)/2=0.6667$, and $1/E[X]=0.5$, so
the expectation of the reciprocal exceeds the reciprocal of the expectation.

Jensen applied to $-\log$ produces the Gibbs inequality. Take $p=(0.5,0.5)$
and $q=(0.75,0.25)$. Then

$$
\mathrm{KL}(p\Vert q)=\sum_i p_i\log\frac{p_i}{q_i}
=0.5\log\frac{0.5}{0.75}+0.5\log\frac{0.5}{0.25}=0.143841\ge0,
$$

which is Jensen’s gap for the convex function $-\log$ applied to the
likelihood ratio $q/p$. The two terms have opposite signs, $-0.202733$ and
$+0.346574$; their sum is the information gained.

A simulation checks the direction once more. For $200000$ draws from an
exponential distribution with rate one and $\varphi(x)=\sqrt x$, the sample
mean of $\sqrt X$ was $0.8854$ against $\sqrt{E[X]}=1$. The concave square
root pushes the average down, as the inequality requires.

### The significance

The arithmetic–geometric mean inequality is Jensen with $\varphi=-\log$: the
logarithm of the average exceeds the average of the logarithms, and
exponentiating gives the familiar statement. Cauchy–Schwarz is Jensen for the
square, applied to a suitable inner product.

In statistics the inequality is a working tool. The EM algorithm maximises a
likelihood indirectly by constructing a lower bound from Jensen and increasing
that bound, which is why its likelihood never decreases. Variational inference
uses the same construction, and the bound it optimises is a Jensen gap.

In finance, a concave utility function makes $E[u(X)]\le u(E[X])$: a
risk-averse agent values a gamble below its certain equivalent, and the
shortfall is the risk premium. The size of that premium is the curvature term
computed above.

### The connections

**[148](#w148)** is the conditional form of this inequality, and the tower
property is what makes the conditional version composable: information cannot
increase a convex expectation. **[160](#w160)** inherits the mechanism, since the
Cramér–Rao bound is Cauchy–Schwarz, itself Jensen for a square. **[161](#w161)**
bounds entropy by $\log|A|$ because the logarithm is concave, so the uniform
distribution maximises it.

### The reflection

Jensen fixes the direction of the error made when an average of a nonlinear
function is replaced by the function of the average. To second order that
error is half the variance times the curvature, so dispersion is not a
nuisance term. It is the quantity the inequality measures.
