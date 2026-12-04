---
id: '055'
slug: newton-method
title: Newton’s method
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
  latex: x_{n+1}=x_{n}-f(x_{n})/f' (x_{n})
  source: xₙ₊₁=xₙ-f(xₙ)/f′(xₙ)
  confidence: high
  notes: []
symbols:
  - symbol: f
    meaning: a differentiable function of one real variable whose zero is being sought
    status: unverified
  - symbol: x_n
    meaning: the current estimate, indexed by the step number n starting at 0
    status: unverified
  - symbol: x_{n+1}
    meaning: the next estimate produced by one application of the rule
    status: unverified
  - symbol: f'(x_n)
    meaning: the derivative of f evaluated at the current estimate, the slope of the tangent there
    status: unverified
  - symbol: x_0
    meaning: the starting guess supplied before the iteration begins
    status: unverified
  - symbol: x^*
    meaning: a root of f, so that f of x star equals zero, used in the error analysis
    status: unverified
  - symbol: e_n
    meaning: the error x_n minus x star at step n
    status: unverified
connection: "a tangent line ↔ a root of a nonlinear equation"
payoff: "The realisation that quadratic convergence and spectacular failure both follow from truncating Taylor after one term"
connections:
  - '050'
  - '053'
  - '054'
sources: []
status: editorial-review
accessibility:
  spoken: The next estimate equals the current estimate minus the value of the function there divided by its slope there, so each step follows the tangent line to where it crosses zero.
  equations:
    - alt: x sub n plus one equals x sub n minus the fraction whose numerator is x sub n squared minus two and whose denominator is two x sub n, which can be rewritten as x sub n over two plus one over x sub n.
      note: the iteration specialised to the function x squared minus two
    - alt: The error at the next step equals the second derivative at an intermediate point divided by twice the first derivative at the current estimate, all multiplied by the square of the present error.
      note: the exact quadratic error relation behind the doubling of correct digits
  status: auto
editorial:
  imported: false
  word_count: 1286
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
  - the Simpson 1740 form is verified against secondary scholarship (Gander's 'Landmarks' survey; historical literature), and the superattracting two-cycle is confirmed by direct computation; a bibliography entry for Simpson 1740 is proposed but not yet added
  - a direct reading of Newton's 1669 manuscript and Simpson's essay of 1740 remains desirable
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

Solving an equation exactly is a rare luxury: most functions do not invert in
closed form. Newton’s method turns the difficulty into arithmetic. Stand at a
guess, replace the curve by its tangent, and follow the tangent to where it
crosses the axis; that crossing becomes the next guess. The step costs one
derivative and usually behaves as though it squares the number of correct
digits. It can also fail outright, and its failures have structure visible in
the iteration itself.

### The expression

The displayed rule defines a sequence, not a number. It is a recursion: given
$x_n$ it produces $x_{n+1}$, and the method is the repeated application of
that step. Nothing in the rule asserts that the sequence has a limit, or that
a limit would be a root; those are separate theorems, with hypotheses the
formula does not display.

$f(x_n)$ is the residual, the amount by which the guess misses zero, and
$f'(x_n)$ is the slope there. Their quotient converts a vertical miss into a
horizontal correction, and the subtraction moves against the slope: where the
curve rises, the correction goes left.

The rule requires differentiability near the guess and $f'(x_n)\neq0$. Where
the derivative vanishes the tangent is horizontal, there is no crossing to
follow, and the next term is undefined.

### The meaning

The picture is a hard problem replaced by a sequence of easy ones. At each
step the function is treated as linear, the linear equation is solved exactly,
and its solution becomes the new standpoint. The error in that substitution is
of second order in the distance to the root, which is why the next error is
roughly the square of the present one.

In more than one variable the picture survives with a matrix in place of the
slope: $f'(x_n)$ becomes the Jacobian, and division becomes the solution of a
linear system.

### The symbols

$f$ is a differentiable function of one real variable whose zero is sought.
$x_n$ is the $n$th estimate, with $n=0,1,2,\ldots$, and $x_0$ is the starting
guess supplied from outside. $x_{n+1}$ is what one application of the rule
produces. The derivative $f'(x_n)$ is evaluated at the current estimate; it is
not a difference quotient and not the slope at the root. A root is written
$x^*$, so that $f(x^*)=0$, and the error at step $n$ is $e_n=x_n-x^*$.

### The discovery

Newton described a numerical method for polynomial equations in a manuscript
of 1669, published much later as De analysi. It corrected digits in succession
without the quotient above. Joseph Raphson published an iterative form in 1690
that is algebraically equivalent for the equations he treated. The version
containing $f'$ is usually credited to Thomas Simpson, in a tract of 1740. The
attribution is a chain rather than a single act, and the label
“Newton–Raphson” names a collaboration that never took place.

The reading of the method as a fixed-point iteration, with convergence
conditions attached, belongs to the nineteenth century. The date of Simpson’s
form is the part of this account I would check first against primary sources.

### The insight

One line of Taylor’s theorem contains the whole method. Near the current
estimate the function is modelled by its value and its slope, and the model is
set to zero; the update is the exact solution of that linear equation.
Newton’s method is Taylor’s theorem truncated after the first derivative, with
the truncated equation solved at every step.

Two consequences follow. The speed: the first neglected term is quadratic, so
the error left after the step is proportional to the square of the error
before it. The fragility: when the slope is small the model is nearly flat,
its zero lies far away or does not exist, and the step can land anywhere. A
local model buys local validity and nothing more.

### The demonstration

Take $f(x)=x^2-2$ and start at $x_0=1$. The derivative is $2x$, so the rule
becomes

$$
x_{n+1}=x_n-\frac{x_n^2-2}{2x_n}=\frac{x_n}{2}+\frac{1}{x_n}.
$$

The iterates are $1$, $3/2$, $17/12$ and $577/408$, or in decimals $1$, $1.5$,
$1.416667$ and $1.414216$. The root is $1.41421356\ldots$, so the errors run
about $0.414$, $0.0858$, $0.00245$ and $0.00000212$. Each error is close to
the square of its predecessor, and the ratios of consecutive errors to squared
errors settle near $0.354$, which is $1/(2\sqrt2)$.

The constant is no accident. Write $e_n=x_n-x^*$ and expand $f(x^*)$ about
$x_n$ with a second-order remainder. Since $f(x^*)=0$, the expansion gives
$f(x_n)=f'(x_n)e_n-\tfrac{1}{2}f''(\xi)e_n^2$ for some $\xi$ between $x_n$ and
$x^*$. Substituting this into the rule leaves

$$
e_{n+1}=\frac{f''(\xi)}{2f'(x_n)}e_n^2,
$$

so the new error is exactly the square of the old one, multiplied by a factor
that tends to $f''/(2f')$ at the root. For $x^2-2$ that factor is
$2/(2\cdot2\sqrt2)=1/(2\sqrt2)$.

The same doubling appears in Newton’s own example, $x^3-2x-5=0$ from $x_0=2$,
which reaches $2.09455148$ in four steps.

Failure is as instructive. Let $f(x)=x^3-2x+2$ and start at $0$. Then $f(0)=2$
and $f'(0)=-2$, so $x_1=1$. At $1$, $f(1)=1$ and $f'(1)=1$, so $x_2=0$. The
iteration is trapped in a two-cycle and never reaches the root near $-1.769$,
which does exist. Nor is the cycle a knife-edge: the derivative of the
iteration map is $0$ at $0$ and $6$ at $1$, so the cycle is superattracting
and an interval of starting values is drawn into it.

### The significance

Newton’s method is the standard way to solve a nonlinear equation once a good
guess exists. Circuit simulators solve a large nonlinear system at every step
by a variant of it. In optimisation, the same construction applied to the
gradient gives Newton’s method in several variables, with the
second-derivative matrix in place of the slope.

The practical value lies in the doubling of digits. Double precision carries
about sixteen decimal digits, so four or five steps suffice once the iterate
is close.

The guarantee is local and conditional. A starting point outside the basin of
a root may converge elsewhere or cycle; in the complex plane the boundaries
between basins can be intricate even for a cubic.

### The connections

**[050](#w050)** defines the derivative that the update divides by; here the
derivative serves as a direction rather than as a rate. **[053](#w053)**
supplies the mean value theorem that turns the rule into an error equation:
between $x_n$ and the root it gives $f(x_n)=f'(\xi)(x_n-x^*)$, so the new
error is $f(x_n)\left(1/f'(\xi)-1/f'(x_n)\right)$, small only when $f'$ varies
slowly. **[054](#w054)** is the sharper statement behind the speed, since
truncating a Taylor expansion after its linear term is exactly what one step
does.

### The reflection

A root finder cannot be better than the model it solves. Newton’s method buys
quadratic convergence with a linear model, and pays in hypotheses: a
derivative that does not vanish, a starting point close enough, a second
derivative small enough to keep the neglected term small. Where those hold,
few algorithms of comparable cost do better. Where they fail, the iteration
becomes a dynamical system, with cycles and basins the formula never
advertised.
