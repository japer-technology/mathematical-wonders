---
id: '246'
slug: gibbs-free-energy
title: Gibbs free energy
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
  latex: G=H-TS
  source: G=H-TS
  confidence: medium
  notes:
    - 'left in math mode as variables: TS'
symbols:
  - symbol: G
    meaning: the Gibbs free energy of the system, in joules
    status: unverified
  - symbol: H
    meaning: enthalpy, defined as internal energy plus pressure times volume
    status: unverified
  - symbol: T
    meaning: absolute temperature of the system and of the reservoir it sits in
    status: unverified
  - symbol: S
    meaning: entropy of the system, in joules per kelvin
    status: unverified
  - symbol: U
    meaning: internal energy, the quantity the first law accounts for
    status: unverified
  - symbol: P, V
    meaning: pressure and volume of the system, whose product carries the work done against the atmosphere
    status: unverified
  - symbol: μ
    meaning: chemical potential, the free energy cost of adding one particle of a species
    status: unverified
  - symbol: K
    meaning: the equilibrium constant of a reaction, a ratio of activities at equilibrium
    status: unverified
connection: "energy and entropy at fixed temperature and pressure ↔ the direction of chemical change"
payoff: "Why one arithmetic combination reproduces a melting point from two tabulated quantities, locating the crossover temperature exactly"
connections:
  - '242'
  - '243'
  - '245'
sources: []
status: editorial-review
accessibility:
  spoken: The Gibbs free energy equals the enthalpy minus the product of absolute temperature and entropy.
  equations:
    - alt: The entropy change of the universe equals the entropy change of the system minus the enthalpy change divided by temperature, and its being at least zero is equivalent to the Gibbs free energy change being at most zero.
      note: second law rewritten for a system at fixed temperature and pressure
    - alt: The change in Gibbs free energy for melting ice at 263.15 kelvin is 6010 joules per mole minus 263.15 kelvin times 22.0 joules per mole per kelvin, which is plus 221 joules per mole.
      note: ice melting below the melting point
    - alt: The standard Gibbs free energy change equals minus the gas constant times temperature times the logarithm of the equilibrium constant, giving an equilibrium constant of 56.5 for a standard change of minus 10 kilojoules per mole at 298.15 kelvin.
      note: equilibrium constant from standard free energy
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
    - Gibbs’s memoir is recorded as gibbs1876 (Transactions of the Connecticut Academy 3, 108–248, second part 1878); Helmholtz’s parallel treatment is recorded as helmholtz1882 (added 2026-11-27) (Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin, 1882, pages 22–39) (added 2026-11-27)
    - the thermochemical values for ice and for ATP hydrolysis are standard tabulated values and the arithmetic checked out during this review; table sources are recorded (added 2026-11-27) (crc2023, CRC Handbook of Chemistry and Physics; lehninger2017, Principles of Biochemistry) (added 2026-11-27)
    - claims c1–c3 now carry basis gibbs1876 and c4 carries lewis1923; c5 remains unsourced pending the handbook records above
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

A reaction flask sits open on a bench in a room. Its temperature is fixed by
the room and its pressure is fixed by the atmosphere; nothing else is. Under
those two constraints the quantity that decides which way a reaction runs is
neither the energy nor the entropy alone, but a combination of them with a
temperature inside it. At low temperature the energy term wins and bonds form.
At high temperature the entropy term wins and disorder spreads. The crossover
is a division, not a metaphor.

### The expression

The expression is a Legendre transform of the internal energy. It combines
enthalpy with entropy. $H=U+PV$ is the heat exchanged at constant pressure,
because the $PV$ term pays for pushing the atmosphere aside. $TS$ is the heat
that must be handed to the surroundings to create entropy $S$ at temperature
$T$. $G$ is what is left over.

The conditions matter: a closed system, at constant temperature, at constant
pressure, doing only pressure-volume work. Under those conditions a
spontaneous change has $\Delta G<0$, equilibrium has $\Delta G=0$, and a
change with $\Delta G>0$ does not happen. That criterion is the second law
rewritten for bench conditions, not a new law.

### The meaning

$G$ measures the part of the enthalpy that is not committed to the
environment. When a system produces entropy it must export that entropy as
heat at temperature $T$, and the export costs $T\Delta S$ of enthalpy. What
remains is free: available for work or for driving something else.

That is why the same reaction can run one way at one temperature and the other
way at another. The sign of $\Delta H-T\Delta S$ flips when $T$ crosses
$\Delta H/\Delta S$, a real temperature that industrial chemistry selects on
purpose.

### The symbols

$G$ is the Gibbs free energy in joules and $H$ the enthalpy, both extensive.
$T$ is absolute temperature, shared with the reservoir. $S$ is the entropy of
the system, $U$ the internal energy, $P$ and $V$ the pressure and volume whose
product accounts for work done on the atmosphere. $\mu$ is the chemical
potential, the free-energy cost of adding one particle of a species, and $K$
is the equilibrium constant. A superscript circle marks the standard state:
one bar, with specified concentrations for solutes.

### The discovery

Gibbs published the free-energy criterion in his memoir on heterogeneous
equilibrium, issued by the Connecticut Academy through the 1870s, and with it
the chemical potential. Helmholtz arrived at the constant-volume analogue, the
free energy now named after him, in the early 1880s and called it free energy
because it was the part available for work. Lewis and Randall’s textbook of
1923 turned the quantity into the working tool of chemistry.

Gibbs’s memoir was long, dense and published in a place few chemists read, and
its influence came largely through later expositors. The publication details
and that transmission were checked against the recorded works on 2026-11-27.

### The insight

The mechanism is the reservoir. Put the system in contact with a bath so large
that its temperature and pressure do not change. When the system changes at
constant pressure, the heat it exchanges is its enthalpy change, so the
entropy of the bath changes by $-\Delta H/T$. The second law applies to the
pair:

$$
\Delta S_{\text{univ}}=\Delta S-\frac{\Delta H}{T}\ \ge 0
\qquad\text{which is}\qquad \Delta G=\Delta H-T\Delta S\ \le 0 .
$$

Multiplying by $-T$ reverses the inequality, and the pressure-volume work has
already been absorbed into $H$. Minimising $G$ at fixed temperature and
pressure is therefore the same as maximising the entropy of system plus
surroundings. $G$ is the Legendre transform that trades the extensive
variables $S$ and $V$ for their conjugate intensive partners.

### The demonstration

Consider one mole of ice at one bar, melting to water. The enthalpy of fusion
is $6.01$ kilojoules per mole and the entropy of fusion is $22.0$ joules per
mole per kelvin.

At $273.15$ K, $\Delta G=6010-273.15\times22.0=+0.7$ joules per mole. That is
zero to within the rounding of the quoted values, which is the correct answer
at the melting point: ice and water are in equilibrium. Computing $\Delta S$
as $\Delta H/T$ at the transition makes the residual vanish by construction.

Below the melting point the same arithmetic reverses the sign:

$$
\Delta G=6010-263.15\times22.0=+221\ \text{J mol}^{-1}.
$$

Positive, so melting is not spontaneous and water freezes. At $283.15$ K the
result is $-219$ joules per mole, so ice melts. The crossover lies at $\Delta
H/\Delta S=6010/22.0=273.2$ K, within a tenth of a kelvin of the measured
melting point. Two independently tabulated quantities have reproduced a phase
transition temperature, which is the test the formula has to pass.

Equilibrium constants follow from the same function. For a reaction with
standard free energy change $\Delta G^\circ$ at temperature $T$,

$$
\Delta G^\circ=-RT\ln K\quad\Longrightarrow\quad K=e^{-\Delta G^\circ/RT}=56.5
$$

for $\Delta G^\circ=-10.0$ kilojoules per mole at $298.15$ K. Each factor of
ten in $K$ costs $RT\ln 10=5.71$ kilojoules per mole at room temperature,
which is a useful price to carry in the head.

### The significance

Phase diagrams are read off $G$ surfaces. The stable phase at any temperature
and pressure is the one with the lowest $G$, coexistence is where two surfaces
cross, and the Clapeyron equation follows from matching their slopes. Chemical
equilibrium follows from $\Delta G=0$, so yields become calculable rather than
empirical.

Biochemistry runs on the same term. Hydrolysis of ATP has a standard free
energy change near $-30$ kilojoules per mole, and coupling it to an
unfavourable step can drive that step, which is how a cell pays for assembling
molecules that would rather fall apart. In metallurgy, the Ellingham diagram
ranks oxides by the temperature at which their formation free energy crosses
that of carbon monoxide, and it is the reason aluminium is smelted
electrolytically rather than with carbon.

### The connections

**[242](#w242)** supplies the enthalpy, since $H=U+PV$ is a construction of
the first law and the constant-pressure heat is $\Delta H$. **[243](#w243)**
is the inequality that $\Delta G\le 0$ restates for a system held at fixed
temperature and pressure. **[245](#w245)** gives the statistical route,
because $G=-k_BT\ln Z+PV$ expresses the same function as a logarithm of the
partition function.

### The reflection

$G$ does not say how fast a change will be. Diamond at room temperature is
metastable: the free energy of conversion to graphite is negative, and the
conversion does not happen on any human timescale. Thermodynamics gives the
destination, not the timetable.
