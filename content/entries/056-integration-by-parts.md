---
id: '056'
slug: integration-by-parts
title: Integration by parts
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
  latex: \int u dv = uv - \int v du
  source: ∫u dv = uv - ∫v du
  confidence: medium
  notes:
  - 'left in math mode as variables: du, dv, uv'
symbols:
  - symbol: u
    meaning: the factor whose derivative is taken in the rewritten integral
    status: unverified
  - symbol: v
    meaning: the factor whose derivative is integrated in the original integral
    status: unverified
  - symbol: du
    meaning: the differential of u, equal to u prime of x times dx
    status: unverified
  - symbol: dv
    meaning: the differential of v, so that the integral of dv is v itself
    status: unverified
  - symbol: uv
    meaning: the product of the two factors, evaluated at the two endpoints in the definite form
    status: unverified
  - symbol: a, b
    meaning: the lower and upper limits of the definite integral
    status: unverified
  - symbol: C
    meaning: the additive constant suppressed in the indefinite form
    status: unverified
connection: "the product rule ↔ the integral of a product"
connections:
  - '052'
  - '141'
  - '062'
sources: []
status: draft
accessibility:
  spoken: The integral of u with respect to v equals u times v minus the integral of v with respect to u, with the product evaluated at the endpoints when limits are present.
  equations:
    - alt: The definite integral from a to b of u of x times v prime of x equals u times v evaluated at b minus the same product evaluated at a, minus the integral from a to b of u prime of x times v of x.
      note: the definite form with its boundary term
    - alt: The integral from zero to pi of x times sine x equals minus x times cosine x evaluated between zero and pi, plus the integral from zero to pi of cosine x, which is pi plus zero, so pi.
      note: the worked example evaluates to pi
    - alt: The integral from zero to one of the natural logarithm of x equals x times the logarithm of x evaluated between zero and one minus the integral from zero to one of one, giving zero minus one, so minus one.
      note: an improper boundary term handled by a limit
  status: auto
editorial:
  imported: false
  word_count: 1144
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
  - the attribution of the integrated form to Leibniz’s papers of the 1680s, and the date at which the name entered English usage, await a check against the recorded works
  - the claim about Fourier coefficient decay and the weak-derivative definition needs independent mathematical review
  - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Differentiating a product is mechanical: two terms, no judgement required.
Integrating a product is a different matter, and many products of elementary
functions have no elementary antiderivative at all. Integration by parts is
the reliable bridge between the two facts. It is the product rule read
backwards, and its effect is to move a derivative from one factor onto the
other. That small manoeuvre lies behind the decay of Fourier coefficients, the
definition of a weak derivative, and the reduction formulas that fill integral
tables.

### The expression

The formula is an identity between indefinite integrals, valid up to an
additive constant. The definite version carries the limits and is the form
used in practice:

$$
\int_a^b u(x)v'(x)\,dx=\Bigl[u(x)v(x)\Bigr]_a^b-\int_a^b u'(x)v(x)\,dx.
$$

Both readings say the same thing. The left side integrates $u$ against the
change in $v$; the right side integrates $v$ against the change in $u$, with a
boundary term recording the difference. Nothing is assumed beyond continuous
differentiability on the interval, so the identity is available for every pair
of smooth functions. What it does not promise is that either side is
elementary. The rule relocates a difficulty; it does not remove one.

### The meaning

Think of the integral as a running total and the derivative as a rate. If $u$
is a price and $v$ a quantity, the integral of $u$ with respect to $v$ adds up
small changes in quantity valued at the current price. The boundary term is
the total value at the two ends, and the remaining integral corrects for the
fact that the price moved while the quantity changed. The identity says the
two accounts balance.

A discrete version makes the bookkeeping visible: summation by parts moves a
difference from one sequence to the other, leaves the product at the two ends,
and changes a sign in between.

### The symbols

$u$ and $v$ are functions of the integration variable, taken continuously
differentiable on the interval. $du$ and $dv$ are their differentials, so
$du=u'(x)\,dx$, and $\int u\,dv$ is shorthand for $\int u(x)v'(x)\,dx$ rather
than a new kind of integral. In the definite form, $[uv]_a^b$ means
$u(b)v(b)-u(a)v(a)$, with $a$ and $b$ the lower and upper limits. In the
indefinite form the additive constant $C$ is suppressed, because it cancels
between the two sides.

### The discovery

The product rule for differentials appears in Leibniz’s first published
account of the calculus, in 1684; the integrated form follows by summing, and
the boundary term is what the summation leaves behind. The rule then
circulated as a reduction technique rather than a named theorem, and the name
“integration by parts” is later than the formula.

Its discrete twin has an independent life. Niels Henrik Abel used summation by
parts in his 1826 work on the binomial series, and the technique carries his
name there. Euler and Maclaurin turned the same boundary accounting into a
quadrature formula in the 1730s. In each case the mathematics is the product
rule plus the fundamental theorem.

### The insight

A transpose is at work. On an interval, differentiation is not symmetric with
respect to the integral inner product: moving the derivative from $v$ to $u$
changes the sign and leaves a boundary term. Writing the inner product as
$\langle u,Dv\rangle$, the rule says
$\langle u,Dv\rangle=[uv]-\langle Du,v\rangle$. When both functions vanish at
the ends, the boundary term disappears and
$\langle u,Dv\rangle=-\langle Du,v\rangle$, so $D$ is skew-adjoint.

That explains the rule’s reach. Skew-adjointness lets a derivative be shifted
onto a test function, which is how a weak derivative is defined. It is what
makes Green’s identities and the divergence theorem work in higher dimensions.
And it is why a smooth periodic function has rapidly decaying Fourier
coefficients: each integration by parts moves a derivative onto the
oscillating exponential and divides by the frequency.

### The demonstration

Start from the product rule, $(uv)'=u'(x)v(x)+u(x)v'(x)$, and integrate over
the interval. The fundamental theorem turns the left side into the boundary
difference $u(b)v(b)-u(a)v(a)$, and rearranging the two remaining integrals
gives the formula. That is the whole proof. The content is in the choice of
factors.

Take $\int_0^\pi x\sin x\,dx$. Put $u=x$ and $dv=\sin x\,dx$, so that $du=dx$
and $v=-\cos x$. Then

$$
\int_0^\pi x\sin x\,dx=\Bigl[-x\cos x\Bigr]_0^\pi+\int_0^\pi\cos x\,dx=\pi+0=\pi.
$$

The boundary term is not a nuisance here: at $\pi$ it contributes $\pi$, at
$0$ nothing, and the remaining integral vanishes because $\cos x$ integrates
to $\sin x$, which is zero at both ends.

Choosing the factors the other way, $u=\sin x$ and $dv=x\,dx$, produces a term
in $x^2\cos x$ and an integral worse than the one started with. The rule is
valid in either direction; only one direction reduces the problem.

A boundary term that needs a limit appears in $\int_0^1\ln x\,dx$. Take
$u=\ln x$ and $dv=dx$, so that $v=x$. Then

$$
\int_0^1\ln x\,dx=\Bigl[x\ln x\Bigr]_0^1-\int_0^1 1\,dx=0-1=-1,
$$

where the lower end is read as the limit of $x\ln x$ as $x$ tends to zero,
which is zero. The integral is improper, and the rule survives the passage to
the limit because each piece has a limit separately.

### The significance

The most consequential use is in Fourier analysis. For a periodic function
with a continuous derivative, one integration by parts in the coefficient
integral produces a factor of $1/n$ and an integral of the derivative.
Repeating it shows that a function with $k$ continuous derivatives has
coefficients decaying like $n^{-k}$, so smoothness is readable from the size
of the coefficients.

The same identity defines the weak derivative: $f$ has weak derivative $g$
when the integral of $f\varphi'$ equals minus the integral of $g\varphi$ for
every smooth test function $\varphi$ vanishing at the boundary. Sobolev spaces
and the modern theory of partial differential equations rest on that
definition, which exists because the boundary term can be discarded.

In computation, Euler–Maclaurin turns the rule into a quadrature correction;
in probability, the same integration by parts against a Gaussian measure gives
Stein’s identity.

### The connections

**[052](#w052)** is the engine of the derivation: the fundamental theorem
converts the integral of $(uv)'$ into the boundary difference, and integration
by parts is that theorem applied to a product. **[141](#w141)** carries the
same accounting to manifolds, where the boundary term becomes an integral over
the boundary; the one-dimensional case is the formula here. **[062](#w062)**
uses the rule to derive the recurrence $\Gamma(z+1)=z\Gamma(z)$ from the
integral definition, which is how the gamma function earns its relation to the
factorial.

### The reflection

The formula earns its keep by being a choice rather than a computation. Every
application converts one integral into another and adds a boundary term;
whether that is progress depends on which factor becomes simpler under
differentiation. The procedure closes exactly when repeated differentiation of
$u$ eventually gives zero or returns $u$ up to a sign, which is why it settles
$\int x^ne^x\,dx$ and $\int e^x\sin x\,dx$ and makes no headway with
$\int e^{-x^2}\,dx$.
