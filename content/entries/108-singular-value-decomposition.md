---
id: '108'
slug: singular-value-decomposition
title: Singular value decomposition
part:
  numeral: VII
  slug: linear-algebra
  title: Linear Algebra
discipline: linear algebra
themes:
- linear-algebra
- matrices
- eigenvalues
expression:
  kind: math
  latex: A=U\sum V*
  source: A=UΣV*
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: A equals U the sum of V times
  status: auto
editorial:
  imported: true
  word_count: 52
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

**What it says.** Every matrix, even rectangular or singular ones, can be understood as a rotation, followed by stretching along perpendicular directions, followed by another rotation.

**The hidden connection.** arbitrary linear map ↔ pure stretches and rotations.

**Why it matters.** SVD powers compression, inverse problems, dimensionality reduction, recommender systems and numerical stability analysis.
