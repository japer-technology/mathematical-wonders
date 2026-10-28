---
id: '161'
slug: shannon-entropy
title: Shannon entropy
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
  latex: H(X)=-\sum p(x)\log _{2}p(x)
  source: H(X)=-Σ p(x)log₂p(x)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: H open bracket X close bracket equals minus the sum of p open bracket x close bracket
    sub 2p open bracket x close bracket
  status: auto
editorial:
  imported: true
  word_count: 45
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

**What it says.** Entropy measures the average uncertainty in a random variable. More possible surprises mean more information is required to specify the outcome.

**The hidden connection.** uncertainty ↔ information.

**Why it matters.** Shannon turned information into a quantitative object, founding modern communication and coding theory.
