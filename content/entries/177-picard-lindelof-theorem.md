---
id: '177'
slug: picard-lindelof-theorem
title: Picard–Lindelöf theorem
part:
  numeral: XII
  slug: differential-equations
  title: Differential Equations, Nonlinearity & Chaos
discipline: differential equations
themes:
- differential-equations
- dynamics
- chaos
expression:
  kind: math
  latex: '\dot x=f(t,x),\ f\ \text{Lipschitz}\ \Rightarrow\ \exists!\,x(t),\ x(t_0)=x_0'
  source: Lipschitz conditions ⇒ local existence and uniqueness
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: t
    meaning: the independent variable, conventionally time, ranging over an interval about t zero
    status: unverified
  - symbol: y
    meaning: the unknown function of t whose derivative is prescribed
    status: unverified
  - symbol: t₀, y₀
    meaning: the initial time and the initial value, together a single point of the plane
    status: unverified
  - symbol: f(t,y)
    meaning: the right-hand side, a real-valued rule giving the slope at each point
    status: unverified
  - symbol: L
    meaning: the Lipschitz constant, a bound on how fast f changes with y, not on the size of f
    status: unverified
  - symbol: h
    meaning: the half-length of the interval on which the solution is guaranteed to exist
    status: unverified
  - symbol: T
    meaning: the Picard operator that integrates f and adds the initial value, whose fixed points are solutions
    status: unverified
connection: "a bounded slope rule ↔ exactly one trajectory through a point"
payoff: "The checkable condition, bounded slope, under which an equation's future from a point is unique"
connections:
  - '179'
  - '185'
  - '188'
sources: []
status: editorial-review
accessibility:
  spoken: 'If the rule for the slope varies continuously in time and does not change too quickly with the unknown, then one starting point yields exactly one solution, at least for a short while.'
  equations:
    - alt: 'T of y at t equals y zero plus the integral from t zero to t of f of s and y of s, with respect to s.'
      note: the integral form of the initial value problem
    - alt: 'The difference between T of y and T of z is at most L times h times the difference between y and z, in the uniform norm.'
      note: the contraction estimate that makes the fixed point unique
  status: auto
editorial:
  imported: false
  word_count: 1290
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
    - the Cauchy, Lipschitz and Lindelöf attributions are verified against published sources but have no entries in research/references.bib (keys cauchy1835, lipschitz1876, lindelof1894 proposed)
    - claims c2 and c4 rest on modern textbook treatments with no bibliography entry (key coddington1955 proposed)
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

Two curves leave the origin at the same instant and obey the same rule. One
stays at zero for ever. The other stays at zero until that instant, then rises
as $t^{2}/4$. Both satisfy $y'=\sqrt{|y|}$ with $y(0)=0$, and they part
company at once.

A differential equation, on its own, does not hand you one future. Something
must be added before the language of laws can be used honestly: a bound on how
fast the right-hand side may change as the unknown changes. With that bound
the equation delivers exactly one local solution, and for $y'=\sqrt{|y|}$ at
the origin the bound fails.

The exchange is exact enough to be a theorem, and it licenses the phrase
“deterministic law”. Determinism becomes a checkable property of a right-hand
side.

### The expression

What is displayed is a proposition, not an equation. Restated with its
quantifiers: let $f(t,y)$ be defined on an open set containing $(t_0,y_0)$ and
continuous in $t$ there, and suppose a constant $L$ exists with
$|f(t,y_1)-f(t,y_2)|\le L|y_1-y_2|$ wherever both points lie in that set. Then
$y'=f(t,y)$, $y(t_0)=y_0$ has a solution on some interval $|t-t_0|\le h$, and
only one.

The hypotheses do different jobs. Continuity secures existence; the Lipschitz
condition secures uniqueness. Neither is necessary: continuity alone still
gives existence, by Peano’s theorem.

The word “local” is load-bearing too. The theorem promises an interval, not a
lifetime, and $h$ depends on $L$ and on the region. Solutions of $y'=y^{2}$
from $y(0)=1$ reach infinity at $t=1$, so nothing stronger could have been
claimed.

### The meaning

Read $f$ as a field of slopes. At each point it prescribes the direction a
solution must take, and a solution is a curve everywhere tangent to the field.
Existence says such a curve can be threaded from any starting point, at least
nearby; uniqueness says the threading is forced.

The Lipschitz condition constrains the field’s sideways behaviour, not its
size. The rule $f=1000y$ has $L=1000$ and behaves perfectly well. What the
condition forbids is a cliff, a place where a tiny change in $y$ produces a
large change in slope. At a cliff two curves can arrive together and leave in
different directions, which is the failure the theorem excludes.

### The symbols

$t$ is the independent variable, carrying the presumption of time; $y$ is the
unknown function of $t$; $t_0$ and $y_0$ are the initial data, a single point
of the plane. $f$ is the rule, a real-valued function of two variables. $L$ is
the Lipschitz constant, a bound on the difference quotient in $y$ and never on
the size of $f$.

$h$ is the half-length of the interval, not fixed in advance and not
necessarily large. $T$ is the operator whose fixed points are the solutions,
and $\|y-z\|$ is the supremum of $|y-z|$ over the interval. The prime is
Newton’s notation for the derivative in $t$.

### The discovery

Attribution here is a relay rather than an event. Cauchy’s lectures of the
1820s contain an existence argument of this kind; Lipschitz, in the 1870s,
isolated the condition carrying his name; Picard’s successive approximations
in the 1890s supplied the proof shape textbooks still use, with Lindelöf
sharpening it within a few years; Banach’s contraction principle of 1922 gave
the abstract statement from which the argument now follows in three lines.

Those dates need primary-source checks; the entry records the gap. What is not
in doubt is that nobody announced this theorem. It was assembled, which is why
some textbooks call it the Cauchy–Lipschitz theorem and drop Picard and
Lindelöf entirely.

### The insight

The mechanism is a change of unknown. A continuous $y$ solves the initial
value problem exactly when it satisfies the integral equation

$$
Ty(t)=y_0+\int_{t_0}^{t}f\bigl(s,y(s)\bigr)\,ds.
$$

This is the fundamental theorem of calculus read backwards: differentiating
returns $f$, evaluating at $t_0$ returns $y_0$. Solutions are fixed points of
$T$.

Compare two functions. For $t$ within $h$ of $t_0$,

$$
|Ty(t)-Tz(t)|\le\int_{t_0}^{t}\bigl|f(s,y(s))-f(s,z(s))\bigr|\,ds
\le L\,h\,\|y-z\|.
$$

If $h<1/L$ the map shrinks uniform distances by a factor below one. Continuous
functions on a closed interval form a complete metric space under the supremum
norm, so Banach’s principle gives exactly one fixed point. Existence and
uniqueness arrive together, and the proof says how to find it: iterate.

The idea is that integration smooths. A difference between two functions
becomes an accumulated difference, capped by the interval’s length times the
Lipschitz constant. Shorten the interval and the cap falls below one.

### The demonstration

Take $y'=y$ with $y(0)=1$ on $[0,1/2]$. Here $L=1$, so $Lh=1/2$ and the
estimate above is a genuine contraction. Starting from the constant $1$, the
iterates are the Taylor partial sums $y_n(t)=1+t+t^{2}/2+\cdots+t^{n}/n!$.

At $t=1/2$ the sequence runs $1$, $1.5$, $1.625$, $1.645833$, $1.6484375$,
against $e^{1/2}=1.6487213$. After four steps the error is $2.8\times10^{-4}$,
while the bound promises only $(1/2)^{4}=0.0625$. The bound is a proof device,
loose by two orders of magnitude and still sufficient.

The interval was chosen by the inequality, not by the solution. On $[0,1]$ the
same estimate gives $Lh=1$ and proves nothing, although the solution exists
there. A local theorem is allowed to be pessimistic.

The other half of the hypothesis fails visibly. For $f(y)=\sqrt{|y|}$ at the
origin the difference quotient is $1/\sqrt{h}$, which is $10$ at $h=10^{-2}$,
$100$ at $10^{-4}$ and $1000$ at $10^{-6}$; no finite $L$ bounds it. And
indeed $y=0$ and $y=t^{2}/4$ both satisfy $y'=\sqrt{|y|}$ from $y(0)=0$, since
the derivative of $t^{2}/4$ is $t/2$ and $\sqrt{t^{2}/4}=t/2$ for $t\ge0$, the
two branches joined at the origin. One cliff, and the future is no longer
unique.

### The significance

Numerical practice rests on this. A Runge–Kutta step produces one number from
one state; without uniqueness there is no reason to think it approximates
anything in particular, and one-step convergence analyses are stated relative
to a Lipschitz constant.

The same hypothesis underwrites the word “deterministic” in mechanics. Where
it fails, the interesting physics lives: characteristics of the inviscid
Burgers equation cross and the classical solution ceases to exist, and impact
or Coulomb friction admits several continuations from a single state.

### The connections

**[179](#w179)** is the boundary-value counterpart, An initial value problem
has one solution under a Lipschitz hypothesis, while a boundary value problem
can have none or infinitely many depending on whether a parameter is an
eigenvalue.

**[185](#w185)** is the system whose local theory is classical and whose
global theory is open: smooth Navier–Stokes solutions exist and are unique for
a short time by a fixed-point argument of exactly this kind.

**[188](#w188)** has polynomial right-hand sides, hence Lipschitz on every
bounded region, so each initial condition determines one Lorenz trajectory.
Its unpredictability is not a failure of uniqueness but exponential separation
of distinct trajectories.

### The reflection

Existence is cheap and uniqueness is bought. Continuity alone already gives a
curve through every point of the slope field; the extra hypothesis buys the
right to speak of one curve, and the quotation is legitimate only when someone
has checked the right-hand side.
