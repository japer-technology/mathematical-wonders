---
id: '088'
slug: continued-fractions
title: Continued fractions
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: math
  latex: x=a_{0}+1/(a_{1}+1/(a_{2}+\dots))
  source: x=a₀+1/(a₁+1/(a₂+…))
  confidence: high
  notes: []
symbols:
  - symbol: x
    meaning: the real number being expanded
    status: unverified
  - symbol: a₀
    meaning: the integer part of x, which may be negative
    status: unverified
  - symbol: a_n
    meaning: the nth partial quotient, a positive integer for every n at least one
    status: unverified
  - symbol: p_n/q_n
    meaning: the nth convergent, a fraction in lowest terms whose value is the expansion truncated after a_n
    status: unverified
  - symbol: q_n
    meaning: the denominator of the nth convergent, which grows at least as fast as the Fibonacci numbers
    status: unverified
  - symbol: r_n
    meaning: the tail of the expansion from the nth step onward, a number greater than one
    status: unverified
  - symbol: D
    meaning: a positive integer that is not a perfect square, whose continued fraction supplies the solutions of Pell’s equation
    status: unverified
connection: "an irrational number ↔ its best rational approximations"
connections:
  - '087'
  - '007'
  - '015'
sources: []
status: draft
accessibility:
  spoken: x equals a nought plus one divided by the quantity a one plus one divided by the quantity a two, and so on, where a nought is a whole number and every later a is a positive whole number.
  equations:
    - alt: Forty-three equals two times nineteen plus five, nineteen equals three times five plus four, five equals one times four plus one, and four equals four times one plus zero.
      note: the Euclidean algorithm on forty-three and nineteen
    - alt: Two plus one divided by the quantity three plus one divided by the quantity one plus one quarter equals forty-three nineteenths.
      note: the continued fraction of forty-three nineteenths
    - alt: The distance from the square root of two to seventeen twelfths is about zero point zero zero two four five three, which is less than one divided by twelve times twenty-nine, about zero point zero zero two eight seven four.
      note: the error bound for a convergent of the square root of two
  status: auto
editorial:
  imported: false
  word_count: 1040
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
    - the claims about sixteenth-century root extraction and Huygens’s gear train rest on secondary sources not yet recorded in research/references.bib
    - the attribution of the periodicity theorem to Lagrange needs checking against the original memoir
    - the numerical values for the convergents of π and of √2 should be recomputed independently of the script used here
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

Divide 355 by 113 and the result is 3.14159292, which differs from $\pi$ by less
than three parts in ten million. No fraction with a smaller denominator comes
close. The fraction is not a lucky guess: it is a convergent of a representation
of $\pi$ as a nested chain of reciprocals, and every truncation of that chain is
the best rational approximation available at its denominator. A decimal expansion
offers nothing comparable. Cutting $\pi$ after six digits gives 3.14159, a
fraction with denominator 100000 that is ten times worse than 355/113.

### The expression

The displayed form is a continued fraction: a representation, not an equation to
be solved for $x$. The entry $a_0$ is an integer, possibly negative, and
$a_1,a_2,\dots$ are positive integers. The shorthand $[a_0;a_1,a_2,\dots]$ stands
for the nested expression. If the list stops, the value is rational; if it
continues forever, the value is irrational, provided the entries obey the
regularity condition. Every real number has exactly one regular expansion once
the last entry of a finite one is required to exceed $1$.

Convergence is not automatic for arbitrary entries, but positive integers force
it: the denominators grow at least as fast as the Fibonacci numbers, so the
truncations form a Cauchy sequence and have a limit.

### The meaning

The continued fraction is the Euclidean algorithm applied to a real number rather
than to a pair of integers. Each step asks how many whole copies of the current
remainder fit into the previous quantity, records that count, and inverts what is
left. For a rational number the process stops exactly when the Euclidean
algorithm stops. The convergents approach the value from alternating sides, and
each is closer than any fraction with a smaller denominator.

There is a second reading, and it is the one that makes the subject useful. A
convergent $p/q$ is not merely a good approximation; it is the best one possible
at its size. The expansion therefore encodes the arithmetic of approximation,
not just the magnitude of a number.

### The symbols

$x$ is the real number being expanded. $a_0$ is its integer part, and $a_n$ for
$n\ge1$ is a partial quotient, always a positive integer. The bracket notation
$[a_0;a_1,\dots]$ abbreviates the nested form, with semicolons after the integer
part and commas thereafter. $p_n/q_n$ is the $n$th convergent in lowest terms,
and $q_n$ is its denominator. The tail $r_n=[a_n;a_{n+1},\dots]$ is the part of
the expansion from the $n$th step onward, and it is the quantity that controls
the error of the convergent.

### The discovery

Continued fractions were used long before they were theorised. Sixteenth-century
algebraists applied them to extract square roots, and Huygens chose the tooth
counts of a mechanical planetarium from convergent ratios, since a small gear
error accumulates over many turns. Euler and Lagrange supplied the modern theory,
and Lagrange proved that the eventually periodic expansions are exactly the
quadratic irrationals. The bracket notation is later than the mathematics it
records. The early practical history is thinly documented and needs checking
before publication.

### The insight

Two facts carry the subject. The first is the recurrence
$p_n=a_np_{n-1}+p_{n-2}$ and $q_n=a_nq_{n-1}+q_{n-2}$, which makes the
denominators increase at least as fast as the Fibonacci numbers. The second is
the error formula. Writing the tail as $r$, the value is
$x=(p_nr+p_{n-1})/(q_nr+q_{n-1})$, and since $r>1$ the distance from $x$ to
$p_n/q_n$ is less than $1/(q_nq_{n+1})$.

That inequality is what makes the convergents optimal. No fraction with
denominator below $q_{n+1}$ is closer to $x$ than $p_n/q_n$; a better
approximation has to wait for a later convergent, with a larger denominator. The
greedy choice of each entry is forced for the same reason: taking a smaller
integer would leave a remainder larger than $1$, and the next inversion would
break the pattern.

### The demonstration

Run the Euclidean algorithm on $43$ and $19$:

$$
43=2\cdot19+5,\quad 19=3\cdot5+4,\quad 5=1\cdot4+1,\quad 4=4\cdot1+0.
$$

The quotients are $2,3,1,4$, so $43/19=[2;3,1,4]$, and the nested form is

$$
2+\frac{1}{3+\frac{1}{1+\frac{1}{4}}}=\frac{43}{19}.
$$

The convergents follow from the recurrence. The numerators are
$2,\,7,\,9,\,43$ and the denominators $1,\,3,\,4,\,19$, each obtained from the
two before it: $9=1\cdot7+2$ and $43=4\cdot9+7$. The values $2$, $7/3$ and $9/4$
approach $43/19$ alternately from below and above.

For $\sqrt2$ the expansion never stops: $\sqrt2=[1;2,2,2,\dots]$. The convergents
are $1/1$, $3/2$, $7/5$, $17/12$, $41/29$, and they solve Pell’s equation with
alternating signs, since $17^2-2\cdot12^2=1$ while $41^2-2\cdot29^2=-1$. The
error bound is sharp enough to be useful:

$$
\left|\sqrt2-\frac{17}{12}\right|=0.0024531\ldots<\frac{1}{12\cdot29}=0.0028736\ldots
$$

For $\pi$ the expansion begins $[3;7,15,1,292,\dots]$, and its convergents are
$3$, $22/7$, $333/106$, $355/113$. The last has error $2.6676\times10^{-7}$,
against the bound $1/(113\cdot33102)=2.6734\times10^{-7}$. The bound is nearly
attained, which is what a large following partial quotient produces. The error of
$22/7$ is $0.00126$, while that of $355/113$ is about $4700$ times smaller for
sixteen times the denominator; the gain comes from the $292$ that follows.

### The significance

The expansion solves a Diophantine problem: the convergents of $\sqrt D$ give the
solutions of Pell’s equation, with the parity of the period deciding whether
$p^2-Dq^2$ is $1$ or $-1$. It also settles irrationality. Euler’s expansion
$e=[2;1,2,1,1,4,1,1,6,\dots]$ never terminates, so $e$ is irrational, and Lambert
used a continued fraction for the tangent to prove that $\pi$ is irrational in
1761.

Approximation theory begins here too. Hurwitz’s theorem says every irrational
number has infinitely many fractions $p/q$ with $|x-p/q|<1/(\sqrt5\,q^2)$, and
the golden ratio $[1;1,1,\dots]$ is the case where the constant cannot be
improved. The classification is exact: finite expansions are the rationals,
eventually periodic ones are the quadratic irrationals, and everything else is
neither.

### The connections

**[087](#w087)** is solved by this expansion: the period of the continued
fraction of $\sqrt D$ produces the fundamental solution of Pell’s equation.
**[007](#w007)** proves that $\sqrt2$ is irrational, which is why its expansion
can never terminate. **[015](#w015)** is the golden ratio, whose expansion of
nothing but ones makes it the slowest-converging irrational and the extremal case
in Hurwitz’s theorem.

### The reflection

The expansion records how a number is built by division, not how large it is.
That is why it settles questions a decimal cannot touch: whether a number is
rational, whether it is quadratic, and how well it can be approximated. The
Euclidean algorithm, run until it stops or fails to stop, is the whole theory in
one procedure.
