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
= I. Numbers & Foundations
<part-i>
Mathematics begins with counting, but very quickly it asks questions that counting alone cannot answer. These first sixteen wonders show how arithmetic grows into proof, infinity, recursion and inevitability.

== 004. Euclidean algorithm
<w004>
#figure($ gcd\(a\,b\)= gcd\(b\,a med mod med b\) $, alt: "The greatest common divisor of a and b equals the greatest common divisor of b and the remainder left when a is divided by b.", supplement: none)

=== The wonder
<the-wonder>
The greatest common divisor of two integers is a fact about how they factor, and it can be found without factoring either of them. For small numbers the saving is invisible. For two integers of six hundred digits it is the difference between an answer and none, because the factorisation that the definition points to is out of reach while the divisor arrives at once. The procedure that produces it is among the oldest in mathematics still used unchanged.

=== The expression
<the-expression>
The displayed identity is a recursion, not a closed form. It replaces one gcd problem with another that has the same answer and smaller inputs; on its own it describes a single step, and the algorithm is that step repeated until the remainder is zero. Then one number divides the other, and that divisor is the answer.

It holds for integers $a$ and $b$ with $b > 0$, so that the remainder exists, and it applies to the pair in either order: if $a < b$ the first step merely swaps them. The base case is the convention $gcd\(a\,0\)= a$, which is not a step but the reason the process can stop.

=== The meaning
<the-meaning>
Read geometrically, the algorithm measures two lengths with one ruler. Lay the shorter along the longer as often as it fits; what remains is shorter than the ruler, so the roles swap and the measuring continues. The common unit that survives is the greatest length dividing both, which is close to how the procedure appears in Greek mathematics, where the argument was made about magnitudes rather than integers.

Read algebraically, each step transports the problem without altering it. The pair changes; the set of common divisors does not. Nothing is factored and no search is performed.

=== The symbols
<the-symbols>
$a$ and $b$ are integers, taken non-negative with $b$ positive in the form displayed. $gcd\(a\,b\)$ is the greatest common divisor, the largest positive integer dividing both, with $gcd\(a\,0\)= a$ by convention. The operator $upright("mod")$ returns the remainder, so $a med mod med b$ is the $r$ in $a = q b + r$ with $0 lt.eq r < b$. The quotient $q$ is discarded at every step, which is why the subtraction form and the division form compute the same thing. $g$ denotes the final answer.

=== The discovery
<the-discovery>
Euclid gives the procedure in the Elements, Book VII, for whole numbers, in subtraction form: take the less from the greater until what remains measures the one before it. Book X applies a division form to lengths, where the question is whether two magnitudes have a common measure at all. The remainder version displayed here is a compression of the subtraction, not a different method: subtracting $b$ until the result falls below $b$ is division with remainder.

The name is later than the method. The linear combination $a x + b y = g$ is usually attributed to Bézout, though the coefficients fall out of the algorithm as a by-product. Lamé's theorem, published in 1844, bounds the number of divisions by five times the number of decimal digits of the smaller input; date and attribution still await a check against the sources the entry names.

=== The insight
<the-insight>
The invariance is the whole idea. If $d$ divides $a$ and $b$ it divides $a - q b$, the remainder; if it divides $b$ and the remainder it divides $q b + r$, which is $a$. So the two pairs have exactly the same common divisors, not merely some of them, and the greatest is unchanged. The algorithm is not an approximation or a search but a sequence of problems with the same answer.

Termination is the second half. Each remainder is a non-negative integer smaller than the number it replaced, and a descending sequence of non-negative integers cannot be infinite. That is the well-ordering of the natural numbers, the principle that also licenses induction. So the loop reaches zero, and the last nonzero remainder divides its predecessor.

=== The demonstration
<the-demonstration>
Compute the greatest common divisor of 1071 and 462. Three divisions suffice:

#figure($ 1071 = 2 dot.op 462 + 147\,quad 462 = 3 dot.op 147 + 21\,quad 147 = 7 dot.op 21 + 0 . $, alt: "One thousand and seventy-one equals two times four hundred and sixty-two plus one hundred and forty-seven; four hundred and sixty-two equals three times one hundred and forty-seven plus twenty-one; one hundred and forty-seven equals seven times twenty-one plus zero.", supplement: none)

Check the arithmetic: twice 462 is 924, and 1071 − 924 = 147. Three times 147 is 441, and 462 − 441 = 21. Seven times 21 is 147 exactly. The last nonzero remainder is 21. It divides both, since 1071 = 21·51 and 462 = 21·22, and 51 = 3·17 and 22 = 2·11 share no factor, so no larger number divides both.

Running the divisions backwards gives a certificate:

#figure($ 21 = 462 - 3 dot.op 147 = 462 - 3\(1071 - 2 dot.op 462\)= 7 dot.op 462 - 3 dot.op 1071 . $, alt: "Twenty-one equals four hundred and sixty-two minus three times one hundred and forty-seven, which equals seven times four hundred and sixty-two minus three times one thousand and seventy-one.", supplement: none)

That identity is checked by multiplication alone, and it rules out a larger common divisor without appeal to factorisation: a common divisor of 1071 and 462 must divide $7 dot.op 462 - 3 dot.op 1071$, which is 21.

The steps can be numerous only when the quotients are small. Consecutive Fibonacci numbers make every quotient 1 until the end: 13 = 8 + 5, 8 = 5 + 3, 5 = 3 + 2, 3 = 2 + 1, 2 = 2·1 + 0, five divisions for a pair whose gcd is 1. No smaller pair needs five, which is the shape of Lamé's bound.

=== The significance
<the-significance>
The coefficients matter as much as the divisor. If $gcd\(a\,b\)= 1$, the identity $a x + b y = 1$ read modulo $b$ gives $a x equiv 1$, so $x$ is the inverse of $a$ modulo $b$. That inverse is the private exponent in RSA key generation, and it is what makes division possible in modular arithmetic. Linear Diophantine equations follow the same way: $a x + b y = c$ has integer solutions exactly when $gcd\(a\,b\)$ divides $c$, and the algorithm produces one.

Two consequences are less obvious. The quotients along the way are the partial quotients of the continued fraction of $a\/b$, so one run of divisions yields the best rational approximations to that ratio. And the recursion is not specific to integers: with polynomial division in place of integer division it computes the greatest common divisor of two polynomials, which is how computer algebra cancels common factors exactly.

=== The connections
<the-connections>
#strong[003] describes the division this entry repeats: extracting digits in base $b$ is the same operation with the quotient kept and the divisor fixed. #strong[005] turns the algorithm into a theorem about factorisation, since the lemma that a prime dividing a product divides one factor is a short consequence of the linear combination. #strong[002] supplies the principle behind the stopping argument, because termination here is an instance of well-ordering, the same fact that justifies induction.

=== The reflection
<the-reflection>
The output is not only a number but the identity $a x + b y = g$, which says that the greatest common divisor is the smallest positive value of $a x + b y$. The largest of the common divisors is also the least of the combinations, two descriptions that look unrelated until the algorithm produces both at once.

],
)
