# Production pipeline

**Status:** design proposal; no code written  
**Prepared:** 11 November 2026  
**Measured:** 256 codes in 1.01 s (3.9 ms each), Typst placement, decode round-trip  
**Related:** [`02-print-engineering.md`](02-print-engineering.md) ·
[`04-entry-resource-pages.md`](04-entry-resource-pages.md) ·
[`../../07-maintenance.md`](../../07-maintenance.md)

## 1. One block, every format

The repository’s rule is one manuscript in, every format out. A QR code must obey
it. The URL is stored once, in the entry, and every output is generated from it.

| Output | What it gets | Why |
|:--|:--|:--|
| Print PDF | Code image, label, short URL, alt text in the source | The only truly offline reader |
| Digital PDF | Code image and a clickable URL | Readers may print it; readers on screen can tap |
| EPUB | Hyperlink only | Scanning a screen with a phone is awkward; tapping is natural |
| HTML | Hyperlink only, with the URL visible | The page is already the destination |
| Word | Hyperlink | Editors read Word; nobody prints it |
| Plain text | The URL as text | Accessible, searchable, printable |
| Posters | Code image, larger, plus the URL | Posters are the most physical output of all |
| Catalogue JSON | `url` field per entry | One machine index for the site and the report |

The alternative — a code image committed per entry — would put 256 binary files
in `content/`, duplicate the URL in two places and drift the first time a slug
changed. It is excluded by `AGENTS.md` §7 as well as by sense.

## 2. The front-matter block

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
      - Alpha assumes i is the imaginary unit
```

| Key | Required | Used by |
|:--|:--|:--|
| `url` | yes, once the scheme is frozen | Every format, the report, the site |
| `wolfram.query` | no | Link, label, page |
| `wolfram.shows` | with a query | Alt text, page sentence |
| `wolfram.status` | with a query | Validator |
| `wolfram.notes` | optional | Page and print, if space allows |

The block is optional during the rollout. The validator warns when an entry has
no `explore` block and errors only when a block is present and malformed. That
way the corpus can gain blocks at whatever pace the writing programme allows,
and a missing block never blocks a release.

## 3. Where it is rendered

The build already has the right seam. `assemble()` in
`tools/wonders/build.py` writes `build/machine/book.md`, and for each entry it
calls `display_block(entry)` at line 246 before appending the body. The proof
builder (`proof_source()`, line 538) repeats the pattern at line 559.

```
assemble()                       proof_source()
   ├── display_block(entry)         ├── display_block(entry)
   ├── entry.body                   ├── entry.body
   └── ← explore_block(entry)       └── ← explore_block(entry)
```

A single `explore_block(entry, fmt)` function, returning Markdown, keeps the URL
in one place and lets each format differ by one table row:

| `fmt` | Returns |
|:--|:--|
| `print`, `digital` | An image reference to the generated SVG, a label line, and the URL as text |
| `epub`, `html`, `word` | A link whose text is the label, plus the URL as text for the EPUB |
| `text` | `Try it: https://ericmourant.xyz/mw/w/067` |
| `poster` | Larger image and the URL, laid out by `design/poster.typ` |

Two details matter:

1. **The image path is generated, not authored.** `build/explore/qr/<id>.svg` is
   derived, regenerated every build, and never committed.
2. **The alt text is the URL plus the label.** `add_equation_alt()` already
   establishes the pattern for equations; the same discipline applies here.

## 4. The generator

A new module, `tools/wonders/explore.py`, with four responsibilities:

| Function | Input | Output |
|:--|:--|:--|
| `alpha_url(query)` | A query string | An encoded Wolfram Alpha URL |
| `entry_url(entry, base)` | Entry and the frozen base | `https://ericmourant.xyz/mw/w/<id>` |
| `render_qr(url, path)` | URL and output path | An SVG at level Q, four-module quiet zone |
| `write_report(book)` | The catalogue | `build/reports/explore.json` |

```python
qr = segno.make(url, error="q", boost_error=False)
qr.save(path, kind="svg", border=4, dark="#000000", light="#ffffff", xmldecl=False)
```

`boost_error=False` matters: without it, `segno` will silently raise the
correction level when there is room, which makes the printed version depend on the
length of the URL. The version must be a function of the data, not of the encoder’s
mood.

Determinism: fixed version selection, fixed mask policy (segno’s default), no
metadata, no timestamp in the SVG. The same entry must produce a byte-identical
file on every machine. If it does not, a code can change between a proof and a
print run — which is exactly the failure the whole design exists to prevent.

| Measured | Value |
|:--|:--|
| Codes generated | 256 |
| Total time | 1.01 s |
| Per code | 3.9 ms |
| Version for `https://ericmourant.xyz/mw/w/NNN` | 3 for all 256 |
| Library | `segno` 1.6.6, pure Python, BSD licence |

## 5. Validation rules

Seven rules, in the style of the existing checks in
`tools/wonders/validate.py`. Each has a name, so a failure message can say which
rule broke.

| Rule | Checks | Severity |
|:--|:--|:--|
| `explore.url.host` | The URL uses the allow-listed domain | Error |
| `explore.url.id` | The path `/w/<id>` matches the entry’s own ID | Error |
| `explore.wolfram.encoding` | No raw space, `#`, `&`, `%20`, or LaTeX brace in a query | Error |
| `explore.wolfram.status` | `verified` requires `checked` and `checked_by` | Error |
| `explore.qr.pitch` | Box ÷ (modules + 8) ≥ 0.40 mm in the print profile | Error |
| `explore.qr.decode` | The generated SVG decodes back to `url` | Error, in CI |
| `explore.alt` | `shows` is present, and the HTML/EPUB carry alt text | Warn, then error |

The pitch rule is the one that catches a design change. If someone shrinks the
code from 22 mm to 15 mm, the code still works on a screen and quietly fails on
paper; the validator should refuse it.

## 6. Tests

| Test | Type | What it proves |
|:--|:--|:--|
| `test_alpha_url_encoding` | unit | Space, apostrophe, plus, ampersand, hash, brackets and Unicode all encode correctly |
| `test_entry_url` | unit | The path is `/w/<id>`, never the slug |
| `test_qr_deterministic` | golden | The same input produces byte-identical SVG |
| `test_qr_roundtrip` | integration | All 256 codes decode back to their URLs |
| `test_pitch` | unit | Every generated code clears 0.40 mm at the print box |
| `test_text_edition` | integration | The plain-text output contains the URL and no image markup |
| `test_wrong_id_fails` | negative | A mismatched `/w/<id>` is rejected |

The round-trip test uses `zxing-cpp` on the rendered SVG at a known dpi. It was
used for the pilot probe and decoded both a 26 mm and a 16.4 mm code from a 300 dpi
page render, so the test is known to work with real output rather than with a
hand-made fixture. Confirm the decoder’s licence before adding it; it is a test
dependency only.

## 7. Targets

| Target | Does | Time |
|:--|:--|--:|
| `make explore` | Regenerate every SVG and `build/reports/explore.json` | ~1 s |
| `make qr-check` | Generate, decode, check pitch, print a table | ~5 s |
| `make proof ID=067` | Already exists; gains the block | unchanged |
| `make validate` | Gains the seven rules | +0.2 s |

The build already regenerates derived artefacts; adding one second to a build that
takes minutes is not a budget problem. The constraint is that the generation must
never depend on the network — no font downloads, no remote images, no API calls.

## 8. Rollout

| Stage | Coverage | Validator behaviour | Print |
|:--|:--|:--|:--|
| 0. Schema only | 0 entries | Nothing | No |
| 1. Three exemplars | 001, 067, 256 | Warn on absence | Proof only |
| 2. Pilot | 8 entries | Warn on absence | Proof, then a sample print |
| 3. First wave | 30 entries | Warn | Print if the pilot passed |
| 4. Full corpus | 256 | Error when a block is malformed | Print |

Nothing is printed until the domain is frozen and the pilot’s scan test passes.
A code that appears in a printed book before its destination exists is a promise
the book cannot keep.

## 9. What not to do

- **Do not hand-draw or hand-place a code per entry.** One generator, one style.
- **Do not commit binary codes into `content/`.** They are derived, and
  `AGENTS.md` §7 forbids inline art in an entry.
- **Do not repeat the URL in the body prose.** One field, one source.
- **Do not generate the Wolfram query from the LaTeX.** It fails; see
  [`../wolfram/01-query-art.md`](../wolfram/01-query-art.md).
- **Do not let the encoder choose the version.** Pin it, or pin the error level
  with `boost_error=False`.
- **Do not change a code’s destination after print.** The ID is the contract.
- **Do not put a code on a page that has no room for its quiet zone.** White space
  is part of the code.

## 10. Open questions

1. Should `explore` live at the top level of the front matter, or under a
   contained key such as `links`? The flat form is simpler; the namespaced form is
   easier to extend.
2. Does the digital PDF need the QR image at all, or is a link enough?
3. Who regenerates the codes when the domain changes — a build, or a migration
   script with a report?
4. Should the report record the decoded string (proving the round trip) or only a
   hash of it? The decoded string is not Wolfram content, so it is safe to store.
