---
id: '254'
slug: black-scholes-equation
title: Black–Scholes equation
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
  latex: \partial V/\partial t + \tfrac{1}{2} \sigma ^{2}S^{2}V_{SS}+rSV_{S}-rV=0
  source: ∂V/∂t + ½σ²S²V_{SS}+rSV_S-rV=0
  confidence: medium
  notes:
  - 'left in math mode as variables: rSV, rV'
symbols:
- symbol: V
  meaning: the value of the option, the unknown function of price and time
  status: unverified
- symbol: S
  meaning: the price of the underlying asset
  status: unverified
- symbol: t
  meaning: calendar time, measured so that the option expires at t = T
  status: unverified
- symbol: T
  meaning: the expiry date of the option
  status: unverified
- symbol: σ
  meaning: the volatility of the underlying, the annualised standard deviation of its log returns
  status: unverified
- symbol: r
  meaning: the continuously compounded risk-free interest rate
  status: unverified
- symbol: V_S, V_SS
  meaning: the first and second partial derivatives of V with respect to S, called delta and gamma
  status: unverified
- symbol: K
  meaning: the strike price at which the option may be exercised
  status: unverified
connection: "random price motion ↔ a deterministic price equation"
payoff: "Why an option's price follows from hedging rather than forecasting, expected return dropping out of the equation entirely"
connections:
- '155'
- '183'
- '236'
sources: []
status: editorial-review
accessibility:
  spoken: The rate at which the option value changes with time, plus half the variance times the square of the stock price times the curvature of value in price, plus the risk-free rate times price times the slope, minus the risk-free rate times the value, equals zero.
  equations:
  - alt: The hedged portfolio equals the option value minus delta times the stock price, and its change over an instant equals the time derivative of value plus half sigma squared times price squared times the second price derivative, multiplied by the time step.
    note: the delta-hedged portfolio and its instantaneous change
  - alt: The call value equals the stock price times the normal distribution function of d one, minus the strike discounted at the risk-free rate times the same function of d two, where d one is the log of price over strike plus the rate plus half the variance, all divided by sigma times the root of the time remaining.
    note: the closed-form European call price
  equations:
    - alt: "The hedged portfolio: Pi equals V minus V S times S, and its change is the time derivative of V plus one half sigma squared S squared times the second derivative of V, all times d t."
    - alt: "The Black-Scholes price: V equals S times Phi of d one minus K e to the minus r times T minus t, times Phi of d two, where d one is the log of S over K plus r plus one half sigma squared, times T minus t, all over sigma times the square root of T minus t."
  status: auto
editorial:
  imported: false
  word_count: 1267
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
  - the derivation is given for a European call with no dividends; American exercise, dividend yields and stochastic volatility are not treated
  - Bachelier’s 1900 thesis, Itô’s 1944 stochastic integral, Harrison and Kreps (1979) and Rubinstein (1994) are verified and recorded in research/references.bib (added 2026-11-27); the proposed entries await addition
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

An option is a bet on the future, so its price ought to depend on what the buyer
expects the shares to do. The Black–Scholes equation says it does not. Two
traders who disagree about a stock’s expected return must still agree on the
price of a call on it, provided they agree about its volatility. A continuously
rebalanced position in the shares cancels the risk that separates them, so the
price is fixed by replication rather than prediction.

No term in the equation refers to the expected return. What cannot be hedged
away is the size of the fluctuations, not their direction.

### The expression

It is a linear second-order partial differential equation, parabolic like the
heat equation, solved backwards from the value known at expiry. Each term has a
job. $V_t$ is the change in value as calendar time passes with the price held
fixed, negative for a call. The term $\tfrac12\sigma^2S^2V_{SS}$ prices
convexity: $V_{SS}$ measures how fast the delta changes as the stock moves, and
the $S^2$ appears because volatility scales with price. The term $rSV_S$
finances the hedge’s share position, and $-rV$ discounts the construction at the
risk-free rate.

Conditions: a European claim, geometric Brownian motion with constant
volatility, a constant rate, no dividends, continuous trading without costs.
Linearity matters as well, since if two claims solve it so does any portfolio of
them, which makes replication composable.

### The meaning

Read the equation as an exchange rate. An option’s value changes for two
reasons — time passing and the stock moving. A hedged position has removed the
second, so what remains must earn the risk-free rate; the equation is that
balance. The convexity term is the asset: positive gamma gains from volatility
either way the stock moves. The time derivative is the price paid for it, and at
every instant the two offset at a rate set by $\sigma^2$.

In probabilistic language, the price is the discounted expected payoff under a
measure in which the stock drifts at $r$ rather than at its real expected
return. The change of measure is the hedge in another notation.

### The symbols

$V$ is the option’s value and $S$ the price of the underlying; $t$ is calendar
time and $T$ the expiry, so $\tau=T-t$ is the time remaining. $V_S$ and $V_{SS}$
are the first and second partial derivatives with respect to $S$, and $V_t$ the
partial with respect to time. $r$ is the continuously compounded risk-free rate
and $\sigma$ the volatility, the annualised standard deviation of log returns.
$K$ is the strike, which enters through the terminal condition
$V(S,T)=\max(S-K,0)$.

### The discovery

Louis Bachelier, in a thesis of 1900, modelled prices with what is now called
Brownian motion and priced options by an argument close to the modern one; his
arithmetic motion allows negative prices. Kiyosi Itô supplied the stochastic
calculus, in the 1940s and 1950s, that makes the manipulation rigorous, and Paul
Samuelson brought geometric Brownian motion into finance in the 1960s.

Fischer Black and Myron Scholes published the formula in the Journal of
Political Economy in 1973, and Robert Merton gave a more general derivation the
same year. The Chicago Board Options Exchange opened in April 1973, and traders
adopted it within months. Scholes and Merton received the Nobel memorial prize
in 1997; Black had died in 1995. These dates are standard but unchecked against
the bibliography.

### The insight

Risk can be manufactured away rather than forecast. Hold the option and sell a
quantity of stock equal to its delta; the combined position then has, at that
instant, no exposure to the stock’s direction, because the two terms in the
price change cancel. A position with no risk cannot earn more than the risk-free
rate without creating an arbitrage. Forcing that equality produces the
equation.

The argument prices any replicable claim, and here every claim is one: the market
is complete. The price is the cost of the replicating strategy, and it is
unique. Nothing needs the expected return, which is why the equation is silent
about it.

### The demonstration

In the usual model the stock satisfies $dS=\mu S\,dt+\sigma S\,dW$ for a
Brownian motion $W$. Itô’s formula gives its change over an instant as a drift
part plus a term proportional to $dS$. Hold the option and sell the delta:

$$
\Pi = V - V_S S, \qquad d\Pi = \left(V_t + \tfrac12\sigma^2S^2V_{SS}\right)dt.
$$

The terms in $dW$ have cancelled, which is the point. A riskless position must
earn the risk-free rate, so $d\Pi=r(V-SV_S)\,dt$; equating the two and
collecting terms gives the equation.

The solution for a European call is

$$
V = S\,\Phi(d_1) - K e^{-r(T-t)}\,\Phi(d_2), \qquad
d_1 = \frac{\log(S/K) + (r+\tfrac12\sigma^2)(T-t)}{\sigma\sqrt{T-t}},
$$

with $d_2=d_1-\sigma\sqrt{T-t}$ and $\Phi$ the standard normal distribution
function. Differentiating gives $V_S=\Phi(d_1)$,
$V_{SS}=\varphi(d_1)/(S\sigma\sqrt{T-t})$ and
$V_t=-S\varphi(d_1)\sigma/(2\sqrt{T-t})-rKe^{-r(T-t)}\Phi(d_2)$. Substituting,
the convexity term equals $S\varphi(d_1)\sigma/(2\sqrt{T-t})$ and cancels the
first part of $V_t$ exactly; the financing terms cancel because $rS\Phi(d_1)$ is
subtracted again inside $-rV$. The sum is zero identically.

With $S=K=100$, $r=5\%$, $\sigma=20\%$ and a year to expiry, $d_1=0.35$ and
$d_2=0.15$, so $\Phi(d_1)=0.6368$ and $\Phi(d_2)=0.5596$. The call is worth
$10.45$, with delta $0.6368$, gamma $0.01876$ and time derivative $-6.414$. The
four terms are $-6.414$, $+3.752$, $+3.184$ and $-0.523$, whose sum is $-0.001$:
rounding at the third decimal.

### The significance

Before 1973 options were traded thinly and priced by custom. The equation made
them standard objects, and the Chicago exchange quoted contracts in its terms
from its opening. The replication argument generalised: binomial trees
replace continuous hedging with a discrete one and are what a desk actually
computes, and the same logic values a firm’s equity as a call on its assets.

The assumptions are false, and the market says so. After the 1987 crash,
implied volatility stopped being constant across strikes; the smile is the
market pricing the fat tails and jumps the model excludes. That does not
discredit the equation. It marks the boundary: a theorem about a model, and the
model a controlled approximation.

### The connections

**[155](#w155)**, Brownian motion, supplies the driving noise: the
$\sigma^2S^2$ coefficient is the quadratic variation of that motion accumulated
over the position, and without a diffusion there would be no second derivative
at all. **[183](#w183)**, the heat equation, is the same operator after the
substitutions $x=\log S$ and $\tau=T-t$, so the smoothing and maximum
principles transfer. **[236](#w236)**, the Feynman path integral, is
the other face of the same object: by the Feynman–Kac formula the solution is an
average over price paths weighted by $e^{-r\tau}$, so the price can be found
either by solving the equation or by averaging over histories.

### The reflection

The equation does not forecast the stock; it prices the option as the cost of a
strategy that needs no forecast. That is why it survived the discovery that its
assumptions are false. What it asserts is conditional on a model, and what it
delivers is a hedge.
