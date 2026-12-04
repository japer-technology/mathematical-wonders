---
id: '178'
slug: laplace-transform
title: Laplace transform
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
  latex: F(s)=\int _{0}\infty e^{-st}f(t)dt
  source: F(s)=∫₀∞ e^{-st}f(t)dt
  confidence: medium
  notes:
  - 'left in math mode as variables: dt'
symbols:
  - symbol: t
    meaning: time, the independent variable, with only t greater than or equal to zero contributing
    status: verified
  - symbol: f(t)
    meaning: the signal being transformed, a real or complex function of time
    status: verified
  - symbol: s
    meaning: a complex rate, written as sigma plus i omega, with units of inverse time
    status: verified
  - symbol: F(s)
    meaning: the transform, a function defined on the half-plane where the integral converges
    status: verified
  - symbol: e
    meaning: the base of natural logarithms, appearing in the decaying kernel
    status: verified
  - symbol: σ
    meaning: the real part of s, the exponential damping applied before transforming
    status: verified
  - symbol: ω
    meaning: the imaginary part of s, an ordinary angular frequency
    status: verified
  - symbol: σ₀
    meaning: the abscissa of convergence, the least real part for which the integral converges
    status: verified
  - symbol: ℒ
    meaning: the operator notation, so that F equals the transform of f
    status: verified
  - symbol: y, Y
    meaning: the unknown of the worked example and its transform
    status: verified
connection: "a history over all time ↔ a function of a decay rate"
payoff: "A change of viewpoint that turns solving linear differential equations into polynomial division and table lookup"
connections:
  - '167'
  - '180'
sources:
- laplace1812
- heaviside1893
status: editorial-review
accessibility:
  spoken: 'The transform of a signal is the running total of that signal over all future time, weighted by an exponential that decays at a rate written s.'
  equations:
    - alt: 'The transform of the derivative of f at s equals s times F of s minus f evaluated at zero.'
      note: the integration by parts that turns differentiation into multiplication
    - alt: 'Y of s equals s plus three over s plus one times s plus two, which splits into two over s plus one minus one over s plus two.'
      note: the partial fractions of the worked example
  status: auto
editorial:
  imported: false
  word_count: 1303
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
    - checked in wave 4 - Laplace 1812 and Heaviside's Electromagnetic Theory volume 1, 1893 verified against publication records; Lutzen's historical account of Laplace's 1812 explanation of the operational methods consulted; the worked example recomputed (partial fractions, the three checks, Y of zero equals three halves, y of one equals 0.60042)
    - the convergence condition is stated only for exponentially bounded signals and needs a fuller review
    - the body said Heaviside manipulated the symbol s, but his operator was p; the body now says so (fixed on 2026-11-27)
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

A signal arrives, and time runs on. One integral compresses the whole of it —
every value from the present moment to the infinite future — into a single
number, and does so once for each choice of a decay rate. The result is no
longer a function of time. It is a function of rate, and inside that trade one
operation has quietly changed character.

Differentiation has become multiplication. An initial value problem that would
take a page of integrating factors becomes a division of polynomials followed
by a table lookup. The exchange is exact where it applies, and its limits are
sharp: linear problems, constant coefficients, signals that grow no faster
than an exponential. Inside those limits it is the reason engineers speak of
poles.

### The expression

The transform pairs a function $f$ of $t\ge0$ with a function $F$ of a complex
variable $s$, through $F(s)=\int_0^\infty e^{-st}f(t)\,dt$. Three parts carry
the meaning. The lower limit $0$ encodes a convention: nothing happened before
the clock started. The kernel $e^{-st}$ is a decaying exponential when the
real part of $s$ is positive and an oscillation when $s$ is purely imaginary.
The integration variable $t$ is summed out, leaving only $s$.

Convergence is a condition, not a formality. If $|f(t)|\le Me^{\sigma_0t}$ for
constants $M$ and $\sigma_0$, the integral converges absolutely for every $s$
whose real part exceeds $\sigma_0$, and the transform lives on that
half-plane. For $f(t)=e^{2t}$ the condition reads $\operatorname{Re}(s)>2$ and
$F(s)=1/(s-2)$.

Two structural facts matter later: the transform is linear, and it is
injective on continuous functions, so it can be inverted without ambiguity.

### The meaning

Take $s$ imaginary, $s=i\omega$. The integral is then exactly the Fourier
transform of $f$. Take $s=\sigma+i\omega$ with $\sigma>0$ and the integral is
the Fourier transform of $f(t)e^{-\sigma t}$: the same signal, damped until it
stops growing. It is a family of Fourier transforms indexed by how much
damping was needed, with the damping recorded in the real part of $s$.

Read the other way, it is a probe for exponential rates. If $f(t)=e^{at}$ then
$F(s)=1/(s-a)$, which is infinite at $s=a$. One exponential puts one pole on
the plane at its own rate; a sum of exponentials puts a sum of poles; a damped
oscillation puts a pair of complex poles whose imaginary parts are the
frequency. Behaviour in time becomes location in the plane.

### The symbols

$t$ is time, and the transform is one-sided: only $t\ge0$ contributes. $f$ is
the signal and $F$ its transform, the capital letter being a convention for
the transform of the lower-case function; the demonstration uses $y$ and $Y$
in the same way. $s$ is complex, $s=\sigma+i\omega$, and carries units of
inverse time, since the exponent must be dimensionless.

$\sigma$ is the damping rate applied before transforming and $\omega$ the
ordinary angular frequency. $\sigma_0$ is the abscissa of convergence, the
infimum of the real parts for which the integral converges. $\mathcal{L}$
abbreviates the operation, so that $F=\mathcal{L}\{f\}$.

### The discovery

The name records the wrong part of the story. Laplace used integrals of this
kind in probability, to sum series and to handle generating functions, in the
early nineteenth century. The systematic use for differential equations
belongs to Heaviside, working on telegraphy and electrical circuits late in
the century: he manipulated his operator $p$ (the modern $s$) as though it were a number,
obtained correct answers, and offered no justification his contemporaries
would accept.

The justification came afterwards, through complex inversion and contour
integration, and distribution theory finished the job in the twentieth
century. Dates, and the exact division of credit, need primary-source checks.

### The insight

Integration by parts, where the boundary term turns out to be the initial
condition.

$$
\mathcal{L}\{f'\}(s)=\Bigl[e^{-st}f(t)\Bigr]_0^\infty
+s\int_0^\infty e^{-st}f(t)\,dt=sF(s)-f(0).
$$

The upper limit contributes nothing once the real part of $s$ exceeds
$\sigma_0$; the lower limit contributes $-f(0)$. Repeating the argument gives
$\mathcal{L}\{f''\}=s^2F(s)-sf(0)-f'(0)$.

That is the whole mechanism. The transform knows nothing about derivatives.
Integration by parts moves the derivative onto the exponential, and
differentiating the exponential brings down a factor of $s$. The initial data
survive as boundary terms, which is why they are not an afterthought in this
method: they are what the boundary leaves behind.

### The demonstration

Solve $y''+3y'+2y=0$ with $y(0)=1$ and $y'(0)=0$, and let $Y$ be the transform
of $y$. Transforming term by term with the two identities above,

$$
(s^2Y-s)+3(sY-1)+2Y=0,
\qquad
Y(s)=\frac{s+3}{(s+1)(s+2)}=\frac{2}{s+1}-\frac{1}{s+2}.
$$

The partial fractions come from covering each denominator in turn: the
coefficient at $s=-1$ is $(s+3)/(s+2)$ evaluated there, which is $2$, and at
$s=-2$ it is $(s+3)/(s+1)$, which is $-1$. Before inverting, read the
denominator: its roots are $-1$ and $-2$, and those are the decay rates in the
answer. For a proper fraction with simple poles the numerator fixes only the
amounts.

Since $\mathcal{L}\{e^{at}\}=1/(s-a)$, inverting term by term gives
$y=2e^{-t}-e^{-2t}$. Three checks follow. At $t=0$, $y=2-1=1$. Differentiating
gives $y'=-2e^{-t}+2e^{-2t}$, which vanishes at $t=0$. Substituting, the
coefficient of $e^{-t}$ is $2-6+4=0$ and that of $e^{-2t}$ is $-4+6-2=0$.

A fourth check ties the transform to the solution rather than to the algebra.
Setting $s=0$ in $Y$ gives $3/2$, and $\int_0^\infty y\,dt=2-1/2=3/2$: the
transform at zero is the total area under the curve. At $t=1$,
$y=2/e-1/e^2=0.600424$.

### The significance

Linear circuits are the historical case and still the clearest. An inductor
contributes $sL$ and a capacitor $1/(sC)$, so Kirchhoff’s laws become linear
equations in $s$. In control theory the ratio of output transform to input
transform is the transfer function, and stability is a statement about where
its poles sit: all in the left half-plane, and every response decays.

The convolution theorem makes the method compositional. The transform of a
convolution is the product of the transforms, so cascaded systems multiply
their transfer functions and parallel ones add them.

Impulses and switches need no special cases: the step has transform $1/s$ and
the impulse has transform $1$. A partial differential equation in time and one
space variable becomes an ordinary one in space.

### The connections

**[167](#w167)** is the same integral with $s$ confined to the imaginary axis.
The real part is the damping that lets a growing signal be transformed at all,
which is the difference between the two transforms.

The convolution theorem of **[167](#w167)** is what makes the transform
compositional: convolution in
time becomes multiplication in $s$, and that identity is the mechanism behind
transfer functions.

**[180](#w180)** gives the other reading of the same object. A Green’s
function is the response to a unit impulse, whose transform is $1$, so the
transform of the Green’s function is the reciprocal of the transformed
operator — the transfer function again.

### The reflection

The transform does not avoid calculus. It changes what counts as the unknown:
a function of time becomes a rational function of a rate, and the difficulty
of the problem moves into the denominator. The exchange is open only to
linear, time-invariant problems, and nonlinearity is exactly what it cannot
absorb.
