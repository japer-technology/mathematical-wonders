# Editorial audit

Generated 2026-11-27 by `python wonders.py audit` (tools/wonders/editorial_audit.py). Read-only: no entry, record or bibliography file was changed. The rules below are mechanical sieves; a pass is not editorial approval, and a flag is not a defect until a human reads it (AGENTS.md §4).

## Summary

| Check | Result |
|:--|--:|
| entries | 256 |
| dates backed by a key in research/references.bib | 256 of 256 |
| undated entries | 0 |
| chronology basis keys missing from the bibliography | 0 |
| display years absent from the entry body (traceability) | 0 |
| secondary dates (`also`) without a source | 33 across 30 entries |
| spoken descriptions present | 256 of 256 |
| spoken descriptions with a review status of `reviewed` | 0 of 256 |
| spoken length flags (band 10–50 words) | 0 |
| spoken formula-speak flags | 0 |
| spoken descriptions not engaging the display | 0 |
| recorded gaps | 988 items in 728 distinct phrasings |

## 1 · Date support

A date is **supported** when its record's chronology carries a `basis` that is a key in `research/references.bib` *and* its display year appears in the entry body (traceability). Anything else is worklist.

### 1a · Undated (need a date decision)

None.

### 1b · Dated without a source in the bibliography

None: every dated record keys its basis to `research/references.bib`.

### 1c · Secondary dates without a source

33 `also` items across 30 entries carry `basis: unverified` (an earlier publication, a rival attribution, a completion). Grouped by entry:

- **024 Catalan numbers** — 1 item(s) to source
- **027 Burnside’s lemma** — 1 item(s) to source
- **032 Four-colour theorem** — 1 item(s) to source
- **055 Newton’s method** — 1 item(s) to source
- **068 Polar representation** — 1 item(s) to source
- **091 Riemann zeta functional equation** — 1 item(s) to source
- **122 Finite fields** — 1 item(s) to source
- **147 Law of total probability** — 1 item(s) to source
- **155 Brownian motion** — 1 item(s) to source
- **160 Fisher information and Cramér–Rao bound** — 1 item(s) to source
- **166 Nyquist–Shannon sampling theorem** — 2 item(s) to source
- **173 Gödel’s first incompleteness theorem** — 1 item(s) to source
- **175 Kolmogorov complexity** — 1 item(s) to source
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
- **211 Time dilation and length contraction** — 1 item(s) to source
- **217 Schwarzschild solution** — 1 item(s) to source
- **233 Spin–statistics theorem** — 1 item(s) to source
- **235 Antimatter prediction** — 1 item(s) to source
- **239 Higgs mechanism** — 1 item(s) to source
- **241 Ideal gas law** — 1 item(s) to source
- **254 Black–Scholes equation** — 1 item(s) to source

### 1d · Traceability

Every display year appears in its entry body. No flags.

Note: 204 of 256 entries list no `sources` of their own; the record layer carries the bibliography keys. The standing gap “the sources behind the dating and attribution … have not yet been checked against them” is therefore record work, not entry work.

## 2 · Spoken descriptions

Rules, all mechanical:

1. **Present**: every entry displays an expression or proposition, so every entry needs a `spoken` description.
2. **Length**: between 10 and 50 words. Shorter is a candidate for under-description, longer for describing the entry rather than the display; the band is a sieve, not a quality gate.
3. **No formula-speak**: no TeX residue (`$`, `\`, braces, `^`, `_`) and no raw glyphs (∀ ∈ ⇒ π …). Spelled-out names (`pi`, `phi`, `n`) are correct spoken form.
4. **States what the figure shows**: shares at least one word with the display's own vocabulary — its symbol glosses, its named LaTeX commands, or multi-letter/numeric tokens of the expression. Zero overlap means the description may be about the entry, not the display.

### 2a · Missing

None.

### 2b · Length flags

None.

### 2c · Formula-speak

None found.

### 2d · Not engaging the display

None found.

Review status: 253 of 256 spoken descriptions are `status: auto` and none is `reviewed`, which is the same worklist the gaps record (family 2 in §3). The mechanical checks above are no substitute for that review.

## 3 · The recorded gaps, ranked

988 gap items recorded across 256 entries, in 728 distinct phrasings — the same obligation rephrased many ways. The standing worklists, ranked by entries affected:

| Rank | Worklist family | Entries | Items |
|--:|:--|--:|--:|
| 1 | spoken descriptions unreviewed | 254 | 254 |
| 2 | dating / attribution unchecked against sources | 202 | 202 |
| 3 | mathematical review outstanding | 35 | 35 |
| 4 | historical review outstanding | 24 | 24 |

The remaining 473 items are one-off, entry-specific gaps; they are named in §3b. The two dominant families are the sources-check (family 1) and the spoken review (family 2); the first is the date audit in §1, the second the mechanical checks in §2 — neither can be closed by automation.

### 3a · Per-entry backlog, ranked

One row per entry, ranked by open work: recorded gaps, plus an undated chronology, plus unsourced secondary dates, plus a missing or flagged spoken description. `Date` is blank when the chronology is sourced and dated; `Spoken` is `auto` for the unreviewed status every entry shares.

| Rank | Id | Title | Part | Gaps | Date | Also | Spoken |
|--:|:--|:--|:--|--:|:--|--:|:--|
| 1 | 233 | Spin–statistics theorem | XV | 6 |  | 1 | auto |
| 2 | 002 | Mathematical induction | I | 6 |  |  | auto |
| 3 | 017 | Quadratic formula | II | 6 |  |  | auto |
| 4 | 018 | Viète’s formulas | II | 6 |  |  | auto |
| 5 | 032 | Four-colour theorem | II | 5 |  | 1 | auto |
| 6 | 077 | Argument principle | V | 6 |  |  | auto |
| 7 | 122 | Finite fields | VIII | 5 |  | 1 | auto |
| 8 | 147 | Law of total probability | X | 5 |  | 1 | auto |
| 9 | 205 | Faraday’s law | XIII | 5 |  | 1 | auto |
| 10 | 209 | Lorentz transformation | XIV | 4 |  | 2 | auto |
| 11 | 211 | Time dilation and length contraction | XIV | 5 |  | 1 | auto |
| 12 | 234 | Dirac equation | XV | 6 |  |  | auto |
| 13 | 235 | Antimatter prediction | XV | 5 |  | 1 | auto |
| 14 | 238 | Yang–Mills theory | XV | 6 |  |  | auto |
| 15 | 001 | Peano axioms | I | 5 |  |  | auto |
| 16 | 003 | Positional number systems | I | 5 |  |  | auto |
| 17 | 006 | Euclid’s proof of infinitely many primes | I | 5 |  |  | auto |
| 18 | 008 | Arithmetic progressions | I | 5 |  |  | auto |
| 19 | 011 | Divergence of the harmonic series | I | 5 |  |  | auto |
| 20 | 015 | Golden ratio | I | 5 |  |  | auto |
| 21 | 024 | Catalan numbers | II | 4 |  | 1 | auto |
| 22 | 029 | Hall’s marriage theorem | II | 5 |  |  | auto |
| 23 | 040 | Pythagorean trigonometric identity | III | 5 |  |  | auto |
| 24 | 041 | Angle-addition formulas | III | 5 |  |  | auto |
| 25 | 042 | Spherical law of cosines | III | 5 |  |  | auto |
| 26 | 043 | Ceva’s theorem | III | 5 |  |  | auto |
| 27 | 045 | Pick’s theorem | III | 5 |  |  | auto |
| 28 | 049 | The limit | IV | 5 |  |  | auto |
| 29 | 061 | Dominated convergence theorem | IV | 5 |  |  | auto |
| 30 | 062 | Gamma function | IV | 5 |  |  | auto |
| 31 | 063 | Stirling’s approximation | IV | 5 |  |  | auto |
| 32 | 064 | Basel problem | IV | 5 |  |  | auto |
| 33 | 074 | Cauchy integral formula | V | 5 |  |  | auto |
| 34 | 076 | Residue theorem | V | 5 |  |  | auto |
| 35 | 078 | Riemann mapping theorem | V | 5 |  |  | auto |
| 36 | 079 | Analytic continuation | V | 5 |  |  | auto |
| 37 | 086 | Quadratic reciprocity | VI | 5 |  |  | auto |
| 38 | 091 | Riemann zeta functional equation | VI | 4 |  | 1 | auto |
| 39 | 100 | Determinant | VII | 5 |  |  | auto |
| 40 | 118 | Sylow theorems | VIII | 5 |  |  | auto |
| 41 | 130 | Gauss’s Theorema Egregium | IX | 5 |  |  | auto |
| 42 | 131 | Gauss–Bonnet theorem | IX | 5 |  |  | auto |
| 43 | 132 | Jordan curve theorem | IX | 5 |  |  | auto |
| 44 | 133 | Brouwer fixed-point theorem | IX | 5 |  |  | auto |
| 45 | 134 | Borsuk–Ulam theorem | IX | 5 |  |  | auto |
| 46 | 141 | Generalised Stokes theorem | IX | 5 |  |  | auto |
| 47 | 142 | Knot invariants | IX | 5 |  |  | auto |
| 48 | 143 | Classification of surfaces | IX | 5 |  |  | auto |
| 49 | 155 | Brownian motion | X | 4 |  | 1 | auto |
| 50 | 160 | Fisher information and Cramér–Rao bound | X | 4 |  | 1 | auto |
| 51 | 170 | Turing machine | XI | 5 |  |  | auto |
| 52 | 173 | Gödel’s first incompleteness theorem | XI | 4 |  | 1 | auto |
| 53 | 175 | Kolmogorov complexity | XI | 4 |  | 1 | auto |
| 54 | 176 | P versus NP | XI | 4 |  | 1 | auto |
| 55 | 179 | Sturm–Liouville theory | XII | 5 |  |  | auto |
| 56 | 194 | Newton’s universal gravitation | XIII | 4 |  | 1 | auto |
| 57 | 195 | Kepler’s third law | XIII | 5 |  |  | auto |
| 58 | 196 | Conservation of energy | XIII | 4 |  | 1 | auto |
| 59 | 202 | Noether’s theorem | XIII | 5 |  |  | auto |
| 60 | 203 | Maxwell’s equations | XIII | 5 |  |  | auto |
| 61 | 204 | Gauss’s law | XIII | 3 |  | 2 | auto |
| 62 | 206 | Lorentz force | XIII | 5 |  |  | auto |
| 63 | 207 | Bernoulli equation | XIII | 5 |  |  | auto |
| 64 | 212 | Mass–energy equivalence | XIV | 5 |  |  | auto |
| 65 | 214 | Equivalence principle | XIV | 5 |  |  | auto |
| 66 | 216 | Einstein field equations | XIV | 5 |  |  | auto |
| 67 | 217 | Schwarzschild solution | XIV | 4 |  | 1 | auto |
| 68 | 218 | Gravitational time dilation | XIV | 5 |  |  | auto |
| 69 | 222 | Cosmological constant | XIV | 5 |  |  | auto |
| 70 | 223 | Bekenstein–Hawking entropy | XIV | 5 |  |  | auto |
| 71 | 224 | Hawking temperature | XIV | 5 |  |  | auto |
| 72 | 226 | de Broglie wavelength | XV | 5 |  |  | auto |
| 73 | 229 | Superposition principle | XV | 5 |  |  | auto |
| 74 | 231 | Canonical commutation relation | XV | 5 |  |  | auto |
| 75 | 232 | Pauli exclusion principle | XV | 5 |  |  | auto |
| 76 | 237 | Bell’s theorem | XV | 5 |  |  | auto |
| 77 | 239 | Higgs mechanism | XV | 4 |  | 1 | auto |
| 78 | 240 | Standard Model Lagrangian | XV | 5 |  |  | auto |
| 79 | 241 | Ideal gas law | XVI | 4 |  | 1 | auto |
| 80 | 242 | First law of thermodynamics | XVI | 5 |  |  | auto |
| 81 | 245 | Partition function | XVI | 5 |  |  | auto |
| 82 | 255 | Holographic principle | XVI | 5 |  |  | auto |
| 83 | 256 | AdS/CFT correspondence | XVI | 5 |  |  | auto |
| 84 | 004 | Euclidean algorithm | I | 4 |  |  | auto |
| 85 | 005 | Fundamental theorem of arithmetic | I | 4 |  |  | auto |
| 86 | 007 | Irrationality of √2 | I | 4 |  |  | auto |
| 87 | 009 | Geometric progressions | I | 4 |  |  | auto |
| 88 | 010 | Infinite geometric series | I | 4 |  |  | auto |
| 89 | 012 | Binomial theorem | I | 4 |  |  | auto |
| 90 | 020 | Lagrange interpolation | II | 4 |  |  | auto |
| 91 | 023 | Inclusion–exclusion principle | II | 4 |  |  | auto |
| 92 | 026 | Möbius inversion | II | 4 |  |  | auto |
| 93 | 027 | Burnside’s lemma | II | 3 |  | 1 | auto |
| 94 | 028 | Pólya enumeration theorem | II | 4 |  |  | auto |
| 95 | 030 | Ramsey’s theorem | II | 4 |  |  | auto |
| 96 | 033 | Pythagorean theorem | III | 4 |  |  | auto |
| 97 | 036 | Law of cosines | III | 4 |  |  | auto |
| 98 | 039 | Circumference of a circle | III | 4 |  |  | auto |
| 99 | 044 | Menelaus’ theorem | III | 4 |  |  | auto |
| 100 | 046 | Descartes’ circle theorem | III | 4 |  |  | auto |
| 101 | 047 | Euler line | III | 4 |  |  | auto |
| 102 | 052 | Fundamental theorem of calculus | IV | 4 |  |  | auto |
| 103 | 054 | Taylor’s theorem | IV | 4 |  |  | auto |
| 104 | 055 | Newton’s method | IV | 3 |  | 1 | auto |
| 105 | 058 | L’Hôpital’s rule | IV | 4 |  |  | auto |
| 106 | 059 | Riemann integral | IV | 4 |  |  | auto |
| 107 | 065 | The imaginary unit | V | 4 |  |  | auto |
| 108 | 066 | Euler’s formula | V | 4 |  |  | auto |
| 109 | 067 | Euler’s identity | V | 4 |  |  | auto |
| 110 | 068 | Polar representation | V | 3 |  | 1 | auto |
| 111 | 069 | De Moivre’s theorem | V | 4 |  |  | auto |
| 112 | 070 | Roots of unity | V | 4 |  |  | auto |
| 113 | 071 | Complex logarithm | V | 4 |  |  | auto |
| 114 | 073 | Cauchy integral theorem | V | 4 |  |  | auto |
| 115 | 075 | Liouville’s theorem | V | 4 |  |  | auto |
| 116 | 080 | Picard’s theorem | V | 4 |  |  | auto |
| 117 | 082 | Fermat’s little theorem | VI | 4 |  |  | auto |
| 118 | 083 | Euler’s theorem | VI | 4 |  |  | auto |
| 119 | 085 | Wilson’s theorem | VI | 4 |  |  | auto |
| 120 | 090 | Euler product for the zeta function | VI | 4 |  |  | auto |
| 121 | 093 | Riemann hypothesis | VI | 4 |  |  | auto |
| 122 | 094 | Fermat’s Last Theorem | VI | 4 |  |  | auto |
| 123 | 096 | Ramanujan partition congruences | VI | 4 |  |  | auto |
| 124 | 098 | Vector spaces and bases | VII | 4 |  |  | auto |
| 125 | 099 | Rank–nullity theorem | VII | 4 |  |  | auto |
| 126 | 101 | Cramer’s rule | VII | 4 |  |  | auto |
| 127 | 104 | Gram–Schmidt process | VII | 4 |  |  | auto |
| 128 | 110 | Matrix exponential | VII | 4 |  |  | auto |
| 129 | 113 | Group axioms | VIII | 4 |  |  | auto |
| 130 | 114 | Lagrange’s theorem | VIII | 4 |  |  | auto |
| 131 | 123 | Fundamental theorem of finite abelian groups | VIII | 4 |  |  | auto |
| 132 | 124 | Galois theory | VIII | 4 |  |  | auto |
| 133 | 125 | Abel–Ruffini theorem | VIII | 4 |  |  | auto |
| 134 | 126 | Representation theory | VIII | 4 |  |  | auto |
| 135 | 127 | Lie groups and Lie algebras | VIII | 4 |  |  | auto |
| 136 | 136 | Invariance of domain | IX | 4 |  |  | auto |
| 137 | 137 | Fundamental group | IX | 4 |  |  | auto |
| 138 | 138 | Homology | IX | 4 |  |  | auto |
| 139 | 144 | Poincaré conjecture and Ricci flow | IX | 4 |  |  | auto |
| 140 | 145 | Kolmogorov probability axioms | X | 4 |  |  | auto |
| 141 | 154 | Markov chains | X | 4 |  |  | auto |
| 142 | 158 | Chebyshev’s inequality | X | 4 |  |  | auto |
| 143 | 163 | Kullback–Leibler divergence | XI | 4 |  |  | auto |
| 144 | 166 | Nyquist–Shannon sampling theorem | XI | 2 |  | 2 | auto |
| 145 | 171 | Church–Turing thesis | XI | 4 |  |  | auto |
| 146 | 172 | Halting problem | XI | 4 |  |  | auto |
| 147 | 174 | Gödel’s second incompleteness theorem | XI | 4 |  |  | auto |
| 148 | 178 | Laplace transform | XII | 4 |  |  | auto |
| 149 | 183 | Heat equation | XII | 4 |  |  | auto |
| 150 | 184 | Wave equation | XII | 4 |  |  | auto |
| 151 | 185 | Navier–Stokes equations | XII | 3 |  | 1 | auto |
| 152 | 188 | Lorenz equations | XII | 4 |  |  | auto |
| 153 | 192 | KAM theorem | XII | 4 |  |  | auto |
| 154 | 193 | Newton’s second law | XIII | 4 |  |  | auto |
| 155 | 197 | Conservation of momentum | XIII | 3 |  | 1 | auto |
| 156 | 199 | Principle of least action | XIII | 3 |  | 1 | auto |
| 157 | 201 | Hamilton’s equations | XIII | 4 |  |  | auto |
| 158 | 208 | Reynolds number | XIII | 4 |  |  | auto |
| 159 | 213 | Relativistic energy–momentum relation | XIV | 4 |  |  | auto |
| 160 | 215 | Geodesic equation | XIV | 4 |  |  | auto |
| 161 | 219 | Gravitational waves | XIV | 4 |  |  | auto |
| 162 | 221 | Hubble–Lemaître law | XIV | 4 |  |  | auto |
| 163 | 228 | Born rule | XV | 4 |  |  | auto |
| 164 | 230 | Heisenberg uncertainty principle | XV | 4 |  |  | auto |
| 165 | 236 | Feynman path integral | XV | 4 |  |  | auto |
| 166 | 243 | Second law of thermodynamics | XVI | 4 |  |  | auto |
| 167 | 244 | Boltzmann entropy | XVI | 4 |  |  | auto |
| 168 | 246 | Gibbs free energy | XVI | 4 |  |  | auto |
| 169 | 247 | Stefan–Boltzmann law | XVI | 4 |  |  | auto |
| 170 | 248 | Fluctuation–dissipation theorem | XVI | 4 |  |  | auto |
| 171 | 249 | Jarzynski equality | XVI | 4 |  |  | auto |
| 172 | 251 | Lotka–Volterra equations | XVI | 4 |  |  | auto |
| 173 | 252 | Price equation | XVI | 4 |  |  | auto |
| 174 | 253 | Nash equilibrium | XVI | 4 |  |  | auto |
| 175 | 254 | Black–Scholes equation | XVI | 3 |  | 1 | auto |
| 176 | 014 | Fibonacci recurrence | I | 3 |  |  | auto |
| 177 | 016 | Pigeonhole principle | I | 3 |  |  | auto |
| 178 | 019 | Fundamental theorem of algebra | II | 3 |  |  | auto |
| 179 | 021 | Recurrence relations | II | 3 |  |  | auto |
| 180 | 022 | Generating functions | II | 3 |  |  | auto |
| 181 | 025 | Vandermonde’s identity | II | 3 |  |  | auto |
| 182 | 031 | Probabilistic method | II | 3 |  |  | auto |
| 183 | 034 | Euclid’s parallel postulate | III | 3 |  |  | auto |
| 184 | 035 | Law of sines | III | 3 |  |  | auto |
| 185 | 037 | Heron’s formula | III | 3 |  |  | auto |
| 186 | 038 | Area of a circle | III | 3 |  |  | auto |
| 187 | 050 | The derivative | IV | 3 |  |  | auto |
| 188 | 051 | Chain rule | IV | 3 |  |  | auto |
| 189 | 053 | Mean value theorem | IV | 3 |  |  | auto |
| 190 | 056 | Integration by parts | IV | 3 |  |  | auto |
| 191 | 057 | Change of variables and Jacobians | IV | 3 |  |  | auto |
| 192 | 060 | Lebesgue integral | IV | 3 |  |  | auto |
| 193 | 072 | Cauchy–Riemann equations | V | 3 |  |  | auto |
| 194 | 081 | Modular arithmetic | VI | 3 |  |  | auto |
| 195 | 084 | Chinese remainder theorem | VI | 3 |  |  | auto |
| 196 | 095 | Modularity theorem | VI | 3 |  |  | auto |
| 197 | 097 | Gaussian elimination | VII | 3 |  |  | auto |
| 198 | 106 | QR decomposition | VII | 3 |  |  | auto |
| 199 | 107 | Cholesky decomposition | VII | 3 |  |  | auto |
| 200 | 108 | Singular value decomposition | VII | 3 |  |  | auto |
| 201 | 109 | Principal component analysis | VII | 3 |  |  | auto |
| 202 | 111 | Cayley–Hamilton theorem | VII | 3 |  |  | auto |
| 203 | 115 | Cayley’s theorem | VIII | 3 |  |  | auto |
| 204 | 116 | Orbit–stabiliser theorem | VIII | 3 |  |  | auto |
| 205 | 117 | Class equation | VIII | 3 |  |  | auto |
| 206 | 119 | First isomorphism theorem | VIII | 3 |  |  | auto |
| 207 | 120 | Quotient groups | VIII | 3 |  |  | auto |
| 208 | 128 | Yoneda lemma | VIII | 3 |  |  | auto |
| 209 | 129 | Euler characteristic | IX | 3 |  |  | auto |
| 210 | 135 | Hairy-ball theorem | IX | 3 |  |  | auto |
| 211 | 139 | Cohomology | IX | 3 |  |  | auto |
| 212 | 140 | Poincaré duality | IX | 3 |  |  | auto |
| 213 | 146 | Bayes’ theorem | X | 3 |  |  | auto |
| 214 | 149 | Binomial distribution | X | 3 |  |  | auto |
| 215 | 150 | Poisson distribution | X | 3 |  |  | auto |
| 216 | 151 | Normal distribution | X | 3 |  |  | auto |
| 217 | 152 | Law of large numbers | X | 3 |  |  | auto |
| 218 | 153 | Central limit theorem | X | 3 |  |  | auto |
| 219 | 157 | Markov’s inequality | X | 3 |  |  | auto |
| 220 | 167 | Fourier transform | XI | 3 |  |  | auto |
| 221 | 168 | Convolution theorem | XI | 3 |  |  | auto |
| 222 | 177 | Picard–Lindelöf theorem | XII | 3 |  |  | auto |
| 223 | 180 | Green’s functions | XII | 3 |  |  | auto |
| 224 | 181 | Laplace equation | XII | 3 |  |  | auto |
| 225 | 186 | Reaction–diffusion equations | XII | 3 |  |  | auto |
| 226 | 187 | Logistic map | XII | 3 |  |  | auto |
| 227 | 189 | Lyapunov exponent | XII | 3 |  |  | auto |
| 228 | 190 | Feigenbaum universality | XII | 3 |  |  | auto |
| 229 | 191 | Mandelbrot set | XII | 3 |  |  | auto |
| 230 | 198 | Conservation of angular momentum | XIII | 3 |  |  | auto |
| 231 | 200 | Euler–Lagrange equation | XIII | 2 |  | 1 | auto |
| 232 | 210 | Spacetime interval | XIV | 3 |  |  | auto |
| 233 | 220 | Friedmann equations | XIV | 3 |  |  | auto |
| 234 | 225 | Planck relation | XV | 3 |  |  | auto |
| 235 | 227 | Schrödinger equation | XV | 3 |  |  | auto |
| 236 | 250 | Landauer’s principle | XVI | 3 |  |  | auto |
| 237 | 013 | Pascal’s triangle | I | 2 |  |  | auto |
| 238 | 048 | Constructible numbers | III | 2 |  |  | auto |
| 239 | 087 | Pell’s equation | VI | 2 |  |  | auto |
| 240 | 088 | Continued fractions | VI | 2 |  |  | auto |
| 241 | 089 | Dirichlet’s theorem | VI | 2 |  |  | auto |
| 242 | 092 | Prime number theorem | VI | 2 |  |  | auto |
| 243 | 102 | Eigenvalue equation | VII | 2 |  |  | auto |
| 244 | 103 | Spectral theorem | VII | 2 |  |  | auto |
| 245 | 105 | LU decomposition | VII | 2 |  |  | auto |
| 246 | 112 | Perron–Frobenius theorem | VII | 2 |  |  | auto |
| 247 | 121 | Rings and ideals | VIII | 2 |  |  | auto |
| 248 | 148 | Tower property of expectation | X | 2 |  |  | auto |
| 249 | 156 | Jensen’s inequality | X | 2 |  |  | auto |
| 250 | 159 | Chernoff bounds | X | 2 |  |  | auto |
| 251 | 161 | Shannon entropy | XI | 2 |  |  | auto |
| 252 | 162 | Mutual information | XI | 2 |  |  | auto |
| 253 | 164 | Shannon source-coding theorem | XI | 2 |  |  | auto |
| 254 | 165 | Shannon channel-capacity theorem | XI | 2 |  |  | auto |
| 255 | 169 | Fast Fourier transform | XI | 2 |  |  | auto |
| 256 | 182 | Poisson equation | XII | 2 |  |  | auto |

### 3b · The long tail, named

Every one-off gap, grouped by entry. These are the specific, checkable items behind the vaguer standing gaps: a text to verify, a claim to check, a detail to source.

- **001 Peano axioms** — Peano’s own numbering of his axioms should be checked against the 1889 text
- **002 Mathematical induction** — the historical account still needs a claim-by-claim check against printed editions of Peano and Dedekind before it can be treated as final
- **002 Mathematical induction** — the publication facts were checked: dedekind1888 (Braunschweig, 1888) defines a simply infinite system in section 71 and proves the theorem of complete induction in section 80; peano1889 (Turin, 1889) states induction as its ninth axiom, from the sequence beginning at one
- **002 Mathematical induction** — the sum formula and the inductive step were recomputed and agree with the entry; the base case at zero is consistent with the entry's zero-based convention
- **003 Positional number systems** — the Latin transmission of al-Khwarizmi's Indian reckoning is verified against Crossley and Henry 1990, the translation of Cambridge University Library Ms. Ii.vi.5 (key crossleyhenry1990, added 2026-11-27); the Arabic original and the earlier Latin chain remain lost
- **003 Positional number systems** — the claims in the demonstration were recomputed and agree with the entry (base-seven conversion of 2026, the repeating-numeral series, the digit-range argument)
- **003 Positional number systems** — the floating-point example is checked against binary64 - nought point one is not exactly one tenth and nought point one plus nought point two misses nought point three; a printed reference (key goldberg1991, added 2026-11-27) would complete the sourcing
- **004 Euclidean algorithm** — a standard number-theory text (Hardy and Wright, recorded as hardywright2008) covers the linear combination, the modular inverse and the continued-fraction consequences
- **004 Euclidean algorithm** — the claim that Book X uses a division form of the procedure needs checking against a specific edition of the Elements
- **004 Euclidean algorithm** — the linear combination a x plus b y equals g is usually attributed to Bézout; his 1779 Théorie générale des équations algébriques is verified and recorded (bezout1779), but earlier appearances such as Bachet’s of 1624 are unchecked
- **005 Fundamental theorem of arithmetic** — Kummer’s 1847 memoir (Journal für die reine und angewandte Mathematik 35, 327–367) is verified and recorded (kummer1847); the Dedekind ideals passage is supported by dedekind1871
- **005 Fundamental theorem of arithmetic** — the uniqueness statement’s location in the Disquisitiones (article 16) is standard but has not been checked against the text itself
- **006 Euclid’s proof of infinitely many primes** — Book IX, Proposition 20 was checked against Heath's translation (euclid1908): the proposition reads 'Prime numbers are more than any assigned multitude of prime numbers', takes the least number measured by the assigned primes, adds a unit, and separates the prime and composite cases, so the entry's least-common-multiple wording is confirmed
- **006 Euclid’s proof of infinitely many primes** — the worked numbers were recomputed; 2 times 3 times 5 times 7 times 11 times 13 equals 30030, 30031 equals 59 times 509, and 3, 7, 31, 211, 2311 are prime while 30031 is composite
- **007 Irrationality of √2** — the Hippasus story is recorded only in late sources and is presented here as legend, not evidence
- **007 Irrationality of √2** — the bib lacks a key for Knorr’s 1975 study of the pre-Euclidean theory of incommensurables, so the Hippasus attribution stays unverified
- **007 Irrationality of √2** — the claim that Book V of the Elements answers the problem of incommensurables now rests on Heath’s translation (euclid1908) as the recorded basis; the commentary itself has not been read page by page
- **008 Arithmetic progressions** — the claim that second differences vanish is stated for the discrete case and should be checked by a reviewer against the finite-difference convention used elsewhere in the book
- **008 Arithmetic progressions** — the entry declines a discovery date by design; the recorded chronology basis is the Nine Chapters (ninechapters100, c. 100 CE), and MacTutor notes that its chapter 3 (Distribution by Proportion) uses arithmetic and geometric progressions, so the basis is defensible though not a statement of priority
- **008 Arithmetic progressions** — the worked numbers were recomputed; the hundredth term is 304, twice the sum is 100 times 7 plus 304, giving 31100, and the sum itself is 15550; the three-prime argument and the 3, 5, 7 exception were checked
- **009 Geometric progressions** — Napier's Descriptio (Edinburgh, 1614) was checked against library catalogues, and Malthus's Essay (London, 1798) was checked against the 1798 text; the geometric-versus-arithmetic contrast is verified from the first chapter of the Essay
- **009 Geometric progressions** — the worked numbers were recomputed; 2 plus 6 plus 18 plus 54 equals 80, 1000 times 1.05 to the thirtieth is 4321.94, the doubling times are 14.2 and 7.3 years, and 2 to the n overtakes n squared from n equal to 5 and n cubed from n equal to 10
- **010 Infinite geometric series** — claims c1, c2, c4 and c5 now carry basis cauchy1821 and c3 carries archimedes250bce; Zeno’s dichotomy is recorded as aristotlephysics (added 2026-11-27)
- **010 Infinite geometric series** — the account of Archimedes’ quadrature is a summary and needs checking against a translation before the entry advances
- **011 Divergence of the harmonic series** — Euler's 1737 paper was checked against the Euler Archive record for E72; presented to the St Petersburg Academy in 1737 and published in 1744 in Commentarii, volume 9, pages 160-188, with Theorem 19 stating the divergence of the reciprocals of the primes
- **011 Divergence of the harmonic series** — the Oresme attribution was checked against the Stanford Encyclopedia of Philosophy and MacTutor; the grouping argument is Question 2 of the Questiones super geometriam Euclidis (c. 1350), and the first published proof is Mengoli's of 1650, so the entry's probable-rather-than-settled wording remains apt
- **011 Divergence of the harmonic series** — the grouping bound in the demonstration was written with a strict inequality that holds only for m at least two; the body now reads H of 2 to the m at least 1 plus m over 2 with equality only at m equal to one (fixed on 2026-11-27)
- **011 Divergence of the harmonic series** — the partial sums were recomputed; H four is 2.083333, H eight is 2.717857, H thirty is 3.994987, H thirty-one is 4.027245, H one thousand is 7.485471 and H one thousand and twenty-four is 7.509176; the crossing of twenty lies near 2.7 times ten to the eighth terms
- **012 Binomial theorem** — claims c1–c4 now carry basis pascal1665 and c5 carries bernoulli1713; the Chinese triangle of the same era remains unsourced
- **012 Binomial theorem** — the priority relations among the medieval Chinese, Persian and Arabic accounts of the coefficients await a check against the recorded works
- **013 Pascal’s triangle** — the Jia Xian and Yang Hui attributions now rest on martzloff1997, and the Khayyam attribution rests on secondary accounts; the bib needs a khayyam1070 key
- **015 Golden ratio** — Euclid's extreme and mean ratio (Book VI, definition 3, with the construction in II.11) and Book XIII, Proposition 8, which cuts a pentagon diagonal in extreme and mean ratio with the greater segment equal to the side, were checked against Heath's translation (euclid1908)
- **015 Golden ratio** — Pacioli's De divina proportione was checked; printed in Venice in 1509 by Paganino Paganini, and the modern label golden section is a nineteenth-century term (Wolff 1833, Ohm 1835), both as the entry says
- **015 Golden ratio** — the worked numbers were recomputed; phi squared equals phi plus one, one over phi equals phi minus one (about 0.618), the geometric series sums to phi, the fixed-point derivative has magnitude about 0.382, and the pentagon diagonal over the side equals two times the cosine of 36 degrees, which is phi
- **017 Quadratic formula** — Descartes's basis was set to descartes1637; La Geometrie (1637) introduces the notation for powers and the a, b, c and x, y, z conventions the entry credits to him
- **017 Quadratic formula** — the Babylonian material was checked against secondary accounts; tablet BM 13901 is a graduated course of quadratic problems from the Old Babylonian period, about 1800 to 1600 BCE, which matches the early second millennium BCE display; boyer2011 itself was not consulted page by page
- **017 Quadratic formula** — the derivations were recomputed and the three worked equations with their substitutions check out; the floating-point example returns minus 7.450580596923828 times ten to the minus nine against a true value near minus ten to the minus eight, an error of about a quarter as the entry claims
- **018 Viète’s formulas** — Girard's Invention nouvelle en l'algèbre (1629) asserts the degree-n pattern, matching the recorded girard1629
- **018 Viète’s formulas** — the Viète, Girard and Newton attributions were checked against secondary accounts: Viète's relations are in De aequationum recognitione et emendatione, completed by 1593 and published posthumously in 1615 (ed. Alexander Anderson); the 1591 Isagoge is the founding treatise of symbolic algebra, so the body sentence about publishing the relations in 1591 was corrected on 2026-11-27 (completed by 1593, published posthumously in 1615)
- **018 Viète’s formulas** — the matrix paragraph needs a linear-algebra review to confirm the characteristic-polynomial convention used
- **018 Viète’s formulas** — the worked numbers were recomputed; the quadratic, the cubic with roots 1, 2, 3, the sum of squares and the 2-by-2 matrix example all agree
- **019 Fundamental theorem of algebra** — the analysis in the insight and demonstration needs review by a complex-analysis specialist
- **020 Lagrange interpolation** — the Newton divided-difference attribution rests on secondary accounts (Meijering 2002; Handbook of Numerical Analysis vol. 3); a primary-text reading remains open
- **020 Lagrange interpolation** — the claim about Indian astronomical interpolation rules is broad and remains uncited
- **020 Lagrange interpolation** — verified 2026-11-27; Lagrange 1795 (fifth lecture of the Leçons élémentaires, École Normale), Waring 1779 (Phil. Trans. 69, 59-67) and the Runge error figures (recomputed; 1.045, 3.663, 14.39) all check out; the discovery section misnames the 1795 work and needs a body fix
- **023 Inclusion–exclusion principle** — the general n-set form is stated and used but its derivation is only sketched in the body
- **023 Inclusion–exclusion principle** — verified 2026-11-27; the de Moivre 1718 attribution and Legendre's 1798 Essai sieve are supported by secondary accounts, and Poincaré's name on the probability form is standard French usage (formule de Poincaré, formule du crible)
- **024 Catalan numbers** — the generating-function solution of the Catalan recurrence is quoted without its full derivation
- **024 Catalan numbers** — verified 2026-11-27; Euler's 1751 letter to Goldbach, Segner 1758 (Novi Comment. 7, 203-210) and Catalan 1838 (J. Math. Pures Appl. 3, 508-516); all demonstration arithmetic recomputed and correct
- **025 Vandermonde’s identity** — the extension to complex parameters is asserted and not proved
- **026 Möbius inversion** — the equivalence between the prime number theorem and the growth of the partial sums of the Möbius function is stated without proof and remains basis unverified
- **026 Möbius inversion** — the historical priority of the totient divisor-sum relation is not checked against a primary text
- **026 Möbius inversion** — verified 2026-11-27; the Möbius 1832 paper (Crelle 9, 105-123), the totient divisor sum, the inversion examples at n equal twelve and the Dirichlet-series identity were recomputed and match
- **027 Burnside’s lemma** — the conjugation action that yields the class count is described but not worked through
- **028 Pólya enumeration theorem** — the claim that the cycle-index polynomial appeared earlier in nineteenth-century work on permutation groups remains uncited
- **028 Pólya enumeration theorem** — the induced action on pairs of vertices that counts graphs is described but not carried out in the body
- **028 Pólya enumeration theorem** — verified 2026-11-27; Pólya 1937 (Acta Math. 68, 145-254) and Redfield 1927 (Amer. J. Math. 49(3), 433-455); the cycle index, the substituted polynomial and the dichlorobenzene count were recomputed, and the graph counts 1, 2, 4, 11, 34 were confirmed by exhaustive enumeration
- **029 Hall’s marriage theorem** — the alternating-path argument was reviewed step by step and found sound; the entry still sketches rather than proves it in full
- **029 Hall’s marriage theorem** — the deficiency version, the augmenting-path theorem and the regular-bipartite corollary were verified by computation; a monograph basis (key lovaszplummer1986, added 2026-11-27) would complete the sourcing
- **029 Hall’s marriage theorem** — the marriage vocabulary is documented at least from Halmos and Vaughan 1950 (key halmosvaughan1950, added 2026-11-27); when the nickname entered general use cannot be dated from that source alone
- **029 Hall’s marriage theorem** — the priority relations between Hall, Frobenius and König are checked against the three recorded works (hall1935; keys frobenius1917 and konig1916 are recorded (added 2026-11-27)); a scholarly judgement of priority still needs a historian of combinatorics
- **030 Ramsey’s theorem** — the Paris-Harrington statement is summarised and needs review by a logician
- **030 Ramsey’s theorem** — the body quoted R(5,5) between 43 and 48; the published upper bound has been 46 since Angeltveit and McKay 2023, and the body now says 43 to 46 (fixed on 2026-11-27)
- **030 Ramsey’s theorem** — verified 2026-11-27; Ramsey 1930 (Proc. LMS (2) 30, 264-286), Erdős and Szekeres 1935 (Compositio 2, 463-470) and Paris-Harrington 1977 (Handbook of Mathematical Logic, 1133-1142); R(3,3) equal six was confirmed by exhausting all 32,768 colourings of K six
- **031 Probabilistic method** — the Shannon 1948 and Erdős 1947 applications are checked against the recorded works; no priority claim is asserted
- **033 Pythagorean theorem** — the Euclidean propositions I.47, I.48 and VI.8 carry the theorem, the converse and the projection relations (euclid1908) and are now checked against the record
- **033 Pythagorean theorem** — the equivalence of the theorem with the parallel postulate is verified against Hartshorne's account (key hartshorne2000, added 2026-11-27); the entry states it in outline and would be strengthened by a fuller citation
- **034 Euclid’s parallel postulate** — the secondary sources for Saccheri 1733, Playfair 1795 and Gauss’s letters are verified and are recorded (keys saccheri1733, playfair1795, bonola1912, added 2026-11-27)
- **036 Law of cosines** — the Islamic-tradition transmission claim in the discovery section is general and remains uncited
- **036 Law of cosines** — verified 2026-11-27; Euclid II.12 and II.13 state the obtuse and acute cases, and every demonstration number (6.2450, 10.4403, 104.48 degrees and the coordinate checks) was recomputed and is correct
- **037 Heron’s formula** — verified 2026-11-27; the Metrica manuscript was identified in Constantinople in 1896 by Richard Schöne (edition 1903) and Brahmagupta's cyclic form is in the Brahmasphutasiddhanta (c. 628); the 16 A squared identity, the 13-14-15 demonstration and the degenerate case were all recomputed
- **037 Heron’s formula** — whether Heron discovered the formula or recorded an older result remains unsettled, as the body says
- **038 Area of a circle** — the polygon bounds and the difference quotient were recomputed independently and agree with the entry
- **039 Circumference of a circle** — the Wallis-style link between scale invariance and the fifth postulate rests on standard accounts; a dedicated foundations source is still wanted
- **040 Pythagorean trigonometric identity** — the claim that the identity appears in substance in Ptolemy's chord constructions is checked against ptolemy1984 - the chord-table relation for supplementary angles is the identity in chord form
- **040 Pythagorean trigonometric identity** — the hyperbolic comparison is verified symbolically and numerically (cosh squared t minus sinh squared t equals one); the remark that the minus sign is why a Lorentz interval is not a distance has not been checked against a relativity source
- **040 Pythagorean trigonometric identity** — the power-series coefficients, the differentiation argument and the numerical examples were recomputed and agree with the entry
- **041 Angle-addition formulas** — the attribution of the first published sine and cosine addition rules awaits a check against the sources the entry names; the Ptolemy and Euler ends are now verified against ptolemy1984 and euler1748
- **041 Angle-addition formulas** — the claim about amplitude-modulation sidebands should be confirmed against a radio-engineering source
- **041 Angle-addition formulas** — the route from chord tables to the modern function form needs a historian's check before the discovery section leaves draft
- **042 Spherical law of cosines** — the attribution of the first statement of the spherical law of cosines is contested and needs primary sources
- **042 Spherical law of cosines** — the formula and the spherical Pythagoras case rest on vanbrummelen2009; the flat-limit expansion, the dot-product derivation and the excess formula were verified by computation
- **042 Spherical law of cosines** — the haversine rearrangement is verified against Van Brummelen's Heavenly Mathematics (key vanbrummelen2013, added 2026-11-27); a period navigation manual would complete the sourcing
- **042 Spherical law of cosines** — the numerical examples were recomputed independently and agree with the entry
- **043 Ceva’s theorem** — the Andalusian precedent is verified against Hogendijk 1995 (key hogendijk1995, added 2026-11-27); the Istikmal survives in fragments and a direct inspection of the manuscript text is still wanted
- **043 Ceva’s theorem** — the claim that the trigonometric form appears in the European tradition shortly after 1678 needs a named source; the entry does not assert that Ceva's own book contains it
- **043 Ceva’s theorem** — the theorem and its corollaries were verified by recomputation; the book itself (ceva1678) has not been inspected page by page
- **044 Menelaus’ theorem** — the computational statement about determinant tests is asserted in outline and needs a reference
- **044 Menelaus’ theorem** — the relation between the planar and spherical forms in Menelaus's own text needs a source checked against the Greek or Arabic tradition
- **045 Pick’s theorem** — body prose: the discovery section no longer carries the unverified flag; the route into modern textbooks (Steinhaus, Mathematical Snapshots, 1969) is now stated with the publication details (fixed on 2026-11-27)
- **045 Pick’s theorem** — verified 2026-11-27: Pick 1899 publication details (Sitzungsberichte des deutschen naturwissenschaftlich-medizinischen Vereines für Böhmen "Lotos" in Prag, 19 (1899), 311-319) confirmed against MacTutor and other secondary accounts; the three-dimensional failure verified via Reeve's tetrahedra (1957); bib additions proposed for Reeve (reeve1957) and for the completed page data of pick1899
- **046 Descartes’ circle theorem** — the attribution to Descartes’ 1643 correspondence and the priority of the later restatements need checking against primary sources
- **047 Euler line** — the date and place of Euler’s publication are now recorded in euler1767; the nine-point circle attribution still needs checking against Feuerbach’s 1822 text
- **048 Constructible numbers** — the attributions are verified against secondary scholarship (Centaurus 2009, doi:10.1111/j.1600-0498.2009.00160.x) and standard references; a direct reading of Wantzel 1837 remains worthwhile
- **049 The limit** — the Weierstrass attribution is verified against secondary accounts, but the bib needs dugac1973 and heine1872 keys before the record can cite the lectures and the first printed form
- **049 The limit** — the claim that Bolzano's 1817 pamphlet went unread needs a source
- **049 The limit** — the numerical illustration uses a linear function, so a second example with a non-constant delta would strengthen the demonstration
- **050 The derivative** — the prime notation is now cited to Cajori (1928), who records it in the Théorie des fonctions analytiques of 1797; the related notation Euler used in 1770 is not mentioned in the entry
- **050 The derivative** — the single worked example is a cubic, so a second function, differentiated by the product or quotient rule, would test the definition further
- **051 Chain rule** — the gear-ratio figures are illustrative and no bicycle was measured
- **052 Fundamental theorem of calculus** — the Volterra example is verified against Volterra’s 1881 memoir in the Giornale di Matematiche (volume 19); a bib entry is recorded (added 2026-11-27)
- **052 Fundamental theorem of calculus** — the dates for Leibniz’s integral sign (manuscripts 1675, print 1686) are standard but rest on no recorded source
- **053 Mean value theorem** — the car in the opening is illustrative, and a measured speed trace would make the connection to enforcement concrete
- **054 Taylor’s theorem** — Cauchy’s remainder form appears in his Leçons sur le calcul différentiel (1829), verified; a bib entry is recorded (added 2026-11-27)
- **054 Taylor’s theorem** — the demonstration uses two analytic functions, so the non-analytic example in the insight is asserted rather than computed
- **055 Newton’s method** — a direct reading of Newton's 1669 manuscript and Simpson's essay of 1740 remains desirable
- **056 Integration by parts** — the date at which the name 'integration by parts' entered English usage remains unverified
- **058 L’Hôpital’s rule** — verified 2026-11-27: the 1694 arrangement (letter of 17 March 1694, a stipend of 300 livres) and the first appearance of the rule in Bernoulli's letter of 22 July 1694 confirmed via the published correspondence (Springer chapter; secondary account); Cauchy's proof located in the Addition of the 1823 Résumé des leçons (cauchy1823); bib addition proposed for the Bernoulli correspondence (spiess1955)
- **059 Riemann integral** — claims c1, c3 and c4 now rest on spivak1994 and claim c2 on darboux1875
- **059 Riemann integral** — the dates of Cauchy’s 1823 Résumé, Riemann’s 1854 lecture and its 1867 publication, and Darboux’s 1875 memoir are now checked against cauchy1823, riemann1867 and darboux1875
- **060 Lebesgue integral** — verified 2026-11-27: thesis details confirmed (Annali di Matematica Pura ed Applicata (3) 7 (1902), 231-359, doi 10.1007/BF02420592); the earlier range-partitioning work of Borel and Jordan confirmed via MacTutor; claims c2-c5 verified by recomputation against standard accounts; bib addition proposed to complete the volume and page data for lebesgue1902
- **061 Dominated convergence theorem** — the first textbook form of the theorem, and the date at which it acquired its present name, remain unchecked
- **061 Dominated convergence theorem** — the page and volume details of lebesgue1902 and fatou1906 are still marked unchecked in references.bib (Fatou 1906 is Acta Mathematica, volume 30, pages 335 to 400)
- **062 Gamma function** — the Euler–Goldbach letters of October 1729 have been checked only through secondary accounts; the published correspondence itself has not been consulted
- **062 Gamma function** — the last step of the half-integer evaluation cites the Gaussian integral without deriving it
- **063 Stirling’s approximation** — publication details of the 1730 treatises are checked against a secondary account (Gélinas, arXiv 1701.06689); page-level details in references.bib remain unchecked
- **063 Stirling’s approximation** — the discovery paragraph attributes the square root of two pi to De Moivre, while the sources credit the factorial constant to Stirling with De Moivre’s own acknowledgment; the body needs the author's attention
- **063 Stirling’s approximation** — the entropy connection states the multinomial-to-entropy step without deriving the normalisation
- **064 Basel problem** — Euler's announcement of December 1735 and the 1740 publication are recorded in research/references.bib, as is the Bernoulli treatise, but the primary texts have not been consulted directly
- **064 Basel problem** — the 1644 date for Mengoli's posing of the problem appears in secondary accounts, but his own publication is the Novae quadraturae arithmeticae of 1650; the 1644 source needs checking before publication (key mengoli1650, added 2026-11-27)
- **064 Basel problem** — the sine product is used without justifying the passage from a finite to an infinite product, which is the step Euler himself did not supply
- **065 The imaginary unit** — the Hamilton 1837 pair construction is recorded (hamilton1837, added 2026-11-27)
- **065 The imaginary unit** — the claim that no route through real radicals can solve an irreducible cubic needs a citation to its nineteenth-century proof
- **066 Euler’s formula** — the impedance and quantum examples are stated without derivation and need a physics review
- **066 Euler’s formula** — verified 2026-11-27: the formula located at section 138 of the Introductio (1748) via a facsimile of the first edition and its translations; the Leibniz and Bernoulli positions confirmed from Euler's own account (E807, written 1749, printed 1751); note that the body had said Euler expanded both sides as series; it now describes the section-138 argument through infinitesimal limits (fixed on 2026-11-27)
- **067 Euler’s identity** — 'five fundamental constants' is rhetorical: 1 and 0 are identities, not measured constants. The text says so explicitly; check the author is content with that correction
- **067 Euler’s identity** — the Peirce quotation is reported at second hand and needs a primary source before publication
- **068 Polar representation** — the characterisation of multiplication as every rotation-dilation fixing the origin is correct (such a map has matrix ((a, -b), (b, a)), hence is multiplication by a + i b), but the entry still asserts it without proof
- **069 De Moivre’s theorem** — the Chebyshev approximation remark needs a numerical-analysis review to confirm the error-spreading claim; the equioscillation property is the standard account
- **069 De Moivre’s theorem** — verified 2026-11-27: the 1707 note (Philosophical Transactions 25, no. 309, 2368-2371) and the 1730 Miscellanea Analytica (Lemma 1) confirmed against secondary accounts (Encyclopedia of Mathematics; Fraser, CMS 2008); bib addition proposed to complete the volume and page data for demoivre1707
- **070 Roots of unity** — verified 2026-11-27: Gauss's criterion located at articles 365-366 of the Disquisitiones (1801) via Anderson-Chahal-Top (Hardy-Ramanujan Journal 44, 2021) and DeTemple (Amer. Math. Monthly 98, 1991); Wantzel's converse at J. Math. Pures Appl. 2 (1837), 366-372; note that the Disquisitiones contains no full proof of the necessity (secondary account)
- **071 Complex logarithm** — the claim that no continuous logarithm exists on the punctured plane was re-derived (loop integral of dz over z); a topology review note remains desirable
- **071 Complex logarithm** — verified 2026-11-27: Euler's paper E807 (written 1749, printed 1751 in Mémoires de l'Académie de Berlin 5, 139-179) confirms the multivalued logarithm and documents both sides of the Leibniz-Bernoulli dispute; Riemann's 1851 dissertation introduced the multi-sheeted surface construction, and the log's infinite-sheeted surface is the standard example (secondary accounts); bib addition proposed to complete the data for euler1749
- **072 Cauchy–Riemann equations** — the converse direction is stated with its standard continuity hypothesis and is not proved in full here
- **073 Cauchy integral theorem** — the multiply connected version is stated without a diagram or a full proof
- **073 Cauchy integral theorem** — the proof given is the Green’s theorem route, which assumes continuous partial derivatives; Goursat’s removal of that hypothesis is described but not proved
- **073 Cauchy integral theorem** — verified 2026-11-27: the first general form was communicated in the 1825 memoir (an earlier partial communication dates to 1814, secondary account); Goursat's paper at Transactions of the AMS 1 (1900), 14-16 confirmed; bib addition proposed to complete the page range for goursat1900
- **074 Cauchy integral formula** — the Taylor expansion is described rather than derived term by term
- **074 Cauchy integral formula** — the differentiation-under-the-integral step needs a formal justification that the entry only sketches
- **074 Cauchy integral formula** — the maximum modulus principle claim has no source recorded yet and its attribution needs a check
- **075 Liouville’s theorem** — the body still says the points z equal plus or minus 2 i are the two points where p vanishes, but p(z) equals z squared plus one vanishes at z equal plus or minus i; the editor must correct this sentence
- **076 Residue theorem** — the Laurent expansion is used without being derived from the integral formula
- **076 Residue theorem** — the deformation argument is described geometrically and needs a formal proof for contours that wind more than once
- **076 Residue theorem** — the residue formula for a pole of order m is stated without proof
- **077 Argument principle** — Rouché’s theorem is stated as a corollary and not proved in full; the 1862 memoir is recorded (rouche1862, added 2026-11-27)
- **077 Argument principle** — no single date is recorded here: the principle is Cauchy's geometric reading of the residue calculus, and the entry dates Rouché’s test to the 1860s without claiming a first statement of the principle itself
- **077 Argument principle** — the Nyquist application is described in outline and needs an engineering review before publication; the basis now points at nyquist1928
- **077 Argument principle** — the argument is treated as a continuous function along the contour without a formal construction
- **078 Riemann mapping theorem** — the Joukowski map's role in aerofoil theory is confirmed by Zhukovsky's 1910 memoir, recorded (zhukovsky1910, added 2026-11-27)
- **078 Riemann mapping theorem** — the attribution of the first complete proof needs primary sources; Osgood 1900 and Koebe 1907 are recorded (osgood1900, koebe1907) and Weierstrass's 1870 objection too (weierstrass1870; all added 2026-11-27); Carathéodory is already recorded as caratheodory1912
- **078 Riemann mapping theorem** — the extremal argument in the insight section is a sketch; the derivative factor that forces surjectivity, one plus the modulus of c over twice the root of the modulus of c, was re-derived during this review and is correct
- **079 Analytic continuation** — the claim about analyticity in the S-matrix programme is a heuristic, not a theorem, and needs a source before it is stated more strongly
- **079 Analytic continuation** — the natural-boundary argument in the demonstration is a sketch and needs independent review (the root-of-unity argument re-derives correctly; the partial-sum values reproduce with fourteen terms)
- **080 Picard’s theorem** — the Nevanlinna defect statement is compressed and needs a specialist check before it is treated as more than a pointer
- **080 Picard’s theorem** — the two 1879 notes and the 1880 memoir are now verified (CRAS 88, 1024-1027; CRAS 89, 745-747; Ann. Sci. Ecole Norm. Sup. (2) 9, 145-166, doi:10.24033/asens.187), but the 1880 memoir and Weierstrass's 1876 Berlin memoir now recorded (added 2026-11-27)
- **081 Modular arithmetic** — checked in verification wave - the congruence notation, its reflexivity and transitivity, the residue classes and the compatibility of addition and multiplication were verified against the Clarke translation of the Disquisitiones Arithmeticae (articles 1-8); the worked arithmetic in the demonstration was recomputed independently
- **081 Modular arithmetic** — the ISBN-10 check-digit claim is correct as mathematics (the weights one through ten are all coprime to eleven, and adjacent weights differ by one) but still lacks a standards reference in research/references.bib
- **082 Fermat’s little theorem** — the 1640 letter and Euler's 1736 proof are checked against secondary accounts; the letter should still be read against the Œuvres de Fermat and the 1736 paper against the Euler Archive before publication
- **082 Fermat’s little theorem** — the Leibniz manuscript proof rests on Mahnke, Bibliotheca Mathematica, series 3, volume 13, 1912 to 1913, pages 29 to 61, now recorded in references.bib
- **083 Euler’s theorem** — euler1763 is confirmed as E271, Novi Commentarii, volume 8, pages 74 to 104, Theorem 11; the volume and page details should be recorded in references.bib
- **083 Euler’s theorem** — the Carmichael function itself is documented in Carmichael 1910, Bulletin of the AMS, volume 16, pages 232 to 238, now recorded in references.bib
- **083 Euler’s theorem** — the Carmichael-exponent claim is verified against RFC 8017 (PKCS number 1 version 2.2), now recorded in references.bib
- **084 Chinese remainder theorem** — the estimate that recombination is about four times faster for RSA decryption still needs a measured reference
- **085 Wilson’s theorem** — the Berlin volume carrying Lagrange's proof is dated 1771 and appeared in print in 1773; the display dates are kept, but the print year deserves a footnote in the entry
- **086 Quadratic reciprocity** — Euler's statement of the law (E552, Opuscula analytica 1783, pages 64 to 84) and Euler's criterion (Theoremata circa divisores numerorum, Novi Commentarii, volume 1, 1750, pages 20 to 48) are now recorded in references.bib
- **086 Quadratic reciprocity** — Legendre's 1785 statement and Gauss's April 1796 proof are confirmed by secondary accounts; page-level details remain unchecked in references.bib
- **086 Quadratic reciprocity** — the count of Gauss's published proofs is usually given as six and should be checked against the collected works
- **086 Quadratic reciprocity** — the lattice double count follows Eisenstein's 1844 proof (Journal für die reine und angewandte Mathematik, volume 28, pages 246 to 248), now recorded in references.bib
- **089 Dirichlet’s theorem** — the elementary modulus-four arguments were checked step by step in the verification wave; a printed textbook treatment is still wanted as a citation
- **090 Euler product for the zeta function** — the body said Euler published the identity in 1737; E72 was presented in 1737 and published in 1744, and the body now records both dates
- **091 Riemann zeta functional equation** — the numerical value of the first zero and the computed size of zeta there should be re-derived independently of the script used here
- **093 Riemann hypothesis** — an independent number-theory review is required for the explicit-formula discussion
- **093 Riemann hypothesis** — checked in verification wave - the 1859 paper (Monatsberichte der Koeniglich Preussischen Akademie, November 1859) was consulted in transcription; it states the hypothesis (all roots of xi real), gives the trivial zeros at the negative even integers and locates the nontrivial zeros in the critical strip; the 1896 Hadamard and de la Vallee Poussin proofs of the prime number theorem, which did not use the hypothesis, were verified
- **094 Fermat’s Last Theorem** — the descent for n = 4 has been checked step by step and is sound; a reviewer should still confirm the parametrisation conventions against Fermat's original account
- **095 Modularity theorem** — Ribet's level-lowering paper (announced 1986, published 1990) is recorded (ribet1990, added 2026-11-27)
- **095 Modularity theorem** — the conductor claim was checked by matching the level of the eta product rather than against a curated elliptic-curve database such as LMFDB
- **096 Ramanujan partition congruences** — the 1919 paper and the 1954 proof are checked (Proc. Camb. Philos. Soc. 19, 207-210; Proc. London Math. Soc. (3) 4, 84-106); Dyson's 1944 Eureka paper, Ono's 2000 Annals paper and Ahlgren and Boylan's 2003 Inventiones paper now recorded (added 2026-11-27)
- **096 Ramanujan partition congruences** — the discovery section's Dyson sentence was corrected on 2026-11-27; the rank explains the 7 case, and only the 11 case needed the new statistic, the crank
- **096 Ramanujan partition congruences** — the eta-product identity and its expansion are verified against computation (the coefficients 5, 30, 135, 490, 1575 match p(4) through p(24)), but the proof of the identity itself is not reproduced in the entry
- **097 Gaussian elimination** — the primary text of the fang cheng chapter remains unconsulted; the check rests on Shen, Crossley and Lun 1999 and Hart 2011
- **098 Vector spaces and bases** — the axiomatic-definition attribution is confirmed by secondary sources, but the primary texts of Grassmann 1844 and Peano 1888 remain unconsulted
- **100 Determinant** — Cayley's 1858 memoir now carries the basis cayley1858; Sylvester's 1850 coining of the word matrix is recorded (sylvester1850, added 2026-11-27)
- **100 Determinant** — Seki's 1683 Kai Fukudai no Hō is confirmed by the secondary literature (Osada 2018) and recorded (seki1683, added 2026-11-27); the Leibniz correspondence entry (leibniz1693) remains marked details-unchecked
- **100 Determinant** — the numerical remark about small determinants and conditioning is mathematically correct (the determinant of c times A is c to the n times the determinant of A) but has not been signed off by a numerical analyst
- **101 Cramer’s rule** — the finite-field remark in the significance section needs a review by an algebraist
- **101 Cramer’s rule** — the sentence claiming the general statement waited for nineteenth-century determinants conflicts with Kosinski 2001 and needs the author’s decision
- **102 Eigenvalue equation** — the stability and decoupling remarks in the significance section need review by a differential equations specialist
- **104 Gram–Schmidt process** — Laplace's earlier orthogonalisation is located in the Théorie analytique des probabilités (1812; the elimination appears in the first supplement of 1816, p. 497ff); Cauchy's earlier use is asserted but no specific memoir has been identified, and it needs checking against Hald (1998) or Cheney–Kincaid
- **104 Gram–Schmidt process** — the Gram 1883 and Schmidt 1907 papers are recorded in research/references.bib (page ranges confirmed as Crelle 94, 41–73 and Math. Ann. 63, 433–476); the primary texts have not been consulted directly
- **106 QR decomposition** — Householder 1958, Kublanovskaya 1961 and Francis 1961 are verified against the literature and recorded (householder1958, kublanovskaya1961, francis1961, added 2026-11-27); the floating-point claims (backward stability, operation counts) remain unsourced
- **107 Cholesky decomposition** — checked in verification wave - Cholesky died on 31 August 1918 and the method was published by Commandant Benoit in the Bulletin geodesique, volume 2 (1924), pages 67-77, matching the recorded basis; claims c1 and c3 were verified against Golub and Van Loan, Matrix Computations, fourth edition (the Cholesky factorisation theorem and its breakdown behaviour); claim c2 was verified against Horn and Johnson, Matrix Analysis (Sylvester’s criterion and the eigenvalue characterisation); the worked arithmetic in the demonstration was recomputed independently
- **107 Cholesky decomposition** — the flop counts (n cubed over three against two n cubed over three) and the backward-stability claim were checked against Golub and Van Loan but still lack an independent numerical review
- **109 Principal component analysis** — checked in verification wave - Pearson 1901 (Philosophical Magazine, series 6, volume 2, pages 559-572) and Hotelling 1933 (Journal of Educational Psychology, volume 24, pages 417-441 and 498-520) were verified against the recorded works and secondary accounts; the variance-maximisation claims were verified against Horn and Johnson, Matrix Analysis, section 4.2 (Rayleigh-Ritz and Courant-Fischer); the worked arithmetic in the demonstration was recomputed independently
- **109 Principal component analysis** — the statistical reading needs review by a statistician, since the entry proves a theorem about a matrix and not a claim about a population
- **110 Matrix exponential** — the scaling-and-squaring account is supported by the Moler and Van Loan survey; an independent numerical review remains
- **111 Cayley–Hamilton theorem** — the Cayley 1858 and Frobenius 1878 attributions are confirmed by secondary sources, but the primary texts remain unconsulted
- **113 Group axioms** — the four clauses are shown not to be independent, but a separate independence proof for each clause is not given
- **114 Lagrange’s theorem** — checked in verification wave - the 1770–71 memoir (Reflexions sur la resolution algebrique des equations, Nouveaux Memoires de l’Academie Royale des Sciences et Belles-Lettres de Berlin, printed in two parts) was verified against secondary accounts; Lagrange’s result is the divisibility of the number of values of a rational function under permutations by n factorial, the recognised special case; claims c1-c5 were verified against Dummit and Foote, Abstract Algebra, third edition, section 3.2 (Theorem 8 and its corollaries); the S3 cosets, the D8 subgroup counts, the A4 counterexample and the arithmetic were recomputed independently
- **114 Lagrange’s theorem** — the exact statement and wording of Lagrange’s 1770–71 result still need checking against the memoir itself
- **114 Lagrange’s theorem** — the index-two normality argument is sketched rather than written out in full
- **115 Cayley’s theorem** — the claim that the minimal faithful degree is a genuine invariant is asserted without proof
- **115 Cayley’s theorem** — wave 4 verification (2026-11-27): the paper record (Phil. Mag., ser. 4, vol. 7, 1854, pp. 40-47) and the DSB account (vol. III, pp. 162-170) confirm the abstract definition and the permutation-group theorem; the paper's wording was checked through these accounts, not read line by line from the scan
- **116 Orbit–stabiliser theorem** — the body-diagonal stabiliser is described in words and checked by computation, not proved geometrically
- **116 Orbit–stabiliser theorem** — wave 4 verification (2026-11-27): the 1897 first edition was checked at §104 Theorem I (orbit-stabiliser in transitive-group form) and §26; the absence of a single originating paper is consistent with the entry's account and the Frobenius 1887 attribution of the counting lemma
- **117 Class equation** — the classification of groups of order p cubed is quoted, not proved
- **117 Class equation** — wave 4 verification (2026-11-27): the 1897 first edition was checked (§26 states the class equation); Burnside's 1904 p^a q^b proof used character theory, not the class equation, so the discovery section's sentence that the class equation was the tool was corrected on 2026-11-27 to state that Burnside's 1904 proof ran through character theory
- **118 Sylow theorems** — the 1872 date and the scope of Sylow’s original statements were checked against the paper (Mathematische Annalen 5, 584–594, containing all three theorems)
- **119 First isomorphism theorem** — the claim that the numbering of the isomorphism theorems varies between textbooks is confirmed by the Wikipedia comparison of van der Waerden and Durbin against other textbooks (secondary); a survey of editions remains open
- **119 First isomorphism theorem** — wave 4 verification (2026-11-27): the attribution to Noether (1927, Math. Ann. 96, 26-61) and the route through van der Waerden's Moderne Algebra (1930) were checked against the Wikipedia account of the paper and the textbook (secondary); the primary texts were not read line by line
- **120 Quotient groups** — the discovery section's setting was corrected on 2026-11-27; the quotient concept first appears clearly in Hölder's 1889 Mathematische Annalen 34 paper (pp. 26-56) on reducing algebraic equations, not in his later groups-of-small-order papers
- **121 Rings and ideals** — the demonstration's ideal factorisation of six was corrected on 2026-11-27; the second grouping now reads P Q times P-bar Q-bar, which is what makes the two groupings differ
- **122 Finite fields** — the 1830 date and the Galois attribution are checked against galois1830; the 1893 Moore attribution still needs Moore's Chicago congress paper, recorded as moore1893 (added 2026-11-27)
- **122 Finite fields** — the arithmetic of the field with four elements has been independently rechecked (omega times omega equals omega plus one, omega times omega plus one equals one, omega plus one squared equals omega, and x to the fourth minus x equals x times x plus one times x squared plus x plus one); the text still omits a full multiplication table
- **122 Finite fields** — the existence of GF(p to the n) for general n is standardly credited to Serret's 1866 Cours d'algèbre supérieure, which the entry does not name; the credit line for the converse should be reconciled with that genealogy before publication
- **124 Galois theory** — the abstract formulation is now dated to Noether's 1918 paper (Gleichungen mit vorgeschriebener Gruppe; 1917 in some catalogues) and to Artin's treatment of the 1920s; the body was corrected on 2026-11-27
- **124 Galois theory** — the claim that x to the fifth minus x minus one has Galois group the symmetric group is standard but unproved here
- **125 Abel–Ruffini theorem** — the extent of the gap in Ruffini's 1799 argument, and its priority relation to Abel's 1824 memoir, need checking against the originals
- **126 Representation theory** — the chemical and particle-physics examples are named without sources
- **126 Representation theory** — the complete-reducibility claims c2 and c3 rest on Maschke's theorem, recorded as maschke1899 (Mathematische Annalen 52, 363 to 368, added 2026-11-27)
- **127 Lie groups and Lie algebras** — the attributions to Lie and Cartan are now checked against lie1888 and cartan1894; Killing's classification paper (Mathematische Annalen 31 to 36, 1888 to 1890) is recorded as killing1888 (added 2026-11-27)
- **127 Lie groups and Lie algebras** — the physics statements about gauge fields and the Standard Model are summaries without sources
- **128 Yoneda lemma** — an independent category-theory review is required for the covariant and contravariant terminology
- **128 Yoneda lemma** — wave 4 verification (2026-11-27): Mac Lane's note in Categories for the Working Mathematician and his Mathematica Japonica obituary of Yoneda were consulted (secondary accounts); the lemma was named by Mac Lane after Yoneda explained it in 1954, and the 1954 paper carries the module-theoretic form; Yoneda's paper itself was not read page by page
- **129 Euler characteristic** — the cell counts for the torus, Klein bottle and projective plane were recomputed in wave 4 and match the standard cell structures; a geometer's review remains open
- **129 Euler characteristic** — wave 4 verification (2026-11-27): E230's record was checked on the Euler Archive and against Sandifer's How Euler Did It columns (read 1750, published 1758, Novi Commentarii 4, 109-140); priority claims around the formula (Descartes, Legendre) were not examined
- **130 Gauss’s Theorema Egregium** — the date and title of Gauss's memoir were checked (presented to the Royal Society of Göttingen on 8 October 1827 and printed in 1828, Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores 6, 99–146)
- **130 Gauss’s Theorema Egregium** — the derivation of the area formula for a geodesic disc is quoted to leading order; the expansion was checked numerically against the exact spherical value and agrees to six significant figures, but a full formal derivation remains to be shown
- **130 Gauss’s Theorema Egregium** — the worked example omits the Christoffel symbol calculation that produces the curvature formula; the formula itself was checked and is correct
- **131 Gauss–Bonnet theorem** — the attribution of the geodesic-triangle case to Gauss (Disquisitiones generales, 1827) and of the boundary extension to Bonnet (1848) was checked against the recorded works and confirmed
- **131 Gauss–Bonnet theorem** — the corner terms of the triangulation derivation are implicit rather than written out; the derivation itself was checked and the cancellation is correct
- **131 Gauss–Bonnet theorem** — the curvature formula for the standard torus is quoted without deriving it from the metric; the formula itself was checked and is correct
- **132 Jordan curve theorem** — Jordan's proof and its gap are recorded; the first rigorous proof, Veblen 1905 (Transactions of the American Mathematical Society 6, 83 to 98), is recorded as veblen1905 (added 2026-11-27)
- **132 Jordan curve theorem** — the Alexander horned sphere source is confirmed (Alexander, Proceedings of the National Academy of Sciences 10, 1924, pages 8 to 10), recorded as alexander1924 (added 2026-11-27); a figure still needs to be drawn under design/figures/
- **132 Jordan curve theorem** — the claim that a Jordan curve may enclose a region of positive area is supported by Osgood 1903 (Transactions of the American Mathematical Society 4, 107 to 112), recorded as osgood1903 (added 2026-11-27)
- **133 Brouwer fixed-point theorem** — the date and publication of Brouwer's paper were checked (Mathematische Annalen 71, 1911, 97–115); earlier special cases are due to Poincaré (1886), Bohl (1904) and Hadamard (1910)
- **133 Brouwer fixed-point theorem** — the worked retraction example contained an arithmetic slip, corrected on 2026-11-27; the image of (0.4, 0.1) under the stated map is (0.53, 0.32), giving d = (-0.13, -0.22), t ≈ 4.874 and r(x) ≈ (-0.234, -0.972)
- **134 Borsuk–Ulam theorem** — Borsuk's paper and its exact statement were checked (Fundamenta Mathematicae 20, 1933, 177–190; the antipodal result is Satz II, with the conjecture attributed to Ulam in a footnote)
- **134 Borsuk–Ulam theorem** — the cohomology argument in the insight section was checked (the coefficient field and the isomorphism on degree-n cohomology are correct), but the body should name the normalised difference map whose descent to projective space makes the argument work
- **134 Borsuk–Ulam theorem** — the ham sandwich derivation asserts continuity of the bisecting line and needs a proof or a reference; the continuity is standard and treated in Stone–Tukey 1942
- **135 Hairy-ball theorem** — the origin and first appearance of the name hairy-ball theorem are not established here
- **135 Hairy-ball theorem** — wave 4 verification (2026-11-27): Hopf's paper was checked from the printed text (received 11 August 1925, published Math. Ann. 96, 1927, 225-250); the paper credits Poincare with the surface case and Brouwer with the sphere case; the record's submission year is 1925, and the popular citation year 1926 explains the display
- **136 Invariance of domain** — Lebesgue's 1911 note on the non-applicability of two domains (Mathematische Annalen 70, 166 to 168) is recorded as lebesgue1911 (added 2026-11-27); the dispute narrative should be checked against it and Brouwer's 1911 reply before the sequence is stated as settled
- **137 Fundamental group** — claims c2 to c6 now carry basis hatcher2002, whose first chapter covers the fundamental group, van Kampen's theorem and covering spaces; the individual theorem locations within the book were not checked page by page
- **137 Fundamental group** — the date and content of Poincaré's 1895 memoir were checked (Analysis situs, Journal de l'École Polytechnique, second series, volume 1, pages 1–123; the fundamental group is defined in section 12)
- **139 Cohomology** — the cup-product attributions are verified — Alexander, On the connectivity ring of an abstract space, Ann. of Math. 37, 1936, 698–708; Kolmogorov, Homologiering des Komplexes und des lokal-bikompakten Raumes, Mat. Sb. 1(43):5, 1936, 701–706; Whitney, On products in a complex, Ann. of Math. 39, 1938. Čech 1932 and de Rham 1931 are recorded in research/references.bib; keys alexander1936, kolmogorov1936, whitney1938 added 2026-11-27
- **140 Poincaré duality** — Poul Heegaard's 1898 dissertation, which found the error, is now recorded in research/references.bib as heegaard1898
- **141 Generalised Stokes theorem** — claims c1 to c4 lack a supporting source; a modern manifolds textbook (key lee2012, added 2026-11-27) would close them
- **141 Generalised Stokes theorem** — the Thomson–Stokes 1854 transmission is documented in Katz (1979), but that source is now in research/references.bib (key katz1979, added 2026-11-27)
- **141 Generalised Stokes theorem** — the partition-of-unity step in the proof sketch is asserted rather than carried out
- **142 Knot invariants** — the HOMFLY polynomial is verified as a joint 1985 publication of four independent groups (Freyd–Yetter, Hoste, Lickorish–Millett, Ocneanu; Bull. Amer. Math. Soc. 12, 239–246) but has no recorded source in research/references.bib
- **142 Knot invariants** — the attribution of the knot tables to Tait and Little is verified against their published tables (Tait 1877, Trans. Roy. Soc. Edin. 28; Little 1885, Trans. Connecticut Acad. Sci. 18) but the primary sources are recorded in research/references.bib (added 2026-11-27)
- **142 Knot invariants** — whether the Jones polynomial detects the unknot remains open (checked against Dasbach–Hougardy 1997 and the Ohtsuki problem list); a citable survey should be recorded in research/references.bib before publication
- **143 Classification of surfaces** — claims c1–c6 were checked mathematically on 2026-11-27 and hold as stated; c1–c5 still carry no recorded source (a modern survey such as Gallier–Xu 2013 is recorded (gallier2013, added 2026-11-27))
- **143 Classification of surfaces** — the attribution of the orientable classification to Möbius (1861) and Jordan (1866) and of the non-orientable case to Klein (1870s–1882) is verified against secondary accounts; the primary sources (jordan1866, klein1882, listing1861) are recorded in research/references.bib (added 2026-11-27)
- **143 Classification of surfaces** — the induction in the insight section is a sketch; the existence lemma for a non-separating curve is asserted, not proved
- **143 Classification of surfaces** — the undecidability of the homeomorphism problem for closed four-manifolds is verified against Markov's 1958 note (Dokl. Akad. Nauk SSSR 121, 218–220), which is recorded in research/references.bib (added 2026-11-27)
- **144 Poincaré conjecture and Ricci flow** — geometrisation is verified as stated: the eight-geometry decomposition is Thurston’s conjecture proved in Perelman’s preprints, and the classification of closed three-manifolds follows; the verification expositions (Cao–Zhu, Morgan–Tian, Kleiner–Lott) are not recorded in research/references.bib
- **144 Poincaré conjecture and Ricci flow** — the sequence from Poincaré’s 1904 complement through Smale (1961), Freedman (1982), Hamilton (1982) and Perelman (2002–2003) is verified against the literature; Smale, Freedman and Hamilton have no recorded source in research/references.bib
- **145 Kolmogorov probability axioms** — the Vitali argument that some subsets of the unit interval cannot be events is cited without its construction
- **145 Kolmogorov probability axioms** — the claim that a finitely additive uniform measure on the integers needs a choice principle should be checked by a set theorist (key billingsley1995, added 2026-11-27, for claims c2 and c4)
- **145 Kolmogorov probability axioms** — the relation between Kolmogorov's 1933 monograph and earlier axiomatisations, including von Mises's frequency theory, needs primary-source checking (keys bertrand1889 and mises1919, added 2026-11-27, for the people records)
- **146 Bayes’ theorem** — an independent probability review is required for the conditional-probability exposition
- **146 Bayes’ theorem** — wave 4 verification (2026-11-27): the Royal Society publication record was checked (Phil. Trans. 53, 1763, 370-418; read 23 December 1763; Price's letter to Canton printed with the essay); the essay's text was not analysed page by page, and later interpretations (Laplace onward) are outside this entry's scope
- **147 Law of total probability** — no single date is recorded here: the rule predates its name, and the entry traces it through seventeenth- and eighteenth-century probability rather than to one publication
- **147 Law of total probability** — the claim that the label "law of total probability" is a twentieth-century textbook convenience is unchecked; the earliest printed use has not been traced
- **150 Poisson distribution** — the horse-kick dataset is cited as a standard illustration without its original table
- **151 Normal distribution** — the claim that the Gaussian is the only stable law with finite variance is stated without its proof
- **151 Normal distribution** — the nineteenth-century spread of the name normal and the anthropometric applications of claim c5 await a source (key stigler1986 proposed)
- **152 Law of large numbers** — the distinction between the weak and strong laws is stated but the almost-sure proof is only sketched in the entry body
- **152 Law of large numbers** — the simulation figures of claim c4 were computed with an unpublished seed and cannot be reproduced exactly; an independent run reproduces the claimed scale
- **153 Central limit theorem** — the Lindeberg, Pólya and Berry–Esseen attributions rest on secondary accounts and still need sources in research/references.bib (keys lindeberg1922 and polya1920 proposed)
- **153 Central limit theorem** — the characteristic-function argument is a sketch and needs a probabilist's review before the entry advances
- **154 Markov chains** — the Hastings 1970 and PageRank 1998 attributions are now recorded in research/references.bib
- **154 Markov chains** — the Perron-Frobenius argument is only named, not proved, in the entry
- **155 Brownian motion** — Bachelier 1900, Wiener 1923 and Itô 1944 are verified against the literature (added 2026-11-27) (bachelier1900, wiener1923, ito1944) (added 2026-11-27); Brown and Einstein already rest on brown1828 and einstein1905
- **155 Brownian motion** — the claim that Brownian paths have infinite variation is asserted from the divergence of the expected variation, not proved path by path
- **155 Brownian motion** — the simulation numbers in the demonstration were reproduced during the 2026-11-27 review and agree with the claimed values to the stated precision
- **157 Markov’s inequality** — Markov's own paper is now recorded in research/references.bib as markov1884
- **157 Markov’s inequality** — the sharpness and tail-decay claims (c3 and c5) lack a recorded source
- **158 Chebyshev’s inequality** — the purpose of Des valeurs moyennes is confirmed by Chebyshev's own 1874 statement, quoted second-hand from Seneta 2013
- **159 Chernoff bounds** — the earlier appearance of the exponential-moment argument in Lundberg's risk theory and Cramér's 1938 theorem awaits a source in research/references.bib (key cramer1938 proposed)
- **160 Fisher information and Cramér–Rao bound** — Cramér's 1946 book is verified as the independent statement of the bound but has no entry in research/references.bib yet (key cramer1946 proposed)
- **160 Fisher information and Cramér–Rao bound** — the uniform-distribution counterexample computes correctly, but a citation for the standard treatment of non-regular models is still missing (key cramer1946 proposed)
- **162 Mutual information** — the upward-bias source (Treves and Panzeri 1995) is now recorded in research/references.bib
- **163 Kullback–Leibler divergence** — claims c5 and c6 now have recorded sources (kullback1959 and blei2017); assigning them as the claim basis needs a page-level check
- **163 Kullback–Leibler divergence** — the priority of the 1951 paper against the earlier coding uses and Jeffreys’s 1940s expression was checked against the recorded works but not against the original texts
- **165 Shannon channel-capacity theorem** — the sphere-packing argument is a heuristic sketch, checked here for internal consistency, and still needs a check against a rigorous converse
- **166 Nyquist–Shannon sampling theorem** — the 1928, 1933, 1949 and earlier interpolation sources are verified against the published papers (Nyquist 1928; Whittaker 1915; Kotelnikov 1933; Shannon 1949); Whittaker and Kotelnikov have no recorded source in research/references.bib
- **167 Fourier transform** — the Lagrange objection is corroborated by secondary accounts but has no source in research/references.bib (key grattan1972 proposed)
- **170 Turing machine** — checked in wave 4 - Turing 1936 read against the paper text (machine definition in sections 1-2, universal machine in sections 6-7, diagonal argument in section 8, thesis arguments in section 9); Post 1936 read against the paper text (independent formulation, confirmed by the journal's editorial note)
- **170 Turing machine** — checked in wave 4 - the binary-increment demonstration recomputed (1011 to 1100 in three steps; 111 to 1000 in four steps)
- **171 Church–Turing thesis** — an independent computability-theory review is required for the distinction between the thesis and physical-computation claims
- **171 Church–Turing thesis** — checked in wave 4 - Church 1936 and Turing 1936 publication records verified; Turing's section 9 and the appendix read against the paper text
- **172 Halting problem** — checked in wave 4 - Turing 1936 section 8 read against the paper text (his term circular machine confirmed); Church 1936 concurrent unsolvability verified; the diagonal demonstration re-checked
- **172 Halting problem** — the malware-detector application is standard folklore and needs a named source before publication
- **173 Gödel’s first incompleteness theorem** — checked in wave 4 - Godel 1931 (Monatshefte 38, 173-198), Rosser 1936 (Journal of Symbolic Logic 1, 87-91) and Gentzen 1936 (Mathematische Annalen 112, 493-565) publication records verified; the toy coding recomputed (431, 221, 22131, 434 digits)
- **173 Gödel’s first incompleteness theorem** — the statement that G is true in the standard model needs a model-theory review for its precise formulation
- **174 Gödel’s second incompleteness theorem** — checked in wave 4 - Godel 1931 contains both theorems (the second as Theorem XI, sketched); the Hilbert-Bernays derivability conditions located in Grundlagen der Mathematik II, 1939 (per Sieg and Ravaglia's account and Lob's own citation); Lob 1955 (Journal of Symbolic Logic 20, 115-118) verified; the 1.1 times ten to the 40 string count recomputed
- **174 Gödel’s second incompleteness theorem** — the claim that set theory proves the consistency of arithmetic needs a precise statement of the metatheory and a model-theory review
- **175 Kolmogorov complexity** — Chaitin's 1966 JACM paper and his 1974 JACM paper on the limits of formal systems are missing from research/references.bib (proposed in the claim-check report); claim c6 and the Chaitin attribution stay basis-unverified until they are added
- **175 Kolmogorov complexity** — the attribution of the definition to Solomonoff, Kolmogorov and Chaitin, and the relation between their formulations, need primary-source checking
- **176 P versus NP** — the 1956 Gödel letter, its exact wording and its relation to the later formulation need primary-source checking
- **177 Picard–Lindelöf theorem** — the Cauchy, Lipschitz and Lindelöf attributions are verified against published sources but have no entries in research/references.bib (keys cauchy1835, lipschitz1876, lindelof1894 proposed)
- **178 Laplace transform** — checked in wave 4 - Laplace 1812 and Heaviside's Electromagnetic Theory volume 1, 1893 verified against publication records; Lutzen's historical account of Laplace's 1812 explanation of the operational methods consulted; the worked example recomputed (partial fractions, the three checks, Y of zero equals three halves, y of one equals 0.60042)
- **178 Laplace transform** — the body said Heaviside manipulated the symbol s, but his operator was p; the body now says so (fixed on 2026-11-27)
- **178 Laplace transform** — the convergence condition is stated only for exponentially bounded signals and needs a fuller review
- **179 Sturm–Liouville theory** — checked in wave 4 - Sturm 1836 (JMPA 1, 106-186) and Liouville 1836 (JMPA 1, 253-265) read against the numdam scans; Liouville's memoir states infinitely many real eigenvalues, weighted orthogonality and the zero-count; the Rayleigh quotient example recomputed (ten against pi squared 9.8696, an excess of 1.3 per cent)
- **179 Sturm–Liouville theory** — the Rayleigh minimisation principle needs a named source (Rayleigh's Theory of Sound, proposed)
- **179 Sturm–Liouville theory** — the body said Fourier wrote the sine series two decades earlier, in 1822, which is fourteen years; the body now says fourteen years (fixed on 2026-11-27)
- **179 Sturm–Liouville theory** — the body said the two 1836 papers were written independently, but Liouville's memoir builds on Sturm's; the body now says so (fixed on 2026-11-27)
- **180 Green’s functions** — the distributional reading of the delta source needs review by a mathematician working with distributions
- **181 Laplace equation** — the Laplace 1780s attribution is verified against published sources but has no entry in research/references.bib (key laplace1785 proposed)
- **182 Poisson equation** — the relation between Poisson’s 1813 memoir and Gauss’s 1839 flux-law memoir rests on the recorded titles, as neither original was read page by page
- **183 Heat equation** — checked in wave 4 - the 1807 memoir and the 1822 book verified (Fourier's own 1822 preface records the memoir handed to the Institut de France at the end of 1807; the book, Firmin Didot, Paris, 1822); the copper-rod arithmetic recomputed (decay rate 1.086 times ten to the minus 3 per second, time constant 921 seconds, half-life 638 seconds, amplitudes 0.521 and 0.074)
- **183 Heat equation** — the backward-equation claim needs a named parabolic-theory source
- **183 Heat equation** — the decay times assume a constant diffusivity for copper, which holds only over a limited temperature range
- **184 Wave equation** — the Euler and Daniel Bernoulli roles in the priority dispute are verified against published accounts but have no entries in research/references.bib (keys euler1748, dbernoulli1753 proposed)
- **184 Wave equation** — the small-amplitude derivation from tension and linear density is asserted, not carried out
- **185 Navier–Stokes equations** — Navier's and Stokes's derivations check against navier1822 and stokes1845 (read 1822 and 1845, published 1827 and 1849); Euler's 1757 memoir is verified but has no entry in research/references.bib yet (key euler1757 proposed)
- **186 Reaction–diffusion equations** — the Kolmogorov–Petrovsky–Piskunov paper of 1937 and the Castets 1990 experiment are verified but have no entries in research/references.bib yet (keys kpp1937 and castets1990 proposed)
- **186 Reaction–diffusion equations** — the two-species demonstration is a linearised calculation and does not show that the nonlinear system settles into a pattern
- **187 Logistic map** — the Ulam–von Neumann and Metropolis–Stein–Stein attributions are verified against published sources but have no entries in research/references.bib (keys ulam1947, metropolis1973 proposed)
- **188 Lorenz equations** — the demonstration’s linearisation at the origin and the insight section’s saddle account were corrected on 2026-11-27 after verification; the characteristic polynomial has constant term −720 with eigenvalues −22.83, −2.667 and +11.83 (two contracting, one expanding)
- **189 Lyapunov exponent** — the 1968 multiplicative ergodic theorem attribution rests on the recorded Transactions of the Moscow Mathematical Society entry, which was not read in the original
- **190 Feigenbaum universality** — the logistic and sine cascade figures were recomputed and match the entry; the convecting-helium ratio claim was corrected on 2026-11-27 to the literature values (mercury 4.4 plus or minus 0.1 in Libchaber, Laroche and Fauve 1982; liquid helium about 3.5 from four doublings)
- **191 Mandelbrot set** — the current status of the MLC conjecture needs checking against the latest literature before the entry advances
- **192 KAM theorem** — the claim about plasma and accelerator applications is stated generally and needs a specific, checkable source
- **192 KAM theorem** — the claim that the lost tori leave a web of chaotic layers is stated qualitatively and needs a dedicated source
- **193 Newton’s second law** — the paraphrase of Newton’s second law should be compared with the 1687 Latin and a published translation before publication
- **194 Newton’s universal gravitation** — the Bertrand 1873 closed-orbit theorem, Einstein's 1915 Mercury calculation and the modern CODATA value of G lack entries in research/references.bib (proposed in the claim-check report); claims c3, c5 and c6 stay basis-unverified until then
- **194 Newton’s universal gravitation** — the claim that Newton delayed publication over a wrong figure for the Earth’s radius is traditional and needs a primary source
- **194 Newton’s universal gravitation** — the priority dispute with Hooke needs its recorded source checked and a reading of the relevant correspondence before the discovery section can be treated as settled
- **195 Kepler’s third law** — every figure in the demonstration was recomputed (Earth 2.97 × 10⁻¹⁹, Mars 2.97 × 10⁻¹⁹, 4π²/(GM) = 2.97 × 10⁻¹⁹, the Moon-mass correction to 5.96 × 10²⁴ kg) and matches; the constants agree with the IAU heliocentric GM (1.327 × 10²⁰ m³ s⁻²), the Moon/Earth ratio 1/81.3 and CODATA 2022 G
- **195 Kepler’s third law** — the wonder's agreement claim holds with the unrounded values (ratio 1.001) but is 2.5 per cent with the rounded figures actually quoted; the body now says within a few per cent, and the first-two-laws sentence records the Epitome (fixed on 2026-11-27)
- **196 Conservation of energy** — the Leibniz, Joule and Pauli attributions are verified but their primary sources (leibniz1686, joule1850, pauli1930) are recorded in research/references.bib (added 2026-11-27)
- **196 Conservation of energy** — the remark about energy in a general curved spacetime is standard and correct as stated but awaits a dedicated relativity review before the entry advances
- **197 Conservation of momentum** — the attributions to Descartes (Principia philosophiae, 1644) and Huygens (De motu corporum ex percussione, completed 1656, published 1703) are verified against standard accounts; the primary sources (descartes1644, huygens1703) are recorded in research/references.bib (added 2026-11-27)
- **197 Conservation of momentum** — the field-momentum claim matches Maxwell's 1865 paper, now recorded as the basis for claim c5; review by a mathematical physicist remains before publication
- **198 Conservation of angular momentum** — the claim that internal torques cancel needs a careful statement of the strong form of Newton’s third law, which the entry currently assumes
- **199 Principle of least action** — claims c2, c4 and c6 were checked mathematically on 2026-11-27; the body's saddle explanation was corrected from the natural-period claim (4 s longer than 2π s, false) to the conjugate point at π seconds, and the perturbation arithmetic was recomputed and confirmed
- **199 Principle of least action** — the path-integral remark in the significance section is stated as a limit; the recorded source is feynman1948
- **200 Euler–Lagrange equation** — the division of credit checks against the record (Euler 1744; Lagrange's letter to Euler of 12 August 1755, published 1762; Mécanique analytique 1788), but the Lagrange sources have no entries in research/references.bib yet (keys lagrange1762 and lagrange1788 proposed)
- **201 Hamilton’s equations** — the attribution of the term symplectic to twentieth-century geometry needs a citable source
- **202 Noether’s theorem** — an independent mathematical-physics review is still required for the assumptions and field-theory terminology
- **202 Noether’s theorem** — the 1918 paper (Invariante Variationsprobleme, presented by Klein on 26 July 1918, Nachrichten Göttingen, pp. 235–257) and the two theorems were checked against the paper’s own statements, via English renderings (Kosmann-Schwarzbach 2011; arXiv:1902.01989); claims c1 and c4 now rest on noether1918
- **202 Noether’s theorem** — the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication details
- **202 Noether’s theorem** — the mechanical derivations (dH/dt equals minus the partial time derivative of L, and the oscillator example) were recomputed and are correct
- **203 Maxwell’s equations** — Hertz's 1887–88 wave experiments and Einstein's 1905 paper are cited in prose but recorded in research/references.bib (added 2026-11-27) (hertz1888, einstein1905 proposed)
- **203 Maxwell’s equations** — the relation between Maxwell’s original twenty-equation form and the modern vector form is verified in outline; a primary-source comparison remains open
- **203 Maxwell’s equations** — the sign conventions and unit system are stated for SI; Gaussian-unit forms differ
- **204 Gauss’s law** — the equivalence of the flux law with Coulomb’s law for static fields is asserted, not proved in full
- **204 Gauss’s law** — the priority between Cavendish, Coulomb and Gauss rests on secondary accounts, and the bib needs entries for Coulomb’s 1785 memoir and Maxwell’s 1879 edition of Cavendish’s electrical researches
- **205 Faraday’s law** — the priority between Faraday and Henry rests on secondary accounts, and the bib needs entries for Henry’s 1832 Silliman’s Journal paper and Neumann’s 1845 Academy paper
- **205 Faraday’s law** — the rotating-coil formula quoted in the significance is stated without derivation
- **205 Faraday’s law** — the treatment of motional versus transformer electromotive force is a sketch and needs a physicist’s review
- **206 Lorentz force** — relativistic corrections to the circular motion are mentioned but not calculated
- **206 Lorentz force** — the Coulomb 1785 memoir and a standard electrodynamics textbook are missing from research/references.bib (proposed in the claim-check report); claims c2-c6 and the Coulomb attribution stay basis-unverified until then
- **206 Lorentz force** — the attribution of the force law to Lorentz rather than to Heaviside or others needs primary-source checking
- **206 Lorentz force** — the statement that the force follows from a Lagrangian is given without deriving the Euler–Lagrange equations
- **207 Bernoulli equation** — claims c2 to c5 now carry basis batchelor1967 (An Introduction to Fluid Dynamics, Cambridge University Press, 1967) and c6 carries babinsky2003 (How do wings work?, Physics Education 38, 497-503); both added 2026-11-27
- **207 Bernoulli equation** — the attribution of the streamline integral to Bernoulli rather than to Euler needs primary-source checking
- **207 Bernoulli equation** — the claim that Bernoulli’s equation does not by itself explain aerodynamic lift is stated without a full aerodynamic argument
- **207 Bernoulli equation** — the derivation assumes constant density, which fails for gases above roughly a third of the speed of sound
- **208 Reynolds number** — the Purcell 1977 and Stokes 1851 references are recorded in research/references.bib (added 2026-11-27); claim c5 and the Stokes and Purcell attributions stay basis-unverified until they are added
- **208 Reynolds number** — the critical Reynolds number for pipe flow is quoted as a range and depends on disturbance level; it needs an engineering source
- **208 Reynolds number** — the dynamic-similarity argument omits surface roughness, compressibility and surface tension
- **209 Lorentz transformation** — the bib lacks keys for Voigt 1887 and Poincaré 1905, so those attributions stay unverified in the record until voigt1887 and poincare1905 are added to research/references.bib
- **209 Lorentz transformation** — the derivation sketch assumes that the coordinate map is linear without deriving that assumption from the two postulates
- **210 Spacetime interval** — the demonstration covers only boosts along one axis and should be checked for the general case
- **210 Spacetime interval** — the transition from the constant interval to a metric tensor is asserted rather than derived
- **211 Time dilation and length contraction** — the FitzGerald 1889, Ives-Stilwell 1938, Frisch-Smith 1963 and Hafele-Keating 1972 references are recorded in research/references.bib (added 2026-11-27); claims c4 and c5 stay basis-unverified until they are added
- **211 Time dilation and length contraction** — the historical claims about FitzGerald, Ives and Stilwell, and the airborne-clock experiments still need source records; the Lorentz 1892 attribution is now recorded against lorentz1892
- **211 Time dilation and length contraction** — the light-clock argument assumes a particular clock design and needs a remark on why the result is independent of the mechanism
- **211 Time dilation and length contraction** — the treatment of acceleration is confined to the statement that the travelling clock reads less, without integrating proper time
- **212 Mass–energy equivalence** — the claim about the proton mass budget needs a particle-physics review
- **212 Mass–energy equivalence** — the numerical mass defect uses a round figure of 200 MeV per fission and should be checked against evaluated nuclear data
- **213 Relativistic energy–momentum relation** — the account of Dirac’s 1928 construction is a summary and needs a mathematical-physics review; the paper itself is verified (Proc. R. Soc. A 117 (1928) 610–624)
- **213 Relativistic energy–momentum relation** — the claim that a neutrino is only approximately massless should be checked against current oscillation data
- **213 Relativistic energy–momentum relation** — the threshold discussion in the significance is qualitative and needs a worked collider example
- **214 Equivalence principle** — the Einstein 1911 light-deflection paper, the Pound-Rebka 1960 measurement and the Eötvös 1890 and 1922 papers are missing from research/references.bib (proposed in the claim-check report); claims c3-c6 stay basis-unverified until they are added
- **214 Equivalence principle** — the historical discussion of Galileo and Eötvös needs primary and secondary sources before it can be trusted
- **214 Equivalence principle** — the light-deflection calculation is a heuristic order-of-magnitude argument and should be replaced or backed by a derivation
- **214 Equivalence principle** — the statement distinguishes the weak and strong forms only briefly and needs a review for the precise formulations
- **215 Geodesic equation** — the Christoffel symbols for the two-sphere are quoted without showing every metric derivative
- **215 Geodesic equation** — the reduction from the full geodesic equation to Newtonian motion is checked for radial motion only
- **216 Einstein field equations** — the claim that six components propagate is stated without counting the constraints in detail
- **216 Einstein field equations** — the curvature radius was rechecked on 2026-11-27; one over the square root of 1.03 times 10 to the minus 22 per square metre is about 10 to the 11 metres, two thirds of an astronomical unit; the body now says so
- **216 Einstein field equations** — the weak-field reduction is carried out only for dust in the Newtonian gauge, not for a general source
- **217 Schwarzschild solution** — Droste’s independent 1916–1917 paper is verified, but the bib needs droste1917, oppenheimer1939 and eht2019 keys before the record can cite them
- **217 Schwarzschild solution** — the closed-form value of the proper-distance integral is quoted numerically, not derived step by step
- **218 Gravitational time dilation** — the satellite-navigation figures use a circular orbit and neglect eccentricity and Earth’s rotation
- **219 Gravitational waves** — the strain estimate uses an optimal-orientation prefactor and is accurate only to order of magnitude
- **220 Friedmann equations** — the age integral is evaluated numerically from the stated parameters, not from a closed-form solution
- **220 Friedmann equations** — the curvature figure of 0.002 matches the Planck 2018 one-sigma constraint (0.0007 plus or minus 0.0019) rather than the 95 per cent limit; the wording should be reviewed at editorial
- **221 Hubble–Lemaître law** — Lemaître’s 1927 estimate and the content of the 1931 English translation need primary-source checking before the discovery section is final
- **221 Hubble–Lemaître law** — the Slipher 1917, Planck 2020 and Riess 2022 references, and the 1931 English translation of Lemaître's paper, are missing from research/references.bib (proposed in the claim-check report); claims c3 and c4 stay basis-unverified until they are added
- **221 Hubble–Lemaître law** — the claim that the linear law is accurate to a few per cent between ten megaparsecs and a redshift of a tenth should be checked against a standard review
- **222 Cosmological constant** — the 1998 supernova results have been checked against Riess et al. 1998 (Astronomical Journal 116, 1009) and Perlmutter et al. 1999 (Astrophysical Journal 517, 565); the proposed bib entries await addition to research/references.bib
- **222 Cosmological constant** — the numerical value of the constant is computed here from an assumed expansion rate and density fraction, not taken from a data release
- **222 Cosmological constant** — the remark usually translated as Einstein’s “biggest blunder” is second-hand and needs a primary source before it is quoted
- **223 Bekenstein–Hawking entropy** — the account of Hawking's initial opposition to the entropy proposal rests on secondary reports and must be checked before publication
- **224 Hawking temperature** — no observation of Hawking radiation exists; the entry must not be read as reporting a measured effect
- **224 Hawking temperature** — the 1974 Nature letter states the temperature with a prefactor that differs by a factor of two from the settled formula; the displayed eight-pi form rests on the 1975 paper
- **224 Hawking temperature** — the numerical lifetime uses the blackbody approximation and omits greybody factors, which change it by factors of order unity
- **226 de Broglie wavelength** — Einstein’s endorsement of the relation needs a primary-source record; recorded as einstein1925 (the second quantum-gas paper, Sitzungsberichte der Preußischen Akademie der Wissenschaften, 1925, pages 3–14)
- **226 de Broglie wavelength** — claims c1, c3 and c5 now carry basis debroglie1924 and c4 carries davisson1927; George Paget Thomson’s 1927 film-diffraction paper is recorded as thomson1927 (added 2026-11-27)
- **226 de Broglie wavelength** — the accident-of-a-broken-vacuum-system story about the Davisson–Germer discovery remains unverified; davisson1927 documents the diffraction but not the laboratory narrative
- **226 de Broglie wavelength** — the translation-generator argument of claim c2 rests on the modern formalism and needs a textbook record; recorded as dirac1930 (The Principles of Quantum Mechanics)
- **227 Schrödinger equation** — the Hamilton-Jacobi motivation is taken from secondary accounts and needs a primary-source record
- **229 Superposition principle** — the two-slit numbers are illustrative and are not tied to a specific published experiment
- **230 Heisenberg uncertainty principle** — claims c1 and c3 now carry bases kennard1927 and heisenberg1927; c2 and c4 remain unsourced (proposals are robertson1929 and mandelstam1945, Journal of Physics USSR 9, 249–254), and the confinement estimate of c5 needs a textbook record (proposal is heisenberg1930, The Physical Principles of the Quantum Theory)
- **230 Heisenberg uncertainty principle** — the account of error–disturbance relations is compressed and needs a quantum-optics review
- **231 Canonical commutation relation** — every demonstration number (the h bar over two bound, the electron and bead velocity spreads, the six-times-ten-to-the-eight-year figure) was recomputed and matches
- **231 Canonical commutation relation** — the Born–Jordan paper (Z. Phys. 34, 858–888, 1925) is verified to contain the commutation relation pq minus qp equals h over two pi i, and Dirac’s 1925 paper (Proc. R. Soc. A 109, 642–653) to identify the commutator with the Poisson bracket up to ih over two pi; both checked through secondary studies of the papers
- **231 Canonical commutation relation** — the derivation is checked only in the position representation, and the domain questions for unbounded operators need a functional-analysis review
- **232 Pauli exclusion principle** — claim c3 now carries basis pauli1925; the antisymmetry claims c1–c2 rest on Heisenberg’s and Dirac’s 1926 papers and Slater’s 1929 determinant paper, recorded as heisenberg1926, dirac1926 and slater1929 (added 2026-11-27)
- **232 Pauli exclusion principle** — the copper Fermi energy of claim c4 is standard tabulated data (Ashcroft and Mermin, Solid State Physics, Table 2.1, gives 7.00 eV); recorded as ashcroft1976, and the white-dwarf claim c5 as fowler1926 (Monthly Notices of the Royal Astronomical Society 87, 114–122)
- **232 Pauli exclusion principle** — the reproduction of the periodic table ignores the Madelung ordering rule, which needs its own treatment
- **232 Pauli exclusion principle** — the stability-of-matter and white-dwarf claims need a mathematical-physics and astrophysics review
- **234 Dirac equation** — the derivation of g equals two from the nonrelativistic limit is summarised rather than carried out
- **234 Dirac equation** — the electron g-factor 2.00231930436 and the anomaly (g−2)/2 = 0.00116 are the CODATA 2022 values (codata2022); the body’s sentence mislabelled the anomaly as the difference; it now distinguishes g minus 2 equals 0.00232 from the anomaly (g minus 2) over 2 equals 0.00116 (fixed on 2026-11-27)
- **234 Dirac equation** — the natural-units convention and metric signature are stated in prose, because the expression itself does not encode them
- **234 Dirac equation** — the plane-wave numbers (1.123 MeV, 0.612 MeV, 0.890c) and the squaring of the Dirac operator were recomputed and match
- **235 Antimatter prediction** — the charge-conjugation identity is verified only in the standard representation of the gamma matrices
- **236 Feynman path integral** — the numerical examples use a free particle only and do not test an interacting theory
- **236 Feynman path integral** — the path-integral measure and the time-slicing limit are described informally and need a rigorous treatment
- **237 Bell’s theorem** — an independent quantum-foundations review is still required for the assumptions behind the CHSH formulation
- **237 Bell’s theorem** — the CHSH bound (absolute S at most two) and the quantum maximum two root two were re-derived and match the entry
- **237 Bell’s theorem** — the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication records
- **238 Yang–Mills theory** — Wilson’s 1974 lattice paper (Physical Review D 10, 2445) and the Clay problem statement of Jaffe and Witten are verified (added 2026-11-27) there
- **238 Yang–Mills theory** — the claim that Pauli reached a similar construction in unpublished work rests on second-hand accounts and needs a primary source; the secondary accounts of Pais (1986) and Enz (2002) are verified (added 2026-11-27)
- **238 Yang–Mills theory** — the covariance check in the demonstration is a numerical test on a two-dimensional slice, not a general proof
- **238 Yang–Mills theory** — the one-loop running quoted here omits quark-threshold and two-loop corrections
- **238 Yang–Mills theory** — the strong coupling value 0.1179 and the one-loop running follow the Particle Data Group review (Workman et al., PTEP 2022, 083C01), (added 2026-11-27) there
- **239 Higgs mechanism** — the bib needs guralnik1964, anderson1963, pdg2022 and degrassi2012 keys; the naming convention still rests on secondary accounts
- **239 Higgs mechanism** — the metastability estimate depends on the top quark mass and on higher-order corrections not reviewed here
- **239 Higgs mechanism** — the numerical values in the demonstration are a reconstruction from measured masses, not a prediction, and scheme dependence of the couplings is not treated
- **240 Standard Model Lagrangian** — the parameter count of nineteen excludes neutrino masses, which the minimal renormalisable Lagrangian cannot accommodate
- **241 Ideal gas law** — claims c2 and c3 now carry basis maxwell1860 (Illustrations of the dynamical theory of gases, Philosophical Magazine 19, 19-32) and c4 carries vanderwaals1873 (Over de continuiteit van den gas- en vloeistoftoestand, Leiden) are proposed
- **241 Ideal gas law** — the kinetic derivation assumes a cubical box and neglects molecular collisions, and needs a reviewer's note on that simplification
- **242 First law of thermodynamics** — every number in the four-step cycle (1729 J, −1247 J, −1153 J, 576 J, efficiency 0.194, Carnot cap 1/3, the enclosed-area check) was recomputed and matches
- **242 First law of thermodynamics** — the priority disputes among Mayer, Joule and Helmholtz rest on standard secondary accounts and lack primary-source checking
- **242 First law of thermodynamics** — the sign convention used here is the physics convention and differs from most chemistry texts; a reviewer should confirm the entry states this clearly enough
- **243 Second law of thermodynamics** — the demonstration was recomputed and one rounding slip was corrected on 2026-11-27; the separation cost now uses the unrounded entropy change of 101.5 joules per kelvin, which gives 29.7 kilojoules
- **243 Second law of thermodynamics** — the entry gives the law as a proposition and needs a reviewer to confirm that the statistical caveat is stated strongly enough
- **244 Boltzmann entropy** — every figure in the demonstration (30 k_B ln 2, ln of 100 choose 50, the Stirling check, R ln 2 equals 5.763, R ln three halves equals 3.37) was recomputed and matches, the body’s Stirling-correction figure for one mole was corrected on 2026-11-27 from about 34.5 to the correct value of about 27.6
- **245 Partition function** — claims c1–c3 now carry basis gibbs1902; Boltzmann’s exponential weighting is recorded as boltzmann1868 (added 2026-11-27)
- **245 Partition function** — the attribution of the letter Z and the term Zustandssumme to a particular author awaits a check against the recorded works
- **245 Partition function** — the derivation assumes weak coupling to a reservoir and needs a reviewer’s note on that idealisation
- **245 Partition function** — the non-analyticity claim c5 is recorded as leeyang1952 (added 2026-11-27) (Physical Review 87, 404 and 410), and the textbook derivations of c4 and c6 as blundell2009 (Concepts in Thermal Physics, second edition)
- **246 Gibbs free energy** — Gibbs’s memoir is recorded as gibbs1876 (Transactions of the Connecticut Academy 3, 108–248, second part 1878); Helmholtz’s parallel treatment is recorded as helmholtz1882 (added 2026-11-27) (Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin, 1882, pages 22–39) (added 2026-11-27)
- **246 Gibbs free energy** — claims c1–c3 now carry basis gibbs1876 and c4 carries lewis1923; c5 remains unsourced pending the handbook records above
- **247 Stefan–Boltzmann law** — sigma equals two pi to the fifth k to the fourth over fifteen h cubed c squared, giving 5.6703744192 × 10⁻⁸, was recomputed from the exact SI constants and matches the CODATA 2022 value (codata2022); the Simpson-rule and π⁴/15 checks were recomputed
- **247 Stefan–Boltzmann law** — the Sun, Earth and greenhouse figures (6.294 × 10⁷ W m⁻², 3.828 × 10²⁶ W, 390 W m⁻², 238 W m⁻², 254.6 K, the 33 K gap) were recomputed and match
- **248 Fluctuation–dissipation theorem** — checked 2026-11-27; every arithmetic figure in the demonstration was recomputed; the trap-stiffness unit conversion and the Stokes-Einstein bead size need a body fix, and expression.latex uses Re chi where the theorem and the body use Im chi, which the author or editor must reconcile
- **248 Fluctuation–dissipation theorem** — the quantum form of the theorem is mentioned only in passing and needs review by a statistical physicist
- **249 Jarzynski equality** — checked 2026-11-27; the Gaussian demonstration, the Jensen argument and the numerical experiment were recomputed and are consistent
- **249 Jarzynski equality** — the treatment of the bath coupling and the definition of work used here should be checked by a statistical physicist
- **250 Landauer’s principle** — checked 2026-11-27; the numerical bound values were recomputed (2.871e-21 J per bit at 300 K, 1.729 kJ per mole, 2.87 pW at a billion bits per second, 3.48e5 times below a femtojoule switch)
- **251 Lotka–Volterra equations** — checked 2026-11-27; the conserved quantity, the eigenvalues, the time averages and the period computations were reproduced numerically
- **251 Lotka–Volterra equations** — the claim that the neutral centre is non-generic should be checked against a text on planar dynamical systems
- **252 Price equation** — checked 2026-11-27; the four-individual example, the imperfect-copying variant and the breeder's-equation numbers were recomputed and are correct
- **253 Nash equilibrium** — refinements of the concept are named but not analysed, so the entry does not explain which equilibria survive mistakes or off-path play
- **253 Nash equilibrium** — the existence theorem is discussed only for finite games; infinite strategy spaces and their extra conditions are not treated
- **254 Black–Scholes equation** — Bachelier’s 1900 thesis, Itô’s 1944 stochastic integral, Harrison and Kreps (1979) and Rubinstein (1994) are verified and recorded in research/references.bib (added 2026-11-27); the proposed entries await addition
- **254 Black–Scholes equation** — the derivation is given for a European call with no dividends; American exercise, dividend yields and stochastic volatility are not treated
- **255 Holographic principle** — claim c2 now carries basis hawking1974 and c3–c4 carry susskind1995; Bekenstein and Hawking now carry bases bekenstein1973 and hawking1974; Bousso’s 1999 light-sheet reformulation is recorded as bousso1999 (added 2026-11-27)
- **255 Holographic principle** — cosmological horizons, and the de Sitter case in particular, are named but not analysed
- **255 Holographic principle** — the numerical examples were recomputed during this review and all check out; the independent checking in math review is now completed
- **255 Holographic principle** — the principle is a conjecture in general; the entry argues for it from black-hole thermodynamics and does not present a proof
- **256 AdS/CFT correspondence** — no figure yet: a boundary-versus-bulk diagram would carry most of this entry’s argument
- **256 AdS/CFT correspondence** — parameter conventions differ between papers; the relations quoted here are stated up to conventional factors
- **256 AdS/CFT correspondence** — the duality is a conjecture; the text says so, but the strength of evidence should be reviewed before publication

## 4 · Boundary

This report touches nothing outside `build/`. The worklists it ranks are closed by the proposal in `docs/` (bulk work needs the author's approval, AGENTS.md §10); this report is the measurement that proposal acts on. The same command writes the two worksheets: `claim-check-register.md` (the Q2 register) and `spoken-review-order.md` (the Q4 hearing order). Regenerate with `make audit`.
