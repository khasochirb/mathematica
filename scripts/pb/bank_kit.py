# -*- coding: utf-8 -*-
"""Authoring kit for banks written by KIND (Khas, 23 Dec 2026: richer problems).

A part holds about eight different kinds of problem. A kind is written once, as
a function of its numbers, Mongolian and English side by side, and called with
three or more sets of numbers. The part then lists every kind before any kind
comes back with new numbers, so a page never shows twelve copies of one
sentence, and there are still enough problems for six different PDFs.

    A = Part("A", 1, title=(mn, en), note=(mn, en), skill=(mn, en), method=(mn, en))

    @A.kind("reverse", 2, [(5, 25), (6, 36), (9, 81)])
    def _(a, sq):
        return P(f"...", f"...",              # the problem, Mongolian first
                 f"${a}$",                    # the answer: maths, or a (mn, en) pair
                 [(f"${sq}$", "squared-not-rooted"), ...],   # at least 3 wrong ones
                 (f"...", f"..."),            # short working
                 (f"...", f"..."),            # one hint
                 [f"Eq({a}**2, {sq})"],       # sympy; every one must be True
                 fig=plane(...))

A wrong option is (text, tag) or (text, tag, (mn, en)); without its own
sentence it takes WHY[tag]. Give four or five: ones that coincide with the
answer or each other for some set of numbers are dropped, the first three stay.
The problem must read without its options: practice never shows them.
"""
import json
import math
import os
import re

import sympy as sp

from tidy import tidy_variant

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MATH = re.compile(r"\$\$[^$]+\$\$|\$[^$]+\$")
CYR = re.compile("[А-Яа-яӨөҮүЁё]")

WHY = {}  # tag -> (mn, en); each unit module adds its own


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    wrong = [(re.sub(r"(\d)\.0(?=[ $])", r"\1", w[0]) if isinstance(w[0], str) else w[0], *w[1:]) for w in wrong]  # 7.0 -> 7
    return dict(st=(mn, en), ans=ans, wrong=wrong, why=why, hint=hint, check=check, fig=fig)


def E(st, ans, wrong, why, hint, check, fig=None):
    """A problem of an English-only bank (SAT, IB): the module sets ENGLISH = True and writes plain strings,
    in its parts, WHY, BLURB and MASTERY too."""
    return P(st, st, ans, wrong, why, hint, check, fig)


class Part:
    def __init__(self, letter, level, title, note, skill, method):
        assert level in (1, 2, 3), (letter, level)  # the sheet picker sorts by these three
        self.letter, self.level = letter, level
        self.title, self.note, self.skill, self.method = map(_pair, (title, note, skill, method))
        assert all(" " in t for t in self.skill), (letter, "the skill is a sentence the student reads", self.skill)
        self.kinds = []
        assert "$" not in "".join(title), title  # headings print as plain text

    def kind(self, type, difficulty, sets):
        assert len(sets) >= 3 or self.letter == "Challenge", (self.letter, len(self.kinds) + 1)

        def add(fn):
            self.kinds.append((type, difficulty, [s if isinstance(s, tuple) else (s,) for s in sets], fn))
            return fn
        return add


# --- LaTeX -----------------------------------------------------------------
def F(a, b):
    return "\\frac{%s}{%s}" % (a, b)


def R(x, n=2):
    return "\\sqrt{%s}" % x if n == 2 else "\\sqrt[%s]{%s}" % (n, x)


def big(n):
    """12000 -> 12\\,000 (use inside $…$)."""
    s = f"{abs(int(n)):,}".replace(",", "\\,") if abs(int(n)) >= 10000 else str(abs(int(n)))
    return ("-" if n < 0 else "") + s


def rat(v):
    v = sp.Rational(v)
    return str(v.p) if v.q == 1 else ("-" if v < 0 else "") + F(abs(v.p), v.q)


def sg(b):
    """A signed term after an expression: sg(-4) -> '- 4', sg(4) -> '+ 4'."""
    return f"{'-' if sp.Rational(b) < 0 else '+'} {rat(abs(sp.Rational(b)))}"


def par(v):
    """A substituted number: brackets only when negative."""
    return f"({rat(v)})" if sp.Rational(v) < 0 else rat(v)


def lin(m, b, x="x"):
    """mx + b as a textbook prints it."""
    m, b = sp.Rational(m), sp.Rational(b)
    t = "" if m == 0 else (x if m == 1 else "-" + x if m == -1 else rat(m) + x)
    if b == 0:
        return t or "0"
    return rat(b) if not t else f"{t} {'-' if b < 0 else '+'} {rat(abs(b))}"


def table(head, rows):
    """A table that stands on its own lines inside a statement."""
    line = lambda r: "| " + " | ".join(r) + " |"
    return "\n\n" + "\n".join([line(head), line(["---"] * len(head)), *[line(r) for r in rows]]) + "\n\n"


# --- figures ---------------------------------------------------------------
def plane(x=(-6, 6), y=(-6, 6), **kw):
    """A coordinate grid: lines=[(m, b) or (m, b, "k") or (m, b, "k" or None, True) for dashed], points=[(x, y) or (x, y, "A")],
    paths=[[(x, y), …]], verticals=[dict(x=2, dashed=True)], regions=[region(…)], open=[(x, y)] for open end points.
    blue=[1, 2]: which of the paths, by index, are drawn blue (a second graph); curve() may give a graph several paths."""
    lines = [dict(m=float(l[0]), b=float(l[1]), **({"label": l[2]} if len(l) > 2 and l[2] else {}), **({"dashed": True} if len(l) > 3 and l[3] else {})) for l in kw.pop("lines", [])]
    spec = {"x": list(x), "y": list(y), **({"lines": lines} if lines else {}),
            **{k: [list(p) if k in ("points", "open") else [list(q) for q in p] for p in kw.pop(k)] for k in ("points", "paths", "regions", "open") if k in kw}, **kw}
    return {"mode": "plane", "plane": spec}


def curve(f, x, y, n=80):
    """A smooth graph for plane(paths=curve(f, x, y)): f sampled over x = (lo, hi), cut where it leaves y = (lo, hi)
    or is undefined (f returns None). A list of paths, so two curves are curve(…) + curve(…)."""
    lo, hi = float(x[0]), float(x[1])
    out, run, last = [], [], None
    for i in range(n + 1):
        a = lo + (hi - lo) * i / n
        b = f(a)
        ok = b is not None and y[0] - 1e-9 <= b <= y[1] + 1e-9
        if ok != (last is not None and last[2]) and last is not None and b is not None and last[1] is not None:
            # the edge of the grid lies between the two samples
            u, v = (last[0], a) if last[2] else (a, last[0])
            for _ in range(40):
                m = (u + v) / 2
                g = f(m)
                u, v = (m, v) if g is not None and y[0] <= g <= y[1] else (u, m)
            edge = (round(u, 4), round(f(u), 4))
            run.append(edge)
        if ok:
            run.append((round(a, 4), round(b, 4)))
        elif run:
            out.append(run)
            run = []
        last = (a, b, ok)
    if run:
        out.append(run)
    return [p for p in out if len(p) > 1]


def region(x, y, halves):
    """The part of the grid where a*x + b*y <= c for every (a, b, c): one polygon for plane(regions=[…]).
    The boundary lines are drawn separately: lines=[…] / verticals=[…], dashed=True when they are not included."""
    poly = [(float(x[0]), float(y[0])), (float(x[1]), float(y[0])), (float(x[1]), float(y[1])), (float(x[0]), float(y[1]))]
    for a, b, c in halves:
        f = lambda p: float(a) * p[0] + float(b) * p[1] - float(c)
        out = []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            fp, fq = f(p), f(q)
            if fp <= 1e-9:
                out.append(p)
            if (fp < -1e-9 and fq > 1e-9) or (fp > 1e-9 and fq < -1e-9):
                t = fp / (fp - fq)
                out.append((round(p[0] + t * (q[0] - p[0]), 6), round(p[1] + t * (q[1] - p[1]), 6)))
        poly = out
    assert len(poly) >= 3, f"empty region {halves}"
    return poly


def boxplots(rows, x, xStep, xl):
    """rows = [((mn, en) or name or None, min, q1, median, q3, max), …]; xl = (mn, en). Returns the (mn, en) pair."""
    assert all(x[0] <= r[1] <= r[2] <= r[3] <= r[4] <= r[5] <= x[1] for r in rows), "box plot out of order or off the axis"
    nm = lambda l, k: l[k] if isinstance(l, tuple) else l
    return tuple({"mode": "plane", "plane": {"x": list(x), "y": [0, 1], "xStep": xStep, "xLabel": xl[k], "boxes": [
        {**dict(zip(("min", "q1", "median", "q3", "max"), map(float, r[1:]))), **({"label": nm(r[0], k)} if r[0] else {})} for r in rows]}} for k in (0, 1))


def scatter(points, x, y, xl, yl, xStep, yStep, lines=()):
    """A scatter plot; xl and yl are (mn, en). Returns the (mn, en) pair of figures."""
    return tuple(plane(x=x, y=y, points=points, data=True, xStep=xStep, yStep=yStep, xLabel=xl[k], yLabel=yl[k], lines=list(lines)) for k in (0, 1))


def _outline(pts, segs, label, height):
    ids = [p[0] for p in pts]
    return {"mode": "geo", "geo": {"points": [{"id": i, "x": x, "y": y} for i, x, y in pts], "hidePoints": ids, "height": height,
            "objects": [{"kind": "segment", "from": a, "to": b, **({"label": label} if n == 0 and label else {})} for n, (a, b) in enumerate(segs)]}}


def square_fig(label=None):
    return _outline([("a", 0, 0), ("b", 3, 0), ("c", 3, 3), ("d", 0, 3)], ["ab", "bc", "cd", "da"], label, 130)


def cube_fig(label=None):
    return _outline([("a", 0, 0), ("b", 3, 0), ("c", 3, 3), ("d", 0, 3), ("e", 4.3, 1), ("f", 4.3, 4), ("g", 1.3, 4)],
                    ["ab", "bc", "cd", "da", "be", "ef", "fc", "fg", "gd"], label, 150)


def geo_fig(pts, objects, show=(), height=170):
    """A drawing from named points {"A": (x, y)}: only the points in `show` get a dot and letter.
    Objects: seg, ang, circle, arc, polygon below, or a dict of lib/genmath-interactive.ts GeoObjectSpec."""
    return {"mode": "geo", "geo": {"points": [{"id": i, "x": round(float(x), 4), "y": round(float(y), 4)} for i, (x, y) in pts.items()],
                                   "hidePoints": [i for i in pts if i not in show], "height": height, "objects": list(objects)}}


def note(at, label, **kw):
    """Text centred on the point `at`, with no line: a length inside a shape, a region's name."""
    return {"kind": "text", "at": at, "label": str(label), **kw}


def seg(a, b, label=None, **kw):
    """ticks=1..3 marks equal sides, arrows=1..3 parallel sides (pointing a to b); dashed=True."""
    return {"kind": "segment", "from": a, "to": b, **({"label": str(label)} if label else {}), **kw}


def ang(at, a, b, label=None, **kw):
    """The angle a-at-b (always the one under 180). right=True: the square corner; right=False: a plain arc even at 90° (which would give the answer away); arcs=1..3 marks equal angles."""
    return {"kind": "angle", "at": at, "from": a, "to": b, **({"label": str(label)} if label else {}), **kw}


def circle(at, r, **kw):
    """ry=... makes an ellipse; fill=True shades, fill="paper" cuts out of a shaded shape drawn before."""
    return {"kind": "circle", "at": at, "r": float(r), **kw}


def arc(at, r, start, end, **kw):
    """Anticlockwise from start to end degrees; sector=True joins it to the centre, fill=True shades."""
    return {"kind": "arc", "at": at, "r": float(r), "start": float(start), "end": float(end), **kw}


def polygon(*pts, **kw):
    return {"kind": "polygon", "points": list(pts), **kw}


# --- solids, drawn to scale in a slanted view; hidden edges are dashed --------
_DEPTH = (0.42, 0.34)  # where one unit of depth goes on the page


def _solid(pts, objs, letters, extra, height, show=()):
    """letters: None, or {point id: letter}. `extra`: more objects between the solid's points (a diagonal, a section)."""
    f = geo_fig(pts, [*objs, *extra], show=list(letters or {}) + list(show), height=height)
    for p in f["geo"]["points"]:
        if letters and p["id"] in letters:
            p["label"] = letters[p["id"]]
    return f


def _letters(ids, letters):
    return dict(zip(ids, letters)) if letters else None


def prism_fig(face, depth, labels=(), depth_label=None, letters=None, extra=(), height=170, more=None):
    """A right prism lying on its side: `face` = the front face's corners [(x, y), …] anticlockwise, pushed back by `depth`.
    labels: texts for the front edges in order (None to skip). Points: P0, P1, … in front, Q0, Q1, … behind.
    letters: a string or list for P0…, Q0…. more: extra points {id: (x, y)}."""
    n, (vx, vy) = len(face), (depth * _DEPTH[0], depth * _DEPTH[1])
    face = [(float(x), float(y)) for x, y in face]
    assert sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(face, face[1:] + face[:1])) > 0, "face must run anticlockwise"
    seen = [(face[(i + 1) % n][1] - face[i][1]) * vx - (face[(i + 1) % n][0] - face[i][0]) * vy > 1e-9 for i in range(n)]
    pts = {**{f"P{i}": p for i, p in enumerate(face)}, **{f"Q{i}": (x + vx, y + vy) for i, (x, y) in enumerate(face)}, **(more or {})}
    lab = list(labels) + [None] * n
    objs = [seg(f"P{i}", f"P{(i + 1) % n}", lab[i]) for i in range(n)]
    vis = [seen[i] or seen[i - 1] for i in range(n)]
    # the depth label goes on the lowest edge in sight, on the right
    best = max((i for i in range(n) if vis[i]), key=lambda i: face[i][0] - face[i][1])
    objs += [seg(f"P{i}", f"Q{i}", depth_label if i == best else None, **({} if vis[i] else {"dashed": True})) for i in range(n)]
    objs += [seg(f"Q{i}", f"Q{(i + 1) % n}", **({} if seen[i] else {"dashed": True})) for i in range(n)]
    return _solid(pts, objs, _letters([f"P{i}" for i in range(n)] + [f"Q{i}" for i in range(n)], letters), extra, height)


def box_fig(w, d, h, labels=(None, None, None), letters=None, extra=(), height=170, more=None):
    """A rectangular box w wide, d deep, h high; labels in that order.
    Points: P0 P1 (front bottom), P2 P3 (front top, right then left), Q0…Q3 behind them. more: extra points."""
    return prism_fig([(0, 0), (w, 0), (w, h), (0, h)], d, labels=(labels[0], None, None, labels[2]), depth_label=labels[1], letters=letters, extra=extra, height=height, more=more)


def pyramid_fig(n, side, h, labels=(None, None, None), letters=None, extra=(), height=180, slant=False):
    """A regular pyramid with n = 3 or 4 base sides. labels: base side, height, slant height of the front face.
    Points: A, B (front edge), C, (D), S the top, O the foot of the height, M the middle of AB. letters=("A", "S", …) shows those."""
    assert n in (3, 4)
    f = lambda x, y, z=0: (float(x + y * _DEPTH[0]), float(y * _DEPTH[1] + z))
    a = float(side)
    pts = {"A": f(0, 0), "B": f(a, 0), "C": f(a, a) if n == 4 else f(a / 2, a * 3 ** .5 / 2), "M": f(a / 2, 0)}
    o = (a / 2, a / 2) if n == 4 else (a / 2, a / (2 * 3 ** .5))
    pts |= {"O": f(*o), "S": f(*o, h)}
    if n == 4:
        pts["D"] = f(0, a)
        objs = [seg("A", "B", labels[0]), seg("B", "C"), seg("C", "D", dashed=True), seg("D", "A", dashed=True), seg("S", "A"), seg("S", "B"), seg("S", "C"), seg("S", "D", dashed=True)]
    else:
        inside = pts["C"][0] < pts["B"][0] + (pts["S"][0] - pts["B"][0]) * pts["C"][1] / pts["S"][1]
        back = {"dashed": True} if inside else {}
        objs = [seg("A", "B", labels[0]), seg("B", "C", **back), seg("C", "A", dashed=True), seg("S", "A"), seg("S", "B"), seg("S", "C", **back)]
    if labels[1]:
        objs += [seg("S", "O", labels[1], dashed=True), ang("O", "S", "M", right=True)]
    if labels[2] or slant:
        objs += [seg("S", "M", color="accent"), ang("M", "S", "B", right=True)]
        if labels[2]:
            w = 0.045 * max(a, float(h)) * (1 + 0.45 * len(str(labels[2])))  # left of the slant height, clear of it
            pts["l_"] = (pts["M"][0] * 0.65 + pts["S"][0] * 0.35 - w, pts["M"][1] * 0.65 + pts["S"][1] * 0.35)
            objs.append(note("l_", labels[2]))
    return _solid(pts, objs, {k: k for k in letters} if letters else None, extra, height)


def flat(p):
    """Where the space point (x right, y back, z up) falls on the page: the same view as every solid here."""
    x, y, z = (float(v) for v in p)
    return (x + y * _DEPTH[0], y * _DEPTH[1] + z)


def poly3_fig(pts, faces, labels=None, letters=(), extra=(), height=190):
    """Any convex solid from its corners in space; edges that cannot be seen are found and dashed by themselves.
    pts: {"A": (x, y, z), …}, also points that are not corners (a midpoint, the foot of a height), for `extra` to use.
    faces: each face as its corners in order, "ABCD" or ("A", "B", …). letters: ids to show, or {id: letter}.
    labels: {("A", "B"): "6"}: the text beside the middle of A-B, on the outer side; a third item turns the side: ("A", "B", -1).
    extra: seg, ang, polygon(…, fill=True) for a section, and so on; right angles are drawn slanted, as they look."""
    P3 = {k: tuple(float(v) for v in p) for k, p in pts.items()}
    corners = [k for k in P3 if any(k in f for f in faces)]
    mid = [sum(P3[k][i] for k in corners) / len(corners) for i in range(3)]
    seen, edges = {}, []
    for f in faces:
        a, b, c = (P3[k] for k in tuple(f)[:3])
        u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
        nrm = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        side = sum(nrm[i] * (a[i] - mid[i]) for i in range(3))
        assert abs(side) > 1e-9, f"face {f} is flat or passes through the middle"
        for k in f:
            assert abs(sum(nrm[i] * (P3[k][i] - a[i]) for i in range(3))) < 1e-6 * (1 + abs(side)), f"face {f} is not plane"
        front = (nrm[0] * _DEPTH[0] - nrm[1] + nrm[2] * _DEPTH[1]) * side > 1e-9
        for p, q in zip(f, [*f[1:], f[0]]):
            e = tuple(sorted((p, q)))
            if e not in seen:
                edges.append(e)
            seen[e] = seen.get(e, False) or front
    page = {k: flat(p) for k, p in P3.items()}
    xs, ys = zip(*(page[k] for k in page))
    px = max((max(xs) - min(xs)) / 250, (max(ys) - min(ys)) / (height - 30))  # about one pixel
    cx, cy = flat(mid)
    objs = [seg(p, q, **({} if seen[(p, q)] else {"dashed": True})) for p, q in sorted(edges, key=lambda e: seen[e])]
    for i, (e, text) in enumerate((labels or {}).items()):
        (x1, y1), (x2, y2) = page[e[0]], page[e[1]]
        dx, dy = x2 - x1, y2 - y1
        shown = [page[k] for k in letters if k not in e]
        # halfway along, unless a lettered point is there (a midpoint M)
        t = next((t for t in (0.5, 0.27, 0.73) if all(abs(x1 + dx * t - x) + abs(y1 + dy * t - y) > 16 * px for x, y in shown)), 0.5)
        mx, my = x1 + dx * t, y1 + dy * t
        d = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / d, dx / d
        turn = e[2] if len(e) > 2 else 1
        if nx * (mx - cx) + ny * (my - cy) < 0:
            nx, ny = -nx, -ny
        far = (8 + 3.2 * len(str(text)) * abs(nx) + 3 * abs(ny)) * px * turn
        page[f"l{i}_"] = (mx + nx * far, my + ny * far)
        objs.append(note(f"l{i}_", text))
    letters = letters if isinstance(letters, dict) else {k: k for k in letters}
    return _solid(page, objs, letters, extra, height)


def _ring(n, side, turn, z=0.0):
    import math
    r = float(side) / (2 * math.sin(math.pi / n))
    return [(r * math.cos(math.radians(turn) + 2 * math.pi * i / n), r * math.sin(math.radians(turn) + 2 * math.pi * i / n), z) for i in range(n)]


def pyramid3(n, side, h, turn=None, top=0):
    """Points and faces of a regular n-sided pyramid for poly3_fig: `pts, faces = pyramid3(3, 6, 8)`.
    Corners A, B, C, …; S the tip; O the foot of the height; M the middle of AB (the front edge). top=b cuts it off: a frustum
    whose upper corners are a, b, c, … with side `top`, o the middle of the top and m the middle of ab."""
    turn = {3: -165, 4: -135, 6: -120}.get(n, -90 - 180 / n) if turn is None else turn
    big = "ABCDEFGHIJKL"[:n]
    pts = dict(zip(big, _ring(n, side, turn)))
    half = lambda p, q: tuple((u + v) / 2 for u, v in zip(p, q))
    pts |= {"O": (0, 0, 0), "M": half(pts["A"], pts["B"])}
    if top:
        low = big.lower()
        pts |= dict(zip(low, _ring(n, top, turn, float(h))))
        pts |= {"o": (0, 0, float(h)), "m": half(pts["a"], pts["b"])}
        return pts, [big, low, *((big[i], big[(i + 1) % n], low[(i + 1) % n], low[i]) for i in range(n))]
    pts["S"] = (0, 0, float(h))
    return pts, [big, *((big[i], big[(i + 1) % n], "S") for i in range(n))]


def prism3(n, side, h, turn=None):
    """Points and faces of a regular n-sided prism standing on its base: corners A, B, … below and a, b, … above,
    O and o the middles of the bases. Show them as A₁ with letters={"A": "A", "a": "A₁", …}."""
    pts, faces = pyramid3(n, side, h, turn, top=side)
    return pts, faces


def cylinder_fig(r, h, labels=(None, None), extra=(), height=170, more=None, letters=None):
    """labels: radius, height. Points: O (bottom centre), T (top centre), A and B (bottom left, right), C and D (top right, left)."""
    r, h, e = float(r), float(h), 0.3 * float(r)
    pts = {"O": (0, 0), "T": (0, h), "A": (-r, 0), "B": (r, 0), "C": (r, h), "D": (-r, h), **(more or {})}
    objs = [circle("T", r, ry=e), arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), seg("A", "D"), seg("B", "C", labels[1])]
    if labels[0]:
        pts["r_"] = (r / 2, h + e + 0.07 * max(h + 2 * e, 1.2 * r))  # above the rim: on the radius it would touch the curve
        objs += [seg("T", "C"), note("r_", labels[0])]
    return _solid(pts, objs, {k: k for k in letters} if letters else None, extra, height, show=["T"] if labels[0] and not letters else [])


def cone_fig(r, h, labels=(None, None, None), extra=(), height=180, top=0, letters=None, more=None):
    """labels: radius, height, slant height. top=r2 cuts the top off: a frustum with top radius r2 (add its label through `extra`).
    Points: O (base centre), S (the tip, or T the top centre of a frustum), A and B (base left, right), D and C (top left, right)."""
    r, h, t = float(r), float(h), float(top)
    e, k = 0.3 * r, "T" if t else "S"
    pts = {"O": (0, 0), k: (0, h), "A": (-r, 0), "B": (r, 0), **({"C": (t, h), "D": (-t, h)} if t else {}), **(more or {})}
    objs = [arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), seg("A", "D" if t else "S"), seg("B", "C" if t else "S", labels[2])]
    if t:
        objs.append(circle("T", t, ry=0.3 * t))
    if labels[1]:
        objs += [seg("O", k, labels[1], dashed=True), ang("O", k, "B", right=True)]
    if labels[0]:
        # above the radius (below it the text would touch the rim), or under the whole cone when it is narrow
        pts["r_"] = (0.62 * r, 0.075 * max(h, 1.1 * r)) if h < 2 * r else (r / 2, -e - 0.06 * h)
        objs += [seg("O", "B", dashed=True), note("r_", labels[0])]
    return _solid(pts, objs, {q: q for q in letters} if letters else None, extra, height)


def sphere_fig(r, label=None, half=False, extra=(), height=160, letters=None, more=None):
    """A ball, or with half=True a dome standing on its flat side. Points: O the centre, B on the right."""
    r = float(r)
    pts = {"O": (0, 0), "B": (r, 0), **(more or {})}
    objs = [arc("O", r, 0, 180) if half else circle("O", r), arc("O", r, 180, 360, ry=0.38 * r), arc("O", r, 0, 180, ry=0.38 * r, dashed=True)]
    if label:
        pts["r_"] = (0.42 * r, 0.16 * r)
        objs += [seg("O", "B", dashed=True), note("r_", label)]
    return _solid(pts, objs, {k: k for k in letters} if letters else None, extra, height)


# --- exact numbers and number lines -----------------------------------------
from decimal import Decimal  # noqa: E402

Q = sp.Rational


def dec(v):
    """An exact decimal: dec(Q(-5, 4)) -> '-1.25'."""
    v = Q(v)
    s = format(Decimal(v.p) / Decimal(v.q), "f")
    assert Q(s) == v, ("does not terminate", v)
    return s


def br(v, f=rat):
    """A number after an operation: brackets when it is negative."""
    s = f(v)
    if not s.startswith("-"):
        return s
    return f"\\left({s}\\right)" if "frac" in s else f"({s})"


def S(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def nline(lo, hi, den, pts):
    """A number line in equal steps of 1/den, whole numbers labelled, points lettered."""
    k = 10 / (hi - lo)
    P_, O, hide = [], [], []

    def pt_(i, x, y, label=""):
        P_.append({"id": i, "x": round(x * k, 3), "y": y, "label": label})
        if not label:
            hide.append(i)
    pt_("L", lo, 0), pt_("R", hi, 0), pt_("up", lo, 0.5)
    O.append({"kind": "line", "from": "L", "to": "R"})
    for n in range((hi - lo) * den + 1):
        x = Q(n, den) + lo
        h = 0.26 if x.q == 1 else 0.15
        pt_(f"a{n}", x, -h), pt_(f"b{n}", x, h)
        O.append({"kind": "segment", "from": f"a{n}", "to": f"b{n}"})
        if x.q == 1:
            pt_(f"c{n}", x - Q(1, 100), 0), pt_(f"d{n}", x + Q(1, 100), 0)
            P_[-2]["x"], P_[-1]["x"] = round(float(x) * k - 0.1, 3), round(float(x) * k + 0.1, 3)
            O.append({"kind": "segment", "from": f"c{n}", "to": f"d{n}", "label": str(x).replace("-", "−")})
    for L, v in pts:
        pt_(L, Q(v), 0, L)
    for p in P_:
        p["x"] = float(p["x"])
    return {"mode": "geo", "geo": {"points": P_, "objects": O, "hidePoints": hide, "height": 120}}


def _named(pts, objs, hide, height=130):
    return {"mode": "geo", "geo": {"points": [{"id": i, "x": round(float(x), 3), "y": round(float(y), 3), "label": l} for i, x, y, l in pts], "objects": objs, "hidePoints": hide, "height": height}}


def ineq_line(a, s, lo, hi):
    """The graph of x (s) a on a number line: open or filled end, arrow the right way."""
    right, closed = s in (">", "\\ge"), s in ("\\le", "\\ge")
    k, r = 10 / (hi - lo), 0.2
    pts, objs, hide = [("up", lo * k, 0.5, "")], [], []
    line = lambda i, j, **kw: objs.append({"kind": "segment", "from": i, "to": j, **kw})

    def p(i, x, y=0, label=""):
        pts.append((i, x, y, label))
    # axis: broken at an open end so the ring stays empty
    p("L", lo * k), p("R", hi * k)
    if closed:
        objs.append({"kind": "line", "from": "L", "to": "R"})
    else:
        p("gl", a * k - r), p("gr", a * k + r)
        objs.append({"kind": "ray", "from": "gl", "to": "L"})
        objs.append({"kind": "ray", "from": "gr", "to": "R"})
    for n in range(lo, hi + 1):
        t = str(n).replace("-", "−")
        if n == a and not closed:
            p("ea", a * k - 0.05, -0.02), p("eb", a * k + 0.05, -0.02)
            continue
        p(f"a{n}", n * k, -0.16), p(f"b{n}", n * k, 0.16), p(f"c{n}", n * k - 0.1), p(f"d{n}", n * k + 0.1)
        line(f"a{n}", f"b{n}")
        line(f"c{n}", f"d{n}", label=t)
    p("e", (hi if right else lo) * k)
    if closed:
        p("s", a * k)
        objs.append({"kind": "ray", "from": "s", "to": "e", "color": "accent"})
        p("dot", a * k, 0, " ")
    else:
        objs.append({"kind": "ray", "from": "gr" if right else "gl", "to": "e", "color": "accent"})
        m = 16
        for i in range(m):
            w = 2 * math.pi * (i - 0.5) / m - math.pi / 2
            p(f"o{i}", a * k + r * math.cos(w), r * math.sin(w))
        for i in range(m):
            line(f"o{i}", f"o{(i+1) % m}", **({"label": str(a).replace("-", "−")} if i == 0 else {}))
    hide = [q[0] for q in pts if q[0] != "dot"]
    used = {o[e] for o in objs for e in ("from", "to")} | {"up", "dot"}
    return _named([q for q in pts if q[0] in used], objs, [h for h in hide if h in used], 120)


# --- realise ---------------------------------------------------------------
def _pair(t):
    return t if isinstance(t, tuple) else (t, t)


def _norm(m):
    return re.sub(r"\\text\{[^{}]*\}", "TEXT", m)


def _maths(s):
    return sorted(_norm(x) for x in MATH.findall(s))


def _digits(s):
    return sorted(re.findall(r"\d+(?:[.,]\d+)?", MATH.sub(" ", s)))


def _once(t):
    """'= \\frac{4}{3} = \\frac{4}{3}' says the same thing twice."""
    def one(m):
        body = re.sub(r"((?:[+=-]|\\cdot|\\div) )\((\d+(?:\.\d+)?)\)(?!\^)", r"\1\2", m.group(0).strip("$"))  # 3 + (2)
        parts = body.split(" = ")
        if len(set(parts)) == 1 and not re.search(r"frac|:", body):  # "0 = 0" is a statement of its own: true for every x
            return "$" + body + "$"
        return "$" + " = ".join(x for i, x in enumerate(parts) if i == 0 or x != parts[i - 1]) + "$"
    return MATH.sub(one, t)


def _realise(vid, i, kind, type, difficulty, p, skill, english=False):
    ans = _pair(p["ans"])
    assert all(len([c for c in t if c.isalnum()]) >= 5 for t in _pair(p["st"])), (vid, "the question is missing", p["st"])
    opts, seen = [], {ans[0], ans[1]}
    for w in p["wrong"]:
        text = _pair(w[0])
        if text[0] in seen or text[1] in seen:
            continue
        seen.update(text)
        opts.append((text, w[1], _pair(w[2] if len(w) > 2 else WHY[w[1]])))
    assert len(opts) >= 3, (vid, "needs three wrong options that differ", ans, [o[0] for o in opts])
    opts = opts[:3]
    pos = i % 4
    opts.insert(pos, (ans, None, None))
    # None says "a question about an idea, nothing to compute"; it is marked in
    # the bank and counted by the gate. An empty list is a forgotten check.
    concept = p["check"] is None
    for s in p["check"] or []:
        ok = sp.sympify(s)
        assert ok is True or ok == sp.true, (vid, s, ok)
    assert concept or p["check"], (vid, "no check")
    assert not concept or type in ("recall", "explain", "open", "find-the-mistake"), (vid, "check=None is for worded kinds: recall, explain, open or find-the-mistake", type)
    out = []
    for k in (0, 1):
        r = {"id": vid, "statement": p["st"][k], "options": [o[0][k] for o in opts], "correctIndex": pos,
             "explanation": _once(_pair(p["why"])[k]), "hints": [_pair(p["hint"])[k]], "whyWrong": [None if o[2] is None else o[2][k] for o in opts]}
        fig = p["fig"]
        if fig:
            r["figure"] = fig[k] if isinstance(fig, tuple) else fig
            pic = r["figure"].get("pictograph")
            if pic:  # the page draws whole and half symbols only
                assert all(2 * x["value"] % pic["key"] == 0 for x in pic["rows"]), "pictograph values must be whole or half symbols"
        if k == 1:
            r.update(check=p["check"] or [], **({"concept": True} if concept else {}), misconceptions=[o[1] for o in opts], type=type, kind=kind, difficulty=difficulty,
                     skills=[skill], printOpen=True)
        tidy_variant(r, vid)
        assert len(set(r["options"])) == 4, (vid, r["options"])
        for t in [r["statement"], r["explanation"], *r["options"], *r["hints"], *[w for w in r["whyWrong"] if w]]:
            assert t.count("$") % 2 == 0, (vid, t)
            assert "—" not in t and "–" not in t, (vid, t)
            if k == 1 or english:
                assert not CYR.search(t), (vid, "Cyrillic in English", t)
            else:
                assert not re.search(r"\b[A-Za-z]{3,}\b", MATH.sub(" ", t)), (vid, "English in Mongolian", t)
                assert not any(CYR.search(re.sub(r"\\text\{[^{}]*\}", "", m)) for m in MATH.findall(t)), (vid, t)
        out.append(r)
    mn, en = out
    assert _maths(mn["statement"]) == _maths(en["statement"]), (vid, "statement maths", mn["statement"], en["statement"])
    assert _digits(mn["statement"]) == _digits(en["statement"]), (vid, "statement numbers", mn["statement"], en["statement"])
    lost = {_norm(x) for x in MATH.findall(en["explanation"])} - {_norm(x) for x in MATH.findall(mn["explanation"])}
    assert not lost, (vid, "explanation maths", lost)
    for a, b in zip(mn["options"], en["options"]):
        assert _maths(a) == _maths(b), (vid, a, b)
    return mn, en


def type_name(e):
    return e.__class__.__name__


# English-only banks are read in the spelling of the exam they prepare for: the SAT is set in the United States.
_US = [(r"litre", "liter"), (r"(centi|milli|kilo|\b)metre", r"\1meter"), (r"centre", "center"), (r"theatre", "theater"), (r"fibre", "fiber"),
       (r"(col|neighb|fav|behavi|harb|lab|hon|rum|flav)our(?!glass)", r"\1or"), (r"(mode|labe|trave|cance|fue|leve|tota|signa)ll(ed|ing|er)", r"\1l\2"),
       (r"(recogn|organ|real|memor|summar|general|minim|maxim|factor|simpl|util|random|standard|special|emphas)is(e[sdr]?|ing|ation)\b", r"\1iz\2"),
       # round brackets are parentheses there
       (r"product of two brackets", "product of two factors"), (r"(expression in|inside|outside|in|on|into|opens?|before|after) the bracket\b", r"\1 the parentheses"),
       (r"the whole bracket\b", "the whole expression in parentheses"), (r"the bracket\b", "the expression in parentheses"), (r"\bbrackets\b", "parentheses"),
       (r"\bmaths\b", "math"), (r"\bgrey", "gray"), (r"\bprogramme(s?)\b", r"program\1"), (r"\bpractis(e[sd]?|ing)\b", r"practic\1"),
       (r"\baluminium", "aluminum"), (r"\btonne", "metric ton"), (r"\bcatalogue", "catalog"), (r"\bcheque", "check"), (r"analys(e[sd]?|ing)\b", r"analyz\1")]


def us_spelling(x):
    """American spelling in every string of x, except ids."""
    if isinstance(x, dict):
        return {k: v if k in ("id", "unit", "type", "kind", "part") else us_spelling(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [us_spelling(v) for v in x]
    if isinstance(x, str):
        for a, b in _US:
            x = re.sub(a, lambda m, b=b: m.expand(b)[0].upper() + m.expand(b)[1:] if m[0][0].isupper() else m.expand(b), x, flags=re.I)
    return x


# --- The slope is k in Mongolian -------------------------------------------
_CASES = {"ийг": "г", "ийн": "гийн", "ээс": "аас", "ээр": "аар", "ээ": "гаа", "тэй": "тай", "д": "д", "т": "д"}


def _k_math(m):
    """Every m that stands alone in one piece of maths becomes k; words and units inside \\text stay."""
    return "".join(s if s.startswith("\\text") else re.sub(r"(?<![a-zA-Z\\])m(?![a-wA-Z])", "k", s)
                   for s in re.split(r"(\\text\{[^{}]*\})", m))


def slope_k(table_):
    """Mongolian schools and all our lessons write y = kx + b, English ones y = mx + b.
    Generators may write m on both sides: here the Mongolian one gets k. A kind that already
    has a k of its own is left alone (write its letters by hand)."""
    def walk(o, fn):
        return fn(o) if isinstance(o, str) else {a: walk(b, fn) for a, b in o.items()} if isinstance(o, dict) else [walk(b, fn) for b in o] if isinstance(o, list) else o

    def sub(s):  # odd pieces are maths
        parts = s.split("$")
        for i in range(1, len(parts), 2):
            new = _k_math(parts[i])
            if new != parts[i] and i + 1 < len(parts) and re.search(r"k$", new):
                parts[i + 1] = re.sub(r"^-(ийг|ийн|ээс|ээр|тэй|ээ|д|т)(?![а-яёөү])", lambda e: "-" + _CASES[e[1]], parts[i + 1])
            parts[i] = new
        return "$".join(parts)

    def form(s):  # titles, blurbs, method lines
        return re.sub(r"(?<![a-zA-Z])m(?=x \+ b|\(x - x_1\))", "k", s)

    for f in table_["forms"].values():
        kinds = {}
        for vid in f["variants"]:
            kinds.setdefault(vid[:-1], []).append(vid)
        for ids in kinds.values():
            text = json.dumps([f["variants"][i] for i in ids], ensure_ascii=False)
            maths = " ".join(m for m in re.findall(r"\$([^$]*)\$", text))
            about = re.search(r"= mx|= m\(x [-+]", maths) or ("налалт" in text and re.search(r"(?<![a-zA-Z\\])m(?![a-wA-Z(])", maths) and "m(" not in maths)
            if about and not re.search(r"(?<![a-zA-Z\\])k(?![a-wA-Z])", maths):
                for i in ids:
                    f["variants"][i] = walk(f["variants"][i], sub)
        for a in ("title", "skill", "method", "instruction"):
            f[a] = walk(f[a], form)
    table_["unit"] = walk(table_["unit"], form)


def _alone(letter, variant):
    text = re.sub(r"\\\\text\{[^{}]*\}", "", json.dumps(variant, ensure_ascii=False))
    return any(re.search(r"(?<![a-zA-Z\\])" + letter + r"(?![a-wA-Z])", x) for x in re.findall(r"\$([^$]*)\$", text))


def mark_slope_k(forms, table_):
    """Tell scripts/i18n/mn_bank.py where the Mongolian k stands for the English m, so its
    comparison of the two renames that one letter there and stays exact everywhere else."""
    for f in forms:
        for en in f["variants"]:
            mn = table_["forms"][f["id"]]["variants"][en["id"]]
            if _alone("m", en) and not _alone("k", en) and _alone("k", mn) and not _alone("m", mn):
                mn["slopeK"] = True


def build_unit(course, mod, dry=False):
    """dry: run every check, write nothing. Otherwise replace a unit's forms in data/problembank/<course>.json and write its Mongolian table."""
    unit, prefix, english = mod.UNIT, mod.PREFIX, getattr(mod, "ENGLISH", False)
    TITLE, BLURB = _pair(mod.TITLE), _pair(mod.BLURB)
    MASTERY = {k: [_pair(m) for m in v] if k == "mistakes" else _pair(v) for k, v in mod.MASTERY.items()}
    bank_path = os.path.join(ROOT, "data", "problembank", f"{course}.json")
    bank = json.load(open(bank_path, encoding="utf-8"))
    forms, table_ = [], {"unit": {"title": TITLE[0], "blurb": BLURB[0],
                                  "mastery": {k: ([m[0] for m in v] if k == "mistakes" else v[0]) for k, v in MASTERY.items()}}, "forms": {}}
    statements, n, faults = {}, 0, []
    letters = [p.letter for p in mod.PARTS]
    assert letters == list("ABCDEFGHIJKLMNOPQ"[:len(letters) - 1]) + ["Challenge"], ("the site knows parts A, B, C, … and then Challenge", letters)
    for part in mod.PARTS:
        fid = f"{prefix}-{part.letter}"
        rounds = max(len(k[2]) for k in part.kinds)
        mns, ens = {}, []
        for r in range(rounds):  # every kind once, then every kind again with new numbers
            for j, (type, diff, sets, fn) in enumerate(part.kinds):
                if r >= len(sets):
                    continue
                vid = f"{fid}-{j + 1}{'abcdefgh'[r]}"
                try:
                    mn, en = _realise(vid, n, str(j + 1), type, diff, fn(*sets[r]), fid, english)
                    key = (en["statement"], json.dumps(en.get("figure")))
                    assert key not in statements, (vid, "same problem as", statements[key])
                except Exception as e:  # noqa: BLE001 - report every fault of the unit at once
                    faults.append(f"{vid}: {type_name(e)}: {e}")
                    continue
                statements[key] = vid
                mns[vid] = {k: v for k, v in mn.items() if k not in ("id", "correctIndex")}
                if en.get("figure") == mn.get("figure"):
                    mns[vid].pop("figure", None)
                ens.append(en)
                n += 1
        forms.append({"id": fid, "title": part.title[1], "level": part.level, "unit": unit, "part": part.letter,
                      "instruction": part.note[1], "skill": part.skill[1], "method": [part.method[1]], "variants": ens})
        table_["forms"][fid] = {"title": part.title[0], "skill": part.skill[0], "method": [part.method[0]],
                                "instruction": part.note[0], "variants": mns}
    slope_k(table_)
    mark_slope_k(forms, table_)
    if english:  # an exam sheet prints options, except for the kinds the real test leaves open: about one in four
        for f in forms:
            for v in f["variants"]:
                v.pop("printOpen", None)
                right = v["options"][v["correctIndex"]]
                if int(v["kind"]) % 3 == 0 and re.fullmatch(r"\$-?\d{1,4}(\.\d+)?\$", right):
                    v["printOpen"] = True
    if faults:
        raise SystemExit("\n".join(faults))
    if course == "sat":
        forms, BLURB, MASTERY = us_spelling(forms), us_spelling(BLURB), us_spelling(MASTERY)
    if dry:
        print(f"{course}/{unit}: OK, {len(forms)} parts, {sum(len(p.kinds) for p in mod.PARTS)} kinds, {n} problems (nothing written)")
        return forms, table_
    first = next(i for i, f in enumerate(bank["forms"]) if f["unit"] == unit)
    keep = [f for f in bank["forms"] if f["unit"] != unit]
    bank["forms"] = keep[:first] + forms + keep[first:]
    for u in bank["units"]:
        if u["id"] == unit:
            u.update(blurb=BLURB[1], **({} if english else {"calculator": False}),
                     mastery={k: ([m[1] for m in v] if k == "mistakes" else v[1]) for k, v in MASTERY.items()})
    _sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import bank_json
    bank_json.write(bank, bank_path)
    if not english:
        tp = os.path.join(ROOT, "i18n", "bank-tables", course, f"{unit}.mn.json")
        json.dump(table_, open(tp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(tp, "a").write("\n")
    mp = os.path.join(ROOT, "data", "bank-manifest.json")
    man = json.load(open(mp, encoding="utf-8"))
    for t in man:
        if t["slug"] == bank["slug"]:
            t["problemCount"] = sum(len(f["variants"]) for f in bank["forms"])
            t["forms"] = [{"id": f["id"], "unit": f["unit"], "level": f["level"]} for f in bank["forms"]]
    json.dump(man, open(mp, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    open(mp, "a").write("\n")
    print(f"{course}/{unit}: {len(forms)} parts, {sum(len(p.kinds) for p in mod.PARTS)} kinds, {n} problems")


# --- Mongolian endings on changing numbers ---------------------------------
import sys as _sys  # noqa: E402

_sys.path.insert(0, os.path.join(ROOT, "scripts", "i18n"))
from mn_numerals import suffix as _suffix  # noqa: E402


def W(n, case):
    """A whole number in maths with its Mongolian ending: W(12, "gen") -> '$12$-ын'.
    Cases: gen, acc, dat, abl, com, ins. Never type an ending after a number that changes."""
    return f"${big(n)}$-{_suffix(int(n), case)}"


def pt(x, y):
    return f"({rat(x)},\\ {rat(y)})"
