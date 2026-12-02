---
id: '010'
slug: infinite-geometric-series
title: Infinite geometric series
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
  latex: 1 + r + r^{2} + \cdot \cdot \cdot = 1/(1-r), |r|<1
  source: 1 + r + r² + ··· = 1/(1-r), |r|<1
  confidence: high
  notes: []
symbols:
  - symbol: r
    meaning: the common ratio of the series, a real number with absolute value less than one
    status: unverified
  - symbol: n
    meaning: the number of terms in the partial sum
    status: unverified
  - symbol: Sₙ
    meaning: the partial sum of the first n terms, that is one plus r up to r to the power n minus one
    status: unverified
  - symbol: S
    meaning: the sum of the infinite series, defined as the limit of the partial sums
    status: unverified
  - symbol: a
    meaning: the first term when the series does not begin at one, used in the significance
    status: unverified
connection: "an endless sum ↔ a finite area"
payoff: "The insight that infinitely many terms reduce to the behaviour of one shrinking monomial"
connections:
  - '009'
  - '049'
  - '022'
sources: []
status: editorial-review
accessibility:
  spoken: One plus r plus r squared and so on, continuing without end, equals one divided by one minus r, provided r lies strictly between minus one and one.
  equations:
    - alt: One minus r, multiplied by the sum of the first n terms, equals one minus r to the power n.
      note: telescoped form used in the derivation
    - alt: Nine tenths plus nine hundredths plus nine thousandths and so on equals nine tenths divided by one minus one tenth, which equals one.
      note: repeating decimal example
  status: auto
editorial:
  imported: false
  word_count: 1140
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
    - the account of Archimedes’ quadrature is a summary and needs checking against a translation before the entry advances
    - the attribution of the limit definition to nineteenth-century analysis now carries basis cauchy1821; the bibliography note on cauchy1821 is marked publisher-unchecked and remains to be confirmed
    - claims c1, c2, c4 and c5 now carry basis cauchy1821 and c3 carries archimedes250bce; Zeno’s dichotomy is recorded as aristotlephysics (added 2026-11-27)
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

Cut a square in half. Keep one piece, cut the other in half, keep one of
those, and continue without ever stopping. The pieces never run out, and their
areas are $1/2$, $1/4$, $1/8$ and so on. The total area is the square you
started with, exactly, with nothing left over and nothing counted twice.

An endless process has produced a finite answer, and the answer is not an
approximation. That is the first surprise. The second is that the same recipe
with a larger ratio gives nonsense, so the finite total depends on a condition
that has nothing to do with how many pieces there are.

### The expression

The displayed identity is an equation with a side condition, not an algebraic
identity. The left-hand side denotes the limit of the partial sums, not a sum
that has been carried out. The right-hand side is an ordinary rational
function of $r$. The claim is that the two agree whenever $|r| < 1$, and the
claim says nothing at all when $|r| \ge 1$.

The condition is the substance. An identity between functions would have to
hold for every value of the variable; this one holds only inside an interval,
and outside that interval the series has no sum at all. Reading the line as a
formula valid for all $r$ is the standard error, and it is worth seeing why
the error is not a technicality.

### The meaning

The series contains a scaled copy of itself. Write the whole thing as $S$, and
the part after the first term is $r$ times $S$ again. So $S = 1 + rS$, and
solving gives $S = 1/(1-r)$. Self-similarity is what makes an infinite object
describable with a finite expression.

The algebra is not the proof, though. The same manipulation applied to
$r = 2$ gives $S = -1$, which is absurd, because the partial sums run
$1, 3, 7, 15, \ldots$ and never approach anything. The equation $S = 1 + rS$
presumes that $S$ exists. Establishing that presumption is the work of the
limit, and it succeeds exactly when the terms shrink fast enough to disappear.

### The symbols

$r$ is the common ratio, a fixed real number with $|r| < 1$; the complex case
is the same with the modulus in place of the absolute value. $n$ counts terms
in a partial sum, and $S_n$ is that finite sum. $S$ is the limit of the $S_n$,
and writing $S$ at all is a claim that the limit exists. The three dots are
shorthand for the passage to the limit, not for a very long addition. The
front-matter table records each symbol.

### The discovery

Zeno’s dichotomy presents the puzzle in its oldest form: crossing a room
requires crossing half of it, then half of the remainder, and so on, which
seems to require infinitely many acts. The series shows that the infinitely
many distances have a finite total. Whether that settles the puzzle about
motion, or only about distances, is a separate question, and Aristotle treated
the two as different.

Archimedes came closest to the modern result without the modern concept. In
the quadrature of the parabola he sums a progression with ratio $1/4$ and
concludes that the parabolic segment is $4/3$ of the inscribed triangle,
arguing by exhaustion: he shows the area can be neither larger nor smaller
than $4/3$, using finite sums and a remainder he bounds. The limit definition
that makes the identity a theorem arrived in the nineteenth century, with the
arithmetic of the real numbers.

### The insight

Multiply the partial sum by $r$ and subtract. Every intermediate power cancels
in pairs, and what survives is the first term minus the last:

$$
(1-r)S_n = 1 - r^n .
$$

The finite identity holds for every $r$ and every $n$. The infinite case then
depends on one question only: what happens to $r^n$ as $n$ grows? For $|r|<1$
that term tends to zero and the sum tends to $1/(1-r)$. For $|r| \ge 1$ it
does not, and the identity has no limiting reading.

That is the mechanism in one sentence: infinitely many terms reduce to the
behaviour of a single monomial, and the whole difficulty of the infinite case
is concentrated in the tail.

### The demonstration

Start from the telescoped form and let $n$ grow. For $r = 1/2$ the partial
sums are $1$, $3/2$, $7/4$, $15/8$ and $31/16$, that is
$2 - 2^{1-n}$, and they approach $2$; the formula gives $1/(1-1/2) = 2$.

The repeating decimal is the same series in disguise. Taking $r = 1/10$ and a
first term of $9/10$,

$$
\frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \cdots
= \frac{9/10}{1-1/10} = 1,
$$

so the notation $0.999\ldots$ denotes the number $1$ and not a number just
below it.

Negative ratios work too, with the partial sums alternating around the limit.
For $r = -1/2$ the sums run $1$, $1/2$, $3/4$, $5/8$ and $11/16$, closing in
on $2/3$ from both sides, and the formula gives $1/(1+1/2) = 2/3$.

The failure outside the interval is equally concrete. At $r = 2$ the partial
sums are $1, 3, 7, 15, 31$, equal to $2^n - 1$, and they increase without
bound. The formula would return $1/(1-2) = -1$. A negative answer for a sum of
positive terms is the clearest possible sign that the condition was doing real
work.

### The significance

Decimal notation rests on this identity. A terminating decimal is a finite
geometric sum, and a recurring decimal is an infinite one, so every recurring
decimal is a rational number; the converse, that every rational has a
recurring expansion, follows from the pigeonhole principle applied to the
remainders in long division.

The same sum normalises a probability distribution. If independent trials
succeed with probability $p$, the chance that the first success comes on trial
$n+1$ is $p(1-p)^n$, and summing over $n$ gives $p/(1-(1-p)) = 1$, as it must.
The comparison test for series is the third consequence: a series converges
when its terms are eventually dominated by those of a convergent geometric
series, which is the ratio test.

### The connections

**[009](#w009)** defines the geometric progression whose partial sums are
summed here; the closed form for $S_n$ is the hinge between the two entries.
**[049](#w049)** defines the limit, and without that definition the left-hand
side of this identity has no meaning. **[022](#w022)** introduces generating
functions, where $1/(1-x)$ is the generating function of the constant
sequence $1, 1, 1, \ldots$; this identity is the first entry in that
dictionary.

### The reflection

The identity is exact, and its exactness rests on a definition rather than on
an infinite act. The series is not added up term by term; the partial sums are
shown to approach a value, and that value is given the name of the sum.
