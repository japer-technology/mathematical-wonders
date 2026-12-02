---
id: '194'
slug: newton-universal-gravitation
title: Newton’s universal gravitation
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
  latex: F=Gm_{1}m_{2}/r^{2}
  source: F=Gm₁m₂/r²
  confidence: medium
  notes:
    - 'left in math mode as variables: Gm'
symbols:
  - symbol: F
    meaning: the magnitude of the gravitational force between the two bodies, in newtons, directed along the line joining their centres
    status: unverified
  - symbol: G
    meaning: the gravitational constant, about 6.674 × 10⁻¹¹ cubic metres per kilogram per second squared
    status: unverified
  - symbol: m₁, m₂
    meaning: the masses of the two attracting bodies, in kilograms
    status: unverified
  - symbol: r
    meaning: the distance between the centres of the two bodies, in metres, not the distance between their surfaces
    status: unverified
  - symbol: M, R
    meaning: the mass and radius of the central body when one mass dominates, as for the Earth and the Moon
    status: unverified
  - symbol: g
    meaning: the gravitational field strength, the force per unit mass, in metres per second squared
    status: unverified
  - symbol: U
    meaning: the gravitational potential energy of the pair, negative and zero at infinite separation
    status: unverified
  - symbol: L
    meaning: the angular momentum of an orbiting body, constant because gravity is a central force
    status: unverified
connection: "a falling apple ↔ the orbit of the Moon"
payoff: "The effective-potential trick that turns any central-force orbit into a one-dimensional problem, and why only two force laws close every orbit"
connections:
  - '195'
  - '193'
  - '196'
sources: []
status: editorial-review
accessibility:
  spoken: The gravitational force between two bodies equals the gravitational constant times the product of their two masses, divided by the square of the distance between their centres.
  equations:
    - alt: The effective potential equals minus G M m divided by r, plus L squared divided by two m r squared.
      note: the one-dimensional radial problem for an orbit
    - alt: g equals G M divided by R squared, which is six point six seven four times ten to the minus eleven times five point nine seven two times ten to the twenty four, divided by six point three seven one times ten to the sixth squared, giving nine point eight two metres per second squared.
      note: surface gravity from the mass and radius of the Earth
    - alt: The ratio of the surface gravitational acceleration to the Moon’s gravitational acceleration equals the square of the ratio of the Moon’s distance to the Earth’s radius, which is sixty point three four squared, about three thousand six hundred and forty.
      note: the inverse-square comparison in the Moon test
    - alt: Four pi squared times the cube of the orbital radius divided by the square of the orbital period equals four point zero two times ten to the fourteenth cubic metres per second squared.
      note: the Kepler cross-check on the Moon’s orbit
  status: auto
editorial:
  imported: false
  word_count: 1142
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
    - the priority dispute with Hooke needs its recorded source checked and a reading of the relevant correspondence before the discovery section can be treated as settled
    - the claim that Newton delayed publication over a wrong figure for the Earth’s radius is traditional and needs a primary source
    - the Bertrand 1873 closed-orbit theorem, Einstein's 1915 Mercury calculation and the modern CODATA value of G lack entries in research/references.bib (proposed in the claim-check report); claims c3, c5 and c6 stay basis-unverified until then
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

The Moon falls towards the Earth at every instant and never arrives. That
sentence was arithmetic before it was poetry. Compare the acceleration of an
apple with the acceleration of the Moon, and the two differ by the square of
the ratio of the Earth’s radius to the Moon’s distance. One rule covers both,
and the boundary between terrestrial and celestial motion disappears.

The rule is also strangely modest. It says nothing about why mass attracts
mass. It supplies a strength, a direction and a dependence on distance, and
leaves the mechanism blank — a gap Newton declined to fill, and one that
general relativity replaced rather than closed.

### The expression

The displayed line gives the magnitude of an attractive force between two
bodies, acting along the line that joins their centres. As a vector it points
along that line, with a minus sign because the force pulls rather than pushes.
It holds for point masses, and for uniform spheres at any separation greater
than the sum of their radii, since a sphere attracts as though its mass sat at
its centre.

$r$ is measured between centres, not between surfaces. For a satellite a few
hundred kilometres up, the distance is the Earth’s radius plus the altitude.
The law also assumes that the bodies are slow compared with light and that no
third body intervenes; both assumptions fail in the strong-field cases where
general relativity takes over.

### The meaning

The inverse square is geometry. Spread a fixed influence over the surface of a
sphere and its strength falls as the area, which grows as the square of the
radius. The product of the masses is a different kind of statement: each body
responds to the other’s mass, so the force is symmetric and the Earth pulls
the apple exactly as hard as the apple pulls the Earth.

$G$ is absurdly small. Two one-kilogram masses a metre apart attract with a
force of $6.674\times10^{-11}$ newtons, about seven parts in a trillion of the
weight of one kilogram. Gravity is negligible between laboratory objects and
dominant in the sky only because one side of the comparison is a planet.

### The symbols

$F$ is the force magnitude in newtons. $G$ is the gravitational constant,
$6.674\times10^{-11}$ m$^{3}$ kg$^{-1}$ s$^{-2}$; its units follow from the
equation, since $Gm_1m_2/r^{2}$ must come out in newtons. $m_1$ and $m_2$ are
the two masses in kilograms, and $r$ is the centre-to-centre separation in
metres. When one body dominates, its mass is written $M$ and its radius $R$.
Then $g=GM/R^{2}$ is the field strength at the surface, and $U=-GMm/r$ is the
potential energy of a small mass $m$, negative by convention and zero at
infinite separation.

### The discovery

The inverse-square dependence was not Newton’s alone. Robert Hooke,
Christopher Wren and Edmond Halley discussed it in the 1670s and 1680s, and
Hooke pressed a priority claim afterwards. What Newton supplied in the
Principia of 1687 was the demonstration that an inverse-square force produces
elliptical orbits, and the numerical check against the Moon. That check, in
Book III, is the step that turned a plausible proportionality into a
quantitative law.

The constant itself was weighed a century later. Henry Cavendish’s experiment
of 1798 measured the attraction between lead spheres and reported the density
of the Earth; the value of $G$ is a modern reading of his result. The story
that Newton delayed publication for twenty years because of a bad figure for
the Earth’s radius is traditional, and rests on later anecdote rather than on
documents.

### The insight

Because the force is central, it exerts no torque, so the angular momentum of
the orbiting body is conserved and the motion stays in a plane. That single
fact reduces a three-dimensional problem to one radial coordinate, and the
orbit becomes a one-dimensional problem in an effective potential:

$$
V_{\text{eff}}(r)=-\frac{GMm}{r}+\frac{L^{2}}{2mr^{2}}.
$$

The first term pulls inward and the second, the centrifugal barrier, pushes
outward. A bound orbit oscillates between two radii where the effective energy
cuts the curve, and the shape of the resulting path depends on the exponent.
Joseph Bertrand showed in 1873 that only the inverse square and the linear
spring force give closed orbits for every bound set of initial conditions,
which is why planetary paths are simple ellipses rather than slowly turning
rosettes.

### The demonstration

Put $G=6.674\times10^{-11}$, the Earth’s mass $M=5.972\times10^{24}$ kg and
its radius $R=6.371\times10^{6}$ m into the formula. The field at the surface
is

$$
g=\frac{GM}{R^{2}}=\frac{(6.674\times10^{-11})(5.972\times10^{24})}{(6.371\times10^{6})^{2}}
=9.820\ \text{m s}^{-2}.
$$

At the Moon’s distance $r=3.844\times10^{8}$ m the same formula gives
$a=2.697\times10^{-3}$ m s$^{-2}$. The ratio is

$$
\frac{g}{a}=\left(\frac{r}{R}\right)^{2}=60.34^{2}=3640,
$$

and $9.820/3640=2.697\times10^{-3}$, so the two routes agree by construction.
What makes this a test rather than a tautology is the independent measurement
of $r$ by parallax and of $g$ by pendulum: the inverse square then predicts
the Moon’s acceleration, and the Moon’s orbital period must confirm it.

It does. A sidereal period of $27.32$ days is $2.360\times10^{6}$ s, so

$$
\frac{4\pi^{2}r^{3}}{T^{2}}=4.02\times10^{14}\ \text{m}^{3}\ \text{s}^{-2},
$$

against $G(M+m)=4.03\times10^{14}$ for the Earth–Moon pair. The agreement is
within 0.3 per cent. Using the Earth’s mass alone gives $3.99\times10^{14}$,
about 1 per cent low, and that discrepancy is the Moon’s own mass: the two
bodies orbit their common centre, so the period measures the sum, not the
Earth alone.

### The significance

With the law in hand, the solar system became a calculation. Kepler’s third
law follows by equating gravitational and centripetal acceleration, and the
masses of the Sun and planets follow from observed periods and distances; the
Sun’s mass comes out at $1.99\times10^{30}$ kg. In 1846 the same arithmetic,
applied to irregularities in the orbit of Uranus, predicted the position of
Neptune before anyone had seen it.

The law also fails in a way that proved useful. Mercury’s perihelion precesses
by 43 arcseconds per century more than the other planets can explain. General
relativity accounted for it in 1915, so the first quantitative success of the
older law’s replacement was an anomaly in the older law’s own backyard.

### The connections

**[195](#w195)** is this force rewritten as an orbital relation: setting the
gravitational force equal to the centripetal one gives the square-cube law for
periods. **[193](#w193)** converts the force into an acceleration, and without
that step the law would say nothing about motion. **[196](#w196)** carries the
potential energy $-GMm/r$ and the escape speed that follows from it, which is
where the same constant decides whether a rocket leaves the Earth.

### The reflection

What made the law universal was not the exponent but the claim that one
constant applies to an apple, a moon and a planet alike. That claim is
empirical, and it carries an assumption the equation does not display: that
gravitational and inertial mass are the same quantity. Every test so far
agrees, and the agreement is what general relativity turns into geometry.
