// Poster system for individual wonders.
//
// One layout, two registers: "paper" for print (ink on cream, economical to
// print) and "nocturne" for screen artwork (luminous marks on deep ink). Every
// poster is generated from the canonical catalogue, so no poster can drift from
// the book.
//
// The t-shirt colourways are transparent-ground chest prints: "tshirt" draws
// black ink for light fabric, "tshirt-white" white ink for dark fabric. The
// composition is the same; only the ink (and the plate's ink) changes, so a
// screen printer needs one colour, plus the code's white underplate.
//
// Version: 1.5.0 — measured equation fit (paper) and wrap-at-measure shirt parts
// with a height budget; see design/DESIGN.md.

#import "qr.typ": qr-code

#let sizes = (
  A4: (width: 210mm, height: 297mm),
  A3: (width: 297mm, height: 420mm),
  A2: (width: 420mm, height: 594mm),
  square: (width: 1080pt, height: 1080pt),
  // Chest prints: 280 mm is about the widest a standard adult tee takes.
  tshirt: (width: 280mm, height: 280mm),
  tshirt-white: (width: 280mm, height: 280mm),
)

#let themes = (
  paper: (
    paper: rgb("#f7f3ea"),
    ink: rgb("#171512"),
    accent: rgb("#7c1f24"),
    muted: rgb("#6d665d"),
    hair: rgb("#d3cabb"),
    ghost: rgb("#e8e0d0"),
  ),
  nocturne: (
    paper: rgb("#101317"),
    ink: rgb("#f0ece2"),
    accent: rgb("#d8ab57"),
    muted: rgb("#8b948f"),
    hair: rgb("#2b3238"),
    ghost: rgb("#1b2127"),
  ),
  tshirt: (
    paper: none,
    ink: rgb("#171512"),
    accent: rgb("#171512"),
    muted: rgb("#6d665d"),
    hair: rgb("#171512"),
  ),
  tshirt-white: (
    paper: none,
    ink: rgb("#f0ece2"),
    accent: rgb("#f0ece2"),
    muted: rgb("#b0a995"),
    hair: rgb("#f0ece2"),
  ),
)

// The expression is the subject of the poster, so it takes the largest type on
// the page and the middle of the composition.  `pad` tightens its breathing
// space; `ruled: false` drops the hairlines where they would be decoration
// (fabric art), leaving the mathematics bare.
//
// The maths is fitted to the sheet, not shrunk by a global guess: when the
// formula's natural one-line width exceeds the content width, it is scaled
// down to one line spanning the full width — but never below 55 % of the base
// size, below which a multi-line display at full size reads better than a
// single line of small type.  A formula that already fits at full size is
// scaled UP to fill the width, capped at 1.8 x the base.  A formula that
// cannot fit one line above the floor keeps the base size and wraps, as
// before.
#let display-block(data, t, k, pad: 9mm, ruled: true, cw: none) = {
  if (data.kind == "math" or data.kind == "mixed") and data.math != "" {
    block(
      width: 100%,
      inset: (y: pad * k),
      stroke: if ruled {
        (top: 0.5pt + t.hair, bottom: 0.5pt + t.hair)
      } else {
        none
      },
      above: 0pt,
      below: 0pt,
    )[
      #set align(center)
      #set text(size: 46pt * k * data.at("eq_scale", default: 1), fill: t.ink)
      #context {
        let m = eval("$" + data.math + "$", mode: "markup")
        if cw != none {
          let nat = measure(width: 10000pt, m).width
          // Lay the maths out AT the fitted size: a scale() transform would
          // wrap it at the full size inside the box first, and only then
          // shrink the wrapped block — two lines at 87 % instead of one.
          // The 3 % reserve keeps the fitted line decisively under the
          // measure: at exactly the measure, sub-point rounding wraps again.
          let fit = cw / nat * 0.97
          if fit >= 0.55 {
            let sf = calc.min(fit, 1.8)
            text(46pt * k * data.at("eq_scale", default: 1) * sf, align(center, m))
          } else {
            // The formula cannot fit one line above the floor, so it wraps.
            // When the build pre-split it at top-level operators, pack the
            // pieces into measured lines and stack them with a real gap: the
            // engine's own wrap inside one equation spaces its rows by the
            // maths' internal row gap, which at 92 pt lets them touch.
            // A formula with no top-level operators keeps the engine's wrap.
            if data.math_chunks.len() > 1 {
              let base = 46pt * k * data.at("eq_scale", default: 1)
              let gap = 0.12 * base
              let space = 0.15 * base
              let strs = data.math_chunks.map(c => c.trim())
              let widths = strs.map(s => measure(width: 10000pt, eval("$" + s + "$", mode: "markup")).width)
              let lines = ((),)
              let cur = 0pt
              for pair in strs.zip(widths) {
                let (s, pw) = pair
                let add = if lines.last().len() > 0 { pw + space } else { pw }
                if lines.last().len() > 0 and cur + add > cw {
                  lines.push((s,))
                  cur = pw
                } else {
                  lines.last().push(s)
                  cur += add
                }
              }
              // Each packed line is evaluated as ONE maths expression — a
              // sequence of separately evaluated pieces joins into block
              // equations that the engine stacks of its own accord, which
              // is exactly the uncontrolled wrapping this branch exists to
              // replace.
              let stack = (f) => lines.map(l => {
                let joined = eval("$" + l.join(" ") + "$", mode: "markup")
                let jw = measure(width: 10000pt, joined).width
                let sf = calc.min(1.0, cw / jw * 0.97) * f
                text(base * sf, align(center, joined))
              }).join(v(gap * f))
              // The stack must not push the column taller than the engine's
              // own wrap would have: cap it at the wrapped equation's
              // height, so the summary and footer below keep their places.
              let stack-h = measure(width: cw, stack(1.0)).height
              let wrapped-h = measure(width: cw, m).height
              let f = calc.min(1.0, wrapped-h / stack-h)
              stack(f)
            } else {
              align(center, m)
            }
          }
        } else {
          align(center, m)
        }
      }
    ]
  } else {
    block(
      width: 100%,
      inset: (y: pad * k),
      stroke: if ruled {
        (top: 0.5pt + t.hair, bottom: 0.5pt + t.hair)
      } else {
        none
      },
      above: 0pt,
      below: 0pt,
    )[
      #set text(size: 19pt * k, style: "italic", fill: t.ink)
      #data.display
    ]
  }
}

// The t-shirt: a chest or back print, pure art.  Every part — the plate, the
// name, the mathematics, the hidden connection — is set to one width, the
// plate's.  No numeral, no labels, no rules, no code, no accent colour: one
// ink on a transparent ground, the shirt itself as the paper.  The block
// always fills the square with 4 mm of padding, the spaces between the parts
// taking up whatever the contents leave.  The white variant draws the
// identical composition in light ink (with the plate's drawing inverted), for
// dark fabric.
// A part of the shirt, set to the measure: measured at its natural one-line
// width at `size`, then re-laid-out at the fitted size so its ink spans the
// plate's width — a short name set larger, a long formula smaller — and
// nothing can run off the image.  (A scale() transform would wrap the part
// at its full size inside the box first and only then shrink it — two lines
// where one was measured.  Laying out at the fitted size is the real thing.)
// A part whose one-line size would fall below 40 % of `size` wraps at the
// measure instead, re-laid-out so the wrapped block fits `h-budget`.  The
// canvas is fixed, so the cap is a hard budget, not a preference.
#let tee-part(w, cap, size: 46pt, h-budget: none, chunks: (), body) = context {
  let m = align(center, body)
  let natural = text(size, m)
  let mw = measure(width: 10000pt, natural).width
  let mh = measure(width: 10000pt, natural).height
  let w-fit = w / mw * 0.97
  if w-fit >= 0.4 {
    let sf = calc.min(w-fit, cap)
    if h-budget != none {
      sf = calc.min(sf, h-budget / mh)
    }
    text(size * sf, m)
  } else if chunks.len() > 1 {
    // Pre-split maths: pack the chunks into measured lines at the plate's
    // width, each line laid out at its own fitted size, and stack the lines
    // with a real gap.  The height budget is met by one common factor over
    // every line's size — text() cannot re-scale content that already has an
    // absolute size, so the factor multiplies the sizes and the gap before
    // the lines are laid out.
    let gap = 0.6 * size
    let space = 0.15 * size
    let strs = chunks.map(c => c.trim())
    let widths = strs.map(s => measure(width: 10000pt, eval("$" + s + "$", mode: "markup")).width)
    let lines = ((),)
    let cur = 0pt
    for pair in strs.zip(widths) {
      let (s, pw) = pair
      let add = if lines.last().len() > 0 { pw + space } else { pw }
      if lines.last().len() > 0 and cur + add > w {
        lines.push((s,))
        cur = pw
      } else {
        lines.last().push(s)
        cur += add
      }
    }
    // The gaps stay at their full size while the budget factor scales the
    // lines: a shrunken gap is exactly what let the rows interleave before.
    let gaps-h = (lines.len() - 1) * gap
    let stack = (f) => lines.map(l => {
      let joined = eval("$" + l.join(" ") + "$", mode: "markup")
      let jw = measure(width: 10000pt, joined).width
      let sf = calc.min(1.0, w / jw * 0.97) * f
      text(size * sf, align(center, joined))
    }).join(v(gap))
    let stack-h = measure(width: w, stack(1.0)).height
    let lines-h = stack-h - gaps-h
    let f = if h-budget != none {
      calc.min(1.0, (h-budget - gaps-h) / lines-h)
    } else {
      1.0
    }
    stack(f)
  } else {
    // One line would be unreadably small: wrap at the measure, at a size that
    // fits the height budget.
    let wrap-h = measure(width: w, natural).height
    let sf = if h-budget != none { calc.min(1.0, h-budget / wrap-h) } else { 1.0 }
    text(size * sf, box(width: w, m))
  }
}

#let tee(data, dims, variant, t) = {
  let k = dims.width / 210mm
  let plate-src = if variant == "tshirt-white" {
    "/build/posters/plates-light/"
  } else {
    "/design/plates/"
  }

  let plate-w = 210mm
  let plate-h = 130mm
  let pad = 4mm
  let content-w = dims.width - 2 * pad
  let content-h = dims.height - 2 * pad

  set page(width: dims.width, height: dims.height, margin: 0pt, fill: none)
  set text(font: "Libertinus Serif", size: 10.5pt * k, fill: t.ink, lang: "en")
  set par(justify: false, leading: 0.6em)

  // The bottom inset carries an extra 3 mm of reserve: the last part sits
  // flush against the content edge when the spacers absorb slack, and its
  // ink overhangs its measured box by about a millimetre — without the
  // reserve that overhang lands inside the shirt's outer pad.
  block(width: 100%, height: 100%, inset: (left: pad, right: pad, top: pad, bottom: pad + 3mm))[
    #align(center)[
      // Every plate fits the same 210 x 130 mm field, whichever its drawn
      // aspect: a landscape plate fills the width, a square one the height,
      // so no wonder's mark can crowd the rest of the shirt off the image.
      #image(plate-src + data.id + ".svg", width: plate-w, height: plate-h,
             fit: "contain")

      #v(4mm)
      #v(1fr)

      #block(width: plate-w)[
        #tee-part(plate-w, 2.2, size: 34pt, h-budget: 34mm)[
          #text(weight: "regular", tracking: -0.015em)[#data.title]
        ]
      ]

      #v(4mm)
      #v(1fr)

      // The mathematics is set to the same measure: a short formula is set
      // larger to fill the width, a long one smaller to stay inside it, so
      // nothing can ever run off the image.  The height budget (84 mm: what
      // the plate, title and connection leave of the canvas) caps nested
      // fractions before they crowd the shirt off its own print.
      #block(width: plate-w)[
        #if (data.kind == "math" or data.kind == "mixed") and data.math != "" [
          #tee-part(plate-w, 2.2, size: 46pt * k * data.at("eq_scale", default: 1), h-budget: 64mm, chunks: data.math_chunks)[
            #set text(fill: t.ink)
            #eval("$" + data.math + "$", mode: "markup")
          ]
        ] else [
          #tee-part(plate-w, 1.6, size: 26pt, h-budget: 30mm)[
            #text(style: "italic")[#data.display]
          ]
        ]
      ]

      #v(4mm)
      #v(1fr)

      #if data.connection != "" [
        #block(width: plate-w)[
          #tee-part(plate-w, 2.0, size: 13pt * k, h-budget: 24mm)[
            #set text(style: "italic")
            #for part in data.connectionParts [
              #if part.at("m", default: "") != "" [
                #eval("$" + part.m + "$", mode: "markup")
              ] else [
                #part.t
              ]
            ]
          ]
        ]
      ]
    ]
  ]
}

#let poster(data, size: "A4", variant: "paper") = {
  // Fixed, not the compile time: deterministic PDFs, and the date comes from
  // book.yaml through the poster data.
  set document(date: datetime(year: int(data.year), month: 1, day: 1))
  let dims = sizes.at(size)
  let t = themes.at(variant)
  let k = dims.width / 210mm

  if variant.starts-with("tshirt") {
    return tee(data, dims, variant, t)
  }

  // The mark grows with the sheet, but sub-linearly: a code scaled straight by
  // k reached 87 mm on the 380 mm square poster, a quarter of the page. The
  // square root keeps it legible at A4 (34 mm, 16 % of the width) and from a
  // metre away on A2 (48 mm) without letting it take over the composition.
  let qr-size = calc.min(34mm * calc.sqrt(k), 60mm)
  let qr-plate = qr-size + 8mm
  let pad = 17mm * k

  // The plate: the wonder's mark, laid over the ghost numeral at the top right.
  // On the nocturne register the same drawing is used with its ink inverted, so
  // a line drawing does not vanish into the dark paper.
  let plate-src = if variant == "nocturne" {
    "/build/posters/plates-light/"
  } else {
    "/design/plates/"
  }

  // The plate grows with the sheet on the same sub-linear rule as the code: at a
  // straight k the square poster's plate ran into the formula.
  let plate-size = 36mm * calc.sqrt(k)
  let plate-dy = 22mm * calc.sqrt(k)
  let plate-dx = 6mm * calc.sqrt(k)

  set page(width: dims.width, height: dims.height, margin: 0pt, fill: t.paper)
  set text(font: "Libertinus Serif", size: 10.5pt * k, fill: t.ink, lang: "en")
  set par(justify: false, leading: 0.58em)

  let content-w = dims.width - 2 * pad

  block(width: 100%, height: 100%, inset: pad)[
    // Ghost numeral: identity without shouting, and clear of the title.
    #place(
      top + right,
      dx: 3mm * k,
      dy: 1mm * k,
      text(
        size: 58mm * k,
        weight: "bold",
        tracking: -0.04em,
        fill: t.ghost,
        stroke: 0.4pt + t.ghost,
      )[#data.id],
    )

    // The plate sits over the numeral, below the part label, so the number
    // reads as the field the mark is drawn on rather than as a second element
    // competing with it.
    #place(
      top + right,
      dx: plate-dx,
      dy: plate-dy,
      image(plate-src + data.id + ".svg", width: plate-size),
    )

    #grid(
      columns: (1fr, auto),
      align: (left, right),
      text(size: 6.8pt * k, tracking: 0.28em, fill: t.muted)[
        #upper(data.book)
      ],
      text(size: 6.8pt * k, tracking: 0.24em, fill: t.accent)[
        #upper[part #data.part]
      ],
    )

    #v(16mm * k)

    #block(width: 76%)[
      #text(size: 26pt * k, weight: "regular", tracking: -0.015em)[#data.title]
      #v(4mm * k)
      #line(length: 22mm * k, stroke: 1.1pt + t.accent)
    ]

    #v(1fr)

    #display-block(data, t, k, cw: content-w)

    #v(9mm * k)

    #block(width: 88%)[
      #text(size: 11pt * k, fill: t.ink)[
        #for part in data.summaryParts [
          #if part.at("m", default: "") != "" [
            #eval("$" + part.m + "$", mode: "markup")
          ] else [
            #part.t
          ]
        ]
      ]
    ]

    // Symbols.  A poster is a reference card as well as a statement, so every
    // symbol the entry defines is glossed here; the type shrinks as the list
    // grows so a fourteen-symbol entry still fits.
    #if data.symbols.len() > 0 [
      #v(7mm * k)
      #let count = data.symbols.len()
      #let size = if count >= 11 { 5.3 } else if count >= 8 { 5.8 } else { 6.4 }
      #text(size: 6.2pt * k, tracking: 0.2em, fill: t.muted)[SYMBOLS]
      #v(1.8mm * k)
      #grid(
        columns: (1fr, 1fr),
        column-gutter: 7mm * k,
        row-gutter: 1.6mm * k,
        ..data.symbols.map(item => [
          #text(size: size * 1pt * k)[
            #if item.at("m", default: "") != "" [
              #eval("$" + item.m + "$", mode: "markup")
            ] else [
              #text(weight: "bold")[#item.s]
            ]
            #h(0.45em)
            #text(fill: t.muted)[#item.d]
          ]
        ])
      )
    ]

    // Connections.  Named, not numbered alone, so the poster can be read
    // without the book beside it.
    #if data.connections.len() > 0 [
      #v(6mm * k)
      #text(size: 6.2pt * k, tracking: 0.2em, fill: t.muted)[CONNECTS TO]
      #v(1.8mm * k)
      #block(width: 92%)[
        #text(size: 7.4pt * k)[
          #{
            let parts = data.connections.map(link => [
              #link.id#h(0.35em)#link.title
            ])
            for (i, part) in parts.enumerate() {
              if i > 0 { [ · ] }
              part
            }
          }
        ]
      ]
    ]

    #v(1fr)

    // The foot: the hidden connection on the left, the code in the outer
    // corner. A grid rather than an overlay, so a dense poster pushes the code
    // down instead of printing type through it.
    #grid(
      columns: (1fr, auto),
      column-gutter: 8mm * k,
      align: (left + bottom, right + bottom),
      {
        if data.connection != "" [
          #block(
            inset: (left: 4mm * k, top: 1mm * k, bottom: 1mm * k),
            stroke: (left: 1.1pt + t.accent),
          )[
            #text(size: 6.8pt * k, tracking: 0.2em, fill: t.muted)[HIDDEN CONNECTION]
            #v(1.6mm * k)
            #text(size: 11pt * k, style: "italic")[
              #for part in data.connectionParts [
                #if part.at("m", default: "") != "" [
                  #eval("$" + part.m + "$", mode: "markup")
                ] else [
                  #part.t
                ]
              ]
            ]
          ]
        ]
      },
      // Twice the book's mark: a poster is read at a metre. The nocturne
      // register paints a white field behind it, because a code's quiet zone
      // must be light even when the page is not.
      if variant == "nocturne" {
        block(
          width: qr-plate,
          height: qr-plate,
          fill: white,
          align(center + horizon, qr-code(data.id, size: qr-size)),
        )
      } else {
        qr-code(data.id, size: qr-size)
      },
    )
  ]
}
