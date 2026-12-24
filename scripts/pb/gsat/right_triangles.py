# -*- coding: utf-8 -*-
"""SAT Math · Right triangles and trigonometry.

Skill: find sides and angles of right triangles with the Pythagorean theorem,
the two special triangles and the three ratios, and use the fact that a ratio
belongs to the angle, not to the size of the triangle.
What goes wrong: a leg put in the place of the hypotenuse, the root-3 side put
opposite 30 degrees, opposite and adjacent taken from the wrong angle, a ratio
read as two side lengths, sine and cosine of complementary angles set up as
equal angles, a calculator left in radian mode.
Can do it: draw the hidden right triangle in a story, a grid or a solid, carry
a ratio from one triangle to another, and work with sides or ratios that are
only given by letters.
"""
import math
import re
from decimal import ROUND_HALF_UP, Decimal

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, ang, geo_fig, lin, plane, polygon, seg

ENGLISH = True
UNIT, PREFIX = "right-triangles-and-trigonometry", "sat-rt"
TITLE = "Right Triangles and Trigonometry"
BLURB = "The Pythagorean theorem, the two special right triangles, sine, cosine and tangent, complementary angles, and problems where the right triangle has to be found first."
MASTERY = {
    "skill": "Find sides, angles and ratios in right triangles with the Pythagorean theorem, the special triangles and trigonometry.",
    "mistakes": [
        "Adding the squares when the hypotenuse is already known.",
        "Putting the $\\sqrt{3}$ side opposite the $30^\\circ$ angle.",
        "Taking the opposite and adjacent sides from the wrong angle.",
        "Reading a ratio such as $\\frac{3}{5}$ as the lengths $3$ and $5$.",
        "Setting the angles equal when a sine equals a cosine.",
    ],
    "canDo": "Find the right triangle hidden in a story, a grid or a solid, carry a ratio from one triangle to another, and work with sides and ratios given only by letters.",
}
WHY.update({
    "add-lengths": "The lengths themselves were added or subtracted. The theorem is about their squares.",
    "leg-as-hyp": "A leg was used as the hypotenuse. The hypotenuse is opposite the right angle.",
    "no-root": "That is the square of the length. The square root still has to be taken.",
    "one-of-two": "There are two answers. One is missing.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "area-perimeter": "That mixes up area and perimeter.",
    "swap-special": "The special triangle was read the wrong way. The short leg is opposite $30^\\circ$ and the $\\sqrt{3}$ side is opposite $60^\\circ$.",
    "wrong-special": "The ratios of the other special triangle were used.",
    "wrong-angle": "Those sides are taken from the other acute angle.",
    "wrong-ratio": "That is a different trigonometric ratio.",
    "flipped": "The ratio is upside down.",
    "ratio-as-length": "The ratio gives the shape only. The lengths are a multiple of its numbers.",
    "equal-angles": "The two angles were set equal. A sine equals a cosine when the angles add up to $90^\\circ$.",
    "sum-180": "The two acute angles add up to $90^\\circ$, not $180^\\circ$.",
    "scaled-ratio": "The ratio of two sides does not change when the triangle gets larger.",
    "half": "That is half of the answer.",
    "double": "That is twice the answer.",
    "eye-level": "The height of the eyes above the ground was left out.",
    "radians": "The calculator was in radian mode. The angle is in degrees.",
    "proportional": "Sides do not grow in proportion to the angle.",
    "arith": "There is a slip in the calculation. Check it again.",
    "end-count": "Check the values at both ends of the interval.",
    "example": "Test the statement on two different right triangles.",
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


def draw(pts, objs, show=(), height=185, size=9, turn=0):
    """geo_fig with every length brought to a readable size; turn rotates the whole drawing."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = {k: (float(x) * c - float(y) * s, float(x) * s + float(y) * c) for k, (x, y) in pts.items()}
    xs, ys = zip(*pts.values())
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    return geo_fig({i: (x * k, y * k) for i, (x, y) in pts.items()}, objs, show=show, height=height)


def rtri(bc, ca, lbc=None, lca=None, lab=None, angA=None, angB=None, names="ABC", show=True, turn=0, flip=False):
    """A right triangle to scale, right angle at the third name."""
    A, B, C = names
    pts = {A: (-ca if flip else ca, 0), B: (0, bc), C: (0, 0)}
    objs = [seg(B, C, lbc), seg(C, A, lca), seg(A, B, lab), ang(C, A, B, right=True)]
    if angA:
        objs.append(ang(A, B, C, angA))
    if angB:
        objs.append(ang(B, A, C, angB))
    return draw(pts, objs, show=names if show else (), turn=turn)


def r3(n):
    """A label with a root of 3 for a drawing."""
    return f"{n if n != 1 else ''}√3"


# ---------------------------------------------------------------- A
A = Part("A", 1, "The Pythagorean theorem at work", "Find the right angle first. The side opposite it is the hypotenuse.",
         "Find a side of a right triangle, also when the triangle is part of a larger figure.",
         "$a^2 + b^2 = c^2$, where $c$ is the hypotenuse. Add the squares to find $c$, subtract to find a leg.")


@A.kind("figure", 1, [(2, 6, 0), (4, 8, 0), (6, 9, 1)])
def _(a, b, leg):
    x = rt(b * b - a * a) if leg else rt(a * a + b * b)
    sq = b * b - a * a if leg else a * a + b * b
    fig = rtri(a, x, str(a), "x", str(b), show=False) if leg else rtri(a, b, str(a), str(b), "x", show=False, turn=20)
    return N("Find the length $x$ in the right triangle shown. Give the answer in simplest radical form.", x,
             [(rt(a * a + b * b) if leg else rt(b * b - a * a), "leg-as-hyp"), (b - a if leg else a + b, "add-lengths"), (sq, "no-root")],
             (f"The hypotenuse is ${b}$, so $x^2 = {b}^2 - {a}^2 = {sq}$ and $x = \\sqrt{{{sq}}} = {L(x)}$." if leg
              else f"$x$ is the hypotenuse, so $x^2 = {a}^2 + {b}^2 = {sq}$ and $x = \\sqrt{{{sq}}} = {L(x)}$."),
             "Is $x$ opposite the right angle or next to it?", [f"Eq({b}**2 {'-' if leg else '+'} {a}**2, ({x})**2)"], fig)


@A.kind("figure", 2, [([(0, 0), (9, 0), (6, 4), (0, 4)], [9, 6, 4], 3, 4, 1), ([(0, 0), (11, 0), (5, 8), (0, 8)], [11, 5, 8], 6, 8, 1), ([(0, 0), (11, 0), (8, 4), (3, 4)], [11, 5], 3, 4, 2)])
def _(ps, flat, run, h, k):
    s = int(rt(run**2 + h**2))
    per = sum(flat) + k * s
    g = [(x + 1, y + 1) for x, y in ps]
    area = Q(h * (flat[0] + flat[1]), 2)
    return N("Each square of the grid is $1$ cm wide. Find the perimeter of the figure in centimeters.", per,
             [(sum(flat) + k * h, "arith", "A slanted side is longer than the number of rows it crosses."), (sum(flat) + k * (run + h), "add-lengths"), (area, "area-perimeter"), (sum(flat), "arith", f"The slanted side{'s were' if k > 1 else ' was'} not counted.")],
             f"{'Each' if k > 1 else 'The'} slanted side is the hypotenuse of a right triangle with legs ${run}$ and ${h}$, so it is $\\sqrt{{{run}^2 + {h}^2}} = {s}$. The perimeter is ${' + '.join(map(str, flat + [s] * k))} = {per}$.",
             f"Draw a right triangle on {'each' if k > 1 else 'the'} slanted side and count its legs in squares.", [f"Eq({'+'.join(map(str, flat))} + {k}*sqrt({run}**2+{h}**2), {per})"],
             plane(x=(0, 13), y=(0, h + 2), paths=[g + g[:1]], bare=True))


@A.kind("reverse", 2, [(6, 8), (5, 12), (6, 10)])
def _(a, b):
    c, d = rt(a * a + b * b), rt(b * b - a * a)
    t = lambda *v: "$" + ",\\ ".join(L(x) for x in v) + "$"
    return E(f"Two sides of a right triangle have lengths ${a}$ and ${b}$. Find both possible lengths of the third side. Write the smaller one first.", t(d, c),
             [(t(c), "one-of-two"), (t(b - a, a + b), "add-lengths"), (t(b * b - a * a, a * a + b * b), "no-root"), (t(d), "one-of-two")],
             f"If ${a}$ and ${b}$ are the legs, the third side is $\\sqrt{{{a*a} + {b*b}}} = {L(c)}$. If ${b}$ is the hypotenuse, it is $\\sqrt{{{b*b} - {a*a}}} = {L(d)}$.",
             f"The problem does not say that ${b}$ is a leg.", [f"Eq({a}**2+{b}**2, ({c})**2)", f"Eq({b}**2-{a}**2, ({d})**2)"])


@A.kind("multi-step", 2, [(9, 12, 8), (6, 8, 24), (12, 16, 15)])
def _(p, q, bc):
    h = int(rt(p * p + q * q))
    x = int(rt(h * h + bc * bc))
    pts = {"A": (0, 0), "B": (p, 0), "D": (0, q), "C": (p + Q(q * bc, h), Q(p * bc, h))}
    return N(f"In the figure, $AB = {p}$, $AD = {q}$ and $BC = {bc}$. Find $CD$.", x,
             [(h, "stops-early"), (h + bc, "add-lengths"), (rt(q * q + bc * bc), "arith", "$AD$ and $BC$ are not sides of the same right triangle."), (p + bc, "add-lengths")],
             f"In triangle $ABD$, $BD = \\sqrt{{{p}^2 + {q}^2}} = {h}$. In triangle $BCD$ the right angle is at $B$, so $CD = \\sqrt{{{h}^2 + {bc}^2}} = {x}$.",
             "Which side belongs to both right triangles?", [f"Eq(sqrt({p}**2+{q}**2+{bc}**2), {x})"],
             draw(pts, [seg("A", "B", str(p)), seg("D", "A", str(q)), seg("B", "D"), seg("B", "C", str(bc)), seg("C", "D"), ang("A", "B", "D", right=True), ang("B", "C", "D", right=True)], show="ABCD"))


@A.kind("figure", 2, [((1, 0), (1, 7), (1, 8), 5), ((1, 0), (1, 2), (1, 4), 6), ((1, 0), (2, -1), (2, 1), 8)])
def _(p, q, r, x):
    a, b, c = (u[0] * x + u[1] for u in (p, q, r))
    assert a * a + b * b == c * c
    X = sp.Symbol("x")
    quad = sp.expand((p[0] * X + p[1])**2 + (q[0] * X + q[1])**2 - (r[0] * X + r[1])**2)
    lab = lambda u: lin(*u)
    return N("The figure shows a right triangle whose side lengths are given in terms of $x$. Find its perimeter.", a + b + c,
             [(x, "stops-early"), (a + b, "arith", "The hypotenuse was not added."), (Q(a * b, 2), "area-perimeter"), (a + b + c + 1, "arith"), (a + b + c - 2, "arith")],
             f"$x^2 + ({lab(q)})^2 = ({lab(r)})^2$ gives ${sp.latex(sp.factor(quad)).replace(chr(92)+"left", "").replace(chr(92)+"right", "").replace(") (", ")(")} = 0$, and a length is positive, so $x = {x}$. The sides are ${a}$, ${b}$ and ${c}$, and the perimeter is ${a+b+c}$.",
             "Write the Pythagorean theorem with the three expressions and solve for $x$ first.", [f"Eq({x}**2+({q[0]*x+q[1]})**2, ({r[0]*x+r[1]})**2)", f"Eq(({sp.sstr(quad)}).subs(x,{x}) + ({sp.sstr(sum((u[0]*X+u[1] for u in (p, q, r))))}).subs(x,{x}), {a+b+c})"],
             rtri(a, b, lab(p), lab(q), lab(r), show=False))


@A.kind("modelling", 2, [(12, 13, 4), (24, 26, 8), (40, 41, 21)])
def _(h, c, e):
    b = int(rt(c * c - h * h))
    x = int(rt((b + e)**2 + h * h))
    return N(f"A straight cable ${c}$ ft long runs from the top of a ${h}$ ft vertical pole to level ground. A new cable from the top of the pole must reach the ground ${e}$ ft farther from the pole. How long is the new cable, in feet?", x,
             [(c + e, "add-lengths", "Moving the end of the cable does not make the cable longer by the same number of feet."), (b + e, "stops-early"), (rt(c * c + e * e), "arith", f"The old cable and the ${e}$ ft on the ground do not meet at a right angle.")],
             f"The old cable meets the ground $\\sqrt{{{c}^2 - {h}^2}} = {b}$ ft from the pole. The new one meets it at ${b} + {e} = {b+e}$ ft, so its length is $\\sqrt{{{h}^2 + {b+e}^2}} = {x}$ ft.",
             "First find how far from the pole the old cable reaches the ground.", [f"Eq(sqrt((sqrt({c}**2-{h}**2)+{e})**2+{h}**2), {x})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "The two special right triangles", "Look at the angles first, then write the three sides as multiples of the shortest one.",
         "Use the side ratios of the 45-45-90 and 30-60-90 triangles in both directions.",
         "$45^\\circ$-$45^\\circ$-$90^\\circ$: $s,\\ s,\\ s\\sqrt{2}$. $30^\\circ$-$60^\\circ$-$90^\\circ$: $s,\\ s\\sqrt{3},\\ 2s$, with $s$ opposite $30^\\circ$.")


@B.kind("reverse", 1, [10, 6, 14])
def _(d):
    s = d * rt(2) / 2
    return N(f"The diagonal of a square is ${d}$ inches long. Find the perimeter of the square, in inches, in simplest radical form.", 4 * s,
             [(4 * d * rt(2), "swap-special", "The diagonal is the longest side of the right triangle, so divide it by $\\sqrt{2}$ to get a side."), (s, "stops-early"), (2 * d, "wrong-special", "The side of a square is not half of its diagonal."), (Q(d * d, 2), "area-perimeter")],
             f"The diagonal cuts the square into two $45^\\circ$-$45^\\circ$-$90^\\circ$ triangles. A side is $\\frac{{{d}}}{{\\sqrt{{2}}}} = {L(s)}$, and the perimeter is $4 \\cdot {L(s)} = {L(4*s)}$.",
             "What kind of triangle does the diagonal make with two sides?", [f"Eq(2*(({4*s})/4)**2, {d}**2)"])


@B.kind("figure", 2, [(6, 0), (12, 25), (15, -20)])
def _(g, t):
    s = g / rt(3)
    return N("Find the length $x$ in the triangle shown. Give the answer in simplest radical form.", 2 * s,
             [(2 * g, "swap-special"), (s, "stops-early", "That is the side opposite $30^\\circ$."), (g * rt(3), "swap-special"), (g * rt(2), "wrong-special")],
             f"The side ${g}$ is opposite $60^\\circ$, so $s\\sqrt{{3}} = {g}$ and $s = {L(s)}$. The hypotenuse is $x = 2s = {L(2*s)}$.",
             f"Is the side ${g}$ opposite the $30^\\circ$ angle or the $60^\\circ$ angle?", [f"Eq(expand((({2*s})/2)**2 + {g}**2), ({2*s})**2)", f"Eq(({2*s})*cos(pi/6), {g})"],
             rtri(s, g, None, str(g), "x", angA="30°", show=False, turn=t))


@B.kind("figure", 1, [("half", 4, 0), ("tan", 7, 0), ("iso", 3, 0)])
def _(k, n, _z):
    if k == "half":
        a, fig, why = 30, rtri(n, n * rt(3), str(n), None, str(2 * n), angA="y°", show=False), f"The side opposite the angle is ${n}$, half of the hypotenuse ${2*n}$. This is the $30^\\circ$-$60^\\circ$-$90^\\circ$ triangle, and the angle is opposite its shortest side."
        chk = f"Eq(sin(pi*30/180), {S(Q(n, 2*n))})"
    elif k == "tan":
        a, fig, why = 60, rtri(n * rt(3), n, r3(n), str(n), None, angA="y°", show=False), f"The legs are ${n}$ and ${n}\\sqrt{{3}}$, so this is the $30^\\circ$-$60^\\circ$-$90^\\circ$ triangle. The angle is opposite the $\\sqrt{{3}}$ side."
        chk = f"Eq(tan(pi*60/180), {n}*sqrt(3)/{n})"
    else:
        a, fig, why = 45, rtri(n * rt(2), n * rt(2), f"{n}√2", None, str(2 * n), angA="y°", show=False), f"${n}\\sqrt{{2}} \\cdot \\sqrt{{2}} = {2*n}$, so the hypotenuse is a leg times $\\sqrt{{2}}$. This is the $45^\\circ$-$45^\\circ$-$90^\\circ$ triangle."
        chk = f"Eq(sin(pi*45/180), {n}*sqrt(2)/{2*n})"
    t = "wrong-special" if k == "iso" else "swap-special"
    oth = [(30, t), (60, t), (45, "wrong-special"), (90, "arith", "The right angle is already marked. The other two angles are acute.")]
    return N("Find the value of $y$ in the right triangle shown.", a, oth, why + f" So $y = {a}$.", "Compare the two given sides: is one twice the other, or $\\sqrt{2}$ or $\\sqrt{3}$ times the other?", [chk], fig)


@B.kind("reverse", 2, [("4\\sqrt{3}", 4), ("9", 3 * rt(3)), ("7\\sqrt{3}", 7)])
def _(txt, half):
    h = half * rt(3)
    lab = "9" if txt == "9" else f"{half}√3"
    p = 6 * half
    return N(f"An equilateral triangle has height ${txt}$. Find its perimeter.", p,
             [(3 * h, "arith", "The height of an equilateral triangle is shorter than its sides."), (3 * half, "half", "Half of a side was used in place of a side."), (2 * half, "stops-early", "That is one side."), (half * h, "area-perimeter")],
             f"The height makes two $30^\\circ$-$60^\\circ$-$90^\\circ$ triangles and is opposite $60^\\circ$. So half of a side is ${txt} \\div \\sqrt{{3}} = {L(half)}$, a side is ${L(2*half)}$ and the perimeter is $3 \\cdot {L(2*half)} = {L(p)}$.",
             "The height cuts the triangle into two equal right triangles. What are their angles?", [f"Eq(expand(({p})/3*sqrt(3)/2), {h})"],
             draw({"a": (-half, 0), "b": (half, 0), "c": (0, h), "d": (0, 0)}, [seg("a", "b"), seg("b", "c", ticks=1), seg("c", "a", ticks=1), seg("c", "d", lab, dashed=True), ang("d", "b", "c", right=True)]))


@B.kind("multi-step", 2, [8, 12, 20])
def _(d):
    a, b = Q(d, 2), Q(d, 2) * rt(3)
    return N(f"In rectangle $ABCD$, diagonal $AC$ is ${d}$ cm long and makes a $30^\\circ$ angle with side $AB$. Find the area of the rectangle in square centimeters.", a * b,
             [(a * b / 2, "half", "That is the area of one of the two triangles."), (Q(d * d, 4), "wrong-special", "The two sides of this rectangle are not equal."), (2 * (a + b), "area-perimeter"), (Q(d * d, 2), "wrong-special")],
             f"Triangle $ABC$ is a $30^\\circ$-$60^\\circ$-$90^\\circ$ triangle with hypotenuse ${d}$. So $BC = {L(a)}$ and $AB = {L(b)}$, and the area is ${L(a)} \\cdot {L(b)} = {L(a*b)}$.",
             "Find both sides of the rectangle from the diagonal.", [f"Eq({d}*sin(pi/6)*{d}*cos(pi/6), {a*b})"],
             draw({"A": (0, 0), "B": (b, 0), "C": (b, a), "D": (0, a)}, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", str(d)), ang("A", "B", "C", "30°")], show="ABCD"))


@B.kind("multi-step", 3, [4, 6, 10])
def _(h):
    x = h + h * rt(3)
    return N(f"In triangle $ABC$ shown, $AB = {h}\\sqrt{{2}}$. Find $AC$.", x,
             [(h * rt(3), "stops-early", "That is only the part from $D$ to $C$."), (2 * h, "swap-special", "The two parts of $AC$ are not equal."), (h + h * rt(2), "wrong-special"), (h + h * rt(3) / 3, "swap-special")],
             f"Triangle $ABD$ is a $45^\\circ$-$45^\\circ$-$90^\\circ$ triangle, so $AD = BD = {h}$. In triangle $BDC$ the side $BD = {h}$ is opposite $30^\\circ$, so $DC = {h}\\sqrt{{3}}$. Then $AC = {L(x)}$.",
             "Find $BD$ first. It belongs to both right triangles.", [f"Eq({h}*sqrt(2)*cos(pi/4) + {h}*sqrt(2)*sin(pi/4)/tan(pi/6), {x})"],
             draw({"A": (0, 0), "D": (h, 0), "C": (x, 0), "B": (h, h)}, [seg("A", "D"), seg("D", "C"), seg("A", "B", f"{h}√2"), seg("B", "C"), seg("B", "D"), ang("D", "C", "B", right=True), ang("A", "D", "B", "45°"), ang("C", "B", "D", "30°")], show="ABCD"))


# ---------------------------------------------------------------- C
C = Part("C", 1, "Choosing the ratio", "Name the opposite side, the adjacent side and the hypotenuse for the angle in the question before you write anything.",
         "Write sine, cosine and tangent for a given angle of a right triangle.",
         "$\\sin = \\frac{\\text{opposite}}{\\text{hypotenuse}}$, $\\cos = \\frac{\\text{adjacent}}{\\text{hypotenuse}}$, $\\tan = \\frac{\\text{opposite}}{\\text{adjacent}}$.")


@C.kind("figure", 1, [("PQR", 8, 15, "tan", 0), ("KLM", 21, 20, "cos", 160), ("DEF", 9, 40, "sin", 0)])
def _(nm, bc, ca, fn, t):
    a, b, c = nm
    h = int(rt(bc * bc + ca * ca))
    # the angle in the question is at the second letter; opposite = ca, adjacent = bc
    v = dict(sin=Q(ca, h), cos=Q(bc, h), tan=Q(ca, bc))
    w = dict(sin=Q(bc, h), cos=Q(ca, h), tan=Q(bc, ca))
    o = [k for k in ("sin", "cos", "tan") if k != fn]
    sides = dict(sin=(c + a, a + b), cos=(b + c, a + b), tan=(c + a, b + c))[fn]
    return N(f"Triangle ${nm}$ is shown. Write $\\{fn} {b}$ as a fraction.", v[fn], [(w[fn], "wrong-angle"), (v[o[0]], "wrong-ratio"), (v[o[1]], "wrong-ratio"), (1 / v[fn], "flipped")],
             f"The missing side is $\\sqrt{{{bc}^2 + {ca}^2}} = {h}$, the hypotenuse ${a}{b}$. For angle ${b}$: $\\{fn} {b} = \\frac{{{sides[0]}}}{{{sides[1]}}} = {L(v[fn])}$.",
             f"Stand at angle ${b}$. Which side is opposite, and which side next to it is not the hypotenuse?", [f"Eq({dict(sin=f'{ca}/sqrt({bc}**2+{ca}**2)', cos=f'{bc}/sqrt({bc}**2+{ca}**2)', tan=f'Rational({ca},{bc})')[fn]}, {S(v[fn])})"],
             rtri(bc, ca, str(bc), str(ca), None, names=nm, turn=t))


@C.kind("stripped-drill", 1, [("opp", 35, 20), ("hyp", 28, 9), ("adj", 40, 12)])
def _(k, a, n):
    if k == "opp":  # hypotenuse known, opposite wanted
        fig = rtri(sin_(a), cos_(a), "x", None, str(n), angA=f"{a}°", show=False)
        ans, bad = f"{n}\\sin {a}^\\circ", [(f"{n}\\cos {a}^\\circ", "wrong-ratio"), (f"{n}\\tan {a}^\\circ", "wrong-ratio"), (f"\\frac{{{n}}}{{\\sin {a}^\\circ}}", "flipped")]
        why, chk = f"$x$ is opposite the ${a}^\\circ$ angle and ${n}$ is the hypotenuse, so $\\sin {a}^\\circ = \\frac{{x}}{{{n}}}$", f"Eq(simplify(({n}*sin({a}*pi/180))/{n} - sin({a}*pi/180)), 0)"
    elif k == "hyp":  # adjacent known, hypotenuse wanted
        fig = rtri(sin_(a), cos_(a), None, str(n), "x", angA=f"{a}°", show=False, turn=15)
        ans, bad = f"\\frac{{{n}}}{{\\cos {a}^\\circ}}", [(f"{n}\\cos {a}^\\circ", "flipped", "This makes the hypotenuse shorter than a leg."), (f"\\frac{{{n}}}{{\\sin {a}^\\circ}}", "wrong-ratio"), (f"\\frac{{{n}}}{{\\tan {a}^\\circ}}", "wrong-ratio")]
        why, chk = f"${n}$ is adjacent to the ${a}^\\circ$ angle and $x$ is the hypotenuse, so $\\cos {a}^\\circ = \\frac{{{n}}}{{x}}$", f"Eq(simplify({n}/({n}/cos({a}*pi/180)) - cos({a}*pi/180)), 0)"
    else:  # opposite known, adjacent wanted
        fig = rtri(sin_(a), cos_(a), str(n), "x", None, angA=f"{a}°", show=False)
        ans, bad = f"\\frac{{{n}}}{{\\tan {a}^\\circ}}", [(f"{n}\\tan {a}^\\circ", "flipped"), (f"\\frac{{{n}}}{{\\sin {a}^\\circ}}", "wrong-ratio"), (f"{n}\\cos {a}^\\circ", "wrong-ratio")]
        why, chk = f"${n}$ is opposite the ${a}^\\circ$ angle and $x$ is adjacent to it, so $\\tan {a}^\\circ = \\frac{{{n}}}{{x}}$", f"Eq(simplify({n}/({n}/tan({a}*pi/180)) - tan({a}*pi/180)), 0)"
    return E(f"Write an equation for $x$ in the form $x = \\dots$, using a ratio of the ${a}^\\circ$ angle. Do not calculate.", f"$x = {ans}$", [(f"$x = {w[0]}$", *w[1:]) for w in bad],
             why + f" and $x = {ans}$.", "Which two sides are in the question: opposite, adjacent or hypotenuse? One ratio joins them.", [chk], fig)


@C.kind("figure", 2, [((1, 1), (5, 4), (9, 1)), ((1, 1), (4, 7), (9, 1)), ((1, 1), (7, 3), (1, 7))])
def _(P0, q, r):
    up = r[0] == P0[0]
    dx, dy = q[0] - P0[0], q[1] - P0[1]
    o, a = (dx, dy) if up else (dy, dx)
    t = Q(o, a)
    v = 1 / rt(1 + t * t)
    return N("Points $P$, $Q$ and $R$ are on the grid shown. Write $\\tan \\angle QPR$ as a fraction or a whole number.", t,
             [(1 / t, "flipped"), (t * v, "wrong-ratio"), (v, "wrong-ratio"), (Q(o, abs(r[0] - P0[0]) + abs(r[1] - P0[1])), "arith", "The adjacent side ends where the right angle is, not at $R$.")],
             f"Drop a perpendicular from $Q$ to line $PR$. It is ${o}$ squares long and meets $PR$ ${a}$ squares from $P$. So $\\tan \\angle QPR = {'' if t.q == 1 and a == 1 else f'{chr(92)}frac{{{o}}}{{{a}}}'}{f' = {L(t)}' if math.gcd(o, a) > 1 else ''}$.",
             "Draw a segment from $Q$ that meets line $PR$ at a right angle, and count squares.", [f"Eq(Rational({o},{a}), {S(t)})", f"Eq(({q[0]}-{P0[0]})*({q[1]}-{P0[1]}), {o}*{a})"],
             plane(x=(0, 10), y=(0, 8), bare=True, paths=[[P0, r], [P0, q]], points=[(*P0, "P"), (*q, "Q"), (*r, "R")]))


@C.kind("multi-step", 2, [("sin", 5, 13, "tan"), ("cos", 20, 29, "sin"), ("cos", 2, 3, "tan")])
def _(g, p, q, f):
    o = rt(q * q - p * p)
    opp, adj = (p, o) if g == "sin" else (o, p)
    v = sp.sympify(opp) / adj if f == "tan" else sp.sympify(opp) / q
    return N(f"Angle $A$ is an acute angle of a right triangle and $\\{g} A = \\frac{{{p}}}{{{q}}}$. Find the exact value of $\\{f} A$.", v,
             [(1 / v, "flipped"), (sp.sympify(adj) / q if f == "tan" else sp.sympify(opp) / adj, "wrong-ratio"), (1 - Q(p, q), "arith", "The ratios of one angle do not add up to $1$. Their squares do, for sine and cosine."), (rt(q * q + p * p) / p, "leg-as-hyp")],
             f"Take a triangle with {'opposite' if g == 'sin' else 'adjacent'} side ${p}$ and hypotenuse ${q}$. The other leg is $\\sqrt{{{q}^2 - {p}^2}} = {L(o)}$, so $\\{f} A = {L(v)}$.",
             "Draw a right triangle with these two sides and find the third one.", [f"Eq(simplify({f}({'asin' if g == 'sin' else 'acos'}(Rational({p},{q}))) - ({v})), 0)"])


@C.kind("explain", 3, [("\\sin A \\cdot \\tan B", "b/c", "a/c", "b/a", "\\frac{b}{c}", ["\\frac{a}{c}", "\\frac{a^2}{bc}", "\\frac{c}{b}"]),
                       ("\\cos B \\cdot \\tan B", "b/c", "a/c", "b/a", None, None), ("\\sin A \\div \\sin B", "a/b", "a/c", "b/c", "\\frac{a}{b}", ["\\frac{b}{a}", "\\frac{ab}{c^2}", "1"])])
def _(ex, res, f1, f2, ans, bad):
    if ans is None:  # cos A tan A: opposite over hypotenuse for angle A
        ex, f1, f2, ans, bad = "\\cos A \\cdot \\tan A", "b/c", "a/b", "\\frac{a}{c}", ["\\frac{b}{c}", "\\frac{b^2}{ac}", "\\frac{c}{a}"]
    div = "div" in ex
    fr = lambda t: "\\frac{%s}{%s}" % tuple(t.split("/"))
    n1, n2 = (("\\sin A", "\\sin B") if div else (ex.split(" \\cdot ")))
    tags = ["wrong-angle", "wrong-angle", "flipped"] if not div else ["flipped", ("arith", "The two ratios were multiplied."), ("arith", "The two sines are equal only when the legs are equal.")]
    return E(f"The right triangle shown has sides $a$, $b$ and $c$. Write ${ex}$ as a single fraction in terms of two of the letters.", f"${ans}$",
             [(f"${w}$", *(t if isinstance(t, tuple) else (t,))) for w, t in zip(bad, tags)],
             f"${n1} = {fr(f1)}$ and ${n2} = {fr(f2)}$, so ${ex} = {fr(f1)} {chr(92)}{'div' if div else 'cdot'} {fr(f2)} = {ans}$.",
             "Write each ratio with the letters, then cancel.", [f"Eq(simplify(({f1}){'/' if div else '*'}({f2}) - ({ans.replace(chr(92)+'frac{', '').replace('}{', '/').replace('}', '')})), 0)"],
             rtri(5, 8, "a", "b", "c"))


# ---------------------------------------------------------------- D
D = Part("D", 2, "From a ratio to a length", "A ratio tells you the shape. One length then fixes the size.",
         "Find lengths and areas from a trigonometric ratio and one more fact.",
         "Write the sides as $3k$, $4k$, $5k$ (or the numbers of your ratio) and find $k$ from the length or area you know.")


@D.kind("figure", 2, [("tan", 8, 15, 17, 51), ("sin", 3, 5, 4, 28), ("cos", 5, 13, 12, 36)])
def _(fn, p, q, r, given):
    # tan: p/q, hypotenuse given, BC wanted; sin: p/q, AC given, AB wanted; cos: AC/AB = p/q, BC given, AC wanted
    if fn == "tan":
        k, bc, ca, gv, want, x, tr = given // r, p, q, "AB", "BC", given // r * p, r
    elif fn == "sin":
        k, bc, ca, gv, want, x, tr = given // r, p, r, "AC", "AB", given // r * q, r
    else:
        k, bc, ca, gv, want, x, tr = given // r, r, p, "BC", "AC", given // r * p, r
    assert k * r == given
    lab = {gv: str(given)}
    names = dict(tan=(("BC", p), ("AC", q), ("AB", r)), sin=(("BC", p), ("AB", q), ("AC", r)), cos=(("AC", p), ("AB", q), ("BC", r)))[fn]
    return N(f"In the triangle shown, $\\{fn} A = \\frac{{{p}}}{{{q}}}$ and ${gv} = {given}$. Find ${want}$.", x,
             [(p if fn != "sin" else q, "ratio-as-length"), (Q(given * (p if fn != "sin" else q), q if fn != "sin" else p), "wrong-ratio", f"The ratio in the question does not contain both ${gv}$ and ${want}$."), (given - r + (p if fn != "sin" else q), "arith", "The sides are multiplied by the same number, not increased by it."), (3 * r * k, "arith"), (2 * x, "double")],
             "The sides can be written as " + ", ".join(f"${a} = {b}k$" for a, b in names) + f" (check: they fit the Pythagorean theorem). ${r}k = {given}$ gives $k = {k}$, so ${want} = {x}$.",
             f"Give two sides the lengths ${p}k$ and ${q}k$. What is the third side in terms of $k$?", [dict(tan=f"Eq({given}*sin(atan(Rational({p},{q}))), {x})", sin=f"Eq({given}/cos(asin(Rational({p},{q}))), {x})", cos=f"Eq({given}/tan(acos(Rational({p},{q}))), {x})")[fn]],
             rtri(bc, ca, lab.get("BC"), lab.get("AC"), lab.get("AB")))


@D.kind("reverse", 3, [(3, 4, 5, 54), (5, 12, 13, 120), (8, 15, 17, 240)])
def _(p, q, r, ar):
    k = int(rt(Q(2 * ar, p * q)))
    assert p * q * k * k == 2 * ar
    return N(f"In right triangle $ABC$ the right angle is at $C$ and $\\tan A = \\frac{{{p}}}{{{q}}}$. The area of the triangle is ${ar}$. Find the length of the hypotenuse.", r * k,
             [(r, "ratio-as-length"), (r * rt(2) * k / 2, "area-perimeter", "The factor $\\frac{1}{2}$ in the area was forgotten."), (Q(2 * ar * r, p * q), "no-root", "That uses $k^2$ in place of $k$."), ((p + q) * k, "add-lengths")],
             f"The legs are ${p}k$ and ${q}k$, so the area is $\\frac{{1}}{{2}} \\cdot {p}k \\cdot {q}k = {L(Q(p*q, 2))}k^2 = {ar}$. Then $k^2 = {k*k}$, $k = {k}$, and the hypotenuse is ${r}k = {r*k}$.",
             f"Call the legs ${p}k$ and ${q}k$ and write the area.", [f"Eq(sqrt(2*{ar}*Rational({p},{q}) + 2*{ar}*Rational({q},{p})), {r*k})"])


@D.kind("figure", 2, [(16, 12, "tan"), (10, 24, "sin"), (30, 16, "cos")])
def _(ac, bd, fn):
    a, b = ac // 2, bd // 2
    s = int(rt(a * a + b * b))
    # angle ABE at B: opposite AE = a, adjacent BE = b
    v = dict(tan=Q(a, b), sin=Q(a, s), cos=Q(b, s))[fn]
    w = dict(tan=Q(b, a), sin=Q(b, s), cos=Q(a, s))[fn]
    mix = dict(tan=Q(ac, b), sin=Q(ac, s), cos=Q(bd, s))[fn]
    return N(f"The diagonals of rhombus $ABCD$ meet at $E$. $AC = {ac}$ and $BD = {bd}$. Write $\\{fn} \\angle ABE$ as a fraction.", v,
             [(w, "wrong-angle"), (mix, "arith", "The diagonals cut each other in half. One of them was used at full length."), (dict(tan=Q(a, s), sin=Q(a, b), cos=Q(b, a))[fn], "wrong-ratio"), (1 / v, "flipped")],
             f"The diagonals of a rhombus are perpendicular and cut each other in half, so $AE = {a}$, $BE = {b}$ and $AB = \\sqrt{{{a}^2 + {b}^2}} = {s}$. For angle $ABE$ the {'adjacent side is $BE$' if fn == 'cos' else 'opposite side is $AE$'}, so $\\{fn} \\angle ABE = {L(v)}$.",
             "What do you know about the diagonals of a rhombus? Find the three sides of triangle $ABE$.", [f"Eq({fn}(atan(Rational({ac},{bd}))), {S(v)})"],
             draw({"A": (-a, 0), "C": (a, 0), "B": (0, b), "D": (0, -b), "E": (0, 0)}, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C"), seg("B", "D"), ang("E", "C", "B", right=True)], show="ABCDE", height=200))


@D.kind("recall", 2, [(3, 4, "cos"), (2, 1, "sin"), (5, 12, "cos")])
def _(p, q, fn):
    h = rt(p * p + q * q)
    v = (q if fn == "cos" else p) / h
    k = 2 if max(p, q) <= 4 else 1
    return N(f"The line shown passes through the origin and makes an acute angle $\\theta$ with the positive $x$-axis. Find the exact value of $\\{fn} \\theta$.", v,
             [((p if fn == "cos" else q) / h, "wrong-ratio"), (Q(p, q), "stops-early", "That is the slope, which equals $\\tan \\theta$."), (Q(q, p), "flipped", "That is the slope upside down. The slope equals $\\tan \\theta$."), (h / q, "flipped")],
             f"The line passes through $({k*q},\\ {k*p})$, so $\\tan \\theta = {L(Q(p, q))}$. A right triangle with legs ${q}$ (across) and ${p}$ (up) has hypotenuse ${L(h)}$, so $\\{fn} \\theta = {L(v)}$.",
             "Pick a grid point on the line and draw the right triangle under it.", [f"Eq(simplify({fn}(atan(Rational({p},{q}))) - ({v})), 0)"],
             plane(x=(-2, 13) if q == 12 else (-4, 9), y=(-2, 7) if q == 12 else (-3, 7), lines=[(Q(p, q), 0)], points=[(k * q, k * p)]))


@D.kind("multi-step", 3, [(3, 5, 20, 13), (5, 13, 39, 17), (8, 17, 34, 20)])
def _(p, q, ab, ac):
    h = ab * p // q
    bd, dc = int(rt(ab * ab - h * h)), int(rt(ac * ac - h * h))
    return N(f"In triangle $ABC$ shown, $AB = {ab}$, $AC = {ac}$ and $\\sin B = \\frac{{{p}}}{{{q}}}$. Find $BC$.", bd + dc,
             [(rt(ab * ab + ac * ac), "leg-as-hyp", "The angle at $A$ is not a right angle, so the theorem cannot be used in triangle $ABC$."), (bd, "stops-early", "That is only $BD$."), (h + dc, "arith", "$AD$ is not a part of $BC$."), (2 * bd, "arith", "$D$ is not the midpoint of $BC$.")],
             f"$AD = {ab} \\cdot \\frac{{{p}}}{{{q}}} = {h}$. Then $BD = \\sqrt{{{ab}^2 - {h}^2}} = {bd}$ and $DC = \\sqrt{{{ac}^2 - {h}^2}} = {dc}$, so $BC = {bd} + {dc} = {bd+dc}$.",
             "Use $\\sin B$ in triangle $ABD$ to find the height $AD$.", [f"Eq(sqrt({ab}**2-({ab}*Rational({p},{q}))**2)+sqrt({ac}**2-({ab}*Rational({p},{q}))**2), {bd+dc})"],
             draw({"B": (0, 0), "D": (bd, 0), "C": (bd + dc, 0), "A": (bd, h)}, [seg("B", "D"), seg("D", "C"), seg("A", "B", str(ab)), seg("A", "C", str(ac)), seg("A", "D"), ang("D", "C", "A", right=True)], show="ABCD"))


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Complementary angles and similar triangles", "Look for equal angles. Equal angles have equal ratios, whatever the size of the triangle.",
          "Use $\\sin x^\\circ = \\cos (90 - x)^\\circ$ and carry a ratio from one triangle to another.",
          "The acute angles of a right triangle add up to $90^\\circ$, so the sine of one is the cosine of the other.")


@EE.kind("recall", 2, [(3, 10, 2, 30), (4, -6, 2, 12), (1, 25, 4, -10)])
def _(a, b, c, d):
    x = Q(90 - b - d, a + c)
    u, v = a * x + b, c * x + d
    assert 0 < u < 90 and u + v == 90 and x.q == 1
    return N(f"$\\sin({lin(a, b)})^\\circ = \\cos({lin(c, d)})^\\circ$, and both angles are acute. Find $x$.", x,
             [(Q(d - b, a - c), "equal-angles"), (Q(180 - b - d, a + c), "sum-180"), (u, "stops-early", "That is one of the angles, not $x$.")],
             f"A sine equals a cosine when the acute angles add up to $90^\\circ$: $({lin(a, b)}) + ({lin(c, d)}) = 90$. So ${lin(a+c, b+d)} = 90$ and $x = {x}$.",
             "What is the sum of the two angles?", [f"Eq(simplify(sin(({a}*{x}+({b}))*pi/180) - sin(pi/2 - ({c}*{x}+({d}))*pi/180)), 0)"])


@EE.kind("multi-step", 2, [(5, 13, 39), (8, 17, 51), (7, 25, 50)])
def _(p, q, hyp):
    r = int(rt(q * q - p * p))
    k = hyp // q
    per = k * (p + q + r)
    return N(f"Right triangles $ABC$ and $DEF$ are similar, with right angles at $C$ and $F$, and angle $A$ equals angle $D$. $\\sin A = \\frac{{{p}}}{{{q}}}$ and $DE = {hyp}$. Find the perimeter of triangle $DEF$.", per,
             [(p + q + r, "ratio-as-length"), (k * (p + r), "arith", "The hypotenuse was not added."), (k * k * p * r // 2, "area-perimeter"), (hyp + p + r, "ratio-as-length")],
             f"$\\sin D = \\sin A = \\frac{{{p}}}{{{q}}}$, so $EF = {hyp} \\cdot \\frac{{{p}}}{{{q}}} = {k*p}$ and $DF = \\sqrt{{{hyp}^2 - {k*p}^2}} = {k*r}$. The perimeter is ${hyp} + {k*p} + {k*r} = {per}$.",
             "Equal angles have equal sines. Use that in triangle $DEF$.", [f"Eq({hyp}*(1+Rational({p},{q})+cos(asin(Rational({p},{q})))), {per})"])


@EE.kind("figure", 3, [(6, 8, "sin", "BCD"), (12, 5, "cos", "BCD"), (8, 15, "tan", "ACD")])
def _(bc, ac, fn, an):
    c = int(rt(bc * bc + ac * ac))
    # angle BCD = A (opposite BC, adjacent AC); angle ACD = B (opposite AC, adjacent BC)
    o, a = (bc, ac) if an == "BCD" else (ac, bc)
    eq = "A" if an == "BCD" else "B"
    v = dict(sin=Q(o, c), cos=Q(a, c), tan=Q(o, a))[fn]
    return N(f"In the figure, $BC = {bc}$ and $AC = {ac}$. Write $\\{fn} \\angle {an}$ as a fraction.", v,
             [(dict(sin=Q(a, c), cos=Q(o, c), tan=Q(a, o))[fn], "wrong-angle"), (dict(sin=Q(o, a), cos=Q(o, a), tan=Q(o, c))[fn], "wrong-ratio"), (1 / v, "flipped"), (Q(a, c), "wrong-ratio")],
             f"$\\angle {an}$ and $\\angle {'B' if eq == 'A' else 'A'}$ add up to $90^\\circ$, and so do $\\angle A$ and $\\angle B$. So $\\angle {an} = \\angle {eq}$. With $AB = {c}$, $\\{fn} {eq} = {L(v)}$.",
             f"Compare $\\angle {an}$ with the angles at $A$ and $B$. One of them is equal to it.",
             [f"Eq({fn}(atan(Rational({o},{a}))), {S(v)})", f"Eq({bc}**2*{ac}**2/({bc}**2+{ac}**2) + ({'%d**2' % (bc if an == 'BCD' else ac)})**2/({bc}**2+{ac}**2), {bc if an == 'BCD' else ac}**2)"],
             draw({"A": (0, 0), "B": (c, 0), "C": (Q(ac * ac, c), Q(ac * bc, c)), "D": (Q(ac * ac, c), 0)}, [seg("A", "D"), seg("D", "B"), seg("B", "C", str(bc)), seg("C", "A", str(ac)), seg("C", "D"), ang("C", "A", "B", right=True), ang("D", "B", "C", right=True)], show="ABCD"))


@EE.kind("figure", 3, [(3, 4, 8), (6, 9, 12), (5, 10, 8)])
def _(ab, ad, be):
    x = Q(be * ab, ad)
    return N(f"In the figure, $A$, $B$ and $E$ are on one line. $AB = {ab}$, $AD = {ad}$ and $BE = {be}$. Find $CE$.", x,
             [(Q(be * ad, ab), "wrong-angle", "Angles $ABD$ and $CBE$ are not equal. They add up to $90^\\circ$."), (be - ad + ab, "add-lengths", "Matching sides have equal ratios, not equal differences."), (ad, "arith", "$AD$ and $CE$ do not have to be equal."), (ab, "arith", "$AB$ and $CE$ do not have to be equal.")],
             f"Angles $ABD$ and $CBE$ add up to $90^\\circ$, so $\\angle CBE = \\angle ADB$. Then $\\tan \\angle CBE = \\tan \\angle ADB = \\frac{{{ab}}}{{{ad}}}$, and $CE = {be} \\cdot \\frac{{{ab}}}{{{ad}}} = {L(x)}$.",
             "The three angles at $B$ add up to $180^\\circ$. Which angle of triangle $ABD$ equals $\\angle CBE$?", [f"Eq(-{ab}*{be} + {ad}*({x}), 0)"],
             draw({"A": (0, 0), "B": (ab, 0), "E": (ab + be, 0), "D": (0, ad), "C": (ab + be, x)}, [seg("A", "B", str(ab)), seg("B", "E", str(be)), seg("D", "A", str(ad)), seg("B", "D"), seg("B", "C"), seg("C", "E"), ang("A", "B", "D", right=True), ang("E", "B", "C", right=True), ang("B", "C", "D", right=True)], show="ABCDE"))


@EE.kind("compare", 2, [20, 35, 15])
def _(a):
    x = 90 - a
    return N(f"For an acute angle $x^\\circ$, $\\sin x^\\circ > \\cos {a}^\\circ$. The value of $x$ is a whole number. Find the least possible value of $x$.", x + 1,
             [(a + 1, "equal-angles"), (x, "end-count", "At this value the sine and the cosine are equal, not greater."), (180 - a + 1, "sum-180"), (x - 1, "end-count", "For acute angles a larger angle has a larger sine.")],
             f"$\\cos {a}^\\circ = \\sin {x}^\\circ$. For acute angles the sine grows with the angle, so $\\sin x^\\circ > \\sin {x}^\\circ$ means $x > {x}$. The least whole number is ${x+1}$.",
             f"Write $\\cos {a}^\\circ$ as a sine.", [f"sin({x+1}*pi/180) > cos({a}*pi/180)", f"Eq(simplify(sin({x}*pi/180) - cos({a}*pi/180)), 0)"])


# ---------------------------------------------------------------- F
FF = Part("F", 2, "Right triangles in real situations", "Sketch the situation, mark the right angle, and check that your calculator is in degree mode.",
          "Model heights, distances and slopes with a right triangle.",
          "Decide which side you know and which you want, then use the ratio that contains both.")


@FF.kind("modelling", 2, [(Q("0.6"), 5, "m", "meters"), (Q("0.8"), 5, "m", "meters"), (Q("1.2"), 6, "m", "meters")])
def _(h, a, u, uw):
    H = f"{float(h):g}"
    x = float(h) / sin_(a)
    k = rd(x)
    assert float(k) >= x
    return N(f"A wheelchair ramp must rise ${H}$ {uw} and may make an angle of at most ${a}^\\circ$ with the ground. Find the shortest possible length of the ramp to the nearest tenth of a meter.", k,
             [(rd(float(h) / cos_(a)), "wrong-ratio"), (rd(float(h) * 90 / a), "proportional"), (rd(float(h) * sin_(a), 2), "flipped", "A ramp cannot be shorter than its height.")],
             f"A steeper ramp is shorter, so use ${a}^\\circ$. The height is opposite the angle and the ramp is the hypotenuse: $\\sin {a}^\\circ = \\frac{{{H}}}{{x}}$, so $x = \\frac{{{H}}}{{\\sin {a}^\\circ}} \\approx {k}$.",
             "Is the shortest ramp the steepest one or the flattest one?", [near(f"{S(h)}/sin({a}*pi/180)", k)], f=dm)


@FF.kind("figure", 2, [(Q("1.6"), 20, 38), (Q("1.5"), 30, 20), (Q("1.7"), 12, 52)])
def _(e, d, a):
    ee = f"{float(e):g}"
    x = d * tan_(a)
    k = rd(x + float(e))
    return N(f"Anand stands ${d}$ m from a tree on level ground. His eyes are ${ee}$ m above the ground, and he sees the top of the tree at an angle of ${a}^\\circ$ above the horizontal. Find the height of the tree to the nearest tenth of a meter.", k,
             [(rd(x), "eye-level"), (rd(d * sin_(a) + float(e)), "wrong-ratio"), (rd(d / tan_(a) + float(e)), "flipped"), (rd(x - float(e)), "eye-level", "The height of the eyes has to be added, not subtracted.")],
             f"The part of the tree above eye level is ${d}\\tan {a}^\\circ \\approx {rd(x, 2)}$ m. Adding ${ee}$ m gives about ${k}$ m.",
             "The right triangle starts at eye level, not on the ground.", [near(f"{d}*tan({a}*pi/180)+{S(e)}", k)],
             draw({"p": (0, 0), "q": (d, 0), "e": (0, e), "f": (d, e), "t": (d, x + float(e))}, [seg("p", "q", f"{d} m"), seg("p", "e", f"{ee} m"), seg("q", "f"), seg("f", "t"), seg("e", "f", dashed=True), seg("e", "t"), ang("e", "f", "t", f"{a}°"), ang("f", "e", "t", right=True)]), f=dm)


@FF.kind("figure", 2, [(60, 25), (80, 35), (50, 20)])
def _(h, a):
    x = h / tan_(a)
    k = rd(x, 0)
    return N(f"From the top of a cliff ${h}$ m above the sea, Saraa sees a boat at an angle of ${a}^\\circ$ below the horizontal. How far is the boat from the foot of the cliff, to the nearest meter?", k,
             [(rd(h * tan_(a), 0), "wrong-angle"), (rd(h / sin_(a), 0), "wrong-ratio", "That is the straight distance from Saraa to the boat."), (rd(h * cos_(a), 0), "wrong-ratio")],
             f"The angle at the boat is also ${a}^\\circ$, because the horizontal line and the sea are parallel. So $\\tan {a}^\\circ = \\frac{{{h}}}{{x}}$ and $x = \\frac{{{h}}}{{\\tan {a}^\\circ}} \\approx {k}$.",
             f"Where else in the figure is there a ${a}^\\circ$ angle?", [near(f"{h}/tan({a}*pi/180)", k, 0)],
             draw({"f": (0, 0), "t": (0, h), "b": (x, 0), "r": (x * .8, h)}, [seg("t", "f", f"{h} m"), seg("f", "b"), seg("t", "b"), seg("t", "r", dashed=True), ang("t", "r", "b", f"{a}°"), ang("f", "b", "t", right=True)]), f=lambda v: f"${v}$")


@FF.kind("modelling", 2, [10, 12, 20])
def _(g):
    k = rd(math.degrees(math.atan(g / 100)))
    return N(f"A road sign shows a grade of ${g}\\%$. This means that the road rises ${g}$ m for every $100$ m of horizontal distance. Find the angle between the road and the horizontal, to the nearest tenth of a degree.", k,
             [(rd(g * .9), "proportional", "A grade of $100\\%$ is $45^\\circ$, not $90^\\circ$, and the angle does not grow in proportion to the grade."), (rd(g * .45), "proportional", "A grade of $100\\%$ is $45^\\circ$, but the angle does not grow in proportion to the grade."), (rd(math.degrees(math.atan(100 / g))), "wrong-angle"), (rd(g), "arith", "The grade is a ratio of two lengths, not an angle.")],
             f"The rise is opposite the angle and the horizontal distance is adjacent to it, so $\\tan \\theta = \\frac{{{g}}}{{100}}$ and $\\theta = \\tan^{{-1}}({g/100:g}) \\approx {k}^\\circ$.",
             "Which ratio uses the vertical side and the horizontal side?", [near(f"atan(Rational({g},100))*180/pi", k)], f=dm)


@FF.kind("multi-step", 3, [(3, 4, 5, Q(5), 60), (5, 12, 13, Q("6.5"), 75), (8, 15, 17, Q("8.5"), 40)])
def _(p, q, r, v, h):
    path = Q(h * r, p)
    t = path / v
    assert t.q == 1
    V = f"{float(v):g}"
    return N(f"A drone starts from the ground and flies along a straight line at ${V}$ meters per second. The line makes an angle $\\theta$ with the ground, and $\\tan \\theta = \\frac{{{p}}}{{{q}}}$. After how many seconds is the drone ${h}$ m above the ground?", t,
             [(Q(h) / v, "arith", "The drone does not fly straight up. Find the length of its path first."), (Q(h * q, p) / v, "wrong-ratio", "The horizontal distance was used in place of the path."), (path, "stops-early", "That is the length of the path in meters.")],
             f"A triangle with legs ${p}$ and ${q}$ has hypotenuse ${r}$, so $\\sin \\theta = \\frac{{{p}}}{{{r}}}$. The path is ${h} \\div \\frac{{{p}}}{{{r}}} = {path}$ m, and ${path} \\div {V} = {t}$ seconds.",
             "Find $\\sin \\theta$ from $\\tan \\theta$, then the length of the path.", [f"Eq({h}/sin(atan(Rational({p},{q})))/{S(v)}, {t})"])


@FF.kind("explain", 2, [("Find the length of the string, in meters.", 40, Q("1.5"), "s"), ("How many meters above the ground is the hand that holds the string?", 25, Q("1.2"), "h"), ("Find the greatest height, in meters, that the kite can reach with this string.", 30, Q("1.4"), "m")])
def _(q, n, h, k):
    H = f"{float(h):g}"
    tot = f"{float(n + h):g}"
    key = {"s": str(n), "h": H, "m": tot}[k]
    why = {"s": f"In a right triangle the side opposite $\\theta$ is the hypotenuse times $\\sin \\theta$. So ${n}$ is the hypotenuse, the string.",
           "h": f"${n}\\sin \\theta$ is the height of the kite above the hand. The ${H}$ m that is added is the height of the hand.",
           "m": f"$\\sin \\theta$ is at most $1$, when the string is vertical. Then the height is ${n} + {H} = {tot}$."}[k]
    ow = {"s": {H: "That is the height of the hand above the ground.", tot: "The two numbers in the formula mean different things and are not added here."},
          "h": {str(n): "That is the length of the string.", tot: "That is the greatest possible height of the kite."},
          "m": {str(n): "The height of the hand was left out.", H: "That is the height of the hand above the ground."}}[k]
    return N(f"A child holds a kite on a straight string that makes an angle $\\theta$ with the horizontal. Its height above the ground, in meters, is ${H} + {n}\\sin \\theta$. {q}", key,
             [(a, "stops-early", b) for a, b in ow.items()] + [(f"{float(n - h):g}", "arith", "Nothing is subtracted in this formula."), (f"{float(Q(n, 2) + h):g}", "arith", "That is the height for one special angle, $30^\\circ$.")],
             why, "Draw a horizontal line through the hand. Which part of the height is above it?", {"s": [f"Eq((({S(h)}+{n}*sin(pi/6))-{S(h)})/sin(pi/6), {n})"], "h": [f"Eq({S(h)}+{n}*sin(0), {S(h)})"], "m": [f"Eq({S(h)}+{n}*sin(pi/2), {S(n+h)})"]}[k], f=dm)


# ---------------------------------------------------------------- G
G = Part("G", 2, "Repair the reasoning", "Find the step that is not true, then give the correct value.",
         "Recognize a wrong use of a ratio and correct it.",
         "Test a claim with a triangle you know, such as 3-4-5 or a special triangle.")


@G.kind("find-the-mistake", 2, [(7, 25, "Temuulen"), (9, 41, "Priya"), (12, 37, "Marco")])
def _(p, q, nm):
    r = int(rt(q * q - p * p))
    return N(f"$A$ and $B$ are the acute angles of a right triangle, and $\\sin A = \\frac{{{p}}}{{{q}}}$. {nm} says that $\\sin B = 1 - \\frac{{{p}}}{{{q}}} = \\frac{{{q-p}}}{{{q}}}$. Find the correct value of $\\sin B$.", Q(r, q),
             [(Q(p, q), "equal-angles", "The angles $A$ and $B$ are different, so their sines are different."), (Q(q - p, q), "arith", "This repeats the mistake. The angles add up to $90^\\circ$, but the sines do not add up to $1$."), (Q(r, p), "wrong-ratio"), (Q(q, r), "flipped")],
             f"The sides are ${p}$, ${q}$ and $\\sqrt{{{q}^2 - {p}^2}} = {r}$. The side opposite $B$ is ${r}$, so $\\sin B = \\frac{{{r}}}{{{q}}}$.",
             "Find the third side of a triangle with this ratio.", [f"Eq(cos(asin(Rational({p},{q}))), Rational({r},{q}))"])


@G.kind("find-the-mistake", 2, [(20, 35), (12, 45), (50, 25)])
def _(n, a):
    good, bad = rd(n * sin_(a)), rd(n * math.sin(a))
    return N(f"A ladder ${n}$ ft long makes an angle of ${a}^\\circ$ with the ground. Dana types ${n}\\sin({a})$ and gets ${bad}$ for the height of its top, in feet. Her calculator was in radian mode. Find the correct height to the nearest tenth of a foot.", good,
             [(rd(n * cos_(a)), "wrong-ratio"), (abs(bad), "radians", "Removing the minus sign does not repair the result. The mode has to be changed." if bad < 0 else "This repeats the mistake. The mode has to be changed."), (rd(n * tan_(a)), "wrong-ratio"), (rd(n * a / 90), "proportional")],
             f"In degree mode ${n}\\sin {a}^\\circ \\approx {good}$. {'The result with a minus sign could not be a height.' if bad < 0 else 'The setup was right and only the mode was wrong.'}",
             "The formula is right. Change the mode to degrees.", [near(f"{n}*sin({a}*pi/180)", good), near(f"{n}*sin({a})", bad)], f=dm)


@G.kind("find-the-mistake", 2, [("\\sin", 30, "\\frac{1}{2}", 60, "1", "twice"), ("\\tan", 30, "\\frac{\\sqrt{3}}{3}", 60, "\\frac{2\\sqrt{3}}{3}", "twice"), ("\\cos", 60, "\\frac{1}{2}", 30, "\\frac{1}{4}", "half")])
def _(f, a, va, b, claim, w):
    fn = f[1:]
    v = getattr(sp, fn)(sp.pi * b / 180)
    ve = getattr(sp, fn)(sp.pi * a / 180)
    c = 2 * ve if w == "twice" else ve / 2
    return N(f"Leo knows that ${f} {a}^\\circ = {va}$. The angle ${b}^\\circ$ is {w} as large, so he writes ${f} {b}^\\circ = {claim}$. Find the correct exact value of ${f} {b}^\\circ$.", v,
             [(c, "proportional", "This repeats the mistake. The ratio is not proportional to the angle."), (ve, "equal-angles", "Different acute angles have different values."), (rt(2) / 2, "wrong-special"), (1 / v, "flipped")],
             f"Use the triangle with sides $1$, $\\sqrt{{3}}$ and $2$. For the ${b}^\\circ$ angle, ${f} {b}^\\circ = {L(v)}$. The ratio is not proportional to the angle.",
             "Draw the $30^\\circ$-$60^\\circ$-$90^\\circ$ triangle with sides $1$, $\\sqrt{3}$ and $2$.", [f"Eq({fn}({b}*pi/180), {v})", f"Ne({fn}({b}*pi/180), {c})"])


@G.kind("explain", 2, [("The sum of the lengths of the two legs of a right triangle is greater than the length of the hypotenuse.", "Always", "Only when the legs are equal", "Try to make a triangle in which the two legs together are not longer than the hypotenuse. Is it possible?", "The hypotenuse is the straight path between two corners, and the two legs together are a longer path between them. Also $(a+b)^2 = a^2 + 2ab + b^2 > c^2$."),
                       ("The tangent of an acute angle of a right triangle is greater than $1$.", "Sometimes", "Only when the triangle is large", "Try the triangle 3-4-5 from both of its acute angles.", "The tangent is greater than $1$ when the opposite leg is longer than the adjacent leg, so for angles over $45^\\circ$. For smaller angles it is less than $1$."),
                       ("The sine of an acute angle of a right triangle is greater than $1$.", "Never", "Only for angles over $45^\\circ$", "Which side of a right triangle is the longest?", "The sine is a leg divided by the hypotenuse. The hypotenuse is the longest side, so the sine is always less than $1$.")])
def _(s, a, extra, hint, why):
    return E(f"Is this statement true always, sometimes or never? “{s}” Answer with one word.", a, [(w, "example") for w in ("Always", "Sometimes", "Never") if w != a] + [(extra, "example")], why, hint, None)


# ---------------------------------------------------------------- H
H = Part("H", 3, "Letters, solids and hidden triangles", "Write what you know as equations first. The numbers come last.",
         "Work with ratios given by letters and with right triangles inside larger figures.",
         "For complementary angles $x$ and $y$: $\\sin y^\\circ = \\cos x^\\circ$, and $\\sin^2 x^\\circ + \\cos^2 x^\\circ = 1$ by the Pythagorean theorem.")


@H.kind("multi-step", 3, [(5, 12, 13), (3, 4, 5), (20, 21, 29)])
def _(p, q, r):
    return N(f"$x$ and $y$ are positive numbers with $x + y = 90$. $\\sin x^\\circ = {p}a$ and $\\sin y^\\circ = {q}a$, where $a > 0$. Find $a$ as a fraction.", Q(1, r),
             [(Q(1, p + q), "arith", "The two sines do not add up to $1$. Their squares do."), (Q(90, p + q), "proportional", "The sines are not the angles, so they do not add up to $90$."), (Q(1, r * r), "no-root", "That is $a^2$."), (Q(p, r), "stops-early", "That is $\\sin x^\\circ$.")],
             f"$x$ and $y$ are the acute angles of a right triangle, so its legs are in the ratio ${p} : {q}$ and the hypotenuse is ${r}$ on the same scale. Then $\\sin x^\\circ = \\frac{{{p}}}{{{r}}} = {p}a$ and $a = \\frac{{1}}{{{r}}}$.",
             "The two angles fit in one right triangle. What is the ratio of its legs?", [f"Eq(({p}*Rational(1,{r}))**2+({q}*Rational(1,{r}))**2, 1)"])


@H.kind("explain", 3, [(20, "\\cos 20^\\circ", 0), (25, "\\tan 65^\\circ", 1), (40, "\\tan 40^\\circ", 2)])
def _(a, ask, w):
    root = "\\sqrt{1 - k^2}"
    ans = [root, f"\\frac{{{root}}}{{k}}", f"\\frac{{k}}{{{root}}}"][w]
    ex = ["sqrt(1-k**2)", "sqrt(1-k**2)/k", "k/sqrt(1-k**2)"][w]
    fn = [f"cos({a}*pi/180)", f"tan({90-a}*pi/180)", f"tan({a}*pi/180)"][w]
    bad = [("1 - k", "arith", "Sine and cosine of one angle do not add up to $1$. Their squares do."), (f"\\frac{{k}}{{{root}}}" if w != 2 else f"\\frac{{{root}}}{{k}}", "flipped" if w else "wrong-ratio"), ("\\sqrt{1 + k^2}", "leg-as-hyp"), ("\\frac{1}{k}", "flipped")]
    last = [f"So $\\cos {a}^\\circ = \\frac{{{root}}}{{1}} = {root}$.", f"The other acute angle is ${90-a}^\\circ$. Its opposite side is ${root}$ and its adjacent side is $k$, so $\\tan {90-a}^\\circ = {ans}$.", f"So $\\tan {a}^\\circ = {ans}$."][w]
    return E(f"$\\sin {a}^\\circ = k$. Write ${ask}$ in terms of $k$ only.", f"${ans}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"Take a right triangle with hypotenuse $1$. The side opposite ${a}^\\circ$ is $k$, so the side adjacent to it is ${root}$. {last}",
             f"Draw a right triangle with a ${a}^\\circ$ angle and hypotenuse $1$.", [f"Abs(N(({ex}).subs(k, sin({a}*pi/180)) - {fn})) < Rational(1,10**9)"])


@H.kind("direct", 3, [10, 12, 6])
def _(c):
    k = c * c // 2
    t = "\\sin \\theta \\cos \\theta"
    return E(f"A right triangle has a hypotenuse of length ${c}$ and an acute angle $\\theta$. Write the area of the triangle as an expression in $\\theta$.", f"${k}{t}$",
             [(f"${c*c}{t}$", "double", "The factor $\\frac{1}{2}$ of the area was forgotten."), (f"${c//2}{t}$", "arith", "Both legs contain the hypotenuse, so its length has to be squared."), (f"${k}\\tan \\theta$", "wrong-ratio")],
             f"The legs are ${c}\\sin \\theta$ and ${c}\\cos \\theta$. The area is $\\frac{{1}}{{2}} \\cdot {c}\\sin \\theta \\cdot {c}\\cos \\theta = {k}{t}$.",
             "Write both legs with the hypotenuse and $\\theta$.", [f"Eq(simplify(({c}*sin(t))*({c}*cos(t))/2 - {k}*sin(t)*cos(t)), 0)", f"Eq({k}*sin(pi/4)*cos(pi/4), Rational({c}**2,4))"])


@H.kind("multi-step", 3, [(6, 8), (9, 12), (12, 16)])
def _(a, b):
    c = int(rt(a * a + b * b))
    vals = [n for n in range(b, a + b) if n * n > a * a + b * b]
    k = len(vals)
    assert vals == list(range(c + 1, a + b))
    return N(f"A triangle has sides ${a}$, ${b}$ and $n$, where $n$ is a whole number and the angle opposite $n$ is obtuse. How many values of $n$ are possible?", k,
             [(k + 1, "end-count", f"For $n = {c}$ the angle is a right angle, and for $n = {a+b}$ there is no triangle."), (k + 2, "end-count", f"For $n = {c}$ the angle is a right angle, and for $n = {a+b}$ there is no triangle."), (a + b - 1 - (b - a), "arith", "Those are all the triangles. The angle opposite $n$ also has to be obtuse."), (c, "stops-early")],
             f"If the angle were $90^\\circ$, $n$ would be $\\sqrt{{{a}^2 + {b}^2}} = {c}$. A larger angle needs a longer side, so $n > {c}$. Two sides together are longer than the third, so $n < {a+b}$. That leaves ${c+1}$ to ${a+b-1}$: ${k}$ values.",
             f"What would $n$ be if the angle were exactly $90^\\circ$?", [f"Eq(({a}+{b}-1) - sqrt({a}**2+{b}**2), {k})"])


@H.kind("figure", 3, [(1, 3, 3, 4, 20), (1, 2, 2, 1, 18), (1, 4, 2, 3, 20)])
def _(p, q, r, s, d):
    ca, cd = Q(q, p), Q(s, r)
    h = d / (ca - cd)
    fr = lambda a, b: L(Q(a, b))
    return N(f"$A$, $D$ and $C$ are on level ground and $BC$ is a vertical tower. $AD = {d}$ m, $\\tan A = {fr(p, q)}$ and $\\tan \\angle BDC = {fr(r, s)}$. Find the height of the tower in meters.", h,
             [(d * Q(p, q), "arith", "$AD$ is only a part of the side adjacent to angle $A$."), (d * Q(r, s), "arith", "$AD$ is not a side of triangle $BDC$."), (h * cd, "stops-early", "That is the distance $DC$."), (d * (Q(r, s) - Q(p, q)), "arith", "Subtract the distances, not the tangents.")],
             f"Let $BC = h$. Then $AC = {L(ca) if ca != 1 else ''}h$ and $DC = {L(cd)}h$. The difference is $AD$: ${L(ca)}h - {L(cd)}h = {d}$, so $h = {L(h)}$.",
             "Write $AC$ and $DC$ in terms of the height $h$.", [f"Eq({h}*Rational({q},{p}) - {h}*Rational({s},{r}), {d})"],
             draw({"A": (0, 0), "D": (d, 0), "C": (h * ca, 0), "B": (h * ca, h)}, [seg("A", "D", f"{d} m"), seg("D", "C"), seg("C", "B"), seg("A", "B"), seg("D", "B"), ang("C", "D", "B", right=True)], show="ABCD"))


@H.kind("figure", 3, [(6, 8, 5), (3, 4, 12), (9, 12, 10)])
def _(w, l, h):
    d = int(rt(w * w + l * l))
    x, y = w * .35, w * .42
    P0 = {"A": (0, 0), "B": (l, 0), "C": (l + x, y), "D": (x, y), "E": (0, h), "F": (l, h), "G": (l + x, h + y), "H": (x, h + y)}
    v = Q(h, d)
    return N(f"A rectangular box has base $ABCD$ with $AB = {l}$ and $BC = {w}$, and height $CG = {h}$. Find the tangent of the angle between the diagonal $AG$ and the base, as a fraction.", v,
             [(Q(h, l), "arith", "The angle lies in the triangle $ACG$, so the adjacent side is the diagonal $AC$ of the base."), (Q(d, h), "flipped"), (Q(h, l + w), "add-lengths"), (h / rt(d * d + h * h), "wrong-ratio")],
             f"The diagonal of the base is $AC = \\sqrt{{{l}^2 + {w}^2}} = {d}$. Triangle $ACG$ has a right angle at $C$, so the tangent of angle $GAC$ is $\\frac{{CG}}{{AC}} = {'' if math.gcd(h, d) == 1 else f'{chr(92)}frac{{{h}}}{{{d}}} = '}{L(v)}$.",
             "Draw the diagonal $AC$ of the base. Which right triangle contains $AG$?", [f"Eq({h}/sqrt({l}**2+{w}**2), {S(v)})"],
             draw(P0, [seg("A", "B", str(l)), seg("B", "C", str(w)), seg("C", "D", dashed=True), seg("D", "A", dashed=True), seg("A", "E"), seg("B", "F"), seg("C", "G", str(h)), seg("D", "H", dashed=True), seg("E", "F"), seg("F", "G"), seg("G", "H"), seg("H", "E"), seg("A", "G", color="accent")], show="ABCDG", height=200))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Each problem has a short solution. Look for the right triangle that makes it short.",
         "Combine the ideas of this unit in problems with several steps.",
         "Add a line, reflect a point or name an unknown length, and then use the Pythagorean theorem or equal ratios.")


@X.kind("modelling", 4, [(3, 5, 6), (4, 5, 12), (3, 7, 24)])
def _(a, b, d):
    x = int(rt((a + b)**2 + d * d))
    return N(f"A tent at $A$ is ${a}$ km from a straight river and a camp at $B$ is ${b}$ km from it, on the same side. The points of the river nearest to them, $C$ and $D$, are ${d}$ km apart. Find the length of the shortest path from $A$ to the river and then to $B$, in kilometers.", x,
             [(a + d + b, "add-lengths", "That is the path through $C$ and $D$. A slanted path is shorter."), (rt((b - a)**2 + d * d), "arith", "That is the straight distance from $A$ to $B$. It does not touch the river."), (a + rt(b * b + d * d), "arith", "This path meets the river at $C$. Another meeting point is better.")],
             f"Reflect $A$ across the river to get $A'$. The path from $A$ to the river has the same length as from $A'$, so the shortest path is the straight segment $A'B$. Its legs are ${d}$ and ${a} + {b} = {a+b}$, and $\\sqrt{{{d}^2 + {a+b}^2}} = {x}$.",
             "Reflect $A$ across the line of the river. How long is a path that starts at the reflected point?", [f"Eq(sqrt({d}**2+({a}+{b})**2), {x})", f"Eq(sqrt({a}**2+({d}*Rational({a},{a+b}))**2)+sqrt({b}**2+({d}*Rational({b},{a+b}))**2), {x})"],
             draw({"C": (0, 0), "D": (d, 0), "A": (0, a), "B": (d, b), "l": (-d * .12, 0), "r": (d * 1.12, 0)}, [seg("l", "r", color="accent"), seg("A", "C", str(a), dashed=True), seg("B", "D", str(b), dashed=True), {"kind": "segment", "from": "C", "to": "D", "label": str(d), "bare": True}], show="ABCD"))


@X.kind("figure", 4, [(3, 6), (12, 4), (10, 15)])
def _(a, b):
    s = Q(a * b, a + b)
    return N(f"A square has one corner at the right angle of the triangle shown and the opposite corner on the hypotenuse. The legs of the triangle are ${b}$ and ${a}$. Find the side length of the square.", s,
             [(Q(min(a, b), 2), "half", "The corner of the square is not the midpoint of the hypotenuse."), (Q(a * b, 2 * (a + b)), "half"), (rt(Q(a * b, 2)), "arith", "The area of the square is not the area of the triangle."), (Q(a + b, 4), "arith")],
             f"Let the side be $s$. The small triangle at one end of the leg ${b}$ has legs $s$ and ${b} - s$, and it is similar to the large one: $\\frac{{s}}{{{b} - s}} = \\frac{{{a}}}{{{b}}}$. Then ${b}s = {a*b} - {a}s$, ${a+b}s = {a*b}$ and $s = {L(s)}$.",
             "The square leaves two small right triangles. They have the same angles as the large one.", [f"Eq(({s})/({b}-({s})), Rational({a},{b}))"],
             draw({"o": (0, 0), "a": (b, 0), "b": (0, a), "p": (s, 0), "q": (s, s), "r": (0, s)}, [seg("o", "a", str(b)), seg("o", "b", str(a)), seg("a", "b"), polygon("o", "p", "q", "r", fill=True, color="accent"), ang("o", "a", "b", right=True)]))


@X.kind("multi-step", 4, [(25, 56), (29, 70), (41, 90)])
def _(c, per):
    s = per - c
    ar = Q(s * s - c * c, 4)
    return N(f"A right triangle has hypotenuse ${c}$ and perimeter ${per}$. Find its area.", ar,
             [(2 * ar, "double", "That is the product of the legs."), (4 * ar, "arith", "That is $2ab$, four times the area."), (Q(s * c, 2), "arith", "The hypotenuse is not the height of the triangle."), (Q(s * s, 8), "arith", "This is only true when the legs are equal.")],
             f"The legs satisfy $a + b = {per} - {c} = {s}$ and $a^2 + b^2 = {c}^2 = {c*c}$. Since $(a + b)^2 = a^2 + b^2 + 2ab$, $2ab = {s*s} - {c*c} = {s*s-c*c}$. The area is $\\frac{{1}}{{2}}ab = {L(ar)}$.",
             "You do not need the legs. Square $a + b$ and look for $ab$.", [f"Eq((({per}-{c})**2-{c}**2)/4, {ar})"])


@X.kind("figure", 5, [(8, 10), (15, 17), (24, 25)])
def _(w, d):
    # rectangle AB = w (vertical), AD = d; D is folded to F on BC; E on CD
    bf = int(rt(d * d - w * w))
    fc = d - bf
    x = Q(w * w - fc * fc, 2 * w)
    f = lambda v: f"${v:g}$" if not isinstance(v, sp.Basic) else m(v) if v.is_Integer else f"${float(v):g}$"
    return N(f"A sheet of paper $ABCD$ is a rectangle with $AB = {w}$ and $AD = {d}$. It is folded along $AE$ so that corner $D$ lands on point $F$ of side $BC$. Find $CE$.", x,
             [(w - x, "stops-early", "That is $DE$, which equals $EF$."), (Q(w, 2), "half", "The fold does not go through the midpoint of $CD$."), (fc, "stops-early", "That is $FC$."), (bf, "stops-early", "That is $BF$.")],
             f"Folding keeps lengths, so $AF = AD = {d}$ and $BF = \\sqrt{{{d}^2 - {w}^2}} = {bf}$, which leaves $FC = {fc}$. Let $CE = x$. Then $EF = DE = {w} - x$ and $x^2 + {fc}^2 = ({w} - x)^2$. So ${2*w}x = {w*w - fc*fc}$ and $x = {f(x)[1:-1]}$.",
             "Folding does not change lengths: $AF = AD$ and $EF = ED$.", [f"Eq(({x})**2 + ({d}-sqrt({d}**2-{w}**2))**2, ({w}-({x}))**2)"],
             draw({"A": (0, w), "B": (0, 0), "C": (d, 0), "D": (d, w), "F": (bf, 0), "E": (d, x)}, [seg("A", "B", str(w)), seg("B", "F"), seg("F", "C"), seg("C", "E"), seg("E", "D", dashed=True), seg("A", "D", str(d), dashed=True), seg("A", "E", color="accent"), seg("A", "F"), seg("F", "E")], show="ABCDEF", height=200), f=f)


PARTS = [A, B, C, D, EE, FF, G, H, X]
