---
id: '174'
slug: godel-second-incompleteness-theorem
title: Gödel’s second incompleteness theorem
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
  latex: 'T\ \text{consistent}\ \Rightarrow\ T\nvdash\operatorname{Con}(T)'
  source: such a system cannot generally prove its own consistency
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: S
    meaning: the formal theory under discussion, taken to be recursively axiomatised, consistent and strong enough to represent primitive recursive arithmetic
    status: verified
  - symbol: ⊥
    meaning: a fixed contradiction, written as zero equals one when a concrete formula is wanted
    status: verified
  - symbol: Prf(x, y)
    meaning: the arithmetic relation asserting that x codes a proof of the formula with code y, decidable by a finite check
    status: verified
  - symbol: Prov(y)
    meaning: the provability predicate, asserting that some x satisfies Prf(x, y)
    status: verified
  - symbol: Con(S)
    meaning: the consistency sentence of S, the negation of Prov applied to the code of the contradiction
    status: verified
  - symbol: ⌜φ⌝
    meaning: the Gödel number of the formula φ, a natural number coding its syntax
    status: verified
  - symbol: G
    meaning: the Gödel sentence of the first theorem, constructed to assert its own unprovability
    status: verified
connection: "a system’s own axioms ↔ the one sentence they cannot certify"
payoff: "The precise limit that a consistent system cannot certify its own consistency"
connections:
  - '173'
  - '172'
  - '001'
sources:
  - godel1931
  - loeb1955
status: editorial-review
accessibility:
  spoken: A formal system that is consistent and strong enough for arithmetic cannot prove, using only its own axioms, that it is consistent.
  equations:
    - alt: S proves that the Gödel sentence G is equivalent to the statement that G is not provable in S.
      note: the diagonal fixed point
    - alt: S proves that if G is provable, then a contradiction is provable.
      note: the implication obtained from the derivability conditions
  status: auto
editorial:
  imported: false
  word_count: 1033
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
    - checked in wave 4 - Godel 1931 contains both theorems (the second as Theorem XI, sketched); the Hilbert-Bernays derivability conditions located in Grundlagen der Mathematik II, 1939 (per Sieg and Ravaglia's account and Lob's own citation); Lob 1955 (Journal of Symbolic Logic 20, 115-118) verified; the 1.1 times ten to the 40 string count recomputed
    - Hilbert-Bernays 1939 and Gentzen 1936 need bibliography entries; both have been proposed
    - the claim that set theory proves the consistency of arithmetic needs a precise statement of the metatheory and a model-theory review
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

Hilbert’s programme asked for a proof that mathematics will never contradict
itself, using only methods no one could doubt: finite strings, finite checks,
no completed infinity. Gödel’s second theorem closes the most natural route. A
system strong enough to describe its own proofs, if consistent, cannot prove
the sentence that says it is consistent.

The result is easy to overread. It does not say consistency is unprovable, or
that mathematics rests on faith. It says the certificate cannot be issued by
the system being certified. Something stronger must sign it, and that
something inherits the question one level up.

### The expression

The source line is a proposition, and “generally” carries the hypotheses.
Precisely: let $S$ be a formal theory whose axioms a machine can list, which
is consistent, and which is strong enough to represent the primitive recursive
functions. Then $S$ does not prove $\mathrm{Con}(S)$, the sentence of its own
language saying that no number codes a proof of a contradiction.

Each hypothesis works: recursive axiomatisation lets the system check its own
formulas, consistency makes the conclusion bite, and arithmetic strength
supplies the coding of finite sequences that turns syntax into numbers.

The theorem does not say no theory can prove $\mathrm{Con}(S)$ — set theory
proves the consistency of arithmetic by exhibiting a model. It forbids the
self-certifying case: if $S$ proves $\mathrm{Con}(S)$, then $S$ is
inconsistent.

### The meaning

Once proofs are coded, consistency becomes an ordinary sentence about
integers: for every $x$, $x$ fails to code a proof of $0=1$. A machine can
inspect any particular $x$. What it cannot do from inside $S$ is rule out all
$x$ at once.

Every finite instance is available; the universal statement is not. The system
can verify its cleanliness up to any fixed proof length and cannot convert
that into a certificate covering all lengths. The gap is one quantifier wide.

### The symbols

$S$ is the theory, recursively axiomatised, consistent and strong enough for
arithmetic. $\bot$ is a fixed contradiction, written $0=1$ when a concrete
formula is wanted. $\mathrm{Prf}(x,y)$ is the relation “$x$ codes a proof of
the formula numbered $y$”, decidable by a finite check. $\mathrm{Prov}(y)$
abbreviates “for some $x$, $\mathrm{Prf}(x,y)$”, and $\mathrm{Con}(S)$ is
$\neg\mathrm{Prov}(\lceil\bot\rceil)$. The corners denote the Gödel number of
the enclosed formula. $G$ is the sentence that asserts its own unprovability.

Different codings give different consistency sentences, but $S$ proves them
equivalent, so provability does not depend on the choice.

### The discovery

Gödel published the result in 1931, in the same paper as the first theorem,
and stated it with a sketch rather than a full formalisation. The paper was
aimed at Principia Mathematica and at Hilbert’s programme, and answered it
directly: the consistency proof Hilbert wanted could not be carried out in the
theory it was meant to secure.

Hilbert and Bernays isolated the conditions a provability predicate must
satisfy, now called the derivability conditions. Martin Löb proved in 1955 the
general form: if $S$ proves that provability of $\phi$ implies $\phi$, then
$S$ proves $\phi$. The second theorem is the case $\phi=\bot$.

This paragraph is **unverified for publication**: the 1931 paper, the
Hilbert–Bernays conditions and Löb’s note have not yet been checked.

### The insight

The first theorem is proved outside $S$, in ordinary language. The second
comes from noticing that the proof is elementary enough to reproduce inside
$S$, with one addition. Every step of the form “if $S$ proved this, then $S$
would prove that” must become a theorem about the predicate $\mathrm{Prov}$.

The licences are the derivability conditions, labelled $D_1$ to $D_3$: a
proof of $\phi$ yields a proof of $\mathrm{Prov}(\lceil\phi\rceil)$; $S$ can
iterate its own provability predicate; and provability is closed under modus
ponens. The second is what the first theorem does not need, and it makes
$\mathrm{Con}(S)$ provably equivalent to $G$.

The shape is then fixed: the fixed point gives $G$ exactly when $G$ is
unprovable, the conditions turn a hypothetical proof of $G$ into a proof of
$\bot$, and the first theorem forbids that.

### The demonstration

Write $H$ for $\neg\mathrm{Prov}(\lceil G\rceil)$, so the fixed point reads

$$
S\vdash G\leftrightarrow H.
$$

Step one. By $D_1$ and $D_3$, $S$ proves that a proof of $G$ yields a proof of
$H$. By $D_2$, it also proves that a proof of $G$ yields a proof of
$\mathrm{Prov}(\lceil G\rceil)$. But $H$ denies that a proof of $G$ exists, so
applying $D_3$ to the tautology $H\to(\neg H\to\bot)$ turns the pair into a
proof of $\bot$:

$$
S\vdash \mathrm{Prov}(\lceil G\rceil)\to\mathrm{Prov}(\lceil\bot\rceil).
$$

Step two. Contraposition gives $S\vdash\mathrm{Con}(S)\to
\neg\mathrm{Prov}(\lceil G\rceil)$, and the fixed point turns the consequent
into $G$. So $S\vdash \mathrm{Con}(S)\to G$.

Step three. If $S$ proved $\mathrm{Con}(S)$ it would prove $G$, which the
first theorem forbids for a consistent $S$. Hence $S$ does not prove
$\mathrm{Con}(S)$.

The finite picture shows what fails. For each numeral $k$, let
$\mathrm{Con}_k(S)$ say that no proof of $\bot$ has fewer than $k$ symbols.
That is a bounded statement about a finite search, and $S$ proves every
instance. The universal statement over all $k$ is $\mathrm{Con}(S)$, the one
$S$ cannot prove. Over a ten-symbol alphabet there are about
$1.1\times10^{40}$ strings of at most forty symbols. No finite bound reaches
the quantifier.

### The significance

The immediate casualty was Hilbert’s programme. A finitary consistency proof
for arithmetic cannot be formalised inside arithmetic, so the certificate must
come from a stronger theory. Gentzen’s 1936 proof shows the shape of the
price: transfinite induction up to the ordinal $\varepsilon_0$, a principle
arithmetic does not contain.

The theorem organises a hierarchy. Set theory proves the consistency of
arithmetic, stronger theories prove weaker ones, and each step upward buys a
certificate the theory below cannot issue. Consistency strength becomes a
measurable relation.

Proof assistants inherit the limit. A system such as Coq or Isabelle rests on
a kernel whose consistency is assumed rather than proved inside it, and the
theorem says this is not an engineering oversight.

In logic the pattern became provability logic: read “provable in $S$” as a
modal operator and the derivability conditions become axioms, with Löb’s
theorem as the characteristic axiom of GL.

### The connections

**[173](#w173)** proves the first theorem and supplies $G$; this entry results
from formalising that proof inside $S$, hence the conditions here.
**[172](#w172)** gives the computational form of the same limit: a machine
enumerating the theorems of $S$ halts on a contradiction exactly when $S$ is
inconsistent, so $\mathrm{Con}(S)$ is a non-halting statement.
**[001](#w001)** sets out the Peano axioms, the standard theory meeting the
strength hypothesis.

### The reflection

What the theorem rules out is one kind of argument: one that uses the axioms
of $S$ to show that $S$ never derives a contradiction. Consistency can still
be established, but only by a theory that assumes something $S$ cannot prove.
The result concerns the direction of justification, not the reliability of the
integers.
