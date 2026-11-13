// Pandoc template: markdown -> typst -> PDF.
// The paths are relative to the generated file in build/typst/, which is why
// the import climbs two directories to reach design/theme.typ.
#import "../../design/theme.typ": book

#book(
  (
    title: "256 Mathematical Wonders",
    subtitle: "Beautiful connections that reveal how mathematics, information and reality fit together",
    short-title: "256 Mathematical Wonders",
    author: "Eric Mourant +AI",
    edition: "First edition",
    year: "2026",
    rights: "All rights reserved.",
    isbn: "",
    publisher: "",
    language: "en",
    description: "A curated journey through 256 mathematical expressions, principles and constructions, tracing what they say, why they were discovered, and how they connect to one another.",
    paper: (width: 156mm, height: 234mm),
    margin: (
      inside: 22mm,
      outside: 18mm,
      top: 20mm,
      bottom: 22mm,
    ),
    font-size: 10pt,
    leading: 0.62em,
  ),
  [
= XII. Differential Equations, Nonlinearity & Chaos
<part-xii>
Differential equations describe how systems change. Their nonlinear forms reveal a startling fact: deterministic rules can generate turbulence, fractals and behaviour that is effectively unpredictable.

== 186. Reaction--diffusion equations
<w186>
#figure($ partial u\/partial t = D nabla^2 u + R\(u\) $, alt: "The rate of change of concentration equals the diffusion coefficient times the Laplacian of concentration plus a reaction term that depends on concentration alone.", supplement: none)

=== The wonder
<the-wonder>
Two chemicals in a shallow dish can settle into stripes. Either one alone would spread until the dish was uniform; together, under the right conditions, they lock into a pattern of stripes or spots, with a spacing that is the same in every part of the dish.

The result is counterintuitive: diffusion is the process that erases pattern, and here it makes it. Nothing outside the dish supplies a template; the wavelength comes from the interaction of the two chemicals and the ratio of their diffusion rates.

Alan Turing asked the question in biological form in 1952: how does a ball of identical cells produce a hand, with digits at the right spacing? His answer was a mechanism of this kind.

=== The expression
<the-expression>
The displayed expression is a scalar balance law of parabolic type: the rate of change of a concentration equals diffusion plus local reaction. It is a template rather than a mechanism. With one species and a scalar diffusion coefficient, the equation cannot produce a pattern, as the demonstration below shows. Turing patterns require at least two species whose diffusion coefficients differ, and the honest form of the model is a system,

#figure($ frac(partial u, partial t) = D_u nabla^2 u + F\(u\,v\)\,#h(2em) frac(partial v, partial t) = D_v nabla^2 v + G\(u\,v\). $, alt: "The rate of change of u equals D sub u times its second spatial derivative plus u minus three v, and the rate of change of v equals D sub v times its second spatial derivative plus u minus two v.", supplement: none)

Conditions matter here. The reaction terms must be nonlinear, the domain must be large enough to hold several wavelengths, and the boundary conditions decide which patterns fit. On a small domain only the smoothest mode is available.

=== The meaning
<the-meaning>
Two processes set two scales. Reaction happens everywhere at once and has no natural length. Diffusion has one: in a time $tau$ it carries material a distance of order $sqrt(D tau)$. Pattern appears where the two scales are comparable, and the selected wavelength is a compromise between them.

The trick is that diffusion can act as an inhibitor. If the species that suppresses growth spreads faster than the species that promotes it, then a region that starts to grow suppresses its neighbours over a wider radius than it can expand into itself. The result is a set of isolated peaks at a fixed spacing, not a single expanding patch.

=== The symbols
<the-symbols>
$u$ is a concentration, $t$ is time, and $D$ is a diffusion coefficient in square lengths per unit time. $nabla^2$ is the Laplacian. $R\(u\)$ is the reaction term, a function of concentration only, with no spatial derivatives in it.

In the model used below, $u$ and $v$ are the two species, $r = D_v\/D_u$ is the ratio of their diffusion coefficients, $k$ is the wavenumber of a perturbation and $lambda$ its growth rate. A positive $lambda$ means that perturbation grows; a negative one means it decays.

=== The discovery
<the-discovery>
Turing's paper on the chemical basis of morphogenesis appeared in 1952, and it introduced the word morphogen for a substance whose concentration carries positional information. The mathematics was complete and the chemistry was not: no chemical system showing the effect was known in his lifetime.

The scalar case has an older lineage. In 1937 Fisher, and independently Kolmogorov, Petrovsky and Piskunov, analysed reaction--diffusion equations for a single species and found travelling fronts advancing at a definite speed, which is the mathematics of an advantageous gene spreading through a population. The two-species pattern-forming case had to wait for an experiment. A sustained standing pattern in the chlorite--iodide--malonic acid reaction was reported in 1990, nearly four decades after the prediction.

=== The insight
<the-insight>
Linearise about a uniform steady state and look for a perturbation proportional to $e^(i k x + lambda t)$. The reaction alone gives a matrix whose eigenvalues decide stability; if both have negative real part, the uniform state is stable and stays stable for good. Diffusion adds $- D k^2$ to each diagonal entry, which normally pushes eigenvalues further left.

The exception is a system in which the two diagonal entries are pushed by very different amounts. If the inhibitor diffuses much faster than the activator, the determinant of the shifted matrix can change sign while the trace stays negative. A negative determinant with a negative trace means one real positive eigenvalue: a stationary instability, growing in place, at a selected band of wavelengths. That is the mechanism, and it needs no external template.

=== The demonstration
<the-demonstration>
A linear model makes the mechanism visible. Let $u_t = u_(x x) + u - 3 v$ and $v_t = r v_(x x) + u - 2 v$, with $D_u = 1$ so that lengths are measured in units of the activator diffusion length. Without diffusion the matrix is $mat(delim: "(", 1, - 3; 1, - 2)$, with trace $- 1$ and determinant $1$. Its eigenvalues are $- 0.5 plus.minus 0.866 i$: the uniform state is a stable spiral, oscillating as it settles.

With diffusion and wavenumber $k$,

#figure($ J_k = mat(delim: "(", 1 - k^2, - 3; 1, - 2 - r k^2)\,#h(2em) det J_k = r k^4 +\(2 - r\)k^2 + 1 . $, alt: "The linearised matrix at wavenumber k has entries one minus k squared and minus three in its first row, and one and minus two minus r k squared in its second; its determinant is r k to the fourth plus two minus r times k squared plus one.", supplement: none)

The trace is $- 1 -\(1 + r\)k^2$, negative for every $k$, so any instability must come from the determinant. Writing $A = k^2$, the determinant is $r A^2 +\(2 - r\)A + 1$. It is negative for some positive $A$ only when $r > 4 + 2 sqrt(3) approx 7.46$.

At $r = 10$ the determinant is negative for $A$ between $0.155$ and $0.645$, which is $k$ between $0.394$ and $0.803$. At $k = 0.632$ the trace is $- 5.4$ and the determinant $- 0.6$, giving a growth rate $lambda =\(- 5.4 + sqrt(29.16 + 2.4)\)\/2 = 0.109$. The selected wavelength is $2 pi\/0.632 = 9.93$ length units. At $k = 1$ the determinant is back to $3$ and the perturbation decays at $- 0.255$. The instability occupies a window, not the whole spectrum.

The control case settles the argument. For one species the growth rate is $R'\(u_0\)- D k^2$, which is negative at every $k$ whenever $R'\(u_0\)< 0$\; with $R' = - 1$, $D = 1$ and $k = 0.6$ it is $- 1.36$. Diffusion alone cannot destabilise a stable state. Two species, diffusing at different rates, can.

=== The significance
<the-significance>
The mechanism gives biology a way to produce spacing without a template. Models of this kind have been fitted to the spacing of digits in the developing mouse limb, to the stripes of zebrafish and to the markings of coats, always as explanations of a measured wavelength rather than as proof of the chemistry.

Outside biology the same instability appears wherever a stable state is coupled to transport. Dryland vegetation arranges itself into bands and spots on slopes, and the linear-stability argument used here is the same one that predicts the onset of convection in a fluid heated from below.

=== The connections
<the-connections>
#strong[183] is this equation with the reaction term removed: pure diffusion, which smooths every perturbation. #strong[185] supplies the fluid case, where the same linear-stability method predicts the roll patterns of Rayleigh--Bénard convection. #strong[179] explains why the perturbations are cosines: they are the eigenfunctions of the spatial operator with the given boundary conditions, and $lambda$ is a function of the eigenvalue.

=== The reflection
<the-reflection>
The prediction is testable in a way that most pattern explanations are not. The wavelength is set by the ratio of diffusion coefficients and by the reaction rates, so changing that ratio changes the spacing in a calculable way. A pattern that survives the measurement of its own wavelength has earned more than a description; it has a mechanism with a number attached.

],
)
