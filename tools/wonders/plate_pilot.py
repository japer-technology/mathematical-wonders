"""A pilot of twelve marks: the drawing brief tested before any engine is built.

Each mark is the entry's own object, drawn in one ink inside a 100 × 100 field,
with a *reduced* variant for 14 mm — fewer features, slightly heavier stroke — so
the ladder can be judged rather than assumed.

    python tools/wonders/plate_pilot.py

Writes build/fit/pilot/NNN-<size>.svg and build/fit/pilot.html.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "fit" / "pilot"
SHEET = ROOT / "build" / "fit" / "pilot.html"

SIZES = [("40", 40), ("25", 25), ("14", 14)]

# One ink, and always the same weight on paper: 0.30 mm, a little heavier when
# reduced so an extra-thin line does not disappear at 14 mm.
STROKE_MM = {"full": 0.30, "reduced": 0.34}


# --- drawing primitives -----------------------------------------------------

def _stroke(w):
    """An optional stroke-width attribute, or nothing at all.

    Never interpolate a bare `None` into markup: it produces `fill="none"None`,
    which the HTML parser tolerates and every XML parser rejects.
    """
    return "" if w is None else f' stroke-width="{w}"'


def line(x1, y1, x2, y2, w=None):
    return (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"'
            f'{_stroke(w)}/>')


def poly(points, closed=True, w=None, fill="none"):
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    tag = "polygon" if closed else "polyline"
    return f'<{tag} points="{d}" fill="{fill}"{_stroke(w)}/>'


def circle(cx, cy, r, w=None, fill="none"):
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"{_stroke(w)}/>'


SIZE_MM = 40.0          # set by svg() before a mark is drawn

# Marks that read but are not yet identifiable: they pass legibility and fail the
# guess test. Queued for redrawing rather than accepted.
WEAK = set()

# x, y, width, height of the ink inside the 100 × 100 field. Anything not listed
# is taken to fill the field.
BOUNDS = {
    "067": (10.0, 26.0, 80.0, 44.0),
    "034": (4.0, 12.0, 92.0, 80.0),
    "036": (14.0, 22.0, 72.0, 58.0),
    "037": (14.0, 14.0, 74.0, 74.0),
    "040": (12.0, 12.0, 76.0, 76.0),
    "042": (8.0, 8.0, 84.0, 84.0),
    "054": (8.0, 12.0, 84.0, 76.0),
    "055": (6.0, 12.0, 88.0, 84.0),
    "068": (14.0, 18.0, 82.0, 60.0),
    "082": (10.0, 10.0, 80.0, 80.0),
    "147": (12.0, 32.0, 76.0, 36.0),
    "007": (18.0, 18.0, 64.0, 64.0),
    "010": (12.0, 12.0, 76.0, 76.0),
    "015": (8.0, 20.0, 84.0, 52.0),
    "024": (10.0, 10.0, 80.0, 80.0),
    "151": (8.0, 24.0, 84.0, 64.0),
    "155": (10.0, 10.0, 80.0, 80.0),
    "156": (10.0, 10.0, 80.0, 80.0),
    "188": (10.0, 10.0, 80.0, 80.0),
    "191": (10.0, 20.0, 80.0, 60.0),
    "195": (8.0, 22.0, 84.0, 56.0),
    "225": (8.0, 22.0, 84.0, 66.0),
    "251": (10.0, 12.0, 80.0, 76.0),
}


def dot(cx, cy, r, opacity=1.0):
    # r is given in 40 mm units; convert so the dot is the same size on paper at
    # every trim, and lighten it so it reads as a point rather than a blob.
    rr = r * 0.60 * 40.0 / SIZE_MM
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" fill="currentColor" '
            f'stroke="none" opacity="{opacity}"/>')


def arc(cx, cy, r, a0, a1, w=None):
    """Anticlockwise arc in screen coordinates, angles in radians."""
    x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    large = 1 if abs(a1 - a0) > math.pi else 0
    sweep = 0  # anticlockwise on screen
    rr = r * 1.002
    return (f'<path d="M {x0:.2f} {y0:.2f} A {rr:.2f} {rr:.2f} 0 {large} {sweep} '
            f'{x1:.2f} {y1:.2f}" fill="none"{_stroke(w)}/>')


# --- the twelve -------------------------------------------------------------

def roots_of_unity(detail):
    n, r = 8, 40
    pts = [(50 + r * math.cos(2 * math.pi * k / n - math.pi / 2),
            50 + r * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]
    if detail == "full":
        out = [circle(50, 50, r), poly(pts), line(50, 50, 50, 10)]
        out += [dot(x, y, 3.2) for x, y in pts]
        return out
    # At 14 mm the circle and the polygon are the same shape; keep the vertices.
    out = [poly(pts)]
    out += [dot(x, y, 4.6) for x, y in pts[::2]]
    return out


def euler_identity(detail):
    # Half the unit circle, and the straight way between the same two points:
    # one turn of pi carries 1 onto -1.
    # Centred in the field: ink in the top half of a box leaves a false gap
    # between the mark and its caption.
    out = [arc(50, 68, 40, 0.0, math.pi), line(10, 68, 90, 68)]
    out += [dot(90, 68, 4.2), dot(10, 68, 4.2)]
    return out


def harmonic(detail):
    # Partial sums of 1/n against a threshold they must eventually pass: the
    # claim is divergence, so the drawing must cross a line, not approach one.
    steps = 40
    sums, total = [], 0.0
    for n in range(1, steps + 1):
        total += 1.0 / n
        sums.append(total)
    top = max(sums)
    out = []
    threshold = top * 0.62
    out.append(line(8, 88 - 76 * threshold / top, 92, 88 - 76 * threshold / top))
    pts = [(8 + 84 * i / steps, 88 - 76 * v / top) for i, v in enumerate(sums)]
    out.append(poly(pts, closed=False))
    cross = next((q for q in pts if q[1] <= 88 - 76 * threshold / top), None)
    if cross:
        out.append(dot(cross[0], cross[1], 4.0))
    return out


def pythagoras(detail):
    # 3-4-5, right angle at A, with a square on each side built outward.
    A, B, C = (30.0, 70.0), (48.0, 70.0), (30.0, 46.0)
    out = [poly([A, B, C])]
    out.append(poly([A, B, (B[0], B[1] + 18), (A[0], A[1] + 18)]))          # on AB, below
    out.append(poly([A, C, (C[0] - 24, C[1]), (A[0] - 24, A[1])]))          # on AC, left
    d = math.hypot(B[0] - C[0], B[1] - C[1])
    nx, ny = (B[1] - C[1]) / d, -(B[0] - C[0]) / d                           # outward normal
    P = (B[0] + nx * d, B[1] + ny * d)
    Q = (C[0] + nx * d, C[1] + ny * d)
    out.append(poly([C, B, P, Q]))                                           # on BC, up-right
    if detail == "full":
        out.append(poly([(30, 64), (36, 64), (36, 70)], closed=False))
    return out


def euler_line(detail):
    A, B, C = (14.0, 84.0), (88.0, 76.0), (56.0, 14.0)
    cx = ((A[0] ** 2 + A[1] ** 2) * (B[1] - C[1]) + (B[0] ** 2 + B[1] ** 2) * (C[1] - A[1])
          + (C[0] ** 2 + C[1] ** 2) * (A[1] - B[1]))
    cy = ((A[0] ** 2 + A[1] ** 2) * (C[0] - B[0]) + (B[0] ** 2 + B[1] ** 2) * (A[0] - C[0])
          + (C[0] ** 2 + C[1] ** 2) * (B[0] - A[0]))
    den = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
    O = (cx / den, cy / den)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    H = (3 * G[0] - 2 * O[0], 3 * G[1] - 2 * O[1])
    # the line, extended past the triangle
    dx, dy = H[0] - O[0], H[1] - O[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    out = [line(O[0] - ux * 14, O[1] - uy * 14, H[0] + ux * 14, H[1] + uy * 14)]
    out.append(poly([A, B, C]))
    if detail == "full":
        out += [dot(*O, 3.2), dot(*G, 3.2), dot(*H, 3.2)]
    else:
        out += [dot(*G, 4.2)]
    return out


def pick(detail):
    # A lattice polygon, and only the lattice points that matter: the interior
    # ones inside, the boundary ones on the edge. A full background grid is the
    # fastest way to turn a figure into a texture.
    verts = [(2, 2), (8, 1), (9, 6), (5, 9), (1, 6)]
    scale, off = 9.0, 4.0
    toxy = lambda p: (off + p[0] * scale, 96 - off - p[1] * scale)
    out = [poly([toxy(v) for v in verts])]
    for i in range(10):
        for j in range(10):
            point = (i, j)
            if on_edge(point, verts):
                if detail == "full":
                    out.append(dot(*toxy(point), 2.2))
            elif point_in_polygon(point, verts):
                out.append(dot(*toxy(point), 2.7 if detail == "full" else 4.0))
    return out


def point_in_polygon(p, verts):
    x, y = p
    inside = False
    j = len(verts) - 1
    for i in range(len(verts)):
        xi, yi = verts[i]
        xj, yj = verts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def on_edge(p, verts):
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    j = len(verts) - 1
    for i in range(len(verts)):
        a, b = verts[j], verts[i]
        if cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) \
                and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]):
            return True
        j = i
    return False


def euclid(detail):
    # 89 × 55 cut into the largest square at each step: 55, 34, 21, 13, 8, 5, 3, 2, 1, 1.
    W, H = 89.0, 55.0
    scale = 92.0 / W
    left, top = 4.0, (100 - H * scale) / 2
    out = []
    x, y, w, h = 0.0, 0.0, W, H
    while w > 0.5 and h > 0.5:
        side = min(w, h)
        if detail == "full" or side >= 5:
            out.append(f'<rect x="{left + x*scale:.2f}" y="{top + y*scale:.2f}" '
                       f'width="{side*scale:.2f}" height="{side*scale:.2f}" fill="none"/>')
        if w >= h:
            x += side; w -= side
        else:
            y += side; h -= side
    return out


def pigeonhole(detail):
    out = []
    for k in range(3):
        x = 8 + k * 29
        out.append(f'<rect x="{x}" y="18" width="26" height="64" fill="none"/>')
    slots = [(21, 35), (50, 30), (50, 62), (79, 48)]
    for (x, y) in slots:
        out.append(dot(x, y, 5.4))
    if detail == "full":
        out.append(dot(79, 70, 5.4, 0.35))
    return out


def crt(detail):
    # Five residues modulo five, three modulo three: the walk is one diagonal that
    # wraps, so it is drawn as short runs rather than one long chorded line.
    cols, rows, cell = 5, 3, 15.0
    x0, y0 = (100 - cols * cell) / 2, (100 - rows * cell) / 2
    out = []
    for r in range(rows):
        for c in range(cols):
            out.append(f'<rect x="{x0 + c*cell:.2f}" y="{y0 + r*cell:.2f}" '
                       f'width="{cell}" height="{cell}" fill="none"/>')
    runs, current = [], []
    for n in range(15):
        c, r = n % 5, n % 3
        point = (x0 + c * cell + cell / 2, y0 + r * cell + cell / 2)
        if current:
            pc, pr, _ = current[-1]
            if (c - pc, r - pr) != (1, 1):
                runs.append(current); current = []
        current.append((c, r, point))
    if current:
        runs.append(current)
    for run in runs:
        if len(run) > 1:
            out.append(poly([p for _, _, p in run], closed=False))
    step = 1 if detail == "full" else 3
    out += [dot(p[0], p[1], 2.4 if detail == "full" else 3.4)
            for run in runs for _, _, p in run[::step]]
    return out


def bayes(detail):
    cols, rows, cell = 10, 10, 8.4
    x0, y0 = (100 - cols * cell) / 2, (100 - rows * cell) / 2
    out = []
    if detail == "full":
        for r in range(rows):
            for c in range(cols):
                out.append(f'<rect x="{x0 + c*cell:.2f}" y="{y0 + r*cell:.2f}" '
                           f'width="{cell}" height="{cell}" fill="none"/>')
    filled = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)]
    for (c, r) in filled:
        out.append(f'<rect x="{x0 + c*cell:.2f}" y="{y0 + r*cell:.2f}" width="{cell}" '
                   f'height="{cell}" fill="currentColor" stroke="none"/>')
    return out


def induction(detail):
    out, pts = [], []
    for k in range(5):
        pts.append((12 + k * 19, 78 - k * 15))
    out.append(poly(pts, closed=False))
    out += [dot(x, y, 4.6) for x, y in pts]
    if detail == "full":
        out.append(line(pts[-1][0], pts[-1][1], pts[-1][0] + 8, pts[-1][1] - 6.3))
    return out


def seal(detail, ident="128"):
    n = 9 if detail == "full" else 7
    step = 4 if detail == "full" else 2
    r = 40
    pts = [(50 + r * math.cos(2 * math.pi * k / n - math.pi / 2),
            50 + r * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]
    star = [pts[(k * step) % n] for k in range(n)] + [pts[0]]
    out = [circle(50, 50, r), poly(star, closed=False)]
    if detail == "full":
        out.append(circle(50, 50, 14))
    return out



# --- second batch: the families that passed --------------------------------

def law_of_sines(detail):
    pts = [(50 + 38 * math.cos(a), 50 - 38 * math.sin(a))
           for a in (math.radians(102), math.radians(218), math.radians(340))]
    out = [circle(50, 50, 38), poly(pts)]
    if detail == "full":
        out += [dot(x, y, 3.2) for x, y in pts]
        out.append(line(50, 50, pts[0][0], pts[0][1]))
    return out


def ceva(detail):
    A, B, C = (10.0, 86.0), (90.0, 80.0), (48.0, 10.0)
    P = (50.0, 56.0)
    SIDES = {"A": (B, C), "B": (C, A), "C": (A, B)}

    def meet(V, key):
        dx, dy = P[0] - V[0], P[1] - V[1]
        (x1, y1), (x2, y2) = SIDES[key]
        den = dx * (y2 - y1) - dy * (x2 - x1)
        if abs(den) < 1e-9:
            return V
        t2 = -((V[0] - x1) * dy - (V[1] - y1) * dx) / den
        return (x1 + t2 * (x2 - x1), y1 + t2 * (y2 - y1))

    out = [poly([A, B, C])]
    for name, V in (("A", A), ("B", B), ("C", C)):
        out.append(line(V[0], V[1], *meet(V, name)))
    if detail == "full":
        out.append(dot(*P, 3.4))
    return out


def menelaus(detail):
    A, B, C = (16.0, 84.0), (88.0, 76.0), (54.0, 12.0)
    out = [poly([A, B, C])]
    for P, Q in ((A, B), (B, C), (C, A)):
        d = math.hypot(Q[0] - P[0], Q[1] - P[1])
        ux, uy = (Q[0] - P[0]) / d, (Q[1] - P[1]) / d
        out.append(line(P[0] - ux * 9, P[1] - uy * 9, Q[0] + ux * 9, Q[1] + uy * 9))
    out.append(line(4, 30, 96, 62))
    return out


def descartes(detail):
    centres = [(0.0, 0.0), (2.0, 0.0), (1.0, math.sqrt(3))]
    inner = 2 / math.sqrt(3) - 1
    scale = 86.0 / 4.0
    ox, oy = 50 - 1.0 * scale, 44

    def C_(q):
        return (ox + q[0] * scale, oy + q[1] * scale)

    out = [circle(*C_(c), scale) for c in centres]
    cx = sum(c[0] for c in centres) / 3
    cy = sum(c[1] for c in centres) / 3
    out.append(circle(*C_((cx, cy)), inner * scale))
    if detail == "full":
        out += [dot(*C_(c), 2.6) for c in centres]
    return out


def archimedes(detail):
    out = [circle(50, 50, 34)]
    inner = [(50 + 34 * math.cos(math.pi / 4 + k * math.pi / 2),
              50 + 34 * math.sin(math.pi / 4 + k * math.pi / 2)) for k in range(4)]
    out.append(poly(inner))
    out.append('<rect x="16" y="16" width="68" height="68" fill="none"/>')
    return out


def quadratic(detail):
    out = [line(4, 62, 96, 62)]
    pts = []
    for i in range(81):
        x = 10 + i
        y = 62 - ((x - 50) ** 2) / 62 + 34
        pts.append((x, y))
    out.append(poly(pts, closed=False))
    r1 = 50 - math.sqrt(34 * 62)
    r2 = 50 + math.sqrt(34 * 62)
    # Two dots on the axis read as eyes under the curve; mark the roots with
    # ticks instead, and keep the axis of symmetry.
    out += [line(r1, 58, r1, 66), line(r2, 58, r2, 66)]
    out.append(line(50, 62, 50, 26))
    return out


def complex_spiral(detail):
    pts = []
    for i in range(220):
        t = i / 219 * 4 * math.pi
        r = 3.2 * math.exp(0.20 * t)
        pts.append((50 + r * math.cos(t) * 0.92, 50 - r * math.sin(t) * 0.92))
    out = [poly(pts, closed=False)]
    if detail == "full":
        out.append(circle(50, 50, 2.2))
    return out


def ftc(detail):
    def f(x):
        return 34 + 22 * math.sin((x - 12) / 76 * 3.1)

    pts = [(x, 100 - f(x)) for x in range(10, 92)]
    area = [(10, 88)] + pts + [(91, 88)]
    out = ['<polygon points="' + " ".join(f"{x},{y:.1f}" for x, y in area) + '" '
           'fill="currentColor" opacity="0.14" stroke="none"/>',
           poly(pts, closed=False), line(6, 88, 94, 88)]
    out.append(line(58, 88, 58, 100 - f(58)))
    if detail == "full":
        out.append(line(10, 88, 10, 100 - f(10)))
    return out


def derivative(detail):
    def f(x):
        return 30 + 0.0075 * (x - 30) ** 2

    pts = [(x, 100 - f(x)) for x in range(12, 94)]
    x0 = 66.0
    slope = 0.015 * (x0 - 30)
    tang = [(x0 - 34, 100 - (f(x0) - slope * 34)), (x0 + 26, 100 - (f(x0) + slope * 26))]
    out = [poly(pts, closed=False), poly(tang, closed=False),
           dot(x0, 100 - f(x0), 3.6), dot(34, 100 - f(34), 3.6)]
    return out


def pell(detail):
    pts = []
    for i in range(121):
        y = -3.2 + 6.4 * i / 120
        x = math.sqrt(1 + 2 * y * y)
        pts.append((50 + x * 11, 50 - y * 11))
    out = [poly(pts, closed=False), line(50, 6, 50, 94)]
    for (x, y) in ((1, 0), (3, 2), (3, -2)):
        out.append(dot(50 + x * 11, 50 - y * 11, 3.6))
    return out


def gamma(detail):
    pts = []
    for i in range(1, 160):
        x = 0.14 + i * 0.032
        y = math.gamma(x)
        if y > 12:
            continue
        pts.append((x * 17.5, 100 - y * 7.6))
    out = [poly(pts, closed=False), line(2, 94, 96, 94), line(2, 6, 2, 94)]
    if detail == "full":
        out.append(line(7, 94, 7, 8))
    return out


def basel(detail):
    total, sums = 0.0, []
    for n in range(1, 13):
        total += 1.0 / (n * n)
        sums.append(total)
    limit = math.pi ** 2 / 6
    y0, ytop = 92, 14
    y_limit = y0 - (y0 - ytop) * (limit / limit)
    out = [line(8, y_limit, 94, y_limit)]
    for i, value in enumerate(sums):
        xa = 8 + 86 * i / 12
        xb = 8 + 86 * (i + 1) / 12
        y = y0 - (y0 - ytop) * value / limit
        out.append(line(xa, y, xb, y))
        if i < len(sums) - 1:
            y2 = y0 - (y0 - ytop) * sums[i + 1] / limit
            out.append(line(xb, y, xb, y2))
    return out



# --- third batch: construction and rendering -------------------------------

def bez(points, w=None):
    """A quadratic curve through the given control points."""
    d = f"M {points[0][0]:.2f} {points[0][1]:.2f}"
    for i in range(1, len(points) - 1, 2):
        c = points[i]
        e = points[i + 1]
        d += f" Q {c[0]:.2f} {c[1]:.2f} {e[0]:.2f} {e[1]:.2f}"
    return f'<path d="{d}" fill="none"{_stroke(w)}/>'


def law_of_cosines(detail):
    A, B, C = (14.0, 80.0), (86.0, 80.0), (38.0, 22.0)
    F = (C[0], 80.0)
    out = [poly([A, B, C]), line(C[0], C[1], F[0], F[1])]
    out.append(poly([(F[0], F[1] - 5), (F[0] + 5, F[1] - 5), (F[0] + 5, F[1])], closed=False))
    if detail == "full":
        out.append(line(F[0], F[1] + 4, F[0], F[1] + 9))
    return out


def heron(detail):
    A, B, C = (20.0, 84.0), (86.0, 74.0), (48.0, 20.0)
    a = math.dist(B, C)
    b = math.dist(C, A)
    c = math.dist(A, B)
    per = a + b + c
    I = ((a * A[0] + b * B[0] + c * C[0]) / per, (a * A[1] + b * B[1] + c * C[1]) / per)
    area = abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])) / 2
    r = 2 * area / per
    out = [poly([A, B, C]), circle(*I, r)]
    for P, Q in ((A, B), (B, C), (C, A)):
        d = math.dist(P, Q)
        ux, uy = (Q[0] - P[0]) / d, (Q[1] - P[1]) / d
        t = (I[0] - P[0]) * ux + (I[1] - P[1]) * uy
        out.append(dot(P[0] + ux * t, P[1] + uy * t, 3.0))
    if detail == "full":
        out.append(dot(*I, 2.6))
    return out


def pythagorean_identity(detail):
    r, ang = 38.0, math.radians(38)
    P = (50 + r * math.cos(ang), 50 - r * math.sin(ang))
    foot = (P[0], 50.0)
    out = [circle(50, 50, r), line(50, 50, P[0], P[1]),
           line(P[0], P[1], foot[0], foot[1]), line(foot[0], foot[1], 50, 50)]
    out.append(poly([(foot[0] - 5, foot[1]), (foot[0] - 5, foot[1] - 5), (foot[0], foot[1] - 5)],
                    closed=False))
    if detail == "full":
        out.append(dot(*P, 3.6))
    return out


def spherical_law(detail):
    pts = [(50 + 30 * math.cos(a), 50 - 30 * math.sin(a))
           for a in (math.radians(90), math.radians(212), math.radians(328))]
    out = [circle(50, 50, 42)]
    for i in range(3):
        a, b = pts[i], pts[(i + 1) % 3]
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        dx, dy = mid[0] - 50, mid[1] - 50
        n = math.hypot(dx, dy) or 1
        ctrl = (mid[0] + dx / n * 16, mid[1] + dy / n * 16)
        out.append(bez([a, ctrl, b]))
    if detail == "full":
        out += [dot(x, y, 3.0) for x, y in pts]
    return out


def parallel_postulate(detail):
    out = [line(4, 32, 96, 32), line(4, 68, 96, 68), line(24, 88, 76, 12)]
    if detail == "full":
        out.append(arc(53.2, 32, 9, math.radians(68), math.pi))
        out.append(arc(46.8, 68, 9, 0, math.radians(112)))
    return out


def taylor(detail):
    def mapped(x):
        return 8 + (x + 3.3) / 6.6 * 84

    exact, cubic = [], []
    for i in range(161):
        x = -3.3 + 6.6 * i / 160
        exact.append((mapped(x), 50 - 34 * math.sin(x)))
        approx = x - x ** 3 / 6
        cubic.append((mapped(x), 50 - 34 * max(-1.6, min(1.6, approx))))
    out = [poly(exact, closed=False), poly(cubic, closed=False)]
    out.append(dot(mapped(0.0), 50.0, 4.2))
    if detail == "full":
        out.append(line(8, 50, 92, 50))
    return out


def newton(detail):
    def f(x):
        return (x - 50) ** 2 / 90 + 18

    pts = [(x, 96 - f(x)) for x in range(10, 93)]
    out = [poly(pts, closed=False), line(6, 96, 94, 96)]

    def tangent(x0, x1):
        slope = 2 * (x0 - 50) / 90
        y0 = 96 - f(x0)
        y1 = y0 + slope * (x1 - x0)
        return line(x0, y0, x1, y1)

    out.append(tangent(22, 74))
    out.append(tangent(74, 58))
    out += [dot(74, 96, 4.2), dot(58, 96, 4.2)]
    if detail == "full":
        out.append(dot(22, 96 - f(22), 3.6))
    return out


def polar(detail):
    O = (20.0, 76.0)
    P = (20 + 68 * math.cos(math.radians(32)), 76 - 68 * math.sin(math.radians(32)))
    out = [line(O[0], O[1], 94, O[1]), line(O[0], O[1], P[0], P[1])]
    out.append(arc(O[0], O[1], 18, 0, math.radians(32)))
    out += [dot(*O, 3.4), dot(P[0], P[1], 4.2)]
    if detail == "full":
        out.append(line(P[0], P[1], P[0], O[1]))
    return out


def fermat_little(detail):
    n, step, r = 7, 3, 40
    pts = [(50 + r * math.cos(2 * math.pi * k / n - math.pi / 2),
            50 + r * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]
    star = [pts[(k * step) % n] for k in range(n)] + [pts[0]]
    out = [circle(50, 50, r), poly(star, closed=False)]
    out += [dot(x, y, 3.4) for x, y in pts]
    return out


def total_probability(detail):
    x0, x1, y0, y1 = 12.0, 88.0, 32.0, 68.0
    out = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none"/>']
    for cut in (38.0, 62.0):
        out.append(line(cut, y0, cut, y1))
    out.append(f'<rect x="38" y="44" width="24" height="12" fill="currentColor" '
               f'opacity="0.22" stroke="none"/>')
    if detail == "full":
        out.append(line(38, 44, 62, 44))
        out.append(line(38, 56, 62, 56))
    return out



# --- fourth batch: foundations, probability, physics -----------------------

def arcpts(cx, cy, r, a0, a1, n=48):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n),
             cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def root_two(detail):
    out = [poly([(18.0, 82.0), (82.0, 82.0), (82.0, 18.0), (18.0, 18.0)], closed=True),
           line(18, 82, 82, 18)]
    if detail == "full":
        out.append(dot(82, 18, 3.6))
    return out


def geometric_series(detail):
    n = 5 if detail == "full" else 3
    sides = [76.0, 76 / math.sqrt(2), 38.0, 38 / math.sqrt(2), 19.0]
    out = []
    for i in range(n):
        h = sides[i] / 2
        rot = math.radians(45 * (i % 2))
        pts = [(50 + h * math.sqrt(2) * math.cos(rot + math.radians(45 + 90 * k)),
                50 + h * math.sqrt(2) * math.sin(rot + math.radians(45 + 90 * k))) for k in range(4)]
        out.append(poly(pts, closed=True))
    return out


def golden_ratio(detail):
    x0, y0, w, h = 8.0, 72.0, 84.0, 52.0
    sq = h
    out = [f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}" fill="none"/>',
           line(x0 + sq, y0 - h, x0 + sq, y0)]
    # quarter arc inscribed in the square, centre at its bottom-right corner
    out.append(poly(arcpts(x0 + sq, y0, sq, math.pi, math.pi * 1.5), closed=False))
    if detail == "full":
        out.append(dot(x0, y0, 3.0))
    return out


def catalan(detail):
    x, y, step = 10.0, 90.0, 10.0
    moves = ["R", "R", "U", "U", "R", "U", "R", "U"]
    pts = [(x, y)]
    for m in moves:
        if m == "R":
            x += step
        else:
            y -= step
        pts.append((x, y))
    out = [line(10, 90, 90, 10), poly(pts, closed=False)]
    return out


def normal_distribution(detail):
    pts = []
    for i in range(121):
        x = -3.3 + 6.6 * i / 120
        pts.append((10 + (x + 3.3) / 6.6 * 80, 88 - 62 * math.exp(-x * x / 2)))
    out = [poly(pts, closed=False), line(8, 88, 92, 88)]
    if detail == "full":
        out.append(line(50, 88, 50, 88 - 62))
    return out


def planck(detail):
    # The spectrum rises from zero at short wavelength, peaks, and decays: the
    # whole shape is the claim, so the range must start well below the maximum.
    a = 1.0
    vals = []
    for i in range(200):
        lam = 0.055 + (3.0 - 0.055) * i / 199
        vals.append((1 / lam ** 5) / (math.exp(a / lam) - 1))
    top = max(vals)
    pts = [(10 + 80 * i / 199, 88 - 64 * v / top) for i, v in enumerate(vals)]
    return [poly(pts, closed=False), line(8, 88, 92, 88)]


def brownian(detail):
    import random as rnd
    r = rnd.Random(1947)
    x, y = 10.0, 50.0
    pts = [(x, y)]
    for _ in range(160):
        x += 80 / 160
        y += r.gauss(0, 2.6)
        y = max(12.0, min(88.0, y))
        pts.append((x, y))
    return [poly(pts, closed=False)]


def jensen(detail):
    def f(t):
        return 0.18 + 0.64 * t * t

    pts = [(10 + 80 * i / 100, 88 - 74 * f(i / 100)) for i in range(101)]
    a, b = 0.16, 0.84
    out = [poly(pts, closed=False),
           line(10 + 80 * a, 88 - 74 * f(a), 10 + 80 * b, 88 - 74 * f(b))]
    mid = (a + b) / 2
    chord_y = 88 - 74 * (f(a) + f(b)) / 2
    out.append(line(10 + 80 * mid, 88 - 74 * f(mid), 10 + 80 * mid, chord_y))
    out.append(dot(10 + 80 * mid, 88 - 74 * f(mid), 3.6))
    return out


def lorenz(detail):
    sigma, rho, beta = 10.0, 28.0, 8.0 / 3.0
    x, y, z = 0.1, 0.0, 0.0
    dt = 0.004
    pts = []
    for step in range(7000):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dt * dx
        y += dt * dy
        z += dt * dz
        if step > 300:
            pts.append((x, z))
    xs = [q[0] for q in pts]
    zs = [q[1] for q in pts]
    lo_x, hi_x = min(xs), max(xs)
    lo_z, hi_z = min(zs), max(zs)
    sx = 78 / max(hi_x - lo_x, 1e-6)
    sz = 78 / max(hi_z - lo_z, 1e-6)
    k = min(sx, sz)
    ox = 50 - k * (hi_x + lo_x) / 2
    oz = 50 + k * (hi_z + lo_z) / 2
    return [poly([(11 + k * (a - lo_x) + (ox - 50), oz - k * (b - lo_z)) for a, b in pts],
                 closed=False)]


def mandelbrot(detail):
    card = [(50 + 34 * (math.cos(t) / 2 - math.cos(2 * t) / 4),
             50 - 34 * (math.sin(t) / 2 - math.sin(2 * t) / 4))
            for t in (2 * math.pi * i / 180 for i in range(181))]
    card = [(50 + (q[0] - 50) + 8.5, q[1]) for q in card]
    out = [poly(card, closed=True), circle(50 + 8.5 - 0.75 * 34, 50, 0.25 * 34)]
    return out


def kepler(detail):
    a, b, c = 40.0, 26.0, 18.0
    ring = [(50 + a * math.cos(t), 50 - b * math.sin(t))
            for t in (2 * math.pi * i / 180 for i in range(181))]
    f1 = (50 + c, 50)
    out = [poly(ring, closed=True), dot(*f1, 3.8),
           line(f1[0], f1[1], 50 - a, 50), line(f1[0], f1[1], 50 + a, 50)]
    if detail == "full":
        out.append(dot(50 - a, 50, 3.0))
        out.append(dot(50 + a, 50, 3.0))
    return out


def lotka_volterra(detail):
    alpha, beta, delta, gamma = 1.0, 0.1, 0.075, 1.5
    x, y = 12.0, 12.0
    dt = 0.01
    xs, ys = [], []
    for _ in range(1100):
        dx = alpha * x - beta * x * y
        dy = delta * x * y - gamma * y
        x += dt * dx
        y += dt * dy
        xs.append(x)
        ys.append(y)
    hi = max(max(xs), max(ys)) or 1
    lo = min(min(xs), min(ys))
    scale = 76 / max(hi - lo, 1e-6)
    out = [poly([(10 + 80 * i / (len(xs) - 1), 88 - (v - lo) * scale - 6)
                 for i, v in enumerate(xs)], closed=False),
           poly([(10 + 80 * i / (len(ys) - 1), 88 - (v - lo) * scale - 6)
                 for i, v in enumerate(ys)], closed=False)]
    return out


MARKS = [
    # id, title, family, smallest legible width in mm, drawing
    ("070", "Roots of unity", "rendering", 14, roots_of_unity),
    ("067", "Euler’s identity", "rendering", 14, euler_identity),
    ("011", "Divergence of the harmonic series", "rendering", 25, harmonic),
    ("033", "Pythagorean theorem", "construction", 14, pythagoras),
    ("047", "Euler line", "construction", 14, euler_line),
    ("045", "Pick’s theorem", "schema", 25, pick),
    ("004", "Euclidean algorithm", "trace", 25, euclid),
    ("016", "Pigeonhole principle", "schema", 25, pigeonhole),
    ("084", "Chinese remainder theorem", "schema", 40, crt),
    ("146", "Bayes’ theorem", "schema", 25, bayes),
    ("002", "Mathematical induction", "schema", 14, induction),
    ("128", "Yoneda lemma", "seal", 14, seal),
    ("035", "Law of sines", "construction", 14, law_of_sines),
    ("043", "Ceva’s theorem", "construction", 25, ceva),
    ("044", "Menelaus’s theorem", "construction", 25, menelaus),
    ("046", "Descartes’ circle theorem", "construction", 25, descartes),
    ("038", "Area of a circle", "construction", 14, archimedes),
    ("017", "Quadratic formula", "rendering", 14, quadratic),
    ("066", "Euler’s formula", "rendering", 25, complex_spiral),
    ("052", "Fundamental theorem of calculus", "rendering", 25, ftc),
    ("050", "The derivative", "rendering", 25, derivative),
    ("087", "Pell’s equation", "rendering", 25, pell),
    ("062", "Gamma function", "rendering", 25, gamma),
    ("064", "Basel problem", "rendering", 25, basel),
    ("034", "Euclid’s parallel postulate", "construction", 14, parallel_postulate),
    ("036", "Law of cosines", "construction", 14, law_of_cosines),
    ("037", "Heron’s formula", "construction", 25, heron),
    ("040", "Pythagorean trigonometric identity", "construction", 14, pythagorean_identity),
    ("042", "Spherical law of cosines", "construction", 25, spherical_law),
    ("054", "Taylor’s theorem", "rendering", 40, taylor),
    ("055", "Newton’s method", "rendering", 25, newton),
    ("068", "Polar representation", "rendering", 14, polar),
    ("082", "Fermat’s little theorem", "rendering", 14, fermat_little),
    ("147", "Law of total probability", "schema", 25, total_probability),
    ("007", "Irrationality of √2", "construction", 14, root_two),
    ("010", "Infinite geometric series", "rendering", 25, geometric_series),
    ("015", "Golden ratio", "construction", 25, golden_ratio),
    ("024", "Catalan numbers", "schema", 14, catalan),
    ("151", "Normal distribution", "rendering", 14, normal_distribution),
    ("155", "Brownian motion", "rendering", 14, brownian),
    ("156", "Jensen’s inequality", "rendering", 14, jensen),
    ("188", "Lorenz equations", "rendering", 25, lorenz),
    ("191", "Mandelbrot set", "rendering", 25, mandelbrot),
    ("195", "Kepler’s third law", "construction", 14, kepler),
    ("225", "Planck relation", "rendering", 25, planck),
    ("251", "Lotka–Volterra equations", "rendering", 25, lotka_volterra),
]


def svg(kind, detail, size_mm, title, ident=""):
    global SIZE_MM
    SIZE_MM = float(size_mm)
    # viewBox is 100 units wide, so one unit is size_mm/100 on paper.
    width = STROKE_MM[detail] * 100 / size_mm
    body = "\n".join(kind(detail))
    bx, by, bw, bh = BOUNDS.get(ident, (0.0, 0.0, 100.0, 100.0))
    height_mm = size_mm * bh / bw
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx} {by} {bw} {bh}" width="{size_mm}mm" height="{height_mm:.2f}mm"
     role="img" aria-label="{title}" style="color:#111">
  <g stroke="currentColor" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" fill="none">
{body}
  </g>
</svg>"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    cards = []
    for ident, title, family, _min_mm, kind in MARKS:
        for label, size in SIZES:
            svg_text = svg(kind, "reduced" if size <= 14 else "full", size, title, ident)
            (OUT / f"{ident}-{label}.svg").write_text(svg_text, encoding="utf-8", newline="\n")
        # The masters, where the page templates look for them.
        masters = ROOT / "design" / "plates"
        masters.mkdir(parents=True, exist_ok=True)
        (masters / f"{ident}.svg").write_text(
            svg(kind, "full", 40, title, ident), encoding="utf-8", newline="\n")
        (masters / f"{ident}-small.svg").write_text(
            svg(kind, "reduced", 14, title, ident), encoding="utf-8", newline="\n")
        marks = "\n".join(
            f'<figure class="m"><div class="art">{svg(kind, "reduced" if size <= 14 else "full", size, title, ident)}</div>'
            f'<figcaption>{size}</figcaption></figure>'
            for label, size in SIZES)
        cards.append(f"""  <article class="card">
    <div class="row">{marks}</div>
    <p class="name"><b>{ident}</b> {title}</p>
  </article>""")

    SHEET.write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Twelve marks</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: transparent; color: var(--foreground); font-family: inherit; }}
  h2 {{ font-size: 15px; font-weight: 600; margin: 0 0 2px; }}
  .sub {{ margin: 0 0 12px; color: var(--muted-foreground); font-size: 12.5px; line-height: 1.45; max-width: 66ch; }}
  .bar {{ display: flex; gap: 12px; align-items: center; margin-bottom: 14px; }}
  button {{ font: inherit; font-size: 12px; padding: 4px 10px; border: 1px solid var(--border);
            background: var(--card); color: var(--foreground); border-radius: 4px; cursor: pointer; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(358px, 1fr)); gap: 14px; }}
  .card {{ border: 1px solid var(--border); border-radius: 5px; padding: 10px 10px 8px; }}
  .row {{ display: flex; align-items: flex-end; gap: 9px; height: 168px; }}
  .m {{ margin: 0; text-align: center; }}
  .art {{ display: flex; align-items: flex-end; height: 150px; }}
  figcaption {{ font-size: 9px; color: var(--muted-foreground); margin-top: 3px; font-variant-numeric: tabular-nums; }}
  .name {{ margin: 8px 0 0; font-size: 12px; color: var(--muted-foreground); }}
  .name b {{ color: var(--foreground); font-variant-numeric: tabular-nums; }}
  body.guess .name {{ visibility: hidden; }}
</style></head>
<body class="guess">
<h2>Twelve marks, at 40, 25 and 14 mm</h2>
<p class="sub">Drawn to the brief: one ink, no labels, one relation, legible as a silhouette at 14 mm.
The 14 mm column is a reduction, not a scaling — fewer features and a heavier stroke.</p>
<div class="bar"><button id="toggle">Reveal the names</button>
  <span class="sub" style="margin:0">Guess each one from the mark alone before you press it.</span></div>
<div class="grid">
{chr(10).join(cards)}
</div>
<script>
document.getElementById("toggle").addEventListener("click", (e) => {{
  const b = document.body.classList.toggle("guess");
  e.target.textContent = b ? "Reveal the names" : "Hide the names";
}});
</script>
</body></html>
""", encoding="utf-8")
    manifest = ["# The image programme: one mark per wonder, and the smallest width",
                "# at which it still reads. Written by tools/wonders/plate_pilot.py.",
                "defaults:",
                "  min_mm: 25        # assumed for entries not yet drawn",
                "  status: undrawn",
                "marks:"]
    for ident, title, family, min_mm, _kind in MARKS:
        manifest.append(
            '  "' + ident + '": {family: ' + family + ', min_mm: ' + str(min_mm) +
            ', form: ' + ('reduced' if min_mm <= 14 else 'full') +
            ', status: ' + ('weak' if ident in WEAK else 'drawn') + '}'
        )
    (ROOT / "design" / "plates.yaml").write_text("\n".join(manifest) + "\n", encoding="utf-8")

    print(f"{SHEET} — {len(MARKS)} marks × {len(SIZES)} sizes")
    print(f"design/plates.yaml — {len(MARKS)} drawn, 25 mm default")
    return 0


if __name__ == "__main__":
    sys.exit(main())
