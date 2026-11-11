# Wolfram|Alpha as an exploration layer

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Depends on:** nothing. This can be done with no QR code and no website.  
**Companion document:** [`../qr/README.md`](../qr/README.md)

## 1. What the reader gains

Every entry ends with a demonstration, which is a single worked case. The reader
who wants to know what happens at another number, another angle or another
parameter has to do the algebra, and most will not. Wolfram|Alpha is the nearest
public instrument for that second step: it computes, plots and interprets, in a
browser, without an account, and the query can be carried by a link.

The proposals in this folder are about making that second step **specific**. A
reader who is told "try it in Wolfram|Alpha" learns nothing. A reader who is given
`e^(i pi)+1`, or `triangle sides 3, 4, 5 area`, sees the idea move.

## 2. Three ways to connect, and which one is worth doing

| Model | What it is | Cost | Control | Verdict |
|:--|:--|:--|:--|:--|
| **A. Link out** | An authored query URL to the public Wolfram Alpha site | None | None after publication; the query is fixed in print | Ship this |
| **B. Embed results** | Our page calls the Wolfram Alpha API and displays the result | Licence, attribution area, no caching | Highest, but the page needs a server or a key | Not in the first edition |
| **C. Authored query pack** | One tested query per entry, stored in the entry, used by every format | 20–40 minutes per entry | Full: the query is ours, the computation is theirs | Ship this |

A and C are complements, not alternatives: C is the data, A is the delivery.
B is the only one that needs a commercial agreement. Section 3 of
[`03-api-terms-and-alternatives.md`](03-api-terms-and-alternatives.md) explains
why B is worse than it looks for a book: the licence forbids caching, and a
printed book is a cache.

## 3. What the probes showed

Sixteen queries were run in a signed-out browser on 11 November 2026, using only
the public URL. The point of the exercise was to find out how much can be
generated and how much must be authored. The answer is: almost all of it must be
authored.

| Query, as sent | Understood | What came back |
|:--|:--:|:--|
| `e^(i pi)+1` | yes | Result, alternative forms, series and integral representations, step-by-step (Pro) |
| `sqrt(3)` | yes | Decimal, continued fraction, all second roots |
| `\sqrt{3}` | yes | Same pods: simple TeX survives |
| `a^2+b^2=c^2` | yes | Geometric figure, alternate form, integer solutions, implicit derivatives |
| `sum r^n from n=0 to infinity` | yes | Infinite sum, partial-sum formula |
| `cos(30 deg + 45 deg)` | yes | Exact result, reference triangle, minimal polynomial |
| `triangle sides 3, 4, 5 area` | yes | Area, triangle shape, properties |
| `solve 2x+3y=7, 4x-y=1` | yes | Solution, implicit plot |
| `Fibonacci 20` | yes | Value, number name |
| `Riemann hypothesis` | yes | Statement, formal statement, history, current evidence |
| `area of a circle radius r` | yes | Input interpretation, result, visual |
| `integrate sin(x)^4 dx from 0 to pi/2` (spaces as `+`) | yes | Definite integral, Riemann sums, visual |
| `A=\sqrt{s(s-a)(s-b)(s-c)}` | **no** | "Wolfram Alpha doesn't understand your query" |
| `integrate sin(x)^4 dx from 0 to pi/2` (spaces as `%20`) | **no** | Same failure: the encoding, not the mathematics |
| `PV=nRT with P=101325, V=0.024, T=293` | **no** | Nearest interpretation drops the equation entirely |
| `Heron's formula` with a raw apostrophe | **no** | Same failure; `%27` fixes it |

Four findings follow, and they shape everything else in this folder.

1. **The public URL is a usable delivery mechanism.** No key, no account, no
   server: a link in a book or a page works on a phone in a bookshop.
2. **The encoding is part of the query.** A space must be `+`, not `%20`. An
   apostrophe must be `%27`. A caret should be percent-encoded. A generator must
   build these URLs; nobody should type them.
3. **Canonical LaTeX is not a query language.** Simple TeX survives; a full
   assignment with `\sqrt`, brackets and products does not. There is no reliable
   mechanical translation, which is why the query is a separate authored field.
4. **A named result gives a definition, not an exploration.** `Riemann hypothesis`
   returns a statement and a history; useful as a reference, useless as a
   demonstration. The queries worth printing compute something.

## 4. What a good query does

Five archetypes, each with a real entry from this corpus. One per entry is
enough; two is the maximum before the page becomes a link farm.

| Archetype | Reader’s question | Example entry | Query |
|:--|:--|:--|:--|
| Evaluate a constant | What is it, numerically? | 067 Euler’s identity | `e^(i pi)+1` |
| Substitute numbers | What if the sides were 3, 4, 5? | 037 Heron’s formula | `triangle sides 3, 4, 5 area` |
| Solve a system | What does the rule produce here? | 101 Cramer’s rule | `solve 2x+3y=7, 4x-y=1` |
| Sweep a parameter | What does the family look like? | 010 Infinite geometric series | `sum r^n from n=0 to infinity` |
| Identify an object | What is this thing? | 129 Euler characteristic | `Euler characteristic of a torus` |

The rule behind the table: **the query must do something the entry does not
already do**. Repeating the displayed expression as a query is the commonest way
to waste the space.

## 5. Where it does not fit

| Kind of entry | Example | Why Wolfram Alpha does not help |
|:--|:--|:--|
| A proof or a method | 031 Probabilistic method | There is no computation; the content is an argument |
| A formal statement with no formula | 030 Ramsey’s theorem | Nothing to evaluate; a topic answer only repeats the title |
| A conjecture | 093 Riemann hypothesis | The engine reports evidence, never truth; printing it invites a false reading |
| Formal physics | 256 AdS/CFT correspondence | The notation is outside the engine’s competence |
| History and attribution | Most `the-discovery` sections | Wolfram Alpha has no sources to cite |

Of the 256 entries, 72 carry no formula at all (measured from
`catalogue.json`: 166 `math`, 72 `statement`, 18 `mixed`). The 18 `mixed` entries
have words inside the LaTeX (`\text{...}`), which will never parse. So the
ceiling is 184 entries, and many of those are theorem statements rather than
computations. [`02-coverage-and-limits.md`](02-coverage-and-limits.md) sets out
the audit that replaces guesswork with a count.

## 6. The data model in one page

The query lives in the entry’s front matter, beside the expression it explains.
It does not touch `expression.source`, `expression.latex` or the body prose.

```yaml
explore:
  url: https://ericmourant.xyz/mw/w/067      # canonical short link, used by the QR code
  wolfram:
    query: e^(i pi)+1
    label: Evaluate the identity
    shows: the five constants in one number
    checked: 2026-11-11
    checked_by: editor
    status: verified
    notes:
      - Alpha assumes i is the imaginary unit; the assumption is stated on the page
```

| Field | Used by | Rule |
|:--|:--|:--|
| `url` | QR code, EPUB, HTML, Word, text edition | Must match `/w/<id>` on the frozen domain |
| `query` | The Wolfram Alpha link | Authored, tested, no canonical LaTeX copied in |
| `label` | The printed line beside the code | Four words or fewer; imperative |
| `shows` | The page and the alt text | States what the reader will see |
| `checked` | Validator and report | Date of the last human check |
| `status` | Validator | `draft`, `checked` or `verified` |
| `notes` | The page | Any assumption the reader must accept |

## 7. Effort and sequencing

| Stage | Entries | Estimate | Output |
|:--|--:|--:|:--|
| Pilot | 8 plus one control | 6–8 hours | Query set, page copy, a verdict |
| First wave | 30, the most computational | 15–20 hours | Coverage report and a house style |
| Full programme | 256, in step with the writing | 20–40 minutes each | One query per entry where one exists |

The pilot is specified in [`04-pilot.md`](04-pilot.md). It exists to answer one
question honestly: whether a printed query adds enough to be worth the space and
the maintenance. If five of eight pilot queries fail the acceptance test, the
right answer is to stop.

## 8. Risks

| Risk | Likelihood | Effect | Mitigation |
|:--|:--|:--|:--|
| Wolfram Alpha changes its parser | Medium | A printed query stops working | Prefer plain Mathematica-style syntax, which has been stable for years; re-run the pilot every edition |
| A query is misunderstood | Medium | Reader sees a wrong interpretation | Human check of the interpretation pod, not just an HTTP 200 |
| The query drifts from the entry | Medium | Printed claim and computation disagree | Query stored in the entry; validator regenerates the URL; no second copy in prose |
| Results are Pro-gated | High | Reader sees a teaser | Choose queries whose main result is free; never promise steps |
| Reader expects proof | Medium | Over-claiming | The prose says "compute", never "prove"; the entry keeps its own argument |
| Link rot at the domain level | Low today | Every query dies | This is a QR-track problem: see [`../qr/05-risk-register.md`](../qr/05-risk-register.md) |

## 9. Decisions

1. Link out only, or pursue a commercial licence? (Recommendation: link out.)
2. One query per entry, or one per part, or none? (Recommendation: per entry
   where a real computation exists, decided by the audit.)
3. Does the query appear in the print edition, the digital edition, or both?
   (Recommendation: print and digital; EPUB gets the hyperlink only.)
4. Who signs off `status: verified`? A query that computes the wrong thing is
   worse than no query, and only a mathematician will notice.
5. Do we name Wolfram Alpha in the prose, and how often? (Recommendation: once,
   at the first code, in the front matter of the book, and in the colophon.)

## 10. What this folder does not claim

Wolfram Alpha is a commercial service with its own terms, its own idea of what a
query means and no obligation to keep any of it. Nothing here asserts that the
queries will work in five years, that the results are correct, or that a reader
who runs them has understood the entry. The book has to be true on its own. The
query is a convenience, and it is worth having only if it is a good one.
