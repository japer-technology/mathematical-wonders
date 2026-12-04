---
id: '225'
slug: planck-relation
title: Planck relation
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
  - quantum-mechanics
  - particle-physics
expression:
  kind: math
  latex: E=h\nu
  source: E=hν
  confidence: high
  notes: []
symbols:
  - symbol: E
    meaning: the energy carried by one quantum of radiation at frequency nu, in joules
    status: unverified
  - symbol: h
    meaning: the Planck constant, exactly 6.62607015 times ten to the minus 34 joule seconds in the SI
    status: unverified
  - symbol: ν
    meaning: the frequency of the radiation in hertz, counted in cycles per second
    status: unverified
  - symbol: λ
    meaning: the wavelength of the radiation in metres
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum, 2.99792458 times ten to the eighth metres per second
    status: unverified
  - symbol: ħ
    meaning: the reduced Planck constant, h divided by two pi
    status: unverified
  - symbol: ω
    meaning: the angular frequency in radians per second, equal to two pi times nu
    status: unverified
  - symbol: N
    meaning: a number of photons sharing one frequency
    status: unverified
connection: "a photon’s colour ↔ the energy it carries"
payoff: "Why the same constant prices a quantum of light, an electron's wavelength and a clock's oscillation, as one exchange rate"
connections:
  - '226'
  - '247'
  - '227'
sources: []
status: editorial-review
accessibility:
  spoken: The energy of one quantum of radiation equals the Planck constant multiplied by the frequency of that radiation.
  equations:
    - alt: The average energy of a mode equals h nu divided by e to the power h nu over k T, minus one.
      note: thermal average used in the meaning section
  status: auto
editorial:
  imported: false
  word_count: 1088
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
    - Millikan’s 1916 slope measurement and Compton’s 1923 scattering paper are verified (Phys. Rev. 7, 355–388; Phys. Rev. 21, 483–502) but neither is yet in the bibliography, and the 2019 SI definition of h needs its BIPM source in the bibliography
    - the momentum half of the wave–particle correspondence (p equals h nu over c) rests on Einstein’s 1917 paper on the quantum theory of radiation, which is in the bibliography (added 2026-11-27)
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

A dim red lamp and a faint violet lamp can deliver the same power, yet the light
from each arrives in portions of different size. Turn the intensity down far
enough and the portions become countable: a photomultiplier reports separate
pulses, each carrying the same energy for a given colour, and dimming the source
reduces how often they arrive rather than how large they are. Planck’s relation
fixes that size. Energy per quantum is frequency times a constant, so colour alone
sets the grain, and Maxwell’s smooth field contains nothing of the kind.

### The expression

$E=h\nu$ is a proportionality between two measured quantities, not an identity that
follows from a definition of energy. Read it as a rule about exchange: a mode of
frequency $\nu$ gains or loses energy in units of $h\nu$. The constant has the
dimensions of action; its value is exactly $6.62607015\times10^{-34}$ joule
seconds. Since 2019 $h$ has been exact, so the relation turns a measured frequency
into an exact energy.

The rule applies to one mode at a time. A beam of $N$ photons sharing a frequency
carries $Nh\nu$; a spread of frequencies carries a sum over modes. It does not make
every system’s energy discrete; a free particle has a continuous spectrum. Written
with $\nu=c/\lambda$, the relation becomes $E=hc/\lambda$.

### The meaning

The constant is an exchange rate between two ways of counting one oscillation:
cycles per second against joules of work. It says what one cycle of a mode is
worth, the same for every mode. Because the rate is fixed, higher frequency means a
larger portion. An ultraviolet photon carries more energy than an infrared one, which
is why ultraviolet drives photochemistry that visible light leaves alone.

The field is a set of oscillators, one per frequency and direction, each with
levels spaced by $h\nu$ and populated thermally. The average energy of a mode is

$$
\langle E\rangle=\frac{h\nu}{e^{h\nu/kT}-1},
$$

so the relation supplies the unit in which Planck’s law is written.

### The symbols

$E$ is the energy of one quantum in joules. $h$ is the Planck constant, exactly
$6.62607015\times10^{-34}$ joule seconds. $\nu$ is the frequency in hertz; it is
the Greek nu, not the letter v used for speed. $c$ is the speed of light,
$2.99792458\times10^{8}$ metres per second, and $\lambda$ is the wavelength in
metres. $\hbar$ is $h/2\pi$, equal to $1.054571817\times10^{-34}$ joule seconds,
and $\omega=2\pi\nu$ is the angular frequency. The forms $E=h\nu$ and
$E=\hbar\omega$ agree; mixing them is the commonest slip in the subject. $N$ counts
photons that share a frequency.

### The discovery

The constant entered physics in 1900, when Max Planck fitted the measured spectrum
of cavity radiation and found that each oscillator in the cavity wall had to carry
a whole-number multiple of $h\nu$. How far he took the step, and whether he
attributed the counting to matter or to the field, is disputed; the defensible
statement is that the constant and the counting rule appeared in his derivation.

Albert Einstein proposed in 1905 that light itself consists of quanta of energy
$h\nu$, and used them to explain the photoelectric effect: the stopping potential
should depend on frequency, not on intensity. Robert Millikan’s measurements,
published between 1914 and 1916, gave a straight line between stopping potential
and frequency with slope $h$. Arthur Compton’s X-ray scattering of 1923 showed the
quanta carrying momentum as well as energy. These attributions were checked against the recorded works on 2026-11-27 and stand.

### The insight

The constant converts between the wave description of a field and the particle
description of its exchange with matter. The phase of a plane wave, $kx-\omega t$,
is a number every inertial observer can count, so the pair $(\omega,k)$ transforms
between frames exactly as the pair $(E,pc)$ does. One constant turns the
four-vector into the other, giving $E=\hbar\omega$ and $p=\hbar k$.

That is why the same $h$ appears in the photoelectric effect, in the wavelength of
an electron and in the time dependence of the Schrödinger equation. The relation is
not an extra rule about light; it identifies one object described in two sets of
units.

### The demonstration

For red light at 700 nanometres,
$\nu=c/\lambda=2.998\times10^{8}/7.00\times10^{-7}=4.283\times10^{14}$ hertz, so
$E=6.626\times10^{-34}\times4.283\times10^{14}=2.838\times10^{-19}$ joules. Dividing
by the elementary charge, $1.602\times10^{-19}$ coulombs, gives 1.77
electronvolts. At 550 nanometres the same steps give $5.451\times10^{14}$ hertz and
2.25 electronvolts; at 400 nanometres, $7.495\times10^{14}$ hertz and 3.10
electronvolts. The energy ratio between 400 and 700 nanometres is 1.75, exactly the
inverse ratio of the wavelengths: frequency, not intensity, sets the size of the
portion.

Multiplying by Avogadro’s number, $6.022\times10^{23}$ per mole, gives 171
kilojoules per mole at 700 nanometres and 299 at 400, per mole of photons rather
than per mole of absorbing molecules.

Since $hc$ is 1240 electronvolt nanometres, the energy in electronvolts is 1240
divided by the wavelength in nanometres. The ionisation energy of hydrogen, 13.6
electronvolts, corresponds to 91.2 nanometres. A 400 nanometre photon carries 3.10
electronvolts, about 23 per cent of that, so no single visible photon can ionise
ground-state hydrogen.

Counting replaces energy when the beam is strong. One milliwatt at 550 nanometres
delivers $10^{-3}/3.612\times10^{-19}=2.77\times10^{15}$ photons per second, a rate
at which the grain is invisible to a power meter. At 1420 megahertz, the
21-centimetre line of hydrogen, $h\nu=9.41\times10^{-25}$ joules, or 5.9
microelectronvolts.

### The significance

The photoelectric effect turns the relation into a detector. The stopping potential
depends on frequency, not intensity — the observation that separated the quantum
account from the classical one. Photomultipliers and charge-coupled devices count
photons, so an exposure becomes a Poisson process with a rate set by $h\nu$.
Spectroscopy uses $E=hc/\lambda$ to convert every measured wavelength into an
energy difference between atomic levels.

Planck’s law contains the relation. Integrating the spectral radiance over all
frequencies gives the Stefan–Boltzmann law with
$\sigma=2\pi^{5}k^{4}/(15h^{3}c^{2})=5.670\times10^{-8}$ watts per square metre per
kelvin to the fourth; the fourth power follows from counting modes in units of
$h\nu$.

The 2019 revision made $h$ exact and used it to define the kilogram. A Kibble
balance relates mechanical to electrical power through $h$, so mass is now
realised from a constant introduced to fit a cavity spectrum.

### The connections

**[226](#w226)** applies the same relation to momentum: for a photon
$p=E/c=h\nu/c=h/\lambda$, so the photon already obeys de Broglie’s formula, and de
Broglie’s step was to give it to particles with mass. **[247](#w247)** integrates
Planck’s spectral law over frequency and obtains the Stefan–Boltzmann law, whose
constant contains $h$. **[227](#w227)** uses $E=\hbar\omega$ as the compatibility
condition for the time dependence of a stationary state, whose phase factor
$\exp(-iEt/\hbar)$ oscillates at frequency $\nu$.

### The reflection

The relation does not turn the field into a shower of bullets. It says that
exchanges with matter are counted in units fixed by frequency, and that the
counting unit is the same constant that converts frequency into energy everywhere
else. A bright beam looks continuous because $N$ is large, not because $h$ has
changed.
