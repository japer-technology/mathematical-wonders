---
id: '173'
slug: godel-first-incompleteness-theorem
title: Gödel’s first incompleteness theorem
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
  latex: 'T\ \text{consistent, recursive}\ \Rightarrow\ \exists\,\varphi:\ T\nvdash\varphi,\ T\nvdash\neg\varphi'
  source: sufficiently strong consistent formal system ⇒ true statements unprovable within it
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: S
    meaning: a formal system, taken to be consistent, recursively axiomatised and strong enough to represent elementary arithmetic
    status: verified
  - symbol: ⌜φ⌝
    meaning: the Gödel number of the formula φ, a natural number coding its syntax, written in the body with ceiling brackets
    status: verified
  - symbol: Prf(x, y)
    meaning: the arithmetic relation asserting that x codes a proof of the formula with code y
    status: verified
  - symbol: Prov(y)
    meaning: the provability predicate, defined as the assertion that some number codes a proof of the formula with code y
    status: verified
  - symbol: G
    meaning: the Gödel sentence, constructed so that it asserts its own unprovability
    status: verified
  - symbol: ⊥
    meaning: a fixed contradiction, so that inconsistency is provability of the false
    status: verified
connection: "a system of axioms ↔ a true sentence the system cannot prove"
payoff: "The construction that turns the liar paradox into an arithmetic sentence no consistent system can decide"
connections:
  - '172'
  - '174'
  - '001'
sources:
  - godel1931
  - rosser1936
status: editorial-review
accessibility:
  spoken: Any formal system strong enough to express arithmetic, if it is consistent, leaves some true statements that cannot be proved within it.
  equations:
    - alt: G is the sentence S proves G if and only if A of the code of G, the diagonal lemma in the form the entry uses.
      note: the diagonal equivalence, stated schematically
  status: auto
editorial:
  imported: false
  word_count: 1135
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
    - checked in wave 4 - Godel 1931 (Monatshefte 38, 173-198), Rosser 1936 (Journal of Symbolic Logic 1, 87-91) and Gentzen 1936 (Mathematische Annalen 112, 493-565) publication records verified; the toy coding recomputed (431, 221, 22131, 434 digits)
    - Presburger and Gentzen are now recorded in the bibliography (presburger1930, gentzen1936)
    - the statement that G is true in the standard model needs a model-theory review for its precise formulation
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

“This sentence is not provable.” The liar paradox is old and never troubled
mathematics, because a sentence about words is not a sentence about numbers.
The achievement of 1931 was to make the sentence arithmetic: to build a
formula in the language of addition and multiplication that says, in that
language, that no proof of it exists.

The consequence is that a formal system strong enough to express arithmetic
cannot prove everything true in it. It is a theorem, with hypotheses that can
be checked, and does not say that mathematics is uncertain or that truth is
subjective. It says that no one system of rules exhausts the relation between
proof and truth.

### The expression

The statement is a theorem with two hypotheses and one conclusion. Take a
formal system $S$ that is consistent, whose axioms a machine can list, and
which is strong enough to represent the primitive recursive functions. Then
some sentence $G$ is such that $S$ proves neither $G$ nor its negation. If $S$
is consistent, $G$ is true in the standard integers.

Each hypothesis does work. Recursive axiomatisability lets a machine check
whether a string is a proof. Consistency prevents the system from proving
everything at once. Strength supplies the arithmetic needed to encode syntax;
“sufficiently strong” in the source is shorthand for that condition.

One phrase needs its scope fixed. $G$ is true in the standard model, the
ordinary integers, but not in every model of $S$: since $S$ cannot prove $G$,
some models satisfy its negation.

### The meaning

The theorem turns a philosophical distinction into an arithmetic one.
Provability becomes a numerical relation: $x$ codes a proof of the formula
with code $y$, checkable by counting. Truth stays semantic, a matter of what
the numbers do. Once proof is arithmetic, a formula can quantify over proofs,
and therefore over proofs of itself.

### The symbols

$S$ is the formal system. $\lceil\varphi\rceil$ is the Gödel number of a
formula, a natural number obtained by coding its symbols. $\mathrm{Prf}(x,y)$
is the arithmetic relation “$x$ codes a proof of the formula numbered $y$”,
and $\mathrm{Prov}(y)$ abbreviates the assertion that some $x$ satisfies it.
$G$ is the sentence constructed to assert its own unprovability, and $\bot$ is
a fixed contradiction, so that inconsistency is provability of $\bot$.
$\mathrm{Prf}$ is decidable by inspection; $\mathrm{Prov}$ is not.

### The discovery

Gödel published the result in 1931, in a paper whose title announces
unprovable sentences in the systems of Principia Mathematica and related
systems. The target was Hilbert’s programme: a formal system for classical
mathematics, a finitary proof of its consistency, and a demonstration that
every well-formed statement is decidable within it.

This paragraph is **unverified for publication**: the 1931 publication
details, the reception and the later strengthening come from secondary
accounts, and the works that would support them have not yet been examined.

Two refinements matter. Rosser showed in 1936 that the assumption of
ω-consistency could be weakened to plain consistency, at the cost of a more
complicated sentence. Gentzen showed in the same year that the consistency of
arithmetic can be proved by transfinite induction, a method the system does
not contain.

### The insight

Self-reference is manufactured, not quoted. For any formula $A(x)$ with one
free variable, the diagonal lemma supplies a sentence $G$ with

$$
S\vdash G\leftrightarrow A(\lceil G\rceil).
$$

The construction works because substitution is arithmetical: a computable
function takes the code of a formula and the code of a numeral and returns the
code of the result. Because that function is primitive recursive, the system
can represent it, and feeding the substitution function its own code twice
produces the fixed point.

### The demonstration

A toy coding shows the mechanism. Assign digits to symbols: $0$ to $1$, $S$ to
$2$, $=$ to $3$, $x$ to $4$. The formula $x=0$ becomes $431$; the numeral for
two, $SS0$, becomes $221$; substituting that numeral for $x$ gives $SS0=0$,
coded $22131$. Substituting a formula’s own code into itself repeats the
operation on a larger numeral: the formula coded $431$ becomes a string of
$434$ digits. The code of the output is a computable function of the code of
the input, all the diagonal lemma needs. Gödel’s own coding uses prime powers;
the principle is the same.

The proof then has three parts.

Assume $S$ is consistent and let $G$ satisfy
$S\vdash G\leftrightarrow\neg\mathrm{Prov}(\lceil G\rceil)$.

If $S$ proved $G$, then a proof would exist, and since $\mathrm{Prf}$ is
representable, $S$ would prove $\mathrm{Prov}(\lceil G\rceil)$. Combined with
$G$, that gives a contradiction. So $S$ does not prove $G$.

If $S$ proved $\neg G$, it would prove $\mathrm{Prov}(\lceil G\rceil)$. That
is consistent with $G$ being unprovable only if the system proves a false
arithmetic statement, since $\mathrm{Prov}$ is false in the standard model
whenever $G$ is unprovable. Gödel excluded this by assuming ω-consistency;
Rosser’s variant removes the assumption by changing the sentence.

Finally, if $S$ is consistent, $G$ is true: it says that $G$ is unprovable,
and the first step shows that it is. Here the argument steps outside $S$ into
ordinary reasoning, which is why the conclusion is about $S$ rather than a
theorem of $S$.

The strength hypothesis can be tested by removing it. Presburger arithmetic
has addition but not multiplication, is recursively axiomatised, and is
complete, consistent and decidable; Gödel’s argument does not apply, because
it cannot code sequences of symbols.

### The significance

Hilbert’s programme, as conceived, cannot be carried out. No consistent system
strong enough for arithmetic proves its own completeness, and by the second
theorem it does not prove its own consistency either. Consistency can still be
established, but only by methods outside the system, as Gentzen’s transfinite
induction shows.

The proof changed logic by making syntax an object of arithmetic.
$\mathrm{Prf}$ is the ancestor of the halting predicate, and the
recursion-theoretic view of proof underlies proof theory and automated
deduction.

The theorem is often over-read. It does not show that minds transcend
machines, that mathematics is inconsistent or that every question is
undecidable. It shows that a particular combination cannot hold together.

### The connections

**[172](#w172)** is the same diagonal move in the setting of machines: the
unprovable sentence becomes an undecidable set, and either result can be
derived from the other. **[174](#w174)** takes the next step, formalising the
first theorem inside the system to show that consistency is itself unprovable.
**[001](#w001)** describes the axioms of arithmetic that supply the strength
the theorem requires and that make the arithmetisation possible.

### The reflection

A recursively axiomatised system can have any two of completeness, consistency
and strength, but not all three. What fails is not truth: the integers have
definite properties, and $G$ has a definite truth value in them. What fails is
the certificate, since no fixed set of rules can certify every truth of
arithmetic.
