---
id: '219'
slug: gravitational-waves
title: Gravitational waves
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
  latex: '\Box\,\bar h_{\mu\nu}=-\frac{16\pi G}{c^{4}}T_{\mu\nu}'
  source: ripples in spacetime curvature propagate at c
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: h_μν
    meaning: the small perturbation of the metric away from flat spacetime
    status: unverified
  - symbol: η_μν
    meaning: the flat Minkowski metric about which the perturbation is defined
    status: unverified
  - symbol: h̄_μν
    meaning: the trace-reversed perturbation, h minus one half eta times the trace of h
    status: unverified
  - symbol: h₊, h×
    meaning: the two independent polarisation amplitudes of a transverse traceless wave
    status: unverified
  - symbol: T_μν
    meaning: the stress-energy tensor of the source
    status: unverified
  - symbol: M_c
    meaning: the chirp mass of a binary, (m1 m2) to the three fifths divided by (m1 plus m2) to the one fifth
    status: unverified
  - symbol: f
    meaning: the frequency of the gravitational wave, twice the orbital frequency of a circular binary
    status: unverified
  - symbol: r
    meaning: the distance from the source to the detector
    status: unverified
  - symbol: L
    meaning: the length of a detector arm, and the change in it under strain
    status: unverified
connection: "an accelerating quadrupole mass ↔ a measurable strain in space"
payoff: "Why gravity's waves must be quadrupole, since conservation forbids monopole and dipole radiation"
connections:
  - '210'
  - '216'
  - '217'
sources: []
status: editorial-review
accessibility:
  spoken: Disturbances in the curvature of spacetime travel outward from an accelerating asymmetric mass at the speed of light, and stretch and squeeze free bodies as they pass.
  equations:
    - alt: The d’Alembertian of the trace-reversed metric perturbation equals minus sixteen pi G over the fourth power of c, times the stress-energy tensor.
      note: linearised field equations in Lorenz gauge
    - alt: The time derivative of the frequency equals ninety-six fifths times pi to the eight thirds, times G times the chirp mass over c cubed to the five thirds, times the frequency to the eleven thirds.
      note: chirp rate of a circular binary
    - alt: The strain amplitude is approximately four over the distance, times G times the chirp mass over c squared to the five thirds, times pi times the frequency over c to the two thirds.
      note: order-of-magnitude strain from a binary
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
    - the strain estimate uses an optimal-orientation prefactor and is accurate only to order of magnitude
    - the 1936 Einstein–Rosen episode has been verified against published history-of-physics sources; the 1957 Chapel Hill conference claim still needs a dedicated source (kennefick2007 proposed)
    - the event parameters were checked against the published catalogue, but the bibliography keys (einsteinrosen1937, weber1960, hulsetaylor1975, taylorweisberg1982, abbott2016, abbott2017, einstein1918) (added to the bibliography 2026-11-27)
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

On 14 September 2015 two detectors three thousand kilometres apart recorded the
same waveform seven milliseconds apart. The signal was a strain of about
$10^{-21}$: over a four-kilometre arm, a change of length of $4\times10^{-18}$ m,
roughly a four-hundredth of the width of a proton.

That is the scale at which gravity became audible. The waves are not vibrations
of a medium and not variations in a field laid over space. They are changes in
the metric itself.

### The expression

The canonical expression is a proposition about a speed, and its content is that
the propagation speed is exactly the constant $c$ already present in the metric.
It is not an independent postulate. Linearise the field equations about flat
spacetime, write $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ with $|h|$ small, and
impose the Lorenz condition $\partial^{\mu}\bar h_{\mu\nu}=0$. What remains is a
wave equation,

$$
\Box\,\bar h_{\mu\nu}=-\frac{16\pi G}{c^{4}}T_{\mu\nu},
$$

where $\Box=-\partial^{2}/c^{2}\partial t^{2}+\nabla^{2}$.

The conditions are part of the claim. The field must be weak, so that terms
quadratic in $h$ can be dropped; the source must be far enough away that the
wave has reached the radiation zone; and the physical content sits in the
transverse traceless part, since the rest is coordinate freedom. In vacuum the
right side is zero.

### The meaning

Strain is what a detector measures: the fractional change in the proper
distance between two freely falling test masses, $\Delta L/L$. It is not a force
on the masses. Each follows a geodesic, and the geodesic separation changes
because the metric between them does.

The pattern is quadrupolar. A ring of free particles is distorted into an
ellipse, stretched along one axis while squeezed along the perpendicular one,
and half a period later the distortion is rotated by ninety degrees. Two
independent shapes, $h_{+}$ and $h_{\times}$, are rotated by forty-five degrees
from each other, and between them they describe every possible wave.

### The symbols

$h_{\mu\nu}$ is the perturbation of the metric, $|h_{\mu\nu}|\ll1$, and
$\eta_{\mu\nu}$ is the flat metric of special relativity. The trace-reversed
combination is $\bar h_{\mu\nu}=h_{\mu\nu}-\frac{1}{2}\eta_{\mu\nu}h$, with $h$
the trace, and the bar is what makes the Lorenz gauge simple. $\Box$ is the
d’Alembertian with the sign convention above. $h_{+}$ and $h_{\times}$ are the
two polarisation amplitudes. $T_{\mu\nu}$ is the source’s stress-energy tensor,
$r$ the distance to the source, and $L$ the detector arm length. $M_c$ is the
chirp mass, $f$ the wave frequency, $G$ and $c$ the usual constants.

### The discovery

Einstein published a paper on gravitational waves in 1916, and the quadrupole
formula followed in 1918. The subject then came close to being abandoned: in
1936 Einstein and Rosen submitted a paper arguing that the waves were a
coordinate artefact, a referee found an error, and the published version
reversed the conclusion.

The rehabilitation was gradual. Work in the late 1950s, including the 1957
conference at Chapel Hill, settled that the waves carry energy and can in
principle be detected. Weber’s resonant bars from 1960 produced claims that were
not reproduced. The Hulse–Taylor binary pulsar, found in 1974, supplied indirect
evidence: its orbit decays at the rate the quadrupole formula predicts. Direct
detection came in 2015. These attributions are unverified here.

### The insight

Two mechanisms carry the result. The first is why the speed is $c$. The metric
enters the field equations through second derivatives, and the time part of
those derivatives carries the same $1/c^{2}$ that converts seconds into metres.
A hyperbolic equation of that form has characteristics moving at $c$, so the
wave speed is fixed by the geometry rather than chosen.

The second is why the radiation is quadrupole. A monopole term would change the
total mass, which conservation forbids; a dipole term would change the centre of
mass, which momentum conservation forbids. The first permitted term is the
second time derivative of the quadrupole moment. That is why a perfectly
spherical collapse radiates nothing.

### The demonstration

Substitute a plane wave, $\bar h_{\mu\nu}=A_{\mu\nu}e^{i(kz-\omega t)}$, into
the vacuum equation. The result is $\omega^{2}=c^{2}k^{2}$, so the phase speed
is $c$ and the group speed is $c$: the proposition follows from the form of
$\Box$ and nothing else.

For a circular binary the quadrupole formula gives a sweep rate

$$
\frac{df}{dt}=\frac{96}{5}\pi^{8/3}
\left(\frac{GM_c}{c^{3}}\right)^{5/3}f^{11/3},
$$

which is steep. Take the masses reported for the 2015 event, 36 and 29 solar
masses, which give $M_c=28.1$ solar masses. At $35$ Hz the formula gives $69$ Hz
per second; at $250$ Hz it gives $9.3\times10^{4}$ Hz per second. The time from
35 Hz to merger is $0.19$ s, and the observed signal swept that band in about
$0.2$ s. The agreement is the check: the sweep rate measures the chirp mass, not
the individual masses.

Integrating the quadrupole power over the same band gives $2.3$ solar masses of
energy radiated between 35 and 250 Hz. The figure for the whole event is about
three solar masses, consistent with the difference between the $65$ solar
masses that went in and the $62$ that came out.

The strain follows from the same calculation,

$$
h\approx\frac{4}{r}
\left(\frac{GM_c}{c^{2}}\right)^{5/3}
\left(\frac{\pi f}{c}\right)^{2/3},
$$

which gives $3\times10^{-21}$ at $250$ Hz for a distance of $410$ Mpc. The
amplitude recovered from the data was about $1\times10^{-21}$. The factor of
three is orientation and convention, not disagreement.

### The significance

The first detection converted a century-old prediction into a measurement with
numbers attached: two black holes of 36 and 29 solar masses merging into one of
62, with three solar masses of energy carried away as geometry. It also opened
an observational channel. The 2017 neutron-star merger was seen in
gravitational waves and in light, which located the event and showed that the
waves arrived within about $1.7$ s of the gamma rays after some $130$ million
light years of travel. That constrains any difference between the speed of
gravity and the speed of light to about one part in $10^{15}$.

Pulsar timing arrays have since reported a nanohertz background, measured as
correlated timing residuals across many millisecond pulsars. It is a different
frequency band and a different technique, resting on the same quadrupole physics
applied to supermassive black hole binaries.

### The connections

**[210](#w210)** defines the interval whose change the strain measures: the
wave is a time-dependent metric, and $\Delta L/L$ is the change in that interval
between two geodesics. **[216](#w216)** is the equation being linearised; the
wave equation is its weak-field limit, and the speed $c$ comes from the same
constant. **[217](#w217)** sets the horizon scale of the merging objects, which
fixes the frequency at which the signal ends.

### The reflection

The waves settle a question the theory could not answer by argument alone:
whether the metric is a bookkeeping device or a physical field. A field that
carries energy across a megaparsec and moves a mirror by a few thousandths of a
proton is not a description of gravity. It is gravity, doing something the
Newtonian picture has no room for.
