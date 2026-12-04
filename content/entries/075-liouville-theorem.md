---
id: '075'
slug: liouville-theorem
title: Liouville’s theorem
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
  latex: 'f\ \text{entire and bounded}\ \Rightarrow\ f\ \text{constant}'
  source: bounded entire ⇒ constant
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: f
    meaning: a function analytic at every point of the complex plane, that is, entire
    status: verified
  - symbol: z
    meaning: the complex argument of f
    status: verified
  - symbol: M
    meaning: a real bound such that the modulus of f never exceeds M anywhere
    status: verified
  - symbol: ℂ
    meaning: the complex plane, the domain on which an entire function is defined
    status: verified
  - symbol: a
    meaning: the point at which the derivative is estimated in the proof
    status: verified
  - symbol: r
    meaning: the radius of a circle around a, free to be as large as one likes
    status: verified
  - symbol: M(r)
    meaning: the maximum of the modulus of f on the circle of radius r about a
    status: verified
  - symbol: p
    meaning: a polynomial, in the application to the fundamental theorem of algebra
    status: verified
connection: "a bound on size ↔ the impossibility of variation"
payoff: "The contrast with the real line: the bounded sine has no analytic counterpart in the plane, so bounded variation is impossible there"
connections:
  - '019'
  - '074'
  - '080'
sources:
  - ahlfors1979
  - liouville1847
status: editorial-review
accessibility:
  spoken: A function that is differentiable at every point of the complex plane and whose modulus is bounded there by some fixed number must be constant.
  equations:
    - alt: The modulus of the derivative of f at a is at most M divided by r, because the circle of radius r has length two pi r and the squared denominator has size r squared.
      note: the estimate from Cauchy’s differentiation formula that drives the proof
  status: auto
editorial:
  imported: false
  word_count: 1231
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
    - checked in verification wave - the 1840s dating rests on Liouville’s 1847 lectures on doubly periodic functions and on Cauchy’s 1844 publication of the general theorem (C. R. Acad. Sci. Paris, 19, 1377-1384); claims c1-c4 were verified against Ahlfors 1979 (bounded entire functions, Cauchy’s estimate, the fundamental theorem of algebra corollary, the extended-plane reading) and the demonstration’s arithmetic was recomputed independently
    - the body still says the points z equal plus or minus 2 i are the two points where p vanishes, but p(z) equals z squared plus one vanishes at z equal plus or minus i; the editor must correct this sentence
    - the proof sketch still uses the differentiation formula without deriving it, and the connected-domain step is asserted; independent mathematical review remains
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

The complex plane is crowded with entire functions: every polynomial, the
exponential, the sine, the cosine. Every one of them grows without bound. The
theorem says this is not a coincidence of the examples but a law: an entire
function that stays inside some disk cannot move at all. On the real line the
statement is false, because the sine is bounded, differentiable everywhere and
not constant. Something about two dimensions forbids the combination. A bounded
analytic function on the plane has nowhere to put a variation.

### The expression

This wonder is a proposition, not an equation: bounded and entire implies
constant. Spelled out, it quantifies over functions. For every $f$ analytic on
the whole of $\mathbb{C}$, if there is a real number $M$ with $|f(z)|\le M$ for
every $z$, then $f(z_1)=f(z_2)$ for all $z_1$ and $z_2$.

Three parts of the statement carry weight. The bound is on the modulus, so it
constrains size in every direction at once. It is uniform: a single $M$ serves
the entire plane. And “entire” means differentiable at every point of
$\mathbb{C}$, not merely on some disk. On the unit disk the function $f(z)=z$ is
bounded and not constant, so the third condition cannot be relaxed.

### The meaning

Boundedness is a global constraint, and analyticity propagates local
information. Together they leave nothing to vary. The picture to hold is a
derivative estimate that improves as the circle grows: the value at the centre
of a circle is fixed, but the derivative at the centre is bounded by the maximum
on the circle divided by the radius. Enlarging the circle does not move the
centre, and it makes the bound smaller. Draw the circle far enough out and the
derivative is squeezed to zero.

So the theorem is not really about size. It is about the absence of a boundary.
An entire function has no edge at which a bounded function could stop being
bounded, and the plane supplies circles of every radius to test it against.

### The symbols

$f$ is the entire function, $z$ its complex argument, $M$ the bound on its
modulus. $\mathbb{C}$ is the complex plane, and “entire” means analytic on all of
it. In the proof, $a$ is the point where the derivative is estimated, $r$ is the
radius of a circle around $a$, and $M(r)$ is the maximum of $|f|$ on that
circle. In the application to algebra, $p$ names a polynomial.

### The discovery

The name is a historical accident of the useful kind. Joseph Liouville used the
result in lectures in the 1840s to show that a doubly periodic function with no
poles must be constant, and the association stuck. The proof, though, is a short
step from Cauchy’s integral formula, and the estimate at its heart was Cauchy’s;
some older texts call the statement Cauchy’s theorem on entire functions.

The content was available before the name; the name records the use that made
it famous. The account was checked against the recorded works on 2026-11-27:
Cauchy published the general bounded-entire proof in 1844 (Comptes rendus 19,
1377–1384), and Liouville stated the result in his 1847 lectures.

### The insight

The theorem sits in one inequality: for every $r>0$, $|f'(a)|\le M/r$. The
mechanism is a competition between two rates. The contour has length $2\pi r$,
so it grows linearly with $r$. The kernel $(z-a)^{-2}$ has modulus $r^{-2}$ on
that contour, so it shrinks quadratically. The product shrinks like $1/r$. Since
$M$ is fixed and $r$ is free, the bound can be made as small as one likes.

That is the single idea: freedom to choose the radius converts a finite bound
into an equality with zero. Nothing about the particular function is used beyond
its size, which is why the conclusion is so strong and so easy to apply.

### The demonstration

Start from the differentiation formula and estimate. On the circle $|z-a|=r$ the
denominator has modulus $r^2$ and the numerator is bounded by $M$, so

$$
|f'(a)|=\left|\frac{1}{2\pi i}\oint_{|z-a|=r}\frac{f(z)}{(z-a)^2}\,dz\right|
\le\frac{1}{2\pi}\cdot M\cdot\frac{2\pi r}{r^2}=\frac{M}{r}.
$$

Let $r$ grow without bound. The right-hand side tends to zero while the
left-hand side does not depend on $r$, so $f'(a)=0$. Since $a$ was arbitrary and
$\mathbb{C}$ is connected, $f$ is constant.

A concrete case shows the estimate is loose rather than empty. For $f(z)=z^3$
and $a=1$, take $r=2$. The maximum of $|z^3|$ on $|z-1|=2$ is $27$, attained at
$z=3$, so the inequality gives $|f'(1)|\le27/2=13.5$. The true value is $3$. The
bound is generous at a fixed radius; its power comes from letting the radius
grow, which a bounded function does not permit, and which for $z^3$ would give a
bound growing like $r^2$ that constrains nothing.

The standard application is the fundamental theorem of algebra. Suppose a
nonconstant polynomial $p$ has no zero. Then $1/p$ is analytic everywhere,
because the denominator never vanishes. As $|z|\to\infty$ the modulus $|p(z)|$
tends to infinity, so $1/p$ tends to zero and is therefore bounded. Liouville
makes it constant, which makes $p$ constant, contradicting the supposition.
Hence $p$ has a zero. Dividing by $z-z_0$ and repeating the argument gives a
full factorisation into linear terms, counted with multiplicity.

For $p(z)=z^2+1$ the bound is easy to see. On $|z|=2$ the modulus $|z^2+1|$ is
at least $3$, so $|1/p|\le1/3$, and the value $1/3$ is attained at $z=\pm2i$.
Those are exactly the two points where $p$ vanishes, and the supposition denies
that they exist. The contradiction is localised at the points that were ruled
out.

### The significance

The fundamental theorem of algebra is the immediate prize: a statement about
polynomials, proved by an argument about bounded analytic functions. Beyond it,
the theorem classifies growth. Picard’s little theorem sharpens the conclusion,
since a nonconstant entire function takes every complex value with at most one
exception, so the exponential misses only zero. The same circle of ideas leads
to the classification of entire functions by order and type, which is how the
growth of the zeta function is controlled.

It also answers a question not often asked. Which functions can be bounded on
the whole plane? Only the constants. Every nonconstant entire
function escapes every disk, and the rate at which it escapes is a precise
measure of how wild it is.

### The connections

**[019](#w019)**, the fundamental theorem of algebra, is proved here in a few
lines. **[074](#w074)**, the Cauchy integral formula, supplies the derivative
estimate on which the proof rests. **[080](#w080)**, Picard’s theorem, is the
sharpening: boundedness is replaced by the far weaker condition of omitting two
values.

### The reflection

A bounded entire function extends over the point at infinity, and a function
analytic on the whole Riemann sphere is constant by the maximum modulus
principle. Read that way, the theorem is not a surprise about derivatives. It is
a statement about the shape of the domain: the plane, closed up, has no boundary
left for a bounded function to approach.
