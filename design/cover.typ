// Cover system.
//
// Two modes: "ebook" produces the single-page artwork an EPUB needs; "print"
// produces a full wrap (back + spine + front) at trim size with bleed, for
// print-on-demand. The spine width is computed from the real page count, never
// guessed, and the barcode area is left clear as printers require.
//
// Version: 1.0.0 — see design/DESIGN.md.

#let cover(data, mode: "ebook", spine: 0mm, bleed: 3mm, paper-cream: false) = {
  // Fixed, not the compile time: deterministic PDFs, and the date comes from
  // book.yaml through the cover data.
  set document(date: datetime(year: int(data.year), month: 1, day: 1))
  let ink = rgb("#101317")
  let paper = if paper-cream { rgb("#f4eee1") } else { ink }
  let fg = if paper-cream { rgb("#171512") } else { rgb("#f0ece2") }
  let accent = if paper-cream { rgb("#7c1f24") } else { rgb("#d8ab57") }
  let muted = if paper-cream { rgb("#6d665d") } else { rgb("#8b948f") }
  let hair = if paper-cream { rgb("#d3cabb") } else { rgb("#2b3238") }

  if mode == "ebook" {
    set page(width: 1600pt, height: 2560pt, margin: 0pt, fill: paper)
    set text(font: "Libertinus Serif", fill: fg, lang: "en")
    set par(leading: 0.62em)

    block(width: 100%, height: 100%, inset: 130pt)[
      #v(1fr)
      #text(size: 22pt, tracking: 0.4em, fill: muted)[MATHEMATICS]
      #v(80pt)
      #block(width: 92%)[
        #set par(leading: 0.9em)
        #text(size: 112pt, weight: "regular", tracking: -0.03em)[#data.title]
      ]
      #v(46pt)
      #line(length: 220pt, stroke: 3pt + accent)
      #v(46pt)
      #block(width: 80%)[
        #set par(leading: 1.3em)
        #text(size: 33pt, style: "italic", fill: muted)[#data.subtitle]
      ]
      #v(1fr)
      #text(size: 38pt, tracking: 0.06em)[#data.author]
      #v(20pt)
      #text(size: 24pt, fill: muted)[#data.edition]
      #v(60pt)
    ]
  } else {
    // Full wrap: back cover | spine | front cover.
    let trim-w = 156mm
    let trim-h = 234mm
    let full-w = trim-w * 2 + spine + bleed * 2
    let full-h = trim-h + bleed * 2

    set page(width: full-w, height: full-h, margin: 0pt, fill: paper)
    set text(font: "Libertinus Serif", fill: fg, lang: "en")
    set par(leading: 0.62em)

    grid(
      columns: (bleed + trim-w, spine, trim-w + bleed),
      rows: full-h,
      // ---- back cover ----
      block(width: 100%, height: 100%)[
        #block(
          width: 100%,
          height: 100%,
          inset: (left: bleed + 16mm, right: 16mm, top: bleed + 18mm,
                  bottom: bleed + 18mm),
        )[
          #v(1fr)
          #text(size: 9pt, tracking: 0.24em, fill: muted)[#upper(data.book)]
          #v(10mm)
          #line(length: 30mm, stroke: 1pt + accent)
          #v(8mm)
          #block(width: 94%)[
            #set par(leading: 1.4em)
            #text(size: 11pt)[#data.description]
          ]
          #v(1fr)
          // Printers place the barcode here. A barcode needs a light
          // background, so this area stays white on every stock.
          #place(
            bottom + right,
            rect(width: 51mm, height: 32mm, fill: white),
          )
        ]
      ],
      // ---- spine ----
      block(width: 100%, height: 100%)[
        #place(center + horizon, rotate(-90deg)[
          #text(size: 7.5pt, tracking: 0.2em, fill: muted)[
            #upper(data.author)#h(1.2em)#upper(data.title)
          ]
        ])
      ],
      // ---- front cover ----
      block(width: 100%, height: 100%)[
        #block(
          width: 100%,
          height: 100%,
          inset: (left: bleed + 18mm, right: 18mm, top: bleed + 22mm,
                  bottom: bleed + 18mm),
        )[
          #v(1fr)
          #text(size: 8.5pt, tracking: 0.34em, fill: muted)[MATHEMATICS]
          #v(12mm)
          #block(width: 100%)[
            #set par(leading: 0.95em, linebreaks: "optimized")
            #text(size: 31pt, weight: "regular", tracking: -0.02em)[#data.title]
          ]
          #v(9mm)
          #line(length: 34mm, stroke: 2pt + accent)
          #v(9mm)
          #block(width: 94%)[
            #set par(leading: 1.3em)
            #text(size: 12pt, style: "italic", fill: muted)[#data.subtitle]
          ]
          #v(1fr)
          #text(size: 14pt, tracking: 0.06em)[#data.author]
          #v(30mm)
        ]
      ],
    )
  }
}
