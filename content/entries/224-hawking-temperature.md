---
id: '224'
slug: hawking-temperature
title: Hawking temperature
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
  latex: T_{H} = \hbar c^{3}/(8\pi GMk_{B})
  source: T_H = ħc³/(8πGMk_B)
  confidence: medium
  notes:
  - 'left in math mode as variables: GMk'
symbols:
  - symbol: T_{H}
    meaning: the Hawking temperature of the black hole, measured by a distant observer, in kelvin
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant, 1.055 times ten to the minus thirty-fourth joule seconds
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: G
    meaning: Newton’s constant of gravitation
    status: unverified
  - symbol: M
    meaning: the mass of the black hole
    status: unverified
  - symbol: k_{B}
    meaning: Boltzmann’s constant, which converts energy to temperature
    status: unverified
  - symbol: κ
    meaning: the surface gravity of the horizon, the acceleration a freely falling frame would need to hover there, as measured at infinity
    status: unverified
  - symbol: β
    meaning: the inverse temperature in natural units, h bar divided by k B times T, which is a period of imaginary time
    status: unverified
  - symbol: r_{s}
    meaning: the Schwarzschild radius, twice G M divided by c squared
    status: unverified
connection: "a horizon ↔ a temperature"
payoff: "How quantum fields on a fixed classical background give a horizon a temperature, an unobserved prediction resting on untested high-energy assumptions"
connections:
  - '223'
  - '218'
  - '214'
sources: []
status: editorial-review
accessibility:
  spoken: The Hawking temperature equals h bar times the cube of the speed of light, divided by eight pi times Newton’s constant times the black hole mass times Boltzmann’s constant.
  equations:
    - alt: The Hawking temperature equals h bar times kappa divided by two pi c times Boltzmann’s constant, where kappa is the surface gravity.
      note: the general form, of which the displayed expression is the Schwarzschild case
    - alt: Near the horizon the Euclidean metric is approximately d R squared plus kappa squared R squared over c squared times d tau squared plus r s squared times the solid angle element.
      note: the near-horizon geometry whose regularity fixes the imaginary-time period
    - alt: The imaginary-time period beta equals two pi c divided by kappa, which is eight pi G M divided by c cubed, and for one solar mass is one point two four times ten to the minus fourth seconds.
      note: evaluates the period for a solar-mass black hole
    - alt: The Hawking temperature equals h bar divided by Boltzmann’s constant times beta, which is h bar c cubed divided by eight pi G M k B, equal to six point one seven times ten to the minus eighth kelvin.
      note: converts the period into a temperature
  status: auto
editorial:
  imported: false
  word_count: 1137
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
    - Hawking’s 1975 paper (Communications in Mathematical Physics 43, 199–220) and the Euclidean argument of Gibbons and Hawking (Physical Review D 15, 2738, 1977) have been checked and are proposed for the bibliography and recorded there (added 2026-11-27)
    - the 1974 Nature letter states the temperature with a prefactor that differs by a factor of two from the settled formula; the displayed eight-pi form rests on the 1975 paper
    - no observation of Hawking radiation exists; the entry must not be read as reporting a measured effect
    - the numerical lifetime uses the blackbody approximation and omits greybody factors, which change it by factors of order unity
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

A horizon is defined by what cannot come out. Nothing escapes a black hole, by
construction, and yet the object has a temperature and radiates. The temperature
belongs to no material: it is fixed by the mass alone, and inversely. A hole of
one solar mass sits at $6\times10^{-8}$ kelvin, far below the microwave
background, so it absorbs more than it emits and grows. A hole of $10^{11}$
kilograms is at $10^{12}$ kelvin and vanishes in a few billion years. The
temperature is a prediction of quantum field theory on a fixed curved
background, resting on assumptions about physics at energies never probed, and
no black hole has been observed to radiate.

### The expression

$T_{H}=\hbar c^{3}/(8\pi GMk_{B})$ is a derived result, not a definition, and it
is stated for the simplest case: a Schwarzschild hole, uncharged and not
rotating, with the temperature measured by an observer far away. The general form
for a stationary hole is

$$
T_{H}=\frac{\hbar\kappa}{2\pi c\,k_{B}},
$$

where $\kappa$ is the surface gravity; substituting $\kappa=c^{4}/(4GM)$ returns
the displayed expression.

Every factor carries a role. $\hbar$ makes the effect quantum, $G$ makes it
gravitational, $c$ makes it relativistic, $M$ sets the scale, and $k_{B}$ is
bookkeeping between joules and kelvin. The formula assumes the hole is much
larger than the Planck mass, so that spacetime is well described by classical
geometry, and it assumes the quantum fields around it are in their vacuum state.

### The meaning

Temperature is normally a property of a system with many degrees of freedom, and
a black hole appears to have none. The resolution is that temperature also
measures how the vacuum looks to an accelerated observer. Empty space is not
empty of state: which configuration counts as the vacuum depends on the motion of
whoever asks.

The inverse dependence on mass gives the dynamics. Heat capacity is negative:
radiate a little and the hole gets hotter, so it radiates faster, and the process
runs away. For stellar masses the temperature is far below the 2.725 kelvin
background, so the net flow is inward. Only small holes evaporate.

### The symbols

$T_{H}$ is the temperature at infinity, in kelvin. $\hbar=1.055\times10^{-34}$
joule seconds, $c$ the speed of light, $G$ Newton’s constant, and $M$ the hole’s
mass. $k_{B}=1.381\times10^{-23}$ joules per kelvin. $\kappa$ is the surface
gravity, with dimensions of acceleration. $\beta=\hbar/(k_{B}T)$ is the inverse
temperature, and it will turn out to be a period of imaginary time. $r_{s}$ is
the Schwarzschild radius, $2GM/c^{2}$.

### The discovery

Stephen Hawking published the result in 1974, in a short paper asking whether
black holes explode, and developed the calculation in 1975. The method was
quantum field theory on a fixed curved background: modes that fall toward the
horizon are traced back to the distant past, and the Bogoliubov transformation
between the early and late vacuum states turns out to contain a thermal spectrum.

The result was not welcome at first, and the objections were technical as well
as conceptual. It made the analogy between black hole mechanics and thermodynamics
into an identity, which meant a black hole must have entropy, which Bekenstein
had already argued. A Euclidean argument by Gibbons and Hawking later reproduced
the temperature from the periodicity of imaginary time, with no mode counting at
all. The historical detail in this section was checked against primary sources
on 2026-11-27; the 1974–1975 prefactor discrepancy is recorded in the gaps.

### The insight

The mechanism is the equivalence principle applied at a horizon. Near the
horizon, a freely falling frame sees flat space, and an observer who hovers at
fixed distance is uniformly accelerating through it. Uniformly accelerated
observers in the Minkowski vacuum detect a thermal bath at the Unruh temperature
$T=\hbar a/(2\pi c k_{B})$. The horizon’s surface gravity plays the role of that
acceleration, and the redshift from the horizon to infinity turns the local
temperature into the one in the formula.

So the horizon does not create particles by tearing them out of the vacuum. It
selects a division of the field into modes that no single observer can call
empty, and the mismatch is thermal. The vacuum is observer-dependent, and a
horizon is a particularly sharp way of changing the observer.

### The demonstration

Start with the Schwarzschild metric near $r=r_{s}$, where
$f=1-r_{s}/r\approx(r-r_{s})/r_{s}$. Put $R=2\sqrt{r_{s}(r-r_{s})}$, so that
$dR^{2}=dr^{2}/f$. The transverse part is a sphere of radius $r_{s}$, and the
time part has coefficient $c^{2}f=\kappa^{2}R^{2}/c^{2}$, with
$\kappa=c^{4}/(4GM)$. In imaginary time $\tau=it$ the metric becomes

$$
ds^{2}\approx dR^{2}+\frac{\kappa^{2}R^{2}}{c^{2}}\,d\tau^{2}
+r_{s}^{2}\,d\Omega^{2}.
$$

Set $\theta=\kappa\tau/c$. The first two terms are $dR^{2}+R^{2}d\theta^{2}$, the
metric of a flat plane in polar coordinates, which is smooth at $R=0$ only if $\theta$
has period $2\pi$. That requires $\tau$ to have period $2\pi c/\kappa$, and with
$\kappa$ evaluated for Schwarzschild,

$$
\beta=\frac{2\pi c}{\kappa}=\frac{8\pi GM}{c^{3}}.
$$

For one solar mass this is $1.238\times10^{-4}$ seconds. A thermal state has
period $\beta=\hbar/(k_{B}T)$, so

$$
T_{H}=\frac{\hbar}{k_{B}\beta}
=\frac{\hbar c^{3}}{8\pi GMk_{B}}
=6.17\times10^{-8}\ \text{K}.
$$

The arithmetic agrees with the formula evaluated directly, which is the point:
the $8\pi$ is geometry, fixed by the conical singularity, not a convention.

Three consequences follow from the same numbers. The luminosity, treating the
hole as a blackbody of radius $r_{s}$, is $4\pi r_{s}^{2}\sigma T^{4}$, which for
one solar mass is $9.0\times10^{-29}$ watts, against a mass energy of
$1.8\times10^{47}$ joules. The evaporation time is $2.1\times10^{67}$ years. And
because $T\propto1/M$, a hole of $10^{11}$ kilograms reaches
$1.2\times10^{12}$ kelvin with a lifetime of $2.7\times10^{9}$ years.

### The significance

The result made black hole thermodynamics real, and it created the information
paradox. If the radiation is exactly thermal it carries no record of what formed
the hole, and the hole’s entropy disappears with it. That conflicts with unitary
quantum mechanics, and the conflict is the sharpest known clash between the two
theories.

No Hawking radiation has been observed. Every astrophysical black hole is far
colder than the microwave background, and no primordial signal has been found.
The evidence is theoretical: several independent methods give the same result,
and state counting confirms the entropy in special cases.

One weak point remains open. Modes near the horizon are blueshifted to
arbitrarily high energies when traced back, so the derivation relies on physics
at untested scales, which is why the result guides quantum gravity rather than
settling it.

### The connections

**[223](#w223)** gives the Bekenstein–Hawking entropy, the conjugate quantity:
$dS=dMc^{2}/T$ with these two formulas reproduces the quarter. **[218](#w218)**
gives gravitational time dilation, which is the factor that converts the local
Unruh temperature at the horizon into the temperature seen at infinity.
**[214](#w214)** states the equivalence principle, which is what turns
acceleration near a horizon into a thermal bath in the first place.

### The reflection

The formula joins constants from quantum theory, relativity, gravity and
thermodynamics, and they meet in a single number with the dimensions of
temperature. What it says is not that a horizon glows brightly. It says that the
notion of an empty vacuum is tied to the observer, and that a horizon is the
place where two observers disagree most sharply about what empty means.
