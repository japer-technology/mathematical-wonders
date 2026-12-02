---
id: '078'
slug: riemann-mapping-theorem
title: Riemann mapping theorem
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
  latex: '\Omega\subset\mathbb{C},\ \Omega\neq\mathbb{C}\ \text{simply connected}\Rightarrow\Omega\cong\mathbb{D}'
  source: simply connected proper planar domains ≅ unit disk conformally
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: Ω
    meaning: the domain being mapped, an open connected subset of the complex plane
    status: unverified
  - symbol: 𝔻
    meaning: the open unit disk, the set of complex numbers of modulus less than one
    status: unverified
  - symbol: f
    meaning: the conformal bijection from the domain onto the disk
    status: unverified
  - symbol: f^{-1}
    meaning: its inverse, which must be holomorphic as well as a set-theoretic inverse
    status: unverified
  - symbol: a
    meaning: the base point of the domain at which the map is normalised
    status: unverified
  - symbol: ℂ
    meaning: the complex plane, the one simply connected domain the theorem excludes
    status: unverified
  - symbol: θ, α
    meaning: a real angle and a point of the disk, the parameters in an automorphism of the disk
    status: unverified
connection: "an arbitrary simply connected region ↔ one canonical round disk"
payoff: "The insight that preserving angles never smooths a corner, yet a canonical map to the disk still always exists"
connections:
  - '071'
  - '075'
  - '132'
sources: []
status: editorial-review
accessibility:
  spoken: Every open connected simply connected region of the complex plane, other than the whole plane itself, can be mapped one-to-one and conformally onto the open unit disk.
  equations:
    - alt: f of z equals z minus i, divided by z plus i, the Cayley transform carrying the upper half-plane to the unit disk.
      note: defines the explicit map used in the first worked example
    - alt: w equals r plus one over r, times cosine theta, plus i times r minus one over r, times sine theta, the image of a circle of radius r under the Joukowski map.
      note: the ellipse formula in the second worked example
  status: auto
editorial:
  imported: false
  word_count: 1150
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
    - the attribution of the first complete proof needs primary sources; Osgood 1900 and Koebe 1907 are recorded (osgood1900, koebe1907) and Weierstrass's 1870 objection too (weierstrass1870; all added 2026-11-27); Carathéodory is already recorded as caratheodory1912
    - the extremal argument in the insight section is a sketch; the derivative factor that forces surjectivity, one plus the modulus of c over twice the root of the modulus of c, was re-derived during this review and is correct
    - the Joukowski map's role in aerofoil theory is confirmed by Zhukovsky's 1910 memoir, recorded (zhukovsky1910, added 2026-11-27)
    - the bibliography's hilbert1904 entry is the 1904 integral-equation series, not the Dirichlet-principle paper; the rehabilitation rests on Mathematische Annalen 59 (1904) 161-186, recorded as hilbertdirichlet1904 (added 2026-11-27)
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

A region with a jagged boundary and a region bounded by a perfect circle are,
from the inside, the same object. That is the claim, and at first sight it
cannot be right. A conformal map preserves angles, so it cannot smooth a
corner or straighten a fractal edge; the image of a ragged domain has a
boundary just as ragged. Yet in two dimensions such a change always exists,
and it is unique up to the symmetries of the disk.

### The expression

The source line is a proposition, not an equation: it asserts an equivalence
between two classes of object. On one side sit the simply connected proper
planar domains. A domain is an open connected subset of $\mathbb{C}$. Simply
connected means that every closed loop inside it contracts to a point without
leaving it, which for planar domains is equivalent to the complement in the
Riemann sphere being connected. Proper excludes the whole plane. On the other
side sits the unit disk $\mathbb{D}=\{z:|z|<1\}$. The symbol $\cong$ stands
for conformal equivalence: a bijection $f:\Omega\to\mathbb{D}$ that is
holomorphic with a holomorphic inverse.

The proposition neither names the map nor mentions the boundary. It supplies
existence, and uniqueness once three real normalisations are fixed: if $f$ and
$g$ both work, then $f\circ g^{-1}$ is a Möbius automorphism of the disk,
$w\mapsto e^{i\theta}(w-\alpha)/(1-\overline{\alpha}w)$ with $|\alpha|<1$.
Requiring $f(a)=0$ and $f'(a)>0$ at a chosen point removes that freedom.

### The meaning

Conformal maps are exactly the coordinate changes that a two-dimensional
electrostatic or ideal-flow problem cannot detect, because Laplace’s equation
survives them. The theorem therefore says that shape is no obstruction in that
class of problems: any simply connected region can be recast as the disk,
where the answers are elementary.

It is a classification statement, and a coarse one. Real vector spaces are
sorted by dimension; here there is one class for all simply connected proper
domains, with nothing left to distinguish them. Pulling back the disk’s
hyperbolic metric then gives each domain a geometry of constant curvature
$-1$.

### The symbols

$\Omega$ is the domain, an open connected subset of $\mathbb{C}$. $\mathbb{D}$
is the open unit disk and $z$ the variable in $\Omega$; $w$ is the variable in
the disk. $f$ is the conformal bijection and $f^{-1}$ its inverse. The point
$a$ is where the map is normalised, $\theta$ is a real angle and $\alpha$ a
point of the disk. $\mathbb{C}$ is the plane and $\widehat{\mathbb{C}}$ the
sphere obtained by adjoining one point at infinity.

### The discovery

Riemann stated the theorem in his 1851 dissertation for domains with piecewise
smooth boundary, deriving it from a variational principle: the map should
minimise a certain energy. Weierstrass objected in 1870 that the minimiser’s
existence had been assumed rather than proved, and the objection stood for a
generation. Hilbert’s 1904 paper on the Dirichlet principle restored the
method. Arbitrary simply connected domains were treated by Osgood in 1900; the
arguments that became standard belong to Carathéodory, in 1912, and to Koebe.
Priority is genuinely contested, and this paragraph is **unverified for
publication** until those works have been checked.

### The insight

The textbook proof is extremal, and its shape matters more than its estimates.
Among all injective holomorphic maps $\Omega\to\mathbb{D}$ carrying $a$ to
$0$, take one that maximises $|f'(a)|$. Three steps make the choice legitimate
and force it to be onto.

Non-emptiness: since $\Omega$ is not the plane, pick $b\notin\Omega$. The
function $z-b$ never vanishes on $\Omega$, so simple connectivity gives a
holomorphic square root of it, and a Möbius adjustment turns the root into a
bounded injective map sending $a$ to $0$.

Attainment: the family is locally bounded, so Montel’s theorem yields a
locally uniformly convergent subsequence, and Hurwitz’s theorem keeps the
limit injective.

Surjectivity: if the maximiser missed a point $c$ of the disk, the same
square-root device would build a rival whose derivative at $a$ is larger by
the factor $(1+|c|)/(2\sqrt{|c|})$. That factor exceeds $1$ for every
$c\neq0$, because $(1-|c|)^{2}>0$. The maximiser misses nothing.

### The demonstration

Explicit maps show what the proposition claims, and both can be checked by
substitution.

The Cayley transform carries the upper half-plane to the disk:

$$
f(z)=\frac{z-i}{z+i}.
$$

Writing $z=x+iy$ and rationalising gives
$|f(z)|^{2}=\bigl(x^{2}+(y-1)^{2}\bigr)/\bigl(x^{2}+(y+1)^{2}\bigr)$, which is
below $1$ exactly when $y>0$. Three points confirm the algebra: $f(0)=-1$,
$f(1)=-i$ and $f(i)=0$. The derivative is $f'(z)=2i/(z+i)^{2}$, so
$f'(i)=-i/2$. Near $i$ the map is a quarter-turn combined with a contraction
by one half, so a short horizontal step becomes a short vertical one: angles
are preserved, as the definition demands.

The second example is the slit plane. The map $w=z+1/z$ carries the exterior
of the unit disk bijectively onto the plane cut along the real segment from
$-2$ to $2$. For $z=re^{i\theta}$,

$$
w=\Bigl(r+\frac{1}{r}\Bigr)\cos\theta
+i\Bigl(r-\frac{1}{r}\Bigr)\sin\theta,
$$

so the circle $|z|=r>1$ becomes the ellipse with semi-axes $r+1/r$ and
$r-1/r$, and the ellipses for $1<r<\infty$ fill the slit plane once each. At
$r=2$ and $\theta=\pi/3$ the image is $1.25+0.75\sqrt{3}\,i$; since
$(0.75\sqrt{3})^{2}=1.6875$, the two terms $1.25^{2}/6.25=0.25$ and
$1.6875/2.25=0.75$ sum to $1$, as the ellipse requires. Composing this map
with a disk map gives an explicit equivalence between a slit plane and the
disk.

Neither computation proves the theorem, since no general formula exists. What
they show is that the assertion is not vacuous.

### The significance

Every simply connected proper domain inherits the disk’s metric of constant
curvature $-1$, so analysis on a general region becomes analysis on a
hyperbolic surface. Koebe and Poincaré turned this into the uniformisation
theorem for Riemann surfaces in 1907, which sorts them all by universal cover:
sphere, plane or disk.

The engineering use arrived separately. Because Laplace’s equation survives a
conformal change of variable, ideal flow past an obstacle can be computed by
mapping the flow region to a disk or half-plane where the answer is
elementary. Zhukovsky’s aerofoil family consists of images of circles under
$z+1/z$.

In higher dimensions none of this holds: conformal maps of domains in
$\mathbb{R}^{n}$ for $n\ge3$ are restrictions of Möbius transformations, so a
ball and an ellipsoid are not conformally equivalent.

### The connections

**[071](#w071)** develops the complex logarithm, which exists as a holomorphic
branch on a domain exactly when that domain is simply connected and misses the
origin — the property used in the square-root step of the proof.
**[075](#w075)** states Liouville’s theorem, which is what excludes
$\mathbb{C}$ from the proposition: an injective holomorphic map of the whole
plane into the bounded disk would contradict it. **[132](#w132)** gives the
Jordan curve theorem; the boundary question left open here is answered for
Jordan curves by Carathéodory’s extension theorem.

### The reflection

The theorem does not make ragged domains round. It says that the conformal
structure of a simply connected proper domain carries no further information:
no shape, no size, no boundary detail. Whatever separates one such domain from
another is either metric, which the conformal class discards, or boundary
behaviour, which the statement never mentions.
