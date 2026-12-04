---
id: '062'
slug: gamma-function
title: Gamma function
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
  latex: \Gamma (z)=\int _{0}\infty t^{z-1}e^{-t}dt
  source: Γ(z)=∫₀∞ t^{z-1}e^{-t}dt
  confidence: medium
  notes:
  - 'left in math mode as variables: dt'
symbols:
  - symbol: Γ
    meaning: the gamma function, capital gamma, distinct from the Euler–Mascheroni constant
    status: unverified
  - symbol: z
    meaning: the complex argument of the gamma function
    status: unverified
  - symbol: t
    meaning: the positive real variable of integration in the defining integral
    status: unverified
  - symbol: e
    meaning: the base of the natural logarithm, approximately 2.71828
    status: unverified
  - symbol: n
    meaning: a positive integer, indexing the factorial values that the function reproduces
    status: unverified
  - symbol: Re(z)
    meaning: the real part of the complex number z, which must exceed zero for the integral to converge
    status: unverified
connection: "a count of arrangements ↔ a smooth function of a continuous argument"
payoff: "The proof that factorial has a unique smooth extension, whose values already sit inside probability and the zeta function"
connections:
  - '056'
  - '063'
  - '091'
sources: []
status: editorial-review
accessibility:
  spoken: Capital gamma of z equals the integral from zero to infinity of t to the power z minus one, times e to the power minus t, with respect to t.
  equations:
    - alt: Gamma of z plus one equals the integral from zero to infinity of t to the power z times e to the power minus t, which equals minus t to the power z times e to the power minus t evaluated between zero and infinity, plus z times the integral from zero to infinity of t to the power z minus one times e to the power minus t, and that is z times gamma of z.
      note: integration by parts, giving the recursion
    - alt: Gamma of one half equals the integral from zero to infinity of t to the power minus one half times e to the power minus t, which after the substitution t equals u squared becomes twice the integral from zero to infinity of e to the power minus u squared, and that equals the square root of pi.
      note: the half-integer evaluation
  status: auto
editorial:
  imported: false
  word_count: 1260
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
    - the letter gamma and the shift are credited to Legendre on the strength of Cajori's account (Exercices de calcul intégral, 1811, p. 277); the bibliography entry (key legendre1811, added 2026-11-27) is recorded
    - the Weierstrass product form is verified (Über die Theorie der analytischen Facultäten, Crelle 51, 1856), and the Bohr–Mollerup theorem is verified (Bohr and Mollerup, Lærebog i matematisk Analyse, vol. III, 1922, pp. 149–164); bibliography entries (keys weierstrass1856, bohr1922 added 2026-11-27)
    - the Euler–Goldbach letters of October 1729 have been checked only through secondary accounts; the published correspondence itself has not been consulted
    - the last step of the half-integer evaluation cites the Gaussian integral without deriving it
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

Ask what $3.5!$ should mean and the question looks like a category error. A
factorial counts arrangements of a whole number of objects, and there is no half
of an arrangement. Yet one function agrees with the factorial at every integer,
stays smooth wherever it is defined, takes the value $11.6317\ldots$ at $4.5$,
and returns $\sqrt{\pi}$ at $1/2$.

What makes the answer worth an entry is that it is not a convention. The
extension is not a curve drawn through the points $(n,n!)$; it is an integral
whose recursion is built into its structure, and a theorem says no other
extension of the factorial is both smooth and log-convex. The interpolation is
forced.

### The expression

The displayed formula is a definition, and it holds where the integral
converges: for complex $z$ with $\operatorname{Re}(z)>0$. It presents $\Gamma$
as an integral over the positive half-line of a product, one factor growing near
zero and one decaying at infinity.

The exponent $z-1$ rather than $z$ is a choice, and it is the choice that makes
$\Gamma(n)=(n-1)!$ instead of $n!$. With it, $\Gamma(1)=1$, since
$\int_0^\infty e^{-t}dt=1$, and integration by parts turns $z\Gamma(z)$ into
$\Gamma(z+1)$.
Where the integral diverges — the rest of the plane — the function is continued
by that recursion, and the continuation has simple poles at $0,-1,-2,\ldots$.

### The meaning

The two factors do separate jobs. $t^{z-1}$ is large near zero when
$\operatorname{Re}(z)<1$ and small when $\operatorname{Re}(z)>1$, while $e^{-t}$
supplies decay at infinity whatever $z$ is. Their product is integrable exactly
on the right half-plane, and the line $\operatorname{Re}(z)=0$ is where behaviour
near zero stops being tame.

Read as a family of integrals, $\Gamma$ deforms the factorial continuously. Read
as a function, it is the log-convex solution of the recursion, so the curve
through the factorial points is not one choice among many. The readings agree
because the integral is itself log-convex in $z$, which follows from Hölder’s
inequality.

### The symbols

$\Gamma$ is the function being defined: capital gamma, and not the
Euler–Mascheroni constant $\gamma$. $z$ is a complex argument, defined by the
integral when $\operatorname{Re}(z)>0$ and by the recursion elsewhere. $t$ is the
real variable of integration, running from $0$ to $\infty$, and $dt$ closes the
integral. The lower limit is a limit rather than an evaluation: when
$\operatorname{Re}(z)<1$ the integrand blows up at $0$, and the integral is
improper. The front-matter table gives each symbol with this reading.

### The discovery

Euler found the interpolation in 1729, in letters to Goldbach, and his route was
a product rather than an integral: he looked for a function agreeing with $n!$
at the integers and found one as an infinite product, which rearranges into the
integral above. The letter $\Gamma$ and the shift built into it are usually
credited to Legendre, early in the nineteenth century. Gauss, working at the
same time, used a function $\Pi$ with $\Pi(n)=n!$ and so avoided the shift, and
Weierstrass later gave a product that makes the poles explicit. The chronology of
the notation was checked against the recorded works on 2026-11-27 and stands.

### The insight

Integration by parts is the whole mechanism. Compute $\Gamma(z+1)$ and let the
derivative fall on $t^{z}$ rather than on $e^{-t}$: the boundary terms vanish at
both ends when $\operatorname{Re}(z)>0$, and what survives is $z$ times the
integral for $\Gamma(z)$. The recursion is not imposed on the integral from
outside; it is what the integral does.

That leaves uniqueness. The recursion alone allows many interpolations, since
any function of period one equal to $1$ at the integers can be multiplied in.
Log-convexity removes the freedom: the Bohr–Mollerup theorem states that a
log-convex $f$ on the positive reals with $f(1)=1$ and $f(x+1)=xf(x)$ is
$\Gamma$. The integral is one presentation of a function pinned down by three
properties.

### The demonstration

Three evaluations, all exact.

First, $\Gamma(1)=\int_0^\infty e^{-t}dt=1$.

Second, the recursion. For $\operatorname{Re}(z)>0$,

$$
\Gamma(z+1)=\int_0^\infty t^{z}e^{-t}\,dt
=\Bigl[-t^{z}e^{-t}\Bigr]_0^\infty+z\int_0^\infty t^{z-1}e^{-t}\,dt=z\Gamma(z),
$$

where the bracket vanishes at the upper end because $e^{-t}$ outruns every power,
and at the lower end because $\operatorname{Re}(z)>0$. Induction does the rest:
$\Gamma(1)=1=0!$, and if $\Gamma(n)=(n-1)!$ then
$\Gamma(n+1)=n\Gamma(n)=n!$. The integral therefore reproduces every factorial.

Third, the half-integer. Substitute $t=u^2$, so that $dt=2u\,du$:

$$
\Gamma\Bigl(\tfrac12\Bigr)=\int_0^\infty t^{-1/2}e^{-t}\,dt
=2\int_0^\infty e^{-u^2}du=\sqrt{\pi},
$$

the last step being the Gaussian integral. Numerically $2\int_0^{12}e^{-u^2}du$
is $1.7724539$ and $\sqrt{\pi}$ is $1.7724539$. With the recursion this gives
$\Gamma(4.5)=3.5\times2.5\times1.5\times0.5\times\sqrt{\pi}=11.6317284$, and
numerical quadrature of $\int_0^\infty t^{3.5}e^{-t}dt$ returns $11.6317284$ as
well.

The recursion also runs backwards, and that is where the poles come from.
Dividing it gives $\Gamma(z)=\Gamma(z+1)/z$. As $z\to0$ the numerator tends to
$\Gamma(1)=1$ while the denominator tends to $0$, so $\Gamma$ has a simple pole
at $0$ with residue $1$. Iterating, the formula
$\Gamma(z)=\Gamma(z+n+1)/\bigl(z(z+1)\cdots(z+n)\bigr)$ places a simple pole at
each of $0,-1,-2,\ldots$ and none anywhere else.

### The significance

The normalising constant of the normal density is $\sqrt{2\pi}$, which is
$\sqrt{2}$ times $\Gamma(1/2)$; the gamma and beta distributions are named for
integrals that reduce to this function; the chi-squared distribution with $k$
degrees of freedom has density proportional to $t^{k/2-1}e^{-t/2}$, the same
integrand after a rescaling. In number theory the completed zeta function
carries a factor $\Gamma(s/2)\pi^{-s/2}$, and that factor is what makes the
functional equation symmetric. In each case the function is not an extra
ingredient. It is an integral that was already in the problem, evaluated once
and named.

### The connections

**[056](#w056)** supplies the technique behind the recursion: one integration by
parts, with the boundary terms dying, is the whole derivation of
$\Gamma(z+1)=z\Gamma(z)$. **[063](#w063)** describes the growth of this same
function, and the $\sqrt{2\pi n}$ in Stirling’s formula is $\Gamma$ evaluated
near $1/2$ in disguise. **[091](#w091)** shows where $\Gamma$ enters number
theory: the completed zeta function multiplies $\zeta(s)$ by
$\Gamma(s/2)\pi^{-s/2}$ so that the functional equation joins $s$ to $1-s$
without stray factors.

### The reflection

A factorial is a count, and counts do not interpolate. What the gamma function
shows is that the recursion behind the count, not the count itself, is what
admits a smooth solution, and that log-convexity makes the solution unique. The
integral is one way to write that solution down, the product another, the
recursion a third. The value at $1/2$ is the test of whether the extension does
real work: no arrangement of half an object produces $\sqrt{\pi}$, but the
recursion and one Gaussian integral do.
