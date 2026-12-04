---
id: '063'
slug: stirling-approximation
title: Stirling’s approximation
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: n! \sim \sqrt{2\pi n}(n/e)^{n}
  source: n! ~ √(2πn)(n/e)ⁿ
  confidence: high
  notes: []
symbols:
  - symbol: n
    meaning: a positive integer, the argument of the factorial
    status: unverified
  - symbol: n!
    meaning: the product of the integers from one to n, with zero factorial equal to one by convention
    status: unverified
  - symbol: '\sim'
    meaning: asymptotic equivalence, meaning the ratio of the two sides tends to one
    status: unverified
  - symbol: e
    meaning: the base of the natural logarithm, approximately 2.71828
    status: unverified
  - symbol: π
    meaning: the circle constant, approximately 3.14159, entering through the factor square root of two pi n
    status: unverified
connection: "a product of n integers ↔ a smooth function built from e and π"
payoff: "The lesson that the square root of two pi comes from Wallis's product, a whole-sum property no finite stretch of factorials reveals"
connections:
  - '062'
  - '161'
  - '244'
sources:
  - stirling1730
  - demoivre1730
status: editorial-review
accessibility:
  spoken: n factorial is asymptotic to the square root of two pi n, multiplied by n divided by e, all raised to the power n.
  equations:
    - alt: The logarithm of n factorial equals n times the logarithm of n, minus n, plus one half the logarithm of n, plus an undetermined constant C, plus an error of order one over n.
      note: the Euler–Maclaurin form that leaves the constant open
    - alt: The logarithm of n factorial, for n equal to one thousand, is approximately one thousand times the logarithm of one thousand, minus one thousand, plus one half the logarithm of two pi times one thousand, which equals five thousand nine hundred twelve point one two eight zero nine five two.
      note: the logarithmic check at n equals 1000
  status: auto
editorial:
  imported: false
  word_count: 1277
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
    - publication details of the 1730 treatises are checked against a secondary account (Gélinas, arXiv 1701.06689); page-level details in references.bib remain unchecked
    - the Euler–Maclaurin sketch was checked in the verification wave, which confirms the constant C is genuinely undetermined by the summation; an author-level mathematical review is still not recorded
    - the entropy connection states the multinomial-to-entropy step without deriving the normalisation
    - the discovery paragraph attributes the square root of two pi to De Moivre, while the sources credit the factorial constant to Stirling with De Moivre’s own acknowledgment; the body needs the author's attention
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

Sixty factorial is an 82-digit number: $8.3209871\times10^{81}$. Multiplying it
out takes sixty steps and produces mostly noise, since only the leading digits
are wanted, and those can be had without multiplying anything at all. The
formula $\sqrt{2\pi n}(n/e)^n$ supplies them, and at $n=60$ it is wrong by one
part in seven hundred and twenty.

What makes that worth an entry is where the constants come from. The $e$ is a
logarithm meeting a sum. The $\sqrt{2\pi}$ is harder: no approximation of an
integral produces it at leading order, and it enters through a separate limit. A
formula that mixes a Riemann sum, the base of natural logarithms and a circle
constant is doing more than curve-fitting.

### The expression

The symbol $\sim$ is not equality, and it is not an approximation with an error
bound. It means that the ratio of the two sides tends to $1$ as $n\to\infty$. An
error of a million is compatible with the statement, provided the value being
approximated is larger still.

That is weaker than it looks and stronger than it sounds. It is weaker than a
convergent expansion, and says nothing about the size of the difference at a
given $n$. It is stronger than the claim that the two sides grow at the same
rate, because it fixes the constant. The refinement known as Stirling’s series
adds $1/(12n)+1/(288n^{2})+\cdots$, supplies the missing error information, and
diverges for every $n$.

### The meaning

Take logarithms and the product becomes a sum: $\log n!=\sum_{k=1}^{n}\log k$.
That sum is a right-endpoint Riemann sum for $\int_0^n\log x\,dx$, which equals
$n\log n-n$. Exponentiating gives $(n/e)^n$, the bulk of the formula.

What the Riemann sum leaves out is the discrepancy between a sum and its
integral. For an increasing integrand the sum sits above the integral, and the
gap here is about $\tfrac12\log n$ plus a constant. Exponentiating that gap turns
$\tfrac12\log n$ into $\sqrt{n}$ and the constant into $\sqrt{2\pi}$. The formula
therefore says: the integral gives the exponential growth, and the
sum-versus-integral correction gives the polynomial factor.

### The symbols

$n$ is a positive integer, and $n!$ is the product $1\cdot2\cdots n$, with
$0!=1$ by convention. The symbol $\sim$ means asymptotic equivalence, so the
ratio of the two sides tends to $1$. $e$ is the base of the natural logarithm,
$2.71828\ldots$, appearing because the integral of $\log x$ produces it. $\pi$ is
the circle constant, entering through $\sqrt{2\pi}$. The square root covers the
whole factor $\sqrt{2\pi n}$, not $\sqrt{2\pi}$ alone, and the exponent $n$
applies to the bracket $(n/e)$. The front-matter table gives each symbol with
this reading.

### The discovery

Abraham De Moivre got there first, in the 1730s, while approximating the middle
binomial coefficient and looking for the constant that makes the normal
approximation come out right. The constant itself is Stirling’s: he proved the
series with the explicit constant $\sqrt{2\pi}$ in the
Methodus Differentialis of 1730 (Proposition XXIII, via Wallis’s product), and
De Moivre’s Miscellanea analytica of the same year credits Stirling with the
series and the constant. The name attached itself to Stirling. The priority is
not in serious dispute, which is why the formula is sometimes called
De Moivre–Stirling.

The constant has a second life: it is the normalising constant of the normal
density, and De Moivre met it in exactly that form, as the limit of a sum of
binomial probabilities. The publication details of the two treatises were
checked against the recorded works on 2026-11-27.

### The insight

The mechanism is Euler–Maclaurin summation applied to $\log$, and the part worth
isolating is that the constant cannot be obtained from it. Summing $\log k$ by
the trapezoid rule leaves

$$
\log n! = n\log n-n+\tfrac12\log n+C+O(1/n)
$$

with $C$ undetermined: each refinement of the rule improves the error term
without touching $C$. The constant is a property of the whole sum, not of any
finite stretch of it.

Wallis’s product determines it. The limit
$\prod_k\frac{(2k)(2k)}{(2k-1)(2k+1)}=\frac{\pi}{2}$ can be evaluated on its own,
and comparing it with the factorial asymptotics forces $C=\tfrac12\log(2\pi)$.
That is where $\pi$ enters: not through the logarithm, but through a second limit
that pins the integration constant. The comparison is a proof sketch, not a
proof.

### The demonstration

Numbers first. At $n=10$ the exact value is $3628800$, while $\sqrt{20\pi}$ is
$7.9266546$ and $(10/e)^{10}$ is $453999.2976$, whose product is $3598695.6$.
The ratio is $0.991704$, a relative error of $8.296\times10^{-3}$, and the first
correction term predicts $1/(12n)=8.333\times10^{-3}$.

At $n=60$, $60!=8.3209871\times10^{81}$ against a formula value of
$8.3094383\times10^{81}$, an error of $1.388\times10^{-3}$ where $1/720$ is
$1.389\times10^{-3}$. At $n=100$ the error is $8.33\times10^{-4}$ and at $n=1000$
it is $8.33\times10^{-5}$, so it shrinks like $1/n$: each further digit of
accuracy costs a factor of ten in $n$, a cheap rate for a formula this short.

The logarithmic form is what makes it usable. For $n=1000$,

$$
\log n! \approx 1000\log 1000-1000+\tfrac12\log(2\pi\cdot1000)=5912.1280952,
$$

against $\log(1000!)=5912.1281785$, a difference of $8.333\times10^{-5}$, matching
$1/(12n)$ again. In this form the estimate is a statement about growth rates: the
leading term is $n\log n$, and the correction is smaller by a factor of order
$1/n$.

### The significance

Statistical mechanics runs on the formula. Boltzmann’s count of the ways to
distribute $N$ particles among energy levels is a multinomial coefficient
$N!/\prod_i n_i!$. Taking logarithms and applying Stirling turns it into
$-N\sum_i p_i\log p_i$, and that expression, multiplied by Boltzmann’s constant,
is the entropy of the macroscopic state. The passage from counting to entropy is
an application of this asymptotics, not of a separate principle.

Information theory uses the same step. The number of binary strings of length $n$
with $pn$ ones is $\binom{n}{pn}$, and Stirling gives
$\log\binom{n}{pn}\approx nH(p)$, with $H$ the binary entropy; the typical-set
argument behind source coding rests on that estimate. Algorithm analysis uses it
too, since $\log n!=\Theta(n\log n)$ is the lower bound for comparison sorting.

### The connections

**[062](#w062)** is the continuous version: $n!=\Gamma(n+1)$, and the formula is
the first term of the asymptotic expansion of $\Gamma$ along the positive axis.
**[161](#w161)** uses the combinatorial form of the estimate, since Shannon
entropy is the exponential rate of a binomial coefficient. **[244](#w244)** is
where the mechanics matter most, because Boltzmann entropy is the logarithm of a
multinomial coefficient, and Stirling is the step that turns a count of
arrangements into a sum over occupancies.

### The reflection

The formula says something exact about a quantity that looks unstructured. $n!$
is a product of $n$ unrelated integers, yet the asymptotics says its logarithm
is, to within $O(1/n)$, a smooth function of $n$ alone. That is why the factorial
can be replaced by an exponential in limits, and why thermodynamics can be
derived from counting: the discrete count and the smooth function differ by a
factor tending to one, and every macroscopic prediction is a limit in which that
factor is irrelevant.
