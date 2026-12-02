---
id: '009'
slug: geometric-progressions
title: Geometric progressions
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
  latex: a_{n} = a_{1}r^{n-1}
  source: aₙ = a₁r^{n-1}
  confidence: high
  notes: []
symbols:
  - symbol: aₙ
    meaning: the term at position n in the progression
    status: unverified
  - symbol: a₁
    meaning: the first term, the value at position one
    status: unverified
  - symbol: r
    meaning: the common ratio, the fixed multiplier applied at every step, taken nonzero
    status: unverified
  - symbol: n
    meaning: a positive integer marking position in the sequence
    status: unverified
  - symbol: Sₙ
    meaning: the sum of the first n terms, used in the demonstration
    status: unverified
  - symbol: φ
    meaning: the golden ratio, the positive root of r squared equals r plus one, used in the connections
    status: unverified
connection: "a fixed ratio ↔ growth that compounds on itself"
payoff: "The logarithm view of geometric growth, which explains doubling times, half-lives and binary search in one move"
connections:
  - '010'
  - '014'
  - '015'
sources: []
status: editorial-review
accessibility:
  spoken: a sub n equals a sub 1 multiplied by r to the power n minus one, the term at position n of a sequence in which each term is the previous term times the same ratio.
  equations:
    - alt: The sum of the first n terms equals a sub 1 times the fraction one minus r to the power n, all divided by one minus r; for a sub 1 equal to two and r equal to three, the sum of four terms is eighty.
      note: sum formula applied to the worked example
  status: auto
editorial:
  imported: false
  word_count: 1035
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
    - Napier's Descriptio (Edinburgh, 1614) was checked against library catalogues, and Malthus's Essay (London, 1798) was checked against the 1798 text; the geometric-versus-arithmetic contrast is verified from the first chapter of the Essay
    - the pre-history of compounding in commercial arithmetic is summarised without a source and still awaits one
    - the worked numbers were recomputed; 2 plus 6 plus 18 plus 54 equals 80, 1000 times 1.05 to the thirtieth is 4321.94, the doubling times are 14.2 and 7.3 years, and 2 to the n overtakes n squared from n equal to 5 and n cubed from n equal to 10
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

At 5 per cent a year, an investment doubles in about fourteen years. At 10 per
cent, in about seven. Doubling the rate very nearly halves the waiting time,
and the “very nearly” is the tell: the doubling time is governed by the
logarithm of the rate, not by the rate itself.

What makes the rule worth its own entry is not the arithmetic of interest. It
is that a fixed ratio generates a sequence no straight line can track for
long. Two sequences can agree at the start and separate without bound, purely
because one adds a constant and the other multiplies by one.

### The expression

$a_n = a_1r^{n-1}$ is a closed form: an explicit rule for the term at
position $n$, given the first term and a fixed ratio. Equivalently, the ratio
of consecutive terms is constant, $a_{n+1}/a_n = r$ for every $n$.

Three cases have to be separated. If $r = 1$, every term equals $a_1$ and the
sequence is constant, which is an arithmetic progression with difference zero.
If $r$ is negative, the signs alternate while the magnitudes obey the same
rule. If $r = 0$, every term after the first vanishes, which is why the
definition assumes $r \neq 0$. The exponent $n-1$ counts steps, so the first
term is the one at $n = 1$.

### The meaning

Repeated multiplication is what addition of exponents looks like in ordinary
numbers. Taking logarithms turns the closed form into an arithmetic
progression: $\log a_n = \log a_1 + (n-1)\log r$. A geometric progression is
an arithmetic progression in another coordinate, and the logarithm is the
change of coordinate.

That dictionary explains the slide rule, and it explains why exponential
growth is linear growth in the exponent. It also explains the name: each term
is the geometric mean of its neighbours, since $a_n^2 = a_{n-1}a_{n+1}$,
exactly as each term of an arithmetic progression is their arithmetic mean.

### The symbols

$a_1$ is the first term and $r$ the common ratio, taken nonzero in the standard
definition. The index $n$ is a positive integer marking position, and $a_n$ is
the term there. In the demonstration $S_n$ is the sum of the first $n$ terms.
The logarithm written $\log$ may be taken to any fixed base, since only its
additive property is used. The front-matter table records each symbol.

### The discovery

Fixed-ratio calculation belongs to commercial arithmetic before it belongs to
mathematics: merchants compounding interest needed the rule long before anyone
wrote it as a formula, and the details of that transmission need source work
this entry has not done. What is documented is the later step. Napier’s
logarithms, published in 1614, were designed to convert multiplication into
addition, which is precisely the conversion of a geometric progression into an
arithmetic one.

The idea then migrated. Malthus used the contrast between geometric and
arithmetic increase in his Essay on Population of 1798 to argue that
population tends to outrun subsistence, and the force of the argument came
from the structure described here rather than from any measurement.

### The insight

The ratio survives truncation. Drop the first term and what remains is the
same progression scaled by $r$; drop $k$ terms and it is scaled by $r^k$. That
self-similarity is why two numbers describe the whole sequence, and why the
sum formula collapses to a short expression.

Underneath sits the conversion of multiplication into addition. Applying the
rule $n$ times is multiplication by $r^n$; in the exponent it is the addition
of $\log r$, taken $n$ times. Growth that compounds is therefore linear growth
in a logarithmic coordinate. That is what made tables of logarithms useful, and
it is why a quantity plotted on a logarithmic axis reveals a geometric
progression as a straight line.

### The demonstration

Begin with the progression $2, 6, 18, 54$, whose ratio is 3. Its sum is $80$,
and the formula reproduces that number:

$$
S_n = a_1\frac{1-r^n}{1-r} = 2 \times \frac{1-81}{1-3} = 80.
$$

The derivation is a telescoping: multiply $S_n$ by $r$, subtract the result
from $S_n$, and every intermediate power cancels, leaving $a_1 - a_1r^n$.

Compounding is where the rule meets money. At 5 per cent a year, £1,000 grows
to £4,321.94 after thirty years, since $1000 \times 1.05^{30} = 4321.94$, and
the doubling time is $\log 2/\log 1.05 \approx 14.2$ years. At 10 per cent
the doubling time is about 7.3 years.

Growth also outruns any fixed power. $2^4 = 16 = 4^2$, but $2^5 = 32 > 25$,
and from $n = 5$ onward $2^n > n^2$. Against cubes, $2^9 = 512 < 729$ while
$2^{10} = 1024 > 1000$, and from $n = 10$ onward $2^n > n^3$. The pattern
continues for every fixed exponent: a geometric progression with $r > 1$
eventually overtakes any polynomial. That is the precise sense in which
compounding beats linear increase.

### The significance

Radioactive decay is the same rule with $r$ between 0 and 1: a half-life is
the time for one halving, and after $n$ half-lives the amount is $2^{-n}$ of
the original. Binary search runs the rule backwards: halving the remaining
interval at each step means the number of steps grows like the logarithm of
the list length. Positional notation is a geometric progression of place
values, so a decimal numeral is a sum of terms $d_k10^k$, which is why shifting
the digits one place multiplies the value by ten.

### The connections

**[010](#w010)** takes the next step: the partial sums of a geometric
progression are the series whose limit that entry computes, and the limit
exists only when $|r| < 1$. **[014](#w014)** explains the Fibonacci
recurrence, which is solved by trying $a_n = r^n$ and finding that $r^2 = r+1$.
**[015](#w015)** is the golden ratio, the positive root of that equation, so
the progression with ratio $\phi$ is the one whose every term is the sum of
the previous two, and ratios of consecutive Fibonacci numbers approach it.

### The reflection

A geometric progression is not a different arithmetic from an arithmetic
progression. It is what the same repeated step looks like when the step is
multiplication, and the logarithm is the dictionary between the two languages.
