# Brainstorm · exploration, codes, history and a companion site

**Status:** proposals for author decision — nothing here is approved or built  
**Prepared:** 11 November 2026  
**Scope:** this folder only. No entry, template, build or validator file has been
changed to test these ideas.  
**Read first:** [`00-overview.md`](00-overview.md). Most of this is a digital
programme; the printed book gains a code, a note and a colophon line, and
[`print-form.md`](print-form.md) prices every change to the page.

**The programme that sequences all of it:** [`plan.md`](plan.md) — the missing
data layer, the view registry, the phases, the costs, and what to decline.

## 1. The idea in one paragraph

The book argues that each wonder rewards further exploration, and then the page
stops: the expression sits there, complete and inert. A reader who wants to try a
different number, see the curve move, read the paper behind the claim, or know who
came before has to leave the book and start again from a search box. The proposals
here close that gap from four directions: a **code** in print that carries a
permanent address, a **page** behind it that holds what paper cannot, a **menu** of
computation, reference and interaction on that page, and a **history** layer that
shows when each result appeared and whose shoulders it stood on. Each is useful
alone. Together they turn every entry into a doorway.

Most of what follows is the website a code opens. Three changes are required by
the code itself — the block, the note that explains it, and the colophon line —
and three more are optional editorial additions. [`print-form.md`](print-form.md)
prices each of them.

## 2. How the parts fit

```
printed entry
   │  QR code (print, posters)
   ▼
https://ericmourant.xyz/mw/w/067      ← 32 characters, v3 at level Q (14.8 mm)
   │  the same page, generated twice
   ▼
https://ericmourant.xyz/mw/wonders/067-eulers-identity
   ├── the expression, the plate, the date
   ├── Try it      Wolfram|Alpha query, or an app
   ├── Read        Wikipedia, Wikidata, a DOI, OEIS, DLMF
   ├── In your field   a profession lens
   ├── Before/after    the lineage panel
   └── Next        the entries this one connects to
```

The base is fixed by the author at `https://ericmourant.xyz/mw`. At 32 characters
per entry URL it produces version 3 codes, 29 modules, 14.8 mm at 0.40 mm per
module — the size the page design was drawn around.

The tracks are not rivals. `qr/` is the transport; `destinations/` is the menu;
`wolfram/` is one item on it; `professions/` is a second doorway into the same
entry; `history/` is the other axis. The order matters: **the code must point at
our URL, not at Wolfram|Alpha**, because a printed code cannot be edited and a
third-party URL is not ours to keep.

## 3. The proposals

| # | Proposal | Medium | Document | Cost, first estimate | What must exist first |
|--:|:--|:--|:--|:--|:--|
| 1 | A companion site with one page per wonder | Digital | [`qr/04-entry-resource-pages.md`](qr/04-entry-resource-pages.md) | 2–4 days of build work; the writing is the real cost | A frozen URL scheme |
| 2 | A QR code in print per entry, pointing at `/mw/w/<id>` | **Print** | [`qr/README.md`](qr/README.md) | ~1 s of compute for all 256 codes; the design work is the cost | Frozen base, pages, paths |
| 3 | An authored Wolfram\|Alpha query per entry | Digital | [`wolfram/README.md`](wolfram/README.md) | 20–40 minutes per entry, plus review | A pilot to judge the standard |
| 4 | Live Wolfram\|Alpha results inside our pages | Digital | [`wolfram/03-api-terms-and-alternatives.md`](wolfram/03-api-terms-and-alternatives.md) | Licence negotiation, no public price | A commercial agreement and an attribution area |
| 5 | A menu of stable destinations per entry | Digital | [`destinations/README.md`](destinations/README.md) | 30–60 minutes per entry | One primary exit chosen per entry |
| 6 | Custom HTML applications for the wonders that move | Digital | [`destinations/02-custom-applications.md`](destinations/02-custom-applications.md) | Half a day to five days each | Three pilot apps and a test harness |
| 7 | Profession lenses: the same wonder in a reader’s own field | Digital | [`professions/README.md`](professions/README.md) | 2–4 hours per lens, plus a practitioner review | Six to twelve wonders per profession |
| 8 | A plate (one image) for every wonder | Digital, optional print | [`destinations/05-plates.md`](destinations/05-plates.md) | 2–3 weeks for the rules, then curation | A visual system and a print size decision |
| 9 | Chronology and lineage: when, and after whom | Digital, optional print | [`history/README.md`](history/README.md) | 30–45 minutes per entry, plus a historian’s review | A date audit of twenty entries |

The recommendation running through the folders: build 1 and 2 thinly, do 3, 5 and
7 on pilots, decide 8 and 9 after their pilots, and leave 4 alone unless the
companion site ever earns money of its own.

## 4. The expansion tracks

| Folder | Promise to the reader | The hard part | First move |
|:--|:--|:--|:--|
| [`qr/`](qr/README.md) | "This page has an address you can keep" | Print reliability and permanence | A proof with three codes |
| [`wolfram/`](wolfram/README.md) | "Change a number and see" | Authoring a query that teaches something | Eight-entry pilot |
| [`destinations/`](destinations/README.md) | "The next thing you want is one tap away" | Choosing one exit, and keeping it alive | Twenty-entry map |
| [`destinations/05-plates.md`](destinations/05-plates.md) | "Every wonder looks like itself" | A visual system that survives 256 uses | Twelve plates |
| [`professions/`](professions/README.md) | "Here is where this enters your work" | Honesty about models and their limits | Three lenses |
| [`history/`](history/README.md) | "Here is when it appeared, and who came before" | Dates and attributions that can be defended | Twenty-entry date audit |
| [`print-form.md`](print-form.md) | "The page still reads as one book" | Doing only what the code requires | Approve the block and its tokens |

## 5. What already exists to build on

This is not a new product bolted onto the book. The repository already holds most
of the structure:

| Already there | Where | What it gives the proposals |
|:--|:--|:--|
| 256 stable IDs and slugs | `content/entries/` | A permanent key for every URL and every code |
| A machine index of all entries | `catalogue/export/catalogue.json` | Everything a page template needs, without parsing prose |
| A generated site | `make web` → `build/html/index.html`, `catalogue.html` | Anchors `#w001`…`#w256` already exist |
| Pandoc → Typst → PDF, with MathML in HTML | `tools/wonders/build.py` | One place to inject an exploration block into every format |
| The validator’s structural and artefact checks | `make validate` | A place to enforce link, code, plate and alt-text rules |
| Three entries at full depth | 001, 067, 256 | The pilot material, already written |

The companion site is therefore an extension of `make web`, not a separate
project with its own data. That matters: two sources of truth is the failure mode
this repository was built to avoid.

## 6. The rule that governs everything

> A code may add to the book. It may never carry information the entry needs.

Consequences, all of them enforceable:

- every code is accompanied by its short URL in type, so a reader without a
  camera, or with a library copy, loses nothing;
- every linked page is readable without JavaScript, matching the current site’s
  MathML-only stance;
- no code, page, query, app or lens may be the only route to an explanation;
- nothing printed is generated from a URL we do not control and cannot fund;
- a lens, an app or a plate may simplify the presentation, never the claim.

## 7. Recommended sequence

| Step | Output | Estimate | Gate |
|:--|:--|--:|:--|
| 0 | Commit the base to ten-year renewal and reserve `/mw` for the book | 1 hour, plus the annual fee | Owner named |
| 1 | Per-entry pages, generated at both the short and readable paths | 2–4 days | Pages exist for all 256 |
| 2 | QR on the three exemplar entries in a printed proof | 1 day | Codes scan from paper, not just from a screen |
| 3 | Wolfram\|Alpha queries, a destination map and a date audit for those three entries | 1–2 days | Each exit teaches something the entry cannot |
| 4 | Twelve plates across six parts, in a contact sheet | 2–3 weeks | The format survives repetition |
| 5 | Three profession lenses and three apps | About two weeks | A practitioner and a maths reviewer sign off |
| 6 | Judge with evidence: scan test, query test, plate review, lens review, design review | 2 days | Author decision to scale or stop |
| 7 | Scale in waves alongside the writing programme | Per entry | Never ahead of the prose |

Step 7 decides whether this is a book with a companion or a second product that
starves the first. The corpus writing programme in
`docs/08-corpus-enhancement-plan.md` covers 253 entries; adding the digital layer
entry by entry, in the same pass, is cheap. Adding it afterwards is a second
project.

## 8. Decisions needed

1. **Permanence of the base.** The base is fixed at `https://ericmourant.xyz/mw`.
   Who is its named owner, how is renewal funded for ten years, and what prevents
   the domain being sold while printed codes point at it?
2. **Coverage of codes.** One per entry (256 codes, maximum utility, maximum
   furniture) or one per part (16 codes) or one at the front of the book? The
   pilot answers this with evidence rather than taste.
3. **Scope.** Is the companion site part of the first edition, or a separate
   product that follows it? The book must be able to ship without the site.
4. **Wolfram|Alpha posture.** Link out to the public site (no licence, no
   control), or pursue a commercial licence to show results on our own pages?
   The documents argue for link-out first, on terms grounds.
5. **Which history axis is printed.** A chronology appendix, lineage panels, both,
   or site only? Each costs pages and a historian’s time.
6. **Which visual system.** A plate for every entry is a fifty-page decision; the
   answer determines the design before the first plate is drawn.
7. **Who owns it after publication.** Corrections, dead links, new editions, lens
   reviews. A site with 256 pages and no owner decays faster than a printed book.

## 9. Evidence and dating

Every measurement in these folders was taken on 11 November 2026 from this
repository or from live probes, and each document says which is which. Wolfram|Alpha
changes its parser and its pages without notice; re-run the probes in
[`wolfram/01-query-art.md`](wolfram/01-query-art.md) before trusting a result.
The QR arithmetic comes from the QR standard’s own definitions and from
generated codes; it does not change.

Estimates are labelled as estimates. Where a count is unknown, the documents say
so and describe the audit that would produce it, rather than inventing a number.
