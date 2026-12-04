---
id: '223'
slug: bekenstein-hawking-entropy
title: Bekenstein–Hawking entropy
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
  latex: S = k_{B} A/(4\ell _{P}^{2})
  source: S = k_B A/(4ℓ_P²)
  confidence: high
  notes: []
symbols:
  - symbol: S
    meaning: the entropy of the black hole, in joules per kelvin
    status: unverified
  - symbol: k_{B}
    meaning: Boltzmann’s constant, 1.381 times ten to the minus twenty-third joules per kelvin
    status: unverified
  - symbol: A
    meaning: the area of the event horizon, in square metres
    status: unverified
  - symbol: ℓ_P
    meaning: the Planck length, the square root of h bar G divided by c cubed, about 1.616 times ten to the minus thirty-fifth metres
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant
    status: unverified
  - symbol: G
    meaning: Newton’s constant of gravitation
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: M
    meaning: the mass of the black hole
    status: unverified
  - symbol: r_{s}
    meaning: the Schwarzschild radius, twice G M divided by c squared
    status: unverified
  - symbol: W
    meaning: the number of microscopic states compatible with the macroscopic description
    status: unverified
connection: "information content ↔ horizon area"
payoff: "Why a semi-classical argument ties a black hole's information to horizon area, a formula tested only in special cases, not derived generally"
connections:
  - '224'
  - '255'
  - '217'
sources: []
status: editorial-review
accessibility:
  spoken: The entropy of a black hole equals Boltzmann’s constant times the area of its horizon divided by four times the square of the Planck length.
  equations:
    - alt: The area of a Schwarzschild horizon is four pi times the square of the Schwarzschild radius, which is sixteen pi G squared M squared divided by c to the fourth.
      note: the area that enters the entropy formula
    - alt: Two pi R E divided by h bar c equals two pi r s M c divided by h bar, which equals four pi G M squared divided by h bar c, which equals A divided by four Planck lengths squared.
      note: shows the black hole saturates the Bekenstein bound
    - alt: d M equals kappa divided by eight pi times d A, plus Omega d J plus Phi d Q, in units where G and c equal one.
      note: the first law of black hole mechanics
  status: auto
editorial:
  imported: false
  word_count: 1241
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
    - Bekenstein's 1972 letter (Lettere al Nuovo Cimento 4, 737-740) that began the proposal is now recorded in the bibliography (key bekenstein1972)
    - the account of Hawking's initial opposition to the entropy proposal rests on secondary reports and must be checked before publication
    - the Strominger-Vafa claim has been checked against the 1996 paper, which applies to five-dimensional extremal holes only (Physics Letters B 379, 99-104), and the paper is now recorded in the bibliography (key stromingervafa1996)
    - the first law of black hole mechanics and the Bekenstein bound are used in the record but their sources are now recorded in the bibliography (keys bardeen1973 and bekenstein1981)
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

Entropy counts arrangements. A black hole, as far as classical general relativity
is concerned, has none: its mass, charge and spin fix it completely, and two
holes with the same three numbers are the same hole. Yet the same object carries
more entropy than anything else of comparable size, roughly $10^{19}$ times a
crude estimate for the Sun. The formula that resolves the tension is strange in
one specific way. If entropy counts arrangements, the arrangements are not
distributed through the interior. They scale with the area of the horizon. The
identification is theoretical rather than observational: its support comes from
thermodynamic consistency and one string-theoretic counting in a restricted
case, not from a measurement.

### The expression

$S=k_{B}A/(4\ell_{P}^{2})$ is an identification rather than a derivation from a
complete theory. It asserts that the entropy of a black hole equals one quarter
of its horizon area measured in Planck areas, multiplied by Boltzmann’s
constant. The area $A$ is the two-dimensional area of the event horizon in the
hole’s own geometry, and the constant $1/4$ is dimensionless.

The formula is stated for a stationary black hole in general relativity, in
thermal equilibrium with its surroundings, in the limit where the hole is much
larger than the Planck length. It is a semi-classical result: gravity is treated
classically, the matter fields quantum mechanically. Nothing in the derivation
assumes what the hole was made from, and that independence is part of the claim.

### The meaning

Write entropy as $S=k_{B}\ln W$. The formula then says the number of states is
$\exp(A/4\ell_{P}^{2})$, an exponential of an area. Measured in bits, the entropy
is $A/(4\ln 2\,\ell_{P}^{2})$, about $0.36$ bits for each Planck area, or one bit
per three Planck areas.

The picture that survives is a boundary covered with degrees of freedom, four
Planck areas to each. A three-dimensional region’s worth of information fits on
its two-dimensional edge. That is the seed of the holographic principle, and it
arrived here as a thermodynamic necessity rather than a speculation about
strings.

### The symbols

$S$ is entropy in joules per kelvin, and $k_{B}=1.381\times10^{-23}$ joules per
kelvin. $A$ is horizon area in square metres. The Planck length is
$\ell_{P}=\sqrt{\hbar G/c^{3}}=1.616\times10^{-35}$ metres, which combines the
three constants that set the scale.
$\hbar$ is the reduced Planck constant, $G$ Newton’s constant, $c$ the speed of
light, $M$ the hole’s mass, and $r_{s}=2GM/c^{2}$ its Schwarzschild radius. $W$
is the number of microscopic states.

### The discovery

Jacob Bekenstein made the proposal in 1972 and 1973. His argument was not a
calculation of the coefficient but a set of consistency requirements: the area
theorem says horizon area never decreases, entropy never decreases, and dropping
a particle into a hole should raise its entropy by about one bit. Area, not
volume, was the quantity that could play the role. He left the constant
undetermined.

Stephen Hawking fixed it. His 1974 and 1975 papers on quantum field theory in
curved spacetime produced a temperature, and thermodynamics then forced the
coefficient to be one quarter. The often-repeated story that Hawking began by
trying to refute Bekenstein rests on secondary accounts and should be labelled as
such, along with the rest of this section, which is **unverified for
publication**. A genuine microscopic derivation exists for a restricted class:
in 1996, counting string states for certain extremal black holes reproduced
$A/4$ exactly.

### The insight

Black hole mechanics already looked like thermodynamics before anyone believed
the analogy. For a stationary hole the first law reads

$$
dM=\frac{\kappa}{8\pi}\,dA+\Omega\,dJ+\Phi\,dQ
\qquad(G=c=1),
$$

with $\kappa$ the surface gravity. Compare $dE=T\,dS$: the area plays the role
of entropy and surface gravity the role of temperature. The identification
$T=\kappa/2\pi$ then forces $dS=dA/4$. So the quarter is not dimensional
analysis. Dimensional analysis gives $A/\ell_{P}^{2}$ up to a number; the number comes from
the ratio between the geometric coefficient in the first law and the temperature
that quantum field theory assigns to the horizon.

### The demonstration

For a solar mass, $r_{s}=2GM/c^{2}=2.95$ kilometres and

$$
A=4\pi r_{s}^{2}=\frac{16\pi G^{2}M^{2}}{c^{4}}=1.10\times10^{8}\ \text{m}^{2}.
$$

Dividing by $\ell_{P}^{2}=2.612\times10^{-70}$ square metres gives
$A/\ell_{P}^{2}=4.20\times10^{77}$, so $S/k_{B}=1.05\times10^{77}$ and
$S=1.45\times10^{54}$ joules per kelvin.

The Bekenstein bound supplies the check. For any region of radius $R$ containing
energy $E$, the entropy cannot exceed $2\pi k_{B}RE/(\hbar c)$. Put $R=r_{s}$ and
$E=Mc^{2}$:

$$
\frac{2\pi R E}{\hbar c}=\frac{4\pi GM^{2}}{\hbar c}
=\frac{A}{4\ell_{P}^{2}}=1.05\times10^{77}.
$$

The two sides agree exactly, not approximately. A black hole saturates the
strongest entropy bound known, which is the precise sense in which it is the
densest possible store of information.

The scaling is worth stating because it is unintuitive. Entropy grows as the
square of the mass, so a hole of $10^{9}$ solar masses carries $10^{18}$ times the
entropy of a solar-mass hole, about $1.05\times10^{95}\,k_{B}$. Merge two equal
holes and the entropy of the result is four times that of either, because area
goes as mass squared.

The cosmological case closes the loop with the constant. For
$\Lambda=1.19\times10^{-52}$ inverse square metres, the horizon sits at
$r=\sqrt{3/\Lambda}=1.59\times10^{26}$ metres, with
$A=4\pi r^{2}=3.18\times10^{53}$ square metres. The same quarter gives
$S=3.0\times10^{122}\,k_{B}$, far above every other entropy counted in this
book.

### The significance

The formula is the strongest quantitative clue that gravity is holographic. An
area law for entropy is what the holographic principle generalises, and it is
what the AdS/CFT correspondence reproduces when it counts the microstates of a
black hole by counting states of a boundary field theory.

It also creates the information paradox. If a black hole has entropy, it has
states, and if it evaporates thermally those states must reappear somewhere in
the radiation. Whether they do, and how, is the sharpest known conflict between
general relativity and quantum mechanics. Applied to a cosmological horizon, the
same formula sets the largest entropy any region we can observe could hold. Any
candidate quantum gravity has to reproduce the quarter.

### The connections

**[224](#w224)** gives the Hawking temperature, the conjugate quantity: together
the two formulas satisfy $dS=dMc^{2}/T$ and reproduce the quarter. **[255](#w255)**
states the holographic principle, whose quantitative seed is this area law.
**[217](#w217)** gives the Schwarzschild solution, whose horizon radius turns the
area, and therefore the entropy, into a function of mass alone.

### The reflection

If entropy is a count of states, then a black hole’s states are indexed by its
horizon, one for every four Planck areas, and not by anything inside. That is a
counting problem posed to any future theory, stated in a formula that fits on a
line and has so far resisted every attempt to derive it in general.
