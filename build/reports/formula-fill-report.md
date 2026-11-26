# Formula fill: the statement entries

72 wonders that displayed a verbal proposition now display a formula.
In each, `expression.source` is unchanged (AGENTS.md section 5.3); the formula
was added as `expression.latex`, `kind` moved from `statement` to `math`, and the
front-matter note records that the formalisation is new.

| id | wonder | was | now displays |
|:--|:--|:--|:--|
| 016 | Pigeonhole principle | n+1 objects in n boxes ⇒ some box contains at least 2 | `|A|>|B|\ \Rightarrow\ \exists\,b\in B:\ |f^{-1}(b)|\ge 2` |
| 019 | Fundamental theorem of algebra | Every nonconstant complex polynomial has a complex root | `p(z)=\sum_{k=0}^{n}a_k z^{k},\ a_n\neq 0\ \Rightarrow\ \exists\,z_0\in\mathbb{C}:\ p(z_0)=0` |
| 028 | Pólya enumeration theorem | cycle structure + generating functions ⇒ pattern counts | `Z_G(x_1,\ldots,x_n)=\frac{1}{|G|}\sum_{g\in G}x_1^{c_1(g)}\cdots x_n^{c_n(g)}` |
| 030 | Ramsey’s theorem | Large enough structure ⇒ unavoidable ordered substructure | `R(s,t)\le\binom{s+t-2}{s-1}` |
| 031 | Probabilistic method | P(random object has desired property) > 0 ⇒ such an object exists | `P(X)>0\ \Rightarrow\ \exists\,\omega\in\Omega:\ X(\omega)` |
| 032 | Four-colour theorem | Every planar map is 4-colourable | `\chi(G)\le 4\quad(G\ \text{planar})` |
| 034 | Euclid’s parallel postulate | Through a point off a line, exactly one parallel line passes | `P\notin\ell\ \Rightarrow\ \exists!\,\ell':\ P\in\ell',\ \ell'\parallel\ell` |
| 044 | Menelaus’ theorem | product of directed side ratios = -1 | `\frac{AF}{FB}\cdot\frac{BD}{DC}\cdot\frac{CE}{EA}=-1` |
| 047 | Euler line | O, G, N, H are collinear | `O,\ G,\ H\ \text{collinear}` |
| 048 | Constructible numbers | straightedge-and-compass ⇔ field operations + square roots | `x\ \text{constructible}\iff[\mathbb{Q}(x):\mathbb{Q}]=2^{k}` |
| 060 | Lebesgue integral | integrate by values and measurable sets | `\int f\,d\mu=\sup\left\{\int s\,d\mu:\ 0\le s\le f,\ s\ \text{simple}\right\}` |
| 075 | Liouville’s theorem | bounded entire ⇒ constant | `f\ \text{entire and bounded}\ \Rightarrow\ f\ \text{constant}` |
| 078 | Riemann mapping theorem | simply connected proper planar domains ≅ unit disk conformally | `\Omega\subset\mathbb{C},\ \Omega\neq\mathbb{C}\ \text{simply connected}\Rightarrow\Omega\cong\mathbb{D}` |
| 079 | Analytic continuation | local analytic definition ⇒ potentially larger unique function | `f|_{U}=g|_{U},\ U\ \text{open}\neq\varnothing\ \Rightarrow\ f=g` |
| 080 | Picard’s theorem | near an essential singularity, almost every complex value occurs in… | `\left|\mathbb{C}\setminus f\left(\mathbb{C}\setminus\{z_0\}\right)\right|\le 1` |
| 084 | Chinese remainder theorem | x mod coprime moduli ↔ unique x mod their product | `x\equiv a_i\ (\mathrm{mod}\ m_i),\ (m_i,m_j)=1\ \Rightarrow\ \exists!\,x\ (\mathrm{mod}\ \textstyle\prod_i …` |
| 085 | Wilson’s theorem | (p-1)! ≡ -1 (mod p) iff p is prime | `(p-1)!\equiv-1\ (\mathrm{mod}\ p)\iff p\ \text{prime}` |
| 091 | Riemann zeta functional equation | ζ(s) relates symmetrically to ζ(1-s) | `\xi(s)=\tfrac12\,s(s-1)\,\pi^{-s/2}\,\Gamma(s/2)\,\zeta(s),\quad\xi(s)=\xi(1-s)` |
| 094 | Fermat’s Last Theorem | xⁿ+yⁿ=zⁿ has no positive integer solutions for n>2 | `x^{n}+y^{n}=z^{n},\ xyz\neq 0\ \Rightarrow\ n\le 2` |
| 095 | Modularity theorem | elliptic curves over ℚ ↔ modular forms | `L(E,s)=L(f,s)\quad(E\ \text{modular},\ f\ \text{a modular form})` |
| 096 | Ramanujan partition congruences | p(5n+4) ≡ 0 (mod 5), etc. | `p(5n+4)\equiv 0\ (\mathrm{mod}\ 5)` |
| 097 | Gaussian elimination | row operations ⇒ echelon form | `U=E_k\cdots E_1 A\quad(U\ \text{upper triangular})` |
| 103 | Spectral theorem | self-adjoint operator ⇒ orthogonal eigenbasis | `A=A^{*}\ \Rightarrow\ A=U D U^{*}` |
| 104 | Gram–Schmidt process | independent vectors ⇒ orthonormal basis | `\{v_i\}\ \text{independent}\ \Rightarrow\ \{q_i\}\ \text{orthonormal},\ \operatorname{span}\{q_i\}=\operato…` |
| 109 | Principal component analysis | principal directions = eigenvectors of covariance | `v_1=\arg\max_{\lVert v\rVert=1}\operatorname{Var}(Xv)` |
| 112 | Perron–Frobenius theorem | positive matrix ⇒ dominant positive eigenvalue/eigenvector | `A>0\ \Rightarrow\ \exists!\,\lambda>0,\ v>0:\ Av=\lambda v` |
| 113 | Group axioms | closure, associativity, identity, inverses | `(ab)c=a(bc),\quad\exists\,e:ea=ae=a,\quad\exists\,a^{-1}:aa^{-1}=e` |
| 115 | Cayley’s theorem | every group ≅ a permutation group | `G\hookrightarrow S_{|G|}` |
| 118 | Sylow theorems | prime-power divisors ⇒ constrained subgroups | `n_p\equiv 1\ (\mathrm{mod}\ p),\quad n_p\mid m` |
| 123 | Fundamental theorem of finite abelian groups | finite abelian groups decompose into cyclic prime-power pieces | `G\cong C_{n_1}\times\cdots\times C_{n_k},\quad n_i=p_i^{a_i}` |
| 124 | Galois theory | polynomial roots ↔ symmetry group | `|\operatorname{Gal}(L/K)|=[L:K]` |
| 125 | Abel–Ruffini theorem | no general radicals formula for degree ≥5 | `\text{no solution in radicals for } n\ge 5` |
| 126 | Representation theory | group elements ↦ matrices | `\rho:G\to GL(V)` |
| 127 | Lie groups and Lie algebras | continuous symmetries ↔ infinitesimal generators | `[X,Y]=XY-YX` |
| 128 | Yoneda lemma | an object is determined by its maps to or from all other objects | `\operatorname{Nat}(\operatorname{Hom}(A,-),F)\cong F(A)` |
| 130 | Gauss’s Theorema Egregium | Gaussian curvature is intrinsic | `K\ \text{determined by}\ E,\ F,\ G` |
| 132 | Jordan curve theorem | simple closed curve ⇒ inside + outside | `\gamma:S^{1}\hookrightarrow\mathbb{R}^{2}\ \Rightarrow\ \mathbb{R}^{2}\setminus\gamma(S^{1})\ \text{has two…` |
| 134 | Borsuk–Ulam theorem | continuous f:Sⁿ→ℝⁿ ⇒ some antipodal pair shares a value | `f:S^{n}\to\mathbb{R}^{n}\ \text{continuous}\ \Rightarrow\ \exists\,x:\ f(x)=f(-x)` |
| 135 | Hairy-ball theorem | no nowhere-zero continuous tangent vector field on even-dimensional… | `\nexists\,v:S^{2}\to TS^{2}\ \text{continuous, nowhere zero}` |
| 136 | Invariance of domain | continuous injective map U⊂ℝⁿ→ℝⁿ is open | `U\subseteq\mathbb{R}^{n}\ \text{open},\ f:U\hookrightarrow\mathbb{R}^{n}\ \text{continuous}\ \Rightarrow\ f…` |
| 142 | Knot invariants | knot → algebraic or polynomial data | `K\sim K'\ \Rightarrow\ V_K(t)=V_{K'}(t)` |
| 143 | Classification of surfaces | closed surfaces = sphere with handles or nonorientable analogues | `\Sigma\cong\text{sphere with } g \text{ handles or } k \text{ crosscaps}` |
| 144 | Poincaré conjecture and Ricci flow | simply connected closed 3-manifold ⇒ 3-sphere | `\pi_1(M)=1,\ M\ \text{closed},\ \dim M=3\ \Rightarrow\ M\cong S^{3}` |
| 152 | Law of large numbers | sample mean → expected value | `P\left(\left|\bar X_n-\mu\right|>\varepsilon\right)\to 0` |
| 153 | Central limit theorem | normalised sums ⇒ Gaussian distribution | `\frac{S_n-n\mu}{\sigma\sqrt{n}}\Rightarrow N(0,1)` |
| 156 | Jensen’s inequality | φ(E[X]) ≤ E[φ(X)] for convex φ | `\varphi\ \text{convex}\ \Rightarrow\ \varphi(\mathbb{E}X)\le\mathbb{E}\varphi(X)` |
| 159 | Chernoff bounds | tail probabilities ≤ exponentially small bounds | `P(S_n\ge a)\le\exp\left(-\sup_{t>0}\left(ta-\log\mathbb{E}e^{tS_n}\right)\right)` |
| 164 | Shannon source-coding theorem | best average code length ≈ entropy | `H(X)\le\mathbb{E}\,\ell(X)<H(X)+1` |
| 169 | Fast Fourier transform | DFT in O(n log n) rather than O(n²) | `X_k=\sum_{j=0}^{n-1}x_j\,\omega^{jk},\quad\omega=e^{-2\pi i/n}` |
| 170 | Turing machine | finite control + tape + read/write head | `\delta:Q\times\Gamma\to Q\times\Gamma\times\{L,R\}` |
| 171 | Church–Turing thesis | effectively calculable ≈ Turing-computable | `\text{effectively calculable}\ \approx\ \text{Turing computable}` |
| 172 | Halting problem | No algorithm decides for every program whether it halts | `\nexists\,H\ \text{deciding}\ P(x)\downarrow\ \text{for all}\ P,\ x` |
| 173 | Gödel’s first incompleteness theorem | sufficiently strong consistent formal system ⇒ true statements unpr… | `T\ \text{consistent, recursive}\ \Rightarrow\ \exists\,\varphi:\ T\nvdash\varphi,\ T\nvdash\neg\varphi` |
| 174 | Gödel’s second incompleteness theorem | such a system cannot generally prove its own consistency | `T\ \text{consistent}\ \Rightarrow\ T\nvdash\operatorname{Con}(T)` |
| 175 | Kolmogorov complexity | K(x)=length of shortest program producing x | `K(x)=\min\{\ell(p):U(p)=x\}` |
| 177 | Picard–Lindelöf theorem | Lipschitz conditions ⇒ local existence and uniqueness | `\dot x=f(t,x),\ f\ \text{Lipschitz}\ \Rightarrow\ \exists!\,x(t),\ x(t_0)=x_0` |
| 192 | KAM theorem | many invariant tori survive small perturbations | `H=H_0+\epsilon H_1\ \Rightarrow\ \text{most invariant tori survive}` |
| 196 | Conservation of energy | total energy = constant in an isolated system | `\frac{dE}{dt}=0` |
| 198 | Conservation of angular momentum | L = constant | `\frac{dL}{dt}=0` |
| 202 | Noether’s theorem | continuous symmetry ⇒ conserved quantity | `\delta S=0\ \text{under a continuous symmetry}\ \Rightarrow\ \exists\,J:\ \frac{dJ}{dt}=0` |
| 214 | Equivalence principle | locally, uniform acceleration ≈ uniform gravity | `m_i=m_g` |
| 218 | Gravitational time dilation | clocks deeper in gravity run slower relative to distant clocks | `\Delta\tau=\sqrt{1-\frac{r_s}{r}}\ \Delta t` |
| 219 | Gravitational waves | ripples in spacetime curvature propagate at c | `\Box\,\bar h_{\mu\nu}=-\frac{16\pi G}{c^{4}}T_{\mu\nu}` |
| 232 | Pauli exclusion principle | no two identical fermions share the same complete quantum state | `\Psi(\ldots,x_i,\ldots,x_j,\ldots)=-\Psi(\ldots,x_j,\ldots,x_i,\ldots)` |
| 233 | Spin–statistics theorem | integer spin ⇒ bosons; half-integer spin ⇒ fermions | `\text{exchange phase}=(-1)^{2s}` |
| 235 | Antimatter prediction | negative-energy solutions ⇒ antiparticles | `E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}}` |
| 237 | Bell’s theorem | quantum correlations can violate Bell inequalities | `\left|E(a,b)+E(a,b')+E(a',b)-E(a',b')\right|\le 2` |
| 239 | Higgs mechanism | spontaneous symmetry breaking + Higgs field ⇒ masses | `M=g\,\langle\phi\rangle` |
| 243 | Second law of thermodynamics | ΔS ≥ 0 for an isolated system | `\Delta S\ge 0` |
| 248 | Fluctuation–dissipation theorem | equilibrium fluctuations ↔ linear response | `S(\omega)=2k_BT\,\operatorname{Re}\chi(\omega)` |
| 253 | Nash equilibrium | no player can improve by unilateral deviation | `u_i(s)\ \ge\ u_i(s_{-i},\,s_i')\quad\forall i,\ \forall s_i'` |
| 255 | Holographic principle | information in a volume may scale with boundary area | `S\le\frac{k_B A}{4\ell_P^{2}}` |

Prose that said "verbal proposition" or "no canonical formula" was reconciled in
thirteen entries (016, 019, 032, 060, 084, 091, 128, 171, 202, 218, 233, 237, 243) so
that no entry argues against the page it prints.

Symbols added where the formula introduced one: chi(G) in 032, J in 202.
