---
id: '220'
slug: friedmann-equations
title: Friedmann equations
part:
  numeral: XIV
  slug: relativity-gravity
  title: Relativity, Gravity & Cosmology
discipline: relativity and gravitation
themes:
  - relativity
  - gravity
  - cosmology
expression:
  kind: math
  latex: H^{2}=(8\pi G/3)\rho - k/a^{2} + \Lambda /3
  source: H²=(8πG/3)ρ - k/a² + Λ/3
  confidence: high
  notes: []
symbols:
  - symbol: H
    meaning: the Hubble rate, the fractional rate of expansion written as a-dot over a
    status: unverified
  - symbol: a
    meaning: the scale factor, the multiplicative factor by which comoving distances have grown
    status: unverified
  - symbol: ρ
    meaning: the total energy density of the cosmic fluid, in mass equivalent
    status: unverified
  - symbol: p
    meaning: the pressure of the cosmic fluid, which enters the acceleration equation
    status: unverified
  - symbol: k
    meaning: the curvature signature, conventionally plus one, zero or minus one
    status: unverified
  - symbol: Λ
    meaning: the cosmological constant, with units of inverse length squared
    status: unverified
  - symbol: G, c
    meaning: Newton’s constant and the speed of light
    status: unverified
  - symbol: t
    meaning: cosmic time, the proper time of a comoving observer
    status: unverified
  - symbol: Ω
    meaning: the density of a component divided by the critical density
    status: unverified
connection: "the expansion rate ↔ the density, curvature and vacuum energy of the universe"
connections:
  - '216'
  - '221'
  - '222'
sources: []
status: draft
accessibility:
  spoken: The square of the expansion rate equals eight pi G over three times the density, minus the curvature over the square of the scale factor, plus the cosmological constant over three.
  equations:
    - alt: The second derivative of the scale factor over the scale factor equals minus four pi G over three times the density plus three times the pressure over c squared, plus the cosmological constant times c squared over three.
      note: acceleration equation obtained by differentiating the first Friedmann equation
    - alt: The age of the universe equals the integral from zero to one of d a divided by a times H zero times the square root of omega matter times a to the minus three plus omega lambda, which equals thirteen point eight billion years.
      note: age integral for a flat matter-plus-lambda model
  status: auto
editorial:
  imported: false
  word_count: 1105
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
    - the age integral is evaluated numerically from the stated parameters, not from a closed-form solution
    - the 1922 and 1927 attributions and the history of the cosmological constant need primary sources
    - the curvature bound quoted from cosmic microwave background data needs a current survey reference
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

Two measured numbers, the expansion rate today and the fraction of the universe
that is matter, are enough to compute the age of the universe. Put in the
current values and the answer comes out at 13.8 billion years. That is a claim
about the entire history of the cosmos, obtained by solving one differential
equation.

The equation does not describe any particular galaxy. It assumes that on the
largest scales the universe looks the same everywhere and in every direction,
and it shows what follows from that assumption alone. Nearly everything in
modern cosmology is a consequence of taking the assumption seriously.

### The expression

The displayed equation is an ordinary differential equation for a single
unknown function, the scale factor $a(t)$. It is the time-time component of the
field equations, evaluated under the assumption of homogeneity and isotropy.
The left side is the square of the expansion rate. The right side has three
terms: a density term, a curvature term and a vacuum term.

Each term earns its place. $(8\pi G/3)\rho$ is the gravitating effect of
everything with energy. $-k/a^{2}$ is the curvature of the spatial sections: the
sign of $k$ distinguishes closed, flat and open geometries, and its magnitude is
fixed by the normalisation of $a$. $\Lambda/3$ is the cosmological constant.

The convention of the display is $c=1$. In SI units the curvature and vacuum
terms become $-kc^{2}/a^{2}$ and $\Lambda c^{2}/3$; the density term is
unchanged because $\rho$ is a mass density. The equation is one of a pair. Its
companion, the acceleration equation, is derived below.

### The meaning

$H$ is a fractional growth rate: each second, every comoving separation grows
by a factor $H$. A galaxy at 100 megaparsecs recedes at $H$ times 100
megaparsecs, which is the Hubble–Lemaître law read as a definition of $H$
rather than as a separate discovery.

The structure of the equation is an energy budget. Expansion plays the part of
kinetic energy, density the part of a binding term, and $k$ the sign of the
total energy. A useful Newtonian analogy is a ball thrown upward from the
surface of an expanding sphere: the same equation follows, with $k$ deciding
whether it escapes. The analogy is exact for this equation and fails for the
companion, because pressure gravitates in general relativity and does not in
Newtonian gravity.

### The symbols

$H=\dot a/a$ is the Hubble rate, in inverse seconds, and $a$ is dimensionless,
normalised to $1$ today. $\rho$ is the total energy density in mass equivalent,
in $\mathrm{kg\,m^{-3}}$, and $p$ is the pressure, which enters only the second
equation. $k$ is the curvature signature: positive, zero or negative according
to whether the spatial sections are closed, flat or open, with its magnitude
absorbed into the normalisation of $a$. $\Lambda$ has
units of inverse length squared. $\Omega_{i}=\rho_{i}/\rho_{c}$ is the density
of a component in units of the critical density, and $H_{0}$ is the value of
$H$ today. Dots are derivatives with respect to cosmic time $t$.

### The discovery

Friedmann published the expanding solutions in 1922, five years after Einstein
had added the cosmological constant to construct a static universe. Lemaître
found them independently in 1927 and went further, relating the expansion to the
redshifts of galaxies and estimating the rate. Hubble’s 1929 survey supplied the
observational case.

The equations then became the framework of a subject rather than a single
result. The 1998 measurements of distant supernovae indicated that the expansion
is accelerating, which requires the $\Lambda$ term, or something that mimics it,
to be present today. These dates and attributions are unverified here.

### The insight

The mechanism is symmetry. Ten partial differential equations in four variables
reduce to two ordinary differential equations in one variable, because
homogeneity removes the spatial derivatives and isotropy removes the mixed
ones. The scale factor is the only unknown left, and the whole of cosmic history
becomes a one-dimensional problem.

The second point is subtler. The two Friedmann equations are not independent.
Differentiating the first and using the conservation law
$\dot\rho+3H(\rho+p/c^{2})=0$ recovers the second identically. That conservation
law is not an extra assumption: it is the contracted Bianchi identity of the
field equations, the same identity that makes the field equations consistent.
Cosmology is over-determined by exactly the amount that conservation makes it
consistent.

### The demonstration

Differentiate the first equation, using $\dot H=\ddot a/a-H^{2}$ and
$\dot\rho=-3H(\rho+p/c^{2})$:

$$
\frac{\ddot a}{a}
=-\frac{4\pi G}{3}\left(\rho+\frac{3p}{c^{2}}\right)
+\frac{\Lambda c^{2}}{3}.
$$

The algebra runs as follows. Differentiating gives
$2H\dot H=(8\pi G/3)\dot\rho+2k\dot a/a^{3}$. Substituting the two expressions
above and dividing by $2H$ leaves $\ddot a/a-H^{2}
=-4\pi G(\rho+p/c^{2})+k/a^{2}$. Replacing $H^{2}$ by the first equation
cancels the curvature term and turns $-4\pi G\rho$ into $-(4\pi G/3)\rho$,
which is what puts the factor of three on the pressure. No new physics enters;
the step is bookkeeping.

Now the numbers, with $H_{0}=67.4$ km s$^{-1}$ Mpc$^{-1}$, which is
$2.184\times10^{-18}$ s$^{-1}$. The critical density is
$\rho_{c}=3H_{0}^{2}/(8\pi G)=8.53\times10^{-27}$ kg m$^{-3}$, about five
protons per cubic metre. Taking $\Omega_{m}=0.315$ and
$\Omega_{\Lambda}=0.685$, with $k=0$ so that the two sum to one, the age is

$$
t_{0}=\int_{0}^{1}\frac{da}{a\,H_{0}
\sqrt{\Omega_{m}a^{-3}+\Omega_{\Lambda}}}
=13.80\ \mathrm{Gyr}.
$$

Two checks support the arithmetic. A flat matter-only model, with
$\Omega_{m}=1$, gives $t_{0}=2/(3H_{0})=9.67$ Gyr exactly, which is the analytic
answer for that case. And the deceleration parameter today,
$q_{0}=\Omega_{m}/2-\Omega_{\Lambda}$, is $-0.53$: negative, so the expansion is
accelerating, which is the statement the supernova surveys made directly.

### The significance

The equation converted cosmology from description into measurement. The cosmic
microwave background fixes the curvature term to a few thousandths: with
$|\Omega_{k}|<0.002$, the curvature radius exceeds
$(c/H_{0})/\sqrt{0.002}\approx99$ Gpc, about twenty times the Hubble radius. A
universe that looks flat to that precision is a fact about the early universe,
not a tautology.

The same framework carries nucleosynthesis, the acoustic peaks, the growth of
structure and the distance ladder. Each is a computation inside the Friedmann
model with a handful of parameters, and the parameters are now constrained well
enough that the disagreements between different measurements are the interesting
part of the subject.

### The connections

**[216](#w216)** is the field equation whose time-time component this is, after
homogeneity and isotropy have removed the spatial dependence.
**[221](#w221)** is the Hubble–Lemaître law, which is the definition of $H$
applied to nearby galaxies. **[222](#w222)** is the $\Lambda$ term, whose
present-day value determines whether the expansion accelerates or slows.

### The reflection

The equations do not say what the universe is made of. They say how whatever it
is made of must behave, and they are agnostic between a cosmological constant, a
field and a modification of gravity that mimics one. The 1998 acceleration was a
measurement that the equations accommodated, not a prediction they made.
