# Precedents and a twenty-entry pilot

**Status:** proposal  
**Prepared:** 11 November 2026  
**Related:** [`README.md`](README.md) · [`01-chronology.md`](01-chronology.md) ·
[`02-lineage.md`](02-lineage.md)

## 1. What others have done

| Precedent | What it is | What to take | What to avoid |
|:--|:--|:--|:--|
| **MacTutor History of Mathematics Archive** (St Andrews) | Free scholarly biographies and history topics, maintained since the 1990s | The biography model; the discipline of citing sources; stable page names | Its scope is people and topics, not a curated 256; do not copy its prose |
| **Mathematics Genealogy Project** | A database of doctoral advisor–student links, hundreds of thousands of records | The idea that lineage is data, not a diagram; stable person IDs | Advisor links are not conceptual lineage; it starts only in the modern era |
| **Pickover, *The Math Book* (2009)** | 250 milestones, one page each, in chronological order, each with an image | Chronological ordering as a second axis; one image per entry; a page per wonder | Chronology as the *only* order loses the thematic argument; dates there are often asserted without visible support |
| **Stillwell, *Mathematics and Its History*** | A textbook organised by mathematical development | Showing what led to what without pretending it was inevitable | Its audience already knows the mathematics; ours does not |
| **Katz (ed.), *The Mathematics of Egypt, Mesopotamia, China, India, and Islam*** | A sourcebook of non-European mathematics | Primary texts in translation; the corrective to a Greek-only story | Too specialised to quote at length; use it to check priority claims |
| **Joseph, *The Crest of the Peacock*** | A history of non-European roots | The framing question: whose mathematics is this? | Polemic in places; use as a check, not as the only source |
| **The Oxford Handbook of the History of Mathematics** | Historiography and themes | How to avoid Whig history and anachronism | Not a source of dates |
| **Wikipedia "Timeline of mathematics"** | A long list of dated events | A finding aid; a place to look for names | Never a citation; dates there are frequently unsourced |
| **Geneagrapher / MGP visualisations** | Tools that draw advisor trees | Focus+context; two degrees at a time | The hairball that results from drawing everything |

The closest single precedent is Pickover: one wonder per page, an image, a
chronological sequence. It proves the format is publishable. It also shows the
weakness — when chronology is the only order, the reader loses the argument about
how the ideas connect. This book already has the thematic argument; the history
tracks add the second axis without giving up the first.

## 2. The pilot

Twenty entries, chosen to stress the data model rather than to look good.

| Entry | Part | Why it is in the sample |
|:--|:--|:--|
| 003 Positional number systems | I | Anonymous, plural, very old; no single author |
| 010 Infinite geometric series | I | Archimedes; later Kerala work; a range of dates |
| 017 Quadratic formula | II | Babylonian procedure, Islamic algebra, European symbolism |
| 037 Heron’s formula | III | Disputed dates; a text that survives through a copy |
| 042 Spherical law of cosines | III | Multiple traditions; priority unclear |
| 067 Euler’s identity | V | Attested date, later form; a clean case |
| 081 Modular arithmetic | VI | Idea older than the 1801 statement |
| 088 Continued fractions | VI | Ancient algorithm, modern notation |
| 092 Prime number theorem | VI | Two independent proofs in 1896 |
| 093 Riemann hypothesis | VI | A conjecture: the status must be visible |
| 129 Euler characteristic | IX | A name attached long after the idea |
| 146 Bayes’ theorem | X | Posthumous publication; independent Laplace |
| 166 Nyquist–Shannon sampling | XI | Two people, two dates, one theorem |
| 173 Gödel’s first incompleteness theorem | XI | Precise date, precise claim |
| 185 Navier–Stokes equations | XII | Two names, a contested derivation, an open problem |
| 193 Newton’s second law | XIII | Priority disputes; a formalisation later than the idea |
| 209 Lorentz transformation | XIV | Lorentz, Poincaré, Einstein: a classic priority case |
| 241 Ideal gas law | XVI | Many contributors; a law, not a discovery |
| 254 Black–Scholes equation | XVI | Recent, living people, a formula that changed practice |
| 256 AdS/CFT correspondence | XVI | 1997, living author, a conjecture |

The sample deliberately includes the awkward cases: anonymous, plural, disputed,
posthumous, recent and conjectural. If the model survives these twenty, it will
survive the corpus.

## 3. What each pilot entry produces

1. A `chronology` block, with `basis`, `precision` and `status`.
2. A `lineage` block, with two or three before and after, each with a relation.
3. One source key per claim, added to `research/references.bib`.
4. A one-sentence hedge, in the entry’s prose, for any `disputed` date.
5. A note in `editorial.gaps` for anything that could not be established.

## 4. Pilot deliverables

| Deliverable | Size | Purpose |
|:--|:--|:--|
| Two-page chronology appendix mock | 20 rows of the eventual 256 | Tests the format, the status letters and the column widths |
| One-spread timeline mock | Two panels, 1500 as the break | Tests whether the shape is readable at all |
| Three lineage panels | 067, 146, 256 | Tests the printed size and the relation vocabulary |
| Three author pages | Euler, Bayes, Shannon | Tests the generated page and the aggregation |
| A data report | One page | How many of the 20 could be dated, and how many are disputed |

## 5. Acceptance criteria

| # | Criterion | How to judge |
|--:|:--|:--|
| 1 | Every date has a named basis | Read the block; no `basis`, no date |
| 2 | Every date has a status | `attested`, `attributed`, `traditional`, `disputed`, `unknown` |
| 3 | No false precision | A century-level source produces a century-level display |
| 4 | No "first" without a qualifier | Read every sentence that says first, earliest or original |
| 5 | Every lineage edge has a source | One source key per relation |
| 6 | Anonymous results are representable | 003, 010 and 129 pass without inventing a person |
| 7 | The appendix is readable at 8 pt | Print it and read it |
| 8 | The timeline does not mislead | A reader can see where the axis breaks |
| 9 | A historian can reproduce it | Give the report and the sources to a reviewer |
| 10 | The prose hedge is visible | A disputed date reads as disputed |

## 6. Effort

| Task | Estimate |
|:--|--:|
| Date and lineage audit, 20 entries × 30–45 min | 10–15 h |
| Bibliography additions | 2–3 h |
| Appendix and timeline mocks | 1–2 days |
| Print test and review | half a day |
| **Total** | **4–6 days** |

The full corpus, at the same rate, is roughly 130–190 hours: a month of focused
work, or one strand of the writing programme carried alongside the entries.

## 7. Stop conditions

- Fewer than fifteen of the twenty can be dated from a defensible source.
- More than a third of the sample turns out to be `disputed`, and the disputes
  cannot be stated in the space available.
- The appendix cannot be made to fit four to six pages without dropping entries.
- The timeline needs a scale change that a reader cannot see.
- A historian reviewer finds false attributions in the sample.

Stopping is a result. A book with no dates is better than a book with confident
wrong ones, and the prose in `the-discovery` can carry the history without a
structured claim.

## 8. What success looks like

- The appendix reads like a reference, not a list: sorted, dated, and visibly
  honest about what is uncertain.
- The timeline shows, at a glance, that the book’s modern parts are dense and its
  ancient parts are thin — and the reader can see why.
- The lineage panels make a reader say "I did not know that came from there".
- The three author pages are generated, not written, and they are already useful.
- The model has a place for a culture, a school and a lost text, not only for a
  man with dates.

## 9. Open questions for the pilot

1. Does a status letter in the appendix clutter it, or save it?
2. Is a century label enough for the ancient entries, or does the reader want a
   range?
3. Are two before and two after better than three and three on the page?
4. Do author pages need a portrait, or is a date and a line of work enough?
5. Does the timeline belong beside the catalogue, or in its own place in the site?
