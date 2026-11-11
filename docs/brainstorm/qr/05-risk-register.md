# Risk register and fallbacks

**Status:** proposal  
**Prepared:** 11 November 2026  
**Covers:** both tracks — [`../wolfram/`](../wolfram/) and this folder

## 1. The risks, ranked

Likelihood and impact are judgements, stated so they can be argued with. The
mitigation column is the decision, not a wish.

| # | Risk | Likelihood | Impact | Mitigation | Owner |
|--:|:--|:--|:--|:--|:--|
| 1 | `ericmourant.xyz` lapses, is sold, or withdraws `/mw` | Low if managed | **Every printed code fails** | Ten-year registration, auto-renew, registrar lock, `/mw` reserved for the book, a sale clause, and a named successor | Author |
| 2 | No one maintains the site after publication | Medium | Pages rot; corrections stop reaching readers | Name an owner before the first code is printed; a static site and a build script make handover cheap | Author |
| 3 | Codes fail to scan on paper | Medium | Reader frustration; the feature looks careless | Pilot on a real proof; ≥95% first-attempt success; 0.40 mm floor; matte stock; test six devices | Designer |
| 4 | The design reads as clutter | Medium | The book looks self-published | Pilot on three entries; a proper caption style in `design/`; one code per page; stop if the review rejects it | Designer |
| 5 | Wolfram Alpha changes its parser or pages | Medium | A printed query stops working | Prefer plain syntax; re-run the pilot each edition; the code points at our page, which can be edited | Editor |
| 6 | A query is misunderstood | Medium | The reader sees a wrong interpretation | Human check of the interpretation pod; `status: verified` requires a person | Editor |
| 7 | Readers conclude a conjecture is proved | Medium | Wrong mathematics in the reader’s head | The prose says "compute"; conjecture entries get a caveat; no verdict-shaped links | Author |
| 8 | The companion site starves the corpus writing | High if unscheduled | The book ships late or thin | Phase the site after the writing programme’s first wave; the book must be able to ship without it | Author |
| 9 | Wolfram’s terms tighten, or a licence is needed | Low today | Embedded results become untenable | The design does not embed results; link-out only | Author |
| 10 | Third-party embeds bring licence or privacy problems | Medium | A takedown or a cookie banner | No third-party embeds in v1; each embed checked before use | Editor |
| 11 | A publisher wants the digital rights | Low | The site’s ownership becomes a contract question | Address the domain and pages in any publishing agreement | Author |
| 12 | A wrong code is printed for an entry | Low | A reader lands on the wrong wonder | Generated from the entry’s own ID; decoded back in CI; ID-mismatch rule fails the build | Build |
| 13 | Analytics collect personal data | Low | Privacy complaint | Aggregate counts only; host configured not to retain addresses | Build |
| 14 | The book becomes dependent on a third party | Medium | Its promise breaks when they do | Nothing in print carries required information; every code has a printed URL | Author |
| 15 | Cost creep from hosting, domains, tools | Low | Small, but permanent | Static hosting, one domain, no subscriptions, no vendor codes | Author |

## 2. The one that matters

Risk 1 is different in kind. A query that stops working is annoying; a domain that
lapses turns 256 printed promises into 256 advertisements. The base is now fixed
at `https://ericmourant.xyz/mw`, so the book’s permanence is bound to a domain it
does not own outright but does control. No other decision in either folder should
be taken before that domain is registered for a decade, renewed automatically and
paid for by someone who will still be there in ten years. That is why the sequence
in [`../README.md`](../README.md) puts step 0 first and calls it a gate.

## 3. Kill criteria

The programme should stop, or narrow, if any of these happens.

| Criterion | Threshold | Checked when |
|:--|:--|:--|
| Scan reliability | Below 90% first-attempt success on the printed proof | Pilot |
| Query value | Fewer than five of eight pilot entries pass the seven criteria | Pilot |
| Design | The author or designer judges the codes to spoil the page | Design review |
| Domain | No funded owner for ten years | Before printing |
| Maintenance | No named owner for the site | Before printing |
| Cost | Hosting or licensing acquires a recurring fee nobody has agreed to pay | Before printing |

A narrowed programme is not a failure. The book can be excellent with no code at
all.

## 4. Fallbacks, in order of ambition

| Level | What ships | Cost | Risk | When to choose it |
|:--|:--|:--|:--|:--|
| **A. Full** | Per-entry code, query and companion page | Highest | Highest | The pilot passes and the design review approves |
| **B. Per part** | One code on each of the 16 part openers, opening that part’s index page | Much lower | Lower | Per-entry codes prove too noisy |
| **C. Front matter** | One code in "How to read this book", plus a short URL on each part opener | Minimal | Minimal | The book is near press and the site is not ready |
| **D. URL appendix** | No codes; an appendix listing all 256 short URLs, one line each | Almost zero | Almost zero | Any doubt about scanning or maintenance |

Option D deserves a second look. Four to six pages of addresses gives every entry a
permanent, typeable destination, with no scanning, no ink, no design risk and no
dependence on a camera. It is the least fashionable option and the most robust.
It can also ship alongside B or C.

## 5. What each risk means for the plan

- **Risks 1, 2 and 15** are governance. They are solved with money and a name, not
  with technology.
- **Risks 3, 4 and 12** are print. They are solved with a pilot and a design
  review, and they cannot be solved on screen.
- **Risks 5, 6, 7 and 9** are editorial. They are solved by a person checking a
  query and a sentence, which is why the estimate is 20–40 minutes per entry and
  not 20 seconds.
- **Risks 8, 10, 11 and 13** are scope and law. They are solved by saying no
  early: no full text on the site, no third-party embeds, no tracking, and a
  publishing contract that names the domain.

## 6. If we do only one thing

Build the companion page for the three exemplars, and print **one** code in "How
to read this book" pointing at `https://ericmourant.xyz/mw/catalogue`. That single
code:

- tests the whole chain — generation, print, scan, page, maintenance — for one
  hundredth of the effort of the full programme;
- gives the reader a route without making a promise on 256 pages;
- can be extended to per-entry codes later without reprinting the code that
  already exists, because the destination is ours.

It is also the smallest version that can fail safely.
