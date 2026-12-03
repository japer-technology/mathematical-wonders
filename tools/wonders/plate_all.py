"""Every mark in the book.

The 46 marks in `plate_pilot.py` were drawn one at a time. The rest are drawn by
family: a parametric shape whose constants come from the wonder's own object —
an n, a coefficient, a range — so that 210 drawings can be reviewed, corrected
and regenerated as a set rather than as a queue.

A family may only be used when the shape it draws *is* the object. Where nothing
concrete exists the entry takes a seal: a mark from its number that claims
nothing, said plainly in the caption.

Usage:  python tools/wonders/plate_all.py
Writes: design/plates/*.svg, design/plates.yaml, build/fit/all.html
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import plate_pilot as P  # noqa: E402

poly, line, circle, dot, arc, bez = P.poly, P.line, P.circle, P.dot, P.arc, P.bez
ROOT, OUT, SIZES = P.ROOT, P.OUT, P.SIZES

# ---------------------------------------------------------------- primitives

X0, X1, Y0, Y1 = 10.0, 90.0, 90.0, 10.0


def plot(f, n=150, x0=X0, x1=X1, y0=Y0, y1=Y1):
    return [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * f(i / n)) for i in range(n + 1)]


def head(x1, y1, x2, y2, size=5.0, w=None):
    """A shaft with a V at its far end."""
    ang = math.atan2(y2 - y1, x2 - x1)
    a = [(x2 - size * math.cos(ang - 0.5), y2 - size * math.sin(ang - 0.5)),
         (x2, y2),
         (x2 - size * math.cos(ang + 0.5), y2 - size * math.sin(ang + 0.5))]
    return [line(x1, y1, x2, y2, w), poly(a, closed=False, w=w)]


def box(x0, y0, x1, y1, w=None):
    # Normalise the corners: a family that walks a path and passes the corners
    # in the other order still gets a rectangle, not a zero- or negative-area
    # one that renderers drop.
    left, right = (x0, x1) if x0 <= x1 else (x1, x0)
    top, bottom = (y0, y1) if y0 <= y1 else (y1, y0)
    return (f'<rect x="{left:.2f}" y="{top:.2f}" width="{right-left:.2f}" height="{bottom-top:.2f}" '
            f'fill="none"{P._stroke(w)}/>')


def flat(v, top=1.0):
    return max(0.0, min(1.0, v / top))


CURVES = {
    "parabola": lambda t: (2 * t - 1) ** 2,
    "bell": lambda t: math.exp(-((t - 0.5) * 6.2) ** 2),
    "decay": lambda t: math.exp(-4.2 * t),
    "growth": lambda t: (math.exp(4.2 * t) - 1) / (math.exp(4.2) - 1),
    "sigmoid": lambda t: 1 / (1 + math.exp(-11 * (t - 0.5))),
    "log": lambda t: math.log(1 + 12 * t) / math.log(13),
    "sqrt": lambda t: math.sqrt(t),
    "sine": lambda t: 0.5 + 0.45 * math.sin(2 * math.pi * t),
    "chirp": lambda t: 0.5 + 0.42 * math.sin(2 * math.pi * (t + 1.6 * t * t)),
    "entropy": lambda t: (-(t * math.log2(t) if t > 0 else 0)
                          - ((1 - t) * math.log2(1 - t) if t < 1 else 0)),
    "cubic": lambda t: 0.5 + 0.40 * math.sin(2 * math.pi * t) + 0.06 * math.sin(6 * math.pi * t),
    "quintic": lambda t: 0.5 + 0.42 * math.sin(2 * math.pi * t + 0.4) + 0.07 * math.sin(8 * math.pi * t),
    "step": lambda t: 0.95 if t > 0.5 else 0.05,
    "saw": lambda t: 1.0 - (t * 4 % 1.0),
    "hyperbola": lambda t: flat(0.06 + 0.9 / (1 + 14 * t), 1.0),
    "gauss_tail": lambda t: math.exp(-((t - 0.12) * 7) ** 2),
    "funnel": lambda t: flat(1.0 - 0.92 * math.log(1 + 9 * t) / math.log(10)),
    "rise": lambda t: 0.1 + 0.8 * t,
    "flat": lambda t: 0.5,
    "bell_wide": lambda t: math.exp(-((t - 0.5) * 3.0) ** 2),
    "quartic_hat": lambda t: flat((((t - 0.5) ** 2 - 0.05) ** 2) * 40 / 1.6),
}


# ------------------------------------------------------------------ families

def fam_chain(n=6, arrow=False, geom=1.0, y=50.0, gap=0.0):
    def draw(detail):
        k = n if detail == "full" else max(3, min(n, 4))
        if geom == 1.0:
            xs = [14 + 72 * i / max(k - 1, 1) for i in range(k)]
        else:
            tot = sum(geom ** i for i in range(k))
            xs, acc = [], 0.0
            for i in range(k):
                xs.append(14 + 72 * acc / tot)
                acc += geom ** i
        out = [line(10 if not arrow else 14, y, 90 if not arrow else 86, y)]
        out += [dot(x, y, 3.2) for x in xs]
        if arrow:
            out = [line(14, y, 86, y)] + out[1:] + head(78, y, 90, y, 5.0)
        return out
    return draw


def fam_bars(heights, n=0, curve=None, base=True):
    def draw(detail):
        hs = heights if detail == "full" else heights[: max(2, len(heights) // 2)]
        k = len(hs)
        w = 72.0 / k
        out = [line(10, 88, 90, 88)] if base else []
        for i, h in enumerate(hs):
            x = 12 + i * w
            out.append(box(x, 88 - 70 * h, x + w * 0.62, 88))
        if curve:
            out.append(poly(plot(CURVES[curve], n=120, y0=88, y1=18), closed=False))
        return out
    return draw


def fam_tri_dots(rows=5):
    def draw(detail):
        r = rows if detail == "full" else 4
        out = []
        for row in range(r):
            n = row + 1
            y = 16 + 66 * row / (r - 1)
            for i in range(n):
                x = 50 + (i - (n - 1) / 2) * (13 - 1.2 * row)
                out.append(dot(x, y, 3.0))
        return out
    return draw


def fam_diag(rows=5, cols=8):
    # The diagonal argument's object: a proposed list of digit strings, read
    # down the diagonal. The digits the argument disagrees with are drawn
    # larger than the rest.
    def draw(detail):
        r, c = (rows, cols) if detail == "full" else (4, 6)
        out = []
        for j in range(r):
            for i in range(c):
                x = 50 + (i - (c - 1) / 2) * (72 / max(c - 1, 1))
                y = 50 + (j - (r - 1) / 2) * (72 / max(r - 1, 1))
                out.append(dot(x, y, 3.6 if i == j else 2.2))
        return out
    return draw


def fam_grid(cols=4, rows=4, filled=(), boxed=False):
    def draw(detail):
        c, r = cols, rows
        out = [box(10, 12, 90, 88)] if boxed else []
        for j in range(r):
            for i in range(c):
                x = 50 + (i - (c - 1) / 2) * (70 / max(c - 1, 1))
                y = 50 + (j - (r - 1) / 2) * (70 / max(r - 1, 1))
                out.append(dot(x, y, 3.4 if (i, j) in filled else 2.2))
        return out
    return draw


def fam_graph(nodes, edges, loops=(), arrows=False):
    def draw(detail):
        out = []
        for a, b in edges:
            xa, ya = nodes[a]
            xb, yb = nodes[b]
            if arrows:
                out.extend(head(xa, ya, xb, yb, 5.0))
            else:
                out.append(line(xa, ya, xb, yb))
        for _i, (x, y) in enumerate(nodes):
            out.append(dot(x, y, 4.6))
        for i in loops:
            x, y = nodes[i]
            out.append(poly([(x + 5, y - 8), (x + 13, y - 12), (x + 12, y - 2), (x + 5, y - 2)],
                            closed=False))
        return out
    return draw


def fam_venn(k=3, mark=True):
    def draw(detail):
        if k == 3:
            out = [circle(42, 42, 22), circle(58, 42, 22), circle(50, 57, 22)]
        else:
            out = [circle(44, 50, 22), circle(56, 50, 22)]
        if mark:
            out.append(dot(50, 50, 3.6))
        return out
    return draw


def fam_poly(n=5, rot=-90.0, star=None, radii=False):
    def draw(detail):
        pts = [(50 + 40 * math.cos(math.radians(rot + 360 * i / n)),
                50 + 40 * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
        out = [poly(pts, closed=True)] + [dot(x, y, 3.0) for x, y in pts]
        if star:
            out.append(poly([pts[(i * star) % n] for i in range(n)] + [pts[0]], closed=False))
        if radii:
            # The caption says the vertices lie on a circle; draw the circle.
            out.insert(0, circle(50, 50, 40))
            out.append(line(50, 50, *pts[0]))
        return out
    return draw


def fam_circle_chord(n=6, radii=True, dots=True):
    def draw(detail):
        pts = [(50 + 40 * math.cos(math.radians(-90 + 360 * i / n)),
                50 + 40 * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]
        out = [circle(50, 50, 40), poly(pts, closed=True)]
        if radii:
            out.append(line(50, 50, *pts[0]))
        if dots and detail == "full":
            out += [dot(x, y, 3.0) for x, y in pts]
        return out
    return draw


def fam_curve(name="bell", axis=True, n=150):
    def draw(detail):
        out = [poly(plot(CURVES[name], n=n), closed=False)]
        if axis:
            out.append(line(6, 90, 94, 90))
        return out
    return draw


def fam_curves(names=("bell", "parabola"), axis=True):
    def draw(detail):
        out = [poly(plot(CURVES[a], n=140), closed=False) for a in names]
        if axis:
            out.append(line(6, 90, 94, 90))
        return out
    return draw


def fam_band(name="sine", width=0.12):
    def draw(detail):
        base = CURVES[name]
        out = [poly(plot(base, n=140), closed=False)]
        out.append(poly(plot(lambda t: flat(base(t) + width), n=140), closed=False))
        out.append(poly(plot(lambda t: flat(base(t) - width), n=140), closed=False))
        return out
    return draw


def fam_rects(name="decay", n=6):
    def draw(detail):
        f = CURVES[name]
        k = n if detail == "full" else max(3, n - 3)
        w = 80.0 / k
        out = [line(10, 88, 90, 88)]
        for i in range(k):
            x = 10 + i * w
            h = f((i + 0.5) / k) * 74
            out.append(box(x, 88 - h, x + w, 88))
        out.append(poly(plot(f, n=140, y0=88, y1=14), closed=False))
        return out
    return draw


def fam_slices(name="decay", n=5):
    def draw(detail):
        f = CURVES[name]
        k = n if detail == "full" else max(3, n - 2)
        out = [line(10, 88, 90, 88), line(10, 88, 10, 12)]
        for i in range(k):
            h = 74 * (i + 1) / k
            out.append(line(10, 88 - h, 90, 88 - h))
        out.append(poly(plot(f, n=140, y0=88, y1=14), closed=False))
        return out
    return draw


def f_inv(f, v):
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if f(mid) < v:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def fam_surface(kind="saddle", ring=False, mass=False):
    def draw(detail):
        n = 7 if detail == "full" else 5
        out = []
        for i in range(n):
            row = []
            for j in range(n):
                t, s = i / (n - 1), j / (n - 1)
                z = {"saddle": lambda a, b: (a - .5) ** 2 - (b - .5) ** 2,
                     "bowl": lambda a, b: (a - .5) ** 2 + (b - .5) ** 2,
                     "bump": lambda a, b: math.exp(-8 * ((a - .5) ** 2 + (b - .5) ** 2)),
                     "ripple": lambda a, b: 0.5 + 0.4 * math.sin(6 * a) * math.cos(6 * b),
                     "hat": lambda a, b: -((a - .5) ** 2 + (b - .5) ** 2) ** 0.5,
                     }[kind](t, s)
                x = 18 + 64 * t + 12 * (0.5 - s)
                y = 62 - 34 * z + 18 * s
                row.append((x, y))
            out.append(poly(row, closed=False))
        for j in range(n):
            col = []
            for i in range(n):
                t, s = i / (n - 1), j / (n - 1)
                z = {"saddle": lambda a, b: (a - .5) ** 2 - (b - .5) ** 2,
                     "bowl": lambda a, b: (a - .5) ** 2 + (b - .5) ** 2,
                     "bump": lambda a, b: math.exp(-8 * ((a - .5) ** 2 + (b - .5) ** 2)),
                     "ripple": lambda a, b: 0.5 + 0.4 * math.sin(6 * a) * math.cos(6 * b),
                     "hat": lambda a, b: -((a - .5) ** 2 + (b - .5) ** 2) ** 0.5,
                     }[kind](t, s)
                x = 18 + 64 * t + 12 * (0.5 - s)
                y = 62 - 34 * z + 18 * s
                col.append((x, y))
            out.append(poly(col, closed=False))
        if ring:
            out.append(poly([(50 + 40 * math.cos(t), 62 - 30 * math.sin(t))
                             for t in (2 * math.pi * i / 80 for i in range(81))], closed=False))
        if mass:
            out.append(dot(50, 66, 4.2))
        return out
    return draw


def fam_field(kind="radial", dirn="in", ring=False, centre=False, dots=()):
    def draw(detail):
        n = 3 if detail == "full" else 2
        out = [circle(50, 50, 40)] if ring else []
        for i in range(n):
            for j in range(n):
                x = 22 + i * 28
                y = 22 + j * 28
                if kind == "radial":
                    dx, dy = 50 - x, 50 - y
                elif kind == "swirl":
                    dx, dy = -(y - 50), (x - 50)
                else:
                    dx, dy = 10, 0
                d = math.hypot(dx, dy) or 1
                sgn = 1 if dirn == "in" else -1
                out.extend(head(x, y, x + sgn * 12 * dx / d, y + sgn * 12 * dy / d, 3.4))
        if centre:
            out.append(dot(50, 50, 4.2))
        out += [dot(x, y, 3.4) for x, y in dots]
        return out
    return draw


def fam_dipole(between=(22.0, 78.0)):
    """Two centres and the lines that join them: a field with two sources."""
    def draw(detail):
        x0, x1 = between
        out = [dot(30, 50, 4.4), dot(70, 50, 4.4)]
        for k in (-26, -13, 13, 26):
            out.append(poly([(30, 50 + k), (50, 50 + k * 1.25), (70, 50 + k)],
                            closed=False))
        return out
    return draw


def fam_spiral(turns=2.6, kind="log"):
    def draw(detail):
        pts = []
        n = 220
        for i in range(n + 1):
            t = i / n
            a = 2 * math.pi * turns * t
            r = 6 + 36 * t if kind == "arch" else 6 * math.exp(2.4 * t)
            pts.append((50 + r * math.cos(a), 50 - r * math.sin(a)))
        return [poly(pts, closed=False)]
    return draw


def fam_orbit(a=40.0, b=25.0, focus=True):
    def draw(detail):
        ring = [(50 + a * math.cos(t), 50 - b * math.sin(t))
                for t in (2 * math.pi * i / 160 for i in range(161))]
        out = [poly(ring, closed=True)]
        if focus:
            c = math.sqrt(max(a * a - b * b, 0))
            out.append(dot(50 + c, 50, 3.6))
        return out
    return draw


def fam_knot():
    def draw(detail):
        pts = []
        for i in range(241):
            t = 2 * math.pi * i / 240
            x = math.sin(t) + 2 * math.sin(2 * t)
            y = math.cos(t) - 2 * math.cos(2 * t)
            pts.append((50 + 15 * x, 50 - 15 * y))
        return [poly(pts, closed=False)]
    return draw


def fam_wave(kind="packet", marks=False, phase=0.0):
    def draw(detail):
        if kind == "packet":
            f = lambda t: 0.5 + 0.42 * math.sin(2 * math.pi * 5 * t) * math.exp(-((t - .5) * 4) ** 2)
        elif kind == "harmonics":
            f = lambda t: 0.5 + 0.34 * math.sin(2 * math.pi * t) + 0.12 * math.sin(6 * math.pi * t)
        elif kind == "square":
            f = lambda t: 0.86 if (t * 2) % 1 < 0.5 else 0.14
        elif kind == "crossed":
            return [poly(plot(lambda t: 0.5 + 0.34 * math.sin(2 * math.pi * 2 * t), n=160),
                         closed=False),
                    poly(plot(lambda t: 0.5 + 0.30 * math.cos(2 * math.pi * 2 * t + phase),
                              n=160), closed=False)]
        else:
            f = CURVES["sine"]
        out = [poly(plot(f, n=200), closed=False), line(6, 50, 94, 50)]
        if marks:                      # one wavelength, marked off
            for x in (30, 60):
                out.append(line(x, 26, x, 74))
        return out
    return draw


def fam_matrix(n=4, marks="diag"):
    def draw(detail):
        k = n if detail == "full" else 3
        cell = 66.0 / k
        out = [box(17, 17, 17 + 66, 17 + 66)]
        for j in range(k):
            for i in range(k):
                on = (marks == "full" or (marks == "diag" and i == j)
                      or (marks == "lower" and i > j) or (marks == "upper" and i < j))
                if on:
                    out.append(dot(17 + cell * (i + .5), 17 + cell * (j + .5), 3.0))
        return out
    return draw


def fam_stack(rows):
    def draw(detail):
        k = len(rows) if detail == "full" else max(3, len(rows) - 2)
        out = []
        for i in range(k):
            y = 20 + i * (66 / max(k - 1, 1))
            out.append(line(14, y, 14 + 72 * rows[i], y))
        return out
    return draw


def fam_tape(n=5):
    def draw(detail):
        k = n if detail == "full" else 4
        w = 76.0 / k
        out = [box(12, 38, 88, 62)]
        for i in range(1, k):
            out.append(line(12 + i * w, 38, 12 + i * w, 62))
        out.append(poly([(12 + w * 1.5, 34), (12 + w * 2.5, 34), (12 + w * 2.5, 28),
                         (12 + w * 2.5, 34)], closed=False))
        out.append(dot(12 + w * 2.0, 50, 3.4))
        return out
    return draw


def fam_loop(kind="self"):
    def draw(detail):
        if kind == "self":
            out = [poly(P.arcpts(50, 50, 30, -0.4, 5.9), closed=False)]
            out.extend(head(74, 32, 78, 40, 5.0))
        elif kind == "double":
            out = [poly(P.arcpts(50, 42, 26, 0, 6.28), closed=False),
                   poly(P.arcpts(50, 58, 26, 0, 6.28), closed=False)]
        else:
            out = [box(24, 24, 76, 76), dot(50, 50, 3.4)]
        return out
    return draw


def fam_cone(double=False):
    def draw(detail):
        if double:                     # two cones meeting at the apex
            return [line(50, 50, 12, 14), line(50, 50, 88, 14),
                    line(50, 50, 12, 86), line(50, 50, 88, 86),
                    line(12, 14, 12, 86), line(88, 14, 88, 86), dot(50, 50, 3.6)]
        return [line(50, 50, 12, 14), line(50, 50, 88, 14),
                line(50, 50, 12, 86), line(50, 50, 88, 86), dot(50, 50, 3.6)]
    return draw


def fam_spacetime(kind="tilt"):
    def draw(detail):
        out = [line(50, 6, 50, 94), line(6, 50, 94, 50)]
        if kind == "tilt":
            for k in (-2, -1, 1, 2):
                out.append(line(50 + 14 * k, 94, 50 + 14 * k + 26, 6))
            for k in (-2, -1, 1, 2):
                out.append(line(6, 50 + 14 * k, 94, 50 + 14 * k - 26))
        elif kind == "ticks_field":
            out.append(line(38, 12, 40, 88))
            out.append(line(62, 12, 60, 88))
            for k in range(5):
                out.append(line(34, 24 + k * 14, 42, 24 + k * 14))
                out.append(line(58, 24 + k * 14, 66, 24 + k * 14))
            for k in range(3):
                out.extend(head(46, 40 + k * 16, 54, 40 + k * 16, 4.0))
        elif kind == "clocks":
            out.append(line(38, 12, 38, 88))
            out.append(line(62, 12, 70, 88))
            for k in range(4):
                out.append(line(34, 30 + k * 16, 42, 30 + k * 16))
                out.append(line(66 + k * 2, 30 + k * 16, 74 + k * 2, 30 + k * 16))
        return out
    return draw


def fam_lens(kind="geodesic"):
    def draw(detail):
        if kind == "geodesic":
            return [circle(50, 50, 40), poly(P.arcpts(50, 96, 62, -2.3, -0.84), closed=False),
                    poly(P.arcpts(50, 96, 62, -2.3, -0.84), closed=False)]
        return [circle(50, 50, 40), dot(50, 50, 3.4)]
    return draw


def fam_smoothing(peaks=(1.0, 0.62, 0.36)):
    def draw(detail):
        out = []
        for k in peaks:
            out.append(poly(plot(lambda t, k=k: k * math.exp(-((t - 0.5) * 5.5) ** 2)
                                 + (1 - k) * 0.22, n=140), closed=False))
        return out + [line(6, 90, 94, 90)]
    return draw


def fam_tree(depth=2, branching=2):
    def draw(detail):
        d = depth if detail == "full" else 1
        segs = []

        def rec(x, y, half, level):
            if level == 0:
                return
            for b in range(branching):
                cx = x + half * (b - (branching - 1) / 2) * 1.1
                cy = y + 26
                segs.append(line(x, y, cx, cy))
                rec(cx, cy, half * 0.5, level - 1)

        rec(50, 16, 22, d)
        out = list(segs)
        out.append(dot(50, 16, 4.0))
        return out
    return draw


def fam_blob(holes=0, inner=False):
    def draw(detail):
        pts = []
        for i in range(121):
            t = 2 * math.pi * i / 120
            r = 30 + 6 * math.sin(3 * t) + 3 * math.cos(5 * t)
            pts.append((50 + r * math.cos(t), 50 + r * math.sin(t)))
        out = [poly(pts, closed=True)]
        if holes:
            out.append(circle(50, 50, 7))
        if inner:
            out.append(poly([(50 + 15 * math.cos(t), 50 - 13 * math.sin(t))
                             for t in (2 * math.pi * i / 80 for i in range(81))], closed=True))
        return out
    return draw


def fam_scatter(n=18, seed=7, fit=True):
    def draw(detail):
        import random as rnd
        r = rnd.Random(seed)
        pts = [(12 + 76 * r.random(), 86 - 60 * r.random()) for _ in range(n)]
        out = [dot(x, y, 2.6) for x, y in pts]
        if fit:
            out.append(line(10, 88, 90, 24))
        return out
    return draw


def fam_seal(n):
    # A square frame with the number's digits as ticks along the top and the
    # right. Deliberately not a circle: a ring of dots is a clock, and a seal
    # must not be mistaken for one.
    def draw(detail):
        digits = [int(c) for c in str(n)]
        out = [box(18, 18, 82, 82)]
        for i, d in enumerate(digits):
            x = 26 + i * 14
            out.append(line(x, 18, x, 18 + 4 + d * 2.2))
            out.append(dot(x, 18 + 10 + d * 2.2, 2.6))
        out.append(line(18, 46, 82, 46))
        return out
    return draw


def fam_rowbar(n=5):
    def draw(detail):
        k = n if detail == "full" else max(3, n - 1)
        xs = [12 + 58 * i / max(k - 1, 1) for i in range(k)]
        return [line(10, 50, 78, 50)] + [dot(x, 50, 3.0) for x in xs] + \
               [line(78, 38, 78, 62), dot(88, 50, 4.2)]
    return draw


def fam_dotsrow(n=7, filled=()):
    def draw(detail):
        xs = [12 + 76 * i / max(n - 1, 1) for i in range(n)]
        return [line(10, 50, 90, 50)] + \
               [dot(x, 50, 4.4 if i in filled else 2.6) for i, x in enumerate(xs)]
    return draw


def fam_fib():
    def draw(detail):
        # The tiling itself: two squares of side one, then squares of side two,
        # three and five, each laid on the exposed edge of the rectangle so far.
        # In units of one, the rectangle runs x -3..2, y -2..6.
        squares = [(0, 0, 1, 1), (1, 0, 2, 1), (0, -2, 2, 0),
                   (-3, -2, 0, 1), (-3, 1, 2, 6)]
        unit, ox, oy = 10.0, 55.0, 70.0
        return [box(ox + x0 * unit, oy - y1 * unit, ox + x1 * unit, oy - y0 * unit)
                for x0, y0, x1, y1 in squares]
    return draw


def fam_split():
    def draw(detail):
        # a segment cut in two, with the rectangle of the two parts beneath it
        a, b = 58.0, 32.0
        out = [line(10, 30, 10 + a + b, 30), line(10 + a, 24, 10 + a, 36),
               box(10, 30, 10 + a, 30 + 44), line(10 + a, 74, 10 + a + b, 74)]
        return out
    return draw


def fam_cobweb():
    def draw(detail):
        f = lambda t: 3.2 * t * (1 - t)
        diag = [(10 + 80 * i / 100, 90 - 80 * i / 100) for i in range(101)]
        out = [poly(diag, closed=False), poly(plot(f, n=120), closed=False)]
        x = 0.20
        pts = [(10 + 80 * x, 10 + 80 * x)]
        for _ in range(6):
            y = f(x)
            pts.append((10 + 80 * x, 90 - 80 * y))
            pts.append((10 + 80 * y, 90 - 80 * y))
            x = y
        out.append(poly(pts, closed=False))
        return out
    return draw


def fam_clock(n=7, big=(), chords=()):
    def draw(detail):
        def pt(i):
            a = -math.pi / 2 + 2 * math.pi * i / n
            return (50 + 38 * math.cos(a), 50 + 38 * math.sin(a))

        out = [circle(50, 50, 38)]
        for a_, b_ in chords:
            out.append(line(*pt(a_), *pt(b_)))
        for i in range(n):
            x, y = pt(i)
            out.append(dot(x, y, 3.8 if i in big else 2.8))
        return out
    return draw


def fam_map():
    def draw(detail):
        return [box(10, 16, 90, 84), line(46, 16, 46, 60), line(46, 60, 90, 60),
                line(10, 46, 46, 46)]
    return draw


def fam_angles():
    def draw(detail):
        o = (16.0, 80.0)
        out = [line(o[0], o[1], 92, o[1]),
               line(o[0], o[1], 16 + 76 * math.cos(math.radians(-32)),
                    80 - 76 * math.sin(math.radians(32))),
               line(o[0], o[1], 16 + 76 * math.cos(math.radians(-64)),
                    80 - 76 * math.sin(math.radians(64)))]
        out.append(poly(P.arcpts(o[0], o[1], 26, math.radians(-64), math.radians(-32)),
                        closed=False))
        out.append(poly(P.arcpts(o[0], o[1], 38, math.radians(-32), 0), closed=False))
        return out
    return draw


def fam_compass():
    def draw(detail):
        return [circle(38, 50, 26), circle(62, 50, 26),
                line(12, 50, 88, 50), line(50, 18, 50, 82),
                dot(50, 24, 3.4), dot(50, 76, 3.4)]
    return draw


def fam_converge(noisy=False):
    def draw(detail):
        import random as rnd
        r = rnd.Random(151)
        pts = []
        for i in range(9):
            x = 12 + 76 * i / 8
            y = 50 + 26 * (0.62 ** i)
            if noisy:
                y += r.gauss(0, 5.5) * (0.8 ** i)
            pts.append((x, y))
        return [line(6, 50, 94, 50)] + [dot(x, y, 3.4) for x, y in pts] + \
               [poly(pts, closed=False)]
    return draw


def fam_compose():
    def draw(detail):
        out = [line(24, 14, 24, 86), line(50, 14, 50, 86), line(76, 14, 76, 86)]
        out.extend(head(24, 62, 50, 40, 5.0))
        out.extend(head(50, 54, 76, 78, 5.0))
        out += [dot(24, 62, 3.4), dot(50, 40, 3.4), dot(50, 54, 3.4), dot(76, 78, 3.4)]
        return out
    return draw


def fam_contour(mark="dot"):
    def draw(detail):
        ring = [(50 + 34 * math.cos(t), 50 - 26 * math.sin(t))
                for t in (2 * math.pi * i / 120 for i in range(121))]
        out = [poly(ring, closed=False)]
        out.extend(head(50 + 34 * math.cos(-0.6), 50 - 26 * math.sin(-0.6),
                        50 + 34 * math.cos(-0.2), 50 - 26 * math.sin(-0.2), 5.0))
        if mark == "dot":
            out.append(dot(50, 50, 3.6))
        elif mark == "three":
            out += [dot(42, 44, 3.2), dot(58, 56, 3.2), dot(56, 40, 3.2)]
        elif mark == "wind":
            out.append(poly(P.arcpts(50, 50, 12, 0, 5.4), closed=False))
        elif mark == "inner":
            out.append(poly(P.arcpts(50, 54, 14, 0, 6.28), closed=False))
        elif mark == "double":
            out.extend(head(50 + 34 * math.cos(2.2), 50 - 26 * math.sin(2.2),
                            50 + 34 * math.cos(2.6), 50 - 26 * math.sin(2.6), 5.0))
        elif mark == "dual":
            out.append(poly([(50, 26), (26, 62), (74, 62)], closed=True))
        return out
    return draw


def fam_punctured():
    def draw(detail):
        pts = [(50 + 36 * math.cos(2 * math.pi * i / 120),
                50 - 36 * math.sin(2 * math.pi * i / 120))
               for i in range(121) if abs(i - 60) > 6]
        return [poly(pts, closed=False), dot(50, 50, 3.0),
                dot(50 + 36 * math.cos(math.pi), 50 - 36 * math.sin(math.pi), 4.2)]
    return draw


def fam_sheets():
    def draw(detail):
        out = []
        for k in range(3):
            base = 22 + 22 * k
            out.append(poly(P.arcpts(50, base, 26, math.pi, 2 * math.pi), closed=False))
        return out
    return draw


def fam_interp():
    def draw(detail):
        knots = [(0.0, 0.30), (0.25, 0.72), (0.5, 0.34), (0.75, 0.78), (1.0, 0.44)]

        def lagrange(t):
            s = 0.0
            for i, (xi, yi) in enumerate(knots):
                term = yi
                for j, (xj, _) in enumerate(knots):
                    if i != j:
                        term *= (t - xj) / (xi - xj)
                s += term
            return s

        out = [poly(plot(lagrange, n=180), closed=False)]
        out += [dot(10 + 80 * x, 90 - 80 * y, 3.6) for x, y in knots]
        return out
    return draw


def fam_orthogonal():
    def draw(detail):
        out = []
        for k in (-0.6, -0.2, 0.2, 0.6):
            out.append(poly(plot(lambda t, k=k: flat(0.5 + k + (t - 0.5) ** 2), n=80),
                            closed=False))
            out.append(poly(plot(lambda t, k=k: flat(0.5 + k - (t - 0.5) ** 2), n=80),
                            closed=False))
        return out
    return draw


def fam_chord_tangent(name="sigmoid"):
    def draw(detail):
        f = CURVES[name]
        out = [poly(plot(f, n=150), closed=False)]
        a, b = 0.15, 0.85
        out.append(line(10 + 80 * a, 90 - 80 * f(a), 10 + 80 * b, 90 - 80 * f(b)))
        m = 0.5
        s = 80 * (f(0.55) - f(0.45)) / 0.1
        x0, y0 = 10 + 80 * m, 90 - 80 * f(m)
        out.append(line(x0 - 22, y0 + s * 22 / 80 * 1.0, x0 + 22, y0 - s * 22 / 80 * 1.0))
        out.append(dot(x0, y0, 3.4))
        return out
    return draw


def fam_inverse():
    def draw(detail):
        f = CURVES["sqrt"]
        out = [line(10, 90, 10, 10), line(10, 90, 90, 90)]
        out.append(poly(plot(f, n=120), closed=False))
        out.append(poly([(10 + 80 * f(t), 90 - 80 * t) for t in [i / 120 for i in range(121)]],
                        closed=False))
        out.append(box(10, 90 - 80 * 0.55, 10 + 80 * 0.55, 90))
        return out
    return draw


def fam_map2(kind="blob"):
    def draw(detail):
        blob = [(26 + 14 * math.cos(t) + 4 * math.sin(3 * t),
                 50 - 14 * math.sin(t)) for t in (2 * math.pi * i / 100 for i in range(101))]
        if kind == "disc":                       # a region carried onto a disc
            return [poly(blob, closed=True), circle(74, 50, 14)] + head(44, 50, 56, 50, 5.0)
        if kind == "ellipse":                    # a circle carried to an ellipse
            return [circle(28, 50, 14), poly([(74 + 24 * math.cos(t), 50 - 12 * math.sin(t))
                                              for t in (2 * math.pi * i / 80 for i in range(81))],
                                             closed=True)] + head(46, 50, 56, 50, 5.0)
        # boundary and bulk: one region inside another, no arrow
        return [circle(50, 50, 34), poly([(50 + 20 * math.cos(t), 50 - 14 * math.sin(t))
                                          for t in (2 * math.pi * i / 80 for i in range(81))],
                                         closed=True)]
    return draw


def fam_continuation():
    def draw(detail):
        arc = [(50 + 12 * math.cos(t), 50 + 12 * math.sin(t))
               for t in (2 * math.pi * i / 80 for i in range(81))]
        out = [circle(38, 50, 22), poly(arc, closed=False), line(60, 12, 60, 88)]
        out.append(poly(plot(lambda t: 0.5 + 0.3 * math.sin(2 * math.pi * t), n=60,
                             x0=60, x1=90), closed=False))
        return out
    return draw


FAMILIES = {
    "rowbar": fam_rowbar, "dotsrow": fam_dotsrow, "fib": fam_fib, "split": fam_split,
    "cobweb": fam_cobweb, "clock": fam_clock, "map": fam_map, "angles": fam_angles,
    "compass": fam_compass, "converge": fam_converge, "compose": fam_compose,
    "contour": fam_contour, "punctured": fam_punctured, "sheets": fam_sheets,
    "interp": fam_interp, "orthogonal": fam_orthogonal, "chord_tangent": fam_chord_tangent,
    "inverse": fam_inverse, "map2": fam_map2, "continuation": fam_continuation,
    "chain": fam_chain, "bars": fam_bars, "tri": fam_tri_dots, "grid": fam_grid,
    "graph": fam_graph, "venn": fam_venn, "poly": fam_poly, "chord": fam_circle_chord,
    "curve": fam_curve, "curves": fam_curves, "band": fam_band, "rects": fam_rects,
    "slices": fam_slices, "surface": fam_surface, "field": fam_field, "spiral": fam_spiral,
    "orbit": fam_orbit, "knot": fam_knot, "wave": fam_wave, "matrix": fam_matrix,
    "stack": fam_stack, "tape": fam_tape, "loop": fam_loop, "cone": fam_cone,
    "spacetime": fam_spacetime, "lens": fam_lens, "tree": fam_tree, "blob": fam_blob,
    "scatter": fam_scatter, "seal": fam_seal, "dipole": fam_dipole, "diag": fam_diag,
    "smoothing": fam_smoothing,
}

def _hex(radius=34.0, n=6):
    return [(50 + radius * math.cos(math.radians(-90 + 360 * i / n)),
             50 + radius * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]


# Where two wonders drew the same picture, one of them is given the parameter
# that belongs to its own object. Keyed by id; applied when the marks are built.
OVERRIDES = {
    "133": ("field", dict(kind="radial", dirn="in", centre=True)),
    "194": ("dipole", dict()),
    "204": ("field", dict(kind="radial", dirn="out", ring=True)),
    "255": ("field", dict(kind="radial", dirn="in", ring=True)),
    "140": ("contour", dict(mark="dual")),
    "242": ("contour", dict(mark="double")),
    "078": ("map2", dict(kind="disc")),
    "108": ("map2", dict(kind="ellipse")),
    "256": ("map2", dict(kind="boundary")),
    "131": ("surface", dict(kind="bowl", ring=True)),
    "181": ("surface", dict(kind="bowl")),
    "216": ("surface", dict(kind="bowl", mass=True)),
    "143": ("blob", dict(holes=1)),
    "136": ("blob", dict(inner=True)),
    "135": ("field", dict(kind="swirl", centre=True, dots=((50, 14), (50, 86)))),
    "205": ("field", dict(kind="swirl", ring=True)),
    "238": ("field", dict(kind="swirl", dots=((26, 50), (74, 50)))),
    "200": ("curves", dict(names=("parabola", "log"))),
    "141": ("contour", dict(mark="inner")),
    "091": ("curves", dict(names=("entropy", "flat"))),
    "144": ("smoothing", dict()),
    "152": ("converge", dict(noisy=True)),
    "180": ("curves", dict(names=("gauss_tail", "decay"))),
    "163": ("curves", dict(names=("bell", "gauss_tail"))),
    "230": ("curves", dict(names=("bell", "bell_wide"))),
    "190": ("tree", dict(depth=4)),
    "226": ("wave", dict(kind="packet", marks=True)),
    "203": ("wave", dict(kind="crossed")),
    "219": ("wave", dict(kind="crossed", phase=1.2)),
    "178": ("curves", dict(names=("decay", "step"))),
    "234": ("cone", dict(double=True)),
    "218": ("spacetime", dict(kind="ticks_field")),
    "220": ("curves", dict(names=("growth", "flat"))),
}

SPEC: list = [
    # id, title, family, parameters, smallest legible width in mm
    ("001", "Peano axioms", "chain", dict(n=5, arrow=True), 14),
    ("003", "Positional number systems", "bars", dict(heights=[0.95, 0.6, 0.34, 0.18]), 25),
    ("005", "Fundamental theorem of arithmetic", "tree", dict(depth=2), 25),
    ("006", "Euclid’s proof of infinitely many primes", "rowbar", dict(n=5), 25),
    ("008", "Arithmetic progressions", "chain", dict(n=6), 14),
    ("009", "Geometric progressions", "chain", dict(n=6, geom=0.62), 25),
    ("012", "Binomial theorem", "dotsrow", dict(n=7, filled=(0, 1, 2)), 14),
    ("013", "Cantor’s diagonal argument", "diag", dict(rows=5, cols=8), 25),
    ("014", "Fibonacci recurrence", "fib", dict(), 25),

    ("018", "Viète’s formulas", "split", dict(), 25),
    ("019", "Fundamental theorem of algebra", "curve", dict(name="quintic"), 14),
    ("020", "Lagrange interpolation", "interp", dict(), 25),
    ("021", "Recurrence relations", "cobweb", dict(), 25),
    ("022", "Generating functions", "bars",
     dict(heights=[1.0, 0.5, 0.25, 0.125, 0.0625], curve="decay"), 25),
    ("023", "Inclusion–exclusion principle", "venn", dict(k=3), 14),
    ("025", "Max-flow/min-cut theorem", "graph",
     dict(nodes=[(18, 50), (45, 25), (45, 75), (85, 50)],
          edges=[(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]), 25),
    ("026", "Möbius inversion", "graph",
     dict(nodes=[(50, 14), (26, 50), (50, 50), (74, 50), (50, 86)],
          edges=[(0, 1), (0, 3), (1, 2), (3, 2), (2, 4)]), 14),
    ("027", "Burnside’s lemma", "clock", dict(n=6), 14),
    ("028", "Pólya enumeration theorem", "clock", dict(n=8, big=(0, 2, 4, 6)), 25),
    ("029", "Hall’s marriage theorem", "graph",
     dict(nodes=[(24, 20), (24, 50), (24, 80), (76, 20), (76, 50), (76, 80)],
          edges=[(0, 3), (0, 4), (1, 4), (2, 5)]), 14),
    ("030", "Ramsey’s theorem", "poly", dict(n=5, star=2), 14),
    ("031", "Probabilistic method", "graph",
     dict(nodes=_hex(34, 6), edges=[(0, 1), (1, 2), (2, 4), (4, 0), (3, 5), (0, 3)]), 25),
    ("032", "Four-colour theorem", "map", dict(), 25),

    ("039", "Circumference of a circle", "chord", dict(n=6, radii=True), 14),
    ("041", "Angle-addition formulas", "angles", dict(), 14),
    ("048", "Constructible numbers", "compass", dict(), 25),

    ("049", "The limit", "converge", dict(), 14),
    ("051", "Chain rule", "compose", dict(), 25),
    ("053", "Mean value theorem", "chord_tangent", dict(name="sigmoid"), 25),
    ("056", "Integration by parts", "inverse", dict(), 25),
    ("057", "Change of variables and Jacobians", "grid",
     dict(cols=4, rows=4, filled=((1, 1), (2, 2)), boxed=True), 25),
    ("058", "L’Hôpital’s rule", "curves", dict(names=("sqrt", "growth")), 25),
    ("059", "Riemann integral", "rects", dict(name="decay", n=6), 25),
    ("060", "Lebesgue integral", "slices", dict(name="decay", n=5), 25),
    ("061", "Dominated convergence theorem", "band", dict(name="chirp", width=0.1), 25),
    ("063", "Stirling’s approximation", "curves", dict(names=("log", "growth")), 40),

    ("065", "The imaginary unit", "chord", dict(n=4, radii=True), 14),
    ("069", "De Moivre’s theorem", "poly", dict(n=5, radii=True), 14),
    ("071", "Complex logarithm", "sheets", dict(), 25),
    ("072", "Cauchy–Riemann equations", "orthogonal", dict(), 25),
    ("073", "Cauchy integral theorem", "contour", dict(mark="none"), 14),
    ("074", "Cauchy integral formula", "contour", dict(mark="dot"), 14),
    ("075", "Liouville’s theorem", "band", dict(name="sine", width=0.08), 25),
    ("076", "Residue theorem", "contour", dict(mark="three"), 25),
    ("077", "Argument principle", "contour", dict(mark="wind"), 25),
    ("078", "Riemann mapping theorem", "map2", dict(), 25),
    ("079", "Analytic continuation", "continuation", dict(), 25),
    ("080", "Picard’s theorem", "punctured", dict(), 25),

    ("081", "Modular arithmetic", "clock", dict(n=12, big=(0, 5)), 14),
    ("083", "Euler’s theorem", "clock", dict(n=9, big=(0, 3, 6)), 25),
    ("085", "Wilson’s theorem", "clock", dict(n=6, big=(5,), chords=((0, 1), (1, 2), (2, 3), (3, 4), (4, 5))), 25),
    ("086", "Quadratic reciprocity", "graph",
     dict(nodes=[(26, 50), (74, 50)], edges=[(0, 1), (1, 0)], arrows=True), 25),
    ("088", "Continued fractions", "stack",
     dict(rows=[1.0, 0.62, 0.4, 0.26, 0.16]), 25),
    ("089", "Dirichlet’s theorem", "dotsrow", dict(n=9, filled=(1, 4, 7)), 14),
    ("090", "Euler product for the zeta function", "bars",
     dict(heights=[1.0, 0.5, 0.333, 0.25, 0.2, 0.166]), 25),
    ("091", "Riemann zeta functional equation", "curve", dict(name="entropy"), 25),
    ("092", "Prime number theorem", "rects", dict(name="log", n=8), 25),
    ("093", "Riemann hypothesis", "graph",
     dict(nodes=[(50, 16), (50, 34), (50, 52), (50, 70), (50, 88)],
          edges=[(0, 1), (1, 2), (2, 3), (3, 4)]), 14),
    ("094", "Fermat’s Last Theorem", "seal", dict(n=94), 25),
    ("095", "Modularity theorem", "seal", dict(n=95), 25),
    ("096", "Ramanujan partition congruences", "stack",
     dict(rows=[1.0, 0.78, 0.56, 0.4, 0.28, 0.16]), 25),

    ("097", "Gaussian elimination", "matrix", dict(n=4, marks="upper"), 25),
    ("098", "Vector spaces and bases", "graph",
     dict(nodes=[(18, 82), (74, 82), (18, 26), (50, 54)],
          edges=[(0, 1), (0, 2), (0, 3)], arrows=True), 25),
    ("099", "Rank–nullity theorem", "seal", dict(n=99), 25),
    ("100", "Determinant", "seal", dict(n=100), 25),
    ("101", "Linear programming duality", "graph",
     dict(nodes=[(14, 20), (86, 80), (14, 80), (86, 20)],
          edges=[(0, 1), (2, 3)]), 25),
    ("102", "Eigenvalue equation", "graph",
     dict(nodes=[(18, 80), (56, 56), (86, 38)], edges=[(0, 1), (0, 2)], arrows=True), 14),
    ("103", "Spectral theorem", "orbit", dict(a=40, b=24, focus=False), 14),
    ("104", "Gram–Schmidt process", "graph",
     dict(nodes=[(16, 84), (74, 84), (74, 20), (30, 84)],
          edges=[(0, 1), (0, 3), (3, 2), (0, 2)], arrows=True), 25),
    ("105", "LU decomposition", "matrix", dict(n=4, marks="lower"), 25),
    ("106", "QR decomposition", "seal", dict(n=106), 25),
    ("107", "Cholesky decomposition", "seal", dict(n=107), 25),
    ("108", "Singular value decomposition", "map2", dict(), 25),
    ("109", "Principal component analysis", "scatter", dict(n=18, seed=7), 25),
    ("110", "Matrix exponential", "seal", dict(n=110), 25),
    ("111", "Cayley–Hamilton theorem", "matrix", dict(n=4, marks="diag"), 25),
    ("112", "Perron–Frobenius theorem", "graph",
     dict(nodes=_hex(30, 3), edges=[(0, 1), (1, 2), (2, 0)], arrows=True), 14),

    ("113", "Group axioms", "graph",
     dict(nodes=_hex(30, 3), edges=[(0, 1), (1, 2), (2, 0)], loops=(1,)), 25),
    ("114", "Lagrange’s theorem", "clock", dict(n=6, big=(0, 1, 2), chords=((0, 1), (1, 2))), 14),
    ("115", "Cayley’s theorem", "seal", dict(n=115), 25),
    ("116", "Orbit–stabiliser theorem", "clock",
     dict(n=8, big=(0, 1, 2, 3), chords=((0, 1), (1, 2), (2, 3), (3, 0))), 25),
    ("117", "Class equation", "clock",
     dict(n=9, big=(0, 1, 2, 3, 4, 5, 6, 7, 8), chords=((0, 1), (2, 3), (4, 5), (5, 6))), 25),
    ("118", "Sylow theorems", "clock",
     dict(n=12, big=(0, 1, 2, 3), chords=((0, 1), (2, 3), (4, 5), (6, 7), (8, 9))), 25),
    ("119", "First isomorphism theorem", "seal", dict(n=119), 25),
    ("120", "Quotient groups", "clock", dict(n=8, big=(0, 4), chords=((0, 2), (4, 6))), 14),
    ("121", "Rings and ideals", "seal", dict(n=121), 25),
    ("122", "Finite fields", "grid", dict(cols=3, rows=3), 14),
    ("123", "Fundamental theorem of finite abelian groups", "grid",
     dict(cols=4, rows=2), 14),
    ("124", "Galois theory", "seal", dict(n=124), 25),
    ("125", "Abel–Ruffini theorem", "seal", dict(n=125), 25),
    ("126", "Representation theory", "matrix", dict(n=3, marks="full"), 25),
    ("127", "Lie groups and Lie algebras", "seal", dict(n=127), 25),

    ("129", "Euler characteristic", "graph",
     dict(nodes=[(30, 20), (70, 20), (30, 50), (70, 50), (24, 78), (76, 78)],
          edges=[(0, 1), (2, 3), (4, 5), (0, 2), (1, 3), (2, 4), (3, 5), (0, 4), (1, 5)]), 25),
    ("130", "Gauss’s Theorema Egregium", "surface", dict(kind="saddle"), 25),
    ("131", "Gauss–Bonnet theorem", "surface", dict(kind="bowl"), 25),
    ("132", "Jordan curve theorem", "blob", dict(), 14),
    ("133", "Brouwer fixed-point theorem", "field", dict(kind="radial"), 25),
    ("134", "Borsuk–Ulam theorem", "chord", dict(n=2, radii=False, dots=False), 14),
    ("135", "Hairy-ball theorem", "field", dict(kind="swirl"), 25),
    ("136", "Invariance of domain", "blob", dict(), 25),
    ("137", "Fundamental group", "graph", dict(nodes=[(50, 50)], edges=[], loops=(0,)), 14),
    ("138", "Homology", "graph",
     dict(nodes=[(50, 18), (24, 62), (76, 62), (50, 44)], edges=[(0, 1), (1, 2), (2, 0)]), 25),
    ("139", "Cohomology", "graph",
     dict(nodes=[(50, 18), (24, 62), (76, 62)], edges=[(0, 1), (1, 2)], arrows=True), 25),

    ("140", "Poincaré duality", "contour", dict(mark="none"), 25),
    ("141", "Generalised Stokes theorem", "contour", dict(mark="dot"), 25),
    ("142", "Knot invariants", "knot", dict(), 25),
    ("143", "Classification of surfaces", "blob", dict(), 25),
    ("144", "Poincaré conjecture and Ricci flow", "surface", dict(kind="bump"), 25),

    ("145", "Kolmogorov probability axioms", "bars", dict(heights=[0.2, 0.5, 0.3]), 14),
    ("148", "Tower property of expectation", "tree", dict(depth=1, branching=3), 14),
    ("149", "Binomial distribution", "bars",
     dict(heights=[0.04, 0.16, 0.34, 0.4, 0.34, 0.16, 0.04]), 25),
    ("150", "Poisson distribution", "bars",
     dict(heights=[0.03, 0.1, 0.2, 0.27, 0.25, 0.18, 0.1]), 25),
    ("152", "Law of large numbers", "curves", dict(names=("chirp", "flat")), 25),
    ("153", "Central limit theorem", "bars",
     dict(heights=[0.05, 0.18, 0.35, 0.44, 0.35, 0.18, 0.05], curve="bell"), 25),
    ("154", "Markov chains", "graph",
     dict(nodes=_hex(30, 3), edges=[(0, 1), (1, 2), (2, 0)], arrows=True, loops=(0,)), 14),
    ("157", "Least squares", "scatter", dict(n=3, seed=7), 25),
    ("158", "Chebyshev’s inequality", "band", dict(name="bell", width=0.06), 25),
    ("159", "Chernoff bounds", "curves", dict(names=("decay", "funnel")), 25),
    ("160", "Fisher information and Cramér–Rao bound", "curves",
     dict(names=("bell", "flat")), 25),

    ("161", "Shannon entropy", "curve", dict(name="entropy"), 14),
    ("162", "Mutual information", "venn", dict(k=2), 14),
    ("163", "Kullback–Leibler divergence", "curves",
     dict(names=("bell", "gauss_tail")), 25),
    ("164", "Shannon source-coding theorem", "tree", dict(depth=3), 25),
    ("165", "Shannon channel-capacity theorem", "graph",
     dict(nodes=[(26, 50), (74, 50)], edges=[(0, 1)], arrows=True), 14),
    ("166", "Nyquist–Shannon sampling theorem", "wave", dict(kind="packet"), 25),
    ("167", "Fourier transform", "wave", dict(kind="harmonics"), 25),
    ("168", "Error-correcting codes", "dotsrow", dict(n=7, filled=(1, 2, 5, 6)), 25),
    ("169", "Fast Fourier transform", "graph",
     dict(nodes=[(18, 24), (38, 24), (62, 24), (82, 24),
                 (18, 76), (38, 76), (62, 76), (82, 76)],
          edges=[(0, 4), (0, 5), (1, 6), (1, 7), (2, 4), (2, 5), (3, 6), (3, 7)]), 25),
    ("170", "Turing machine", "tape", dict(n=5), 14),
    ("171", "Church–Turing thesis", "graph",
     dict(nodes=[(28, 50), (72, 50)], edges=[(0, 1), (1, 0)], arrows=True), 14),
    ("172", "Halting problem", "loop", dict(kind="box"), 25),
    ("173", "Gödel’s first incompleteness theorem", "seal", dict(n=173), 25),
    ("174", "Gödel’s second incompleteness theorem", "seal", dict(n=174), 25),
    ("175", "Kolmogorov complexity", "seal", dict(n=175), 25),
    ("176", "P versus NP", "venn", dict(k=2, mark=False), 25),

    ("177", "Picard–Lindelöf theorem", "curves",
     dict(names=("growth", "sigmoid", "log")), 25),
    ("178", "Laplace transform", "curve", dict(name="decay"), 14),
    ("179", "Sturm–Liouville theory", "curves", dict(names=("sine", "chirp")), 25),
    ("180", "Green’s functions", "curve", dict(name="gauss_tail"), 25),
    ("181", "Laplace equation", "surface", dict(kind="bowl"), 25),
    ("182", "Poisson equation", "surface", dict(kind="bump"), 25),
    ("183", "Heat equation", "surface", dict(kind="ripple"), 25),
    ("184", "Wave equation", "curve", dict(name="sine"), 14),
    ("185", "Navier–Stokes equations", "curves", dict(names=("chirp", "flat")), 25),
    ("186", "Reaction–diffusion equations", "wave", dict(kind="square"), 25),
    ("187", "Logistic map", "scatter", dict(n=22, seed=11, fit=False), 25),
    ("189", "Lyapunov exponent", "curves", dict(names=("growth", "sigmoid")), 25),
    ("190", "Feigenbaum universality", "tree", dict(depth=3), 25),
    ("192", "KAM theorem", "spiral", dict(turns=2.2, kind="arch"), 25),

    ("193", "Newton’s second law", "graph",
     dict(nodes=[(24, 60), (72, 60)], edges=[(0, 1)], arrows=True), 14),
    ("194", "Newton’s universal gravitation", "field", dict(kind="radial"), 25),
    ("196", "Conservation of energy", "curve", dict(name="parabola"), 14),
    ("197", "Conservation of momentum", "graph",
     dict(nodes=[(20, 50), (44, 50), (66, 50), (86, 50)],
          edges=[(0, 1), (2, 3)], arrows=True), 25),
    ("198", "Conservation of angular momentum", "orbit", dict(a=38, b=38, focus=True), 14),
    ("199", "Principle of least action", "curves", dict(names=("parabola", "flat")), 25),
    ("200", "Euler–Lagrange equation", "interp", dict(), 25),
    ("201", "Hamilton’s equations", "seal", dict(n=201), 25),
    ("202", "Noether’s theorem", "clock", dict(n=6, big=(0, 2, 4), chords=((0, 2), (2, 4), (4, 0))), 14),
    ("203", "Maxwell’s equations", "wave", dict(kind="harmonics"), 25),
    ("204", "Gauss’s law", "field", dict(kind="radial"), 25),
    ("205", "Faraday’s law", "field", dict(kind="swirl"), 25),
    ("206", "Lorentz force", "orbit", dict(a=38, b=20, focus=False), 25),
    ("207", "Bernoulli equation", "curves", dict(names=("decay", "flat")), 25),
    ("208", "Reynolds number", "curves", dict(names=("flat", "chirp")), 25),

    ("209", "Lorentz transformation", "spacetime", dict(kind="tilt"), 25),
    ("210", "Spacetime interval", "cone", dict(), 14),
    ("211", "Time dilation and length contraction", "spacetime", dict(kind="clocks"), 25),
    ("212", "Mass–energy equivalence", "graph",
     dict(nodes=[(30, 50), (70, 50)], edges=[(0, 1)], arrows=True), 14),
    ("213", "Relativistic energy–momentum relation", "curve", dict(name="hyperbola"), 14),
    ("214", "Equivalence principle", "seal", dict(n=214), 25),
    ("215", "Geodesic equation", "lens", dict(kind="geodesic"), 25),
    ("216", "Einstein field equations", "surface", dict(kind="bowl"), 25),
    ("217", "Schwarzschild solution", "surface", dict(kind="hat"), 25),
    ("218", "Gravitational time dilation", "spacetime", dict(kind="clocks"), 25),
    ("219", "Gravitational waves", "curves", dict(names=("sine", "chirp")), 25),
    ("220", "Friedmann equations", "curve", dict(name="growth"), 14),
    ("221", "Hubble–Lemaître law", "scatter", dict(n=14, seed=3), 25),
    ("222", "Cosmological constant", "curve", dict(name="rise"), 14),
    ("223", "Bekenstein–Hawking entropy", "seal", dict(n=223), 25),
    ("224", "Hawking temperature", "curve", dict(name="decay"), 25),

    ("226", "de Broglie wavelength", "wave", dict(kind="packet"), 14),
    ("227", "Schrödinger equation", "curves", dict(names=("bell", "chirp")), 25),
    ("228", "Born rule", "bars",
     dict(heights=[0.06, 0.22, 0.46, 0.62, 0.46, 0.22, 0.06]), 25),
    ("229", "Superposition principle", "curves",
     dict(names=("sine", "sine", "chirp")), 25),
    ("230", "Heisenberg uncertainty principle", "curves",
     dict(names=("bell", "gauss_tail")), 25),
    ("231", "Canonical commutation relation", "seal", dict(n=231), 25),
    ("232", "Pauli exclusion principle", "graph",
     dict(nodes=[(30, 30), (30, 70), (70, 30), (70, 70)],
          edges=[(0, 1)], arrows=True), 25),
    ("233", "Spin–statistics theorem", "graph",
     dict(nodes=[(24, 40), (46, 40), (58, 62), (80, 62)],
          edges=[(0, 1), (1, 2), (2, 3), (0, 3)], arrows=True), 25),
    ("234", "Dirac equation", "cone", dict(), 14),
    ("235", "Antimatter prediction", "graph",
     dict(nodes=[(50, 50), (26, 26), (74, 74)], edges=[(0, 1), (0, 2), (1, 2)]), 14),
    ("236", "Feynman path integral", "curves",
     dict(names=("sine", "chirp", "flat")), 25),
    ("237", "Bell’s theorem", "graph",
     dict(nodes=[(22, 30), (22, 70), (78, 30), (78, 70)],
          edges=[(0, 2), (0, 3), (1, 2), (1, 3)]), 25),
    ("238", "Yang–Mills theory", "field", dict(kind="swirl"), 25),
    ("239", "Higgs mechanism", "curve", dict(name="quartic_hat"), 25),
    ("240", "Standard Model Lagrangian", "matrix", dict(n=4, marks="full"), 25),

    ("241", "Ideal gas law", "scatter", dict(n=20, seed=5, fit=False), 25),
    ("242", "First law of thermodynamics", "contour", dict(mark="none"), 25),
    ("243", "Second law of thermodynamics", "bars",
     dict(heights=[0.7, 0.6, 0.55, 0.5, 0.42, 0.3]), 25),
    ("244", "Boltzmann entropy", "tri", dict(rows=4), 25),
    ("245", "Partition function", "stack",
     dict(rows=[1.0, 0.72, 0.5, 0.34, 0.22, 0.14]), 25),
    ("246", "Gibbs free energy", "chord_tangent", dict(name="decay"), 25),
    ("247", "Stefan–Boltzmann law", "curve", dict(name="growth"), 14),
    ("248", "Fluctuation–dissipation theorem", "band", dict(name="chirp", width=0.14), 25),
    ("249", "Jarzynski equality", "curves", dict(names=("sigmoid", "log")), 25),
    ("250", "Landauer’s principle", "graph",
     dict(nodes=[(28, 50), (72, 50)], edges=[(0, 1)], arrows=True), 14),
    ("252", "Price equation", "scatter", dict(n=16, seed=9), 25),
    ("253", "Nash equilibrium", "curves",
     dict(names=("sigmoid", "chirp")), 25),
    ("254", "Black–Scholes equation", "band", dict(name="chirp", width=0.18), 25),
    ("255", "Holographic principle", "field", dict(kind="radial"), 25),
    ("256", "AdS/CFT correspondence", "map2", dict(), 25),
]

# What each mark shows. A caption states the figure, never the wonder's title,
# and never a claim the figure does not make.
CAPTIONS = {
    "001": "Each number has a successor; the chain of them runs on without end.",
    "003": "Each place is worth ten times the one to its right.",
    "005": "A number broken into its prime factors, branching until nothing composite is left.",
    "006": "The primes up to a point, and one more built from all of them.",
    "008": "Numbers stepping at a fixed distance along the line.",
    "009": "Numbers stepping by a fixed ratio, crowding towards the end.",
    "012": "Seven places, three of them chosen.",
    "013": "Rows of a proposed list, with the diagonal digits emphasised.",
    "014": "Squares growing by Fibonacci's rule, each the sum of the two before it.",
    "018": "A segment cut in two, with the rectangle its two parts make.",
    "019": "A curve of odd degree, crossing the axis an odd number of times.",
    "020": "A curve made to pass through five given points.",
    "021": "A recurrence drawn as a cobweb: across to the curve, down to the diagonal, again.",
    "022": "The terms of a series, each half the one before.",
    "023": "Three sets, and the region they share.",
    "025": "Source and sink, joined through two middle nodes.",
    "026": "A lattice of divisors, each edge a step down.",
    "027": "A hexagon unchanged by six rotations.",
    "028": "Eight beads in two colours, counted up to rotation.",
    "029": "Three suitors and three partners, each joined once.",
    "030": "Five people, every pair known to the other.",
    "031": "A graph with a few edges removed at random.",
    "032": "Four regions of a map, no two neighbours sharing a colour.",
    "039": "A circle with a hexagon inside it and the radius drawn.",
    "041": "Two angles sharing a side, and the angle they make together.",
    "048": "Two circles of the same radius; the line through their intersections is the construction.",
    "049": "Terms of a sequence closing in on a value.",
    "051": "A function feeding a function: three lines, two arrows.",
    "053": "A curve, its chord, and the tangent parallel to it.",
    "056": "A curve and its inverse, together filling a rectangle.",
    "057": "A grid, and the cell that changes shape when the coordinates change.",
    "058": "Two curves vanishing at the same point, with their slopes there.",
    "059": "Rectangles under a curve, adding up to the area.",
    "060": "The same area cut into horizontal slices.",
    "061": "A sequence of curves held inside one that dominates them.",
    "063": "Two curves whose ratio settles; one of them is the factorial.",
    "065": "The square root of minus one, a quarter turn from one.",
    "069": "A regular pentagon, its vertices the same distance along the circle.",
    "071": "The logarithm's many sheets, stacked as one surface.",
    "072": "Two families of curves crossing at right angles.",
    "073": "A closed contour with no singularity inside it.",
    "074": "A closed contour with one point inside it.",
    "075": "A curve that never leaves its band.",
    "076": "A contour with three marked points inside it.",
    "077": "A contour winding around the point it encloses.",
    "078": "A region with no hole, carried onto a disc.",
    "079": "A function continued past the boundary it was defined on.",
    "080": "The plane with one point removed.",
    "081": "Twelve marks, and the residue that five leaves.",
    "083": "Nine marks; multiplying by two visits them all.",
    "085": "Six marks, and the one the factorial lands on.",
    "086": "Two primes, each pointing at the other.",
    "088": "A continued fraction's convergents, each a step nearer.",
    "089": "Numbers in one residue class, continuing without end.",
    "090": "Each integer's term, and the prime terms it is built from.",
    "091": "The completed zeta function, symmetric about the middle.",
    "092": "The count of primes as a staircase, with the smooth curve it follows.",
    "093": "The zeros drawn where the conjecture puts them, all on one line.",
    "094": "A mark from the entry's number; it claims nothing about the theorem.",
    "095": "A mark from the entry's number; it claims nothing about the theorem.",
    "096": "A Young diagram: a number's partitions stacked into rows.",
    "097": "A matrix reduced to its upper triangle.",
    "098": "Two basis vectors, and a third written as their combination.",
    "099": "A mark from the entry's number; it claims nothing about the theorem.",
    "100": "A mark from the entry's number; it claims nothing about the theorem.",
    "101": "Two constraint lines crossing at the optimum.",
    "102": "A vector carried by a map into a multiple of itself.",
    "103": "An ellipse: the shape a symmetric matrix makes of a circle.",
    "104": "A vector, its projection, and the part perpendicular to it.",
    "105": "A matrix split into a lower triangle and an upper one.",
    "106": "A mark from the entry's number; it claims nothing about the theorem.",
    "107": "A mark from the entry's number; it claims nothing about the theorem.",
    "108": "A circle carried onto an ellipse: a matrix turning one into the other.",
    "109": "A cloud of points and the axis most of it lies along.",
    "110": "A mark from the entry's number; it claims nothing about the theorem.",
    "111": "A matrix with its diagonal marked.",
    "112": "Three states, each passing into the next.",
    "113": "Three elements, closed under the operation, with one inverse returning.",
    "114": "A subgroup and its cosets: six marks in three pairs.",
    "115": "A mark from the entry's number; it claims nothing about the theorem.",
    "116": "An orbit, and the points that fix one of its members.",
    "117": "Nine elements sorted into orbits of unequal size.",
    "118": "Twelve marks, grouped in fours.",
    "119": "A mark from the entry's number; it claims nothing about the theorem.",
    "120": "Eight marks, identified in pairs.",
    "121": "A mark from the entry's number; it claims nothing about the theorem.",
    "122": "A finite field of nine elements.",
    "123": "Two cyclic factors, four by two.",
    "124": "A mark from the entry's number; it claims nothing about the theorem.",
    "125": "A mark from the entry's number; it claims nothing about the theorem.",
    "126": "A matrix acting on a space.",
    "127": "A mark from the entry's number; it claims nothing about the theorem.",
    "129": "A cube's vertices and edges, counted.",
    "130": "A saddle: curved in two directions at once.",
    "131": "A bowl, whose curvature adds up to its boundary.",
    "132": "A simple closed curve, and the two sides of it.",
    "133": "Arrows pointing inward, all of them meeting.",
    "134": "A circle, and one pair of opposite points.",
    "135": "A sphere's worth of arrows, and the place they cannot lie flat.",
    "136": "A region, with a smaller region lying wholly inside it.",
    "137": "One point, and a loop that starts and ends there.",
    "138": "A triangle of points, a chain closing on itself.",
    "139": "A chain and its dual: arrows pairing edges with faces.",
    "140": "A contour with a chain inside it, paired edge by edge.",
    "141": "A boundary with its interior marked.",
    "142": "A trefoil, drawn as one continuous curve.",
    "143": "A closed surface with a handle through it.",
    "144": "One bump, flattened in three stages.",
    "145": "Three outcomes, their probabilities adding to one.",
    "148": "A first expectation, then a second conditioned on it.",
    "149": "Chances rising and falling in a row: the binomial distribution.",
    "150": "Chances skewed to the left, long in the tail.",
    "152": "A running average settling onto its limit.",
    "153": "Sums of many small parts, piling up into a bell.",
    "154": "Three states, with arrows between them.",
    "157": "Three points and the line fitted to them.",
    "158": "A distribution inside the band its variance allows.",
    "159": "A tail, and the bound that sits above it.",
    "160": "A peak sharpened: more information, a narrower estimate.",
    "161": "Entropy over a coin's bias: zero at both ends, largest in the middle.",
    "162": "Two variables and the information they share.",
    "163": "One distribution and another, and the distance between them.",
    "164": "The code tree: shorter paths for likelier symbols.",
    "165": "A channel, its noise, and the rate it can carry.",
    "166": "A wave and the samples that reconstruct it.",
    "167": "A wave and its first harmonic.",
    "168": "A codeword of seven bits, the ones filled.",
    "169": "Eight inputs, paired and re-paired.",
    "170": "A tape divided into cells, with a head over one of them.",
    "171": "Two machines, each able to do the other's work.",
    "172": "A procedure applied to its own description.",
    "173": "A mark from the entry's number; it claims nothing about the theorem.",
    "174": "A mark from the entry's number; it claims nothing about the theorem.",
    "175": "A mark from the entry's number; it claims nothing about the theorem.",
    "176": "One set inside another.",
    "177": "Many solutions through a single point.",
    "178": "A decay, and the transform that reads it.",
    "179": "Standing waves, each with one more node than the last.",
    "180": "A pulse, and the response it leaves behind.",
    "181": "A bowl: the solution of Laplace's equation in a domain.",
    "182": "A bump: a source, and the field it makes.",
    "183": "Heat spreading: a peak flattening out.",
    "184": "A travelling wave.",
    "185": "Streamlines, bending.",
    "186": "Two states and the pattern along the boundary between them.",
    "187": "Points scattered by a map that never settles.",
    "189": "Two paths that start together and part.",
    "190": "Each period splitting in two.",
    "192": "Nested closed curves, distorted but intact.",
    "193": "A body, a force, and the acceleration it gives.",
    "194": "Two masses, and the lines that join them.",
    "196": "A well, and the motion inside it.",
    "197": "Two bodies before and after.",
    "198": "A circle, and the speed tangent to it.",
    "199": "Two paths between the same endpoints; one is the extremal.",
    "200": "The curve for which the action is stationary.",
    "201": "A mark from the entry's number; it claims nothing about the theorem.",
    "202": "A shape unchanged by half a turn.",
    "203": "Two waves, each the source of the other.",
    "204": "A closed surface, with the field crossing it.",
    "205": "A loop, and the field changing through it.",
    "206": "A charge turned aside.",
    "207": "A narrowing pipe, and the streamlines through it.",
    "208": "Flow that starts smooth and ends in eddies.",
    "209": "Two frames, each tilted against the other.",
    "210": "A light cone: the reach of one event.",
    "211": "Two worldlines, their ticks spaced differently.",
    "212": "Mass on one side, energy on the other.",
    "213": "A hyperbola: energy and momentum, with the mass fixed.",
    "214": "A mark from the entry's number; it claims nothing about the theorem.",
    "215": "Two great circles meeting on a sphere.",
    "216": "A curved surface: matter telling it how to bend.",
    "217": "A funnel: the geometry around a mass.",
    "218": "Two clocks at different heights, running at different rates.",
    "219": "A wave crossing space, stretching it two ways.",
    "220": "A scale factor rising without bound.",
    "221": "Distance against recession; the slope is the constant.",
    "222": "A flat line with a small push upward.",
    "223": "A mark from the entry's number; it claims nothing about the theorem.",
    "224": "A horizon, and what it radiates.",
    "226": "A wavelength, and the momentum it carries.",
    "227": "A wavefunction and its squared modulus.",
    "228": "Chances across a row of outcomes.",
    "229": "Two waves and the sum they make.",
    "230": "Two widths of one curve: narrowing one widens the other.",
    "231": "A mark from the entry's number; it claims nothing about the theorem.",
    "232": "Two states; no two alike may share one.",
    "233": "Two particles exchanged, and the loop that records it.",
    "234": "A cone: positive and negative energy meeting.",
    "235": "One particle and its mirror.",
    "236": "Every path between two points, all counted.",
    "237": "Two observers and four correlations.",
    "238": "A field that does not commute with itself.",
    "239": "A hat: the lowest point is not at the centre.",
    "240": "A table of fields and their couplings.",
    "241": "Particles in a box, wandering.",
    "242": "A cycle: heat in, work out, and back again.",
    "243": "Order giving way: the bars flattening.",
    "244": "A number partitioned: the rows of its diagram.",
    "245": "Energy levels, each less occupied than the one below.",
    "246": "A curve and its tangent where nothing changes.",
    "247": "Energy rising with the fourth power of temperature.",
    "248": "A noisy path, held near its equilibrium.",
    "249": "Two protocols, one fast and one slow, meeting at the same work.",
    "250": "Two states erased into one.",
    "252": "A population and a trait, with the trend across it.",
    "253": "Two best responses crossing at the equilibrium.",
    "254": "A price wandering inside the band its volatility sets.",
    "255": "The boundary, and the bulk inside it.",
    "256": "A region and its boundary, each describing the other.",
}


def main() -> int:
    all_marks = list(P.MARKS)
    for ident, title, fam, params, floor in SPEC:
        if ident in OVERRIDES:
            fam, params = OVERRIDES[ident]
        all_marks.append((ident, title, fam, floor, FAMILIES[fam](**params)))
    if len(all_marks) != 256 or len({m[0] for m in all_marks}) != 256:
        raise SystemExit(f"expected 256 distinct wonders, got {len(all_marks)}")

    masters = ROOT / "design" / "plates"
    masters.mkdir(parents=True, exist_ok=True)

    cards = []
    for ident, title, _fam, _floor, kind in sorted(all_marks):
        (masters / f"{ident}.svg").write_text(
            P.svg(kind, "full", 40, title, ident), encoding="utf-8", newline="\n")
        (masters / f"{ident}-small.svg").write_text(
            P.svg(kind, "reduced", 14, title, ident), encoding="utf-8", newline="\n")
        cards.append(f'<figure><div class="a">{P.svg(kind, "full", 40, title, ident)}</div>'
                     f'<figcaption>{ident}</figcaption></figure>')

    missing = [m[0] for m in all_marks if m[0] not in CAPTIONS]
    if missing:
        import yaml
        cap_path_existing = ROOT / "design" / "plate-captions.yaml"
        existing = yaml.safe_load(cap_path_existing.read_text(encoding="utf-8")) or {}
        for k, v in existing.items():
            CAPTIONS.setdefault(str(k).zfill(3), v)
        missing = [m[0] for m in all_marks if m[0] not in CAPTIONS]
    if missing:
        raise SystemExit(f"no caption for {len(missing)} marks: {missing[:8]}")

    sheet = ROOT / "build" / "fit" / "all.html"
    sheet.parent.mkdir(parents=True, exist_ok=True)
    sheet.write_text(
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>256 marks</title>"
        "<style>*{box-sizing:border-box}body{margin:0;background:transparent;color:var(--foreground);"
        "font-family:inherit}h2{font-size:15px;margin:0 0 2px}p.sub{margin:0 0 12px;font-size:12.5px;"
        "color:var(--muted-foreground);max-width:70ch;line-height:1.45}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}"
        "figure{margin:0;border:1px solid var(--border);border-radius:4px;padding:4px;"
        "display:flex;flex-direction:column;align-items:center}"
        ".a svg{width:100%;height:auto;display:block;color:#111}"
        "figcaption{font-size:9px;color:var(--muted-foreground);margin-top:3px;"
        "font-variant-numeric:tabular-nums}</style></head><body>"
        "<h2>256 marks at 40 mm</h2><p class='sub'>Each row is the wonder's number; each mark is "
        "the object the wonder names, or a seal that claims nothing.</p>"
        "<div class='grid'>" + "".join(cards) + "</div></body></html>",
        encoding="utf-8")

    manifest = ["# The image programme: one mark per wonder, and the smallest width",
                "# at which it still reads. Written by tools/wonders/plate_all.py.",
                "defaults:", "  min_mm: 25", "  status: undrawn", "marks:"]
    for ident, _title, fam, floor, _kind in sorted(all_marks):
        manifest.append(
            '  "' + ident + '": {family: ' + fam + ', min_mm: ' + str(floor) +
            ', form: ' + ('reduced' if floor <= 14 else 'full') +
            ', status: ' + ('weak' if ident in P.WEAK else 'drawn') + '}')
    (ROOT / "design" / "plates.yaml").write_text("\n".join(manifest) + "\n", encoding="utf-8")

    cap_path = ROOT / "design" / "plate-captions.yaml"
    head_text = ("# Captions for the marks in design/plates/.\n#\n"
                 "# A caption states what the figure shows, not that it is a figure, and not what\n"
                 "# the wonder is called. A mark without a caption is not placed on a page.\n#\n"
                 "# Authored per entry, never generated.\n\n")
    cap_path.write_text(head_text + "\n".join(
        f'"{k}": "{CAPTIONS[k]}"' for k in sorted(CAPTIONS)) + "\n", encoding="utf-8")

    print(f"{sheet.relative_to(ROOT)} — 256 marks at 40 mm")
    print(f"design/plates.yaml — 256 marks, {sum(1 for m in all_marks if m[3] <= 14)} at 14 mm")
    print(f"design/plate-captions.yaml — {len(CAPTIONS)} captions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


