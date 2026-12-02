---
id: '218'
slug: gravitational-time-dilation
title: Gravitational time dilation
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
  latex: '\Delta\tau=\sqrt{1-\frac{r_s}{r}}\ \Delta t'
  source: clocks deeper in gravity run slower relative to distant clocks
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: τ
    meaning: proper time, the interval recorded by a clock on its own worldline
    status: unverified
  - symbol: t
    meaning: coordinate time, the time kept by a distant static observer
    status: unverified
  - symbol: rₛ
    meaning: the Schwarzschild radius of the gravitating mass
    status: unverified
  - symbol: r
    meaning: the radial coordinate at which the clock is held fixed
    status: unverified
  - symbol: g_tt
    meaning: the time-time component of the metric, which sets the local rate of coordinate time
    status: unverified
  - symbol: Φ
    meaning: the Newtonian gravitational potential, negative inside a well
    status: unverified
  - symbol: G, M, c
    meaning: Newton’s constant, the mass of the source and the speed of light
    status: unverified
  - symbol: ν
    meaning: the frequency of a spectral line or clock transition, as measured locally
    status: unverified
  - symbol: h, g
    meaning: a small height difference and the local gravitational acceleration in the laboratory example
    status: unverified
connection: "depth in a gravitational well ↔ the rate of a clock"
payoff: "Why no clock design can escape the effect: the rate difference is a geometric fact, not a mechanism"
connections:
  - '211'
  - '214'
  - '217'
sources: []
status: editorial-review
accessibility:
  spoken: A clock held deeper in a gravitational field records fewer seconds than a clock held farther out, by a factor equal to the square root of one minus the Schwarzschild radius divided by its radial coordinate.
  equations:
    - alt: The proper time interval equals the coordinate time interval times the square root of one minus r sub s over r.
      note: clock rate for a static observer in the Schwarzschild metric
    - alt: The fractional frequency shift equals g h divided by c squared, which for a height of twenty-two point five metres is two point four five five times ten to the minus fifteen.
      note: local redshift over a laboratory height
  status: auto
editorial:
  imported: false
  word_count: 1145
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
    - the satellite-navigation figures use a circular orbit and neglect eccentricity and Earth’s rotation
    - the 1976 rocket measurement (hydrogen maser, Vessot) has no bibliography entry; its published uncertainty still needs checking
    - the GPS clock-rate figures are verified against Ashby's Living Reviews account; the ashby2003 bibliography entry is recorded (added 2026-11-27), and the record basis stays unverified until it is added
    - claim c1 (stationary-field proper-time ratio) has no bibliography basis; a general-relativity textbook key (carroll2004, Spacetime and Geometry, Addison Wesley, 2004) is recorded (added 2026-11-27)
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

Put one clock on the floor and an identical one on a table a metre above it.
Leave them for a year. They disagree by about three nanoseconds. The difference
is not drift or a fault in either instrument. It is the rate at which time
passes at the two heights.

That a table is enough to change that rate is the content of the statement. The
effect is largest where gravity is strongest, but it never switches off, and
clocks separated by a few centimetres can now resolve it.

### The expression

The imported source is a verbal proposition; the display above is the stationary-field
form, and it needs a metric before it can be calculated. Stated carefully: for observers held at
fixed position in a stationary field, the ratio of their proper times between
two events is the square root of the ratio of the $g_{tt}$ components of the
metric at their two locations. In the Schwarzschild geometry this becomes

$$
\Delta\tau=\sqrt{1-\frac{r_{s}}{r}}\;\Delta t ,
$$

with $t$ the time of a distant observer. The proposition quantifies over pairs
of observers. It assigns no rate to a place on its own, because a rate must be
relative to something.

Both observers must be static, held at fixed $r$; a falling clock follows a
different worldline and records a different interval. And the statement follows
from the metric plus the definition of proper time, rather than standing as an
independent law.

### The meaning

A clock measures the length of its own worldline. Spacetime assigns a length to
every path, and different paths between the same two events have different
lengths. That is already true in special relativity, where a travelling clock
runs slow. Here the paths differ in where they sit rather than in how fast they
move.

The useful picture is a gradient in the time direction. Near a mass,
coordinate time is stretched relative to proper time, so a local clock completes
fewer ticks per unit of $t$. Nothing pulls on the mechanism. An atomic
transition, a pendulum and a heartbeat would show the same ratio, because what
differs is the interval measured, not the instrument.

### The symbols

$\tau$ is proper time, the reading of the clock under discussion, and $t$ is
coordinate time, kept by a distant static observer. $g_{tt}$ is the time-time
component of the metric; in Schwarzschild coordinates it equals
$-(1-r_{s}/r)c^{2}$, with the signature $(-,+,+,+)$. $r_{s}$ is the
Schwarzschild radius and $r$ the radius at which the clock is held. $\Phi$ is
the Newtonian potential, negative inside a well, and the weak-field form of the
statement is $\Delta\tau/\Delta t\approx1+\Phi/c^{2}$. $G$, $M$ and $c$ carry
their usual meanings. $\nu$ is a frequency measured locally, $h$ a height
difference and $g$ the local acceleration.

### The discovery

Einstein reached the result in 1907 from the equivalence principle alone,
before he had a metric for gravity: if an accelerated frame shifts the rate of
clocks, so must a gravitational field. In 1911 he predicted the redshift of
solar spectral lines.

The measurement came much later. Pound and Rebka, at Harvard in 1959–60, used
the Mössbauer effect to compare gamma-ray frequencies at the top and bottom of a
22.5-metre tower. A hydrogen maser flown on a rocket in 1976 confirmed the
effect to a few parts in $10^{4}$, and satellite navigation then made the
correction an engineering necessity. All of these are measurements; none proves
the statement in general.

### The insight

The local mechanism is a Doppler shift in an accelerating frame. A pulse of
light emitted at the floor and absorbed at height $h$ takes a time $h/c$ to
climb. During that time the absorber has gained speed $gh/c$ relative to the
inertial frame in which the emitter was momentarily at rest, so it sees the
light redshifted by $gh/c^{2}$. The equivalence principle carries the same
result into a gravitational field.

The global statement is the integral of that local one. The metric’s $g_{tt}$
component is the accumulated effect of the potential, and the square root
appears because proper time is a length, so a rate ratio involves the square
root of a metric coefficient. The effect is not a force acting on the clock.
It is a difference in the length of the time axis, and that is why no clock
design can escape it.

### The demonstration

Take the laboratory first. Over a height $h$ the fractional frequency shift is

$$
\frac{\Delta\nu}{\nu}=\frac{gh}{c^{2}}
=\frac{9.80665\times22.5}{8.98755\times10^{16}}
=2.455\times10^{-15},
$$

which is the quantity Pound and Rebka set out to measure; their result agreed
with it to about ten per cent. For a height of one metre the shift is
$1.09\times10^{-16}$, and integrated over a year that is $3.4$ nanoseconds. This
is why optical clocks can now detect a change of height of a few centimetres in
a few hours.

Take the satellite next. At Earth’s surface $GM/(Rc^{2})=6.96\times10^{-10}$, so
a clock there runs slow relative to one at infinity by about $60$ microseconds
per day. A navigation satellite at radius $26\,571$ km moves at $3.87$ km/s: its
gravitational blueshift relative to the surface is $+45.7$ microseconds per day,
and its speed costs $-7.2$ microseconds per day. The net is $+38.5$ microseconds
per day, and the oscillators are offset at manufacture by about $4.5$ parts in
$10^{10}$ so that the transmitted frequency arrives correct.

The size of the error is worth stating. Thirty-eight microseconds of light
travel is $11.5$ km. An uncorrected satellite clock would be useless within a
day.

### The significance

Every global navigation system carries this correction in its definition of
time. Relativistic geodesy turns it around: comparing clocks at two sites
measures their difference in potential, and hence their height difference, to
centimetres over kilometres. The geoid and international atomic time both
require the effect to be modelled, since a clock at sea level and one on a
plateau do not run at the same rate.

The statement is also one of the sharpest low-field tests of general
relativity. Comparing optical clocks at different heights tests the equivalence
principle, and any deviation would appear as a rate difference that the metric
cannot account for.

### The connections

**[211](#w211)** is the special-relativistic effect, where the rate difference
comes from velocity; here it comes from position, and in a satellite the two
must be added. **[214](#w214)** is the equivalence principle, which converts an
accelerating frame into a gravitational field and gives the local form of the
statement. **[217](#w217)** supplies the coefficient: the factor
$\sqrt{1-r_{s}/r}$ is read straight off the Schwarzschild metric.

### The reflection

The statement is not that time slows down. It is that two clocks compared
across a difference in potential disagree, and the disagreement is a measurable
length in spacetime. There is no absolute rate for either clock to have, which
is why the effect is invisible to each observer locally and unmistakable when
the readings are brought back together.
