---
id: '054'
slug: taylor-theorem
title: Taylor’s theorem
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
  latex: f(x)=\sum f^{(n)}(a)(x-a)^{n}/n! + \text{remainder}
  source: f(x)=Σ f⁽ⁿ⁾(a)(x-a)ⁿ/n! + remainder
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
- symbol: f
  meaning: the function being expanded, differentiable one more time than the degree of the polynomial
  status: unverified
- symbol: x
  meaning: the point where the function is evaluated and where the remainder is taken
  status: unverified
- symbol: a
  meaning: the centre of the expansion, the point where the derivatives are computed
  status: unverified
- symbol: n
  meaning: the summation index in the canonical expression, running over the derivatives used
  status: unverified
- symbol: k
  meaning: the summation index used in the body, running from zero to the degree N
  status: unverified
- symbol: f^{(k)}
  meaning: the k-th derivative of f, evaluated at a in the polynomial terms
  status: unverified
- symbol: k!
  meaning: the factorial of k, the product of the integers from one to k
  status: unverified
- symbol: R_N
  meaning: the remainder after the polynomial of degree N, the difference between f and that polynomial
  status: unverified
- symbol: ξ
  meaning: an unspecified point between a and x at which the highest derivative in the remainder is evaluated
  status: unverified
connection: "derivatives at one point ↔ the shape of the function nearby"
payoff: "The repeated-Rolle argument that attaches a provable error bound to every truncated polynomial approximation"
connections:
- '052'
- '055'
- '063'
sources: []
status: editorial-review
accessibility:
  spoken: f of x equals the sum over n of the n-th derivative of f at a times x minus a to the n, divided by n factorial, plus a remainder.
  equations:
  - alt: e equals one plus one plus one half plus one sixth plus the remainder after the cubic polynomial, and the size of that remainder is at most e divided by twenty-four.
    note: the cubic expansion of the exponential at one, with its Lagrange error bound
  equations:
    - alt: "The worked Taylor estimate: e equals one plus one plus one half plus one sixth plus the remainder R three, and the absolute value of R three is at most e over twenty-four, about zero point one one three three."
  status: auto
editorial:
  imported: false
  word_count: 1247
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
  - Cauchy’s remainder form appears in his Leçons sur le calcul différentiel (1829), verified; a bib entry is recorded (added 2026-11-27)
  - the claim that the series named after Maclaurin was known to earlier writers needs a history-of-mathematics source
  - the demonstration uses two analytic functions, so the non-analytic example in the insight is asserted rather than computed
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

Four decimal places of the sine come almost free. Take $0.3$, subtract
$0.3^{3}/6$, and the result is $0.29550$, against a true value of
$0.2955202$. The polynomial was not fitted to a table; it was assembled from
the derivatives of the sine at zero. Taylor’s theorem says that the
derivatives at one point determine the function near it, and it says exactly
how much accuracy is lost when the polynomial stops. The second half is what
turns an approximation into a calculation.

### The expression

The expression is mixed, and its kind matters: it is an identity only while
the remainder is carried. Without it, the expansion is an approximation
whose error has to be bounded by other means.

The sum collects the derivatives of $f$ at the centre $a$, each multiplied
by the corresponding power of $x-a$ and divided by a factorial. The
polynomial part is the Taylor polynomial of degree $N$. The word
“remainder” stands for the difference between $f(x)$ and that polynomial,
and it has several standard forms: Lagrange’s, which evaluates the
$(N+1)$-th derivative at an unknown point $\xi$ between $a$ and $x$;
Cauchy’s; and the integral form, which comes from the fundamental theorem of
calculus. The hypothesis is that $f$ is differentiable $N+1$ times on an
interval containing both points.

### The meaning

The derivatives at a point are a complete local description of a function,
to any finite order. Among polynomials of degree at most $N$, exactly one
has the same derivatives as $f$ at $a$ up to order $N$, and the expansion
displays it. Each matched derivative removes one order of error: the
difference between $f$ and the polynomial vanishes faster than $(x-a)^{N}$.

The remainder measures what the $(N+1)$-th derivative does between $a$ and
$x$. It is the price of truncation, and it is where the theorem’s content
sits.

### The symbols

$f$ is the function, and $x$ the point where it is evaluated. $a$ is the
centre, the point whose derivatives are used. The index $n$ in the canonical
expression, and $k$ in the body, runs from zero to the degree $N$. $f^{(k)}$
is the $k$-th derivative, computed at $a$ in the polynomial terms and at
$\xi$ in the Lagrange remainder. $k!$ is the factorial of $k$. $R_N$ is the
remainder, and $\xi$ is the unspecified point, strictly between $a$ and $x$,
where the highest derivative is sampled. The front-matter table records
these.

### The discovery

Taylor published the expansion in the Methodus incrementorum directa et
inversa of 1715, as a tool for finite differences rather than for
approximation. The series that carries Maclaurin’s name appeared in his
Treatise of Fluxions of 1742, though the cases were known earlier to Newton
and to Gregory; the naming records a textbook’s influence rather than a
discovery.

The remainder has the more interesting history. Lagrange gave one form in
1797 and tried to build the calculus on it. Cauchy gave another in the
1820s, and the integral form follows directly from the fundamental theorem.
For a century the series was used before anyone could say when it converges
to the function it came from. The dates and attributions here need checking
against the sources.

### The insight

Matching derivatives forces the polynomial. Suppose $P$ has degree at most
$N$ and satisfies $P^{(k)}(a)=f^{(k)}(a)$ for every $k$ up to $N$. Then the
coefficients are forced: the $k$-th derivative of $P$ at $a$ is $k!$ times
the coefficient of $(x-a)^{k}$, and nothing else survives.

Now let $R=f-P$. Then $R$ and its first $N$ derivatives vanish at $a$.
Rolle’s theorem applied to $R$ gives a zero of $R'$; that point and $a$ are
two zeros of $R'$, so Rolle applies again, and after $N+1$ steps there is a
point $\xi$ with $R^{(N+1)}(\xi)=0$. Since $P$ has degree $N$, its
$(N+1)$-th derivative is zero, so $f^{(N+1)}(\xi)=0$. Integrating back
$N+1$ times recovers $R$ and yields the Lagrange form; that integration is
the step needing care.

Smoothness does not guarantee that the remainder tends to zero. The function
that equals $e^{-1/x^{2}}$ away from the origin and $0$ at it has every
derivative equal to $0$ at the origin, so each of its Taylor polynomials is
the zero polynomial, while the function is positive at every other point.
Every derivative exists and the series converges; it converges to the wrong
function.

### The demonstration

Expand $e^{x}$ at $a=0$ and stop at degree three. At $x=1$ the polynomial
gives $1+1+1/2+1/6=8/3=2.6667$, against $e=2.71828$, an error of $0.0516$.
The Lagrange remainder bounds it by $e^{\xi}/4!$ with $\xi$ between $0$ and
$1$, so

$$
e=1+1+\frac{1}{2}+\frac{1}{6}+R_{3},\qquad |R_{3}|\le\frac{e}{24}=0.1133 .
$$

The bound is loose by a factor of two, as worst-case bounds are. At $x=0.5$
the same cubic gives $1.6458333$ against $e^{0.5}=1.6487213$, an error of
$0.002888$, with the bound $0.004294$; halving the distance cut the error
eighteenfold, close to the fourth power the degree predicts.

The sine behaves the same way with alternating signs. At $0.3$ the cubic
gives $0.2955$ and the true value is $0.295520207$, an error of
$2.02\times10^{-5}$; the Lagrange bound is $0.3^{5}/120=2.025\times10^{-5}$.
Here the bound is sharp to three significant figures.

Unlike the exponential, a Taylor series need not converge to its function.
The expansion of $1/(1-x)$ at $a=0$ is $1+x+x^{2}+\cdots$, which at $x=2$
gives $1+2+4+8+\cdots$, a divergent series, although the function has the
value $-1$ there. The remainder does not tend to zero outside the radius of
convergence, and no rearrangement of the terms repairs it.

### The significance

Numerical libraries evaluate sines, exponentials and logarithms with
polynomials of this shape, after reducing the argument to a short interval
where a low degree suffices. The remainder bound is the accuracy guarantee
that comes with the routine; without it a library could report digits but
not an error.

Physics uses the first term and then the second. The small-angle
approximation $\sin\theta\approx\theta$ has error $\theta^{3}/6$, and the
cubic term is what makes a pendulum’s period depend on its amplitude rather
than on length alone.

Iterative methods use the expansion as a local model. Newton’s method is
Taylor’s theorem to first order, and its quadratic convergence comes from
the second-order term that the linear model ignores.

### The connections

**[052](#w052)** supplies the integral form of the remainder, which converts
the difference between function and polynomial into an integral of the next
derivative. **[055](#w055)** is the expansion stopped at first order: the
tangent that Newton’s method follows is the degree-one Taylor polynomial, and
the quadratic error term governs the convergence rate.
**[063](#w063)** obtains its correction terms from expansions of this kind,
applied to $\log(1+x)$ and summed over the integers.

### The reflection

A Taylor polynomial is what remains of a function when only its behaviour at
one point is kept. The theorem prices what was thrown away, and the price is
what makes the polynomial usable: an approximation with a bound is a
calculation, while an approximation without one is a hope.
