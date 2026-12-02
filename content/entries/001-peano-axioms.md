---
id: '001'
slug: peano-axioms
title: Peano axioms
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - axioms
  - induction
  - foundations
expression:
  kind: mixed
  latex: 0\in\mathbb{N},\quad S(n)\neq 0,\quad S(m)=S(n)\Rightarrow m=n,\quad\text{and induction}
  source: '0 ∈ ℕ, S(n) ≠ 0, S(m)=S(n) ⇒ m=n, and induction'
  confidence: high
  notes:
    - the imported text listed the axioms in words; the editor has rendered the axiom list in formal notation
    - the canonical formula for this entry is an editorial reconstruction, not the author’s original line
symbols:
  - symbol: ℕ
    meaning: the set of natural numbers, 0, 1, 2, …
    status: unverified
  - symbol: '0'
    meaning: the distinguished first element; no natural number has it as a successor
    status: unverified
  - symbol: S
    meaning: the successor function, sending n to n + 1
    status: unverified
  - symbol: P
    meaning: an arbitrary property of natural numbers
    status: unverified
  - symbol: ∀
    meaning: for all
    status: verified
  - symbol: ⇒
    meaning: implies
    status: verified
  - symbol: ∧
    meaning: and
    status: verified
  - symbol: ≠
    meaning: is not equal to
    status: unverified
connection: "ordinary counting ↔ formal logic"
payoff: "The realisation that five axioms generate all of arithmetic while no finite axiom list captures every truth about numbers"
connections:
  - '002'
  - '173'
  - '174'
sources:
  - peano1889
  - dedekind1888
  - godel1931
  - skolem1934
status: editorial-review
accessibility:
  spoken: >-
    Zero is a natural number; every natural number has a successor; zero is
    nobody's successor; succession never repeats; and induction holds.
  status: auto
editorial:
  imported: false
  word_count: 958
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
    - mathematical review by the author not yet recorded
    - historical review by the author not yet recorded
    - Peano’s own numbering of his axioms should be checked against the 1889 text
    - spoken description drafted by an editor; not yet checked with a screen-reader user
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---

### The wonder

Arithmetic feels like the ground floor of mathematics, the one thing that does
not have to be justified. In 1889 a mathematician in Turin asked a question that
unsettled that floor: what is the smallest list of assumptions from which all of
counting follows? The answer is startlingly short. A handful of sentences
generate addition, multiplication, the infinitude of the primes, and every
theorem of arithmetic anyone has ever used. The same question, pressed harder,
revealed something less comfortable: no finite list of sentences can capture
everything that is true about the numbers it describes.

### The expression

The five axioms, in their modern form, say:

1. $0$ is a natural number.
2. Every natural number $n$ has a successor $S(n)$, also a natural number.
3. $S(n)\neq 0$ for every $n$: zero is nobody’s successor.
4. If $S(m)=S(n)$ then $m=n$: succession never repeats.
5. If a property $P$ holds of $0$, and holds of $S(n)$ whenever it holds of $n$,
   then it holds of every natural number.

The last of these is the induction schema displayed above. Addition and
multiplication are not assumed at all; they are *defined*, by recursion:
$a+0=a$, then $a+S(b)=S(a+b)$; and $a\times 0=0$, then
$a\times S(b)=a\times b+a$. Everything else in arithmetic is built from these.

### The meaning

The axioms describe a single infinite chain with a first link and no branches:
every number has exactly one successor, and each nonzero number is the successor
of exactly one number. The fifth axiom is the one that closes the chain. It says
that the numbers reached from $0$ by repeated succession are *all* the natural
numbers — there are no extra inhabitants hiding outside the chain.

That is why induction is both a proof technique and a definition. As a technique
it carries a claim from case to case; as a definition it states that the natural
numbers are the smallest structure satisfying the other four axioms.

### The symbols

$\mathbb{N}$ denotes the natural numbers as a completed collection. $0$ is the
distinguished starting element. $S$ is the successor function, the formal
counterpart of "add one". $P$ stands for any property whatsoever — an equation,
a divisibility claim, a statement about sums. $\forall$ means "for all", $\wedge$
means "and", and $\Rightarrow$ means "implies".

### The discovery

Richard Dedekind published *Was sind und was sollen die Zahlen?* in 1888,
characterising the number sequence as a simply infinite system: a set with a
distinguished element and an injective map whose image omits that element, closed
under induction. Giuseppe Peano, working independently in Turin, published
*Arithmetices principia, nova methodo exposita* in 1889 in Latin. He gave nine
axioms, some redundant, in a notation of his own devising — the symbols $\in$
and $\subset$ descend from that project — and he cited Dedekind.

Two details matter for anyone reading the original. Peano’s list began at $1$;
the zero-based presentation above became standard in later editions of his
*Formulario mathematico*. And his induction axiom quantifies over properties
rather than over set-codes, which makes it a second-order statement. The
first-order version, in which induction becomes an infinite scheme of axioms,
was isolated in the 1930s by Skolem and by Hilbert and Bernays, and it is a
different and weaker object.

### The insight

Successor plus induction is a complete description of counting, and the economy
is the point. Nothing is assumed about magnitude, order, or arithmetic
operations; they are recovered. Order appears because the chain runs forward;
addition appears because you can iterate the step; multiplication appears
because you can iterate the iteration.

The sting is in what the fifth axiom cannot be. Written in first-order logic it
admits unintended models: structures that satisfy every axiom and still contain
infinitely many "non-standard" numbers beyond the ordinary ones. Compactness
guarantees such models exist. The axioms pin down the behaviour of arithmetic
but not its identity.

### The demonstration

Claim: the sum of the first $n$ odd numbers is $n^2$, that is
$1+3+5+\cdots+(2n-1)=n^2$.

For $n=1$ both sides are $1$. Suppose the claim holds for $n$. Adding the next
odd number gives $n^2+(2n+1)$, and $n^2+2n+1=(n+1)^2$, which is the claim for
$n+1$. By induction it holds for every $n$.

The proof is short because the two recursions are the same recursion. The sum is
defined by adding one more term; the successor is defined by taking one more
step. Induction is the statement that these two marches keep in step forever.

### The significance

The Peano axioms turned arithmetic into an object of study rather than a skill,
and in doing so made two later discoveries possible. Gödel’s first incompleteness
theorem shows that any consistent, effectively axiomatised theory strong enough
to express arithmetic leaves some true statements unprovable; his second shows
that such a theory cannot prove its own consistency. Both results are *about*
systems of the kind Peano built; without a precise axiomatisation there would
have been nothing to prove incomplete.

The same structure reappeared in computing. An inductive datatype is a Peano
algebra: a zero constructor, a successor constructor, and structural induction
as the matching elimination rule. Recursion, termination proofs and the design
of proof assistants such as Coq and Lean all inherit the shape of these five
sentences.

### The connections

This entry is the foundation of **[002](#w002)**, where induction is used as a
working technique. Its limits are the subject of **[173](#w173)** and
**[174](#w174)**: the incompleteness theorems describe what no such axiom system
can accomplish.

### The reflection

The wonder is not that five sentences cover arithmetic. It is that arithmetic is
exactly the kind of thing five sentences can describe, and at the same time not
the kind of thing any finite description can exhaust. Formalisation made counting
precise and, in the same gesture, made its horizons visible.
