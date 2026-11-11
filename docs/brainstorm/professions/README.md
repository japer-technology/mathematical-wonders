# Profession lenses: the same wonder, a different doorway

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Related:** [`01-lenses.md`](01-lenses.md) · [`02-more-lenses-and-pilot.md`](02-more-lenses-and-pilot.md) ·
[`../destinations/README.md`](../destinations/README.md)

## 1. Who the reader is

The book is written for an intelligent non-specialist. That phrase hides a useful
fact: most intelligent non-specialists are **specialists in something else**. A
dentist knows materials and anatomy; an accountant knows standards and cash flow;
a civil engineer knows load paths and codes. None of them needs the mathematics
explained from zero. Each needs to see where it enters work they already
understand.

A profession lens is that doorway. It is not a simplified entry, and it is not a
textbook chapter. It is a page that says: *here is the wonder you have just read,
here is the quantity you already compute, and here is the mathematics that
connects them.*

## 2. The rule that keeps it honest

> A lens may situate a wonder in a profession. It may not claim that the
> profession runs on the wonder, and it may not give professional advice.

Three consequences:

1. **The professional actually computes it.** If the lens cannot show a real
   calculation with real units, it is an analogy, and analogies belong in the
   entry’s prose, not in a lens.
2. **The model’s limits are on the page.** Every formula assumes something; a lens
   states the assumption before the reader discovers it in practice.
3. **A practitioner reviews it.** No lens ships without a named reviewer from that
   profession and a note saying what was checked. A mathematician alone cannot
   tell whether a beam formula is used the way engineers use it.

## 3. Where the lenses live

| Route | Serves |
|:--|:--|
| `/mw/for/` | The index: professions, each with its six to twelve wonders |
| `/mw/for/<profession>/` | The profession’s hub: why these wonders, in what order |
| `/mw/for/<profession>/<id>/` | One lens page: the wonder in that profession’s work |
| `/mw/w/<id>/` | The entry page, with a "In your field" list of lenses |

The lens is a page beside the entry, not a replacement for it. The entry remains
the complete treatment; the lens is the reader’s own door into it.

The alternative — an extra chapter per profession inside the printed book — was
rejected: sixteen parts times six professions is not a book, it is a library. The
lenses are a digital artefact, like the apps, and they can grow without a reprint.

## 4. The anatomy of a lens page

| Block | Content | Length |
|:--|:--|:--|
| Title | "Bayes’ theorem for clinicians" | One line |
| In your work | The situation the reader recognises: a test result, a dose, a load, a valuation | 120–180 words |
| The quantity you compute | A worked example with real units and a real number | 80–150 words + a table |
| Try it | The app, pre-set to the clinical example | Interactive |
| What the model assumes | Assumptions, in plain language | 4–6 bullets |
| Where it breaks | The failure modes a practitioner knows | 4–6 bullets |
| The wonder | A link to the entry, with the expression | One line |
| Reviewed by | A named practitioner, a date, and what was checked | Two lines |
| Scope | "This is an explanation, not professional advice" | One sentence |

The page should be readable in four minutes and useful in one.

## 5. Choosing the wonders for a lens

Four tests, applied in order:

1. **Is the quantity computed in the profession?** Not "could be"; is.
2. **Does the entry explain the mathematics the professional actually needs?**
   Bayes for diagnosis, geometric series for annuities, complex numbers for
   impedance.
3. **Can a worked example be given with real units?** If the numbers are
   dimensionless and abstract, the lens is weak.
4. **Can the limits be stated?** If the model’s assumptions cannot be explained in
   six bullets, the lens is dishonest.

A profession gets six to twelve wonders, not fifty. The lens is a curated door,
not a curriculum.

## 6. The six, and twelve more

| Profession | The quantity they compute | The wonders they need |
|:--|:--|:--|
| Doctor | Test interpretation, doses, half-lives, risk | 146, 147, 149–153, 160, 010 |
| Dentist | Radiation dose, angulation, magnification, areas | 194, 204, 035–038, 042 |
| Accountant | Time value, annuities, depreciation, sampling | 009–010, 017, 019, 102, 154, 254 |
| Lawyer | Evidence weight, coincidence, damages | 145–147, 152–153, 157–158, 253 |
| Civil engineer | Statics, beams, buckling, surveying, flow | 033, 035–037, 052, 102, 179, 207–208 |
| Electronic engineer | Impedance, filters, spectra, sampling, noise | 065–069, 166–169, 178, 203–206 |

The next twelve — nurse, pharmacist, architect, surveyor, actuary, economist, data
scientist, machinist, musician, pilot, radiographer, cryptographer — are sketched in
[`02-more-lenses-and-pilot.md`](02-more-lenses-and-pilot.md).

## 7. Risks

| Risk | Example | Mitigation |
|:--|:--|:--|
| Glib analogy | "Dentists use the golden ratio" | Only quantities actually computed; no aesthetic claims |
| False authority | A lens read as a guideline | Scope note; reviewer; no recommendations |
| Liability | A dose example mistaken for a protocol | Use illustrative numbers; state that local protocols govern |
| Maths traduced | "Bayes’ theorem says the patient has it" | The mathematics is a posterior probability given a model |
| Over-generalisation | "Engineers use eigenvalues" for one beam case | Name the case; do not speak for a profession |
| Reviewer bottleneck | No dentist will review 20 pages | Start with one lens per profession, reviewed once |
| CPD temptation | A claim of continuing-education credit | Not claimed; a separate conversation if ever wanted |

## 8. What a lens is not

- Not professional advice, and not a protocol.
- Not a summary of the entry; the entry is the summary.
- Not a careers page, although it may help a reader see why the mathematics
  matters in a field they are considering.
- Not accredited training, and not a substitute for a textbook in the field.
- Not an excuse to simplify the mathematics. The reader is educated; the wonder
  stays whole.

## 9. Decisions

1. Which six professions are in the first release, and which three are piloted?
2. Who are the practitioner reviewers, and are they credited by name?
3. Does the printed book mention the lenses, or only the site?
4. Is a lens free, or part of a paid companion? The answer changes the hosting and
   the privacy choices.
5. How is a lens kept current when a guideline or a standard changes? A review
   date on every page, and a named owner.
