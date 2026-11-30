// Poster system for individual wonders.
//
// One layout, two registers: "paper" for print (ink on cream, economical to
// print) and "nocturne" for screen artwork (luminous marks on deep ink). Every
// poster is generated from the canonical catalogue, so no poster can drift from
// the book.
//
// Version: 1.2.0 — see design/DESIGN.md.

#import "qr.typ": qr-code

#let sizes = (
  A4: (width: 210mm, height: 297mm),
  A3: (width: 297mm, height: 420mm),
  A2: (width: 420mm, height: 594mm),
  square: (width: 1080pt, height: 1080pt),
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
)

// The expression is the subject of the poster, so it takes the largest type on
// the page and the middle of the composition.
#let display-block(data, t, k) = {
  if (data.kind == "math" or data.kind == "mixed") and data.math != "" {
    block(
      width: 100%,
      inset: (y: 9mm * k),
      stroke: (top: 0.5pt + t.hair, bottom: 0.5pt + t.hair),
      above: 0pt,
      below: 0pt,
    )[
      #set align(center)
      #set text(size: 46pt * k * data.at("eq_scale", default: 1), fill: t.ink)
      #eval("$" + data.math + "$", mode: "markup")
    ]
  } else {
    block(
      width: 100%,
      inset: (y: 8mm * k),
      stroke: (top: 0.5pt + t.hair, bottom: 0.5pt + t.hair),
      above: 0pt,
      below: 0pt,
    )[
      #set text(size: 19pt * k, style: "italic", fill: t.ink)
      #data.display
    ]
  }
}

#let poster(data, size: "A4", variant: "paper") = {
  let dims = sizes.at(size)
  let t = themes.at(variant)
  let k = dims.width / 210mm

  // The mark grows with the sheet, but sub-linearly: a code scaled straight by
  // k reached 87 mm on the 380 mm square poster, a quarter of the page. The
  // square root keeps it legible at A4 (34 mm, 16 % of the width) and from a
  // metre away on A2 (48 mm) without letting it take over the composition.
  let qr-size = calc.min(34mm * calc.sqrt(k), 60mm)
  let qr-plate = qr-size + 8mm
  let pad = 17mm * k

  set page(width: dims.width, height: dims.height, margin: 0pt, fill: t.paper)
  set text(font: "Libertinus Serif", size: 10.5pt * k, fill: t.ink, lang: "en")
  set par(justify: false, leading: 0.58em)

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

    #display-block(data, t, k)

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
