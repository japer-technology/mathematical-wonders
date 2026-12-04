---
id: '247'
slug: stefan-boltzmann-law
title: Stefan–Boltzmann law
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: statistical mechanics and complexity
themes:
  - entropy
  - emergence
  - information
expression:
  kind: math
  latex: P/A=\sigma T^{4}
  source: P/A=σT⁴
  confidence: high
  notes: []
symbols:
  - symbol: P
    meaning: total power radiated by the body, in watts
    status: verified
  - symbol: A
    meaning: emitting surface area, in square metres, so that P/A is a flux
    status: verified
  - symbol: T
    meaning: thermodynamic temperature of the body in kelvin
    status: verified
  - symbol: σ
    meaning: the Stefan–Boltzmann constant, 5.670374419 times ten to the minus eight in SI units
    status: verified
  - symbol: ε
    meaning: emissivity of a real surface, between zero and one, replacing one for a black body
    status: verified
  - symbol: h
    meaning: Planck’s constant, appearing in the spectral distribution that is integrated
    status: verified
  - symbol: k_B
    meaning: Boltzmann’s constant, which sets the thermal energy scale
    status: verified
  - symbol: c
    meaning: speed of light in vacuum
    status: verified
  - symbol: ν
    meaning: frequency of the radiation, in hertz
    status: verified
  - symbol: x
    meaning: the dimensionless ratio h times nu divided by k_B times T
    status: verified
  - symbol: u
    meaning: energy density of the radiation field inside a cavity at temperature T
    status: verified
connection: "surface temperature ↔ the power a surface radiates"
payoff: "Why a fourth power emerges from a spectrum with no scale of its own, its constant assembled from fundamental constants"
connections:
  - '245'
  - '225'
  - '223'
sources:
  - stefan1879
  - boltzmann1884
  - planck1900
  - codata2022
status: editorial-review
accessibility:
  spoken: The power radiated per unit area of a black body equals the Stefan–Boltzmann constant times the fourth power of its absolute temperature.
  equations:
    - alt: The power per unit area equals two pi h over c squared, times the integral from zero to infinity of nu cubed divided by e to the power h nu over k T minus one, with respect to nu.
      note: Planck’s spectral radiance integrated over the outward hemisphere
    - alt: The power per unit area equals two pi k-fourth over h cubed c squared, times T to the fourth, times the integral from zero to infinity of x cubed divided by e to the x minus one, with respect to x.
      note: the substitution that separates temperature from the spectral shape
    - alt: sigma equals two pi to the fifth times k-fourth, divided by fifteen h cubed c squared.
      note: the constant expressed through fundamental constants
  status: auto
editorial:
  imported: false
  word_count: 1202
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
    - Stefan’s 1879 paper (Sitzungsber. Wien 79, 391–428), its use of Dulong–Petit and Tyndall data, and Boltzmann’s 1884 derivation (Ann. Phys. 258, 291–294) were checked against the bibliography records and history-of-physics accounts; the stefan1879 entry in the bibliography now records the page range 391–428 (updated on 2026-11-27)
    - sigma equals two pi to the fifth k to the fourth over fifteen h cubed c squared, giving 5.6703744192 × 10⁻⁸, was recomputed from the exact SI constants and matches the CODATA 2022 value (codata2022); the Simpson-rule and π⁴/15 checks were recomputed
    - the Sun, Earth and greenhouse figures (6.294 × 10⁷ W m⁻², 3.828 × 10²⁶ W, 390 W m⁻², 238 W m⁻², 254.6 K, the 33 K gap) were recomputed and match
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

Iron pulled from a forge glows dull red at 900 K and white at 2800 K. The light
shifts colour, and the total power leaving each square metre rises by two orders of
magnitude as the temperature triples. Doubling the absolute temperature alone
multiplies the flux by sixteen. A radiator at 350 K emits nothing visible, while a
filament at 2800 K lights a room. The difference is a fourth power working on a modest
ratio.

The law behind that arithmetic began as an empirical fit to cooling data, was
derived thermodynamically without any knowledge of quanta, and then became
computable from Planck’s constant, Boltzmann’s constant and the speed of light.

### The expression

The displayed relation is a proportionality law with a dimensionful constant,
not a dimensionless identity: the total power radiated per unit area by a black
body is proportional to the fourth power of its absolute temperature. The word
“black” carries conditions. The body absorbs everything falling on it, emits the
maximum possible at each wavelength, sits in thermal equilibrium under a single
temperature, and is large compared with the wavelengths it emits.

Real surfaces use $P/A=\varepsilon\sigma T^{4}$ with an emissivity
$\varepsilon$ between zero and one. The equation is already integrated over all
wavelengths and all outward directions, and that integration is where the fourth
power comes from.

### The meaning

Temperature here is not brightness. It fixes the energy density of the radiation
field with which the body is in equilibrium, and for blackbody radiation that
density is $u=aT^{4}$ with $a=4\sigma/c$. The flux is not $uc$, because
radiation arrives equally from all directions and only the normal component
carries energy through a surface, leaving a factor of one quarter. Hence
$P/A=(c/4)u=\sigma T^{4}$.

The law converts an energy density into an outward flow. The fourth power
belongs to the density, where it comes from counting photon states; the quarter
belongs to the geometry of a surface that sees half of space at a slant.

### The symbols

$P$ is total radiated power in watts and $A$ the emitting area in square metres,
so $P/A$ is a flux in watts per square metre. $T$ is thermodynamic temperature
in kelvin, never Celsius; a wrong zero is fatal to a fourth power. $\sigma$ is
the Stefan–Boltzmann constant, $5.670\,374\,419\times10^{-8}$ in SI units.

The demonstration uses $h$, Planck’s constant; $k_B$, Boltzmann’s constant; $c$,
the speed of light; $\nu$, frequency in hertz; $x=h\nu/(k_BT)$, a dimensionless
ratio; $u$, energy density; and $a=4\sigma/c$. The symbol $\varepsilon$ above is
emissivity.

### The discovery

Josef Stefan inferred the fourth-power law in 1879 from measurements of cooling,
including older data due to Dulong and Petit. Ludwig Boltzmann derived it in
1884 by treating radiation as a working fluid with pressure one third of its
energy density and running a reversible cycle on it. That argument fixes the
exponent and the structure but not the constant, since thermodynamics can only
relate one thermal quantity to another.

The constant became computable in 1900, when Planck’s spectral distribution made
the radiation field a countable set of oscillators. The dates and priority
details were checked against the recorded works on 2026-11-27.

### The insight

The mechanism is scaling. Planck’s distribution depends on frequency only
through $h\nu/(k_BT)$, so changing the temperature stretches the spectrum
horizontally and lifts it vertically without altering its shape. Whenever a
family of curves is generated by rescaling one curve, the integral must be a
pure number times the scale raised to whatever power the rescaling supplies.
Here $\nu^{3}$ contributes $T^{3}$ and the integration measure one more power of
$T$, so the total goes as $T^{4}$.

The shape integral is dimensionless: $\pi^{4}/15$, the integral of
$x^{3}/(e^{x}-1)$. That number carries the photon statistics, and nothing about
the material enters it. One constant therefore serves for stars and for
soldering irons.

### The demonstration

Integrate Planck’s spectral radiance over frequency and over the outward
hemisphere. The cosine-weighted integral over solid angle supplies a factor
$\pi$, leaving

$$
\frac{P}{A}=\frac{2\pi h}{c^{2}}\int_{0}^{\infty}
\frac{\nu^{3}}{e^{h\nu/k_BT}-1}\,d\nu .
$$

The substitution $x=h\nu/(k_BT)$ isolates the temperature:

$$
\frac{P}{A}=\frac{2\pi k_B^{4}}{h^{3}c^{2}}\,T^{4}
\int_{0}^{\infty}\frac{x^{3}}{e^{x}-1}\,dx .
$$

The remaining integral is a pure number. Simpson’s rule from zero to sixty gives
$6.4939394$; the closed form $\pi^{4}/15$ gives $6.4939394023$. Collecting
constants,

$$
\sigma=\frac{2\pi^{5}k_B^{4}}{15h^{3}c^{2}} .
$$

Substituting $k_B=1.380649\times10^{-23}$, $h=6.62607015\times10^{-34}$ and
$c=2.99792458\times10^{8}$ gives $5.6703744192\times10^{-8}$, the measured value
to ten significant figures. Three of those constants are fixed by the
redefinition of the SI units, so the agreement is a test rather than a
tautology.

Apply it to the Sun. At $T=5772$ K the surface flux is $6.294\times10^{7}$
W m⁻²; multiplying by $4\pi R^{2}$ with $R=6.957\times10^{8}$ m gives
$3.828\times10^{26}$ W, the accepted luminosity. For the Earth at 288 K the
emitted flux is 390 W m⁻², while an absorbed 238 W m⁻² from a solar constant of
1361 W m⁻² and an albedo of 0.30 requires only 254.6 K. The 33 K gap is what an
atmosphere does.

### The significance

Astrophysics got its first stellar measuring chain from this law: a spectrum
gives a temperature, the law gives a flux, and a measured flux at Earth gives a
surface area and hence a radius. That chain put real axes on the
Hertzsprung–Russell diagram.

Climate physics runs it backwards. Absorbed sunlight is fixed by albedo and
distance, and the law says what temperature must radiate it away. Incandescent
lighting is bounded by it too: a filament at 2800 K puts only a small fraction
of its output in the visible band. And a black hole has $T\propto1/M$ with
$A\propto M^{2}$, so $\sigma T^{4}A$ falls as $M^{-2}$ and small holes
evaporate violently.

### The connections

**[245](#w245)** builds the photon-gas partition function; differentiating its
logarithm gives an energy density going as $T^{4}$, which is what this law
radiates. **[225](#w225)** states the Planck relation, and the quantum of action
enters $\sigma$ as $h^{-3}$. **[223](#w223)** gives the Hawking temperature and
the Bekenstein–Hawking entropy; inserting $T\propto1/M$ and $A\propto M^{2}$
into $\sigma T^{4}A$ produces the $M^{-2}$ luminosity.

### The reflection

A poker and a star obey the same four symbols, and the constant between them can
be assembled from three numbers belonging to the microscopic world. The fourth
power is the signature of a spectrum with no scale of its own: temperature alone
decides the shape, so the integral can only follow the scale. When a
macroscopic measurement reproduces $h$ and $k_B$ to ten digits, the quantum has
already been at work in the object measured.
