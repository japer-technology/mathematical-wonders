---
id: '145'
slug: kolmogorov-probability-axioms
title: Kolmogorov probability axioms
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
  - probability
  - statistics
expression:
  kind: mixed
  latex: P(\Omega)=1, P(A)\ge 0, \text{countable additivity}
  source: P(Ω)=1, P(A)≥0, countable additivity
  confidence: high
  notes: []
symbols:
  - symbol: Ω
    meaning: the sample space, the set of all outcomes under consideration
    status: unverified
  - symbol: F
    meaning: the σ-algebra of events, a family of subsets of Ω closed under complement and countable union
    status: unverified
  - symbol: P
    meaning: the probability measure, a function from events to real numbers
    status: unverified
  - symbol: A, B
    meaning: events, that is members of F
    status: unverified
  - symbol: Aᵢ
    meaning: a countable family of events, required to be pairwise disjoint when additivity is applied
    status: unverified
  - symbol: Aᶜ
    meaning: the complement of A in Ω, the event that A does not occur
    status: unverified
  - symbol: ∅
    meaning: the empty event, the subset of Ω containing no outcome
    status: unverified
connection: "an intuitive notion of chance ↔ a normalised countably additive measure"
payoff: "The one condition, countable additivity, that makes probability compatible with limits"
connections:
  - '146'
  - '147'
  - '152'
sources: []
status: editorial-review
accessibility:
  spoken: The probability of the whole sample space is one, every event has probability at least zero, and the probabilities of countably many disjoint events add up to the probability of their union.
  equations:
    - alt: The probability of A or B equals the probability of A plus the probability of B minus the probability of both occurring.
      note: union rule derived from additivity
    - alt: The sum of one half to the n, over all positive integers n, equals one.
      note: a geometric distribution on the positive integers
  status: auto
editorial:
  imported: false
  word_count: 1138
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
    - the relation between Kolmogorov's 1933 monograph and earlier axiomatisations, including von Mises's frequency theory, needs primary-source checking (keys bertrand1889 and mises1919, added 2026-11-27, for the people records)
    - the Vitali argument that some subsets of the unit interval cannot be events is cited without its construction
    - the claim that a finitely additive uniform measure on the integers needs a choice principle should be checked by a set theorist (key billingsley1995, added 2026-11-27, for claims c2 and c4)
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

Ask for the probability that a random chord of a circle is longer than the
side of the inscribed equilateral triangle. Choose the two endpoints uniformly
on the circumference and the answer is one third. Choose the midpoint
uniformly on a radius and it is one half. Choose the midpoint uniformly over
the disc and it is one quarter. Bertrand published the example in 1889 to show
how much “at random” leaves unsaid, and the usual lesson is that probability
is ambiguous. The measure-theoretic lesson is sharper: these are three
measures on three spaces of chords, each perfectly definite once the space and
the measure are named. Kolmogorov’s axioms of 1933 supply those two nouns.

### The expression

The display is a list of three conditions on one object, not an equation. Let
Ω be a set, the sample space, and let F be a family of subsets of Ω that
contains Ω and is closed under complement and countable union. A probability
is a function P from F to the reals such that the whole space has probability
one, no event has negative probability, and for pairwise disjoint events the
probability of the union is the sum of the probabilities.

The first condition fixes the total mass, the second forbids negative mass,
and the third carries the content: it is not implied by the other two. The
restriction to a σ-algebra matters as well, since with the axiom of choice one
can build a subset of the unit interval that no translation-invariant
countably additive length can measure.

### The meaning

Probability is a mass spread over a space, and an event is a region that holds
some of it. Additivity says disjoint regions add; normalisation says the total
is one.

The three conditions never mention equally likely outcomes, long-run
frequencies or degrees of belief. That silence is the point. A frequency
theorist, a Bayesian and a physicist assuming a decay is equally likely in
every direction can use the same calculus, because they differ about where the
mass comes from, not about how masses combine. Conditional probability is what
remains after cutting the space down and rescaling. Expectation is an
integral.

### The symbols

Ω is the sample space, the set of everything that could happen. F is the
σ-algebra of events: it contains Ω and is closed under complement and
countable union, so that “not A” and “A or B or both” remain events. P is the
measure on F. A and B are events, Aᵢ a countable family of them, Aᶜ the
complement of A, and ∅ the empty event. The symbols ∪ and ∩ denote union and
intersection. Conditional probability is defined rather than axiomatised:
$P(A\mid B)=P(A\cap B)/P(B)$ when $P(B)>0$.

### The discovery

Probability was computed for three centuries before it had a definition that
survived a limit. Laplace could write a density and Poisson could count rare
events, but neither could say precisely which objects the word applied to.

Kolmogorov’s monograph of 1933 supplied the definition, as an act of
axiomatisation rather than the proof of a theorem. Hilbert’s sixth problem of
1900 had asked for an axiomatic treatment of physics that included
probability, and Lebesgue’s integral supplied the machinery. Von Mises had
proposed a foundation in limiting frequencies some years earlier; the
measure-theoretic account displaced it as the standard framework without
settling the dispute that prompted it. Which axioms Kolmogorov considered
borrowed and which his own needs source records.

### The insight

The axioms do not say what probability is. They say which operations are
available, and the decisive one is countable additivity, because it makes
probability continuous under limits.

If events increase to a limiting event, their probabilities increase to its
probability; the same holds for decreasing sequences. That continuity is not a
convenience. A sequence of events creeping up to Ω must have probabilities
creeping up to one, or every approximation argument collapses. The law of
large numbers and the central limit theorem are statements about a limit, and
neither can be stated for a merely finitely additive set function. The gain is
that probability borrows the whole of integration theory, convergence theorems
included.

### The demonstration

Three familiar rules are consequences, not extra assumptions. Because Ω and ∅
are disjoint with union Ω, additivity gives
$1=P(\Omega)=P(\Omega)+P(\emptyset)$, hence $P(\emptyset)=0$. Because A and
its complement are disjoint with union Ω, $P(A^{c})=1-P(A)$. Splitting
$A\cup B$ into the disjoint pieces A and $B\cap A^{c}$ gives

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B).
$$

On a fair die, take $A=\{2,4,6\}$ and $B=\{1,2\}$. Then $P(A)=1/2$, $P(B)=1/3$
and $P(A\cap B)=1/6$, so the rule gives $1/2+1/3-1/6=2/3$, which agrees with
the direct count $P(\{1,2,4,6\})=4/6$. No separate axiom about unions was
needed.

Countable additivity does its work in the infinite case. Suppose a probability
on the positive integers gave every singleton the same value $c$. If $c>0$
then $P(\{1,\dots,n\})=nc$ exceeds one for large n. If $c=0$ then countable
additivity gives $P(\mathbb{N})=\sum 0=0$, contradicting $P(\mathbb{N})=1$. So
no uniform distribution exists on a countably infinite set. Finite additivity
does not impose that restriction: a finitely additive measure giving every
singleton probability zero and the whole set probability one can be built with
the axiom of choice.

Distributions on the integers therefore exist only by being uneven. Setting
$P(\{n\})=2^{-n}$ gives

$$
\sum_{n\ge1}2^{-n}=1,
$$

and countable additivity extends P to every subset of the positive integers,
since every subset is a countable union of singletons. That contrast,
impossible when uniform and immediate when summable, is what the axiom is
doing.

### The significance

Once a probability is a measure, a conditional expectation is a Radon–Nikodym
derivative and a stochastic process is a single measure on a space of paths.
Brownian motion, martingales and Markov chains became objects of one kind
rather than separate calculi. In statistics a model is a family of measures
indexed by a parameter, which is what allows Fisher information to be defined
as a derivative and the Cramér–Rao bound to be read as a statement about a
metric.

The phrase “with probability one” then names a set whose complement has
measure zero, not a figure of speech.

### The connections

**[146](#w146)** defines conditional probability as a ratio of two quantities
the axioms supply, then rearranges that ratio into Bayes’ theorem.
**[147](#w147)** is countable additivity applied to a partition, summing
conditional probabilities weighted by the probabilities of the cases.
**[152](#w152)** is the first theorem that needs the countable axiom, since it
asserts that a sequence of averages converges, and convergence is a statement
about limits of events.

### The reflection

The axioms do not make probability objective. They make it well defined, and
they put the modelling assumptions where a reader can find them. Anyone who
says “at random” now owes two answers, which space and which measure, and
Bertrand’s three answers show that the debt is not a formality.
