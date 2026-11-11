# The query is not the LaTeX

**Status:** proposal and working method  
**Prepared:** 11 November 2026  
**Probes run:** 11 November 2026, signed-out browser, public site only  
**Related:** [`README.md`](README.md) · [`02-coverage-and-limits.md`](02-coverage-and-limits.md)

## 1. The delivery URL

Wolfram Alpha’s public input URL takes one parameter:

```
https://www.wolframalpha.com/input?i=<query>
```

No account, no key, no server. The reader taps, the browser opens, the result is
computed. That is the whole delivery mechanism, and it is the reason this idea
costs nothing to publish.

The encoding is not incidental. Each row below was tested; the failures are as
informative as the successes.

| Input detail | Correct form | Evidence |
|:--|:--|:--|
| Space | `+` | The same integral with `%20` failed; with `+` it returned the result |
| Apostrophe | `%27` | `Heron's formula` with a raw apostrophe failed; `Heron%27s+formula` returned the result |
| Caret | `%5E` | All probes encoded it; an unencoded caret can break a link in HTML or Markdown |
| Parentheses, brackets | Percent-encoded | `%28` `%29` `%5B` `%5D`; all measured probes used this |
| Plus sign in mathematics | `%2B` | Otherwise a `+` is read as a space |
| Hash | Never send raw | It begins a fragment and truncates the query |
| Ampersand | `%26` | Otherwise it starts a new parameter |
| Non-ASCII | Percent-encoded UTF-8 | `π` becomes `%CF%80`; prefer ASCII names in queries |

The generator function is three lines, and no human should type the result:

```python
from urllib.parse import quote_plus

def alpha_url(query: str) -> str:
    return "https://www.wolframalpha.com/input?i=" + quote_plus(query, safe="")
```

`quote_plus` does the right thing for every row above: spaces become `+`,
apostrophes become `%27`, carets `%5E`, and `+` in the mathematics becomes `%2B`.

**Length matters** because the same string may also be printed as a QR code. The
book’s entry URL is 32 characters and needs a 14.8 mm code at 0.40 mm per module.
A Wolfram Alpha query URL of 55 characters needs 18.0 mm; a 100-character one
needs 26 mm. Keeping the query under about 80 characters leaves the print options
open. See [`../qr/02-print-engineering.md`](../qr/02-print-engineering.md).

## 2. Why the canonical expression cannot be the query

The entry already holds a display formula in `expression.latex`, and it is
tempting to point the link at it. The probes say no.

| Sent to Wolfram Alpha | Result | What it shows |
|:--|:--|:--|
| `A=\sqrt{s(s-a)(s-b)(s-c)}` | Not understood | A full TeX assignment with products and brackets fails |
| `\sqrt{3}` | Understood | Simple TeX on its own survives |
| `a^2+b^2=c^2` | Understood | Plain infix notation works |
| `e^(i pi)+1` | Understood | Mathematica-style syntax works |
| `1 + r + r^{2} + \cdot \cdot \cdot = 1/(1-r)` with a convergence clause | Not tested; expected to fail | Braces, `\cdot` and a condition clause are not input syntax |
| `\bigl(P(0)\wedge\forall n\,…\bigr)\Rightarrow\forall n\,P(n)` | Not tested; expected to fail | Formal logic with quantifiers is not what the engine is for |

Three separate problems, and only the first is about TeX:

1. **TeX dialect.** The engine accepts some TeX and rejects some, with no
   published grammar. "Simple works, complex fails" is not a rule you can build
   a generator on.
2. **Prose inside mathematics.** Eighteen entries carry `\text{...}` inside the
   formula (`\text{for every}`, `\text{under suitable conditions}`). No
   translation to a query exists for these; they are statements, not expressions.
3. **Free symbols.** `A=\pi r^2` has no values. Wolfram Alpha will plot a surface
   or rearrange it, which is not what the entry is about. The interesting query
   supplies numbers.

The rule that follows is the one already in `AGENTS.md` §2: the canonical
expression stays exactly where it is, unchanged. The query is a second, authored
string, stored beside it and attributed to a human who checked it.

## 3. Five archetypes

| Archetype | Question the reader has | Query shape | Entry example |
|:--|:--|:--|:--|
| Evaluate a constant | What is it, numerically? | The expression with numbers | 067 `e^(i pi)+1` |
| Substitute numbers | What does the formula give here? | Named object plus values | 037 `triangle sides 3, 4, 5 area` |
| Solve a system | What does the rule pick out? | Equations, comma-separated | 101 `solve 2x+3y=7, 4x-y=1` |
| Sweep a parameter | What does the family look like? | Sum, product or plot with a free variable | 010 `sum r^n from n=0 to infinity` |
| Identify an object | What is this thing? | Name of the object | 129 `Euler characteristic of a torus` |

Two rules for choosing among them:

- **Prefer a computation to a name.** A named-result query returns a definition,
  which the entry already gives, better.
- **Prefer a picture when the entry is geometric.** The engine draws triangles,
  curves and surfaces; those pods are the ones a reader photographs.

## 4. Worked examples

Measured rows were run on 11 November 2026. Proposed rows are candidates for the
pilot and carry no claim yet.

| Entry | What the entry claims | Query | Status | What the reader sees |
|:--|:--|:--|:--|:--|
| 067 Euler’s identity | Five constants in one relation | `e^(i pi)+1` | Measured: understood | Result, alternative forms, series and integral representations |
| 037 Heron’s formula | Area from three sides | `triangle sides 3, 4, 5 area` | Measured: understood | Area 6, triangle shape, properties |
| 037 Heron’s formula | The same, as the canonical formula | `A=\sqrt{s(s-a)(s-b)(s-c)}` | Measured: **failed** | Error page |
| 101 Cramer’s rule | Determinants solve the system | `solve 2x+3y=7, 4x-y=1` | Measured: understood | Solution, implicit plot |
| 010 Infinite geometric series | The sum converges for `\|r\|<1` | `sum r^n from n=0 to infinity` | Measured: understood | Infinite sum, partial-sum formula |
| 041 Angle addition | The formula at a specific angle | `cos(30 deg + 45 deg)` | Measured: understood | Exact value, reference triangle, minimal polynomial |
| 014 Fibonacci recurrence | The sequence from the recurrence | `Fibonacci 20` | Measured: understood | Value, number name |
| 093 Riemann hypothesis | A conjecture about zeros | `Riemann hypothesis` | Measured: understood, topic only | Statement, history, evidence. **Not** a verdict |
| 241 Ideal gas law | `PV=nRT` relates four quantities | `PV=nRT with P=101325, V=0.024, T=293` | Measured: **failed** | Nearest interpretation drops the equation |
| 241 Ideal gas law | The same intention, explicit | `solve PV=nRT for n where P=101325 Pa, V=0.024 m^3, T=293 K` | Proposed | To be tested in the pilot |
| 129 Euler characteristic | `V-E+F=2` for a sphere | `Euler characteristic of a torus` | Proposed | To be tested |
| 052 Fundamental theorem of calculus | Differentiation and integration invert | `integrate f'(x)` | Proposed | To be tested |

The 241 row is the useful warning. The engine knows the ideal gas law; it does not
know what "with" means in a URL. A query that fails is usually an English problem,
not a mathematical one, and the fix is to rewrite it the way the engine reads:
`solve <equation> for <variable> where <assignments with units>`.

## 5. The front-matter block

```yaml
explore:
  url: https://ericmourant.xyz/mw/w/067
  wolfram:
    query: e^(i pi)+1
    label: Evaluate the identity
    shows: the five constants resolved to one number
    checked: 2026-11-11
    checked_by: editor
    status: verified
    notes:
      - Alpha states its assumption that i is the imaginary unit
```

| Field | Type | Rule |
|:--|:--|:--|
| `query` | string | Authored. Not derived from `expression.latex` |
| `label` | string | Four words or fewer; imperative; no mathematics |
| `shows` | string | One clause, used as the alt text and the page sentence |
| `checked` | date | Last human check, in ISO form |
| `checked_by` | string | `editor`, a name, or `unchecked` |
| `status` | enum | `draft` → `checked` (URL opens and parses) → `verified` (human judged the interpretation) |
| `notes` | list | Assumptions the reader must accept; shown, not hidden |

Why front matter rather than a table in a build file: the query belongs to the
entry. It travels with the entry when the entry moves, it is validated with the
entry, and it dies with the entry if the entry is withdrawn. A central table of
256 queries would become a second source of truth within a month.

## 6. Verification, and what cannot be verified

Three levels, and only two of them are automatable.

| Level | Question | How | Automatable |
|:--|:--|:--|:--|
| Mechanical | Does the URL open and parse? | Headless browser, or the API with an AppID | Yes |
| Interpretive | Does the interpretation match the entry? | Read the "Input interpretation" pod | No, but it can be queued for a human |
| Editorial | Does the result teach the entry’s point? | Judgement | No |

A plain HTTP request cannot do the mechanical check. Measured on 11 November
2026: fetching `https://www.wolframalpha.com/input?i=sqrt%283%29` with `curl`
returns a 50 KB JavaScript shell containing no result pods and no numeric answer,
because the page computes client-side. The two workable routes are:

1. **A headless browser** (what the probes used). Slow, fragile, no key, and good
   enough for a monthly sweep of 256 links.
2. **The Short Answers API** with an AppID, one call per entry:

```
https://api.wolframalpha.com/v1/result?appid=APPID&i=e%5E%28i+pi%29%2B1
```

The API returns plain text, so a harness can assert that the response is not an
error, record it, and store the result. Wolfram’s API landing page advertises free
access for up to 2,000 non-commercial calls per month; 256 queries fit comfortably
inside one sweep. The allowance and the terms were read on 11 November 2026 and
should be re-checked at sign-up — see
[`03-api-terms-and-alternatives.md`](03-api-terms-and-alternatives.md).

A proposed harness, in the shape the repository already uses for validation:

```
make check-explore          # every query, browser-held, no AppID
make check-explore API=1    # every query through /v1/result, needs WOLFRAM_APPID
```

It writes `build/reports/explore.json` with one row per entry: id, query,
HTTP status, whether the page reported a parse failure, the API’s short answer
when available, and the date. The report is derived and belongs in `build/`, not
in the repository.

**The harness cannot tell you whether the query is good.** It can tell you that
Wolfram Alpha understood something. Whether that something is the entry’s point is
an editorial judgement, and it is the reason `status: verified` needs a person.

## 7. Failure modes

| Symptom | Cause | Fix |
|:--|:--|:--|
| "doesn't understand your query" | Encoding, or units, or English phrasing | Rebuild the URL with `quote_plus`; rewrite as `solve … for … where …` |
| The answer is about a different quantity | Ambiguous symbols (`n` counting, `N` newtons) | Spell the quantity out; add units |
| The plot is empty | Complex values, or a branch cut | Restrict the domain; use `real` or `abs` |
| Answer in radians when the entry means degrees | Default units | Write `deg` explicitly, as the 041 probe does |
| "Assuming …" changes the meaning | The engine picked a reading | Accept it and print the assumption in `notes`, or disambiguate the query |
| The same query gives a different page next year | The service changes | Re-run the pilot each edition; keep `checked` dates visible in the report |
| The result needs Pro to be useful | Steps are gated | Choose a query whose main pod is free; never promise steps in print |

## 8. How to write the line of prose

The query needs a sentence around it, and the sentence must not over-claim.

| Avoid | Prefer |
|:--|:--|
| "Wolfram Alpha proves that …" | "Wolfram Alpha computes …" |
| "Verify this result online" | "Try the same expression with other values" |
| "See the full solution" | "See the value to fifty digits" (only if it does) |
| "Explore the mathematics" | Name the object: "plot the family for each r" |

Three rules:

1. **Say what appears**, not what it means. The meaning is the entry’s job.
2. **Name the assumption** if the engine makes one. A reader who does not know
   that `i` was assumed imaginary has learned something false about the tool.
3. **Credit the tool once.** "Wolfram Alpha" in the colophon, and in the front
   matter where the codes are explained; not on every page.

## 9. Reproducing the probes

Any editor can repeat the measurements in this document in about two minutes.

1. Open `https://www.wolframalpha.com/input?i=` plus the encoded query in a
   browser with no Wolfram account signed in.
2. Wait for the page to finish computing.
3. Record: whether the page says it does not understand the query, the "Input
   interpretation" text, and the first three pod titles.
4. If the page has an "Assuming …" prompt, record what was assumed.

A query is `checked` when step 3 succeeds. It is `verified` when the
interpretation matches what the entry says and the first pod shows something a
reader would recognise as the entry’s point.

## 10. Open questions

1. Should the printed label name the computation ("Area from 3, 4, 5") or instruct
   the reader ("Try it")? The second is shorter and survives translation; the
   first tells the reader why they would scan.
2. Does the digital PDF need the code at all, or only a hyperlink? A reader on a
   phone can tap; a reader who printed the PDF cannot.
3. Should `notes` be printed, or only shown on the companion page? An assumption
   the reader never sees is a hidden cost.
4. What happens to a query when the entry’s mathematics is revised? The query is
   part of the entry, so the revision must carry it; the validator can flag a
   `checked` date older than the entry’s last edit.
