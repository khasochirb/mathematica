# -*- coding: utf-8 -*-
"""Vectors and matrices for the banks: how they are written (x, y) and drawn. Used by scripts/pb/gvectors_matrices/."""
import math
import re

import sympy as sp

from bank_kit import flat, geo_fig, note, plane, polygon, rat, seg


def ex(v):
    """An exact value as LaTeX: 3, -\\frac{1}{2}, 2\\sqrt{5}; a string (a letter, an expression) is kept."""
    if isinstance(v, str):
        return v
    v = sp.nsimplify(v)
    return rat(v) if v.is_Rational else re.sub(r"^- ", "-", sp.latex(v))


def vc(*c):
    """Components as this course writes them, without dollars: vc(3, -4) is (3,\\ -4)."""
    return "(" + ",\\ ".join(ex(x) for x in c) + ")"


def ov(ab):
    return "\\overrightarrow{%s}" % ab


def mat(*rows):
    """A matrix without dollars: mat((1, 2), (3, 4)); entries are numbers or LaTeX strings. One matrix alone as a key
    is answered in a grid of boxes on the site, so a key is always the matrix itself, no factor before it."""
    assert len({len(r) for r in rows}) == 1
    return "\\begin{pmatrix} " + " \\\\ ".join(" & ".join(ex(x) for x in r) for r in rows) + " \\end{pmatrix}"


def col(*c):
    """A column: col(3, 4)."""
    return mat(*[(x,) for x in c])


def aug(*rows):
    """An augmented matrix; the last entry of a row stands after the bar."""
    n = len(rows[0]) - 1
    return "\\left(\\begin{array}{%s|c} " % ("c" * n) + " \\\\ ".join(" & ".join(ex(x) for x in r) for r in rows) + " \\end{array}\\right)"


def arrow(a, b, size=0.42):
    """Two paths for plane(paths=…): the shaft and the head of the vector from a to b."""
    assert a != b
    d = math.atan2(b[1] - a[1], b[0] - a[0])
    e = [(round(b[0] - size * math.cos(d + s * .45), 3), round(b[1] - size * math.sin(d + s * .45), 3)) for s in (1, -1)]
    return [[tuple(a), tuple(b)], [e[0], tuple(b), e[1]]]


def vectors(x, y, arrows, points=(), blue=(), **kw):
    """A grid with vectors: arrows=[(start, end), …] on grid points, blue: the numbers of the arrows drawn blue.
    Name a vector by lettered points at its ends: points=[(0, 0, "O"), (3, 2, "A")]. size of the head follows the grid."""
    size = .05 * max(x[1] - x[0], y[1] - y[0])
    ps = [p for a, b in arrows for p in arrow(a, b, size)] + [list(p) for p in kw.pop("paths", [])]
    return plane(x=x, y=y, paths=ps, points=list(points), **({"blue": [k for i in blue for k in (2 * i, 2 * i + 1)]} if blue else {}), **kw)


def garrow(pts, a, b, label=None, size=None, **kw):
    """The same arrow for geo_fig, between two named points; adds the points of the head to pts. Give the objects list
    `*garrow(pts, "A", "B", "a")` BEFORE pts goes into geo_fig."""
    (x, y), (p, q) = pts[a], pts[b]
    if size is None:
        xs, ys = zip(*[v for k, v in pts.items() if not k.startswith("_h")])
        size = .06 * max(max(xs) - min(xs), max(ys) - min(ys))
    d = math.atan2(q - y, p - x)
    out = [seg(a, b, label, **kw)]
    for i, s in enumerate((1, -1)):
        k = f"_h{a}{b}{i}"
        pts[k] = (p - size * math.cos(d + s * .45), q - size * math.sin(d + s * .45))
        out.append(seg(k, b, **{t: w for t, w in kw.items() if t == "color"}))
    return out


def images(shape, M, x, y, shift=(0, 0), names="", other=None, **kw):
    """A polygon on grid points (orange) and its image under the 2x2 matrix M then the shift (blue).
    names="ABC" letters the corners A, B, C and, on the image, A', B', C'. other: a second image polygon instead of M."""
    im = other or [(M[0][0] * p + M[0][1] * q + shift[0], M[1][0] * p + M[1][1] * q + shift[1]) for p, q in shape]
    assert all(x[0] <= p <= x[1] and y[0] <= q <= y[1] for p, q in [*shape, *im]), f"off the grid: {im}"
    pts = [(p, q, n) for (p, q), n in zip(shape, names)] + [(p, q, n + "'") for (p, q), n in zip(im, names)]
    return plane(x=x, y=y, paths=[[*shape, shape[0]], [*im, im[0]]], blue=[1], points=pts, **kw)


def basis(M, x, y, **kw):
    """Where the matrix M sends (1, 0), orange, and (0, 1), blue: its two columns."""
    f = lambda p, q: (M[0][0] * p + M[0][1] * q, M[1][0] * p + M[1][1] * q)
    return vectors(x, y, [((0, 0), f(1, 0)), ((0, 0), f(0, 1))], blue=[1], **kw)


def space(points, size, objects=None, ticks=True, letters=None, legs=(), height=230):
    """Axes in space, drawn as solids are here: x to the right, y away from us, z up.
    points: {"A": (x, y, z), …}; size: how far the three axes go, (4, 3, 5); letters: which points show (all).
    legs: ids whose coordinates are shown by a dashed path along x, then y, then up.
    objects(pts) may add seg, polygon or garrow between the points; O is the origin."""
    X, Y, Z = size
    P = {"O": (0, 0, 0), "_x": (X, 0, 0), "_y": (0, Y, 0), "_z": (0, 0, Z), **points}
    obj3 = [("O", "_x"), ("O", "_y"), ("O", "_z")]
    dash = []
    for k in legs:
        a, b, c = points[k]
        P[f"_{k}1"], P[f"_{k}2"] = (a, 0, 0), (a, b, 0)
        dash += [(f"_{k}1", f"_{k}2"), ("O", f"_{k}2"), (f"_{k}2", k)] if a and b and c else []
    marks = []
    if ticks:
        for ax, n in enumerate(size):
            for i in range(1, int(n)):
                p = [0, 0, 0]
                p[ax] = i
                P[f"_t{ax}{i}"] = tuple(p)
                marks.append(f"_t{ax}{i}")
    pts = {k: flat(p) for k, p in P.items()}
    unit = .06 * max(size)
    objs = []
    for a, b in obj3:
        objs += garrow(pts, a, b, color="var(--fg-3)", size=unit)
    for k in marks:
        x, y = pts[k]
        pts[k + "a"], pts[k + "b"] = ((x, y - unit * .35), (x, y + unit * .35)) if k[2] != "2" else ((x - unit * .35, y), (x + unit * .35, y))
        objs.append(seg(k + "a", k + "b", color="var(--fg-3)"))
        del pts[k]
    for a, b in dash:
        objs.append(seg(a, b, dashed=True, color="var(--fg-3)"))
    for k, t in (("_x", "x"), ("_y", "y"), ("_z", "z")):
        x, y = pts[k]
        pts[k + "n"] = (x + unit * (1 if t != "z" else .9), y + (unit * .9 if t == "y" else 0))
        objs.append(note(k + "n", t))
    if objects:
        objs += objects(pts)
    return geo_fig(pts, objs, show=[k for k in (letters or [*points, "O"]) if k in pts], height=height)
