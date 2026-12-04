---
id: '248'
slug: fluctuation-dissipation-theorem
title: Fluctuation–dissipation theorem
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
  latex: 'S_x(\omega)=\frac{2k_BT}{\omega}\operatorname{Im}\chi(\omega)'
  source: equilibrium fluctuations ↔ linear response
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
    - 'the displayed form matches the theorem and the body; Im chi is the standard dissipation form'
symbols:
  - symbol: x
    meaning: displacement of a probe from the centre of its trap, or another observable of the system
    status: unverified
  - symbol: χ
    meaning: susceptibility, the derivative of the mean value of x with respect to an applied force
    status: unverified
  - symbol: S_x(ω)
    meaning: power spectral density of the equilibrium fluctuations of x at angular frequency omega
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant
    status: unverified
  - symbol: T
    meaning: temperature of the heat bath, in kelvin
    status: unverified
  - symbol: β
    meaning: the inverse thermal energy, one divided by k_B times T
    status: unverified
  - symbol: Z
    meaning: the partition function evaluated with a steady force included
    status: unverified
  - symbol: F
    meaning: a small external force applied to the probe
    status: unverified
  - symbol: ω
    meaning: angular frequency, in radians per second
    status: unverified
  - symbol: γ
    meaning: viscous drag coefficient of the probe in its surroundings
    status: unverified
connection: "the jitter of a system ↔ the drag it feels"
payoff: "Why both sides of the theorem are the same derivative of one generating function, so the identity cannot fail"
connections:
  - '155'
  - '244'
  - '245'
sources: []
status: editorial-review
accessibility:
  spoken: The spontaneous fluctuations of a system in thermal equilibrium determine how strongly it responds to a small external force, both being fixed by the temperature of the bath.
  equations:
    - alt: The mean of x equals one over beta times the derivative of the logarithm of Z with respect to F, and the variance of x equals one over beta squared times the second derivative of that logarithm.
      note: mean and variance as derivatives of the partition function with a force included
    - alt: The susceptibility equals the derivative of the mean of x with respect to F, which equals one over beta times the second derivative of the logarithm of Z, which equals beta times the variance of x.
      note: the static theorem obtained by differentiating once more
    - alt: The variance of x in a harmonic trap equals k T divided by the trap stiffness k.
      note: equipartition result for the quadratic trap
    - alt: The power spectrum of x at angular frequency omega equals two k T over omega, times the imaginary part of the susceptibility at that frequency.
      note: the frequency-dependent statement of the theorem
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
    - checked 2026-11-27; the 1905-1957 chronology and the Einstein, Nyquist, Johnson, Callen-Welton and Kubo attributions were verified against the published papers and named secondary accounts; dedicated bibliography keys for the Nyquist noise paper, Johnson's measurement and Kubo's paper are now recorded (nyquist1928noise, johnson1928, kubo1957)
    - checked 2026-11-27; every arithmetic figure in the demonstration was recomputed; the trap-stiffness unit conversion and the Stokes-Einstein bead size need a body fix, and expression.latex uses Re chi where the theorem and the body use Im chi, which the author or editor must reconcile
    - the quantum form of the theorem is mentioned only in passing and needs review by a statistical physicist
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

A glass bead held in a laser trap, sitting in water left alone for an hour, wanders
by about two nanometres. Nothing is driving it. The wandering looks like a defect of
the apparatus, something to be averaged away before the real measurement begins. It
is the measurement.

The bead is struck by water molecules, and the same collisions that make it wander
resist any attempt to push it through the water. The theorem says the size of the
wandering fixes the size of the resistance, with temperature as the only other
ingredient. Watching a probe tremble therefore measures the viscosity of what
surrounds it.

### The expression

The source line is a proposition rather than an equation. It relates the correlation
of spontaneous fluctuations at equilibrium, meaning how far a quantity deviates and
how long a deviation persists, to the linear response, meaning how far its average
moves when a small force is applied.

Three conditions travel with the word equilibrium. The system must be in thermal
equilibrium at a well-defined temperature, the perturbation must be weak enough that
the response is linear in it, and the observable must have a steady unperturbed mean.
Under those conditions the statement is a theorem of statistical mechanics, proved by
several routes. It is not a conjecture, nor a heuristic.

### The meaning

Noise and friction are two descriptions of one exchange with a bath. A system that
can lose energy to the bath must also receive energy from it; otherwise it would cool
towards absolute zero, which is not what a bath at $T$ does. Detailed balance fixes the
ratio of the two rates, and the ratio depends on the temperature alone.

The coupling cancels from that ratio. Both the pushing and the leaking are second
order in the strength of the interaction, so what survives is $k_BT$, a number that
belongs to the bath rather than to the probe.

### The symbols

$x$ is the fluctuating quantity, taken here as the displacement of a trapped bead.
$\chi$ is the susceptibility, the derivative of the mean displacement with respect to
an applied force, and $S_x(\omega)$ is the power spectral density of the fluctuations
at angular frequency $\omega$. $k_B$ is Boltzmann’s constant, $T$ the bath
temperature, and $\beta=1/(k_BT)$ the inverse thermal energy.

$Z$ is the partition function with a steady force $F$ included in the energy, and
$\gamma$ is the drag coefficient of the bead.

### The discovery

Einstein’s 1905 paper on Brownian motion contains the zero-frequency case: the
diffusion coefficient of a suspended particle equals its mobility times $k_BT$. Harry
Nyquist in 1928 explained the electrical version, the voltage noise of a resistor
expressed through its resistance, shortly after Johnson had measured it. The
general quantum statement is due to Callen and Welton in 1951, and the linear-response
formula that turned the theorem into a working tool is due to Kubo in 1957.

Einstein had one relation for one system, Nyquist another for a different one, and
the mid-century work showed both to be instances of a single identity. Dates and the
division of credit between Nyquist and Johnson await a check against the recorded works.

### The insight

Both sides of the theorem are the same derivative. Put the system in a bath at
temperature $T$ and add a steady force $F$ coupled to $x$. The partition function
becomes a function of $F$, and its derivatives give the mean and the variance:

$$
\langle x\rangle=\frac{1}{\beta}\frac{\partial\ln Z}{\partial F},
\qquad
\langle x^{2}\rangle-\langle x\rangle^{2}
=\frac{1}{\beta^{2}}\frac{\partial^{2}\ln Z}{\partial F^{2}} .
$$

Differentiate the first relation once more and the second derivative appears in both
places:

$$
\chi=\frac{\partial\langle x\rangle}{\partial F}
=\frac{1}{\beta}\frac{\partial^{2}\ln Z}{\partial F^{2}}
=\beta\left(\langle x^{2}\rangle-\langle x\rangle^{2}\right).
$$

That is the static theorem in one line. The fluctuation is a second derivative of a
generating function and the response is the same second derivative, so the two cannot
be independent. Nothing in the argument refers to water, photons or electrons, which
is why one identity covers traps and resistors alike.

### The demonstration

Take a bead in a harmonic trap of stiffness $k$, so the energy is $\frac12kx^{2}$. The
Boltzmann distribution gives a Gaussian with variance

$$
\langle x^{2}\rangle=\frac{k_BT}{k}.
$$

A steady force $F$ shifts the trap minimum by $F/k$, so $\langle x\rangle=F/k$ and
$\chi=1/k$. Multiplying, $k_BT\chi=k_BT/k$, which is the variance. The identity holds
exactly here because the energy is quadratic and the response is linear for every
force, not merely small ones.

Put in numbers for an optical trap with $k=1$ pN nm⁻¹, that is $10^{-3}$ N m⁻¹, at
$T=300$ K. Then $k_BT=4.142\times10^{-21}$ J, the variance is
$4.14\times10^{-18}$ m², and the root mean square displacement is 2.04 nm. That is the
size of the jitter in a real trap, fixed before any measurement is made.

The frequency-dependent form extends the bookkeeping to dynamics:

$$
S_x(\omega)=\frac{2k_BT}{\omega}\operatorname{Im}\chi(\omega).
$$

For an overdamped bead the susceptibility falls away above a corner frequency set by
$k/\gamma$, and integrating $S_x$ over all frequencies returns $k_BT/k$, the same
variance. The dynamics redistributes the noise across frequencies but cannot change
its total.

The electrical case is the same identity in another costume. A resistor of resistance
$R$ produces a mean square voltage $4k_BTR\,\Delta f$ across a bandwidth $\Delta f$.
For $1$ kΩ at 300 K over 1 MHz that is $1.66\times10^{-11}$ V², or 4.07 µV rms, which
is why a sensitive amplifier has a noise floor it cannot argue with. The
Stokes–Einstein relation gives a 1 µm-diameter bead in water a diffusion coefficient of
0.44 µm² s⁻¹, the same balance of drag and wandering read at zero frequency.

### The significance

The theorem turned noise into an instrument. Microrheology infers the viscoelastic
response of a fluid from the thermal motion of probes suspended in it, with no applied
force and no mechanical contact. Optical tweezers are calibrated by watching a trapped
bead rather than by dragging it. Thermal noise budgets in gravitational-wave detectors
are built from the same relation, because the fluctuations of mirror coatings are tied
to the damping those coatings provide.

It also explains why a damped oscillator coupled to a bath does not run down. It
settles at an energy of order $k_BT$, because the damping and the driving are one
interaction. And it supplies the linear-response language in which the nonequilibrium
work relations are stated.

### The connections

**[155](#w155)** develops Brownian motion, and the Einstein relation between diffusion
and mobility is this theorem read at zero frequency. **[244](#w244)** gives the
Boltzmann entropy and the equilibrium distribution whose variance is measured here.
**[245](#w245)** gives the partition function, and the demonstration above is nothing
but two derivatives of its logarithm.

### The reflection

There is no passive probe at equilibrium. Anything free to be pushed is also being
pushed, and the strength of both is set by the temperature rather than by the
material. A measurement of stillness would therefore be a measurement of the wrong
quantity: the trembling is the calibration.
