# -*- coding: utf-8 -*-
"""SAT Math · Circles.

Skill: read and build the equation of a circle, complete the square, take the
right fraction of a circumference or an area, and use radius, chord, tangent
and inscribed angle, in degrees and in radians.
What goes wrong: the signs of the centre, r^2 read as r, constants added on one
side only, an arc taken from the area, s = r*theta used with degrees, an
inscribed angle doubled or taken on the wrong arc.
Can do it: get radius and centre from any form, find an unknown constant from a
condition (touches an axis, meets a line once), and draw the radius that turns
a circle problem into a right triangle.
"""
import math
import re
from decimal import ROUND_HALF_UP, Decimal

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, ang, arc, circle, geo_fig, lin, plane, polygon, pt, rat, seg, sg

ENGLISH = True
UNIT, PREFIX = "circles", "sat-ci"
TITLE = "Circles"
BLURB = "The equation of a circle, completing the square, arcs and sectors, inscribed angles, tangents and chords, radians, and circles that meet lines and other circles."
MASTERY = {
    "skill": "Move between the graph and the equation of a circle, and find arcs, sectors, angles and tangent lengths in degrees and radians.",
    "mistakes": [
        "Copying the signs of the center straight from the equation.",
        "Taking the right side of the equation as the radius instead of its square.",
        "Adding the constants on one side only when completing the square.",
        "Taking a fraction of the area when an arc length is asked.",
        "Using $s = r\\theta$ with an angle in degrees.",
    ],
    "canDo": "Find the center and radius from any form of the equation, find an unknown constant from a condition, and draw the radius that makes a right triangle.",
}
WHY.update({
    "center-sign": "The signs of the center are wrong. In $(x - h)^2$ the number $h$ is the value of $x$ that makes $x - h$ equal to zero.",
    "r-not-squared": "The right side of the equation is the square of the radius.",
    "swap-xy": "The $x$ and $y$ coordinates are swapped.",
    "diameter-radius": "The diameter and the radius are mixed up.",
    "no-root": "That is the square of the length. The square root still has to be taken.",
    "not-balanced": "The numbers added to complete the squares have to be added to both sides.",
    "not-halved": "Take half of the coefficient before you square it.",
    "not-squared": "Half of the coefficient has to be squared.",
    "one-of-two": "There are two answers. One is missing.",
    "flip": "The inequality points the wrong way. Test one number.",
    "end-value": "At this value the graph is a single point, not a circle.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "arc-area": "The arc length and the area are mixed up. An arc is a part of the circumference.",
    "straight-sides": "The two radii also belong to the perimeter.",
    "rest": "That is the other part of the circle.",
    "inscribed-half": "An inscribed angle is half of its arc, not equal to it.",
    "inscribed-double": "An inscribed angle is half of its arc. It was doubled.",
    "wrong-arc": "This uses the wrong arc. An inscribed angle is half of the arc that lies opposite it.",
    "degrees": "The formula $s = r\\theta$ works only when the angle is in radians.",
    "conversion": "The conversion is wrong. $180^\\circ$ equals $\\pi$ radians.",
    "add-lengths": "The lengths themselves were added or subtracted. The theorem is about their squares.",
    "leg-as-hyp": "The wrong side was used as the hypotenuse. It is opposite the right angle.",
    "half": "That is half of the answer.",
    "double": "That is twice the answer.",
    "flipped": "The ratio is upside down.",
    "arith": "There is a slip in the calculation. Check it again.",
    "example": "Draw two different cases and test the statement on them.",
})


# --- helpers ---------------------------------------------------------------
def L(v):
    """A value in LaTeX, whole number first and minus terms last: 8 + 8√3, 6π - 9√3."""
    v = sp.nsimplify(v)
    if v.is_Add:
        key = lambda t: (t.could_extract_minus_sign(), not t.is_Rational, not t.has(sp.pi))
        out = ""
        for t in sorted(v.args, key=key):
            neg = t.could_extract_minus_sign()
            out += (" - " if neg else " + ") * bool(out) + ("-" if neg and not out else "") + L(-t if neg else t)
        return out
    return re.sub(r"^- ", "-", sp.latex(v)).replace(" \\sqrt", "\\sqrt").replace(" \\pi", "\\pi")


def m(v):
    return f"${L(v)}$"


def dm(v):
    """A decimal."""
    return f"${v}$"


def N(st, key, wrong, why, hint, check, fig=None, f=m):
    """E for a numerical answer: wrong values equal to the key, or not possible, are dropped."""
    seen, out = [sp.nsimplify(key) if f is m else key], []
    for w in wrong:
        v = sp.nsimplify(w[0]) if f is m else w[0]
        if v is None or any(abs(float(v) - float(s)) < 1e-9 for s in seen):
            continue
        seen.append(v)
        out.append((f(v), *w[1:]))
    return E(st, f(key), out, why, hint, check, fig)


def rd(v, d=1):
    """Rounded as a student rounds: rd(17.26) -> 17.3, rd(128.6, 0) -> 129."""
    t = Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)
    return t if d else int(t)


def near(expr, v, d=1):
    """v is expr rounded to d places."""
    return f"Abs({expr} - {S(Q(str(v)))}) < {S(Q(1, 2 * 10**d))}"


sin_, cos_, tan_ = (lambda f: (lambda a: f(math.radians(a))))(math.sin), lambda a: math.cos(math.radians(a)), lambda a: math.tan(math.radians(a))
rt = sp.sqrt


def draw(pts, objs, show=(), height=185, size=9):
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
    """The point of a circle at an angle in degrees."""
    a = math.radians(float(deg))
    return float(c[0]) + float(r) * math.cos(a), float(c[1]) + float(r) * math.sin(a)


def bx(h, x="x"):
    return f"({x} {sg(-Q(h))})^2" if h else f"{x}^2"


def ci(h, k, r2):
    """Standard form."""
    return f"{bx(h)} + {bx(k, 'y')} = {rat(r2)}"


def gen(h, k, rhs, m_=1, c=None):
    """m(x² + y² - 2hx - 2ky) = rhs; with c, '+ c = 0' in letters."""
    t = f"{m_ if m_ > 1 else ''}x^2 + {m_ if m_ > 1 else ''}y^2"
    for v, z in ((-2 * h * m_, "x"), (-2 * k * m_, "y")):
        if v:
            t += f" {'-' if v < 0 else '+'} {'' if abs(v) == 1 else abs(v)}{z}"
    return t + (f" + {c} = 0" if c else f" = {rhs}")


def cp(h, k, r, n=72):
    """The path of a circle for plane()."""
    return [tuple(round(v, 4) for v in on(r, 360 * i / n, (h, k))) for i in range(n + 1)]


def eqs(h, k, r2, bad):
    """Wrong equations: [((h, k, r2), tag), …]."""
    return [(f"${ci(*b[0])}$", *b[1:]) for b in bad]


pi = sp.pi


# ---------------------------------------------------------------- A
A = Part("A", 1, "The equation of a circle", "Find the center and the radius first. Everything else follows from them.",
         "Read and write the equation of a circle from a graph, a center, a diameter or a condition.",
         "$(x - h)^2 + (y - k)^2 = r^2$ has center $(h,\\ k)$ and radius $r$.")


@A.kind("figure", 1, [(-2, 1, 3), (3, -2, 4), (-4, -3, 2)])
def _(h, k, r):
    return E("Write the equation of the circle shown in the form $(x - h)^2 + (y - k)^2 = r^2$.", f"${ci(h, k, r*r)}$",
             eqs(h, k, r, [((-h, -k, r * r), "center-sign"), ((h, k, r), "r-not-squared"), ((k, h, r * r), "swap-xy")]),
             f"The center is ${pt(h, k)}$. From the center to the circle it is ${r}$ units, so $r^2 = {r*r}$. The equation is ${ci(h, k, r*r)}$.",
             "Read the center, then count the squares from the center to the circle.", [f"Eq(expand((x-({h}))**2+(y-({k}))**2-{r}**2).subs([(x,{h+r}),(y,{k})]), 0)", f"Eq(expand((x-({h}))**2+(y-({k}))**2-{r*r}).subs([(x,{h}),(y,{k-r})]), 0)"],
             plane(x=(-6, 8) if h > 0 else (-7, 5), y=(-7, 3) if k < 0 else (-4, 6), paths=[cp(h, k, r)], points=[(h, k)]))


@A.kind("direct", 1, [(-2, 6, 45), (1, 0, 28), (-4, -9, 11)])
def _(h, k, r2):
    return N(f"The graph of ${ci(h, k, r2)}$ is a circle. Find its area in terms of $\\pi$.", r2 * pi,
             [(r2 * r2 * pi, "r-not-squared"), (2 * rt(r2) * pi, "arc-area", "That is the circumference."), (rt(r2) * pi, "stops-early", "The radius has to be squared in the area.")],
             f"The area is $\\pi r^2$, and the right side of the equation is $r^2 = {r2}$. The area is ${r2}\\pi$. There is no need to find $r$.",
             "What does the number on the right side of the equation stand for?", [f"Eq(pi*sqrt({r2})**2, {r2}*pi)", f"Eq((sqrt({r2}))**2, {r2})"])


@A.kind("compare", 2, [(1, -2, 5, [(4, 1), (1, 3), (5, 1), (-3, -4), (6, -1)]), (-3, 2, 4, [(0, 4), (-3, -2), (0, 5), (-5, 5), (-1, 0)]), (2, 3, 6, [(8, 3), (6, 7), (-2, 7), (-3, 1), (7, 6), (5, -2)])])
def _(h, k, r, ps):
    d = [(x - h)**2 + (y - k)**2 for x, y in ps]
    n, o = sum(v < r * r for v in d), sum(v == r * r for v in d)
    out = len(ps) - n - o
    return N(f"A circle has equation ${ci(h, k, r*r)}$. How many of the points {', '.join(f'${pt(*p)}$' for p in ps[:-1])} and ${pt(*ps[-1])}$ lie inside the circle, not on it?", n,
             [(n + o, "arith", "Points on the circle are not inside it."), (o + out if o + out != n else len(ps), "arith", "Compare each result with $r^2$. Inside means less than $r^2$."), (0, "r-not-squared"), (len(ps), "arith", "At least one of these points is not inside.")],
             "Put each point into the left side: " + ", ".join(f"${v}$" for v in d) + f". A point is inside when the result is less than ${r*r}$. That is true for ${n}$ of them.",
             "The left side of the equation is the square of the distance from the center.", ["Eq(" + "+".join(f"Piecewise((1, ({x}-({h}))**2+({y}-({k}))**2 < {r*r}), (0, True))" for x, y in ps) + f", {n})"])


@A.kind("multi-step", 2, [((-1, 2), (5, 10)), ((1, -7), (11, 17)), ((-5, 3), (1, 1))])
def _(p, q):
    h, k = (p[0] + q[0]) // 2, (p[1] + q[1]) // 2
    r2 = (p[0] - h)**2 + (p[1] - k)**2
    return E(f"The points ${pt(*p)}$ and ${pt(*q)}$ are the ends of a diameter of a circle. Write the equation of the circle in the form $(x - h)^2 + (y - k)^2 = r^2$.", f"${ci(h, k, r2)}$",
             eqs(h, k, r2, [((h, k, 4 * r2), "diameter-radius"), ((-h, -k, r2), "center-sign"), ((*p, r2), "stops-early", "The center is the midpoint of the diameter, not one of its ends.")]),
             f"The center is the midpoint ${pt(h, k)}$. The square of the radius is $({p[0]} - {rat(h) if h >= 0 else f'({h})'})^2 + ({p[1]} - {rat(k) if k >= 0 else f'({k})'})^2 = {r2}$. The equation is ${ci(h, k, r2)}$.",
             "Where is the center on a diameter?", [f"Eq(({p[0]}-({h}))**2+({p[1]}-({k}))**2, {r2})", f"Eq(({q[0]}-({p[0]}))**2+({q[1]}-({p[1]}))**2, 4*{r2})", f"Eq(({q[0]}-({h}))**2+({q[1]}-({k}))**2, {r2})"])


@A.kind("reverse", 2, [(4, 3, 5, "x"), (-2, 5, 13, "x"), (3, 1, 5, "y")])
def _(h, k, r, ax):
    c, o = (h, k) if ax == "x" else (k, h)
    d = int(rt(r * r - o * o))
    lo, hi = c - d, c + d
    t = lambda a, b: f"${a},\\ {b}$"
    return E(f"The circle ${ci(h, k, r*r)}$ crosses the ${ax}$-axis at two points. Find the ${ax}$-coordinates of both points. Write the smaller one first.", t(lo, hi),
             [(t(c - r, c + r), "stops-early", f"Those are the ends of a diameter. The center is not on the ${ax}$-axis."), (t(-hi, -lo) if -hi != lo else t(lo - 1, hi + 1), "center-sign"), (t(-d, d), "arith", f"The points are ${d}$ units to each side of the center, not of $0$."), (f"${hi}$", "one-of-two")],
             f"On the ${ax}$-axis ${'y' if ax == 'x' else 'x'} = 0$: ${bx(c, ax)} + {o*o} = {r*r}$, so ${bx(c, ax)} = {d*d}$ and ${ax} {sg(-c)} = \\pm {d}$. The coordinates are ${lo}$ and ${hi}$.",
             f"What is the other coordinate of every point on the ${ax}$-axis?", [f"Eq(({v}-({c}))**2+({o})**2, {r}**2)" for v in (lo, hi)])


@A.kind("recall", 2, [("has center $(-4,\\ 3)$ and touches the $y$-axis at exactly one point", -4, 3, 4), ("has center $(5,\\ -2)$ and touches the $x$-axis at exactly one point", 5, -2, 2), ("has radius $6$, lies in the second quadrant and touches both axes", -6, 6, 6)])
def _(t, h, k, r):
    o = abs(k) if r == abs(h) else abs(h)
    third = ((h, k, o * o), "arith", "The radius is the distance from the center to the axis that the circle touches.") if o != r else ((-h, k, r * r), "center-sign")
    return E(f"A circle {t}. Write its equation in the form $(x - h)^2 + (y - k)^2 = r^2$.", f"${ci(h, k, r*r)}$",
             eqs(h, k, r, [((-h, -k, r * r), "center-sign"), third, ((h, k, r), "r-not-squared"), ((h, k, 4 * r * r), "diameter-radius")]),
             (f"The distance from the center to the axis is the radius, so $r = {r}$." if o != r else f"The center is ${r}$ units from both axes. In the second quadrant $x$ is negative and $y$ is positive, so it is ${pt(h, k)}$.") + f" The equation is ${ci(h, k, r*r)}$.",
             "How far is the center from a line that the circle only touches?", [f"Eq(Min(Abs({h}), Abs({k})), {r})" if r <= o else f"Eq(sqrt(({h})**2), {r})", f"Eq(({0 if r == abs(h) else h}-({h}))**2 + ({k if r == abs(h) else 0}-({k}))**2, {r*r})"])


@A.kind("multi-step", 2, [(2, -1, 9, -5, 4), (-3, 4, 25, 7, -6), (0, 5, 12, 3, 2)])
def _(h, k, r2, a, b):
    H, K = h + a, k + b
    mv = f"${abs(a)}$ units to the {'right' if a > 0 else 'left'} and ${abs(b)}$ units {'up' if b > 0 else 'down'}"
    return E(f"The circle ${ci(h, k, r2)}$ is moved {mv}. Write the equation of the new circle.", f"${ci(H, K, r2)}$",
             eqs(H, K, r2, [((h - a, k - b, r2), "center-sign", "The circle was moved in the opposite direction."), ((H, k - b, r2), "arith", "The vertical move has the wrong sign."), ((-H, -K, r2), "center-sign"), ((h + b, k + a, r2), "swap-xy")]),
             f"The center moves from ${pt(h, k)}$ to ${pt(H, K)}$. The radius does not change, so the equation is ${ci(H, K, r2)}$.",
             "Move the center. What happens to the radius?", [f"Eq(expand((x-({H}))**2+(y-({K}))**2), expand(((x-({a}))-({h}))**2+((y-({b}))-({k}))**2))"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Completing the square", "Group the $x$ terms and the $y$ terms. Whatever you add on the left, add on the right.",
         "Turn an expanded equation into standard form and use the center and radius.",
         "Take half of the coefficient of $x$, square it and add it to both sides. Then do the same for $y$.")


@B.kind("stripped-drill", 1, [(5, -3, 2), (-4, -1, 8), (6, 7, -4)])
def _(h, k, n):
    v = h * h + k * k
    return N(f"To write ${gen(h, k, n)}$ in standard form, you complete both squares by adding one number to each side. What is this number?", v,
             [(4 * v, "not-halved"), (abs(h) + abs(k), "not-squared"), (v + n, "stops-early", "That is the new right side, not the number that was added."), (h * h, "arith", "Only the square with $x$ was completed.")],
             f"Half of ${-2*h}$ is ${-h}$, and its square is ${h*h}$. Half of ${-2*k}$ is ${-k}$, and its square is ${k*k}$. Together ${h*h} + {k*k} = {v}$.",
             "Find the number for $x$ and the number for $y$, then add them.", [f"Eq(expand((x-({h}))**2+(y-({k}))**2) - (x**2+y**2-({2*h})*x-({2*k})*y), {v})"])


@B.kind("multi-step", 2, [(3, -5, 2, 2), (-1, 4, -1, 3), (-7, 2, 11, 2)])
def _(h, k, n, c):
    r2 = n + h * h + k * k
    r = int(rt(r2))
    assert r * r == r2
    return N(f"Find the radius of the circle ${gen(h, k, c*n, c)}$.", r,
             [(r2, "no-root"), (rt(c * n + c * c * (h * h + k * k)), "arith", "Divide the whole equation by the coefficient of $x^2$ first."), (rt(abs(n)) if n != 1 else 2 * r, "not-balanced"), (2 * r, "diameter-radius"), (rt(c * r2), "arith", "Every term has to be divided, the right side too.")],
             f"Divide by ${c}$: ${gen(h, k, n)}$. Complete the squares: ${bx(h)} + {bx(k, 'y')} = {n} + {h*h} + {k*k} = {r2}$. So $r = {r}$.",
             "The coefficients of $x^2$ and $y^2$ have to be $1$ before you complete the squares.", [f"Eq(expand({c}*((x-({h}))**2+(y-({k}))**2-{r}**2)), {c}*x**2+{c}*y**2-({2*h*c})*x-({2*k*c})*y-({c*n}))"])


@B.kind("reverse", 2, [(-4, 2, 7), (3, 5, 8), (-1, -6, 5)])
def _(h, k, r):
    s = h * h + k * k
    v = r * r - s
    return N(f"The circle ${gen(h, k, 'c')}$ has radius ${r}$. Find the value of the constant $c$.", v,
             [(r * r, "not-balanced"), (r * r + s, "arith", "The added numbers have the wrong sign here: $c$ plus these numbers equals $r^2$."), (r - s, "r-not-squared"), (r * r - 4 * s, "not-halved")],
             f"Completing the squares gives ${bx(h)} + {bx(k, 'y')} = c + {h*h} + {k*k}$. The right side is $r^2 = {r*r}$, so $c = {r*r} - {s} = {v}$.",
             "Complete the squares with $c$ on the right side. What must the right side be?", [f"Eq(expand((x-({h}))**2+(y-({k}))**2-{r}**2), x**2+y**2-({2*h})*x-({2*k})*y-({v}))"])


@B.kind("explain", 3, [(3, -2), (-5, 1), (2, 4)])
def _(h, k):
    s = h * h + k * k
    return E(f"For which values of the constant $c$ is the graph of ${gen(h, k, 0, c='c')}$ a circle? Write an inequality.", f"$c < {s}$",
             [(f"$c > {s}$", "flip"), (f"$c \\le {s}$", "end-value"), (f"$c < {4*s}$", "not-halved"), (f"$c < {-s}$", "arith", "Move $c$ to the right side with the correct sign.")],
             f"Completing the squares gives ${bx(h)} + {bx(k, 'y')} = {s} - c$. A circle needs $r^2 > 0$, so ${s} - c > 0$ and $c < {s}$.",
             "Which numbers can stand on the right side of the standard form?", [f"Eq(expand((x-({h}))**2+(y-({k}))**2-({s}-c)), x**2+y**2-({2*h})*x-({2*k})*y+c)", f"Eq(solveset({s}-c>0, c, S.Reals), Interval.open(-oo, {s}))"])


@B.kind("multi-step", 3, [(2, 3, 12, "greatest", "y"), (-5, 1, 10, "least", "x"), (4, -2, 29, "least", "y")])
def _(h, k, n, w, ax):
    r2 = n + h * h + k * k
    r = int(rt(r2))
    assert r * r == r2
    c = k if ax == "y" else h
    g = 1 if w == "greatest" else -1
    v = c + g * r
    return N(f"A point $(x,\\ y)$ lies on the circle ${gen(h, k, n)}$. Find the {w} possible value of ${ax}$.", v,
             [(g * r, "stops-early", "That is measured from the center. The center is not at the origin."), (c - g * r, "arith", "That is the opposite end of the circle."), (-c + g * r, "center-sign"), (c + g * r2, "r-not-squared")],
             f"${ci(h, k, r2)}$, so the center is ${pt(h, k)}$ and $r = {r}$. The {w} value of ${ax}$ is ${c} {'+' if g > 0 else '-'} {r} = {v}$. You can also graph the equation and read this point.",
             "Find the center and the radius. Where on the circle is this point?", [f"Eq(({v}-({c}))**2, {n}+({h})**2+({k})**2)", f"Eq(solve(({ax}-({c}))**2-({n}+({h})**2+({k})**2), {ax})[{1 if g > 0 else 0}], {v})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, "Arcs and sectors", "Find what fraction of the circle you have. Then take that fraction of the circumference or of the area.",
         "Find arc lengths, sector areas and perimeters from a central angle, and work back from them.",
         "Arc: $\\frac{\\theta}{360} \\cdot 2\\pi r$. Sector area: $\\frac{\\theta}{360} \\cdot \\pi r^2$.")


def pie(r, a, label=None, t="", st=20, fill=True, rl=None):
    """A circle with a sector of a degrees: O, A, B."""
    return draw({"O": (0, 0), "A": on(r, st), "B": on(r, st + a)}, [arc("O", r, st, st + a, sector=True, fill=fill, color="accent"), circle("O", r), seg("O", "A", rl), seg("O", "B"), ang("O", "A", "B", label or f"{a}°") if a < 180 else seg("O", "B")], show="OAB")


@C.kind("figure", 1, [(12, 150), (9, 40), (10, 108)])
def _(r, a):
    v = Q(a, 360) * 2 * r
    return N(f"The circle with center $O$ has radius ${r}$. Find the length of the arc $AB$ of the shaded sector in terms of $\\pi$.", v * pi,
             [(Q(a, 360) * r * r * pi, "arc-area", "That is the area of the sector."), (v * pi / 2, "diameter-radius"), ((2 * r - v) * pi, "rest"), (Q(a, 180) * 2 * r * pi, "double")],
             f"The sector is $\\frac{{{a}}}{{360}} = {L(Q(a, 360))}$ of the circle. The circumference is ${2*r}\\pi$, so the arc is ${L(Q(a, 360))} \\cdot {2*r}\\pi = {L(v*pi)}$.",
             "What fraction of the circle is the sector?", [f"Eq({r}*({a}*pi/180), {v}*pi)"], pie(r, a, rl=str(r)))


@C.kind("reverse", 2, [(40, 6), (75, 10), (144, 14)])
def _(a, s):
    v = Q(360, a) * s
    return N(f"In the circle with center $O$, the arc $AB$ of the shaded sector is ${s}$ inches long. Find the circumference of the circle in inches.", v,
             [(v - s, "rest"), (Q(180, a) * s, "half"), (v * 2, "double"), (Q(a * s, 360), "flipped", "A part of the circle cannot be longer than the whole.")],
             f"The arc is $\\frac{{{a}}}{{360}} = {L(Q(a, 360))}$ of the circumference. So the circumference is ${s} \\div {L(Q(a, 360))} = {v}$ inches. The radius is not needed.",
             "What fraction of the circumference is the arc?", [f"Eq({v}*Rational({a},360), {s})"], pie(5, a))


@C.kind("figure", 2, [(6, 120), (9, 60), (10, 144)])
def _(r, a):
    s = Q(a, 180) * r * pi
    return N(f"A piece of cardboard has the shape of the sector shown, with radius ${r}$ cm. Find the perimeter of the piece in centimeters, in terms of $\\pi$.", 2 * r + s,
             [(s, "straight-sides"), (r + s, "straight-sides", "Only one of the two radii was added."), (2 * r + Q(a, 360) * r * r * pi, "arc-area"), (2 * r + s / 2, "diameter-radius")],
             f"The arc is $\\frac{{{a}}}{{360}} \\cdot {2*r}\\pi = {L(s)}$. The perimeter also has two radii: ${r} + {r} + {L(s)} = {L(2*r+s)}$.",
             "Move a finger around the whole edge of the piece. Which parts do you pass?", [f"Eq(2*{r}+{r}*({a}*pi/180), {2*r}+{s})"],
             draw({"O": (0, 0), "A": on(r, 15), "B": on(r, 15 + a)}, [arc("O", r, 15, 15 + a, sector=True, fill=True, color="accent"), seg("O", "A", f"{r} cm"), seg("O", "B"), ang("O", "A", "B", f"{a}°")]))


@C.kind("figure", 2, [(5, 9, 45), (4, 8, 60), (6, 10, 90)])
def _(q, r, a):
    v = Q(a, 360) * (r * r - q * q)
    return N(f"Two circles have the same center $O$ and radii ${q}$ and ${r}$. The central angle is ${a}^\\circ$. Find the area of the shaded region in terms of $\\pi$.", v * pi,
             [(Q(a, 360) * (r - q)**2 * pi, "add-lengths", "Subtract the two areas. The difference of the radii is not the radius of a circle in this figure."), (Q(a, 360) * r * r * pi, "stops-early", "The small sector was not taken away."), ((r * r - q * q) * pi, "arith", "That is the whole ring."), (Q(a, 360) * 2 * (r - q) * pi, "arc-area")],
             f"The whole ring has area ${r*r}\\pi - {q*q}\\pi = {r*r-q*q}\\pi$. The region is $\\frac{{{a}}}{{360}} = {L(Q(a, 360))}$ of it: ${L(v*pi)}$.",
             "Take the small sector away from the large one.", [f"Eq(Rational({a},360)*pi*{r}**2-Rational({a},360)*pi*{q}**2, {v}*pi)"],
             draw({"O": (0, 0), "a": on(q, 20), "b": on(r, 20), "c": on(q, 20 + a), "d": on(r, 20 + a)}, [arc("O", r, 20, 20 + a, sector=True, fill=True, color="accent"), arc("O", q, 20, 20 + a, sector=True, fill="paper", color="accent"), circle("O", r), circle("O", q), seg("O", "b"), seg("O", "d"), ang("O", "b", "d", radius=.6)], show="O", height=200))


@C.kind("reverse", 3, [(6, 24), (4, 18), (5, 30)])
def _(s, ar):
    r = Q(2 * ar, s)
    assert s < 2 * r
    return N(f"A sector of a circle has an arc of length ${s}\\pi$ and an area of ${ar}\\pi$. Find the radius of the circle.", r,
             [(Q(ar, s), "half", "Compare $\\frac{\\theta}{360} \\cdot \\pi r^2$ with $\\frac{\\theta}{360} \\cdot 2\\pi r$ again. The quotient is $\\frac{r}{2}$, not $r$."), (2 * r, "diameter-radius"), (rt(ar), "arith", "That is the radius of a full circle with this area."), (Q(s, 2), "arith", "That is the radius of a full circle with this circumference.")],
             f"The area divided by the arc length is $\\frac{{\\pi r^2}}{{2\\pi r}} = \\frac{{r}}{{2}}$, because both have the same fraction of the circle. So $\\frac{{r}}{{2}} = \\frac{{{ar}\\pi}}{{{s}\\pi}} = {L(Q(ar, s))}$ and $r = {L(r)}$.",
             "Divide the formula for the area by the formula for the arc. The angle cancels.", [f"Eq(Rational({s},1)/(2*{r})*{r}**2, {ar})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Angles, chords and tangents", "Draw the radii to the important points. Many of these problems then become a triangle problem.",
         "Use inscribed angles, the right angle at a tangent and the distance from the center to a chord.",
         "An inscribed angle is half of its arc. A radius to a point of tangency is perpendicular to the tangent. The perpendicular from the center cuts a chord in half.")


@D.kind("figure", 2, [35, 62, 48])
def _(i):
    a0, a1 = -90 - i, -90 + i  # arc AB at the bottom, central angle 2i
    return N(f"Points $A$, $B$ and $C$ lie on the circle with center $O$, and $\\angle ACB = {i}^\\circ$. Find the measure of $\\angle OAB$ in degrees.", 90 - i,
             [(2 * i, "stops-early", "That is the central angle $AOB$."), (i, "arith", "$\\angle OAB$ and $\\angle ACB$ are not the same angle."), (180 - 2 * i, "arith", "This is the sum of two equal angles."), (Q(180 - i, 2), "inscribed-half", "The central angle is twice the inscribed angle, not equal to it.")],
             f"The central angle is $\\angle AOB = 2 \\cdot {i}^\\circ = {2*i}^\\circ$. $OA = OB$, so the other two angles of triangle $AOB$ are equal: $\\angle OAB = \\frac{{180^\\circ - {2*i}^\\circ}}{{2}} = {90-i}^\\circ$.",
             "Find the central angle $AOB$. What kind of triangle is $AOB$?", [f"Eq((180-2*{i})*Rational(1,2), {90-i})"],
             draw({"O": (0, 0), "A": on(5, a0), "B": on(5, a1), "C": on(5, 30 if i < 40 else 70)}, [circle("O", 5), seg("C", "A"), seg("C", "B"), seg("O", "A"), seg("O", "B"), seg("A", "B"), ang("C", "A", "B", f"{i}°")], show="OABC", height=210))


@D.kind("figure", 2, [(6, 8), (10, 24), (8, 15)])
def _(p, q):
    d = int(rt(p * p + q * q))
    r = Q(d, 2)
    return N(f"$AB$ is a diameter of the circle shown. $AC = {p}$ and $BC = {q}$. Find the area of the circle in terms of $\\pi$.", r * r * pi,
             [(d * d * pi, "diameter-radius"), (d * pi, "arc-area", "That is the circumference."), (Q(p * q, 2) * pi, "arith", "The area of the triangle has no $\\pi$ in it."), (r * pi, "stops-early", "The radius has to be squared.")],
             f"The angle at $C$ is half of a $180^\\circ$ arc, so it is a right angle. Then $AB = \\sqrt{{{p}^2 + {q}^2}} = {d}$, the radius is ${L(r)}$ and the area is ${L(r*r*pi)}$.",
             "What is the measure of the angle at $C$?", [f"Eq(pi*({p}**2+{q}**2)/4, {r*r}*pi)"],
             draw({"o": (0, 0), "A": (-r, 0), "B": (r, 0), "C": on(r, 180 - 2 * math.degrees(math.atan2(p, q)))}, [circle("o", r), seg("A", "B"), seg("A", "C"), seg("C", "B")], show="ABC", height=200))


@D.kind("figure", 2, [((3, 4, 5), "smallest"), ((2, 3, 4), "smallest"), ((5, 6, 7), "largest")])
def _(w, q):
    s = sum(w)
    k = (min if q == "smallest" else max)(w)
    v = Q(k * 180, s)
    a, b, c = (Q(x * 360, s) for x in w)
    st = 200
    return N(f"Points $A$, $B$ and $C$ divide a circle into three arcs whose lengths are in the ratio ${w[0]} : {w[1]} : {w[2]}$. Find the {q} angle of triangle $ABC$ in degrees.", v,
             [(2 * v, "inscribed-half"), (4 * v, "inscribed-double"), (Q((max if q == "smallest" else min)(w) * 180, s), "arith", f"That is not the {q} angle. A longer arc has a larger angle opposite it."), (60, "arith", "The three arcs are not equal, so the angles are not equal.")],
             f"The arcs have ${s}$ equal parts, and one part is $\\frac{{360^\\circ}}{{{s}}} = {L(Q(360, s))}^\\circ$. The {q} arc is ${2*v}^\\circ$, and the inscribed angle opposite it is half of that: ${v}^\\circ$.",
             "Find the arcs in degrees first. An angle of the triangle is an inscribed angle.", [f"Eq(360*{k}/({'+'.join(map(str, w))})/2, {v})"],
             draw({"o": (0, 0), "A": on(5, st), "B": on(5, st + a), "C": on(5, st + a + b)}, [circle("o", 5), seg("A", "B"), seg("B", "C"), seg("C", "A")], show="ABC"))


@D.kind("figure", 2, [(5, 12), (8, 15), (20, 21)])
def _(r, t):
    h = int(rt(r * r + t * t))
    th = math.degrees(math.atan2(t, r))
    return N(f"$PT$ is tangent to the circle with center $O$ at $T$. The radius is ${r}$ and $PT = {t}$. Find the shortest distance from $P$ to the circle.", h - r,
             [(h, "stops-early", "That is the distance from $P$ to the center."), (t, "arith", "$PT$ is not the shortest path from $P$ to the circle."), (t - r, "add-lengths"), (h - 2 * r if h > 2 * r else h + r, "diameter-radius" if h > 2 * r else "arith", *(() if h > 2 * r else ("That is the longest distance from $P$ to the circle.",)))],
             f"The radius $OT$ is perpendicular to the tangent, so $OP = \\sqrt{{{r}^2 + {t}^2}} = {h}$. The nearest point of the circle is on segment $OP$, so the distance is ${h} - {r} = {h-r}$.",
             "Draw $OT$ and $OP$. Where is the right angle?", [f"Eq(sqrt({r}**2+{t}**2)-{r}, {h-r})"],
             draw({"O": (0, 0), "P": (h, 0), "T": on(r, th)}, [circle("O", r), seg("O", "T", str(r)), seg("P", "T", str(t)), seg("O", "P", dashed=True)], show="OPT"))


@D.kind("figure", 3, [(50, 18), (40, 9), (36, 10)])
def _(p, r):
    c = 180 - p
    v = Q(c, 180) * r
    d = r / math.sin(math.radians(p / 2))
    return N(f"$PA$ and $PB$ are tangent to the circle with center $O$ at $A$ and $B$. The radius is ${r}$ and $\\angle APB = {p}^\\circ$. Find the length of the shorter arc $AB$ in terms of $\\pi$.", v * pi,
             [(Q(p, 180) * r * pi, "arith", "The angle at $P$ is not the central angle."), (Q(2 * p, 180) * r * pi, "inscribed-double", "$P$ is not on the circle, so the angle at $P$ is not an inscribed angle."), ((2 * r - v) * pi, "rest", "That is the longer arc."), (v * pi / 2, "half")],
             f"The angles at $A$ and $B$ in quadrilateral $OAPB$ are right angles, so $\\angle AOB = 360^\\circ - 90^\\circ - 90^\\circ - {p}^\\circ = {c}^\\circ$. The arc is $\\frac{{{c}}}{{360}} \\cdot {2*r}\\pi = {L(v*pi)}$.",
             "Draw the radii to $A$ and $B$. What are the four angles of quadrilateral $OAPB$?", [f"Eq({r}*(pi-{p}*pi/180), {v}*pi)"],
             draw({"O": (0, 0), "P": (d, 0), "A": on(r, c / 2), "B": on(r, -c / 2)}, [circle("O", r), seg("P", "A"), seg("P", "B"), seg("O", "A", dashed=True), seg("O", "B", dashed=True), ang("P", "A", "B", f"{p}°")], show="OPAB"))


@D.kind("figure", 2, [(16, 6), (24, 5), (30, 8)])
def _(ch, d):
    r = int(rt((ch // 2)**2 + d * d))
    h = ch // 2
    y = d
    return N(f"A chord of a circle is ${ch}$ cm long. It is ${d}$ cm from the center $O$, measured along the perpendicular shown. Find the circumference of the circle in centimeters, in terms of $\\pi$.", 2 * r * pi,
             [(r * pi, "diameter-radius"), (r * r * pi, "arc-area", "That is the area."), (2 * rt(ch * ch + d * d) * pi, "arith", "The perpendicular from the center cuts the chord in half. Use half of the chord."), ((h + d) * 2 * pi, "add-lengths")],
             f"The perpendicular cuts the chord in half, so the radius is the hypotenuse of a triangle with legs ${h}$ and ${d}$: $r = \\sqrt{{{h}^2 + {d}^2}} = {r}$. The circumference is ${2*r}\\pi$.",
             "Draw a radius to one end of the chord.", [f"Eq(2*pi*sqrt((Rational({ch},2))**2+{d}**2), {2*r}*pi)"],
             draw({"O": (0, 0), "a": (-h, -y), "b": (h, -y), "m": (0, -y)}, [circle("O", r), seg("a", "m"), seg("m", "b"), seg("O", "m", str(d)), ang("m", "b", "O", right=True)], show="O"))


@D.kind("recall", 3, [("as long as the radius of the circle", 60), ("$\\sqrt{2}$ times as long as the radius of the circle", 90), ("$\\sqrt{3}$ times as long as the radius of the circle", 120)])
def _(t, c):
    v = c // 2
    ex = {60: "Triangle $AOB$ has three equal sides, so the central angle $AOB$ is $60^\\circ$.", 90: "In triangle $AOB$, $r^2 + r^2 = (r\\sqrt{2})^2$, so the central angle $AOB$ is $90^\\circ$.", 120: "Half of the chord is $\\frac{\\sqrt{3}}{2}r$, so half of the central angle is $60^\\circ$ and the central angle $AOB$ is $120^\\circ$."}[c]
    return N(f"Chord $AB$ of a circle with center $O$ is {t}. Point $C$ is on the longer arc $AB$. Find the measure of $\\angle ACB$ in degrees.", v,
             [(c, "inscribed-half"), (180 - v, "wrong-arc"), *([(2 * c, "inscribed-double")] if c < 120 else []), (Q(180 - c, 2), "stops-early", "That is an angle of triangle $AOB$ at $A$ or $B$."), (90, "arith", "This would need a chord that is a diameter.")],
             ex + f" $\\angle ACB$ is inscribed in the circle on the same arc, so it is ${v}^\\circ$.", "Draw the radii $OA$ and $OB$ and find the angle at $O$ first.", [f"Eq(2*sin({v}*pi/180), {dict([(60, '1'), (90, 'sqrt(2)'), (120, 'sqrt(3)')])[c]})"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Radians", "In radians the arc is just the radius times the angle. Check which unit the problem uses.",
          "Convert between degrees and radians and use radians for arcs and sectors.",
          "$180^\\circ = \\pi$ radians, $s = r\\theta$ and area $= \\frac{1}{2}r^2\\theta$, with $\\theta$ in radians.")


@EE.kind("direct", 1, [(Q(1, 6), Q(3, 4)), (Q(1, 5), Q(5, 6)), (Q(2, 9), Q(11, 12))])
def _(a, b):
    v = (b - a) * 180
    return N(f"An angle increases from ${L(a*pi)}$ radians to ${L(b*pi)}$ radians. By how many degrees does it increase?", v,
             [(b * 180, "stops-early", "That is the final angle in degrees."), ((a + b) * 180, "arith", "The two angles were added."), (2 * v, "conversion"), (v / 2, "conversion")],
             f"${L(b*pi)} - {L(a*pi)} = {L((b-a)*pi)}$ radians. Multiply by $\\frac{{180}}{{\\pi}}$: ${L(b-a)} \\cdot 180 = {v}$ degrees.",
             "Replace $\\pi$ by $180^\\circ$.", [f"Eq(({b}*pi-{a}*pi)*180/pi, {v})"])


@EE.kind("explain", 2, [(Q(3, 4), "0.75"), (Q(5, 4), "1.25"), (Q(2, 5), "0.4")])
def _(q, t):
    f = lambda v: f"${float(v):g}$"
    v = 2 * q
    return N(f"An arc of a circle is ${t}$ times as long as the diameter of the circle. Find its central angle in radians, as a decimal.", v,
             [(q, "diameter-radius"), (q * 180, "conversion"), (q / 2, "diameter-radius", "The diameter is twice the radius, not half of it."), (4 * q, "double")],
             f"The diameter is $2r$, so the arc is $s = {t} \\cdot 2r = {float(v):g}r$. Since $s = r\\theta$, the angle is $\\theta = {float(v):g}$ radians for every circle.",
             "Write the arc in terms of the radius $r$ and use $s = r\\theta$.", [f"Eq({S(q)}*(2*r)/r, {S(v)})"], f=f)


@EE.kind("reverse", 2, [(Q("1.5"), 27), (Q("0.8"), 40), (Q("2.5"), 80)])
def _(t, ar):
    r = int(rt(2 * ar / t))
    T = f"{float(t):g}"
    st = 20
    return N(f"The shaded sector has an area of ${ar}$ square meters. Its central angle is ${T}$ radians. Find the radius in meters.", r,
             [(r * r, "no-root"), (rt(ar / t), "arith", "The factor $\\frac{1}{2}$ in the area was forgotten."), (Q(ar) / t, "arc-area", "This uses the formula for an arc, $s = r\\theta$."), (2 * r, "diameter-radius")],
             f"$\\frac{{1}}{{2}}r^2 \\cdot {T} = {ar}$, so $r^2 = {r*r}$ and $r = {r}$ meters.",
             "Use the area formula for an angle in radians.", [f"Eq({r}**2*{S(t)}/2, {ar})"],
             draw({"o": (0, 0), "a": on(5, st), "b": on(5, st + math.degrees(t))}, [arc("o", 5, st, st + math.degrees(t), sector=True, fill=True, color="accent"), circle("o", 5), seg("o", "a"), seg("o", "b"), ang("o", "a", "b", T)]))


@EE.kind("figure", 3, [(8, 60, "(4,\\ 4\\sqrt{3})"), (6, 135, "(-3\\sqrt{2},\\ 3\\sqrt{2})"), (12, 150, "(-6\\sqrt{3},\\ 6)")])
def _(r, a, p):
    v = Q(a, 180) * r
    st = 2 if r < 12 else 3
    m_ = r + st
    return N(f"The circle has center $(0,\\ 0)$ and radius ${r}$. Point $A$ is $({r},\\ 0)$ and point $P$ is ${p}$. Find the length of the shorter arc $AP$ in terms of $\\pi$.", v * pi,
             [(2 * r * pi - v * pi, "rest", "That is the longer arc."), (Q(180 - a, 180) * r * pi if a != 90 else r * pi, "arith", "The angle was measured from the wrong side of the $x$-axis."), (Q(a, 180) * pi, "stops-early", "That is the angle in radians. The radius is not $1$."), (Q(90 - a if a < 90 else a - 90, 180) * r * pi, "arith", "The angle was measured from the $y$-axis.")],
             f"The coordinates of $P$ make a special right triangle with the $x$-axis, and the angle $AOP$ is ${a}^\\circ = {L(Q(a, 180)*pi)}$ radians. The arc is ${r} \\cdot {L(Q(a, 180)*pi)} = {L(v*pi)}$.",
             "Draw a perpendicular from $P$ to the $x$-axis. What kind of triangle do you get?", [f"Eq({r}*{r}*cos({v}*pi/{r}), {r}*({r}*cos({a}*pi/180)))", f"Eq(simplify(sqrt(({r}*cos({a}*pi/180))**2 + ({r}*sin({a}*pi/180))**2)*{a}*pi/180), {v}*pi)", "Eq(simplify(atan2(%s, %s)), %s*pi/180)" % ({60: ("4*sqrt(3)", "4"), 135: ("3*sqrt(2)", "-3*sqrt(2)"), 150: ("6", "-6*sqrt(3)")}[a] + (a,))],
             plane(x=(-m_, m_), y=(-m_, m_), xStep=st, yStep=st, paths=[cp(0, 0, r), [(0, 0), on(r, a)]], points=[(r, 0, "A"), (*[round(z, 4) for z in on(r, a)], "P")]))


# ---------------------------------------------------------------- F
FF = Part("F", 2, "Circles in real situations", "Decide what the length in the story is: a radius, an arc, a chord or a circumference.",
          "Model wheels, gears, sprinklers and ranges with circles.",
          "A wheel that rolls or a gear that turns moves along an arc: $s = r\\theta$ with $\\theta$ in radians.")


@FF.kind("modelling", 2, [(14, 49, "inches"), (30, 75, "centimeters"), (35, 84, "centimeters")])
def _(r, s, u):
    f = lambda v: f"${float(v):g}$"
    v = Q(s, r)
    return N(f"A wheel with a radius of ${r}$ {u} rolls ${s}$ {u} along a straight road without slipping. Through how many radians does the wheel turn?", v,
             [(v / 2, "diameter-radius"), (rd(float(v) / (2 * math.pi), 2), "stops-early", "That is the number of full turns, rounded."), (v * 2, "double"), (rd(float(v) * 180 / math.pi), "conversion", "That is the angle in degrees.")],
             f"The distance on the road equals the arc that touches it, so $s = r\\theta$ gives ${s} = {r}\\theta$ and $\\theta = {float(v):g}$ radians.",
             "Which arc of the wheel touches the road?", [f"Eq({r}*{S(v)}, {s})"], f=f)


@FF.kind("figure", 2, [(6, 16, 240), (10, 25, 150), (9, 12, 120)])
def _(a, b, t):
    v = Q(a * t, b)
    return N(f"Two gears with centers $A$ and $B$ touch, so equal arcs pass the point where they meet. Their radii are ${a}$ cm and ${b}$ cm. The small gear turns through ${t}^\\circ$. Through how many degrees does the large gear turn?", v,
             [(Q(b * t, a), "flipped", "The large gear turns through a smaller angle than the small one."), (t, "arith", "The arcs are equal, not the angles."), (t - (b - a) if t - (b - a) > 0 else t, "arith", "The angles are not related by a difference."), (v / 2, "half")],
             f"Equal arcs mean ${a} \\cdot {t} = {b} \\cdot \\theta$, because the factor $\\frac{{2\\pi}}{{360}}$ is on both sides. So $\\theta = \\frac{{{a*t}}}{{{b}}} = {v}$ degrees.",
             "Write the arc for each gear and set them equal.", [f"Eq({a}*{t}*pi/180, {b}*{v}*pi/180)"],
             draw({"A": (0, 0), "B": (a + b, 0), "a": on(a, 90), "b": on(b, 90, (a + b, 0))}, [circle("A", a), circle("B", b), seg("A", "a"), seg("B", "b")], show="AB"))


@FF.kind("compare", 3, [(2, "twice as long", Q(1, 2), "half as large"), (3, "three times as long", Q(1, 3), "one third as large"), (Q(3, 2), "$1.5$ times as long", Q(2, 3), "$\\frac{2}{3}$ as large")])
def _(k, kt, a, at):
    v = k * k * a
    return N(f"A sprinkler waters a sector of a circle. It is changed so that the radius is {kt} and the central angle is {at}. The new area is how many times the old area?", v,
             [(1, "arith", "The two changes do not cancel. The radius is squared in the area."), (k * k, "stops-early", "The change of the angle was left out."), (k * k * k, "arith", "The angle becomes smaller, so its factor is less than $1$."), (k * a * a, "arith", "The radius is squared in the area, not the angle.")],
             f"The area is $\\frac{{\\theta}}{{360}} \\cdot \\pi r^2$. The factor from the radius is ${L(k) if Q(k).q == 1 else f"({L(k)})"}^2 = {L(k*k)}$ and the factor from the angle is ${L(a)}$. Together ${L(k*k)} \\cdot {L(a)} = {L(v)}$.",
             "Which of the two quantities is squared in the formula for the area?", [f"Eq(simplify((t*{S(a)})/360*pi*(r*{S(k)})**2/(t/360*pi*r**2)), {S(v)})"])


@FF.kind("modelling", 3, [(3, 5, 13), (-2, 6, 10), (4, -8, 17)])
def _(h, k, r):
    d = int(rt(r * r - k * k))
    return N(f"On a map with units of $1$ km, a radio mast stands at ${pt(h, k)}$ and its signal reaches ${r}$ km in every direction. A straight road runs along the $x$-axis. How many kilometers of the road receive the signal?", 2 * d,
             [(d, "half", "The signal reaches the road on both sides of the nearest point."), (2 * r, "stops-early", "That is the diameter. The road does not pass through the mast."), (2 * (r - abs(k)), "add-lengths"), (d + abs(h), "arith", "The position of the $y$-axis does not matter.")],
             f"The boundary is ${ci(h, k, r*r)}$. With $y = 0$: ${bx(h)} = {r*r} - {k*k} = {d*d}$, so the ends are ${d}$ km to each side of $x = {h}$. The length is $2 \\cdot {d} = {2*d}$ km.",
             "Write the equation of the boundary of the signal and find where it crosses the $x$-axis.", [f"Eq(2*sqrt({r}**2-({k})**2), {2*d})", f"Eq(({h+d}-({h}))**2+(0-({k}))**2, {r}**2)"])


@FF.kind("reverse", 2, [(15, 10), (12, 14), (8, 12)])
def _(r, s):
    v = Q(s * 60, 2 * r)
    return N(f"The minute hand of a wall clock is ${r}$ cm long. How many minutes does its tip need to move along an arc of ${s}\\pi$ cm?", v,
             [(2 * v, "diameter-radius"), (v / 2, "half"), (6 * v, "stops-early", "That is the angle in degrees."), (60 - v, "rest")],
             f"In $60$ minutes the tip moves along the whole circumference, ${2*r}\\pi$ cm. The arc is $\\frac{{{s}}}{{{2*r}}} = {L(Q(s, 2*r))}$ of it, so the time is ${L(Q(s, 2*r))} \\cdot 60 = {v}$ minutes.",
             "How far does the tip move in one hour?", [f"Eq({v}*Rational(1,60)*2*pi*{r}, {s}*pi)"])


@FF.kind("figure", 3, [("1.2",), ("1.5",), ("0.8",)])
def _(w):
    q = Q(w)
    v = 2 * q
    f = lambda z: f"${L(z) if Q(z).q == 1 else f'{float(z):g}'}\\pi$"
    X0, r, R = 4, 2, 2.6
    P0 = {"a": (-X0, r), "b": (X0, r), "c": (X0, -r), "d": (-X0, -r), "e": (-X0, R), "f": (X0, R), "g": (X0, -R), "h": (-X0, -R), "m": (-X0, 0), "n": (X0, 0)}
    return N(f"A running track has two equal straight parts and two half circles. Ana runs along the inner edge. Bolor runs along the outer line, everywhere ${w}$ m farther out. The figure is not drawn to scale. How many meters longer is one lap for Bolor, in terms of $\\pi$?", v,
             [(q, "half"), (2 * v, "double"), (q * q, "arc-area"), (v / 4, "arith")],
             f"The straight parts are equal. The two half circles make one full circle, with radius $r$ for Ana and $r + {w}$ for Bolor. The difference is $2\\pi(r + {w}) - 2\\pi r = {float(v):g}\\pi$ m. The size of the track does not matter.",
             "Call the inner radius $r$. What do the two half circles make together?", [f"Eq(expand(2*pi*(r+{S(q)})-2*pi*r), {S(v)}*pi)"],
             draw(P0, [seg("a", "b"), seg("c", "d"), arc("m", r, 90, 270), arc("n", r, -90, 90), seg("e", "f", color="accent"), seg("g", "h", color="accent"), arc("m", R, 90, 270, color="accent"), arc("n", R, -90, 90, color="accent")]), f=f)


# ---------------------------------------------------------------- G
G = Part("G", 2, "Repair the reasoning", "Find the step that is not true, then give the correct value.",
         "Recognize common mistakes with circles and correct them.",
         "Check a result against a drawing or a point that you know is on the circle.")


@G.kind("find-the-mistake", 2, [(4, -3, 11, "Ana"), (-5, 2, 20, "Tuguldur"), (1, 6, 27, "Omar")])
def _(h, k, n, nm):
    r2 = n + h * h + k * k
    r = int(rt(r2))
    assert r * r == r2
    return N(f"{nm} rewrites ${gen(h, k, n)}$ as ${ci(h, k, n)}$ and says that the radius is ${L(rt(n))}$. Find the correct radius.", r,
             [(rt(n), "not-balanced", "This repeats the mistake. The numbers added on the left have to be added on the right."), (r2, "no-root"), (rt(n + abs(h) + abs(k)), "not-squared"), (2 * r, "diameter-radius")],
             f"The numbers ${h*h}$ and ${k*k}$ were added on the left only. The right side must be ${n} + {h*h} + {k*k} = {r2}$, so the radius is ${r}$.",
             "Expand the new equation and compare it with the first one.", [f"Eq(expand((x-({h}))**2+(y-({k}))**2-{r}**2), x**2+y**2-({2*h})*x-({2*k})*y-{n})"])


@G.kind("find-the-mistake", 2, [(9, 40), (12, 75), (8, 135)])
def _(r, a):
    v = Q(a, 180) * r
    return N(f"A circle has radius ${r}$ cm, and an arc has a central angle of ${a}^\\circ$. Yuna uses $s = r\\theta$ and writes $s = {r} \\cdot {a} = {r*a}$ cm. Find the correct length in centimeters, in terms of $\\pi$.", v * pi,
             [(r * a * pi, "degrees"), (Q(a, 360) * r * r * pi, "arc-area"), (v * pi / 2, "half"), (2 * v * pi, "double")],
             f"${a}^\\circ = {a} \\cdot \\frac{{\\pi}}{{180}} = {L(Q(a, 180)*pi)}$ radians, so $s = {r} \\cdot {L(Q(a, 180)*pi)} = {L(v*pi)}$ cm. The whole circumference is only ${2*r}\\pi$ cm, about ${rd(2*math.pi*r, 0)}$ cm, so ${r*a}$ cm is impossible.",
             "In which unit must the angle be in $s = r\\theta$?", [f"Eq(Rational({a},360)*2*pi*{r}, {v}*pi)"])


@G.kind("find-the-mistake", 3, [(100, 105), (130, 80), (84, 95)])
def _(c, at):
    a0 = 90 - c / 2
    return N(f"In the figure $O$ is the center and $\\angle AOB = {c}^\\circ$. Leila says that $\\angle ACB = {c//2}^\\circ$, because an inscribed angle is half of the central angle. Find the correct measure of $\\angle ACB$ in degrees.", 180 - c // 2,
             [(c // 2, "wrong-arc", "This repeats the mistake. $\\angle ACB$ is opposite the longer arc $AB$."), (180 - c, "arith", "The angles $AOB$ and $ACB$ do not add up to $180^\\circ$."), (360 - c, "inscribed-half", "That is the longer arc. The angle is half of it."), (c, "inscribed-half", "$C$ is on the circle, not at the center.")],
             f"$C$ is on the shorter arc, so $\\angle ACB$ is opposite the longer arc $AB$, which is $360^\\circ - {c}^\\circ = {360-c}^\\circ$. Half of it is ${180-c//2}^\\circ$.",
             "Look at the opening of the angle at $C$. Which arc is opposite it?", [f"Eq((360-{c})*Rational(1,2), {180-c//2})"],
             draw({"O": (0, 0), "A": on(5, a0 + c), "B": on(5, a0), "C": on(5, at)}, [circle("O", 5), seg("O", "A"), seg("O", "B"), seg("A", "C"), seg("C", "B"), ang("O", "A", "B", f"{c}°")], show="OABC", height=200))


@G.kind("explain", 2, [("Two arcs with central angles of $80^\\circ$ have the same length.", "Sometimes", "Only when both angles are inscribed", "Make two quick drawings with circles of different sizes.", "The arcs have the same length when the radii are equal. In a larger circle the arc is longer."),
                       ("A line through the center of a circle meets the circle at exactly two points.", "Always", "Only when the line is horizontal", "Draw a circle and several lines through its center. Count the common points.", "On each side of the center the line has one point at the distance $r$ from the center. They are the ends of a diameter."),
                       ("A line that touches a circle at exactly one point passes through the center of the circle.", "Never", "Only when the circle is small", "Draw such a line and the radius to the common point. What angle do they make?", "Such a line is perpendicular to the radius at that point, so its distance from the center is $r$, not $0$.")])
def _(s, a, extra, hint, why):
    return E(f"Is this statement true always, sometimes or never? “{s}” Answer with one word.", a, [(w, "example") for w in ("Always", "Sometimes", "Never") if w != a] + [(extra, "example")], why, hint, None)


# ---------------------------------------------------------------- H
H = Part("H", 3, "Circles, lines and unknown constants", "Turn the condition into a statement about the radius.",
         "Use tangent lines, common points and touching circles to find equations and constants.",
         "A line touches a circle when its distance from the center equals the radius.")


@H.kind("figure", 3, [((1, 2), (4, 6)), ((0, 3), (2, -1)), ((-3, 1), (1, 3))])
def _(c, p):
    mr = Q(p[1] - c[1], p[0] - c[0])
    mt = -1 / mr
    b = p[1] - mt * p[0]
    r2 = (p[0] - c[0])**2 + (p[1] - c[1])**2
    e = lambda q, z: f"$y = {lin(q, z)}$"
    r = float(rt(r2))
    x = (math.floor(c[0] - r) - 1, math.ceil(c[0] + r) + 1)
    y = (math.floor(c[1] - r) - 1, math.ceil(c[1] + r) + 1)
    return E(f"A circle has center $C{pt(*c)}$ and passes through $P{pt(*p)}$. Write the equation of the line tangent to the circle at $P$, in the form $y = mx + b$.", e(mt, b),
             [(e(mr, p[1] - mr * p[0]), "arith", "That is the line through $C$ and $P$. The tangent is perpendicular to it."), (e(1 / mr, p[1] - p[0] / mr), "arith", "The slope needs the opposite sign as well as the reciprocal."), (e(-mr, p[1] + mr * p[0]), "arith", "Perpendicular slopes are negative reciprocals. The reciprocal was not taken."), (e(mt, p[1]), "arith", f"The line must pass through $P$, so $b$ is not simply ${p[1]}$.")],
             f"The radius $CP$ has slope ${L(mr)}$, so the tangent has slope ${L(mt)}$. Through $P$: ${p[1]} = {L(mt)} \\cdot {p[0] if p[0] >= 0 else f'({p[0]})'} + b$ gives $b = {L(b)}$. The line is {e(mt, b)}.",
             "What angle does the tangent make with the radius $CP$?", [f"Eq(discriminant(expand((x-({c[0]}))**2+({mt}*x+({b})-({c[1]}))**2-{r2}), x), 0)", f"Eq({mt}*({p[0]})+({b}), {p[1]})"],
             plane(x=x, y=y, paths=[cp(*c, r), [c, p]], points=[(*c, "C"), (*p, "P")]))


@H.kind("explain", 3, [(2, -1, 11), (-3, 4, -9), (1, 5, 10)])
def _(h, k, n):
    r2 = n + h * h + k * k
    r = int(rt(r2))
    assert r * r == r2
    t = lambda a, b: f"${a},\\ {b}$"
    return E(f"The line $y = k$ has exactly one point in common with the circle ${gen(h, k, n)}$. Find both possible values of $k$. Write the smaller one first.", t(k - r, k + r),
             [(t(h - r, h + r), "swap-xy"), (t(-k - r, -k + r), "center-sign"), (t(-r, r), "stops-early", "That is measured from the center. The center is not on the $x$-axis."), (f"${k + r}$", "one-of-two")],
             f"${ci(h, k, r2)}$, so the center is ${pt(h, k)}$ and $r = {r}$. A horizontal line touches the circle at its highest or lowest point: $k = {k} \\pm {r}$, so $k = {k-r}$ or $k = {k+r}$.",
             "Where can a horizontal line touch a circle?", [f"Eq(discriminant(x**2+({v})**2-({2*h})*x-({2*k})*({v})-({n}), x), 0)" for v in (k - r, k + r)])


@H.kind("multi-step", 3, [8, 18, 50])
def _(r2):
    b = int(rt(2 * r2))
    return N(f"The line $y = x + b$, where $b > 0$, is tangent to the circle $x^2 + y^2 = {r2}$. Find $b$.", b,
             [(rt(r2), "stops-early", "That is the radius. The line does not touch the circle on the $y$-axis."), (2 * r2, "no-root", "That is $b^2$. The square root still has to be taken."), (r2, "r-not-squared", "That is $r^2$, not $b$."), (rt(r2) / rt(2), "arith")],
             f"Substitute: $x^2 + (x + b)^2 = {r2}$, so $2x^2 + 2bx + b^2 - {r2} = 0$. One common point means the discriminant is zero: $4b^2 - 8(b^2 - {r2}) = 0$. Then $b^2 = {2*r2}$ and $b = {b}$.",
             "Put $y = x + b$ into the equation of the circle. When does a quadratic equation have one solution?", [f"Eq(discriminant(expand(x**2+(x+{b})**2-{r2}), x), 0)"])


@H.kind("explain", 3, [((1, 2), (7, 10), 4), ((-2, 1), (3, 13), 5), ((0, -3), (4, 0), 2)])
def _(a, b, r):
    d = int(rt((a[0] - b[0])**2 + (a[1] - b[1])**2))
    t = lambda u, v: f"${u},\\ {v}$"
    return E(f"A circle has center ${pt(*a)}$ and radius ${r}$. A second circle with center ${pt(*b)}$ has exactly one point in common with it. Find both possible radii of the second circle. Write the smaller one first.", t(d - r, d + r),
             [(f"${d - r}$", "one-of-two"), (t(d, d + r), "stops-early", f"${d}$ is the distance between the centers."), (t(d - 2 * r, d + 2 * r) if d > 2 * r else t(d + r, d + 2 * r), "diameter-radius"), (t(r, d - r), "arith", "The second circle does not have the radius of the first one here.")],
             f"The distance between the centers is ${d}$. If the circles touch from outside, the radii add up to ${d}$ and the second one is ${d} - {r} = {d-r}$. If the first circle is inside the second and touches it, the radius is ${d} + {r} = {d+r}$.",
             "Draw the first circle. The second one can touch it from outside or can go around it.", [f"Eq(sqrt(({a[0]}-({b[0]}))**2+({a[1]}-({b[1]}))**2)-{r}, {d-r})", f"Eq(sqrt(({a[0]}-({b[0]}))**2+({a[1]}-({b[1]}))**2)+{r}, {d+r})"])


@H.kind("reverse", 3, [(3, -4, "x"), (-5, 2, "y"), (6, 7, "x")])
def _(h, k, ax):
    v = h * h if ax == "x" else k * k
    r = abs(k) if ax == "x" else abs(h)
    return N(f"The circle ${gen(h, k, 0, c='c')}$ is tangent to the ${ax}$-axis. Find the value of $c$.", v,
             [(r * r, "swap-xy", "This makes the circle touch the other axis."), (h * h + k * k, "end-value"), (h * h + k * k - r, "r-not-squared"), (-v, "arith", "Move $c$ to the right side with the correct sign.")],
             f"The center is ${pt(h, k)}$ and $r^2 = {h*h} + {k*k} - c$. Touching the ${ax}$-axis means $r = {r}$, the distance from the center to that axis. So ${h*h+k*k} - c = {r*r}$ and $c = {v}$.",
             f"How far is the center from the ${ax}$-axis?", [f"Eq(discriminant({'t**2-(%d)*t' % (2*h if ax == 'x' else 2*k)}+{v}, t), 0)"])


@H.kind("figure", 3, [(6, 60), (4, 90), (6, 120)])
def _(r, a):
    s, t = Q(a, 360) * r * r * pi, sp.Rational(1, 2) * r * r * sp.sin(pi * a / 180)
    st = 90 - a / 2
    tx = {60: f"an equilateral triangle with side ${r}$", 90: f"a right triangle with legs ${r}$ and ${r}$", 120: f"isosceles with base ${L(r*rt(3))}$ and height ${r//2}$"}[a]
    return N(f"In the circle with center $O$ the radius is ${r}$ and $\\angle AOB = {a}^\\circ$. Find the exact area of the shaded region between chord $AB$ and the arc.", s - t,
             [(s, "stops-early", "That is the whole sector. The triangle has to be taken away."), (s + t, "arith", "The triangle has to be subtracted, not added."), (s - 2 * t, "arith", "The factor $\\frac{1}{2}$ in the area of the triangle was forgotten."), (Q(a, 180) * r * pi - t, "arc-area")],
             f"The sector has area $\\frac{{{a}}}{{360}} \\cdot {r*r}\\pi = {L(s)}$. Triangle $AOB$ is {tx}, so its area is ${L(t)}$. The shaded area is ${L(s-t)}$.",
             "Which two areas can you subtract to get the shaded one?", [f"Eq(simplify({r}**2*({a}*pi/180)/2 - {r}**2*sin({a}*pi/180)/2 - ({s-t})), 0)"],
             draw({"O": (0, 0), "A": on(r, st + a), "B": on(r, st)}, [arc("O", r, st, st + a, sector=True, fill=True, color="accent"), polygon("O", "A", "B", fill="paper"), circle("O", r), ang("O", "A", "B", right=True) if a == 90 else ang("O", "A", "B", f"{a}°")], show="OAB", height=200))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Each problem has a short solution. Mark the radii before you calculate.",
         "Combine the ideas of this unit in problems with several steps.",
         "Join the centers, draw radii to the points of tangency, and look for a right triangle.")


@X.kind("figure", 4, [(1, 2), (3, 9), (6, 15)])
def _(p, q):
    x = Q(p * (p + q), q - p)
    u, v, w = p + q, p + x, q + x
    assert u * u + v * v == w * w
    return N(f"Three circles with centers $A$, $B$ and $C$ touch each other from outside, as shown. The circles around $A$ and $B$ have radii ${p}$ and ${q}$, and $\\angle BAC = 90^\\circ$. Find the radius of the circle around $C$.", x,
             [(rt(p * p + q * q), "arith", "The sides of the triangle are sums of two radii."), (p + q, "add-lengths") if p + q != x else (w, "stops-early", "That is the side $BC$."), (v, "stops-early", "That is the side $AC$."), (w, "stops-early", "That is the side $BC$."), (Q(u * u, 2 * q), "arith")],
             f"The sides are sums of radii: $AB = {u}$, $AC = {p} + x$, $BC = {q} + x$. The right angle is at $A$, so ${u*u} + ({p} + x)^2 = ({q} + x)^2$. The $x^2$ terms cancel: ${u*u + p*p} + {2*p}x = {q*q} + {2*q}x$ and $x = {x}$.",
             "Join the centers. How long is each side of the triangle in terms of radii?", [f"Eq(({p}+{q})**2+({p}+{x})**2, ({q}+{x})**2)"],
             draw({"A": (0, 0), "B": (0, u), "C": (v, 0)}, [circle("A", p), circle("B", q), circle("C", x), seg("A", "B"), seg("A", "C"), seg("B", "C"), ang("A", "B", "C", right=True)], show="ABC", height=220))


@X.kind("figure", 4, [(8, 15), (5, 12), (20, 21)])
def _(a, b):
    c = int(rt(a * a + b * b))
    r = Q(a + b - c, 2)
    return N(f"A circle inside a right triangle touches all three sides. The legs of the triangle are ${a}$ and ${b}$. Find the radius of the circle.", r,
             [(2 * r, "diameter-radius"), (Q(a, 2), "arith", "The center is not halfway up the shorter leg."), (Q(c, 2), "arith", "That is the radius of the circle through the three corners."), (Q(a * b, a + b), "arith", "That is the side of the largest square in the right angle, not a radius.")],
             f"The hypotenuse is $\\sqrt{{{a}^2 + {b}^2}} = {c}$. The radii to the legs make a square with side $r$, so the other parts of the legs are ${a} - r$ and ${b} - r$. Tangents from one corner are equal, so $({a} - r) + ({b} - r) = {c}$ and $r = {r}$.",
             "From a corner, the two distances to the points where the circle touches are equal.", [f"Eq({r}*({a}+{b}+sqrt({a}**2+{b}**2))/2, Rational({a}*{b},2))"],
             draw({"o": (0, 0), "a": (b, 0), "b": (0, a), "c": (r, r)}, [seg("o", "a", str(b)), seg("o", "b", str(a)), seg("a", "b"), ang("o", "a", "b", right=True), circle("c", r, color="accent")], show=()))


@X.kind("multi-step", 4, [(2, 8), (1, 9), (2, 18)])
def _(p, q):
    h, d = Q(p + q, 2), Q(q - p, 2)
    k = int(rt(h * h - d * d))
    assert k * k == p * q
    return E(f"A circle with its center in the first quadrant touches the $y$-axis and crosses the $x$-axis at $x = {p}$ and $x = {q}$. Write its equation in the form $(x - h)^2 + (y - k)^2 = r^2$.", f"${ci(h, k, h*h)}$",
             eqs(h, k, h, [((h, 0, d * d), "arith", "This circle crosses the $x$-axis at the right points, but it does not touch the $y$-axis."), ((-h, -k, h * h), "center-sign"), ((h, k, k * k), "arith", "This circle touches the $x$-axis. It has to touch the $y$-axis."), ((h, h, h * h), "arith", "This circle touches both axes.")]),
             f"The center is halfway between the two points, so $h = {h}$. It touches the $y$-axis, so $r = {h}$. Half of the chord is ${d}$, and $k^2 = {h}^2 - {d}^2 = {k*k}$, so $k = {k}$. The equation is ${ci(h, k, h*h)}$.",
             "Where is the center, seen from left to right? What does touching the $y$-axis tell you about $r$?", [f"Eq(({v}-{h})**2+(0-{k})**2, {h}**2)" for v in (p, q)])


@X.kind("explain", 5, [(6, 8, 3), (5, 12, 4), (-8, 15, 3)])
def _(h, k, r):
    d = int(rt(h * h + k * k))
    n = r * r - h * h - k * k
    return N(f"The point $(x,\\ y)$ lies on the circle ${gen(h, k, n)}$. Find the greatest possible value of $x^2 + y^2$.", (d + r)**2,
             [(d + r, "stops-early", "That is the greatest distance from the origin. The question asks for its square."), (d * d, "arith", "That is the value at the center, which is not on the circle."), (d * d + r * r, "add-lengths", "Add the two distances first, then square."), ((d - r)**2, "arith", "That is the least value.")],
             f"$x^2 + y^2$ is the square of the distance from the origin. The circle has center ${pt(h, k)}$ and radius ${r}$, and the center is ${d}$ units from the origin. The farthest point is ${d} + {r} = {d+r}$ units away, so the greatest value is ${d+r}^2 = {(d+r)**2}$.",
             "What does $x^2 + y^2$ mean for the point $(x,\\ y)$ on a graph?", [f"Eq((sqrt(({h})**2+({k})**2)+sqrt({n}+({h})**2+({k})**2))**2, {(d+r)**2})"])


PARTS = [A, B, C, D, EE, FF, G, H, X]
