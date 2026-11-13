---
id: '161'
slug: shannon-entropy
title: Shannon entropy
part:
  numeral: XI
  slug: information-computation
  title: Information & Computation
discipline: information and computation
themes:
- information
- computation
- complexity
expression:
  kind: math
  latex: H(X)=-\sum p(x)\log _{2}p(x)
  source: H(X)=-Σ p(x)log₂p(x)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: H(X)
    meaning: the entropy of the random variable X, a non-negative number measured in bits
    status: unverified
  - symbol: X
    meaning: a random variable with a finite or countable set of outcomes
    status: unverified
  - symbol: x
    meaning: one outcome in the support of X
    status: unverified
  - symbol: p(x)
    meaning: the probability of the outcome x, with the probabilities summing to one
    status: unverified
  - symbol: Σ
    meaning: the sum over every outcome in the support of X
    status: unverified
  - symbol: log₂
    meaning: logarithm to base two, so that the result is counted in bits
    status: unverified
connection: "a message’s field of alternatives ↔ a measurable price in bits"
connections:
  - '164'
  - '162'
  - '175'
sources: []
status: draft
accessibility:
  spoken: H of X equals minus the sum, over every outcome x, of the probability of x multiplied by the base-two logarithm of that probability.
  equations:
    - alt: One half times one, plus one quarter times two, plus one eighth times three, plus one eighth times three, equals one point seven five bits.
      note: direct evaluation of the entropy of the four-symbol source
    - alt: One point five bits for the three groups, plus one quarter of one bit for the split inside the third group, equals one point seven five bits.
      note: the same entropy computed by the grouping rule
    - alt: H minus log base two of n equals the sum of p of x times log base two of one over n times p of x, which is at most zero by the inequality that log u is at most u minus one; hence H is at most log base two of n.
      note: the bound showing that the uniform distribution maximises entropy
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
  - the 1948 paper, Hartley’s earlier proposal and the naming of the quantity await a check against the recorded works before this account can be treated as final
  - the claim that Shannon’s requirements determine the formula needs an independent check against the appendix in which he argues it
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

A message that arrives exactly as expected tells its receiver nothing they did
not already have. A message that could have been any of a thousand things tells
them a great deal. Shannon put that difference into a number small enough to
check by hand: a fair coin carries one bit, while a coin that lands heads nine
times in ten carries less than half of one.

The number composes. Two independent messages cost the sum of their separate
costs, and reordering the same alternatives changes nothing. Uncertainty, which
sounds like the least quantifiable thing in the world, has a currency.

### The expression

The formula is a definition rather than a theorem: it introduces a functional
$H$ on a distribution and fixes its unit. The sum runs over the outcomes $x$ in
the support of $X$, and each term weights the surprise of an outcome,
$-\log_2 p(x)$, by the frequency with which that outcome occurs.

Three conventions belong to the definition. Probabilities are non-negative and
sum to one. An outcome with $p(x)=0$ contributes nothing, since $0\log_2 0$ is
taken as $0$. And the base of the logarithm chooses the unit: base two counts
bits, base $e$ counts nats, and the two differ by the factor $\ln 2$.

A continuous variable has a different analogue, the differential entropy, which
may be negative and does not measure the same thing.

### The meaning

Each term $-\log_2 p(x)$ is the number of yes-or-no questions needed to
identify an outcome of probability $p$ when the questions are asked in the best
possible order. An outcome of probability $1/2$ costs one question; probability
$1/8$ costs three. Entropy averages those costs, so it is the smallest expected
number of questions that names the outcome.

That explains the extremes. A certain outcome has entropy zero, because no
question is needed. A uniform distribution over $n$ outcomes has entropy
$\log_2 n$, because every outcome is equally hard to name. Everything else lies
between, and the distance from the maximum is what a compressor can take back.

### The symbols

$X$ is a random variable: the capital letter names the whole distribution, not
one value. $x$ runs over the possible values, and $p(x)$ is the probability
attached to $x$, with $\sum_x p(x)=1$. $H(X)$ is a single non-negative number,
and $\Sigma$ means the sum over the support of $X$. The subscript in $\log_2$
fixes the unit at the bit.

When a source writes $\log$ with no base, the base is a choice of unit rather
than a mathematical difference. The front-matter table lists each symbol with
its review status.

### The discovery

Shannon published the formula in 1948, in a paper whose title, A Mathematical
Theory of Communication, announced a field. Some ground was prepared: Hartley
had argued two decades earlier for the logarithm of the number of possible
messages, which is Shannon’s formula restricted to the uniform case. The
weighting by probability was new, and so was the machinery of sources, codes
and channels built on it.

The name is older than the quantity it labels. The same functional, with a
different constant and base, is the Gibbs entropy of statistical mechanics, and
the two are the same function of a probability vector. Whether that identity of
form carries physical content is a further question, which this entry leaves
open.

The familiar story that von Neumann proposed the name is anecdote, not record.

### The insight

The mechanism is the logarithm, and the reason is independence. For independent
variables the probability of a pair is the product $p(x)p(y)$, so the surprise
of the pair is the sum of the surprises, since
$-\log_2 p(x)p(y)=-\log_2 p(x)-\log_2 p(y)$. Averaging preserves that sum, and
two independent sources therefore cost the sum of their separate entropies.

Shannon argued in an appendix that this requirement, with continuity in the
probabilities and monotonic increase for the uniform distribution, determines
the formula up to the choice of unit. A continuous functional that rises when a
uniform distribution is spread over more outcomes, and decomposes when a choice
is split into stages, must be a constant multiple of $-\sum p\log_2 p$.

### The demonstration

Take a source with four symbols of probabilities $1/2$, $1/4$, $1/8$ and $1/8$.
The surprises are $1$, $2$, $3$ and $3$ bits, and weighting each by its
probability gives

$$
H=\tfrac12(1)+\tfrac14(2)+\tfrac18(3)+\tfrac18(3)=1.75 \text{ bits}.
$$

The grouping rule returns the same number. Group the first symbol alone, the
second alone, and the last two together. The group distribution is
$(1/2,1/4,1/4)$, with entropy $1.5$ bits. The third group needs one further bit
to separate its two members, and that bit is needed only when the third group
occurs, which is a quarter of the time:

$$
H=1.5+\tfrac14(1)=1.75 \text{ bits}.
$$

The agreement is a check of the decomposition property on a case small enough
to do in the head.

Two comparisons fix the scale. A fair coin has $H=1$ bit. A coin with $p=0.9$
has $H=0.469$ bits, less than half a bit, because nine times in ten the answer
is already known. The four-symbol source cannot exceed $\log_2 4=2$ bits, and
its shortfall of $0.25$ bits is the redundancy an optimal code leaves behind.

That bound is a two-line consequence of $\ln u\le u-1$:

$$
H-\log_2 n=\sum_x p(x)\log_2\frac{1}{n\,p(x)}
\le\frac{1}{\ln 2}\sum_x p(x)\left(\frac{1}{n\,p(x)}-1\right)=0,
$$

so $H\le\log_2 n$, with equality only when every outcome has probability
$1/n$. The uniform distribution is the hardest to predict, and $\log_2 n$ is
the price of naming one of $n$ equally likely things.

### The significance

The formula gave coding both a floor and a target. A source of entropy $H$
cannot be compressed below $H$ bits per symbol on average, and can be compressed
to within one bit of that. A lossless compressor is an attempt to model a
source well enough that the entropy under the model is small.

The same quantity became a loss function. Cross-entropy, the standard training
objective for a classifier or a language model, is the average of
$-\log_2 q(x)$ under the data; it equals the entropy of the data plus the
divergence between the data and the model. Entropy is also the bridge to
physics, where the same functional governs heat.

### The connections

**[164](#w164)** turns the definition into a limit: entropy is the smallest
average length a lossless code can reach. **[162](#w162)** builds mutual
information from three entropies, measuring what two variables share.
**[175](#w175)** asks the same question of a single string rather than an
ensemble, and obtains a quantity no algorithm can compute in general.

### The reflection

Entropy prices uncertainty without asking what the uncertainty is about. A
ciphertext and a shopping list of the same length, drawn from sources of equal
entropy, are equally expensive to transmit and equally hard to guess. That
indifference is what makes the measure portable, and it is also why the number
can never tell you whether a message was worth sending.
