---
id: '080'
slug: picard-theorem
title: Picard’s theorem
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
  latex: '\left|\mathbb{C}\setminus f\left(\mathbb{C}\setminus\{z_0\}\right)\right|\le 1'
  source: near an essential singularity, almost every complex value occurs infinitely often
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: f
    meaning: the holomorphic function whose behaviour near a singularity is at issue
    status: unverified
  - symbol: z_0
    meaning: the isolated essential singularity, a point where f is not defined but is holomorphic nearby
    status: unverified
  - symbol: ε
    meaning: the radius of the punctured disk around the singularity
    status: unverified
  - symbol: w
    meaning: a complex value whose preimages near the singularity are being counted
    status: unverified
  - symbol: a_n
    meaning: the Laurent coefficients of f about the singularity, indexed by all integers
    status: unverified
  - symbol: k
    meaning: an integer indexing the infinitely many solutions in the worked example
    status: unverified
  - symbol: ℂ
    meaning: the complex plane, the set of values the theorem says is almost fully attained
    status: unverified
connection: "an arbitrarily small punctured disk ↔ almost the whole plane of values"
payoff: "The picture of an essential singularity: every punctured neighbourhood, however small, hits almost every value infinitely often"
connections:
  - '075'
  - '076'
  - '019'
sources: []
status: editorial-review
accessibility:
  spoken: Near an essential singularity, a holomorphic function takes every complex value except possibly one, and takes it infinitely often in every neighbourhood of the point.
  equations:
    - alt: f of z equals the sum over all integers n of a sub n times z minus z sub zero to the power n, the Laurent expansion whose negative-power terms decide whether the singularity is essential.
      note: defines the Laurent expansion used to state the hypothesis
    - alt: z sub k equals one divided by the quantity log of the modulus of w plus i times the argument of w plus two pi k, the solutions of e to the power one over z equals w.
      note: the solution formula in the worked example
  status: auto
editorial:
  imported: false
  word_count: 1253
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
    - the proof sketch through the modular function needs independent review, and the Schottky and Bloch attributions need sources
    - the Nevanlinna defect statement is compressed and needs a specialist check before it is treated as more than a pointer
    - the two 1879 notes and the 1880 memoir are now verified (CRAS 88, 1024-1027; CRAS 89, 745-747; Ann. Sci. Ecole Norm. Sup. (2) 9, 145-166, doi:10.24033/asens.187), but the 1880 memoir and Weierstrass's 1876 Berlin memoir now recorded (added 2026-11-27)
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

Put $z=1/(\ln 2+2\pi i k)$ for any integer $k$ and $e^{1/z}$ equals exactly
$2$. The points crowd towards the origin, and each is a solution of the same
equation. Nothing in the exponential has been arranged for this; it is what an
essential singularity does. Picard’s theorem says that near such a point a
holomorphic function takes every complex value, with at most one exception,
infinitely often, in every punctured neighbourhood however small. Real
functions give no preparation for the claim: $\sin(1/x)$ oscillates without
limit near zero and never leaves the interval $[-1,1]$.

### The expression

The statement has a hypothesis, a quantifier and an exception. Let $f$ be
holomorphic on a punctured neighbourhood of $z_0$, and suppose $z_0$ is an
essential singularity: in the Laurent expansion

$$
f(z)=\sum_{n=-\infty}^{\infty}a_n(z-z_0)^{n},
$$

infinitely many of the coefficients with $n<0$ are non-zero. Then for every
$\epsilon>0$ and every complex $w$, with at most one exception depending on
$f$, the equation $f(z)=w$ has infinitely many solutions with
$0<|z-z_0|<\epsilon$.

The order of the quantifiers matters. The exceptional value is fixed by $f$;
the radius $\epsilon$ is arbitrary, so the solutions are not merely numerous
somewhere, they accumulate at $z_0$ itself. The companion statement for entire
functions, Picard’s little theorem, says that a nonconstant entire function
omits at most one value. For meromorphic functions the count rises to two.

### The meaning

Classifying an isolated singularity is classifying the image of a small
punctured disk around it. If the image stays bounded, the singularity is
removable. If the modulus tends to infinity, it is a pole. If neither, it is
essential, and Picard’s theorem says the third case is not a mild version of
the second but its opposite: the image is not small, it is everything but a
point.

The right variable to watch is therefore not growth but omission. A function
that omits two values near a point is forced to be tame there. A function that
omits one sits at the limit of what is allowed, and $e^{1/z}$ sits exactly at
that limit, omitting only zero.

### The symbols

$f$ is the holomorphic function and $z_0$ the isolated singularity. $\epsilon$
is the radius of the punctured disk $0<|z-z_0|<\epsilon$, and $w$ is the value
being sought. The coefficients $a_n$ belong to the Laurent expansion, with $n$
running over all integers, and $k$ indexes the solutions in the worked
example. $\mathbb{C}$ is the plane of values.

### The discovery

Picard was in his early twenties. His note “Sur une propriété des fonctions
entières” appeared in the Comptes Rendus in 1879 and established the
entire-function version; a second note the same year treated the neighbourhood
of an essential singularity, and a memoir followed in the Annales de l’École
Normale Supérieure in 1880. The proof went through the elliptic modular
function, an apparatus remote from the statement; later proofs replaced it
with theorems of Schottky and Bloch. The weaker density statement now named
after Casorati and Weierstrass had come earlier, in the 1860s and 1870s. This
paragraph was checked against those works on 2026-11-27 and stands; the Schottky and Bloch attributions remain recorded gaps.

### The insight

The mechanism turns value omission into geometry. If $f$ omits two values,
post-compose with a Möbius map and suppose it omits $0$ and $1$. Then $f$ maps
into $\mathbb{C}\setminus\{0,1\}$, whose universal cover is the disk, the
covering map being the elliptic modular function. Composing with the universal
cover of the punctured disk turns $f$ into a map $F$ from a half-plane into
itself, and $F$ inherits an equivariance: shifting the argument by $2\pi i$
changes $F$ by a Möbius transformation.

Schwarz–Pick now applies. A holomorphic map of the half-plane into itself
cannot oscillate freely, because its derivative is bounded by the hyperbolic
metric, and the equivariance tightens the bound further. Together the two
constraints are compatible only with a removable singularity or a pole.
Casorati–Weierstrass demands the opposite: an essential singularity makes the
image dense, so the function must take values near every point at every scale.
Both cannot hold, so two values cannot be omitted. The details are delicate;
this is the shape of the argument, not the proof.

### The demonstration

The exponential gives an exact example. For $w\neq0$ the equation $e^{1/z}=w$
solves as

$$
e^{1/z}=w
\quad\Longleftrightarrow\quad
\frac{1}{z}=\ln|w|+i(\arg w+2\pi k)
\quad\Longleftrightarrow\quad
z_k=\frac{1}{\ln|w|+i(\arg w+2\pi k)}.
$$

For $w=1+i$ we have $\ln|w|=\tfrac12\ln 2\approx0.3466$ and $\arg w=\pi/4$, so
$z_1\approx0.0069-0.1411i$, of modulus $0.141$, while $z_4$ has modulus
$0.0386$; substituting either back returns $1+i$. The moduli fall like
$1/(2\pi|k|)$, so every punctured disk around the origin contains infinitely
many of them. No $k$ produces $e^{1/z}=0$, since the exponential never
vanishes, so the single exception is real and unavoidable for this function.

The little theorem follows from the great one. Let $f$ be entire and
nonconstant, and suppose it omits two values. Put $g(z)=f(1/z)$ on the
punctured plane. If $g$ had a removable singularity at $0$, then $f$ would be
bounded, hence constant. If $g$ had a pole there, then $|f(w)|\to\infty$ as
$|w|\to\infty$, which makes $f$ a polynomial, and a nonconstant polynomial
assumes every value. So $0$ is essential for $g$, and the great theorem says
$g$ attains all but at most one value infinitely often near $0$, contradicting
the two omissions.

Sharpness is visible in examples. $e^{z}$ is entire and omits $0$, so one
exception cannot be removed. The bound of two for meromorphic functions is
also attained: $\tan z=i$ would force $\sin z=i\cos z$, hence $e^{iz}=0$,
which is impossible, so $\tan$ omits both $i$ and $-i$.

### The significance

The theorem completes the classification of isolated singularities and shows
the third class is maximal rather than merely awkward. Its immediate
descendant is value-distribution theory: Nevanlinna’s second fundamental
theorem measures how often a meromorphic function assumes each value, and
Picard’s bound becomes the statement that the total defect is at most two.

It also generalises what the fundamental theorem of algebra gives for
polynomials. A polynomial of positive degree assumes every complex value;
Picard’s little theorem extends that surjectivity, with one possible
exception, to every nonconstant entire function. Liouville’s theorem is the
cruder ancestor: the case of a function omitting every value outside a large
circle.

### The connections

**[075](#w075)** proves Liouville’s theorem, the special case in which the
omitted values fill the outside of a disk. **[076](#w076)** develops the
residue theorem from Laurent expansions, the tool that separates a pole from
an essential singularity by the number of negative powers. **[019](#w019)**
states the fundamental theorem of algebra, the polynomial case of the
surjectivity that Picard’s little theorem extends.

### The reflection

Picard’s theorem counts solutions without locating them. It promises
infinitely many preimages of almost every value in every neighbourhood, and
says nothing about where the nearest one lies. That gap between abundance and
address is what value-distribution theory was built to measure, and it is why
the theorem is a beginning rather than an end.
