# -*- coding: utf-8 -*-
"""IB Mathematics AA SL · Geometry and trigonometry (English only).

Skill: find lengths, angles, areas and volumes in the plane and in space, work
in radians, use exact values and identities, and describe anything that repeats
with a sine or cosine function.
What goes wrong: the half-side taken for the half-diagonal, a joint counted in
a surface, 89 - 80cos 60 read as 9cos 60, the second angle of the sine rule
lost, bearings turned the wrong way, degrees put into r*theta, the sign of the
quadrant forgotten, b read as the period, one solution given where there are two.
Can do it: draw the triangle hidden in a solid, a journey or a circle, turn a
repeating situation into a model, and find every solution in a given interval.
"""
import math
import re
from decimal import ROUND_HALF_UP, Decimal

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, ang, arc, circle, curve, geo_fig, plane, polygon, rat, seg, sg

ENGLISH = True
UNIT, PREFIX = "geometry-and-trigonometry", "ibsl-gt"
TITLE = "Geometry & Trigonometry"
BLURB = "Points and solids in space, the sine and cosine rules, bearings, radians, exact values, identities, trigonometric graphs and models, and equations with every solution found."
MASTERY = {
    "skill": "Find lengths, angles, areas and volumes in two and three dimensions, work in radians, and use trigonometric functions, identities and equations.",
    "mistakes": [
        "Using half of the side of a square base where half of the diagonal is needed.",
        "Reading $89 - 80\\cos 60^\\circ$ as $9\\cos 60^\\circ$ in the cosine rule.",
        "Giving only the acute angle when the sine rule allows an obtuse one too.",
        "Putting an angle in degrees into $l = r\\theta$ or $A = \\frac{1}{2}r^2\\theta$.",
        "Taking a square root without looking at the quadrant for the sign.",
        "Stopping at the one solution that the calculator shows.",
    ],
    "canDo": "Find the triangle hidden in a solid, a journey or a circle, build a sine or cosine model from a description, and give all solutions of an equation in the stated interval.",
}
WHY.update({
    "no-root": "That is the square of the length. The square root still has to be taken.",
    "add-lengths": "The lengths were added. The theorem is about their squares.",
    "half-side": "Half of the side was used. The line from the centre of a square to a corner is half of the diagonal.",
    "flipped": "The ratio is upside down.",
    "half": "That is half of the answer.",
    "double": "That is twice the answer.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "one-of-two": "There is one more value. It is missing here.",
    "sign": "The sign is wrong. Look at the quadrant.",
    "cos-sign": "The sign of the cosine term in the cosine rule is wrong.",
    "pythagoras": "Pythagoras works only when the angle between the two sides is a right angle.",
    "wrong-trig": "The wrong ratio was used. Name the sides again: opposite, adjacent, hypotenuse.",
    "joint": "The faces that are glued together are not on the outside.",
    "third": "The factor $\\frac{1}{3}$ was left out.",
    "back-bearing": "The direction is wrong. Draw a north line at the point where you stand.",
    "arc-area": "The arc length and the area are mixed up.",
    "straight-sides": "The straight parts of the boundary also belong to the perimeter.",
    "swap-xy": "Cosine is the $x$-coordinate and sine is the $y$-coordinate. They are mixed up.",
    "b-as-period": "$b$ is not the period. The period is $\\frac{2\\pi}{b}$.",
    "times-b": "The angle was multiplied by $b$ where it should be divided.",
    "whole-swing": "The amplitude is half of the distance from the lowest to the highest value.",
    "wrong-start": "Look at the starting value: the graph of cosine starts at its highest point and minus cosine at its lowest.",
    "wrong-interval": "Check the interval. Every solution must lie in it.",
    "not-divided": "These are the values of the angle inside the function. They still have to be divided.",
    "example": "Test the statement on two different angles.",
    "ends": "Look again at the end values.",
    "arith": "There is a slip in the calculation. Check it again.",
})

pi, rt = sp.pi, sp.sqrt


# --- helpers ---------------------------------------------------------------
def L(v):
    """A value in LaTeX, minus terms last: 12π - 18√3, 2 + √3."""
    v = sp.nsimplify(v)
    if v.is_Add:
        n, dn = sp.fraction(sp.together(v))
        if dn != 1 and dn.is_Rational and not v.has(sp.pi):
            return "\\frac{%s}{%s}" % (L(sp.expand(n)), dn)
        key = lambda t: (t.could_extract_minus_sign(), not t.has(sp.pi), not t.is_Rational)
        out = ""
        for t in sorted(v.args, key=key):
            neg = t.could_extract_minus_sign()
            out += (" - " if neg else " + ") * bool(out) + ("-" if neg and not out else "") + L(-t if neg else t)
        return out
    return re.sub(r"^- ", "-", sp.latex(v)).replace(" \\sqrt", "\\sqrt").replace(" \\pi", "\\pi")


def m(v):
    return f"${L(v)}$"


def dm(v):
    return f"${v}$"


def dg(v):
    return f"{v}^\\circ"


def s3(v):
    """Three significant figures, refused when a rounded step could change the last one."""
    v = float(v)
    e = 2 - math.floor(math.log10(abs(v)))
    x = abs(v) * 10**e
    assert abs(x - math.floor(x) - 0.5) > 0.02, ("too close to a rounding edge", v)
    t = Decimal(repr(v)).quantize(Decimal(1).scaleb(-e), ROUND_HALF_UP)
    return format(t, "f") if e > 0 else str(int(t))


def s3w(v):
    """The same for a wrong value: no refusal."""
    try:
        return s3(v)
    except AssertionError:
        return s3(v * 1.0004)


def N(st, key, wrong, why, hint, check, fig=None, f=m):
    """E for a numerical answer: wrong values equal to the key are dropped."""
    seen, out = [sp.nsimplify(key)], []
    for w in wrong:
        v = sp.nsimplify(w[0])
        if any(abs(float(v) - float(s)) < 1e-9 for s in seen):
            continue
        seen.append(v)
        out.append((f(v), *w[1:]))
    return E(st, f(key), out, why, hint, check, fig)


def cut3(v):
    """The first three figures of a value, cut off, for writing 7.66…"""
    e = 2 - math.floor(math.log10(v))
    return f"{math.floor(v * 10**e) / 10**e:.{max(e, 0)}f}"


def G(st, v, wrong, why, hint, expr, fig=None, deg=False):
    """A calculator answer to three significant figures; expr is the same value for sympy."""
    k = s3(v)
    f = (lambda t: f"${t}^\\circ$") if deg else dm
    out, seen = [], [float(k)]
    for w in wrong:
        if w[0] is None or w[0] <= 0:
            continue
        t = s3w(w[0])
        if any(abs(float(t) - x) < 0.004 * x for x in seen):
            continue
        seen.append(float(t))
        out.append((f(t), *w[1:]))
    tol = Q(1, 2) / Q(10) ** (2 - math.floor(math.log10(v)))
    return E(st, f(k), out, why.replace("@", k), hint, [f"Abs({expr} - {S(Q(k))}) < {S(tol)}"] if isinstance(expr, str) else [f"Abs({x} - {S(Q(k))}) < {S(tol)}" for x in expr], fig)


def lst(vs, f=L):
    return "$" + ",\\ ".join(f(v) for v in vs) + "$"


def p3(p, f=L):
    return "(" + ",\\ ".join(f(v) for v in p) + ")"


def b3(v):
    """A three-figure bearing."""
    return f"{int(v) % 360:03d}^\\circ"


R_ = math.radians
sin_, cos_, tan_ = (lambda a: math.sin(R_(a))), (lambda a: math.cos(R_(a))), (lambda a: math.tan(R_(a)))
D_ = lambda e: f"({e}*180/pi)"  # radians to degrees, for sympy
r_ = lambda a: f"({a}*pi/180)"
HAT = lambda a, b, c: f"{a}\\hat{{{b}}}{c}"


# --- figures ---------------------------------------------------------------
def draw(pts, objs, show=(), height=190, size=9):
    """geo_fig with every length, radii too, brought to a readable size."""
    xs, ys = [float(x) for x, _ in pts.values()], [float(y) for _, y in pts.values()]
    for o in objs:
        if o["kind"] == "circle":
            x, y = map(float, pts[o["at"]])
            xs += [x - o["r"], x + o["r"]]
            ys += [y - o["r"], y + o["r"]]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    return geo_fig({i: (float(x) * k, float(y) * k) for i, (x, y) in pts.items()}, [{**o, "r": o["r"] * k} if "r" in o else o for o in objs], show=show, height=height)


def on(r, deg, c=(0, 0)):
    return float(c[0]) + float(r) * cos_(deg), float(c[1]) + float(r) * sin_(deg)


def ob(x, y, z):
    """A point of space on the page: x to the right, y into the page, z up."""
    return x + 0.42 * y, 0.34 * y + z


def ell(pts, tag, rx, y, squash=0.28, lo=0, hi=360, n=36):
    """Points of an ellipse arc added to pts; returns their ids."""
    ids = []
    for i in range(n + 1):
        a = lo + (hi - lo) * i / n
        pts[f"{tag}{i}"] = (rx * cos_(a), y + rx * squash * sin_(a))
        ids.append(f"{tag}{i}")
    return ids


def there(ids, **kw):
    """An open curve: there and back along the same points."""
    return polygon(*ids, *ids[-2:0:-1], **kw)


def rim(pts, tag, rx, y, squash=0.28):
    """The base circle of an upright solid: front solid, back dashed."""
    f = ell(pts, tag + "f", rx, y, squash, 180, 360)
    b = ell(pts, tag + "b", rx, y, squash, 0, 180)
    return [there(f), *[seg(b[i], b[i + 2], dashed=True) for i in range(0, 36, 4)]]


def pyramid(s, h, extra=lambda M: [], show="VABCDO"):
    """A right square pyramid VABCD with centre O and M the midpoint of BC."""
    c = {"A": (0, 0, 0), "B": (s, 0, 0), "C": (s, s, 0), "D": (0, s, 0), "O": (s / 2, s / 2, 0), "V": (s / 2, s / 2, h), "M": (s, s / 2, 0)}
    pts = {k: ob(*v) for k, v in c.items() if k in show or k in "VABCDO"}
    return draw(pts, [seg("A", "B"), seg("B", "C"), seg("C", "D", dashed=True), seg("D", "A", dashed=True), seg("V", "A"), seg("V", "B"), seg("V", "C"), seg("V", "D", dashed=True), *extra(c)], show=show, height=200)


def cuboid(a, b, c, objs=(), show="", extra=None, names="ABCDEFGH", height=200):
    """names: A front left, B front right, C back right, D back left at the bottom, then the same on top."""
    p = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    pts = {n: ob(*q) for n, q in zip(names, p)}
    pts.update({k: ob(*v) for k, v in (extra or {}).items()})
    n = names
    e = [seg(n[0], n[1]), seg(n[1], n[2]), seg(n[2], n[3], dashed=True), seg(n[3], n[0], dashed=True), seg(n[0], n[4]), seg(n[1], n[5]), seg(n[2], n[6]), seg(n[3], n[7], dashed=True), seg(n[4], n[5]), seg(n[5], n[6]), seg(n[6], n[7]), seg(n[7], n[4])]
    return draw(pts, [*e, *objs], show=show or names, height=height)


def pf(q):
    """q times pi as plain text for a figure: 3π/4."""
    q = Q(q)
    if q == 0:
        return "0"
    t = "π" if abs(q.p) == 1 else f"{abs(q.p)}π"
    return ("−" if q < 0 else "") + t + (f"/{q.q}" if q.q > 1 else "")


GREY = "#c5cad3"


def tw(fs, hi, step, y, pts=None, every=1, ks=(), lo=0, dash=()):
    """Graphs over lo·π ≤ x ≤ hi·π with multiples of π on the axis. pts = {"P": (x/π, y)}, ks = horizontal lines."""
    lo, hi, step = Q(lo), Q(hi), Q(step)
    W, H = 10.0, 5.2
    X = lambda t: (float(t) - float(lo)) / float(hi - lo) * W
    Y = lambda v: (float(v) - y[0]) / (y[1] - y[0]) * H
    P_, O = {}, []

    def line(i, a, b, **kw):
        P_[i + "s"], P_[i + "e"] = a, b
        O.append(seg(i + "s", i + "e", **kw))
    n = int((hi - lo) / step)
    for i in range(n + 1):
        t = lo + i * step
        line(f"v{i}", (X(t), 0), (X(t), H), color=GREY)
        if i % every == 0:
            line(f"vl{i}", (X(t) - .1, 0), (X(t) + .1, 0), label=pf(t), bare=True)
    for v in range(y[0], y[1] + 1):
        line(f"h{v}", (0, Y(v)), (W, Y(v)), color=GREY)
        line(f"hl{v}", (0, Y(v) - .1), (0, Y(v) + .1), label=str(v).replace("-", "−"), bare=True)
    line("ax", (0, Y(0) if y[0] <= 0 else 0), (W, Y(0) if y[0] <= 0 else 0))
    line("ay", (X(0), 0), (X(0), H))
    for j, k in enumerate(ks):
        line(f"k{j}", (0, Y(k)), (W, Y(k)), color="blue")
    for j, f in enumerate(fs):
        ids = []
        for i in range(121):
            t = float(lo) + float(hi - lo) * i / 120
            P_[f"c{j}_{i}"] = (X(t), Y(f(t * math.pi)))
            ids.append(f"c{j}_{i}")
        O.append(there(ids, color="accent"))
    for k, (a, b) in (pts or {}).items():
        P_[k] = (X(a), Y(b))
    return geo_fig(P_, O, show=tuple(pts or ()), height=200)


def ucirc(degs, objs=(), extra=None, show="", r=4):
    """A circle about the origin with axes; degs = {"P": angle}."""
    p = {"O": (0, 0), "l": (-r - .5, 0), "r": (r + .5, 0), "d": (0, -r - .5), "u": (0, r + .5), **{k: on(r, v) for k, v in degs.items()}, **(extra or {})}
    return geo_fig(p, [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, circle("O", r), *objs], show=show or "O" + "".join(degs), height=200)


# ---------------------------------------------------------------- A
A = Part("A", 1, "Points in space", "Work with the three coordinates one at a time.",
         "Use distance and midpoint in three dimensions, and work back from them to unknown coordinates.",
         "$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2 + (z_2 - z_1)^2}$. A midpoint is the average of the end points, coordinate by coordinate.")


@A.kind("reverse", 1, [((2, -5, 4), (5, 1, 1)), ((-3, 4, 0), (1, 2, -5)), ((6, 0, -7), (2, -3, -4))])
def _(a, mm):
    b = [2 * y - x for x, y in zip(a, mm)]
    w = lambda v: f"${p3(v)}$"
    return E(f"The midpoint of $[AB]$ is $M{p3(mm)}$, and $A$ has coordinates ${p3(a)}$. Find the coordinates of $B$.", w(b),
             [(w([Q(x + y, 2) for x, y in zip(a, mm)]), "stops-early", "That is the midpoint of $[AM]$. $M$ is already the midpoint of $[AB]$."), (w([y - x for x, y in zip(a, mm)]), "stops-early", "That is the step from $A$ to $M$. It still has to be made once more from $M$."), (w([2 * x - y for x, y in zip(a, mm)]), "sign", "That point is on the other side of $A$.")],
             f"From $A$ to $M$ the coordinates change by ${', '.join(str(y - x) for x, y in zip(a, mm))}$. Make the same step again from $M$: $B{p3(b)}$.",
             "What is the step from $A$ to $M$ in each coordinate?", [f"Eq(Rational(({x})+({z}),2), {y})" for x, y, z in zip(a, mm, b)])


@A.kind("reverse", 2, [((1, -2), (4, 2), 5, 13), ((-3, 0), (3, 2), -1, 7), ((5, 1), (3, 4), 4, 7)])
def _(p, q, c, d):
    u, v = q[0] - p[0], q[1] - p[1]
    e2 = d * d - u * u - v * v
    e = int(rt(e2))
    return E(f"The distance between the points $A({p[0]},\\ {p[1]},\\ k)$ and $B({q[0]},\\ {q[1]},\\ {c})$ is ${d}$. Find both possible values of $k$.", lst([c - e, c + e]),
             [(f"${c + e}$", "one-of-two"), (lst([-e, e]), "stops-early", f"These are the possible differences between $k$ and ${c}$."), (lst([c - e2, c + e2]), "no-root", "The square root of the difference was not taken.")],
             f"${u if u > 0 else f'({u})'}^2 + {v}^2 + (k {sg(-c)})^2 = {d}^2$, so $(k {sg(-c)})^2 = {e2}$ and $k {sg(-c)} = \\pm {e}$. Therefore $k = {c - e}$ or $k = {c + e}$.",
             "Square the distance formula. What is left for the third coordinate?", [f"Eq(({p[0]}-({q[0]}))**2+({p[1]}-({q[1]}))**2+({k}-({c}))**2, {d}**2)" for k in (c - e, c + e)])


@A.kind("figure", 2, [(4, 3, 6, "FG", (2, 3, 6)), (4, 2, 8, "BF", (4, 2, 4)), (3, 8, 12, "EF", (3, 4, 12))])
def _(a, b, c, ed, M_):
    # here O A B C is the base, D E F G the top: E above A, F above B, G above C
    d = int(rt(sum(x * x for x in M_)))
    full = rt(a * a + b * b + c * c)
    return N(f"The diagram shows a cuboid with $O$ at the origin, $A({a},\\ 0,\\ 0)$, $C(0,\\ {b},\\ 0)$ and $D(0,\\ 0,\\ {c})$. $M$ is the midpoint of $[{ed}]$. Find the length $OM$.", d,
             [(full, "stops-early", "That is the length $OF$. $M$ is not a corner of the cuboid."), (sum(M_), "add-lengths"), (d * d, "no-root"), (rt(M_[0]**2 + M_[1]**2), "arith", "The height of $M$ above the base was left out.")],
             f"$F$ is $({a},\\ {b},\\ {c})$, and $M$ is halfway along $[{ed}]$, so $M$ is ${p3(M_)}$. Then $OM = \\sqrt{{{M_[0]}^2 + {M_[1]}^2 + {M_[2]}^2}} = {d}$.",
             "Write down the coordinates of both ends of the edge first.", [f"Eq(sqrt(({M_[0]})**2+({M_[1]})**2+({M_[2]})**2), {d})"],
             cuboid(a, b, c, [seg("O", "M", color="accent")], show="OABCDEFGM", extra={"M": M_}, names="OABCDEFG"))


@A.kind("multi-step", 2, [((1, 0, 2), (4, 4, 2), (1, -2, 2)), ((-2, 3, 1), (2, 3, 6), (12, 4, -6)), ((0, 5, -1), (1, 4, 8), (8, -4, 1))])
def _(a, u, v):
    assert sum(x * y for x, y in zip(u, v)) == 0
    b = tuple(x + y for x, y in zip(a, u))
    c = tuple(x + y for x, y in zip(b, v))
    l1, l2 = (int(rt(sum(x * x for x in w))) for w in (u, v))
    ac = [c[i] - a[i] for i in range(3)]
    h2 = sum(x * x for x in ac)
    ar = Q(l1 * l2, 2)
    return N(f"Triangle $ABC$ has vertices $A{p3(a)}$, $B{p3(b)}$ and $C{p3(c)}$. One of its angles is a right angle. Find the area of the triangle.", ar,
             [(2 * ar, "double"), (Q(l1**2 * l2**2, 2), "no-root", "The squares of the lengths were multiplied, not the lengths."), (l1 * rt(h2) / 2, "leg-as-hyp", "The two sides used do not meet at the right angle."), (l2 * rt(h2) / 2, "leg-as-hyp", "The two sides used do not meet at the right angle.")],
             f"$AB^2 = {l1*l1}$, $BC^2 = {l2*l2}$ and $AC^2 = {h2}$. Since ${l1*l1} + {l2*l2} = {h2}$, the right angle is at $B$. The area is $\\frac{{1}}{{2}} \\cdot {l1} \\cdot {l2} = {L(ar)}$.",
             "Find the squares of the three sides. Which two add up to the third?", [f"Eq({l1}**2+{l2}**2, " + "+".join(f"({c[i]}-({a[i]}))**2" for i in range(3)) + ")", "Eq(sqrt(" + "+".join(f"({b[i]}-({a[i]}))**2" for i in range(3)) + ")*sqrt(" + "+".join(f"({c[i]}-({b[i]}))**2" for i in range(3)) + f")/2, {S(ar)})"])


@A.kind("reverse", 3, [((1, 2, 4), (3, 0, 2), 2), ((2, 5, 1), (1, 3, 0), 1), ((-2, 1, 3), (2, 3, 5), 0)])
def _(a, b, i):
    ax = "xyz"[i]
    d2 = lambda p: sum(x * x for x in p)
    t = Q(d2(a) - d2(b), 2 * (a[i] - b[i]))
    at = lambda v: "$" + p3([v if j == i else 0 for j in range(3)]) + "$"
    ra, rb = d2(a) - a[i]**2, d2(b) - b[i]**2
    return E(f"The point $P$ lies on the ${ax}$-axis and is the same distance from $A{p3(a)}$ and $B{p3(b)}$. Find the coordinates of $P$.", at(t),
             [(at(Q(a[i] + b[i], 2)), "stops-early", f"That uses the middle of the two ${ax}$-coordinates only. The other coordinates also change the distances."), (at(-t), "sign", "The sign was lost when the equation was solved."), (at(2 * t), "double", f"The middle term of a square such as $(p {sg(-a[i])})^2$ has a factor $2$.")],
             f"Let the ${ax}$-coordinate of $P$ be $p$. Then ${ra} + (p {sg(-a[i])})^2 = {rb} + {'p^2' if b[i] == 0 else f'(p {sg(-b[i])})^2'}$. The $p^2$ terms cancel, and $p = {t}$. So $P$ is {at(t)}.",
             f"Two coordinates of a point on the ${ax}$-axis are zero. Make $PA^2$ and $PB^2$ equal.", [f"Eq({ra}+({t}-({a[i]}))**2, {rb}+({t}-({b[i]}))**2)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Volume and surface area", "For a surface, count only what you can touch from outside.",
         "Use the formulas for pyramids, cones and spheres in combined solids and backwards.",
         "Cone: $V = \\frac{1}{3}\\pi r^2 h$, curved surface $\\pi rl$. Sphere: $V = \\frac{4}{3}\\pi r^3$, surface $4\\pi r^2$. Pyramid: $V = \\frac{1}{3}Ah$.")


@B.kind("figure", 1, [(5, 12), (9, 12), (8, 15)])
def _(r, h):
    l = int(rt(r * r + h * h))
    pts = {"V": (0, h), "O": (0, 0), "P": (r, 0), "Q": (-r, 0)}
    ob_ = rim(pts, "e", r, 0)
    return N(f"A solid cone has radius ${r}$ cm and height ${h}$ cm. Find its total surface area in cm², in terms of $\\pi$.", pi * r * (l + r),
             [(pi * r * l, "stops-early", "That is the curved surface only. A solid cone also has a base."), (pi * r * (h + r), "arith", "The formula $\\pi rl$ needs the slant height $l$, not the height."), (pi * r * r * h / 3, "arc-area", "That is the volume.")],
             f"The slant height is $l = \\sqrt{{{r}^2 + {h}^2}} = {l}$. The curved surface is $\\pi \\cdot {r} \\cdot {l} = {r*l}\\pi$ and the base is ${r*r}\\pi$. Together ${r*(l+r)}\\pi$ cm².",
             "Find the slant height first. Then count the parts of the surface.", [f"Eq(pi*{r}*sqrt({r}**2+{h}**2)+pi*{r}**2, {r*(l+r)}*pi)"],
             draw({**pts, "i": (-r * 1.25, 0), "j": (-r * 1.25, h), "k": (0, -r * .33), "l": (r, -r * .33)}, [*ob_, seg("V", "P"), seg("V", "Q"), seg("O", "V", dashed=True), seg("O", "P", dashed=True), seg("i", "j", f"{h} cm", color="blue"), seg("k", "l", f"{r} cm", color="blue"), ang("O", "P", "V", right=True)], show="", height=200))


@B.kind("reverse", 2, [(Q(5),), (Q(4),), (Q(5, 2),)])
def _(k):
    kt = f"{float(k):g}"
    r = 3 * k
    f = lambda v: f"${float(v):g}$" if Q(v).q in (1, 2) else m(v)
    return N(f"The volume of a sphere in cm³ is ${kt}$ times its surface area in cm². Find the radius of the sphere in cm.", r,
             [(Q(k), "third", f"Dividing $\\frac{{4}}{{3}}\\pi r^3$ by $4\\pi r^2$ leaves $\\frac{{r}}{{3}}$, not $r$."), (6 * Q(k), "double", "That is the diameter."), (Q(k) / 3, "flipped", "The factor $3$ is on the wrong side of the equation."), (Q(3) / k, "flipped")],
             f"$\\frac{{4}}{{3}}\\pi r^3 = {kt} \\cdot 4\\pi r^2$. Divide both sides by $4\\pi r^2$: $\\frac{{r}}{{3}} = {kt}$, so $r = {float(r):g}$ cm.",
             "Write both formulas with $r$ and divide one by the other.", [f"Eq(Rational(4,3)*pi*{S(r)}**3, {S(Q(k))}*4*pi*{S(r)}**2)"], f=f)


@B.kind("figure", 2, [(3, 10), (5, 4), (6, 9)])
def _(r, h):
    v = 2 * r * h + 3 * r * r
    pts = {"a": (-r, 0), "b": (r, 0), "c": (r, h), "d": (-r, h), "o": (0, 0), "t": (0, h)}
    bot, top = rim(pts, "e", r, 0), rim(pts, "g", r, h)
    dome = ell(pts, "s", r, h, 1, 0, 180)
    pts.update({"k": (0, -r * .36), "l": (r, -r * .36)})
    return N(f"A solid is made by gluing a hemisphere of radius ${r}$ cm onto one end of a cylinder with radius ${r}$ cm and height ${h}$ cm. Find the total surface area of the solid in cm², in terms of $\\pi$.", v * pi,
             [((2 * r * h + 5 * r * r) * pi, "joint", "The two flat circles that are glued together are not on the outside."), ((2 * r * h + 4 * r * r) * pi, "joint", "The top circle of the cylinder is covered by the hemisphere."), ((2 * r * h + 2 * r * r) * pi, "stops-early", "The flat circle at the bottom was left out.")],
             f"Outside there are three parts: the side of the cylinder $2\\pi \\cdot {r} \\cdot {h} = {2*r*h}\\pi$, the bottom circle ${r*r}\\pi$ and half of a sphere $2\\pi \\cdot {r}^2 = {2*r*r}\\pi$. Together ${v}\\pi$ cm².",
             "Imagine painting the solid. Which faces get paint?", [f"Eq(2*pi*{r}*{h}+pi*{r}**2+4*pi*{r}**2/2, {v}*pi)"],
             draw(pts, [*bot, *top, there(dome), seg("a", "d"), seg("b", "c", f"{h} cm"), seg("o", "b", dashed=True), seg("k", "l", f"{r} cm", color="blue")], show="", height=210))


@B.kind("modelling", 2, [(6, 12, 3), (8, 9, 2), (10, 27, 3)])
def _(r, h, d):
    q = Q(d, 2)
    n = Q(r * r * h) / (4 * q**3)
    assert n.q == 1
    return N(f"A solid metal cone has radius ${r}$ cm and height ${h}$ cm. It is melted, and all of the metal is made into small balls of diameter ${d}$ cm. How many balls are made?", n,
             [(3 * n, "third"), (n / 8, "diameter-radius", "The diameter was used as the radius."), (Q(r * r * h, 3) / q**3, "arith", "The factor $\\frac{4}{3}$ in the volume of a ball was left out."), (2 * n, "double")],
             f"The cone has volume $\\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {L(Q(r*r*h, 3))}\\pi$. A ball of radius ${L(q)}$ has volume $\\frac{{4}}{{3}}\\pi \\cdot {L(q) if q.q == 1 else f'\\left({L(q)}\\right)'}^3 = {L(Q(4, 3)*q**3)}\\pi$. The number of balls is ${n}$.",
             "The volume of metal does not change.", [f"Eq(Rational(1,3)*pi*{r}**2*{h}/(Rational(4,3)*pi*{S(q)}**3), {n})"])


@B.kind("figure", 3, [(270, 4, 12), (240, 5, 10), (135, 6, 9)])
def _(V, a, h):
    k = Q(a, h)
    v = V * (1 - k**3)
    r = h * .55
    pts = {"V": (0, h), "l": (-r, 0), "r": (r, 0), "p": (-r * float(k), h - a), "q": (r * float(k), h - a), "c": (0, h - a), "o": (0, 0)}
    objs = [*rim(pts, "e", r, 0), *rim(pts, "g", r * float(k), h - a)]
    return N(f"A cone of height ${h}$ cm has volume ${V}$ cm³. A plane parallel to the base cuts the cone at a distance of ${a}$ cm from the vertex, measured along the height. Find the volume of the part between the plane and the base in cm³.", v,
             [(V * (1 - k), "arith", "The volume does not grow in proportion to the height. The radius changes too."), (V * k**3, "stops-early", "That is the small cone that is cut off."), (V * (1 - k**2), "arith", "The square of the ratio is for areas.")],
             f"The small cone at the top is similar to the whole cone with ratio $\\frac{{{a}}}{{{h}}} = {L(k)}$. Its volume is $\\left({L(k)}\\right)^3 \\cdot {V} = {L(V*k**3)}$ cm³. The rest is ${V} - {L(V*k**3)} = {L(v)}$ cm³.",
             "The part that is cut off is a small cone similar to the large one. What happens to volumes when lengths are multiplied by $k$?", [f"Eq({V}-{V}*Rational({a},{h})**3, {v})"],
             draw({**pts, "i": (-r * 1.2, h - a), "j": (-r * 1.2, h), "k": (r * 1.2, 0), "m": (r * 1.2, h)}, [*objs, seg("V", "l"), seg("V", "r"), seg("V", "o", dashed=True), seg("i", "j", f"{a} cm", color="blue"), seg("k", "m", f"{h} cm", color="blue")], show="", height=200))


# ---------------------------------------------------------------- C
C = Part("C", 1, "Sine rule and cosine rule", "Look at what is given first: an opposite pair, two sides with the angle between them, or three sides.",
         "Choose the right rule for a triangle, use it exactly or with a calculator, and work back to an unknown side.",
         "$\\frac{a}{\\sin A} = \\frac{b}{\\sin B}$ for an opposite pair. $c^2 = a^2 + b^2 - 2ab\\cos C$ for two sides and the angle between them, or for three sides.")


@C.kind("figure", 1, [(10, 50, 8), (12, 35, 9), (9, 64, 11)])
def _(c, b, e):
    h, bd = c * sin_(b), c * cos_(b)
    v = math.degrees(math.atan2(h, e))
    return G(f"In triangle $ABC$, $D$ lies on $[BC]$ and $AD$ is perpendicular to $BC$. $AB = {c}$ cm, ${HAT('A', 'B', 'C')} = {b}^\\circ$ and $DC = {e}$ cm. Find ${HAT('A', 'C', 'B')}$ in degrees, correct to 3 significant figures.", v,
             [(90 - v, "wrong-trig", "That is the angle $DAC$."), (math.degrees(math.atan2(bd, e)), "wrong-trig", "$BD$ was found, but the triangle $ADC$ needs the height $AD$."), (math.degrees(math.atan2(c, e)), "wrong-trig", "$AB$ is not the height. Find $AD$ first."), (math.degrees(math.acos(min(e / c, h / c))) if e != c else None, "wrong-trig")],
             f"In triangle $ABD$: $AD = {c}\\sin {b}^\\circ = {cut3(h)}\\ldots$ cm. In triangle $ADC$: $\\tan C = \\frac{{AD}}{{{e}}}$, so $C = @^\\circ$. Keep the full value of $AD$ in the calculator.",
             "The height $AD$ belongs to both right-angled triangles.", D_(f"atan({c}*sin{r_(b)}/{e})"),
             draw({"B": (-bd, 0), "D": (0, 0), "C": (e, 0), "A": (0, h)}, [seg("B", "D"), seg("D", "C", f"{e} cm"), seg("A", "B", f"{c} cm"), seg("A", "C"), seg("A", "D", dashed=True), ang("D", "C", "A", right=True), ang("B", "D", "A", f"{b}°")], show="ABCD"), deg=True)


@C.kind("figure", 2, [(45, 60, 10), (30, 45, 8), (60, 45, 12)])
def _(a, b, s):
    v = sp.nsimplify(s * sp.sin(b * pi / 180) / sp.sin(a * pi / 180))
    c = 180 - a - b
    k = s / sin_(a)
    AB = k * sin_(c)
    pt_ = on(float(v), a)
    ex = {30: "\\frac{1}{2}", 45: "\\frac{\\sqrt{2}}{2}", 60: "\\frac{\\sqrt{3}}{2}"}
    return N(f"In triangle $ABC$, $\\hat{{A}} = {a}^\\circ$, $\\hat{{B}} = {b}^\\circ$ and $BC = {s}$ cm. Find the exact length $AC$ in cm, in the form $p\\sqrt{{q}}$ where $p$ and $q$ are integers.", v,
             [(s * sp.sin(a * pi / 180) / sp.sin(b * pi / 180), "flipped"), (Q(s * b, a), "arith", "Sides are not in proportion to the angles, only to their sines."), (s / sp.sin(a * pi / 180), "stops-early", "The sine of the angle opposite $AC$ is still missing."), (s * sp.sin(b * pi / 180), "stops-early", "The sine of the angle opposite $BC$ was not used.")],
             f"$\\frac{{AC}}{{\\sin {b}^\\circ}} = \\frac{{{s}}}{{\\sin {a}^\\circ}}$, so $AC = {s} \\cdot {ex[b]} \\div {ex[a]} = {L(v)}$ cm.",
             "Which side lies opposite each of the known angles?", [f"Eq({s}*sin{r_(b)}/sin{r_(a)}, {v})"],
             draw({"A": (0, 0), "B": (AB, 0), "C": pt_}, [seg("A", "B"), seg("B", "C", f"{s} cm"), seg("A", "C"), ang("A", "B", "C", f"{a}°"), ang("B", "A", "C", f"{b}°")], show="ABC"))


@C.kind("find-the-mistake", 2, [(5, 8, 60, 7), (3, 5, 120, 7), (7, 8, 120, 13)])
def _(p, q, a, v):
    s, t = p * p + q * q, 2 * p * q
    return N(f"In triangle $ABC$, $AB = {p}$ cm, $AC = {q}$ cm and ${HAT('B', 'A', 'C')} = {a}^\\circ$. Bayar writes $BC^2 = {p}^2 + {q}^2 - 2 \\cdot {p} \\cdot {q}\\cos {a}^\\circ = {s} - {t}\\cos {a}^\\circ = {s-t if s-t > 1 else ''}\\cos {a}^\\circ$. His last step is wrong. Find the correct length $BC$ in cm.", v,
             [(rt(s), "pythagoras"), (v * v, "no-root"), (rt(s + t * Q(1, 2) * (1 if a == 60 else -1)), "cos-sign", f"$\\cos {a}^\\circ = {L(sp.cos(a*pi/180))}$. Check the sign of the last term."), (rt(s - t), "arith", "The factor $\\cos A$ was left out.")],
             f"The product ${t}\\cos {a}^\\circ$ is one term, so it cannot be split. $\\cos {a}^\\circ = {L(sp.cos(a*pi/180))}$ gives $BC^2 = {s} {'-' if a == 60 else '+'} {t//2} = {v*v}$ and $BC = {v}$ cm.",
             f"In ${s} - {t}\\cos {a}^\\circ$, which operation comes first?", [f"Eq(sqrt({p}**2+{q}**2-2*{p}*{q}*cos{r_(a)}), {v})"])


@C.kind("reverse", 2, [(5, 7, 60, 8), (3, 7, 120, 5), (7, 13, 60, 15)])
def _(p, o, a, x):
    c = 1 if a == 60 else -1
    other = c * p - x
    k = o * o - p * p
    assert x * x - c * p * x == k
    return N(f"In triangle $ABC$, $AB = {p}$ cm, $BC = {o}$ cm and $\\hat{{A}} = {a}^\\circ$. Find the length $AC$ in cm.", x,
             [(abs(other), "cos-sign", "Check the sign of the solution, or of the cosine term, in the quadratic equation."), (rt(k), "pythagoras"), (rt(p * p + o * o - c * p * o), "wrong-trig", f"The angle of ${a}^\\circ$ is not between the sides of ${p}$ cm and ${o}$ cm. It is opposite the side of ${o}$ cm.")],
             f"Let $AC = x$. The side opposite $\\hat{{A}}$ is $BC$, so ${o}^2 = {p}^2 + x^2 - 2 \\cdot {p} \\cdot x\\cos {a}^\\circ$. This gives $x^2 {'-' if c > 0 else '+'} {p}x - {k} = 0$, so $x = {x}$ or $x = {other}$. A length is positive, so $AC = {x}$ cm.",
             "Write the cosine rule for the side opposite the known angle. The unknown side appears twice.", [f"Eq({p}**2+{x}**2-2*{p}*{x}*cos{r_(a)}, {o}**2)", f"{other} < 0"])


@C.kind("conceptual", 2, [(4, 5, 6, "smallest"), (2, 3, 4, "largest"), (3, 5, 7, "largest")])
def _(p, q, r, w):
    cs = {t: Q(b * b + c * c - a * a, 2 * b * c) for t, a, b, c in (("smallest", p, q, r), ("middle", q, p, r), ("largest", r, p, q))}
    v = cs[w]
    a, b, c = (p, q, r) if w == "smallest" else (r, p, q)
    return N(f"The sides of a triangle are in the ratio ${p} : {q} : {r}$. Find the exact value of the cosine of its {w} angle.", v,
             [(-v, "cos-sign", "The square of the side opposite the angle is the one that is subtracted."), (cs["middle"], "arith", "That belongs to the angle opposite the side of middle length."), (cs["largest" if w == "smallest" else "smallest"], "arith", f"That is not the {w} angle. A longer side lies opposite a larger angle.")],
             f"The {w} angle lies opposite the {'shortest' if w == 'smallest' else 'longest'} side. With sides ${p}k$, ${q}k$ and ${r}k$ the factor $k^2$ cancels, so the cosine is $\\frac{{{b}^2 + {c}^2 - {a}^2}}{{2 \\cdot {b} \\cdot {c}}} = {L(v)}$.",
             "The size of the triangle does not matter. Call the sides " + f"${p}k$, ${q}k$ and ${r}k$.", [f"Eq(Rational({b}**2+{c}**2-{a}**2, 2*{b}*{c}), {S(v)})", f"Eq({'Min' if w == 'smallest' else 'Max'}({p},{q},{r}), {a})"])


@C.kind("explain", 3, [(5, 7), (4, 9), (6, 7)])
def _(p, q):
    s = p * p + q * q
    return E(f"Two sides of a triangle are ${p}$ cm and ${q}$ cm, and the angle between them is obtuse. The third side is $x$ cm. Find the set of possible values of $x$. Write it as a double inequality.", f"$\\sqrt{{{s}}} < x < {p+q}$",
             [(f"${q-p} < x < \\sqrt{{{s}}}$", "cos-sign", "For these values the angle between the two sides is acute."), (f"${q-p} < x < {p+q}$", "stops-early", "That is the condition for a triangle. The angle must be obtuse as well."), (f"$x > \\sqrt{{{s}}}$", "stops-early", "The third side of a triangle is shorter than the other two together.")],
             f"With a right angle the third side is $\\sqrt{{{p}^2 + {q}^2}} = \\sqrt{{{s}}}$. An obtuse angle has a negative cosine, so $x^2 > {s}$. The triangle must also close, so $x < {p} + {q} = {p+q}$.",
             "What is $x$ when the angle is exactly $90^\\circ$? What is $x$ close to when the angle is almost $180^\\circ$?", [f"Eq(sqrt({p}**2+{q}**2-2*{p}*{q}*cos(pi/2)), sqrt({s}))", f"Eq(sqrt({p}**2+{q}**2-2*{p}*{q}*cos(pi)), {p+q})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Area and two possible triangles", "When the sine rule gives an angle, ask whether the obtuse angle fits too.",
         "Use the area formula with an angle, and decide when the given data allow two triangles.",
         "Area $= \\frac{1}{2}ab\\sin C$ with $C$ between $a$ and $b$. If $\\sin B = k$, both $B$ and $180^\\circ - B$ are possible as long as the angles add up to $180^\\circ$.")


@D.kind("figure", 1, [(8, 12, 30), (10, 14, 45), (9, 16, 60)])
def _(p, q, a):
    s = sp.sin(a * pi / 180)
    v = Q(p * q, 2) * s
    P1, P2 = on(.42 * p, 180 + 10), on(.58 * p, 10)
    Q1, Q2 = on(.38 * q, 180 + 10 + a), on(.62 * q, 10 + a)
    return N(f"The diagonals of quadrilateral $ABCD$ have lengths $AC = {p}$ cm and $BD = {q}$ cm. They cross at $X$ at an angle of ${a}^\\circ$. Find the exact area of the quadrilateral in cm².", v,
             [(p * q * s, "double", "The factor $\\frac{1}{2}$ was left out."), (Q(p * q, 2), "arith", "This is true only when the diagonals are perpendicular."), (Q(p * q, 2) * sp.cos(a * pi / 180), "wrong-trig", "The area of a triangle uses the sine of the angle."), (v / 2, "half", "Only some of the four small triangles were added.")],
             f"Each of the four small triangles has area $\\frac{{1}}{{2}} \\cdot$ (part of $AC$) $\\cdot$ (part of $BD$) $\\cdot \\sin {a}^\\circ$, because $\\sin(180^\\circ - {a}^\\circ) = \\sin {a}^\\circ$. Added together they give $\\frac{{1}}{{2}} \\cdot {p} \\cdot {q}\\sin {a}^\\circ = {L(v)}$ cm².",
             "Write the areas of the four small triangles with letters for the parts of the diagonals, and add them.", [f"Eq(expand((x*y+({p}-x)*y+x*({q}-y)+({p}-x)*({q}-y))*sin{r_(a)}/2), {v})"],
             draw({"A": P1, "C": P2, "B": Q1, "D": Q2, "X": (0, 0)}, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C"), seg("B", "D"), ang("X", "C", "D", f"{a}°")], show="ABCDX"))


@D.kind("figure", 2, [(6, 10, 14), (5, 16, 19), (7, 8, 13)])
def _(p, q, d):
    ar = p * q * rt(3) / 2
    B_, D_2 = (q, 0), on(p, 60)
    return N(f"$ABCD$ is a parallelogram with $AB = {q}$ cm, $AD = {p}$ cm and area ${L(ar)}$ cm². The angle at $A$ is acute. Find the length of the longer diagonal $AC$ in cm.", d,
             [(rt(p * p + q * q - p * q), "cos-sign", "That is the shorter diagonal $BD$."), (rt(p * p + q * q), "pythagoras"), (d * d, "no-root"), (p + q, "add-lengths")],
             f"${q} \\cdot {p}\\sin A = {L(ar)}$, so $\\sin A = \\frac{{\\sqrt{{3}}}}{{2}}$ and $A = 60^\\circ$. Then $\\hat{{B}} = 120^\\circ$ and $AC^2 = {q}^2 + {p}^2 - 2 \\cdot {q} \\cdot {p}\\cos 120^\\circ = {d*d}$. So $AC = {d}$ cm.",
             "The area gives the angle at $A$. Which angle lies opposite $AC$ in triangle $ABC$?", [f"Eq({p}*{q}*sin(pi/3), {ar})", f"Eq(sqrt({p}**2+{q}**2-2*{p}*{q}*cos(2*pi/3)), {d})"],
             draw({"A": (0, 0), "B": B_, "C": (B_[0] + D_2[0], D_2[1]), "D": D_2}, [seg("A", "B", f"{q} cm"), seg("B", "C"), seg("C", "D"), seg("D", "A", f"{p} cm"), seg("A", "C", dashed=True)], show="ABCD"))


@D.kind("reverse", 2, [(30, 5, 5 * rt(2), 45), (45, 6, 3 * rt(6), 60), (30, 4, 4 * rt(3), 60)])
def _(a, s, t, b):
    g = lambda *v: lst(v, dg)
    return E(f"In triangle $ABC$, $\\hat{{A}} = {a}^\\circ$, $BC = {s}$ cm and $AC = {L(t)}$ cm. Find both possible sizes of $\\hat{{B}}$ in degrees.", g(b, 180 - b),
             [(g(b), "one-of-two", "The sine rule also allows an obtuse angle here."), (g(b, 180 - a - b), "stops-early", "The second value is the angle at $C$, not another value of $\\hat{B}$."), (g(b, 360 - b), "arith", "An angle of a triangle is less than $180^\\circ$. The angles with the same sine add up to $180^\\circ$.")],
             f"$\\sin B = \\frac{{{L(t)}\\sin {a}^\\circ}}{{{s}}} = {L(sp.sin(b*pi/180))}$, so $\\hat{{B}} = {b}^\\circ$ or $\\hat{{B}} = 180^\\circ - {b}^\\circ = {180-b}^\\circ$. Both are possible, because ${a}^\\circ + {180-b}^\\circ < 180^\\circ$.",
             "Which two angles between $0^\\circ$ and $180^\\circ$ have the same sine?", [f"Eq(({t})*sin{r_(a)}/{s}, sin{r_(b)})", f"Eq(sin{r_(180-b)}, sin{r_(b)})", f"{a}+{180-b} < 180"])


@D.kind("multi-step", 3, [(8, 7, 3, 5), (15, 13, 7, 8), (21, 19, 5, 16)])
def _(b, a, x, y):
    k = b * b - a * a
    return E(f"In triangle $ABC$, $\\hat{{A}} = 60^\\circ$, $AC = {b}$ cm and $BC = {a}$ cm. Two different triangles fit this description. Find both possible lengths of $AB$ in cm.", lst([x, y]),
             [(f"${y}$", "one-of-two"), (lst([rt(k), rt(a * a + b * b)]), "pythagoras"), (lst([-y, -x]), "cos-sign", "A length cannot be negative. Check the sign of the cosine term.")],
             f"Let $AB = x$. Then ${a}^2 = {b}^2 + x^2 - 2 \\cdot {b} \\cdot x \\cdot \\frac{{1}}{{2}}$, so $x^2 - {b}x + {k} = 0$ and $(x - {x})(x - {y}) = 0$. Both solutions are positive, so both triangles exist.",
             "Use the cosine rule with $BC$ on the left side. It gives a quadratic equation for $AB$.", [f"Eq({b}**2+{v}**2-2*{b}*{v}*cos(pi/3), {a}**2)" for v in (x, y)])


@D.kind("explain", 3, [(30, 10), (60, 8), (45, 12)])
def _(a, b):
    h = b * sp.sin(a * pi / 180)
    c = b * sp.cos(a * pi / 180) if a != 45 else b * sp.tan(a * pi / 360)
    w2 = (f"${L(b * sp.cos(a*pi/180))} < x < {b}$", "wrong-trig", "The shortest possible distance from $C$ to the ray uses the sine of the angle.") if a != 45 else (f"${L(Q(b, 2))} < x < {b}$", "wrong-trig", "The exact value of $\\sin 45^\\circ$ is not $\\frac{1}{2}$.")
    top = on(b, a)
    return E(f"In triangle $ABC$, $\\hat{{A}} = {a}^\\circ$, $AC = {b}$ cm and $BC = x$ cm. $B$ lies on the ray shown. Find the values of $x$ for which there are two different triangles. Write a double inequality with exact values.", f"${L(h)} < x < {b}$",
             [(f"$0 < x < {b}$", "stops-early", "If $x$ is too small, the side $BC$ does not reach the ray at all."), w2, (f"$x > {L(h)}$", "stops-early", f"If $x$ is ${b}$ or more, only one triangle is possible.")],
             f"The distance from $C$ to the ray is ${b}\\sin {a}^\\circ = {L(h)}$. A shorter side does not reach the ray. If $x \\ge {b}$, there is only one point $B$ on the ray. Between these values there are two points.",
             "Draw circles with centre $C$ and different radii $x$. How often does each circle meet the ray?", [f"Eq({b}*sin{r_(a)}, {h})", f"{h} < {b}"],
             draw({"A": (0, 0), "C": top, "e": (b * 1.25, 0)}, [seg("A", "C", f"{b} cm"), {"kind": "ray", "from": "A", "to": "e"}, ang("A", "e", "C", f"{a}°")], show="AC", height=170))


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Angles in solids", "Name the three corners of the triangle you use before you calculate.",
          "Find the angle between a line and a plane, or between two lines, inside a solid.",
          "The angle between a line and a plane is the angle between the line and its projection on the plane.")


@EE.kind("figure", 1, [(6, 7), (8, 6), (10, 8)])
def _(s, h):
    hd = s * rt(2) / 2
    v = sp.radsimp(h / hd)
    return N(f"$VABCD$ is a right pyramid with a square base of side ${s}$ cm. $O$ is the centre of the base and $VO = {h}$ cm. The edge $VB$ makes an angle $\\theta$ with the base. Find the exact value of $\\tan\\theta$.", v,
             [(Q(2 * h, s), "half-side"), (v / 2, "half", "The whole diagonal was used. $OB$ is only half of it."), (1 / v, "flipped"), (Q(h, s), "arith", "The side of the base is not part of the triangle $VOB$.")],
             f"The right-angled triangle is $VOB$. The diagonal of the base is ${s}\\sqrt{{2}}$, so $OB = {L(hd)}$ and $\\tan\\theta = \\frac{{{h}}}{{{L(hd)}}} = {L(v)}$.",
             "Where is the point of the base directly below $V$? Join it to $B$.", [f"Eq({h}/(sqrt({s}**2+{s}**2)/2), {v})"],
             pyramid(s, h, lambda M: [seg("V", "O", dashed=True, color="accent"), seg("O", "B", dashed=True, color="accent"), ang("B", "O", "V", "θ")]))


@EE.kind("figure", 2, [(8, 6, 5), (9, 5, 3), (10, 4, 13)])
def _(a, b, c):
    d = math.hypot(a, b)
    v = math.degrees(math.atan2(c, d))
    dd = f"\\sqrt{{{a}^2 + {b}^2}}"
    return G(f"$ABCDEFGH$ is a cuboid with $AB = {a}$ cm, $BC = {b}$ cm and $CG = {c}$ cm. Find the angle between the line $AG$ and the plane $ABCD$ in degrees, correct to 3 significant figures.", v,
             [(90 - v, "wrong-trig", "That is the angle between $AG$ and the vertical edge."), (math.degrees(math.atan2(c, a)), "arith", "The projection of $AG$ on the base is the diagonal $AC$, not the edge $AB$."), (math.degrees(math.atan2(c, a + b)), "add-lengths", "$AC$ is found with Pythagoras, not by adding the edges."), (math.degrees(math.asin(c / d)) if c < d else None, "wrong-trig")],
             f"The projection of $AG$ on the base is $AC = {dd}$. In the right-angled triangle $ACG$, $\\tan\\theta = \\frac{{{c}}}{{{dd}}}$, so $\\theta = @^\\circ$.",
             "$C$ is directly below $G$. Which triangle contains $AG$ and its projection?", D_(f"atan({c}/sqrt({a}**2+{b}**2))"),
             cuboid(a, b, c, [seg("A", "G", color="accent"), seg("A", "C", dashed=True, color="accent")]), deg=True)


@EE.kind("multi-step", 2, [(Q(3, 4),), (sp.sqrt(2),), (Q(2, 3),)])
def _(t):
    v = sp.nsimplify(rt(2) * t)
    s = 6
    return N(f"$VABCD$ is a right pyramid with a square base and base centre $O$. $M$ is the midpoint of $[BC]$. It is given that $\\tan {HAT('V', 'B', 'O')} = {L(t)}$. Find the exact value of $\\tan {HAT('V', 'M', 'O')}$.", v,
             [(t, "half-side", "$OB$ and $OM$ do not have the same length, so the two angles are different."), (t / rt(2), "flipped", "$OM$ is shorter than $OB$, so the angle at $M$ is larger."), (2 * t, "arith", "$OB$ is $\\sqrt{2}$ times $OM$, not twice.")],
             f"Both triangles have the height $VO$. $OB$ is $\\sqrt{{2}}$ times as long as $OM$, because $OMB$ is half of a square. So $\\tan {HAT('V', 'M', 'O')} = \\frac{{VO}}{{OM}} = \\sqrt{{2}} \\cdot \\frac{{VO}}{{OB}} = {L(v)}$.",
             "Compare the lengths $OB$ and $OM$. Triangle $OMB$ is right-angled.", [f"Eq(({t})*sqrt(2), {v})", "Eq(sqrt(1**2+1**2)/1, sqrt(2))"],
             pyramid(s, float(t * s / rt(2)), lambda M: [seg("V", "O", dashed=True, color="accent"), seg("O", "B", dashed=True), seg("O", "M", dashed=True, color="accent"), seg("V", "M", color="accent")], show="VABCDOM"))


@EE.kind("figure", 3, [(12, 5, 20), (8, 6, 25), (15, 8, 18)])
def _(l, w, a):
    d = int(math.hypot(l, w))
    v = math.degrees(math.asin(l * sin_(a) / d))
    h, g = l * sin_(a), l * cos_(a)
    p = {"A": (0, 0, 0), "D": (0, w, 0), "B": (g, 0, h), "C": (g, w, h), "E": (g, 0, 0), "F": (g, w, 0)}
    return G(f"A rectangular ramp $ABCD$ is ${l}$ m long and ${w}$ m wide. Its length $AB$ makes an angle of ${a}^\\circ$ with the horizontal, and $AD$ is horizontal. A person walks straight along the diagonal from $A$ to $C$. Find the angle that this path makes with the horizontal in degrees, correct to 3 significant figures.", v,
             [(a, "arith", "The path is longer than $AB$ but climbs to the same height, so it is less steep."), (math.degrees(math.asin(w * sin_(a) / d)), "arith", f"The height belongs to the length of ${l}$ m, not to the width."), (math.degrees(math.atan(l * sin_(a) / d)), "wrong-trig", "The path is the hypotenuse, so the sine is needed.")],
             f"The top edge is ${l}\\sin {a}^\\circ$ m high. The path is $\\sqrt{{{l}^2 + {w}^2}} = {d}$ m long. So $\\sin\\theta = \\frac{{{l}\\sin {a}^\\circ}}{{{d}}}$ and $\\theta = @^\\circ$.",
             "How high is $C$, and how long is the path?", D_(f"asin({l}*sin{r_(a)}/sqrt({l}**2+{w}**2))"),
             draw({k: ob(*q) for k, q in p.items()}, [polygon("A", "B", "C", "D", fill=True), seg("A", "E"), seg("E", "B"), seg("E", "F"), seg("F", "C"), seg("D", "F", dashed=True), seg("A", "C", color="accent"), ang("A", "E", "B", f"{a}°", radius=1.6)], show="ABCD"), deg=True)


@EE.kind("figure", 3, [(8, 6, 15), (5, 12, 12), (4, 3, 7)])
def _(a, b, c):
    ac, af, cf = math.hypot(a, b), math.hypot(a, c), math.hypot(b, c)
    co = (ac**2 + af**2 - cf**2) / (2 * ac * af)
    v = math.degrees(math.acos(co))
    t1, t2 = math.degrees(math.atan2(b, a)), math.degrees(math.atan2(c, a))
    cc = math.degrees(math.acos((ac**2 + cf**2 - af**2) / (2 * ac * cf)))
    return G(f"$ABCDEFGH$ is a cuboid with $AB = {a}$ cm, $BC = {b}$ cm and $BF = {c}$ cm. Find ${HAT('C', 'A', 'F')}$, the angle between the diagonals of two faces, in degrees, correct to 3 significant figures.", v,
             [(t1 + t2 if t1 + t2 < 180 else None, "arith", "The two angles at $A$ lie in different planes, so they cannot be added."), (cc, "arith", f"That is the angle ${HAT('A', 'C', 'F')}$."), (90, "arith", "The faces are perpendicular, but these two diagonals are not."), (180 - v, "cos-sign")],
             f"$AC^2 = {a*a+b*b}$, $AF^2 = {a*a+c*c}$ and $CF^2 = {b*b+c*c}$. In triangle $ACF$: $\\cos {HAT('C', 'A', 'F')} = \\frac{{{a*a+b*b} + {a*a+c*c} - {b*b+c*c}}}{{2\\sqrt{{{a*a+b*b}}}\\sqrt{{{a*a+c*c}}}}}$. The angle is $@^\\circ$.",
             "Join $C$ and $F$. You can find all three sides of triangle $ACF$.", D_(f"acos({a}**2/(sqrt({a}**2+{b}**2)*sqrt({a}**2+{c}**2)))"),
             cuboid(a, b, c, [seg("A", "C", dashed=True, color="accent"), seg("A", "F", color="accent"), seg("C", "F", dashed=True, color="blue")]), deg=True)


# ---------------------------------------------------------------- F
FF = Part("F", 2, "Bearings, elevation and depression", "Draw the situation first. Add a north line or a horizontal line at every point.",
          "Turn a description with bearings or angles of elevation into triangles and solve them.",
          "A bearing is measured clockwise from north and written with three figures. Elevation and depression are measured from the horizontal.")


def journey(steps, start="A", names="ABC", labels=(), extra=(), nl=None, show=None):
    """Points joined by bearings: steps = [(distance, bearing), …], with a north line at each point but the last."""
    P_ = {start: (0, 0)}
    x = y = 0
    for (d, b), n in zip(steps, names[1:]):
        x, y = x + d * sin_(b), y + d * cos_(b)
        P_[n] = (x, y)
    sz = nl or max(d for d, _ in steps) * .27
    ob_ = []
    for n in names[:len(steps)]:
        P_["n" + n] = (P_[n][0], P_[n][1] + sz)
        ob_.append({"kind": "ray", "from": n, "to": "n" + n, "label": "N"})
    for i in range(len(steps)):
        ob_.append(seg(names[i], names[i + 1], labels[i] if i < len(labels) else None))
    return draw(P_, [*ob_, *extra], show=show or names, height=210)


@FF.kind("stripped-drill", 1, [(70,), (215,), (308,)])
def _(b):
    k = (b + 180) % 360
    o = [((360 - b) % 360, "back-bearing", "The angle was measured anticlockwise."), ((b + 90) % 360, "back-bearing", "Turning round to look back is half a turn, not a quarter turn."), ((180 - b) % 360, "back-bearing")]
    return E(f"The bearing of $B$ from $A$ is ${b3(b)}$. Write down the bearing of $A$ from $B$ as a three-figure bearing.", f"${b3(k)}$",
             [(f"${b3(x)}$", *t) for x, *t in o],
             f"The north lines at $A$ and $B$ are parallel. Looking back is a turn of $180^\\circ$, so the bearing is ${b}^\\circ {'+' if b < 180 else '-'} 180^\\circ = {b3(k)}$.",
             "Draw north lines at $A$ and at $B$. By how much do you turn to look back?", [f"Eq(Mod({b}+180, 360), {k})"])


@FF.kind("figure", 2, [(100, 35, 50), (80, 28, 63), (150, 42, 37)])
def _(d, a, b):
    ct = lambda t: 1 / tan_(t)
    h = d / (ct(a) + ct(b))
    return G(f"Points $A$ and $B$ are ${d}$ m apart on level ground, on opposite sides of a vertical tower. The angles of elevation of its top $T$ are ${a}^\\circ$ from $A$ and ${b}^\\circ$ from $B$. Find the height of the tower in metres, correct to 3 significant figures.", h,
             [(d / abs(ct(a) - ct(b)), "arith", "That would be the height if both points were on the same side of the tower."), (d / 2 * tan_(a), "arith", "The tower is not in the middle between $A$ and $B$."), (d / (tan_(a) + tan_(b)), "flipped", "The distance from the foot is the height divided by the tangent."), (d * sin_(a) * sin_(b), "stops-early", "The sine of the angle at $T$ is missing.")],
             f"If the height is $h$, the foot is $\\frac{{h}}{{\\tan {a}^\\circ}}$ from $A$ and $\\frac{{h}}{{\\tan {b}^\\circ}}$ from $B$. Together they make ${d}$, so $h\\left(\\frac{{1}}{{\\tan {a}^\\circ}} + \\frac{{1}}{{\\tan {b}^\\circ}}\\right) = {d}$ and $h = @$ m.",
             "Write the two distances from the foot of the tower with $h$. What is their sum?", [f"{d}/(1/tan{r_(a)}+1/tan{r_(b)})", f"{d}*sin{r_(a)}*sin{r_(b)}/sin{r_(180-a-b)}"],
             draw({"A": (0, 0), "B": (d, 0), "F": (h * ct(a), 0), "T": (h * ct(a), h)}, [seg("A", "B", f"{d} m"), seg("A", "T"), seg("B", "T"), seg("F", "T"), ang("F", "B", "T", right=True), ang("A", "B", "T", f"{a}°"), ang("B", "A", "T", f"{b}°")], show="ABT"))


@FF.kind("find-the-mistake", 2, [(60, 25), (45, 20), (110, 34)])
def _(h, a):
    return G(f"From the top of a vertical cliff ${h}$ m high, the angle of depression of a boat is ${a}^\\circ$. Temuulen says that the boat is ${h}\\tan {a}^\\circ$ metres from the foot of the cliff. He measured the angle from the wrong line. Find the correct distance in metres, correct to 3 significant figures.", h / tan_(a),
             [(h * tan_(a), "wrong-trig", "This measures the angle from the cliff wall. Depression is measured from the horizontal."), (h / sin_(a), "wrong-trig", "That is the straight distance from the top of the cliff to the boat."), (h / cos_(a), "wrong-trig")],
             f"The angle of depression lies between the horizontal and the line to the boat, so the angle at the boat is also ${a}^\\circ$. Then $\\tan {a}^\\circ = \\frac{{{h}}}{{d}}$ and $d = \\frac{{{h}}}{{\\tan {a}^\\circ}} = @$ m.",
             "Draw the horizontal line at the top of the cliff. Which angle at the boat is equal to the angle of depression?", f"{h}/tan{r_(a)}")


@FF.kind("figure", 2, [(12, 50, 10, 110), (15, 30, 8, 125), (10, 130, 13, 240)])
def _(p, b1, q, b2):
    t = b2 - b1
    i = 180 - t
    v = math.sqrt(p * p + q * q - 2 * p * q * cos_(i))
    return G(f"A ship sails ${p}$ km from $A$ on a bearing of ${b3(b1)}$ to $B$, and then ${q}$ km on a bearing of ${b3(b2)}$ to $C$. Find the distance $AC$ in km, correct to 3 significant figures.", v,
             [(math.sqrt(p * p + q * q - 2 * p * q * cos_(t)), "back-bearing", f"${t}^\\circ$ is the angle through which the ship turns, not the angle inside the triangle."), (math.hypot(p, q), "pythagoras"), (p + q, "add-lengths", "That is the distance sailed. $AC$ is the straight line.")],
             f"The ship turns through ${b2}^\\circ - {b1}^\\circ = {t}^\\circ$ at $B$, so ${HAT('A', 'B', 'C')} = 180^\\circ - {t}^\\circ = {i}^\\circ$. Then $AC^2 = {p}^2 + {q}^2 - 2 \\cdot {p} \\cdot {q}\\cos {i}^\\circ$ and $AC = @$ km.",
             "Extend the first part of the journey past $B$. Through what angle does the ship turn?", f"sqrt({p}**2+{q}**2-2*{p}*{q}*cos{r_(i)})",
             journey([(p, b1), (q, b2)], labels=[f"{p} km", f"{q} km"], extra=[seg("A", "C", dashed=True)]))


@FF.kind("multi-step", 3, [(8, 40, 8 * rt(3), 60), (6, 25, sp.Integer(6), 45), (9 * rt(3), 110, sp.Integer(9), 30)])
def _(p, b, q, f):
    r = b + f
    k = (r + 180) % 360
    return E(f"A hiker walks ${L(p)}$ km from $A$ to $B$ on a bearing of ${b3(b)}$. Then she turns and walks ${L(q)}$ km from $B$ to $C$ on a bearing of ${b3(b+90)}$. Find the three-figure bearing on which she must walk from $C$ straight back to $A$.", f"${b3(k)}$",
             [(f"${b3(r)}$", "back-bearing", "That is the bearing of $C$ from $A$. She walks in the opposite direction."), (f"${b3(b + 180)}$", "stops-early", "That is the way back from $B$ to $A$."), (f"${b3(180 + b - f)}$", "sign", "$C$ is on the other side of the line $AB$."), (f"${b3(180 + b + 90)}$", "stops-early", "That is the way back from $C$ to $B$.")],
             f"The bearings differ by $90^\\circ$, so there is a right angle at $B$. $\\tan {HAT('B', 'A', 'C')} = \\frac{{{L(q)}}}{{{L(p)}}} = {L(sp.radsimp(q/p))}$, so the angle is ${f}^\\circ$. The bearing of $C$ from $A$ is ${b}^\\circ + {f}^\\circ = {b3(r)}$, and the way back is ${r}^\\circ {'+' if r < 180 else '-'} 180^\\circ = {b3(k)}$.",
             "What is the angle between the two parts of the walk? Find the bearing of $C$ from $A$ first.", [f"Eq(atan(({q})/({p}))*180/pi, {f})", f"Eq(Mod({b}+{f}+180, 360), {k})"])


@FF.kind("figure", 3, [(45, 30, 80), (60, 45, 40), (30, 30, 60)])
def _(a, b, d):
    ca, cb = 1 / sp.tan(a * pi / 180), 1 / sp.tan(b * pi / 180)
    k = sp.radsimp(rt(ca**2 + cb**2))
    h = sp.radsimp(d / k)
    H = float(h)
    A_, B_ = (0, -H * float(ca)), (H * float(cb), 0)
    pj = lambda x, y, z: (x + .5 * y, .45 * y + z)
    return N(f"$T$ is the top of a vertical tower with foot $F$ on level ground. $A$ is due south of the tower and $B$ is due east of it. The angle of elevation of $T$ is ${a}^\\circ$ from $A$ and ${b}^\\circ$ from $B$, and $AB = {d}$ m. Find the exact height of the tower in metres.", h,
             [(sp.radsimp(d / (ca + cb)), "add-lengths", "$FA$ and $FB$ are at a right angle, so their squares add up to $AB^2$."), (sp.radsimp(d / rt(1 / ca**2 + 1 / cb**2)), "flipped", "The distance from the foot is the height divided by the tangent."), (sp.radsimp(d / k**2), "no-root", "The square root of the number in front of $h^2$ was not taken.")],
             f"Let $FT = h$. Then $FA = \\frac{{h}}{{\\tan {a}^\\circ}} = {'h' if ca == 1 else L(ca) + 'h' if a != 60 else '\\frac{h}{\\sqrt{3}}'}$ and $FB = \\frac{{h}}{{\\tan {b}^\\circ}} = {'h' if cb == 1 else L(cb) + 'h'}$. The angle $AFB$ is $90^\\circ$, so $FA^2 + FB^2 = {L(ca**2 + cb**2)}h^2 = {d}^2$ and $h = {L(h)}$ m.",
             "Write $FA$ and $FB$ with $h$. What is the angle between south and east?", [f"Eq(sqrt((({h})/tan{r_(a)})**2+(({h})/tan{r_(b)})**2), {d})"],
             draw({"F": (0, 0), "T": pj(0, 0, H), "A": pj(*A_, 0), "B": pj(*B_, 0)}, [seg("F", "T"), seg("F", "A"), seg("F", "B"), seg("A", "B", f"{d} m"), seg("A", "T", dashed=True), seg("B", "T", dashed=True), ang("F", "A", "B", right=True), ang("A", "F", "T", f"{a}°"), ang("B", "F", "T", f"{b}°")], show="FTAB"))


# ---------------------------------------------------------------- G
GG = Part("G", 1, "Radians, arcs and sectors", "All angles are in radians here. Keep $\\pi$ in exact answers.",
          "Use arc length and sector area in radians, and take regions apart into sectors and triangles.",
          "$l = r\\theta$ and $A = \\frac{1}{2}r^2\\theta$, with $\\theta$ in radians.")


@GG.kind("conceptual", 1, [(8, 12), (5, 8), (9, 14)])
def _(r, l):
    v = Q(r * l, 2)
    return N(f"A sector of a circle has radius ${r}$ cm, and its arc is ${l}$ cm long. Find the area of the sector in cm².", v,
             [(r * l, "double", "The factor $\\frac{1}{2}$ was left out."), (Q(l, r), "stops-early", "That is the angle of the sector in radians."), (Q(r * r, 2), "arith", "The angle of this sector is not $1$ radian."), (2 * r + l, "arc-area", "That is the perimeter of the sector.")],
             f"The angle is $\\theta = \\frac{{l}}{{r}} = \\frac{{{l}}}{{{r}}}$. The area is $\\frac{{1}}{{2}}r^2\\theta = \\frac{{1}}{{2}} \\cdot {r}^2 \\cdot \\frac{{{l}}}{{{r}}} = \\frac{{1}}{{2}} \\cdot {r} \\cdot {l} = {L(v)}$ cm².",
             "Find the angle from the arc, or put $r\\theta = l$ into the area formula.", [f"Eq(Rational(1,2)*{r}**2*Rational({l},{r}), {S(v)})"])


@GG.kind("figure", 2, [(5, 8, 2), (4, 10, Q(3, 2)), (6, 9, Q(6, 5))])
def _(q, r, t):
    t = Q(t)
    P_ = (q + r) * t + 2 * (r - q)
    v = t * (r * r - q * q) / 2
    a = math.degrees(float(t))
    s = 90 - a / 2
    f = lambda x: f"${float(x):g}$"
    n2 = lambda x: f"{float(x):g}"
    return N(f"The shaded region lies between two arcs with the same centre $O$ and radii ${q}$ cm and ${r}$ cm. Its perimeter is ${n2(P_)}$ cm. Find its area in cm².", v,
             [(t, "stops-early", "That is the angle at $O$ in radians."), (t * (r - q)**2 / 2, "add-lengths", "Subtract the areas of the two sectors, not the radii."), (P_ / (q + r) * (r * r - q * q) / 2, "straight-sides", "The two straight parts of the perimeter were left out."), (t * r * r / 2, "stops-early", "The small sector was not taken away.")],
             f"The perimeter is ${q}\\theta + {r}\\theta + 2 \\cdot {r-q} = {n2(P_)}$, so $\\theta = {n2(t)}$. The area is $\\frac{{1}}{{2}} \\cdot {r}^2 \\cdot {n2(t)} - \\frac{{1}}{{2}} \\cdot {q}^2 \\cdot {n2(t)} = {n2(v)}$ cm².",
             "The boundary has two arcs and two straight parts. Find the angle first.", [f"Eq({q}*{S(t)}+{r}*{S(t)}+2*({r}-{q}), {S(P_)})", f"Eq({S(t)}*({r}**2-{q}**2)/2, {S(v)})"],
             draw({"O": (0, 0), "a": on(q, s), "b": on(r, s), "c": on(q, s + a), "d": on(r, s + a)}, [arc("O", r, s, s + a, sector=True, fill=True, color="accent"), arc("O", q, s, s + a, sector=True, fill="paper"), seg("O", "a", f"{q} cm"), seg("a", "b", f"{r-q} cm")], show="O"), f=f)


@GG.kind("reverse", 2, [(20, 24, 4, 6), (24, 35, 5, 7), (16, 15, 3, 5)])
def _(P_, A_, x, y):
    h = P_ // 2
    th = lambda r: Q(2 * A_, r * r)
    assert all(th(r) < 6.28 for r in (x, y))
    return E(f"A sector of a circle has perimeter ${P_}$ cm and area ${A_}$ cm². Find both possible values of the radius in cm.", lst([x, y]),
             [(f"${y}$", "one-of-two"), (lst([th(y), th(x)]), "stops-early", "Those are the two possible angles in radians."), (m(Q(2 * A_, P_)), "straight-sides", "The perimeter is not only the arc. It has two radii as well.")],
             f"The arc is ${P_} - 2r$, and the area is $\\frac{{1}}{{2}}r({P_} - 2r) = {A_}$. This gives $r^2 - {h}r + {A_} = 0$, so $(r - {x})(r - {y}) = 0$. Both radii give an angle less than $2\\pi$.",
             "Write the arc length with $r$ and use area $= \\frac{1}{2} \\cdot r \\cdot$ arc.", [f"Eq(Rational(1,2)*{r}*({P_}-2*{r}), {A_})" for r in (x, y)])


def seg_poly(pts, r, a, b, tag="z", n=40):
    """Points of an arc from a to b degrees; joined end to end they bound a segment."""
    ids = []
    for i in range(n + 1):
        pts[f"{tag}{i}"] = on(r, a + (b - a) * i / n)
        ids.append(f"{tag}{i}")
    return ids


@GG.kind("figure", 2, [(6, 3), (4, 2), (10, 3)])
def _(r, k):
    t = pi / k
    tri = Q(r * r, 2) * sp.sin(t)
    v = pi * r * r - Q(r * r, 2) * t + tri
    a = 180 / k
    s = -90 - a / 2
    pts = {"O": (0, 0), "A": on(r, s), "B": on(r, s + a)}
    ids = seg_poly(pts, r, s + a, s + 360)
    return N(f"The circle has centre $O$ and radius ${r}$ cm. The chord $[AB]$ is drawn with ${HAT('A', 'O', 'B')} = {L(t)}$. Find the exact area of the shaded region in cm².", v,
             [(Q(r * r, 2) * t - tri, "rest", "That is the small region on the other side of the chord."), (pi * r * r - Q(r * r, 2) * t, "stops-early", "That is the large sector. The triangle $OAB$ is shaded too."), (pi * r * r - Q(r * r, 2) * t - tri, "sign", "The triangle $OAB$ is part of the shaded region, so it is added.")],
             f"The large sector has area $\\frac{{1}}{{2}} \\cdot {r}^2\\left(2\\pi - {L(t)}\\right) = {L(pi*r*r - Q(r*r, 2)*t)}$. Triangle $OAB$ has area $\\frac{{1}}{{2}} \\cdot {r}^2\\sin {L(t)} = {L(tri)}$. Together ${L(v)}$ cm².",
             "Divide the shaded region into a large sector and a triangle.", [f"Eq(expand(Rational(1,2)*{r}**2*(2*pi-pi/{k})+Rational(1,2)*{r}**2*sin(pi/{k})), {v})"],
             draw(pts, [polygon(*ids, fill=True, color="accent"), circle("O", r), seg("A", "B"), seg("O", "A", dashed=True), seg("O", "B", dashed=True), ang("O", "A", "B", pf(Q(1, k)))], show="OAB", height=210))


@GG.kind("multi-step", 3, [(10, 12), (7, 9), (12, 20)])
def _(r, c):
    t = 2 * math.asin(c / 2 / r)
    pts = {"O": (0, 0), "A": on(r, 90 + math.degrees(t) / 2), "B": on(r, 90 - math.degrees(t) / 2)}
    ids = seg_poly(pts, r, 90 - math.degrees(t) / 2, 90 + math.degrees(t) / 2)
    return G(f"In a circle with centre $O$ and radius ${r}$ cm, the chord $[AB]$ is ${c}$ cm long. Find the perimeter of the shaded region in cm, correct to 3 significant figures.", r * t + c,
             [(r * t, "straight-sides", "The chord also belongs to the boundary."), (r * t / 2 + c, "half", f"The right-angled triangle gives half of the angle ${HAT('A', 'O', 'B')}$. It has to be doubled."), (r * t + 2 * r, "straight-sides", "That is the perimeter of the sector. The shaded region ends at the chord.")],
             f"Half of the angle at $O$ has sine $\\frac{{{c / 2:g}}}{{{r}}}$, so $\\theta = 2\\sin^{{-1}}\\left({L(Q(c, 2*r))}\\right) = {cut3(t)}\\ldots$ radians. The perimeter is ${r}\\theta + {c} = @$ cm. Set the calculator to radians.",
             "Halve the chord to make a right-angled triangle and find the angle at $O$ in radians.", f"{r}*2*asin(Rational({c},{2*r}))+{c}",
             draw(pts, [polygon(*ids, fill=True, color="accent"), circle("O", r), seg("A", "B"), seg("O", "A", f"{r} cm", dashed=True), seg("O", "B", dashed=True)], show="OAB", height=210))


@GG.kind("figure", 3, [(12, Q(3, 2), 9), (10, Q(6, 5), 6), (9, Q(4, 3), 6)])
def _(R, k, r):
    h = rt(R * R - r * r)
    a = float(k) * 180
    s = 90 - a / 2
    pts = {"O": (0, 0), "a": on(R, s), "b": on(R, s + a)}
    return N(f"A sector of paper has radius ${R}$ cm and angle ${L(k*pi)}$. The two straight edges are joined to make the curved surface of a cone. Find the exact height of the cone in cm.", h,
             [(r, "stops-early", "That is the radius of the base of the cone."), (R, "arith", "The radius of the paper becomes the slant height, not the height."), (rt(R * R + r * r), "arith", "The slant height is the hypotenuse, so the squares are subtracted.")],
             f"The arc is ${R} \\cdot {L(k*pi)} = {L(R*k*pi)}$ cm. It becomes the circumference of the base, so $2\\pi r = {L(R*k*pi)}$ and $r = {r}$. The slant height is ${R}$, so $h = \\sqrt{{{R}^2 - {r}^2}} = {L(h)}$ cm.",
             "What does the arc of the paper become? What does the radius of the paper become?", [f"Eq(2*pi*{r}, {R}*{S(k)}*pi)", f"Eq(sqrt({R}**2-{r}**2), {h})"],
             draw(pts, [arc("O", R, s, s + a, sector=True, fill=True, color="accent"), seg("O", "a", f"{R} cm"), seg("O", "b")], show=""))


# ---------------------------------------------------------------- H
HH = Part("H", 2, "The unit circle and exact values", "Find the quadrant and the reference angle, then write the value with its sign.",
          "Read sine, cosine and tangent as coordinates and gradients, and find exact values in every quadrant.",
          "The point at angle $\\theta$ on the unit circle is $(\\cos\\theta,\\ \\sin\\theta)$, and $\\tan\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$ is the gradient of $(OP)$.")


@HH.kind("figure", 1, [(Q(-3, 5), Q(4, 5), "\\cos(\\theta + \\pi)", "cx", -1, "Adding $\\pi$ moves the point to the opposite end of the diameter"), (Q(-7, 25), Q(-24, 25), "\\sin(-\\theta)", "sy", -1, "The angle $-\\theta$ gives the reflection of the point in the $x$-axis"), (Q(12, 13), Q(-5, 13), "\\cos(\\pi - \\theta)", "cx", -1, "The angle $\\pi - \\theta$ gives the reflection of the point in the $y$-axis")])
def _(x, y, t, w, g, r):
    v = g * (x if w == "cx" else y)
    o = y if w == "cx" else x
    d = math.degrees(math.atan2(y, x)) % 360
    fn = ("cos" if w == "cx" else "sin")
    chk = {"\\cos(\\theta + \\pi)": "cos(t+pi)", "\\sin(-\\theta)": "sin(-t)", "\\cos(\\pi - \\theta)": "expand_trig(cos(pi-t))"}[t]
    return N(f"$P({L(x)},\\ {L(y)})$ is the point on the unit circle at the angle $\\theta$. Write down the value of ${t}$.", v,
             [(-v, "sign", f"That is ${'' if g < 0 else '-'}\\{fn} \\theta$. The angle in the question belongs to another point."), (o, "swap-xy"), (-o, "swap-xy")],
             f"{r}. Its {'$x$' if w == 'cx' else '$y$'}-coordinate changes sign, so ${t} = -\\{fn} \\theta = {L(v)}$.",
             "Mark the new angle on the circle. How do the coordinates of the new point compare with those of $P$?", [f"Eq({chk}, -{fn}(t))", f"Eq(-({S(x if w == 'cx' else y)}), {S(v)})", f"Eq({S(x)}**2+{S(y)}**2, 1)"],
             ucirc({"P": d}, [seg("O", "P")]))


@HH.kind("multi-step", 1, [("\\sin\\frac{4\\pi}{3}\\tan\\frac{5\\pi}{6} + \\cos\\frac{5\\pi}{3}", "sin(4*pi/3)*tan(5*pi/6)+cos(5*pi/3)", "\\left(-\\frac{\\sqrt{3}}{2}\\right)\\left(-\\frac{\\sqrt{3}}{3}\\right) + \\frac{1}{2}", 1,
                            [(0, "sign", "Check the signs in the quadrants of the three angles."), (2, "arith", "$\\tan\\frac{\\pi}{6}$ is $\\frac{\\sqrt{3}}{3}$, not $\\sqrt{3}$."), ((1 + rt(3)) / 2, "swap-xy", "$\\cos\\frac{\\pi}{3}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$.")]),
                           ("\\cos\\frac{7\\pi}{6}\\tan\\frac{2\\pi}{3} + \\sin\\frac{3\\pi}{2}", "cos(7*pi/6)*tan(2*pi/3)+sin(3*pi/2)", "\\left(-\\frac{\\sqrt{3}}{2}\\right)\\left(-\\sqrt{3}\\right) - 1", Q(1, 2),
                            [(Q(-5, 2), "sign", "Cosine and tangent are both negative here, so their product is positive."), (Q(5, 2), "sign", "At $\\frac{3\\pi}{2}$ the point is at the bottom of the circle, so the sine is $-1$."), (Q(-1, 2), "arith", "$\\tan\\frac{\\pi}{3}$ is $\\sqrt{3}$, not $\\frac{\\sqrt{3}}{3}$.")]),
                           ("\\sin^2\\frac{5\\pi}{4} + 3\\cos\\frac{4\\pi}{3}", "sin(5*pi/4)**2+3*cos(4*pi/3)", "\\left(-\\frac{\\sqrt{2}}{2}\\right)^2 + 3\\left(-\\frac{1}{2}\\right)", -1,
                            [(-2, "sign", "The square of a negative number is positive."), (2, "sign", "Cosine is negative in the third quadrant."), (Q(1, 2) - 3 * rt(3) / 2, "swap-xy", "$\\cos\\frac{\\pi}{3}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$.")])])
def _(t, py, w, v, bad):
    return N(f"Find the exact value of ${t}$.", v, bad, f"${t} = {w} = {L(v)}$.", "Find each value on its own: quadrant, reference angle, sign.", [f"Eq(simplify({py}), {S(v)})"])


@HH.kind("figure", 2, [(Q(2, 3),), (Q(5, 6),), (Q(1, 3),)])
def _(q):
    t = sp.nsimplify(sp.tan(q * pi))
    ln = lambda k: f"$y = {'' if k == 1 else '-' if k == -1 else L(k)}x$"
    d = float(q) * 180
    return E(f"A straight line passes through the origin $O$. It makes an angle of ${L(q*pi)}$ with the positive $x$-axis, measured anticlockwise. Find the exact equation of the line.", ln(t),
             [(ln(-t), "sign", "Check whether the line rises or falls from left to right."), (ln(sp.radsimp(1 / t)), "flipped", "The gradient is $\\frac{\\sin\\theta}{\\cos\\theta}$, not the other way round."), (ln(sp.sin(q * pi)), "wrong-trig", "The gradient is the tangent of the angle, not its sine."), (ln(sp.cos(q * pi)), "wrong-trig", "The gradient is the tangent of the angle, not its cosine.")],
             f"The gradient of a line is the tangent of its angle with the positive $x$-axis: $\\tan {L(q*pi)} = {L(t)}$. The line passes through the origin, so its equation is {ln(t)}.",
             "Gradient is the change in $y$ divided by the change in $x$. Which ratio is this?", [f"Eq(tan({S(q)}*pi), {t})"],
             geo_fig({"O": (0, 0), "l": (-4, 0), "r": (4, 0), "d": (0, -2.6), "u": (0, 2.6), "a": on(3.2, d), "b": on(3.2, d + 180)}, [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, seg("a", "b", color="blue"), ang("O", "r", "a", pf(q))], show="", height=190))


@HH.kind("explain", 2, [("If $0 < \\alpha < \\beta < \\frac{\\pi}{2}$, then $\\cos\\alpha < \\cos\\beta$", "Never", "In the first quadrant the $x$-coordinate gets smaller as the angle grows, so $\\cos\\alpha > \\cos\\beta$.", {"Always": "Test the statement with $\\alpha = \\frac{\\pi}{6}$ and $\\beta = \\frac{\\pi}{3}$.", "Sometimes": "The cosine only decreases between $0$ and $\\frac{\\pi}{2}$, so no pair of angles works."}),
                        ("If $\\alpha$ and $\\beta$ are angles of a triangle and $\\sin\\alpha = \\sin\\beta$, then $\\alpha = \\beta$", "Always", "Equal sines mean $\\alpha = \\beta$ or $\\alpha + \\beta = \\pi$. In a triangle two angles are together less than $\\pi$, so only $\\alpha = \\beta$ is left.", {"Sometimes": "Two different angles with the same sine add up to $\\pi$. Can a triangle have two such angles?", "Never": "Test the statement on a triangle with two equal angles."}),
                        ("If $\\frac{\\pi}{2} < \\theta < 2\\pi$ and $\\cos\\theta < 0$, then $\\tan\\theta < 0$", "Sometimes", "Cosine is negative in the second and third quadrants. The tangent is negative in the second but positive in the third.", {"Always": "Test the statement on an angle in the third quadrant.", "Never": "Test the statement on an angle in the second quadrant."})])
def _(s, r, w, fb):
    bad = [(x, "example", fb[x]) for x in ("Always", "Sometimes", "Never") if x != r] + [("Only in degrees", "example", "The unit of the angle does not change the statement.")]
    return E(f"Is this statement always, sometimes or never true? “{s}.” Write one of these three words.", r, bad, w, "Draw the unit circle and mark the angles that are allowed.", None)


@HH.kind("figure", 2, [(1, Q(1, 3)), (4, Q(1, 4)), (6, Q(5, 6))])
def _(r, q):
    x, y = r * sp.cos(q * pi), r * sp.sin(q * pi)
    v = sp.expand(4 * (abs(x) + y))
    d = float(q) * 180
    P2 = {"P": d, "Q": 180 - d, "R": 180 + d, "S": -d}
    return N(f"A rectangle $PQRS$ has its vertices on the circle with centre $O$ and radius ${r}$. Its sides are parallel to the axes, and $P$ is at the angle ${L(q*pi)}$. Find the exact perimeter of the rectangle.", v,
             [(4 * abs(x) * y, "arc-area", "That is the area of the rectangle."), (sp.expand(2 * (abs(x) + y)), "half", "The coordinates of $P$ are only half of the sides."), (sp.expand(4 * abs(y - abs(x))) if y != abs(x) else 8 * r, "sign", "The lengths of the sides are added, not subtracted." if y != abs(x) else "The corner is not the point $(r,\\ r)$. Its distance from $O$ is $r$."), (4 * r, "arith", "The sides are shorter than the diameter. Use the coordinates of $P$.")],
             f"$P$ is $\\left({L(x)},\\ {L(y)}\\right)$. The sides are twice the distances from $P$ to the axes: ${L(2*abs(x))}$ and ${L(2*y)}$. The perimeter is $2\\left({L(2*abs(x))} + {L(2*y)}\\right) = {L(v)}$.",
             "Find the coordinates of $P$. How do they give the sides of the rectangle?", [f"Eq(simplify(4*{r}*(Abs(cos({S(q)}*pi))+sin({S(q)}*pi))-({v})), 0)"],
             ucirc(P2, [seg("P", "Q", color="accent"), seg("Q", "R", color="accent"), seg("R", "S", color="accent"), seg("S", "P", color="accent"), seg("O", "P", dashed=True)], show="OPQRS"))


@HH.kind("conceptual", 3, [("\\sin 35^\\circ", "\\cos 125^\\circ", "-k", ["k", "\\sqrt{1 - k^2}", "-\\sqrt{1 - k^2}"], "$125^\\circ = 90^\\circ + 35^\\circ$. The point at $125^\\circ$ is the point at $35^\\circ$ turned through a quarter turn, so $\\cos 125^\\circ = -\\sin 35^\\circ = -k$", ("That is $\\cos 35^\\circ$. Mark both angles on the circle.", "That is $-\\cos 35^\\circ$. After a quarter turn the $x$-coordinate comes from the sine, not from the cosine."), ("sin", 35, "cos", 125, "-k")),
                           ("\\cos 20^\\circ", "\\sin 200^\\circ", "-\\sqrt{1 - k^2}", ["\\sqrt{1 - k^2}", "-k", "k"], "$200^\\circ = 180^\\circ + 20^\\circ$, so $\\sin 200^\\circ = -\\sin 20^\\circ$. Since $20^\\circ$ is acute, $\\sin 20^\\circ = \\sqrt{1 - k^2}$, and the answer is $-\\sqrt{1 - k^2}$", ("That is $-\\cos 20^\\circ$. The question asks for a sine.", "That is $\\cos 20^\\circ$. The question asks for a sine of another angle."), ("cos", 20, "sin", 200, "-sqrt(1-k**2)")),
                           ("\\tan 40^\\circ", "\\tan 130^\\circ", "-\\frac{1}{k}", ["\\frac{1}{k}", "-k", "k"], "$130^\\circ = 90^\\circ + 40^\\circ$, so the radii at these two angles are perpendicular. Their gradients multiply to $-1$, and $\\tan 130^\\circ = -\\frac{1}{k}$", ("That is $-\\tan 40^\\circ$. A quarter turn also turns the ratio upside down.", "That is $\\tan 40^\\circ$. The angle $130^\\circ$ is a quarter turn further."), ("tan", 40, "tan", 130, "-1/k"))])
def _(a, b, v, bad, w, z, c):
    f, p, g, q, e = c
    fb = {0: ("sign",), 1: ("swap-xy", z[0]), 2: ("swap-xy", z[1])}
    return E(f"It is given that ${a} = k$. Write ${b}$ in terms of $k$, without any trigonometric function.", f"${v}$",
             [(f"${x}$", *fb[i]) for i, x in enumerate(bad)], w + ".", "How are the two angles related on the unit circle?", [f"Abs(({e}).subs(k, {f}{r_(p)}) - {g}{r_(q)}) < 1/10**12"])


# ---------------------------------------------------------------- I
II = Part("I", 2, "Identities", "Choose the form of $\\cos 2\\theta$ that uses only what you know.",
          "Move from one ratio to another and to double angles, exactly and with the right sign.",
          "$\\sin^2\\theta + \\cos^2\\theta = 1$, $\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$, $\\cos 2\\theta = \\cos^2\\theta - \\sin^2\\theta = 2\\cos^2\\theta - 1 = 1 - 2\\sin^2\\theta$.")


@II.kind("multi-step", 1, [("cos", Q(-2, 3), "\\pi < \\theta < \\frac{3\\pi}{2}", -1, "third"), ("sin", Q(-1, 3), "\\frac{3\\pi}{2} < \\theta < 2\\pi", 1, "fourth"), ("sin", Q(3, 4), "\\frac{\\pi}{2} < \\theta < \\pi", -1, "second")])
def _(f, k, iv, g, qd):
    o = g * rt(1 - k * k)
    s, c = (k, o) if f == "sin" else (o, k)
    v = sp.radsimp(s / c)
    of = "cos" if f == "sin" else "sin"
    return N(f"$\\{f}\\theta = {L(k)}$ and ${iv}$. Find the exact value of $\\tan\\theta$.", v,
             [(-v, "sign"), (sp.radsimp(c / s), "flipped"), (o, "stops-early", f"That is $\\{of}\\theta$."), (sp.nsimplify(s * c), "arith", "Tangent is a quotient, not a product.")],
             f"$\\{of}^2\\theta = 1 - {L(k*k)} = {L(1-k*k)}$. In the {qd} quadrant $\\{of}\\theta$ is {'positive' if g > 0 else 'negative'}, so $\\{of}\\theta = {L(o)}$. Then $\\tan\\theta = \\frac{{\\sin\\theta}}{{\\cos\\theta}} = {L(v)}$.",
             f"Find $\\{of}\\theta$ first. The interval tells you its sign.", [f"Eq(({s})**2+({c})**2, 1)", f"Eq(simplify(({s})/({c})-({v})), 0)", f"({o})*({g}) > 0"])


@II.kind("reverse", 2, [(Q(1, 8), Q(-3, 4)), (Q(-1, 9), Q(-2, 3)), (Q(-7, 25), Q(-3, 5))])
def _(k, v):
    return N(f"$\\cos 2\\theta = {L(k)}$ and $\\frac{{\\pi}}{{2}} < \\theta < \\pi$. Find the exact value of $\\cos\\theta$.", v,
             [(-v, "sign", "Cosine is negative in the second quadrant."), (rt((1 - k) / 2), "wrong-trig", "That is $\\sin\\theta$."), (v * v, "no-root", "That is $\\cos^2\\theta$."), (k / 2, "half", "Halving the angle does not halve the cosine.")],
             f"$2\\cos^2\\theta - 1 = {L(k)}$, so $\\cos^2\\theta = {L(v*v)}$. In the second quadrant cosine is negative, so $\\cos\\theta = {L(v)}$.",
             "Which form of $\\cos 2\\theta$ contains only $\\cos\\theta$?", [f"Eq(2*({S(v)})**2-1, {S(k)})"])


@II.kind("figure", 2, [(6, 8), (5, 8), (4, 7)])
def _(a, b):
    v = Q(b, 2 * a)
    A_ = math.degrees(math.acos(float(v)))
    assert 3 * A_ < 180
    c = a / sin_(A_) * sin_(180 - 3 * A_)
    return N(f"In triangle $ABC$, $BC = {a}$ cm and $AC = {b}$ cm. The angle at $B$ is twice the angle at $A$. Find the exact value of $\\cos A$.", v,
             [(Q(a, b), "arith", "That is $\\frac{\\sin A}{\\sin B}$, not $\\cos A$."), (Q(a, 2 * b), "flipped", "The two sides are exchanged."), (2 * v * v - 1, "stops-early", "That is $\\cos B$.")],
             f"$\\frac{{{b}}}{{\\sin 2A}} = \\frac{{{a}}}{{\\sin A}}$ and $\\sin 2A = 2\\sin A\\cos A$. So ${b}\\sin A = {a} \\cdot 2\\sin A\\cos A$. Since $\\sin A \\ne 0$, $\\cos A = \\frac{{{b}}}{{{2*a}}} = {L(v)}$.",
             "Use the sine rule and write $\\sin 2A$ with $\\sin A$ and $\\cos A$.", [f"Eq(Rational({b}, 2*{a}), {S(v)})", f"Eq(simplify({a}*2*sqrt(1-{S(v)}**2)*{S(v)} - {b}*sqrt(1-{S(v)}**2)), 0)"],
             draw({"A": (0, 0), "B": (c, 0), "C": on(b, A_)}, [seg("A", "B"), seg("B", "C", f"{a} cm"), seg("A", "C", f"{b} cm"), ang("A", "B", "C", "x"), ang("B", "A", "C", "2x")], show="ABC"))


@II.kind("multi-step", 2, [("+", Q(5, 4)), ("-", Q(1, 3)), ("+", Q(1, 2))])
def _(g, k):
    e = 1 if g == "+" else -1
    v = e * (k * k - 1)
    return N(f"It is given that $\\sin\\theta {g} \\cos\\theta = {L(k)}$. By squaring both sides, find the exact value of $\\sin 2\\theta$.", v,
             [(v / 2, "half", "That is $\\sin\\theta\\cos\\theta$."), (-v, "cos-sign", "Check the sign when you move $1$ to the other side."), (k * k, "stops-early", "$\\sin^2\\theta + \\cos^2\\theta = 1$ is still part of the square."), (2 * k, "arith")],
             f"$\\sin^2\\theta {g} 2\\sin\\theta\\cos\\theta + \\cos^2\\theta = {L(k*k)}$. This is $1 {g} \\sin 2\\theta = {L(k*k)}$, so $\\sin 2\\theta = {L(v)}$.",
             "After squaring, which two terms add up to $1$? What is the third term?", [f"Eq(expand((sin(x)+({e})*cos(x))**2 - ({e})*2*sin(x)*cos(x) - sin(x)**2 - cos(x)**2), 0)", f"Eq(1+({e})*({S(v)}), {S(k)}**2)"])


@II.kind("multi-step", 3, [(Q(1, 12),), (Q(1, 8),), (Q(5, 12),)])
def _(q):
    c, s = sp.cos(2 * q * pi), sp.sin(2 * q * pi)
    v = sp.expand(sp.radsimp((1 - c) / s))
    return N(f"It is given that $\\frac{{1 - \\cos 2x}}{{\\sin 2x}} = \\tan x$. Hence find the exact value of $\\tan {L(q*pi)}$. Leave no root in the denominator.", v,
             [(sp.expand(sp.radsimp((1 + c) / s)), "sign", "Check the sign of the cosine in the numerator."), (1 - c, "stops-early", "The numerator still has to be divided by $\\sin 2x$."), (sp.radsimp(s / c), "arith", "That is $\\tan 2x$."), (sp.expand(sp.radsimp(1 - s) / 1), "swap-xy")],
             f"With $x = {L(q*pi)}$, $2x = {L(2*q*pi)}$. So $\\tan {L(q*pi)} = \\left(1 {'- ' + L(c) if c > 0 else '+ ' + L(-c)}\\right) \\div {L(s)} = {L(v)}$.",
             "Which value of $x$ do you need, and what is $2x$?", ["Eq(simplify(((1-cos(2*x))/sin(2*x)-tan(x)).rewrite(cos).subs(x, 1).evalf()), 0) | (Abs(((1-cos(2*x))/sin(2*x)-tan(x)).subs(x, 0.7)) < 1/10**9)", f"Abs(tan({S(q)}*pi)-({v})) < 1/10**12"])


@II.kind("reverse", 3, [(8, 1), (12, 3), (20, Q(1, 2))])
def _(k, b):
    b = Q(b)
    n = 4 * b
    ag = lambda t: "x" if t == 1 else f"{t}x" if t.q == 1 else "\\frac{x}{2}"
    pr = lambda p, q: f"$({p},\\ {q})$"
    return E(f"The expression ${k}\\sin {ag(b)}\\cos {ag(b)}\\cos {ag(2*b)}$ can be written in the form $p\\sin qx$, where $p$ and $q$ are positive integers. Find the pair $(p,\\ q)$.", pr(k // 4, n),
             [(pr(k // 2, 2 * b), "stops-early", "That is only the first two factors. The last factor is still there."), (pr(k // 2, n), "double", "The formula was used twice, so the number in front is halved twice."), (pr(k, n), "arith", "$\\sin\\theta\\cos\\theta$ is half of $\\sin 2\\theta$.")],
             f"$\\sin {ag(b)}\\cos {ag(b)} = \\frac{{1}}{{2}}\\sin {ag(2*b)}$, so the expression is ${k//2}\\sin {ag(2*b)}\\cos {ag(2*b)}$. Use the formula again: ${'' if k == 4 else k//4}\\sin {ag(n)}$.",
             "Use $\\sin\\theta\\cos\\theta = \\frac{1}{2}\\sin 2\\theta$ twice.", [f"Eq(simplify({k}*sin({S(b)}*x)*cos({S(b)}*x)*cos({S(2*b)}*x)-{k//4}*sin({n}*x)), 0)"])


# ---------------------------------------------------------------- J
J = Part("J", 2, "Graphs of trigonometric functions", "Read the middle line first, then the height of the wave, then the period.",
         "Connect the constants of a sine or cosine function with its graph, its range and its symmetry.",
         "For $y = a\\sin(b(x - c)) + d$ with $b > 0$: amplitude $|a|$, period $\\frac{2\\pi}{b}$, middle line $y = d$. $\\tan x$ has period $\\pi$.")


def tr(a, f, arg, d):
    h = "" if a == 1 else "-" if a == -1 else str(a)
    return f"{h}\\{f} {arg}" + (f" {sg(d)}" if d else "")


@J.kind("direct", 1, [(-3, "sin", Q(2, 3), 4), (5, "cos", Q(1, 2), -2), (-2, "cos", Q(4), -1)])
def _(a, f, b, d):
    ag = "\\frac{2x}{3}" if b == Q(2, 3) else "\\frac{x}{2}" if b == Q(1, 2) else "4x"
    mx, T = d + abs(a), 2 * pi / b
    pr = lambda p, q: f"$\\left({L(p)},\\ {L(q)}\\right)$" if "frac" in L(q) else f"$({L(p)},\\ {L(q)})$"
    return E(f"$f(x) = {tr(a, f, ag, d)}$, with $x$ in radians. Write down the greatest value of $f$ and its period, as a pair (greatest value, period).", pr(mx, T),
             [(pr(mx, b), "b-as-period"), (pr(mx, 2 * pi * b), "times-b", "$2\\pi$ is divided by $b$, not multiplied by it."), (pr(d - abs(a), T), "sign", "That is the least value of $f$."), (pr(abs(a), T), "stops-early", "That is the amplitude, not the greatest value.")],
             f"The {'sine' if f == 'sin' else 'cosine'} takes values from $-1$ to $1$, so the greatest value of $f$ is ${d} + {abs(a)} = {mx}$. The period is $2\\pi \\div {L(b)} = {L(T)}$.",
             "What is the largest number that the sine or cosine term can add? How often does the wave repeat?", [f"Eq({d}+Abs({a}), {mx})", f"Eq(simplify({f}({S(b)}*(x+{T}))-{f}({S(b)}*x)), 0)"])


@J.kind("figure", 2, [(3, 2, -1, 2, Q(1, 4), 2, (-5, 3)), (2, Q(1, 2), 1, 4, Q(1, 2), 2, (-2, 4)), (-2, 4, 1, 1, Q(1, 8), 2, (-2, 4))])
def _(a, b, d, hi, st, ev, y):
    b = Q(b)
    ag = lambda t: "x" if t == 1 else f"{t}x" if Q(t).q == 1 else "\\frac{x}{%d}" % Q(t).q
    eq = lambda a_, b_, d_: f"$y = {tr(a_, 'cos', ag(Q(b_)), d_)}$"
    T = 2 / b
    return E("Write the equation of the graph in the form $y = a\\cos bx + d$ with $b > 0$.", eq(a, b, d),
             [(eq(a, 2 / b if 2 / b != b else 2 * b, d), "b-as-period", "$b$ was read wrongly from the period. $b = \\frac{2\\pi}{\\text{period}}$."), (eq(2 * a, b, d), "whole-swing"), (eq(-a, b, d), "wrong-start"), (eq(a, b, 0), "stops-early", "The graph is not centred on the $x$-axis. Find its middle line.")],
             f"The graph runs from ${d-abs(a)}$ to ${d+abs(a)}$, so the middle line is $y = {d}$ and the amplitude is ${abs(a)}$. It starts at its {'highest' if a > 0 else 'lowest'} point, so $a = {a}$. The period is ${L(T*pi)}$, so $b = {L(b)}$. The equation is {eq(a, b, d)}.",
             "Find the highest value, the lowest value and the length of one full wave.", [f"Eq({a}*cos({S(b)}*0)+({d}), {a+d})", f"Eq({a}*cos({S(b)}*{S(T/2)}*pi)+({d}), {d-a})", f"Eq({S(b)}*{S(T)}*pi, 2*pi)"],
             tw([lambda x: a * math.cos(float(b) * x) + d], hi, st, y, every=ev))


@J.kind("figure", 2, [(Q(1, 3), 2, 1), (Q(5, 6), 1, 2), (Q(2, 3), 3, -1)])
def _(c, a, d):
    return N("The graph shows $y = a\\sin(x - c) + d$, where $a > 0$ and $0 < c < 2\\pi$. Find the exact value of $c$.", c * pi,
             [((c + Q(1, 2)) * pi, "stops-early", "That is where the graph is highest. Sine starts on the middle line."), ((c + 1) * pi, "sign", "There the graph crosses the middle line going down. With $a > 0$ it must go up."), ((2 - c) * pi, "sign", "The graph of $y = \\sin(x - c)$ is moved to the right, not to the left.")],
             f"The middle line is $y = {d}$. A sine wave with $a > 0$ starts on its middle line and goes up. The graph does this at $x = {L(c*pi)}$, so $c = {L(c*pi)}$.",
             "Find the middle line. Where does the graph cross it going up?", [f"Eq({a}*sin({S(c)}*pi-{S(c)}*pi)+({d}), {d})", f"Eq({a}*sin({S(c+Q(1, 2))}*pi-{S(c)}*pi)+({d}), {a+d})"],
             tw([lambda x: a * math.sin(x - float(c) * math.pi) + d], Q(7, 3), Q(1, 6), (d - a - 1, d + a + 1), every=2))


@J.kind("recall", 2, [("\\tan 2x", "\\pi", [Q(1, 4), Q(3, 4)], [0, Q(1, 2), 1], [Q(1, 2), Q(3, 2)], 2), ("\\tan\\frac{x}{2}", "4\\pi", [1, 3], [0, 2, 4], [Q(1, 2), Q(3, 2)], Q(1, 2)), ("\\tan 3x", "\\frac{2\\pi}{3}", [Q(1, 6), Q(1, 2)], [0, Q(1, 3), Q(2, 3)], [Q(1, 2), Q(3, 2)], 3)])
def _(f, hi, v, z, w, b):
    e = lambda q: "$" + ",\\ ".join(f"x = {L(Q(t)*pi)}" for t in q) + "$"
    return E(f"Write down the equations of all vertical asymptotes of the graph of $y = {f}$ for $0 \\le x \\le {hi}$.", e(v),
             [(e(z), "arith", "These are the zeros of the function. Asymptotes are where the cosine is zero."), (e(w), "times-b", "These are the asymptotes of $y = \\tan x$. The angle inside the function is different here."), (e(v[:1]), "one-of-two", "There is one more asymptote in the interval.")],
             f"The tangent is undefined when the angle inside it is $\\frac{{\\pi}}{{2}}$ or $\\frac{{3\\pi}}{{2}}$. Solving for $x$ gives {e(v)}. The next one lies outside the interval.",
             "For which angles is the cosine equal to $0$?", [f"Eq(cos({S(b)}*{S(t)}*pi), 0)" for t in v] + [f"{S(b)}*{S(v[1])}+1 > {S(b)}*{S(z[-1])}"])


@J.kind("figure", 3, [("\\cos 2x", 2, "cos", Q(2, 5), "\\pi - 0.4", ["\\pi + 0.4", "2\\pi - 0.4", "\\frac{\\pi}{2} + 0.4"], 1, Q(1, 4), "Between two neighbouring highest points, at $x = 0$ and $x = \\pi$, the graph is symmetric about $x = \\frac{\\pi}{2}$"),
                      ("\\sin 3x", 3, "sin", Q(1, 5), "\\frac{\\pi}{3} - 0.2", ["\\frac{\\pi}{3} + 0.2", "\\pi - 0.2", "\\frac{2\\pi}{3} + 0.2"], Q(2, 3), Q(1, 6), "The first arch goes from $x = 0$ to $x = \\frac{\\pi}{3}$ and is symmetric about $x = \\frac{\\pi}{6}$"),
                      ("\\sin\\frac{x}{2}", Q(1, 2), "sin", Q(1), "2\\pi - 1", ["2\\pi + 1", "\\pi - 1", "4\\pi + 1"], 2, Q(1, 2), "The first arch goes from $x = 0$ to $x = 2\\pi$ and is symmetric about $x = \\pi$")])
def _(f, b, fn, x0, key, bad, hi, st, w):
    F_ = math.sin if fn == "sin" else math.cos
    k = F_(float(b) * float(x0))
    py = key.replace("\\frac{\\pi}{3}", "pi/3").replace("2\\pi", "2*pi").replace("\\pi", "pi")
    y = {"P": (float(x0) / math.pi, k), "Q": (float(sp.sympify(py)) / math.pi, k)}
    return E(f"A horizontal line meets the graph of $y = {f}$ at $P$ and $Q$, as shown. The $x$-coordinate of $P$ is ${float(x0):g}$. Find the exact $x$-coordinate of $Q$ in terms of $\\pi$.", f"${key}$",
             [(f"${bad[0]}$", "sign", "$Q$ is as far before the end of the wave part as $P$ is after its start."), (f"${bad[1]}$", "times-b", "Look at the period. This graph does not have the period of $\\sin x$ or $\\cos x$."), (f"${bad[2]}$", "arith", "$P$ and $Q$ are mirror images, not a shift of each other.")],
             f"{w}. So $Q$ is as far from the right end as $P$ is from the left end, and its $x$-coordinate is ${key}$.",
             "Which vertical line is halfway between $P$ and $Q$?", [f"Abs({fn}({S(Q(b))}*({py}))-{fn}({S(Q(b)*x0)})) < 1/10**12", f"{py} > {S(x0)}"],
             tw([lambda x: F_(float(b) * x)], hi, st, (-2, 2), pts=y, ks=[k], every=1))


@J.kind("reverse", 3, [(3, "sin 2x", 5), (4, "cos x", 3), (2, "sin 3x", 9)])
def _(a, f, n):
    k = Q(a * (n + 1), n - 1)
    return N(f"$f(x) = k + {a}\\{f}$, where $k$ is a constant. The greatest value of $f$ is ${n}$ times its least value, and both are positive. Find $k$.", k,
             [(Q(a * (n - 1), n + 1), "flipped", "With this $k$ the least value is negative."), (Q(2 * a, n - 1), "arith", f"The least value is $k - {a}$. Multiply the whole of it by ${n}$."), (a * n, "arith", f"The greatest value is $k + {a}$, not ${n} \\cdot {a}$.")],
             f"The greatest value is $k + {a}$ and the least is $k - {a}$. So $k + {a} = {n}(k - {a})$, which gives ${n-1}k = {a*(n+1)}$ and $k = {L(k)}$.",
             "Write the greatest and the least value of $f$ with $k$.", [f"Eq({S(k)}+{a}, {n}*({S(k)}-{a}))", f"{S(k)}-{a} > 0"])


# ---------------------------------------------------------------- K
K = Part("K", 2, "Models of things that repeat", "Check a model at one time that you know. The angles are in radians.",
         "Build a sine or cosine model from a description or a graph and use it in both directions.",
         "Middle value $= \\frac{\\text{max} + \\text{min}}{2}$, amplitude $= \\frac{\\text{max} - \\text{min}}{2}$, $b = \\frac{2\\pi}{\\text{period}}$.")


@K.kind("stripped-drill", 1, [(5, 2, "seconds", 120), (3, 4, "seconds", 240), (8, 20, "minutes", 20)])
def _(n, mi, u, T):
    b = Q(2 * n, T) * pi
    return N(f"A wheel makes ${n}$ full turns in ${mi}$ minutes at a steady speed. The height of a point on its edge is $h(t) = a\\cos bt + d$, where $t$ is the time in {u} and $b > 0$. Find the exact value of $b$.", b,
             [(Q(T, n), "b-as-period", f"That is the time of one turn. $b$ is $2\\pi$ divided by it."), ((Q(2 * n, mi) if u == "seconds" else Q(n, T)) * pi, "arith", "The time is in seconds, so the minutes have to be changed." if u == "seconds" else "One full turn is $2\\pi$, not $\\pi$."), (Q(2 * T, n) * pi, "times-b", "$2\\pi$ is divided by the period, not multiplied.")],
             f"One turn takes $\\frac{{{T}}}{{{n}}} = {L(Q(T, n))}$ {u}. So $b = 2\\pi \\div {L(Q(T, n))} = {L(b)}$.",
             f"How long does one full turn take, in {u}?", [f"Eq({b}*Rational({T},{n}), 2*pi)"])


@K.kind("modelling", 2, [(15, 3, 24, 8, 11), (14, 2, 30, 18, 22), (17, 5, 11, -5, 9)])
def _(tm, tn, mx, mn, q):
    d, a = Q(mx + mn, 2), Q(mx - mn, 2)
    v = d + a * sp.cos(pi * Q(q - tm, 12))
    lin_ = mx - Q(abs(q - tm), 12) * (mx - mn)
    cl = lambda t: f"{t}:00"
    df = abs(q - tm)
    return N(f"The temperature in a town is modelled by a cosine function of time with a period of $24$ hours. It is highest, ${mx}^\\circ\\text{{C}}$, at {cl(tm)} and lowest, ${mn}^\\circ\\text{{C}}$, at {cl(tn)}. Find the temperature in $^\\circ\\text{{C}}$ that the model gives at {cl(q)} on the same day.", v,
             [(d, "stops-early", "That is the middle temperature."), (2 * d - v, "sign", "Check whether this time is closer to the highest or to the lowest temperature."), (round(float(lin_), 1), "arith", "The temperature does not change by the same amount every hour."), (a, "stops-early", "That is the amplitude.")],
             f"The middle temperature is ${L(d)}$ and the amplitude is ${L(a)}$. {cl(q)} is ${df}$ hours {'before' if q < tm else 'after'} the highest value, and ${df}$ hours is an angle of $\\frac{{2\\pi}}{{24}} \\cdot {df} = {L(pi*Q(df, 12))}$. So the temperature is ${L(d)} + {L(a)}\\cos {L(pi*Q(df, 12))} = {L(v)}$.",
             "Measure time from the warmest moment. How many hours are there to the time in question?", [f"Eq({S(d)}+{S(a)}*cos(2*pi*({q}-{tm})/24), {S(v)})", f"Eq({S(d)}+{S(a)}*cos(2*pi*({tn}-{tm})/24), {mn})"], f=lambda t: f"${L(t)}$" if t.q == 1 else f"${float(t):g}$")


@K.kind("figure", 2, [(5, 11, 9, 1), (7, 15, 10, 2), (9, 19, 7, 3)])
def _(tm, tn, mx, mn):
    T = 2 * (tn - tm)
    d, a = Q(mx + mn, 2), Q(mx - mn, 2)
    c = tm - T // 4
    hi = 24
    fig = plane(x=(0, hi), y=(0, 12), data=True, xStep=1 if T == 12 else 1, yStep=1, xLabel="t (hours)", yLabel="h (metres)", paths=curve(lambda x: float(a) * math.sin(2 * math.pi / T * (x - c)) + float(d), (0, hi), (0, 12), 120), points=[(tm, mx, "A"), (tn, mn, "B")])
    return N(f"The depth of water is modelled by $h(t) = a\\sin(b(t - c)) + d$ with $a > 0$ and $b > 0$. The graph has a highest point $A({tm},\\ {mx})$ and the next lowest point is $B({tn},\\ {mn})$. Find the smallest positive value of $c$.", c,
             [(tm, "wrong-start", "That is the time of the highest point. Sine starts on the middle line, a quarter of a period earlier."), (Q(tm + tn, 2), "sign", "There the graph crosses the middle line going down. With $a > 0$ it must go up."), (T, "b-as-period", "That is the period."), (Q(T, 4), "stops-early", "That is a quarter of the period.")],
             f"From $A$ to $B$ is half a period, so the period is $2 \\cdot {tn-tm} = {T}$ hours. A sine wave crosses its middle line going up a quarter of a period, ${T//4}$ hours, before a highest point: $c = {tm} - {T//4} = {c}$.",
             "How long before a highest point does the graph cross the middle line going up?", [f"Eq({S(a)}*sin(2*pi/{T}*({tm}-{c}))+{S(d)}, {mx})", f"Eq({S(a)}*sin(2*pi/{T}*({tn}-{c}))+{S(d)}, {mn})", f"{c}-{T} < 0"], fig)


@K.kind("multi-step", 2, [(12, 10, 15, 18), (9, 8, 20, 4), (15, 12, 12, 20)])
def _(p, q, n, y):
    k = Q(p - y, q)
    t = math.acos(float(k)) * n / math.pi
    return G(f"The height of a seat on a Ferris wheel is $h(t) = {p} - {q}\\cos\\frac{{\\pi t}}{{{n}}}$ metres, where $t$ is the time in seconds after the start. Find the first time when the seat is ${y}$ m high. Give the answer in seconds, correct to 3 significant figures.", t,
             [(2 * n - t, "one-of-two", "At this time the seat is at this height on the way down."), (n - t, "sign", "The sign of the cosine was lost."), (n * Q(y - p + q, 2 * q), "arith", "The height does not grow at a constant speed."), (n / math.pi * math.asin(abs(float(k))), "wrong-trig")],
             f"${p} - {q}\\cos\\frac{{\\pi t}}{{{n}}} = {y}$ gives $\\cos\\frac{{\\pi t}}{{{n}}} = {L(k)}$. The first solution is $t = \\frac{{{n}}}{{\\pi}}\\cos^{{-1}}\\left({L(k)}\\right) = @$ s. A graph of $h$ and the line $y = {y}$ shows the same point. Set the calculator to radians.",
             "Find the value of the cosine first. Which is the first positive angle that has it?", f"{n}/pi*acos({S(k)})")


@K.kind("conceptual", 3, [(10, 8, 24, 4, "a sixth of a turn", 8, 12), (12, 10, 24, 6, "a quarter of a turn", 10, 12), (15, 12, 24, 8, "a third of a turn", 10, 12)])
def _(p, q, T, lag, w, t, n):
    f = lambda x: sp.nsimplify(p - q * sp.cos(pi * Q(x, n)))
    v = f(t - lag)
    return N(f"The height of seat $A$ on a Ferris wheel is $h(t) = {p} - {q}\\cos\\frac{{\\pi t}}{{{n}}}$ metres, where $t$ is in minutes. Seat $B$ is on the same wheel, {w} behind seat $A$. Find the exact height of seat $B$ in metres when $t = {t}$.", v,
             [(f(t), "stops-early", "That is the height of seat $A$ at this time."), (f(t + lag), "sign", "Seat $B$ is behind seat $A$, so it reaches each height later."), (p, "arith", "That is the height of the centre of the wheel."), (f(t) - f(lag), "arith", "Heights cannot be subtracted like this. Shift the time.")],
             f"One turn takes ${T}$ minutes, so seat $B$ is always ${lag}$ minutes behind. At $t = {t}$ it is where seat $A$ was at $t = {t} - {lag} = {t-lag}$: $h({t-lag}) = {p} - {q}\\cos {L(pi*Q(t-lag, n))} = {L(v)}$ m.",
             "How many minutes later does seat $B$ reach the place where seat $A$ is now?", [f"Eq({p}-{q}*cos(pi*({t}-{lag})/{n}), {v})", f"Eq(2*pi/(pi/{n}), {T})"])


@K.kind("reverse", 3, [(5, 4, Q(1, 3), "one third"), (7, 2, Q(2, 3), "two thirds"), (6, 4, Q(1, 4), "one quarter")])
def _(d, a, f, w):
    v = d - a * sp.cos(pi * f)
    hf = f * 6
    return N(f"The depth of water in a harbour is $D(t) = {d} + {a}\\cos\\frac{{\\pi t}}{{6}}$ metres, where $t$ is in hours. In each period of $12$ hours the depth is less than $k$ metres for exactly {w} of the time. Find the exact value of $k$.", v,
             [(2 * d - v, "sign", f"The depth is greater than this value, not less, for {w} of the time."), (d - a + 2 * a * f, "arith", "The depth does not change at a constant speed, so the fraction of the time is not the fraction of the height."), (d - a, "ends", "That is the least depth. The water is never below it."), (d, "arith", "The depth is below the middle value for exactly half of the time.")],
             f"The depth is least at $t = 6$. It is below $k$ for ${L(12*f)}$ hours, which is ${L(hf)}$ hours on each side of $t = 6$. So $k = D(6 - {L(hf)}) = {d} + {a}\\cos {L(pi*(6-hf)/6)} = {L(v)}$.",
             "The time with little water lies symmetrically around the lowest point. When does it begin?", [f"Eq({d}+{a}*cos(pi*(6-{S(hf)})/6), {v})", f"Eq({d}+{a}*cos(pi*(6+{S(hf)})/6), {v})", f"Eq(2*{S(hf)}/12, {S(f)})"])


# ---------------------------------------------------------------- L
LL = Part("L", 3, "Trigonometric equations", "Count how many solutions the interval should hold before you write the answer.",
          "Solve equations and inequalities with sine, cosine and tangent in a given interval and find every solution.",
          "Partners: $\\sin$: $x$ and $\\pi - x$. $\\cos$: $x$ and $-x$. $\\tan$: add $\\pi$. Then add full turns as far as the interval allows.")


@LL.kind("direct", 2, [("2\\sin x = -\\sqrt{3}", "2*sin(x)+sqrt(3)", [Q(-2, 3), Q(-1, 3)], [[Q(4, 3), Q(5, 3)], [Q(1, 3), Q(2, 3)], [Q(-1, 3)]]),
                       ("\\sqrt{2}\\cos x = 1", "sqrt(2)*cos(x)-1", [Q(-1, 4), Q(1, 4)], [[Q(1, 4), Q(7, 4)], [Q(-3, 4), Q(3, 4)], [Q(1, 4)]]),
                       ("\\sqrt{3}\\tan x = -1", "sqrt(3)*tan(x)+1", [Q(-1, 6), Q(5, 6)], [[Q(5, 6), Q(11, 6)], [Q(-5, 6), Q(1, 6)], [Q(-1, 6)]])])
def _(t, py, v, bad):
    f = lambda q: lst([Q(a) * pi for a in q])
    return E(f"Solve ${t}$ for $-\\pi \\le x \\le \\pi$. Give all solutions in radians.", f(v),
             [(f(bad[0]), "wrong-interval", "Not all of these lie between $-\\pi$ and $\\pi$."), (f(bad[1]), "sign", "The sign of the value is wrong. Check the quadrants."), (f(bad[2]), "one-of-two")],
             f"Write the equation as one ratio equal to a number. The reference angle is ${L(min(abs(a) for a in v)*pi)}$. The angles between $-\\pi$ and $\\pi$ in the right quadrants are {f(v)}.",
             "A point in the lower half of the circle can be given by a negative angle.", [f"Eq(simplify(({py}).subs(x, {S(a)}*pi)), 0)" for a in v])


@LL.kind("multi-step", 2, [("\\sin 2x = \\frac{\\sqrt{3}}{2}", "sin(2*x)-sqrt(3)/2", 2, [Q(1, 6), Q(1, 3)], [([Q(1, 3), Q(2, 3)], "not-divided"), ([Q(1, 6), Q(5, 6)], "arith", "The partner $\\pi - \\ldots$ belongs to $2x$, before dividing by $2$."), ([Q(1, 6)], "one-of-two")]),
                           ("\\cos 2x = \\frac{1}{2}", "cos(2*x)-1/2", 2, [Q(1, 6), Q(5, 6)], [([Q(1, 3), Q(5, 3)], "not-divided"), ([Q(1, 6), Q(1, 3)], "arith", "The partner of $\\frac{\\pi}{3}$ for cosine is $2\\pi - \\frac{\\pi}{3}$, not $\\pi - \\frac{\\pi}{3}$."), ([Q(1, 6)], "one-of-two")]),
                           ("\\cos 3x = -\\frac{1}{2}", "cos(3*x)+1/2", 3, [Q(2, 9), Q(4, 9), Q(8, 9)], [([Q(2, 3), Q(4, 3)], "not-divided"), ([Q(2, 9), Q(4, 9)], "one-of-two", "$3x$ goes from $0$ to $3\\pi$. There is one more solution after the first full turn."), ([Q(1, 9), Q(5, 9), Q(7, 9)], "sign", "The sign of the cosine was lost.")])])
def _(t, py, b, v, bad):
    f = lambda q: lst([Q(a) * pi for a in q])
    return E(f"Solve ${t}$ for $0 \\le x \\le \\pi$. Give all solutions in radians.", f(v), [(f(w[0]), *w[1:]) for w in bad],
             f"If $0 \\le x \\le \\pi$, then $0 \\le {b}x \\le {b}\\pi$. In this interval ${b}x$ is {', '.join(f'${L(b*a*pi)}$' for a in v)}. Dividing by ${b}$ gives {f(v)}.",
             f"Find all values of ${b}x$ first. In what interval does ${b}x$ lie?", [f"Eq(simplify(({py}).subs(x, {S(a)}*pi)), 0)" for a in v] + [f"{S(v[-1])} <= 1"])


@LL.kind("conceptual", 2, [(3, 1, "\\sin^2 x = 3\\cos^2 x", Q(1, 3)), (1, 3, "3\\sin^2 x = \\cos^2 x", Q(1, 6)), (1, 1, "\\sin^2 x = \\cos^2 x", Q(1, 4))])
def _(n, d, t, r):
    v = [r, 1 - r, 1 + r, 2 - r]
    f = lambda q: lst([Q(a) * pi for a in q])
    k = rt(Q(n, d))
    return E(f"Solve ${t}$ for $0 \\le x \\le 2\\pi$. Give all solutions in radians.", f(v),
             [(f([r, 1 + r]), "one-of-two", "A square root has two signs. The negative tangent gives two more solutions."), (f([r]), "one-of-two", "This is only the solution in the first quadrant."), (f([r, 1 - r]), "wrong-interval", "The solutions in the lower half of the circle are missing.")],
             f"$\\cos x$ cannot be $0$ here, because then $\\sin x$ would be $0$ too. Divide by $\\cos^2 x$: $\\tan^2 x = {L(Q(n, d))}$, so $\\tan x = \\pm {L(k)}$. There is one solution in each quadrant: {f(v)}.",
             "Turn the equation into one about $\\tan x$. Do not lose a sign.", [f"Eq(simplify((Rational({n},{d})*cos(x)**2-sin(x)**2).subs(x, {S(a)}*pi)), 0)" for a in v])


@LL.kind("multi-step", 3, [("\\cos 2x = 3\\cos x + 1", "cos(2*x)-3*cos(x)-1", "cos", "2\\cos^2 x - 3\\cos x - 2 = 0", "(2\\cos x + 1)(\\cos x - 2) = 0", Q(-1, 2), 2, [Q(2, 3), Q(4, 3)], [[Q(1, 3), Q(5, 3)], [Q(2, 3)], [Q(7, 6), Q(11, 6)]]),
                           ("\\cos 2x + 3 = 5\\cos x", "cos(2*x)+3-5*cos(x)", "cos", "2\\cos^2 x - 5\\cos x + 2 = 0", "(2\\cos x - 1)(\\cos x - 2) = 0", Q(1, 2), 2, [Q(1, 3), Q(5, 3)], [[Q(2, 3), Q(4, 3)], [Q(1, 3)], [Q(1, 6), Q(5, 6)]]),
                           ("\\cos 2x = 7\\sin x + 4", "cos(2*x)-7*sin(x)-4", "sin", "2\\sin^2 x + 7\\sin x + 3 = 0", "(2\\sin x + 1)(\\sin x + 3) = 0", Q(-1, 2), -3, [Q(7, 6), Q(11, 6)], [[Q(1, 6), Q(5, 6)], [Q(7, 6)], [Q(2, 3), Q(4, 3)]])])
def _(t, py, fn, q1, q2, u, no, v, bad):
    f = lambda q: lst([Q(a) * pi for a in q])
    return E(f"Solve ${t}$ for $0 \\le x \\le 2\\pi$. Give all solutions in radians.", f(v),
             [(f(bad[0]), "sign", "The sign of the value was lost when the factor was set equal to $0$."), (f(bad[1]), "one-of-two"), (f(bad[2]), "swap-xy", "Sine and cosine were mixed up in the last step.")],
             f"Use $\\cos 2x = {'2\\cos^2 x - 1' if fn == 'cos' else '1 - 2\\sin^2 x'}$: ${q1}$, so ${q2}$. $\\{fn} x = {no}$ is impossible, and $\\{fn} x = {L(u)}$ gives {f(v)}.",
             f"Replace $\\cos 2x$ by the form that contains only $\\{fn} x$. You get a quadratic equation.", [f"Eq(simplify(({py}).subs(x, {S(a)}*pi)), 0)" for a in v] + [f"Abs({no}) > 1"])


@LL.kind("figure", 3, [("\\sin x = 0.3", lambda x: math.sin(x), Q(3, 10), 4, 6, "sin", 1, [1, 5, 2], "The solutions form two pairs. Each pair is symmetric about a highest point, at $x = \\frac{\\pi}{2}$ and $x = \\frac{5\\pi}{2}$. The sums of the pairs are $\\pi$ and $5\\pi$"),
                      ("\\cos x = 0.7", lambda x: math.cos(x), Q(7, 10), 4, 8, "cos", 1, [2, 6, 4], "The solutions form two pairs. One pair is symmetric about the lowest point at $x = \\pi$, the other about the one at $x = 3\\pi$. The sums of the pairs are $2\\pi$ and $6\\pi$"),
                      ("\\sin 2x = 0.6", lambda x: math.sin(2 * x), Q(3, 5), 2, 3, "sin", 2, [Q(1, 2), Q(5, 2), 6], "The solutions form two pairs. Each pair is symmetric about a highest point, at $x = \\frac{\\pi}{4}$ and $x = \\frac{5\\pi}{4}$. The sums of the pairs are $\\frac{\\pi}{2}$ and $\\frac{5\\pi}{2}$")])
def _(t, f, k, hi, v, fn, b, bad, w):
    al = f"a{fn}({S(k)})/{b}"
    sols = [al, f"(pi-a{fn}({S(k)}))/{b}", f"({al}+2*pi/{b})", f"((pi-a{fn}({S(k)}))/{b}+2*pi/{b})"] if fn == "sin" else [al, f"(2*pi-{al})", f"(2*pi+{al})", f"(4*pi-{al})"]
    fb = [("one-of-two", "That is the sum of the first pair only."), ("one-of-two", "That is the sum of the second pair only."), ("arith", "The second pair lies further to the right, so its sum is larger than that of the first pair.") if b == 1 else ("not-divided", "That is the sum of the values of $2x$, not of $x$.")]
    return N(f"The diagram shows a wave and a horizontal line. Find the exact sum of all solutions of ${t}$ for $0 \\le x \\le {hi}\\pi$, in terms of $\\pi$. You do not have to solve the equation.", v * pi,
             [(Q(b_) * pi, *x) for b_, x in zip(bad, fb)], w + f", so the sum is ${v}\\pi$.",
             "The solutions form pairs, each symmetric about a turning point of the wave. What is the average of each pair?", ["Eq(simplify(" + "+".join(sols) + f"), {v}*pi)"], tw([f], hi, Q(hi, 8), (-2, 2), ks=[float(k)], every=1))


@LL.kind("explain", 3, [("2\\sin x \\ge \\sqrt{3}", "2*sin(x)-sqrt(3)", Q(1, 3), Q(2, 3), "\\le", Q(1, 6), Q(5, 6), 1), ("2\\cos x < -1", "-2*cos(x)-1", Q(2, 3), Q(4, 3), "<", Q(5, 6), Q(7, 6), 1), ("\\sqrt{2}\\sin x \\le -1", "-sqrt(2)*sin(x)-1", Q(5, 4), Q(7, 4), "\\le", Q(1, 4), Q(3, 4), 1)])
def _(t, py, a, b, s, c, d, _x):
    iv = lambda p, q, r=s: f"${L(p*pi)} {r} x {r} {L(q*pi)}$"
    return E(f"Solve the inequality ${t}$ for $0 \\le x \\le 2\\pi$. Write the answer as a double inequality for $x$.", iv(a, b),
             [(iv(c, d), "arith", "The end values are not right. Solve the equation first and check the exact values and signs."), (f"$x {s} {L(a*pi)}$", "one-of-two", "There are two end values. Look at the whole wave."), (iv(0, a), "ends", "Test one value from this interval in the inequality.")],
             f"The equation has the solutions ${L(a*pi)}$ and ${L(b*pi)}$. The value at the middle, $x = {L((a+b)/2*pi)}$, satisfies the inequality, so the solution is the interval between them: {iv(a, b)}.",
             "Solve the equation with $=$ first. Then look at the graph or the unit circle.", [f"Eq(simplify(({py}).subs(x, {S(a)}*pi)), 0)", f"Eq(simplify(({py}).subs(x, {S(b)}*pi)), 0)", f"({py}).subs(x, {S((a+b)/2)}*pi) > 0", f"({py}).subs(x, {S(a-Q(1, 12))}*pi) < 0"])


@LL.kind("conceptual", 3, [("2\\cos x - \\sqrt{3}", rt(3) / 2, Q(1, 6), Q(1, 2)), ("\\sqrt{2}\\cos x - 1", rt(2) / 2, Q(1, 4), rt(2) / 2), ("2\\cos x - 1", Q(1, 2), Q(1, 3), rt(3) / 2)])
def _(t, c, r, s):
    r2 = 2 - r
    rows = lambda *v: lst(v)
    return E(f"The equation $({t})(\\sin x - k) = 0$, where $k$ is a positive constant, has exactly three different solutions for $0 \\le x \\le 2\\pi$. Find both possible values of $k$.", rows(s, 1),
             [("$1$", "one-of-two", "Two solutions of the second factor are also possible if one of them is already a solution of the first factor."), (m(s), "one-of-two", "The second factor can also have exactly one solution."), (rows(-s, 1), "sign", "$k$ is positive."), (rows(0, 1), "ends", "$k$ is positive, so $0$ is not allowed.")],
             f"The first factor gives $x = {L(r*pi)}$ and $x = {L(r2*pi)}$. The second must add exactly one new solution. Either $\\sin x = k$ has only one solution, so $k = 1$, or it has two and one of them is ${L(r*pi)}$, so $k = \\sin {L(r*pi)} = {L(s)}$.",
             "How many solutions does the first factor give? In what two ways can the second add only one more?", [f"Eq(cos({S(r)}*pi), {c})", f"Eq(sin({S(r)}*pi), {s})", f"sin({S(r2)}*pi) < 0", "Eq(sin(pi/2), 1)"])


# ---------------------------------------------------------------- M
MM = Part("M", 3, "Exam-style problems", "Each problem joins two or three ideas. Write down what each part of the figure gives you.",
          "Join triangles, circles, identities and equations in one problem.",
          "Draw, name the unknown, find an exact relation, then solve.")


@MM.kind("figure", 3, [(6, Q(1, 3), 6 * rt(3)), (4, Q(1, 2), 4 * rt(2)), (12, Q(2, 3), sp.Integer(12))])
def _(r, q, d):
    t = q * pi
    v = sp.expand(r * r * (t - sp.sin(t)))
    a = float(q) * 90
    D0 = float(d)
    pts = {"A": (0, 0), "B": (D0, 0), "P": on(r, a), "Q": on(r, -a)}
    i1 = seg_poly(pts, r, -a, a, "u")
    pts2 = {}
    i2 = []
    for i in range(41):
        pts[f"w{i}"] = on(r, 180 - a + 2 * a * i / 40, (D0, 0))
        i2.append(f"w{i}")
    return N(f"Two circles have radius ${r}$ cm and centres $A$ and $B$, with $AB = {L(d)}$ cm. Find the exact area of the shaded region that lies inside both circles, in cm².", v,
             [(v / 2, "half", "That is only the part on one side of the common chord."), (r * r * t, "stops-early", "The two sectors overlap. Two triangles have to be taken away."), (sp.expand(r * r * (t + sp.sin(t))), "sign", "The triangles are subtracted from the sectors, not added.")],
             f"Let the circles meet at $P$ and $Q$. Half of $AB$ is ${L(d/2)}$, so $\\cos {HAT('P', 'A', 'B')} = {L(sp.nsimplify(d/2/r))}$ and ${HAT('P', 'A', 'Q')} = {L(t)}$. Each half of the region is a sector minus a triangle: $\\frac{{1}}{{2}} \\cdot {r}^2\\left({L(t)} - \\sin {L(t)}\\right)$. Two of them give ${L(v)}$ cm².",
             "Join the points where the circles meet. The region splits into two equal segments.", [f"Eq(2*acos(({d})/2/{r}), {S(q)}*pi)", f"Eq(expand(2*Rational(1,2)*{r}**2*({S(q)}*pi-sin({S(q)}*pi))), {v})"],
             draw(pts, [polygon(*i1, *i2, fill=True, color="accent"), circle("A", r), circle("B", r), seg("A", "B", dashed=True)], show="ABPQ", height=190))


@MM.kind("figure", 3, [(500, 40, 75), (800, 32, 64), (350, 25, 58)])
def _(d, a, b):
    v = d * sin_(a) * sin_(b) / sin_(b - a)
    at = d * sin_(b) / sin_(b - a)
    T = (at * sin_(a), at * cos_(a))
    return G(f"A straight road runs due north from $A$ to $B$, and $AB = {d}$ m. The bearing of a tree $T$ is ${b3(a)}$ from $A$ and ${b3(b)}$ from $B$. Find the shortest distance from $T$ to the road in metres, correct to 3 significant figures.", v,
             [(at, "stops-early", "That is the distance $AT$. The shortest distance is perpendicular to the road."), (d * sin_(a) / sin_(b - a), "stops-early", "That is the distance $BT$. The shortest distance is perpendicular to the road."), (d * sin_(a) * sin_(b) / sin_(180 - a - b), "arith", f"The angle $ATB$ is ${b}^\\circ - {a}^\\circ$."), (d * tan_(a), "arith", "$T$ is not directly east of $B$.")],
             f"${HAT('A', 'T', 'B')} = {b}^\\circ - {a}^\\circ = {b-a}^\\circ$. The sine rule gives $AT = \\frac{{{d}\\sin {180-b}^\\circ}}{{\\sin {b-a}^\\circ}}$. The perpendicular from $T$ to the road is $AT\\sin {a}^\\circ = @$ m.",
             "Find an angle of triangle $ABT$ at $T$, then one of its sides. The shortest distance makes a right angle with the road.", [f"{d}*sin{r_(b)}/sin{r_(b-a)}*sin{r_(a)}", f"{d}/(1/tan{r_(a)}-1/tan{r_(b)})"],
             draw({"A": (0, 0), "B": (0, d), "n": (0, T[1] * 1.08), "T": T}, [seg("A", "B", f"{d} m"), {"kind": "ray", "from": "B", "to": "n", "label": "N"}, seg("A", "T"), seg("B", "T"), ang("A", "B", "T", f"{a}°"), ang("B", "n", "T", f"{b}°")], show="ABT", height=220))


@MM.kind("modelling", 3, [(Q(3, 2), Q(5, 2), 20), (2, 5, 24), (Q(4, 5), 2, 18)])
def _(h, r, T):
    h, r = Q(h), Q(r)
    n = lambda x: f"{float(x):g}"
    al = math.acos(float(h / r))
    v = T * al / math.pi
    pts = {"O": (0, 0), "P": on(float(r), 35), "l": (-1.5 * float(r), -float(h)), "s": (1.5 * float(r), -float(h)), "F": (0, -float(h))}
    return G(f"A water wheel of radius ${n(r)}$ m has its centre $O$ at a height of ${n(h)}$ m above the water. It makes one full turn every ${T}$ seconds. For how many seconds in each turn is a point $P$ on the rim under water? Give the answer correct to 3 significant figures.", v,
             [(T - v, "rest", "That is the time above the water."), (v / 2, "half", "The right-angled triangle gives only half of the angle."), (T * math.asin(float(h / r)) / math.pi, "wrong-trig", "The height of the centre is the side next to the angle at $O$."), (T * float((r - h) / (2 * r)), "arith", "The fraction of the time is a fraction of the angle, not of the height.")],
             f"Let $\\alpha$ be the angle at $O$ between the vertical and the radius to the water line. $\\cos\\alpha = \\frac{{{n(h)}}}{{{n(r)}}}$. The arc under water has angle $2\\alpha$, so the time is $\\frac{{2\\alpha}}{{2\\pi}} \\cdot {T} = \\frac{{{T}}}{{\\pi}}\\cos^{{-1}}({n(h/r)}) = @$ s, with the calculator in radians.",
             "Draw the radii to the two points where the wheel enters and leaves the water. What angle do they make?", f"{T}*2*acos({S(h/r)})/(2*pi)",
             draw(pts, [circle("O", float(r)), seg("l", "s", color="blue"), seg("O", "P", f"{n(r)} m"), seg("O", "F", f"{n(h)} m", dashed=True)], show="OP", height=200))


@MM.kind("multi-step", 3, [(4, 6, rt(15) / 4, Q(-1, 4)), (4, 9, 2 * rt(2) / 3, Q(-1, 3)), (5, 8, rt(21) / 5, Q(-2, 5))])
def _(p, q, s, c):
    a2 = p * p + q * q - 2 * p * q * c
    a = rt(a2)
    assert a.is_Integer, a2
    return N(f"In triangle $ABC$, $AB = {p}$ cm, $AC = {q}$ cm and $\\sin A = {L(s)}$. The angle $A$ is obtuse. Find the exact length $BC$ in cm.", a,
             [(rt(p * p + q * q + 2 * p * q * c), "sign", "This is for the acute angle. The cosine of an obtuse angle is negative."), (rt(p * p + q * q), "pythagoras"), (a2, "no-root")],
             f"$\\cos^2 A = 1 - {L(s*s)} = {L(c*c)}$. Since $A$ is obtuse, $\\cos A = {L(c)}$. Then $BC^2 = {p}^2 + {q}^2 - 2 \\cdot {p} \\cdot {q} \\cdot \\left({L(c)}\\right) = {a2}$ and $BC = {a}$ cm.",
             "Find $\\cos A$ from $\\sin A$. What sign does it have?", [f"Eq(({s})**2+({S(c)})**2, 1)", f"Eq(sqrt({p}**2+{q}**2-2*{p}*{q}*({S(c)})), {a})"])


@MM.kind("reverse", 3, [("half of", Q(1, 2), Q(1, 12), 5), ("$\\frac{\\sqrt{2}}{2}$ times", rt(2) / 2, Q(1, 8), 4), ("$\\frac{\\sqrt{3}}{2}$ times", rt(3) / 2, Q(1, 6), 6)])
def _(w, k, q, r):
    f = lambda *z: lst([Q(a) * pi for a in z])
    o = Q(1, 2) - q
    d = 56
    return E(f"$[AB]$ is a diameter of a circle with radius ${r}$ cm. $C$ lies on the circle, and ${HAT('B', 'A', 'C')} = \\theta$ radians. The area of triangle $ABC$ is {w} the greatest area that it can have as $C$ moves. Find both possible values of $\\theta$.", f(q, o),
             [(f(q), "one-of-two"), (f(2 * q, 1 - 2 * q), "not-divided", "These are the values of $2\\theta$."), (f(q, 1 - q), "wrong-interval", "$\\theta$ is an acute angle, because the angle at $C$ is a right angle.")],
             f"The angle at $C$ is a right angle, so $AC = {2*r}\\cos\\theta$ and $BC = {2*r}\\sin\\theta$. The area is $\\frac{{1}}{{2}} \\cdot {2*r}\\cos\\theta \\cdot {2*r}\\sin\\theta = {r*r}\\sin 2\\theta$, and it is at most ${r*r}$. So $\\sin 2\\theta = {L(k)}$, $2\\theta = {L(2*q*pi)}$ or ${L((1-2*q)*pi)}$, and $\\theta = {L(q*pi)}$ or ${L(o*pi)}$.",
             "What is the angle at $C$? Write the area with $\\sin 2\\theta$.", [f"Eq(sin(2*{S(a)}*pi), {k})" for a in (q, o)] + [f"Eq(simplify(({2*r}*cos(x))*({2*r}*sin(x))/2-{r*r}*sin(2*x)), 0)"],
             draw({"o": (0, 0), "A": (-r, 0), "B": (r, 0), "C": on(r, d)}, [circle("o", r), seg("A", "B", f"{2*r} cm"), seg("A", "C"), seg("B", "C"), ang("A", "B", "C", "θ")], show="ABC", height=200))


@MM.kind("figure", 3, [(6, Q(1), 1.1655611852), (8, Q(2), 1.3241944), (5, Q(1, 2), .9674030)])
def _(r, k, x0):
    g = lambda x: math.tan(x) - (1 + float(k)) * x
    lo, hi = .5, 1.55
    for _i in range(80):
        mi = (lo + hi) / 2
        lo, hi = (mi, hi) if g(mi) < 0 else (lo, mi)
    v = lo
    assert abs(v - x0) < 1e-5
    w = {1: "equal to", 2: "twice"}.get(k, "half of")
    d = math.degrees(v)
    pts = {"O": (0, 0), "A": (r, 0), "T": (r, r * math.tan(v)), "B": on(r, d)}
    ids = seg_poly(pts, r, 0, d)
    co = f"{L(1+k)}" if k.q == 1 else "1.5"
    s = 57.29578
    return E(f"$[AT]$ is a tangent at $A$ to the circle with centre $O$ and radius ${r}$ cm. $OT$ meets the circle at $B$, and ${HAT('A', 'O', 'T')} = \\theta$ radians, where $0 < \\theta < \\frac{{\\pi}}{{2}}$. The shaded area is {w} the area of sector $OAB$. Find $\\theta$, correct to 3 significant figures.", dm(s3(v)),
             [(dm(s3w(v * s)), "degrees", "That is the angle in degrees. The answer must be in radians."), (dm(s3w(math.atan(float(1 + k)))), "arith", "Here the factor $\\theta$ on the right side of the equation was left out."), (dm(s3w(math.pi / 2 - v)), "wrong-trig", f"That is the angle at $T$.")],
             f"Triangle $OAT$ has area $\\frac{{1}}{{2}} \\cdot {r}^2\\tan\\theta$ and the sector has area $\\frac{{1}}{{2}} \\cdot {r}^2\\theta$. The condition makes the triangle ${co}$ times the sector, so $\\tan\\theta = {co}\\theta$. The calculator gives $\\theta = {s3(v)}$ as the only solution between $0$ and $\\frac{{\\pi}}{{2}}$.",
             "Write the area of triangle $OAT$ and of the sector with $\\theta$. The radius cancels.", [f"(tan(x)-{S(1+k)}*x).subs(x, {S(Q(s3(v)) - Q(1, 2 * 10**(2 if v > 1 else 3)))}) < 0", f"(tan(x)-{S(1+k)}*x).subs(x, {S(Q(s3(v)) + Q(1, 2 * 10**(2 if v > 1 else 3)))}) > 0"],
             draw(pts, [polygon(*ids, "T", fill=True, color="accent"), arc("O", r, -25, 115), seg("O", "A", f"{r} cm"), seg("A", "T"), seg("O", "T"), ang("O", "A", "T", "θ", radius=.9), ang("A", "O", "T", right=True)], show="OATB", height=210))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Look for a second way to see the figure or the equation.",
         "Use symmetry, nets and hidden quadratics in problems without a ready method.",
         "Unfold it, cut it into triangles, or count the same thing in two ways.")


@Z.kind("multi-step", 4, [(3, 3), (5, 4), (6, 3)])
def _(r, n):
    h = 2 * r * rt(6) / 3 if n == 3 else r * rt(2)
    v = 2 * r + h
    if n == 3:
        t = "Three equal balls of radius $%d$ cm lie on a table so that each one touches the other two. A fourth equal ball is placed on top so that it touches all three." % r
        c = [(-r, 0), (r, 0), (0, r * 1.7320508)]
        w = f"The four centres are the corners of a pyramid with all edges ${2*r}$ cm. The centre of the base triangle is $\\frac{{2}}{{3}} \\cdot {L(r*rt(3))} = {L(2*r*rt(3)/3)}$ cm from its corners, so the height of the pyramid is $\\sqrt{{{2*r}^2 - {L(Q(4*r*r, 3))}}} = {L(h)}$ cm."
        chk = f"Eq(sqrt((2*{r})**2-(Rational(2,3)*sqrt((2*{r})**2-{r}**2))**2), {h})"
    else:
        t = "Four equal balls of radius $%d$ cm lie on a table with their centres at the corners of a square, so that each one touches two others. A fifth equal ball is placed on top so that it touches all four." % r
        c = [(-r, -r), (r, -r), (r, r), (-r, r)]
        w = f"The five centres form a square pyramid with all edges ${2*r}$ cm. Half of the diagonal of the base is ${L(r*rt(2))}$ cm, so the height of the pyramid is $\\sqrt{{{2*r}^2 - {2*r*r}}} = {L(h)}$ cm."
        chk = f"Eq(sqrt((2*{r})**2-(sqrt(2)*{r})**2), {h})"
    pts = {f"c{i}": p for i, p in enumerate(c)}
    return N(f"{t} The figure shows the balls on the table from above. Find the exact height of the highest point of the top ball above the table, in cm.", v,
             [(r + h, "stops-early", "That is the height of the centre of the top ball."), (h, "stops-early", "That is the distance from the level of the lower centres to the centre of the top ball."), (4 * r, "arith", "The top ball sinks into the gap between the others.")],
             f"{w} The lower centres are ${r}$ cm above the table and the top point is ${r}$ cm above the top centre. The total height is ${L(v)}$ cm.",
             "Join the centres of all the balls. What solid do you get, and how long are its edges?", [chk, f"Eq(expand({r}+({h})+{r}), {v})"],
             draw(pts, [circle(f"c{i}", r) for i in range(n)], height=170))


@Z.kind("figure", 4, [(12, 4, Q(2, 3)), (8, 2, Q(1, 2)), (9, Q(3, 2), Q(1, 3))])
def _(l, r, q):
    v = sp.nsimplify(2 * l * sp.sin(q * pi / 2))
    r = Q(r)
    rs = f"{float(r):g}"
    hh = math.sqrt(l * l - float(r)**2)
    pts = {"V": (0, hh), "A": (float(r), 0), "b": (-float(r), 0)}
    sc = max(1, hh / (4 * float(r)))
    pts = {"V": (0, hh / sc), "A": (float(r), 0), "b": (-float(r), 0)}
    return N(f"A cone has base radius ${rs}$ cm and slant height ${l}$ cm. An ant starts at the point $A$ on the edge of the base, walks once around the cone on the curved surface and returns to $A$. Find the exact length of its shortest path in cm. (The figure is not to scale.)", v,
             [(2 * pi * r, "arith", "That is the way along the edge of the base. A path that climbs a little is shorter."), (2 * l, "arith", "That is the way up to the vertex and back down."), (sp.nsimplify(l * sp.sin(q * pi / 2)), "half", "That is only half of the straight line. The other half still has to be added."), (l, "arith", "Find the angle of the sector again.")],
             f"Cut the cone along $[VA]$ and lay it flat. It is a sector of radius ${l}$ with arc $2\\pi \\cdot {rs} = {L(2*pi*r)}$, so its angle is ${L(2*pi*r)} \\div {l} = {L(q*pi)}$. The shortest path is the straight line between the two ends of the arc: $2 \\cdot {l}\\sin {L(q*pi/2)} = {L(v)}$ cm.",
             "Cut the cone along $[VA]$ and lay the curved surface flat. What is the shortest path then?", [f"Eq(2*pi*{S(r)}/{l}, {S(q)}*pi)", f"Eq(sqrt(2*{l}**2-2*{l}**2*cos({S(q)}*pi)), {v})"],
             draw(pts, [*rim(pts, "e", float(r), 0), seg("V", "A", f"{l} cm"), seg("V", "b")], show="VA", height=200))


@Z.kind("multi-step", 4, [("\\cos 2x + 2\\sin x", "sin", -2, 2, 1), ("\\cos 2x - 6\\sin x", "sin", -2, -6, 1), ("\\cos 2x + 2\\cos x", "cos", 2, 2, -1)])
def _(t, fn, a, b, c):
    g = lambda u: a * u * u + b * u + c
    vx = Q(-b, 2 * a)
    inside = -1 <= vx <= 1
    vals = [g(-1), g(1)] + ([g(vx)] if inside else [])
    lo, hi = min(vals), max(vals)
    iv = lambda p, q: f"${L(p)} \\le y \\le {L(q)}$"
    ends = sorted([g(-1), g(1)])
    q_ = f"{a}u^2 {'+' if b > 0 else '-'} {abs(b)}u {sg(c)}"
    bad = [(iv(*ends), "ends", "The quadratic has a turning point between $u = -1$ and $u = 1$.")] if inside else [(f"$y \\le {L(g(vx))}$", "ends", f"The turning point at $u = {L(vx)}$ cannot be reached, because $u$ is a sine.")]
    bad += [(f"$y {'\\le' if a < 0 else '\\ge'} {L(g(vx))}$" if inside else iv(-abs(b) + 0, abs(b)), "ends", "The other end is missing. $u$ is only between $-1$ and $1$." if inside else f"That is the range of ${b}\\{fn} x$ alone. The term $\\cos 2x$ is missing."), (iv(-1 - abs(b), 1 + abs(b)), "arith", "The two terms do not reach their " + ("greatest values at the same $x$, nor their least values." if (a, b) == (-2, 2) else f"{'greatest' if a < 0 else 'least'} values at the same $x$.")), (iv(-1, 1), "arith", "That is the range of the cosine alone.")]
    return E(f"$f(x) = {t}$, where $x$ is any real number. Find the exact range of $f$. Write it as a double inequality for $y = f(x)$.", iv(lo, hi), bad,
             f"With $u = \\{fn} x$ the function is $y = {q_}$ for $-1 \\le u \\le 1$. The turning point is at $u = {L(vx)}$, which is {'inside' if inside else 'outside'} this interval. The values are ${L(g(-1))}$ at $u = -1$, ${L(g(1))}$ at $u = 1$" + (f" and ${L(g(vx))}$ at the turning point." if inside else ", and $y$ only decreases between them.") + f" So the range is {iv(lo, hi)}.",
             f"Write $f$ as a quadratic in $\\{fn} x$. Which values can $\\{fn} x$ take?", [f"Eq(Max({g(-1)}, {g(1)}{', ' + S(g(vx)) if inside else ''}), {S(hi)})", f"Eq(Min({g(-1)}, {g(1)}{', ' + S(g(vx)) if inside else ''}), {S(lo)})", f"Eq(simplify(cos(2*x)-({a}*{fn}(x)**2+({c}))), 0)"])


@Z.kind("figure", 4, [(1,), (2,), (4,)])
def _(s):
    v = sp.expand(s * (rt(5) - 1) / 2)
    b = float(v)
    A_, B_, C_ = (0, s * cos_(18)), (-s * sin_(18), 0), (s * sin_(18), 0)
    t = b / s  # AD = BD = BC
    D0 = tuple(A_[i] + (C_[i] - A_[i]) * t for i in (0, 1))
    return N(f"In triangle $ABC$, $AB = AC = {s}$ and $\\hat{{A}} = \\frac{{\\pi}}{{5}}$. The bisector of $\\hat{{B}}$ meets $[AC]$ at $D$. By comparing triangles $ABC$ and $BCD$, find the exact length $BC$.", v,
             [(sp.expand(s * (rt(5) + 1) / 2), "sign", "$BC$ lies opposite the smallest angle, so it is shorter than $AB$."), (Q(s, 2), "arith", "$D$ is not the midpoint of $[AC]$."), (sp.expand(s * (3 - rt(5)) / 2), "stops-early", "That is the length $DC$."), (s * (rt(5) - 1), "half")],
             f"The other angles are $\\frac{{2\\pi}}{{5}}$, so the bisector makes $\\frac{{\\pi}}{{5}}$ at $B$. Then $AD = BD = BC = x$ and $DC = {s} - x$. Triangles $ABC$ and $BCD$ have the same angles, so $\\frac{{{s}}}{{x}} = \\frac{{x}}{{{s} - x}}$. This gives $x^2 + {'' if s == 1 else s}x - {s*s} = 0$ and $x = {L(v)}$.",
             "Find all the angles in the figure. Which three segments are equal?", [f"Eq(expand(({v})**2+{s}*({v})-{s}**2), 0)", f"Abs(2*{s}*sin(pi/10)-({v})) < 1/10**12"],
             draw({"A": A_, "B": B_, "C": C_, "D": D0}, [seg("A", "B", str(s)), seg("B", "C"), seg("C", "A"), seg("B", "D", color="accent"), ang("A", "B", "C", "π/5")], show="ABCD", height=220))


@Z.kind("conceptual", 4, [("\\sin 3x = \\sin x", "\\pi", 4, "3x = x + 2n\\pi$ gives $x = 0$ and $x = \\pi$. $3x = \\pi - x + 2n\\pi$ gives $x = \\frac{\\pi}{4}$ and $x = \\frac{3\\pi}{4}", [Q(0), Q(1), Q(1, 4), Q(3, 4)], "sin(3*x)-sin(x)", [(2, "one-of-two", "Equal sines can come from equal angles or from angles that add up to $\\pi$."), (3, "arith", "One solution is missing. Draw both graphs and count the common points."), (6, "arith", "Not every wave of $\\sin 3x$ meets $\\sin x$ twice in this interval.")]),
                          ("\\sin 5x = \\sin x", "\\pi", 5, "5x = x + 2n\\pi$ gives $x = 0, \\frac{\\pi}{2}, \\pi$. $5x = \\pi - x + 2n\\pi$ gives $x = \\frac{\\pi}{6}, \\frac{\\pi}{2}, \\frac{5\\pi}{6}", [Q(0), Q(1, 2), Q(1), Q(1, 6), Q(5, 6)], "sin(5*x)-sin(x)", [(3, "one-of-two", "Equal sines can come from equal angles or from angles that add up to $\\pi$."), (6, "arith", "One solution was counted twice. The graphs touch at $x = \\frac{\\pi}{2}$."), (4, "arith", "One solution is missing. Draw both graphs and count the common points.")]),
                          ("\\cos 3x = \\cos x", "2\\pi", 5, "3x = x + 2n\\pi$ gives $x = 0, \\pi, 2\\pi$. $3x = -x + 2n\\pi$ gives $x = 0, \\frac{\\pi}{2}, \\pi, \\frac{3\\pi}{2}, 2\\pi", [Q(0), Q(1, 2), Q(1), Q(3, 2), Q(2)], "cos(3*x)-cos(x)", [(3, "one-of-two", "Equal cosines can come from equal angles or from opposite angles."), (8, "arith", "Some solutions were counted twice."), (4, "arith", "The end points $0$ and $2\\pi$ both belong to the interval.")])])
def _(t, hi, v, w, sols, py, bad):
    return N(f"How many different solutions does ${t}$ have for $0 \\le x \\le {hi}$?", v, bad,
             f"${w}$. Without repeats there are ${v}$ solutions. A graph shows the same number.",
             "When do two different angles have the same sine or cosine? Write both cases.", [f"Eq(simplify(({py}).subs(x, {S(q)}*pi)), 0)" for q in sols] + [f"Eq({len(set(sols))}, {v})"])


PARTS = [A, B, C, D, EE, FF, GG, HH, II, J, K, LL, MM, Z]
