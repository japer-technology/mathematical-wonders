# The companion site: one page per wonder

**Status:** proposal; the largest piece of work in either folder  
**Prepared:** 11 November 2026  
**Builds on:** `make web` (`tools/wonders/build.py`, `templates/html.html`,
`templates/catalogue.html`)  
**Related:** [`01-link-architecture.md`](01-link-architecture.md) ·
[`03-production-pipeline.md`](03-production-pipeline.md)

## 1. What the page is for

A reader arrives from a code, a search or a shared link, having just read one
entry. The page has five jobs, in this order:

1. **Confirm they are in the right place.** The title, the number and the
   expression, exactly as printed.
2. **Let them try something.** A query or a control that changes a number and
   shows what happens.
3. **Show them the source.** The paper, book or archive the entry rests on, with
   a link that resolves.
4. **Offer the next wonder.** The connections the entry already declares.
5. **Let them correct us.** An errata route, because a printed book cannot be
   patched.

Everything else — biography, blog, newsletter, merchandise — is out of scope and
should stay out until the five jobs are done well 256 times.

## 2. What already exists

| Piece | Where | State |
|:--|:--|:--|
| A generated site | `build/html/index.html`, `catalogue.html` | Works, one page for the whole book |
| Stable anchors | `#w001` … `#w256` | Already emitted and used by the catalogue |
| A machine index | `catalogue/export/catalogue.json` | Title, slug, part, expression, symbols, connections, sources, summary |
| MathML rendering | `templates/html.html`, `templates/book.css` | No scripts required to read |
| Three exemplars | 001, 067, 256 | Full-depth entries to design against |

The site is therefore not a greenfield project. It needs a template per entry,
a route, and a generator pass — not a new content management system.

## 3. The page, block by block

| Block | Holds | Source | Generated or authored |
|:--|:--|:--|:--|
| Masthead | Wordmark, part, wonder number | `book.yaml`, front matter | Generated |
| Title and expression | The title, the canonical expression | Front matter | Generated |
| Orientation | 30–50 words saying what the reader is looking at | `summary` field, then edited | Seeded, then authored |
| Try it | The Wolfram Alpha query, its label and what it shows | `explore.wolfram` | Authored |
| See it | One interactive or one clip | `explore` extension | Authored |
| Symbols | The entry’s symbol table | Front matter | Generated |
| Read | The sources, with links | `sources` + `research/references.bib` | Generated |
| Next | The connected wonders | `connections` | Generated |
| Provenance | Edition, page, last updated, status | `book.yaml`, front matter | Generated |
| Errata | Corrections to this entry since printing | A corrections file | Authored |
| Colophon | Credit, licence, contact | `book.yaml` | Generated |

Deliberately absent: the full entry text. The page is a companion, not a
republication. A summary, the expression and the extras are enough to be useful
and little enough that the book remains the place to read the argument. If the
author decides otherwise, the decision should be explicit, because it changes what
the book is for.

## 4. URLs

Every route sits under the base `https://ericmourant.xyz/mw`, so the site is a
subtree of the existing estate rather than a domain of its own. Assets are
root-absolute for that reason: `/mw/assets/book.css`, not `/assets/book.css`.

| Route | Serves | Note |
|:--|:--|:--|
| `/mw/` | The front of the book: title, parts, how to read | Existing index |
| `/mw/w/<id>/` | The page, short path | This is what the code carries |
| `/mw/wonders/<id>-<slug>/` | The same page, readable path | Canonical URL |
| `/mw/parts/<slug>/` | A part introduction and its 16 wonders | Generated from `catalogue.json` |
| `/mw/catalogue/` | The searchable catalogue | Existing `catalogue.html` |
| `/mw/about/` | Colophon, edition, contact, errata policy | Authored |
| `/mw/sitemap.xml` | Every canonical URL | Generated |

Rules:

- **One canonical URL per wonder**, declared with `<link rel="canonical">` on both
  paths.
- **Lower-case, hyphenated slugs**, matching the entry’s existing `slug`.
- **No query strings for identity.** `?id=067` is shorter to type and worse in
  every other way.
- **Fragments are stable**: `#the-expression`, `#symbols`, `#sources`, so a
  citation can point at a section rather than a page.

## 5. Build and hosting

The site is generated, never hand-edited. A hand-edited page would become a
second source of truth before the first edition shipped.

| Decision | Choice | Reason |
|:--|:--|:--|
| Generator | An extension of `build_html()` in `tools/wonders/build.py` | Reuses the loader, the catalogue and the templates |
| Output | `build/html/` | Already the site’s home |
| Hosting | A static host with deploy previews (Cloudflare Pages, GitHub Pages, Netlify) | No server to patch; previews per pull request |
| Database | None | 256 pages do not need one |
| Runtime JS | None required to read; optional for interactives | Matches the current site’s stance |
| Search | A pre-built index, or the catalogue page filtered client-side | 256 entries is small enough for either |
| Feeds | None in v1 | Nothing to syndicate yet |

The deploy preview is the editorial tool: a writer changes an entry, opens a pull
request, and reads the rendered page before approving it. That is the same loop
the PDF proof already uses.

## 6. Interactives

The menu, ranked by cost against robustness. The first two are the ones to build
first; the rest are options for a page that has earned them.

| Option | Good for | Runtime | Licence | Verdict |
|:--|:--|:--|:--|:--|
| **Inline SVG plus a range input** | A parameter that moves a curve or a shape | None beyond a few lines of JS | Ours | **Start here** |
| **A pre-rendered Manim clip** | Motion: a limit, a rotation, a proof unfolding | Video, no JS | MIT | **Start here, sparingly** |
| JSXGraph | Dragging geometric constructions | ~200 KB script | Check before use | Second wave |
| Desmos embed | Function plotting with a slider | External script, API key | Terms apply | Only if a page needs it |
| GeoGebra applet | Construction geometry | External script | Commercial use needs checking | Only if a page needs it |
| Observable Plot or D3 | Statistical charts | Script | Free | For the probability part |
| Pyodide | Running Python in the page | Multi-megabyte download | Free | Avoid in v1 |

Rules for any interactive:

- **A static fallback always exists.** A figure, a video poster, or the expression
  itself. The page must read with scripts disabled.
- **Keyboard and numeric input**, not just dragging. A slider without a number
  field is inaccessible.
- **No autoplay, no sound, no motion without `prefers-reduced-motion`.**
- **No third-party tracker** in an embed, and no embed on a page that carries no
  interaction.

## 7. Producing 256 pages

| Work | Per entry | Total | Can be automated |
|:--|--:|--:|:--|
| Page from front matter and catalogue | seconds | minutes | Yes |
| Orientation paragraph | 10 min | ~43 h | Seeded from `summary`, edited |
| Try-it query and sentence | 20–40 min | 85–170 h | No; see the Wolfram folder |
| See-it figure or clip | 30 min–2 h | 128–512 h | Partly |
| Sources with resolving links | 5 min | ~21 h | Partly, from BibTeX |
| Errata | as needed | — | No |

The table is the honest reason this is a programme rather than a sprint. The
generated layer is cheap; the authored layer is the book’s own work, done a second
time in a second medium.

**Sequencing that avoids waste:** build the generated layer first, so every entry
has a correct page with expression, symbols, sources and connections. Then add the
authored layer entry by entry, in the same pass as the corpus writing programme,
so the prose and the page are written by the same person at the same time.

## 8. Accessibility

Target: WCAG 2.2 AA, tested with a screen reader, not just a checklist.

| Requirement | Implementation |
|:--|:--|
| Mathematics | MathML, as the current site already does; no image-only equations |
| Structure | One `h1`, ordered headings, landmarks, a skip link |
| Keyboard | Every control reachable and operable; visible focus |
| Motion | `prefers-reduced-motion` respected; no autoplay |
| Contrast | 4.5:1 for text, 3:1 for large text and controls |
| Language | `lang="en-AU"` on the document; `lang` on foreign quotations |
| Links | Descriptive text, never "click here"; the outbound Wolfram link is marked as leaving the site |
| Alt text | Every figure, from the entry’s `accessibility` block where present |
| Errors | Form errors described in text, not by colour alone |

The current template already has a skip link, a theme toggle with an aria-label
and a no-script reading path. The entry template should inherit all three.

## 9. Privacy, analytics and cost

| Item | Choice | Cost |
|:--|:--|:--|
| Hosting | Static host free tier | ~0 |
| Domain | The same domain as the codes | AUD 20–40 a year, to be confirmed at registration |
| Analytics | Aggregate request counts from the host, no cookies | 0 |
| Third parties | None in v1 | 0 |
| Email | A single contact address | 0 |

Two rules: no cookie banner, because no cookies; and no third-party embeds that
would create one. The outbound hop to Wolfram Alpha is disclosed in one sentence
beside the link.

## 10. Discovery

Search engines are a secondary audience, not the design driver. Still, the basics
cost nothing:

- one canonical URL per wonder, with a readable slug;
- a `sitemap.xml` regenerated on every build;
- `LearningResource` structured data per page (name, description, about,
  isPartOf), which is honest and helps a search engine understand the page;
- the same title and expression as the printed entry, so a search for the wonder’s
  name finds the page;
- no keyword stuffing, no doorway pages, no per-entry social cards in v1.

## 11. Roadmap

| Phase | Scope | Estimate | Gate |
|:--|:--|--:|:--|
| 0 | Freeze the URL scheme; generate both paths for 256 entries; sitemap | 2–4 days | Pages exist, all links resolve |
| 1 | Three exemplars at full depth, with one interactive each | 2 days | Author review of the design |
| 2 | Entry pages for the whole corpus, generated layer only | 1 day | Validator passes; no broken links |
| 3 | Authored extras for 30 entries | 15–20 h | The pilot’s standard holds |
| 4 | Interactives for the 20 most visual entries | 2–3 weeks | Each has a static fallback |
| 5 | Errata and edition tracking | 2 days | A printed correction reaches the page |

Phase 0 and 1 are the ones that need a decision. Everything after them is
incremental and can pause without breaking the book.

## 12. Governance

- **Generated, not edited.** The site is a build artefact. Corrections go into
  entries, not into HTML.
- **One repository.** The site and the book share a commit history, so a change
  to an entry and the page it produces are reviewed together.
- **Edition banner.** Each page states the edition it belongs to, so a reader can
  tell whether the page matches the copy in their hands.
- **Errata file.** A single `content/errata.md`, rendered per entry, so a
  correction is written once and appears where it is needed.
- **A named owner.** A site with 256 pages and no owner is a broken site with a
  delay.

## 13. Open questions

1. Does the page carry the entry’s full text, a summary, or nothing but the
   extras? (Recommendation: summary plus extras.)
2. Is the site part of the first edition, or a second product that follows it?
3. Which 20 entries deserve an interactive, and who builds them?
4. Does the catalogue page need search, or is a part-by-part list enough for 256?
5. What happens to the site if the book is sold to a publisher who wants the
   digital rights? The domain and the pages should be addressed in the contract.
