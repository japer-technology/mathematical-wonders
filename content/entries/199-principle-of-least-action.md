---
id: '199'
slug: principle-of-least-action
title: Principle of least action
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
  latex: \delta S=0
  source: δS=0
  confidence: high
  notes: []
symbols:
  - symbol: S
    meaning: the action, a number assigned to each whole path by integrating the Lagrangian along it, in joule seconds
    status: unverified
  - symbol: L
    meaning: the Lagrangian, the integrand of the action, usually kinetic minus potential energy for a mechanical system
    status: unverified
  - symbol: q
    meaning: a generalised coordinate describing the configuration of the system
    status: unverified
  - symbol: q̇
    meaning: the time derivative of the generalised coordinate, a generalised velocity
    status: unverified
  - symbol: t, t₁, t₂
    meaning: time, and the fixed initial and final times between which the action is integrated
    status: unverified
  - symbol: δ
    meaning: the first variation, an infinitesimal change of the path that keeps both endpoints fixed
    status: unverified
  - symbol: ε
    meaning: the amplitude of a trial perturbation used in the worked examples, in metres
    status: unverified
  - symbol: m, k
    meaning: the mass and spring stiffness of the harmonic oscillator used to test stationarity
    status: unverified
connection: "a light ray’s quickest route ↔ a planet’s orbit"
payoff: "How one number assigned to a whole path selects the motion at each instant, a global criterion equivalent to local laws"
connections:
  - '200'
  - '193'
  - '202'
sources: []
status: editorial-review
accessibility:
  spoken: Delta S equals zero, meaning that the first variation of the action vanishes along the path the system actually takes.
  equations:
    - alt: S of q equals the integral from t one to t two of L of q, q dot and t with respect to t.
      note: definition of the action as a functional of the path
    - alt: The first variation of the action equals the integral from t one to t two of the partial derivative of L with respect to q times delta q, plus the partial derivative of L with respect to q dot times the time derivative of delta q, with respect to t.
      note: first-order expansion of the action under a variation of the path
    - alt: S equals one half times one kilogram times five metres per second, squared, times two seconds, which is twenty five joule seconds.
      note: action along the straight free-particle path
    - alt: S equals twenty five plus epsilon squared times pi squared divided by eight, which for epsilon equal to zero point two metres is twenty five point zero four nine joule seconds.
      note: action along a perturbed free-particle path
    - alt: The second variation of the action equals one half times the quantity pi squared over eight minus two, times epsilon squared, which is minus zero point three eight three times epsilon squared.
      note: second variation of the harmonic oscillator action
  status: auto
editorial:
  imported: false
  word_count: 1245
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
    - claims c2, c4 and c6 were checked mathematically on 2026-11-27; the body's saddle explanation was corrected from the natural-period claim (4 s longer than 2π s, false) to the conjugate point at π seconds, and the perturbation arithmetic was recomputed and confirmed
    - the path-integral remark in the significance section is stated as a limit; the recorded source is feynman1948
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

A ray of light crossing from air into water bends. Nothing in the ray measures
angles; the bend is what you get if the light takes the quickest route between
two points, which is not the straightest. Fermat turned that into a rule for
optics; Maupertuis asked whether matter obeys one of the same kind. The answer
reorganised mechanics.

The reorganised version is stranger than it looks. The rule selects a whole
trajectory at once: one number, computed over the path’s entire length, picks
out the motion, and what
comes out is a differential equation describing what happens at each instant.
A global criterion and a local law turn out to carry the same information.

### The expression

The displayed condition is not an equation of motion but a variational
statement: among all paths between two fixed endpoints, the one the system
follows makes the first variation of the action vanish. The action itself is
an integral,

$$
S[q]=\int_{t_{1}}^{t_{2}}L(q,\dot q,t)\,dt,
$$

so $S$ is a functional: it assigns a number to each function $q(t)$, not to
each point. The condition $\delta S=0$ is the infinite-dimensional analogue of
setting a derivative to zero.

Three conditions come with it. The endpoints are fixed in time and
configuration, so the comparison is between paths that start and end at the
same events. The paths must be smooth enough for the derivatives in $L$ to
exist. And $L$ must depend on $q$, $\dot q$ and $t$ only.

### The meaning

The object of the law is the whole history, not the instant. That is the shift
in viewpoint: Newtonian mechanics asks what force acts now, while the action
principle asks which of all conceivable histories makes one number stationary.
The two answers agree, but they are different ways of asking.

A second idea makes the principle portable. The action is a scalar, computed
from a scalar function $L$, so it does not care what coordinates you use.
Change from Cartesian to polar coordinates and $S$ is unchanged while the
equations look different. That is why the same principle serves optics,
mechanics, field theory and general relativity, each time with a different
$L$.

### The symbols

$S$ is the action in joule seconds. $L$ is the Lagrangian in joules, for a
mechanical system the kinetic energy minus the potential energy. $q$ is a
generalised coordinate — a distance, an angle or any number fixing the
configuration — and $\dot q$ is its time derivative. $t$ is time, with $t_{1}$
and $t_{2}$ the fixed endpoints of the interval. $\delta$ denotes the first
variation, an infinitesimal change of the path vanishing at both ends.
$\varepsilon$ is the amplitude of a trial perturbation in metres, and $m$, $k$
are the mass and stiffness of the test oscillator.

### The discovery

Fermat’s principle of least time for optics dates from the 1660s. Maupertuis
proposed a principle of least action for matter in 1744, and Euler developed
the variational calculus needed to use it in the same year. Maupertuis’s
quantity was not the modern action: he integrated mass times speed with
respect to distance, which is a different object from the integral of $L$ over
time. He also presented the principle as evidence of economy in nature, a
framing later mechanics discarded.

The modern form is Hamilton’s, from the 1830s. The name stuck though the
content changed, which is why “least action” survives in a theory where the
quantity need not be least.

### The insight

Vary the path and expand to first order:

$$
\delta S=\int_{t_{1}}^{t_{2}}\left(\frac{\partial L}{\partial q}\,\delta q
+\frac{\partial L}{\partial \dot q}\,\delta\dot q\right)dt .
$$

The second term contains the derivative of the variation, and
$\delta\dot q=d(\delta q)/dt$ because the two derivatives commute. Integrate
that term by parts. The boundary contribution vanishes because $\delta q$ is
zero at both endpoints, and what remains is an integral of $\delta q$ times a
bracket. Since $\delta q$ is arbitrary in the interior, the bracket must
vanish pointwise.

That is the mechanism in one sentence: fixed endpoints buy a differential
equation. If the endpoints were free, the same integration by parts would
leave a boundary condition instead, and the physics would be different.

### The demonstration

Take a free particle of mass $1$ kg moving from $x=0$ at $t=0$ to $x=10$ m at
$t=2$ s. Its Lagrangian is $\tfrac12 m\dot x^{2}$, and the straight path
$x=5t$ has $\dot x=5$ m s$^{-1}$, so

$$
S=\tfrac12(1)(5)^{2}(2)=25\ \text{J s}.
$$

Now compare the wiggling path $x=5t+\varepsilon\sin(\pi t/2)$, which still
starts at $0$ and ends at $10$ m. Expanding the square, the cross term
integrates to zero over the interval, and

$$
S=25+\frac{\pi^{2}}{8}\varepsilon^{2}=25.049\ \text{J s}
$$

for $\varepsilon=0.2$ m. Any nonzero wiggle raises the action, so the straight
path is a minimum: in that sense the particle “chooses” uniform motion.

The word “least” is nevertheless wrong in general. Take a harmonic oscillator
with $m=1$ kg and $k=1$ N m$^{-1}$, so that $\omega=1$ rad s$^{-1}$, and fix
$q(0)=q(4)=0$. The stationary path is $q=0$ for all $t$, with $S=0$, because
$\sin 4\neq0$ leaves no other solution. Now perturb it by
$\delta q=\varepsilon\sin(\pi t/4)$. The second variation of the action is

$$
\tfrac12\int_{0}^{4}\left(\delta\dot q^{2}-\delta q^{2}\right)dt
=\tfrac12\left(\frac{\pi^{2}}{8}-2\right)\varepsilon^{2}
=-0.383\,\varepsilon^{2},
$$

which for $\varepsilon=0.1$ m is $-3.8\times10^{-3}$ J s. The perturbed path
has a smaller action than the stationary one. The true path is a saddle, not a
minimum, because the four-second interval reaches past the conjugate point at
$\pi$ seconds, half the natural period. Stationarity is the correct condition;
minimality is a special case.

### The significance

The principle turned mechanics into a single recipe with interchangeable
parts. Choose the Lagrangian, vary the action, read off the equations.
Lagrange built a whole mechanics on it, and Hamilton recast the result as a
flow on phase space. In field theory the same step applies to a Lagrangian
density integrated over space and time, which is how the wave equation,
Maxwell’s equations and the Standard Model are written.

It survives into quantum mechanics, where Feynman’s path integral sums a phase
over every path and the classical trajectory emerges where that phase is
stationary: the classical principle is the short-wavelength limit of a quantum
statement.

### The connections

**[200](#w200)** is the differential equation that the variation produces,
obtained by integration by parts. **[193](#w193)** is the special case for a
particle in a potential, where the same condition reduces to Newton’s second
law. **[202](#w202)** takes the further step: if a continuous transformation
leaves the action unchanged, the stationarity yields a conserved quantity,
which is why the action is the natural home of conservation laws.

### The reflection

The principle does not explain why bodies move; it relocates the question.
Once a Lagrangian is given, the path follows, but the choice of Lagrangian is
where the physics enters. What the principle asserts is that such a function
exists for every system, and that is an empirical claim about the world rather
than a definition.
