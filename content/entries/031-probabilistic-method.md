---
id: '031'
slug: probabilistic-method
title: Probabilistic method
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: 'P(X)>0\ \Rightarrow\ \exists\,\omega\in\Omega:\ X(\omega)'
  source: P(random object has desired property) > 0 ⇒ such an object exists
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: Ω
    meaning: the finite set of candidate objects from which the random draw is made
    status: unverified
  - symbol: P
    meaning: the probability measure fixed by the random procedure the proof uses
    status: unverified
  - symbol: A
    meaning: an event, a subset of the sample space Ω
    status: unverified
  - symbol: X
    meaning: a random variable, a numerical function on Ω
    status: unverified
  - symbol: E[X]
    meaning: the expectation of X, its average over Ω weighted by P
    status: unverified
  - symbol: n, k
    meaning: the number of vertices and the size of the monochromatic pattern in the Ramsey demonstration
    status: unverified
connection: "a probability estimate over random candidates ↔ a guarantee that at least one candidate exists"
connections:
  - '030'
  - '157'
  - '165'
sources: []
status: draft
accessibility:
  spoken: If a randomly chosen object has a positive probability of possessing the required property, then at least one object with that property exists.
  equations:
    - alt: The probability that at least one of the bad events occurs is at most the sum of their separate probabilities.
      note: the union bound
    - alt: Fifteen sets of four vertices, each monochromatic with probability one thirty-second, give an expected count of fifteen thirty-seconds, which is less than one.
      note: the worked computation at six vertices
  status: auto
editorial:
  imported: false
  word_count: 1070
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
    - the priority between Shannon’s random-coding argument and Erdős’s 1947 application awaits a check against the recorded works before it can be stated as settled
    - the asymptotic bound is derived in outline and needs a proof check by a combinatorialist
    - the date and attribution of the local lemma need verification against the published record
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

Ask for a graph with no short cycles and a chromatic number of a thousand.
Every picture you try fails: few short cycles means a sparse graph, sparse graphs
are locally tree-like, and a tree is two-colourable. Erdős showed
in 1959 that such graphs exist at every size of both demands, and his argument
never drew one. He chose a graph at random and computed the probability that it
had both properties.

### The expression

The displayed line is a proposition about existence, not an equation. It says
that if a random object drawn from a finite set of candidates has a positive
probability of possessing a property, then at least one candidate possesses it.
As logic the step is immediate, since an event of positive probability cannot be
empty. The content of the method is never in that step; it is in the estimate
that establishes the probability.

Two forms cover most uses. In the first, a list of bad events is bounded by the
union bound, and the estimate shows that they cannot exhaust the space. In the
second, a counting variable is shown to have an average below some threshold,
forcing one candidate below it too.

### The meaning

Probability here is a weighted count over a finite set, so a statement that
something happens with positive probability is a statement that the favourable
candidates are not zero in number. That is why the method proves existence while
constructing nothing: it measures a set instead of describing a member of it.

The objects it produces are often absurdly rare. In the Ramsey argument the good
colourings are a vanishing fraction of all colourings, and the proof needs only
that the fraction is not zero. Rarity is an inconvenience for anyone who wants
an example and no obstacle at all to the existence claim.

### The symbols

$\Omega$ is the finite set of candidates, and $P$ the probability measure on it,
fixed by whatever random procedure the proof uses. An event $A$ is a subset of
$\Omega$, and $P(A)$ is its probability. $X$ is a random variable, a numerical
function on $\Omega$, and $E[X]$ is its expectation, the average of $X$ over all
candidates weighted by $P$. The sets $A_1,\ldots,A_m$ are the bad events that a
candidate must avoid, and $n$ and $k$ are the size parameters of the graph in
the demonstration.

### The discovery

The idea has two parents. Shannon’s 1948 paper on coding chose a codebook at
random and showed that the average error could be made small, which proves that
a good codebook exists without exhibiting one. Erdős applied the same move to
graphs in 1947, obtaining a lower bound for Ramsey numbers that no construction
had approached.

The name and the systematic theory came later. Erdős’s 1959 paper produced the
graphs with large girth and large chromatic number, and the Lovász local lemma,
which appeared in a 1975 paper by Erdős and Lovász, extended the range of the
method to events that are mostly independent. Textbooks now treat the subject as
a branch of combinatorics in its own right.

### The insight

The engine is the union bound:

$$
\Pr\left[\bigcup_{i=1}^{m} A_i\right]\le\sum_{i=1}^{m}\Pr[A_i].
$$

If the sum on the right is below one, the union has probability below one, so
some candidate lies outside every bad event. That is the whole mechanism, and
its economy is the point: no independence is required, no structure is assumed,
and the work is counting the bad events and bounding the probability of each.

The second engine is the first moment. If a counting variable has expectation
$\mu$, some candidate has $X\le\mu$. Both engines turn an estimate about a
random procedure into a statement about a set that is not empty.

### The demonstration

Erdős’s bound for Ramsey numbers runs on the union bound. Colour each edge of
$K_n$ red or blue independently, with probability one half each. Fix a set of
$k$ vertices. All $\binom{k}{2}$ of its edges are red with probability
$2^{-\binom{k}{2}}$, and all are blue with the same probability, so the chance
that the set is monochromatic is $2^{1-\binom{k}{2}}$.

There are $\binom{n}{k}$ sets of $k$ vertices, so the expected number of
monochromatic $k$-sets is $\binom{n}{k}2^{1-\binom{k}{2}}$. Take $k=4$ and
$n=6$. Then

$$
\binom{6}{4}\,2^{1-\binom{4}{2}}=15\cdot\frac{1}{32}=\frac{15}{32}<1.
$$

A count with expectation below one must be zero for some colouring, so some
two-colouring of $K_6$ has no monochromatic $K_4$, and $R(4,4)\ge 7$. The true
value is $18$, so the bound is weak. At $k=5$ the largest size the estimate
allows is $n=11$, where $\binom{11}{5}=462$ and $462/512<1$, so $R(5,5)\ge 12$
against published bounds between 43 and 48. The method is not a calculator for
small cases.

Its strength is asymptotic. Since $\binom{n}{k}\le n^k/k!$, the expectation is at
most $n^k2^{1-k(k-1)/2}/k!$. Put $n=\lfloor 2^{k/2}\rfloor$. The power of two is
at most $2^{k^2/2+1-k(k-1)/2}=2^{1+k/2}$, so the expectation is at most
$2^{1+k/2}/k!$, which tends to zero. Hence $R(k,k)>2^{k/2}$ for every $k\ge 4$:
the Ramsey numbers grow at least exponentially, and the proof exhibits no
colouring at all.

### The significance

The 1959 construction changed what a graph theorem could say. If graphs of
arbitrarily large girth can have arbitrarily large chromatic number, then no
local condition on cycles can force two-colourability, so chromatic number is
not a local property. That is a structural fact about graphs, and a probability
estimate proved it first.

The method also became algorithmic. Conditional expectations can be walked
through one random choice at a time, keeping the expectation favourable, which
turns many existence proofs into deterministic polynomial-time algorithms.
Shannon’s random coding, the local lemma, and the analysis of satisfiability
thresholds all descend from the same move.

### The connections

**[030](#w030)** states Ramsey’s theorem, whose lower bounds are the method’s
first triumph: the argument above gives $R(k,k)>2^{k/2}$ where no construction
does. **[157](#w157)** proves Markov’s inequality, and the first moment argument
is that inequality applied to a count of bad objects. **[165](#w165)** states
Shannon’s channel-capacity theorem, whose proof chooses a codebook at random and
is the same argument in a different subject.

### The reflection

The method never names its object. It shows that the set of candidates with the
property is not empty by showing that the set without it is smaller than the
whole, so everything it can prove is bounded by how well it can make that
comparison. Where the estimate is crude the method is silent, which is why it
proves existence long before it proves size.
