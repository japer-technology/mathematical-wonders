# Print engineering

**Status:** working specification  
**Prepared:** 11 November 2026  
**Measured:** module counts, box widths, Typst placement and decode test,
11 November 2026  
**Related:** [`README.md`](README.md) · [`01-link-architecture.md`](01-link-architecture.md)

## 1. The variables

A printed code is legible when a camera can resolve individual modules. Seven
things decide that:

| Variable | Effect | Our control |
|:--|:--|:--|
| Module pitch | The single most important number | Code version and printed width |
| Quiet zone | Four modules of clear paper on every side | Layout, not the generator |
| Contrast | Dark modules on light paper, no tint | Ink and stock |
| Ink spread | Closes the gaps between modules | Stock, ink, module size |
| Stock | Coated paper reflects light into the lens | Paper choice |
| Light | A bookshop, a bedside lamp, a train | Nothing |
| Distance | How far the phone is held | Code size |

## 2. The numbers

Version, module count and physical size are locked together. ISO/IEC 18004 fixes
the module counts; the printed width is ours to choose; the pitch is the quotient.

| Version | Modules | Min box at 0.40 mm | Bytes at level Q | Bytes at level H |
|--:|--:|--:|--:|--:|
| 2 | 25 | 13.2 mm | 20 | 14 |
| 3 | 29 | 14.8 mm | 32 | 24 |
| 4 | 33 | 16.4 mm | 46 | 34 |
| 5 | 37 | 18.0 mm | 60 | 44 |
| 6 | 41 | 19.6 mm | 74 | 58 |
| 7 | 45 | 21.2 mm | 86 | 64 |
| 8 | 49 | 22.8 mm | 108 | 84 |

"Min box" includes the four-module quiet zone on each side, so it is
`(modules + 8) × 0.40 mm`.

Pitch for the two versions the book is likely to use:

| Box width | Version 3 (29 modules) | Version 5 (37 modules) | Version 7 (45 modules) |
|--:|--:|--:|--:|
| 14.8 mm | 0.40 mm | — | — |
| 16.4 mm | 0.44 mm | — | — |
| 18.0 mm | 0.49 mm | 0.40 mm | — |
| 20.0 mm | 0.54 mm | 0.44 mm | — |
| 21.2 mm | 0.57 mm | 0.47 mm | 0.40 mm |
| 22.0 mm | 0.59 mm | 0.49 mm | 0.42 mm |
| 24.0 mm | 0.65 mm | 0.53 mm | 0.45 mm |
| 26.0 mm | 0.70 mm | 0.58 mm | 0.49 mm |

The 0.40 mm floor is a working minimum, not a standard. It is the figure the
print industry converges on for coated stock and a modern phone; cheaper paper,
smaller modules and older cameras all argue for more.

The book’s own URL sits exactly at version 3’s capacity: 32 characters against the
32 bytes a version 3 code holds at level Q. There is no headroom. One extra
character — a trailing slash, a query string, a four-digit ID — moves every code in
the book to version 4 and a 16.4 mm box. That is a design constraint, not a
rounding detail.

**Scanning distance.** The common rule of thumb is 1 cm of code width per 10 cm of
reading distance. A 20 mm code is comfortable at about 20 cm, which is how a book
is held. A 14.8 mm code wants the phone closer, or a steadier hand.

## 3. Fitting it on the page

`book.yaml` fixes the print profile: 156 × 234 mm trim, margins of 22 mm inside,
18 mm outside, 20 mm top and 22 mm bottom. The text block is therefore about
116 × 192 mm.

```
            156 mm
┌───────────────────────────────────────┐
│ 20 mm top margin                      │
│   ┌───────────────────────────────┐   │
│22 │                               │18 │
│mm │      text block, 116 mm       │mm │
│   │                               │   │
│   │   …                           │   │
│   │   ┌──────┐                    │   │
│   │   │ code │ 20 mm              │   │
│   │   └──────┘                    │   │
│   └───────────────────────────────┘   │
│ 22 mm bottom margin                   │
└───────────────────────────────────────┘
```

Three placements were considered.

| Placement | Fits? | Verdict |
|:--|:--|:--|
| In the outside margin | The margin is 18 mm; a 29-module code needs 14.8 mm, leaving no space for its label | Only at a reduced size; reject |
| In the gutter margin | 22 mm is wide enough, but the page curves into the spine | Reject: the worst place to scan |
| Foot of the entry, inside the text block | 20–22 mm is comfortable; costs about 1.5 lines of height | **Recommend** |

The code should sit at the outer edge of the text block, on the entry’s final
page, with a short label above it and the URL below. It should never be wrapped
by text, never be placed beside a paragraph’s last line, and never share a page
with a full-page figure.

## 4. Ink, paper and contrast

- **Black on white only.** No tint, no brand colour, no white-on-black reversal.
  Inverted codes fail more often than they should, and a tinted panel costs
  contrast for nothing.
- **Matte stock.** Coated paper throws a specular highlight into the lens at
  exactly the angle a reader holds a book.
- **No overprinting.** Never place a code over an illustration, a texture or a
  photograph. The quiet zone must be clear paper, not clear-ish.
- **Square modules.** Do not round them, do not add a logo, do not stylise the
  finder patterns. Every aesthetic modification is paid for in scan failures.
- **Ink spread.** Uncoated book paper absorbs ink and widens each module. This is
  another reason to keep the pitch above 0.40 mm rather than at it.

## 5. Error correction

| Level | Recovery | Use |
|:--|--:|:--|
| L | ~7% | Never |
| M | ~15% | Only if the code must be very small and the stock is good |
| Q | ~25% | **Default** |
| H | ~30% | Codes below 18 mm, or any code on cheap paper |

Higher correction costs modules, and modules cost millimetres. The trade is
usually worth it: a version 4 code at level H (16.4 mm box) is more robust than a
version 3 code at level Q (14.8 mm box) at a cost of 1.6 mm.

## 6. Test protocol

A code that scans on a monitor proves nothing. The protocol, to be run on the
printed proof and again on the first printed copy:

| Factor | Values |
|:--|:--|
| Devices | At least six: three iPhone generations, three Android, including one older or cheaper phone |
| Light | Daylight, a dim room with a warm lamp, and a bright shop with mixed light |
| Distance | 15 cm, 25 cm, 35 cm |
| Page state | Flat on a table; open in the hand, with the page curving |
| Repetitions | Three attempts per combination; record the first-attempt success |
| Target | 95% first-attempt success across all combinations |
| Timing | Test 24 hours after printing, when the ink has set |

Record the results in a table in this folder, with the device, the distance and
the outcome. If a combination fails, the fix is nearly always size, contrast or
stock — in that order — not a new generator.

## 7. Failure modes

| Symptom | Likely cause | Fix |
|:--|:--|:--|
| Scans on screen, not on paper | Pitch too small, or ink spread | Increase the box; raise the version’s correction level |
| Scans only in good light | Contrast too low, or gloss | Matte stock; black on white; larger modules |
| Works flat, fails held | Page curvature | Move the code further from the gutter, closer to the outer edge |
| Phone cannot focus | Code too small for the minimum focus distance | 20 mm or more |
| Works in one app, not another | Damaged quiet zone, or a logo in the middle | Clear the quiet zone; remove decoration |
| Works on day one, fails later | Print abrasion or a fold | Avoid placing a code near a fold or on a cover |

## 8. Accessibility and honesty

- **Every code carries alt text** describing the destination, for the HTML and
  EPUB editions. In print, the alt text has no reader, so the **printed short
  URL** does that work.
- **The URL is always printed beside the code**, at 8 pt, in the same type as the
  rest of the furniture. A reader without a camera, a reader with a screen reader,
  and a reader of a library copy all need it.
- **The code is never the only route** to a correction, an erratum or an
  explanation.
- **The code is never an advertisement.** No "scan for a free chapter", no
  tracking pixel, no email capture.
- **A code that does not scan is a printing fault,** not a reader error. The
  colophon should say where to write if one fails.

## 9. Reproduction

The whole chain was tested with these pieces. `segno` takes the URL and the error
level; the SVG carries a four-module quiet zone by default.

```python
import segno

qr = segno.make("https://ericmourant.xyz/mw/w/067", error="q", boost_error=False)
qr.save("build/explore/qr/067.svg", kind="svg", border=4,
        dark="#000000", light="#ffffff", xmldecl=False)
```

```typst
#set page(width: 156mm, height: 234mm,
          margin: (inside: 22mm, outside: 18mm, top: 20mm, bottom: 22mm))
#set text(font: "Libertinus Serif", size: 10pt, lang: "en")

// 32-character URL: version 3, 29 modules + 8 quiet-zone modules
// = 37 × 0.40 mm = 14.8 mm minimum; 20 mm gives 0.54 mm per module
#image("build/explore/qr/067.svg", width: 20mm)
```

Measured on 11 November 2026 with Typst 0.15.1: a version 3 code at 26 mm and a
version 4 code at 16.4 mm both rendered correctly, and `zxing-cpp` recovered
`https://ericmourant.xyz/mw/w/067` from a 300 dpi PNG of the page. The 16.4 mm code
was at exactly 0.40 mm per module and still decoded, from a clean digital render.
Paper is the harder test.

## 10. Production notes

- **Vector, not raster.** The generator emits SVG; Typst embeds it as vector. If a
  raster is unavoidable, 300 dpi at final size is the floor, and 600 dpi is safer
  for a 14 mm code.
- **Black-and-white interior.** No colour separation is needed, and no bleed:
  codes sit well inside the trim.
- **Keep codes out of the gutter**, at least 10 mm from the trim edge, and away
  from any fold.
- **One code per page.** Two codes on a page compete for attention and confuse
  the reader about which is which.
- **Print the URL under the code,** even when the code works. It is the fallback,
  and it is also the only version a screen reader can read.

## 11. Open questions

1. Is 0.40 mm the right floor for this paper stock, or should the book use
   0.45 mm and a 22 mm box?
2. Does the code belong on the entry’s last page or its first? The last page ends
   the reading; the first page interrupts it.
3. Should the label name the destination ("Online: the full proof") or the
   action ("Scan to try it")?
4. How does the code sit with the existing small-caps furniture? It needs a
   designed caption style, not a caption invented per entry.
