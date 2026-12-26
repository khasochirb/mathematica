# -*- coding: utf-8 -*-
"""Graphs shared by the course banks: waves with multiples of π on the axis, curves with asymptotes and
holes, circles, ellipses and hyperbolas. Everything is drawn from its equation, so it is always to scale.

`gf` draws on geo_fig (any axis scale, π ticks). The others return `paths` for bank_kit.plane:
    plane(x=GX, y=GY, paths=branches(f, [2], GX, GY), verticals=[dict(x=2, dashed=True)], open=[(1, 3)])
`plane` draws dots for points=[…], empty rings for open=[…], and lines=[(m, b, None, True)] dashed.
"""
import math

from sympy import Rational as Q

from bank_kit import curve, geo_fig, note, plane, polygon, seg

GREY = "#c5cad3"


def pf(q):
    """q times pi as plain text for a figure."""
    q = Q(q)
    if q == 0:
        return "0"
    return ("−" if q < 0 else "") + ("" if abs(q.p) == 1 else str(abs(q.p))) + "π" + (f"/{q.q}" if q.q > 1 else "")


def dec_(v):
    return f"{float(v):g}"


def gf(fs, lo, hi, step, y, pi=True, ys=1, pts=None, hl=(), vd=(), nox=False, noy=False, every=1, shade=None, more=(), h=5.2, height=200, blue=(), names=("x", "y")):
    """Graphs on a grid. x runs from lo to hi, in multiples of pi when pi=True. fs take the real x.
    pts: {letter: (x in axis units, y)}, hl: horizontal lines, vd: dashed verticals, more: [(x1, y1, x2, y2, options)]."""
    lo, hi, step = Q(lo), Q(hi), Q(step)
    u, wide = (math.pi if pi else 1), 10.0
    X = lambda t: (float(t) - float(lo)) / float(hi - lo) * wide
    Y = lambda v: (float(v) - y[0]) / (y[1] - y[0]) * h
    p, o = {}, []

    def line(i, a, b, **kw):
        p[i + "s"], p[i + "e"] = a, b
        o.append(seg(i + "s", i + "e", **kw))
    if shade:
        f, a, b = shade
        ids = []
        for i in range(61):
            t = a + (b - a) * i / 60
            p[f"sh{i}"] = (X(t), Y(f(t * u)))
            ids.append(f"sh{i}")
        p["sha"], p["shb"] = (X(a), Y(0)), (X(b), Y(0))
        o.append(polygon("sha", *ids, "shb", fill=True))
    for i in range(int((hi - lo) / step) + 1):
        t = lo + i * step
        line(f"v{i}", (X(t), 0), (X(t), h), color=GREY)
        if not nox and i % every == 0:
            p[f"xl{i}"] = (X(t), -0.52)
            o.append(note(f"xl{i}", pf(t) if pi else dec_(t).replace("-", "−")))
    v = y[0]
    while v <= y[1]:
        line(f"h{v}", (0, Y(v)), (wide, Y(v)), color=GREY)
        if not noy:
            p[f"yl{v}"] = (-0.5, Y(v))
            o.append(note(f"yl{v}", str(v).replace("-", "−")))
        v += ys
    base = Y(0) if y[0] <= 0 <= y[1] else 0
    left = X(0) if lo <= 0 else 0
    line("ax", (0, base), (wide + .35, base))
    line("ay", (left, 0), (left, h + .3))
    p["nx"], p["ny"] = (wide + .45 + .16 * len(names[0]), base), (left, h + .72)
    o += [note("nx", names[0]), note("ny", names[1])]
    for j, k in enumerate(hl):
        line(f"k{j}", (0, Y(k)), (wide, Y(k)), color="blue")
    for j, k in enumerate(vd):
        line(f"d{j}", (X(k), 0), (X(k), h), dashed=True)
    for j, (a, b, c, d, kw) in enumerate(more):
        line(f"m{j}", (X(a), Y(b)), (X(c), Y(d)), **kw)
    for j, f in enumerate(fs):
        for r, run in enumerate(curve(f, (float(lo) * u, float(hi) * u), y, 160)):
            ids = []
            for i, (a, b) in enumerate(run):
                p[f"c{j}_{r}_{i}"] = (X(a / u), Y(b))
                ids.append(f"c{j}_{r}_{i}")
            o.append(polygon(*ids, *ids[-2:0:-1], color="blue" if j in blue else "accent"))
    for k, (a, b) in (pts or {}).items():
        p[k] = (X(a), Y(b))
    return geo_fig(p, o, show=tuple(pts or ()), height=height)


def two(a, b):
    """Two graphs in two colours: plane(x=GX, y=GY, **two(curve(f, GX, GY), curve(g, GX, GY))). The second is blue."""
    return {"paths": a + b, "blue": list(range(len(a), len(a) + len(b)))}


def branches(f, poles, x, y, e=0.02, n=160):
    """The graph of f with a break at every x in poles, so that nothing joins across an asymptote."""
    cuts = [x[0]] + sorted(float(p) for p in poles if x[0] < p < x[1]) + [x[1]]
    out = []
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        lo, hi = a + (e if i else 0), b - (e if i < len(cuts) - 2 else 0)
        out += curve(f, (lo, hi), y, n)
    return out


def rational(top, bottom, x, y, holes=(), slant=None, points=(), **kw):
    """y = top(t)/bottom(t) with its asymptotes dashed, from the zeros of the bottom: top and bottom are
    coefficient lists, highest power first, with NO common factor. holes: x values of removable gaps, drawn as
    rings. slant: (m, b) of the slant or, with m = 0, horizontal asymptote; leave it out if the pupil must find it."""
    import numpy as np
    P = lambda c, t: float(np.polyval([float(v) for v in c], t))
    poles = sorted({round(float(r.real), 9) for r in np.roots([float(v) for v in bottom]) if abs(r.imag) < 1e-9})
    f = lambda t: None if abs(P(bottom, t)) < 1e-9 else P(top, t) / P(bottom, t)
    assert all(abs(P(top, p)) > 1e-9 for p in poles), "cancel the common factor and name the hole instead"
    rings = [(float(h), round(f(h), 6)) for h in holes]
    return plane(x=x, y=y, paths=branches(f, poles, x, y), verticals=[dict(x=p, dashed=True) for p in poles if x[0] < p < x[1]],
                 **({"lines": [(slant[0], slant[1], None, True)]} if slant else {}), **({"open": rings} if rings else {}), **({"points": list(points)} if points else {}), **kw)


def ellipse(h, k, a, b, n=72):
    """The ellipse (or circle) with centre (h, k) and half axes a (across) and b (up), as one path."""
    return [[(round(h + a * math.cos(2 * math.pi * i / n), 4), round(k + b * math.sin(2 * math.pi * i / n), 4)) for i in range(n + 1)]]


def hyperbola(h, k, a, b, x, y, up=False, n=60):
    """Both branches of (x-h)^2/a^2 - (y-k)^2/b^2 = 1 inside the grid, or (y-k)^2/a^2 - (x-h)^2/b^2 = 1 with up=True.
    Its asymptotes have slopes ±b/a, or ±a/b with up=True."""
    out = []
    for s in (1, -1):
        run = []
        for i in range(-n * 4, n * 4 + 1):
            t = 3.2 * i / (n * 4)
            u, v = s * a * math.cosh(t), b * math.sinh(t)
            p = (h + v, k + u) if up else (h + u, k + v)
            if x[0] <= p[0] <= x[1] and y[0] <= p[1] <= y[1]:
                run.append((round(p[0], 4), round(p[1], 4)))
        if len(run) > 1:
            out.append(run[::2] if run[-1] == run[::2][-1] else run[::2] + [run[-1]])
    return out


def sideways(h, k, p, x, y, n=80):
    """The parabola (y-k)^2 = 4p(x-h), opening right for p > 0 and left for p < 0, as one path."""
    pts = []
    for i in range(n + 1):
        v = y[0] + (y[1] - y[0]) * i / n
        u = h + (v - k) ** 2 / (4 * p)
        if x[0] <= u <= x[1]:
            pts.append((round(u, 4), round(v, 4)))
    return [pts]


def between(f, g, a, b, n=60):
    """The region between two graphs from x = a to x = b, for plane(regions=[between(f, g, a, b)]).
    Use g = lambda t: 0 for the area under one curve. Give each part of its own when the graphs cross."""
    t = [a + (b - a) * i / n for i in range(n + 1)]
    return [(round(u, 4), round(float(f(u)), 4)) for u in t] + [(round(u, 4), round(float(g(u)), 4)) for u in reversed(t)]


def strips(f, a, b, n, at=0):
    """n equal rectangles under the graph of f from a to b, for plane(regions=strips(...)). The height is taken
    at the left end (at=0), the middle (at=0.5) or the right end (at=1) of each strip."""
    w = (b - a) / n
    out = []
    for i in range(n):
        u, h = a + i * w, float(f(a + (i + at) * w))
        out.append([(round(u, 4), 0), (round(u, 4), round(h, 4)), (round(u + w, 4), round(h, 4)), (round(u + w, 4), 0)])
    return out


def touching(f, slope, a):
    """The tangent line at x = a as (m, b), for plane(lines=[touching(f, slope, a)]). slope is the derivative AT a, a number."""
    return (float(slope), float(f(a)) - float(slope) * a)


def bars(f, a, b, n, x, y, at=0):
    """The graph of f with its n rectangles shaded and edged in blue: plane(x=GX, y=GY, **bars(f, 0, 4, 4, GX, GY, at=1))."""
    rects = strips(f, a, b, n, at)
    c = curve(f, x, y)
    return {"paths": c + rects, "blue": list(range(len(c), len(c) + n)), "regions": rects}


def pieces(parts, y):
    """A graph in pieces that are never joined across a jump: plane(paths=pieces([(f, -6, 1), (g, 1, 6)], GY),
    open=[(1, 2)], points=[(1, 3)])."""
    return [p for f, a, b in parts for p in curve(f, (a, b), y)]
