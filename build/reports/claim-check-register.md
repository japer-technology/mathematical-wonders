# Claim-check register

Generated 2026-12-05 by `python wonders.py audit` (tools/wonders/editorial_audit.py). The Q2 worksheet: every claim, person, date and gap the author's check must see, sorted by open work. Regenerating wipes nothing but this file's ticks — record a decision in the record or the entry, not here.

Score = 2 × undated + unverified claims + unverified people + unverified secondary dates + recorded gaps.

## 143 Classification of surfaces  (score 14)

- [ ] Date: 1861–1925 — status attributed, basis mobius1861
- [ ] Person: August Ferdinand Möbius — author, basis mobius1861
- [⚠] Person: Johann Benedict Listing — independent, basis unverified
- [⚠] Person: Camille Jordan — author, basis unverified
- [⚠] Person: Felix Klein — author, basis unverified
- [ ] Person: Tibor Radó — author, basis rado1925
- [⚠] Claim c1 [theorem]: every compact connected surface without boundary is a sphere with handles or a sphere with cross-caps — basis unverified
- [⚠] Claim c2 [theorem]: the two entries in the list are orientability and the Euler characteristic — basis unverified
- [⚠] Claim c3 [theorem]: the orientable surface with a given number of handles has characteristic two minus twice that number, and the non-orientable one with a given number of cross-caps has characteristic two minus that number — basis unverified
- [⚠] Claim c4 [theorem]: the homeomorphism problem for surfaces is decidable — basis unverified
- [⚠] Claim c5 [theorem]: every closed surface carries a metric of constant curvature, positive for the sphere, zero for the torus and the Klein bottle, and negative for every other surface on the list — basis unverified
- [⚠] Claim c6 [theorem]: in dimension four the homeomorphism problem is undecidable — basis unverified
- Gap: the attribution of the orientable classification to Möbius (1861) and Jordan (1866) and of the non-orientable case to Klein (1870s–1882) is verified against secondary accounts; the primary sources (jordan1866, klein1882, listing1861) are recorded in research/references.bib (added 2026-11-27)
- Gap: the undecidability of the homeomorphism problem for closed four-manifolds is verified against Markov's 1958 note (Dokl. Akad. Nauk SSSR 121, 218–220), which is recorded in research/references.bib (added 2026-11-27)
- Gap: the induction in the insight section is a sketch; the existence lemma for a non-separating curve is asserted, not proved
- Gap: claims c1–c6 were checked mathematically on 2026-11-27 and hold as stated; c1–c5 still carry no recorded source (a modern survey such as Gallier–Xu 2013 is recorded (gallier2013, added 2026-11-27))
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 049 The limit  (score 12)

- [ ] Date: 1860s — status attributed, basis boyer2011
- [  ] Secondary date: Bolzano (1817) — basis bolzano1817
- [⚠] Person: Weierstrass — author, basis unverified
- [⚠] Person: Berkeley — critic, basis unverified
- [ ] Person: Bolzano — independent, basis bolzano1817
- [ ] Person: Cauchy — author, basis cauchy1821
- [⚠] Person: Fréchet — independent, basis unverified
- [⚠] Claim c1 [definition]: the limit of f at a is L when every positive tolerance on the output can be met within some positive distance of a — basis unverified
- [ ] Claim c2 [theorem]: a function has at most one limit at a point — basis cauchy1821
- [⚠] Claim c3 [theorem]: values along every sequence approaching the point tend to the limit — basis unverified
- [⚠] Claim c4 [theorem]: the definition holds in any metric space once the absolute value is replaced by a distance function — basis unverified
- [⚠] Claim c5 [theorem]: putting the distance before the tolerance makes the definition far stronger than intended — basis unverified
- Gap: the Weierstrass attribution is verified against secondary accounts, but the bib needs dugac1973 and heine1872 keys before the record can cite the lectures and the first printed form
- Gap: the claim that Bolzano's 1817 pamphlet went unread needs a source
- Gap: the numerical illustration uses a linear function, so a second example with a non-constant delta would strengthen the demonstration
- Gap: the metric-space generalisation (claim c4) and the sequential criterion (claim c3) still lack bibliography keys
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 122 Finite fields  (score 12)

- [ ] Date: 1830 — status attributed, basis galois1830
- [⚠] Secondary date: E. H. Moore (1893) — basis unverified
- [ ] Person: Galois — author, basis galois1830
- [⚠] Person: E. H. Moore — independent, basis unverified
- [⚠] Claim c1 [theorem]: The number of elements of a finite field is a power of a prime — basis unverified
- [⚠] Claim c2 [theorem]: For every prime power there is a field of that order, two fields of the same order are isomorphic, and for no other order is there a field — basis unverified
- [⚠] Claim c3 [theorem]: In characteristic p, the p-th power of a sum equals the sum of the p-th powers — basis unverified
- [⚠] Claim c4 [theorem]: The Frobenius map generates the whole automorphism group of the field with p to the n elements, and has order n — basis unverified
- [⚠] Claim c5 [theorem]: The field with four elements is built from an irreducible quadratic over the field with two elements, and its nonzero elements form a cyclic group of order three — basis unverified
- Gap: the 1830 date and the Galois attribution are checked against galois1830; the 1893 Moore attribution still needs Moore's Chicago congress paper, recorded as moore1893 (added 2026-11-27)
- Gap: the existence of GF(p to the n) for general n is standardly credited to Serret's 1866 Cours d'algèbre supérieure, which the entry does not name; the credit line for the converse should be reconciled with that genealogy before publication
- Gap: the arithmetic of the field with four elements has been independently rechecked (omega times omega equals omega plus one, omega times omega plus one equals one, omega plus one squared equals omega, and x to the fourth minus x equals x times x plus one times x squared plus x plus one); the text still omits a full multiplication table
- Gap: the structure claims c1 to c5 rest on standard finite-field theory; a textbook citation, proposed as Lidl and Niederreiter 1997, is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 142 Knot invariants  (score 12)

- [ ] Date: 1928 — status attested, basis alexander1928
- [ ] Person: James Waddell Alexander — author, basis alexander1928
- [ ] Person: Vaughan Jones — author, basis jones1985
- [⚠] Person: Peter Guthrie Tait — independent, basis unverified
- [⚠] Person: Charles Newton Little — independent, basis unverified
- [⚠] Person: Kurt Reidemeister — author, basis unverified
- [⚠] Claim c1 [definition]: an invariant assigns to a knot algebraic or polynomial data that is the same for every diagram of the knot — basis unverified
- [⚠] Claim c2 [theorem]: two knots with different invariants are certainly different, but equal values prove nothing — basis unverified
- [ ] Claim c3 [theorem]: the Alexander polynomial of the trefoil is neither one nor a unit multiple of one, so the trefoil cannot be untied — basis alexander1928
- [ ] Claim c4 [theorem]: the Alexander polynomial cannot separate a knot from its mirror image, but the Jones polynomial can — basis jones1985
- [⚠] Claim c5 [theorem]: a quantity computed from a diagram is an invariant exactly when the three Reidemeister moves leave it unchanged — basis unverified
- [⚠] Claim c6 [conjecture]: whether the Jones polynomial detects the unknot is open — basis unverified
- Gap: the attribution of the knot tables to Tait and Little is verified against their published tables (Tait 1877, Trans. Roy. Soc. Edin. 28; Little 1885, Trans. Connecticut Acad. Sci. 18) but the primary sources are recorded in research/references.bib (added 2026-11-27)
- Gap: the HOMFLY polynomial is verified as a joint 1985 publication of four independent groups (Freyd–Yetter, Hoste, Lickorish–Millett, Ocneanu; Bull. Amer. Math. Soc. 12, 239–246) but has no recorded source in research/references.bib
- Gap: whether the Jones polynomial detects the unknot remains open (checked against Dasbach–Hougardy 1997 and the Ohtsuki problem list); a citable survey should be recorded in research/references.bib before publication
- Gap: the claims were checked against the recorded sources on 2026-11-27; bases for Reidemeister and for claims c1, c2, c5 and c6 remain unrecorded pending bibliography proposals
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 233 Spin–statistics theorem  (score 12)

- [ ] Date: 1931–1940 — status attributed, basis pauli1940
  - Note: the span runs from the 1931 Ehrenfest–Oppenheimer argument to the 1940 proof; the basis is the proof
- [  ] Secondary date: Markus Fierz (1939) — basis fierz1939
- [⚠] Secondary date: Ehrenfest and Oppenheimer (1931) — basis unverified
- [ ] Person: Wolfgang Pauli — author, basis pauli1940
- [⚠] Person: Paul Ehrenfest — author, basis unverified
- [⚠] Person: J. Robert Oppenheimer — author, basis unverified
- [ ] Person: Markus Fierz — author, basis fierz1939
- [ ] Claim c1 [theorem]: integer spin implies bosonic statistics and half-integer spin implies fermionic statistics — basis pauli1940
- [ ] Claim c2 [theorem]: the theorem is a consistency condition: of the two quantisations only one gives a Hamiltonian bounded below and a causal theory, and the spin of the field selects which — basis pauli1940
- [⚠] Claim c3 [theorem]: exchanging two identical particles twice is the identity, so the eigenvalue of the exchange operator is plus one or minus one — basis unverified
- [⚠] Claim c4 [empirical]: the hydrogen molecule shows the sign in its spectrum: ortho-hydrogen allows only odd rotational quantum numbers and para-hydrogen only even ones, with statistical weights in the ratio three to one — basis unverified
- [⚠] Claim c5 [theorem]: in two spatial dimensions the exchange loop cannot always be contracted, so particles with fractional statistics, called anyons, are possible — basis unverified
- Gap: the link between a full rotation and particle exchange is presented as a heuristic, and the field-theoretic proof needs specialist review
- Gap: the two-dimensional anyon exception is verified against wilczek1982 (Quantum Mechanics of Fractional-Spin Particles, Physical Review Letters 49, 957-959); a bibliography entry is recorded (added 2026-11-27), and the fractional quantum Hall realisation still needs an independent check
- Gap: the Ehrenfest-Oppenheimer argument of 1931 is verified against their Physical Review 37, 333-338 paper; the ehrenfest1931 bibliography entry is recorded (added 2026-11-27)
- Gap: the ortho-para hydrogen claim (c4) is verified against dennison1927 (A note on the specific heat of the hydrogen molecule, Proceedings of the Royal Society A 115, 483-486); a bibliography entry is recorded (added 2026-11-27)
- Gap: claim c3 (the exchange eigenvalues) is an elementary quantum-mechanics argument with no bibliography basis; a quantum-mechanics textbook key is recorded (griffiths2004, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 040 Pythagorean trigonometric identity  (score 11)

- [ ] Date: 18th–19th centuries — status attributed, basis boyer2011
- [  ] Secondary date: Ptolemy (150) — basis ptolemy1984
- [ ] Person: Ptolemy — author, basis ptolemy1984
- [⚠] Claim c1 [theorem]: the square of the sine of an angle plus the square of its cosine equals one, for every angle — basis unverified
- [⚠] Claim c2 [theorem]: the point whose coordinates are the cosine and the sine lies on the unit circle, so only one of the two numbers is free — basis unverified
- [⚠] Claim c3 [theorem]: the identity is the statement that rotation preserves length — basis unverified
- [⚠] Claim c4 [theorem]: a geometry with a different signature gives the hyperbolic identity, cosh squared t minus sinh squared t equals one — basis unverified
- [⚠] Claim c5 [proof-sketch]: differentiating the sum of the squared sine and cosine gives zero everywhere and the value at zero is one, so the identity holds for all angles — basis unverified
- [⚠] Claim c6 [analogy]: the identity is a fingerprint of Euclidean geometry written in coordinates — basis unverified
- Gap: the claim that the identity appears in substance in Ptolemy's chord constructions is checked against ptolemy1984 - the chord-table relation for supplementary angles is the identity in chord form
- Gap: the role of the identity in the history of function notation is asserted in outline and needs a reviewer with a history-of-mathematics background
- Gap: the hyperbolic comparison is verified symbolically and numerically (cosh squared t minus sinh squared t equals one); the remark that the minus sign is why a Lorentz interval is not a distance has not been checked against a relativity source
- Gap: the power-series coefficients, the differentiation argument and the numerical examples were recomputed and agree with the entry
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 141 Generalised Stokes theorem  (score 11)

- [ ] Date: 1854 — status attributed, basis boyer2011
  - Note: the basis is a secondary history; the primary source is not yet in the bibliography
- [  ] Secondary date: Élie Cartan (1899) — basis cartan1899
- [⚠] Person: George Gabriel Stokes — author, basis unverified
- [⚠] Person: William Thomson — independent, basis unverified
- [ ] Person: Élie Cartan — author, basis cartan1899
- [⚠] Claim c1 [theorem]: the integral of a form over a boundary equals the integral of its exterior derivative over the region — basis unverified
- [⚠] Claim c2 [theorem]: the fundamental theorem of calculus, Green's theorem, the divergence theorem and the classical Stokes theorem are the same statement with nouns substituted — basis unverified
- [⚠] Claim c3 [proof-sketch]: the identity holds on a box because the exterior derivative was defined to make it true there, and gluing cancels shared faces — basis unverified
- [⚠] Claim c4 [theorem]: applying the theorem twice gives zero, so the square of the exterior derivative vanishes and a boundary has no boundary — basis unverified
- [ ] Claim c5 [theorem]: a closed form whose integral over some cycle is nonzero cannot be exact, so integration detects holes — basis derham1931
- Gap: the Thomson–Stokes 1854 transmission is documented in Katz (1979), but that source is now in research/references.bib (key katz1979, added 2026-11-27)
- Gap: the general form is usually credited to Goursat (1917), building on Volterra (1889) and Poincaré (1899); the entry's attribution to Cartan compresses several partial statements and needs a history review
- Gap: the partition-of-unity step in the proof sketch is asserted rather than carried out
- Gap: claims c1 to c4 lack a supporting source; a modern manifolds textbook (key lee2012, added 2026-11-27) would close them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 205 Faraday’s law  (score 11)

- [ ] Date: 1831 — status attributed, basis faraday1832
  - Note: 1831 is the year of the experiments; the basis is the 1832 publication
- [⚠] Secondary date: Joseph Henry (1832) — basis unverified
- [ ] Person: Michael Faraday — author, basis faraday1832
- [⚠] Person: Joseph Henry — independent, basis unverified
- [⚠] Person: Franz Neumann — author, basis unverified
- [ ] Claim c1 [model]: the circulation of the electric field around a closed loop equals minus the rate of change of the magnetic flux through a spanning surface — basis maxwell1865
- [ ] Claim c2 [theorem]: a changing magnetic flux is a source of circulation, so the induced electric field is not conservative and no scalar potential describes it globally — basis maxwell1865
- [⚠] Claim c3 [model]: the induced current always runs so as to oppose the change that produced it — basis unverified
- [⚠] Claim c4 [theorem]: Lenz's sign follows from energy, since an induced current that assisted the change would generate energy from nothing — basis unverified
- [ ] Claim c5 [theorem]: the flux rule does not distinguish a motional from a transformer electromotive force, since the microscopic cause depends on the frame and the flux does not — basis einstein1905c
- [⚠] Claim c6 [theorem]: the total charge that flows while the rod moves a distance is the change in flux divided by the resistance, independent of how fast the rod travels — basis unverified
- Gap: the priority between Faraday and Henry rests on secondary accounts, and the bib needs entries for Henry’s 1832 Silliman’s Journal paper and Neumann’s 1845 Academy paper
- Gap: the treatment of motional versus transformer electromotive force is a sketch and needs a physicist’s review
- Gap: the rotating-coil formula quoted in the significance is stated without derivation
- Gap: Lenz’s law (claim c3) and the ballistic charge result (claim c6) still lack bibliography keys
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 206 Lorentz force  (score 11)

- [ ] Date: 1890s — status attributed, basis lorentz1892
- [ ] Person: Hendrik Antoon Lorentz — author, basis lorentz1892
- [ ] Person: Oliver Heaviside — independent, basis heaviside1893
- [⚠] Person: Charles-Augustin de Coulomb — independent, basis unverified
- [ ] Claim c1 [model]: the force on a point charge is the charge times the electric field plus the cross product of its velocity with the magnetic field — basis lorentz1895
- [⚠] Claim c2 [theorem]: the magnetic force is perpendicular to the velocity, so it does no work and the speed of the particle never changes — basis unverified
- [⚠] Claim c3 [theorem]: in a uniform magnetic field the particle moves in a circle whose radius grows with speed and shrinks with field strength — basis unverified
- [⚠] Claim c4 [theorem]: the period of the circle, two pi m over q B, does not contain the speed, which is the principle of the cyclotron — basis unverified
- [⚠] Claim c5 [theorem]: a velocity selector passes charges of one speed, the ratio of E to B, and deflects slower and faster ones away — basis unverified
- [⚠] Claim c6 [theorem]: a velocity-dependent force cannot be written as minus the gradient of a scalar potential, so the momentum conjugate to position is m v plus q A — basis unverified
- Gap: the attribution of the force law to Lorentz rather than to Heaviside or others needs primary-source checking
- Gap: the statement that the force follows from a Lagrangian is given without deriving the Euler–Lagrange equations
- Gap: relativistic corrections to the circular motion are mentioned but not calculated
- Gap: the Coulomb 1785 memoir and a standard electrodynamics textbook are missing from research/references.bib (proposed in the claim-check report); claims c2-c6 and the Coulomb attribution stay basis-unverified until then
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 214 Equivalence principle  (score 11)

- [ ] Date: 1907 — status attributed, basis einstein1907
- [ ] Person: Albert Einstein — author, basis einstein1907
- [⚠] Person: Loránd Eötvös — independent, basis unverified
- [⚠] Person: Galileo — independent, basis unverified
- [ ] Claim c1 [definition]: a uniform acceleration and a uniform gravitational field are locally indistinguishable for any experiment confined to a small laboratory — basis einstein1907
- [ ] Claim c2 [theorem]: mass cancels out of free fall, which is why gravity can be rewritten as geometry — basis einstein1907
- [⚠] Claim c3 [theorem]: around any event there are coordinates in which the connection coefficients vanish, but no change of coordinates can also remove the curvature — basis unverified
- [⚠] Claim c4 [proof-sketch]: the principle predicts a redshift of the frequency by g h over c squared for a photon climbing a height h — basis unverified
- [⚠] Claim c5 [empirical]: the Pound–Rebka experiment measured the predicted fractional shift of 2.46 times ten to the minus 15 over a 22.5 metre tower — basis unverified
- [⚠] Claim c6 [model]: the principle alone gives half the deflection of light that the full theory gives, because spatial curvature contributes as much as the time effect — basis unverified
- Gap: the historical discussion of Galileo and Eötvös needs primary and secondary sources before it can be trusted
- Gap: the statement distinguishes the weak and strong forms only briefly and needs a review for the precise formulations
- Gap: the light-deflection calculation is a heuristic order-of-magnitude argument and should be replaced or backed by a derivation
- Gap: the Einstein 1911 light-deflection paper, the Pound-Rebka 1960 measurement and the Eötvös 1890 and 1922 papers are missing from research/references.bib (proposed in the claim-check report); claims c3-c6 stay basis-unverified until they are added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 217 Schwarzschild solution  (score 11)

- [ ] Date: 1916 — status attested, basis schwarzschild1916
- [⚠] Secondary date: Droste (1916) — basis unverified
- [ ] Person: Karl Schwarzschild — author, basis schwarzschild1916
- [⚠] Person: Droste — independent, basis unverified
- [⚠] Person: Oppenheimer — author, basis unverified
- [⚠] Person: Snyder — author, basis unverified
- [ ] Claim c1 [definition]: the Schwarzschild radius is twice the gravitational constant times the mass divided by the speed of light squared — basis schwarzschild1916
- [ ] Claim c2 [definition]: the metric holds for a spherically symmetric vacuum outside the source with a vanishing cosmological constant — basis schwarzschild1916
- [⚠] Claim c3 [theorem]: the surface at the Schwarzschild radius is not a singularity of curvature, because the full contraction of the Riemann tensor is finite there and diverges only at the centre — basis unverified
- [⚠] Claim c4 [analogy]: the older reading, that the escape velocity at the horizon reaches the speed of light, gives the right radius for the wrong reason and is an analogy rather than a derivation — basis unverified
- [⚠] Claim c5 [empirical]: the predicted shadow of the black hole in M87 has an angular diameter of 39.7 microarcseconds, against a reported ring of about 42 — basis unverified
- Gap: the closed-form value of the proper-distance integral is quoted numerically, not derived step by step
- Gap: Droste’s independent 1916–1917 paper is verified, but the bib needs droste1917, oppenheimer1939 and eht2019 keys before the record can cite them
- Gap: the claim that the horizon was reinterpreted only in the 1950s and 1960s needs a history-of-physics review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 224 Hawking temperature  (score 11)

- [ ] Date: 1974–1975 — status attributed, basis hawking1974
- [ ] Person: Stephen Hawking — author, basis hawking1974
- [ ] Person: Jacob Bekenstein — independent, basis bekenstein1973
- [⚠] Person: Gibbons — independent, basis unverified
- [⚠] Person: Unruh — independent, basis unverified
- [⚠] Claim c1 [theorem]: the Hawking temperature of a Schwarzschild hole is h bar c cubed divided by eight pi G M k B — basis unverified
- [⚠] Claim c2 [theorem]: the general form for a stationary hole is h bar times the surface gravity divided by two pi c k B — basis unverified
- [⚠] Claim c3 [proof-sketch]: regularity of the Euclidean metric near the horizon fixes the imaginary-time period to eight pi G M over c cubed — basis unverified
- [ ] Claim c4 [theorem]: the heat capacity is negative, so a hole that radiates a little gets hotter and radiates faster — basis hawking1974
- [⚠] Claim c5 [empirical]: no Hawking radiation has been observed, and every astrophysical black hole is far colder than the microwave background — basis unverified
- Gap: Hawking’s 1975 paper (Communications in Mathematical Physics 43, 199–220) and the Euclidean argument of Gibbons and Hawking (Physical Review D 15, 2738, 1977) have been checked and are proposed for the bibliography and recorded there (added 2026-11-27)
- Gap: the 1974 Nature letter states the temperature with a prefactor that differs by a factor of two from the settled formula; the displayed eight-pi form rests on the 1975 paper
- Gap: no observation of Hawking radiation exists; the entry must not be read as reporting a measured effect
- Gap: the numerical lifetime uses the blackbody approximation and omits greybody factors, which change it by factors of order unity
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 238 Yang–Mills theory  (score 11)

- [ ] Date: 1954–1974 — status attributed, basis yang1954
- [ ] Person: Chen-Ning Yang — author, basis yang1954
- [ ] Person: Robert Mills — author, basis yang1954
- [⚠] Person: Wolfgang Pauli — critic, basis unverified
- [ ] Person: 't Hooft — author, basis thooft1971
- [⚠] Person: Kenneth Wilson — author, basis unverified
- [ ] Claim c1 [definition]: the field strength is built from the gauge potential as F equals d A plus A wedge A, a Lie-algebra-valued two-form — basis yang1954
- [ ] Claim c2 [theorem]: no expression linear in the potential and its first derivative transforms covariantly for a nonabelian group, so the quadratic term is the smallest addition that works — basis yang1954
- [ ] Claim c3 [theorem]: the field carries the charge it couples to, so gluons scatter off gluons and the classical equations are nonlinear before any quantum correction — basis yang1954
- [⚠] Claim c4 [empirical]: the strong coupling measured at the Z mass is 0.1179 — basis unverified
- [⚠] Claim c5 [model]: the coupling falls as the scale rises, and a one-loop estimate gives about 0.090 at one thousand GeV — basis unverified
- [⚠] Claim c6 [conjecture]: the energy spectrum of a four-dimensional Yang-Mills theory has a gap above the vacuum, and neither the construction nor the gap has been established — basis unverified
- Gap: the claim that Pauli reached a similar construction in unpublished work rests on second-hand accounts and needs a primary source; the secondary accounts of Pais (1986) and Enz (2002) are verified (added 2026-11-27)
- Gap: the covariance check in the demonstration is a numerical test on a two-dimensional slice, not a general proof
- Gap: the one-loop running quoted here omits quark-threshold and two-loop corrections
- Gap: the strong coupling value 0.1179 and the one-loop running follow the Particle Data Group review (Workman et al., PTEP 2022, 083C01), (added 2026-11-27) there
- Gap: Wilson’s 1974 lattice paper (Physical Review D 10, 2445) and the Clay problem statement of Jaffe and Witten are verified (added 2026-11-27) there
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 002 Mathematical induction  (score 10)

- [ ] Date: 1888–1889 — status attested, basis dedekind1888
- [ ] Person: Richard Dedekind — author, basis dedekind1888
- [ ] Person: Giuseppe Peano — author, basis peano1889
- [ ] Claim c1 [theorem]: a property that contains the first element and is closed under successor contains the whole structure — basis peano1889
- [ ] Claim c2 [theorem]: the base case and the general step together exclude the possibility of a first failure — basis peano1889
- [⚠] Claim c3 [theorem]: the sum of the first n natural numbers equals n times n plus one over two — basis unverified
- [⚠] Claim c4 [theorem]: induction is equivalent to the well-ordering principle for the natural numbers — basis unverified
- [⚠] Claim c5 [theorem]: strong induction is not stronger in logical power over the natural numbers, because ordinary induction can derive it — basis unverified
- [⚠] Claim c6 [definition]: in first-order arithmetic induction becomes an infinite axiom schema, one axiom for each formula substituted for P — basis unverified
- Gap: the publication facts were checked: dedekind1888 (Braunschweig, 1888) defines a simply infinite system in section 71 and proves the theorem of complete induction in section 80; peano1889 (Turin, 1889) states induction as its ninth axiom, from the sequence beginning at one
- Gap: the sum formula and the inductive step were recomputed and agree with the entry; the base case at zero is consistent with the entry's zero-based convention
- Gap: the equivalence with the well-ordering principle, the derivability of strong induction and the first-order axiom schema are standard results verified by argument rather than against a bibliography record, so their basis remains unverified
- Gap: the historical account still needs a claim-by-claim check against printed editions of Peano and Dedekind before it can be treated as final
- Gap: an independent mathematical review of the proof wording is still required
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 017 Quadratic formula  (score 10)

- [ ] Date: early 2nd millennium BCE — status attributed, basis boyer2011
  - Note: Old Babylonian tablets with quadratic problems, for example BM 13901, are dated about 1800 to 1600 BCE by standard secondary accounts
- [ ] Person: Al-Khwārizmī — author, basis alkhwarizmi820
- [ ] Person: Viète — author, basis viete1591
- [ ] Person: Descartes — author, basis descartes1637
- [⚠] Claim c1 [theorem]: the formula returns both solutions of a quadratic equation, one for each choice of sign — basis unverified
- [⚠] Claim c2 [theorem]: the sign of the discriminant decides whether the roots are real and distinct, repeated, or a complex conjugate pair — basis unverified
- [⚠] Claim c3 [theorem]: completing the square shifts the unknown to the axis of symmetry and leaves a square equal to a number — basis unverified
- [⚠] Claim c4 [empirical]: when the squared coefficient greatly exceeds four times the product, the formula subtracts nearly equal numbers and loses accuracy — basis unverified
- Gap: the Babylonian material was checked against secondary accounts; tablet BM 13901 is a graduated course of quadratic problems from the Old Babylonian period, about 1800 to 1600 BCE, which matches the early second millennium BCE display; boyer2011 itself was not consulted page by page
- Gap: al-Khwarizmi's treatise (Baghdad, c. 820) sorts quadratics into six cases with positive coefficients only, as the entry states; the recorded bibliography entry (alkhwarizmi820) marks its date approximate
- Gap: Descartes's basis was set to descartes1637; La Geometrie (1637) introduces the notation for powers and the a, b, c and x, y, z conventions the entry credits to him
- Gap: the derivations were recomputed and the three worked equations with their substitutions check out; the floating-point example returns minus 7.450580596923828 times ten to the minus nine against a true value near minus ten to the minus eight, an error of about a quarter as the entry claims
- Gap: the numerical-conditioning paragraph should still be reviewed against a standard floating-point reference (goldberg1991 is already in the bibliography)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 018 Viète’s formulas  (score 10)

- [ ] Date: 1591 — status attributed, basis viete1591
  - Note: the 1591 work is the In artem analyticem isagoge (Tours); the root-coefficient relations themselves appear in De aequationum recognitione et emendatione, completed by 1593 and published posthumously in 1615 (ed. Alexander Anderson)
- [ ] Person: François Viète — author, basis viete1591
- [ ] Person: Albert Girard — independent, basis girard1629
- [⚠] Person: Newton — populariser, basis unverified
- [⚠] Claim c1 [theorem]: the two roots of a quadratic sum to minus b over a and multiply to c over a — basis unverified
- [ ] Claim c2 [theorem]: each coefficient of a degree n polynomial is an elementary symmetric function of its roots, with alternating signs — basis girard1629
- [⚠] Claim c3 [theorem]: every symmetric polynomial expression in the roots can be rewritten in terms of the coefficients — basis unverified
- [⚠] Claim c4 [theorem]: the eigenvalues of a two by two matrix sum to its trace and multiply to its determinant — basis unverified
- Gap: the Viète, Girard and Newton attributions were checked against secondary accounts: Viète's relations are in De aequationum recognitione et emendatione, completed by 1593 and published posthumously in 1615 (ed. Alexander Anderson); the 1591 Isagoge is the founding treatise of symbolic algebra, so the body sentence about publishing the relations in 1591 was corrected on 2026-11-27 (completed by 1593, published posthumously in 1615)
- Gap: Girard's Invention nouvelle en l'algèbre (1629) asserts the degree-n pattern, matching the recorded girard1629
- Gap: Newton's Arithmetica universalis (Cambridge, 1707, edited by William Whiston) is real and contains the general relations; a bibliography record is proposed (newton1707) and the attribution stays unverified until it lands
- Gap: the worked numbers were recomputed; the quadratic, the cubic with roots 1, 2, 3, the sum of squares and the 2-by-2 matrix example all agree
- Gap: the matrix paragraph needs a linear-algebra review to confirm the characteristic-polynomial convention used
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 024 Catalan numbers  (score 10)

- [ ] Date: 1750s — status attributed, basis segner1758
- [⚠] Secondary date: Leonhard Euler (1751) — basis unverified
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Johann Andreas Segner — author, basis segner1758
- [ ] Person: Eugène Charles Catalan — independent, basis catalan1838
- [⚠] Claim c1 [theorem]: the nth Catalan number equals the central binomial coefficient divided by n plus one — basis unverified
- [⚠] Claim c2 [theorem]: the Catalan numbers count triangulations of a polygon, balanced bracketings and lattice routes that stay below the diagonal — basis unverified
- [⚠] Claim c3 [theorem]: every Catalan object splits into a left and a right part of the same kind, which gives a convolution recurrence — basis unverified
- [⚠] Claim c4 [theorem]: the closed form comes from solving the quadratic equation satisfied by the generating function — basis unverified
- Gap: verified 2026-11-27; Euler's 1751 letter to Goldbach, Segner 1758 (Novi Comment. 7, 203-210) and Catalan 1838 (J. Math. Pures Appl. 3, 508-516); all demonstration arithmetic recomputed and correct
- Gap: the Euler-Goldbach letter is now recorded in the bibliography as euler1751goldbach; the record basis stays unverified pending a page-level check
- Gap: the generating-function solution of the Catalan recurrence is quoted without its full derivation
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 032 Four-colour theorem  (score 10)

- [ ] Date: 1976 — status attested, basis appel1976
- [⚠] Secondary date: Francis Guthrie (1852) — basis unverified
- [⚠] Person: Francis Guthrie — author, basis unverified
- [ ] Person: Kenneth Appel — author, basis appel1976
- [ ] Person: Wolfgang Haken — author, basis appel1976
- [ ] Claim c1 [theorem]: every finite planar map can be coloured with four colours so that regions sharing a boundary segment receive different colours — basis appel1976
- [⚠] Claim c2 [theorem]: four colours are sometimes necessary, because the complete graph on four vertices needs four — basis unverified
- [⚠] Claim c3 [theorem]: a smallest counterexample can be taken to be a triangulation, whose average vertex degree is less than six — basis unverified
- [⚠] Claim c4 [proof-sketch]: discharging distributes a charge over vertices and faces to force one of a finite list of reducible patterns — basis unverified
- Gap: the Francis Guthrie attribution of 1852 and the later Robertson-Sanders-Seymour-Thomas proof rest on sources now recorded in the bibliography as may1965 and robertson1997
- Gap: the formal-verification literature is now recorded in the bibliography as gonthier2008, though its account has not been independently checked
- Gap: an independent combinatorics review is required for the proof outline
- Gap: the display-equation descriptions need review by a screen-reader user
- Gap: claim c1 now rests on appel1976; claims c2, c3 and c4 still lack bibliography sources

## 055 Newton’s method  (score 10)

- [ ] Date: 1669 — status attributed, basis newton1711
  - Note: 1669 is the composition date; the basis is the 1711 publication
- [  ] Secondary date: Raphson (1690) — basis raphson1690
- [⚠] Secondary date: Simpson (1740) — basis unverified
- [ ] Person: Newton — author, basis newton1711
- [ ] Person: Raphson — independent, basis raphson1690
- [⚠] Person: Simpson — independent, basis unverified
- [⚠] Claim c1 [definition]: each step replaces the curve by its tangent and takes the crossing with the axis as the next estimate — basis unverified
- [⚠] Claim c2 [theorem]: the new error is the square of the old one times a factor tending to the second derivative over twice the first — basis unverified
- [⚠] Claim c3 [theorem]: the number of correct digits roughly doubles at each step — basis unverified
- [⚠] Claim c4 [theorem]: the iteration can be trapped in a two-cycle and never reach a root that exists — basis unverified
- [⚠] Claim c5 [theorem]: the method is Taylor's theorem truncated after the first derivative, with the truncated equation solved at every step — basis unverified
- Gap: the Simpson 1740 form is verified against secondary scholarship (Gander's 'Landmarks' survey; historical literature), and the superattracting two-cycle is confirmed by direct computation; a bibliography entry for Simpson 1740 is proposed but not yet added
- Gap: a direct reading of Newton's 1669 manuscript and Simpson's essay of 1740 remains desirable
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 098 Vector spaces and bases  (score 10)

- [ ] Date: 1844–1888 — status attributed, basis grassmann1844
- [ ] Person: Hermann Grassmann — author, basis grassmann1844
- [ ] Person: Giuseppe Peano — author, basis peano1888
- [⚠] Person: Georg Hamel — author, basis unverified
- [⚠] Claim c1 [definition]: a basis must span the space and be linearly independent — basis unverified
- [⚠] Claim c2 [theorem]: every vector has a unique expansion in the basis, and the coefficients are its coordinates — basis unverified
- [⚠] Claim c3 [theorem]: an independent list can never be longer than a spanning list, so any two bases have the same length — basis unverified
- [⚠] Claim c4 [definition]: dimension is the number of vectors any basis must contain, the part of the description no choice can alter — basis unverified
- [⚠] Claim c5 [theorem]: the real numbers viewed as a vector space over the rationals have a basis, necessarily uncountable — basis unverified
- Gap: the axiomatic-definition attribution is confirmed by secondary sources, but the primary texts of Grassmann 1844 and Peano 1888 remain unconsulted
- Gap: claims c1 to c4 await recorded sources; axler2015 is now recorded in the bibliography
- Gap: claim c5 and the Hamel entry now have hamel1905 recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 100 Determinant  (score 10)

- [ ] Date: late 17th century — status attributed, basis leibniz1693
- [ ] Person: Gottfried Leibniz — author, basis leibniz1693
- [ ] Person: Seki Takakazu — independent, basis seki1683
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1812
- [ ] Person: Arthur Cayley — author, basis cayley1858
- [ ] Person: James Joseph Sylvester — author, basis sylvester1850
- [ ] Claim c1 [definition]: the determinant is a sum over all permutations of the sign of the permutation times a product of entries, one from each row and column — basis leibniz1693
- [⚠] Claim c2 [definition]: the determinant is the signed volume of the parallelepiped spanned by the columns — basis unverified
- [⚠] Claim c3 [theorem]: exactly one function is linear in each column, alternating and one on the identity, and the permutation sum is that function — basis unverified
- [⚠] Claim c4 [theorem]: the determinant of a product is the product of the determinants — basis unverified
- [⚠] Claim c5 [theorem]: a zero determinant means dependent columns, no inverse, and a collapse of volume — basis unverified
- Gap: Cramer’s rule, the determinantal formula displaced from the former 101, is named and stated here with its 1750 attribution (cramer1750, record details checked 2026-12-04); no worked example is given, matching the displaced entry's practical caution
- Gap: Seki's 1683 Kai Fukudai no Hō is confirmed by the secondary literature (Osada 2018) and recorded (seki1683, added 2026-11-27); the Leibniz correspondence entry (leibniz1693) remains marked details-unchecked
- Gap: the uniqueness theorem is stated with a proof sketch; the argument was checked during this review and is sound, but the printed treatment remains a sketch
- Gap: the numerical remark about small determinants and conditioning is mathematically correct (the determinant of c times A is c to the n times the determinant of A) but has not been signed off by a numerical analyst
- Gap: Cayley's 1858 memoir now carries the basis cayley1858; Sylvester's 1850 coining of the word matrix is recorded (sylvester1850, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 127 Lie groups and Lie algebras  (score 10)

- [ ] Date: 1870s–1890s — status attributed, basis lie1888
- [ ] Person: Sophus Lie — author, basis lie1888
- [⚠] Person: Wilhelm Killing — author, basis unverified
- [ ] Person: Élie Cartan — author, basis cartan1894
- [⚠] Claim c1 [definition]: The Lie algebra of a Lie group is the tangent space at the identity, a vector space of the same dimension carrying a bilinear antisymmetric bracket that obeys the Jacobi identity — basis unverified
- [⚠] Claim c2 [theorem]: The bracket is the second-order term left over when the flows of two generators are composed and undone in turn — basis unverified
- [⚠] Claim c3 [theorem]: The algebra determines the group near the identity, and determines the simply connected group outright, every other group with that algebra being a quotient by a discrete subgroup — basis unverified
- [⚠] Claim c4 [theorem]: The three infinitesimal rotations satisfy the cyclic bracket relations, and exponentiating one of them gives the matrix of a rotation through an angle — basis unverified
- [⚠] Claim c5 [theorem]: The rotation group and the unit quaternions share the same three-dimensional algebra, and one covers the other twice — basis unverified
- Gap: the attributions to Lie and Cartan are now checked against lie1888 and cartan1894; Killing's classification paper (Mathematische Annalen 31 to 36, 1888 to 1890) is recorded as killing1888 (added 2026-11-27)
- Gap: the physics statements about gauge fields and the Standard Model are summaries without sources
- Gap: the claims c1 to c5 rest on textbook Lie theory; a citation, proposed as Hall 2003, is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 139 Cohomology  (score 10)

- [ ] Date: 1930s — status attributed, basis cech1932
- [ ] Person: Eduard Čech — independent, basis cech1932
- [ ] Person: Georges de Rham — independent, basis derham1931
- [⚠] Person: James Waddell Alexander — independent, basis unverified
- [⚠] Person: Andrey Kolmogorov — independent, basis unverified
- [⚠] Person: Hassler Whitney — independent, basis unverified
- [⚠] Claim c1 [theorem]: the cohomology groups of a space are determined by its homology groups — basis unverified
- [⚠] Claim c2 [definition]: the cup product combines a class of degree p with one of degree q into a class of degree p plus q — basis unverified
- [⚠] Claim c3 [theorem]: the complex projective plane and the wedge of a two-sphere with a four-sphere have the same cohomology groups but different rings — basis unverified
- [ ] Claim c4 [definition]: a cohomology class is a way of measuring chains that gives the same answer on chains differing by a boundary — basis cech1932
- [⚠] Claim c5 [theorem]: the cup product has a geometric reading as intersection of cycles — basis unverified
- Gap: the cup-product attributions are verified — Alexander, On the connectivity ring of an abstract space, Ann. of Math. 37, 1936, 698–708; Kolmogorov, Homologiering des Komplexes und des lokal-bikompakten Raumes, Mat. Sb. 1(43):5, 1936, 701–706; Whitney, On products in a complex, Ann. of Math. 39, 1938. Čech 1932 and de Rham 1931 are recorded in research/references.bib; keys alexander1936, kolmogorov1936, whitney1938 added 2026-11-27
- Gap: the mod-2 ring computation for the projective plane is standard and re-derived here, but a citable source (hatcher2002, Hatcher, Algebraic Topology) is now in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 144 Poincaré conjecture and Ricci flow  (score 10)

- [ ] Date: 1904–2003 — status attributed, basis poincare1904
- [ ] Person: Henri Poincaré — author, basis poincare1904
- [⚠] Person: Stephen Smale — independent, basis unverified
- [⚠] Person: Michael Freedman — independent, basis unverified
- [⚠] Person: Richard Hamilton — author, basis unverified
- [ ] Person: Grigori Perelman — author, basis perelman2002
- [ ] Claim c1 [theorem]: a closed simply connected three-manifold is homeomorphic to the three-sphere — basis poincare1904
- [ ] Claim c2 [definition]: simple connectivity is triviality of the fundamental group — basis poincare1895
- [⚠] Claim c3 [model]: Ricci flow deforms the metric in the direction that averages curvature out — basis unverified
- [⚠] Claim c4 [theorem]: the round three-sphere shrinks under Ricci flow and vanishes in finite time — basis unverified
- [ ] Claim c5 [theorem]: every closed three-manifold splits into pieces carrying one of eight geometries, and the conjecture is the case with nothing to split — basis perelman2002
- [⚠] Claim c6 [theorem]: in dimension four there are infinitely many simply connected closed manifolds, so no loop condition pins one down — basis unverified
- Gap: the sequence from Poincaré’s 1904 complement through Smale (1961), Freedman (1982), Hamilton (1982) and Perelman (2002–2003) is verified against the literature; Smale, Freedman and Hamilton have no recorded source in research/references.bib
- Gap: the account of Ricci flow with surgery compresses Perelman’s three preprints into a paragraph and needs mathematical review
- Gap: geometrisation is verified as stated: the eight-geometry decomposition is Thurston’s conjecture proved in Perelman’s preprints, and the classification of closed three-manifolds follows; the verification expositions (Cao–Zhu, Morgan–Tian, Kleiner–Lott) are not recorded in research/references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 154 Markov chains  (score 10)

- [ ] Date: c. 1906 — status attested, basis markov1906
- [ ] Person: Andrey Markov — author, basis markov1906
- [ ] Person: Nicholas Metropolis — author, basis metropolis1953
- [⚠] Person: W. K. Hastings — independent, basis unverified
- [⚠] Claim c1 [definition]: the next state is conditionally independent of the whole past once the present state is fixed — basis unverified
- [⚠] Claim c2 [theorem]: when the chain is irreducible and aperiodic, the law of the state tends to the stationary distribution from any starting point — basis unverified
- [⚠] Claim c3 [theorem]: deviations from the stationary distribution shrink like the second largest eigenvalue raised to the number of steps — basis unverified
- [⚠] Claim c4 [empirical]: a two-state weather chain settles at two thirds sunny, and a million simulated steps spent zero point six six six four of the time sunny — basis unverified
- [⚠] Claim c5 [theorem]: the Markov property belongs to the chosen state space rather than to the process, since a single bit fails where a pair of bits succeeds — basis unverified
- Gap: the Perron-Frobenius argument is only named, not proved, in the entry
- Gap: the Hastings 1970 and PageRank 1998 attributions are now recorded in research/references.bib
- Gap: the convergence, eigenvalue and mixing claims (c2 and c3) are now supported by levinpereswilmer2009 in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 166 Nyquist–Shannon sampling theorem  (score 10)

- [ ] Date: 1928–1949 — status disputed, basis nyquist1928
- [⚠] Secondary date: E. T. Whittaker (1915) — basis unverified
- [⚠] Secondary date: Vladimir Kotelnikov (1933) — basis unverified
- [  ] Secondary date: Claude Shannon (1949) — basis shannon1949b
- [ ] Person: Harry Nyquist — author, basis nyquist1928
- [ ] Person: Claude Shannon — author, basis shannon1949b
- [⚠] Person: E. T. Whittaker — independent, basis unverified
- [⚠] Person: Vladimir Kotelnikov — independent, basis unverified
- [ ] Claim c1 [theorem]: a signal that contains no frequencies above a highest frequency is determined completely by its samples taken faster than twice that frequency — basis shannon1949b
- [⚠] Claim c2 [theorem]: at or below twice the highest frequency the determination fails, since two different band-limited signals can produce exactly the same samples — basis unverified
- [ ] Claim c3 [theorem]: the reconstruction is a sum of shifted sinc functions — basis shannon1949b
- [⚠] Claim c4 [proof-sketch]: sampling in time multiplies by a train of impulses, which repeats the spectrum at intervals of the sampling frequency, so overlap is permanent and no filter can separate the copies — basis unverified
- [⚠] Claim c5 [theorem]: a 2200 Hz tone sampled at 2500 Hz has exactly the samples of a 300 Hz tone, so no reconstruction can tell which was sent — basis unverified
- [⚠] Claim c6 [empirical]: the reconstruction of a cosine at a point halfway between samples, with 401 terms, gave 0.587781 against a true value of 0.587785 — basis unverified
- Gap: the 1928, 1933, 1949 and earlier interpolation sources are verified against the published papers (Nyquist 1928; Whittaker 1915; Kotelnikov 1933; Shannon 1949); Whittaker and Kotelnikov have no recorded source in research/references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 194 Newton’s universal gravitation  (score 10)

- [ ] Date: 1687 — status attested, basis newton1687
- [⚠] Secondary date: Robert Hooke (1670) — basis unverified
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Robert Hooke — independent, basis unverified
- [ ] Person: Henry Cavendish — author, basis cavendish1798
- [⚠] Person: Joseph Bertrand — author, basis unverified
- [ ] Claim c1 [model]: the gravitational force between two bodies is proportional to the product of their masses and falls as the square of the distance between their centres — basis newton1687
- [ ] Claim c2 [theorem]: an inverse-square force produces elliptical orbits, and the numerical check against the Moon turned a proportionality into a quantitative law — basis newton1687
- [⚠] Claim c3 [theorem]: only the inverse square and the linear spring force give closed orbits for every bound set of initial conditions — basis unverified
- [ ] Claim c4 [empirical]: Cavendish's experiment of 1798 measured the attraction between lead spheres and reported the density of the Earth — basis cavendish1798
- [⚠] Claim c5 [empirical]: Mercury's perihelion precesses by forty-three arcseconds per century more than the other planets can explain, and general relativity accounted for it in 1915 — basis unverified
- [⚠] Claim c6 [empirical]: G is absurdly small, so gravity is negligible between laboratory objects and dominant in the sky only because one side of the comparison is a planet — basis unverified
- Gap: the priority dispute with Hooke needs its recorded source checked and a reading of the relevant correspondence before the discovery section can be treated as settled
- Gap: the claim that Newton delayed publication over a wrong figure for the Earth’s radius is traditional and needs a primary source
- Gap: the Bertrand 1873 closed-orbit theorem, Einstein's 1915 Mercury calculation and the modern CODATA value of G lack entries in research/references.bib (proposed in the claim-check report); claims c3, c5 and c6 stay basis-unverified until then
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 196 Conservation of energy  (score 10)

- [ ] Date: 1847 — status attested, basis helmholtz1847
- [⚠] Secondary date: Gottfried Wilhelm Leibniz (1686) — basis unverified
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [⚠] Person: James Prescott Joule — independent, basis unverified
- [ ] Person: Hermann von Helmholtz — author, basis helmholtz1847
- [ ] Person: Emmy Noether — author, basis noether1918
- [⚠] Person: Wolfgang Pauli — author, basis unverified
- [ ] Claim c1 [model]: in an isolated system the total energy at one moment equals the total at any later moment — basis helmholtz1847
- [⚠] Claim c2 [proof-sketch]: multiplying Newton's second law by the velocity and integrating along the path gives the work-energy statement — basis unverified
- [ ] Claim c3 [theorem]: a device cannot deliver work without drawing on an equivalent store — basis helmholtz1847
- [ ] Claim c4 [theorem]: energy is the quantity associated with invariance under shifts of time — basis noether1918
- [⚠] Claim c5 [empirical]: when beta decay appeared to lose energy around 1930, Pauli proposed an unseen particle, and the neutrino was detected in 1956 — basis unverified
- Gap: the remark about energy in a general curved spacetime is standard and correct as stated but awaits a dedicated relativity review before the entry advances
- Gap: the beta-decay and neutrino dates are verified against history-of-physics accounts (Pauli's letter of 4 December 1930; Cowan et al., Science 124 (1956) 103–104); neither source is yet recorded in research/references.bib
- Gap: the Leibniz, Joule and Pauli attributions are verified but their primary sources (leibniz1686, joule1850, pauli1930) are recorded in research/references.bib (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 222 Cosmological constant  (score 10)

- [ ] Date: 1917 — status attested, basis einstein1917
- [ ] Person: Albert Einstein — author, basis einstein1917
- [ ] Person: Friedmann — independent, basis friedmann1922
- [ ] Person: Georges Lemaître — independent, basis lemaitre1927
- [⚠] Person: Lovelock — author, basis unverified
- [ ] Claim c1 [definition]: the constant enters the field equations as a term proportional to the metric and acts as a fluid with density Lambda c squared over eight pi G and negative pressure — basis einstein1917
- [⚠] Claim c2 [theorem]: the equation-of-state parameter of the constant is exactly minus one — basis unverified
- [⚠] Claim c3 [theorem]: Lovelock's theorem leaves exactly one spare constant built from the metric and at most two derivatives — basis unverified
- [⚠] Claim c4 [empirical]: supernova surveys in 1998 found the expansion accelerating rather than slowing, and the constant was reinstated as the simplest account of the data — basis unverified
- [⚠] Claim c5 [empirical]: summing zero-point energies to the Planck scale gives a vacuum energy about a hundred and twenty orders of magnitude larger than the measured value — basis unverified
- Gap: the remark usually translated as Einstein’s “biggest blunder” is second-hand and needs a primary source before it is quoted
- Gap: the 1998 supernova results have been checked against Riess et al. 1998 (Astronomical Journal 116, 1009) and Perlmutter et al. 1999 (Astrophysical Journal 517, 565); the proposed bib entries await addition to research/references.bib
- Gap: the discovery section dates both supernova programmes to 1998, but the Perlmutter et al. measurement was announced in 1998 and published in 1999, so the sentence needs a qualifier at history review
- Gap: the numerical value of the constant is computed here from an assumed expansion rate and density fraction, not taken from a data release
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 235 Antimatter prediction  (score 10)

- [ ] Date: 1928–1933 — status attributed, basis dirac1928a
- [⚠] Secondary date: Patrick Blackett and Giuseppe Occhialini (1933) — basis unverified
- [ ] Person: Paul Dirac — author, basis dirac1931
- [ ] Person: Carl Anderson — independent, basis anderson1932
- [⚠] Person: Patrick Blackett — independent, basis unverified
- [⚠] Person: Giuseppe Occhialini — independent, basis unverified
- [ ] Claim c1 [theorem]: the spectrum of the free Dirac Hamiltonian is symmetric about zero, with eigenvalues plus E twice and minus E twice — basis dirac1928a
- [ ] Claim c2 [model]: a hole in the filled negative-energy states behaves as a particle with the mass of the electron and the opposite charge — basis dirac1931
- [⚠] Claim c3 [theorem]: if a spinor solves the Dirac equation in a potential, its charge conjugate solves the equation with the potential reversed, so the antiparticle has the same mass and the opposite charge — basis unverified
- [ ] Claim c4 [empirical]: the positron was found in 1932 as tracks that could only be produced by a positively charged particle with the electron mass — basis anderson1932
- [⚠] Claim c5 [theorem]: a photon of at least twice m c squared can create an electron-positron pair, and a single photon cannot annihilate a pair because energy and momentum cannot both be conserved — basis unverified
- Gap: the hole-theory history, including Dirac’s initial identification of the hole with the proton, needs primary-source checks
- Gap: the charge-conjugation identity is verified only in the standard representation of the gamma matrices
- Gap: the Blackett-Occhialini confirmation of 1933 is verified against their Proceedings of the Royal Society A 139, 699-726 paper; the blackett1933 bibliography entry is recorded (added 2026-11-27)
- Gap: claim c5 (pair-production threshold and the single-photon impossibility) is a standard QED kinematic result with no bibliography basis; a QED textbook entry is needed
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 237 Bell’s theorem  (score 10)

- [ ] Date: 1964–2022 — status attributed, basis bell1964
- [ ] Person: John Bell — author, basis bell1964
- [⚠] Claim c1 [theorem]: a local hidden-variable model must satisfy the CHSH inequality: the combination of four correlations has magnitude at most two — basis unverified
- [⚠] Claim c2 [theorem]: quantum mechanics predicts settings and entangled states for which the magnitude reaches two times the square root of two — basis unverified
- [⚠] Claim c3 [theorem]: for a fixed hidden variable the CHSH combination is always plus or minus two, and averaging cannot enlarge it — basis unverified
- [⚠] Claim c4 [definition]: local here means local causality: conditional on the hidden variable, the joint outcome probability is a product of response probabilities, each depending only on its own setting — basis unverified
- [⚠] Claim c5 [empirical]: experiments observe correlations that violate the inequality while the relevant loopholes are controlled — basis unverified
- Gap: Bell’s 1964 paper (Physics Physique Fizika 1, 195–200) is verified against the publisher record; the CHSH paper (Clauser, Horne, Shimony, Holt, Phys. Rev. Lett. 23, 880–884, 1969) and the 2022 Nobel press release were checked; bibliography entries for both are proposed
- Gap: the CHSH bound (absolute S at most two) and the quantum maximum two root two were re-derived and match the entry
- Gap: an independent quantum-foundations review is still required for the assumptions behind the CHSH formulation
- Gap: the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication records
- Gap: the display-equation descriptions need review by a screen-reader user

## 239 Higgs mechanism  (score 10)

- [ ] Date: 1963–2013 — status attributed, basis higgs1964
  - Note: the span runs from the 1963 condensed-matter precursor to the 2013 discovery of the boson; the basis is the 1964 paper
- [  ] Secondary date: Robert Brout and François Englert (1964) — basis brout1964
- [⚠] Secondary date: Gerald Guralnik, Carl Hagen and Tom Kibble (1964) — basis unverified
- [ ] Person: Peter Higgs — author, basis higgs1964
- [ ] Person: François Englert — author, basis brout1964
- [ ] Person: Robert Brout — author, basis brout1964
- [⚠] Person: Gerald Guralnik — author, basis unverified
- [⚠] Person: Philip Anderson — independent, basis unverified
- [ ] Claim c1 [theorem]: a gauge symmetry forbids a mass term for the gauge boson, because such a term is not invariant under a gauge transformation — basis higgs1964
- [ ] Claim c2 [model]: with a scalar potential whose minima form a ring away from zero, the vacuum selects one point and the gauge bosons coupled to the broken generators acquire a mass proportional to the expectation value — basis higgs1964
- [ ] Claim c3 [theorem]: in the abelian model the kinetic term of the scalar contains half g v squared times A mu A mu, so the gauge boson acquires mass g v — basis higgs1964
- [⚠] Claim c4 [empirical]: the W and Z bosons were found at CERN in 1983 with the masses the theory required, 80.377 and 91.188 GeV — basis unverified
- [⚠] Claim c5 [empirical]: the scalar boson was found in 2012 at 125 GeV, and the measured mass is 125.25 GeV — basis unverified
- [⚠] Claim c6 [model]: with the measured couplings the quartic term runs to negative values near ten to the ten GeV, which makes the vacuum metastable rather than stable — basis unverified
- Gap: the numerical values in the demonstration are a reconstruction from measured masses, not a prediction, and scheme dependence of the couplings is not treated
- Gap: the metastability estimate depends on the top quark mass and on higher-order corrections not reviewed here
- Gap: the bib needs guralnik1964, anderson1963, pdg2022 and degrassi2012 keys; the naming convention still rests on secondary accounts
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 003 Positional number systems  (score 9)

- [ ] Date: 2nd millennium BCE — status attributed, basis boyer2011
- [ ] Person: Brahmagupta — author, basis brahmagupta628
- [ ] Person: al-Khwarizmi — author, basis crossleyhenry1990
- [⚠] Claim c1 [definition]: a numeral is a sum with one term per position, each a digit multiplied by the base raised to the power of that position — basis unverified
- [⚠] Claim c2 [theorem]: shifting every digit one place left multiplies the number by the base, and long multiplication elaborates that shift — basis unverified
- [⚠] Claim c3 [theorem]: restricting every digit to zero through the base minus one makes the sum a canonical name, because the remainder on division by the base is unique — basis unverified
- [⚠] Claim c4 [theorem]: a numeral with the largest digit in every place after the point equals one, which is why canonical form must exclude the repeating expansion — basis unverified
- [ ] Claim c5 [theorem]: one tenth has no finite binary expansion, so in double precision nought point one is not exactly one tenth — basis goldberg1991
- Gap: the Babylonian, Chinese and Mayan accounts of place value rest on boyer2011, a general history; primary-source records and dates are still wanted before the discovery section can be treated as final
- Gap: the Latin transmission of al-Khwarizmi's Indian reckoning is verified against Crossley and Henry 1990, the translation of Cambridge University Library Ms. Ii.vi.5 (key crossleyhenry1990, added 2026-11-27); the Arabic original and the earlier Latin chain remain lost
- Gap: the floating-point example is checked against binary64 - nought point one is not exactly one tenth and nought point one plus nought point two misses nought point three; a printed reference (key goldberg1991, added 2026-11-27) would complete the sourcing
- Gap: the claims in the demonstration were recomputed and agree with the entry (base-seven conversion of 2026, the repeating-numeral series, the digit-range argument)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 008 Arithmetic progressions  (score 9)

- [ ] Date: 1st century CE — status attributed, basis ninechapters100
  - Note: the body declines a discovery date; the earliest problem text in the bibliography is the Nine Chapters, c. 100 CE; MacTutor notes its chapter 3 (Distribution by Proportion) uses arithmetic and geometric progressions
- [⚠] Claim c1 [definition]: the term at position n equals the first term plus n minus one times the common difference — basis unverified
- [⚠] Claim c2 [theorem]: the sum of the first n terms equals n times the first plus last term over two — basis unverified
- [⚠] Claim c3 [theorem]: an arithmetic progression is a single residue class modulo the common difference, travelled in order — basis unverified
- [⚠] Claim c4 [theorem]: if three terms of a progression are prime and all exceed three, the common difference is a multiple of six — basis unverified
- [ ] Claim c5 [theorem]: every admissible difference carries infinitely many primes, and progressions of primes of every finite length exist — basis dirichlet1837
- Gap: the entry declines a discovery date by design; the recorded chronology basis is the Nine Chapters (ninechapters100, c. 100 CE), and MacTutor notes that its chapter 3 (Distribution by Proportion) uses arithmetic and geometric progressions, so the basis is defensible though not a statement of priority
- Gap: the worked numbers were recomputed; the hundredth term is 304, twice the sum is 100 times 7 plus 304, giving 31100, and the sum itself is 15550; the three-prime argument and the 3, 5, 7 exception were checked
- Gap: Dirichlet's theorem is recorded (dirichlet1837); the Green-Tao theorem has no bibliography record yet (proposed key greentao2008, Annals of Mathematics 167 (2008) 481-547)
- Gap: the claim that second differences vanish is stated for the discrete case and should be checked by a reviewer against the finite-difference convention used elsewhere in the book
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 009 Geometric progressions  (score 9)

- [ ] Date: 1614 — status attested, basis napier1614
- [ ] Person: Napier — author, basis napier1614
- [ ] Person: Malthus — author, basis malthus1798
- [⚠] Claim c1 [definition]: the term at position n equals the first term multiplied by the common ratio raised to n minus one — basis unverified
- [⚠] Claim c2 [theorem]: the sum of the first n terms equals the first term times one minus r to the n over one minus r — basis unverified
- [⚠] Claim c3 [theorem]: taking logarithms turns the closed form into an arithmetic progression — basis unverified
- [⚠] Claim c4 [theorem]: each term is the geometric mean of its neighbours — basis unverified
- [⚠] Claim c5 [theorem]: a geometric progression with ratio above one eventually overtakes any polynomial — basis unverified
- Gap: Napier's Descriptio (Edinburgh, 1614) was checked against library catalogues, and Malthus's Essay (London, 1798) was checked against the 1798 text; the geometric-versus-arithmetic contrast is verified from the first chapter of the Essay
- Gap: the pre-history of compounding in commercial arithmetic is summarised without a source and still awaits one
- Gap: the worked numbers were recomputed; 2 plus 6 plus 18 plus 54 equals 80, 1000 times 1.05 to the thirtieth is 4321.94, the doubling times are 14.2 and 7.3 years, and 2 to the n overtakes n squared from n equal to 5 and n cubed from n equal to 10
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 015 Golden ratio  (score 9)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Person: Pacioli — author, basis pacioli1509
- [⚠] Claim c1 [definition]: phi is the positive root of x squared minus x minus one, and the same equation rearranged gives phi squared equals phi plus one — basis unverified
- [⚠] Claim c2 [theorem]: phi is irrational, since a monic quadratic with integer coefficients has no rational root here — basis unverified
- [⚠] Claim c3 [theorem]: phi is the fixed point of the map sending x to one plus one over x, and the derivative there has magnitude about nought point three eight two, which is why the iteration converges — basis unverified
- [ ] Claim c4 [theorem]: the ratio of the diagonal to the side of a regular pentagon is exactly phi — basis euclid1908
- [⚠] Claim c5 [empirical]: claims that a particular building uses the ratio are measurement claims about the building, settled by measurement rather than by the algebra — basis unverified
- Gap: Euclid's extreme and mean ratio (Book VI, definition 3, with the construction in II.11) and Book XIII, Proposition 8, which cuts a pentagon diagonal in extreme and mean ratio with the greater segment equal to the side, were checked against Heath's translation (euclid1908)
- Gap: Pacioli's De divina proportione was checked; printed in Venice in 1509 by Paganino Paganini, and the modern label golden section is a nineteenth-century term (Wolff 1833, Ohm 1835), both as the entry says
- Gap: the worked numbers were recomputed; phi squared equals phi plus one, one over phi equals phi minus one (about 0.618), the geometric series sums to phi, the fixed-point derivative has magnitude about 0.382, and the pentagon diagonal over the side equals two times the cosine of 36 degrees, which is phi
- Gap: the fixed-point convergence argument was recomputed and holds; an independent mathematical review is still wanted
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 020 Lagrange interpolation  (score 9)

- [ ] Date: 1795 — status attested, basis lagrange1795
- [  ] Secondary date: Edward Waring (1779) — basis waring1779
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1795
- [ ] Person: Edward Waring — independent, basis waring1779
- [⚠] Person: Newton — independent, basis unverified
- [⚠] Claim c1 [theorem]: n plus one data points at distinct nodes determine exactly one polynomial of degree at most n — basis unverified
- [⚠] Claim c2 [definition]: each basis polynomial equals one at its own node and zero at every other node — basis unverified
- [⚠] Claim c3 [theorem]: evaluation at the nodes is an isomorphism between polynomials of degree at most n and n plus one values — basis unverified
- [⚠] Claim c4 [empirical]: interpolating a fixed test function at equally spaced nodes gives errors that grow as nodes are added — basis unverified
- Gap: verified 2026-11-27; Lagrange 1795 (fifth lecture of the Leçons élémentaires, École Normale), Waring 1779 (Phil. Trans. 69, 59-67) and the Runge error figures (recomputed; 1.045, 3.663, 14.39) all check out; the discovery section misnames the 1795 work and needs a body fix
- Gap: the Newton divided-difference attribution rests on secondary accounts (Meijering 2002; Handbook of Numerical Analysis vol. 3); a primary-text reading remains open
- Gap: the claim about Indian astronomical interpolation rules is broad and remains uncited
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 023 Inclusion–exclusion principle  (score 9)

- [ ] Date: early 18th century — status attributed, basis demoivre1718
- [ ] Person: Abraham de Moivre — author, basis demoivre1718
- [ ] Person: Legendre — independent, basis legendre1798
- [⚠] Person: Poincaré — populariser, basis unverified
- [⚠] Claim c1 [theorem]: the size of a union of two finite sets equals the sum of their sizes minus the size of their intersection — basis unverified
- [⚠] Claim c2 [theorem]: for a family of sets the sizes alternate, adding singleton sets, subtracting pairwise overlaps and adding triple overlaps up to the full intersection — basis unverified
- [⚠] Claim c3 [theorem]: an element lying in exactly k sets contributes one to the alternating sum, so every element is counted once — basis unverified
- [⚠] Claim c4 [theorem]: the number of permutations of n objects with no fixed point is n factorial times the alternating sum of reciprocal factorials — basis unverified
- Gap: verified 2026-11-27; the de Moivre 1718 attribution and Legendre's 1798 Essai sieve are supported by secondary accounts, and Poincaré's name on the probability form is standard French usage (formule de Poincaré, formule du crible)
- Gap: primary-text reading of de Moivre's Doctrine of Chances and Legendre's Essai remains open; the records keep basis unverified where no bibliography entry exists
- Gap: the general n-set form is stated and used but its derivation is only sketched in the body
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 026 Möbius inversion  (score 9)

- [ ] Date: 1832 — status attested, basis mobius1832
- [ ] Person: Möbius — author, basis mobius1832
- [⚠] Claim c1 [theorem]: a sum of a function over the divisors of a number can be undone by a signed sum over the same divisors weighted by the Möbius function — basis unverified
- [⚠] Claim c2 [definition]: the Möbius function is zero on numbers with a repeated prime factor and otherwise plus or minus one according to the number of prime factors — basis unverified
- [⚠] Claim c3 [theorem]: the sum of the Möbius function over the divisors of a number is one when the number is one and zero otherwise — basis unverified
- [⚠] Claim c4 [theorem]: the sum of the totients of the divisors of n is n — basis unverified
- [⚠] Claim c5 [theorem]: the Möbius function is the coefficient sequence of the reciprocal of the zeta function — basis unverified
- Gap: verified 2026-11-27; the Möbius 1832 paper (Crelle 9, 105-123), the totient divisor sum, the inversion examples at n equal twelve and the Dirichlet-series identity were recomputed and match
- Gap: the equivalence between the prime number theorem and the growth of the partial sums of the Möbius function is stated without proof and remains basis unverified
- Gap: the historical priority of the totient divisor-sum relation is not checked against a primary text
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 036 Law of cosines  (score 9)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid1908
- [⚠] Claim c1 [theorem]: the square on one side equals the sum of the squares on the other two minus twice their product times the cosine of the angle between them — basis unverified
- [⚠] Claim c2 [theorem]: at a right angle the correction vanishes and the Pythagorean theorem returns — basis unverified
- [⚠] Claim c3 [theorem]: rearranged, three measured lengths give an angle, and a negative cosine is the arithmetic form of the third side squared exceeding the sum of the other two — basis unverified
- [⚠] Claim c4 [theorem]: the same equation gives the squared length of a difference of two vectors wherever an inner product exists — basis unverified
- [⚠] Claim c5 [analogy]: the correction is the shadow one side casts on the other, counted twice — basis unverified
- Gap: verified 2026-11-27; Euclid II.12 and II.13 state the obtuse and acute cases, and every demonstration number (6.2450, 10.4403, 104.48 degrees and the coordinate checks) was recomputed and is correct
- Gap: the Islamic-tradition transmission claim in the discovery section is general and remains uncited
- Gap: the dating of Euclid (c. 300 BCE) is the conventional attribution recorded in the bibliography, not independently established
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 043 Ceva’s theorem  (score 9)

- [ ] Date: 1678 — status attested, basis ceva1678
- [  ] Secondary date: al-Mu'taman ibn Hud, Kitab al-Istikmal (1080) — basis hogendijk1995
- [ ] Person: Giovanni Ceva — author, basis ceva1678
- [ ] Claim c1 [theorem]: three lines from the vertices to points on the opposite sides meet exactly when the product of the three directed ratios equals one — basis ceva1678
- [⚠] Claim c2 [theorem]: the medians, the altitudes and the angle bisectors are concurrent, each because its product of ratios equals one — basis unverified
- [⚠] Claim c3 [theorem]: the triple of ratios has two degrees of freedom, like a point in the plane, so a single equation is the right number of conditions — basis unverified
- [⚠] Claim c4 [proof-sketch]: assigning masses in proportion to the barycentric coordinates makes each ratio a quotient of two masses, so the product telescopes to one — basis unverified
- [⚠] Claim c5 [theorem]: the theorem classifies the triangle centres, the centroid to equal ratios, the incentre to the ratios of the side lengths and the symmedian point to their squares — basis unverified
- Gap: the Andalusian precedent is verified against Hogendijk 1995 (key hogendijk1995, added 2026-11-27); the Istikmal survives in fragments and a direct inspection of the manuscript text is still wanted
- Gap: the claim that the trigonometric form appears in the European tradition shortly after 1678 needs a named source; the entry does not assert that Ceva's own book contains it
- Gap: the barycentric proof sketch was reviewed and found sound; the worked triangle, the mass model and the converse case were recomputed and agree with the entry
- Gap: the theorem and its corollaries were verified by recomputation; the book itself (ceva1678) has not been inspected page by page
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 045 Pick’s theorem  (score 9)

- [ ] Date: 1899 — status attested, basis pick1899
- [ ] Person: Georg Pick — author, basis pick1899
- [ ] Claim c1 [theorem]: the area of a simple lattice polygon without holes equals the number of interior lattice points plus half the number on the boundary minus one — basis pick1899
- [⚠] Claim c2 [theorem]: the area of a simple square-lattice polygon is always an integer or a half-integer — basis unverified
- [⚠] Claim c3 [proof-sketch]: the count is additive under gluing along a lattice edge, because points on the shared edge become interior and the changes compensate — basis unverified
- [⚠] Claim c4 [theorem]: in three dimensions the counts of interior and boundary lattice points do not determine a polyhedron's volume — basis unverified
- [⚠] Claim c5 [theorem]: a version for a polygon with holes needs an extra topological correction — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: verified 2026-11-27: Pick 1899 publication details (Sitzungsberichte des deutschen naturwissenschaftlich-medizinischen Vereines für Böhmen "Lotos" in Prag, 19 (1899), 311-319) confirmed against MacTutor and other secondary accounts; the three-dimensional failure verified via Reeve's tetrahedra (1957); bib additions proposed for Reeve (reeve1957) and for the completed page data of pick1899
- Gap: body prose: the discovery section no longer carries the unverified flag; the route into modern textbooks (Steinhaus, Mathematical Snapshots, 1969) is now stated with the publication details (fixed on 2026-11-27)
- Gap: the proof sketch of additivity under gluing was re-derived and checked; independent mathematical review remains open

## 046 Descartes’ circle theorem  (score 9)

- [ ] Date: 1643 — status attributed, basis descartes1643
- [  ] Secondary date: Frederick Soddy (1936) — basis soddy1936
- [ ] Person: René Descartes — author, basis descartes1643
- [ ] Person: Frederick Soddy — independent, basis soddy1936
- [⚠] Claim c1 [theorem]: the square of the sum of four signed curvatures equals twice the sum of their squares — basis unverified
- [⚠] Claim c2 [theorem]: given three tangent circles the fourth curvature is a root of a quadratic, so at most two circles touch all three — basis unverified
- [⚠] Claim c3 [proof-sketch]: the condition is symmetric and homogeneous of degree two, and one configuration of two lines and two equal circles fixes the constant at two — basis unverified
- [⚠] Claim c4 [theorem]: replacing one curvature by the other root generates further circles, and an integer quadruple stays integral — basis unverified
- [⚠] Claim c5 [theorem]: in three dimensions the same argument gives the square of the sum of five curvatures equal to three times the sum of their squares — basis unverified
- [ ] Claim c6 [theorem]: every planar graph is the tangency graph of some circle packing — basis koebe1907
- Gap: the attribution to Descartes’ 1643 correspondence and the priority of the later restatements need checking against primary sources
- Gap: the sphere-packing and integer-curvature claims need an independent number-theory review, now recorded in the bibliography as lagarias2002 and graham2003
- Gap: claim c6 now rests on koebe1907; claims c1 to c5 lack bibliography sources
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 062 Gamma function  (score 9)

- [ ] Date: 1729 — status attributed, basis euler1729
- [ ] Person: Euler — author, basis euler1729
- [⚠] Person: Legendre — author, basis unverified
- [ ] Person: Gauss — independent, basis gauss1812
- [⚠] Person: Weierstrass — author, basis unverified
- [ ] Claim c1 [definition]: gamma of z is the integral from zero to infinity of t to the z minus one times e to the minus t — basis euler1729
- [ ] Claim c2 [theorem]: gamma of z plus one equals z times gamma of z — basis euler1729
- [ ] Claim c3 [theorem]: gamma of n equals n minus one factorial at every positive integer — basis euler1729
- [⚠] Claim c4 [theorem]: gamma of one half equals the square root of pi — basis unverified
- [⚠] Claim c5 [theorem]: the gamma function is the unique log-convex function that extends the factorial — basis unverified
- Gap: the letter gamma and the shift are credited to Legendre on the strength of Cajori's account (Exercices de calcul intégral, 1811, p. 277); the bibliography entry (key legendre1811, added 2026-11-27) is recorded
- Gap: the Weierstrass product form is verified (Über die Theorie der analytischen Facultäten, Crelle 51, 1856), and the Bohr–Mollerup theorem is verified (Bohr and Mollerup, Lærebog i matematisk Analyse, vol. III, 1922, pp. 149–164); bibliography entries (keys weierstrass1856, bohr1922 added 2026-11-27)
- Gap: the Euler–Goldbach letters of October 1729 have been checked only through secondary accounts; the published correspondence itself has not been consulted
- Gap: the last step of the half-integer evaluation cites the Gaussian integral without deriving it
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 078 Riemann mapping theorem  (score 9)

- [ ] Date: 1851 — status disputed, basis riemann1851
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [ ] Person: Karl Weierstrass — critic, basis weierstrass1870
- [ ] Person: David Hilbert — author, basis hilbertdirichlet1904
- [ ] Person: William Fogg Osgood — author, basis osgood1900
- [ ] Person: Constantin Carathéodory — author, basis caratheodory1912
- [ ] Claim c1 [theorem]: every simply connected proper domain of the plane can be mapped one-to-one and conformally onto the unit disk — basis riemann1851
- [⚠] Claim c2 [theorem]: the map is unique once a chosen point is sent to zero with a positive derivative there — basis unverified
- [⚠] Claim c3 [theorem]: conformal maps are exactly the coordinate changes that a two-dimensional electrostatic or ideal-flow problem cannot detect — basis unverified
- [⚠] Claim c4 [theorem]: the theorem sorts all simply connected proper domains into one conformal class — basis unverified
- [⚠] Claim c5 [theorem]: in three or more dimensions conformal maps of domains are restrictions of Möbius transformations — basis unverified
- Gap: the attribution of the first complete proof needs primary sources; Osgood 1900 and Koebe 1907 are recorded (osgood1900, koebe1907) and Weierstrass's 1870 objection too (weierstrass1870; all added 2026-11-27); Carathéodory is already recorded as caratheodory1912
- Gap: the extremal argument in the insight section is a sketch; the derivative factor that forces surjectivity, one plus the modulus of c over twice the root of the modulus of c, was re-derived during this review and is correct
- Gap: the Joukowski map's role in aerofoil theory is confirmed by Zhukovsky's 1910 memoir, recorded (zhukovsky1910, added 2026-11-27)
- Gap: the bibliography's hilbert1904 entry is the 1904 integral-equation series, not the Dirichlet-principle paper; the rehabilitation rests on Mathematische Annalen 59 (1904) 161-186, recorded as hilbertdirichlet1904 (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 086 Quadratic reciprocity  (score 9)

- [ ] Date: 1785–1801 — status attested, basis legendre1785
- [  ] Secondary date: Carl Friedrich Gauss (1796) — basis gauss1801
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Adrien-Marie Legendre — author, basis legendre1785
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Claim c1 [theorem]: for distinct odd primes p and q, the Legendre symbol of p over q times the symbol of q over p equals minus one to the power p minus one times q minus one over four — basis legendre1785
- [ ] Claim c2 [theorem]: the sign is plus one unless both primes are three modulo four — basis legendre1785
- [⚠] Claim c3 [theorem]: minus one is a square exactly when p is one modulo four, and two is a square exactly when p is plus or minus one modulo eight — basis unverified
- [⚠] Claim c4 [theorem]: the Legendre symbol of a over p is congruent to a to the power p minus one over two modulo p — basis unverified
- [⚠] Claim c5 [proof-sketch]: the proof is a double count of lattice points below the diagonal, whose total is p minus one times q minus one over four — basis unverified
- Gap: Legendre's 1785 statement and Gauss's April 1796 proof are confirmed by secondary accounts; page-level details remain unchecked in references.bib
- Gap: the count of Gauss's published proofs is usually given as six and should be checked against the collected works
- Gap: Euler's statement of the law (E552, Opuscula analytica 1783, pages 64 to 84) and Euler's criterion (Theoremata circa divisores numerorum, Novi Commentarii, volume 1, 1750, pages 20 to 48) are now recorded in references.bib
- Gap: the lattice double count follows Eisenstein's 1844 proof (Journal für die reine und angewandte Mathematik, volume 28, pages 246 to 248), now recorded in references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 094 Fermat’s Last Theorem  (score 9)

- [ ] Date: 1637–1995 — status attributed, basis fermat1637
- [ ] Person: Pierre de Fermat — author, basis fermat1637
- [⚠] Person: Gerhard Frey — author, basis unverified
- [⚠] Person: Kenneth Ribet — author, basis unverified
- [ ] Person: Andrew Wiles — author, basis wiles1995
- [⚠] Person: Richard Taylor — author, basis unverified
- [ ] Claim c1 [theorem]: for every integer n greater than two there are no positive integers x, y and z with x to the n plus y to the n equal to z to the n — basis wiles1995
- [ ] Claim c2 [theorem]: it is enough to prove the case of the fourth power and the case of an odd prime exponent, because every exponent above two is divisible by four or by an odd prime — basis wiles1995
- [⚠] Claim c3 [proof-sketch]: Fermat settled the case of the fourth power by descent — basis unverified
- [ ] Claim c4 [proof-sketch]: a solution would build the Frey curve, whose modularity would force a contradiction, so the theorem follows from modularity for semistable curves — basis wiles1995
- [⚠] Claim c5 [theorem]: Faltings proved in 1983 that the number of primitive solutions is finite, which bounds the count but does not make it zero — basis unverified
- Gap: the descent for n = 4 has been checked step by step and is sound; a reviewer should still confirm the parametrisation conventions against Fermat's original account
- Gap: the nineteenth-century cases (Euler n = 3, Legendre–Dirichlet n = 5, Germain's criterion, Kummer's regular primes) still need primary sources; the 1986–1995 route is verified (Frey 1986, Ribet 1990, Wiles 1995, Taylor–Wiles 1995) with proposed bibliography keys frey1986, ribet1990, taylor1995
- Gap: Faltings's 1983 finiteness theorem is verified (Invent. Math. 73, 349–366); a bibliography entry (key faltings1983 added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 097 Gaussian elimination  (score 9)

- [ ] Date: 1st century — status disputed, basis ninechapters100
- [  ] Secondary date: Carl Friedrich Gauss (1809) — basis gauss1809
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1809
- [⚠] Person: J. H. Wilkinson — author, basis unverified
- [⚠] Claim c1 [theorem]: any matrix over a field can be reduced to row echelon form by finitely many elementary row operations — basis unverified
- [⚠] Claim c2 [theorem]: each row operation is reversible, so the solution set is unchanged at every step — basis unverified
- [⚠] Claim c3 [theorem]: the number of pivots is the rank, and every legal sequence of operations produces that same number — basis unverified
- [⚠] Claim c4 [theorem]: a column without a pivot leaves its unknown free, so the general solution carries a parameter for it — basis unverified
- [⚠] Claim c5 [theorem]: the pivots multiply to the determinant of the matrix, up to a sign for each row exchange — basis unverified
- Gap: the primary text of the fang cheng chapter remains unconsulted; the check rests on Shen, Crossley and Lun 1999 and Hart 2011
- Gap: claims c1 to c5 await recorded sources; trefethen1997 is now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 099 Rank–nullity theorem  (score 9)

- [ ] Date: 19th century — status attributed, basis boyer2011
- [⚠] Claim c1 [theorem]: the rank plus the nullity equals the dimension of the domain — basis unverified
- [⚠] Claim c2 [definition]: the rank is the dimension of the image and the nullity is the dimension of the kernel — basis unverified
- [⚠] Claim c3 [proof-sketch]: extending a basis of the kernel to a basis of the whole space proves the theorem — basis unverified
- [⚠] Claim c4 [theorem]: the solution set of a consistent system is a translate of the kernel — basis unverified
- [⚠] Claim c5 [theorem]: a system with more unknowns than equations can never have a unique solution — basis unverified
- Gap: checked in verification wave - the nineteenth-century dating is consistent with Sylvester’s law of nullity of 1884, which introduced the rank and nullity vocabulary; the matrix arithmetic in the demonstration (rank two, a kernel spanned by two vectors, a particular solution) was recomputed independently; claims c1-c5 were verified by recomputation only, with no recorded source in the bibliography yet
- Gap: a precise first attribution of the theorem as a named statement still needs checking against nineteenth- and twentieth-century sources; a Sylvester 1884 bibliography entry is proposed
- Gap: the proof sketch needs independent mathematical review before the entry advances
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 106 QR decomposition  (score 9)

- [ ] Date: 20th century — status attributed, basis givens1958
- [ ] Person: Jørgen Pedersen Gram — author, basis gram1883
- [ ] Person: Erhard Schmidt — author, basis schmidt1907
- [ ] Person: Alston Householder — author, basis householder1958
- [ ] Person: Vera Kublanovskaya — independent, basis kublanovskaya1961
- [ ] Person: John Francis — independent, basis francis1961
- [⚠] Claim c1 [theorem]: every real matrix with at least as many rows as columns and independent columns factors as Q R, with orthonormal columns in Q and upper triangular R — basis unverified
- [⚠] Claim c2 [theorem]: the diagonal entry of R is the distance from a column to the span of the earlier ones, so a vanishing diagonal reports rank deficiency — basis unverified
- [⚠] Claim c3 [theorem]: the first k columns of Q span the same subspace as the first k columns of A — basis unverified
- [⚠] Claim c4 [theorem]: the QR algorithm preserves the eigenvalues because each step is an orthogonal similarity, and the iterates converge to triangular form — basis unverified
- [⚠] Claim c5 [theorem]: least squares becomes two triangular solves, with better accuracy than forming the normal equations — basis unverified
- [⚠] Claim c6 [theorem]: the split depends on the order of the columns, while the nested subspaces it induces do not — basis unverified
- Gap: the orthogonalisation attribution rests on gram1883 and schmidt1907, both marked details-unchecked in the bibliography; the earlier Laplace and Cauchy uses remain unsourced
- Gap: Householder 1958, Kublanovskaya 1961 and Francis 1961 are verified against the literature and recorded (householder1958, kublanovskaya1961, francis1961, added 2026-11-27); the floating-point claims (backward stability, operation counts) remain unsourced
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 108 Singular value decomposition  (score 9)

- [ ] Date: 19th century — status attributed, basis beltrami1873
- [ ] Person: Eugenio Beltrami — author, basis beltrami1873
- [⚠] Person: Camille Jordan — author, basis unverified
- [⚠] Claim c1 [theorem]: every matrix factors as U Sigma V star, with orthogonal or unitary factors and a diagonal matrix of non-negative singular values — basis unverified
- [⚠] Claim c2 [definition]: a singular value is the amount by which the map stretches one specially chosen perpendicular direction — basis unverified
- [⚠] Claim c3 [theorem]: the number of nonzero singular values is the rank of the matrix — basis unverified
- [⚠] Claim c4 [proof-sketch]: the decomposition follows from the spectral theorem applied to A star A, whose eigenvalues are the squared singular values — basis unverified
- [⚠] Claim c5 [theorem]: keeping the k largest singular values gives the best rank-k approximation in the spectral and Frobenius norms — basis unverified
- Gap: beltrami1873 in the bibliography lacks its page range 98 to 106
- Gap: claims c1 to c5 await recorded sources; hornjohnson2013, golub2013, eckart1936 and mirsky1960 are now recorded in the bibliography
- Gap: the spoken descriptions need review by a screen-reader user

## 124 Galois theory  (score 9)

- [ ] Date: 1831–1846 — status attributed, basis galois1846
  - Note: 1831 is the year the memoir was written; the basis is the 1846 publication
- [ ] Person: Galois — author, basis galois1846
- [ ] Person: Liouville — editor, basis galois1846
- [ ] Person: Abel — independent, basis abel1824
- [⚠] Person: Artin — author, basis unverified
- [⚠] Person: Noether — author, basis unverified
- [⚠] Claim c1 [definition]: The Galois group of an extension is the group of automorphisms of the larger field that fix every element of the base field — basis unverified
- [⚠] Claim c2 [theorem]: For a finite Galois extension, intermediate fields correspond one to one with subgroups of the Galois group, reversing inclusions, and the degree of an intermediate extension equals the order of the corresponding subgroup — basis unverified
- [ ] Claim c3 [theorem]: A polynomial is solvable by radicals exactly when its Galois group is solvable — basis galois1846
- [⚠] Claim c4 [theorem]: The order of the Galois group is at most the degree of the extension, with equality exactly for Galois extensions — basis unverified
- [ ] Claim c5 [theorem]: A regular polygon is constructible with compass and straightedge exactly when the count of integers coprime to its number of sides is a power of two — basis wantzel1837
- Gap: the claim that x to the fifth minus x minus one has Galois group the symmetric group is standard but unproved here
- Gap: the Artin and Noether attribution lacks bibliography entries; recorded as noether1918galois (Mathematische Annalen 78, 221 to 229) and artin1942 (added 2026-11-27)
- Gap: the abstract formulation is now dated to Noether's 1918 paper (Gleichungen mit vorgeschriebener Gruppe; 1917 in some catalogues) and to Artin's treatment of the 1920s; the body was corrected on 2026-11-27
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 155 Brownian motion  (score 9)

- [ ] Date: 1820s — status attested, basis brown1828
- [⚠] Secondary date: Louis Bachelier (1900) — basis unverified
- [  ] Secondary date: Albert Einstein (1905) — basis einstein1905
- [ ] Person: Robert Brown — author, basis brown1828
- [⚠] Person: Louis Bachelier — independent, basis unverified
- [ ] Person: Albert Einstein — independent, basis einstein1905
- [⚠] Person: Norbert Wiener — author, basis unverified
- [ ] Person: Kiyosi Itô — author, basis ito1944
- [ ] Claim c1 [definition]: increments over disjoint intervals are independent, an increment is normally distributed with variance equal to the length of the interval, and the paths are continuous — basis doob1953
- [ ] Claim c2 [theorem]: the paths are continuous and have infinite length in every interval, so they are nowhere differentiable — basis doob1953
- [ ] Claim c3 [theorem]: the sum of squared increments over a partition converges to the length of the interval, which is the quadratic variation — basis doob1953
- [⚠] Claim c4 [empirical]: two thousand simulated paths gave a mean quadratic variation of zero point nine nine nine and a standard deviation of zero point zero four four seven — basis unverified
- [⚠] Claim c5 [theorem]: summing against increments in the Itô and midpoint conventions gives different answers, and the difference is half the quadratic variation — basis unverified
- Gap: the claim that Brownian paths have infinite variation is asserted from the divergence of the expected variation, not proved path by path
- Gap: Bachelier 1900, Wiener 1923 and Itô 1944 are verified against the literature (added 2026-11-27) (bachelier1900, wiener1923, ito1944) (added 2026-11-27); Brown and Einstein already rest on brown1828 and einstein1905
- Gap: the simulation numbers in the demonstration were reproduced during the 2026-11-27 review and agree with the claimed values to the stated precision
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 176 P versus NP  (score 9)

- [ ] Date: 1956–1972 — status attributed, basis godel1956
- [⚠] Secondary date: Leonid Levin (1971) — basis unverified
- [ ] Person: Kurt Gödel — author, basis godel1956
- [ ] Person: Stephen Cook — author, basis cook1971
- [⚠] Person: Leonid Levin — independent, basis unverified
- [⚠] Person: Richard Karp — independent, basis unverified
- [ ] Claim c1 [conjecture]: it is not known whether every problem whose yes answer can be checked in polynomial time can also be solved in polynomial time — basis cook1971
- [ ] Claim c2 [theorem]: satisfiability of Boolean formulas is NP-complete, so one problem carries all of the class — basis cook1971
- [ ] Claim c3 [theorem]: a deterministic machine is a special case of a nondeterministic one, so the class of problems solvable in polynomial time is contained in the class with polynomial certificates — basis cook1971
- [ ] Claim c4 [theorem]: a decision procedure for satisfiability also finds a satisfying assignment by fixing variables one at a time, so search is no harder than decision up to a factor of n — basis cook1971
- [⚠] Claim c5 [theorem]: relativising arguments cannot separate the classes, since there are oracles making them equal and oracles making them differ — basis unverified
- [⚠] Claim c6 [theorem]: natural proofs rule out a broad family of circuit lower bounds unless certain cryptographic assumptions fail — basis unverified
- Gap: the 1956 Gödel letter, its exact wording and its relation to the later formulation need primary-source checking
- Gap: the statements of the relativisation and natural-proof barriers are summaries and need a complexity-theory review
- Gap: the Levin 1973, Karp 1972, Baker-Gill-Solovay 1975 and Razborov-Rudich 1997 references are recorded in research/references.bib (added 2026-11-27); claims c5 and c6 and the Levin and Karp attributions stay basis-unverified until the bibliography accepts them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 184 Wave equation  (score 9)

- [ ] Date: 1747 — status attributed, basis dalembert1747
- [ ] Person: Jean le Rond d’Alembert — author, basis dalembert1747
- [⚠] Person: Leonhard Euler — critic, basis unverified
- [⚠] Person: Daniel Bernoulli — critic, basis unverified
- [ ] Claim c1 [definition]: the second rate of change of displacement in time equals the wave speed squared times the Laplacian of displacement — basis dalembert1747
- [ ] Claim c2 [theorem]: in one dimension every solution is a sum of one profile travelling right and one travelling left, each preserving its shape — basis dalembert1747
- [⚠] Claim c3 [theorem]: the equation factors into two first-order pieces, one for each direction of travel — basis unverified
- [⚠] Claim c4 [theorem]: a disturbance travels at the fixed speed of the medium and never faster, so a point stays still until the front arrives — basis unverified
- [⚠] Claim c5 [theorem]: the equation needs two pieces of initial data and is unchanged under reversal of time — basis unverified
- Gap: the Euler and Daniel Bernoulli roles in the priority dispute are verified against published accounts but have no entries in research/references.bib (keys euler1748, dbernoulli1753 proposed)
- Gap: the small-amplitude derivation from tension and linear density is asserted, not carried out
- Gap: the factorisation, propagation-speed and initial-data claims c3, c4 and c5 have no bibliography entry (key evans2010 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 200 Euler–Lagrange equation  (score 9)

- [ ] Date: 1744 — status attested, basis euler1744b
- [⚠] Secondary date: Joseph-Louis Lagrange (1755) — basis unverified
- [ ] Person: Leonhard Euler — author, basis euler1744b
- [⚠] Person: Joseph-Louis Lagrange — author, basis unverified
- [ ] Claim c1 [theorem]: the total time derivative of the partial derivative of L with respect to velocity equals the partial derivative of L with respect to position — basis euler1744b
- [⚠] Claim c2 [theorem]: the equation is Newton's second law with the bookkeeping done in whatever coordinates fit the problem — basis unverified
- [⚠] Claim c3 [theorem]: constraint forces never appear when the coordinates already respect the constraint — basis unverified
- [⚠] Claim c4 [theorem]: the equation is second order, so mechanics needs two initial conditions per coordinate — basis unverified
- [⚠] Claim c5 [model]: applied to a Lagrangian density, the same condition produces the Klein-Gordon equation, Maxwell's equations and the equations of the Standard Model — basis unverified
- [⚠] Claim c6 [theorem]: the geodesic equation of general relativity is the Euler-Lagrange equation of a metric — basis unverified
- Gap: the division of credit checks against the record (Euler 1744; Lagrange's letter to Euler of 12 August 1755, published 1762; Mécanique analytique 1788), but the Lagrange sources have no entries in research/references.bib yet (keys lagrange1762 and lagrange1788 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 211 Time dilation and length contraction  (score 9)

- [ ] Date: 1905 — status attested, basis einstein1905c
- [⚠] Secondary date: George FitzGerald (1889) — basis unverified
- [  ] Secondary date: Hendrik Lorentz (1892) — basis lorentz1892
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [ ] Person: Hendrik Lorentz — author, basis lorentz1892
- [⚠] Person: George FitzGerald — independent, basis unverified
- [ ] Claim c1 [theorem]: the coordinate time between two events on a moving clock is the Lorentz factor times the proper time the clock reads — basis einstein1905c
- [ ] Claim c2 [theorem]: the measured length of a moving rod is its rest length divided by the Lorentz factor — basis einstein1905c
- [ ] Claim c3 [proof-sketch]: both relations follow from the invariance of the interval, with the clock at rest in its own frame and the two ends of the rod marked at one instant — basis einstein1905c
- [⚠] Claim c4 [empirical]: fast muons in cosmic rays reach the ground because their laboratory lifetime is about ten times their rest lifetime — basis unverified
- [⚠] Claim c5 [empirical]: airborne caesium clocks in 1971 found differences of the predicted size once kinematic and gravitational contributions were both included — basis unverified
- Gap: the light-clock argument assumes a particular clock design and needs a remark on why the result is independent of the mechanism
- Gap: the historical claims about FitzGerald, Ives and Stilwell, and the airborne-clock experiments still need source records; the Lorentz 1892 attribution is now recorded against lorentz1892
- Gap: the treatment of acceleration is confined to the statement that the travelling clock reads less, without integrating proper time
- Gap: the FitzGerald 1889, Ives-Stilwell 1938, Frisch-Smith 1963 and Hafele-Keating 1972 references are recorded in research/references.bib (added 2026-11-27); claims c4 and c5 stay basis-unverified until they are added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 231 Canonical commutation relation  (score 9)

- [ ] Date: 1925–1930 — status attributed, basis heisenberg1925
- [  ] Secondary date: Paul Dirac (1925) — basis dirac1925
- [ ] Person: Werner Heisenberg — author, basis heisenberg1925
- [ ] Person: Max Born — author, basis born1925
- [ ] Person: Pascual Jordan — author, basis born1925
- [ ] Person: Paul Dirac — independent, basis dirac1925
- [ ] Claim c1 [definition]: the commutator of position with its conjugate momentum equals i h bar times the identity operator — basis born1925
- [⚠] Claim c2 [theorem]: in the position representation the commutator applied to a smooth test function returns i h bar times the function, because the two derivative terms cancel — basis unverified
- [⚠] Claim c3 [theorem]: no finite matrices satisfy the relation: the trace of a commutator vanishes, while the trace of i h bar times the identity does not — basis unverified
- [⚠] Claim c4 [theorem]: the uncertainty relation follows from the algebra by Cauchy-Schwarz, with the anticommutator giving a real expectation and the commutator an imaginary one — basis unverified
- [⚠] Claim c5 [theorem]: the Stone-von Neumann theorem shows that an irreducible representation of the relation for finitely many degrees of freedom is unique up to unitary equivalence — basis unverified
- Gap: the Born–Jordan paper (Z. Phys. 34, 858–888, 1925) is verified to contain the commutation relation pq minus qp equals h over two pi i, and Dirac’s 1925 paper (Proc. R. Soc. A 109, 642–653) to identify the commutator with the Poisson bracket up to ih over two pi; both checked through secondary studies of the papers
- Gap: the derivation is checked only in the position representation, and the domain questions for unbounded operators need a functional-analysis review
- Gap: the Stone–von Neumann theorem (Stone 1930, PNAS 16, 172–175; von Neumann 1931, Math. Ann. 104, 570–578) is verified against secondary accounts; the bibliography entries are now recorded (stone1930, vonneumann1931); the claim basis stays unverified pending a page-level check
- Gap: every demonstration number (the h bar over two bound, the electron and bead velocity spreads, the six-times-ten-to-the-eight-year figure) was recomputed and matches
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 232 Pauli exclusion principle  (score 9)

- [ ] Date: 1924–1940 — status attributed, basis stoner1924
- [ ] Person: Wolfgang Pauli — author, basis pauli1925
- [ ] Person: Edmund Stoner — author, basis stoner1924
- [ ] Person: Werner Heisenberg — author, basis heisenberg1926
- [ ] Person: Paul Dirac — author, basis dirac1926
- [⚠] Claim c1 [definition]: the wavefunction of a system of identical fermions changes sign under every transposition of two labels — basis unverified
- [⚠] Claim c2 [theorem]: if two particles occupy the same one-particle state the antisymmetrised wavefunction vanishes everywhere, so no such state exists — basis unverified
- [ ] Claim c3 [theorem]: a subshell of orbital quantum number l holds 2(2l+1) electrons and a shell of principal quantum number n holds at most 2n squared — basis pauli1925
- [⚠] Claim c4 [model]: the free electron gas gives copper a Fermi energy of 7.05 electronvolts, about 82000 kelvin, so the electron gas is degenerate at room temperature — basis unverified
- [⚠] Claim c5 [model]: degeneracy pressure supports a white dwarf against gravity, and the corresponding pressure of neutrons supports a neutron star — basis unverified
- Gap: the reproduction of the periodic table ignores the Madelung ordering rule, which needs its own treatment
- Gap: the stability-of-matter and white-dwarf claims need a mathematical-physics and astrophysics review
- Gap: claim c3 now carries basis pauli1925; the antisymmetry claims c1–c2 rest on Heisenberg’s and Dirac’s 1926 papers and Slater’s 1929 determinant paper, recorded as heisenberg1926, dirac1926 and slater1929 (added 2026-11-27)
- Gap: the copper Fermi energy of claim c4 is standard tabulated data (Ashcroft and Mermin, Solid State Physics, Table 2.1, gives 7.00 eV); recorded as ashcroft1976, and the white-dwarf claim c5 as fowler1926 (Monthly Notices of the Royal Astronomical Society 87, 114–122)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 234 Dirac equation  (score 9)

- [ ] Date: 1928–1932 — status attributed, basis dirac1928a
- [ ] Person: Paul Dirac — author, basis dirac1928a
- [ ] Claim c1 [definition]: the equation is a first-order wave equation for a four-component spinor, built from four gamma matrices that anticommute according to the Minkowski metric — basis dirac1928a
- [⚠] Claim c2 [theorem]: squaring the Dirac operator gives the Klein-Gordon equation, so every component of the spinor satisfies the relativistic wave equation — basis unverified
- [⚠] Claim c3 [theorem]: the gamma matrices are forced by the requirement that the square of the operator be the wave operator, and their dimension fixes the number of components of the field — basis unverified
- [⚠] Claim c4 [theorem]: in the non-relativistic limit the equation reduces to the Pauli equation for a two-component spinor with a gyromagnetic ratio of two — basis unverified
- [ ] Claim c5 [empirical]: the measured gyromagnetic ratio of the electron is 2.00231930436; the anomalous magnetic moment, half the difference from two, is 0.00116 — basis codata2022
- Gap: Dirac’s two 1928 papers, the 1930 sea paper (Proc. R. Soc. A 126, 360–365), the 1931 anti-electron paper and Anderson’s 1933 positron paper were checked against publisher records and secondary accounts; a bibliography entry for the 1930 sea paper is proposed
- Gap: the electron g-factor 2.00231930436 and the anomaly (g−2)/2 = 0.00116 are the CODATA 2022 values (codata2022); the body’s sentence mislabelled the anomaly as the difference; it now distinguishes g minus 2 equals 0.00232 from the anomaly (g minus 2) over 2 equals 0.00116 (fixed on 2026-11-27)
- Gap: the plane-wave numbers (1.123 MeV, 0.612 MeV, 0.890c) and the squaring of the Dirac operator were recomputed and match
- Gap: the natural-units convention and metric signature are stated in prose, because the expression itself does not encode them
- Gap: the derivation of g equals two from the nonrelativistic limit is summarised rather than carried out
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 242 First law of thermodynamics  (score 9)

- [ ] Date: 1842–1847 — status attributed, basis mayer1842
- [ ] Person: Julius Robert Mayer — author, basis mayer1842
- [ ] Person: James Prescott Joule — author, basis joule1850
- [ ] Person: Hermann von Helmholtz — author, basis helmholtz1847
- [ ] Person: Sadi Carnot — independent, basis carnot1824
- [⚠] Claim c1 [empirical]: the change in internal energy equals the heat added to the system minus the work done by the system — basis unverified
- [⚠] Claim c2 [theorem]: heat and work depend on the route between two states while the change in internal energy does not — basis unverified
- [⚠] Claim c3 [theorem]: around any closed cycle the total heat added equals the total work done, which excludes the first kind of perpetual motion — basis unverified
- [⚠] Claim c4 [definition]: at constant pressure the heat exchanged equals the change in enthalpy, defined as internal energy plus pressure times volume — basis unverified
- Gap: Mayer 1842, Joule’s mechanical-equivalent measurements (the Phil. Trans. 1850 paper), Helmholtz 1847 and Carnot 1824 were checked against the bibliography records and standard accounts; Joule’s basis now points at joule1850 and Carnot’s at carnot1824
- Gap: every number in the four-step cycle (1729 J, −1247 J, −1153 J, 576 J, efficiency 0.194, Carnot cap 1/3, the enclosed-area check) was recomputed and matches
- Gap: the priority disputes among Mayer, Joule and Helmholtz rest on standard secondary accounts and lack primary-source checking
- Gap: the sign convention used here is the physics convention and differs from most chemistry texts; a reviewer should confirm the entry states this clearly enough
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 244 Boltzmann entropy  (score 9)

- [ ] Date: 1877 — status attested, basis boltzmann1877
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1877
- [ ] Person: Max Planck — author, basis planck1900
- [⚠] Person: Linus Pauling — author, basis unverified
- [ ] Claim c1 [definition]: the entropy of a macrostate equals Boltzmann's constant times the logarithm of the number of microstates compatible with it — basis planck1900
- [⚠] Claim c2 [theorem]: independent systems multiply their numbers of microstates while entropy has to add, so the only continuous measure is a logarithm — basis unverified
- [⚠] Claim c3 [theorem]: at fixed volume and particle number one over temperature equals the derivative of entropy with respect to energy, which yields the Boltzmann factor — basis unverified
- [⚠] Claim c4 [theorem]: one mole of independent two-state units at equal occupation has entropy equal to the gas constant times the logarithm of two, 5.763 joules per kelvin per mole — basis unverified
- [⚠] Claim c5 [empirical]: Pauling's count for ice gives R times the logarithm of three halves, 3.37 joules per kelvin per mole, against a measured residual entropy near 3.4 — basis unverified
- Gap: Boltzmann’s 1877 paper and Planck’s 1900/1901 works (which introduced S equals k log W with the constant k) were checked against the bibliography records and secondary accounts; the tombstone inscription S equals k dot log W on Boltzmann’s grave in the Vienna Zentralfriedhof is confirmed by photo documentation
- Gap: every figure in the demonstration (30 k_B ln 2, ln of 100 choose 50, the Stirling check, R ln 2 equals 5.763, R ln three halves equals 3.37) was recomputed and matches, the body’s Stirling-correction figure for one mole was corrected on 2026-11-27 from about 34.5 to the correct value of about 27.6
- Gap: Pauling’s 1935 paper (J. Am. Chem. Soc. 57, 2680–2684) and the Giauque–Stout measurement (0.82 cal per mole per kelvin, J. Am. Chem. Soc. 58, 1144, 1936) are verified against secondary accounts; the bibliography entries are now recorded (pauling1935, giauquestout1936); the claim bases stay unverified pending page-level checks
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 248 Fluctuation–dissipation theorem  (score 9)

- [ ] Date: 1905–1957 — status attributed, basis einstein1905b
  - Note: the range runs from Einstein’s zero-frequency relation (1905) to Kubo’s linear-response formula (J. Phys. Soc. Jpn. 12, 570-586, 1957); a dedicated bibliography key for the Kubo paper is proposed
- [  ] Secondary date: Harry Nyquist (1928) — basis nyquist1928noise
- [ ] Person: Albert Einstein — author, basis einstein1905b
- [⚠] Person: Harry Nyquist — author, basis unverified
- [⚠] Person: John B. Johnson — author, basis unverified
- [ ] Person: Herbert Callen — author, basis callen1951
- [ ] Person: Theodore Welton — author, basis callen1951
- [⚠] Person: Ryogo Kubo — author, basis unverified
- [⚠] Claim c1 [theorem]: the susceptibility equals beta times the variance of the fluctuating quantity — basis unverified
- [ ] Claim c2 [theorem]: the power spectral density of the fluctuations at angular frequency omega equals two k T over omega times the imaginary part of the susceptibility — basis callen1951
- [ ] Claim c3 [theorem]: a resistor of resistance R produces a mean square voltage of four k T R times the bandwidth — basis nyquist1928noise
- [⚠] Claim c4 [theorem]: a bead in a harmonic trap of stiffness k has variance k T over k, which is two nanometres for a trap of one piconewton per nanometre at room temperature — basis unverified
- Gap: checked 2026-11-27; the 1905-1957 chronology and the Einstein, Nyquist, Johnson, Callen-Welton and Kubo attributions were verified against the published papers and named secondary accounts; dedicated bibliography keys for the Nyquist noise paper, Johnson's measurement and Kubo's paper are now recorded (nyquist1928noise, johnson1928, kubo1957)
- Gap: checked 2026-11-27; every arithmetic figure in the demonstration was recomputed; the trap-stiffness unit conversion and the Stokes-Einstein bead size need a body fix, and expression.latex uses Re chi where the theorem and the body use Im chi, which the author or editor must reconcile
- Gap: the quantum form of the theorem is mentioned only in passing and needs review by a statistical physicist
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 004 Euclidean algorithm  (score 8)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [⚠] Person: Bézout — author, basis unverified
- [ ] Person: Lamé — author, basis lame1844
- [ ] Claim c1 [theorem]: the greatest common divisor of two integers equals the greatest common divisor of the second and the remainder of the first divided by the second — basis euclid1908
- [ ] Claim c2 [theorem]: each step transports the problem without altering it, because the two pairs have exactly the same common divisors — basis euclid1908
- [ ] Claim c3 [theorem]: termination follows because each remainder is a smaller non-negative integer, and a descending sequence of non-negative integers cannot be infinite — basis euclid1908
- [⚠] Claim c4 [theorem]: the last nonzero remainder is the greatest common divisor, and running the divisions backwards gives it as a combination of the two integers — basis unverified
- [⚠] Claim c5 [theorem]: if the greatest common divisor is one, the coefficients give the inverse of the first number modulo the second — basis unverified
- [⚠] Claim c6 [theorem]: the quotients along the way are the partial quotients of the continued fraction, so one run of divisions yields the best rational approximations — basis unverified
- Gap: the linear combination a x plus b y equals g is usually attributed to Bézout; his 1779 Théorie générale des équations algébriques is verified and recorded (bezout1779), but earlier appearances such as Bachet’s of 1624 are unchecked
- Gap: the claim that Book X uses a division form of the procedure needs checking against a specific edition of the Elements
- Gap: a standard number-theory text (Hardy and Wright, recorded as hardywright2008) covers the linear combination, the modular inverse and the continued-fraction consequences
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 005 Fundamental theorem of arithmetic  (score 8)

- [ ] Date: 1801 — status attested, basis gauss1801
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Person: Gauss — author, basis gauss1801
- [⚠] Person: Kummer — author, basis unverified
- [ ] Person: Dedekind — author, basis dedekind1871
- [ ] Claim c1 [theorem]: every integer greater than one is a product of powers of distinct primes, and the primes and exponents are determined by the number — basis gauss1801
- [ ] Claim c2 [theorem]: uniqueness follows from the lemma that a prime dividing a product divides one of the factors — basis euclid300bce
- [⚠] Claim c3 [theorem]: six has two decompositions into irreducibles in the numbers a plus b root minus five, so factorisation there is not unique — basis unverified
- [⚠] Claim c4 [theorem]: the greatest common divisor is the coordinate-wise minimum of the exponents and the least common multiple the maximum — basis unverified
- [⚠] Claim c5 [theorem]: RSA depends on a modulus with exactly two prime factors, and its security rests on the asymmetry between multiplying them and recovering them — basis unverified
- Gap: the uniqueness statement’s location in the Disquisitiones (article 16) is standard but has not been checked against the text itself
- Gap: Kummer’s 1847 memoir (Journal für die reine und angewandte Mathematik 35, 327–367) is verified and recorded (kummer1847); the Dedekind ideals passage is supported by dedekind1871
- Gap: the counterexample ring is verified by direct computation; a citable presentation of it (dedekind1871, Dedekind’s later supplement) is now in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 006 Euclid’s proof of infinitely many primes  (score 8)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Claim c1 [theorem]: for any finite list of distinct primes, the product of the list plus one has a prime factor that is not on the list — basis euclid1908
- [ ] Claim c2 [theorem]: prime numbers are more than any assigned multitude, so no finite set contains every prime — basis euclid1908
- [⚠] Claim c3 [empirical]: the first five Euclid numbers are prime and the sixth is composite, so the construction yields a prime factor rather than a prime — basis unverified
- [⚠] Claim c4 [theorem]: the new prime is no larger than the product plus one, which is an honest bound that grows far faster than the truth — basis unverified
- [⚠] Claim c5 [analogy]: the shape of the argument, building from a list an object the list omits, reappears in the diagonal argument of Cantor and in the computable functions of Turing — basis unverified
- Gap: Book IX, Proposition 20 was checked against Heath's translation (euclid1908): the proposition reads 'Prime numbers are more than any assigned multitude of prime numbers', takes the least number measured by the assigned primes, adds a unit, and separates the prime and composite cases, so the entry's least-common-multiple wording is confirmed
- Gap: the worked numbers were recomputed; 2 times 3 times 5 times 7 times 11 times 13 equals 30030, 30031 equals 59 times 509, and 3, 7, 31, 211, 2311 are prime while 30031 is composite
- Gap: the comparison with Cantor's diagonal argument and Turing's computable functions remains an editorial judgement and needs mathematical review
- Gap: the bound q at most N and the n log n scale of the prime number theorem rest on standard results (hadamard1896); Bertrand's postulate is cited from the recorded bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 007 Irrationality of √2  (score 8)

- [ ] Date: 5th century BCE — status attributed, basis heath1921
- [⚠] Person: Hippasus — author, basis unverified
- [ ] Person: Theodorus — author, basis heath1921
- [ ] Person: Eudoxus — author, basis euclid1908
- [ ] Person: Dedekind — author, basis dedekind1872
- [ ] Claim c1 [theorem]: the square root of two is not a rational number, because no fraction of two integers has square exactly two — basis heath1921
- [ ] Claim c2 [theorem]: a square is even only when its root is even, so the assumption of lowest terms is contradicted — basis heath1921
- [⚠] Claim c3 [theorem]: counting how often two divides each side of the equation gives an even count on the left and an odd count on the right — basis unverified
- [ ] Claim c4 [theorem]: the square root of every natural number that is not a perfect square is irrational — basis euclid1908
- [⚠] Claim c5 [theorem]: neither terminating nor recurring decimals can represent the square root of two, since either behaviour would exhibit a fraction — basis unverified
- [⚠] Claim c6 [empirical]: fractions can come closer at every accuracy, but every fraction is either slightly too short or slightly too long — basis unverified
- Gap: the Hippasus story is recorded only in late sources and is presented here as legend, not evidence
- Gap: the claim that Book V of the Elements answers the problem of incommensurables now rests on Heath’s translation (euclid1908) as the recorded basis; the commentary itself has not been read page by page
- Gap: the bib lacks a key for Knorr’s 1975 study of the pre-Euclidean theory of incommensurables, so the Hippasus attribution stays unverified
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 028 Pólya enumeration theorem  (score 8)

- [ ] Date: 1937 — status attested, basis polya1937
- [  ] Secondary date: J. Howard Redfield (1927) — basis redfield1927
- [ ] Person: Pólya — author, basis polya1937
- [ ] Person: J. Howard Redfield — independent, basis redfield1927
- [⚠] Claim c1 [theorem]: the number of orbits of colourings with a given weight profile depends on the action only through its cycle types — basis unverified
- [⚠] Claim c2 [definition]: the cycle index averages the cycle monomials over the elements of the group — basis unverified
- [⚠] Claim c3 [theorem]: substituting a generating function for each cycle variable turns the cycle index into a polynomial whose coefficients count patterns — basis unverified
- [⚠] Claim c4 [empirical]: benzene with two chlorine atoms has three isomers — basis unverified
- Gap: verified 2026-11-27; Pólya 1937 (Acta Math. 68, 145-254) and Redfield 1927 (Amer. J. Math. 49(3), 433-455); the cycle index, the substituted polynomial and the dichlorobenzene count were recomputed, and the graph counts 1, 2, 4, 11, 34 were confirmed by exhaustive enumeration
- Gap: the claim that the cycle-index polynomial appeared earlier in nineteenth-century work on permutation groups remains uncited
- Gap: the induced action on pairs of vertices that counts graphs is described but not carried out in the body
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 029 Hall’s marriage theorem  (score 8)

- [ ] Date: 1935 — status attested, basis hall1935
- [ ] Person: Philip Hall — author, basis hall1935
- [ ] Person: Frobenius — independent, basis frobenius1917
- [ ] Person: König — independent, basis konig1916
- [ ] Claim c1 [theorem]: a matching covering one side of a finite bipartite graph exists exactly when every set of vertices on that side has at least as many neighbours as members — basis hall1935
- [⚠] Claim c2 [theorem]: the largest matching leaves unmatched exactly as many vertices as the largest shortfall of a set below its neighbourhood — basis unverified
- [⚠] Claim c3 [theorem]: an alternating path can exchange matched and unmatched edges and enlarge a matching — basis unverified
- [⚠] Claim c4 [theorem]: a regular bipartite graph always has a perfect matching — basis unverified
- Gap: the priority relations between Hall, Frobenius and König are checked against the three recorded works (hall1935; keys frobenius1917 and konig1916 are recorded (added 2026-11-27)); a scholarly judgement of priority still needs a historian of combinatorics
- Gap: the alternating-path argument was reviewed step by step and found sound; the entry still sketches rather than proves it in full
- Gap: the marriage vocabulary is documented at least from Halmos and Vaughan 1950 (key halmosvaughan1950, added 2026-11-27); when the nickname entered general use cannot be dated from that source alone
- Gap: the deficiency version, the augmenting-path theorem and the regular-bipartite corollary were verified by computation; a monograph basis (key lovaszplummer1986, added 2026-11-27) would complete the sourcing
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 030 Ramsey’s theorem  (score 8)

- [ ] Date: 1930 — status attested, basis ramsey1930
- [  ] Secondary date: Erdős and Szekeres (1935) — basis erdos1935
- [ ] Person: Frank Ramsey — author, basis ramsey1930
- [ ] Person: Erdős — independent, basis erdos1935
- [ ] Person: Szekeres — independent, basis erdos1935
- [⚠] Claim c1 [theorem]: for every pair of pattern sizes there is a least number of vertices that forces one pattern or the other in any two-colouring — basis unverified
- [⚠] Claim c2 [theorem]: six vertices force three mutual acquaintances or three mutual strangers, and five vertices do not — basis unverified
- [⚠] Claim c3 [proof-sketch]: one vertex and a pigeonhole argument give a recurrence bounding each Ramsey number by the two smaller ones — basis unverified
- [⚠] Claim c4 [empirical]: the exact value for five and five is unknown, with published bounds leaving it between forty-three and forty-eight — basis unverified
- Gap: verified 2026-11-27; Ramsey 1930 (Proc. LMS (2) 30, 264-286), Erdős and Szekeres 1935 (Compositio 2, 463-470) and Paris-Harrington 1977 (Handbook of Mathematical Logic, 1133-1142); R(3,3) equal six was confirmed by exhausting all 32,768 colourings of K six
- Gap: the body quoted R(5,5) between 43 and 48; the published upper bound has been 46 since Angeltveit and McKay 2023, and the body now says 43 to 46 (fixed on 2026-11-27)
- Gap: the Paris-Harrington statement is summarised and needs review by a logician
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 037 Heron’s formula  (score 8)

- [ ] Date: 1st century — status attributed, basis heron1903
- [  ] Secondary date: Brahmagupta (600) — basis brahmagupta628
- [ ] Person: Heron of Alexandria — author, basis heron1903
- [ ] Person: Brahmagupta — independent, basis brahmagupta628
- [⚠] Claim c1 [theorem]: the area of a triangle equals the square root of the semiperimeter times the three amounts by which the semiperimeter exceeds each side — basis unverified
- [⚠] Claim c2 [theorem]: the product under the root is negative exactly when the three lengths form no triangle — basis unverified
- [⚠] Claim c3 [theorem]: sixteen times the area squared factorises into the four semiperimeter factors — basis unverified
- [⚠] Claim c4 [theorem]: for a fixed perimeter the equilateral triangle encloses the largest area — basis unverified
- [⚠] Claim c5 [theorem]: four sides do not determine a quadrilateral, so no function of four sides gives its area, except in the cyclic case — basis unverified
- Gap: verified 2026-11-27; the Metrica manuscript was identified in Constantinople in 1896 by Richard Schöne (edition 1903) and Brahmagupta's cyclic form is in the Brahmasphutasiddhanta (c. 628); the 16 A squared identity, the 13-14-15 demonstration and the degenerate case were all recomputed
- Gap: whether Heron discovered the formula or recorded an older result remains unsettled, as the body says
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 039 Circumference of a circle  (score 8)

- [ ] Date: 3rd century BCE — status attributed, basis archimedes1897
- [ ] Person: Archimedes — author, basis archimedes1897
- [ ] Person: William Jones — author, basis jones1706
- [ ] Person: Leonhard Euler — populariser, basis euler1748
- [ ] Person: Johann Heinrich Lambert — author, basis lambert1761
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [ ] Claim c1 [theorem]: the ratio of a circle's circumference to its diameter is the same for every circle in the plane — basis euclid1908
- [⚠] Claim c2 [definition]: an arc of radius r subtending an angle at the centre has length r times that angle in radians, so a full turn is two pi radians — basis unverified
- [ ] Claim c3 [theorem]: the ratio survives rescaling because similarity multiplies every length by the same factor — basis euclid1908
- [⚠] Claim c4 [theorem]: on a sphere of radius R the circumference of a circle of geodesic radius r is two pi R sine of r over R, and in the hyperbolic plane it is two pi sinh r — basis unverified
- [⚠] Claim c5 [theorem]: in the hyperbolic plane the ratio starts above pi and climbs without limit as the radius grows — basis unverified
- [⚠] Claim c6 [theorem]: the circumference is the derivative of the area with respect to the radius — basis unverified
- Gap: the hyperbolic and spherical circumference formulas were recomputed in the claim-check pass; a citable differential-geometry source (docarmo1976) (added to the bibliography 2026-11-27)
- Gap: the Wallis-style link between scale invariance and the fifth postulate rests on standard accounts; a dedicated foundations source is still wanted
- Gap: Lambert’s 1761 memoir and Jones’s 1706 Synopsis have been verified against published sources, but the bibliography keys (lambert1761, jones1706) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 042 Spherical law of cosines  (score 8)

- [ ] Date: 15th century — status attributed, basis vanbrummelen2009
- [ ] Person: Menelaus — author, basis menelaus1758
- [ ] Claim c1 [theorem]: the cosine of one side equals the product of the cosines of the other two plus the product of their sines times the cosine of the included angle — basis vanbrummelen2009
- [ ] Claim c2 [theorem]: when the included angle is right the last term vanishes and the relation becomes a spherical Pythagoras — basis vanbrummelen2009
- [⚠] Claim c3 [theorem]: for small sides the formula collapses to the planar law of cosines — basis unverified
- [⚠] Claim c4 [theorem]: the formula is the dot product of two unit vectors placed at the vertex opposite the third side — basis unverified
- [⚠] Claim c5 [theorem]: a spherical triangle can have three right angles, and its excess over two right angles equals its area on the unit sphere — basis unverified
- [ ] Claim c6 [model]: great-circle distance is this formula applied to two latitudes and a difference of longitudes — basis vanbrummelen2013
- Gap: the attribution of the first statement of the spherical law of cosines is contested and needs primary sources
- Gap: the haversine rearrangement is verified against Van Brummelen's Heavenly Mathematics (key vanbrummelen2013, added 2026-11-27); a period navigation manual would complete the sourcing
- Gap: the numerical examples were recomputed independently and agree with the entry
- Gap: the formula and the spherical Pythagoras case rest on vanbrummelen2009; the flat-limit expansion, the dot-product derivation and the excess formula were verified by computation
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 056 Integration by parts  (score 8)

- [ ] Date: 1684 — status attested, basis leibniz1684
- [ ] Person: Leibniz — author, basis leibniz1684
- [ ] Person: Abel — independent, basis abel1826
- [⚠] Person: Euler — author, basis unverified
- [ ] Person: Maclaurin — author, basis maclaurin1742
- [ ] Claim c1 [theorem]: the integral of u against the change in v equals the product at the endpoints minus the integral of v against the change in u — basis leibniz1684
- [⚠] Claim c2 [proof-sketch]: integrating the product rule and applying the fundamental theorem gives the formula — basis unverified
- [⚠] Claim c3 [theorem]: with both functions vanishing at the ends, differentiation is skew-adjoint for the integral inner product — basis unverified
- [⚠] Claim c4 [theorem]: repeated integration by parts makes the Fourier coefficients of a smooth function decay like a power of the frequency — basis unverified
- [⚠] Claim c5 [definition]: a weak derivative is defined by moving the derivative onto a test function — basis unverified
- Gap: the date at which the name 'integration by parts' entered English usage remains unverified
- Gap: Euler's summation-formula papers (E25, E47) and modern references for the skew-adjoint, Fourier-decay and weak-derivative claims are in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 057 Change of variables and Jacobians  (score 8)

- [ ] Date: 1841 — status attested, basis jacobi1841
- [ ] Person: Carl Gustav Jacob Jacobi — author, basis jacobi1841
- [⚠] Person: Euler — populariser, basis unverified
- [⚠] Claim c1 [theorem]: a change of coordinates scales the volume element by the absolute determinant of the derivative matrix — basis unverified
- [⚠] Claim c2 [theorem]: the Jacobian determinant of polar coordinates is the radius — basis unverified
- [⚠] Claim c3 [theorem]: the determinant is the right factor because volume scales multiplicatively and determinants multiply — basis unverified
- [ ] Claim c4 [theorem]: densities transform by the inverse Jacobian determinant because probability mass is conserved — basis billingsley1995
- [⚠] Claim c5 [empirical]: a linear map of determinant five sends the unit square to a parallelogram of area five — basis unverified
- Gap: the date of Jacobi’s memoir is now checked against jacobi1841; the earlier use of substitutions in Euler’s calculus texts is now recorded in the bibliography as euler1768calc
- Gap: claim c4 now rests on billingsley1995; claims c1, c2, c3 and c5 lack a multivariable-calculus source, now recorded in the bibliography as marsden2012
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 058 L’Hôpital’s rule  (score 8)

- [ ] Date: 1696 — status disputed, basis lhopital1696
- [ ] Person: Guillaume de l’Hôpital — author, basis lhopital1696
- [⚠] Person: Johann Bernoulli — independent, basis unverified
- [ ] Person: Cauchy — independent, basis cauchy1823
- [⚠] Claim c1 [theorem]: if two functions both vanish or both grow without bound and the ratio of their derivatives has a limit, the ratio of the functions has the same limit — basis unverified
- [ ] Claim c2 [proof-sketch]: Cauchy's mean value theorem traps the ratio of the functions between derivatives at an intermediate point — basis cauchy1823
- [⚠] Claim c3 [theorem]: the implication runs one way only, since a function can have a limit while the ratio of derivatives oscillates — basis unverified
- [⚠] Claim c4 [theorem]: repeated application orders the growth of logarithms, powers and exponentials — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: the 1694 arrangement (letter of 17 March 1694, a stipend of 300 livres) and the first appearance of the rule in Bernoulli's letter of 22 July 1694 confirmed via the published correspondence (Springer chapter; secondary account); Cauchy's proof located in the Addition of the 1823 Résumé des leçons (cauchy1823); bib addition proposed for the Bernoulli correspondence (spiess1955)
- Gap: the oscillation example in the demonstration was re-derived and checked; independent mathematical review remains open

## 063 Stirling’s approximation  (score 8)

- [ ] Date: 1730 — status attested, basis stirling1730
- [  ] Secondary date: De Moivre (1730) — basis demoivre1730
- [ ] Person: James Stirling — author, basis stirling1730
- [ ] Person: Abraham De Moivre — independent, basis demoivre1730
- [ ] Claim c1 [theorem]: n factorial is asymptotic to the square root of two pi n times n over e to the n — basis stirling1730
- [⚠] Claim c2 [definition]: asymptotic equivalence means the ratio tends to one, not that the difference is small — basis unverified
- [⚠] Claim c3 [proof-sketch]: the logarithm of the factorial is a Riemann sum for the integral of the logarithm, and the correction supplies the square root of n — basis unverified
- [ ] Claim c4 [proof-sketch]: the constant is fixed by Wallis's product, not by the summation — basis stirling1730
- [⚠] Claim c5 [empirical]: at n equal to sixty the formula is wrong by one part in seven hundred and twenty — basis unverified
- Gap: publication details of the 1730 treatises are checked against a secondary account (Gélinas, arXiv 1701.06689); page-level details in references.bib remain unchecked
- Gap: the Euler–Maclaurin sketch was checked in the verification wave, which confirms the constant C is genuinely undetermined by the summation; an author-level mathematical review is still not recorded
- Gap: the entropy connection states the multinomial-to-entropy step without deriving the normalisation
- Gap: the discovery paragraph attributes the square root of two pi to De Moivre, while the sources credit the factorial constant to Stirling with De Moivre’s own acknowledgment; the body needs the author's attention
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 064 Basel problem  (score 8)

- [ ] Date: 1735 — status attributed, basis euler1740
  - Note: 1735 is the date of the solution; the basis is the 1740 publication
- [ ] Person: Euler — author, basis euler1740
- [⚠] Person: Mengoli — author, basis unverified
- [ ] Person: Jakob Bernoulli — author, basis bernoulli1713
- [ ] Claim c1 [theorem]: the sum of the reciprocals of the squares equals pi squared over six — basis euler1740
- [ ] Claim c2 [theorem]: the same sum equals a product taken over the primes — basis euler1737
- [ ] Claim c3 [proof-sketch]: comparing the coefficient of x squared in the sine product with the Taylor series gives the value — basis euler1740
- [ ] Claim c4 [theorem]: the next coefficient gives the sum of the fourth powers as pi to the fourth over ninety — basis euler1740
- [⚠] Claim c5 [empirical]: ten thousand terms give only four correct decimal places, the error after N terms being about one over N — basis unverified
- [⚠] Claim c6 [theorem]: the probability that two integers chosen at random are coprime is six over pi squared — basis unverified
- Gap: the 1644 date for Mengoli's posing of the problem appears in secondary accounts, but his own publication is the Novae quadraturae arithmeticae of 1650; the 1644 source needs checking before publication (key mengoli1650, added 2026-11-27)
- Gap: Euler's announcement of December 1735 and the 1740 publication are recorded in research/references.bib, as is the Bernoulli treatise, but the primary texts have not been consulted directly
- Gap: the sine product is used without justifying the passage from a finite to an infinite product, which is the step Euler himself did not supply
- Gap: the natural-density reading of the coprime claim is stated in the prose; the result is verified (Cesàro 1883; earlier as a density statement by Dirichlet 1849), and a bibliography entry (key cesaro1883 added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 065 The imaginary unit  (score 8)

- [ ] Date: 1545 — status attested, basis cardano1545
- [ ] Person: Gerolamo Cardano — author, basis cardano1545
- [ ] Person: Rafael Bombelli — author, basis bombelli1572
- [ ] Person: René Descartes — critic, basis cajori1928
- [ ] Person: Leonhard Euler — populariser, basis cajori1928
- [⚠] Person: William Rowan Hamilton — author, basis unverified
- [⚠] Claim c1 [definition]: i squared equals minus one is a stipulation rather than an equation waiting to be solved — basis unverified
- [ ] Claim c2 [theorem]: multiplication by i is a quarter turn in the plane — basis argand1806
- [⚠] Claim c3 [theorem]: the pair rule builds a genuine field in which the new symbol squares to minus one — basis unverified
- [ ] Claim c4 [theorem]: Cardano's formula routes the real root of x cubed equals fifteen x plus four through square roots of negative numbers — basis bombelli1572
- [⚠] Claim c5 [theorem]: a calculation with i that ends at a real number is a theorem about the reals — basis unverified
- Gap: the Cardano 1545 and Bombelli 1572 dates rest on bibliography entries that are themselves marked details-unchecked; the Descartes 1637 name and Euler's first use of i in 1777 now rest on Cajori's history of notations, with the primary editions (La Géométrie; De formulis differentialibus angularibus) proposed for the bibliography; the Gauss 1830s biquadratic-residues claim still has no source recorded
- Gap: the claim that no route through real radicals can solve an irreducible cubic needs a citation to its nineteenth-century proof
- Gap: the Hamilton 1837 pair construction is recorded (hamilton1837, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 069 De Moivre’s theorem  (score 8)

- [ ] Date: 1707–1730 — status attributed, basis demoivre1707
- [ ] Person: Abraham De Moivre — author, basis demoivre1730
- [ ] Claim c1 [theorem]: cosine theta plus i sine theta raised to the power n equals cosine n theta plus i sine n theta — basis demoivre1707
- [⚠] Claim c2 [theorem]: the identity holds only for whole-number powers; a fractional power silently chooses one root — basis unverified
- [⚠] Claim c3 [theorem]: raising a unit complex number to a power repeats a rotation — basis unverified
- [⚠] Claim c4 [theorem]: the real part of the expansion makes cosine n theta a polynomial of degree n in cosine theta — basis unverified
- [⚠] Claim c5 [theorem]: running the theorem backwards divides an angle and gives n roots of a nonzero complex number — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the Chebyshev approximation remark needs a numerical-analysis review to confirm the error-spreading claim; the equioscillation property is the standard account
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: the 1707 note (Philosophical Transactions 25, no. 309, 2368-2371) and the 1730 Miscellanea Analytica (Lemma 1) confirmed against secondary accounts (Encyclopedia of Mathematics; Fraser, CMS 2008); bib addition proposed to complete the volume and page data for demoivre1707

## 070 Roots of unity  (score 8)

- [ ] Date: 1801–1837 — status attributed, basis gauss1801
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Person: Pierre Wantzel — author, basis wantzel1837
- [⚠] Claim c1 [theorem]: the equation z to the n equals one has exactly n distinct solutions, at equal angles on the unit circle — basis unverified
- [⚠] Claim c2 [theorem]: the roots form a cyclic group of order n under multiplication — basis unverified
- [⚠] Claim c3 [theorem]: the sum of all n roots of unity is zero — basis unverified
- [ ] Claim c4 [theorem]: a regular n-sided polygon is constructible with ruler and compass exactly when n is a power of two times a product of distinct Fermat primes — basis gauss1801
- [⚠] Claim c5 [theorem]: the roots of unity are the basis of the discrete Fourier transform — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the claim about Kummer's use of cyclotomic fields is standard history (Edwards 1977) but has no bibliography record; bib addition proposed (edwards1977)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: Gauss's criterion located at articles 365-366 of the Disquisitiones (1801) via Anderson-Chahal-Top (Hardy-Ramanujan Journal 44, 2021) and DeTemple (Amer. Math. Monthly 98, 1991); Wantzel's converse at J. Math. Pures Appl. 2 (1837), 366-372; note that the Disquisitiones contains no full proof of the necessity (secondary account)

## 071 Complex logarithm  (score 8)

- [ ] Date: 1851 — status attributed, basis riemann1851
- [  ] Secondary date: Leonhard Euler (1749) — basis euler1749
- [ ] Person: Leonhard Euler — author, basis euler1749
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [ ] Claim c1 [definition]: the logarithm of a nonzero complex number is the natural logarithm of its modulus plus i times its argument plus two pi k — basis euler1749
- [⚠] Claim c2 [theorem]: each member of the family is an exact logarithm, because exponentiating it returns the number — basis unverified
- [⚠] Claim c3 [theorem]: the rule that a logarithm of a product is the sum of the logarithms can fail by a multiple of two pi i — basis unverified
- [⚠] Claim c4 [theorem]: no continuous single-valued logarithm exists on the plane with the origin removed — basis unverified
- [⚠] Claim c5 [theorem]: the ambiguity of the logarithm measures how many times a path goes round the origin — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the claim that no continuous logarithm exists on the punctured plane was re-derived (loop integral of dz over z); a topology review note remains desirable
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: Euler's paper E807 (written 1749, printed 1751 in Mémoires de l'Académie de Berlin 5, 139-179) confirms the multivalued logarithm and documents both sides of the Leibniz-Bernoulli dispute; Riemann's 1851 dissertation introduced the multi-sheeted surface construction, and the log's infinite-sheeted surface is the standard example (secondary accounts); bib addition proposed to complete the data for euler1749

## 077 Argument principle  (score 8)

- [ ] Date: 19th century — status attributed, basis cauchy1831
  - Note: the principle is read off the residue calculus of 1831; the memoir that states it explicitly (1855) is not yet in the bibliography
- [  ] Secondary date: Eugène Rouché (1862) — basis rouche1862
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1831
- [ ] Person: Eugène Rouché — author, basis rouche1862
- [ ] Claim c1 [theorem]: the total change in the argument of a function around a closed contour equals two pi times the number of zeros minus the number of poles inside — basis cauchy1831
- [⚠] Claim c2 [theorem]: a zero makes the image curve cross the origin in the positive sense and a pole in the negative sense — basis unverified
- [ ] Claim c3 [theorem]: the integral of f prime over f around the contour equals two pi i times the number of zeros minus poles — basis cauchy1831
- [⚠] Claim c4 [theorem]: if one function is smaller in modulus than another on the contour, their sum has as many zeros inside as the larger — basis unverified
- [ ] Claim c5 [model]: a frequency-response curve encircling a point gives the number of unstable closed-loop poles — basis nyquist1928
- Gap: the argument is treated as a continuous function along the contour without a formal construction
- Gap: Rouché’s theorem is stated as a corollary and not proved in full; the 1862 memoir is recorded (rouche1862, added 2026-11-27)
- Gap: the Nyquist application is described in outline and needs an engineering review before publication; the basis now points at nyquist1928
- Gap: no single date is recorded here: the principle is Cauchy's geometric reading of the residue calculus, and the entry dates Rouché’s test to the 1860s without claiming a first statement of the principle itself
- Gap: the Cauchy attributions now rest on cauchy1831, whose own bibliography note says details unchecked
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 079 Analytic continuation  (score 8)

- [ ] Date: 1860s — status attributed, basis bottazzini2013
- [ ] Person: Leonhard Euler — author, basis euler1729
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [ ] Person: Karl Weierstrass — author, basis bottazzini2013
- [ ] Claim c1 [theorem]: if two holomorphic functions agree on a set with an accumulation point inside the domain, they agree everywhere on it — basis bottazzini2013
- [ ] Claim c2 [theorem]: a power series can be re-expanded at a nearby point, and repeating this along a path carries the function past the original disk — basis bottazzini2013
- [⚠] Claim c3 [theorem]: continuing the logarithm once around the origin returns its value plus two pi i — basis unverified
- [⚠] Claim c4 [theorem]: the series of z to the power two to the n has the unit circle as a natural boundary — basis unverified
- [⚠] Claim c5 [theorem]: the value minus one twelfth belongs to the continued zeta function, not to the divergent sum — basis unverified
- Gap: the 1860s dating of Weierstrass's Berlin lectures is verified against Bottazzini and Gray (2013); the lecture notes themselves and their later publication have not been consulted directly
- Gap: the natural-boundary argument in the demonstration is a sketch and needs independent review (the root-of-unity argument re-derives correctly; the partial-sum values reproduce with fourteen terms)
- Gap: the claim about analyticity in the S-matrix programme is a heuristic, not a theorem, and needs a source before it is stated more strongly
- Gap: the value minus one twelfth for the continued zeta function is verified against Euler's E352; a bibliography entry (key euler1768 added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 080 Picard’s theorem  (score 8)

- [ ] Date: 1879–1880 — status attributed, basis picard1879
  - Note: the first note is Comptes Rendus 88 (1879) 1024-1027; a second note on essential singularities is Comptes Rendus 89 (1879) 745-747; the memoir is Ann. Sci. Ecole Norm. Sup. (2) 9 (1880) 145-166, which awaits a bibliography entry
- [ ] Person: Émile Picard — author, basis picard1879
- [ ] Person: Felice Casorati — independent, basis casorati1868
- [⚠] Person: Karl Weierstrass — independent, basis unverified
- [⚠] Claim c1 [theorem]: near an essential singularity a holomorphic function takes every complex value, with at most one exception, infinitely often in every punctured neighbourhood — basis unverified
- [ ] Claim c2 [theorem]: a nonconstant entire function omits at most one value — basis picard1879
- [⚠] Claim c3 [theorem]: a meromorphic function omits at most two values — basis unverified
- [⚠] Claim c4 [theorem]: the exponential of one over z takes every nonzero value infinitely often near the origin and never takes zero — basis unverified
- [ ] Claim c5 [theorem]: Liouville's theorem is the cruder ancestor: the case of a function omitting every value outside a large circle — basis liouville1847
- Gap: the proof sketch through the modular function needs independent review, and the Schottky and Bloch attributions need sources
- Gap: the Nevanlinna defect statement is compressed and needs a specialist check before it is treated as more than a pointer
- Gap: the two 1879 notes and the 1880 memoir are now verified (CRAS 88, 1024-1027; CRAS 89, 745-747; Ann. Sci. Ecole Norm. Sup. (2) 9, 145-166, doi:10.24033/asens.187), but the 1880 memoir and Weierstrass's 1876 Berlin memoir now recorded (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 082 Fermat’s little theorem  (score 8)

- [ ] Date: 1640–1736 — status attested, basis fermat1640
- [ ] Person: Pierre de Fermat — author, basis fermat1640
- [ ] Person: Leonhard Euler — author, basis euler1736
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [ ] Claim c1 [theorem]: if p is prime and does not divide a, then a to the power p minus one is congruent to one modulo p — basis fermat1640
- [ ] Claim c2 [theorem]: the unrestricted form says a to the power p is congruent to a modulo p for every integer a — basis fermat1640
- [⚠] Claim c3 [theorem]: the order of a modulo p divides p minus one, so the theorem supplies a ceiling and not the exact period — basis unverified
- [⚠] Claim c4 [proof-sketch]: multiplication by a permutes the nonzero residues, and cancelling their product gives the theorem — basis unverified
- [⚠] Claim c5 [theorem]: the converse fails, since 341 is composite and yet two to the 340 is congruent to one modulo 341 — basis unverified
- Gap: the 1640 letter and Euler's 1736 proof are checked against secondary accounts; the letter should still be read against the Œuvres de Fermat and the 1736 paper against the Euler Archive before publication
- Gap: 341 as the smallest base-2 pseudoprime and 561 as the smallest Carmichael number are verified against OEIS A001567 and A002997, but no printed source is in references.bib yet (recorded as crandall2005 in the bibliography)
- Gap: the Leibniz manuscript proof rests on Mahnke, Bibliotheca Mathematica, series 3, volume 13, 1912 to 1913, pages 29 to 61, now recorded in references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 087 Pell’s equation  (score 8)

- [ ] Date: 7th century — status attributed, basis brahmagupta628
- [  ] Secondary date: Bhāskara (1150) — basis bhaskara1150
- [  ] Secondary date: Pierre de Fermat (1657) — basis fermat1657
- [ ] Person: Brahmagupta — author, basis brahmagupta628
- [ ] Person: Bhāskara — author, basis bhaskara1150
- [ ] Person: Pierre de Fermat — author, basis fermat1657
- [ ] Person: Leonhard Euler — author, basis euler1765
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1768
- [⚠] Claim c1 [definition]: the equation x squared minus D y squared equals one asks for the integer points on a hyperbola — basis unverified
- [⚠] Claim c2 [definition]: the norm of x plus y root D is x squared minus D y squared, and a solution is an element of norm one — basis unverified
- [⚠] Claim c3 [theorem]: norms multiply, so a product of two solutions is another solution and the solutions form an infinite cyclic group — basis unverified
- [⚠] Claim c4 [theorem]: the continued fraction of root D supplies the fundamental solution, with the parity of the period deciding whether the value is one or minus one — basis unverified
- [⚠] Claim c5 [theorem]: if D is a perfect square the factorisation forces y equal to zero, so the infinite family collapses to two points — basis unverified
- [⚠] Claim c6 [empirical]: for D equal to sixty-one the fundamental solution has ten digits in x, which a naive search over y misses — basis unverified
- Gap: the 1657 Fermat challenge, the Euler–Pell naming tradition and Lagrange’s 1768 proof have been verified against published sources, but the bibliography keys (fermat1657, euler1765, lagrange1768) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 088 Continued fractions  (score 8)

- [ ] Date: 16th century — status attributed, basis bombelli1572
- [ ] Person: Christiaan Huygens — author, basis huygens1703
- [ ] Person: Leonhard Euler — author, basis euler1744
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1770cf
- [ ] Person: Johann Heinrich Lambert — author, basis lambert1761
- [⚠] Claim c1 [definition]: a continued fraction writes a real number as a nested chain of reciprocals, with an integer part and positive partial quotients — basis unverified
- [⚠] Claim c2 [theorem]: a finite expansion gives a rational number and an infinite one an irrational, and the eventually periodic expansions are exactly the quadratic irrationals — basis unverified
- [⚠] Claim c3 [theorem]: each convergent is the best rational approximation available at its denominator, with error less than one over the product of consecutive denominators — basis unverified
- [⚠] Claim c4 [theorem]: the denominators grow at least as fast as the Fibonacci numbers, so the truncations converge — basis unverified
- [⚠] Claim c5 [theorem]: the convergents of root two solve Pell's equation with alternating signs — basis unverified
- [⚠] Claim c6 [theorem]: Lambert used a continued fraction for the tangent to prove that pi is irrational in 1761 — basis unverified
- Gap: Huygens’s gear train and the Lagrange periodicity memoir have been verified against published sources, but the bibliography keys (huygens1703, lagrange1770cf, lambert1761) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 101 Linear programming duality  (score 8)

- [ ] Date: 1951 — status attributed, basis gale1951
- [ ] Person: Leonid Kantorovich — author, basis kantorovich1939
- [ ] Person: George Dantzig — author, basis gale1951
- [⚠] Person: John von Neumann — independent, basis unverified
- [⚠] Claim c1 [theorem]: every feasible primal value is bounded by every feasible dual value, and the two optima are equal when both problems are feasible and bounded — basis unverified
- [⚠] Claim c2 [proof-sketch]: the primal optimum of the worked example is 9 at (1,3), certified by the dual solution (1,1) of value 9 — basis unverified
- [ ] Claim c3 [empirical]: Kantorovich formulated such problems in 1939, Dantzig devised the simplex method in 1947, and strong duality was established by Gale, Kuhn and Tucker in 1951 — basis gale1951
- [⚠] Claim c4 [analogy]: the integer version of the problem has no such certificate, and that absence is one face of the P-versus-NP question — basis unverified
- Gap: new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
- Gap: mathematical review by the author not yet recorded
- Gap: the historical account is partly recorded in the bibliography (kantorovich1939, gale1951), whose record details were checked against published records on 2026-12-04; the Dantzig 1947 and von Neumann attributions still need keys
- Gap: spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required

## 102 Eigenvalue equation  (score 8)

- [ ] Date: 1829 — status attributed, basis cauchy1829
  - Note: the 1829 paper appeared in Exercices de mathematiques, 4th year, pp. 140-160, and proved that the roots of the symmetric secular equation are real
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1829
- [ ] Person: David Hilbert — author, basis hilbert1904
- [⚠] Claim c1 [definition]: a nonzero vector that the matrix sends to a multiple of itself is an eigenvector, and the scalar is its eigenvalue — basis unverified
- [⚠] Claim c2 [theorem]: a nonzero solution exists exactly when the matrix minus lambda times the identity is singular, so the eigenvalues are the roots of the characteristic polynomial — basis unverified
- [⚠] Claim c3 [theorem]: over the complex numbers every matrix has an eigenvalue, while over the reals a quarter turn has none — basis unverified
- [⚠] Claim c4 [theorem]: the trace is the sum of the eigenvalues and the determinant is their product — basis unverified
- [⚠] Claim c5 [theorem]: eigenvalues belong to the map and not to the coordinates, since a change of basis leaves the characteristic polynomial unchanged — basis unverified
- [⚠] Claim c6 [theorem]: when the eigenvectors form a basis the matrix is diagonal, and a power acts on each eigenvector by the matching power of the eigenvalue — basis unverified
- Gap: the stability and decoupling remarks in the significance section need review by a differential equations specialist
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 111 Cayley–Hamilton theorem  (score 8)

- [ ] Date: 1858–1878 — status attributed, basis cayley1858
- [ ] Person: Arthur Cayley — author, basis cayley1858
- [⚠] Person: William Rowan Hamilton — author, basis unverified
- [ ] Person: Ferdinand Georg Frobenius — author, basis frobenius1878
- [ ] Claim c1 [theorem]: the characteristic polynomial of a matrix, evaluated at the matrix, is the zero matrix — basis frobenius1878
- [⚠] Claim c2 [theorem]: the theorem is a statement about dimension, since the powers of the matrix must become dependent — basis unverified
- [⚠] Claim c3 [proof-sketch]: the adjugate identity with matrix coefficients, comparing coefficients of lambda, gives the proof — basis unverified
- [⚠] Claim c4 [theorem]: every higher power of the matrix reduces to a combination of the first n powers — basis unverified
- [⚠] Claim c5 [theorem]: the minimal polynomial divides the characteristic polynomial — basis unverified
- Gap: the Cayley 1858 and Frobenius 1878 attributions are confirmed by secondary sources, but the primary texts remain unconsulted
- Gap: claims c2 to c5 await recorded sources; hornjohnson2013 is now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 123 Fundamental theorem of finite abelian groups  (score 8)

- [ ] Date: 1878 — status attributed, basis frobeniusstickelberger1878
  - Note: the paper occupies Journal für die reine und angewandte Mathematik 86 (1878) 217-262; some catalogues date the volume 1879
- [ ] Person: Frobenius — author, basis frobeniusstickelberger1878
- [ ] Person: Stickelberger — author, basis frobeniusstickelberger1878
- [⚠] Person: Kronecker — independent, basis unverified
- [ ] Claim c1 [theorem]: Every finite abelian group is a direct product of cyclic groups whose orders are powers of primes, and the multiset of prime powers depends only on the group — basis frobeniusstickelberger1878
- [ ] Claim c2 [theorem]: The elementary divisor form and the invariant factor form are both unique, and each determines the other — basis frobeniusstickelberger1878
- [⚠] Claim c3 [theorem]: The number of abelian groups of order n is the product, over the primes, of the number of partitions of each exponent — basis unverified
- [⚠] Claim c4 [theorem]: An abelian group is a module over the integers, and the theorem is the case of the structure theorem for finitely generated modules over a principal ideal domain — basis unverified
- [⚠] Claim c5 [theorem]: Classifying matrices up to similarity and classifying finite abelian groups are the same theorem — basis unverified
- Gap: the 1878 attribution to Frobenius and Stickelberger was checked against the paper (Journal für die reine und angewandte Mathematik 86, 217–262); Kronecker's proof of 1870 is verified but kronecker1870 is now recorded in the bibliography
- Gap: the maximal-order lemma is stated rather than proved in full and needs independent mathematical review
- Gap: claims c3, c4 and c5 are verified by direct computation or standard module theory but carry no bibliography basis; dummitfoote2004, vanderwaerden1930 and frobenius1879 are now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 132 Jordan curve theorem  (score 8)

- [ ] Date: 1880s — status attested, basis jordan1887
- [ ] Person: Camille Jordan — author, basis jordan1887
- [⚠] Person: James Waddell Alexander — independent, basis unverified
- [ ] Person: Luitzen Egbertus Jan Brouwer — independent, basis brouwer1910
- [ ] Claim c1 [theorem]: a simple closed curve in the plane has a complement with exactly two connected components — basis jordan1887
- [ ] Claim c2 [theorem]: exactly one of the two components is bounded — basis jordan1887
- [⚠] Claim c3 [theorem]: the winding number of the curve about a point is constant on each component and differs between them — basis unverified
- [⚠] Claim c4 [theorem]: a homeomorphism of the plane carries a simple closed curve to a circle — basis unverified
- [ ] Claim c5 [theorem]: an embedded sphere of dimension one less than the space separates that space — basis brouwer1910
- Gap: Jordan's proof and its gap are recorded; the first rigorous proof, Veblen 1905 (Transactions of the American Mathematical Society 6, 83 to 98), is recorded as veblen1905 (added 2026-11-27)
- Gap: the claim that a Jordan curve may enclose a region of positive area is supported by Osgood 1903 (Transactions of the American Mathematical Society 4, 107 to 112), recorded as osgood1903 (added 2026-11-27)
- Gap: the Alexander horned sphere source is confirmed (Alexander, Proceedings of the National Academy of Sciences 10, 1924, pages 8 to 10), recorded as alexander1924 (added 2026-11-27); a figure still needs to be drawn under design/figures/
- Gap: the winding-number claim c3 and the straightening claim c4 lack bibliography entries; the latter is the Schönflies theorem, recorded as schoenflies1906 (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 136 Invariance of domain  (score 8)

- [ ] Date: 1912 — status attested, basis brouwer1912
- [ ] Person: Luitzen Egbertus Jan Brouwer — author, basis brouwer1912
- [⚠] Person: Henri Lebesgue — critic, basis unverified
- [⚠] Person: Giuseppe Peano — independent, basis unverified
- [ ] Claim c1 [theorem]: a continuous injective map from an open set of n-dimensional space into the same space has an open image — basis brouwer1912
- [ ] Claim c2 [theorem]: such a map is a homeomorphism onto its image — basis brouwer1912
- [⚠] Claim c3 [theorem]: the dimension hypothesis cannot be dropped, since the cusp map from the line to the plane is injective with an image that contains no disc — basis unverified
- [ ] Claim c4 [theorem]: spaces of different dimensions are not homeomorphic — basis brouwer1911
- [⚠] Claim c5 [theorem]: a continuous bijection need not be a homeomorphism — basis unverified
- Gap: the date, journal and argument of Brouwer's 1912 paper are now checked: Mathematische Annalen 71, pages 305 to 313, matching brouwer1912 in the bibliography
- Gap: Lebesgue's 1911 note on the non-applicability of two domains (Mathematische Annalen 70, 166 to 168) is recorded as lebesgue1911 (added 2026-11-27); the dispute narrative should be checked against it and Brouwer's 1911 reply before the sequence is stated as settled
- Gap: the Peano curve citation (Mathematische Annalen 36, 1890, 157 to 160) is recorded as peano1890 (added 2026-11-27); claims c3 and c5 still lack bibliography entries
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 145 Kolmogorov probability axioms  (score 8)

- [ ] Date: 1933 — status attested, basis kolmogorov1933
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1933
- [⚠] Person: Joseph Bertrand — critic, basis unverified
- [⚠] Person: Richard von Mises — independent, basis unverified
- [ ] Claim c1 [definition]: a probability is a function from events to real numbers that gives the whole sample space probability one and no event negative probability — basis kolmogorov1933
- [⚠] Claim c2 [definition]: for pairwise disjoint events the probability of the union is the sum of the probabilities, and this countable additivity is not implied by the other two conditions — basis unverified
- [ ] Claim c3 [theorem]: the empty event has probability zero, a complement has probability one minus the event, and the union rule subtracts the probability of the intersection — basis kolmogorov1933
- [⚠] Claim c4 [theorem]: no uniform distribution exists on a countably infinite set, although a finitely additive measure can be built with the axiom of choice — basis unverified
- [ ] Claim c5 [theorem]: countable additivity makes probability continuous under limits, which is what the law of large numbers and the central limit theorem need — basis kolmogorov1933
- Gap: the relation between Kolmogorov's 1933 monograph and earlier axiomatisations, including von Mises's frequency theory, needs primary-source checking (keys bertrand1889 and mises1919, added 2026-11-27, for the people records)
- Gap: the Vitali argument that some subsets of the unit interval cannot be events is cited without its construction
- Gap: the claim that a finitely additive uniform measure on the integers needs a choice principle should be checked by a set theorist (key billingsley1995, added 2026-11-27, for claims c2 and c4)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 158 Chebyshev’s inequality  (score 8)

- [ ] Date: 1867 — status attested, basis chebyshev1867
- [  ] Secondary date: Irénée-Jules Bienaymé (1853) — basis bienayme1853
- [ ] Person: Pafnuty Chebyshev — author, basis chebyshev1867
- [ ] Person: Irénée-Jules Bienaymé — independent, basis bienayme1853
- [ ] Person: Andrey Markov — author, basis markov1906
- [ ] Person: Francesco Paolo Cantelli — independent, basis cantelli1928
- [ ] Claim c1 [theorem]: the probability that a variable lies at least k standard deviations from its mean is at most one over k squared — basis chebyshev1867
- [ ] Claim c2 [theorem]: the inequality is Markov's inequality applied to the squared deviation, so the variance cancels out of the answer — basis bienayme1853
- [⚠] Claim c3 [theorem]: the bound is attained exactly by a three-point law with mass one over two k squared at each of the two points — basis unverified
- [⚠] Claim c4 [theorem]: nothing about the distribution is used beyond a finite variance, so the bound holds for every variable whose variance exists — basis unverified
- [⚠] Claim c5 [empirical]: at two standard deviations a normal distribution leaves zero point zero four five five, against a bound of zero point two five — basis unverified
- [⚠] Claim c6 [theorem]: Cantelli's one-sided bound gives one over one plus k squared, and is attained by a two-point law — basis unverified
- Gap: the priority sequence is documented by Seneta's tricentenary history (recorded as seneta2013); the 1853 and 1867 primary texts themselves have not been read for this edition
- Gap: the purpose of Des valeurs moyennes is confirmed by Chebyshev's own 1874 statement, quoted second-hand from Seneta 2013
- Gap: the one-sided refinement is Cantelli's, Atti del Congresso Internazionale dei Matematici 6 (1928) 47-59, proposed for the bibliography (cantelli1928) (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 167 Fourier transform  (score 8)

- [ ] Date: 1807–1822 — status attributed, basis fourier1822
  - Note: 1807 is the year the memoir was presented; the basis is the 1822 publication
- [ ] Person: Joseph Fourier — author, basis fourier1822
- [⚠] Person: Joseph-Louis Lagrange — critic, basis unverified
- [ ] Person: Peter Gustav Lejeune Dirichlet — independent, basis dirichlet1829
- [⚠] Claim c1 [theorem]: a function and its Fourier transform are one quantity described two ways, and the conversion is exact and runs both ways with nothing lost — basis unverified
- [⚠] Claim c2 [definition]: the forward transform at angular frequency omega is the integral of the function of time times e to the power minus i omega t, and the inverse carries the opposite sign and the factor one over two pi — basis unverified
- [⚠] Claim c3 [theorem]: the transform is a change of coordinates in a space of functions, with the complex exponentials as a basis, and it conserves energy up to the factor one over two pi — basis unverified
- [ ] Claim c4 [theorem]: differentiation becomes multiplication by i omega, so a linear differential equation becomes algebraic and is solved by division — basis fourier1822
- [ ] Claim c5 [theorem]: at a jump the reconstruction converges to the average of the two one-sided values, and a jump in the function forces slow decay in its transform — basis dirichlet1829
- [⚠] Claim c6 [theorem]: a pulse confined to a short interval has a transform spread over every frequency, and both descriptions cannot be sharp at once — basis unverified
- Gap: the Lagrange objection is corroborated by secondary accounts but has no source in research/references.bib (key grattan1972 proposed)
- Gap: the transform pair of claim c2 and the theorems c1, c3 and c6 have no bibliography entry (key korner1988 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 174 Gödel’s second incompleteness theorem  (score 8)

- [ ] Date: 1931 — status attested, basis godel1931
- [ ] Person: Kurt Gödel — author, basis godel1931
- [⚠] Person: David Hilbert — author, basis unverified
- [⚠] Person: Paul Bernays — author, basis unverified
- [ ] Person: Martin Löb — independent, basis loeb1955
- [⚠] Person: Gerhard Gentzen — independent, basis unverified
- [ ] Claim c1 [theorem]: a formal theory whose axioms a machine can list, which is consistent and strong enough to represent the primitive recursive functions, does not prove the sentence saying that no number codes a proof of a contradiction — basis godel1931
- [⚠] Claim c2 [theorem]: the theorem does not forbid every proof of consistency, since set theory proves the consistency of arithmetic by exhibiting a model; what it forbids is the self-certifying case — basis unverified
- [ ] Claim c3 [theorem]: formalising the first theorem needs the derivability conditions, and the condition that lets the system iterate its own provability predicate is the one the first theorem does not need — basis godel1931
- [ ] Claim c4 [theorem]: for each numeral the bounded consistency statement is provable, while the universal statement over all bounds is not — basis godel1931
- [ ] Claim c5 [theorem]: Löb's theorem states that if the system proves that provability of a sentence implies the sentence, then it proves the sentence, and the second theorem is the case of the contradiction — basis loeb1955
- Gap: checked in wave 4 - Godel 1931 contains both theorems (the second as Theorem XI, sketched); the Hilbert-Bernays derivability conditions located in Grundlagen der Mathematik II, 1939 (per Sieg and Ravaglia's account and Lob's own citation); Lob 1955 (Journal of Symbolic Logic 20, 115-118) verified; the 1.1 times ten to the 40 string count recomputed
- Gap: Hilbert-Bernays 1939 and Gentzen 1936 need bibliography entries; both have been proposed
- Gap: the claim that set theory proves the consistency of arithmetic needs a precise statement of the metatheory and a model-theory review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 177 Picard–Lindelöf theorem  (score 8)

- [ ] Date: 1820s–1920s — status attributed, basis picard1890
  - Note: the span runs from Cauchy's 1820s lectures to Banach's 1922 contraction principle; the named basis, Picard's 1890 memoir, sits mid-relay
- [⚠] Person: Augustin-Louis Cauchy — author, basis unverified
- [⚠] Person: Rudolf Lipschitz — author, basis unverified
- [ ] Person: Émile Picard — author, basis picard1890
- [⚠] Person: Ernst Lindelöf — author, basis unverified
- [ ] Person: Stefan Banach — author, basis banach1922
- [ ] Claim c1 [theorem]: if the slope rule is continuous in time and satisfies a Lipschitz bound in the unknown, the initial value problem has exactly one local solution — basis picard1890
- [⚠] Claim c2 [theorem]: continuity alone secures existence, while the Lipschitz condition secures uniqueness — basis unverified
- [ ] Claim c3 [proof-sketch]: solutions are the fixed points of the Picard operator, which integrates the slope rule and adds the initial value — basis picard1890
- [⚠] Claim c4 [theorem]: the slope rule y prime equals the square root of the absolute value of y has no Lipschitz bound at the origin, and two different solutions leave the same starting point — basis unverified
- Gap: the Cauchy, Lipschitz and Lindelöf attributions are verified against published sources but have no entries in research/references.bib (keys cauchy1835, lipschitz1876, lindelof1894 proposed)
- Gap: claims c2 and c4 rest on modern textbook treatments with no bibliography entry (key coddington1955 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 178 Laplace transform  (score 8)

- [ ] Date: 19th century — status attributed, basis laplace1812
- [ ] Person: Pierre-Simon Laplace — author, basis laplace1812
- [ ] Person: Oliver Heaviside — author, basis heaviside1893
- [ ] Claim c1 [definition]: the transform pairs a function of time from zero onward with a function of a complex rate, by integrating the signal against a decaying exponential — basis laplace1812
- [⚠] Claim c2 [theorem]: differentiation becomes multiplication, because integration by parts gives the transform of a derivative as the rate times the transform minus the initial value — basis unverified
- [⚠] Claim c3 [theorem]: the transform of a convolution is the product of the transforms, so cascaded systems multiply their transfer functions — basis unverified
- [⚠] Claim c4 [definition]: the transform exists on the half-plane where the real part of the rate exceeds the abscissa of convergence — basis unverified
- [⚠] Claim c5 [theorem]: the poles of the transform sit at the exponential rates of the signal, so behaviour in time becomes location in the plane — basis unverified
- Gap: checked in wave 4 - Laplace 1812 and Heaviside's Electromagnetic Theory volume 1, 1893 verified against publication records; Lutzen's historical account of Laplace's 1812 explanation of the operational methods consulted; the worked example recomputed (partial fractions, the three checks, Y of zero equals three halves, y of one equals 0.60042)
- Gap: the convergence condition is stated only for exponentially bounded signals and needs a fuller review
- Gap: the body said Heaviside manipulated the symbol s, but his operator was p; the body now says so (fixed on 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 195 Kepler’s third law  (score 8)

- [ ] Date: 1610s — status attributed, basis kepler1619
- [ ] Person: Johannes Kepler — author, basis kepler1619
- [ ] Person: Isaac Newton — author, basis newton1687
- [ ] Claim c1 [empirical]: the square of an orbit's period is proportional to the cube of its semi-major axis — basis kepler1619
- [ ] Claim c2 [theorem]: for Newtonian gravity the quotient is four pi squared divided by G times the sum of the masses — basis newton1687
- [⚠] Claim c3 [theorem]: an exponent of three is the fingerprint of an inverse-square force, since a force going as r to the n gives a squared period going as r to the one minus n — basis unverified
- [⚠] Claim c4 [model]: a moon's period and distance give the mass of the body it circles, which is how the Sun, the planets and the Earth were weighed before G was measured — basis unverified
- [⚠] Claim c5 [empirical]: in spiral galaxies the rotation speed stays roughly constant far out, so the mass grows in proportion to the radius and dark matter was inferred — basis unverified
- Gap: every figure in the demonstration was recomputed (Earth 2.97 × 10⁻¹⁹, Mars 2.97 × 10⁻¹⁹, 4π²/(GM) = 2.97 × 10⁻¹⁹, the Moon-mass correction to 5.96 × 10²⁴ kg) and matches; the constants agree with the IAU heliocentric GM (1.327 × 10²⁰ m³ s⁻²), the Moon/Earth ratio 1/81.3 and CODATA 2022 G
- Gap: the dating (Astronomia Nova 1609, Harmonices Mundi 1619, Principia 1687) is verified against standard secondary accounts and the bibliography records (kepler1609, kepler1619, newton1687); the primary texts have not been read page-by-page
- Gap: the step from the circular-orbit derivation to the general elliptical case is stated, not derived; it needs a mathematical review
- Gap: the wonder's agreement claim holds with the unrounded values (ratio 1.001) but is 2.5 per cent with the rounded figures actually quoted; the body now says within a few per cent, and the first-two-laws sentence records the Epitome (fixed on 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 202 Noether’s theorem  (score 8)

- [ ] Date: 1918 — status attested, basis noether1918
- [ ] Person: Emmy Noether — author, basis noether1918
- [ ] Claim c1 [theorem]: a continuous transformation that leaves the action unchanged up to a boundary term supplies a conserved quantity — basis noether1918
- [⚠] Claim c2 [theorem]: time-translation symmetry gives energy, spatial translation gives linear momentum and rotation gives angular momentum — basis unverified
- [⚠] Claim c3 [theorem]: if the Lagrangian has no explicit time dependence, the Hamiltonian expression is conserved — basis unverified
- [ ] Claim c4 [theorem]: gauge symmetries lead to a second theorem, identities among the equations rather than one conserved number per symmetry — basis noether1918
- [⚠] Claim c5 [theorem]: the theorem predicts the conserved quantity from a symmetry of the formulation before any particular trajectory is known — basis unverified
- Gap: the 1918 paper (Invariante Variationsprobleme, presented by Klein on 26 July 1918, Nachrichten Göttingen, pp. 235–257) and the two theorems were checked against the paper’s own statements, via English renderings (Kosmann-Schwarzbach 2011; arXiv:1902.01989); claims c1 and c4 now rest on noether1918
- Gap: the mechanical derivations (dH/dt equals minus the partial time derivative of L, and the oscillator example) were recomputed and are correct
- Gap: an independent mathematical-physics review is still required for the assumptions and field-theory terminology
- Gap: the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication details
- Gap: the display-equation descriptions need review by a screen-reader user

## 204 Gauss’s law  (score 8)

- [ ] Date: 1830s — status attributed, basis gauss1839
- [⚠] Secondary date: Charles-Augustin de Coulomb (1785) — basis unverified
- [⚠] Secondary date: Henry Cavendish (1771) — basis unverified
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1839
- [⚠] Person: Charles-Augustin de Coulomb — independent, basis unverified
- [⚠] Person: Henry Cavendish — independent, basis unverified
- [ ] Claim c1 [model]: the flux of the electric field through any closed surface equals the net charge enclosed divided by the vacuum permittivity — basis gauss1839
- [ ] Claim c2 [theorem]: by the divergence theorem the same content can be written locally, as the divergence of E equals the charge density over epsilon-zero — basis maxwell1865
- [ ] Claim c3 [proof-sketch]: the flux depends only on the enclosed charge because the field falls as the inverse square while the area of a patch grows as the square of the distance — basis gauss1839
- [ ] Claim c4 [theorem]: for a uniformly charged sphere the field outside is that of a point charge at the centre, and symmetry gives the field of a line and of a sheet — basis gauss1839
- [ ] Claim c5 [theorem]: the same argument with minus four pi G in place of one over epsilon-zero gives Gauss's law for gravity and the shell theorem — basis gauss1839
- [⚠] Claim c6 [theorem]: the flux through one far face of a cube with a charge at a corner is Q over twenty-four epsilon-zero — basis unverified
- Gap: the priority between Cavendish, Coulomb and Gauss rests on secondary accounts, and the bib needs entries for Coulomb’s 1785 memoir and Maxwell’s 1879 edition of Cavendish’s electrical researches
- Gap: the equivalence of the flux law with Coulomb’s law for static fields is asserted, not proved in full
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 209 Lorentz transformation  (score 8)

- [ ] Date: 1890s — status attributed, basis lorentz1895
- [⚠] Secondary date: Woldemar Voigt (1887) — basis unverified
- [⚠] Secondary date: Henri Poincaré (1905) — basis unverified
- [  ] Secondary date: Albert Einstein (1905) — basis einstein1905c
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [⚠] Person: Henri Poincaré — author, basis unverified
- [ ] Person: Hendrik Lorentz — author, basis lorentz1895
- [⚠] Person: Woldemar Voigt — independent, basis unverified
- [ ] Claim c1 [definition]: the transformation is a pair of linear equations converting the coordinates of one inertial frame into another — basis einstein1905c
- [ ] Claim c2 [theorem]: the boost leaves the quantity c squared t squared minus x squared unchanged — basis minkowski1909
- [ ] Claim c3 [proof-sketch]: linearity, the constancy of the speed of light and the requirement that the inverse boost undo the boost force the factor to be the Lorentz factor — basis einstein1905c
- [ ] Claim c4 [theorem]: boosts compose as additions of rapidity, so no finite sequence of boosts reaches the speed of light — basis minkowski1909
- [ ] Claim c5 [theorem]: the inverse transformation is the same pair with the velocity negated, so neither frame is privileged — basis einstein1905c
- Gap: the derivation sketch assumes that the coordinate map is linear without deriving that assumption from the two postulates
- Gap: the bib lacks keys for Voigt 1887 and Poincaré 1905, so those attributions stay unverified in the record until voigt1887 and poincare1905 are added to research/references.bib
- Gap: the reciprocity discussion needs a mathematical review for sign and orientation conventions
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 219 Gravitational waves  (score 8)

- [ ] Date: 1916–1918 — status attributed, basis einstein1916
- [ ] Person: Albert Einstein — author, basis einstein1916
- [ ] Person: Rosen — author, basis einsteinrosen1937
- [ ] Person: Weber — independent, basis weber1960
- [ ] Person: Hulse — independent, basis hulsetaylor1975
- [ ] Person: Taylor — independent, basis taylorweisberg1982
- [ ] Claim c1 [definition]: a gravitational wave is a small perturbation of the metric that propagates at the speed of light — basis einstein1916
- [ ] Claim c2 [theorem]: linearising the field equations about flat spacetime in the Lorenz gauge leaves a wave equation whose characteristics move at c — basis einstein1916
- [⚠] Claim c3 [theorem]: the radiation is quadrupole, because a monopole term would change the total mass and a dipole term would change the centre of mass — basis unverified
- [⚠] Claim c4 [empirical]: the 2015 detection recorded a strain of about ten to the minus 21, with the two detectors three thousand kilometres apart and the signal arriving seven milliseconds apart — basis unverified
- [⚠] Claim c5 [empirical]: the 2017 neutron-star merger was seen in gravitational waves and in light, which constrains the speed of gravity to about one part in ten to the 15 — basis unverified
- [⚠] Claim c6 [empirical]: the Hulse–Taylor binary pulsar's orbit decays at the rate the quadrupole formula predicts — basis unverified
- Gap: the strain estimate uses an optimal-orientation prefactor and is accurate only to order of magnitude
- Gap: the 1936 Einstein–Rosen episode has been verified against published history-of-physics sources; the 1957 Chapel Hill conference claim still needs a dedicated source (kennefick2007 proposed)
- Gap: the event parameters were checked against the published catalogue, but the bibliography keys (einsteinrosen1937, weber1960, hulsetaylor1975, taylorweisberg1982, abbott2016, abbott2017, einstein1918) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 229 Superposition principle  (score 8)

- [ ] Date: 1926–1932 — status attributed, basis schrodinger1926
- [ ] Person: Erwin Schrödinger — author, basis schrodinger1926
- [ ] Person: Paul Dirac — author, basis dirac1927
- [⚠] Person: John von Neumann — author, basis unverified
- [ ] Claim c1 [definition]: a linear combination of two states with complex coefficients is again a state, and normalisation requires the squared moduli of the coefficients to sum to one — basis dirac1930
- [ ] Claim c2 [theorem]: the squared modulus of the sum carries a cross term, and that cross term is the whole of interference — basis dirac1930
- [ ] Claim c3 [theorem]: being in a superposition is a relation between a state and a basis rather than an absolute property of the state — basis dirac1930
- [⚠] Claim c4 [definition]: a mixture is a classical probability distribution over states, described by a density matrix whose off-diagonal entries vanish in that basis — basis unverified
- [⚠] Claim c5 [empirical]: if which-path information is recorded the fringes disappear and the pattern becomes the sum of the two single-slit patterns — basis unverified
- Gap: the claim that superposition entered as a corollary of linearity rather than as a separate postulate needs a history-of-physics source
- Gap: the two-slit numbers are illustrative and are not tied to a specific published experiment
- Gap: the 1960s electron two-slit demonstrations have been checked against Jonsson 1961 (Zeitschrift fur Physik 161, 454-474), which is now recorded in the bibliography (key jonsson1961)
- Gap: the density-matrix account of mixtures is attributed to von Neumann's 1932 book, which is now recorded in the bibliography (key vonneumann1932)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 240 Standard Model Lagrangian  (score 8)

- [ ] Date: 1961–1995 — status attributed, basis glashow1961
- [ ] Person: Sheldon Glashow — author, basis glashow1961
- [ ] Person: Steven Weinberg — author, basis weinberg1967
- [⚠] Person: Abdus Salam — author, basis unverified
- [ ] Person: 't Hooft — author, basis thooft1971
- [ ] Claim c1 [definition]: the Lagrangian density is a sum of gauge, fermion, Higgs, Yukawa and theta terms, and each term is fixed by the gauge group and by the requirement that no operator have dimension above four — basis peskin1995
- [ ] Claim c2 [theorem]: insisting that the phase of a fermion field can be chosen independently at each point forces a gauge field and a covariant derivative — basis yang1954
- [ ] Claim c3 [theorem]: anomaly cancellation ties quarks to leptons, because a gauge theory with chiral fermions is inconsistent unless the triangle diagrams cancel — basis peskin1995
- [ ] Claim c4 [model]: the theory is a renormalisable model with nineteen free parameters, from the electron mass to the strength of the strong coupling — basis peskin1995
- [⚠] Claim c5 [model]: the first two gauge couplings meet at about ten to the thirteen GeV, where both equal 0.0236, while the strong coupling there is 0.0272, fifteen per cent higher — basis unverified
- [⚠] Claim c6 [empirical]: the predictions have survived tests at the level of a part in a billion in the electron magnetic moment — basis unverified
- Gap: the parameter count of nineteen excludes neutrino masses, which the minimal renormalisable Lagrangian cannot accommodate
- Gap: the unification calculation is one-loop and scheme-dependent, with two-loop and threshold corrections omitted; the c5 numbers were verified by one-loop recomputation against amaldi1991 (Physics Letters B 260, 447), for which a bibliography entry is recorded (added 2026-11-27)
- Gap: an Abdus Salam bibliography entry is recorded (salam1968, added 2026-11-27); the record basis stays unverified until it is added
- Gap: the part-in-a-billion precision claim (c6) is verified against hanneke2008 (New Measurement of the Electron Magnetic Moment and the Fine Structure Constant, Physical Review Letters 100, 120801); a bibliography entry is recorded (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 241 Ideal gas law  (score 8)

- [ ] Date: 1662–1834 — status attributed, basis boyle1662
- [⚠] Secondary date: Edme Mariotte (1676) — basis unverified
- [ ] Person: Robert Boyle — author, basis boyle1662
- [⚠] Person: Jacques Charles — author, basis unverified
- [⚠] Person: Joseph Gay-Lussac — author, basis unverified
- [⚠] Person: Amedeo Avogadro — author, basis unverified
- [ ] Person: Émile Clapeyron — author, basis clapeyron1834
- [ ] Claim c1 [model]: pressure times volume equals the number of moles times the gas constant times absolute temperature — basis clapeyron1834
- [ ] Claim c2 [theorem]: pressure times volume equals one third of the number of molecules times the molecular mass times the mean square speed, which equals two thirds of the internal energy — basis maxwell1860
- [ ] Claim c3 [theorem]: the internal energy of a monatomic gas is three halves of the number of moles times the gas constant times temperature — basis maxwell1860
- [ ] Claim c4 [empirical]: real gases depart from the law because their molecules occupy volume and attract one another, and van der Waals wrote both corrections into his equation in 1873 — basis vanderwaals1873
- Gap: the Mariotte, Charles, Gay-Lussac and Avogadro attributions are verified against their publications, and the bibliography entries (mariotte1676, gaylussac1802, avogadro1811) are recorded (added 2026-11-27)
- Gap: the kinetic derivation assumes a cubical box and neglects molecular collisions, and needs a reviewer's note on that simplification
- Gap: claims c2 and c3 now carry basis maxwell1860 (Illustrations of the dynamical theory of gases, Philosophical Magazine 19, 19-32) and c4 carries vanderwaals1873 (Over de continuiteit van den gas- en vloeistoftoestand, Leiden) are proposed
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 245 Partition function  (score 8)

- [ ] Date: 1900–1902 — status attributed, basis planck1900
- [ ] Person: Josiah Willard Gibbs — author, basis gibbs1902
- [ ] Person: Max Planck — author, basis planck1900
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1868
- [ ] Claim c1 [definition]: the partition function is the sum over microstates of e to the power minus beta times the energy of that state, with beta equal to one over Boltzmann's constant times temperature — basis gibbs1902
- [ ] Claim c2 [theorem]: the probability of a state is e to the power minus beta times its energy divided by the partition function, which is the normalising denominator — basis gibbs1902
- [ ] Claim c3 [theorem]: every equilibrium thermodynamic quantity is a derivative of the logarithm of the partition function, and the Helmholtz free energy is minus k T times that logarithm — basis gibbs1902
- [⚠] Claim c4 [theorem]: the partition function is a Laplace transform of the density of states, turning a function of energy into a function of temperature — basis unverified
- [⚠] Claim c5 [theorem]: a phase transition appears as a non-analyticity of the logarithm of the partition function in the thermodynamic limit — basis unverified
- [⚠] Claim c6 [model]: for a dilute gas the single-particle sum is the volume divided by the cube of the thermal de Broglie wavelength, and differentiating its logarithm returns the ideal gas law — basis unverified
- Gap: the attribution of the letter Z and the term Zustandssumme to a particular author awaits a check against the recorded works
- Gap: the derivation assumes weak coupling to a reservoir and needs a reviewer’s note on that idealisation
- Gap: claims c1–c3 now carry basis gibbs1902; Boltzmann’s exponential weighting is recorded as boltzmann1868 (added 2026-11-27)
- Gap: the non-analyticity claim c5 is recorded as leeyang1952 (added 2026-11-27) (Physical Review 87, 404 and 410), and the textbook derivations of c4 and c6 as blundell2009 (Concepts in Thermal Physics, second edition)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 251 Lotka–Volterra equations  (score 8)

- [ ] Date: 1925–1926 — status attributed, basis lotka1925
- [  ] Secondary date: Vito Volterra (1926) — basis volterra1926
- [ ] Person: Alfred Lotka — author, basis lotka1925
- [ ] Person: Vito Volterra — independent, basis volterra1926
- [ ] Claim c1 [definition]: the prey grows at rate alpha times the prey minus beta times prey times predator, and the predator grows at delta times prey times predator minus gamma times predator — basis volterra1926
- [⚠] Claim c2 [theorem]: the system has a hidden conserved quantity whose level curves are the orbits, so the orbits close — basis unverified
- [⚠] Claim c3 [theorem]: the interior rest point is a centre and not an attractor, so the amplitude is set by the initial condition rather than by the parameters — basis unverified
- [⚠] Claim c4 [theorem]: the time average of the prey over one period equals gamma divided by delta, the density at which the predators break even — basis unverified
- [⚠] Claim c5 [theorem]: adding a logistic self-limitation gives the rest point a negative trace, so the centre becomes a spiral sink and the cycle decays — basis unverified
- Gap: checked 2026-11-27; Lotka 1925 and Volterra 1926 were verified, the memoir pagination (ser. 6, vol. 2, pp. 31-113, September 1926) was confirmed via named secondary accounts, and the Adriatic fisheries motivation was verified via D'Ancona's statistics as described in the secondary literature; a key for an account of that history is now recorded (israel1999)
- Gap: checked 2026-11-27; the conserved quantity, the eigenvalues, the time averages and the period computations were reproduced numerically
- Gap: the claim that the neutral centre is non-generic should be checked against a text on planar dynamical systems
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 254 Black–Scholes equation  (score 8)

- [ ] Date: 1973 — status attested, basis black1973
- [⚠] Secondary date: Louis Bachelier (1900) — basis unverified
- [ ] Person: Fischer Black — author, basis black1973
- [ ] Person: Myron Scholes — author, basis black1973
- [ ] Person: Robert Merton — independent, basis merton1973
- [⚠] Person: Louis Bachelier — independent, basis unverified
- [⚠] Person: Kiyosi Itô — author, basis unverified
- [ ] Claim c1 [model]: the value of the option satisfies a linear second-order partial differential equation, parabolic like the heat equation, with no term for the expected return — basis black1973
- [ ] Claim c2 [theorem]: holding the option and selling a quantity of stock equal to its delta removes the exposure to the stock's direction — basis black1973
- [⚠] Claim c3 [theorem]: the price is the discounted expected payoff under a measure in which the stock drifts at the risk-free rate rather than at its real expected return — basis unverified
- [ ] Claim c4 [theorem]: the European call is worth the stock price times the normal distribution function of d one minus the strike discounted at the risk-free rate times the same function of d two — basis black1973
- [⚠] Claim c5 [empirical]: after the crash of 1987 implied volatility stopped being constant across strikes, so the smile prices the fat tails and jumps the model excludes — basis unverified
- Gap: the derivation is given for a European call with no dividends; American exercise, dividend yields and stochastic volatility are not treated
- Gap: Bachelier’s 1900 thesis, Itô’s 1944 stochastic integral, Harrison and Kreps (1979) and Rubinstein (1994) are verified and recorded in research/references.bib (added 2026-11-27); the proposed entries await addition
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 001 Peano axioms  (score 7)

- [ ] Date: 1889 — status attested, basis peano1889
- [  ] Secondary date: Richard Dedekind (1888) — basis dedekind1888
- [ ] Person: Giuseppe Peano — author, basis peano1889
- [ ] Person: Richard Dedekind — independent, basis dedekind1888
- [ ] Claim c1 [theorem]: a handful of axioms generate addition, multiplication, the infinitude of the primes and every theorem of arithmetic — basis peano1889
- [ ] Claim c2 [definition]: induction is both a proof technique and a definition, since the natural numbers are the smallest structure satisfying the other four axioms — basis peano1889
- [⚠] Claim c3 [theorem]: the sum of the first n odd numbers is n squared — basis unverified
- [ ] Claim c4 [theorem]: written in first-order logic the axioms admit unintended models, structures that satisfy every axiom and still contain infinitely many non-standard numbers beyond the ordinary ones — basis skolem1934
- [ ] Claim c5 [theorem]: a consistent, effectively axiomatised theory strong enough to express arithmetic leaves some true statements unprovable, and cannot prove its own consistency — basis godel1931
- [⚠] Claim c6 [analogy]: an inductive datatype is a Peano algebra, with structural induction as its matching elimination rule — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: historical review by the author not yet recorded
- Gap: Peano’s own numbering of his axioms should be checked against the 1889 text
- Gap: spoken description drafted by an editor; not yet checked with a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 011 Divergence of the harmonic series  (score 7)

- [ ] Date: 14th century — status attributed, basis oresme1350
- [ ] Person: Oresme — author, basis oresme1350
- [ ] Person: Euler — author, basis euler1737
- [ ] Claim c1 [theorem]: the harmonic series diverges, because for every bound there is a partial sum greater than it — basis oresme1350
- [ ] Claim c2 [theorem]: every block of doubling length contributes at least a half, so the running total has no bound — basis oresme1350
- [⚠] Claim c3 [theorem]: adding the bounds gives a partial sum above one plus m over two, so the sum grows like a logarithm — basis unverified
- [⚠] Claim c4 [theorem]: the sum of one over n to the s converges when s exceeds one and diverges when s is at most one — basis unverified
- [ ] Claim c5 [theorem]: the sum of the reciprocals of the primes diverges, which strengthens the statement that there are infinitely many primes — basis euler1737
- Gap: the Oresme attribution was checked against the Stanford Encyclopedia of Philosophy and MacTutor; the grouping argument is Question 2 of the Questiones super geometriam Euclidis (c. 1350), and the first published proof is Mengoli's of 1650, so the entry's probable-rather-than-settled wording remains apt
- Gap: Euler's 1737 paper was checked against the Euler Archive record for E72; presented to the St Petersburg Academy in 1737 and published in 1744 in Commentarii, volume 9, pages 160-188, with Theorem 19 stating the divergence of the reciprocals of the primes
- Gap: the partial sums were recomputed; H four is 2.083333, H eight is 2.717857, H thirty is 3.994987, H thirty-one is 4.027245, H one thousand is 7.485471 and H one thousand and twenty-four is 7.509176; the crossing of twenty lies near 2.7 times ten to the eighth terms
- Gap: the grouping bound in the demonstration was written with a strict inequality that holds only for m at least two; the body now reads H of 2 to the m at least 1 plus m over 2 with equality only at m equal to one (fixed on 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 013 Cantor’s diagonal argument  (score 7)

- [ ] Date: 1891 — status attributed, basis cantor1891
- [ ] Person: Georg Cantor — author, basis cantor1891
- [⚠] Claim c1 [theorem]: the real numbers cannot be paired one to one with the natural numbers — basis unverified
- [⚠] Claim c2 [proof-sketch]: the diagonal construction produces a real number that differs from every row of any proposed list — basis unverified
- [ ] Claim c3 [empirical]: Cantor established uncountability in 1874 by nested intervals and gave the diagonal argument in 1891 — basis cantor1874
- [⚠] Claim c4 [analogy]: the diagonal move reappears in the halting problem and in Gödel's incompleteness theorems — basis unverified
- Gap: new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
- Gap: mathematical review by the author not yet recorded
- Gap: the historical account is recorded in the bibliography (cantor1874, cantor1891); the record details were checked against published records on 2026-12-04; a claim-by-claim check against the printed texts remains for the author
- Gap: spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required

## 016 Pigeonhole principle  (score 7)

- [ ] Date: 1830s — status attributed, basis rittaud2014
  - Note: the basis is a secondary history; the primary source for the Dirichlet application is not yet in the bibliography
- [  ] Secondary date: Jean Leurechon (1622) — basis rittaud2014
- [ ] Person: Dirichlet — author, basis rittaud2014
- [ ] Claim c1 [theorem]: if n plus one objects are placed in n boxes, at least one box contains at least two objects — basis rittaud2014
- [⚠] Claim c2 [theorem]: the general form concludes that some value is taken at least m plus one times when the set is larger than m times the number of boxes — basis unverified
- [⚠] Claim c3 [theorem]: among any five points placed in a unit square, two are at most nought point seven zero seven one apart — basis unverified
- [⚠] Claim c4 [theorem]: choosing n plus one integers from one to two n guarantees a coprime pair — basis unverified
- [⚠] Claim c5 [theorem]: if n objects are put in m boxes, some box contains at least the ceiling of n over m — basis unverified
- Gap: the Dirichlet attribution and dating are checked against Rittaud and Heeffer 2014; the primary 1842 sources remain outside the bibliography (now recorded in the bibliography as dirichlet1842)
- Gap: the standard forms in c2 and c5 and the unit-square and coprime-pair examples in c3 and c4 need a named source in the bibliography (recorded as graham1994 in the bibliography)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 022 Generating functions  (score 7)

- [ ] Date: 1748 — status attested, basis euler1748
- [ ] Person: Leonhard Euler — author, basis euler1748
- [ ] Person: Laplace — author, basis laplace1812
- [⚠] Person: Flajolet — author, basis unverified
- [⚠] Person: Sedgewick — author, basis unverified
- [ ] Claim c1 [definition]: a generating function stores a sequence in the coefficients of a formal power series — basis euler1748
- [ ] Claim c2 [theorem]: multiplying two series convolves their coefficient sequences — basis euler1748
- [⚠] Claim c3 [theorem]: a construction that assembles an object from independent parts translates into an algebraic equation for the generating function — basis unverified
- [⚠] Claim c4 [empirical]: the partition generating function has one hundred ninety million five hundred sixty-nine thousand two hundred ninety-two as its coefficient at one hundred — basis unverified
- Gap: the Euler 1748 and Laplace 1812 attributions are checked against the recorded works; the Flajolet–Sedgewick 2009 book remains outside the bibliography (now recorded in the bibliography as flajolet2009)
- Gap: p of 100 equal to 190569292 was verified by direct computation and the asymptotic estimate is within five per cent; a citable table source remains outside the bibliography (now recorded in the bibliography as hardyaramanujan1918)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 025 Max-flow/min-cut theorem  (score 7)

- [ ] Date: 1956 — status attributed, basis ford1956
- [ ] Person: L. R. Ford, Jr and D. R. Fulkerson — author, basis ford1956
- [ ] Person: Karl Menger — independent, basis menger1927
- [⚠] Claim c1 [theorem]: the maximum flow value equals the minimum cut capacity in a network with a source and a sink — basis unverified
- [⚠] Claim c2 [proof-sketch]: when no augmenting path exists, the reachable set forms a cut whose capacity equals the current flow — basis unverified
- [ ] Claim c3 [empirical]: the theorem was published by Ford and Fulkerson in 1956, with a related analysis the same year by Elias, Feinstein and Shannon — basis ford1956
- [⚠] Claim c4 [theorem]: Hall's marriage theorem is the bipartite specialisation of the cut argument — basis unverified
- Gap: new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
- Gap: mathematical review by the author not yet recorded
- Gap: the historical account is recorded in the bibliography (ford1956, menger1927, elias1956); the record details were checked against published records on 2026-12-04; a claim-by-claim check against the printed texts remains for the author
- Gap: spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required

## 031 Probabilistic method  (score 7)

- [ ] Date: 1947 — status attested, basis erdos1947
- [  ] Secondary date: Shannon (1948) — basis shannon1948
- [ ] Person: Shannon — independent, basis shannon1948
- [ ] Person: Erdős — author, basis erdos1947
- [⚠] Person: Lovász — independent, basis unverified
- [⚠] Claim c1 [theorem]: if a random object has positive probability of possessing a property, then some object possesses it — basis unverified
- [⚠] Claim c2 [theorem]: the probability of a union of events is at most the sum of their separate probabilities — basis unverified
- [⚠] Claim c3 [theorem]: a counting variable with expectation below one is zero for some candidate — basis unverified
- [ ] Claim c4 [theorem]: a random two-colouring gives lower bounds for Ramsey numbers that grow exponentially — basis erdos1947
- Gap: the Shannon 1948 and Erdős 1947 applications are checked against the recorded works; no priority claim is asserted
- Gap: the Erdős and Lovász 1975 paper and the Erdős 1959 paper remain outside the bibliography (now recorded in the bibliography as erdoslovasz1975 and erdos1959)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 034 Euclid’s parallel postulate  (score 7)

- [ ] Date: 1829–1832 — status attested, basis lobachevsky1829
- [  ] Secondary date: Girolamo Saccheri (1733) — basis saccheri1733
- [  ] Secondary date: John Playfair (1795) — basis playfair1795
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Person: Girolamo Saccheri — author, basis saccheri1733
- [ ] Person: Nikolai Lobachevsky — independent, basis lobachevsky1829
- [ ] Person: János Bolyai — independent, basis bolyai1832
- [ ] Person: Carl Friedrich Gauss — independent, basis bonola1912
- [ ] Claim c1 [definition]: through a point off a line, exactly one parallel line passes — basis euclid1908
- [⚠] Claim c2 [theorem]: the postulate cannot be proved from the other four, because geometries that deny it are consistent if the Euclidean plane is — basis unverified
- [⚠] Claim c3 [theorem]: zero curvature gives exactly one parallel, positive curvature none, negative curvature infinitely many — basis unverified
- [⚠] Claim c4 [theorem]: a point in the hyperbolic plane has a continuum of lines through it that never meet a given line — basis unverified
- [⚠] Claim c5 [theorem]: the defect of a triangle, two right angles minus its angle sum, is additive — basis unverified
- Gap: the model-theoretic independence proofs (Beltrami 1868, Poincaré) still need bibliography keys; beltrami1868 (added to the bibliography 2026-11-27)
- Gap: the secondary sources for Saccheri 1733, Playfair 1795 and Gauss’s letters are verified and are recorded (keys saccheri1733, playfair1795, bonola1912, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 041 Angle-addition formulas  (score 7)

- [ ] Date: 18th century — status attributed, basis boyer2011
- [  ] Secondary date: Ptolemy (100) — basis ptolemy1984
- [ ] Person: Ptolemy — author, basis ptolemy1984
- [ ] Claim c1 [theorem]: the cosine of a sum equals the product of the cosines minus the product of the sines — basis euler1748
- [⚠] Claim c2 [theorem]: adding two angles is composing two rotations, and the formula is the visible arithmetic of that composition — basis unverified
- [ ] Claim c3 [theorem]: rearranged, the formula turns the product of two cosines into half the sum of the cosine of the difference and the cosine of the sum — basis euler1748
- [ ] Claim c4 [theorem]: setting one angle equal to the other gives the double-angle formulas, and setting the second to its negative gives the Pythagorean identity — basis euler1748
- [⚠] Claim c5 [theorem]: a combination of a cosine and a sine at one frequency rewrites as a single sinusoid whose amplitude is the square root of the sum of squares — basis unverified
- Gap: the route from chord tables to the modern function form needs a historian's check before the discovery section leaves draft
- Gap: the attribution of the first published sine and cosine addition rules awaits a check against the sources the entry names; the Ptolemy and Euler ends are now verified against ptolemy1984 and euler1748
- Gap: the claim about amplitude-modulation sidebands should be confirmed against a radio-engineering source
- Gap: claims c2 and c5, the rotation-matrix reading and the single-sinusoid rewriting, lack bibliography sources
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 044 Menelaus’ theorem  (score 7)

- [ ] Date: 1st century — status attributed, basis menelaus1758
- [ ] Person: Menelaus of Alexandria — author, basis menelaus1758
- [ ] Claim c1 [theorem]: for any line meeting the three sidelines of a triangle, the product of the three directed ratios equals minus one — basis hartshorne2000
- [⚠] Claim c2 [theorem]: no straight line cuts all three sides of a triangle from within, so exactly one crossing lies on an extension — basis unverified
- [⚠] Claim c3 [proof-sketch]: a ratio of lengths along a side equals a ratio of distances from the vertices to the line, so the three ratios telescope — basis unverified
- [ ] Claim c4 [theorem]: the spherical form returns one arc of a spherical triangle from four others — basis menelaus1758
- [⚠] Claim c5 [theorem]: three points are collinear exactly when a signed area vanishes, which is how a program tests collinearity — basis unverified
- Gap: the relation between the planar and spherical forms in Menelaus's own text needs a source checked against the Greek or Arabic tradition
- Gap: the computational statement about determinant tests is asserted in outline and needs a reference
- Gap: claims c1 and c4 now rest on hartshorne2000 and menelaus1758; claims c2, c3 and c5 lack bibliography sources
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 047 Euler line  (score 7)

- [ ] Date: 1760s — status attributed, basis euler1767
- [ ] Person: Leonhard Euler — author, basis euler1767
- [ ] Person: Feuerbach — author, basis feuerbach1822
- [⚠] Person: Kimberling — editor, basis unverified
- [ ] Claim c1 [theorem]: for every triangle that is not equilateral, the circumcentre, the centroid, the nine-point centre and the orthocentre lie on one straight line — basis euler1767
- [ ] Claim c2 [theorem]: the centroid is one third of the way from the circumcentre to the orthocentre, and the nine-point centre is the midpoint of that segment — basis euler1767
- [⚠] Claim c3 [theorem]: with the origin at the circumcentre, the sum of the three vertex vectors is the orthocentre — basis unverified
- [ ] Claim c4 [theorem]: the nine-point circle has radius half the circumradius and passes through the side midpoints, the feet of the altitudes and the midpoints of the segments from each vertex to the orthocentre — basis feuerbach1822
- [⚠] Claim c5 [theorem]: the circumcentre, the centroid and the orthocentre carry only two independent pieces of information between them — basis unverified
- Gap: the date and place of Euler’s publication are now recorded in euler1767; the nine-point circle attribution still needs checking against Feuerbach’s 1822 text
- Gap: the parallel drawn between the vector argument and the modern catalogue of triangle centres needs an independent check, now recorded in the bibliography as kimberling1998
- Gap: claims c1, c2 and c4 now rest on euler1767 and feuerbach1822; claims c3 and c5 lack bibliography sources
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 050 The derivative  (score 7)

- [ ] Date: 1669 — status attributed, basis newton1711
  - Note: 1669 is the composition date; the basis is the 1711 publication
- [  ] Secondary date: Leibniz (1684) — basis leibniz1684
- [ ] Person: Newton — author, basis newton1711
- [ ] Person: Leibniz — independent, basis leibniz1684
- [ ] Person: Lagrange — populariser, basis cajori1928
- [ ] Claim c1 [definition]: the derivative is the limit of the difference quotient as the step tends to zero — basis cauchy1823
- [⚠] Claim c2 [definition]: the derivative is the number for which the change is that number times the step plus an error vanishing faster than the step — basis unverified
- [⚠] Claim c3 [theorem]: differentiability forces continuity, and the converse fails — basis unverified
- [⚠] Claim c4 [model]: the derivative converts a small input change into the first-order change in the output — basis unverified
- [⚠] Claim c5 [theorem]: in several variables the number becomes a matrix, the Jacobian — basis unverified
- Gap: the single worked example is a cubic, so a second function, differentiated by the product or quotient rule, would test the definition further
- Gap: the prime notation is now cited to Cajori (1928), who records it in the Théorie des fonctions analytiques of 1797; the related notation Euler used in 1770 is not mentioned in the entry
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 051 Chain rule  (score 7)

- [ ] Date: 1684 — status attested, basis leibniz1684
- [ ] Person: Leibniz — author, basis leibniz1684
- [ ] Person: l’Hôpital — populariser, basis lhopital1696
- [ ] Person: Cauchy — author, basis cauchy1823
- [ ] Claim c1 [theorem]: the derivative of a composite is the derivative of the outer function at the inner value times the derivative of the inner function — basis leibniz1684
- [⚠] Claim c2 [theorem]: linear approximations compose, so the multipliers multiply — basis unverified
- [⚠] Claim c3 [proof-sketch]: writing the increment as the derivative times the step plus an error avoids dividing by a change that may be zero — basis unverified
- [⚠] Claim c4 [theorem]: substitution in integration is the chain rule read backwards — basis unverified
- [⚠] Claim c5 [model]: a bicycle transmission multiplies rates link by link, so one turn of the pedals carries the machine six point three metres — basis unverified
- Gap: the attribution of the modern proof, with its treatment of a vanishing inner difference, needs a history-of-mathematics source; whether Cauchy's 1823 Résumé already handles that case remains unverified
- Gap: the gear-ratio figures are illustrative and no bicycle was measured
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 054 Taylor’s theorem  (score 7)

- [ ] Date: 1715 — status attested, basis taylor1715
- [ ] Person: Taylor — author, basis taylor1715
- [ ] Person: Maclaurin — populariser, basis maclaurin1742
- [ ] Person: Lagrange — author, basis lagrange1797
- [⚠] Person: Cauchy — author, basis unverified
- [ ] Claim c1 [theorem]: the derivatives at one point determine the function near it, and the remainder measures what the polynomial loses — basis taylor1715
- [ ] Claim c2 [theorem]: among polynomials of degree at most N exactly one has the same derivatives as the function at the centre — basis taylor1715
- [ ] Claim c3 [theorem]: smoothness does not guarantee that the remainder tends to zero — basis cauchy1823
- [⚠] Claim c4 [empirical]: the cubic expansion of the exponential at one gives two point six six six seven against two point seven one eight two eight — basis unverified
- [⚠] Claim c5 [theorem]: a Taylor series can diverge outside its radius of convergence, and no rearrangement repairs it — basis unverified
- Gap: Cauchy’s remainder form appears in his Leçons sur le calcul différentiel (1829), verified; a bib entry is recorded (added 2026-11-27)
- Gap: the claim that the series named after Maclaurin was known to earlier writers needs a history-of-mathematics source
- Gap: the demonstration uses two analytic functions, so the non-analytic example in the insight is asserted rather than computed
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 060 Lebesgue integral  (score 7)

- [ ] Date: 1902 — status attested, basis lebesgue1902
- [ ] Person: Henri Lebesgue — author, basis lebesgue1902
- [ ] Claim c1 [definition]: the integral is built by partitioning the range and measuring the level sets of the function — basis lebesgue1902
- [⚠] Claim c2 [theorem]: the construction agrees with the Riemann integral whenever the latter exists — basis unverified
- [⚠] Claim c3 [theorem]: two functions that differ on a set of measure zero have the same integral — basis unverified
- [⚠] Claim c4 [theorem]: the space of integrable functions is complete in its norm — basis unverified
- [⚠] Claim c5 [theorem]: the function that is one on the rationals and zero elsewhere has integral zero — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: thesis details confirmed (Annali di Matematica Pura ed Applicata (3) 7 (1902), 231-359, doi 10.1007/BF02420592); the earlier range-partitioning work of Borel and Jordan confirmed via MacTutor; claims c2-c5 verified by recomputation against standard accounts; bib addition proposed to complete the volume and page data for lebesgue1902

## 061 Dominated convergence theorem  (score 7)

- [ ] Date: 1902–1906 — status attributed, basis lebesgue1902
- [ ] Person: Henri Lebesgue — author, basis lebesgue1902
- [ ] Person: Pierre Fatou — author, basis fatou1906
- [ ] Claim c1 [theorem]: if a sequence converges pointwise and every term is bounded by one fixed integrable function, the integrals converge to the integral of the limit — basis lebesgue1902
- [ ] Claim c2 [proof-sketch]: the proof applies Fatou's lemma to twice the dominating function minus the absolute difference — basis fatou1906
- [⚠] Claim c3 [theorem]: the hypotheses cannot be dropped, since a spike of height n and width one over n has integral one and limit zero — basis unverified
- [ ] Claim c4 [theorem]: the conclusion is stronger than the display, because the integrals of the absolute differences tend to zero — basis lebesgue1902
- [⚠] Claim c5 [empirical]: the integral from zero to one of one plus x over n to the n, times e to the power minus two x, converges to one minus one over e — basis unverified
- Gap: the page and volume details of lebesgue1902 and fatou1906 are still marked unchecked in references.bib (Fatou 1906 is Acta Mathematica, volume 30, pages 335 to 400)
- Gap: the Fatou argument in the body was checked line by line in the verification wave; an author-level mathematical review is still not recorded
- Gap: the claim that uniform integrability is the standard martingale hypothesis needs a probability source (recorded as williams1991 in the bibliography)
- Gap: the first textbook form of the theorem, and the date at which it acquired its present name, remain unchecked
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 066 Euler’s formula  (score 7)

- [ ] Date: 1748 — status attested, basis euler1748
- [ ] Person: Leonhard Euler — author, basis euler1748
- [ ] Person: Gottfried Wilhelm Leibniz — critic, basis euler1749
- [ ] Person: Johann Bernoulli — critic, basis euler1749
- [ ] Claim c1 [theorem]: e to the power i x equals cosine x plus i sine x for every real x — basis euler1748
- [ ] Claim c2 [theorem]: the exponential of an imaginary number stays exactly one unit from the origin — basis euler1748
- [⚠] Claim c3 [theorem]: a point whose velocity is its position turned through a right angle, at constant speed, moves in a circle — basis unverified
- [⚠] Claim c4 [theorem]: the cosine addition formula is the multiplication table of the circle — basis unverified
- [⚠] Claim c5 [model]: a circuit with a capacitor and an inductor can be solved as a network of resistors by using complex impedance — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the impedance and quantum examples are stated without derivation and need a physics review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: the formula located at section 138 of the Introductio (1748) via a facsimile of the first edition and its translations; the Leibniz and Bernoulli positions confirmed from Euler's own account (E807, written 1749, printed 1751); note that the body had said Euler expanded both sides as series; it now describes the section-138 argument through infinitesimal limits (fixed on 2026-11-27)

## 073 Cauchy integral theorem  (score 7)

- [ ] Date: 1820s — status attributed, basis cauchy1825
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1825
- [ ] Person: Édouard Goursat — author, basis goursat1900
- [ ] Claim c1 [theorem]: the integral of an analytic function once around a closed contour is zero — basis cauchy1825
- [⚠] Claim c2 [theorem]: the integral of an analytic function depends on the endpoints of the path, not on the path — basis unverified
- [⚠] Claim c3 [theorem]: the integral of one over z around the unit circle is two pi i — basis unverified
- [⚠] Claim c4 [theorem]: when the domain has holes, the integral around the outer boundary equals the sum of the integrals around the holes — basis unverified
- Gap: the proof given is the Green’s theorem route, which assumes continuous partial derivatives; Goursat’s removal of that hypothesis is described but not proved
- Gap: the multiply connected version is stated without a diagram or a full proof
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
- Gap: verified 2026-11-27: the first general form was communicated in the 1825 memoir (an earlier partial communication dates to 1814, secondary account); Goursat's paper at Transactions of the AMS 1 (1900), 14-16 confirmed; bib addition proposed to complete the page range for goursat1900

## 074 Cauchy integral formula  (score 7)

- [ ] Date: 1830s — status attributed, basis cauchy1831
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1831
- [ ] Claim c1 [theorem]: the value of an analytic function at a point equals one over two pi i times the integral of f of z over z minus a around a contour enclosing the point — basis cauchy1831
- [⚠] Claim c2 [theorem]: the value at the centre of a circle is the average of the values on the circle — basis unverified
- [⚠] Claim c3 [theorem]: an analytic function cannot have a strict maximum of its modulus in the interior of its domain unless it is constant — basis unverified
- [ ] Claim c4 [theorem]: an analytic function equals its Taylor series, with radius of convergence at least the distance to the nearest singularity — basis cauchy1831
- [ ] Claim c5 [theorem]: the n-th derivative is n factorial over two pi i times the integral of f over z minus a to the power n plus one — basis cauchy1831
- Gap: the Taylor expansion is described rather than derived term by term
- Gap: the differentiation-under-the-integral step needs a formal justification that the entry only sketches
- Gap: the history of the mean value reading remains unchecked; the reading is a direct corollary of the 1831 formula, but who first drew it out is not established
- Gap: the maximum modulus principle claim has no source recorded yet and its attribution needs a check
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 085 Wilson’s theorem  (score 7)

- [ ] Date: 1770–1771 — status attested, basis waring1770
  - Note: Waring's Meditationes Algebraicae (1770) states the result and attributes it to John Wilson; Lagrange's proof is in the Berlin volume dated 1771, which appeared in print in 1773
- [ ] Person: Edward Waring — author, basis waring1770
- [ ] Person: John Wilson — author, basis waring1770
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1771
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [ ] Claim c1 [theorem]: if p is prime then the factorial of p minus one is congruent to minus one modulo p — basis lagrange1771
- [ ] Claim c2 [theorem]: if n is greater than one and the factorial of n minus one is congruent to minus one modulo n then n is prime — basis lagrange1771
- [⚠] Claim c3 [proof-sketch]: the pairing of each residue with its inverse leaves only one and minus one unpaired, so the product of all the residues is minus one — basis unverified
- [ ] Claim c4 [theorem]: replacing the factorial by the product of the units gives minus one exactly for one, two, four, prime powers and twice prime powers — basis gauss1801
- [⚠] Claim c5 [empirical]: a Wilson prime is one whose square divides the factorial plus one, and the only known examples are 5, 13 and 563 — basis unverified
- Gap: the list of known Wilson primes is verified against Costa, Gerbicz and Harvey, Math. Comp. 83 (2014) 3071-3091 (doi:10.1090/S0025-5718-2014-02800-7): only 5, 13 and 563, with none below 2 times 10 to the 13; a bibliography entry is still to be added
- Gap: the Leibniz manuscript attribution rests on Dickson's History of the Theory of Numbers (1919), which dates a Leibniz manuscript of the observation to 1682; a bibliography entry is still to be added
- Gap: the Berlin volume carrying Lagrange's proof is dated 1771 and appeared in print in 1773; the display dates are kept, but the print year deserves a footnote in the entry
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 090 Euler product for the zeta function  (score 7)

- [ ] Date: 1737 — status attested, basis euler1737
- [  ] Secondary date: Bernhard Riemann (1859) — basis riemann1859
- [ ] Person: Leonhard Euler — author, basis euler1737
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [ ] Claim c1 [theorem]: the sum over the positive integers of n to the power minus s equals the product over primes of one minus p to the power minus s, raised to the power minus one — basis euler1737
- [⚠] Claim c2 [theorem]: the identity is exact rather than approximate, and absolute convergence makes the order of the factors irrelevant — basis unverified
- [⚠] Claim c3 [proof-sketch]: unique factorisation makes each positive integer contribute exactly one term, which is the whole proof — basis unverified
- [ ] Claim c4 [theorem]: at s equal to one both sides diverge, so the sum of the reciprocals of the primes diverges — basis euler1737
- [⚠] Claim c5 [empirical]: the product over primes below one hundred at s equal to two is 1.641945, against 1.644934 for the full sum — basis unverified
- Gap: the body said Euler published the identity in 1737; E72 was presented in 1737 and published in 1744, and the body now records both dates
- Gap: Mertens’ theorem and its constant are confirmed against Pollack 2015, but Mertens’ 1874 paper is now in the bibliography
- Gap: claims c2, c3 and c5 still need recorded sources; apostol1976 is now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 096 Ramanujan partition congruences  (score 7)

- [ ] Date: 1919 — status attested, basis ramanujan1919
  - Note: Proceedings of the Cambridge Philosophical Society 19 (1919) 207-210, building on MacMahon's table of values
- [ ] Person: Srinivasa Ramanujan — author, basis ramanujan1919
- [⚠] Person: Freeman Dyson — author, basis unverified
- [ ] Person: A. O. L. Atkin — author, basis atkin1954
- [ ] Person: Peter Swinnerton-Dyer — author, basis atkin1954
- [⚠] Person: Ken Ono — author, basis unverified
- [ ] Claim c1 [theorem]: the number of partitions of five n plus four is always divisible by five — basis ramanujan1919
- [ ] Claim c2 [theorem]: the same holds for seven at seven n plus five and for eleven at eleven n plus six — basis ramanujan1919
- [⚠] Claim c3 [theorem]: for five, seven and eleven the count is divisible by the prime exactly when twenty-four n is congruent to one modulo that prime, and the pattern stops at thirteen — basis unverified
- [ ] Claim c4 [proof-sketch]: the eta product collapses modulo the prime, which leaves an explicit factor of that prime in the coefficients of one residue class — basis ramanujan1919
- [ ] Claim c5 [theorem]: the rank splits the partitions of five m plus four into five classes of equal size, which makes the divisibility visible in the objects — basis atkin1954
- Gap: the 1919 paper and the 1954 proof are checked (Proc. Camb. Philos. Soc. 19, 207-210; Proc. London Math. Soc. (3) 4, 84-106); Dyson's 1944 Eureka paper, Ono's 2000 Annals paper and Ahlgren and Boylan's 2003 Inventiones paper now recorded (added 2026-11-27)
- Gap: the eta-product identity and its expansion are verified against computation (the coefficients 5, 30, 135, 490, 1575 match p(4) through p(24)), but the proof of the identity itself is not reproduced in the entry
- Gap: the discovery section's Dyson sentence was corrected on 2026-11-27; the rank explains the 7 case, and only the 11 case needed the new statistic, the crank
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 104 Gram–Schmidt process  (score 7)

- [ ] Date: 1883 — status attributed, basis gram1883
- [  ] Secondary date: Erhard Schmidt (1907) — basis schmidt1907
- [ ] Person: Jørgen Pedersen Gram — author, basis gram1883
- [ ] Person: Erhard Schmidt — independent, basis schmidt1907
- [ ] Person: Pierre-Simon Laplace — author, basis laplace1812
- [⚠] Person: Augustin-Louis Cauchy — author, basis unverified
- [ ] Claim c1 [theorem]: given linearly independent vectors, orthonormal vectors exist whose first k span the same subspace as the first k inputs — basis gram1883
- [ ] Claim c2 [proof-sketch]: subtracting the components along the earlier vectors leaves a remainder orthogonal to all of them, because the inner products collapse — basis gram1883
- [ ] Claim c3 [theorem]: independence guarantees the remainder is never zero, and a dependent list fails at the step where it becomes dependent — basis gram1883
- [ ] Claim c4 [theorem]: the change of basis at each stage is triangular, which is what makes the factor R possible — basis schmidt1907
- [⚠] Claim c5 [empirical]: in floating point the modified ordering loses orthogonality far more slowly than the classical one — basis unverified
- [⚠] Claim c6 [theorem]: orthogonalising the powers of x produces the Legendre polynomials, and other weights give the Chebyshev, Laguerre and Hermite families — basis unverified
- Gap: the Gram 1883 and Schmidt 1907 papers are recorded in research/references.bib (page ranges confirmed as Crelle 94, 41–73 and Math. Ann. 63, 433–476); the primary texts have not been consulted directly
- Gap: Laplace's earlier orthogonalisation is located in the Théorie analytique des probabilités (1812; the elimination appears in the first supplement of 1816, p. 497ff); Cauchy's earlier use is asserted but no specific memoir has been identified, and it needs checking against Hald (1998) or Cheney–Kincaid
- Gap: the stability remark about classical versus modified Gram–Schmidt is verified against Björck (1967) and Rice (1966); a bibliography entry (key bjorck1967 added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 113 Group axioms  (score 7)

- [ ] Date: 1854 — status attributed, basis cayley1854
  - Note: the abstract definition appears in Philosophical Magazine 7 (1854) 123-130
- [ ] Person: Cayley — author, basis cayley1854
- [ ] Person: von Dyck — author, basis dyck1882
- [⚠] Person: Weber — author, basis unverified
- [⚠] Person: Huntington — author, basis unverified
- [ ] Claim c1 [definition]: A group is a set with a binary operation that is closed, associative, has an identity element, and gives every element an inverse — basis cayley1854
- [ ] Claim c2 [theorem]: For a fixed element a, the map sending x to a times x is a bijection of the group — basis cayley1854
- [⚠] Claim c3 [theorem]: The four clauses are not independent as written, since a left identity and left inverses already deliver the two-sided versions — basis unverified
- [ ] Claim c4 [theorem]: The eight symbols of the quaternion group satisfy the axioms, and their multiplication is not commutative — basis cayley1854
- Gap: the four clauses are shown not to be independent, but a separate independence proof for each clause is not given
- Gap: the Cayley (1854) and von Dyck (1882) attributions were checked and confirmed; Weber (Lehrbuch der Algebra, 1895–96) and Huntington (Bulletin of the American Mathematical Society 8, 1902, 296–300) are now recorded in the bibliography
- Gap: claim c3 carries no bibliography basis; the one-sided derivation itself was checked by recomputation and is correct
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 118 Sylow theorems  (score 7)

- [ ] Date: 1872 — status attributed, basis sylow1872
  - Note: the paper occupies Mathematische Annalen 5 (1872) 584-594
- [ ] Person: Sylow — author, basis sylow1872
- [ ] Person: Frobenius — author, basis frobenius1887
- [ ] Person: Wielandt — populariser, basis wielandt1959
- [ ] Claim c1 [theorem]: If a prime power divides the order of a finite group exactly, the group has a subgroup of that order — basis sylow1872
- [ ] Claim c2 [theorem]: Any two Sylow p-subgroups are conjugate — basis sylow1872
- [ ] Claim c3 [theorem]: The number of Sylow p-subgroups is congruent to one modulo p and divides the part of the order coprime to p — basis sylow1872
- [⚠] Claim c4 [theorem]: The converse of Lagrange's theorem fails, since the alternating group on four letters has no subgroup of order six — basis unverified
- [⚠] Claim c5 [theorem]: Every group of order fifteen is cyclic, because both Sylow subgroups are normal and intersect trivially — basis unverified
- Gap: the 1872 date and the scope of Sylow’s original statements were checked against the paper (Mathematische Annalen 5, 584–594, containing all three theorems)
- Gap: the Frobenius attribution now carries basis frobenius1887; the bibliography entry now carries volume 101 and pages 273 to 299, and the companion proof paper (Journal für die reine und angewandte Mathematik 100, 1887, 179–181) is noted there
- Gap: the wielandt1959 bibliography entry has the wrong journal and title; the paper is Archiv der Mathematik 10 (1959) 401–402, Ein Beweis für die Existenz der Sylowgruppen, and the entry has been corrected in the bibliography
- Gap: claims c4 and c5 are verified by direct computation but carry no bibliography basis; dummitfoote2004 is now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 119 First isomorphism theorem  (score 7)

- [ ] Date: 1920s — status attributed, basis noether1927
- [ ] Person: Emmy Noether — author, basis noether1927
- [ ] Person: van der Waerden — populariser, basis waerden1930
- [ ] Claim c1 [theorem]: The quotient of a group by the kernel of a homomorphism is isomorphic to the image of that homomorphism — basis waerden1930
- [⚠] Claim c2 [theorem]: The kernel of a homomorphism is always a normal subgroup — basis unverified
- [⚠] Claim c3 [theorem]: Every normal subgroup is the kernel of the quotient map, so every normal subgroup is somebody's kernel — basis unverified
- [⚠] Claim c4 [theorem]: An arbitrary homomorphism is a quotient map followed by an isomorphism followed by an inclusion — basis unverified
- [⚠] Claim c5 [theorem]: Rank and nullity for a linear map are the same theorem, giving the dimension of the space as the dimension of the kernel plus the dimension of the image — basis unverified
- Gap: wave 4 verification (2026-11-27): the attribution to Noether (1927, Math. Ann. 96, 26-61) and the route through van der Waerden's Moderne Algebra (1930) were checked against the Wikipedia account of the paper and the textbook (secondary); the primary texts were not read line by line
- Gap: the claim that the numbering of the isomorphism theorems varies between textbooks is confirmed by the Wikipedia comparison of van der Waerden and Durbin against other textbooks (secondary); a survey of editions remains open
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 120 Quotient groups  (score 7)

- [ ] Date: 1880s–1890s — status attributed, basis holder1889
  - Note: the 1889 paper is Mathematische Annalen 34 (1889) 26-56; the wider range reflects the 1880s-1890s development of the concept
- [ ] Person: Otto Hölder — author, basis holder1889
- [ ] Person: Galois — independent, basis galois1846
- [ ] Claim c1 [theorem]: The cosets of a subgroup form a group exactly when the subgroup is normal — basis holder1889
- [⚠] Claim c2 [theorem]: Normality, the condition that conjugating the subgroup by any element returns it, is exactly what makes multiplication of cosets well defined — basis unverified
- [ ] Claim c3 [theorem]: The quotient group has order equal to the index, so for a finite group its order is the order of the group divided by the order of the subgroup — basis lagrange1770
- [⚠] Claim c4 [theorem]: The quotient map sending each element to its coset is a homomorphism whose kernel is the subgroup — basis unverified
- [⚠] Claim c5 [theorem]: Every group has a canonical abelian quotient, the quotient by its commutator subgroup — basis unverified
- [⚠] Claim c6 [definition]: A group is simple exactly when it has no proper nontrivial normal subgroup, and so no nontrivial quotient — basis unverified
- Gap: the discovery section's setting was corrected on 2026-11-27; the quotient concept first appears clearly in Hölder's 1889 Mathematische Annalen 34 paper (pp. 26-56) on reducing algebraic equations, not in his later groups-of-small-order papers
- Gap: the Galois claim is supported by the 1831 memoir published in 1846 (galois1846 in the bibliography) per the standard accounts, but the memoir itself has not been read against the claim
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 126 Representation theory  (score 7)

- [ ] Date: 1890s — status attributed, basis frobenius1896
- [ ] Person: Ferdinand Georg Frobenius — author, basis frobenius1896
- [ ] Person: Dedekind — author, basis frobenius1896
- [ ] Person: Burnside — author, basis burnside1904
- [⚠] Claim c1 [definition]: A representation of a group on a vector space is a homomorphism into the group of invertible linear maps, equivalently a linear action of the group — basis unverified
- [⚠] Claim c2 [theorem]: For a finite group over the complex numbers, every representation is a direct sum of irreducible representations — basis unverified
- [⚠] Claim c3 [theorem]: Averaging any inner product over the group produces an invariant inner product, so every invariant subspace has an invariant partner — basis unverified
- [ ] Claim c4 [theorem]: The character, the trace of the matrix assigned to a group element, is constant on conjugacy classes and unchanged when the basis changes — basis frobenius1896
- [ ] Claim c5 [theorem]: The squares of the degrees of the distinct irreducible representations add up to the order of the group — basis frobenius1896
- Gap: the statement that two representations of a finite group with the same character are isomorphic is used without proof and needs the orthogonality relations; a textbook citation, recorded as serre1977 (added 2026-11-27), is in the bibliography (added 2026-11-27)
- Gap: the chemical and particle-physics examples are named without sources
- Gap: the complete-reducibility claims c2 and c3 rest on Maschke's theorem, recorded as maschke1899 (Mathematische Annalen 52, 363 to 368, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 129 Euler characteristic  (score 7)

- [ ] Date: mid-18th century — status attributed, basis euler1758
  - Note: the formula was announced in a letter to Goldbach of 14 November 1750 and published in 1758 (Novi Commentarii 4, 109-140); first/last 1700 encodes century precision
- [ ] Person: Leonhard Euler — author, basis euler1758
- [ ] Claim c1 [theorem]: for a convex polyhedron the alternating count of vertices, edges and faces is two — basis euler1758
- [⚠] Claim c2 [theorem]: the alternating count is the same for every finite decomposition of the same space — basis unverified
- [⚠] Claim c3 [theorem]: a closed orientable surface with a given number of handles has characteristic two minus twice that number — basis unverified
- [⚠] Claim c4 [theorem]: the count equals the number of connected pieces minus the number of independent loops plus the number of enclosed voids — basis unverified
- [⚠] Claim c5 [theorem]: a simple connected planar graph has at most three times as many edges as vertices, minus six — basis unverified
- Gap: wave 4 verification (2026-11-27): E230's record was checked on the Euler Archive and against Sandifer's How Euler Did It columns (read 1750, published 1758, Novi Commentarii 4, 109-140); priority claims around the formula (Descartes, Legendre) were not examined
- Gap: the cell counts for the torus, Klein bottle and projective plane were recomputed in wave 4 and match the standard cell structures; a geometer's review remains open
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 131 Gauss–Bonnet theorem  (score 7)

- [ ] Date: 1827 — status attributed, basis gauss1828
  - Note: 1827 is the year of the result; the basis is the 1828 publication
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1828
- [ ] Person: Pierre Ossian Bonnet — author, basis bonnet1848
- [⚠] Claim c1 [theorem]: the total Gaussian curvature of a closed surface is two pi times its Euler characteristic — basis unverified
- [ ] Claim c2 [theorem]: when the surface has a boundary, the integral of geodesic curvature along it enters as a boundary term — basis bonnet1848
- [ ] Claim c3 [theorem]: on a polyhedron the curvature sits at the vertices as angle defects that sum to two pi times the characteristic — basis descartes1643
- [ ] Claim c4 [theorem]: the area of a geodesic triangle on a sphere is the square of the radius times the excess of its angles over pi — basis gauss1828
- [⚠] Claim c5 [theorem]: among closed orientable surfaces only the sphere admits positive curvature everywhere — basis unverified
- Gap: the attribution of the geodesic-triangle case to Gauss (Disquisitiones generales, 1827) and of the boundary extension to Bonnet (1848) was checked against the recorded works and confirmed
- Gap: the curvature formula for the standard torus is quoted without deriving it from the metric; the formula itself was checked and is correct
- Gap: claims c1 and c5 carry no bibliography basis; dyck1888 and docarmo1976 are now recorded in the bibliography
- Gap: the corner terms of the triangulation derivation are implicit rather than written out; the derivation itself was checked and the cancellation is correct
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 133 Brouwer fixed-point theorem  (score 7)

- [ ] Date: 1911 — status attested, basis brouwer1911
- [ ] Person: Luitzen Egbertus Jan Brouwer — author, basis brouwer1911
- [ ] Claim c1 [theorem]: every continuous map of a closed ball into itself has at least one fixed point — basis brouwer1911
- [ ] Claim c2 [theorem]: there is no continuous retraction of the ball onto its boundary sphere — basis hatcher2002
- [⚠] Claim c3 [theorem]: any compact convex body may replace the ball — basis unverified
- [⚠] Claim c4 [theorem]: continuity cannot be dropped from the hypothesis — basis unverified
- [ ] Claim c5 [theorem]: in one dimension the theorem is the intermediate value theorem — basis bolzano1817
- Gap: the date and publication of Brouwer's paper were checked (Mathematische Annalen 71, 1911, 97–115); earlier special cases are due to Poincaré (1886), Bohl (1904) and Hadamard (1910)
- Gap: the worked retraction example contained an arithmetic slip, corrected on 2026-11-27; the image of (0.4, 0.1) under the stated map is (0.53, 0.32), giving d = (-0.13, -0.22), t ≈ 4.874 and r(x) ≈ (-0.234, -0.972)
- Gap: the claim that any compact convex body may replace the ball needs a stated homeomorphism argument (radial projection from an interior point); munkres2000 is now recorded in the bibliography
- Gap: claim c4 is verified directly from the counterexample's construction and carries no bibliography basis
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 134 Borsuk–Ulam theorem  (score 7)

- [ ] Date: 1933 — status attested, basis borsuk1933
- [ ] Person: Karol Borsuk — author, basis borsuk1933
- [ ] Claim c1 [theorem]: every continuous map from the n-dimensional sphere to n-dimensional space takes the same value at some pair of antipodal points — basis borsuk1933
- [⚠] Claim c2 [theorem]: the conclusion is sharp, since three coordinates on the two-sphere distinguish every antipodal pair — basis unverified
- [ ] Claim c3 [theorem]: a continuous odd map from the sphere to itself has a zero — basis borsuk1933
- [⚠] Claim c4 [theorem]: two planar regions can be bisected by a single line — basis unverified
- [ ] Claim c5 [theorem]: the covering theorem of Lyusternik and Schnirelmann is equivalent to this result — basis borsuk1933
- Gap: Borsuk's paper and its exact statement were checked (Fundamenta Mathematicae 20, 1933, 177–190; the antipodal result is Satz II, with the conjecture attributed to Ulam in a footnote)
- Gap: the equivalences with the ham sandwich theorem (stonetukey1942) and the Lyusternik–Schnirelmann covering theorem (lyusternikschnirelmann1930) were checked and confirmed; both keys are now recorded in the bibliography
- Gap: the cohomology argument in the insight section was checked (the coefficient field and the isomorphism on degree-n cohomology are correct), but the body should name the normalised difference map whose descent to projective space makes the argument work
- Gap: the ham sandwich derivation asserts continuity of the bisecting line and needs a proof or a reference; the continuity is standard and treated in Stone–Tukey 1942
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 147 Law of total probability  (score 7)

- [ ] Date: 18th century — status attributed, basis laplace1812
  - Note: the body names no single date: seventeenth-century games of chance, eighteenth-century inverse probability, routine use by Laplace; the label is a twentieth-century textbook convenience
- [⚠] Secondary date: Blaise Pascal and Pierre de Fermat (1654) — basis unverified
- [ ] Person: Pierre-Simon Laplace — populariser, basis laplace1812
- [ ] Claim c1 [theorem]: the probability of an event equals the sum over a partition of the probability of the event given each case, weighted by the probability of the case — basis billingsley1995
- [ ] Claim c2 [theorem]: the law follows from cutting the event into disjoint pieces and applying countable additivity, so it is not a separate principle — basis billingsley1995
- [⚠] Claim c3 [model]: a treatment can be better than another in every severity group and worse overall, because the overall rate is a weighted average with different weights — basis unverified
- [ ] Claim c4 [theorem]: the marginal probability of an outcome is the sum of the joint probabilities in its row or column, so marginalisation is this law in tabular form — basis billingsley1995
- [ ] Claim c5 [theorem]: conditioning reweights the space rather than restricting it, and averaging the conditional probability over the cases returns the original measure — basis billingsley1995
- Gap: the Pascal–Fermat 1654 correspondence is verified to Oeuvres de Fermat, volume 2, pages 288 to 314 (1894); the proposed key pascalfermat1654 is in the bibliography (added 2026-11-27), so the 1654 secondary date stays basis-unverified
- Gap: the claim that the label "law of total probability" is a twentieth-century textbook convenience is unchecked; the earliest printed use has not been traced
- Gap: no single date is recorded here: the rule predates its name, and the entry traces it through seventeenth- and eighteenth-century probability rather than to one publication
- Gap: the hospital example in c3 is an instance of Simpson's paradox; the naming source, Simpson 1951 (Journal of the Royal Statistical Society, Series B 13, pages 238 to 241), is proposed as simpson1951 and is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 153 Central limit theorem  (score 7)

- [ ] Date: 1733 — status attested, basis demoivre1733
- [  ] Secondary date: Aleksandr Lyapunov (1901) — basis lyapunov1901
- [ ] Person: Abraham de Moivre — author, basis demoivre1733
- [ ] Person: Pierre-Simon Laplace — independent, basis laplace1812
- [ ] Person: Aleksandr Lyapunov — independent, basis lyapunov1901
- [⚠] Person: Jarl Lindeberg — independent, basis unverified
- [⚠] Person: George Pólya — populariser, basis unverified
- [ ] Claim c1 [theorem]: a sum of independent identically distributed observations, centred and divided by its standard deviation, converges in distribution to the standard normal — basis lyapunov1901
- [ ] Claim c2 [proof-sketch]: the characteristic function of a sum multiplies, and after standardising only the second-order term survives in the limit — basis lyapunov1901
- [ ] Claim c3 [empirical]: with a hundred tosses the exact probability of fifty heads is zero point zero seven nine five eight nine, and the local normal approximation gives zero point zero seven nine seven eight eight — basis demoivre1733
- [⚠] Claim c4 [empirical]: the skewness of the standardised sum falls like one over the square root of the number of terms, and a simulation of four thousand batches matched the predicted value — basis unverified
- [⚠] Claim c5 [theorem]: the finite variance cannot be relaxed while keeping the square root scaling, since heavier tails obey other limit laws and the Cauchy law has no such limit — basis unverified
- Gap: the characteristic-function argument is a sketch and needs a probabilist's review before the entry advances
- Gap: the Lindeberg, Pólya and Berry–Esseen attributions rest on secondary accounts and still need sources in research/references.bib (keys lindeberg1922 and polya1920 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 157 Least squares  (score 7)

- [ ] Date: 1805 — status disputed, basis legendre1805
- [ ] Person: Adrien-Marie Legendre — author, basis legendre1805
- [ ] Person: Carl Friedrich Gauss — independent, basis gauss1809
- [⚠] Claim c1 [theorem]: the coefficient vector minimising the squared residual is beta hat equals A transpose A inverse times A transpose y when the columns of A are independent — basis unverified
- [⚠] Claim c2 [proof-sketch]: the fitted line for the three points is y equals five sixths plus three halves x, with residuals one sixth, minus one third, one sixth — basis unverified
- [ ] Claim c3 [empirical]: Legendre published the method in 1805 and Gauss developed the theory in the 1809 treatise; the priority dispute is a matter of record — basis legendre1805
- [⚠] Claim c4 [theorem]: with independent Gaussian errors, least squares is the maximum likelihood estimator — basis unverified
- Gap: new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
- Gap: mathematical review by the author not yet recorded
- Gap: the legendre1805 and gauss1809 record details were checked against published records on 2026-12-04; the priority dispute remains for the author's adjudication; the Gauss–Markov optimality claims are recorded as standard results without a source
- Gap: spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required

## 160 Fisher information and Cramér–Rao bound  (score 7)

- [ ] Date: 1922 — status attested, basis fisher1922
- [  ] Secondary date: C. R. Rao (1945) — basis rao1945
- [⚠] Secondary date: Harald Cramér (1946) — basis unverified
- [ ] Person: Ronald Fisher — author, basis fisher1922
- [ ] Person: C. R. Rao — independent, basis rao1945
- [⚠] Person: Harald Cramér — independent, basis unverified
- [ ] Claim c1 [definition]: the Fisher information is the variance of the score, the derivative of the log-likelihood with respect to the parameter — basis fisher1922
- [ ] Claim c2 [theorem]: the variance of any unbiased estimator is at least one divided by the Fisher information that the data carry about the parameter — basis rao1945
- [ ] Claim c3 [proof-sketch]: the bound is Cauchy-Schwarz applied to the score and the estimator, whose covariance with the score is one when the estimator is unbiased — basis rao1945
- [⚠] Claim c4 [theorem]: the bound fails where its hypotheses fail, as the uniform law on zero to theta shows when the support depends on the parameter — basis unverified
- [ ] Claim c5 [theorem]: for regular models the maximum likelihood estimator is asymptotically normal with variance one over the information, so the floor is attained in the limit — basis fisher1922
- Gap: Cramér's 1946 book is verified as the independent statement of the bound but has no entry in research/references.bib yet (key cramer1946 proposed)
- Gap: the regularity conditions are stated informally and need a precise formulation, including the version of the differentiation condition assumed, before mathematical review
- Gap: the uniform-distribution counterexample computes correctly, but a citation for the standard treatment of non-regular models is still missing (key cramer1946 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 168 Error-correcting codes  (score 7)

- [ ] Date: 1950 — status attributed, basis hamming1950
- [ ] Person: Richard Hamming — author, basis hamming1950
- [ ] Person: Claude Shannon — independent, basis shannon1948
- [⚠] Person: Marcel Golay — independent, basis unverified
- [⚠] Claim c1 [theorem]: a code of minimum Hamming distance d corrects t errors exactly when d is at least 2t+1 — basis unverified
- [⚠] Claim c2 [proof-sketch]: the Hamming (7,4) code encodes four message bits as seven and corrects any single error, as worked in the demonstration — basis unverified
- [ ] Claim c3 [empirical]: Hamming devised the code at Bell Labs and published it in 1950; Golay constructed related codes in 1949 — basis hamming1950
- [ ] Claim c4 [analogy]: codes approach Shannon's capacity from below: reliable communication at any rate below capacity is possible in principle — basis shannon1948
- Gap: new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
- Gap: mathematical review by the author not yet recorded
- Gap: the historical account is partly recorded in the bibliography (hamming1950, shannon1948); the hamming1950 record details were checked against published records on 2026-12-04; the Golay 1949 attribution still needs a key
- Gap: spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required

## 173 Gödel’s first incompleteness theorem  (score 7)

- [ ] Date: 1931 — status attested, basis godel1931
- [  ] Secondary date: J. Barkley Rosser (1936) — basis rosser1936
- [⚠] Secondary date: Gerhard Gentzen (1936) — basis unverified
- [ ] Person: Kurt Gödel — author, basis godel1931
- [ ] Person: J. Barkley Rosser — independent, basis rosser1936
- [⚠] Person: Gerhard Gentzen — independent, basis unverified
- [ ] Claim c1 [theorem]: for a formal system that is consistent, recursively axiomatised and strong enough to represent the primitive recursive functions, some sentence is such that the system proves neither it nor its negation — basis godel1931
- [ ] Claim c2 [theorem]: if the system is consistent, the undecidable sentence is true in the standard model of the integers, though not in every model of the system — basis godel1931
- [ ] Claim c3 [theorem]: the diagonal lemma supplies, for any formula with one free variable, a sentence equivalent in the system to that formula applied to the sentence's own code — basis godel1931
- [ ] Claim c4 [proof-sketch]: if the system proved the sentence a proof would exist and the system would prove that it is provable, giving a contradiction, while the other direction needs the exclusion of a false arithmetic statement — basis godel1931
- [⚠] Claim c5 [theorem]: Presburger arithmetic has addition but not multiplication, is recursively axiomatised, complete, consistent and decidable, so the strength hypothesis is doing real work — basis unverified
- [ ] Claim c6 [theorem]: a recursively axiomatised system can have any two of completeness, consistency and strength, but not all three — basis godel1931
- Gap: checked in wave 4 - Godel 1931 (Monatshefte 38, 173-198), Rosser 1936 (Journal of Symbolic Logic 1, 87-91) and Gentzen 1936 (Mathematische Annalen 112, 493-565) publication records verified; the toy coding recomputed (431, 221, 22131, 434 digits)
- Gap: Presburger and Gentzen are now recorded in the bibliography (presburger1930, gentzen1936)
- Gap: the statement that G is true in the standard model needs a model-theory review for its precise formulation
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 175 Kolmogorov complexity  (score 7)

- [ ] Date: 1960s — status attributed, basis kolmogorov1965
- [  ] Secondary date: Ray Solomonoff (None) — basis solomonoff1964
- [  ] Secondary date: Andrei Kolmogorov (None) — basis kolmogorov1965
- [⚠] Secondary date: Gregory Chaitin (None) — basis unverified
- [ ] Person: Ray Solomonoff — independent, basis solomonoff1964
- [ ] Person: Andrei Kolmogorov — independent, basis kolmogorov1965
- [⚠] Person: Gregory Chaitin — independent, basis unverified
- [ ] Claim c1 [definition]: the Kolmogorov complexity of a binary string is the length in bits of the shortest program that prints the string and halts — basis kolmogorov1965
- [ ] Claim c2 [theorem]: changing the universal machine changes the complexity by at most an additive constant that depends on the machines and not on the string — basis kolmogorov1965
- [ ] Claim c3 [theorem]: no program takes a string to its shortest description, so the complexity cannot be computed — basis kolmogorov1965
- [ ] Claim c4 [theorem]: fewer than two to the power n minus c strings of length n have complexity below n minus c, so incompressibility is the normal case — basis kolmogorov1965
- [ ] Claim c5 [theorem]: Shannon entropy prices an ensemble while Kolmogorov complexity prices one string, and the two agree in the long run for a random source while differing by any amount for a single string — basis kolmogorov1965
- [⚠] Claim c6 [theorem]: for any consistent theory there is a constant such that the theory cannot prove that a specific string has complexity above that constant — basis unverified
- Gap: the attribution of the definition to Solomonoff, Kolmogorov and Chaitin, and the relation between their formulations, need primary-source checking
- Gap: the statement of Chaitin’s incompleteness result needs a precise formulation and a proof-theory review
- Gap: Chaitin's 1966 JACM paper and his 1974 JACM paper on the limits of formal systems are missing from research/references.bib (proposed in the claim-check report); claim c6 and the Chaitin attribution stay basis-unverified until they are added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 179 Sturm–Liouville theory  (score 7)

- [ ] Date: 1836 — status attested, basis sturm1836
- [  ] Secondary date: Joseph Liouville (1836) — basis liouville1836
- [ ] Person: Jacques Charles François Sturm — author, basis sturm1836
- [ ] Person: Joseph Liouville — author, basis liouville1836
- [ ] Claim c1 [theorem]: a second-order equation in self-adjoint form with two boundary conditions produces a discrete sequence of eigenvalues and eigenfunctions orthogonal with respect to a weight — basis liouville1836
- [ ] Claim c2 [theorem]: the boundary conditions make the operator symmetric, and symmetry yields real eigenvalues and orthogonal eigenfunctions — basis liouville1836
- [ ] Claim c3 [theorem]: the nth eigenfunction has exactly n minus one interior zeros — basis sturm1836
- [⚠] Claim c4 [theorem]: on the unit interval with Dirichlet conditions the eigenfunctions are sine of n pi x and the eigenvalues are n squared pi squared — basis unverified
- [⚠] Claim c5 [theorem]: the Rayleigh quotient makes the first eigenvalue the least value of the integral of y prime squared divided by the integral of y squared — basis unverified
- Gap: checked in wave 4 - Sturm 1836 (JMPA 1, 106-186) and Liouville 1836 (JMPA 1, 253-265) read against the numdam scans; Liouville's memoir states infinitely many real eigenvalues, weighted orthogonality and the zero-count; the Rayleigh quotient example recomputed (ten against pi squared 9.8696, an excess of 1.3 per cent)
- Gap: the Rayleigh minimisation principle needs a named source (Rayleigh's Theory of Sound, proposed)
- Gap: the body said Fourier wrote the sine series two decades earlier, in 1822, which is fourteen years; the body now says fourteen years (fixed on 2026-11-27)
- Gap: the body said the two 1836 papers were written independently, but Liouville's memoir builds on Sturm's; the body now says so (fixed on 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 183 Heat equation  (score 7)

- [ ] Date: 1807–1822 — status attributed, basis fourier1822
  - Note: 1807 is the year the memoir was presented; the basis is the 1822 publication
- [ ] Person: Joseph Fourier — author, basis fourier1822
- [ ] Claim c1 [definition]: the rate of change of temperature at a point equals the thermal diffusivity times the Laplacian of the temperature — basis fourier1822
- [⚠] Claim c2 [theorem]: a sinusoidal profile keeps its shape and decays at a rate equal to the diffusivity times the square of the wavenumber — basis unverified
- [⚠] Claim c3 [theorem]: halving the wavelength makes a feature decay four times faster — basis unverified
- [⚠] Claim c4 [theorem]: the equation cannot be run backwards stably, because replacing time by minus time gives an equation whose solutions grow — basis unverified
- [ ] Claim c5 [theorem]: the Green's function of the heat equation on the whole line is the Gaussian kernel, which is also the transition density of Brownian motion — basis einstein1905b
- Gap: checked in wave 4 - the 1807 memoir and the 1822 book verified (Fourier's own 1822 preface records the memoir handed to the Institut de France at the end of 1807; the book, Firmin Didot, Paris, 1822); the copper-rod arithmetic recomputed (decay rate 1.086 times ten to the minus 3 per second, time constant 921 seconds, half-life 638 seconds, amplitudes 0.521 and 0.074)
- Gap: the backward-equation claim needs a named parabolic-theory source
- Gap: the decay times assume a constant diffusivity for copper, which holds only over a limited temperature range
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 185 Navier–Stokes equations  (score 7)

- [ ] Date: 1757–1845 — status attributed, basis navier1822
  - Note: the span runs from the inviscid form (Euler, 1757) to the modern form (Stokes, 1845); the basis is the Navier memoir of 1822
- [⚠] Secondary date: Leonhard Euler (1757) — basis unverified
- [  ] Secondary date: George Gabriel Stokes (1845) — basis stokes1845
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Claude-Louis Navier — author, basis navier1822
- [ ] Person: George Gabriel Stokes — independent, basis stokes1845
- [ ] Claim c1 [model]: for an incompressible Newtonian fluid the density times the acceleration of a parcel equals the pressure gradient plus the viscous term plus the body force — basis navier1822
- [ ] Claim c2 [definition]: incompressibility requires the velocity field to be divergence-free, and the pressure adjusts itself to keep it so — basis navier1822
- [ ] Claim c3 [theorem]: dividing by density and rescaling leaves a single dimensionless parameter, the Reynolds number, so the behaviour of a given geometry depends on it alone — basis reynolds1883
- [⚠] Claim c4 [model]: at large Reynolds number the nonlinear term transfers energy from large eddies to small ones until the gradients are sharp enough for viscosity to act — basis unverified
- [⚠] Claim c5 [conjecture]: whether a smooth solution in three dimensions exists for all time is an open problem, one of the Clay Mathematics Institute's Millennium Prize Problems — basis unverified
- [ ] Claim c6 [theorem]: the steady flow between parallel plates driven by a pressure gradient has a parabolic profile and no nonlinear term — basis stokes1845
- Gap: Navier's and Stokes's derivations check against navier1822 and stokes1845 (read 1822 and 1845, published 1827 and 1849); Euler's 1757 memoir is verified but has no entry in research/references.bib yet (key euler1757 proposed)
- Gap: the open status of the three-dimensional problem was checked against the official Clay statement (Fefferman), but the record has no bibliography entry for it (key fefferman2006 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 186 Reaction–diffusion equations  (score 7)

- [ ] Date: 1952 — status attested, basis turing1952
- [ ] Person: Alan Turing — author, basis turing1952
- [ ] Person: Ronald Fisher — independent, basis fisher1937
- [⚠] Person: Andrey Kolmogorov — independent, basis unverified
- [⚠] Person: Ivan Petrovsky — independent, basis unverified
- [⚠] Person: Nikolai Piskunov — independent, basis unverified
- [ ] Claim c1 [definition]: the rate of change of a concentration equals diffusion plus a local reaction term that depends on the concentration alone — basis turing1952
- [⚠] Claim c2 [theorem]: a single species with a scalar diffusion coefficient cannot produce a pattern, because diffusion pushes the growth rate further negative at every wavenumber — basis unverified
- [ ] Claim c3 [theorem]: two species diffusing at different rates can destabilise a uniform state when the inhibitor spreads much faster than the activator — basis turing1952
- [ ] Claim c4 [model]: the selected wavelength is set by the ratio of the diffusion coefficients and by the reaction rates, so changing that ratio changes the spacing in a calculable way — basis turing1952
- [ ] Claim c5 [theorem]: with two species the trace of the linearised matrix stays negative for every wavenumber, so any instability must come from the determinant changing sign — basis turing1952
- Gap: the Kolmogorov–Petrovsky–Piskunov paper of 1937 and the Castets 1990 experiment are verified but have no entries in research/references.bib yet (keys kpp1937 and castets1990 proposed)
- Gap: the two-species demonstration is a linearised calculation and does not show that the nonlinear system settles into a pattern
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 187 Logistic map  (score 7)

- [ ] Date: 1976 — status attributed, basis may1976
- [ ] Person: Pierre François Verhulst — author, basis verhulst1838
- [⚠] Person: Stanisław Ulam — independent, basis unverified
- [⚠] Person: John von Neumann — independent, basis unverified
- [ ] Person: Robert May — author, basis may1976
- [ ] Person: Mitchell Feigenbaum — independent, basis feigenbaum1978
- [ ] Claim c1 [definition]: each generation equals the growth parameter times the previous generation times one minus the previous generation — basis may1976
- [⚠] Claim c2 [theorem]: for a growth parameter between zero and four the interval maps into itself, so every orbit stays bounded — basis unverified
- [ ] Claim c3 [theorem]: the nonzero fixed point is one minus one over the growth parameter, and its multiplier is two minus the parameter, which passes through minus one at three — basis may1976
- [ ] Claim c4 [theorem]: each period doubling inherits the stability the previous cycle has lost, and the doublings accumulate near a parameter of three point five six nine nine — basis feigenbaum1978
- [⚠] Claim c5 [empirical]: at a growth parameter of three point eight two nearby orbits separate exponentially, with a Lyapunov exponent of about zero point four three one — basis unverified
- Gap: the Ulam–von Neumann and Metropolis–Stein–Stein attributions are verified against published sources but have no entries in research/references.bib (keys ulam1947, metropolis1973 proposed)
- Gap: the invariant-interval claim c2 has no bibliography entry (key strogatz2015 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 197 Conservation of momentum  (score 7)

- [ ] Date: 1687 — status attested, basis newton1687
- [⚠] Secondary date: Christiaan Huygens (1656) — basis unverified
- [⚠] Person: René Descartes — author, basis unverified
- [⚠] Person: Christiaan Huygens — independent, basis unverified
- [ ] Person: Isaac Newton — author, basis newton1687
- [ ] Person: Emmy Noether — author, basis noether1918
- [ ] Claim c1 [model]: the vector sum of the momenta of all the parts of an isolated system stays constant in time — basis newton1687
- [ ] Claim c2 [theorem]: internal forces cancel in pairs, so only an external force can change the total momentum — basis newton1687
- [ ] Claim c3 [theorem]: the total momentum is the total mass times the velocity of the centre of mass — basis newton1687
- [⚠] Claim c4 [theorem]: the total momentum is unchanged in a perfectly inelastic collision while the kinetic energy falls — basis unverified
- [ ] Claim c5 [model]: if a force takes time to arrive, momentum appears to disappear in between, and Maxwell's equations restore the balance by giving the field its own momentum — basis maxwell1865
- [ ] Claim c6 [theorem]: momentum is what translation invariance produces — basis noether1918
- Gap: the attributions to Descartes (Principia philosophiae, 1644) and Huygens (De motu corporum ex percussione, completed 1656, published 1703) are verified against standard accounts; the primary sources (descartes1644, huygens1703) are recorded in research/references.bib (added 2026-11-27)
- Gap: the field-momentum claim matches Maxwell's 1865 paper, now recorded as the basis for claim c5; review by a mathematical physicist remains before publication
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 199 Principle of least action  (score 7)

- [ ] Date: 1744 — status attributed, basis maupertuis1744
- [⚠] Secondary date: Pierre de Fermat (1662) — basis unverified
- [⚠] Person: Pierre de Fermat — independent, basis unverified
- [ ] Person: Pierre Louis Maupertuis — author, basis maupertuis1744
- [ ] Person: Leonhard Euler — author, basis euler1744b
- [ ] Person: William Rowan Hamilton — author, basis hamilton1834
- [ ] Claim c1 [model]: among all paths between two fixed endpoints, the path the system follows makes the first variation of the action vanish — basis hamilton1834
- [⚠] Claim c2 [definition]: the action is a functional, assigning a number to each whole path, and the condition is the infinite-dimensional analogue of setting a derivative to zero — basis unverified
- [ ] Claim c3 [proof-sketch]: varying the path and integrating by parts turns the stationarity condition into a differential equation, because the variation vanishes at both ends — basis euler1744b
- [⚠] Claim c4 [theorem]: the straight path is a minimum for a free particle, but for a harmonic oscillator over a long interval the stationary path is a saddle — basis unverified
- [ ] Claim c5 [definition]: Maupertuis integrated mass times speed with respect to distance, which is a different object from the integral of L over time — basis maupertuis1744
- [ ] Claim c6 [model]: the classical principle is the short-wavelength limit of a quantum statement, where Feynman's path integral sums a phase over every path — basis feynman1948
- Gap: claims c2, c4 and c6 were checked mathematically on 2026-11-27; the body's saddle explanation was corrected from the natural-period claim (4 s longer than 2π s, false) to the conjugate point at π seconds, and the perturbation arithmetic was recomputed and confirmed
- Gap: the path-integral remark in the significance section is stated as a limit; the recorded source is feynman1948
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 203 Maxwell’s equations  (score 7)

- [ ] Date: 1865–1873 — status attributed, basis maxwell1865
  - Note: 1873 is the Treatise on Electricity and Magnetism, which is not yet recorded in research/references.bib
- [ ] Person: James Clerk Maxwell — author, basis maxwell1865
- [ ] Person: Michael Faraday — independent, basis faraday1832
- [ ] Person: Oliver Heaviside — editor, basis heaviside1893
- [⚠] Person: Heinrich Hertz — author, basis unverified
- [ ] Claim c1 [model]: the divergence of the electric field equals the charge density divided by the vacuum permittivity, and the divergence of the magnetic field is zero — basis maxwell1865
- [ ] Claim c2 [model]: a changing magnetic field circulates the electric field, and a changing electric field circulates the magnetic field — basis maxwell1865
- [ ] Claim c3 [theorem]: eliminating one field gives a wave equation whose speed is one over the square root of mu-zero epsilon-zero — basis maxwell1865
- [ ] Claim c4 [empirical]: the computed speed, 2.998 times ten to the eighth metres per second, is the measured speed of light — basis maxwell1865
- [⚠] Claim c5 [theorem]: the equations supply a speed without naming a reference frame, which sits badly with Newtonian mechanics — basis unverified
- [ ] Claim c6 [theorem]: the fields carry energy with density one half epsilon-zero E squared plus B squared over mu-zero, and momentum with density E cross B over mu-zero c squared — basis maxwell1865
- Gap: the relation between Maxwell’s original twenty-equation form and the modern vector form is verified in outline; a primary-source comparison remains open
- Gap: the priority of the displacement current (Maxwell 1861–62, 'On physical lines of force') and of the four-equation vector form (Heaviside 1884–85, collected 1893) is verified in outline; details remain for history review
- Gap: the sign conventions and unit system are stated for SI; Gaussian-unit forms differ
- Gap: Hertz's 1887–88 wave experiments and Einstein's 1905 paper are cited in prose but recorded in research/references.bib (added 2026-11-27) (hertz1888, einstein1905 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 208 Reynolds number  (score 7)

- [ ] Date: 1883 — status attested, basis reynolds1883
- [ ] Person: Osborne Reynolds — author, basis reynolds1883
- [⚠] Person: George Gabriel Stokes — independent, basis unverified
- [⚠] Person: Edward Mills Purcell — author, basis unverified
- [ ] Claim c1 [definition]: the Reynolds number is the density times the flow speed times a characteristic length, divided by the dynamic viscosity — basis reynolds1883
- [ ] Claim c2 [theorem]: the number compares the inertial term of the momentum equation with the viscous term — basis reynolds1883
- [ ] Claim c3 [model]: large Reynolds number means inertia wins and the flow may become turbulent, while small means viscosity wins and motion stops when the driving stops — basis reynolds1883
- [ ] Claim c4 [theorem]: two flows with the same Reynolds number and the same geometry are the same flow, which is why a model can stand in for an aircraft — basis reynolds1883
- [⚠] Claim c5 [theorem]: at Reynolds numbers well below one a reciprocal motion produces no net displacement, so a bacterium must use a rotating helical flagellum — basis unverified
- [ ] Claim c6 [theorem]: a one-tenth-scale model in the same fluid must run at ten times the speed to match the prototype's Reynolds number — basis reynolds1883
- Gap: the critical Reynolds number for pipe flow is quoted as a range and depends on disturbance level; it needs an engineering source
- Gap: the dynamic-similarity argument omits surface roughness, compressibility and surface tension
- Gap: the Purcell 1977 and Stokes 1851 references are recorded in research/references.bib (added 2026-11-27); claim c5 and the Stokes and Purcell attributions stay basis-unverified until they are added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 218 Gravitational time dilation  (score 7)

- [ ] Date: 1907 — status attributed, basis einstein1907
- [ ] Person: Albert Einstein — author, basis einstein1907
- [ ] Person: Pound — independent, basis poundrebka1960
- [ ] Person: Rebka — independent, basis poundrebka1960
- [⚠] Claim c1 [definition]: for observers held at fixed position in a stationary field, the ratio of their proper times is the square root of the ratio of the time-time components of the metric — basis unverified
- [ ] Claim c2 [theorem]: in the Schwarzschild geometry a clock at radius r records the square root of one minus the Schwarzschild radius over r times the coordinate time of a distant observer — basis schwarzschild1916
- [ ] Claim c3 [proof-sketch]: the local effect is a Doppler shift in an accelerating frame, and the equivalence principle carries it into a gravitational field — basis einstein1907
- [ ] Claim c4 [empirical]: the Pound–Rebka experiment compared gamma-ray frequencies over a 22.5 metre tower at Harvard and measured the gravitational shift, agreeing with the prediction of 2.455 times ten to the minus 15 to about ten per cent — basis poundrebka1960
- [⚠] Claim c5 [empirical]: a navigation satellite gains 45.7 microseconds a day from its altitude and loses 7.2 from its speed, for a net 38.5 — basis unverified
- Gap: the satellite-navigation figures use a circular orbit and neglect eccentricity and Earth’s rotation
- Gap: the 1976 rocket measurement (hydrogen maser, Vessot) has no bibliography entry; its published uncertainty still needs checking
- Gap: the GPS clock-rate figures are verified against Ashby's Living Reviews account; the ashby2003 bibliography entry is recorded (added 2026-11-27), and the record basis stays unverified until it is added
- Gap: claim c1 (stationary-field proper-time ratio) has no bibliography basis; a general-relativity textbook key (carroll2004, Spacetime and Geometry, Addison Wesley, 2004) is recorded (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 221 Hubble–Lemaître law  (score 7)

- [ ] Date: 1927 — status attested, basis lemaitre1927
- [  ] Secondary date: Edwin Hubble (1929) — basis hubble1929
- [ ] Person: Georges Lemaître — author, basis lemaitre1927
- [ ] Person: Edwin Hubble — independent, basis hubble1929
- [ ] Person: Milton Humason — independent, basis hubble1929
- [⚠] Person: Vesto Slipher — independent, basis unverified
- [ ] Claim c1 [definition]: a galaxy's recession speed is the present expansion rate times its proper distance — basis lemaitre1927
- [ ] Claim c2 [theorem]: homogeneity and isotropy force the velocity field to be linear, because the law must hold with the same coefficient from every origin — basis lemaitre1927
- [⚠] Claim c3 [model]: the relation holds to a few per cent between ten megaparsecs and a redshift of about a tenth — basis unverified
- [⚠] Claim c4 [empirical]: distance-ladder measurements give about 73 kilometres per second per megaparsec while the microwave background gives about 67.4 — basis unverified
- [ ] Claim c5 [definition]: redshift is the stretch of wavelength by the same factor as the space crossed, so one plus z is the ratio of the scale factor now to its value at emission — basis lemaitre1927
- [ ] Claim c6 [empirical]: Hubble's 1929 coefficient was about 500 kilometres per second per megaparsec, roughly seven times the modern value because the distance calibration was wrong — basis hubble1929
- Gap: Lemaître’s 1927 estimate and the content of the 1931 English translation need primary-source checking before the discovery section is final
- Gap: the claim that the linear law is accurate to a few per cent between ten megaparsecs and a redshift of a tenth should be checked against a standard review
- Gap: the Slipher 1917, Planck 2020 and Riess 2022 references, and the 1931 English translation of Lemaître's paper, are missing from research/references.bib (proposed in the claim-check report); claims c3 and c4 stay basis-unverified until they are added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 223 Bekenstein–Hawking entropy  (score 7)

- [ ] Date: 1972–1973 — status attributed, basis bekenstein1973
  - Note: the proposal spans 1972 and 1973; the basis is the 1973 paper
- [ ] Person: Jacob Bekenstein — author, basis bekenstein1973
- [ ] Person: Stephen Hawking — author, basis hawking1974
- [ ] Claim c1 [definition]: the entropy of a black hole is one quarter of its horizon area measured in Planck areas, multiplied by Boltzmann's constant — basis hawking1975
- [⚠] Claim c2 [theorem]: a black hole saturates the Bekenstein bound, with the two sides agreeing exactly rather than approximately — basis unverified
- [ ] Claim c3 [proof-sketch]: the first law of black hole mechanics identifies area with entropy and surface gravity with temperature, and the identification forces the coefficient to be one quarter — basis hawking1975
- [ ] Claim c4 [theorem]: entropy grows as the square of the mass, so merging two equal holes gives four times the entropy of either — basis bekenstein1973
- [⚠] Claim c5 [empirical]: counting string states for certain extremal black holes in 1996 reproduced the quarter exactly — basis unverified
- Gap: Bekenstein's 1972 letter (Lettere al Nuovo Cimento 4, 737-740) that began the proposal is now recorded in the bibliography (key bekenstein1972)
- Gap: the account of Hawking's initial opposition to the entropy proposal rests on secondary reports and must be checked before publication
- Gap: the Strominger-Vafa claim has been checked against the 1996 paper, which applies to five-dimensional extremal holes only (Physics Letters B 379, 99-104), and the paper is now recorded in the bibliography (key stromingervafa1996)
- Gap: the first law of black hole mechanics and the Bekenstein bound are used in the record but their sources are now recorded in the bibliography (keys bardeen1973 and bekenstein1981)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 230 Heisenberg uncertainty principle  (score 7)

- [ ] Date: 1927–1929 — status attributed, basis heisenberg1927
- [ ] Person: Werner Heisenberg — author, basis heisenberg1927
- [ ] Person: Earle Kennard — independent, basis kennard1927
- [ ] Person: Hermann Weyl — independent, basis weyl1928
- [ ] Person: Howard Robertson — independent, basis robertson1929
- [ ] Claim c1 [theorem]: the product of the standard deviations of position and momentum is at least the reduced Planck constant divided by two — basis kennard1927
- [⚠] Claim c2 [theorem]: for any two observables the product of their spreads is at least half the modulus of the expectation of their commutator — basis unverified
- [ ] Claim c3 [theorem]: the Gaussian packet attains the bound, with a position spread of sigma and a momentum spread of h bar over two sigma — basis heisenberg1927
- [⚠] Claim c4 [theorem]: the energy-time relation is not the same statement, because time is a parameter rather than an operator, and its precise version is the Mandelstam-Tamm inequality — basis unverified
- [⚠] Claim c5 [model]: confining an electron to a tenth of a nanometre costs electronvolts, and the size of an atom is the compromise between that cost and the Coulomb attraction — basis unverified
- Gap: Weyl’s proof and Robertson’s generalisation need primary-source records; recorded as weyl1928 (Gruppentheorie und Quantenmechanik, first edition, S. Hirzel, Leipzig, 1928) and robertson1929 (Physical Review 34, 163–164)
- Gap: the account of error–disturbance relations is compressed and needs a quantum-optics review
- Gap: claims c1 and c3 now carry bases kennard1927 and heisenberg1927; c2 and c4 remain unsourced (proposals are robertson1929 and mandelstam1945, Journal of Physics USSR 9, 249–254), and the confinement estimate of c5 needs a textbook record (proposal is heisenberg1930, The Physical Principles of the Quantum Theory)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 249 Jarzynski equality  (score 7)

- [ ] Date: 1997 — status attested, basis jarzynski1997
- [ ] Person: Christopher Jarzynski — author, basis jarzynski1997
- [ ] Person: Gavin Crooks — author, basis crooks1999
- [ ] Claim c1 [theorem]: the average of e to the power minus beta times the work equals e to the power minus beta times the free-energy difference — basis jarzynski1997
- [ ] Claim c2 [theorem]: the equality holds at every speed of the protocol and is not an approximation that improves as the protocol slows — basis jarzynski1997
- [⚠] Claim c3 [theorem]: the average work is at least the free-energy difference, which follows from the convexity of the exponential — basis unverified
- [⚠] Claim c4 [model]: for a Gaussian work distribution the dissipated work is beta times the variance over two, so the mean work exceeds the free-energy difference by that amount — basis unverified
- [⚠] Claim c5 [empirical]: two hundred thousand samples gave an estimate of the free-energy difference about two per cent below the true value, while the mean work was three times too large — basis unverified
- Gap: checked 2026-11-27; the 1997 paper and the Crooks 1999 refinement were verified against the published records, and the 2002 Liphardt et al. RNA pulling test was verified; a bibliography key for the Liphardt paper is now recorded (liphardt2002)
- Gap: checked 2026-11-27; the Gaussian demonstration, the Jensen argument and the numerical experiment were recomputed and are consistent
- Gap: the treatment of the bath coupling and the definition of work used here should be checked by a statistical physicist
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 021 Recurrence relations  (score 6)

- [ ] Date: 1202 — status attested, basis fibonacci1202
- [ ] Person: Fibonacci — author, basis fibonacci1202
- [ ] Person: Jacques Binet — author, basis binet1843
- [ ] Person: de Moivre — independent, basis demoivre1730
- [⚠] Claim c1 [theorem]: a recurrence of fixed order together with that many initial values determines exactly one sequence — basis unverified
- [ ] Claim c2 [theorem]: a linear recurrence with constant coefficients is solved by powers of the roots of its characteristic equation — basis binet1843
- [ ] Claim c3 [theorem]: the Fibonacci numbers have a closed form, phi to the n minus psi to the n over the square root of five — basis binet1843
- [⚠] Claim c4 [model]: a merge sort that halves its input obeys a cost recurrence whose solution grows as n log n — basis unverified
- [⚠] Claim c5 [empirical]: a nonlinear recurrence can produce chaotic orbits, and no closed form need exist — basis unverified
- Gap: the Liber Abaci and Binet attributions are checked against the recorded works; the Indian prosody attribution awaits a source in the bibliography (now recorded in the bibliography as singh1985)
- Gap: the merge-sort cost model needs a citation to a standard algorithms reference (now recorded in the bibliography as cormen2009)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 033 Pythagorean theorem  (score 6)

- [ ] Date: 18th century BCE — status attributed, basis neugebauer1945
- [ ] Person: Pythagoras — author, basis burkert1972
- [ ] Person: Euclid — author, basis euclid1908
- [ ] Claim c1 [theorem]: the square on the hypotenuse equals the sum of the squares on the two legs — basis euclid1908
- [ ] Claim c2 [theorem]: three lengths that satisfy the equation enclose a right angle — basis euclid1908
- [ ] Claim c3 [theorem]: the altitude from the right angle divides the hypotenuse so that each leg squared equals the hypotenuse times its adjacent segment — basis euclid1908
- [⚠] Claim c4 [theorem]: the theorem fails on a sphere, where the squares on two sides of the three-right-angled triangle come to twice the square on the third — basis unverified
- [ ] Claim c5 [theorem]: over Euclid's other axioms the theorem is equivalent to the parallel postulate — basis hartshorne2000
- [⚠] Claim c6 [analogy]: perpendicular displacements do not interfere, so the areas they sweep out add — basis unverified
- Gap: the attribution to Pythagoras is checked against Burkert 1972 (key burkert1972, added 2026-11-27), which documents that the reports are centuries late; the dating of Plimpton 322 rests on neugebauer1945 and has not been independently re-examined
- Gap: the equivalence of the theorem with the parallel postulate is verified against Hartshorne's account (key hartshorne2000, added 2026-11-27); the entry states it in outline and would be strengthened by a fuller citation
- Gap: the Euclidean propositions I.47, I.48 and VI.8 carry the theorem, the converse and the projection relations (euclid1908) and are now checked against the record
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 053 Mean value theorem  (score 6)

- [ ] Date: 1797 — status attributed, basis lagrange1797
- [  ] Secondary date: Rolle (1691) — basis rolle1691
- [  ] Secondary date: Cauchy (1823) — basis cauchy1823
- [ ] Person: Lagrange — author, basis lagrange1797
- [ ] Person: Rolle — independent, basis rolle1691
- [ ] Person: Cauchy — author, basis cauchy1823
- [ ] Claim c1 [theorem]: some point strictly inside the interval has derivative equal to the average rate of change over the interval — basis cauchy1823
- [ ] Claim c2 [theorem]: the sign of the derivative decides whether a function increases or decreases — basis lagrange1797
- [⚠] Claim c3 [theorem]: a derivative bounded by a constant gives a Lipschitz bound on the function — basis unverified
- [⚠] Claim c4 [proof-sketch]: subtracting the chord reduces the theorem to Rolle's theorem — basis unverified
- [⚠] Claim c5 [theorem]: both hypotheses are essential, and the absolute value and one over x fail in different ways — basis unverified
- Gap: the car in the opening is illustrative, and a measured speed trace would make the connection to enforcement concrete
- Gap: the Lipschitz bound and the two hypothesis-failure examples are standard textbook material with no bibliography entry yet; a modern real-analysis reference is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 068 Polar representation  (score 6)

- [ ] Date: 1797 — status disputed, basis wessel1799
  - Note: 1797 is the year the memoir was presented; the basis is the 1799 publication
- [  ] Secondary date: Jean-Robert Argand (1806) — basis argand1806
- [⚠] Secondary date: Carl Friedrich Gauss (1832) — basis unverified
- [ ] Person: Caspar Wessel — author, basis wessel1799
- [ ] Person: Jean-Robert Argand — independent, basis argand1806
- [⚠] Person: Carl Friedrich Gauss — independent, basis unverified
- [ ] Claim c1 [definition]: every nonzero complex number is a distance times a point of the unit circle — basis wessel1799
- [ ] Claim c2 [theorem]: multiplying two complex numbers multiplies their distances and adds their angles — basis wessel1799
- [ ] Claim c3 [theorem]: every rotation about the origin combined with a scaling is multiplication by a complex number — basis wessel1799
- [⚠] Claim c4 [definition]: the angle is fixed only up to a whole number of turns, so a range for it must be chosen — basis unverified
- [ ] Claim c5 [theorem]: a rotation by an angle is multiplication by the corresponding point of the unit circle — basis euler1748
- Gap: the Wessel and Argand dates are verified; Gauss's memoir was presented in April 1831 and published in 1832, and the record's secondary date is corrected accordingly, with the bibliography entry recorded (added 2026-11-27)
- Gap: the characterisation of multiplication as every rotation-dilation fixing the origin is correct (such a map has matrix ((a, -b), (b, a)), hence is multiplication by a + i b), but the entry still asserts it without proof
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 076 Residue theorem  (score 6)

- [ ] Date: 1820s–1830s — status attributed, basis cauchy1826
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1826
- [ ] Claim c1 [theorem]: the integral of a function around a closed contour equals two pi i times the sum of its residues at the singularities inside — basis cauchy1826
- [ ] Claim c2 [theorem]: for a simple pole the residue is found by multiplying by z minus a and taking the limit — basis cauchy1826
- [ ] Claim c3 [theorem]: only the coefficient of the reciprocal power survives integration around a loop — basis cauchy1826
- [⚠] Claim c4 [analogy]: the contour integral counts the total strength of the singularities enclosed, as the flux of a field counts the charge inside — basis unverified
- [ ] Claim c5 [theorem]: real integrals with no elementary antiderivative can be evaluated by closing a contour and adding residues — basis cauchy1826
- Gap: the Laurent expansion is used without being derived from the integral formula
- Gap: the deformation argument is described geometrically and needs a formal proof for contours that wind more than once
- Gap: the residue formula for a pole of order m is stated without proof
- Gap: the dating of the residue calculus rests on cauchy1826, whose details remain unchecked in references.bib; the full residue theorem also appears in Cauchy's second Turin memoir of November 1831, now recorded in references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 083 Euler’s theorem  (score 6)

- [ ] Date: 1760s — status attested, basis euler1763
- [ ] Person: Leonhard Euler — author, basis euler1763
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1770
- [ ] Claim c1 [theorem]: if a is coprime to n then a to the power phi of n is congruent to one modulo n — basis euler1763
- [ ] Claim c2 [definition]: phi of n counts the integers from one to n that are coprime to n — basis euler1763
- [⚠] Claim c3 [theorem]: the units modulo n form a group of order phi of n, and raising any unit to that power acts as the identity — basis unverified
- [⚠] Claim c4 [theorem]: the exponent that works for every unit can be smaller than phi of n, and the least such exponent divides it — basis unverified
- [ ] Claim c5 [model]: RSA is built on the theorem, since the private exponent inverts the public one modulo phi of n — basis rivest1978
- Gap: euler1763 is confirmed as E271, Novi Commentarii, volume 8, pages 74 to 104, Theorem 11; the volume and page details should be recorded in references.bib
- Gap: the Carmichael-exponent claim is verified against RFC 8017 (PKCS number 1 version 2.2), now recorded in references.bib
- Gap: the Carmichael function itself is documented in Carmichael 1910, Bulletin of the AMS, volume 16, pages 232 to 238, now recorded in references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 084 Chinese remainder theorem  (score 6)

- [ ] Date: 3rd–5th century — status disputed, basis martzloff1997
- [  ] Secondary date: Qin Jiushao (1247) — basis qin1247
- [  ] Secondary date: Carl Friedrich Gauss (1801) — basis gauss1801
- [ ] Person: Qin Jiushao — author, basis qin1247
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Claim c1 [theorem]: a system of congruences with pairwise coprime moduli has exactly one solution modulo their product — basis gauss1801
- [ ] Claim c2 [theorem]: when the moduli are not pairwise coprime a solution exists exactly when each greatest common divisor divides the difference of the two remainders — basis gauss1801
- [⚠] Claim c3 [theorem]: the map from a residue modulo the product to the tuple of its residues is an isomorphism of rings — basis unverified
- [⚠] Claim c4 [model]: arithmetic modulo a large number can be split into arithmetic modulo its prime-power factors, done in parallel and recombined — basis unverified
- [⚠] Claim c5 [theorem]: for coprime ideals the same statement holds in any commutative ring, and in a polynomial ring it becomes Lagrange interpolation — basis unverified
- Gap: checked in verification wave - the Sunzi Suanjing example (remainders two, three and two modulo three, five and seven, with answer twenty-three) and the disputed third-to-fifth-century dating were verified against Martzloff 1997 and a secondary account of the dating debate; Qin Jiushao’s general algorithm of 1247 (Shushu jiuzhang) was verified; the pairwise-coprime theorem and the gcd compatibility condition were verified against Gauss, Disquisitiones Arithmeticae articles 32-36 (Clarke translation); the worked arithmetic was recomputed independently
- Gap: the estimate that recombination is about four times faster for RSA decryption still needs a measured reference
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 091 Riemann zeta functional equation  (score 6)

- [ ] Date: 1859 — status attested, basis riemann1859
- [⚠] Secondary date: Leonhard Euler (1749) — basis unverified
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [⚠] Person: Leonhard Euler — independent, basis unverified
- [ ] Claim c1 [theorem]: the completed function xi of s is entire and satisfies xi of s equals xi of one minus s for every complex s — basis riemann1859
- [ ] Claim c2 [theorem]: the continuation makes zeta a single function on the whole plane, so a value at a negative integer is defined — basis riemann1859
- [ ] Claim c3 [theorem]: the gamma factor forces the trivial zeros at the negative even integers — basis riemann1859
- [ ] Claim c4 [theorem]: the zeros pair, so a zero at rho implies a zero at one minus rho and a zero at the conjugate — basis riemann1859
- [ ] Claim c5 [proof-sketch]: the proof runs through Poisson summation applied to a theta function, whose symmetry under t to one over t becomes the reflection of zeta — basis riemann1859
- Gap: Euler's earlier form of the relation is verified against E352 (Remarques sur un beau rapport, written 1749, published in the Mémoires de Berlin 17, 1768, pp. 83–106, via the Euler Archive); a bibliography entry (key euler1768 added 2026-11-27)
- Gap: the derivation from the theta function is a sketch and needs independent mathematical review
- Gap: the numerical value of the first zero and the computed size of zeta there should be re-derived independently of the script used here
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 095 Modularity theorem  (score 6)

- [ ] Date: 1955–2001 — status attested, basis shimura1989
  - Note: the display year records the origin of the conjecture; the basis is a later memoir
- [  ] Secondary date: Breuil, Conrad, Diamond and Taylor (2001) — basis breuil2001
- [ ] Person: Yutaka Taniyama — author, basis shimura1989
- [ ] Person: Goro Shimura — author, basis shimura1989
- [ ] Person: Kenneth Ribet — author, basis ribet1990
- [ ] Person: Andrew Wiles — author, basis wiles1995
- [ ] Person: Christophe Breuil — author, basis breuil2001
- [ ] Claim c1 [theorem]: every elliptic curve over the rationals has a cusp form of weight two and the same level whose coefficients match the point counts at every prime — basis breuil2001
- [ ] Claim c2 [theorem]: equivalently there is a non-constant morphism from the modular curve of level N to the curve — basis breuil2001
- [⚠] Claim c3 [theorem]: the theorem matches isogeny classes of curves with newforms, not curves one for one, since isogenous curves share a form — basis unverified
- [⚠] Claim c4 [proof-sketch]: the mechanism is the L-function, since both sides satisfy a functional equation with the same conductor and gamma factors — basis unverified
- [ ] Claim c5 [theorem]: modularity proves Fermat's Last Theorem, because the Frey curve would be semistable and therefore modular — basis wiles1995
- [⚠] Claim c6 [empirical]: the level eleven curve and the eta product agree at five primes, which is evidence and not proof — basis unverified
- Gap: the conductor claim was checked by matching the level of the eta product rather than against a curated elliptic-curve database such as LMFDB
- Gap: Ribet's level-lowering paper (announced 1986, published 1990) is recorded (ribet1990, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 105 LU decomposition  (score 6)

- [ ] Date: 1948 — status attributed, basis turing1948
- [ ] Person: Alan Turing — author, basis turing1948
- [⚠] Person: Myrick Doolittle — author, basis unverified
- [ ] Person: Prescott Crout — author, basis crout1941
- [⚠] Claim c1 [theorem]: a square matrix factors as a unit lower triangular matrix times an upper triangular matrix when every leading principal minor is nonzero — basis unverified
- [ ] Claim c2 [theorem]: when a pivot vanishes a permutation is required, and the identity becomes P A equals L U — basis turing1948
- [ ] Claim c3 [definition]: the entries of L below the diagonal are the multipliers that elimination discarded — basis turing1948
- [⚠] Claim c4 [theorem]: solving splits into a forward substitution in L and a back substitution in U, each about n squared operations — basis unverified
- [⚠] Claim c5 [theorem]: the determinant is the product of the diagonal entries of U, with a sign change for each row exchange — basis unverified
- Gap: claims c1, c4 and c5 await recorded sources; golub2013 and trefethen1997 are now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 110 Matrix exponential  (score 6)

- [ ] Date: 19th century — status attributed, basis lie1888
- [ ] Person: Sophus Lie — author, basis lie1888
- [ ] Person: Cleve Moler — author, basis moler1978
- [ ] Person: Charles Van Loan — author, basis moler1978
- [ ] Claim c1 [definition]: the exponential of A t is the sum over n of A t to the power n divided by n factorial, with the zero-th power the identity — basis hall2003
- [ ] Claim c2 [theorem]: the series converges for every matrix and every value of the parameter, absolutely and uniformly on bounded intervals — basis hall2003
- [⚠] Claim c3 [theorem]: the exponential solves the linear system x dot equals A x, and uniqueness makes it the only solution for a given state — basis unverified
- [ ] Claim c4 [theorem]: the family satisfies the exponential at s times the exponential at t equals the exponential at s plus t, since the two matrices commute — basis hall2003
- [⚠] Claim c5 [theorem]: the determinant of the exponential is e to the power t times the trace, so volume changes at one rate fixed by the trace — basis unverified
- [ ] Claim c6 [theorem]: the additive rule fails when the matrices do not commute, and the discrepancy is measured by commutators — basis hall2003
- Gap: the priority history of the exponential in Lie theory awaits a check against the recorded works
- Gap: the scaling-and-squaring account is supported by the Moler and Van Loan survey; an independent numerical review remains
- Gap: claims c1, c2, c4 and c6 are now based on hall2003; claims c3 and c5 await recorded sources; hirsch1974 and hornjohnson2013 are now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 115 Cayley’s theorem  (score 6)

- [ ] Date: 1854 — status attributed, basis cayley1854
  - Note: verified against the paper record: Philosophical Magazine, ser. 4, vol. 7 (1854), pp. 40-47; the paper proposes the abstract group definition and states the permutation-group theorem (DSB, vol. III, pp. 162-170)
- [ ] Person: Cayley — author, basis cayley1854
- [ ] Claim c1 [theorem]: Every group is isomorphic to a group of permutations of some set — basis cayley1854
- [⚠] Claim c2 [theorem]: Left multiplication by each element is a distinct permutation of the group, and the map sending an element to that permutation is an injective homomorphism — basis unverified
- [⚠] Claim c3 [theorem]: The embedding puts a group of order n inside a symmetric group of order n factorial, which is far larger than necessary — basis unverified
- [⚠] Claim c4 [theorem]: Since every finite group is a permutation group, algorithms that manipulate permutations apply to a group given only by a multiplication table — basis unverified
- Gap: wave 4 verification (2026-11-27): the paper record (Phil. Mag., ser. 4, vol. 7, 1854, pp. 40-47) and the DSB account (vol. III, pp. 162-170) confirm the abstract definition and the permutation-group theorem; the paper's wording was checked through these accounts, not read line by line from the scan
- Gap: the claim that the minimal faithful degree is a genuine invariant is asserted without proof
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 116 Orbit–stabiliser theorem  (score 6)

- [ ] Date: 1897 — status attributed, basis burnside1897
  - Note: the body declines a discovery event; the Burnside textbook of 1897 presents the theorem in recognisable form, verified in the 1897 first edition at §104 Theorem I (the order of a transitive group is its degree times the order of the subgroup fixing a symbol)
- [ ] Person: Burnside — author, basis burnside1897
- [ ] Claim c1 [theorem]: The order of a finite group equals the size of the orbit of a point times the size of its stabiliser — basis burnside1897
- [⚠] Claim c2 [theorem]: The fibres of the orbit map are the left cosets of the stabiliser, so the orbit size is the index of the stabiliser — basis unverified
- [⚠] Claim c3 [theorem]: The twenty-four rotations of the cube give orbit and stabiliser sizes multiplying to twenty-four on five different sets of features — basis unverified
- [⚠] Claim c4 [theorem]: Every orbit size divides the order of the group, which is what makes Burnside's lemma an exact average rather than an approximation — basis unverified
- Gap: wave 4 verification (2026-11-27): the 1897 first edition was checked at §104 Theorem I (orbit-stabiliser in transitive-group form) and §26; the absence of a single originating paper is consistent with the entry's account and the Frobenius 1887 attribution of the counting lemma
- Gap: the body-diagonal stabiliser is described in words and checked by computation, not proved geometrically
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 117 Class equation  (score 6)

- [ ] Date: 1897 — status attributed, basis burnside1897
  - Note: verified against the 1897 first edition §26, which writes the order N as the sum of the sizes of the complete sets of conjugate operations (N = m1 + m2 + ... + ms)
- [ ] Person: Burnside — author, basis burnside1897
- [ ] Claim c1 [theorem]: The order of a finite group is the size of its centre plus the sum of the indices of the centralisers of one representative from each non-central conjugacy class — basis burnside1897
- [⚠] Claim c2 [theorem]: Every term divides the order of the group, so in a group of prime-power order the centre has size divisible by the prime — basis unverified
- [⚠] Claim c3 [theorem]: Every group of prime-power order has a non-trivial centre — basis unverified
- [⚠] Claim c4 [theorem]: Every group of order p squared is abelian — basis unverified
- [ ] Claim c5 [theorem]: The number of irreducible characters of a finite group over the complex numbers equals the number of conjugacy classes — basis serre1977
- Gap: wave 4 verification (2026-11-27): the 1897 first edition was checked (§26 states the class equation); Burnside's 1904 p^a q^b proof used character theory, not the class equation, so the discovery section's sentence that the class equation was the tool was corrected on 2026-11-27 to state that Burnside's 1904 proof ran through character theory
- Gap: the classification of groups of order p cubed is quoted, not proved
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 128 Yoneda lemma  (score 6)

- [ ] Date: 1950s — status attributed, basis yoneda1954
  - Note: the lemma was named by Mac Lane after Yoneda explained it to him in 1954 (Mac Lane's note in Categories for the Working Mathematician; Mac Lane's obituary of Yoneda, Mathematica Japonica); the 1954 paper (J. Fac. Sci. Univ. Tokyo, Sect. I, 7, 193-227) contains the lemma in module-theoretic form
- [ ] Person: Nobuo Yoneda — author, basis yoneda1954
- [ ] Claim c1 [theorem]: A natural transformation from the functor of maps out of an object is determined by its value at the identity map of that object — basis yoneda1954
- [ ] Claim c2 [theorem]: Natural transformations from the maps out of an object to a set-valued functor correspond naturally to the elements of that functor at the object — basis yoneda1954
- [⚠] Claim c3 [theorem]: Two objects that respond in the same natural way to every possible probe are isomorphic — basis unverified
- [⚠] Claim c4 [theorem]: A category embeds fully faithfully into a larger category of set-valued functors, where objects are replaced by their full networks of maps — basis unverified
- [⚠] Claim c5 [theorem]: In the category of sets, maps from a one-element set to a set correspond one to one with the elements of that set — basis unverified
- Gap: wave 4 verification (2026-11-27): Mac Lane's note in Categories for the Working Mathematician and his Mathematica Japonica obituary of Yoneda were consulted (secondary accounts); the lemma was named by Mac Lane after Yoneda explained it in 1954, and the 1954 paper carries the module-theoretic form; Yoneda's paper itself was not read page by page
- Gap: an independent category-theory review is required for the covariant and contravariant terminology
- Gap: the spoken description needs review by a screen-reader user

## 130 Gauss’s Theorema Egregium  (score 6)

- [ ] Date: 1827 — status attributed, basis gauss1828
  - Note: 1827 is the year of the result; the basis is the 1828 publication
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1828
- [ ] Claim c1 [theorem]: Gaussian curvature can be determined from measurements made within the surface — basis gauss1828
- [ ] Claim c2 [theorem]: the curvature defined by how a surface bends in space equals the curvature computed from its metric — basis gauss1828
- [⚠] Claim c3 [model]: the area of a small geodesic disc differs from the area of a flat disc by an amount proportional to the curvature — basis unverified
- [ ] Claim c4 [theorem]: a sphere has constant curvature equal to one over the square of its radius, while a cylinder and a cone away from its tip are flat — basis gauss1828
- [ ] Claim c5 [theorem]: no flat map of the earth can preserve all distances — basis gauss1828
- Gap: the date and title of Gauss's memoir were checked (presented to the Royal Society of Göttingen on 8 October 1827 and printed in 1828, Commentationes Societatis Regiae Scientiarum Gottingensis Recentiores 6, 99–146)
- Gap: the derivation of the area formula for a geodesic disc is quoted to leading order; the expansion was checked numerically against the exact spherical value and agrees to six significant figures, but a full formal derivation remains to be shown
- Gap: the worked example omits the Christoffel symbol calculation that produces the curvature formula; the formula itself was checked and is correct
- Gap: claim c3 carries no bibliography basis; docarmo1976 is now recorded in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 146 Bayes’ theorem  (score 6)

- [ ] Date: 1763 — status attested, basis bayes1763
  - Note: verified against the Royal Society publication record: Phil. Trans. 53 (1763), 370-418, read 23 December 1763, communicated by Richard Price in a letter to John Canton
- [ ] Person: Thomas Bayes — author, basis bayes1763
- [ ] Person: Richard Price — editor, basis bayes1763
- [ ] Claim c1 [theorem]: the probability of a hypothesis given the evidence equals the probability of the evidence given the hypothesis times the prior, divided by the probability of the evidence — basis bayes1763
- [⚠] Claim c2 [theorem]: the theorem follows from writing the probability of the overlap in two orders, so it is a consequence of the definition and not an optional rule — basis unverified
- [⚠] Claim c3 [model]: a positive test for a condition affecting one per cent of a population raises its probability to about fifteen point four per cent, not to ninety per cent — basis unverified
- [⚠] Claim c4 [theorem]: when several hypotheses compete, the denominator is the law of total probability, the sum of each likelihood times its prior — basis unverified
- Gap: wave 4 verification (2026-11-27): the Royal Society publication record was checked (Phil. Trans. 53, 1763, 370-418; read 23 December 1763; Price's letter to Canton printed with the essay); the essay's text was not analysed page by page, and later interpretations (Laplace onward) are outside this entry's scope
- Gap: an independent probability review is required for the conditional-probability exposition
- Gap: the spoken descriptions need review by a screen-reader user

## 150 Poisson distribution  (score 6)

- [ ] Date: 1837 — status attested, basis poisson1837
- [ ] Person: Siméon Denis Poisson — author, basis poisson1837
- [ ] Person: Ladislaus Bortkiewicz — populariser, basis bortkiewicz1898
- [ ] Claim c1 [definition]: the probability of a count k is e to the power minus lambda, times lambda to the power k, divided by k factorial — basis poisson1837
- [ ] Claim c2 [theorem]: the Poisson law is the limit of the binomial when the opportunities multiply without bound while the chance at each shrinks and the product stays fixed — basis poisson1837
- [⚠] Claim c3 [theorem]: the mean and the variance both equal lambda, so a dataset whose variance sits well above its mean is overdispersed — basis unverified
- [⚠] Claim c4 [theorem]: counts from independent sources add, so a sum of Poisson variables is Poisson with the rates added — basis unverified
- [⚠] Claim c5 [empirical]: at a thousand trials and three in a thousand, the binomial and the Poisson agree to three decimal places where the mass is concentrated — basis unverified
- Gap: the horse-kick dataset is cited as a standard illustration without its original table
- Gap: the mean, variance and additivity properties (c3 and c4) and the numeric comparison (c5) are now supported by feller1968 (Feller volume one) in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 163 Kullback–Leibler divergence  (score 6)

- [ ] Date: 1951 — status attested, basis kullback1951
- [ ] Person: Solomon Kullback — author, basis kullback1951
- [ ] Person: Richard Leibler — author, basis kullback1951
- [ ] Person: Harold Jeffreys — independent, basis jeffreys1946
- [ ] Claim c1 [definition]: the divergence of Q from P is the sum over outcomes of the probability under P times the logarithm of the ratio of the two probabilities — basis kullback1951
- [ ] Claim c2 [theorem]: the divergence is not a distance, since it is not symmetric, it fails the triangle inequality and it can be infinite — basis kullback1951
- [ ] Claim c3 [theorem]: the divergence equals the cross-entropy of the pair minus the entropy of P, which is the average excess cost in bits of a code built for Q — basis kullback1951
- [ ] Claim c4 [theorem]: the divergence is non-negative, and zero only where the two distributions agree, by Gibbs's inequality — basis gibbs1902
- [⚠] Claim c5 [theorem]: maximum-likelihood estimation is the minimisation of a divergence, since the average log-likelihood of a model differs from the entropy of the true distribution by exactly the divergence — basis unverified
- [⚠] Claim c6 [model]: the direction of the divergence is a design decision, because minimising it with the approximation in the first slot concentrates on one region of the target while the other direction forces coverage of the target's mass — basis unverified
- Gap: the priority of the 1951 paper against the earlier coding uses and Jeffreys’s 1940s expression was checked against the recorded works but not against the original texts
- Gap: the variational-approximation direction account was checked against Blei, Kucukelbir and McAuliffe 2017, now recorded in the bibliography as blei2017
- Gap: claims c5 and c6 now have recorded sources (kullback1959 and blei2017); assigning them as the claim basis needs a page-level check
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 170 Turing machine  (score 6)

- [ ] Date: 1936 — status attested, basis turing1936
- [ ] Person: Alan Turing — author, basis turing1936
- [ ] Person: Emil Post — independent, basis post1936
- [ ] Claim c1 [definition]: a Turing machine is fixed by a finite set of states, a finite tape alphabet containing a blank, a start state and a transition rule — basis turing1936
- [ ] Claim c2 [definition]: the transition rule maps a state and a read symbol to a new state, a written symbol and a direction, and where it is undefined the machine stops — basis turing1936
- [ ] Claim c3 [definition]: a configuration is the state together with the tape contents and the head position, and a run is a sequence of configurations — basis turing1936
- [ ] Claim c4 [theorem]: because the transition table is a finite string it can be written on a tape, so one universal machine can carry out any computation that any other machine can carry out — basis turing1936
- [⚠] Claim c5 [theorem]: richer models with more tapes, more heads or a two-dimensional grid of cells can each be simulated by the basic machine with a polynomial slowdown — basis unverified
- Gap: checked in wave 4 - Turing 1936 read against the paper text (machine definition in sections 1-2, universal machine in sections 6-7, diagonal argument in section 8, thesis arguments in section 9); Post 1936 read against the paper text (independent formulation, confirmed by the journal's editorial note)
- Gap: checked in wave 4 - the binary-increment demonstration recomputed (1011 to 1100 in three steps; 111 to 1000 in four steps)
- Gap: the simulation claims for richer models (polynomial slowdown) need a named textbook source in the bibliography
- Gap: the route from the universal machine to stored-program design is stated cautiously and still needs historical review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 171 Church–Turing thesis  (score 6)

- [ ] Date: 1936 — status attested, basis church1936
- [ ] Person: Alonzo Church — author, basis church1936
- [ ] Person: Alan Turing — author, basis turing1936
- [ ] Claim c1 [conjecture]: anything a human could calculate by a finite, exact, mechanical procedure can be calculated by a Turing machine — basis turing1936
- [ ] Claim c2 [theorem]: the formal equivalence of lambda calculus, recursive functions and Turing machines is a theorem, while identifying that common class with informal effectiveness is the thesis — basis turing1936
- [⚠] Claim c3 [definition]: an effective procedure has a finite description, exact instructions and a finite number of steps for every input, and may be unbearably slow — basis unverified
- [⚠] Claim c4 [empirical]: lambda calculus, recursive functions, Turing machines and later models can simulate one another, and no ordinary step-by-step method has produced a reliably broader class — basis unverified
- Gap: checked in wave 4 - Church 1936 and Turing 1936 publication records verified; Turing's section 9 and the appendix read against the paper text
- Gap: the naming history of the thesis (Church's thesis, the later combined name) needs a source record
- Gap: an independent computability-theory review is required for the distinction between the thesis and physical-computation claims
- Gap: the spoken description needs review by a screen-reader user

## 181 Laplace equation  (score 6)

- [ ] Date: 1780s — status attributed, basis boyer2011
- [⚠] Person: Pierre-Simon Laplace — author, basis unverified
- [ ] Person: Carl Friedrich Gauss — independent, basis gauss1840
- [ ] Person: Bernhard Riemann — independent, basis riemann1851
- [ ] Claim c1 [definition]: the sum of the second partial derivatives of the unknown in each coordinate direction is zero — basis poisson1813
- [ ] Claim c2 [theorem]: a harmonic function equals its average over any sphere round a point, and has no interior maximum or minimum unless it is constant — basis gauss1840
- [⚠] Claim c3 [theorem]: a boundary value problem for the Laplace equation has at most one solution — basis unverified
- [ ] Claim c4 [theorem]: the real and imaginary parts of a holomorphic function are harmonic, so a conformal map carries a Laplace problem from a difficult domain to an easy one — basis riemann1851
- [⚠] Claim c5 [model]: a soap film minimises area, and for small slopes its height is harmonic — basis unverified
- Gap: the Laplace 1780s attribution is verified against published sources but has no entry in research/references.bib (key laplace1785 proposed)
- Gap: the uniqueness and soap-film claims c3 and c5 have no bibliography entry (key evans2010 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 193 Newton’s second law  (score 6)

- [ ] Date: 1687 — status attested, basis newton1687
- [  ] Secondary date: Leonhard Euler (1736) — basis euler1736mechanica
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Ernst Mach — critic, basis mach1883
- [ ] Claim c1 [model]: the net force on a body equals that body's mass times the acceleration the force produces — basis newton1687
- [ ] Claim c2 [model]: force equals the rate of change of momentum, and the three-symbol form is the case of constant mass — basis newton1687
- [ ] Claim c3 [theorem]: the law is a second-order differential equation, so position and velocity at one moment fix the whole future path — basis picard1890
- [ ] Claim c4 [theorem]: in free fall the mass cancels, so all bodies fall with the same acceleration — basis newton1687
- [⚠] Claim c5 [definition]: the equation defines force rather than discovering anything about nature — basis unverified
- Gap: the attribution of the algebraic form to Euler’s Mechanica of 1736 needs a check against the original text; the recorded euler1736 key is Euler’s number-theory memoir, not the Mechanica, and the Mechanica (Euler Archive E015, St Petersburg 1736) is in the bibliography (added 2026-11-27)
- Gap: the paraphrase of Newton’s second law should be compared with the 1687 Latin and a published translation before publication
- Gap: Mach’s critique is verified as Die Mechanik in ihrer Entwickelung (Brockhaus, 1883) but the work is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 212 Mass–energy equivalence  (score 6)

- [ ] Date: 1905 — status attested, basis einstein1905d
- [ ] Person: Albert Einstein — author, basis einstein1905d
- [ ] Claim c1 [theorem]: the rest energy of a body equals its invariant mass times the speed of light squared — basis einstein1905d
- [ ] Claim c2 [theorem]: the mass of a body falls by the emitted energy divided by c squared when it radiates two equal pulses in opposite directions — basis einstein1905d
- [ ] Claim c3 [proof-sketch]: the result follows from conservation of energy and momentum together with the Doppler shift of the emitted pulses — basis einstein1905d
- [⚠] Claim c4 [empirical]: nuclear experiments in the 1930s found reaction products falling short of the starting masses by the amount the released energy requires — basis unverified
- [ ] Claim c5 [theorem]: mass is not conserved separately, because the total energy is conserved and the rest masses of the products need not add up — basis einstein1905d
- Gap: an English translation of the September 1905 paper should be recorded before any quotation from it is used, since the entry paraphrases the argument (the original is in the bibliography as einstein1905d)
- Gap: the 1930s mass-defect confirmations have been checked against Cockcroft and Walton 1932 (Nature 129, 649), which is now recorded in the bibliography (key cockcroftwalton1932)
- Gap: the numerical mass defect uses a round figure of 200 MeV per fission and should be checked against evaluated nuclear data
- Gap: the claim about the proton mass budget needs a particle-physics review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 216 Einstein field equations  (score 6)

- [ ] Date: 1915 — status attested, basis einstein1915
- [  ] Secondary date: David Hilbert (1915) — basis hilbert1915
- [ ] Person: Albert Einstein — author, basis einstein1915
- [ ] Person: David Hilbert — independent, basis hilbert1915
- [ ] Claim c1 [definition]: the field equations equate the Einstein tensor plus the cosmological constant term to the stress-energy tensor, with the factor eight pi G over c to the fourth — basis einstein1915
- [ ] Claim c2 [theorem]: the contracted Bianchi identity makes the left side divergence-free, so conservation of energy and momentum is a consistency condition rather than a separate law — basis carroll2004
- [ ] Claim c3 [model]: in a weak, static field with dust at rest the time-time component reduces to Poisson's equation, which fixes the coefficient — basis einstein1916grundlage
- [ ] Claim c4 [theorem]: ten equations with four identities leave six independent components, two of which describe the two polarisations of a gravitational wave — basis einstein1918
- [⚠] Claim c5 [empirical]: binary pulsar timing, black hole shadows and the acoustic peaks in the microwave background are fits of measured data to solutions of this equation — basis unverified
- Gap: the weak-field reduction is carried out only for dust in the Newtonian gauge, not for a general source
- Gap: the Einstein-Hilbert priority relation has been checked against published scholarship (Hilbert submitted on 20 November 1915, Einstein presented on 25 November), but no history-of-physics source is yet recorded in the bibliography
- Gap: the claim that six components propagate is stated without counting the constraints in detail
- Gap: the curvature radius was rechecked on 2026-11-27; one over the square root of 1.03 times 10 to the minus 22 per square metre is about 10 to the 11 metres, two thirds of an astronomical unit; the body now says so
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 226 de Broglie wavelength  (score 6)

- [ ] Date: 1924–1937 — status attributed, basis debroglie1924
- [  ] Secondary date: George Paget Thomson (1927) — basis thomson1927
- [ ] Person: Louis de Broglie — author, basis debroglie1924
- [ ] Person: Clinton Davisson — independent, basis davisson1927
- [ ] Person: Lester Germer — independent, basis davisson1927
- [ ] Person: George Paget Thomson — independent, basis thomson1927
- [ ] Claim c1 [theorem]: the wavelength associated with a particle of definite momentum is the Planck constant divided by that momentum — basis debroglie1924
- [⚠] Claim c2 [theorem]: momentum generates spatial translations, so the wavelength is the period of the amplitude that describes the particle and not a wobble superposed on it — basis unverified
- [ ] Claim c3 [theorem]: a wave on a circle closes on itself only if its wavelength divides the circumference a whole number of times, which turns the Bohr condition into a statement about a standing wave — basis debroglie1924
- [ ] Claim c4 [empirical]: electrons scattered from nickel show maxima at angles that match a wavelength near a tenth of a nanometre — basis davisson1927
- [ ] Claim c5 [model]: for a slow particle the wavelength falls as the inverse square root of the kinetic energy, and the relativistic form shortens faster at high energy — basis debroglie1924
- Gap: Einstein’s endorsement of the relation needs a primary-source record; recorded as einstein1925 (the second quantum-gas paper, Sitzungsberichte der Preußischen Akademie der Wissenschaften, 1925, pages 3–14)
- Gap: the accident-of-a-broken-vacuum-system story about the Davisson–Germer discovery remains unverified; davisson1927 documents the diffraction but not the laboratory narrative
- Gap: the translation-generator argument of claim c2 rests on the modern formalism and needs a textbook record; recorded as dirac1930 (The Principles of Quantum Mechanics)
- Gap: claims c1, c3 and c5 now carry basis debroglie1924 and c4 carries davisson1927; George Paget Thomson’s 1927 film-diffraction paper is recorded as thomson1927 (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 228 Born rule  (score 6)

- [ ] Date: 1926–1954 — status attributed, basis born1926
- [ ] Person: Max Born — author, basis born1926
- [ ] Person: Paul Dirac — author, basis dirac1927
- [⚠] Person: John von Neumann — author, basis unverified
- [ ] Claim c1 [definition]: the probability of an outcome is the squared modulus of the inner product of its eigenstate with the state — basis born1926
- [⚠] Claim c2 [theorem]: Gleason theorem shows that any probability assignment on the projections of a Hilbert space of dimension three or more, additive on orthogonal families, has this form — basis unverified
- [ ] Claim c3 [theorem]: the squared lengths of the projections onto a complete orthonormal set sum to the squared length of the vector, which is why the probabilities add to one — basis dirac1930
- [ ] Claim c4 [empirical]: repeated measurements are multinomial, so a channel predicted at probability 0.1 gives about 100 events in 1000, with a spread near 10 — basis billingsley1995
- [ ] Claim c5 [theorem]: summing the probabilities over the outcomes at one station removes any dependence on the setting chosen at the other, so entanglement cannot carry a message faster than light — basis griffiths2004
- Gap: the bibliographic details of Born's 1926 paper are verified, but the exact wording of the footnote that introduced the statistical interpretation still needs the primary text
- Gap: Gleason's theorem has been checked against the 1957 paper (Journal of Mathematics and Mechanics 6, 885-893), which is now recorded in the bibliography (key gleason1957)
- Gap: the entry's account of Gleason's theorem needs a mathematical review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 247 Stefan–Boltzmann law  (score 6)

- [ ] Date: 1879–1884 — status attributed, basis stefan1879
- [ ] Person: Josef Stefan — author, basis stefan1879
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1884
- [ ] Person: Max Planck — author, basis planck1900
- [ ] Claim c1 [model]: the total power radiated per unit area by a black body is proportional to the fourth power of its absolute temperature — basis stefan1879
- [⚠] Claim c2 [theorem]: the fourth power follows from the scaling of Planck's distribution, whose shape depends on frequency only through h times nu divided by k times temperature — basis unverified
- [⚠] Claim c3 [theorem]: collecting the constants of the integral expresses the Stefan-Boltzmann constant through Planck's constant, Boltzmann's constant and the speed of light — basis unverified
- [ ] Claim c4 [empirical]: substituting the values of Boltzmann's constant, Planck's constant and the speed of light reproduces the measured constant to ten significant figures — basis codata2022
- Gap: Stefan’s 1879 paper (Sitzungsber. Wien 79, 391–428), its use of Dulong–Petit and Tyndall data, and Boltzmann’s 1884 derivation (Ann. Phys. 258, 291–294) were checked against the bibliography records and history-of-physics accounts; the stefan1879 entry in the bibliography now records the page range 391–428 (updated on 2026-11-27)
- Gap: sigma equals two pi to the fifth k to the fourth over fifteen h cubed c squared, giving 5.6703744192 × 10⁻⁸, was recomputed from the exact SI constants and matches the CODATA 2022 value (codata2022); the Simpson-rule and π⁴/15 checks were recomputed
- Gap: the Sun, Earth and greenhouse figures (6.294 × 10⁷ W m⁻², 3.828 × 10²⁶ W, 390 W m⁻², 238 W m⁻², 254.6 K, the 33 K gap) were recomputed and match
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 252 Price equation  (score 6)

- [ ] Date: 1970 — status attested, basis price1970
- [ ] Person: George Price — author, basis price1970
- [ ] Claim c1 [theorem]: the change in the mean trait equals the covariance between offspring number and trait divided by mean offspring number, plus the offspring-weighted average of the within-family change divided by mean offspring number — basis price1970
- [ ] Claim c2 [definition]: the first term is selection, large when individuals with more offspring also have more or less of the trait, and the second is transmission — basis price1970
- [⚠] Claim c3 [theorem]: the identity is not an approximation or a model but holds for any numbers, so it cannot be wrong and cannot by itself predict anything — basis unverified
- [⚠] Claim c4 [model]: with faithful transmission the change equals the covariance term alone, and with a linear regression of offspring on parent the total is h squared times the selection differential — basis unverified
- Gap: checked 2026-11-27; the 1970 Nature paper was verified, and the relation to Robertson's 1966 secondary theorem was verified via named secondary accounts; bibliography keys for Robertson and for a biography of Price are now recorded (robertson1966, harman2010)
- Gap: checked 2026-11-27; the four-individual example, the imperfect-copying variant and the breeder's-equation numbers were recomputed and are correct
- Gap: the claim that the identity carries no empirical content without a model for fitness and transmission needs an explicit citation in the philosophy of biology literature, proposed to the bibliography owner
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 256 AdS/CFT correspondence  (score 6)

- [ ] Date: 1997 — status attributed, basis maldacena1998
  - Note: 1997 is the preprint; the basis is the 1998 publication
- [ ] Person: Juan Maldacena — author, basis maldacena1998
- [ ] Person: Gerard 't Hooft — author, basis thooft1974
- [ ] Person: Leonard Susskind — author, basis susskind1995
- [ ] Claim c1 [conjecture]: type IIB string theory on anti-de Sitter space is dual to a four-dimensional gauge theory — basis maldacena1998
- [ ] Claim c2 [theorem]: the 't Hooft coupling is related to the curvature radius by lambda equals R to the fourth over l s to the fourth — basis maldacena1998
- [⚠] Claim c3 [theorem]: a black hole's entropy grows with the area of its horizon, not its volume — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the duality is a conjecture; the text says so, but the strength of evidence should be reviewed before publication
- Gap: parameter conventions differ between papers; the relations quoted here are stated up to conventional factors
- Gap: no figure yet: a boundary-versus-bulk diagram would carry most of this entry’s argument
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 019 Fundamental theorem of algebra  (score 5)

- [ ] Date: 1799 — status attested, basis gauss1799
- [ ] Person: Girard — author, basis girard1629
- [⚠] Person: D’Alembert — independent, basis unverified
- [⚠] Person: Euler — independent, basis unverified
- [ ] Person: Gauss — author, basis gauss1799
- [ ] Claim c1 [theorem]: every polynomial with complex coefficients and positive degree has at least one complex root — basis gauss1799
- [ ] Claim c2 [theorem]: a degree n polynomial factors into n linear factors and has exactly n roots counted with multiplicity — basis girard1629
- [ ] Claim c3 [theorem]: the complex numbers are algebraically closed, so no polynomial equation forces a further number system — basis gauss1799
- [ ] Claim c4 [proof-sketch]: the modulus of a nonconstant polynomial attains a minimum, and a nonzero minimum can always be improved, so the minimum is zero — basis argand1806
- Gap: the Girard, d’Alembert, Euler and Gauss attributions are checked against the secondary literature; the d’Alembert 1746 and Euler 1749 and 1751 papers remain outside the bibliography (now recorded in the bibliography as dalembert1746 and euler1751)
- Gap: the analysis in the insight and demonstration needs review by a complex-analysis specialist
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 027 Burnside’s lemma  (score 5)

- [ ] Date: 1897 — status attributed, basis burnside1897
- [⚠] Secondary date: Cauchy (1845) — basis unverified
- [  ] Secondary date: Frobenius (1887) — basis frobenius1887
- [ ] Person: Burnside — author, basis burnside1897
- [ ] Person: Frobenius — independent, basis frobenius1887
- [⚠] Person: Cauchy — independent, basis unverified
- [ ] Claim c1 [theorem]: the number of orbits equals the average, over the group, of the number of objects each element fixes — basis burnside1897
- [ ] Claim c2 [theorem]: counting the pairs of a group element and an object it fixes by elements and by orbits gives the same total — basis burnside1897
- [ ] Claim c3 [definition]: an orbit is the set of objects that the group carries one object into, and the orbits partition the set — basis burnside1897
- [ ] Claim c4 [empirical]: a cube with three colours has fifty-seven genuinely different colourings once rotations are identified — basis polya1937
- Gap: the Burnside, Frobenius and Cauchy attributions are checked against the secondary literature; the Cauchy 1845 memoir remains outside the bibliography (now recorded in the bibliography as cauchy1845)
- Gap: the conjugation action that yields the class count is described but not worked through
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 035 Law of sines  (score 5)

- [ ] Date: 13th century — status attributed, basis tusi1260
- [ ] Person: Nasir al-Din al-Tusi — author, basis tusi1260
- [ ] Person: Regiomontanus — author, basis regiomontanus1533
- [ ] Person: Ptolemy — author, basis ptolemy1984
- [ ] Claim c1 [theorem]: each side divided by the sine of its opposite angle takes the same value for all three sides — basis vanbrummelen2013
- [ ] Claim c2 [theorem]: the common value of the three ratios is twice the radius of the circumscribed circle — basis ptolemy1984
- [ ] Claim c3 [theorem]: when one angle is right the side opposite it is a diameter of the circumcircle — basis euclid1908
- [⚠] Claim c4 [theorem]: a side and its opposite angle determine the circumcircle, so one measured length and a chain of angles fix every other length — basis unverified
- [⚠] Claim c5 [theorem]: two sides and an angle opposite one of them can yield two different triangles — basis unverified
- Gap: the attributions to Nasir al-Din al-Tusi and the printing history of De triangulis need primary-source checking beyond the bibliographic records
- Gap: claims c4 and c5, the triangulation principle and the two-solution case, lack bibliography sources, though the two-solution arithmetic was rechecked in this pass and agrees
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 052 Fundamental theorem of calculus  (score 5)

- [ ] Date: 1670 — status attested, basis barrow1670
- [  ] Secondary date: Newton (1669) — basis newton1711
- [ ] Person: Barrow — author, basis barrow1670
- [ ] Person: Newton — independent, basis newton1711
- [ ] Person: Leibniz — independent, basis leibniz1684
- [ ] Person: Cauchy — author, basis cauchy1823
- [ ] Claim c1 [theorem]: the integral of a derivative over an interval equals the net change in the function between the endpoints — basis cauchy1823
- [ ] Claim c2 [theorem]: differentiating the accumulation function returns the integrand wherever the integrand is continuous — basis cauchy1823
- [ ] Claim c3 [proof-sketch]: the proof is telescoping, because the increments sum to the difference of the endpoint values — basis cauchy1823
- [⚠] Claim c4 [empirical]: Riemann sums for three x squared on the interval from zero to two approach eight, the value the antiderivative gives — basis unverified
- [ ] Claim c5 [theorem]: a density is the derivative of its distribution function — basis cauchy1823
- Gap: the claim that the theorem was used as a technique before it was stated as a theorem needs a history-of-mathematics source
- Gap: the Volterra example is verified against Volterra’s 1881 memoir in the Giornale di Matematiche (volume 19); a bib entry is recorded (added 2026-11-27)
- Gap: the dates for Leibniz’s integral sign (manuscripts 1675, print 1686) are standard but rest on no recorded source
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 059 Riemann integral  (score 5)

- [ ] Date: 1854 — status attributed, basis riemann1867
  - Note: 1854 is the lecture; the basis is the posthumous 1867 publication
- [ ] Person: Riemann — author, basis riemann1867
- [ ] Person: Cauchy — author, basis cauchy1823
- [ ] Person: Darboux — author, basis darboux1875
- [ ] Claim c1 [definition]: the integral is the limit of sums over partitions, the same for every fine enough partition and every choice of sample points — basis spivak1994
- [ ] Claim c2 [theorem]: a bounded function is integrable exactly when the gap between the upper and lower sums can be made arbitrarily small — basis darboux1875
- [ ] Claim c3 [theorem]: continuity is not required, since a function may jump at many points and remain integrable — basis spivak1994
- [ ] Claim c4 [theorem]: the function that is one on the rationals and zero elsewhere has no Riemann integral — basis spivak1994
- [⚠] Claim c5 [theorem]: Riemann integrable functions are not closed under pointwise limits — basis unverified
- Gap: the dates of Cauchy’s 1823 Résumé, Riemann’s 1854 lecture and its 1867 publication, and Darboux’s 1875 memoir are now checked against cauchy1823, riemann1867 and darboux1875
- Gap: claim c5, the failure of closure under pointwise limits, was rechecked in this pass and is correct; it lacks a bibliography source, now recorded in the bibliography as bartle2011
- Gap: claims c1, c3 and c4 now rest on spivak1994 and claim c2 on darboux1875
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 067 Euler’s identity  (score 5)

- [ ] Date: 1748 — status attested, basis euler1748
- [  ] Secondary date: Roger Cotes (1714) — basis cotes1714
- [ ] Person: Leonhard Euler — author, basis euler1748
- [ ] Person: Roger Cotes — independent, basis cotes1714
- [ ] Person: David Wells — critic, basis wells1988
- [ ] Claim c1 [theorem]: e to the power i pi, plus one, equals zero — basis euler1748
- [ ] Claim c2 [theorem]: the exponential of an imaginary number turns into a rotation of the unit circle — basis euler1748
- [⚠] Claim c3 [analogy]: the identity joins five fundamental constants — basis unverified
- Gap: mathematical review by the author not yet recorded
- Gap: the Peirce quotation is reported at second hand and needs a primary source before publication
- Gap: 'five fundamental constants' is rhetorical: 1 and 0 are identities, not measured constants. The text says so explicitly; check the author is content with that correction
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 072 Cauchy–Riemann equations  (score 5)

- [ ] Date: 1851 — status attributed, basis riemann1851
- [ ] Person: Jean le Rond d’Alembert — author, basis dalembert1752
- [ ] Person: Augustin-Louis Cauchy — independent, basis cauchy1825
- [ ] Person: Bernhard Riemann — independent, basis riemann1851
- [ ] Claim c1 [theorem]: the partial derivative of u with respect to x equals the partial derivative of v with respect to y, and the partial derivative of u with respect to y equals minus that of v with respect to x — basis riemann1851
- [ ] Claim c2 [theorem]: the derivative of a complex function is multiplication by a complex number, a rotation combined with a scaling — basis riemann1851
- [⚠] Claim c3 [theorem]: the equations can hold at one point without the function being analytic there — basis unverified
- [ ] Claim c4 [theorem]: the real and imaginary parts of an analytic function are harmonic — basis riemann1851
- [⚠] Claim c5 [theorem]: the Jacobian determinant of an analytic map equals the square of the modulus of its derivative — basis unverified
- Gap: the converse direction is stated with its standard continuity hypothesis and is not proved in full here
- Gap: the priority account is verified (d’Alembert 1752, Cauchy 1814/1825, Riemann 1851); a bibliography entry for Cauchy's 1814 memoir is recorded (cauchy1814, added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 081 Modular arithmetic  (score 5)

- [ ] Date: 1801 — status attested, basis gauss1801
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Claim c1 [definition]: a is congruent to b modulo n exactly when n divides the difference a minus b — basis gauss1801
- [ ] Claim c2 [theorem]: congruence is an equivalence relation, so the integers split into n residue classes — basis gauss1801
- [ ] Claim c3 [theorem]: addition and multiplication respect congruence, so a sum or product can be computed from the residues — basis gauss1801
- [⚠] Claim c4 [theorem]: division by a class that shares a factor with the modulus fails, and cancellation is then invalid — basis unverified
- [⚠] Claim c5 [theorem]: the residue classes modulo n form a commutative ring under the inherited operations — basis unverified
- Gap: checked in verification wave - the congruence notation, its reflexivity and transitivity, the residue classes and the compatibility of addition and multiplication were verified against the Clarke translation of the Disquisitiones Arithmeticae (articles 1-8); the worked arithmetic in the demonstration was recomputed independently
- Gap: the ISBN-10 check-digit claim is correct as mathematics (the weights one through ten are all coprime to eleven, and adjacent weights differ by one) but still lacks a standards reference in research/references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 093 Riemann hypothesis  (score 5)

- [ ] Date: 1859 — status attested, basis riemann1859
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [ ] Claim c1 [conjecture]: every non-trivial zero of the zeta function has real part one half — basis riemann1859
- [ ] Claim c2 [theorem]: the prime number theorem was proved without the hypothesis — basis hadamard1896
- [⚠] Claim c3 [theorem]: the hypothesis controls the size of the error in the prime counting function — basis unverified
- Gap: checked in verification wave - the 1859 paper (Monatsberichte der Koeniglich Preussischen Akademie, November 1859) was consulted in transcription; it states the hypothesis (all roots of xi real), gives the trivial zeros at the negative even integers and locates the nontrivial zeros in the critical strip; the 1896 Hadamard and de la Vallee Poussin proofs of the prime number theorem, which did not use the hypothesis, were verified
- Gap: the conditional error-bound claim has no recorded source in research/references.bib yet; a von Koch 1901 bibliography entry is proposed
- Gap: an independent number-theory review is required for the explicit-formula discussion
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 103 Spectral theorem  (score 5)

- [ ] Date: 1829–1855 — status attributed, basis cauchy1829
  - Note: Cauchy's 1829 Exercices de mathematiques paper; Hermite's extension is Comptes Rendus 41 (1855) 181-183
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1829
- [ ] Person: Charles Hermite — author, basis hermite1855
- [ ] Person: David Hilbert — author, basis hilbert1904
- [⚠] Person: John von Neumann — author, basis unverified
- [⚠] Claim c1 [theorem]: a self-adjoint operator on a finite-dimensional inner-product space has an orthonormal basis of eigenvectors — basis unverified
- [ ] Claim c2 [theorem]: every eigenvalue of a self-adjoint operator is real — basis cauchy1829
- [⚠] Claim c3 [theorem]: eigenvectors belonging to distinct eigenvalues are orthogonal — basis unverified
- [ ] Claim c4 [proof-sketch]: a real symmetric matrix attains the maximum of its quadratic form on the unit sphere at an eigenvector, by Lagrange multipliers — basis cauchy1829
- [ ] Claim c5 [theorem]: a real symmetric matrix factors as Q D Q transpose, with Q orthogonal and D diagonal — basis cauchy1829
- Gap: a bibliography entry for von Neumann's Mathematische Annalen 102 (1930) paper is still to be added; Hilbert's basis (hilbert1904) is already recorded
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 107 Cholesky decomposition  (score 5)

- [ ] Date: 1924 — status attributed, basis cholesky1924
- [ ] Person: André-Louis Cholesky — author, basis cholesky1924
- [ ] Claim c1 [theorem]: a real symmetric positive-definite matrix has a unique lower triangular factor with a positive diagonal whose product with its transpose is the matrix — basis golub2013
- [ ] Claim c2 [theorem]: a symmetric matrix is positive definite exactly when all its eigenvalues are positive, and exactly when all its leading principal minors are positive — basis hornjohnson2013
- [ ] Claim c3 [theorem]: the run fails at a specific entry when the matrix is not positive definite, so the factorisation is a decomposition and a test at once — basis golub2013
- [⚠] Claim c4 [theorem]: the change of variable by the transpose of L turns the quadratic form into a sum of squares — basis unverified
- [⚠] Claim c5 [theorem]: if z has independent unit-variance entries then the covariance of L z is A, and the squared diagonal entry is the variance left after the earlier variables — basis unverified
- Gap: checked in verification wave - Cholesky died on 31 August 1918 and the method was published by Commandant Benoit in the Bulletin geodesique, volume 2 (1924), pages 67-77, matching the recorded basis; claims c1 and c3 were verified against Golub and Van Loan, Matrix Computations, fourth edition (the Cholesky factorisation theorem and its breakdown behaviour); claim c2 was verified against Horn and Johnson, Matrix Analysis (Sylvester’s criterion and the eigenvalue characterisation); the worked arithmetic in the demonstration was recomputed independently
- Gap: the flop counts (n cubed over three against two n cubed over three) and the backward-stability claim were checked against Golub and Van Loan but still lack an independent numerical review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 109 Principal component analysis  (score 5)

- [ ] Date: 1901 — status attributed, basis pearson1901
- [ ] Person: Karl Pearson — author, basis pearson1901
- [ ] Person: Harold Hotelling — author, basis hotelling1933
- [ ] Claim c1 [theorem]: the directions of greatest variance are the eigenvectors of the covariance matrix, and the variance along each is the matching eigenvalue — basis hornjohnson2013
- [⚠] Claim c2 [definition]: the covariance matrix is X transpose X over n minus one, of size p by p and symmetric — basis unverified
- [ ] Claim c3 [theorem]: the components are ordered because each is the maximum of the projected variance subject to unit length — basis hornjohnson2013
- [ ] Claim c4 [theorem]: the ratio of the first k eigenvalues to the trace is the fraction of variance carried by the first k components — basis hornjohnson2013
- [⚠] Claim c5 [theorem]: rescaling the columns changes the eigenvectors, so variables in different units can be dominated by the largest numerical spread — basis unverified
- Gap: checked in verification wave - Pearson 1901 (Philosophical Magazine, series 6, volume 2, pages 559-572) and Hotelling 1933 (Journal of Educational Psychology, volume 24, pages 417-441 and 498-520) were verified against the recorded works and secondary accounts; the variance-maximisation claims were verified against Horn and Johnson, Matrix Analysis, section 4.2 (Rayleigh-Ritz and Courant-Fischer); the worked arithmetic in the demonstration was recomputed independently
- Gap: the statistical reading needs review by a statistician, since the entry proves a theorem about a matrix and not a claim about a population
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 112 Perron–Frobenius theorem  (score 5)

- [ ] Date: 1907–1912 — status attributed, basis perron1907
  - Note: Perron, Mathematische Annalen 64 (1907) 248-263; Frobenius, Sitzungsberichte der Koeniglich Preussischen Akademie der Wissenschaften (1912) 456-477
- [ ] Person: Oskar Perron — author, basis perron1907
- [ ] Person: Georg Frobenius — author, basis frobenius1912
- [ ] Claim c1 [theorem]: a strictly positive square matrix has a real eigenvalue larger in modulus than every other, of algebraic multiplicity one — basis perron1907
- [ ] Claim c2 [theorem]: for a non-negative irreducible matrix the conclusion survives with a non-strict inequality — basis frobenius1912
- [ ] Claim c3 [theorem]: the matching eigenvector can be chosen with strictly positive entries, as can a left eigenvector — basis perron1907
- [⚠] Claim c4 [theorem]: the normalised iterates converge to a multiple of the Perron vector for any positive starting vector — basis unverified
- [⚠] Claim c5 [theorem]: the root lies between the smallest and the largest row sum — basis unverified
- [⚠] Claim c6 [theorem]: a positive stochastic matrix has root one, and its Perron vector is the stationary distribution — basis unverified
- Gap: the PageRank application rests on Brin and Page (1998) and the demographic use on Leslie (1945); bibliography entries for both are still to be added
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 121 Rings and ideals  (score 5)

- [ ] Date: 1871 — status attributed, basis dedekind1871
  - Note: ideals first appear in Supplement X to the second edition of Dirichlet's Vorlesungen ueber Zahlentheorie (1871)
- [ ] Person: Dedekind — author, basis dedekind1871
- [ ] Person: Kummer — author, basis kummer1847
- [⚠] Claim c1 [definition]: A ring is a set whose addition makes it an abelian group and whose multiplication is associative and distributes over the addition — basis unverified
- [ ] Claim c2 [definition]: An ideal is an additive subgroup closed under multiplication by every element of the ring on both sides — basis dedekind1871
- [⚠] Claim c3 [theorem]: The quotient of a ring by an ideal is a ring exactly when the ideal absorbs products on both sides — basis unverified
- [⚠] Claim c4 [theorem]: A left ideal need not be two-sided, as the matrices whose second column is zero show — basis unverified
- [ ] Claim c5 [theorem]: In the integers adjoined the square root of minus five, six has two distinct factorisations into irreducibles — basis dedekind1871
- [ ] Claim c6 [theorem]: The two factorisations of six become the same list of prime ideals grouped two ways, which is how ideals restore unique factorisation — basis dedekind1871
- Gap: the demonstration's ideal factorisation of six was corrected on 2026-11-27; the second grouping now reads P Q times P-bar Q-bar, which is what makes the two groupings differ
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 125 Abel–Ruffini theorem  (score 5)

- [ ] Date: 1799–1824 — status attributed, basis ruffini1799
- [ ] Person: Paolo Ruffini — author, basis ruffini1799
- [ ] Person: Niels Henrik Abel — author, basis abel1824
- [ ] Person: Évariste Galois — author, basis galois1846
- [⚠] Person: Hermite — independent, basis unverified
- [ ] Claim c1 [theorem]: No expression built from the coefficients by arithmetic and the extraction of n-th roots returns all the roots of every polynomial of degree five or more — basis abel1824
- [ ] Claim c2 [theorem]: Adjoining an n-th root is an abelian step, so a radical formula would give a chain of subgroups with abelian quotients — basis galois1846
- [ ] Claim c3 [theorem]: The symmetric group on five letters is not solvable, because its derived series stops at the alternating group and never reaches the identity — basis galois1846
- [ ] Claim c4 [theorem]: The general quintic has the symmetric group on five letters as its Galois group — basis galois1846
- [ ] Claim c5 [theorem]: The theorem concerns the general equation rather than every equation, since x to the fifth minus two is solvable by radicals — basis galois1846
- Gap: the extent of the gap in Ruffini's 1799 argument, and its priority relation to Abel's 1824 memoir, need checking against the originals
- Gap: the fixed-field argument for the general quintic is sound (the coefficients are the elementary symmetric functions of the roots, so the fixed field of all permutations is the coefficient field); a bibliography entry for Abel's 1826 Crelle paper, which extends the impossibility beyond degree five (key abel1826b, added 2026-11-27), is recorded
- Gap: Hermite's 1858 solution is verified (Sur la résolution de l'équation du cinquième degré, Comptes rendus 46, 1858, pp. 508–515); a bibliography entry (key hermite1858 added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 135 Hairy-ball theorem  (score 5)

- [ ] Date: 1926 — status attributed, basis hopf1927
  - Note: the paper was received 11 August 1925 and published in Mathematische Annalen 96 (1927) 225-250; it is often cited as 1926 (e.g. Encyclopedia of Mathematics, Poincare-Hopf theorem), which is why the display year is 1926
- [  ] Secondary date: Henri Poincaré (1881) — basis poincare1881
- [ ] Person: Heinz Hopf — author, basis hopf1927
- [ ] Person: Henri Poincaré — independent, basis poincare1881
- [ ] Claim c1 [theorem]: every continuous tangent vector field on an even-dimensional sphere has at least one zero — basis hopf1927
- [ ] Claim c2 [theorem]: the sum of the indices of the zeros equals the Euler characteristic of the surface — basis hopf1927
- [⚠] Claim c3 [theorem]: a zero of index plus one cannot disappear while the field changes continuously — basis unverified
- [ ] Claim c4 [theorem]: a closed manifold admits a field with no zeros exactly when its Euler characteristic vanishes — basis hopf1927
- [⚠] Claim c5 [theorem]: the three-sphere carries a continuous tangent field with no zeros — basis unverified
- Gap: wave 4 verification (2026-11-27): Hopf's paper was checked from the printed text (received 11 August 1925, published Math. Ann. 96, 1927, 225-250); the paper credits Poincare with the surface case and Brouwer with the sphere case; the record's submission year is 1925, and the popular citation year 1926 explains the display
- Gap: the origin and first appearance of the name hairy-ball theorem are not established here
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 156 Jensen’s inequality  (score 5)

- [ ] Date: 1906 — status attested, basis jensen1906
- [ ] Person: Johan Jensen — author, basis jensen1906
- [ ] Claim c1 [theorem]: for a convex function, the function applied to the expectation is at most the expectation of the function — basis jensen1906
- [⚠] Claim c2 [theorem]: the proof is the supporting line at the mean, which touches the graph there and lies below it everywhere, so the linear term averages to zero — basis unverified
- [⚠] Claim c3 [theorem]: the gap between the two sides is approximately one half the second derivative at the mean times the variance — basis unverified
- [⚠] Claim c4 [theorem]: equality holds when the variable is constant, or when the function is affine on the smallest interval carrying the mass — basis unverified
- [ ] Claim c5 [theorem]: the Gibbs inequality follows by applying Jensen to minus the logarithm, so a relative entropy is never negative — basis gibbs1902
- [ ] Claim c6 [theorem]: the arithmetic and geometric mean inequality, and the Cauchy-Schwarz inequality, are special cases of the same gap — basis jensen1906
- Gap: the supporting-line proof (c2), the second-order gap (c3) and the equality conditions (c4) are now supported by blitzsteinhwang2019 in the bibliography
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 172 Halting problem  (score 5)

- [ ] Date: 1936 — status attested, basis turing1936
- [ ] Person: Alan Turing — author, basis turing1936
- [ ] Person: Alonzo Church — independent, basis church1936
- [ ] Claim c1 [theorem]: there is no Turing machine which, given a description of a machine and an input, always halts and answers yes exactly when the machine halts on that input — basis turing1936
- [ ] Claim c2 [theorem]: the halting set is computably enumerable, since running the program gives a yes in finite time when it halts, while no certificate of non-halting is available in finite time for every input — basis turing1936
- [⚠] Claim c3 [theorem]: fixing a number of steps makes the question decidable, so the impossibility comes from the absence of a bound rather than from any inability to simulate — basis unverified
- [ ] Claim c4 [proof-sketch]: a machine built from a supposed decider halts exactly when the decider says it does not, so the decider is refuted on the pair consisting of that machine and its own description — basis turing1936
- [ ] Claim c5 [theorem]: no general termination checker can exist, and the same argument rules out a perfect detector of malicious software — basis turing1936
- Gap: checked in wave 4 - Turing 1936 section 8 read against the paper text (his term circular machine confirmed); Church 1936 concurrent unsolvability verified; the diagonal demonstration re-checked
- Gap: the malware-detector application is standard folklore and needs a named source before publication
- Gap: the claim that no proof decides the general case is a theorem about Turing machines and its transfer to informal algorithms rests on a thesis that needs review
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 188 Lorenz equations  (score 5)

- [ ] Date: 1963 — status attested, basis lorenz1963
- [ ] Person: Edward Lorenz — author, basis lorenz1963
- [ ] Person: Barry Saltzman — independent, basis saltzman1962
- [ ] Claim c1 [definition]: three coupled first-order equations with quadratic nonlinearity determine the motion, and the right side contains no explicit time — basis lorenz1963
- [ ] Claim c2 [theorem]: the system has a pair of nonzero fixed points that exist only when the parameter rho exceeds one — basis lorenz1963
- [ ] Claim c3 [theorem]: the divergence of the field is a negative constant, so volumes contract everywhere and the flow is dissipative — basis lorenz1963
- [ ] Claim c4 [theorem]: near the origin the linearisation is a saddle, with one contracting direction and two expanding ones, and the quadratic terms fold the orbits back into a bounded region — basis lorenz1963
- [⚠] Claim c5 [empirical]: two trajectories starting a tiny distance apart separate exponentially, with a largest Lyapunov exponent near zero point eight nine — basis unverified
- [ ] Claim c6 [model]: a deterministic system with three variables and no noise can be unpredictable, so unpredictability is not evidence of a complicated cause — basis lorenz1963
- Gap: Lorenz’s recollection of the rounded printout needs a primary source before it is printed as history
- Gap: the demonstration’s linearisation at the origin and the insight section’s saddle account were corrected on 2026-11-27 after verification; the characteristic polynomial has constant term −720 with eigenvalues −22.83, −2.667 and +11.83 (two contracting, one expanding)
- Gap: the Saltzman 1962 paper that supplies the seven-equation convection model is in the bibliography (added 2026-11-27) (J. Atmos. Sci. 19, 329–341)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 192 KAM theorem  (score 5)

- [ ] Date: 1954–1963 — status attributed, basis kolmogorov1954
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1954
- [ ] Person: Vladimir Arnold — author, basis arnold1963
- [⚠] Person: Jürgen Moser — independent, basis unverified
- [ ] Claim c1 [theorem]: for a small enough perturbation a set of invariant tori of positive measure survives, deformed, carrying the same frequencies — basis arnold1963
- [ ] Claim c2 [definition]: the surviving frequencies satisfy a Diophantine condition, a lower bound on how small a combination of the frequency vector with integer vectors can become — basis arnold1963
- [ ] Claim c3 [theorem]: the tori that are destroyed sit near rational frequency relations, and what remains is a Cantor set of tori together with a web of chaotic layers — basis arnold1963
- [ ] Claim c4 [proof-sketch]: the obstruction is the small-divisor problem, because solving for the correction mode by mode divides by a combination of frequencies that can be arbitrarily small — basis arnold1963
- [ ] Claim c5 [theorem]: the Diophantine frequencies have full measure, which is where the positive-measure conclusion comes from — basis arnold1963
- Gap: the historical attributions have been checked against the recorded works, and Moser's 1962 twist-map paper is now recorded in the bibliography (key moser1962)
- Gap: the claim that the lost tori leave a web of chaotic layers is stated qualitatively and needs a dedicated source
- Gap: the claim about plasma and accelerator applications is stated generally and needs a specific, checkable source
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 198 Conservation of angular momentum  (score 5)

- [ ] Date: 17th century — status attributed, basis newton1687
  - Note: the body dates the law to the Principia without naming the year; 1687 is the year of the basis
- [  ] Secondary date: Emmy Noether (1918) — basis noether1918
- [ ] Person: Isaac Newton — author, basis newton1687
- [ ] Person: Johannes Kepler — independent, basis kepler1609
- [ ] Person: Emmy Noether — author, basis noether1918
- [ ] Claim c1 [model]: for an isolated system, measured about a fixed point, the total angular momentum does not change with time — basis newton1687
- [ ] Claim c2 [theorem]: if the net external torque about a point is zero, the angular momentum about that point is constant, as a theorem of Newtonian mechanics resting on the third law — basis newton1687
- [ ] Claim c3 [theorem]: the moment of inertia is not a property of the body alone, so a skater who draws in her arms spins faster while the angular momentum holds — basis goldstein2002
- [ ] Claim c4 [theorem]: Kepler's second law, equal areas in equal times, is angular momentum conservation for a central force — basis newton1687
- [⚠] Claim c5 [model]: a cloud collapsing under its own gravity flattens into a disk because it conserves its angular momentum — basis unverified
- [⚠] Claim c6 [empirical]: a falling cat has zero angular momentum about its centre of mass and lands on its feet by changing shape in sequence — basis unverified
- Gap: the attribution of the vector formulation to eighteenth-century rigid-body mechanics awaits a check against the primary texts; Euler’s Theoria motus corporum solidorum (1765) is not in the bibliography
- Gap: the claim that internal torques cancel needs a careful statement of the strong form of Newton’s third law, which the entry currently assumes
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 201 Hamilton’s equations  (score 5)

- [ ] Date: 1834 — status attributed, basis hamilton1834
  - Note: 1834 is the presentation to the British Association at the Edinburgh meeting; the basis is the 1834 paper; the BAAS report (pp. 513–518) belongs to the 1834 Edinburgh meeting
- [ ] Person: William Rowan Hamilton — author, basis hamilton1834
- [ ] Person: Carl Gustav Jacob Jacobi — author, basis jacobi1837
- [ ] Claim c1 [theorem]: q dot equals the partial derivative of H with respect to p, and p dot equals minus the partial derivative of H with respect to q — basis hamilton1834
- [ ] Claim c2 [definition]: the Hamiltonian is defined by the Legendre transform p times q dot minus L, and equals the total energy when L is kinetic minus potential — basis hamilton1834
- [ ] Claim c3 [theorem]: phase space is the set of all possible states, and through each point of it passes exactly one trajectory — basis poincare1881
- [⚠] Claim c4 [theorem]: the flow preserves area, which is Liouville's theorem in its smallest instance — basis unverified
- [ ] Claim c5 [theorem]: the motion stays on a level set of H, so energy conservation is a property of the flow — basis hamilton1834
- [ ] Claim c6 [model]: the Poisson bracket of two quantities becomes their commutator in quantum mechanics, and the Hamiltonian becomes the operator that generates time evolution — basis dirac1925
- Gap: the dating and titles of Hamilton’s two papers are verified (Phil. Trans. R. Soc. 124 (1834) 247–308 and 125 (1835) 95–144); the body's British Association date was corrected to the 1834 Edinburgh BAAS report (pp. 513–518) on 2026-11-27
- Gap: the attribution of the term symplectic to twentieth-century geometry needs a citable source
- Gap: Liouville’s phase-volume theorem is verified as the 1838 note (J. Math. Pures Appl. 3, 342–349); the bibliography’s liouville1836 is a different memoir and the 1838 note is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 207 Bernoulli equation  (score 5)

- [ ] Date: 1738 — status attested, basis bernoulli1738
- [ ] Person: Daniel Bernoulli — author, basis bernoulli1738
- [ ] Person: Leonhard Euler — author, basis euler1757
- [ ] Claim c1 [model]: pressure plus one half the density times the speed squared plus the density times g times height is constant along a streamline — basis bernoulli1738
- [ ] Claim c2 [theorem]: the constant is the same across the whole flow only when the flow is irrotational — basis batchelor1967
- [ ] Claim c3 [proof-sketch]: the equation is the work-energy theorem for a fluid element, written per unit volume — basis batchelor1967
- [ ] Claim c4 [theorem]: where a pipe narrows the fluid speeds up and the pressure falls — basis batchelor1967
- [ ] Claim c5 [empirical]: the equation fails in a gas above roughly a third of the speed of sound, because density changes along the streamline — basis batchelor1967
- [ ] Claim c6 [model]: a wing is not explained by the equation alone, which relates speed to pressure while the speed field comes from the circulation the wing's shape and angle of attack generate — basis babinsky2003
- Gap: the attribution of the streamline integral to Bernoulli rather than to Euler needs primary-source checking
- Gap: the claim that Bernoulli’s equation does not by itself explain aerodynamic lift is stated without a full aerodynamic argument
- Gap: the derivation assumes constant density, which fails for gases above roughly a third of the speed of sound
- Gap: claims c2 to c5 now carry basis batchelor1967 (An Introduction to Fluid Dynamics, Cambridge University Press, 1967) and c6 carries babinsky2003 (How do wings work?, Physics Education 38, 497-503); both added 2026-11-27
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 215 Geodesic equation  (score 5)

- [ ] Date: 1913 — status attested, basis einsteingrossmann1913
- [ ] Person: Christoffel — author, basis christoffel1869
- [ ] Person: Albert Einstein — author, basis einsteingrossmann1913
- [ ] Person: Marcel Grossmann — author, basis einsteingrossmann1913
- [⚠] Claim c1 [definition]: a geodesic is the curve whose tangent is parallel-transported along itself, so the path never turns relative to the geometry it inhabits — basis unverified
- [ ] Claim c2 [proof-sketch]: the Christoffel term cancels the piece that the second derivative picks up under a change of coordinates, so a vanishing left side means the same thing in every chart — basis einsteingrossmann1913
- [ ] Claim c3 [theorem]: contracting with the metric turns the equation into the Euler–Lagrange equation of the length functional, so the path of greatest proper time and the path of zero acceleration coincide — basis einsteingrossmann1913
- [ ] Claim c4 [theorem]: no mass appears in the equation, so a dust grain and a photon follow the same geodesics — basis einsteingrossmann1913
- [ ] Claim c5 [model]: slow motion in the Schwarzschild metric reduces to Newtonian free fall, giving 9.82 metres per second squared at the Earth's surface — basis schwarzschild1916
- Gap: the reduction from the full geodesic equation to Newtonian motion is checked for radial motion only
- Gap: the Christoffel symbols for the two-sphere are quoted without showing every metric derivative
- Gap: the 1913 Einstein–Grossmann attribution is verified (the Entwurf derives the point-particle equation of motion from the variational principle and its Newtonian limit); the 1938 Einstein–Infeld–Hoffmann argument still needs a primary source; Christoffel’s 1869 memoir (Crelle 70, 46–70) is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 236 Feynman path integral  (score 5)

- [ ] Date: 1933–1965 — status attributed, basis dirac1933
- [ ] Person: Paul Dirac — author, basis dirac1933
- [ ] Person: Richard Feynman — author, basis feynman1948
- [ ] Claim c1 [definition]: the amplitude for a particle to travel between two points is the sum over all paths of e to the power i times the action of the path divided by h bar — basis feynman1948
- [ ] Claim c2 [theorem]: every path passes through exactly one position at an intermediate time, so the propagator composes as an integral over that position of the two half propagators — basis feynman1948
- [ ] Claim c3 [theorem]: differentiating the composition property with respect to time gives the Schrodinger equation — basis feynman1948
- [ ] Claim c4 [model]: the stationary-phase approximation reproduces classical mechanics, because far from the classical path the phase winds through many turns and the contributions cancel — basis feynman1948
- [ ] Claim c5 [theorem]: the exact kernel for a free particle is the square root of m over two pi i h bar T times the exponential of i m times the displacement squared over two h bar T — basis feynman1948
- [⚠] Claim c6 [theorem]: continuing to imaginary time turns the weight into a positive weight, and the path integral becomes the partition function of a statistical system — basis unverified
- Gap: the path-integral measure and the time-slicing limit are described informally and need a rigorous treatment
- Gap: the numerical examples use a free particle only and do not test an interacting theory
- Gap: the imaginary-time connection has been checked against Feynman and Hibbs 1965 (chapter 10), which is now recorded in the bibliography (key feynmanhibbs1965)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 246 Gibbs free energy  (score 5)

- [ ] Date: 1870s — status attributed, basis gibbs1876
- [  ] Secondary date: Hermann von Helmholtz (1880) — basis helmholtz1882
- [ ] Person: Josiah Willard Gibbs — author, basis gibbs1876
- [ ] Person: Hermann von Helmholtz — independent, basis helmholtz1882
- [ ] Person: Gilbert N. Lewis — populariser, basis lewis1923
- [ ] Person: Merle Randall — populariser, basis lewis1923
- [ ] Claim c1 [definition]: the Gibbs free energy equals the enthalpy minus temperature times the entropy — basis gibbs1876
- [ ] Claim c2 [theorem]: at constant temperature and pressure a spontaneous change has a negative change in free energy, equilibrium has zero, and a positive change does not happen — basis gibbs1876
- [ ] Claim c3 [theorem]: that criterion is the second law rewritten for a system held at fixed temperature and pressure, since minimising the free energy maximises the entropy of system plus surroundings — basis gibbs1876
- [ ] Claim c4 [theorem]: the standard free-energy change equals minus the gas constant times temperature times the logarithm of the equilibrium constant — basis lewis1923
- [⚠] Claim c5 [model]: the crossover between ice and water lies at the enthalpy of fusion divided by the entropy of fusion, 273.2 kelvin, within a tenth of a kelvin of the measured melting point — basis unverified
- Gap: Gibbs’s memoir is recorded as gibbs1876 (Transactions of the Connecticut Academy 3, 108–248, second part 1878); Helmholtz’s parallel treatment is recorded as helmholtz1882 (added 2026-11-27) (Sitzungsberichte der Königlich Preußischen Akademie der Wissenschaften zu Berlin, 1882, pages 22–39) (added 2026-11-27)
- Gap: the thermochemical values for ice and for ATP hydrolysis are standard tabulated values and the arithmetic checked out during this review; table sources are recorded (added 2026-11-27) (crc2023, CRC Handbook of Chemistry and Physics; lehninger2017, Principles of Biochemistry) (added 2026-11-27)
- Gap: claims c1–c3 now carry basis gibbs1876 and c4 carries lewis1923; c5 remains unsourced pending the handbook records above
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 253 Nash equilibrium  (score 5)

- [ ] Date: 1950–1951 — status attributed, basis nash1950
- [  ] Secondary date: Antoine Augustin Cournot (1838) — basis cournot1838
- [ ] Person: John Nash — author, basis nash1950
- [ ] Person: Antoine Augustin Cournot — independent, basis cournot1838
- [ ] Person: John von Neumann — author, basis vnm1944
- [ ] Person: Oskar Morgenstern — author, basis vnm1944
- [ ] Person: Shizuo Kakutani — author, basis kakutani1941
- [ ] Claim c1 [definition]: a profile of strategies is an equilibrium when no player can gain by a unilateral deviation, with the choices of everyone else held fixed — basis nash1951
- [ ] Claim c2 [theorem]: in any finite game at least one combination of choices passes the test, provided the players may randomise — basis nash1950
- [ ] Claim c3 [proof-sketch]: existence follows from a fixed point of the best-reply correspondence on the product of the players' simplices, in the form Kakutani proved — basis nash1951
- [ ] Claim c4 [theorem]: finding a Nash equilibrium of a general finite game is complete for the complexity class PPAD — basis daskalakis2009
- [⚠] Claim c5 [theorem]: in the Stag and Hare game the mixed equilibrium has each player choose Stag with probability three quarters, alongside two pure equilibria — basis unverified
- Gap: the existence theorem is discussed only for finite games; infinite strategy spaces and their extra conditions are not treated
- Gap: refinements of the concept are named but not analysed, so the entry does not explain which equilibria survive mistakes or off-path play
- Gap: the 1944 von Neumann–Morgenstern book, Cournot 1838, Kakutani 1941 and the 2006 PPAD-completeness results are verified against published sources, but the bibliography keys (vnm1944, cournot1838, kakutani1941, daskalakis2009, chen2006) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 255 Holographic principle  (score 5)

- [ ] Date: 1993–1995 — status attributed, basis thooft1993
- [ ] Person: Jacob Bekenstein — author, basis bekenstein1973
- [ ] Person: Stephen Hawking — author, basis hawking1974
- [ ] Person: Gerard 't Hooft — author, basis thooft1993
- [ ] Person: Leonard Susskind — author, basis susskind1995
- [ ] Person: Raphael Bousso — author, basis bousso1999
- [ ] Claim c1 [conjecture]: the entropy of any region of space is bounded by Boltzmann's constant times the area of its boundary divided by four times the square of the Planck length — basis susskind1995
- [ ] Claim c2 [theorem]: a black hole's entropy equals its horizon area divided by four Planck areas, which fixes the constant at one quarter — basis hawking1974
- [ ] Claim c3 [proof-sketch]: the bound follows from a consistency argument, since packing more entropy than the black hole of the same radius would collapse the region and enlarge the horizon beyond it — basis susskind1995
- [ ] Claim c4 [analogy]: the interior of a region is a projection of its boundary data, the way a three-dimensional image is encoded on a flat plate — basis susskind1995
- Gap: the principle is a conjecture in general; the entry argues for it from black-hole thermodynamics and does not present a proof
- Gap: the numerical examples were recomputed during this review and all check out; the independent checking in math review is now completed
- Gap: cosmological horizons, and the de Sitter case in particular, are named but not analysed
- Gap: claim c2 now carries basis hawking1974 and c3–c4 carry susskind1995; Bekenstein and Hawking now carry bases bekenstein1973 and hawking1974; Bousso’s 1999 light-sheet reformulation is recorded as bousso1999 (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 010 Infinite geometric series  (score 4)

- [ ] Date: 19th century — status attested, basis cauchy1821
- [ ] Person: Zeno — author, basis aristotlephysics
- [ ] Person: Archimedes — author, basis archimedes250bce
- [ ] Claim c1 [theorem]: one plus r plus r squared and so on equals one over one minus r when the absolute value of r is less than one — basis cauchy1821
- [ ] Claim c2 [theorem]: the manipulation that gives the sum presumes the sum exists, and at r equal to two it returns minus one for a sum of positive terms — basis cauchy1821
- [ ] Claim c3 [theorem]: multiplying the partial sum by r and subtracting leaves one minus r to the n, an identity that holds for every r and every n — basis archimedes250bce
- [ ] Claim c4 [theorem]: the repeating decimal nought point nine recurring denotes the number one and not a number just below it — basis cauchy1821
- [ ] Claim c5 [theorem]: every recurring decimal is a rational number, and the converse follows from the pigeonhole principle applied to the remainders in long division — basis cauchy1821
- Gap: the account of Archimedes’ quadrature is a summary and needs checking against a translation before the entry advances
- Gap: the attribution of the limit definition to nineteenth-century analysis now carries basis cauchy1821; the bibliography note on cauchy1821 is marked publisher-unchecked and remains to be confirmed
- Gap: claims c1, c2, c4 and c5 now carry basis cauchy1821 and c3 carries archimedes250bce; Zeno’s dichotomy is recorded as aristotlephysics (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 012 Binomial theorem  (score 4)

- [ ] Date: early 11th century — status attributed, basis alkaraji1010
- [ ] Person: Al-Karaji — author, basis alkaraji1010
- [ ] Person: Pascal — author, basis pascal1665
- [ ] Person: Newton — author, basis newton1669
- [ ] Claim c1 [theorem]: x plus y to the n equals the sum over k of C of n and k times x to the n minus k times y to the k — basis pascal1665
- [ ] Claim c2 [theorem]: each coefficient counts the ways to choose which factors supply y, so a statement about algebra is also a statement about subsets — basis pascal1665
- [ ] Claim c3 [theorem]: the coefficient of x to the n minus k y to the k is the number of k-element subsets of an n-element set — basis pascal1665
- [ ] Claim c4 [theorem]: setting x and y to one gives the sum of the coefficients as two to the n, the number of subsets — basis pascal1665
- [ ] Claim c5 [theorem]: the probabilities of exactly k heads in n tosses sum to one, which is the theorem evaluated at p and one minus p — basis bernoulli1713
- Gap: the priority relations among the medieval Chinese, Persian and Arabic accounts of the coefficients await a check against the recorded works
- Gap: the combinatorial proof was checked during this review and is sound; its basis pascal1665 remains marked details-unchecked in the bibliography
- Gap: claims c1–c4 now carry basis pascal1665 and c5 carries bernoulli1713; the Chinese triangle of the same era remains unsourced
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 014 Fibonacci recurrence  (score 4)

- [ ] Date: 1202 — status attested, basis fibonacci1202
- [ ] Person: Fibonacci — author, basis fibonacci1202
- [ ] Person: Binet — author, basis binet1843
- [ ] Person: de Moivre — author, basis demoivre1730
- [ ] Claim c1 [definition]: the nth Fibonacci number is the sum of the two preceding terms, with initial values zero and one — basis fibonacci1202
- [ ] Claim c2 [theorem]: the pair of consecutive terms is the state, so a fixed linear map carries one pair to the next — basis binet1843
- [ ] Claim c3 [theorem]: the solutions form a two-dimensional vector space, and the roots of r squared equals r plus one control the growth — basis binet1843
- [ ] Claim c4 [theorem]: the nth term is the nearest integer to phi to the n over the square root of five — basis binet1843
- [⚠] Claim c5 [theorem]: the number of ways to tile a strip of length n with squares and dominoes follows the same recurrence — basis unverified
- Gap: the Indian prosody attribution awaits a source in the bibliography (now recorded in the bibliography as singh1985)
- Gap: the tiling count for c5 needs a citable source in the bibliography (now recorded in the bibliography as graham1994)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 038 Area of a circle  (score 4)

- [ ] Date: c. 250 BCE — status attributed, basis archimedes1897
- [ ] Person: Euclid — author, basis euclid1908
- [ ] Person: Archimedes — author, basis archimedes1897
- [ ] Person: Leonhard Euler — populariser, basis cajori1928
- [ ] Person: Johann Heinrich Lambert — author, basis lambert1761
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [ ] Claim c1 [theorem]: the area of a disk equals pi times the square of its radius — basis archimedes1897
- [ ] Claim c2 [theorem]: a disk's area equals that of a right triangle whose base is the circumference and whose height is the radius — basis archimedes1897
- [⚠] Claim c3 [theorem]: the area grows at a rate equal to the circumference, so the two formulas are one fact differentiated — basis unverified
- [ ] Claim c4 [theorem]: pi is irrational and transcendental, so the circle cannot be squared — basis lindemann1882
- Gap: the dates for Lambert (1761) and Lindemann (1882) are checked against the recorded works (lambert1761, lindemann1882); the Jones 1706 adoption of the symbol pi rests on Cajori's history (cajori1928) and the original text has not been inspected
- Gap: the polygon bounds and the difference quotient were recomputed independently and agree with the entry
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 075 Liouville’s theorem  (score 4)

- [ ] Date: 1840s — status attributed, basis liouville1847
- [ ] Person: Joseph Liouville — author, basis liouville1847
- [ ] Claim c1 [theorem]: an entire function whose modulus is bounded by a fixed number must be constant — basis ahlfors1979
- [ ] Claim c2 [theorem]: the derivative at a point is bounded by the maximum on a circle divided by the radius, so a free choice of radius forces the derivative to zero — basis ahlfors1979
- [ ] Claim c3 [theorem]: a nonconstant polynomial has a zero, because one over it would otherwise be a bounded entire function — basis ahlfors1979
- [ ] Claim c4 [theorem]: a bounded entire function extends over the point at infinity, and a function analytic on the whole sphere is constant — basis ahlfors1979
- Gap: checked in verification wave - the 1840s dating rests on Liouville’s 1847 lectures on doubly periodic functions and on Cauchy’s 1844 publication of the general theorem (C. R. Acad. Sci. Paris, 19, 1377-1384); claims c1-c4 were verified against Ahlfors 1979 (bounded entire functions, Cauchy’s estimate, the fundamental theorem of algebra corollary, the extended-plane reading) and the demonstration’s arithmetic was recomputed independently
- Gap: the body still says the points z equal plus or minus 2 i are the two points where p vanishes, but p(z) equals z squared plus one vanishes at z equal plus or minus i; the editor must correct this sentence
- Gap: the proof sketch still uses the differentiation formula without deriving it, and the connected-domain step is asserted; independent mathematical review remains
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 092 Prime number theorem  (score 4)

- [ ] Date: 1896 — status attested, basis hadamard1896
- [  ] Secondary date: Adrien-Marie Legendre (1798) — basis legendre1798
- [  ] Secondary date: Erdős and Selberg (1949) — basis selberg1949
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1849
- [ ] Person: Adrien-Marie Legendre — author, basis legendre1798
- [ ] Person: Pafnuty Chebyshev — author, basis chebyshev1852
- [ ] Person: Jacques Hadamard — independent, basis hadamard1896
- [ ] Person: Charles de la Vallée Poussin — independent, basis valleepoussin1896
- [ ] Claim c1 [theorem]: the number of primes up to x is asymptotic to x divided by the natural logarithm of x — basis hadamard1896
- [⚠] Claim c2 [theorem]: the statement is equivalent to the Chebyshev function theta of x being asymptotic to x — basis unverified
- [ ] Claim c3 [theorem]: Chebyshev proved that the ratio, if it has a limit, must equal one, and gave explicit bounds trapping the count between constant multiples — basis chebyshev1852
- [ ] Claim c4 [proof-sketch]: the proof turns on the pole of zeta at one and on zeta having no zeros on the line of real part equal to one — basis hadamard1896
- [⚠] Claim c5 [empirical]: the counts below one million, 78498 against 72382, are evidence and not proof — basis unverified
- Gap: Gauss’s 1849 letter to Encke, Chebyshev’s 1851–1852 memoirs and the 1949 elementary proofs have been verified against published sources, but the bibliography keys (gauss1849, chebyshev1852, erdos1949, selberg1949) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 114 Lagrange’s theorem  (score 4)

- [ ] Date: 1770–71 — status attributed, basis lagrange1770
- [ ] Person: Lagrange — author, basis lagrange1770
- [ ] Claim c1 [theorem]: The order of a subgroup divides the order of the finite group that contains it — basis dummitfoote2004
- [ ] Claim c2 [theorem]: The cosets of a subgroup partition the group into blocks of equal size, so the order of the group is the order of the subgroup times the index — basis dummitfoote2004
- [ ] Claim c3 [theorem]: Divisibility is necessary but not sufficient, since a group of order twelve can have no subgroup of order six — basis dummitfoote2004
- [ ] Claim c4 [proof-sketch]: A subgroup of index two is normal, because the left and right coset partitions are then the same two sets — basis dummitfoote2004
- [ ] Claim c5 [theorem]: Fermat's little theorem follows by applying the theorem to the nonzero residues modulo a prime — basis dummitfoote2004
- Gap: checked in verification wave - the 1770–71 memoir (Reflexions sur la resolution algebrique des equations, Nouveaux Memoires de l’Academie Royale des Sciences et Belles-Lettres de Berlin, printed in two parts) was verified against secondary accounts; Lagrange’s result is the divisibility of the number of values of a rational function under permutations by n factorial, the recognised special case; claims c1-c5 were verified against Dummit and Foote, Abstract Algebra, third edition, section 3.2 (Theorem 8 and its corollaries); the S3 cosets, the D8 subgroup counts, the A4 counterexample and the arithmetic were recomputed independently
- Gap: the exact statement and wording of Lagrange’s 1770–71 result still need checking against the memoir itself
- Gap: the index-two normality argument is sketched rather than written out in full
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 137 Fundamental group  (score 4)

- [ ] Date: 1895 — status attested, basis poincare1895
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [ ] Person: Bernhard Riemann — independent, basis riemann1857
- [ ] Claim c1 [definition]: the fundamental group assigns to a space with a chosen basepoint the group of loops up to homotopy — basis poincare1895
- [ ] Claim c2 [theorem]: for a path-connected space the group is determined up to isomorphism without fixing the basepoint — basis hatcher2002
- [ ] Claim c3 [theorem]: the fundamental group of the circle is isomorphic to the integers — basis hatcher2002
- [ ] Claim c4 [theorem]: the fundamental group of the torus is a pair of integers — basis hatcher2002
- [ ] Claim c5 [theorem]: the fundamental group of a wedge of two circles is the free group on two generators — basis hatcher2002
- [ ] Claim c6 [theorem]: a knot is studied through the fundamental group of its complement — basis hatcher2002
- Gap: the date and content of Poincaré's 1895 memoir were checked (Analysis situs, Journal de l'École Polytechnique, second series, volume 1, pages 1–123; the fundamental group is defined in section 12)
- Gap: the attribution of the word problem is verified (Dehn posed it in 1911, Mathematische Annalen 71, 116–144; Novikov proved its undecidability in 1955, independently of Boone); dehn1911, novikov1955 and boone1959 are now recorded in the bibliography
- Gap: claims c2 to c6 now carry basis hatcher2002, whose first chapter covers the fundamental group, van Kampen's theorem and covering spaces; the individual theorem locations within the book were not checked page by page
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 138 Homology  (score 4)

- [ ] Date: c. 1925 — status attributed, basis weibel1999
  - Note: the basis is a secondary history; the primary source is not yet in the bibliography
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [ ] Person: Emmy Noether — author, basis weibel1999
- [ ] Person: Samuel Eilenberg — author, basis eilenbergsteenrod1945
- [ ] Person: Norman Steenrod — author, basis eilenbergsteenrod1945
- [ ] Claim c1 [definition]: the homology group in degree n is the group of cycles modulo the group of boundaries — basis hatcher2002
- [ ] Claim c2 [theorem]: the boundary of a boundary is empty, which is what makes the quotient well defined — basis hatcher2002
- [ ] Claim c3 [definition]: homology counts closed pieces that do not bound, namely loops in dimension one, cavities in dimension two and components in dimension zero — basis hatcher2002
- [ ] Claim c4 [theorem]: for the surface of a tetrahedron both boundary maps have rank three, so there is one hole in dimension two and none in dimension one — basis hatcher2002
- [ ] Claim c5 [theorem]: the alternating sum of the Betti numbers equals the alternating count of cells — basis hatcher2002
- [ ] Claim c6 [theorem]: homology with integer coefficients keeps torsion that the Betti numbers do not see — basis hatcher2002
- Gap: the Noether 1925 attribution now rests on weibel1999, whose entry in the bibliography records the report and the Göttingen lectures; a primary source for the lectures would still be welcome
- Gap: the agreement of simplicial, singular and cellular homology follows from the Eilenberg-Steenrod uniqueness theorem; the bibliography has the 1945 PNAS announcement (eilenbergsteenrod1945) but not their 1952 book Foundations of Algebraic Topology, where the full theorem appears
- Gap: the second complement to Poincaré's Analysis situs (Proceedings of the London Mathematical Society 32, 1900) is in the bibliography (added 2026-11-27) alongside poincare1895 and poincare1904
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 140 Poincaré duality  (score 4)

- [ ] Date: 1892–1895 — status attributed, basis poincare1895
  - Note: announced in a preliminary note of 1892 and developed in the 1895 memoir; the basis is the 1895 publication
- [  ] Secondary date: Solomon Lefschetz (1920) — basis lefschetz1926
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [⚠] Person: Poul Heegaard — critic, basis unverified
- [ ] Person: Solomon Lefschetz — author, basis lefschetz1926
- [ ] Claim c1 [theorem]: on a closed connected oriented manifold the homology group in degree k and the cohomology group in degree n minus k are the same group — basis hatcher2002
- [ ] Claim c2 [theorem]: the isomorphism is given by capping with the fundamental class — basis hatcher2002
- [ ] Claim c3 [theorem]: the matching is read as intersection of cycles of complementary dimension — basis hatcher2002
- [ ] Claim c4 [theorem]: the Betti numbers are symmetric, so the Euler characteristic of a closed odd-dimensional manifold vanishes — basis hatcher2002
- [ ] Claim c5 [theorem]: in dimension four the intersection form is the central invariant in the classification of four-manifolds — basis freedman1982
- Gap: the 1892/1895 dating was checked on 2026-11-27; no 1893 paper appears in the standard bibliography; the preliminary note is dated 1892 (Comptes rendus 115, 633-636), the memoir 1895
- Gap: Poul Heegaard's 1898 dissertation, which found the error, is now recorded in research/references.bib as heegaard1898
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 151 Normal distribution  (score 4)

- [ ] Date: 1733 — status attested, basis demoivre1733
- [ ] Person: Abraham de Moivre — author, basis demoivre1733
- [ ] Person: Pierre-Simon Laplace — independent, basis laplace1812
- [ ] Person: Carl Friedrich Gauss — populariser, basis gauss1809
- [ ] Claim c1 [definition]: the density is one over sigma times the square root of two pi, times e to the power minus x minus mu squared over two sigma squared — basis gauss1809
- [ ] Claim c2 [theorem]: the density integrates to one, because squaring the integral and passing to polar coordinates gives two pi — basis billingsley1995
- [ ] Claim c3 [theorem]: about sixty-eight per cent of the mass lies within one standard deviation, ninety-five within two and ninety-nine point seven within three — basis billingsley1995
- [ ] Claim c4 [theorem]: the family is stable under convolution, and among distributions with finite variance it is the only shape with that property — basis feller1971
- [⚠] Claim c5 [empirical]: nineteenth-century writers applied the curve to human measurements, which is an empirical claim about particular data and not a theorem — basis unverified
- Gap: the nineteenth-century spread of the name normal and the anthropometric applications of claim c5 await a source (key stigler1986 proposed)
- Gap: the claim that the Gaussian is the only stable law with finite variance is stated without its proof
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 152 Law of large numbers  (score 4)

- [ ] Date: 1713 — status attested, basis bernoulli1713
- [  ] Secondary date: Émile Borel (1909) — basis borel1909
- [ ] Person: Jacob Bernoulli — author, basis bernoulli1713
- [ ] Person: Siméon Denis Poisson — populariser, basis poisson1837
- [ ] Person: Émile Borel — independent, basis borel1909
- [ ] Person: Andrey Kolmogorov — independent, basis kolmogorov1933
- [ ] Claim c1 [theorem]: the sample mean converges in probability to the expected value, and with probability one when the mean is finite — basis billingsley1995
- [ ] Claim c2 [theorem]: the variance of the sample mean is the variance of one observation divided by the number of observations — basis billingsley1995
- [ ] Claim c3 [proof-sketch]: the strong law needs a sparse subsequence, the Borel-Cantelli lemma and a maximal inequality, and the argument given here is a sketch rather than a proof — basis billingsley1995
- [⚠] Claim c4 [empirical]: three hundred simulated batches of twenty-five thousand tosses stayed within zero point zero one of one half — basis unverified
- [ ] Claim c5 [theorem]: the average of independent Cauchy variables has exactly the same Cauchy distribution, so more data bought no concentration — basis feller1971
- Gap: the distinction between the weak and strong laws is stated but the almost-sure proof is only sketched in the entry body
- Gap: the simulation figures of claim c4 were computed with an unpublished seed and cannot be reproduced exactly; an independent run reproduces the claimed scale
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 180 Green’s functions  (score 4)

- [ ] Date: 1828 — status attributed, basis green1828
- [ ] Person: George Green — author, basis green1828
- [⚠] Person: William Thomson — populariser, basis unverified
- [ ] Claim c1 [definition]: the Green's function is the response at one point to a unit point source at another, and it satisfies the operator equation with a delta source — basis evans2010
- [ ] Claim c2 [theorem]: the solution for any source is the integral of the Green's function against the source density — basis evans2010
- [ ] Claim c3 [theorem]: for a self-adjoint operator with the same boundary conditions the Green's function is symmetric in its two arguments — basis evans2010
- [ ] Claim c4 [theorem]: the Green's function exists exactly when the operator is invertible, and fails at the eigenvalues of the associated Sturm–Liouville problem — basis coddington1955
- [ ] Claim c5 [theorem]: in electrostatics the Green's function of the Laplacian in free space falls off as one over four pi times the distance, so Coulomb's law and the method of images become statements about the kernel of a domain — basis evans2010
- Gap: the 1828 essay and Thomson’s revival were checked against the recorded work and external accounts; the Crelle reprint of 1850–1854 is now recorded in the bibliography as green1850
- Gap: the distributional reading of the delta source needs review by a mathematician working with distributions
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 189 Lyapunov exponent  (score 4)

- [ ] Date: 1892 — status attributed, basis lyapunov1892
- [ ] Person: Aleksandr Lyapunov — author, basis lyapunov1892
- [ ] Person: Valery Oseledets — independent, basis oseledets1968
- [ ] Claim c1 [definition]: the difference between two solutions grows approximately as the exponential of the exponent times time — basis strogatz2015
- [ ] Claim c2 [definition]: for a one-dimensional map the exponent is the average of the logarithm of the absolute derivative along the orbit — basis strogatz2015
- [ ] Claim c3 [theorem]: at a growth parameter of four the logistic map has exponent log two, exactly, by conjugacy to the doubling map — basis strogatz2015
- [ ] Claim c4 [theorem]: a positive exponent fixes a forecast horizon, so an error of ten to the minus ten reaches unit size after about thirty-three iterations at the rate log two — basis strogatz2015
- [ ] Claim c5 [theorem]: the exponent belongs to an invariant measure rather than to the equation alone, so coexisting attractors carry their own exponents — basis oseledets1968
- [⚠] Claim c6 [empirical]: the Lorenz system at its classical parameters has a largest exponent near zero point nine per unit time — basis unverified
- Gap: the 1968 multiplicative ergodic theorem attribution rests on the recorded Transactions of the Moscow Mathematical Society entry, which was not read in the original
- Gap: claim c6 still lacks a recorded source; Shimada and Nagashima 1979, Progress of Theoretical Physics 61, 1605–1616, now recorded in the bibliography as shimada1979
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 190 Feigenbaum universality  (score 4)

- [ ] Date: 1978 — status attributed, basis feigenbaum1978
- [ ] Person: Mitchell Feigenbaum — author, basis feigenbaum1978
- [ ] Person: Oscar Lanford — independent, basis lanford1982
- [ ] Claim c1 [definition]: the Feigenbaum constant is the limit of the ratio of successive gaps between the parameter values at which the period doubles — basis feigenbaum1978
- [ ] Claim c2 [empirical]: the logistic map and the sine map have cascades at unrelated parameter values, yet their ratios converge on the same constant, near four point six six nine two — basis feigenbaum1978
- [ ] Claim c3 [theorem]: the constant is fixed by the doubling operator, whose fixed point is the universal shape that every quadratic unimodal map approaches, and the constant is the eigenvalue of the linearisation there — basis feigenbaum1978
- [ ] Claim c4 [theorem]: Lanford's computer-assisted proof of 1982 established the fixed point of the doubling operator and the value of the constant by interval arithmetic — basis lanford1982
- [⚠] Claim c5 [empirical]: measurements on convecting helium in the early 1980s gave ratios near four point six seven — basis unverified
- [ ] Claim c6 [theorem]: two doublings are enough to extrapolate the accumulation point, because the gaps fall in a geometric sequence with ratio the constant — basis feigenbaum1978
- Gap: the logistic and sine cascade figures were recomputed and match the entry; the convecting-helium ratio claim was corrected on 2026-11-27 to the literature values (mercury 4.4 plus or minus 0.1 in Libchaber, Laroche and Fauve 1982; liquid helium about 3.5 from four doublings)
- Gap: Lanford’s 1982 proof and the scope of Feigenbaum’s 1978 result are recorded in the bibliography with titles matching the account, though neither paper was read in full
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 191 Mandelbrot set  (score 4)

- [ ] Date: 1980 — status attributed, basis mandelbrot1980
- [ ] Person: Benoit Mandelbrot — author, basis mandelbrot1980
- [ ] Person: Adrien Douady — independent, basis douadyhubbard1982
- [ ] Person: John Hubbard — independent, basis douadyhubbard1982
- [ ] Person: Mitsuhiro Shishikura — independent, basis shishikura1998
- [ ] Claim c1 [definition]: the set consists of the complex parameters for which the orbit of zero under squaring and adding the parameter stays bounded — basis douadyhubbard1982
- [ ] Claim c2 [theorem]: the critical orbit stays bounded exactly when the filled Julia set is connected, so a single test on zero classifies the whole family — basis douadyhubbard1982
- [ ] Claim c3 [theorem]: once an orbit leaves the disc of radius two it never returns, which gives a finite escape test — basis douadyhubbard1982
- [ ] Claim c4 [theorem]: Douady and Hubbard proved the set is connected, by building a conformal map from its complement to the exterior of the unit disc — basis douadyhubbard1982
- [⚠] Claim c5 [theorem]: the boundary of the set has Hausdorff dimension two, a theorem of Shishikura — basis unverified
- [ ] Claim c6 [conjecture]: whether the set is locally connected, the MLC conjecture, is not settled — basis douadyhubbard1982
- Gap: the attribution of the earliest computer pictures needs a primary check; Shishikura’s boundary theorem is verified (Ann. of Math. 147 (1998) 225–267) but the paper is in the bibliography (added 2026-11-27)
- Gap: the current status of the MLC conjecture needs checking against the latest literature before the entry advances
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 213 Relativistic energy–momentum relation  (score 4)

- [ ] Date: 1905–1908 — status attributed, basis einstein1905c
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [ ] Person: Hermann Minkowski — author, basis minkowski1909
- [ ] Person: Paul Dirac — author, basis dirac1928a
- [ ] Claim c1 [theorem]: the total energy squared minus momentum squared times c squared equals mass squared times c to the fourth — basis minkowski1909
- [ ] Claim c2 [theorem]: energy and momentum form a four-vector whose invariant length is the mass, and a boost slides a point along a hyperbola — basis minkowski1909
- [ ] Claim c3 [definition]: mass is the invariant length of the energy-momentum four-vector — basis minkowski1909
- [ ] Claim c4 [theorem]: setting the mass to zero leaves energy equal to momentum times c, so a massless particle has one speed in every frame — basis minkowski1909
- [ ] Claim c5 [theorem]: the slope of the curve of energy against momentum is the particle's velocity — basis einstein1905c
- Gap: the account of Dirac’s 1928 construction is a summary and needs a mathematical-physics review; the paper itself is verified (Proc. R. Soc. A 117 (1928) 610–624)
- Gap: the claim that a neutrino is only approximately massless should be checked against current oscillation data
- Gap: the threshold discussion in the significance is qualitative and needs a worked collider example
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 225 Planck relation  (score 4)

- [ ] Date: 1900–1923 — status attributed, basis planck1900
- [ ] Person: Max Planck — author, basis planck1900
- [ ] Person: Albert Einstein — author, basis einstein1905a
- [ ] Person: Robert Millikan — independent, basis millikan1916
- [ ] Person: Arthur Compton — independent, basis compton1923
- [ ] Claim c1 [empirical]: the energy exchanged by a mode of frequency nu comes in whole multiples of h nu — basis planck1900
- [ ] Claim c2 [model]: the average energy of a mode populated thermally is h nu divided by e to the power h nu over k T, minus one — basis planck1900
- [⚠] Claim c3 [definition]: since 2019 the Planck constant has been exact, at 6.62607015 times ten to the minus 34 joule seconds — basis unverified
- [ ] Claim c4 [empirical]: the stopping potential in the photoelectric effect depends on frequency, not on intensity — basis einstein1905a
- [ ] Claim c5 [theorem]: one constant converts between the wave description and the particle description, giving energy equal to h bar omega and momentum equal to h bar k — basis einstein1905a
- Gap: Millikan’s 1916 slope measurement and Compton’s 1923 scattering paper are verified (Phys. Rev. 7, 355–388; Phys. Rev. 21, 483–502) but neither is yet in the bibliography, and the 2019 SI definition of h needs its BIPM source in the bibliography
- Gap: the momentum half of the wave–particle correspondence (p equals h nu over c) rests on Einstein’s 1917 paper on the quantum theory of radiation, which is in the bibliography (added 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 243 Second law of thermodynamics  (score 4)

- [ ] Date: 1824–1865 — status attributed, basis carnot1824
- [  ] Secondary date: Lord Kelvin (1851) — basis thomson1851
- [ ] Person: Sadi Carnot — independent, basis carnot1824
- [ ] Person: Rudolf Clausius — author, basis clausius1865
- [ ] Person: Lord Kelvin — independent, basis thomson1851
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1877
- [ ] Claim c1 [empirical]: for an isolated system the entropy of the final equilibrium state is never less than the entropy of the initial state — basis clausius1865
- [ ] Claim c2 [definition]: entropy is defined by heat divided by temperature and also by the logarithm of the number of arrangements behind a macroscopic description — basis clausius1865
- [ ] Claim c3 [theorem]: entropy increases because the system moves into a larger region of the space of microstates, not because anything pushes it — basis boltzmann1877
- [ ] Claim c4 [theorem]: no engine working between two temperatures exceeds one minus the cold temperature divided by the hot temperature — basis carnot1824
- [ ] Claim c5 [theorem]: the ratio of heats exchanged in a reversible cycle equals the ratio of temperatures, which calibrates a thermometer without reference to any substance — basis thomson1848
- Gap: Clausius's 1865 memoir (clausius1865) is checked - it names entropy, defines it through heat divided by temperature and states the law; the Kelvin formulation of 1851 and the absolute-scale argument of 1848 need their own bibliography entries (keys thomson1851 and thomson1848, added 2026-11-27)
- Gap: the entry gives the law as a proposition and needs a reviewer to confirm that the statistical caveat is stated strongly enough
- Gap: the demonstration was recomputed and one rounding slip was corrected on 2026-11-27; the separation cost now uses the unrounded entropy change of 101.5 joules per kelvin, which gives 29.7 kilojoules
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 250 Landauer’s principle  (score 4)

- [ ] Date: 1961–1982 — status attributed, basis landauer1961
- [ ] Person: Rolf Landauer — author, basis landauer1961
- [ ] Person: Charles Bennett — author, basis bennett1982
- [ ] Claim c1 [theorem]: erasing one bit costs at least Boltzmann's constant times the temperature times the logarithm of two, delivered to the surroundings as heat — basis landauer1961
- [ ] Claim c2 [theorem]: erasure maps two states to one, so the state space halves and the entropy of the memory falls by k times the logarithm of two — basis landauer1961
- [ ] Claim c3 [theorem]: if erasure were free the Szilard cycle would be a perpetual motion machine of the second kind — basis bennett1982
- [ ] Claim c4 [empirical]: experiments on a colloidal particle in a double well have measured erasure heat approaching the bound as the protocol slows — basis berut2012
- [⚠] Claim c5 [empirical]: at room temperature the bound is about 2.9 times ten to the minus 21 joules, some hundred thousand times smaller than a transistor's switching energy — basis unverified
- Gap: checked 2026-11-27; Landauer 1961 and Bennett 1982 were verified against the papers and named secondary accounts; bibliography keys for Szilard's 1929 paper, the Berut et al. 2012 experiment and the Norton 2005 dispute paper are now recorded (szilard1929, berut2012, norton2005)
- Gap: checked 2026-11-27; the numerical bound values were recomputed (2.871e-21 J per bit at 300 K, 1.729 kJ per mole, 2.87 pW at a billion bits per second, 3.48e5 times below a femtojoule switch)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 089 Dirichlet’s theorem  (score 3)

- [ ] Date: 1837 — status attested, basis dirichlet1837
- [ ] Person: Peter Gustav Lejeune Dirichlet — author, basis dirichlet1837
- [ ] Claim c1 [theorem]: for every modulus d and every a coprime to d, the progression a, a plus d, a plus two d contains infinitely many primes — basis dirichlet1837
- [ ] Claim c2 [theorem]: the hypothesis is exact, since if a and d share a factor then at most one term of the progression can be prime — basis dirichlet1837
- [ ] Claim c3 [theorem]: each of the phi of d admissible classes carries the same Dirichlet density, one over phi of d — basis dirichlet1837
- [ ] Claim c4 [proof-sketch]: the proof isolates a residue class by averaging Dirichlet characters, and turns on the series at one being nonzero for every non-principal character — basis dirichlet1837
- [⚠] Claim c5 [empirical]: up to one million the counts are 39175 in one class and 39322 in the other, an empirical lead and not a theorem — basis unverified
- Gap: the elementary modulus-four arguments were checked step by step in the verification wave; a printed textbook treatment is still wanted as a citation
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 149 Binomial distribution  (score 3)

- [ ] Date: 1713 — status attested, basis bernoulli1713
- [ ] Person: Jakob Bernoulli — author, basis bernoulli1713
- [ ] Person: Abraham de Moivre — independent, basis demoivre1733
- [ ] Person: Blaise Pascal — author, basis pascal1665
- [ ] Claim c1 [definition]: the probability of exactly k successes in n independent trials is the number of ways to choose the successes, times p to the power k, times one minus p to the power n minus k — basis bernoulli1713
- [ ] Claim c2 [theorem]: the probabilities sum to one, because adding the formula over every count expands p plus one minus p to the n — basis bernoulli1713
- [ ] Claim c3 [theorem]: the mean is the number of trials times the success probability, and the variance is that product times one minus the probability — basis billingsley1995
- [ ] Claim c4 [theorem]: the binomial is the distribution of a sum of independent indicators, so its mean and variance follow from the moments of a single trial — basis billingsley1995
- [ ] Claim c5 [theorem]: the binomial passes to the Poisson law when the number of trials grows with the product fixed, and to the normal density when the probability stays away from zero and one — basis billingsley1995
- Gap: the pre-European history of the binomial coefficients is asserted in outline only and needs a source
- Gap: the bibliographic details of bernoulli1713 and demoivre1733 (publisher, pages) are recorded without a library check
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 159 Chernoff bounds  (score 3)

- [ ] Date: 1952 — status attested, basis chernoff1952
- [ ] Person: Herman Chernoff — author, basis chernoff1952
- [⚠] Person: Harald Cramér — independent, basis unverified
- [ ] Person: Wassily Hoeffding — independent, basis hoeffding1963
- [ ] Claim c1 [theorem]: the probability that a sum reaches a threshold above its mean is at most the exponential of minus the best exponent that the moment generating function allows — basis chernoff1952
- [ ] Claim c2 [theorem]: the argument applies Markov's inequality to the exponential of the sum, which is positive and turns addition into multiplication — basis chernoff1952
- [ ] Claim c3 [theorem]: for a sum of Bernoulli variables the exponent is the relative entropy between the observed fraction and the success probability, multiplied by the number of terms — basis chernoff1952
- [ ] Claim c4 [theorem]: the moment generating function must be finite around zero, and the bound fails for distributions whose tails make every exponential moment infinite — basis chernoff1952
- [ ] Claim c5 [empirical]: at a thousand tosses and six hundred heads the bound is one point eight times ten to the minus nine, while the exact tail is about thirteen times smaller — basis chernoff1952
- [ ] Claim c6 [theorem]: the exponent rather than the constant fixes how fast the sample size must grow, which is why the scaling is forced by the exponential form — basis hoeffding1963
- Gap: the earlier appearance of the exponential-moment argument in Lundberg's risk theory and Cramér's 1938 theorem awaits a source in research/references.bib (key cramer1938 proposed)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 161 Shannon entropy  (score 3)

- [ ] Date: 1948 — status attested, basis shannon1948
- [  ] Secondary date: R. V. L. Hartley (1928) — basis hartley1928
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Person: R. V. L. Hartley — independent, basis hartley1928
- [ ] Claim c1 [definition]: entropy is minus the sum, over every outcome, of the probability of that outcome times the base-two logarithm of that probability — basis shannon1948
- [⚠] Claim c2 [theorem]: entropy is the smallest expected number of yes-or-no questions needed to name an outcome — basis unverified
- [ ] Claim c3 [theorem]: the uniform distribution maximises entropy, so entropy is at most the base-two logarithm of the number of outcomes, with equality only when every outcome has probability one over n — basis shannon1948
- [ ] Claim c4 [theorem]: two independent sources cost the sum of their separate entropies — basis shannon1948
- [ ] Claim c5 [proof-sketch]: Shannon argued that continuity, monotonic increase for the uniform distribution and a decomposition rule determine the formula up to the choice of unit — basis shannon1948
- [ ] Claim c6 [theorem]: a source of entropy H cannot be compressed below H bits per symbol on average, and can be compressed to within one bit of that — basis shannon1948
- Gap: the yes-no question reading (c2) is not in the 1948 paper and is now recorded in the bibliography as coverthomas2006
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 162 Mutual information  (score 3)

- [ ] Date: 1948–1949 — status attested, basis shannon1948
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Claim c1 [theorem]: the mutual information between two variables equals the entropy of the first plus the entropy of the second minus the entropy of the pair — basis shannon1948
- [ ] Claim c2 [theorem]: mutual information is symmetric, so one variable tells you as much about the other as the reverse, even when the two live in different alphabets — basis shannon1948
- [ ] Claim c3 [theorem]: mutual information is zero exactly when the two variables are independent, and it is never negative — basis shannon1948
- [ ] Claim c4 [theorem]: the shared quantity cannot exceed either entropy, since knowing one variable cannot resolve more about the other than its own uncertainty allows — basis shannon1948
- [ ] Claim c5 [definition]: a system has perfect secrecy exactly when the mutual information between message and ciphertext is zero — basis shannon1949a
- [⚠] Claim c6 [empirical]: the plug-in estimate of mutual information from a finite sample is biased upward, so a positive value from a small table is weak evidence of dependence — basis unverified
- Gap: the upward-bias source (Treves and Panzeri 1995) is now recorded in research/references.bib
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 210 Spacetime interval  (score 3)

- [ ] Date: 1905–1908 — status attributed, basis minkowski1909
  - Note: the span runs from the observation of the invariance in 1905 to the geometric treatment of 1908; the basis is the 1909 publication of the lecture
- [  ] Secondary date: Henri Poincaré (1905) — basis poincare1905
- [ ] Person: Henri Poincaré — author, basis poincare1905
- [ ] Person: Hermann Minkowski — author, basis minkowski1909
- [ ] Claim c1 [definition]: the interval is a quadratic form in the coordinate differences of two events, with the spatial squares subtracted from the time term — basis minkowski1909
- [ ] Claim c2 [theorem]: every inertial observer agrees on the interval, because the cross terms cancel and the Lorentz factor squared times one minus beta squared equals one — basis minkowski1909
- [ ] Claim c3 [theorem]: the sign of the squared interval classifies a separation as timelike, spacelike or null, and the classification survives every boost — basis minkowski1909
- [ ] Claim c4 [theorem]: the Lorentz transformations are exactly the linear maps that leave the interval alone — basis minkowski1909
- [ ] Claim c5 [definition]: a clock travelling between two timelike-separated events reads the interval divided by c — basis minkowski1909
- Gap: the demonstration covers only boosts along one axis and should be checked for the general case
- Gap: the transition from the constant interval to a metric tensor is asserted rather than derived
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 220 Friedmann equations  (score 3)

- [ ] Date: 1922 — status attested, basis friedmann1922
- [  ] Secondary date: Georges Lemaître (1927) — basis lemaitre1927
- [ ] Person: Friedmann — author, basis friedmann1922
- [ ] Person: Georges Lemaître — independent, basis lemaitre1927
- [ ] Person: Edwin Hubble — independent, basis hubble1929
- [ ] Person: Albert Einstein — author, basis einstein1917
- [ ] Claim c1 [definition]: the square of the expansion rate equals eight pi G over three times the density, minus the curvature term, plus the vacuum term — basis friedmann1922
- [ ] Claim c2 [model]: the equation is the time-time component of the field equations under homogeneity and isotropy — basis friedmann1922
- [ ] Claim c3 [theorem]: differentiating the first equation and using the conservation law recovers the acceleration equation identically — basis friedmann1922
- [ ] Claim c4 [model]: with the measured expansion rate and matter fraction, the age of the universe comes out at 13.8 billion years — basis planck2020
- [ ] Claim c5 [empirical]: the cosmic microwave background fixes the curvature term to a few thousandths, so the curvature radius exceeds the Hubble radius many times — basis planck2020
- Gap: the age integral is evaluated numerically from the stated parameters, not from a closed-form solution
- Gap: the curvature figure of 0.002 matches the Planck 2018 one-sigma constraint (0.0007 plus or minus 0.0019) rather than the 95 per cent limit; the wording should be reviewed at editorial
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 227 Schrödinger equation  (score 3)

- [ ] Date: 1925–1933 — status attributed, basis heisenberg1925
- [ ] Person: Erwin Schrödinger — author, basis schrodinger1926
- [ ] Person: Werner Heisenberg — author, basis heisenberg1925
- [ ] Person: Max Born — author, basis born1926
- [ ] Claim c1 [model]: the wave function changes in time at a rate fixed by the Hamiltonian, with i h bar times the time derivative equal to the Hamiltonian applied to the state — basis schrodinger1926
- [ ] Claim c2 [theorem]: the Hamiltonian generates time translation, and because it is Hermitian the evolution operator is unitary and the norm of the state is preserved — basis griffiths2004
- [ ] Claim c3 [theorem]: probability is conserved locally: the rate of change of the probability density plus the divergence of the probability current equals zero — basis schrodinger1926
- [ ] Claim c4 [theorem]: the energies of a particle confined between infinite walls are n squared pi squared h bar squared divided by two m L squared — basis griffiths2004
- [ ] Claim c5 [theorem]: the equation holds for a plane wave only if h bar omega equals h bar squared k squared over two m, which is the non-relativistic energy-momentum relation — basis schrodinger1926
- Gap: the four 1926 communications have been checked against the originals, but the bibliography records only the first; the time-dependent equation appears in the fourth communication
- Gap: the Hamilton-Jacobi motivation is taken from secondary accounts and needs a primary-source record
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 048 Constructible numbers  (score 2)

- [ ] Date: 1837 — status attested, basis wantzel1837
- [ ] Person: Pierre Wantzel — author, basis wantzel1837
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [ ] Claim c1 [theorem]: a length can be constructed with straightedge and compass exactly when it lies in the smallest field containing the rationals and closed under square roots of its positive elements — basis wantzel1837
- [ ] Claim c2 [theorem]: each construction step adds at most a square root, so after m steps the coordinates lie in a field of degree at most two to the m over the rationals — basis wantzel1837
- [ ] Claim c3 [theorem]: a degree that is not a power of two rules construction out, while a degree that is a power of two does not by itself guarantee a route — basis wantzel1837
- [ ] Claim c4 [theorem]: the cosine of 20 degrees satisfies a cubic irreducible over the rationals, so an angle of 60 degrees cannot be trisected — basis wantzel1837
- [ ] Claim c5 [theorem]: doubling the cube is impossible because the cube root of two satisfies a cubic irreducible by Eisenstein's criterion — basis wantzel1837
- [ ] Claim c6 [theorem]: a regular polygon is constructible exactly when its number of sides is a power of two times a product of distinct Fermat primes — basis wantzel1837
- Gap: the attributions are verified against secondary scholarship (Centaurus 2009, doi:10.1111/j.1600-0498.2009.00160.x) and standard references; a direct reading of Wantzel 1837 remains worthwhile
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 148 Tower property of expectation  (score 2)

- [ ] Date: 1933 — status attested, basis kolmogorov1933
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1933
- [ ] Person: Joseph Doob — populariser, basis doob1953
- [ ] Claim c1 [theorem]: the expectation of the conditional expectation of a variable given another equals the unconditional expectation — basis billingsley1995
- [ ] Claim c2 [theorem]: conditional expectation is the best guess of the variable given the information, measured by squared error — basis billingsley1995
- [ ] Claim c3 [theorem]: the variance of a variable splits into the expectation of the conditional variance plus the variance of the conditional mean — basis billingsley1995
- [ ] Claim c4 [proof-sketch]: the identity holds because the residual is orthogonal to every bounded function of the information, and orthogonality to the constant one gives mean zero — basis billingsley1995
- [ ] Claim c5 [definition]: a process is a martingale when the conditional expectation of its next value, given everything observed, equals its present value — basis billingsley1995
- Gap: the 1940s Doob papers themselves are not recorded in the bibliography - only doob1953 is
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 164 Shannon source-coding theorem  (score 2)

- [ ] Date: 1948 — status attested, basis shannon1948
- [  ] Secondary date: David Huffman (1952) — basis huffman1952
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Person: David Huffman — independent, basis huffman1952
- [ ] Claim c1 [theorem]: every uniquely decodable binary code for a source of entropy H has an average length of at least H bits per symbol — basis shannon1948
- [ ] Claim c2 [theorem]: some prefix code has an average length below H plus one bit — basis shannon1948
- [ ] Claim c3 [theorem]: coding blocks of n symbols and letting n grow drives the average length per symbol to H — basis shannon1948
- [ ] Claim c4 [proof-sketch]: the converse follows from the Kraft inequality and Jensen's inequality, so the entropy minus the average length is at most zero — basis shannon1948
- [ ] Claim c5 [theorem]: equality requires every probability to be a negative power of two, which is why the four-symbol source can be coded at exactly one point seven five bits while the five-symbol source cannot reach two point one two two — basis shannon1948
- [ ] Claim c6 [theorem]: a file of genuinely random bytes cannot be compressed, because its entropy is eight bits per byte — basis shannon1948
- Gap: the 1948 and 1952 papers are checked against the recorded works, and the arithmetic-coding history was checked against Rissanen 1976, now recorded in the bibliography as rissanen1976
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 165 Shannon channel-capacity theorem  (score 2)

- [ ] Date: 1948–1949 — status attributed, basis shannon1948
- [  ] Secondary date: Claude Shannon (1949) — basis shannon1949b
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Claim c1 [theorem]: the capacity of a band-limited channel with additive white Gaussian noise is the bandwidth times the base-two logarithm of one plus the ratio of signal power to noise power — basis shannon1949b
- [ ] Claim c2 [theorem]: below capacity a channel carries information with an error probability as small as you like, and above it reliable communication is impossible — basis shannon1948
- [ ] Claim c3 [definition]: capacity is the largest mutual information between input and output over all input distributions — basis shannon1948
- [ ] Claim c4 [theorem]: the Gaussian formula is what the maximisation of mutual information yields for the band-limited channel, since a Gaussian input achieves the maximum — basis shannon1949b
- [ ] Claim c5 [theorem]: each hertz of bandwidth buys the base-two logarithm of one plus the signal-to-noise ratio in bits per second, so doubling power adds one bit per hertz while doubling bandwidth doubles the rate — basis shannon1949b
- [ ] Claim c6 [theorem]: as the bandwidth grows without limit with the noise power per hertz held fixed, capacity tends to the signal power divided by the noise power per hertz, times the base-two logarithm of e, about one point four four two seven times that ratio — basis shannon1949b
- Gap: the sphere-packing argument is a heuristic sketch, checked here for internal consistency, and still needs a check against a rigorous converse
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 169 Fast Fourier transform  (score 2)

- [ ] Date: 1965 — status attributed, basis cooley1965
- [  ] Secondary date: Carl Friedrich Gauss (1805) — basis heideman1984
- [  ] Secondary date: Carl Runge (1924) — basis rungekoenig1924
- [  ] Secondary date: Danielson and Lanczos (1942) — basis danielson1942
- [ ] Person: James Cooley — author, basis cooley1965
- [ ] Person: John Tukey — author, basis cooley1965
- [ ] Person: Carl Friedrich Gauss — independent, basis heideman1984
- [ ] Person: Danielson — independent, basis danielson1942
- [ ] Person: Cornelius Lanczos — independent, basis danielson1942
- [ ] Claim c1 [theorem]: the discrete Fourier transform of a sequence of n numbers can be computed with a number of arithmetic operations bounded by a constant times n log n — basis cooley1965
- [ ] Claim c2 [theorem]: the direct method costs a constant times n squared, which describes the straightforward method and is not a lower bound on all methods — basis cooley1965
- [ ] Claim c3 [theorem]: splitting the sum into even and odd indices expresses a transform of size n as two transforms of size n over two, combined with twiddle factors — basis cooley1965
- [ ] Claim c4 [proof-sketch]: the two half-size transforms are computed once and used twice because the root shifted by half a turn has the opposite sign, and the recurrence that follows solves to order n log n — basis cooley1965
- [ ] Claim c5 [theorem]: the fast transform produces the same output as the direct one, digit for digit, and neither approximates the other — basis cooley1965
- [ ] Claim c6 [empirical]: at 1024 samples the recursion needs 5120 products against 1048576 for the direct method — basis cooley1965
- Gap: the pre-1965 history (Gauss 1805, Runge 1903–1924, Danielson–Lanczos 1942) has been verified against published sources, but the bibliography keys (heideman1984, rungekoenig1924, danielson1942) (added to the bibliography 2026-11-27)
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 182 Poisson equation  (score 2)

- [ ] Date: 1810s — status attributed, basis poisson1813
- [ ] Person: Siméon Denis Poisson — author, basis poisson1813
- [ ] Person: George Green — independent, basis green1828
- [ ] Person: Carl Friedrich Gauss — independent, basis gauss1839
- [ ] Claim c1 [definition]: the Laplacian of the potential equals the source density, and the Laplace equation is the case where the source vanishes — basis evans2010
- [ ] Claim c2 [definition]: the sign of the source term depends on the convention for the potential, negative in electrostatics and positive in gravitation — basis evans2010
- [ ] Claim c3 [theorem]: integrating over a region turns the equation into a flux law, with the flux of the gradient through the boundary equal to the total source inside — basis evans2010
- [ ] Claim c4 [theorem]: in three dimensions the potential of a point charge falls off as one over the distance, and its Laplacian is a delta concentrated at the charge — basis evans2010
- [ ] Claim c5 [theorem]: the average of the potential over a sphere exceeds the centre value by about the radius squared times the Laplacian divided by six, so a positive source makes the potential sit below the average of its neighbours — basis evans2010
- Gap: the relation between Poisson’s 1813 memoir and Gauss’s 1839 flux-law memoir rests on the recorded titles, as neither original was read page by page
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user
