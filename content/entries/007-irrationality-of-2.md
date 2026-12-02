---
id: '007'
slug: irrationality-of-2
title: Irrationality of √2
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
  latex: \sqrt{2} \notin \mathbb{Q}
  source: √2 ∉ ℚ
  confidence: high
  notes: []
symbols:
  - symbol: √2
    meaning: the positive real number whose square is two, and the length of the diagonal of a unit square
    status: unverified
  - symbol: ℚ
    meaning: the set of rational numbers, every quotient of two integers with nonzero denominator
    status: unverified
  - symbol: p, q
    meaning: integers with q nonzero, taken to have no common factor in the proof
    status: unverified
  - symbol: n
    meaning: a natural number in the general statement that the square root of n is irrational unless n is a perfect square
    status: unverified
  - symbol: m
    meaning: the integer half of p, written when p has been shown to be even
    status: unverified
  - symbol: v₂(x)
    meaning: the exponent of two in the prime factorisation of a positive integer x
    status: unverified
connection: "the diagonal of a unit square ↔ no ratio of whole numbers"
payoff: "The method of deriving an integer equation that forces a contradiction, reusable against other impossibility claims"
connections:
  - '033'
  - '088'
  - '048'
sources: []
status: editorial-review
accessibility:
  spoken: The square root of two is not a rational number; no fraction of two integers has square exactly two.
  equations:
    - alt: Four m squared equals two q squared, and therefore q squared equals two m squared.
      note: substitution step in the parity proof
  status: auto
editorial:
  imported: false
  word_count: 1133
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
    - the Hippasus story is recorded only in late sources and is presented here as legend, not evidence
    - the claim that Book V of the Elements answers the problem of incommensurables now rests on Heath’s translation (euclid1908) as the recorded basis; the commentary itself has not been read page by page
    - the bib lacks a key for Knorr’s 1975 study of the pre-Euclidean theory of incommensurables, so the Hippasus attribution stays unverified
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

A square with sides of length one has a diagonal, and the Pythagorean theorem
gives the square of that diagonal as two. Its length is the positive number
whose square is two. The diagonal can be drawn in one stroke. It cannot be
written as a fraction of whole numbers. Both statements hold at once, and the
second has a proof short enough to fit on a postcard.

What lasts is the method rather than the number. The argument does not
approximate the diagonal and watch the approximations fail. It supposes that a
fraction exists and derives a contradiction from the arithmetic of even and
odd, which puts the question beyond the reach of any amount of computation.

### The expression

$\sqrt2 \notin \mathbb{Q}$ is a proposition, not an equation. The symbol
$\mathbb{Q}$ denotes the rational numbers: every quotient $p/q$ of integers
with $q$ nonzero. The symbol $\sqrt2$ denotes the positive real number whose
square is two. The relation $\notin$ denies membership.

What the proposition asserts is that no pair of integers $p$ and $q$, with
$q$ nonzero, satisfies $p/q = \sqrt2$. Squaring gives the equivalent form
$p^2 = 2q^2$, and the proof works there, with an equation between integers and
no square roots left in it. Nothing denies that the diagonal has a length.
What is denied is that the length is a ratio.

### The meaning

A rational number is a ratio, and a ratio is what two lengths share when a
common unit measures both exactly. The side and the diagonal of a square share
no such unit, however finely the ruler is divided. Every fraction is either
slightly too short or slightly too long, and none is neither.

That is a statement about the reach of integer arithmetic, not about the
reality of the diagonal. Greek mathematics called such a pair of lengths
incommensurable: no common measure exists. In modern terms, the rationals have
gaps, and this is the oldest gap anyone identified.

### The symbols

$\sqrt2$ is the positive root of $x^2 = 2$; the negative root plays no part
here. $\mathbb{Q}$ is the field of rational numbers. The letters $p$ and $q$
denote integers, with $q$ nonzero, and in the proof they are taken to have no
common factor, which is what “in lowest terms” means. The symbol $\in$ reads
“is an element of”, so $\notin$ reads “is not”. The front-matter table records
each of these, including the valuation $v_2$ used below.

### The discovery

The discovery is attributed to the Pythagorean school of the fifth century
BC, and the attribution is weaker than the usual telling suggests. No
contemporary document survives. The story that a member of the school,
Hippasus, was drowned for revealing the result appears only in late sources
and should be treated as legend rather than evidence.

The aftermath is firmer. Aristotle refers to a proof that the diagonal of a
square is incommensurable with its side, so the result was established in some
form by his time. Plato’s Theaetetus depicts Theodorus proving irrationality
for the square roots of the non-square numbers up to seventeen. Book V of the
Elements then develops a theory of proportion, associated with Eudoxus, that
works whether or not the magnitudes compared have a common measure.

### The insight

The mechanism is counting prime factors on the two sides of an equation. If
$p^2 = 2q^2$, count how often 2 divides each side. On the left the count is
twice the count in $p$, so it is even. On the right it is one more than twice
the count in $q$, so it is odd. An integer cannot be counted two different
ways, and the contradiction is complete.

The lowest-terms condition does the same work in another idiom: it forbids $p$
and $q$ from both being even, and the equation forces exactly that. Both
readings depend on unique factorisation, and the same parity argument shows
that $\sqrt n$ is irrational for every natural number $n$ that is not a
perfect square.

### The demonstration

Suppose, for contradiction, that $\sqrt2 = p/q$, with $p$ and $q$ positive
integers having no common factor.

Squaring gives $p^2 = 2q^2$, so $p^2$ is even. A square is even only when its
root is even, so $p = 2m$ for some integer $m$. Substituting,

$$
4m^2 = 2q^2, \qquad q^2 = 2m^2.
$$

So $q^2$ is even, and therefore $q$ is even. Then $p$ and $q$ are both
divisible by 2, contradicting the assumption that they have no common factor.
The supposition is false.

The valuation reading is shorter. Write $v_2(x)$ for the exponent of 2 in the
prime factorisation of $x$. Then $v_2(p^2) = 2v_2(p)$ is even, while
$v_2(2q^2) = 1 + 2v_2(q)$ is odd, and an integer has only one valuation.

Numerical evidence shows why a proof is needed. The fractions $1/1$, $3/2$,
$7/5$, $17/12$, $41/29$ and $99/70$ all satisfy $p^2 - 2q^2 = \pm 1$, and
$99/70 = 1.4142857\ldots$ differs from $\sqrt2$ by about seven parts in a
hundred thousand. Better fractions exist at every accuracy. A search can never
separate “equal” from “closer than any test”, so the negative claim has to be
proved rather than computed.

### The significance

The immediate consequence was a rebuilding of proportion. Eudoxus’s theory,
preserved in Book V of the Elements, compares magnitudes without assuming a
common unit, and it is the ancestor of the modern definition of a real number.
Dedekind’s construction of the reals by cuts, published in 1872, gives the same
diagnosis in set-theoretic language: the rationals leave a gap where $\sqrt2$
belongs, and the reals fill it.

The proof also supplies a reusable pattern: suppose the object you want does
not exist, derive an equation between integers, and show that the equation
cannot hold. The same shape proves the irrationality of $\sqrt n$ for
non-square $n$ and of $\log_2 3$. It also settles a question about decimal
expansions. Neither terminating nor recurring decimals can represent
$\sqrt2$, since either behaviour would exhibit a fraction.

### The connections

**[033](#w033)** gives the diagonal its length: applied to a unit square, the
Pythagorean theorem yields $1^2 + 1^2 = 2$, so the object whose rationality is
at issue is produced by that theorem. **[088](#w088)** explains continued
fractions. Running the Euclidean algorithm on the diagonal and the side never
terminates, and its quotients are all 2, which gives
$\sqrt2 = [1; 2, 2, 2, \ldots]$; a rational number’s expansion always stops.
**[048](#w048)** covers constructible numbers: $\sqrt2$ is drawn as the
diagonal of a unit square, so constructibility is strictly broader than
rationality.

### The reflection

The proof does not measure the diagonal. It shows that no fraction can, which
is the stronger claim: the failure lies in the arithmetic of whole numbers,
not in the instrument used to compare two lengths.
