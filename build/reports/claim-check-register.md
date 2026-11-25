# Claim-check register

Generated 2026-11-25 by `python wonders.py audit` (tools/wonders/editorial_audit.py). The Q2 worksheet: every claim, person, date and gap the author's check must see, sorted by open work. Regenerating wipes nothing but this file's ticks — record a decision in the record or the entry, not here.

Score = 2 × undated + unverified claims + unverified people + unverified secondary dates + recorded gaps.

## 169 Fast Fourier transform  (score 16)

- [ ] Date: 1965 — status attributed, basis cooley1965
- [⚠] Secondary date: Carl Friedrich Gauss (1805) — basis unverified
- [⚠] Secondary date: Carl Runge (1924) — basis unverified
- [⚠] Secondary date: Danielson and Lanczos (1942) — basis unverified
- [ ] Person: James Cooley — author, basis cooley1965
- [ ] Person: John Tukey — author, basis cooley1965
- [⚠] Person: Carl Friedrich Gauss — independent, basis unverified
- [⚠] Person: Danielson — independent, basis unverified
- [⚠] Person: Cornelius Lanczos — independent, basis unverified
- [⚠] Claim c1 [theorem]: the discrete Fourier transform of a sequence of n numbers can be computed with a number of arithmetic operations bounded by a constant times n log n — basis unverified
- [⚠] Claim c2 [theorem]: the direct method costs a constant times n squared, which describes the straightforward method and is not a lower bound on all methods — basis unverified
- [⚠] Claim c3 [theorem]: splitting the sum into even and odd indices expresses a transform of size n as two transforms of size n over two, combined with twiddle factors — basis unverified
- [⚠] Claim c4 [proof-sketch]: the two half-size transforms are computed once and used twice because the root shifted by half a turn has the opposite sign, and the recurrence that follows solves to order n log n — basis unverified
- [⚠] Claim c5 [theorem]: the fast transform produces the same output as the direct one, digit for digit, and neither approximates the other — basis unverified
- [⚠] Claim c6 [empirical]: at 1024 samples the recursion needs 5120 products against 1048576 for the direct method — basis unverified
- Gap: the claims about Gauss, Runge and Danielson–Lanczos rest on secondary summaries and have not been checked against the recorded works
- Gap: the operation counts follow one stated convention and need checking against a standard reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 034 Euclid’s parallel postulate  (score 15)

- [ ] Date: 1829–1832 — status attested, basis lobachevsky1829
- [⚠] Secondary date: Girolamo Saccheri (1733) — basis unverified
- [⚠] Secondary date: John Playfair (1790) — basis unverified
- [⚠] Person: Euclid — author, basis unverified
- [⚠] Person: Girolamo Saccheri — author, basis unverified
- [ ] Person: Nikolai Lobachevsky — independent, basis lobachevsky1829
- [ ] Person: János Bolyai — independent, basis bolyai1832
- [⚠] Person: Carl Friedrich Gauss — independent, basis unverified
- [⚠] Claim c1 [definition]: through a point off a line, exactly one parallel line passes — basis unverified
- [⚠] Claim c2 [theorem]: the postulate cannot be proved from the other four, because geometries that deny it are consistent if the Euclidean plane is — basis unverified
- [⚠] Claim c3 [theorem]: zero curvature gives exactly one parallel, positive curvature none, negative curvature infinitely many — basis unverified
- [⚠] Claim c4 [theorem]: a point in the hyperbolic plane has a continuum of lines through it that never meet a given line — basis unverified
- [⚠] Claim c5 [theorem]: the defect of a triangle, two right angles minus its angle sum, is additive — basis unverified
- Gap: the equivalence of the Playfair form with Euclid’s fifth postulate needs a primary-source check
- Gap: the dates and priority of the independence proofs need bibliography support before the discovery section is final
- Gap: the hyperbolic count is a model-based argument and needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 087 Pell’s equation  (score 15)

- [ ] Date: 7th century — status attributed, basis brahmagupta628
- [  ] Secondary date: Bhāskara (1100) — basis bhaskara1150
- [⚠] Secondary date: Pierre de Fermat (1657) — basis unverified
- [ ] Person: Brahmagupta — author, basis brahmagupta628
- [ ] Person: Bhāskara — author, basis bhaskara1150
- [⚠] Person: Pierre de Fermat — author, basis unverified
- [⚠] Person: Leonhard Euler — author, basis unverified
- [⚠] Person: Joseph-Louis Lagrange — author, basis unverified
- [⚠] Claim c1 [definition]: the equation x squared minus D y squared equals one asks for the integer points on a hyperbola — basis unverified
- [⚠] Claim c2 [definition]: the norm of x plus y root D is x squared minus D y squared, and a solution is an element of norm one — basis unverified
- [⚠] Claim c3 [theorem]: norms multiply, so a product of two solutions is another solution and the solutions form an infinite cyclic group — basis unverified
- [⚠] Claim c4 [theorem]: the continued fraction of root D supplies the fundamental solution, with the parity of the period deciding whether the value is one or minus one — basis unverified
- [⚠] Claim c5 [theorem]: if D is a perfect square the factorisation forces y equal to zero, so the infinite family collapses to two points — basis unverified
- [⚠] Claim c6 [empirical]: for D equal to sixty-one the fundamental solution has ten digits in x, which a naive search over y misses — basis unverified
- Gap: the attribution to Brahmagupta, Bhāskara II and the Euler–Pell naming tradition rests on secondary sources that are not yet recorded in research/references.bib
- Gap: the claim that Lagrange’s proof covers every positive nonsquare D needs checking against the original memoir
- Gap: the numerical claim about the continued fraction of √61 should be re-derived independently of the script used here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 219 Gravitational waves  (score 15)

- [ ] Date: 1916–1918 — status attributed, basis einstein1916
- [ ] Person: Albert Einstein — author, basis einstein1916
- [⚠] Person: Rosen — author, basis unverified
- [⚠] Person: Weber — independent, basis unverified
- [⚠] Person: Hulse — independent, basis unverified
- [⚠] Person: Taylor — independent, basis unverified
- [⚠] Claim c1 [definition]: a gravitational wave is a small perturbation of the metric that propagates at the speed of light — basis unverified
- [⚠] Claim c2 [theorem]: linearising the field equations about flat spacetime in the Lorenz gauge leaves a wave equation whose characteristics move at c — basis unverified
- [⚠] Claim c3 [theorem]: the radiation is quadrupole, because a monopole term would change the total mass and a dipole term would change the centre of mass — basis unverified
- [⚠] Claim c4 [empirical]: the 2015 detection recorded a strain of about ten to the minus 21, with the two detectors three thousand kilometres apart and the signal arriving seven milliseconds apart — basis unverified
- [⚠] Claim c5 [empirical]: the 2017 neutron-star merger was seen in gravitational waves and in light, which constrains the speed of gravity to about one part in ten to the 15 — basis unverified
- [⚠] Claim c6 [empirical]: the Hulse–Taylor binary pulsar's orbit decays at the rate the quadrupole formula predicts — basis unverified
- Gap: the strain estimate uses an optimal-orientation prefactor and is accurate only to order of magnitude
- Gap: the 1936 Einstein-Rosen episode and the 1957 conference need history-of-physics sources
- Gap: the quoted detector and source parameters need checking against the published event catalogue
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 253 Nash equilibrium  (score 15)

- [ ] Date: 1950–1951 — status attributed, basis nash1950
- [⚠] Secondary date: Antoine Augustin Cournot (1838) — basis unverified
- [ ] Person: John Nash — author, basis nash1950
- [⚠] Person: Antoine Augustin Cournot — independent, basis unverified
- [⚠] Person: John von Neumann — author, basis unverified
- [⚠] Person: Oskar Morgenstern — author, basis unverified
- [⚠] Person: Shizuo Kakutani — author, basis unverified
- [⚠] Claim c1 [definition]: a profile of strategies is an equilibrium when no player can gain by a unilateral deviation, with the choices of everyone else held fixed — basis unverified
- [⚠] Claim c2 [theorem]: in any finite game at least one combination of choices passes the test, provided the players may randomise — basis unverified
- [⚠] Claim c3 [proof-sketch]: existence follows from a fixed point of the best-reply correspondence on the product of the players' simplices, in the form Kakutani proved — basis unverified
- [⚠] Claim c4 [theorem]: finding a Nash equilibrium of a general finite game is complete for the complexity class PPAD — basis unverified
- [⚠] Claim c5 [theorem]: in the Stag and Hare game the mixed equilibrium has each player choose Stag with probability three quarters, alongside two pure equilibria — basis unverified
- Gap: the existence theorem is discussed only for finite games; infinite strategy spaces and their extra conditions are not treated
- Gap: refinements of the concept are named but not analysed, so the entry does not explain which equilibria survive mistakes or off-path play
- Gap: the historical dates and journals in the discovery section are standard but unchecked against research/references.bib
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 039 Circumference of a circle  (score 14)

- [ ] Date: 3rd century BCE — status attributed, basis archimedes1897
- [ ] Person: Archimedes — author, basis archimedes1897
- [⚠] Person: William Jones — author, basis unverified
- [⚠] Person: Leonhard Euler — populariser, basis unverified
- [⚠] Person: Johann Heinrich Lambert — author, basis unverified
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [⚠] Claim c1 [theorem]: the ratio of a circle's circumference to its diameter is the same for every circle in the plane — basis unverified
- [⚠] Claim c2 [definition]: an arc of radius r subtending an angle at the centre has length r times that angle in radians, so a full turn is two pi radians — basis unverified
- [⚠] Claim c3 [theorem]: the ratio survives rescaling because similarity multiplies every length by the same factor — basis unverified
- [⚠] Claim c4 [theorem]: on a sphere of radius R the circumference of a circle of geodesic radius r is two pi R sine of r over R, and in the hyperbolic plane it is two pi sinh r — basis unverified
- [⚠] Claim c5 [theorem]: in the hyperbolic plane the ratio starts above pi and climbs without limit as the radius grows — basis unverified
- [⚠] Claim c6 [theorem]: the circumference is the derivative of the area with respect to the radius — basis unverified
- Gap: the relation between a constant circumference ratio and the parallel postulate needs a reviewed source in the foundations of geometry
- Gap: the hyperbolic and spherical circumference formulas need a check by a geometer before the demonstration is relied on
- Gap: the dates for Lambert and Lindemann are textbook values that still await a check against the recorded works
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 088 Continued fractions  (score 14)

- [ ] Date: 16th century — status attributed, basis struik1969
- [⚠] Person: Christiaan Huygens — author, basis unverified
- [ ] Person: Leonhard Euler — author, basis euler1744
- [⚠] Person: Joseph-Louis Lagrange — author, basis unverified
- [⚠] Person: Johann Heinrich Lambert — author, basis unverified
- [⚠] Claim c1 [definition]: a continued fraction writes a real number as a nested chain of reciprocals, with an integer part and positive partial quotients — basis unverified
- [⚠] Claim c2 [theorem]: a finite expansion gives a rational number and an infinite one an irrational, and the eventually periodic expansions are exactly the quadratic irrationals — basis unverified
- [⚠] Claim c3 [theorem]: each convergent is the best rational approximation available at its denominator, with error less than one over the product of consecutive denominators — basis unverified
- [⚠] Claim c4 [theorem]: the denominators grow at least as fast as the Fibonacci numbers, so the truncations converge — basis unverified
- [⚠] Claim c5 [theorem]: the convergents of root two solve Pell's equation with alternating signs — basis unverified
- [⚠] Claim c6 [theorem]: Lambert used a continued fraction for the tangent to prove that pi is irrational in 1761 — basis unverified
- Gap: the claims about sixteenth-century root extraction and Huygens’s gear train rest on secondary sources not yet recorded in research/references.bib
- Gap: the attribution of the periodicity theorem to Lagrange needs checking against the original memoir
- Gap: the numerical values for the convergents of π and of √2 should be recomputed independently of the script used here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 092 Prime number theorem  (score 14)

- [ ] Date: 1896 — status attested, basis hadamard1896
- [  ] Secondary date: Adrien-Marie Legendre (1798) — basis legendre1798
- [⚠] Secondary date: Erdős and Selberg (1949) — basis unverified
- [⚠] Person: Carl Friedrich Gauss — author, basis unverified
- [⚠] Person: Adrien-Marie Legendre — author, basis unverified
- [⚠] Person: Pafnuty Chebyshev — author, basis unverified
- [ ] Person: Jacques Hadamard — independent, basis hadamard1896
- [ ] Person: Charles de la Vallée Poussin — independent, basis valleepoussin1896
- [⚠] Claim c1 [theorem]: the number of primes up to x is asymptotic to x divided by the natural logarithm of x — basis unverified
- [⚠] Claim c2 [theorem]: the statement is equivalent to the Chebyshev function theta of x being asymptotic to x — basis unverified
- [⚠] Claim c3 [theorem]: Chebyshev proved that the ratio, if it has a limit, must equal one, and gave explicit bounds trapping the count between constant multiples — basis unverified
- [⚠] Claim c4 [proof-sketch]: the proof turns on the pole of zeta at one and on zeta having no zeros on the line of real part equal to one — basis unverified
- [⚠] Claim c5 [empirical]: the counts below one million, 78498 against 72382, are evidence and not proof — basis unverified
- Gap: the attributions to Legendre, Gauss, Chebyshev, Hadamard, de la Vallée Poussin, Erdős and Selberg rest on secondary sources not yet recorded in research/references.bib
- Gap: the numerical table of prime counts should be recomputed independently of the script used here
- Gap: the Chebyshev bound is given as a sketch and needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 142 Knot invariants  (score 14)

- [ ] Date: 1928 — status attested, basis alexander1928
- [ ] Person: James Waddell Alexander — author, basis alexander1928
- [ ] Person: Vaughan Jones — author, basis jones1985
- [⚠] Person: Peter Guthrie Tait — independent, basis unverified
- [⚠] Person: Charles Newton Little — independent, basis unverified
- [⚠] Person: Kurt Reidemeister — author, basis unverified
- [⚠] Claim c1 [definition]: an invariant assigns to a knot algebraic or polynomial data that is the same for every diagram of the knot — basis unverified
- [⚠] Claim c2 [theorem]: two knots with different invariants are certainly different, but equal values prove nothing — basis unverified
- [⚠] Claim c3 [theorem]: the Alexander polynomial of the trefoil is neither one nor a unit multiple of one, so the trefoil cannot be untied — basis unverified
- [⚠] Claim c4 [theorem]: the Alexander polynomial cannot separate a knot from its mirror image, but the Jones polynomial can — basis unverified
- [⚠] Claim c5 [theorem]: a quantity computed from a diagram is an invariant exactly when the three Reidemeister moves leave it unchanged — basis unverified
- [⚠] Claim c6 [conjecture]: whether the Jones polynomial detects the unknot is open — basis unverified
- Gap: the attribution of the knot tables to Tait and Little rests on secondary accounts and needs primary sources
- Gap: the claim that the HOMFLY polynomial was found independently by several groups in the same year needs its recorded source checked
- Gap: the status of the question whether the Jones polynomial detects the unknot should be rechecked before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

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
- Gap: the attribution of the orientable classification to Möbius and Jordan, and the non-orientable case to Klein, rests on secondary accounts and needs primary sources
- Gap: the claim that the homeomorphism problem is undecidable for compact four-manifolds should be checked against Markov’s argument before publication
- Gap: the induction in the insight section is a sketch; the existence lemma for a non-separating curve is asserted, not proved
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 144 Poincaré conjecture and Ricci flow  (score 14)

- [ ] Date: 1904–2003 — status attributed, basis poincare1904
- [ ] Person: Henri Poincaré — author, basis poincare1904
- [⚠] Person: Stephen Smale — independent, basis unverified
- [⚠] Person: Michael Freedman — independent, basis unverified
- [⚠] Person: Richard Hamilton — author, basis unverified
- [ ] Person: Grigori Perelman — author, basis perelman2002
- [⚠] Claim c1 [theorem]: a closed simply connected three-manifold is homeomorphic to the three-sphere — basis unverified
- [⚠] Claim c2 [definition]: simple connectivity is triviality of the fundamental group — basis unverified
- [⚠] Claim c3 [model]: Ricci flow deforms the metric in the direction that averages curvature out — basis unverified
- [⚠] Claim c4 [theorem]: the round three-sphere shrinks under Ricci flow and vanishes in finite time — basis unverified
- [⚠] Claim c5 [theorem]: every closed three-manifold splits into pieces carrying one of eight geometries, and the conjecture is the case with nothing to split — basis unverified
- [⚠] Claim c6 [theorem]: in dimension four there are infinitely many simply connected closed manifolds, so no loop condition pins one down — basis unverified
- Gap: the sequence from Poincaré’s 1904 complement through Smale, Freedman, Hamilton and Perelman awaits a check against the recorded works before the dates can stand
- Gap: the account of Ricci flow with surgery compresses Perelman’s three preprints into a paragraph and needs mathematical review
- Gap: the claim that geometrisation yields a complete classification of closed three-manifolds should be checked against the precise statement
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 166 Nyquist–Shannon sampling theorem  (score 14)

- [ ] Date: 1928–1949 — status disputed, basis nyquist1928
- [⚠] Secondary date: E. T. Whittaker (1915) — basis unverified
- [⚠] Secondary date: Vladimir Kotelnikov (1933) — basis unverified
- [  ] Secondary date: Claude Shannon (1949) — basis shannon1949b
- [ ] Person: Harry Nyquist — author, basis nyquist1928
- [ ] Person: Claude Shannon — author, basis shannon1949b
- [⚠] Person: E. T. Whittaker — independent, basis unverified
- [⚠] Person: Vladimir Kotelnikov — independent, basis unverified
- [⚠] Claim c1 [theorem]: a signal that contains no frequencies above a highest frequency is determined completely by its samples taken faster than twice that frequency — basis unverified
- [⚠] Claim c2 [theorem]: at or below twice the highest frequency the determination fails, since two different band-limited signals can produce exactly the same samples — basis unverified
- [⚠] Claim c3 [theorem]: the reconstruction is a sum of shifted sinc functions — basis unverified
- [⚠] Claim c4 [proof-sketch]: sampling in time multiplies by a train of impulses, which repeats the spectrum at intervals of the sampling frequency, so overlap is permanent and no filter can separate the copies — basis unverified
- [⚠] Claim c5 [theorem]: a 2200 Hz tone sampled at 2500 Hz has exactly the samples of a 300 Hz tone, so no reconstruction can tell which was sent — basis unverified
- [⚠] Claim c6 [empirical]: the reconstruction of a cosine at a point halfway between samples, with 401 terms, gave 0.587781 against a true value of 0.587785 — basis unverified
- Gap: the 1928, 1933, 1949 and earlier interpolation sources await a check against the recorded works before this account can be treated as final
- Gap: the reconstruction figures were computed here by truncating a sinc series and need an independent check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 196 Conservation of energy  (score 14)

- [ ] Date: 1847 — status attested, basis helmholtz1847
- [⚠] Secondary date: Gottfried Wilhelm Leibniz (1680) — basis unverified
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [⚠] Person: James Prescott Joule — independent, basis unverified
- [ ] Person: Hermann von Helmholtz — author, basis helmholtz1847
- [⚠] Person: Emmy Noether — author, basis unverified
- [⚠] Person: Wolfgang Pauli — author, basis unverified
- [⚠] Claim c1 [model]: in an isolated system the total energy at one moment equals the total at any later moment — basis unverified
- [⚠] Claim c2 [proof-sketch]: multiplying Newton's second law by the velocity and integrating along the path gives the work-energy statement — basis unverified
- [⚠] Claim c3 [theorem]: a device cannot deliver work without drawing on an equivalent store — basis unverified
- [⚠] Claim c4 [theorem]: energy is the quantity associated with invariance under shifts of time — basis unverified
- [⚠] Claim c5 [empirical]: when beta decay appeared to lose energy around 1930, Pauli proposed an unseen particle, and the neutrino was detected in 1956 — basis unverified
- Gap: the remark about energy in a general curved spacetime needs a relativity review before the entry advances
- Gap: the beta-decay and neutrino dates need checking against a history-of-physics source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 197 Conservation of momentum  (score 14)

- [ ] Date: 1687 — status attested, basis newton1687
- [⚠] Secondary date: Christiaan Huygens (1650) — basis unverified
- [⚠] Person: René Descartes — author, basis unverified
- [⚠] Person: Christiaan Huygens — independent, basis unverified
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Emmy Noether — author, basis unverified
- [⚠] Claim c1 [model]: the vector sum of the momenta of all the parts of an isolated system stays constant in time — basis unverified
- [⚠] Claim c2 [theorem]: internal forces cancel in pairs, so only an external force can change the total momentum — basis unverified
- [⚠] Claim c3 [theorem]: the total momentum is the total mass times the velocity of the centre of mass — basis unverified
- [⚠] Claim c4 [theorem]: the total momentum is unchanged in a perfectly inelastic collision while the kinetic energy falls — basis unverified
- [⚠] Claim c5 [model]: if a force takes time to arrive, momentum appears to disappear in between, and Maxwell's equations restore the balance by giving the field its own momentum — basis unverified
- [⚠] Claim c6 [theorem]: momentum is what translation invariance produces — basis unverified
- Gap: the attributions to Descartes and Huygens rest on standard secondary accounts and need primary sources
- Gap: the claim that field momentum restores the balance needs review by a mathematical physicist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 199 Principle of least action  (score 14)

- [ ] Date: 1744 — status attributed, basis maupertuis1744
- [⚠] Secondary date: Pierre de Fermat (1660) — basis unverified
- [⚠] Person: Pierre de Fermat — independent, basis unverified
- [ ] Person: Pierre Louis Maupertuis — author, basis maupertuis1744
- [⚠] Person: Leonhard Euler — author, basis unverified
- [⚠] Person: William Rowan Hamilton — author, basis unverified
- [⚠] Claim c1 [model]: among all paths between two fixed endpoints, the path the system follows makes the first variation of the action vanish — basis unverified
- [⚠] Claim c2 [definition]: the action is a functional, assigning a number to each whole path, and the condition is the infinite-dimensional analogue of setting a derivative to zero — basis unverified
- [⚠] Claim c3 [proof-sketch]: varying the path and integrating by parts turns the stationarity condition into a differential equation, because the variation vanishes at both ends — basis unverified
- [⚠] Claim c4 [theorem]: the straight path is a minimum for a free particle, but for a harmonic oscillator over a long interval the stationary path is a saddle — basis unverified
- [⚠] Claim c5 [definition]: Maupertuis integrated mass times speed with respect to distance, which is a different object from the integral of L over time — basis unverified
- [⚠] Claim c6 [model]: the classical principle is the short-wavelength limit of a quantum statement, where Feynman's path integral sums a phase over every path — basis unverified
- Gap: the historical relation between Maupertuis’s quantity and the modern Lagrangian awaits a check against the recorded works, since the two actions are different objects
- Gap: the theological framing of Maupertuis’s principle is asserted in general terms and needs a citable source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 203 Maxwell’s equations  (score 14)

- [ ] Date: 1865–1873 — status attributed, basis maxwell1865
- [ ] Person: James Clerk Maxwell — author, basis maxwell1865
- [⚠] Person: Michael Faraday — independent, basis unverified
- [⚠] Person: Oliver Heaviside — editor, basis unverified
- [⚠] Person: Heinrich Hertz — author, basis unverified
- [⚠] Claim c1 [model]: the divergence of the electric field equals the charge density divided by the vacuum permittivity, and the divergence of the magnetic field is zero — basis unverified
- [⚠] Claim c2 [model]: a changing magnetic field circulates the electric field, and a changing electric field circulates the magnetic field — basis unverified
- [⚠] Claim c3 [theorem]: eliminating one field gives a wave equation whose speed is one over the square root of mu-zero epsilon-zero — basis unverified
- [⚠] Claim c4 [empirical]: the computed speed, 2.998 times ten to the eighth metres per second, is the measured speed of light — basis unverified
- [⚠] Claim c5 [theorem]: the equations supply a speed without naming a reference frame, which sits badly with Newtonian mechanics — basis unverified
- [⚠] Claim c6 [theorem]: the fields carry energy with density one half epsilon-zero E squared plus B squared over mu-zero, and momentum with density E cross B over mu-zero c squared — basis unverified
- Gap: the relation between Maxwell’s original quaternion formulation and the modern vector form needs primary-source checking
- Gap: the priority of the displacement current and of the four-equation vector form is stated here only in outline
- Gap: the sign conventions and unit system are stated for SI; Gaussian-unit forms differ
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 204 Gauss’s law  (score 14)

- [ ] Date: 1830s — status attributed, basis gauss1839
- [⚠] Secondary date: Charles-Augustin de Coulomb (1780) — basis unverified
- [⚠] Secondary date: Henry Cavendish (None) — basis unverified
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1839
- [⚠] Person: Charles-Augustin de Coulomb — independent, basis unverified
- [⚠] Person: Henry Cavendish — independent, basis unverified
- [⚠] Claim c1 [model]: the flux of the electric field through any closed surface equals the net charge enclosed divided by the vacuum permittivity — basis unverified
- [⚠] Claim c2 [theorem]: by the divergence theorem the same content can be written locally, as the divergence of E equals the charge density over epsilon-zero — basis unverified
- [⚠] Claim c3 [proof-sketch]: the flux depends only on the enclosed charge because the field falls as the inverse square while the area of a patch grows as the square of the distance — basis unverified
- [⚠] Claim c4 [theorem]: for a uniformly charged sphere the field outside is that of a point charge at the centre, and symmetry gives the field of a line and of a sheet — basis unverified
- [⚠] Claim c5 [theorem]: the same argument with minus four pi G in place of one over epsilon-zero gives Gauss's law for gravity and the shell theorem — basis unverified
- [⚠] Claim c6 [theorem]: the flux through one far face of a cube with a charge at a corner is Q over twenty-four epsilon-zero — basis unverified
- Gap: the priority between Cavendish, Coulomb and Gauss needs primary-source checking
- Gap: the equivalence of the flux law with Coulomb’s law for static fields is asserted, not proved in full
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 205 Faraday’s law  (score 14)

- [ ] Date: 1831 — status attributed, basis faraday1832
  - Note: 1831 is the year of the experiments; the basis is the 1832 publication
- [⚠] Secondary date: Joseph Henry (None) — basis unverified
- [ ] Person: Michael Faraday — author, basis faraday1832
- [⚠] Person: Joseph Henry — independent, basis unverified
- [⚠] Person: Franz Neumann — author, basis unverified
- [⚠] Claim c1 [model]: the circulation of the electric field around a closed loop equals minus the rate of change of the magnetic flux through a spanning surface — basis unverified
- [⚠] Claim c2 [theorem]: a changing magnetic flux is a source of circulation, so the induced electric field is not conservative and no scalar potential describes it globally — basis unverified
- [⚠] Claim c3 [model]: the induced current always runs so as to oppose the change that produced it — basis unverified
- [⚠] Claim c4 [theorem]: Lenz's sign follows from energy, since an induced current that assisted the change would generate energy from nothing — basis unverified
- [⚠] Claim c5 [theorem]: the flux rule does not distinguish a motional from a transformer electromotive force, since the microscopic cause depends on the frame and the flux does not — basis unverified
- [⚠] Claim c6 [theorem]: the total charge that flows while the rod moves a distance is the change in flux divided by the resistance, independent of how fast the rod travels — basis unverified
- Gap: the priority between Faraday and Henry needs primary-source checking
- Gap: the treatment of motional versus transformer electromotive force is a sketch and needs a physicist’s review
- Gap: the rotating-coil formula quoted in the significance is stated without derivation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 209 Lorentz transformation  (score 14)

- [ ] Date: 1890s — status attributed, basis lorentz1895
- [⚠] Secondary date: Woldemar Voigt (1887) — basis unverified
- [⚠] Secondary date: Henri Poincaré (1905) — basis unverified
- [  ] Secondary date: Albert Einstein (1905) — basis einstein1905c
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [⚠] Person: Henri Poincaré — author, basis unverified
- [ ] Person: Hendrik Lorentz — author, basis lorentz1895
- [⚠] Person: Woldemar Voigt — independent, basis unverified
- [⚠] Claim c1 [definition]: the transformation is a pair of linear equations converting the coordinates of one inertial frame into another — basis unverified
- [⚠] Claim c2 [theorem]: the boost leaves the quantity c squared t squared minus x squared unchanged — basis unverified
- [⚠] Claim c3 [proof-sketch]: linearity, the constancy of the speed of light and the requirement that the inverse boost undo the boost force the factor to be the Lorentz factor — basis unverified
- [⚠] Claim c4 [theorem]: boosts compose as additions of rapidity, so no finite sequence of boosts reaches the speed of light — basis unverified
- [⚠] Claim c5 [theorem]: the inverse transformation is the same pair with the velocity negated, so neither frame is privileged — basis unverified
- Gap: the derivation sketch assumes that the coordinate map is linear without deriving that assumption from the two postulates
- Gap: the attributions to Voigt, Lorentz, Poincaré and Einstein need primary and secondary source records before the history section can be trusted
- Gap: the reciprocity discussion needs a mathematical review for sign and orientation conventions
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 217 Schwarzschild solution  (score 14)

- [ ] Date: 1916 — status attested, basis schwarzschild1916
- [⚠] Secondary date: Droste (None) — basis unverified
- [ ] Person: Karl Schwarzschild — author, basis schwarzschild1916
- [⚠] Person: Droste — independent, basis unverified
- [⚠] Person: Oppenheimer — author, basis unverified
- [⚠] Person: Snyder — author, basis unverified
- [⚠] Claim c1 [definition]: the Schwarzschild radius is twice the gravitational constant times the mass divided by the speed of light squared — basis unverified
- [⚠] Claim c2 [definition]: the metric holds for a spherically symmetric vacuum outside the source with a vanishing cosmological constant — basis unverified
- [⚠] Claim c3 [theorem]: the surface at the Schwarzschild radius is not a singularity of curvature, because the full contraction of the Riemann tensor is finite there and diverges only at the centre — basis unverified
- [⚠] Claim c4 [analogy]: the older reading, that the escape velocity at the horizon reaches the speed of light, gives the right radius for the wrong reason and is an analogy rather than a derivation — basis unverified
- [⚠] Claim c5 [empirical]: the predicted shadow of the black hole in M87 has an angular diameter of 39.7 microarcseconds, against a reported ring of about 42 — basis unverified
- Gap: the closed-form value of the proper-distance integral is quoted numerically, not derived step by step
- Gap: the priority relation between Schwarzschild and Droste needs primary sources
- Gap: the claim that the horizon was reinterpreted only in the 1950s and 1960s needs a history-of-physics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 239 Higgs mechanism  (score 14)

- [ ] Date: 1963–2013 — status attributed, basis higgs1964
  - Note: the span runs from the 1963 condensed-matter precursor to the 2013 discovery of the boson; the basis is the 1964 paper
- [  ] Secondary date: Robert Brout and François Englert (1964) — basis brout1964
- [⚠] Secondary date: Gerald Guralnik, Carl Hagen and Tom Kibble (1964) — basis unverified
- [ ] Person: Peter Higgs — author, basis higgs1964
- [ ] Person: François Englert — author, basis brout1964
- [ ] Person: Robert Brout — author, basis brout1964
- [⚠] Person: Gerald Guralnik — author, basis unverified
- [⚠] Person: Philip Anderson — independent, basis unverified
- [⚠] Claim c1 [theorem]: a gauge symmetry forbids a mass term for the gauge boson, because such a term is not invariant under a gauge transformation — basis unverified
- [⚠] Claim c2 [model]: with a scalar potential whose minima form a ring away from zero, the vacuum selects one point and the gauge bosons coupled to the broken generators acquire a mass proportional to the expectation value — basis unverified
- [⚠] Claim c3 [theorem]: in the abelian model the kinetic term of the scalar contains half g v squared times A mu A mu, so the gauge boson acquires mass g v — basis unverified
- [⚠] Claim c4 [empirical]: the W and Z bosons were found at CERN in 1983 with the masses the theory required, 80.377 and 91.188 GeV — basis unverified
- [⚠] Claim c5 [empirical]: the scalar boson was found in 2012 at 125 GeV, and the measured mass is 125.25 GeV — basis unverified
- [⚠] Claim c6 [model]: with the measured couplings the quartic term runs to negative values near ten to the ten GeV, which makes the vacuum metastable rather than stable — basis unverified
- Gap: the numerical values in the demonstration are a reconstruction from measured masses, not a prediction, and scheme dependence of the couplings is not treated
- Gap: the metastability estimate depends on the top quark mass and on higher-order corrections not reviewed here
- Gap: attribution of the 1964 papers and the naming convention rests on secondary accounts
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 007 Irrationality of √2  (score 13)

- [ ] Date: 5th century BCE — status attributed, basis heath1921
- [⚠] Person: Hippasus — author, basis unverified
- [⚠] Person: Theodorus — author, basis unverified
- [⚠] Person: Eudoxus — author, basis unverified
- [ ] Person: Dedekind — author, basis dedekind1872
- [⚠] Claim c1 [theorem]: the square root of two is not a rational number, because no fraction of two integers has square exactly two — basis unverified
- [⚠] Claim c2 [theorem]: a square is even only when its root is even, so the assumption of lowest terms is contradicted — basis unverified
- [⚠] Claim c3 [theorem]: counting how often two divides each side of the equation gives an even count on the left and an odd count on the right — basis unverified
- [⚠] Claim c4 [theorem]: the square root of every natural number that is not a perfect square is irrational — basis unverified
- [⚠] Claim c5 [theorem]: neither terminating nor recurring decimals can represent the square root of two, since either behaviour would exhibit a fraction — basis unverified
- [⚠] Claim c6 [empirical]: fractions can come closer at every accuracy, but every fraction is either slightly too short or slightly too long — basis unverified
- Gap: the Hippasus story is recorded only in late sources and is presented here as legend, not evidence
- Gap: the claim that Book V of the Elements answers the problem of incommensurables needs checking against a translation and a commentary
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 013 Pascal’s triangle  (score 13)

- [ ] Date: 11th century — status attributed, basis martzloff1997
- [⚠] Person: Jia Xian — author, basis unverified
- [⚠] Person: Yang Hui — author, basis unverified
- [⚠] Person: Omar Khayyam — author, basis unverified
- [ ] Person: Al-Karaji — author, basis alkaraji1010
- [ ] Person: Pascal — author, basis pascal1665
- [⚠] Claim c1 [definition]: each entry of the triangle is the sum of the two entries above it, with ones along the edges — basis unverified
- [⚠] Claim c2 [theorem]: the recurrence with the boundary values generates the whole array, and the array is unique — basis unverified
- [⚠] Claim c3 [theorem]: a k-element subset either contains n or does not, so the two classes are disjoint and their sizes add — basis unverified
- [⚠] Claim c4 [theorem]: the factorial formula for the coefficients follows from the recurrence by induction — basis unverified
- [⚠] Claim c5 [theorem]: the row sums double at every step, from one at row zero to two to the n at row n — basis unverified
- [⚠] Claim c6 [theorem]: colouring an entry black when it is odd and white when it is even shows a jagged approximation to a fractal — basis unverified
- Gap: the priority relations among the Chinese, Persian and Arabic sources await a check against the sources the entry names
- Gap: the induction step and the row-sum argument need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 049 The limit  (score 13)

- [ ] Date: 1860s — status attributed, basis boyer2011
- [  ] Secondary date: Bolzano (1817) — basis bolzano1817
- [⚠] Person: Weierstrass — author, basis unverified
- [⚠] Person: Berkeley — critic, basis unverified
- [ ] Person: Bolzano — independent, basis bolzano1817
- [ ] Person: Cauchy — author, basis cauchy1821
- [⚠] Person: Fréchet — independent, basis unverified
- [⚠] Claim c1 [definition]: the limit of f at a is L when every positive tolerance on the output can be met within some positive distance of a — basis unverified
- [⚠] Claim c2 [theorem]: a function has at most one limit at a point — basis unverified
- [⚠] Claim c3 [theorem]: values along every sequence approaching the point tend to the limit — basis unverified
- [⚠] Claim c4 [theorem]: the definition holds in any metric space once the absolute value is replaced by a distance function — basis unverified
- [⚠] Claim c5 [theorem]: putting the distance before the tolerance makes the definition far stronger than intended — basis unverified
- Gap: the attribution of the epsilon-delta definition to Weierstrass, and its route into print, awaits a check against the sources the entry names
- Gap: the claim that Bolzano's 1817 pamphlet went unread needs a source
- Gap: the numerical illustration uses a linear function, so a second example with a non-constant delta would strengthen the demonstration
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 065 The imaginary unit  (score 13)

- [ ] Date: 1545 — status attested, basis cardano1545
- [ ] Person: Gerolamo Cardano — author, basis cardano1545
- [ ] Person: Rafael Bombelli — author, basis bombelli1572
- [⚠] Person: René Descartes — critic, basis unverified
- [⚠] Person: Leonhard Euler — populariser, basis unverified
- [⚠] Person: William Rowan Hamilton — author, basis unverified
- [⚠] Claim c1 [definition]: i squared equals minus one is a stipulation rather than an equation waiting to be solved — basis unverified
- [⚠] Claim c2 [theorem]: multiplication by i is a quarter turn in the plane — basis unverified
- [⚠] Claim c3 [theorem]: the pair rule builds a genuine field in which the new symbol squares to minus one — basis unverified
- [⚠] Claim c4 [theorem]: Cardano's formula routes the real root of x cubed equals fifteen x plus four through square roots of negative numbers — basis unverified
- [⚠] Claim c5 [theorem]: a calculation with i that ends at a real number is a theorem about the reals — basis unverified
- Gap: the Cardano, Bombelli, Descartes, Euler and Gauss dates are the conventional account and need primary-source verification
- Gap: the claim that no route through real radicals can solve an irreducible cubic needs a citation to its nineteenth-century proof
- Gap: the demonstration needs independent checking of the sign convention in Cardano's formula
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 077 Argument principle  (score 13)

- [ ] Date: 19th century — status attributed, basis cauchy1831
  - Note: the principle is read off the residue calculus of 1831; the memoir that states it explicitly (1855) is not yet in the bibliography
- [⚠] Secondary date: Eugène Rouché (1862) — basis unverified
- [⚠] Person: Augustin-Louis Cauchy — author, basis unverified
- [⚠] Person: Eugène Rouché — author, basis unverified
- [⚠] Claim c1 [theorem]: the total change in the argument of a function around a closed contour equals two pi times the number of zeros minus the number of poles inside — basis unverified
- [⚠] Claim c2 [theorem]: a zero makes the image curve cross the origin in the positive sense and a pole in the negative sense — basis unverified
- [⚠] Claim c3 [theorem]: the integral of f prime over f around the contour equals two pi i times the number of zeros minus poles — basis unverified
- [⚠] Claim c4 [theorem]: if one function is smaller in modulus than another on the contour, their sum has as many zeros inside as the larger — basis unverified
- [⚠] Claim c5 [model]: a frequency-response curve encircling a point gives the number of unstable closed-loop poles — basis unverified
- Gap: the argument is treated as a continuous function along the contour without a formal construction
- Gap: Rouché’s theorem is stated as a corollary and not proved in full
- Gap: the Nyquist application is described in outline and needs an engineering review before publication
- Gap: no single date is recorded here: the principle is Cauchy's geometric reading of the residue calculus, and the entry dates Rouché’s test to the 1860s without claiming a first statement of the principle itself
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 078 Riemann mapping theorem  (score 13)

- [ ] Date: 1851 — status disputed, basis riemann1851
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [⚠] Person: Karl Weierstrass — critic, basis unverified
- [⚠] Person: David Hilbert — author, basis unverified
- [⚠] Person: William Fogg Osgood — author, basis unverified
- [ ] Person: Constantin Carathéodory — author, basis caratheodory1912
- [⚠] Claim c1 [theorem]: every simply connected proper domain of the plane can be mapped one-to-one and conformally onto the unit disk — basis unverified
- [⚠] Claim c2 [theorem]: the map is unique once a chosen point is sent to zero with a positive derivative there — basis unverified
- [⚠] Claim c3 [theorem]: conformal maps are exactly the coordinate changes that a two-dimensional electrostatic or ideal-flow problem cannot detect — basis unverified
- [⚠] Claim c4 [theorem]: the theorem sorts all simply connected proper domains into one conformal class — basis unverified
- [⚠] Claim c5 [theorem]: in three or more dimensions conformal maps of domains are restrictions of Möbius transformations — basis unverified
- Gap: the attribution of the first complete proof needs primary sources; Osgood, Carathéodory and Koebe are all candidates depending on how completeness is judged
- Gap: the extremal argument in the insight section is a sketch and needs independent review, especially the derivative factor that forces surjectivity
- Gap: the Joukowski map’s role in aerofoil theory awaits a check against the recorded works before the attribution is treated as settled
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 095 Modularity theorem  (score 13)

- [ ] Date: 1955–2001 — status attested, basis shimura1989
  - Note: the display year records the origin of the conjecture; the basis is a later memoir
- [  ] Secondary date: Breuil, Conrad, Diamond and Taylor (2001) — basis breuil2001
- [⚠] Person: Yutaka Taniyama — author, basis unverified
- [⚠] Person: Goro Shimura — author, basis unverified
- [⚠] Person: Kenneth Ribet — author, basis unverified
- [ ] Person: Andrew Wiles — author, basis wiles1995
- [ ] Person: Christophe Breuil — author, basis breuil2001
- [⚠] Claim c1 [theorem]: every elliptic curve over the rationals has a cusp form of weight two and the same level whose coefficients match the point counts at every prime — basis unverified
- [⚠] Claim c2 [theorem]: equivalently there is a non-constant morphism from the modular curve of level N to the curve — basis unverified
- [⚠] Claim c3 [theorem]: the theorem matches isogeny classes of curves with newforms, not curves one for one, since isogenous curves share a form — basis unverified
- [⚠] Claim c4 [proof-sketch]: the mechanism is the L-function, since both sides satisfy a functional equation with the same conductor and gamma factors — basis unverified
- [⚠] Claim c5 [theorem]: modularity proves Fermat's Last Theorem, because the Frey curve would be semistable and therefore modular — basis unverified
- [⚠] Claim c6 [empirical]: the level eleven curve and the eta product agree at five primes, which is evidence and not proof — basis unverified
- Gap: the point counts and eta-product coefficients in the demonstration were computed during this edit and need independent re-derivation
- Gap: the conductor and discriminant of the example curve need checking against a curated elliptic-curve database
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 100 Determinant  (score 13)

- [ ] Date: late 17th century — status attributed, basis leibniz1693
- [ ] Person: Gottfried Leibniz — author, basis leibniz1693
- [⚠] Person: Seki Takakazu — independent, basis unverified
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1812
- [⚠] Person: Arthur Cayley — author, basis unverified
- [⚠] Person: James Joseph Sylvester — author, basis unverified
- [⚠] Claim c1 [definition]: the determinant is a sum over all permutations of the sign of the permutation times a product of entries, one from each row and column — basis unverified
- [⚠] Claim c2 [definition]: the determinant is the signed volume of the parallelepiped spanned by the columns — basis unverified
- [⚠] Claim c3 [theorem]: exactly one function is linear in each column, alternating and one on the identity, and the permutation sum is that function — basis unverified
- [⚠] Claim c4 [theorem]: the determinant of a product is the product of the determinants — basis unverified
- [⚠] Claim c5 [theorem]: a zero determinant means dependent columns, no inverse, and a collapse of volume — basis unverified
- Gap: the attribution of the earliest work on elimination expressions to Leibniz and Seki Takakazu awaits a check against the recorded works before it can advance
- Gap: the uniqueness theorem for the determinant function is stated with a proof sketch and needs independent mathematical review
- Gap: the numerical remark about small determinants and conditioning needs review by a numerical analyst
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 106 QR decomposition  (score 13)

- [ ] Date: 20th century — status attributed, basis givens1958
- [ ] Person: Jørgen Pedersen Gram — author, basis gram1883
- [ ] Person: Erhard Schmidt — author, basis schmidt1907
- [⚠] Person: Alston Householder — author, basis unverified
- [⚠] Person: Vera Kublanovskaya — independent, basis unverified
- [⚠] Person: John Francis — independent, basis unverified
- [⚠] Claim c1 [theorem]: every real matrix with at least as many rows as columns and independent columns factors as Q R, with orthonormal columns in Q and upper triangular R — basis unverified
- [⚠] Claim c2 [theorem]: the diagonal entry of R is the distance from a column to the span of the earlier ones, so a vanishing diagonal reports rank deficiency — basis unverified
- [⚠] Claim c3 [theorem]: the first k columns of Q span the same subspace as the first k columns of A — basis unverified
- [⚠] Claim c4 [theorem]: the QR algorithm preserves the eigenvalues because each step is an orthogonal similarity, and the iterates converge to triangular form — basis unverified
- [⚠] Claim c5 [theorem]: least squares becomes two triangular solves, with better accuracy than forming the normal equations — basis unverified
- [⚠] Claim c6 [theorem]: the split depends on the order of the columns, while the nested subspaces it induces do not — basis unverified
- Gap: the attribution of the orthogonalisation to Gram, Schmidt, Laplace and Cauchy needs primary-source checking
- Gap: the claims about Householder reflexions, the 1961 QR algorithm and floating-point behaviour need independent numerical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 155 Brownian motion  (score 13)

- [ ] Date: 1820s — status attested, basis brown1828
- [⚠] Secondary date: Louis Bachelier (1900) — basis unverified
- [  ] Secondary date: Albert Einstein (1905) — basis einstein1905
- [ ] Person: Robert Brown — author, basis brown1828
- [⚠] Person: Louis Bachelier — independent, basis unverified
- [ ] Person: Albert Einstein — independent, basis einstein1905
- [⚠] Person: Norbert Wiener — author, basis unverified
- [⚠] Person: Kiyosi Itô — author, basis unverified
- [⚠] Claim c1 [definition]: increments over disjoint intervals are independent, an increment is normally distributed with variance equal to the length of the interval, and the paths are continuous — basis unverified
- [⚠] Claim c2 [theorem]: the paths are continuous and have infinite length in every interval, so they are nowhere differentiable — basis unverified
- [⚠] Claim c3 [theorem]: the sum of squared increments over a partition converges to the length of the interval, which is the quadratic variation — basis unverified
- [⚠] Claim c4 [empirical]: two thousand simulated paths gave a mean quadratic variation of zero point nine nine nine and a standard deviation of zero point zero four four seven — basis unverified
- [⚠] Claim c5 [theorem]: summing against increments in the Itô and midpoint conventions gives different answers, and the difference is half the quadratic variation — basis unverified
- Gap: the claim that Brownian paths have infinite variation is asserted from the divergence of the expected variation, not proved path by path
- Gap: the Brown, Bachelier, Einstein, Wiener, Itô and Black–Scholes attributions rest on secondary accounts that have not yet been checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 158 Chebyshev’s inequality  (score 13)

- [ ] Date: 1867 — status attested, basis chebyshev1867
- [  ] Secondary date: Irénée-Jules Bienaymé (1853) — basis bienayme1853
- [ ] Person: Pafnuty Chebyshev — author, basis chebyshev1867
- [ ] Person: Irénée-Jules Bienaymé — independent, basis bienayme1853
- [⚠] Person: Andrey Markov — author, basis unverified
- [⚠] Person: Francesco Paolo Cantelli — independent, basis unverified
- [⚠] Claim c1 [theorem]: the probability that a variable lies at least k standard deviations from its mean is at most one over k squared — basis unverified
- [⚠] Claim c2 [theorem]: the inequality is Markov's inequality applied to the squared deviation, so the variance cancels out of the answer — basis unverified
- [⚠] Claim c3 [theorem]: the bound is attained exactly by a three-point law with mass one over two k squared at each of the two points — basis unverified
- [⚠] Claim c4 [theorem]: nothing about the distribution is used beyond a finite variance, so the bound holds for every variable whose variance exists — basis unverified
- [⚠] Claim c5 [empirical]: at two standard deviations a normal distribution leaves zero point zero four five five, against a bound of zero point two five — basis unverified
- [⚠] Claim c6 [theorem]: Cantelli's one-sided bound gives one over one plus k squared, and is attained by a two-point law — basis unverified
- Gap: the priority question between Bienaymé in 1853 and Chebyshev in 1867 needs primary-source checking before the discovery section can be treated as settled
- Gap: the claim that Chebyshev wrote the 1867 paper to prove a limit theorem for averages needs verification against the original text
- Gap: the one-sided Cantelli refinement is quoted without a citation to its source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 175 Kolmogorov complexity  (score 13)

- [ ] Date: 1960s — status attributed, basis kolmogorov1965
- [  ] Secondary date: Ray Solomonoff (None) — basis solomonoff1964
- [⚠] Secondary date: Andrei Kolmogorov (None) — basis unverified
- [⚠] Secondary date: Gregory Chaitin (None) — basis unverified
- [ ] Person: Ray Solomonoff — independent, basis solomonoff1964
- [ ] Person: Andrei Kolmogorov — independent, basis kolmogorov1965
- [⚠] Person: Gregory Chaitin — independent, basis unverified
- [⚠] Claim c1 [definition]: the Kolmogorov complexity of a binary string is the length in bits of the shortest program that prints the string and halts — basis unverified
- [⚠] Claim c2 [theorem]: changing the universal machine changes the complexity by at most an additive constant that depends on the machines and not on the string — basis unverified
- [⚠] Claim c3 [theorem]: no program takes a string to its shortest description, so the complexity cannot be computed — basis unverified
- [⚠] Claim c4 [theorem]: fewer than two to the power n minus c strings of length n have complexity below n minus c, so incompressibility is the normal case — basis unverified
- [⚠] Claim c5 [theorem]: Shannon entropy prices an ensemble while Kolmogorov complexity prices one string, and the two agree in the long run for a random source while differing by any amount for a single string — basis unverified
- [⚠] Claim c6 [theorem]: for any consistent theory there is a constant such that the theory cannot prove that a specific string has complexity above that constant — basis unverified
- Gap: the attribution of the definition to Solomonoff, Kolmogorov and Chaitin, and the relation between their formulations, need primary-source checking
- Gap: the statement of Chaitin’s incompleteness result needs a precise formulation and a proof-theory review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 176 P versus NP  (score 13)

- [ ] Date: 1956–1972 — status attributed, basis godel1956
- [⚠] Secondary date: Leonid Levin (1971) — basis unverified
- [ ] Person: Kurt Gödel — author, basis godel1956
- [ ] Person: Stephen Cook — author, basis cook1971
- [⚠] Person: Leonid Levin — independent, basis unverified
- [⚠] Person: Richard Karp — independent, basis unverified
- [⚠] Claim c1 [conjecture]: it is not known whether every problem whose yes answer can be checked in polynomial time can also be solved in polynomial time — basis unverified
- [⚠] Claim c2 [theorem]: satisfiability of Boolean formulas is NP-complete, so one problem carries all of the class — basis unverified
- [⚠] Claim c3 [theorem]: a deterministic machine is a special case of a nondeterministic one, so the class of problems solvable in polynomial time is contained in the class with polynomial certificates — basis unverified
- [⚠] Claim c4 [theorem]: a decision procedure for satisfiability also finds a satisfying assignment by fixing variables one at a time, so search is no harder than decision up to a factor of n — basis unverified
- [⚠] Claim c5 [theorem]: relativising arguments cannot separate the classes, since there are oracles making them equal and oracles making them differ — basis unverified
- [⚠] Claim c6 [theorem]: natural proofs rule out a broad family of circuit lower bounds unless certain cryptographic assumptions fail — basis unverified
- Gap: the 1956 Gödel letter, its exact wording and its relation to the later formulation need primary-source checking
- Gap: the statements of the relativisation and natural-proof barriers are summaries and need a complexity-theory review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 194 Newton’s universal gravitation  (score 13)

- [ ] Date: 1687 — status attested, basis newton1687
- [⚠] Secondary date: Robert Hooke (1670) — basis unverified
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Robert Hooke — independent, basis unverified
- [ ] Person: Henry Cavendish — author, basis cavendish1798
- [⚠] Person: Joseph Bertrand — author, basis unverified
- [⚠] Claim c1 [model]: the gravitational force between two bodies is proportional to the product of their masses and falls as the square of the distance between their centres — basis unverified
- [⚠] Claim c2 [theorem]: an inverse-square force produces elliptical orbits, and the numerical check against the Moon turned a proportionality into a quantitative law — basis unverified
- [⚠] Claim c3 [theorem]: only the inverse square and the linear spring force give closed orbits for every bound set of initial conditions — basis unverified
- [⚠] Claim c4 [empirical]: Cavendish's experiment of 1798 measured the attraction between lead spheres and reported the density of the Earth — basis unverified
- [⚠] Claim c5 [empirical]: Mercury's perihelion precesses by forty-three arcseconds per century more than the other planets can explain, and general relativity accounted for it in 1915 — basis unverified
- [⚠] Claim c6 [empirical]: G is absurdly small, so gravity is negligible between laboratory objects and dominant in the sky only because one side of the comparison is a planet — basis unverified
- Gap: the priority dispute with Hooke needs its recorded source checked and a reading of the relevant correspondence before the discovery section can be treated as settled
- Gap: the claim that Newton delayed publication over a wrong figure for the Earth’s radius is traditional and needs a primary source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 206 Lorentz force  (score 13)

- [ ] Date: 1890s — status attributed, basis lorentz1892
- [ ] Person: Hendrik Antoon Lorentz — author, basis lorentz1892
- [⚠] Person: Oliver Heaviside — independent, basis unverified
- [⚠] Person: Charles-Augustin de Coulomb — independent, basis unverified
- [⚠] Claim c1 [model]: the force on a point charge is the charge times the electric field plus the cross product of its velocity with the magnetic field — basis unverified
- [⚠] Claim c2 [theorem]: the magnetic force is perpendicular to the velocity, so it does no work and the speed of the particle never changes — basis unverified
- [⚠] Claim c3 [theorem]: in a uniform magnetic field the particle moves in a circle whose radius grows with speed and shrinks with field strength — basis unverified
- [⚠] Claim c4 [theorem]: the period of the circle, two pi m over q B, does not contain the speed, which is the principle of the cyclotron — basis unverified
- [⚠] Claim c5 [theorem]: a velocity selector passes charges of one speed, the ratio of E to B, and deflects slower and faster ones away — basis unverified
- [⚠] Claim c6 [theorem]: a velocity-dependent force cannot be written as minus the gradient of a scalar potential, so the momentum conjugate to position is m v plus q A — basis unverified
- Gap: the attribution of the force law to Lorentz rather than to Heaviside or others needs primary-source checking
- Gap: the statement that the force follows from a Lagrangian is given without deriving the Euler–Lagrange equations
- Gap: relativistic corrections to the circular motion are mentioned but not calculated
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 208 Reynolds number  (score 13)

- [ ] Date: 1883 — status attested, basis reynolds1883
- [ ] Person: Osborne Reynolds — author, basis reynolds1883
- [⚠] Person: George Gabriel Stokes — independent, basis unverified
- [⚠] Person: Edward Mills Purcell — author, basis unverified
- [⚠] Claim c1 [definition]: the Reynolds number is the density times the flow speed times a characteristic length, divided by the dynamic viscosity — basis unverified
- [⚠] Claim c2 [theorem]: the number compares the inertial term of the momentum equation with the viscous term — basis unverified
- [⚠] Claim c3 [model]: large Reynolds number means inertia wins and the flow may become turbulent, while small means viscosity wins and motion stops when the driving stops — basis unverified
- [⚠] Claim c4 [theorem]: two flows with the same Reynolds number and the same geometry are the same flow, which is why a model can stand in for an aircraft — basis unverified
- [⚠] Claim c5 [theorem]: at Reynolds numbers well below one a reciprocal motion produces no net displacement, so a bacterium must use a rotating helical flagellum — basis unverified
- [⚠] Claim c6 [theorem]: a one-tenth-scale model in the same fluid must run at ten times the speed to match the prototype's Reynolds number — basis unverified
- Gap: the critical Reynolds number for pipe flow is quoted as a range and depends on disturbance level; it needs an engineering source
- Gap: the dynamic-similarity argument omits surface roughness, compressibility and surface tension
- Gap: the attribution and date of Reynolds’s pipe experiments need primary-source checking
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 211 Time dilation and length contraction  (score 13)

- [ ] Date: 1905 — status attested, basis einstein1905c
- [⚠] Secondary date: George FitzGerald (1889) — basis unverified
- [  ] Secondary date: Hendrik Lorentz (1892) — basis lorentz1892
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [⚠] Person: Hendrik Lorentz — author, basis unverified
- [⚠] Person: George FitzGerald — independent, basis unverified
- [⚠] Claim c1 [theorem]: the coordinate time between two events on a moving clock is the Lorentz factor times the proper time the clock reads — basis unverified
- [⚠] Claim c2 [theorem]: the measured length of a moving rod is its rest length divided by the Lorentz factor — basis unverified
- [⚠] Claim c3 [proof-sketch]: both relations follow from the invariance of the interval, with the clock at rest in its own frame and the two ends of the rod marked at one instant — basis unverified
- [⚠] Claim c4 [empirical]: fast muons in cosmic rays reach the ground because their laboratory lifetime is about ten times their rest lifetime — basis unverified
- [⚠] Claim c5 [empirical]: airborne caesium clocks in 1971 found differences of the predicted size once kinematic and gravitational contributions were both included — basis unverified
- Gap: the light-clock argument assumes a particular clock design and needs a remark on why the result is independent of the mechanism
- Gap: the historical claims about FitzGerald, Lorentz, Ives and Stilwell, and the airborne-clock experiments need source records
- Gap: the treatment of acceleration is confined to the statement that the travelling clock reads less, without integrating proper time
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 214 Equivalence principle  (score 13)

- [ ] Date: 1907 — status attributed, basis einstein1907
- [ ] Person: Albert Einstein — author, basis einstein1907
- [⚠] Person: Loránd Eötvös — independent, basis unverified
- [⚠] Person: Galileo — independent, basis unverified
- [⚠] Claim c1 [definition]: a uniform acceleration and a uniform gravitational field are locally indistinguishable for any experiment confined to a small laboratory — basis unverified
- [⚠] Claim c2 [theorem]: mass cancels out of free fall, which is why gravity can be rewritten as geometry — basis unverified
- [⚠] Claim c3 [theorem]: around any event there are coordinates in which the connection coefficients vanish, but no change of coordinates can also remove the curvature — basis unverified
- [⚠] Claim c4 [proof-sketch]: the principle predicts a redshift of the frequency by g h over c squared for a photon climbing a height h — basis unverified
- [⚠] Claim c5 [empirical]: the Pound–Rebka experiment measured the predicted fractional shift of 2.46 times ten to the minus 15 over a 22.5 metre tower — basis unverified
- [⚠] Claim c6 [model]: the principle alone gives half the deflection of light that the full theory gives, because spatial curvature contributes as much as the time effect — basis unverified
- Gap: the historical discussion of Galileo and Eötvös needs primary and secondary sources before it can be trusted
- Gap: the statement distinguishes the weak and strong forms only briefly and needs a review for the precise formulations
- Gap: the light-deflection calculation is a heuristic order-of-magnitude argument and should be replaced or backed by a derivation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 221 Hubble–Lemaître law  (score 13)

- [ ] Date: 1927 — status attested, basis lemaitre1927
- [  ] Secondary date: Edwin Hubble (1929) — basis hubble1929
- [ ] Person: Georges Lemaître — author, basis lemaitre1927
- [ ] Person: Edwin Hubble — independent, basis hubble1929
- [⚠] Person: Milton Humason — independent, basis unverified
- [⚠] Person: Vesto Slipher — independent, basis unverified
- [⚠] Claim c1 [definition]: a galaxy's recession speed is the present expansion rate times its proper distance — basis unverified
- [⚠] Claim c2 [theorem]: homogeneity and isotropy force the velocity field to be linear, because the law must hold with the same coefficient from every origin — basis unverified
- [⚠] Claim c3 [model]: the relation holds to a few per cent between ten megaparsecs and a redshift of about a tenth — basis unverified
- [⚠] Claim c4 [empirical]: distance-ladder measurements give about 73 kilometres per second per megaparsec while the microwave background gives about 67.4 — basis unverified
- [⚠] Claim c5 [definition]: redshift is the stretch of wavelength by the same factor as the space crossed, so one plus z is the ratio of the scale factor now to its value at emission — basis unverified
- [⚠] Claim c6 [empirical]: Hubble's 1929 coefficient was about 500 kilometres per second per megaparsec, roughly seven times the modern value because the distance calibration was wrong — basis unverified
- Gap: Lemaître’s 1927 estimate and the content of the 1931 English translation need primary-source checking before the discovery section is final
- Gap: the present disagreement between distance-ladder and microwave-background values of the expansion rate is quoted from memory and needs a current literature check
- Gap: the claim that the linear law is accurate to a few per cent between ten megaparsecs and a redshift of a tenth should be checked against a standard review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 222 Cosmological constant  (score 13)

- [ ] Date: 1917 — status attested, basis einstein1917
- [ ] Person: Albert Einstein — author, basis einstein1917
- [⚠] Person: Friedmann — independent, basis unverified
- [⚠] Person: Georges Lemaître — independent, basis unverified
- [⚠] Person: Lovelock — author, basis unverified
- [⚠] Claim c1 [definition]: the constant enters the field equations as a term proportional to the metric and acts as a fluid with density Lambda c squared over eight pi G and negative pressure — basis unverified
- [⚠] Claim c2 [theorem]: the equation-of-state parameter of the constant is exactly minus one — basis unverified
- [⚠] Claim c3 [theorem]: Lovelock's theorem leaves exactly one spare constant built from the metric and at most two derivatives — basis unverified
- [⚠] Claim c4 [empirical]: supernova surveys in 1998 found the expansion accelerating rather than slowing, and the constant was reinstated as the simplest account of the data — basis unverified
- [⚠] Claim c5 [empirical]: summing zero-point energies to the Planck scale gives a vacuum energy about a hundred and twenty orders of magnitude larger than the measured value — basis unverified
- Gap: the remark usually translated as Einstein’s “biggest blunder” is second-hand and needs a primary source before it is quoted
- Gap: the 1998 supernova results are cited from memory and await a check against the recorded works
- Gap: the numerical value of the constant is computed here from an assumed expansion rate and density fraction, not taken from a data release
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 224 Hawking temperature  (score 13)

- [ ] Date: 1974–1975 — status attributed, basis hawking1974
- [ ] Person: Stephen Hawking — author, basis hawking1974
- [⚠] Person: Jacob Bekenstein — independent, basis unverified
- [⚠] Person: Gibbons — independent, basis unverified
- [⚠] Person: Unruh — independent, basis unverified
- [⚠] Claim c1 [theorem]: the Hawking temperature of a Schwarzschild hole is h bar c cubed divided by eight pi G M k B — basis unverified
- [⚠] Claim c2 [theorem]: the general form for a stationary hole is h bar times the surface gravity divided by two pi c k B — basis unverified
- [⚠] Claim c3 [proof-sketch]: regularity of the Euclidean metric near the horizon fixes the imaginary-time period to eight pi G M over c cubed — basis unverified
- [⚠] Claim c4 [theorem]: the heat capacity is negative, so a hole that radiates a little gets hotter and radiates faster — basis unverified
- [⚠] Claim c5 [empirical]: no Hawking radiation has been observed, and every astrophysical black hole is far colder than the microwave background — basis unverified
- Gap: Hawking’s 1974 and 1975 papers and the Euclidean argument of Gibbons and Hawking are cited from memory and have not been checked against the recorded works
- Gap: no observation of Hawking radiation exists; the entry must not be read as reporting a measured effect
- Gap: the numerical lifetime uses the blackbody approximation and omits greybody factors, which change it by factors of order unity
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 238 Yang–Mills theory  (score 13)

- [ ] Date: 1954–1974 — status attributed, basis yang1954
- [ ] Person: Chen-Ning Yang — author, basis yang1954
- [ ] Person: Robert Mills — author, basis yang1954
- [⚠] Person: Wolfgang Pauli — critic, basis unverified
- [ ] Person: 't Hooft — author, basis thooft1971
- [⚠] Person: Kenneth Wilson — author, basis unverified
- [⚠] Claim c1 [definition]: the field strength is built from the gauge potential as F equals d A plus A wedge A, a Lie-algebra-valued two-form — basis unverified
- [⚠] Claim c2 [theorem]: no expression linear in the potential and its first derivative transforms covariantly for a nonabelian group, so the quadratic term is the smallest addition that works — basis unverified
- [⚠] Claim c3 [theorem]: the field carries the charge it couples to, so gluons scatter off gluons and the classical equations are nonlinear before any quantum correction — basis unverified
- [⚠] Claim c4 [empirical]: the strong coupling measured at the Z mass is 0.1179 — basis unverified
- [⚠] Claim c5 [model]: the coupling falls as the scale rises, and a one-loop estimate gives about 0.090 at one thousand GeV — basis unverified
- [⚠] Claim c6 [conjecture]: the energy spectrum of a four-dimensional Yang-Mills theory has a gap above the vacuum, and neither the construction nor the gap has been established — basis unverified
- Gap: the claim that Pauli reached a similar construction in unpublished work rests on second-hand accounts and needs a primary source
- Gap: the covariance check in the demonstration is a numerical test on a two-dimensional slice, not a general proof
- Gap: the one-loop running quoted here omits quark-threshold and two-loop corrections
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 254 Black–Scholes equation  (score 13)

- [ ] Date: 1973 — status attested, basis black1973
- [⚠] Secondary date: Louis Bachelier (1900) — basis unverified
- [ ] Person: Fischer Black — author, basis black1973
- [ ] Person: Myron Scholes — author, basis black1973
- [ ] Person: Robert Merton — independent, basis merton1973
- [⚠] Person: Louis Bachelier — independent, basis unverified
- [⚠] Person: Kiyosi Itô — author, basis unverified
- [⚠] Claim c1 [model]: the value of the option satisfies a linear second-order partial differential equation, parabolic like the heat equation, with no term for the expected return — basis unverified
- [⚠] Claim c2 [theorem]: holding the option and selling a quantity of stock equal to its delta removes the exposure to the stock's direction — basis unverified
- [⚠] Claim c3 [theorem]: the price is the discounted expected payoff under a measure in which the stock drifts at the risk-free rate rather than at its real expected return — basis unverified
- [⚠] Claim c4 [theorem]: the European call is worth the stock price times the normal distribution function of d one minus the strike discounted at the risk-free rate times the same function of d two — basis unverified
- [⚠] Claim c5 [empirical]: after the crash of 1987 implied volatility stopped being constant across strikes, so the smile prices the fat tails and jumps the model excludes — basis unverified
- Gap: the derivation is given for a European call with no dividends; American exercise, dividend yields and stochastic volatility are not treated
- Gap: the historical dates and journals in the discovery section are standard but unchecked against research/references.bib
- Gap: the numerical example was computed from the closed form and needs independent checking in math review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 004 Euclidean algorithm  (score 12)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [⚠] Person: Bézout — author, basis unverified
- [ ] Person: Lamé — author, basis lame1844
- [⚠] Claim c1 [theorem]: the greatest common divisor of two integers equals the greatest common divisor of the second and the remainder of the first divided by the second — basis unverified
- [⚠] Claim c2 [theorem]: each step transports the problem without altering it, because the two pairs have exactly the same common divisors — basis unverified
- [⚠] Claim c3 [theorem]: termination follows because each remainder is a smaller non-negative integer, and a descending sequence of non-negative integers cannot be infinite — basis unverified
- [⚠] Claim c4 [theorem]: the last nonzero remainder is the greatest common divisor, and running the divisions backwards gives it as a combination of the two integers — basis unverified
- [⚠] Claim c5 [theorem]: if the greatest common divisor is one, the coefficients give the inverse of the first number modulo the second — basis unverified
- [⚠] Claim c6 [theorem]: the quotients along the way are the partial quotients of the continued fraction, so one run of divisions yields the best rational approximations — basis unverified
- Gap: the attribution of the linear combination to Bézout and the date of Lamé’s bound await a check against the sources the entry names before the discovery section can be treated as final
- Gap: the claim that Book X uses a division form of the procedure needs checking against a specific edition of the Elements
- Gap: the continued-fraction consequence is stated without a worked convergent and needs a reviewer to confirm the indexing
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 005 Fundamental theorem of arithmetic  (score 12)

- [ ] Date: 1801 — status attested, basis gauss1801
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Person: Gauss — author, basis gauss1801
- [⚠] Person: Kummer — author, basis unverified
- [⚠] Person: Dedekind — author, basis unverified
- [⚠] Claim c1 [theorem]: every integer greater than one is a product of powers of distinct primes, and the primes and exponents are determined by the number — basis unverified
- [⚠] Claim c2 [theorem]: uniqueness follows from the lemma that a prime dividing a product divides one of the factors — basis unverified
- [⚠] Claim c3 [theorem]: six has two decompositions into irreducibles in the numbers a plus b root minus five, so factorisation there is not unique — basis unverified
- [⚠] Claim c4 [theorem]: the greatest common divisor is the coordinate-wise minimum of the exponents and the least common multiple the maximum — basis unverified
- [⚠] Claim c5 [theorem]: RSA depends on a modulus with exactly two prime factors, and its security rests on the asymmetry between multiplying them and recovering them — basis unverified
- Gap: the attribution of the explicit uniqueness statement to Gauss needs its recorded source checked and a check against the Disquisitiones themselves
- Gap: the Kummer and Dedekind passage is a summary and needs primary or authoritative secondary sources before the discovery section is final
- Gap: the irreducibility argument for the ring of numbers a plus b root minus five needs independent review of the unit convention
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 052 Fundamental theorem of calculus  (score 12)

- [ ] Date: 1670 — status attested, basis barrow1670
- [  ] Secondary date: Newton (1669) — basis newton1711
- [ ] Person: Barrow — author, basis barrow1670
- [ ] Person: Newton — independent, basis newton1711
- [⚠] Person: Leibniz — independent, basis unverified
- [⚠] Person: Cauchy — author, basis unverified
- [⚠] Claim c1 [theorem]: the integral of a derivative over an interval equals the net change in the function between the endpoints — basis unverified
- [⚠] Claim c2 [theorem]: differentiating the accumulation function returns the integrand wherever the integrand is continuous — basis unverified
- [⚠] Claim c3 [proof-sketch]: the proof is telescoping, because the increments sum to the difference of the endpoint values — basis unverified
- [⚠] Claim c4 [empirical]: Riemann sums for three x squared on the interval from zero to two approach eight, the value the antiderivative gives — basis unverified
- [⚠] Claim c5 [theorem]: a density is the derivative of its distribution function — basis unverified
- Gap: the dates for Barrow’s Lectiones geometricae, Newton’s De Analysi and Leibniz’s integral sign await a check against the recorded works
- Gap: the claim that the theorem was used as a technique before it was stated as a theorem needs a history-of-mathematics source
- Gap: the Volterra example is named without a citation and needs checking before the significance section can be treated as final
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 054 Taylor’s theorem  (score 12)

- [ ] Date: 1715 — status attested, basis taylor1715
- [ ] Person: Taylor — author, basis taylor1715
- [ ] Person: Maclaurin — populariser, basis maclaurin1742
- [⚠] Person: Lagrange — author, basis unverified
- [⚠] Person: Cauchy — author, basis unverified
- [⚠] Claim c1 [theorem]: the derivatives at one point determine the function near it, and the remainder measures what the polynomial loses — basis unverified
- [⚠] Claim c2 [theorem]: among polynomials of degree at most N exactly one has the same derivatives as the function at the centre — basis unverified
- [⚠] Claim c3 [theorem]: smoothness does not guarantee that the remainder tends to zero — basis unverified
- [⚠] Claim c4 [empirical]: the cubic expansion of the exponential at one gives two point six six six seven against two point seven one eight two eight — basis unverified
- [⚠] Claim c5 [theorem]: a Taylor series can diverge outside its radius of convergence, and no rearrangement repairs it — basis unverified
- Gap: the dates and publication details for Taylor, Maclaurin, Lagrange and Cauchy await a check against the recorded works
- Gap: the claim that the series named after Maclaurin was known to earlier writers needs a history-of-mathematics source
- Gap: the demonstration uses two analytic functions, so the non-analytic example in the insight is asserted rather than computed
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 062 Gamma function  (score 12)

- [ ] Date: 1729 — status attributed, basis euler1729
- [ ] Person: Euler — author, basis euler1729
- [⚠] Person: Legendre — author, basis unverified
- [ ] Person: Gauss — independent, basis gauss1812
- [⚠] Person: Weierstrass — author, basis unverified
- [⚠] Claim c1 [definition]: gamma of z is the integral from zero to infinity of t to the z minus one times e to the minus t — basis unverified
- [⚠] Claim c2 [theorem]: gamma of z plus one equals z times gamma of z — basis unverified
- [⚠] Claim c3 [theorem]: gamma of n equals n minus one factorial at every positive integer — basis unverified
- [⚠] Claim c4 [theorem]: gamma of one half equals the square root of pi — basis unverified
- [⚠] Claim c5 [theorem]: the gamma function is the unique log-convex function that extends the factorial — basis unverified
- Gap: the dates of Euler’s letters to Goldbach and the attribution of the letter gamma to Legendre need primary sources before this history can be published
- Gap: the uniqueness claim rests on the Bohr–Mollerup theorem, whose original statement and date are not yet checked
- Gap: the last step of the half-integer evaluation cites the Gaussian integral without deriving it
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 064 Basel problem  (score 12)

- [ ] Date: 1735 — status attributed, basis euler1740
  - Note: 1735 is the date of the solution; the basis is the 1740 publication
- [ ] Person: Euler — author, basis euler1740
- [⚠] Person: Mengoli — author, basis unverified
- [ ] Person: Jakob Bernoulli — author, basis bernoulli1713
- [⚠] Claim c1 [theorem]: the sum of the reciprocals of the squares equals pi squared over six — basis unverified
- [⚠] Claim c2 [theorem]: the same sum equals a product taken over the primes — basis unverified
- [⚠] Claim c3 [proof-sketch]: comparing the coefficient of x squared in the sine product with the Taylor series gives the value — basis unverified
- [⚠] Claim c4 [theorem]: the next coefficient gives the sum of the fourth powers as pi to the fourth over ninety — basis unverified
- [⚠] Claim c5 [empirical]: ten thousand terms give only four correct decimal places, the error after N terms being about one over N — basis unverified
- [⚠] Claim c6 [theorem]: the probability that two integers chosen at random are coprime is six over pi squared — basis unverified
- Gap: the dates and publication details for Mengoli, the Bernoulli treatise and Euler’s 1735 announcement need primary sources
- Gap: the sine product is used without justifying the passage from a finite to an infinite product, which is the step Euler himself did not supply
- Gap: the coprime-density claim is stated in the sense of natural density and needs that qualification to be reviewed
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 079 Analytic continuation  (score 12)

- [ ] Date: 1860s — status attributed, basis bottazzini2013
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [⚠] Person: Karl Weierstrass — author, basis unverified
- [⚠] Claim c1 [theorem]: if two holomorphic functions agree on a set with an accumulation point inside the domain, they agree everywhere on it — basis unverified
- [⚠] Claim c2 [theorem]: a power series can be re-expanded at a nearby point, and repeating this along a path carries the function past the original disk — basis unverified
- [⚠] Claim c3 [theorem]: continuing the logarithm once around the origin returns its value plus two pi i — basis unverified
- [⚠] Claim c4 [theorem]: the series of z to the power two to the n has the unit circle as a natural boundary — basis unverified
- [⚠] Claim c5 [theorem]: the value minus one twelfth belongs to the continued zeta function, not to the divergent sum — basis unverified
- Gap: the dating of Weierstrass’s lecture course and the publication history of his notes need primary sources
- Gap: the natural-boundary argument in the demonstration is a sketch and needs independent review
- Gap: the claim about analyticity in the S-matrix programme is a heuristic, not a theorem, and needs a source before it is stated more strongly
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 091 Riemann zeta functional equation  (score 12)

- [ ] Date: 1859 — status attested, basis riemann1859
- [⚠] Secondary date: Leonhard Euler (1740) — basis unverified
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [⚠] Person: Leonhard Euler — independent, basis unverified
- [⚠] Claim c1 [theorem]: the completed function xi of s is entire and satisfies xi of s equals xi of one minus s for every complex s — basis unverified
- [⚠] Claim c2 [theorem]: the continuation makes zeta a single function on the whole plane, so a value at a negative integer is defined — basis unverified
- [⚠] Claim c3 [theorem]: the gamma factor forces the trivial zeros at the negative even integers — basis unverified
- [⚠] Claim c4 [theorem]: the zeros pair, so a zero at rho implies a zero at one minus rho and a zero at the conjugate — basis unverified
- [⚠] Claim c5 [proof-sketch]: the proof runs through Poisson summation applied to a theta function, whose symmetry under t to one over t becomes the reflection of zeta — basis unverified
- Gap: the attribution of an earlier form of the relation to Euler rests on secondary sources not yet recorded in research/references.bib
- Gap: the derivation from the theta function is a sketch and needs independent mathematical review
- Gap: the numerical value of the first zero and the computed size of zeta there should be re-derived independently of the script used here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 094 Fermat’s Last Theorem  (score 12)

- [ ] Date: 1637–1995 — status attributed, basis fermat1637
- [ ] Person: Pierre de Fermat — author, basis fermat1637
- [⚠] Person: Gerhard Frey — author, basis unverified
- [⚠] Person: Kenneth Ribet — author, basis unverified
- [ ] Person: Andrew Wiles — author, basis wiles1995
- [⚠] Person: Richard Taylor — author, basis unverified
- [⚠] Claim c1 [theorem]: for every integer n greater than two there are no positive integers x, y and z with x to the n plus y to the n equal to z to the n — basis unverified
- [⚠] Claim c2 [theorem]: it is enough to prove the case of the fourth power and the case of an odd prime exponent, because every exponent above two is divisible by four or by an odd prime — basis unverified
- [⚠] Claim c3 [proof-sketch]: Fermat settled the case of the fourth power by descent — basis unverified
- [⚠] Claim c4 [proof-sketch]: a solution would build the Frey curve, whose modularity would force a contradiction, so the theorem follows from modularity for semistable curves — basis unverified
- [⚠] Claim c5 [theorem]: Faltings proved in 1983 that the number of primitive solutions is finite, which bounds the count but does not make it zero — basis unverified
- Gap: the descent for n = 4 is a proof sketch; its coprimality and parity steps need independent checking
- Gap: the sequence of nineteenth-century cases and the 1993–95 publication history need primary sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 104 Gram–Schmidt process  (score 12)

- [ ] Date: 1883 — status attributed, basis gram1883
- [  ] Secondary date: Erhard Schmidt (1907) — basis schmidt1907
- [ ] Person: Jørgen Pedersen Gram — author, basis gram1883
- [ ] Person: Erhard Schmidt — independent, basis schmidt1907
- [⚠] Person: Pierre-Simon Laplace — author, basis unverified
- [⚠] Person: Augustin-Louis Cauchy — author, basis unverified
- [⚠] Claim c1 [theorem]: given linearly independent vectors, orthonormal vectors exist whose first k span the same subspace as the first k inputs — basis unverified
- [⚠] Claim c2 [proof-sketch]: subtracting the components along the earlier vectors leaves a remainder orthogonal to all of them, because the inner products collapse — basis unverified
- [⚠] Claim c3 [theorem]: independence guarantees the remainder is never zero, and a dependent list fails at the step where it becomes dependent — basis unverified
- [⚠] Claim c4 [theorem]: the change of basis at each stage is triangular, which is what makes the factor R possible — basis unverified
- [⚠] Claim c5 [empirical]: in floating point the modified ordering loses orthogonality far more slowly than the classical one — basis unverified
- [⚠] Claim c6 [theorem]: orthogonalising the powers of x produces the Legendre polynomials, and other weights give the Chebyshev, Laguerre and Hermite families — basis unverified
- Gap: the attributions to Gram in 1883 and Schmidt in 1907, and the earlier appearances in Laplace and Cauchy, need primary-source checking
- Gap: the numerical stability remark about classical and modified Gram–Schmidt needs its recorded source checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 125 Abel–Ruffini theorem  (score 12)

- [ ] Date: 1799–1824 — status attributed, basis ruffini1799
- [ ] Person: Paolo Ruffini — author, basis ruffini1799
- [ ] Person: Niels Henrik Abel — author, basis abel1824
- [⚠] Person: Évariste Galois — author, basis unverified
- [⚠] Person: Hermite — independent, basis unverified
- [⚠] Claim c1 [theorem]: No expression built from the coefficients by arithmetic and the extraction of n-th roots returns all the roots of every polynomial of degree five or more — basis unverified
- [⚠] Claim c2 [theorem]: Adjoining an n-th root is an abelian step, so a radical formula would give a chain of subgroups with abelian quotients — basis unverified
- [⚠] Claim c3 [theorem]: The symmetric group on five letters is not solvable, because its derived series stops at the alternating group and never reaches the identity — basis unverified
- [⚠] Claim c4 [theorem]: The general quintic has the symmetric group on five letters as its Galois group — basis unverified
- [⚠] Claim c5 [theorem]: The theorem concerns the general equation rather than every equation, since x to the fifth minus two is solvable by radicals — basis unverified
- Gap: the extent of the gap in Ruffini’s 1799 argument, and its priority relation to Abel’s 1824 memoir, need checking against the originals
- Gap: the claim that the general quintic has Galois group S5 is asserted as standard; a reviewer should confirm the fixed-field argument sketched in the demonstration
- Gap: Hermite’s 1858 elliptic-function solution is named without a recorded source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 139 Cohomology  (score 12)

- [ ] Date: 1930s — status attributed, basis cech1932
- [ ] Person: Eduard Čech — independent, basis cech1932
- [ ] Person: Georges de Rham — independent, basis derham1931
- [⚠] Person: James Waddell Alexander — independent, basis unverified
- [⚠] Person: Andrey Kolmogorov — independent, basis unverified
- [⚠] Person: Hassler Whitney — independent, basis unverified
- [⚠] Claim c1 [theorem]: the cohomology groups of a space are determined by its homology groups — basis unverified
- [⚠] Claim c2 [definition]: the cup product combines a class of degree p with one of degree q into a class of degree p plus q — basis unverified
- [⚠] Claim c3 [theorem]: the complex projective plane and the wedge of a two-sphere with a four-sphere have the same cohomology groups but different rings — basis unverified
- [⚠] Claim c4 [definition]: a cohomology class is a way of measuring chains that gives the same answer on chains differing by a boundary — basis unverified
- [⚠] Claim c5 [theorem]: the cup product has a geometric reading as intersection of cycles — basis unverified
- Gap: the attributions for the cup product to Alexander and to Kolmogorov, and the dates of Čech and de Rham, await a check against the recorded works
- Gap: the claim that the cohomology ring of the projective plane over two elements is a truncated polynomial ring is stated from the standard computation and needs a citation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 141 Generalised Stokes theorem  (score 12)

- [ ] Date: 1854 — status attributed, basis boyer2011
  - Note: the basis is a secondary history; the primary source is not yet in the bibliography
- [  ] Secondary date: Élie Cartan (1890) — basis cartan1899
- [⚠] Person: George Gabriel Stokes — author, basis unverified
- [⚠] Person: William Thomson — independent, basis unverified
- [ ] Person: Élie Cartan — author, basis cartan1899
- [⚠] Claim c1 [theorem]: the integral of a form over a boundary equals the integral of its exterior derivative over the region — basis unverified
- [⚠] Claim c2 [theorem]: the fundamental theorem of calculus, Green's theorem, the divergence theorem and the classical Stokes theorem are the same statement with nouns substituted — basis unverified
- [⚠] Claim c3 [proof-sketch]: the identity holds on a box because the exterior derivative was defined to make it true there, and gluing cancels shared faces — basis unverified
- [⚠] Claim c4 [theorem]: applying the theorem twice gives zero, so the square of the exterior derivative vanishes and a boundary has no boundary — basis unverified
- [⚠] Claim c5 [theorem]: a closed form whose integral over some cycle is nonzero cannot be exact, so integration detects holes — basis unverified
- Gap: the transmission of the classical theorem through Thomson, Stokes and the 1854 examination needs nineteenth-century journal records before the account is final
- Gap: the attribution of the general form to Cartan compresses several partial statements and needs a history review
- Gap: the partition-of-unity step in the proof sketch is asserted rather than carried out
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 145 Kolmogorov probability axioms  (score 12)

- [ ] Date: 1933 — status attested, basis kolmogorov1933
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1933
- [⚠] Person: Joseph Bertrand — critic, basis unverified
- [⚠] Person: Richard von Mises — independent, basis unverified
- [⚠] Claim c1 [definition]: a probability is a function from events to real numbers that gives the whole sample space probability one and no event negative probability — basis unverified
- [⚠] Claim c2 [definition]: for pairwise disjoint events the probability of the union is the sum of the probabilities, and this countable additivity is not implied by the other two conditions — basis unverified
- [⚠] Claim c3 [theorem]: the empty event has probability zero, a complement has probability one minus the event, and the union rule subtracts the probability of the intersection — basis unverified
- [⚠] Claim c4 [theorem]: no uniform distribution exists on a countably infinite set, although a finitely additive measure can be built with the axiom of choice — basis unverified
- [⚠] Claim c5 [theorem]: countable additivity makes probability continuous under limits, which is what the law of large numbers and the central limit theorem need — basis unverified
- Gap: the relation between Kolmogorov’s 1933 monograph and earlier axiomatisations, including von Mises’s frequency theory, needs primary-source checking
- Gap: the Vitali argument that some subsets of the unit interval cannot be events is cited without its construction
- Gap: the claim that a finitely additive uniform measure on the integers needs a choice principle should be checked by a set theorist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 153 Central limit theorem  (score 12)

- [ ] Date: 1733 — status attested, basis demoivre1733
- [  ] Secondary date: Aleksandr Lyapunov (1901) — basis lyapunov1901
- [ ] Person: Abraham de Moivre — author, basis demoivre1733
- [⚠] Person: Pierre-Simon Laplace — independent, basis unverified
- [ ] Person: Aleksandr Lyapunov — independent, basis lyapunov1901
- [⚠] Person: Jarl Lindeberg — independent, basis unverified
- [⚠] Person: George Pólya — populariser, basis unverified
- [⚠] Claim c1 [theorem]: a sum of independent identically distributed observations, centred and divided by its standard deviation, converges in distribution to the standard normal — basis unverified
- [⚠] Claim c2 [proof-sketch]: the characteristic function of a sum multiplies, and after standardising only the second-order term survives in the limit — basis unverified
- [⚠] Claim c3 [empirical]: with a hundred tosses the exact probability of fifty heads is zero point zero seven nine five eight nine, and the local normal approximation gives zero point zero seven nine seven eight eight — basis unverified
- [⚠] Claim c4 [empirical]: the skewness of the standardised sum falls like one over the square root of the number of terms, and a simulation of four thousand batches matched the predicted value — basis unverified
- [⚠] Claim c5 [theorem]: the finite variance cannot be relaxed while keeping the square root scaling, since heavier tails obey other limit laws and the Cauchy law has no such limit — basis unverified
- Gap: the characteristic-function argument is a sketch and needs a probabilist’s review before the entry advances
- Gap: the de Moivre, Laplace, Lyapunov, Lindeberg, Pólya and Berry–Esseen attributions rest on secondary accounts that have not yet been checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 159 Chernoff bounds  (score 12)

- [ ] Date: 1952 — status attested, basis chernoff1952
- [ ] Person: Herman Chernoff — author, basis chernoff1952
- [⚠] Person: Harald Cramér — independent, basis unverified
- [ ] Person: Wassily Hoeffding — independent, basis hoeffding1963
- [⚠] Claim c1 [theorem]: the probability that a sum reaches a threshold above its mean is at most the exponential of minus the best exponent that the moment generating function allows — basis unverified
- [⚠] Claim c2 [theorem]: the argument applies Markov's inequality to the exponential of the sum, which is positive and turns addition into multiplication — basis unverified
- [⚠] Claim c3 [theorem]: for a sum of Bernoulli variables the exponent is the relative entropy between the observed fraction and the success probability, multiplied by the number of terms — basis unverified
- [⚠] Claim c4 [theorem]: the moment generating function must be finite around zero, and the bound fails for distributions whose tails make every exponential moment infinite — basis unverified
- [⚠] Claim c5 [empirical]: at a thousand tosses and six hundred heads the bound is one point eight times ten to the minus nine, while the exact tail is about thirteen times smaller — basis unverified
- [⚠] Claim c6 [theorem]: the exponent rather than the constant fixes how fast the sample size must grow, which is why the scaling is forced by the exponential form — basis unverified
- Gap: the attribution to Chernoff in 1952, and the earlier appearance of the same argument in Lundberg and Cramér, rest on secondary accounts and await a check against the recorded works
- Gap: the identity between the optimised exponent and n times the relative entropy is verified numerically here and needs independent mathematical review
- Gap: Hoeffding’s bounded-variable corollary is quoted without a source and its constant needs checking
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 160 Fisher information and Cramér–Rao bound  (score 12)

- [ ] Date: 1922 — status attested, basis fisher1922
- [  ] Secondary date: C. R. Rao (1945) — basis rao1945
- [⚠] Secondary date: Harald Cramér (1946) — basis unverified
- [ ] Person: Ronald Fisher — author, basis fisher1922
- [ ] Person: C. R. Rao — independent, basis rao1945
- [⚠] Person: Harald Cramér — independent, basis unverified
- [⚠] Claim c1 [definition]: the Fisher information is the variance of the score, the derivative of the log-likelihood with respect to the parameter — basis unverified
- [⚠] Claim c2 [theorem]: the variance of any unbiased estimator is at least one divided by the Fisher information that the data carry about the parameter — basis unverified
- [⚠] Claim c3 [proof-sketch]: the bound is Cauchy-Schwarz applied to the score and the estimator, whose covariance with the score is one when the estimator is unbiased — basis unverified
- [⚠] Claim c4 [theorem]: the bound fails where its hypotheses fail, as the uniform law on zero to theta shows when the support depends on the parameter — basis unverified
- [⚠] Claim c5 [theorem]: for regular models the maximum likelihood estimator is asymptotically normal with variance one over the information, so the floor is attained in the limit — basis unverified
- Gap: the priority claims for Fisher in 1922, Rao in 1945 and Cramér in 1946 await a check against the recorded works before the discovery section can be treated as settled
- Gap: the regularity conditions are stated informally and need a precise formulation, including the version of the differentiation condition assumed, before mathematical review
- Gap: the uniform-distribution counterexample needs checking against the standard treatment of non-regular models
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 185 Navier–Stokes equations  (score 12)

- [ ] Date: 1757–1845 — status attributed, basis navier1822
  - Note: the span runs from the inviscid form (Euler, 1757) to the modern form (Stokes, 1845); the basis is the Navier memoir of 1822
- [⚠] Secondary date: Leonhard Euler (1757) — basis unverified
- [  ] Secondary date: George Gabriel Stokes (1845) — basis stokes1845
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Claude-Louis Navier — author, basis navier1822
- [ ] Person: George Gabriel Stokes — independent, basis stokes1845
- [⚠] Claim c1 [model]: for an incompressible Newtonian fluid the density times the acceleration of a parcel equals the pressure gradient plus the viscous term plus the body force — basis unverified
- [⚠] Claim c2 [definition]: incompressibility requires the velocity field to be divergence-free, and the pressure adjusts itself to keep it so — basis unverified
- [⚠] Claim c3 [theorem]: dividing by density and rescaling leaves a single dimensionless parameter, the Reynolds number, so the behaviour of a given geometry depends on it alone — basis unverified
- [⚠] Claim c4 [model]: at large Reynolds number the nonlinear term transfers energy from large eddies to small ones until the gradients are sharp enough for viscosity to act — basis unverified
- [⚠] Claim c5 [conjecture]: whether a smooth solution in three dimensions exists for all time is an open problem, one of the Clay Mathematics Institute's Millennium Prize Problems — basis unverified
- [⚠] Claim c6 [theorem]: the steady flow between parallel plates driven by a pressure gradient has a parabolic profile and no nonlinear term — basis unverified
- Gap: the dates for Navier’s and Stokes’s derivations await a check against the recorded works before they are published
- Gap: the claim that smooth three-dimensional solutions are not known to exist should be checked against the current statement of the prize problem
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 186 Reaction–diffusion equations  (score 12)

- [ ] Date: 1952 — status attested, basis turing1952
- [ ] Person: Alan Turing — author, basis turing1952
- [ ] Person: Ronald Fisher — independent, basis fisher1937
- [⚠] Person: Andrey Kolmogorov — independent, basis unverified
- [⚠] Person: Ivan Petrovsky — independent, basis unverified
- [⚠] Person: Nikolai Piskunov — independent, basis unverified
- [⚠] Claim c1 [definition]: the rate of change of a concentration equals diffusion plus a local reaction term that depends on the concentration alone — basis unverified
- [⚠] Claim c2 [theorem]: a single species with a scalar diffusion coefficient cannot produce a pattern, because diffusion pushes the growth rate further negative at every wavenumber — basis unverified
- [⚠] Claim c3 [theorem]: two species diffusing at different rates can destabilise a uniform state when the inhibitor spreads much faster than the activator — basis unverified
- [⚠] Claim c4 [model]: the selected wavelength is set by the ratio of the diffusion coefficients and by the reaction rates, so changing that ratio changes the spacing in a calculable way — basis unverified
- [⚠] Claim c5 [theorem]: with two species the trace of the linearised matrix stays negative for every wavenumber, so any instability must come from the determinant changing sign — basis unverified
- Gap: the 1952 paper’s exact title, journal and the 1990 experimental report await a check against the recorded works
- Gap: the two-species demonstration is a linearised calculation and does not show that the nonlinear system settles into a pattern
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 200 Euler–Lagrange equation  (score 12)

- [ ] Date: 1744 — status attested, basis euler1744b
- [⚠] Secondary date: Joseph-Louis Lagrange (1750) — basis unverified
- [ ] Person: Leonhard Euler — author, basis euler1744b
- [⚠] Person: Joseph-Louis Lagrange — author, basis unverified
- [⚠] Claim c1 [theorem]: the total time derivative of the partial derivative of L with respect to velocity equals the partial derivative of L with respect to position — basis unverified
- [⚠] Claim c2 [theorem]: the equation is Newton's second law with the bookkeeping done in whatever coordinates fit the problem — basis unverified
- [⚠] Claim c3 [theorem]: constraint forces never appear when the coordinates already respect the constraint — basis unverified
- [⚠] Claim c4 [theorem]: the equation is second order, so mechanics needs two initial conditions per coordinate — basis unverified
- [⚠] Claim c5 [model]: applied to a Lagrangian density, the same condition produces the Klein-Gordon equation, Maxwell's equations and the equations of the Standard Model — basis unverified
- [⚠] Claim c6 [theorem]: the geodesic equation of general relativity is the Euler-Lagrange equation of a metric — basis unverified
- Gap: the division of credit between Euler’s 1744 treatise and Lagrange’s later work awaits a check against the recorded works and a reading of the originals
- Gap: the claim that the Mécanique analytique contains no diagrams should be checked against a printed copy
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 207 Bernoulli equation  (score 12)

- [ ] Date: 1738 — status attested, basis bernoulli1738
- [ ] Person: Daniel Bernoulli — author, basis bernoulli1738
- [⚠] Person: Leonhard Euler — author, basis unverified
- [⚠] Claim c1 [model]: pressure plus one half the density times the speed squared plus the density times g times height is constant along a streamline — basis unverified
- [⚠] Claim c2 [theorem]: the constant is the same across the whole flow only when the flow is irrotational — basis unverified
- [⚠] Claim c3 [proof-sketch]: the equation is the work-energy theorem for a fluid element, written per unit volume — basis unverified
- [⚠] Claim c4 [theorem]: where a pipe narrows the fluid speeds up and the pressure falls — basis unverified
- [⚠] Claim c5 [empirical]: the equation fails in a gas above roughly a third of the speed of sound, because density changes along the streamline — basis unverified
- [⚠] Claim c6 [model]: a wing is not explained by the equation alone, which relates speed to pressure while the speed field comes from the circulation the wing's shape and angle of attack generate — basis unverified
- Gap: the attribution of the streamline integral to Bernoulli rather than to Euler needs primary-source checking
- Gap: the claim that Bernoulli’s equation does not by itself explain aerodynamic lift is stated without a full aerodynamic argument
- Gap: the derivation assumes constant density, which fails for gases above roughly a third of the speed of sound
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 210 Spacetime interval  (score 12)

- [ ] Date: 1905–1908 — status attributed, basis minkowski1909
  - Note: the span runs from the observation of the invariance in 1905 to the geometric treatment of 1908; the basis is the 1909 publication of the lecture
- [⚠] Secondary date: Henri Poincaré (1905) — basis unverified
- [⚠] Person: Henri Poincaré — author, basis unverified
- [ ] Person: Hermann Minkowski — author, basis minkowski1909
- [⚠] Claim c1 [definition]: the interval is a quadratic form in the coordinate differences of two events, with the spatial squares subtracted from the time term — basis unverified
- [⚠] Claim c2 [theorem]: every inertial observer agrees on the interval, because the cross terms cancel and the Lorentz factor squared times one minus beta squared equals one — basis unverified
- [⚠] Claim c3 [theorem]: the sign of the squared interval classifies a separation as timelike, spacelike or null, and the classification survives every boost — basis unverified
- [⚠] Claim c4 [theorem]: the Lorentz transformations are exactly the linear maps that leave the interval alone — basis unverified
- [⚠] Claim c5 [definition]: a clock travelling between two timelike-separated events reads the interval divided by c — basis unverified
- Gap: the claim that Poincaré used x squared minus c squared t squared in 1905 needs a primary-source check
- Gap: the demonstration covers only boosts along one axis and should be checked for the general case
- Gap: the transition from the constant interval to a metric tensor is asserted rather than derived
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 218 Gravitational time dilation  (score 12)

- [ ] Date: 1907 — status attributed, basis einstein1907
- [ ] Person: Albert Einstein — author, basis einstein1907
- [⚠] Person: Pound — independent, basis unverified
- [⚠] Person: Rebka — independent, basis unverified
- [⚠] Claim c1 [definition]: for observers held at fixed position in a stationary field, the ratio of their proper times is the square root of the ratio of the time-time components of the metric — basis unverified
- [⚠] Claim c2 [theorem]: in the Schwarzschild geometry a clock at radius r records the square root of one minus the Schwarzschild radius over r times the coordinate time of a distant observer — basis unverified
- [⚠] Claim c3 [proof-sketch]: the local effect is a Doppler shift in an accelerating frame, and the equivalence principle carries it into a gravitational field — basis unverified
- [⚠] Claim c4 [empirical]: the Pound–Rebka experiment measured a fractional shift of 2.455 times ten to the minus 15 over a 22.5 metre tower, agreeing to about ten per cent — basis unverified
- [⚠] Claim c5 [empirical]: a navigation satellite gains 45.7 microseconds a day from its altitude and loses 7.2 from its speed, for a net 38.5 — basis unverified
- Gap: the satellite-navigation figures use a circular orbit and neglect eccentricity and Earth’s rotation
- Gap: the 1907 and 1911 attributions to Einstein need primary sources
- Gap: the quoted laboratory and rocket measurements need their published uncertainties checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 220 Friedmann equations  (score 12)

- [ ] Date: 1922 — status attested, basis friedmann1922
- [  ] Secondary date: Georges Lemaître (1927) — basis lemaitre1927
- [ ] Person: Friedmann — author, basis friedmann1922
- [ ] Person: Georges Lemaître — independent, basis lemaitre1927
- [⚠] Person: Edwin Hubble — independent, basis unverified
- [⚠] Person: Albert Einstein — author, basis unverified
- [⚠] Claim c1 [definition]: the square of the expansion rate equals eight pi G over three times the density, minus the curvature term, plus the vacuum term — basis unverified
- [⚠] Claim c2 [model]: the equation is the time-time component of the field equations under homogeneity and isotropy — basis unverified
- [⚠] Claim c3 [theorem]: differentiating the first equation and using the conservation law recovers the acceleration equation identically — basis unverified
- [⚠] Claim c4 [model]: with the measured expansion rate and matter fraction, the age of the universe comes out at 13.8 billion years — basis unverified
- [⚠] Claim c5 [empirical]: the cosmic microwave background fixes the curvature term to a few thousandths, so the curvature radius exceeds the Hubble radius many times — basis unverified
- Gap: the age integral is evaluated numerically from the stated parameters, not from a closed-form solution
- Gap: the 1922 and 1927 attributions and the history of the cosmological constant need primary sources
- Gap: the curvature bound quoted from cosmic microwave background data needs a current survey reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
- [⚠] Claim c1 [theorem]: integer spin implies bosonic statistics and half-integer spin implies fermionic statistics — basis unverified
- [⚠] Claim c2 [theorem]: the theorem is a consistency condition: of the two quantisations only one gives a Hamiltonian bounded below and a causal theory, and the spin of the field selects which — basis unverified
- [⚠] Claim c3 [theorem]: exchanging two identical particles twice is the identity, so the eigenvalue of the exchange operator is plus one or minus one — basis unverified
- [⚠] Claim c4 [empirical]: the hydrogen molecule shows the sign in its spectrum: ortho-hydrogen allows only odd rotational quantum numbers and para-hydrogen only even ones, with statistical weights in the ratio three to one — basis unverified
- [⚠] Claim c5 [theorem]: in two spatial dimensions the exchange loop cannot always be contracted, so particles with fractional statistics, called anyons, are possible — basis unverified
- Gap: the link between a full rotation and particle exchange is presented as a heuristic, and the field-theoretic proof needs specialist review
- Gap: the two-dimensional anyon exception and the fractional quantum Hall realisation need an independent check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 235 Antimatter prediction  (score 12)

- [ ] Date: 1928–1933 — status attributed, basis dirac1928a
- [⚠] Secondary date: Patrick Blackett and Giuseppe Occhialini (1933) — basis unverified
- [ ] Person: Paul Dirac — author, basis dirac1931
- [ ] Person: Carl Anderson — independent, basis anderson1932
- [⚠] Person: Patrick Blackett — independent, basis unverified
- [⚠] Person: Giuseppe Occhialini — independent, basis unverified
- [⚠] Claim c1 [theorem]: the spectrum of the free Dirac Hamiltonian is symmetric about zero, with eigenvalues plus E twice and minus E twice — basis unverified
- [⚠] Claim c2 [model]: a hole in the filled negative-energy states behaves as a particle with the mass of the electron and the opposite charge — basis unverified
- [⚠] Claim c3 [theorem]: if a spinor solves the Dirac equation in a potential, its charge conjugate solves the equation with the potential reversed, so the antiparticle has the same mass and the opposite charge — basis unverified
- [⚠] Claim c4 [empirical]: the positron was found in 1932 as tracks that could only be produced by a positively charged particle with the electron mass — basis unverified
- [⚠] Claim c5 [theorem]: a photon of at least twice m c squared can create an electron-positron pair, and a single photon cannot annihilate a pair because energy and momentum cannot both be conserved — basis unverified
- Gap: the hole-theory history, including Dirac’s initial identification of the hole with the proton, needs primary-source checks
- Gap: the charge-conjugation identity is verified only in the standard representation of the gamma matrices
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 240 Standard Model Lagrangian  (score 12)

- [ ] Date: 1961–1995 — status attributed, basis glashow1961
- [ ] Person: Sheldon Glashow — author, basis glashow1961
- [ ] Person: Steven Weinberg — author, basis weinberg1967
- [⚠] Person: Abdus Salam — author, basis unverified
- [ ] Person: 't Hooft — author, basis thooft1971
- [⚠] Claim c1 [definition]: the Lagrangian density is a sum of gauge, fermion, Higgs, Yukawa and theta terms, and each term is fixed by the gauge group and by the requirement that no operator have dimension above four — basis unverified
- [⚠] Claim c2 [theorem]: insisting that the phase of a fermion field can be chosen independently at each point forces a gauge field and a covariant derivative — basis unverified
- [⚠] Claim c3 [theorem]: anomaly cancellation ties quarks to leptons, because a gauge theory with chiral fermions is inconsistent unless the triangle diagrams cancel — basis unverified
- [⚠] Claim c4 [model]: the theory is a renormalisable model with nineteen free parameters, from the electron mass to the strength of the strong coupling — basis unverified
- [⚠] Claim c5 [model]: the first two gauge couplings meet at about ten to the thirteen GeV, where both equal 0.0236, while the strong coupling there is 0.0272, fifteen per cent higher — basis unverified
- [⚠] Claim c6 [empirical]: the predictions have survived tests at the level of a part in a billion in the electron magnetic moment — basis unverified
- Gap: the parameter count of nineteen excludes neutrino masses, which the minimal renormalisable Lagrangian cannot accommodate
- Gap: the unification calculation is one-loop and scheme-dependent, with two-loop and threshold corrections omitted
- Gap: dates and attributions in the discovery section rest on secondary accounts
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 241 Ideal gas law  (score 12)

- [ ] Date: 1662–1834 — status attributed, basis boyle1662
- [⚠] Secondary date: Edme Mariotte (1670) — basis unverified
- [ ] Person: Robert Boyle — author, basis boyle1662
- [⚠] Person: Jacques Charles — author, basis unverified
- [⚠] Person: Joseph Gay-Lussac — author, basis unverified
- [⚠] Person: Amedeo Avogadro — author, basis unverified
- [ ] Person: Émile Clapeyron — author, basis clapeyron1834
- [⚠] Claim c1 [model]: pressure times volume equals the number of moles times the gas constant times absolute temperature — basis unverified
- [⚠] Claim c2 [theorem]: pressure times volume equals one third of the number of molecules times the molecular mass times the mean square speed, which equals two thirds of the internal energy — basis unverified
- [⚠] Claim c3 [theorem]: the internal energy of a monatomic gas is three halves of the number of moles times the gas constant times temperature — basis unverified
- [⚠] Claim c4 [empirical]: real gases depart from the law because their molecules occupy volume and attract one another, and van der Waals wrote both corrections into his equation in 1873 — basis unverified
- Gap: the dates and attribution for the empirical gas laws have not yet been checked and a primary-source check
- Gap: the kinetic derivation assumes a cubical box and neglects molecular collisions, and needs a reviewer’s note on that simplification
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 243 Second law of thermodynamics  (score 12)

- [ ] Date: 1824–1865 — status attributed, basis carnot1824
- [⚠] Secondary date: Lord Kelvin (1851) — basis unverified
- [ ] Person: Sadi Carnot — independent, basis carnot1824
- [ ] Person: Rudolf Clausius — author, basis clausius1865
- [⚠] Person: Lord Kelvin — independent, basis unverified
- [⚠] Person: Ludwig Boltzmann — author, basis unverified
- [⚠] Claim c1 [empirical]: for an isolated system the entropy of the final equilibrium state is never less than the entropy of the initial state — basis unverified
- [⚠] Claim c2 [definition]: entropy is defined by heat divided by temperature and also by the logarithm of the number of arrangements behind a macroscopic description — basis unverified
- [⚠] Claim c3 [theorem]: entropy increases because the system moves into a larger region of the space of microstates, not because anything pushes it — basis unverified
- [⚠] Claim c4 [theorem]: no engine working between two temperatures exceeds one minus the cold temperature divided by the hot temperature — basis unverified
- [⚠] Claim c5 [theorem]: the ratio of heats exchanged in a reversible cycle equals the ratio of temperatures, which calibrates a thermometer without reference to any substance — basis unverified
- Gap: the attribution of the entropy concept to Clausius and its relation to Carnot and Kelvin awaits a check against the recorded works and a primary-source check
- Gap: the entry gives the law as a proposition and needs a reviewer to confirm that the statistical caveat is stated strongly enough
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 003 Positional number systems  (score 11)

- [ ] Date: 2nd millennium BCE — status attributed, basis boyer2011
- [ ] Person: Brahmagupta — author, basis brahmagupta628
- [⚠] Person: al-Khwarizmi — author, basis unverified
- [⚠] Claim c1 [definition]: a numeral is a sum with one term per position, each a digit multiplied by the base raised to the power of that position — basis unverified
- [⚠] Claim c2 [theorem]: shifting every digit one place left multiplies the number by the base, and long multiplication elaborates that shift — basis unverified
- [⚠] Claim c3 [theorem]: restricting every digit to zero through the base minus one makes the sum a canonical name, because the remainder on division by the base is unique — basis unverified
- [⚠] Claim c4 [theorem]: a numeral with the largest digit in every place after the point equals one, which is why canonical form must exclude the repeating expansion — basis unverified
- [⚠] Claim c5 [theorem]: one tenth has no finite binary expansion, so in double precision nought point one is not exactly one tenth — basis unverified
- Gap: the Babylonian, Chinese and Mayan accounts of place value need primary-source records and dates before the discovery section can be treated as final
- Gap: the transmission route through al-Khwarizmi and the Latin translations awaits a check against the sources the entry names, not against summaries
- Gap: the floating-point example needs a check against a specific binary64 implementation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 029 Hall’s marriage theorem  (score 11)

- [ ] Date: 1935 — status attested, basis hall1935
- [ ] Person: Philip Hall — author, basis hall1935
- [⚠] Person: Frobenius — independent, basis unverified
- [⚠] Person: König — independent, basis unverified
- [⚠] Claim c1 [theorem]: a matching covering one side of a finite bipartite graph exists exactly when every set of vertices on that side has at least as many neighbours as members — basis unverified
- [⚠] Claim c2 [theorem]: the largest matching leaves unmatched exactly as many vertices as the largest shortfall of a set below its neighbourhood — basis unverified
- [⚠] Claim c3 [theorem]: an alternating path can exchange matched and unmatched edges and enlarge a matching — basis unverified
- [⚠] Claim c4 [theorem]: a regular bipartite graph always has a perfect matching — basis unverified
- Gap: the priority relations between Hall, Frobenius and König await a check against the recorded works before this account can be treated as settled
- Gap: the alternating-path argument is sketched rather than proved in full and needs review by a combinatorialist
- Gap: the claim about when the marriage nickname entered use is unsupported and needs a textual source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 033 Pythagorean theorem  (score 11)

- [ ] Date: 18th century BCE — status attributed, basis neugebauer1945
- [⚠] Person: Pythagoras — author, basis unverified
- [ ] Person: Euclid — author, basis euclid1908
- [⚠] Claim c1 [theorem]: the square on the hypotenuse equals the sum of the squares on the two legs — basis unverified
- [⚠] Claim c2 [theorem]: three lengths that satisfy the equation enclose a right angle — basis unverified
- [⚠] Claim c3 [theorem]: the altitude from the right angle divides the hypotenuse so that each leg squared equals the hypotenuse times its adjacent segment — basis unverified
- [⚠] Claim c4 [theorem]: the theorem fails on a sphere, where the squares on two sides of the three-right-angled triangle come to twice the square on the third — basis unverified
- [⚠] Claim c5 [theorem]: over Euclid's other axioms the theorem is equivalent to the parallel postulate — basis unverified
- [⚠] Claim c6 [analogy]: perpendicular displacements do not interfere, so the areas they sweep out add — basis unverified
- Gap: the attribution to Pythagoras and the dating of the Babylonian tablet need primary-source checking
- Gap: the equivalence of this theorem with the parallel postulate is asserted in outline and needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 038 Area of a circle  (score 11)

- [ ] Date: c. 250 BCE — status attributed, basis archimedes1897
- [⚠] Person: Euclid — author, basis unverified
- [ ] Person: Archimedes — author, basis archimedes1897
- [⚠] Person: Leonhard Euler — populariser, basis unverified
- [⚠] Person: Johann Heinrich Lambert — author, basis unverified
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [⚠] Claim c1 [theorem]: the area of a disk equals pi times the square of its radius — basis unverified
- [⚠] Claim c2 [theorem]: a disk's area equals that of a right triangle whose base is the circumference and whose height is the radius — basis unverified
- [⚠] Claim c3 [theorem]: the area grows at a rate equal to the circumference, so the two formulas are one fact differentiated — basis unverified
- [⚠] Claim c4 [theorem]: pi is irrational and transcendental, so the circle cannot be squared — basis unverified
- Gap: the dates for Lambert, Lindemann and the adoption of the symbol π need primary-source checking
- Gap: the polygon bounds and the difference quotient are computed here and need independent verification
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 040 Pythagorean trigonometric identity  (score 11)

- [ ] Date: 18th–19th centuries — status attributed, basis boyer2011
- [  ] Secondary date: Ptolemy (100) — basis ptolemy1984
- [ ] Person: Ptolemy — author, basis ptolemy1984
- [⚠] Claim c1 [theorem]: the square of the sine of an angle plus the square of its cosine equals one, for every angle — basis unverified
- [⚠] Claim c2 [theorem]: the point whose coordinates are the cosine and the sine lies on the unit circle, so only one of the two numbers is free — basis unverified
- [⚠] Claim c3 [theorem]: the identity is the statement that rotation preserves length — basis unverified
- [⚠] Claim c4 [theorem]: a geometry with a different signature gives the hyperbolic identity, cosh squared t minus sinh squared t equals one — basis unverified
- [⚠] Claim c5 [proof-sketch]: differentiating the sum of the squared sine and cosine gives zero everywhere and the value at zero is one, so the identity holds for all angles — basis unverified
- [⚠] Claim c6 [analogy]: the identity is a fingerprint of Euclidean geometry written in coordinates — basis unverified
- Gap: the claim that the identity appears in substance in Ptolemy's chord constructions needs a checked source
- Gap: the role of the identity in the history of function notation is asserted in outline and needs a reviewer with a history-of-mathematics background
- Gap: the hyperbolic comparison should be confirmed by a geometer before the entry leaves draft
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 042 Spherical law of cosines  (score 11)

- [ ] Date: 15th century — status attributed, basis vanbrummelen2009
- [ ] Person: Menelaus — author, basis menelaus1758
- [⚠] Claim c1 [theorem]: the cosine of one side equals the product of the cosines of the other two plus the product of their sines times the cosine of the included angle — basis unverified
- [⚠] Claim c2 [theorem]: when the included angle is right the last term vanishes and the relation becomes a spherical Pythagoras — basis unverified
- [⚠] Claim c3 [theorem]: for small sides the formula collapses to the planar law of cosines — basis unverified
- [⚠] Claim c4 [theorem]: the formula is the dot product of two unit vectors placed at the vertex opposite the third side — basis unverified
- [⚠] Claim c5 [theorem]: a spherical triangle can have three right angles, and its excess over two right angles equals its area on the unit sphere — basis unverified
- [⚠] Claim c6 [model]: great-circle distance is this formula applied to two latitudes and a difference of longitudes — basis unverified
- Gap: the attribution of the first statement of the spherical law of cosines is contested and needs primary sources
- Gap: the haversine rearrangement is described from memory and needs a navigation reference
- Gap: the numerical examples should be recomputed independently by a reviewer
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 043 Ceva’s theorem  (score 11)

- [ ] Date: 1678 — status attested, basis ceva1678
- [⚠] Secondary date: an eleventh-century Andalusian compilation (1000) — basis unverified
- [ ] Person: Giovanni Ceva — author, basis ceva1678
- [⚠] Claim c1 [theorem]: three lines from the vertices to points on the opposite sides meet exactly when the product of the three directed ratios equals one — basis unverified
- [⚠] Claim c2 [theorem]: the medians, the altitudes and the angle bisectors are concurrent, each because its product of ratios equals one — basis unverified
- [⚠] Claim c3 [theorem]: the triple of ratios has two degrees of freedom, like a point in the plane, so a single equation is the right number of conditions — basis unverified
- [⚠] Claim c4 [proof-sketch]: assigning masses in proportion to the barycentric coordinates makes each ratio a quotient of two masses, so the product telescopes to one — basis unverified
- [⚠] Claim c5 [theorem]: the theorem classifies the triangle centres, the centroid to equal ratios, the incentre to the ratios of the side lengths and the symmedian point to their squares — basis unverified
- Gap: the claim that an eleventh-century Andalusian treatise states the theorem before Ceva needs a manuscript-based source
- Gap: the trigonometric form is asserted to appear in Ceva's own book and needs checking
- Gap: the barycentric proof sketch should be reviewed by a geometer
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 048 Constructible numbers  (score 11)

- [ ] Date: 1837 — status attested, basis wantzel1837
- [ ] Person: Pierre Wantzel — author, basis wantzel1837
- [⚠] Person: Carl Friedrich Gauss — author, basis unverified
- [ ] Person: Ferdinand von Lindemann — author, basis lindemann1882
- [⚠] Claim c1 [theorem]: a length can be constructed with straightedge and compass exactly when it lies in the smallest field containing the rationals and closed under square roots of its positive elements — basis unverified
- [⚠] Claim c2 [theorem]: each construction step adds at most a square root, so after m steps the coordinates lie in a field of degree at most two to the m over the rationals — basis unverified
- [⚠] Claim c3 [theorem]: a degree that is not a power of two rules construction out, while a degree that is a power of two does not by itself guarantee a route — basis unverified
- [⚠] Claim c4 [theorem]: the cosine of 20 degrees satisfies a cubic irreducible over the rationals, so an angle of 60 degrees cannot be trisected — basis unverified
- [⚠] Claim c5 [theorem]: doubling the cube is impossible because the cube root of two satisfies a cubic irreducible by Eisenstein's criterion — basis unverified
- [⚠] Claim c6 [theorem]: a regular polygon is constructible exactly when its number of sides is a power of two times a product of distinct Fermat primes — basis unverified
- Gap: the attributions to Wantzel, Gauss and Lindemann need checking against the original papers before publication
- Gap: the demonstration infers irreducibility from a finite rational-root check; an algebra reviewer should confirm that step and the degree bookkeeping
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 050 The derivative  (score 11)

- [ ] Date: 1669 — status attributed, basis newton1711
  - Note: 1669 is the composition date; the basis is the 1711 publication
- [  ] Secondary date: Leibniz (1684) — basis leibniz1684
- [ ] Person: Newton — author, basis newton1711
- [ ] Person: Leibniz — independent, basis leibniz1684
- [⚠] Person: Lagrange — populariser, basis unverified
- [⚠] Claim c1 [definition]: the derivative is the limit of the difference quotient as the step tends to zero — basis unverified
- [⚠] Claim c2 [definition]: the derivative is the number for which the change is that number times the step plus an error vanishing faster than the step — basis unverified
- [⚠] Claim c3 [theorem]: differentiability forces continuity, and the converse fails — basis unverified
- [⚠] Claim c4 [model]: the derivative converts a small input change into the first-order change in the output — basis unverified
- [⚠] Claim c5 [theorem]: in several variables the number becomes a matrix, the Jacobian — basis unverified
- Gap: the dates for Newton’s tract De Analysi and for the Leibniz paper of 1684 await a check against the recorded works before they can be cited
- Gap: the claim that Lagrange introduced the prime notation needs a source and a precise date
- Gap: the single worked example is a cubic, so a second function, differentiated by the product or quotient rule, would test the definition further
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 051 Chain rule  (score 11)

- [ ] Date: 1684 — status attested, basis leibniz1684
- [ ] Person: Leibniz — author, basis leibniz1684
- [⚠] Person: l’Hôpital — populariser, basis unverified
- [ ] Person: Cauchy — author, basis cauchy1823
- [⚠] Claim c1 [theorem]: the derivative of a composite is the derivative of the outer function at the inner value times the derivative of the inner function — basis unverified
- [⚠] Claim c2 [theorem]: linear approximations compose, so the multipliers multiply — basis unverified
- [⚠] Claim c3 [proof-sketch]: writing the increment as the derivative times the step plus an error avoids dividing by a change that may be zero — basis unverified
- [⚠] Claim c4 [theorem]: substitution in integration is the chain rule read backwards — basis unverified
- [⚠] Claim c5 [model]: a bicycle transmission multiplies rates link by link, so one turn of the pedals carries the machine six point three metres — basis unverified
- Gap: the dates for Leibniz’s 1684 paper, l’Hôpital’s textbook and Cauchy’s Résumé await a check against the recorded works
- Gap: the attribution of the modern proof, with its treatment of a vanishing inner difference, needs a history-of-mathematics source
- Gap: the gear-ratio figures are illustrative and no bicycle was measured
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 053 Mean value theorem  (score 11)

- [ ] Date: 1797 — status attributed, basis lagrange1797
- [  ] Secondary date: Rolle (1691) — basis rolle1691
- [  ] Secondary date: Cauchy (1823) — basis cauchy1823
- [ ] Person: Lagrange — author, basis lagrange1797
- [ ] Person: Rolle — independent, basis rolle1691
- [⚠] Person: Cauchy — author, basis unverified
- [⚠] Claim c1 [theorem]: some point strictly inside the interval has derivative equal to the average rate of change over the interval — basis unverified
- [⚠] Claim c2 [theorem]: the sign of the derivative decides whether a function increases or decreases — basis unverified
- [⚠] Claim c3 [theorem]: a derivative bounded by a constant gives a Lipschitz bound on the function — basis unverified
- [⚠] Claim c4 [proof-sketch]: subtracting the chord reduces the theorem to Rolle's theorem — basis unverified
- [⚠] Claim c5 [theorem]: both hypotheses are essential, and the absolute value and one over x fail in different ways — basis unverified
- Gap: the dates and wording for Rolle, Lagrange and Cauchy await a check against the recorded works before the discovery section can be cited
- Gap: the claim that Lagrange built his calculus on this theorem needs a source
- Gap: the car in the opening is illustrative, and a measured speed trace would make the connection to enforcement concrete
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 055 Newton’s method  (score 11)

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
- Gap: the date and the exact form of Newton’s 1669 manuscript method, and the extent of Raphson’s and Simpson’s contributions, need primary-source checking
- Gap: the claim that the two-cycle in the failure example is superattracting needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 056 Integration by parts  (score 11)

- [ ] Date: 1684 — status attested, basis leibniz1684
- [ ] Person: Leibniz — author, basis leibniz1684
- [ ] Person: Abel — independent, basis abel1826
- [⚠] Person: Euler — author, basis unverified
- [⚠] Person: Maclaurin — author, basis unverified
- [⚠] Claim c1 [theorem]: the integral of u against the change in v equals the product at the endpoints minus the integral of v against the change in u — basis unverified
- [⚠] Claim c2 [proof-sketch]: integrating the product rule and applying the fundamental theorem gives the formula — basis unverified
- [⚠] Claim c3 [theorem]: with both functions vanishing at the ends, differentiation is skew-adjoint for the integral inner product — basis unverified
- [⚠] Claim c4 [theorem]: repeated integration by parts makes the Fourier coefficients of a smooth function decay like a power of the frequency — basis unverified
- [⚠] Claim c5 [definition]: a weak derivative is defined by moving the derivative onto a test function — basis unverified
- Gap: the attribution of the integrated form to Leibniz’s papers of the 1680s, and the date at which the name entered English usage, await a check against the recorded works
- Gap: the claim about Fourier coefficient decay and the weak-derivative definition needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 068 Polar representation  (score 11)

- [ ] Date: 1797 — status disputed, basis wessel1799
  - Note: 1797 is the year the memoir was presented; the basis is the 1799 publication
- [  ] Secondary date: Jean-Robert Argand (1806) — basis argand1806
- [⚠] Secondary date: Carl Friedrich Gauss (1830) — basis unverified
- [ ] Person: Caspar Wessel — author, basis wessel1799
- [ ] Person: Jean-Robert Argand — independent, basis argand1806
- [⚠] Person: Carl Friedrich Gauss — independent, basis unverified
- [⚠] Claim c1 [definition]: every nonzero complex number is a distance times a point of the unit circle — basis unverified
- [⚠] Claim c2 [theorem]: multiplying two complex numbers multiplies their distances and adds their angles — basis unverified
- [⚠] Claim c3 [theorem]: every rotation about the origin combined with a scaling is multiplication by a complex number — basis unverified
- [⚠] Claim c4 [definition]: the angle is fixed only up to a whole number of turns, so a range for it must be chosen — basis unverified
- [⚠] Claim c5 [theorem]: a rotation by an angle is multiplication by the corresponding point of the unit circle — basis unverified
- Gap: the Wessel, Argand and Gauss priority dates need checking against primary sources
- Gap: the characterisation of multiplication as every rotation-dilation fixing the origin is asserted without proof and needs a review note
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 072 Cauchy–Riemann equations  (score 11)

- [ ] Date: 1851 — status attributed, basis riemann1851
- [ ] Person: Jean le Rond d’Alembert — author, basis dalembert1752
- [⚠] Person: Augustin-Louis Cauchy — independent, basis unverified
- [ ] Person: Bernhard Riemann — independent, basis riemann1851
- [⚠] Claim c1 [theorem]: the partial derivative of u with respect to x equals the partial derivative of v with respect to y, and the partial derivative of u with respect to y equals minus that of v with respect to x — basis unverified
- [⚠] Claim c2 [theorem]: the derivative of a complex function is multiplication by a complex number, a rotation combined with a scaling — basis unverified
- [⚠] Claim c3 [theorem]: the equations can hold at one point without the function being analytic there — basis unverified
- [⚠] Claim c4 [theorem]: the real and imaginary parts of an analytic function are harmonic — basis unverified
- [⚠] Claim c5 [theorem]: the Jacobian determinant of an analytic map equals the square of the modulus of its derivative — basis unverified
- Gap: the converse direction is stated with its standard continuity hypothesis and is not proved in full here
- Gap: the relative priority of d’Alembert, Euler, Cauchy and Riemann needs checking against primary sources
- Gap: the harmonic-conjugate claim in the significance section needs an independent analysis review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 080 Picard’s theorem  (score 11)

- [ ] Date: 1879–1880 — status attributed, basis picard1879
- [ ] Person: Émile Picard — author, basis picard1879
- [ ] Person: Felice Casorati — independent, basis casorati1868
- [⚠] Person: Karl Weierstrass — independent, basis unverified
- [⚠] Claim c1 [theorem]: near an essential singularity a holomorphic function takes every complex value, with at most one exception, infinitely often in every punctured neighbourhood — basis unverified
- [⚠] Claim c2 [theorem]: a nonconstant entire function omits at most one value — basis unverified
- [⚠] Claim c3 [theorem]: a meromorphic function omits at most two values — basis unverified
- [⚠] Claim c4 [theorem]: the exponential of one over z takes every nonzero value infinitely often near the origin and never takes zero — basis unverified
- [⚠] Claim c5 [theorem]: Liouville's theorem is the cruder ancestor: the case of a function omitting every value outside a large circle — basis unverified
- Gap: the publication details of Picard’s two 1879 notes and the 1880 memoir need primary sources; only the year and journal are asserted here
- Gap: the proof sketch through the modular function needs independent review, and the Schottky and Bloch attributions need sources
- Gap: the Nevanlinna defect statement is compressed and needs a specialist check before it is treated as more than a pointer
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 085 Wilson’s theorem  (score 11)

- [ ] Date: 1770–1771 — status attested, basis waring1770
- [ ] Person: Edward Waring — author, basis waring1770
- [⚠] Person: John Wilson — author, basis unverified
- [ ] Person: Joseph-Louis Lagrange — author, basis lagrange1771
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [⚠] Claim c1 [theorem]: if p is prime then the factorial of p minus one is congruent to minus one modulo p — basis unverified
- [⚠] Claim c2 [theorem]: if n is greater than one and the factorial of n minus one is congruent to minus one modulo n then n is prime — basis unverified
- [⚠] Claim c3 [proof-sketch]: the pairing of each residue with its inverse leaves only one and minus one unpaired, so the product of all the residues is minus one — basis unverified
- [⚠] Claim c4 [theorem]: replacing the factorial by the product of the units gives minus one exactly for one, two, four, prime powers and twice prime powers — basis unverified
- [⚠] Claim c5 [empirical]: a Wilson prime is one whose square divides the factorial plus one, and the only known examples are 5, 13 and 563 — basis unverified
- Gap: Waring’s 1770 attribution to Wilson and Lagrange’s 1771 proofs await a check against the recorded works before the dating is kept
- Gap: the list of known Wilson primes needs a checked computational source and a stated search bound
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 096 Ramanujan partition congruences  (score 11)

- [ ] Date: 1919 — status attested, basis ramanujan1919
- [ ] Person: Srinivasa Ramanujan — author, basis ramanujan1919
- [⚠] Person: Freeman Dyson — author, basis unverified
- [ ] Person: A. O. L. Atkin — author, basis atkin1954
- [ ] Person: Peter Swinnerton-Dyer — author, basis atkin1954
- [⚠] Person: Ken Ono — author, basis unverified
- [⚠] Claim c1 [theorem]: the number of partitions of five n plus four is always divisible by five — basis unverified
- [⚠] Claim c2 [theorem]: the same holds for seven at seven n plus five and for eleven at eleven n plus six — basis unverified
- [⚠] Claim c3 [theorem]: for five, seven and eleven the count is divisible by the prime exactly when twenty-four n is congruent to one modulo that prime, and the pattern stops at thirteen — basis unverified
- [⚠] Claim c4 [proof-sketch]: the eta product collapses modulo the prime, which leaves an explicit factor of that prime in the coefficients of one residue class — basis unverified
- [⚠] Claim c5 [theorem]: the rank splits the partitions of five m plus four into five classes of equal size, which makes the divisibility visible in the objects — basis unverified
- Gap: the 1919 paper, Dyson’s rank and the 1954 proof await a check against the recorded works and independent date checks
- Gap: the eta-product identity is used as a lemma and needs its own proof checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 102 Eigenvalue equation  (score 11)

- [ ] Date: 1829 — status attributed, basis cauchy1829
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1829
- [ ] Person: David Hilbert — author, basis hilbert1904
- [⚠] Claim c1 [definition]: a nonzero vector that the matrix sends to a multiple of itself is an eigenvector, and the scalar is its eigenvalue — basis unverified
- [⚠] Claim c2 [theorem]: a nonzero solution exists exactly when the matrix minus lambda times the identity is singular, so the eigenvalues are the roots of the characteristic polynomial — basis unverified
- [⚠] Claim c3 [theorem]: over the complex numbers every matrix has an eigenvalue, while over the reals a quarter turn has none — basis unverified
- [⚠] Claim c4 [theorem]: the trace is the sum of the eigenvalues and the determinant is their product — basis unverified
- [⚠] Claim c5 [theorem]: eigenvalues belong to the map and not to the coordinates, since a change of basis leaves the characteristic polynomial unchanged — basis unverified
- [⚠] Claim c6 [theorem]: when the eigenvectors form a basis the matrix is diagonal, and a power acts on each eigenvector by the matching power of the eigenvalue — basis unverified
- Gap: the attribution of the term Eigenwert to Hilbert awaits a check against the recorded works before it can advance
- Gap: the claim that Cauchy treated the symmetric case in 1829 needs a primary source check
- Gap: the stability and decoupling remarks in the significance section need review by a differential equations specialist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 103 Spectral theorem  (score 11)

- [ ] Date: 1829–1855 — status attributed, basis cauchy1829
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1829
- [ ] Person: Charles Hermite — author, basis hermite1855
- [⚠] Person: David Hilbert — author, basis unverified
- [⚠] Person: John von Neumann — author, basis unverified
- [⚠] Claim c1 [theorem]: a self-adjoint operator on a finite-dimensional inner-product space has an orthonormal basis of eigenvectors — basis unverified
- [⚠] Claim c2 [theorem]: every eigenvalue of a self-adjoint operator is real — basis unverified
- [⚠] Claim c3 [theorem]: eigenvectors belonging to distinct eigenvalues are orthogonal — basis unverified
- [⚠] Claim c4 [proof-sketch]: a real symmetric matrix attains the maximum of its quadratic form on the unit sphere at an eigenvector, by Lagrange multipliers — basis unverified
- [⚠] Claim c5 [theorem]: a real symmetric matrix factors as Q D Q transpose, with Q orthogonal and D diagonal — basis unverified
- Gap: the attributions to Cauchy in 1829 and Hermite in 1855 need primary-source checking
- Gap: the variational step in the proof sketch needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 112 Perron–Frobenius theorem  (score 11)

- [ ] Date: 1907–1912 — status attributed, basis perron1907
- [ ] Person: Oskar Perron — author, basis perron1907
- [ ] Person: Georg Frobenius — author, basis frobenius1912
- [⚠] Claim c1 [theorem]: a strictly positive square matrix has a real eigenvalue larger in modulus than every other, of algebraic multiplicity one — basis unverified
- [⚠] Claim c2 [theorem]: for a non-negative irreducible matrix the conclusion survives with a non-strict inequality — basis unverified
- [⚠] Claim c3 [theorem]: the matching eigenvector can be chosen with strictly positive entries, as can a left eigenvector — basis unverified
- [⚠] Claim c4 [theorem]: the normalised iterates converge to a multiple of the Perron vector for any positive starting vector — basis unverified
- [⚠] Claim c5 [theorem]: the root lies between the smallest and the largest row sum — basis unverified
- [⚠] Claim c6 [theorem]: a positive stochastic matrix has root one, and its Perron vector is the stationary distribution — basis unverified
- Gap: Perron’s 1907 paper and Frobenius’s 1912 paper have not yet been checked
- Gap: the PageRank and demographic applications need sources before they are stated as anything more than instances
- Gap: the irreducible and periodic cases need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 120 Quotient groups  (score 11)

- [ ] Date: 1880s–1890s — status attributed, basis holder1889
- [ ] Person: Otto Hölder — author, basis holder1889
- [⚠] Person: Galois — independent, basis unverified
- [⚠] Claim c1 [theorem]: The cosets of a subgroup form a group exactly when the subgroup is normal — basis unverified
- [⚠] Claim c2 [theorem]: Normality, the condition that conjugating the subgroup by any element returns it, is exactly what makes multiplication of cosets well defined — basis unverified
- [⚠] Claim c3 [theorem]: The quotient group has order equal to the index, so for a finite group its order is the order of the group divided by the order of the subgroup — basis unverified
- [⚠] Claim c4 [theorem]: The quotient map sending each element to its coset is a homomorphism whose kernel is the subgroup — basis unverified
- [⚠] Claim c5 [theorem]: Every group has a canonical abelian quotient, the quotient by its commutator subgroup — basis unverified
- [⚠] Claim c6 [definition]: A group is simple exactly when it has no proper nontrivial normal subgroup, and so no nontrivial quotient — basis unverified
- Gap: the attribution to Hölder needs checking against his papers on groups of small order
- Gap: the claim that Galois used a decomposition into cosets of a distinguished subgroup needs a primary-source check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 121 Rings and ideals  (score 11)

- [ ] Date: 1871 — status attributed, basis dedekind1871
- [ ] Person: Dedekind — author, basis dedekind1871
- [⚠] Person: Kummer — author, basis unverified
- [⚠] Claim c1 [definition]: A ring is a set whose addition makes it an abelian group and whose multiplication is associative and distributes over the addition — basis unverified
- [⚠] Claim c2 [definition]: An ideal is an additive subgroup closed under multiplication by every element of the ring on both sides — basis unverified
- [⚠] Claim c3 [theorem]: The quotient of a ring by an ideal is a ring exactly when the ideal absorbs products on both sides — basis unverified
- [⚠] Claim c4 [theorem]: A left ideal need not be two-sided, as the matrices whose second column is zero show — basis unverified
- [⚠] Claim c5 [theorem]: In the integers adjoined the square root of minus five, six has two distinct factorisations into irreducibles — basis unverified
- [⚠] Claim c6 [theorem]: The two factorisations of six become the same list of prime ideals grouped two ways, which is how ideals restore unique factorisation — basis unverified
- Gap: the 1871 date for Dedekind’s ideals and the relation to Kummer’s ideal numbers need checking against the sources
- Gap: the irreducibility argument in the demonstration is written for one ring only and needs independent review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 122 Finite fields  (score 11)

- [ ] Date: 1830 — status attributed, basis galois1830
- [⚠] Secondary date: E. H. Moore (1893) — basis unverified
- [ ] Person: Galois — author, basis galois1830
- [⚠] Person: E. H. Moore — independent, basis unverified
- [⚠] Claim c1 [theorem]: The number of elements of a finite field is a power of a prime — basis unverified
- [⚠] Claim c2 [theorem]: For every prime power there is a field of that order, two fields of the same order are isomorphic, and for no other order is there a field — basis unverified
- [⚠] Claim c3 [theorem]: In characteristic p, the p-th power of a sum equals the sum of the p-th powers — basis unverified
- [⚠] Claim c4 [theorem]: The Frobenius map generates the whole automorphism group of the field with p to the n elements, and has order n — basis unverified
- [⚠] Claim c5 [theorem]: The field with four elements is built from an irreducible quadratic over the field with two elements, and its nonzero elements form a cyclic group of order three — basis unverified
- Gap: the 1830 date for Galois and the 1893 attribution to Moore need checking against the original memoirs
- Gap: the description of the field with four elements omits a full multiplication table and needs independent review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 124 Galois theory  (score 11)

- [ ] Date: 1831–1846 — status attributed, basis galois1846
  - Note: 1831 is the year the memoir was written; the basis is the 1846 publication
- [ ] Person: Galois — author, basis galois1846
- [ ] Person: Liouville — editor, basis galois1846
- [ ] Person: Abel — independent, basis abel1824
- [⚠] Person: Artin — author, basis unverified
- [⚠] Person: Noether — author, basis unverified
- [⚠] Claim c1 [definition]: The Galois group of an extension is the group of automorphisms of the larger field that fix every element of the base field — basis unverified
- [⚠] Claim c2 [theorem]: For a finite Galois extension, intermediate fields correspond one to one with subgroups of the Galois group, reversing inclusions, and the degree of an intermediate extension equals the order of the corresponding subgroup — basis unverified
- [⚠] Claim c3 [theorem]: A polynomial is solvable by radicals exactly when its Galois group is solvable — basis unverified
- [⚠] Claim c4 [theorem]: The order of the Galois group is at most the degree of the extension, with equality exactly for Galois extensions — basis unverified
- [⚠] Claim c5 [theorem]: A regular polygon is constructible with compass and straightedge exactly when the count of integers coprime to its number of sides is a power of two — basis unverified
- Gap: the 1831 memoir, its rejection and its 1846 publication need checking against the sources
- Gap: the claim that x to the fifth minus x minus one has Galois group the symmetric group is standard but unproved here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 126 Representation theory  (score 11)

- [ ] Date: 1890s — status attributed, basis frobenius1896
- [ ] Person: Ferdinand Georg Frobenius — author, basis frobenius1896
- [⚠] Person: Dedekind — author, basis unverified
- [ ] Person: Burnside — author, basis burnside1904
- [⚠] Claim c1 [definition]: A representation of a group on a vector space is a homomorphism into the group of invertible linear maps, equivalently a linear action of the group — basis unverified
- [⚠] Claim c2 [theorem]: For a finite group over the complex numbers, every representation is a direct sum of irreducible representations — basis unverified
- [⚠] Claim c3 [theorem]: Averaging any inner product over the group produces an invariant inner product, so every invariant subspace has an invariant partner — basis unverified
- [⚠] Claim c4 [theorem]: The character, the trace of the matrix assigned to a group element, is constant on conjugacy classes and unchanged when the basis changes — basis unverified
- [⚠] Claim c5 [theorem]: The squares of the degrees of the distinct irreducible representations add up to the order of the group — basis unverified
- Gap: the statement that two representations of a finite group with the same character are isomorphic is used without proof and needs the orthogonality relations
- Gap: the Frobenius, Burnside and Dedekind attributions, and the claim about the word Darstellung, need checking against the recorded works
- Gap: the chemical and particle-physics examples are named without sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 127 Lie groups and Lie algebras  (score 11)

- [ ] Date: 1870s–1890s — status attributed, basis lie1888
- [ ] Person: Sophus Lie — author, basis lie1888
- [⚠] Person: Wilhelm Killing — author, basis unverified
- [ ] Person: Élie Cartan — author, basis cartan1894
- [⚠] Claim c1 [definition]: The Lie algebra of a Lie group is the tangent space at the identity, a vector space of the same dimension carrying a bilinear antisymmetric bracket that obeys the Jacobi identity — basis unverified
- [⚠] Claim c2 [theorem]: The bracket is the second-order term left over when the flows of two generators are composed and undone in turn — basis unverified
- [⚠] Claim c3 [theorem]: The algebra determines the group near the identity, and determines the simply connected group outright, every other group with that algebra being a quotient by a discrete subgroup — basis unverified
- [⚠] Claim c4 [theorem]: The three infinitesimal rotations satisfy the cyclic bracket relations, and exponentiating one of them gives the matrix of a rotation through an angle — basis unverified
- [⚠] Claim c5 [theorem]: The rotation group and the unit quaternions share the same three-dimensional algebra, and one covers the other twice — basis unverified
- Gap: the attributions to Lie, Killing and Cartan, and Cartan’s 1894 thesis date, need checking against the recorded works
- Gap: the collapse of the exponential series for J3 is argued from J3 cubed equals minus J3 and checked at one angle; a reviewer should confirm the series manipulation
- Gap: the physics statements about gauge fields and the Standard Model are summaries without sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 132 Jordan curve theorem  (score 11)

- [ ] Date: 1880s — status attested, basis jordan1887
- [ ] Person: Camille Jordan — author, basis jordan1887
- [⚠] Person: James Waddell Alexander — independent, basis unverified
- [ ] Person: Luitzen Egbertus Jan Brouwer — independent, basis brouwer1910
- [⚠] Claim c1 [theorem]: a simple closed curve in the plane has a complement with exactly two connected components — basis unverified
- [⚠] Claim c2 [theorem]: exactly one of the two components is bounded — basis unverified
- [⚠] Claim c3 [theorem]: the winding number of the curve about a point is constant on each component and differs between them — basis unverified
- [⚠] Claim c4 [theorem]: a homeomorphism of the plane carries a simple closed curve to a circle — basis unverified
- [⚠] Claim c5 [theorem]: an embedded sphere of dimension one less than the space separates that space — basis unverified
- Gap: Jordan’s proof, its gap and the later rigorous proofs await a check against the recorded works and a defensible attribution sequence
- Gap: the claim that a Jordan curve may enclose a region of positive area is stated without a reference or an example
- Gap: the Alexander horned sphere example needs a source and a figure before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 136 Invariance of domain  (score 11)

- [ ] Date: 1912 — status attested, basis brouwer1912
- [ ] Person: Luitzen Egbertus Jan Brouwer — author, basis brouwer1912
- [⚠] Person: Henri Lebesgue — critic, basis unverified
- [⚠] Person: Giuseppe Peano — independent, basis unverified
- [⚠] Claim c1 [theorem]: a continuous injective map from an open set of n-dimensional space into the same space has an open image — basis unverified
- [⚠] Claim c2 [theorem]: such a map is a homeomorphism onto its image — basis unverified
- [⚠] Claim c3 [theorem]: the dimension hypothesis cannot be dropped, since the cusp map from the line to the plane is injective with an image that contains no disc — basis unverified
- [⚠] Claim c4 [theorem]: spaces of different dimensions are not homeomorphic — basis unverified
- [⚠] Claim c5 [theorem]: a continuous bijection need not be a homeomorphism — basis unverified
- Gap: the date, journal and exact argument of Brouwer’s 1912 paper await a check against the recorded works before the historical claims can stand
- Gap: the dispute with Lebesgue over invariance of dimension is summarised from memory and needs a primary or reliable secondary source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 138 Homology  (score 11)

- [ ] Date: c. 1925 — status attributed, basis weibel1999
  - Note: the basis is a secondary history; the primary source is not yet in the bibliography
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [⚠] Person: Emmy Noether — author, basis unverified
- [ ] Person: Samuel Eilenberg — author, basis eilenbergsteenrod1945
- [ ] Person: Norman Steenrod — author, basis eilenbergsteenrod1945
- [⚠] Claim c1 [definition]: the homology group in degree n is the group of cycles modulo the group of boundaries — basis unverified
- [⚠] Claim c2 [theorem]: the boundary of a boundary is empty, which is what makes the quotient well defined — basis unverified
- [⚠] Claim c3 [definition]: homology counts closed pieces that do not bound, namely loops in dimension one, cavities in dimension two and components in dimension zero — basis unverified
- [⚠] Claim c4 [theorem]: for the surface of a tetrahedron both boundary maps have rank three, so there is one hole in dimension two and none in dimension one — basis unverified
- [⚠] Claim c5 [theorem]: the alternating sum of the Betti numbers equals the alternating count of cells — basis unverified
- [⚠] Claim c6 [theorem]: homology with integer coefficients keeps torsion that the Betti numbers do not see — basis unverified
- Gap: the attribution of the group formulation to Noether and the dates of Poincaré’s supplements await a check against the sources the entry names
- Gap: the claim that simplicial, singular and cellular homology agree is stated from the axiomatic literature and needs a citation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 147 Law of total probability  (score 11)

- [ ] Date: 18th century — status attributed, basis laplace1812
  - Note: the body names no single date: seventeenth-century games of chance, eighteenth-century inverse probability, routine use by Laplace; the label is a twentieth-century textbook convenience
- [⚠] Secondary date: Blaise Pascal and Pierre de Fermat (1654) — basis unverified
- [ ] Person: Pierre-Simon Laplace — populariser, basis laplace1812
- [⚠] Claim c1 [theorem]: the probability of an event equals the sum over a partition of the probability of the event given each case, weighted by the probability of the case — basis unverified
- [⚠] Claim c2 [theorem]: the law follows from cutting the event into disjoint pieces and applying countable additivity, so it is not a separate principle — basis unverified
- [⚠] Claim c3 [model]: a treatment can be better than another in every severity group and worse overall, because the overall rate is a weighted average with different weights — basis unverified
- [⚠] Claim c4 [theorem]: the marginal probability of an outcome is the sum of the joint probabilities in its row or column, so marginalisation is this law in tabular form — basis unverified
- [⚠] Claim c5 [theorem]: conditioning reweights the space rather than restricting it, and averaging the conditional probability over the cases returns the original measure — basis unverified
- Gap: the seventeenth- and eighteenth-century use of case decomposition needs primary sources before any attribution is stated
- Gap: the claim that the label “law of total probability” is a twentieth-century textbook convenience is unchecked
- Gap: a probability review should confirm the treatment of the continuous conditioning case
- Gap: no single date is recorded here: the rule predates its name, and the entry traces it through seventeenth- and eighteenth-century probability rather than to one publication
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 149 Binomial distribution  (score 11)

- [ ] Date: 1713 — status attested, basis bernoulli1713
- [ ] Person: Jakob Bernoulli — author, basis bernoulli1713
- [ ] Person: Abraham de Moivre — independent, basis demoivre1733
- [⚠] Person: Blaise Pascal — author, basis unverified
- [⚠] Claim c1 [definition]: the probability of exactly k successes in n independent trials is the number of ways to choose the successes, times p to the power k, times one minus p to the power n minus k — basis unverified
- [⚠] Claim c2 [theorem]: the probabilities sum to one, because adding the formula over every count expands p plus one minus p to the n — basis unverified
- [⚠] Claim c3 [theorem]: the mean is the number of trials times the success probability, and the variance is that product times one minus the probability — basis unverified
- [⚠] Claim c4 [theorem]: the binomial is the distribution of a sum of independent indicators, so its mean and variance follow from the moments of a single trial — basis unverified
- [⚠] Claim c5 [theorem]: the binomial passes to the Poisson law when the number of trials grows with the product fixed, and to the normal density when the probability stays away from zero and one — basis unverified
- Gap: the dates for Bernoulli’s Ars Conjectandi and de Moivre’s approximation await a check against the recorded works before they are stated as settled
- Gap: the pre-European history of the binomial coefficients is asserted in outline only and needs a source
- Gap: an independent probability review is required for the moment calculations
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 151 Normal distribution  (score 11)

- [ ] Date: 1733 — status attested, basis demoivre1733
- [ ] Person: Abraham de Moivre — author, basis demoivre1733
- [⚠] Person: Pierre-Simon Laplace — independent, basis unverified
- [ ] Person: Carl Friedrich Gauss — populariser, basis gauss1809
- [⚠] Claim c1 [definition]: the density is one over sigma times the square root of two pi, times e to the power minus x minus mu squared over two sigma squared — basis unverified
- [⚠] Claim c2 [theorem]: the density integrates to one, because squaring the integral and passing to polar coordinates gives two pi — basis unverified
- [⚠] Claim c3 [theorem]: about sixty-eight per cent of the mass lies within one standard deviation, ninety-five within two and ninety-nine point seven within three — basis unverified
- [⚠] Claim c4 [theorem]: the family is stable under convolution, and among distributions with finite variance it is the only shape with that property — basis unverified
- [⚠] Claim c5 [empirical]: nineteenth-century writers applied the curve to human measurements, which is an empirical claim about particular data and not a theorem — basis unverified
- Gap: the attributions to de Moivre, Laplace, Gauss and the later spread of the name normal await a check against the recorded works
- Gap: the claim that the Gaussian is the only stable law with finite variance is stated without its proof
- Gap: an independent probability review is required for the polar-coordinate argument
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 152 Law of large numbers  (score 11)

- [ ] Date: 1713 — status attested, basis bernoulli1713
- [  ] Secondary date: Émile Borel (1909) — basis borel1909
- [ ] Person: Jacob Bernoulli — author, basis bernoulli1713
- [⚠] Person: Siméon Denis Poisson — populariser, basis unverified
- [ ] Person: Émile Borel — independent, basis borel1909
- [⚠] Person: Andrey Kolmogorov — independent, basis unverified
- [⚠] Claim c1 [theorem]: the sample mean converges in probability to the expected value, and with probability one when the mean is finite — basis unverified
- [⚠] Claim c2 [theorem]: the variance of the sample mean is the variance of one observation divided by the number of observations — basis unverified
- [⚠] Claim c3 [proof-sketch]: the strong law needs a sparse subsequence, the Borel-Cantelli lemma and a maximal inequality, and the argument given here is a sketch rather than a proof — basis unverified
- [⚠] Claim c4 [empirical]: three hundred simulated batches of twenty-five thousand tosses stayed within zero point zero one of one half — basis unverified
- [⚠] Claim c5 [theorem]: the average of independent Cauchy variables has exactly the same Cauchy distribution, so more data bought no concentration — basis unverified
- Gap: the distinction between the weak and strong laws is stated but the almost-sure proof is only sketched, and needs a probabilist’s review
- Gap: the Bernoulli, Poisson, Chebyshev, Borel and Kolmogorov attributions rest on standard secondary accounts that have not yet been checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 167 Fourier transform  (score 11)

- [ ] Date: 1807–1822 — status attributed, basis fourier1822
  - Note: 1807 is the year the memoir was presented; the basis is the 1822 publication
- [ ] Person: Joseph Fourier — author, basis fourier1822
- [⚠] Person: Joseph-Louis Lagrange — critic, basis unverified
- [ ] Person: Peter Gustav Lejeune Dirichlet — independent, basis dirichlet1829
- [⚠] Claim c1 [theorem]: a function and its Fourier transform are one quantity described two ways, and the conversion is exact and runs both ways with nothing lost — basis unverified
- [⚠] Claim c2 [definition]: the forward transform at angular frequency omega is the integral of the function of time times e to the power minus i omega t, and the inverse carries the opposite sign and the factor one over two pi — basis unverified
- [⚠] Claim c3 [theorem]: the transform is a change of coordinates in a space of functions, with the complex exponentials as a basis, and it conserves energy up to the factor one over two pi — basis unverified
- [⚠] Claim c4 [theorem]: differentiation becomes multiplication by i omega, so a linear differential equation becomes algebraic and is solved by division — basis unverified
- [⚠] Claim c5 [theorem]: at a jump the reconstruction converges to the average of the two one-sided values, and a jump in the function forces slow decay in its transform — basis unverified
- [⚠] Claim c6 [theorem]: a pulse confined to a short interval has a transform spread over every frequency, and both descriptions cannot be sharp at once — basis unverified
- Gap: the dates and the account of Lagrange’s objection follow conventional secondary summaries and need checking against the 1807 memoir and the 1822 book
- Gap: the statement about convergence at a jump discontinuity needs independent analysis review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 177 Picard–Lindelöf theorem  (score 11)

- [ ] Date: 1820s–1920s — status attributed, basis picard1890
- [⚠] Person: Augustin-Louis Cauchy — author, basis unverified
- [⚠] Person: Rudolf Lipschitz — author, basis unverified
- [ ] Person: Émile Picard — author, basis picard1890
- [⚠] Person: Ernst Lindelöf — author, basis unverified
- [ ] Person: Stefan Banach — author, basis banach1922
- [⚠] Claim c1 [theorem]: if the slope rule is continuous in time and satisfies a Lipschitz bound in the unknown, the initial value problem has exactly one local solution — basis unverified
- [⚠] Claim c2 [theorem]: continuity alone secures existence, while the Lipschitz condition secures uniqueness — basis unverified
- [⚠] Claim c3 [proof-sketch]: solutions are the fixed points of the Picard operator, which integrates the slope rule and adds the initial value — basis unverified
- [⚠] Claim c4 [theorem]: the slope rule y prime equals the square root of the absolute value of y has no Lipschitz bound at the origin, and two different solutions leave the same starting point — basis unverified
- Gap: the Cauchy, Lipschitz, Picard, Lindelöf and Banach attributions and their dates need primary-source verification
- Gap: the non-uniqueness example and the contraction estimate need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 181 Laplace equation  (score 11)

- [ ] Date: 1780s — status attributed, basis boyer2011
- [⚠] Person: Pierre-Simon Laplace — author, basis unverified
- [ ] Person: Carl Friedrich Gauss — independent, basis gauss1840
- [⚠] Person: Bernhard Riemann — independent, basis unverified
- [⚠] Claim c1 [definition]: the sum of the second partial derivatives of the unknown in each coordinate direction is zero — basis unverified
- [⚠] Claim c2 [theorem]: a harmonic function equals its average over any sphere round a point, and has no interior maximum or minimum unless it is constant — basis unverified
- [⚠] Claim c3 [theorem]: a boundary value problem for the Laplace equation has at most one solution — basis unverified
- [⚠] Claim c4 [theorem]: the real and imaginary parts of a holomorphic function are harmonic, so a conformal map carries a Laplace problem from a difficult domain to an easy one — basis unverified
- [⚠] Claim c5 [model]: a soap film minimises area, and for small slopes its height is harmonic — basis unverified
- Gap: the eighteenth-century origin of the equation and the attribution of the mean value property to Gauss need primary-source checks
- Gap: the convergence of the averaging iteration is asserted without a proof and needs review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 184 Wave equation  (score 11)

- [ ] Date: 1747 — status attributed, basis dalembert1747
- [ ] Person: Jean le Rond d’Alembert — author, basis dalembert1747
- [⚠] Person: Leonhard Euler — critic, basis unverified
- [⚠] Person: Daniel Bernoulli — critic, basis unverified
- [⚠] Claim c1 [definition]: the second rate of change of displacement in time equals the wave speed squared times the Laplacian of displacement — basis unverified
- [⚠] Claim c2 [theorem]: in one dimension every solution is a sum of one profile travelling right and one travelling left, each preserving its shape — basis unverified
- [⚠] Claim c3 [theorem]: the equation factors into two first-order pieces, one for each direction of travel — basis unverified
- [⚠] Claim c4 [theorem]: a disturbance travels at the fixed speed of the medium and never faster, so a point stays still until the front arrives — basis unverified
- [⚠] Claim c5 [theorem]: the equation needs two pieces of initial data and is unchanged under reversal of time — basis unverified
- Gap: the date and content of d’Alembert’s 1747 memoir and the subsequent priority dispute await a check against the recorded works
- Gap: the small-amplitude derivation from tension and linear density is asserted, not carried out
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 187 Logistic map  (score 11)

- [ ] Date: 1976 — status attributed, basis may1976
- [ ] Person: Pierre François Verhulst — author, basis verhulst1838
- [⚠] Person: Stanisław Ulam — independent, basis unverified
- [⚠] Person: John von Neumann — independent, basis unverified
- [ ] Person: Robert May — author, basis may1976
- [ ] Person: Mitchell Feigenbaum — independent, basis feigenbaum1978
- [⚠] Claim c1 [definition]: each generation equals the growth parameter times the previous generation times one minus the previous generation — basis unverified
- [⚠] Claim c2 [theorem]: for a growth parameter between zero and four the interval maps into itself, so every orbit stays bounded — basis unverified
- [⚠] Claim c3 [theorem]: the nonzero fixed point is one minus one over the growth parameter, and its multiplier is two minus the parameter, which passes through minus one at three — basis unverified
- [⚠] Claim c4 [theorem]: each period doubling inherits the stability the previous cycle has lost, and the doublings accumulate near a parameter of three point five six nine nine — basis unverified
- [⚠] Claim c5 [empirical]: at a growth parameter of three point eight two nearby orbits separate exponentially, with a Lyapunov exponent of about zero point four three one — basis unverified
- Gap: the attribution of the 1976 paper and the earlier enumeration of cycles awaits a check against the recorded works
- Gap: the numerical Lyapunov exponent was computed here by direct iteration and needs independent reproduction
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 188 Lorenz equations  (score 11)

- [ ] Date: 1963 — status attested, basis lorenz1963
- [ ] Person: Edward Lorenz — author, basis lorenz1963
- [⚠] Person: Barry Saltzman — independent, basis unverified
- [⚠] Claim c1 [definition]: three coupled first-order equations with quadratic nonlinearity determine the motion, and the right side contains no explicit time — basis unverified
- [⚠] Claim c2 [theorem]: the system has a pair of nonzero fixed points that exist only when the parameter rho exceeds one — basis unverified
- [⚠] Claim c3 [theorem]: the divergence of the field is a negative constant, so volumes contract everywhere and the flow is dissipative — basis unverified
- [⚠] Claim c4 [theorem]: near the origin the linearisation is a saddle, with one contracting direction and two expanding ones, and the quadratic terms fold the orbits back into a bounded region — basis unverified
- [⚠] Claim c5 [empirical]: two trajectories starting a tiny distance apart separate exponentially, with a largest Lyapunov exponent near zero point eight nine — basis unverified
- [⚠] Claim c6 [model]: a deterministic system with three variables and no noise can be unpredictable, so unpredictability is not evidence of a complicated cause — basis unverified
- Gap: Lorenz’s recollection of the rounded printout needs a primary source before it is printed as history
- Gap: the Lyapunov exponent quoted here was computed by the author and needs independent reproduction
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 191 Mandelbrot set  (score 11)

- [ ] Date: 1980 — status attributed, basis mandelbrot1980
- [ ] Person: Benoit Mandelbrot — author, basis mandelbrot1980
- [ ] Person: Adrien Douady — independent, basis douadyhubbard1982
- [ ] Person: John Hubbard — independent, basis douadyhubbard1982
- [⚠] Person: Mitsuhiro Shishikura — independent, basis unverified
- [⚠] Claim c1 [definition]: the set consists of the complex parameters for which the orbit of zero under squaring and adding the parameter stays bounded — basis unverified
- [⚠] Claim c2 [theorem]: the critical orbit stays bounded exactly when the filled Julia set is connected, so a single test on zero classifies the whole family — basis unverified
- [⚠] Claim c3 [theorem]: once an orbit leaves the disc of radius two it never returns, which gives a finite escape test — basis unverified
- [⚠] Claim c4 [theorem]: Douady and Hubbard proved the set is connected, by building a conformal map from its complement to the exterior of the unit disc — basis unverified
- [⚠] Claim c5 [theorem]: the boundary of the set has Hausdorff dimension two, a theorem of Shishikura — basis unverified
- [⚠] Claim c6 [conjecture]: whether the set is locally connected, the MLC conjecture, is not settled — basis unverified
- Gap: the attribution of the earliest computer pictures needs a primary check; the claims about Douady, Hubbard and Shishikura await a check against the recorded works
- Gap: the current status of the MLC conjecture needs checking against the latest literature before the entry advances
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 193 Newton’s second law  (score 11)

- [ ] Date: 1687 — status attested, basis newton1687
- [  ] Secondary date: Leonhard Euler (1736) — basis euler1736
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Leonhard Euler — author, basis unverified
- [⚠] Person: Ernst Mach — critic, basis unverified
- [⚠] Claim c1 [model]: the net force on a body equals that body's mass times the acceleration the force produces — basis unverified
- [⚠] Claim c2 [model]: force equals the rate of change of momentum, and the three-symbol form is the case of constant mass — basis unverified
- [⚠] Claim c3 [theorem]: the law is a second-order differential equation, so position and velocity at one moment fix the whole future path — basis unverified
- [⚠] Claim c4 [theorem]: in free fall the mass cancels, so all bodies fall with the same acceleration — basis unverified
- [⚠] Claim c5 [definition]: the equation defines force rather than discovering anything about nature — basis unverified
- Gap: the attribution of the algebraic form to Euler’s Mechanica of 1736 needs its recorded source checked and a check against the original text
- Gap: the paraphrase of Newton’s second law should be compared with the 1687 Latin and a published translation before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 198 Conservation of angular momentum  (score 11)

- [ ] Date: 17th century — status attributed, basis newton1687
  - Note: the body dates the law to the Principia without naming the year; 1687 is the year of the basis
- [  ] Secondary date: Emmy Noether (1918) — basis noether1918
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Person: Johannes Kepler — independent, basis unverified
- [ ] Person: Emmy Noether — author, basis noether1918
- [⚠] Claim c1 [model]: for an isolated system, measured about a fixed point, the total angular momentum does not change with time — basis unverified
- [⚠] Claim c2 [theorem]: if the net external torque about a point is zero, the angular momentum about that point is constant, as a theorem of Newtonian mechanics resting on the third law — basis unverified
- [⚠] Claim c3 [theorem]: the moment of inertia is not a property of the body alone, so a skater who draws in her arms spins faster while the angular momentum holds — basis unverified
- [⚠] Claim c4 [theorem]: Kepler's second law, equal areas in equal times, is angular momentum conservation for a central force — basis unverified
- [⚠] Claim c5 [model]: a cloud collapsing under its own gravity flattens into a disk because it conserves its angular momentum — basis unverified
- [⚠] Claim c6 [empirical]: a falling cat has zero angular momentum about its centre of mass and lands on its feet by changing shape in sequence — basis unverified
- Gap: the attribution of the vector formulation to eighteenth-century rigid-body mechanics awaits a check against the sources the entry names and a check of the primary texts
- Gap: the claim that internal torques cancel needs a careful statement of the strong form of Newton’s third law, which the entry currently assumes
- Gap: no single date is recorded here: conservation of angular momentum appears geometrically in Newton's Principia and as Noether's 1918 theorem, and the entry claims neither as the first statement
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 201 Hamilton’s equations  (score 11)

- [ ] Date: 1833 — status attributed, basis hamilton1834
  - Note: 1833 is the presentation to the British Association; the basis is the 1834 paper
- [ ] Person: William Rowan Hamilton — author, basis hamilton1834
- [⚠] Person: Carl Gustav Jacob Jacobi — author, basis unverified
- [⚠] Claim c1 [theorem]: q dot equals the partial derivative of H with respect to p, and p dot equals minus the partial derivative of H with respect to q — basis unverified
- [⚠] Claim c2 [definition]: the Hamiltonian is defined by the Legendre transform p times q dot minus L, and equals the total energy when L is kinetic minus potential — basis unverified
- [⚠] Claim c3 [theorem]: phase space is the set of all possible states, and through each point of it passes exactly one trajectory — basis unverified
- [⚠] Claim c4 [theorem]: the flow preserves area, which is Liouville's theorem in its smallest instance — basis unverified
- [⚠] Claim c5 [theorem]: the motion stays on a level set of H, so energy conservation is a property of the flow — basis unverified
- [⚠] Claim c6 [model]: the Poisson bracket of two quantities becomes their commutator in quantum mechanics, and the Hamiltonian becomes the operator that generates time evolution — basis unverified
- Gap: the dating and title of Hamilton’s two papers await a check against the recorded works before the discovery section can be treated as final
- Gap: the attribution of the term symplectic to twentieth-century geometry needs a citable source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 213 Relativistic energy–momentum relation  (score 11)

- [ ] Date: 1905–1908 — status attributed, basis einstein1905c
- [ ] Person: Albert Einstein — author, basis einstein1905c
- [ ] Person: Hermann Minkowski — author, basis minkowski1909
- [⚠] Person: Paul Dirac — author, basis unverified
- [⚠] Claim c1 [theorem]: the total energy squared minus momentum squared times c squared equals mass squared times c to the fourth — basis unverified
- [⚠] Claim c2 [theorem]: energy and momentum form a four-vector whose invariant length is the mass, and a boost slides a point along a hyperbola — basis unverified
- [⚠] Claim c3 [definition]: mass is the invariant length of the energy-momentum four-vector — basis unverified
- [⚠] Claim c4 [theorem]: setting the mass to zero leaves energy equal to momentum times c, so a massless particle has one speed in every frame — basis unverified
- [⚠] Claim c5 [theorem]: the slope of the curve of energy against momentum is the particle's velocity — basis unverified
- Gap: the account of Dirac’s 1928 construction is a summary and needs a mathematical-physics review
- Gap: the claim that a neutrino is only approximately massless should be checked against current oscillation data
- Gap: the threshold discussion in the significance is qualitative and needs a worked collider example
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 215 Geodesic equation  (score 11)

- [ ] Date: 1913 — status attested, basis einsteingrossmann1913
- [⚠] Person: Christoffel — author, basis unverified
- [ ] Person: Albert Einstein — author, basis einsteingrossmann1913
- [ ] Person: Marcel Grossmann — author, basis einsteingrossmann1913
- [⚠] Claim c1 [definition]: a geodesic is the curve whose tangent is parallel-transported along itself, so the path never turns relative to the geometry it inhabits — basis unverified
- [⚠] Claim c2 [proof-sketch]: the Christoffel term cancels the piece that the second derivative picks up under a change of coordinates, so a vanishing left side means the same thing in every chart — basis unverified
- [⚠] Claim c3 [theorem]: contracting with the metric turns the equation into the Euler–Lagrange equation of the length functional, so the path of greatest proper time and the path of zero acceleration coincide — basis unverified
- [⚠] Claim c4 [theorem]: no mass appears in the equation, so a dust grain and a photon follow the same geodesics — basis unverified
- [⚠] Claim c5 [model]: slow motion in the Schwarzschild metric reduces to Newtonian free fall, giving 9.82 metres per second squared at the Earth's surface — basis unverified
- Gap: the reduction from the full geodesic equation to Newtonian motion is checked for radial motion only
- Gap: the Christoffel symbols for the two-sphere are quoted without showing every metric derivative
- Gap: the 1913 Einstein-Grossmann attribution and the 1938 Einstein-Infeld-Hoffmann argument need primary sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 225 Planck relation  (score 11)

- [ ] Date: 1900–1923 — status attributed, basis planck1900
- [ ] Person: Max Planck — author, basis planck1900
- [ ] Person: Albert Einstein — author, basis einstein1905a
- [⚠] Person: Robert Millikan — independent, basis unverified
- [⚠] Person: Arthur Compton — independent, basis unverified
- [⚠] Claim c1 [empirical]: the energy exchanged by a mode of frequency nu comes in whole multiples of h nu — basis unverified
- [⚠] Claim c2 [model]: the average energy of a mode populated thermally is h nu divided by e to the power h nu over k T, minus one — basis unverified
- [⚠] Claim c3 [definition]: since 2019 the Planck constant has been exact, at 6.62607015 times ten to the minus 34 joule seconds — basis unverified
- [⚠] Claim c4 [empirical]: the stopping potential in the photoelectric effect depends on frequency, not on intensity — basis unverified
- [⚠] Claim c5 [theorem]: one constant converts between the wave description and the particle description, giving energy equal to h bar omega and momentum equal to h bar k — basis unverified
- Gap: the move from Planck’s formal energy elements to Einstein’s light quanta needs primary-source checking
- Gap: the claim that Millikan’s photoelectric slope matched h needs its recorded source checked for the original papers
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 226 de Broglie wavelength  (score 11)

- [ ] Date: 1924–1937 — status attributed, basis debroglie1924
- [⚠] Secondary date: George Paget Thomson (1927) — basis unverified
- [ ] Person: Louis de Broglie — author, basis debroglie1924
- [ ] Person: Clinton Davisson — independent, basis davisson1927
- [ ] Person: Lester Germer — independent, basis davisson1927
- [⚠] Person: George Paget Thomson — independent, basis unverified
- [⚠] Claim c1 [theorem]: the wavelength associated with a particle of definite momentum is the Planck constant divided by that momentum — basis unverified
- [⚠] Claim c2 [theorem]: momentum generates spatial translations, so the wavelength is the period of the amplitude that describes the particle and not a wobble superposed on it — basis unverified
- [⚠] Claim c3 [theorem]: a wave on a circle closes on itself only if its wavelength divides the circumference a whole number of times, which turns the Bohr condition into a statement about a standing wave — basis unverified
- [⚠] Claim c4 [empirical]: electrons scattered from nickel show maxima at angles that match a wavelength near a tenth of a nanometre — basis unverified
- [⚠] Claim c5 [model]: for a slow particle the wavelength falls as the inverse square root of the kinetic energy, and the relativistic form shortens faster at high energy — basis unverified
- Gap: de Broglie’s 1924 thesis argument and Einstein’s endorsement need primary-source records
- Gap: the Davisson–Germer discovery route is often described as an accident and needs checking against the original papers
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 230 Heisenberg uncertainty principle  (score 11)

- [ ] Date: 1927–1929 — status attributed, basis heisenberg1927
- [ ] Person: Werner Heisenberg — author, basis heisenberg1927
- [ ] Person: Earle Kennard — independent, basis kennard1927
- [⚠] Person: Hermann Weyl — independent, basis unverified
- [⚠] Person: Howard Robertson — independent, basis unverified
- [⚠] Claim c1 [theorem]: the product of the standard deviations of position and momentum is at least the reduced Planck constant divided by two — basis unverified
- [⚠] Claim c2 [theorem]: for any two observables the product of their spreads is at least half the modulus of the expectation of their commutator — basis unverified
- [⚠] Claim c3 [theorem]: the Gaussian packet attains the bound, with a position spread of sigma and a momentum spread of h bar over two sigma — basis unverified
- [⚠] Claim c4 [theorem]: the energy-time relation is not the same statement, because time is a parameter rather than an operator, and its precise version is the Mandelstam-Tamm inequality — basis unverified
- [⚠] Claim c5 [model]: confining an electron to a tenth of a nanometre costs electronvolts, and the size of an atom is the compromise between that cost and the Coulomb attraction — basis unverified
- Gap: Heisenberg’s 1927 argument and the separate proofs by Kennard and Weyl need primary-source records
- Gap: the account of error–disturbance relations is compressed and needs a quantum-optics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 232 Pauli exclusion principle  (score 11)

- [ ] Date: 1924–1940 — status attributed, basis stoner1924
- [ ] Person: Wolfgang Pauli — author, basis pauli1925
- [ ] Person: Edmund Stoner — author, basis stoner1924
- [⚠] Person: Werner Heisenberg — author, basis unverified
- [⚠] Person: Paul Dirac — author, basis unverified
- [⚠] Claim c1 [definition]: the wavefunction of a system of identical fermions changes sign under every transposition of two labels — basis unverified
- [⚠] Claim c2 [theorem]: if two particles occupy the same one-particle state the antisymmetrised wavefunction vanishes everywhere, so no such state exists — basis unverified
- [⚠] Claim c3 [theorem]: a subshell of orbital quantum number l holds 2(2l+1) electrons and a shell of principal quantum number n holds at most 2n squared — basis unverified
- [⚠] Claim c4 [model]: the free electron gas gives copper a Fermi energy of 7.05 electronvolts, about 82000 kelvin, so the electron gas is degenerate at room temperature — basis unverified
- [⚠] Claim c5 [model]: degeneracy pressure supports a white dwarf against gravity, and the corresponding pressure of neutrons supports a neutron star — basis unverified
- Gap: the reproduction of the periodic table ignores the Madelung ordering rule, which needs its own treatment
- Gap: the stability-of-matter and white-dwarf claims need a mathematical-physics and astrophysics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 245 Partition function  (score 11)

- [ ] Date: 1900–1902 — status attributed, basis planck1900
- [ ] Person: Josiah Willard Gibbs — author, basis gibbs1902
- [ ] Person: Max Planck — author, basis planck1900
- [⚠] Person: Ludwig Boltzmann — author, basis unverified
- [⚠] Claim c1 [definition]: the partition function is the sum over microstates of e to the power minus beta times the energy of that state, with beta equal to one over Boltzmann's constant times temperature — basis unverified
- [⚠] Claim c2 [theorem]: the probability of a state is e to the power minus beta times its energy divided by the partition function, which is the normalising denominator — basis unverified
- [⚠] Claim c3 [theorem]: every equilibrium thermodynamic quantity is a derivative of the logarithm of the partition function, and the Helmholtz free energy is minus k T times that logarithm — basis unverified
- [⚠] Claim c4 [theorem]: the partition function is a Laplace transform of the density of states, turning a function of energy into a function of temperature — basis unverified
- [⚠] Claim c5 [theorem]: a phase transition appears as a non-analyticity of the logarithm of the partition function in the thermodynamic limit — basis unverified
- [⚠] Claim c6 [model]: for a dilute gas the single-particle sum is the volume divided by the cube of the thermal de Broglie wavelength, and differentiating its logarithm returns the ideal gas law — basis unverified
- Gap: the attribution of the letter Z and the term Zustandssumme to a particular author awaits a check against the recorded works
- Gap: the derivation assumes weak coupling to a reservoir and needs a reviewer’s note on that idealisation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 246 Gibbs free energy  (score 11)

- [ ] Date: 1870s — status attributed, basis gibbs1876
- [⚠] Secondary date: Hermann von Helmholtz (1880) — basis unverified
- [ ] Person: Josiah Willard Gibbs — author, basis gibbs1876
- [⚠] Person: Hermann von Helmholtz — independent, basis unverified
- [ ] Person: Gilbert N. Lewis — populariser, basis lewis1923
- [ ] Person: Merle Randall — populariser, basis lewis1923
- [⚠] Claim c1 [definition]: the Gibbs free energy equals the enthalpy minus temperature times the entropy — basis unverified
- [⚠] Claim c2 [theorem]: at constant temperature and pressure a spontaneous change has a negative change in free energy, equilibrium has zero, and a positive change does not happen — basis unverified
- [⚠] Claim c3 [theorem]: that criterion is the second law rewritten for a system held at fixed temperature and pressure, since minimising the free energy maximises the entropy of system plus surroundings — basis unverified
- [⚠] Claim c4 [theorem]: the standard free-energy change equals minus the gas constant times temperature times the logarithm of the equilibrium constant — basis unverified
- [⚠] Claim c5 [model]: the crossover between ice and water lies at the enthalpy of fusion divided by the entropy of fusion, 273.2 kelvin, within a tenth of a kelvin of the measured melting point — basis unverified
- Gap: the priority and publication details of Gibbs’s free-energy work and of Helmholtz’s parallel treatment have not yet been checked
- Gap: the thermochemical values for ice and for ATP hydrolysis are quoted from memory and need a source before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 255 Holographic principle  (score 11)

- [ ] Date: 1993–1995 — status attributed, basis thooft1993
- [⚠] Person: Jacob Bekenstein — author, basis unverified
- [⚠] Person: Stephen Hawking — author, basis unverified
- [ ] Person: Gerard 't Hooft — author, basis thooft1993
- [ ] Person: Leonard Susskind — author, basis susskind1995
- [⚠] Person: Raphael Bousso — author, basis unverified
- [ ] Claim c1 [conjecture]: the entropy of any region of space is bounded by Boltzmann's constant times the area of its boundary divided by four times the square of the Planck length — basis susskind1995
- [⚠] Claim c2 [theorem]: a black hole's entropy equals its horizon area divided by four Planck areas, which fixes the constant at one quarter — basis unverified
- [⚠] Claim c3 [proof-sketch]: the bound follows from a consistency argument, since packing more entropy than the black hole of the same radius would collapse the region and enlarge the horizon beyond it — basis unverified
- [⚠] Claim c4 [analogy]: the interior of a region is a projection of its boundary data, the way a three-dimensional image is encoded on a flat plate — basis unverified
- Gap: the principle is a conjecture in general; the entry argues for it from black-hole thermodynamics and does not present a proof
- Gap: the numerical examples were computed from the constants quoted and need independent checking in math review
- Gap: cosmological horizons, and the de Sitter case in particular, are named but not analysed
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 010 Infinite geometric series  (score 10)

- [ ] Date: 19th century — status attested, basis cauchy1821
- [⚠] Person: Zeno — author, basis unverified
- [ ] Person: Archimedes — author, basis archimedes250bce
- [⚠] Claim c1 [theorem]: one plus r plus r squared and so on equals one over one minus r when the absolute value of r is less than one — basis unverified
- [⚠] Claim c2 [theorem]: the manipulation that gives the sum presumes the sum exists, and at r equal to two it returns minus one for a sum of positive terms — basis unverified
- [⚠] Claim c3 [theorem]: multiplying the partial sum by r and subtracting leaves one minus r to the n, an identity that holds for every r and every n — basis unverified
- [⚠] Claim c4 [theorem]: the repeating decimal nought point nine recurring denotes the number one and not a number just below it — basis unverified
- [⚠] Claim c5 [theorem]: every recurring decimal is a rational number, and the converse follows from the pigeonhole principle applied to the remainders in long division — basis unverified
- Gap: the account of Archimedes’ quadrature is a summary and needs checking against a translation before the entry advances
- Gap: the attribution of the limit definition to nineteenth-century analysis awaits a check against the sources the entry names
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 012 Binomial theorem  (score 10)

- [ ] Date: early 11th century — status attributed, basis alkaraji1010
- [ ] Person: Al-Karaji — author, basis alkaraji1010
- [⚠] Person: Pascal — author, basis unverified
- [ ] Person: Newton — author, basis newton1669
- [⚠] Claim c1 [theorem]: x plus y to the n equals the sum over k of C of n and k times x to the n minus k times y to the k — basis unverified
- [⚠] Claim c2 [theorem]: each coefficient counts the ways to choose which factors supply y, so a statement about algebra is also a statement about subsets — basis unverified
- [⚠] Claim c3 [theorem]: the coefficient of x to the n minus k y to the k is the number of k-element subsets of an n-element set — basis unverified
- [⚠] Claim c4 [theorem]: setting x and y to one gives the sum of the coefficients as two to the n, the number of subsets — basis unverified
- [⚠] Claim c5 [theorem]: the probabilities of exactly k heads in n tosses sum to one, which is the theorem evaluated at p and one minus p — basis unverified
- Gap: the priority relations among the medieval Chinese, Persian and Arabic accounts of the coefficients await a check against the recorded works
- Gap: the combinatorial proof needs independent mathematical review before the entry can advance to math-review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 014 Fibonacci recurrence  (score 10)

- [ ] Date: 1202 — status attested, basis fibonacci1202
- [ ] Person: Fibonacci — author, basis fibonacci1202
- [ ] Person: Binet — author, basis binet1843
- [⚠] Person: de Moivre — author, basis unverified
- [⚠] Claim c1 [definition]: the nth Fibonacci number is the sum of the two preceding terms, with initial values zero and one — basis unverified
- [⚠] Claim c2 [theorem]: the pair of consecutive terms is the state, so a fixed linear map carries one pair to the next — basis unverified
- [⚠] Claim c3 [theorem]: the solutions form a two-dimensional vector space, and the roots of r squared equals r plus one control the growth — basis unverified
- [⚠] Claim c4 [theorem]: the nth term is the nearest integer to phi to the n over the square root of five — basis unverified
- [⚠] Claim c5 [theorem]: the number of ways to tile a strip of length n with squares and dominoes follows the same recurrence — basis unverified
- Gap: the priority question between the Liber Abaci and the Indian prosody tradition awaits a check against the recorded works
- Gap: the induction proofs of Cassini's identity and Binet's formula need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 016 Pigeonhole principle  (score 10)

- [ ] Date: 1830s — status attributed, basis rittaud2014
  - Note: the basis is a secondary history; the primary source for the Dirichlet application is not yet in the bibliography
- [  ] Secondary date: Jean Leurechon (1622) — basis rittaud2014
- [⚠] Person: Dirichlet — author, basis unverified
- [⚠] Claim c1 [theorem]: if n plus one objects are placed in n boxes, at least one box contains at least two objects — basis unverified
- [⚠] Claim c2 [theorem]: the general form concludes that some value is taken at least m plus one times when the set is larger than m times the number of boxes — basis unverified
- [⚠] Claim c3 [theorem]: among any five points placed in a unit square, two are at most nought point seven zero seven one apart — basis unverified
- [⚠] Claim c4 [theorem]: choosing n plus one integers from one to two n guarantees a coprime pair — basis unverified
- [⚠] Claim c5 [theorem]: if n objects are put in m boxes, some box contains at least the ceiling of n over m — basis unverified
- Gap: the attribution to Dirichlet and the dating of his approximation argument await a check against the sources the entry names
- Gap: the ceiling form and the Ramsey example need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 019 Fundamental theorem of algebra  (score 10)

- [ ] Date: 1799 — status attested, basis gauss1799
- [ ] Person: Girard — author, basis girard1629
- [⚠] Person: D’Alembert — independent, basis unverified
- [⚠] Person: Euler — independent, basis unverified
- [ ] Person: Gauss — author, basis gauss1799
- [⚠] Claim c1 [theorem]: every polynomial with complex coefficients and positive degree has at least one complex root — basis unverified
- [⚠] Claim c2 [theorem]: a degree n polynomial factors into n linear factors and has exactly n roots counted with multiplicity — basis unverified
- [⚠] Claim c3 [theorem]: the complex numbers are algebraically closed, so no polynomial equation forces a further number system — basis unverified
- [⚠] Claim c4 [proof-sketch]: the modulus of a nonconstant polynomial attains a minimum, and a nonzero minimum can always be improved, so the minimum is zero — basis unverified
- Gap: the Girard, d’Alembert, Euler and Gauss attributions await a check against the recorded works, including the status of the 1799 proof
- Gap: the analysis in the insight and demonstration needs review by a complex-analysis specialist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 021 Recurrence relations  (score 10)

- [ ] Date: 1202 — status attested, basis fibonacci1202
- [ ] Person: Fibonacci — author, basis fibonacci1202
- [ ] Person: Jacques Binet — author, basis binet1843
- [⚠] Person: de Moivre — independent, basis unverified
- [⚠] Claim c1 [theorem]: a recurrence of fixed order together with that many initial values determines exactly one sequence — basis unverified
- [⚠] Claim c2 [theorem]: a linear recurrence with constant coefficients is solved by powers of the roots of its characteristic equation — basis unverified
- [⚠] Claim c3 [theorem]: the Fibonacci numbers have a closed form, phi to the n minus psi to the n over the square root of five — basis unverified
- [⚠] Claim c4 [model]: a merge sort that halves its input obeys a cost recurrence whose solution grows as n log n — basis unverified
- [⚠] Claim c5 [empirical]: a nonlinear recurrence can produce chaotic orbits, and no closed form need exist — basis unverified
- Gap: the Liber Abaci, Indian prosody and Binet attributions await a check against the recorded works
- Gap: the merge-sort cost model should be checked against a standard algorithms reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 022 Generating functions  (score 10)

- [ ] Date: 1748 — status attested, basis euler1748
- [ ] Person: Leonhard Euler — author, basis euler1748
- [ ] Person: Laplace — author, basis laplace1812
- [⚠] Person: Flajolet — author, basis unverified
- [⚠] Person: Sedgewick — author, basis unverified
- [⚠] Claim c1 [definition]: a generating function stores a sequence in the coefficients of a formal power series — basis unverified
- [⚠] Claim c2 [theorem]: multiplying two series convolves their coefficient sequences — basis unverified
- [⚠] Claim c3 [theorem]: a construction that assembles an object from independent parts translates into an algebraic equation for the generating function — basis unverified
- [⚠] Claim c4 [empirical]: the partition generating function has one hundred ninety million five hundred sixty-nine thousand two hundred ninety-two as its coefficient at one hundred — basis unverified
- Gap: the Euler, Laplace and Flajolet–Sedgewick attributions await a check against the recorded works, including the 1748 and 1812 publication details
- Gap: the partition asymptotic and the value of p of 100 should be checked against a reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 025 Vandermonde’s identity  (score 10)

- [ ] Date: 1772 — status attributed, basis boyer2011
  - Note: the basis is a secondary history; the primary source for the 1772 memoir is not yet in the bibliography
- [  ] Secondary date: Zhu Shijie (1303) — basis zhu1303
- [⚠] Person: Alexandre-Théophile Vandermonde — author, basis unverified
- [ ] Person: Zhu Shijie — independent, basis zhu1303
- [⚠] Claim c1 [theorem]: choosing r objects from two pools equals the sum over k of choosing k from one pool and r minus k from the other — basis unverified
- [⚠] Claim c2 [theorem]: the binomial coefficients of a sum are the convolution of the binomial coefficients of the parts — basis unverified
- [⚠] Claim c3 [theorem]: the identity survives for exponents that are not whole numbers — basis unverified
- [⚠] Claim c4 [theorem]: setting one pool to a single item reduces the identity to Pascal's rule for building the triangle — basis unverified
- [⚠] Claim c5 [model]: the identity makes the hypergeometric distribution a distribution, because its probabilities sum to one — basis unverified
- Gap: the Zhu Shijie attribution and the 1772 Vandermonde memoir need primary-source checking
- Gap: the extension to complex parameters is asserted and not proved
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 027 Burnside’s lemma  (score 10)

- [ ] Date: 1897 — status attributed, basis burnside1897
- [⚠] Secondary date: Cauchy (1840) — basis unverified
- [  ] Secondary date: Frobenius (None) — basis frobenius1887
- [ ] Person: Burnside — author, basis burnside1897
- [ ] Person: Frobenius — independent, basis frobenius1887
- [⚠] Person: Cauchy — independent, basis unverified
- [⚠] Claim c1 [theorem]: the number of orbits equals the average, over the group, of the number of objects each element fixes — basis unverified
- [⚠] Claim c2 [theorem]: counting the pairs of a group element and an object it fixes by elements and by orbits gives the same total — basis unverified
- [⚠] Claim c3 [definition]: an orbit is the set of objects that the group carries one object into, and the orbits partition the set — basis unverified
- [⚠] Claim c4 [empirical]: a cube with three colours has fifty-seven genuinely different colourings once rotations are identified — basis unverified
- Gap: the Burnside, Frobenius and Cauchy attributions need primary-source checking
- Gap: the conjugation action that yields the class count is described but not worked through
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 031 Probabilistic method  (score 10)

- [ ] Date: 1947 — status attested, basis erdos1947
- [  ] Secondary date: Shannon (1948) — basis shannon1948
- [ ] Person: Shannon — independent, basis shannon1948
- [ ] Person: Erdős — author, basis erdos1947
- [⚠] Person: Lovász — independent, basis unverified
- [⚠] Claim c1 [theorem]: if a random object has positive probability of possessing a property, then some object possesses it — basis unverified
- [⚠] Claim c2 [theorem]: the probability of a union of events is at most the sum of their separate probabilities — basis unverified
- [⚠] Claim c3 [theorem]: a counting variable with expectation below one is zero for some candidate — basis unverified
- [⚠] Claim c4 [theorem]: a random two-colouring gives lower bounds for Ramsey numbers that grow exponentially — basis unverified
- Gap: the priority between Shannon’s random-coding argument and Erdős’s 1947 application awaits a check against the recorded works before it can be stated as settled
- Gap: the asymptotic bound is derived in outline and needs a proof check by a combinatorialist
- Gap: the date and attribution of the local lemma need verification against the published record
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 032 Four-colour theorem  (score 10)

- [ ] Date: 1976 — status attested, basis appel1976
- [⚠] Secondary date: Francis Guthrie (1852) — basis unverified
- [⚠] Person: Francis Guthrie — author, basis unverified
- [ ] Person: Kenneth Appel — author, basis appel1976
- [ ] Person: Wolfgang Haken — author, basis appel1976
- [⚠] Claim c1 [theorem]: every finite planar map can be coloured with four colours so that regions sharing a boundary segment receive different colours — basis unverified
- [⚠] Claim c2 [theorem]: four colours are sometimes necessary, because the complete graph on four vertices needs four — basis unverified
- [⚠] Claim c3 [theorem]: a smallest counterexample can be taken to be a triangulation, whose average vertex degree is less than six — basis unverified
- [⚠] Claim c4 [proof-sketch]: discharging distributes a charge over vertices and faces to force one of a finite list of reducible patterns — basis unverified
- Gap: checked historical sources and formal-verification literature have not yet been checked; the authorised pilot changes entries only
- Gap: an independent combinatorics review is required for the proof outline
- Gap: the display-equation descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 035 Law of sines  (score 10)

- [ ] Date: 13th century — status attributed, basis tusi1260
- [ ] Person: Nasir al-Din al-Tusi — author, basis tusi1260
- [ ] Person: Regiomontanus — author, basis regiomontanus1533
- [⚠] Person: Ptolemy — author, basis unverified
- [⚠] Claim c1 [theorem]: each side divided by the sine of its opposite angle takes the same value for all three sides — basis unverified
- [⚠] Claim c2 [theorem]: the common value of the three ratios is twice the radius of the circumscribed circle — basis unverified
- [⚠] Claim c3 [theorem]: when one angle is right the side opposite it is a diameter of the circumcircle — basis unverified
- [⚠] Claim c4 [theorem]: a side and its opposite angle determine the circumcircle, so one measured length and a chain of angles fix every other length — basis unverified
- [⚠] Claim c5 [theorem]: two sides and an angle opposite one of them can yield two different triangles — basis unverified
- Gap: the attributions to Nasir al-Din al-Tusi and the printing history of De triangulis need primary-source checking
- Gap: the two-solution example should be checked independently before the entry leaves draft
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 041 Angle-addition formulas  (score 10)

- [ ] Date: 18th century — status attributed, basis boyer2011
- [  ] Secondary date: Ptolemy (100) — basis ptolemy1984
- [ ] Person: Ptolemy — author, basis ptolemy1984
- [⚠] Claim c1 [theorem]: the cosine of a sum equals the product of the cosines minus the product of the sines — basis unverified
- [⚠] Claim c2 [theorem]: adding two angles is composing two rotations, and the formula is the visible arithmetic of that composition — basis unverified
- [⚠] Claim c3 [theorem]: rearranged, the formula turns the product of two cosines into half the sum of the cosine of the difference and the cosine of the sum — basis unverified
- [⚠] Claim c4 [theorem]: setting one angle equal to the other gives the double-angle formulas, and setting the second to its negative gives the Pythagorean identity — basis unverified
- [⚠] Claim c5 [theorem]: a combination of a cosine and a sine at one frequency rewrites as a single sinusoid whose amplitude is the square root of the sum of squares — basis unverified
- Gap: the route from chord tables to the modern function form needs a historian's check before the discovery section leaves draft
- Gap: the attribution of the first published sine and cosine addition rules is deliberately left vague and awaits a check against the sources the entry names
- Gap: the claim about amplitude-modulation sidebands should be confirmed against a radio-engineering source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 044 Menelaus’ theorem  (score 10)

- [ ] Date: 1st century — status attributed, basis menelaus1758
- [ ] Person: Menelaus of Alexandria — author, basis menelaus1758
- [⚠] Claim c1 [theorem]: for any line meeting the three sidelines of a triangle, the product of the three directed ratios equals minus one — basis unverified
- [⚠] Claim c2 [theorem]: no straight line cuts all three sides of a triangle from within, so exactly one crossing lies on an extension — basis unverified
- [⚠] Claim c3 [proof-sketch]: a ratio of lengths along a side equals a ratio of distances from the vertices to the line, so the three ratios telescope — basis unverified
- [⚠] Claim c4 [theorem]: the spherical form returns one arc of a spherical triangle from four others — basis unverified
- [⚠] Claim c5 [theorem]: three points are collinear exactly when a signed area vanishes, which is how a program tests collinearity — basis unverified
- Gap: the relation between the planar and spherical forms in Menelaus's own text needs a source checked against the Greek or Arabic tradition
- Gap: the sign convention used for directed ratios should be reviewed by a geometer
- Gap: the computational statement about determinant tests is asserted in outline and needs a reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 046 Descartes’ circle theorem  (score 10)

- [ ] Date: 1643 — status attributed, basis descartes1643
- [  ] Secondary date: Frederick Soddy (1936) — basis soddy1936
- [ ] Person: René Descartes — author, basis descartes1643
- [ ] Person: Frederick Soddy — independent, basis soddy1936
- [⚠] Claim c1 [theorem]: the square of the sum of four signed curvatures equals twice the sum of their squares — basis unverified
- [⚠] Claim c2 [theorem]: given three tangent circles the fourth curvature is a root of a quadratic, so at most two circles touch all three — basis unverified
- [⚠] Claim c3 [proof-sketch]: the condition is symmetric and homogeneous of degree two, and one configuration of two lines and two equal circles fixes the constant at two — basis unverified
- [⚠] Claim c4 [theorem]: replacing one curvature by the other root generates further circles, and an integer quadruple stays integral — basis unverified
- [⚠] Claim c5 [theorem]: in three dimensions the same argument gives the square of the sum of five curvatures equal to three times the sum of their squares — basis unverified
- [⚠] Claim c6 [theorem]: every planar graph is the tangency graph of some circle packing — basis unverified
- Gap: the attribution to Descartes’ 1643 correspondence and the priority of the later restatements need checking against primary sources
- Gap: the sphere-packing and integer-curvature claims need an independent number-theory review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 047 Euler line  (score 10)

- [ ] Date: 1760s — status attributed, basis euler1767
- [ ] Person: Leonhard Euler — author, basis euler1767
- [ ] Person: Feuerbach — author, basis feuerbach1822
- [⚠] Person: Kimberling — editor, basis unverified
- [⚠] Claim c1 [theorem]: for every triangle that is not equilateral, the circumcentre, the centroid, the nine-point centre and the orthocentre lie on one straight line — basis unverified
- [⚠] Claim c2 [theorem]: the centroid is one third of the way from the circumcentre to the orthocentre, and the nine-point centre is the midpoint of that segment — basis unverified
- [⚠] Claim c3 [theorem]: with the origin at the circumcentre, the sum of the three vertex vectors is the orthocentre — basis unverified
- [⚠] Claim c4 [theorem]: the nine-point circle has radius half the circumradius and passes through the side midpoints, the feet of the altitudes and the midpoints of the segments from each vertex to the orthocentre — basis unverified
- [⚠] Claim c5 [theorem]: the circumcentre, the centroid and the orthocentre carry only two independent pieces of information between them — basis unverified
- Gap: the date and place of Euler’s publication, and the attribution of the nine-point circle, need checking against primary sources
- Gap: the parallel drawn between the vector argument and the modern catalogue of triangle centres needs an independent check before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 057 Change of variables and Jacobians  (score 10)

- [ ] Date: 1841 — status attested, basis jacobi1841
- [ ] Person: Carl Gustav Jacob Jacobi — author, basis jacobi1841
- [⚠] Person: Euler — populariser, basis unverified
- [⚠] Claim c1 [theorem]: a change of coordinates scales the volume element by the absolute determinant of the derivative matrix — basis unverified
- [⚠] Claim c2 [theorem]: the Jacobian determinant of polar coordinates is the radius — basis unverified
- [⚠] Claim c3 [theorem]: the determinant is the right factor because volume scales multiplicatively and determinants multiply — basis unverified
- [⚠] Claim c4 [theorem]: densities transform by the inverse Jacobian determinant because probability mass is conserved — basis unverified
- [⚠] Claim c5 [empirical]: a linear map of determinant five sends the unit square to a parallelogram of area five — basis unverified
- Gap: the date of Jacobi’s memoir on functional determinants and the earlier use of substitutions in Euler’s calculus texts await a check against the recorded works
- Gap: the claim that the absolute value records orientation needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 059 Riemann integral  (score 10)

- [ ] Date: 1854 — status attributed, basis riemann1867
  - Note: 1854 is the lecture; the basis is the posthumous 1867 publication
- [ ] Person: Riemann — author, basis riemann1867
- [⚠] Person: Cauchy — author, basis unverified
- [ ] Person: Darboux — author, basis darboux1875
- [⚠] Claim c1 [definition]: the integral is the limit of sums over partitions, the same for every fine enough partition and every choice of sample points — basis unverified
- [⚠] Claim c2 [theorem]: a bounded function is integrable exactly when the gap between the upper and lower sums can be made arbitrarily small — basis unverified
- [⚠] Claim c3 [theorem]: continuity is not required, since a function may jump at many points and remain integrable — basis unverified
- [⚠] Claim c4 [theorem]: the function that is one on the rationals and zero elsewhere has no Riemann integral — basis unverified
- [⚠] Claim c5 [theorem]: Riemann integrable functions are not closed under pointwise limits — basis unverified
- Gap: the dates of Cauchy’s 1823 Résumé, Riemann’s 1854 lecture and its 1867 publication, and Darboux’s 1875 memoir await a check against the recorded works
- Gap: the claim that Riemann integrability is not closed under pointwise limits needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 061 Dominated convergence theorem  (score 10)

- [ ] Date: 1902–1906 — status attributed, basis lebesgue1902
- [ ] Person: Henri Lebesgue — author, basis lebesgue1902
- [ ] Person: Pierre Fatou — author, basis fatou1906
- [⚠] Claim c1 [theorem]: if a sequence converges pointwise and every term is bounded by one fixed integrable function, the integrals converge to the integral of the limit — basis unverified
- [⚠] Claim c2 [proof-sketch]: the proof applies Fatou's lemma to twice the dominating function minus the absolute difference — basis unverified
- [⚠] Claim c3 [theorem]: the hypotheses cannot be dropped, since a spike of height n and width one over n has integral one and limit zero — basis unverified
- [⚠] Claim c4 [theorem]: the conclusion is stronger than the display, because the integrals of the absolute differences tend to zero — basis unverified
- [⚠] Claim c5 [empirical]: the integral from zero to one of one plus x over n to the n, times e to the power minus two x, converges to one minus one over e — basis unverified
- Gap: the attribution of the theorem to Lebesgue and the date of Fatou’s lemma need primary sources before this history can be published
- Gap: the Fatou argument in the body needs an independent real-analysis review before it is treated as a proof
- Gap: the claim that uniform integrability is the standard martingale hypothesis needs a probability source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 063 Stirling’s approximation  (score 10)

- [ ] Date: 1730 — status attested, basis stirling1730
- [  ] Secondary date: De Moivre (1730) — basis demoivre1730
- [ ] Person: James Stirling — author, basis stirling1730
- [ ] Person: Abraham De Moivre — independent, basis demoivre1730
- [⚠] Claim c1 [theorem]: n factorial is asymptotic to the square root of two pi n times n over e to the n — basis unverified
- [⚠] Claim c2 [definition]: asymptotic equivalence means the ratio tends to one, not that the difference is small — basis unverified
- [⚠] Claim c3 [proof-sketch]: the logarithm of the factorial is a Riemann sum for the integral of the logarithm, and the correction supplies the square root of n — basis unverified
- [⚠] Claim c4 [proof-sketch]: the constant is fixed by Wallis's product, not by the summation — basis unverified
- [⚠] Claim c5 [empirical]: at n equal to sixty the formula is wrong by one part in seven hundred and twenty — basis unverified
- Gap: the dates and publication details of De Moivre’s and Stirling’s treatises need primary sources before the priority discussion can be published
- Gap: the claim that the constant cannot be reached by Euler–Maclaurin is stated as a sketch and needs a review by an analyst
- Gap: the entropy connection states the multinomial-to-entropy step without deriving the normalisation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 074 Cauchy integral formula  (score 10)

- [ ] Date: 1830s — status attributed, basis cauchy1831
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1831
- [⚠] Claim c1 [theorem]: the value of an analytic function at a point equals one over two pi i times the integral of f of z over z minus a around a contour enclosing the point — basis unverified
- [⚠] Claim c2 [theorem]: the value at the centre of a circle is the average of the values on the circle — basis unverified
- [⚠] Claim c3 [theorem]: an analytic function cannot have a strict maximum of its modulus in the interior of its domain unless it is constant — basis unverified
- [⚠] Claim c4 [theorem]: an analytic function equals its Taylor series, with radius of convergence at least the distance to the nearest singularity — basis unverified
- [⚠] Claim c5 [theorem]: the n-th derivative is n factorial over two pi i times the integral of f over z minus a to the power n plus one — basis unverified
- Gap: the Taylor expansion is described rather than derived term by term
- Gap: the differentiation-under-the-integral step needs a formal justification that the entry only sketches
- Gap: the history of the mean value reading needs a source check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 076 Residue theorem  (score 10)

- [ ] Date: 1820s–1830s — status attributed, basis cauchy1826
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1826
- [⚠] Claim c1 [theorem]: the integral of a function around a closed contour equals two pi i times the sum of its residues at the singularities inside — basis unverified
- [⚠] Claim c2 [theorem]: for a simple pole the residue is found by multiplying by z minus a and taking the limit — basis unverified
- [⚠] Claim c3 [theorem]: only the coefficient of the reciprocal power survives integration around a loop — basis unverified
- [⚠] Claim c4 [analogy]: the contour integral counts the total strength of the singularities enclosed, as the flux of a field counts the charge inside — basis unverified
- [⚠] Claim c5 [theorem]: real integrals with no elementary antiderivative can be evaluated by closing a contour and adding residues — basis unverified
- Gap: the Laurent expansion is used without being derived from the integral formula
- Gap: the deformation argument is described geometrically and needs a formal proof for contours that wind more than once
- Gap: the residue formula for a pole of order m is stated without proof
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 082 Fermat’s little theorem  (score 10)

- [ ] Date: 1640–1736 — status attested, basis fermat1640
- [ ] Person: Pierre de Fermat — author, basis fermat1640
- [ ] Person: Leonhard Euler — author, basis euler1736
- [⚠] Person: Gottfried Wilhelm Leibniz — independent, basis unverified
- [⚠] Claim c1 [theorem]: if p is prime and does not divide a, then a to the power p minus one is congruent to one modulo p — basis unverified
- [⚠] Claim c2 [theorem]: the unrestricted form says a to the power p is congruent to a modulo p for every integer a — basis unverified
- [⚠] Claim c3 [theorem]: the order of a modulo p divides p minus one, so the theorem supplies a ceiling and not the exact period — basis unverified
- [⚠] Claim c4 [proof-sketch]: multiplication by a permutes the nonzero residues, and cancelling their product gives the theorem — basis unverified
- [⚠] Claim c5 [theorem]: the converse fails, since 341 is composite and yet two to the 340 is congruent to one modulo 341 — basis unverified
- Gap: Fermat’s 1640 letter to Frénicle de Bessy and Euler’s 1736 proof await a check against the recorded works before the priority account can stand
- Gap: the claims that 341 is the smallest base-2 pseudoprime and that 561 is the smallest Carmichael number need a checked source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 083 Euler’s theorem  (score 10)

- [ ] Date: 1760s — status attested, basis euler1763
- [ ] Person: Leonhard Euler — author, basis euler1763
- [⚠] Person: Joseph-Louis Lagrange — author, basis unverified
- [⚠] Claim c1 [theorem]: if a is coprime to n then a to the power phi of n is congruent to one modulo n — basis unverified
- [⚠] Claim c2 [definition]: phi of n counts the integers from one to n that are coprime to n — basis unverified
- [⚠] Claim c3 [theorem]: the units modulo n form a group of order phi of n, and raising any unit to that power acts as the identity — basis unverified
- [⚠] Claim c4 [theorem]: the exponent that works for every unit can be smaller than phi of n, and the least such exponent divides it — basis unverified
- [⚠] Claim c5 [model]: RSA is built on the theorem, since the private exponent inverts the public one modulo phi of n — basis unverified
- Gap: Euler’s papers of the 1760s on the totient await a check against the recorded works before the dating is kept
- Gap: the claim that some RSA implementations use the Carmichael exponent rather than phi needs a standards reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 086 Quadratic reciprocity  (score 10)

- [ ] Date: 1785–1801 — status attested, basis legendre1785
- [  ] Secondary date: Carl Friedrich Gauss (1796) — basis gauss1801
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Adrien-Marie Legendre — author, basis legendre1785
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [⚠] Claim c1 [theorem]: for distinct odd primes p and q, the Legendre symbol of p over q times the symbol of q over p equals minus one to the power p minus one times q minus one over four — basis unverified
- [⚠] Claim c2 [theorem]: the sign is plus one unless both primes are three modulo four — basis unverified
- [⚠] Claim c3 [theorem]: minus one is a square exactly when p is one modulo four, and two is a square exactly when p is plus or minus one modulo eight — basis unverified
- [⚠] Claim c4 [theorem]: the Legendre symbol of a over p is congruent to a to the power p minus one over two modulo p — basis unverified
- [⚠] Claim c5 [proof-sketch]: the proof is a double count of lattice points below the diagonal, whose total is p minus one times q minus one over four — basis unverified
- Gap: the dates of Legendre’s 1785 statement and Gauss’s 1796 proof await a check against the recorded works
- Gap: the count of Gauss’s published proofs is usually given as six and should be checked against the collected works
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 089 Dirichlet’s theorem  (score 10)

- [ ] Date: 1837 — status attested, basis dirichlet1837
- [ ] Person: Peter Gustav Lejeune Dirichlet — author, basis dirichlet1837
- [⚠] Claim c1 [theorem]: for every modulus d and every a coprime to d, the progression a, a plus d, a plus two d contains infinitely many primes — basis unverified
- [⚠] Claim c2 [theorem]: the hypothesis is exact, since if a and d share a factor then at most one term of the progression can be prime — basis unverified
- [⚠] Claim c3 [theorem]: each of the phi of d admissible classes carries the same Dirichlet density, one over phi of d — basis unverified
- [⚠] Claim c4 [proof-sketch]: the proof isolates a residue class by averaging Dirichlet characters, and turns on the series at one being nonzero for every non-principal character — basis unverified
- [⚠] Claim c5 [empirical]: up to one million the counts are 39175 in one class and 39322 in the other, an empirical lead and not a theorem — basis unverified
- Gap: the 1837 date and the description of Dirichlet’s introduction of characters rest on secondary sources not yet recorded in research/references.bib
- Gap: the statement that the case of modulus four can be settled elementarily needs checking against a standard textbook treatment
- Gap: the prime counts modulo four at each range should be recomputed independently of the script used here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 090 Euler product for the zeta function  (score 10)

- [ ] Date: 1737 — status attested, basis euler1737
- [  ] Secondary date: Bernhard Riemann (1859) — basis riemann1859
- [ ] Person: Leonhard Euler — author, basis euler1737
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [⚠] Claim c1 [theorem]: the sum over the positive integers of n to the power minus s equals the product over primes of one minus p to the power minus s, raised to the power minus one — basis unverified
- [⚠] Claim c2 [theorem]: the identity is exact rather than approximate, and absolute convergence makes the order of the factors irrelevant — basis unverified
- [⚠] Claim c3 [proof-sketch]: unique factorisation makes each positive integer contribute exactly one term, which is the whole proof — basis unverified
- [⚠] Claim c4 [theorem]: at s equal to one both sides diverge, so the sum of the reciprocals of the primes diverges — basis unverified
- [⚠] Claim c5 [empirical]: the product over primes below one hundred at s equal to two is 1.641945, against 1.644934 for the full sum — basis unverified
- Gap: the 1737 publication date and the description of Euler’s use of the identity rest on secondary sources not yet recorded in research/references.bib
- Gap: the numerical values for the partial product and for the sum of reciprocal primes should be recomputed independently of the script used here
- Gap: the appeal to Mertens’ theorem and its constant needs its recorded source checked before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 097 Gaussian elimination  (score 10)

- [ ] Date: 1st century — status disputed, basis ninechapters100
- [  ] Secondary date: Carl Friedrich Gauss (1809) — basis gauss1809
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1809
- [⚠] Person: J. H. Wilkinson — author, basis unverified
- [⚠] Claim c1 [theorem]: any matrix over a field can be reduced to row echelon form by finitely many elementary row operations — basis unverified
- [⚠] Claim c2 [theorem]: each row operation is reversible, so the solution set is unchanged at every step — basis unverified
- [⚠] Claim c3 [theorem]: the number of pivots is the rank, and every legal sequence of operations produces that same number — basis unverified
- [⚠] Claim c4 [theorem]: a column without a pivot leaves its unknown free, so the general solution carries a parameter for it — basis unverified
- [⚠] Claim c5 [theorem]: the pivots multiply to the determinant of the matrix, up to a sign for each row exchange — basis unverified
- Gap: the dating and content of the fang cheng chapter need checking against a scholarly edition of the Nine Chapters
- Gap: the naming history of Gaussian and Gauss–Jordan elimination awaits a check against the recorded works before it can be treated as settled
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
- Gap: the attribution of the axiomatic definition to Grassmann, Peano and their successors needs primary-source checking
- Gap: the Hamel basis example needs its recorded source checked before it is treated as settled
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 101 Cramer’s rule  (score 10)

- [ ] Date: 1750 — status attributed, basis cramer1750
- [  ] Secondary date: Colin Maclaurin (1748) — basis maclaurin1748
- [ ] Person: Gabriel Cramer — author, basis cramer1750
- [ ] Person: Colin Maclaurin — independent, basis maclaurin1748
- [⚠] Claim c1 [theorem]: each unknown of a square system is the ratio of two determinants, with the i-th column of the coefficient matrix replaced by the right-hand side — basis unverified
- [⚠] Claim c2 [theorem]: when the determinant is zero the quotient is undefined, and the system has either no solution or infinitely many — basis unverified
- [⚠] Claim c3 [proof-sketch]: the rule follows from linearity of the determinant in the replaced column, since every other term has two equal columns — basis unverified
- [⚠] Claim c4 [theorem]: each quotient is a ratio of volumes, comparing a parallelepiped with one edge replaced by the right-hand side — basis unverified
- [⚠] Claim c5 [model]: for twenty unknowns the rule needs twenty-one determinants of order twenty, a factorial cost against a cubic cost for elimination — basis unverified
- Gap: the priority question between Cramer and Maclaurin awaits a check against the recorded works for both treatises before it can advance
- Gap: the cost comparison with elimination should be checked against a numerical linear algebra reference
- Gap: the finite-field remark in the significance section needs a review by an algebraist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 105 LU decomposition  (score 10)

- [ ] Date: 1948 — status attributed, basis turing1948
- [ ] Person: Alan Turing — author, basis turing1948
- [⚠] Person: Myrick Doolittle — author, basis unverified
- [ ] Person: Prescott Crout — author, basis crout1941
- [⚠] Claim c1 [theorem]: a square matrix factors as a unit lower triangular matrix times an upper triangular matrix when every leading principal minor is nonzero — basis unverified
- [⚠] Claim c2 [theorem]: when a pivot vanishes a permutation is required, and the identity becomes P A equals L U — basis unverified
- [⚠] Claim c3 [definition]: the entries of L below the diagonal are the multipliers that elimination discarded — basis unverified
- [⚠] Claim c4 [theorem]: solving splits into a forward substitution in L and a back substitution in U, each about n squared operations — basis unverified
- [⚠] Claim c5 [theorem]: the determinant is the product of the diagonal entries of U, with a sign change for each row exchange — basis unverified
- Gap: the attribution to Turing in 1948 and the Doolittle and Crout variants await a check against the recorded works
- Gap: the leading-principal-minor condition for existence needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 108 Singular value decomposition  (score 10)

- [ ] Date: 19th century — status attributed, basis beltrami1873
- [ ] Person: Eugenio Beltrami — author, basis beltrami1873
- [⚠] Person: Camille Jordan — author, basis unverified
- [⚠] Claim c1 [theorem]: every matrix factors as U Sigma V star, with orthogonal or unitary factors and a diagonal matrix of non-negative singular values — basis unverified
- [⚠] Claim c2 [definition]: a singular value is the amount by which the map stretches one specially chosen perpendicular direction — basis unverified
- [⚠] Claim c3 [theorem]: the number of nonzero singular values is the rank of the matrix — basis unverified
- [⚠] Claim c4 [proof-sketch]: the decomposition follows from the spectral theorem applied to A star A, whose eigenvalues are the squared singular values — basis unverified
- [⚠] Claim c5 [theorem]: keeping the k largest singular values gives the best rank-k approximation in the spectral and Frobenius norms — basis unverified
- Gap: historical sources for the nineteenth-century and modern formulations have not yet been checked
- Gap: an independent linear-algebra review is required for the complex-case conventions and proof sketch
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 110 Matrix exponential  (score 10)

- [ ] Date: 19th century — status attributed, basis lie1888
- [ ] Person: Sophus Lie — author, basis lie1888
- [ ] Person: Cleve Moler — author, basis moler1978
- [ ] Person: Charles Van Loan — author, basis moler1978
- [⚠] Claim c1 [definition]: the exponential of A t is the sum over n of A t to the power n divided by n factorial, with the zero-th power the identity — basis unverified
- [⚠] Claim c2 [theorem]: the series converges for every matrix and every value of the parameter, absolutely and uniformly on bounded intervals — basis unverified
- [⚠] Claim c3 [theorem]: the exponential solves the linear system x dot equals A x, and uniqueness makes it the only solution for a given state — basis unverified
- [⚠] Claim c4 [theorem]: the family satisfies the exponential at s times the exponential at t equals the exponential at s plus t, since the two matrices commute — basis unverified
- [⚠] Claim c5 [theorem]: the determinant of the exponential is e to the power t times the trace, so volume changes at one rate fixed by the trace — basis unverified
- [⚠] Claim c6 [theorem]: the additive rule fails when the matrices do not commute, and the discrepancy is measured by commutators — basis unverified
- Gap: the priority history of the exponential in Lie theory awaits a check against the recorded works
- Gap: the account of scaling and squaring, and the claim about which methods fail, need independent numerical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 111 Cayley–Hamilton theorem  (score 10)

- [ ] Date: 1858–1878 — status attributed, basis cayley1858
- [ ] Person: Arthur Cayley — author, basis cayley1858
- [⚠] Person: William Rowan Hamilton — author, basis unverified
- [ ] Person: Ferdinand Georg Frobenius — author, basis frobenius1878
- [⚠] Claim c1 [theorem]: the characteristic polynomial of a matrix, evaluated at the matrix, is the zero matrix — basis unverified
- [⚠] Claim c2 [theorem]: the theorem is a statement about dimension, since the powers of the matrix must become dependent — basis unverified
- [⚠] Claim c3 [proof-sketch]: the adjugate identity with matrix coefficients, comparing coefficients of lambda, gives the proof — basis unverified
- [⚠] Claim c4 [theorem]: every higher power of the matrix reduces to a combination of the first n powers — basis unverified
- [⚠] Claim c5 [theorem]: the minimal polynomial divides the characteristic polynomial — basis unverified
- Gap: Cayley’s 1858 statement and Frobenius’s 1878 proof need primary-source checks
- Gap: the adjugate proof sketch needs independent mathematical review, especially the coefficient comparison
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 113 Group axioms  (score 10)

- [ ] Date: 1854 — status attributed, basis cayley1854
- [ ] Person: Cayley — author, basis cayley1854
- [ ] Person: von Dyck — author, basis dyck1882
- [⚠] Person: Weber — author, basis unverified
- [⚠] Person: Huntington — author, basis unverified
- [⚠] Claim c1 [definition]: A group is a set with a binary operation that is closed, associative, has an identity element, and gives every element an inverse — basis unverified
- [⚠] Claim c2 [theorem]: For a fixed element a, the map sending x to a times x is a bijection of the group — basis unverified
- [⚠] Claim c3 [theorem]: The four clauses are not independent as written, since a left identity and left inverses already deliver the two-sided versions — basis unverified
- [⚠] Claim c4 [theorem]: The eight symbols of the quaternion group satisfy the axioms, and their multiplication is not commutative — basis unverified
- Gap: the four clauses are shown not to be independent, but a separate independence proof for each clause is not given
- Gap: the Cayley, von Dyck, Weber and Huntington attributions need checking against primary sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 118 Sylow theorems  (score 10)

- [ ] Date: 1872 — status attributed, basis sylow1872
- [ ] Person: Sylow — author, basis sylow1872
- [⚠] Person: Frobenius — author, basis unverified
- [ ] Person: Wielandt — populariser, basis wielandt1959
- [⚠] Claim c1 [theorem]: If a prime power divides the order of a finite group exactly, the group has a subgroup of that order — basis unverified
- [⚠] Claim c2 [theorem]: Any two Sylow p-subgroups are conjugate — basis unverified
- [⚠] Claim c3 [theorem]: The number of Sylow p-subgroups is congruent to one modulo p and divides the part of the order coprime to p — basis unverified
- [⚠] Claim c4 [theorem]: The converse of Lagrange's theorem fails, since the alternating group on four letters has no subgroup of order six — basis unverified
- [⚠] Claim c5 [theorem]: Every group of order fifteen is cyclic, because both Sylow subgroups are normal and intersect trivially — basis unverified
- Gap: the 1872 date and the scope of Sylow’s original statements need checking against the paper
- Gap: the Frobenius and Wielandt attributions for later proofs are not documented
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 123 Fundamental theorem of finite abelian groups  (score 10)

- [ ] Date: 1878 — status attributed, basis frobeniusstickelberger1878
- [ ] Person: Frobenius — author, basis frobeniusstickelberger1878
- [ ] Person: Stickelberger — author, basis frobeniusstickelberger1878
- [⚠] Person: Kronecker — independent, basis unverified
- [⚠] Claim c1 [theorem]: Every finite abelian group is a direct product of cyclic groups whose orders are powers of primes, and the multiset of prime powers depends only on the group — basis unverified
- [⚠] Claim c2 [theorem]: The elementary divisor form and the invariant factor form are both unique, and each determines the other — basis unverified
- [⚠] Claim c3 [theorem]: The number of abelian groups of order n is the product, over the primes, of the number of partitions of each exponent — basis unverified
- [⚠] Claim c4 [theorem]: An abelian group is a module over the integers, and the theorem is the case of the structure theorem for finitely generated modules over a principal ideal domain — basis unverified
- [⚠] Claim c5 [theorem]: Classifying matrices up to similarity and classifying finite abelian groups are the same theorem — basis unverified
- Gap: the 1878 attribution to Frobenius and Stickelberger and the earlier work of Kronecker need checking against the papers
- Gap: the maximal-order lemma is stated rather than proved in full and needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 130 Gauss’s Theorema Egregium  (score 10)

- [ ] Date: 1827 — status attributed, basis gauss1828
  - Note: 1827 is the year of the result; the basis is the 1828 publication
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1828
- [⚠] Claim c1 [theorem]: Gaussian curvature can be determined from measurements made within the surface — basis unverified
- [⚠] Claim c2 [theorem]: the curvature defined by how a surface bends in space equals the curvature computed from its metric — basis unverified
- [⚠] Claim c3 [model]: the area of a small geodesic disc differs from the area of a flat disc by an amount proportional to the curvature — basis unverified
- [⚠] Claim c4 [theorem]: a sphere has constant curvature equal to one over the square of its radius, while a cylinder and a cone away from its tip are flat — basis unverified
- [⚠] Claim c5 [theorem]: no flat map of the earth can preserve all distances — basis unverified
- Gap: the date and title of Gauss’s memoir, and the transmission of the theorem into Riemannian geometry, await a check against the recorded works
- Gap: the derivation of the area formula for a geodesic disc is quoted to leading order and needs a reviewer’s check
- Gap: the worked example omits the Christoffel symbol calculation that produces the curvature formula
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 131 Gauss–Bonnet theorem  (score 10)

- [ ] Date: 1827 — status attributed, basis gauss1828
  - Note: 1827 is the year of the result; the basis is the 1828 publication
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1828
- [ ] Person: Pierre Ossian Bonnet — author, basis bonnet1848
- [⚠] Claim c1 [theorem]: the total Gaussian curvature of a closed surface is two pi times its Euler characteristic — basis unverified
- [⚠] Claim c2 [theorem]: when the surface has a boundary, the integral of geodesic curvature along it enters as a boundary term — basis unverified
- [⚠] Claim c3 [theorem]: on a polyhedron the curvature sits at the vertices as angle defects that sum to two pi times the characteristic — basis unverified
- [⚠] Claim c4 [theorem]: the area of a geodesic triangle on a sphere is the square of the radius times the excess of its angles over pi — basis unverified
- [⚠] Claim c5 [theorem]: among closed orientable surfaces only the sphere admits positive curvature everywhere — basis unverified
- Gap: the attribution of the geodesic-triangle case to Gauss and of the boundary extension to Bonnet await a check against the recorded works
- Gap: the derivation of the defect identity from a triangulation is a sketch and needs a reviewer to check the cancellation
- Gap: the curvature formula for the standard torus is quoted without deriving it from the metric
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 133 Brouwer fixed-point theorem  (score 10)

- [ ] Date: 1911 — status attested, basis brouwer1911
- [ ] Person: Luitzen Egbertus Jan Brouwer — author, basis brouwer1911
- [⚠] Claim c1 [theorem]: every continuous map of a closed ball into itself has at least one fixed point — basis unverified
- [⚠] Claim c2 [theorem]: there is no continuous retraction of the ball onto its boundary sphere — basis unverified
- [⚠] Claim c3 [theorem]: any compact convex body may replace the ball — basis unverified
- [⚠] Claim c4 [theorem]: continuity cannot be dropped from the hypothesis — basis unverified
- [⚠] Claim c5 [theorem]: in one dimension the theorem is the intermediate value theorem — basis unverified
- Gap: the date and publication of Brouwer’s paper, and the earlier special cases, await a check against the recorded works
- Gap: the appeal to homology in the insight section is a sketch and needs a reviewer to check the degree argument
- Gap: the claim that any compact convex body may replace the ball needs a stated homeomorphism argument
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 134 Borsuk–Ulam theorem  (score 10)

- [ ] Date: 1933 — status attested, basis borsuk1933
- [ ] Person: Karol Borsuk — author, basis borsuk1933
- [⚠] Claim c1 [theorem]: every continuous map from the n-dimensional sphere to n-dimensional space takes the same value at some pair of antipodal points — basis unverified
- [⚠] Claim c2 [theorem]: the conclusion is sharp, since three coordinates on the two-sphere distinguish every antipodal pair — basis unverified
- [⚠] Claim c3 [theorem]: a continuous odd map from the sphere to itself has a zero — basis unverified
- [⚠] Claim c4 [theorem]: two planar regions can be bisected by a single line — basis unverified
- [⚠] Claim c5 [theorem]: the covering theorem of Lyusternik and Schnirelmann is equivalent to this result — basis unverified
- Gap: Borsuk’s paper and its exact statement await a check against the recorded works, and so do the equivalences with the ham sandwich and covering theorems
- Gap: the cohomology argument in the insight section is a sketch and needs a reviewer to check the coefficient field and the injection claim
- Gap: the ham sandwich derivation asserts continuity of the bisecting line and needs a proof or a reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 137 Fundamental group  (score 10)

- [ ] Date: 1895 — status attested, basis poincare1895
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [ ] Person: Bernhard Riemann — independent, basis riemann1857
- [⚠] Claim c1 [definition]: the fundamental group assigns to a space with a chosen basepoint the group of loops up to homotopy — basis unverified
- [⚠] Claim c2 [theorem]: for a path-connected space the group is determined up to isomorphism without fixing the basepoint — basis unverified
- [⚠] Claim c3 [theorem]: the fundamental group of the circle is isomorphic to the integers — basis unverified
- [⚠] Claim c4 [theorem]: the fundamental group of the torus is a pair of integers — basis unverified
- [⚠] Claim c5 [theorem]: the fundamental group of a wedge of two circles is the free group on two generators — basis unverified
- [⚠] Claim c6 [theorem]: a knot is studied through the fundamental group of its complement — basis unverified
- Gap: the date and content of Poincaré’s 1895 memoir, and the prior role of monodromy, await a check against the recorded works
- Gap: the attribution of the undecidability of the word problem is stated without a source and needs checking
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 140 Poincaré duality  (score 10)

- [ ] Date: 1893–1895 — status attributed, basis poincare1895
  - Note: the duality is stated in the 1893 and 1895 memoirs; the basis is the 1895 publication
- [  ] Secondary date: Solomon Lefschetz (1920) — basis lefschetz1926
- [ ] Person: Henri Poincaré — author, basis poincare1895
- [⚠] Person: Poul Heegaard — critic, basis unverified
- [ ] Person: Solomon Lefschetz — author, basis lefschetz1926
- [⚠] Claim c1 [theorem]: on a closed connected oriented manifold the homology group in degree k and the cohomology group in degree n minus k are the same group — basis unverified
- [⚠] Claim c2 [theorem]: the isomorphism is given by capping with the fundamental class — basis unverified
- [⚠] Claim c3 [theorem]: the matching is read as intersection of cycles of complementary dimension — basis unverified
- [⚠] Claim c4 [theorem]: the Betti numbers are symmetric, so the Euler characteristic of a closed odd-dimensional manifold vanishes — basis unverified
- [⚠] Claim c5 [theorem]: in dimension four the intersection form is the central invariant in the classification of four-manifolds — basis unverified
- Gap: the dates and the sequence of Poincaré’s papers, the error Heegaard found and the later repair await a check against the recorded works
- Gap: the attribution of the cap product formulation to Lefschetz is stated without a source and needs checking
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 148 Tower property of expectation  (score 10)

- [ ] Date: 1933 — status attested, basis kolmogorov1933
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1933
- [ ] Person: Joseph Doob — populariser, basis doob1953
- [⚠] Claim c1 [theorem]: the expectation of the conditional expectation of a variable given another equals the unconditional expectation — basis unverified
- [⚠] Claim c2 [theorem]: conditional expectation is the best guess of the variable given the information, measured by squared error — basis unverified
- [⚠] Claim c3 [theorem]: the variance of a variable splits into the expectation of the conditional variance plus the variance of the conditional mean — basis unverified
- [⚠] Claim c4 [proof-sketch]: the identity holds because the residual is orthogonal to every bounded function of the information, and orthogonality to the constant one gives mean zero — basis unverified
- [⚠] Claim c5 [definition]: a process is a martingale when the conditional expectation of its next value, given everything observed, equals its present value — basis unverified
- Gap: the account of Kolmogorov’s definition of conditional expectation through the Radon–Nikodym theorem needs checking against the 1933 text
- Gap: the role of Doob’s 1940s papers in establishing the tower property as a standard tool awaits a check against the recorded works
- Gap: an independent probability review is required for the projection argument in the insight section
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 150 Poisson distribution  (score 10)

- [ ] Date: 1837 — status attested, basis poisson1837
- [ ] Person: Siméon Denis Poisson — author, basis poisson1837
- [ ] Person: Ladislaus Bortkiewicz — populariser, basis bortkiewicz1898
- [⚠] Claim c1 [definition]: the probability of a count k is e to the power minus lambda, times lambda to the power k, divided by k factorial — basis unverified
- [⚠] Claim c2 [theorem]: the Poisson law is the limit of the binomial when the opportunities multiply without bound while the chance at each shrinks and the product stays fixed — basis unverified
- [⚠] Claim c3 [theorem]: the mean and the variance both equal lambda, so a dataset whose variance sits well above its mean is overdispersed — basis unverified
- [⚠] Claim c4 [theorem]: counts from independent sources add, so a sum of Poisson variables is Poisson with the rates added — basis unverified
- [⚠] Claim c5 [empirical]: at a thousand trials and three in a thousand, the binomial and the Poisson agree to three decimal places where the mass is concentrated — basis unverified
- Gap: the context of Poisson’s 1837 book and the later naming by Bortkiewicz in 1898 await a check against the recorded works
- Gap: the horse-kick dataset is cited as a standard illustration without its original table
- Gap: an independent probability review is required for the limit argument in the insight section
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
- Gap: the transition-matrix algebra and the stationary equations need review by a probabilist, and the Perron–Frobenius argument is only named, not proved
- Gap: the Markov, Metropolis, Hastings and PageRank attributions rest on secondary accounts that have not yet been checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 156 Jensen’s inequality  (score 10)

- [ ] Date: 1906 — status attested, basis jensen1906
- [ ] Person: Johan Jensen — author, basis jensen1906
- [⚠] Claim c1 [theorem]: for a convex function, the function applied to the expectation is at most the expectation of the function — basis unverified
- [⚠] Claim c2 [theorem]: the proof is the supporting line at the mean, which touches the graph there and lies below it everywhere, so the linear term averages to zero — basis unverified
- [⚠] Claim c3 [theorem]: the gap between the two sides is approximately one half the second derivative at the mean times the variance — basis unverified
- [⚠] Claim c4 [theorem]: equality holds when the variable is constant, or when the function is affine on the smallest interval carrying the mass — basis unverified
- [⚠] Claim c5 [theorem]: the Gibbs inequality follows by applying Jensen to minus the logarithm, so a relative entropy is never negative — basis unverified
- [⚠] Claim c6 [theorem]: the arithmetic and geometric mean inequality, and the Cauchy-Schwarz inequality, are special cases of the same gap — basis unverified
- Gap: the equality conditions are stated informally and need a measure-theoretic check, including the case where the expectation is infinite
- Gap: the 1906 date and the journal for Jensen’s paper rest on a secondary account that is not yet recorded as a bibliography entry
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 157 Markov’s inequality  (score 10)

- [ ] Date: 1880s–1890s — status attributed, basis boyer2011
- [⚠] Person: Andrey Markov — author, basis unverified
- [ ] Person: Pafnuty Chebyshev — independent, basis chebyshev1867
- [ ] Person: Irénée-Jules Bienaymé — independent, basis bienayme1853
- [⚠] Claim c1 [theorem]: the probability that a nonnegative variable is at least a is at most its expectation divided by a — basis unverified
- [⚠] Claim c2 [theorem]: the proof is a pointwise comparison, since a times the indicator of the event is at most the variable itself — basis unverified
- [⚠] Claim c3 [theorem]: the bound is sharp for a two-point law and cannot be improved by any argument that uses only the mean — basis unverified
- [⚠] Claim c4 [theorem]: the mean is the integral of the tail probability, so the bound is the sharpest pointwise statement that uses only that integral — basis unverified
- [⚠] Claim c5 [theorem]: the bound decays like one over the threshold while an exponential tail decays exponentially, so the ratio is unbounded — basis unverified
- Gap: the sharpness argument is stated for two-point laws only and needs a general tightness statement reviewed
- Gap: the Markov, Chebyshev, Bienaymé and Erdős attributions rest on secondary accounts that have not yet been checked
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 161 Shannon entropy  (score 10)

- [ ] Date: 1948 — status attested, basis shannon1948
- [  ] Secondary date: R. V. L. Hartley (None) — basis hartley1928
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Person: R. V. L. Hartley — independent, basis hartley1928
- [⚠] Claim c1 [definition]: entropy is minus the sum, over every outcome, of the probability of that outcome times the base-two logarithm of that probability — basis unverified
- [⚠] Claim c2 [theorem]: entropy is the smallest expected number of yes-or-no questions needed to name an outcome — basis unverified
- [⚠] Claim c3 [theorem]: the uniform distribution maximises entropy, so entropy is at most the base-two logarithm of the number of outcomes, with equality only when every outcome has probability one over n — basis unverified
- [⚠] Claim c4 [theorem]: two independent sources cost the sum of their separate entropies — basis unverified
- [⚠] Claim c5 [proof-sketch]: Shannon argued that continuity, monotonic increase for the uniform distribution and a decomposition rule determine the formula up to the choice of unit — basis unverified
- [⚠] Claim c6 [theorem]: a source of entropy H cannot be compressed below H bits per symbol on average, and can be compressed to within one bit of that — basis unverified
- Gap: the 1948 paper, Hartley’s earlier proposal and the naming of the quantity await a check against the recorded works before this account can be treated as final
- Gap: the claim that Shannon’s requirements determine the formula needs an independent check against the appendix in which he argues it
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 162 Mutual information  (score 10)

- [ ] Date: 1948–1949 — status attested, basis shannon1948
- [ ] Person: Claude Shannon — author, basis shannon1948
- [⚠] Claim c1 [theorem]: the mutual information between two variables equals the entropy of the first plus the entropy of the second minus the entropy of the pair — basis unverified
- [⚠] Claim c2 [theorem]: mutual information is symmetric, so one variable tells you as much about the other as the reverse, even when the two live in different alphabets — basis unverified
- [⚠] Claim c3 [theorem]: mutual information is zero exactly when the two variables are independent, and it is never negative — basis unverified
- [⚠] Claim c4 [theorem]: the shared quantity cannot exceed either entropy, since knowing one variable cannot resolve more about the other than its own uncertainty allows — basis unverified
- [⚠] Claim c5 [definition]: a system has perfect secrecy exactly when the mutual information between message and ciphertext is zero — basis unverified
- [⚠] Claim c6 [empirical]: the plug-in estimate of mutual information from a finite sample is biased upward, so a positive value from a small table is weak evidence of dependence — basis unverified
- Gap: the 1948 and 1949 papers and the later reformulation as a divergence await a check against the recorded works before this account can be treated as final
- Gap: the claim that the plug-in estimator is biased upward needs an independent statistical check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 163 Kullback–Leibler divergence  (score 10)

- [ ] Date: 1951 — status attested, basis kullback1951
- [ ] Person: Solomon Kullback — author, basis kullback1951
- [ ] Person: Richard Leibler — author, basis kullback1951
- [ ] Person: Harold Jeffreys — independent, basis jeffreys1946
- [⚠] Claim c1 [definition]: the divergence of Q from P is the sum over outcomes of the probability under P times the logarithm of the ratio of the two probabilities — basis unverified
- [⚠] Claim c2 [theorem]: the divergence is not a distance, since it is not symmetric, it fails the triangle inequality and it can be infinite — basis unverified
- [⚠] Claim c3 [theorem]: the divergence equals the cross-entropy of the pair minus the entropy of P, which is the average excess cost in bits of a code built for Q — basis unverified
- [⚠] Claim c4 [theorem]: the divergence is non-negative, and zero only where the two distributions agree, by Gibbs's inequality — basis unverified
- [⚠] Claim c5 [theorem]: maximum-likelihood estimation is the minimisation of a divergence, since the average log-likelihood of a model differs from the entropy of the true distribution by exactly the divergence — basis unverified
- [⚠] Claim c6 [model]: the direction of the divergence is a design decision, because minimising it with the approximation in the first slot concentrates on one region of the target while the other direction forces coverage of the target's mass — basis unverified
- Gap: the 1951 paper, the earlier uses in coding arguments and in Jeffreys’s work await a check against the recorded works before this account can be treated as final
- Gap: the account of how the two directions of the divergence behave in variational approximation needs an independent check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 164 Shannon source-coding theorem  (score 10)

- [ ] Date: 1948 — status attested, basis shannon1948
- [  ] Secondary date: David Huffman (1952) — basis huffman1952
- [ ] Person: Claude Shannon — author, basis shannon1948
- [ ] Person: David Huffman — independent, basis huffman1952
- [⚠] Claim c1 [theorem]: every uniquely decodable binary code for a source of entropy H has an average length of at least H bits per symbol — basis unverified
- [⚠] Claim c2 [theorem]: some prefix code has an average length below H plus one bit — basis unverified
- [⚠] Claim c3 [theorem]: coding blocks of n symbols and letting n grow drives the average length per symbol to H — basis unverified
- [⚠] Claim c4 [proof-sketch]: the converse follows from the Kraft inequality and Jensen's inequality, so the entropy minus the average length is at most zero — basis unverified
- [⚠] Claim c5 [theorem]: equality requires every probability to be a negative power of two, which is why the four-symbol source can be coded at exactly one point seven five bits while the five-symbol source cannot reach two point one two two — basis unverified
- [⚠] Claim c6 [theorem]: a file of genuinely random bytes cannot be compressed, because its entropy is eight bits per byte — basis unverified
- Gap: the 1948 and 1952 papers and the later arithmetic-coding literature await a check against the recorded works before this account can be treated as final
- Gap: the Huffman lengths and block-code figures were computed here and need an independent check
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 165 Shannon channel-capacity theorem  (score 10)

- [ ] Date: 1948–1949 — status attributed, basis shannon1948
- [ ] Person: Claude Shannon — author, basis shannon1948
- [⚠] Claim c1 [theorem]: the capacity of a band-limited channel with additive white Gaussian noise is the bandwidth times the base-two logarithm of one plus the ratio of signal power to noise power — basis unverified
- [⚠] Claim c2 [theorem]: below capacity a channel carries information with an error probability as small as you like, and above it reliable communication is impossible — basis unverified
- [⚠] Claim c3 [definition]: capacity is the largest mutual information between input and output over all input distributions — basis unverified
- [⚠] Claim c4 [theorem]: the Gaussian formula is what the maximisation of mutual information yields for the band-limited channel, since a Gaussian input achieves the maximum — basis unverified
- [⚠] Claim c5 [theorem]: each hertz of bandwidth buys the base-two logarithm of one plus the signal-to-noise ratio in bits per second, so doubling power adds one bit per hertz while doubling bandwidth doubles the rate — basis unverified
- [⚠] Claim c6 [theorem]: as the bandwidth grows without limit with the noise power per hertz held fixed, capacity tends to the signal power divided by the noise power per hertz, times the base-two logarithm of e, about one point four four two seven times that ratio — basis unverified
- Gap: the 1948 and 1949 papers and the exact provenance of the band-limited formula await a check against the recorded works before this account can be treated as final
- Gap: the sphere-packing argument is a heuristic sketch and needs an independent check against a rigorous converse
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 168 Convolution theorem  (score 10)

- [ ] Date: 19th century — status disputed, basis boyer2011
- [⚠] Claim c1 [definition]: the convolution of two functions at a point is the integral over the whole line of one function at an offset times the other at the point minus that offset — basis unverified
- [⚠] Claim c2 [theorem]: the Fourier transform of the convolution of two functions equals the product of their separate Fourier transforms — basis unverified
- [⚠] Claim c3 [proof-sketch]: a complex exponential is an eigenfunction of translation, so a convolution acts on each exponential by multiplying it by a constant, and the sum of those constants is the transform of the second function — basis unverified
- [⚠] Claim c4 [theorem]: an operator that commutes with translation is a convolution, and every such operator is diagonal in the Fourier basis — basis unverified
- [⚠] Claim c5 [theorem]: densities of independent sums convolve, so their characteristic functions multiply and the central limit theorem follows by expanding the logarithm of that product — basis unverified
- [⚠] Claim c6 [theorem]: convolving two sequences of length n directly costs n squared steps, while transforming, multiplying and inverting costs of order n log n — basis unverified
- Gap: the attribution of the theorem is left deliberately unnamed and needs bibliography work to fix a first publication
- Gap: the variance-addition check in the demonstration needs an independent probability review for its framing
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 180 Green’s functions  (score 10)

- [ ] Date: 1828 — status attributed, basis green1828
- [ ] Person: George Green — author, basis green1828
- [⚠] Person: William Thomson — populariser, basis unverified
- [⚠] Claim c1 [definition]: the Green's function is the response at one point to a unit point source at another, and it satisfies the operator equation with a delta source — basis unverified
- [⚠] Claim c2 [theorem]: the solution for any source is the integral of the Green's function against the source density — basis unverified
- [⚠] Claim c3 [theorem]: for a self-adjoint operator with the same boundary conditions the Green's function is symmetric in its two arguments — basis unverified
- [⚠] Claim c4 [theorem]: the Green's function exists exactly when the operator is invertible, and fails at the eigenvalues of the associated Sturm–Liouville problem — basis unverified
- [⚠] Claim c5 [theorem]: in electrostatics the Green's function of the Laplacian in free space falls off as one over four pi times the distance, so Coulomb's law and the method of images become statements about the kernel of a domain — basis unverified
- Gap: Green’s 1828 essay, its printing history and Thomson’s later role await a check against the recorded works
- Gap: the distributional reading of the delta source needs review by a mathematician working with distributions
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 182 Poisson equation  (score 10)

- [ ] Date: 1810s — status attributed, basis poisson1813
- [ ] Person: Siméon Denis Poisson — author, basis poisson1813
- [ ] Person: George Green — independent, basis green1828
- [⚠] Person: Carl Friedrich Gauss — independent, basis unverified
- [⚠] Claim c1 [definition]: the Laplacian of the potential equals the source density, and the Laplace equation is the case where the source vanishes — basis unverified
- [⚠] Claim c2 [definition]: the sign of the source term depends on the convention for the potential, negative in electrostatics and positive in gravitation — basis unverified
- [⚠] Claim c3 [theorem]: integrating over a region turns the equation into a flux law, with the flux of the gradient through the boundary equal to the total source inside — basis unverified
- [⚠] Claim c4 [theorem]: in three dimensions the potential of a point charge falls off as one over the distance, and its Laplacian is a delta concentrated at the charge — basis unverified
- [⚠] Claim c5 [theorem]: the average of the potential over a sphere exceeds the centre value by about the radius squared times the Laplacian divided by six, so a positive source makes the potential sit below the average of its neighbours — basis unverified
- Gap: Poisson’s original memoir and its relation to Gauss’s flux law await a check against the recorded works
- Gap: the sign conventions for gravitational and electrostatic potentials are stated but need a physics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 189 Lyapunov exponent  (score 10)

- [ ] Date: 1892 — status attributed, basis lyapunov1892
- [ ] Person: Aleksandr Lyapunov — author, basis lyapunov1892
- [ ] Person: Valery Oseledets — independent, basis oseledets1968
- [⚠] Claim c1 [definition]: the difference between two solutions grows approximately as the exponential of the exponent times time — basis unverified
- [⚠] Claim c2 [definition]: for a one-dimensional map the exponent is the average of the logarithm of the absolute derivative along the orbit — basis unverified
- [⚠] Claim c3 [theorem]: at a growth parameter of four the logistic map has exponent log two, exactly, by conjugacy to the doubling map — basis unverified
- [⚠] Claim c4 [theorem]: a positive exponent fixes a forecast horizon, so an error of ten to the minus ten reaches unit size after about thirty-three iterations at the rate log two — basis unverified
- [⚠] Claim c5 [theorem]: the exponent belongs to an invariant measure rather than to the equation alone, so coexisting attractors carry their own exponents — basis unverified
- [⚠] Claim c6 [empirical]: the Lorenz system at its classical parameters has a largest exponent near zero point nine per unit time — basis unverified
- Gap: the attribution of the 1968 multiplicative ergodic theorem rests on the standard secondary literature and needs a primary check
- Gap: the numerical value for the Lorenz system is an estimate from the classical parameters and is not recomputed here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 190 Feigenbaum universality  (score 10)

- [ ] Date: 1978 — status attributed, basis feigenbaum1978
- [ ] Person: Mitchell Feigenbaum — author, basis feigenbaum1978
- [ ] Person: Oscar Lanford — independent, basis lanford1982
- [⚠] Claim c1 [definition]: the Feigenbaum constant is the limit of the ratio of successive gaps between the parameter values at which the period doubles — basis unverified
- [⚠] Claim c2 [empirical]: the logistic map and the sine map have cascades at unrelated parameter values, yet their ratios converge on the same constant, near four point six six nine two — basis unverified
- [⚠] Claim c3 [theorem]: the constant is fixed by the doubling operator, whose fixed point is the universal shape that every quadratic unimodal map approaches, and the constant is the eigenvalue of the linearisation there — basis unverified
- [⚠] Claim c4 [theorem]: Lanford's computer-assisted proof of 1982 established the fixed point of the doubling operator and the value of the constant by interval arithmetic — basis unverified
- [⚠] Claim c5 [empirical]: measurements on convecting helium in the early 1980s gave ratios near four point six seven — basis unverified
- [⚠] Claim c6 [theorem]: two doublings are enough to extrapolate the accumulation point, because the gaps fall in a geometric sequence with ratio the constant — basis unverified
- Gap: the delta values and the comparison between the logistic and sine cascades were computed here, but the claims about convecting helium await a check against the recorded works
- Gap: the status of Lanford’s proof and the exact scope of Feigenbaum’s 1978 result need primary checks
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 192 KAM theorem  (score 10)

- [ ] Date: 1954–1963 — status attributed, basis kolmogorov1954
- [ ] Person: Andrey Kolmogorov — author, basis kolmogorov1954
- [ ] Person: Vladimir Arnold — author, basis arnold1963
- [⚠] Person: Jürgen Moser — independent, basis unverified
- [⚠] Claim c1 [theorem]: for a small enough perturbation a set of invariant tori of positive measure survives, deformed, carrying the same frequencies — basis unverified
- [⚠] Claim c2 [definition]: the surviving frequencies satisfy a Diophantine condition, a lower bound on how small a combination of the frequency vector with integer vectors can become — basis unverified
- [⚠] Claim c3 [theorem]: the tori that are destroyed sit near rational frequency relations, and what remains is a Cantor set of tori together with a web of chaotic layers — basis unverified
- [⚠] Claim c4 [proof-sketch]: the obstruction is the small-divisor problem, because solving for the correction mode by mode divides by a combination of frequencies that can be arbitrarily small — basis unverified
- [⚠] Claim c5 [theorem]: the Diophantine frequencies have full measure, which is where the positive-measure conclusion comes from — basis unverified
- Gap: the measure estimates for the Diophantine set were computed here, but the historical attributions to Kolmogorov, Arnold and Moser await a check against the recorded works
- Gap: the claim about plasma and accelerator applications is stated generally and needs a specific, checkable source
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 212 Mass–energy equivalence  (score 10)

- [ ] Date: 1905 — status attested, basis einstein1905d
- [ ] Person: Albert Einstein — author, basis einstein1905d
- [⚠] Claim c1 [theorem]: the rest energy of a body equals its invariant mass times the speed of light squared — basis unverified
- [⚠] Claim c2 [theorem]: the mass of a body falls by the emitted energy divided by c squared when it radiates two equal pulses in opposite directions — basis unverified
- [⚠] Claim c3 [proof-sketch]: the result follows from conservation of energy and momentum together with the Doppler shift of the emitted pulses — basis unverified
- [⚠] Claim c4 [empirical]: nuclear experiments in the 1930s found reaction products falling short of the starting masses by the amount the released energy requires — basis unverified
- [⚠] Claim c5 [theorem]: mass is not conserved separately, because the total energy is conserved and the rest masses of the products need not add up — basis unverified
- Gap: the emission argument follows Einstein’s 1905 paper in outline but the exact wording and title translation need a source record
- Gap: the numerical mass defect uses a round figure of 200 MeV per fission and should be checked against evaluated nuclear data
- Gap: the claim about the proton mass budget needs a particle-physics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 216 Einstein field equations  (score 10)

- [ ] Date: 1915 — status attested, basis einstein1915
- [  ] Secondary date: David Hilbert (1915) — basis hilbert1915
- [ ] Person: Albert Einstein — author, basis einstein1915
- [ ] Person: David Hilbert — independent, basis hilbert1915
- [⚠] Claim c1 [definition]: the field equations equate the Einstein tensor plus the cosmological constant term to the stress-energy tensor, with the factor eight pi G over c to the fourth — basis unverified
- [⚠] Claim c2 [theorem]: the contracted Bianchi identity makes the left side divergence-free, so conservation of energy and momentum is a consistency condition rather than a separate law — basis unverified
- [⚠] Claim c3 [model]: in a weak, static field with dust at rest the time-time component reduces to Poisson's equation, which fixes the coefficient — basis unverified
- [⚠] Claim c4 [theorem]: ten equations with four identities leave six independent components, two of which describe the two polarisations of a gravitational wave — basis unverified
- [⚠] Claim c5 [empirical]: binary pulsar timing, black hole shadows and the acoustic peaks in the microwave background are fits of measured data to solutions of this equation — basis unverified
- Gap: the weak-field reduction is carried out only for dust in the Newtonian gauge, not for a general source
- Gap: the priority relation between Einstein’s November 1915 papers and Hilbert’s paper needs primary sources
- Gap: the claim that six components propagate is stated without counting the constraints in detail
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 223 Bekenstein–Hawking entropy  (score 10)

- [ ] Date: 1972–1973 — status attributed, basis bekenstein1973
  - Note: the proposal spans 1972 and 1973; the basis is the 1973 paper
- [ ] Person: Jacob Bekenstein — author, basis bekenstein1973
- [ ] Person: Stephen Hawking — author, basis hawking1974
- [⚠] Claim c1 [definition]: the entropy of a black hole is one quarter of its horizon area measured in Planck areas, multiplied by Boltzmann's constant — basis unverified
- [⚠] Claim c2 [theorem]: a black hole saturates the Bekenstein bound, with the two sides agreeing exactly rather than approximately — basis unverified
- [⚠] Claim c3 [proof-sketch]: the first law of black hole mechanics identifies area with entropy and surface gravity with temperature, and the identification forces the coefficient to be one quarter — basis unverified
- [⚠] Claim c4 [theorem]: entropy grows as the square of the mass, so merging two equal holes gives four times the entropy of either — basis unverified
- [⚠] Claim c5 [empirical]: counting string states for certain extremal black holes in 1996 reproduced the quarter exactly — basis unverified
- Gap: Bekenstein’s and Hawking’s papers are cited from memory; the priority sequence and the wording of Bekenstein’s proposal need primary sources
- Gap: the account of Hawking’s initial opposition to the entropy proposal rests on secondary reports and must be checked before publication
- Gap: the claim that Strominger and Vafa reproduced the quarter exactly applies only to a class of extremal black holes and needs a precise statement
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 227 Schrödinger equation  (score 10)

- [ ] Date: 1925–1933 — status attributed, basis heisenberg1925
- [ ] Person: Erwin Schrödinger — author, basis schrodinger1926
- [ ] Person: Werner Heisenberg — author, basis heisenberg1925
- [⚠] Person: Max Born — author, basis unverified
- [⚠] Claim c1 [model]: the wave function changes in time at a rate fixed by the Hamiltonian, with i h bar times the time derivative equal to the Hamiltonian applied to the state — basis unverified
- [⚠] Claim c2 [theorem]: the Hamiltonian generates time translation, and because it is Hermitian the evolution operator is unitary and the norm of the state is preserved — basis unverified
- [⚠] Claim c3 [theorem]: probability is conserved locally: the rate of change of the probability density plus the divergence of the probability current equals zero — basis unverified
- [⚠] Claim c4 [theorem]: the energies of a particle confined between infinite walls are n squared pi squared h bar squared divided by two m L squared — basis unverified
- [⚠] Claim c5 [theorem]: the equation holds for a plane wave only if h bar omega equals h bar squared k squared over two m, which is the non-relativistic energy-momentum relation — basis unverified
- Gap: the sequence and numbering of Schrödinger’s 1926 papers need checking against the originals
- Gap: the Hamilton–Jacobi motivation is taken from secondary accounts and needs a primary-source record
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 228 Born rule  (score 10)

- [ ] Date: 1926–1954 — status attributed, basis born1926
- [ ] Person: Max Born — author, basis born1926
- [ ] Person: Paul Dirac — author, basis dirac1927
- [⚠] Person: John von Neumann — author, basis unverified
- [⚠] Claim c1 [definition]: the probability of an outcome is the squared modulus of the inner product of its eigenstate with the state — basis unverified
- [⚠] Claim c2 [theorem]: Gleason theorem shows that any probability assignment on the projections of a Hilbert space of dimension three or more, additive on orthogonal families, has this form — basis unverified
- [⚠] Claim c3 [theorem]: the squared lengths of the projections onto a complete orthonormal set sum to the squared length of the vector, which is why the probabilities add to one — basis unverified
- [⚠] Claim c4 [empirical]: repeated measurements are multinomial, so a channel predicted at probability 0.1 gives about 100 events in 1000, with a spread near 10 — basis unverified
- [⚠] Claim c5 [theorem]: summing the probabilities over the outcomes at one station removes any dependence on the setting chosen at the other, so entanglement cannot carry a message faster than light — basis unverified
- Gap: Born’s 1926 paper and the exact wording of the statistical interpretation need primary-source checking
- Gap: the claim that Gleason’s theorem forces the Born form in dimension three and above needs a mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 229 Superposition principle  (score 10)

- [ ] Date: 1926–1932 — status attributed, basis schrodinger1926
- [ ] Person: Erwin Schrödinger — author, basis schrodinger1926
- [ ] Person: Paul Dirac — author, basis dirac1927
- [⚠] Person: John von Neumann — author, basis unverified
- [⚠] Claim c1 [definition]: a linear combination of two states with complex coefficients is again a state, and normalisation requires the squared moduli of the coefficients to sum to one — basis unverified
- [⚠] Claim c2 [theorem]: the squared modulus of the sum carries a cross term, and that cross term is the whole of interference — basis unverified
- [⚠] Claim c3 [theorem]: being in a superposition is a relation between a state and a basis rather than an absolute property of the state — basis unverified
- [⚠] Claim c4 [definition]: a mixture is a classical probability distribution over states, described by a density matrix whose off-diagonal entries vanish in that basis — basis unverified
- [⚠] Claim c5 [empirical]: if which-path information is recorded the fringes disappear and the pattern becomes the sum of the two single-slit patterns — basis unverified
- Gap: the claim that superposition entered as a corollary of linearity rather than as a separate postulate needs a history-of-physics source
- Gap: the two-slit numbers are illustrative and are not tied to a specific published experiment
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 236 Feynman path integral  (score 10)

- [ ] Date: 1933–1965 — status attributed, basis dirac1933
- [ ] Person: Paul Dirac — author, basis dirac1933
- [ ] Person: Richard Feynman — author, basis feynman1948
- [⚠] Claim c1 [definition]: the amplitude for a particle to travel between two points is the sum over all paths of e to the power i times the action of the path divided by h bar — basis unverified
- [⚠] Claim c2 [theorem]: every path passes through exactly one position at an intermediate time, so the propagator composes as an integral over that position of the two half propagators — basis unverified
- [⚠] Claim c3 [theorem]: differentiating the composition property with respect to time gives the Schrodinger equation — basis unverified
- [⚠] Claim c4 [model]: the stationary-phase approximation reproduces classical mechanics, because far from the classical path the phase winds through many turns and the contributions cancel — basis unverified
- [⚠] Claim c5 [theorem]: the exact kernel for a free particle is the square root of m over two pi i h bar T times the exponential of i m times the displacement squared over two h bar T — basis unverified
- [⚠] Claim c6 [theorem]: continuing to imaginary time turns the weight into a positive weight, and the path integral becomes the partition function of a statistical system — basis unverified
- Gap: the path-integral measure and the time-slicing limit are described informally and need a rigorous treatment
- Gap: the numerical examples use a free particle only and do not test an interacting theory
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 242 First law of thermodynamics  (score 10)

- [ ] Date: 1842–1847 — status attributed, basis mayer1842
- [ ] Person: Julius Robert Mayer — author, basis mayer1842
- [⚠] Person: James Prescott Joule — author, basis unverified
- [ ] Person: Hermann von Helmholtz — author, basis helmholtz1847
- [⚠] Person: Sadi Carnot — independent, basis unverified
- [⚠] Claim c1 [empirical]: the change in internal energy equals the heat added to the system minus the work done by the system — basis unverified
- [⚠] Claim c2 [theorem]: heat and work depend on the route between two states while the change in internal energy does not — basis unverified
- [⚠] Claim c3 [theorem]: around any closed cycle the total heat added equals the total work done, which excludes the first kind of perpetual motion — basis unverified
- [⚠] Claim c4 [definition]: at constant pressure the heat exchanged equals the change in enthalpy, defined as internal energy plus pressure times volume — basis unverified
- Gap: the attribution of the first law among Mayer, Joule and Helmholtz awaits a check against the recorded works and a primary-source check
- Gap: the sign convention used here is the physics convention and differs from most chemistry texts; a reviewer should confirm the entry states this clearly enough
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 244 Boltzmann entropy  (score 10)

- [ ] Date: 1877 — status attested, basis boltzmann1877
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1877
- [ ] Person: Max Planck — author, basis planck1900
- [⚠] Person: Linus Pauling — author, basis unverified
- [⚠] Claim c1 [definition]: the entropy of a macrostate equals Boltzmann's constant times the logarithm of the number of microstates compatible with it — basis unverified
- [⚠] Claim c2 [theorem]: independent systems multiply their numbers of microstates while entropy has to add, so the only continuous measure is a logarithm — basis unverified
- [⚠] Claim c3 [theorem]: at fixed volume and particle number one over temperature equals the derivative of entropy with respect to energy, which yields the Boltzmann factor — basis unverified
- [⚠] Claim c4 [theorem]: one mole of independent two-state units at equal occupation has entropy equal to the gas constant times the logarithm of two, 5.763 joules per kelvin per mole — basis unverified
- [⚠] Claim c5 [empirical]: Pauling's count for ice gives R times the logarithm of three halves, 3.37 joules per kelvin per mole, against a measured residual entropy near 3.4 — basis unverified
- Gap: the attribution of the constant and of the formula to Boltzmann and Planck awaits a check against the recorded works and a check of the primary papers
- Gap: the report that the formula is carved on Boltzmann’s tombstone needs a source before publication
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 248 Fluctuation–dissipation theorem  (score 10)

- [ ] Date: 1905–1957 — status attributed, basis einstein1905b
- [  ] Secondary date: Harry Nyquist (1928) — basis nyquist1928
- [ ] Person: Albert Einstein — author, basis einstein1905b
- [⚠] Person: Harry Nyquist — author, basis unverified
- [ ] Person: Herbert Callen — author, basis callen1951
- [ ] Person: Theodore Welton — author, basis callen1951
- [⚠] Person: Ryogo Kubo — author, basis unverified
- [⚠] Claim c1 [theorem]: the susceptibility equals beta times the variance of the fluctuating quantity — basis unverified
- [⚠] Claim c2 [theorem]: the power spectral density of the fluctuations at angular frequency omega equals two k T over omega times the imaginary part of the susceptibility — basis unverified
- [⚠] Claim c3 [theorem]: a resistor of resistance R produces a mean square voltage of four k T R times the bandwidth — basis unverified
- [⚠] Claim c4 [theorem]: a bead in a harmonic trap of stiffness k has variance k T over k, which is two nanometres for a trap of one piconewton per micrometre at room temperature — basis unverified
- Gap: the attributions to Einstein, Nyquist, Callen, Welton and Kubo await a check against the recorded works, and the precise division of credit between Nyquist and Johnson should be checked
- Gap: the quantum form of the theorem is mentioned only in passing and needs review by a statistical physicist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 006 Euclid’s proof of infinitely many primes  (score 9)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [⚠] Claim c1 [theorem]: for any finite list of distinct primes, the product of the list plus one has a prime factor that is not on the list — basis unverified
- [⚠] Claim c2 [theorem]: prime numbers are more than any assigned multitude, so no finite set contains every prime — basis unverified
- [⚠] Claim c3 [empirical]: the first five Euclid numbers are prime and the sixth is composite, so the construction yields a prime factor rather than a prime — basis unverified
- [⚠] Claim c4 [theorem]: the new prime is no larger than the product plus one, which is an honest bound that grows far faster than the truth — basis unverified
- [⚠] Claim c5 [analogy]: the shape of the argument, building from a list an object the list omits, reappears in the diagonal argument of Cantor and in the computable functions of Turing — basis unverified
- Gap: the claim that Euclid’s version uses the least common multiple rather than the product needs checking against a translation of the Elements
- Gap: the account of this argument as the ancestor of diagonal proofs is an editorial judgement and needs mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 008 Arithmetic progressions  (score 9)

- [ ] Date: 1st century CE — status attributed, basis ninechapters100
  - Note: the body declines a discovery date; the earliest problem text in the bibliography is the Nine Chapters, c. 100 CE
- [⚠] Claim c1 [definition]: the term at position n equals the first term plus n minus one times the common difference — basis unverified
- [⚠] Claim c2 [theorem]: the sum of the first n terms equals n times the first plus last term over two — basis unverified
- [⚠] Claim c3 [theorem]: an arithmetic progression is a single residue class modulo the common difference, travelled in order — basis unverified
- [⚠] Claim c4 [theorem]: if three terms of a progression are prime and all exceed three, the common difference is a multiple of six — basis unverified
- [⚠] Claim c5 [theorem]: every admissible difference carries infinitely many primes, and progressions of primes of every finite length exist — basis unverified
- Gap: the historical paragraph identifies no specific source for the summation formula and awaits a check against the sources the entry names before it can advance
- Gap: the claim that second differences vanish is stated for the discrete case and should be checked by a reviewer against the finite-difference convention used elsewhere in the book
- Gap: no date is recorded here by design: an arithmetic progression is a definition, and the closed form appears in Egyptian, Babylonian, Indian and Chinese problem texts, so no single earliest statement can be dated without a source-by-source comparison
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
- Gap: the pre-history of compounding in commercial arithmetic is summarised without a source and awaits a check against the sources the entry names
- Gap: the summary of Malthus needs checking against the 1798 text before the entry advances
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 011 Divergence of the harmonic series  (score 9)

- [ ] Date: 14th century — status attributed, basis oresme1350
- [ ] Person: Oresme — author, basis oresme1350
- [ ] Person: Euler — author, basis euler1737
- [⚠] Claim c1 [theorem]: the harmonic series diverges, because for every bound there is a partial sum greater than it — basis unverified
- [⚠] Claim c2 [theorem]: every block of doubling length contributes at least a half, so the running total has no bound — basis unverified
- [⚠] Claim c3 [theorem]: adding the bounds gives a partial sum above one plus m over two, so the sum grows like a logarithm — basis unverified
- [⚠] Claim c4 [theorem]: the sum of one over n to the s converges when s exceeds one and diverges when s is at most one — basis unverified
- [⚠] Claim c5 [theorem]: the sum of the reciprocals of the primes diverges, which strengthens the statement that there are infinitely many primes — basis unverified
- Gap: the attribution of the grouping proof to Nicole Oresme rests on manuscript scholarship that needs its recorded source checked
- Gap: the claim about Euler’s 1737 paper on the reciprocals of the primes needs checking against the paper
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 015 Golden ratio  (score 9)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid300bce
- [ ] Person: Pacioli — author, basis pacioli1509
- [⚠] Claim c1 [definition]: phi is the positive root of x squared minus x minus one, and the same equation rearranged gives phi squared equals phi plus one — basis unverified
- [⚠] Claim c2 [theorem]: phi is irrational, since a monic quadratic with integer coefficients has no rational root here — basis unverified
- [⚠] Claim c3 [theorem]: phi is the fixed point of the map sending x to one plus one over x, and the derivative there has magnitude about nought point three eight two, which is why the iteration converges — basis unverified
- [⚠] Claim c4 [theorem]: the ratio of the diagonal to the side of a regular pentagon is exactly phi — basis unverified
- [⚠] Claim c5 [empirical]: claims that a particular building uses the ratio are measurement claims about the building, settled by measurement rather than by the algebra — basis unverified
- Gap: the attribution of the name and the details of Pacioli’s text await a check against the sources the entry names
- Gap: the fixed-point convergence argument needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 017 Quadratic formula  (score 9)

- [ ] Date: early 2nd millennium BCE — status attributed, basis boyer2011
- [ ] Person: Al-Khwārizmī — author, basis alkhwarizmi820
- [ ] Person: Viète — author, basis viete1591
- [⚠] Person: Descartes — author, basis unverified
- [⚠] Claim c1 [theorem]: the formula returns both solutions of a quadratic equation, one for each choice of sign — basis unverified
- [⚠] Claim c2 [theorem]: the sign of the discriminant decides whether the roots are real and distinct, repeated, or a complex conjugate pair — basis unverified
- [⚠] Claim c3 [theorem]: completing the square shifts the unknown to the axis of symmetry and leaves a square equal to a number — basis unverified
- [⚠] Claim c4 [empirical]: when the squared coefficient greatly exceeds four times the product, the formula subtracts nearly equal numbers and loses accuracy — basis unverified
- Gap: the Babylonian and al-Khwārizmī material awaits a check against the sources the entry names, especially the tablet dates
- Gap: the numerical-conditioning paragraph should be reviewed against a standard floating-point reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 018 Viète’s formulas  (score 9)

- [ ] Date: 1591 — status attributed, basis viete1591
- [ ] Person: François Viète — author, basis viete1591
- [ ] Person: Albert Girard — independent, basis girard1629
- [⚠] Person: Newton — populariser, basis unverified
- [⚠] Claim c1 [theorem]: the two roots of a quadratic sum to minus b over a and multiply to c over a — basis unverified
- [⚠] Claim c2 [theorem]: each coefficient of a degree n polynomial is an elementary symmetric function of its roots, with alternating signs — basis unverified
- [⚠] Claim c3 [theorem]: every symmetric polynomial expression in the roots can be rewritten in terms of the coefficients — basis unverified
- [⚠] Claim c4 [theorem]: the eigenvalues of a two by two matrix sum to its trace and multiply to its determinant — basis unverified
- Gap: the Viète, Girard and Newton attributions await a check against the recorded works, including the 1591 and 1707 publication details
- Gap: the matrix paragraph needs a linear-algebra review to confirm the characteristic-polynomial convention used
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
- Gap: the Waring and Lagrange publication details await a check against the recorded works, as does the Indian interpolation material
- Gap: the Runge example numbers should be checked against a numerical-analysis reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
- Gap: the attributions to de Moivre, Legendre and Poincaré need primary-source checking before the discovery section can advance
- Gap: the general n-set form is stated and used but its derivation is only sketched
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 024 Catalan numbers  (score 9)

- [ ] Date: 1750s — status attributed, basis segner1758
- [⚠] Person: Leonhard Euler — author, basis unverified
- [ ] Person: Johann Andreas Segner — author, basis segner1758
- [ ] Person: Eugène Charles Catalan — independent, basis catalan1838
- [⚠] Claim c1 [theorem]: the nth Catalan number equals the central binomial coefficient divided by n plus one — basis unverified
- [⚠] Claim c2 [theorem]: the Catalan numbers count triangulations of a polygon, balanced bracketings and lattice routes that stay below the diagonal — basis unverified
- [⚠] Claim c3 [theorem]: every Catalan object splits into a left and a right part of the same kind, which gives a convolution recurrence — basis unverified
- [⚠] Claim c4 [theorem]: the closed form comes from solving the quadratic equation satisfied by the generating function — basis unverified
- Gap: the dates and priority for Euler, Segner and Catalan await a check against the recorded works before the discovery section can advance
- Gap: the generating-function solution of the Catalan recurrence is quoted without its full derivation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 026 Möbius inversion  (score 9)

- [ ] Date: 1832 — status attested, basis mobius1832
- [ ] Person: Möbius — author, basis mobius1832
- [⚠] Claim c1 [theorem]: a sum of a function over the divisors of a number can be undone by a signed sum over the same divisors weighted by the Möbius function — basis unverified
- [⚠] Claim c2 [definition]: the Möbius function is zero on numbers with a repeated prime factor and otherwise plus or minus one according to the number of prime factors — basis unverified
- [⚠] Claim c3 [theorem]: the sum of the Möbius function over the divisors of a number is one when the number is one and zero otherwise — basis unverified
- [⚠] Claim c4 [theorem]: the sum of the totients of the divisors of n is n — basis unverified
- [⚠] Claim c5 [theorem]: the Möbius function is the coefficient sequence of the reciprocal of the zeta function — basis unverified
- Gap: the 1832 Möbius paper and the priority of the totient relation await a check against the recorded works
- Gap: the equivalence between the prime number theorem and the growth of the partial sums of the Möbius function is stated without proof
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 030 Ramsey’s theorem  (score 9)

- [ ] Date: 1930 — status attested, basis ramsey1930
- [  ] Secondary date: Erdős and Szekeres (1935) — basis erdos1935
- [ ] Person: Frank Ramsey — author, basis ramsey1930
- [ ] Person: Erdős — independent, basis erdos1935
- [ ] Person: Szekeres — independent, basis erdos1935
- [⚠] Claim c1 [theorem]: for every pair of pattern sizes there is a least number of vertices that forces one pattern or the other in any two-colouring — basis unverified
- [⚠] Claim c2 [theorem]: six vertices force three mutual acquaintances or three mutual strangers, and five vertices do not — basis unverified
- [⚠] Claim c3 [proof-sketch]: one vertex and a pigeonhole argument give a recurrence bounding each Ramsey number by the two smaller ones — basis unverified
- [⚠] Claim c4 [empirical]: the exact value for five and five is unknown, with published bounds leaving it between forty-three and forty-eight — basis unverified
- Gap: the attribution of the party puzzle and the early computations of small Ramsey numbers await a check against the recorded works before they can be stated as settled history
- Gap: the bounds quoted for R of five and five need a dated source record before publication
- Gap: the Paris–Harrington statement is summarised here and needs review by a logician
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 036 Law of cosines  (score 9)

- [ ] Date: c. 300 BCE — status attributed, basis euclid1908
- [ ] Person: Euclid — author, basis euclid1908
- [⚠] Claim c1 [theorem]: the square on one side equals the sum of the squares on the other two minus twice their product times the cosine of the angle between them — basis unverified
- [⚠] Claim c2 [theorem]: at a right angle the correction vanishes and the Pythagorean theorem returns — basis unverified
- [⚠] Claim c3 [theorem]: rearranged, three measured lengths give an angle, and a negative cosine is the arithmetic form of the third side squared exceeding the sum of the other two — basis unverified
- [⚠] Claim c4 [theorem]: the same equation gives the squared length of a difference of two vectors wherever an inner product exists — basis unverified
- [⚠] Claim c5 [analogy]: the correction is the shadow one side casts on the other, counted twice — basis unverified
- Gap: the correspondence between Euclid II.12 and II.13 and the modern algebraic form needs primary-source checking
- Gap: the numerical examples are quoted to four decimal places and need independent verification
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 037 Heron’s formula  (score 9)

- [ ] Date: 1st century — status attributed, basis heron1903
- [  ] Secondary date: Brahmagupta (600) — basis brahmagupta628
- [ ] Person: Heron of Alexandria — author, basis heron1903
- [ ] Person: Brahmagupta — independent, basis brahmagupta628
- [⚠] Claim c1 [theorem]: the area of a triangle equals the square root of the semiperimeter times the three amounts by which the semiperimeter exceeds each side — basis unverified
- [⚠] Claim c2 [theorem]: the product under the root is negative exactly when the three lengths form no triangle — basis unverified
- [⚠] Claim c3 [theorem]: sixteen times the area squared factorises into the four semiperimeter factors — basis unverified
- [⚠] Claim c4 [theorem]: for a fixed perimeter the equilateral triangle encloses the largest area — basis unverified
- [⚠] Claim c5 [theorem]: four sides do not determine a quadrilateral, so no function of four sides gives its area, except in the cyclic case — basis unverified
- Gap: the date of the Metrica and the circumstances of its rediscovery need primary-source checking
- Gap: the numerical claims, including the sixteen-area-squared identity, need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 045 Pick’s theorem  (score 9)

- [ ] Date: 1899 — status attested, basis pick1899
- [ ] Person: Georg Pick — author, basis pick1899
- [⚠] Claim c1 [theorem]: the area of a simple lattice polygon without holes equals the number of interior lattice points plus half the number on the boundary minus one — basis unverified
- [⚠] Claim c2 [theorem]: the area of a simple square-lattice polygon is always an integer or a half-integer — basis unverified
- [⚠] Claim c3 [proof-sketch]: the count is additive under gluing along a lattice edge, because points on the shared edge become interior and the changes compensate — basis unverified
- [⚠] Claim c4 [theorem]: in three dimensions the counts of interior and boundary lattice points do not determine a polyhedron's volume — basis unverified
- [⚠] Claim c5 [theorem]: a version for a polygon with holes needs an extra topological correction — basis unverified
- Gap: the sources for Pick’s original paper and later expositions have not yet been checked
- Gap: the proof sketch needs independent mathematical review, especially its treatment of lattice cuts
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 058 L’Hôpital’s rule  (score 9)

- [ ] Date: 1696 — status disputed, basis lhopital1696
- [ ] Person: Guillaume de l’Hôpital — author, basis lhopital1696
- [⚠] Person: Johann Bernoulli — independent, basis unverified
- [ ] Person: Cauchy — independent, basis cauchy1823
- [⚠] Claim c1 [theorem]: if two functions both vanish or both grow without bound and the ratio of their derivatives has a limit, the ratio of the functions has the same limit — basis unverified
- [⚠] Claim c2 [proof-sketch]: Cauchy's mean value theorem traps the ratio of the functions between derivatives at an intermediate point — basis unverified
- [⚠] Claim c3 [theorem]: the implication runs one way only, since a function can have a limit while the ratio of derivatives oscillates — basis unverified
- [⚠] Claim c4 [theorem]: repeated application orders the growth of logarithms, powers and exponentials — basis unverified
- Gap: the terms of the 1694 arrangement between l’Hôpital and Johann Bernoulli, and the date of Cauchy’s proof, await a check against the recorded works
- Gap: the oscillation example in the demonstration needs independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 060 Lebesgue integral  (score 9)

- [ ] Date: 1902 — status attested, basis lebesgue1902
- [ ] Person: Henri Lebesgue — author, basis lebesgue1902
- [⚠] Claim c1 [definition]: the integral is built by partitioning the range and measuring the level sets of the function — basis unverified
- [⚠] Claim c2 [theorem]: the construction agrees with the Riemann integral whenever the latter exists — basis unverified
- [⚠] Claim c3 [theorem]: two functions that differ on a set of measure zero have the same integral — basis unverified
- [⚠] Claim c4 [theorem]: the space of integrable functions is complete in its norm — basis unverified
- [⚠] Claim c5 [theorem]: the function that is one on the rationals and zero elsewhere has integral zero — basis unverified
- Gap: the relation between Lebesgue’s 1902 thesis and earlier range-partitioning arguments awaits a check against the recorded works
- Gap: the completeness and convergence claims attached to L¹ need independent mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 066 Euler’s formula  (score 9)

- [ ] Date: 1748 — status attested, basis euler1748
- [ ] Person: Leonhard Euler — author, basis euler1748
- [⚠] Person: Gottfried Wilhelm Leibniz — critic, basis unverified
- [⚠] Person: Johann Bernoulli — critic, basis unverified
- [ ] Claim c1 [theorem]: e to the power i x equals cosine x plus i sine x for every real x — basis euler1748
- [ ] Claim c2 [theorem]: the exponential of an imaginary number stays exactly one unit from the origin — basis euler1748
- [⚠] Claim c3 [theorem]: a point whose velocity is its position turned through a right angle, at constant speed, moves in a circle — basis unverified
- [⚠] Claim c4 [theorem]: the cosine addition formula is the multiplication table of the circle — basis unverified
- [⚠] Claim c5 [model]: a circuit with a capacitor and an inductor can be solved as a network of resistors by using complex impedance — basis unverified
- Gap: the Leibniz and Bernoulli positions and the 1748 and 1749 publication dates need primary-source checking
- Gap: the impedance and quantum examples are stated without derivation and need a physics review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 069 De Moivre’s theorem  (score 9)

- [ ] Date: 1707–1730 — status attributed, basis demoivre1707
- [ ] Person: Abraham De Moivre — author, basis demoivre1730
- [⚠] Claim c1 [theorem]: cosine theta plus i sine theta raised to the power n equals cosine n theta plus i sine n theta — basis unverified
- [⚠] Claim c2 [theorem]: the identity holds only for whole-number powers; a fractional power silently chooses one root — basis unverified
- [⚠] Claim c3 [theorem]: raising a unit complex number to a power repeats a rotation — basis unverified
- [⚠] Claim c4 [theorem]: the real part of the expansion makes cosine n theta a polynomial of degree n in cosine theta — basis unverified
- [⚠] Claim c5 [theorem]: running the theorem backwards divides an angle and gives n roots of a nonzero complex number — basis unverified
- Gap: the 1707 and 1730 publication details and the attribution to De Moivre need checking against primary sources
- Gap: the Chebyshev approximation remark needs a numerical-analysis review to confirm the error-spreading claim
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 070 Roots of unity  (score 9)

- [ ] Date: 1801–1837 — status attributed, basis gauss1801
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [ ] Person: Pierre Wantzel — author, basis wantzel1837
- [⚠] Claim c1 [theorem]: the equation z to the n equals one has exactly n distinct solutions, at equal angles on the unit circle — basis unverified
- [⚠] Claim c2 [theorem]: the roots form a cyclic group of order n under multiplication — basis unverified
- [⚠] Claim c3 [theorem]: the sum of all n roots of unity is zero — basis unverified
- [⚠] Claim c4 [theorem]: a regular n-sided polygon is constructible with ruler and compass exactly when n is a power of two times a product of distinct Fermat primes — basis unverified
- [⚠] Claim c5 [theorem]: the roots of unity are the basis of the discrete Fourier transform — basis unverified
- Gap: the Gauss and Wantzel attributions and the 1801 and 1837 dates need primary-source checking
- Gap: the claim about Kummer's use of cyclotomic fields is stated without a citation and needs a number-theory review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 071 Complex logarithm  (score 9)

- [ ] Date: 1851 — status attributed, basis riemann1851
- [ ] Person: Leonhard Euler — author, basis euler1749
- [ ] Person: Bernhard Riemann — author, basis riemann1851
- [⚠] Claim c1 [definition]: the logarithm of a nonzero complex number is the natural logarithm of its modulus plus i times its argument plus two pi k — basis unverified
- [⚠] Claim c2 [theorem]: each member of the family is an exact logarithm, because exponentiating it returns the number — basis unverified
- [⚠] Claim c3 [theorem]: the rule that a logarithm of a product is the sum of the logarithms can fail by a multiple of two pi i — basis unverified
- [⚠] Claim c4 [theorem]: no continuous single-valued logarithm exists on the plane with the origin removed — basis unverified
- [⚠] Claim c5 [theorem]: the ambiguity of the logarithm measures how many times a path goes round the origin — basis unverified
- Gap: the Euler and Riemann attributions and their publication dates need primary-source checking
- Gap: the claim that no continuous logarithm exists on the punctured plane rests on the loop integral and needs a topology review note
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 073 Cauchy integral theorem  (score 9)

- [ ] Date: 1820s — status attributed, basis cauchy1825
- [ ] Person: Augustin-Louis Cauchy — author, basis cauchy1825
- [ ] Person: Édouard Goursat — author, basis goursat1900
- [⚠] Claim c1 [theorem]: the integral of an analytic function once around a closed contour is zero — basis unverified
- [⚠] Claim c2 [theorem]: the integral of an analytic function depends on the endpoints of the path, not on the path — basis unverified
- [⚠] Claim c3 [theorem]: the integral of one over z around the unit circle is two pi i — basis unverified
- [⚠] Claim c4 [theorem]: when the domain has holes, the integral around the outer boundary equals the sum of the integrals around the holes — basis unverified
- Gap: the proof given is the Green’s theorem route, which assumes continuous partial derivatives; Goursat’s removal of that hypothesis is described but not proved
- Gap: the multiply connected version is stated without a diagram or a full proof
- Gap: Cauchy’s exact publication sequence needs checking against primary sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 075 Liouville’s theorem  (score 9)

- [ ] Date: 1840s — status attributed, basis liouville1847
- [ ] Person: Joseph Liouville — author, basis liouville1847
- [⚠] Claim c1 [theorem]: an entire function whose modulus is bounded by a fixed number must be constant — basis unverified
- [⚠] Claim c2 [theorem]: the derivative at a point is bounded by the maximum on a circle divided by the radius, so a free choice of radius forces the derivative to zero — basis unverified
- [⚠] Claim c3 [theorem]: a nonconstant polynomial has a zero, because one over it would otherwise be a bounded entire function — basis unverified
- [⚠] Claim c4 [theorem]: a bounded entire function extends over the point at infinity, and a function analytic on the whole sphere is constant — basis unverified
- Gap: the proof uses the differentiation formula without deriving it, and the passage from zero derivative everywhere to constancy is asserted for a connected domain
- Gap: the attribution to Liouville rests on lecture use rather than a publication and needs a source check
- Gap: the fundamental theorem of algebra argument needs independent review for the multiplicity step
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 081 Modular arithmetic  (score 9)

- [ ] Date: 1801 — status attested, basis gauss1801
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [⚠] Claim c1 [definition]: a is congruent to b modulo n exactly when n divides the difference a minus b — basis unverified
- [⚠] Claim c2 [theorem]: congruence is an equivalence relation, so the integers split into n residue classes — basis unverified
- [⚠] Claim c3 [theorem]: addition and multiplication respect congruence, so a sum or product can be computed from the residues — basis unverified
- [⚠] Claim c4 [theorem]: division by a class that shares a factor with the modulus fails, and cancellation is then invalid — basis unverified
- [⚠] Claim c5 [theorem]: the residue classes modulo n form a commutative ring under the inherited operations — basis unverified
- Gap: the attribution of the congruence notation to the Disquisitiones of 1801 needs its recorded source checked
- Gap: the ISBN-10 check-digit weights and its error-detecting claims need a standards reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 084 Chinese remainder theorem  (score 9)

- [ ] Date: 3rd–5th century — status disputed, basis martzloff1997
- [  ] Secondary date: Qin Jiushao (1247) — basis qin1247
- [  ] Secondary date: Carl Friedrich Gauss (1801) — basis gauss1801
- [ ] Person: Qin Jiushao — author, basis qin1247
- [ ] Person: Carl Friedrich Gauss — author, basis gauss1801
- [⚠] Claim c1 [theorem]: a system of congruences with pairwise coprime moduli has exactly one solution modulo their product — basis unverified
- [⚠] Claim c2 [theorem]: when the moduli are not pairwise coprime a solution exists exactly when each greatest common divisor divides the difference of the two remainders — basis unverified
- [⚠] Claim c3 [theorem]: the map from a residue modulo the product to the tuple of its residues is an isomorphism of rings — basis unverified
- [⚠] Claim c4 [model]: arithmetic modulo a large number can be split into arithmetic modulo its prime-power factors, done in parallel and recombined — basis unverified
- [⚠] Claim c5 [theorem]: for coprime ideals the same statement holds in any commutative ring, and in a polynomial ring it becomes Lagrange interpolation — basis unverified
- Gap: the date of the Sunzi Suanjing and the attribution of the general algorithm to Qin Jiushao need sinological sources
- Gap: the estimate that recombination is about four times faster for RSA decryption needs a measured reference
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 099 Rank–nullity theorem  (score 9)

- [ ] Date: 19th century — status attributed, basis boyer2011
- [⚠] Claim c1 [theorem]: the rank plus the nullity equals the dimension of the domain — basis unverified
- [⚠] Claim c2 [definition]: the rank is the dimension of the image and the nullity is the dimension of the kernel — basis unverified
- [⚠] Claim c3 [proof-sketch]: extending a basis of the kernel to a basis of the whole space proves the theorem — basis unverified
- [⚠] Claim c4 [theorem]: the solution set of a consistent system is a translate of the kernel — basis unverified
- [⚠] Claim c5 [theorem]: a system with more unknowns than equations can never have a unique solution — basis unverified
- Gap: a precise first attribution of the theorem needs checking against nineteenth- and twentieth-century sources
- Gap: the proof sketch needs independent mathematical review before the entry advances
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 107 Cholesky decomposition  (score 9)

- [ ] Date: 1924 — status attributed, basis cholesky1924
- [ ] Person: André-Louis Cholesky — author, basis cholesky1924
- [⚠] Claim c1 [theorem]: a real symmetric positive-definite matrix has a unique lower triangular factor with a positive diagonal whose product with its transpose is the matrix — basis unverified
- [⚠] Claim c2 [theorem]: a symmetric matrix is positive definite exactly when all its eigenvalues are positive, and exactly when all its leading principal minors are positive — basis unverified
- [⚠] Claim c3 [theorem]: the run fails at a specific entry when the matrix is not positive definite, so the factorisation is a decomposition and a test at once — basis unverified
- [⚠] Claim c4 [theorem]: the change of variable by the transpose of L turns the quadratic form into a sum of squares — basis unverified
- [⚠] Claim c5 [theorem]: if z has independent unit-variance entries then the covariance of L z is A, and the squared diagonal entry is the variance left after the earlier variables — basis unverified
- Gap: the account of Cholesky’s career and the 1924 publication needs a primary source
- Gap: the flop counts and the backward-stability claim need independent numerical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 109 Principal component analysis  (score 9)

- [ ] Date: 1901 — status attributed, basis pearson1901
- [ ] Person: Karl Pearson — author, basis pearson1901
- [ ] Person: Harold Hotelling — author, basis hotelling1933
- [⚠] Claim c1 [theorem]: the directions of greatest variance are the eigenvectors of the covariance matrix, and the variance along each is the matching eigenvalue — basis unverified
- [⚠] Claim c2 [definition]: the covariance matrix is X transpose X over n minus one, of size p by p and symmetric — basis unverified
- [⚠] Claim c3 [theorem]: the components are ordered because each is the maximum of the projected variance subject to unit length — basis unverified
- [⚠] Claim c4 [theorem]: the ratio of the first k eigenvalues to the trace is the fraction of variance carried by the first k components — basis unverified
- [⚠] Claim c5 [theorem]: rescaling the columns changes the eigenvectors, so variables in different units can be dominated by the largest numerical spread — basis unverified
- Gap: Pearson’s 1901 paper and Hotelling’s 1933 paper need to be checked before the discovery section is final
- Gap: the statistical reading needs review by a statistician, since the entry proves a theorem about a matrix and not a claim about a population
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 114 Lagrange’s theorem  (score 9)

- [ ] Date: 1770–71 — status attributed, basis lagrange1770
- [ ] Person: Lagrange — author, basis lagrange1770
- [⚠] Claim c1 [theorem]: The order of a subgroup divides the order of the finite group that contains it — basis unverified
- [⚠] Claim c2 [theorem]: The cosets of a subgroup partition the group into blocks of equal size, so the order of the group is the order of the subgroup times the index — basis unverified
- [⚠] Claim c3 [theorem]: Divisibility is necessary but not sufficient, since a group of order twelve can have no subgroup of order six — basis unverified
- [⚠] Claim c4 [proof-sketch]: A subgroup of index two is normal, because the left and right coset partitions are then the same two sets — basis unverified
- [⚠] Claim c5 [theorem]: Fermat's little theorem follows by applying the theorem to the nonzero residues modulo a prime — basis unverified
- Gap: the exact statement and wording of Lagrange’s 1770–71 result need checking against the memoir
- Gap: the index-two normality argument is sketched rather than written out in full
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 117 Class equation  (score 9)

- [ ] Date: 1897 — status attributed, basis burnside1897
- [ ] Person: Burnside — author, basis burnside1897
- [⚠] Claim c1 [theorem]: The order of a finite group is the size of its centre plus the sum of the indices of the centralisers of one representative from each non-central conjugacy class — basis unverified
- [⚠] Claim c2 [theorem]: Every term divides the order of the group, so in a group of prime-power order the centre has size divisible by the prime — basis unverified
- [⚠] Claim c3 [theorem]: Every group of prime-power order has a non-trivial centre — basis unverified
- [⚠] Claim c4 [theorem]: Every group of order p squared is abelian — basis unverified
- [⚠] Claim c5 [theorem]: The number of irreducible characters of a finite group over the complex numbers equals the number of conjugacy classes — basis unverified
- Gap: the 1897 and 1904 Burnside attributions need checking against the printed sources
- Gap: the classification of groups of order p cubed is quoted, not proved
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 119 First isomorphism theorem  (score 9)

- [ ] Date: 1920s — status attributed, basis noether1927
- [ ] Person: Emmy Noether — author, basis noether1927
- [ ] Person: van der Waerden — populariser, basis waerden1930
- [⚠] Claim c1 [theorem]: The quotient of a group by the kernel of a homomorphism is isomorphic to the image of that homomorphism — basis unverified
- [⚠] Claim c2 [theorem]: The kernel of a homomorphism is always a normal subgroup — basis unverified
- [⚠] Claim c3 [theorem]: Every normal subgroup is the kernel of the quotient map, so every normal subgroup is somebody's kernel — basis unverified
- [⚠] Claim c4 [theorem]: An arbitrary homomorphism is a quotient map followed by an isomorphism followed by an inclusion — basis unverified
- [⚠] Claim c5 [theorem]: Rank and nullity for a linear map are the same theorem, giving the dimension of the space as the dimension of the kernel plus the dimension of the image — basis unverified
- Gap: the attribution to Noether and the route through van der Waerden need checking against the primary papers
- Gap: the claim that the numbering of the isomorphism theorems varies between textbooks is stated from memory and needs a survey of editions
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 128 Yoneda lemma  (score 9)

- [ ] Date: 1950s — status attributed, basis yoneda1954
- [ ] Person: Nobuo Yoneda — author, basis yoneda1954
- [⚠] Claim c1 [theorem]: A natural transformation from the functor of maps out of an object is determined by its value at the identity map of that object — basis unverified
- [⚠] Claim c2 [theorem]: Natural transformations from the maps out of an object to a set-valued functor correspond naturally to the elements of that functor at the object — basis unverified
- [⚠] Claim c3 [theorem]: Two objects that respond in the same natural way to every possible probe are isomorphic — basis unverified
- [⚠] Claim c4 [theorem]: A category embeds fully faithfully into a larger category of set-valued functors, where objects are replaced by their full networks of maps — basis unverified
- [⚠] Claim c5 [theorem]: In the category of sets, maps from a one-element set to a set correspond one to one with the elements of that set — basis unverified
- Gap: primary and secondary historical sources on Yoneda’s formulation and category theory have not yet been checked
- Gap: an independent category-theory review is required for the covariant and contravariant terminology
- Gap: the spoken description needs review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 129 Euler characteristic  (score 9)

- [ ] Date: mid-18th century — status attributed, basis euler1758
- [ ] Person: Leonhard Euler — author, basis euler1758
- [⚠] Claim c1 [theorem]: for a convex polyhedron the alternating count of vertices, edges and faces is two — basis unverified
- [⚠] Claim c2 [theorem]: the alternating count is the same for every finite decomposition of the same space — basis unverified
- [⚠] Claim c3 [theorem]: a closed orientable surface with a given number of handles has characteristic two minus twice that number — basis unverified
- [⚠] Claim c4 [theorem]: the count equals the number of connected pieces minus the number of independent loops plus the number of enclosed voids — basis unverified
- [⚠] Claim c5 [theorem]: a simple connected planar graph has at most three times as many edges as vertices, minus six — basis unverified
- Gap: the publication history of the polyhedron formula and the attribution of the alternating-sum definition need primary sources
- Gap: the cell counts given for the torus, the Klein bottle and the projective plane need a reviewer’s check against standard cell structures
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 135 Hairy-ball theorem  (score 9)

- [ ] Date: 1926 — status attributed, basis hopf1927
  - Note: 1926 is the submission; the basis is the 1927 publication
- [  ] Secondary date: Henri Poincaré (1880) — basis poincare1881
- [ ] Person: Heinz Hopf — author, basis hopf1927
- [ ] Person: Henri Poincaré — independent, basis poincare1881
- [⚠] Claim c1 [theorem]: every continuous tangent vector field on an even-dimensional sphere has at least one zero — basis unverified
- [⚠] Claim c2 [theorem]: the sum of the indices of the zeros equals the Euler characteristic of the surface — basis unverified
- [⚠] Claim c3 [theorem]: a zero of index plus one cannot disappear while the field changes continuously — basis unverified
- [⚠] Claim c4 [theorem]: a closed manifold admits a field with no zeros exactly when its Euler characteristic vanishes — basis unverified
- [⚠] Claim c5 [theorem]: the three-sphere carries a continuous tangent field with no zeros — basis unverified
- Gap: the attribution of the index-sum theorem to Hopf, and its relation to Poincaré’s earlier index theory for planar flows, await a check against the recorded works
- Gap: the origin and first appearance of the name hairy-ball theorem are not established here
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 170 Turing machine  (score 9)

- [ ] Date: 1936 — status attested, basis turing1936
- [ ] Person: Alan Turing — author, basis turing1936
- [ ] Person: Emil Post — independent, basis post1936
- [⚠] Claim c1 [definition]: a Turing machine is fixed by a finite set of states, a finite tape alphabet containing a blank, a start state and a transition rule — basis unverified
- [⚠] Claim c2 [definition]: the transition rule maps a state and a read symbol to a new state, a written symbol and a direction, and where it is undefined the machine stops — basis unverified
- [⚠] Claim c3 [definition]: a configuration is the state together with the tape contents and the head position, and a run is a sequence of configurations — basis unverified
- [⚠] Claim c4 [theorem]: because the transition table is a finite string it can be written on a tape, so one universal machine can carry out any computation that any other machine can carry out — basis unverified
- [⚠] Claim c5 [theorem]: richer models with more tapes, more heads or a two-dimensional grid of cells can each be simulated by the basic machine with a polynomial slowdown — basis unverified
- Gap: the details of Turing’s 1936 paper and of Post’s independent model come from secondary summaries and have not been checked against the recorded works
- Gap: the claim about the route from the universal machine to stored-program design is stated cautiously and needs historical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 172 Halting problem  (score 9)

- [ ] Date: 1936 — status attested, basis turing1936
- [ ] Person: Alan Turing — author, basis turing1936
- [ ] Person: Alonzo Church — independent, basis church1936
- [⚠] Claim c1 [theorem]: there is no Turing machine which, given a description of a machine and an input, always halts and answers yes exactly when the machine halts on that input — basis unverified
- [⚠] Claim c2 [theorem]: the halting set is computably enumerable, since running the program gives a yes in finite time when it halts, while no certificate of non-halting is available in finite time for every input — basis unverified
- [⚠] Claim c3 [theorem]: fixing a number of steps makes the question decidable, so the impossibility comes from the absence of a bound rather than from any inability to simulate — basis unverified
- [⚠] Claim c4 [proof-sketch]: a machine built from a supposed decider halts exactly when the decider says it does not, so the decider is refuted on the pair consisting of that machine and its own description — basis unverified
- [⚠] Claim c5 [theorem]: no general termination checker can exist, and the same argument rules out a perfect detector of malicious software — basis unverified
- Gap: the account of Turing’s 1936 proof, including his term circular machine, needs primary-source checking
- Gap: the claim that no proof decides the general case is a theorem about Turing machines and its transfer to informal algorithms rests on a thesis that needs review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 174 Gödel’s second incompleteness theorem  (score 9)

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
- [⚠] Claim c5 [theorem]: Löb's theorem states that if the system proves that provability of a sentence implies the sentence, then it proves the sentence, and the second theorem is the case of the contradiction — basis unverified
- Gap: the sketch of Gödel’s 1931 statement of the second theorem, and the exact form of his derivability assumptions, need primary-source checking
- Gap: the claim that set theory proves the consistency of arithmetic needs a precise statement of the metatheory and a model-theory review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 178 Laplace transform  (score 9)

- [ ] Date: 19th century — status attributed, basis laplace1812
- [ ] Person: Pierre-Simon Laplace — author, basis laplace1812
- [ ] Person: Oliver Heaviside — author, basis heaviside1893
- [⚠] Claim c1 [definition]: the transform pairs a function of time from zero onward with a function of a complex rate, by integrating the signal against a decaying exponential — basis unverified
- [⚠] Claim c2 [theorem]: differentiation becomes multiplication, because integration by parts gives the transform of a derivative as the rate times the transform minus the initial value — basis unverified
- [⚠] Claim c3 [theorem]: the transform of a convolution is the product of the transforms, so cascaded systems multiply their transfer functions — basis unverified
- [⚠] Claim c4 [definition]: the transform exists on the half-plane where the real part of the rate exceeds the abscissa of convergence — basis unverified
- [⚠] Claim c5 [theorem]: the poles of the transform sit at the exponential rates of the signal, so behaviour in time becomes location in the plane — basis unverified
- Gap: the Laplace and Heaviside attributions and the dates of the operational calculus await a check against the recorded works
- Gap: the convergence condition is stated only for exponentially bounded signals and needs a fuller review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 179 Sturm–Liouville theory  (score 9)

- [ ] Date: 1836 — status attested, basis sturm1836
- [  ] Secondary date: Joseph Liouville (1836) — basis liouville1836
- [ ] Person: Jacques Charles François Sturm — author, basis sturm1836
- [ ] Person: Joseph Liouville — author, basis liouville1836
- [⚠] Claim c1 [theorem]: a second-order equation in self-adjoint form with two boundary conditions produces a discrete sequence of eigenvalues and eigenfunctions orthogonal with respect to a weight — basis unverified
- [⚠] Claim c2 [theorem]: the boundary conditions make the operator symmetric, and symmetry yields real eigenvalues and orthogonal eigenfunctions — basis unverified
- [⚠] Claim c3 [theorem]: the nth eigenfunction has exactly n minus one interior zeros — basis unverified
- [⚠] Claim c4 [theorem]: on the unit interval with Dirichlet conditions the eigenfunctions are sine of n pi x and the eigenvalues are n squared pi squared — basis unverified
- [⚠] Claim c5 [theorem]: the Rayleigh quotient makes the first eigenvalue the least value of the integral of y prime squared divided by the integral of y squared — basis unverified
- Gap: the 1836 Sturm and Liouville papers and their relation to Fourier’s earlier work need primary-source checks
- Gap: the zero-count statement attributed to Sturm needs its hypotheses stated precisely
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 183 Heat equation  (score 9)

- [ ] Date: 1807–1822 — status attributed, basis fourier1822
  - Note: 1807 is the year the memoir was presented; the basis is the 1822 publication
- [ ] Person: Joseph Fourier — author, basis fourier1822
- [⚠] Claim c1 [definition]: the rate of change of temperature at a point equals the thermal diffusivity times the Laplacian of the temperature — basis unverified
- [⚠] Claim c2 [theorem]: a sinusoidal profile keeps its shape and decays at a rate equal to the diffusivity times the square of the wavenumber — basis unverified
- [⚠] Claim c3 [theorem]: halving the wavelength makes a feature decay four times faster — basis unverified
- [⚠] Claim c4 [theorem]: the equation cannot be run backwards stably, because replacing time by minus time gives an equation whose solutions grow — basis unverified
- [⚠] Claim c5 [theorem]: the Green's function of the heat equation on the whole line is the Gaussian kernel, which is also the transition density of Brownian motion — basis unverified
- Gap: the attribution of the 1807 memoir and the 1822 book awaits a check against the recorded works and a check against Fourier’s own text
- Gap: the decay times assume a constant diffusivity for copper, which holds only over a limited temperature range
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 195 Kepler’s third law  (score 9)

- [ ] Date: 1610s — status attributed, basis kepler1619
- [ ] Person: Johannes Kepler — author, basis kepler1619
- [ ] Person: Isaac Newton — author, basis newton1687
- [⚠] Claim c1 [empirical]: the square of an orbit's period is proportional to the cube of its semi-major axis — basis unverified
- [⚠] Claim c2 [theorem]: for Newtonian gravity the quotient is four pi squared divided by G times the sum of the masses — basis unverified
- [⚠] Claim c3 [theorem]: an exponent of three is the fingerprint of an inverse-square force, since a force going as r to the n gives a squared period going as r to the one minus n — basis unverified
- [⚠] Claim c4 [model]: a moon's period and distance give the mass of the body it circles, which is how the Sun, the planets and the Earth were weighed before G was measured — basis unverified
- [⚠] Claim c5 [empirical]: in spiral galaxies the rotation speed stays roughly constant far out, so the mass grows in proportion to the radius and dark matter was inferred — basis unverified
- Gap: the numerical constants for the Earth, Mars and the Moon come from standard tables and have not been checked against a recorded source
- Gap: the step from the circular-orbit derivation to the general elliptical case needs a mathematical review
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 202 Noether’s theorem  (score 9)

- [ ] Date: 1918 — status attested, basis noether1918
- [ ] Person: Emmy Noether — author, basis noether1918
- [⚠] Claim c1 [theorem]: a continuous transformation that leaves the action unchanged up to a boundary term supplies a conserved quantity — basis unverified
- [⚠] Claim c2 [theorem]: time-translation symmetry gives energy, spatial translation gives linear momentum and rotation gives angular momentum — basis unverified
- [⚠] Claim c3 [theorem]: if the Lagrangian has no explicit time dependence, the Hamiltonian expression is conserved — basis unverified
- [⚠] Claim c4 [theorem]: gauge symmetries lead to a second theorem, identities among the equations rather than one conserved number per symmetry — basis unverified
- [⚠] Claim c5 [theorem]: the theorem predicts the conserved quantity from a symmetry of the formulation before any particular trajectory is known — basis unverified
- Gap: primary and reliable secondary sources on Noether’s 1918 paper and the two theorems have not yet been checked
- Gap: an independent mathematical-physics review is required for the assumptions and field-theory terminology
- Gap: the display-equation descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 231 Canonical commutation relation  (score 9)

- [ ] Date: 1925–1930 — status attributed, basis heisenberg1925
- [  ] Secondary date: Paul Dirac (1925) — basis dirac1925
- [ ] Person: Werner Heisenberg — author, basis heisenberg1925
- [ ] Person: Max Born — author, basis born1925
- [ ] Person: Pascual Jordan — author, basis born1925
- [ ] Person: Paul Dirac — independent, basis dirac1925
- [⚠] Claim c1 [definition]: the commutator of position with its conjugate momentum equals i h bar times the identity operator — basis unverified
- [⚠] Claim c2 [theorem]: in the position representation the commutator applied to a smooth test function returns i h bar times the function, because the two derivative terms cancel — basis unverified
- [⚠] Claim c3 [theorem]: no finite matrices satisfy the relation: the trace of a commutator vanishes, while the trace of i h bar times the identity does not — basis unverified
- [⚠] Claim c4 [theorem]: the uncertainty relation follows from the algebra by Cauchy-Schwarz, with the anticommutator giving a real expectation and the commutator an imaginary one — basis unverified
- [⚠] Claim c5 [theorem]: the Stone-von Neumann theorem shows that an irreducible representation of the relation for finitely many degrees of freedom is unique up to unitary equivalence — basis unverified
- Gap: the derivation is checked only in the position representation, and the domain questions for unbounded operators need a functional-analysis review
- Gap: the attributions to Born, Jordan and Dirac rest on secondary accounts
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 234 Dirac equation  (score 9)

- [ ] Date: 1928–1932 — status attributed, basis dirac1928a
- [ ] Person: Paul Dirac — author, basis dirac1928a
- [⚠] Claim c1 [definition]: the equation is a first-order wave equation for a four-component spinor, built from four gamma matrices that anticommute according to the Minkowski metric — basis unverified
- [⚠] Claim c2 [theorem]: squaring the Dirac operator gives the Klein-Gordon equation, so every component of the spinor satisfies the relativistic wave equation — basis unverified
- [⚠] Claim c3 [theorem]: the gamma matrices are forced by the requirement that the square of the operator be the wave operator, and their dimension fixes the number of components of the field — basis unverified
- [⚠] Claim c4 [theorem]: in the non-relativistic limit the equation reduces to the Pauli equation for a two-component spinor with a gyromagnetic ratio of two — basis unverified
- [⚠] Claim c5 [empirical]: the measured gyromagnetic ratio of the electron is 2.00231930436, and the difference from two is the anomalous magnetic moment — basis unverified
- Gap: the natural-units convention and metric signature are stated in prose, because the expression itself does not encode them
- Gap: the derivation of g equals two from the nonrelativistic limit is summarised rather than carried out
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 237 Bell’s theorem  (score 9)

- [ ] Date: 1964–2022 — status attributed, basis bell1964
- [ ] Person: John Bell — author, basis bell1964
- [⚠] Claim c1 [theorem]: a local hidden-variable model must satisfy the CHSH inequality: the combination of four correlations has magnitude at most two — basis unverified
- [⚠] Claim c2 [theorem]: quantum mechanics predicts settings and entangled states for which the magnitude reaches two times the square root of two — basis unverified
- [⚠] Claim c3 [theorem]: for a fixed hidden variable the CHSH combination is always plus or minus two, and averaging cannot enlarge it — basis unverified
- [⚠] Claim c4 [definition]: local here means local causality: conditional on the hidden variable, the joint outcome probability is a product of response probabilities, each depending only on its own setting — basis unverified
- [⚠] Claim c5 [empirical]: experiments observe correlations that violate the inequality while the relevant loopholes are controlled — basis unverified
- Gap: primary sources for Bell’s 1964 paper, CHSH and modern loophole-free experiments have not yet been checked
- Gap: an independent quantum-foundations review is required for the assumptions behind the CHSH formulation
- Gap: the display-equation descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 249 Jarzynski equality  (score 9)

- [ ] Date: 1997 — status attested, basis jarzynski1997
- [ ] Person: Christopher Jarzynski — author, basis jarzynski1997
- [ ] Person: Gavin Crooks — author, basis crooks1999
- [⚠] Claim c1 [theorem]: the average of e to the power minus beta times the work equals e to the power minus beta times the free-energy difference — basis unverified
- [⚠] Claim c2 [theorem]: the equality holds at every speed of the protocol and is not an approximation that improves as the protocol slows — basis unverified
- [⚠] Claim c3 [theorem]: the average work is at least the free-energy difference, which follows from the convexity of the exponential — basis unverified
- [⚠] Claim c4 [model]: for a Gaussian work distribution the dissipated work is beta times the variance over two, so the mean work exceeds the free-energy difference by that amount — basis unverified
- [⚠] Claim c5 [empirical]: two hundred thousand samples gave an estimate of the free-energy difference about two per cent below the true value, while the mean work was three times too large — basis unverified
- Gap: the 1997 paper and the Crooks refinement await a check against the recorded works, and the single-molecule experiments that tested the equality should be named only once those records exist
- Gap: the treatment of the bath coupling and the definition of work used here should be checked by a statistical physicist
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 250 Landauer’s principle  (score 9)

- [ ] Date: 1961–1982 — status attributed, basis landauer1961
- [ ] Person: Rolf Landauer — author, basis landauer1961
- [ ] Person: Charles Bennett — author, basis bennett1982
- [⚠] Claim c1 [theorem]: erasing one bit costs at least Boltzmann's constant times the temperature times the logarithm of two, delivered to the surroundings as heat — basis unverified
- [⚠] Claim c2 [theorem]: erasure maps two states to one, so the state space halves and the entropy of the memory falls by k times the logarithm of two — basis unverified
- [⚠] Claim c3 [theorem]: if erasure were free the Szilard cycle would be a perpetual motion machine of the second kind — basis unverified
- [⚠] Claim c4 [empirical]: experiments on a colloidal particle in a double well have measured erasure heat approaching the bound as the protocol slows — basis unverified
- [⚠] Claim c5 [empirical]: at room temperature the bound is about 2.9 times ten to the minus 21 joules, some hundred thousand times smaller than a transistor's switching energy — basis unverified
- Gap: the 1961 argument and Bennett’s 1982 reply await a check against the recorded works, and the current dispute over whether the principle is derived or assumed should be given a citation
- Gap: the experimental tests of the bound on colloidal systems are referred to only generically and need named sources
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 251 Lotka–Volterra equations  (score 9)

- [ ] Date: 1925–1926 — status attributed, basis lotka1925
- [  ] Secondary date: Vito Volterra (1926) — basis volterra1926
- [ ] Person: Alfred Lotka — author, basis lotka1925
- [ ] Person: Vito Volterra — independent, basis volterra1926
- [⚠] Claim c1 [definition]: the prey grows at rate alpha times the prey minus beta times prey times predator, and the predator grows at delta times prey times predator minus gamma times predator — basis unverified
- [⚠] Claim c2 [theorem]: the system has a hidden conserved quantity whose level curves are the orbits, so the orbits close — basis unverified
- [⚠] Claim c3 [theorem]: the interior rest point is a centre and not an attractor, so the amplitude is set by the initial condition rather than by the parameters — basis unverified
- [⚠] Claim c4 [theorem]: the time average of the prey over one period equals gamma divided by delta, the density at which the predators break even — basis unverified
- [⚠] Claim c5 [theorem]: adding a logistic self-limitation gives the rest point a negative trace, so the centre becomes a spiral sink and the cycle decays — basis unverified
- Gap: the 1925 and 1926 publications and the Adriatic fisheries motivation await a check against the recorded works before the historical account can be treated as final
- Gap: the claim that the neutral centre is non-generic should be checked against a text on planar dynamical systems
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 002 Mathematical induction  (score 8)

- [ ] Date: 1888–1889 — status attested, basis dedekind1888
- [ ] Person: Richard Dedekind — author, basis dedekind1888
- [ ] Person: Giuseppe Peano — author, basis peano1889
- [ ] Claim c1 [theorem]: a property that contains the first element and is closed under successor contains the whole structure — basis peano1889
- [ ] Claim c2 [theorem]: the base case and the general step together exclude the possibility of a first failure — basis peano1889
- [⚠] Claim c3 [theorem]: the sum of the first n natural numbers equals n times n plus one over two — basis unverified
- [⚠] Claim c4 [theorem]: induction is equivalent to the well-ordering principle for the natural numbers — basis unverified
- [⚠] Claim c5 [theorem]: strong induction is not stronger in logical power over the natural numbers, because ordinary induction can derive it — basis unverified
- [⚠] Claim c6 [definition]: in first-order arithmetic induction becomes an infinite axiom schema, one axiom for each formula substituted for P — basis unverified
- Gap: an independent mathematical review of the proof wording is still required
- Gap: the historical account needs a claim-by-claim check against the cited editions
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 028 Pólya enumeration theorem  (score 8)

- [ ] Date: 1937 — status attested, basis polya1937
- [  ] Secondary date: J. Howard Redfield (1927) — basis redfield1927
- [ ] Person: Pólya — author, basis polya1937
- [ ] Person: J. Howard Redfield — independent, basis redfield1927
- [⚠] Claim c1 [theorem]: the number of orbits of colourings with a given weight profile depends on the action only through its cycle types — basis unverified
- [⚠] Claim c2 [definition]: the cycle index averages the cycle monomials over the elements of the group — basis unverified
- [⚠] Claim c3 [theorem]: substituting a generating function for each cycle variable turns the cycle index into a polynomial whose coefficients count patterns — basis unverified
- [⚠] Claim c4 [empirical]: benzene with two chlorine atoms has three isomers — basis unverified
- Gap: the 1937 Pólya paper and the neglected 1927 Redfield paper await a check against the recorded works
- Gap: the induced action on pairs of vertices that counts graphs is described but not carried out
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 115 Cayley’s theorem  (score 8)

- [ ] Date: 1854 — status attributed, basis cayley1854
- [ ] Person: Cayley — author, basis cayley1854
- [⚠] Claim c1 [theorem]: Every group is isomorphic to a group of permutations of some set — basis unverified
- [⚠] Claim c2 [theorem]: Left multiplication by each element is a distinct permutation of the group, and the map sending an element to that permutation is an injective homomorphism — basis unverified
- [⚠] Claim c3 [theorem]: The embedding puts a group of order n inside a symmetric group of order n factorial, which is far larger than necessary — basis unverified
- [⚠] Claim c4 [theorem]: Since every finite group is a permutation group, algorithms that manipulate permutations apply to a group given only by a multiplication table — basis unverified
- Gap: the exact wording of Cayley’s 1854 statement needs checking against the paper
- Gap: the claim that the minimal faithful degree is a genuine invariant is asserted without proof
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 116 Orbit–stabiliser theorem  (score 8)

- [ ] Date: 1897 — status attributed, basis burnside1897
  - Note: the body declines a discovery event; the Burnside textbook of 1897 presents the theorem in recognisable form
- [ ] Person: Burnside — author, basis burnside1897
- [⚠] Claim c1 [theorem]: The order of a finite group equals the size of the orbit of a point times the size of its stabiliser — basis unverified
- [⚠] Claim c2 [theorem]: The fibres of the orbit map are the left cosets of the stabiliser, so the orbit size is the index of the stabiliser — basis unverified
- [⚠] Claim c3 [theorem]: The twenty-four rotations of the cube give orbit and stabiliser sizes multiplying to twenty-four on five different sets of features — basis unverified
- [⚠] Claim c4 [theorem]: Every orbit size divides the order of the group, which is what makes Burnside's lemma an exact average rather than an approximation — basis unverified
- Gap: the absence of a single originating paper is stated but not documented
- Gap: the body-diagonal stabiliser is described in words and checked by computation, not proved geometrically
- Gap: no paper is recorded for this theorem: the entry says it is the meeting point of coset decomposition and group actions, so a first statement cannot be attributed to one date
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 146 Bayes’ theorem  (score 8)

- [ ] Date: 1763 — status attested, basis bayes1763
- [ ] Person: Thomas Bayes — author, basis bayes1763
- [ ] Person: Richard Price — editor, basis bayes1763
- [⚠] Claim c1 [theorem]: the probability of a hypothesis given the evidence equals the probability of the evidence given the hypothesis times the prior, divided by the probability of the evidence — basis unverified
- [⚠] Claim c2 [theorem]: the theorem follows from writing the probability of the overlap in two orders, so it is a consequence of the definition and not an optional rule — basis unverified
- [⚠] Claim c3 [model]: a positive test for a condition affecting one per cent of a population raises its probability to about fifteen point four per cent, not to ninety per cent — basis unverified
- [⚠] Claim c4 [theorem]: when several hypotheses compete, the denominator is the law of total probability, the sum of each likelihood times its prior — basis unverified
- Gap: historical sources for Bayes’s essay, Richard Price’s editorial role and later interpretations have not yet been checked
- Gap: an independent probability review is required for the conditional-probability exposition
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 171 Church–Turing thesis  (score 8)

- [ ] Date: 1936 — status attested, basis church1936
- [ ] Person: Alonzo Church — author, basis church1936
- [ ] Person: Alan Turing — author, basis turing1936
- [⚠] Claim c1 [conjecture]: anything a human could calculate by a finite, exact, mechanical procedure can be calculated by a Turing machine — basis unverified
- [⚠] Claim c2 [theorem]: the formal equivalence of lambda calculus, recursive functions and Turing machines is a theorem, while identifying that common class with informal effectiveness is the thesis — basis unverified
- [⚠] Claim c3 [definition]: an effective procedure has a finite description, exact instructions and a finite number of steps for every input, and may be unbearably slow — basis unverified
- [⚠] Claim c4 [empirical]: lambda calculus, recursive functions, Turing machines and later models can simulate one another, and no ordinary step-by-step method has produced a reliably broader class — basis unverified
- Gap: the sources for Church, Turing and the historical scope of the thesis have not yet been checked
- Gap: an independent computability-theory review is required for the distinction between the thesis and physical-computation claims
- Gap: the spoken description needs review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

## 247 Stefan–Boltzmann law  (score 8)

- [ ] Date: 1879–1884 — status attributed, basis stefan1879
- [ ] Person: Josef Stefan — author, basis stefan1879
- [ ] Person: Ludwig Boltzmann — author, basis boltzmann1884
- [ ] Person: Max Planck — author, basis planck1900
- [⚠] Claim c1 [model]: the total power radiated per unit area by a black body is proportional to the fourth power of its absolute temperature — basis unverified
- [⚠] Claim c2 [theorem]: the fourth power follows from the scaling of Planck's distribution, whose shape depends on frequency only through h times nu divided by k times temperature — basis unverified
- [⚠] Claim c3 [theorem]: collecting the constants of the integral expresses the Stefan-Boltzmann constant through Planck's constant, Boltzmann's constant and the speed of light — basis unverified
- [⚠] Claim c4 [empirical]: substituting the values of Boltzmann's constant, Planck's constant and the speed of light reproduces the measured constant to ten significant figures — basis unverified
- Gap: the 1879 and 1884 publications by Stefan and Boltzmann, and the earlier cooling data behind them, await a check against the recorded works before the attribution can be treated as settled
- Gap: the numerical agreement between the calculated and measured constant should be checked against a stated CODATA release rather than asserted
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
- Gap: spoken descriptions are machine-authored and need review by a screen-reader user

## 252 Price equation  (score 8)

- [ ] Date: 1970 — status attested, basis price1970
- [ ] Person: George Price — author, basis price1970
- [⚠] Claim c1 [theorem]: the change in the mean trait equals the covariance between offspring number and trait divided by mean offspring number, plus the offspring-weighted average of the within-family change divided by mean offspring number — basis unverified
- [⚠] Claim c2 [definition]: the first term is selection, large when individuals with more offspring also have more or less of the trait, and the second is transmission — basis unverified
- [⚠] Claim c3 [theorem]: the identity is not an approximation or a model but holds for any numbers, so it cannot be wrong and cannot by itself predict anything — basis unverified
- [⚠] Claim c4 [model]: with faithful transmission the change equals the covariance term alone, and with a linear regression of offspring on parent the total is h squared times the selection differential — basis unverified
- Gap: the 1970 publication and the relation to Robertson’s secondary theorem await a check against the recorded works
- Gap: the claim that the identity carries no empirical content without a model for fitness and transmission needs an explicit citation in the philosophy of biology literature
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

## 093 Riemann hypothesis  (score 7)

- [ ] Date: 1859 — status attested, basis riemann1859
- [ ] Person: Bernhard Riemann — author, basis riemann1859
- [⚠] Claim c1 [conjecture]: every non-trivial zero of the zeta function has real part one half — basis unverified
- [⚠] Claim c2 [theorem]: the prime number theorem was proved without the hypothesis — basis unverified
- [⚠] Claim c3 [theorem]: the hypothesis controls the size of the error in the prime counting function — basis unverified
- Gap: primary and authoritative secondary sources on Riemann’s paper and modern consequences have not yet been checked
- Gap: an independent number-theory review is required for the explicit-formula discussion
- Gap: the spoken descriptions need review by a screen-reader user
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them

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
- Gap: the 1931 publication details, Rosser’s 1936 strengthening and Gentzen’s consistency proof need primary-source checking
- Gap: the statement that G is true in the standard model needs a model-theory review for its precise formulation
- Gap: the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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
