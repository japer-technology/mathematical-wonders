# 00 · Overview: a digital programme, a handful of print changes

**Status:** synthesis for author decision  
**Prepared:** 11 November 2026  
**Read this first**, then the track that interests you.  
**Related:** [`print-form.md`](print-form.md) · [`README.md`](README.md)

## 1. What this folder actually contains

The material has grown unevenly, so here is the measured shape of it before any
more ideas are added.

| Track | Documents | Words | Principal medium |
|:--|--:|--:|:--|
| `qr/` | 6 | 10,479 | Transport; three documents are about print |
| `wolfram/` | 5 | 8,640 | Digital |
| `destinations/` | 6 | 8,364 | Digital, with one print section (plates) |
| `professions/` | 3 | 4,278 | Digital |
| `history/` | 4 | 5,630 | Both: a timeline page and an appendix |
| Root (overview, print form, index) | 3 | 5,240 | Synthesis and print specification |
| **Total** | **27** | **42,631** | **About four-fifths digital** |

The print-specific material is concentrated in three places: `qr/02` (print
engineering), `qr/03` (the generator that feeds every format) and the print
sections of `qr/README`. Everything else describes a website.

That is the correct proportion, and it should be stated plainly at the top of the
programme rather than discovered by reading twenty-five documents. **This is a
digital-resources programme. The printed book changes only where it must, to show
a code and to explain it.**

## 2. The two ledgers

### Digital resources: the bulk of the work

| Resource | What it is | Where it lives | Specified? |
|:--|:--|:--|:--|
| Entry page | One page per wonder: expression, orientation, menu | `/mw/w/<id>/` and `/mw/wonders/<id>-<slug>/` | Yes: `qr/04` |
| Destination menu | Wolfram, Wikipedia, Wikidata, OEIS, DLMF, DOI, search, video | The page | Yes: `destinations/` |
| Queries | An authored, tested Wolfram\|Alpha action | The page and a printed line | Yes: `wolfram/` |
| Applications | A model the reader can operate | `/mw/apps/<slug>/` | Yes: `destinations/02` |
| Profession lenses | The wonder in a reader’s own field | `/mw/for/<profession>/<id>/` | Yes: `professions/` |
| Plates | One image per wonder, screen first | The page, social cards, posters | Yes: `destinations/05` |
| Timeline | The 256 in date order, filterable | `/mw/timeline` | Yes: `history/01` |
| Author pages | Every entry naming a person | `/mw/people/<slug>` | Yes: `history/02` |
| Errata | Corrections reaching a printed copy | `/mw/about/errata` | Sketched |
| Citation export | BibTeX/RIS for an entry | `/mw/w/<id>/cite` | **Missing** |
| Audio | A spoken entry, using the existing `spoken` field | The page; podcast feed | **Missing** |
| Notebooks | Runnable code for computational entries | Download from the page | **Missing** |
| Quizzes | A short self-check per entry | The page | **Missing** |
| Accessibility text | Alt text, spoken descriptions, MathML | Every format | Partly exists |

### Print form changes: the few

| # | Change | Required? | Page cost | Why it exists |
|--:|:--|:--|--:|:--|
| 1 | QR block: code, label, printed URL | **Required to show codes** | ~1.5 lines per entry | The transport |
| 2 | "How to read this book" note on codes | **Required** | 1 page | A code without an explanation is furniture |
| 3 | Colophon and errata note | **Required** | a few lines | Where to write when a code fails |
| 4 | Plate: one square image per wonder | Optional | ~33–80 pages | Visual identity |
| 5 | Chronology appendix | Optional | 4–6 pages | The order of discovery |
| 6 | Lineage strip or date line | Optional | 0–16 pages | The people and the period |

**What a plate is.** One image per wonder, in one square format throughout. The
word comes from illustrated reference books, where a plate is a standard-format
picture page — not a diagram set in the text. For 067 it might be the complex
exponential's spiral; for 037, a triangle with its incircle; for 187, the
bifurcation tree. It is the "unique image for each wonder" idea, given a production
rule so that 256 of them look like one book.

Only the first three are changes to the book’s **form** that the QR programme
requires. The other three are editorial additions that would exist even if no code
were ever printed. [`print-form.md`](print-form.md) specifies all six, with
measurements and design tokens.

## 3. The digital stack per entry

Not every entry needs every resource. Three tiers keep the programme finite.

| Tier | What the reader gets | How many entries | Effort each |
|:--|:--|--:|:--|
| **Every entry** | Page, expression, symbols, sources, connections, canonical URL, citation, plate thumbnail, date (if audited) | 256 | Generated |
| **Earned** | One primary exit, one query where a computation exists, one app where manipulation teaches, a date and lineage block | 60–120 | 30–60 min |
| **Flagship** | Two apps, a lens in two professions, audio, an author page cluster | 6–12 | 1–3 days |

The MVP is the first row. It can ship before any code is printed, and it makes the
book’s digital presence coherent even if the QR programme stops after the pilot.

## 4. What is not proposed

- No accounts, logins or paywall.
- No community, forum or comments.
- No video platform: clips are files, not a channel.
- No CMS: the site is generated from the manuscript.
- No AI chat or generated answers.
- No newsletter.
- No per-entry social media.

Each of these would turn a companion into a product with its own obligations. The
proposals are deliberately not that.

## 5. Decision matrix

| # | Proposal | Digital | Print | Effort | Depends on | Decision |
|--:|:--|:--:|:--:|:--|:--|:--|
| 1 | Entry pages | ● | ○ | 2–4 days | Base URL | Core |
| 2 | QR codes | ○ | ● | 1 day pilot | Pages exist | After 1 |
| 3 | Wolfram queries | ● | ○ (a line) | 20–40 min/entry | Pilot | After 1 |
| 4 | Embedded API results | ● | ○ | Licence | Commercial terms | Deferred |
| 5 | Destination menu | ● | ○ | 30–60 min/entry | Entry map | After 1 |
| 6 | Applications | ● | ○ | 0.5–5 days each | Three pilots | After 1 |
| 7 | Profession lenses | ● | ○ | 2–4 h each | Practitioner review | Pilot |
| 8 | Plates | ● | ○ (optional) | 2–3 weeks + curation | Visual system | Pilot |
| 9 | Chronology and lineage | ● | ○ (optional) | 30–45 min/entry | Date audit | Pilot |

● principal medium, ○ incidental or optional.

## 6. Revised sequence: digital first, print last

| Step | Work | Gate |
|:--|:--|:--|
| 0 | Commit the base and reserve `/mw` | Owner named |
| 1 | Generate the MVP page for all 256 entries | Every page resolves; no script required |
| 2 | Three exemplars: destinations, a query, a date block | The exits teach something |
| 3 | **Print gate:** one proof with three QR blocks | Scan test on paper |
| 4 | Three apps and three lenses | Reviewer sign-off |
| 5 | Twelve plates | Contact-sheet review |
| 6 | Twenty-entry chronology and lineage pilot | Historian’s review |
| 7 | Scale with the writing programme | Never ahead of the prose |

The order matters. Steps 1 and 2 create the destination. Step 3 prints a code that
points at something that exists. A code printed before step 1 is a promise with no
page behind it, which is the one failure the whole architecture exists to prevent.

## 7. Risks of conflating the two

| Risk | Cause | Mitigation |
|:--|:--|:--|
| Printing before the destination exists | Enthusiasm for the codes | The print gate at step 3 |
| Digital scope creep | Every idea is a page | The three tiers; flagship entries are few |
| Print churn for digital features | Plates and appendices designed before the site works | Optional print changes wait for step 5 |
| Page-count creep | A plate and an appendix in the same edition | Price each change separately in `print-form.md` |
| Two books | Publishing the full text on the site | Page carries a summary and extras; the entry stays in the book |
| Maintenance without an owner | 256 pages, 300 author pages, 16 lenses | A named owner before the first code is printed |

## 8. Where to read further

| If you want to decide… | Read |
|:--|:--|
| Whether the book’s form changes at all | [`print-form.md`](print-form.md) |
| How the transport works | [`qr/README.md`](qr/README.md), [`qr/02-print-engineering.md`](qr/02-print-engineering.md) |
| What sits behind the code | [`qr/04-entry-resource-pages.md`](qr/04-entry-resource-pages.md) |
| What the reader can do next | [`destinations/README.md`](destinations/README.md) |
| What can be computed | [`wolfram/README.md`](wolfram/README.md) |
| What a professional reader sees | [`professions/README.md`](professions/README.md) |
| When a wonder appeared, and after whom | [`history/README.md`](history/README.md) |
| What every wonder looks like | [`destinations/05-plates.md`](destinations/05-plates.md) |

## 9. What is still missing from the brainstorm

Five digital resources are named in the ledger but not yet specified. They are
listed here so the programme is honest about its own gaps.

| Missing | Why it matters | First move |
|:--|:--|:--|
| Audio narration | The `spoken` field already exists; a reader who cannot see the page is currently served only by text | A test: narrate 001 and 067, measure time and cost |
| Notebooks | Computational entries could ship a runnable SymPy notebook | One notebook for 010 or 037 |
| Quizzes | The Mipro study’s most-used feature | Ten questions for one part |
| Citation export | A reader citing the book wants a stable record | A static BibTeX file per entry |
| Offline bundle | A reader who wants the page without a signal | One entry as a standalone HTML file |

None of them changes the printed book. All of them are cheap to pilot and easy to
defer. They belong in the digital programme, not in the print specification.

## 10. The one-paragraph answer

Most of what has been brainstormed is a website: 256 entry pages, a menu of
destinations, a set of small applications, profession lenses, a timeline, author
pages and a plate for every wonder. The printed book gains one small block per
entry — a code, a label and a URL — plus a page explaining it and a line in the
colophon. Everything else that might change on the page, including plates and a
chronology appendix, is optional and separately priced. The code is the excuse for
the website; the website is the substance.
