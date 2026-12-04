---
id: '183'
slug: heat-equation
title: Heat equation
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
  latex: '\partial u/\partial t=\alpha \nabla ^{2}u'
  source: ∂u/∂t=α∇²u
  confidence: high
  notes: []
symbols:
  - symbol: u
    meaning: the temperature, or another diffusing quantity, at position x and time t
    status: verified
  - symbol: t
    meaning: time, the single independent variable that the equation is first order in
    status: verified
  - symbol: x
    meaning: position in space, a vector in two or three dimensions and a single coordinate on a rod
    status: verified
  - symbol: α
    meaning: the thermal diffusivity of the material, in square metres per second, assumed constant
    status: verified
  - symbol: ∇²
    meaning: the Laplacian, the sum of the second partial derivatives in the spatial variables
    status: verified
  - symbol: k
    meaning: the wavenumber of a sinusoidal temperature profile, in radians per metre
    status: verified
  - symbol: L
    meaning: the length of the insulated rod in the worked example
    status: verified
connection: "local imbalance ↔ smoothing at a rate fixed by wavelength"
payoff: "The rule that smoothing rate is fixed by wavelength, so fine detail vanishes first"
connections:
  - '181'
  - '184'
  - '180'
sources:
  - fourier1822
  - grattan1972
  - einstein1905b
status: editorial-review
accessibility:
  spoken: The rate at which temperature changes at a point equals the thermal diffusivity multiplied by the Laplacian of the temperature field, which compares the point with its immediate neighbourhood.
  equations:
    - alt: u of x and t equals e to the power minus alpha k squared t, multiplied by cosine of k x, with k equal to pi.
      note: the separated trial solution for a rod with insulated ends
    - alt: The time derivative of u equals minus alpha k squared times the exponential and the cosine, and the second derivative of u with respect to x equals minus k squared times the same exponential and cosine.
      note: the two derivatives that verify the trial solution
  status: auto
editorial:
  imported: false
  word_count: 1207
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
    - checked in wave 4 - the 1807 memoir and the 1822 book verified (Fourier's own 1822 preface records the memoir handed to the Institut de France at the end of 1807; the book, Firmin Didot, Paris, 1822); the copper-rod arithmetic recomputed (decay rate 1.086 times ten to the minus 3 per second, time constant 921 seconds, half-life 638 seconds, amplitudes 0.521 and 0.074)
    - the backward-equation claim needs a named parabolic-theory source
    - the decay times assume a constant diffusivity for copper, which holds only over a limited temperature range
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

Heat a spot at the centre of an iron bar and wait. The bright patch dulls,
widens, and in time the whole bar holds one temperature. Nothing has been
arranged to produce that outcome. The motion is driven by differences and
continues until no differences remain.

Fourier’s equation states that process in one line, and it is the simplest
partial differential equation with a direction of time built into it. Every
solution drifts towards uniformity; none drifts away unless energy enters from
outside. Compress a profile into a narrow spike and the equation erases the
spike. Broaden it into a gentle swell and the same equation barely touches it.

That selectivity is why the result reaches beyond heat. It is the equation
that defined the parabolic class, the source of Fourier series, and the model
that gave probability theory its Gaussian densities.

### The expression

The displayed expression is a linear parabolic partial differential equation:
first order in time, second order in space. The left side is the rate at which
temperature at a fixed point changes; the right side is the thermal
diffusivity multiplied by the Laplacian, which in three Cartesian coordinates
is the sum of the three second spatial derivatives.

Two conditions belong to the statement. The diffusivity must be constant, so
the material is homogeneous and its conductivity does not depend on
temperature. And the equation alone does not determine $u$: an initial field
and a boundary condition are needed before the solution is unique. Change the
boundary condition and the same line describes a rod with insulated ends, a
rod held at fixed temperatures, or a rod radiating into air.

The sign of $\alpha$ fixes the arrow. Replacing $t$ by $-t$ gives an equation
whose solutions grow, so this one cannot be run backwards stably.

### The meaning

The Laplacian is a local comparison. At a point, the average temperature of
the surrounding points differs from the temperature at the point itself by an
amount proportional to the Laplacian. The equation therefore says something
concrete: a point warms at a rate proportional to how much colder it is than
its own neighbourhood. Heat does not travel because a distant place is cold.
It travels because the place next door is.

That is repeated averaging, and averaging removes fine detail first. A maximum
cannot appear in the interior, since a point cannot be hotter than all of its
neighbours and still be warming. And a narrow feature is an average over very
little, so it is erased quickly.

### The symbols

$u$ is the temperature, or another diffusing quantity such as a concentration,
at position $x$ and time $t$; the two are independent, and $u$ depends on
both. $\alpha$ is the thermal diffusivity in square metres per second, folding
density, specific heat and conductivity into one number. $\nabla^2$ is the
Laplacian, acting on the spatial variables only.

In the demonstration, $k$ is the wavenumber of a sinusoidal profile, in
radians per metre, and $L$ is the rod length. The product $\alpha k^2$ has
units of inverse seconds, so it is a rate.

### The discovery

Heat conduction drew several French mathematicians at the start of the
nineteenth century, and the equation carries one name because Joseph Fourier
made it a theory rather than a calculation. He presented a memoir on heat
propagation to the Institut de France in 1807 and published the full treatment
as the Théorie analytique de la chaleur in 1822. The book is remembered less
for the equation than for the method it forced him to invent: writing an
arbitrary initial temperature as a sum of sines and cosines.

That claim was resisted. A general function could not, by the standards of the
period, be assumed to have a trigonometric expansion, and the convergence
question took most of the century to settle. The publication details still
need checking against the original memoir.

### The insight

Because the equation is linear and its coefficients depend on neither position
nor time, a sinusoidal profile is an eigenfunction. Feed in a cosine and a
cosine comes out, same wavelength, same crests; only the amplitude has
changed.

The rate is $\alpha k^2$, so wavelength controls the timescale quadratically.
Halve the wavelength and the feature decays four times faster. An arbitrary
initial profile is a superposition of such cosines, each decaying
independently. Smoothing is not one process but a race between modes, and the
short modes lose.

### The demonstration

A rod one metre long, insulated along its sides and at both ends, carries the
initial temperature $u(x,0)=\cos(\pi x)$. Insulation at an end means the
spatial derivative vanishes there, and this cosine satisfies that condition at
both $x=0$ and $x=1$.

Try the separated solution

$$
u(x,t)=e^{-\alpha k^{2}t}\cos (kx),\qquad k=\pi .
$$

Differentiating gives

$$
\frac{\partial u}{\partial t}=-\alpha k^{2}e^{-\alpha k^{2}t}\cos (kx),
\qquad
\frac{\partial^{2}u}{\partial x^{2}}=-k^{2}e^{-\alpha k^{2}t}\cos (kx).
$$

The first expression is $\alpha$ times the second, so the trial function
satisfies the equation at every $x$ and $t$, and at $t=0$ it reduces to the
initial cosine. That is a verification rather than a derivation, but it
settles the arithmetic.

Now put in copper, with $\alpha=1.1\times 10^{-4}$ square metres per second.
Since $k^2=\pi^2=9.8696$, the decay rate is $1.086\times 10^{-3}$ per second.
The time constant is 921 seconds and the half-life 638 seconds, a little under
eleven minutes. After ten minutes the amplitude has fallen to
$e^{-0.651}=0.521$ of its starting value.

The second harmonic, $\cos (2\pi x)$, decays at four times that rate,
$4.343\times 10^{-3}$ per second, with a half-life of 160 seconds. After the
same ten minutes its amplitude is $e^{-2.606}=0.074$. Two modes that began
equal now differ by a factor of seven.

### The significance

Fourier series came out of this equation, and with them the apparatus of
representing functions by their frequency content. Signal processing,
crystallography and quantum mechanics inherited the method.

The equation itself became the model parabolic problem. Its Green’s function
on the whole line is the Gaussian kernel, which is also the transition density
of Brownian motion; the same formula appears in the Black–Scholes equation
after a change of variable.

### The connections

**[181](#w181)** sets the time derivative to zero, and what remains is
Laplace’s equation; steady heat flow is the long-time limit of this entry.
**[184](#w184)** replaces the first time derivative with a second and loses
the smoothing altogether, so the same Laplacian carries shapes instead of
erasing them. **[180](#w180)** supplies the Green’s function, and for the heat
operator that object is the Gaussian kernel used above.

### The reflection

The equation does not merely say that heat spreads. It fixes the rate at which
a feature disappears by its width, with a factor of four in decay rate for
every factor of two in wavelength. Irreversibility here is a measured ratio
rather than a remark: the fine structure of a temperature field is a clock
that announces its own wavelength.
