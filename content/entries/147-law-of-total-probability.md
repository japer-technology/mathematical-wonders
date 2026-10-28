---
id: '147'
slug: law-of-total-probability
title: Law of total probability
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
- probability
- statistics
expression:
  kind: math
  latex: P(B)=\sum P(B|A_{i})P(A_{i})
  source: P(B)=Σ P(B|Aᵢ)P(Aᵢ)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: P open bracket B close bracket equals the sum of P open bracket B vertical bar A
    sub i close bracket P open bracket A sub i close bracket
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

**What it says.** An uncertain outcome can be analysed by dividing the world into mutually exclusive cases and averaging the conditional probabilities.

**The hidden connection.** complex uncertainty ↔ simpler conditional pieces.

**Why it matters.** The law is the denominator behind Bayes’ theorem and a basic tool for probabilistic decomposition.
