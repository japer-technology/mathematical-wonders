---
id: '170'
slug: turing-machine
title: Turing machine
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
  latex: '\delta:Q\times\Gamma\to Q\times\Gamma\times\{L,R\}'
  source: finite control + tape + read/write head
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: Q
    meaning: the finite set of states of the control unit
    status: verified
  - symbol: Γ
    meaning: the finite tape alphabet, which includes a blank symbol for unwritten cells
    status: verified
  - symbol: Σ
    meaning: the input alphabet, the symbols allowed in the initial written string
    status: verified
  - symbol: δ
    meaning: the transition rule that maps a state and a read symbol to a new state, a written symbol and a direction
    status: verified
  - symbol: L, R
    meaning: the two directions in which the head may move, one square per step
    status: verified
  - symbol: q₀
    meaning: the designated start state
    status: verified
  - symbol: configuration
    meaning: the complete instantaneous description of the machine, namely its state, its tape contents and the head position
    status: verified
connection: "a finite rule table ↔ any effective computation"
payoff: "A precise substitute for the word procedure, made of one tape, states and local rewriting"
connections:
  - '171'
  - '172'
  - '175'
sources:
  - turing1936
  - post1936
status: editorial-review
accessibility:
  spoken: A Turing machine is a finite control, an unbounded tape and a read-write head, a small set of rules acting on a writeable memory.
  equations:
    - alt: The transition rule delta maps a state and a tape symbol to a new state, a symbol to write and a direction to move, either left or right.
      note: the formal content of the three-part description
  status: auto
editorial:
  imported: false
  word_count: 1094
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
    - checked in wave 4 - Turing 1936 read against the paper text (machine definition in sections 1-2, universal machine in sections 6-7, diagonal argument in section 8, thesis arguments in section 9); Post 1936 read against the paper text (independent formulation, confirmed by the journal's editorial note)
    - checked in wave 4 - the binary-increment demonstration recomputed (1011 to 1100 in three steps; 111 to 1000 in four steps)
    - the simulation claims for richer models (polynomial slowdown) need a named textbook source in the bibliography
    - the route from the universal machine to stored-program design is stated cautiously and still needs historical review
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

The machine has no arithmetic. It reads the symbol under its head, replaces
it, moves one square, and changes state. That is the whole repertoire. It
cannot add, compare, index an array or store a variable.

Yet this is the model against which computation itself is defined. Every
language, processor and algorithm is measured by whether it can do what this
machine does. The surprise is not that so little suffices, but that nothing
has been found that does strictly more.

### The expression

The phrase names a specification, not a proposition with a truth value. A
Turing machine is fixed by a finite set of states, a finite tape alphabet
containing a blank, a start state, and a rule that says what to do next. In
symbols, the rule is a function

$$
\delta: Q\times\Gamma \longrightarrow Q\times\Gamma\times\{L,R\},
$$

allowed to be undefined on some pairs. Where it is undefined, the machine
stops. Everything else — the unbounded tape, the head that scans one cell at a
time — follows from applying that rule repeatedly.

The description is an architecture in three parts. The control is finite and
carries no memory beyond its current state; the tape is unbounded and carries
all the memory; the head is the only channel between them, one square per
step.

### The meaning

Computation becomes local rewriting. The tape is memory addressed by position,
the head is the only access to it, and the state is whatever the machine
remembers of its past. Each step changes exactly one cell.

A configuration is the state together with the tape contents and the head
position, and a run is a sequence of configurations. That is the durable
model: any computation can be presented as a succession of small, explicit
changes to a finite description, where the next change depends only on a
bounded part of the present one.

### The symbols

$Q$ is the finite state set and $\Gamma$ the finite tape alphabet, which
includes a blank symbol for cells never written. $\Sigma$ is the input
alphabet, the symbols permitted in the string the machine starts on. $\delta$
is the transition rule; $L$ and $R$ are the two directions, one square per
step. $q_0$ is the start state. A configuration collects the state, the tape
and the head position: the object that changes at each step. Nothing here is
numerical: the model has no numbers built in.

### The discovery

Turing’s 1936 paper was aimed at a problem in logic, Hilbert’s decision
problem for first-order validity, and the machine was a by-product. To show
that no procedure decides validity, he needed a precise substitute for
“procedure”. He obtained it by analysing what a person does with pencil and
paper: write symbols in squares, look at one square, erase and rewrite, move
attention. Strip that to its minimum and the machine remains.

This paragraph is **unverified for publication**: the framing of the 1936
paper comes from secondary accounts, and the works that would support it have not yet been examined.

The naming is later than the result: Turing wrote of a-machines, for
automatic, and the eponymous term was fixed by later readers. Independently,
Post described a closely similar model of symbol manipulation, and the two
were soon seen to agree.

### The insight

The transition table is a finite string of symbols, so it can be written on a
tape. Nothing in the definition forbids a machine from reading the description
of a machine. Give it a rule for interpreting that description, and one fixed
machine can carry out any computation that any other machine can carry out: a
universal machine.

That is the mechanism from which the rest of the subject grows. Stored
programs, the halting problem and the length of the shortest description of a
string all depend on the same fact, that programs are data.

### The demonstration

Build a machine that adds one to a binary number. The number is written most
significant digit first, and the head begins on the rightmost digit. The tape
alphabet is $0$, $1$ and blank, and there are three rules in state $q_0$: on a
$1$, write $0$, move left and stay in $q_0$; on a $0$, write $1$ and halt; on
a blank, write $1$ and halt.

Run it on $1011$, which is eleven. The head sits on the last $1$; the machine
writes $0$ and moves left, leaving $1010$. The next cell is $1$, so it writes
$0$ and moves left, leaving $1000$. Now it reads $0$, writes $1$ and halts
with $1100$, which is twelve.

Run it on $111$, which is seven. Three cells hold $1$, so the machine writes
three zeros while moving left: $110$, then $100$, then $000$ as it steps onto
blank tape at the left end. The blank rule writes $1$ and halts, leaving
$1000$, which is eight. The number of steps equals the number of trailing ones
plus one, as a person carrying out the addition would count.

Nothing in the trace refers to arithmetic. The carry is handled by a state,
and the decision to stop is a rule that fails to apply.

### The significance

The definition made “algorithm” a mathematical object, so statements about all
algorithms became provable. The impossibility results that follow — no general
halting decider, no complete formal system for arithmetic — are theorems about
this model, and their force depends on the model being the right one.

Complexity theory inherits the frame: time is the number of steps, space the
number of distinct cells visited, and the classes of tractable and intractable
problems are defined over machines of this kind. Stored-program architecture
rests on the same idea, that a description of a computation can be treated as
data, though the route from 1936 to practical designs is indirect.

Richer models add nothing. More tapes, more heads, a two-dimensional grid of
cells: each can be simulated by the basic machine with a polynomial slowdown,
which is why computability by Turing machine is a model-independent notion.

### The connections

**[171](#w171)** proposes that this model captures informal effective
calculability, which is what licenses reading the model’s limits as limits of
algorithms. **[172](#w172)** needs the machine to be able to read its own
description, as above, and turns that capacity into an impossibility.
**[175](#w175)** measures the complexity of a string by the length of the
shortest program that prints it, and the universal machine makes that length
well defined up to a constant.

### The reflection

The poverty of the machine is what makes general theorems possible. Because
its parts are few and its rule is one function, a statement can quantify over
all machines at once. Because richer devices can be simulated, that quantifier
covers them too. The simplicity is not a limitation; it is the condition under
which the model can carry a proof about computation in general.
