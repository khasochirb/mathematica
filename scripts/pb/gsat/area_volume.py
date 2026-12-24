# -*- coding: utf-8 -*-
"""SAT Math · Area and volume.

Skill: pick the right length for each formula, split or subtract shapes, work
back from an area or a volume, and use what scaling does to both.
What goes wrong: a slanted edge used as a height, a diameter used as a radius,
area scaled by k and not k squared, square units converted like lengths, a
border counted on one side only, a half or a third left out.
Can do it: turn a described or drawn solid into an equation, solve it for the
missing length, and say how a change in one length changes the volume.
"""
from math import cos, pi as PI, radians, sin, sqrt

from bank_kit import WHY, E, Part, Q, S, big, dec, plane, rat, table

ENGLISH = True
UNIT, PREFIX = "area-and-volume", "sat-av"
TITLE = "Area and Volume Formulas"
BLURB = "Choosing the right length for each formula, shapes put together or cut away, working back from an area or a volume, and what scaling does to both."
MASTERY = {
    "skill": "Find areas, surface areas and volumes, and work back from them to a missing length.",
    "mistakes": [
        "Using a slanted edge as the height.",
        "Using the diameter where the formula needs the radius.",
        "Multiplying an area or a volume by $k$ when every length is multiplied by $k$.",
        "Converting square or cubic units as if they were lengths.",
        "Counting a border, or a cut corner, on one side only.",
    ],
    "canDo": "Turn a drawn or described solid into an equation, solve for the missing length, and predict how a change in one length changes the volume.",
}
WHY.update({
    "slant-as-height": "That uses the slanted edge. The height is measured at a right angle to the base.",
    "diameter-as-radius": "That puts the diameter in the place of the radius. Halve the diameter first.",
    "half-forgotten": "The factor $\\frac{1}{2}$ is missing.",
    "third-forgotten": "The factor $\\frac{1}{3}$ is missing.",
    "linear-scaling": "That multiplies by the factor once. An area needs it twice and a volume three times.",
    "arith": "There is a slip in the arithmetic. Check each step.",
    "stopped-early": "That is a step on the way, not what the question asks for.",
    "not-subtracted": "A part that should be taken away is still included.",
    "upside-down": "The ratio is upside down.",
    "unit-power": "The units were converted as lengths. Square units need the factor squared.",
})


# ------------------------------------------------------------- numbers
def num(v):
    v = Q(v) if not isinstance(v, str) else Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    if v.q == 1:
        return big(v.p)
    return dec(v) if q == 1 and v.q <= 1000 else rat(v)


def n(v):
    return f"${num(v)}$"


def pi(v):
    v = Q(v)
    return "\\pi" if v == 1 else num(v) + "\\pi"


def np(v):
    return f"${pi(v)}$"


def an(v):
    """The article before a number that is read aloud: an 8, an 18, a 12."""
    return "an" if str(v)[0] == "8" or v in (11, 18) else "a"


# ------------------------------------------------------------- figures
def geo(pts, objs, show=(), height=185, size=9.0):
    """pts {id: (x, y)} in the problem's own units, shrunk evenly to fit. Only `show` gets letters."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    r4 = lambda v: round(float(v) * k, 4)
    out = [{"id": i, "x": r4(x), "y": r4(y)} for i, (x, y) in pts.items()]
    for o in objs:
        if "r" in o:
            o["r"] = r4(o["r"])
    return {"mode": "geo", "geo": {"points": out, "hidePoints": [i for i in pts if i not in show], "height": height, "objects": objs}}


def seg(a, b, label=None, **kw):
    return {"kind": "segment", "from": a, "to": b, **({"label": str(label)} if label is not None else {}), **kw}


def right(at, a, b):
    return {"kind": "angle", "at": at, "from": a, "to": b, "right": True, "radius": 0.4}


def poly(ids, **kw):
    return {"kind": "polygon", "points": list(ids), **kw}


def trace(ids, **kw):
    """An open line through many points, as one object: there and back again."""
    ids = list(ids)
    return poly(ids + ids[-2:0:-1], **kw)


def bend(pts, name, cx, cy, rx, ry, a0=0, a1=360, m=36):
    """Points of an ellipse arc added to pts; returns their ids."""
    m = max(4, round(m * abs(a1 - a0) / 360))
    ids = []
    for i in range(m + (0 if abs(a1 - a0) == 360 else 1)):
        t = radians(a0 + (a1 - a0) * i / m)
        pts[f"{name}{i}"] = (cx + rx * cos(t), cy + ry * sin(t))
        ids.append(f"{name}{i}")
    return ids


FLAT = 0.24  # how flat a circle looks from the side


def upright(pts, r, h, y0=0, name="c", x0=0, top=True):
    """The outline of a standing cylinder, its hidden edge dashed."""
    pts.update({name + "a": (x0 - r, y0), name + "b": (x0 + r, y0), name + "c": (x0 + r, y0 + h), name + "d": (x0 - r, y0 + h)})
    low = bend(pts, name + "l", x0, y0, r, r * FLAT)
    front = bend(pts, name + "f", x0, y0, r, r * FLAT, 180, 360)
    o = [poly(low, dashed=True), trace(front), seg(name + "a", name + "d"), seg(name + "b", name + "c")]
    return o + ([poly(bend(pts, name + "t", x0, y0 + h, r, r * FLAT))] if top else [])


def box3(w, h, d, name="v", x0=0.0, y0=0.0):
    """Corners of a box seen from the front, right and above; depth at half length."""
    s = d * 0.5 * sqrt(0.5)
    P = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "e": (s, s), "f": (w + s, s), "g": (w + s, h + s), "h": (s, h + s)}
    return {name + k: (x0 + x, y0 + y) for k, (x, y) in P.items()}, s


# ---------------------------------------------------------------- A
A = Part("A", 1, "Area of one shape",
         "Find the area, or work back from it. Heights meet their base at a right angle.",
         "Use the area formulas forwards and backwards, with the right height and the right units.",
         "Write the formula first, then mark which given length plays each role.")


@A.kind("figure", 1, [(12, 5, 4, 3), (9, 10, 8, 6), (20, 13, 12, 5)])
def _(b, s, h, d):
    assert h * h + d * d == s * s and d < b
    fig = geo({"A": (0, 0), "B": (b, 0), "C": (b + d, h), "D": (d, h), "F": (b + d, 0)},
              [poly("ABCD"), seg("A", "B", b, bare=True), seg("A", "D", s, bare=True), seg("C", "F", h, dashed=True), seg("B", "F", dashed=True), right("F", "B", "C")])
    return E("The figure shows a parallelogram and its height. All lengths are in centimeters. What is the area of the parallelogram, in square centimeters?",
             n(b * h), [(n(b * s), "slant-as-height"), (n(Q(b * h, 2)), "half-forgotten", "That is half of the parallelogram. The factor $\\frac{1}{2}$ belongs to a triangle."), (n(2 * (b + s)), "stopped-early", "That is the perimeter, not the area."), (n((b + d) * h), "arith", "The base is the bottom side only, without the dashed part.")],
             f"The base is ${b}$ and the height, at a right angle to it, is ${h}$. The area is ${b} \\cdot {h} = {b*h}$. The slanted side ${s}$ is not needed.",
             "Which two lengths in the figure meet at a right angle?", [f"Eq({b}*sqrt({s}**2 - {d}**2), {b*h})"], fig=fig)


@A.kind("reverse", 1, [(14, "pond", "meters"), (18, "table top", "inches"), (22, "stage", "feet")])
def _(c, thing, u):
    r = c // 2
    return E(f"The circumference of a circular {thing} is ${c}\\pi$ {u}. What is its area, in square {u}, in terms of $\\pi$?",
             np(r * r), [(np(c * c), "diameter-as-radius", f"${c}$ is the diameter. The radius is half of it."), (np(c), "stopped-early", "That is the circumference again. The area uses $\\pi r^2$."), (np(2 * r), "arith", "Square the radius. Do not double it."), (np(Q(c * c, 2)), "arith", "Halve the diameter before you square it, not after.")],
             f"$2\\pi r = {c}\\pi$, so $r = {r}$. The area is $\\pi r^2 = \\pi \\cdot {r}^2 = {r*r}\\pi$.",
             "Use the circumference to find the radius first.", [f"Eq(pi*({c}*pi/(2*pi))**2, {r*r}*pi)"])


@A.kind("reverse", 2, [(7, 13, 6, 2), (8, 15, 10, 0), (9, 14, 4, 3)])
def _(a, b, h, d):
    ar = Q((a + b) * h, 2)
    pts = {"A": (0, 0), "B": (b, 0), "C": (d + a, h), "D": (d, h), "F": (d, 0)}
    objs = [poly("ABCD"), seg("C", "D", a, bare=True), seg("A", "B", "x", bare=True)]
    objs += [seg("A", "D", h, bare=True), right("A", "B", "D")] if d == 0 else [seg("D", "F", h, dashed=True), right("F", "B", "D")]
    return E(f"The trapezoid in the figure has an area of ${num(ar)}$ square inches. The lengths shown are in inches. What is the value of $x$?",
             n(b), [(n(ar / h - a), "half-forgotten", "The factor $\\frac{1}{2}$ in the trapezoid formula is missing."), (n(ar / h), "stopped-early", "That is the average of the two parallel sides."), (n(2 * ar / h), "stopped-early", "That is the sum of the two parallel sides. Take away the side you know."), (n(ar / a), "arith", "That treats the shape as a rectangle.")],
             f"$\\frac{{1}}{{2}}({a} + x) \\cdot {h} = {num(ar)}$, so ${a} + x = {num(2*ar/h)}$ and $x = {b}$.",
             "Write the area formula with $x$ in it, then undo each step.", [f"Eq(solve(Rational(1,2)*({a}+x)*{h} - {S(ar)}, x)[0], {b})"], fig=geo(pts, objs))


@A.kind("multi-step", 2, [(9, 12, 15, 10), (12, 16, 20, 15), (10, 24, 26, 13)])
def _(p, h, b, c):
    assert p * p + h * h == b * b and p <= c
    x = Q(c * h, b)
    t = Q(c * p, b) / b  # foot of the height from B, as a part of AC
    assert t < 1
    pts = {"A": (0, 0), "B": (c, 0), "C": (p, h), "F": (p, 0), "G": (float(t) * p, float(t) * h)}
    return E(f"In triangle $ABC$, $AB = {c}$ and $AC = {b}$. The height from $C$ to side $AB$ is ${h}$. What is the length of the height from $B$ to side $AC$?",
             n(x), [(n(Q(b * h, c)), "upside-down", f"The height ${h}$ belongs to the side $AB = {c}$, so the area is $\\frac{{1}}{{2}} \\cdot {c} \\cdot {h}$."), (n(x / 2), "half-forgotten", "The factor $\\frac{1}{2}$ was used on one side of the equation only."), (n(h), "arith", "The two heights go with different sides, so they have different lengths."), (n(Q(c * b, h)), "arith", "The base and its own height are multiplied. Two sides are not.")],
             f"The area is $\\frac{{1}}{{2}} \\cdot {c} \\cdot {h} = {num(Q(c*h,2))}$. Let $x$ be the height from $B$. With base $AC$ the area is $\\frac{{1}}{{2}} \\cdot {b} \\cdot x$. So ${b}x = {c*h}$ and $x = {num(x)}$.",
             "The area is the same whichever side you use as the base.", [f"Eq(solve(Rational(1,2)*{b}*x - Rational(1,2)*{c}*{h}, x)[0], {S(x)})"],
             fig=geo(pts, [poly("ABC"), seg("C", "F", dashed=True), seg("B", "G", dashed=True), right("F", "B" if p < c else "A", "C"), right("G", "C", "B")], show="ABC"))


@A.kind("modelling", 2, [(10, 8, 8), (9, 12, 9), (15, 10, 6)])
def _(L, W, t):
    assert L * 12 % t == 0 and W * 12 % t == 0
    k = L * W * 144 // (t * t)
    return E(f"A floor measures ${L}$ feet by ${W}$ feet. It will be covered with square tiles whose sides are ${t}$ inches long, with no gaps. How many tiles are needed? ($1$ foot $= 12$ inches)",
             n(k), [(n(Q(L * W * 12, t * t)), "unit-power", "One square foot is $12 \\cdot 12 = 144$ square inches, not $12$."), (n(Q(L * W * 144, t)), "arith", f"The area of one tile is ${t}^2$ square inches, not ${t}$."), (n(L * W), "stopped-early", "That is the floor area in square feet."), (n(Q(L * W * 144, 4 * t)), "arith", "That divides by the perimeter of a tile, not by its area.")],
             f"Each side of the floor in tiles: $\\frac{{{L*12}}}{{{t}}} = {L*12//t}$ and $\\frac{{{W*12}}}{{{t}}} = {W*12//t}$. The number of tiles is ${L*12//t} \\cdot {W*12//t} = {k}$.",
             "How many tiles fit along each side of the floor?", [f"Eq(({L}*12)*({W}*12)/({t}**2), {k})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Shapes put together or cut away",
         "Split the figure into shapes you know, then add or subtract.",
         "Find areas of combined and shaded figures.",
         "Name each piece, find its own lengths, then add the pieces or take one from another.")


@B.kind("figure", 1, [(10, 6), (9, 8), (14, 10)])
def _(w, h):
    r = h / 2
    pts = {"P": (0, 0), "Q": (w, 0), "R": (w, h), "T": (0, h)}
    inn = bend(pts, "i", 0, r, r, r, 90, -90)
    out = bend(pts, "o", w, r, r, r, -90, 90)
    fig = geo(pts, [poly(inn + out, fill=True), seg("P", "T", h, dashed=True), seg("Q", "R", dashed=True), seg("P", "Q", w, bare=True)])
    return E(f"A semicircle is cut out of the left side of {an(w)} ${w}$ by ${h}$ rectangle. A semicircle of the same size is added to its right side, as shown. What is the area of the shaded figure?",
             n(w * h), [(f"${w*h} + {pi(Q(h*h,4))}$", "not-subtracted", "One semicircle is added, but the other one is removed."), (f"${w*h} + {pi(Q(h*h,8))}$", "not-subtracted", "The semicircle that was cut out has not been taken away."), (f"${w*h} - {pi(Q(h*h,8))}$", "arith", "The semicircle on the right has not been added."), (n(2 * (w + h)), "stopped-early", "That is the perimeter of the rectangle.")],
             f"The piece cut from the left fits exactly on the right, so the area does not change: ${w} \\cdot {h} = {w*h}$.",
             "Compare the piece that was removed with the piece that was added.", [f"Eq({w}*{h} - pi*Rational({h},2)**2/2 + pi*Rational({h},2)**2/2, {w*h})"], fig=fig)


@B.kind("figure", 2, [(6,), (5,), (9,)])
def _(r):
    pts = {"O": (0, 0), "a": (-r, -r), "b": (r, -r), "c": (r, r), "d": (-r, r)}
    fig = geo(pts, [poly("abcd", fill=True), {"kind": "circle", "at": "O", "r": r, "fill": "paper"}], height=150)
    return E(f"A circle touches all four sides of a square. The area of the circle is ${r*r}\\pi$. What is the area of the shaded region, in terms of $\\pi$?",
             f"${4*r*r} - {r*r}\\pi$", [(f"${4*r*r} + {r*r}\\pi$", "not-subtracted", "The circle is not shaded, so its area is taken away."), (f"${8*r} - {r*r}\\pi$", "stopped-early", f"${8*r}$ is the perimeter of the square, not its area."), (f"${4*r*r} - {2*r}\\pi$", "arith", "That subtracts the circumference, not the area.")],
             f"$\\pi r^2 = {r*r}\\pi$ gives $r = {r}$. The side of the square is $2 \\cdot {r} = {2*r}$ and its area is ${4*r*r}$. The shaded area is ${4*r*r} - {r*r}\\pi$.",
             "How is the side of the square related to the radius?", [f"Eq((2*sqrt({r*r}*pi/pi))**2 - {r*r}*pi, {4*r*r} - {r*r}*pi)"], fig=fig)


@B.kind("figure", 2, [(6, 6, 10), (8, 3, 7), (10, 4, 5)])
def _(h, p, q):
    a1, a2 = Q(p * h, 2), Q(q * h, 2)
    pts = {"A": (0, 0), "B": (p + q, 0), "C": (p + q, h), "D": (0, h), "P": (p, h)}
    return E(f"In the figure, $ABCD$ is a rectangle and $P$ is a point on side $CD$. The area of triangle $APD$ is ${num(a1)}$ and the area of triangle $BCP$ is ${num(a2)}$. What is the area of the rectangle?",
             n(2 * (a1 + a2)), [(n(a1 + a2), "stopped-early", "That is only the unshaded part."), (n(4 * (a1 + a2)), "arith", "The shaded triangle is half of the rectangle, not three quarters."), (n(Q(3, 2) * (a1 + a2)), "arith", "The shaded triangle is as large as the other two together, not half as large.")],
             f"Triangle $ABP$ has the same base and height as the rectangle, so it is half of it. The other two triangles make the other half: ${num(a1)} + {num(a2)} = {num(a1+a2)}$. The rectangle is $2 \\cdot {num(a1+a2)} = {num(2*(a1+a2))}$.",
             "What part of the rectangle is the shaded triangle?", [f"Eq(2*({S(a1)} + {S(a2)}), (2*{S(a1)}/{h} + 2*{S(a2)}/{h})*{h})"],
             fig=geo(pts, [poly("ABCD"), poly("ABP", fill=True)], show="ABCDP"))


@B.kind("reverse", 2, [(7, 3), (8, 4), (9, 4)])
def _(a, b):
    o, i = (a + b) ** 2, (a - b) ** 2
    s = a + b
    pts = {"A": (0, 0), "B": (s, 0), "C": (s, s), "D": (0, s), "e": (a, 0), "f": (a, b), "g": (s, a), "h": (a, a), "i": (b, s), "j": (b, a), "k": (0, b), "l": (b, b)}
    fig = geo(pts, [poly("ABCD"), seg("e", "h"), seg("g", "j"), seg("i", "l"), seg("k", "f"), poly(["l", "f", "h", "j"], fill=True)], height=165)
    return E(f"Four identical rectangles are placed around a small shaded square to make a large square, as shown. The area of the large square is ${o}$ and the area of the small square is ${i}$. What is the length of the longer side of each rectangle?",
             n(a), [(n(b), "stopped-early", "That is the shorter side."), (n(s), "stopped-early", "That is the side of the large square. It is made of a longer side and a shorter side."), (n(a * b), "stopped-early", "That is the area of one rectangle, not a side."), (n(Q(s, 2)), "arith", "The two sides of the rectangle are not equal: they differ by the side of the small square.")],
             f"Call the sides $a$ and $b$. The large square gives $a + b = \\sqrt{{{o}}} = {s}$ and the small one gives $a - b = \\sqrt{{{i}}} = {a-b}$. Adding, $2a = {2*a}$, so $a = {a}$.",
             "Write the side of each square with the two sides of a rectangle.", [f"Eq((sqrt({o}) + sqrt({i}))/2, {a})"], fig=fig)


@B.kind("figure", 2, [([(3, 1), (6, 2), (5, 6), (1, 5)], 2), ([(0, 2), (4, 0), (7, 4), (2, 5)], 3), ([(1, 0), (6, 1), (4, 5), (0, 4)], 5)])
def _(v, k):
    sh = abs(sum(Q(a[0] * b[1] - b[0] * a[1]) for a, b in zip(v, v[1:] + v[:1]))) / 2
    X, Y = [p[0] for p in v], [p[1] for p in v]
    bx = (max(X) - min(X)) * (max(Y) - min(Y))
    return E(f"The figure is a plan of a garden on squared paper. The side of each small square stands for ${k}$ meters. What is the area of the garden, in square meters?",
             n(sh * k * k), [(n(sh), "stopped-early", "That is the number of small squares. Each one has its own area in square meters."), (n(sh * k), "linear-scaling", f"One small square stands for ${k} \\cdot {k} = {k*k}$ square meters."), (n(bx * k * k), "not-subtracted", "That is the rectangle around the garden. Take the four corner pieces away.")],
             f"Draw a rectangle around the garden: ${bx}$ small squares. The four triangles in its corners take up ${num(bx-sh)}$, which leaves ${num(sh)}$. One square is ${k} \\cdot {k} = {k*k}$ square meters, so the area is ${num(sh)} \\cdot {k*k} = {num(sh*k*k)}$.",
             "Draw a rectangle around the shape and take away the corner triangles.",
             [f"Eq(Abs({'+'.join(f'({a[0]})*({b[1]})-({b[0]})*({a[1]})' for a, b in zip(v, v[1:] + v[:1]))})*{k}**2/2, {S(sh*k*k)})"],
             fig=plane(x=(0, 7), y=(0, 6), paths=[v + v[:1]], bare=True))


@B.kind("reverse", 3, [(8, 10, 2, "photo", "frame", "inches"), (12, 16, 3, "pool", "walkway", "feet"), (9, 14, Q(3, 2), "lawn", "path", "meters")])
def _(w, h, x, thing, edge, u):
    T = (w + 2 * x) * (h + 2 * x)
    fx = float(x)
    pts = {"a": (0, 0), "b": (h, 0), "c": (h, w), "d": (0, w), "e": (-fx, -fx), "f": (h + fx, -fx), "g": (h + fx, w + fx), "i": (-fx, w + fx), "j": (0, 0.3 * w), "k": (h, 0.3 * w), "l": (0.24 * h, 0), "m": (0.24 * h, w)}
    alt = [q for q in (2 * x, x / 2, (Q(T) - w * h) / (2 * (w + h)))]
    return E(f"A rectangular {thing} measures ${w}$ {u} by ${h}$ {u}. A {edge} of the same width goes all the way around it. The {thing} and the {edge} together cover ${num(T)}$ square {u}. How wide is the {edge}, in {u}?",
             n(x), [(n(alt[0]), "arith", f"The {edge} is on both sides, so each side of the {thing} grows by $2x$, not by $x$."), (n(alt[2]), "arith", f"That treats the {edge} as four strips along the {thing} and leaves out the four corners."), (n(alt[1]), "arith", "The width was halved once too often."), (n(w + 2 * x), "stopped-early", "That is the shorter side of the outer rectangle.")],
             f"With width $x$ the outer sides are ${w} + 2x$ and ${h} + 2x$. $({w} + 2x)({h} + 2x) = {num(T)}$. The positive solution is $x = {num(x)}$, because ${num(w+2*x)} \\cdot {num(h+2*x)} = {num(T)}$. You can also graph $y = ({w} + 2x)({h} + 2x)$ and $y = {num(T)}$ and read where they meet.",
             f"By how much does the {edge} make each side longer?", [f"Eq(Max(*solve(({w}+2*x)*({h}+2*x) - {S(T)}, x)), {S(x)})"],
             fig=geo(pts, [poly("efgi", fill=True), poly("abcd", fill="paper"), seg("j", "k", h, bare=True), seg("l", "m", w, bare=True)]))


# ---------------------------------------------------------------- C
C = Part("C", 1, "Volume and surface area",
         "Find a volume or a surface area from the lengths of the solid.",
         "Match a solid with its formula and with the right lengths.",
         "Area of the base times the height for prisms and cylinders; one third of that for pyramids and cones.")


@C.kind("figure", 1, [(6, 10), (8, 5), (10, 3)])
def _(d, h):
    r = d // 2
    pts = {}
    o = upright(pts, r, h)
    pts.update({"u": (-r, h + r * FLAT), "v": (r, h + r * FLAT)})
    o += [seg("cd", "cc"), seg("u", "v", f"{d} cm", bare=True), seg("cb", "cc", f"{h} cm", bare=True)]
    return E("The figure shows a right circular cylinder. What is its volume, in cubic centimeters, in terms of $\\pi$?",
             np(r * r * h), [(np(d * d * h), "diameter-as-radius"), (np(r * h), "arith", "Square the radius: the base is a circle with area $\\pi r^2$."), (np(d * h), "stopped-early", "That is the area of the curved side, not the volume."), (np(2 * r * r * h), "arith", "The volume is $\\pi r^2 h$, with no factor $2$.")],
             f"The segment ${d}$ cm across the top is a diameter, so $r = {r}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {r*r*h}\\pi$.",
             "Is the length across the top a radius or a diameter?", [f"Eq(pi*Rational({d},2)**2*{h}, {r*r*h}*pi)"], fig=geo(pts, o, height=170))


@C.kind("figure", 2, [(6, 4, 5), (10, 12, 13), (16, 15, 17)])
def _(a, h, l):
    assert (a / 2) ** 2 + h * h == l * l
    s = a * 0.5 * sqrt(0.5)
    ax, ay = a / 2 + s / 2, s / 2
    pts = {"A": (0, 0), "B": (a, 0), "C": (a + s, s), "D": (s, s), "T": (ax, ay + h), "O": (ax, ay), "M": (a / 2, 0)}
    fig = geo(pts, [seg("A", "B", a), seg("B", "C"), seg("C", "D", dashed=True), seg("D", "A", dashed=True), seg("A", "T"), seg("B", "T"), seg("C", "T"), seg("D", "T", dashed=True),
                    seg("T", "O", dashed=True, color="blue"), seg("O", "M", dashed=True, color="blue"), seg("T", "M", color="accent"), right("O", "M", "T")], height=210)
    V = Q(a * a * h, 3)
    return E(f"A right pyramid has a square base with sides ${a}$ feet long. The pyramid is ${h}$ feet tall, and the height of each triangular face is ${l}$ feet. Both heights are drawn in the figure. What is the volume of the pyramid, in cubic feet?",
             n(V), [(n(Q(a * a * l, 3)), "slant-as-height", f"${l}$ is the height of a face. The height of the pyramid goes straight down to the base."), (n(a * a * h), "third-forgotten"), (n(a * a + 2 * a * l), "stopped-early", "That is the surface area, not the volume."), (n(Q(a * a * h, 2)), "arith", "A pyramid takes one third of the prism, not one half.")],
             f"The base has area ${a}^2 = {a*a}$ and the height is ${h}$. $V = \\frac{{1}}{{3}} \\cdot {a*a} \\cdot {h} = {num(V)}$.",
             "Which length goes from the top straight down to the base?", [f"Eq(Rational(1,3)*{a}**2*sqrt({l}**2 - Rational({a},2)**2), {S(V)})"], fig=fig)


@C.kind("figure", 1, [(4, 3, 2), (5, 3, 1), (6, 2, 3)])
def _(l, w, h):
    # centre strip: h, w, h, w tall; side flaps beside the lower w
    y = [0, h, h + w, 2 * h + w, 2 * h + 2 * w]
    a, b = h, h + l
    out = [(a, 0), (b, 0), (b, y[1]), (b + h, y[1]), (b + h, y[2]), (b, y[2]), (b, y[4]), (a, y[4]), (a, y[2]), (0, y[2]), (0, y[1]), (a, y[1]), (a, 0)]
    folds = [[(a, y[1]), (b, y[1])], [(a, y[2]), (b, y[2])], [(a, y[3]), (b, y[3])], [(a, y[1]), (a, y[2])], [(b, y[1]), (b, y[2])]]
    S_ = 2 * (l * w + l * h + w * h)
    return E("The figure shows a net on a grid of squares with side $1$ cm. The net is folded along the inside lines to make a closed box. What is the volume of the box, in cubic centimeters?",
             n(l * w * h), [(n(S_), "stopped-early", "That is the area of the net, which is the surface area of the box."), (n(l * w), "stopped-early", "That is the area of one face. Multiply it by the third length."), (n(l * (2 * w + 2 * h)), "arith", "That is the area of the middle strip only."), (n(l + w + h), "arith", "The three edge lengths are multiplied, not added.")],
             f"Read the three edge lengths from the net: ${l}$, ${w}$ and ${h}$. The volume is ${l} \\cdot {w} \\cdot {h} = {l*w*h}$.",
             "Find three edges of the box that meet at one corner.", [f"Eq({l}*{w}*{h}, {l*w*h})", f"Eq(2*({l*w}+{l*h}+{w*h}), {S_})"],
             fig=plane(x=(-1, b + h + 1), y=(-1, y[4] + 1), paths=[out] + folds, bare=True))


@C.kind("reverse", 2, [(150, 5), (54, 3), (96, 4)])
def _(s, a):
    return E(f"The total surface area of a cube is ${s}$ square inches. What is the volume of the cube, in cubic inches?",
             n(a ** 3), [(n(a * a), "stopped-early", "That is the area of one face."), (n(a), "stopped-early", "That is the length of an edge."), (n(s * a), "arith", "That multiplies the whole surface area by the edge. Use the area of one face."), (n(12 * a), "stopped-early", "That is the total length of the edges.")],
             f"A cube has six equal faces, so one face has area $\\frac{{{s}}}{{6}} = {a*a}$ and the edge is ${a}$. The volume is ${a}^3 = {a**3}$.",
             "How many equal faces share the surface area?", [f"Eq(sqrt(Rational({s},6))**3, {a**3})"])


@C.kind("multi-step", 2, [(3, 13), (6, 11), (3, 10)])
def _(r, H):
    h = H - r
    cyl, half = r * r * h, Q(2 * r ** 3, 3)
    pts = {"T": (0, H), "O": (0, 0), "R": (r, 0), "u": (-r * 1.45, 0), "v": (-r * 1.45, H), "x": (0, -r * FLAT), "y": (r, -r * FLAT)}
    o = upright(pts, r, h, top=False)
    o += [poly(bend(pts, "m", 0, h, r, r * FLAT), dashed=True), trace(bend(pts, "k", 0, h, r, r, 0, 180)), seg("u", "v", f"{H} m", dashed=True), seg("O", "R", dashed=True), seg("x", "y", f"{r} m", bare=True)]
    return E(f"A grain store is a cylinder with half of a sphere on top. The radius of both is ${r}$ meters, and the total height of the store is ${H}$ meters. What is its volume, in cubic meters, in terms of $\\pi$?",
             np(cyl + half), [(np(r * r * H + half), "arith", f"${H}$ is the total height. The cylinder is only ${H} - {r} = {h}$ meters tall."), (np(cyl + 2 * half), "half-forgotten", "Only half of a sphere sits on top."), (np(cyl), "stopped-early", "That is the cylinder alone."), (np(r * r * H), "arith", "The top is rounded, so the store is smaller than a cylinder of the full height.")],
             f"The half sphere is ${r}$ meters tall, so the cylinder is ${H} - {r} = {h}$ meters tall. The volume is $\\pi \\cdot {r}^2 \\cdot {h} + \\frac{{1}}{{2}} \\cdot \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {cyl}\\pi + {num(half)}\\pi = {num(cyl+half)}\\pi$.",
             "How much of the total height belongs to the half sphere?", [f"Eq(pi*{r}**2*({H}-{r}) + Rational(1,2)*Rational(4,3)*pi*{r}**3, {S(cyl+half)}*pi)"], fig=geo(pts, o, height=210))


# ---------------------------------------------------------------- D
D = Part("D", 2, "Working back from a volume",
         "The volume stays the same, or is given. Find the missing quantity.",
         "Set up an equation from a volume and solve it.",
         "Write two expressions for the same volume and set them equal.")


@D.kind("modelling", 1, [(30, 20, 12, 15, 90), (25, 18, 10, 14, 60), (40, 15, 8, 11, 50)])
def _(l, w, a, b, v):
    k = Q(l * w * (b - a), v)
    assert k.q == 1
    return E(f"A tank has a rectangular base that measures ${l}$ cm by ${w}$ cm. The water in it is ${a}$ cm deep. Identical glass balls, each with a volume of ${v}$ cubic centimeters, are dropped in until the water is ${b}$ cm deep. All of the balls are under water. How many balls are in the tank?",
             n(k), [(n(Q(l * w * b, v)), "not-subtracted", "Only the rise of the water comes from the balls, not the whole depth."), (n(Q(l * w * a, v)), "arith", "That uses the first depth. Use the change in depth."), (n(l * w * (b - a)), "stopped-early", "That is the total volume of the balls."), (n(Q(l * w, v)), "arith", f"The water rises by ${b-a}$ cm, not by $1$ cm.")],
             f"The balls push up a layer of water with volume ${l} \\cdot {w} \\cdot ({b} - {a}) = {big(l*w*(b-a))}$. The number of balls is $\\frac{{{big(l*w*(b-a))}}}{{{v}}} = {num(k)}$.",
             "What volume does the rise in the water level show?", [f"Eq({l}*{w}*({b}-{a})/{v}, {S(k)})"])


@D.kind("compare", 3, [(20, 30), (12, 30), (16, 20)])
def _(a, b):
    k = Q(b, a)
    return E(f"A rectangular sheet of metal is ${a}$ cm by ${b}$ cm. Sheet $1$ is rolled, without overlap, into an open tube ${a}$ cm tall. An identical sheet $2$ is rolled into an open tube ${b}$ cm tall. The volume inside tube $1$ is $k$ times the volume inside tube $2$. What is the value of $k$?",
             n(k), [(n(1), "arith", "The curved sides have equal areas, but the volumes are different, because the radius is squared."), (n(1 / k), "upside-down", "The shorter tube is wider, and it holds more."), (n(k * k), "arith", "The ratio of the base areas is only one part. The heights are different too."), (n(k ** 3), "arith", "The heights work against the base areas, so divide by the ratio of heights.")],
             f"Tube $1$ has circumference ${b}$, so its radius is $\\frac{{{b}}}{{2\\pi}}$ and its volume is $\\pi \\cdot \\frac{{{b}^2}}{{4\\pi^2}} \\cdot {a}$. For tube $2$ it is $\\pi \\cdot \\frac{{{a}^2}}{{4\\pi^2}} \\cdot {b}$. The ratio is $\\frac{{{b}^2 \\cdot {a}}}{{{a}^2 \\cdot {b}}} = \\frac{{{b}}}{{{a}}} = {num(k)}$.",
             "In each tube, one side of the sheet becomes the height and the other becomes the circumference.", [f"Eq((pi*(Rational({b})/(2*pi))**2*{a})/(pi*(Rational({a})/(2*pi))**2*{b}), {S(k)})"])


@D.kind("multi-step", 2, [(4, 18, 2), (6, 16, 3), (8, 12, 4)])
def _(R, h, r):
    k = Q(R * R * h) / (Q(4, 3) * r ** 3)
    assert k.q == 1
    return E(f"A solid metal cylinder with radius ${R}$ cm and height ${h}$ cm is melted down. All of the metal is used to make solid balls with radius ${r}$ cm. How many balls are made?",
             n(k), [(n(2 * k), "half-forgotten", "That counts half balls."), (n(Q(R * R * h, r ** 3)), "arith", "The volume of a ball is $\\frac{4}{3}\\pi r^3$. The factor $\\frac{4}{3}$ is missing."), (n(Q(R * R * h) / (Q(4, 3) * r * r)), "arith", "The radius of a ball is cubed, not squared."), (n(k / 8), "diameter-as-radius", f"${r}$ cm is already the radius of a ball. Do not double it.")],
             f"The cylinder has volume $\\pi \\cdot {R}^2 \\cdot {h} = {R*R*h}\\pi$. One ball has volume $\\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {num(Q(4,3)*r**3)}\\pi$. Dividing gives ${num(k)}$ balls.",
             "The volume of metal does not change. Compare the cylinder with one ball.", [f"Eq((pi*{R}**2*{h})/(Rational(4,3)*pi*{r}**3), {S(k)})"])


@D.kind("figure", 2, [(10, 2, 30), (8, 1, 25), (14, 2, 50)])
def _(Do, t, L):
    R, r = Do // 2, Do // 2 - t
    V = (R * R - r * r) * L
    pts = {"O": (0, 0), "l": (-R, 0), "r": (R, 0), "p": (-R, -R * 1.25), "q": (R, -R * 1.25), "m": (r, 0)}
    fig = geo(pts, [{"kind": "circle", "at": "O", "r": R, "fill": True}, {"kind": "circle", "at": "O", "r": r, "fill": "paper"}, seg("p", "q", f"{Do} in", dashed=True), seg("m", "r", color="accent")], height=170)
    return E(f"The figure shows the end of a straight clay pipe that is ${L}$ inches long. The outer diameter is ${Do}$ inches, and the wall is ${t}$ {'inch' if t == 1 else 'inches'} thick. What is the volume of the clay in the pipe, in cubic inches, in terms of $\\pi$?",
             np(V), [(np(4 * V), "diameter-as-radius", "That uses the two diameters in place of the two radii."), (np(t * t * L), "arith", "Square each radius first, then subtract. $R^2 - r^2$ is not $(R - r)^2$."), (np((R * R - (R - Q(t, 2)) ** 2) * L), "arith", "The wall is on both sides of the hole, so the inner diameter is smaller by twice the thickness."), (np(R * R * L), "not-subtracted", "The hole has not been taken away.")],
             f"The outer radius is ${R}$ and the inner radius is ${R} - {t} = {r}$. The ring has area $\\pi({R}^2 - {r}^2) = {R*R-r*r}\\pi$, and the volume is ${R*R-r*r}\\pi \\cdot {L} = {V}\\pi$.",
             "Find the inner radius, then the area of the ring.", [f"Eq((pi*(Rational({Do},2))**2 - pi*(Rational({Do},2)-{t})**2)*{L}, {V}*pi)"], fig=fig)


@D.kind("modelling", 2, [(50, 40, 6, 10, 40), (80, 50, 8, 15, 45), (60, 30, 9, 5, 35)])
def _(l, w, q, a, b):
    t = Q(l * w * (b - a), 1000 * q)
    assert t.q == 1
    return E(f"The base of a fish tank measures ${l}$ cm by ${w}$ cm. The water is ${a}$ cm deep, and more water flows in at ${q}$ liters per minute. After how many minutes will the water be ${b}$ cm deep? ($1$ liter $= 1000$ cubic centimeters)",
             n(t), [(n(Q(l * w * b, 1000 * q)), "not-subtracted", f"The tank already holds water to a depth of ${a}$ cm."), (n(t * q), "stopped-early", "That is the number of liters to add, not the time."), (n(10 * t), "arith", "One liter is $1000$ cubic centimeters, not $100$."), (n(1 / t), "upside-down", "Divide the volume by the rate, not the rate by the volume.")],
             f"The volume to add is ${l} \\cdot {w} \\cdot ({b} - {a}) = {big(l*w*(b-a))}$ cubic centimeters, which is ${num(t*q)}$ liters. At ${q}$ liters per minute this takes $\\frac{{{num(t*q)}}}{{{q}}} = {num(t)}$ minutes.",
             "How many liters are still to be added?", [f"Eq({l}*{w}*({b}-{a})/(1000*{q}), {S(t)})"])


# ---------------------------------------------------------------- X (scaling)
X = Part("E", 2, "What scaling does",
         "Decide what happens to an area or a volume when lengths change.",
         "Use the factors $k$, $k^2$ and $k^3$, and handle lengths that change by different factors.",
         "Put the new lengths into the formula and see which factor comes out in front.")


@X.kind("multi-step", 2, [(60, 2, 1, 1, 3, "right circular cylinder", "doubled", "divided by $3$"), (80, 3, 1, 1, 4, "right circular cone", "tripled", "divided by $4$"), (54, 1, 3, 5, 1, "right circular cylinder", "divided by $3$", "multiplied by $5$")])
def _(V, p, q, s, t, solid, tr, th):
    kr, kh = Q(p, q), Q(s, t)
    N = V * kr * kr * kh
    return E(f"The volume of a {solid} is ${V}$ cubic inches. Its radius is {tr} and its height is {th}. What is the new volume, in cubic inches?",
             n(N), [(n(V * kr * kh), "linear-scaling", "The radius is squared in the formula, so its factor counts twice."), (n(V * kr * kh * kh), "arith", "The radius is squared in the formula, not the height."), (n(V * kr * kr), "stopped-early", "The change in the height is missing."), (n(V), "arith", "The two changes do not cancel, because the radius is squared.")],
             f"In the formula the radius is squared and the height is not. The volume is multiplied by ${'' if q == 1 else chr(92)+'left('}{rat(kr)}{'' if q == 1 else chr(92)+'right)'}^2 \\cdot {rat(kh)} = {rat(kr*kr*kh)}$. The new volume is ${V} \\cdot {rat(kr*kr*kh)} = {num(N)}$.",
             "Replace $r$ and $h$ in the formula by the new lengths.", [f"Eq({V}*(({S(kr)}*r)**2*({S(kh)}*h))/(r**2*h), {S(N)})"])


@X.kind("multi-step", 2, [(0, 20), (1, 10), (2, 10)])
def _(i, p):
    text = [f"The radius of a circle is increased by ${p}\\%$, so its area is increased by $k\\%$.", f"Each side of a square is decreased by ${p}\\%$, so its area is decreased by $k\\%$.", f"Each edge of a cube is increased by ${p}\\%$, so its volume is increased by $k\\%$."][i]
    f, e = [(Q(100 + p, 100), 2), (Q(100 - p, 100), 2), (Q(100 + p, 100), 3)][i]
    ans = abs(f ** e - 1) * 100
    word = "volume" if e == 3 else "area"
    ab = Q(p, 100) ** e * 100
    return E(f"{text} What is the value of $k$?",
             n(ans), [(n(e * p), "linear-scaling", f"The percent change was multiplied by ${e}$. The factor ${dec(f)}$ must be used {'three times' if e == 3 else 'twice'}."), (n(p), "linear-scaling", f"The lengths change by ${p}\\%$, but the {word} changes by a different percent."), (n(f ** e * 100), "stopped-early", f"That is the new {word} as a percent of the old one. The question asks for the change."), (n(ab), "arith", f"Raise the factor ${dec(f)}$ to the power, not the percent.")],
             f"Each length is multiplied by ${dec(f)}$, so the {word} is multiplied by ${dec(f)}^{e} = {dec(f**e)}$. The change is ${dec(ans)}\\%$.",
             "Write the change of one length as a multiplication.", [f"Eq(Abs((1 {'-' if i == 1 else '+'} Rational({p},100))**{e} - 1)*100, {S(ans)})"])


@X.kind("figure", 3, [(500, 4500, 2, "statues"), (300, 1200, 3, "chess pieces"), (800, 1800, 16, "weights")])
def _(s1, s2, m, what):
    k2 = Q(s2, s1)
    k = Q(int(sqrt(k2.p)), int(sqrt(k2.q)))
    assert k * k == k2
    M = m * k ** 3
    cube = f"{k}^3" if k.q == 1 else f"\\left({rat(k)}\\right)^3"
    t = table(["", "Small", "Large"], [["Surface area ($\\text{cm}^2$)", n(s1), n(s2)], ["Mass (kg)", n(m), "$m$"]])
    return E(f"Two solid {what} are made of the same metal and are similar in shape.{t}What is the value of $m$?",
             n(M), [(n(m * k2), "linear-scaling", "That uses the ratio of the areas. The mass follows the volume."), (n(m * k), "linear-scaling", "That uses the ratio of the lengths. The mass follows the volume."), (n(m * k2 ** 3), "arith", "The ratio of the areas was cubed. Find the ratio of the lengths first."), (n(Q(m) + s2 - s1), "arith", "Similar solids are compared by dividing, not by subtracting.")],
             f"The areas are in the ratio $\\frac{{{s2}}}{{{s1}}} = {rat(k2)}$, so each length is multiplied by $\\sqrt{{{rat(k2)}}} = {rat(k)}$. The volume, and with it the mass, is multiplied by ${cube} = {rat(k**3)}$. So $m = {m} \\cdot {rat(k**3)} = {num(M)}$.",
             "Go from the ratio of areas to the ratio of lengths, then to the ratio of volumes.", [f"Eq({m}*sqrt(Rational({s2},{s1}))**3, {S(M)})"])


@X.kind("modelling", 2, [(5, Q(16, 5), "lake", "kilometers"), (4, Q(5, 2), "forest", "miles"), (20, Q(3, 2), "island", "kilometers")])
def _(k, a, what, u):
    return E(f"On a map, $1$ centimeter stands for ${k}$ {u}. The area of {'an' if what[0] in 'aeiou' else 'a'} {what} on the map is ${dec(a)}$ square centimeters. What is the real area of the {what}, in square {u}?",
             n(a * k * k), [(n(a * k), "linear-scaling", f"One square centimeter on the map stands for ${k} \\cdot {k} = {k*k}$ square {u}."), (n(a * k * 2), "arith", f"Square the scale factor ${k}$. Do not double it."), (n(a * a * k), "arith", "The area on the map was squared. Square the scale factor."), (n((a * k) ** 2), "arith", "Only the scale factor is squared. The map area is already an area.")],
             f"A square of side $1$ cm on the map stands for a square of side ${k}$ {u}, with area ${k*k}$. The real area is ${dec(a)} \\cdot {k*k} = {num(a*k*k)}$.",
             "What real area does one square centimeter of the map show?", [f"Eq({S(a)}*{k}**2, {S(a*k*k)})"])


@X.kind("reverse", 3, [(1, 2, "half as long"), (3, 1, "3 times as long"), (2, 3, "two thirds as long")])
def _(p, q, words):
    f = Q(p, q)
    k = 1 / f ** 2
    words = words.replace("3 times", "$3$ times")
    return E(f"A company changes the shape of a cylindrical can. The new radius is {words} as the old one, and the volume must stay the same. By what number must the height be multiplied? Give a whole number or a fraction.",
             f"${rat(k)}$", [(f"${rat(1/f)}$", "linear-scaling", "The radius is squared in the volume, so its factor counts twice."), (f"${rat(f*f)}$", "upside-down", "That is what happens to the base area. The height must undo it."), (f"${rat(f)}$", "arith", "The height must change in the opposite way, and by a different factor."), (f"${rat(1/f**3)}$", "arith", "Only the radius is changed, and it is squared, not cubed.")],
             f"The base area is multiplied by ${rat(f*f)}$, because the radius is squared. To keep $V = \\pi r^2 h$ the same, the height is multiplied by $1 \\div {rat(f*f)} = {rat(k)}$.",
             "What happens to the area of the base?", [f"Eq(solve(({S(f)})**2*x - 1, x)[0], {S(k)})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Formulas with letters",
          "Work with expressions, not only with numbers.",
          "Write and rearrange area and volume formulas, and read a condition or a greatest value from them.",
          "Write each formula in letters, combine them, and cancel what they share.")


@F_.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    st, ans, wr, why, chk = [
        ("A right circular cylinder has volume $V$ and the area of its curved side is $L$. Write its radius $r$ in terms of $V$ and $L$.", "\\frac{2V}{L}",
         [("\\frac{V}{L}", "In $L = 2\\pi r h$ there is a factor $2$, which stays after dividing."), ("\\frac{L}{2V}", "The fraction is upside down."), ("\\frac{V}{2L}", "The factor $2$ is on the wrong side.")],
         "$V = \\pi r^2 h$ and $L = 2\\pi r h$. Dividing, $\\frac{V}{L} = \\frac{r}{2}$, so $r = \\frac{2V}{L}$.", "Eq(simplify(2*(pi*r**2*h)/(2*pi*r*h)), r)"),
        ("A sphere has volume $V$ and surface area $A$, where $A = 4\\pi r^2$. Write its radius $r$ in terms of $V$ and $A$.", "\\frac{3V}{A}",
         [("\\frac{V}{A}", "The volume formula has the factor $\\frac{4}{3}$, so a $3$ stays after dividing."), ("\\frac{A}{3V}", "The fraction is upside down."), ("\\frac{V}{3A}", "The factor $3$ is on the wrong side.")],
         "$V = \\frac{4}{3}\\pi r^3$ and $A = 4\\pi r^2$. Dividing, $\\frac{V}{A} = \\frac{r}{3}$, so $r = \\frac{3V}{A}$.", "Eq(simplify(3*(Rational(4,3)*pi*r**3)/(4*pi*r**2)), r)"),
        ("A cube has volume $V$ and total surface area $A$. Write the length $s$ of its edge in terms of $V$ and $A$, without a root.", "\\frac{6V}{A}",
         [("\\frac{V}{A}", "The cube has six faces, so a $6$ stays after dividing."), ("\\frac{A}{6V}", "The fraction is upside down."), ("\\frac{V}{6A}", "The factor $6$ is on the wrong side.")],
         "$V = s^3$ and $A = 6s^2$. Dividing, $\\frac{V}{A} = \\frac{s}{6}$, so $s = \\frac{6V}{A}$.", "Eq(simplify(6*(s**3)/(6*s**2)), s)")][i]
    return E(st, f"${ans}$", [(f"${w[0]}$", "arith" if j != 1 else "upside-down", w[1]) for j, w in enumerate(wr)], why, "Write both formulas and divide one by the other.", [chk])


@F_.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    solid, base, ans, wr, why, chk = [
        ("cone", "radius $r$", "4r", [("\\frac{4r}{3}", "third-forgotten"), ("12r", "arith", "Multiply both sides by $3$: the two factors $\\frac{1}{3}$ cancel."), ("r", "arith", "The factor $4$ of the sphere is missing.")],
         "$\\frac{1}{3}\\pi r^2 h = \\frac{4}{3}\\pi r^3$. Multiply by $3$ and divide by $\\pi r^2$: $h = 4r$.", "Eq(solve(Rational(1,3)*pi*r**2*h - Rational(4,3)*pi*r**3, h)[0], 4*r)"),
        ("cone", "radius $2r$", "r", [("2r", "arith", "The radius $2r$ is squared, which gives $4r^2$, not $2r^2$."), ("4r", "arith", "That is right for a base of radius $r$. Here the radius of the base is $2r$."), ("\\frac{r}{3}", "third-forgotten")],
         "$\\frac{1}{3}\\pi(2r)^2 h = \\frac{4}{3}\\pi r^3$, so $\\frac{4}{3}\\pi r^2 h = \\frac{4}{3}\\pi r^3$ and $h = r$.", "Eq(solve(Rational(1,3)*pi*(2*r)**2*h - Rational(4,3)*pi*r**3, h)[0], r)"),
        ("cylinder", "radius $r$", "\\frac{4r}{3}", [("4r", "arith", "That is right for a cone. A cylinder has no factor $\\frac{1}{3}$."), ("\\frac{3r}{4}", "upside-down"), ("\\frac{2r}{3}", "half-forgotten", "That is half of the sphere.")],
         "$\\pi r^2 h = \\frac{4}{3}\\pi r^3$. Divide by $\\pi r^2$: $h = \\frac{4r}{3}$.", "Eq(solve(pi*r**2*h - Rational(4,3)*pi*r**3, h)[0], 4*r/3)")][i]
    return E(f"A sphere has radius $r$. A right circular {solid} with height $h$ has a base of {base}. The two solids have equal volumes. Write $h$ in terms of $r$.",
             f"${ans}$", [(f"${w[0]}$", *w[1:]) for w in wr], why, "Set the two volume formulas equal and cancel.", [chk])


@F_.kind("figure", 2, [(20, 14), (18, 10), (30, 24)])
def _(L, W_):
    x = W_ * 0.17
    pts = {"a": (0, 0), "b": (L, 0), "c": (L, W_), "d": (0, W_)}
    pts.update({"p1": (x, 0), "p2": (x, x), "p3": (0, x), "q1": (L - x, 0), "q2": (L - x, x), "q3": (L, x), "r1": (L - x, W_), "r2": (L - x, W_ - x), "r3": (L, W_ - x), "s1": (x, W_), "s2": (x, W_ - x), "s3": (0, W_ - x)})
    sq = [poly(["a", "p1", "p2", "p3"], fill=True), poly(["b", "q1", "q2", "q3"], fill=True), poly(["c", "r1", "r2", "r3"], fill=True), poly(["d", "s1", "s2", "s3"], fill=True)]
    fig = geo(pts, [poly("abcd"), *sq, seg("p2", "q2", dashed=True), seg("s2", "r2", dashed=True), seg("p2", "s2", dashed=True), seg("q2", "r2", dashed=True), seg("p1", "q1", f"{L} in", bare=True), seg("p3", "s3", f"{W_} in", bare=True), seg("d", "s1", "x", bare=True)])
    m = W_ // 2
    return E(f"Squares with side $x$ inches are cut from the corners of {an(L)} ${L}$ by ${W_}$ inch sheet of card, and the sides are folded up to make an open box. The figure is not drawn to scale. For which values of $x$ is this possible? Write a compound inequality.",
             f"$0 < x < {m}$", [(f"$0 < x < {L//2}$", "arith", f"The shorter side, ${W_}$ inches, runs out first."), (f"$0 < x < {W_}$", "arith", "Two squares are cut from each side, so twice $x$ must fit."), (f"$0 < x < {L}$", "arith", "Two squares are cut from each side, and the shorter side runs out first.")],
             f"The bottom of the box measures ${L} - 2x$ by ${W_} - 2x$. Both must be positive, and so must $x$. The shorter side decides: ${W_} - 2x > 0$ gives $x < {m}$. So $0 < x < {m}$.",
             "Write the two sides of the bottom of the box. Both must be positive.", [f"Eq(Min(solve({L}-2*x, x)[0], solve({W_}-2*x, x)[0]), {m})"], fig=fig)


@F_.kind("figure", 3, [(48, "feet"), (60, "meters"), (36, "yards")])
def _(T, u):
    x, y = T // 4, T // 2
    a, b = 3.0, 7.4
    pts = {"a": (0, 0), "b": (b, 0), "c": (b, a), "d": (0, a), "e": (-1, a), "f": (b + 1, a), "g": (-1, a + 0.5), "h": (b + 1, a + 0.5)}
    fig = geo(pts, [poly("efhg", fill=True), seg("d", "a", "x"), seg("a", "b"), seg("b", "c", "x")], height=130)
    return E(f"A farmer has ${T}$ {u} of fence for three sides of a rectangular field. The fourth side is a long wall, as shown. What is the greatest possible area of the field, in square {u}?",
             n(x * y), [(n(Q(T, 4) ** 2), "arith", "That is a square with fence on all four sides. The wall is free."), (n(Q(T, 3) ** 2), "arith", "Three equal pieces of fence do not give the greatest area."), (n(Q(T, 2) ** 2), "arith", f"The two sides marked $x$ both need fence, so the third side is ${T} - 2x$, not ${T} - x$."), (n(x), "stopped-early", "That is the value of $x$ that gives the greatest area.")],
             f"The side along the wall is ${T} - 2x$, so the area is $A = x({T} - 2x)$. This parabola opens down and meets the $x$-axis at $0$ and ${T//2}$, so its top is at $x = {x}$. Then $A = {x} \\cdot {y} = {x*y}$. Graphing $y = x({T} - 2x)$ shows the same top.",
             "Write the area as a function of $x$ and find the top of its graph.", [f"Eq({x}*({T}-2*{x}), {x*y})", f"Eq(solve(diff(x*({T}-2*x), x), x)[0], {x})"], fig=fig)


@F_.kind("figure", 2, [(3, 3), (2, 6), (4, 3)])
def _(k, r):
    H = 2 * r * k
    pts = {"a": (0, -r), "b": (H, -r), "c": (H, r), "d": (0, r), **{f"o{i}": (r + 2 * r * i, 0) for i in range(k)}}
    fig = geo(pts, [poly("abcd"), *[{"kind": "circle", "at": f"o{i}", "r": r, "fill": True} for i in range(k)]], height=130)
    tube, ball = r * r * H, 4 * r ** 3 * k // 3
    word = {2: "Two", 3: "Three", 4: "Four"}[k]
    return E(f"{word} balls, each with radius ${r}$ cm, fit exactly inside a tube in the shape of a cylinder. The figure shows the tube from the side. What is the volume of the empty space inside the tube, in cubic centimeters, in terms of $\\pi$?",
             np(tube - ball), [(np(tube), "not-subtracted", "That is the whole tube, with the balls still inside."), (np(ball), "stopped-early", "That is the volume of the balls."), (np(tube - Q(ball, k)), "not-subtracted", "Only one ball has been taken away."), (np(tube - k * r ** 3), "arith", "The factor $\\frac{4}{3}$ in the volume of a ball is missing.")],
             f"The tube has radius ${r}$ and length ${k} \\cdot {2*r} = {H}$, so its volume is $\\pi \\cdot {r}^2 \\cdot {H} = {tube}\\pi$. The balls take up ${k} \\cdot \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {ball}\\pi$. The empty space is ${tube}\\pi - {ball}\\pi = {tube-ball}\\pi$.",
             "The length of the tube is a number of diameters.", [f"Eq(pi*{r}**2*({k}*2*{r}) - {k}*Rational(4,3)*pi*{r}**3, {tube-ball}*pi)"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, "Check the claim",
         "Someone has made a mistake, or a claim that needs testing.",
         "Find the wrong step in an area or volume argument and repair it.",
         "Test the claim with small, easy numbers.")


@G.kind("find-the-mistake", 1, [("Ito", Q(7, 2), "square meters", "square centimeters", 100), ("Ana", Q(2), "cubic feet", "cubic inches", 12), ("Omar", Q(5), "square yards", "square feet", 3)])
def _(who, a, u, v, k):
    e = 3 if "cubic" in u else 2
    one, two = {100: ("meter", "centimeters"), 12: ("foot", "inches"), 3: ("yard", "feet")}[k]
    good = a * k ** e
    o = 2 if e == 3 else 3
    return E(f"{who} knows that $1$ {one} is ${k}$ {two} and writes that ${num(a)}$ {u} is ${num(a*k)}$ {v}. This is wrong. How many {v} is ${num(a)}$ {u}?",
             n(good), [(n(a * k), "unit-power", f"That is the same mistake: a {'square' if e == 2 else 'cube'} has more than one length to convert."), (n(a * k ** o), "arith", f"The unit is {'cubic, so the factor is used three times' if e == 3 else 'square, so the factor is used twice'}."), (n(a * e * k), "arith", f"The factor ${k}$ is multiplied by itself, not by ${e}$."), (n(Q(a, k)), "upside-down", "The smaller unit fits more times, so the number must grow.")],
             f"One {u.split()[0]} {one} is ${' \\cdot '.join([str(k)]*e)} = {big(k**e)}$ {v}. So ${num(a)}$ {u} is ${num(a)} \\cdot {big(k**e)} = {num(good)}$ {v}.",
             f"How many {v} are in one {u.split()[0]} {one}?", [f"Eq({S(a)}*{k}**{e}, {S(good)})"])


def notch(i, a, b):
    """A cube of edge a without a small cube of edge b: at a corner, at a face, at an edge."""
    s = lambda y: y * 0.5 * sqrt(0.5)
    P = lambda x, y, z: (x + s(y), z + s(y))
    pts, objs, c = {}, [], [0]

    def line(*vs, **kw):
        ids = []
        for v in vs:
            c[0] += 1
            pts[f"n{c[0]}"] = v
            ids.append(f"n{c[0]}")
        objs.append(trace(ids, **kw) if len(ids) > 2 else seg(*ids, **kw))
    right_ = [P(a, 0, 0), P(a, a, 0), P(a, a, a)]
    if i == 0:
        m = a - b
        line(P(0, 0, 0), P(a, 0, 0), P(a, 0, m), P(m, 0, m), P(m, 0, a), P(0, 0, a), P(0, 0, 0))
        line(P(0, 0, a), P(0, a, a), P(a, a, a), P(a, b, a), P(m, b, a), P(m, 0, a))
        line(*right_)
        line(P(m, 0, m), P(m, b, m), P(a, b, m), P(a, 0, m))
        line(P(m, b, m), P(m, b, a)), line(P(a, b, m), P(a, b, a))
        lab = (P(m, 0, a), P(m, 0, m))
    elif i == 1:
        u, v = (a - b) / 2, (a + b) / 2
        q = s(b)
        line(P(0, 0, 0), P(a, 0, 0), P(a, 0, a), P(0, 0, a), P(0, 0, 0))
        line(P(0, 0, a), P(0, a, a), P(a, a, a), P(a, 0, a)), line(*right_)
        line(P(u, 0, u), P(v, 0, u), P(v, 0, v), P(u, 0, v), P(u, 0, u))
        line((u, u), (u + q, u + q)), line((u + q, v), (u + q, u + q), (v, u + q))
        lab = (P(u, 0, u), P(v, 0, u))
    else:
        u, v, m = (a - b) / 2, (a + b) / 2, a - b
        q = s(b)
        line(P(0, 0, 0), P(a, 0, 0), P(a, 0, a), P(v, 0, a), P(v, 0, m), P(u, 0, m), P(u, 0, a), P(0, 0, a), P(0, 0, 0))
        line(P(0, 0, a), P(0, a, a), P(a, a, a), P(a, 0, a)), line(*right_)
        line(P(u, 0, a), P(u, b, a), P(v, b, a), P(v, 0, a))
        line((u, m), (u + q, m + q)), line((u + q, a + q), (u + q, m + q), (v, m + q))
        lab = (P(u, 0, m), P(v, 0, m))
    pts["z1"], pts["z2"] = P(0, 0, 0), P(a, 0, 0)
    pts["y1"], pts["y2"] = lab
    objs += [seg("z1", "z2", a, bare=True)]
    return geo(pts, objs, height=190)


@G.kind("explain", 3, [(0, 6, 2), (1, 9, 3), (2, 8, 2)])
def _(i, a, b):
    where = ["one corner", "the middle of one face", "the middle of one edge"][i]
    add = [0, 4, 2][i] * b * b
    S0 = 6 * a * a
    ex = [f"At a corner the small cube covered three outside faces. The hole shows three new faces of the same size, so nothing changes: $6 \\cdot {a}^2 = {S0}$.",
          f"The hole removes one ${b}$ by ${b}$ square from the outside and shows five new ones, so the area grows by $4 \\cdot {b}^2 = {add}$. The total is ${S0} + {add} = {S0+add}$.",
          f"The hole removes two ${b}$ by ${b}$ squares from the outside and shows four new ones, so the area grows by $2 \\cdot {b}^2 = {add}$. The total is ${S0} + {add} = {S0+add}$."][i]
    lost, new = [(3, 3), (1, 5), (2, 4)][i]
    return E(f"A small cube with edge ${b}$ cm is cut out of a large wooden cube with edge ${a}$ cm at {where}, as shown. Mia says that the surface area must become smaller. What is the surface area of the solid that is left, in square centimeters?",
             n(S0 + add), [(n(S0 - 6 * b * b), "arith", "The surface of the small cube was subtracted, but the hole has faces of its own."), (n(S0 - lost * b * b), "arith", "The outside loses some area, but the hole adds new faces."), (n(S0 + new * b * b), "not-subtracted", "The new faces were added, but the part of the outside that is gone was not taken away."), (n(a ** 3 - b ** 3), "stopped-early", "That is the volume that is left, not the surface area.")],
             ex, "Count the small squares that disappear from the outside and the new ones inside the hole.", [f"Eq(6*{a}**2 - {lost}*{b}**2 + {new}*{b}**2, {S0+add})"], fig=notch(i, a, b))


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st, ans, wr, why, hint = [
        ("Rectangle $P$ has a greater perimeter than rectangle $Q$. Is the area of $P$ always, sometimes or never greater than the area of $Q$?", "Sometimes",
         [("Always", "Try a very thin rectangle, such as $1$ by $20$, against a $6$ by $6$ square."), ("Never", "A $5$ by $5$ square has both a greater perimeter and a greater area than a $2$ by $2$ square."), ("Only when both are squares", "It can also happen for other rectangles, such as $5$ by $6$ and $2$ by $3$.")],
         "A $5$ by $6$ rectangle has both a greater perimeter and a greater area than a $2$ by $3$ rectangle. But a $1$ by $20$ rectangle has a greater perimeter than a $6$ by $6$ square and a smaller area. So it is true sometimes.", "Try two ordinary rectangles, then a very thin one."),
        ("Two cubes have equal surface areas. Do they always, sometimes or never have equal volumes?", "Always",
         [("Sometimes", "The surface area of a cube fixes its edge, so it fixes the volume too."), ("Never", "Equal surface areas give equal edges."), ("Only when the edge is $6$", "For an edge of $6$ the two numbers for area and volume agree. That is a different question.")],
         "From $6s^2$ we find exactly one positive edge $s$. The cubes have equal edges, so they have equal volumes $s^3$. It is true always.", "What does the surface area tell you about the edge?"),
        ("Every side of a rectangle is doubled. Is the new area always, sometimes or never twice the old area?", "Never",
         [("Always", "Both the length and the width are doubled, so the area is multiplied by $4$."), ("Sometimes", "The area is multiplied by $4$ for every rectangle, whatever its sides are."), ("Only for squares", "For a square the area is multiplied by $4$ as well.")],
         "$(2l)(2w) = 4lw$. The new area is always $4$ times the old one, so it is never $2$ times.", "Call the sides $l$ and $w$ and write the new area.")][i]
    return E(st, ans, [(w[0], "example", w[1]) for w in wr], why, hint, None)


@G.kind("find-the-mistake", 2, [("pizza", 10, 8, 15), ("pancake", 8, 6, 12), ("rug", 6, 90, 8)])
def _(what, d1, p, d2):
    k = Q(d2, d1)
    u = "foot" if what == "rug" else "inch"
    verb = "sells"
    return E(f"A shop {verb} a round {what} with {an(d1)} ${d1}$-{u} diameter for ${p}$ dollars. The owner says that {an(d2)} ${d2}$-{u} {what} should cost ${num(p*k)}$ dollars, because ${d2}$ is ${num(k) if k.q in (1, 2) else rat(k)}$ times ${d1}$. What should the ${d2}$-{u} {what} cost, in dollars, if the price for each square {u} is the same?",
             n(p * k * k), [(n(p * k), "linear-scaling", "That compares the diameters. The price follows the area."), (n(p * k * 2), "arith", "The factor is squared, not doubled."), (n(p + (d2 - d1)), "arith", "The price does not grow by one dollar for each unit of diameter."), (n(p * k ** 3), "arith", f"The {what} grows in two directions, not in three.")],
             f"The areas are in the ratio $\\left(\\frac{{{d2}}}{{{d1}}}\\right)^2 = {rat(k*k)}$. The price should be ${p} \\cdot {rat(k*k)} = {num(p*k*k)}$ dollars.",
             "Compare the two areas, not the two diameters.", [f"Eq({p}*(pi*Rational({d2},2)**2)/(pi*Rational({d1},2)**2), {S(p*k*k)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, "Several steps",
         "Find what is missing first, then answer the question.",
         "Combine volume with rates, graphs and changes of position.",
         "Decide what stays the same: usually it is the volume of water or of material.")


@H.kind("modelling", 2, [(25, 10, 1, 3, 40), (20, 8, Q(6, 5), Q(14, 5), 20), (12, 5, 1, 2, 6)])
def _(L, w, a, c, q):
    V = Q(L) * w * (a + c) / 2
    t = V / q
    e = 1.6  # depth is drawn larger so that it can be read
    pts = {"A": (0, 0), "B": (L, 0), "C": (L, -float(c) * e), "D": (0, -float(a) * e)}
    return E(f"The figure shows the side view of a swimming pool, not drawn to scale. Its depth grows evenly from ${num(a)}$ m to ${num(c)}$ m. The pool is ${w}$ m wide. Water flows in at ${q}$ cubic meters per hour. How many hours does it take to fill the empty pool?",
             n(t), [(n(Q(L * w) * c / q), "not-subtracted", "That gives the whole pool the greatest depth."), (n(Q(L * w) * a / q), "arith", "That gives the whole pool the smallest depth."), (n(Q(L * w) * (a + c) / q), "half-forgotten", "The two depths are averaged, so divide their sum by $2$."), (n(V), "stopped-early", "That is the volume of the pool.")],
             f"The side view is a trapezoid with area $\\frac{{{num(a)} + {num(c)}}}{{2}} \\cdot {L} = {num(V/w)}$. The volume is ${num(V/w)} \\cdot {w} = {num(V)}$ cubic meters, and $\\frac{{{num(V)}}}{{{q}}} = {num(t)}$ hours.",
             "The pool is a prism. Its base is the trapezoid in the figure.", [f"Eq(Rational(1,2)*({S(a)}+{S(c)})*{L}*{w}/{q}, {S(t)})"],
             fig=geo(pts, [poly("ABCD", fill=True), seg("A", "B", f"{L} m", bare=True), seg("A", "D", f"{num(a)} m", bare=True), seg("B", "C", f"{num(c)} m", bare=True)], height=120))


@H.kind("figure", 2, [(20, 30, 12), (15, 25, 10), (24, 36, 15)])
def _(l, H_, d):
    x = Q(l * d, H_)
    assert x.q == 1 and x < l
    g = l + H_ * 0.35
    pts = {"a": (0, 0), "b": (l, 0), "c": (l, H_), "d": (0, H_), "p": (0, d), "q": (l, d), "e": (g, 0), "f": (g + H_, 0), "g": (g + H_, l), "h": (g, l)}
    fig = geo(pts, [poly("abqp", fill=True), poly("abcd"), seg("a", "b", l, bare=True), seg("d", "a", bare=True), seg("p", "d", bare=True), seg("d", "c", bare=True), seg("a", "p", d, bare=True), poly("efgh"), seg("e", "f", H_, bare=True), seg("f", "g", l, bare=True)], height=190)
    return E(f"A closed box is ${l}$ cm long, $10$ cm wide and ${H_}$ cm tall. It holds water to a depth of ${d}$ cm. The box is turned onto its side, as in the second drawing, so that it is ${l}$ cm tall. What is the new depth of the water, in centimeters?",
             n(x), [(n(d), "arith", "The bottom of the box is larger now, so the same water is less deep."), (n(Q(H_ * d, l)), "upside-down", "The new bottom is larger, so the depth must become smaller."), (n(l * d), "stopped-early", "That is the area of water in the first drawing."), (n(l - d), "arith", "The depth changes with the area of the bottom, not by subtraction."), (n(H_ - d), "arith", "That is the empty height in the first drawing.")],
             f"The volume of water is ${l} \\cdot 10 \\cdot {d} = {big(l*10*d)}$. The new bottom is ${H_} \\cdot 10 = {H_*10}$, so the depth is $\\frac{{{big(l*10*d)}}}{{{H_*10}}} = {num(x)}$.",
             "The volume of water does not change. What is the area of the new bottom?", [f"Eq({l}*10*{d}/Rational({H_}*10), {S(x)})"], fig=fig)


@H.kind("multi-step", 3, [(5, 3, 16), (10, 5, 12), (6, 2, 16)])
def _(R, r, d):
    x = Q(R * R * d, R * R - r * r)
    assert x.q == 1
    top = int(x) + 4
    pts = {"m": (-R, 0), "s": (-R, d)}
    o = upright(pts, R, top, name="t")
    o += [poly(bend(pts, "w", 0, d, R, R * FLAT), fill=True, color="blue"), seg("m", "s", f"{d} cm", bare=True)]
    o += upright(pts, r, top + 3, name="b", x0=R + r + 0.35 * R)
    return E(f"A cylindrical container has an inside radius of ${R}$ cm and holds water to a depth of ${d}$ cm. A solid metal cylinder with radius ${r}$ cm, taller than the container, is then stood upright on the bottom of the container. No water spills. How deep is the water now, in centimeters?",
             n(x), [(n(d + Q(r * r * d, R * R)), "arith", "The metal goes deeper into the water as the level rises, so more than this is pushed up."), (n(Q(R * d, R - r)), "arith", "Compare the areas $\\pi R^2$ and $\\pi R^2 - \\pi r^2$, not the radii."), (n(d), "arith", "The metal takes up room, so the water must rise."), (n(Q(r * r * d, R * R - r * r)), "stopped-early", "That is only how much the water rises.")],
             f"The water keeps its volume, $\\pi \\cdot {R}^2 \\cdot {d} = {R*R*d}\\pi$, but now it stands on a ring with area $\\pi \\cdot {R}^2 - \\pi \\cdot {r}^2 = {R*R-r*r}\\pi$. The depth is $\\frac{{{R*R*d}}}{{{R*R-r*r}}} = {num(x)}$.",
             "After the metal is in, what area does the water stand on?", [f"Eq(solve(pi*({R}**2-{r}**2)*x - pi*{R}**2*{d}, x)[0], {S(x)})"], fig=geo(pts, o, height=210))


@H.kind("figure", 3, [(600, 4, 8, 8, 24, 4), (200, 4, 12, 10, 18, 2), (500, 6, 6, 10, 16, 2)])
def _(A1, t1, d1, t2, d2, step):
    v1, v2 = Q(d1, t1), Q(d2 - d1, t2 - t1)
    A2 = A1 * v1 / v2
    pp = lambda a, b: f"({a}, {b})"
    top = d2 + (0 if d2 % (2 * step) == 0 else step)
    return E(f"Water flows into an empty container at a constant rate. The container has a lower part and an upper part, both with vertical sides, and the graph shows the depth of the water. The base of the lower part has an area of ${A1}$ square centimeters. What is the area of the base of the upper part, in square centimeters?",
             n(A2), [(n(A1 * v2 / v1), "upside-down", "Where the level rises faster, the container is narrower."), (n(A1), "arith", "The graph changes its slope, so the two parts have different areas."), (n(Q(A1 * d1, d2)), "arith", "Compare the slopes of the two pieces, not the two depths."), (n(A1 * v1), "stopped-early", "That is the volume of water that flows in each minute.")],
             f"In the lower part the depth grows ${num(v1)}$ cm per minute, so the water flows in at ${A1} \\cdot {num(v1)} = {num(A1*v1)}$ cubic centimeters per minute. In the upper part the depth grows $\\frac{{{d2} - {d1}}}{{{t2} - {t1}}} = {num(v2)}$ cm per minute, so the area is $\\frac{{{num(A1*v1)}}}{{{num(v2)}}} = {num(A2)}$.",
             "Rate of flow equals base area times the rise in depth each minute.", [f"Eq({A1}*Rational({d1},{t1})/Rational({d2-d1},{t2-t1}), {S(A2)})"],
             fig=plane(x=(0, 10), y=(0, top), xStep=1 if t1 % 2 else 2, yStep=step, paths=[[(0, 0), (t1, d1), (t2, d2)]], points=[(t1, d1), (t2, d2)], data=True, xLabel="Time (minutes)", yLabel="Depth (cm)"))


@H.kind("multi-step", 2, [(12, 3), (10, 2), (18, 3)])
def _(a, b):
    k = a // b
    return E(f"A wooden cube with edge ${a}$ cm is cut into small cubes with edge ${b}$ cm, and nothing is lost. The total surface area of all the small cubes is $k$ times the surface area of the large cube. What is the value of $k$?",
             n(k), [(n(k ** 3), "stopped-early", "That is the number of small cubes. Each one has a smaller surface than the large cube."), (n(k * k), "stopped-early", "That is how many times the surface of one small cube fits into the surface of the large one."), (n(1), "arith", "The volume stays the same, but every cut makes new surface."), (n(Q(1, k)), "upside-down", "The cuts make the total surface larger, not smaller.")],
             f"There are ${k}^3 = {k**3}$ small cubes, each with surface $6 \\cdot {b}^2 = {6*b*b}$. The total is ${big(k**3*6*b*b)}$. The large cube has surface $6 \\cdot {a}^2 = {big(6*a*a)}$. The ratio is ${k}$.",
             "Find the number of small cubes and the surface of one of them.", [f"Eq(Rational({a},{b})**3*6*{b}**2/(6*{a}**2), {k})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge",
         "Plan before you calculate.",
         "Solve problems where the structure matters more than the arithmetic.",
         "Look for a product, a ratio or a condition that removes the unknowns you do not need.")


@Z.kind("figure", 3, [(5, 4, 3), (6, 5, 2), (7, 6, 4)])
def _(l, h, w):
    p, q, r = l * h, l * w, w * h
    P, s = box3(l, h, w * 1.9)
    pts = dict(P)
    m = lambda a, b, c, d: tuple(sum(pts[i][j] for i in (a, b, c, d)) / 4 for j in (0, 1))
    pts["x"], pts["y"], pts["z"] = m("va", "vb", "vc", "vd"), m("vd", "vc", "vg", "vh"), m("vb", "vf", "vg", "vc")
    c = [sum(v[j] for k, v in pts.items()) / len(pts) for j in (0, 1)]
    lab = []
    for k, t in (("x", p), ("y", q), ("z", r)):
        x, y = pts[k]
        pts[k + "1"], pts[k + "2"] = (x - 0.4, y - (0.16 if y >= c[1] else -0.22) * l / 3), (x + 0.4, y - (0.16 if y >= c[1] else -0.22) * l / 3)
        lab.append(seg(k + "1", k + "2", t, bare=True))
    fig = geo(pts, [poly(["va", "vb", "vc", "vd"]), trace(["vd", "vh", "vg", "vf", "vb"]), seg("vc", "vg"), *lab], height=190)
    V = l * h * w
    return E(f"Three faces of a rectangular box have areas ${p}$, ${q}$ and ${r}$ square inches, as shown. The figure is not drawn to scale. What is the volume of the box, in cubic inches?",
             n(V), [(n(V * V), "stopped-early", "In the product of the three areas every edge appears twice. Take the square root."), (n(2 * (p + q + r)), "arith", "That is the surface area, not the volume."), (n(p + q + r), "arith", "The areas are multiplied, not added."), (n(Q(V * V, 2)), "arith", "Take the square root of the product, not half of it.")],
             f"With edges $a$, $b$ and $c$ the areas are $ab$, $bc$ and $ac$. Their product is $(abc)^2 = {p} \\cdot {q} \\cdot {r} = {big(V*V)}$, so the volume is $abc = \\sqrt{{{big(V*V)}}} = {V}$.",
             "Multiply the three areas. How often does each edge appear in the product?", [f"Eq(sqrt({p}*{q}*{r}), {V})"], fig=fig)


@Z.kind("figure", 3, [(1, 2, 3), (1, 3, 2), (2, 3, 16)])
def _(p, q, t):
    f = Q(p, q)
    full = Q(t) / f ** 3
    x = full - t
    R, H_ = 4.0, 9.0
    g = float(f)
    pts = {"V": (0, 0), "l": (-R, H_), "r": (R, H_), "a": (-R * g, H_ * g), "b": (R * g, H_ * g)}
    fig = geo(pts, [seg("V", "l"), seg("V", "r"), poly(bend(pts, "t", 0, H_, R, R * FLAT)), poly(bend(pts, "w", 0, H_ * g, R * g, R * g * FLAT), fill=True, color="blue")], height=190)
    part = {Q(1, 2): "half", Q(1, 3): "one third", Q(2, 3): "two thirds"}[f]
    return E(f"An empty tank is a cone with its point at the bottom. Water flows in at a constant rate. After ${t}$ minutes the depth of the water is {part} of the height of the tank, as shown. How many more minutes are needed to fill the tank?",
             n(x), [(n(t / f - t), "linear-scaling", "The tank is wider at the top, so the last part takes much longer. Compare volumes, not depths."), (n(full), "stopped-early", "That is the total time from the start. Take away the time that has passed."), (n(t / f ** 2 - t), "linear-scaling", "The water is similar to the tank in three directions, so the factor is cubed."), (n(t / f), "linear-scaling", "Compare volumes, not depths, and take away the time that has passed.")],
             f"The water forms a cone similar to the tank, with lengths in the ratio ${rat(f)}$, so it fills $\\left({rat(f)}\\right)^3 = {rat(f**3)}$ of the volume. The whole tank takes ${t} \\div {rat(f**3)} = {num(full)}$ minutes, so ${num(full)} - {t} = {num(x)}$ more minutes are needed.",
             "What part of the volume is filled when the depth is this part of the height?", [f"Eq({t}/({S(f)})**3 - {t}, {S(x)})"], fig=fig)


@Z.kind("multi-step", 3, [(5, 7), (4, 6), (6, 5)])
def _(r, h):
    S_, s = 2 * r * (r + h), r + h
    V = r * r * h
    return E(f"The total surface area of a closed right circular cylinder is ${S_}\\pi$ square centimeters. The sum of its radius and its height is ${s}$ cm. What is its volume, in cubic centimeters, in terms of $\\pi$?",
             np(V), [(np(h * h * r), "arith", "The radius and the height were swapped."), (np(r * h), "arith", "Square the radius: the base is a circle with area $\\pi r^2$."), (np(r * r * s), "arith", f"${s}$ is the sum of the radius and the height, not the height."), (np(Q(V, 3)), "arith", "The factor $\\frac{1}{3}$ belongs to a cone.")],
             f"The surface area is $2\\pi r^2 + 2\\pi r h = 2\\pi r(r + h)$. So $2\\pi r \\cdot {s} = {S_}\\pi$ and $r = {r}$. Then $h = {s} - {r} = {h}$ and $V = \\pi \\cdot {r}^2 \\cdot {h} = {V}\\pi$.",
             "Factor the formula for the surface area. Where do you see the sum of $r$ and $h$?", [f"Eq((Rational({S_})/(2*{s}))**2*({s} - Rational({S_})/(2*{s})), {V})"])


@Z.kind("reverse", 3, [(40,), (28,), (60,)])
def _(P_):
    m = Q(P_, 4) ** 2
    return E(f"A rectangle has a perimeter of ${P_}$ and an area of $A$, where $A > 0$. For which values of $A$ does no such rectangle exist? Write an inequality.",
             f"$A > {num(m)}$", [(f"$A \\ge {num(m)}$", "arith", f"A square with side ${P_//4}$ has area ${num(m)}$, so that value is possible."), (f"$A < {num(m)}$", "arith", "Those areas are all possible. Try a very thin rectangle."), (f"$A > {num(Q(P_, 2)**2)}$", "arith", f"The two different sides add up to ${P_//2}$. Neither can be as long as that.")],
             f"If one side is $x$, the other is ${P_//2} - x$ and $A = x({P_//2} - x)$. The greatest value is at $x = {P_//4}$, where $A = {num(m)}$. Every smaller positive area is possible, so no rectangle exists when $A > {num(m)}$. The equation $x^2 - {P_//2}x + A = 0$ then has a negative discriminant.",
             "Write the area as a function of one side. What is its greatest value?", [f"Eq(solve(discriminant(x**2 - {P_//2}*x + A, x), A)[0], {S(m)})"])


PARTS = [A, B, C, D, X, F_, G, H, Z]
