---
id: '163'
slug: kullback-leibler-divergence
title: Kullback–Leibler divergence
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
  kind: math
  latex: D_{KL}(P||Q)=\sum P \log (P/Q)
  source: D_KL(P||Q)=Σ P log(P/Q)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: D sub KL open bracket P vertical bar vertical bar Q close bracket equals the sum
    of P open bracket P/Q close bracket
  status: auto
editorial:
  imported: true
  word_count: 40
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

**What it says.** KL divergence measures the informational penalty for using distribution Q when the true distribution is P.

**The hidden connection.** probability mismatch ↔ excess information.

**Why it matters.** It appears throughout statistics, Bayesian inference, information theory and machine learning.
