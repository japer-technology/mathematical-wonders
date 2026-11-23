// Sketch: one wonder to a page, A5 (148 × 210 mm).  Not the edition — a probe
// to see whether the projection holds up at this size.
#let d = json("/build/posters/data/067.json")
#let ink = rgb("#171512")
#let muted = rgb("#6d665d")
#let accent = rgb("#7c1f24")
#let hair = rgb("#cfc8bd")
#let ghost = rgb("#efe9df")

#set page(width: 148mm, height: 210mm, margin: (inside: 18mm, outside: 16mm, top: 18mm, bottom: 20mm), fill: white)
#set text(font: "Libertinus Serif", size: 9.5pt, fill: ink, lang: "en")
#set par(justify: false, leading: 0.62em)

#place(top + right, dx: 3mm, dy: 6mm,
  text(size: 62mm, weight: "bold", tracking: -0.045em, fill: ghost)[#d.id])

#text(size: 6.4pt, tracking: 0.24em, fill: muted)[#upper(d.discipline)]
#v(0.8mm)
#text(size: 6.4pt, tracking: 0.2em, fill: accent)[#upper[part #d.part]]

#v(1fr)

#align(center)[
  #text(size: 31pt)[#eval("$" + d.math + "$", mode: "markup")]
]

#v(2mm)
#align(center)[#line(length: 18mm, stroke: 0.9pt + accent)]

#v(1fr)

#block(above: 0em)[
  #text(size: 17pt, weight: "regular", tracking: -0.005em)[#d.title]
]
#v(2.5mm)
#block(stroke: (left: 1pt + accent), inset: (left: 3.5mm, top: 0.6mm, bottom: 0.6mm))[
  #text(size: 10.5pt, style: "italic", fill: ink)[#d.connection]
]

#v(6mm)
#text(size: 7.6pt, fill: muted)[#d.id]
