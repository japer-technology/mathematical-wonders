---
id: '245'
slug: partition-function
title: Partition function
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
  latex: Z=\sum _{i} e^{-\beta E_{i}}
  source: Z=Σ_i e^{-βE_i}
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: Z
    meaning: the partition function, a weighted count of the accessible states of the system
    status: unverified
  - symbol: β
    meaning: the inverse temperature, defined as one divided by Boltzmann’s constant times absolute temperature
    status: unverified
  - symbol: E_i
    meaning: the energy of the i-th microstate
    status: unverified
  - symbol: i
    meaning: an index running over every microstate, not every energy level
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant, 1.381 times ten to the minus 23 joules per kelvin
    status: unverified
  - symbol: T
    meaning: absolute temperature of the reservoir the system is in contact with
    status: unverified
  - symbol: F
    meaning: the Helmholtz free energy, equal to minus k B T times the logarithm of Z
    status: unverified
  - symbol: ε
    meaning: the energy gap between the two states of the two-level model
    status: unverified
connection: "one weighted sum over states ↔ the whole of equilibrium thermodynamics"
payoff: "Why the exponential weight is forced: independent systems must factorise, and temperature must match a thermometer"
connections:
  - '241'
  - '244'
  - '246'
sources: []
status: editorial-review
accessibility:
  spoken: Z equals the sum over all states i of e to the power minus beta times the energy of that state, where beta is one over Boltzmann’s constant times temperature.
  equations:
    - alt: For a two-level system with gap epsilon, Z equals one plus e to the power minus beta epsilon, and the mean energy equals minus the derivative of the logarithm of Z with respect to beta, which is epsilon divided by e to the power beta epsilon plus one.
      note: two-level partition function and its first derivative
    - alt: The heat capacity equals Boltzmann’s constant times beta epsilon squared times e to the power beta epsilon, all divided by the square of one plus e to the power beta epsilon.
      note: Schottky heat capacity of a two-level system
  status: auto
editorial:
  imported: false
  word_count: 1181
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
    - the attribution of the letter Z and the term Zustandssumme to a particular author awaits a check against the recorded works
    - the derivation assumes weak coupling to a reservoir and needs a reviewer’s note on that idealisation
    - claims c1–c3 now carry basis gibbs1902; Boltzmann’s exponential weighting is recorded as boltzmann1868 (added 2026-11-27)
    - the non-analyticity claim c5 is recorded as leeyang1952 (added 2026-11-27) (Physical Review 87, 404 and 410), and the textbook derivations of c4 and c6 as blundell2009 (Concepts in Thermal Physics, second edition)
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

Almost every quantity in equilibrium thermodynamics can be obtained from one
sum. Energy, heat capacity, pressure, entropy and free energy are each a
derivative of it. The sum is a weighted count of states, and its German name,
Zustandssumme, says exactly that. There is no physics in the definition beyond
the weights. The physics is in what the weights are forced to be.

That is the part worth understanding, and it is why statistical mechanics
became a subject rather than a shelf of integrals.

### The expression

The expression defines a weighted count: a sum over microstates $i$, each
contributing $e^{-\beta E_i}$, with $\beta=1/(k_BT)$. The sum runs over
states, not energies. When several states share an energy, each contributes
separately, or one writes a sum over levels with a degeneracy $g(E)$.

The conditions matter. The system exchanges energy with a reservoir at
temperature $T$, exchanges no particles, and has fixed volume. The spectrum
may be discrete, or the sum becomes an integral over phase space with the
appropriate measure. This is the canonical ensemble. Letting particle number
vary adds a factor $e^{\beta\mu N}$ and gives the grand canonical sum.

The letter $Z$ is conventionally read as Zustandssumme, though the history of
the letter needs checking; some texts use $Q$ instead.

### The meaning

$Z$ is a normaliser that turns weights into probabilities. The probability of
state $i$ is $e^{-\beta E_i}/Z$, and $Z$ is the number that makes them sum to
one. That sounds like a technicality. It is not, because the normaliser
depends on temperature, and differentiating a normaliser with respect to the
quantity it normalises returns an average.

Read another way, $Z$ is a Laplace transform of the density of states: it
turns a function of energy into a function of temperature. Every thermodynamic
quantity is then a derivative of that transform, and thermodynamics becomes
the algebra of those derivatives.

### The symbols

$Z$ is the partition function, a pure number when the sum is discrete.
$\beta=1/(k_BT)$ is the inverse temperature, in reciprocal joules, so that
$\beta E_i$ is dimensionless. $E_i$ is the energy of microstate $i$, and $i$
labels microstates rather than levels. $k_B$ is Boltzmann’s constant and $T$
the reservoir temperature. $F=-k_BT\ln Z$ is the Helmholtz free energy. In the
worked example $\varepsilon$ is the gap between two levels.

### The discovery

The exponential weighting is Boltzmann’s, and the systematic use of the
canonical ensemble is Gibbs’s, in his 1902 book on statistical mechanics.
Planck had already summed over oscillator states in 1900 and 1901 to obtain
the black-body spectrum, which is where the constant and the exponential form
entered physics together. The arrangement of the sum into a generating object,
and the habit of calling it a partition function, came with the ensemble
formalism.

The letter and the German name are later textbook conventions. Their
attribution was investigated on 2026-11-27 and remains a recorded gap.

### The insight

Why the weight must be exponential. Take two weakly coupled systems that can
exchange energy, and require that their joint probability factorise when they
are independent: $p(E_1+E_2)=p(E_1)p(E_2)$. The only continuous positive
solutions are exponentials, so $p(E)\propto e^{-\beta E}$ for some constant
$\beta$.

Identifying $\beta$ with $1/(k_BT)$ is the second step, and it comes from
matching $1/T=\partial S/\partial E$ to the thermodynamic temperature. Once
that is done the sum factorises too, $Z_{1+2}=Z_1Z_2$, so $\ln Z$ is additive
and can serve as an extensive potential. A definition that looked arbitrary is
forced by two requirements: independent systems must compose, and temperature
must mean what a thermometer says.

### The demonstration

The simplest case is a two-level system with energies $0$ and $\varepsilon$. Then

$$
Z=1+e^{-\beta\varepsilon},\qquad
\langle E\rangle=-\frac{\partial\ln Z}{\partial\beta}
=\frac{\varepsilon}{e^{\beta\varepsilon}+1}.
$$

With $\varepsilon=1.0\times10^{-21}$ joule at $T=300$ K,
$k_BT=4.142\times10^{-21}$ joule and $\beta\varepsilon=0.2414$. Then
$e^{-\beta\varepsilon}=0.7856$, $Z=1.7856$, and the excited state carries
probability $0.4399$. The mean energy is
$0.4399\,\varepsilon=4.40\times10^{-22}$ joule, a little under half the gap,
which is what a temperature four times larger than the gap should give.

Differentiate again for the heat capacity:

$$
C=k_B(\beta\varepsilon)^2\frac{e^{\beta\varepsilon}}{(1+e^{\beta\varepsilon})^2}.
$$

At the same temperature this is $0.0144\,k_B$ per system. The number is small
because both states are nearly equally occupied: adding heat hardly changes
the populations, so the system absorbs little. The capacity peaks where
$x\tanh x=1$ with $x=\beta\varepsilon/2$, which gives
$k_BT=0.417\,\varepsilon$ and a height of $0.439\,k_B$ per system. That hump
is the Schottky anomaly.

As a final check, take $F=-k_BT\ln Z=-2.401\times10^{-21}$ joule and
$S=(\langle E\rangle-F)/T$. The result is $9.47\times10^{-24}$ joule per
kelvin, which is $0.990$ of $k_B\ln 2$, the entropy of two equally likely
states. The partition function has produced the entropy of the model without
any separate counting.

### The significance

For a dilute gas the single-particle sum is $Z_1=V/\lambda^3$, where
$\lambda=h/\sqrt{2\pi mk_BT}$ is the thermal de Broglie wavelength. For
nitrogen at $300$ K, $\lambda=1.90\times10^{-11}$ metre, so one cubic
centimetre gives $Z_1=1.45\times10^{26}$. Differentiating $\ln Z$ with respect
to volume returns $P=Nk_BT/V$, which is the ideal gas law derived rather than
assumed, and the entropy that follows is the Sackur–Tetrode formula.

The partition function is also where phase transitions live. A transition
appears as a non-analyticity of $\ln Z$ in the thermodynamic limit, which is
why the Ising model and its exact solution mattered so much. In quantum
mechanics the sum becomes a trace of $e^{-\beta\hat H}$, and symmetrising or
antisymmetrising it produces Bose–Einstein and Fermi–Dirac statistics. Monte
Carlo methods estimate ratios of partition functions, which is why the object
sits at the meeting point of theory and computation.

### The connections

**[241](#w241)** is the gas law recovered from $Z_1\propto V$ by one
derivative. **[244](#w244)** is the other ensemble: $\ln\Omega$ counts states
at fixed energy while $\ln Z$ weights them at fixed temperature, and the two
are related by a Laplace transform. **[246](#w246)** is the free energy that
$Z$ delivers directly, since $G=-k_BT\ln Z+PV$ converts the canonical result
into the constant-pressure one.

### The reflection

$Z$ is not an average of anything. It is the normalising denominator of the
Boltzmann distribution, and it carries all of equilibrium thermodynamics
because differentiating a normaliser asks how the distribution responds to a
change of temperature. The weight is forced, the factorisation follows, and
the rest is calculus.
