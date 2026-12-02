---
id: '065'
slug: the-imaginary-unit
title: The imaginary unit
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
- complex-numbers
- analysis
expression:
  kind: math
  latex: i^{2} = -1
  source: i² = -1
  confidence: high
  notes: []
symbols:
  - symbol: i
    meaning: the imaginary unit, a new symbol whose square is the real number minus one
    status: unverified
  - symbol: −1
    meaning: the real number negative one, the value forced for the square of i
    status: unverified
  - symbol: a, b
    meaning: real numbers giving the horizontal and vertical coordinates of a complex number written a + bi
    status: unverified
  - symbol: ℝ
    meaning: the field of real numbers, the system being enlarged
    status: unverified
  - symbol: ℂ
    meaning: the field of complex numbers, the enlarged system in which the relation holds
    status: unverified
  - symbol: (a, b)
    meaning: the ordered pair of reals that represents a + bi in the construction
    status: unverified
connection: "the square root of minus one ↔ a quarter turn in the plane"
payoff: "The guarantee that the stipulation is consistent, so a symbol with no real square becomes ordinary arithmetic"
connections:
  - '019'
  - '066'
  - '068'
sources: []
status: editorial-review
accessibility:
  spoken: i squared equals minus one, so the square of the imaginary unit is the real number negative one.
  equations:
    - alt: The cube of two plus i equals two plus eleven i, and the cube of two minus i equals two minus eleven i; adding the two cube roots gives four.
      note: describes the Bombelli cubic calculation
  status: auto
editorial:
  imported: false
  word_count: 1142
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
  - the Cardano 1545 and Bombelli 1572 dates rest on bibliography entries that are themselves marked details-unchecked; the Descartes 1637 name and Euler's first use of i in 1777 now rest on Cajori's history of notations, with the primary editions (La Géométrie; De formulis differentialibus angularibus) proposed for the bibliography; the Gauss 1830s biquadratic-residues claim still has no source recorded
  - the claim that no route through real radicals can solve an irreducible cubic needs a citation to its nineteenth-century proof
  - the Hamilton 1837 pair construction is recorded (hamilton1837, added 2026-11-27)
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

Gerolamo Cardano’s formula for the cubic is a machine for producing real
answers, and in one case it refuses to run unless square roots of negative
numbers are allowed to appear on the way. Take $x^3 = 15x + 4$. The root $x = 4$
is as ordinary as a number can be: four cubed is sixty-four, and fifteen times
four plus four is also sixty-four. The formula still routes the calculation
through $\sqrt{-121}$, and the answer emerges only after two imaginary cube roots
shed their imaginary parts. For three centuries this was the standing scandal of
algebra — a trick that worked with nothing behind it. The imaginary unit is the
smallest object that supplies the missing backing.

### The expression

$i^2=-1$ looks like an equation waiting to be solved and is better read as a
stipulation. It does not describe a number found among the reals, because no real
number squares to something negative. It specifies how a new symbol behaves:
square it, and the result is the real number minus one. Everything else about
$i$ follows from that single rule together with the ordinary laws of arithmetic.

The stipulation is consistent, and that is a theorem: the pair
rule in the demonstration builds a system in which it holds. Two objects satisfy
the relation, $i$ and $-i$, and no algebraic statement distinguishes them. This
is why writing $i=\sqrt{-1}$ is loose talk. The radical sign asks for a
single-valued function, and there are two equally good candidates.

### The meaning

Multiplication by $i$ is a quarter turn. Put a real number on the horizontal
axis, multiply by $i$, and it lands on the vertical axis; multiply by $i$ again
and it lands on the negative horizontal axis, which is exactly what
multiplication by $-1$ does. The relation $i^2=-1$ is a statement about turning
twice, not a statement about size. A half turn and a reversal of sign are the
same operation.

That reading converts the plane into arithmetic. Every complex number is
$a+bi$, a point with horizontal coordinate $a$ and vertical coordinate $b$, and
the four operations are the ordinary ones with $i^2$ replaced by $-1$.

### The symbols

$i$ is the imaginary unit, the new symbol; it is not a real number and has no
place on the real line. The $-1$ on the right is the real number
negative one, not a formal mark. In $a+bi$ the letters $a$ and $b$ are real
numbers, called the real and imaginary parts. $\mathbb{R}$ and $\mathbb{C}$ name
the real field and the complex field. The construction writes $i$ as the pair
$(0,1)$ and a real number $a$ as $(a,0)$.

### The discovery

Cardano printed the first published account of square roots of negative
quantities in the *Ars Magna* of 1545, and he treated them as useless. The rules
for calculating with them, and the first serious use of them to extract a real
root from an irreducible cubic, belong to Rafael Bombelli’s *L’Algebra*, printed
in 1572. Descartes gave them the name that stuck, imaginary, in 1637, and meant
it as a dismissal. Euler was using the letter $i$ for the unit by the 1770s, and
Gauss’s work on biquadratic residues in the 1830s settled both the notation and
the plane picture among working mathematicians. Hamilton replaced the mystery
with the pair construction in 1837.

The chronology above is conventional and not yet checked against the recorded works.

### The insight

An equation with no solution is not a contradiction; it is a specification for a
larger system. Ask what the reals must be enlarged by so that $x^2+1$ acquires a
root, and the answer is forced: adjoin one symbol subject to $x^2=-1$, then close
the result under addition and multiplication. Closure is automatic because every
power beyond the first reduces: $x^2=-1$, $x^3=-x$, $x^4=1$.

The second half of the insight is a licence. If a calculation with $i$ ends at a
real number, that conclusion is a theorem about the reals. No false statement
about real numbers can be reached this way, because the complex numbers contain
the reals and the pair construction is a genuine field. The detour is safe,
which is what allows an electrical engineer to compute with $j$ and expect the
meter to agree.

### The demonstration

Write the cubic as $x^3=px+q$ with $p=15$ and $q=4$. Cardano’s formula asks for
the cube roots of $q/2\pm\sqrt{(q/2)^2-(p/3)^3}$. Here $q/2=2$ and $(p/3)^3=125$,
so the radicand is $4-125=-121$ and the two quantities under the cube roots are
$2+11i$ and $2-11i$.

Now compute the cube of $2+i$ directly. Its square is
$(2+i)^2=4+4i+i^2=3+4i$, and multiplying that by $2+i$ gives
$6+3i+8i+4i^2=2+11i$. The same calculation with the sign flipped gives
$(2-i)^3=2-11i$. Cardano’s formula therefore returns

$$
\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=(2+i)+(2-i)=4.
$$

Substitution confirms it: $4^3=64$ and $15\cdot4+4=64$. The imaginary parts had
to be present, and they had to cancel.

The pair rule settles consistency. Represent $a+bi$ by $(a,b)$, so that a real
number $a$ is the pair $(a,0)$ and $i$ is $(0,1)$. Define
$(a,b)(c,d)=(ac-bd,\;ad+bc)$. Then $(0,1)(0,1)=(-1,0)$, so
the pair $(0,1)$ squares to the pair representing $-1$. The field axioms are
inherited from the reals coordinate by coordinate. The symbol has been replaced
by a construction.

### The significance

Three consequences follow. Algebra becomes closed: over $\mathbb{C}$
every polynomial of positive degree has a root, so the search for solutions stops
generating new number systems. The cubic formula loses its blind spot, since the
case with three real roots is now reachable. And the plane acquires an
arithmetic, which is what makes complex methods usable rather than merely legal.

The practical reach came later. Impedance in an alternating-current
circuit is a complex number $R+iX$, and Kirchhoff’s laws then read as linear
equations over $\mathbb{C}$; electrical engineers write $j$ because $i$ is
already the current. In quantum mechanics the state of a system is a complex
vector, and the interference terms that experiments detect are the real parts of
products of complex amplitudes. In number theory the Gaussian integers $a+bi$
with integer coordinates turn questions about sums of two squares into questions
about factorisation.

### The connections

**[019](#w019)**, the fundamental theorem of algebra, is the statement that this
enlargement was enough: no further unit is needed. **[066](#w066)**, Euler’s
formula, is what happens when the quarter turn is allowed to vary continuously,
so that $i$ becomes an exponent. **[068](#w068)** states the same geometry in
coordinates: a complex number of modulus one at angle $\pi/2$ is exactly $i$.

### The reflection

The imaginary unit was admitted as a fiction and turned out to be the price of
algebraic completeness. Nothing about the real line changed. What changed was the
decision to ask for a system in which a certain polynomial has a root, and to
accept the smallest one that answers the request. The word imaginary survives as
a fossil of the objection, not as a description of the object.
