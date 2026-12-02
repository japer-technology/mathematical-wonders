---
id: '217'
slug: schwarzschild-solution
title: Schwarzschild solution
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
  latex: ds^{2}=-\left(1-\frac{r_{s}}{r}\right)c^{2}dt^{2}+\frac{dr^{2}}{1-r_{s}/r}+r^{2}\left(d\theta^{2}+\sin^{2}\theta\,d\varphi^{2}\right)
  source: r_s=2GM/c²
  confidence: medium
  notes:
    - 'the imported line displayed the Schwarzschild radius alone; the editor displays the metric, the object the entry treats; the radius formula is defined in the body'
symbols:
  - symbol: rₛ
    meaning: the Schwarzschild radius, a coordinate radius associated with a mass
    status: unverified
  - symbol: G
    meaning: Newton’s constant of gravitation
    status: unverified
  - symbol: M
    meaning: the mass parameter of the solution, equal to the total mass measured at infinity
    status: unverified
  - symbol: c
    meaning: the speed of light in vacuum
    status: unverified
  - symbol: r
    meaning: the radial coordinate, defined so that a sphere at radius r has area four pi r squared
    status: unverified
  - symbol: t
    meaning: the time coordinate of a distant static observer
    status: unverified
  - symbol: τ
    meaning: proper time of a clock held at fixed r
    status: unverified
  - symbol: θ, φ
    meaning: the usual angular coordinates on the sphere
    status: unverified
  - symbol: ds²
    meaning: the squared line element, the spacetime distance between nearby events
    status: unverified
connection: "a spherical mass ↔ the radius at which its escape velocity reaches the speed of light"
payoff: "Why the horizon is a coordinate breakdown rather than a singularity, a vacuum solution fixed entirely by mass"
connections:
  - '216'
  - '218'
  - '223'
sources: []
status: editorial-review
accessibility:
  spoken: The squared spacetime distance equals minus, one minus r sub s over r, times c squared d t squared, plus d r squared over one minus r sub s over r, plus r squared times d theta squared plus sine squared theta d phi squared.
  equations:
    - alt: The line element equals minus one minus r sub s over r, times c squared d t squared, plus d r squared divided by one minus r sub s over r, plus r squared times the angular part.
      note: the Schwarzschild metric written in Schwarzschild coordinates
    - alt: The integral from r sub s to two r sub s of d r divided by the square root of one minus r sub s over r equals two point two nine six times r sub s.
      note: proper distance from the horizon to twice the horizon radius
  status: auto
editorial:
  imported: false
  word_count: 1132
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
    - the closed-form value of the proper-distance integral is quoted numerically, not derived step by step
    - Droste’s independent 1916–1917 paper is verified, but the bib needs droste1917, oppenheimer1939 and eht2019 keys before the record can cite them
    - the claim that the horizon was reinterpreted only in the 1950s and 1960s needs a history-of-physics review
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

Compress the Sun to a ball 5.9 kilometres across and light can no longer leave
its surface. The formula that says so is four symbols long, and it was found
within weeks of the field equations themselves. Nothing in the equations asks
for a horizon. The horizon appears because a particular exact solution has one.

That is the surprise worth sitting with. General relativity is a local theory of
curvature, and a global statement about escape follows from it: not as an extra
assumption, but as a property of one solution among many.

### The expression

The formula is an algebraic definition, not an equation of motion. It converts a
mass into a length, and it belongs to one particular solution rather than to the
theory in general. The $2$ comes from the metric coefficient; $G$ and $c$ set
the units; $M$ is the mass parameter of the solution.

The solution itself is the Schwarzschild metric,

$$
ds^{2}=-\left(1-\frac{r_{s}}{r}\right)c^{2}dt^{2}
+\frac{dr^{2}}{1-r_{s}/r}+r^{2}\left(d\theta^{2}
+\sin^{2}\theta\,d\varphi^{2}\right),
$$

which holds under three conditions: spherical symmetry, vacuum outside the
source, and vanishing cosmological constant. It is asymptotically flat, so $M$
can be read off from the orbits of distant bodies.

### The meaning

$r_{s}$ is the radius at which the coefficient of $dt^{2}$ vanishes. A clock held
at that radius would, as judged by a distant observer, stop. That is not a
statement about the clock. It is a statement about the coordinate $t$, which
stops being a good label for time there.

The surface is not made of anything and it is not a singularity of curvature.
The full contraction of the Riemann tensor,
$R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=48G^{2}M^{2}/(c^{4}r^{6})$, is
perfectly finite at $r=r_{s}$ and diverges only at $r=0$. The horizon is a place
where the coordinate description fails, not where the geometry ends. The older
reading, that escape velocity there reaches $c$, gives the right radius for the
wrong reason, and it is an analogy rather than a derivation.

### The symbols

$r_{s}$ is the Schwarzschild radius, a coordinate radius. $G$ is Newton’s
constant, $c$ the speed of light, and $M$ the mass parameter: the mass that a
distant observer would assign from Kepler’s third law, not a volume integral of
density. In the metric, $r$ is defined so that the sphere at coordinate $r$ has
area $4\pi r^{2}$, which is why it is not the proper distance from the centre.
$t$ is the time of a distant static observer, $\tau$ the proper time of a local
one, and $\theta,\varphi$ the usual angles. Units are SI unless $c=1$ is stated.

### The discovery

Schwarzschild found the solution in early 1916, while serving in the German
army, and communicated it through Einstein to the Prussian Academy. Droste
independently arrived at the same metric at about the same time.

The interpretation took far longer than the derivation. For decades the surface
at $r_{s}$ was treated by many as an artefact of the coordinates, and the
argument over whether it could form at all continued into the 1930s, when
Oppenheimer and Snyder analysed collapse. The modern reading, with coordinates
that continue smoothly through the horizon, is a product of the late 1950s and
the 1960s. These attributions are unverified here.

### The insight

The mechanism is that symmetry plus vacuum leaves almost nothing free. Write the
metric with two unknown functions, $g_{tt}=-e^{2\alpha(r)}c^{2}$ and
$g_{rr}=e^{2\beta(r)}$. In vacuum the time-time and radial components of the
Ricci tensor vanish, and their combination gives
$\alpha^{\prime}(r)+\beta^{\prime}(r)=0$. So $\alpha+\beta$ is constant, and asymptotic flatness
sets that constant to zero: the two functions are reciprocal.

One equation remains, and it integrates directly to
$e^{2\alpha}=1-2\mu/r$ for some constant $\mu$. Matching to the weak field at
large $r$, where $g_{tt}\approx-(1+2\Phi/c^{2})$ with $\Phi=-GM/r$, identifies
$\mu=GM/c^{2}$. The horizon is then not an extra ingredient but the zero of a
function that the equations forced to have that shape. This is a sketch of the
standard derivation; the intermediate steps are a page of algebra.

### The demonstration

Evaluate the formula. For the Sun, $r_{s}=2.954$ km, so the horizon diameter is
$5.908$ km. For the Earth it is $8.87$ mm. For a person of $70$ kg it is
$1.04\times10^{-25}$ m, some ten orders of magnitude smaller than a proton. For
the black hole at the centre of the Galaxy, with mass $4.3\times10^{6}$ solar
masses, it is $1.27\times10^{10}$ m, or $0.085$ astronomical units.

The Newtonian reading gives an exact identity as a check:
$v^{2}=2GM/r_{s}=c^{2}$ by construction, so the escape speed at $r_{s}$ is $c$
to the last digit. That identity is why the radius is easy to remember and why
it is misleading: it comes from a coincidence between the Newtonian expression
and the relativistic one, not from a derivation.

A better test is the proper distance from the horizon to twice the horizon
radius, which is not $r_{s}$:

$$
\int_{r_{s}}^{2r_{s}}\frac{dr}{\sqrt{1-r_{s}/r}}=2.296\,r_{s}.
$$

For the Sun that is $6.78$ km, against a coordinate difference of $2.95$ km. The
horizon sits at a finite distance from points just outside it. Space does not
end there, and a falling observer crosses it in finite proper time.

The fourth check is observational. For a Schwarzschild black hole the edge of
the shadow has radius $\sqrt{27}\,GM/c^{2}=2.598\,r_{s}$. For the black hole in
M87, with mass $6.5\times10^{9}$ solar masses at $16.8$ Mpc, that predicts an
angular diameter of $39.7$ microarcseconds. The Event Horizon Telescope
collaboration reported a ring of about $42$ microarcseconds in 2019.

### The significance

The solution turned a mathematical possibility into an astrophysical object
with a measurable size. The masses of black holes are now quoted in units that
come straight from this formula, and the images of M87 and of Sagittarius A\*
are fits to the predicted shadow. Binary black hole mergers detected as
gravitational waves carry the same parameter: the ringdown frequency of the
final object is set by its mass through the horizon scale.

There is a structural consequence as well. The solution is a one-parameter
family, so a spherical vacuum has no other freedom: no extra field, no hair.
Everything about the exterior is fixed by the mass, which is what makes the
theory testable with a single number per body.

### The connections

**[216](#w216)** is the equation this solution solves, with the stress-energy
tensor set to zero outside the source. **[218](#w218)** reads the $g_{tt}$
coefficient as a clock rate, which is where the horizon first becomes visible as
physics. **[223](#w223)** attaches an entropy to the horizon area, $4\pi r_{s}^{2}$,
and that is where the classical solution begins to strain.

### The reflection

The formula equates a mass with a length, and the length is the scale at which
the Newtonian picture stops being self-consistent. It does not mark where
general relativity breaks. It marks where the older description of gravity can
no longer be patched up, which is a different and more useful statement.
