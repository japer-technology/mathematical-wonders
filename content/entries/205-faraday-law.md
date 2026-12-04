---
id: '205'
slug: faraday-law
title: Faraday’s law
part:
  numeral: XIII
  slug: mechanics-fields
  title: Mechanics, Fields & Classical Physics
discipline: classical physics
themes:
- physics
- mechanics
- fields
expression:
  kind: math
  latex: '\oint E\cdot dl = -d\Phi _{B}/dt'
  source: ∮ E·dl = -dΦ_B/dt
  confidence: medium
  notes:
  - 'left in math mode as variables: dl, dt'
symbols:
- symbol: E
  meaning: the electric field along the loop, in volts per metre
  status: unverified
- symbol: dl
  meaning: the vector line element of the loop, pointing along the chosen direction of traversal
  status: unverified
- symbol: Φ_B
  meaning: the magnetic flux through a surface spanning the loop, in webers
  status: unverified
- symbol: B
  meaning: the magnetic field, in tesla
  status: unverified
- symbol: dA
  meaning: the vector area element of the spanning surface, oriented by the right-hand rule from the loop
  status: unverified
- symbol: t
  meaning: time, in seconds
  status: unverified
- symbol: ℰ
  meaning: the induced electromotive force, the line integral of E around the loop, in volts
  status: unverified
- symbol: v
  meaning: the speed of a conductor moving through the field, in metres per second
  status: unverified
- symbol: ℓ
  meaning: the length of the moving conductor that cuts the field, in metres
  status: unverified
connection: "rate of change of magnetic flux ↔ circulation of an electric field"
payoff: "Why induction responds to rate of change alone, the minus sign being the energy balance that keeps generators honest"
connections:
- '203'
- '206'
- '141'
sources: []
status: editorial-review
accessibility:
  spoken: The circulation of the electric field around a closed loop equals minus the rate at which the magnetic flux through the loop changes.
  equations:
  - alt: The electromotive force equals minus the rate of change of magnetic flux, which equals minus B times ell times v, which is minus zero point three zero volts.
    note: flux rule applied to a rod sliding on rails
  - alt: The current equals the magnitude of the electromotive force divided by the resistance, which is two point zero amperes, and the magnetic force on the rod is B times that current times ell, which is zero point two zero newtons.
    note: current and force in the sliding-rod example
  - alt: The mechanical power supplied, force times speed, equals zero point six zero watts, which equals the current squared times the resistance.
    note: energy balance in the sliding-rod example
  equations:
    - alt: "The worked emf: the induced emf equals minus d Phi B over d t, equal to minus B times length times v, which is minus zero point five zero times zero point two zero times three point zero, giving minus zero point three zero volts."
    - alt: "The induced current and force: the current is zero point three zero over zero point one five, which is two point zero amperes, and the magnetic force is B times I times length, zero point five zero times two point zero times zero point two zero, giving zero point two zero newtons."
    - alt: "The energy balance: the mechanical power F v equals zero point two zero times three point zero, which is zero point six zero watts, and the heating I squared R equals two point zero squared times zero point one five, also zero point six zero watts."
  status: auto
editorial:
  imported: false
  word_count: 1204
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
  - the priority between Faraday and Henry rests on secondary accounts, and the bib needs entries for Henry’s 1832 Silliman’s Journal paper and Neumann’s 1845 Academy paper
  - the treatment of motional versus transformer electromotive force is a sketch and needs a physicist’s review
  - the rotating-coil formula quoted in the significance is stated without derivation
  - Lenz’s law (claim c3) and the ballistic charge result (claim c6) still lack bibliography keys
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

Push a magnet towards a coil and the galvanometer needle jumps. Hold the magnet
still, with the same field threading the same coil, and the needle falls back to
zero. Nothing about the arrangement has changed except that it has stopped
changing. Induction responds to rate, not to presence.

The direction of the effect is the second surprise. The induced current always
runs so as to oppose the change that produced it. Push the magnet in, and the
coil pushes back. Pull it out, and the coil pulls it in. The opposition is not an
extra rule bolted onto the law; it is carried by a minus sign, and that sign is
what keeps the accounts balanced.

### The expression

The display is an integral law. The left side is the circulation of the electric
field around a closed loop: the work done on a unit charge carried once around
it, called the induced electromotive force and measured in volts. The right side
is the rate at which the magnetic flux through a spanning surface changes, with a
minus sign.

The flux is $\Phi_B=\int B\cdot dA$ over any surface bounded by the loop. The
surface is not unique and the answer does not depend on the choice. Entry 203 states why, with
$\nabla\cdot B=0$: two spanning surfaces together enclose a volume with zero net
flux.

Two conditions matter. The loop must be closed, and the surface orientation must
follow the traversal by the right-hand rule.

### The meaning

A changing flux is a source of circulation. The electric field that it produces
is not conservative: its integral around a closed path can be nonzero, so no
scalar potential describes it globally. That is the durable change in the
picture. Electrostatics is built on a potential; Faraday’s law says the electric
field can curl, and a curl is exactly what drives charge around a circuit.

### The symbols

$E$ is the electric field on the loop and $dl$ a line element along it. $\Phi_B$
is the flux in webers, $B$ the field in tesla and $dA$ the area element of the
spanning surface. $\mathcal{E}$ denotes the electromotive force, the left-hand
integral, in volts.

In the worked example a rod of length $\ell$ moves at speed $v$ through a uniform
field, so the flux changes at the rate $B\ell v$; $\ell$ and $v$ are properties
of the conductor, not of the field.

### The discovery

Faraday’s experiments of 1831 established the effect. He wound two coils on an
iron ring, passed a current through one and watched a galvanometer on the other
twitch at the moment the current was switched on and again, in the opposite
direction, when it was switched off. A steady current produced nothing. In the
United States, Joseph Henry reached similar results and published a little later.

The mathematical form came later, from Franz Neumann and others in the 1840s, and
the law became one of Maxwell’s four equations in the next decade. How much
belongs to Faraday, who worked with lines of force and had no calculus of fields,
and how much to his successors, needs the primary sources; this entry does not
yet cite them.

### The insight

There are two mechanisms. When the rod slides, the charges inside it move through
a magnetic field and feel a force $qv\times B$ along the rod: a motional
electromotive force, in the frame of the rails. When the coil is stationary and
the field changes, no charge moves through the field; the changing field produces
a circulating electric field that pushes the charges: a transformer electromotive
force.

The flux rule does not distinguish them. It asks only how fast the flux changes,
and returns the same number whether the field moved or the circuit did. That is
why it is useful and why it can mislead: the microscopic cause depends on the
frame, the flux does not. Lenz’s sign follows from energy. If the induced current
assisted the change, a small push would generate current, the current would push
harder, and energy would appear from nothing.

### The demonstration

A rod of length $\ell=0.20$ m slides at $v=3.0$ m/s along two parallel rails
separated by the same distance, in a uniform field $B=0.50$ T perpendicular to
the plane of the rails. The circuit is closed by a resistor $R=0.15$ Ω.

The area grows at rate $\ell v$, so the flux grows at rate $B\ell v$:

$$
\mathcal{E}=-\frac{d\Phi_B}{dt}=-B\ell v=-(0.50)(0.20)(3.0)=-0.30\ \text{V}.
$$

The magnitude drives a current through the resistor:

$$
I=\frac{|\mathcal{E}|}{R}=\frac{0.30}{0.15}=2.0\ \text{A},
\qquad
F=BI\ell=(0.50)(2.0)(0.20)=0.20\ \text{N}.
$$

The force opposes the motion, as Lenz’s law requires. Now check the energy. The
mechanical power needed to keep the rod moving is

$$
Fv=(0.20)(3.0)=0.60\ \text{W},
\qquad
I^2R=(2.0)^2(0.15)=0.60\ \text{W},
$$

so the work done against the magnetic force appears exactly as heat in the
resistor. Nothing is lost or created; the generator transforms mechanical into
electrical energy, and the minus sign makes the balance close.

The total charge that flows while the rod moves a distance $\Delta x$ is
$q=\Delta\Phi_B/R=B\ell\Delta x/R$. For $\Delta x=0.30$ m this is
$0.03/0.15=0.20$ C, independent of how fast the rod travels. A ballistic
galvanometer can therefore measure a flux change without measuring speed.

### The significance

The law is the principle of the generator. A coil of $N$ turns and area $A$
rotating at angular speed $\omega$ in a field $B$ has flux $NBA\cos\omega t$ and
electromotive force $NBA\omega\sin\omega t$; the sinusoid that comes out of a
power station is this formula. Transformers use the same law with a changing
current in one coil driving a changing flux in a shared core. Induction motors,
eddy-current brakes, metal detectors and wireless chargers all depend on it.

The conceptual consequence runs further. Because the induced field has a curl, no
scalar potential describes it; the vector potential enters, and with it effects
in regions where the field itself is zero. The Aharonov–Bohm experiment of 1960
detected such an effect in the phase of an electron interference pattern.

### The connections

**[203](#w203)** contains this law as its third equation,
$\nabla\times E=-\partial B/\partial t$, the local form of the same circulation.
**[206](#w206)** supplies the force $qv\times B$ that pushes charges along the
moving rod, so the motional case follows from the Lorentz force. **[141](#w141)**
is the generalised Stokes theorem, which converts the circulation of $E$ into the
flux of its curl.

### The reflection

The law says that a steady magnetic field is invisible to a stationary circuit,
and that only change counts. The minus sign is not decoration: it is the
statement that the induced current pays for itself, and without it the first
generator would have produced more energy than it consumed.
