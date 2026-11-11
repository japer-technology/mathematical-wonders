# Six lenses in depth

**Status:** worked examples for review  
**Prepared:** 11 November 2026  
**Numbers:** computed 11 November 2026  
**Related:** [`README.md`](README.md) · [`02-more-lenses-and-pilot.md`](02-more-lenses-and-pilot.md)

Each section follows the same shape: what the profession actually computes, the
wonders that carry the mathematics, one worked example with real units, the app
that would sit on the page, the over-claim to avoid, and the sources a reviewer
should check.

The examples are illustrative. None is a protocol, a design, a valuation or a
legal opinion.

## 1. Doctors

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| Test interpretation: sensitivity, specificity, predictive value | The result depends on prevalence, and the intuition is wrong | 146, 147, 145 |
| Doses by weight or body surface | Proportional reasoning; unit discipline | (arithmetic) |
| Drug half-life and accumulation | Geometric decay; four half-lives to steady state | 010 |
| Reference ranges and z-scores | The normal distribution and its tails | 151 |
| Event counts in a clinic or a trial | Poisson and binomial counts | 149, 150 |
| Risk scores and their uncertainty | Estimation and its limits | 152, 153, 160 |
| Diffusion and compartment models | The heat equation and exponential matrices | 183, 110 |

**The worked example.** A test with 90% sensitivity and 95% specificity, in a
population with 1% prevalence, gives a positive predictive value of **15.4%**:

```
0.90 × 0.01 / (0.90 × 0.01 + 0.05 × 0.99) = 0.1538
```

A positive result in that setting means roughly one chance in six, not nine in
ten. The counter-intuition is the point of the lens, and the icon array is the
fastest cure.

**The app.** Ten thousand dots; sliders for prevalence, sensitivity and
specificity; the true-positive block highlighted. At the default values the block
is 90 dots among 495 false positives.

**The over-claim.** "Bayes’ theorem diagnoses the patient." It does not. It
converts a prior probability and a test result into a posterior probability, given
a model. Prevalence varies by setting, tests are imperfect in ways the numbers do
not capture, and the clinical decision includes the patient in front of the
clinician.

**Sources to check.** Two accessible papers on Bayes for clinicians
(`PMC5114972`, `PMC7808025`); the entry’s own sources for 146.

## 2. Dentists

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| Radiation dose against distance | The inverse-square law, the same geometry as gravity and flux | 194, 204 |
| Magnification in a radiograph | Similar triangles and source–object–image distances | 036, 035 |
| Angulation and arch geometry | Triangle relations; the law of cosines | 035–037 |
| Areas of irregular shapes | Heron and the area of a circle | 037, 038 |
| Material stress and strain | Proportionality and its limits | (outside the corpus) |
| Curing-light irradiance | The inverse-square law again | 194 |

**The worked example.** A source at 20 cm gives a certain intensity; at 40 cm the
same source gives **one quarter** of it, because intensity falls as 1/r². A
radiograph taken with a 40 cm source-to-image distance and a 30 cm
source-to-object distance magnifies the object by **1.33×**:

```
M = SID / SOD = 40 / 30 = 1.333
```

**The app.** Two sliders (distance, SID/SOD) with the dose and magnification
readouts, and a sentence stating that clinical exposure is governed by the
practitioner’s protocol, not by the app.

**The over-claim.** "The inverse-square law sets the dose." It describes how
intensity falls with distance; the actual dose depends on the machine, the
exposure time, the collimation, the detector and the patient. The IAEA’s patient
protection guidance, not a formula, governs practice.

**Sources to check.** IAEA Radiation Protection of Patients, dental radiology
pages; a dental radiology textbook for SID/SOD conventions.

## 3. Accountants

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| Present and future value | A geometric series, summed | 009, 010 |
| Annuities and perpetuities | The finite and infinite sums | 010 |
| Depreciation and amortisation | Geometric decay; straight-line as a linear case | 009 |
| Internal rate of return | Roots of a polynomial | 019, 017 |
| Expected value and provisions | Probability weighted by outcome | 145, 156 |
| Credit migration and ageing | Markov chains and their stationary behaviour | 154 |
| Options and derivatives | The Black–Scholes equation | 254 |
| Audit sampling | Hypergeometric and binomial reasoning | 149 |

**The worked example.** A payment of 1,000 a year for 20 years, discounted at 5%,
has a present value of **12,462.21**:

```
PV = 1000 × (1 − 1.05^−20) / 0.05 = 12,462.21
```

The same stream in perpetuity is worth **20,000**, the limit of the same series as
n grows. The entry’s infinite geometric series is the identity behind both.

**The app.** A timeline of payments with sliders for payment, rate and term; the
PV, the total undiscounted, and the difference shown as a bar. The derivation is
the finite geometric series, printed beneath.

**The over-claim.** "The present value is what the asset is worth." It is what the
cash flows are worth under a chosen discount rate and a set of assumptions.
Accounting standards define fair value and impairment; the mathematics is a model,
and the standard is the authority.

**Sources to check.** OpenStax *Principles of Finance* 2e, §8.2 (annuities); the
applicable accounting standard for the transaction in question.

## 4. Lawyers

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| The weight of forensic evidence | Bayes’ theorem and the likelihood ratio | 146, 147 |
| Coincidence and clustering | Probability of a match; the birthday problem | 145, 149 |
| DNA statistics | Conditional probability and population frequencies | 146 |
| Damages and discounting | Present value of a loss stream | 010 |
| Settlement and negotiation | Game theory; expected outcomes | 253 |
| Tail risk and rare events | The inequalities that bound them | 157, 158 |
| Statistical evidence and its limits | What a sample can and cannot show | 152, 153 |

**The worked example.** A match with a likelihood ratio of one million, against a
prior probability of one in a hundred thousand, gives posterior odds of about ten
to one — a probability of roughly **90.9%**, not 99.9999%:

```
posterior odds = 10^6 × 10^−5 ≈ 10  →  p ≈ 10/11 = 0.909
```

The "prosecutor’s fallacy" is reading the match probability as the probability of
innocence. The lens shows both numbers side by side.

**The app.** An evidence weigher: prior odds and likelihood ratio in, posterior
probability out, with a warning panel that names the fallacy and explains that the
prior is the contested part.

**The over-claim.** "The maths decides the case." It informs a court; the standard
of proof, the admissibility rules and the fact-finder decide. Jurisdictions differ
on how statistical evidence may be presented, and the Royal Society’s primer is
explicit about the risks of misunderstanding.

**Sources to check.** The Royal Society, *The use of statistics in legal
proceedings* (a primer for judges and lawyers); Dawid, *Bayes’s Theorem and
Weighing Evidence by Juries*.

## 5. Civil engineers

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| Setting out and surveying | Triangles, sines and cosines | 033, 035–037 |
| Beam shear, moment and deflection | Differentiation and integration of a load | 050, 052 |
| Buckling and vibration | Eigenvalues of a differential operator | 102, 179 |
| Dynamics and waves | The wave equation; modes | 184 |
| Pipe flow and open channels | Bernoulli and Reynolds | 207, 208 |
| Seepage and potential flow | Laplace’s equation | 181 |
| Structural reliability | Bounds and tail probabilities | 158, 159 |
| Wind and fluid loading | Navier–Stokes, in practice through codes | 185 |

**The worked example.** A simply supported beam of span 6 m carrying 20 kN/m has a
maximum bending moment of **90 kN·m**:

```
M = wL²/8 = 20 × 36 / 8 = 90
```

With E = 200 GPa and I = 1 × 10⁻⁴ m⁴, the mid-span deflection is **16.9 mm**:

```
δ = 5wL⁴ / (384EI) = 5 × 20,000 × 1,296 / (384 × 2 × 10¹¹ × 10⁻⁴) = 0.0169 m
```

The lens shows the integral that produces the moment diagram, not just the
formula — the entry’s fundamental theorem of calculus is why the two are the same
statement.

**The app.** Load, span and stiffness sliders with shear, moment and deflection
diagrams. It is an intuition pump; it is not a design tool.

**The over-claim.** "The formula gives the design." Design uses load factors,
material factors, serviceability limits and a code. The app computes a
textbook beam; the code decides whether a beam may be built.

**Sources to check.** Standard beam formula tables (for example the Purdue CE 474
collection); the relevant design code for the structure.

## 6. Electronic engineers

| What they compute | Why the wonder matters | Entries |
|:--|:--|:--|
| Impedance and phase | Complex numbers; Euler’s formula | 065–069 |
| Filters and cutoff | The RC time constant; poles | 066, 178 |
| Decibels and gain | Logarithms | 088? no: the log function |
| Spectra and modulation | The Fourier transform; convolution | 167, 168 |
| Sampling and aliasing | The Nyquist–Shannon theorem | 166 |
| Noise and uncertainty | Fluctuation and dissipation; thermal noise | 230, 248 |
| Information limits | Entropy and channel capacity | 161, 165 |
| State-space models | The matrix exponential | 110 |

**The worked example.** A 1 kΩ resistor and a 100 nF capacitor give a cutoff of
**1,591.5 Hz**:

```
f = 1/(2πRC) = 1/(2π × 1000 × 100 × 10⁻⁹) = 1591.5 Hz
```

At that frequency the capacitor’s impedance equals the resistance (1 kΩ), the
gain is −3.01 dB in power and −6.02 dB in amplitude, and the phase is −45°. The
phasor rotates; the entry’s complex plane is the picture.

**The app.** R and C sliders with a phasor diagram and a Bode plot. The reader
turns the capacitance and watches the corner move.

**The over-claim.** "The simulation is the circuit." Real components have
tolerances, parasitic inductance and temperature dependence; a breadboard is not a
model. The app teaches the ideal case, which is the case the mathematics describes.

**Sources to check.** A standard circuits text for the RC transfer function; an
accessible treatment of the j-operator and complex impedance.

## 7. The pattern across the six

| Pattern | Professions | What it implies for the site |
|:--|:--|:--|
| A counter-intuitive probability result | Doctor, lawyer | The Bayes app is shared, with different framings |
| A sum of a series | Accountant | The annuity app is the accountant’s doorway |
| A formula with a picture | Dentist, civil engineer, electronic engineer | The app is a plot, not a number |
| A model with hard limits | All six | Every lens carries a "where it breaks" block |
| A regulatory frame above the maths | Doctor, dentist, lawyer, accountant, engineer | The scope note is not decoration |

The last row is the one to keep in view. In every profession here, the mathematics
is necessary and never sufficient. A lens that forgets this is not a doorway; it
is a trap.
