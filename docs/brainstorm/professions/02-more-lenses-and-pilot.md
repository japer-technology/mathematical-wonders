# Twelve more lenses, and the pilot

**Status:** sketch and pilot specification  
**Prepared:** 11 November 2026  
**Related:** [`README.md`](README.md) · [`01-lenses.md`](01-lenses.md)

## 1. Twelve more doors

The six in [`01-lenses.md`](01-lenses.md) are worked in depth. These twelve are
sketched: enough to see that the corpus can carry them, not enough to publish.

| Profession | What they compute | Wonders | The lens in one sentence |
|:--|:--|:--|:--|
| Nurse | Doses, infusion rates, half-lives | 010, 146, 151 | The arithmetic of a shift, and why a half-life is a division, not a guess |
| Pharmacist | Kinetics, dilutions, stability | 010, 178, 154 | Compartments as exponential decay; why a loading dose is a different question |
| Architect | Proportion, geometry, acoustics | 015, 038, 129, 184 | The golden ratio as a construction, not a mystique; room modes as a wave problem |
| Surveyor | Triangulation, error propagation | 035–037, 033, 153 | A baseline and two angles; why the third angle is not a check but a constraint |
| Actuary | Life tables, annuities, risk | 009–010, 151–152, 254 | Survival as a distribution; the annuity as a sum of discounted probabilities |
| Economist | Elasticity, equilibrium, optimisation | 050, 156, 253 | Marginal reasoning; why concavity is an assumption about people, not a fact |
| Data scientist | Linear algebra, entropy, sampling | 098, 108, 161–163, 166, 146 | The matrix as a transformation; entropy as a budget; a sample as a promise |
| Machinist | Trigonometry, tolerances, gear ratios | 035–037, 069, 088 | Setting an angle; a tolerance is an interval, not a number |
| Musician | Harmonics, tuning, spectra | 009, 167, 088 | The harmonic series as a geometric fact; temperament as a compromise |
| Pilot, navigator | Great-circle distance, heading | 042, 035–036 | The spherical law of cosines on a globe the reader can hold |
| Radiographer | Inverse square, attenuation | 194, 204, 010 | Distance, shielding and the exponential; the three numbers behind an exposure |
| Cryptographer | Modular arithmetic, finite fields, primes | 081–084, 122, 005 | Why a clock is a group, and why a large prime is a lock |

Each would be reviewed by a practitioner and written to the same anatomy as the six
in depth. None is a curriculum; each is a door.

## 2. The pilot

Six pages: three professions, two wonders each.

| # | Lens | Wonders | Why it is in the pilot |
|--:|:--|:--|:--|
| 1 | Doctor | 146 Bayes’ theorem | The most counter-intuitive result, with the strongest evidence for an icon array |
| 2 | Doctor | 010 Infinite geometric series | Half-life; a geometric series with a clinical meaning |
| 3 | Accountant | 010 Infinite geometric series | The same entry, a completely different doorway |
| 4 | Accountant | 019 Fundamental theorem of algebra | IRR as a root-finding problem, in a profession that uses it |
| 5 | Electronic engineer | 066 Euler’s formula | The phasor; the complex plane doing real work |
| 6 | Electronic engineer | 166 Sampling theorem | Aliasing; a result with a visible failure mode |

Two entries appear twice. That is deliberate: the pilot’s most important question
is whether one wonder can carry two lenses without either feeling thin.

## 3. Acceptance criteria

| # | Criterion | How to judge |
|--:|:--|:--|
| 1 | The professional recognises the situation | The practitioner reviewer says so, in writing |
| 2 | The numbers are right | A second person recomputes the worked example |
| 3 | The units are right | Every quantity carries its unit, and the units cancel |
| 4 | The assumptions are stated | Four to six bullets, in plain language |
| 5 | The limits are stated | Where the model breaks, in the reader’s terms |
| 6 | The mathematics is not simplified into error | The maths reviewer signs off |
| 7 | The scope note is present | "An explanation, not professional advice" |
| 8 | It reads in four minutes | Measured by a reader with a timer |
| 9 | The app is pre-set to the example | The reader lands on the numbers in the text |
| 10 | The entry remains the complete treatment | The lens links to it and does not replace it |

## 4. Deliverables and effort

| Item | Estimate |
|:--|--:|
| Six lens pages, 600–900 words each | 2–3 days |
| Two practitioner reviews | a week of elapsed time |
| Two maths reviews | half a day |
| Three apps, pre-set for the lenses | 3–4 days |
| Print and screen mock of the route | half a day |
| **Total** | **about two weeks elapsed** |

## 5. Stop conditions

- No practitioner will review: the lens cannot be published, and the track waits.
- The worked example cannot be made non-advisory without becoming useless.
- The maths reviewer finds the explanation simplified into error.
- The same entry cannot carry two lenses without one of them feeling forced.
- The reader test shows the page reads as a textbook chapter rather than a door.

## 6. Risks

| Risk | Example | Mitigation |
|:--|:--|:--|
| Advice by implication | A dose example read as a protocol | Illustrative numbers, scope note, no recommendations |
| Regulatory drift | A guideline changes after publication | Review date and owner on every page |
| Analogy inflation | "Architects use the golden ratio" | Only quantities actually computed |
| Reviewer scarcity | Finding six practitioners | Start with three; credit them; keep the ask small |
| Maths simplification | Dropping the conditioning in Bayes | The maths reviewer has a veto |
| Lens sprawl | Fifty lenses, none maintained | Six to twelve per profession, reviewed annually |
| CPD claims | A course-like framing | No accreditation claimed; a separate conversation if wanted |

## 7. What success looks like

- A dentist sends the Heron lens to a colleague because it is the clearest
  explanation of magnification they have seen.
- An accountant reads the annuity lens and then the entry, in that order.
- An electronic engineer uses the phasor app with an apprentice.
- A lawyer quotes the likelihood-ratio example in a training session, with the
  source.
- None of them mistakes the page for advice.

## 8. Decisions

1. Which three professions are piloted: the three above, or a different mix?
2. Who are the reviewers, and are they paid or credited?
3. Do the lenses sit on the free site, or behind a paid companion?
4. Is a lens written by the entry’s author, or by a writer with a practitioner’s
   brief?
5. How often is a lens reviewed — annually, or on a change in the field’s
   standards?
