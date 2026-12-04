---
id: 049
slug: the-limit
title: The limit
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: \lim _{x\to a} f(x)=L
  source: lim_{x→a} f(x)=L
  confidence: high
  notes: []
symbols:
- symbol: f
  meaning: the real-valued function of a real variable whose behaviour near a is being described
  status: unverified
- symbol: x
  meaning: the moving argument, restricted to a punctured neighbourhood of a
  status: unverified
- symbol: a
  meaning: the point the argument approaches, at which the function need not be defined
  status: unverified
- symbol: L
  meaning: the proposed limit, a real number
  status: unverified
- symbol: ε
  meaning: the positive tolerance allowed on the output, named first in the definition
  status: unverified
- symbol: δ
  meaning: the positive distance from a within which the tolerance on the output must hold
  status: unverified
- symbol: '|x − a|'
  meaning: the absolute distance between x and a on the real line
  status: unverified
connection: "the values a function takes near a point ↔ the single number they are pinned to"
payoff: "The quantifier-order discipline that makes continuity, derivative and integral definable, and separates uniform from pointwise"
connections:
- '050'
- '055'
- '059'
sources: []
status: editorial-review
accessibility:
  spoken: The limit of f of x as x tends to a equals L when every positive tolerance on the output can be met by keeping x within some positive distance of a, without ever requiring x to equal a.
  equations:
  - alt: For every positive epsilon there is a positive delta such that every x whose distance from a is positive and less than delta satisfies the condition that the distance from f of x to L is less than epsilon.
    note: the epsilon-delta definition unpacked
  - alt: The distance from three x plus one to seven equals the distance from three x to six, which is three times the distance from x to two, and that is less than three delta, which equals epsilon.
    note: the algebra of the worked example
  equations:
    - alt: "For every epsilon greater than zero there exists delta greater than zero such that whenever zero is less than the absolute value of x minus a, and that is less than delta, the absolute value of f of x minus L is less than epsilon."
    - alt: "The worked estimate: the absolute value of three x plus one minus seven equals three times the absolute value of x minus two, which is less than three delta, set equal to epsilon."
  status: auto
editorial:
  imported: false
  word_count: 1218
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
  - the Weierstrass attribution is verified against secondary accounts, but the bib needs dugac1973 and heine1872 keys before the record can cite the lectures and the first printed form
  - the claim that Bolzano's 1817 pamphlet went unread needs a source
  - the numerical illustration uses a linear function, so a second example with a non-constant delta would strengthen the demonstration
  - the metric-space generalisation (claim c4) and the sequential criterion (claim c3) still lack bibliography keys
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

Set $x=1$ in $(x^{2}-1)/(x-1)$ and the expression jams: the numerator and
the denominator vanish together. Approach 1 without arriving and the
difficulty dissolves. At $x=1.001$ the quotient is $2.001$; at $x=0.999$ it
is $1.999$. The function has no value at the one point where its behaviour
is most predictable. The pattern was computable in 1700. Saying what it meant
took another century. The limit is the sentence that says it.

### The expression

The expression is a definition wearing the clothes of an equation. It
asserts both that $f$ has a limit at $a$ and that the limit is $L$; a
function can fail either half, and then the displayed equality is false
rather than undefined. Unpacked into inequalities, it reads:

$$
\forall \varepsilon>0\ \exists \delta>0:\ 0<|x-a|<\delta
\ \Longrightarrow\ |f(x)-L|<\varepsilon .
$$

Three conditions are built into that line. The function must be defined on
both sides of $a$, since the quantifier ranges over points near $a$. The
inequality $0<|x-a|$ removes $a$ itself, so $f(a)$ plays no part. And one
$\delta$ must serve every $x$ in its interval.

### The meaning

Read the definition as a game. An opponent names a tolerance
$\varepsilon$. You answer with a distance $\delta$, and you lose if some
point within $\delta$ of $a$, other than $a$ itself, lands further than
$\varepsilon$ from $L$. A limit is a strategy that wins every round.

Two consequences follow. The limit is local: it is decided in an arbitrarily
small neighbourhood, so a function may be altered at $a$ without moving its
limit. And it is unique. If $L$ and $M$ both satisfy the definition, take
$\varepsilon$ below half their separation; no value of $f(x)$ can lie within
$\varepsilon$ of both. Uniqueness is a theorem about the definition, not a
clause inside it.

### The symbols

$f$ is a real-valued function of a real variable, defined at least on a
punctured neighbourhood of $a$. $x$ is the moving argument, $a$ the point
approached, $L$ the proposed limit. $\varepsilon$ is the tolerance on the
output and $\delta$ the tolerance on the input; both are positive real
numbers, and neither is an infinitesimal. $|x-a|$ is distance on the real
line, and $0<|x-a|$ is what makes the neighbourhood punctured. The
front-matter table records the same symbols for the catalogue.

### The discovery

The definition arrives late. Berkeley’s pamphlet The Analyst of 1734 mocked
the calculus for reasoning with quantities that vanish and are nevertheless
divided by one another, calling them the ghosts of departed quantities, and
the objection stood for a century. Bolzano set out an inequality argument in
1817 that anticipates the modern definition, and it went unread. Cauchy’s
Cours d’analyse of 1821 placed limits at the base of the subject.
Weierstrass, lecturing in Berlin in the 1860s, is usually credited with the
definition in the form above; it reached print through his students rather
than through a treatise of his own. The priority claims need checking
against the sources, although the sequence is not in doubt.

### The insight

Everything rests on the order of the quantifiers. With $\varepsilon$ first,
the response $\delta$ may depend on it, and one $\delta$ covers every point
in its interval. Put $\delta$ first and the sentence becomes far
stronger than intended: a single neighbourhood would have to meet every
tolerance at once, which forces $f(x)=L$ throughout it. The order is the
content.

Uniform continuity is the version in which $\delta$ may depend on
$\varepsilon$ but not on the point. Continuity at every point of an interval
lets $\delta$ shrink as the point moves; uniform continuity forbids it, and
the distinction is invisible in a picture and obvious in the notation.

The second idea is that the definition turns a statement about infinitely
many points into an algebraic obligation. Exhibit $\delta$ as a function of
$\varepsilon$ and the inequality can be checked by arithmetic. That is why a
proof of a limit is usually a short calculation.

### The demonstration

Claim: $\lim_{x\to 2}(3x+1)=7$. Let $\varepsilon>0$ and take
$\delta=\varepsilon/3$. If $0<|x-2|<\delta$, then

$$
|(3x+1)-7|=|3x-6|=3|x-2|<3\delta=\varepsilon,
$$

which is the definition. The choice of $\delta$ is found by solving
$3\delta=\varepsilon$; nothing in the proof refers to a picture.

Numbers make the tolerance concrete. With $\varepsilon=0.03$ the rule gives
$\delta=0.01$. At $x=2.009$ the function takes the value $7.027$, an error
of $0.027$, inside the tolerance. At $x=2.011$ the value is $7.033$, an
error of $0.033$; that point lies outside the interval, where the definition
makes no demand.

A function without a limit shows what the definition can refuse. Let $H(x)=0$
for $x<0$ and $H(x)=1$ for $x\ge 0$. The sequence $x_n=1/n$ has $H(x_n)=1$
throughout; the sequence $x_n=-1/n$ has $H(x_n)=0$ throughout. By the
sequential criterion — a theorem equivalent to the definition over the real
line — a function with limit $L$ at 0 would return values tending to $L$
along every sequence tending to 0. Two sequences, two limits, so no $L$
satisfies the definition.

The same squeeze proves limits that exist. For $f(x)=x\sin(1/x)$, the sine
factor never exceeds 1 in absolute value, so $|f(x)|\le |x|$ and
$\delta=\varepsilon$ proves the limit is 0.

### The significance

Once tending had a definition, everything built on it could be defined. A
function is continuous at $a$ when $\lim_{x\to a}f(x)=f(a)$; its derivative
is the limit of a difference quotient; a definite integral is the limit of
sums as a partition is refined. Those three sentences organise the rest of
this part, and none could be written before the definition existed.

The definition travels because it mentions only a distance. Fréchet’s metric
spaces, from 1906, are the general form of that: the same $\varepsilon$ and
$\delta$ with $|x-a|$ replaced by a distance function. A reader who learns
the definition for the line has learned it for the plane and for spaces of
functions.

It changed what counted as evidence as well. Weierstrass presented a
continuous function with no derivative anywhere to the Berlin Academy in
1872, and the drawing of an unbroken curve stopped being an argument.

### The connections

**[050](#w050)** defines the derivative as the limit of a difference
quotient, which is this definition with the function replaced by a ratio
depending on a step. **[055](#w055)** produces a sequence of approximations
to a root, and the claim that the method converges is a limit claim in
exactly this sense. **[059](#w059)** constructs the Riemann integral as a
limit of sums over partitions, where the tolerance is applied to a mesh
width instead of to a distance from a point.

### The reflection

A definition that ignores the value at $a$ looks like an evasion. It is the
reverse. The value at a point is one fact, while the limit is a statement
about every neighbourhood of that point at once, and only the second can
survive a change in the function at the point. The limit is what remains
when the point is taken away.
