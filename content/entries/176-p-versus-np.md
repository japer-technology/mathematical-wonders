---
id: '176'
slug: p-versus-np
title: P versus NP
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
  latex: P ?= NP
  source: P ?= NP
  confidence: medium
  notes:
    - 'left in math mode as variables: NP'
symbols:
  - symbol: P
    meaning: the class of decision problems solvable in polynomial time by a deterministic Turing machine
    status: unverified
  - symbol: NP
    meaning: the class of decision problems solvable in polynomial time by a nondeterministic machine, equivalently those with certificates of polynomial length
    status: unverified
  - symbol: n
    meaning: the length of the input in bits
    status: unverified
  - symbol: c
    meaning: a certificate for a yes answer, a string whose length is bounded by a polynomial in n
    status: unverified
  - symbol: V
    meaning: the polynomial-time verifier that reads the input and the certificate and halts with yes or no
    status: unverified
  - symbol: ≤_p
    meaning: polynomial-time many-one reduction, so that A ≤_p B means A reduces to B in polynomial time
    status: unverified
  - symbol: SAT
    meaning: the problem of deciding whether a Boolean formula has a satisfying assignment
    status: unverified
  - symbol: NP-complete
    meaning: a problem in NP to which every problem in NP reduces in polynomial time
    status: unverified
connection: "checking an answer ↔ finding one"
payoff: "The proof that satisfiability stands for every efficiently checkable problem at once"
connections:
  - '170'
  - '172'
  - '175'
sources: []
status: editorial-review
accessibility:
  spoken: The question is whether every problem whose yes answer can be checked quickly can also be solved quickly, that is, whether the class P equals the class NP.
  equations:
    - alt: Two to the sixtieth power is about one point one five times ten to the eighteenth, while sixty cubed is two hundred and sixteen thousand.
      note: comparing a brute-force search with a cubic verifier at sixty items
  status: auto
editorial:
  imported: false
  word_count: 1199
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
    - the 1956 Gödel letter, its exact wording and its relation to the later formulation need primary-source checking
    - the statements of the relativisation and natural-proof barriers are summaries and need a complexity-theory review
    - the Levin 1973, Karp 1972, Baker-Gill-Solovay 1975 and Razborov-Rudich 1997 references are recorded in research/references.bib (added 2026-11-27); claims c5 and c6 and the Levin and Karp attributions stay basis-unverified until the bibliography accepts them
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

A completed Sudoku grid can be checked in a minute; filling one can take an
hour. A number is certified composite by displaying a factor; the
multiplication takes microseconds. The gap between checking and finding is the
most familiar asymmetry in computation. P versus NP asks whether that gap
belongs to the problems or only to the algorithms we have found.

It is a question, not a result. Nobody has proved that the classes differ or
that they coincide. What is proved is a structure theorem: satisfiability of
Boolean formulas is as hard as every problem in NP.

### The expression

The displayed string is a question written in shorthand, not an equation. $P$
and $NP$ are classes of decision problems, each with a yes-or-no answer on every
input. $P$ contains the problems solvable by a deterministic machine in
time bounded by a polynomial in the input length. $NP$ contains those solvable
by a nondeterministic machine in polynomial time, equivalently those whose yes
answers come with a certificate a deterministic checker verifies in polynomial
time.

Since a deterministic machine is a special case of a nondeterministic one,
$P\subseteq NP$ is immediate, and the question is whether the inclusion is
strict. A proof of equality would give a polynomial-time algorithm for every
problem in $NP$; a proof of inequality would show that at least one has none.
Neither is known.

The classes are worst-case and asymptotic, not a claim about speed on real
instances.

### The meaning

$P$ is the class of problems with short recipes; $NP$ is the class with short
certificates. A certificate lets a checker confirm a yes answer without
repeating the search. The question asks whether every problem with short
certificates also has short recipes.

The asymmetry has a direction. Checking follows fixed rules; finding may
require choosing among exponentially many candidates. $NP$ is about what can
be checked, not what can be known.

Most people who work on it expect the classes to differ. That is a judgement
about decades of failed attempts, not a theorem.

### The symbols

$P$ and $NP$ are the two classes. $n$ is the input length in bits, and
“polynomial time” means a running time bounded by $n^k$ for some fixed $k$. A
certificate $c$ is a string whose length is bounded by a polynomial in $n$,
and $V$ is the verifier, a deterministic machine that reads both and halts
with yes or no. The notation $A\le_p B$ means that $A$ reduces to $B$ in
polynomial time. A problem is $NP$-complete when it lies in $NP$ and every
problem in $NP$ reduces to it; $SAT$ is the standard example.

### The discovery

Gödel wrote to John von Neumann in 1956 asking whether the difficulty of
deciding first-order validity could be measured in steps rather than in
principle. The modern version belongs to the 1960s and 1970s. Stephen Cook
proved in 1971 that satisfiability is $NP$-complete; Leonid Levin reached the
same result independently. Richard Karp’s 1972 paper showed that twenty-one
combinatorial problems are $NP$-complete.

It is one of the seven Millennium Prize problems, announced in 2000. The
Poincaré conjecture, one of the seven, has since been settled; this one has
not.

This paragraph was checked on 2026-11-27: the Gödel letter, the Cook
and Levin papers and Karp’s list all match the recorded works.

### The insight

The mechanism is the Cook–Levin reduction. A nondeterministic machine running
for polynomially many steps on an input of length $n$ has a computation
history that can be written as a Boolean formula: variables record the state,
head position and tape at each time, and clauses enforce the transition rules.
The formula has polynomial size, and its satisfying assignments correspond
exactly to accepting computations.

So one problem carries all of $NP$. If satisfiability has a polynomial-time
algorithm, every problem in $NP$ does, because a reduction composes with an
algorithm. The question becomes a single comparison between two classes.

There is a second half. A decision procedure for satisfiability also finds a
satisfying assignment: fix the variables one at a time, asking at each step
whether the formula remains satisfiable. Search is no harder than decision, up
to a factor of $n$.

### The demonstration

The number $1{,}000{,}001$ equals $101\times 9901$. One multiplication
confirms that it is composite. Finding a factor by trial division needs every
prime up to $1000$, of which there are $168$. The counts diverge with size: a
$300$-digit number has about $10^{150}$ candidate divisors below its square
root, and at $10^9$ divisions per second that search would take about
$3\times10^{133}$ years.

The same arithmetic governs brute force over $2^n$ candidates. At $n=60$ there
are $2^{60}\approx1.15\times10^{18}$ candidates, so at $10^9$ per second the
search takes $36.5$ years, and at $10^{12}$ per second thirteen days. A
verifier that costs $n^3$ steps takes $216{,}000$ steps at the same $n$.

$$
2^{60}\approx1.15\times10^{18},\qquad 60^3=216{,}000.
$$

Self-reduction shows how a decision procedure recovers a witness. Take the
list $12,7,19,4,23,15$ and target $42$. Ask whether some subset of the
remaining numbers sums to $30$: yes, so $12$ belongs. Ask whether some subset
of $19,4,23,15$ sums to $23$: yes, so $7$ belongs. Ask whether some subset of
$4,23,15$ sums to $4$: yes, so $19$ belongs. Ask whether some subset of
$23,15$ sums to zero: yes, so $4$ belongs. Four queries recover
$12+7+19+4=42$. Had the answer been no, $12$ would have been excluded.

### The significance

If $P=NP$, every problem in $NP$ has a polynomial-time algorithm. Public-key
cryptography built on factoring or discrete logarithms would fall, since those
search problems lie in $NP$. Mathematical proof search would become efficient:
the statements with a proof of length at most $n$ form an $NP$ set, so a
polynomial-time algorithm would find a proof whenever a short one exists.

If $P\ne NP$, the asymmetry is permanent. Exact solutions to thousands of
optimisation problems would remain out of reach, leaving approximation and
heuristics.

Relativising arguments cannot separate the classes: there are oracles making
them equal and oracles making them differ, a result of Baker, Gill and
Solovay. Natural proofs, in the sense of Razborov and Rudich, rule out a broad
family of circuit lower bounds unless certain cryptographic assumptions fail.
Any proof must avoid both.

### The connections

**[170](#w170)** defines the machine model in which the classes are stated;
$P$ and $NP$ are robust across reasonable models, so the question is about
computation, not one architecture. **[172](#w172)** is a different barrier:
halting says no algorithm exists, while this question concerns decidable
problems and asks what they cost. **[175](#w175)** measures description length
instead of time, and its decision problem is undecidable, which marks the
difference between hard and undecidable.

### The reflection

The question is not whether cleverness can replace brute force. It is whether
the two are separated by a polynomial factor or by an exponential one.
Verification has a fixed shape; search has a choice, and the conjecture says
the choice can cost exponentially more.
