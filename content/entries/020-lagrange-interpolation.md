---
id: '020'
slug: lagrange-interpolation
title: Lagrange interpolation
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
- algebra
- combinatorics
- discrete-mathematics
expression:
  kind: math
  latex: P(x)=\sum y_{i} L_{i}(x)
  source: P(x)=Σ yᵢ Lᵢ(x)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: P open bracket x close bracket equals the sum of y sub i L sub i open bracket x
    close bracket
  status: auto
editorial:
  imported: true
  word_count: 54
  sections:
  - what-it-says
  - the-hidden-connection
  - why-it-matters
  gaps:
  - historical origin and attribution not researched
  - derivation or proof not authored
  - no citations or sources recorded
  - symbol table not authored
  - worked example or demonstration not authored
  - connections to other entries not specified
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

**What it says.** Given finitely many points with distinct x-coordinates, there is a unique polynomial of sufficiently low degree passing through all of them. Discrete data can therefore determine a continuous algebraic curve.

**The hidden connection.** samples ↔ polynomial reconstruction.

**Why it matters.** Interpolation is fundamental in numerical analysis, coding theory, approximation and scientific computing.
