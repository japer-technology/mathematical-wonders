---
id: '061'
slug: dominated-convergence-theorem
title: Dominated convergence theorem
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
  kind: mixed
  latex: f_{n}\to f \text{ a.e.},\quad |f_{n}|\le g,\quad \int g<\infty \quad\Rightarrow\quad \int |f_{n}-f|\to 0
  source: fₙ→f and |fₙ|≤g integrable ⇒ ∫fₙ→∫f
  confidence: high
  notes:
    - the canonical conclusion has been completed editorially to the theorem's stronger L-one form; the source string is unchanged
symbols:
  - symbol: f_n
    meaning: the nth function of a sequence of measurable functions on a measure space
    status: unverified
  - symbol: f
    meaning: the pointwise limit of the sequence, defined almost everywhere
    status: unverified
  - symbol: g
    meaning: a fixed non-negative integrable function that bounds every f_n in absolute value
    status: unverified
  - symbol: '∫'
    meaning: the Lebesgue integral over the whole measure space, taken with respect to the measure
    status: unverified
  - symbol: n
    meaning: the index of the sequence, running through the positive integers
    status: unverified
  - symbol: '|fₙ−f|'
    meaning: the absolute difference between the nth function and the limit; its integral tending to zero is the theorem's conclusion
    status: unverified
connection: "a pointwise limit of functions ↔ the limit of their integrals"
payoff: "The licence to exchange limit and integral whenever one dominating integrable function bounds every term"
connections:
  - '060'
  - '059'
  - '152'
sources:
  - lebesgue1902
  - fatou1906
status: editorial-review
accessibility:
  spoken: If a sequence of measurable functions converges to a limit almost everywhere and every term is bounded in size by one fixed integrable function, then the integral of the absolute difference between the terms and the limit tends to zero.
  equations:
    - alt: The integral of twice g is at most the limit inferior, as n tends to infinity, of the integral of twice g minus the absolute difference between f sub n and f, and that equals the integral of twice g minus the limit superior of the integral of the absolute difference.
      note: the Fatou argument that proves the theorem
    - alt: The limit as n tends to infinity of the integral from zero to one of one plus x over n, all to the power n, times e to the power minus two x, equals the integral from zero to one of e to the power minus x, which equals one minus one over e.
      note: the worked example
  status: auto
editorial:
  imported: false
  word_count: 1266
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
    - the page and volume details of lebesgue1902 and fatou1906 are still marked unchecked in references.bib (Fatou 1906 is Acta Mathematica, volume 30, pages 335 to 400)
    - the Fatou argument in the body was checked line by line in the verification wave; an author-level mathematical review is still not recorded
    - the claim that uniform integrability is the standard martingale hypothesis needs a probability source (recorded as williams1991 in the bibliography)
    - the first textbook form of the theorem, and the date at which it acquired its present name, remain unchecked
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

An integral is a limit of sums, and a limit is a process, so the order in
which the two are taken matters. On the unit interval, let $f_n$ be a spike of
height $n$ and width $1/n$ at the left end. Each spike encloses area exactly
$1$, so the integrals form the constant sequence; at every fixed point $x>0$
the spike has passed by the time $n$ exceeds $1/x$, so the functions converge
pointwise to zero. The area has not vanished: it has escaped upward into a
narrowing column. The dominated convergence theorem names the condition that
forbids this escape, and so licenses the exchange of limit and integral that
analysis performs constantly.

### The expression

The displayed line is a theorem compressed into an implication. Read from left
to right it says: if a sequence of measurable functions converges pointwise to
a limit function, and if every term sits underneath one fixed integrable
function in absolute value, then the integrals of the terms converge to the
integral of the limit.

The setting is a measure space; the convergence may fail on a set of measure
zero, and the integrals are Lebesgue integrals. The dominating function
$g$ must be integrable and must not depend on $n$: it is one budget for the
whole sequence. The conclusion is stronger than the display suggests, since the
argument proves $\int|f_n-f|\to 0$, and convergence of the signed integrals then
follows from $|\int f_n-\int f|\le\int|f_n-f|$.

### The meaning

A limit of functions can fail in two ways. Mass can pile up at a point, as in
the spike, or it can slide off to infinity, as with a unit bump travelling
along the line. Domination closes both doors at once. If every $f_n$ is trapped
below one integrable $g$, no term can be tall on a set of appreciable size, and
none can carry its area to a region where the limit function is not.

What survives is a statement about size rather than shape. The theorem does not
say the graphs come to look alike; it says the integrals cannot tell them apart
in the limit. Applications usually want the integral, and can check pointwise
behaviour.

### The symbols

$f_n$ and $f$ are measurable functions on a measure space, real- or
complex-valued, with $n$ running through the positive integers. The integral
sign without limits means integration over the whole space with respect to the
measure. The inequality $|f_n|\le g$ is required for every $n$ and almost every
point; “almost everywhere” means except on a set of measure zero, which the
integral cannot see. The function $g$ is non-negative, integrable, and fixed for
the whole sequence. The front-matter table records each symbol with this
reading.

### The discovery

Measurable sets and the integral built on them come from Henri Lebesgue’s thesis
of 1902, and the dominated convergence theorem belongs to the same circle of
ideas: once the integral is built from level sets, passing to the limit becomes
bookkeeping about measures. Pierre Fatou stated his lemma in 1906, and the
theorem follows from it in a few lines. The common attribution of the theorem to
Lebesgue is not in dispute. The first textbook form, and the date at which the
result acquired its present name, await a check against the recorded works; the
papers themselves were checked on 2026-11-27.

### The insight

The mechanism is a change in what has to be estimated. Instead of comparing
$f_n$ with $f$ directly, compare the non-negative function $2g-|f_n-f|$ with
its own limit, $2g$. Fatou’s lemma says that for non-negative functions the
integral of the limit is at most the limit of the integrals. It is an inequality
pointing in the safe direction, and it needs no domination, because non-negative
functions cannot cancel. Applied here it gives

$$
\int 2g \le \liminf_{n}\int\bigl(2g-|f_n-f|\bigr)
        = \int 2g - \limsup_{n}\int|f_n-f|,
$$

and $\int 2g$ is finite, so it cancels from both sides. What is left is
$\limsup_n\int|f_n-f|\le 0$, which is the theorem.

### The demonstration

On $[0,1]$ let $f_n(x)=n$ for $0<x<1/n$ and $f_n(x)=0$ elsewhere. Each term has
integral $n\cdot(1/n)=1$, while $f_n(x)\to 0$ at every point, since a fixed
positive $x$ lies outside the spike once $n>1/x$. The integrals do not converge
to the integral of the limit, so the hypotheses cannot be dropped. Which one
fails? A dominating function would need $g(x)\ge\sup_n f_n(x)$; for small $x$ the
tallest spike covering $x$ has height about $1/x$, and $\int_0^1 x^{-1}\,dx$
diverges. No integrable $g$ exists, and the theorem predicts nothing here.

A second sequence fails for a different reason. Take $f_n$ to be the indicator
of $[n,n+1]$. Every integral is $1$ and the pointwise limit is $0$, but the
smallest dominating function is the constant $1$ on the half-line, and that is
not integrable. The mass has not piled up; it has walked off to infinity.

Now a case where it applies. For $x\in[0,1]$ put
$f_n(x)=(1+x/n)^{n}e^{-2x}$. The factor $(1+x/n)^{n}$ increases to $e^{x}$, so
$f_n(x)\to e^{-x}$, and because $(1+x/n)^{n}\le e^{x}$ the choice
$g(x)=e^{x}e^{-2x}=e^{-x}$ dominates every term. The theorem gives

$$
\lim_{n\to\infty}\int_0^1 (1+x/n)^{n}e^{-2x}\,dx
  = \int_0^1 e^{-x}\,dx = 1-e^{-1}.
$$

Numerically the left side is $0.5808$ at $n=1$, $0.6245$ at $n=10$, $0.6313$ at
$n=100$ and $0.63204$ at $n=1000$, against $1-e^{-1}=0.632121$. The approach is
slow, and four decimal places are correct by $n=1000$.

### The significance

Probability theory uses the theorem constantly, because an expectation is an
integral and a limit of random variables is a limit of functions. Convergence
in probability alone does not give convergence of expectations; add a
dominating integrable bound and it does, which is why uniform integrability is
the standing hypothesis in martingale theory. Fourier analysis needs the
theorem for the continuity of the Fourier transform, where the dominating
function is $|f|$ itself and the moving parameter is the frequency.
Parameter-dependent integrals get the same treatment: differentiating a
generating function under the integral sign rests on an estimate of this shape.

### The connections

**[060](#w060)** defines the integral this theorem belongs to; the dominated
convergence theorem is a property of the Lebesgue integral, and it fails for the
Riemann integral in this form. **[059](#w059)** makes the contrast visible,
since there the standard sufficient condition for exchanging limit and integral
is uniform convergence, a far stronger demand than a pointwise limit under a
fixed bound. **[152](#w152)** applies the exchange: the law of large numbers
concerns expectations of averages, and passing from almost-sure convergence to
convergence of expectations is this theorem at work.

### The reflection

The theorem is often described as continuity of the integral as a functional,
which makes it sound like a technicality. It is closer to a compactness
statement about the sequence: an integrable ceiling prevents mass from
concentrating or escaping, and once the mass cannot hide, the integral has
nothing to converge to but the integral of the limit. The other convergence
theorems — monotone convergence, uniform integrability, Vitali — each name a
different way of forbidding the escape.
