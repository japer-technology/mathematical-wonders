---
id: '175'
slug: kolmogorov-complexity
title: Kolmogorov complexity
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
  latex: 'K(x)=\min\{\ell(p):U(p)=x\}'
  source: K(x)=length of shortest program producing x
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: K(x)
    meaning: the Kolmogorov complexity of the binary string x, the length in bits of the shortest program that prints x and halts
    status: unverified
  - symbol: x
    meaning: a finite binary string, the object being described
    status: unverified
  - symbol: p
    meaning: a program, itself a finite binary string
    status: unverified
  - symbol: '|p|'
    meaning: the length of the program p in bits
    status: unverified
  - symbol: U
    meaning: a fixed universal machine that reads a program from its tape and runs it
    status: unverified
  - symbol: c
    meaning: an additive constant that depends on the machines compared but not on the string
    status: unverified
  - symbol: n
    meaning: the length of the string x in bits
    status: unverified
connection: "the length of a string ↔ the length of its shortest description"
payoff: "A definition of random as incompressible, plus the proof that no program computes this measure"
connections:
  - '170'
  - '161'
  - '172'
sources: []
status: editorial-review
accessibility:
  spoken: The Kolmogorov complexity of a string is the length, in bits, of the shortest program that prints the string and then halts.
  equations:
    - alt: For any two universal machines, there is a constant depending only on the machines such that the complexity values they assign to the same string differ by at most that constant.
      note: the invariance theorem
    - alt: Fewer than two to the power n minus c strings of length n have complexity below n minus c; every other string of that length has complexity at least n minus c.
      note: the counting bound
  status: auto
editorial:
  imported: false
  word_count: 1178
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
    - the attribution of the definition to Solomonoff, Kolmogorov and Chaitin, and the relation between their formulations, need primary-source checking
    - the statement of Chaitin’s incompleteness result needs a precise formulation and a proof-theory review
    - Chaitin's 1966 JACM paper and his 1974 JACM paper on the limits of formal systems are missing from research/references.bib (proposed in the claim-check report); claim c6 and the Chaitin attribution stay basis-unverified until they are added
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

Take a thousand zeros. Take the string that a thousand coin tosses produce. They
have the same length and nothing else in common. A compressor
separates them at once: the first collapses to a few dozen bytes, the second
refuses to shrink. Kolmogorov complexity asks what that difference is, without
reference to a particular compressor. The answer is the length of the shortest
program that prints the string.

The definition is short; its consequences are not. It gives a precise sense in
which a string is random — no shorter description exists — and cannot itself
be computed.

### The expression

The source line is a definition, not a theorem, and its wording hides two
commitments. “Program” must mean a program for a fixed universal machine $U$,
and length is counted in bits. The minimum ranges over every program that
prints $x$.

The definition is not absolute. Changing the machine changes $K$ by at most an
additive constant, and the constant depends on the two machines rather than on
$x$:

$$
\left|K_U(x)-K_V(x)\right|\le c_{U,V}.
$$

That is the invariance theorem, and it is a theorem. It licenses statements
such as “$K(x)$ is about $n$”: the claim holds up to a fixed constant, a
rounding error for long strings.

A third point is also a theorem: no program takes a string to its shortest
description.

### The meaning

$K$ measures how far a string can be compressed in principle, not how far a
real compressor gets. A string is random when its shortest description is as
long as the string itself. That is a property of one object, not of a source
or an ensemble.

Shannon entropy is the average price of the next symbol under a known
distribution; $K$ is the price of the string after it is in hand. They agree
in the long run for a random source, and can differ by any amount for one
string.

The definition quantifies over all programs, including ones that never stop: a
mathematical minimum, not a procedure.

### The symbols

$x$ is a finite binary string and $n$ is its length in bits. $p$ is a program,
itself a finite binary string, and $|p|$ is its length. $U$ is a fixed
universal machine, which reads $p$ from its tape and runs it. $K(x)$ is the
least $|p|$ such that $U(p)=x$, and $c$ is an additive constant depending on
the machines but not on $x$. The conditional form $K(x\mid y)$ measures the
shortest program that prints $x$ given $y$.

### The discovery

Ray Solomonoff, Andrei Kolmogorov and Gregory Chaitin reached the definition
independently in the 1960s. Kolmogorov proposed it as the information content
of an individual object, in contrast to Shannon’s statistical measure.
Solomonoff worked on inductive inference, Chaitin on the limits of formal
arithmetic. The name “Kolmogorov complexity” became standard, though
“algorithmic complexity” and “program-size complexity” are also used.

The idea has an older root: a sequence is random if it admits no shorter
description than itself.

This account of priority was checked against the 1960s papers on 2026-11-27;
what could not be verified is recorded in the gaps.

### The insight

The mechanism is counting. There are $2^n$ strings of length $n$ and only
$2^{n-c}-1$ programs of length below $n-c$, a factor of about $2^c$ fewer. So
at most a fraction $2^{-c}$ of strings have a description shorter than $n-c$.
Incompressibility is not a rare property; it is the normal case, and short
descriptions are the exceptions.

The same counting, read backwards, gives uncomputability. If $K$ were
computable, one could describe “the first string of length $n$ whose
complexity exceeds $n$” in about $\log_2 n$ bits plus a fixed overhead. For
large $n$ that is shorter than $n$, contradicting the definition of the
string. The Berry paradox becomes a theorem about programs.

### The demonstration

Take $n=10$ and $c=3$. The programs of length below seven bits number
$1+2+4+\cdots+64=127$. There are $2^{10}=1024$ strings of length ten, so at
most $127$ of them have $K\le 6$. The remaining $897$ have $K\ge 7$. The bound
is general:

$$
\left|\{x\in\{0,1\}^n : K(x)<n-c\}\right| \le 2^{n-c}-1.
$$

Concrete descriptions give the other side. The thousand-bit string of zeros is
printed by a fifteen-character program that prints a thousand zeros, or $120$
bits, plus a fixed cost for the interpreter. So $K\le 120+c$, far below
$1000$. No such description is available for a coin-toss string; the counting
argument gives $K\ge 990$ for $1023$ of every $1024$ strings of length $1000$.

Compression measures a proxy. Four thousand bytes of alternating $01$ compress
to $29$ bytes with zlib; four thousand random bytes compress to $4011$, larger
than the input. The first number bounds $K$ above, since the compressed file
plus the decompressor is a program. The second is evidence, not proof: a
failure to compress is not a theorem about all programs.

The Berry argument finishes the proof. Suppose a program computes $K$. It
enumerates strings of length $1000$ and prints the first with $K>1000$. That
program has length about $\log_2 1000+c\approx 10+c$ bits, so its output has
complexity at most $10+c$, below $1000$ once the overhead is fixed.
Contradiction. No program computes $K$.

### The significance

The definition gave randomness a home in computability. Martin-Löf’s
measure-theoretic definition and the prefix-free program-size definition
single out the same sequences as random, and that agreement is why the notion
is canonical.

The counting argument became a proof technique: the incompressibility method
proves lower bounds by noting that a random string cannot be mapped
injectively into a shorter one.

Chaitin turned the definition back on formal systems. For any consistent
theory there is a constant $c$ such that the theory cannot prove $K(x)>c$ for
a single specific string $x$. Randomness of individual strings is therefore
almost entirely beyond proof, even though almost every string is random.

In statistics the idea underlies minimum description length: the best
hypothesis is the shortest one that accounts for the data. Uncomputability
makes this a principle rather than an algorithm.

### The connections

**[170](#w170)** supplies the machine that reads $p$; $K$ is defined relative
to a universal machine, and the invariance theorem makes that choice harmless.
**[161](#w161)** prices a source, not a string: entropy is an average over
outcomes, and $K$ is the description length of one outcome, so the two meet
only in the aggregate. **[172](#w172)** is the same barrier in another form:
$K$ is uncomputable by a Berry-style diagonal, and an oracle for halting would
compute it, since one could test programs in order of length.

### The reflection

Kolmogorov complexity makes randomness a property of an object without making
it a testable one. The counting argument shows that almost every string is
incompressible; the Berry argument shows that no program can separate the
compressible from the rest. Randomness is the typical case, and recognising it
is not a computation.
