# Chronology: the order of discovery

**Status:** data design and audit proposal  
**Prepared:** 11 November 2026  
**Measured:** 0 structured dates in 256 entries  
**Related:** [`README.md`](README.md) · [`02-lineage.md`](02-lineage.md)

## 1. What "the order of discovery" has to mean

Five distinctions decide whether a date is honest.

| Distinction | Example | Rule |
|:--|:--|:--|
| First attestation vs modern form | Euclid proves the fundamental theorem of arithmetic; Gauss states it in 1801 | Record both, and say which one the date belongs to |
| Discovery vs naming | The identity `e^{iπ}+1=0` is a later presentation of Euler’s 1748 formula | Date the substance, not the slogan |
| Single vs independent | Logarithms: Napier 1614, Bürgi c. 1600, and earlier Indian work | Allow a list, not a single number |
| Exact vs bounded | The Rhind papyrus is c. 1650 BCE; the method is older | Precision is a field, not a decimal |
| Discovered vs invented | Zero as a place-holder, the axiom of choice | The book should not settle a philosophical question by accident |

The last row matters for the whole programme. "Order of discovery" is the
reader’s phrase and a useful one, but the book has not committed to Platonism, and
a timeline should not imply it. The neutral heading is **"The wonders in the order
they appeared"**, with the entry’s own language deciding whether a result was
found, proved, defined or invented.

## 2. The date model

One block per entry, in the front matter, beside the expression it dates:

```yaml
chronology:
  first: 1748
  last: 1748
  precision: year          # year | decade | century | millennium | unknown
  display: "1748"
  basis: "Euler, Introductio in analysin infinitorum"
  status: attested         # attested | attributed | traditional | disputed | unknown
  region: "Berlin"
  also:
    - first: 1714
      who: "Roger Cotes"
      basis: "Logometria"
      status: attested
      note: "the logarithm form of the same relation"
```

| Field | Rule |
|:--|:--|
| `first`, `last` | Integers, astronomical numbering: 1 BCE is 0, 2 BCE is −1. Display never shows a year 0 |
| `precision` | Controls rounding and the hedge: `year` is "1748", `decade` is "1740s", `century` is "18th century", `millennium` is "2nd millennium BCE" |
| `display` | The exact string to print. Generated from `first`/`precision` unless a special case needs its own wording |
| `basis` | The work or artefact that supports the date, not the historian who repeats it |
| `status` | `attested`, `attributed`, `traditional`, `disputed`, `unknown` |
| `region` | Where the work was made, in the entry’s own terms; regions may be plural |
| `also` | Independent discoveries, each with its own basis and status |

Two rules keep the block honest:

1. **No date without a basis.** "c. 1650 BCE" is a claim; the Rhind papyrus is the
   evidence. A date whose basis cannot be named is `unknown`.
2. **No precision the evidence cannot carry.** If the source says "second
   millennium BCE", the block says `millennium`, and the appendix prints a range.

## 3. What the audit would find

The corpus spans roughly four thousand years, but the entries are not evenly
distributed, and the ancient world is thin. The examples below are conventional
dates, given to show the shape of the data, not as checked claims for the book.

| Entry | Conventional date | Status to check | Why it is interesting |
|:--|:--|:--|:--|
| 003 Positional number systems | c. 2000 BCE (Babylonian sexagesimal) | attested | Several independent inventions; zero is later and separate |
| 017 Quadratic formula | c. 1800 BCE (Babylonian problems); 820 CE (al-Khwarizmi) | attested / disputed | The formula as printed is 16th-century symbolism |
| 010 Infinite geometric series | c. 250 BCE (Archimedes) | attested | Infinite-series arguments also appear in Kerala, c. 1500 |
| 037 Heron’s formula | 1st century CE | disputed | Heron’s dates are uncertain; the *Metrica* survives through a later copy |
| 042 Spherical law of cosines | 9th–10th century CE | disputed | Al-Battani, Menelaus, and later European forms differ |
| 067 Euler’s identity | 1748 | attested | The compact identity is a later presentation |
| 081 Modular arithmetic | 1801 (Gauss, *Disquisitiones*) | attested | The idea is older; the notation and theory are Gauss’s |
| 092 Prime number theorem | 1896 | attested | Two independent proofs in the same year |
| 166 Nyquist–Shannon sampling | 1928 and 1949 | attested | Nyquist’s criterion, Shannon’s theorem |
| 256 AdS/CFT correspondence | 1997 | attributed | A conjecture, and the date must not suggest otherwise |

The distribution is the first thing the audit should measure: how many entries
fall before 500 BCE, before 1500 CE, after 1900. The answer determines whether a
single timeline is readable at all.

## 4. The printed outputs

| Output | Size | What it gives | Cost |
|:--|:--|:--|:--|
| Chronology appendix | 4–6 pages at 8 pt | All 256 in date order, with ID, title, person, place, status marker | The audit |
| Date line under each entry title | 0 pages | `1748 · Berlin` beside the expression | The audit, plus a design decision |
| A single-spread timeline | 2 pages | The shape of the whole, visible at once | Design time |
| Part-opening spans | 0 pages | "Part V: 1545–1820" | Depends on the audit’s honesty |

The appendix is the strongest of the four. It is cheap, it is useful, it survives
every format, and it gives the book a second ordering without disturbing the
first. The single-spread timeline is the most beautiful and the most likely to be
misread; it should come after the appendix, not before. The print decisions and
their page costs are consolidated in [`../print-form.md`](../print-form.md).

The appendix row format:

```
1748  067  Euler's identity            Euler, Berlin              A
1714   —   (independent: Cotes)        Cotes, Cambridge           A
```

The status letter is explained in a note: A attested, C attributed, T traditional,
D disputed, U unknown. A marker is cheaper than a footnote on every line.

## 5. The timeline page

An interactive page at `/mw/timeline`, generated from the same blocks:

- a horizontal axis from the earliest `first` to the latest `last`;
- sixteen lanes, one per part, so the thematic order and the chronological order
  can be read against each other;
- a point per entry, sized by precision (a century-level date is a wider mark),
  shaped by status (a disputed date is hollow, not a different colour);
- filters by part, century and status;
- each point links to `/mw/w/<id>`;
- a table view beneath, because a timeline is not accessible on its own.

The axis problem is real. A linear axis from 2000 BCE to 2020 makes the first
three thousand years a single crowded mark. Three honest solutions:

1. **Two panels:** antiquity to 1500 on one panel, 1500 to the present on another,
   with a labelled break. Simple, printable, no distortion hidden.
2. **Century bands:** each century gets equal width, with a count above it. Honest
   about density, dishonest about duration.
3. **Logarithmic time:** mathematically elegant, unreadable to most readers, and
   it makes recent history look longer than it was.

Recommendation: two panels for print and screen, with the break drawn, not
implied. A reader should never have to guess that the axis changed scale.

## 6. Accuracy rules

1. **Primary source first.** A date supported by a surviving text, artefact or
   edition outranks a date supported by a summary.
2. **Secondary sources in order:** the *Dictionary of Scientific Biography*,
   MacTutor, Katz’s sourcebook, Stillwell, the *Oxford Handbook*. Wikipedia is a
   finding aid, never a citation.
3. **Record the source key** in `research/references.bib`, exactly as the entries
   already do for other claims.
4. **Hedge in the prose, not only in the data.** A `disputed` date should read as
   disputed in the sentence the reader sees.
5. **No date by inference.** A portrait’s style, a name’s etymology, or a
   dedication does not date a result.
6. **Non-European priority is a finding, not a correction.** Where Indian, Chinese,
   Islamic or African work came first, the entry says so and the appendix shows it.
   Joseph’s *The Crest of the Peacock* and Katz’s sourcebook exist to make that
   practical.
7. **Do not use "first" without a qualifier.** "The first surviving statement",
   "the first general proof", "the first printed account" are different claims.

## 7. Risks

| Risk | Example | Mitigation |
|:--|:--|:--|
| False precision | "1650 BCE" for a text copied centuries later | `precision` field; ranges in the appendix |
| Eurocentrism | A timeline that starts at Thales and skips Babylon, India and China | Audit against Katz and Joseph; show regions |
| National priority | "Germany’s Gauss", "India’s zero" | Attribute to a person and a place of work, not a nation |
| Anachronism | Calling Babylonian procedure "algebra" | Describe the procedure; let the modern name come later |
| Whig history | Every earlier result read as a step toward the modern one | Record what the result was *for*, not only what it led to |
| Legend as fact | Pythagoras, the Rhind scribe, Heron’s dates | `traditional` and `disputed` statuses, printed |
| Timeline as decoration | A beautiful graphic with no data behind it | Audit first; draw second |

## 8. Open questions

1. Does the book print a date under every entry, or only in the appendix? A date
   on the page is a claim repeated 256 times.
2. Is "appeared" the right word, or should the heading be "The wonders in
   historical order"?
3. How many independent discoveries does an entry carry before the timeline
   becomes unreadable?
4. Do the sixteen parts get period labels, and who defends them?
5. Is the timeline a separate page, or a mode of the catalogue page?
