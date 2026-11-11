# Custom HTML applications

**Status:** catalogue and build proposal  
**Prepared:** 11 November 2026  
**Related:** [`README.md`](README.md) · [`04-entry-map.md`](04-entry-map.md) ·
[`03-what-others-built.md`](03-what-others-built.md)

## 1. What an application is for

A figure shows. An application lets the reader **change something and watch the
consequence**. That is the whole justification, and it sets the bar: if the reader
cannot change a number and learn something from the change, a static figure is
better — cheaper, accessible, printable, and impossible to break.

The book’s demonstrations are single cases. An application is the family the case
belongs to.

## 2. Five tiers of effort

| Tier | What it is | Build | Runtime | Example |
|:--|:--|--:|:--|:--|
| T0 | Static SVG figure, generated at build time | hours | none | A plotted curve |
| T1 | One or two sliders, an SVG that redraws | half a day | ~50 lines of JS | Heron’s formula |
| T2 | Several linked controls, state, a canvas or a chart | 1–2 days | ~300 lines | RC filter |
| T3 | A small simulation with its own model | 3–5 days | ~800 lines | Black–Scholes surface |
| T4 | A guided explorable with narrative | 1–2 weeks | a small app | A proof stepper |

The programme should live in T1 and T2. T3 is for the two or three entries where
simulation is the only honest way to explain the idea; T4 is a different project
and should not be started before the book ships.

## 3. Fourteen applications worth building

| # | Entry | Application | What the reader does | Tier |
|--:|:--|:--|:--|:--|
| 1 | 037 Heron’s formula | Triangle with three side sliders | Drags a side to the degenerate case and sees the area fall to zero | T1 |
| 2 | 035 Law of sines | Triangulation from a baseline | Moves two angles; reads the two distances | T1 |
| 3 | 146 Bayes’ theorem | 10,000-person icon array | Changes prevalence, sensitivity, specificity; watches the true-positive block | T1 |
| 4 | 009–010 Geometric series | Annuity timeline | Changes payment, rate, term; sees the present value and the sum | T1 |
| 5 | 066–067, 167 | RC filter and phasor | Turns R and C; the cutoff, the phase and the Bode plot move | T2 |
| 6 | 052, 102 | Beam explorer | Changes load, span and stiffness; reads shear, moment and deflection | T2 |
| 7 | 151 Normal distribution | Distribution with shaded tails | Changes mean and sigma; reads the tail probability | T1 |
| 8 | 154 Markov chains | Two-state chain | Drags the transition probabilities; watches convergence | T2 |
| 9 | 167, 169 Fourier | Harmonic synthesiser | Adds harmonics; sees the square wave and the Gibbs overshoot | T2 |
| 10 | 187 Logistic map | Bifurcation explorer | Slides r; watches the orbit settle, split and chaos | T1–T2 |
| 11 | 253 Nash equilibrium | 2 × 2 payoff matrix | Changes payoffs; sees best responses and equilibria | T1 |
| 12 | 254 Black–Scholes | Option price slice | Changes volatility, rate, maturity; sees the curve | T3 |
| 13 | 042 Spherical law of cosines | Great-circle calculator | Picks two points; reads the distance | T2 |
| 14 | 166 Sampling theorem | Aliasing demonstration | Lowers the sample rate; watches the alias appear | T2 |

Worked numbers, so each app can be checked against the book:

| App | Inputs | Output |
|:--|:--|:--|
| Heron | 3, 4, 5 | area 6 |
| Triangulation | baseline 100 m, angles 60° and 50° | sides 92.16 m and 81.52 m |
| Bayes | prevalence 1%, sensitivity 90%, specificity 95% | positive predictive value 15.4% |
| Annuity | 1,000 a year, 5%, 20 years | present value 12,462.21; perpetuity 20,000 |
| RC filter | 1 kΩ, 100 nF | cutoff 1,591.5 Hz; impedance 1 kΩ at cutoff; −6.02 dB at half power |
| Beam | 20 kN/m, 6 m, EI = 2 × 10⁷ N·m² | M = 90 kN·m; deflection 16.9 mm |
| Logistic map | r = 4 | full period; sensitivity to the seed |

## 4. Where an application lives

Two placements, and the difference matters:

| Placement | Pro | Con |
|:--|:--|:--|
| Inline on the entry page | No second click; the reader meets it in context | Competes with the prose; hard on a small screen; heavier page |
| Its own page, linked from the entry | Full width, room to explain, cacheable, testable on its own | One click away; the page must earn the click |

Recommendation: **its own page** at `/mw/apps/<slug>/`, with a small inline
preview (a static SVG) and a label on the entry page. The entry page stays a page;
the application is a place.

## 5. Technical rules

1. **Vanilla JavaScript and inline SVG.** No framework, no build step, no package
   manager for the site.
2. **Progressive enhancement.** The page renders a static figure and a paragraph
   without JavaScript; the controls appear only when the script loads.
3. **Numbers, not only sliders.** Every slider has a number input beside it, and
   every output is text in the DOM, not only a shape.
4. **`aria-live="polite"` on the output.** A screen-reader user hears the value
   change.
5. **Keyboard operable.** Arrow keys on a slider, tab order that makes sense, a
   visible focus ring.
6. **No colour-only encoding.** Shape, label and position carry the meaning too.
7. **`prefers-reduced-motion`.** No autoplay, no looping animation.
8. **No network at runtime.** No CDN, no fonts, no analytics inside the app.
9. **A static fallback figure** for print, EPUB and no-script.
10. **State in the URL** as a fragment (`#r=3.8`), so a reader can share a view and
    the app can be tested with a fixed input.

## 6. Data and generation

Each application is a small, self-contained folder:

```
tools/wonders/apps/
  heron/         app.html, app.js, app.css, notes.md
  bayes/         …
  rc-filter/     …
```

| Piece | Source |
|:--|:--|
| Which entry it belongs to | The entry’s `explore.app` key |
| Title and caption | The entry’s `explore` block |
| Default parameters | `config.json` beside the app, so tests can pin them |
| Static fallback | Generated at build time from the same parameters |

The build copies each app into `build/html/apps/<slug>/` and writes a tiny index
page per entry. The app’s HTML is authored, not generated; its data and captions
come from the entry, so a change to the entry’s numbers changes the caption.

## 7. Testing

| Test | What it proves |
|:--|:--|
| Unit test of the calculation | The formula in JS agrees with a Python reference for a table of inputs |
| Golden screenshot | The default view is unchanged after a refactor |
| Keyboard-only walkthrough | Every control reachable and usable |
| Screen-reader pass | Outputs announced; labels present |
| No-script render | The fallback figure and text appear |
| Performance budget | Under 100 KB of JS, under 50 ms to first interaction |
| Share-link test | A URL with a fragment restores the same view |

The first row matters most. A beautiful app that computes the wrong number is
worse than a paragraph.

## 8. What not to build

- **A calculator Wolfram already is.** If the reader’s action is "type a number
  and get the answer", link the query instead.
- **Anything with a login, a tracker or a third-party embed in v1.**
- **Anything that cannot degrade to a static figure.**
- **A generic graphing tool.** It is a product, not a companion.
- **An app whose only content is animation.** That is a video, and a video is
  cheaper and more accessible.
- **An app for every entry.** Fourteen well-chosen ones beat 256 thin ones.

## 9. Pilot

Three applications, chosen to test the three risks:

| App | Risk it tests |
|:--|:--|
| 146 Bayes icon array | Explaining a counter-intuitive result without a lecturer |
| 037 Heron triangle | A geometric app that must fail honestly at the degenerate case |
| 066 RC filter | A two-variable app whose output is a curve, not a number |

Acceptance: each app passes the seven tests in §7, fits on a 360 px screen, and
can be operated with the keyboard alone. Effort: about four days for the three,
including the test harness.

## 10. Decisions

1. Own page or inline? (Recommendation: own page, with a static preview inline.)
2. Which fourteen become the first wave, and which three are the pilot?
3. Who writes the JavaScript — the same person as the entries, or a separate
   builder with an editorial brief?
4. Is a shareable URL fragment enough, or does the app need a permanent "saved
   view" link?
5. What happens to an app when the entry is revised — regenerate the fallback,
   re-run the calculation tests, and bump a version string?
