---
id: '146'
slug: bayes-theorem
title: Bayes’ theorem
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
  latex: 'P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}'
  source: P(A|B)=P(B|A)P(A)/P(B)
  confidence: high
  notes:
    - the source string is preserved; the LaTeX makes the conditional-probability notation and denominator explicit
symbols:
  - symbol: A
    meaning: the hypothesis or event whose probability is being updated
    status: unverified
  - symbol: B
    meaning: the observed evidence or conditioning event
    status: unverified
  - symbol: P
    meaning: a probability measure
    status: unverified
  - symbol: P(A)
    meaning: the prior probability of A before the evidence B is observed
    status: unverified
  - symbol: P(A|B)
    meaning: the posterior probability of A conditional on B
    status: unverified
  - symbol: P(B)
    meaning: the probability that the evidence B is observed
    status: unverified
  - symbol: P(B|A)
    meaning: the likelihood, the probability that B is observed conditional on A
    status: unverified
  - symbol: A∩B
    meaning: the event that both A and B occur
    status: unverified
connection: "evidence ↔ a normalised update of prior probabilities"
payoff: "The exact conversion between a test's reliability and the probability of disease given a positive result"
connections:
  - '145'
  - '147'
  - '149'
sources:
- bayes1763
status: editorial-review
accessibility:
  spoken: The probability of A given B equals the probability of B given A times the probability of A, divided by the probability of B.
  equations:
    - alt: The probability of both A and B equals the probability of A given B times the probability of B, and also equals the probability of B given A times the probability of A.
      note: derives Bayes’ theorem from two conditional-probability factorizations
    - alt: The probability of A given B is ninety per cent times one per cent, divided by ninety per cent times one per cent plus five per cent times ninety-nine per cent; the result is two thirteenths, about fifteen point four per cent.
      note: hypothetical diagnostic-test example
  status: auto
editorial:
  imported: false
  word_count: 912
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
    - "wave 4 verification (2026-11-27): the Royal Society publication record was checked (Phil. Trans. 53, 1763, 370-418; read 23 December 1763; Price's letter to Canton printed with the essay); the essay's text was not analysed page by page, and later interpretations (Laplace onward) are outside this entry's scope"
    - an independent probability review is required for the conditional-probability exposition
    - the spoken descriptions need review by a screen-reader user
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

A positive test result, an email that resembles fraud, or an observation in an
experiment can feel like a direct answer to a hidden question. Bayes’ theorem says
otherwise. Evidence changes the probability of a hypothesis, but it does so through
two separate facts: how likely the evidence would be if the hypothesis were true,
and how common the hypothesis was before the evidence arrived.

The distinction is easy to lose because the two conditional probabilities use the
same letters. The chance of a positive test given a disease is not generally the
chance of disease given a positive test. Bayes’ theorem is the exact conversion
between those directions.

### The expression

The displayed formula applies when $P(A)>0$ and $P(B)>0$. The numerator first
gives joint probability: both $A$ is true and $B$ is observed. The denominator
asks how often $B$ occurs under all relevant possibilities. Division therefore
turns the part of the evidence associated with $A$ into a share of all the cases in
which the evidence appears.

The formula is not an optional rule for people who prefer a Bayesian view of
statistics. It follows from the definition of conditional probability. What varies
between applications is the model: which hypotheses are included, what probabilities
are assigned before observation, and whether the evidence model is defensible.

### The meaning

$P(A)$ is called the prior because it is the state of information before seeing
$B$. $P(B\mid A)$ is the likelihood: how compatible the evidence would be with
$A$. $P(A\mid B)$ is the posterior, the revised probability after conditioning on
$B$. The denominator $P(B)$ is the normalising quantity that makes posterior
probabilities sum to one across a mutually exclusive, exhaustive set of hypotheses.

A prior is not necessarily a personal hunch. It can come from a population rate,
a previous experiment, a physical model or an explicitly chosen symmetry
assumption. It must be stated, because different priors can lead to different
posteriors when the evidence is limited.

### The symbols

$A$ denotes a hypothesis or event, and $B$ denotes observed evidence. $P$ is a
probability measure, so $P(A)$ is the probability assigned to $A$. The vertical
bar in $P(A\mid B)$ reads “given”: it restricts attention to cases where $B$
has occurred. Reversing the two letters changes the question. The elementary
formula requires both $P(A)>0$ and $P(B)>0$, because each conditional probability
in it conditions on one of those events.

### The discovery

This historical paragraph is **unverified for publication** because the works behind it have not yet been checked in detail. Thomas Bayes’s posthumous
essay was communicated to the Royal Society by Richard Price in 1763. The modern
formula and the broad practice now called Bayesian inference developed through
later work, not from one finished eighteenth-century package. The role of Price and
the precise relation between the essay and contemporary notation need source
records before this entry can advance.

The historical caution matters because “Bayes’ theorem” names a simple identity,
while “Bayesianism” names several philosophical and practical approaches to using
that identity. They should not be treated as interchangeable.

### The insight

Bayes’ theorem comes from writing the probability of the overlap $A\cap B$—the
event that both $A$ and $B$ occur—in two orders:

$$
P(A\cap B)=P(A\mid B)P(B)=P(B\mid A)P(A).
$$

Solve this equality for $P(A\mid B)$ and the theorem follows. Its apparent
asymmetry is therefore bookkeeping. The hard intellectual work in an application is
not rearranging the equation; it is deciding whether the events and conditional
probabilities faithfully represent the situation.

When the hypotheses $A_i$ are mutually exclusive and exhaustive, and each has
positive probability, the denominator is obtained by the law of total probability:
add $P(B\mid A_i)P(A_i)$ over all $i$. Evidence then redistributes probability
mass rather than declaring one hypothesis proved.

### The demonstration

Consider a hypothetical condition affecting $1\%$ of a population. Suppose a test
is positive for $90\%$ of people with the condition and has a $5\%$ false-positive
rate for people without it. Let $A$ mean “has the condition” and $B$ mean “tests
positive”. Then

$$
P(A\mid B)=\frac{0.90\times0.01}
{0.90\times0.01+0.05\times0.99}
=\frac{2}{13}\approx15.4\%.
$$

The positive test is meaningful: it raises the probability from $1\%$ to about
$15.4\%$. But it is not a $90\%$ diagnosis, because false positives arise from the
much larger group without the condition. This is a deliberately simplified example,
not a medical decision rule; a real application must model the tested population,
test accuracy and possible outcomes with care.

### The significance

Bayes’ theorem is used wherever evidence must be weighed against alternatives:
scientific inference, spam filtering, fault diagnosis, data analysis and sequential
decision-making. Its contribution is conceptual as much as computational. It forces
a model to distinguish a hypothesis, an observation, a prior rate and a likelihood.

It does not turn uncertainty into certainty. A posterior can be badly misleading if
the hypotheses omit a plausible cause, the likelihood is estimated poorly, or the
prior is quietly chosen to obtain a preferred answer. The theorem is exact; its
inputs may not be.

### The connections

**[145](#w145)** supplies the axioms from which conditional probability is defined.
**[147](#w147)** supplies the total-probability calculation in the denominator when
several hypotheses compete. **[149](#w149)** gives a common likelihood model: a
binomial distribution for repeated successes and failures.

### The reflection

Bayes’ theorem does not tell us what to believe before evidence arrives. It tells us
how each stated belief must change when stated evidence is observed. Its discipline
is not certainty, but refusing to reverse a conditional probability without paying
for the base rate.
