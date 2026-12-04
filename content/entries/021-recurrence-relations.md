---
id: '021'
slug: recurrence-relations
title: Recurrence relations
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: a_{n} = F(a_{n-1},a_{n-2},\dots)
  source: aₙ = F(aₙ₋₁,aₙ₋₂,…)
  confidence: high
  notes: []
symbols:
  - symbol: a_n
    meaning: the nth term of the sequence
    status: unverified
  - symbol: F
    meaning: the rule that computes the next term from earlier ones
    status: unverified
  - symbol: n
    meaning: the index, a non-negative integer
    status: unverified
  - symbol: k
    meaning: the order of the recurrence, the number of earlier terms the rule reads
    status: unverified
  - symbol: r
    meaning: a root of the characteristic equation of a linear recurrence
    status: unverified
  - symbol: φ, ψ
    meaning: the two roots of r squared equals r plus one, approximately 1.618034 and −0.618034
    status: unverified
  - symbol: T(n)
    meaning: the running time of a recursive algorithm on an input of size n
    status: unverified
connection: "a rule with finite memory ↔ an infinite sequence"
payoff: "The general framework connecting a recurrence's solution space dimension to its number of initial values, the basis of algorithm analysis"
connections:
  - '017'
  - '022'
  - '024'
sources: []
status: editorial-review
accessibility:
  spoken: a sub n equals F of a sub n minus one, a sub n minus two, and so on, where F is the rule and the sequence needs enough starting values to begin.
  equations:
    - alt: a sub n equals phi to the power n minus psi to the power n, all divided by the square root of five.
      note: Binet’s closed form for the Fibonacci numbers
  status: auto
editorial:
  imported: false
  word_count: 1057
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
    - the Liber Abaci and Binet attributions are checked against the recorded works; the Indian prosody attribution awaits a source in the bibliography (now recorded in the bibliography as singh1985)
    - the merge-sort cost model needs a citation to a standard algorithms reference (now recorded in the bibliography as cormen2009)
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

One term of memory suffices for a sequence nobody can list to the end.
Fibonacci’s rabbits are the oldest European example: each month’s pair count is the sum of
the two previous months, and the numbers run $0,1,1,2,3,5,8,13,\ldots$ without repeating.
The rule is finite. The sequence is not.

The interesting part is not that the rule generates the sequence, which is mechanical, but
that the sequence’s global behaviour can often be read off the rule. For Fibonacci, the
ratio of consecutive terms converges to the golden ratio; for a logistic rule, the same
kind of iteration produces chaos. A compact description can have consequences far more
complex than itself.

### The expression

The display is a schema, not a single equation. $F$ is a placeholder for whatever function
of earlier terms the rule specifies, and the ellipsis hides how far back it looks. A
particular recurrence fixes both: the order $k$ is the number of previous terms $F$ reads,
and the ellipsis then stands for $a_{n-k}$.

Two things are needed before it defines anything. The order must be fixed, and $k$ initial
values $a_0,\ldots,a_{k-1}$ must be supplied. Without them the rule is
compatible with infinitely many sequences; with them it determines exactly one, by
induction on $n$.

The rule may be linear or nonlinear, with constant or variable coefficients. The theory is
rich for the linear constant-coefficient case and thin for the rest: linearity is what makes
the solution space a vector space.

### The meaning

The right picture is a state machine. At step $n$ it holds the last $k$ values as a vector,
and the rule maps that vector to the next one by shifting and appending. The sequence is
the list of values printed, and also the orbit of a point under a map on $k$-dimensional
space.

That picture explains why recurrences cover such different behaviour. If the map is
linear, the orbit is a combination of geometric growth and decay, governed by the largest
eigenvalue. If the map is nonlinear, the orbit can be periodic, dense or chaotic, and no
closed form need exist. The logistic map $x_{n+1}=rx_n(1-x_n)$ is a one-line recurrence
whose orbits, for $r=4$, are chaotic.

### The symbols

$a_n$ is the $n$th term, with $n$ a non-negative integer. $F$ computes the next term from
earlier ones; the ellipsis in the display stands for the remaining arguments, however many
the order requires. $k$ is the order, the number of earlier terms used, and
$a_0,\ldots,a_{k-1}$ are the initial conditions. In the linear case $r$ denotes a root of
the characteristic equation, and $\varphi$ and $\psi$ are the two roots for Fibonacci,
approximately $1.618034$ and $-0.618034$. $T(n)$ is the running time of a recursive
algorithm on an input of size $n$.

### The discovery

Fibonacci’s rabbit problem appeared in the Liber Abaci of 1202, and it is the oldest
well-known recurrence in the European tradition. The same numbers had appeared earlier in
Indian prosody, where counting patterns of long and short syllables produces the identical
rule; the priority belongs to neither tradition in any simple sense.

The method for solving linear recurrences developed in the eighteenth century, alongside
the theory of difference equations. The closed form for the Fibonacci numbers is named
after Jacques Binet, who published it in 1843, though the same result and the same method
were known to de Moivre a century earlier. **These attributions were checked against the
recorded works on 2026-11-27**, and the Indian material is now recorded as
singh1985 in the bibliography.

### The insight

Linear recurrences with constant coefficients are powers in disguise. Try $a_n=r^n$ in
$a_n=c_1a_{n-1}+\cdots+c_ka_{n-k}$ and divide by $r^{n-k}$. The result is a polynomial
equation in $r$ of degree $k$, the characteristic equation. Each root supplies one
geometric solution, and because the recurrence is linear, any combination of solutions is
again a solution.

That gives a solution space of dimension $k$ — the same $k$ as the number of initial values
— so the combinations of the $k$ root sequences exhaust every sequence the recurrence can
produce. Initial conditions then fix the coefficients, a linear system with a unique
solution when the roots are distinct. Repeated roots require an extra factor $n$ in the
corresponding term, the one wrinkle in the story.

Shifting the index is a linear operator, and the recurrence is a polynomial in that
operator; factoring the polynomial decomposes the sequence into geometric components.

### The demonstration

For Fibonacci, $a_n=a_{n-1}+a_{n-2}$ with $a_0=0$ and $a_1=1$. Substituting $a_n=r^n$
gives $r^2=r+1$, so $r$ is $\varphi=(1+\sqrt5)/2$ or $\psi=(1-\sqrt5)/2$. The general
solution is $a_n=A\varphi^n+B\psi^n$. The initial conditions give $A+B=0$ and
$A\varphi+B\psi=1$, hence $A=1/\sqrt5$ and $B=-1/\sqrt5$, and

$$
a_n=\frac{\varphi^{n}-\psi^{n}}{\sqrt5}.
$$

At $n=10$ this gives $55.000\ldots$, and direct iteration gives
$0,1,1,2,3,5,8,13,21,34,55$. Since $|\psi|<1$, the second term tends to zero and the ratio
$a_{n+1}/a_n$ tends to $\varphi$.

A non-homogeneous recurrence needs one extra move. Take $a_n=2a_{n-1}+1$ with $a_0=0$. The
fixed point of the map is $-1$, so put $b_n=a_n+1$. Then $b_n=2b_{n-1}$ with $b_0=1$,
which gives $b_n=2^n$ and $a_n=2^n-1$. The first terms are $0,1,3,7,15,31,63$. Shifting to
remove the constant is the recurrence analogue of completing the square.

A repeated root needs the extra factor. For $a_n=2a_{n-1}-a_{n-2}$ with $a_0=0$ and
$a_1=1$, the characteristic equation is $(r-1)^2=0$. Powers of $1$ give only constants, so
the second solution is $n$ times the first: $a_n=A+Bn$, fixed by the initial conditions as
$a_n=n$.

### The significance

Algorithm analysis runs on recurrences. A merge sort that splits a list in half, sorts each
half and merges in linear time obeys $T(n)=2T(n/2)+n$ with $T(1)=1$, whose solution is
$n\log_2 n+n$; at $n=8$ both give $32$. The recurrence is the cost model, and solving it
turns a program into a complexity claim.

Numerical iteration is the other large domain. Newton’s method, gradient descent and
fixed-point iteration are all recurrences, and their convergence questions concern the
orbit of a map. When the map is nonlinear the recurrence may have no closed form, and the
theorems concern stability, periodicity and sensitive dependence.

Recurrences also organise combinatorics. The Catalan numbers satisfy
$C_n=\sum_{i=0}^{n-1}C_iC_{n-1-i}$, a convolution recurrence recording how a structure
splits into a left and a right part. Solving it is a generating-function problem, and the
answer is $C_n=\frac{1}{n+1}\binom{2n}{n}$.

### The connections

**[017](#w017)** solves the characteristic quadratic that this entry’s method produces.
**[022](#w022)** turns a recurrence into an algebraic equation for a power series and reads
the solution off the coefficients, which is often faster than the root method.
**[024](#w024)** is the Catalan recurrence, the standard convolution recurrence whose
solution is not a simple power.

### The reflection

A recurrence is a description, not a solution. It fixes the sequence completely and says
nothing about how the sequence behaves at large $n$; that needs a separate argument: a
closed form, a bound, or an analysis of the map. What is the next term, and what happens in
the limit, are different questions; a rule that answers the first can leave the second open.
