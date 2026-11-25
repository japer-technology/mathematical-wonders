# Formula-gap audit

Every page in every edition is supposed to carry a hero: the wonder's formula.
This records which wonders do not have one, why, and what it would take.

## What was checked

- All 27 art editions in `build/editions/` (page by page, text layer).
- The print and digital PDFs, the 256 web pages, the offline book, the app data and the EPUB.
- Every hero string was re-rendered through Typst and compared to the glyphs on the page,
  so a mismatch is a missing formula, not a text-extraction artefact.

## Result

- **No hero is missing.** All 256 wonders carry their hero on their own page in every
  edition, and in the print book, the site and the EPUB. No formula string is blank and
  Typst rejected none of the 184 converted equations.
- **72 wonders have no equation at all** (`expression.kind: statement`, `latex: null`).
  Their hero is the author's verbal proposition: a sentence in italic where every other
  page sets a formula. It prints in all 27 trims; it simply is not an equation.

Nash equilibrium (253) is one of them. The entry notes say this is deliberate —
"verbal proposition: typeset as a proposition, not an equation" — but on the page the
proposition is set where the formula goes, so the page reads as a formula that failed
to appear.

## The 72 statement entries

16 already contain a display equation in their own *The expression* section;
56 contain none.

### With an equation in the body (candidate for `expression.latex`)

| id | wonder | proposition | equation already in the entry |
|:--|:--|:--|:--|
| 032 | Four-colour theorem | Every planar map is 4-colourable | `c:V(G)\longrightarrow\{1,2,3,4\}` |
| 080 | Picard’s theorem | near an essential singularity, almost every complex value oc | `f(z)=\sum_{n=-\infty}^{\infty}a_n(z-z_0)^{n},` |
| 091 | Riemann zeta functional equation | ζ(s) relates symmetrically to ζ(1-s) | `\xi(s)=\tfrac12\,s(s-1)\,\pi^{-s/2}\,\Gamma(s/2)\,\zeta(s)` |
| 118 | Sylow theorems | prime-power divisors ⇒ constrained subgroups | `n_{p}\equiv1\pmod{p}\qquad\text{and}\qquad n_{p}\mid m.` |
| 123 | Fundamental theorem of finite abelian groups | finite abelian groups decompose into cyclic prime-power piec | `G\cong C_{n_{1}}\times C_{n_{2}}\times\cdots\times C_{n_{k}},` |
| 153 | Central limit theorem | normalised sums ⇒ Gaussian distribution | `Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}\ \Longrightarrow\ N(0,1).` |
| 159 | Chernoff bounds | tail probabilities ≤ exponentially small bounds | `P(S_n\ge a)\le\exp\Bigl(-\sup_{t>0}\bigl(ta-\log M_n(t)\bigr)\Bigr), \qquad M_n(t)=E\bigl[e^{tS_n}\bigr].` |
| 169 | Fast Fourier transform | DFT in O(n log n) rather than O(n²) | `X_k=\sum_{j=0}^{n-1} x_j\,\omega^{jk}, \qquad \omega=e^{-2\pi i/n},` |
| 170 | Turing machine | finite control + tape + read/write head | `\delta: Q\times\Gamma \longrightarrow Q\times\Gamma\times\{L,R\},` |
| 175 | Kolmogorov complexity | K(x)=length of shortest program producing x | `\left|K_U(x)-K_V(x)\right|\le c_{U,V}.` |
| 202 | Noether’s theorem | continuous symmetry ⇒ conserved quantity | `S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt.` |
| 218 | Gravitational time dilation | clocks deeper in gravity run slower relative to distant cloc | `\Delta\tau=\sqrt{1-\frac{r_{s}}{r}}\;\Delta t ,` |
| 219 | Gravitational waves | ripples in spacetime curvature propagate at c | `\Box\,\bar h_{\mu\nu}=-\frac{16\pi G}{c^{4}}T_{\mu\nu},` |
| 237 | Bell’s theorem | quantum correlations can violate Bell inequalities | `\left|S\right|= \left|E(a,b)+E(a,b')+E(a',b)-E(a',b')\right|\leq2.` |
| 253 | Nash equilibrium | no player can improve by unilateral deviation | `u_i(s) \;\ge\; u_i(s_{-i},\, s_i^{\prime}),` |
| 255 | Holographic principle | information in a volume may scale with boundary area | `S \;\le\; \frac{k_B A}{4\ell_P^{2}}` |

### With no equation anywhere in the entry

| id | wonder | proposition |
|:--|:--|:--|
| 016 | Pigeonhole principle | n+1 objects in n boxes ⇒ some box contains at least 2 |
| 019 | Fundamental theorem of algebra | Every nonconstant complex polynomial has a complex root |
| 028 | Pólya enumeration theorem | cycle structure + generating functions ⇒ pattern counts |
| 030 | Ramsey’s theorem | Large enough structure ⇒ unavoidable ordered substructure |
| 031 | Probabilistic method | P(random object has desired property) > 0 ⇒ such an object exists |
| 034 | Euclid’s parallel postulate | Through a point off a line, exactly one parallel line passes |
| 044 | Menelaus’ theorem | product of directed side ratios = -1 |
| 047 | Euler line | O, G, N, H are collinear |
| 048 | Constructible numbers | straightedge-and-compass ⇔ field operations + square roots |
| 060 | Lebesgue integral | integrate by values and measurable sets |
| 075 | Liouville’s theorem | bounded entire ⇒ constant |
| 078 | Riemann mapping theorem | simply connected proper planar domains ≅ unit disk conformally |
| 079 | Analytic continuation | local analytic definition ⇒ potentially larger unique function |
| 084 | Chinese remainder theorem | x mod coprime moduli ↔ unique x mod their product |
| 085 | Wilson’s theorem | (p-1)! ≡ -1 (mod p) iff p is prime |
| 094 | Fermat’s Last Theorem | xⁿ+yⁿ=zⁿ has no positive integer solutions for n>2 |
| 095 | Modularity theorem | elliptic curves over ℚ ↔ modular forms |
| 096 | Ramanujan partition congruences | p(5n+4) ≡ 0 (mod 5), etc. |
| 097 | Gaussian elimination | row operations ⇒ echelon form |
| 103 | Spectral theorem | self-adjoint operator ⇒ orthogonal eigenbasis |
| 104 | Gram–Schmidt process | independent vectors ⇒ orthonormal basis |
| 109 | Principal component analysis | principal directions = eigenvectors of covariance |
| 112 | Perron–Frobenius theorem | positive matrix ⇒ dominant positive eigenvalue/eigenvector |
| 113 | Group axioms | closure, associativity, identity, inverses |
| 115 | Cayley’s theorem | every group ≅ a permutation group |
| 124 | Galois theory | polynomial roots ↔ symmetry group |
| 125 | Abel–Ruffini theorem | no general radicals formula for degree ≥5 |
| 126 | Representation theory | group elements ↦ matrices |
| 127 | Lie groups and Lie algebras | continuous symmetries ↔ infinitesimal generators |
| 128 | Yoneda lemma | an object is determined by its maps to or from all other objects |
| 130 | Gauss’s Theorema Egregium | Gaussian curvature is intrinsic |
| 132 | Jordan curve theorem | simple closed curve ⇒ inside + outside |
| 134 | Borsuk–Ulam theorem | continuous f:Sⁿ→ℝⁿ ⇒ some antipodal pair shares a value |
| 135 | Hairy-ball theorem | no nowhere-zero continuous tangent vector field on even-dimensional sp |
| 136 | Invariance of domain | continuous injective map U⊂ℝⁿ→ℝⁿ is open |
| 142 | Knot invariants | knot → algebraic or polynomial data |
| 143 | Classification of surfaces | closed surfaces = sphere with handles or nonorientable analogues |
| 144 | Poincaré conjecture and Ricci flow | simply connected closed 3-manifold ⇒ 3-sphere |
| 152 | Law of large numbers | sample mean → expected value |
| 156 | Jensen’s inequality | φ(E[X]) ≤ E[φ(X)] for convex φ |
| 164 | Shannon source-coding theorem | best average code length ≈ entropy |
| 171 | Church–Turing thesis | effectively calculable ≈ Turing-computable |
| 172 | Halting problem | No algorithm decides for every program whether it halts |
| 173 | Gödel’s first incompleteness theorem | sufficiently strong consistent formal system ⇒ true statements unprova |
| 174 | Gödel’s second incompleteness theorem | such a system cannot generally prove its own consistency |
| 177 | Picard–Lindelöf theorem | Lipschitz conditions ⇒ local existence and uniqueness |
| 192 | KAM theorem | many invariant tori survive small perturbations |
| 196 | Conservation of energy | total energy = constant in an isolated system |
| 198 | Conservation of angular momentum | L = constant |
| 214 | Equivalence principle | locally, uniform acceleration ≈ uniform gravity |
| 232 | Pauli exclusion principle | no two identical fermions share the same complete quantum state |
| 233 | Spin–statistics theorem | integer spin ⇒ bosons; half-integer spin ⇒ fermions |
| 235 | Antimatter prediction | negative-energy solutions ⇒ antiparticles |
| 239 | Higgs mechanism | spontaneous symmetry breaking + Higgs field ⇒ masses |
| 243 | Second law of thermodynamics | ΔS ≥ 0 for an isolated system |
| 248 | Fluctuation–dissipation theorem | equilibrium fluctuations ↔ linear response |

## What would fix it

1. **Fill `expression.latex`** for the entries above, keeping `expression.source`
   untouched (AGENTS.md §5.3). The 16 with a body equation can be lifted from the
   author's own words; the other 56 need the statement formalised, which is an
   editorial act and needs the author's agreement (§5.4, §10.5).
2. **Or keep them as propositions** and say so on the page: a small-caps
   `PROPOSITION` label or a quoted setting, so the reader sees a deliberate statement
   rather than a formula that failed. No content changes, one template change.
