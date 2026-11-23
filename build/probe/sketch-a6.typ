// Sketch: two wonders to a page, A6 (105 × 148 mm).  Name, number, formula and
// the one-line connection — nothing else.  Entry 123 is included deliberately:
// it has the longest title and a long display, the worst case for the format.
#let a = json("/build/posters/data/067.json")
#let b = json("/build/posters/data/123.json")
#let ink = rgb("#171512")
#let muted = rgb("#6d665d")
#let accent = rgb("#7c1f24")
#let hair = rgb("#cfc8bd")

#set page(width: 105mm, height: 148mm, margin: (x: 10mm, y: 11mm), fill: white)
#set text(font: "Libertinus Serif", size: 8.5pt, fill: ink, lang: "en")
#set par(justify: false, leading: 0.6em)

#let formula(d) = if d.math != "" {
  text(size: 12pt)[#eval("$" + d.math + "$", mode: "markup")]
} else {
  text(size: 10pt, style: "italic")[#d.display]
}

#let card(d) = {
  text(size: 5.6pt, tracking: 0.22em, fill: accent)[#upper(d.id)#h(2.4mm)#upper[part #d.part]]
  v(1.4mm)
  text(size: 10pt, weight: "regular", tracking: -0.004em)[#d.title]
  v(2.2mm)
  align(center)[#formula(d)]
  v(2.2mm)
  text(size: 7.4pt, style: "italic", fill: muted)[#d.connection]
}

#card(a)
#v(1fr)
#line(length: 100%, stroke: 0.4pt + hair)
#v(1fr)
#card(b)

#v(4mm)
#align(right)[#text(size: 6pt, fill: muted)[67]]
