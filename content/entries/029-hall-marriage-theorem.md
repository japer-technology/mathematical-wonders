---
id: '029'
slug: hall-marriage-theorem
title: Hall’s marriage theorem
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
  kind: mixed
  latex: '|N(S)| \ge |S| \text{for every} S'
  source: '|N(S)| ≥ |S| for every S'
  confidence: high
  notes: []
symbols:
  - symbol: A
    meaning: the left part of the bipartite graph, read here as the applicants
    status: unverified
  - symbol: B
    meaning: the right part of the bipartite graph, read here as the posts
    status: unverified
  - symbol: E
    meaning: the set of edges, each joining one applicant to one post
    status: unverified
  - symbol: S
    meaning: any subset of A, including the empty set and A itself
    status: unverified
  - symbol: N(S)
    meaning: the neighbourhood of S, the set of posts joined to at least one member of S
    status: unverified
  - symbol: M
    meaning: a matching, a set of edges no two of which share a vertex
    status: unverified
connection: "a count of neighbours for each group ↔ a complete assignment with nothing left over"
payoff: "The certification that any failed matching exhibits a bottleneck group, the criterion behind efficient assignment algorithms"
connections:
  - '016'
  - '023'
  - '100'
sources: []
status: editorial-review
accessibility:
  spoken: The number of neighbours of any set S is at least the number of members of S, for every choice of S among the applicants.
  equations:
    - alt: The neighbourhood of the set S has exactly one member fewer than S itself, which is the shortage that witnesses the failure of a complete assignment.
      note: describes the obstruction identity in the argument
    - alt: The neighbourhood of the pair a one and a three has one member, the post b one, which is fewer than the two applicants it must serve.
      note: describes the failing set in the worked example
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
    - the priority relations between Hall, Frobenius and König are checked against the three recorded works (hall1935; keys frobenius1917 and konig1916 are recorded (added 2026-11-27)); a scholarly judgement of priority still needs a historian of combinatorics
    - the alternating-path argument was reviewed step by step and found sound; the entry still sketches rather than proves it in full
    - the marriage vocabulary is documented at least from Halmos and Vaughan 1950 (key halmosvaughan1950, added 2026-11-27); when the nickname entered general use cannot be dated from that source alone
    - the deficiency version, the augmenting-path theorem and the regular-bipartite corollary were verified by computation; a monograph basis (key lovaszplummer1986, added 2026-11-27) would complete the sourcing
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

Three applicants, three posts, and each applicant is qualified for two of them.
Nothing in those numbers rules out a complete assignment, and nothing guarantees
one: the outcome turns on which pairs of qualifications overlap. Hall’s theorem
answers with one inequality, tested on every group at once. A group that can
reach fewer posts than it contains is a bottleneck, and bottlenecks are the only
obstruction there is. Every failure, however tangled, has a witness of that
shape.

### The expression

The displayed line is a condition, not an identity. It is asserted for every
subset $S$ of one side of a bipartite graph, and Hall’s theorem claims the
condition holds exactly when the graph has a matching covering that side.
Necessity is a counting sentence: members of $S$ need distinct neighbours, so
$S$ cannot exceed the posts open to it. Sufficiency is the theorem: no pattern
of edges can defeat a graph in which every group passes the count.

The setting is finite, and a matching may not use a vertex twice. Infinite
versions exist but need more than this inequality. A vertex of degree one is
allowed, provided its groups still have room.

### The meaning

Read the inequality as a statement about bottlenecks. Name a group of applicants
and count the posts they can reach between them. If the count falls below the
size of the group, no assignment can serve it. Hall’s theorem says the converse:
where no such group exists, the assignment is there.

A graph can be full of apparent shortages that are not shortages. One applicant
may have a single qualification and still be placed, provided the post is not
also wanted by someone with no alternative. The condition asks about groups, so
it sees the difference between a crowded corner and a genuine trap.

The largest matching leaves $\max_S\bigl(|S|-|N(S)|\bigr)$ applicants unmatched,
so the witness that proves failure also measures the shortfall.

### The symbols

$A$ is the left part, the applicants; $B$ the right part, the posts; $E$ the set
of edges joining them. $S$ ranges over subsets of $A$, the empty set and $A$
itself included, since a narrower range would leave the condition unable to see
the whole problem. $N(S)$ is the neighbourhood of $S$, the posts joined to at
least one member. A matching is a set of edges no two of which share a vertex,
and it saturates $A$ when every vertex of $A$ lies on one of them.

### The discovery

Philip Hall published the result in 1935, in a paper titled “On representatives
of subsets”. That vocabulary is still the most accurate: the problem is to
choose a distinct representative from each member of a family of sets, which
need not be rows of an employment table. Earlier work by Frobenius on
determinants and by König on edge covers reached closely related statements, and
the priority relations among the three cannot be settled here without the
bibliography.

The nickname came later. Reading $A$ as suitors and $B$ as brides turns the
theorem into a story about marriage. The phrase is not in Hall’s title, and when
it entered use cannot be dated here.

### The insight

Suppose a maximum matching $M$ leaves an applicant $a$ unmatched. Walk from $a$
along edges not in $M$, back along edges in $M$, and repeat, collecting every
vertex reachable. Let $S$ be the applicants collected. Every post reached is
matched, since a free post would end an augmenting path and the matching could
be enlarged. Every applicant in $S$ other than $a$ is reached along a matched
edge whose other end lies in $N(S)$. Those edges pair $S\setminus\{a\}$ with all
of $N(S)$.

The counts are forced:

$$
|N(S)|=|S|-1.
$$

A matching that fails does not fail vaguely; it manufactures a group whose
neighbourhood is exactly one short. Run the argument backwards and sufficiency
follows: if no such group exists, no maximum matching can leave a vertex
unmatched.

### The demonstration

Take applicants $a_1,a_2,a_3$ and posts $b_1,b_2,b_3$, with $a_1$ qualified for
$b_1$ and $b_2$, $a_2$ for $b_2$ and $b_3$, and $a_3$ for $b_1$ alone. Seven
subsets need checking. The singletons have neighbourhoods of sizes $2$, $2$ and
$1$; the pairs give $3$, $2$ and $3$; the full set gives $3$. Every count is at
least the size of its subset, so a complete assignment must exist.

A greedy procedure can still miss it. Give $a_1$ the first post on its list,
$b_1$; give $a_2$ the first free post on its list, $b_2$; then $a_3$ has
nothing, because its only qualification is taken. The failure is in the order
of play, not in the instance. The assignment $a_1b_2$, $a_2b_3$, $a_3b_1$ cannot
be reached by extending the greedy choice, but it can be reached by an
alternating path: from $a_3$ to $b_1$, back along the matched edge to $a_1$,
across to $b_2$, back to $a_2$, and out to the free post $b_3$. Exchanging
matched and unmatched edges along that path gives $a_3b_1$, $a_1b_2$, $a_2b_3$,
the only legal bijection among the six.

Now delete the edge from $a_1$ to $b_2$, so that $a_1$ and $a_3$ have the single
option $b_1$ between them. The condition fails on $S=\{a_1,a_3\}$:

$$
\bigl|N(S)\bigr|=1<2=|S|.
$$

No complete assignment exists. The deficiency is one, so the largest matching
has size $2$: the subset that certifies failure also reports how much of the
problem survives.

### The significance

Matching became an algorithmic subject because the criterion is checkable and
the witness small. The alternating-path construction is the engine of the
Hungarian method for the assignment problem, and Hopcroft–Karp turns it into an
$O(|E|\sqrt{|V|})$ algorithm.

A $k$-regular bipartite graph always has a perfect matching: the edges leaving
$S$ number $k|S|$, all land in $N(S)$, and $N(S)$ receives at most $k$ edges per
vertex, so $k|S|\le k|N(S)|$. Hall’s condition also explains why the assignment
problem is tractable while integer programming is not. The constraint matrix of
a bipartite matching problem is totally unimodular, so the linear relaxation has
integral vertices and its optimum is the answer.

### The connections

**[016](#w016)** states the pigeonhole principle, which is this theorem with
every set of size one: when each applicant has a single post, Hall’s condition
fails exactly when two applicants share a post. **[023](#w023)** counts
structures by inclusion and exclusion, and the number of perfect matchings is
such an alternating sum; Hall’s condition says that sum is not zero.
**[100](#w100)** defines the determinant as a sum over permutations, and a
matrix has a nonzero term in that sum precisely when the bipartite graph of its
nonzero entries has a perfect matching.

### The reflection

The theorem does not construct an assignment. It turns an unbounded search over
rearrangements into a finite series of subset counts, and guarantees that when
those counts all pass the search cannot come up empty. The certificate of
failure is a set, small enough to write down.
