---
id: '079'
slug: analytic-continuation
title: Analytic continuation
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
- complex-numbers
- analysis
expression:
  kind: math
  latex: 'f|_{U}=g|_{U},\ U\ \text{open}\neq\varnothing\ \Rightarrow\ f=g'
  source: local analytic definition ⇒ potentially larger unique function
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: Ω
    meaning: the domain on which the functions are first defined, an open connected set
    status: unverified
  - symbol: f, g
    meaning: holomorphic functions on the domain, whose agreement on a set is at issue
    status: unverified
  - symbol: a
    meaning: the centre of the power series that defines the germ
    status: unverified
  - symbol: r
    meaning: the radius of convergence of that power series
    status: unverified
  - symbol: c_n
    meaning: the coefficient of the n-th power in the series, with n a non-negative integer
    status: unverified
  - symbol: γ
    meaning: a path along which the series is carried by repeated re-expansion
    status: unverified
  - symbol: z
    meaning: the complex variable in which the series and the continued function are evaluated
    status: unverified
connection: "a power series on a small disk ↔ the unique function it forces wherever it can reach"
payoff: "The lesson that divergence of a series is a fact about the formula, not about the function the formula names"
connections:
  - '071'
  - '062'
  - '093'
sources: []
status: editorial-review
accessibility:
  spoken: A function defined by a power series on one region can sometimes be extended to a larger region, and wherever the extension exists it is unique.
  equations:
    - alt: One over one minus z equals the sum over n of minus one to the power n plus one, times z minus two to the power n, valid when z minus two has modulus less than one.
      note: the re-expanded geometric series used in the first worked example
    - alt: Gamma of z plus one equals z times gamma of z, the functional equation that carries the gamma function past the region where its integral converges.
      note: the functional equation used in the second worked example
  status: auto
editorial:
  imported: false
  word_count: 1151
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
    - the 1860s dating of Weierstrass's Berlin lectures is verified against Bottazzini and Gray (2013); the lecture notes themselves and their later publication have not been consulted directly
    - the natural-boundary argument in the demonstration is a sketch and needs independent review (the root-of-unity argument re-derives correctly; the partial-sum values reproduce with fourteen terms)
    - the claim about analyticity in the S-matrix programme is a heuristic, not a theorem, and needs a source before it is stated more strongly
    - the value minus one twelfth for the continued zeta function is verified against Euler's E352; a bibliography entry (key euler1768 added 2026-11-27)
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

A power series converges inside a disk and diverges outside it. The divergence
is a fact about the formula, not about the function the formula names. The sum
of $z^{n}$ diverges at $z=2$, yet the function it represents near the origin
equals $-1$ there, and no other value is possible. Analytic continuation is
the passage from a formula with a small domain to the function that the
formula forces. The word “potentially” carries the difficulty: the extension
is unique wherever it exists, and does not always exist.

### The expression

The source line bundles two theorems of different character. The first is the
identity theorem: if $f$ and $g$ are holomorphic on $\Omega$ and agree on a
set with an accumulation point inside $\Omega$, they agree on all of $\Omega$.
That is the uniqueness half, and it has no exceptions.

The second half concerns existence. Given a power series at $a$ with radius
$r$, one may re-expand it at a nearby point, obtaining a new series whose
radius can reach past the old boundary. Repeating this along a path $\gamma$
carries the germ from $a$ to the end of the path. The process succeeds when
every re-expansion has positive radius and the path stays within the disks; it
can fail. So the proposition asserts that a local definition determines at
most one function on any larger region, and determines one exactly when the
carrying can be done.

### The meaning

A germ is a seed. Two formulas define the same function when they agree on an
overlap, so a holomorphic function is an equivalence class of power series
glued along paths, not a formula with a fixed domain.

When the region has a hole, the gluing can disagree with itself. Continuing
$\log z$ once around the origin returns $\log z+2\pi i$, not the value it
started from. Its honest home is therefore not a domain in the plane but a
surface spread over it, where the logarithm becomes single-valued.
Continuation is a covering phenomenon, and the value obtained depends on the
homotopy class of the path.

### The symbols

$\Omega$ is the domain on which the functions are first defined, an open
connected set. $f$ and $g$ are holomorphic functions on it. The point $a$ is
the centre of a power series and $r$ its radius of convergence; the
coefficients are written $c_n$, with $n$ a non-negative integer. $\gamma$ is
the path along which the series is carried, and $z$ is the variable.

### The discovery

Practice came long before theory. Euler extended the factorial to non-integers
in the late 1720s, and Riemann continued the zeta function in his 1859 paper,
each by a device suited to the single function in hand. The general theory
belongs to Weierstrass, whose Berlin lectures of the 1860s treated a function
as a power series together with all its continuations; they circulated in
students’ notes and were published much later. Riemann’s own approach, from
1851, was geometric, with the function living on a surface. The definite
article in “the analytic continuation” is thus a nineteenth-century
codification, and this paragraph is **unverified for publication** until those works have been checked in detail.

### The insight

The engine is one lemma: the zeros of a holomorphic function are isolated
unless the function is identically zero. Suppose $f$ vanishes at $a$ and is
not identically zero near $a$. Its Taylor series has a first non-zero
coefficient $c_m$, so $f(z)=(z-a)^{m}h(z)$ with $h$ holomorphic and
$h(a)=c_m\neq0$. By continuity $h$ is non-zero on a small disk, so $f$ has no
zero there except at $a$ itself.

Now let $f$ and $g$ agree on a set with an accumulation point in $\Omega$.
Their difference has zeros accumulating inside $\Omega$, so it cannot be a
non-zero holomorphic function, and it vanishes identically. Connectedness
finishes the argument: the set where two continuations agree is both open and
closed, hence all of $\Omega$ or nothing.

### The demonstration

Every value below can be checked by hand.

Take $f(z)=1/(1-z)$ near the origin. Its $n$-th derivative is
$n!/(1-z)^{n+1}$, so at $z=2$ the Taylor coefficients are
$f^{(n)}(2)/n!=(-1)^{n+1}$:

$$
\frac{1}{1-z}=\sum_{n\ge0}(-1)^{n+1}(z-2)^{n},\qquad |z-2|<1.
$$

The new disk reaches $z=5/2$, where the original series diverges. At that
point the new series is geometric with first term $-1$ and ratio $-1/2$, so it
sums to $-1/(1+1/2)=-2/3$, and the closed form gives $1/(1-5/2)=-2/3$. The
value outside the old disk was forced, and the re-expansion delivered it.

The gamma function shows the same mechanism carrying a definition far from
where it began. The integral $\Gamma(z)=\int_{0}^{\infty}t^{z-1}e^{-t}dt$
converges only for $\operatorname{Re}z>0$. The identity

$$
\Gamma(z+1)=z\Gamma(z)
$$

rearranges to $\Gamma(z)=\Gamma(z+1)/z$, which defines the function on
$\operatorname{Re}z>-1$ except at $z=0$; iterating extends it to the plane
minus the non-positive integers. At $z=-1/2$ the equation gives
$-2\Gamma(1/2)=-2\sqrt{\pi}\approx-3.545$, a value the integral cannot
produce, since $\int_{0}^{\infty}t^{-3/2}e^{-t}dt$ diverges at the lower
limit.

Continuation can also fail, and the failure is informative. Consider
$f(z)=\sum_{n\ge0}z^{2^{n}}$ in the unit disk and let $\omega$ be a root of
unity of order $2^{k}$. For every $n\ge k$ we have $\omega^{2^{n}}=1$, so on
the ray $z=r\omega$ the tail of the series is $\sum_{n\ge k}r^{2^{n}}$, a sum
of positive terms. Keeping $N$ terms and letting $r\to1^{-}$ makes their sum
tend to $N-k+1$, so $f(r\omega)$ is unbounded. Hence no continuation exists
past $\omega$. Such roots of unity are dense in the circle, so every arc of
the boundary contains a singular point: the unit circle is a natural boundary.
Partial sums at $\omega=e^{2\pi i/8}$ give $1.58$, $3.55$, $6.58$, $9.58$ at
$r=0.9$, $0.99$, $0.999$, $0.9999$.

### The significance

The first consequence is interpretive: $\zeta(-1)$ is $-1/12$ for the
continued function, not for the divergent sum $1+2+3+\cdots$, and conflating
them produces an error hard to unlearn. The second is structural: Riemann
surfaces exist because continuation is path-dependent, and the uniformisation
theorem then sorts those surfaces by their universal covers.

The gamma function is a third case. Calling it the continuous factorial
presupposes uniqueness, which the identity theorem supplies once a normalising
condition is fixed. In physics the same idea is used as a working heuristic:
scattering amplitudes are treated as analytic functions of complex energy, and
their singularities read as bound states and resonances. That programme is not
a theorem and has had mixed success.

### The connections

**[071](#w071)** treats the complex logarithm, the standard example of a
continuation that returns a different value when the path encircles the
origin. **[062](#w062)** defines the gamma function by an integral and needs
the functional equation to reach the rest of the plane. **[093](#w093)**
states the Riemann hypothesis about the zeros of $\zeta(s)$, whose defining
series converges only for $\operatorname{Re}s>1$; the zeros lie where only the
continuation exists.

### The reflection

The proposition is asymmetric. Uniqueness is unconditional; existence is not.
So “the analytic continuation” earns its definite article only where the
continuation exists, and where it fails, the failure is a property of the
boundary rather than a gap in technique.
