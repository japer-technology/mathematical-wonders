# Beyond Wolfram: the destination menu

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Base:** `https://ericmourant.xyz/mw`  
**Related:** [`../qr/README.md`](../qr/README.md) ·
[`../wolfram/README.md`](../wolfram/README.md) ·
[`../professions/README.md`](../professions/README.md)

## 1. The principle: one code, one hub, many doors

A printed code has room for one destination. The reader has room for one action.
So the code keeps pointing at the entry page, and the page carries the menu:

```
QR  →  https://ericmourant.xyz/mw/w/067
              │
              ├── Try it        Wolfram|Alpha query        (computed)
              ├── Read          Wikipedia, Wikidata, DOI     (sourced)
              ├── Look          OEIS, DLMF, MathWorld        (reference)
              ├── Play          a custom HTML application    (interactive)
              ├── Apply         a profession lens            (situated)
              └── Cite          the entry, this edition      (stable)
```

The alternative — three codes per entry, one for Wolfram, one for Wikipedia, one
for the app — was rejected. It triples the furniture on a 116 mm text block, it
makes the reader choose before they know what the choices contain, and every code
added is a permanent promise. One code and an editable page is the only version
that can grow.

The consequence is a discipline: **the page is the product**. Its menu can change
after the book is printed; the code cannot. Every channel below is therefore an
exit from a page we own, never an entry point we do not control.

## 2. The channels

| Channel | What it gives the reader | Permanence | Terms | Effort per entry | Use it when |
|:--|:--|:--|:--|:--|:--|
| **Our entry page** | The hub: expression, orientation, menu | Ours | Ours | Generated | Always |
| **Wolfram\|Alpha** | A computed value, plot or family | Medium | Public site; link only | 20–40 min | The entry has something to compute |
| **Wikipedia** | Context, history, naming | Medium; titles change | CC BY-SA; attribution if quoting | 5 min | The reader needs the standard account |
| **Wikidata** | A stable identifier for a concept | High | CC0 | 5 min | A machine-stable key is wanted |
| **MathWorld** | A precise definition | Medium | Wolfram-owned; check permission | 10 min | The entry defines a named object |
| **OEIS** | Terms, formulae, references for a sequence | High (A-number) | Check terms | 10 min | The entry is a sequence |
| **DLMF** | Exact behaviour of special functions | High (section numbers) | Free, citable | 10 min | Gamma, zeta, Bessel, orthogonal polynomials |
| **DOI / arXiv** | The original paper | High (DOI) | Publisher terms | 15 min | A historical or technical claim needs its source |
| **Google search** | An open-ended hunt | Low | Ads, personalisation, drift | 2 min | Only when no stable page exists |
| **YouTube** | A lecture or a demonstration | Low | Standard licence; ads | 15 min | A specific talk beats a paragraph |
| **Internet Archive** | A scan of the original edition | High | Check the item | 15 min | A historical source is out of print |
| **Desmos / GeoGebra** | A curve to drag | Medium | Terms and keys | 30 min | A function family is the point |
| **Custom HTML app** | A model the reader can operate | Ours | Ours | 0.5–5 days | The idea needs manipulation |
| **Profession lens** | The same wonder in their work | Ours | Ours; scope note | 2–4 h | The reader is an educated specialist |
| **Plate image** | A visual identity for the wonder | Ours | Ours | Generated + curated | Every entry, if the plate programme runs |

## 3. The decision rule

1. **One primary exit per entry.** The thing the reader would most want next.
   Everything else is secondary, smaller, on the same page.
2. **Prefer stable identifiers.** DOI over publisher URL; Wikidata QID over
   Wikipedia title; OEIS A-number over a search; DLMF section over a book page.
3. **No search engine as the primary exit.** A search result is a page that has
   not been chosen. If the destination is worth printing, it is worth naming.
4. **Never link a claim to a page that does not make the claim.** A general
   article beside a specific statement is a false citation, and readers notice.
5. **Disclose the exit.** One sentence on the page: this link leaves the book’s
   site; that site has its own terms.
6. **Check the terms before printing a destination.** Linking is usually free;
   embedding, quoting and reproducing usually are not.

## 4. Why not simply link more

Three failure modes, all visible in published books that tried this:

| Failure | What it looks like | Prevention |
|:--|:--|:--|
| Link rot | A companion site whose links died before the second printing | Own the hub; prefer identifiers; check quarterly |
| Link fog | Twelve blue links at the end of every entry, none of them chosen | One primary exit, two or three secondary |
| Borrowed authority | A Wikipedia link standing in for a citation | Cite the source itself, with a DOI or a page number |

The first is the one that kills companion sites. It is also the one this
architecture is built to survive: the page can be repaired without a reprint.

## 5. The economics

| Item | Cost |
|:--|:--|
| Pages | One generated template, one route, one menu component |
| Server | None: static HTML |
| Per-entry curation | 30–60 minutes across all channels, once |
| Verification | A link checker in CI; a quarterly sweep for the 40 most cited |
| Hosting | The same static host as the rest of the site |

The real cost is not technical. It is the editorial hour per entry, spent
deciding which door a reader most wants. That hour is the feature.

## 6. Risks

| Risk | Mitigation |
|:--|:--|
| A third party changes or removes a page | Hub page editable; identifier-first links; archived snapshots for citations |
| Over-linking makes the entry look like a bibliography | One primary exit; a collapsed "more" list on screen; nothing extra in print |
| A link implies endorsement of a whole site | Name the page, not the site: "OEIS A000045", not "OEIS" |
| Wikipedia drift changes the meaning | Link the concept and, for quotations, a frozen `oldid` revision |
| Search results change with the reader | Use search only for open-ended aims, and say so in the label |
| Professional lenses look like advice | Scope note, practitioner reviewer, no diagnosis, no design, no legal opinion |

## 7. Decisions

1. Which channel is the **primary** exit for each part? The answer will differ:
   geometry wants a picture, number theory wants OEIS, physics wants a simulation.
2. Does the print edition name the primary exit in type ("Online: OEIS A000045"),
   or only say "More online"?
3. Is the search-engine link ever acceptable? (Recommendation: only on a page
   with no other stable destination, and never in print.)
4. Who owns the quarterly link sweep, and what is the acceptable failure rate?
5. Do the profession lenses live inside the same page or on their own routes?
   See [`../professions/README.md`](../professions/README.md).
