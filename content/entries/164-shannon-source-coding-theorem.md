---
id: '164'
slug: shannon-source-coding-theorem
title: Shannon source-coding theorem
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
  latex: 'H(X)\le\mathbb{E}\,\ell(X)<H(X)+1'
  source: best average code length ≈ entropy
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: H
    meaning: the entropy of the source in bits per symbol
    status: unverified
  - symbol: L
    meaning: the expected codeword length in bits, averaged over the source distribution
    status: unverified
  - symbol: n
    meaning: a block length, the number of source symbols encoded together
    status: unverified
  - symbol: ℓ(x)
    meaning: the length in bits of the codeword assigned to the symbol x
    status: unverified
  - symbol: p(x)
    meaning: the probability that the source emits the symbol x
    status: unverified
  - symbol: Kraft sum
    meaning: the sum over symbols of two to the power minus the codeword length, which no prefix code can push above one
    status: unverified
connection: "an ensemble’s uncertainty ↔ the smallest average description length"
connections:
  - '161'
  - '163'
  - '175'
sources: []
status: draft
accessibility:
  spoken: No lossless code has an average length below the entropy of its source, and codes exist whose average length is less than the entropy plus one bit.
  equations:
    - alt: "Four tenths times the base-two logarithm of two point five, plus two lots of two tenths times the base-two logarithm of five, plus two lots of one tenth times the base-two logarithm of ten, equals two point one two two bits."
      note: direct evaluation of the entropy of the five-symbol source
    - alt: "The entropy is at most the average length, which is less than the entropy plus one: two point one two two is at most two point two, which is less than three point one two two."
      note: the worked example checked against the two-sided bound
    - alt: "The sum over symbols of two to the power minus the length of that symbol’s codeword is at most one."
      note: the Kraft inequality used in the converse
    - alt: "H minus L equals the sum of p of x times the base-two logarithm of two to the power minus the codeword length divided by p of x, which is at most the base-two logarithm of the sum of two to the power minus those lengths, and that is at most zero."
      note: the converse argument by Jensen’s inequality
  status: auto
editorial:
  imported: false
  word_count: 1152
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
  - the 1948 and 1952 papers and the later arithmetic-coding literature await a check against the recorded works before this account can be treated as final
  - the Huffman lengths and block-code figures were computed here and need an independent check
  - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Run a compressor over a text file and the size falls. Push harder, with a larger
window and a better model, and it falls further, until at some point the gains
stop. The floor is not a property of the program. It is a property of the source,
and Shannon located it exactly: the entropy in bits per symbol. No procedure that
decodes back to the original can beat that average, and codes that come within
one bit of it are easy to write.

The distance between those two claims is where the theorem lives. One half is an
impossibility result, the other an existence proof, and the same number governs
both.

### The expression

The entry’s expression is a proposition rather than a formula. It says three
things at once: every uniquely decodable binary code for a source of entropy $H$
satisfies $L\ge H$ on average; some prefix code satisfies $L<H+1$; and coding
blocks of $n$ symbols and letting $n$ grow drives the average length per symbol
to $H$. The approximation sign in the source string stands for that last
statement, which is what makes entropy the operative limit rather than a bound
with a stubborn one-bit gap.

The quantifiers matter. The claim concerns a source, meaning a probability
distribution over symbols, not any particular message. It assumes the
distribution is known, that symbols are independent draws from it, and that the
alphabet is finite. A merely injective assignment will not do: the bound is
proved for uniquely decodable codes, of which prefix codes are the convenient
special case.

### The meaning

Entropy counts typical strings. For a memoryless source and large $n$, almost all
of the probability sits on about $2^{nH}$ of the possible strings, and the rest
are so unlikely that they can be given long names without cost. A code is a way
of spending short names on the typical strings and long names on everything
else.

That is why the limit is entropy rather than some other feature of the source.
Compression is not the removal of redundancy in general. It is the assignment of
names in proportion to probability, and entropy is the average price of a
faithful assignment.

### The symbols

$H$ is the entropy of the source in bits per symbol. $L$ is the expected length
of a codeword in bits, averaged over the source distribution, and $n$ is a block
length. $\ell(x)$ is the length of the codeword assigned to the symbol $x$, and
$p(x)$ its probability. The code alphabet is binary, so lengths are whole numbers
of bits.

“Uniquely decodable” means that a concatenation of codewords has only one
parsing into symbols. Prefix-free codes, in which no codeword is a prefix of
another, are the standard way to guarantee it.

### The discovery

Shannon published both halves in 1948. The converse, that no code beats the
entropy, is a counting argument; the achievability half is a construction that
comes within a bit. Huffman published the optimal prefix code in 1952, having
devised it as a term-paper alternative to the method Fano had taught him.
Huffman coding is what most courses teach first, but it refines Shannon’s
existence proof rather than replacing the theorem.

The one-bit gap was closed much later by arithmetic coding, which represents a
whole message as an interval rather than symbol by symbol and so approaches the
bound without blocking. The publication history here awaits a check against the recorded works.

### The insight

The mechanism is a translation of the problem. Any prefix code has codeword
lengths satisfying the Kraft inequality, and any lengths satisfying it can be
realised by a prefix code. So the question of the shortest code becomes a
question about numbers: minimise $\sum_x p(x)\ell(x)$ subject to
$\sum_x 2^{-\ell(x)}\le 1$.

The solution is immediate once written that way. Set $\ell(x)$ near
$-\log_2 p(x)$, and the sum of $2^{-\ell(x)}$ is near the sum of the
probabilities, which is one. Rounding up to whole bits is what costs the extra
bit, and blocking is what dilutes the rounding over $n$ symbols.

### The demonstration

A source emits five symbols with probabilities $0.4$, $0.2$, $0.2$, $0.1$ and
$0.1$. Its entropy is

$$
H=0.4\log_2 2.5+2(0.2)\log_2 5+2(0.1)\log_2 10=2.122 \text{ bits},
$$

and a Huffman code for it assigns lengths $2,2,2,3,3$. The expected length is
$0.4(2)+0.2(2)+0.2(2)+0.1(3)+0.1(3)=2.2$ bits, and the Kraft sum is
$\tfrac14+\tfrac14+\tfrac14+\tfrac18+\tfrac18=1$ exactly, so the code is complete
and no codeword can be shortened without lengthening another. The theorem’s
window is obeyed:

$$
H\le L<H+1,\qquad 2.122\le 2.2<3.122.
$$

The allowance is loose here, and blocking tightens it. Code pairs of symbols as
single objects: there are twenty-five pairs, their entropy is twice the symbol
entropy, $4.244$ bits per pair, and a Huffman code for the pairs averages $4.32$
bits, or $2.16$ per symbol. The redundancy per symbol falls from $0.078$ to
$0.039$, roughly halved, as the block length doubles.

The converse is short. For any uniquely decodable code the lengths satisfy the
Kraft inequality,

$$
\sum_x 2^{-\ell(x)}\le 1 .
$$

Then, with the logarithm base two and Jensen’s inequality for its concavity,

$$
H-L=\sum_x p(x)\log_2\frac{2^{-\ell(x)}}{p(x)}
\le\log_2\sum_x 2^{-\ell(x)}\le 0,
$$

so $L\ge H$. Equality would force $2^{-\ell(x)}=p(x)$ for every symbol, which is
possible only when each probability is a negative power of two. That is why the
four-symbol source of the entropy entry can be coded at exactly $1.75$ bits,
while the five-symbol source here cannot reach $2.122$.

### The significance

The theorem is why lossless compression is a discipline rather than a bag of
tricks. It names the target, the entropy under the best available model of the
source, and it separates two questions that are easily confused: how good the
model is, and how efficiently the coder exploits it. A better model lowers $H$; a
better coder closes the gap to it. Arithmetic coding closed most of the second
gap, which is why the first is where compressors now compete.

It also explains a negative result that surprises people. A file of genuinely
random bytes cannot be compressed, not for want of ingenuity but because its
entropy is eight bits per byte. A program that shortened every such file would
give a code that beats the bound.

### The connections

**[161](#w161)** defines the entropy appearing on both sides of the inequality.
**[163](#w163)** identifies the excess length of a mismatched code with a
divergence, which is the redundancy this theorem bounds from below.
**[175](#w175)** moves the question from an ensemble to an individual string,
where no average exists and the corresponding quantity cannot be computed.

### The reflection

The theorem bounds an average over a source, not the length of any particular
message. A string can be far longer than $nH$ bits, and for every $n$ there are
strings that no shorter description fits. The guarantee is statistical, which is
why a second theory, about individual strings, was needed to say what
compression means for one file.
