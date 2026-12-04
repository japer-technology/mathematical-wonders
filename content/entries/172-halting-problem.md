---
id: '172'
slug: halting-problem
title: Halting problem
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
  latex: '\nexists\,H\ \text{deciding}\ P(x)\downarrow\ \text{for all}\ P,\ x'
  source: No algorithm decides for every program whether it halts
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: M
    meaning: a Turing machine, or equivalently a program, identified by its finite description
    status: verified
  - symbol: w
    meaning: the finite input string on which the machine is run
    status: verified
  - symbol: ⟨M, w⟩
    meaning: a single string encoding both the machine and its input, so that a machine can be given a machine as data
    status: verified
  - symbol: H
    meaning: the halting set, the set of encoded pairs whose machine halts on its input
    status: verified
  - symbol: D
    meaning: the supposed decision procedure that always halts and answers yes or no for any pair
    status: verified
  - symbol: C
    meaning: the diagonal machine built from D, which halts exactly when D says it does not
    status: verified
connection: "every program ↔ a question about programs that no program answers"
payoff: "A proved impossibility: no single program decides for every program whether it halts"
connections:
  - '170'
  - '171'
  - '173'
sources:
  - turing1936
  - church1936
status: editorial-review
accessibility:
  spoken: No algorithm decides, for every program and input, whether that program eventually halts.
  status: auto
editorial:
  imported: false
  word_count: 1147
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
    - checked in wave 4 - Turing 1936 section 8 read against the paper text (his term circular machine confirmed); Church 1936 concurrent unsolvability verified; the diagonal demonstration re-checked
    - the malware-detector application is standard folklore and needs a named source before publication
    - the claim that no proof decides the general case is a theorem about Turing machines and its transfer to informal algorithms rests on a thesis that needs review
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

Write a program that tests the even numbers above two in order and stops at
the first one that is not a sum of two primes. Nobody knows whether it ever
stops. Every even number checked so far is such a sum, but no proof covers all
of them. A yes-or-no answer about this one program would settle Goldbach’s
conjecture.

A general halting decider would give that answer, and every similar answer,
for every program. The halting problem is the proof that no such decider
exists. The impossibility is not about the current state of programming or
hardware. It is a theorem, proved before electronic computers existed.

### The expression

The sentence is a theorem with a precise scope: there is no Turing machine
which, given a description of a machine $M$ and an input $w$, always halts and
answers yes exactly when $M$ halts on $w$. The quantifier carries the content;
the claim is about every candidate decider.

Two readings have to be kept apart. About Turing machines it is proved, and
the demonstration below gives the proof. About algorithms in general it is a
corollary: identifying effective procedures with Turing machines is the
Church–Turing thesis, so the corollary inherits the status of a thesis.

What the statement does not say matters as much. It does not deny that large
classes of programs can be analysed; it says that no single procedure answers
for all pairs.

### The meaning

Undecidability is a proved absence, not a gap in present knowledge. “Nobody
knows whether this program halts” and “no method can decide, in general,
whether a program halts” are different claims, and only the second is the
theorem.

There is a partial method: run the program. If it halts, the run ends and the
answer is yes. If it does not, the run continues and no answer arrives. The
halting set is therefore computably enumerable, listable by a process that
never stops. What cannot be done is the other half: a certificate of
non-halting, in finite time, for every input.

### The symbols

$M$ is a machine, identified with its finite description, and $w$ is its
input, a finite string. $\langle M,w\rangle$ is a single string encoding both,
which is what allows a machine to be handed a machine. $H$ is the halting set,
the collection of encoded pairs whose machine halts. $D$ is the hypothetical
decider, assumed to halt on every input and to answer correctly. $C$ is the
machine constructed from $D$ in the proof, and the contradiction lies in the
pair $\langle C,C\rangle$.

### The discovery

Turing’s 1936 paper proved the result as a step towards the
Entscheidungsproblem, Hilbert’s demand for a procedure deciding first-order
validity. To show that no procedure decides validity he needed a precise model
of procedure, and the machine supplied it. Undecidability of halting then gave
him what he wanted.

This paragraph is **unverified for publication**: the order of Turing’s
arguments, his term for the diagonal machine and the later naming of the
problem come from secondary accounts .

The result was in the air. Gödel’s incompleteness theorem already implied that
no consistent formal system settles every arithmetic question, and halting is
one of them. Church’s lambda calculus reached an equivalent undecidability at
the same time. What Turing added was a model close enough to mechanical
procedure for the identification to be believed, which is why his formulation
became standard.

### The insight

Programs are data. Because a machine’s description is a finite string, it can
be placed on a tape and read by another machine, including one that simulates
it. The halting question therefore applies to machines themselves: does $M$
halt when given its own description?

That self-application is the mechanism. It turns a question about prediction
into a question a machine can be made to ask about itself, with an answer
arranged to contradict the prediction. Cantor used the same move against a
claimed enumeration of the reals, and Gödel against a claimed complete proof
procedure.

### The demonstration

The proof is a labelled argument, and every step is a construction rather than
an appeal to difficulty.

Suppose, for contradiction, that a machine $D$ decides halting: on input
$\langle M,w\rangle$ it halts and prints yes if $M$ halts on $w$, and prints
no otherwise.

Build a second machine $C$. On input $M$, it runs $D$ on $\langle M,M\rangle$.
If $D$ answers yes, $C$ enters a loop and never stops. If $D$ answers no, $C$
halts immediately.

Now run $C$ on its own description, $\langle C,C\rangle$. If $D$ says that $C$
halts on $C$, then by the construction $C$ loops, so $D$ was wrong. If $D$
says that $C$ loops, then $C$ halts, so $D$ was wrong again. Either answer is
refuted, and $D$ was assumed to be correct on every pair. No such $D$ exists.

It is worth seeing where the argument does not bite. Fix a number of steps
$N$. The question “does $M$ halt on $w$ within $N$ steps” is decidable, by
simulating $M$ for $N$ steps and watching. The impossibility comes from the
absence of a bound, not from any inability to simulate. Every individual
instance has a definite answer; what fails is a uniform method that finds it.

### The significance

No general termination checker can exist. Tools that prove programs terminate
work on restricted classes or accept false alarms, and the restriction is not
a temporary limitation of engineering. A type system that guarantees
termination must reject some programs that do.

The same argument rules out a perfect detector of malicious software: a
program that decides whether an arbitrary binary misbehaves would decide
halting, by wrapping the candidate in a harness that reports misbehaviour on
non-termination. Real detectors trade coverage against false positives, which
is a consequence of the theorem.

The halting set also serves as the reference point for undecidability. Most
negative results in the subject are proved by reducing a problem to it: show
that a decider for your problem would decide halting, and the impossibility
transfers.

### The connections

**[170](#w170)** supplies the machine, and in particular the universal machine
that can read a description and simulate it, without which the diagonal
construction has nothing to work on. **[171](#w171)** is the thesis that turns
the theorem about machines into a statement about algorithms. **[173](#w173)**
is the same diagonal move carried out inside formal arithmetic, where it
yields a true sentence that the system cannot prove rather than a set that no
machine can decide.

### The reflection

The theorem limits prediction, not computation. Each program either halts or
does not, and that fact holds whether or not anyone can find it out. What
cannot exist is a method that answers for all programs in advance. The
boundary runs between the individual case, which has an answer, and the
general question, which has none.
