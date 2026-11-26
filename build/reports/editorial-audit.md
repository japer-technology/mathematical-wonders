# Editorial audit

Generated 2026-11-26 by `python wonders.py audit` (tools/wonders/editorial_audit.py). Read-only: no entry, record or bibliography file was changed. The rules below are mechanical sieves; a pass is not editorial approval, and a flag is not a defect until a human reads it (AGENTS.md §4).

## Summary

| Check | Result |
|:--|--:|
| entries | 256 |
| dates backed by a key in research/references.bib | 256 of 256 |
| undated entries | 0 |
| chronology basis keys missing from the bibliography | 0 |
| display years absent from the entry body (traceability) | 0 |
| secondary dates (`also`) without a source | 47 across 40 entries |
| spoken descriptions present | 256 of 256 |
| spoken descriptions with a review status of `reviewed` | 0 of 256 |
| spoken length flags (band 10–50 words) | 1 |
| spoken formula-speak flags | 0 |
| spoken descriptions not engaging the display | 0 |
| recorded gaps | 1117 items in 615 distinct phrasings |

## 1 · Date support

A date is **supported** when its record's chronology carries a `basis` that is a key in `research/references.bib` *and* its display year appears in the entry body (traceability). Anything else is worklist.

### 1a · Undated (need a date decision)

None.

### 1b · Dated without a source in the bibliography

None: every dated record keys its basis to `research/references.bib`.

### 1c · Secondary dates without a source

47 `also` items across 40 entries carry `basis: unverified` (an earlier publication, a rival attribution, a completion). Grouped by entry:

- **027 Burnside’s lemma** — 1 item(s) to source
- **032 Four-colour theorem** — 1 item(s) to source
- **034 Euclid’s parallel postulate** — 2 item(s) to source
- **043 Ceva’s theorem** — 1 item(s) to source
- **055 Newton’s method** — 1 item(s) to source
- **068 Polar representation** — 1 item(s) to source
- **077 Argument principle** — 1 item(s) to source
- **087 Pell’s equation** — 1 item(s) to source
- **091 Riemann zeta functional equation** — 1 item(s) to source
- **092 Prime number theorem** — 1 item(s) to source
- **122 Finite fields** — 1 item(s) to source
- **147 Law of total probability** — 1 item(s) to source
- **155 Brownian motion** — 1 item(s) to source
- **160 Fisher information and Cramér–Rao bound** — 1 item(s) to source
- **166 Nyquist–Shannon sampling theorem** — 2 item(s) to source
- **169 Fast Fourier transform** — 3 item(s) to source
- **173 Gödel’s first incompleteness theorem** — 1 item(s) to source
- **175 Kolmogorov complexity** — 2 item(s) to source
- **176 P versus NP** — 1 item(s) to source
- **185 Navier–Stokes equations** — 1 item(s) to source
- **194 Newton’s universal gravitation** — 1 item(s) to source
- **196 Conservation of energy** — 1 item(s) to source
- **197 Conservation of momentum** — 1 item(s) to source
- **199 Principle of least action** — 1 item(s) to source
- **200 Euler–Lagrange equation** — 1 item(s) to source
- **204 Gauss’s law** — 2 item(s) to source
- **205 Faraday’s law** — 1 item(s) to source
- **209 Lorentz transformation** — 2 item(s) to source
- **210 Spacetime interval** — 1 item(s) to source
- **211 Time dilation and length contraction** — 1 item(s) to source
- **217 Schwarzschild solution** — 1 item(s) to source
- **226 de Broglie wavelength** — 1 item(s) to source
- **233 Spin–statistics theorem** — 1 item(s) to source
- **235 Antimatter prediction** — 1 item(s) to source
- **239 Higgs mechanism** — 1 item(s) to source
- **241 Ideal gas law** — 1 item(s) to source
- **243 Second law of thermodynamics** — 1 item(s) to source
- **246 Gibbs free energy** — 1 item(s) to source
- **253 Nash equilibrium** — 1 item(s) to source
- **254 Black–Scholes equation** — 1 item(s) to source

### 1d · Traceability

Every display year appears in its entry body. No flags.

Note: 252 of 256 entries list no `sources` of their own; the record layer carries the bibliography keys. The standing gap “the sources behind the dating and attribution … have not yet been checked against them” is therefore record work, not entry work.

## 2 · Spoken descriptions

Rules, all mechanical:

1. **Present**: every entry displays an expression or proposition, so every entry needs a `spoken` description.
2. **Length**: between 10 and 50 words. Shorter is a candidate for under-description, longer for describing the entry rather than the display; the band is a sieve, not a quality gate.
3. **No formula-speak**: no TeX residue (`$`, `\`, braces, `^`, `_`) and no raw glyphs (∀ ∈ ⇒ π …). Spelled-out names (`pi`, `phi`, `n`) are correct spoken form.
4. **States what the figure shows**: shares at least one word with the display's own vocabulary — its symbol glosses, its named LaTeX commands, or multi-letter/numeric tokens of the expression. Zero overlap means the description may be about the entry, not the display.

### 2a · Missing

None.

### 2b · Length flags

- **203 Maxwell’s equations** — 74 words (band 10–50)

### 2c · Formula-speak

None found.

### 2d · Not engaging the display

None found.

Review status: 253 of 256 spoken descriptions are `status: auto` and none is `reviewed`, which is the same worklist the gaps record (family 2 in §3). The mechanical checks above are no substitute for that review.

## 3 · The recorded gaps, ranked

1117 gap items recorded across 256 entries, in 615 distinct phrasings — the same obligation rephrased many ways. The standing worklists, ranked by entries affected:

| Rank | Worklist family | Entries | Items |
|--:|:--|--:|--:|
| 1 | dating / attribution unchecked against sources | 270 | 270 |
| 2 | spoken descriptions unreviewed | 254 | 254 |
| 3 | mathematical review outstanding | 48 | 48 |
| 4 | historical review outstanding | 27 | 27 |

The remaining 518 items are one-off, entry-specific gaps; they are named in §3b. The two dominant families are the sources-check (family 1) and the spoken review (family 2); the first is the date audit in §1, the second the mechanical checks in §2 — neither can be closed by automation.

### 3a · Per-entry backlog, ranked

One row per entry, ranked by open work: recorded gaps, plus an undated chronology, plus unsourced secondary dates, plus a missing or flagged spoken description. `Date` is blank when the chronology is sourced and dated; `Spoken` is `auto` for the unreviewed status every entry shares.

| Rank | Id | Title | Part | Gaps | Date | Also | Spoken |
|--:|:--|:--|:--|--:|:--|--:|:--|
| 1 | 034 | Euclid’s parallel postulate | III | 5 |  | 2 | auto |
| 2 | 169 | Fast Fourier transform | XI | 4 |  | 3 | auto |
| 3 | 209 | Lorentz transformation | XIV | 5 |  | 2 | auto |
| 4 | 043 | Ceva’s theorem | III | 5 |  | 1 | auto |
| 5 | 077 | Argument principle | V | 5 |  | 1 | auto |
| 6 | 087 | Pell’s equation | VI | 5 |  | 1 | auto |
| 7 | 091 | Riemann zeta functional equation | VI | 5 |  | 1 | auto |
| 8 | 092 | Prime number theorem | VI | 5 |  | 1 | auto |
| 9 | 147 | Law of total probability | X | 5 |  | 1 | auto |
| 10 | 160 | Fisher information and Cramér–Rao bound | X | 5 |  | 1 | auto |
| 11 | 166 | Nyquist–Shannon sampling theorem | XI | 4 |  | 2 | auto |
| 12 | 175 | Kolmogorov complexity | XI | 4 |  | 2 | auto |
| 13 | 203 | Maxwell’s equations | XIII | 5 |  |  | auto ⚑ |
| 14 | 204 | Gauss’s law | XIII | 4 |  | 2 | auto |
| 15 | 205 | Faraday’s law | XIII | 5 |  | 1 | auto |
| 16 | 210 | Spacetime interval | XIV | 5 |  | 1 | auto |
| 17 | 211 | Time dilation and length contraction | XIV | 5 |  | 1 | auto |
| 18 | 217 | Schwarzschild solution | XIV | 5 |  | 1 | auto |
| 19 | 239 | Higgs mechanism | XV | 5 |  | 1 | auto |
| 20 | 253 | Nash equilibrium | XVI | 5 |  | 1 | auto |
| 21 | 254 | Black–Scholes equation | XVI | 5 |  | 1 | auto |
| 22 | 001 | Peano axioms | I | 5 |  |  | auto |
| 23 | 003 | Positional number systems | I | 5 |  |  | auto |
| 24 | 004 | Euclidean algorithm | I | 5 |  |  | auto |
| 25 | 005 | Fundamental theorem of arithmetic | I | 5 |  |  | auto |
| 26 | 027 | Burnside’s lemma | II | 4 |  | 1 | auto |
| 27 | 029 | Hall’s marriage theorem | II | 5 |  |  | auto |
| 28 | 030 | Ramsey’s theorem | II | 5 |  |  | auto |
| 29 | 031 | Probabilistic method | II | 5 |  |  | auto |
| 30 | 032 | Four-colour theorem | II | 4 |  | 1 | auto |
| 31 | 039 | Circumference of a circle | III | 5 |  |  | auto |
| 32 | 040 | Pythagorean trigonometric identity | III | 5 |  |  | auto |
| 33 | 041 | Angle-addition formulas | III | 5 |  |  | auto |
| 34 | 042 | Spherical law of cosines | III | 5 |  |  | auto |
| 35 | 044 | Menelaus’ theorem | III | 5 |  |  | auto |
| 36 | 049 | The limit | IV | 5 |  |  | auto |
| 37 | 050 | The derivative | IV | 5 |  |  | auto |
| 38 | 051 | Chain rule | IV | 5 |  |  | auto |
| 39 | 052 | Fundamental theorem of calculus | IV | 5 |  |  | auto |
| 40 | 053 | Mean value theorem | IV | 5 |  |  | auto |
| 41 | 054 | Taylor’s theorem | IV | 5 |  |  | auto |
| 42 | 055 | Newton’s method | IV | 4 |  | 1 | auto |
| 43 | 061 | Dominated convergence theorem | IV | 5 |  |  | auto |
| 44 | 062 | Gamma function | IV | 5 |  |  | auto |
| 45 | 063 | Stirling’s approximation | IV | 5 |  |  | auto |
| 46 | 064 | Basel problem | IV | 5 |  |  | auto |
| 47 | 065 | The imaginary unit | V | 5 |  |  | auto |
| 48 | 068 | Polar representation | V | 4 |  | 1 | auto |
| 49 | 072 | Cauchy–Riemann equations | V | 5 |  |  | auto |
| 50 | 073 | Cauchy integral theorem | V | 5 |  |  | auto |
| 51 | 074 | Cauchy integral formula | V | 5 |  |  | auto |
| 52 | 075 | Liouville’s theorem | V | 5 |  |  | auto |
| 53 | 076 | Residue theorem | V | 5 |  |  | auto |
| 54 | 078 | Riemann mapping theorem | V | 5 |  |  | auto |
| 55 | 079 | Analytic continuation | V | 5 |  |  | auto |
| 56 | 080 | Picard’s theorem | V | 5 |  |  | auto |
| 57 | 088 | Continued fractions | VI | 5 |  |  | auto |
| 58 | 089 | Dirichlet’s theorem | VI | 5 |  |  | auto |
| 59 | 090 | Euler product for the zeta function | VI | 5 |  |  | auto |
| 60 | 100 | Determinant | VII | 5 |  |  | auto |
| 61 | 101 | Cramer’s rule | VII | 5 |  |  | auto |
| 62 | 102 | Eigenvalue equation | VII | 5 |  |  | auto |
| 63 | 112 | Perron–Frobenius theorem | VII | 5 |  |  | auto |
| 64 | 122 | Finite fields | VIII | 4 |  | 1 | auto |
| 65 | 125 | Abel–Ruffini theorem | VIII | 5 |  |  | auto |
| 66 | 126 | Representation theory | VIII | 5 |  |  | auto |
| 67 | 127 | Lie groups and Lie algebras | VIII | 5 |  |  | auto |
| 68 | 130 | Gauss’s Theorema Egregium | IX | 5 |  |  | auto |
| 69 | 131 | Gauss–Bonnet theorem | IX | 5 |  |  | auto |
| 70 | 132 | Jordan curve theorem | IX | 5 |  |  | auto |
| 71 | 133 | Brouwer fixed-point theorem | IX | 5 |  |  | auto |
| 72 | 134 | Borsuk–Ulam theorem | IX | 5 |  |  | auto |
| 73 | 141 | Generalised Stokes theorem | IX | 5 |  |  | auto |
| 74 | 142 | Knot invariants | IX | 5 |  |  | auto |
| 75 | 143 | Classification of surfaces | IX | 5 |  |  | auto |
| 76 | 144 | Poincaré conjecture and Ricci flow | IX | 5 |  |  | auto |
| 77 | 145 | Kolmogorov probability axioms | X | 5 |  |  | auto |
| 78 | 148 | Tower property of expectation | X | 5 |  |  | auto |
| 79 | 149 | Binomial distribution | X | 5 |  |  | auto |
| 80 | 150 | Poisson distribution | X | 5 |  |  | auto |
| 81 | 151 | Normal distribution | X | 5 |  |  | auto |
| 82 | 155 | Brownian motion | X | 4 |  | 1 | auto |
| 83 | 158 | Chebyshev’s inequality | X | 5 |  |  | auto |
| 84 | 159 | Chernoff bounds | X | 5 |  |  | auto |
| 85 | 173 | Gödel’s first incompleteness theorem | XI | 4 |  | 1 | auto |
| 86 | 176 | P versus NP | XI | 4 |  | 1 | auto |
| 87 | 185 | Navier–Stokes equations | XII | 4 |  | 1 | auto |
| 88 | 194 | Newton’s universal gravitation | XIII | 4 |  | 1 | auto |
| 89 | 196 | Conservation of energy | XIII | 4 |  | 1 | auto |
| 90 | 197 | Conservation of momentum | XIII | 4 |  | 1 | auto |
| 91 | 199 | Principle of least action | XIII | 4 |  | 1 | auto |
| 92 | 200 | Euler–Lagrange equation | XIII | 4 |  | 1 | auto |
| 93 | 206 | Lorentz force | XIII | 5 |  |  | auto |
| 94 | 207 | Bernoulli equation | XIII | 5 |  |  | auto |
| 95 | 208 | Reynolds number | XIII | 5 |  |  | auto |
| 96 | 212 | Mass–energy equivalence | XIV | 5 |  |  | auto |
| 97 | 213 | Relativistic energy–momentum relation | XIV | 5 |  |  | auto |
| 98 | 214 | Equivalence principle | XIV | 5 |  |  | auto |
| 99 | 215 | Geodesic equation | XIV | 5 |  |  | auto |
| 100 | 216 | Einstein field equations | XIV | 5 |  |  | auto |
| 101 | 218 | Gravitational time dilation | XIV | 5 |  |  | auto |
| 102 | 219 | Gravitational waves | XIV | 5 |  |  | auto |
| 103 | 220 | Friedmann equations | XIV | 5 |  |  | auto |
| 104 | 221 | Hubble–Lemaître law | XIV | 5 |  |  | auto |
| 105 | 222 | Cosmological constant | XIV | 5 |  |  | auto |
| 106 | 223 | Bekenstein–Hawking entropy | XIV | 5 |  |  | auto |
| 107 | 224 | Hawking temperature | XIV | 5 |  |  | auto |
| 108 | 226 | de Broglie wavelength | XV | 4 |  | 1 | auto |
| 109 | 233 | Spin–statistics theorem | XV | 4 |  | 1 | auto |
| 110 | 235 | Antimatter prediction | XV | 4 |  | 1 | auto |
| 111 | 238 | Yang–Mills theory | XV | 5 |  |  | auto |
| 112 | 240 | Standard Model Lagrangian | XV | 5 |  |  | auto |
| 113 | 241 | Ideal gas law | XVI | 4 |  | 1 | auto |
| 114 | 243 | Second law of thermodynamics | XVI | 4 |  | 1 | auto |
| 115 | 246 | Gibbs free energy | XVI | 4 |  | 1 | auto |
| 116 | 255 | Holographic principle | XVI | 5 |  |  | auto |
| 117 | 256 | AdS/CFT correspondence | XVI | 5 |  |  | auto |
| 118 | 002 | Mathematical induction | I | 4 |  |  | auto |
| 119 | 006 | Euclid’s proof of infinitely many primes | I | 4 |  |  | auto |
| 120 | 007 | Irrationality of √2 | I | 4 |  |  | auto |
| 121 | 008 | Arithmetic progressions | I | 4 |  |  | auto |
| 122 | 009 | Geometric progressions | I | 4 |  |  | auto |
| 123 | 010 | Infinite geometric series | I | 4 |  |  | auto |
| 124 | 011 | Divergence of the harmonic series | I | 4 |  |  | auto |
| 125 | 012 | Binomial theorem | I | 4 |  |  | auto |
| 126 | 013 | Pascal’s triangle | I | 4 |  |  | auto |
| 127 | 014 | Fibonacci recurrence | I | 4 |  |  | auto |
| 128 | 015 | Golden ratio | I | 4 |  |  | auto |
| 129 | 016 | Pigeonhole principle | I | 4 |  |  | auto |
| 130 | 017 | Quadratic formula | II | 4 |  |  | auto |
| 131 | 018 | Viète’s formulas | II | 4 |  |  | auto |
| 132 | 019 | Fundamental theorem of algebra | II | 4 |  |  | auto |
| 133 | 020 | Lagrange interpolation | II | 4 |  |  | auto |
| 134 | 021 | Recurrence relations | II | 4 |  |  | auto |
| 135 | 022 | Generating functions | II | 4 |  |  | auto |
| 136 | 023 | Inclusion–exclusion principle | II | 4 |  |  | auto |
| 137 | 024 | Catalan numbers | II | 4 |  |  | auto |
| 138 | 025 | Vandermonde’s identity | II | 4 |  |  | auto |
| 139 | 026 | Möbius inversion | II | 4 |  |  | auto |
| 140 | 028 | Pólya enumeration theorem | II | 4 |  |  | auto |
| 141 | 033 | Pythagorean theorem | III | 4 |  |  | auto |
| 142 | 035 | Law of sines | III | 4 |  |  | auto |
| 143 | 036 | Law of cosines | III | 4 |  |  | auto |
| 144 | 037 | Heron’s formula | III | 4 |  |  | auto |
| 145 | 038 | Area of a circle | III | 4 |  |  | auto |
| 146 | 045 | Pick’s theorem | III | 4 |  |  | auto |
| 147 | 046 | Descartes’ circle theorem | III | 4 |  |  | auto |
| 148 | 047 | Euler line | III | 4 |  |  | auto |
| 149 | 048 | Constructible numbers | III | 4 |  |  | auto |
| 150 | 056 | Integration by parts | IV | 4 |  |  | auto |
| 151 | 057 | Change of variables and Jacobians | IV | 4 |  |  | auto |
| 152 | 058 | L’Hôpital’s rule | IV | 4 |  |  | auto |
| 153 | 059 | Riemann integral | IV | 4 |  |  | auto |
| 154 | 060 | Lebesgue integral | IV | 4 |  |  | auto |
| 155 | 066 | Euler’s formula | V | 4 |  |  | auto |
| 156 | 067 | Euler’s identity | V | 4 |  |  | auto |
| 157 | 069 | De Moivre’s theorem | V | 4 |  |  | auto |
| 158 | 070 | Roots of unity | V | 4 |  |  | auto |
| 159 | 071 | Complex logarithm | V | 4 |  |  | auto |
| 160 | 081 | Modular arithmetic | VI | 4 |  |  | auto |
| 161 | 082 | Fermat’s little theorem | VI | 4 |  |  | auto |
| 162 | 083 | Euler’s theorem | VI | 4 |  |  | auto |
| 163 | 084 | Chinese remainder theorem | VI | 4 |  |  | auto |
| 164 | 085 | Wilson’s theorem | VI | 4 |  |  | auto |
| 165 | 086 | Quadratic reciprocity | VI | 4 |  |  | auto |
| 166 | 093 | Riemann hypothesis | VI | 4 |  |  | auto |
| 167 | 094 | Fermat’s Last Theorem | VI | 4 |  |  | auto |
| 168 | 095 | Modularity theorem | VI | 4 |  |  | auto |
| 169 | 096 | Ramanujan partition congruences | VI | 4 |  |  | auto |
| 170 | 097 | Gaussian elimination | VII | 4 |  |  | auto |
| 171 | 098 | Vector spaces and bases | VII | 4 |  |  | auto |
| 172 | 099 | Rank–nullity theorem | VII | 4 |  |  | auto |
| 173 | 103 | Spectral theorem | VII | 4 |  |  | auto |
| 174 | 104 | Gram–Schmidt process | VII | 4 |  |  | auto |
| 175 | 105 | LU decomposition | VII | 4 |  |  | auto |
| 176 | 106 | QR decomposition | VII | 4 |  |  | auto |
| 177 | 107 | Cholesky decomposition | VII | 4 |  |  | auto |
| 178 | 108 | Singular value decomposition | VII | 4 |  |  | auto |
| 179 | 109 | Principal component analysis | VII | 4 |  |  | auto |
| 180 | 110 | Matrix exponential | VII | 4 |  |  | auto |
| 181 | 111 | Cayley–Hamilton theorem | VII | 4 |  |  | auto |
| 182 | 113 | Group axioms | VIII | 4 |  |  | auto |
| 183 | 114 | Lagrange’s theorem | VIII | 4 |  |  | auto |
| 184 | 115 | Cayley’s theorem | VIII | 4 |  |  | auto |
| 185 | 116 | Orbit–stabiliser theorem | VIII | 4 |  |  | auto |
| 186 | 117 | Class equation | VIII | 4 |  |  | auto |
| 187 | 118 | Sylow theorems | VIII | 4 |  |  | auto |
| 188 | 119 | First isomorphism theorem | VIII | 4 |  |  | auto |
| 189 | 120 | Quotient groups | VIII | 4 |  |  | auto |
| 190 | 121 | Rings and ideals | VIII | 4 |  |  | auto |
| 191 | 123 | Fundamental theorem of finite abelian groups | VIII | 4 |  |  | auto |
| 192 | 124 | Galois theory | VIII | 4 |  |  | auto |
| 193 | 128 | Yoneda lemma | VIII | 4 |  |  | auto |
| 194 | 129 | Euler characteristic | IX | 4 |  |  | auto |
| 195 | 135 | Hairy-ball theorem | IX | 4 |  |  | auto |
| 196 | 136 | Invariance of domain | IX | 4 |  |  | auto |
| 197 | 137 | Fundamental group | IX | 4 |  |  | auto |
| 198 | 138 | Homology | IX | 4 |  |  | auto |
| 199 | 139 | Cohomology | IX | 4 |  |  | auto |
| 200 | 140 | Poincaré duality | IX | 4 |  |  | auto |
| 201 | 146 | Bayes’ theorem | X | 4 |  |  | auto |
| 202 | 152 | Law of large numbers | X | 4 |  |  | auto |
| 203 | 153 | Central limit theorem | X | 4 |  |  | auto |
| 204 | 154 | Markov chains | X | 4 |  |  | auto |
| 205 | 156 | Jensen’s inequality | X | 4 |  |  | auto |
| 206 | 157 | Markov’s inequality | X | 4 |  |  | auto |
| 207 | 161 | Shannon entropy | XI | 4 |  |  | auto |
| 208 | 162 | Mutual information | XI | 4 |  |  | auto |
| 209 | 163 | Kullback–Leibler divergence | XI | 4 |  |  | auto |
| 210 | 164 | Shannon source-coding theorem | XI | 4 |  |  | auto |
| 211 | 165 | Shannon channel-capacity theorem | XI | 4 |  |  | auto |
| 212 | 167 | Fourier transform | XI | 4 |  |  | auto |
| 213 | 168 | Convolution theorem | XI | 4 |  |  | auto |
| 214 | 170 | Turing machine | XI | 4 |  |  | auto |
| 215 | 171 | Church–Turing thesis | XI | 4 |  |  | auto |
| 216 | 172 | Halting problem | XI | 4 |  |  | auto |
| 217 | 174 | Gödel’s second incompleteness theorem | XI | 4 |  |  | auto |
| 218 | 177 | Picard–Lindelöf theorem | XII | 4 |  |  | auto |
| 219 | 178 | Laplace transform | XII | 4 |  |  | auto |
| 220 | 179 | Sturm–Liouville theory | XII | 4 |  |  | auto |
| 221 | 180 | Green’s functions | XII | 4 |  |  | auto |
| 222 | 181 | Laplace equation | XII | 4 |  |  | auto |
| 223 | 182 | Poisson equation | XII | 4 |  |  | auto |
| 224 | 183 | Heat equation | XII | 4 |  |  | auto |
| 225 | 184 | Wave equation | XII | 4 |  |  | auto |
| 226 | 186 | Reaction–diffusion equations | XII | 4 |  |  | auto |
| 227 | 187 | Logistic map | XII | 4 |  |  | auto |
| 228 | 188 | Lorenz equations | XII | 4 |  |  | auto |
| 229 | 189 | Lyapunov exponent | XII | 4 |  |  | auto |
| 230 | 190 | Feigenbaum universality | XII | 4 |  |  | auto |
| 231 | 191 | Mandelbrot set | XII | 4 |  |  | auto |
| 232 | 192 | KAM theorem | XII | 4 |  |  | auto |
| 233 | 193 | Newton’s second law | XIII | 4 |  |  | auto |
| 234 | 195 | Kepler’s third law | XIII | 4 |  |  | auto |
| 235 | 198 | Conservation of angular momentum | XIII | 4 |  |  | auto |
| 236 | 201 | Hamilton’s equations | XIII | 4 |  |  | auto |
| 237 | 202 | Noether’s theorem | XIII | 4 |  |  | auto |
| 238 | 225 | Planck relation | XV | 4 |  |  | auto |
| 239 | 227 | Schrödinger equation | XV | 4 |  |  | auto |
| 240 | 228 | Born rule | XV | 4 |  |  | auto |
| 241 | 229 | Superposition principle | XV | 4 |  |  | auto |
| 242 | 230 | Heisenberg uncertainty principle | XV | 4 |  |  | auto |
| 243 | 231 | Canonical commutation relation | XV | 4 |  |  | auto |
| 244 | 232 | Pauli exclusion principle | XV | 4 |  |  | auto |
| 245 | 234 | Dirac equation | XV | 4 |  |  | auto |
| 246 | 236 | Feynman path integral | XV | 4 |  |  | auto |
| 247 | 237 | Bell’s theorem | XV | 4 |  |  | auto |
| 248 | 242 | First law of thermodynamics | XVI | 4 |  |  | auto |
| 249 | 244 | Boltzmann entropy | XVI | 4 |  |  | auto |
| 250 | 245 | Partition function | XVI | 4 |  |  | auto |
| 251 | 247 | Stefan–Boltzmann law | XVI | 4 |  |  | auto |
| 252 | 248 | Fluctuation–dissipation theorem | XVI | 4 |  |  | auto |
| 253 | 249 | Jarzynski equality | XVI | 4 |  |  | auto |
| 254 | 250 | Landauer’s principle | XVI | 4 |  |  | auto |
| 255 | 251 | Lotka–Volterra equations | XVI | 4 |  |  | auto |
| 256 | 252 | Price equation | XVI | 4 |  |  | auto |

### 3b · The long tail, named

Every one-off gap, grouped by entry. These are the specific, checkable items behind the vaguer standing gaps: a text to verify, a claim to check, a detail to source.

- **001 Peano axioms** — Peano’s own numbering of his axioms should be checked against the 1889 text
- **002 Mathematical induction** — the historical account needs a claim-by-claim check against the cited editions
- **003 Positional number systems** — the Babylonian, Chinese and Mayan accounts of place value need primary-source records and dates before the discovery section can be treated as final
- **003 Positional number systems** — the floating-point example needs a check against a specific binary64 implementation
- **003 Positional number systems** — the transmission route through al-Khwarizmi and the Latin translations awaits a check against the sources the entry names, not against summaries
- **004 Euclidean algorithm** — the attribution of the linear combination to Bézout and the date of Lamé’s bound await a check against the sources the entry names before the discovery section can be treated as final
- **004 Euclidean algorithm** — the claim that Book X uses a division form of the procedure needs checking against a specific edition of the Elements
- **004 Euclidean algorithm** — the continued-fraction consequence is stated without a worked convergent and needs a reviewer to confirm the indexing
- **005 Fundamental theorem of arithmetic** — the Kummer and Dedekind passage is a summary and needs primary or authoritative secondary sources before the discovery section is final
- **005 Fundamental theorem of arithmetic** — the attribution of the explicit uniqueness statement to Gauss needs its recorded source checked and a check against the Disquisitiones themselves
- **005 Fundamental theorem of arithmetic** — the irreducibility argument for the ring of numbers a plus b root minus five needs independent review of the unit convention
- **006 Euclid’s proof of infinitely many primes** — the claim that Euclid’s version uses the least common multiple rather than the product needs checking against a translation of the Elements
- **007 Irrationality of √2** — the Hippasus story is recorded only in late sources and is presented here as legend, not evidence
- **007 Irrationality of √2** — the claim that Book V of the Elements answers the problem of incommensurables needs checking against a translation and a commentary
- **008 Arithmetic progressions** — no date is recorded here by design: an arithmetic progression is a definition, and the closed form appears in Egyptian, Babylonian, Indian and Chinese problem texts, so no single earliest statement can be dated without a source-by-source comparison
- **008 Arithmetic progressions** — the claim that second differences vanish is stated for the discrete case and should be checked by a reviewer against the finite-difference convention used elsewhere in the book
- **008 Arithmetic progressions** — the historical paragraph identifies no specific source for the summation formula and awaits a check against the sources the entry names before it can advance
- **009 Geometric progressions** — the summary of Malthus needs checking against the 1798 text before the entry advances
- **010 Infinite geometric series** — the account of Archimedes’ quadrature is a summary and needs checking against a translation before the entry advances
- **010 Infinite geometric series** — the attribution of the limit definition to nineteenth-century analysis awaits a check against the sources the entry names
- **011 Divergence of the harmonic series** — the attribution of the grouping proof to Nicole Oresme rests on manuscript scholarship that needs its recorded source checked
- **011 Divergence of the harmonic series** — the claim about Euler’s 1737 paper on the reciprocals of the primes needs checking against the paper
- **012 Binomial theorem** — the priority relations among the medieval Chinese, Persian and Arabic accounts of the coefficients await a check against the recorded works
- **013 Pascal’s triangle** — the priority relations among the Chinese, Persian and Arabic sources await a check against the sources the entry names
- **014 Fibonacci recurrence** — the priority question between the Liber Abaci and the Indian prosody tradition awaits a check against the recorded works
- **015 Golden ratio** — the attribution of the name and the details of Pacioli’s text await a check against the sources the entry names
- **017 Quadratic formula** — the Babylonian and al-Khwārizmī material awaits a check against the sources the entry names, especially the tablet dates
- **017 Quadratic formula** — the numerical-conditioning paragraph should be reviewed against a standard floating-point reference
- **018 Viète’s formulas** — the Viète, Girard and Newton attributions await a check against the recorded works, including the 1591 and 1707 publication details
- **018 Viète’s formulas** — the matrix paragraph needs a linear-algebra review to confirm the characteristic-polynomial convention used
- **019 Fundamental theorem of algebra** — the Girard, d’Alembert, Euler and Gauss attributions await a check against the recorded works, including the status of the 1799 proof
- **019 Fundamental theorem of algebra** — the analysis in the insight and demonstration needs review by a complex-analysis specialist
- **020 Lagrange interpolation** — the Runge example numbers should be checked against a numerical-analysis reference
- **020 Lagrange interpolation** — the Waring and Lagrange publication details await a check against the recorded works, as does the Indian interpolation material
- **021 Recurrence relations** — the Liber Abaci, Indian prosody and Binet attributions await a check against the recorded works
- **021 Recurrence relations** — the merge-sort cost model should be checked against a standard algorithms reference
- **022 Generating functions** — the Euler, Laplace and Flajolet–Sedgewick attributions await a check against the recorded works, including the 1748 and 1812 publication details
- **022 Generating functions** — the partition asymptotic and the value of p of 100 should be checked against a reference
- **023 Inclusion–exclusion principle** — the attributions to de Moivre, Legendre and Poincaré need primary-source checking before the discovery section can advance
- **023 Inclusion–exclusion principle** — the general n-set form is stated and used but its derivation is only sketched
- **024 Catalan numbers** — the dates and priority for Euler, Segner and Catalan await a check against the recorded works before the discovery section can advance
- **024 Catalan numbers** — the generating-function solution of the Catalan recurrence is quoted without its full derivation
- **025 Vandermonde’s identity** — the Zhu Shijie attribution and the 1772 Vandermonde memoir need primary-source checking
- **025 Vandermonde’s identity** — the extension to complex parameters is asserted and not proved
- **026 Möbius inversion** — the 1832 Möbius paper and the priority of the totient relation await a check against the recorded works
- **026 Möbius inversion** — the equivalence between the prime number theorem and the growth of the partial sums of the Möbius function is stated without proof
- **027 Burnside’s lemma** — the Burnside, Frobenius and Cauchy attributions need primary-source checking
- **027 Burnside’s lemma** — the conjugation action that yields the class count is described but not worked through
- **028 Pólya enumeration theorem** — the 1937 Pólya paper and the neglected 1927 Redfield paper await a check against the recorded works
- **028 Pólya enumeration theorem** — the induced action on pairs of vertices that counts graphs is described but not carried out
- **029 Hall’s marriage theorem** — the alternating-path argument is sketched rather than proved in full and needs review by a combinatorialist
- **029 Hall’s marriage theorem** — the claim about when the marriage nickname entered use is unsupported and needs a textual source
- **029 Hall’s marriage theorem** — the priority relations between Hall, Frobenius and König await a check against the recorded works before this account can be treated as settled
- **030 Ramsey’s theorem** — the Paris–Harrington statement is summarised here and needs review by a logician
- **030 Ramsey’s theorem** — the bounds quoted for R of five and five need a dated source record before publication
- **031 Probabilistic method** — the asymptotic bound is derived in outline and needs a proof check by a combinatorialist
- **031 Probabilistic method** — the date and attribution of the local lemma need verification against the published record
- **031 Probabilistic method** — the priority between Shannon’s random-coding argument and Erdős’s 1947 application awaits a check against the recorded works before it can be stated as settled
- **034 Euclid’s parallel postulate** — the equivalence of the Playfair form with Euclid’s fifth postulate needs a primary-source check
- **035 Law of sines** — the two-solution example should be checked independently before the entry leaves draft
- **036 Law of cosines** — the correspondence between Euclid II.12 and II.13 and the modern algebraic form needs primary-source checking
- **036 Law of cosines** — the numerical examples are quoted to four decimal places and need independent verification
- **037 Heron’s formula** — the date of the Metrica and the circumstances of its rediscovery need primary-source checking
- **038 Area of a circle** — the dates for Lambert, Lindemann and the adoption of the symbol π need primary-source checking
- **038 Area of a circle** — the polygon bounds and the difference quotient are computed here and need independent verification
- **039 Circumference of a circle** — the dates for Lambert and Lindemann are textbook values that still await a check against the recorded works
- **039 Circumference of a circle** — the hyperbolic and spherical circumference formulas need a check by a geometer before the demonstration is relied on
- **039 Circumference of a circle** — the relation between a constant circumference ratio and the parallel postulate needs a reviewed source in the foundations of geometry
- **040 Pythagorean trigonometric identity** — the claim that the identity appears in substance in Ptolemy's chord constructions needs a checked source
- **040 Pythagorean trigonometric identity** — the hyperbolic comparison should be confirmed by a geometer before the entry leaves draft
- **041 Angle-addition formulas** — the attribution of the first published sine and cosine addition rules is deliberately left vague and awaits a check against the sources the entry names
- **041 Angle-addition formulas** — the claim about amplitude-modulation sidebands should be confirmed against a radio-engineering source
- **041 Angle-addition formulas** — the route from chord tables to the modern function form needs a historian's check before the discovery section leaves draft
- **042 Spherical law of cosines** — the attribution of the first statement of the spherical law of cosines is contested and needs primary sources
- **042 Spherical law of cosines** — the haversine rearrangement is described from memory and needs a navigation reference
- **042 Spherical law of cosines** — the numerical examples should be recomputed independently by a reviewer
- **043 Ceva’s theorem** — the claim that an eleventh-century Andalusian treatise states the theorem before Ceva needs a manuscript-based source
- **043 Ceva’s theorem** — the trigonometric form is asserted to appear in Ceva's own book and needs checking
- **044 Menelaus’ theorem** — the computational statement about determinant tests is asserted in outline and needs a reference
- **044 Menelaus’ theorem** — the relation between the planar and spherical forms in Menelaus's own text needs a source checked against the Greek or Arabic tradition
- **044 Menelaus’ theorem** — the sign convention used for directed ratios should be reviewed by a geometer
- **046 Descartes’ circle theorem** — the attribution to Descartes’ 1643 correspondence and the priority of the later restatements need checking against primary sources
- **046 Descartes’ circle theorem** — the sphere-packing and integer-curvature claims need an independent number-theory review
- **047 Euler line** — the date and place of Euler’s publication, and the attribution of the nine-point circle, need checking against primary sources
- **047 Euler line** — the parallel drawn between the vector argument and the modern catalogue of triangle centres needs an independent check before publication
- **048 Constructible numbers** — the attributions to Wantzel, Gauss and Lindemann need checking against the original papers before publication
- **048 Constructible numbers** — the demonstration infers irreducibility from a finite rational-root check; an algebra reviewer should confirm that step and the degree bookkeeping
- **049 The limit** — the attribution of the epsilon-delta definition to Weierstrass, and its route into print, awaits a check against the sources the entry names
- **049 The limit** — the claim that Bolzano's 1817 pamphlet went unread needs a source
- **049 The limit** — the numerical illustration uses a linear function, so a second example with a non-constant delta would strengthen the demonstration
- **050 The derivative** — the claim that Lagrange introduced the prime notation needs a source and a precise date
- **050 The derivative** — the dates for Newton’s tract De Analysi and for the Leibniz paper of 1684 await a check against the recorded works before they can be cited
- **050 The derivative** — the single worked example is a cubic, so a second function, differentiated by the product or quotient rule, would test the definition further
- **051 Chain rule** — the dates for Leibniz’s 1684 paper, l’Hôpital’s textbook and Cauchy’s Résumé await a check against the recorded works
- **051 Chain rule** — the gear-ratio figures are illustrative and no bicycle was measured
- **052 Fundamental theorem of calculus** — the Volterra example is named without a citation and needs checking before the significance section can be treated as final
- **052 Fundamental theorem of calculus** — the dates for Barrow’s Lectiones geometricae, Newton’s De Analysi and Leibniz’s integral sign await a check against the recorded works
- **053 Mean value theorem** — the car in the opening is illustrative, and a measured speed trace would make the connection to enforcement concrete
- **053 Mean value theorem** — the claim that Lagrange built his calculus on this theorem needs a source
- **053 Mean value theorem** — the dates and wording for Rolle, Lagrange and Cauchy await a check against the recorded works before the discovery section can be cited
- **054 Taylor’s theorem** — the dates and publication details for Taylor, Maclaurin, Lagrange and Cauchy await a check against the recorded works
- **054 Taylor’s theorem** — the demonstration uses two analytic functions, so the non-analytic example in the insight is asserted rather than computed
- **055 Newton’s method** — the date and the exact form of Newton’s 1669 manuscript method, and the extent of Raphson’s and Simpson’s contributions, need primary-source checking
- **056 Integration by parts** — the attribution of the integrated form to Leibniz’s papers of the 1680s, and the date at which the name entered English usage, await a check against the recorded works
- **057 Change of variables and Jacobians** — the date of Jacobi’s memoir on functional determinants and the earlier use of substitutions in Euler’s calculus texts await a check against the recorded works
- **058 L’Hôpital’s rule** — the terms of the 1694 arrangement between l’Hôpital and Johann Bernoulli, and the date of Cauchy’s proof, await a check against the recorded works
- **059 Riemann integral** — the dates of Cauchy’s 1823 Résumé, Riemann’s 1854 lecture and its 1867 publication, and Darboux’s 1875 memoir await a check against the recorded works
- **060 Lebesgue integral** — the relation between Lebesgue’s 1902 thesis and earlier range-partitioning arguments awaits a check against the recorded works
- **061 Dominated convergence theorem** — the claim that uniform integrability is the standard martingale hypothesis needs a probability source
- **062 Gamma function** — the last step of the half-integer evaluation cites the Gaussian integral without deriving it
- **062 Gamma function** — the uniqueness claim rests on the Bohr–Mollerup theorem, whose original statement and date are not yet checked
- **063 Stirling’s approximation** — the claim that the constant cannot be reached by Euler–Maclaurin is stated as a sketch and needs a review by an analyst
- **063 Stirling’s approximation** — the dates and publication details of De Moivre’s and Stirling’s treatises need primary sources before the priority discussion can be published
- **063 Stirling’s approximation** — the entropy connection states the multinomial-to-entropy step without deriving the normalisation
- **064 Basel problem** — the coprime-density claim is stated in the sense of natural density and needs that qualification to be reviewed
- **064 Basel problem** — the dates and publication details for Mengoli, the Bernoulli treatise and Euler’s 1735 announcement need primary sources
- **064 Basel problem** — the sine product is used without justifying the passage from a finite to an infinite product, which is the step Euler himself did not supply
- **065 The imaginary unit** — the Cardano, Bombelli, Descartes, Euler and Gauss dates are the conventional account and need primary-source verification
- **065 The imaginary unit** — the claim that no route through real radicals can solve an irreducible cubic needs a citation to its nineteenth-century proof
- **065 The imaginary unit** — the demonstration needs independent checking of the sign convention in Cardano's formula
- **066 Euler’s formula** — the Leibniz and Bernoulli positions and the 1748 and 1749 publication dates need primary-source checking
- **066 Euler’s formula** — the impedance and quantum examples are stated without derivation and need a physics review
- **067 Euler’s identity** — 'five fundamental constants' is rhetorical: 1 and 0 are identities, not measured constants. The text says so explicitly; check the author is content with that correction
- **067 Euler’s identity** — the Peirce quotation is reported at second hand and needs a primary source before publication
- **068 Polar representation** — the Wessel, Argand and Gauss priority dates need checking against primary sources
- **069 De Moivre’s theorem** — the 1707 and 1730 publication details and the attribution to De Moivre need checking against primary sources
- **069 De Moivre’s theorem** — the Chebyshev approximation remark needs a numerical-analysis review to confirm the error-spreading claim
- **070 Roots of unity** — the Gauss and Wantzel attributions and the 1801 and 1837 dates need primary-source checking
- **070 Roots of unity** — the claim about Kummer's use of cyclotomic fields is stated without a citation and needs a number-theory review
- **071 Complex logarithm** — the Euler and Riemann attributions and their publication dates need primary-source checking
- **071 Complex logarithm** — the claim that no continuous logarithm exists on the punctured plane rests on the loop integral and needs a topology review note
- **072 Cauchy–Riemann equations** — the converse direction is stated with its standard continuity hypothesis and is not proved in full here
- **072 Cauchy–Riemann equations** — the harmonic-conjugate claim in the significance section needs an independent analysis review
- **072 Cauchy–Riemann equations** — the relative priority of d’Alembert, Euler, Cauchy and Riemann needs checking against primary sources
- **073 Cauchy integral theorem** — Cauchy’s exact publication sequence needs checking against primary sources
- **073 Cauchy integral theorem** — the multiply connected version is stated without a diagram or a full proof
- **073 Cauchy integral theorem** — the proof given is the Green’s theorem route, which assumes continuous partial derivatives; Goursat’s removal of that hypothesis is described but not proved
- **074 Cauchy integral formula** — the Taylor expansion is described rather than derived term by term
- **074 Cauchy integral formula** — the differentiation-under-the-integral step needs a formal justification that the entry only sketches
- **075 Liouville’s theorem** — the attribution to Liouville rests on lecture use rather than a publication and needs a source check
- **075 Liouville’s theorem** — the fundamental theorem of algebra argument needs independent review for the multiplicity step
- **075 Liouville’s theorem** — the proof uses the differentiation formula without deriving it, and the passage from zero derivative everywhere to constancy is asserted for a connected domain
- **076 Residue theorem** — the Laurent expansion is used without being derived from the integral formula
- **076 Residue theorem** — the deformation argument is described geometrically and needs a formal proof for contours that wind more than once
- **076 Residue theorem** — the residue formula for a pole of order m is stated without proof
- **077 Argument principle** — Rouché’s theorem is stated as a corollary and not proved in full
- **077 Argument principle** — no single date is recorded here: the principle is Cauchy's geometric reading of the residue calculus, and the entry dates Rouché’s test to the 1860s without claiming a first statement of the principle itself
- **077 Argument principle** — the Nyquist application is described in outline and needs an engineering review before publication
- **077 Argument principle** — the argument is treated as a continuous function along the contour without a formal construction
- **078 Riemann mapping theorem** — the Joukowski map’s role in aerofoil theory awaits a check against the recorded works before the attribution is treated as settled
- **078 Riemann mapping theorem** — the attribution of the first complete proof needs primary sources; Osgood, Carathéodory and Koebe are all candidates depending on how completeness is judged
- **078 Riemann mapping theorem** — the extremal argument in the insight section is a sketch and needs independent review, especially the derivative factor that forces surjectivity
- **079 Analytic continuation** — the claim about analyticity in the S-matrix programme is a heuristic, not a theorem, and needs a source before it is stated more strongly
- **079 Analytic continuation** — the natural-boundary argument in the demonstration is a sketch and needs independent review
- **080 Picard’s theorem** — the Nevanlinna defect statement is compressed and needs a specialist check before it is treated as more than a pointer
- **080 Picard’s theorem** — the publication details of Picard’s two 1879 notes and the 1880 memoir need primary sources; only the year and journal are asserted here
- **081 Modular arithmetic** — the ISBN-10 check-digit weights and its error-detecting claims need a standards reference
- **081 Modular arithmetic** — the attribution of the congruence notation to the Disquisitiones of 1801 needs its recorded source checked
- **082 Fermat’s little theorem** — Fermat’s 1640 letter to Frénicle de Bessy and Euler’s 1736 proof await a check against the recorded works before the priority account can stand
- **082 Fermat’s little theorem** — the claims that 341 is the smallest base-2 pseudoprime and that 561 is the smallest Carmichael number need a checked source
- **083 Euler’s theorem** — the claim that some RSA implementations use the Carmichael exponent rather than phi needs a standards reference
- **084 Chinese remainder theorem** — the date of the Sunzi Suanjing and the attribution of the general algorithm to Qin Jiushao need sinological sources
- **084 Chinese remainder theorem** — the estimate that recombination is about four times faster for RSA decryption needs a measured reference
- **085 Wilson’s theorem** — the list of known Wilson primes needs a checked computational source and a stated search bound
- **086 Quadratic reciprocity** — the count of Gauss’s published proofs is usually given as six and should be checked against the collected works
- **086 Quadratic reciprocity** — the dates of Legendre’s 1785 statement and Gauss’s 1796 proof await a check against the recorded works
- **087 Pell’s equation** — the attribution to Brahmagupta, Bhāskara II and the Euler–Pell naming tradition rests on secondary sources that are not yet recorded in research/references.bib
- **087 Pell’s equation** — the claim that Lagrange’s proof covers every positive nonsquare D needs checking against the original memoir
- **087 Pell’s equation** — the numerical claim about the continued fraction of √61 should be re-derived independently of the script used here
- **088 Continued fractions** — the attribution of the periodicity theorem to Lagrange needs checking against the original memoir
- **088 Continued fractions** — the claims about sixteenth-century root extraction and Huygens’s gear train rest on secondary sources not yet recorded in research/references.bib
- **088 Continued fractions** — the numerical values for the convergents of π and of √2 should be recomputed independently of the script used here
- **089 Dirichlet’s theorem** — the 1837 date and the description of Dirichlet’s introduction of characters rest on secondary sources not yet recorded in research/references.bib
- **089 Dirichlet’s theorem** — the prime counts modulo four at each range should be recomputed independently of the script used here
- **089 Dirichlet’s theorem** — the statement that the case of modulus four can be settled elementarily needs checking against a standard textbook treatment
- **090 Euler product for the zeta function** — the 1737 publication date and the description of Euler’s use of the identity rest on secondary sources not yet recorded in research/references.bib
- **090 Euler product for the zeta function** — the appeal to Mertens’ theorem and its constant needs its recorded source checked before publication
- **090 Euler product for the zeta function** — the numerical values for the partial product and for the sum of reciprocal primes should be recomputed independently of the script used here
- **091 Riemann zeta functional equation** — the attribution of an earlier form of the relation to Euler rests on secondary sources not yet recorded in research/references.bib
- **091 Riemann zeta functional equation** — the numerical value of the first zero and the computed size of zeta there should be re-derived independently of the script used here
- **092 Prime number theorem** — the attributions to Legendre, Gauss, Chebyshev, Hadamard, de la Vallée Poussin, Erdős and Selberg rest on secondary sources not yet recorded in research/references.bib
- **092 Prime number theorem** — the numerical table of prime counts should be recomputed independently of the script used here
- **093 Riemann hypothesis** — an independent number-theory review is required for the explicit-formula discussion
- **094 Fermat’s Last Theorem** — the descent for n = 4 is a proof sketch; its coprimality and parity steps need independent checking
- **095 Modularity theorem** — the conductor and discriminant of the example curve need checking against a curated elliptic-curve database
- **095 Modularity theorem** — the point counts and eta-product coefficients in the demonstration were computed during this edit and need independent re-derivation
- **096 Ramanujan partition congruences** — the 1919 paper, Dyson’s rank and the 1954 proof await a check against the recorded works and independent date checks
- **096 Ramanujan partition congruences** — the eta-product identity is used as a lemma and needs its own proof checked
- **098 Vector spaces and bases** — the Hamel basis example needs its recorded source checked before it is treated as settled
- **098 Vector spaces and bases** — the attribution of the axiomatic definition to Grassmann, Peano and their successors needs primary-source checking
- **099 Rank–nullity theorem** — a precise first attribution of the theorem needs checking against nineteenth- and twentieth-century sources
- **100 Determinant** — the attribution of the earliest work on elimination expressions to Leibniz and Seki Takakazu awaits a check against the recorded works before it can advance
- **100 Determinant** — the numerical remark about small determinants and conditioning needs review by a numerical analyst
- **101 Cramer’s rule** — the cost comparison with elimination should be checked against a numerical linear algebra reference
- **101 Cramer’s rule** — the finite-field remark in the significance section needs a review by an algebraist
- **101 Cramer’s rule** — the priority question between Cramer and Maclaurin awaits a check against the recorded works for both treatises before it can advance
- **102 Eigenvalue equation** — the attribution of the term Eigenwert to Hilbert awaits a check against the recorded works before it can advance
- **102 Eigenvalue equation** — the claim that Cauchy treated the symmetric case in 1829 needs a primary source check
- **102 Eigenvalue equation** — the stability and decoupling remarks in the significance section need review by a differential equations specialist
- **103 Spectral theorem** — the attributions to Cauchy in 1829 and Hermite in 1855 need primary-source checking
- **104 Gram–Schmidt process** — the attributions to Gram in 1883 and Schmidt in 1907, and the earlier appearances in Laplace and Cauchy, need primary-source checking
- **104 Gram–Schmidt process** — the numerical stability remark about classical and modified Gram–Schmidt needs its recorded source checked
- **105 LU decomposition** — the attribution to Turing in 1948 and the Doolittle and Crout variants await a check against the recorded works
- **106 QR decomposition** — the attribution of the orthogonalisation to Gram, Schmidt, Laplace and Cauchy needs primary-source checking
- **106 QR decomposition** — the claims about Householder reflexions, the 1961 QR algorithm and floating-point behaviour need independent numerical review
- **107 Cholesky decomposition** — the account of Cholesky’s career and the 1924 publication needs a primary source
- **107 Cholesky decomposition** — the flop counts and the backward-stability claim need independent numerical review
- **109 Principal component analysis** — Pearson’s 1901 paper and Hotelling’s 1933 paper need to be checked before the discovery section is final
- **109 Principal component analysis** — the statistical reading needs review by a statistician, since the entry proves a theorem about a matrix and not a claim about a population
- **110 Matrix exponential** — the account of scaling and squaring, and the claim about which methods fail, need independent numerical review
- **111 Cayley–Hamilton theorem** — Cayley’s 1858 statement and Frobenius’s 1878 proof need primary-source checks
- **112 Perron–Frobenius theorem** — Perron’s 1907 paper and Frobenius’s 1912 paper have not yet been checked
- **112 Perron–Frobenius theorem** — the PageRank and demographic applications need sources before they are stated as anything more than instances
- **113 Group axioms** — the Cayley, von Dyck, Weber and Huntington attributions need checking against primary sources
- **113 Group axioms** — the four clauses are shown not to be independent, but a separate independence proof for each clause is not given
- **114 Lagrange’s theorem** — the exact statement and wording of Lagrange’s 1770–71 result need checking against the memoir
- **114 Lagrange’s theorem** — the index-two normality argument is sketched rather than written out in full
- **115 Cayley’s theorem** — the claim that the minimal faithful degree is a genuine invariant is asserted without proof
- **115 Cayley’s theorem** — the exact wording of Cayley’s 1854 statement needs checking against the paper
- **116 Orbit–stabiliser theorem** — no paper is recorded for this theorem: the entry says it is the meeting point of coset decomposition and group actions, so a first statement cannot be attributed to one date
- **116 Orbit–stabiliser theorem** — the absence of a single originating paper is stated but not documented
- **116 Orbit–stabiliser theorem** — the body-diagonal stabiliser is described in words and checked by computation, not proved geometrically
- **117 Class equation** — the 1897 and 1904 Burnside attributions need checking against the printed sources
- **117 Class equation** — the classification of groups of order p cubed is quoted, not proved
- **118 Sylow theorems** — the 1872 date and the scope of Sylow’s original statements need checking against the paper
- **118 Sylow theorems** — the Frobenius and Wielandt attributions for later proofs are not documented
- **119 First isomorphism theorem** — the attribution to Noether and the route through van der Waerden need checking against the primary papers
- **119 First isomorphism theorem** — the claim that the numbering of the isomorphism theorems varies between textbooks is stated from memory and needs a survey of editions
- **120 Quotient groups** — the attribution to Hölder needs checking against his papers on groups of small order
- **120 Quotient groups** — the claim that Galois used a decomposition into cosets of a distinguished subgroup needs a primary-source check
- **121 Rings and ideals** — the 1871 date for Dedekind’s ideals and the relation to Kummer’s ideal numbers need checking against the sources
- **121 Rings and ideals** — the irreducibility argument in the demonstration is written for one ring only and needs independent review
- **122 Finite fields** — the 1830 date for Galois and the 1893 attribution to Moore need checking against the original memoirs
- **122 Finite fields** — the description of the field with four elements omits a full multiplication table and needs independent review
- **123 Fundamental theorem of finite abelian groups** — the 1878 attribution to Frobenius and Stickelberger and the earlier work of Kronecker need checking against the papers
- **124 Galois theory** — the 1831 memoir, its rejection and its 1846 publication need checking against the sources
- **124 Galois theory** — the claim that x to the fifth minus x minus one has Galois group the symmetric group is standard but unproved here
- **125 Abel–Ruffini theorem** — Hermite’s 1858 elliptic-function solution is named without a recorded source
- **125 Abel–Ruffini theorem** — the claim that the general quintic has Galois group S5 is asserted as standard; a reviewer should confirm the fixed-field argument sketched in the demonstration
- **125 Abel–Ruffini theorem** — the extent of the gap in Ruffini’s 1799 argument, and its priority relation to Abel’s 1824 memoir, need checking against the originals
- **126 Representation theory** — the Frobenius, Burnside and Dedekind attributions, and the claim about the word Darstellung, need checking against the recorded works
- **126 Representation theory** — the chemical and particle-physics examples are named without sources
- **126 Representation theory** — the statement that two representations of a finite group with the same character are isomorphic is used without proof and needs the orthogonality relations
- **127 Lie groups and Lie algebras** — the attributions to Lie, Killing and Cartan, and Cartan’s 1894 thesis date, need checking against the recorded works
- **127 Lie groups and Lie algebras** — the collapse of the exponential series for J3 is argued from J3 cubed equals minus J3 and checked at one angle; a reviewer should confirm the series manipulation
- **127 Lie groups and Lie algebras** — the physics statements about gauge fields and the Standard Model are summaries without sources
- **128 Yoneda lemma** — an independent category-theory review is required for the covariant and contravariant terminology
- **129 Euler characteristic** — the cell counts given for the torus, the Klein bottle and the projective plane need a reviewer’s check against standard cell structures
- **130 Gauss’s Theorema Egregium** — the date and title of Gauss’s memoir, and the transmission of the theorem into Riemannian geometry, await a check against the recorded works
- **130 Gauss’s Theorema Egregium** — the derivation of the area formula for a geodesic disc is quoted to leading order and needs a reviewer’s check
- **130 Gauss’s Theorema Egregium** — the worked example omits the Christoffel symbol calculation that produces the curvature formula
- **131 Gauss–Bonnet theorem** — the attribution of the geodesic-triangle case to Gauss and of the boundary extension to Bonnet await a check against the recorded works
- **131 Gauss–Bonnet theorem** — the curvature formula for the standard torus is quoted without deriving it from the metric
- **131 Gauss–Bonnet theorem** — the derivation of the defect identity from a triangulation is a sketch and needs a reviewer to check the cancellation
- **132 Jordan curve theorem** — Jordan’s proof, its gap and the later rigorous proofs await a check against the recorded works and a defensible attribution sequence
- **132 Jordan curve theorem** — the Alexander horned sphere example needs a source and a figure before publication
- **132 Jordan curve theorem** — the claim that a Jordan curve may enclose a region of positive area is stated without a reference or an example
- **133 Brouwer fixed-point theorem** — the appeal to homology in the insight section is a sketch and needs a reviewer to check the degree argument
- **133 Brouwer fixed-point theorem** — the claim that any compact convex body may replace the ball needs a stated homeomorphism argument
- **133 Brouwer fixed-point theorem** — the date and publication of Brouwer’s paper, and the earlier special cases, await a check against the recorded works
- **134 Borsuk–Ulam theorem** — Borsuk’s paper and its exact statement await a check against the recorded works, and so do the equivalences with the ham sandwich and covering theorems
- **134 Borsuk–Ulam theorem** — the cohomology argument in the insight section is a sketch and needs a reviewer to check the coefficient field and the injection claim
- **134 Borsuk–Ulam theorem** — the ham sandwich derivation asserts continuity of the bisecting line and needs a proof or a reference
- **135 Hairy-ball theorem** — the attribution of the index-sum theorem to Hopf, and its relation to Poincaré’s earlier index theory for planar flows, await a check against the recorded works
- **135 Hairy-ball theorem** — the origin and first appearance of the name hairy-ball theorem are not established here
- **136 Invariance of domain** — the date, journal and exact argument of Brouwer’s 1912 paper await a check against the recorded works before the historical claims can stand
- **136 Invariance of domain** — the dispute with Lebesgue over invariance of dimension is summarised from memory and needs a primary or reliable secondary source
- **137 Fundamental group** — the attribution of the undecidability of the word problem is stated without a source and needs checking
- **137 Fundamental group** — the date and content of Poincaré’s 1895 memoir, and the prior role of monodromy, await a check against the recorded works
- **138 Homology** — the attribution of the group formulation to Noether and the dates of Poincaré’s supplements await a check against the sources the entry names
- **138 Homology** — the claim that simplicial, singular and cellular homology agree is stated from the axiomatic literature and needs a citation
- **139 Cohomology** — the attributions for the cup product to Alexander and to Kolmogorov, and the dates of Čech and de Rham, await a check against the recorded works
- **139 Cohomology** — the claim that the cohomology ring of the projective plane over two elements is a truncated polynomial ring is stated from the standard computation and needs a citation
- **140 Poincaré duality** — the attribution of the cap product formulation to Lefschetz is stated without a source and needs checking
- **140 Poincaré duality** — the dates and the sequence of Poincaré’s papers, the error Heegaard found and the later repair await a check against the recorded works
- **141 Generalised Stokes theorem** — the partition-of-unity step in the proof sketch is asserted rather than carried out
- **141 Generalised Stokes theorem** — the transmission of the classical theorem through Thomson, Stokes and the 1854 examination needs nineteenth-century journal records before the account is final
- **142 Knot invariants** — the attribution of the knot tables to Tait and Little rests on secondary accounts and needs primary sources
- **142 Knot invariants** — the claim that the HOMFLY polynomial was found independently by several groups in the same year needs its recorded source checked
- **142 Knot invariants** — the status of the question whether the Jones polynomial detects the unknot should be rechecked before publication
- **143 Classification of surfaces** — the attribution of the orientable classification to Möbius and Jordan, and the non-orientable case to Klein, rests on secondary accounts and needs primary sources
- **143 Classification of surfaces** — the claim that the homeomorphism problem is undecidable for compact four-manifolds should be checked against Markov’s argument before publication
- **143 Classification of surfaces** — the induction in the insight section is a sketch; the existence lemma for a non-separating curve is asserted, not proved
- **144 Poincaré conjecture and Ricci flow** — the claim that geometrisation yields a complete classification of closed three-manifolds should be checked against the precise statement
- **144 Poincaré conjecture and Ricci flow** — the sequence from Poincaré’s 1904 complement through Smale, Freedman, Hamilton and Perelman awaits a check against the recorded works before the dates can stand
- **145 Kolmogorov probability axioms** — the Vitali argument that some subsets of the unit interval cannot be events is cited without its construction
- **145 Kolmogorov probability axioms** — the claim that a finitely additive uniform measure on the integers needs a choice principle should be checked by a set theorist
- **145 Kolmogorov probability axioms** — the relation between Kolmogorov’s 1933 monograph and earlier axiomatisations, including von Mises’s frequency theory, needs primary-source checking
- **146 Bayes’ theorem** — an independent probability review is required for the conditional-probability exposition
- **147 Law of total probability** — a probability review should confirm the treatment of the continuous conditioning case
- **147 Law of total probability** — no single date is recorded here: the rule predates its name, and the entry traces it through seventeenth- and eighteenth-century probability rather than to one publication
- **147 Law of total probability** — the claim that the label “law of total probability” is a twentieth-century textbook convenience is unchecked
- **147 Law of total probability** — the seventeenth- and eighteenth-century use of case decomposition needs primary sources before any attribution is stated
- **148 Tower property of expectation** — an independent probability review is required for the projection argument in the insight section
- **148 Tower property of expectation** — the account of Kolmogorov’s definition of conditional expectation through the Radon–Nikodym theorem needs checking against the 1933 text
- **148 Tower property of expectation** — the role of Doob’s 1940s papers in establishing the tower property as a standard tool awaits a check against the recorded works
- **149 Binomial distribution** — an independent probability review is required for the moment calculations
- **149 Binomial distribution** — the dates for Bernoulli’s Ars Conjectandi and de Moivre’s approximation await a check against the recorded works before they are stated as settled
- **150 Poisson distribution** — an independent probability review is required for the limit argument in the insight section
- **150 Poisson distribution** — the context of Poisson’s 1837 book and the later naming by Bortkiewicz in 1898 await a check against the recorded works
- **150 Poisson distribution** — the horse-kick dataset is cited as a standard illustration without its original table
- **151 Normal distribution** — an independent probability review is required for the polar-coordinate argument
- **151 Normal distribution** — the attributions to de Moivre, Laplace, Gauss and the later spread of the name normal await a check against the recorded works
- **151 Normal distribution** — the claim that the Gaussian is the only stable law with finite variance is stated without its proof
- **152 Law of large numbers** — the Bernoulli, Poisson, Chebyshev, Borel and Kolmogorov attributions rest on standard secondary accounts that have not yet been checked
- **153 Central limit theorem** — the characteristic-function argument is a sketch and needs a probabilist’s review before the entry advances
- **153 Central limit theorem** — the de Moivre, Laplace, Lyapunov, Lindeberg, Pólya and Berry–Esseen attributions rest on secondary accounts that have not yet been checked
- **154 Markov chains** — the Markov, Metropolis, Hastings and PageRank attributions rest on secondary accounts that have not yet been checked
- **154 Markov chains** — the transition-matrix algebra and the stationary equations need review by a probabilist, and the Perron–Frobenius argument is only named, not proved
- **155 Brownian motion** — the Brown, Bachelier, Einstein, Wiener, Itô and Black–Scholes attributions rest on secondary accounts that have not yet been checked
- **155 Brownian motion** — the claim that Brownian paths have infinite variation is asserted from the divergence of the expected variation, not proved path by path
- **156 Jensen’s inequality** — the equality conditions are stated informally and need a measure-theoretic check, including the case where the expectation is infinite
- **157 Markov’s inequality** — the Markov, Chebyshev, Bienaymé and Erdős attributions rest on secondary accounts that have not yet been checked
- **157 Markov’s inequality** — the sharpness argument is stated for two-point laws only and needs a general tightness statement reviewed
- **158 Chebyshev’s inequality** — the claim that Chebyshev wrote the 1867 paper to prove a limit theorem for averages needs verification against the original text
- **158 Chebyshev’s inequality** — the one-sided Cantelli refinement is quoted without a citation to its source
- **158 Chebyshev’s inequality** — the priority question between Bienaymé in 1853 and Chebyshev in 1867 needs primary-source checking before the discovery section can be treated as settled
- **159 Chernoff bounds** — Hoeffding’s bounded-variable corollary is quoted without a source and its constant needs checking
- **159 Chernoff bounds** — the attribution to Chernoff in 1952, and the earlier appearance of the same argument in Lundberg and Cramér, rest on secondary accounts and await a check against the recorded works
- **160 Fisher information and Cramér–Rao bound** — the priority claims for Fisher in 1922, Rao in 1945 and Cramér in 1946 await a check against the recorded works before the discovery section can be treated as settled
- **160 Fisher information and Cramér–Rao bound** — the uniform-distribution counterexample needs checking against the standard treatment of non-regular models
- **161 Shannon entropy** — the 1948 paper, Hartley’s earlier proposal and the naming of the quantity await a check against the recorded works before this account can be treated as final
- **161 Shannon entropy** — the claim that Shannon’s requirements determine the formula needs an independent check against the appendix in which he argues it
- **162 Mutual information** — the 1948 and 1949 papers and the later reformulation as a divergence await a check against the recorded works before this account can be treated as final
- **162 Mutual information** — the claim that the plug-in estimator is biased upward needs an independent statistical check
- **163 Kullback–Leibler divergence** — the 1951 paper, the earlier uses in coding arguments and in Jeffreys’s work await a check against the recorded works before this account can be treated as final
- **163 Kullback–Leibler divergence** — the account of how the two directions of the divergence behave in variational approximation needs an independent check
- **164 Shannon source-coding theorem** — the 1948 and 1952 papers and the later arithmetic-coding literature await a check against the recorded works before this account can be treated as final
- **164 Shannon source-coding theorem** — the Huffman lengths and block-code figures were computed here and need an independent check
- **165 Shannon channel-capacity theorem** — the 1948 and 1949 papers and the exact provenance of the band-limited formula await a check against the recorded works before this account can be treated as final
- **165 Shannon channel-capacity theorem** — the sphere-packing argument is a heuristic sketch and needs an independent check against a rigorous converse
- **166 Nyquist–Shannon sampling theorem** — the 1928, 1933, 1949 and earlier interpolation sources await a check against the recorded works before this account can be treated as final
- **166 Nyquist–Shannon sampling theorem** — the reconstruction figures were computed here by truncating a sinc series and need an independent check
- **167 Fourier transform** — the dates and the account of Lagrange’s objection follow conventional secondary summaries and need checking against the 1807 memoir and the 1822 book
- **167 Fourier transform** — the statement about convergence at a jump discontinuity needs independent analysis review
- **168 Convolution theorem** — the variance-addition check in the demonstration needs an independent probability review for its framing
- **169 Fast Fourier transform** — the claims about Gauss, Runge and Danielson–Lanczos rest on secondary summaries and have not been checked against the recorded works
- **169 Fast Fourier transform** — the operation counts follow one stated convention and need checking against a standard reference
- **170 Turing machine** — the details of Turing’s 1936 paper and of Post’s independent model come from secondary summaries and have not been checked against the recorded works
- **171 Church–Turing thesis** — an independent computability-theory review is required for the distinction between the thesis and physical-computation claims
- **172 Halting problem** — the account of Turing’s 1936 proof, including his term circular machine, needs primary-source checking
- **173 Gödel’s first incompleteness theorem** — the 1931 publication details, Rosser’s 1936 strengthening and Gentzen’s consistency proof need primary-source checking
- **173 Gödel’s first incompleteness theorem** — the statement that G is true in the standard model needs a model-theory review for its precise formulation
- **174 Gödel’s second incompleteness theorem** — the claim that set theory proves the consistency of arithmetic needs a precise statement of the metatheory and a model-theory review
- **174 Gödel’s second incompleteness theorem** — the sketch of Gödel’s 1931 statement of the second theorem, and the exact form of his derivability assumptions, need primary-source checking
- **175 Kolmogorov complexity** — the attribution of the definition to Solomonoff, Kolmogorov and Chaitin, and the relation between their formulations, need primary-source checking
- **176 P versus NP** — the 1956 Gödel letter, its exact wording and its relation to the later formulation need primary-source checking
- **177 Picard–Lindelöf theorem** — the Cauchy, Lipschitz, Picard, Lindelöf and Banach attributions and their dates need primary-source verification
- **178 Laplace transform** — the Laplace and Heaviside attributions and the dates of the operational calculus await a check against the recorded works
- **178 Laplace transform** — the convergence condition is stated only for exponentially bounded signals and needs a fuller review
- **179 Sturm–Liouville theory** — the 1836 Sturm and Liouville papers and their relation to Fourier’s earlier work need primary-source checks
- **179 Sturm–Liouville theory** — the zero-count statement attributed to Sturm needs its hypotheses stated precisely
- **180 Green’s functions** — the distributional reading of the delta source needs review by a mathematician working with distributions
- **181 Laplace equation** — the eighteenth-century origin of the equation and the attribution of the mean value property to Gauss need primary-source checks
- **182 Poisson equation** — Poisson’s original memoir and its relation to Gauss’s flux law await a check against the recorded works
- **182 Poisson equation** — the sign conventions for gravitational and electrostatic potentials are stated but need a physics review
- **183 Heat equation** — the attribution of the 1807 memoir and the 1822 book awaits a check against the recorded works and a check against Fourier’s own text
- **183 Heat equation** — the decay times assume a constant diffusivity for copper, which holds only over a limited temperature range
- **184 Wave equation** — the date and content of d’Alembert’s 1747 memoir and the subsequent priority dispute await a check against the recorded works
- **184 Wave equation** — the small-amplitude derivation from tension and linear density is asserted, not carried out
- **185 Navier–Stokes equations** — the claim that smooth three-dimensional solutions are not known to exist should be checked against the current statement of the prize problem
- **185 Navier–Stokes equations** — the dates for Navier’s and Stokes’s derivations await a check against the recorded works before they are published
- **186 Reaction–diffusion equations** — the 1952 paper’s exact title, journal and the 1990 experimental report await a check against the recorded works
- **186 Reaction–diffusion equations** — the two-species demonstration is a linearised calculation and does not show that the nonlinear system settles into a pattern
- **187 Logistic map** — the attribution of the 1976 paper and the earlier enumeration of cycles awaits a check against the recorded works
- **187 Logistic map** — the numerical Lyapunov exponent was computed here by direct iteration and needs independent reproduction
- **188 Lorenz equations** — the Lyapunov exponent quoted here was computed by the author and needs independent reproduction
- **189 Lyapunov exponent** — the attribution of the 1968 multiplicative ergodic theorem rests on the standard secondary literature and needs a primary check
- **189 Lyapunov exponent** — the numerical value for the Lorenz system is an estimate from the classical parameters and is not recomputed here
- **190 Feigenbaum universality** — the delta values and the comparison between the logistic and sine cascades were computed here, but the claims about convecting helium await a check against the recorded works
- **190 Feigenbaum universality** — the status of Lanford’s proof and the exact scope of Feigenbaum’s 1978 result need primary checks
- **191 Mandelbrot set** — the attribution of the earliest computer pictures needs a primary check; the claims about Douady, Hubbard and Shishikura await a check against the recorded works
- **191 Mandelbrot set** — the current status of the MLC conjecture needs checking against the latest literature before the entry advances
- **192 KAM theorem** — the claim about plasma and accelerator applications is stated generally and needs a specific, checkable source
- **192 KAM theorem** — the measure estimates for the Diophantine set were computed here, but the historical attributions to Kolmogorov, Arnold and Moser await a check against the recorded works
- **193 Newton’s second law** — the attribution of the algebraic form to Euler’s Mechanica of 1736 needs its recorded source checked and a check against the original text
- **193 Newton’s second law** — the paraphrase of Newton’s second law should be compared with the 1687 Latin and a published translation before publication
- **194 Newton’s universal gravitation** — the claim that Newton delayed publication over a wrong figure for the Earth’s radius is traditional and needs a primary source
- **194 Newton’s universal gravitation** — the priority dispute with Hooke needs its recorded source checked and a reading of the relevant correspondence before the discovery section can be treated as settled
- **195 Kepler’s third law** — the numerical constants for the Earth, Mars and the Moon come from standard tables and have not been checked against a recorded source
- **196 Conservation of energy** — the remark about energy in a general curved spacetime needs a relativity review before the entry advances
- **197 Conservation of momentum** — the attributions to Descartes and Huygens rest on standard secondary accounts and need primary sources
- **197 Conservation of momentum** — the claim that field momentum restores the balance needs review by a mathematical physicist
- **198 Conservation of angular momentum** — no single date is recorded here: conservation of angular momentum appears geometrically in Newton's Principia and as Noether's 1918 theorem, and the entry claims neither as the first statement
- **198 Conservation of angular momentum** — the attribution of the vector formulation to eighteenth-century rigid-body mechanics awaits a check against the sources the entry names and a check of the primary texts
- **198 Conservation of angular momentum** — the claim that internal torques cancel needs a careful statement of the strong form of Newton’s third law, which the entry currently assumes
- **199 Principle of least action** — the historical relation between Maupertuis’s quantity and the modern Lagrangian awaits a check against the recorded works, since the two actions are different objects
- **199 Principle of least action** — the theological framing of Maupertuis’s principle is asserted in general terms and needs a citable source
- **200 Euler–Lagrange equation** — the claim that the Mécanique analytique contains no diagrams should be checked against a printed copy
- **200 Euler–Lagrange equation** — the division of credit between Euler’s 1744 treatise and Lagrange’s later work awaits a check against the recorded works and a reading of the originals
- **201 Hamilton’s equations** — the attribution of the term symplectic to twentieth-century geometry needs a citable source
- **202 Noether’s theorem** — an independent mathematical-physics review is required for the assumptions and field-theory terminology
- **203 Maxwell’s equations** — the priority of the displacement current and of the four-equation vector form is stated here only in outline
- **203 Maxwell’s equations** — the relation between Maxwell’s original quaternion formulation and the modern vector form needs primary-source checking
- **203 Maxwell’s equations** — the sign conventions and unit system are stated for SI; Gaussian-unit forms differ
- **204 Gauss’s law** — the equivalence of the flux law with Coulomb’s law for static fields is asserted, not proved in full
- **204 Gauss’s law** — the priority between Cavendish, Coulomb and Gauss needs primary-source checking
- **205 Faraday’s law** — the priority between Faraday and Henry needs primary-source checking
- **205 Faraday’s law** — the rotating-coil formula quoted in the significance is stated without derivation
- **205 Faraday’s law** — the treatment of motional versus transformer electromotive force is a sketch and needs a physicist’s review
- **206 Lorentz force** — relativistic corrections to the circular motion are mentioned but not calculated
- **206 Lorentz force** — the attribution of the force law to Lorentz rather than to Heaviside or others needs primary-source checking
- **206 Lorentz force** — the statement that the force follows from a Lagrangian is given without deriving the Euler–Lagrange equations
- **207 Bernoulli equation** — the attribution of the streamline integral to Bernoulli rather than to Euler needs primary-source checking
- **207 Bernoulli equation** — the claim that Bernoulli’s equation does not by itself explain aerodynamic lift is stated without a full aerodynamic argument
- **207 Bernoulli equation** — the derivation assumes constant density, which fails for gases above roughly a third of the speed of sound
- **208 Reynolds number** — the attribution and date of Reynolds’s pipe experiments need primary-source checking
- **208 Reynolds number** — the critical Reynolds number for pipe flow is quoted as a range and depends on disturbance level; it needs an engineering source
- **208 Reynolds number** — the dynamic-similarity argument omits surface roughness, compressibility and surface tension
- **209 Lorentz transformation** — the derivation sketch assumes that the coordinate map is linear without deriving that assumption from the two postulates
- **210 Spacetime interval** — the claim that Poincaré used x squared minus c squared t squared in 1905 needs a primary-source check
- **210 Spacetime interval** — the demonstration covers only boosts along one axis and should be checked for the general case
- **210 Spacetime interval** — the transition from the constant interval to a metric tensor is asserted rather than derived
- **211 Time dilation and length contraction** — the historical claims about FitzGerald, Lorentz, Ives and Stilwell, and the airborne-clock experiments need source records
- **211 Time dilation and length contraction** — the light-clock argument assumes a particular clock design and needs a remark on why the result is independent of the mechanism
- **211 Time dilation and length contraction** — the treatment of acceleration is confined to the statement that the travelling clock reads less, without integrating proper time
- **212 Mass–energy equivalence** — the claim about the proton mass budget needs a particle-physics review
- **212 Mass–energy equivalence** — the emission argument follows Einstein’s 1905 paper in outline but the exact wording and title translation need a source record
- **212 Mass–energy equivalence** — the numerical mass defect uses a round figure of 200 MeV per fission and should be checked against evaluated nuclear data
- **213 Relativistic energy–momentum relation** — the account of Dirac’s 1928 construction is a summary and needs a mathematical-physics review
- **213 Relativistic energy–momentum relation** — the claim that a neutrino is only approximately massless should be checked against current oscillation data
- **213 Relativistic energy–momentum relation** — the threshold discussion in the significance is qualitative and needs a worked collider example
- **214 Equivalence principle** — the historical discussion of Galileo and Eötvös needs primary and secondary sources before it can be trusted
- **214 Equivalence principle** — the light-deflection calculation is a heuristic order-of-magnitude argument and should be replaced or backed by a derivation
- **214 Equivalence principle** — the statement distinguishes the weak and strong forms only briefly and needs a review for the precise formulations
- **215 Geodesic equation** — the 1913 Einstein-Grossmann attribution and the 1938 Einstein-Infeld-Hoffmann argument need primary sources
- **215 Geodesic equation** — the Christoffel symbols for the two-sphere are quoted without showing every metric derivative
- **215 Geodesic equation** — the reduction from the full geodesic equation to Newtonian motion is checked for radial motion only
- **216 Einstein field equations** — the claim that six components propagate is stated without counting the constraints in detail
- **216 Einstein field equations** — the priority relation between Einstein’s November 1915 papers and Hilbert’s paper needs primary sources
- **216 Einstein field equations** — the weak-field reduction is carried out only for dust in the Newtonian gauge, not for a general source
- **217 Schwarzschild solution** — the closed-form value of the proper-distance integral is quoted numerically, not derived step by step
- **217 Schwarzschild solution** — the priority relation between Schwarzschild and Droste needs primary sources
- **218 Gravitational time dilation** — the 1907 and 1911 attributions to Einstein need primary sources
- **218 Gravitational time dilation** — the quoted laboratory and rocket measurements need their published uncertainties checked
- **218 Gravitational time dilation** — the satellite-navigation figures use a circular orbit and neglect eccentricity and Earth’s rotation
- **219 Gravitational waves** — the quoted detector and source parameters need checking against the published event catalogue
- **219 Gravitational waves** — the strain estimate uses an optimal-orientation prefactor and is accurate only to order of magnitude
- **220 Friedmann equations** — the age integral is evaluated numerically from the stated parameters, not from a closed-form solution
- **220 Friedmann equations** — the curvature bound quoted from cosmic microwave background data needs a current survey reference
- **221 Hubble–Lemaître law** — Lemaître’s 1927 estimate and the content of the 1931 English translation need primary-source checking before the discovery section is final
- **221 Hubble–Lemaître law** — the claim that the linear law is accurate to a few per cent between ten megaparsecs and a redshift of a tenth should be checked against a standard review
- **221 Hubble–Lemaître law** — the present disagreement between distance-ladder and microwave-background values of the expansion rate is quoted from memory and needs a current literature check
- **222 Cosmological constant** — the 1998 supernova results are cited from memory and await a check against the recorded works
- **222 Cosmological constant** — the numerical value of the constant is computed here from an assumed expansion rate and density fraction, not taken from a data release
- **222 Cosmological constant** — the remark usually translated as Einstein’s “biggest blunder” is second-hand and needs a primary source before it is quoted
- **223 Bekenstein–Hawking entropy** — Bekenstein’s and Hawking’s papers are cited from memory; the priority sequence and the wording of Bekenstein’s proposal need primary sources
- **223 Bekenstein–Hawking entropy** — the account of Hawking’s initial opposition to the entropy proposal rests on secondary reports and must be checked before publication
- **223 Bekenstein–Hawking entropy** — the claim that Strominger and Vafa reproduced the quarter exactly applies only to a class of extremal black holes and needs a precise statement
- **224 Hawking temperature** — Hawking’s 1974 and 1975 papers and the Euclidean argument of Gibbons and Hawking are cited from memory and have not been checked against the recorded works
- **224 Hawking temperature** — no observation of Hawking radiation exists; the entry must not be read as reporting a measured effect
- **224 Hawking temperature** — the numerical lifetime uses the blackbody approximation and omits greybody factors, which change it by factors of order unity
- **225 Planck relation** — the claim that Millikan’s photoelectric slope matched h needs its recorded source checked for the original papers
- **225 Planck relation** — the move from Planck’s formal energy elements to Einstein’s light quanta needs primary-source checking
- **226 de Broglie wavelength** — de Broglie’s 1924 thesis argument and Einstein’s endorsement need primary-source records
- **226 de Broglie wavelength** — the Davisson–Germer discovery route is often described as an accident and needs checking against the original papers
- **227 Schrödinger equation** — the Hamilton–Jacobi motivation is taken from secondary accounts and needs a primary-source record
- **227 Schrödinger equation** — the sequence and numbering of Schrödinger’s 1926 papers need checking against the originals
- **228 Born rule** — Born’s 1926 paper and the exact wording of the statistical interpretation need primary-source checking
- **229 Superposition principle** — the two-slit numbers are illustrative and are not tied to a specific published experiment
- **230 Heisenberg uncertainty principle** — Heisenberg’s 1927 argument and the separate proofs by Kennard and Weyl need primary-source records
- **230 Heisenberg uncertainty principle** — the account of error–disturbance relations is compressed and needs a quantum-optics review
- **231 Canonical commutation relation** — the attributions to Born, Jordan and Dirac rest on secondary accounts
- **231 Canonical commutation relation** — the derivation is checked only in the position representation, and the domain questions for unbounded operators need a functional-analysis review
- **232 Pauli exclusion principle** — the reproduction of the periodic table ignores the Madelung ordering rule, which needs its own treatment
- **232 Pauli exclusion principle** — the stability-of-matter and white-dwarf claims need a mathematical-physics and astrophysics review
- **233 Spin–statistics theorem** — the two-dimensional anyon exception and the fractional quantum Hall realisation need an independent check
- **234 Dirac equation** — the derivation of g equals two from the nonrelativistic limit is summarised rather than carried out
- **234 Dirac equation** — the natural-units convention and metric signature are stated in prose, because the expression itself does not encode them
- **235 Antimatter prediction** — the charge-conjugation identity is verified only in the standard representation of the gamma matrices
- **236 Feynman path integral** — the numerical examples use a free particle only and do not test an interacting theory
- **236 Feynman path integral** — the path-integral measure and the time-slicing limit are described informally and need a rigorous treatment
- **237 Bell’s theorem** — an independent quantum-foundations review is required for the assumptions behind the CHSH formulation
- **238 Yang–Mills theory** — the claim that Pauli reached a similar construction in unpublished work rests on second-hand accounts and needs a primary source
- **238 Yang–Mills theory** — the covariance check in the demonstration is a numerical test on a two-dimensional slice, not a general proof
- **238 Yang–Mills theory** — the one-loop running quoted here omits quark-threshold and two-loop corrections
- **239 Higgs mechanism** — attribution of the 1964 papers and the naming convention rests on secondary accounts
- **239 Higgs mechanism** — the metastability estimate depends on the top quark mass and on higher-order corrections not reviewed here
- **239 Higgs mechanism** — the numerical values in the demonstration are a reconstruction from measured masses, not a prediction, and scheme dependence of the couplings is not treated
- **240 Standard Model Lagrangian** — dates and attributions in the discovery section rest on secondary accounts
- **240 Standard Model Lagrangian** — the parameter count of nineteen excludes neutrino masses, which the minimal renormalisable Lagrangian cannot accommodate
- **240 Standard Model Lagrangian** — the unification calculation is one-loop and scheme-dependent, with two-loop and threshold corrections omitted
- **241 Ideal gas law** — the dates and attribution for the empirical gas laws have not yet been checked and a primary-source check
- **241 Ideal gas law** — the kinetic derivation assumes a cubical box and neglects molecular collisions, and needs a reviewer’s note on that simplification
- **242 First law of thermodynamics** — the attribution of the first law among Mayer, Joule and Helmholtz awaits a check against the recorded works and a primary-source check
- **242 First law of thermodynamics** — the sign convention used here is the physics convention and differs from most chemistry texts; a reviewer should confirm the entry states this clearly enough
- **243 Second law of thermodynamics** — the attribution of the entropy concept to Clausius and its relation to Carnot and Kelvin awaits a check against the recorded works and a primary-source check
- **243 Second law of thermodynamics** — the entry gives the law as a proposition and needs a reviewer to confirm that the statistical caveat is stated strongly enough
- **244 Boltzmann entropy** — the attribution of the constant and of the formula to Boltzmann and Planck awaits a check against the recorded works and a check of the primary papers
- **244 Boltzmann entropy** — the report that the formula is carved on Boltzmann’s tombstone needs a source before publication
- **245 Partition function** — the attribution of the letter Z and the term Zustandssumme to a particular author awaits a check against the recorded works
- **245 Partition function** — the derivation assumes weak coupling to a reservoir and needs a reviewer’s note on that idealisation
- **246 Gibbs free energy** — the priority and publication details of Gibbs’s free-energy work and of Helmholtz’s parallel treatment have not yet been checked
- **246 Gibbs free energy** — the thermochemical values for ice and for ATP hydrolysis are quoted from memory and need a source before publication
- **247 Stefan–Boltzmann law** — the 1879 and 1884 publications by Stefan and Boltzmann, and the earlier cooling data behind them, await a check against the recorded works before the attribution can be treated as settled
- **247 Stefan–Boltzmann law** — the numerical agreement between the calculated and measured constant should be checked against a stated CODATA release rather than asserted
- **248 Fluctuation–dissipation theorem** — the attributions to Einstein, Nyquist, Callen, Welton and Kubo await a check against the recorded works, and the precise division of credit between Nyquist and Johnson should be checked
- **248 Fluctuation–dissipation theorem** — the quantum form of the theorem is mentioned only in passing and needs review by a statistical physicist
- **249 Jarzynski equality** — the 1997 paper and the Crooks refinement await a check against the recorded works, and the single-molecule experiments that tested the equality should be named only once those records exist
- **249 Jarzynski equality** — the treatment of the bath coupling and the definition of work used here should be checked by a statistical physicist
- **250 Landauer’s principle** — the 1961 argument and Bennett’s 1982 reply await a check against the recorded works, and the current dispute over whether the principle is derived or assumed should be given a citation
- **250 Landauer’s principle** — the experimental tests of the bound on colloidal systems are referred to only generically and need named sources
- **251 Lotka–Volterra equations** — the 1925 and 1926 publications and the Adriatic fisheries motivation await a check against the recorded works before the historical account can be treated as final
- **251 Lotka–Volterra equations** — the claim that the neutral centre is non-generic should be checked against a text on planar dynamical systems
- **252 Price equation** — the 1970 publication and the relation to Robertson’s secondary theorem await a check against the recorded works
- **252 Price equation** — the claim that the identity carries no empirical content without a model for fitness and transmission needs an explicit citation in the philosophy of biology literature
- **253 Nash equilibrium** — refinements of the concept are named but not analysed, so the entry does not explain which equilibria survive mistakes or off-path play
- **253 Nash equilibrium** — the existence theorem is discussed only for finite games; infinite strategy spaces and their extra conditions are not treated
- **253 Nash equilibrium** — the historical dates and journals in the discovery section are standard but unchecked against research/references.bib
- **254 Black–Scholes equation** — the derivation is given for a European call with no dividends; American exercise, dividend yields and stochastic volatility are not treated
- **254 Black–Scholes equation** — the historical dates and journals in the discovery section are standard but unchecked against research/references.bib
- **254 Black–Scholes equation** — the numerical example was computed from the closed form and needs independent checking in math review
- **255 Holographic principle** — cosmological horizons, and the de Sitter case in particular, are named but not analysed
- **255 Holographic principle** — the numerical examples were computed from the constants quoted and need independent checking in math review
- **255 Holographic principle** — the principle is a conjecture in general; the entry argues for it from black-hole thermodynamics and does not present a proof
- **256 AdS/CFT correspondence** — no figure yet: a boundary-versus-bulk diagram would carry most of this entry’s argument
- **256 AdS/CFT correspondence** — parameter conventions differ between papers; the relations quoted here are stated up to conventional factors
- **256 AdS/CFT correspondence** — the duality is a conjecture; the text says so, but the strength of evidence should be reviewed before publication

## 4 · Boundary

This report touches nothing outside `build/`. The worklists it ranks are closed by the proposal in `docs/` (bulk work needs the author's approval, AGENTS.md §10); this report is the measurement that proposal acts on. The same command writes the two worksheets: `claim-check-register.md` (the Q2 register) and `spoken-review-order.md` (the Q4 hearing order). Regenerate with `make audit`.
