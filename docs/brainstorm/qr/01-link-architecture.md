# Link architecture

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Measured:** URL lengths and QR versions, 11 November 2026

## 1. Requirements

A printed code sets requirements that a web link does not:

| Requirement | Consequence |
|:--|:--|
| It must work for at least ten years | The domain must be funded and renewed for the life of the edition |
| It must work with no login | No accounts, no paywall, no consent wall in front of the page |
| It must work from a library copy in another country | No geo-blocking, no app, no local number |
| It must be short | Every character costs modules, and modules cost millimetres |
| It must survive a slug change | The ID is the key; the readable name is decoration |
| It must be measurable | We need to know which codes are scanned and which are broken |
| It must not depend on JavaScript | The current site renders mathematics as MathML, with no scripts required |
| It must be cheap to keep | A static site, no database, no server to patch |

## 2. The URL shapes

All four were generated at error-correction level Q on 11 November 2026, with
`segno` 1.6.6.

| Shape | Example | Length | Version | Modules | Box at 0.40 mm | Verdict |
|:--|:--|--:|--:|--:|--:|:--|
| ID only | `https://ericmourant.xyz/mw/w/067` | 32 | 3 | 29 | 14.8 mm | **Use for the code** |
| ID and slug | `https://ericmourant.xyz/mw/wonders/067-eulers-identity` | 54 | 5 | 37 | 18.0 mm | Use for humans and search |
| Bare ID | `https://ericmourant.xyz/mw/067` | 30 | 3 | 29 | 14.8 mm | Reserved for something else later |
| Query string | `https://ericmourant.xyz/mw/w?id=067` | 35 | 4 | 33 | 16.4 mm | Fragile and no shorter |

Rules that follow:

- **Lower case only.** Paths are case-sensitive on most hosts, so pick one case and
  never vary it. Lower-case letters put the payload in byte mode rather than
  alphanumeric mode; that is expected, and mixing case only adds ambiguity.
- **No trailing punctuation.** A full stop after a URL in print is read by some
  scanners as part of it.
- **No hyphens in the domain.** They are lost in speech and misheard on the
  phone.
- **No characters that need escaping.** The path should be digits and lower-case
  letters only.

## 3. The base

The base is fixed at `https://ericmourant.xyz/mw` — 27 characters, with the book
occupying the `/mw` path on an existing estate. That decision is made, so the
question is no longer which domain to choose but what the choice obliges.

| Measure | Value |
|:--|--:|
| Base length | 27 |
| Entry URL (`/w/067`) | 32 |
| Version at level Q | 3 |
| Modules | 29 |
| Minimum box at 0.40 mm | 14.8 mm |
| Version at level H | 4 |
| Minimum box at level H | 16.4 mm |
| Codes that land on version 3 at Q | 256 of 256 |

The path prefix costs nothing that matters. A dedicated two-letter host would give
an 18-character URL and a version 2 code at 13.2 mm — 1.6 mm smaller, which is
not worth a new domain and a second permanence problem. At 32 characters the URL
still fits version 3 at level Q, the size the page was designed around.

What the base now obliges:

1. **`ericmourant.xyz` must outlive the edition.** Register and renew it for at
   least ten years, with automatic renewal and registrar lock. A lapsed domain is
   worse than no code: it shows an advertisement where the book promised a page.
2. **`/mw` is reserved for the book.** No experiment, campaign or client project
   may take that path. It is the book’s address, not a folder that happens to be
   free.
3. **The domain may not be sold while a printed code points at it.** If the estate
   is ever transferred, the transfer must carry a forwarding obligation, in
   writing, for the life of the edition.
4. **A dedicated book domain later does not rescue the printed codes.** New codes
   can use a new domain; old ones still resolve to `ericmourant.xyz`, so the old
   domain must keep serving for a decade. The cheapest permanent choice is the
   one already made.
5. **No vendor shortener.** `bit.ly` and its competitors can change terms, expire
   links or disappear, and they put a third party in the path of every scan.

## 4. Two routes, one page

The recommendation is to generate the entry page at **both** paths from one
template:

```
https://ericmourant.xyz/mw/wonders/067-eulers-identity/   ← readable, canonical
https://ericmourant.xyz/mw/w/067/                         ← the same page, for the code
```

The short page carries `<link rel="canonical" href="…/mw/wonders/067-eulers-identity/">`
and uses root-absolute asset paths (`/mw/assets/book.css`), so it works at any
depth. Nothing redirects; nothing depends on a host feature; a scan is one request.

The reason to prefer this over a redirect is durability. A redirect is a rule
that must be maintained, and a 301 is cached by browsers indefinitely — the one
mistake you cannot take back. A generated page cannot drift from the mapping,
because both are built from the same catalogue in the same run.

| Approach | Requests | Depends on | Survives a slug change | Risk |
|:--|--:|:--|:--|:--|
| Generate the page at both paths | 1 | Nothing | Yes, on the next build | Duplicate HTML, resolved by the canonical link |
| Host-level 302 from `/w/067` | 2 | A host rule file | Yes, by editing the rule | A second system to keep in sync |
| Host-level 301 from `/w/067` | 2 | A host rule file | Yes, but caches are permanent | A wrong 301 is effectively irreversible |
| Meta refresh page | 2 | Nothing | Yes, by regenerating | Not a real redirect; slower; some in-app browsers mishandle it |

Where a redirect is still right: if the domain ever moves, the old domain should
301 every path to the new one for at least ten years. That is a different job from
serving a printed code.

## 5. Permanence policy

These are the rules to write into the repository, not just into a document.

1. **IDs are immutable.** `content/entries/067-*.md` keeps `id: '067'` for ever.
2. **The URL map is generated.** `catalogue.json` is the only source of paths.
3. **A slug may change.** The readable URL changes with it; the ID page does not.
4. **A withdrawn wonder gets a tombstone,** not a 404: a page stating that the
   wonder was withdrawn, the edition it appeared in, and where its material went.
5. **A code is never reused** for a different wonder, even if the first one is
   withdrawn.
6. **The domain is renewed automatically,** locked at the registrar, and has a
   named owner and a documented succession.
7. **A frozen copy of the site is archived annually** with a citable identifier,
   so the page can be read even if the domain fails.
8. **The mapping is tagged per edition,** so the state of the site on the day the
   book went to press can be reconstructed.

## 6. Static or dynamic codes

| | Static (literal URL) | Dynamic (vendor shortener) |
|:--|:--|:--|
| Who controls the destination | Us | The vendor, then us through their dashboard |
| Rewritable after print | Only by changing our own page | Yes |
| Expiry | Never | Often, with the subscription |
| Tracking | Ours, aggregate | The vendor’s, often per-scan |
| Cost | Zero | Monthly |
| Privacy | No third party learns who scanned | A third party sees every scan |

A dynamic code sounds attractive because it can be repointed. It should be
rejected: the repointing can be done at our own page, without a subscription, and
a vendor in the path of every scan is a privacy problem for a book with no need
for one.

## 7. Measurement and privacy

What to record: a count of requests to `/w/<id>`, aggregated per day, with no
cookies, no fingerprinting and no per-reader identifier. What not to record: IP
addresses (or, if the host logs them, do not retain them), user agents, referrers
from other sites.

Three cautions about the numbers:

- **They are approximate.** Link previews, scanner apps, corporate proxies and
  our own tests all add or remove requests. Treat them as a ranking, not a count.
- **A low count is not a failure.** A library copy is scanned by one person and
  read by fifty.
- **Disclose the outbound hop.** The page should say that following the Wolfram
  Alpha link leaves the site, in one sentence, once.

The legal frame: aggregate counts are not personal information, but a server log
that retains addresses is. The simplest compliance position is to configure the
host not to retain them.

## 8. Error pages

| Situation | What the reader sees |
|:--|:--|
| Unknown ID | A page listing all 256 entries, with the nearest matches by number |
| A retired wonder | Its tombstone, with the edition and the reason |
| A code damaged in print | The printed short URL, typed by hand, reaches the same place |
| No network | Nothing. The book must not need the code |

The 404 page should never be the host’s default. It is part of the book’s
furniture and should carry the same type, the same wordmark and a way back.

## 9. Editions

- **Codes persist across editions.** The same wonder keeps the same ID and the
  same URL, whatever its slug becomes.
- **New wonders are appended.** IDs 257 and beyond are available; numbering is
  never reused or reshuffled.
- **A second edition may add material to a page.** It may not change what the
  page is about.
- **If the base must change, the old one runs for a decade.** `ericmourant.xyz`
  would 301 every `/mw` path to the new host, and the colophon would say so. The
  printed codes cannot be changed; only the server behind them can.
- **The site records the edition it belongs to,** in the footer and in a machine
  readable field, so a reader can tell whether the page matches their copy.

## 10. Decisions

1. Who is the named owner of `ericmourant.xyz`, and how is its ten-year renewal
   funded and documented? The base itself is now fixed.
2. Generate the page at both paths (recommended), or run a redirect layer?
3. Is one aggregate counter acceptable, or should the site record nothing at all?
4. Who maintains the mapping and the site after publication?
5. Do codes appear in the digital PDF as well as the print edition?
