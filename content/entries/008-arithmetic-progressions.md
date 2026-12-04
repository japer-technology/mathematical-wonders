---
id: '008'
slug: arithmetic-progressions
title: Arithmetic progressions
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
  latex: a_{n} = a_{1} + (n-1)d
  source: aₙ = a₁ + (n-1)d
  confidence: high
  notes: []
symbols:
  - symbol: aₙ
    meaning: the term at position n in the progression
    status: unverified
  - symbol: a₁
    meaning: the first term, the value at position one
    status: unverified
  - symbol: d
    meaning: the common difference, the fixed amount added at every step; it may be negative or zero
    status: unverified
  - symbol: n
    meaning: a positive integer marking position in the sequence, not a value
    status: unverified
  - symbol: Sₙ
    meaning: the sum of the first n terms, used in the demonstration
    status: unverified
  - symbol: i
    meaning: the running index in the pairing argument, ranging from 1 to n
    status: unverified
connection: "a fixed step ↔ a straight line through equally spaced points"
payoff: "The forward-backward pairing that turns a sum of equally spaced terms into one multiplication"
connections:
  - '002'
  - '081'
  - '089'
sources: []
status: editorial-review
accessibility:
  spoken: a sub n equals a sub 1 plus n minus one times d, which gives the term at position n of a sequence that adds the same difference at every step.
  equations:
    - alt: Twice the sum of the first hundred terms equals one hundred multiplied by seven plus three hundred and four, giving thirty-one thousand one hundred; the sum itself is fifteen thousand five hundred and fifty.
      note: pairing argument for the worked example
  status: auto
editorial:
  imported: false
  word_count: 1006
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
    - the entry declines a discovery date by design; the recorded chronology basis is the Nine Chapters (ninechapters100, c. 100 CE), and MacTutor notes that its chapter 3 (Distribution by Proportion) uses arithmetic and geometric progressions, so the basis is defensible though not a statement of priority
    - the worked numbers were recomputed; the hundredth term is 304, twice the sum is 100 times 7 plus 304, giving 31100, and the sum itself is 15550; the three-prime argument and the 3, 5, 7 exception were checked
    - Dirichlet's theorem is recorded (dirichlet1837); the Green-Tao theorem has no bibliography record yet (proposed key greentao2008, Annals of Mathematics 167 (2008) 481-547)
    - the claim that second differences vanish is stated for the discrete case and should be checked by a reviewer against the finite-difference convention used elsewhere in the book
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

Two numbers fix an endless sequence. Choose a first term and a fixed amount to
add at every step, and each later term is determined; no further choices
remain. The compression is extreme, and this is the first place where a local
rule can be watched generating a global pattern.

The pattern is a straight line sampled at whole numbers. That is why
arithmetic progressions appear wherever even spacing matters, in calendars
and instalments and the residues of modular arithmetic, and why they serve as
the baseline against which faster and slower growth is measured.

### The expression

$a_n = a_1 + (n-1)d$ is a closed form: an explicit rule for the term at
position $n$, not a statement waiting to be proved. What it encodes is a
starting value and a step size.

The $n-1$ is not decoration. Reaching the $n$th term from the first takes
$n-1$ steps, so the first term occurs at $n=1$, where the step contributes
nothing. An equivalent description is the recurrence $a_{n+1} = a_n + d$,
which says the same thing one step at a time. The closed form is what makes
the $n$th term computable without walking through the sequence.

### The meaning

A constant difference is the discrete form of a constant slope. Plot the
terms and they lie on a straight line; difference consecutive terms and the
same number comes out every time; difference again and zero does.

There is a second reading that matters later. Fix $d$ and look at the terms
modulo $d$: every one of them is congruent to the first. An arithmetic
progression is a single residue class modulo $d$, travelled in order, and
modular arithmetic is the study of how the integers split into such classes.

### The symbols

$a_1$ is the first term and $d$ is the common difference, which may be
negative or zero. The index $n$ is a positive integer marking position rather
than value, and $a_n$ is the term at that position. In the demonstration $S_n$
denotes the sum of the first $n$ terms, and $i$ is the running index in the
pairing. The front-matter table records each symbol.

### The discovery

An arithmetic progression is a definition, so there is no discovery date to
report; what has a history is the closed form for its sum. That formula is
old, appearing in problem texts from several traditions, and the familiar
anecdote about a schoolchild summing the numbers from one to a hundred is
reported long after the event and belongs to anecdote rather than record.

The useful historical observation is different. Before algebraic notation,
the relation between a progression and its sum had to be argued spatially, as
a property of a staircase of counters. The formula is unchanged; only the
language of the proof moves.

### The insight

Write the sum forwards and then backwards, and add the two lines column by
column. Every column has the same total, because moving one place to the right
adds $d$ and moving one place to the left subtracts it. Doubling the sum
therefore multiplies the first-plus-last total by the number of terms.

The pairing is a reflection of the index: the map taking $i$ to $n+1-i$
preserves the sum $a_i + a_{n+1-i}$. When $n$ is odd one term sits alone in
the middle, and its value is exactly the average of the first and last, so the
count still works. Nothing about individual values matters beyond their even
spacing.

### The demonstration

Take $a_1 = 7$ and $d = 3$. The progression begins $7, 10, 13, 16$, and its
hundredth term is $7 + 99 \times 3 = 304$. Pairing first with last gives the
total

$$
2S_{100} = 100 \times (7 + 304) = 31100, \qquad S_{100} = 15550.
$$

The closed form for the sum agrees. It gives
$100 \times (2 \times 7 + 99 \times 3)/2 = 15550$, and in general
$S_n = n(2a_1 + (n-1)d)/2$, the same statement as $n(a_1 + a_n)/2$.

The spacing also constrains where primes can sit. Suppose $a$, $a+d$ and
$a+2d$ are all prime. If $d$ is not divisible by 3, the three terms occupy the
three residue classes modulo 3, so one of them is divisible by 3 and, being
prime, must equal 3. That forces the run $3, 5, 7$. If all three terms exceed
3, then $d$ is divisible by 3; and an odd $d$ would make the terms alternate
in parity, producing an even prime above 2, so $d$ is also even. Hence $d$ is
a multiple of 6, as in $5, 11, 17$ with $d = 6$.

### The significance

Arithmetic progressions are the arithmetic of residues. Modular arithmetic
partitions the integers into progressions with common difference $m$, and the
Chinese remainder theorem describes how two such partitions intersect.
Dirichlet’s theorem states that every progression $a, a+d, a+2d, \ldots$ with
$\gcd(a,d) = 1$ contains infinitely many primes, and the Green–Tao theorem
states that progressions of primes of every finite length exist.

The sum formula has a geometric reading worth keeping. The staircase of terms
and the trapezium whose parallel sides are the first and last terms enclose
the same area, which is why one formula serves for both. The contrast with
compound growth is the cleanest way to see what linearity means: simple
interest adds a fixed amount, compound interest multiplies.

### The connections

**[002](#w002)** proves the closed form and the sum formula by induction; the
inductive step is exactly “add $d$ to both sides”. **[081](#w081)** treats
modular arithmetic, where an arithmetic progression is one residue class and
its common difference is the modulus. **[089](#w089)** is Dirichlet’s theorem,
which turns the progression from a sequence into a distribution statement:
every admissible difference carries infinitely many primes.

### The reflection

The arithmetic progression is the case where change is constant, and the only
case whose graph is straight. Replace the addition by multiplication and the
same economy of description produces behaviour that no line can follow.
