# -*- coding: utf-8 -*-
"""IB Mathematics AA HL · Geometry and trigonometry (the additional higher level content).

Skill: use sec, csc, cot and the inverse functions with their ranges, compound and
double angles and symmetry to find exact values and whole solution sets; then use
the scalar product, the vector product and the equations of lines and planes to
find points, angles, distances and areas in space.
What goes wrong: a reciprocal taken for an inverse, the sign from the quadrant
lost, one solution given for all, AB found as a - b, only two of three components
tested, a parallelogram given for a triangle, cosine used between a line and a
plane.
Can do it: turn a condition in words (touches, contains, is equidistant, is
perpendicular) into one equation in the parameter, and choose the product that
answers the question.
"""
import math
import re
from decimal import ROUND_HALF_UP, Decimal

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, ang, br, curve, geo_fig, plane, polygon, pt, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "geometry-and-trigonometry", "ibhl-gt"
TITLE = "Geometry & Trigonometry (AHL)"
BLURB = "Reciprocal and inverse trigonometric functions, compound and double angles, symmetry and complete solution sets, then vectors in space: scalar and vector products, lines, planes, and the angles, distances and intersections between them."
MASTERY = {
    "skill": "Find exact values and complete solution sets with the reciprocal, inverse and compound angle results, and use vectors to find points, angles, areas and distances for lines and planes in space.",
    "mistakes": [
        "Confusing a reciprocal such as $\\sec x$ with an inverse such as $\\arccos x$, or leaving the range of the inverse function.",
        "Giving one solution of a trigonometric equation when the interval contains several.",
        "Calling lines intersecting after two of the three component equations.",
        "Giving the area of the parallelogram when the triangle is asked.",
        "Using cosine with the normal for the angle between a line and a plane.",
    ],
    "canDo": "Turn a condition such as lies in, is perpendicular to or is reflected in into an equation, choose the right product of vectors, and give every solution in exact form.",
}
WHY.update({
    "quadrant": "The size is right but the sign is wrong. Look at the quadrant again.",
    "not-flipped": "This is the reciprocal of the value that is asked.",
    "other-ratio": "That is a different ratio of the same angle.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "one-only": "There are more solutions in the interval. Use the symmetry of the graph.",
    "extra": "Not all of these satisfy the original equation. Substitute them.",
    "wrong-pair": "The second solution comes from the wrong symmetry. Think of the graph of this function.",
    "flip": "The inequality points the wrong way. Test one value.",
    "end-value": "Look at the end values again.",
    "one-side": "Only one of the two boundaries is used.",
    "range": "This value is outside the range of the inverse function.",
    "formula-sign": "One sign in the compound angle identity is wrong.",
    "not-linear": "The function was applied to each angle separately. A trigonometric function of a sum is not the sum of two values.",
    "sign": "One sign is wrong. Check the calculation again.",
    "arith": "There is a mistake in the calculation. Check it again.",
    "swapped": "The two values are in the wrong order.",
    "reversed": "The vector points the opposite way. Subtract the start from the end.",
    "added": "The position vectors were added. A displacement is the end minus the start.",
    "no-root": "That is the square of the length. The square root still has to be taken.",
    "one-of-two": "There are two answers. One is missing.",
    "modulus": "This is the obtuse angle. Take the acute one.",
    "complement": "That is the complement of the angle.",
    "one-length": "The length of the vector was not used correctly.",
    "same-parameter": "The two lines need two different parameters.",
    "parallelogram": "That is the area of the parallelogram. The triangle is half of it.",
    "middle": "The middle component of the vector product has the wrong sign.",
    "normal": "The coefficients of the plane must be the components of a normal vector.",
    "constant": "The normal is right, but the constant is not. Substitute a point of the plane.",
    "half": "That is half of the answer.",
    "double": "That is twice the answer.",
    "example": "Look for one case that does not fit the statement.",
})
pi, rt = sp.pi, sp.sqrt
LA, MU = "\\lambda", "\\mu"


# --- helpers ---------------------------------------------------------------
def L(v):
    """A value in LaTeX, plus terms first."""
    v = sp.sympify(v)
    if v.is_Add:
        out = ""
        for t in sorted(v.args, key=lambda t: (t.could_extract_minus_sign(), not t.is_Rational, -float(abs(t)))):
            neg = t.could_extract_minus_sign()
            out += (" - " if neg else " + ") * bool(out) + ("-" if neg and not out else "") + L(-t if neg else t)
        return out
    return re.sub(r"^- ", "-", sp.latex(v)).replace(" \\sqrt", "\\sqrt").replace(" \\pi", "\\pi")


def m(v):
    return f"${L(v)}$"


def uniq(key, wrong, f=m):
    """Wrong values with their tags; those equal to the key, repeated or not real are dropped."""
    seen, out = [float(key)], []
    for w in wrong:
        if w[0] is None or not sp.sympify(w[0]).is_real:
            continue
        x = float(w[0])
        if any(abs(x - s) < 1e-9 for s in seen):
            continue
        seen.append(x)
        out.append((f(w[0]), *w[1:]))
    return out


def N(st, key, wrong, why, hint, check, fig=None, f=m):
    return E(st, f(key), uniq(key, wrong, f), why, hint, check, fig)


def dgm(v):
    return f"${L(v)}^\\circ$"


def sf(v, n=3):
    """v to n significant figures, as text; the rounding must be safe."""
    v = float(v)
    e = math.floor(math.log10(abs(v))) - n + 1
    u = abs(v) / 10.0**e
    assert abs(u - math.floor(u) - 0.5) > 0.03, ("rounding too close", v)
    return format(Decimal(repr(v)).quantize(Decimal(1).scaleb(e), ROUND_HALF_UP), "f")


def near(expr, txt):
    """txt is expr rounded to the places it shows."""
    d = len(txt.split(".")[1]) if "." in txt else 0
    return f"Abs(N({expr}) - {S(Q(txt))}) < {S(Q(1, 2 * 10**d))}"


def A3(st, key, wrong, why, hint, check, fig=None):
    """An angle in degrees to 3 significant figures; key and wrong are floats."""
    seen, out = {sf(key)}, []
    for w in wrong:
        t = sf(w[0])
        if t not in seen:
            seen.add(t)
            out.append((f"${t}^\\circ$", *w[1:]))
    return E(st, f"${sf(key)}^\\circ$", out, why, hint, check, fig)


def xs(v):
    return "$" + ",\\ ".join(L(x) for x in sorted(v, key=float)) + "$"


def V(v):
    return "\\begin{pmatrix} " + " \\\\ ".join(x if isinstance(x, str) else L(x) for x in v) + " \\end{pmatrix}"


def T(v):
    """A point or a vector on one line: (1, 2, 3)."""
    return "(" + ",\\ ".join(x if isinstance(x, str) else L(x) for x in v) + ")"


def tm(*v):
    return f"${T(v)}$"


def ct(c, s, first=False):
    """A term with its sign: ct(-1, 'x') -> '- x'."""
    t = ("" if abs(c) == 1 else L(abs(Q(c)))) + s
    return ("-" if c < 0 else "") + t if first else ("- " if c < 0 else "+ ") + t


def comb(cs, names):
    out = ""
    for c, s in zip(cs, names):
        if c:
            out += (" " if out else "") + ct(c, s, not out)
    return out


def ijk(v):
    return comb(v, ["\\mathbf{i}", "\\mathbf{j}", "\\mathbf{k}"])


def pl(n, d):
    """ax + by + cz = d; letters may stand for coefficients."""
    out = ""
    for c, x in zip(n, "xyz"):
        if isinstance(c, str):
            out += (" + " if out else "") + c + x
        elif c:
            out += (" " if out else "") + ct(c, x, not out)
    return f"{out} = {d if isinstance(d, str) else L(d)}"


def dot(u, v):
    return sum(Q(a) * Q(b) for a, b in zip(u, v))


def cross(u, v):
    return tuple(Q(x) for x in (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]))


def add(u, v, k=1):
    return tuple(Q(a) + Q(k) * Q(b) for a, b in zip(u, v))


def sub(u, v):
    return add(u, v, -1)


def ln(u):
    return rt(dot(u, u))


def neg(u):
    return tuple(-Q(x) for x in u)


def prim(v):
    """The shortest whole-number vector in the direction of v."""
    k = sp.ilcm(*[Q(x).q for x in v])
    w = [int(Q(x) * k) for x in v]
    g = sp.igcd(*w)
    return tuple(int(x / g) for x in w)


def dots(u, v):
    """The scalar product written out."""
    return " + ".join(f"{br(a)} \\cdot {br(b)}" for a, b in zip(u, v))


def cosf(u, v, ab=False):
    d = abs(dot(u, v)) if ab else dot(u, v)
    return f"\\frac{{{L(d)}}}{{{L(ln(u))} \\cdot {L(ln(v))}}}"


def line(a, b, p=LA):
    return f"\\mathbf{{r}} = {V(a)} + {p}{V(b)}"


def Mx(v):
    return "Matrix([" + ",".join(S(x) for x in v) + "])"


def cdot(u, v, k):
    return f"Eq({Mx(u)}.dot({Mx(v)}), {S(k)})"


def cX(u, v, w):
    """u x v = w, component by component."""
    return [f"Eq({Mx(u)}.cross({Mx(v)})[{i}], {S(w[i])})" for i in range(3)]


def cang(u, v, txt, f="acos", ab=True):
    return near(f"{f}({'Abs' if ab else ''}({Mx(u)}.dot({Mx(v)}))/({Mx(u)}.norm()*{Mx(v)}.norm()))*180/pi", txt)


def cart(e, d):
    """Checks for a Cartesian equation: moving by d changes its three parts by the same amount."""
    p = [re.sub(r"(\d)([xyz])", r"\1*\2", re.sub(r"\\frac\{([^{}]+)\}\{(-?\d+)\}", r"(\1)/(\2)", x)) for x in e.split(" = ")]
    z, o = f"[(x,{d[0]}),(y,{d[1]}),(z,{d[2]})]", "[(x,0),(y,0),(z,0)]"
    df = [f"(({x}).subs({z}) - ({x}).subs({o}))" for x in p]
    return [f"Eq({df[0]}, {df[1]})", f"Eq({df[1]}, {df[2]})"]


def deg_(c, f=math.acos):
    return math.degrees(f(float(c)))


def ov(s):
    return f"\\overrightarrow{{{s}}}"


# --- figures ---------------------------------------------------------------
def draw(pts, objs, show=(), height=190, size=9):
    xy = [(float(x), float(y)) for x, y in pts.values()]
    w = max(max(x for x, _ in xy) - min(x for x, _ in xy), max(y for _, y in xy) - min(y for _, y in xy))
    k = size / w
    return geo_fig({i: (float(x) * k, float(y) * k) for i, (x, y) in pts.items()}, objs, show=show, height=height)


def pr(p):
    """Space to paper: x comes towards the reader, y goes right, z goes up."""
    x, y, z = map(float, p)
    return y - 0.5 * x, z - 0.38 * x


def cub(a, b, c):
    return dict(O=(0, 0, 0), A=(a, 0, 0), B=(a, b, 0), C=(0, b, 0), D=(0, 0, c), E=(a, 0, c), F=(a, b, c), G=(0, b, c))


def box(a, b, c, extra=(), more=None, height=210):
    """The cuboid OABCDEFG with O at the back, hidden edges dashed."""
    v = {**cub(a, b, c), **(more or {})}
    e = [seg("O", x, dashed=True) for x in "ACD"] + [seg(*x) for x in ("AB", "BC", "DE", "EF", "FG", "GD", "AE", "BF", "CG")]
    return draw({k: pr(p) for k, p in v.items()}, [*e, *extra], show=list(v), height=height)


CUB = "The cuboid $OABCDEFG$ has $O$ at the origin, and $OA$, $OC$ and $OD$ lie along the positive $x$, $y$ and $z$ axes. "


def dims(a, b, c):
    return f"$OA = {a}$, $OC = {b}$ and $OD = {c}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, "Secant, cosecant and cotangent", "Name the ratio that is turned upside down. Then look at the quadrant for the sign.",
         "Find values of sec, csc and cot, use their Pythagorean identities and read their graphs.",
         "$\\sec\\theta = \\frac{1}{\\cos\\theta}$, $\\csc\\theta = \\frac{1}{\\sin\\theta}$, $\\cot\\theta = \\frac{\\cos\\theta}{\\sin\\theta}$. Also $1 + \\tan^2\\theta = \\sec^2\\theta$ and $1 + \\cot^2\\theta = \\csc^2\\theta$.")


@A.kind("figure", 1, [(-3, 4, "sec"), (2, -1, "csc"), (-2, -3, "cot")])
def _(x, y, f):
    r = rt(x * x + y * y)
    val = dict(sec=r / x, csc=r / y, cot=Q(x, y), tan=Q(y, x))
    k = val[f]
    how = dict(sec=f"\\frac{{r}}{{x}} = \\frac{{{L(r)}}}{{{x}}}", csc=f"\\frac{{r}}{{y}} = \\frac{{{L(r)}}}{{{y}}}", cot=f"\\frac{{x}}{{y}} = \\frac{{{x}}}{{{y}}}")[f]
    return N(f"The angle $\\theta$ is measured anticlockwise from the positive $x$-axis to $OP$. The point $P$ is shown on the grid. Find the exact value of $\\{f}\\theta$.", k,
             [(1 / k, "not-flipped"), (-k, "quadrant"), (val["csc" if f != "csc" else "sec"], "other-ratio")],
             f"$P$ is ${pt(x, y)}$, so $r = OP = \\sqrt{{{x*x} + {y*y}}} = {L(r)}$. Then $\\{f}\\theta = {how} = {L(k)}$.",
             "Read the coordinates of $P$ and find $OP$. Which two of these three lengths does the ratio use?", [f"Eq(simplify({f}(atan2({y},{x})) - ({sp.sstr(k)})), 0)"],
             plane(x=(-5, 5), y=(-5, 5), paths=[[(0, 0), (x, y)]], points=[(0, 0, "O"), (x, y, "P")]))


@A.kind("multi-step", 2, [("sec", Q(17, 8), "1/v**2", "\\frac{3\\pi}{2} < \\theta < 2\\pi", "cot", Q(-8, 15), Q(-17, 15), "That is $\\csc\\theta$.", "$\\tan^2\\theta = \\sec^2\\theta - 1 = \\frac{225}{64}$. In this interval $\\tan\\theta$ is negative, so $\\tan\\theta = -\\frac{15}{8}$ and $\\cot\\theta = -\\frac{8}{15}$."),
                         ("csc", Q(-3), "(1-1/v**2)", "\\pi < \\theta < \\frac{3\\pi}{2}", "sec", -3 * rt(2) / 4, 2 * rt(2), "That is $\\cot\\theta$.", "$\\sin\\theta = -\\frac{1}{3}$, so $\\cos^2\\theta = 1 - \\frac{1}{9} = \\frac{8}{9}$. In this interval $\\cos\\theta$ is negative, so $\\cos\\theta = -\\frac{2\\sqrt{2}}{3}$ and $\\sec\\theta = -\\frac{3}{2\\sqrt{2}} = -\\frac{3\\sqrt{2}}{4}$."),
                         ("cot", Q(-2), "(v**2/(1+v**2))", "\\frac{\\pi}{2} < \\theta < \\pi", "csc", rt(5), -rt(5) / 2, "That is $\\sec\\theta$.", "$\\csc^2\\theta = 1 + \\cot^2\\theta = 1 + 4 = 5$. In this interval $\\sin\\theta$ is positive, so $\\csc\\theta = \\sqrt{5}$.")])
def _(g, v, c2, iv, f, k, o, ot, why):
    c2 = c2.replace("v", S(v))  # the square of the cosine
    sq = dict(cot="C/(1-C)", sec="1/C", csc="1/(1-C)")[f].replace("C", c2)
    return N(f"It is given that $\\{g}\\theta = {L(v)}$ and ${iv}$. Find the exact value of $\\{f}\\theta$.", k,
             [(-k, "quadrant"), (sp.radsimp(1 / sp.sympify(k)), "not-flipped"), (o, "other-ratio", ot)], why,
             "Use $\\sin^2\\theta + \\cos^2\\theta = 1$ or one of the two identities that come from it. Decide the sign last.", [f"Eq(simplify(({sp.sstr(k)})**2 - {sq}), 0)"])


@A.kind("direct", 2, [("(\\csc x - \\sin x)\\tan x", "\\cos x", "\\frac{1 - \\sin^2 x}{\\sin x} \\cdot \\frac{\\sin x}{\\cos x} = \\frac{\\cos^2 x}{\\cos x}", "(1/sin(x)-sin(x))*tan(x)", "cos(x)", ["\\sin x", "\\cos^2 x", "\\sec x"]),
                      ("\\frac{\\sec x - \\cos x}{\\tan x}", "\\sin x", "\\frac{1 - \\cos^2 x}{\\cos x} \\cdot \\frac{\\cos x}{\\sin x} = \\frac{\\sin^2 x}{\\sin x}", "(1/cos(x)-cos(x))/tan(x)", "sin(x)", ["\\cos x", "\\sin^2 x", "\\csc x"]),
                      ("\\csc x\\sec x - \\cot x", "\\tan x", "\\frac{1}{\\sin x\\cos x} - \\frac{\\cos x}{\\sin x} = \\frac{1 - \\cos^2 x}{\\sin x\\cos x}", "1/(sin(x)*cos(x))-cos(x)/sin(x)", "tan(x)", ["\\sin x", "\\tan^2 x", "\\cot x"])])
def _(e, a, st, s1, s2, w):
    return E(f"Simplify ${e}$. Write your answer as a single trigonometric function of $x$.", f"${a}$",
             [(f"${w[0]}$", "other-ratio", "Write everything with $\\sin x$ and $\\cos x$ and use $\\sin^2 x + \\cos^2 x = 1$ once more."), (f"${w[1]}$", "stops-early", "Test your result with one angle. The last fraction can still be simplified."), (f"${w[2]}$", "not-flipped")],
             f"In terms of sine and cosine: ${e} = {st} = {a}$.", "Write every ratio with $\\sin x$ and $\\cos x$.",
             [f"Eq(simplify(({s1} - {s2}).subs(x, pi/{k})), 0)" for k in (3, 4, 6)])


@A.kind("explain", 3, [("\\sec\\theta + \\tan\\theta", 4, "\\sec\\theta - \\tan\\theta", 0), ("\\csc\\theta + \\cot\\theta", 3, "\\csc\\theta", 1), ("\\sec\\theta + \\tan\\theta", Q(2, 5), "\\tan\\theta", 2)])
def _(e, k, f, w):
    k = Q(k)
    r = 1 / k
    key = [r, (k + r) / 2, (k - r) / 2][w]
    d = e.replace("+", "-")
    wr = [[(-k, "sign", "The difference is not the sum with a minus sign. Multiply the two and use the identity."), (-r, "sign"), ((k - r) / 2, "other-ratio", "That is $\\tan\\theta$.")],
          [(r, "stops-early", f"That is ${d}$."), (k + r, "double"), ((k - r) / 2, "other-ratio", "That is $\\cot\\theta$.")],
          [(-key, "sign"), ((k + r) / 2, "other-ratio", "That is $\\sec\\theta$."), (k - r, "double")]][w]
    p = "\\sec^2\\theta - \\tan^2\\theta" if "sec" in e else "\\csc^2\\theta - \\cot^2\\theta"
    end = ["", f" Add the two equations: $2\\csc\\theta = {L(k)} + {L(r)}$, so $\\csc\\theta = {L(key)}$.", f" Subtract the two equations: $2\\tan\\theta = {L(k)} - {L(r)}$, so $\\tan\\theta = {L(key)}$."][w]
    return N(f"It is given that ${e} = {L(k)}$. Find the exact value of ${f}$.", key, wr,
             f"$({e})({d}) = {p} = 1$, so ${d} = 1 \\div {L(k)} = {L(r)}$." + end,
             "Which identity is a difference of two squares?", [f"Eq((({S(k)}+1/{S(k)})/2)**2 - (({S(k)}-1/{S(k)})/2)**2, 1)", f"Eq({['1/K', '(K+1/K)/2', '(K-1/K)/2'][w].replace('K', S(k))}, {S(key)})"])


@A.kind("multi-step", 3, [("2\\tan^2 x - 3\\sec x = 0", "2(s^2 - 1) - 3s = 0", "(2s + 1)(s - 2) = 0", "\\sec x", "The value $s = -\\frac{1}{2}$ is not possible, because $|\\sec x| \\ge 1$. So $\\sec x = 2$ and $\\cos x = \\frac{1}{2}$.",
                           [pi / 3, 5 * pi / 3], [([pi / 3], "one-only"), ([pi / 6, 5 * pi / 6], "other-ratio", "These come from $\\sin x = \\frac{1}{2}$. But $\\sec x$ belongs to cosine."), ([pi / 3, 2 * pi / 3], "wrong-pair")], "2*sin(x)**2-3*cos(x)"),
                          ("\\cot^2 x = \\csc x + 1", "s^2 - 1 = s + 1", "(s - 2)(s + 1) = 0", "\\csc x", "So $\\sin x = \\frac{1}{2}$ or $\\sin x = -1$.",
                           [pi / 6, 5 * pi / 6, 3 * pi / 2], [([pi / 6, 5 * pi / 6], "one-only", "The solution from $\\csc x = -1$ is missing."), ([pi / 3, pi, 5 * pi / 3], "other-ratio", "These come from cosine. But $\\csc x$ belongs to sine."), ([pi / 6, pi / 2, 5 * pi / 6], "sign", "Check the equation $\\sin x = -1$ again.")], "cos(x)**2-sin(x)-sin(x)**2"),
                          ("\\tan^2 x + 3\\sec x + 3 = 0", "s^2 - 1 + 3s + 3 = 0", "(s + 1)(s + 2) = 0", "\\sec x", "So $\\cos x = -1$ or $\\cos x = -\\frac{1}{2}$.",
                           [2 * pi / 3, pi, 4 * pi / 3], [([2 * pi / 3, 4 * pi / 3], "one-only", "The solution from $\\sec x = -1$ is missing."), ([7 * pi / 6, 3 * pi / 2, 11 * pi / 6], "other-ratio", "These come from sine. But $\\sec x$ belongs to cosine."), ([2 * pi / 3, pi], "one-only")], "sin(x)**2+3*cos(x)+3*cos(x)**2")])
def _(e, q, fac, f, mid, s, w, chk):
    i = "\\tan^2 x = \\sec^2 x - 1" if "sec" in f else "\\cot^2 x = \\csc^2 x - 1"
    return E(f"Solve the equation ${e}$ for $0 \\le x \\le 2\\pi$. Give all solutions.", xs(s), [(xs(a), *b) for a, *b in w],
             f"Use ${i}$ and let $s = {f}$: ${q}$, so ${fac}$. {mid} The solutions are {xs(s)}.",
             "Use an identity to get a quadratic equation in one ratio.", [f"Eq(({chk}).subs(x, {sp.sstr(a)}), 0)" for a in s])


@A.kind("figure", 2, [("sec", 2, 2, 90), ("csc", 3, 1, 90), ("sec", -1, 3, 60)])
def _(f, a, b, st):
    g = math.cos if f == "sec" else math.sin

    def h(x):
        c = g(math.radians(b * x))
        return None if abs(c) < 1e-9 else a / c
    asy = [Q(90 if f == "sec" else 0, b) + Q(180 * k, b) for k in range(2 * b + 1)]
    return E(f"The graph shows $y = a\\{f}(bx)$ for $0^\\circ \\le x \\le 360^\\circ$, where $a$ and $b$ are integers and $b > 0$. The dashed lines are asymptotes. Write down the pair $(a,\\ b)$.", f"${pt(a, b)}$",
             [(f"${pt(-a, b)}$", "sign", "Look at the branch nearest to $x = 0^\\circ$. Are its values of $y$ positive or negative?"), (f"${pt(a, 360 // b)}$", "stops-early", "The second number is the period, not $b$."), (f"${pt(a, 2 * b)}$", "double", "The graph repeats only after two branches, one up and one down. So $b$ is half of this.")],
             f"The branches turn at $y = {abs(a)}$ and $y = -{abs(a)}$. " + (f"At $x = 0^\\circ$ the value is $a\\sec 0^\\circ = a$, so $a = {a}$." if f == "sec" else f"Just to the right of $x = 0^\\circ$ the values of $y$ are positive, so $a = {a}$.") + f" The graph repeats after ${360//b}^\\circ$, so $b = \\frac{{360}}{{{360//b}}} = {b}$.",
             "Where are the turning points of the branches? After how many degrees does the picture repeat?", [f"Eq({a}*{f}({b}*({'0' if f == 'sec' else f'pi/{2*b}'})), {a})", f"Abs(N({f}({b}*(pi/7 + 2*pi/{b})) - {f}({b}*pi/7))) < 10**(-12)"],
             plane(x=(0, 360), y=(-5, 5), data=True, xLabel="x, degrees", yLabel="y", xStep=st, paths=curve(h, (0, 360), (-5, 5), 720), verticals=[dict(x=float(v), dashed=True) for v in asy if 0 < v < 360]))


@A.kind("explain", 2, [("\\sec x = k", 1, 0), ("3\\csc x = 2k", Q(3, 2), 0), ("2\\sec x + 1 = k", 2, 1)])
def _(e, a, c):
    lo, hi = c - Q(a), c + Q(a)
    i = lambda p, s, q: f"${rat(p)} {s} k {s} {rat(q)}$"
    f = "\\sec x" if "sec" in e else "\\csc x"
    ar, iso, sy = {1: ("k", "", "k"), Q(3, 2): ("\\frac{2k}{3}", "Here $\\csc x = \\frac{2k}{3}$. ", "2*k/3"), 2: ("\\frac{k - 1}{2}", "Here $\\sec x = \\frac{k - 1}{2}$. ", "(k-1)/2")}[a]
    return E(f"Find all values of the constant $k$ for which the equation ${e}$ has no solution. Write your answer as an inequality for $k$.", i(lo, "<", hi),
             [(i(lo, "\\le", hi), "end-value", f"At the end values the equation still has a solution, because ${f}$ can be $1$ and $-1$."), (f"$k < {rat(hi)}$", "one-side"), (f"$k > {rat(hi)}$", "flip", "For these values the equation has solutions.")],
             f"${f}$ takes every value with $|{f}| \\ge 1$ and no value between $-1$ and $1$. {iso}There is no solution when $-1 < {ar} < 1$" + ("." if a == 1 else f", which gives {i(lo, '<', hi)}."),
             f"Which values does ${f}$ never take?", [f"Eq(solveset(Abs({sy}) < 1, k, S.Reals), Interval.open({S(lo)}, {S(hi)}))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Inverse trigonometric functions", "An inverse function gives one angle, and that angle lies in a fixed range.",
         "Evaluate and combine arcsin, arccos and arctan, find domains, and solve equations with them.",
         "$-\\frac{\\pi}{2} \\le \\arcsin x \\le \\frac{\\pi}{2}$, $0 \\le \\arccos x \\le \\pi$ and $-\\frac{\\pi}{2} < \\arctan x < \\frac{\\pi}{2}$.")


@B.kind("direct", 1, [("cos", 7 * pi / 5, 3 * pi / 5, [2 * pi / 5, -3 * pi / 5], "$\\cos\\frac{7\\pi}{5} = \\cos\\left(2\\pi - \\frac{7\\pi}{5}\\right) = \\cos\\frac{3\\pi}{5}$, and $\\frac{3\\pi}{5}$ is between $0$ and $\\pi$."),
                      ("sin", 5 * pi / 7, 2 * pi / 7, [-2 * pi / 7, -5 * pi / 7], "$\\sin\\frac{5\\pi}{7} = \\sin\\left(\\pi - \\frac{5\\pi}{7}\\right) = \\sin\\frac{2\\pi}{7}$, and $\\frac{2\\pi}{7}$ is between $-\\frac{\\pi}{2}$ and $\\frac{\\pi}{2}$."),
                      ("tan", 4 * pi / 5, -pi / 5, [pi / 5, -4 * pi / 5], "$\\tan$ has period $\\pi$, so $\\tan\\frac{4\\pi}{5} = \\tan\\left(\\frac{4\\pi}{5} - \\pi\\right) = \\tan\\left(-\\frac{\\pi}{5}\\right)$, and $-\\frac{\\pi}{5}$ is between $-\\frac{\\pi}{2}$ and $\\frac{\\pi}{2}$.")])
def _(f, a, k, w, why):
    return N(f"Find the exact value of $\\arc{f}\\left(\\{f}{L(a)}\\right)$.", k,
             [(a, "range"), (w[0], "wrong-pair", f"This angle is in the range, but its {dict(sin='sine', cos='cosine', tan='tangent')[f]} has the opposite sign."), (w[1], "range")],
             why, "Which angle in the range of the inverse function has the same value?", [f"Abs(N(a{f}({f}({sp.sstr(a)})) - ({sp.sstr(k)}))) < 10**(-12)"])


@B.kind("direct", 2, [("\\sin\\left(\\arccos\\frac{2}{3}\\right)", rt(5) / 3, [(rt(13) / 3, "arith", "A sine cannot be larger than $1$. Subtract the squares."), (rt(5) / 2, "other-ratio", "That is the tangent of the angle."), (3 * rt(5) / 5, "not-flipped")], "Let $\\theta = \\arccos\\frac{2}{3}$. Then $\\cos\\theta = \\frac{2}{3}$ and $\\sin\\theta \\ge 0$, so $\\sin\\theta = \\sqrt{1 - \\frac{4}{9}} = \\frac{\\sqrt{5}}{3}$.", "sin(acos(Rational(2,3)))"),
                      ("\\tan\\left(\\arccos\\left(-\\frac{1}{3}\\right)\\right)", -2 * rt(2), [(2 * rt(2), "quadrant", "The angle is between $\\frac{\\pi}{2}$ and $\\pi$, so its tangent is negative."), (-rt(2) / 4, "not-flipped"), (2 * rt(2) / 3, "other-ratio", "That is the sine of the angle.")], "Let $\\theta = \\arccos\\left(-\\frac{1}{3}\\right)$, an angle between $\\frac{\\pi}{2}$ and $\\pi$. Then $\\sin\\theta = \\sqrt{1 - \\frac{1}{9}} = \\frac{2\\sqrt{2}}{3}$ and $\\tan\\theta = \\frac{\\sin\\theta}{\\cos\\theta} = -2\\sqrt{2}$.", "tan(acos(-Rational(1,3)))"),
                      ("\\cos\\left(\\arctan\\left(-\\frac{3}{2}\\right)\\right)", 2 * rt(13) / 13, [(-2 * rt(13) / 13, "quadrant", "The angle is between $-\\frac{\\pi}{2}$ and $0$, where cosine is positive."), (-3 * rt(13) / 13, "other-ratio", "That is the sine of the angle."), (rt(13) / 2, "not-flipped")], "Let $\\theta = \\arctan\\left(-\\frac{3}{2}\\right)$, an angle between $-\\frac{\\pi}{2}$ and $0$. Then $\\sec^2\\theta = 1 + \\frac{9}{4} = \\frac{13}{4}$ and $\\cos\\theta > 0$, so $\\cos\\theta = \\frac{2}{\\sqrt{13}} = \\frac{2\\sqrt{13}}{13}$.", "cos(atan(-Rational(3,2)))")])
def _(e, k, w, why, chk):
    return N(f"Find the exact value of ${e}$.", k, w, why, "Call the inside angle $\\theta$. In which quadrant is $\\theta$?", [f"Eq(simplify({chk} - ({sp.sstr(k)})), 0)"])


@B.kind("figure", 2, [("cos", 1, 2), ("sin", 2, 3), ("cos", 2, 4)])
def _(f, a, b):
    g = math.acos if f == "cos" else math.asin
    h = lambda x: a * math.degrees(g(max(-1.0, min(1.0, x / b))))
    path = [(round(x, 4), round(h(x), 3)) for x in (-b * math.cos(math.pi * i / 80) for i in range(81))]
    top = 180 * a if f == "cos" else 90 * a
    return E(f"The graph shows $y = a\\arc{f}\\left(\\frac{{x}}{{b}}\\right)$, where $a$ and $b$ are positive integers and $y$ is in degrees. Write down the pair $(a,\\ b)$.", f"${pt(a, b)}$",
             [(f"${pt(b, a)}$", "swapped"), (f"${pt(a, Q(1, b))}$", "not-flipped", "The graph ends where $\\frac{x}{b} = 1$, so $b$ is the last value of $x$ itself."), (f"${pt(a, 2 * b)}$", "double", "The domain goes from $-b$ to $b$. Its length is $2b$."), (f"${pt(2 * a, b)}$", "double", "Compare the highest value with the highest value of the inverse function itself.")],
             f"The domain is $-{b} \\le x \\le {b}$, and $\\frac{{x}}{{b}}$ goes from $-1$ to $1$, so $b = {b}$. The highest value of the inverse function is ${180 if f == 'cos' else 90}^\\circ$ and the graph reaches ${top}^\\circ$, so $a = {a}$.",
             "Look at the two ends of the graph.", [f"Eq({a}*a{f}({'-' if f == 'cos' else ''}Rational({b},{b}))*180/pi, {top})"],
             plane(x=(-b - 1, b + 1), y=(0, 180 * a) if f == "cos" else (-90 * a, 90 * a), data=True, xLabel="x", yLabel="y, degrees", yStep=90, paths=[path], points=[(-b, round(h(-b))), (b, round(h(b)))]))


@B.kind("reverse", 2, [("\\arcsin(2x - 5)", "2x - 5", 2, 3, [(4, 6, "arith", "Divide by $2$ at the end."), (-3, -2, "sign")], "Add $5$, then divide by $2$", "2*x-5"),
                       ("\\arccos\\left(\\frac{x + 1}{3}\\right)", "\\frac{x + 1}{3}", -4, 2, [(-2, 0, "arith", "The denominator $3$ was not used."), (-2, 4, "sign")], "Multiply by $3$, then subtract $1$", "(x+1)/3"),
                       ("\\arcsin(4 - x)", "4 - x", 3, 5, [(-5, -3, "sign"), (-3, 5, "arith", "Subtract $4$ in all three parts of the double inequality.")], "Subtract $4$, then multiply by $-1$, which reverses the inequality signs", "4-x")])
def _(e, u, lo, hi, w, how, chk):
    i = lambda a, b, s="\\le": f"${a} {s} x {s} {b}$"
    return E(f"Find the largest possible domain of $f(x) = {e}$. Write your answer as an inequality for $x$.", i(lo, hi),
             [(i(-1, 1), "stops-early", f"This is the condition for ${u}$, not for $x$."), *[(i(a, b), *t) for a, b, *t in w], (i(lo, hi, "<"), "end-value", "The inverse function is also defined at $1$ and at $-1$.")],
             f"The inverse function needs $-1 \\le {u} \\le 1$. {how}: {i(lo, hi)}.", "For which inputs is the inverse function defined?",
             [f"Eq(solveset(Abs({chk}) <= 1, x, S.Reals), Interval({lo}, {hi}))"])


@B.kind("multi-step", 3, [("\\sin(\\arctan x)", "", "\\frac{x}{\\sqrt{1 + x^2}}", ["\\frac{1}{\\sqrt{1 + x^2}}", "\\frac{x}{\\sqrt{1 - x^2}}", "\\frac{\\sqrt{1 + x^2}}{x}"], "Let $\\theta = \\arctan x$, so $\\tan\\theta = x$. A right-angled triangle with opposite side $x$ and adjacent side $1$ has hypotenuse $\\sqrt{1 + x^2}$, so $\\sin\\theta = \\frac{x}{\\sqrt{1 + x^2}}$.", "sin(atan(x))", "x/sqrt(1+x**2)", "That is the cosine of the angle."),
                          ("\\tan(\\arccos x)", ", where $0 < x \\le 1$,", "\\frac{\\sqrt{1 - x^2}}{x}", ["\\sqrt{1 - x^2}", "\\frac{\\sqrt{1 + x^2}}{x}", "\\frac{x}{\\sqrt{1 - x^2}}"], "Let $\\theta = \\arccos x$, so $\\cos\\theta = x$. A right-angled triangle with adjacent side $x$ and hypotenuse $1$ has opposite side $\\sqrt{1 - x^2}$, so $\\tan\\theta = \\frac{\\sqrt{1 - x^2}}{x}$.", "tan(acos(x))", "sqrt(1-x**2)/x", "That is the sine of the angle."),
                          ("\\cos(2\\arcsin x)", "", "1 - 2x^2", ["2x\\sqrt{1 - x^2}", "1 + 2x^2", "2x^2 - 1"], "Let $\\theta = \\arcsin x$, so $\\sin\\theta = x$. Then $\\cos 2\\theta = 1 - 2\\sin^2\\theta = 1 - 2x^2$.", "cos(2*asin(x))", "1-2*x**2", "That is the sine of the double angle.")])
def _(e, dom, a, w, why, s1, s2, o):
    return E(f"Express ${e}${dom} in terms of $x$, without trigonometric functions.", f"${a}$",
             [(f"${w[0]}$", "other-ratio", o), (f"${w[1]}$", "sign"), (f"${w[2]}$", *(("not-flipped",) if "frac" in a else ("sign", "The terms are in the wrong order. Test your expression at $x = 0$.")))],
             why, "Give the angle a name and draw a right-angled triangle, or use an identity.", [f"Eq(simplify(({s1} - ({s2})).subs(x, {v})), 0)" for v in ("Rational(3,5)", "Rational(1,2)")])


@B.kind("reverse", 3, [(1, -1, pi / 6, "\\arcsin x - \\arccos x"), (3, 1, 5 * pi / 6, "3\\arcsin x + \\arccos x"), (-2, 1, pi, "\\arccos x - 2\\arcsin x")])
def _(p, q, r, lhs):
    th = (r - q * pi / 2) / (p - q)
    k = sp.sin(th)
    return N(f"It is given that $\\arcsin x + \\arccos x = \\frac{{\\pi}}{{2}}$ for $-1 \\le x \\le 1$. Hence solve the equation ${lhs} = {L(r)}$.", k,
             [(sp.cos(th), "other-ratio", "This is the cosine of the angle, but the angle is $\\arcsin x$."), (th, "stops-early", "That is $\\arcsin x$. The question asks for $x$."), (-k, "sign")],
             f"Let $\\theta = \\arcsin x$. Then $\\arccos x = \\frac{{\\pi}}{{2}} - \\theta$, and the equation becomes ${L(p - q)}\\theta {'+' if q > 0 else '-'} \\frac{{\\pi}}{{2}} = {L(r)}$. So $\\theta = {L(th)}$ and $x = \\sin\\left({L(th)}\\right) = {L(k)}$.",
             "Use the given result to replace $\\arccos x$.", [f"Eq(simplify({p}*asin({sp.sstr(k)}) + ({q})*acos({sp.sstr(k)}) - {sp.sstr(r)}), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Compound and double angles", "Write the angle as a sum, a difference or a double. Read the identities from both sides.",
         "Use the compound and double angle identities for exact values, angles in figures and equations.",
         "$\\tan(A \\pm B) = \\frac{\\tan A \\pm \\tan B}{1 \\mp \\tan A\\tan B}$ and $\\tan 2A = \\frac{2\\tan A}{1 - \\tan^2 A}$. For cosine the sign in the middle changes.")


@C.kind("direct", 2, [("\\tan\\frac{7\\pi}{12}", "a + b\\sqrt{3}", "-2 - \\sqrt{3}", [("2 + \\sqrt{3}", "sign"), ("1", "formula-sign", "The denominator must be $1 - \\tan A\\tan B$, not $1 + \\tan A\\tan B$."), ("1 + \\sqrt{3}", "not-linear")], "$\\frac{7\\pi}{12} = \\frac{\\pi}{3} + \\frac{\\pi}{4}$, so $\\tan\\frac{7\\pi}{12} = \\frac{\\sqrt{3} + 1}{1 - \\sqrt{3}}$. Multiply top and bottom by $1 + \\sqrt{3}$: $\\frac{4 + 2\\sqrt{3}}{-2} = -2 - \\sqrt{3}$.", "tan(7*pi/12)", "-2-sqrt(3)"),
                      ("\\sec\\frac{\\pi}{12}", "\\sqrt{a} - \\sqrt{b}", "\\sqrt{6} - \\sqrt{2}", [("\\frac{\\sqrt{6} + \\sqrt{2}}{4}", "not-flipped"), ("\\sqrt{6} + \\sqrt{2}", "formula-sign"), ("2 - \\sqrt{2}", "not-linear")], "$\\cos\\frac{\\pi}{12} = \\cos\\left(\\frac{\\pi}{3} - \\frac{\\pi}{4}\\right) = \\frac{\\sqrt{2} + \\sqrt{6}}{4}$. So $\\sec\\frac{\\pi}{12} = \\frac{4}{\\sqrt{6} + \\sqrt{2}} = \\frac{4(\\sqrt{6} - \\sqrt{2})}{6 - 2} = \\sqrt{6} - \\sqrt{2}$.", "1/cos(pi/12)", "sqrt(6)-sqrt(2)"),
                      ("\\cos\\frac{11\\pi}{12}", "-\\frac{\\sqrt{a} + \\sqrt{b}}{4}", "-\\frac{\\sqrt{6} + \\sqrt{2}}{4}", [("\\frac{\\sqrt{6} + \\sqrt{2}}{4}", "sign"), ("\\frac{\\sqrt{6} - \\sqrt{2}}{4}", "formula-sign"), ("\\frac{\\sqrt{2} - 1}{2}", "not-linear")], "$\\frac{11\\pi}{12} = \\frac{2\\pi}{3} + \\frac{\\pi}{4}$, so $\\cos\\frac{11\\pi}{12} = -\\frac{1}{2} \\cdot \\frac{\\sqrt{2}}{2} - \\frac{\\sqrt{3}}{2} \\cdot \\frac{\\sqrt{2}}{2} = -\\frac{\\sqrt{6} + \\sqrt{2}}{4}$.", "cos(11*pi/12)", "-(sqrt(6)+sqrt(2))/4")])
def _(e, form, k, w, why, c1, c2):
    return E(f"Find the exact value of ${e}$. Give your answer in the form ${form}$, where $a$ and $b$ are integers.", f"${k}$", [(f"${a}$", *b) for a, *b in w], why,
             "Write the angle as a sum or a difference of two angles with known values.", [f"Abs(N({c1} - ({c2}))) < 10**(-12)"])


@C.kind("figure", 2, [(3, -1, 1, 1), (2, 0, -3, 5), (Q(1, 2), 2, -1, 2)])
def _(m1, b1, m2, b2):
    m1, m2 = Q(m1), Q(m2)
    raw = (m1 - m2) / (1 + m1 * m2)
    k = abs(raw)
    return N("The two lines in the figure meet at an acute angle $\\theta$. Find the exact value of $\\tan\\theta$.", k,
             [(m1 - m2, "not-linear", "The difference of the gradients is only the numerator."), (abs((m1 - m2) / (1 - m1 * m2)) if m1 * m2 != 1 else None, "formula-sign", "The denominator for a difference is $1 + \\tan A\\tan B$."), (abs((m1 + m2) / (1 - m1 * m2)), "formula-sign", "The angle between the lines is the difference of their two angles, not the sum."), (m1, "stops-early", "That is the gradient of one line.")],
             f"The gradients are ${L(m1)}$ and ${L(m2)}$. They are the tangents of the angles $\\alpha$ and $\\beta$ that the lines make with the positive $x$-axis. $\\tan(\\alpha - \\beta) = \\frac{{\\tan\\alpha - \\tan\\beta}}{{1 + \\tan\\alpha\\tan\\beta}} = ({L(m1)} - {br(m2)}) \\div (1 + {L(m1)} \\cdot {br(m2)}) = {L(raw)}$." + ("" if raw > 0 else f" An acute angle has a positive tangent, so $\\tan\\theta = {L(k)}$."),
             "A gradient is the tangent of the angle with the $x$-axis. Read both gradients.", [f"Eq(Abs(({S(m1)}-({S(m2)}))/(1+({S(m1)})*({S(m2)}))), {S(k)})"],
             plane(x=(-5, 5), y=(-5, 6), lines=[(m1, b1), (m2, b2)]))


@C.kind("figure", 2, [(2, 3, 6), (3, 6, 9), (3, 8, 6)])
def _(p, q, h):
    a, b = Q(p, h), Q(q, h)
    k = (a + b) / (1 - a * b)
    return N(f"In triangle $ABC$ the height from $A$ meets $BC$ at $D$. The lengths are $BD = {p}$, $DC = {q}$ and $AD = {h}$. Find the exact value of $\\tan B\\hat{{A}}C$.", k,
             [(a + b, "not-linear"), ((a + b) / (1 + a * b), "formula-sign"), ((b - a) / (1 + a * b), "formula-sign", "The two angles at $A$ have to be added, not subtracted.")],
             f"$\\tan B\\hat{{A}}D = \\frac{{{p}}}{{{h}}}$ and $\\tan D\\hat{{A}}C = \\frac{{{q}}}{{{h}}}$. The angle is their sum: $\\tan B\\hat{{A}}C = \\left(\\frac{{{p}}}{{{h}}} + \\frac{{{q}}}{{{h}}}\\right) \\div \\left(1 - \\frac{{{p}}}{{{h}}} \\cdot \\frac{{{q}}}{{{h}}}\\right) = {L(a + b)} \\div {L(1 - a*b)} = {L(k)}$.",
             "The height divides the angle at $A$ into two parts.", [f"Eq((Rational({p},{h})+Rational({q},{h}))/(1-Rational({p*q},{h*h})), {S(k)})", f"Eq(({p+q})**2, {p*p+h*h}+{q*q+h*h}-2*sqrt({(p*p+h*h)*(q*q+h*h)})*cos(atan({S(k)})))"],
             draw({"B": (0, 0), "D": (p, 0), "C": (p + q, 0), "A": (p, h)}, [seg("A", "B"), seg("A", "C"), seg("B", "D", str(p)), seg("D", "C", str(q)), seg("A", "D", str(h), dashed=True), ang("D", "A", "C", right=True)], show="ABCD", size=8))


@C.kind("reverse", 3, [(Q(12, 5), "\\pi < \\theta < \\frac{3\\pi}{2}", Q(-3, 2), Q(2, 3), "\\frac{\\pi}{2} < \\frac{\\theta}{2} < \\frac{3\\pi}{4}", "6t^2 + 5t - 6 = 0", "(3t - 2)(2t + 3) = 0"),
                       (Q(-3, 4), "\\frac{\\pi}{2} < \\theta < \\pi", Q(3), Q(-1, 3), "\\frac{\\pi}{4} < \\frac{\\theta}{2} < \\frac{\\pi}{2}", "3t^2 - 8t - 3 = 0", "(3t + 1)(t - 3) = 0"),
                       (Q(-24, 7), "\\frac{3\\pi}{2} < \\theta < 2\\pi", Q(-3, 4), Q(4, 3), "\\frac{3\\pi}{4} < \\frac{\\theta}{2} < \\pi", "12t^2 - 7t - 12 = 0", "(3t - 4)(4t + 3) = 0")])
def _(k, iv, a, o, h, q, fac):
    return N(f"It is given that $\\tan\\theta = {L(k)}$ and ${iv}$. Find the exact value of $\\tan\\frac{{\\theta}}{{2}}$.", a,
             [(o, "quadrant", "This satisfies the quadratic equation, but it does not fit the interval for $\\frac{\\theta}{2}$."), (k / 2, "not-linear", "Half the angle does not have half the tangent."), (-a, "sign")],
             f"Let $t = \\tan\\frac{{\\theta}}{{2}}$. Then $\\frac{{2t}}{{1 - t^2}} = {L(k)}$, which gives ${q}$ and ${fac}$. Since ${h}$, the tangent is {'positive' if a > 0 else 'negative'}: $t = {L(a)}$.",
             "Use the double angle identity with $\\theta = 2 \\cdot \\frac{\\theta}{2}$.", [f"Eq(2*({S(a)})/(1-({S(a)})**2), {S(k)})", f"{S(a)} {'>' if a > 0 else '<'} 0"])


@C.kind("multi-step", 2, [("\\sin\\left(x + \\frac{\\pi}{6}\\right) = 2\\cos x", "\\frac{\\sqrt{3}}{2}\\sin x + \\frac{1}{2}\\cos x = 2\\cos x", rt(3), pi / 3, "sin(x+pi/6)-2*cos(x)"),
                          ("\\cos\\left(x + \\frac{\\pi}{6}\\right) = \\sin x", "\\frac{\\sqrt{3}}{2}\\cos x - \\frac{1}{2}\\sin x = \\sin x", rt(3) / 3, pi / 6, "cos(x+pi/6)-sin(x)"),
                          ("\\sin\\left(x - \\frac{\\pi}{3}\\right) = -\\sqrt{3}\\cos x", "\\frac{1}{2}\\sin x - \\frac{\\sqrt{3}}{2}\\cos x = -\\sqrt{3}\\cos x", -rt(3), 2 * pi / 3, "sin(x-pi/3)+sqrt(3)*cos(x)")])
def _(e, ex, t, a, chk):
    o = {pi / 3: pi / 6, pi / 6: pi / 3, 2 * pi / 3: 5 * pi / 6}[a]
    return E(f"Solve the equation ${e}$ for $0 \\le x \\le 2\\pi$. Give all solutions.", xs([a, a + pi]),
             [(xs([a]), "one-only", "The tangent has period $\\pi$, so there is a second solution."), (xs([o, o + pi]), "not-flipped", "Here the value of $\\frac{\\cos x}{\\sin x}$ was used as the tangent."), (xs([a, 2 * pi - a]), "wrong-pair", "This is the symmetry of cosine. The tangent repeats after $\\pi$.")],
             f"Expand the left side: ${ex}$. Collect the terms and divide by $\\cos x$, which is not zero here: $\\tan x = {L(t)}$. So $x = {L(a)}$ or $x = {L(a + pi)}$.",
             "Expand the left side. Then make an equation for $\\tan x$.", [f"Eq(simplify(({chk}).subs(x, {sp.sstr(v)})), 0)" for v in (a, a + pi)])


@C.kind("reverse", 3, [("\\sqrt{3}\\sin x - \\cos x", "R\\sin(x - \\alpha)", sp.Integer(2), pi / 6, "$R\\cos\\alpha = \\sqrt{3}$ and $R\\sin\\alpha = 1$", "\\frac{1}{\\sqrt{3}}", "3 + 1", "sqrt(3)*sin(x)-cos(x)-2*sin(x-pi/6)", 1 + rt(3)),
                       ("\\cos x + \\sqrt{3}\\sin x", "R\\cos(x - \\alpha)", sp.Integer(2), pi / 3, "$R\\cos\\alpha = 1$ and $R\\sin\\alpha = \\sqrt{3}$", "\\sqrt{3}", "1 + 3", "cos(x)+sqrt(3)*sin(x)-2*cos(x-pi/3)", 1 + rt(3)),
                       ("3\\cos x - 3\\sin x", "R\\cos(x + \\alpha)", 3 * rt(2), pi / 4, "$R\\cos\\alpha = 3$ and $R\\sin\\alpha = 3$", "1", "9 + 9", "3*cos(x)-3*sin(x)-3*sqrt(2)*cos(x+pi/4)", sp.Integer(6))])
def _(e, f, r, a, cmp_, t, sq, chk, s):
    alt = (tm(r, pi / 2 - a), "not-flipped", "The ratio for $\\tan\\alpha$ is upside down.") if a != pi / 4 else (tm(r, sp.Integer(1)), "stops-early", "The second number is $\\tan\\alpha$, not $\\alpha$.")
    return E(f"The expression ${e}$ can be written as ${f}$, where $R > 0$ and $0 < \\alpha < \\frac{{\\pi}}{{2}}$. Find the exact pair $(R,\\ \\alpha)$.", tm(r, a),
             [(tm(r * r, a), "no-root", "The first number is $R^2$. The square root still has to be taken."), alt, (tm(s, a), "not-linear", "Add the squares of the two coefficients, not the coefficients.")],
             f"Expand ${f}$ and compare the coefficients: {cmp_}. Squaring and adding gives $R^2 = {sq}$, so $R = {L(r)}$. Dividing gives $\\tan\\alpha = {t}$, so $\\alpha = {L(a)}$.",
             "Expand the second form with a compound angle identity and compare the coefficients of $\\sin x$ and $\\cos x$.", [f"Eq(simplify(expand_trig({chk})), 0)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Symmetry and complete solution sets", "First decide how many solutions there are. Then find them with the symmetry and the period.",
         "Use symmetry and period to simplify expressions and to find every solution in an interval.",
         "$\\sin(\\pi - x) = \\sin x$, $\\cos(-x) = \\cos x$, $\\tan(x + \\pi) = \\tan x$ and $\\sin x = \\cos\\left(\\frac{\\pi}{2} - x\\right)$.")


@D.kind("direct", 1, [("sin", "\\sin(\\pi + \\theta) - 3\\cos\\left(\\frac{\\pi}{2} - \\theta\\right)", -4, [(-2, 1), (2, 2), (4, 3)], "$\\sin(\\pi + \\theta) = -k$ and $\\cos\\left(\\frac{\\pi}{2} - \\theta\\right) = \\sin\\theta = k$", "-k - 3k", "sin(pi+t)-3*cos(pi/2-t)+4*sin(t)"),
                      ("cos", "\\cos(\\pi - \\theta) + 4\\sin\\left(\\theta + \\frac{\\pi}{2}\\right)", 3, [(5, 1), (-5, 2), (-3, 3)], "$\\cos(\\pi - \\theta) = -k$ and $\\sin\\left(\\theta + \\frac{\\pi}{2}\\right) = \\cos\\theta = k$", "-k + 4k", "cos(pi-t)+4*sin(t+pi/2)-3*cos(t)"),
                      ("tan", "\\tan(\\pi - \\theta) - 2\\tan(\\theta - \\pi)", -3, [(-1, 1), (1, 2), (3, 3)], "$\\tan(\\pi - \\theta) = -k$ and $\\tan(\\theta - \\pi) = \\tan\\theta = k$", "-k - 2k", "tan(pi-t)-2*tan(t-pi)+3*tan(t)")])
def _(f, e, k, w, why, st, chk):
    t = lambda c: f"${ct(c, 'k', True)}$"
    fb = {1: "The first term has the wrong sign. Look at the graph or at the unit circle.", 2: "The second term has the wrong sign. Look at the graph or at the unit circle.", 3: "Both terms have the wrong sign. Look at the graph or at the unit circle."}
    return E(f"It is given that $\\{f}\\theta = k$. Express ${e}$ in terms of $k$.", t(k), [(t(c), "sign", fb[i]) for c, i in w],
             f"{why}. So the expression is ${st} = {ct(k, 'k', True)}$.", "Use the symmetry of the graph for each term separately.", [f"Eq(simplify(expand_trig({chk})), 0)"])


@D.kind("multi-step", 2, [("2\\sin\\left(2x + \\frac{\\pi}{3}\\right) = -1", "\\pi", "$u = 2x + \\frac{\\pi}{3}$ lies between $\\frac{\\pi}{3}$ and $\\frac{7\\pi}{3}$. $\\sin u = -\\frac{1}{2}$ gives $u = \\frac{7\\pi}{6}$ or $u = \\frac{11\\pi}{6}$.", [5 * pi / 12, 3 * pi / 4], [([5 * pi / 12], "one-only"), ([5 * pi / 6, 3 * pi / 2], "stops-early", "These are the values of $2x$."), ([7 * pi / 6, 11 * pi / 6], "stops-early", "These are the values of the whole angle, not of $x$.")], "2*sin(2*x+pi/3)+1"),
                          ("2\\cos\\left(\\frac{x}{2} - \\frac{\\pi}{6}\\right) = \\sqrt{3}", "4\\pi", "$u = \\frac{x}{2} - \\frac{\\pi}{6}$ lies between $-\\frac{\\pi}{6}$ and $\\frac{11\\pi}{6}$. $\\cos u = \\frac{\\sqrt{3}}{2}$ gives $u = -\\frac{\\pi}{6}$, $u = \\frac{\\pi}{6}$ or $u = \\frac{11\\pi}{6}$.", [sp.Integer(0), 2 * pi / 3, 4 * pi], [([2 * pi / 3], "one-only", "The end values of the interval also have to be tested."), ([sp.Integer(0), 2 * pi / 3], "one-only", "One more value of the angle lies in its interval."), ([sp.Integer(0), pi / 3, 2 * pi], "stops-early", "These are the values of $\\frac{x}{2}$.")], "2*cos(x/2-pi/6)-sqrt(3)"),
                          ("\\tan\\left(3x - \\frac{\\pi}{4}\\right) = 1", "\\pi", "$u = 3x - \\frac{\\pi}{4}$ lies between $-\\frac{\\pi}{4}$ and $\\frac{11\\pi}{4}$. $\\tan u = 1$ gives $u = \\frac{\\pi}{4}$, $u = \\frac{5\\pi}{4}$ or $u = \\frac{9\\pi}{4}$.", [pi / 6, pi / 2, 5 * pi / 6], [([pi / 6], "one-only"), ([pi / 6, pi / 2], "one-only", "One more value of the angle lies in its interval."), ([pi / 4, 5 * pi / 4, 9 * pi / 4], "stops-early", "These are the values of the whole angle, not of $x$.")], "tan(3*x-pi/4)-1")])
def _(e, hi, why, s, w, chk):
    return E(f"Solve the equation ${e}$ for $0 \\le x \\le {hi}$. Give all solutions.", xs(s), [(xs(a), *b) for a, *b in w],
             why + f" Solving for $x$ gives {xs(s)}.", "Give the whole angle a name. Between which two values does it lie?", [f"Eq(simplify(({chk}).subs(x, {sp.sstr(v)})), 0)" for v in s])


@D.kind("reverse", 2, [("\\sin nx = \\frac{1}{3}", 14, 7, [(14, "double", "Each period gives two solutions."), (28, "arith", "Divide by the number of solutions in one period."), (6, "arith")], "One period of $\\sin nx$ gives $2$ solutions, and there are $n$ periods in the interval. So $2n = 14$ and $n = 7$.", "2*n-14"),
                       ("\\cos nx = -1", 5, 5, [(10, "double", "The value $-1$ is reached only once in each period."), (Q(5, 2), "half", "The value $-1$ is reached only once in each period. Also, $n$ is an integer."), (4, "arith")], "$\\cos nx$ reaches its lowest value $-1$ once in each period, in the middle of the period. There are $n$ periods in the interval, so $n = 5$.", "n-5"),
                       ("\\tan nx = 2", 12, 6, [(12, "double", "The period of $\\tan nx$ is $\\frac{\\pi}{n}$, so there are $2n$ periods in the interval."), (24, "arith", "The interval has $2n$ periods and each gives one solution."), (3, "half", "One period of the tangent gives one solution, not two.")], "The period of $\\tan nx$ is $\\frac{\\pi}{n}$, so there are $2n$ periods in the interval, and each gives one solution. So $2n = 12$ and $n = 6$.", "2*n-12")])
def _(e, c, k, w, why, chk):
    return N(f"The equation ${e}$, where $n$ is a positive integer, has exactly ${c}$ solutions in the interval $0 \\le x \\le 2\\pi$. Find the value of $n$.", k, w, why,
             "How many solutions are there in one period? How many periods are there in the interval?", [f"Eq(solve({chk}, n)[0], {k})"])


@D.kind("figure", 2, [("sin", 3, 120), ("cos", 2, 120), ("sin", 4, 300)])
def _(f, a, c):
    g = math.sin if f == "sin" else math.cos
    z = 360 - c
    return N(f"The graph shows $y = {a}\\{f}(x + c)$ for $0^\\circ \\le x \\le 360^\\circ$, where $0^\\circ < c < 360^\\circ$. Find the value of $c$ in degrees.", c,
             [(z, "sign", f"The graph of $y = {a}\\{f} x$ was moved to the left by $c$, not to the right."), ((c - 90 if f == "sin" else c + 90) % 360, "other-ratio", "Here the graph was compared with the wrong function. Sine and cosine differ by $90^\\circ$."), ((c + 180) % 360, "wrong-pair", "This shift turns the graph upside down.")],
             (f"$y = {a}\\sin x$ goes up through $y = 0$ where its angle is $0^\\circ$ or $360^\\circ$. This graph does so at $x = {z}^\\circ$, so ${z}^\\circ + c = 360^\\circ$ and $c = {c}^\\circ$." if f == "sin" else f"$y = {a}\\cos x$ has a highest point where its angle is $0^\\circ$ or $360^\\circ$. This graph has its highest point at $x = {z}^\\circ$, so ${z}^\\circ + c = 360^\\circ$ and $c = {c}^\\circ$."),
             "Find where the graph goes up through $y = 0$." if f == "sin" else "Find where the graph has its highest point.", [f"Eq({f}(({z}+{c})*pi/180), {0 if f == 'sin' else 1})", f"Eq({f}((0+{c})*pi/180), {sp.sstr((sp.sin if f == 'sin' else sp.cos)(pi*c/180))})"],
             plane(x=(0, 360), y=(-a - 1, a + 1), data=True, xLabel="x, degrees", yLabel="y", xStep=60, paths=curve(lambda x: a * g(math.radians(x + c)), (0, 360), (-a - 1, a + 1), 120)), f=dgm)


@D.kind("explain", 3, [("\\sin x = 0.7", "4\\pi", 6 * pi, [(pi, "stops-early", "That is the sum of the first two solutions only."), (2 * pi, "arith", "The two solutions in the second period add up to more than $\\pi$."), (5 * pi, "stops-early", "That is the sum of the last two solutions only.")], "In the first period the solutions are $\\alpha$ and $\\pi - \\alpha$, with sum $\\pi$. In the second period they are $2\\pi + \\alpha$ and $3\\pi - \\alpha$, with sum $5\\pi$. The total is $6\\pi$.", "asin(Rational(7,10))", 1, "sin", ("a", "pi-a", "2*pi+a", "3*pi-a")),
                       ("\\cos x = -0.35", "4\\pi", 8 * pi, [(2 * pi, "stops-early", "That is the sum of the first two solutions only."), (4 * pi, "arith", "The two solutions in the second period add up to more than $2\\pi$."), (6 * pi, "stops-early", "That is the sum of the last two solutions only.")], "In the first period the solutions are $\\alpha$ and $2\\pi - \\alpha$, with sum $2\\pi$. In the second period they are $2\\pi + \\alpha$ and $4\\pi - \\alpha$, with sum $6\\pi$. The total is $8\\pi$.", "acos(-Rational(35,100))", 1, "cos", ("a", "2*pi-a", "2*pi+a", "4*pi-a")),
                       ("\\sin 2x = 0.3", "2\\pi", 3 * pi, [(pi / 2, "stops-early", "That is the sum of the first two solutions only."), (6 * pi, "double", "That is the sum of the values of $2x$."), (pi, "arith", "The last two solutions add up to more than $\\frac{\\pi}{2}$.")], "$2x$ goes from $0$ to $4\\pi$. With $\\alpha$ for the first value, $2x$ is $\\alpha$, $\\pi - \\alpha$, $2\\pi + \\alpha$ or $3\\pi - \\alpha$. These add up to $6\\pi$, so the values of $x$ add up to $3\\pi$.", "asin(Rational(3,10))", 2, "sin", ("a", "pi-a", "2*pi+a", "3*pi-a"))])
def _(e, hi, k, w, why, al, n, f, vs):
    return N(f"Find the exact sum of all solutions of ${e}$ in the interval $0 \\le x \\le {hi}$. You do not need the solutions themselves.", k, w, why,
             "Call the first angle $\\alpha$ and write the others in terms of $\\alpha$.", [f"Eq(simplify(({'+'.join(f'({v})' for v in vs)})/{n}), {sp.sstr(k)})"] + [f"Abs(N(({f}({v}) - {f}(a)).subs(a, {al}))) < 10**(-9)" for v in vs[1:]])


@D.kind("multi-step", 3, [("\\sin 3x + \\sin x = 2\\sin 2x\\cos x", "\\sin 3x + \\sin x = \\cos x", "$\\cos x(2\\sin 2x - 1) = 0$, so $\\cos x = 0$ or $\\sin 2x = \\frac{1}{2}$", [pi / 12, 5 * pi / 12, pi / 2], [([pi / 12, 5 * pi / 12], "one-only", "Dividing by $\\cos x$ loses the solution of $\\cos x = 0$."), ([pi / 6, pi / 2, 5 * pi / 6], "stops-early", "The values of $2x$ were not halved."), ([pi / 12, pi / 2], "one-only")], "sin(3*x)+sin(x)-cos(x)"),
                          ("\\cos 3x + \\cos x = 2\\cos 2x\\cos x", "\\cos 3x + \\cos x = -\\cos x", "$\\cos x(2\\cos 2x + 1) = 0$, so $\\cos x = 0$ or $\\cos 2x = -\\frac{1}{2}$", [pi / 3, pi / 2, 2 * pi / 3], [([pi / 3, 2 * pi / 3], "one-only", "Dividing by $\\cos x$ loses the solution of $\\cos x = 0$."), ([pi / 6, pi / 2, 5 * pi / 6], "sign", "The sign of $\\cos 2x$ is wrong."), ([pi / 3, pi / 2], "one-only")], "cos(3*x)+cos(x)+cos(x)"),
                          ("\\sin 3x - \\sin x = 2\\cos 2x\\sin x", "\\sin 3x - \\sin x = \\sin x", "$\\sin x(2\\cos 2x - 1) = 0$, so $\\sin x = 0$ or $\\cos 2x = \\frac{1}{2}$", [sp.Integer(0), pi / 6, 5 * pi / 6, pi], [([pi / 6, 5 * pi / 6], "one-only", "Dividing by $\\sin x$ loses the solutions of $\\sin x = 0$."), ([sp.Integer(0), pi / 3, pi], "stops-early", "The values of $2x$ were not halved."), ([sp.Integer(0), pi / 6, pi], "one-only")], "sin(3*x)-sin(x)-sin(x)")])
def _(g, e, fac, s, w, chk):
    return E(f"It is given that ${g}$. Hence solve the equation ${e}$ for $0 \\le x \\le \\pi$. Give all solutions.", xs(s), [(xs(a), *b) for a, *b in w],
             f"Replace the left side, take everything to one side and factorise: {fac}. In the interval the solutions are {xs(s)}.", "Replace the left side by the product. Factorise, do not divide.",
             [f"Eq(simplify(({chk}).subs(x, {sp.sstr(v)})), 0)" for v in s])


@D.kind("explain", 3, [("\\sin x = \\cos 3x", "3x", "x", 4, [(pi / 4, "sign", "That solves $3x - x = \\frac{\\pi}{2}$. The two angles have to add up to $\\frac{\\pi}{2}$."), (pi / 2, "stops-early", "That is the sum of the two angles."), (pi / 6, "arith", "The term $x$ on the other side was left out.")], "\\sin x = \\cos\\left(\\frac{\\pi}{2} - x\\right)", "sin(x)-cos(3*x)"),
                       ("\\tan 2x = \\cot 3x", "2x", "3x", 5, [(pi / 5, "double", "The sum of the two angles is $\\frac{\\pi}{2}$, not $\\pi$."), (pi / 2, "stops-early", "That is the sum of the two angles."), (pi / 6, "arith", "The term $2x$ on the other side was left out.")], "\\cot 3x = \\tan\\left(\\frac{\\pi}{2} - 3x\\right)", "sin(2*x)*sin(3*x)-cos(2*x)*cos(3*x)"),
                       ("\\cos 2x = \\sin 5x", "5x", "2x", 7, [(pi / 6, "sign", "This is a solution, but there is a smaller one."), (pi / 7, "double", "The sum of the two angles is $\\frac{\\pi}{2}$, not $\\pi$."), (pi / 2, "stops-early", "That is the sum of the two angles.")], "\\cos 2x = \\sin\\left(\\frac{\\pi}{2} - 2x\\right)", "cos(2*x)-sin(5*x)")])
def _(e, u, v, n, w, id_, chk):
    k = pi / (2 * n)
    fn = sp.lambdify(sp.Symbol("x"), sp.sympify(chk), "math")
    assert all(fn(float(k) * i / 400) * fn(float(k) / 400) > 0 for i in range(1, 400)), "not the smallest"
    return N(f"Find the smallest positive solution of ${e}$. Give an exact value.", k, w,
             f"${id_}$. The two sides are equal when the angles are equal, so ${u} = \\frac{{\\pi}}{{2}} - {v}$. Then ${n}x = \\frac{{\\pi}}{{2}}$ and $x = {L(k)}$. The other possibilities give larger values.",
             "Write both sides with the same function. Use complementary angles.", [f"Abs(N(({chk}).subs(x, {sp.sstr(k)}))) < 10**(-12)"])


# ---------------------------------------------------------------- E
EE = Part("E", 1, "Vectors in space", "A displacement is always the end minus the start, in all three components.",
          "Work with components, lengths and parallel vectors in three dimensions, and prove facts about figures with vectors.",
          "$\\overrightarrow{AB} = \\mathbf{b} - \\mathbf{a}$ and $|\\mathbf{v}| = \\sqrt{v_1^2 + v_2^2 + v_3^2}$. Parallel vectors are multiples of each other in every component.")


@EE.kind("figure", 1, [(4, 6, 8, "$M$ is the midpoint of $FG$ and $N$ is the midpoint of $OC$.", (2, 6, 8), (0, 3, 0)), (6, 4, 10, "$M$ is the midpoint of $AF$ and $N$ is the midpoint of $DG$.", (6, 2, 5), (0, 2, 10)), (8, 6, 4, "$M$ lies on $BF$ with $BM : MF = 1 : 3$, and $N$ is the midpoint of $DE$.", (8, 6, 1), (4, 0, 4))])
def _(a, b, c, t, M, W):
    k = sub(W, M)
    return E(CUB + f"{dims(a, b, c)}. {t} Find ${ov('MN')}$. Write your answer as $(x,\\ y,\\ z)$.", tm(*k),
             [(tm(*sub(M, W)), "reversed"), (tm(*add(M, W)), "added"), (tm(k[0], k[1], -k[2]), "sign", "The first two components are right. Check the vertical one.")],
             f"$M$ is ${T(M)}$ and $N$ is ${T(W)}$. ${ov('MN')} = {V(W)} - {V(M)} = {V(k)}$.", "Write down the coordinates of $M$ and $N$ first.",
             [f"Eq({S(W[i])} - {S(M[i])}, {S(k[i])})" for i in range(3)], box(a, b, c, [seg("M", "N", color="accent")], dict(M=M, N=W)))


@EE.kind("multi-step", 2, [((2, "p", -3), ("q", 10, 6), -2), ((4, -6, "p"), (6, "q", 15), Q(3, 2)), (("p", 5, 4), (9, "q", -6), Q(-3, 2))])
def _(u, v, k):
    k = Q(k)
    c = next((a, b) for a, b in zip(u, v) if not isinstance(a, str) and not isinstance(b, str))
    pp, qq = next(b for a, b in zip(u, v) if a == "p"), next(a for a, b in zip(u, v) if b == "q")
    p, q = pp / k, k * qq
    return E(f"The vectors ${V(u)}$ and ${V(v)}$ are parallel. Find the pair $(p,\\ q)$.", tm(p, q),
             [(tm(q, p), "swapped"), (tm(-p, -q), "sign", "The sign of the factor is wrong. Compare the signs of the two components without letters."), (tm(pp * k, qq / k), "not-flipped", "The factor was used the wrong way round: multiply in one direction and divide in the other.")],
             f"The components without letters give the factor: ${L(c[1])} = {br(k)} \\cdot {br(c[0])}$. So the second vector is ${L(k)}$ times the first. Then ${L(pp)} = {L(k)}p$ gives $p = {L(p)}$, and $q = {br(k)} \\cdot {br(qq)} = {L(q)}$.",
             "Find the pair of components without letters. What is the factor?", [f"Eq({S(k)}*({S(p)}), {S(pp)})", f"Eq({S(k)}*({S(qq)}), {S(q)})", f"Eq({S(k)}*({S(c[0])}), {S(c[1])})"])


@EE.kind("reverse", 2, [((1, "k", 2), (3, 4, "k"), 14), ((0, "k", 1), (2, 3, "2k"), 29), (("k", 3, -1), (4, "k", 1), 17)])
def _(a, b, r2):
    k = sp.Symbol("k")
    val = lambda x: {"k": k, "2k": 2 * k}.get(x, x)
    d = [val(y) - val(x) for x, y in zip(a, b)]
    e = sp.expand(sum(x**2 for x in d))
    poly = sp.Poly(e - r2, k)
    s = sorted(sp.solve(poly.as_expr(), k))
    assert len(s) == 2 and all(x.is_Rational for x in s), s
    simp = sp.latex(sp.expand(poly.as_expr() / sp.igcd(*poly.all_coeffs())))
    return E(f"The points $A{T(a)}$ and $B{T(b)}$ are given. Find both values of $k$ for which $AB = {L(rt(r2))}$.", xs(s),
             [(xs([-x for x in s]), "sign", "Both signs are wrong. Factorise the quadratic expression again."), (f"${L(s[1])}$", "one-of-two"), (f"${L(s[0])}$", "one-of-two")],
             f"${ov('AB')} = {V([sp.latex(x) for x in d])}$, so $AB^2 = {sp.latex(e)} = {r2}$. This gives ${simp} = 0$, and $k = {L(s[0])}$ or $k = {L(s[1])}$.",
             "Write $AB^2$ in terms of $k$.", [f"Eq(({'+'.join('(' + str(x) + ')**2' for x in d)}).subs(k, {S(v)}), {r2})" for v in s])


@EE.kind("reverse", 2, [((1, 2, -1), (2, -1, 3), 2, -1), ((3, 1, 2), (1, -2, 1), -1, 3), ((1, -1, 4), (2, 3, -2), 3, 2)])
def _(a, b, p, q):
    c = tuple(p * x + q * y for x, y in zip(a, b))
    eq1, eq2 = (f"{comb((a[i], b[i]), 'pq')} = {c[i]}" for i in (0, 1))
    return N(f"The vector $\\mathbf{{c}} = {V((c[0], c[1], 't'))}$ can be written as $p\\mathbf{{a}} + q\\mathbf{{b}}$, where $\\mathbf{{a}} = {ijk(a)}$ and $\\mathbf{{b}} = {ijk(b)}$. Find the value of $t$.", c[2],
             [(q * a[2] + p * b[2], "swapped", "The values of $p$ and $q$ are in the wrong places."), (p * a[2] - q * b[2], "sign"), (a[2] + b[2], "stops-early", "Find $p$ and $q$ first. They are not both $1$."), (p + q, "stops-early", "That is $p + q$.")],
             f"The first two components give ${eq1}$ and ${eq2}$, so $p = {p}$ and $q = {q}$. The third component gives $t = {br(p)} \\cdot {br(a[2])} + {br(q)} \\cdot {br(b[2])} = {c[2]}$.",
             "Two of the components of $\\mathbf{c}$ are known. Use them to find $p$ and $q$.", [f"Eq(Matrix([[{a[0]},{b[0]},{c[0]}],[{a[1]},{b[1]},{c[1]}],[{a[2]},{b[2]},{c[2]}]]).det(), 0)"])


@EE.kind("modelling", 2, [((10, -20, 30), (2, 3, 6), 21, 4), ((-15, 40, 60), (2, -1, -2), 9, 5), ((0, 25, 12), (6, -2, 3), 14, 10)])
def _(a, d, v, t):
    n = int(ln(d))
    vel = tuple(Q(v, n) * x for x in d)
    P = add(a, vel, t)
    return E(f"A drone is at the point ${T(a)}$, with coordinates in metres. It flies at a constant speed of ${v}$ m/s in the direction of ${V(d)}$. Find its position after ${t}$ seconds. Write your answer as $(x,\\ y,\\ z)$.", tm(*P),
             [(tm(*add(a, d, t)), "one-length", "The direction vector is not the velocity. Its length is not the speed."), (tm(*add(a, d, v * t)), "one-length", "Divide the direction vector by its length before you multiply by the speed."), (tm(*[x * t for x in vel]), "stops-early", "That is the displacement. Add it to the starting point.")],
             f"The direction vector has length $\\sqrt{{{' + '.join(str(x*x) for x in d)}}} = {n}$, so the velocity is ${L(Q(v, n))}{V(d)} = {V(vel)}$. After ${t}$ s the position is ${V(a)} + {t}{V(vel)} = {V(P)}$.",
             "How long is the direction vector? The length of the velocity must be the speed.", [f"Eq({Mx(vel)}.norm(), {v})"] + [f"Eq({a[i]}+{t}*{S(vel[i])}, {S(P[i])})" for i in range(3)])


@EE.kind("figure", 3, [(1, 2), (1, 3), (2, 3)])
def _(p, q):
    k = Q(p, q)
    l_ = k / (1 + k)
    A_, C_ = (4, 0), (1.6, 3)
    M = (A_[0] + float(k) * C_[0], float(k) * C_[1])
    X_ = tuple(float(1 - l_) * a + float(l_) * c for a, c in zip(A_, C_))
    return N(f"$OABC$ is a parallelogram with ${ov('OA')} = \\mathbf{{a}}$ and ${ov('OC')} = \\mathbf{{c}}$. The point $M$ lies on $AB$ with $AM = {L(k)}AB$. The lines $OM$ and $AC$ meet at $X$, and $AX = kAC$. Find the value of $k$.", l_,
             [(k, "arith", "The point $X$ does not divide $AC$ as $M$ divides $AB$."), (1 - l_, "swapped", "That is the part $\\frac{XC}{AC}$."), (k / 2, "half", "This would be right if $X$ were the midpoint of $OM$. It is not.")],
             f"${ov('OM')} = \\mathbf{{a}} + {L(k)}\\mathbf{{c}}$, so ${ov('OX')} = t\\mathbf{{a}} + {L(k)}t\\mathbf{{c}}$. Also ${ov('OX')} = \\mathbf{{a}} + k(\\mathbf{{c}} - \\mathbf{{a}}) = (1 - k)\\mathbf{{a}} + k\\mathbf{{c}}$. Compare: $t = 1 - k$ and ${L(k)}t = k$. So ${L(k)}(1 - k) = k$ and $k = {L(l_)}$.",
             f"Write ${ov('OX')}$ in two ways, along $OM$ and along $AC$.", [f"Eq(solve({S(k)}*(1-l) - l, l)[0], {S(l_)})"],
             draw({"O": (0, 0), "A": A_, "B": (A_[0] + C_[0], C_[1]), "C": C_, "M": M, "X": X_}, [seg("O", "A"), seg("A", "B"), seg("B", "C"), seg("C", "O"), seg("O", "M", color="accent"), seg("A", "C", color="accent")], show="OABCMX"))


# ---------------------------------------------------------------- F
FF = Part("F", 2, "The scalar product", "The scalar product is a number. Its sign tells you whether the angle is acute or obtuse.",
          "Use the scalar product for angles, for perpendicular vectors and to expand expressions with vectors.",
          "$\\mathbf{v} \\cdot \\mathbf{w} = v_1w_1 + v_2w_2 + v_3w_3 = |\\mathbf{v}||\\mathbf{w}|\\cos\\theta$. Perpendicular vectors have $\\mathbf{v} \\cdot \\mathbf{w} = 0$, and $\\mathbf{v} \\cdot \\mathbf{v} = |\\mathbf{v}|^2$.")


@FF.kind("find-the-mistake", 1, [((1, 2, 0), (3, 1, 2), (4, 3, 1), "Sara"), ((0, -1, 3), (2, 2, 1), (3, -1, 4), "Omar"), ((2, 0, 1), (-1, 3, 1), (1, 1, 4), "Yuna")])
def _(a, b, c, nm):
    an = lambda u, v: deg_(dot(u, v) / (ln(u) * ln(v)))
    k, good = sf(an(sub(b, a), sub(c, b))), sf(an(sub(a, b), sub(c, b)))
    return E(f"The points $A{T(a)}$, $B{T(b)}$ and $C{T(c)}$ form a triangle. {nm} uses the vectors ${ov('AB')}$ and ${ov('BC')}$ to find $A\\hat{{B}}C$ and gets ${k}^\\circ$. Find the correct size of $A\\hat{{B}}C$ in degrees, correct to 3 significant figures.", f"${good}^\\circ$",
             [(f"${k}^\\circ$", "arith", "This repeats the mistake. Both vectors have to start at $B$."), (f"${sf(an(sub(b, a), sub(c, a)))}^\\circ$", "other-ratio", "That is the angle at $A$."), (f"${sf(an(sub(a, c), sub(b, c)))}^\\circ$", "other-ratio", "That is the angle at $C$.")],
             f"Both vectors must start at $B$. ${ov('BA')} = {V(sub(a, b))}$ and ${ov('BC')} = {V(sub(c, b))}$, so $\\cos\\theta = {cosf(sub(a, b), sub(c, b))}$ and $\\theta = {good}^\\circ$. This is $180^\\circ$ minus the wrong angle, because one vector was turned round.",
             "Draw the corner $B$. From which point must both arrows start?", [cang(sub(a, b), sub(c, b), good, ab=False), cang(sub(b, a), sub(c, b), k, ab=False)])


@FF.kind("figure", 2, [(2, 6, 9, "OF", "BD"), (2, 3, 6, "OF", "AG"), (2, 6, 3, "OF", "AC")])
def _(a, b, c, p, q):
    v = cub(a, b, c)
    u, w = sub(v[p[1]], v[p[0]]), sub(v[q[1]], v[q[0]])
    x = abs(dot(u, w)) / (ln(u) * ln(w))
    return A3(CUB + f"{dims(a, b, c)}. Find the acute angle between the lines $({p})$ and $({q})$ in degrees, correct to 3 significant figures.", deg_(x),
              [(deg_(-x), "modulus"), (90 - deg_(x), "complement"), (deg_(x) / 2, "half")],
              f"${ov(p)} = {V(u)}$ and ${ov(q)} = {V(w)}$. The scalar product is ${dots(u, w)} = {L(dot(u, w))}$, so $\\cos\\theta = {cosf(u, w, True)}$ and $\\theta = {sf(deg_(x))}^\\circ$.",
              "Write both lines as vectors with the coordinates of the corners.", [cang(u, w, sf(deg_(x)))], box(a, b, c, [seg(p[0], p[1], color="accent"), seg(q[0], q[1], color="accent")]))


@FF.kind("explain", 2, [((2, "t", -1), ("t", 3, 10), "obtuse", "5t - 10 < 0", "", "$t < 2$", ["$t > 2$", "$t < -2$", "$t \\le 2$"], "5*t-10<0", "Interval.open(-oo,2)"),
                        (("t", 1, -2), ("t", "t", 3), "obtuse", "t^2 + t - 6 < 0", "(t + 3)(t - 2) < 0", "$-3 < t < 2$", ["$t > 2$", "$-2 < t < 3$", "$-3 \\le t \\le 2$"], "t**2+t-6<0", "Interval.open(-3,2)"),
                        ((-2, 3, 1), ("t", 1, 5), "acute", "-2t + 8 > 0", "", "$t < 4$", ["$t > 4$", "$t < -4$", "$t \\le 4$"], "-2*t+8>0", "Interval.open(-oo,4)")])
def _(u, v, w, e, f, a, bad, c1, c2):
    return E(f"The angle between the vectors ${V(u)}$ and ${V(v)}$ is {w}. Find all possible values of $t$. Write your answer as an inequality.", a,
             [(bad[0], "flip"), (bad[1], "sign"), (bad[2], "end-value", "At an end value the vectors are perpendicular.")],
             f"The angle is {w} when the scalar product is {'negative' if w == 'obtuse' else 'positive'}: ${e}$" + (f", so ${f}$" if f else "") + f". This gives {a}. The two vectors are not parallel for any $t$, so no value has to be left out.",
             f"What is the sign of the scalar product when the angle is {w}?", [f"Eq(solveset({c1}, t, S.Reals), {c2})"])


def ab_(c):
    return comb(c, ["\\mathbf{a}", "\\mathbf{b}"])


@FF.kind("multi-step", 2, [(2, 1, (1, 1), (1, -3)), (3, 2, (1, 1), (1, -2)), (2, 3, (3, -1), (1, 1))])
def _(p, q, u, v):
    A_, B_, M_ = u[0] * v[0], u[1] * v[1], u[0] * v[1] + u[1] * v[0]
    ab = -Q(A_ * p * p + B_ * q * q, M_)
    k = ab / (p * q)
    assert abs(k) < 1 and k
    d = "\\mathbf{a} \\cdot \\mathbf{b}"
    return N(f"The vectors $\\mathbf{{a}}$ and $\\mathbf{{b}}$ have $|\\mathbf{{a}}| = {p}$ and $|\\mathbf{{b}}| = {q}$. The vectors ${ab_(u)}$ and ${ab_(v)}$ are perpendicular. Find the exact value of $\\cos\\theta$, where $\\theta$ is the angle between $\\mathbf{{a}}$ and $\\mathbf{{b}}$.", k,
             [(ab, "stops-early", "That is $\\mathbf{a} \\cdot \\mathbf{b}$. Divide by both magnitudes."), (-k, "sign"), (ab * M_ / (u[0] * v[1]) / (p * q), "arith", "The expansion has two mixed products. One of them was left out."), (-Q(A_ * p + B_ * q, M_) / (p * q), "no-root", "$\\mathbf{a} \\cdot \\mathbf{a}$ is the square of the magnitude.")],
             f"$({ab_(u)}) \\cdot ({ab_(v)}) = {comb((A_, M_, B_), ['|\\mathbf{a}|^2', d, '|\\mathbf{b}|^2'])} = 0$. With the magnitudes this is ${A_*p*p} {ct(M_, d)} {sg(B_*q*q)} = 0$, so ${d} = {L(ab)}$ and $\\cos\\theta = \\frac{{{d}}}{{|\\mathbf{{a}}||\\mathbf{{b}}|}} = {br(ab)} \\div {p*q} = {L(k)}$.",
             "Expand the scalar product as you expand brackets in algebra.", [f"Eq({A_}*{p}**2 + ({M_})*({S(k)}*{p}*{q}) + ({B_})*{q}**2, 0)"])


@FF.kind("figure", 3, [(((1, 2, 0), (0, 1, 1), (2, 0, 1)), (1, -2, 1)), (((2, 1, 1), (1, -1, 0), (0, 1, 3)), (1, 1, 1)), (((1, 1, 1), (3, 0, -1), (0, 2, 1)), (2, -1, 1))])
def _(vs, c):
    G_ = [[int(dot(a, b)) for b in vs] for a in vs]
    n2 = sum(c[i] * c[j] * G_[i][j] for i in range(3) for j in range(3))
    dg = [c[i]**2 * G_[i][i] for i in range(3)]
    mix = [c[i] * c[j] * G_[i][j] for i, j in ((0, 1), (0, 2), (1, 2))]
    nm = [f"\\mathbf{{{x}}}" for x in "abc"]
    e = comb(c, nm)
    return N(f"The table shows the scalar products of the vectors $\\mathbf{{a}}$, $\\mathbf{{b}}$ and $\\mathbf{{c}}$. Find the exact value of $|{e}|$." + table(["$\\cdot$"] + [f"${x}$" for x in nm], [[f"${nm[i]}$"] + [f"${v}$" for v in G_[i]] for i in range(3)]), rt(n2),
             [(sp.Integer(n2), "no-root"), (rt(sum(dg)), "arith", "The products of two different vectors were left out."), (rt(sum(dg) + sum(mix)), "arith", "Each product of two different vectors appears twice."), (rt(sum(G_[i][j] for i in range(3) for j in range(3))), "arith")],
             f"$|{e}|^2$ is the scalar product of the vector with itself. The squares give ${' + '.join(map(str, dg))} = {sum(dg)}$. The mixed products, each taken twice, give ${' + '.join(br(2 * x) for x in mix)} = {2 * sum(mix)}$. The sum is ${n2}$, so the magnitude is ${L(rt(n2))}$.",
             "The square of a magnitude is the scalar product of the vector with itself. Expand it.", [f"Eq(({c[0]}*{Mx(vs[0])} + ({c[1]})*{Mx(vs[1])} + ({c[2]})*{Mx(vs[2])}).norm(), {sp.sstr(rt(n2))})"])


@FF.kind("figure", 3, [(4, "\\overrightarrow{OM} \\cdot \\overrightarrow{OC}", Q(1, 2), [(1, "stops-early", "That is $\\overrightarrow{OA} \\cdot \\overrightarrow{OC} + \\overrightarrow{OB} \\cdot \\overrightarrow{OC}$. Take half of it."), (Q(1, 4), "half"), (0, "arith", "The segments $OM$ and $OC$ are not perpendicular.")], "$\\overrightarrow{OM} = \\frac{1}{2}(\\mathbf{a} + \\mathbf{b})$, so the product is $\\frac{1}{2}(\\mathbf{a} \\cdot \\mathbf{c} + \\mathbf{b} \\cdot \\mathbf{c}) = \\frac{1}{2}(8 + 8) = 8$.", "(H+H)/2"),
                       (6, "\\overrightarrow{MO} \\cdot \\overrightarrow{MC}", Q(1, 4), [(Q(3, 4), "arith", "That is $|\\overrightarrow{MO}|^2$."), (Q(-1, 4), "sign"), (Q(1, 2), "stops-early", "That is $\\overrightarrow{OM} \\cdot \\overrightarrow{OC}$.")], "Let $\\mathbf{m} = \\overrightarrow{OM} = \\frac{1}{2}(\\mathbf{a} + \\mathbf{b})$. Then $\\overrightarrow{MO} \\cdot \\overrightarrow{MC} = -\\mathbf{m} \\cdot (\\mathbf{c} - \\mathbf{m}) = |\\mathbf{m}|^2 - \\mathbf{m} \\cdot \\mathbf{c}$. Here $|\\mathbf{m}|^2 = \\frac{1}{4}(36 + 36 + 2 \\cdot 18) = 27$ and $\\mathbf{m} \\cdot \\mathbf{c} = \\frac{1}{2}(18 + 18) = 18$. The product is $27 - 18 = 9$.", "(K+K+2*H)/4 - (H+H)/2"),
                       (10, "\\overrightarrow{AB} \\cdot \\overrightarrow{MC}", Q(0), [(Q(1, 2), "arith", "That is $\\overrightarrow{AB} \\cdot \\overrightarrow{AC}$. The second vector starts at $M$, not at $A$."), (Q(-1, 2), "sign", "Check the products of $\\mathbf{b} - \\mathbf{a}$ with each part of $\\overrightarrow{MC}$."), (1, "arith", "That is $|\\overrightarrow{AB}|^2$.")], "$\\overrightarrow{AB} = \\mathbf{b} - \\mathbf{a}$ and $\\overrightarrow{MC} = \\mathbf{c} - \\frac{1}{2}(\\mathbf{a} + \\mathbf{b})$. The product is $\\mathbf{b} \\cdot \\mathbf{c} - \\mathbf{a} \\cdot \\mathbf{c} - \\frac{1}{2}(|\\mathbf{b}|^2 - |\\mathbf{a}|^2) = 50 - 50 - 0 = 0$. The segments $AB$ and $MC$ are perpendicular.", "H-H-(K-K)/2")])
def _(s, ask, f, w, why, chk):
    P3 = {"O": (0, 0), "A": (2.2, -1.6), "B": (6, 0), "C": (2.8, 4.6)}
    P3["M"] = ((P3["A"][0] + P3["B"][0]) / 2, (P3["A"][1] + P3["B"][1]) / 2)
    return N(f"$OABC$ is a tetrahedron. All of its edges have length ${s}$. $M$ is the midpoint of $AB$. The figure is not to scale. Find ${ask}$.", f * s * s, [(Q(a) * s * s, *b) for a, *b in w],
             f"Let $\\mathbf{{a}}$, $\\mathbf{{b}}$ and $\\mathbf{{c}}$ be the position vectors from $O$. The angle between any two of them is $60^\\circ$, so each scalar product of two different ones is ${s} \\cdot {s} \\cdot \\cos 60^\\circ = {s*s//2}$. {why}",
             "Every face is an equilateral triangle. Write both vectors with $\\mathbf{a}$, $\\mathbf{b}$ and $\\mathbf{c}$.", [f"Eq({chk.replace('H', f'({s}*{s}*cos(pi/3))').replace('K', f'{s}**2')}, {S(f*s*s)})"],
             draw(P3, [seg("O", "A"), seg("A", "B"), seg("O", "B", dashed=True), seg("O", "C"), seg("A", "C"), seg("B", "C"), seg("O", "M", dashed=True, color="accent"), seg("C", "M", color="accent")], show="OABCM"))


# ---------------------------------------------------------------- G
G = Part("G", 2, "Equations of lines", "Take one point of the line and one direction. The parameter then gives every point.",
         "Read and use the vector, parametric and Cartesian equations of a line in two and three dimensions.",
         "$\\mathbf{r} = \\mathbf{a} + \\lambda\\mathbf{b}$. In $\\frac{x - a_1}{b_1} = \\frac{y - a_2}{b_2} = \\frac{z - a_3}{b_3}$ the denominators are the components of the direction.")


@G.kind("figure", 1, [((0, 3), (2, -1), 4, 6), ((-3, -1), (3, 2), 3, 6), ((-1, -4), (1, 2), 3, 2)])
def _(a, b, x0, d1):
    s = Q(b[1], b[0])
    y0 = a[1] + s * (x0 - a[0])
    q = s * d1
    return E(f"The line in the figure has vector equation $\\mathbf{{r}} = {V((x0, 'p'))} + \\lambda{V((d1, 'q'))}$. Find the pair $(p,\\ q)$.", tm(y0, q),
             [(tm(y0, -q), "sign", "Does the line go up or down when $x$ grows?"), (tm(y0, s), "stops-early", "The second number is the gradient. The direction vector has a different first component."), (tm(q, y0), "swapped"), (tm(y0, Q(d1) / s), "not-flipped", "The gradient was used upside down.")],
             f"At $x = {x0}$ the line has $y = {L(y0)}$, so $p = {L(y0)}$. From ${pt(*a)}$ to ${pt(a[0]+b[0], a[1]+b[1])}$ the direction is ${V(b)}$. The multiple with first component ${d1}$ is ${V((d1, q))}$, so $q = {L(q)}$.",
             "Read two grid points on the line. The first vector is a point on the line, the second is a direction.", [f"Eq(({a[1]}) + {S(s)}*({x0}-({a[0]})), {S(y0)})", f"Eq({b[0]}*({S(q)}) - ({b[1]})*{d1}, 0)"],
             plane(x=(-5, 5), y=(-5, 5), lines=[(s, a[1] - s * a[0])]))


@G.kind("direct", 2, [("\\frac{x - 1}{2} = \\frac{3 - y}{4} = z + 5", (2, -4, 1), "$\\frac{3 - y}{4} = \\frac{y - 3}{-4}$ and $z + 5 = \\frac{z + 5}{1}$", (4, 1), (3, -5), "These numbers come from the point, not from the direction."),
                      ("\\frac{2x - 1}{3} = y = \\frac{4 - z}{2}", (3, 2, -4), "$\\frac{2x - 1}{3} = \\frac{x - \\frac{1}{2}}{\\frac{3}{2}}$ and $\\frac{4 - z}{2} = \\frac{z - 4}{-2}$", (1, -2), (2, 4), "The numerator $4 - z$ has the opposite sign of $z - 4$."),
                      ("\\frac{x + 2}{5} = \\frac{y - 1}{3} = \\frac{3z - 1}{2}", (15, 9, 2), "$\\frac{3z - 1}{2} = \\frac{z - \\frac{1}{3}}{\\frac{2}{3}}$", (9, 6), (3, 2), "The first component is $15$, so the other two must be multiplied as well.")])
def _(e, d, tr, w1, w2, t2):
    return E(f"A line has Cartesian equation ${e}$. The vector ${V((d[0], 'p', 'q'))}$ is parallel to the line. Find the pair $(p,\\ q)$.", tm(d[1], d[2]),
             [(tm(*w1), "arith", "In each numerator the variable must have coefficient $1$ before you read the denominator."), (tm(*w2), "arith", t2), (tm(-d[1], -d[2]), "sign"), (tm(d[2], d[1]), "swapped")],
             f"In each numerator the variable needs coefficient $1$: {tr}. The denominators are then the components of a direction, and ${V(d)}$ is parallel to it. So $(p,\\ q) = {T(d[1:])}$.",
             "In every fraction the variable must have coefficient $1$.", cart(e, d))


@G.kind("multi-step", 2, [((3, 1, 4), (5, -1, 2), "z", "xy"), ((-2, 5, 1), (2, 3, 4), "x", "yz"), ((1, 6, -3), (3, 4, 1), "y", "xz")])
def _(a, b, c, pn):
    d = sub(b, a)
    i = "xyz".index(c)
    t = -Q(a[i]) / d[i]
    P = add(a, d, t)
    return E(f"The line through $A{T(a)}$ and $B{T(b)}$ meets the ${pn}$-plane at $P$. Find the coordinates of $P$.", tm(*P),
             [(tm(*add(a, d, -t)), "sign", f"Test your point: in the ${pn}$-plane ${c}$ must be $0$."), (tm(*[0 if j == i else a[j] for j in range(3)]), "arith", "The other coordinates also change along the line."), (tm(*[0 if j == i else b[j] for j in range(3)]), "arith", "The other coordinates also change along the line.")],
             f"The line is ${line(a, d)}$. In the ${pn}$-plane ${c} = 0$: ${L(a[i])} {ct(d[i], LA)} = 0$, so ${LA} = {L(t)}$. The point is $P{T(P)}$.",
             f"Which coordinate is zero in the ${pn}$-plane?", [f"Eq({S(P[i])}, 0)"] + [f"Eq({Mx(sub(P, a))}.cross({Mx(d)})[{j}], 0)" for j in range(3)])


@G.kind("figure", 2, [(1, (3, -2, 5), 4, (15, 4, 11)), (2, (0, 6, 1), 7, (10, -4, 6)), (3, (4, 1, 20), 5, (16, 9, 14))])
def _(t1, a, t2, b):
    d = sub(b, a)
    v = tuple(x / (t2 - t1) for x in d)
    k = ln(v)
    return N("A drone flies in a straight line with constant velocity. The table gives its coordinates, in metres, at two times $t$, in seconds. Find its speed in metres per second. Give an exact value." + table(["$t$", "$x$", "$y$", "$z$"], [[f"${x}$" for x in (t1, *a)], [f"${x}$" for x in (t2, *b)]]), k,
             [(ln(d), "stops-early", "That is the distance between the two points. Divide it by the time."), (ln(d) / t2, "arith", f"The time between the two rows is not ${t2}$ seconds."), (k**2, "no-root"), (sum(abs(x) for x in v), "not-linear", "The components of the velocity were added. The speed is the length of the velocity vector.")],
             f"The displacement is ${V(d)}$ in ${t2-t1}$ seconds, so the velocity is ${V(v)}$. The speed is $\\sqrt{{{' + '.join(L(x*x) for x in v)}}} = {L(k)}$.",
             "Find the velocity vector first. Speed is its magnitude.", [f"Eq({Mx(d)}.norm()/({t2}-{t1}), {sp.sstr(k)})"])


@G.kind("multi-step", 3, [((-4, 3, 0), (1, -2, -2), (5, 1, 2)), ((3, -1, 3), (1, 1, -1), (-6, -1, 3)), ((-3, 4, -4), (1, -1, 3), (3, -4, -5))])
def _(a, b, p):
    t = dot(sub(p, a), b) / dot(b, b)
    F_ = add(a, b, t)
    ap = sub(a, p)
    return E(f"The line $L$ has equation ${line(a, b)}$. The point $F$ on $L$ is the point closest to $P{T(p)}$. Find the coordinates of $F$.", tm(*F_),
             [(tm(*add(a, b, -t)), "sign"), (tm(*sub(F_, p)), "stops-early", f"That is the vector ${ov('PF')}$."), (tm(*add(a, b, dot(sub(p, a), b))), "one-length", "The scalar product has to be divided by the square of the length of the direction vector.")],
             f"For a point $F$ of $L$, ${ov('PF')} = {V(ap)} + {LA}{V(b)}$. It is perpendicular to $L$, so its scalar product with ${V(b)}$ is zero: ${L(dot(ap, b))} + {L(dot(b, b))}{LA} = 0$. So ${LA} = {L(t)}$ and $F$ is ${T(F_)}$.",
             "Which angle does the shortest segment from $P$ make with the line?", [cdot(sub(F_, p), b, 0), *[f"Eq({S(a[j])}+({S(t)})*({b[j]}), {S(F_[j])})" for j in range(3)]])


# ---------------------------------------------------------------- H
H = Part("H", 2, "Two lines in space", "Compare the directions first. If they are not parallel, all three equations must agree.",
         "Decide how two lines lie in space, find where they meet and measure how far apart they are.",
         "Use $\\lambda$ on one line and $\\mu$ on the other. Solve two equations and test the third. Lines that are not parallel and do not meet are skew.")


@H.kind("compare", 1, [((1, 2, 0), (1, -1, 2), (3, 1, 1), (2, 1, -1), "Skew"), ((1, 3, -2), (2, -4, 6), (2, 1, 1), (-3, 6, -9), "Same line"), ((0, 1, 2), (4, -2, 6), (2, 0, 4), (-6, 3, -9), "Parallel")])
def _(a, b, c, d, k):
    n, e = cross(b, d), sub(c, a)
    why = {"Skew": "The directions are not multiples of each other, so the lines are not parallel. The first two equations are $1 + \\lambda = 3 + 2\\mu$ and $2 - \\lambda = 1 + \\mu$, with solution $\\lambda = \\frac{4}{3}$, $\\mu = -\\frac{1}{3}$. In the third component the first line then gives $\\frac{8}{3}$ and the second gives $\\frac{4}{3}$. The lines do not meet, so they are skew.",
           "Same line": "The second direction is $-\\frac{3}{2}$ times the first, so the directions are parallel. The point $(2,\\ 1,\\ 1)$ is on the first line, with $\\lambda = \\frac{1}{2}$ in all three components. So both equations describe the same line.",
           "Parallel": "The second direction is $-\\frac{3}{2}$ times the first. The point $(2,\\ 0,\\ 4)$ would need $\\lambda = \\frac{1}{2}$ in the first two components, but then the third is $2 + 6 \\cdot \\frac{1}{2} = 5$, not $4$. The lines have no common point, so they are parallel."}[k]
    fb = {"Intersecting": "Test all three component equations. They do not have just one common solution.", "Parallel": "Parallel lines have directions that are multiples of each other, and no common point. Test both.", "Same line": "Two equations describe the same line only if a point of one satisfies the other in all three components.", "Skew": "Skew lines are never parallel. Compare the two directions."}
    if k == "Skew":
        chk = [f"Ne({Mx(n)}.dot({Mx(e)}), 0)"]
    else:
        chk = [f"Eq({Mx(b)}.cross({Mx(d)}).norm(), 0)", f"{'Eq' if k == 'Same line' else 'Ne'}({Mx(b)}.cross({Mx(e)}).norm(), 0)"]
    return E(f"Two lines have equations ${line(a, b)}$ and ${line(c, d, MU)}$. How do they lie in space? Answer with one of these: intersecting, parallel, skew, same line.", k,
             [(x, "example", fb[x]) for x in fb if x != k], why, "Is one direction a multiple of the other? Then test a point.", chk)


@H.kind("multi-step", 2, [((3, 1, 2), (2, -1, 3), (1, 2, -1), 2, -1), ((-1, 4, 5), (3, 1, -2), (-2, 1, 2), -1, 2), ((2, -3, 0), (1, 4, 2), (3, -1, 1), 1, -2)])
def _(P, b, d, s, t):
    a, c = sub(P, [s * x for x in b]), sub(P, [t * x for x in d])
    ca = " = ".join((lambda top: top if y == 1 else f"\\frac{{{top}}}{{{y}}}")(f"{v} {sg(-x)}" if x else v) for v, x, y in zip("xyz", a, b))
    return E(f"The line $L_1$ has Cartesian equation ${ca}$. The line $L_2$ has vector equation ${line(c, d, MU)}$. The two lines intersect. Find the coordinates of the point of intersection.", tm(*P),
             [(tm(*add(a, b, t)), "same-parameter", "This point uses the parameter of $L_2$ in the equation of $L_1$."), (tm(*add(c, d, s)), "same-parameter", "This point uses the parameter of $L_1$ in the equation of $L_2$."), (tm(*add(c, d, -t)), "sign")],
             f"A point of $L_1$ is ${V(a)} + {LA}{V(b)}$. Equate it with a point of $L_2$. The first two components give ${LA} = {s}$ and ${MU} = {t}$, and the third component agrees. The point is ${T(P)}$.",
             "Write $L_1$ with a parameter too. Use a different letter from the one in $L_2$.", cart(ca, b) + [f"Eq({S(a[j])}+({s})*({b[j]}), {S(c[j])}+({t})*({d[j]}))" for j in range(3)] + [f"Eq({S(a[j])}+({s})*({b[j]}), {P[j]})" for j in range(3)])


@H.kind("reverse", 2, [((4, 1, 3), (1, 2, -1), (2, -1, 3), 3, 2), ((-2, 5, 1), (2, -1, 1), (1, 1, 4), -2, 1), ((1, 0, 6), (3, 1, 2), (-1, 2, 1), 1, 3)])
def _(P, b, d, s, t):
    a, c = sub(P, [s * x for x in b]), sub(P, [t * x for x in d])
    k = c[2]
    eq = [f"{L(a[i])} {ct(b[i], LA)} = {L(c[i])} {ct(d[i], MU)}" for i in (0, 1)]
    return N(f"The lines ${line(a, b)}$ and ${line((c[0], c[1], 'k'), d, MU)}$ intersect. Find the value of $k$.", k,
             [(P[2] + t * d[2], "sign"), (P[2], "stops-early", "That is the $z$-coordinate of the common point."), (a[2] + t * b[2] - s * d[2], "same-parameter", "The values of the two parameters are in the wrong places."), (a[2], "arith", "The two given points do not have to have the same $z$-coordinate.")],
             f"The first two components do not contain $k$: ${eq[0]}$ and ${eq[1]}$. They give ${LA} = {s}$ and ${MU} = {t}$. The third component is ${L(a[2])} + {br(s)} \\cdot {br(b[2])} = k + {br(t)} \\cdot {br(d[2])}$, so $k = {L(k)}$.",
             "Two of the component equations do not contain $k$. Solve them first.", [f"Eq({S(a[j])}+({s})*({b[j]}), {S(c[j])}+({t})*({d[j]}))" for j in range(3)])


@H.kind("modelling", 3, [((12, 9, 20), (2, 1, 3), (1, -1, 4), 6, 4), ((20, 15, 30), (3, 2, 5), (-1, 2, 3), 5, 8), ((-6, 18, 24), (-2, 3, 2), (1, 1, 6), 7, 3)])
def _(P, b, d, s, t):
    a, c = sub(P, [s * x for x in b]), sub(P, [t * x for x in d])
    assert a[2] >= 0 and c[2] >= 0
    r = lambda n, u, v: f"\\mathbf{{r}}_{n} = {V(u)} + t{V(v)}"
    return N(f"Two drones start at $t = 0$ seconds. Their positions, in metres, are ${r(1, a, b)}$ and ${r(2, c, d)}$. Their paths cross at one point. How many seconds pass between the moments when the two drones are at this point?", abs(s - t),
             [(s, "stops-early", "That is the time when the first drone is there."), (t, "stops-early", "That is the time when the second drone is there."), (0, "same-parameter", "The paths cross, but the drones are not there at the same time. Use two different letters for the time."), (s + t, "sign", "The two times have to be subtracted.")],
             f"Use $\\lambda$ for the time of the first drone and $\\mu$ for the second. The components of the two positions are equal when $\\lambda = {s}$ and $\\mu = {t}$: both give ${T(P)}$. The difference is $|{s} - {t}| = {abs(s-t)}$ seconds, so the drones do not collide.",
             "The drones can reach the crossing point at different times, so use two different letters.", [f"Eq({S(a[j])}+{s}*({b[j]}), {S(c[j])}+{t}*({d[j]}))" for j in range(3)])


@H.kind("figure", 3, [((0, 0), 10, (8, 4), 14, (1, 5), 4, (5, 1), 8, (4, 2)), ((0, 6), 9, (9, 0), 15, (0, 1), 2, (6, 7), 8, (3, 4)), ((0, 1), 20, (8, 5), 12, (5, 6), 5, (8, 0), 11, (6, 4))])
def _(A_, ha, B_, hb, C_, hc, D_, hd, X_):
    s, t = Q(X_[0] - A_[0], B_[0] - A_[0]), Q(X_[0] - C_[0], D_[0] - C_[0])
    h1, h2 = ha + s * (hb - ha), hc + t * (hd - hc)
    return N(f"Two straight cables $AB$ and $CD$ are seen from above. The grid shows positions in metres. The heights of the ends above the ground are ${ha}$ m at $A$, ${hb}$ m at $B$, ${hc}$ m at $C$ and ${hd}$ m at $D$. Find the vertical distance between the cables, in metres, at the place where they seem to cross.", h1 - h2,
             [(h1, "stops-early", "That is the height of the upper cable there."), (h2, "stops-early", "That is the height of the lower cable there."), (Q(ha + hb - hc - hd, 2), "arith", "This uses the heights at the midpoints. The crossing is not at the midpoint of both cables."), (hb - hd, "stops-early", "That is the difference at the ends $B$ and $D$.")],
             f"From above the cables cross at ${pt(*X_)}$. This is ${L(s)}$ of the way from $A$ to $B$, so the height there is ${ha} + {L(s)} \\cdot {br(hb-ha)} = {L(h1)}$ m. It is ${L(t)}$ of the way from $C$ to $D$, so the height is ${hc} + {L(t)} \\cdot {hd-hc} = {L(h2)}$ m. The vertical distance is ${L(h1)} - {L(h2)} = {L(h1-h2)}$ m.",
             "Give each point three coordinates. How far along each cable is the crossing?", [f"Eq({A_[i]}+{S(s)}*({B_[i]-A_[i]}), {C_[i]}+{S(t)}*({D_[i]-C_[i]}))" for i in (0, 1)] + [f"Eq({ha}+{S(s)}*({hb-ha})-({hc}+{S(t)}*({hd-hc})), {S(h1-h2)})"],
             plane(x=(-1, 10), y=(-1, 8), paths=[[A_, B_], [C_, D_]], points=[(*A_, "A"), (*B_, "B"), (*C_, "C"), (*D_, "D")]))


@H.kind("multi-step", 3, [((2, 1, -3), (-1, 2, 2), (3, -1, -2)), ((4, 0, 4), (-1, 2, -2), (-2, 4, -1)), ((0, -1, 0), (1, 1, 3), (3, -3, -4))])
def _(a, b, p):
    e = sub(p, a)
    t = dot(e, b) / dot(b, b)
    k = rt(dot(e, e) - t * t * dot(b, b))
    b2 = tuple(-2 * x for x in b)
    return N(f"The lines ${line(a, b)}$ and ${line(p, b2, MU)}$ are parallel. Find the exact distance between them.", k,
             [(ln(e), "stops-early", "That is the distance between the two given points. The segment between them is not perpendicular to the lines."), (abs(t) * ln(b), "other-ratio", "That is the part along the line, not the part perpendicular to it."), (k**2, "no-root"), (k * ln(b), "one-length", "Divide by the length of the direction vector.")],
             f"The vector between the given points is $\\mathbf{{w}} = {V(e)}$. Its part along the lines is ${LA}{V(b)}$ with ${LA} = \\frac{{{L(dot(e, b))}}}{{{L(dot(b, b))}}} = {L(t)}$. The part perpendicular to the lines is ${V(e)} - {br(t)}{V(b)} = {V(add(e, b, -t))}$. Its length is ${L(k)}$.",
             "The distance is measured perpendicular to the lines. Take any point of one line and find the closest point of the other.", [f"Eq({Mx(e)}.cross({Mx(b)}).norm()/{Mx(b)}.norm(), {sp.sstr(k)})"])


# ---------------------------------------------------------------- I
I_ = Part("I", 2, "The vector product", "The vector product is perpendicular to both vectors. Its length is an area.",
          "Calculate and use the vector product for perpendicular vectors, areas and expressions with vectors.",
          "$|\\mathbf{v} \\times \\mathbf{w}| = |\\mathbf{v}||\\mathbf{w}|\\sin\\theta$ is the area of the parallelogram. Also $\\mathbf{w} \\times \\mathbf{v} = -\\mathbf{v} \\times \\mathbf{w}$ and $\\mathbf{v} \\times \\mathbf{v} = \\mathbf{0}$.")


@I_.kind("direct", 1, [((1, 3, -2), (2, 1, 4), 0), ((3, 0, 1), (-1, 2, 5), 1), ((-2, 4, 1), (3, -1, 2), 0)])
def _(u, v, ij):
    k = cross(u, v)
    st = f"({ijk(u)}) \\times ({ijk(v)})" if ij else f"{V(u)} \\times {V(v)}"
    return E(f"Find ${st}$. Write your answer as $(x,\\ y,\\ z)$.", tm(*k),
             [(tm(k[0], -k[1], k[2]), "middle"), (tm(*neg(k)), "swapped", "The two vectors were taken in the wrong order."), (tm(*[a * b for a, b in zip(u, v)]), "other-ratio", "The components were multiplied one by one. That is not the vector product.")],
             f"The components are ${br(u[1])} \\cdot {br(v[2])} - {br(u[2])} \\cdot {br(v[1])} = {L(k[0])}$, ${br(u[2])} \\cdot {br(v[0])} - {br(u[0])} \\cdot {br(v[2])} = {L(k[1])}$ and ${br(u[0])} \\cdot {br(v[1])} - {br(u[1])} \\cdot {br(v[0])} = {L(k[2])}$. Check: the scalar product with each of the two vectors is $0$.",
             "Check your result with two scalar products. Both must be zero.", cX(u, v, k))


@I_.kind("explain", 2, [((1, 2, -2), (3, 1, 1), 1), ((2, -1, 3), (1, 1, 4), 0), ((3, 2, 4), (-1, 1, 2), 2)])
def _(a, b, i):
    n = cross(a, b)
    s = [("k" if j == i else n[j]) for j in range(3)]
    rest = sum(a[j] * n[j] for j in range(3) if j != i)
    return N(f"It is given that $\\mathbf{{a}} = {V(a)}$ and $\\mathbf{{a}} \\times \\mathbf{{b}} = {V(s)}$. Find the value of $k$.", n[i],
             [(-n[i], "sign"), (-rest, "stops-early", "Divide by the component of $\\mathbf{a}$ that is multiplied by $k$."), (-sum(n[j] for j in range(3) if j != i), "arith", "The sum of the components does not have to be zero. The scalar product with $\\mathbf{a}$ is zero."), (0, "example", "The scalar product is zero, not the component.")],
             f"$\\mathbf{{a}} \\times \\mathbf{{b}}$ is perpendicular to $\\mathbf{{a}}$, so their scalar product is zero: ${' + '.join(f'{br(a[j])} \\cdot ' + ('k' if j == i else br(n[j])) for j in range(3))} = 0$. This gives $k = {L(n[i])}$. The vector $\\mathbf{{b}}$ is not needed.",
             "What angle does $\\mathbf{a} \\times \\mathbf{b}$ make with $\\mathbf{a}$?", [cdot(a, n, 0), f"Eq({Mx(a)}.cross({Mx(b)})[{i}], {S(n[i])})"])


@I_.kind("multi-step", 2, [(5, 4, 12), (6, 5, -18), (13, 2, 10)])
def _(p, q, d):
    k = rt(p * p * q * q - d * d)
    return N(f"The vectors $\\mathbf{{a}}$ and $\\mathbf{{b}}$ satisfy $|\\mathbf{{a}}| = {p}$, $|\\mathbf{{b}}| = {q}$ and $\\mathbf{{a}} \\cdot \\mathbf{{b}} = {d}$. Find $|\\mathbf{{a}} \\times \\mathbf{{b}}|$.", k,
             [(p * q, "arith", "That would be right only if the vectors were perpendicular."), (p * q - abs(d), "not-linear", "Subtract the squares, not the numbers."), (k**2, "no-root"), (k / (p * q), "stops-early", "That is $\\sin\\theta$.")],
             f"$\\cos\\theta = \\frac{{{d}}}{{{p*q}}} = {L(Q(d, p*q))}$, so $\\sin\\theta = \\sqrt{{1 - \\cos^2\\theta}} = {L(k/(p*q))}$. Then $|\\mathbf{{a}} \\times \\mathbf{{b}}| = {p} \\cdot {q} \\cdot {L(k/(p*q))} = {L(k)}$.",
             "The scalar product gives $\\cos\\theta$. Which ratio do you need for the vector product?", [f"Eq({p}*{q}*sin(acos(Rational({d},{p*q}))), {sp.sstr(k)})"])


@I_.kind("figure", 2, [(2, 3, 6, "ACD"), (2, 4, 6, "ACF"), (2, 5, 4, "BDG")])
def _(a, b, c, t):
    v = cub(a, b, c)
    u, w = sub(v[t[1]], v[t[0]]), sub(v[t[2]], v[t[0]])
    n = cross(u, w)
    k = ln(n) / 2
    return N(CUB + f"{dims(a, b, c)}. Find the exact area of triangle ${t}$.", k,
             [(2 * k, "parallelogram"), (ln(u) * ln(w) / 2, "arith", f"The angle at ${t[0]}$ is not a right angle. The sine of the angle is missing."), (k / 2, "half"), (sum(abs(x) for x in n) / 2, "not-linear", "The components of the vector product were added. Take the length of the vector.")],
             f"${ov(t[:2])} = {V(u)}$ and ${ov(t[0] + t[2])} = {V(w)}$. The vector product is ${V(n)}$, with length ${L(ln(n))}$. The area is half of this: ${L(k)}$.",
             "Take two sides that start at the same corner.", cX(u, w, n) + [f"Eq({Mx(n)}.norm()/2, {sp.sstr(k)})"], box(a, b, c, [polygon(*t, fill=True, color="accent")]))


@I_.kind("reverse", 3, [(2, 1, 3), (4, 2, 2), (3, 1, 2)])
def _(a, b, k):
    s, p2 = a * a + b * b, a * a * b * b
    ar = rt(k * k * s + p2) / 2
    return N(f"The points $A{T((a, 0, 0))}$, $B{T((0, b, 0))}$ and $C{T((0, 0, 'k'))}$, where $k > 0$, form a triangle with area ${L(ar)}$. Find the value of $k$.", k,
             [(k * k, "no-root", "That is $k^2$."), (rt(Q(ar**2 - p2) / s) if ar**2 > p2 else None, "parallelogram", "The length of the vector product is twice the area of the triangle."), (sp.radsimp(2 * ar / rt(s)), "arith", "The constant term under the root was left out."), (Q(k, 2), "half")],
             f"${ov('AB')} = {V((-a, b, 0))}$ and ${ov('AC')} = {V((-a, 0, 'k'))}$. The vector product is ${V((ct(b, 'k', True), ct(a, 'k', True), a*b))}$. Its length is twice the area: $\\sqrt{{{s}k^2 + {p2}}} = {L(2*ar)}$. So ${s}k^2 = {L(4*ar**2)} - {p2} = {s*k*k}$ and $k = {k}$.",
             "Find the vector product of two sides in terms of $k$. Its length is twice the area.", [f"Eq(Matrix([-{a},{b},0]).cross(Matrix([-{a},0,{k}])).norm()/2, {sp.sstr(ar)})"])


@I_.kind("multi-step", 3, [((2, 1), (1, -3), 5), ((3, -2), (1, 4), 2), ((1, 2), (4, -1), 3)])
def _(u, v, ar):
    p, q = u[0] * v[1], u[1] * v[0]
    d = p - q
    k = abs(d) * ar
    axb, bxa = "\\mathbf{a} \\times \\mathbf{b}", "\\mathbf{b} \\times \\mathbf{a}"
    return N(f"The parallelogram with sides $\\mathbf{{a}}$ and $\\mathbf{{b}}$ has area ${ar}$. Find the area of the parallelogram with sides ${ab_(u)}$ and ${ab_(v)}$.", k,
             [(abs(p + q) * ar, "sign", "$\\mathbf{b} \\times \\mathbf{a}$ is $-\\mathbf{a} \\times \\mathbf{b}$, so the two mixed terms do not simply add."), (abs(d), "stops-early", "That is the factor. Multiply it by the first area."), (abs(p) * ar, "arith", "The product of $\\mathbf{b}$ with $\\mathbf{a}$ was left out."), (abs(u[0] * v[0] + u[1] * v[1]) * ar, "arith", "$\\mathbf{a} \\times \\mathbf{a}$ and $\\mathbf{b} \\times \\mathbf{b}$ are zero. Only the mixed products stay.")],
             f"$\\mathbf{{a}} \\times \\mathbf{{a}}$ and $\\mathbf{{b}} \\times \\mathbf{{b}}$ are zero, so $({ab_(u)}) \\times ({ab_(v)}) = {comb((p, q), [f'({axb})', f'({bxa})'])} = {ct(d, f'({axb})', True)}$. The area is ${abs(d)} \\cdot {ar} = {k}$.",
             "Expand the vector product. What are $\\mathbf{a} \\times \\mathbf{a}$ and $\\mathbf{b} \\times \\mathbf{a}$?", [f"Eq(Abs(Matrix([[{u[0]},{u[1]}],[{v[0]},{v[1]}]]).det())*{ar}, {k})"])


# ---------------------------------------------------------------- J
J = Part("J", 2, "Planes and their points", "The coefficients of $x$, $y$ and $z$ are a normal vector. One point then gives the constant.",
         "Find the equation of a plane from different conditions and decide which points and lines lie in it.",
         "$\\mathbf{r} \\cdot \\mathbf{n} = \\mathbf{a} \\cdot \\mathbf{n}$ is the same as $ax + by + cz = d$. For three points, find $\\mathbf{n}$ with a vector product.")


@J.kind("direct", 1, [((3, -1, 2), "\\frac{x - 5}{2} = \\frac{y + 1}{-3} = z", (2, -3, 1), (5, -1, 0)), ((1, 4, -2), "\\frac{x}{3} = \\frac{y - 2}{2} = \\frac{z - 6}{-1}", (3, 2, -1), (0, 2, 6)), ((-2, 1, 5), "\\frac{x + 4}{1} = \\frac{y - 3}{4} = \\frac{z - 1}{2}", (1, 4, 2), (-4, 3, 1))])
def _(p, e, n, a):
    d = dot(p, n)
    e = e.replace("\\frac{x + 4}{1}", "x + 4")
    assert dot(a, n) != d
    return E(f"A plane contains the point $P{T(p)}$ and is perpendicular to the line ${e}$. Find the equation of the plane in the form ${pl((n[0], 'b', 'c'), 'd')}$.", f"${pl(n, d)}$",
             [(f"${pl(n, dot(a, n))}$", "constant", "This plane goes through the given point of the line, not through $P$."), (f"${pl(n, 0)}$", "constant"), (f"${pl(p, dot(p, n))}$", "normal")],
             f"The line is perpendicular to the plane, so its direction ${V(n)}$ is a normal vector. The constant comes from $P$: ${dots(n, p)} = {L(d)}$. The plane is ${pl(n, d)}$.",
             "Which vector of the line is a normal vector of the plane?", [cdot(n, p, d), *cart(e, n)])


@J.kind("figure", 2, [(6, 3, 2), (4, 8, 2), (3, 6, 9)])
def _(a, b, c):
    l_ = int(sp.ilcm(a, b, c))
    n = (l_ // a, l_ // b, l_ // c)
    v = dict(O=(0, 0, 0), A=(9, 0, 0), B=(0, 7, 0), C=(0, 0, 5), X=(12, 0, 0), Y=(0, 9, 0), Z=(0, 0, 7))
    return E(f"A plane meets the axes at $A{T((a, 0, 0))}$, $B{T((0, b, 0))}$ and $C{T((0, 0, c))}$. The figure is not to scale. Find the equation of the plane in the form ${pl((n[0], 'p', 'q'), 'r')}$.", f"${pl(n, l_)}$",
             [(f"${pl((a, b, c), l_)}$", "normal", "The intercepts are not the coefficients. Substitute $A$, $B$ and $C$."), (f"${pl(n, 1)}$", "constant"), (f"${pl((n[0], n[2], n[1]), l_)}$", "swapped", "The coefficients of $y$ and $z$ are in the wrong places.")],
             f"The equation $\\frac{{x}}{{{a}}} + \\frac{{y}}{{{b}}} + \\frac{{z}}{{{c}}} = 1$ is true at all three points. Multiply by ${l_}$: ${pl(n, l_)}$. You can also use ${ov('AB')} \\times {ov('AC')}$ as a normal vector.",
             "At $A$ both $y$ and $z$ are zero. What does this say about the coefficient of $x$?", [f"Eq({n[0]}*{a}, {l_})", f"Eq({n[1]}*{b}, {l_})", f"Eq({n[2]}*{c}, {l_})"],
             draw({k: pr(p) for k, p in v.items()}, [{"kind": "ray", "from": "O", "to": k} for k in "XYZ"] + [polygon("A", "B", "C", fill=True, color="accent")], show="OABC", size=8))


@J.kind("multi-step", 2, [((1, 0, 2), (3, 1, 1), (2, 2, 3), (4, 5)), ((0, 1, -1), (2, 0, 1), (1, 3, 2), (-1, 4)), ((2, -1, 1), (1, 1, 0), (4, 0, 3), (3, 7))])
def _(a, b, c, xy):
    u, w = sub(b, a), sub(c, a)
    n = prim(cross(u, w))
    n = n if n[0] > 0 else tuple(-x for x in n)
    d = dot(n, a)
    s = n[0] * xy[0] + n[1] * xy[1]
    k = (d - s) / n[2]
    return N(f"The points $A{T(a)}$, $B{T(b)}$, $C{T(c)}$ and $D{T((*xy, 'k'))}$ lie in one plane. Find the value of $k$.", k,
             [(Q(-s, n[2]), "constant", "The plane does not go through the origin."), ((d + s) / n[2], "sign"), (-k, "sign"), (d - s, "arith", "Divide by the coefficient of $z$."), (d, "stops-early", "That is the constant in the equation of the plane.")],
             f"${ov('AB')} = {V(u)}$ and ${ov('AC')} = {V(w)}$. Their vector product is ${V(cross(u, w))}$, so the plane $ABC$ is ${pl(n, d)}$. Substitute $D$: ${L(s)} {ct(n[2], 'k')} = {L(d)}$, so $k = {L(k)}$.",
             "Find the equation of the plane through $A$, $B$ and $C$. Then substitute $D$.", [f"Eq({Mx(cross(u, w))}.dot({Mx(sub((*xy, k), a))}), 0)"])


@J.kind("reverse", 2, [((1, -2, 3), (2, "k", 1), (3, 2, -4)), ((4, 0, -1), ("k", 3, 2), (2, -4, 1)), ((2, 5, 1), (3, -2, "k"), (1, 3, 3))])
def _(a, b, n):
    i = b.index("k")
    k = Q(-sum(b[j] * n[j] for j in range(3) if j != i), n[i])
    d = dot(a, n)
    return E(f"The line ${line(a, b)}$ lies in the plane ${pl(n, 'd')}$. Find the pair $(k,\\ d)$.", tm(k, d),
             [(tm(-k, d), "sign"), (tm(d, k), "swapped"), (tm(k, 0), "constant", "The point of the line must satisfy the equation of the plane.")],
             f"The direction of the line is perpendicular to the normal vector: ${' + '.join(('k' if j == i else br(b[j])) + ' \\cdot ' + br(n[j]) for j in range(3))} = 0$, so $k = {L(k)}$. The point ${T(a)}$ lies in the plane: $d = {dots(n, a)} = {L(d)}$.",
             "There are two conditions: one for the direction and one for a point.", [f"Eq({Mx([k if j == i else b[j] for j in range(3)])}.dot({Mx(n)}), 0)", cdot(a, n, d)])


@J.kind("multi-step", 3, [((1, 1, 1), (4, -1, 1), (2, -1, 2), 5), ((5, 1, 0), (0, 0, 2), (1, 3, -1), 4), ((0, 1, -1), (2, 1, 1), (3, -2, 1), 2)])
def _(a, b, n, d):
    fa, fb = dot(a, n) - d, dot(b, n) - d
    assert fa * fb < 0
    t = fa / (fa - fb)
    u = sub(b, a)
    return N(f"The plane ${pl(n, d)}$ cuts the segment from $A{T(a)}$ to $B{T(b)}$ at the point $P$, and $AP = tAB$. Find the value of $t$.", t,
             [(1 - t, "swapped", "That is the part $\\frac{PB}{AB}$."), (abs(fa / fb), "stops-early", "That is the ratio $\\frac{AP}{PB}$. The question asks for the part of the whole segment."), (-t, "sign"), (-Q(dot(a, n)) / dot(u, n), "constant", f"The right side of the equation of the plane is ${d}$, not $0$.")],
             f"The position vector of $P$ is ${V(a)} + t{V(u)}$. Substitute into the equation of the plane: ${L(dot(a, n))} {ct(dot(u, n), 't')} = {d}$. So $t = {L(t)}$.",
             "Write the coordinates of $P$ with $t$ and substitute them into the plane.", [f"Eq({Mx(add(a, u, t))}.dot({Mx(n)}), {d})"])


@J.kind("multi-step", 3, [((2, 1, 3), (1, 2, -1), (0, 1, 2)), ((-1, 2, 4), (2, 1, 1), (1, -1, 2)), ((3, 0, -2), (1, 1, 3), (2, -1, 1))])
def _(P, b, c):
    n = prim(cross(b, c))
    n = n if n[0] > 0 else tuple(-x for x in n)
    d = dot(n, P)
    a1, a2 = add(P, b, -1), add(P, c, 2)
    nm = (n[0], -n[1], n[2])
    par_ = "" if tuple(cross(b, c)) == n else f", which is parallel to ${V(n)}$"
    return E(f"The lines ${line(a1, b)}$ and ${line(a2, c, MU)}$ intersect. Find the equation of the plane that contains both lines, in the form ${pl((n[0], 'b', 'c'), 'd')}$.", f"${pl(n, d)}$",
             [(f"${pl(nm, dot(nm, a1))}$", "middle"), (f"${pl(n, 0) if d else pl(n, 1)}$", "constant", "Substitute a point of one of the lines to find the constant."), (f"${pl(add(b, c), dot(add(b, c), a1))}$", "normal", "The sum of the directions is parallel to the plane. It is not a normal vector.")],
             f"A normal vector is perpendicular to both directions: ${V(b)} \\times {V(c)} = {V(cross(b, c))}${par_}. The point ${T(a1)}$ lies in the plane, so $d = {dots(n, a1)} = {L(d)}$. The plane is ${pl(n, d)}$.",
             "Which vector is perpendicular to both directions?", [cdot(n, b, 0), cdot(n, c, 0), cdot(n, a1, d), cdot(n, a2, d)])


@J.kind("explain", 2, [("Two planes that are both perpendicular to a third plane are parallel to each other.", "Sometimes", "Look at two walls of a room and the floor. Two opposite walls are parallel, but two walls that meet at a corner are not. All of them are perpendicular to the floor.", "Think of the walls and the floor of a room.", dict(Always="Think of two walls that meet at a corner of the room.", Never="Think of two opposite walls of the room.")),
                       ("Two different lines that are both perpendicular to the same plane are parallel to each other.", "Always", "Both lines have the direction of the normal vector of the plane. Different lines with the same direction are parallel.", "What is the direction of a line that is perpendicular to a plane?", dict(Sometimes="Try to draw two such lines with different directions. Is it possible?", Never="Think of two vertical posts on flat ground.")),
                       ("Two different planes have exactly one point in common.", "Never", "Two different planes are parallel, with no common point, or they meet in a line, with infinitely many common points.", "Which figures can two planes have in common?", dict(Always="Parallel planes have no common point.", Sometimes="If two different planes meet, their common points form a whole line."))])
def _(s, a, why, hint, fb):
    return E(f"Is this statement about space true always, sometimes or never? “{s}” Answer with one word.", a, [(w, "example", x) for w, x in fb.items()] + [("Only when a plane goes through the origin", "example", "The position of the origin does not matter here.")], why, hint, None)


# ---------------------------------------------------------------- K
K = Part("K", 3, "Angles, distances and intersections with planes", "Work with normal vectors. For a line and a plane the scalar product gives a sine.",
         "Find angles and distances with planes, lines where planes meet, and reflections in a plane.",
         "Between two planes: $\\cos\\theta = \\frac{|\\mathbf{n}_1 \\cdot \\mathbf{n}_2|}{|\\mathbf{n}_1||\\mathbf{n}_2|}$. Between a line and a plane: $\\sin\\theta = \\frac{|\\mathbf{d} \\cdot \\mathbf{n}|}{|\\mathbf{d}||\\mathbf{n}|}$.")


@K.kind("direct", 2, [((1, 2, -1), (3, 1, 2), (4, 1, -2), 7), ((0, 3, 5), (2, 2, -3), (-1, 3, 1), 4), ((-2, 1, 0), (1, -4, 2), (3, 2, 1), 9)])
def _(a, d, n, c):
    if n[0] < 0:
        n, c = tuple(-x for x in n), -c
    s = abs(dot(d, n)) / (ln(d) * ln(n))
    k = deg_(s, math.asin)
    return A3(f"Find the acute angle between the line ${line(a, d)}$ and the plane ${pl(n, c)}$. Give your answer in degrees, correct to 3 significant figures.", k,
              [(90 - k, "complement", "That is the angle with the normal vector. The angle with the plane is its complement."), (90 + k, "complement", "This is an obtuse angle with the normal vector."), (k / 2, "half")],
              f"The direction is $\\mathbf{{d}} = {V(d)}$ and the normal is $\\mathbf{{n}} = {V(n)}$. $\\mathbf{{d}} \\cdot \\mathbf{{n}} = {dots(d, n)} = {L(dot(d, n))}$. So $\\sin\\theta = {cosf(d, n, True)}$ and $\\theta = {sf(k)}^\\circ$.",
              "The scalar product compares the line with the normal, not with the plane itself.", [cang(d, n, sf(k), "asin")])


@K.kind("reverse", 2, [(("k", -3, 2), ("k", "k", 1), "k^2 - 3k + 2", 1, 2), (("k", 1, -5), ("k", "4k", 1), "k^2 + 4k - 5", -5, 1), (("k", "k", -6), ("k", -1, 2), "k^2 - k - 12", -3, 4)])
def _(u, v, e, p, q):
    val = lambda w, k: [k if x == "k" else 4 * k if x == "4k" else x for x in w]
    return E(f"The planes ${pl(u, 5)}$ and ${pl(v, 2)}$ are perpendicular. Find both possible values of $k$.", xs([p, q]),
             [(xs([-q, -p]), "sign", "Both signs are wrong. Factorise the quadratic expression again."), (f"${q}$", "one-of-two"), (f"${p}$", "one-of-two")],
             f"Perpendicular planes have perpendicular normal vectors: ${V(u)} \\cdot {V(v)} = {e} = 0$. So $(k {sg(-p)})(k {sg(-q)}) = 0$ and $k = {p}$ or $k = {q}$.",
             "What can you say about the two normal vectors?", [cdot(val(u, w), val(v, w), 0) for w in (p, q)])


@K.kind("multi-step", 2, [((1, 1, -2), 4, (2, -1, 1), 5), ((1, -1, 2), 3, (3, 1, -2), 1), ((2, 1, 1), 6, (1, 3, -2), 2)])
def _(n1, d1, n2, d2):
    x = cross(n1, n2)
    c = prim(x)
    i = next(j for j in range(3) if c[j])
    c = c if c[i] > 0 else tuple(-y for y in c)
    r = [j for j in range(3) if j != i]
    q = [c[j] for j in r]
    sh = [None] * 3
    sh[i], sh[r[0]], sh[r[1]] = c[i], "p", "q"
    par_ = "" if tuple(x) == c else f", which is parallel to ${V(c)}$"
    return E(f"The planes ${pl(n1, d1)}$ and ${pl(n2, d2)}$ meet in a line $L$. The vector ${V(sh)}$ is parallel to $L$. Find the pair $(p,\\ q)$.", tm(*q),
             [(tm(-q[0], q[1]) if q[0] else tm(q[0], -q[1]), "sign"), (tm(*[n1[j] + n2[j] for j in r]), "normal", "The sum of the normals does not lie in both planes."), (tm(q[0], -q[1]) if q[0] else tm(q[1], q[0]), "sign" if q[0] else "swapped"), (tm(*[n1[j] for j in r]), "normal", "These are components of a normal vector. The normal is perpendicular to $L$, not parallel to it.")],
             f"$L$ lies in both planes, so it is perpendicular to both normal vectors. ${V(n1)} \\times {V(n2)} = {V(x)}${par_}. So $(p,\\ q) = {T(q)}$.",
             "The line lies in both planes. How does its direction lie to the two normal vectors?", [cdot(c, n1, 0), cdot(c, n2, 0)])


@K.kind("figure", 3, [(1, 2), (2, 3), (3, 4)])
def _(a, h):
    k = Q(a * a, a * a + h * h)
    s = 2 * a
    v = dict(A=(s, 0, 0), B=(s, s, 0), C=(0, s, 0), D=(0, 0, 0), V=(a, a, h * 1.0))
    n1, n2 = (h, 0, a), (0, h, a)
    return N(f"A pyramid has a square base $ABCD$ with side ${s}$. The top $V$ is at height ${h}$ above the centre of the base. Find the exact value of $\\cos\\theta$, where $\\theta$ is the acute angle between the planes $VAB$ and $VBC$.", k,
             [(sp.radsimp(a / rt(a * a + h * h)), "other-ratio", "That is the cosine of the angle between a side face and the base."), (-k, "modulus", "The angle has to be acute, so take the absolute value."), (Q(s * s, s * s + h * h), "arith", "The centre of the base is at half the side from each edge."), (Q(h * h, a * a + h * h), "normal", "Check the two normal vectors. Each must be perpendicular to two edges of its face.")],
             f"Put the centre of the base at the origin, with axes parallel to the sides: $V(0,\\ 0,\\ {h})$, $A({a},\\ -{a},\\ 0)$, $B({a},\\ {a},\\ 0)$, $C(-{a},\\ {a},\\ 0)$. The normals of $VAB$ and $VBC$ are ${V(n1)}$ and ${V(n2)}$. So $\\cos\\theta = \\frac{{{a}^2}}{{{h}^2 + {a}^2}} = {L(k)}$.",
             "Place the pyramid in a coordinate system. Find a normal vector for each of the two faces.", [f"Eq(Matrix([0,{s},0]).dot({Mx(n1)}), 0)", f"Eq(Matrix([{a},{a},-{h}]).dot({Mx(n1)}), 0)", f"Eq(Matrix([{a},{a},-{h}]).dot({Mx(n2)}), 0)", f"Eq(Matrix([{s},0,0]).dot({Mx(n2)}), 0)", f"Eq({Mx(n1)}.dot({Mx(n2)})/({Mx(n1)}.norm()*{Mx(n2)}.norm()), {S(k)})"],
             draw({i: pr(p) for i, p in v.items()}, [seg("D", "A", dashed=True), seg("D", "C", dashed=True), seg("D", "V", dashed=True), seg("A", "B"), seg("B", "C"), seg("A", "V"), seg("B", "V"), seg("C", "V")], show="ABCDV", size=8))


@K.kind("reverse", 3, [((1, 2, 2), 3, 1, 4), ((2, -1, 2), 1, 2, 2), ((2, 3, -6), 5, 1, 3)])
def _(n, d, f, k):
    r = int(ln(n))
    n2 = tuple(f * x for x in n)
    s = [f * (d - k * r), f * (d + k * r)]
    if f == 1:
        why = f"The normal vector ${V(n)}$ has length ${r}$, so the distance is $\\frac{{|d - {d}|}}{{{r}}} = {k}$. Then $d - {d} = \\pm {k*r}$, and $d = {s[0]}$ or $d = {s[1]}$."
    else:
        why = f"Divide the second equation by ${f}$: ${pl(n, '\\frac{d}{2}')}$. The normal vector ${V(n)}$ has length ${r}$, so the distance is $\\frac{{1}}{{{r}}}\\left|\\frac{{d}}{{2}} - {d}\\right| = {k}$. Then $\\frac{{d}}{{2}} - {d} = \\pm {k*r}$, and $d = {s[0]}$ or $d = {s[1]}$."
    return E(f"The distance between the parallel planes ${pl(n, d)}$ and ${pl(n2, 'd')}$ is ${k}$. Find both possible values of $d$.", xs(s),
             [(xs([f * (d - k), f * (d + k)]), "one-length", "The length of the normal vector was left out. It is not $1$."), (f"${s[1]}$", "one-of-two"), (xs([-s[1], -s[0]]), "sign")], why,
             "How long is the normal vector? The second plane can lie on either side.", [f"Eq(Abs({S(Q(v, f))} - {d})/{Mx(n)}.norm(), {k})" for v in s])


@K.kind("multi-step", 3, [((1, 2, -1), 3, (2, -1, 1), 1, 2, 1), ((1, -1, 2), 4, (1, 3, 1), 2, 2, -1), ((2, 1, 1), 5, (3, -2, 4), 1, -1, 2)])
def _(n1, d1, n2, d2, p, q):
    n = tuple(p * x + q * y for x, y in zip(n1, n2))
    d = p * d1 + q * d2
    e = lambda i: f"{comb((n1[i], n2[i]), 'st')} = {n[i]}"
    return E(f"The planes ${pl(n1, d1)}$, ${pl(n2, d2)}$ and ${pl((n[0], 'a', n[2]), 'b')}$ meet in a line. Find the pair $(a,\\ b)$.", tm(n[1], d),
             [(tm(d, n[1]), "swapped"), (tm(q * n1[1] + p * n2[1], q * d1 + p * d2), "swapped", "The two factors are in the wrong places. Check the coefficients of $x$ and $z$."), (tm(n1[1] + n2[1], d1 + d2), "arith", "The first two equations were only added. Check the coefficients of $x$ and $z$.")],
             f"The third equation must be $s$ times the first plus $t$ times the second. The coefficients of $x$ and $z$ give ${e(0)}$ and ${e(2)}$, so $s = {p}$ and $t = {q}$. Then $a = {br(p)} \\cdot {br(n1[1])} + {br(q)} \\cdot {br(n2[1])} = {n[1]}$ and $b = {br(p)} \\cdot {br(d1)} + {br(q)} \\cdot {br(d2)} = {d}$.",
             "If all three planes share a line, the third equation gives nothing new. It is a combination of the other two.", [f"Eq(Matrix([[{n1[0]},{n1[1]},{n1[2]}],[{n2[0]},{n2[1]},{n2[2]}],[{n[0]},{n[1]},{n[2]}]]).det(), 0)", f"Eq(Matrix([[{n1[0]},{n1[2]},{d1}],[{n2[0]},{n2[2]},{d2}],[{n[0]},{n[2]},{d}]]).det(), 0)"])


@K.kind("multi-step", 3, [((3, 5, 1), (1, 2, -1), 0), ((4, -1, 6), (2, -1, 2), 3), ((-1, 0, 5), (1, -1, 3), 3)])
def _(p, n, d):
    t = (d - dot(p, n)) / dot(n, n)
    F_, I2 = add(p, n, t), add(p, n, 2 * t)
    return E(f"The point $P'$ is the reflection of $P{T(p)}$ in the plane ${pl(n, d)}$. Find the coordinates of $P'$.", tm(*I2),
             [(tm(*F_), "stops-early", "That is the point where the perpendicular meets the plane. The image is twice as far."), (tm(*add(p, n, -2 * t)), "sign"), (tm(*neg(p)), "arith", "This is the reflection in the origin, not in the plane.")],
             f"The line through $P$ perpendicular to the plane is ${line(p, n)}$. Substitute into the plane: ${L(dot(p, n))} + {L(dot(n, n))}{LA} = {d}$, so ${LA} = {L(t)}$. The image is twice as far, at ${LA} = {L(2*t)}$: $P'{T(I2)}$.",
             "Go from $P$ along the normal vector to the plane. Then go the same distance again.", [cdot(tuple((x + y) / 2 for x, y in zip(p, I2)), n, d)] + [f"Eq({Mx(sub(I2, p))}.cross({Mx(n)})[{j}], 0)" for j in range(3)])


# ---------------------------------------------------------------- L
LL = Part("L", 3, "Exam-style problems", "Write down what you know as vectors or as one identity. Then decide which result you need.",
          "Join trigonometry, lines and planes in longer problems and real situations.",
          "Use an earlier result when the problem says hence. In a situation, set up a coordinate system and name the unknown parameter.")


@LL.kind("multi-step", 3, [("\\cot x - \\tan x = 2\\cot 2x", "\\cot x - \\tan x = 2", "$2\\cot 2x = 2$, so $\\tan 2x = 1$", [pi / 8, 5 * pi / 8], [([pi / 8], "one-only"), ([pi / 4, 5 * pi / 4], "stops-early", "These are the values of $2x$."), ([pi / 8, 3 * pi / 8], "wrong-pair", "This is the symmetry of sine. The tangent repeats after $\\pi$.")], "cos(x)/sin(x)-tan(x)-2"),
                           ("\\csc 2x + \\cot 2x = \\cot x", "\\csc 2x + \\cot 2x = 3\\tan x", "$\\cot x = 3\\tan x$, so $\\tan^2 x = \\frac{1}{3}$ and $\\tan x = \\pm\\frac{1}{\\sqrt{3}}$", [pi / 6, 5 * pi / 6], [([pi / 6], "one-only", "The equation for $\\tan^2 x$ also has a negative root."), ([pi / 3, 2 * pi / 3], "not-flipped", "Here $\\tan^2 x = 3$ was used."), ([pi / 6, 7 * pi / 6], "extra", "The second value is not in the interval, and the negative root is missing.")], "(1+cos(2*x))/sin(2*x)-3*tan(x)"),
                           ("\\tan x + \\cot x = 2\\csc 2x", "\\tan x + \\cot x = 4", "$2\\csc 2x = 4$, so $\\sin 2x = \\frac{1}{2}$", [pi / 12, 5 * pi / 12], [([pi / 12], "one-only"), ([pi / 6, 5 * pi / 6], "stops-early", "These are the values of $2x$."), ([pi / 12, 11 * pi / 12], "wrong-pair", "This is the symmetry of cosine. For sine the second value of $2x$ is $\\pi$ minus the first.")], "tan(x)+cos(x)/sin(x)-4")])
def _(g, e, st, s, w, chk):
    return E(f"It is given that ${g}$ for all $x$ for which both sides are defined. Hence solve the equation ${e}$ for $0 < x < \\pi$. Give all solutions.", xs(s), [(xs(a), *b) for a, *b in w],
             f"With the given result the equation becomes {st}. In the interval the solutions are {xs(s)}.", "Use the given result, so that the equation becomes shorter.", [f"Abs(N(({chk}).subs(x, {sp.sstr(v)}))) < 10**(-12)" for v in s])


@LL.kind("figure", 3, [((8, 6), 4, 6, 7), ((10, 4), 4, 8, 6), ((6, 9), 3, 7, 6)])
def _(r, ho, ha, hc):
    a, b = r
    u, w = (a, 0, ha - ho), (0, b, hc - ho)
    n = cross(u, w)
    k = deg_(n[2] / ln(n))
    return A3(f"A sloping roof is part of one plane. The plan shows it from above as the rectangle $OABC$, in metres. The roof is ${ho}$ m above the ground at $O$, ${ha}$ m at $A$ and ${hc}$ m at $C$. Find the angle between the roof and the horizontal in degrees, correct to 3 significant figures.", k,
              [(90 - k, "complement"), (deg_(Q(ha - ho, a), math.atan), "stops-early", "That is the slope along the edge $OA$ only."), (deg_(Q(hc - ho, b), math.atan), "stops-early", "That is the slope along the edge $OC$ only.")],
              f"Two edges of the roof have directions ${V(u)}$ and ${V(w)}$. Their vector product ${V(n)}$ is normal to the roof, and ${V((0, 0, 1))}$ is normal to a horizontal plane. So $\\cos\\theta = \\frac{{{L(n[2])}}}{{{L(ln(n))}}}$ and $\\theta = {sf(k)}^\\circ$.",
              "Find a normal vector of the roof. Which vector is normal to a horizontal plane?", [near(f"acos({Mx(u)}.cross({Mx(w)}).dot(Matrix([0,0,1]))/{Mx(u)}.cross({Mx(w)}).norm())*180/pi", sf(k))],
              plane(x=(-1, a + 2), y=(-1, b + 2), paths=[[(0, 0), (a, 0), (a, b), (0, b), (0, 0)]], points=[(0, 0, "O"), (a, 0, "A"), (a, b, "B"), (0, b, "C")]))


@LL.kind("figure", 3, [(1, 6, 1), (3, 8, Q(1, 2)), (2, 6, Q(4, 7))])
def _(a, b, k):
    k = Q(k)
    x = sp.Symbol("x")
    s = sorted(sp.solve(k * (x**2 + a * b) - (b - a) * x, x))
    q = (b - a) / k
    return E(f"A screen on a wall has its lower edge ${a}$ m and its upper edge ${b}$ m above the eye level of a viewer. The viewer $V$ is $x$ m from the wall. The lines from $V$ to the two edges of the screen make an angle $\\theta$, where $\\tan\\theta = {L(k)}$. The figure is not to scale. Find both possible values of $x$.", xs(s),
             [(f"${L(s[1])}$", "one-of-two"), (f"${L(q)}$", "stops-early", "This is the distance for a screen whose lower edge is at eye level."), (f"${L(s[0])}$", "one-of-two")],
             f"$\\theta$ is the difference of two angles with tangents $\\frac{{{b}}}{{x}}$ and $\\frac{{{a}}}{{x}}$. The compound angle identity gives $\\tan\\theta = \\frac{{{ct(b-a, 'x', True)}}}{{x^2 + {a*b}}}$. This equals ${L(k)}$, so $x^2 - {L(q)}x + {a*b} = 0$ and $x = {L(s[0])}$ or $x = {L(s[1])}$.",
             "Write $\\theta$ as the difference of two angles at $V$ and use the identity for $\\tan(A - B)$.", [f"Eq((Rational({b},{v})-Rational({a},{v}))/(1+Rational({a*b},{v**2})), {S(k)})" for v in s],
             draw({"V": (0, 0), "W": (7, 0), "P": (7, 1.6), "R": (7, 5)}, [seg("V", "W", "x m", dashed=True), seg("W", "P"), seg("P", "R", color="accent"), seg("V", "P"), seg("V", "R"), ang("V", "P", "R", "θ", radius=1.6), ang("W", "V", "P", right=True)], show="V", size=8))


@LL.kind("modelling", 3, [((-15, -20, 8), (3, 4, 0), 17), ((-26, 7, 5), (4, -3, 0), 15), ((-21, -28, 8), (6, 8, 0), 17)])
def _(a, v, R_):
    A_, B_, C_ = dot(v, v), 2 * dot(a, v), dot(a, a)
    t = sp.Symbol("t")
    s = sorted(sp.solve(A_ * t**2 + B_ * t + C_ - R_ * R_, t))
    k = s[1] - s[0]
    w = ln(v)
    return N(f"A radar station at the origin sees every aircraft that is at most ${R_}$ km away. At time $t$ minutes an aircraft has position $\\mathbf{{r}} = {V(a)} + t{V(v)}$, in kilometres. For how many minutes does the radar see it?", k,
             [(s[1], "stops-early", "That is the time when the aircraft leaves the region."), (s[0], "stops-early", "That is the time when the aircraft enters the region."), (k * w, "stops-early", "That is a distance in kilometres. Divide by the speed."), (Q(2 * R_, w), "arith", "The aircraft does not fly through the station itself, so it does not cross a full diameter.")],
             f"The aircraft is on the edge of the region when $|\\mathbf{{r}}|^2 = {R_}^2$. This gives ${L(A_)}t^2 {ct(B_, 't')} + {L(C_)} = {R_*R_}$, with solutions $t = {L(s[0])}$ and $t = {L(s[1])}$. The aircraft is seen for ${L(s[1])} - {L(s[0])} = {L(k)}$ minutes.",
             "Write the square of the distance from the origin in terms of $t$.", [f"Eq(({Mx(a)} + {S(u)}*{Mx(v)}).norm(), {R_})" for u in s])


@LL.kind("figure", 3, [(4, "ACM", "the midpoint of $OD$", (0, 0, Q(1, 2)), "F"), (6, "DBM", "the midpoint of $AE$", (1, 0, Q(1, 2)), "O"), (8, "EGM", "the midpoint of $BC$", (Q(1, 2), 1, 0), "B")])
def _(s, t, tx, m0, far):
    v = cub(s, s, s)
    v["M"] = tuple(Q(x) * s for x in m0)
    P0, P1, P2 = (v[x] for x in t)
    x = cross(sub(P1, P0), sub(P2, P0))
    n = prim(x)
    n = n if n[0] > 0 else tuple(-y for y in n)
    d = dot(n, P0)
    fd = abs(dot(n, v[far]) - d)
    k = sp.radsimp(fd / ln(n))
    return N(f"The cube $OABCDEFG$ has side ${s}$, with $O$ at the origin and $OA$, $OC$ and $OD$ along the positive $x$, $y$ and $z$ axes. $M$ is {tx}. Find the exact distance from ${far}$ to the plane ${t}$.", k,
             [(fd, "one-length", "Divide by the length of the normal vector."), (fd / dot(n, n), "no-root", "Divide by the length of the normal vector, not by its square."), (k / 2, "half"), (2 * k, "double")],
             f"$M$ is ${T(v['M'])}$. The vector product ${ov(t[:2])} \\times {ov(t[0] + t[2])}$ is parallel to ${V(n)}$, so the plane is ${pl(n, d)}$. At ${far}{T(v[far])}$ the left side is ${L(dot(n, v[far]))}$. The distance is $\\frac{{|{L(dot(n, v[far]))} - {L(d)}|}}{{{L(ln(n))}}} = {L(k)}$.",
             "Find the equation of the plane first. Then go from the point along the normal vector.", [f"Eq({Mx(sub(P1, P0))}.dot({Mx(n)}), 0)", f"Eq({Mx(sub(P2, P0))}.dot({Mx(n)}), 0)", f"Eq(simplify(Abs({Mx(sub(v[far], P0))}.dot({Mx(n)}))/{Mx(n)}.norm() - {sp.sstr(k)}), 0)"],
             box(s, s, s, [polygon(*t, fill=True, color="accent")], dict(M=v["M"])))


@LL.kind("modelling", 3, [((1, -2, 1), 8, (1, -1, -1), (0, 1, -1)), ((2, -1, 2), -5, (-3, -2, 4), (-4, 6, 6)), ((2, 1, -1), -2, (-4, 4, 4), (0, -5, 2))])
def _(n, d, a, b):
    t = (d - dot(a, n)) / dot(n, n)
    im = add(a, n, 2 * t)
    k = ln(sub(b, im))
    assert k.is_Integer and (dot(a, n) - d) * (dot(b, n) - d) > 0
    da, db = abs(dot(a, n) - d) / ln(n), abs(dot(b, n) - d) / ln(n)
    return N(f"A flat mirror lies in the plane ${pl(n, d)}$. Light goes from a lamp at $A{T(a)}$ to the mirror and then to $B{T(b)}$ on the same side, and it takes the shortest such path. Find the length of this path.", k,
             [(ln(sub(b, a)), "stops-early", "That is the direct distance $AB$. The light has to touch the mirror."), (sp.radsimp(da + db) if abs(float(da + db - k)) > 0.2 else None, "arith", "This adds the two shortest distances to the mirror. They do not meet it at the same point."), (k**2, "no-root"), (ln(sub(b, add(a, n, t))), "stops-early", "The point $A$ was moved to the mirror, but the image lies on the other side of it.")],
             f"Reflect $A$ in the plane. The line ${line(a, n)}$ meets the plane at ${LA} = {L(t)}$, so the image is at ${LA} = {L(2*t)}$: $A'{T(im)}$. For every point $P$ of the mirror $AP = A'P$, so the shortest path has length $A'B = \\sqrt{{{' + '.join(L(x*x) for x in sub(b, im))}}} = {L(k)}$.",
             "Reflect $A$ in the mirror. Why does this turn the path into one straight segment?", [cdot(tuple((x + y) / 2 for x, y in zip(a, im)), n, d), f"Eq({Mx(sub(b, im))}.norm(), {k})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Look for the idea before you calculate. Each problem has a short solution.",
         "Use the ideas of the whole unit in problems that need a new step.",
         "Give a new name to an angle, a parameter or a distance, and use a result of the unit in an unusual place.")


@X.kind("figure", 4, [((3, 3, 3), "AC", "OG"), ((2, 2, 1), "AC", "OF"), ((2, 4, 6), "OB", "CD")])
def _(dm_, p, q):
    v = cub(*dm_)
    u, w = sub(v[p[1]], v[p[0]]), sub(v[q[1]], v[q[0]])
    n = prim(cross(u, w))
    n = n if next(x for x in n if x) > 0 else tuple(-x for x in n)
    e = sub(v[q[0]], v[p[0]])
    d = abs(dot(e, n))
    k = sp.radsimp(d / ln(n))
    assert d
    w_ = ov(p[0] + q[0])
    return N(CUB + f"{dims(*dm_)}. Find the exact shortest distance between the lines $({p})$ and $({q})$.", k,
             [(d, "one-length", "Divide by the length of the common perpendicular vector."), (ln(e), "stops-early", f"That is the length ${p[0]}{q[0]}$. This segment is not perpendicular to both lines."), (Q(d) / dot(n, n), "no-root", "Divide by the length of the vector, not by its square."), (sp.Integer(0), "example", "The lines are skew, so they have no common point.")],
             f"The directions are ${V(u)}$ and ${V(w)}$. Their vector product is parallel to $\\mathbf{{n}} = {V(n)}$, which is perpendicular to both lines. The shortest distance is the part of ${w_} = {V(e)}$ along $\\mathbf{{n}}$: $\\frac{{|{w_} \\cdot \\mathbf{{n}}|}}{{|\\mathbf{{n}}|}} = \\frac{{{L(d)}}}{{{L(ln(n))}}} = {L(k)}$.",
             "Find a plane that contains one line and is parallel to the other.", [cdot(n, u, 0), cdot(n, w, 0), f"Eq(simplify(Abs({Mx(e)}.dot({Mx(n)}))/{Mx(n)}.norm() - {sp.sstr(k)}), 0)"], box(*dm_, [seg(p[0], p[1], color="accent"), seg(q[0], q[1], color="accent")]))


@X.kind("explain", 4, [((2, -1, 2), 18, (0, 0, 0)), ((1, 4, -8), 27, (0, 0, 0)), ((3, 2, 6), 14, (1, 1, -2))])
def _(n, d, c):
    v = d - dot(n, c)
    k = Q(v * v, dot(n, n))
    sh = any(c)
    e = " + ".join(f"({x} {sg(-a)})^2" if a else f"{x}^2" for x, a in zip("xyz", c))
    o = f"the point ${T(c)}$" if sh else "the origin"
    return N(f"The real numbers $x$, $y$ and $z$ satisfy ${pl(n, d)}$. Find the least possible value of ${e}$.", k,
             [(rt(k), "stops-early", "That is the distance. The question asks for its square."), (Q(d * d, dot(n, n)) if sh else None, "constant", f"This is the value for the distance from the origin. The expression measures the distance from {o}."), (v, "one-length", "The length of the normal vector was not used."), (Q(v * v), "one-length", "Divide by the square of the length of the normal vector.")],
             f"The expression is the square of the distance from {o} to a point of the plane ${pl(n, d)}$. The least distance is measured along the normal vector: $\\frac{{|{d} - {br(dot(n, c))}|}}{{{L(ln(n))}}} = {L(rt(k))}$. The least value is its square, ${L(k)}$.",
             "What does the equation describe in space? What does the expression measure?", [f"Eq(({d}-({Mx(n)}.dot({Mx(c)})))**2/{Mx(n)}.dot({Mx(n)}), {S(k)})", cdot(add(c, n, Q(v, dot(n, n))), n, d)])


@X.kind("reverse", 4, [("8c^3 - 6c - 1 = 0", "\\frac{1}{2}", pi / 3, [7 * pi / 9, 5 * pi / 9], "8*c**3-6*c-1"), ("8c^3 - 6c + 1 = 0", "-\\frac{1}{2}", 2 * pi / 3, [4 * pi / 9, 8 * pi / 9], "8*c**3-6*c+1"), ("8c^3 - 6c + \\sqrt{3} = 0", "-\\frac{\\sqrt{3}}{2}", 5 * pi / 6, [7 * pi / 18, 17 * pi / 18], "8*c**3-6*c+sqrt(3)")])
def _(e, r, t, w, chk):
    k = t / 3
    return N(f"It is given that $\\cos 3\\alpha = 4\\cos^3\\alpha - 3\\cos\\alpha$. The largest solution of the equation ${e}$ is $c = \\cos\\alpha$, where $0 \\le \\alpha \\le \\pi$. Find the exact value of $\\alpha$.", k,
             [(w[0], "one-only", "This gives another solution of the equation, but it is not the largest one."), (w[1], "one-only", "This gives another solution of the equation, but it is not the largest one."), (t, "stops-early", "That is $3\\alpha$.")],
             f"With $c = \\cos\\alpha$ the equation says $2\\cos 3\\alpha = 2 \\cdot \\left({r}\\right)$, so $\\cos 3\\alpha = {r}$. For $0 \\le 3\\alpha \\le 3\\pi$ there are three angles, and they give the three solutions $c$. Cosine decreases from $0$ to $\\pi$, so the largest solution has the smallest angle: $3\\alpha = {L(t)}$ and $\\alpha = {L(k)}$.",
             "Put $c = \\cos\\alpha$ into the equation and divide by $2$.", [f"Abs(N(({chk}).subs(c, cos({sp.sstr(v)})))) < 10**(-12)" for v in (k, *w)] + [f"N(cos({sp.sstr(k)}) - cos({sp.sstr(v)})) > 0" for v in w])


@X.kind("multi-step", 4, [9, 7, 12])
def _(n):
    k = Q(n, n + 2)
    return N(f"It is given that $\\arctan\\frac{{1}}{{n^2 + n + 1}} = \\arctan(n + 1) - \\arctan n$ for every positive integer $n$. Let $S = \\arctan\\frac{{1}}{{3}} + \\arctan\\frac{{1}}{{7}} + \\arctan\\frac{{1}}{{13}} + \\dots + \\arctan\\frac{{1}}{{{n*n+n+1}}}$. Find the exact value of $\\tan S$.", k,
             [(Q(n - 1, n + 1), "arith", f"The last term also contains $\\arctan {n+1}$. The sum does not stop at $\\arctan {n}$."), (n, "not-linear", f"The tangent of a difference is not the difference ${n+1} - 1$ of the tangents."), (Q(n + 2, n), "not-flipped"), (n + 1, "stops-early", "The first term $\\arctan 1$ is still to be subtracted.")],
             f"${n*n+n+1} = {n}^2 + {n} + 1$, so the last term has $n = {n}$. Most terms cancel, and $S = \\arctan {n+1} - \\arctan 1$. Then $\\tan S = \\frac{{{n+1} - 1}}{{1 + {n+1} \\cdot 1}} = {L(k)}$.",
             "Write the first three terms as differences. What cancels?", [f"Eq(({n}+1-1)/(1+Rational({n}+1,1)*1), {S(k)})", f"Abs(N(Sum(atan(1/(j**2+j+1)), (j,1,{n})).doit() - atan({S(k)}))) < 10**(-10)"])


@X.kind("multi-step", 5, [((3, 1, -2), (1, 2, -2), (-3, -6, -2)), ((0, 4, 1), (6, 2, -3), (-1, -2, -2)), ((2, -5, 3), (-2, 6, 3), (2, -1, 2))])
def _(a, u, w):
    lu, lw = int(ln(u)), int(ln(w))
    assert dot(u, w) < 0
    raw = add([lw * x for x in u], [lu * x for x in w], -1)
    s = prim(raw)
    s = s if s[0] > 0 else tuple(-x for x in s)
    f = lambda v: tuple(Q(s[0]) * x / v[0] for x in v) if v[0] else None
    bad = [(f(add([lw * x for x in u], [lu * x for x in w])), "sign", "This line bisects the obtuse angle. Look at the sign of the scalar product of the two directions."), (f(sub(u, w)), "one-length", "The two direction vectors have different lengths. Give them the same length before you combine them."),
           (f(add(u, w)), "one-length", "The two direction vectors have different lengths, and the sign of their scalar product was not used."), (tuple(-x for x in s), "sign")]
    return E(f"The lines ${line(a, u)}$ and ${line(a, w, MU)}$ meet at $A{T(a)}$. A third line through $A$ bisects the acute angle between them and has direction ${V((s[0], 'p', 'q'))}$. Find the pair $(p,\\ q)$.", tm(s[1], s[2]),
             [(tm(b[1], b[2]), *r) for b, *r in bad if b],
             f"The scalar product of the directions is ${L(dot(u, w))}$, a negative number, so they make an obtuse angle. Turn the second one round: ${V(neg(w))}$. The lengths are ${lu}$ and ${lw}$. Then ${lw}{V(u)}$ and ${lu}{V(neg(w))}$ have equal length, so their sum ${V(raw)}$ bisects the angle. It is parallel to ${V(s)}$, so $(p,\\ q) = {T(s[1:])}$.",
             "A diagonal of a rhombus bisects its angle. Which two vectors can be the sides of a rhombus?", [f"Eq(Abs({Mx(s)}.dot({Mx(u)}))/{lu}, Abs({Mx(s)}.dot({Mx(w)}))/{lw})", f"N(Abs({Mx(s)}.dot({Mx(u)}))/({lu}*{Mx(s)}.norm()) - sqrt(2)/2) > 0", f"Eq({Mx(cross(u, w))}.dot({Mx(s)}), 0)"])


PARTS = [A, B, C, D, EE, FF, G, H, I_, J, K, LL, X]
