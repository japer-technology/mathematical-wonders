"""Turn the manuscript's linear notation into Typst maths for the posters.

The entries record symbols and inline maths in the author's ASCII/LaTeX form
(`d_{k}`, `2\\pi`, `x^{3}y^{2}`).  A poster is rich typesetting, so those need
to become real mathematics — but a wrong conversion would misrepresent the
notation, which is worse than printing it plainly.

So the rule is conservative: convert only what is certain (subscripts,
superscripts, a fixed table of commands), and return ``None`` for anything
else.  The caller then prints the author's own string, exactly as the plain-text
edition does.
"""
from __future__ import annotations

import re

# Commands whose Typst counterpart is certain.  Typst's names coincide with
# LaTeX's for most Greek letters, so they simply drop their backslash.
GREEK = (
    "alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota "
    "kappa lambda mu nu xi omicron pi varpi rho varrho sigma varsigma tau "
    "upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma "
    "Upsilon Phi Psi Omega"
).split()

COMMANDS = {
    "cdot": "dot", "cdots": "dots.c", "ldots": "dots", "dots": "dots",
    "times": "times", "div": "div", "pm": "plus.minus", "mp": "minus.plus",
    "le": "<=", "leq": "<=", "ge": ">=", "geq": ">=", "ne": "!=", "neq": "!=",
    "approx": "approx", "equiv": "equiv", "sim": "tilde.op", "propto": "prop",
    "infty": "infinity", "partial": "diff", "nabla": "nabla", "sum": "sum",
    "prod": "product", "int": "integral", "in": "in", "notin": "in.not",
    "subset": "subset", "supset": "supset", "cup": "union", "cap": "sect",
    "forall": "forall", "exists": "exists", "to": "arrow.r",
    "rightarrow": "arrow.r", "leftarrow": "arrow.l", "mapsto": "arrow.r.bar",
    "circ": "compose", "ast": "ast.op", "star": "star", "langle": "angle.l",
    "rangle": "angle.r", "lfloor": "floor.l", "rfloor": "floor.r",
    "lceil": "ceil.l", "rceil": "ceil.r", "log": "log", "ln": "ln",
    "exp": "exp", "sin": "sin", "cos": "cos", "tan": "tan", "lim": "lim",
    "max": "max", "min": "min", "det": "det", "gcd": "gcd",
    "hbar": "planck", "ell": "ell", "wp": "wp", "Re": "Re", "Im": "Im",
}
for _name in GREEK:
    COMMANDS[_name] = _name

_SQRT = re.compile(r"\\sqrt\{([^{}]*)\}")
_BAR = re.compile(r"\\bar\s*\{?([A-Za-z])\}?")
_MATHRM = re.compile(r"\\mathrm\{([^{}]*)\}")
_MATHCAL = re.compile(r"\\mathcal\{([^{}]*)\}")
_SPACE = re.compile(r"\\\s")
_CMD = re.compile(r"\\([A-Za-z]+)")
_SUB = re.compile(r"([_^])\{([^{}]*)\}")
_THIN = re.compile(r"\{,?\}")

# Typst reads a run of letters in maths as one identifier, so `dt` is an
# unknown variable rather than d times t.  Only names Typst actually defines
# may appear as a multi-letter run; anything else is printed as it was written.
KNOWN = set(COMMANDS.values()) | {
    "sin", "cos", "tan", "cot", "sec", "csc", "log", "ln", "exp", "lim",
    "max", "min", "det", "gcd", "mod", "sup", "inf", "arg", "dim", "ker",
    "Pr", "sqrt", "bar", "cal", "upright", "op", "dif",
}
for _value in tuple(KNOWN):
    KNOWN.update(_value.split("."))
_WORD = re.compile(r"[^\W\d_]{2,}")


def to_math(text: str) -> str | None:
    """Typst maths for a linear expression, or None when it is not certain."""
    source = (text or "").strip()
    if not source:
        return None
    # A whole-expression $...$ wrapper is a delimiter, not mathematics.
    if source.startswith("$") and source.endswith("$") and source.count("$") == 2:
        source = source[1:-1].strip()

    source = _SQRT.sub(r"sqrt(\1)", source)
    source = _BAR.sub(r"bar(\1)", source)
    source = _MATHRM.sub(r"upright(\1)", source)
    source = _MATHCAL.sub(r"cal(\1)", source)
    source = _THIN.sub(",", source)
    source = _SPACE.sub(" ", source)
    source = source.replace(r"\{", "(").replace(r"\}", ")")
    source = _CMD.sub(lambda m: f" {COMMANDS.get(m.group(1), chr(0))} ", source)
    source = re.sub(r"\s{2,}", " ", source).strip()
    # Sub- and superscripts can nest, so resolve the innermost first.
    for _ in range(3):
        replaced = _SUB.sub(r"\1(\2)", source)
        if replaced == source:
            break
        source = replaced

    # Anything left over is a command we do not know, or a brace we do not
    # understand: print it plainly instead of guessing.
    if "\x00" in source or "\\" in source or "{" in source or "}" in source:
        return None
    if source.count("(") != source.count(")"):
        return None
    for word in _WORD.findall(source):
        if word not in KNOWN and len(word) > 1:
            # `a_(ij)` and `dt` are sequences of variables, not identifiers.
            source = source.replace(word, " ".join(word))
    return source.strip() or None


def parts(text: str) -> list[dict[str, str]]:
    """Split a sentence into literal text and mathematical segments.

    Text segments are inserted into the poster as strings, which Typst prints
    verbatim; only the mathematical ones are evaluated as maths.
    """
    out: list[dict[str, str]] = []
    position = 0
    for match in re.finditer(r"\$([^$]+)\$", text or ""):
        if match.start() > position:
            out.append({"t": text[position:match.start()]})
        converted = to_math(match.group(1))
        if converted is None:
            out.append({"t": match.group(0)})
        else:
            out.append({"m": converted, "raw": match.group(1)})
        position = match.end()
    if position < len(text or ""):
        out.append({"t": text[position:]})
    return out or [{"t": text or ""}]
