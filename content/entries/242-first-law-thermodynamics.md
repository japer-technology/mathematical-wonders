---
id: '242'
slug: first-law-thermodynamics
title: First law of thermodynamics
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
  kind: math
  latex: \Delta U=Q-W
  source: ΔU=Q-W
  confidence: high
  notes: []
symbols:
  - symbol: ΔU
    meaning: the change in the internal energy of the system, in joules
    status: verified
  - symbol: Q
    meaning: heat added to the system across its boundary, in joules
    status: verified
  - symbol: W
    meaning: work done by the system on its surroundings, in joules
    status: verified
  - symbol: P
    meaning: pressure, so that P dV is the work of a small expansion
    status: verified
  - symbol: V
    meaning: volume of the system
    status: verified
  - symbol: H
    meaning: enthalpy, defined as U plus PV, the heat exchanged at constant pressure
    status: verified
  - symbol: T, S
    meaning: absolute temperature and entropy, which enter through the thermodynamic identity
    status: verified
connection: "heat and work ↔ two routes for the same change in internal energy"
payoff: "Why a machine returning to its starting state must balance heat and work exactly, bookkeeping excluding the first perpetual motion"
connections:
  - '196'
  - '241'
  - '246'
sources:
  - mayer1842
  - joule1850
  - helmholtz1847
  - carnot1824
status: editorial-review
accessibility:
  spoken: The change in the internal energy of a system equals the heat added to it minus the work it does on its surroundings.
  equations:
    - alt: The heat added in a complete cycle equals the work done in that cycle.
      note: cyclic form of the first law
    - alt: For one mole expanding isothermally at 300 kelvin from one litre to two litres, the heat added equals the work done, which is 1729 joules.
      note: isothermal step of the worked cycle
    - alt: The sum of heat added around the four-step cycle equals the sum of work done, both 576 joules.
      note: closing the cycle
  status: auto
editorial:
  imported: false
  word_count: 1026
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
    - Mayer 1842, Joule’s mechanical-equivalent measurements (the Phil. Trans. 1850 paper), Helmholtz 1847 and Carnot 1824 were checked against the bibliography records and standard accounts; Joule’s basis now points at joule1850 and Carnot’s at carnot1824
    - every number in the four-step cycle (1729 J, −1247 J, −1153 J, 576 J, efficiency 0.194, Carnot cap 1/3, the enclosed-area check) was recomputed and matches
    - the priority disputes among Mayer, Joule and Helmholtz rest on standard secondary accounts and lack primary-source checking
    - the sign convention used here is the physics convention and differs from most chemistry texts; a reviewer should confirm the entry states this clearly enough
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

A steam engine does work and a kettle does not, yet both receive heat.
Something must distinguish them, and the first law says what: work is energy
leaving in an ordered way, heat is energy leaving in a disorganised one, and
both are debits against the same account. Before that was clear, heat was
widely treated as a substance, a fluid called caloric that flowed from hot
bodies into cold ones.

A conservation statement is cheap until it is made quantitative. What gave
this one force was the measurement of an exchange rate between heat and
mechanical work.

### The expression

An accounting identity for a closed system: one that exchanges energy but not
matter with its surroundings. The form above uses the convention in which $W$
is work done by the system, so heat entering raises the internal energy and
work leaving lowers it. The opposite convention, $\Delta U=Q+W$ with $W$ done
on the system, is equally common and appears in most chemistry texts. Only the
sign of $W$ changes; the physics does not.

The qualifications matter. The system as a whole is at rest, so there is no
bulk kinetic or potential energy to track separately. No matter crosses the
boundary. And $U$ is a function of the state, not of the route.

### The meaning

The important word is “state”. Internal energy is a property of the system’s
current condition. Heat and work are not. A gas can be taken from one pressure
and volume to another by heating at constant volume or by compressing it
adiabatically; $Q$ and $W$ differ between the routes while $\Delta U$ does
not.

So the law is not “heat plus work equals energy”. It says that the difference
of two path-dependent quantities is path-independent. That is a strong claim
about the world, and it is what lets $U$ be tabulated at all.

### The symbols

$\Delta U$ is the change in internal energy in joules, $Q$ the heat added to
the system and $W$ the work done by it, both also in joules. $P$ and $V$ are
pressure and volume, so $P\,dV$ is the work of a small expansion. $T$ is
absolute temperature and $S$ entropy, which the second law supplies. $\Delta
H$ is the change in enthalpy, defined below. The inexact differentials $\delta
Q$ and $\delta W$ carry a delta rather than a $d$ to mark that they depend on
the path.

### The discovery

Through the 1840s several people converged on the result. Julius Robert Mayer
argued for it in 1842 from the properties of gases. James Prescott Joule
measured it, most patiently with falling weights driving paddles in insulated
water. Hermann von Helmholtz gave it a general formulation in 1847. Carnot had
worked in the caloric picture in 1824 and still obtained the right efficiency
bound, a reminder that a correct result can survive a wrong account of what
heat is.

The modern exchange rate, $4.184$ joules per thermochemical calorie, is a
definition rather than a measurement. The route from Joule’s apparatus to that
number was checked against the recorded works on 2026-11-27; the priority
disputes among these men still rest on standard secondary accounts.

### The insight

The argument turns on the differential being exact. Because $U$ is a state
function, $dU$ integrates to a difference between endpoints; $\delta Q$ and
$\delta W$ do not. Around any closed cycle the two path integrals must
therefore be equal:

$$
\oint \delta Q=\oint \delta W .
$$

That equality is the content of the law. A machine returning to its starting
state having produced net work from no heat input would need the left integral
to vanish and the right not to, which contradicts it. The first kind of
perpetual motion is excluded by bookkeeping, not by an extra prohibition.

### The demonstration

One mole of monatomic ideal gas, taken round four steps. First, an isothermal
expansion at $300$ K from $1.00$ litre to $2.00$ litre. Internal energy
depends only on temperature, so $\Delta U=0$ and

$$
Q=W=\int_{V_1}^{V_2}\frac{nRT}{V}\,dV=nRT\ln 2=1729\ \text{J}.
$$

Second, an isochoric cooling to $200$ K: no work is done, so $Q=\Delta
U=\tfrac32(8.314)(-100)=-1247$ J. Third, an isothermal compression at $200$ K
back to $1.00$ litre, with $Q=W=8.314\times200\times\ln\tfrac12=-1153$ J.
Fourth, an isochoric heating to $300$ K, with $Q=\Delta U=+1247$ J.

Now sum. The work terms give $1729-1153=576$ J. The heat terms give
$1729-1247-1153+1247=576$ J.

$$
\sum Q=\sum W=576\ \text{J}.
$$

The two totals agree, and the internal energy returns to its starting value,
as it must around a closed loop. The heat supplied is $1729+1247=2976$ J, so
the cycle converts $576/2976=0.194$ of it into work. The first law permits any
efficiency up to one; the second law will cap this cycle at $1-200/300=0.333$.

The same number follows from geometry. On a pressure-volume diagram the cycle
encloses the area between the two isotherms, which is $\int_1^2
(nR\,300/V-nR\,200/V)\,dV=nR(100)\ln 2=576$ joules. Work summed from the four
steps and work read off the enclosed area agree, which tests the arithmetic
rather than adding a fact.

### The significance

At constant pressure the heat exchanged equals the change in $H=U+PV$, which
is why chemists run reactions in open vessels and quote enthalpies. The law
also yields the thermodynamic identity $dU=T\,dS-P\,dV$ once the second law
identifies $T\,dS$ with reversible heat, and that identity is the working tool
for every process calculation that follows.

Its prohibitions are practical. No cycle delivers work with no heat input, so
the first kind of perpetual motion is closed off and engine design becomes a
question of accounting rather than of invention. A bicycle pump warms under
the hand for the same reason: the work of compression has to go somewhere.

### The connections

**[241](#w241)** supplies the equation of state that makes the work integral
integrable in the first place. **[196](#w196)** is the mechanical special
case: conservation of energy when no heat crosses the boundary.
**[246](#w246)** builds the Gibbs free energy from this law’s enthalpy and the
second law’s entropy term.

### The reflection

The first law settles the arithmetic of energy and refuses to say which way a
process may go. Reverse every sign in it and it remains true. That
indifference is exactly what the second law breaks.
