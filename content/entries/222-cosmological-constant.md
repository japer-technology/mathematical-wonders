---
id: '222'
slug: cosmological-constant
title: Cosmological constant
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
  latex: \Lambda
  source: Λ
  confidence: high
  notes: []
symbols:
  - symbol: Λ
    meaning: the cosmological constant, with dimensions of inverse length squared
    status: unverified
  - symbol: g_μν
    meaning: the metric tensor, which defines distances and times in general relativity
    status: unverified
  - symbol: G_μν
    meaning: the Einstein tensor, built from the metric and its first two derivatives
    status: unverified
  - symbol: T_μν
    meaning: the stress–energy tensor of matter and radiation
    status: unverified
  - symbol: ρ_Λ
    meaning: the energy density that the constant is equivalent to, in kilograms per cubic metre
    status: unverified
  - symbol: p_Λ
    meaning: the pressure of that equivalent fluid, negative and equal to minus its energy density times the square of the speed of light
    status: unverified
  - symbol: w
    meaning: the equation-of-state parameter, the ratio of pressure to energy density
    status: unverified
  - symbol: Ω_Λ
    meaning: the fraction of the critical density contributed by the constant today
    status: unverified
  - symbol: ρ_c
    meaning: the critical density, the density that makes the spatial curvature vanish
    status: unverified
  - symbol: H₀
    meaning: the present expansion rate, the Hubble constant
    status: unverified
connection: "the energy of empty space ↔ the acceleration of cosmic expansion"
payoff: "Why the framework admits exactly one extra constant, and why its measured size defies every vacuum-energy estimate"
connections:
  - '216'
  - '220'
  - '221'
sources: []
status: editorial-review
accessibility:
  spoken: Lambda is the cosmological constant, a constant term added to Einstein’s field equations that behaves like an energy density of empty space with negative pressure and drives accelerated expansion.
  equations:
    - alt: The energy density of the cosmological constant equals Lambda times the speed of light squared divided by eight pi G, and its pressure equals minus that energy density times the speed of light squared.
      note: converts the geometric constant into an equivalent fluid
    - alt: The critical density equals three times the square of the expansion rate divided by eight pi G, that is three times two point two seven times ten to the minus eighteenth squared, divided by eight pi times six point six seven four times ten to the minus eleventh, which is nine point two zero times ten to the minus twenty-seventh kilograms per cubic metre.
      note: evaluates the critical density at the assumed expansion rate
    - alt: Lambda equals eight pi G times the density of the constant divided by the speed of light squared, which is one point one nine times ten to the minus fifty-second per square metre.
      note: converts the measured density back into the geometric constant
    - alt: The age of a flat universe equals one over the expansion rate times the integral from zero to one of d a divided by a times the square root of the matter fraction times a to the minus three plus the constant fraction.
      note: the integral used for the age check
  status: auto
editorial:
  imported: false
  word_count: 1020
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
    - the remark usually translated as Einstein’s “biggest blunder” is second-hand and needs a primary source before it is quoted
    - the 1998 supernova results have been checked against Riess et al. 1998 (Astronomical Journal 116, 1009) and Perlmutter et al. 1999 (Astrophysical Journal 517, 565); the proposed bib entries await addition to research/references.bib
    - the discovery section dates both supernova programmes to 1998, but the Perlmutter et al. measurement was announced in 1998 and published in 1999, so the sentence needs a qualifier at history review
    - the numerical value of the constant is computed here from an assumed expansion rate and density fraction, not taken from a data release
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

One letter can be added to Einstein’s field equations without contradicting any
local experiment, and its value decides whether the expansion of the universe
accelerates forever. Einstein added it to hold a static cosmos together. The
observations then showed the cosmos expanding, and the letter was set aside.
Eight decades later the same term was needed to explain why the expansion is
speeding up. It has been a device, an embarrassment and the largest item in the
cosmic budget.

### The expression

$\Lambda$ is a constant with dimensions of inverse length squared. It enters the
field equations as $G_{\mu\nu}+\Lambda g_{\mu\nu}=(8\pi G/c^{4})T_{\mu\nu}$,
where the first term describes curvature produced by matter and the second is
present even when the stress–energy vanishes.

Moved to the right-hand side, the same term reads as a stress–energy of its own.
Equating it to a perfect fluid gives

$$
\rho_\Lambda=\frac{\Lambda c^{2}}{8\pi G},
\qquad p_\Lambda=-\rho_\Lambda c^{2},
$$

so the equation-of-state parameter $w=p/\rho c^{2}$ is exactly $-1$. In the
Friedmann equation the term appears as $\Lambda c^{2}/3$, which is why a positive
constant adds to the expansion rate at every epoch without diluting.

### The meaning

The durable picture is a fluid that fills space and refuses to thin out. Matter
dilutes as the cube of the scale factor and radiation as its fourth power, so
both fade; a constant does not. Any nonzero $\Lambda$, however small, therefore
dominates eventually, and the present epoch is the transition.

Negative pressure is what makes it push. In the second Friedmann equation the
source of acceleration is gravity acting on $\rho+3p/c^{2}$; for this fluid that
combination equals $-2\rho_\Lambda$, which is negative. Ordinary matter has
positive pressure or none and always decelerates. The borderline case is
$p=-\rho c^{2}/3$, where the combination vanishes; the constant sits beyond it,
at $w=-1$, and accelerates.

### The symbols

$\Lambda$ is the constant itself, in inverse square metres. $g_{\mu\nu}$ is the
metric and $G_{\mu\nu}$ the Einstein tensor built from it; $T_{\mu\nu}$ is the
stress–energy tensor. $\rho_\Lambda$ and $p_\Lambda$ are the density and pressure
of the equivalent fluid, and $w$ their ratio. $\Omega_\Lambda$ is
$\rho_\Lambda/\rho_c$, where the critical density $\rho_c=3H_{0}^{2}/(8\pi G)$
is the value that makes spatial curvature vanish. $H_{0}$ is the present
expansion rate. $G$ and $c$ are Newton’s constant and the speed of light.

### The discovery

Einstein introduced the term in 1917, in a paper on cosmology, because his
equations otherwise admitted no static solution: gravity pulls, so a static
uniform universe collapses. The constant supplied a repulsion that could balance
it. Within a few years Friedmann and Lemaître had found expanding solutions, and
once Hubble’s redshifts arrived the static model was abandoned.

What Einstein thought of the term afterwards is less certain than the stories
suggest. The remark usually rendered as “my biggest blunder” is reported second
hand and should be treated as anecdote rather than quotation. The measured return
came in 1998, when two independent programmes using distant type Ia supernovae
found the expansion accelerating rather than slowing, and the constant was
reinstated as the simplest account of the data.

### The insight

$\Lambda$ is not an optional decoration. In four dimensions the only symmetric,
divergence-free two-index tensor that can be built from the metric and at most
two derivatives is a combination of $G_{\mu\nu}$ and $g_{\mu\nu}$. That is
Lovelock’s theorem, and it means the framework has exactly one spare constant
at this order. Any theory of gravity that keeps the equivalence principle and
second-order field equations will contain it.

The second half of the insight is less comfortable. Because $\Lambda$ is a
property of the vacuum rather than of any material, nothing can screen it. Matter
can be removed, cooled or shielded; a constant vacuum energy remains, and its
size is set by whatever the vacuum is made of.

### The demonstration

Adopt an expansion rate of $70$ kilometres per second per megaparsec, which is
$2.27\times10^{-18}$ inverse seconds. The critical density follows:

$$
\rho_c=\frac{3H_{0}^{2}}{8\pi G}
=\frac{3\,(2.27\times10^{-18})^{2}}{8\pi\,(6.674\times10^{-11})}
=9.20\times10^{-27}\ \text{kg m}^{-3}.
$$

With $\Omega_\Lambda=0.69$, the constant contributes
$\rho_\Lambda=6.35\times10^{-27}$ kilograms per cubic metre, an energy density of
$5.71\times10^{-10}$ joules per cubic metre. Inverting the definition gives

$$
\Lambda=\frac{8\pi G\rho_\Lambda}{c^{2}}=1.19\times10^{-52}\ \text{m}^{-2}.
$$

The check is that $\Lambda c^{2}/(3H_{0}^{2})$ returns $0.69$.

Now compare that with what a quantum field theory would predict for the vacuum.
Summing zero-point energies up to the Planck scale gives an energy density of
order $E_{P}/\ell_{P}^{3}=4.6\times10^{113}$ joules per cubic metre, about
$8\times10^{122}$ times the measured value. Cut the sum off at a lower scale and
the ratio falls, but no cutoff removes it entirely. This is the cosmological
constant problem.

The same parameters fix the age. For a flat model it is

$$
t_{0}=\frac{1}{H_{0}}\int_{0}^{1}\frac{da}{a\sqrt{\Omega_m a^{-3}+\Omega_\Lambda}},
$$

and numerical quadrature with $\Omega_m=0.31$ gives $4.21\times10^{17}$ seconds,
or $13.3$ billion years. Setting $\Omega_\Lambda=0$ with $\Omega_m=1$ reduces the
integrand to $a^{1/2}$ and the integral to $2/(3H_{0})$, which is $9.3$ billion
years. The whole difference between a universe younger than its stars and one
older than them sits in the second term under the root.

### The significance

The constant is now the backbone of the standard cosmological model. With matter
at about $0.31$ of the critical density and $\Lambda$ at $0.69$, the model fits
the microwave background, the clustering of galaxies and the supernova distances
with one set of parameters. It also fixes the future: because the density never
dilutes, the expansion approaches exponential growth and a cosmological event
horizon forms, beyond which galaxies can no longer signal us.

Two problems survive. The coincidence problem asks why the transition from
matter to $\Lambda$ is happening now, in a history fifteen billion years long
and presumably far longer ahead. The cosmological constant problem asks why the
vacuum energy is not enormous. The first is a puzzle about initial conditions;
the second is a quantitative disagreement of a hundred and twenty orders of
magnitude between two frameworks that are each well tested. That is not a matter
of taste.

### The connections

**[216](#w216)** states the Einstein field equations, of which the constant is
the one extra term the framework allows. **[220](#w220)** gives the Friedmann
equations, where $\Lambda c^{2}/3$ appears beside the density terms and sets
$\Omega_\Lambda$. **[221](#w221)** measures the expansion rate; the acceleration
shows up as a departure from the linear law at redshifts of order one, which is
why the supernova programmes looked there.

### The reflection

The constant is measured to a few per cent and explained by nothing. That
combination is rare in physics, and it locates the failure precisely: not in the
data, which fit, and not in general relativity, which predicts the term happily,
but in the absence of any account of why the vacuum should weigh what it does.
