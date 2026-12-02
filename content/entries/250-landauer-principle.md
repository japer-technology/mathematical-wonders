---
id: '250'
slug: landauer-principle
title: Landauer’s principle
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: statistical mechanics and complexity
themes:
  - entropy
  - emergence
  - information
expression:
  kind: mixed
  latex: E \ge k_{B}T \ln 2 \text{ per erased bit}
  source: E ≥ k_BT ln 2 per erased bit
  confidence: high
  notes:
    - the canonical temperature factor is rendered as the product of Boltzmann's constant and the temperature; the source string is unchanged
symbols:
  - symbol: E
    meaning: the energy that must be dissipated as heat when one bit is erased
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant
    status: unverified
  - symbol: T
    meaning: temperature of the bath with which the memory is in thermal contact
    status: unverified
  - symbol: ln 2
    meaning: the natural logarithm of two, about 0.693, the entropy of one fair bit in units of k_B
    status: unverified
  - symbol: Q
    meaning: heat delivered to the bath during erasure
    status: unverified
  - symbol: ΔS
    meaning: change in entropy, with subscripts distinguishing the memory from the bath
    status: unverified
  - symbol: ΔU
    meaning: change in internal energy of the memory during erasure
    status: unverified
  - symbol: F
    meaning: free energy of the memory, whose change sets the minimum work at fixed temperature
    status: unverified
connection: "one erased bit ↔ a quantum of heat in the bath"
payoff: "Why erasure alone, among logical operations, must cost energy, since it is the one that cannot be undone"
connections:
  - '244'
  - '161'
  - '243'
sources: []
status: editorial-review
accessibility:
  spoken: Erasing one bit of information costs at least Boltzmann’s constant times the temperature of the surroundings times the natural logarithm of two, paid as heat.
  equations:
    - alt: The entropy change of the memory plus the entropy change of the bath equals minus k T times the logarithm of two, plus Q over T, and this sum is greater than or equal to zero.
      note: the second law applied to memory and bath together
    - alt: The change in free energy equals the change in internal energy minus T times the change in entropy, which equals zero plus k T times the logarithm of two.
      note: the same bound read as a free-energy cost
  status: auto
editorial:
  imported: false
  word_count: 1152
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
    - checked 2026-11-27; Landauer 1961 and Bennett 1982 were verified against the papers and named secondary accounts; bibliography keys for Szilard's 1929 paper, the Berut et al. 2012 experiment and the Norton 2005 dispute paper are now recorded (szilard1929, berut2012, norton2005)
    - checked 2026-11-27; the numerical bound values were recomputed (2.871e-21 J per bit at 300 K, 1.729 kJ per mole, 2.87 pW at a billion bits per second, 3.48e5 times below a femtojoule switch)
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

A bit is a distinction, not a substance. Overwrite a file, reset a register, flip a
switch back: the distinction vanishes and nothing visible happens. Landauer’s claim is
that the vanishing is never free. Each bit erased costs at least $k_BT\ln 2$ of energy,
delivered to the surroundings as heat, and the bound is fixed by temperature rather
than by the cleverness of the engineer.

At room temperature that is $2.9\times10^{-21}$ J, some hundred thousand times
smaller than a transistor’s switching energy. The bound is therefore not what limits a
laptop today. It is what limits the idea of computing at all, and it is the point where
information stops being an abstraction.

### The expression

This is an inequality with words in it. $E$ is the energy that must be dissipated as
heat when one bit is erased, $k_B$ is Boltzmann’s constant, $T$ is the temperature of
the bath the memory sits in, and $\ln 2$ is the natural logarithm of two. Read
literally: the cost is proportional to temperature and to a pure number that comes from
halving a state space.

The conditions matter. Erasure here means resetting the bit to a standard value
regardless of what it held, which is a map from two states to one and cannot be
inverted. The memory must be in thermal contact with a bath at $T$. The bound is a
floor approached only by a quasi-static protocol; a fast erasure costs more. And it
says nothing about how the bit is stored, whether as charge, spin or the position of a
molecule, only that the logical operation is many-to-one.

### The meaning

Information is a degree of freedom, and an unknown bit has an entropy of $k_B\ln 2$
because the memory could be in either of two states. Erasing destroys that uncertainty:
afterwards the memory is certainly in the standard state. Its entropy has fallen by
$k_B\ln 2$, and entropy cannot leave the world.

So the bath must take it up. Heat $Q$ delivered to the bath carries entropy $Q/T$, and
requiring $Q/T\ge k_B\ln 2$ gives the bound. The model is a ledger with two columns,
memory and surroundings, which have to balance.

### The symbols

$E$ is the dissipated energy per erased bit, sometimes written as the work $W$ done on
the memory. $k_B$ is Boltzmann’s constant and $T$ the bath temperature. $\ln 2\approx0.693$. $Q$ is the heat that reaches the bath, $\Delta S$ an entropy change
with subscripts naming the memory or the bath, $\Delta U$ the change in the memory’s
internal energy, and $F$ its free energy.

### The discovery

Rolf Landauer argued the principle in 1961, at IBM, against a prevailing view that every logical operation carried an irreducible
thermodynamic cost.
Landauer separated the logical from the physical: an operation that can be undone in
principle need not dissipate, and erasure is the one that cannot.

Charles Bennett supplied the constructive half of the argument in 1982, showing that
computation can be arranged so that every step except discarding information is
reversible. The details await a check against the recorded works. So does a live dispute among
philosophers of physics over whether the principle follows from the second law or is
smuggled in alongside it.

### The insight

The mechanism is logical irreversibility. A reversible operation is a bijection on the
set of bit strings: given the output you can recover the input, and the number of
possible states is unchanged. Erasure is not a bijection. Two inputs, zero and one, map
to a single output, so the state space has halved and the missing factor of two has to
go somewhere.

That is where $\ln 2$ comes from, and it is why the bound is not a fact about
transistors. Any device that implements a many-to-one map on a memory in thermal
contact with a bath must export the corresponding entropy.

### The demonstration

Take a symmetric bit: two states of equal energy, so the memory’s energy does not change
when it is erased, and $\Delta U=0$. Before the operation the bit is unknown and its
Gibbs entropy is $k_B\ln 2$; afterwards it is known and the entropy is zero. Hence
$\Delta S_{\text{memory}}=-k_B\ln 2$.

The memory is in contact with a bath at $T$, and the second law applies to the pair:

$$
\Delta S_{\text{memory}}+\Delta S_{\text{bath}}
=-k_B\ln 2+\frac{Q}{T}\ \ge\ 0,
$$

so $Q\ge k_BT\ln 2$, the heat that must reach the bath. The same statement in
free-energy terms is

$$
\Delta F=\Delta U-T\Delta S=0-T\left(-k_B\ln 2\right)=k_BT\ln 2,
$$

the minimum work at constant temperature.

Put in numbers at 300 K. Then $k_BT=4.142\times10^{-21}$ J and $k_BT\ln 2$ is
$2.871\times10^{-21}$ J, about 2.9 zeptojoules. Erasing a mole of bits costs 1.73 kJ.
Erasing a billion bits per second at the bound would draw 2.87 pW. A transistor switching
at a femtojoule sits some $3.5\times10^{5}$ times above the floor.

The pay-off is the Szilard cycle. Take a single molecule in a box. Measure which half
it occupies, which stores one bit. Insert a partition, let the molecule push it
isothermally, and extract $k_BT\ln 2$; then remove the partition. The memory still
holds the measurement result, so completing the cycle requires erasing it at a cost of
$k_BT\ln 2$. The net work is zero. If erasure were free, the cycle would be a perpetual
motion machine of the second kind, and Landauer’s bound is precisely what forbids it.

### The significance

The principle sets the floor for computing, and the floor is far below present practice.
CMOS is some hundred thousand times above it, so chip design is limited by capacitance
and voltage rather than by Landauer. Its importance is architectural and conceptual: it
motivated reversible computing, and it made information a thermodynamic quantity that
can be entered in the same ledger as heat.

It also travelled. Black-hole thermodynamics counts entropy in units of horizon area,
which is to say in bits, and the arguments about what happens to information thrown
into a black hole inherit the same exchange rate between a bit and $k_B\ln 2$.
Experiments on a colloidal particle in a double well have measured erasure heat
approaching the bound as the protocol slows, which is close to a direct confirmation.

### The connections

**[244](#w244)** gives the Boltzmann entropy $k_B\ln W$, which for two equally likely
states is exactly $k_B\ln 2$. **[161](#w161)** gives the Shannon entropy, where the same
quantity appears as one bit of uncertainty with no temperature attached.
**[243](#w243)** states the second law, which is the requirement that the bath absorb
the entropy the memory loses.

### The reflection

Erasure is the step that cannot be made reversible, and that is why it carries a price.
The price is small enough to ignore in a laptop and large enough to forbid a perpetual
motion machine. It is set by the temperature of the world, so cooling a computer lowers
the floor without ever removing it.
