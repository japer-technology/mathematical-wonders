#set page(width: 200mm, height: 120mm, margin: 10mm)
#set text(font: "Libertinus Serif", size: 17pt)
#set par(justify: false, leading: 30pt)

#grid(
  columns: (1fr, 1fr),
  column-gutter: 6mm,
  row-gutter: 2mm,
  ..(
    ("N", "the set of natural numbers, 0, 1, 2, ... and more words to wrap here"),
    ("0", "the distinguished first element; no natural number has it as a successor"),
    ("S", "the successor function, sending n to n + 1"),
    ("P", "an arbitrary property of natural numbers"),
    ("forall", "for all"),
    ("and", "and"),
  ).map(pair => [
    #text(size: 17pt)[#pair.at(0)]
    #h(0.5em)
    #text(size: 17pt, fill: gray)[#pair.at(1)]
  ])
)
