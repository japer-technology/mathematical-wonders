---
id: '076'
slug: residue-theorem
title: Residue theorem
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
  latex: \oint f(z)dz = 2\pi i \sum \operatorname{Res} (f)
  source: ∮ f(z)dz = 2πi Σ Res(f)
  confidence: medium
  notes:
    - 'left in math mode as variables: dz'
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: f
    meaning: a function analytic on and inside the contour except at finitely many isolated points
    status: unverified
  - symbol: z
    meaning: the complex variable of integration
    status: unverified
  - symbol: γ
    meaning: a simple closed contour, traversed anticlockwise
    status: unverified
  - symbol: a_k
    meaning: a singularity of f lying inside the contour
    status: unverified
  - symbol: Res(f, a_k)
    meaning: the coefficient of z minus a_k to the power minus one in the Laurent expansion about a_k
    status: unverified
  - symbol: m
    meaning: the order of a pole
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
  - symbol: π
    meaning: the ratio of a circle’s circumference to its diameter
    status: unverified
connection: "a contour integral ↔ a finite sum of local residues"
payoff: "The guarantee that everything between singularities is irrelevant, so the whole integral reduces to finitely many local numbers"
connections:
  - '073'
  - '071'
  - '077'
sources:
  - cauchy1826
status: editorial-review
accessibility:
  spoken: The integral of f of z around a closed contour equals two pi i times the sum of the residues of f at the singularities that lie inside the contour.
  equations:
    - alt: z squared plus one, divided by z times z minus one, equals one minus one over z plus two over z minus one.
      note: partial fractions confirming the worked example
    - alt: The integral from zero to two pi of d theta divided by five plus four cosine theta equals one over i times the contour integral of dz divided by two z squared plus five z plus two.
      note: the substitution that turns the real integral into a contour integral
  status: auto
editorial:
  imported: false
  word_count: 1240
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
    - the Laurent expansion is used without being derived from the integral formula
    - the deformation argument is described geometrically and needs a formal proof for contours that wind more than once
    - the residue formula for a pole of order m is stated without proof
    - the dating of the residue calculus rests on cauchy1826, whose details remain unchecked in references.bib; the full residue theorem also appears in Cauchy's second Turin memoir of November 1831, now recorded in references.bib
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

An integral around a closed curve samples a function at infinitely many points.
The residue theorem says that for an analytic function the answer depends on
finitely many numbers, one for each place where the function blows up, and on
nothing else. The curve itself can be replaced by any other curve enclosing the
same points. What $f$ does between the singularities never reaches the total.
This is a compression of a global object into local data, and it is exact rather
than approximate.

### The expression

The display equates a contour integral with $2\pi i$ times a finite sum of
residues. It holds when $f$ is analytic on and inside a simple closed contour
$\gamma$, except at finitely many isolated points $a_1,\dots,a_n$ inside it, and
$\gamma$ is traversed anticlockwise.

The residue at $a$ is defined as the coefficient of $(z-a)^{-1}$ in the Laurent
expansion of $f$ about $a$. That definition is what makes the theorem true, and
it is also what makes it computable. For a simple pole,
$\operatorname{Res}(f,a)=\lim_{z\to a}(z-a)f(z)$. For a pole of order $m$,
differentiate $(z-a)^m f(z)$ exactly $m-1$ times, divide by $(m-1)!$, and then
take the limit.

### The meaning

Each singularity behaves like a source, and the contour integral measures the
total source strength enclosed. The analogy with Gauss’s law in electrostatics
is close enough to be useful, provided it is labelled as an analogy: there, the
flux of a field through a closed surface counts the charge inside; here, the
integral of $f$ around a closed curve counts the residues inside. In both cases
the shape of the enclosure does not matter, only what it contains.

The residue is not a value of the function. At $a$ there is no value. It is a
coefficient in the local expansion, the one term of the Laurent series that
survives integration around a loop.

### The symbols

$f$ is the function, analytic except at the listed points; $z$ is the variable of
integration; $\gamma$ is the contour; the $a_k$ are the singularities inside it;
$\operatorname{Res}(f,a_k)$ is the residue at $a_k$. $i$ is the imaginary unit
and $\pi$ the circle constant, so $2\pi i$ is the value of $\oint dz/z$ around a
circle enclosing the origin. $m$ is the order of a pole, meaning that $(z-a)^m
f(z)$ has a nonzero finite limit at $a$. A singularity is isolated when some
small disk around it contains no other.

### The discovery

Cauchy built the calculus of residues in the 1820s and 1830s, and the word
“residue” is his. It was an industrial tool of nineteenth-century analysis
before it became a textbook theorem: integrals that had resisted real methods
were evaluated by closing a contour in the complex plane and adding the
contributions of the poles inside.

The technique spread because it solved problems that mattered. Definite
integrals over the real line, sums of series and the inversion of transforms all
reduced to the same short list of coefficients. By the end of the century the
residue calculus was less a theorem to be cited than a habit of calculation.

None of this has yet been checked against the recorded works, and the dates need
checking.

### The insight

Two facts combine. The first is deformation: by the integral theorem, a contour
can be pushed and pulled as long as it does not cross a singularity, so a large
contour around many points can be replaced by small circles around each of them.
The second is orthogonality: around a small circle centred at $a$,
$\oint(z-a)^n\,dz$ is zero for every integer $n$ other than $-1$, and equals
$2\pi i$ when $n=-1$.

Put them together and the Laurent series of $f$ about each singularity collapses
to a single term. Every other power integrates to nothing. So the theorem reduces to a statement about which powers of $z$ survive
integration around a closed loop, and the answer is that only the reciprocal
power does.

### The demonstration

Consider $f(z)=(z^2+1)/(z(z-1))$ on the circle $|z|=2$. The singularities inside
are $0$ and $1$, both simple poles.

At $0$: $\operatorname{Res}(f,0)=\lim_{z\to0}z f(z)=(0+1)/(0-1)=-1$. At $1$:
$\operatorname{Res}(f,1)=\lim_{z\to1}(z-1)f(z)=(1+1)/1=2$. The sum is $1$, so
the theorem predicts an integral of $2\pi i$.

Partial fractions confirm it without the theorem:

$$
\frac{z^2+1}{z(z-1)}=1-\frac{1}{z}+\frac{2}{z-1},
$$

which multiplies back to $z^2+1$. The constant integrates to zero around a
closed curve, the $1/z$ term contributes $-2\pi i$, and the $2/(z-1)$ term
contributes $2\cdot2\pi i=4\pi i$. The total is $2\pi i$, as predicted.

A higher-order pole tests the coefficient rule. For $f(z)=e^z/z^3$ on $|z|=1$,
the Laurent expansion begins $1/z^3+1/z^2+1/(2z)+1/6+\cdots$, so the residue is
$1/2$ and the integral is $\pi i$. Only the coefficient of $z^{-1}$ matters, and
here it comes from the quadratic term of the exponential. The rule for a pole of
order $m$ exists because $m$ terms of the expansion can contribute to that one
power, so all of them must be collected before the limit is taken.

The method also evaluates real integrals whose antiderivatives are not
elementary. On the unit circle, $z=e^{i\theta}$ gives
$\cos\theta=(z+z^{-1})/2$ and $d\theta=dz/(iz)$, so

$$
\int_0^{2\pi}\frac{d\theta}{5+4\cos\theta}
=\frac{1}{i}\oint\frac{dz}{2z^2+5z+2}.
$$

The quadratic factorises as $2(z+\tfrac12)(z+2)$, and only $z=-\tfrac12$ lies
inside the circle. The residue there is $1/(4z+5)=1/3$, so the integral is
$(1/i)\cdot2\pi i\cdot(1/3)=2\pi/3$, about $2.0944$.

### The significance

Residues turn integration into algebra, which is why they spread far beyond the
integrals that motivated them. In signal processing and control, the inverse
Laplace transform is a contour integral evaluated by residues, which is how a
transfer function is converted back into a time-domain response. In number
theory, contour integrals of logarithmic derivatives count primes and zeros. In
combinatorics, coefficients of generating functions are extracted by the same
machinery.

The concrete gain is a class of integrals that become routine: rational
functions of sine and cosine over a full period, rational functions over the
whole real line, and integrals with a slowly decaying oscillatory factor. Each
reduces to locating poles and adding coefficients.

### The connections

**[073](#w073)**, the Cauchy integral theorem, is the case in which every
residue is zero. **[071](#w071)**, the complex logarithm, explains the constant
$2\pi i$: the integral of $dz/z$ measures the failure of the logarithm to be
single-valued, and that failure is the model residue. **[077](#w077)**, the
argument principle, is this theorem applied to $f'/f$, where the residues are
counts of zeros and poles.

### The reflection

What integration forgets, the theorem states precisely: everything about $f$
near a singularity except one coefficient. That is a strange kind of information
loss, and it is the reason contour integration works. The answer was never going
to depend on the details.
