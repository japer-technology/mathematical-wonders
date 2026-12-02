---
id: '073'
slug: cauchy-integral-theorem
title: Cauchy integral theorem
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
  latex: \oint f(z)dz = 0
  source: ∮ f(z)dz = 0
  confidence: medium
  notes:
    - 'left in math mode as variables: dz'
symbols:
  - symbol: f
    meaning: a complex-valued function, assumed analytic on and inside the contour
    status: verified
  - symbol: z
    meaning: the complex variable of integration
    status: verified
  - symbol: dz
    meaning: the complex differential dx plus i dy, not an element of arc length
    status: verified
  - symbol: γ
    meaning: a closed contour in the complex plane, traversed once
    status: verified
  - symbol: ∮
    meaning: integration once around a closed contour
    status: verified
  - symbol: u, v
    meaning: the real and imaginary parts of f, used in the proof
    status: verified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: verified
connection: "a closed loop in the plane ↔ a vanishing integral"
payoff: "The law that circulation in the plane is created exactly at points where differentiability fails, and nowhere else"
connections:
  - '052'
  - '074'
  - '141'
sources:
  - cauchy1825
  - goursat1900
status: editorial-review
accessibility:
  spoken: The integral of f of z, with respect to z, once around a closed contour is zero, provided f is differentiable at every point inside and on the contour.
  equations:
    - alt: The contour integral of f equals the contour integral of u dx minus v dy plus i times the contour integral of v dx plus u dy, and each of the two real integrals becomes an area integral whose integrand is one of the Cauchy-Riemann expressions.
      note: converts the complex contour integral into two real line integrals before applying Green’s theorem
  status: auto
editorial:
  imported: false
  word_count: 1146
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
    - the proof given is the Green’s theorem route, which assumes continuous partial derivatives; Goursat’s removal of that hypothesis is described but not proved
    - the multiply connected version is stated without a diagram or a full proof
    - spoken descriptions are machine-authored and need review by a screen-reader user
    - "verified 2026-11-27: the first general form was communicated in the 1825 memoir (an earlier partial communication dates to 1814, secondary account); Goursat's paper at Transactions of the AMS 1 (1900), 14-16 confirmed; bib addition proposed to complete the page range for goursat1900"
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

Choose a polynomial and integrate it once around a closed loop in the plane. The
answer is zero, exactly, whatever the polynomial and whatever the loop. This is
not the cancellation of a lucky symmetry; it holds for every contour and every
degree. It fails when differentiability fails somewhere inside the loop, or when
the region has a hole the loop cannot shrink past. The simplest failure is the
most important one: the integral of $1/z$ around the unit circle is $2\pi i$,
not zero, and the only thing special about that integrand is the single point
where it is undefined. Circulation in the complex plane is created at the
points where a function has no derivative, and nowhere else.

### The expression

The display is a vanishing theorem: for a function $f$ analytic in a domain
containing a closed contour $\gamma$ and its interior, the integral of $f$ along
$\gamma$ is zero. It is an identity in that its right-hand side never varies,
and a theorem in that the equality depends on hypotheses.

Those hypotheses deserve separate statement. The contour must be closed, so that
its endpoint is its starting point, and it must lie where $f$ is differentiable
at every point. For the version that speaks of the interior, the contour should
be simple, without self-crossings, and taken anticlockwise; the orientation only
matters for bookkeeping, since the answer is zero either way. When the domain
has holes, a modified statement survives: the integral around the outer boundary
equals the sum of the integrals around the holes, all taken in the same sense.

### The meaning

The theorem says that the integral of an analytic function depends on the
endpoints of the path and not on the path. That is the complex version of a
familiar fact about gradients: a line integral of a conservative field around a
loop vanishes because the field is the derivative of a potential. Here the
potential is a complex primitive $F$ with $F'=f$, and the integral along any
path from $p$ to $q$ is $F(q)-F(p)$.

Path independence is a strong demand. In the real plane, a field $P\,dx+Q\,dy$
has it exactly when $P_y=Q_x$, and that condition is a genuine restriction.
Analyticity supplies the same two conditions through the Cauchy–Riemann
equations, one for the real part of $f\,dz$ and one for the imaginary part, which
is why the hypothesis does so much work.

### The symbols

$f$ is the integrand, a complex-valued function of the complex variable $z$. The
symbol $dz$ means $dx+i\,dy$; it is not a length element, and $\oint f(z)\,|dz|$
would be a different integral with different answers. $\gamma$ names the
contour, and the circle on the integral sign records that the path is closed.
“Analytic” means differentiable throughout an open set, and “simply connected”
means the domain has no holes, so every loop inside it can be shrunk to a
point.

### The discovery

Cauchy proved a first version in the 1820s, for integrals around rectangles, at
a time when complex integration was still assembled from real techniques. The
general contour form, and the weakening of the differentiability hypothesis,
took decades. Goursat’s proof removed the assumption that the derivative is
continuous, which Cauchy had made, and the result stopped being a calculation
trick and became the founding theorem of a subject.

The name on a theorem usually marks the person who made it unavoidable rather
than the only person who found it, and this case is no exception. The paragraph
is unverified pending a check against the recorded works.

### The insight

Two arguments explain the vanishing, and they are the same argument in different
clothes. The first is Green’s theorem: writing $f=u+iv$ turns the contour
integral into two real line integrals, and Green’s theorem turns each into an
area integral whose integrand is one of the Cauchy–Riemann expressions. The
second is the primitive: on a simply connected domain $f$ has an antiderivative,
and the fundamental theorem of calculus finishes the job.

Both routes locate the same obstruction. On an annulus, $1/z$ has no
single-valued primitive, because the candidate primitive is the logarithm and
the logarithm cannot be defined continuously around the hole. The integral
around the hole measures exactly that failure. The theorem is therefore
topological in content, even though its hypotheses are analytic.

### The demonstration

Write $f=u+iv$ and $dz=dx+i\,dy$. Multiplying out,

$$
\oint_\gamma f\,dz=\oint_\gamma (u\,dx-v\,dy)+i\oint_\gamma(v\,dx+u\,dy).
$$

Green’s theorem turns a line integral around a positively oriented simple contour
into an area integral over the region $R$ inside it, with
$\oint P\,dx+Q\,dy=\iint_R(Q_x-P_y)\,dA$. Apply it to the real part with $P=u$
and $Q=-v$: the integrand becomes $-v_x-u_y$, which is zero by the second
Cauchy–Riemann equation. Apply it to the imaginary part with $P=v$ and $Q=u$:
the integrand becomes $u_x-v_y$, zero by the first. Both terms vanish, so the
integral does.

A direct computation confirms the result for a polynomial. On the unit circle
put $z=e^{it}$, so that $dz=ie^{it}dt$ and $z^2\,dz=ie^{3it}dt$. Then
$\oint z^2\,dz=\int_0^{2\pi}ie^{3it}dt=\left[e^{3it}/3\right]_0^{2\pi}=0$,
because $e^{6\pi i}=1$.

Now change the integrand to $1/z$ and keep the circle. The same substitution
gives $dz/z=i\,dt$, so the integral is $\int_0^{2\pi}i\,dt=2\pi i$. Nothing about
the contour has changed; the integrand has acquired a singularity at the centre,
and with it a nonzero integral. The same computation with $\bar z$ also gives
$2\pi i$: conjugation is smooth as a map of the plane, but it is not analytic.

### The significance

The theorem makes the rest of the subject possible. The Cauchy integral formula
is proved by applying it to a quotient whose singularity has been removed; the
deformation of contours, which lets an integral be moved off a difficult path
onto a convenient one, is the same statement read backwards; and the residue
theorem is what remains when the singularities cannot be removed. Every later
result in this part of the book descends from this vanishing.

It also changes what counts as a proof. Before it, complex integrals were
computed by parametrising; after it, they are computed by knowing where the
integrand fails to be analytic. That is where complex analysis becomes a subject
with methods of its own.

### The connections

**[052](#w052)**, the fundamental theorem of calculus, is the one-dimensional
ancestor: the integral of a derivative depends only on the endpoints.
**[074](#w074)**, the Cauchy integral formula, is this theorem applied to
$(f(z)-f(a))/(z-a)$, a quotient that becomes analytic once the removable
singularity at $a$ is filled in. **[141](#w141)**, the generalised Stokes
theorem, is the modern form of the boundary-to-interior relation that Green’s
theorem supplies here in two dimensions.

### The reflection

The theorem does not say that closed integrals are uninteresting. It says that
in a region where a function is differentiable and every loop can be shrunk to a
point, a closed integral has nothing to report. Everything interesting is a
report of an obstruction, and the size of the report is the size of the
obstruction.
