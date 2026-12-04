---
id: '221'
slug: hubble-lemaitre-law
title: Hubble–Lemaître law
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
  latex: v=H_{0}d
  source: v=H₀d
  confidence: high
  notes: []
symbols:
  - symbol: v
    meaning: recession speed of a galaxy, the rate of change of its proper distance, in kilometres per second
    status: unverified
  - symbol: d
    meaning: proper distance to the galaxy at the present epoch, in megaparsecs
    status: unverified
  - symbol: H₀
    meaning: the present value of the expansion rate, in kilometres per second per megaparsec, which reduces to inverse seconds
    status: unverified
  - symbol: a(t)
    meaning: the dimensionless scale factor that multiplies comoving separations, conventionally set to one today
    status: unverified
  - symbol: H(t)
    meaning: the expansion rate at cosmic time t, equal to the derivative of the scale factor divided by the scale factor
    status: unverified
  - symbol: z
    meaning: redshift, the fractional stretch of wavelength; one plus z is the ratio of the scale factor now to its value at emission
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum, 2.998 times ten to the eighth metres per second
    status: unverified
connection: "a galaxy’s distance ↔ its recession speed"
payoff: "Why the relation must be linear: any other law would single out a centre that homogeneity forbids"
connections:
  - '220'
  - '211'
  - '210'
sources: []
status: editorial-review
accessibility:
  spoken: The recession speed of a galaxy equals the present expansion rate multiplied by its distance from us.
  equations:
    - alt: f of the sum of d one and d two equals f of d one plus f of d two.
      note: the additivity condition that forces the velocity field to be linear
    - alt: H nought equals seventy times ten to the third divided by three point zero eight six times ten to the twenty-second, which is two point two seven times ten to the minus eighteenth per second.
      note: converts the conventional unit of the expansion rate to inverse seconds
    - alt: z is approximately v over c, which is seven point zero times ten to the third divided by two point nine nine eight times ten to the fifth, equal to zero point zero two three three.
      note: the worked redshift of a galaxy at one hundred megaparsecs
  status: auto
editorial:
  imported: false
  word_count: 1239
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
    - Lemaître’s 1927 estimate and the content of the 1931 English translation need primary-source checking before the discovery section is final
    - the claim that the linear law is accurate to a few per cent between ten megaparsecs and a redshift of a tenth should be checked against a standard review
    - the Slipher 1917, Planck 2020 and Riess 2022 references, and the 1931 English translation of Lemaître's paper, are missing from research/references.bib (proposed in the claim-check report); claims c3 and c4 stay basis-unverified until they are added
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

Every galaxy beyond the Local Group is receding, and the farther one lies,
the faster it recedes. Read as a report about motion, that sentence puts the
Milky Way at the centre of an explosion. Read as geometry, the centre vanishes:
an observer in any galaxy would find the same proportional relation with the
same coefficient. The law matters because of that double character. It reads as
a measurement of speed and is really a measurement of how the distance between
two freely falling points changes with time.

### The expression

$v=H_{0}d$ is a proportional relation between two inferred quantities, not an
identity. The speed $v$ comes from the displacement of spectral lines; the
distance $d$ comes from a ladder of standard candles.

The relation is a first approximation with a stated range. At small distances,
peculiar velocities of a few hundred kilometres per second can swamp the
expansion; at large distances the redshift is no longer small and the relation
bends. Between ten megaparsecs and a redshift of about a tenth it holds to a few
per cent. The subscript on $H_{0}$ matters as well: the expansion rate is a
function of cosmic time, $H(t)=\dot a/a$, and $H_{0}$ is its present value, so
“constant” is a historical misnomer.

### The meaning

The mental model is a coordinate grid that stretches. Give each galaxy a fixed
comoving label, and let one dimensionless function $a(t)$ multiply all
separations. Physical distance is $a(t)$ times the difference of labels. Nothing
moves through the grid; the grid grows.

Redshift follows from the same bookkeeping: a photon’s wavelength is stretched
by the same factor as the space it crossed, so $1+z$ is the ratio of the scale
factor now to its value at emission. The raisin-cake picture captures the absence
of a centre but misleads in one respect, since dough has an edge and the universe
as described here does not. The picture is an analogy, and its limits matter.

### The symbols

$v$ is recession speed in kilometres per second, the rate of change of proper
distance. $d$ is proper distance at the present epoch, in megaparsecs. $H_{0}$ is
the present expansion rate, in kilometres per second per megaparsec, a unit that
reduces to inverse seconds. $a(t)$ is the dimensionless scale factor, equal to
one today. $H(t)$ is $\dot a/a$. $z$ is redshift, and $c$ is the
speed of light. One megaparsec is $3.086\times10^{22}$ metres.

### The discovery

The velocities came first. Vesto Slipher had measured redshifts of spiral
nebulae in the 1910s, before their nature was settled. Georges Lemaître, working
from the expanding solutions of the field equations, derived the proportional
relation in 1927 and estimated the coefficient from published data. Edwin Hubble
published a linear velocity–distance relation in 1929 with a larger sample and
Milton Humason’s redshifts. His coefficient, about $500$ kilometres per second
per megaparsec, was roughly seven times the modern value because the distance
calibration was wrong.

The naming has its own history. For decades the relation carried Hubble’s name
alone; in 2018 the International Astronomical Union recommended the compound name
used here. An English translation of Lemaître’s paper, printed in 1931, is
reported to have omitted the paragraph containing his estimate. These historical
claims are **unverified for publication**: the works that would settle them have not yet been examined, and the translation story rests on secondary
accounts.

### The insight

Linearity is not an empirical accident. It is the only velocity field that
homogeneity and isotropy permit.

Suppose $v=f(d)$ holds for every observer with the same coefficient. Take three
galaxies in a line, the middle one $d_{1}$ from the first and $d_{2}$ from the
third. The third galaxy’s speed relative to the middle is the difference of the
speeds measured from the first, so applying the law from the middle gives

$$
f(d_{1}+d_{2})=f(d_{1})+f(d_{2}).
$$

A continuous function with that property is linear, $f(d)=H d$. The
proportionality is forced by the absence of a centre, and the constant is the
same for every observer.

### The demonstration

Take $H_{0}=70$ kilometres per second per megaparsec. Since one megaparsec is
$3.086\times10^{22}$ metres,

$$
H_{0}=\frac{70\times10^{3}}{3.086\times10^{22}}\ \text{s}^{-1}
=2.27\times10^{-18}\ \text{s}^{-1},
$$

so $1/H_{0}=4.41\times10^{17}$ seconds, or $14.0$ billion years. A galaxy at
$100$ megaparsecs recedes at $7000$ kilometres per second, and dividing by
$c=2.998\times10^{5}$ kilometres per second gives

$$
z\approx\frac{v}{c}=\frac{7.0\times10^{3}}{2.998\times10^{5}}=0.0233 .
$$

An exact flat model with matter density $0.31$ and cosmological constant density
$0.69$ puts that galaxy at a luminosity distance of $101.8$ megaparsecs, so the
linear reading is $1.8$ per cent low.

Now test the claim that no observer is special. Galaxies at $10$, $60$ and $110$
megaparsecs have speeds $700$, $4200$ and $7700$ kilometres per second. From the
middle one, the outer lies at $50$ megaparsecs and recedes at $3500$ kilometres
per second. Divide: $3500/50=70$, the same constant from a different origin.

The recession speed reaches $c$ at $c/H_{0}=4.28\times10^{3}$ megaparsecs, about
$14$ billion light-years. Beyond that distance galaxies recede faster than light,
and no contradiction follows: $v$ is the rate at which a proper distance grows,
not the speed of a signal through space.

### The significance

The law supplies the depth scale of extragalactic astronomy. A measured redshift
becomes a distance, and a distance becomes a luminosity or a mass. Almost every
claim about a cluster’s mass or a galaxy’s star formation rate passes
through it.

It also fixes the age. $1/H_{0}=14.0$ billion years is the age of a universe
expanding at a constant rate; a matter-dominated model gives $9.3$ billion years,
shorter than the oldest stars, while adding a cosmological constant raises the
age to $13.3$ billion years and removes the conflict. That chain is a fit to
measured data, not a proof.

The coefficient is now contested. Distance-ladder measurements give about $73$
kilometres per second per megaparsec; the value inferred from the microwave
background within the standard model is about $67.4$. If both error budgets are
right the disagreement is above four standard deviations. Whether it means new
physics or an unrecognised systematic error is unresolved.

### The connections

**[220](#w220)** gives the Friedmann equations, in which $H=\dot a/a$ is fixed by
the energy density; the law is the kinematic face of that relation.
**[211](#w211)** treats time dilation and length contraction: cosmological
redshift is not a local Lorentz boost, and the special-relativistic Doppler
formula agrees with it only to first order in $z$. **[210](#w210)** sets out the
spacetime interval, whose Friedmann–Lemaître–Robertson–Walker form carries the
scale factor in its spatial part; differentiating proper distance produces the
law in one line.

### The reflection

The coefficient has units of inverse time, and its reciprocal is a time. That is
the precise sense in which the discovery dated the universe: it did not measure
how fast galaxies travel so much as how fast the cosmic clock runs. The linearity
that looked like evidence for a centre turned out to be the signature of its
absence.
