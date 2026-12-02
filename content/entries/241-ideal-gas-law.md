---
id: '241'
slug: ideal-gas-law
title: Ideal gas law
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
  latex: PV=nRT
  source: PV=nRT
  confidence: medium
  notes:
    - 'left in math mode as variables: PV, nRT'
symbols:
  - symbol: P
    meaning: absolute pressure of the gas, the force per unit area it exerts on its container
    status: unverified
  - symbol: V
    meaning: the volume occupied by the gas
    status: unverified
  - symbol: n
    meaning: the amount of gas in moles
    status: unverified
  - symbol: R
    meaning: the molar gas constant, 8.314 joules per mole per kelvin, the same for every gas
    status: unverified
  - symbol: T
    meaning: thermodynamic temperature measured in kelvin from absolute zero
    status: unverified
  - symbol: N
    meaning: the number of molecules in the sample
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant, the gas constant divided by Avogadro’s number
    status: unverified
  - symbol: m
    meaning: the mass of one molecule
    status: unverified
  - symbol: U
    meaning: the internal energy of the gas
    status: unverified
connection: "a count of molecules ↔ the pressure, volume and temperature of a dilute gas"
payoff: "The mechanical reading of pressure as momentum delivered per unit area, from which the whole law follows"
connections:
  - '242'
  - '244'
  - '245'
sources: []
status: editorial-review
accessibility:
  spoken: The pressure of a gas multiplied by its volume equals the number of moles times the gas constant times the absolute temperature.
  equations:
    - alt: The pressure equals the number of molecules times the molecular mass times the mean square speed, divided by three times the volume.
      note: pressure from molecular momentum flux
    - alt: Pressure times volume equals one third of the number of molecules times the molecular mass times the mean square speed, which equals two thirds of the internal energy.
      note: kinetic reading of the gas law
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
    - the Mariotte, Charles, Gay-Lussac and Avogadro attributions are verified against their publications, and the bibliography entries (mariotte1676, gaylussac1802, avogadro1811) are recorded (added 2026-11-27)
    - the kinetic derivation assumes a cubical box and neglects molecular collisions, and needs a reviewer's note on that simplification
    - claims c2 and c3 now carry basis maxwell1860 (Illustrations of the dynamical theory of gases, Philosophical Magazine 19, 19-32) and c4 carries vanderwaals1873 (Over de continuiteit van den gas- en vloeistoftoestand, Leiden) are proposed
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

Four quantities, measured with four instruments, obey one relation that does
not care what the gas is. Compress a sealed sample and the pressure rises as
the volume shrinks; warm it and the pressure climbs. Hydrogen, nitrogen and
carbon dioxide follow the same line, so long as the gas is dilute. The law
matters not because it is exact — it is not — but because its failures are
systematic and its successes almost total.

What it leaves out is the point. Nothing in the relation records the shape of
a molecule or the mass of its atoms. Hard spheres and complicated organic
molecules obey the same equation in the limit that matters.

### The expression

An equation of state: a relation among the quantities that fix the equilibrium
state of a fixed amount of substance. It is not an identity, and not a theorem
about all gases. “Ideal” names a limit. The molecules must occupy a negligible
fraction of the container, their interactions must contribute negligibly
compared with their kinetic energy, and the sample must sit at one temperature
and pressure.

$P$ is absolute pressure, $V$ volume, $n$ amount in moles, $T$ thermodynamic
temperature measured from absolute zero. $R$ is the same for every gas, which
is the point: the constant belongs to the units, not the substance.

Two rearrangements are used constantly. With $N$ molecules and Boltzmann’s
constant $k_B$, the law reads $PV=Nk_BT$. Written as a momentum flux it reads
$PV=\tfrac13Nm\langle v^2\rangle$.

### The meaning

Pressure times volume has the units of energy: a pascal is a newton per square
metre, so $P$ times $V$ is force times distance. The left side is an energy,
and the right side says how much — $nRT$, one term per mole per kelvin. At a
given temperature a fixed number of molecules holds a fixed pressure-volume
budget. How that budget is divided between pushing outward and spreading
through space is not fixed; $P$ and $V$ trade against each other, and the law
is a budget set by counting molecules and reading a thermometer.

The same budget explains why the law produced an absolute temperature scale.
At fixed pressure, volume falls linearly as a gas cools, and the line meets
zero about $273.15$ kelvin below the freezing point of water.

### The symbols

$P$ is absolute pressure in pascals, not the gauge pressure a tyre shop
quotes. $V$ is volume in cubic metres, $n$ amount in moles, $T$ absolute
temperature in kelvin. $R$ is the molar gas constant, $8.314$ joules per mole
per kelvin; its value follows from the definitions of mole, kelvin and joule,
and it is not measured gas by gas. $N$ counts molecules, and
$N_A=6.022\times10^{23}$ per mole gives $R=N_Ak_B$ with
$k_B=1.381\times10^{-23}$ joules per kelvin. $m$ is molecular mass and
$\langle v^2\rangle$ the mean square speed, an average over molecules rather
than over time. $U$ is internal energy.

### The discovery

The empirical pieces arrived separately. Robert Boyle reported in 1662 that
the product of pressure and volume is constant at fixed temperature; Edme
Mariotte published a similar finding in France in the 1670s. Jacques Charles
studied volume and temperature in the 1780s but left the work unpublished, and
Joseph Gay-Lussac published the linear relation in 1802. Amedeo Avogadro
proposed in 1811 that equal volumes hold equal numbers of molecules. Émile
Clapeyron combined the pieces in 1834.

The mechanical explanation came later, from August Krönig in 1856, Rudolf
Clausius in 1857, then Maxwell and Boltzmann. Those attributions are the
standard textbook account. This paragraph was checked against those works on 2026-11-27 and stands.

### The insight

Pressure is momentum delivered per unit area per unit time. Once that is
accepted, the law follows from mechanics with no further physics. A molecule
striking a wall reverses the velocity component perpendicular to it and hands
over twice that momentum. Between strikes it crosses the box and returns,
which fixes the rate.

The extra ingredient is isotropy. Nothing in a still gas prefers one
direction, so the three velocity components share the mean square speed
equally. That split is where the factor of one third comes from, and it is why
a monatomic gas has $PV=\tfrac23U$.

### The demonstration

Take a cubical box of side $L$ holding $N$ molecules, and neglect collisions
between molecules for the argument. One molecule with velocity component $v_x$
perpendicular to a chosen wall strikes it and returns after a round trip of
length $2L$. It delivers $2mv_x$ per collision in a time $2L/v_x$, so its
average force on that wall is $mv_x^2/L$. Summing over molecules and dividing
by the wall area $L^2$,

$$
P=\frac{Nm\langle v_x^2\rangle}{V}
=\frac{Nm\langle v^2\rangle}{3V},
$$

using $\langle v_x^2\rangle=\langle v^2\rangle/3$. Multiplying by the volume,

$$
PV=\tfrac13Nm\langle v^2\rangle=\tfrac23\,U .
$$

Comparing with $PV=nRT$ gives $U=\tfrac32nRT$ for a monatomic gas.

Put numbers in. One mole at $300$ K has $U=\tfrac32\times8.314\times300=3742$
joules, so $PV=\tfrac23\times3742=2494$ joules, which is indeed
$RT=8.314\times300=2494$. At one atmosphere that volume is $0.0246$ cubic
metres, or $24.6$ litres; at $273.15$ K the same calculation gives $0.02241$
cubic metres, the familiar $22.4$ litres per mole.

The relation also fixes molecular speeds. Nitrogen, with molar mass $0.02801$
kilograms per mole, has root-mean-square speed $\sqrt{3RT/M}=517$ metres per
second at $300$ K. The derivation did not assume that number and cannot be
tuned to fit it.

### The significance

The law gave thermodynamics a working substance. Every calculation of work,
heat and efficiency in the next entries integrates $P\,dV$, and $P$ must be
known as a function of $V$ before the integral can be done. It also gives the
simplest equation of state to differentiate, and the resulting $(\partial
U/\partial V)_T=0$ is what makes the free expansion and the Carnot cycle
computable.

Its failures are as useful as its successes. Molecules do occupy volume and do
attract one another, and van der Waals wrote both corrections into
$(P+an^2/V^2)(V-nb)=nRT$ in 1873. That equation predicts a critical point, and
it guided the liquefaction of hydrogen and helium. Air at room temperature is
within a fraction of a per cent of ideal behaviour.

### The connections

**[242](#w242)** needs the gas law before it can compute anything: the first
law’s work term is $\int P\,dV$, and only an equation of state turns that
integral into a number. **[245](#w245)** shows the deeper source, since the
partition function of a dilute gas is proportional to $V$ and its volume
derivative reproduces the law exactly. **[244](#w244)** supplies the
thermodynamic route, because differentiating the entropy with respect to
volume at fixed temperature returns $P/T=nR/V$.

### The reflection

The ideal gas law holds exactly for a gas that does not exist, and well enough
to have calibrated thermometers for three centuries. What it measures is not a
property of matter but a count. In the dilute limit the pressure-volume energy
of a sample is the number of molecules multiplied by the thermal energy each
carries, and the chemistry cancels out of the arithmetic.
