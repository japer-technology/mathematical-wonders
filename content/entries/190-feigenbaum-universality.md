---
id: '190'
slug: feigenbaum-universality
title: Feigenbaum universality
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
  latex: '\delta \approx 4.6692016\dots'
  source: δ≈4.6692016…
  confidence: high
  notes: []
symbols:
  - symbol: δ
    meaning: the Feigenbaum constant for the period-doubling route, the limiting ratio of successive parameter gaps between doublings
    status: unverified
  - symbol: α
    meaning: the companion constant, the limiting ratio of successive widths of the attracting cycle in the state variable, about 2.5029
    status: unverified
  - symbol: a_n
    meaning: the parameter value of the nth period doubling, below which the attracting period is 2 to the n
    status: unverified
  - symbol: f_a
    meaning: a one-parameter family of unimodal maps with a single quadratic maximum
    status: unverified
  - symbol: n
    meaning: the index of the doubling in the cascade, starting at the first period-two window
    status: unverified
  - symbol: T
    meaning: the doubling operator on functions, whose fixed point organises the whole cascade
    status: unverified
connection: "a one-line difference equation ↔ a measured constant in a convection experiment"
payoff: "The reason one constant, 4.6692, appears in every quadratic-map period-doubling cascade"
connections:
  - '187'
  - '191'
  - '189'
sources: []
status: editorial-review
accessibility:
  spoken: Delta, the ratio of successive gaps between period doublings, is approximately four point six six nine two zero one six, and the digits continue without terminating.
  equations:
    - alt: Delta equals the limit, as n grows without bound, of a sub n minus a sub n minus one, divided by a sub n plus one minus a sub n.
      note: defines the constant as a limit of ratios of successive parameter gaps
    - alt: The doubling operator applied to g at x equals alpha times g applied to g applied to x divided by alpha.
      note: the functional equation whose fixed point sets the universal shape
  status: auto
editorial:
  imported: false
  word_count: 1142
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
    - the logistic and sine cascade figures were recomputed and match the entry; the convecting-helium ratio claim was corrected on 2026-11-27 to the literature values (mercury 4.4 plus or minus 0.1 in Libchaber, Laroche and Fauve 1982; liquid helium about 3.5 from four doublings)
    - Lanford’s 1982 proof and the scope of Feigenbaum’s 1978 result are recorded in the bibliography with titles matching the account, though neither paper was read in full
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

Two different equations, one a population model and one a trigonometric map, run
through their own period-doubling cascades at entirely different parameter values. The
numbers do not agree: $3.2361$ against $0.7777$, $3.4986$ against $0.8464$. Yet the
ratio of successive gaps between the doublings agrees to four figures in both. The
shared number is $4.6692\ldots$, and neither family yields it in closed form.

That is the strange part. A universal constant usually arrives with a formula: $\pi$
from circles, $e$ from compound interest. This one arrives from computation, and what
justifies it is a fixed-point equation for maps rather than a closed expression.

### The expression

The front matter gives the constant as a decimal, with no equation attached. That is
honest. δ is defined as a limit of ratios, and the definition requires a family of
maps.

Take a one-parameter family $f_a$ of unimodal maps with a quadratic maximum, and let
$a_n$ be the parameter at which the attracting period doubles from $2^{n}$ to
$2^{n+1}$. Then

$$
\delta=\lim_{n\to\infty}\frac{a_{n}-a_{n-1}}{a_{n+1}-a_{n}}.
$$

The decimal is a truncation, not an approximation in the definition: no closed form
for δ is known, so its digits are computed rather than derived. The constant
depends on the maximum being quadratic. A family whose maximum behaves like
$|x|^{2m}$ has a different constant for each $m$.

### The meaning

The cascade is self-similar in parameter space. Zoom into the window just below the
accumulation point, rescale the parameter axis by δ and the state variable by
$\alpha\approx2.5029$, and the same cascade reappears: period four becomes period two,
period eight becomes four, and the shape of the map is reproduced to many digits. δ is
the magnification factor along the parameter axis.

The word universal is being used precisely. δ is not a property of the logistic map.
It is a property of the class of maps with a quadratic maximum, in the way that the
critical exponents of a fluid belong to a universality class rather than to water.

### The symbols

δ is the Feigenbaum constant for the period-doubling route, the limiting ratio of
successive parameter gaps. α is its companion, the limiting ratio of successive widths
of the cycle in the state variable. $a_n$ is the parameter of the nth doubling, so the
attracting period is $2^{n}$ just below $a_n$ and $2^{n+1}$ just above. $f_a$ is
unimodal: one hump, one critical point, and behaviour near that point of the form
$f_a(x)\approx f_a(x_c)-k(x-x_c)^2$ with $k>0$. The index $n$ counts doublings, and
the ellipsis in the decimal marks truncation.

### The discovery

Mitchell Feigenbaum published the ratio in 1978, having found it in computations of
the logistic map and then looked for a reason. The reason was a functional equation,
and it turned a numerical curiosity into a theory with predictions.

The status of the number changed again in 1982, when Oscar Lanford gave a
computer-assisted proof of the fixed point of the doubling operator and of the value of
δ. That proof is not a closed-form evaluation; it is a rigorous computation with
interval arithmetic. Saying so plainly matters, because it is the kind of theorem δ
admits. Both dates rest on secondary accounts here and need primary checks.

### The insight

The mechanism is renormalisation. Two steps of a map near the accumulation point,
viewed at the right scale, look like one step of a map of the same shape. Define the
doubling operator on functions by

$$
(Tg)(x)=\alpha\,g\bigl(g(x/\alpha)\bigr),
$$

where α is fixed by a normalisation, for instance that the maximum equals one at the
origin. Then $T$ has a fixed point $g^*$, the universal shape that every cascade
approaches.

δ belongs not to $g^*$ itself but to the linearisation of $T$ there: it is the
eigenvalue governing how fast a nearby map is pushed away along the unstable
direction. Since $T$ contains no parameter of any particular family, and since every
quadratic unimodal map is driven towards $g^*$, every such map inherits the same
eigenvalue. That is the argument, and it is why one number appears in a convection
cell and in a one-line difference equation.

### The demonstration

Compute the cascade for two maps and compare. For $f_r(x)=rx(1-x)$, the superstable
parameters — where the critical point returns to itself after $2^n$ steps — are
$2.0000$, $3.2361$, $3.4986$, $3.5546$, $3.5667$, $3.5692$, $3.5698$ for periods one
to 64. Superstable points are used because they are easy to locate: the condition
$f_r^{\,2^n}(1/2)=1/2$ is one scalar equation in $r$.

The successive ratios of the gaps are $4.7089$, $4.6808$, $4.6630$, $4.6684$,
$4.6690$, $4.6692$. They do not fall monotonically; they bracket $4.6692$ and close
on it.

Now repeat the computation for the sine map $x\mapsto a\sin(\pi x)$, a different
function on a different interval. Its superstable parameters are $0.5000$, $0.7777$,
$0.8464$, $0.8615$, $0.8647$, $0.8654$, $0.8655$, and the ratios are $4.0457$,
$4.5559$, $4.6452$, $4.6641$, $4.6681$, $4.6690$. The two cascades sit at parameter
values with no relation to each other, and both ratios converge on the same constant.
That is the numerical content of the word universal.

The convergence is slower for the sine map because its shape is further from the
universal one at the start of the cascade; the ratio carries a correction that fades as
the cascade deepens, and it approaches δ from below. Six doublings are enough to settle
four digits, which is why the constant was found numerically before it was explained.

### The significance

The constant turns a qualitative observation into a test. An experimenter who sees a
period-doubling sequence can measure three bifurcation parameters, compute two ratios
and decide whether the system is in the quadratic class without knowing its equations.
Measurements on convecting mercury in the early 1980s gave $4.4\pm0.1$
(Libchaber, Laroche and Fauve 1982); an earlier liquid-helium experiment
yielded about $3.5$ from four doublings. Neither experiment pins $\delta$ to
its numerical value, but both are consistent with universality within
experimental error.

The second consequence is predictive inside the mathematics. Two doublings are enough
to extrapolate the accumulation point, because the gaps fall in a geometric sequence
with ratio δ. From the values at periods 32 and 64, $3.5692435$ and $3.5697953$, the
estimate is $3.5697953+0.0005518/3.6692=3.5699457$, against an accumulation point of
$3.5699456\ldots$. The constant does the work of many more iterations.

### The connections

**[187](#w187)** gives the logistic map, the first cascade computed here.
**[191](#w191)** carries the same cascade into the complex plane: on the real axis of
the Mandelbrot set the doublings accumulate at $c\approx-1.401155$, and successive
bulbs shrink by the same δ. **[189](#w189)** defines the Lyapunov exponent, which
passes through zero at each doubling and equals zero at the accumulation point.

### The reflection

The constant is not a fact about any equation. It is a fact about the space of
equations near a quadratic maximum, which is why it can be measured in a system whose
equations are unknown. Universality here means that the number carries no information
about the particular system, only about the class it belongs to.
