---
id: '025'
slug: max-flow-min-cut-theorem
title: Max-flow/min-cut theorem
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: \max\mathrm{flow}=\min\mathrm{cut}
  source: null
  confidence: high
  notes:
    - authored display; this entry replaces the wonder formerly at this ID under the author-approved selection swap recorded in docs/selection-swaps.md (2026-12-02); no imported source string exists
symbols:
  - symbol: f
    meaning: the flow value, the amount leaving the source
    status: verified
  - symbol: s, t
    meaning: the source and the sink of the network
    status: verified
  - symbol: c(e)
    meaning: the capacity of pipe e; flow through a pipe lies between zero and its capacity
    status: verified
  - symbol: (S, T)
    meaning: "a cut: the source lies in S, the sink in T; capacity is the sum of capacities crossing from S to T"
    status: verified
connection: "a flow pushed to its limit ↔ a cut that saturates at the same value"
payoff: "The pattern in which a construction meets an obstruction and the two agree: a saturated cut proves a flow cannot grow"
connections:
  - '029'
  - '101'
sources:
  - ford1956
  - menger1927
  - elias1956
status: editorial-review
accessibility:
  spoken: "The maximum flow through a network equals the minimum cut capacity: the largest amount that can be pushed from the source to the sink, respecting every pipe capacity and conserving flow at every junction, equals the smallest total capacity of any cut that separates source from sink."
  equations:
    - alt: The maximum flow equals the minimum cut, written in words.
      note: the theorem restated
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
    - new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
    - mathematical review by the author not yet recorded
    - the historical account is recorded in the bibliography (ford1956, menger1927, elias1956); the record details were checked against published records on 2026-12-04; a claim-by-claim check against the printed texts remains for the author
    - spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---
### The wonder

Water enters a network of pipes at one point and leaves at another, and every
pipe can carry only so much. Two questions present themselves. The practical
one: how much water can be pushed through? The sceptical one: however much you
manage to push, how do you know no cleverer routing would push more? The
max-flow/min-cut theorem answers both at once. It says the best flow you can
construct always meets, and equals, an obstruction that forbids anything
better — a cut across the pipes whose combined capacity matches the flow. The
certificate arrives at the exact moment the construction cannot continue.

### The expression

The displayed equality is a statement about a network: a finite collection of
junctions joined by one-way pipes with capacities, a source where flow enters
and a sink where it leaves, flow conserved at every other junction. The maximum
flow is the largest amount that can leave the source under these rules. A cut
is a splitting of the junctions into two groups, source on one side, sink on
the other; its capacity is the sum of the capacities of all pipes crossing from
the source side to the sink side. The theorem says these two numbers — the
largest possible flow and the smallest possible cut — are equal.

### The meaning

The inequality in one direction is nearly obvious. Every drop of flow must
cross the cut somewhere, so the total flow cannot exceed the cut’s capacity:
maximum flow is at most minimum cut. The content of the theorem is the other
direction: the minimum cut is never stricter than it has to be. Some cut is
saturated exactly by some achievable flow, so the bound is tight. Read as an
algorithm, the theorem says: push flow along any available path until no path
remains, and the obstruction you stop against is a proof that you are done.

### The symbols

$f$ is the flow value, the amount leaving the source. $s$ and $t$ are the
source and the sink. $c(e)$ is the capacity of pipe $e$: the flow through a
pipe is always between zero and its capacity. A cut is written $(S,T)$ with the
source in $S$ and the sink in $T$; its capacity is the sum of $c(e)$ over pipes
crossing from $S$ to $T$.

### The discovery

The theorem was published in 1956 by Lester Ford and Delbert Fulkerson, who
also gave the augmenting-path method below; a closely related analysis
appeared the same year from Elias, Feinstein and Shannon. The combinatorial
ancestor is Menger’s theorem of 1927, which says the maximum number of
edge-disjoint paths between two vertices equals the minimum number of edges
whose removal separates them. All of these attributions are recorded in the bibliography, and the record
details were checked on 2026-12-04.

### The insight

An augmenting path is a route from source to sink along which every pipe has
spare capacity: forward pipes can carry more, and used pipes can be partly
cancelled. Pushing as much as the path allows increases the flow. When no
augmenting path exists, consider the set $S$ of junctions reachable from the
source along pipes with spare capacity. The sink is not in $S$. Every pipe
crossing from $S$ to its complement is saturated, and every pipe the other way
carries nothing, otherwise a path would exist. The flow through the cut equals
the cut’s capacity, and since no flow can exceed any cut, this flow is maximal
and this cut minimal. Termination and proof arrive together.

### The demonstration

A small network carries the argument. The source feeds junctions $a$ and $b$;
$a$ feeds $b$ and the sink; $b$ feeds the sink. Capacities: $s→a$: 3, $s→b$:
2, $a→b$: 1, $a→t$: 2, $b→t$: 3.

Push two units along $s→a→t$, leaving one unit of spare capacity on $s→a$.
Push one unit along $s→a→b→t$, saturating $s→a$ and using the pipe $a→b$. Push
two units along $s→b→t$. The total flow is five: two arrive via $a$, three via
$b$.

Is five the best? The cut with $S=\{s\}$ has capacity $3+2=5$, and every
flow must cross it. The flow of five meets a cut of five, so no flow can
exceed five: the construction and the obstruction agree, and the theorem is
visible in one line of arithmetic.

### The significance

The theorem turned connectivity into an optimisation problem with a built-in
certificate, and the pattern travelled far. Bipartite matching problems — jobs
to workers, courses to rooms — become flow problems, and Hall’s theorem on
matchings is the cut argument specialised. The result also comes with a
bonus: if all capacities are integers, the augmenting method maintains integer
flows, so a maximum integer flow exists, a fact with consequences throughout
combinatorics. In computing, flows route traffic, segment images and schedule
airlines.

### The connections

**[029](#w029)** is the matching version: Hall’s theorem is this certificate
argument on a bipartite graph. **[101](#w101)** is the same pattern — a
construction meeting a bound — in the arithmetic of linear programmes. The
duality the two entries share is one of the book’s recurring structures.

### The reflection

The theorem’s charm is that the algorithm and the proof are the same object.
The augmenting procedure stops precisely when a saturated cut appears, and the
cut is the certificate that the procedure did not stop early. Most of
mathematics separates construction from justification; here they are two
descriptions of one event.
