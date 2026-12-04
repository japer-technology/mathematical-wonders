---
id: '204'
slug: gauss-law
title: Gauss’s law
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
  latex: '\oint E\cdot dA = Q_{enc}/\varepsilon _{0}'
  source: ∮ E·dA = Q_enc/ε₀
  confidence: medium
  notes:
  - 'left in math mode as variables: dA'
symbols:
- symbol: E
  meaning: the electric field vector at a point of the surface, in volts per metre
  status: unverified
- symbol: dA
  meaning: the vector area element of the surface, of magnitude equal to a small area and pointing along the outward normal
  status: unverified
- symbol: ∮
  meaning: the integral over a closed surface, one with no boundary curve
  status: unverified
- symbol: Q_enc
  meaning: the net charge enclosed by the surface, counted with sign, in coulombs
  status: unverified
- symbol: ε₀
  meaning: the vacuum permittivity, about 8.854 × 10⁻¹² farads per metre
  status: unverified
- symbol: ρ
  meaning: the volume charge density, in coulombs per cubic metre
  status: unverified
- symbol: dV
  meaning: the volume element used when the enclosed charge is written as a volume integral
  status: unverified
- symbol: ∇·
  meaning: the divergence operator, the flux out of a small closed surface per unit volume
  status: unverified
connection: "charge inside a closed surface ↔ flux of the field through that surface"
payoff: "The solid-angle mechanism behind shape independence, so any closed surface counts enclosed sources exactly"
connections:
- '203'
- '141'
- '194'
sources: []
status: editorial-review
accessibility:
  spoken: The flux of the electric field through any closed surface equals the net charge enclosed by that surface divided by the vacuum permittivity.
  equations:
  - alt: The flux through a sphere of radius r equals Q divided by four pi epsilon-zero r squared, multiplied by four pi r squared, which equals Q divided by epsilon-zero.
    note: flux through a sphere centred on a point charge
  - alt: The flux through one of the three far faces of a cube with a charge at a corner is Q divided by twenty-four epsilon-zero, which is four point seven times ten to the third newton metre squared per coulomb.
    note: corner-of-a-cube worked example
  equations:
    - alt: "The worked field: E equals Q over four pi epsilon-zero r squared, which is eight point nine nine times ten to the fifth newtons per coulomb."
    - alt: "The cube-symmetry flux: the flux through one face equals Q over twenty-four epsilon-zero, about four point seven times ten cubed newton metres squared per coulomb."
  status: auto
editorial:
  imported: false
  word_count: 1318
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
  - the priority between Cavendish, Coulomb and Gauss rests on secondary accounts, and the bib needs entries for Coulomb’s 1785 memoir and Maxwell’s 1879 edition of Cavendish’s electrical researches
  - the equivalence of the flux law with Coulomb’s law for static fields is asserted, not proved in full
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

Wrap a charge in a closed surface of any shape. Dent the surface, stretch it,
move it to the other side of the room. The field at each point changes, often by a
large factor, yet the total flux does not change at all. It depends on one thing
only: the net charge inside.

That is the content of Gauss’s law, and it is stranger than the formula
suggests. A surface integral normally depends on every detail. Here the detail
cancels exactly, because the field of a point charge falls as
the inverse square of distance while the area of a patch grows as the square of
distance. One factor undoes the other, and what survives is a count of sources. The pair of factors has a single name: solid angle. Seen from the charge, the surface becomes a shape on the sky, and the law is a statement about that shape.

### The expression

The display is an integral law, one of Maxwell’s four equations in its flux
form. The circle on the integral sign marks a closed surface: one with no edge,
such as a sphere or a crumpled bag. The element $dA$ points along the outward
normal, so the integral is a signed sum over the whole surface.

$Q_{enc}$ is the net charge inside, counted with sign, and $\varepsilon_0$ fixes
the units. The surface may be any closed surface, and the charges may move: the law
holds generally, not only in electrostatics. A charge lying exactly on the
surface needs a limiting argument.

The divergence theorem turns it into the local law entry 203 opens with,
$\nabla\cdot E=\rho/\varepsilon_0$, provided the field is differentiable. The
integral form survives where the differential form is awkward, as at an idealised
point charge.

### The meaning

Picture the field as a set of lines; where they begin and end is entry 203’s subject.
Flux counts lines crossing the surface, with a sign for the
direction. A closed surface containing no net charge has as many lines leaving
as entering, so the total is zero. A surface containing a net charge has a
surplus on one side.

The surface is a detector that answers one question. It does not measure the
field, the distance to the charge or the shape of the arrangement. It counts the
net source inside, and each patch’s contribution is set by the solid angle it subtends.

### The symbols

$E$ is the electric field on the surface, in volts per metre, and $dA$ is an
outward area element. $Q_{enc}$ is the enclosed charge in coulombs, and
$\varepsilon_0$ is about $8.854\times10^{-12}$ F/m. When the enclosed charge is
spread out, it is written as $\int\rho\,dV$, with $\rho$ the charge density and
$dV$ the volume element, and the law becomes
$\oint E\cdot dA=\int\rho\,dV/\varepsilon_0$.

The symbol $\nabla\cdot$ is the divergence, the local version: flux out of a
small volume divided by the volume, in the limit.

### The discovery

The inverse-square law for the force between charges is associated with
Coulomb’s torsion-balance experiments, published in the 1780s. Cavendish had
reached a similar result earlier and left it unpublished. The flux theorem
itself is due to Gauss, who stated it in the 1830s; it appeared in print much
later, in his collected works.

The mathematical content is older than the physics. For any field falling as the
inverse square of distance, the flux through a closed surface counts the sources
inside; that is a theorem in potential theory, and it can be proved without
mentioning electricity. Which of the three should be credited, and how much
Cavendish anticipated, is a question this entry cannot settle without source
records.

### The insight

The mechanism is solid angle. A point charge at the centre of a sphere of radius
$r$ gives a field $q/(4\pi\varepsilon_0r^2)$ over an area $4\pi r^2$, and the
product is $q/\varepsilon_0$; the radius has gone. The same cancellation works for
a patch of any shape and any orientation, because a patch of area $dA$ at
distance $r$ subtends the solid angle $dA\cos\theta/r^2$, and the flux through it
is $(q/4\pi\varepsilon_0)$ times that solid angle.

So the flux through any patch depends only on how much of the sky it covers. A
closed surface seen from a charge inside covers the whole sky once, giving $4\pi$
and hence $q/\varepsilon_0$. Seen from a charge outside, it covers every direction
as often entering as leaving, and the signed total is zero. Shape independence is
a fact about how a closed surface wraps a point, not about electricity.

### The demonstration

A charge $Q=1.0\ \mu$C sits at the centre of a sphere of radius $0.10$ m. The
field at the surface is

$$
E=\frac{Q}{4\pi\varepsilon_0r^2}=8.99\times10^{5}\ \text{N/C},
$$

and the area is $4\pi r^2=0.1257$ m². The flux is therefore
$8.99\times10^{5}\times0.1257=1.13\times10^{5}$ N m²/C. The law predicts
$Q/\varepsilon_0=1.0\times10^{-6}/8.854\times10^{-12}=1.13\times10^{5}$, in
agreement.

Now put the same charge at a corner of a cube of side $a$. Through each of the
three faces meeting at that corner the field is parallel to the face, so the flux
is zero. Eight such cubes, stacked around the corner, fill all of space; by
symmetry each takes one eighth of the total flux, $Q/(8\varepsilon_0)$. Inside
one cube the three remaining faces are related by a rotation that fixes the
charge and the cube, so each takes a third of that eighth:

$$
\Phi_{\text{one face}}=\frac{Q}{24\varepsilon_0}=4.7\times10^{3}\ \text{N m}^2/\text{C}.
$$

The cube encloses the same charge and returns the same total flux,
$Q/\varepsilon_0$, although no two points of the two surfaces see the same
field. A charge at the centre of the cube would instead give $Q/(6\varepsilon_0)$
per face, four times larger; position inside the surface matters for the
distribution but not for the total.

Finally, apply the divergence theorem to an arbitrary volume:
$\int\nabla\cdot E\,dV=Q/\varepsilon_0=\int\rho\,dV/\varepsilon_0$. Since the
volume was arbitrary, the integrands agree, which is the differential form.

### The significance

The law converts a symmetry into a field. For a uniformly charged sphere the
field outside is that of a point charge at the centre; for an infinite line it
gives $E=\lambda/(2\pi\varepsilon_0r)$; for an infinite sheet it gives the
position-independent field $\sigma/(2\varepsilon_0)$. None of these needs an
integral over the charge distribution.

The same argument, with $1/(4\pi\varepsilon_0)$ replaced by $-G$, gives Gauss’s
law for gravity, and with it the shell theorem that lets a planet be treated as a
point mass. In differential form the law constrains any candidate field at every
instant, which is how it enters numerical field solvers and the derivation of
charge conservation.

### The connections

**[203](#w203)** contains this law as its first equation, in the differential
form $\nabla\cdot E=\rho/\varepsilon_0$. **[141](#w141)** is the generalised
Stokes theorem, of which the divergence theorem used above is the
three-dimensional case. **[194](#w194)** is Newton’s gravitation, whose
inverse-square field obeys the same flux law with $-4\pi G$ in place of
$1/\varepsilon_0$.

### The reflection

The surface does not measure the field. It counts sources, and it can do so
because three-dimensional space makes the field of a point source dilute exactly
as fast as a surface grows. Change the dimension or the force law and the law
would need a different constant, or would fail.
