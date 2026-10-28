"""Notation conversion: ASCII/Unicode mathematical shorthand -> LaTeX.

The imported manuscript stores every formula as a backtick code span, for
example ``e^{iπ}+1=0``.  No typesetting engine can render that as mathematics,
so each form is classified and converted here.

Classifications
---------------
``math``
    A formula: ``E = mc²`` -> ``E = mc^{2}``.
``mixed``
    A formula carrying short verbal fragments, which become ``\\text{...}``:
    ``P(0), P(n) ⇒ P(n+1) for all n``.
``statement``
    A verbal proposition that uses symbols, e.g. *every planar map is
    4-colourable*.  These are typeset as propositions from their verbatim text;
    inventing an equation for them would misrepresent the author's sentence.

Guarantees
----------
* The verbatim source string is always returned alongside the conversion.
* Every conversion carries a confidence grade and a list of reasons.
* Nothing is silently repaired: residual risk is reported, never hidden.
* Nothing outside the symbol tables is invented.
"""

from __future__ import annotations

import re
import unicodedata

# --------------------------------------------------------------------------
# Greek and typographic symbols
# --------------------------------------------------------------------------

GREEK = {
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta",
    "ε": r"\varepsilon", "ϵ": r"\epsilon", "ζ": r"\zeta", "η": r"\eta",
    "θ": r"\theta", "ϑ": r"\vartheta", "ι": r"\iota", "κ": r"\kappa",
    "λ": r"\lambda", "μ": r"\mu", "ν": r"\nu", "ξ": r"\xi", "π": r"\pi",
    "ρ": r"\rho", "σ": r"\sigma", "ς": r"\varsigma", "τ": r"\tau",
    "υ": r"\upsilon", "φ": r"\varphi", "ϕ": r"\phi", "χ": r"\chi",
    "ψ": r"\psi", "ω": r"\omega",
    "Γ": r"\Gamma", "Δ": r"\Delta", "Θ": r"\Theta", "Λ": r"\Lambda",
    "Ξ": r"\Xi", "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega",
}

# Capital sigma and pi are operators far more often than they are variables.
BIG_OPERATORS = {"Σ": r"\sum", "∏": r"\prod", "∐": r"\coprod"}

RELATIONS = {
    "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "≈": r"\approx",
    "≡": r"\equiv", "≅": r"\cong", "∼": r"\sim", "∝": r"\propto",
    "∈": r"\in", "∉": r"\notin", "⊂": r"\subset", "⊆": r"\subseteq",
    "⊃": r"\supset", "⊇": r"\supseteq", "∪": r"\cup", "∩": r"\cap",
    "∅": r"\emptyset", "∀": r"\forall", "∃": r"\exists", "⊥": r"\perp",
    "∥": r"\parallel", "∴": r"\therefore", "⇒": r"\Rightarrow",
    "⟹": r"\Longrightarrow", "⇔": r"\iff", "⟺": r"\Longleftrightarrow",
    "→": r"\to", "←": r"\leftarrow", "↔": r"\leftrightarrow",
    "↦": r"\mapsto", "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg",
    "⊕": r"\oplus", "⊗": r"\otimes", "ℓ": r"\ell", "ℏ": r"\hbar", "ħ": r"\hbar", "µ": r"\mu",
    "′": r"'", "″": r"''", "·": r"\cdot", "⋅": r"\cdot", "×": r"\times",
    "÷": r"\div", "±": r"\pm", "∓": r"\mp", "…": r"\dots", "⋯": r"\cdots",
    "°": r"^{\circ}", "†": r"\dagger", "⟨": r"\langle", "⟩": r"\rangle",
    "⌈": r"\lceil", "⌉": r"\rceil", "⌊": r"\lfloor", "⌋": r"\rfloor",
    "½": r"\tfrac{1}{2}", "¼": r"\tfrac{1}{4}", "¾": r"\tfrac{3}{4}",
    "⅓": r"\tfrac{1}{3}", "ℒ": r"\mathcal{L}", "ℬ": r"\mathcal{B}",
    "∫": r"\int", "∬": r"\iint", "∮": r"\oint", "∂": r"\partial",
    "∇": r"\nabla", "∞": r"\infty", "‖": r"\|",
    "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "ℤ": r"\mathbb{Z}",
    "ℂ": r"\mathbb{C}", "ℕ": r"\mathbb{N}", "ℍ": r"\mathbb{H}",
    "ℵ": r"\aleph", "℘": r"\wp",
}

# Precomposed accented letters: velocity, angular momentum, operators.
ACCENTED = {
    "ẋ": r"\dot{x}", "ẏ": r"\dot{y}", "ż": r"\dot{z}", "ẇ": r"\dot{w}",
    "ṗ": r"\dot{p}", "ṙ": r"\dot{r}", "ṁ": r"\dot{m}",
    "Ĥ": r"\hat{H}", "p̂": r"\hat{p}", "x̂": r"\hat{x}", "q̂": r"\hat{q}",
    "ā": r"\bar{a}", "n̄": r"\bar{n}", "x̄": r"\bar{x}", "ȳ": r"\bar{y}",
    "z̄": r"\bar{z}", "ψ̄": r"\bar{\psi}", "β̄": r"\bar{\beta}",
    "λ̄": r"\bar{\lambda}",
}

SUPERSCRIPT_DIGITS = {
    "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5",
    "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "-",
    "⁼": "=", "⁽": "(", "⁾": ")", "ⁿ": "n", "ⁱ": "i", "ᵏ": "k",
    "ᵀ": r"\top", "ᵃ": "a", "ᵇ": "b", "ᵈ": "d", "ᵉ": "e", "ˣ": "x",
}

SUBSCRIPT_DIGITS = {
    "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5",
    "₆": "6", "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "-",
    "₌": "=", "₍": "(", "₎": ")", "ₙ": "n", "ᵢ": "i", "ⱼ": "j",
    "ₖ": "k", "ₐ": "a", "ₑ": "e", "ₒ": "o", "ₚ": "p", "ₛ": "s",
    "ₜ": "t", "ₓ": "x", "ᵧ": "y", "ᵤ": "u", "ᵥ": "v", "ᵣ": "r",
    "ₘ": "m", "ₕ": "h", "ₗ": "l", "ₔ": "e",
}

# Named functions: kept in math mode and set as operators.
FUNCTION_MAP = {
    "sin": r"\sin", "cos": r"\cos", "tan": r"\tan", "cot": r"\cot",
    "sec": r"\sec", "csc": r"\csc", "arcsin": r"\arcsin",
    "arccos": r"\arccos", "arctan": r"\arctan", "sinh": r"\sinh",
    "cosh": r"\cosh", "tanh": r"\tanh", "log": r"\log", "ln": r"\ln",
    "exp": r"\exp", "lim": r"\lim", "max": r"\max", "min": r"\min",
    "sup": r"\sup", "inf": r"\inf", "det": r"\det", "gcd": r"\gcd",
    "lcm": r"\operatorname{lcm}", "rank": r"\operatorname{rank}",
    "nullity": r"\operatorname{nullity}", "dim": r"\dim",
    "ker": r"\ker", "arg": r"\arg", "deg": r"\deg",
    "tr": r"\operatorname{tr}", "adj": r"\operatorname{adj}",
    "diag": r"\operatorname{diag}", "sgn": r"\operatorname{sgn}",
    "erf": r"\operatorname{erf}", "Var": r"\operatorname{Var}",
    "Cov": r"\operatorname{Cov}", "Res": r"\operatorname{Res}",
    "Orb": r"\operatorname{Orb}", "Stab": r"\operatorname{Stab}",
    "Fix": r"\operatorname{Fix}", "Re": r"\operatorname{Re}",
    "Im": r"\operatorname{Im}", "mod": r"\bmod", "iff": r"\iff",
}

# English words that may legitimately appear inside a formula.  Only these are
# wrapped in \text{...}; anything else stays as italic mathematics, because in a
# formula a run of letters such as "Dy" or "GM" is a product, not a word.
PROSE_WORDS = {
    "for", "all", "every", "each", "any", "some", "and", "or", "not",
    "is", "are", "was", "be", "if", "then", "else", "such", "that",
    "there", "under", "over", "suitable", "conditions", "condition",
    "constant", "constants", "with", "without", "of", "to", "from", "by",
    "on", "in", "at", "into", "onto", "where", "when", "which", "has",
    "have", "desired", "property", "random", "object", "infinitely", "many",
    "primes", "prime", "divides", "divisible", "integrable", "countable",
    "additivity", "boundary", "terms", "negative", "energy", "solutions",
    "solution", "amplitude", "paths", "path", "past", "effectively",
    "calculable", "computable", "remainder", "continuous", "near", "almost",
    "occurs", "often", "local", "larger", "unique", "function", "general",
    "formula", "degree", "no", "two", "identical", "share", "same",
    "complete", "quantum", "state", "integer", "half", "spin", "fractional",
    "positive", "player", "improve", "unilateral", "deviation",
    "information", "volume", "may", "scale", "area", "gravity", "conformal",
    "field", "theory", "its", "closed", "surfaces", "sphere", "handles",
    "analogous", "orientable", "principal", "directions", "covariance",
    "vectors", "independent", "basis", "orthonormal", "elements", "group",
    "groups", "decompose", "cyclic", "pieces", "roots", "symmetry",
    "radicals", "matrices", "determined", "maps", "other", "objects",
    "intrinsic", "simple", "inside", "outside", "antipodal", "pair",
    "shares", "value", "nowhere", "zero", "tangent", "vector", "even",
    "dimensional", "spheres", "injective", "map", "open", "knot",
    "algebraic", "polynomial", "data", "structures", "structured",
    "unavoidable", "ordered", "substructure", "large", "enough", "colour",
    "colourable", "planar", "parallel", "line", "passes", "through",
    "point", "off", "exactly", "one", "straightedge", "compass",
    "operations", "square", "product", "directed", "side", "ratios",
    "collinear", "bounded", "entire", "potentially", "essential",
    "singularity", "complex", "coprime", "moduli", "their", "nontrivial",
    "zeros", "row", "echelon", "closure", "associativity", "identity",
    "inverses", "permutation", "power", "divisors", "constrained",
    "subgroups", "finite", "abelian", "gaussian", "curvature", "conserved",
    "quantity", "invariant", "tori", "survive", "small", "perturbations",
    "total", "isolated", "system", "uniform", "acceleration", "clocks",
    "deeper", "run", "slower", "relative", "distant", "ripples",
    "spacetime", "propagate", "bosons", "fermions", "antiparticles",
    "spontaneous", "breaking", "higgs", "masses", "per", "erased", "bit", "orbits",
    "box", "boxes", "contains", "least", "counts", "cycle", "functions",
    "generating", "pattern", "adjoint", "eigenbasis", "operator",
    "orthogonal", "self", "dominant", "eigenvalue", "eigenvector",
    "matrix", "curve", "connected", "manifold", "simply", "control",
    "head", "read", "tape", "write", "turing", "etc",
}

MATH_OP = set("=+<>^_/|−≈≠≤≥⇒⟹⇔↔→∫Σ∏∂∇×·⊂∈∀∃∮√")


# --------------------------------------------------------------------------
# Low-level passes
# --------------------------------------------------------------------------


def _normalise(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u00a0", " ").replace("\u2212", "-")
    return re.sub(r"\s+", " ", text).strip()


def _slurp_parens(text: str, i: int) -> tuple[str, int]:
    """Read a parenthesised group, starting at text[i] == '('."""
    depth, j = 0, i
    while j < len(text):
        if text[j] == "(":
            depth += 1
        elif text[j] == ")":
            depth -= 1
            if depth == 0:
                return text[i + 1 : j], j + 1
        j += 1
    return text[i + 1 :], len(text)


def _convert_sqrt(text: str) -> str:
    out, i = [], 0
    while i < len(text):
        if text[i] != "√":
            out.append(text[i])
            i += 1
            continue
        i += 1
        if i < len(text) and text[i] == "(":
            inner, i = _slurp_parens(text, i)
            out.append(r"\sqrt{ " + inner + " }")
        elif i < len(text) and text[i] == "[":
            close = text.find("]", i)
            if close == -1:
                inner, i = text[i + 1 :], len(text)
            else:
                inner, i = text[i + 1 : close], close + 1
            out.append(r"\sqrt{ " + inner + " }")
        else:
            m = re.match(r"\d+(?:\.\d+)?|[A-Za-z]", text[i:])
            token = m.group(0) if m else text[i]
            out.append(r"\sqrt{ " + token + " }")
            i += len(token)
    return "".join(out)


def _convert_super_subscripts(text: str) -> str:
    def sup_run(m: re.Match) -> str:
        return "^{ " + "".join(SUPERSCRIPT_DIGITS[c] for c in m.group(0)) + " }"

    def sub_run(m: re.Match) -> str:
        return "_{ " + "".join(SUBSCRIPT_DIGITS[c] for c in m.group(0)) + " }"

    text = re.sub("[" + "".join(SUPERSCRIPT_DIGITS) + "]+", sup_run, text)
    text = re.sub("[" + "".join(SUBSCRIPT_DIGITS) + "]+", sub_run, text)
    return text


def _resolve_accents(text: str) -> str:
    """Apply accents before symbol mapping so the base glyph can still map."""
    for src, dst in ACCENTED.items():
        text = text.replace(src, dst)

    def combining(m: re.Match) -> str:
        base, mark = m.group(1), m.group(2)
        cmd = {"\u0304": "bar", "\u0307": "dot", "\u0302": "hat"}.get(mark)
        return "\\" + cmd + "{" + base + "}" if cmd else base

    return re.sub("(\\S)([\u0304\u0307\u0302])", combining, text)


def _map_symbols(text: str) -> str:
    text = _convert_sqrt(text)
    # Every command is emitted with a trailing space: TeX ignores it, while a
    # missing separator would corrupt "UΣV" into "\sumV".
    for table in (BIG_OPERATORS, GREEK, RELATIONS):
        for src, dst in table.items():
            text = text.replace(src, dst + " ")
    # Tilde is a non-breaking space in TeX but means "of the order of" here.
    text = re.sub(r"\s~\s", r" \\sim ", text)
    return text


def _split_tokens(text: str) -> list[tuple[str, str]]:
    """Split into ('cmd'|'word'|'char', value) tokens."""
    tokens: list[tuple[str, str]] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            m = re.match(r"\\[A-Za-z]+", text[i:])
            if m:
                tokens.append(("cmd", m.group(0)))
                i += len(m.group(0))
                continue
            tokens.append(("char", ch))
            i += 1
            continue
        if ch.isascii() and ch.isalpha():
            m = re.match(r"[A-Za-z]+", text[i:])
            tokens.append(("word", m.group(0)))
            i += len(m.group(0))
            continue
        tokens.append(("char", ch))
        i += 1
    return tokens


def _substitute_words(text: str) -> tuple[str, list[str]]:
    """Replace function names and English words, at brace depth zero only."""
    tokens = _split_tokens(text)
    depth = 0
    out: list[str] = []
    leftover: list[str] = []
    for kind, value in tokens:
        if kind == "char":
            if value == "{":
                depth += 1
            elif value == "}":
                depth = max(0, depth - 1)
            out.append(value)
            continue
        if kind == "cmd":
            out.append(value)
            continue
        if depth > 0:
            out.append(value)
            continue
        if value in FUNCTION_MAP:
            out.append(FUNCTION_MAP[value] + " ")
        elif value in PROSE_WORDS:
            out.append(r"\text{ " + value + " }")
        else:
            if len(value) >= 2:
                leftover.append(value)
            out.append(value)
    return "".join(out), leftover


def _wrap_groups(text: str) -> str:
    """Normalise ASCII ^/_ to explicit LaTeX groups."""
    text = re.sub(r"(?<![\\^])_([A-Za-z]{2,})", r"_{ \1 }", text)
    text = re.sub(r"(?<![\\^])_([A-Za-z0-9])", r"_{ \1 }", text)
    text = re.sub(r"\^([A-Za-z0-9])", r"^{ \1 }", text)
    return text


def _tidy(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,;:)])", r"\1", text)
    text = re.sub(r"\(\s+", "(", text)
    text = re.sub(r"\{\s+", "{", text)
    text = re.sub(r"\s+\}", "}", text)
    text = re.sub(r"\^\{ ([^{}]*) \}", r"^{\1}", text)
    text = re.sub(r"_\{ ([^{}]*) \}", r"_{\1}", text)
    text = re.sub(r"\\text\{ ([^{}]*) \}", r"\\text{\1}", text)
    text = re.sub(r"\\text\{ +", r"\\text{", text)
    text = re.sub(r"\\sqrt\{ ([^{}]*) \}", r"\\sqrt{\1}", text)
    while True:  # adjacent prose fragments: \text{for} \text{all}
        merged = re.sub(r"\\text\{([^{}]*)\}\s*\\text\{([^{}]*)\}",
                        r"\\text{\1 \2}", text)
        if merged == text:
            break
        text = merged
    text = re.sub(r"'\s+=", "'=", text)
    return re.sub(r"\s+", " ", text).strip()


def classify(text: str) -> str:
    """Return ``math``, ``mixed`` or ``statement``."""
    stripped = re.sub(r"\\[A-Za-z]+", " ", text)
    english = [w for w in re.findall(r"[A-Za-z]{2,}", stripped)
               if w.lower() in PROSE_WORDS and w not in FUNCTION_MAP]
    # Short capitalised runs such as "nRT", "GMk" or "rSV" are products of
    # variables, not prose, so only words of four letters or more may push a form
    # out of the equation category.
    unknown = [w for w in re.findall(r"[A-Za-z]{2,}", stripped)
               if w not in FUNCTION_MAP and w.lower() not in PROSE_WORDS
               and len(w) >= 4]
    ops = sum(1 for c in text if c in MATH_OP)
    if not english and not unknown:
        return "math"
    if len(english) <= 4 and ops >= 2:
        return "mixed"
    return "statement"


def to_latex(text: str) -> tuple[str, list[str]]:
    """Convert one formula string to LaTeX.  Returns (latex, leftover words)."""
    body = _normalise(text)
    body = _resolve_accents(body)
    body = _convert_super_subscripts(body)
    body = _map_symbols(body)
    body = _wrap_groups(body)
    body, leftover = _substitute_words(body)
    return _tidy(body), leftover


def _residual_risk(latex: str) -> list[str]:
    reasons: list[str] = []
    leftover = sorted({c for c in latex if ord(c) > 127})
    if leftover:
        reasons.append("unmapped characters: " + " ".join(leftover))
    if latex.count("{") != latex.count("}"):
        reasons.append("unbalanced braces")
    if re.search(r"(?<!\\)[&%$~]", latex):
        reasons.append("unescaped TeX special character")
    return reasons


def convert(text: str | None) -> dict:
    """Convert a form and grade the result.

    Keys: ``kind``, ``latex``, ``display``, ``source``, ``confidence``,
    ``reasons``, ``spoken``.
    """
    if text is None:
        return {"kind": "absent", "latex": None, "display": None, "source": None,
                "confidence": "none", "reasons": ["no form in source"],
                "spoken": None}

    source = _normalise(text)
    kind = classify(source)

    if kind == "statement":
        return {"kind": "statement", "latex": None, "display": source,
                "source": source, "confidence": "high",
                "reasons": ["verbal proposition: typeset as a proposition, not an equation"],
                "spoken": source}

    latex, leftover = to_latex(source)
    reasons = _residual_risk(latex)
    if leftover:
        reasons.append("left in math mode as variables: " + ", ".join(sorted(set(leftover))))
    if any(r.startswith(("unmapped", "unbalanced", "unescaped")) for r in reasons):
        confidence = "low"
    elif reasons:
        confidence = "medium"
    else:
        confidence = "high"

    if any(c in source for c in "Σ∏"):
        confidence = "medium"
        reasons.append(
            "capital sigma/pi read as an operator; confirm it is not a named matrix")

    latex = latex.replace("#", r"\#").replace("%", r"\%").replace("&", r"\&")
    return {"kind": kind, "latex": latex, "display": source, "source": source,
            "confidence": confidence, "reasons": reasons, "spoken": speak(latex)}


# --------------------------------------------------------------------------
# Accessibility: spoken rendering
# --------------------------------------------------------------------------

SPOKEN = {
    r"\infty": "infinity", r"\sqrt": "the square root of",
    r"\sum": "the sum of", r"\prod": "the product of", r"\int": "the integral of",
    r"\oint": "the contour integral of", r"\partial": "partial",
    r"\nabla": "nabla", r"\le": "is less than or equal to",
    r"\ge": "is greater than or equal to", r"\ne": "is not equal to",
    r"\approx": "is approximately", r"\equiv": "is congruent to",
    r"\Rightarrow": "implies", r"\Longrightarrow": "implies",
    r"\iff": "if and only if", r"\leftrightarrow": "corresponds to",
    r"\to": "tends to", r"\mapsto": "maps to",
    r"\in": "is an element of", r"\notin": "is not an element of",
    r"\subset": "is a subset of", r"\cup": "union", r"\cap": "intersection",
    r"\cdot": "times", r"\times": "times", r"\pm": "plus or minus",
    r"\bmod": "modulo", r"\hbar": "h bar", r"\ell": "ell",
    r"\operatorname{lcm}": "lcm", r"\operatorname{rank}": "rank",
    r"\operatorname{nullity}": "nullity", r"\operatorname{tr}": "trace",
    r"\operatorname{Cov}": "covariance", r"\operatorname{Var}": "variance",
    r"\operatorname{Res}": "residue", r"\operatorname{Orb}": "orbit",
    r"\operatorname{Stab}": "stabiliser", r"\operatorname{Fix}": "fixed points",
    r"\operatorname{Re}": "the real part", r"\operatorname{Im}": "the imaginary part",
    r"\mathbb{R}": "the real numbers", r"\mathbb{Q}": "the rational numbers",
    r"\mathbb{Z}": "the integers", r"\mathbb{C}": "the complex numbers",
    r"\mathbb{N}": "the natural numbers", r"\aleph": "aleph",
    r"\Gamma": "Gamma", r"\Delta": "Delta", r"\Lambda": "Lambda",
    r"\Theta": "Theta", r"\Omega": "Omega", r"\Phi": "Phi", r"\Psi": "Psi",
    r"\Sigma": "Sigma", r"\Xi": "Xi",
    r"\alpha": "alpha", r"\beta": "beta", r"\gamma": "gamma",
    r"\delta": "delta", r"\varepsilon": "epsilon", r"\zeta": "zeta",
    r"\eta": "eta", r"\theta": "theta", r"\kappa": "kappa",
    r"\lambda": "lambda", r"\mu": "mu", r"\nu": "nu", r"\xi": "xi",
    r"\pi": "pi", r"\rho": "rho", r"\sigma": "sigma", r"\tau": "tau",
    r"\upsilon": "upsilon", r"\varphi": "phi", r"\chi": "chi",
    r"\psi": "psi", r"\omega": "omega", r"\dots": "and so on",
}


def speak(latex: str | None) -> str | None:
    """Rough spoken form of a formula, for alt-text drafts.

    Deliberately mechanical: it guarantees no equation ships with no
    description, and is flagged for editorial refinement in the catalogue.
    """
    if not latex:
        return None
    text = latex
    text = re.sub(r"\\tfrac\{([^{}]*)\}\{([^{}]*)\}", r"\1 divided by \2", text)
    text = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1 divided by \2", text)
    for cmd in sorted(SPOKEN, key=len, reverse=True):
        text = text.replace(cmd, " " + SPOKEN[cmd] + " ")
    text = re.sub(r"\\text\{([^{}]*)\}", r" \1 ", text)
    text = re.sub(r"\\[A-Za-z]+", " ", text)
    text = text.replace("^", " to the power ").replace("_", " sub ")
    text = re.sub(r"[{}]", "", text)
    text = text.replace("=", " equals ").replace("+", " plus ")
    text = text.replace("-", " minus ").replace("*", " times ")
    text = text.replace("<", " less than ").replace(">", " greater than ")
    text = text.replace("(", " open bracket ").replace(")", " close bracket ")
    text = text.replace("|", " vertical bar ")
    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":  # pragma: no cover
    samples = [
        "e^{iπ}+1=0",
        "E = mc²",
        "P(0),  P(n) ⇒ P(n+1)  ⟹  P(n) for all n",
        "gravity in AdS ↔ conformal quantum field theory on its boundary",
        "gcd(a,b) = gcd(b, a mod b)",
        "x = (−b ± √(b²−4ac))/(2a)",
        "∫ₐᵇ f(x)dx = lim Σ f(xᵢ*)Δxᵢ",
        "x′=γ(x−vt),  t′=γ(t−vx/c²)",
        "d²x^μ/dτ² + Γ^μ_{αβ}(dx^α/dτ)(dx^β/dτ)=0",
        "#orbits = (1/|G|) Σ_g |Fix(g)|",
        "A=UΣV*",
        "|A∪B|=|A|+|B|−|A∩B|",
        "e^{ix}=cos x+i sin x",
        "f_s > 2f_max",
        "π(x) ~ x/ln x",
        "iħ ∂ψ/∂t = Ĥψ",
        "n! ~ √(2πn)(n/e)ⁿ",
        "∫ K dA + boundary terms = 2πχ",
    ]
    for s in samples:
        r = convert(s)
        print(f"{r['kind']:9s} {r['confidence']:6s} {s}")
        print(f"          -> {(r['latex'] or r['display'])}")
