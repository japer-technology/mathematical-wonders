# QR codes in print

**Status:** proposal for author decision  
**Prepared:** 11 November 2026  
**Measured:** code sizes, module pitch and decode tests, 11 November 2026  
**Companion documents:** [`01-link-architecture.md`](01-link-architecture.md) ·
[`02-print-engineering.md`](02-print-engineering.md) ·
[`03-production-pipeline.md`](03-production-pipeline.md) ·
[`04-entry-resource-pages.md`](04-entry-resource-pages.md) ·
[`05-risk-register.md`](05-risk-register.md)

## 1. The constraint

A printed page cannot carry a hyperlink. The nearest thing is a two-dimensional
code that a phone camera reads, and it has a budget: a fixed number of bytes, a
fixed number of millimetres, and no ability to be edited after the ink dries.
Everything in this folder follows from those three limits.

The opportunity is equally plain. The book will be read on paper, in a chair,
away from a keyboard — the exact situation where a reader is most likely to
wonder "what happens if I change that number?" and least able to find out.

## 2. What a code can carry

| Payload | Sensible? | Why |
|:--|:--|:--|
| A URL on a domain we control | **Yes** | Short, permanent, one hop to anything |
| A Wolfram Alpha query URL | No | Long, third-party, and it changes when the query does |
| The entry’s text | No | A page already holds it |
| A vCard or an email address | No | Not what the book is for |
| A payment or login token | No | Printed secrets cannot be revoked |

The single rule: **the code carries a pointer we own, and nothing else.**
Everything else — the query, the interactive, the sources — sits behind it and
can change without a reprint.

### Why a QR code and not a linear barcode

"Barcode" covers both families, and the choice is not cosmetic.

| | Linear (EAN-13, Code 128) | QR (ISO/IEC 18004) |
|:--|:--|:--|
| Data direction | One axis; the other is only height | Two axes |
| Practical payload | A handful of digits, or tens of characters | Hundreds of bytes; thousands of alphanumeric characters |
| The book’s 32-character URL | A long, low-density strip that must be printed wide | A 29-module square, 14.8 mm at 0.40 mm per module |
| Damage tolerance | Poor: one bad bar breaks the read | Four recovery levels, up to about 30% |
| Scanning angle | Needs to be roughly square-on | Works at an angle, in any rotation |
| Phone support | Rarely scanned by phone cameras | Read by the iOS Camera and by most Android camera apps |

A linear symbol wide enough to hold a URL would consume a line of the text block
and fail on the first scuff. QR is the format the phones already read, and it has
a mature, free generator in Python (`segno`). Data Matrix is the other serious
two-dimensional option; it is excellent for small industrial marks and less well
served by consumer scanning apps, which is why it is not proposed here.

## 3. The architecture decision

```
QR (print)  →  https://ericmourant.xyz/mw/w/067  ─┐
                                        ├─  the same generated page
                /mw/wonders/067-eulers-identity ─┘   (canonical URL)
```

Five reasons the code does not point at Wolfram Alpha, or at any other third
party:

1. **The code is permanent; the destination is not.** A query URL, a publisher’s
   page or a vendor shortener can change or expire. Our own page can be
   regenerated on the next build, under the same ID.
2. **The short URL is short.** `https://ericmourant.xyz/mw/w/067` is 32 characters
   and produces a 29-module code; a Wolfram Alpha query URL of 55 characters
   produces 37 modules and needs 3.2 mm more paper at the same pitch.
3. **One code, many outputs.** The same code can open the query, the interactive,
   the sources and the errata. Encoding the query directly gives one of those.
4. **The page can be corrected.** A printed claim cannot be retracted; a page can.
5. **The measurement is ours.** Scan counts, referrers and broken targets are
   visible to us rather than to a vendor.

The cost is a dependency: the domain must exist and be funded for the life of the
edition. That is the largest single risk in the programme, and it is why
[`05-risk-register.md`](05-risk-register.md) puts domain funding before every
other decision.

## 4. The size arithmetic, measured

A QR code’s physical size is not a free parameter. Its modules must be large
enough for a camera to resolve them, and its quiet zone must be four modules wide
on every side (ISO/IEC 18004). The table below was generated with `segno` 1.6.6 on
11 November 2026.

| URL | Length | Version at level Q | Modules | Version at level H | Modules |
|:--|--:|--:|--:|--:|--:|
| `https://ericmourant.xyz/mw/w/067` | 32 | 3 | 29 | 4 | 33 |
| `https://ericmourant.xyz/mw/wonders/067-eulers-identity` | 54 | 5 | 37 | 6 | 41 |
| A Wolfram Alpha query URL (`e^(i pi)+1`) | 55 | 5 | 37 | 6 | 41 |
| A two-letter host, for comparison | 18 | 2 | 25 | 3 | 29 |
| A long corporate host, for comparison | 45 | 4 | 33 | 6 | 41 |

At the working minimum of 0.40 mm per module, including the quiet zone, the
printed box must be:

| Version | Modules | Box at level Q | Box at level H | Bytes it can hold at Q |
|--:|--:|--:|--:|--:|
| 2 | 25 | 13.2 mm | 14.8 mm | 20 |
| 3 | 29 | 14.8 mm | 16.4 mm | 32 |
| 4 | 33 | 16.4 mm | 18.0 mm | 46 |
| 5 | 37 | 18.0 mm | 19.6 mm | 60 |
| 6 | 41 | 19.6 mm | 21.2 mm | 74 |
| 7 | 45 | 21.2 mm | 22.8 mm | 86 |
| 8 | 49 | 22.8 mm | 24.4 mm | 108 |

Two conclusions follow.

- **A 32-character URL is comfortable.** At level Q it needs 14.8 mm; at the
  stronger level H it needs 16.4 mm. Both fit a 20 mm design without strain.
- **A 55-character query URL is not much worse, but it is worse.** At level H it
  needs 19.6 mm, which is the whole budget for a code at the foot of a page.

All 256 canonical entry URLs generate version 3 at level Q: one version for the
whole book, which is exactly what a consistent page design wants. They sit exactly
at version 3’s capacity of 32 bytes, so one added character — a query string, a
four-digit ID, a longer path — would push all 256 to version 4 and 16.4 mm. That
is the argument for freezing the base and keeping the path bare.

## 5. What this means for the page

`book.yaml` sets a 156 × 234 mm trim with 22 mm inside, 18 mm outside, 20 mm top
and 22 mm bottom margins. That leaves a text block of about 116 × 192 mm.

A 20 mm code therefore cannot live in the outside margin — the margin is 18 mm —
unless the code shrinks below the working minimum. It belongs **in the text
block**, at the foot of the entry’s final page, aligned to the outer edge, with
its label and short URL. At 22 mm it costs about one and a half lines of text
height and no width from the measure. Section 3 of
[`02-print-engineering.md`](02-print-engineering.md) works through the geometry;
[`../print-form.md`](../print-form.md) consolidates every change to the page and
prices it.

## 6. Summary recommendation

| Parameter | Choice | Reason |
|:--|:--|:--|
| Destination | `/mw/w/<id>` on `ericmourant.xyz` | Short, permanent, generated from the catalogue |
| Readable URL | `/wonders/<id>-<slug>` | Humans and search engines get a name; the code gets an ID |
| Delivery | The page is generated at both paths | No redirect to maintain; one request per scan |
| Error correction | Level Q by default; H below 18 mm | 25% recovery at a size the page can afford |
| Box | 20–22 mm including a four-module quiet zone | 0.54–0.59 mm per module for a 29-module code |
| Colour | Black on white, no tint, no reverse | Contrast is the cheapest reliability win |
| Beside the code | The short URL, set at 8 pt | Readers without a camera lose nothing |
| Formats | Print PDF, digital PDF, posters | EPUB and HTML get real hyperlinks; text gets the URL |
| Coverage | Per entry, decided by the pilot | 256 codes is a design decision, not a default |
| Codes | Static, generated at build time | No vendor, no subscription, no expiry |

## 7. Feasibility, measured

The pipeline is already proven at each step, on this machine:

- **Generation.** 256 codes at level Q took 1.01 s in total, 3.9 ms each, using
  `segno` 1.6.6 (pure Python, BSD licence).
- **Placement.** Typst 0.15.1 placed a version 3 code at 26 mm and a version 4
  code at 16.4 mm inside the real 156 × 234 mm page, with the 22/18 mm margins
  and Libertinus Serif at 10 pt. Both rendered correctly from SVG.
- **Decoding.** A 300 dpi PNG of that page was read by `zxing-cpp`, which
  recovered `https://ericmourant.xyz/mw/w/067` from both codes, including the
  16.4 mm one at 0.40 mm per module.

The reproduction is a dozen lines of Typst and two of Python; it is in
[`02-print-engineering.md`](02-print-engineering.md) §9.

## 8. What the codes must never do

- Carry information the entry needs.
- Point at a URL we do not control.
- Change destination for a different wonder after printing.
- Be the only route to a correction or an erratum.
- Appear without a printed short URL.
- Appear in a colour, on a tint, or over an image.

## 9. Decisions

1. **Domain.** Which one, and who funds it for ten years? (Nothing else can be
   printed until this is settled.)
2. **Coverage.** Per entry, per part, or one at the front? (Recommendation: pilot
   per entry on three exemplars, then decide.)
3. **Placement.** Foot of the entry’s last page, or a dedicated band? (Print
   engineering favours the foot; the design review decides.)
4. **Digital PDF.** Code as well as hyperlink, for readers who print the PDF?
   (Recommendation: yes.)
5. **Who answers a broken code?** A single contact address, stated in the
   colophon and on the site.
