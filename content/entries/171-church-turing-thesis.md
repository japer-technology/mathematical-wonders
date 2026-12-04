---
id: '171'
slug: church-turing-thesis
title: Church–Turing thesis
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
  latex: '\text{effectively calculable}\ \approx\ \text{Turing computable}'
  source: effectively calculable ≈ Turing-computable
  confidence: medium
  notes:
    - formalised here with an approximation sign because the thesis relates an informal concept to a formal one and is not a proved equality
symbols:
  - symbol: f
    meaning: a function whose values are to be computed by a procedure
    status: verified
  - symbol: M
    meaning: an effective method or mechanical procedure
    status: verified
  - symbol: λ
    meaning: the notation used in lambda calculus, one formal model of computation
    status: verified
  - symbol: Turing-computable
    meaning: computable by a Turing machine under the standard mathematical model
    status: verified
connection: "an informal recipe ↔ a precise model of computability"
payoff: "The honest status of the claim that everything calculable is Turing-computable: a thesis, not a theorem"
connections:
  - '170'
  - '172'
  - '173'
sources:
  - church1936
  - turing1936
status: editorial-review
accessibility:
  spoken: The Church–Turing thesis identifies effectively calculable functions with Turing-computable functions; it is a thesis about an informal notion, not a theorem equating two formal definitions.
  status: auto
editorial:
  imported: false
  word_count: 950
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
    - checked in wave 4 - Church 1936 and Turing 1936 publication records verified; Turing's section 9 and the appendix read against the paper text
    - the naming history of the thesis (Church's thesis, the later combined name) needs a source record
    - an independent computability-theory review is required for the distinction between the thesis and physical-computation claims
    - the spoken description needs review by a screen-reader user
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

Before an algorithm can fail, someone must say what counts as an algorithm. “A
method that can be carried out by following rules” sounds clear until it is asked to
bear mathematical weight. Does a finite recipe count? Must it halt? May it call on
insight, randomness, an oracle, an analogue measurement or unlimited precision?
The Church–Turing thesis gives classical logic a disciplined answer for the ordinary
notion of effective calculation.

It proposes that anything a human could calculate by a finite, exact, mechanical
procedure can be calculated by a Turing machine. That claim turns an informal
boundary into a formal one. Once accepted, the impossibility theorems of
computability describe the limits of algorithms, not merely the limits of one
particular machine diagram.

### The expression

The approximation sign in “effectively calculable $\approx$ Turing-computable” is
intentional. “Turing-computable” is a formal predicate with a precise definition.
“Effectively calculable” is an informal idea about procedures that can be followed
without ingenuity. A theorem can prove that two formal models compute the same
class of functions; it cannot, by algebra alone, prove that either formal model has
captured every meaning of the informal phrase.

The thesis is therefore a mathematical identification supported by analysis and
converging evidence, not a theorem with axioms and a proof. This is a strength, not
a defect concealed by terminology.

### The meaning

An effective procedure has a finite description, exact instructions and a finite
number of steps for every input on which it is meant to produce an answer. It may
be unbearably slow. A truth-table method can be effective even when a large example
cannot realistically be completed before the universe ends. Effectiveness concerns
rule-following in principle, not usefulness in practice.

A Turing machine idealises that rule-following: a finite control reads and writes
symbols on a tape, changes state, and moves one position at a time. The tape is not
a claim about hardware. It is a spare description of finite instructions, finite
local memory operations and indefinitely extensible storage.

### The symbols

$f$ denotes a function whose values are sought. $M$ names an effective method. The
letter $\lambda$ belongs to lambda calculus, Church’s formalism for defining
functions. “Turing-computable” means that some Turing machine computes the
function according to the standard model. The formal equivalence of lambda
calculus, recursive functions and Turing machines is a theorem; identifying that
common class with informal effectiveness is the thesis.

### The discovery

This historical paragraph is **unverified for publication** because the works behind it have not yet been checked in detail. Alonzo Church and Alan Turing independently
published formal analyses of effective calculability in 1936. Church used
lambda-definability and recursive functions; Turing analysed machines carrying out
symbolic operations. The exact publication sequence, terminology and later naming
of the combined thesis need source records before this entry can advance.

The historical convergence matters. The two formalisms look unlike one another,
yet each was shown to describe the same class of numerical functions. Later models,
including register machines and combinatory systems, have repeatedly reached that
same boundary.

### The insight

The thesis has two directions with different status. A Turing-machine program is
evidently an effective procedure: a person could follow its finite transition rules
with paper and patience. The other direction is the substantive one: every effective
procedure can be represented by such a machine.

Evidence for that direction comes from independent analyses. Lambda calculus,
recursive functions, Turing machines and many later models can simulate one
another. No ordinary step-by-step method has produced a reliably broader class.
That evidence is compelling enough for mathematics to use the thesis, while still
leaving its status honestly different from a formal equivalence theorem.

### The demonstration

Euclid’s algorithm for the greatest common divisor is an effective procedure. Given
positive integers $a$ and $b$, repeatedly replace the pair by $b$ and the remainder
when $a$ is divided by $b$. If the remainder is zero, stop; the current nonzero
number is the greatest common divisor.

Every step has an exact instruction. Every nonzero remainder is smaller than the
previous positive divisor, so the sequence of positive remainders cannot continue
forever. A Turing machine can encode the integers, division routine and loop, so it
can perform the same calculation. The example does not prove the thesis for every
conceivable method. It shows the kind of mechanical procedure the thesis is intended
to capture.

### The significance

Once effectiveness is tied to a formal model, negative results gain their intended
force. The halting problem is not merely a failure to invent a clever enough
program; subject to the thesis, it shows that no effective general decision method
exists. The same bridge underlies undecidability results in logic. Complexity theory
adds resource bounds to formal models. Its usual model-independence claims are
supported by further simulation theorems and are often summarised by the extended
Church–Turing thesis; they do not follow from the original thesis alone.

The thesis does not say that all physical processes are Turing machines. Claims
about quantum systems, analogue devices, infinite precision or hypothetical
hypercomputation need additional physical assumptions. Calling each such claim
“the Church–Turing thesis” obscures the narrower and historically grounded idea.

### The connections

**[170](#w170)** describes the Turing machine that supplies one side of the thesis.
**[172](#w172)** uses that model to show that a universal halting decider cannot
exist. **[173](#w173)** reaches a related limit inside formal arithmetic: some truth
cannot be captured by proof in one sufficiently strong consistent system.

### The reflection

The Church–Turing thesis is often invoked as a slogan about computers. Its real
work is quieter. It tells us when an everyday demand for a method has become a
mathematical claim about algorithms, and therefore when a proof of impossibility can
answer it.
