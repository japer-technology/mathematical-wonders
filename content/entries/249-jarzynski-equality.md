---
id: '249'
slug: jarzynski-equality
title: Jarzynski equality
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
  latex: \langle e^{-\beta W}\rangle = e^{-\beta \Delta F}
  source: ⟨e^{-βW}⟩ = e^{-βΔF}
  confidence: high
  notes: []
symbols:
  - symbol: β
    meaning: the inverse thermal energy, one divided by k_B times T
    status: unverified
  - symbol: W
    meaning: the work done on the system along one realisation of the protocol
    status: unverified
  - symbol: ΔF
    meaning: the free-energy difference between the equilibrium states at the final and initial values of the control parameter
    status: unverified
  - symbol: ⟨·⟩
    meaning: an average over many repetitions of the same protocol, starting from equilibrium each time
    status: unverified
  - symbol: λ
    meaning: the control parameter changed during the protocol, such as a spring constant or a pulling distance
    status: unverified
  - symbol: H
    meaning: the Hamiltonian of the system, which depends on the control parameter
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant
    status: unverified
  - symbol: T
    meaning: temperature of the bath, in kelvin
    status: unverified
  - symbol: s
    meaning: the standard deviation of the work distribution in the Gaussian example
    status: unverified
connection: "irreversible work in one run ↔ reversible free energy in the limit"
payoff: "Why an exact free-energy measurement can come from violent driving, the answer living in the rarest trajectories"
connections:
  - '243'
  - '156'
  - '246'
sources: []
status: editorial-review
accessibility:
  spoken: The average of e to the power minus beta times the work, taken over many repetitions, equals e to the power minus beta times the free-energy difference.
  equations:
    - alt: The work equals the integral over the protocol of the partial derivative of H with respect to lambda, times the rate of change of lambda, with respect to time.
      note: work as the energy delivered through the changing control parameter
    - alt: The average of e to the power minus beta W equals e to the power minus beta mu plus beta squared s squared over two, for a Gaussian work distribution with mean mu and standard deviation s.
      note: moment generating function of a Gaussian
    - alt: The average of e to the power minus beta W is greater than or equal to e to the power minus beta times the average of W, by convexity, so the average work is at least the free-energy difference.
      note: Jensen’s inequality recovering the second law
  status: auto
editorial:
  imported: false
  word_count: 1063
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
    - checked 2026-11-27; the 1997 paper and the Crooks 1999 refinement were verified against the published records, and the 2002 Liphardt et al. RNA pulling test was verified; a bibliography key for the Liphardt paper is now recorded (liphardt2002)
    - checked 2026-11-27; the Gaussian demonstration, the Jensen argument and the numerical experiment were recomputed and are consistent
    - the treatment of the bath coupling and the definition of work used here should be checked by a statistical physicist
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

Pull a molecule apart with an atomic force microscope, time after time, at the same
speed. The work recorded differs on every attempt, by amounts comparable with the
total. Thermodynamics says the average work exceeds the free-energy change, and that
the excess grows as the pulling gets faster. A quick experiment therefore looks like
a poor way to measure an equilibrium quantity.

The Jarzynski equality says otherwise. One particular average of the work equals the
free-energy difference exactly, at any speed and however violent the protocol. The
average is of an exponential rather than of the work itself, and that single change in
what is being averaged turns a losing measurement into an exact one.

### The expression

The displayed relation is an equality between two numbers: an average over an ensemble
of trajectories of a nonlinear function of the work, and a difference of thermodynamic
potentials. Four conditions come with it. The system starts in thermal equilibrium at
inverse temperature $\beta$. The same protocol $\lambda(t)$ is followed on every run.
The work $W$ is the energy delivered to the system along each trajectory. And $\Delta F$
is the free-energy difference between the equilibrium states at the initial and final
values of the control parameter, at the same temperature. At fixed volume it is the
Helmholtz free energy; at fixed pressure, the Gibbs free energy.

It is a statement about an ensemble. A single trajectory has no free energy, and no one
measurement can be checked against $\Delta F$. Nor is it an approximation that improves
as the protocol slows: the equality holds at every speed, and slowness only improves
the statistics.

### The meaning

The exponential weighting is the whole story. A run with $W$ below $\Delta F$
contributes a term larger than one, and the deficit is multiplied by $\beta$ in the
exponent, so a rare cheap run carries enormous weight. A run far above $\Delta F$
contributes almost nothing.

The equality therefore says that the second law’s excess work is paid for by a small
population of trajectories that transiently extract work from the apparatus. Those
trajectories are rare, and the average is dominated by them. The estimator is unbiased
and slow: most samples contribute nothing, and the answer lives in the tail.

### The symbols

$\beta=1/(k_BT)$, with $k_B$ Boltzmann’s constant and $T$ the bath temperature. $W$ is
the work done on the system along one run, and $\langle\cdot\rangle$ is an average over
many repetitions, each starting from equilibrium. $\Delta F$ is the free-energy
difference. $\lambda$ is the control parameter, moved from its initial to its final
value, and $H$ is the Hamiltonian. The work is the integral of the derivative of $H$
with respect to $\lambda$ against the rate at which $\lambda$ moves:

$$
W=\int_{0}^{\tau}\frac{\partial H}{\partial\lambda}\,\dot\lambda\,dt .
$$

In the numerical example below, $s$ denotes the standard deviation of the work
distribution.

### The discovery

Christopher Jarzynski published the equality in 1997. Related fluctuation relations had
appeared earlier, but this one connected a driven process to an equilibrium free-energy
difference in a form simple enough to use in a laboratory. Gavin Crooks derived a
stronger statement shortly afterwards: a relation between the work distribution of the
forward protocol and that of the time-reversed one, from which the equality follows by
integration. Single-molecule pulling experiments tested the prediction within a decade.

The reception is part of the story. The hidden assumption is the equilibrium initial
condition: once that is stated, the result is a one-line consequence of the canonical
distribution.

### The insight

The mechanism is a change of measure. Sample initial states from the canonical
distribution, evolve them under the protocol, and weight each trajectory by
$e^{-\beta W}$. The weighted final states are distributed canonically for the final
Hamiltonian. The exponential factor is exactly the reweighting that turns a
non-equilibrium ensemble into an equilibrium one, and the equality is the statement
that the normalisation survives.

That is why the identity is exact and why it does not care about the dynamics. Any
evolution that preserves phase-space volume and delivers the prescribed work will
satisfy it. The physics sits in the canonical initial condition, not in the equations of
motion.

### The demonstration

Model the work as a Gaussian random variable with mean $\mu$ and standard deviation
$s$. Its moment generating function gives

$$
\left\langle e^{-\beta W}\right\rangle
=\exp\left(-\beta\mu+\tfrac12\beta^{2}s^{2}\right),
$$

so setting the two sides equal gives $\Delta F=\mu-\beta s^{2}/2$. Choose
$\mu=3k_BT$ and $s=2k_BT$. Then
$\beta\Delta F=3-2=1$, and the average is $\exp(-3+2)=e^{-1}=0.3679$, which is
$\exp(-\beta\Delta F)$. The mean work exceeds the free-energy difference by
$\beta s^{2}/2=2k_BT$: that is the dissipated work, and it is exactly the Jensen gap.

A numerical check makes the statistics visible. Drawing two hundred thousand samples
from that Gaussian and averaging the exponential gave an estimate of $0.978\,k_BT$ for
$\Delta F$, about two per cent below the true $1.000\,k_BT$, with a standard error of
about one and a half per cent. The naive estimate, the mean work of $3.00\,k_BT$, is
three times too large. Both facts matter: the exponential average is correct in the
limit and noisy at any finite number of runs, while the average work is biased upwards
by the dissipation.

The second law is a corollary. Since the exponential is convex,

$$
\left\langle e^{-\beta W}\right\rangle\ge e^{-\beta\langle W\rangle},
$$

so $e^{-\beta\Delta F}\ge e^{-\beta\langle W\rangle}$ and therefore
$\langle W\rangle\ge\Delta F$. Jensen’s inequality does the work, and the size of the
gap is the average dissipated energy. Nothing here needs a dynamical argument, an arrow
of time or a coarse-graining step.

### The significance

Free-energy differences decide binding, folding and phase stability, and they are hard
to measure because they are not observables. The equality turned a driven experiment
into a free-energy measurement: pull, record the work distribution, extract
$\Delta F$. The same logic underlies the nonequilibrium estimators used in molecular
dynamics, where steering a simulation along a path is far cheaper than equilibrating
at every intermediate point.

Conceptually it relocates irreversibility. The second law is not a statement about
individual trajectories, which can run backwards in work as easily as forwards; it is a
statement about the mean of an exponential, and that mean has a definite value even
when every individual run varies.

### The connections

**[243](#w243)** states the second law, and the demonstration shows it following from
convexity in one line. **[156](#w156)** gives Jensen’s inequality, which is the whole
mechanism: the exponential average cannot fall below the exponential of the average.
**[246](#w246)** develops the Gibbs free energy, the constant-pressure version of the
potential whose difference appears on the right-hand side.

### The reflection

The second law is not evaded here; it is derived, and the equality adds the exact size
of the correction. The price of that exactness is an average dominated by the runs least
likely to be seen, which is why a formula that is exact in principle still needs care in
practice.
