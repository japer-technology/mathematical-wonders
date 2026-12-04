---
id: '016'
slug: pigeonhole-principle
title: Pigeonhole principle
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - numbers
  - proof
  - infinity
expression:
  kind: math
  latex: '|A|>|B|\ \Rightarrow\ \exists\,b\in B:\ |f^{-1}(b)|\ge 2'
  source: n+1 objects in n boxes ⇒ some box contains at least 2
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: n
    meaning: the number of boxes, a positive integer
    status: unverified
  - symbol: n+1
    meaning: the number of objects, one more than the number of boxes
    status: unverified
  - symbol: A, B
    meaning: the finite set of objects and the finite set of boxes
    status: unverified
  - symbol: f
    meaning: the assignment sending each object to the box that contains it
    status: unverified
  - symbol: "|A|, |B|"
    meaning: the cardinalities of the two sets, the number of elements in each
    status: unverified
  - symbol: ⌈x⌉
    meaning: the ceiling of x, the least integer not smaller than x
    status: unverified
connection: "a count of objects ↔ a forced repetition"
payoff: "The skill of choosing boxes so that a forced collision proves an existence guarantee without construction"
connections:
  - '030'
  - '029'
  - '023'
sources: []
status: editorial-review
accessibility:
  spoken: If n plus one objects are placed in n boxes, then at least one box contains at least two objects.
  status: auto
editorial:
  imported: false
  word_count: 1032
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
    - the Dirichlet attribution and dating are checked against Rittaud and Heeffer 2014; the primary 1842 sources remain outside the bibliography (now recorded in the bibliography as dirichlet1842)
    - the standard forms in c2 and c5 and the unit-square and coprime-pair examples in c3 and c4 need a named source in the bibliography (recorded as graham1994 in the bibliography)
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

Among any five points placed in a unit square, two are at most $0.7071$ apart.
Nothing is assumed about where the points lie, and the argument does not locate
the pair; the guarantee comes from counting alone. That is the pigeonhole
principle: more objects than boxes forces at least one box to hold two. The
statement is close to a tautology, and its consequences are not, because the
difficulty lies in choosing the boxes so that a collision means something.

### The expression

The imported source is a verbal proposition; the display above gives it as a formula.
It quantifies over finite collections. In set form: if $A$ and $B$ are finite sets with
$|A|>|B|$, then every function $f:A\to B$ sends two distinct elements of $A$ to
the same element of $B$. The general form replaces $|A|>|B|$ with $|A|>m|B|$
and concludes that some value is taken at least $m+1$ times. No structure is
assumed on $A$ or $B$; the principle is a statement about cardinalities, and it
is a theorem of finite set theory, provable in one line from the definition of
an injection. The finite hypothesis does work: an infinite set can be put in
bijection with a proper subset of itself, so counting arguments there need a
different formulation.

### The meaning

The principle converts a lower bound on a set into an upper bound on distinct
values. It is an existence argument that produces no example: it says a
collision exists without saying where. That is why it is powerful and why it is
limited. A proof by pigeonhole tells you that a configuration exists; it does
not tell you how to find it, and it gives no information about which box is
crowded. The skill in using it is entirely in the choice of boxes, which is a
modelling decision rather than a calculation.

### The symbols

$n$ is the number of boxes, a positive integer. $n+1$ is the number of objects,
one more than the number of boxes. $A$ is the set of objects and $B$ the set of
boxes; $|A|$ and $|B|$ are their cardinalities, the number of elements in each.
$f:A\to B$ is the assignment of each object to a box. The fibre over $b$ is the
set of objects assigned to $b$, written $f^{-1}(b)$, and the principle says
some fibre has at least two elements. $\lceil x\rceil$ denotes the ceiling of
$x$: the least integer not smaller than $x$. The arrow $\Rightarrow$ in the
source string is read as “implies”.

### The discovery

The principle is named after Dirichlet, who used it in the 1830s in work on
Diophantine approximation, and the German name Schubfachprinzip, the drawer
principle, still records that origin. The idea is older than the name: any
argument that counts residues, intervals or remainders uses it implicitly.
What Dirichlet supplied was a conspicuous application, showing that every
irrational number has infinitely many rational approximations $p/q$ with
$|\alpha-p/q|<1/q^{2}$. That application made the principle a named tool. The
exact publication and the priority of earlier uses were checked against the
recorded works on 2026-11-27; the primary 1842 sources remain outside the
bibliography (now recorded as dirichlet1842).

### The insight

The principle is the contrapositive of a counting fact about injections. A
function with no collision is injective, and an injection from a finite set into
a smaller one is impossible: the image would be a subset of $B$ with as many
elements as $A$, which cannot fit inside a set with fewer. So the content is a
comparison of cardinalities, and the proof is a one-line contradiction.
Generalised, the same argument counts preimages: if every box held at most $m$
objects, the total would be at most $m|B|$, contradicting $|A|>m|B|$.

### The demonstration

First example: choose $n+1$ integers from $\{1,\dots,2n\}$. Two of them are
coprime. Pair the numbers as $(1,2)$, $(3,4)$, and so on up to $(2n-1,2n)$.
There are $n$ pairs and $n+1$ chosen numbers, so two chosen numbers come from
the same pair. Those two are consecutive integers, and consecutive integers
have no common divisor greater than $1$: any common divisor would divide their
difference, which is $1$. For $n=4$, five numbers chosen from $\{1,\dots,8\}$
must include such a pair, and examining all $56$ five-element subsets confirms
that none is a counterexample.

Second example: place five points in a unit square. Divide the square into four
quarter-squares of side $1/2$. Two of the five points lie in the same
quarter-square, by the principle applied with four boxes. The greatest distance
between two points in a quarter-square is its diagonal,
$\sqrt{(1/2)^{2}+(1/2)^{2}}=\sqrt2/2\approx0.7071$, so those two points are at
most $0.7071$ apart. The bound cannot be improved: four corners together with
the centre give a closest pair at exactly $\sqrt2/2$.

Third, the general form. If $n$ objects are put in $m$ boxes, some box contains
at least $\lceil n/m\rceil$ objects. With $13$ people and $12$ months the
ceiling is $2$; with $25$ people it is $3$. The proof is the same contradiction:
if every box held at most $\lceil n/m\rceil-1$ objects, the total would be
smaller than $n$.

### The significance

Pigeonhole arguments establish existence where construction is hard. They give
the first nontrivial bound in Ramsey theory: at a party of six people, three
are mutual acquaintances or three are mutual strangers, and the proof begins by
fixing one person and counting the other five into two boxes. They prove that
any $n+1$ integers chosen from $\{1,\dots,2n\}$ contain a coprime pair, and that
any $367$ people include two with the same birthday. In computing they explain
why a hash table with fewer buckets than keys must have collisions. In each
case the principle supplies a guarantee and no location.

### The connections

**[030](#w030)** generalises the principle from partitions of a set to
colourings of pairs, and the infinite pigeonhole principle is the case of
one-element subsets. **[029](#w029)** is Hall’s marriage theorem, which turns
the same counting obstruction into an exact criterion: a matching saturating
one side exists exactly when every set $S$ of vertices on that side has at
least $|S|$ neighbours. **[023](#w023)** counts unions exactly by inclusion and
exclusion; the pigeonhole principle needs only a crude total, which is why it
applies when the overlaps cannot be computed.

### The reflection

The principle earns its place by being the smallest example of a general
pattern: a global count constrains local structure. It says nothing about which
box is full, and that silence belongs to the method rather than to a defect in
the statement. When a problem needs the occupant as well as the guarantee, the
pigeonhole principle is the start of the argument, not the end of it.
