---
id: '169'
slug: fast-fourier-transform
title: Fast Fourier transform
part:
  numeral: XI
  slug: information-computation
  title: Information & Computation
discipline: information and computation
themes:
- information
- computation
- complexity
expression:
  kind: statement
  latex: null
  source: DFT in O(n log n) rather than O(n²)
  confidence: high
  notes:
  - 'verbal proposition: typeset as a proposition, not an equation'
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: DFT in O(n log n) rather than O(n²)
  status: auto
editorial:
  imported: true
  word_count: 48
  sections:
  - what-it-says
  - the-hidden-connection
  - why-it-matters
  gaps:
  - historical origin and attribution not researched
  - given as a verbal statement; confirm whether a canonical formula exists
  - no citations or sources recorded
  - symbol table not authored
  - worked example or demonstration not authored
  - connections to other entries not specified
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

**What it says.** The discrete Fourier transform can be reorganised to exploit symmetry and repeated subproblems, reducing computation dramatically.

**The hidden connection.** mathematical symmetry ↔ computational speed.

**Why it matters.** The FFT is one of the most consequential algorithms of the digital age, enabling real-time signal and image processing.
