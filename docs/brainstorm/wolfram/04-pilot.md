# Pilot: eight entries, one control, one verdict

**Status:** specification; not started  
**Prepared:** 11 November 2026  
**Estimated effort:** 6–8 hours, spread over two days  
**Depends on:** nothing. A pilot can run before any code is printed.

## 1. Purpose

The pilot answers one question with evidence: **does a printed Wolfram|Alpha
query add something a reader would value, at a cost the book can pay?** It is not
a test of whether links work. Links are cheap. It is a test of whether the second
step is worth the page.

Eight entries cover the four tiers of fit; a ninth is a control where the honest
answer is "no query".

## 2. The sample

| # | Entry | Tier | Why it is in the pilot | Query, as measured | Measured outcome |
|--:|:--|:--|:--|:--|:--|
| 1 | 067 Euler’s identity | A | The best case: five constants, one number | `e^(i pi)+1` | Understood; result plus alternative forms |
| 2 | 010 Infinite geometric series | A | A family rather than a value | `sum r^n from n=0 to infinity` | Understood; infinite sum and partial sums |
| 3 | 014 Fibonacci recurrence | A | A sequence, where the engine is strongest | `Fibonacci 20` | Understood; value and number name |
| 4 | 037 Heron’s formula | B | Needs numbers supplied | `triangle sides 3, 4, 5 area` | Understood; area and figure |
| 5 | 101 Cramer’s rule | B | A method, demonstrated on a system | `solve 2x+3y=7, 4x-y=1` | Understood; solution and plot |
| 6 | 041 Angle addition | B | A formula evaluated at an angle | `cos(30 deg + 45 deg)` | Understood; exact value and triangle |
| 7 | 241 Ideal gas law | B/D | The hard case: units and an assigned equation | `PV=nRT with P=…` **failed** | Needs rewriting; tests whether failure is fixable |
| 8 | 093 Riemann hypothesis | C | A conjecture: tests over-claiming | `Riemann hypothesis` | Understood; statement and history, no verdict |
| 9 | 256 AdS/CFT correspondence | D | Control: a query should not be invented | none proposed | Expected to fail or to return nothing useful |

The first six rows were measured on 11 November 2026. Row 7 was measured as a
failure. Rows 8 and 9 are the editorial tests, not technical ones.

## 3. What each pilot entry must produce

For every entry in the sample:

1. an `explore` block in front matter, complete to the schema in
   [`01-query-art.md`](01-query-art.md) §5;
2. one sentence of prose, written to the rules in §8 of that document;
3. a printed label of four words or fewer;
4. one line for the companion page, describing what the reader will see;
5. a note of any assumption the engine makes, or an explicit "none".

For the failed and control entries, the deliverable is a written reason, not a
query. A pilot that refuses to invent a link is a successful pilot.

## 4. Acceptance criteria

A query passes only if all seven hold.

| # | Criterion | How to judge |
|--:|:--|:--|
| 1 | Understood | The page does not report a parse failure |
| 2 | Correctly interpreted | The "Input interpretation" matches the entry’s quantity |
| 3 | Useful without paying | The first pod is a number, a plot or a statement, not a prompt to upgrade |
| 4 | Fast enough | The page resolves in about ten seconds on a phone |
| 5 | Specific | The query does something the display formula does not |
| 6 | Reproachable | A second editor can reproduce it a week later from the record |
| 7 | Honest | The prose says "compute", never "prove" |

Criteria 1, 4 and 6 are mechanical. 2, 3, 5 and 7 need a reader with judgement.
That split is the reason the pilot exists: it tells us how much of the work can
be automated before we commit to 256 of them.

## 5. The rewriting test

Row 7 is the pilot’s real question. The obvious query fails, even though the
engine knows the law. Three rewrites are to be tried, in this order, and the
outcome recorded verbatim:

```
solve PV=nRT for n where P=101325 Pa, V=0.024 m^3, T=293 K
PV=nRT, P=101325 Pa, V=0.024 m^3, T=293 K
ideal gas law with pressure 101.325 kPa, volume 24 L, temperature 293 K
```

If one of them returns a number with the right units, the lesson is that queries
need units and an explicit unknown, and that lesson applies to the physics parts
of the book (XIII, XIV, XV, XVI). If none works, the physics entries get no
queries, and the pilot has saved a great deal of wasted authoring.

## 6. Deliverables

| Item | Where it goes | Notes |
|:--|:--|:--|
| Front-matter blocks for eight entries | The entries themselves, if approved | Not before the author’s decision |
| Query results table | A new `pilot-results.md` in this folder | Date, outcome, screenshot description |
| Page mock | `docs/brainstorm/qr/` companion page, one entry only | A static HTML file is enough |
| Printed proof | `make proof` output for 067 and 037 | The codes need to be seen in the real page design |
| Decision memo | Two pages, in this folder | Scale, narrow, or stop |

The pilot does not change any entry until the author approves the front-matter
design. Everything before that lives in this folder and in `build/`.

## 7. Sequence

| Step | Time | Output |
|:--|--:|:--|
| Draft the eight blocks and the prose lines | 2 h | YAML and sentences |
| Test every query, record interpretation and first pod | 1.5 h | Results table |
| Run the rewriting test on 241 | 45 min | Verbatim outcomes |
| Build a one-entry page mock with the query block | 2 h | HTML, no framework |
| Print proofs for 067 and 037 with a placeholder code | 45 min | PDF |
| Review against the seven criteria | 1 h | Pass or fail per entry |
| Write the memo | 1 h | Recommendation |

## 8. Stop conditions

Stop, and recommend against the feature, if any of these is true:

- fewer than five of eight entries pass all seven criteria;
- the 241 rewrites all fail, and no physics entry can be made to work;
- the design review finds that a code and a query line spoil the entry’s page;
- the second editor cannot reproduce three of the passing queries;
- the author judges that a reader would rather have another paragraph.

Stopping is a legitimate outcome. A printed query that does not compute something
worth seeing is worse than a page with nothing on it.

## 9. What success looks like

- Six or more entries pass, including at least one from a part with no
  computation in its title (Geometry, Physics).
- The prose lines read as sentences, not as instructions.
- One entry (093) demonstrates that the honest answer is a reference link with a
  caveat, and the caveat fits in the printed space.
- The proof shows a code and a label that a designer would sign off.
- The results table is reproducible by someone else from the record alone.

## 10. Open questions the pilot should settle

1. Does the printed label name the computation or say "Try it"?
2. Is one query enough, or do the best entries want two?
3. Does the query line belong at the end of the entry, under the expression, or
   on a part-opening page?
4. Does the digital PDF need the code as well as the link?
5. Would a reader rather scan once for the whole book than once per entry?
