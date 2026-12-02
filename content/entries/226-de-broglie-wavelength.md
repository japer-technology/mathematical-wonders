---
id: '226'
slug: de-broglie-wavelength
title: de Broglie wavelength
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
  - quantum-mechanics
  - particle-physics
expression:
  kind: math
  latex: \lambda =h/p
  source: λ=h/p
  confidence: high
  notes: []
symbols:
  - symbol: λ
    meaning: the wavelength associated with a particle of definite momentum, in metres
    status: unverified
  - symbol: h
    meaning: the Planck constant, exactly 6.62607015 times ten to the minus 34 joule seconds
    status: unverified
  - symbol: p
    meaning: the momentum of the particle, in kilogram metres per second
    status: unverified
  - symbol: k
    meaning: the angular wavenumber, two pi divided by the wavelength
    status: unverified
  - symbol: m
    meaning: the mass of the particle
    status: unverified
  - symbol: K
    meaning: the kinetic energy of the particle
    status: unverified
  - symbol: γ
    meaning: the Lorentz factor, one over the square root of one minus v squared over c squared
    status: unverified
  - symbol: λ̄
    meaning: the reduced wavelength, the wavelength divided by two pi, equal to h bar over p
    status: unverified
connection: "a particle’s momentum ↔ the wavelength of its matter wave"
payoff: "Why a wavelength belongs to a momentum state rather than to a particle, arising from position–momentum conjugacy alone"
connections:
  - '225'
  - '167'
  - '230'
sources: []
status: editorial-review
accessibility:
  spoken: The wavelength of a particle equals the Planck constant divided by the particle’s momentum.
  equations:
    - alt: Two pi times the orbit radius equals n times the wavelength, where n is a whole number.
      note: standing-wave condition used in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1082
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
    - Einstein’s endorsement of the relation needs a primary-source record; recorded as einstein1925 (the second quantum-gas paper, Sitzungsberichte der Preußischen Akademie der Wissenschaften, 1925, pages 3–14)
    - the accident-of-a-broken-vacuum-system story about the Davisson–Germer discovery remains unverified; davisson1927 documents the diffraction but not the laboratory narrative
    - the translation-generator argument of claim c2 rests on the modern formalism and needs a textbook record; recorded as dirac1930 (The Principles of Quantum Mechanics)
    - claims c1, c3 and c5 now carry basis debroglie1924 and c4 carries davisson1927; George Paget Thomson’s 1927 film-diffraction paper is recorded as thomson1927 (added 2026-11-27)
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

Fire electrons at a crystal and they come away in rings, at angles a wave would
produce. The electrons have mass and charge and a momentum set by the accelerating
voltage; nothing in Newtonian mechanics gives them a wavelength. Louis de Broglie
proposed in 1924 that every particle carries one, equal to the Planck constant
divided by its momentum. For a 100-volt electron the number is 0.12 nanometres, the
spacing of atoms in a solid, which is why the effect is easy to see in a crystal
and impossible to see with a cricket ball.

### The expression

$\lambda=h/p$ assigns a wavelength to a particle of definite momentum. It was a
hypothesis in de Broglie’s thesis, not a consequence of Newtonian mechanics; in the
modern formalism it follows from the representation of translations, and the
momentum of a plane wave is $p=\hbar k$ with $k=2\pi/\lambda$. The relation holds
where a momentum can be assigned. A single plane wave has one wavelength; a
localised packet is a sum of many and has none.

Two forms are worth having by heart. For a slow particle, $p=\sqrt{2mK}$ gives
$\lambda=h/\sqrt{2mK}$, so the wavelength falls as the inverse square root of the
kinetic energy. The relativistic form keeps $p=\gamma mv$ and therefore shortens
faster at high energy. The reduced wavelength $\bar{\lambda}=\lambda/2\pi=\hbar/p$
is the natural quantity in interference calculations, because it removes the
factors of $2\pi$ from every phase.

### The meaning

Momentum is the generator of spatial translations. Translating a state by a
distance $a$ multiplies its momentum-space amplitude by $e^{-ipa/\hbar}$, and the
state left unchanged apart from a phase is $e^{ipx/\hbar}$, whose spatial period is
$2\pi\hbar/p=h/p$. The wavelength is therefore not a wobble superposed on a
particle. It is the period of the amplitude that describes it, and it exists only
while the momentum is definite. An electron in a beam has a wavelength; an electron
whose position has just been recorded to a nanometre does not.

### The symbols

$\lambda$ is the wavelength in metres. $h$ is the Planck constant,
$6.62607015\times10^{-34}$ joule seconds, and $p$ is the momentum in kilogram
metres per second. The quotient has units of metres, since a joule second divided
by a kilogram metre per second is a metre. $k$ is the angular wavenumber, $m$ the
mass, $K$ the kinetic energy and $\gamma$ the Lorentz factor. The reduced
wavelength $\bar{\lambda}=\hbar/p$ is the same relation with the factor of $2\pi$
absorbed. The letter $\lambda$ also denotes the wavelength of light; the context, a
particle carrying momentum, is what distinguishes the two uses.

### The discovery

De Broglie’s doctoral thesis of 1924 proposed the relation by analogy: if light
waves carry momentum like particles, particles should carry waves with the same
relation between momentum and wavelength. Einstein endorsed the idea, and it
reached Schrödinger, who made it the starting point of his wave equation.

In 1927 Clinton Davisson and Lester Germer, working at Bell Laboratories, scattered
electrons from nickel and found maxima at angles that matched a wavelength near a
tenth of a nanometre. George Paget Thomson obtained diffraction from thin films in
the same year. De Broglie received the Nobel Prize in 1929, Davisson and Thomson in
1937. The experiment is often described as an accident of a broken vacuum system,
and that story needs checking against the laboratory record.

### The insight

The relation is forced once position and momentum are Fourier conjugates. In one
dimension a sharp momentum means a pure phase $e^{ipx/\hbar}$; the period of that
phase is fixed by $p$, and no other length is available. Equivalently, translation
by $a$ acts as $e^{-iap/\hbar}$, so momentum measures the phase gained per unit
displacement and the wavelength is the distance over which the phase returns to its
starting value. Nothing in the argument mentions light, which is why the relation
survives relativity and applies to neutrons, atoms and molecules alike.

### The demonstration

Bohr’s quantisation condition looked arbitrary in 1913: the angular momentum of the
electron in hydrogen is a whole-number multiple of $\hbar$. The de Broglie relation
turns it into a statement about a standing wave. A wave on a circle closes on
itself only if its wavelength divides the circumference a whole number of times,

$$
2\pi r=n\lambda .
$$

Substituting $\lambda=h/(mv)$ gives $2\pi r=nh/(mv)$, hence $mvr=n\hbar$. For the
ground state of hydrogen the radius is $5.292\times10^{-11}$ metres, so the
circumference is $3.325\times10^{-10}$ metres and the required wavelength is 0.332
nanometres. The speed that follows is $v=h/(m\lambda)=2.188\times10^{6}$ metres per
second, and $mvr=1.0546\times10^{-34}$ joule seconds, which is $\hbar$ to five
figures. The condition is not an extra assumption; it is what a wave on a circle
must do.

The numbers for electrons are convenient. An electron accelerated through 100 volts
has $p=\sqrt{2meV}=5.403\times10^{-24}$ kilogram metres per second, so
$\lambda=6.626\times10^{-34}/5.403\times10^{-24}=1.226\times10^{-10}$ metres, or
0.123 nanometres. At one kilovolt the momentum rises by $\sqrt{10}$ and the
wavelength falls to 0.039 nanometres. For a cricket ball of 0.145 kilograms moving
at 40 metres per second, $p=5.8$ kilogram metres per second and
$\lambda=1.14\times10^{-34}$ metres, about $10^{-19}$ of a proton radius. No grating
can resolve a wavelength that short.

### The significance

Electron microscopy is the direct application. A ten-kilovolt electron has a
wavelength near 0.012 nanometres, far below the spacing of atoms, so the resolution
of an electron microscope is set by lenses and aberrations rather than by the wave
itself. Neutrons at room temperature have wavelengths of about 0.1 nanometres,
which is why neutron diffraction resolves crystal and magnetic structures that
X-rays pass through. Atom interferometers apply the same relation to whole atoms to
measure gravity and rotation. The relation also gave Schrödinger the wavelength to
put into an equation, and every calculation in quantum chemistry descends from that
step.

### The connections

**[225](#w225)** gives the photon case: from $E=h\nu$ and $p=E/c$ follows
$p=h/\lambda$, so the photon already satisfies the de Broglie formula, and de
Broglie’s step was to extend it to particles with mass. **[167](#w167)** supplies
the Fourier transform, which is why a sharp position requires a spread of
wavenumbers and hence of momenta. **[230](#w230)** states the resulting inequality,
$\Delta x\,\Delta p\ge\hbar/2$, which bounds the product of the two spreads rather
than forbidding either one.

### The reflection

The wavelength is not a property a particle carries the way it carries charge. It
is a property of a momentum state, and a state with a sharp position has no
wavelength at all. The relation is exact where a single momentum can be assigned,
and it says nothing where none can.
