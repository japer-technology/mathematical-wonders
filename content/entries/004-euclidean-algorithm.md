---
id: '004'
slug: euclidean-algorithm
title: Euclidean algorithm
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
  - numbers
  - proof
  - infinity
expression:
  kind: math
  latex: '\gcd (a,b) = \gcd (b, a \bmod b)'
  source: gcd(a,b) = gcd(b, a mod b)
  confidence: high
  notes: []
symbols:
  - symbol: a, b
    meaning: the two integers whose greatest common divisor is sought
    status: unverified
  - symbol: gcd
    meaning: the greatest common divisor, the largest positive integer dividing both arguments
    status: unverified
  - symbol: mod
    meaning: the remainder left after dividing the first argument by the second
    status: unverified
  - symbol: r
    meaning: a generic remainder, equal to a minus q times b
    status: unverified
  - symbol: q
    meaning: the quotient of one division step, which the algorithm discards
    status: unverified
  - symbol: g
    meaning: the final value returned by the algorithm, equal to the last nonzero remainder
    status: unverified
  - symbol: d
    meaning: a common divisor used in the invariance argument
    status: unverified
connection: "remainders of division ↔ the common measure of two numbers"
payoff: "The invariance that makes remainders preserve the common divisors, yielding gcds too large to factor and the coefficients behind modular inverses"
connections:
  - '002'
  - '003'
  - '005'
sources: []
status: editorial-review
accessibility:
  spoken: The greatest common divisor of a and b equals the greatest common divisor of b and the remainder left when a is divided by b.
  equations:
    - alt: One thousand and seventy-one equals two times four hundred and sixty-two plus one hundred and forty-seven; four hundred and sixty-two equals three times one hundred and forty-seven plus twenty-one; one hundred and forty-seven equals seven times twenty-one plus zero.
      note: the three divisions of the worked example
    - alt: Twenty-one equals four hundred and sixty-two minus three times one hundred and forty-seven, which equals seven times four hundred and sixty-two minus three times one thousand and seventy-one.
      note: back-substitution producing the linear combination
  status: auto
editorial:
  imported: false
  word_count: 1150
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
    - the linear combination a x plus b y equals g is usually attributed to Bézout; his 1779 Théorie générale des équations algébriques is verified and recorded (bezout1779), but earlier appearances such as Bachet’s of 1624 are unchecked
    - the claim that Book X uses a division form of the procedure needs checking against a specific edition of the Elements
    - a standard number-theory text (Hardy and Wright, recorded as hardywright2008) covers the linear combination, the modular inverse and the continued-fraction consequences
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

The greatest common divisor of two integers is a fact about how they factor,
and it can be found without factoring either of them. For small numbers the
saving is invisible. For two integers of six hundred digits it is the
difference between an answer and none, because the factorisation that the
definition points to is out of reach while the divisor arrives at once. The
procedure that produces it is among the oldest in mathematics still used
unchanged.

### The expression

The displayed identity is a recursion, not a closed form. It replaces one gcd
problem with another that has the same answer and smaller inputs; on its own
it describes a single step, and the algorithm is that step repeated until the
remainder is zero. Then one number divides the other, and that divisor is the
answer.

It holds for integers $a$ and $b$ with $b>0$, so that the remainder exists,
and it applies to the pair in either order: if $a<b$ the first step merely
swaps them. The base case is the convention $\gcd(a,0)=a$, which is not a
step but the reason the process can stop.

### The meaning

Read geometrically, the algorithm measures two lengths with one ruler. Lay the
shorter along the longer as often as it fits; what remains is shorter than the
ruler, so the roles swap and the measuring continues. The common unit that
survives is the greatest length dividing both, which is close to how the
procedure appears in Greek mathematics, where the argument was made about
magnitudes rather than integers.

Read algebraically, each step transports the problem without altering it. The
pair changes; the set of common divisors does not. Nothing is factored and no
search is performed.

### The symbols

$a$ and $b$ are integers, taken non-negative with $b$ positive in the form
displayed. $\gcd(a,b)$ is the greatest common divisor, the largest positive
integer dividing both, with $\gcd(a,0)=a$ by convention. The operator $\text{mod}$
returns the remainder, so $a\bmod b$ is the $r$ in $a=qb+r$ with $0\le r<b$.
The quotient $q$ is discarded at every step, which is why the subtraction form
and the division form compute the same thing. $g$ denotes the final answer.

### The discovery

Euclid gives the procedure in the Elements, Book VII, for whole numbers, in
subtraction form: take the less from the greater until what remains measures
the one before it. Book X applies a division form to lengths, where the
question is whether two magnitudes have a common measure at all. The remainder
version displayed here is a compression of the subtraction, not a different
method: subtracting $b$ until the result falls below $b$ is division with
remainder.

The name is later than the method. The linear combination $ax+by=g$ is usually
attributed to Bézout, though the coefficients fall out of the algorithm as a
by-product. Lamé’s theorem, published in 1844, bounds the number of divisions
by five times the number of decimal digits of the smaller input; date and
attribution were checked against the recorded works on 2026-11-27 and stand.

### The insight

The invariance is the whole idea. If $d$ divides $a$ and $b$ it divides
$a-qb$, the remainder; if it divides $b$ and the remainder it divides $qb+r$,
which is $a$. So the two pairs have exactly the same common divisors, not
merely some of them, and the greatest is unchanged. The algorithm is not an
approximation or a search but a sequence of problems with the same answer.

Termination is the second half. Each remainder is a non-negative integer
smaller than the number it replaced, and a descending sequence of non-negative
integers cannot be infinite. That is the well-ordering of the natural numbers,
the principle that also licenses induction. So the loop reaches zero, and the
last nonzero remainder divides its predecessor.

### The demonstration

Compute the greatest common divisor of 1071 and 462. Three divisions suffice:

$$
1071 = 2\cdot 462 + 147,\quad 462 = 3\cdot 147 + 21,\quad 147 = 7\cdot 21 + 0.
$$

Check the arithmetic: twice 462 is 924, and 1071 − 924 = 147. Three times 147
is 441, and 462 − 441 = 21. Seven times 21 is 147 exactly. The last nonzero
remainder is 21. It divides both, since 1071 = 21·51 and 462 = 21·22, and
51 = 3·17 and 22 = 2·11 share no factor, so no larger number divides both.

Running the divisions backwards gives a certificate:

$$
21 = 462 - 3\cdot 147 = 462 - 3(1071 - 2\cdot 462) = 7\cdot 462 - 3\cdot 1071.
$$

That identity is checked by multiplication alone, and it rules out a larger
common divisor without appeal to factorisation: a common divisor of 1071 and
462 must divide $7\cdot 462 - 3\cdot 1071$, which is 21.

The steps can be numerous only when the quotients are small. Consecutive
Fibonacci numbers make every quotient 1 until the end: 13 = 8 + 5, 8 = 5 + 3,
5 = 3 + 2, 3 = 2 + 1, 2 = 2·1 + 0, five divisions for a pair whose gcd is 1.
No smaller pair needs five, which is the shape of Lamé’s bound.

### The significance

The coefficients matter as much as the divisor. If $\gcd(a,b)=1$, the identity
$ax+by=1$ read modulo $b$ gives $ax\equiv 1$, so $x$ is the inverse of $a$
modulo $b$. That inverse is the private exponent in RSA key generation, and it
is what makes division possible in modular arithmetic. Linear Diophantine
equations follow the same way: $ax+by=c$ has integer solutions exactly when
$\gcd(a,b)$ divides $c$, and the algorithm produces one.

Two consequences are less obvious. The quotients along the way are the partial
quotients of the continued fraction of $a/b$, so one run of divisions yields
the best rational approximations to that ratio. And the recursion is not
specific to integers: with polynomial division in place of integer division it
computes the greatest common divisor of two polynomials, which is how computer
algebra cancels common factors exactly.

### The connections

**[003](#w003)** describes the division this entry repeats: extracting digits
in base $b$ is the same operation with the quotient kept and the divisor
fixed. **[005](#w005)** turns the algorithm into a theorem about
factorisation, since the lemma that a prime dividing a product divides one
factor is a short consequence of the linear combination. **[002](#w002)**
supplies the principle behind the stopping argument, because termination here
is an instance of well-ordering, the same fact that justifies induction.

### The reflection

The output is not only a number but the identity $ax+by=g$, which says that
the greatest common divisor is the smallest positive value of $ax+by$. The
largest of the common divisors is also the least of the combinations, two
descriptions that look unrelated until the algorithm produces both at once.
