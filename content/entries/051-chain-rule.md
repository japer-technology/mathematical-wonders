---
id: '051'
slug: chain-rule
title: Chain rule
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
  latex: d/dx f(g(x)) = f' (g(x))g' (x)
  source: d/dx f(g(x)) = f′(g(x))g′(x)
  confidence: medium
  notes:
  - 'left in math mode as variables: dx'
symbols:
- symbol: f
  meaning: the outer function, differentiable at the inner value g(x)
  status: unverified
- symbol: g
  meaning: the inner function, differentiable at x
  status: unverified
- symbol: x
  meaning: the variable with respect to which the composite is differentiated
  status: unverified
- symbol: u
  meaning: the intermediate value g(x), used when the composite is split into two steps
  status: unverified
- symbol: f'
  meaning: the derivative of the outer function, evaluated at g(x) and not at x
  status: unverified
- symbol: g'
  meaning: the derivative of the inner function, evaluated at x
  status: unverified
- symbol: d/dx
  meaning: the operator that differentiates the expression following it with respect to x
  status: unverified
connection: "a chain of dependent rates ↔ one multiplied rate"
payoff: "The proof that linearisations compose, avoiding the division-by-zero trap, the engine of automatic differentiation"
connections:
- '050'
- '054'
- '057'
sources: []
status: editorial-review
accessibility:
  spoken: The derivative with respect to x of f of g of x equals f prime evaluated at g of x, multiplied by g prime of x.
  equations:
  - alt: The derivative of three x squared plus one, all raised to the fifth power, equals five times three x squared plus one to the fourth power, times six x, which is thirty x times three x squared plus one to the fourth power.
    note: the worked example, with the inner derivative exposed
  equations:
    - alt: "The worked chain rule: the derivative of three x squared plus one, all to the fifth, is five times three x squared plus one to the fourth, times six x, which is thirty x times three x squared plus one to the fourth."
  status: auto
editorial:
  imported: false
  word_count: 1008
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
  - the attribution of the modern proof, with its treatment of a vanishing inner difference, needs a history-of-mathematics source; whether Cauchy's 1823 Résumé already handles that case remains unverified
  - the gear-ratio figures are illustrative and no bicycle was measured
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

A bicycle transmission is a chain of two multiplications. One turn of the
pedals turns the rear wheel three times; one turn of the wheel carries the
machine about $2.1$ metres; so one turn of the pedals carries it $6.3$
metres. At $80$ pedal turns a minute the road passes at $8.4$ metres a
second, a little over $30$ kilometres an hour. Each link converts one rate
into another, and the converted rate is a product. Derivatives obey the same
arithmetic, and the rule that says so is the one every other differentiation
formula leans on.

### The expression

The displayed statement is an identity, and it holds as a theorem under two
conditions: $g$ differentiable at $x$, and $f$ differentiable at $g(x)$.
Both are needed, and both are easy to leave unstated.

The left side applies the operator $d/dx$ to the composite $f(g(x))$. The
right side is a product of two numbers evaluated at different places: $f'$
at the inner value $g(x)$, and $g'$ at $x$. Getting those evaluation points
wrong is the commonest error in the subject.

In Leibniz’s notation the same statement reads $dy/dx=(dy/du)(du/dx)$ with
$u=g(x)$. The differentials appear to cancel. They do not; the notation
records a theorem about limits, and its resemblance to fraction arithmetic
has to be earned.

### The meaning

A derivative is a multiplier for small changes. A change $\delta$ in $x$
produces about $g'(x)\delta$ in $u$; that change in $u$ produces about
$f'(u)$ times as much in $y$. Composing the multipliers means multiplying
them.

The same sentence in the language of linear maps: the derivative of a
composite is the composite of the derivatives, and linear maps of a
one-dimensional space compose by multiplying scalars. In several variables
the scalars become matrices, composition becomes matrix multiplication, and
the order of the factors starts to matter. Numbers commute; matrices do not,
which is why the one-variable rule looks more forgiving than it is.

### The symbols

$f$ and $g$ are real-valued functions, $g$ defined near $x$ and $f$ near
$g(x)$. $u$ names the intermediate value $g(x)$, so that $y=f(u)$. The
symbol $f'$ is the derivative of $f$ with respect to its own argument, never
with respect to $x$; the prime on $g$ refers to the argument of $g$. The
operator $d/dx$ differentiates what follows it with respect to $x$. The
front-matter table lists the same symbols.

### The discovery

Nobody discovered the chain rule in a flash. It arrived as a consequence of
notation, and its justification arrived a century and a half later.

Leibniz’s differential calculus, published in 1684, was built so that
composite expressions differentiate by algebra on differentials. The Marquis
de l’Hôpital’s textbook of 1696 works through such expressions routinely.
What the notation did not supply was a proof that survives the case in which
the inner change is zero, and that case is not a technicality: it occurs
whenever $g$ is constant near $x$.

Cauchy’s Résumé des leçons sur le calcul infinitésimal of 1823 gave the rule
a proof from limits, and the modern hypothesis — differentiability of both
factors — dates from that rebuilding. The dates here need checking against
the sources; the shape of the story, use first and justification later, is
not in doubt.

### The insight

Linearisations compose, and that is the whole of the rule. Near $x$, the
function $g$ is multiplication by $g'(x)$ up to an error small compared with
the step. Near $u=g(x)$, the function $f$ is multiplication by $f'(u)$ up to
a similar error. Feeding the first approximation into the second multiplies
the multipliers and sends the first error through a factor that stays
bounded, so the composite error is still small compared with the step.

The technical trap is division by $\Delta u$. The difference quotient for
the composite wants to be written as the product of $\Delta f/\Delta u$ and
$\Delta u/\Delta x$, which is illegal when $\Delta u=0$ for some nearby
$x$. The standard repair writes $f(u+k)-f(u)=(f'(u)+\eta(k))k$ with
$\eta(k)$ tending to zero and $\eta(0)=0$, an identity that survives $k=0$.
Substituting $k=g(x+h)-g(x)$ and dividing by $h$ gives the rule without
dividing by a quantity that might vanish.

### The demonstration

Take $y=(3x^{2}+1)^{5}$, whose inner function is $u=3x^{2}+1$ and whose
outer function is $u^{5}$. Then $g'(x)=6x$ and $f'(u)=5u^{4}$, and the rule
gives

$$
\frac{d}{dx}(3x^{2}+1)^{5}=5(3x^{2}+1)^{4}\cdot 6x
=30x(3x^{2}+1)^{4},
$$

which is $30\cdot 4^{4}=7680$ at $x=1$. A symmetric difference quotient with
step $10^{-6}$ returns $7679.9999997$, the small deficit being rounding.

The naive guess is not merely imprecise; it is wrong by a factor. Take
$f(u)=u^{2}$ and $g(x)=3x-1$. Then $f(g(x))=(3x-1)^{2}$, whose derivative at
$x=1$ is $6\cdot 2=12$. The expression $f'(g(x))$ alone gives $2\cdot 2=4$,
and the missing factor is $g'(1)=3$.

The bookkeeping of the error is worth seeing once with numbers. Put
$u=2x+1$ and $y=u^{3}$, and step $x$ from $1$ to $1.001$. Then $u$ moves
from $3$ to $3.002$, a change of $0.002$, and $y$ moves from $27$ to
$27.054036$. The linear estimate is $3u^{2}$ times the change in $u$, which
is $0.054$; the true change exceeds it by $3.6\times10^{-5}$, a second-order
term in the step. That residual is what the next derivative would price.

### The significance

Substitution in integration is this rule read backwards. The
change-of-variables formula is the chain rule applied to a composite, and
the Jacobian determinant is the product of the multipliers written out for
several variables at once.

Implicit differentiation and related rates apply the same rule to a relation
rather than a formula. If $x^{2}+y^{2}=25$ and $x$ moves at $2$ centimetres
a second, differentiating in time gives $2x\dot x+2y\dot y=0$, so at $x=3$
with $y=4$ the vertical rate is $-1.5$ centimetres a second.

The largest modern instance is automatic differentiation. Training a neural
network computes the derivative of one scalar loss with respect to millions
of parameters, and reverse-mode differentiation does it by applying the
chain rule along the computation graph, one multiplication per edge. The
cost stays a small multiple of the cost of evaluating the function, whatever
the number of parameters. That economy belongs to the rule, not to the
hardware.

### The connections

**[050](#w050)** supplies the object the rule manipulates: the derivative as
a limit of a difference quotient, which is what makes a product of two such
limits meaningful. **[057](#w057)** is the several-variable form, where the
multipliers become matrices and the product becomes matrix multiplication.
**[054](#w054)** uses the rule to differentiate composite functions whose
expansions are then collected, which is how the Taylor series of
$\sin(x^{2})$ is computed from the series of the pieces.

### The reflection

The chain rule is remembered as a formula in which fractions cancel. It is a
theorem about approximations composing, and the difference shows exactly
where the shorthand fails: when the inner derivative vanishes, there is no
fraction left for the cancellation to act on.
