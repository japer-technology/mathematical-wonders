---
id: '072'
slug: cauchy-riemann-equations
title: Cauchy–Riemann equations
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
  latex: u_{x}=v_{y}, u_{y}=-v_{x}
  source: uₓ=vᵧ, uᵧ=-vₓ
  confidence: high
  notes: []
symbols:
  - symbol: z
    meaning: the complex input, written as x plus i y
    status: unverified
  - symbol: f
    meaning: the complex-valued function being tested for differentiability
    status: unverified
  - symbol: u, v
    meaning: the real and imaginary parts of f, each a real-valued function of x and y
    status: unverified
  - symbol: x, y
    meaning: the real and imaginary coordinates of the complex input z
    status: unverified
  - symbol: u_x, u_y, v_x, v_y
    meaning: partial derivatives of u and v with respect to x and y
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
connection: "a rotation-and-scale map ↔ two partial differential equations"
connections:
  - '050'
  - '068'
  - '078'
sources: []
status: draft
accessibility:
  spoken: The partial derivative of u with respect to x equals the partial derivative of v with respect to y, and the partial derivative of u with respect to y equals minus the partial derivative of v with respect to x.
  equations:
    - alt: The matrix of partial derivatives of u and v has equal entries a on the diagonal and entries b and minus b off it, which is the shape of a rotation combined with a scaling.
      note: the Jacobian of a complex-differentiable map written in real coordinates
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - the converse direction is stated with its standard continuity hypothesis and is not proved in full here
    - the relative priority of d’Alembert, Euler, Cauchy and Riemann needs checking against primary sources
    - the harmonic-conjugate claim in the significance section needs an independent analysis review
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

A real function is differentiable when one limit exists. A complex function is
differentiable when a limit of the same shape exists, but the increment may
arrive from any direction in the plane, and the demand that every approach agree
costs most of the freedom one expects. The visible price is a pair of equations
relating four partial derivatives. The consequence is geometric: near a point
where the derivative is nonzero, a complex function can only rotate and rescale.
It cannot stretch one direction more than another. Two real functions, tied by
two equations, produce a map with the rigidity of a similarity.

### The expression

This is a pair of first-order partial differential equations, not a single
equation, and it serves as a criterion rather than as a quantity to compute.
Write $f(z)=u(x,y)+iv(x,y)$, separating the complex output into two real
functions of two real variables. The claim is that $u_x=v_y$ and $u_y=-v_x$ at a
point exactly when $f$ has a complex derivative there, provided the partial
derivatives exist and behave well near that point.

The qualification matters. Continuity of the four partial derivatives is the
standard sufficient condition; without it the equations can hold where no
derivative exists. The necessity direction needs nothing extra: every
complex-differentiable function satisfies the pair. So the equations are half
definition and half theorem, and only the theorem needs a hypothesis.

### The meaning

Think of $f$ as a map sending the point $(x,y)$ to the point $(u,v)$. Its
derivative, when it exists, is multiplication by a complex number, and
multiplication by $a+ib$ is the linear map with matrix

$$
\begin{pmatrix} a & -b\\ b & a \end{pmatrix},
$$

a rotation through $\arctan(b/a)$ combined with a scaling by $\sqrt{a^2+b^2}$.
Four entries, but only two numbers. The equations say that the Jacobian of the
map has exactly this shape: the diagonal entries agree and the off-diagonal
entries are opposites. A general smooth map of the plane has four independent
partial derivatives and can shear. An analytic map has two.

The same equations make $(u,-v)$ the velocity field of a planar flow with zero
divergence and zero curl, so analytic functions are the complex potentials of
incompressible, irrotational flow.

### The symbols

$z=x+iy$ is the complex input, with $x$ and $y$ real. $f(z)=u+iv$, where $u$ and
$v$ are real-valued functions of $x$ and $y$. Subscripts denote partial
differentiation, so $u_x=\partial u/\partial x$ and $v_y=\partial v/\partial y$.
The imaginary unit satisfies $i^2=-1$. The minus sign in $u_y=-v_x$ is not a
convention that could be dropped: it is what makes the matrix a rotation rather
than a reflection, and reversing it would describe the conjugate function
instead.

### The discovery

The pair is older than its double name. Jean le Rond d’Alembert met the
conditions in the 1750s while studying the motion of fluids, and Cauchy used
them in his work on complex integration in the following decades. Riemann made
them foundational in his doctoral thesis of 1851, where the equations are
derived as the coordinate form of differentiability. The hyphenated
name records a settlement among national traditions rather than a single act of
discovery.

This account of the history is unverified pending a check against the recorded works. The
sequence is standard in the literature, but the dates and the extent of
d’Alembert’s priority need checking against primary sources.

### The insight

The mechanism is a comparison of directions. Differentiability means the
difference quotient has one limit, so approaching along the real axis and along
the imaginary axis must give the same complex number. The first approach reads
off $u_x+iv_x$. The second reads off $v_y-iu_y$. Equating real and imaginary
parts produces the two equations, and equating them also produces the derivative:
$f'(z)=u_x+iv_x$. The equations are not an extra condition imposed on
differentiability. They are differentiability, written in the only coordinates
the plane has.

Once seen this way, the rigidity is unsurprising. A complex number has two real
parameters, so a complex-linear map has two; a real-linear map of the plane has
four. The equations are the bookkeeping of that reduction, and the familiar
behaviour of analytic functions follows from having only two parameters to vary.

### The demonstration

Take $f(z)=z^2$. Then $u=x^2-y^2$ and $v=2xy$. At $z=1+2i$ the values are
$u=-3$ and $v=4$, and the partial derivatives are $u_x=2x=2$, $v_y=2x=2$,
$u_y=-2y=-4$ and $v_x=2y=4$. Both equations hold, and the derivative computed
from the formula is $u_x+iv_x=2+4i$, which is $2z$.

The same numbers test the geometric claim. The Jacobian determinant is
$u_xv_y-u_yv_x=2\cdot2-(-4)\cdot4=20$, and $|f'(z)|^2=|2+4i|^2=20$. The identity
$\det J=|f'|^2$ follows from the equations, and it says the map scales areas by
the square of the derivative’s modulus. Such a map never reverses orientation,
and it collapses area only where $f'=0$.

Two failures sharpen the point. For $f(z)=\bar z$ we have $u=x$ and $v=-y$, so
$u_x=1$ while $v_y=-1$: the first equation fails everywhere, and conjugation has
no derivative at any point. For $f(z)=|z|^2$ we have $u=x^2+y^2$ and $v=0$, so
the equations require $2x=0$ and $2y=0$. They hold at the origin and nowhere
else. That function is differentiable at $0$ — the quotient $|h|^2/h=\bar h$
tends to zero — but it is not differentiable in any neighbourhood of $0$. So the
equations at a single point do not make a function analytic there. Analyticity
is a property of an open set, and the equations must hold on one.

### The significance

Differentiating the pair gives $u_{xx}+u_{yy}=0$ and $v_{xx}+v_{yy}=0$: the real
and imaginary parts of an analytic function are harmonic. Conversely, on a
simply connected domain every harmonic function is the real part of an analytic
one, its harmonic conjugate being recovered by integration. Planar
electrostatics, ideal fluid flow and steady heat conduction are therefore
complex analysis in disguise.

The negative consequence is the useful one. There is no complex analogue of an
arbitrary smooth function. A real function may be differentiable once and not
twice; a complex function that is differentiable once is differentiable forever,
and its Taylor series converges to it. Nearly every striking property in this
part of the book follows from that compression.

### The connections

**[050](#w050)**, the derivative, defines differentiability for maps of the
plane and leaves four partial derivatives free; the equations here cut them to
two. **[068](#w068)**, the polar representation, rewrites the same conditions as
$u_r=v_\theta/r$ and $u_\theta=-rv_r$, where the trade between radial and
angular rates is visible. **[078](#w078)**, the Riemann mapping theorem, is about
conformal maps, and conformality is precisely the content of these equations at
a point where $f'\neq0$.

### The reflection

The pair looks like a constraint because it is written as two equations rather
than one definition. Read the other way, it is a description: it says what a
complex derivative is, in the only coordinates the plane actually has. The
rigidity of analytic functions is not an axiom added from outside. It is what
differentiability means once the increment is allowed to arrive from every
direction at once.
