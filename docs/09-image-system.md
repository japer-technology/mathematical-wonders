# The image system

What an image may be in this book, how many there are, and what each page size
can carry. Every figure quoted here was measured by composing the real templates
and reading back the typeset heights — see `tools/wonders/fit.py`.

## 1. An image is one of two things

1. **A rendering of the entry's own mathematical object** — the curve, the set,
   the phase portrait, the construction, plotted from the entry's own expression.
2. **A mark that claims nothing** — derived from the entry's number, for entries
   whose mathematics has nothing honest to draw.

There is no third kind. No artist's impressions of a theorem, no painted Euler,
no decorative portrait of Bayes. A picture is the most careless object one can add
to a manuscript that labels the epistemic status of every sentence.

## 2. The ladder

Capacity grows with area, not with width, so the number of images at each size
falls as the square of the size.

| Tier | Width | Carries | Used for |
|:--|--:|:--|:--|
| mark | 14 mm | a silhouette; ≤ 7 curves | identity, thumbnails, index pages |
| thumb | 25 mm | a family of curves, one crossing marked | A5 and small trims |
| vignette | 40 mm | form and a shaded region, no labels | **Royal and A4 — the working size** |
| plate | 80 mm | object, two annotations, 6 pt labels | A4 at best, A3 |
| page plate | 116 mm | a full argument, four annotations | A3, art editions |
| art plate | 210 mm | everything printable | coffee-table and folio editions |
| hero | 300 mm | type inside the image | exhibition editions, cover |

## 3. The fill order (decisions of 24 November 2026)

A page fills in this order, and stops when the next item does not fit:

1. head — discipline, part, date
2. formula
3. title
4. connection
5. summary
6. symbols
7. declared connections
8. **caption**
9. image

Three consequences, each chosen deliberately:

- **Symbols and connections outrank the image.** The apparatus wins; the image
  takes what is left. At Royal that is 40 mm, not 116 mm.
- **A caption is mandatory.** It is placed before the image, so an image that
  cannot afford its caption is not placed at all.
- **Claims and people never appear on a page.** They are web apparatus. They are
  measured — the numbers are in `build/fit/fit.csv` — but no print plan uses them.

The order lives in `PRINT_ORDER` in `tools/wonders/fit.py` and is a flag:
`--order` re-plans every wonder and re-measures, rather than re-estimating.

**The page obeys the plan.** `plate()` in `design/edition.typ` takes the plan for
that wonder and that trim from `build/fit/fit.json` (carried in the projection),
and renders exactly those items at the measured size. Without the file it falls
back to the old tier ladder, so a build never depends on having run the
measurement. A mark is placed at its planned width with the height following the
drawing's own shape — a mark whose ink is 2:1 is set 2:1, not letterboxed in a
square with the caption floating below it.

## 4. The legibility floor

A tier is not a free choice. Each mark declares the smallest width at which it
still reads, in `design/plates.yaml`, and the planner never places an image below
it:

```yaml
marks:
  "070": {family: rendering, min_mm: 14, form: reduced, status: drawn}
  "084": {family: schema, min_mm: 40, form: full, status: drawn}
```

The floor is a property of the drawing, not of the page. A mark made of one shape
survives at 14 mm; a mark made of a grid of cells does not, and no stroke weight
recovers it. Entries not yet drawn take the declared default of 25 mm, which is
conservative and is labelled as such in the data.

The consequence is visible at A5: 126 of 256 wonders carry an image, against 232
before the floor existed. The page has 16.5 mm spare, and a 25 mm mark will not
fit in it. That spare room is the true cost of the rule, and the reason to draw
more marks at 14 mm rather than to lower the floor.

## 5. What the page carries, measured

Of 256 wonders, at the trims that matter:

| Trim | Height | Carried | Image held | Room left |
|:--|--:|:--|:--|--:|
| A6, two up | 63.1 mm | identity, connections | none | 1.4 mm |
| A5 | 187.8 mm | 8 | 25 mm (126), none (130) | 16.5 mm |
| Royal 156 × 234 | 210.6 mm | all nine | 40 mm (231), none (25) | 8.3 mm |
| A4 | 265.4 mm | all nine | 40 mm (245), none (11) | 11.9 mm |
| A3 | 375.4 mm | all nine | 116 mm (69), 80 mm (74), 40 mm (100) | 20.5 mm |

Every plan fits. The only item that ever fails at Royal is the image, for 24
entries whose prose and apparatus fill the page.

## 6. Pocket trims are indexes

A6, mass-market, A-format and B6 give a wonder 63–79 mm of height at 7.2–8.8 pt.
Against a 7.5 pt floor for prose, that is not a reading edition and should not be
described as one: it carries the name, the formula and the connections, and stops.
If an index is wanted, this is it.

## 7. What the drawing must satisfy

Because 40 mm is the working size at Royal, the brief is set by the vignette, not
by the plate:

- It must be legible as a silhouette at 40 mm and at 14 mm.
- It may carry one relation — a tangent, an asymptote, a region — and no labels.
- It must survive reduction to one ink without losing its subject.
- It must be identifiable in isolation: a reader who knows the mathematics should
  guess the wonder from the drawing.

Uniqueness is not the test. Two hundred and fifty-six random marks would all be
unique. Specificity is the test.

A drawing must also be there. A `<rect>` with a zero or negative side is valid
XML that every renderer drops without a word, so a family that walks a path and
hands its corners over in the wrong order yields a plate that is blank in every
format at once and no stage complains. Entry 014 shipped that way: five
degenerate rectangles, an empty 40 mm frame. `box()` in `plate_all.py` now
normalises the corners, and `tests/test_plates.py` fails on any rectangle with a
side of zero or less, on any plate whose contents are empty, and on any part
missing either emblem variant.

### Families, and what a family is allowed to be

Two hundred and ten of the marks were not drawn one at a time. They are drawn by
**family**: a parametric shape whose constants come from the wonder's own object —
an `n`, a coefficient, a range, a pair of curves. `tools/wonders/plate_all.py`
holds the families and a spec row per wonder.

A family may be used only when the shape it draws *is* the object. A parabola
with its roots is the quadratic formula; a lattice path under its diagonal is
Catalan's count; the cardioid and bulb are the Mandelbrot boundary. Where nothing
concrete exists, the entry takes a **seal**: a square frame carrying the digits of
its number, captioned "it claims nothing about the theorem". Twenty-six entries
take a seal, and say so.

Two family-level rules were learned by looking at the whole sheet rather than at
one drawing:

- **A seal must not be a ring of dots.** The first version was, and it was
  indistinguishable from a clock — twenty-five marks collapsed into one. Seals
  now take a square frame.
- **Two uses of one family must differ in form, not only in count.** A circle
  with six dots and a circle with nine dots are the same mark at 14 mm. Clock
  marks now carry chords, so a subgroup, an orbit and a quotient cannot be
  confused.

## 8. Reproducing the numbers

```bash
python tools/wonders/plate_all.py       # all 256 marks, manifest, captions
python tools/wonders/fit.py             # measure every wonder at every trim
python tools/wonders/fit_extract.py     # compact extract for the viewer
python tools/wonders/fit_view.py        # build/fit/view.html
```

Outputs: `build/fit/fit.csv` (one row per wonder per size), `build/fit/fit.json`,
`build/fit/all.html` (every mark at 40 mm), and `build/fit/view.html`, which shows
every wonder at every size and what it carries.

## 9. The part emblems

Each part opens with a wreath: its own sixteen marks on a ring, drawn at the size
they are printed inside it. `tools/wonders/emblems.py` composes them from
`design/plates/` and writes `design/emblems/part-<numeral>.svg`; the opener picks
the file up through the projection, and prints it at 52 % of the text width.

Each emblem is written twice. The second file, `part-<numeral>-small.svg`, takes
the stroke weight a mark would carry printed at 5.5 mm and a heavier ring: at
thumbnail size — the application's contents list, where the wreath is 112 px
wide — the printed hairlines would otherwise vanish into the background. The
geometry is identical in both; only the weight of the line differs, exactly as
the `-small` plate masters differ from the 40 mm ones.

Nothing is added to an emblem that is not in the part. The hairline ring is a
compositional device — the line the marks sit on — not a claim, and it is the
only element that is not one of the sixteen.

## 10. Open work

- **256 of 256 marks are drawn**, in 46 bespoke drawings and 30 parametric
  families. Seventy-three hold at 14 mm, the rest at 25 or 40.
- Every mark carries an authored caption; a mark without one is never placed.
- **Weak and duplicate shapes remain.** Four marks are flagged `status: weak`,
  and several families repeat across entries that deserve their own drawing —
  the curve marks especially. The set is complete before it is good.
- The part emblem exists as a printed drawing and a screen variant; it is not
  proofed as print art.
- No image has been proofed on paper. The 0.30 mm stroke is an arithmetic fact,
  not a press result.
