---
id: '163'
slug: kullback-leibler-divergence
title: Kullback–Leibler divergence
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
  latex: D_{KL}(P||Q)=\sum P \log (P/Q)
  source: D_KL(P||Q)=Σ P log(P/Q)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: P, Q
    meaning: two probability distributions on the same set of outcomes
    status: unverified
  - symbol: p(x)
    meaning: the probability that P assigns to the outcome x, with the values summing to one
    status: unverified
  - symbol: q(x)
    meaning: the probability that Q assigns to the same outcome
    status: unverified
  - symbol: D_KL(P||Q)
    meaning: a single non-negative number, measured in bits when the logarithm is base two, not symmetric in its arguments
    status: unverified
  - symbol: "‖"
    meaning: a separator between the two arguments of the divergence, not the notation of a norm or a distance
    status: unverified
  - symbol: log₂
    meaning: logarithm to base two, which makes the divergence a count of bits
    status: unverified
  - symbol: H(P)
    meaning: the Shannon entropy of P, the smallest average code length for a source distributed as P
    status: unverified
connection: "a wrong model ↔ the average excess cost in bits"
payoff: "The exact per-symbol cost, in bits, of encoding data with the wrong distribution"
connections:
  - '161'
  - '164'
  - '162'
sources: []
status: editorial-review
accessibility:
  spoken: The Kullback–Leibler divergence of Q from P is the sum, over every outcome, of the probability that P assigns to it multiplied by the base-two logarithm of the ratio of the two probabilities.
  equations:
    - alt: The divergence of Q from P equals the cross-entropy, which is minus the sum over outcomes of p of x times the base-two logarithm of q of x, minus the entropy of P.
      note: the coding reading of the divergence
    - alt: One half times one, plus one quarter times zero, minus one eighth, minus one eighth, equals nought point two five bits.
      note: the divergence of the uniform distribution from the four-symbol source
    - alt: The divergence equals minus the sum of p of x times the base-two logarithm of q of x over p of x, which is at least minus one over the natural logarithm of two times the sum of p of x times the quantity q of x over p of x minus one, and that last sum is zero.
      note: the non-negativity argument from the inequality that log u is at most u minus one
  status: auto
editorial:
  imported: false
  word_count: 1057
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
  - the priority of the 1951 paper against the earlier coding uses and Jeffreys’s 1940s expression was checked against the recorded works but not against the original texts
  - the variational-approximation direction account was checked against Blei, Kucukelbir and McAuliffe 2017, now recorded in the bibliography as blei2017
  - claims c5 and c6 now have recorded sources (kullback1959 and blei2017); assigning them as the claim basis needs a page-level check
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

A weather service says rain with probability $0.9$ and it rains; nobody
complains. The same forecast on a dry day looks worse, and the complaint is not
the mirror image of the praise, because a confident wrong forecast costs more
than a confident right one gains. Kullback–Leibler divergence makes that
asymmetry numerical: it is the average cost, in bits, of encoding events drawn
from one distribution with a code built for another.

The quantity is not a distance. It fails symmetry and the triangle inequality,
and it can be infinite. Those failures are the subject: the two directions of
the comparison answer different questions, and a measure that treated them alike
would answer neither.

### The expression

The expression defines a functional of two distributions on the same set of
outcomes. The sum runs over every outcome that $P$ can produce, and each term is
the probability $p(x)$ multiplied by the logarithm of the ratio $p(x)/q(x)$. The
double bar is notation, not a norm: $D_{KL}(P\|Q)$ is read as the divergence of
$Q$ from $P$, in that direction only.

Two conditions belong to the definition. Both distributions must live on the
same outcomes. And $Q$ must assign positive probability wherever $P$ does; if
$q(x)=0$ while $p(x)>0$, the ratio is infinite and so is the divergence. That is
not a technicality. It says that a model which rules out what actually happens
is infinitely costly, however well it does elsewhere.

The base of the logarithm fixes the unit, as it does for entropy: base two gives
bits, base $e$ gives nats.

### The meaning

Read as a code length, the divergence says something concrete. An ideal code for
$Q$ gives the outcome $x$ a length of $-\log_2 q(x)$ bits. If outcomes actually
come from $P$, that code averages $-\sum_x p(x)\log_2 q(x)$ bits per symbol, the
cross-entropy of the pair, and the divergence is what remains after the entropy
of $P$ is subtracted:

$$
D_{KL}(P\|Q)=\left(-\sum_x p(x)\log_2 q(x)\right)-H(P).
$$

So the divergence is the number of extra bits per symbol that a mismatched code
pays. It is zero only where the two distributions agree, and positive otherwise.
A small value means cheap mistakes; nothing in the definition asks the two
distributions to look alike.

### The symbols

$P$ and $Q$ are probability distributions on a common set of outcomes. $p(x)$
and $q(x)$ are their probabilities at the outcome $x$, each set summing to one.
$D_{KL}(P\|Q)$ is a single non-negative number, measured in bits when the
logarithm is base two, and it is not symmetric in its arguments. The double bar
separates them and carries no suggestion of a norm or a metric.

The table in the front matter records each symbol with the review status it
currently carries.

### The discovery

Kullback and Leibler published the general form in 1951, in a paper on
information and sufficiency, and their names attached to it. The quantity had
been used earlier without that name. Shannon’s coding argument needs the
comparison of a true distribution with a code built for another, and a similar
expression appears in Jeffreys’s work on invariant priors in the 1940s. The 1951
paper is the usual attribution for the asymmetric form and its properties.

The vocabulary is unsettled. Relative entropy, discrimination information and
information gain all name the same functional, and each name carries the habits
of the field that adopted it. The historical detail in this paragraph awaits a check against the recorded works before it can be treated as final.

### The insight

The mechanism is the logarithm of a ratio. $D_{KL}(P\|Q)$ is the expected value,
under $P$, of $\log_2\bigl(p(x)/q(x)\bigr)$: the amount by which $P$ thinks the
data are more likely than $Q$ does, averaged over what actually occurs. A model
that is never surprised pays nothing; a model that is repeatedly surprised pays
in proportion to its surprise.

Non-negativity is then Gibbs’s inequality, and its proof is one line from
$\ln u\le u-1$. The direction of the comparison is what the inequality encodes:
the divergence in one direction punishes a model for assigning too little
probability to what happens, and the divergence in the other punishes it for
assigning too much.

### The demonstration

Set $P=(1/2,1/4,1/8,1/8)$ and let $Q$ be uniform on the same four outcomes. Each
term compares $p(x)$ with $1/4$:

$$
D_{KL}(P\|Q)=\tfrac12\log_2 2+\tfrac14\log_2 1+\tfrac18\log_2\tfrac12
+\tfrac18\log_2\tfrac12=\tfrac12-\tfrac18-\tfrac18=0.25 \text{ bits}.
$$

That figure is exactly the redundancy computed from the entropy:
$\log_2 4-H(P)=2-1.75=0.25$. A uniform code spends two bits on every symbol, and
the source needed only $1.75$ on average, so a quarter of a bit per symbol is
wasted. The divergence and the wasted length are one quantity, which is the
coding reading of the previous section checked numerically.

Non-negativity follows from $\ln u\le u-1$ applied term by term:

$$
D_{KL}(P\|Q)=-\sum_x p(x)\log_2\frac{q(x)}{p(x)}
\ge-\frac{1}{\ln 2}\sum_x p(x)\left(\frac{q(x)}{p(x)}-1\right)=0,
$$

because the last sum is $\sum_x q(x)-\sum_x p(x)=1-1=0$. Equality requires
$q(x)=p(x)$ at every outcome with $p(x)>0$.

Asymmetry is easy to see with two outcomes. Let $P=(0.9,0.1)$ and
$Q=(0.99,0.01)$. Then $D_{KL}(P\|Q)=0.208$ bits, while $D_{KL}(Q\|P)=0.103$ bits,
about half as much. The first direction asks what it costs to believe $Q$ when
$P$ is true, and the cost accumulates at the rare event: $Q$ gives it one chance
in a hundred, and it happens one time in ten. The reverse direction asks a
different question and gets a different answer.

Make $Q$ give the rare event probability zero and the first divergence becomes
infinite while the second stays finite. A model that cannot be surprised at all
cannot recover from being wrong.

### The significance

Maximum-likelihood estimation is the minimisation of a divergence. The average
log-likelihood of a model $Q$ under data from $P$ differs from the entropy of
$P$ by exactly $D_{KL}(P\|Q)$, so the model that fits best is the one whose
divergence from the truth is smallest. Cross-entropy loss in classification and
in language modelling is the same identity: the entropy of the data plus the
divergence of the model from the data.

In Bayesian computation the direction of the divergence is a design decision.
Minimising a divergence with the approximation in the first slot drives it to
concentrate on one region of the target; putting it in the second slot forces it
to cover the target’s mass. Neither choice is more correct, and the two produce
visibly different approximations.

### The connections

**[161](#w161)** supplies the entropy that the divergence subtracts from a
cross-entropy. **[164](#w164)** shows the same number as redundancy, the excess
length of a code that is optimal for the wrong source. **[162](#w162)** is the
special case in which the two distributions are a joint law and the product of
its marginals.

### The reflection

The divergence is a cost, and costs have a direction. Asking what it costs to
believe $Q$ when $P$ governs events is not the same as asking the reverse, and
the gap between the two numbers is where practical judgements about models are
made.
