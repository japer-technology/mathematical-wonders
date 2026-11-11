# Reference and search exits

**Status:** proposal and URL conventions  
**Prepared:** 11 November 2026  
**Checked:** sample URLs fetched 11 November 2026  
**Related:** [`README.md`](README.md) · [`02-custom-applications.md`](02-custom-applications.md)

## 1. The rule

A reference exit is a promise that a particular page will still say a particular
thing. Most of the web cannot keep that promise. The channels below are ranked by
how well they can.

Three conventions run through the document:

1. **Link the object, not the site.** "OEIS A000045", not "OEIS".
2. **Store the identifier, resolve the URL at build time.** A Wikidata QID, an
   OEIS A-number, a DOI. The page is generated from the identifier, so a title
   change repairs itself on the next build.
3. **Name the claim the page supports.** A link beside a claim that the page does
   not make is a false citation.

## 2. URL patterns

Each pattern below was fetched on 11 November 2026. A 200 means the page resolved;
a 403 from a publisher means the DOI resolved but the publisher refused the
client, which is not a broken link.

| Channel | Pattern | Example | Status |
|:--|:--|:--|:--:|
| Wikipedia | `en.wikipedia.org/wiki/<Title>` | `…/wiki/Bayes%27_theorem` | 200 |
| Wikipedia, frozen | `en.wikipedia.org/wiki/Special:Permalink/<revid>` | `…/Special:Permalink/<id>` | 200 |
| Wikidata | `wikidata.org/wiki/Q<number>` | `…/Q182505` (Bayes’ theorem) | 200 |
| MathWorld | `mathworld.wolfram.com/<Page>.html` | `…/BayesTheorem.html` | 200 |
| OEIS | `oeis.org/A<number>` | `…/A000045` (Fibonacci) | 200 |
| DLMF | `dlmf.nist.gov/<section>` | `…/5.4` (gamma function) | 200 |
| arXiv | `arxiv.org/abs/<id>` | `…/abs/hep-th/9711200` | 200 |
| DOI | `doi.org/<doi>` | `…/10.1093/oso/9780199213122.001.0001` | 403 to a bot; resolves in a browser |
| Google | `google.com/search?q=<query>` | `…/search?q=Heron%27s+formula` | 200, personalised |
| Internet Archive | `archive.org/details/<item>` | — | check the item |

## 3. Stability, ranked

| Rank | Identifier | Why it lasts | Print it? |
|--:|:--|:--|:--|
| 1 | DOI | Registration agencies guarantee resolution; the publisher may change, the DOI does not | Yes |
| 2 | Wikidata QID | A stable key for a concept; labels change, the QID does not | On the page, rarely in print |
| 3 | OEIS A-number | The sequence is the identity; the A-number is the key | Yes |
| 4 | DLMF section | A maintained reference work with stable section numbers | Yes |
| 5 | arXiv ID | Stable, but versioned; prefer the DOI once published | On the page |
| 6 | Wikipedia revision (`Permalink`) | Frozen text, permanently addressable | For a quotation only |
| 7 | Wikipedia article | Title changes and edits; usually still findable | On the page, not in print |
| 8 | MathWorld page | Stable in practice; Wolfram-owned | On the page |
| 9 | YouTube video | Deleted, region-blocked, re-uploaded | Never as the only route |
| 10 | Google search | Personalised, advertised, changes daily | Never in print |

The print rule follows from the table: **print the identifiers in rows 1–4; put
everything else on the hub page.** A book that prints a Google search URL has
printed a moving target.

## 4. Wikipedia and Wikidata

Wikipedia is the right destination for a reader who wants the standard account,
the naming, and the references to follow. It is the wrong destination for a
citation: it changes, and it is a summary.

The pipeline that keeps it honest:

1. The entry stores the **Wikidata QID**, not the article title.
2. The build resolves the QID to the current English sitelink through the
   Wikidata API, and writes the URL into the page.
3. If the article is renamed, the next build follows the rename.
4. If the QID disappears or is merged, the build fails loudly and a human decides.

For a quotation, use a frozen revision:

```
https://en.wikipedia.org/wiki/Special:Permalink/<revision-id>
```

and record the revision ID in the entry’s sources. A quotation from a moving page
is not a quotation.

Two cautions:

- **Language editions differ.** `de.wikipedia.org` and `en.wikipedia.org` are
  different articles with different claims. The book’s language is `en-AU`; link
  the English article unless the entry is about a non-English tradition, where a
  local edition may be better.
- **Wikipedia is not a source for the entry.** The entry’s bibliography remains
  the standard. Wikipedia can be the reader’s next step, never the evidence.

## 5. Google, and when a search is the honest answer

Google is not a destination. It is a question. It belongs on the page only when
the reader’s need is genuinely open — "find a diagram of this", "find a current
example" — and never in print.

| Use | Pattern | Note |
|:--|:--|:--|
| Open query | `google.com/search?q=<encoded>` | Personalised, advertised, changes |
| Site-restricted | `google.com/search?q=site%3Aoeis.org+<terms>` | Narrows the hunt to a source we trust |
| Exact phrase | `google.com/search?q=%22<phrase>%22` | Finds quotations, not concepts |
| Images | `google.com/search?tbm=isch&q=<encoded>` | Only with a caption and an attribution rule |

Rules:

- **Never a primary exit.** If a page deserves the reader’s next minute, name it.
- **Say it is a search.** "Search for a current example" is honest; a bare link
  labelled with a concept is not.
- **Do not build on the result.** A page that depends on what Google returns today
  is a page that will be wrong next year.
- **Google Books and Scholar are different tools.** Scholar is useful for finding
  the paper behind a claim; Books is useful for finding a page number in an old
  edition. Both are finding aids, not citations.

## 6. OEIS, DLMF, MathWorld

**OEIS.** The Online Encyclopedia of Integer Sequences is the best destination in
mathematics for a sequence. The A-number is stable; the entry can store it and the
URL follows. Use it for 014 (Fibonacci), 024 (Catalan), 088 (continued fractions’
convergents), 096 (partitions), and any entry whose object is a list of integers.
The OEIS also plots sequences, which makes it a natural partner for the plate
programme.

**DLMF.** The NIST Digital Library of Mathematical Functions is the reference for
special functions. Section numbers are stable and citable: 5.4 for the gamma
function, 25 for zeta. Use it for 062, 063, 090, 091. It is free, and its terms
permit linking and citation.

**MathWorld.** A precise, Wolfram-owned encyclopedia of definitions. Good for
"what exactly is this object" when the entry’s own prose is shorter than the
definition needs. Linking is fine; quoting needs permission; the page is a
summary, not a source.

## 7. Papers: DOI and arXiv

- **Prefer the DOI.** `https://doi.org/<doi>` is the permanent identifier; the
  publisher’s URL is not.
- **Use arXiv when the work is preprints or the published version is paywalled**,
  and say so: "preprint" is a different epistemic status from "published".
- **Pin the version if it matters.** arXiv versions (`v1`, `v2`) differ. A claim
  that depends on a specific version names it.
- **A DOI may return 403 to a bot and 200 to a browser.** The checker must treat
  publisher blocks as "unverified", not "broken".

## 8. Video and archives

**YouTube.** Useful for a lecture that is better seen than read; unusable as a
permanent reference. Rules: name the speaker and the talk, give a fallback (the
paper, the book), and never make it the primary exit. Subtitles and transcripts
should exist for accessibility; check before relying on one.

**Internet Archive.** Excellent for a scan of an out-of-print edition. Check the
item’s rights statement, cite the item identifier, and prefer a page number over a
timestamp. A scan is evidence of the edition, not of the author’s intent.

## 9. Never print

| Destination | Why not |
|:--|:--|
| A URL shortener | A third party in the path of every reader |
| A search result page | Personalised and temporary |
| A pirate copy of a paper | Obvious, and it dates the book badly |
| A paywalled page with no warning | The reader hits a wall; label it |
| An AI chat transcript as a source | Not a source; not stable; not accountable |
| A page whose claim differs from the entry’s | A false citation, even if the page is good |
| A login-only page | The reader cannot reach it without an account |

## 10. Checker rules

The link checker in CI should distinguish:

| Result | Meaning | Action |
|:--|:--|:--|
| 200 | Reachable | Pass |
| 301/302 to a new URL | Moved | Warn; update the identifier if permanent |
| 403 or 429 | Blocked to bots | Unverified, not broken; spot-check quarterly |
| 404 | Gone | Error; the hub page must be repaired |
| Soft 404 (200 with "not found") | Usually a removed item | Manual review |
| Timeout | Unknown | Retry, then warn |

The checker runs monthly on the 40 most-cited destinations and quarterly on the
rest. A companion site that is not checked is a companion site that is already
decaying.

## 11. Decisions

1. Does the entry store a Wikidata QID for every named concept, or only for the
   primary one?
2. Is a Wikipedia link ever printed, or only shown on the page?
3. Do we label paywalled destinations in print? (Recommendation: yes, with a
   one-word marker.)
4. Who runs the quarterly sweep, and what failure rate triggers a rewrite?
5. Is Google ever acceptable as a secondary exit on the page, given the
   disclosure rule?
