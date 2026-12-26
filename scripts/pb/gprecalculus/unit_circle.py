# -*- coding: utf-8 -*-
"""Precalculus · The Unit Circle.

Skill: measure turning in radians as a real number, see cosine and sine as the
coordinates of a point of the unit circle for ANY angle, give exact values of
the special family, and reach every quadrant with a reference angle and a sign.
What goes wrong: a degree number put where a radian belongs, x and y swapped,
the square of a sum taken as a sum of squares, the reference angle measured
from the y-axis, half turns taken away as if they were whole turns, a value
outside [-1, 1] accepted, one of two angles lost.
Can do it: link the circle with lines, parabolas, logarithms, domains, graphs
of a turning angle and simple machines, and count angles from a picture.
No graphs of waves, no identities beyond cos^2 + sin^2 = 1 (they are the next
unit); equations only when the points can be read off the circle.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, ang, arc, circle, curve, dec, geo_fig, note, plane, polygon, rat, seg, table, W
from graph_kit import ellipse, two

UNIT, PREFIX = "the-unit-circle", "pcl-uc"
TITLE = ("Нэгж тойрог", "The Unit Circle")
BLURB = ("Радиан, координат болох синус ба косинус, онцгой өнцгүүд, бүх мөч дэх жишиг өнцөг.",
         "Radians, sine and cosine as coordinates, special angles, and reference angles in all quadrants.")
MASTERY = {
    "skill": ("Эргэлтийг радианаар хэмжинэ. Нэгж тойргийн цэгийн координатаар дурын өнцгийн косинус, синусыг ойлгож, онцгой өнцгийн яг утгыг бүх мөчид олно.",
              "Measure turning in radians, read cosine and sine of any angle as the coordinates of a point on the unit circle, and find exact values of special angles in every quadrant."),
    "mistakes": [
        ("Радиан шаардсан газарт градусын тоог орлуулах.", "Putting a number of degrees where radians are needed."),
        ("Косинус ба синусыг, өөрөөр хэлбэл $x$ ба $y$ координатыг солих.", "Swapping cosine and sine, that is, the $x$ and $y$ coordinates."),
        ("$(\\cos\\theta + \\sin\\theta)^2$ илэрхийллийг үргэлж $1$ гэж үзэх.", "Taking $(\\cos\\theta + \\sin\\theta)^2$ to be always $1$."),
        ("Жишиг өнцгийг $y$ тэнхлэгээс хэмжих.", "Measuring the reference angle from the $y$-axis."),
        ("Бүтэн эргэлтийн оронд хагас эргэлт хасаж, тэмдгийг алдах.", "Taking away half turns in place of whole turns and losing the sign."),
        ("$\\cos\\theta$ ба $\\sin\\theta$ нь $-1$-ээс $1$ хүртэлх утга авдгийг мартах.", "Forgetting that $\\cos\\theta$ and $\\sin\\theta$ only take values from $-1$ to $1$."),
    ],
    "canDo": ("Нэгж тойргийг шулуун, парабол, логарифм, тодорхойлогдох муж, эргэлтийн график, энгийн механизмтай холбосон олон алхамт бодлогыг бодно.",
              "Solve problems of several steps that link the unit circle with lines, parabolas, logarithms, domains, graphs of turning and simple machines."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "no-pi": ("$\\pi$-г орхижээ.", "The $\\pi$ was left out."),
    "swap-xy": ("Косинус нь $x$, синус нь $y$ координат. Байрыг нь сольжээ.", "Cosine is the $x$ coordinate and sine is the $y$ coordinate. They are swapped."),
    "sign": ("Тэмдэг буруу байна. Цэг аль мөчид байгааг хараарай.", "The sign is wrong. Look at the quadrant of the point."),
    "one-of-two": ("Ийм өнцөг хоёр бий. Нэгийг нь орхижээ.", "There are two such angles. One is missing."),
    "special-swap": ("Онцгой өнцгүүдийн утгыг сольжээ. Том хурц өнцгийн синус нь том.", "The special values are swapped. A larger acute angle has a larger sine."),
    "no-half": ("Гурвалжны талбайн $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ in the area of a triangle was left out."),
})
PI, r2, r3, HALF = sp.pi, sp.sqrt(2), sp.sqrt(3), sp.Rational(1, 2)


# --- helpers ----------------------------------------------------------------
def _l(v):
    t = sp.latex(v).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def L(v):
    """A sympy value in LaTeX, a positive term first: 2 + 4\\pi, 5 - 2\\pi."""
    if isinstance(v, str):
        return v
    v = sp.sympify(v)
    if not isinstance(v, sp.Add):
        return _l(v)
    ts = sorted(v.args, key=lambda t: (float(t) < 0, bool(t.has(r2) or t.has(r3)), t.has(PI)))
    out = _l(ts[0])
    for t in ts[1:]:
        out += f" - {_l(-t)}" if float(t) < 0 else f" + {_l(t)}"
    return out


def m(v):
    return f"${L(v)}$"


def pf(q):
    """q half-turns: pf(5/6) -> \\frac{5\\pi}{6}."""
    return L(Q(q) * PI)


def plain(q):
    q = Q(q)
    return ("" if q.p == 1 else str(q.p)) + "π" + ("" if q.q == 1 else f"/{q.q}")


def co(q):
    return sp.cos(Q(q) * PI)


def si(q):
    return sp.sin(Q(q) * PI)


def pr(a, b):
    return f"\\left({L(a)},\\ {L(b)}\\right)" if "frac" in L(a) + L(b) else f"({L(a)},\\ {L(b)})"


def pp(a, b):
    return f"${pr(a, b)}$"


def hp(qs):
    """Angles given in half-turns, as separate pieces of maths."""
    return ", ".join(m(Q(z) * PI) for z in qs)


def neg(v):
    t = L(v)
    return (f"\\left({t}\\right)" if "frac" in t else f"({t})") if t.startswith("-") else t


def B(v):
    return f"{{{v}}}"


QD = {k: "$\\text{%s}$" % t for k, t in zip((1, 2, 3, 4), ("I", "II", "III", "IV"))}


def ch(q):
    return "$" + " < ".join(q) + "$"


def dbl(a, v, b, s="\\le"):
    return f"${L(a)} {s} {v} {s} {L(b)}$"


def bi(t):
    """~ stands for the tangent: tg in Mongolian, tan in English; ~2 is its square."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\d}k])~", r"\1\\,~", t)
    return tuple(t.replace("~2", "\\text{%s}^2" % f).replace("~", "\\text{%s}\\," % f) for f in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text; answers may be bare sympy values."""
    g = lambda v: v if isinstance(v, (str, tuple)) else m(v)
    wrong = [(w[0], *w[1]) if isinstance(w[1], tuple) else w for w in wrong]
    w2 = [(bi(g(w[0])), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(g(ans)), w2, bi(why), bi(hint), check, fig=fig)


ar = lambda mn, en: ("arith", (mn, en))
na = lambda mn, en: ("not-asked", (mn, en))


def on(r, d, c=(0, 0)):
    return (c[0] + r * math.cos(math.radians(d)), c[1] + r * math.sin(math.radians(d)))


def deg(q):
    return float(q) * 180


def circ(pts=(), objs=(), show=(), extra=None, r=4, height=200, ext=0.7):
    """The unit circle (drawn with radius r) with its axes; pts = {"P": degrees}."""
    e = r + ext
    p = {"O": (0, 0), "l_": (-e, 0), "r_": (e, 0), "d_": (0, -e), "u_": (0, e), "nx": (e + .7, -.75), "ny": (.7, e + .7)}
    p.update({k: on(r, d) for k, d in dict(pts).items()})
    p.update(extra or {})
    return geo_fig(p, [{"kind": "ray", "from": "l_", "to": "r_"}, {"kind": "ray", "from": "d_", "to": "u_"}, note("nx", "x"), note("ny", "y"), circle("O", r), *objs], show=show, height=height)


def both(f):
    return f(0), f(1)


OFTEN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
OUT = [("ихэвчлэн", "usually"), "arith", ("Гурван үгийн нэгийг бичнэ.", "Write one of the three words.")]


def often(mn, en, k, fb, why, hint, check):
    w = [(x, "wrong-word", fb) for i, x in enumerate(OFTEN) if i != k] + [tuple(OUT)]
    return PT(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурвын нэгийг бичээрэй.",
              f"“{en}” How often is this true? Write one of the words always, sometimes, never.", OFTEN[k], w, why, hint, check)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өнцгийг тоогоор хэмжих нь: радиан", "An angle as a number: radians"),
         ("Өнцгийн радиан хэмжээ бол энгийн бодит тоо: нэгж тойргоор туулсан зам. $\\pi$-г хариунд үлдээгээрэй.", "The radian measure of an angle is an ordinary real number: the distance travelled along the unit circle. Leave $\\pi$ in your answers."),
         ("Радианыг нэгж тойрог дээрх урт гэж ойлгож, $\\pi$-гүй радианыг ч байрлуулах.", "Understand radians as length along the unit circle, and place angles written without $\\pi$ too."),
         ("Бүтэн эргэлт $2\\pi$ радиан, хагас эргэлт $\\pi$ радиан. $180^\\circ = \\pi$ радиан.", "A whole turn is $2\\pi$ radians and half a turn is $\\pi$ radians. $180^\\circ = \\pi$ radians."))


@A.kind("figure", 1, [(2, 4, 10, 16), (5, -2, -6, 0), (1, 3, 6, 12)])
def _(a, k, lo, hi):
    v = a + k * PI
    opp = k % 2
    for j in range(-9, 10):
        assert (j % 2 != opp) or (lo < a + j * math.pi < hi) == (j == k)
    fg = circ({str(i): math.degrees(i) for i in range(7)}, [], show=[str(i) for i in range(7)], height=210)
    where = (f"${a}$ тоонд харгалзах цэгийн эсрэг талын (диаметрийн нөгөө үзүүрийн) цэг", "at the end of the diameter opposite to") if opp else (f"${a}$ тоотой ижил цэг", "at the same point as")
    bad = {4: [(2 + 2 * PI, ar("Ганц эргэлт нэмжээ: $2 + 2\\pi \\approx 8.28$, энэ нь өгсөн завсарт ороогүй.", "Only one turn was added: $2 + 2\\pi \\approx 8.28$ is not between the given numbers.")),
               (2 + 3 * PI, ar("$3\\pi$ бол эргэлт хагас. Энэ тоонд эсрэг талын цэг харгалзана.", "$3\\pi$ is one and a half turns. This number lands at the opposite point.")), (12, ar("$10$ нэмжээ. Нэг бүтэн эргэлт $2\\pi$ тул бүхэл тоо нэмж яг тэр цэгт очихгүй.", "$10$ was added. A turn is $2\\pi$, so adding a whole number never gives exactly the same point."))],
           -2: [(5 - PI, ar("Хагас эргэлт хасжээ. Энэ тоонд эсрэг талын цэг харгалзана.", "Half a turn was taken away. This number lands at the opposite point.")), (5 + 2 * PI, ar("Нөгөө зүгт эргүүлжээ. Энэ тоо сөрөг биш.", "The turn went the other way. This number is not negative.")), (-5, ar("$-5$ ба $5$ тоонд харгалзах цэгүүд $x$ тэнхлэгийн хувьд тэгш хэмтэй.", "$-5$ lands at the mirror image of $5$ in the $x$-axis."))],
           3: [(1 + PI, ar("Энэ тоонд эсрэг талын цэг харгалзах боловч $6$-аас бага.", "This number does land at the opposite point, but it is less than $6$.")), (1 + 2 * PI, ar("Бүтэн эргэлт нэмжээ. Энэ тоонд $1$-тэй ижил цэг харгалзана.", "A whole turn was added. This number lands at the point of $1$ itself.")), (1 + 5 * PI, ar("Энэ тоо $12$-оос их.", "This number is greater than $12$."))]}[k]
    st = {4: "2 + 2 \\cdot 2\\pi = 2 + 4\\pi \\approx 14.6", -2: "5 - 2\\pi \\approx -1.3", 3: "1 + \\pi + 2\\pi = 1 + 3\\pi \\approx 10.4"}[k]
    return PT(f"Тоон шулууныг нэгж тойрогт ороов: $0$ тоонд $(1,\\ 0)$ цэг харгалзаж, эерэг тоонууд цагийн зүүний эсрэг зүгт байрлана. Зурагт $0$, $1$, $2$, $3$, $4$, $5$, $6$ тоонуудад харгалзах цэгийг үзүүлэв. ${lo}$ ба ${hi}$ хоёрын хооронд орших, {where[0]} харгалзах тоог олоорой. Яг утгыг бичээрэй.",
              f"The number line is wrapped round the unit circle: $0$ lands at $(1,\\ 0)$ and the positive numbers run anticlockwise. The figure shows where $0$, $1$, $2$, $3$, $4$, $5$, $6$ land. Find the number between ${lo}$ and ${hi}$ that lands {where[1]} ${a}$. Give the exact value.",
              v, bad, (f"Бүтэн эргэлт $2\\pi$, хагас эргэлт $\\pi$ урттай. ${st}$, энэ нь ${lo}$ ба ${hi}$ хоёрын хооронд байна.", f"A whole turn has length $2\\pi$ and half a turn $\\pi$. ${st}$, which is between ${lo}$ and ${hi}$."),
              ("Тойргийг нэг удаа бүтэн ороход тоон шулууны хэдэн нэгж урт орох вэ?", "How long a piece of the number line goes once round the circle?"), [f"{lo} < {a} + ({k})*pi", f"{a} + ({k})*pi < {hi}", f"Eq(cos({a} + ({k})*pi), {'-' if opp else ''}cos({a}))"], fg)


@A.kind("reverse", 1, [(4, 5, "5 - 3.14 = 1.86 > 1.57", [(6, ar("$6$ радиан ч энэ мөчид байгаа, гэхдээ хамгийн бага нь биш.", "$6$ radians is in this quadrant too, but it is not the least.")), (4, ar("$3.14 < 4 < 4.71$ тул $4$ радиан $\\text{III}$ мөчид байна.", "$3.14 < 4 < 4.71$, so $4$ radians is in quadrant $\\text{III}$.")), (271, ar("$n$-ийг градус гэж үзжээ.", "$n$ was taken as degrees."))]),
                       (1, 7, "7 - 6.28 = 0.72 < 1.57", [(2, ar("$2 > 1.57$ тул $2$ радиан $\\text{II}$ мөчид байна.", "$2 > 1.57$, so $2$ radians is in quadrant $\\text{II}$.")), (6, ar("$6 < 6.28$ тул эхний эргэлт дуусаагүй, цэг $\\text{IV}$ мөчид байна.", "$6 < 6.28$, so the first turn is not finished and the point is in quadrant $\\text{IV}$.")), (361, ar("$n$-ийг градус гэж үзжээ.", "$n$ was taken as degrees."))]),
                       (3, 4, "3.14 < 4 < 4.71", [(3, ar("$3 < 3.14$ тул $3$ радиан $\\text{II}$ мөчид байна.", "$3 < 3.14$, so $3$ radians is in quadrant $\\text{II}$.")), (5, ar("$5 > 4.71$ тул $5$ радиан $\\text{IV}$ мөчид байна.", "$5 > 4.71$, so $5$ radians is in quadrant $\\text{IV}$.")), (181, ar("$n$-ийг градус гэж үзжээ.", "$n$ was taken as degrees."))])])
def _(k, v, st, bad):
    qd = lambda n: int((n % (2 * math.pi)) / (math.pi / 2)) + 1
    assert next(n for n in range(2, 50) if qd(n) == k) == v
    border = {4: "4.71 < 5 < 6.28", 1: "6.28 < 7 < 7.85", 3: "3.14 < 4 < 4.71"}[k]
    return PT(f"$n$ нь $1$-ээс их натурал тоо. $n$ радиан өнцгийн цэг {QD[k]} мөчид байх хамгийн бага $n$-ийг олоорой. $\\pi \\approx 3.14$.", f"$n$ is a natural number greater than $1$. Find the least $n$ for which the point of the angle $n$ radians lies in quadrant {QD[k]}. $\\pi \\approx 3.14$.",
              v, bad, (f"Мөчүүдийн зааг $1.57$, $3.14$, $4.71$, $6.28$, $7.85$ радиан. $n$-ийн {W(v, 'abl')} бага утгууд бусад мөчид байна, харин ${border}$ тул $n = {v}$.", f"The quadrants meet at $1.57$, $3.14$, $4.71$, $6.28$, $7.85$ radians. The smaller values of $n$ lie in other quadrants, while ${border}$, so $n = {v}$."),
              ("$\\frac{\\pi}{2}$, $\\pi$, $\\frac{3\\pi}{2}$, $2\\pi$-ийг аравтын бутархайгаар бичээрэй.", "Write $\\frac{\\pi}{2}$, $\\pi$, $\\frac{3\\pi}{2}$, $2\\pi$ as decimals."),
              [f"{'cos' if k in (1, 4) else '-cos'}({v}) > 0", f"{'sin' if k in (1, 2) else '-sin'}({v}) > 0"])


@A.kind("recall", 1, [("Гурвалжны хоёр өнцөг тус бүр $1$ радиан. Гурав дахь өнцөг", "Two angles of a triangle are $1$ radian each. How many radians is the third angle?", PI - 2, "Гурвалжны өнцгүүдийн нийлбэр $\\pi$ радиан: $\\pi - 1 - 1 = \\pi - 2$.", "The angles of a triangle add up to $\\pi$ radians: $\\pi - 1 - 1 = \\pi - 2$.",
                       [(178, ar("$180$ нь градус, $1$ нь радиан. Хоёр өөр нэгжийг хасаж болохгүй.", "$180$ is in degrees and $1$ is in radians. They may not be subtracted.")), (1, ar("Өнцгүүд бүгд тэнцүү биш: $1$ радиан $60^\\circ$-аас арай бага.", "The angles are not all equal: $1$ radian is a little less than $60^\\circ$.")), (2 * PI - 2, ar("$2\\pi$ бол дөрвөн өнцөгтийн өнцгүүдийн нийлбэр.", "$2\\pi$ is the sum for a quadrilateral."))], "(pi - 2) + 1 + 1", "pi"),
                      ("Адил хажуут гурвалжны оройн өнцөг $1$ радиан. Суурийн нэг өнцөг", "The angle between the equal sides of an isosceles triangle is $1$ radian. How many radians is one base angle?", (PI - 1) / 2, "Суурийн хоёр өнцөг нийлээд $\\pi - 1$ радиан, тэнцүү тул нэг нь $\\frac{\\pi - 1}{2}$.", "The two base angles make $\\pi - 1$ radians together and are equal, so one of them is $\\frac{\\pi - 1}{2}$.",
                       [("$\\pi - 1$", na("Энэ нь суурийн хоёр өнцгийн нийлбэр.", "That is both base angles together.")), ("$\\frac{179}{2}$", ar("$180$ нь градус, $1$ нь радиан. Хоёр өөр нэгжийг хасаж болохгүй.", "$180$ is in degrees and $1$ is in radians. They may not be subtracted.")), ("$\\pi - 2$", ar("$1$ радианыг хоёр удаа хасжээ. Энэ өнцөг ганц.", "$1$ radian was taken away twice. There is only one such angle."))], "2*((pi - 1)/2) + 1", "pi"),
                      ("Дөрвөн өнцөгтийн гурван өнцөг $1$, $2$, $2$ радиан. Дөрөв дэх өнцөг", "Three angles of a quadrilateral are $1$, $2$ and $2$ radians. How many radians is the fourth angle?", 2 * PI - 5, "Дөрвөн өнцөгтийн өнцгүүдийн нийлбэр $2\\pi$ радиан: $2\\pi - 1 - 2 - 2 = 2\\pi - 5$.", "The angles of a quadrilateral add up to $2\\pi$ radians: $2\\pi - 1 - 2 - 2 = 2\\pi - 5$.",
                       [(355, ar("$360$ нь градус, өгсөн өнцгүүд радиан. Өөр нэгжүүдийг хасаж болохгүй.", "$360$ is in degrees, the given angles are in radians. They may not be subtracted.")), (2 * PI - 3, ar("$2$ радиан өнцөг хоёр бий. Нэгийг нь л хасжээ.", "There are two angles of $2$ radians. Only one was taken away.")), (5, na("Энэ нь өгсөн гурван өнцгийн нийлбэр.", "That is the sum of the three given angles."))], "(2*pi - 5) + 1 + 2 + 2", "2*pi")])
def _(mn, en, v, wm, we, bad, c, tot):
    a = "$\\frac{\\pi - 1}{2}$" if tot == "pi" and "/2" in c else v
    return PT(f"{mn} хэдэн радиан вэ? Яг утгыг бичээрэй.", f"{en} Give the exact value.", a, bad, (wm, we),
              ("Өнцгүүдийн нийлбэрийг радианаар бичээрэй.", "Write the sum of the angles in radians."), [f"Eq({c}, {tot})", f"{sp.sstr(v)} > 0"])


@A.kind("figure", 2, [(6, 1, 4), (12, 2, 3), (8, 1, 3)])
def _(d, a, b):
    ks = [k for k in range(1, 40) if a < k * math.pi / d < b]
    v, x, y = len(ks), ks[0], ks[-1]
    assert ks == [k for k in range(1, 40) if a < k * 3.14 / d < b]
    u = (10 / 4)
    p = {"L": (-.6, 0), "R": (10.9, 0)}
    o = [{"kind": "ray", "from": "L", "to": "R"}]
    for i in range(5):
        p[f"a{i}"], p[f"b{i}"], p[f"n{i}"] = (i * u, -.2), (i * u, .2), (i * u, -.75)
        o += [seg(f"a{i}", f"b{i}"), note(f"n{i}", str(i))]
    p["s"], p["e"], p["up"], p["pi1"], p["pi2"], p["pin"] = (a * u, 0), (b * u, 0), (5, 1.4), (math.pi * u, -.2), (math.pi * u, .2), (math.pi * u, .8)
    o += [seg("s", "e", color="accent"), seg("pi1", "pi2", color="blue"), note("pin", "π", color="blue")]
    fg = geo_fig(p, o, height=90)
    ap = lambda k: f"{k * math.pi / d:.2f}"
    return PT(f"$\\frac{{\\pi}}{{{d}}}$, $\\frac{{2\\pi}}{{{d}}}$, $\\frac{{3\\pi}}{{{d}}}$ гэх мэт $\\frac{{\\pi}}{{{d}}}$-ийн бүхэл үржвэрүүдийг тоон шулуун дээр тэмдэглэнэ гэж бодъё. Тэдгээрийн хэд нь зурагт өнгөөр ялгасан ${a}$ ба ${b}$ хоёрын хооронд орох вэ? $\\pi \\approx 3.14$.",
              f"Imagine that the whole multiples of $\\frac{{\\pi}}{{{d}}}$, that is $\\frac{{\\pi}}{{{d}}}$, $\\frac{{2\\pi}}{{{d}}}$, $\\frac{{3\\pi}}{{{d}}}$ and so on, are marked on the number line. How many of them lie between ${a}$ and ${b}$, on the coloured part of the figure? $\\pi \\approx 3.14$.",
              v, [(v - 1, ar("Хамгийн том үржигчээс хамгийн багыг нь хасжээ. Хоёр захыг оруулж тоолоход нэгийг нэмнэ.", "The least multiplier was subtracted from the greatest. To count both ends, add one.")), (y, ar(f"{W(a, 'abl')} бага үржвэрүүдийг ч тоолжээ.", f"The multiples below ${a}$ were counted too.")), (v + 1, ar("Нэг илүү тоолжээ. Завсраас гадуур гарсан үржвэр байна.", "One too many was counted. One of the multiples is outside.")), (b - a, na("Энэ нь өнгөөр ялгасан хэсгийн урт.", "That is the length of the coloured part."))],
              (f"Үржвэрийг $k \\cdot \\frac{{\\pi}}{{{d}}}$ гэе. $k = {x}$ үед ойролцоогоор ${ap(x)}$, $k = {y}$ үед ${ap(y)}$. $k = {x-1}$ үед ${ap(x-1)} < {a}$, $k = {y+1}$ үед ${ap(y+1)} > {b}$. Иймд ${x} \\le k \\le {y}$ байх ${v}$ тоо бий.",
               f"Write a multiple as $k \\cdot \\frac{{\\pi}}{{{d}}}$. For $k = {x}$ it is about ${ap(x)}$ and for $k = {y}$ it is ${ap(y)}$. For $k = {x-1}$ it is ${ap(x-1)} < {a}$, for $k = {y+1}$ it is ${ap(y+1)} > {b}$. With ${x} \\le k \\le {y}$ there are ${v}$ numbers."),
              (f"$k \\cdot \\frac{{\\pi}}{{{d}}} > {a}$ байх хамгийн бага $k$-г олоорой.", f"Find the least $k$ for which $k \\cdot \\frac{{\\pi}}{{{d}}}$ is greater than ${a}$."),
              [f"{x}*pi/{d} > {a}", f"{x-1}*pi/{d} < {a}", f"{y}*pi/{d} < {b}", f"{y+1}*pi/{d} > {b}", f"Eq({y}-{x}+1, {v})"], fg)


@A.kind("find-the-mistake", 2, [(240,), (900,), (450,)])
def _(s):
    v = Q(s, 180)
    return PT(f"Дулмаа $s = r\\theta$ томьёонд төв өнцгийг градусаар орлуулж, нумын уртыг ${s}$ см гэж гаргажээ. Радиус, өнцгийг нь бид мэдэхгүй. Нумын зөв урт хэдэн см вэ?",
              f"Dulmaa put the central angle in degrees into $s = r\\theta$ and got an arc length of ${s}$ cm. We do not know her radius or her angle. How many centimetres long is the arc really?",
              v * PI, [(v, "no-pi"), (v / 2 * PI, ar("$180$-д биш, $360$-д хуваажээ. $360^\\circ$ нь $\\pi$ биш, $2\\pi$ радиан.", "It was divided by $360$, not $180$. $360^\\circ$ is $2\\pi$ radians, not $\\pi$.")), (f"$\\frac{{{s*180}}}{{\\pi}}$", ar("Хөрвүүлэх үржигдэхүүн урвуу байна. Градусыг радиан болгоход тоо багасна.", "The conversion factor is upside down. Going from degrees to radians makes the number smaller."))],
              (f"Градусын тоо нь радианы тооноос $\\frac{{180}}{{\\pi}}$ дахин их, тиймээс урт ч мөн төдий дахин их гарчээ. ${s} \\cdot \\frac{{\\pi}}{{180}} = {L(v*PI)}$ см.", f"The number of degrees is $\\frac{{180}}{{\\pi}}$ times the number of radians, so the length came out too large by the same factor. ${s} \\cdot \\frac{{\\pi}}{{180}} = {L(v*PI)}$ cm."),
              ("Градусын тоо радианы тооноос хэд дахин их вэ? $r$ нь өөрчлөгдөхгүй.", "How many times as large is the number of degrees as the number of radians? $r$ does not change."), [f"Eq({s}*pi/180, {S(v)}*pi)"])


@A.kind("multi-step", 2, [("D\\left(x + \\frac{\\pi}{12}\\right) - D(x)", "x + \\frac{\\pi}{12} - x = \\frac{\\pi}{12}", 15, "D(x+pi/12)-D(x)", PI / 12, []),
                          ("D\\left(2x + \\frac{\\pi}{4}\\right) - 2D(x)", "2x + \\frac{\\pi}{4} - 2x = \\frac{\\pi}{4}", 45, "D(2*x+pi/4)-2*D(x)", PI / 4, []),
                          ("D(x) + D\\left(\\frac{2\\pi}{3} - x\\right)", "x + \\frac{2\\pi}{3} - x = \\frac{2\\pi}{3}", 120, "D(x)+D(2*pi/3-x)", 2 * PI / 3, [])])
def _(e, st, v, c, rad, _x):
    return PT(f"$D(x)$ функц радианаар өгсөн $x$ өнцгийг градус болгоно, жишээ нь $D(\\pi) = 180$. ${e}$ илэрхийлэл бүх $x$-д ижил утгатай. Тэр утгыг олоорой.", f"The function $D(x)$ turns an angle of $x$ radians into degrees, for example $D(\\pi) = 180$. The expression ${e}$ has the same value for every $x$. Find that value.",
              v, [(rad, ar("Хариу радианаар гарчээ. $D$ функцийн утга градусаар илэрхийлэгдэнэ.", "This is still in radians. The values of $D$ are in degrees.")), (2 * v, ar("$\\pi$ радианыг $360^\\circ$ гэж авчээ.", "$\\pi$ radians was taken as $360^\\circ$.")), (Q(v, 2), ar("$\\pi$ радианыг $90^\\circ$ гэж авчээ.", "$\\pi$ radians was taken as $90^\\circ$."))],
              (f"$D(x) = \\frac{{180x}}{{\\pi}}$. Ерөнхий үржигдэхүүн $\\frac{{180}}{{\\pi}}$-г хаалтын гадна гаргавал дотор нь ${st}$ үлдэнэ. $\\frac{{180}}{{\\pi}} \\cdot {L(rad)} = {v}$.", f"$D(x) = \\frac{{180x}}{{\\pi}}$. Take $\\frac{{180}}{{\\pi}}$ out as a common factor and ${st}$ is left. $\\frac{{180}}{{\\pi}} \\cdot {L(rad)} = {v}$."),
              ("$D(x)$-ийн томьёог бичээрэй.", "Write a formula for $D(x)$."), [f"Eq(simplify({re.sub(r'D[(]([^()]*)[)]', r'(180*(\1)/pi)', c)}), {v})"])


# ---------------------------------------------------------------- B
B_ = Part("B", 1, ("Нум ба эргэлт", "Arcs and turning"),
          ("Өнцөг радианаар байвал нумын урт $s = r\\theta$. $\\pi$ гарвал хариунд үлдээгээрэй.", "With the angle in radians, the arc length is $s = r\\theta$. If $\\pi$ appears, leave it in the answer."),
          ("$s = r\\theta$ хамаарлыг график, геометр, замын бодлоготой холбох.", "Link $s = r\\theta$ with graphs, geometry and distances travelled."),
          ("$s$ нь нумын урт, $r$ нь радиус, $\\theta$ нь радианаар хэмжсэн төв өнцөг. Радиус тогтмол бол $s$ нь $\\theta$-тай шууд пропорциональ.", "$s$ is the arc length, $r$ the radius and $\\theta$ the central angle in radians. For a fixed radius $s$ is directly proportional to $\\theta$."))


@B_.kind("figure", 1, [(10, Q(1, 5)), (12, Q(1, 8)), (9, Q(5, 18))])
def _(r, b):
    v = 2 * b * r
    a1, a2 = -90 - deg(b), -90 + deg(b)
    fg = circ_plain(r, b)
    return PT(f"$A$, $B$, $C$ цэгүүд ${r}$ см радиустай тойрог дээр оршино. $\\angle ABC = {pf(b)}$ радиан. $B$ цэгийг агуулаагүй $AC$ нумын уртыг сантиметрээр олоорой.", f"The points $A$, $B$, $C$ are on a circle of radius ${r}$ cm, and $\\angle ABC = {pf(b)}$ radians. Find, in centimetres, the length of the arc $AC$ that does not contain $B$.",
              v * PI, [(v / 2 * PI, ar("Багтсан өнцгийг төв өнцөг гэж авчээ.", "The inscribed angle was used as if it were the central angle.")), (v, "no-pi"), ((2 * r - v) * PI, ar("Энэ нь $B$ цэгийг агуулсан нум.", "That is the arc that contains $B$."))],
              (f"Төв өнцөг багтсан өнцгөөс хоёр дахин их: $2 \\cdot {pf(b)} = {pf(2*b)}$. Нумын урт ${r} \\cdot {pf(2*b)} = {L(v*PI)}$ см.", f"The central angle is twice the inscribed angle: $2 \\cdot {pf(b)} = {pf(2*b)}$. The arc is ${r} \\cdot {pf(2*b)} = {L(v*PI)}$ cm long."),
              ("Нэг нумд тулсан төв ба багтсан өнцөг ямар хамааралтай вэ?", "How are the central and the inscribed angle on the same arc related?"), [f"Eq({r}*2*{S(b)}*pi, {S(v)}*pi)"], fg)


def circ_plain(r, b):
    p = {"O": (0, 0), "A": on(4, -90 - deg(b)), "C": on(4, -90 + deg(b)), "B": on(4, 130 if b == Q(1, 8) else 110)}
    u, w = [math.degrees(math.atan2(p[k][1] - p["B"][1], p[k][0] - p["B"][0])) for k in "AC"]
    assert abs(((w - u) % 360) - deg(b)) < 1e-6
    return geo_fig(p, [circle("O", 4), arc("O", 4, -90 - deg(b), -90 + deg(b), color="accent"), seg("B", "A"), seg("B", "C"), ang("B", "A", "C", plain(b), radius=1.4)], show="ABCO", height=190)


@B_.kind("figure", 1, [(2, (3, 6), Q(1, 2), (6, 3), 12), (3, (2, 6), Q(3, 2), (4, 6), 15), (Q(3, 2), (4, 6), 1, (5, 5), 9)])
def _(k, pk, l, pl, s):
    t = Q(s) / k
    v = t * l
    assert t < 2 * math.pi and Q(pk[1], pk[0]) == k and Q(pl[1], pl[0]) == l
    X, Y = (0, 8), (0, 8)
    fg = both(lambda i: plane(x=X, y=Y, **two([[(0, 0), (min(2 * math.pi, 8 / float(k)), min(8, 2 * math.pi * float(k)))]], [[(0, 0), (min(2 * math.pi, 8 / float(l)), min(8, 2 * math.pi * float(l)))]]), points=[(*pk, "K"), (*pl, "L")], xLabel="θ", yLabel=("s, см", "s, cm")[i]))
    dv = s - (k - l)
    return PT(f"Зурагт $K$ ба $L$ гэсэн хоёр тойргийн нумын урт $s$ (см) төв өнцөг $\\theta$-аас (радианаар) хэрхэн хамаарахыг үзүүлэв. Нэг төв өнцөг $K$ тойрог дээр ${s}$ см нум таслана. Тэр өнцөг $L$ тойрог дээр хэдэн см нум таслах вэ?",
              f"The figure shows, for two circles $K$ and $L$, how the arc length $s$ (cm) depends on the central angle $\\theta$ (in radians). A central angle cuts off an arc of ${s}$ cm on circle $K$. How many centimetres is the arc that the same angle cuts off on circle $L$?",
              v, [(t, na("Энэ нь төв өнцөг радианаар.", "That is the central angle in radians.")), (Q(s) * k / l, ar("Радиусуудын харьцааг урвуу авчээ. $L$ тойргийн радиус бага.", "The ratio of the radii is upside down. Circle $L$ has the smaller radius.")), (dv, ar("Радиусын зөрүүг нумаас хасжээ. Нум радиустай пропорциональ, зөрүүгээр нь өөрчлөгдөхгүй.", "The difference of the radii was subtracted. Arcs are proportional to the radius.")), (s, ar("Өнцөг ижил ч радиус өөр тул нумууд тэнцүү биш.", "The angle is the same but the radii differ, so the arcs are not equal."))],
              (f"$s = r\\theta$ тул шулууны налалт нь радиус: $K$-д $\\frac{{{pk[1]}}}{{{pk[0]}}} = {rat(k)}$ см, $L$-д $\\frac{{{pl[1]}}}{{{pl[0]}}} = {rat(l)}$ см. $\\theta = {s} \\div {rat(k)} = {rat(t)}$. $L$ дээрх нум ${rat(l)} \\cdot {rat(t)} = {rat(v)}$ см.", f"Since $s = r\\theta$, the slope of a line is the radius: $\\frac{{{pk[1]}}}{{{pk[0]}}} = {rat(k)}$ cm for $K$ and $\\frac{{{pl[1]}}}{{{pl[0]}}} = {rat(l)}$ cm for $L$. $\\theta = {s} \\div {rat(k)} = {rat(t)}$. The arc on $L$ is ${rat(l)} \\cdot {rat(t)} = {rat(v)}$ cm."),
              ("$s = r\\theta$ шулууны налалт юуг илэрхийлэх вэ?", "What does the slope of the line $s = r\\theta$ stand for?"), [f"Eq({S(k)}*{S(t)}, {s})", f"Eq({S(l)}*{S(t)}, {S(v)})"], fg)


@B_.kind("figure", 2, [(Q(1, 4), [(0, 0), (2, 4), (3, 4), (7, -2)]), (Q(1, 6), [(0, 0), (3, 5), (5, 1), (8, 4)]), (Q(1, 3), [(0, 2), (2, 5), (6, -1), (8, 1)])])
def _(u, p):
    d = [b[1] - a[1] for a, b in zip(p, p[1:])]
    tot, net = sum(map(abs, d)), p[-1][1] - p[0][1]
    top = max(y for _, y in p)
    fg = both(lambda i: plane(x=(0, 8), y=(-2, 6), paths=[p], points=p, xLabel="t", yLabel="θ"))
    parts = " + ".join(str(abs(x)) for x in d if x)
    last = p[-1][1] * u
    return PT(f"Театрын эргэдэг тайз хоёр зүгт эргэнэ. Зурагт $t$ секунд дэх эргэлтийн өнцөг $\\theta$-г үзүүлэв. Босоо тэнхлэгийн $1$ нэгж нь ${pf(u)}$ радиан. Тайз ${p[-1][0]}$ секундийн дотор хоёр зүгт нийлээд хэдэн радиан эргэсэн бэ?",
              f"The revolving stage of a theatre turns both ways. The figure shows its angle $\\theta$ after $t$ seconds. One unit ($1$) on the vertical axis is ${pf(u)}$ radians. How many radians does the stage turn in ${p[-1][0]}$ seconds, both directions together?",
              tot * u * PI, [(net * u * PI, ar("Эхний ба эцсийн байрлалын зөрүүг олжээ. Буцаж эргэсэн нь ч нийт эргэлтэд нэмэгдэнэ.", "That is the difference between the last and the first position. Turning back adds to the total too.")), (tot, ar(f"Графикаас уншсан нэгжээ радиан болгоогүй байна: $1$ нэгж нь ${pf(u)}$.", f"The units read from the graph were not turned into radians: $1$ unit is ${pf(u)}$.")), ((top - p[0][1]) * u * PI, ar("Зөвхөн эхний эргэлтийг тооцжээ.", "Only the first turn was counted.")), (0, ar("Нэг ба нөгөө зүгийн эргэлтийг хассан байна.", "The turns in the two directions were subtracted."))],
              (f"Нэг зүгт эргэх хэсэг бүрийн өөрчлөлтийн хэмжээг нэмнэ: ${parts} = {tot}$ нэгж. ${tot} \\cdot {pf(u)} = {L(tot*u*PI)}$ радиан.", f"Add the size of each change: ${parts} = {tot}$ units. ${tot} \\cdot {pf(u)} = {L(tot*u*PI)}$ radians."),
              ("График доошлох үед тайз яаж хөдөлж байна вэ?", "What is the stage doing while the graph goes down?"), [f"Eq(({parts})*{S(u)}, {S(tot*u)})"], fg)


@B_.kind("modelling", 2, [(30, 33, 200), (32, 28, 240), (30, 27, 150)])
def _(a, b, d):
    v = Q(d * b, a)
    T = [table(h, [[n1, f"${a}$"], [n2, f"${b}$"]]) for h, n1, n2 in ((["Дугуй", "Радиус (см)"], "хуучин", "шинэ"), (["Wheel", "Radius (cm)"], "old", "new"))]
    return PT(f"Машин туулсан замаа дугуйн эргэсэн өнцгөөс тооцно. Тооцоолуур нь хуучин дугуйн радиуст тохируулагдсан хэвээр, харин дугуйг сольжээ.{T[0]}Дэлгэц ${d}$ км гэж заасан бол машин үнэндээ хэдэн км явсан бэ?", f"A car works out the distance from the angle its wheels have turned through. Its computer is still set to the radius of the old wheels, but the wheels have been changed.{T[1]}The display shows ${d}$ km. How many kilometres did the car really travel?",
              v, [(Q(d * a, b), ar("Харьцааг урвуу авчээ. Радиус ихсэхэд ижил эргэлтээр туулах зам ихэснэ.", "The ratio is upside down. With a larger radius the same turning gives a longer distance.")), (d + b - a, ar("Радиусын зөрүүг км дээр нэмж болохгүй. Зам радиустай пропорциональ.", "The difference of the radii cannot be added to kilometres. Distance is proportional to the radius.")), (d, ar("Өнцөг ижил ч радиус өөр тул зам өөр.", "The angle is the same, but the radius is different, so the distance is different."))],
              (f"Эргэсэн өнцөг $\\theta$ нь ижил, $s = r\\theta$ тул зам радиустай пропорциональ: ${d} \\cdot \\frac{{{b}}}{{{a}}} = {rat(v)}$ км.", f"The angle $\\theta$ is the same and $s = r\\theta$, so the distance is proportional to the radius: ${d} \\cdot \\frac{{{b}}}{{{a}}} = {rat(v)}$ km."),
              ("Дэлгэцийн тооцоо ба бодит зам хоёрт ямар хэмжигдэхүүн ижил байна вэ?", "What quantity is the same in the computer's working and in the real trip?"), [f"Eq(Rational({d},{a})*{b}, {S(v)})"])


@B_.kind("modelling", 2, [("Гэрийн өндөр $2.5$ м.", "A ger is $2.5$ m high.", "2.5", 5, "гэр", "ger"), ("Модны өндөр $12$ м.", "A tree is $12$ m high.", "12", 8, "мод", "tree"), ("Цахилгааны шонгийн өндөр $10$ м.", "A power pole is $10$ m high.", "10", 4, "шон", "pole")])
def _(mn, en, h, t, nm, ne):
    v = Q(h) * 1000 / t
    return PT(f"{mn} Дурангаар харахад түүний орой ба ёроолыг харсан чиглэлийн хоорондох өнцөг ${t}$ миллирадиан. $1$ миллирадиан нь $0.001$ радиан. Ийм бага өнцөгт өндрийг нумын урттай тэнцүү гэж үзэж болно. {nm.capitalize()} хүртэл хэдэн метр вэ?",
              f"{en} Seen through binoculars, the directions to its top and its foot make an angle of ${t}$ milliradians. $1$ milliradian is $0.001$ radian. For such a small angle the height may be taken as the length of an arc. How many metres away is the {ne}?",
              v, [(v / 1000, ar("Миллирадианыг радиан болгоогүй байна.", "The milliradians were not changed into radians.")), (Q(h) * t, ar("Үржүүлжээ. $s = r\\theta$ томьёонд үл мэдэгдэгч нь $r$.", "It was multiplied. In $s = r\\theta$ the unknown is $r$.")), (v / 10, ar("$1$ миллирадианыг $0.01$ радиан гэж авчээ.", "$1$ milliradian was taken as $0.01$ radian."))],
              (f"$s = r\\theta$: ${h} = r \\cdot {dec(Q(t, 1000))}$. $r = {h} \\div {dec(Q(t, 1000))} = {rat(v)}$ м.", f"$s = r\\theta$: ${h} = r \\cdot {dec(Q(t, 1000))}$. $r = {h} \\div {dec(Q(t, 1000))} = {rat(v)}$ m."),
              ("Зай нь радиус, өндөр нь нум гэж төсөөлөөд өнцгийг радианаар бичээрэй.", "Think of the distance as the radius and the height as the arc, and write the angle in radians."), [f"Eq({S(v)}*Rational({t},1000), {S(Q(h))})"])


@B_.kind("figure", 2, [(100, Q(1, 6)), (60, Q(2, 5)), (200, Q(1, 4))])
def _(s, q):
    v = Q(s) / q
    d = deg(q)
    R = 9.0
    c = (0, R)
    S0, E = (0, 0), on(R, -90 + d, c)
    tl = R * math.tan(math.radians(d / 2))
    T = (tl, 0)
    u = (math.cos(math.radians(d)), math.sin(math.radians(d)))
    assert abs(E[0] - T[0] - tl * u[0]) < 1e-9 and abs(E[1] - tl * u[1]) < 1e-9
    fg = geo_fig({"C0": c, "w": (-3, 0), "S": S0, "T": T, "x": (tl + 3.6, 0), "E": E, "y": (E[0] + 3 * u[0], E[1] + 3 * u[1])},
                 [seg("w", "S", color="accent"), arc("C0", R, -90, -90 + d, color="accent"), {"kind": "ray", "from": "E", "to": "y", "color": "accent"}, seg("S", "x", dashed=True), seg("T", "E", dashed=True), ang("T", "x", "E", plain(q), radius=1.5)], show=(), height=150)
    return PT(f"Зам дээр ${s}\\pi$ м урттай эргэлт бий. Тэр нь тойргийн нум. Эргэлтийг өнгөрөхөд машины явах чиглэл зурагт үзүүлснээр ${pf(q)}$ радианаар өөрчлөгдөнө. Нумын радиус хэдэн метр вэ?", f"A road has a bend ${s}\\pi$ m long in the shape of an arc of a circle. After the bend the direction of a car has changed by ${pf(q)}$ radians, as in the figure. How many metres is the radius of the arc?",
              v, [(f"${big_(v)}\\pi$", ar("$\\pi$ нь нумын урт ба өнцөг хоёуланд байгаа тул хураагдана.", "$\\pi$ is in both the arc length and the angle, so it cancels.")), (2 * v, na("Энэ нь диаметр.", "That is the diameter.")), (v / 2, ar("Чиглэлийн өөрчлөлтийг төв өнцгийн хагас гэж үзжээ. Энэ хоёр тэнцүү.", "The change of direction was taken as half the central angle. The two are equal."))],
              (f"Шүргэгч радиустай перпендикуляр тул чиглэл төв өнцөгтэй тэнцүү өнцгөөр эргэнэ. $r = {s}\\pi \\div {pf(q)} = {rat(v)}$ м.", f"The tangent is perpendicular to the radius, so the direction turns by exactly the central angle. $r = {s}\\pi \\div {pf(q)} = {rat(v)}$ m."),
              ("Нумын хоёр захад очсон радиусуудын хоорондох өнцөг чиглэлийн өөрчлөлттэй ямар холбоотой вэ?", "How is the angle between the radii to the two ends of the arc connected with the change of direction?"), [f"Eq({S(v)}*{S(q)}*pi, {s}*pi)"], fg)


def big_(v):
    return rat(v)


@B_.kind("figure", 3, [(4, 2, "квадрат", "square"), (3, 3, "адил талт гурвалжин", "equilateral triangle"), (6, 1, "зөв зургаан өнцөгт", "regular hexagon")])
def _(n, a, mn, en):
    v = a * (n + 1)
    R = 1 / (2 * math.sin(math.pi / n))
    C = [on(R, 360 * i / n - 90 - 180 / n) for i in range(n)]
    p = {f"V{i}": C[i] for i in range(n)}
    o = [polygon(*[f"V{i}" for i in range(n)], fill=True)]
    e = lambda i, j: math.degrees(math.atan2(C[i][1] - C[j][1], C[i][0] - C[j][0]))
    end = C[0]
    for k in range(1, n + 1):
        i, j, h = k % n, (k + 1) % n, (k - 1) % n
        st = e(h, i)
        assert math.dist(on(k, st, C[i]), end) < 1e-9
        o.append(arc(f"V{i}", k, st, st + 360 / n, color="accent"))
        end = on(k, st + 360 / n, C[i])
        p[f"E{k}"] = end
        o.append(seg(f"V{i}", f"E{k}", dashed=True))
    fg = geo_fig(p, o, show=(), height=210)
    rs = ", ".join(f"${a*k}$" for k in range(1, n + 1))
    tot = a * n * (n + 1) // 2
    sm = " + ".join(str(a * k) for k in range(1, n + 1))
    A2 = {"квадрат": "квадратыг", "адил талт гурвалжин": "адил талт гурвалжныг", "зөв зургаан өнцөгт": "зөв зургаан өнцөгтийг"}[mn]
    q = Q(2, n)
    return PT(f"${a}$ см талтай {A2} утсаар яг нэг тойруулан ороов. Утсыг сунгасан хэвээр тайлахад үзүүр нь зурагт өнгөөр ялгасан муруйг зурна. Муруй ${n}$ нумаас тогтоно, радиус нь дарааллаар {rs} см, төв өнцгүүд нь тэнцүү бөгөөд нийлээд $2\\pi$ радиан. Муруйн урт хэдэн см вэ?",
              f"A thread is wound exactly once round {'an' if en[0] in 'e' else 'a'} {en} with side ${a}$ cm. When it is unwound and kept tight, its end draws the coloured curve in the figure. The curve is made of ${n}$ arcs with radii {rs} cm in turn. Their central angles are equal and add up to $2\\pi$ radians. How many centimetres long is the curve?",
              v * PI, [(v, "no-pi"), (a * (n - 1) * PI, ar(f"Хамгийн том, ${a*n}$ см радиустай нумыг орхижээ.", f"The largest arc, with radius ${a*n}$ cm, was left out.")), (2 * a * n * PI, ar("Бүх нумыг хамгийн том радиустай гэж үзжээ.", "All the arcs were taken with the largest radius.")), (2 * tot * PI, ar("Нум бүрийг бүтэн тойрог гэж авчээ.", "Every arc was taken as a whole circle."))],
              (f"Нэг нумын төв өнцөг $2\\pi \\div {n} = {pf(q)}$. Нийт урт ${pf(q)} \\cdot ({sm}) = {pf(q)} \\cdot {tot} = {L(v*PI)}$ см.", f"The central angle of one arc is $2\\pi \\div {n} = {pf(q)}$. The total length is ${pf(q)} \\cdot ({sm}) = {pf(q)} \\cdot {tot} = {L(v*PI)}$ cm."),
              ("Нумуудын урт бүрийг бичээд ерөнхий үржигдэхүүнийг гаргаарай.", "Write the length of each arc and take out the common factor."), [f"Eq(2*pi/{n}*({sm}), {v}*pi)"], fg)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Косинус ба синус бол координат", "Cosine and sine are coordinates"),
         ("Нэгж тойрог дээрх $\\theta$ өнцгийн цэг $(\\cos\\theta,\\ \\sin\\theta)$. Өнцгийг $(1,\\ 0)$ цэгээс цагийн зүүний эсрэг хэмжинэ.", "The point of the angle $\\theta$ on the unit circle is $(\\cos\\theta,\\ \\sin\\theta)$. Angles are measured anticlockwise from $(1,\\ 0)$."),
         ("Цэгийн координат, урт, талбай, хөдөлгөөнийг косинус ба синусаар унших.", "Read coordinates, lengths, areas and motion as cosine and sine."),
         ("$x = \\cos\\theta$, $y = \\sin\\theta$, $x^2 + y^2 = 1$. Цэг тойргоос гарахгүй тул хоёулаа $-1$-ээс $1$ хүртэл.", "$x = \\cos\\theta$, $y = \\sin\\theta$, $x^2 + y^2 = 1$. The point never leaves the circle, so both lie from $-1$ to $1$."))


@C.kind("explain", 1, [(4, "cos", "sin"), (3, "cos", "sin"), (2, "cos", "sin")])
def _(q, c, s):
    mv = {1: (-1, 1), 2: (-1, -1), 3: (1, -1), 4: (1, 1)}
    wd = {1: ("өснө", "grows"), -1: ("буурна", "falls")}
    a, b = mv[q]
    ask = {4: ("$\\cos\\theta$ ба $\\sin\\theta$ хоёулаа өсөх", "both $\\cos\\theta$ and $\\sin\\theta$ grow"), 3: ("$\\cos\\theta$ өсөж, $\\sin\\theta$ буурах", "$\\cos\\theta$ grow and $\\sin\\theta$ fall"), 2: ("$\\cos\\theta$ ба $\\sin\\theta$ хоёулаа буурах", "both $\\cos\\theta$ and $\\sin\\theta$ fall")}[q]
    fb = lambda k: ar(f"{QD[k]} мөчид цагийн зүүний эсрэг явахад $\\cos\\theta$ {wd[mv[k][0]][0]}, $\\sin\\theta$ {wd[mv[k][1]][0]}.", f"Moving anticlockwise in quadrant {QD[k]}, $\\cos\\theta$ {wd[mv[k][0]][1]} and $\\sin\\theta$ {wd[mv[k][1]][1]}.")
    dirs = ("баруун" if a > 0 else "зүүн", "right" if a > 0 else "left"), ("дээш" if b > 0 else "доош", "up" if b > 0 else "down")
    mid = Q(2 * q - 1, 4)
    return PT(f"Цэг нэгж тойргоор цагийн зүүний эсрэг явахад $\\theta$ өнцөг өснө. Аль мөчид {ask[0]} вэ? Мөчийн дугаарыг араб тоогоор бичээрэй.", f"A point moves anticlockwise round the unit circle, so its angle $\\theta$ grows. In what quadrant do {ask[1]}? Write the number of the quadrant as an ordinary digit.",
              q, [(k, *fb(k)) for k in (1, 2, 3, 4) if k != q],
              (f"Энэ мөчид цэг {dirs[0][0]} тийш, {dirs[1][0]} хөдөлнө. Иймд $x = \\cos\\theta$ {wd[a][0]}, $y = \\sin\\theta$ {wd[b][0]}. Энэ нь {QD[q]} мөч.", f"In this quadrant the point moves to the {dirs[0][1]} and {dirs[1][1]}. So $x = \\cos\\theta$ {wd[a][1]} and $y = \\sin\\theta$ {wd[b][1]}. That is quadrant {QD[q]}."),
              ("Цэгийн баруун, зүүн тийш хөдлөх нь косинусыг, дээш, доош хөдлөх нь синусыг өөрчилнө.", "Moving right or left changes the cosine, moving up or down changes the sine."),
              [f"(cos({S(mid)}*pi + Rational(1,10)) - cos({S(mid)}*pi))*({a}) > 0", f"(sin({S(mid)}*pi + Rational(1,10)) - sin({S(mid)}*pi))*({b}) > 0"])


@C.kind("reverse", 1, [(Q(3, 10), 2, 3, 4, 5), (Q(2, 5), 3, 4, 3, 5), (Q(5, 26), 4, 5, 12, 13)])
def _(ar_, q, s, c, h):
    sx, sy = {2: (-1, 1), 3: (-1, -1), 4: (1, -1)}[q]
    y, x = sy * Q(s, h), sx * Q(c, h)
    t = math.degrees(math.atan2(float(y), float(x)))
    fg = circ({"P": t, "A": 0}, [polygon("O", "A", "P", color="accent", fill=True)], show="OAP")
    return PT(f"$A(1,\\ 0)$ ба {QD[q]} мөчид байгаа $P$ цэг нэгж тойрог дээр оршино. $OAP$ гурвалжны талбай ${rat(ar_)}$. $P$ цэгийн координатыг бичээрэй.", f"$A(1,\\ 0)$ and the point $P$ in quadrant {QD[q]} are on the unit circle. Triangle $OAP$ has area ${rat(ar_)}$. Write the coordinates of $P$.",
              pp(x, y), [(pp(-x, y), "sign"), (pp(x, -y), "sign"), (pp(y, x), "swap-xy")],
              (f"Суурь $OA = 1$, өндөр нь $P$ цэгээс $x$ тэнхлэг хүртэлх зай: $\\frac{{1}}{{2}} \\cdot 1 \\cdot |y| = {rat(ar_)}$, $|y| = {rat(abs(y))}$. $x^2 = 1 - y^2 = {rat(x*x)}$. {QD[q]} мөчид байгаа тул ${pr(x, y)}$.", f"The base is $OA = 1$ and the height is the distance from $P$ to the $x$-axis: $\\frac{{1}}{{2}} \\cdot 1 \\cdot |y| = {rat(ar_)}$, $|y| = {rat(abs(y))}$. $x^2 = 1 - y^2 = {rat(x*x)}$. In quadrant {QD[q]} this gives ${pr(x, y)}$."),
              ("$OA$ талд буусан өндөр $P$ цэгийн аль координаттай холбоотой вэ?", "With what coordinate of $P$ is the height onto $OA$ connected?"), [f"Eq(Abs({S(y)})/2, {S(ar_)})", f"Eq({S(x)}**2+{S(y)}**2, 1)"], fg)


@C.kind("compare", 2, [(1.0, ("sin", "chord", "arc")), (0.9, ("sin", "arc", "tan")), (2.0, ("cos", "sin", "chord"))])
def _(t, w):
    val = {"sin": math.sin(t), "cos": math.cos(t), "chord": 2 * math.sin(t / 2), "arc": t, "tan": math.tan(t)}
    tx = {"sin": ("$%s = \\sin\\theta$", "$%s = \\sin\\theta$"), "cos": ("$%s = \\cos\\theta$", "$%s = \\cos\\theta$"), "chord": ("$%s$ нь $AP$ хэрчмийн урт", "$%s$ is the length of the segment $AP$"),
          "arc": ("$%s$ нь $AP$ нумын урт", "$%s$ is the length of the arc $AP$"), "tan": ("$%s$ нь $AT$ хэрчмийн урт", "$%s$ is the length of the segment $AT$")}
    perm = {("sin", "chord", "arc"): "bca", ("sin", "arc", "tan"): "cab", ("cos", "sin", "chord"): "cba"}[w]
    nm = dict(zip(w, perm))
    ids = {v: k for k, v in nm.items()}
    o = [nm[k] for k in w]
    assert [val[k] for k in w] == sorted(val[k] for k in w)
    d = math.degrees(t)
    ex, ob, sh = {"H": (4 * math.cos(t), 0)}, [seg("O", "P"), seg("P", "H", dashed=True), arc("O", 4, 0, d, color="accent"), ang("O", "A", "P", "θ", radius=.8)], ["O", "A", "P", "H"]
    if "tan" in w:
        ex["T"] = (4, 4 * math.tan(t))
        ob = [seg("O", "T"), seg("A", "T"), *ob[1:]]
        sh.append("T")
    elif "chord" in w:
        ob.append(seg("A", "P"))
    if "cos" in w:
        sh.remove("O")
        ex["nO"] = (.55, -.65)
        ob.append(note("nO", "O"))
    fg = circ({"A": 0, "P": d}, ob, show=sh, extra=ex, height=210)
    extra = ("$T$ цэг $OP$ цацраг дээр оршино, $AT$ нь тойргийг $A$ цэгт шүргэнэ.", "The point $T$ is on the ray $OP$, and $AT$ touches the circle at $A$.") if "tan" in w else ("$\\theta$ өнцөг мохоо.", "The angle $\\theta$ is obtuse.") if "cos" in w else ("$\\theta$ өнцөг хурц.", "The angle $\\theta$ is acute.")
    why = {("sin", "chord", "arc"): ("$\\sin\\theta = PH$. $PH$ катет $AP$ гипотенузаас богино. $A$, $P$ хоёрын хоорондох хамгийн богино зам нь хэрчим тул $AP$ хэрчим нумаас богино.", "$\\sin\\theta = PH$. The leg $PH$ is shorter than the hypotenuse $AP$. A segment is the shortest way from $A$ to $P$, so it is shorter than the arc."),
           ("sin", "arc", "tan"): ("$PH = \\sin\\theta$ нь нумаас богино. $OAP$ секторын талбай $\\frac{\\theta}{2}$, түүнийг агуулсан $OAT$ гурвалжны талбай $\\frac{AT}{2}$ тул нум $AT$-ээс богино.", "$PH = \\sin\\theta$ is shorter than the arc. The sector $OAP$ has area $\\frac{\\theta}{2}$, and the triangle $OAT$ that contains it has area $\\frac{AT}{2}$, so the arc is shorter than $AT$."),
           ("cos", "sin", "chord"): ("$P$ цэг $\\text{II}$ мөчид тул $\\cos\\theta < 0$, $\\sin\\theta = PH > 0$. $APH$ тэгш өнцөгт гурвалжны $PH$ катет $AP$ гипотенузаас богино.", "$P$ is in quadrant $\\text{II}$, so $\\cos\\theta < 0$ and $\\sin\\theta = PH > 0$. In the right triangle $APH$ the leg $PH$ is shorter than the hypotenuse $AP$.")}[w]
    giv = [", ".join(tx[ids[x]][k] % x for x in "abc") for k in (0, 1)]
    ods = [("".join(q)) for q in ("abc", "acb", "bac", "bca", "cab", "cba") if list(q) != o]
    ods.sort(key=lambda q: sum(x != y for x, y in zip(q, o)))
    fb = ar("Хэмжээ бүрийг зургаас олж, катет, гипотенуз, нумыг хооронд нь жишээрэй.", "Find each quantity in the figure and compare legs, hypotenuses and arcs.")
    return PT(f"Зурагт нэгж тойрог, $A(1,\\ 0)$ цэг, $\\theta$ өнцгийн $P$ цэг, $x$ тэнхлэгт буулгасан $PH$ перпендикулярыг үзүүлэв. {extra[0]} {giv[0]}. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
              f"The figure shows the unit circle, the point $A(1,\\ 0)$, the point $P$ of the angle $\\theta$ and the perpendicular $PH$ to the $x$-axis. {extra[1]} {giv[1]}. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
              ch(o), [(ch(q), *fb) for q in ods[:3]], (f"{why[0]} Иймд {ch(o)}.", f"{why[1]} So {ch(o)}."),
              ("$\\sin\\theta$ зурагт аль хэрчмийн урт вэ?", "Of what segment in the figure is $\\sin\\theta$ the length?"),
              [{"sin,chord,arc": "sin(1) < 2*sin(Rational(1,2))", "sin,arc,tan": "sin(Rational(9,10)) < Rational(9,10)", "cos,sin,chord": "cos(2) < sin(2)"}[",".join(w)],
               {"sin,chord,arc": "2*sin(Rational(1,2)) < 1", "sin,arc,tan": "Rational(9,10) < tan(Rational(9,10))", "cos,sin,chord": "sin(2) < 2*sin(1)"}[",".join(w)]], fg)


@C.kind("figure", 2, [("x", Q(3), "3 - \\cos\\theta"), ("y", Q(-4), "\\sin\\theta + 4"), ("y", Q(5, 2), "\\frac{5}{2} - \\sin\\theta")])
def _(ax, k, e):
    d = abs(k)
    G = (-4, 4)
    pt = on(1, 130 if ax == "x" else 215 if k > 0 else 40)
    Y = (-5, 3) if k == -4 else G
    ln = [(float(k), Y[0]), (float(k), Y[1])] if ax == "x" else [(G[0], float(k)), (G[1], float(k))]
    fg = plane(x=G, y=Y, points=[(round(pt[0], 3), round(pt[1], 3), "P")], **two(ellipse(0, 0, 1, 1), [ln]))
    return PT(f"$P$ цэг нэгж тойргоор хөдөлнө. Зурагт ${ax} = {rat(k)}$ шулууныг өгөв. $P$ цэгээс энэ шулуун хүртэлх хамгийн бага ба хамгийн их зайг (хамгийн бага, хамгийн их) гэсэн эрэмбэлсэн хосоор бичээрэй.", f"The point $P$ moves round the unit circle. The figure also shows the line ${ax} = {rat(k)}$. Find the least and the greatest distance from $P$ to this line and write them as the ordered pair (least, greatest).",
              pp(d - 1, d + 1), [(pp(d, d + 1), ar("Хамгийн бага зайг тойргийн төвөөс хэмжжээ.", "The least distance was measured from the centre.")), (pp(d - 1, d), ar("Хамгийн их зайг тойргийн төвөөс хэмжжээ. Цэг төвийн нөгөө талд ч очно.", "The greatest distance was measured from the centre. The point also goes to the far side of the centre.")), (pp(d - 2, d + 2), ar("Радиусын оронд диаметрийг авчээ.", "The diameter was used in place of the radius."))],
              (f"$P(\\cos\\theta,\\ \\sin\\theta)$ цэгээс шулуун хүртэлх зай $d = {e}$. $\\{'cos' if ax == 'x' else 'sin'}\\theta$ нь $-1$-ээс $1$ хүртэл өөрчлөгдөх тул ${rat(d-1)} \\le d \\le {rat(d+1)}$.",
               f"The distance from $P(\\cos\\theta,\\ \\sin\\theta)$ to the line is $d = {e}$. Since $\\{'cos' if ax == 'x' else 'sin'}\\theta$ runs from $-1$ to $1$, ${rat(d-1)} \\le d \\le {rat(d+1)}$."),
              ("Зайг $\\cos\\theta$ эсвэл $\\sin\\theta$-аар илэрхийлээрэй.", "Write the distance with $\\cos\\theta$ or $\\sin\\theta$."), [f"Eq({S(d)}-1, {S(d-1)})", f"Eq({S(d)}+1, {S(d+1)})"], fg)


@C.kind("explain", 2, [("$\\theta$ хурц өнцөг бол $\\cos\\theta + \\sin\\theta > 1$.", "If $\\theta$ is an acute angle, then $\\cos\\theta + \\sin\\theta > 1$.", 0, ("Нэгж тойргийн цэгээс $x$ тэнхлэгт перпендикуляр буулгаж, гарсан гурвалжныг хараарай.", "Drop a perpendicular from the point of the unit circle to the $x$-axis and look at the triangle."),
                        "$\\cos\\theta$ ба $\\sin\\theta$ нь гипотенуз нь $1$ байх тэгш өнцөгт гурвалжны катетууд. Хоёр талын нийлбэр гурав дахь талаас үргэлж урт.", "$\\cos\\theta$ and $\\sin\\theta$ are the legs of a right triangle with hypotenuse $1$. Two sides together are always longer than the third.", ["cos(pi/3)+sin(pi/3) > 1", "cos(Rational(1,100))+sin(Rational(1,100)) > 1", "cos(Rational(157,100))+sin(Rational(157,100)) > 1"]),
                       ("$\\theta$ өнцгийн цэг $\\text{II}$ мөчид байвал $\\cos\\theta + \\sin\\theta > 1$.", "If the point of $\\theta$ is in quadrant $\\text{II}$, then $\\cos\\theta + \\sin\\theta > 1$.", 2, ("$\\text{II}$ мөчид $\\cos\\theta$ ямар тэмдэгтэй, $\\sin\\theta$ хамгийн ихдээ хэд вэ?", "In quadrant $\\text{II}$, what sign has $\\cos\\theta$, and how large can $\\sin\\theta$ be?"),
                        "$\\text{II}$ мөчид $\\cos\\theta < 0$, $\\sin\\theta < 1$. Тиймээс нийлбэр $1$-ээс үргэлж бага.", "In quadrant $\\text{II}$, $\\cos\\theta < 0$ and $\\sin\\theta < 1$. So the sum is always less than $1$.", ["cos(2*pi/3)+sin(2*pi/3) < 1", "cos(Rational(158,100))+sin(Rational(158,100)) < 1"]),
                       ("$0 < \\theta < \\pi$ бол $\\cos\\theta + \\sin\\theta > 0$.", "If $0 < \\theta < \\pi$, then $\\cos\\theta + \\sin\\theta > 0$.", 1, ("$\\theta = \\frac{\\pi}{2}$ ба $\\theta = \\frac{5\\pi}{6}$ хоёрыг шалгаарай.", "Try $\\theta = \\frac{\\pi}{2}$ and $\\theta = \\frac{5\\pi}{6}$."),
                        "$\\theta = \\frac{\\pi}{2}$ үед нийлбэр $1 > 0$. Харин $\\theta = \\frac{5\\pi}{6}$ үед $-\\frac{\\sqrt{3}}{2} + \\frac{1}{2} < 0$.", "For $\\theta = \\frac{\\pi}{2}$ the sum is $1 > 0$. But for $\\theta = \\frac{5\\pi}{6}$ it is $-\\frac{\\sqrt{3}}{2} + \\frac{1}{2} < 0$.", ["cos(pi/2)+sin(pi/2) > 0", "cos(5*pi/6)+sin(5*pi/6) < 0"])])
def _(mn, en, k, fb, wm, we, c):
    return often(mn, en, k, fb, (wm, we), ("$\\cos\\theta$ ба $\\sin\\theta$-г тойрог дээрх цэгийн координат гэж төсөөлөөрэй.", "Think of $\\cos\\theta$ and $\\sin\\theta$ as the coordinates of a point on the circle."), c)


@C.kind("figure", 2, [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(-3, 5), Q(4, 5))])
def _(a, b):
    t = math.degrees(math.atan2(float(b), float(a)))
    x, y = a - b, a + b
    fg = circ({"P": t, "Q": t + 90}, [polygon("O", "P", "R", "Q", color="accent")], show="OPQR", extra={"R": (4 * float(x), 4 * float(y)), **({"u_": (0, 6.2), "ny": (.7, 6.9)} if y > 1 else {})}, height=220)
    return PT(f"$OPRQ$ квадратын $O$ орой координатын эх, $P{pr(a, b)}$ ба $Q$ орой нэгж тойрог дээр оршино. $Q$ цэгт $P$-ээс цагийн зүүний эсрэг $\\frac{{\\pi}}{{2}}$ радиан эргэж хүрнэ. $R$ оройн координатыг олоорой.", f"In the square $OPRQ$ the vertex $O$ is the origin, and $P{pr(a, b)}$ and $Q$ are on the unit circle. $Q$ is reached from $P$ by an anticlockwise turn of $\\frac{{\\pi}}{{2}}$ radians. Find the coordinates of $R$.",
              pp(x, y), [(pp(-b, a), na("Энэ нь $Q$ оройн координат.", "Those are the coordinates of $Q$.")), (pp(a + b, b - a), ar("$P$-ээс цагийн зүүний дагуу эргүүлжээ.", "The turn from $P$ was made clockwise.")), (pp(2 * a, 2 * b), ar("Энэ цэг $OP$ цацраг дээр байна. $R$ нь $OP$-ийн үргэлжлэл дээр биш.", "This point is on the ray $OP$. $R$ is not on that ray."))],
              (f"$\\frac{{\\pi}}{{2}}$ радиан эргэхэд $(x,\\ y)$ цэг $(-y,\\ x)$-д очно: $Q{pr(-b, a)}$. Квадратад $R$-ийн координат нь $P$ ба $Q$-ийн координатуудын нийлбэр: $R{pr(x, y)}$.", f"A turn of $\\frac{{\\pi}}{{2}}$ takes $(x,\\ y)$ to $(-y,\\ x)$: $Q{pr(-b, a)}$. In the square the coordinates of $R$ are the sums of those of $P$ and $Q$: $R{pr(x, y)}$."),
              ("$P$-г $\\frac{\\pi}{2}$ радиан эргүүлэхэд координатууд нь яаж солигдох вэ?", "How do the coordinates change when $P$ is turned through $\\frac{\\pi}{2}$?"),
              [f"Eq({S(a)}*{S(-b)}+{S(b)}*{S(a)}, 0)", f"Eq({S(x)}**2+{S(y)}**2, 2)", f"Eq({S(a)}*{S(y)}-{S(b)}*{S(x)}, 1)"], fg)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тойргийн тэгшитгэлтэй ажиллах", "Working with the equation of the circle"),
         ("Нэгж тойргийн цэг бүрд $x = \\cos\\theta$, $y = \\sin\\theta$, $\\cos^2\\theta + \\sin^2\\theta = 1$ (Пифагорын адилтгал).", "At every point of the unit circle $x = \\cos\\theta$, $y = \\sin\\theta$ and $\\cos^2\\theta + \\sin^2\\theta = 1$ (the Pythagorean identity)."),
         ("Тригонометрийн асуултыг тойрог, шулуун, параболын асуулт болгон хөрвүүлэх.", "Turn a question about sine and cosine into one about a circle, a line or a parabola."),
         ("$\\cos\\theta$-г $x$, $\\sin\\theta$-г $y$ гэж бичээд $x^2 + y^2 = 1$ тэгшитгэлийг ашиглана.", "Write $x$ for $\\cos\\theta$ and $y$ for $\\sin\\theta$, and use $x^2 + y^2 = 1$."))


@D.kind("figure", 2, [(Q(1, 2), "\\frac{1}{2}(x + 1)"), (Q(2, 3), "\\frac{2}{3}(x + 1)"), (Q(-1, 3), "-\\frac{1}{3}(x + 1)")])
def _(t, e):
    x, y = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    d = math.degrees(math.atan2(float(y), float(x)))
    k = float(t)
    fg = circ({"B": 180, "P": d}, [seg("s", "e", color="blue")], show="BPO", extra={"s": (-5, -k), "e": (5.4, k * 9.4)})
    A2, B2, C2 = 1 + t * t, 2 * t * t, t * t - 1
    return PT(f"$y = {e}$ шулуун нэгж тойргийг $B(-1,\\ 0)$ цэгт ба $\\theta$ өнцөгтэй $P$ цэгт огтолно. $\\cos\\theta$ ба $\\sin\\theta$-г олж, $(\\cos\\theta,\\ \\sin\\theta)$ хосыг бичээрэй.", f"The line $y = {e}$ meets the unit circle at $B(-1,\\ 0)$ and at $P$, the point of the angle $\\theta$. Find $\\cos\\theta$ and $\\sin\\theta$ and write the pair $(\\cos\\theta,\\ \\sin\\theta)$.",
              pp(x, y), [(pp(y, x), "swap-xy"), (pp(x, -y), ar("$x$-ийг зөв олсон ч $y$-ийг шулууны тэгшитгэлээс бодоогүй байна.", "The $x$ is right, but the $y$ was not taken from the equation of the line.")), (pp(0, t), ar("Энэ нь шулуун $y$ тэнхлэгийг огтлох цэг. Тойрог дээр оршихгүй.", "That is where the line crosses the $y$-axis. It is not on the circle.")), (pp(-x, y), "sign")],
              (f"$x^2 + {rat(t*t)}(x + 1)^2 = 1$. Хялбарчилбал ${rat(A2)}x^2 + {rat(B2)}x - {rat(-C2)} = 0$. Нэг шийд нь $x = -1$ тул язгуурын үржвэрээс нөгөө нь $x = {rat(x)}$. $y = {rat(t)}\\left({rat(x)} + 1\\right) = {rat(y)}$.", f"$x^2 + {rat(t*t)}(x + 1)^2 = 1$, that is, ${rat(A2)}x^2 + {rat(B2)}x - {rat(-C2)} = 0$. One root is $x = -1$, so by the product of the roots the other is $x = {rat(x)}$. $y = {rat(t)}\\left({rat(x)} + 1\\right) = {rat(y)}$."),
              ("$y$-ийг тойргийн тэгшитгэлд орлуулаарай. Нэг шийд $x = -1$ гэдгийг мэдэж байгаа.", "Put $y$ into the equation of the circle. You already know the solution $x = -1$."), [f"Eq({S(x)}**2+{S(y)}**2, 1)", f"Eq({S(y)}, {S(t)}*({S(x)}+1))", f"Ne({S(x)}, -1)"], fg)


@D.kind("reverse", 2, [("\\cos\\theta + \\sin\\theta", (1, 1), r2, [(1, ar("$x + y = 1$ шулуун тойргийг $(1,\\ 0)$ ба $(0,\\ 1)$ хоёр цэгт огтолно.", "The line $x + y = 1$ cuts the circle at two points, $(1,\\ 0)$ and $(0,\\ 1)$.")), (2, ar("$\\cos\\theta$ ба $\\sin\\theta$ зэрэг $1$-тэй тэнцүү байж чадахгүй.", "$\\cos\\theta$ and $\\sin\\theta$ cannot both be $1$ at once.")), (r2 / 2, na("Энэ нь шүргэлтийн цэгийн нэг координат.", "That is one coordinate of the point where the line touches."))]),
                       ("3\\cos\\theta + 4\\sin\\theta", (3, 4), 5, [(7, ar("$\\cos\\theta$ ба $\\sin\\theta$ зэрэг $1$-тэй тэнцүү байж чадахгүй.", "$\\cos\\theta$ and $\\sin\\theta$ cannot both be $1$ at once.")), (4, ar("$k = 4$ үед шулуун $(0,\\ 1)$ цэгийг дайрах боловч тойргийг дахин нэг цэгт огтолно.", "For $k = 4$ the line passes through $(0,\\ 1)$ but cuts the circle at one more point.")), (25, ar("Квадрат язгуур аваагүй байна: $3^2 + 4^2 = 25$.", "The square root was not taken: $3^2 + 4^2 = 25$."))]),
                       ("\\sqrt{3}\\cos\\theta + \\sin\\theta", (r3, 1), 2, [(1 + r3, ar("$\\cos\\theta$ ба $\\sin\\theta$ зэрэг $1$-тэй тэнцүү байж чадахгүй.", "$\\cos\\theta$ and $\\sin\\theta$ cannot both be $1$ at once.")), (r3, ar("$k = \\sqrt{3}$ үед шулуун $(1,\\ 0)$ цэгийг дайрах боловч тойргийг дахин нэг цэгт огтолно.", "For $k = \\sqrt{3}$ the line passes through $(1,\\ 0)$ but cuts the circle at one more point.")), (4, ar("Квадрат язгуур аваагүй байна: $(\\sqrt{3})^2 + 1^2 = 4$.", "The square root was not taken: $(\\sqrt{3})^2 + 1^2 = 4$."))])])
def _(e, ab, k, bad):
    a, b = float(ab[0]), float(ab[1])
    n = math.hypot(a, b)
    u, w = (a / n, b / n), (-b / n, a / n)
    ex, ob = {}, []
    for i, f in enumerate((.45, 1.0, 1.45)):
        for s, h in (("s", -5), ("e", 5)):
            ex[f"{s}{i}"] = (4 * f * u[0] + h * w[0], 4 * f * u[1] + h * w[1])
        ob.append(seg(f"s{i}", f"e{i}", color="blue", **({} if i == 1 else {"dashed": True})))
    fg = circ({}, ob, extra=ex, ext=1.4, height=220)
    ln = e.replace("\\cos\\theta", "x").replace("\\sin\\theta", "y")
    sq = {(1, 1): "\\sqrt{1^2 + 1^2}", (3, 4): "\\sqrt{3^2 + 4^2}"}.get(ab, "\\sqrt{(\\sqrt{3})^2 + 1^2}")
    return PT(f"$x = \\cos\\theta$, $y = \\sin\\theta$ гэвэл ${e} = k$ тэгшитгэлийн шийдүүд нь ${ln} = k$ шулуун ба нэгж тойргийн ерөнхий цэгүүдэд харгалзана. Зурагт $k$-ийн гурван утгад харгалзах шулууныг үзүүлэв. $0 \\le \\theta < 2\\pi$ үед тэгшитгэл яг нэг шийдтэй байх эерэг $k$-г олоорой.",
              f"With $x = \\cos\\theta$ and $y = \\sin\\theta$ the solutions of ${e} = k$ belong to the common points of the line ${ln} = k$ and the unit circle. The figure shows the line for three values of $k$. Find the positive $k$ for which the equation has exactly one solution with $0 \\le \\theta < 2\\pi$.",
              k, bad, (f"Яг нэг шийдтэй байхын тулд шулуун тойргийг шүргэнэ, өөрөөр хэлбэл эхээс шулуун хүртэлх зай $1$ байна. $\\frac{{k}}{{{sq}}} = 1$, эндээс $k = {L(k)}$.", f"For exactly one solution the line must touch the circle, so its distance from the origin is $1$. $\\frac{{k}}{{{sq}}} = 1$, so $k = {L(k)}$."),
              ("Тойрогтой ганц ерөнхий цэгтэй шулуун төвөөс ямар зайд байх вэ?", "How far from the centre is a line that has just one point in common with the circle?"), [f"Eq({sp.sstr(ab[0])}**2 + {sp.sstr(ab[1])}**2, ({sp.sstr(sp.sympify(k))})**2)"], fg)


@D.kind("multi-step", 2, [("\\cos^2\\theta - 1", "x^2 - 1", 3, "y = 0$, $y = -1", "$y = 0$ үед $x = \\pm 1$, $y = -1$ үед $x = 0$.", "For $y = 0$, $x = \\pm 1$, and for $y = -1$, $x = 0$.", lambda x: x * x - 1,
                           [(2, ar("$y$-ийн утгуудыг тоолжээ. $y = 0$ үед тойрог дээр хоёр цэг бий.", "The values of $y$ were counted. For $y = 0$ there are two points on the circle.")), (4, ar("$y = -1$ үед тойрог дээр ганц цэг бий.", "For $y = -1$ there is only one point on the circle.")), (1, ar("Зөвхөн $(0,\\ -1)$ цэгийг олжээ. Шүргэх цэгээс гадна огтлолцох цэгүүд бий.", "Only $(0,\\ -1)$ was found. There are more common points."))]),
                          ("2\\cos^2\\theta - 2", "2x^2 - 2", 4, "y = 0$, $y = -\\frac{1}{2}", "$y = 0$ үед $x = \\pm 1$, $y = -\\frac{1}{2}$ үед $x = \\pm\\frac{\\sqrt{3}}{2}$.", "For $y = 0$, $x = \\pm 1$, and for $y = -\\frac{1}{2}$, $x = \\pm\\frac{\\sqrt{3}}{2}$.", lambda x: 2 * x * x - 2,
                           [(2, ar("$y$-ийн утгуудыг тоолжээ. Утга бүрд тойрог дээр хоёр цэг бий.", "The values of $y$ were counted. Each of them gives two points on the circle.")), (3, ar("Аль нэг $y$-д зөвхөн нэг $x$ авчээ.", "For one of the values of $y$ only one $x$ was taken.")), (0, ar("Тойрог ба парабол $(1,\\ 0)$ цэгт уулзахыг шалгаарай.", "Check that the circle and the parabola meet at $(1,\\ 0)$."))]),
                          ("\\cos^2\\theta + 1", "x^2 + 1", 1, "y = 1$, $y = -2", "$y = 1$ үед $x = 0$. $y = -2$ боломжгүй.", "For $y = 1$, $x = 0$, and $y = -2$ is impossible.", lambda x: x * x + 1,
                           [(2, ar("$y = -2$ утгыг тоолжээ. $\\sin\\theta$ нь $-1$-ээс бага байж чадахгүй.", "The value $y = -2$ was counted. $\\sin\\theta$ cannot be less than $-1$.")), (0, ar("$\\theta = \\frac{\\pi}{2}$ өнцгийг шалгаарай.", "Try $\\theta = \\frac{\\pi}{2}$.")), (3, ar("$y = -2$ үед тойрог дээр цэг байхгүй.", "For $y = -2$ there is no point on the circle."))])])
def _(e, p, v, ys, wm, we, f, bad):
    x = sp.Symbol("x")
    sol = {s for s in sp.solve(x ** 2 + f(x) ** 2 - 1, x) if s.is_real}
    assert len(sol) == v
    return PT(f"$0 \\le \\theta < 2\\pi$ үед $\\sin\\theta = {e}$ тэгшитгэл хэдэн шийдтэй вэ? Нэгж тойрог ба $y = {p}$ параболыг бодож үзээрэй.", f"How many solutions does $\\sin\\theta = {e}$ have with $0 \\le \\theta < 2\\pi$? Think of the unit circle and the parabola $y = {p}$.",
              v, bad, (f"$x^2 + y^2 = 1$ ба $y = {p}$ системээс $x^2$-ийг зайлуулбал ${ys}$. {wm} Нийт ${v}$.", f"Eliminate $x^2$ from $x^2 + y^2 = 1$ and $y = {p}$: ${ys}$. {we} Altogether ${v}$."),
              ("Параболын тэгшитгэлээс $x^2$-ийг $y$-ээр илэрхийлж, тойргийн тэгшитгэлд орлуулаарай.", "Write $x^2$ in terms of $y$ from the parabola and put it into the equation of the circle."),
              [f"Eq(({sp.sstr(s)})**2 + ({sp.sstr(sp.nsimplify(f(s)))})**2, 1)" for s in sorted(sol, key=float)] + [f"Eq({len(sol)}, {v})"])


@D.kind("reverse", 2, [("(2\\cos\\theta,\\ 2\\sin\\theta + 3)", 0, 3, 2), ("(3\\cos\\theta - 4,\\ 3\\sin\\theta)", -4, 0, 3), ("(5\\cos\\theta + 1,\\ -5\\sin\\theta - 2)", 1, -2, 5)])
def _(e, h, k, r):
    def eq(h, k, R):
        f = lambda v, c: f"{v}^2" if c == 0 else f"({v} {'-' if c > 0 else '+'} {abs(c)})^2"
        return f"${f('x', h)} + {f('y', k)} = {R}$"
    b = 3 if r != 5 else 7
    pts = [(Q(3, 5), Q(4, 5)), (Q(-5, 13), Q(12, 13))]
    sy = -1 if "-5" in e else 1
    return PT(f"$\\theta$ өнцөг $0$-ээс $2\\pi$ хүртэл өсөхөд $Q{e}$ цэг нэг тойргийг зурна. Тэр тойргийн тэгшитгэлийг $(x - a)^2 + (y - b)^2 = r^2$ хэлбэрээр бичээрэй.", f"As the angle $\\theta$ grows from $0$ to $2\\pi$, the point $Q{e}$ draws a circle. Write the equation of that circle in the form $(x - a)^2 + (y - b)^2 = r^2$.",
              eq(h, k, r * r), [(eq(h, k, r), ar("Радиусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The radius was not squared.")), (eq(-h, -k, r * r), "sign", ("Төвийн координатын тэмдгийг эсрэгээр бичжээ.", "The signs of the centre are the wrong way round.")), (eq(0, 0, r * r), ar("Төвийн шилжилтийг орхижээ.", "The shift of the centre was left out."))],
              (f"$\\cos\\theta = \\frac{{x {'-' if h > 0 else '+'} {abs(h)}}}{{{r}}}$, ".replace("x + 0", "x") + f"$\\sin\\theta = {'-' if sy < 0 else ''}\\frac{{y {'-' if k > 0 else '+'} {abs(k)}}}{{{r}}}$. ".replace("y + 0", "y") + f"$\\cos^2\\theta + \\sin^2\\theta = 1$ гэдэгт орлуулбал {eq(h, k, r*r)}.",
               f"$\\cos\\theta = \\frac{{x {'-' if h > 0 else '+'} {abs(h)}}}{{{r}}}$, ".replace("x + 0", "x") + f"$\\sin\\theta = {'-' if sy < 0 else ''}\\frac{{y {'-' if k > 0 else '+'} {abs(k)}}}{{{r}}}$. ".replace("y + 0", "y") + f"Putting these into $\\cos^2\\theta + \\sin^2\\theta = 1$ gives {eq(h, k, r*r)}."),
              ("$x$ ба $y$-ээс $\\cos\\theta$, $\\sin\\theta$-г илэрхийлээд Пифагорын адилтгалд орлуулаарай.", "Express $\\cos\\theta$ and $\\sin\\theta$ from $x$ and $y$ and use the Pythagorean identity."),
              [f"Eq(({r}*{S(c)}+({h})-({h}))**2 + ({sy*r}*{S(s)}+({k})-({k}))**2, {r*r})" for c, s in pts])


@D.kind("compare", 2, [("3\\sin^2\\theta + 5\\cos^2\\theta", 3, 5, 2, [("$0 \\le y \\le 8$", ar("$\\sin^2\\theta$ ба $\\cos^2\\theta$-г тус тусад нь $0$ эсвэл $1$ гэж авчээ. Нийлбэр нь үргэлж $1$.", "$\\sin^2\\theta$ and $\\cos^2\\theta$ were taken as $0$ or $1$ separately. Their sum is always $1$.")), ("$-5 \\le y \\le 5$", ar("Квадрат сөрөг байж чадахгүй.", "A square cannot be negative.")), ("$0 \\le y \\le 5$", ar("$\\cos^2\\theta = 0$ үед $\\sin^2\\theta = 1$, утга нь $0$ биш.", "When $\\cos^2\\theta = 0$, $\\sin^2\\theta = 1$, so the value is not $0$."))]),
                       ("7\\sin^2\\theta + 2\\cos^2\\theta", 7, 2, -5, [("$0 \\le y \\le 9$", ar("$\\sin^2\\theta$ ба $\\cos^2\\theta$-г тус тусад нь $0$ эсвэл $1$ гэж авчээ. Нийлбэр нь үргэлж $1$.", "$\\sin^2\\theta$ and $\\cos^2\\theta$ were taken as $0$ or $1$ separately. Their sum is always $1$.")), ("$-7 \\le y \\le 7$", ar("Квадрат сөрөг байж чадахгүй.", "A square cannot be negative.")), ("$0 \\le y \\le 7$", ar("$\\sin^2\\theta = 0$ үед $\\cos^2\\theta = 1$, утга нь $0$ биш.", "When $\\sin^2\\theta = 0$, $\\cos^2\\theta = 1$, so the value is not $0$."))]),
                       ("4\\cos^2\\theta - \\sin^2\\theta", -1, 4, 5, [("$-1 \\le y \\le 3$", ar("Хамгийн их утгыг $4 - 1$ гэж авчээ. $\\cos^2\\theta = 1$ үед $\\sin^2\\theta = 0$.", "The greatest value was taken as $4 - 1$. When $\\cos^2\\theta = 1$, $\\sin^2\\theta = 0$.")), ("$0 \\le y \\le 4$", ar("$\\cos^2\\theta = 0$ үед $\\sin^2\\theta = 1$, утга нь сөрөг.", "When $\\cos^2\\theta = 0$, $\\sin^2\\theta = 1$, and the value is negative.")), ("$-4 \\le y \\le 4$", ar("$\\cos\\theta$ сөрөг байсан ч квадрат нь сөрөг биш.", "Even when $\\cos\\theta$ is negative, its square is not."))])])
def _(e, a, b, k, bad):
    lo, hi = min(a, b), max(a, b)
    return PT(f"$\\theta$ дурын өнцөг, $y = {e}$. $y$-ийн авч чадах бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"$\\theta$ is any angle and $y = {e}$. Write all the values that $y$ can take as a double inequality.",
              dbl(lo, "y", hi), bad, (f"$\\sin^2\\theta = 1 - \\cos^2\\theta$ тул $y = {a} {'+' if k > 0 else '-'} {abs(k)}\\cos^2\\theta$. $0 \\le \\cos^2\\theta \\le 1$ учраас ${lo} \\le y \\le {hi}$.", f"Since $\\sin^2\\theta = 1 - \\cos^2\\theta$, $y = {a} {'+' if k > 0 else '-'} {abs(k)}\\cos^2\\theta$. With $0 \\le \\cos^2\\theta \\le 1$ this gives ${lo} \\le y \\le {hi}$."),
              ("Илэрхийллийг зөвхөн $\\cos^2\\theta$-аар бичээрэй.", "Write the expression with $\\cos^2\\theta$ only."), [f"Eq(expand({a}*(1-c**2) + {b}*c**2 - ({a} + ({k})*c**2)), 0)", f"Eq(Min({a}, {a}+({k})), {lo})", f"Eq(Max({a}, {a}+({k})), {hi})"])


@D.kind("multi-step", 3, [("f(\\cos\\theta)", "\\pi < \\theta < 2\\pi", "-\\sin\\theta", "sin", 1), ("f(\\sin\\theta)", "\\frac{\\pi}{2} < \\theta < \\frac{3\\pi}{2}", "-\\cos\\theta", "cos", 1), ("f(f(\\cos\\theta))", "\\frac{\\pi}{2} < \\theta < \\pi", "-\\cos\\theta", "cos", 2)])
def _(e, iv, v, g, n):
    o = "cos" if g == "sin" else "sin"
    if n == 1:
        w = f"${e} = \\sqrt{{1 - \\{o}^2\\theta}} = \\sqrt{{\\{g}^2\\theta}} = |\\{g}\\theta|$"
    else:
        w = "$f(\\cos\\theta) = \\sqrt{\\sin^2\\theta} = \\sin\\theta$, $f(\\sin\\theta) = \\sqrt{\\cos^2\\theta} = |\\cos\\theta|$"
    tst = {"sin": Q(5, 4), "cos": Q(3, 4)}[g]
    ch_ = f"sqrt(1-{o}({S(tst)}*pi)**2)" if n == 1 else f"sqrt(1-(sqrt(1-cos({S(tst)}*pi)**2))**2)"
    third = {"sin": ("$1 - \\cos\\theta$", ar("$\\sqrt{1 - \\cos^2\\theta}$ нь $1 - \\cos\\theta$ биш.", "$\\sqrt{1 - \\cos^2\\theta}$ is not $1 - \\cos\\theta$.")), "cos": ("$1 - \\sin\\theta$", ar("$\\sqrt{1 - \\sin^2\\theta}$ нь $1 - \\sin\\theta$ биш.", "$\\sqrt{1 - \\sin^2\\theta}$ is not $1 - \\sin\\theta$."))}[g]
    return PT(f"$f(x) = \\sqrt{{1 - x^2}}$, ${iv}$. ${e}$ илэрхийллийг язгуургүйгээр, $\\sin\\theta$ эсвэл $\\cos\\theta$-аар бичээрэй.", f"$f(x) = \\sqrt{{1 - x^2}}$ and ${iv}$. Write ${e}$ without a root, in terms of $\\sin\\theta$ or $\\cos\\theta$.",
              f"${v}$", [(f"$\\{g}\\theta$", "sign", (f"Энэ завсарт $\\{g}\\theta$ сөрөг, харин язгуур сөрөг байж чадахгүй.", f"For these angles $\\{g}\\theta$ is negative, but a square root is never negative.")), third, (f"$\\{g}^2\\theta$", ar("Квадрат язгуур аваагүй байна.", "The square root was not taken.")), ],
              (f"{w}. ${iv}$ үед $\\{g}\\theta < 0$ тул хариу ${v}$.", f"{w}. For ${iv}$ we have $\\{g}\\theta < 0$, so the answer is ${v}$."),
              ("$\\sqrt{a^2} = |a|$. Модулийг нээхдээ мөчийн тэмдгийг хараарай.", "$\\sqrt{a^2} = |a|$. Use the sign in the quadrant to remove the modulus."), [f"Eq({ch_}, -{g}({S(tst)}*pi))", f"{g}({S(tst)}*pi) < 0"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Онцгой өнцгийн яг утга", "Exact values of special angles"),
          ("Тооны машингүйгээр яг утгыг бичээрэй. Хуваарьт язгуур бүү үлдээгээрэй.", "Give exact values without a calculator. Leave no root in a denominator."),
          ("Онцгой өнцгийн яг утгыг тойрог, налалт, зэрэг, логарифм, олон гишүүнтэд хэрэглэх.", "Use the exact values with circles, slopes, powers, logarithms and polynomials."),
          ("$\\sin\\frac{\\pi}{6} = \\frac{1}{2}$, $\\sin\\frac{\\pi}{4} = \\frac{\\sqrt{2}}{2}$, $\\sin\\frac{\\pi}{3} = \\frac{\\sqrt{3}}{2}$. Косинус эдгээрийг эсрэг дарааллаар авна. $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$.", "$\\sin\\frac{\\pi}{6} = \\frac{1}{2}$, $\\sin\\frac{\\pi}{4} = \\frac{\\sqrt{2}}{2}$, $\\sin\\frac{\\pi}{3} = \\frac{\\sqrt{3}}{2}$. Cosine takes them in the opposite order. $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$."))
E_.method = bi(E_.method)


@E_.kind("figure", 1, [(3, 1, 4, Q(2, 3), (-2, 8), (-4, 6)), (-1, 3, 4, Q(5, 6), (-6, 4), (-2, 8)), (3, -2, 2, Q(7, 4), (-1, 7), (-6, 2))])
def _(h, k, r, q, X, Y):
    x, y = h + r * co(q), k + r * si(q)
    px, py = float(x), float(y)
    fg = plane(x=X, y=Y, paths=[*ellipse(h, k, r, r), [(h, k), (px, py)]], points=[(h, k, "C"), (round(px, 4), round(py, 4), "P")])
    c2, s2 = co(q), si(q)
    return PT(f"Зурагт $C$ төвтэй тойрог өгөгджээ. $CP$ радиус $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг хэмжвэл ${pf(q)}$ өнцөгт байна. $P$ цэгийн яг координатыг олоорой.", f"The figure shows a circle with centre $C$. The radius $CP$ is at the angle ${pf(q)}$, measured anticlockwise from the positive direction of the $x$-axis. Find the exact coordinates of $P$.",
              pp(x, y), [(pp(r * c2, r * s2), ar("Төвийн координатыг нэмээгүй байна.", "The coordinates of the centre were not added.")), (pp(h + r * s2, k + r * c2), "swap-xy"), (pp(h + c2, k + s2), ar(f"Радиусаар үржүүлээгүй байна. Радиус нь ${r}$.", f"It was not multiplied by the radius, which is ${r}$.")), (pp(h - r * c2, k + r * s2), "sign")],
              (f"Төв $C({h},\\ {k})$, радиус ${r}$. $x = {h} + {r}\\cos{pf(q)} = {L(x)}$, $y = {k} + {r}\\sin{pf(q)} = {L(y)}$.", f"The centre is $C({h},\\ {k})$ and the radius is ${r}$. $x = {h} + {r}\\cos{pf(q)} = {L(x)}$, $y = {k} + {r}\\sin{pf(q)} = {L(y)}$."),
              ("Нэгж тойргийн цэгийг радиусаар сунгаж, дараа нь төв рүү шилжүүлээрэй.", "Stretch the point of the unit circle by the radius, then move it with the centre."), [f"Eq(simplify({h}+{r}*cos({S(q)}*pi)-({sp.sstr(x)})), 0)", f"Eq(simplify({k}+{r}*sin({S(q)}*pi)-({sp.sstr(y)})), 0)"], fg)


@E_.kind("multi-step", 2, [("\\log_2\\left(\\sin\\frac{\\pi}{6}\\right) + \\log_2\\left(\\cos\\frac{\\pi}{4}\\right)", Q(-3, 2), "\\log_2\\frac{1}{2} + \\log_2\\frac{\\sqrt{2}}{2} = -1 - \\frac{1}{2} = -\\frac{3}{2}", "log(sin(pi/6))/log(2)+log(cos(pi/4))/log(2)",
                            [(HALF, ar("Хоёр логарифмыг нэмэхийн оронд үржүүлжээ.", "The two logarithms were multiplied, not added.")), (-HALF, ar("$\\log_2\\frac{1}{2} = -1$ нэмэгдэхүүнийг тооцоогүй байна.", "The term $\\log_2\\frac{1}{2} = -1$ was left out.")), (Q(3, 2), "sign", ("$0$ ба $1$ хоёрын хоорондох тооны $2$ суурьтай логарифм сөрөг.", "The logarithm to base $2$ of a number between $0$ and $1$ is negative."))]),
                           ("\\log_3\\left(~\\frac{\\pi}{3}\\right) - \\log_3\\left(~\\frac{\\pi}{6}\\right)", Q(1), "\\log_3\\sqrt{3} - \\log_3\\frac{\\sqrt{3}}{3} = \\frac{1}{2} - \\left(-\\frac{1}{2}\\right) = 1", "log(tan(pi/3))/log(3)-log(tan(pi/6))/log(3)",
                            [(0, "sign", ("$\\log_3\\frac{\\sqrt{3}}{3}$ эерэг биш, сөрөг.", "$\\log_3\\frac{\\sqrt{3}}{3}$ is negative, not positive.")), (3, ar("Логарифмын доторх хоёр тооны ногдвор $3$. Түүний логарифмыг авах үлджээ.", "The quotient of the two numbers inside is $3$. Its logarithm still has to be taken.")), (-1, ar("Хасах дарааллыг сольжээ.", "The subtraction was done the wrong way round."))]),
                           ("\\log_4\\left(\\sin\\frac{\\pi}{6}\\right) + \\log_2\\left(\\cos\\frac{\\pi}{4}\\right)", Q(-1), "\\log_4\\frac{1}{2} + \\log_2\\frac{\\sqrt{2}}{2} = -\\frac{1}{2} - \\frac{1}{2} = -1", "log(sin(pi/6))/log(4)+log(cos(pi/4))/log(2)",
                            [(Q(-3, 2), ar("$\\log_4\\frac{1}{2}$-ийг $2$ суурьтай мэт бодож $-1$ гэжээ.", "$\\log_4\\frac{1}{2}$ was worked out as if the base were $2$, giving $-1$.")), (Q(1, 4), ar("Хоёр логарифмыг нэмэхийн оронд үржүүлжээ.", "The two logarithms were multiplied, not added.")), (0, "sign", ("Хоёр нэмэгдэхүүн хоёулаа сөрөг.", "Both terms are negative."))])])
def _(e, v, w, c, bad):
    return PT(f"${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$.", v, bad, (f"${w}$.", f"${w}$."),
              ("Эхлээд хаалт доторх яг утгыг суурийн зэрэг хэлбэрээр бичээрэй.", "First write each exact value inside the brackets as a power of the base."), [f"Eq(simplify(expand_log({c}, force=True)), {S(v)})"])


@E_.kind("reverse", 2, [("9^{\\cos\\theta} = \\frac{1}{3}", "9^{-\\frac{1}{2}}", "\\cos\\theta = -\\frac{1}{2}", (Q(2, 3), Q(4, 3)), "cos", 9, Q(1, 3), [((Q(1, 3), Q(5, 3)), "sign", ("Эдгээрт $\\cos\\theta = \\frac{1}{2}$, зэрэг нь $3$ болно.", "For these $\\cos\\theta = \\frac{1}{2}$, and the power is $3$.")), ((Q(5, 6), Q(7, 6)), "special-swap")]),
                        ("4^{\\sin\\theta} = 2", "4^{\\frac{1}{2}}", "\\sin\\theta = \\frac{1}{2}", (Q(1, 6), Q(5, 6)), "sin", 4, 2, [((Q(7, 6), Q(11, 6)), "sign", ("Эдгээрт $\\sin\\theta = -\\frac{1}{2}$, зэрэг нь $\\frac{1}{2}$ болно.", "For these $\\sin\\theta = -\\frac{1}{2}$, and the power is $\\frac{1}{2}$.")), ((Q(1, 3), Q(2, 3)), "special-swap")]),
                        ("25^{\\sin\\theta} = \\frac{1}{5}", "25^{-\\frac{1}{2}}", "\\sin\\theta = -\\frac{1}{2}", (Q(7, 6), Q(11, 6)), "sin", 25, Q(1, 5), [((Q(1, 6), Q(5, 6)), "sign", ("Эдгээрт $\\sin\\theta = \\frac{1}{2}$, зэрэг нь $5$ болно.", "For these $\\sin\\theta = \\frac{1}{2}$, and the power is $5$.")), ((Q(4, 3), Q(5, 3)), "special-swap")])])
def _(e, p, c, v, f, b, y, bad):
    rhs = e.split(" = ")[1]
    return PT(f"$0 \\le \\theta < 2\\pi$, ${e}$. $\\theta$ өнцгийн бүх утгыг радианаар олоорой.", f"$0 \\le \\theta < 2\\pi$ and ${e}$. Find all values of $\\theta$ in radians.",
              hp(v), [(m(v[0] * PI), "one-of-two"), *[(hp(w[0]), *w[1:]) for w in bad]],
              (f"${rhs} = {p}$ тул ${c}$. Нэгж тойргоос {hp(v)}.", f"Since ${rhs} = {p}$, ${c}$. The unit circle gives {hp(v)}."),
              (f"Баруун талыг ${b}$ суурьтай зэрэг болгон бичээрэй.", f"Write the right side as a power of ${b}$."), [f"Eq({b}**{f}({S(z)}*pi), {S(y)})" for z in v])


@E_.kind("multi-step", 2, [("2\\sin\\frac{\\pi}{3}", "2\\sin\\frac{4\\pi}{3}", r3, -r3, "x^2 - 3", [("x^2 + 3", "sign", ("Хоёр тэгийн үржвэр $-3$.", "The product of the two zeros is $-3$.")), ("x^2 - 1", "special-swap", ("$\\sin\\frac{\\pi}{3}$-ийг $\\frac{1}{2}$ гэж авчээ.", "$\\sin\\frac{\\pi}{3}$ was taken as $\\frac{1}{2}$.")), ("x^2 - 2\\sqrt{3}x + 3", "sign", ("$\\sin\\frac{4\\pi}{3}$ эерэг биш, сөрөг.", "$\\sin\\frac{4\\pi}{3}$ is negative, not positive."))]),
                           ("4\\cos\\frac{\\pi}{3}", "~\\frac{3\\pi}{4}", Q(2), Q(-1), "x^2 - x - 2", [("x^2 + x - 2", "sign", ("$x$-ийн коэффициент нь тэгүүдийн нийлбэрийн эсрэг тэмдэгтэй.", "The coefficient of $x$ is minus the sum of the zeros.")), ("x^2 - 3x + 2", "sign", ("$~\\frac{3\\pi}{4}$ нь $1$ биш, $-1$.", "$~\\frac{3\\pi}{4}$ is $-1$, not $1$.")), ("x^2 - x + 2", "sign", ("Сул гишүүн нь тэгүүдийн үржвэр: $2 \\cdot (-1) = -2$.", "The constant term is the product of the zeros: $2 \\cdot (-1) = -2$."))]),
                           ("1 + 2\\cos\\frac{\\pi}{4}", "1 + 2\\cos\\frac{3\\pi}{4}", 1 + r2, 1 - r2, "x^2 - 2x - 1", [("x^2 + 2x - 1", "sign", ("$x$-ийн коэффициент нь тэгүүдийн нийлбэрийн эсрэг тэмдэгтэй.", "The coefficient of $x$ is minus the sum of the zeros.")), ("x^2 - 2x + 1", ar("Тэгүүдийн үржвэр $1 - 2 = -1$.", "The product of the zeros is $1 - 2 = -1$.")), ("x^2 - 2", ar("Тэг бүрд $1$ нэмэгдсэнийг орхижээ.", "The $1$ added in each zero was left out."))])])
def _(a, b, x, y, v, bad):
    sm, pd = sp.simplify(x + y), sp.expand(x * y)
    return PT(f"$x^2 + bx + c$ квадрат гурван гишүүнтийн тэгүүд нь ${a}$ ба ${b}$. Энэ гурван гишүүнтийг $b$, $c$-гийн яг утгатай нь бичээрэй.", f"The zeros of the quadratic $x^2 + bx + c$ are ${a}$ and ${b}$. Write this quadratic with the exact values of $b$ and $c$.",
              f"${v}$", [(f"${w[0]}$", *w[1:]) for w in bad], (f"Тэгүүд нь ${L(x)}$ ба ${L(y)}$. Нийлбэр ${L(sm)}$, үржвэр ${L(pd)}$. $b$ нь нийлбэрийн эсрэг тоо, $c$ нь үржвэр: ${v}$.", f"The zeros are ${L(x)}$ and ${L(y)}$. Their sum is ${L(sm)}$ and their product ${L(pd)}$. $b$ is minus the sum and $c$ is the product: ${v}$."),
              ("Тэгүүдийн яг утгыг олоод Виетийн теоремыг хэрэглээрэй.", "Find the exact zeros, then use their sum and product."), [f"Eq(expand((x-({sp.sstr(x)}))*(x-({sp.sstr(y)})) - ({v.replace('^', '**').replace('2x', '2*x').replace('3x', '3*x')})), 0)"])


@E_.kind("figure", 2, [(Q(0), Q(1, 3)), (Q(1, 6), Q(1, 2)), (Q(1, 3), Q(7, 6))])
def _(a, b):
    xa, ya, xb, yb = co(a), si(a), co(b), si(b)
    v = sp.radsimp(sp.simplify((yb - ya) / (xb - xa)))
    A2, B2 = on(4, deg(a)), on(4, deg(b))
    dx, dy = B2[0] - A2[0], B2[1] - A2[1]
    n = math.hypot(dx, dy)
    ex = {"s": (A2[0] - dx / n * 1.3, A2[1] - dy / n * 1.3), "e": (B2[0] + dx / n * 1.3, B2[1] + dy / n * 1.3)}
    fg = circ({"A": deg(a), "B": deg(b)}, [seg("s", "e", color="blue")], show="AB", extra=ex)
    top, bot = sp.expand(yb - ya), sp.expand(xb - xa)
    bad = [(-v, "sign", ("Налалтын тэмдэг буруу. Шулуун зүүнээс баруун тийш өгсөж байна уу, уруудаж байна уу?", "The sign of the slope is wrong. From left to right, does the line go up or down?")), (sp.radsimp(1 / v), ar("$x$-ийн өөрчлөлтийг $y$-ийн өөрчлөлтөд хуваажээ.", "The change in $x$ was divided by the change in $y$.")), (sp.radsimp(-1 / v), ar("Энэ нь $AB$-д перпендикуляр шулууны налалт.", "That is the slope of a line perpendicular to $AB$.")), (sp.tan(a * PI), ar("Энэ нь $OA$ шулууны налалт.", "That is the slope of the line $OA$.")), (r3 / 3, ar("Энэ нь $OB$ шулууны налалт.", "That is the slope of the line $OB$."))]
    return PT(f"Нэгж тойрог дээрх $A$, $B$ цэгүүдийн өнцөг харгалзан ${pf(a)}$ ба ${pf(b)}$. $AB$ шулууны налалтыг олоорой. Хуваарьт язгуур бүү үлдээгээрэй.", f"The points $A$ and $B$ on the unit circle have the angles ${pf(a)}$ and ${pf(b)}$, in that order. Find the slope of the line $AB$. Leave no root in the denominator.",
              v, bad, (f"$A{pr(xa, ya)}$, $B{pr(xb, yb)}$. $y$-ийн өөрчлөлт ${L(top)}$, $x$-ийн өөрчлөлт ${L(bot)}$. Харьцаа нь ${L(v)}$.", f"$A{pr(xa, ya)}$, $B{pr(xb, yb)}$. The change in $y$ is ${L(top)}$ and the change in $x$ is ${L(bot)}$. Their ratio is ${L(v)}$."),
              ("Хоёр цэгийн яг координатыг бичээрэй.", "Write the exact coordinates of both points."), [f"Eq(simplify((sin({S(b)}*pi)-sin({S(a)}*pi)) - ({sp.sstr(v)})*(cos({S(b)}*pi)-cos({S(a)}*pi))), 0)"], fg)


@E_.kind("find-the-mistake", 2, [("\\sin\\frac{\\pi}{3} + \\cos\\frac{\\pi}{3}", 1, r3 / 2, HALF, [((1 + r3) / 2, na("Энэ нь хаалт доторх нийлбэр. Квадрат зэрэгт дэвшүүлэх үлджээ.", "That is the sum in the brackets. It still has to be squared."))]),
                                 ("\\sin\\frac{\\pi}{4} + \\cos\\frac{\\pi}{4}", 1, r2 / 2, r2 / 2, [(r2, na("Энэ нь хаалт доторх нийлбэр. Квадрат зэрэгт дэвшүүлэх үлджээ.", "That is the sum in the brackets. It still has to be squared."))]),
                                 ("\\cos\\frac{\\pi}{6} - \\sin\\frac{\\pi}{6}", -1, r3 / 2, HALF, [(1 + r3 / 2, "sign", ("Хаалтад хасах тэмдэг байгаа тул хоёр дахин авсан үржвэрийг хасна.", "There is a minus in the brackets, so the double product is subtracted."))])])
def _(e, s, x, y, more):
    v = 1 + s * 2 * x * y
    t = e.replace(" + ", "|").replace(" - ", "|").split("|")
    q = lambda z: z.replace("\\sin", "\\sin^2").replace("\\cos", "\\cos^2")
    op = "+" if s > 0 else "-"
    return PT(f"Энхжин $\\left({e}\\right)^2 = {q(t[0])} + {q(t[1])} = 1$ гэж бичжээ. Энэ буруу. $\\left({e}\\right)^2$ илэрхийллийн зөв утгыг олоорой.", f"Enkhjin wrote $\\left({e}\\right)^2 = {q(t[0])} + {q(t[1])} = 1$. This is wrong. Find the correct value of $\\left({e}\\right)^2$.",
              v, [(1, ar("Энэ нь Энхжингийн хариу. Хоёр дахин авсан үржвэрийг орхисон.", "That is Enkhjin's answer. The double product is missing.")), (1 + s * x * y, ar("Дундах үржвэрийг $2$-оор үржүүлээгүй байна.", "The product in the middle was not doubled.")), *more],
              (f"$(a {op} b)^2 = a^2 {op} 2ab + b^2$. Квадратуудын нийлбэр $1$, хоёр дахин авсан үржвэр $2 \\cdot {L(x)} \\cdot {L(y)} = {L(2*x*y)}$. Утга нь $1 {op} {L(2*x*y)}{f' = {L(v)}' if v.is_Rational else ''}$.", f"$(a {op} b)^2 = a^2 {op} 2ab + b^2$. The squares add up to $1$ and the double product is $2 \\cdot {L(x)} \\cdot {L(y)} = {L(2*x*y)}$. The value is $1 {op} {L(2*x*y)}{f' = {L(v)}' if v.is_Rational else ''}$."),
              ("Хоёр гишүүний нийлбэр эсвэл ялгаврын квадратын томьёог санаарай.", "Remember the formula for the square of a sum or a difference."), [f"Eq(expand(({sp.sstr(x)} + ({s})*{sp.sstr(y)})**2 - ({sp.sstr(v)})), 0)"])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Жишиг өнцөг ба мөч", "Reference angles and quadrants"),
          ("Хэмжээг жишиг өнцгөөс, тэмдгийг мөчөөс авна. Их ба сөрөг өнцгийг эхлээд бүтэн эргэлтээр багасгана.", "The size comes from the reference angle and the sign from the quadrant. Large and negative angles are first brought back by whole turns."),
          ("Дурын өнцгийг хурц жишиг өнцөг, мөчийн тэмдэг хоёроор илэрхийлэх.", "Describe any angle by an acute reference angle and the sign of its quadrant."),
          (f"$x$ тэнхлэг хүртэлх хурц өнцөг нь жишиг өнцөг: {QD[2]} мөчид $\\pi - \\theta$, {QD[3]} мөчид $\\theta - \\pi$, {QD[4]} мөчид $2\\pi - \\theta$.", f"The reference angle is the acute angle to the $x$-axis: $\\pi - \\theta$ in quadrant {QD[2]}, $\\theta - \\pi$ in quadrant {QD[3]}, $2\\pi - \\theta$ in quadrant {QD[4]}."))
REFS = {2: lambda t: 1 - t, 3: lambda t: t - 1, 4: lambda t: 2 - t}


def quad(q):
    return int((Q(q) % 2) * 2) + 1


@FF.kind("stripped-drill", 1, [("\\sin", "\\cos", "sin", Q(17, 5)), ("\\cos", "\\sin", "cos", Q(-9, 7)), ("~", "\\cos", "tan", Q(23, 8))])
def _(f, g, py, q):
    t = q % 2
    k = quad(q)
    b = REFS[k](t)
    yb = abs(t - (Q(1, 2) if k == 2 else Q(3, 2)))
    bq = pf(q) if q > 0 else f"\\left({pf(q)}\\right)"
    mv = f"{pf(q)} - 2\\pi = {pf(t)}" if q > 0 else f"{pf(q)} + 2\\pi = {pf(t)}"
    ref = {2: f"\\pi - {pf(t)}", 3: f"{pf(t)} - \\pi"}[k]
    nm = {"sin": ("синус", "sine"), "cos": ("косинус", "cosine"), "tan": ("тангенс", "tangent")}[py]
    return PT(f"${f}{bq}$ утгыг хурц өнцгийн {nm[0]}{'ээр' if py == 'tan' else 'аар'}, тэмдэгтэй нь бичээрэй. Утгыг бодох шаардлагагүй.", f"Write ${f}{bq}$ as the {nm[1]} of an acute angle, with its sign. Do not work out the value.",
              f"$-{f}{pf(b)}$", [(f"${f}{pf(b)}$", "sign"), (f"$-{f}{pf(yb)}$", ar("Жишиг өнцгийг $y$ тэнхлэгээс хэмжжээ.", "The reference angle was measured from the $y$-axis.")), (f"$-{g}{pf(b)}$", ar("Өнцөг ба тэмдэг зөв ч функцийг сольжээ. Жишиг өнцөгт функц хэвээр үлдэнэ.", "The angle and the sign are right, but the function was changed. With a reference angle the function stays the same."))],
              (f"${mv}$, энэ нь {QD[k]} мөч, {nm[0]} нь сөрөг. Жишиг өнцөг ${ref} = {pf(b)}$. Хариу $-{f}{pf(b)}$.", f"${mv}$, which is in quadrant {QD[k]}, where the {nm[1]} is negative. The reference angle is ${ref} = {pf(b)}$. The answer is $-{f}{pf(b)}$."),
              ("Эхлээд бүтэн эргэлт нэмж эсвэл хасаж, $0$ ба $2\\pi$ хоёрын хоорондох өнцөг болгоорой.", "First add or take away a whole turn to get an angle between $0$ and $2\\pi$."), [f"Eq(({S(q)} - ({S(t)}))/2, {int((q-t)/2)})", f"Abs(N({py}({S(q)}*pi) + {py}({S(b)}*pi))) < Rational(1, 10**9)"])


@FF.kind("figure", 1, [("Q", Q(5, 7), "R"), ("S", Q(17, 10), "Q"), ("R", Q(11, 9), "S")])
def _(g, q, w):
    k = quad(q)
    b = REFS[k](q)
    at = {"P": b, "Q": 1 - b, "R": 1 + b, "S": 2 - b}
    assert at[g] == q
    v = at[w]
    fg = circ({n: deg(z) for n, z in at.items()}, [polygon("P", "Q", "R", "S", color="accent"), seg("O", g)], show="PQRS")
    qd = {"P": 1, "Q": 2, "R": 3, "S": 4}
    ow = [n for n in "PQRS" if n not in (w, g)]
    form = {"Q": "\\pi - ", "R": "\\pi + ", "S": "2\\pi - "}[w]
    lat = {"Q": f"\\pi - {pf(q)}", "R": f"{pf(q)} - \\pi", "S": f"2\\pi - {pf(q)}"}[g]
    bad = [(at[n] * PI, ar(f"Энэ нь ${n}$ оройн өнцөг.", f"That is the angle of the vertex ${n}$.")) for n in ow]
    if (g, w) == ("S", "Q"):
        bad.append(((q - Q(1, 2)) * PI, ar("$\\frac{\\pi}{2}$ хасжээ. $Q$ нь $S$-ийн эсрэг талын орой, хоёрын өнцгийн зөрүү $\\pi$.", "$\\frac{\\pi}{2}$ was taken away. $Q$ is the vertex opposite to $S$, and their angles differ by $\\pi$.")))
    else:
        bad.append(((q + Q(1, 2)) * PI, ar("Хөрш орой руу очиход үргэлж $\\frac{\\pi}{2}$ нэмэгддэг гэж үзжээ. $PQRS$ квадрат биш.", "It was assumed that each next vertex is $\\frac{\\pi}{2}$ further. $PQRS$ is not a square.")))
    return PT(f"$PQRS$ тэгш өнцөгт нэгж тойрогт багтсан, талууд нь тэнхлэгүүдтэй параллель. ${g}$ оройн өнцөг ${pf(q)}$. ${w}$ оройн өнцгийг радианаар олоорой. Хариу $0$ ба $2\\pi$ хоёрын хооронд байна.", f"The rectangle $PQRS$ is inscribed in the unit circle with its sides parallel to the axes. The vertex ${g}$ has the angle ${pf(q)}$. Find the angle of the vertex ${w}$ in radians. The answer lies between $0$ and $2\\pi$.",
              v * PI, bad, (f"Дөрвөн оройн жишиг өнцөг ижил: ${lat} = {pf(b)}$. ${w}$ нь {QD[qd[w]]} мөчид тул өнцөг нь ${form}{pf(b)} = {pf(v)}$.", f"All four vertices have the same reference angle: ${lat} = {pf(b)}$. ${w}$ is in quadrant {QD[qd[w]]}, so its angle is ${form}{pf(b)} = {pf(v)}$."),
              (f"${g}$ оройн жишиг өнцгийг олоорой.", f"Find the reference angle of the vertex ${g}$."), [f"Abs(N(Abs(cos({S(q)}*pi)) - Abs(cos({S(v)}*pi)))) < Rational(1,10**9)", f"{S(Q(qd[w]-1, 2))} < {S(v)}", f"{S(v)} < {S(Q(qd[w], 2))}"], fg)


@FF.kind("find-the-mistake", 2, [("cos", Q(11, 3), 3, -1), ("sin", Q(13, 6), 1, -1), ("sin", Q(-7, 3), -3, -1)])
def _(f, q, k, _s):
    g = {"cos": sp.cos, "sin": sp.sin}[f]
    v, t = g(q * PI), q - k
    w = g(t * PI)
    assert w == -v
    n = "\\pi" if abs(k) == 1 else f"{abs(k)}\\pi"
    op = "-" if k > 0 else "+"
    r = q % 2
    bq = pf(q) if q > 0 else f"\\left({pf(q)}\\right)"
    fix = "2\\pi" if q > 0 else "4\\pi"
    oth = (sp.sin if f == "cos" else sp.cos)(q * PI)
    return PT(f"Тэмүүлэн $\\{f}{bq}$ утгыг олохдоо «${pf(q)} {op} {n} = {pf(t)}$, иймд утга нь $\\{f}{pf(t)} = {L(w)}$» гэж бичжээ. Энэ буруу. Зөв утгыг олоорой.", f"To find $\\{f}{bq}$ Temuulen wrote: “${pf(q)} {op} {n} = {pf(t)}$, so the value is $\\{f}{pf(t)} = {L(w)}$”. This is wrong. Find the correct value.",
              v, [(w, ar("Энэ нь Тэмүүлэний хариу. Тэр сондгой тооны хагас эргэлт хийжээ.", "That is Temuulen's answer. He used an odd number of half turns.")), (oth, "swap-xy"), (-oth, ar("Тэмдэг ч, функц ч солигджээ.", "Both the function and the sign were changed."))],
              (f"Цэг зөвхөн бүтэн эргэлт, өөрөөр хэлбэл $2\\pi$-ийн бүхэл үржвэрээр эргэхэд байрандаа ирнэ. ${pf(q)} {op} {fix} = {pf(q % 2)}$. $\\{f}{pf(r)} = {L(v)}$.", f"A point comes back to its place only after whole turns, that is, whole multiples of $2\\pi$. ${pf(q)} {op} {fix} = {pf(q % 2)}$. $\\{f}{pf(r)} = {L(v)}$."),
              (f"${n}$ радиан эргэхэд цэг байрандаа ирэх үү, эсрэг талд очих уу?", f"After a turn of ${n}$ radians, is the point back in its place or on the opposite side?"), [f"Eq({f}({S(q)}*pi), {sp.sstr(v)})", f"Eq({S(q)} {op} {2 if q > 0 else 4}, {S(r)})", f"Ne({f}({S(t)}*pi), {sp.sstr(v)})"])


_SC = {"1": ("\\frac{\\pi}{10}", "0.31", "0.95"), "2": ("\\frac{\\pi}{5}", "0.59", "0.81")}


@FF.kind("figure", 2, [("cos", Q(14, 5), "2", -1), ("sin", Q(31, 10), "1", -1), ("cos", Q(-11, 10), "1", -1)])
def _(f, q, row, sg_):
    t = q % 2
    k = quad(q)
    b = REFS[k](t)
    a, s, c = _SC[row]
    bq = pf(q) if q > 0 else f"\\left({pf(q)}\\right)"
    o = "2" if row == "1" else "1"
    x, y = (c, s) if f == "cos" else (s, c)
    z = _SC[o][2 if f == "cos" else 1]
    T = table(["$\\theta$", "$\\sin\\theta$", "$\\cos\\theta$"], [[f"${r_[0]}$", f"${r_[1]}$", f"${r_[2]}$"] for r_ in _SC.values()])
    mv = f"{pf(q)} - 2\\pi = {pf(t)}" if q > 0 else f"{pf(q)} + 2\\pi = {pf(t)}"
    py = {"cos": math.cos, "sin": math.sin}[f]
    assert abs(py(float(q) * math.pi) - sg_ * float(x)) < .005
    return PT(f"Хүснэгтэд хоёр өнцгийн синус, косинусыг зууны нарийвчлалтай өгөв.{T}Хүснэгтийг ашиглан $\\{f}{bq}$ утгыг аравтын бутархайгаар бичээрэй.", f"The table gives the sine and the cosine of two angles, rounded to two decimal places.{T}Use the table to write the value of $\\{f}{bq}$ as a decimal.",
              f"$-{x}$", [(f"${x}$", "sign"), (f"$-{y}$", ar("Хүснэгтийн нөгөө баганыг уншжээ.", "The value was read from the other column of the table.")), (f"$-{z}$", ar("Хүснэгтийн нөгөө мөрийг уншжээ. Жишиг өнцгөө шалгаарай.", "The value was read from the other row of the table. Check the reference angle."))],
              (f"${mv}$, энэ нь {QD[k]} мөч. Жишиг өнцөг ${pf(b)}$. {QD[k]} мөчид {'косинус' if f == 'cos' else 'синус'} сөрөг тул утга нь $-{x}$.", f"${mv}$, which is in quadrant {QD[k]}. The reference angle is ${pf(b)}$. In quadrant {QD[k]} the {'cosine' if f == 'cos' else 'sine'} is negative, so the value is $-{x}$."),
              ("Жишиг өнцөг нь хүснэгтэд байгаа.", "The reference angle is in the table."), [f"Abs(N({f}({S(q)}*pi)) + Rational('{x}')) < Rational(1,200)"])


@FF.kind("explain", 2, [("$\\theta$ өнцгийн цэг тэнхлэг дээр оршихгүй бол $\\theta$ ба $\\theta + \\pi$ өнцгийн жишиг өнцгүүд тэнцүү.", "If the point of $\\theta$ is not on an axis, then $\\theta$ and $\\theta + \\pi$ have equal reference angles.", 0, ("$\\theta$ ба $\\theta + \\pi$ өнцгийн цацрагууд нэг шулуун дээр байгааг анзаараарай.", "Notice that the rays of $\\theta$ and $\\theta + \\pi$ lie on one straight line."),
                         "Хоёр цацраг нэг шулуун үүсгэнэ. Нэг шулуун $x$ тэнхлэгтэй нэг л хурц өнцөг үүсгэх тул жишиг өнцгүүд үргэлж тэнцүү.", "The two rays make one straight line. One line makes one acute angle with the $x$-axis, so the reference angles are always equal.", ["Eq(cos(pi/5+pi)**2, cos(pi/5)**2)", "Eq(cos(5*pi/7+pi)**2, cos(5*pi/7)**2)"]),
                        ("Хоёр өнцгийн жишиг өнцөг тэнцүү бол тэдгээрийн синус тэнцүү.", "If two angles have equal reference angles, then their sines are equal.", 1, ("$\\frac{\\pi}{6}$ өнцгийг эхлээд $\\frac{5\\pi}{6}$-тай, дараа нь $\\frac{7\\pi}{6}$-тай жишээрэй.", "Compare $\\frac{\\pi}{6}$ first with $\\frac{5\\pi}{6}$ and then with $\\frac{7\\pi}{6}$."),
                         "$\\frac{\\pi}{6}$ ба $\\frac{5\\pi}{6}$ өнцгийн синус тэнцүү. $\\frac{\\pi}{6}$ ба $\\frac{7\\pi}{6}$ ч ижил жишиг өнцөгтэй боловч синус нь $\\frac{1}{2}$ ба $-\\frac{1}{2}$.", "The sines of $\\frac{\\pi}{6}$ and $\\frac{5\\pi}{6}$ are equal. $\\frac{\\pi}{6}$ and $\\frac{7\\pi}{6}$ have the same reference angle too, but their sines are $\\frac{1}{2}$ and $-\\frac{1}{2}$.", ["Eq(sin(pi/6), sin(5*pi/6))", "Ne(sin(pi/6), sin(7*pi/6))"]),
                        ("Мохоо өнцгийн жишиг өнцөг нь тэр өнцгөөсөө их.", "The reference angle of an obtuse angle is greater than the angle itself.", 2, ("Жишиг өнцөг хурц байдаг. Мохоо өнцөгтэй жишээрэй.", "A reference angle is acute. Compare it with an obtuse angle."),
                         "Жишиг өнцөг $\\frac{\\pi}{2}$-оос бага, мохоо өнцөг $\\frac{\\pi}{2}$-оос их. Тиймээс жишиг өнцөг хэзээ ч их байж чадахгүй.", "A reference angle is less than $\\frac{\\pi}{2}$ and an obtuse angle is greater than $\\frac{\\pi}{2}$. So the reference angle can never be the greater one.", ["pi - 3*pi/5 < 3*pi/5", "pi - 99*pi/100 < 99*pi/100"])])
def _(mn, en, k, fb, wm, we, c):
    return often(mn, en, k, fb, (wm, we), ("Мөч тус бүрээс нэг өнцөг авч зураад шалгаарай.", "Draw one angle in each quadrant and test it."), c)


@FF.kind("compare", 3, [("\\cos", "cos", Q(1, 5), 1, -2, 3), ("\\sin", "sin", Q(1, 7), -1, 0, 7), ("~", "tan", Q(2, 9), -1, -3, 4)])
def _(f, py, b, s, lo, hi):
    pos = {"cos": (1, 4), "sin": (1, 2), "tan": (1, 3)}[py]
    qs = pos if s > 0 else tuple(k for k in (1, 2, 3, 4) if k not in pos)
    base = {1: b, 2: 1 - b, 3: 1 + b, 4: 2 - b}
    lst = {k: sorted(base[k] + 2 * j for j in range(-4, 6) if lo < base[k] + 2 * j < hi) for k in qs}
    v = sum(map(len, lst.values()))
    al = sum(1 for k in base for j in range(-4, 6) if lo < base[k] + 2 * j < hi)
    lim = lambda z: "0" if z == 0 else pf(z)
    n1, n2 = len(lst[qs[0]]), len(lst[qs[1]])
    sg_ = ">" if s > 0 else "<"
    return PT(f"${lim(lo)} < \\theta < {lim(hi)}$. Жишиг өнцөг нь ${pf(b)}$, ${f}\\theta {sg_} 0$ байх хэдэн $\\theta$ өнцөг байна вэ?", f"${lim(lo)} < \\theta < {lim(hi)}$. How many angles $\\theta$ have the reference angle ${pf(b)}$ and ${f}\\theta {sg_} 0$?",
              v, [(2, ar("Зөвхөн нэг бүтэн эргэлтийг тооцжээ.", "Only one whole turn was counted.")), (al, ar(f"${f}\\theta$-ийн тэмдгийн нөхцөлийг ашиглаагүй байна.", f"The condition on the sign of ${f}\\theta$ was not used.")), (v - 1, ar("Нэг өнцөг дутуу. Завсрын хоёр захыг шалгаарай.", "One angle is missing. Check both ends of the interval.")), (v + 1, ar("Нэг өнцөг илүү. Завсрын хоёр захыг шалгаарай.", "There is one angle too many. Check both ends of the interval."))],
              (f"Нөхцөл {QD[qs[0]]} ба {QD[qs[1]]} мөчид биелнэ. {QD[qs[0]]} мөчид: {hp(lst[qs[0]])}. {QD[qs[1]]} мөчид: {hp(lst[qs[1]])}. Нийт ${n1} + {n2} = {v}$.", f"The condition holds in quadrants {QD[qs[0]]} and {QD[qs[1]]}. In quadrant {QD[qs[0]]}: {hp(lst[qs[0]])}. In quadrant {QD[qs[1]]}: {hp(lst[qs[1]])}. Altogether ${n1} + {n2} = {v}$."),
              ("Нэг эргэлт дэх хоёр өнцгийг олоод, $2\\pi$ нэмж, хасаж завсарт орохыг нь тоолоорой.", "Find the two angles in one turn, then add and subtract $2\\pi$ and count those in the interval."), [f"{'' if s > 0 else '-'}{py}({S(z)}*pi) > 0" for k in qs for z in lst[k]] + [f"Eq({n1}+{n2}, {v})"])


@FF.kind("reverse", 3, [(5,), (7,), (9,)])
def _(n):
    v = [Q(n, n + 1), Q(n, n - 1), Q(2 * n, n + 1)]
    r = [Q(1, n + 1), Q(1, n - 1), Q(2, n + 1)]
    assert all(x == n * y and REFS[quad(x)](x) == y and y < Q(1, 2) for x, y in zip(v, r))
    return PT(f"$0 < \\theta < 2\\pi$ ба $\\theta$ өнцөг өөрийн жишиг өнцгөөс ${n}$ дахин их. $\\theta$ өнцгийн бүх гурван утгыг радианаар олоорой.", f"$0 < \\theta < 2\\pi$, and the angle $\\theta$ is ${n}$ times its reference angle. Find all three values of $\\theta$ in radians.",
              hp(v), [(hp(r), na("Эдгээр нь жишиг өнцгүүд.", "Those are the reference angles.")), (hp(v[:1] + v[2:]), ar(f"{QD[3]} мөчийг орхижээ.", f"Quadrant {QD[3]} was left out.")), (hp(v[:2]), ar(f"{QD[4]} мөчийг орхижээ.", f"Quadrant {QD[4]} was left out."))],
              (f"Жишиг өнцгийг $\\alpha$ гэе, $\\theta = {n}\\alpha$. {QD[2]} мөчид $\\pi - \\alpha = {n}\\alpha$, $\\alpha = {pf(r[0])}$. {QD[3]} мөчид $\\pi + \\alpha = {n}\\alpha$, $\\alpha = {pf(r[1])}$. {QD[4]} мөчид $2\\pi - \\alpha = {n}\\alpha$, $\\alpha = {pf(r[2])}$. Өнцгүүд нь {hp(v)}.", f"Call the reference angle $\\alpha$, so $\\theta = {n}\\alpha$. Quadrant {QD[2]}: $\\pi - \\alpha = {n}\\alpha$, $\\alpha = {pf(r[0])}$. Quadrant {QD[3]}: $\\pi + \\alpha = {n}\\alpha$, $\\alpha = {pf(r[1])}$. Quadrant {QD[4]}: $2\\pi - \\alpha = {n}\\alpha$, $\\alpha = {pf(r[2])}$. The angles are {hp(v)}."),
              ("Жишиг өнцгийг $\\alpha$ гээд мөч бүрд $\\theta$-г $\\alpha$-аар бичээрэй.", "Call the reference angle $\\alpha$ and write $\\theta$ in terms of $\\alpha$ in each quadrant."), [f"Eq({S(v[0])}, {n}*(1-{S(v[0])}))", f"Eq({S(v[1])}, {n}*({S(v[1])}-1))", f"Eq({S(v[2])}, {n}*(2-{S(v[2])}))"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Косинус ба синус функц болох нь", "Cosine and sine as functions"),
         ("$\\cos\\theta$ ба $\\sin\\theta$-г өнцгийн функц гэж үзэж, хариуг тойргоос уншаарай.", "Treat $\\cos\\theta$ and $\\sin\\theta$ as functions of the angle and read the answers from the circle."),
         ("Тодорхойлогдох муж, утгын муж, тэгш ба сондгой чанар, давхар функцийг нэгж тойргоор тайлбарлах.", "Explain domain, range, even and odd symmetry and composition with the unit circle."),
         ("$\\cos(-\\theta) = \\cos\\theta$, $\\sin(-\\theta) = -\\sin\\theta$. Утгын муж нь $-1 \\le \\cos\\theta \\le 1$, $-1 \\le \\sin\\theta \\le 1$.", "$\\cos(-\\theta) = \\cos\\theta$, $\\sin(-\\theta) = -\\sin\\theta$. The ranges are $-1 \\le \\cos\\theta \\le 1$ and $-1 \\le \\sin\\theta \\le 1$."))


@G.kind("figure", 1, [("sin", Q(1, 6), Q(3, 4), HALF, Q(1)), ("cos", Q(2, 3), Q(7, 4), Q(-1), r2 / 2), ("sin", Q(2, 3), Q(5, 3), Q(-1), r3 / 2)])
def _(f, a, b, lo, hi):
    fn = {"sin": sp.sin, "cos": sp.cos}[f]
    o = "cos" if f == "sin" else "sin"
    e1, e2 = sorted((fn(a * PI), fn(b * PI)), key=float)
    ofn = {"sin": sp.cos, "cos": sp.sin}[f]
    ts = [a, b] + [z for z in (Q(1, 2), Q(1), Q(3, 2)) if a < z < b]
    ol, oh = min((ofn(z * PI) for z in ts), key=float), max((ofn(z * PI) for z in ts), key=float)
    vals = [float(fn(a * PI + (b - a) * PI * i / 60)) for i in range(61)]
    assert abs(min(vals) - float(lo)) < .01 and abs(max(vals) - float(hi)) < .01
    fg = circ({"A": deg(a), "B": deg(b)}, [arc("O", 4, deg(a), deg(b), color="accent")], show="AB")
    fg["geo"]["objects"] = [({**z, "color": "#c5cad3"} if z["kind"] == "circle" else z) for z in fg["geo"]["objects"]]
    v = f"\\{f}\\theta"
    ext = ("зүүн", "leftmost") if f == "cos" else ("доод", "lowest") if lo == -1 else ("дээд", "highest")
    crit = {("sin", 0): ("$(0,\\ 1)$ цэгийг", "$(0,\\ 1)$"), ("cos", 0): ("$(-1,\\ 0)$ цэгийг", "$(-1,\\ 0)$"), ("sin", 1): ("$(0,\\ -1)$ цэгийг", "$(0,\\ -1)$")}[(f, int(lo == -1 and f == "sin"))]
    return PT(f"Зурагт $A$-аас $B$ хүртэл өнгөөр ялгасан нум дээр ${pf(a)} \\le \\theta \\le {pf(b)}$. Энэ нум дээр ${v}$ функцийн авах бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. Яг утга ашиглаарай.", f"On the coloured arc from $A$ to $B$ in the figure ${pf(a)} \\le \\theta \\le {pf(b)}$. Write all the values that ${v}$ takes on this arc as a double inequality. Use exact values.",
              dbl(lo, v, hi), [(dbl(e1, v, e2), ar(f"Зөвхөн нумын хоёр захыг харжээ. Нум тойргийн хамгийн {ext[0]} цэгийг дайрна.", f"Only the ends of the arc were used. The arc passes through the {ext[1]} point of the circle.")), (dbl(ol, v, oh), "swap-xy", (f"Энэ нь $\\{o}\\theta$ функцийн утгууд.", f"Those are the values of $\\{o}\\theta$.")), (dbl(-1, v, 1), ar("Энэ нь бүтэн тойргийн утгын муж.", "That is the range for the whole circle."))],
              (f"Нум {crit[0]} дайрна. Захын утгууд $\\{f}{pf(a)} = {L(fn(a*PI))}$, $\\{f}{pf(b)} = {L(fn(b*PI))}$. Иймд {dbl(lo, v, hi)}.", f"The arc passes through {crit[1]}. The end values are $\\{f}{pf(a)} = {L(fn(a*PI))}$ and $\\{f}{pf(b)} = {L(fn(b*PI))}$. So {dbl(lo, v, hi)}."),
              ("Нумын хамгийн " + ("дээд ба доод" if f == "sin" else "зүүн ба баруун") + " цэгийг олоорой.", "Find the " + ("highest and the lowest" if f == "sin" else "leftmost and the rightmost") + " point of the arc."),
              [f"Eq(Min({', '.join(sp.sstr(fn(z*PI)) for z in ts)}), {sp.sstr(lo)})", f"Eq(Max({', '.join(sp.sstr(fn(z*PI)) for z in ts)}), {sp.sstr(hi)})"], fg)


@G.kind("figure", 2, [("cos", "0.3", (-1, 1), (2, 3)), ("sin", "0.3", (1, 1), (3, 4)), ("tan", "2", (1, 1), (2, 4))])
def _(f, k, _p, qs):
    F_ = {"cos": "\\cos", "sin": "\\sin", "tan": "~"}[f]
    al = {"cos": math.acos(.3), "sin": math.asin(.3), "tan": math.atan(2)}[f]
    form = {1: "\\alpha", 2: "\\pi - \\alpha", 3: "\\pi + \\alpha", 4: "2\\pi - \\alpha"}
    val = {1: al, 2: math.pi - al, 3: math.pi + al, 4: 2 * math.pi - al}
    pf_ = {"cos": math.cos, "sin": math.sin, "tan": math.tan}[f]
    assert all(abs(pf_(val[q]) + float(k)) < 1e-9 for q in qs)
    J = lambda s: ", ".join(f"${form[q]}$" for q in s)
    fg = circ({"P": math.degrees(al), "A": 0}, [seg("O", "P"), ang("O", "A", "P", "α", radius=1)], show="PO")
    rest = [q for q in (1, 2, 3, 4) if q not in qs]
    other = [(rest, "sign", (f"Эдгээр өнцөгт ${F_}\\theta = {k}$, эерэг.", f"For these angles ${F_}\\theta = {k}$, which is positive.")), ((qs[0],), "one-of-two")]
    mixed = [q for q in [(2, 4), (3, 4), (2, 3)] if tuple(q) != tuple(qs)][0]
    other.append((mixed, "sign", ("Энэ хоёр өнцгийн нэгд нь тэмдэг тохирохгүй.", "For one of these two angles the sign does not fit.")))
    chk = {"cos": "acos(Rational(3,10))", "sin": "asin(Rational(3,10))", "tan": "atan(2)"}[f]
    fx = {1: "{}", 2: "pi-{}", 3: "pi+{}", 4: "2*pi-{}"}
    return PT(f"$\\alpha$ нь ${F_}\\alpha = {k}$ байх хурц өнцөг. $0 \\le \\theta < 2\\pi$ үед ${F_}\\theta = -{k}$ байх бүх $\\theta$ өнцгийг $\\alpha$ ба $\\pi$-ээр илэрхийлээрэй. Зурагт зөвхөн $\\alpha$ өнцгийг үзүүлэв.", f"$\\alpha$ is the acute angle with ${F_}\\alpha = {k}$. Write all angles $\\theta$, $0 \\le \\theta < 2\\pi$, with ${F_}\\theta = -{k}$ in terms of $\\alpha$ and $\\pi$. The figure shows only the angle $\\alpha$.",
              J(qs), [(J(s), *r_) for s, *r_ in other], (f"Жишиг өнцөг нь $\\alpha$. ${F_}\\theta < 0$ байх мөчүүд: {QD[qs[0]]} ба {QD[qs[1]]}. Иймд {J(qs)}.", f"The reference angle is $\\alpha$. ${F_}\\theta < 0$ in quadrants {QD[qs[0]]} and {QD[qs[1]]}. So the angles are {J(qs)}."),
              ("Жишиг өнцөг нь $\\alpha$ байх дөрвөн өнцгийг мөч бүрд бичээрэй.", "Write the angle with reference angle $\\alpha$ in each quadrant."), [f"Abs(N({f}({fx[q].format(chk)})) + Rational('{k}')) < Rational(1,10**9)" for q in qs], fg)


@G.kind("multi-step", 2, [("\\sqrt{2\\sin x - 1}", "0 \\le x \\le 2\\pi", "2\\sin x - 1 \\ge 0", "\\sin x \\ge \\frac{1}{2}", (Q(1, 6), Q(5, 6)), "\\le", "sin", 1, [((Q(1, 3), Q(2, 3)), "\\le", "special-swap"), ((Q(0), Q(1)), "\\le", ar("Зөвхөн $\\sin x \\ge 0$ нөхцөлийг ашиглажээ.", "Only the condition $\\sin x \\ge 0$ was used.")), ((Q(1, 6), Q(5, 6)), "<", ar("$0$-ээс квадрат язгуур авч болно, захын утгууд орно.", "The square root of $0$ exists, so the ends belong to the domain."))]),
                          ("\\log_2(\\cos x)", "-\\pi \\le x \\le \\pi", "\\cos x > 0", "\\cos x > 0", (Q(-1, 2), Q(1, 2)), "<", "cos", 0, [((Q(-1, 2), Q(1, 2)), "\\le", ar("$0$-ийн логарифм байхгүй тул захын утгууд орохгүй.", "$0$ has no logarithm, so the ends do not belong to the domain.")), ((Q(0), Q(1)), "<", "swap-xy", ("Энэ завсарт эерэг нь синус.", "It is the sine that is positive there.")), ((Q(-1), Q(1)), "<", ar("$\\frac{\\pi}{2} < x < \\pi$ үед $\\cos x$ сөрөг.", "For $\\frac{\\pi}{2} < x < \\pi$ the cosine is negative."))]),
                          ("\\sqrt{\\log_2(-2\\cos x)}", "0 \\le x \\le 2\\pi", "\\log_2(-2\\cos x) \\ge 0", "\\cos x \\le -\\frac{1}{2}", (Q(2, 3), Q(4, 3)), "\\le", "cos", -1, [((Q(1, 2), Q(3, 2)), "<", ar("Зөвхөн логарифмын $-2\\cos x > 0$ нөхцөлийг ашиглажээ. Язгуур доторх тоо ч сөрөг биш байх ёстой.", "This uses only the condition of the logarithm, $-2\\cos x > 0$. The number under the root must not be negative either.")), ((Q(5, 6), Q(7, 6)), "\\le", "special-swap"), ((Q(2, 3), Q(4, 3)), "<", ar("$\\log_2 1 = 0$ бөгөөд $0$-ээс язгуур авч болно. Захын утгууд орно.", "$\\log_2 1 = 0$, and the root of $0$ exists. The ends belong to the domain."))])])
def _(e, iv, c1, c2, v, s, f, k, bad):
    D2 = lambda w, t: f"${'0' if w[0] == 0 else pf(w[0])} {t} x {t} {pf(w[1])}$"
    lo, hi = (Q(-1), Q(1)) if iv.startswith("-") else (Q(0), Q(2))
    F_ = {"sin": math.sin, "cos": math.cos}[f]
    ok = {"\\sqrt{2\\sin x - 1}": lambda x: 2 * math.sin(x) >= 1, "\\log_2(\\cos x)": lambda x: math.cos(x) > 0, "\\sqrt{\\log_2(-2\\cos x)}": lambda x: -2 * math.cos(x) >= 1}[e]
    for i in range(1, 400):
        x = float(lo) + float(hi - lo) * i / 400 + 1e-4
        assert ok(x * math.pi) == (float(v[0]) < x < float(v[1])), x
    one = (f"${c1}$, эндээс ", f"${c1}$, that is, ") if c1 != c2 else ("", "")
    sy = {"\\sqrt{2\\sin x - 1}": [f"Eq(2*sin({S(z)}*pi)-1, 0)" for z in v] + ["2*sin(pi/2)-1 > 0", "2*sin(pi/12)-1 < 0"], "\\log_2(\\cos x)": [f"Eq(cos({S(z)}*pi), 0)" for z in v] + ["cos(0) > 0", "cos(3*pi/4) < 0"], "\\sqrt{\\log_2(-2\\cos x)}": [f"Eq(-2*cos({S(z)}*pi), 1)" for z in v] + ["-2*cos(pi) > 1", "-2*cos(7*pi/12) < 1"]}[e]
    return PT(f"${iv}$ үед $y = {e}$ функцийн тодорхойлогдох мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"Find the domain of $y = {e}$ within ${iv}$ and write it as a double inequality.",
              D2(v, s), [(D2(w[0], w[1]), *w[2:]) for w in bad], (f"Нөхцөл: {one[0]}${c2}$. Нэгж тойргоос {D2(v, s)}.", f"The condition is {one[1]}${c2}$. On the unit circle this gives {D2(v, s)}."),
              ("Язгуур ба логарифм ямар үед тодорхойлогдох вэ? Нөхцөлөө тойрог дээр будаарай.", "When do a root and a logarithm exist? Colour the condition on the circle."), sy)


@G.kind("multi-step", 2, [("kx^2\\sin x + \\cos x", "cos", "kx^2\\sin x", "сондгой", "odd", Q(6, 5), Q(-4, 5)), ("kx^2 + \\sin x", "sin", "kx^2", "тэгш", "even", Q(5), Q(22, 5)), ("kx^4\\cos x + \\sin x", "sin", "kx^4\\cos x", "тэгш", "even", Q(-2), Q(-4, 5))])
def _(e, f, g, kd, ke, a, b):
    ev = f == "cos"
    v = (a + b) / 2 if ev else (a - b) / 2
    o = (a - b) / 2 if ev else (a + b) / 2
    assert abs(v) < 1
    op, n1, n2 = ("+", "Нэмбэл", "Adding") if ev else ("-", "Хасвал", "Subtracting")
    d = lambda z: dec(z)
    sb = f"{d(a)} {op} {'(' + d(b) + ')' if b < 0 else d(b)}"
    return PT(f"$f(x) = {e}$, $k$ нь тогтмол тоо. $f(a) = {d(a)}$, $f(-a) = {d(b)}$ бол $\\{f} a$ утгыг олоорой. Аравтын бутархайгаар бичээрэй.", f"$f(x) = {e}$, where $k$ is a constant. $f(a) = {d(a)}$ and $f(-a) = {d(b)}$. Find $\\{f} a$ as a decimal.",
              f"${d(v)}$", [(f"${d(o)}$", ar(f"Энэ нь ${g}$ нэмэгдэхүүний $x = a$ үеийн утга.", f"That is the value of the term ${g}$ at $x = a$.")), (f"${d(2*v)}$", ar("$2$-т хуваах үлджээ.", "It still has to be divided by $2$.")), (f"${d(-v)}$", "sign", ("Аль функцийн тэмдэг $-a$ дээр өөрчлөгддөгийг дахин шалгаарай.", "Check once more what changes its sign at $-a$."))],
              (f"${g}$ нь {kd}, $\\{f} x$ нь {'тэгш' if ev else 'сондгой'} функц. {n1} $f(a) {op} f(-a) = 2\\{f} a$. ${sb} = {d(2*v)}$, эндээс $\\{f} a = {d(v)}$.", f"${g}$ is {ke} and $\\{f} x$ is {'even' if ev else 'odd'}. {n2} gives $f(a) {op} f(-a) = 2\\{f} a$. ${sb} = {d(2*v)}$, so $\\{f} a = {d(v)}$."),
              ("$f(-a)$-г бичээд гишүүн бүрийн тэмдгийг $f(a)$-тай жишээрэй.", "Write out $f(-a)$ and compare the sign of each term with $f(a)$."), [f"Eq({S(v)} + {S(o)}, {S(a)})", f"Eq({'' if ev else '-'}({S(v)}) {'-' if ev else '+'} ({S(o)}), {S(b)})", f"Abs({S(v)}) < 1"])


@G.kind("figure", 3, [("(0,\\ 1)", 1, lambda t: 5 * t * (6 - t) / 9, 6, (0, 6), 3, "$1$ ба $5$", "$1$ and $5$", "$1$ утгыг хоёр удаа, $5$ утгыг нэг удаа (оройд)", "the value $1$ twice and the value $5$ once (at the top)",
                       [(2, ar("Зөвхөн эхний эргэлтийн өнцгийг авчээ. Дараагийн эргэлтэд ч цэг тэнд очно.", "Only the angle of the first turn was used. In the next turn the point is there again.")), (4, ar("График $5$ утгыг зөвхөн оройдоо, нэг л удаа авна.", "The graph takes the value $5$ only once, at its top.")), (1, ar("Буцах замдаа цэг дахин өнгөрнө.", "The point passes again on its way back."))]),
                      ("(-1,\\ 0)", 2, lambda t: 7 - 9 * t * (8 - t) / 16, 8, (-2, 7), 5, "$-2$, $2$, $6$", "$-2$, $2$, $6$", "$6$ ба $2$ утгыг тус бүр хоёр удаа, $-2$ утгыг нэг удаа (хамгийн доод цэгт)", "the values $6$ and $2$ twice each and the value $-2$ once (at its lowest point)",
                       [(4, ar("Нэг удаагийг орхижээ. График хамгийн доод цэгтээ $-2$ утгыг авна.", "One moment is missing. At its lowest point the graph takes the value $-2$.")), (6, ar("График $-2$ утгыг зөвхөн хамгийн доод цэгтээ, нэг л удаа авна.", "The graph takes the value $-2$ only once, at its lowest point.")), (2, ar("Зөвхөн $2$ утгыг авч үзжээ. Бүтэн эргэлтээр зөрөх өнцгүүдэд ч цэг тэнд байна.", "Only the value $2$ was used. The point is there at angles a whole turn away too."))]),
                      ("(0,\\ -1)", 3, lambda t: 6 - (t - 4) ** 2 / 2, 8, (-2, 6), 4, "$-1$ ба $3$", "$-1$ and $3$", "$3$ утгыг хоёр удаа, $-1$ утгыг хоёр удаа", "the value $3$ twice and the value $-1$ twice",
                       [(2, ar("Зөвхөн $3$ утгыг авч үзжээ. Сөрөг өнцөгт ч цэг тэнд очно.", "Only the value $3$ was used. The point is there at a negative angle too.")), (3, ar("Нэг удаагийг орхижээ. График хоёр утгыг тус бүр хоёр удаа авна.", "One moment is missing. The graph takes each of the two values twice.")), (1, ar("Буцах замдаа цэг дахин өнгөрнө.", "The point passes again on its way back."))])])
def _(pt, base, f, T, Y, v, lm, le, wm, we, bad):
    N, hits = 20000, set()
    for i in range(N + 1):
        t = T * i / N
        for lev in range(base - 8, base + 9, 4):
            if abs(f(t) - lev) < 2e-3:
                hits.add((lev, round(t, 1)))
    groups = {}
    for lev, t in sorted(hits):
        g_ = groups.setdefault(lev, [])
        if not g_ or t - g_[-1][-1] > .35:
            g_.append([t])
        else:
            g_[-1].append(t)
    assert sum(map(len, groups.values())) == v, groups
    fg = plane(x=(0, 8), y=Y, paths=curve(f, (0, T), Y, 100), xLabel="t", yLabel="θ")
    return PT(f"$P$ цэг нэгж тойргоор нааш цааш хөдөлнө. Зурагт түүний $\\theta$ өнцгийг $0 \\le t \\le {T}$ секундэд үзүүлэв. Босоо тэнхлэгийн $1$ нэгж нь $\\frac{{\\pi}}{{2}}$ радиан. Энэ хугацаанд $P$ цэг ${pt}$ цэг дээр хэдэн удаа байх вэ?", f"The point $P$ moves to and fro along the unit circle. The figure shows its angle $\\theta$ for $0 \\le t \\le {T}$ seconds. One unit ($1$) on the vertical axis is $\\frac{{\\pi}}{{2}}$ radians. At how many moments in this time is $P$ at the point ${pt}$?",
              v, bad, (f"Бүтэн эргэлт нь $4$ нэгж. ${pt}$ цэгт графикийн {lm} утга харгалзана. График {wm} авна. Нийт ${v}$.", f"A whole turn is $4$ units. On this graph the point ${pt}$ belongs to the values {le}. The graph takes {we}. Altogether ${v}$."),
              ("Энэ цэгийн өнцөг хэдэн нэгж вэ? Бүтэн эргэлт нэмэхэд, хасахад хэд болох вэ?", "How many units is the angle of this point? And after adding or taking away a whole turn?"),
              {1: ["Eq(5*1, 5)", "Eq(Rational(5,9)*3*3, 5)", "Eq(cos(5*pi/2), 0)", "Eq(sin(5*pi/2), 1)"], 2: ["Eq(7-Rational(9,16)*16, -2)", "Eq(cos(2*pi/2), -1)", "Eq(cos(6*pi/2), -1)", "Eq(cos(-2*pi/2), -1)"], 3: ["Eq(sin(3*pi/2), -1)", "Eq(sin(-pi/2), -1)", "6-Rational(16,2) < -1"]}[base], fg)


@G.kind("compare", 3, [("\\cos x = x^2 + 1", 1, "$x^2 + 1 \\ge 1$ ба $\\cos x \\le 1$. Тэнцэхийн тулд хоёулаа $1$ байх ёстой. Энэ нь зөвхөн $x = 0$ үед биелнэ.", "$x^2 + 1 \\ge 1$ and $\\cos x \\le 1$. For equality both must be $1$, which happens only at $x = 0$.", ["Eq(cos(0), 0**2 + 1)", "cos(Rational(1,2)) < Rational(1,4)+1"],
                        [(0, ar("$x = 0$-ийг орлуулж шалгаарай.", "Try $x = 0$.")), (2, ar("$x^2 + 1$ нь зөвхөн $x = 0$ үед $1$-тэй тэнцүү.", "$x^2 + 1$ equals $1$ only for $x = 0$.")), (3, ar("$\\cos x = 1$ байх бусад $x$-д баруун тал $1$-ээс их.", "At the other $x$ with $\\cos x = 1$ the right side is greater than $1$."))]),
                       ("\\sin x = x^2 - 2x + 3", 0, "$x^2 - 2x + 3 = (x - 1)^2 + 2 \\ge 2$, харин $\\sin x \\le 1$. Хоёр тал хэзээ ч тэнцэхгүй.", "$x^2 - 2x + 3 = (x - 1)^2 + 2 \\ge 2$, but $\\sin x \\le 1$. The two sides are never equal.", ["Eq(expand((x-1)**2 + 2 - (x**2-2*x+3)), 0)", "2 > 1"],
                        [(1, ar("Параболын оройн $y$ координат $2$. Синус $2$-т хүрэхгүй.", "The vertex of the parabola has $y$ coordinate $2$. A sine never reaches $2$.")), (2, ar("Парабол бүхэлдээ $y = 1$ шулуунаас дээш оршино.", "The whole parabola lies above the line $y = 1$.")), (3, ar("Синус $1$-ээс их утга авахгүй гэдгийг ашиглаарай.", "Use that a sine is never greater than $1$."))]),
                       ("\\cos x = x^2(x - 2\\pi)^2 + 1", 2, "Баруун тал $1$-ээс багагүй, $\\cos x \\le 1$. Хоёулаа $1$ болохын тулд $x^2(x - 2\\pi)^2 = 0$, өөрөөр хэлбэл $x = 0$ эсвэл $x = 2\\pi$. Хоёуланд нь $\\cos x = 1$.", "The right side is at least $1$ and $\\cos x \\le 1$. Both are $1$ only if $x^2(x - 2\\pi)^2 = 0$, that is, $x = 0$ or $x = 2\\pi$. In both cases $\\cos x = 1$.", ["Eq(cos(0), 1)", "Eq(cos(2*pi), 1)", "cos(3) < 9*(3-2*pi)**2 + 1"],
                        [(1, ar("$x = 2\\pi$-г ч шалгаарай.", "Try $x = 2\\pi$ too.")), (0, ar("$x = 0$-ийг орлуулж шалгаарай.", "Try $x = 0$.")), (3, ar("$\\cos x = 1$ байх бусад $x$-д баруун тал $1$-ээс их.", "At the other $x$ with $\\cos x = 1$ the right side is greater than $1$."))])])
def _(e, v, wm, we, c, bad):
    return PT(f"${e}$ тэгшитгэл хэдэн бодит шийдтэй вэ?", f"How many real solutions does ${e}$ have?", v, bad, (wm, we),
              ("Хоёр талын хамгийн их, хамгийн бага утгыг жишээрэй.", "Compare the greatest and least values of the two sides."), c)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод радиан, координат, яг утга, жишиг өнцгийг хослуулна. Хуваарьт язгуур бүү үлдээгээрэй.", "Each problem joins radians, coordinates, exact values and reference angles. Leave no root in a denominator."),
         ("Нэгж тойргийг механизм, хөдөлгөөн, шүргэгч, логарифмын олон алхамт бодлогод хэрэглэх.", "Use the unit circle in problems of several steps about machines, motion, tangents and logarithms."),
         ("Цэгийн координатыг $(r\\cos\\theta,\\ r\\sin\\theta)$ гэж бичээд геометрийн нөхцөлийг тэгшитгэл болгоно. $r$ нь радиус.", "Write the coordinates as $(r\\cos\\theta,\\ r\\sin\\theta)$, where $r$ is the radius, and turn the geometric condition into an equation."))


@H.kind("reverse", 2, [("\\log_2(\\cos\\theta) - \\log_2(\\sin\\theta) = 1", "\\sin\\theta", "\\cos\\theta = 2\\sin\\theta", "4\\sin^2\\theta + \\sin^2\\theta = 1", 5, "log(2*s)/log(2)-log(s)/log(2)", 1, "2\\sqrt{5}", "\\cos\\theta"),
                       ("\\log_3(\\sin\\theta) - \\log_3(\\cos\\theta) = 1", "\\cos\\theta", "\\sin\\theta = 3\\cos\\theta", "9\\cos^2\\theta + \\cos^2\\theta = 1", 10, "log(3*s)/log(3)-log(s)/log(3)", 1, "3\\sqrt{10}", "\\sin\\theta"),
                       ("\\log_2(\\sin\\theta) - \\log_2(\\cos\\theta) = 2", "\\cos\\theta", "\\sin\\theta = 4\\cos\\theta", "16\\cos^2\\theta + \\cos^2\\theta = 1", 17, "log(4*s)/log(2)-log(s)/log(2)", 2, "4\\sqrt{17}", "\\sin\\theta")])
def _(e, f, st, sq, n, c, k, big, other):
    v = f"\\frac{{\\sqrt{{{n}}}}}{{{n}}}"
    q = {5: 2, 10: 3, 17: 4}[n]
    return PT(f"$\\theta$ хурц өнцөг, ${e}$. ${f}$ утгыг олоорой.", f"$\\theta$ is an acute angle and ${e}$. Find ${f}$.",
              f"${v}$", [(f"$\\frac{{1}}{{{n}}}$", ar("Квадрат язгуур аваагүй байна.", "The square root was not taken.")), (f"$\\frac{{{big}}}{{{n}}}$", na(f"Энэ нь ${other}$.", f"That is ${other}$.")), (f"$\\frac{{1}}{{{q+1}}}$", ar("$\\cos\\theta + \\sin\\theta = 1$ гэж авчээ. $1$-тэй тэнцүү нь квадратуудын нийлбэр.", "$\\cos\\theta + \\sin\\theta = 1$ was used. It is the sum of the squares that equals $1$."))],
              (f"Логарифмуудын ялгавар нь ногдворын логарифм тул ${st}$. $\\cos^2\\theta + \\sin^2\\theta = 1$ гэдгээс ${sq}$. ${f} > 0$ тул ${f} = \\frac{{1}}{{\\sqrt{{{n}}}}} = {v}$.", f"A difference of logarithms is the logarithm of a quotient, so ${st}$. With $\\cos^2\\theta + \\sin^2\\theta = 1$ this gives ${sq}$. As ${f} > 0$, ${f} = \\frac{{1}}{{\\sqrt{{{n}}}}} = {v}$."),
              ("Логарифмуудын ялгаврыг нэг логарифм болгоорой.", "Turn the difference of logarithms into one logarithm."), [f"Eq({q}**2*Rational(1,{n}) + Rational(1,{n}), 1)", f"Eq(simplify(expand_log(({c}).subs(s, sqrt({n})/{n}), force=True)), {k})"])


@H.kind("modelling", 2, [((-6, 6 * r3), Q(2, 3), 12, 12, "(-6,\\ 6\\sqrt{3})"), ((-5, -5), Q(5, 4), 5 * r2, 24, "(-5,\\ -5)"), ((4 * r3, -4), Q(11, 6), 8, 12, "(4\\sqrt{3},\\ -4)")])
def _(pt, q, R, T, tx):
    assert sp.simplify(R * co(q) - pt[0]) == 0 and sp.simplify(R * si(q) - pt[1]) == 0
    k = quad(q)
    b = REFS[k](q)
    v = q / 2 * T
    fg = circ({"T": deg(q), "s": 0}, [seg("O", "s", color="blue"), seg("O", "T", dashed=True)], show="OT")
    o = {2: (1 + b) / 2 * T, 3: (1 - b) / 2 * T, 4: (1 + b) / 2 * T}[k]
    return PT(f"$O(0,\\ 0)$ цэгт байгаа радарын туяа $t = 0$ үед $x$ тэнхлэгийн эерэг чиглэл рүү чиглэнэ. Туяа цагийн зүүний эсрэг жигд эргэж, ${T}$ секундэд нэг бүтэн эргэлт хийнэ. Зогсож байгаа хөлөг онгоц $T{tx}$ цэгт байна, координат нь километрээр. Туяа хэдэн секундийн дараа хөлөг онгоц руу анх удаа чиглэх вэ?",
              f"The beam of a radar at $O(0,\\ 0)$ points along the positive $x$-axis at $t = 0$. It turns anticlockwise at a steady rate, one full turn in ${T}$ seconds. A ship at anchor is at $T{tx}$, with coordinates in kilometres. After how many seconds does the beam first point at the ship?",
              v, [(b / 2 * T, ar("Зөвхөн жишиг өнцгийг ашиглажээ. Хөлөг онгоц аль мөчид байгааг хараарай.", "Only the reference angle was used. Look at the quadrant of the ship.")), ((2 - q) / 2 * T, ar("Туяаг цагийн зүүний дагуу эргүүлжээ.", "The beam was turned clockwise.")), (o, ar("Жишиг өнцөг зөв, мөч нь буруу.", "The reference angle is right, but the quadrant is wrong.")), (q * T, ar("Бүтэн эргэлтийг $\\pi$ радиан гэж авчээ.", "A full turn was taken as $\\pi$ radians.")), ((q + 1) % 2 / 2 * T, ar("Энэ үед туяа хөлөг онгоцны яг эсрэг зүг рүү чиглэнэ.", "At that moment the beam points in exactly the opposite direction."))],
              (f"Зай $OT = {L(R)}$ км. $\\cos\\theta = {L(co(q))}$, $\\sin\\theta = {L(si(q))}$ тул $\\theta = {pf(q)}$. Бүтэн эргэлтийн ${rat(q/2)}$ хэсэг: ${rat(q/2)} \\cdot {T} = {rat(v)}$ секунд.", f"The distance is $OT = {L(R)}$ km. $\\cos\\theta = {L(co(q))}$ and $\\sin\\theta = {L(si(q))}$, so $\\theta = {pf(q)}$. That is ${rat(q/2)}$ of a turn: ${rat(q/2)} \\cdot {T} = {rat(v)}$ seconds."),
              ("$T$ цэгийн координатыг $OT$ зайд хувааж, өнцгийг нь олоорой.", "Divide the coordinates of $T$ by the distance $OT$ and find the angle."), [f"Eq({S(q)}*pi/(2*pi)*{T}, {S(v)})", f"Eq(simplify(({sp.sstr(pt[0])})**2 + ({sp.sstr(pt[1])})**2 - ({sp.sstr(sp.sympify(R))})**2), 0)", f"Eq(simplify(({sp.sstr(sp.sympify(R))})*cos({S(q)}*pi) - ({sp.sstr(pt[0])})), 0)"], fg)


@H.kind("figure", 3, [(1, Q(1, 3)), (3, Q(3, 4)), (2, Q(1, 6))])
def _(r, q):
    c, s = abs(co(q)), si(q)
    om, on_ = sp.radsimp(r / c), sp.radsimp(r / s)
    v = sp.radsimp(sp.simplify(om * on_ / 2))
    sx = 1 if q < Q(1, 2) else -1
    M, N = (sx * 4 / float(c), 0), (0, 4 / float(s))
    P_ = on(4, deg(q))
    assert abs((M[0] - P_[0]) * P_[0] + (0 - P_[1]) * P_[1]) < 1e-9 and abs((0 - P_[0]) * P_[0] + (N[1] - P_[1]) * P_[1]) < 1e-9
    fg = circ({"P": deg(q)}, [seg("M", "N", color="accent"), seg("O", "P")], show="OPMN", extra={"M": M, "N": N, "u_": (0, max(4.7, N[1] + .9)), "ny": (.7, max(5.4, N[1] + 1.6)), **({"r_": (M[0] + 1.1, 0), "nx": (M[0] + 1.8, -.75)} if sx > 0 else {"l_": (M[0] - 1.1, 0)})}, height=220)
    return PT(f"$O$ төвтэй, радиус нь ${r}$ байх тойрог дээр $P$ цэгийн өнцөг ${pf(q)}$. $P$ цэгт татсан шүргэгч тэнхлэгүүдийг $M$ ба $N$ цэгт огтолно. $OMN$ гурвалжны талбайг олоорой.", f"On the circle with centre $O$ and radius ${r}$ the point $P$ has the angle ${pf(q)}$. The tangent at $P$ meets the axes at $M$ and $N$. Find the area of triangle $OMN$.",
              v, [(sp.expand(2 * v), "no-half"), (sp.radsimp(sp.simplify(r * r * c * s / 2)), ar("$P$ цэгийн координатуудыг катет болгожээ. $OM$ ба $ON$ тэднээс урт.", "The coordinates of $P$ were used as the legs. $OM$ and $ON$ are longer than them.")), (om, na("Энэ нь $OM$ хэрчмийн урт.", "That is the length of $OM$.")), (on_, na("Энэ нь $ON$ хэрчмийн урт.", "That is the length of $ON$."))],
              (f"$OP \\perp MN$, $OP = {r}$. $OPM$ гурвалжнаас $OM = {r} \\div {L(c)} = {L(om)}$, $OPN$ гурвалжнаас $ON = {r} \\div {L(s)} = {L(on_)}$. Талбай $\\frac{{1}}{{2}} \\cdot OM \\cdot ON = {L(v)}$.", f"$OP \\perp MN$ and $OP = {r}$. Triangle $OPM$ gives $OM = {r} \\div {L(c)} = {L(om)}$ and triangle $OPN$ gives $ON = {r} \\div {L(s)} = {L(on_)}$. The area is $\\frac{{1}}{{2}} \\cdot OM \\cdot ON = {L(v)}$."),
              ("$OPM$ ба $OPN$ тэгш өнцөгт гурвалжнуудын $P$ өнцөг тэгш. $OM$, $ON$-г олоорой.", "Triangles $OPM$ and $OPN$ have right angles at $P$. Find $OM$ and $ON$."), [f"Eq(simplify({r}**2/(2*Abs(cos({S(q)}*pi))*sin({S(q)}*pi)) - ({sp.sstr(v)})), 0)"], fg)


@H.kind("figure", 3, [(10, 17, Q(4, 5), Q(3, 5)), (13, 15, Q(12, 13), Q(5, 13)), (13, 20, Q(12, 13), Q(-5, 13))])
def _(r, l, s, c):
    x, y = r * c, r * s
    h = sp.sqrt(l * l - y * y)
    assert h.is_integer
    v = x + h
    t = math.degrees(math.atan2(float(y), float(x)))
    k = 4 / r
    fx = lambda i: geo_fig({"O": (0, 0), "P": on(4, t), "B": (float(v) * k, 0), "l_": (-4.8, 0), "r_": (float(v) * k + 2, 0), "a": (float(v) * k - .7, -.5), "b": (float(v) * k + .7, -.5), "c": (float(v) * k + .7, .5), "d": (float(v) * k - .7, .5), "nB": (float(v) * k, -1.1)},
                           [seg("l_", "r_", dashed=True), circle("O", 4, dashed=True), seg("O", "P", f"{r}", color="accent"), seg("P", "B", f"{l}", color="blue"), polygon("a", "b", "c", "d"), note("nB", "B"), ang("O", "B", "P", "θ", radius=.8)], show="OP", height=190)
    fg = fx(0)
    neg_ = c < 0
    bad = [(-x + h if neg_ else h - x, "sign", ("$P$ цэгийн $x$ координатын тэмдгийг алджээ.", "The sign of the $x$ coordinate of $P$ was lost.")), (h, na("Энэ нь $P$-ээс буулгасан перпендикулярын суурь ба $B$ хоёрын зай.", "That is only the distance from the foot of the perpendicular from $P$ to $B$.")), (x + l, ar("$PB$-г хэвтээ гэж үзжээ. $PB$ налуу тул түүний хэвтээ хэсэг богино.", "$PB$ was taken as horizontal. It slopes, so its horizontal part is shorter.")), (l + r, ar("Энэ нь $O$, $P$, $B$ нэг шулуун дээр байх үеийн зай.", "That is the distance when $O$, $P$, $B$ are in one line."))]
    th = f"\\theta = {rat(s)}$, $\\cos\\theta = {rat(c)}"
    return PT(f"Механизмын $OP = {r}$ см саваа координатын эх $O$-г тойрон эргэнэ. $PB = {l}$ см саваа түүнтэй $P$ цэгт холбогдсон. Савааны $B$ үзүүр зурагт тасархай шулуунаар зурсан $x$ тэнхлэгийн дагуу нааш цааш гулсана. Зурагт үзүүлсэн агшинд $\\sin{th}$. $OB$ зай хэдэн см вэ?", f"In a mechanism the rod $OP = {r}$ cm turns about the origin $O$. The rod $PB = {l}$ cm is joined to it at $P$. Its end $B$ slides to and fro along the $x$-axis, the dashed line in the figure. At the moment shown in the figure $\\sin{th}$. How many centimetres is the distance $OB$?",
              v, bad, (f"$P$ цэгийн координат ${pr(x, y)}$. $PB$-ийн хэвтээ хэсэг $\\sqrt{{{l}^2 - {y}^2}} = {h}$. $OB = {x} + {h} = {v}$ см.", f"The coordinates of $P$ are ${pr(x, y)}$. The horizontal part of $PB$ is $\\sqrt{{{l}^2 - {y}^2}} = {h}$. $OB = {x} + {h} = {v}$ cm."),
              ("$P$ цэгийн координатыг олоод $x$ тэнхлэгт перпендикуляр буулгаарай.", "Find the coordinates of $P$ and drop a perpendicular to the $x$-axis."), [f"Eq(({v}-({x}))**2 + ({y})**2, {l}**2)", f"Eq(({x})**2+({y})**2, {r}**2)", f"{v} > {x}"], fg)


@H.kind("figure", 3, [(Q(1, 4), Q(1, 3), Q(23, 12), Q(7, 12)), (Q(2, 3), Q(1, 4), Q(5, 12), Q(11, 12)), (Q(3, 4), Q(1, 6), Q(7, 12), Q(11, 12))])
def _(mid, half, a, b):
    assert (mid - half) % 2 == a and mid + half == b
    d = co(half)
    x, y = sp.expand(d * co(mid)), sp.expand(d * si(mid))
    assert abs(float(x) - (math.cos(float(a) * math.pi) + math.cos(float(b) * math.pi)) / 2) < 1e-12
    assert abs(float(y) - (math.sin(float(a) * math.pi) + math.sin(float(b) * math.pi)) / 2) < 1e-12
    fg = circ({"A": deg(a), "B": deg(b)}, [seg("A", "B", color="accent"), seg("O", "A", dashed=True), seg("O", "B", dashed=True)], show="OABM", extra={"M": (4 * float(x), 4 * float(y))}, height=210)
    w = si(half)
    turn = f"{pf(a)} - 2\\pi = {pf(a - 2)}$, $" if a > 1 else ""
    a0 = a - 2 if a > 1 else a
    bad = [(pp(co(mid), si(mid)), ar("Энэ цэг тойрог дээр байна. Хөвчийн дундаж цэг тойрог дотор оршино.", "This point is on the circle. The midpoint of a chord lies inside it.")),
           (pp(sp.expand(w * co(mid)), sp.expand(w * si(mid))), ar("$OM$-ийн оронд $AM$-ийг ашиглажээ.", "$AM$ was used in place of $OM$.")), (pp(y, x), "swap-xy"), (pp(-x, -y), "sign"), (pp(-x, y), "sign")]
    return PT(f"Нэгж тойрог дээрх $A$ ба $B$ цэгийн өнцөг харгалзан ${pf(a)}$ ба ${pf(b)}$. $M$ нь $AB$ хөвчийн дундаж цэг. $M$ цэгийн яг координатыг олоорой.", f"The points $A$ and $B$ on the unit circle have the angles ${pf(a)}$ and ${pf(b)}$, in that order. $M$ is the midpoint of the chord $AB$. Find the exact coordinates of $M$.",
              pp(x, y), bad, (f"${turn}\\angle AOB = {pf(b)} - {neg(a0*PI)} = {pf(b - a0)}$. $OM$ энэ өнцгийг хоёр тэнцүү хуваах тул $M$-ийн чиглэл ${pf(mid)}$ өнцөгт, $OM = \\cos{pf(half)} = {L(d)}$. Координат нь ${L(d)}\\cos{pf(mid)} = {L(x)}$ ба ${L(d)}\\sin{pf(mid)} = {L(y)}$.", f"${turn}\\angle AOB = {pf(b)} - {neg(a0*PI)} = {pf(b - a0)}$. $OM$ halves this angle, so $M$ is in the direction ${pf(mid)}$ and $OM = \\cos{pf(half)} = {L(d)}$. The coordinates are ${L(d)}\\cos{pf(mid)} = {L(x)}$ and ${L(d)}\\sin{pf(mid)} = {L(y)}$."),
              ("$A$ ба $B$-ийн өнцөг онцгой биш ч $OM$ цацраг ямар өнцөгт байна вэ?", "The angles of $A$ and $B$ are not special, but at what angle is the ray $OM$?"), [f"Abs(N((cos({S(a)}*pi)+cos({S(b)}*pi))/2 - ({sp.sstr(x)}))) < Rational(1,10**9)", f"Abs(N((sin({S(a)}*pi)+sin({S(b)}*pi))/2 - ({sp.sstr(y)}))) < Rational(1,10**9)"], fg)


@H.kind("multi-step", 3, [(3, 4, 15), (5, -12, 39), (4, 3, -20)])
def _(a, b, c):
    n = int(math.isqrt(a * a + b * b))
    s = 1 if c > 0 else -1
    x, y = s * Q(a, n), s * Q(b, n)
    fx, fy = Q(a * c, n * n), Q(b * c, n * n)
    G_ = (-6, 6)
    fg = plane(x=G_, y=G_, **two(ellipse(0, 0, 1, 1), curve(lambda x: (c - a * x) / b, G_, G_)))
    ds = lambda t: abs(a * math.cos(t) + b * math.sin(t) - c)
    t0 = min((i * math.pi / 5000 for i in range(10000)), key=ds)
    assert abs(math.cos(t0) - float(x)) < 1e-3 and abs(math.sin(t0) - float(y)) < 1e-3
    ln = f"{a}x {'+' if b > 0 else '-'} {abs(b)}y = {c}"
    pn = Q(b, a)
    return PT(f"Нэгж тойргийн ${ln}$ шулуунд хамгийн ойр орших $P$ цэгийн координатыг олоорой.", f"Find the coordinates of the point $P$ of the unit circle that is nearest to the line ${ln}$.",
              pp(x, y), [(pp(-x, -y), ar("Энэ нь хамгийн хол орших цэг.", "That is the farthest point.")), (pp(fx, fy), ar("Энэ цэг шулуун дээр оршино, тойрог дээр биш.", "This point is on the line, not on the circle.")), (pp(y, x), "swap-xy"), (pp(x, -y), "sign")],
              (f"$OP$ нь шулуунд перпендикуляр байна. Шулууны налалт ${rat(-Q(a, b))}$ тул $OP$-ийнх ${rat(pn)}$: $y = {rat(pn)}x$. $x^2 + \\left({rat(pn)}x\\right)^2 = 1$, $|x| = {rat(abs(x))}$. Шулуунд ойр нь $P{pr(x, y)}$.", f"$OP$ is perpendicular to the line. The slope of the line is ${rat(-Q(a, b))}$, so the slope of $OP$ is ${rat(pn)}$: $y = {rat(pn)}x$. $x^2 + \\left({rat(pn)}x\\right)^2 = 1$, $|x| = {rat(abs(x))}$. The point on the side of the line is $P{pr(x, y)}$."),
              ("Тойргийн төвөөс шулуун руу перпендикуляр татаарай.", "Draw the perpendicular from the centre of the circle to the line."), [f"Eq({S(x)}**2+{S(y)}**2, 1)", f"Eq({a}*{S(y)} - ({b})*{S(x)}, 0)", f"Eq(Abs({a}*{S(x)}+({b})*{S(y)}-({c})), {abs(c)-n})"], fg)


@H.kind("figure", 3, [(Q(11, 14), Q(1, 7)), (Q(11, 13), Q(1, 26)), (Q(13, 19), Q(11, 38))])
def _(a, b):
    v = -a - b
    assert a * a + a * b + b * b == Q(3, 4)
    # A in quadrant I with y = a; B is a third of a turn further, C two thirds
    for t in (math.asin(float(a)), math.pi - math.asin(float(a))):
        for g in (1, -1):
            if abs(math.sin(t + g * 2 * math.pi / 3) - float(b)) < 1e-9:
                ta, tb, tc = t, t + g * 2 * math.pi / 3, t - g * 2 * math.pi / 3
    assert abs(math.sin(tc) - float(v)) < 1e-9
    d = math.degrees
    fg = circ({"A": d(ta), "B": d(tb), "C": d(tc)}, [polygon("A", "B", "C", color="accent")], show="ABC")
    return PT(f"$ABC$ адил талт гурвалжин нэгж тойрогт багтсан. $A$ ба $B$ оройн $y$ координат харгалзан ${rat(a)}$ ба ${rat(b)}$. $C$ оройн $y$ координатыг бутархайгаар олоорой.", f"The equilateral triangle $ABC$ is inscribed in the unit circle. The $y$ coordinates of $A$ and $B$ are ${rat(a)}$ and ${rat(b)}$, in that order. Find the $y$ coordinate of $C$ as a fraction.",
              v, [(-v, "sign", ("$C$ орой $x$ тэнхлэгээс доогуур оршино.", "The vertex $C$ is below the $x$-axis.")), (v / 2, ar("Нийлбэрийг $2$-т хуваах хэрэггүй. Энэ нь $AB$ талын дундаж цэгийн $y$ координатын эсрэг тоо.", "The sum must not be halved. This is minus the $y$ coordinate of the midpoint of $AB$.")), (b - a, ar("Хоёр координатыг нэмэхийн оронд хасжээ.", "The two coordinates were subtracted, not added."))],
              (f"Адил талт гурвалжны медиануудын огтлолцол нь багтаасан тойргийн төв $O$-той давхцана. Медиануудын огтлолцлын $y$ координат нь гурван оройн $y$ координатын дундаж. $C$ оройн $y$ координатыг $y_C$ гэвэл ${rat(a)} + {rat(b)} + y_C = 0$, эндээс $y_C = {rat(v)}$.", f"In an equilateral triangle the point where the medians meet is the centre $O$ of the circle. Its $y$ coordinate is the mean of the $y$ coordinates of the vertices. Call the $y$ coordinate of $C$ $y_C$. Then ${rat(a)} + {rat(b)} + y_C = 0$ and $y_C = {rat(v)}$."),
              ("Адил талт гурвалжны медиануудын огтлолцол тойргийн аль цэгтэй давхцах вэ?", "With what point of the circle does the meeting point of the medians coincide?"), [f"Eq({S(a)}+{S(b)}+({S(v)}), 0)", f"Eq({S(a)}**2+{S(a)}*{S(b)}+{S(b)}**2, Rational(3,4))"], fg)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эдгээр бодлогод хэд хэдэн санааг нэгтгэх хэрэгтэй. Зураг зурж эхлээрэй.", "These problems need several ideas at once. Begin with a drawing."),
         ("Утгын муж, шүргэлт, давталтыг ашиглан өнцөг ба цэгийг тоолох, хамгийн их утга олох.", "Count angles and points and find greatest values with ranges, tangency and repetition."),
         ("Хамгийн их, хамгийн бага утгад хэзээ хүрэхийг шалгах, шулуун тойргийг хэдэн цэгт огтлохыг тоолох.", "Check when a greatest or least value is reached, and count in how many points a line cuts the circle."))


@X.kind("multi-step", 3, [("5\\sin\\alpha - 3\\cos\\beta = 8", Q(1, 2), Q(1), (1, -1), (5, -3, 8), "\\sin\\alpha", "\\cos\\beta", (Q(1, 2), Q(0))), ("2\\cos\\alpha - 7\\sin\\beta = 9", Q(0), Q(3, 2), (1, -1), (2, -7, 9), "\\cos\\alpha", "\\sin\\beta", (Q(0), Q(1, 2))), ("4\\sin\\alpha + \\cos\\beta = -5", Q(3, 2), Q(1), (-1, -1), (4, 1, -5), "\\sin\\alpha", "\\cos\\beta", (Q(3, 2), Q(0)))])
def _(e, a, b, u, k, fa, fb_, w):
    f1, f2 = (("sin", "cos") if fa == "\\sin\\alpha" else ("cos", "sin"))
    ext = ("их", "greatest") if k[2] > 0 else ("бага", "least")
    P2 = lambda p, q: "$" + (pr(p * PI, q * PI) if p or q else "(0,\\ 0)") + "$"
    top = abs(k[0]) + abs(k[1])
    return PT(f"$0 \\le \\alpha < 2\\pi$, $0 \\le \\beta < 2\\pi$ ба ${e}$. $(\\alpha,\\ \\beta)$ хосыг радианаар олоорой.", f"$0 \\le \\alpha < 2\\pi$, $0 \\le \\beta < 2\\pi$ and ${e}$. Find the pair $(\\alpha,\\ \\beta)$ in radians.",
              P2(a, b), [(P2(*w), "sign", (f"${fb_}$ утгын тэмдэг буруу. Зүүн тал ${k[2]}$ болохгүй.", f"The sign of ${fb_}$ is wrong. The left side does not become ${k[2]}$.")), (P2(b, a), ar("Хоёр өнцгийн байрыг сольжээ.", "The two angles are in the wrong order.")), (P2((a + 1) % 2, (b + 1) % 2), "sign", ("Хоёр утгын тэмдэг хоёулаа эсрэг байна.", "Both values have the opposite sign."))],
              (f"${fa}$ ба ${fb_}$ нь $-1$-ээс $1$ хүртэл утгатай тул зүүн талын хамгийн {ext[0]} утга ${k[2]}$. Түүнд зөвхөн ${fa} = {u[0]}$, ${fb_} = {u[1]}$ үед хүрнэ. $\\alpha = {pf(a) if a else 0}$, $\\beta = {pf(b)}$.", f"${fa}$ and ${fb_}$ lie from $-1$ to $1$, so the {ext[1]} value of the left side is ${k[2]}$. It is reached only when ${fa} = {u[0]}$ and ${fb_} = {u[1]}$. $\\alpha = {pf(a) if a else 0}$, $\\beta = {pf(b)}$."),
              (f"Зүүн талын авч чадах хамгийн {ext[0]} утга хэд вэ?", f"What is the {ext[1]} value the left side can take?"), [f"Eq({k[0]}*{f1}({S(a)}*pi) + ({k[1]})*{f2}({S(b)}*pi), {k[2]})", f"Eq({top}, {abs(k[2])})"])


@X.kind("compare", 3, [("\\cos\\theta + \\sin\\theta", 2, 1, 6, r2, "\\sqrt{2}"), ("\\sqrt{3}\\cos\\theta + \\sin\\theta", 4, 2, 8, Q(2), "2"), ("3\\cos\\theta + 4\\sin\\theta", 25, 5, 20, Q(5), "5")])
def _(e, n2, K, v, R, rt):
    a, b = {2: (1, 1), 4: (math.sqrt(3), 1), 25: (3, 4)}[n2]
    # count sign changes of a cos + b sin - k, plus tangencies
    cnt = 0
    for k in range(-K, K + 1):
        if abs(k) ** 2 == n2:
            cnt += 1
            continue
        g = [a * math.cos(i * 2 * math.pi / 7919 + .001) + b * math.sin(i * 2 * math.pi / 7919 + .001) - k for i in range(7920)]
        cnt += sum(1 for p_, q_ in zip(g, g[1:]) if p_ * q_ < 0)
    assert cnt == v
    exact = K * K == n2
    ks = 2 * K - 1 if exact else 2 * K + 1
    ln = e.replace("\\cos\\theta", "x").replace("\\sin\\theta", "y")
    rng = f"-{rt} \\le k \\le {rt}"
    wm = f"$k = {K}$ ба $k = -{K}$ үед шулуун шүргэнэ, тус бүр $1$ цэг. Үлдсэн ${ks}$ бүхэл $k$ бүрд $2$ цэг. $2 \\cdot {ks} + 2 = {v}$." if exact else f"Энэ завсарт ${ks}$ бүхэл тоо бий, шулуун бүр тойргийг $2$ цэгт огтолно. $2 \\cdot {ks} = {v}$."
    we = f"For $k = {K}$ and $k = -{K}$ the line touches the circle, $1$ point each. For each of the other ${ks}$ integers $k$ there are $2$ points. $2 \\cdot {ks} + 2 = {v}$." if exact else f"There are ${ks}$ integers in this interval, and each line cuts the circle in $2$ points. $2 \\cdot {ks} = {v}$."
    bad = [(2 * K + 1, na("Энэ нь боломжит бүхэл утгын тоо. Утга бүрд хэдэн өнцөг харгалзахыг тоолох үлджээ.", "That is the number of possible integer values. The angles for each value still have to be counted."))]
    bad += [(v + 2, ar("Шүргэх хоёр шулуунд тус бүр хоёр цэг тоолжээ.", "Two points were counted for each of the two tangent lines."))] if exact else [(4, ar("$k = 0$ утгыг орхижээ.", "The value $k = 0$ was left out."))]
    bad += [(v - 2, ar("Хоёр өнцөг дутуу байна. Сөрөг $k$ ба $k = 0$-ийг оруулсан эсэхээ шалгаарай.", "Two angles are missing. Check that negative $k$ and $k = 0$ are included.")), (v + 4, ar("Илүү тоолжээ. $k$-ийн боломжит утгуудыг дахин шалгаарай.", "Too many were counted. Check the possible values of $k$ again."))]
    return PT(f"$0 \\le \\theta < 2\\pi$ байх хэдэн $\\theta$ өнцөгт ${e}$ илэрхийллийн утга бүхэл тоо байх вэ?", f"For how many angles $\\theta$ with $0 \\le \\theta < 2\\pi$ is the value of ${e}$ an integer?",
              v, bad, (f"Утгыг $k$ гэвэл ${ln} = k$ шулуун нэгж тойрогтой уулзах ёстой. Эхээс шулуун хүртэлх зай $\\frac{{|k|}}{{{rt}}} \\le 1$ тул ${rng}$. {wm}", f"Call the value $k$. The line ${ln} = k$ must meet the unit circle. Its distance from the origin is $\\frac{{|k|}}{{{rt}}} \\le 1$, so ${rng}$. {we}"),
              ("Илэрхийллийн утгыг $k$ гээд шулуун ба тойргийн ерөнхий цэгийг тоолоорой.", "Call the value $k$ and count the common points of a line and the circle."), [f"Eq({n2}, ({sp.sstr(R)})**2)", f"{K}**2 <= {n2}", f"{K+1}**2 > {n2}", f"Eq({2*ks + (2 if exact else 0)}, {v})"])


@X.kind("figure", 3, [(Q(1, 6), Q(5, 6)), (Q(5, 4), Q(7, 4)), (Q(1, 3), Q(2, 3))])
def _(a, b):
    ya, xa = si(a), abs(co(a))
    h = 1 + abs(ya)
    v = sp.expand(xa * h)
    low = ya < 0
    hh = L(h) if h.is_Rational else f"\\left({L(h)}\\right)"
    ys = [abs(float(ya) - math.sin(i * math.pi / 5000)) * float(xa) for i in range(10000)]
    assert abs(max(ys) - float(v)) < 1e-6
    fg = circ({"A": deg(a), "B": deg(b), "P": 40 if low else 300}, [polygon("A", "B", "P", color="accent", fill=True)], show="ABP")
    tp = ("(0,\\ 1)", "(0,\\ -1)")[0 if low else 1]
    return PT(f"Нэгж тойрог дээр $A$ ба $B$ цэгийн өнцөг харгалзан ${pf(a)}$ ба ${pf(b)}$. $P$ цэг тойргоор хөдөлнө. $ABP$ гурвалжны талбайн хамгийн их утгыг олоорой. Яг утгыг бичээрэй.", f"On the unit circle the points $A$ and $B$ have the angles ${pf(a)}$ and ${pf(b)}$, in that order. The point $P$ moves round the circle. Find the greatest possible area of triangle $ABP$. Give the exact value.",
              v, [(sp.expand(2 * v), "no-half"), (sp.expand(xa * (1 - abs(ya))), ar("$P$ цэгийг богино нум дээр авчээ. $AB$ хөвчийн нөгөө талд өндөр их болно.", "$P$ was taken on the shorter arc. On the other side of the chord $AB$ the height is greater.")), (xa, ar("Өндрийг $1$ гэж авчээ. Хөвчөөс $P$ хүртэлх зай радиусаас их болж чадна.", "The height was taken as $1$. The distance from the chord to $P$ can be greater than the radius.")), (sp.expand(xa * abs(ya)), ar("Энэ нь $OAB$ гурвалжны талбай.", "That is the area of triangle $OAB$."))],
              (f"$AB = 2 \\cdot {L(xa)} = {L(2*xa)}$ нь хэвтээ, $y = {L(ya)}$ шулуун дээр оршино. Өндөр хамгийн их байх цэг $P{tp}$, өндөр нь $1 + {L(abs(ya))} = {L(h)}$. Талбай $\\frac{{1}}{{2}} \\cdot {L(2*xa)} \\cdot {hh} = {L(v)}$.", f"$AB = 2 \\cdot {L(xa)} = {L(2*xa)}$ is horizontal and lies on the line $y = {L(ya)}$. The height is greatest for $P{tp}$, where it is $1 + {L(abs(ya))} = {L(h)}$. The area is $\\frac{{1}}{{2}} \\cdot {L(2*xa)} \\cdot {hh} = {L(v)}$."),
              ("$AB$ суурь өөрчлөгдөхгүй. $P$ цэг $AB$ шулуунаас хамгийн хол байх байрлалыг олоорой.", "The base $AB$ does not change. Find the position of $P$ farthest from the line $AB$."), [f"Eq(simplify(Abs(cos({S(a)}*pi))*(1+Abs(sin({S(a)}*pi))) - ({sp.sstr(v)})), 0)", f"Eq(sin({S(a)}*pi), sin({S(b)}*pi))"], fg)


@X.kind("reverse", 3, [("\\cos\\frac{\\pi n^2}{12} = 1", "cos", 12, 1, 60, 5, "$\\frac{\\pi n^2}{12} = 2\\pi m$ ($m$ бүхэл), $n^2 = 24m$. $24 = 2^3 \\cdot 3$ тул $n^2$ нь $24$-т хуваагдахын тулд $n$ нь $2^2 \\cdot 3 = 12$-т хуваагдана. $60 \\div 12 = 5$.", "$\\frac{\\pi n^2}{12} = 2\\pi m$ with $m$ an integer, so $n^2 = 24m$. Since $24 = 2^3 \\cdot 3$, $n^2$ is divisible by $24$ only if $n$ is divisible by $2^2 \\cdot 3 = 12$. $60 \\div 12 = 5$.",
                        [(2, ar("$n^2$-ийн оронд $n$ нь $24$-т хуваагдана гэж үзжээ.", "It was $n$, not $n^2$, that was taken to be divisible by $24$.")), (10, ar("$n = 6$ үед $n^2 = 36$ нь $24$-т хуваагдахгүй. $n$ нь $12$-т хуваагдах ёстой.", "For $n = 6$, $n^2 = 36$ is not divisible by $24$. $n$ must be divisible by $12$.")), (60, ar("$\\frac{\\pi n^2}{12}$ нь $2\\pi$-ийн бүхэл үржвэр байх нөхцөлийг ашиглаагүй байна.", "The condition that $\\frac{\\pi n^2}{12}$ is a whole multiple of $2\\pi$ was not used."))]),
                       ("\\sin\\frac{\\pi n^2}{9} = 0", "sin", 9, 0, 100, 33, "$\\frac{\\pi n^2}{9} = \\pi m$ ($m$ бүхэл), $n^2 = 9m$. Энэ нь $n$ нь $3$-т хуваагдах үед л биелнэ. $100 = 33 \\cdot 3 + 1$ тул $33$ тоо.", "$\\frac{\\pi n^2}{9} = \\pi m$ with $m$ an integer, so $n^2 = 9m$. This holds exactly when $n$ is divisible by $3$. $100 = 33 \\cdot 3 + 1$, so there are $33$ numbers.",
                        [(11, ar("$n^2$-ийн оронд $n$ нь $9$-д хуваагдана гэж үзжээ.", "It was $n$, not $n^2$, that was taken to be divisible by $9$.")), (16, ar("Синус зөвхөн $2\\pi$-ийн үржвэр дээр биш, $\\pi$-ийн бүх үржвэр дээр $0$.", "A sine is $0$ at all multiples of $\\pi$, not only at multiples of $2\\pi$.")), (34, ar("$n = 0$-ийг тоолжээ. $n$ натурал тоо.", "$n = 0$ was counted, but $n$ is a natural number."))]),
                       ("\\cos\\frac{\\pi n^2}{4} = -1", "cos", 4, -1, 100, 25, "$\\frac{\\pi n^2}{4} = \\pi + 2\\pi m$ ($m$ бүхэл), $n^2 = 4(2m + 1)$. Иймд $n = 2k$, $k$ сондгой: $n = 2, 6, 10, \\ldots, 98$. Нийт $25$ тоо.", "$\\frac{\\pi n^2}{4} = \\pi + 2\\pi m$ with $m$ an integer, so $n^2 = 4(2m + 1)$. Hence $n = 2k$ with $k$ odd: $n = 2, 6, 10, \\ldots, 98$. That makes $25$ numbers.",
                        [(50, ar("Бүх тэгш тоог тоолжээ. $n = 4$ үед өнцөг $4\\pi$, косинус $1$.", "All even numbers were counted. For $n = 4$ the angle is $4\\pi$ and the cosine is $1$.")), (13, ar("$n^2$-ийн оронд $n$-ийг авчээ.", "$n$ was used in place of $n^2$.")), (24, ar("$2$-оос $98$ хүртэл $4$-өөр алхахад нэг илүү тоо гарна.", "Going from $2$ to $98$ in steps of $4$ gives one more number."))])])
def _(e, f, d, val, N, v, wm, we, bad):
    per = 2 * d
    hit = {"cos1": lambda n: n * n % per == 0, "sin0": lambda n: n * n % d == 0, "cos-1": lambda n: n * n % per == d}[f"{f}{val}"]
    assert sum(hit(n) for n in range(1, N + 1)) == v
    assert sum(abs((math.cos if f == "cos" else math.sin)(math.pi * n * n / d) - val) < 1e-7 for n in range(1, N + 1)) == v
    first = next(n for n in range(1, N + 1) if hit(n))
    return PT(f"$1 \\le n \\le {N}$ байх натурал $n$ тоонуудын хэдэд нь ${e}$ биелэх вэ?", f"For how many natural numbers $n$ with $1 \\le n \\le {N}$ is ${e}$ true?", v, bad, (wm, we),
              ("Өнцөг ямар байх ёстойг бичээд $n^2$-ийн хуваагдах чанарыг ашиглаарай.", "Write what the angle must be, then use the divisibility of $n^2$."), [f"Eq({f}(pi*{first}**2/{d}), {val})", {"cos1": f"Eq(floor(Rational({N},12)), {v})", "sin0": f"Eq(floor(Rational({N},3)), {v})", "cos-1": f"Eq(floor(Rational({N}-2,4))+1, {v})"}[f"{f}{val}"]])


PARTS = [A, B_, C, D, E_, FF, G, H, X]
