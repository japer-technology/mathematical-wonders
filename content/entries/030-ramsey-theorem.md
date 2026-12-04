---
id: '030'
slug: ramsey-theorem
title: Ramsey’s theorem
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
  latex: 'R(s,t)\le\binom{s+t-2}{s-1}'
  source: Large enough structure ⇒ unavoidable ordered substructure
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: R(s,t)
    meaning: the least number of vertices forcing a red complete graph of size s or a blue one of size t
    status: unverified
  - symbol: s, t
    meaning: the two pattern sizes being demanded, one in each colour
    status: unverified
  - symbol: n
    meaning: a number of vertices, usually the candidate threshold in an argument
    status: unverified
  - symbol: K_n
    meaning: the complete graph on n vertices, with exactly one edge between each pair
    status: unverified
  - symbol: v, x, y, z
    meaning: a chosen vertex and three of its neighbours used in the proof of the six-vertex case
    status: unverified
connection: "an arbitrary two-colouring of a large complete graph ↔ a monochromatic copy of a demanded pattern"
payoff: "The one-vertex pigeonhole argument showing complete disorder is impossible beyond a finite, unknown threshold"
connections:
  - '012'
  - '016'
  - '031'
sources: []
status: editorial-review
accessibility:
  spoken: For every pair of desired sizes s and t there is a least number of vertices such that every colouring of the edges in two colours gives a complete graph of size s in one colour or a complete graph of size t in the other.
  equations:
    - alt: The Ramsey number of s and t is at most the Ramsey number of s minus one and t, added to the Ramsey number of s and t minus one.
      note: the recurrence that proves the threshold exists
    - alt: The Ramsey number of s and t is at most the binomial coefficient of s plus t minus two choose s minus one; for three and three this bound gives six.
      note: the binomial bound quoted in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1050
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
    - verified 2026-11-27; Ramsey 1930 (Proc. LMS (2) 30, 264-286), Erdős and Szekeres 1935 (Compositio 2, 463-470) and Paris-Harrington 1977 (Handbook of Mathematical Logic, 1133-1142); R(3,3) equal six was confirmed by exhausting all 32,768 colourings of K six
    - the body quoted R(5,5) between 43 and 48; the published upper bound has been 46 since Angeltveit and McKay 2023, and the body now says 43 to 46 (fixed on 2026-11-27)
    - the Paris-Harrington statement is summarised and needs review by a logician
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

Six people meet. Colour each pair red if the two already know each other and blue
if they do not. However the colouring falls, three of the six are mutual
acquaintances or three are mutual strangers — not probably, but necessarily.
Five people can escape the conclusion, so six is exact. The general theorem
behind it is the part worth keeping: name any pattern, and some finite size
forces it. What the theorem refuses to supply is the size.

### The expression

The canonical line is a schema rather than an equation. It says that a
sufficiently large structure contains an instance of a prescribed pattern, and
each instance fixes what “pattern” means. In the graph case, for positive
integers $s$ and $t$, the pattern is a complete graph on $s$ vertices whose
edges are all red, or a complete graph on $t$ vertices whose edges are all blue,
and $R(s,t)$ is the least number of vertices that forces one of the two. The
word “ordered” in the source string means prescribed, not sorted.

### The meaning

A colouring of the edges of a complete graph records an arbitrary binary
relation: who knows whom, which pairs of cities are joined by a road. Ramsey’s
theorem says that the space of such relations is not large enough to avoid
pattern indefinitely. The number of colourings grows far faster than the number
of vertices, yet every one of them contains the demanded shape once the count
passes a threshold that depends only on the shape.

You may arrange the colours however you like; the theorem will still find what
you asked for, provided you supply enough vertices. That is why it belongs
beside the pigeonhole principle, and why its conclusions are existence claims
rather than constructions.

### The symbols

$s$ and $t$ are the sizes of the two patterns being demanded. $R(s,t)$ is the
Ramsey number: the smallest $n$ such that every two-colouring of the edges of
$K_n$ contains a red $K_s$ or a blue $K_t$. $K_n$ is the complete graph on $n$
vertices, with exactly one edge between each pair. A colouring assigns one of
two colours to every edge, and “monochromatic” means that every edge of a
subgraph receives the same colour. The relation is symmetric, $R(s,t)=R(t,s)$,
because exchanging the colour names exchanges the roles of $s$ and $t$.

### The discovery

Frank Ramsey proved the result in 1930, in a paper called “On a problem of formal
logic”. It was not offered as combinatorics. Ramsey needed it as a lemma about
the satisfiability of formulas, in work on the decision problem for first-order
logic, and the combinatorial statement arrived as a tool. He died in 1930, aged
26.

The subject took its modern shape from another direction. Erdős and Szekeres
proved a geometric Ramsey theorem in 1935, and the two strands were later
recognised as instances of one principle. The small values were settled one at a
time: $R(3,3)=6$, $R(3,4)=9$, $R(4,4)=18$. Published bounds still leave
$R(5,5)$ between 43 and 46.

### The insight

The mechanism is one vertex and a pigeonhole. Take a vertex $v$ of a coloured
$K_n$ with $n=R(s-1,t)+R(s,t-1)$. Its $n-1$ incident edges split into two
colours, so either red appears on at least $R(s-1,t)$ of them or blue appears on
at least $R(s,t-1)$; if neither held, the two counts would sum to at most
$n-2$. In the red case, look at the far endpoints of those red edges. If any
two are joined by a red edge, that edge closes a red $K_s$ with $v$. If none
is, all their mutual edges are blue, and a blue $K_t$ among them is a blue
$K_t$ of the original graph.

That argument gives the recurrence

$$
R(s,t)\le R(s-1,t)+R(s,t-1),
$$

with $R(s,1)=R(1,t)=1$. One vertex at a time, the pattern either closes or
retreats into a smaller instance, and the retreat cannot continue forever.

### The demonstration

Take $s=t=3$. For the upper bound, colour the edges of $K_6$ and pick a vertex
$v$. Five edges leave $v$, so at least three of them share a colour; say $v$ is
joined in red to $x$, $y$ and $z$. If any of the three edges among $x$, $y$ and
$z$ is red, that edge and its two red edges to $v$ form a red triangle. If none
is red, all three are blue, and $x,y,z$ form a blue triangle. Either way the
pattern appears, so $R(3,3)\le 6$.

For the lower bound, colour the five sides of a pentagon red and the five
diagonals blue. A triangle in the pentagon uses two sides and one diagonal, or
one side and two diagonals, so it is never monochromatic. A colouring of $K_5$
therefore avoids both patterns, and $R(3,3)>5$.

An exhaustive run through all $2^{15}=32{,}768$ colourings of $K_6$ finds none
without a monochromatic triangle.

The recurrence gives the same answer with less work. From $R(2,3)=3$ and
$R(3,2)=3$ it yields $R(3,3)\le 3+3=6$. Here $R(2,3)=3$ is the pigeonhole
principle in disguise: on three vertices, either an edge is red, giving a red
$K_2$, or none is, giving a blue $K_3$.

Iterating the recurrence produces a binomial bound. If

$$
R(s,t)\le\binom{s+t-2}{s-1}
$$

holds one step down, the recurrence restores the same form, because
$\binom{s+t-3}{s-2}+\binom{s+t-3}{s-1}=\binom{s+t-2}{s-1}$. So
$R(3,3)\le\binom{4}{2}=6$ and $R(4,4)\le\binom{6}{3}=20$. The second bound is
not sharp; the true value is $18$, the first sign that the recurrence buys
existence at the price of accuracy.

### The significance

Erdős and Szekeres drew the monotone-subsequence theorem out of the same idea:
any sequence of $(r-1)(s-1)+1$ distinct real numbers contains an increasing
subsequence of length $r$ or a decreasing one of length $s$. Their geometric
theorem says that any five points in general position in the plane contain four
in convex position.

The consequence reaches foundations. The Paris–Harrington theorem of 1977 gives
a strengthened finite Ramsey statement that is true and not provable in Peano
arithmetic, so Ramsey theory is one of the places where ordinary combinatorics
turns out to be stronger than the arithmetic of counting.

### The connections

**[016](#w016)** states the pigeonhole principle, which is the whole engine of
the proof: the vertex argument splits $n-1$ edges into two classes and asks
which class is large. **[012](#w012)** builds Pascal’s triangle by the rule that
each entry is the sum of the two above it, and iterating the Ramsey recurrence
uses exactly that rule, which is where the binomial bound comes from.
**[031](#w031)** turns the argument around: a random colouring bounds $R(k,k)$
from below, and that estimate was the first sign that Ramsey numbers grow
exponentially.

### The reflection

The proof does not find the threshold. It manufactures one from a recurrence,
and that number is usually too large: the binomial bound gives $20$ where the
answer is $18$. The theorem delivers certainty that the search terminates, not
the value at which it stops.
