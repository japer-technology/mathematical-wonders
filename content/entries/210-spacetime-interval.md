---
id: '210'
slug: spacetime-interval
title: Spacetime interval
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
  latex: s^{2}=c^{2}t^{2}-x^{2}-y^{2}-z^{2}
  source: s²=c²t²-x²-y²-z²
  confidence: high
  notes: []
symbols:
  - symbol: s²
    meaning: the squared interval between two events, in square metres
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum, which converts a time difference into a length
    status: unverified
  - symbol: t
    meaning: the time coordinate in seconds, measured from the first event
    status: unverified
  - symbol: x, y, z
    meaning: Cartesian spatial coordinates in metres, measured from the first event
    status: unverified
  - symbol: τ
    meaning: proper time, the reading of a clock carried between the two events
    status: unverified
  - symbol: Δ
    meaning: the difference of a coordinate between two general events, as in Δt or Δx
    status: unverified
  - symbol: γ, β
    meaning: the Lorentz factor and the ratio v/c, used in the boost that tests invariance
    status: unverified
  - symbol: gμν
    meaning: the metric tensor, which replaces the constant coefficients when spacetime is curved
    status: unverified
connection: "disagreement about space and time ↔ one agreed number"
connections:
  - '209'
  - '211'
  - '218'
sources: []
status: draft
accessibility:
  spoken: The squared interval equals the speed of light squared times the time difference squared, minus the squares of the three spatial differences.
  equations:
    - alt: The squared interval computed with primed coordinates equals gamma squared times one minus beta squared times the squared interval computed with unprimed coordinates, and the factor in front equals one.
      note: invariance of the interval under a boost along x
    - alt: With the time difference equal to five metres and the spatial separation equal to three metres, the boost at six tenths of the speed of light gives a primed time difference of four metres and a primed separation of zero.
      note: worked numerical example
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
    - the claim that Poincaré used x squared minus c squared t squared in 1905 needs a primary-source check
    - the demonstration covers only boosts along one axis and should be checked for the general case
    - the transition from the constant interval to a metric tensor is asserted rather than derived
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

A flash of light expands as a sphere. Every inertial observer sees a sphere,
centred on the emission point, growing at $c$. That is already odd. A Galilean
shift keeps the wavefront spherical but sets it drifting, and the measured
speed of light then depends on direction and on the observer’s motion.
Something in the description of space and time has to change.

The change replaces two separate invariants with one. Observers still disagree
about a distance and about a duration. They agree about the combination
$c^2t^2-x^2-y^2-z^2$, and that agreement is enough to classify every pair of
events in a way no frame can overturn.

### The expression

The display defines a scalar attached to a pair of events: a quadratic form in
the coordinate differences, written here with one event at the origin. It is a
definition, not a law, and the number is not a Euclidean distance, because the
spatial terms enter with a minus sign.

Read it part by part. $c^2t^2$ turns a time difference into a length squared,
so the expression carries units of square metres. The three spatial squares
are subtracted. For two general events the same object is written with
differences, $s^2=c^2\Delta t^2-\Delta x^2-\Delta y^2-\Delta z^2$, and only
the differences matter.

The sign choice is a convention: many general-relativity texts use
$(-,+,+,+)$, which reverses $s^2$ and changes nothing physical, while this
book uses $(+,-,-,-)$. The expression presupposes flat spacetime, inertial
coordinates and Cartesian axes.

### The meaning

The interval is what remains of a separation after every observer has finished
disagreeing about the pieces. One observer may call it mostly time; another,
moving relative to the first, may call it a mixture. The mixture is
constrained so that the combination above is fixed.

The geometry is hyperbolic. In ordinary space the points at a fixed distance
from the origin form a sphere; here the events at a fixed interval form a
hyperbola in the $x$–$ct$ plane, with the light cone $x=\pm ct$ as its
asymptote. Separations are classified by which side of that cone they fall on,
and the classification survives every boost.

A clock travelling between two timelike-separated events reads the interval
divided by $c$. That is the operational content: the interval is what a clock
carried along the worldline measures.

### The symbols

$s^2$ is the squared interval, in square metres. $t$ is time in seconds and
$c$ converts it into metres; $x$, $y$ and $z$ are Cartesian coordinates in
metres. $\Delta$ means a difference between two events, so $\Delta t=t_2-t_1$.
$\tau$ is proper time, with $s^2=c^2\tau^2$ for a timelike separation. The
boost in the demonstration has speed $v$, with $\gamma$ and $\beta=v/c$ as
before.

The sign of $s^2$, not of $s$, classifies the separation. $s$ is real only in
the timelike case; when $s^2<0$ its square root is imaginary, which is why the
literature speaks of $s^2$ rather than a distance $s$.

### The discovery

The invariance was noticed before it was understood geometrically. Henri
Poincaré observed that $x^2-c^2t^2$ is unchanged by Lorentz’s transformations,
and used it in his 1905 work on the electron. Hermann Minkowski went further
in a 1908 lecture, treating $(ct,x,y,z)$ as the coordinates of one
four-dimensional space and the interval as its metric. The term world-line
dates from that setting.

The reorganisation changed what the theory was about. Special relativity
became a geometry with a signature rather than a set of corrections to
mechanics. These attributions are not yet checked against the recorded works in
this repository, so the dates and the priority need checking.

### The insight

The interval is logically prior to the transformation. If the speed of light
is the same in all inertial frames, the light cone through an event is fixed:
the set of events a signal could reach or leave. A linear coordinate change
that preserves the cone must preserve the quadratic form that defines it, up
to an overall factor. The factor is pinned to 1 by requiring the inverse
change to be a transformation of the same kind.

So the Lorentz transformations are exactly the linear maps that leave
$c^2t^2-x^2-y^2-z^2$ alone, and the boost formula is a corollary. This is why
the interval, rather than the boost, survives into general relativity. In
curved spacetime there is no global inertial frame and no boost formula, but
there is still a metric and an interval along each worldline.

### The demonstration

Check the invariance directly. Under a boost with speed $v$ along $x$,
substituting $x'=\gamma(x-vt)$ and $t'=\gamma(t-vx/c^2)$ gives

$$
c^2t'^2-x'^2
=\gamma^2\left(c^2t^2-2vtx+\frac{v^2x^2}{c^2}\right)
-\gamma^2\left(x^2-2vtx+v^2t^2\right)
=\gamma^2(1-\beta^2)\left(c^2t^2-x^2\right).
$$

The cross terms cancel and $\gamma^2(1-\beta^2)=1$, so the value is unchanged.
That cancellation is the algebraic reason the two coordinates have to mix in
precisely the proportion they do.

Now numbers. Let event $A$ be the origin and event $B$ have
$ct=5.0\ \mathrm{m}$, $x=3.0\ \mathrm{m}$, with $y=z=0$. Then
$s^2=25-9=16\ \mathrm{m^2}$ and $s=4.0\ \mathrm{m}$. In a frame moving at $0.6c$
along $x$,

$$
ct'=1.25(5.0-1.8)=4.0\ \mathrm{m}, \qquad
x'=1.25(3.0-3.0)=0 .
$$

The two events happen at the same place in that frame, separated by
$4.0\ \mathrm{m}$ of time, which is $13.3\ \mathrm{ns}$. The interval is $c$
times the proper time of a clock present at both events. Two further cases
show the classification. $(ct,x)=(1,3)\ \mathrm{m}$ gives
$s^2=-8\ \mathrm{m^2}$, spacelike, with no clock able to travel between the
events. $(ct,x)=(3,3)\ \mathrm{m}$ gives $s^2=0$, the separation of a light
signal.

### The significance

The interval turns causality into arithmetic. Two events can be connected by a
signal travelling at or below $c$ exactly when their separation is timelike or
null. When it is spacelike no influence can pass between them, and observers
may disagree about which came first; neither event can affect the other.

The invariant supplies the template for the rest of this part. A worldline is
a curve, and proper time along it is the integral of $ds/c$. Replace the
constant coefficients by functions of position, $g_{\mu\nu}$, and the same
construction describes curved spacetime, with the interval as metric and
extremal paths as geodesics.

### The connections

**[209](#w209)** is the coordinate change that leaves this quadratic form
fixed; the interval is why its two equations have the shape they do.
**[211](#w211)** follows by specialising. For a clock at rest $\Delta x=0$,
and $s^2=c^2\Delta t^2$ with $\Delta t=\gamma\Delta\tau$ gives time dilation.
For a simultaneous pair $\Delta t=0$, and the same interval gives length
contraction. **[218](#w218)** replaces the constant coefficients with the
metric of a gravitating body, so that proper time along a fixed worldline
depends on altitude.

### The reflection

The interval measures neither space nor time. It measures the separation of
events in a geometry where the two are aspects of one structure, and it does
so in a way every observer can check. The minus sign in front of the spatial
terms is what makes that structure causal: it produces a cone rather than a
sphere, and a cone is what a signal can live inside.