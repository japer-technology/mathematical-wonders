---
id: '244'
slug: boltzmann-entropy
title: Boltzmann entropy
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
  latex: S=k_{B} \ln \Omega
  source: S=k_B ln Ω
  confidence: high
  notes: []
symbols:
  - symbol: S
    meaning: the entropy of a macrostate, in joules per kelvin
    status: verified
  - symbol: k_B
    meaning: Boltzmann’s constant, 1.381 times ten to the minus 23 joules per kelvin, which sets the scale
    status: verified
  - symbol: Ω
    meaning: the number of microstates compatible with the macrostate
    status: verified
  - symbol: W
    meaning: Boltzmann’s own letter for the same count, from the German for probability
    status: verified
  - symbol: N
    meaning: the number of independent units, particles or two-level systems
    status: verified
  - symbol: k
    meaning: the number of excited units in a two-level model
    status: verified
  - symbol: E, T
    meaning: the energy of a macrostate and the absolute temperature of the system or its reservoir
    status: verified
connection: "a count of microscopic arrangements ↔ a measurable entropy in joules per kelvin"
payoff: "Why the logarithm is forced: only it turns products of independent arrangements into sums"
connections:
  - '161'
  - '243'
  - '245'
sources:
  - boltzmann1877
  - planck1900
status: editorial-review
accessibility:
  spoken: The entropy equals Boltzmann’s constant multiplied by the natural logarithm of Omega, where Omega counts the microscopic arrangements that look like the same macroscopic state.
  equations:
    - alt: Thirty independent two-state units give an entropy of 30 times Boltzmann’s constant times the logarithm of two, which is 2.871 times ten to the minus 22 joules per kelvin.
      note: additivity check on two subsystems
    - alt: The logarithm of the binomial coefficient for N units with half excited is approximately N times the logarithm of two minus one half the logarithm of pi N over two.
      note: Stirling approximation for the two-level multiplicity
    - alt: The entropy of one mole of two-state units with both states equally occupied is the gas constant times the logarithm of two, 5.763 joules per kelvin per mole.
      note: per-mole entropy of independent two-state units
  status: auto
editorial:
  imported: false
  word_count: 1063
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
    - Boltzmann’s 1877 paper and Planck’s 1900/1901 works (which introduced S equals k log W with the constant k) were checked against the bibliography records and secondary accounts; the tombstone inscription S equals k dot log W on Boltzmann’s grave in the Vienna Zentralfriedhof is confirmed by photo documentation
    - every figure in the demonstration (30 k_B ln 2, ln of 100 choose 50, the Stirling check, R ln 2 equals 5.763, R ln three halves equals 3.37) was recomputed and matches, the body’s Stirling-correction figure for one mole was corrected on 2026-11-27 from about 34.5 to the correct value of about 27.6
    - Pauling’s 1935 paper (J. Am. Chem. Soc. 57, 2680–2684) and the Giauque–Stout measurement (0.82 cal per mole per kelvin, J. Am. Chem. Soc. 58, 1144, 1936) are verified against secondary accounts; the bibliography entries are now recorded (pauling1935, giauquestout1936); the claim bases stay unverified pending page-level checks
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

Clausius gave thermodynamics a quantity that only ever increases. Boltzmann
gave it a count. Between them sits a formula short enough to carve on a
tombstone, and it is carved on his, in Vienna: the entropy of a state is the
logarithm of the number of ways that state can be realised, multiplied by a
constant with units.

The formula converts a statement about heat into a statement about
arrangements, and so makes entropy computable from a model of molecules.
Before it, entropy was defined operationally, by integrating heat over
temperature along a reversible path. After it, one could count.

### The expression

A definition, not a theorem. It defines the entropy of a macrostate in terms
of the number of microstates compatible with it. Two conventions are in use:
$\Omega$ for the count, or $W$ from Wahrscheinlichkeit, probability, which is
Boltzmann’s own letter. The content is identical.

The conditions matter. The macrostate must be specified by macroscopic
constraints such as energy, volume and particle number. The count must be
finite, so a continuum of positions has to be coarse-grained into cells of
finite size. And the system must be in equilibrium, or at least described by a
well-defined set of compatible microstates.

The constant fixes the units: with $k_B$ in joules per kelvin, $S$ is in
joules per kelvin. Counting in another base rescales the logarithm by a
constant, so the base is a convention. Natural logarithms are standard because
they make derivatives clean.

### The meaning

Entropy is the size of a state’s description. Fix a macrostate and ask how
many distinct microscopic arrangements would look the same to a macroscopic
observer. The logarithm compresses an astronomical number into a manageable
one: $\Omega=10^{23}$ becomes about $53$.

The formula measures ignorance of a specific kind — the number of microscopic
facts that the macroscopic description fails to fix. A low-entropy state is
one whose description pins down almost everything. A high-entropy state pins
down almost nothing. That is not the observer’s ignorance in any psychological
sense; it is a property of the state, counted.

### The symbols

$S$ is entropy in joules per kelvin, $\Omega$ the number of microstates, $k_B$
the constant that converts a pure number into those units. $W$ is the same
count under Boltzmann’s letter. $N$ is the number of independent units in a
model and $k$ the number of them in an excited state, so that $\Omega$ becomes
a binomial coefficient. $E$ is the energy of a macrostate and $T$ the absolute
temperature, which enters when the count is differentiated.

### The discovery

Boltzmann developed the combinatorial argument through the 1870s, with the
paper of 1877 relating the second law to probability. Planck, deriving the
black-body spectrum in 1900 and 1901, wrote the relation with the constant $k$
and attached Boltzmann’s name to it. Related counting was in the air: Gibbs
was treating ensembles statistically in the same decades. The identification
of entropy with the logarithm of a count is nonetheless Boltzmann’s.

The tombstone in Vienna and the exact wording of the epitaph were checked on
2026-11-27: Boltzmann’s grave in the Zentralfriedhof (Gruppe 14C) carries
$S=k\log W$, and the citation details behind the dates above now rest on the
recorded works.

### The insight

Additivity forces the logarithm. Two independent systems pair their
microstates, so $\Omega_{1+2}=\Omega_1\Omega_2$, while entropy has to add. The
only continuous function that turns products into sums is a logarithm, hence
$S=k_B\ln\Omega$ with $k_B$ fixed by matching the thermodynamic definition.

That matching is a derivative. At fixed volume and particle number,
$1/T=\partial S/\partial E$. This identity is what allows a count of
arrangements to be compared with a thermometer, and the Boltzmann factor falls
out of it: a state of energy $E$ in a reservoir at temperature $T$ has
probability proportional to $e^{-E/k_BT}$, because the reservoir loses $E/T$
of entropy when it hands over that energy.

### The demonstration

Begin with $N$ distinguishable two-level units, each with energy $0$ or
$\varepsilon$. With $k$ excited, $E=k\varepsilon$ and $\Omega=\binom{N}{k}$.

First, additivity on small numbers. Ten units have $2^{10}$ arrangements and
twenty have $2^{20}$; together they have $2^{30}$, so

$$
S=30k_B\ln 2=2.871\times10^{-22}\ \text{J K}^{-1},
$$

which is exactly $10k_B\ln 2+20k_B\ln 2$. The logarithm is what makes the two
accounts agree.

Next, the size of the count. For large $N$,

$$
\ln\binom{N}{N/2}\approx N\ln 2-\tfrac12\ln\frac{\pi N}{2}.
$$

At $N=100$ the exact value is $66.7838$ and the approximation gives $66.7863$,
an error of three parts in $10^5$. A hundred coins at even odds therefore
carry $66.78\,k_B=9.22\times10^{-22}$ joules per kelvin.

Now scale up. One mole of two-state units, half in each state, has a Stirling
correction of about $27.6$ against $4.2\times10^{23}$, which is invisible, so

$$
S=R\ln 2=5.763\ \text{J K}^{-1}\text{mol}^{-1}.
$$

That is a real, measurable entropy: one mole of independent spins at equal
occupation, or a crystal with two equally likely orientations per molecule.
Pauling used a count of this kind for ice in the 1930s, taking three halves of
an orientation per molecule from the ice rules and obtaining $R\ln(3/2)=3.37$
joules per kelvin per mole, against a measured residual entropy near $3.4$.
The agreement is an empirical success of counting, not a derivation of the ice
rules.

### The significance

The formula gives the third law its exception. A perfect crystal at absolute
zero has one ground state, so $\Omega=1$ and $S=0$. A crystal with several
degenerate ground states keeps a residual entropy, and ice is the standard
case.

It also makes entropy an object of computation. The Ising model, the lattice
gas and the polymer chain are all solved by counting configurations, and
statistical mechanics became a branch of enumeration because of this
definition. And it identifies entropy with information, up to units: Shannon’s
$H=-\sum p_i\ln p_i$ reduces to $\ln\Omega$ when the $\Omega$ states are
equally likely.

### The connections

**[243](#w243)** is the law this definition explains: entropy increases
because multiplicity wins. **[245](#w245)** gives the other ensemble, since
$\ln Z$ and $\ln\Omega$ are Laplace partners and $S=k_B\ln\Omega$ at fixed
energy becomes $S=(\langle E\rangle-F)/T$ at fixed temperature.
**[161](#w161)** is the same functional form without the physical constant,
which is why information theory and thermodynamics share a vocabulary.

### The reflection

Boltzmann’s formula does not explain why entropy increases; it explains why
the question has an answer. Once entropy is a count, the second law becomes
arithmetic, and irreversibility becomes a statement about which regions of the
arrangement space are large. The definition earns its place because the count
can be computed.
