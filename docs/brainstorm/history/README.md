# History: the order of discovery and the chain of people

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Related:** [`01-chronology.md`](01-chronology.md) · [`02-lineage.md`](02-lineage.md) ·
[`03-precedents-and-pilot.md`](03-precedents-and-pilot.md) ·
[`../destinations/README.md`](../destinations/README.md)

## 1. Two axes the book does not yet show

The book is organised by theme: sixteen parts, each a neighbourhood of ideas. That
order is an argument about how mathematics fits together, and it works. It is not
a history. A reader who wants to know **when** a result appeared, or **who** was
standing on whose shoulders, has only the prose in each entry, and no way to see
the pattern across 256 of them.

Two axes would answer that:

| Axis | Question | Output |
|:--|:--|:--|
| **Chronology** | When did this result first appear, and in what order do the wonders fall? | A dated block per entry, a chronology appendix, a timeline page |
| **Lineage** | Who inherited what, and what did this result make possible? | A before/after panel per entry, author pages, a lineage graph |

They are separate. A result can be old and have no known author (place-value
notation), or recent and have a clear line of descent (the Higgs mechanism). The
book needs both, and needs to keep them apart.

## 2. The measured obstacle

There are **no date fields in the corpus**. A scan of all 256 entry files finds no
`date`, `year`, `century`, `period` or `chronology` key in the front matter; dates
appear only inside prose, in sentences such as "the *Introductio in analysin
infinitorum* of 1748" or "Roger Cotes, in *Logometria* (1714)".

| Fact | Count | How measured |
|:--|--:|:--|
| Entries | 256 | `content/entries/` |
| Entries with a structured date | **0** | Front-matter key scan |
| Entries whose `the-discovery` section names a year or period | Many, but unparsed | Read of the exemplars; not yet counted |
| Entries with a `provenance` block | 253 | Front-matter scan |

So the timeline is not a plotting problem. It is a **data and editorial problem**:
256 dates have to be established, qualified and recorded before anything can be
drawn. That is the honest cost, and it is why this document proposes a small
audit before any visual design.

## 3. What the tracks would give the reader

**Chronology.**
- "This result is older than that one" — a fact the thematic order deliberately
  hides.
- A four-to-six page appendix, *The wonders in the order they appeared*, which
  turns the book into a reference for a reader who knows a date and wants the
  entry.
- A timeline page on the companion site, filterable by part and by century.
- A one-line date under each entry title: `1748 · Prussia`.

**Lineage.**
- A `Before / After` panel: two or three people or works the wonder inherited
  from, and two or three it enabled.
- Author pages on the site, collecting every entry in which a person appears.
- A graph the reader can walk: Euler to Euler’s formula to Fourier to the FFT.
- A guard against the "great man" story, because every panel shows a queue.

## 4. What this folder does not claim

Historical dating is where a mathematics book most easily becomes wrong. The
documents that follow therefore treat dates and attributions as **claims with a
status**, not facts with a number:

- `attested` — a primary source states it;
- `attributed` — the scholarly consensus, with a secondary source;
- `traditional` — a legend the culture tells (Pythagoras, the Rhind papyrus’s
  scribe);
- `disputed` — competent scholars disagree, and the entry says so;
- `unknown` — no date can be defended, and the entry says that too.

A book that prints "c. 1650 BCE" where it means "some time in the second
millennium BCE" has exchanged accuracy for the appearance of precision. These
tracks are designed to make that exchange visible.

## 5. The documents

| Document | What it settles |
|:--|:--|
| [`01-chronology.md`](01-chronology.md) | The date model, the audit, the appendix, the timeline page, the visual grammar |
| [`02-lineage.md`](02-lineage.md) | The before/after model, sources, attribution rules, author pages, the graph |
| [`03-precedents-and-pilot.md`](03-precedents-and-pilot.md) | What MacTutor, the Mathematics Genealogy Project and Pickover did; a 20-entry pilot |

## 6. Where they sit in the programme

| Stage | Work | Depends on |
|:--|:--|:--|
| 1 | Date audit of 20 entries across six parts | Nothing |
| 2 | Chronology block in front matter; appendix mock | The audit’s rubric |
| 3 | Timeline page | The audit, the site |
| 4 | Lineage panel for the three exemplars | A source-checking pass |
| 5 | Full corpus, alongside the writing programme | Both |

The history tracks are cheap to pilot and expensive to finish. The pilot exists to
find out whether the corpus supports the claims before 256 of them are written.

## 7. Decisions

1. Does the printed book carry a chronology appendix, or is the timeline a
   website-only feature? The appendix costs four to six pages and is the more
   useful artefact.
2. Is a date printed under every entry title, on the page, or only in the
   appendix? A printed date is a claim on every page.
3. Does the book adopt "c." and century-level precision as house style, or only
   year-level where a primary source supports it?
4. Author pages: one per person, or one per name as printed? The two differ when
   a name is conventional rather than historical.
5. Who signs off an attribution? This is the same reviewer as the history review
   already in the status ladder.
