---
id: '240'
slug: standard-model-lagrangian
title: Standard Model Lagrangian
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
- quantum-mechanics
- particle-physics
expression:
  kind: math
  latex: \mathcal{L}_{SM}=-\frac{1}{4}G^a_{\mu\nu}G^{a\mu\nu}-\frac{1}{4}W^i_{\mu\nu}W^{i\mu\nu}-\frac{1}{4}B_{\mu\nu}B^{\mu\nu}+\bar\psi\,i\gamma^\mu D_\mu\psi+|D_\mu\phi|^2-V(\phi)+\text{(Yukawa)}+\theta\text{-term}
  source: ℒ_SM
  confidence: high
  notes:
    - the imported line displayed only the symbol naming the Lagrangian; the editor displays the schematic decomposition given in the body
symbols:
  - symbol: ℒ_SM
    meaning: the Lagrangian density of the Standard Model, a sum of gauge, fermion, Higgs, Yukawa and theta terms
    status: unverified
  - symbol: G^a_{μν}
    meaning: the field strength of the SU(3) colour gauge field, with adjoint index a running over eight gluons
    status: unverified
  - symbol: W^i_{μν}
    meaning: the field strength of the SU(2) weak gauge field, with index i running over three bosons
    status: unverified
  - symbol: B_{μν}
    meaning: the field strength of the U(1) hypercharge gauge field
    status: unverified
  - symbol: ψ
    meaning: a fermion field, standing for one of the quark or lepton fields in the theory
    status: unverified
  - symbol: D_μ
    meaning: the gauge-covariant derivative, containing the gauge fields and their couplings
    status: unverified
  - symbol: φ
    meaning: the Higgs doublet, a complex scalar field with four real components
    status: unverified
  - symbol: y
    meaning: a Yukawa coupling matrix, giving the strength of a fermion-scalar interaction
    status: unverified
  - symbol: θ
    meaning: the QCD vacuum angle, the coefficient of the CP-violating theta term
    status: unverified
  - symbol: g_s
    meaning: the strong coupling constant of SU(3)
    status: unverified
  - symbol: γ^μ
    meaning: the Dirac gamma matrices, contracting with the covariant derivative in the fermion kinetic term
    status: unverified
  - symbol: V(φ)
    meaning: the Higgs potential, whose minimum sets the vacuum state
    status: unverified
connection: "a gauge symmetry ↔ the list of known particles and their couplings"
payoff: "How far symmetry can take a theory: every interaction's form fixed, while nineteen numbers remain unexplained"
connections:
  - '236'
  - '238'
  - '239'
sources: []
status: editorial-review
accessibility:
  spoken: The Standard Model Lagrangian is the sum of gauge, fermion, Higgs, Yukawa and theta terms whose form is fixed by the gauge symmetry, with nineteen measured parameters left free.
  equations:
    - alt: The Lagrangian is minus one quarter of the gluon field strength squared, minus one quarter of the weak field strength squared, minus one quarter of the hypercharge field strength squared, plus the fermion kinetic term with a covariant derivative, plus the Higgs kinetic and potential terms, plus Yukawa couplings and a theta term.
      note: schematic decomposition displayed in the expression section
    - alt: One over alpha sub i at scale Q equals one over alpha sub i at the Z mass, minus b sub i over two pi times the logarithm of Q over the Z mass, with b equal to forty-one tenths, minus nineteen sixths and minus seven.
      note: one-loop running used in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1057
  sections:
    - the-wonder
    - the-expression
    - the-meaning
    - the-symbols
    - the-discovery
    - the-insight
    - the-demonstration
    - the-significance
    - the-connections
    - the-reflection
  gaps:
    - the parameter count of nineteen excludes neutrino masses, which the minimal renormalisable Lagrangian cannot accommodate
    - the unification calculation is one-loop and scheme-dependent, with two-loop and threshold corrections omitted; the c5 numbers were verified by one-loop recomputation against amaldi1991 (Physics Letters B 260, 447), for which a bibliography entry is recorded (added 2026-11-27)
    - an Abdus Salam bibliography entry is recorded (salam1968, added 2026-11-27); the record basis stays unverified until it is added
    - the part-in-a-billion precision claim (c6) is verified against hanneke2008 (New Measurement of the Electron Magnetic Moment and the Fine Structure Constant, Physical Review Letters 100, 120801); a bibliography entry is recorded (added 2026-11-27)
    - spoken descriptions are machine-authored and need review by a screen-reader user
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

### The wonder

One symbol stands for every nongravitational interaction measured in a
laboratory. Written out, $\mathcal{L}_{SM}$ is a sum of dozens of terms;
written as a symbol, it is a claim that a short list of symmetries fixes
almost everything. What the symmetries do not fix is a list of numbers:
nineteen of them, from the electron mass to the strength of the strong
coupling. The theory is at once the most precisely tested in physics and the
least explained, because nothing inside it says why those nineteen take the
values they do.

### The expression

The display names a Lagrangian density: a function of the fields and their
first derivatives at each point of spacetime, whose integral is the action. It
is schematic in a precise sense. The symbol stands for a sum of five parts,
and writing them out makes the structure visible:

$$
\mathcal{L}_{SM}=
-\frac{1}{4}G^a_{\mu\nu}G^{a\mu\nu}
-\frac{1}{4}W^i_{\mu\nu}W^{i\mu\nu}
-\frac{1}{4}B_{\mu\nu}B^{\mu\nu}
+\bar\psi\,i\gamma^\mu D_\mu\psi
+|D_\mu\phi|^2-V(\phi)
+\text{(Yukawa)}
+\theta\text{-term}.
$$

Each term’s form is fixed by the gauge group $SU(3)\times SU(2)\times U(1)$,
by the representation each fermion carries, and by the requirement that no
operator have dimension above four. The symbol is shorthand for a definition,
not a law of nature: it specifies a theory, and the theory’s content is what
the rest of this entry unpacks.

### The meaning

A local symmetry is a machine for producing interactions. Insisting that the
phase of a fermion field can be chosen independently at each point forces a
gauge field and a covariant derivative; insisting on three gauge factors
forces three sets of them and three couplings. The fermions then fall into
representations of the group, and each representation determines how they
couple. The Lagrangian is the bookkeeping of that forcing. Its free parameters
are only the coefficients that symmetry cannot fix: masses, mixings, couplings
and one phase.

### The symbols

$\mathcal{L}_{SM}$ is the Lagrangian density. $G^a_{\mu\nu}$, $W^i_{\mu\nu}$
and $B_{\mu\nu}$ are the field strengths of $SU(3)$, $SU(2)$ and $U(1)$. The
symbol $\psi$ is a fermion field, $D_\mu$ the covariant derivative, $\phi$ the
Higgs doublet. The Yukawa couplings are matrices $y$; the QCD vacuum angle is
$\theta$ and the strong coupling $g_s$. Indices $a$ run over eight gluons, $i$
over three weak bosons, and $\mu,\nu$ over spacetime directions.

### The discovery

The theory was assembled over eighteen years rather than discovered in one
act. Sheldon Glashow wrote down the $SU(2)\times U(1)$ electroweak group in
1961; Steven Weinberg in 1967 and Abdus Salam in 1968 supplied the Higgs
sector that made it credible; ’t Hooft showed in 1971 that it could be
renormalised. Quantum chromodynamics followed in 1973. Neutral currents were
observed in 1973, the $J/\psi$ in 1974, the tau in 1975, the bottom quark in
1977, the gluon in 1979. The 1979 Nobel Prize went to Glashow, Salam and
Weinberg. No single paper contains the object displayed above; it is a
composite, and its history is a sequence of partial unifications.

### The insight

The rigidity is the point. Once the gauge group and the fermion
representations are chosen, almost every term is forced: the gauge couplings
by gauge invariance, the fermion couplings by the covariant derivative, the
Higgs potential by renormalisability. Anomaly cancellation adds a consistency
condition that ties quarks to leptons, because a gauge theory with chiral
fermions is inconsistent unless the triangle diagrams cancel. What remains
free is a short list of numbers. That is why the theory is predictive, and
also why it is incomplete: it explains the form of the interactions and none
of the values.

### The demonstration

Begin with the parameters that the Lagrangian leaves free. The gauge sector
has three couplings. Six quark masses and three charged lepton masses are nine
more. The Higgs potential has two parameters, $\mu^2$ and $\lambda$. The quark
mixing matrix has three angles and one phase. The theta term has one. The
total is nineteen. That four is not arbitrary: a $3\times3$ unitary matrix has
nine real parameters, six quark fields carry phases, one overall phase is
unobservable, and the five removable phases leave three angles and one phase.
Neutrino masses cannot be accommodated at all in this renormalisable
Lagrangian: they need a dimension-five operator or new fields, and cost at
least seven more parameters.

The three couplings also run, and their running supplies a second test. At one
loop,

$$
\frac{1}{\alpha_i(Q)}=\frac{1}{\alpha_i(M_Z)}-\frac{b_i}{2\pi}\ln\frac{Q}{M_Z},
\qquad b=\left(\frac{41}{10},-\frac{19}{6},-7\right).
$$

With $\alpha_1(M_Z)=0.01696$, $\alpha_2(M_Z)=0.03381$ and
$\alpha_3(M_Z)=0.1181$, the first two meet at $Q=9.9\times10^{12}$ GeV, where
both equal $0.0236$. The strong coupling at that scale is $0.0272$, fifteen
per cent higher. The three lines approach but do not meet. At a true meeting
point the weak mixing angle would be $\frac{3}{8}$, the value that made
minimal unification attractive; whether the near miss points to a larger
symmetry is a judgement about evidence rather than a theorem, and the
calculation is one-loop, scheme-dependent, and shifted by two-loop terms.

### The significance

The Lagrangian’s predictions have survived tests at the level of a part in a
billion in the electron’s magnetic moment. It required the charm quark before
it was found, predicted the neutral current and the masses of the $W$ and $Z$,
and, from precision fits, a top quark near 175 GeV before that quark was found
in 1995. It contains no gravity, no dark matter candidate and no neutrino
mass, and its Higgs sector is technically unstable: the quartic coupling runs
negative near $10^{10}$ GeV.

The nineteen parameters are unexplained, and the hierarchy problem asks why
the Higgs mass sits so far below the Planck scale.

### The connections

**[236](#w236)**, the Feynman path integral, is how the Lagrangian becomes a
quantum theory: the amplitude for a process is an integral of $e^{iS/\hbar}$
over field configurations, with $S$ the spacetime integral of
$\mathcal{L}_{SM}$. **[238](#w238)**, Yang–Mills theory, is the gauge sector:
three field strengths of that kind, one of them abelian. **[239](#w239)**, the
Higgs mechanism, is the sector that gives the weak bosons and the fermions
their masses.

### The reflection

A single symbol can carry a world because symmetry does most of the work. What
the symbol cannot carry is why the numbers are what they are. The Standard
Model is best read not as a final theory but as a precise statement of where
explanation stops: the interactions are understood, the parameters are not,
and the distance between those two facts is the shape of the remaining
problem.
