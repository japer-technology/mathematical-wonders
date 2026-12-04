---
id: '203'
slug: maxwell-equations
title: Maxwell’s equations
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
  latex: '\nabla \cdot E=\rho /\varepsilon _{0}, \nabla \cdot B=0, \nabla \times E=-\partial B/\partial t, \nabla \times B=\mu _{0}J+\mu _{0}\varepsilon _{0}\partial E/\partial t'
  source: ∇·E=ρ/ε₀, ∇·B=0, ∇×E=-∂B/∂t, ∇×B=μ₀J+μ₀ε₀∂E/∂t
  confidence: high
  notes:
  - the displayed form is the differential form with total charge and current densities; the integral forms are discussed in the body
symbols:
- symbol: E
  meaning: the electric field vector, in volts per metre
  status: unverified
- symbol: B
  meaning: the magnetic field vector, in tesla
  status: unverified
- symbol: ρ
  meaning: the total electric charge density, in coulombs per cubic metre
  status: unverified
- symbol: J
  meaning: the total electric current density, in amperes per square metre
  status: unverified
- symbol: ε₀
  meaning: the vacuum permittivity, about 8.854 × 10⁻¹² farads per metre
  status: unverified
- symbol: μ₀
  meaning: the vacuum permeability, about 1.257 × 10⁻⁶ henries per metre
  status: unverified
- symbol: ∇·
  meaning: the divergence operator, the flux out of a small closed surface per unit volume in the limit of a shrinking surface
  status: unverified
- symbol: ∇×
  meaning: the curl operator, the circulation around a small loop per unit area in the limit of a shrinking loop
  status: unverified
- symbol: ∂/∂t
  meaning: the partial derivative with respect to time, holding position fixed
  status: unverified
- symbol: c
  meaning: the speed of the waves the equations permit in vacuum, 2.998 × 10⁸ metres per second
  status: unverified
connection: "four local field laws ↔ light as a self-propagating electromagnetic wave"
payoff: "The unification of radio, light and X-rays as one field theory whose wave speed is set by two laboratory constants"
connections:
- '204'
- '205'
- '184'
sources: []
status: editorial-review
accessibility:
  spoken: Four local laws couple the electric and magnetic fields to charge and current; together they imply that light is an electromagnetic wave travelling at a speed fixed by two laboratory constants.
  equations:
  - alt: The divergence of the electric field equals the charge density divided by the vacuum permittivity, so electric field lines begin and end on charge.
    note: Gauss's law, the first of the four displayed equations
  - alt: The divergence of the magnetic field is zero, so magnetic field lines have no ends and no magnetic charge exists.
    note: the no-magnetic-monopoles law, the second of the four displayed equations
  - alt: The curl of the electric field equals minus the rate of change of the magnetic field, so a changing magnetic field circulates the electric field.
    note: Faraday's law, the third of the four displayed equations
  - alt: The curl of the magnetic field equals the vacuum permeability times the current density plus the vacuum permeability times the vacuum permittivity times the rate of change of the electric field.
    note: the Ampère–Maxwell law, the fourth of the four displayed equations
  - alt: The rate of change of the electric field equals c squared times the curl of the magnetic field minus the current density divided by epsilon-zero, and the rate of change of the magnetic field equals minus the curl of the electric field.
    note: the two curl equations written as a first-order system
  - alt: The curl of the curl of the electric field equals minus the time derivative of the curl of the magnetic field, which equals minus mu-zero epsilon-zero times the second time derivative of the electric field.
    note: first step of the wave-equation derivation
  - alt: Del squared of the electric field equals mu-zero epsilon-zero times the second time derivative of the electric field.
    note: the resulting vacuum wave equation
  equations:
    - alt: "The two dynamical Maxwell equations: the time derivative of E equals one over mu-zero epsilon-zero times the curl of B minus J over epsilon-zero, and the time derivative of B equals minus the curl of E."
    - alt: "The double-curl identity: curl of curl of E equals minus the time derivative of the curl of B, which is minus mu-zero epsilon-zero times the second time derivative of E."
    - alt: "The wave equation: the Laplacian of E equals mu-zero epsilon-zero times the second time derivative of E."
  status: auto
editorial:
  imported: false
  word_count: 1299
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
  - the relation between Maxwell’s original twenty-equation form and the modern vector form is verified in outline; a primary-source comparison remains open
  - the priority of the displacement current (Maxwell 1861–62, 'On physical lines of force') and of the four-equation vector form (Heaviside 1884–85, collected 1893) is verified in outline; details remain for history review
  - the sign conventions and unit system are stated for SI; Gaussian-unit forms differ
  - Hertz's 1887–88 wave experiments and Einstein's 1905 paper are cited in prose but recorded in research/references.bib (added 2026-11-27) (hertz1888, einstein1905 proposed)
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

Four equations, and between them every classical electric and magnetic field. Two
state where field lines begin and end; two state how those lines curl. The curl
equations refer to each other. A changing magnetic field circulates the electric
field, and a changing electric field circulates the magnetic field, so a change
in one is a source for the other.

Eliminate one field and the other obeys a wave equation, with a speed fixed by
two constants measured in capacitor and coil experiments that never mentioned
light. The number that came out was the speed of light. In the 1860s this made
light an electromagnetic disturbance, and predicted waves nobody had yet
generated.

### The expression

The display is a system of four coupled linear partial differential equations,
first order in space and time. Each is local: it constrains the fields at a
point.

The first, $\nabla\cdot E=\rho/\varepsilon_0$, makes charge density the source of
electric flux. The second, $\nabla\cdot B=0$, denies magnetic charge. The third,
$\nabla\times E=-\partial B/\partial t$, makes a changing magnetic field
circulate $E$. The fourth,
$\nabla\times B=\mu_0J+\mu_0\varepsilon_0\,\partial E/\partial t$, makes both a
current and a changing electric field circulate $B$.

This is the microscopic form, with total charge and current densities. In a
material, bound charge is either included in $\rho$ and $J$ or separated into
polarisation and magnetisation, with $\varepsilon$ and $\mu$ replacing the vacuum
constants. The fields are assumed classical and the units SI; the integral forms
follow from the divergence theorem and Stokes’ theorem.

### The meaning

The working picture is a field line. Divergence measures how strongly a small
volume acts as a source; curl measures how strongly a small loop is stirred. A
vector field is determined by its divergence, its curl and its boundary values,
so the four equations fix both fields once the sources are given.

Magnetic lines have no ends. Electric lines begin on positive charge and end on
negative charge. The curl equations add the dynamical part: a changing field is
itself a source of the other, enough to produce radiation.

### The symbols

$E$ and $B$ are vector fields, measured in volts per metre and tesla. $\rho$ is
charge per unit volume and $J$ is current per unit area. $\varepsilon_0$ and
$\mu_0$ are the vacuum constants, about $8.854\times10^{-12}$ F/m and
$1.257\times10^{-6}$ H/m. The operator $\nabla\cdot$ contracts a field to a
scalar, $\nabla\times$ produces a vector, and $\partial/\partial t$ is taken at
fixed position.

The constant $c$ is not independent. The metre is defined so that
$c=299\,792\,458$ m/s exactly, and $\varepsilon_0=1/(\mu_0c^2)$, so their product
is fixed by definition while their separate values are measured.

### The discovery

Maxwell did not write the four equations in this form. Faraday had the lines of
force and the law of induction, Ampère and Gauss had their flux and circulation
laws. The missing ingredient was the displacement current: a changing electric
field must itself produce a magnetic field. Maxwell introduced that term in the
early 1860s and used it, in his 1865 paper and the 1873 treatise, to argue that
light is an electromagnetic vibration.

The four-line form is later. Heaviside, using Gibbs’s vector notation, rewrote
Maxwell’s larger set of scalar equations as four vector equations in the 1880s,
and Hertz generated the predicted waves at the end of that decade. Which parts of
the synthesis belong to Maxwell, Faraday, Neumann and Heaviside is a question for
the historical record, which this entry does not yet cite.

### The insight

The two curl equations are a coupled first-order system. Written out,

$$
\frac{\partial E}{\partial t}=\frac{1}{\mu_0\varepsilon_0}\nabla\times B-\frac{J}{\varepsilon_0},
\qquad
\frac{\partial B}{\partial t}=-\nabla\times E .
$$

The time derivative of each field is a spatial operator applied to the other.
Differentiate once more: a changing magnetic field produces a curling electric
field, a curling electric field is a changing electric field, and the cycle
closes. The disturbance cannot stay where it is.

There is a compact way to say why it travels rather than growing or fading. In
vacuum the operator sending $(E,B)$ to $(c^2\nabla\times B,-\nabla\times E)$ is
antisymmetric with respect to the field energy, so its eigenvalues are imaginary.
Imaginary eigenvalues mean oscillation at a frequency proportional to wavenumber,
and the constant of proportionality is the wave speed.

### The demonstration

Work in free space, so that $\rho=0$ and $J=0$. Take the curl of Faraday’s law
and substitute the Ampère–Maxwell law on the right:

$$
\nabla\times(\nabla\times E)
=-\frac{\partial}{\partial t}(\nabla\times B)
=-\mu_0\varepsilon_0\frac{\partial^2E}{\partial t^2}.
$$

The identity $\nabla\times(\nabla\times E)=\nabla(\nabla\cdot E)-\nabla^2E$,
together with $\nabla\cdot E=0$, turns the left side into $-\nabla^2E$. Hence

$$
\nabla^2E=\mu_0\varepsilon_0\frac{\partial^2E}{\partial t^2},
$$

the wave equation with speed $c=1/\sqrt{\mu_0\varepsilon_0}$. The product of the
vacuum constants is $1.1127\times10^{-17}$ s²/m², whose reciprocal square root is
$2.998\times10^8$ m/s. That is the measured speed of light, and the agreement is
why the two subjects merged.

A plane wave tests the field ratio. Take $E=E_0f(z-ct)\,\hat x$ and
$B=B_0f(z-ct)\,\hat y$. Then $\nabla\times E=E_0f'(z-ct)\,\hat y$ and
$-\partial B/\partial t=cB_0f'(z-ct)\,\hat y$, so $E_0=cB_0$. An electric
amplitude of $1.0\times10^4$ V/m carries a magnetic amplitude of
$3.34\times10^{-5}$ T. The amplitudes are not independent; their ratio is the
same constant that fixes the speed.

This is a proof for the vacuum case, given the four equations. It does not
derive those equations, which are the physical input.

### The significance

The first consequence was a spectrum. Radio waves, microwaves, infrared, visible
light, ultraviolet, X-rays and gamma rays differ in wavelength and in how they
are produced, but they obey the same four equations and travel at the same speed
in vacuum. Hertz’s apparatus produced waves metres long; by 1901 they carried
commercial messages across the Atlantic.

The second consequence was structural. The equations supply a speed without
naming a reference frame, which sits badly with Newtonian mechanics. Lorentz and
Poincaré found transformations that preserve the equations, and Einstein’s 1905
paper took the invariance as a postulate. The constant $c$ moved from
electromagnetism into the structure of space and time.

The third was that the vacuum acquired properties. The fields carry energy with
density $\tfrac12(\varepsilon_0E^2+B^2/\mu_0)$ and momentum with density
$E\times B/(\mu_0c^2)$, which is why light exerts pressure.

### The connections

**[204](#w204)** is the first of the four, written as a flux law: the charge
inside a closed surface fixes the flux through it. **[205](#w205)** is the third:
a changing magnetic flux drives a circulation of $E$, and the sign records the
direction of the opposition. **[184](#w184)** is the equation Maxwell’s system
produces, with the speed supplied by the medium rather than by two vacuum
constants.

### The reflection

The equations do not say what light is made of. They say that a disturbance in
two fields, each the other’s source when it changes, must travel at a speed set
by two laboratory constants. Light stopped being a separate subject when that
number came out right, and the vacuum stopped being empty when the fields were
given energy of their own.
