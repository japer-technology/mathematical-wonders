---
id: '059'
slug: riemann-integral
title: Riemann integral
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
  latex: \int _{a}^{b} f(x)dx = \lim \sum f(x_{i}*)\Delta x_{i}
  source: ∫ₐᵇ f(x)dx = lim Σ f(xᵢ*)Δxᵢ
  confidence: medium
  notes:
  - 'left in math mode as variables: dx'
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: f
    meaning: a bounded real function on the closed interval from a to b
    status: unverified
  - symbol: a, b
    meaning: the endpoints of the interval of integration
    status: unverified
  - symbol: n
    meaning: the number of subintervals in a partition
    status: unverified
  - symbol: Δx_i
    meaning: the width of the i-th subinterval
    status: unverified
  - symbol: x_i*
    meaning: a sample point chosen inside the i-th subinterval
    status: unverified
  - symbol: P
    meaning: a partition of the interval, with mesh the largest of its subinterval widths
    status: unverified
  - symbol: U(f,P), L(f,P)
    meaning: the upper and lower sums formed with suprema and infima over each subinterval
    status: unverified
  - symbol: dx
    meaning: the notation left behind by the widths as the mesh tends to zero
    status: unverified
connection: "finite rectangle sums ↔ the area under a curve"
payoff: "The understanding that integrability is squeezing total oscillation, and why pointwise limits can escape the Riemann class"
connections:
  - '052'
  - '049'
  - '061'
sources: []
status: editorial-review
accessibility:
  spoken: The integral from a to b of f of x equals the limit, as the subintervals shrink, of the sum of f at a sample point in each subinterval multiplied by the width of that subinterval.
  equations:
    - alt: The sum over i from one to n of i over n squared times one over n equals n plus one times two n plus one, divided by six n squared, which tends to one third.
      note: right-endpoint Riemann sums for x squared on the unit interval
    - alt: The upper sum minus the lower sum for x squared on the unit interval equals one over n, because the squared terms telescope.
      note: the oscillation gap shrinks with the partition
  status: auto
editorial:
  imported: false
  word_count: 1255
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
  - the dates of Cauchy’s 1823 Résumé, Riemann’s 1854 lecture and its 1867 publication, and Darboux’s 1875 memoir are now checked against cauchy1823, riemann1867 and darboux1875
  - claim c5, the failure of closure under pointwise limits, was rechecked in this pass and is correct; it lacks a bibliography source, now recorded in the bibliography as bartle2011
  - claims c1, c3 and c4 now rest on spivak1994 and claim c2 on darboux1875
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

A rectangle needs no theory; a region under a curve does. The Riemann integral
answers with exhaustion: cover the region by thin rectangles, refine until the
slivers disappear, and define the area as the limit. What makes the definition
work is not the picture but a demand. The limit must be the same for every
partition fine enough and for every choice of sample point inside each
subinterval. Without that uniformity the sum would be a numerical accident
rather than an area.

### The expression

The formula is a definition, not a theorem. Read from the right: cut $[a,b]$
into subintervals of widths $\Delta x_i$, choose a sample point $x_i^*$ in
each, form the sum, and let the largest width tend to zero. The symbol $\lim$
conceals a quantified statement. For every $\epsilon>0$ there is a $\delta>0$
such that every partition with mesh below $\delta$, and every choice of sample
points, gives a sum within $\epsilon$ of that value.

Two conditions are built in. The function must be bounded, or a single tall
subinterval can drive the sums to infinity. And the limit must be independent
of the choices; when it is, the function is called Riemann integrable and the
common value is written with the integral sign. The $dx$ records the widths
that the limit has consumed.

### The meaning

A Riemann sum is a weighted average multiplied by the length of the interval.
Each term is a height times a width, so the sum is an area made of rectangles;
the average is taken over the chosen points and weighted by the widths. The
integral is the limiting value of that average times the length.

The reading as area is reliable only when $f\ge0$. For a function that changes
sign the integral is a signed accumulation, positive where the graph lies
above the axis and negative below. Additivity over intervals survives in every
case: the integral over $[a,c]$ is the sum of the integrals over $[a,b]$ and
$[b,c]$.

### The symbols

$f$ is a bounded real function on the closed interval $[a,b]$. A partition $P$
cuts the interval into $n$ subintervals of widths $\Delta x_i$, whose largest
value is the mesh. $x_i^*$ is any point of the $i$th subinterval, and the sum
uses the value of $f$ there. The upper and lower sums $U(f,P)$ and $L(f,P)$
replace that value by the supremum and infimum of $f$ on the subinterval. In
the integral sign, $x$ is a dummy variable, so the letter chosen does not
matter.

### The discovery

Cauchy gave the first clear definition of the definite integral as a limit of
sums in his 1823 Résumé, for continuous functions, where the limit is easy to
secure. Riemann extended the definition to bounded functions in his
habilitation lecture of 1854, asking for the exact condition under which the
sums converge. The lecture was published after his death, in 1867.

Darboux reformulated the condition in 1875 with upper and lower sums, turning
a limit over all choices into a comparison of two explicit quantities. That
reformulation is the one taught today, and it made the boundary visible: the
integral exists exactly when the total oscillation over a fine partition can
be made arbitrarily small.

### The insight

The integral exists when the oscillation can be squeezed. On the $i$th
subinterval let $M_i$ and $m_i$ be the supremum and infimum of $f$, and form
upper and lower sums by using those heights. Every Riemann sum for the
partition lies between them, whatever the sample points. So if the gap
$U(f,P)-L(f,P)$ can be made arbitrarily small by refining, all sums are forced
to the same value, and the integral exists.

The gap has a meaning. It is the total oscillation, the sum of the vertical
uncertainties $(M_i-m_i)\Delta x_i$, and integrability says that this
uncertainty can be made small in total. Continuity is not required. A function
may jump at many points and remain integrable, provided the jumps occupy
little total length; it fails when the oscillation persists across a set of
positive length.

### The demonstration

For $f(x)=x^2$ on $[0,1]$, cut the interval into $n$ equal pieces and sample
at the right endpoints. Then

$$
\sum_{i=1}^{n}\left(\frac{i}{n}\right)^2\frac{1}{n}=\frac{(n+1)(2n+1)}{6n^2},
$$

using the sum of the first $n$ squares, and the expression tends to $1/3$ as
$n$ grows. Left endpoints give $(n-1)(2n-1)/(6n^2)$, which tends to the same
number. For this function the choice of sample point does not matter, which is
what the definition requires and monotonicity guarantees.

The oscillation criterion is easy to check here. On the $i$th subinterval the
supremum is $(i/n)^2$ and the infimum is $((i-1)/n)^2$, so

$$
U(f,P)-L(f,P)=\sum_{i=1}^{n}\left(\frac{i^2-(i-1)^2}{n^2}\right)\frac{1}{n}=\frac{1}{n}.
$$

The squares telescope to $n^2$, leaving $1/n$, which tends to zero. Hence the
function is integrable, and the value lies between every upper and lower sum,
which pins it to $1/3$.

Dirichlet’s function shows the other side. Let $f(x)=1$ when $x$ is rational
and $f(x)=0$ otherwise, on $[0,1]$. Every subinterval contains both kinds of
point, so every $M_i$ is $1$ and every $m_i$ is $0$. Then $U(f,P)=1$ and
$L(f,P)=0$ always, the gap never shrinks, and no limit of sums exists. The
failure does not depend on how fine the partition is, only on the fact that
the oscillation is present everywhere.

### The significance

The definition’s first consequence is that the integral is not a computational
device. Nobody evaluates an integral by refining partitions; the fundamental
theorem of calculus does that work. The definition’s job is to make the
theorem true, by specifying which functions possess an integral.

The second is a limit on the theory. Riemann’s class is closed under sums and
products but not under pointwise limits. A sequence of integrable functions
can converge everywhere to a function that is not integrable, and even when
the limit is integrable the integrals need not converge to its integral. Thin
spikes of height $n$ and width $1/n$ anchored at a fixed endpoint give the
standard example: each integral is $1$, the pointwise limit is $0$ except at
the anchor point itself, and yet the integrals do not converge to $0$.

That failure is what Lebesgue’s integral was built to repair.

### The connections

**[052](#w052)** is the theorem that makes the definition usable: it
identifies the integral with a difference of antiderivatives, so the limit of
sums need not be computed directly. **[049](#w049)** supplies the limit
concept the definition depends on, including the uniformity over partitions
the notation conceals. **[061](#w061)** shows what Riemann’s theory cannot do,
by giving a condition under which a limit and an integral may be exchanged.

### The reflection

The Riemann integral is a definition with a proof obligation attached. Its
value is fixed only if every sufficiently fine partition and every choice of
sample points agree, and that agreement is a real restriction on the function.
The restriction is what later analysis had to loosen, and the shape of the
loosening is visible in the definition’s weakest point: the demand that one
number serve all partitions at once.
