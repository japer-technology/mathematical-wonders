# Lineage: the prehistory and posthistory of the authors

**Status:** data and editorial proposal  
**Prepared:** 11 November 2026  
**Related:** [`README.md`](README.md) · [`01-chronology.md`](01-chronology.md)

## 1. What "prehistory and posthistory" means here

For each wonder, two questions about the people:

- **Prehistory.** What did the credited author inherit — a problem, a notation, a
  method, a conjecture — and from whom?
- **Posthistory.** What did the result make possible, and who picked it up?

The book already records mathematical connections (`connections:` in the front
matter) and, in three exemplars, a short historical paragraph. It does not record
the human chain: who taught whom, who read whom, who was wrong first.

The strongest version of the idea is a **lineage panel** per entry, printed small
and repeated across the book:

```
Before                          After
Cotes, Logometria, 1714         Fourier, heat, 1822
Bernoulli, series, 1702         Cauchy, complex analysis, 1825
                                Riemann, surfaces, 1851
```

Three names each side is enough to show a queue. More than that becomes a
bibliography with faces.

## 2. Two lineages that must not be confused

| Lineage | What it records | Source | Use |
|:--|:--|:--|:--|
| **Conceptual** | Who used, generalised, corrected or applied whose result | Scholarship; primary texts | The before/after panel |
| **Personal** | Doctoral advisor to student | Mathematics Genealogy Project | Author pages, modern entries only |

The Mathematics Genealogy Project is a real, large, public database of doctoral
advising relationships. It is excellent for what it is, and it covers mostly the
modern institutional era. It cannot tell you that Euler read Cotes, and it has no
entry for Hypatia or al-Khwarizmi.

So: **the panels use conceptual lineage, with personal lineage as a supplement
where it exists.** Mixing them produces a family tree that looks authoritative and
means nothing.

## 3. The model

```yaml
lineage:
  people:
    - name: "Leonhard Euler"
      role: author            # author | co-author | transmitter | disputed
      dates: "1707–1783"
      place: "Berlin"
      qid: Q7604              # Wikidata, for a stable identifier
  before:
    - who: "Roger Cotes"
      work: "Logometria"
      year: 1714
      relation: prior-form    # prior-form | tool | problem | generalisation | independent
      status: attested
  after:
    - who: "Joseph Fourier"
      work: "Théorie analytique de la chaleur"
      year: 1822
      relation: generalisation
      status: attributed
    - who: "Augustin-Louis Cauchy"
      work: "complex function theory"
      year: 1825
      relation: tool
      status: attributed
```

| Field | Rule |
|:--|:--|
| `people` | The person or people the entry credits. `role` distinguishes the author from a transmitter or a disputed attribution |
| `dates`, `place` | Display dates only; the authoritative dates live with the source record |
| `qid` | Wikidata identifier, so author pages can key on a stable ID rather than a name |
| `before` / `after` | Two or three each. More is a bibliography |
| `relation` | What the link actually is: a prior form, a tool, a problem, a generalisation, an independent discovery |
| `status` | `attested`, `attributed`, `traditional`, `disputed`, `unknown` — the same vocabulary as chronology |

Three rules of substance:

1. **The relation must be specific.** "Influenced by" is not a relation; "supplied
   the series expansion Euler read off the trigonometric functions" is.
2. **Anonymous inheritance is allowed.** Place-value notation has no author; the
   `who` field can hold "Babylonian scribes" or "Indian astronomers", with
   `status: traditional`.
3. **Living people get no posthistory.** For entries from the last fifty years —
   AdS/CFT is 1997 — the `after` list is empty or limited to published
   developments, not to speculation about what a person will do next.

## 4. Sources, in order

| Need | Source | Note |
|:--|:--|:--|
| Biography and works | MacTutor History of Mathematics Archive | Free, scholarly, well referenced |
| Scholarly detail | *Dictionary of Scientific Biography* | The standard reference; library access |
| Advisor chains | Mathematics Genealogy Project | Modern institutional lineage only |
| Non-European traditions | Katz (ed.), *The Mathematics of Egypt, Mesopotamia, China, India, and Islam*; Joseph, *The Crest of the Peacock* | Essential for priority claims |
| Mathematical development | Stillwell, *Mathematics and Its History* | Good on what led to what |
| Historiography | *The Oxford Handbook of the History of Mathematics* | How to avoid the traps |
| Dates and identifiers | Wikidata | A key, not a source |
| The claim itself | The primary edition, cited in `references.bib` | The same standard as the entries |

A useful discipline: **the panel’s claims are no stronger than the entry’s
`sources` list allows.** If a lineage claim cannot be tied to a source already in
the bibliography, it is either added to the bibliography or marked `unverified`.

## 5. The traps

| Trap | What it looks like | Rule |
|:--|:--|:--|
| Conventional attribution | "Pythagoras proved…" for a result with no contemporary evidence | `status: traditional`; say "attributed to" |
| Priority dispute | Newton/Leibniz, or the many claimants to the calculus | Present the dispute, not a verdict |
| Eurocentric erasure | A lineage that begins with Thales although the method is Babylonian | Check Katz and Joseph before writing "first" |
| The lone genius | A panel with one name and no antecedents | Every entry gets a before list, even if it is a culture |
| Anachronism | "Prehistory of calculus" for Archimedes’ exhaustion | Describe what it was for, not what it anticipated |
| False continuity | Arrows that imply teaching where only influence exists | Relation vocabulary; dashed line for influence, solid for transmission |
| Hairball graph | A global graph of 300 people and 600 edges | Focus+context; two degrees at a time |
| Hagiography | Dates and portraits but no work | One line of work per name, or the name is cut |

## 6. The outputs

| Output | Where | Size | What it gives |
|:--|:--|:--|:--|
| Entry panel | Print and page | ~40 mm × 25 mm | Three before, three after, with dates |
| Author page | `/mw/people/<slug>` | One page per person | Every entry that names them, with dates and works |
| Lineage graph | `/mw/lineage` | Interactive | A walkable two-degree neighbourhood |
| Part-opener lineage strip | Print | Half a page × 16 | The people of a part, in order |

The printed cost is the decision. A panel on every entry is roughly a quarter page
each: 256 × 0.25 ≈ 64 pages, which is a different book. The print side is
consolidated in [`../print-form.md`](../print-form.md). Three cheaper options:

1. **Marginal note.** A two-line "Before / After" at the foot of the entry: about
   six lines of type, no image, perhaps 12–16 pages across the book.
2. **Part openers only.** Sixteen strips, each showing the people of that part in
   order. Cheap, elegant, and it makes the parts feel like periods.
3. **Online only.** The panels live on the page, the print keeps the prose.

Recommendation: option 2 for print, option 1 for the three exemplars as a test,
and the full panels online. The author pages are the real prize: they turn 256
entries into a small encyclopedia of people without printing a single extra page.

## 7. The author-page schema

```
/mw/people/leonhard-euler
  Leonhard Euler (1707–1783)
  Entries: 066, 067, 068, 069, 083, 090, 092, 129, 200, 201, …
  Works cited: Introductio (1748), Mechanica (1736), …
  Before: Bernoulli family (Johann, Jakob)
  After: Lagrange, Fourier, Cauchy, Riemann
  Sources: MacTutor; DSB; the entries' own bibliographies
```

Author pages are generated from the entry blocks, so they cannot drift. A person
appears because an entry names them, not because an editor remembered.

## 8. Risks

| Risk | Effect | Mitigation |
|:--|:--|:--|
| Attribution inflation | Panels full of unproven "influences" | Relation vocabulary; one source per edge |
| Historical flattening | Every entry gets the same three names (Euler, Gauss, Hilbert) | Audit for repetition; a panel that adds nothing is cut |
| Living-person claims | Posthistory about working mathematicians | No speculation; published work only |
| National framing | "German mathematics" | People and places of work, not nations |
| Print cost | 64 pages of panels | Part openers only, or marginal notes |
| Maintenance | 300 author pages with no owner | Generated from entries; reviewed with the entry |

## 9. Decisions

1. Panels, marginal notes, part-opener strips, or online only?
2. Is "author" the right word for a traditional or anonymous result, or does the
   book use "credited to"?
3. How many before/after names make a pattern rather than a list? (Recommendation:
   three and three, never more.)
4. Do author pages link to MacTutor and Wikidata, and does the book print those
   URLs or only the page?
5. Which reviewer signs off attributions — the history reviewer already in the
   status ladder, or a separate historian?
