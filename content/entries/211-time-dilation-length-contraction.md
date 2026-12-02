---
id: '211'
slug: time-dilation-length-contraction
title: Time dilation and length contraction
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
  latex: \Delta t=\gamma \Delta \tau, L=L_{0}/\gamma
  source: Δt=γΔτ, L=L₀/γ
  confidence: high
  notes: []
symbols:
  - symbol: Δτ
    meaning: the proper time between two events on a single clock’s worldline, read by that clock
    status: unverified
  - symbol: Δt
    meaning: the coordinate time between the same two events in a frame where the clock moves at speed v
    status: unverified
  - symbol: γ
    meaning: the Lorentz factor, one over the square root of one minus v squared over c squared
    status: unverified
  - symbol: L₀
    meaning: the proper length of a rod measured in its own rest frame
    status: unverified
  - symbol: L
    meaning: the length of the same rod measured in a frame where it moves at speed v along its length
    status: unverified
  - symbol: v
    meaning: the speed of the clock or rod relative to the measuring frame
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: D
    meaning: the separation of the mirrors in the light-clock example
    status: unverified
connection: "relative motion ↔ the rate of a clock and the length of a rod"
payoff: "Why a moving clock and rod are neither slow nor compressed, but projected differently onto time and space by the same interval"
connections:
  - '209'
  - '210'
  - '218'
sources: []
status: editorial-review
accessibility:
  spoken: The elapsed coordinate time equals gamma times the proper time, and the measured length equals the rest length divided by gamma.
  equations:
    - alt: The speed of light times the round-trip time squared equals four times the mirror separation squared plus the speed squared times the round-trip time squared, which solves to the round-trip time equal to gamma times the rest-frame round-trip time.
      note: light-clock derivation of time dilation
    - alt: A muon with a rest lifetime of two point two microseconds moving at zero point nine nine five times the speed of light has a laboratory lifetime of twenty-two microseconds and travels six point six kilometres.
      note: worked muon example
  status: auto
editorial:
  imported: false
  word_count: 1281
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
    - the light-clock argument assumes a particular clock design and needs a remark on why the result is independent of the mechanism
    - the historical claims about FitzGerald, Ives and Stilwell, and the airborne-clock experiments still need source records; the Lorentz 1892 attribution is now recorded against lorentz1892
    - the treatment of acceleration is confined to the statement that the travelling clock reads less, without integrating proper time
    - the FitzGerald 1889, Ives-Stilwell 1938, Frisch-Smith 1963 and Hafele-Keating 1972 references are recorded in research/references.bib (added 2026-11-27); claims c4 and c5 stay basis-unverified until they are added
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

Two identical clocks pass one another at constant speed. Each measures the
other as running slow, and both readings are correct. The symmetry is not a
paradox, because a direct comparison needs one clock to turn round, and the
turn breaks it. When the traveller returns, its reading is the smaller one.

The same motion shortens lengths, and the shortening is not a mechanical
squeeze. It is what the length of a moving object means once simultaneity
depends on the frame. Both effects are projections of the same interval: the
clock’s proper time onto the time axis of the measuring frame, and the rod’s
proper length onto its space axis. Both are measured daily in particle beams.

### The expression

The display states two relations. The first compares times: the proper time
$\Delta\tau$ read by a clock between two events on its own worldline, and the
coordinate time $\Delta t$ assigned to those events in a frame where the clock
moves at speed $v$. The second compares lengths: the proper length $L_0$ of a
rod in its rest frame, and its length $L$ in a frame where it moves at $v$
along its length.

Both hold only for inertial frames. The length relation requires both ends to
be measured at the same time in the measuring frame: an observer who marks
both ends at once uses a different pair of events from one at rest. It also
assumes $v$ is parallel to the rod. A length perpendicular to the motion is
unchanged, which is why the transverse coordinates never appear in the
transformation.

### The meaning

Time dilation is not a delay in a mechanism. A clock accumulates proper time
along its worldline, and different worldlines between the same two events
accumulate different amounts. Length contraction is not a force compressing
matter. It is what the distance between two worldlines becomes when the
instants of two frames do not coincide.

Neither effect can be observed in the frame of the object measured; each is a
statement about how a moving object is described by someone else. Each is also
reciprocal. If A sees B’s clock slow, B sees A’s clock slow by the same
factor, since each uses the other’s motion in the same formula.

### The symbols

$\Delta\tau$ is proper time, measured by the clock present at both events.
$\Delta t$ is coordinate time, read from a lattice of synchronised clocks in
the measuring frame. $v$ is the speed of the clock or rod relative to that
frame, and $\gamma$ is the Lorentz factor, at least 1.

$L_0$ is the length in the rest frame, $L$ the length in a frame where the rod
moves, always the smaller. $D$ appears only in the light-clock example, as the
mirror separation. For a clock that accelerates, $\Delta\tau$ is the integral
of $\sqrt{1-v(t)^2/c^2}\,dt$ along its path, so the relations above are exact
only for uniform motion.

### The discovery

Length contraction came first, and for the wrong reason. George FitzGerald in
1889 and Hendrik Lorentz in 1892 proposed that bodies moving through the ether
were shortened along the direction of motion, to explain the absence of a
fringe shift in the Michelson–Morley experiment. The contraction was an effect
of motion through the ether.

Einstein derived both relations in 1905 from kinematics alone, with no ether.
The transverse Doppler effect, measured by Ives and Stilwell in 1938, and the
survival of fast muons in cosmic rays were early confirmations of time
dilation; airborne
caesium clocks in 1971 found differences of the predicted size once kinematic
and gravitational contributions were both included. The historical details
were checked against the recorded works on 2026-11-27 and stand.

### The insight

Neither relation needs a new law. Both follow when entry 210’s interval is
projected onto the time axis or the space axis of the measuring frame. For
a clock the two events are its own ticks, so in its rest frame
$\Delta x=0$ and the interval is $c^2\Delta\tau^2$. In the measuring frame the
clock moves, so $\Delta x=v\Delta t$, and the same interval is $c^2\Delta
t^2-v^2\Delta t^2$. Equating the two gives $\Delta\tau=\Delta t/\gamma$.

For a rod, apply the transformation to its two ends at one instant of the
measuring frame, so $\Delta t=0$. Then $\Delta x'=\gamma\Delta x$, which says
the proper length is $\gamma$ times the measured length. The factor appears in
the opposite direction because the question is different: one worldline and
two times for the clock, two worldlines and one time for the rod.

### The demonstration

Take a light clock: a pulse bouncing between two mirrors separated by $D$. At
rest, a round trip takes $T_0=2D/c$. Seen from a frame in which the clock
moves at speed $v$, the pulse must travel diagonally. In a round trip of
duration $T$ the clock advances $vT$, so each leg is the hypotenuse of a
triangle with sides $D$ and $vT/2$:

$$
(cT)^2 = (2D)^2 + (vT)^2
\quad\Longrightarrow\quad
T^2(c^2-v^2)=4D^2
\quad\Longrightarrow\quad
T=\gamma\,\frac{2D}{c}=\gamma T_0 .
$$

The same algebra applies to any clock, because the argument uses only the
constancy of $c$; that is why the effect is not specific to light.

Now a case with numbers. A muon at rest decays with a mean lifetime of
$2.2\ \mu\mathrm{s}$. At $v=0.995c$, $\gamma=10.01$, so the laboratory lifetime
is

$$
\Delta t=\gamma\Delta\tau=10.01\times2.2\ \mu\mathrm{s}=22.0\ \mu\mathrm{s},
$$

and the muon can travel $0.995c\times22.0\ \mu\mathrm{s}=6.57\ \mathrm{km}$. In
the muon’s own frame it lives $2.2\ \mu\mathrm{s}$ while the atmosphere rushes
past at $0.995c$; the atmosphere’s proper thickness of $6.57\ \mathrm{km}$ is
contracted to $6.57/10.01=0.656\ \mathrm{km}$, and $0.656\ \mathrm{km}$ at
$0.995c$ takes $2.2\ \mu\mathrm{s}$. The two accounts differ in which quantity
is dilated, and agree on whether the muon reaches the ground.

### The significance

Unstable particles in accelerators live long enough to be used because of time
dilation. A muon storage ring or a kaon beam is designed around the factor
$\gamma$. Cosmic-ray muons reach detectors far below the altitude where they
are created for the same reason, and that was the first quantitative evidence
for the effect.

The relations also correct a habit of speech. There is no universal present
moment shared by distant events; “now” is a slice through spacetime that
depends on the observer’s motion. Satellite navigation must allow for the
kinematic slowing of orbiting clocks, about $7\ \mu\mathrm{s}$ per day, before
the gravitational speeding is added.

### The connections

**[209](#w209)** is the transformation these relations come from: $\Delta x=0$
in the time equation gives the first, and $\Delta t=0$ in the space equation
gives the second. **[210](#w210)** shows why both are inevitable, since the
interval is fixed and only its split into time and space can change.
**[218](#w218)** repeats the time-dilation effect for a clock held at fixed
height, where the cause is the metric rather than motion.

### The reflection

The moving clock is not slow and the moving rod is not compressed. Each is
described from a frame in which “how long?” or “how far?” is answered with a
different pair of events. The interval is the same for everyone; what changes
is the projection onto time and space, and with it the arithmetic of
measurement.