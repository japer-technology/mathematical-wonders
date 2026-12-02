---
id: '209'
slug: lorentz-transformation
title: Lorentz transformation
part:
  numeral: XIV
  slug: relativity-gravity
  title: Relativity, Gravity & Cosmology
discipline: relativity and gravitation
themes:
  - relativity
  - gravity
  - cosmology
expression:
  kind: math
  latex: x'=\gamma (x-vt), t'=\gamma (t-vx/c^{2})
  source: x′=γ(x-vt), t′=γ(t-vx/c²)
  confidence: medium
  notes:
    - 'left in math mode as variables: vt, vx'
symbols:
  - symbol: x, t
    meaning: position along the boost direction in metres, and time in seconds, measured in frame S
    status: unverified
  - symbol: x′, t′
    meaning: the same event’s coordinates in frame S′, which moves at speed v along the positive x-axis of S
    status: unverified
  - symbol: v
    meaning: the signed relative velocity of S′ with respect to S, positive when S′ moves towards positive x
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum, 299 792 458 metres per second
    status: unverified
  - symbol: γ
    meaning: the Lorentz factor, one over the square root of one minus v squared over c squared
    status: unverified
  - symbol: β
    meaning: the ratio v/c, used to abbreviate the equations
    status: unverified
  - symbol: y, z
    meaning: the two coordinates perpendicular to the boost, which the transformation leaves unchanged
    status: unverified
  - symbol: η
    meaning: the rapidity, defined by tanh η equal to v/c, which boosts add
    status: unverified
connection: "relative motion ↔ a mixing of space and time coordinates"
payoff: "Why keeping light's speed fixed forces simultaneity to become frame-dependent, a boost being a hyperbolic rotation"
connections:
  - '210'
  - '211'
  - '203'
sources: []
status: editorial-review
accessibility:
  spoken: The primed position equals gamma times the unprimed position minus speed times time, and the primed time equals gamma times the unprimed time minus speed times position divided by the speed of light squared.
  equations:
    - alt: In a boost along x, the speed of light times the primed time equals the speed of light times time times cosh eta minus x times sinh eta, and the primed position equals x times cosh eta minus the speed of light times time times sinh eta.
      note: the boost written as a hyperbolic rotation through the rapidity eta
    - alt: The primed position equals A times x minus beta times the speed of light times time, and the speed of light times the primed time equals A times the speed of light times time minus beta times x.
      note: general linear form with one undetermined constant A
    - alt: A squared times one minus beta squared equals one, which fixes the constant A to be the Lorentz factor gamma.
      note: normalisation of the boost
    - alt: For a boost at six tenths of the speed of light, an event one hundred million metres from the origin at time zero has primed position one hundred and twenty-five million metres and primed time minus one quarter of a second.
      note: worked numerical example
  status: auto
editorial:
  imported: false
  word_count: 1266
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
    - the derivation sketch assumes that the coordinate map is linear without deriving that assumption from the two postulates
    - the bib lacks keys for Voigt 1887 and Poincaré 1905, so those attributions stay unverified in the record until voigt1887 and poincare1905 are added to research/references.bib
    - the reciprocity discussion needs a mathematical review for sign and orientation conventions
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

Keep the speed of light fixed for every observer and something else has to
give. Newtonian mechanics surrenders absolute time. The Galilean rule that
merely subtracts $vt$ from $x$ lets the light speed depend on who measures it,
so it cannot be right. Replace it with one that mixes the two coordinates and
the light speed survives, at the cost of a notion rarely examined: which
distant events count as simultaneous.

The replacement is fixed by the relative velocity alone, which makes it a
result rather than a convention.

### The expression

The display is a pair of linear equations, not a law of motion. It converts
the coordinates of one inertial frame into another. Frame $S'$ moves at speed
$v$ along the positive $x$-axis of $S$, the axes stay parallel, and the
origins coincide at $t=t'=0$.

Each part has a job. The factor $\gamma$ is the same in both lines and depends
only on $v$. The term $-vt$ is the whole of the Galilean transformation: it
slides the spatial coordinate by the distance the origin of $S'$ has
travelled. The term $-vx/c^2$ has no Galilean counterpart, and it is the one
that abolishes absolute simultaneity. At $v=10\ \mathrm{m\,s^{-1}}$ and
$x=1\ \mathrm{km}$ it shifts the time by about $3\times10^{-13}\ \mathrm{s}$.

The map holds only for inertial frames and $|v|<c$; at $v=c$ the factor
$\gamma$ diverges. The inverse is the same pair with $v$ replaced by $-v$, so
neither frame is privileged.

### The meaning

An ordinary rotation mixes two coordinates and leaves $x^2+y^2$ unchanged.
This transformation mixes a space coordinate with a time coordinate and leaves
$c^2t^2-x^2$ unchanged. Measure $ct$ as a length, define the rapidity $\eta$
by $\tanh\eta=v/c$, and the boost becomes a rotation in the $x$–$ct$ plane:

$$
ct' = ct\cosh\eta - x\sinh\eta, \qquad
x' = x\cosh\eta - ct\sinh\eta .
$$

Because $\tanh\eta$ approaches 1 but never reaches it, no finite addition of
rapidities produces a speed of $c$. The limit is an asymptote, not a wall.

### The symbols

The front-matter table lists the full set. $t$ and $x$ belong to frame $S$;
the primed symbols belong to $S'$, and primes are labels, not derivatives. $v$
is signed: a boost towards negative $x$ carries a negative $v$, which is why
the inverse needs no new formula. $c$ is exact by definition, since the 1983
redefinition of the metre fixed it at $299\,792\,458\ \mathrm{m\,s^{-1}}$. The
transverse coordinates $y$ and $z$ do not appear because a boost along $x$
leaves them alone.

$\gamma$ is never below 1: it is $1.25$ at $0.6c$ and $7.09$ at $0.99c$.
Setting $c=1$ removes the factors of $c$ from the algebra and measures time in
metres instead of seconds.

### The discovery

The formula did not arrive as a correction to Newtonian kinematics. Woldemar
Voigt wrote a similar pair in 1887 while studying the Doppler shift of elastic
waves. Hendrik Lorentz derived it in the 1890s while trying to explain the
Michelson–Morley experiment by motion through the ether, and the time he
introduced was a bookkeeping device rather than the reading of a clock.

Henri Poincaré recognised in 1905 that the transformations form a group and
attached Lorentz’s name to them. In the same year Albert Einstein derived the
same equations from two postulates, relativity and the constancy of light
speed, and discarded the ether. The historical record here is not yet checked against the recorded works, so dates and credit need checking.

### The insight

The light cone does the work. Suppose the map is linear, as empty space having
no distinguished point suggests. A light pulse from the shared origin then
satisfies $x=\pm ct$ in both frames. Linearity sends straight lines to
straight lines, and preserving both lightlike directions forces the map to be
a scalar multiple of a hyperbolic rotation.

Only the scale is open. Requiring that a boost at $-v$ undo a boost at $v$
sets it to 1, and demanding a genuine coordinate change leaves
$\gamma^2(1-\beta^2)=1$. The mixing, the divergence at $c$ and the symmetry
between frames all follow from those steps, without appeal to the behaviour of
rods and clocks.

### The demonstration

Write the linear map in the form

$$
x' = A(x-\beta ct), \qquad ct' = A(ct-\beta x),
$$

which encodes that the origin of $S'$ travels along $x=vt$. A pulse along
positive $x$ has $x=ct$, so $x'=Act(1-\beta)$ and $ct'=Act(1-\beta)$: it still
moves at $c$, and the same holds along negative $x$. Applying the map with $v$
and then with $-v$, and demanding the identity, gives

$$
A^2(1-\beta^2)=1, \qquad A=\gamma .
$$

Take $v=0.6c$, so $\gamma=1.25$, and an event simultaneous with the origin in
$S$: $t=0$, $x=1.0\times10^8\ \mathrm{m}$. Then

$$
x' = 1.25(1.0\times10^8) = 1.25\times10^8\ \mathrm{m},
\qquad
t' = 1.25\left(0-\frac{0.6\times1.0\times10^8}{c}\right)
= -0.250\ \mathrm{s}.
$$

The event is a quarter of a second earlier in $S'$, so simultaneity has moved
with the frame. Applying the inverse map, the same pair with $v$ replaced by
$-v$, returns the original coordinates:
$x=1.25(1.25\times10^8-0.6c\times0.250)\ \mathrm{m}=1.0\times10^8\ \mathrm{m}$
and $t=0$. The interval from the origin to that event,
$c^2t^2-x^2=-1.0\times10^{16}\ \mathrm{m^2}$, is also unchanged in $S'$; the
light-pulse calculation above is the other half of the verification.

### The significance

Maxwell’s equations keep their form in every inertial frame, which is the
property Lorentz had been trying to secure. Velocities stop adding in the old
way: a ship moving at $0.6c$ that fires a probe at $0.8c$ is seen from the
ground to send it at $(0.8+0.6)/(1+0.48)c=0.946c$, not $1.4c$.

Energy and momentum transform exactly as $ct$ and $x$ do, which is why the
relativistic energy–momentum relation has the shape it has. A proton at the
Large Hadron Collider carries about $7000$ times its rest energy, which puts
its speed within one part in $10^8$ of $c$: added energy then changes momentum
rather than speed.

What the map does to clocks and rods is the subject of entry 211. What it
does to mass is the subject of entry 212, and what it does to energy and
momentum the subject of entry 213. This entry stops at the map itself.

### The connections

**[210](#w210)** defines the quantity this transformation preserves: the
interval $c^2t^2-x^2$ is unchanged by the boost, and that invariance is what
fixes $\gamma$. **[211](#w211)** is the same formula in two special cases;
setting $\Delta x=0$ gives $\Delta t=\gamma\Delta\tau$, and setting $\Delta
t=0$ gives $L=L_0/\gamma$. **[203](#w203)** collects Maxwell’s equations,
whose form this transformation leaves intact.

### The reflection

The transformation replaces one geometry with another. A boost is a hyperbolic
rotation, a relative speed is the hyperbolic tangent of an angle, and the
invariant speed is the asymptote that angle approaches. Nothing in that
structure lets a signal exceed $c$; nothing in it requires a preferred frame.
What it does require is that simultaneity be a relation between events and an
observer’s motion, not a property of the events.