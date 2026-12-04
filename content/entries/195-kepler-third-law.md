---
id: '195'
slug: kepler-third-law
title: Kepler’s third law
part:
  numeral: XIII
  slug: mechanics-fields
  title: Mechanics, Fields & Classical Physics
discipline: classical physics
themes:
- physics
- mechanics
- fields
expression:
  kind: math
  latex: T^{2}\propto a^{3}
  source: T²∝a³
  confidence: high
  notes: []
symbols:
- symbol: T
  meaning: the sidereal period of the orbit, the time for one revolution measured against the fixed stars, in seconds
  status: verified
- symbol: a
  meaning: the semi-major axis of the orbit in metres, equal to the radius for a circle and to half the long axis of an ellipse
  status: verified
- symbol: G
  meaning: the gravitational constant, about 6.674 × 10⁻¹¹ m³ kg⁻¹ s⁻²
  status: verified
- symbol: M
  meaning: the mass of the central body in kilograms
  status: verified
- symbol: m
  meaning: the mass of the orbiting body in kilograms
  status: verified
- symbol: π
  meaning: the ratio of a circle’s circumference to its diameter
  status: verified
- symbol: μ
  meaning: the standard gravitational parameter, equal to G M, in m³ s⁻²
  status: verified
- symbol: k
  meaning: a dimensionless factor multiplying every length in a family of similar orbits
  status: verified
connection: "an orbital period ↔ the size of the orbit"
payoff: "Why the exponent three is a fingerprint of an inverse-square force, letting orbits weigh unseen masses"
connections:
- '194'
- '196'
- '198'
sources:
- kepler1609
- kepler1619
- newton1687
status: editorial-review
accessibility:
  spoken: "T squared is proportional to a cubed, so the square of an orbit’s period grows in proportion to the cube of its semi-major axis."
  equations:
  - alt: The gravitational force on a planet of mass m at distance r, G M m over r squared, equals the centripetal force m v squared over r.
    note: force balance for a circular orbit
  - alt: The period equals two pi r divided by v, which equals two pi times the square root of r cubed divided by G M.
    note: period of a circular orbit
  - alt: T squared over a cubed for the Earth equals three point one five six times ten to the seventh, squared, divided by one point four nine six times ten to the eleventh, cubed, which equals two point nine seven times ten to the minus nineteenth seconds squared per cubic metre.
    note: numerical check in SI units
  - alt: T squared equals four pi squared a cubed divided by G times the sum of M and m.
    note: the two-body form with the mass sum
  equations:
    - alt: "The circular-orbit balance: G M m over r squared equals m v squared over r."
    - alt: "The period formula: T equals two pi r over v, which equals two pi times the square root of r cubed over G M."
    - alt: "The Earth check: T squared over a cubed equals three point one five six times ten to the seventh, squared, over one point four nine six times ten to the eleventh, cubed, which is two point nine seven times ten to the minus nineteen seconds squared per metre cubed."
    - alt: "The two-body refinement: T squared equals four pi squared a cubed over G times M plus m."
  status: auto
editorial:
  imported: false
  word_count: 1191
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
  - every figure in the demonstration was recomputed (Earth 2.97 × 10⁻¹⁹, Mars 2.97 × 10⁻¹⁹, 4π²/(GM) = 2.97 × 10⁻¹⁹, the Moon-mass correction to 5.96 × 10²⁴ kg) and matches; the constants agree with the IAU heliocentric GM (1.327 × 10²⁰ m³ s⁻²), the Moon/Earth ratio 1/81.3 and CODATA 2022 G
  - the dating (Astronomia Nova 1609, Harmonices Mundi 1619, Principia 1687) is verified against standard secondary accounts and the bibliography records (kepler1609, kepler1619, newton1687); the primary texts have not been read page-by-page
  - the step from the circular-orbit derivation to the general elliptical case is stated, not derived; it needs a mathematical review
  - the wonder's agreement claim holds with the unrounded values (ratio 1.001) but is 2.5 per cent with the rounded figures actually quoted; the body now says within a few per cent, and the first-two-laws sentence records the Epitome (fixed on 2026-11-27)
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

Mercury orbits the Sun in eighty-eight days at 0.39 astronomical units;
Neptune takes 165 years at 30. The distances differ by a factor of 77 and the
periods by 684, and 77 cubed is about 457,000 while 684 squared is about
468,000. Two ends of one system agree to within a few per cent on a single
number.

That number is not an artefact of the units. It returns for the moons of
Jupiter and for planets of other stars, and its constancy is what a law looks
like before anyone knows the cause. When Newton supplied the cause, the
exponent 3 turned out to be the signature of an inverse-square force.

### The expression

The displayed formula is a proportionality, not an equation. It says that
T²/a³ is the same for every orbit of one system, and it leaves the value of
that quotient to the force law. For Newtonian gravity the quotient is
4π²/(G(M+m)).

Three conditions come with it. The orbit must be bound, since an open orbit
has no period to compare. The system must be effectively two bodies, since a
third pulls the ellipse out of shape. The period must be sidereal, measured
against the stars, because the synodic period is a beat between two motions
and obeys no such law.

Relax them and the relation survives on average; the departures are the
material of celestial mechanics.

### The meaning

The exponent three halves is the content. Make an orbit larger while keeping
its shape, multiplying every length by k: the path grows by k and the speed
falls by √k, so the period grows by k to the power three halves. Quadruple the
size and the period grows eightfold.

So the law links two scales that are separately easy to measure. Period comes
from patience, distance from the sky, and the exchange rate belongs to the
central body. Every satellite of the Sun reports one quotient and every
satellite of Jupiter another, and comparing quotients is how the masses were
first weighed.

### The symbols

T is the sidereal period in seconds, measured against the fixed stars. a is
the semi-major axis in metres: the radius for a circle, half the long axis for
an ellipse, and the average of the closest and farthest distances. G is the
gravitational constant, 6.674 × 10⁻¹¹ m³ kg⁻¹ s⁻²; M and m are the masses of
the central and orbiting bodies in kilograms. The combination μ = GM is what
astronomy measures directly, and it is known far better than G, which is
uncertain at a few parts in 10⁵.

### The discovery

Kepler assembled the first two laws across Astronomia Nova in 1609 and the
Epitome of Copernican Astronomy (1618–1621), and published the
harmonic law a decade later in Harmonices Mundi. The order matters: the third
law was not a deduction from the other two but a separate numerical discovery,
found by comparing the periods and mean distances of the six known planets and
looking for a ratio that could be stated as a harmony.

Newton supplied the cause in the Principia of 1687, deriving the period
relation from an inverse-square force and using the Moon’s period against its
distance as a test of whether terrestrial gravity reaches that far.

The dates are standard; the primary texts still await a check against the recorded works.

### The insight

The exponent is a fingerprint of the force law. For a circular orbit
$F(r) = mv^{2}/r$, and $v = 2\pi r/T$ gives $T^{2} = 4\pi^{2}mr/F(r)$. If the
force goes as $r^{n}$, the period goes as $r^{(1-n)/2}$, so its square goes as
$r^{1-n}$. An exponent of three means $n = -2$ and nothing else.

That is what lifts the law above a curve fit, and it runs backwards too: fix
the force law and the exponent is fixed in advance. Kepler’s fit to six
planets is a measurement of gravity made with a telescope, before any
laboratory could weigh a falling body.

### The demonstration

Take a planet of mass m in a circular orbit of radius r about a star of mass
M. Gravity points to the centre and supplies the whole centripetal
acceleration:

$$
\frac{GMm}{r^{2}} = \frac{mv^{2}}{r}.
$$

Cancelling m and multiplying by r gives v² = GM/r, so the orbital speed falls
as the inverse square root of the radius. One circuit covers 2πr at that
speed:

$$
T = \frac{2\pi r}{v} = 2\pi\sqrt{\frac{r^{3}}{GM}}.
$$

Squaring gives T² = 4π²a³/(GM) with a = r. The ellipse case holds with a the
semi-major axis, though this argument fixes only the exponent, not the
independence from eccentricity.

For the Sun, GM = 1.327 × 10²⁰ m³ s⁻²; Earth’s semi-major axis is 1.496 × 10¹¹
m and its sidereal year 3.156 × 10⁷ s:

$$
\frac{T^{2}}{a^{3}} = \frac{(3.156\times10^{7})^{2}}{(1.496\times10^{11})^{3}}
= 2.97\times10^{-19}\ \mathrm{s^{2}\,m^{-3}}.
$$

Mars, with a = 2.279 × 10¹¹ m and T = 5.935 × 10⁷ s, gives the same 2.97 ×
10⁻¹⁹, and 4π²/(GM) = 39.48/(1.327 × 10²⁰) = 2.97 × 10⁻¹⁹. The units agree by
construction: GM carries m³ s⁻², its reciprocal s² m⁻³.

The one-body form is an approximation:

$$
T^{2} = \frac{4\pi^{2}a^{3}}{G(M+m)}
$$

for two comparable masses, with a the semi-major axis of the relative orbit.
The Moon shows the size of the correction. Treating the Earth as fixed gives
6.03 × 10²⁴ kg; dividing by 1 + 1/81.3 gives 5.96 × 10²⁴, against an accepted
5.97 × 10²⁴. The error was the Moon’s own mass.

### The significance

The law is a weighing machine. A moon’s period and distance give the mass of
the body it circles, which is how the Sun, the planets and the Earth were
weighed long before G was measured in a laboratory. The same arithmetic on
stars circling the centre of the Milky Way gives about four million Suns in a
region that emits no light.

It also diagnoses its own failure. In spiral galaxies the rotation speed stays
roughly constant far out instead of falling as the inverse square root. Since
v² = GM(r)/r, constant v means M(r) growing in proportion to r, long after the
visible light stops. Dark matter was inferred from that arithmetic.

### The connections

**[194](#w194)** gives the inverse-square force whose balance with the
centripetal term produces both the exponent and the constant. **[196](#w196)**
integrates Newton’s second law along the orbit to v² = GM(2/r − 1/a), which at
r = a is the same balance. **[198](#w198)** explains why a central force keeps
the orbit planar and sweeps equal areas, the reduction that gives a its
meaning.

### The reflection

The harmonic law is usually taught as a pattern that Newton explained. It is
better read as a measurement: an exponent of three is what an inverse-square
force looks like when it is seen through periods and distances. Two observable
numbers carry the shape of the interaction that produced them.
