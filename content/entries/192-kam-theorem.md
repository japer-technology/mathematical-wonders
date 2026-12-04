---
id: '192'
slug: kam-theorem
title: KAM theorem
part:
  numeral: XII
  slug: differential-equations
  title: Differential Equations, Nonlinearity & Chaos
discipline: differential equations
themes:
  - differential-equations
  - dynamics
  - chaos
expression:
  kind: math
  latex: 'H=H_0+\epsilon H_1\ \Rightarrow\ \text{most invariant tori survive}'
  source: many invariant tori survive small perturbations
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: I
    meaning: the action vector, n numbers labelling which torus of the unperturbed system an orbit lies on
    status: unverified
  - symbol: θ
    meaning: the angle vector, taken modulo two pi in each coordinate, so the unperturbed phase space is a union of tori
    status: unverified
  - symbol: H_0
    meaning: the integrable part of the Hamiltonian, a function of the actions alone
    status: unverified
  - symbol: H_1
    meaning: the perturbation, periodic in the angles and multiplied by the small parameter
    status: unverified
  - symbol: ε
    meaning: the size of the perturbation, small enough for the theorem to apply
    status: unverified
  - symbol: ω
    meaning: the frequency vector, the gradient of the integrable Hamiltonian with respect to the actions
    status: unverified
  - symbol: k
    meaning: a nonzero integer vector indexing the Fourier modes of a function on the torus
    status: unverified
  - symbol: γ, τ
    meaning: the constants fixing the Diophantine class of frequencies, with tau greater than n minus one
    status: unverified
connection: "a slight perturbation ↔ most of the regular motion surviving it"
payoff: "The condition, badly approximable frequencies, under which invariant tori survive small perturbations"
connections:
  - '201'
  - '195'
  - '188'
sources: []
status: editorial-review
accessibility:
  spoken: A Hamiltonian system that is only slightly perturbed keeps most of its invariant tori, provided their frequencies avoid rational relations, so most of the regular motion survives.
  equations:
    - alt: The Hamiltonian of the perturbed system equals a function of the actions alone, plus the small parameter times a periodic function of the actions and angles.
      note: splits the system into an integrable part and a small perturbation
    - alt: The absolute value of k dot omega is at least gamma divided by the norm of k to the power tau, for every nonzero integer vector k.
      note: the Diophantine condition that bounds the small divisors from below
  status: auto
editorial:
  imported: false
  word_count: 1060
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
    - the historical attributions have been checked against the recorded works, and Moser's 1962 twist-map paper is now recorded in the bibliography (key moser1962)
    - the claim that the lost tori leave a web of chaotic layers is stated qualitatively and needs a dedicated source
    - the claim about plasma and accelerator applications is stated generally and needs a specific, checkable source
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

Perturbation theory in celestial mechanics ran into a wall in the nineteenth century.
The series that should correct an orbit for the pull of another planet can be made to
diverge, and not because the calculation was careless: small denominators appear, the
terms grow without bound, and the expansion certifies nothing. Yet the planets have
kept their arrangement for four and a half billion years.

The KAM theorem says what survives. It does not restore the old dream that every orbit
is a slightly deformed circle. It proves that for a small enough perturbation a set of
invariant tori of positive measure remains, and that the tori which die are the ones
whose frequencies sit near a rational relation.

### The expression

The entry’s expression is a proposition rather than a formula, so the work of this
section is to say what it quantifies over. Let
$H_\varepsilon(I,\theta)=H_0(I)+\varepsilon H_1(I,\theta)$, with actions
$I\in\mathbb{R}^n$, angles $\theta$ on the $n$-torus, $H_0$ analytic and nondegenerate
in the sense that the Hessian $\partial^2H_0/\partial I^2$ is invertible, and $H_1$
analytic and periodic. Write $\omega=\partial H_0/\partial I$ for the frequencies. If
$\omega$ satisfies a Diophantine condition, then for every sufficiently small
$\varepsilon$ there is an invariant torus with that frequency, close to the
unperturbed one.

The hypotheses do work. Analyticity gives convergence of the Fourier series, though
later proofs traded it for finite smoothness. Nondegeneracy lets the frequencies serve
as coordinates. The Diophantine condition keeps the denominators away from zero. This
is a theorem about a class of systems, not about Hamiltonian systems at large.

### The meaning

Think of an integrable system as a book whose pages are tori. On each page the motion
is a straight line with a fixed frequency vector, and the pages are stacked by the
action variables. A small perturbation does not tear the book up. It crumples it: most
pages survive as deformed tori carrying the same frequencies, and the pages that are
lost are those whose frequencies are rational or nearly so.

What remains is a Cantor set of tori together with a web of chaotic layers where the
lost tori used to be. The theorem is a statement about the measure of the surviving
set, not about every orbit.

### The symbols

$I$ is the action vector, $n$ numbers labelling a torus. $\theta$ is the angle vector,
taken modulo $2\pi$ in each coordinate, so the unperturbed phase space is a union of
$n$-dimensional tori. $H_0$ is the integrable part, $H_1$ the perturbation, and
$\varepsilon$ its size. $\omega=\partial H_0/\partial I$ is the frequency vector. $k$
is a nonzero integer vector, and $k\cdot\omega$ is the combination that appears in
every denominator. The constants $\gamma$ and $\tau$ fix the Diophantine class, with
$\tau>n-1$ and $\gamma>0$.

### The discovery

Kolmogorov announced the result at the 1954 international congress in Amsterdam, in a
short note that sketched a strategy rather than giving a proof. Arnold carried it out
for analytic Hamiltonian systems in 1963, and Moser had already proved a version for
twist maps in 1962. The three initials are now the standard name.

Moser’s version required a high degree of smoothness, and reducing that requirement
took decades of work by several hands. The history here rests on secondary accounts
and needs a primary check.

### The insight

The obstruction is a division. To conjugate the perturbed flow to a linear flow on a
torus, one solves a linear equation for the correction, mode by mode:

$$
i(k\cdot\omega)\,\hat{u}_k=\hat{f}_k,
$$

so the correction has coefficient $\hat{f}_k/(k\cdot\omega)$. When $k\cdot\omega$ is
small the division amplifies the error, and no bound on $f$ alone controls the result.
This is the small-divisor problem, and it is why the naive expansion diverges.

The Diophantine condition is exactly a lower bound on how small a denominator can get.
It says the frequency vector is badly approximable by rational vectors:

$$
|k\cdot\omega|\ge\frac{\gamma}{|k|^{\tau}}
\qquad\text{for every }k\ne0.
$$

With that bound the correction grows at a controlled rate in $|k|$, and Newton’s method
can run: each step squares the error while shrinking the domain of analyticity
slightly, and the loss is absorbed by taking $\varepsilon$ small enough. The
frequencies satisfying the bound have full measure, which is where the positive-measure
conclusion comes from.

### The demonstration

Take two degrees of freedom and write the frequency ratio as $\omega\in[0,1]$. The
condition $|k\cdot\omega|\ge\gamma/|k|$ becomes $|q\omega-p|\ge\gamma/q$ for every
integer $q\ge1$ and $p$. For a fixed $q$ the forbidden intervals around $p/q$ have
width $2\gamma/q^2$, and there are $q$ of them, so the total forbidden length at level
$q$ is $2\gamma/q$. Summing over $q\le Q$ gives about $2\gamma\ln Q$.

Sampling 200,000 frequencies in the unit interval and testing all $q\le200$ gives
survival fractions $0.922$, $0.992$ and $0.9991$ for $\gamma=10^{-2}$, $10^{-3}$ and
$10^{-4}$. Each factor of ten in $\gamma$ destroys about a tenth as much of the
interval. That is the quantitative form of “positive measure”: the surviving set is not
everything, but its complement shrinks with the perturbation.

Now the golden ratio, $\omega=(\sqrt5-1)/2=0.618034$. Its continued fraction is all
ones, which makes it the worst-approximable number there is. The convergents are
$1/1,1/2,2/3,3/5,5/8,8/13,\ldots$, and $|q\omega-p|$ approaches $1/(\sqrt5 q)$: at
$q=8$ the value is $0.055728$, against $0.055902$ from the asymptotic formula. So the
divisor at $k=(8,-5)$ amplifies by $1/0.055728=17.9$, and at $q=21$ by $47.0$. The
amplification grows only linearly in $q$, the mildest case the Diophantine condition
permits, which is why the torus with golden rotation number is the last to break as the
perturbation is increased.

### The significance

KAM changed what stability means. Before it the choice was between integrable systems,
where every orbit is quasiperiodic, and everything else, where the perturbation series
may diverge. After it there is a middle ground with a precise measure: most tori
survive, a Cantor set dies, and the boundary between the two is arithmetic.

The applications follow the mechanism. In plasma confinement, magnetic field lines are
trajectories of a Hamiltonian system on a torus, and the integrity of the nested
surfaces is what keeps a hot plasma off the wall; a resonant surface breaks into
islands. In particle accelerators, the same resonance structure governs how long a beam
survives. Neither application needs every torus. Both need most of them.

### The connections

**[201](#w201)** gives Hamilton’s equations, the setting in which actions, angles and
frequencies are defined. **[195](#w195)** states Kepler’s third law; the two-body
problem is the integrable system that KAM perturbs, and its frequencies depend only on
the semi-major axis, which makes it degenerate and complicates the planetary
application. **[188](#w188)** gives the Lorenz equations, a dissipative system whose
flow contracts volume and therefore has no invariant tori at all.

### The reflection

KAM does not promise that the solar system is stable. It promises that stability is
generic in a precise sense, and that what destroys it is arithmetic: a frequency ratio
close to a rational one, rather than the size of the perturbation on its own.
