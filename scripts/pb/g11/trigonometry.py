# -*- coding: utf-8 -*-
"""Grade 11 · Trigonometry and the unit circle.

Skill: measure angles in radians, read cosine and sine as the coordinates of a
point on the unit circle, turn that point into a wave, and fit the wave
y = a sin(bx) + k to a graph or a story.
What goes wrong: pi dropped, or 1 taken for pi; sine and cosine swapped; the
sign of the quadrant forgotten; b read as the period; the whole swing taken for
the amplitude; the top of a wheel used as its midline.
Can do it: find an exact value in any quadrant, and build a sine model of a
wheel or a tide and use it in both directions. No identities beyond
cos^2 + sin^2 = 1 and no general trigonometric equations: those are Grade 12.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, circle, curve, geo_fig, plane, polygon, rat, seg, sg, table

UNIT, PREFIX = "trigonometry-and-the-unit-circle", "g11-tr"
TITLE = ("Тригонометр ба нэгж тойрог", "Trigonometry & the Unit Circle")
BLURB = ("Радиан ба нумын урт, нэгж тойрог, онцгой өнцгийн яг утга, синус ба косинусын долгион, амплитуд, үе, дундаж шугам, үелэх загвар.",
         "Radians and arc length, the unit circle, exact values, sine and cosine waves, amplitude, period and midline, and periodic models.")
MASTERY = {
    "skill": ("Өнцгийг радианаар хэмжиж, синус ба косинусыг нэгж тойргийн координат гэж ойлгож, $y = a\\sin bx + k$ долгионыг график, хүснэгт, өгүүлбэрт хэрэглэнэ.",
              "Measure angles in radians, understand sine and cosine as coordinates on the unit circle, and use the wave $y = a\\sin bx + k$ in graphs, tables and stories."),
    "mistakes": [
        ("Радиан руу хөрвүүлэхдээ $\\pi$-г орхих.", "Leaving $\\pi$ out of a radian measure."),
        ("Косинус ба синусыг, өөрөөр хэлбэл $x$ ба $y$ координатыг солих.", "Swapping cosine and sine, the $x$ and $y$ coordinates."),
        ("Жишиг өнцгөөр утгыг олоод мөчийн тэмдгийг мартах.", "Using the reference angle but forgetting the sign of the quadrant."),
        ("$y = \\sin bx$ функцийн үеийг $\\frac{2\\pi}{b}$ биш $b$ гэж унших.", "Reading $b$ itself, not $\\frac{2\\pi}{b}$, as the period of $y = \\sin bx$."),
        ("Амплитудыг хамгийн их ба хамгийн бага утгын ялгавар гэж авах.", "Taking the whole distance from lowest to highest as the amplitude."),
    ],
    "canDo": ("Аль ч мөчийн онцгой өнцгийн яг утгыг олж, дугуй эсвэл түрлэгийн хөдөлгөөнийг синусын загвараар бичээд аль ч зүгт нь хэрэглэнэ.",
              "Find exact values in every quadrant, and write a sine model for a wheel or a tide and use it in both directions."),
}
WHY.update({
    "no-pi": ("$\\pi$-г орхижээ.", "The $\\pi$ was left out."),
    "full-turn": ("$\\pi$ радиан нь $360^\\circ$ биш, $180^\\circ$.", "$\\pi$ radians is $180^\\circ$, not $360^\\circ$."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "degrees-in-arc": ("$s = r\\theta$ томьёонд өнцөг радианаар орно.", "In $s = r\\theta$ the angle must be in radians."),
    "swap-xy": ("Косинус нь $x$, синус нь $y$ координат. Байрыг нь сольжээ.", "Cosine is the $x$ coordinate and sine is the $y$ coordinate. They are swapped."),
    "sign": ("Тэмдэг буруу байна. Цэг аль мөчид байгааг хараарай.", "The sign is wrong. Look at the quadrant of the point."),
    "axis-y": ("Жишиг өнцгийг $y$ тэнхлэгээс биш, $x$ тэнхлэгээс хэмжинэ.", "A reference angle is measured from the $x$-axis, not from the $y$-axis."),
    "special-swap": ("$\\frac{1}{2}$ ба $\\frac{\\sqrt{3}}{2}$ хоёрыг сольжээ. Хурц өнцөг том бол синус нь том.", "$\\frac{1}{2}$ and $\\frac{\\sqrt{3}}{2}$ are swapped. In the first quadrant a larger angle has a larger sine."),
    "b-as-period": ("$b$ өөрөө үе биш. Үе нь $\\frac{2\\pi}{b}$.", "$b$ is not the period. The period is $\\frac{2\\pi}{b}$."),
    "times-b": ("$2\\pi$-г $b$-д хуваах ёстой, үржүүлэхгүй.", "$2\\pi$ is divided by $b$, not multiplied."),
    "half-period": ("Энэ нь үеийн хагас.", "That is half of the period."),
    "whole-swing": ("Хамгийн бага утгаас хамгийн их утга хүртэлх бүтэн зайг авчээ. Амплитуд нь түүний хагас.", "The whole distance from lowest to highest was used. The amplitude is half of it."),
    "midline": ("Дундаж шугам буруу байна. Энэ нь хамгийн их ба хамгийн бага утгын дундаж.", "The midline is wrong. It is the average of the highest and lowest values."),
    "sin-for-cos": ("$x = 0$ үед синус $0$, косинус $1$ байна. Аль нь тохирох вэ?", "At $x = 0$ sine is $0$ and cosine is $1$. Which one fits?"),
    "order": ("Дараалал буруу байна. Утга бүрийг нэг нэгж рүү шилжүүлээд жишээрэй.", "The order is wrong. Put every value in the same unit and compare."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "other-quadrant": ("Энэ мөчид нөхцөл биелэхгүй. Хоёр тэмдгийг хоёуланг нь шалгаарай.", "The conditions fail in this quadrant. Check both signs."),
})

PI = sp.pi


# --- helpers ----------------------------------------------------------------
def L(v):
    """A sympy value in LaTeX: L(5*pi/6) -> \\frac{5\\pi}{6}."""
    t = sp.latex(sp.sympify(v)).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def pf(q):
    """q half-turns: pf(5/6) -> \\frac{5\\pi}{6}."""
    return L(Q(q) * PI)


def dg(v):
    return f"{rat(v)}^\\circ"


def rad(d):
    return Q(d, 180) * PI


def co(d):
    return sp.cos(rad(d))


def si(d):
    return sp.sin(rad(d))


def pr(a, b):
    return f"({L(a)},\\ {L(b)})"


QD = {k: "$\\text{%s}$" % t for k, t in zip((1, 2, 3, 4), ("I", "II", "III", "IV"))}


def ch(q):
    return "$" + " < ".join(q) + "$"


def orders(right, feedback=None, tag="order"):
    """Three wrong chains of the same three letters."""
    a, b, c = right
    fb = (feedback,) if feedback else ()
    return [(ch(q), tag, *fb) for q in ((c, b, a), (a, c, b), (b, a, c), (b, c, a))]


def circ(pts=(), objs=(), show=(), extra=None, r=4, height=190):
    """The unit circle (drawn with radius r) with axes; pts = {"P": degrees}."""
    p = {"O": (0, 0), "l": (-r - 0.5, 0), "r": (r + 0.5, 0), "d": (0, -r - 0.5), "u": (0, r + 0.5)}
    for k, d in dict(pts).items():
        p[k] = (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
    p.update(extra or {})
    return geo_fig(p, [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, circle("O", r), *objs], show=show, height=height)


def wave(a, b, k, f=math.sin):
    """a f(bx) + k with x in degrees."""
    return lambda x: float(a) * f(math.radians(float(b) * x)) + float(k)


def degs(fs, y, xs=45, to=360, ys=1, **kw):
    """Graphs over degrees; returns the (mn, en) pair."""
    return tuple(plane(x=(0, to), y=y, data=True, xStep=xs, yStep=ys, xLabel=("x, градус", "x, degrees")[i],
                       paths=[p for f in fs for p in curve(f, (0, to), y, 120)], **kw) for i in (0, 1))


def wv(a, f, b, k, x="x"):
    """y = a sin bx + k in LaTeX, without y =."""
    a, k = sp.sympify(a), sp.sympify(k)
    h = "" if a == 1 else "-" if a == -1 else L(a)
    b = sp.sympify(b)
    if b == 1:
        t = x
    elif b.is_Rational and b.q != 1:
        t = F(x if b.p == 1 else f"{b.p}{x}", b.q)
    else:
        t = L(b) + x
    return f"{h}\\{f} {t}" + (f" {sg(k)}" if k else "")


def fits(f, a, b, k, pts):
    """Refuse a wave that does not really pass through what its statement says.

    There is no phase in y = a f(bx) + k, so a peak or a trough can stand only
    where bx is a right multiple of pi/2: every stated point is tested exactly.
    """
    for x, y in pts:
        got = a * f(sp.sympify(b) * x) + k
        assert sp.simplify(got - y) == 0, f"{a}{f}({b}x) + {k} is {got} at x = {x}, not {y}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Радиан", "Radians"),
         ("Хагас эргэлт нь $\\pi$ радиан. Тооны машин хэрэггүй.", "Half a turn is $\\pi$ radians. No calculator is needed."),
         ("Градус ба радианыг хооронд нь хөрвүүлэх, радианаар өгсөн өнцгийг мэдрэх.", "Convert between degrees and radians and get a feel for angles in radians."),
         ("$180^\\circ = \\pi$ радиан. Радиан руу $\\frac{\\pi}{180}$-ээр, градус руу $\\frac{180}{\\pi}$-аар үржүүлнэ.", "$180^\\circ = \\pi$ radians. Multiply by $\\frac{\\pi}{180}$ to get radians and by $\\frac{180}{\\pi}$ to get degrees."))


@A.kind("direct", 1, [(150,), (225,), (300,)])
def _(d):
    q = Q(d, 180)
    g = math.gcd(d, 180)
    return P(f"${dg(d)}$ өнцгийг радианаар илэрхийлээрэй. Хариуг $\\pi$-тэй, хураасан бутархайгаар бичээрэй.", f"Write ${dg(d)}$ in radians. Leave $\\pi$ in the answer and simplify the fraction.",
             m(q * PI), [(m(q), "no-pi"), (m(q * PI / 2), "full-turn"), (m(PI / q), "upside-down"), (m(2 * q * PI), "arith", ("$180$ биш, $90$-т хуваажээ.", "It was divided by $90$ instead of $180$."))],
             (f"${d} \\cdot \\frac{{\\pi}}{{180}} = \\frac{{{d}\\pi}}{{180}} = {pf(q)}$.",) * 2,
             (f"${d}$ нь $180$ градусын хэдэн хэсэг вэ?", f"What fraction of $180$ is ${d}$?"), [f"Eq({d}*pi/180, {S(q)}*pi)"])


@A.kind("direct", 1, [(7, 12), (11, 18), (4, 15)])
def _(p, q):
    d = Q(180 * p, q)
    return P(f"${pf(Q(p, q))}$ радиан хэдэн градус вэ?", f"How many degrees is ${pf(Q(p, q))}$ radians?",
             f"${dg(d)}$", [(f"${dg(2*d)}$", "full-turn"), (f"${dg(d/2)}$", "arith", ("$\\pi$-ийн оронд $90^\\circ$ тавьжээ.", "$\\pi$ was replaced by $90^\\circ$.")), (f"${dg(180*q/Q(p))}$" if (Q(180 * q, p)).q == 1 else f"${dg(180-d)}$", "upside-down" if Q(180 * q, p).q == 1 else "arith", WHY["upside-down"] if Q(180 * q, p).q == 1 else ("Энэ нь хагас эргэлт хүртэл дутуу өнцөг.", "That is the angle left over to make half a turn.")), (f"${dg(d+Q(180, q))}$", "arith")],
             (f"${pf(Q(p, q))} = \\frac{{{p} \\cdot 180^\\circ}}{{{q}}} = {dg(d)}$.",) * 2, ("$\\pi$-ийн оронд $180^\\circ$ гэж бодоорой.", "Replace $\\pi$ by $180^\\circ$."), [f"Eq({p}*pi/{q}*180/pi, {d})"])


@A.kind("figure", 1, [(8, 3), (12, 5), (10, 3)])
def _(n, k):
    v = Q(2 * k, n)
    step = 360 / n
    pts = {"O": (0, 0), **{f"p{i}": (4 * math.cos(math.radians(i * step)), 4 * math.sin(math.radians(i * step))) for i in range(n)}}
    fg = geo_fig(pts, [arc("O", 4, 0, k * step, sector=True, fill=True), circle("O", 4), *[seg("O", f"p{i}") for i in range(n)]], height=150)
    return P("Дугуйг тэнцүү секторуудад хуваажээ. Будсан хэсгийн төв өнцгийг радианаар олоорой.", "The circle is cut into equal sectors. Find the central angle of the shaded part in radians.",
             m(v * PI), [(m(v * PI / 2), "full-turn", ("Бүтэн эргэлт $\\pi$ биш, $2\\pi$.", "A full turn is $2\\pi$, not $\\pi$.")), (m(Q(k, n)), "no-pi", ("Энэ нь дугуйн хэдэн хэсэг будагдсаныг заана. $2\\pi$-ээр үржүүлэх үлджээ.", "That is the fraction of the circle that is shaded. It still has to be multiplied by $2\\pi$.")), (m((2 - v) * PI), "arith", ("Энэ нь будаагүй хэсгийн өнцөг.", "That is the angle of the part that is not shaded.")), (m(v), "no-pi")],
             (f"Нийт ${n}$ секторын ${k}$ нь будагдсан: $\\frac{{{k}}}{{{n}}} \\cdot 2\\pi = {pf(v)}$.", f"${k}$ of the ${n}$ sectors are shaded: $\\frac{{{k}}}{{{n}}} \\cdot 2\\pi = {pf(v)}$."),
             ("Нийт хэдэн сектор байна, хэд нь будагдсан бэ?", "How many sectors are there, and how many are shaded?"), [f"Eq(Rational({k},{n})*2*pi, {S(v)}*pi)"], fig=fg)


@A.kind("compare", 2, [("1", "60^\\circ", "\\frac{3\\pi}{10}", 1, PI / 3, 3 * PI / 10), ("100^\\circ", "\\frac{\\pi}{2}", "2", 5 * PI / 9, PI / 2, 2), ("\\pi", "3", "170^\\circ", PI, 3, 17 * PI / 18)])
def _(a, b, c, x, y, z):
    v = dict(zip("abc", map(sp.sympify, (x, y, z))))
    o = sorted(v, key=lambda t: float(v[t]))
    dgr = lambda t: f"{float(v[t]) * 180 / math.pi:.1f}".rstrip("0").rstrip(".")
    near = lambda t: ("\\approx" if v[t].is_Rational else "=")
    how = ", ".join(f"${t} {near(t)} {dgr(t)}^\\circ$" for t in "abc")
    un = lambda s, w: f"{s}$ {w}" if v["abc"[[a, b, c].index(s)]].is_Rational or "pi" in s else f"{s}$"
    return P(f"$a = {un(a, 'радиан')}, $b = {un(b, 'радиан')}, $c = {un(c, 'радиан')}. $a$, $b$, $c$ өнцгийг $<$ тэмдгээр өсөх дарааллаар бичээрэй. $1$ радиан ойролцоогоор $57.3^\\circ$.",
             f"$a = {un(a, 'radian' if a == '1' else 'radians')}, $b = {un(b, 'radians')}, $c = {un(c, 'radians')}. Write the angles $a$, $b$, $c$ in increasing order with $<$ signs. $1$ radian is about $57.3^\\circ$.",
             ch(o), orders(o), (how + ".",) * 2, ("Гурвууланг нь градус болгоорой.", "Turn all three into degrees."), [f"{sp.sstr(v[o[0]])} < {sp.sstr(v[o[1]])}", f"{sp.sstr(v[o[1]])} < {sp.sstr(v[o[2]])}"])


@A.kind("recall", 2, [((1, 4), (1, 3)), ((1, 6), (3, 8)), ((2, 5), (1, 15))])
def _(p, q):
    p, q = Q(*p), Q(*q)
    v = 1 - p - q
    return P(f"Гурвалжны хоёр өнцөг ${pf(p)}$ ба ${pf(q)}$ радиан. Гурав дахь өнцгийг радианаар олоорой.", f"Two angles of a triangle are ${pf(p)}$ and ${pf(q)}$ radians. Find the third angle in radians.",
             m(v * PI), [(m((p + q) * PI), "arith", ("Энэ нь өгсөн хоёр өнцгийн нийлбэр.", "That is the sum of the two given angles.")), (m((2 - p - q) * PI), "full-turn", ("Гурвалжны өнцгүүдийн нийлбэр $2\\pi$ биш, $\\pi$.", "The angles of a triangle add up to $\\pi$, not $2\\pi$.")), (m(v), "no-pi"), (m((v + q) * PI), "arith", ("Зөвхөн нэг өнцгийг хасжээ.", "Only one of the angles was subtracted."))],
             (f"$\\pi - {pf(p)} - {pf(q)} = {pf(v)}$.",) * 2, ("Гурвалжны өнцгүүдийн нийлбэр хэдэн радиан вэ?", "How many radians do the angles of a triangle add up to?"), [f"Eq(pi - {S(p)}*pi - {S(q)}*pi, {S(v)}*pi)"])


@A.kind("find-the-mistake", 3, [(2,), (3,), (5,)])
def _(n):
    return P(f"Сувд ${n}$ радианыг ${dg(180*n)}$ гэж хөрвүүлжээ. Зөв хариуг градусаар, $\\pi$-г нь үлдээж бичээрэй.", f"Suvd converted ${n}$ radians to ${dg(180*n)}$. Write the correct answer in degrees, leaving $\\pi$ in it.",
             f"${F(180*n, chr(92)+'pi')}^\\circ$", [(f"${180*n}\\pi^\\circ$", "upside-down", ("$\\pi$-д хуваах ёстой, үржүүлэхгүй.", "It has to be divided by $\\pi$, not multiplied.")), (f"${F(f'{n}'+chr(92)+'pi', 180)}^\\circ$", "upside-down", ("Энэ нь градусыг радиан болгох үйлдэл. Эсрэг нь хэрэгтэй.", "That turns degrees into radians. The opposite is needed.")), (f"${F(360*n, chr(92)+'pi')}^\\circ$", "full-turn")],
             (f"Сувд $1$ радианыг $\\pi$ радиантай андуурчээ. ${n} \\cdot \\frac{{180^\\circ}}{{\\pi}} = {F(180*n, chr(92)+'pi')}^\\circ$.", f"Suvd took $1$ radian for $\\pi$ radians. ${n} \\cdot \\frac{{180^\\circ}}{{\\pi}} = {F(180*n, chr(92)+'pi')}^\\circ$."),
             ("Нэг радиан хэдэн градус вэ? $180^\\circ$ биш.", "How many degrees is one radian? It is not $180^\\circ$."), [f"Eq({n}*180/pi*pi/180, {n})", f"Ne({n}*180/pi, {180*n})"])


@A.kind("explain", 2, [(3, 2, "\\frac{\\pi}{2} \\approx 1.57", "\\pi \\approx 3.14"), (4, 3, "\\pi \\approx 3.14", "\\frac{3\\pi}{2} \\approx 4.71"), (5, 4, "\\frac{3\\pi}{2} \\approx 4.71", "2\\pi \\approx 6.28")])
def _(t, q, lo, hi):
    return P(f"${t}$ радиан өнцгийн цэг нэгж тойргийн аль мөчид байх вэ? Мөчийн дугаарыг араб тоогоор бичээрэй.", f"In what quadrant is the point of the angle of ${t}$ radians on the unit circle? Write its number as an ordinary digit.",
             f"${q}$", [("$1$", "full-turn", (f"${t}$ градус биш, ${t}$ радиан гэдгийг анхаараарай.", f"The angle is ${t}$ radians, not ${t}$ degrees."))] + [(f"${k}$", "other-quadrant", ("$\\frac{\\pi}{2}$, $\\pi$, $\\frac{3\\pi}{2}$ тоонуудын ойролцоо утгатай жишээрэй.", "Compare it with the approximate values of $\\frac{\\pi}{2}$, $\\pi$ and $\\frac{3\\pi}{2}$.")) for k in (2, 3, 4) if k != q],
             (f"${lo}$, ${hi}$. ${t}$ нь энэ хоёрын хооронд байна.", f"${lo}$ and ${hi}$. ${t}$ lies between them."),
             ("Мөчүүдийн хил $\\frac{\\pi}{2}$, $\\pi$, $\\frac{3\\pi}{2}$ ойролцоогоор хэд вэ?", "Roughly how big are the borders $\\frac{\\pi}{2}$, $\\pi$ and $\\frac{3\\pi}{2}$?"), [f"{t} > {q-1}*pi/2", f"{t} < {q}*pi/2"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нумын урт", "Arc length"),
         ("Өнцөг радианаар байвал нумын урт $s = r\\theta$.", "With the angle in radians, the arc length is $s = r\\theta$."),
         ("$s = r\\theta$ томьёоноос нум, радиус, өнцгийг олох.", "Use $s = r\\theta$ to find an arc, a radius or an angle."),
         ("Өнцгийг радиан болгоод радиусаар үржүүлнэ.", "Turn the angle into radians, then multiply by the radius."))
CM, KM, MT = ("см", "cm"), ("км", "km"), ("м", "m")


def un(v, u):
    t = v if isinstance(v, str) else L(v)
    return f"${t}$ {u[0]}", f"${t}$ {u[1]}"


@B.kind("direct", 1, [(12, 75), (18, 50), (9, 140)])
def _(r, d):
    v = r * rad(d)
    return P(f"Радиус нь ${r}$ см тойргийн ${dg(d)}$ төв өнцөгт харгалзах нумын уртыг олоорой. $\\pi$-г үлдээж бичээрэй.",
             f"A circle has radius ${r}$ cm. Find the length of the arc cut off by a central angle of ${dg(d)}$. Leave $\\pi$ in the answer.",
             un(v, CM), [(un(r * d, CM), "degrees-in-arc"), (un(v / PI, CM), "no-pi"), (un(2 * v, CM), "arith", ("Диаметрийг биш, радиусыг үржүүлнэ.", "Multiply by the radius, not by the diameter.")), (un(v / 2, CM), "full-turn")],
             (f"$\\theta = {L(rad(d))}$, $s = {r} \\cdot {L(rad(d))} = {L(v)}$ см.", f"$\\theta = {L(rad(d))}$, $s = {r} \\cdot {L(rad(d))} = {L(v)}$ cm."),
             ("Эхлээд өнцгийг радиан болгоорой.", "First turn the angle into radians."), [f"Eq({r}*{d}*pi/180, {sp.sstr(v)})"])


@B.kind("figure", 2, [(6, 15), (8, 12), (5, 9)])
def _(r, s):
    v = Q(s, r)
    t = float(v)
    k = 5 / r
    pts = {"O": (0, 0), "A": (5, 0), "B": (5 * math.cos(t), 5 * math.sin(t)), "p": (5.2 * math.cos(t / 2 - 0.05), 5.2 * math.sin(t / 2 - 0.05)), "q": (5.2 * math.cos(t / 2 + 0.05), 5.2 * math.sin(t / 2 + 0.05))}
    fg = tuple(geo_fig(pts, [arc("O", 5, 0, math.degrees(t), sector=True, fill=True), seg("O", "A", f"{r} {CM[i]}"), seg("p", "q", f"{s} {CM[i]}", bare=True), ang("O", "A", "B", "θ")], show=("O",), height=160) for i in (0, 1))
    return P("Секторын радиус ба нумын уртыг зурагт өгчээ. $\\theta$ өнцгийг радианаар олж, аравтын бутархайгаар бичээрэй.", "The figure gives the radius and the arc of a sector. Find the angle $\\theta$ in radians, as a decimal.",
             f"${t:g}$", [(f"${rat(1/v)}$", "upside-down"), (f"${r*s}$", "arith", ("Үржүүлэхийн оронд хуваана.", "Divide instead of multiplying.")), (f"${t:g}\\pi$", "no-pi", ("$\\theta = \\frac{s}{r}$ хуваалтад $\\pi$ орохгүй.", "No $\\pi$ appears in $\\theta = \\frac{s}{r}$.")), (f"${s-r}$", "arith", ("Хасахын оронд хуваана.", "Divide instead of subtracting."))],
             (f"$\\theta = \\frac{{s}}{{r}} = \\frac{{{s}}}{{{r}}} = {t:g}$ радиан.", f"$\\theta = \\frac{{s}}{{r}} = \\frac{{{s}}}{{{r}}} = {t:g}$ radians."),
             ("Нум нь радиусаас хэд дахин урт вэ?", "How many times as long as the radius is the arc?"), [f"Eq({r}*{S(v)}, {s})"], fig=fg)


@B.kind("reverse", 2, [(40, 10), (75, 5), (54, 12)])
def _(d, k):
    s = k * PI
    r = s / rad(d)
    return P(f"${dg(d)}$ төв өнцөгт харгалзах нумын урт ${L(s)}$ см. Тойргийн радиусыг олоорой.", f"A central angle of ${dg(d)}$ cuts off an arc of length ${L(s)}$ cm. Find the radius of the circle.",
             un(r, CM), [(un(r * 2, CM), "arith", ("Энэ нь диаметр.", "That is the diameter.")), (un(r / 2, CM), "full-turn", ("Энэ нь радиусын хагас. Өнцгийг радиан болгосноо шалгаарай.", "That is half of the radius. Check the angle in radians.")), (un(r * PI, CM), "no-pi", ("Өнцгийг радиан болгоход гарах $\\pi$ нумын $\\pi$-тэй хураагдана.", "The $\\pi$ of the angle in radians cancels the $\\pi$ of the arc.")), (un(k * rad(d), CM), "upside-down", ("Нумын уртыг өнцөгт хуваана, үржүүлэхгүй.", "Divide the arc by the angle, do not multiply."))],
             (f"$\\theta = {L(rad(d))}$, $r = {L(s)} \\div {L(rad(d))} = {L(r)}$ см.", f"$\\theta = {L(rad(d))}$, $r = {L(s)} \\div {L(rad(d))} = {L(r)}$ cm."),
             ("$s = r\\theta$ томьёоноос $r$-ийг илэрхийлээрэй.", "Solve $s = r\\theta$ for $r$."), [f"Eq({sp.sstr(r)}*{d}*pi/180, {k}*pi)"])


@B.kind("multi-step", 3, [(5, 18), (4, 14), (10, 44)])
def _(r, p):
    v = Q(p - 2 * r, r)
    return P(f"Секторын радиус ${r}$ см, периметр ${p}$ см. Төв өнцгийг радианаар олж, аравтын бутархайгаар бичээрэй.", f"A sector has radius ${r}$ cm and perimeter ${p}$ cm. Find its central angle in radians, as a decimal.",
             f"${float(v):g}$", [(f"${float(Q(p, r)):g}$", "arith", ("Периметрт хоёр радиус бас орно. Тэднийг хасаагүй байна.", "The perimeter also holds two radii, and they were not subtracted.")), (f"${float(Q(p-r, r)):g}$", "arith", ("Зөвхөн нэг радиус хасжээ.", "Only one radius was subtracted.")), (f"${p-2*r}$", "arith", ("Энэ нь нумын урт. Радиуст хуваах үлджээ.", "That is the length of the arc. It still has to be divided by the radius.")), (f"${rat(1/v)}$", "upside-down")],
             (f"Нум: ${p} - 2 \\cdot {r} = {p-2*r}$ см. $\\theta = \\frac{{{p-2*r}}}{{{r}}} = {float(v):g}$.", f"Arc: ${p} - 2 \\cdot {r} = {p-2*r}$ cm. $\\theta = \\frac{{{p-2*r}}}{{{r}}} = {float(v):g}$."),
             ("Секторын хил ямар гурван хэсгээс тогтох вэ?", "What three pieces make up the border of a sector?"), [f"Eq(2*{r} + {r}*{S(v)}, {p})"])


@B.kind("figure", 3, [(4, (3, 2), 6), (5, (4, 5), 8), (6, (1, 2), 4)])
def _(r1, q, r2):
    q = Q(*q)
    v = q * r1 / r2
    k = 6 / (r1 + r2)
    pts = {"A": (0, 0), "B": ((r1 + r2) * k, 0), "a": (0, r1 * k), "b": ((r1 + r2) * k, r2 * k)}
    fg = tuple(geo_fig(pts, [circle("A", r1 * k), circle("B", r2 * k), seg("A", "a", f"{r1} {CM[i]}"), seg("B", "b", f"{r2} {CM[i]}")], show=("A", "B"), height=210) for i in (0, 1))
    return P(f"Хоёр араа шүргэлцэн, гулсахгүй эргэнэ. $A$ араа ${pf(q)}$ радиан эргэхэд $B$ араа хэдэн радиан эргэх вэ?", f"Two gears touch and turn without slipping. Gear $A$ turns through ${pf(q)}$ radians. Through how many radians does gear $B$ turn?",
             m(v * PI), [(m(q * r2 / r1 * PI), "upside-down", ("Радиусуудын харьцааг урвуу авчээ. Том араа бага өнцгөөр эргэнэ.", "The ratio of the radii is upside down. The larger gear turns through the smaller angle.")), (m(q * PI), "arith", ("Өнцөг биш, нумын урт нь тэнцүү байна.", "It is the arcs that are equal, not the angles.")), (m(q * r1 * PI), "arith", ("Энэ нь шүргэлцсэн нумын урт. Хоёр дахь радиуст хуваах үлджээ.", "That is the length of the arc in contact. It still has to be divided by the second radius.")), (m(v), "no-pi")],
             (f"Шүргэлцэх нум: ${r1} \\cdot {pf(q)} = {L(q*r1*PI)}$ см. $B$ араа: ${L(q*r1*PI)} \\div {r2} = {L(v*PI)}$.", f"Arc in contact: ${r1} \\cdot {pf(q)} = {L(q*r1*PI)}$ cm. Gear $B$: ${L(q*r1*PI)} \\div {r2} = {L(v*PI)}$."),
             ("Хоёр арааны шүргэлцсэн нумууд ижил урттай.", "The arcs that pass the point of contact have the same length."), [f"Eq({r1}*{S(q)}*pi, {r2}*{S(v)}*pi)"], fig=fg)


@B.kind("modelling", 2, [(9,), (18,), (27,)])
def _(d):
    v = 6400 * rad(d)
    return P(f"Онгоц нэг уртрагийн дагуу яг хойшоо нисэж, өргөрөг нь ${dg(d)}$-аар өөрчлөгдөв. Дэлхийн радиусыг $6400$ км гэж аваад, газрын гадаргуу дагуу хэдэн километр зам туулсныг $\\pi$-тэй бичээрэй.",
             f"A plane flies due north along one meridian and its latitude changes by ${dg(d)}$. Take the radius of the Earth as $6400$ km. How many kilometres along the surface is that? Leave $\\pi$ in the answer.",
             un(v, KM), [(un(v / 2, KM), "full-turn"), (un(v * 2, KM), "arith", ("Диаметрийг биш, радиусыг үржүүлнэ.", "Multiply by the radius, not by the diameter.")), (un(6400 * d, KM), "degrees-in-arc"), (un(v / PI, KM), "no-pi")],
             (f"$\\theta = {L(rad(d))}$, $s = 6400 \\cdot {L(rad(d))} = {L(v)}$ км.", f"$\\theta = {L(rad(d))}$, $s = 6400 \\cdot {L(rad(d))} = {L(v)}$ km."),
             ("Зам нь Дэлхийн төвөөс харахад энэ өнцөгт харгалзах нум болно.", "The route is an arc, and this is its angle at the centre of the Earth."), [f"Eq(6400*{d}*pi/180, {sp.sstr(v)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Нэгж тойрог", "The unit circle"),
         ("$\\theta$ өнцгийн цэгийн координат нь $(\\cos\\theta,\\ \\sin\\theta)$.", "The point of the angle $\\theta$ has coordinates $(\\cos\\theta,\\ \\sin\\theta)$."),
         ("Косинус ба синусыг цэгийн координатаар унших, тэмдгийг мөчөөр нь тогтоох.", "Read cosine and sine as coordinates and find their signs from the quadrant."),
         ("Өнцгийг $x$ тэнхлэгийн эерэг хагасаас цагийн зүүний эсрэг хэмжинэ. $\\cos$ нь $x$, $\\sin$ нь $y$.", "Measure the angle anticlockwise from the positive $x$-axis. $\\cos$ is $x$ and $\\sin$ is $y$."))


@C.kind("recall", 1, [((-1, 2), 270), ((3, 1), 180), ((5, 2), 90)])
def _(q, d):
    q = Q(*q)
    c, s = co(d), si(d)
    return P(f"Нэгж тойрог дээрх ${pf(q)}$ радиан өнцгийн цэгийн координатыг бичээрэй.", f"Write the coordinates of the point of the angle ${pf(q)}$ radians on the unit circle.",
             f"${pr(c, s)}$", [(f"${pr(-c, -s)}$", "sign", ("Энэ нь тойргийн эсрэг талын цэг.", "That is the point on the opposite side of the circle.")), *[(f"${pr(k * s, k * c)}$", "swap-xy", ("Энэ цэг дөрөвний нэг эргэлтээр зөрж байна. Косинус нь $x$, синус нь $y$ координат.", "This point is a quarter turn away. Cosine is the $x$ coordinate and sine is the $y$ coordinate.")) for k in (1, -1)]],
             (f"${pf(q)}$ өнцгийн цэг ${dg(d)}$ өнцгийн цэгтэй давхцана. Энэ нь ${pr(c, s)}$.", f"The angle ${pf(q)}$ ends at the same point as ${dg(d)}$, which is ${pr(c, s)}$."),
             ("Бүтэн эргэлт $2\\pi$. Сөрөг өнцгийг цагийн зүүний дагуу эргүүлнэ.", "A full turn is $2\\pi$. A negative angle turns clockwise."), [f"Eq(cos({S(q)}*pi), {c})", f"Eq(sin({S(q)}*pi), {s})"])


@C.kind("figure", 1, [("0.6", "0.8", 2, "cos"), ("0.96", "0.28", 4, "sin"), ("0.8", "0.6", 3, "sin")])
def _(x, y, q, f):
    X, Y = float(x) * (-1 if q in (2, 3) else 1), float(y) * (-1 if q in (3, 4) else 1)
    ans = X if f == "cos" else Y
    t = math.degrees(math.atan2(Y, X)) % 360
    oth = Y if f == "cos" else X
    n = lambda v: f"${v:g}$"
    up = seg("O", "v", y, color="accent") if X < 0 else seg("h", "P", y, color="accent")
    fg = circ({"P": t}, [seg("O", "P"), seg("O", "h", x, color="accent"), up, *([seg("h", "P"), seg("v", "P")] if X < 0 else []), arc("O", 0.9, 0, t)], show=("P",), extra={"h": (4 * X, 0), "v": (0, 4 * Y)}, height=210)
    return P(f"Зурагт нэгж тойрог ба $\\theta$ өнцгийн $P$ цэгийг өгчээ. Зураг дээрх тоонууд нь хэрчмийн урт. $\\{f}\\theta$-г олоорой.", f"The figure shows the unit circle and the point $P$ of the angle $\\theta$. The numbers in it are lengths of segments. Find $\\{f}\\theta$.",
             n(ans), [(n(-ans), "sign", ("Урт эерэг ч координат сөрөг байж болно.", "The length is positive, but the coordinate can be negative.")), (n(oth), "swap-xy"), (n(-oth), "swap-xy"), (n(round(abs(X) + abs(Y), 2)), "arith", ("Уртуудыг нэмэхгүй. Нэг координатыг л уншина.", "Do not add the lengths. Read just one coordinate."))],
             (f"$P$ цэгийн координат $({X:g},\\ {Y:g})$. Иймд $\\{f}\\theta = {ans:g}$.", f"$P$ is the point $({X:g},\\ {Y:g})$, so $\\{f}\\theta = {ans:g}$."),
             ("$P$ цэгийн хоёр координатыг тэмдэгтэй нь бичээрэй.", "Write both coordinates of $P$ with their signs."), [f"Eq(Rational('{x}')**2 + Rational('{y}')**2, 1)", f"Eq({'Rational(' + repr(f'{ans:g}') + ')'}, {'-' if ans < 0 else ''}Rational('{x if f == 'cos' else y}'))"], fig=fg)


@C.kind("stripped-drill", 1, [("\\sin\\theta < 0", "\\cos\\theta > 0", 4), ("\\sin\\theta \\cdot \\cos\\theta > 0", "\\cos\\theta < 0", 3), ("\\sin\\theta \\cdot \\cos\\theta < 0", "\\sin\\theta > 0", 2)])
def _(a, b, q):
    s = {1: "+", 2: "+", 3: "-", 4: "-"}[q]
    c = {1: "+", 2: "-", 3: "-", 4: "+"}[q]
    e = {4: ["sin(-pi/4) < 0", "cos(-pi/4) > 0"], 3: ["sin(5*pi/4)*cos(5*pi/4) > 0", "cos(5*pi/4) < 0"], 2: ["sin(3*pi/4)*cos(3*pi/4) < 0", "sin(3*pi/4) > 0"]}[q]
    w = {1: (QD[1] + " мөчид синус, косинус хоёул эерэг.", "In quadrant " + QD[1] + " both sine and cosine are positive."), 2: (QD[2] + " мөчид синус эерэг, косинус сөрөг.", "In quadrant " + QD[2] + " sine is positive and cosine is negative."),
         3: (QD[3] + " мөчид синус, косинус хоёул сөрөг.", "In quadrant " + QD[3] + " both sine and cosine are negative."), 4: (QD[4] + " мөчид синус сөрөг, косинус эерэг.", "In quadrant " + QD[4] + " sine is negative and cosine is positive.")}
    return P(f"${a}$ ба ${b}$. $\\theta$ өнцгийн цэг аль мөчид байх вэ? Мөчийн дугаарыг араб тоогоор бичээрэй.", f"${a}$ and ${b}$. In what quadrant is the point of the angle $\\theta$? Write its number as an ordinary digit.",
             f"${q}$", [(f"${k}$", "other-quadrant", w[k]) for k in (1, 2, 3, 4) if k != q], w[q], ("$\\cos\\theta$ нь $x$, $\\sin\\theta$ нь $y$ координат. Тэмдэг тус бүрийг тогтоогоорой.", "$\\cos\\theta$ is $x$ and $\\sin\\theta$ is $y$. Decide each sign."), e)


@C.kind("multi-step", 2, [("1000^\\circ", "280^\\circ", ["-80^\\circ", "100^\\circ", "80^\\circ"], "1000^\\circ - 2 \\cdot 360^\\circ = 280^\\circ", Q(1000, 180), Q(280, 180)),
                          ("-\\frac{17\\pi}{6}", "\\frac{7\\pi}{6}", ["-\\frac{5\\pi}{6}", "\\frac{\\pi}{6}", "\\frac{5\\pi}{6}"], "-\\frac{17\\pi}{6} + 2 \\cdot 2\\pi = \\frac{7\\pi}{6}", Q(-17, 6), Q(7, 6)),
                          ("\\frac{29\\pi}{4}", "\\frac{5\\pi}{4}", ["-\\frac{3\\pi}{4}", "\\frac{\\pi}{4}", "\\frac{3\\pi}{4}"], "\\frac{29\\pi}{4} - 3 \\cdot 2\\pi = \\frac{5\\pi}{4}", Q(29, 4), Q(5, 4))])
def _(t, v, w, how, a, b):
    full = "360^\\circ" if "circ" in t else "2\\pi"
    lo = "0^\\circ" if "circ" in t else "0"
    fb = [("Цэг нь зөв, гэхдээ өнцөг заасан завсарт алга.", "The point is right, but the angle is outside the given interval."), ("Бүтэн эргэлт биш, хагас эргэлт хасаж эсвэл нэмжээ.", "A half turn was added or taken away, not a whole turn."), ("Энэ өнцгийн цэг өөр газар байна.", "The point of this angle is somewhere else.")]
    return P(f"${t}$ өнцөг ба $\\theta$ өнцгийн цэг нэгж тойрог дээр давхцана. ${lo} \\le \\theta < {full}$ бол $\\theta$-г олоорой.", f"On the unit circle the angle ${t}$ and the angle $\\theta$ have the same point. Find $\\theta$ if ${lo} \\le \\theta < {full}$.",
             f"${v}$", [(f"${x}$", "arith", f) for x, f in zip(w, fb)], (f"${how}$.",) * 2,
             (f"Бүтэн эргэлтийг, өөрөөр хэлбэл ${full}$-{'ыг' if 'circ' in full else 'г'}, хэд хэдэн удаа хасаж эсвэл нэмээрэй.", f"Add or take away whole turns of ${full}$."), [f"Eq(cos({S(a)}*pi), cos({S(b)}*pi))", f"Eq(sin({S(a)}*pi), sin({S(b)}*pi))", f"Eq(Mod({S(a)}, 2), {S(b)})"])


@C.kind("reverse", 2, [("x", -5, -12, 13), ("y", -15, 8, 17), ("x", 20, -21, 29)])
def _(k, x, y, r):
    X, Y = Q(x, r), Q(y, r)
    known, ans = (X, Y) if k == "x" else (Y, X)
    o = "y" if k == "x" else "x"
    pos = QD[(2 if y > 0 else 3) if x < 0 else 4]
    p = f"({rat(X)},\\ y)" if k == "x" else f"(x,\\ {rat(Y)})"
    return P(f"${p}$ цэг нэгж тойргийн {pos} мөчид байна. ${o}$-ийг бутархайгаар олоорой.", f"The point ${p}$ is on the unit circle in quadrant {pos}. Find ${o}$ as a fraction.",
             f"${rat(ans)}$", [(f"${rat(-ans)}$", "sign"), (f"${rat(1-abs(known))}$", "arith", ("Координатуудын нийлбэр биш, квадратуудынх нь нийлбэр $1$ байна.", "It is the squares of the coordinates that add up to $1$, not the coordinates.")), (f"${rat(1-known**2)}$", "arith", (f"Энэ нь ${o}^2$. Язгуур авч, тэмдгийг нь тавина.", f"That is ${o}^2$. Take the root and give it a sign.")), (f"${rat(-(1-abs(known)))}$", "arith", ("Координатуудын нийлбэр биш, квадратуудынх нь нийлбэр $1$ байна.", "It is the squares of the coordinates that add up to $1$, not the coordinates."))],
             (f"${o}^2 = 1 - {rat(known**2)} = {rat(ans**2)}$. {pos} мөчид ${o} {'<' if ans < 0 else '>'} 0$ тул ${o} = {rat(ans)}$.", f"${o}^2 = 1 - {rat(known**2)} = {rat(ans**2)}$. In quadrant {pos}, ${o} {'<' if ans < 0 else '>'} 0$, so ${o} = {rat(ans)}$."),
             ("$x^2 + y^2 = 1$ тэгшитгэлд орлуулаарай.", "Substitute into $x^2 + y^2 = 1$."), [f"Eq({S(X)}**2 + {S(Y)}**2, 1)"])


@C.kind("figure", 2, [((70, 160, 250), "sin"), ((20, 140, 280), "cos"), ((130, 215, 345), "sin")])
def _(ds, f):
    fn = math.sin if f == "sin" else math.cos
    v = dict(zip("abc", (fn(math.radians(d)) for d in ds)))
    o = sorted(v, key=v.get)
    fg = circ(dict(zip("ABC", ds)), [seg("O", p) for p in "ABC"], show=("A", "B", "C"))
    nm = {"sin": ("синус", "sine", "өндрөөр", "height"), "cos": ("косинус", "cosine", "хэвтээ байрлалаар", "position from left to right")}[f]
    return P(f"$A$, $B$, $C$ цэгүүд нэгж тойрог дээр байна. $a$, $b$, $c$ нь харгалзан $A$, $B$, $C$ цэгийн өнцгийн {nm[0]}. $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
             f"The points $A$, $B$ and $C$ are on the unit circle. Let $a$, $b$, $c$ be the {nm[1]}s of the angles whose points are $A$, $B$, $C$, in that order. Write $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), orders(o, (f"{nm[0].capitalize()}ыг өнцгийн хэмжээгээр биш, цэгийн {nm[2]} жишнэ.", f"Compare the {nm[1]} by the {nm[3]} of the point, not by the size of the angle.")),
             (f"{nm[0].capitalize()} нь цэгийн ${'y' if f == 'sin' else 'x'}$ координат. Цэгүүдийг {nm[2]} нь жишвэл {ch(o)}.", f"The {nm[1]} is the ${'y' if f == 'sin' else 'x'}$ coordinate. Comparing the {nm[3]} of the points gives {ch(o)}."),
             (f"{nm[0].capitalize()} аль координат вэ?", f"What coordinate is the {nm[1]}?"), [f"{f}({ds['abc'.index(o[0])]}*pi/180) < {f}({ds['abc'.index(o[1])]}*pi/180)", f"{f}({ds['abc'.index(o[1])]}*pi/180) < {f}({ds['abc'.index(o[2])]}*pi/180)"], fig=fg)


@C.kind("explain", 3, [("\\theta + 180^\\circ", ("-p", "-q")), ("180^\\circ - \\theta", ("-p", "q")), ("\\theta + 90^\\circ", ("-q", "p"))])
def _(t, v):
    al = [("-p", "-q"), ("-p", "q"), ("p", "-q"), ("-q", "p"), ("q", "p")]
    fb = {("-p", "-q"): ("Ийм хувиргалт цэгийг эх цэгийн нөгөө талд гаргана. Энэ нь $\\theta + 180^\\circ$ өнцгийнх.", "That puts the point on the other side of the origin. It belongs to $\\theta + 180^\\circ$."),
          ("-p", "q"): ("Энэ нь $y$ тэнхлэгийн хувьд тэгш хэмтэй цэг, $180^\\circ - \\theta$ өнцгийнх.", "That is the mirror image in the $y$-axis. It belongs to $180^\\circ - \\theta$."),
          ("p", "-q"): ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэмтэй цэг, $-\\theta$ өнцгийнх.", "That is the mirror image in the $x$-axis. It belongs to $-\\theta$."),
          ("-q", "p"): ("Энэ нь дөрөвний нэг эргэлт, $\\theta + 90^\\circ$ өнцгийнх.", "That is a quarter turn. It belongs to $\\theta + 90^\\circ$."),
          ("q", "p"): ("Энэ нь $90^\\circ - \\theta$ өнцгийн цэг.", "That is the point of $90^\\circ - \\theta$.")}
    why = {"\\theta + 180^\\circ": ("Хагас эргэлт цэгийг эх цэгийн нөгөө талд аваачна. Хоёр координат хоёул тэмдгээ сольно.", "Half a turn takes the point to the other side of the origin, so both coordinates change sign."),
           "180^\\circ - \\theta": ("Хоёр цэг $y$ тэнхлэгийн хувьд тэгш хэмтэй. Зөвхөн $x$ координат тэмдгээ сольно.", "The two points are mirror images in the $y$-axis, so only the $x$ coordinate changes sign."),
           "\\theta + 90^\\circ": ("Дөрөвний нэг эргэлтээр $(1,\\ 0)$ нь $(0,\\ 1)$, $(0,\\ 1)$ нь $(-1,\\ 0)$ болно. Иймд $(p,\\ q)$ нь $(-q,\\ p)$ болно.", "A quarter turn takes $(1,\\ 0)$ to $(0,\\ 1)$ and $(0,\\ 1)$ to $(-1,\\ 0)$, so $(p,\\ q)$ goes to $(-q,\\ p)$.")}[t]
    chk = {"\\theta + 180^\\circ": ["Eq(cos(pi/6+pi), -cos(pi/6))", "Eq(sin(pi/6+pi), -sin(pi/6))"], "180^\\circ - \\theta": ["Eq(cos(pi-pi/6), -cos(pi/6))", "Eq(sin(pi-pi/6), sin(pi/6))"], "\\theta + 90^\\circ": ["Eq(cos(pi/6+pi/2), -sin(pi/6))", "Eq(sin(pi/6+pi/2), cos(pi/6))"]}[t]
    s = lambda z: f"$({z[0]},\\ {z[1]})$"
    return P(f"Нэгж тойрог дээрх $\\theta$ өнцгийн цэг $(p,\\ q)$. ${t}$ өнцгийн цэгийн координатыг $p$ ба $q$-гээр илэрхийлээрэй.", f"The point of the angle $\\theta$ on the unit circle is $(p,\\ q)$. Write the coordinates of the point of ${t}$ in terms of $p$ and $q$.",
             s(v), [(s(z), "sign", fb[z]) for z in al if z != v], why, ("$\\theta = 30^\\circ$ гэж зураад хоёр цэгийг жишээрэй.", "Draw it for $\\theta = 30^\\circ$ and compare the two points."), chk)


@C.kind("reverse", 3, [("sin", 40, 140), ("cos", 70, 290), ("sin", 250, 290)])
def _(f, a, v):
    w = [360 - a, 180 - a if a < 180 else a - 180, 180 + a if a < 180 else 360 - a, 90 + a if a < 180 else a - 90]
    ax = "y" if f == "sin" else "x"
    pr_ = {"sin": ("өндөр", "height"), "cos": ("$x$ координат", "$x$ coordinate")}[f]
    fb = ("Энэ өнцгийн цэгийн " + pr_[0] + " өөр байна.", "The point of this angle has a different " + pr_[1] + ".")
    return P(f"$\\{f}\\theta = \\{f} {dg(a)}$, $0^\\circ \\le \\theta < 360^\\circ$ ба $\\theta \\ne {dg(a)}$. $\\theta$-г олоорой.", f"$\\{f}\\theta = \\{f} {dg(a)}$, where $0^\\circ \\le \\theta < 360^\\circ$ and $\\theta \\ne {dg(a)}$. Find $\\theta$.",
             f"${dg(v)}$", [(f"${dg(z)}$", "sign", fb) for z in w if z != v and 0 <= z < 360],
             (f"Ижил {pr_[0]}тэй хоёр цэг ${ax}$ тэнхлэгийн хувьд тэгш хэмтэй байрлана. Нөгөө нь ${dg(v)}$." if f == "sin" else f"$x$ координат нь ижил хоёр цэг $x$ тэнхлэгийн хувьд тэгш хэмтэй байрлана. Нөгөө нь ${dg(v)}$.",
              f"Two points with the same {pr_[1]} are mirror images in the ${ax}$-axis. The other one is at ${dg(v)}$."),
             (f"Тойрог дээр {'ижил өндөртэй' if f == 'sin' else 'нэг босоо шулуун дээр орших'} хоёр цэгийг зураарай.", f"Draw the two points of the circle {'at the same height' if f == 'sin' else 'on one vertical line'}."), [f"Eq({f}({v}*pi/180), {f}({a}*pi/180))"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Онцгой өнцөг", "Special angles"),
         ("Утгыг жишиг өнцөг, тэмдгийг мөч өгнө. Хариуг яг утгаар, язгууртай нь бичээрэй.", "The reference angle gives the size and the quadrant gives the sign. Write exact values, with roots."),
         ("$30^\\circ$, $45^\\circ$, $60^\\circ$-ын утгаар бүх мөчийн яг утгыг олох.", "Use the values at $30^\\circ$, $45^\\circ$ and $60^\\circ$ to find exact values in every quadrant."),
         ("$\\sin 30^\\circ = \\frac{1}{2}$, $\\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$, $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$. Косинусынх эсрэг дараалалтай.", "$\\sin 30^\\circ = \\frac{1}{2}$, $\\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$, $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$. The cosines go the other way."))


@D.kind("direct", 1, [(0,), (1,), (2,)])
def _(i):
    e, v, how, w, c = [
        ("2\\sin 60^\\circ \\cdot \\cos 30^\\circ", "\\frac{3}{2}", "2 \\cdot \\frac{\\sqrt{3}}{2} \\cdot \\frac{\\sqrt{3}}{2} = \\frac{3}{2}",
         [("\\frac{1}{2}", "special-swap"), ("\\frac{3}{4}", "arith", ("Өмнөх $2$ коэффициентыг мартжээ.", "The factor $2$ in front was forgotten.")), ("\\sqrt{3}", "arith", ("Язгууруудыг үржүүлээгүй байна.", "The two roots were not multiplied."))], "Eq(2*sin(pi/3)*cos(pi/6), Rational(3,2))"),
        ("4\\sin 45^\\circ \\cdot \\cos 45^\\circ", "2", "4 \\cdot \\frac{\\sqrt{2}}{2} \\cdot \\frac{\\sqrt{2}}{2} = 2",
         [("1", "arith", ("$\\frac{\\sqrt{2}}{2} \\cdot \\frac{\\sqrt{2}}{2} = \\frac{1}{2}$. Үүнийг $4$-өөр үржүүлнэ.", "$\\frac{\\sqrt{2}}{2} \\cdot \\frac{\\sqrt{2}}{2} = \\frac{1}{2}$, and this is multiplied by $4$.")), ("2\\sqrt{2}", "arith", ("Зөвхөн нэг утгыг үржүүлжээ.", "Only one of the two values was used.")), ("4", "arith", ("$\\sin 45^\\circ$ нь $1$ биш.", "$\\sin 45^\\circ$ is not $1$."))], "Eq(4*sin(pi/4)*cos(pi/4), 2)"),
        ("\\sin 30^\\circ + \\cos^2 30^\\circ", "\\frac{5}{4}", "\\frac{1}{2} + \\left(\\frac{\\sqrt{3}}{2}\\right)^2 = \\frac{1}{2} + \\frac{3}{4} = \\frac{5}{4}",
         [("1", "arith", ("Энд $\\sin 30^\\circ$ квадрат зэрэггүй байна.", "Here $\\sin 30^\\circ$ is not squared.")), ("\\frac{3}{4}", "special-swap"), ("\\frac{1 + \\sqrt{3}}{2}", "arith", ("Косинусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The cosine was not squared."))], "Eq(sin(pi/6)+cos(pi/6)**2, Rational(5,4))")][i]
    return P(f"${e}$ илэрхийллийн яг утгыг олоорой.", f"Find the exact value of ${e}$.", f"${v}$", [(f"${z[0]}$", *z[1:]) for z in w], (f"${how}$.",) * 2,
             ("Утга бүрийг язгууртай нь орлуулаарай.", "Substitute the exact values."), [c])


@D.kind("stripped-drill", 1, [(Q(230, 180), "d"), (Q(8, 5), "r"), (Q(5, 7), "r")])
def _(q, u):
    v = {1: q, 2: 1 - q, 3: q - 1, 4: 2 - q}[int(q * 2) + 1]
    t = (lambda z: f"{dg(z*180)}") if u == "d" else (lambda z: pf(z))
    w = [(Q(1, 2) - v, "axis-y"), (1 - v if 1 - v != q else 1 + v, "arith", ("Хурц өнцөг авах ёстой.", "The reference angle is always acute.")), (2 - q if 2 - q != v else abs(q - 1), "arith", ("$x$ тэнхлэгийн хамгийн ойрын хэсэг хүртэлх өнцгийг авна.", "Measure to the nearest part of the $x$-axis.")), (v / 2, "arith")]
    return P(f"${t(q)}$ өнцгийн жишиг өнцгийг {'градусаар' if u == 'd' else 'радианаар'} бичээрэй.", f"Write the reference angle of ${t(q)}$ in {'degrees' if u == 'd' else 'radians'}.",
             f"${t(v)}$", [(f"${t(z[0])}$", *z[1:]) for z in w],
             (f"$x$ тэнхлэг дээрх хамгийн ойр чиглэл нь ${t(Q(round(q)))}$. Зай нь ${t(v)}$.", f"The nearest direction of the $x$-axis is ${t(Q(round(q)))}$. The gap is ${t(v)}$."),
             ("Цэг аль мөчид байна вэ? $x$ тэнхлэг хүртэл хэр зайтай вэ?", "What quadrant is the point in, and how far is it from the $x$-axis?"), [f"Eq(Abs({S(q)}-{round(q)}), {S(v)})", f"Eq(Abs(cos({S(q)}*pi)), cos({S(v)}*pi))"])


@D.kind("direct", 2, [("cos", 5, 6), ("sin", 4, 3), ("cos", 7, 4)])
def _(f, p, q):
    a = Q(p, q)
    fn, ot = (sp.cos, sp.sin) if f == "cos" else (sp.sin, sp.cos)
    v = fn(a * PI)
    r = {1: 1 - a, 2: a - 1, 3: 2 - a}[1 if a < 1 else 2 if a < Q(3, 2) else 3]
    qd = QD[2 if a < 1 else 3 if a < Q(3, 2) else 4]
    s = "$-$" if v < 0 else "$+$"
    w = [(m(-v), "sign")]
    if abs(ot(a * PI)) != abs(v):
        w += [(m(abs(ot(a * PI))), "special-swap"), (m(-abs(ot(a * PI))), "special-swap")]
    else:
        w += [(m(sp.Rational(1, 2)), "arith", ("$\\frac{1}{2}$ нь $45^\\circ$-ын утга биш.", "$\\frac{1}{2}$ is not a value at $45^\\circ$.")), (m(sp.sqrt(3) / 2), "arith", ("$\\frac{\\sqrt{3}}{2}$ нь $45^\\circ$-ын утга биш.", "$\\frac{\\sqrt{3}}{2}$ is not a value at $45^\\circ$."))]
    return P(f"$\\{f} {pf(a)}$ илэрхийллийн яг утгыг олоорой.", f"Find the exact value of $\\{f} {pf(a)}$.",
             m(v), w, (f"{qd} мөч, жишиг өнцөг ${pf(r)}$. Энэ мөчид {'косинус' if f == 'cos' else 'синус'} {'сөрөг' if v < 0 else 'эерэг'}: ${L(v)}$.", f"Quadrant {qd}, reference angle ${pf(r)}$. The {'cosine' if f == 'cos' else 'sine'} is {'negative' if v < 0 else 'positive'} here: ${L(v)}$."),
             ("Мөч ба жишиг өнцгийг тус тусад нь олоорой.", "Find the quadrant and the reference angle separately."), [f"Eq({f}({S(a)}*pi), {sp.sstr(v)})"])


@D.kind("figure", 2, [(6, 2), (8, 3), (12, 7)])
def _(n, k):
    d = 360 * k // n
    c, s = co(d), si(d)
    pts = {f"v{i}": 360 * i / n for i in range(1, n) if i != k}
    ids = ["A"] + [("P" if i == k else f"v{i}") for i in range(1, n)]
    fg = circ({"A": 0, "P": d, **pts}, [polygon(*ids)], show=("A", "P"))
    return P(f"Нэгж тойрогт зөв ${n}$ өнцөгт багтжээ. $A$ орой $(1,\\ 0)$ цэгт байна. $P$ оройн координатыг яг утгаар бичээрэй.", f"A regular polygon with ${n}$ sides is inscribed in the unit circle, with vertex $A$ at $(1,\\ 0)$. Write the exact coordinates of the vertex $P$.",
             f"${pr(c, s)}$", [(f"${pr(-c, s)}$", "sign"), (f"${pr(s, c)}$", "swap-xy") if abs(c) != abs(s) else (f"${pr(sp.Rational(-1, 2), sp.sqrt(3)/2)}$", "arith", ("$P$ цэгийн өнцгийг дахин тоолоорой.", "Count the angle of $P$ again.")), (f"${pr(c, -s)}$", "sign"), (f"${pr(-c, -s)}$", "sign")],
             (f"Хөрш оройнуудын хоорондох өнцөг $\\frac{{360^\\circ}}{{{n}}} = {dg(360//n)}$. $P$ нь ${k} \\cdot {dg(360//n)} = {dg(d)}$ өнцгийн цэг: ${pr(c, s)}$.", f"Neighbouring vertices are $\\frac{{360^\\circ}}{{{n}}} = {dg(360//n)}$ apart. $P$ is at ${k} \\cdot {dg(360//n)} = {dg(d)}$, so it is ${pr(c, s)}$."),
             ("$A$ оройгоос $P$ орой хүртэл цагийн зүүний эсрэг хэдэн тал байгааг тоолоорой.", "Count the sides from $A$ to $P$ anticlockwise."), [f"Eq(cos({k}*2*pi/{n}), {sp.sstr(c)})", f"Eq(sin({k}*2*pi/{n}), {sp.sstr(s)})"], fig=fg)


@D.kind("find-the-mistake", 3, [(30, "1 - \\frac{\\sqrt{3}}{2}", "\\frac{1}{2}", "1", "\\frac{\\sqrt{3}}{2}"), (45, "\\sqrt{2} - 1", "\\frac{\\sqrt{2}}{2}", "\\sqrt{2}", "1"), (60, "\\frac{\\sqrt{3}}{2}", "\\frac{\\sqrt{3}}{2}", "\\sqrt{3}", "\\frac{\\sqrt{3}}{2}")])
def _(a, v, s1, dbl, s2):
    sub = f"{dbl} - {s2}"
    return P(f"Ганбат «Өнцөг хоёр дахин ихсэхэд синус нь ч хоёр дахин ихэснэ» гэж бодоод $\\sin {dg(2*a)} = 2\\sin {dg(a)}$ гэж бичжээ. $2\\sin {dg(a)}$ нь $\\sin {dg(2*a)}$-ын жинхэнэ утгаас хэдээр их вэ? Яг утгаар бичээрэй.",
             f"Ganbat thinks that doubling an angle doubles its sine, and writes $\\sin {dg(2*a)} = 2\\sin {dg(a)}$. By how much is $2\\sin {dg(a)}$ greater than the true value of $\\sin {dg(2*a)}$? Give the exact value.",
             f"${v}$", [("$0$", "arith", ("Хоёр утга тэнцүү биш. Тус бүрийг нь олоорой.", "The two values are not equal. Find each of them.")), (f"${dbl}$", "arith", (f"Энэ нь зөвхөн $2\\sin {dg(a)}$-ын утга.", f"That is only the value of $2\\sin {dg(a)}$.")), (f"${s2}$", "arith", (f"Энэ нь зөвхөн $\\sin {dg(2*a)}$-ын утга.", f"That is only the value of $\\sin {dg(2*a)}$.")), (f"${s1}$", "arith", (f"Энэ нь $\\sin {dg(a)}$-ын утга.", f"That is the value of $\\sin {dg(a)}$.")), ("$\\frac{1}{4}$", "arith")],
             (f"$2\\sin {dg(a)} = 2 \\cdot {s1} = {dbl}$, $\\sin {dg(2*a)} = {s2}$. Ялгавар ${sub}" + (f" = {v}$." if sub != v else "$."), f"$2\\sin {dg(a)} = 2 \\cdot {s1} = {dbl}$ and $\\sin {dg(2*a)} = {s2}$. The difference is ${sub}" + (f" = {v}$." if sub != v else "$.")),
             ("Хоёр утгыг тус тусад нь олоод хасаарай.", "Find both values separately and subtract."), [f"Eq(2*sin({a}*pi/180) - sin({2*a}*pi/180), {['1-sqrt(3)/2', 'sqrt(2)-1', 'sqrt(3)/2'][a//15-2]})"])


@D.kind("reverse", 3, [("\\cos\\theta = -\\frac{\\sqrt{2}}{2}", "\\sin\\theta < 0", Q(5, 4)), ("\\sin\\theta = -\\frac{1}{2}", "\\cos\\theta > 0", Q(11, 6)), ("\\cos\\theta = -\\frac{1}{2}", "\\sin\\theta > 0", Q(2, 3))])
def _(a, b, q):
    r = min(q % 1, 1 - q % 1)
    f = a[1:4]
    qd = QD[2 if q < 1 else 3 if q < Q(3, 2) else 4]
    w = [z for z in (r, 1 - r, 1 + r, 2 - r) if z != q]
    fb = lambda z: ("Энэ мөчид өгсөн хоёр нөхцөл зэрэг биелэхгүй.", "In this quadrant the two given conditions do not both hold.")
    return P(f"${a}$, ${b}$ ба $0 \\le \\theta < 2\\pi$. $\\theta$-г радианаар олоорой.", f"${a}$, ${b}$ and $0 \\le \\theta < 2\\pi$. Find $\\theta$ in radians.",
             m(q * PI), [(m(z * PI), "other-quadrant", fb(z)) for z in w],
             (f"Жишиг өнцөг ${pf(r)}$. Тэмдгүүд {qd} мөчийг заана: $\\theta = {pf(q)}$.", f"The reference angle is ${pf(r)}$. The signs give quadrant {qd}: $\\theta = {pf(q)}$."),
             ("Эхлээд жишиг өнцгийг, дараа нь мөчийг олоорой.", "Find the reference angle first, then the quadrant."), [f"Eq({f}({S(q)}*pi), {a.split('= ')[1].replace(chr(92)+'frac{'+chr(92)+'sqrt{2}}{2}', 'sqrt(2)/2').replace(chr(92)+'frac{1}{2}', 'Rational(1,2)')})", f"{b[1:4]}({S(q)}*pi) {'<' if '<' in b else '>'} 0"])


@D.kind("figure", 3, [(8, 210), (6, 135), (10, 300)])
def _(r, d):
    c, s = r * co(d), r * si(d)
    fg = circ({"P": d}, [seg("O", "P", str(r)), arc("O", 1, 0, d)], show=("P",))
    return P(f"Төв нь координатын эх дээр, радиус нь ${r}$ байх тойргийн ${dg(d)}$ өнцөгт $P$ цэг байна. $P$ цэгийн координатыг яг утгаар бичээрэй.", f"The point $P$ is at the angle ${dg(d)}$ on the circle with centre at the origin and radius ${r}$. Write the exact coordinates of $P$.",
             f"${pr(c, s)}$", [(f"${pr(co(d), si(d))}$", "arith", ("Энэ нь нэгж тойргийн цэг. Радиусаар үржүүлнэ.", "That is the point on the unit circle. Multiply by the radius.")), (f"${pr(-c, -s)}$", "sign"), (f"${pr(s, c)}$", "swap-xy"), (f"${pr(abs(c), abs(s))}$", "sign"), (f"${pr(c, -s)}$", "sign")],
             (f"$x = {r}\\cos {dg(d)} = {L(c)}$, $y = {r}\\sin {dg(d)} = {L(s)}$.",) * 2, ("Эхлээд нэгж тойргийн цэгийг олоорой. Дараа нь радиусаар үржүүлнэ.", "Find the point on the unit circle first, then multiply by the radius."),
             [f"Eq({r}*cos({d}*pi/180), {sp.sstr(c)})", f"Eq({r}*sin({d}*pi/180), {sp.sstr(s)})"], fig=fg)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Синус ба косинусын долгион", "Sine and cosine waves"),
         ("Долгионы график нь тойргоор эргэх цэгийн координат хэрхэн өөрчлөгдөхийг харуулна.", "The graph of a wave shows how a coordinate of a point changes as the point goes round the circle."),
         ("$y = \\sin x$ ба $y = \\cos x$ функцийн график, үелэх чанарыг ашиглах.", "Use the graphs of $y = \\sin x$ and $y = \\cos x$ and the fact that they repeat."),
         ("Үе нь $2\\pi$, утга $-1$-ээс $1$ хүртэл. Синус $0$-ээс, косинус $1$-ээс эхэлнэ.", "The period is $2\\pi$ and the values run from $-1$ to $1$. Sine starts at $0$ and cosine at $1$."))


@E.kind("figure", 1, [("cos", 270), ("sin", 90), ("cos", 180)])
def _(f, d):
    y = (co if f == "cos" else si)(d)
    fg = degs([wave(1, 1, 0, math.cos if f == "cos" else math.sin)], (-1, 1), xs=45, points=[(d, float(y), "A")])
    o = (si if f == "cos" else co)(d)
    return P(f"Зурагт $y = \\{f} x$ функцийн графикийг өгчээ. $A$ цэгийн координатыг бичээрэй. $x$-ийг радианаар илэрхийлнэ.", f"The figure shows the graph of $y = \\{f} x$. Write the coordinates of $A$, with $x$ in radians.",
             f"${pr(rad(d), y)}$", [(f"${pr(rad(d), o)}$", "sin-for-cos", ("Энэ $y$ графикийн утга биш. Өндрийг нь дахин уншаарай.", "That is not the height of the graph. Read it again.")), (f"${pr(2*rad(d), y)}$", "full-turn"), (f"${pr(y, rad(d))}$", "swap-xy", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (f"${pr(rad(d)/2, y)}$", "full-turn", ("Градусыг радиан болгохдоо $180$-д хуваана.", "To turn degrees into radians divide by $180$."))],
             (f"$x = {dg(d)} = {L(rad(d))}$, $y = \\{f} {L(rad(d))} = {L(y)}$.",) * 2, ("Градусыг уншаад радиан болгоорой.", "Read the degrees and turn them into radians."), [f"Eq({f}({sp.sstr(rad(d))}), {y})"], fig=fg)


@E.kind("recall", 1, [((1, 0, -1, 0, 1), "\\cos x"), ((0, -1, 0, 1, 0), "-\\sin x"), ((-1, 0, 1, 0, -1), "-\\cos x")])
def _(ys, v):
    h = ["$x$", "$0$", "$\\frac{\\pi}{2}$", "$\\pi$", "$\\frac{3\\pi}{2}$", "$2\\pi$"]
    t = table(h, [["$y$", *[f"${y}$" for y in ys]]])
    al = {"\\sin x": (0, 1, 0, -1, 0), "\\cos x": (1, 0, -1, 0, 1), "-\\sin x": (0, -1, 0, 1, 0), "-\\cos x": (-1, 0, 1, 0, -1)}
    fb = lambda k: (f"Энэ функц $x = 0$ үед ${al[k][0]}$, $x = \\frac{{\\pi}}{{2}}$ үед ${al[k][1]}$ утгатай.", f"This function is ${al[k][0]}$ at $x = 0$ and ${al[k][1]}$ at $x = \\frac{{\\pi}}{{2}}$.")
    f = v.strip("-\\").split()[0]
    return P(f"Хүснэгтэд $y = \\sin x$ эсвэл $y = \\cos x$ функцийн, эсвэл тэдгээрийн нэгийг $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргасан функцийн утгыг өгчээ. Тэгшитгэлийг $y = \\ldots$ хэлбэрээр бичээрэй.{t}",
             f"The table belongs to $y = \\sin x$ or $y = \\cos x$, or to one of them reflected in the $x$-axis. Write its equation in the form $y = \\ldots${t}",
             f"$y = {v}$", [(f"$y = {k}$", "sin-for-cos", fb(k)) for k in al if k != v],
             (f"$x = 0$ үед $y = {ys[0]}$, $x = \\frac{{\\pi}}{{2}}$ үед $y = {ys[1]}$. Энэ нь $y = {v}$.", f"At $x = 0$, $y = {ys[0]}$, and at $x = \\frac{{\\pi}}{{2}}$, $y = {ys[1]}$. This is $y = {v}$."),
             ("Эхний хоёр утгыг $\\sin$ ба $\\cos$-ынхтой жишээрэй.", "Compare the first two values with those of $\\sin$ and $\\cos$."), [f"Eq({'-' if v[0] == '-' else ''}{f}({k}*pi/2), {y})" for k, y in enumerate(ys)])


@E.kind("reverse", 2, [("sin", Q(3, 10), 1, 6, -1, 1), ("cos", Q(2, 5), 3, 4, -1, 5), ("sin", Q(-1, 5), 5, 3, 1, -2)])
def _(f, v, k1, n1, k2, n2):
    s = lambda n: 1 if n % 2 == 0 else -1
    ans = (k1 * s(n1) + k2 * s(n2)) * v
    t = lambda k, n: (f"{k}" if abs(k) != 1 else "") + f"\\{f}(a {'+' if n > 0 else '-'} {abs(n) if abs(n) != 1 else ''}\\pi)"
    e = t(k1, n1) + (" - " if k2 < 0 else " + ") + t(abs(k2), n2)
    n = lambda z: f"${float(z):g}$"
    y = f"{float(v):g}"
    val = lambda q: y if s(q) > 0 else f"{-float(v):g}"
    return P(f"$\\{f} a = {y}$ бол ${e}$ илэрхийллийн утгыг олоорой.", f"$\\{f} a = {y}$. Find the value of ${e}$.",
             n(ans), [(n((k1 + k2) * v), "sign", ("$\\pi$-г сондгой тоогоор үржүүлсэн өнцгөөр эргэхэд цэг тойргийн эсрэг талд гарч, тэмдэг солигдоно.", "A turn of an odd multiple of $\\pi$ lands on the other side of the circle and changes the sign.")), (n(-ans), "sign", ("Тэмдгүүдийг эсрэгээр авчээ. $2\\pi$-ээр шилжихэд утга хэвээр үлдэнэ.", "The signs are the wrong way round. Moving by $2\\pi$ keeps the value.")), (n(v), "arith", ("Энэ нь зөвхөн өгсөн утга.", "That is only the given value.")), (n(ans + v), "arith"), (n(ans + 2), "arith")],
             (f"$\\{f}(a {'+' if n1 > 0 else '-'} {abs(n1) if abs(n1) != 1 else ''}\\pi) = {val(n1)}$, $\\{f}(a {'+' if n2 > 0 else '-'} {abs(n2) if abs(n2) != 1 else ''}\\pi) = {val(n2)}$. Хариу ${float(ans):g}$.", f"$\\{f}(a {'+' if n1 > 0 else '-'} {abs(n1) if abs(n1) != 1 else ''}\\pi) = {val(n1)}$ and $\\{f}(a {'+' if n2 > 0 else '-'} {abs(n2) if abs(n2) != 1 else ''}\\pi) = {val(n2)}$. The answer is ${float(ans):g}$."),
             ("$\\pi$-ээр эргэхэд цэг хаана очих вэ? $2\\pi$-ээр эргэхэд?", "Where does the point go after a turn of $\\pi$? After a turn of $2\\pi$?"),
             [f"Eq({k1}*({s(n1)})*{S(v)} + ({k2})*({s(n2)})*{S(v)}, {S(ans)})", f"Eq({f}(pi/6 + {n1}*pi), {s(n1)}*{f}(pi/6))", f"Eq({f}(pi/6 + ({n2})*pi), {s(n2)}*{f}(pi/6))"])


@E.kind("compare", 2, [("\\cos(x - c) = \\sin x", Q(1, 2), "cos(x-c)", "sin(x)"), ("\\sin(x + c) = -\\sin x", Q(1), "sin(x+c)", "-sin(x)"), ("\\sin(x + c) = -\\cos x", Q(3, 2), "sin(x+c)", "-cos(x)")])
def _(e, q, l, r):
    al = [Q(1, 2), Q(1), Q(3, 2), Q(2), Q(1, 4)]
    x0 = "pi/6"
    li = lambda c: l.replace("x", x0).replace("c)", f"{S(c)}*pi)")
    how = {Q(1, 2): ("Косинусын долгионыг баруун тийш $\\frac{\\pi}{2}$-ээр зөөхөд оргил нь $0$-ээс $\\frac{\\pi}{2}$ руу очиж, синусын долгион болно.", "Moving the cosine wave $\\frac{\\pi}{2}$ to the right takes its peak from $0$ to $\\frac{\\pi}{2}$, and that is the sine wave."),
           Q(1): ("Үеийн хагас, $\\pi$-ээр шилжихэд оргил бүр хотгор болж, утга бүрийн тэмдэг солигдоно.", "Moving by half a period, $\\pi$, turns every peak into a trough, so every value changes sign."),
           Q(3, 2): ("$x = 0$ үед $-\\cos 0 = -1$. Синус анх $\\frac{3\\pi}{2}$ дээр $-1$ болдог тул $c = \\frac{3\\pi}{2}$.", "At $x = 0$, $-\\cos 0 = -1$. Sine first reaches $-1$ at $\\frac{3\\pi}{2}$, so $c = \\frac{3\\pi}{2}$.")}[q]
    return P(f"$x$-ийн бүх утганд ${e}$ байх хамгийн бага эерэг $c$-г радианаар олоорой.", f"Find the smallest positive $c$, in radians, for which ${e}$ for every $x$.",
             m(q * PI), [(m(z * PI), "arith", ("$x = 0$ ба $x = \\frac{\\pi}{2}$ гэж орлуулж шалгаарай. Хоёр тал таарахгүй.", "Test it at $x = 0$ and $x = \\frac{\\pi}{2}$. The two sides do not agree.")) for z in al if z != q], how,
             ("$x = 0$ үед хоёр тал тэнцэх ёстой.", "The two sides must agree at $x = 0$."), [f"Eq({li(q)}, {r.replace('x', x0)})", f"Eq({l.replace('x', '0').replace('c)', S(q)+'*pi)')}, {r.replace('x', '0')})"])


@E.kind("figure", 3, [("sin x > cos x", 45, 225), ("both", 180, 270), ("mix", 270, 360)])
def _(k, a, b):
    st = {"sin x > cos x": ("$\\sin x > \\cos x$ байх", "for which $\\sin x > \\cos x$"), "both": ("$\\sin x$ ба $\\cos x$ хоёул сөрөг байх", "for which both $\\sin x$ and $\\cos x$ are negative"), "mix": ("$\\sin x$ сөрөг, $\\cos x$ эерэг байх", "for which $\\sin x$ is negative and $\\cos x$ is positive")}[k]
    iq = lambda p, q: f"${dg(p)} < x < {dg(q)}$"
    al = [(45, 225), (180, 270), (270, 360), (90, 180), (0, 180), (90, 270)]
    fg = degs([wave(1, 1, 0), wave(1, 1, 0, math.cos)], (-1, 1), xs=45)
    mid = (a + b) // 2
    how = {"sin x > cos x": ("Графикууд $45^\\circ$ ба $225^\\circ$ дээр огтлолцоно. Энэ хоёрын хооронд синус нь дээр байна.", "The graphs meet at $45^\\circ$ and $225^\\circ$. Between them the sine is on top."),
           "both": ("Синус $180^\\circ$-аас $360^\\circ$, косинус $90^\\circ$-аас $270^\\circ$ хүртэл сөрөг. Давхцах хэсэг нь хариу.", "Sine is negative from $180^\\circ$ to $360^\\circ$ and cosine from $90^\\circ$ to $270^\\circ$. The answer is the overlap."),
           "mix": ("Синус $180^\\circ$-аас $360^\\circ$ хүртэл сөрөг. Түүний $270^\\circ$-аас хойших хэсэгт косинус эерэг.", "Sine is negative from $180^\\circ$ to $360^\\circ$. In the part after $270^\\circ$ cosine is positive.")}[k]
    chk = {"sin x > cos x": ["Eq(sin(pi/4), cos(pi/4))", "Eq(sin(5*pi/4), cos(5*pi/4))", "sin(3*pi/4) > cos(3*pi/4)", "sin(pi/6) < cos(pi/6)", "sin(11*pi/6) < cos(11*pi/6)"], "both": ["sin(5*pi/4) < 0", "cos(5*pi/4) < 0", "sin(3*pi/4) > 0", "cos(7*pi/4) > 0"], "mix": ["sin(7*pi/4) < 0", "cos(7*pi/4) > 0", "cos(5*pi/4) < 0", "sin(pi/4) > 0"]}[k]
    return P(f"Зурагт $y = \\sin x$ ба $y = \\cos x$ функцийн графикийг $0^\\circ \\le x \\le 360^\\circ$ завсарт өгчээ. {st[0]} $x$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graphs of $y = \\sin x$ and $y = \\cos x$ for $0^\\circ \\le x \\le 360^\\circ$. Write all values of $x$ {st[1]} as a double inequality.",
             iq(a, b), [(iq(*z), "arith", ("Энэ завсрын дундах нэг $x$ аваад хоёр графикаа шалгаарай. Мөн завсрын захыг шалгаарай.", "Take an $x$ inside this interval and check both graphs. Check the ends of the interval too.")) for z in al if z != (a, b)], how,
             ("$0$-ээс эхэлдэг нь синус, $1$-ээс эхэлдэг нь косинус.", "The one that starts at $0$ is sine and the one that starts at $1$ is cosine."), chk, fig=fg)


@E.kind("explain", 3, [("sin", "0.4", 8, 8), ("cos", "-1", 12, 6), ("sin", "1", 10, 5)])
def _(f, c, n, v):
    per = v * 2 // n
    w = [(n // 2 if per == 2 else n, "arith", ("Нэг үед долгион энэ өндрөөр хэдэн удаа гарахыг дахин тоолоорой.", "Count again how often the wave passes this height in one period.")), (per, "arith", ("Энэ нь зөвхөн нэг үед байх шийдийн тоо.", "That is only the number in one period.")), (v + 1, "arith", ("Завсрын захад шийд байхгүй.", "There is no solution at the ends of the interval.")), (2 * v if per == 2 else 2 * n, "arith", ("Үе нь $\\pi$ биш, $2\\pi$.", "The period is $2\\pi$, not $\\pi$."))]
    return P(f"$0 \\le x \\le {n}\\pi$ завсарт $\\{f} x = {c}$ тэгшитгэл хэдэн шийдтэй вэ? Тэгшитгэлийг бодох шаардлагагүй.", f"How many solutions does $\\{f} x = {c}$ have for $0 \\le x \\le {n}\\pi$? You do not have to solve it.",
             f"${v}$", [(f"${z[0]}$", *z[1:]) for z in w],
             (f"Завсарт ${n // 2}$ бүтэн үе багтана. Үе бүрд долгион $y = {c}$ өндөрт ${per}$ удаа хүрнэ: ${n // 2} \\cdot {per} = {v}$.", f"The interval holds ${n // 2}$ whole periods. In each period the number of times the wave reaches the height $y = {c}$ is ${per}$: ${n // 2} \\cdot {per} = {v}$."),
             ("Нэг үед хэдэн шийд байх вэ? Завсарт хэдэн үе багтах вэ?", "How many solutions are there in one period? How many periods fit?"), [f"Eq(Rational({n},2)*{per}, {v})", f"Rational('{c}') >= -1", *(["Eq(cos(pi), -1)", "Eq(sin(pi/2), 1)"] if c in ("1", "-1") else [f"Abs(Rational('{c}')) < 1"])])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Амплитуд, үе, дундаж шугам", "Amplitude, period and midline"),
          ("$y = a\\sin bx + k$ функцийн гурван тоо долгионыг бүрэн тодорхойлно.", "The three numbers in $y = a\\sin bx + k$ describe the whole wave."),
          ("$y = a\\sin bx + k$ хэлбэрээс, графикаас, хүснэгтээс амплитуд, үе, дундаж шугамыг унших.", "Read the amplitude, period and midline from an equation, a graph or a table."),
          ("Амплитуд $|a|$, үе $\\frac{2\\pi}{b}$, дундаж шугам $y = k$. Хамгийн их утга $k + |a|$, хамгийн бага нь $k - |a|$.", "Amplitude $|a|$, period $\\frac{2\\pi}{b}$, midline $y = k$. The highest value is $k + |a|$ and the lowest is $k - |a|$."))


@F_.kind("direct", 1, [("4\\sin 3x - 1", 3), ("\\cos \\frac{x}{3} + 2", Q(1, 3)), ("5\\sin \\pi x", PI)])
def _(e, b):
    b = sp.sympify(b)
    v = 2 * PI / b
    return P(f"$x$ радианаар өгөгдсөн. $y = {e}$ функцийн үеийг олоорой.", f"$x$ is in radians. Find the period of $y = {e}$.",
             m(v), [(m(b), "b-as-period"), (m(2 * PI * b), "times-b"), (m(v / 2), "half-period"), (m(2 * v), "arith")],
             (f"$b = {L(b)}$. $\\frac{{2\\pi}}{{b}} = 2\\pi \\div {L(b)} = {L(v)}$.",) * 2, ("$x$-ийн өмнөх үржигдэхүүн нь $b$.", "The number multiplying $x$ is $b$."), [f"Eq(2*pi/({sp.sstr(b)}), {sp.sstr(v)})"])


@F_.kind("direct", 1, [(-3, "cos", 1, 2), (4, "sin", 2, -1), (-5, "sin", 3, 1)])
def _(a, f, b, k):
    lo, hi = k - abs(a), k + abs(a)
    iq = lambda p, q: f"${p} \\le y \\le {q}$"
    return P(f"$y = {wv(a, f, b, k)}$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of $y = {wv(a, f, b, k)}$ as a double inequality for $y$.",
             iq(lo, hi), [(iq(-abs(a), abs(a)), "midline", ("Дундаж шугамын шилжилтийг мартжээ.", "The shift of the midline was forgotten.")), (iq(k, hi), "arith", ("Долгион дундаж шугамаас доош ч мөн адил хэмжээгээр бууна.", "The wave goes just as far below the midline as above it.")), (iq(k - 1, k + 1), "arith", ("Амплитудыг тооцоогүй байна.", "The amplitude was not used.")), (iq(-abs(a) - k, abs(a) - k), "midline", ("$k$-г эсрэг тэмдэгтэй авчээ.", "$k$ was taken with the wrong sign."))],
             (f"Дундаж шугам ${k}$, амплитуд ${abs(a)}$. ${k} - {abs(a)} = {lo}$, ${k} + {abs(a)} = {hi}$.", f"Midline ${k}$, amplitude ${abs(a)}$. ${k} - {abs(a)} = {lo}$ and ${k} + {abs(a)} = {hi}$."),
             ("Синус ба косинусын утга $-1$-ээс $1$ хүртэл байдаг.", "Sine and cosine take values from $-1$ to $1$."), [f"Eq({k}-Abs({a}), {lo})", f"Eq({k}+Abs({a}), {hi})"])


@F_.kind("reverse", 2, [(PI / 3,), (sp.Integer(8),), (10 * PI,)])
def _(t):
    v = 2 * PI / t
    return P(f"$x$ радианаар өгөгдсөн. $y = \\sin bx$ функцийн үе ${L(t)}$, $b > 0$. $b$-г олоорой.", f"$x$ is in radians. The function $y = \\sin bx$ has period ${L(t)}$, and $b > 0$. Find $b$.",
             m(v), [(m(1 / v), "upside-down"), (m(t), "b-as-period"), (m(2 * PI * t), "times-b", ("$2\\pi$-г үед хуваана, үржүүлэхгүй.", "Divide $2\\pi$ by the period, do not multiply.")), (m(v / 2), "arith", ("$\\pi$ биш, $2\\pi$-г үед хуваана.", "It is $2\\pi$, not $\\pi$, that is divided by the period."))],
             (f"$b = 2\\pi \\div {L(t)} = {L(v)}$.",) * 2, ("Үе $\\frac{2\\pi}{b}$ томьёоноос $b$-г илэрхийлээрэй.", "Solve the formula for the period, $\\frac{2\\pi}{b}$, for $b$."), [f"Eq(2*pi/({sp.sstr(v)}), {sp.sstr(t)})"])


@F_.kind("figure", 2, [(2, "sin", 2, 1, 45), (3, "cos", 1, -1, 45), (1, "sin", 3, 2, 30)])
def _(a, f, b, k, st):
    fn = math.sin if f == "sin" else math.cos
    lo, hi = min(k - a - 1, 0), k + a + 1
    x = Q(90, b) if f == "sin" else Q(0)
    fg = degs([wave(a, b, k, fn)], (lo, hi), xs=st, points=[(float(x), k + a), (float(x) + 180 / b, k - a)])
    o = "cos" if f == "sin" else "sin"
    T = 360 // b
    fits(sp.sin if f == "sin" else sp.cos, a, b, k, [(rad(x), k + a), (rad(x + Q(180, b)), k - a)])
    return P(f"Графикийн тэгшитгэлийг $y = a\\{f} bx + k$ хэлбэрээр бичээрэй. $a > 0$, $b > 0$.", f"Write the equation of the graph in the form $y = a\\{f} bx + k$ with $a > 0$ and $b > 0$.",
             f"$y = {wv(a, f, b, k)}$", [(f"$y = {wv(2*a, f, b, k)}$", "whole-swing"), (f"$y = {wv(a, f, b, 0)}$", "midline", ("График $y = 0$ шулууны орчим хэлбэлзэхгүй байна.", "The graph does not swing about the line $y = 0$.")), (f"$y = {wv(a, f, 2*b, k)}$", "half-period", ("Энэ график хоёр дахин хурдан давтагдана.", "This graph would repeat twice as fast.")), (f"$y = {wv(a, f, b, k+a)}$", "midline", ("$k$ нь хамгийн их утга биш, дундаж шугам.", "$k$ is the midline, not the highest value."))],
             (f"Хамгийн их утга ${k+a}$, хамгийн бага ${k-a}$. $a = {a}$, $k = {k}$. Үе ${dg(T)}$ тул $b = 360 \\div {T} = {b}$.", f"The highest value is ${k+a}$ and the lowest is ${k-a}$, so $a = {a}$ and $k = {k}$. The period is ${dg(T)}$, so $b = 360 \\div {T} = {b}$."),
             ("Хамгийн өндөр, хамгийн нам цэгийг, мөн долгион давтагдах зайг уншаарай.", "Read the highest and lowest points and the distance after which the wave repeats."), [f"Eq(Rational({k+a}+({k-a}),2), {k})", f"Eq(Rational({k+a}-({k-a}),2), {a})", f"Eq(Rational(360,{T}), {b})"], fig=fg)


@F_.kind("reverse", 2, [(-1, 7), (-6, 2), (3, 13)])
def _(lo, hi):
    a, k = Q(hi - lo, 2), Q(hi + lo, 2)
    s = lambda x, y: f"$({rat(x)},\\ {rat(y)})$"
    return P(f"$y = a\\cos x + k$ функцийн утгын муж ${lo} \\le y \\le {hi}$, $a > 0$. $(a,\\ k)$ хосыг бичээрэй.", f"The range of $y = a\\cos x + k$ is ${lo} \\le y \\le {hi}$, and $a > 0$. Write the pair $(a,\\ k)$.",
             s(a, k), [(s(hi - lo, k), "whole-swing"), (s(k, a), "swap-xy", ("$a$ ба $k$-гийн байрыг сольжээ.", "$a$ and $k$ are swapped.")), (s(hi, lo), "midline", ("$a$ ба $k$ нь утгын мужийн захууд биш.", "$a$ and $k$ are not the ends of the range.")), (s(a, hi), "midline")],
             (f"$a = \\frac{{{hi} - ({lo})}}{{2}} = {rat(a)}$, $k = \\frac{{{hi} + ({lo})}}{{2}} = {rat(k)}$." if lo < 0 else f"$a = \\frac{{{hi} - {lo}}}{{2}} = {rat(a)}$, $k = \\frac{{{hi} + {lo}}}{{2}} = {rat(k)}$.",) * 2,
             ("Дундаж шугам нь утгын мужийн яг голд байна.", "The midline is exactly in the middle of the range."), [f"Eq({S(k)}+{S(a)}, {hi})", f"Eq({S(k)}-{S(a)}, {lo})"])


@F_.kind("find-the-mistake", 2, [(4, 3), (2, 5), (-1, 6)])
def _(k, a):
    e = f"{k} - {a}\\sin x"
    return P(f"$y = {e}$ функцийн хамгийн их утгыг олохдоо Номин «$\\sin x$-ийн хамгийн их утга $1$ тул хариу нь ${k} - {a} = {k-a}$» гэжээ. Хамгийн их утгыг зөв олоорой.", f"To find the greatest value of $y = {e}$ Nomin says, “The greatest value of $\\sin x$ is $1$, so the answer is ${k} - {a} = {k-a}$.” Find the correct greatest value.",
             f"${k+a}$", [(f"${k}$", "midline", ("Энэ нь дундаж шугам, $\\sin x = 0$ үеийн утга.", "That is the midline, the value when $\\sin x = 0$.")), (f"${a}$", "arith", ("Энэ нь зөвхөн амплитуд.", "That is only the amplitude.")), (f"${k-a}$", "sign", ("Энэ нь хамгийн бага утга.", "That is the least value.")), (f"${2*a}$", "whole-swing", ("Энэ нь хамгийн бага ба хамгийн их утгын хоорондох зай.", "That is the distance between the least and the greatest value."))],
             (f"$\\sin x$-ийн өмнө хасах тэмдэг байгаа тул $\\sin x = -1$ үед утга хамгийн их: ${k} - {a} \\cdot (-1) = {k+a}$.", f"There is a minus sign in front of $\\sin x$, so the value is greatest when $\\sin x = -1$: ${k} - {a} \\cdot (-1) = {k+a}$."),
             ("$\\sin x$ ямар утгатай үед хасагдах тоо хамгийн бага байх вэ?", "What value of $\\sin x$ makes the subtracted part as small as possible?"), [f"Eq({k} - {a}*sin(3*pi/2), {k+a})", f"{k+a} > {k-a}"])


@F_.kind("multi-step", 3, [("1.5", "4.5", Q(3, 2), Q(9, 2)), ("2.5", "7.5", Q(5, 2), Q(15, 2)), ("\\frac{\\pi}{12}", "\\frac{\\pi}{4}", PI / 12, PI / 4)])
def _(x1, x2, u1, u2):
    D = sp.sympify(u2 - u1)
    v = PI / D
    s = sp.sin(v * u1)  # 1 when a > 0, -1 when a < 0
    assert abs(s) == 1, f"b = {v}: x = {u1} is not a peak of a sin bx + k"
    fits(sp.sin, s, v, 0, [(u1, 1), (u2, -1)])
    return P(f"$x$ радианаар өгөгдсөн. $y = a\\sin bx + k$ долгион $x = {x1}$ үед хамгийн их утгадаа хүрээд, дараа нь анх $x = {x2}$ үед хамгийн бага утгадаа хүрэв. $b > 0$ бол $b$-г олоорой.", f"$x$ is in radians. The wave $y = a\\sin bx + k$ reaches its greatest value at $x = {x1}$, and the first least value after that is at $x = {x2}$. Find $b$ if $b > 0$.",
             m(v), [(m(2 * v), "half-period", ("Оргилоос хотгор хүртэл бүтэн үе биш, хагас үе өнгөрнө.", "From a peak to the next trough is half a period, not a whole one.")), (m(v / 2), "arith", ("Үеийг хэт урт авчээ. Оргилоос хотгор хүртэлх зай үеийн хагас.", "The period used is too long. From peak to trough is half a period.")), (m(2 * D), "b-as-period"), (m(1 / v), "upside-down")],
             (f"Хагас үе ${x2} - {x1} = {L(D)}$, үе ${L(2*D)}$. $b = 2\\pi \\div {L(2*D)} = {L(v)}$.", f"Half a period is ${x2} - {x1} = {L(D)}$, so the period is ${L(2*D)}$. $b = 2\\pi \\div {L(2*D)} = {L(v)}$."),
             ("Оргилоос дараагийн хотгор хүртэл бүтэн үе өнгөрөх үү?", "Does a whole period pass between a peak and the next trough?"), [f"Eq(2*pi/(2*({sp.sstr(D)})), {sp.sstr(v)})", f"Eq(Abs(sin(({sp.sstr(v)})*{S(u1) if isinstance(u1, Q) else sp.sstr(u1)})), 1)", f"Eq(sin(({sp.sstr(v)})*{S(u2) if isinstance(u2, Q) else sp.sstr(u2)}), {-s})"])


@F_.kind("figure", 3, [((5, 8, 5, 2, 5, 8, 5), 4, 50, (sp.sin, 3, 5)), ((7, 4, 1, 4, 7, 4, 1), 4, 83, (sp.cos, 3, 4)), ((0, 3, 3, 0, -3, -3, 0), 6, 40, (sp.sin, 2 * sp.sqrt(3), 0))])
def _(ys, T, N, w0):
    fits(w0[0], w0[1], 2 * PI / T, w0[2], list(enumerate(ys)))
    r = N % T
    v = ys[r]
    t = table(["$x$", *[f"${i}$" for i in range(7)]], [["$f(x)$", *[f"${y}$" for y in ys]]])
    w = [y for y in (ys[N % 7], ys[(r + 1) % T], ys[(r - 1) % T], max(ys), min(ys), (max(ys) + min(ys)) // 2) if y != v]
    w += [v * (N // T) if v else N, v + 1]
    return P(f"Хүснэгтийн долгион цааш мөн адил давтагдана, үе нь ${T}$. $f({N})$ утгыг олоорой.{t}", f"The wave in the table goes on repeating with period ${T}$. Find $f({N})$.{t}",
             f"${v}$", [(f"${z}$", "arith", ("$x$-ээс үеийг хэдэн ч удаа хасаж болно. Үлдсэн $x$-ийг дахин олоорой.", "The period can be taken away from $x$ again and again. Find again what $x$ is left.")) for z in w],
             (f"${N} = {N // T} \\cdot {T} + {r}$ тул $f({N}) = f({r}) = {v}$.", f"${N} = {N // T} \\cdot {T} + {r}$, so $f({N}) = f({r}) = {v}$."),
             (f"${N}$ дотор хэдэн бүтэн үе багтаж, хэд үлдэх вэ?", f"How many whole periods fit into ${N}$, and how much is left?"), [f"Eq(Mod({N}, {T}), {r})", f"Eq({ys[0]}, {ys[T]})"])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Үелэх загвар", "Periodic models"),
          ("Төвийн өндөр, радиус, нэг эргэлтийн хугацаа гурваас загвар гарна.", "The height of the centre, the radius and the time of one turn give the model."),
          ("Аварга эргэх дугуй, түрлэг зэрэг үелэх үзэгдлийг синусын загвараар бичиж ашиглах.", "Write and use a sine model for a Ferris wheel, a tide and other things that repeat."),
          ("$y = k + a\\sin bt$. Энд $k$ нь дундаж утга, $a$ нь хэлбэлзлийн хагас, $b$ нь $2\\pi$-г үед хуваасан ногдвор.",
           "$y = k + a\\sin bt$, where $k$ is the middle value, $a$ is half of the swing, and $b$ is $2\\pi$ divided by the period."))


@G_.kind("modelling", 2, [(22, 20, 12, 1), (25, 18, 12, 7), (16, 14, 8, 6)])
def _(c, r, T, t):
    q = Q(2 * t, T)
    s = sp.sin(q * PI)
    v = c + r * s
    return P(f"Аварга эргэх дугуйн төв ${c}$ м өндөрт, радиус нь ${r}$ м, нэг эргэлт нь ${T}$ минут. Суудал төвтэй ижил өндрөөс дээш өгсөж эхэлсэн бол ${t}$ минутын дараа хэдэн метр өндөрт байх вэ?",
             f"The centre of a Ferris wheel is ${c}$ m high, its radius is ${r}$ m, and one turn takes ${T}$ minutes. A seat starts level with the centre, going up. How many metres high is it after ${t}$ {'minute' if t == 1 else 'minutes'}?",
             un(v, MT), [(un(c - r * s, MT), "sign", ("Суудал энэ үед төвөөс дээш байна уу, доош байна уу? Эсрэг талыг нь авчээ.", "Is the seat above or below the centre at this moment? The wrong side was taken.")), (un(c + r if v != c + r else c, MT), "arith", ("Энэ нь дугуйн хамгийн өндөр цэг.", "That is the top of the wheel.")), (un(c, MT), "midline", ("Энэ нь төвийн өндөр.", "That is the height of the centre.")), (un(abs(r * s), MT), "midline", ("Энэ нь төвөөс хэдий хэр зайтайг заана. Төвийн өндрийг тооцоогүй байна.", "That is only the distance from the level of the centre. The height of the centre was not used."))],
             (f"Өнцөг $\\frac{{2\\pi}}{{{T}}} \\cdot {t} = {pf(q)}$, синус нь ${L(s)}$. ${c} + {r} \\cdot {'(' + L(s) + ')' if s < 0 else L(s)} = {v}$ м.", f"The angle is $\\frac{{2\\pi}}{{{T}}} \\cdot {t} = {pf(q)}$ and its sine is ${L(s)}$. ${c} + {r} \\cdot {'(' + L(s) + ')' if s < 0 else L(s)} = {v}$ m."),
             (f"${t}$ минутад дугуй хэдэн радиан эргэх вэ?", f"Through how many radians does the wheel turn in ${t}$ minutes?" if t > 1 else "Through how many radians does the wheel turn in $1$ minute?"), [f"Eq({c}+{r}*sin(2*pi*{t}/{T}), {v})"])


@G_.kind("figure", 2, [(5, 2, 6, 4), (4, 2, 4, 6), (6, 2, 5, 8)])
def _(k, a, need, v):
    f = lambda t: k + a * math.sin(math.pi * t / 6)
    fg = tuple(plane(x=(0, 12), y=(0, 10), data=True, yStep=1, xLabel=("Хугацаа, цаг", "Time, hours")[i], yLabel=("Гүн, м", "Depth, m")[i], paths=curve(f, (0, 12), (0, 10)), lines=[(0, need, None, True)]) for i in (0, 1))
    w = [12 - v, v // 2, v - 1, v + 1, 12]
    fb = {12 - v: ("Энэ хугацаанд гүн хүрэлцэхгүй.", "During this time the water is not deep enough."), v // 2: ("Энэ нь зөвхөн хагас нь. Гүн нэмэгдэх ба буурах хэсгийг хоёуланг нь тоолно.", "That is only half of it. Count both the rising and the falling part."), 12: ("Энэ нь бүтэн үе.", "That is the whole period.")}
    how = {4: ("$1$-ээс $5$ цаг хүртэл", "from $1$ to $5$ hours"), 6: ("$0$-ээс $6$ цаг хүртэл", "from $0$ to $6$ hours"), 8: ("$0$-ээс $7$ цаг хүртэл, мөн $11$-ээс $12$ цаг хүртэл", "from $0$ to $7$ hours and from $11$ to $12$ hours")}[v]
    h = lambda z: (f"${z}$ цаг", f"${z}$ hours")
    return P(f"Боомтын усны гүний нэг үеийн график зурагт байна. Хөлөг онгоц орж ирэхэд хамгийн багадаа ${need}$ м гүн хэрэгтэй. Энэ $12$ цагийн дотор хөлөг онгоц нийт хэдэн цагийн турш орж болох вэ?",
             f"The figure shows one period of the depth of water in a harbour. A ship needs a depth of at least ${need}$ m to come in. For how many hours in total during these $12$ hours can it come in?",
             h(v), [(h(z), "arith", fb.get(z, ("График ба тасархай шулууны огтлолцлыг дахин уншаарай.", "Read again where the graph meets the dashed line."))) for z in w],
             (f"График тасархай шулуунаас доош биш байх хугацаа: {how[0]}. Нийт ${v}$ цаг.", f"The graph is on or above the dashed line {how[1]}. That is ${v}$ hours in all."),
             ("График тасархай шулууныг хэзээ огтолж байна вэ?", "When does the graph cross the dashed line?"), {4: ["Eq(5+2*sin(pi/6), 6)", "Eq(5+2*sin(5*pi/6), 6)", "Eq(5-1, 4)"], 6: ["Eq(4+2*sin(0), 4)", "Eq(4+2*sin(pi), 4)", "Eq(6-0, 6)"], 8: ["Eq(6+2*sin(7*pi/6), 5)", "Eq(6+2*sin(11*pi/6), 5)", "Eq(7-0 + 12-11, 8)"]}[v], fig=fg)


@G_.kind("modelling", 3, [(0, 26, 14, 24), (1, 7, 3, 12), (2, 17, 1, 40)])
def _(i, hi, lo, T):
    a, k = Q(hi - lo, 2), Q(hi + lo, 2)
    b = 2 * PI / T
    fits(sp.sin, a, b, k, [(0, k), (Q(T, 4), hi), (Q(3 * T, 4), lo)])
    st = [(f"Агаарын температур хоногийн турш хамгийн багадаа ${dg(lo)}\\text{{C}}$, хамгийн ихдээ ${dg(hi)}\\text{{C}}$ хүрч, ${T}$ цагийн үетэй өөрчлөгдөв. $t = 0$ үед температур дундаж утгатай, нэмэгдэж байв. $t$-г цагаар, $bt$ өнцгийг радианаар хэмжинэ. Температурыг $y = k + a\\sin bt$ хэлбэрээр, $a > 0$, $b > 0$ байхаар бичээрэй.",
           f"During a day the air temperature changed with a period of ${T}$ hours, from a lowest ${dg(lo)}\\text{{C}}$ to a highest ${dg(hi)}\\text{{C}}$. At $t = 0$ it was at its middle value and rising. $t$ is in hours and the angle $bt$ is in radians. Write the temperature in the form $y = k + a\\sin bt$ with $a > 0$ and $b > 0$."),
          (f"Далайн түрлэгээр боомтын усны гүн ${lo}$ м-ээс ${hi}$ м хүртэл өөрчлөгддөг, үе нь ${T}$ цаг. $t = 0$ үед гүн дундаж утгатай, нэмэгдэж байв. $t$-г цагаар, $bt$ өнцгийг радианаар хэмжинэ. Гүнийг $y = k + a\\sin bt$ хэлбэрээр, $a > 0$, $b > 0$ байхаар бичээрэй.",
           f"With the tide, the depth of water in a harbour changes between ${lo}$ m and ${hi}$ m with a period of ${T}$ hours. At $t = 0$ the depth is at its middle value and rising. $t$ is in hours and the angle $bt$ is in radians. Write the depth in the form $y = k + a\\sin bt$ with $a > 0$ and $b > 0$."),
          (f"Аварга эргэх дугуйн суудлын өндөр ${lo}$ м-ээс ${hi}$ м хүртэл өөрчлөгддөг, нэг эргэлт нь ${T}$ секунд. $t = 0$ үед суудал төвтэй ижил өндөрт, өгсөж байв. $t$-г секундээр, $bt$ өнцгийг радианаар хэмжинэ. Өндрийг $y = k + a\\sin bt$ хэлбэрээр, $a > 0$, $b > 0$ байхаар бичээрэй.",
           f"The height of a seat on a Ferris wheel changes between ${lo}$ m and ${hi}$ m, and one turn takes ${T}$ seconds. At $t = 0$ the seat is level with the centre and going up. $t$ is in seconds and the angle $bt$ is in radians. Write the height in the form $y = k + a\\sin bt$ with $a > 0$ and $b > 0$.")][i]
    e = lambda k, a, b: f"$y = {L(k)} + {'' if a == 1 else L(a)}\\sin {('' if b == PI else L(b))}t$"
    return P(*st, e(k, a, b), [(e(k, 2 * a, b), "whole-swing"), (e(hi, a, b), "midline", ("$k$ нь хамгийн их утга биш, дундаж утга.", "$k$ is the middle value, not the highest one.")), (e(k, a, T), "b-as-period", ("$b$ өөрөө үе биш. $2\\pi$-г үед хуваана.", "$b$ is not the period. Divide $2\\pi$ by the period.")), (e(k, a, b / 2), "arith", ("$\\pi$ биш, $2\\pi$-г үед хуваана.", "It is $2\\pi$, not $\\pi$, that is divided by the period."))],
             (f"$k = \\frac{{{hi} + {lo}}}{{2}} = {k}$, $a = \\frac{{{hi} - {lo}}}{{2}} = {a}$, $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$.",) * 2, ("Эхлээд дундаж утгыг, дараа нь хэлбэлзлийн хагасыг олоорой.", "Find the middle value first, then half of the swing."), [f"Eq({k}+{a}, {hi})", f"Eq({k}-{a}, {lo})", f"Eq(2*pi/({sp.sstr(b)}), {T})"])


@G_.kind("reverse", 3, [(10, 8, 30, 14, 5), (12, 9, 20, 3, 30), (7, 4, 6, 5, 7)])
def _(k, a, n, H, t):
    s = Q(H - k, a)
    q = Q(t, n)
    h = lambda z: (f"${rat(z)}$ с", f"${rat(z)}$ s")
    w = [(Q(n, 2) if q != Q(1, 2) else Q(n), ("Энэ нь дээд цэгт хүрэх хугацаа.", "That is the time to reach the top.")), (2 * n, ("Энэ нь бүтэн эргэлтийн хугацаа.", "That is the time of a whole turn.")), (t + 2 * n, ("Энэ нь дараагийн эргэлтийнх. Анхныхыг нь асуусан.", "That belongs to the next turn. The first time was asked for.")), (n, ("Энэ үед суудал дундаж өндөртөө буцаж ирнэ.", "At this moment the seat is back at its middle height."))]
    return P(f"Дугуй дээрх суудлын өндөр $h = {k} + {a}\\sin \\frac{{\\pi t}}{{{n}}}$ метр. $t$-г секундээр, өнцгийг радианаар хэмжинэ. Суудал анх хэдэн секундийн дараа ${H}$ м өндөрт байх вэ?", f"The height of a seat on a wheel is $h = {k} + {a}\\sin \\frac{{\\pi t}}{{{n}}}$ metres. $t$ is in seconds and the angle is in radians. After how many seconds is it first at a height of ${H}$ m?",
             h(t), [(h(z), "arith", f) for z, f in w],
             (f"${k} + {a}\\sin \\frac{{\\pi t}}{{{n}}} = {H}$, иймд $\\sin \\frac{{\\pi t}}{{{n}}} = {rat(s)}$. Анх $\\frac{{\\pi t}}{{{n}}} = {pf(q)}$ үед биелнэ: $t = {t}$.", f"${k} + {a}\\sin \\frac{{\\pi t}}{{{n}}} = {H}$, so $\\sin \\frac{{\\pi t}}{{{n}}} = {rat(s)}$. This first happens when $\\frac{{\\pi t}}{{{n}}} = {pf(q)}$, so $t = {t}$."),
             ("Синусын утгыг олоод, тэр утгыг анх авах өнцгийг нэгж тойргоос хараарай.", "Find the value of the sine, then look on the unit circle for the first angle that has it."), [f"Eq({k}+{a}*sin(pi*{t}/{n}), {H})"] + [f"Ne({k}+{a}*sin(pi*{z}/{n}), {H})" for z in range(1, t)])


@G_.kind("figure", 3, [((2, 10, 18, 10, 2), 15), ((3, 12, 21, 12, 3), 10), ((1, 7, 13, 7, 1), 20)])
def _(ys, st):
    k, a, T = ys[1], ys[1] - ys[0], 4 * st
    b = 2 * PI / T
    fits(sp.cos, -a, b, k, [(st * i, y) for i, y in enumerate(ys)])
    t = table(["$t$", *[f"${st*i}$" for i in range(5)]], [["$h$", *[f"${y}$" for y in ys]]])
    e = lambda k, a, b, s="-": f"$h = {k} {s} {a}\\cos {'' if b == PI else L(b)}t$"
    return P(f"Зочин дугуйн хамгийн доод цэгээс суув. Хүснэгтэд $t$ секундийн дараах өндрийг $h$ метрээр өгчээ. $bt$ өнцгийг радианаар хэмжинэ. Тэгшитгэлийг $h = k - a\\cos bt$ хэлбэрээр, $a > 0$, $b > 0$ байхаар бичээрэй.{t}", f"A visitor gets on a Ferris wheel at its lowest point. The table gives the height $h$ in metres after $t$ seconds. The angle $bt$ is in radians. Write an equation in the form $h = k - a\\cos bt$ with $a > 0$ and $b > 0$.{t}",
             e(k, a, b), [(e(k, 2 * a, b), "whole-swing"), (e(ys[2], a, b), "midline", ("$k$ нь дээд цэгийн биш, төвийн өндөр.", "$k$ is the height of the centre, not of the top.")), (e(k, a, 2 * b), "half-period", ("Доод цэгээс дээд цэг хүртэл зөвхөн хагас үе өнгөрнө.", "From the bottom to the top is only half a period.")), (e(k, a, b, "+"), "sign", ("Энэ томьёо $t = 0$ үед дээд цэгийг өгнө.", "This formula gives the top of the wheel at $t = 0$."))],
             (f"Төв ${k}$ м, радиус ${ys[2]} - {k} = {a}$ м, үе ${T}$ с. $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$.", f"The centre is at ${k}$ m, the radius is ${ys[2]} - {k} = {a}$ m and the period is ${T}$ s. $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$."),
             ("Өндөр хэдэн секундийн дараа эхний утгандаа буцаж ирэх вэ?", "After how many seconds is the height back at its first value?"), [f"Eq({k}-{a}*cos(2*pi*{st*i}/{T}), {y})" for i, y in enumerate(ys)])


@G_.kind("find-the-mistake", 2, [(10, 8, 60), (15, 12, 90), (9, 7, 40)])
def _(k, a, T):
    b = 2 * PI / T
    e = lambda k, a, b: f"$h = {k} + {a}\\sin {L(b)}t$"
    return P(f"Дугуйн төв ${k}$ м өндөрт, радиус ${a}$ м, нэг эргэлт ${T}$ секунд. $t$-г секундээр, өнцгийг радианаар хэмжинэ. Төвийн өндрөөс өгсөх суудалд Тэмүүлэн $h = {k+a} + {a}\\sin {T}t$ гэсэн загвар бичжээ. Энд хоёр алдаа бий. Зөв загварыг бичээрэй.",
             f"A wheel has its centre at ${k}$ m, radius ${a}$ m, and one turn takes ${T}$ seconds. $t$ is in seconds and the angle is in radians. For a seat that starts level with the centre and goes up, Temuulen wrote $h = {k+a} + {a}\\sin {T}t$. There are two mistakes. Write the correct model.",
             e(k, a, b), [(e(k, a, T), "b-as-period", ("Дундаж шугамыг зассан ч үеийг $b$ гэж авсан хэвээр байна.", "The midline is right now, but the period is still used as $b$.")), (e(k + a, a, b), "midline", ("$b$-г зассан ч дундаж шугам нь дээд цэгийн өндөр хэвээр байна.", "$b$ is right now, but the midline is still the height of the top.")), (e(k, 2 * a, b), "whole-swing", ("Амплитуд нь диаметр биш, радиус.", "The amplitude is the radius, not the diameter.")), (e(k, a, b / 2), "arith", ("$\\pi$ биш, $2\\pi$-г үед хуваана.", "It is $2\\pi$, not $\\pi$, that is divided by the period."))],
             (f"$k$ нь төвийн өндөр ${k}$, дээд цэгийнх биш. $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$, үе өөрөө биш.", f"$k$ is the height of the centre, ${k}$, not of the top. $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$, not the period itself."),
             ("$t = 0$ үед түүний загвар ямар өндөр өгөх вэ?", "What height does his model give at $t = 0$?"), [f"Eq({k}+{a}*sin(0), {k})", f"Eq(2*pi/({sp.sstr(b)}), {T})", f"Ne({k+a}, {k})"])


@G_.kind("compare", 3, [(0, 75, 60), (1, 15, 60), (2, 50, 1)])
def _(i, n, s):
    T = Q(s, n)
    b = 2 * PI / T
    st = [(f"Зүрх минутад ${n}$ удаа цохилно. Цусны даралтыг $y = k + a\\sin bt$ загвараар бичжээ.", f"A heart beats ${n}$ times a minute. The blood pressure is modelled by $y = k + a\\sin bt$"),
          (f"Хүн минутад ${n}$ удаа амьсгална. Уушгин дахь агаарын хэмжээг $y = k + a\\sin bt$ загвараар бичжээ.", f"A person takes ${n}$ breaths a minute. The amount of air in the lungs is modelled by $y = k + a\\sin bt$"),
          (f"Цахилгаан сүлжээний хувьсах гүйдэл секундэд ${n}$ бүтэн хэлбэлзэл хийнэ. Гүйдлийг $y = a\\sin bt$ загвараар бичжээ.", f"The alternating current in the mains makes ${n}$ full oscillations a second. The current is modelled by $y = a\\sin bt$")][i]
    return P(st[0] + " $t$-г секундээр, $bt$ өнцгийг радианаар хэмжинэ. $b > 0$ бол $b$-г олоорой.", st[1] + ". $t$ is in seconds and the angle $bt$ is in radians. Find $b$ if $b > 0$.",
             m(b), [(m(2 * PI * T), "times-b", ("$2\\pi$-г үеээр үржүүлэхгүй, үед хуваана.", "Divide $2\\pi$ by the period, do not multiply.")), (m(2 * PI * n * (1 if s == 60 else 60)), "arith", ("$t$ секундээр хэмжигдэнэ. Минут, секундийг сайтар хараарай.", "$t$ is measured in seconds. Watch the minutes and the seconds.")), (m(T), "b-as-period", ("Энэ нь үе өөрөө.", "That is the period itself.")), (m(b / 2), "arith", ("Бүтэн үе $2\\pi$-д харгалзана, $\\pi$-д биш.", "A whole period belongs to $2\\pi$, not to $\\pi$.")), (m(sp.Integer(n)), "arith", ("Энэ нь давтамж. $2\\pi$ ороогүй байна.", "That is how often it repeats. $2\\pi$ is missing."))],
             (f"Үе ${s} \\div {n} = {rat(T)}$ с. $b = 2\\pi \\div {rat(T)} = {L(b)}$.", f"The period is ${s} \\div {n} = {rat(T)}$ s. $b = 2\\pi \\div {rat(T)} = {L(b)}$."),
             ("Нэг бүтэн үе хэдэн секунд үргэлжлэх вэ?", "How many seconds does one whole period last?"), [f"Eq(2*pi*Rational({n},{s}), {sp.sstr(b)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэгж тойрог, радиан, долгионыг хамтад нь хэрэглэнэ.", "Use the unit circle, radians and waves together."),
         ("Сэдвийн хэд хэдэн санааг нэг бодлогод холбох.", "Join several ideas of the unit in one problem."),
         ("Зураг зураад цэгийн координат, тэгш хэм, үелэх чанараас эхлээрэй.", "Draw the circle and start from coordinates, symmetry and repetition."))
AN = {"a": ("үргэлж үнэн", "always true"), "s": ("заримдаа үнэн", "sometimes true"), "n": ("хэзээ ч үнэн биш", "never true")}


@H.kind("explain", 2, [("\\sin(-x) = -\\sin x", "a"), ("\\sin x + \\cos x = 1", "s"), ("\\sin x = \\cos x + 2", "n")])
def _(e, k):
    why = {"a": ("$x$ ба $-x$ өнцгийн цэгүүд $x$ тэнхлэгийн хувьд тэгш хэмтэй. Өндрүүд нь эсрэг тэмдэгтэй.", "The points of $x$ and $-x$ are mirror images in the $x$-axis, so their heights are opposite."),
           "s": ("$x = 0$ үед $0 + 1 = 1$, үнэн. $x = \\pi$ үед $0 + (-1) = -1$, худал.", "At $x = 0$, $0 + 1 = 1$, which is true. At $x = \\pi$, $0 + (-1) = -1$, which is not."),
           "n": ("Зөвхөн $\\sin x = 1$ ба $\\cos x = -1$ үед тэнцэх байсан. Нэг цэгийн хоёр координат ийм байж чадахгүй.", "They could be equal only if $\\sin x = 1$ and $\\cos x = -1$. No point of the circle has both.")}[k]
    chk = {"a": ["Eq(sin(-pi/6), -sin(pi/6))", "Eq(sin(-5*pi/3), -sin(5*pi/3))"], "s": ["Eq(sin(0)+cos(0), 1)", "Ne(sin(pi)+cos(pi), 1)"], "n": ["sqrt(2) < 2", "Eq(sin(3*pi/4)-cos(3*pi/4), sqrt(2))"]}[k]
    fb = {"a": ("Тохирохгүй ганц $x$ олдоход л үргэлж үнэн биш болно. $x = \\pi$ үед шалгаарай.", "One $x$ that fails is enough. Test $x = \\pi$."), "s": ("Хэд хэдэн $x$ аваад хоёр талыг жишээрэй.", "Take several values of $x$ and compare the two sides."), "n": ("Энэ тэнцэтгэл $x = 0$ үед биелнэ.", "This equality holds at $x = 0$."),
          "z": ("$x = 0$-ээс өөр утгууд дээр ч шалгаарай.", "Test other values besides $x = 0$.") if k != "n" else ("$x = 0$ үед зүүн тал $0$, баруун тал $3$.", "At $x = 0$ the left side is $0$ and the right side is $3$.")}
    return P(f"$x$ нь дурын өнцөг. ${e}$ тэнцэтгэл үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"$x$ is any angle. Is ${e}$ always true, sometimes true or never true?",
             AN[k], [(AN[z], "arith", fb[z]) for z in AN if z != k] + [(("зөвхөн $x = 0$ үед үнэн", "only when $x = 0$"), "arith", fb["z"])], why, ("$0$, $\\frac{\\pi}{2}$, $\\pi$ зэрэг хялбар утгууд дээр шалгаарай.", "Test easy values such as $0$, $\\frac{\\pi}{2}$ and $\\pi$."), chk)


@H.kind("figure", 2, [(150,), (120,), (45,)])
def _(d):
    v = si(d) / 2
    fg = circ({"A": 0, "P": d}, [polygon("O", "A", "P", fill=True)], show=("A", "P", "O"))
    return P(f"Нэгж тойрог дээр $A$ цэг $(1,\\ 0)$, $P$ цэг ${dg(d)}$ өнцөгт байна. $OAP$ гурвалжны талбайг яг утгаар олоорой.", f"On the unit circle $A$ is the point $(1,\\ 0)$ and $P$ is at the angle ${dg(d)}$. Find the exact area of triangle $OAP$.",
             m(v), [(m(2 * v), "arith", ("Гурвалжны талбайн $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of a triangle was forgotten.")), (m(abs(co(d)) / 2) if abs(co(d)) != abs(si(d)) else m(sp.Rational(1, 4)), "swap-xy" if abs(co(d)) != abs(si(d)) else "arith", ("Өндөр нь $P$ цэгийн $y$ координат, өөрөөр хэлбэл синус.", "The height is the $y$ coordinate of $P$, which is the sine.") if abs(co(d)) != abs(si(d)) else (f"$\\sin {dg(d)}$ нь $\\frac{{1}}{{2}}$ биш, ${L(si(d))}$.", f"$\\sin {dg(d)}$ is ${L(si(d))}$, not $\\frac{{1}}{{2}}$.")), (m(v / 2), "arith"), (m(rad(d) / 2), "arith", ("Энэ нь секторын талбай. Гурвалжных биш.", "That is the area of the sector, not of the triangle."))],
             (f"Суурь $OA = 1$, өндөр $\\sin {dg(d)} = {L(si(d))}$. Талбай $\\frac{{1}}{{2}} \\cdot 1 \\cdot {L(si(d))} = {L(v)}$.", f"The base is $OA = 1$ and the height is $\\sin {dg(d)} = {L(si(d))}$. The area is $\\frac{{1}}{{2}} \\cdot 1 \\cdot {L(si(d))} = {L(v)}$."),
             ("$OA$-г суурь болговол өндөр нь юу вэ?", "If $OA$ is the base, what is the height?"), [f"Eq(sin({d}*pi/180)/2, {sp.sstr(v)})"], fig=fg)


@H.kind("figure", 3, [(6, 120), (9, 140), (12, 150)])
def _(r, d):
    s = r * rad(d)
    a = L(s)
    fg = geo_fig({"O": (0, 0), "A": (4, 0), "B": (4 * math.cos(math.radians(d)), 4 * math.sin(math.radians(d)))}, [circle("O", 4), seg("O", "A"), seg("O", "B"), arc("O", 4, 0, d, color="accent"), ang("O", "A", "B", f"{d}°")], show=("O", "A", "B"), height=170)
    U = lambda t: (f"${t}$ м", f"${t}$ m")
    return P(f"Дугуй талбайн радиус ${r}$ м. $A$ цэгээс $B$ цэг хүртэл зурагт тодруулсан нумаар явах зам $O$ төвөөр дайрч явах замаас хэдэн метрээр урт вэ? Яг утгаар, $\\pi$-тэй бичээрэй.", f"A round field has radius ${r}$ m. How many metres longer is the way from $A$ to $B$ along the highlighted arc than the way through the centre $O$? Give the exact value with $\\pi$.",
             U(f"{a} - {2*r}"), [(U(f"{a} - {r}"), "arith", ("Төвөөр явахад хоёр радиус туулна.", "The way through the centre is two radii long.")), (U(a), "arith", ("Энэ нь зөвхөн нумын урт.", "That is only the length of the arc.")), (U(f"{L(2*r*PI - s)} - {2*r}"), "arith", ("Энд урт нумыг авчээ.", "The longer arc was used here.")), (U(f"{L(s/2)} - {2*r}"), "full-turn")],
             (f"Нум: ${r} \\cdot {L(rad(d))} = {a}$ м. Төвөөр: $2 \\cdot {r} = {2*r}$ м. Ялгавар ${a} - {2*r}$ м.", f"Arc: ${r} \\cdot {L(rad(d))} = {a}$ m. Through the centre: $2 \\cdot {r} = {2*r}$ m. The difference is ${a} - {2*r}$ m."),
             ("Хоёр замын уртыг тус тусад нь олоорой.", "Find the length of each way."), [f"Eq({r}*{d}*pi/180 - 2*{r}, {sp.sstr(s)} - {2*r})", f"{sp.sstr(s)} > {2*r}"], fig=fg)


@H.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    e, v, how, w, c = [
        ("\\cos 20^\\circ + \\cos 160^\\circ + \\sin 270^\\circ", "-1", ("$20^\\circ$ ба $160^\\circ$-ын цэг $y$ тэнхлэгийн хувьд тэгш хэмтэй тул косинусуудын нийлбэр $0$. $\\sin 270^\\circ = -1$.", "The points of $20^\\circ$ and $160^\\circ$ are mirror images in the $y$-axis, so the cosines add up to $0$. $\\sin 270^\\circ = -1$."), ["1", "0", "-\\frac{1}{2}"], "Eq(simplify(cos(pi/9)+cos(8*pi/9)+sin(3*pi/2)), -1)"),
        ("\\sin 35^\\circ + \\sin 215^\\circ + \\cos 60^\\circ", "\\frac{1}{2}", ("$35^\\circ$ ба $215^\\circ$-ын цэг эх цэгийн хоёр талд эсрэг байрлах тул синусуудын нийлбэр $0$. $\\cos 60^\\circ = \\frac{1}{2}$.", "The points of $35^\\circ$ and $215^\\circ$ are opposite each other, so the sines add up to $0$. $\\cos 60^\\circ = \\frac{1}{2}$."), ["\\frac{\\sqrt{3}}{2}", "0", "1"], "Eq(simplify(sin(7*pi/36)+sin(43*pi/36)+cos(pi/3)), Rational(1,2))"),
        ("\\sin 10^\\circ - \\sin 170^\\circ + \\cos 180^\\circ", "-1", ("$10^\\circ$ ба $170^\\circ$-ын цэг ижил өндөртэй тул синусуудын ялгавар $0$. $\\cos 180^\\circ = -1$.", "The points of $10^\\circ$ and $170^\\circ$ are at the same height, so the sines cancel. $\\cos 180^\\circ = -1$."), ["1", "0", "-2"], "Eq(simplify(sin(pi/18)-sin(17*pi/18)+cos(pi)), -1)")][i]
    fb = ("Эхний хоёр гишүүн устах уу? Сүүлийн гишүүний яг утга хэд вэ?", "Do the first two terms cancel? What is the exact value of the last term?")
    return P(f"Тооны машингүйгээр ${e}$ илэрхийллийн утгыг олоорой.", f"Without a calculator find the value of ${e}$.", f"${v}$", [(f"${z}$", "arith", fb) for z in w], how,
             ("Эхний хоёр өнцгийн цэгийг нэгж тойрог дээр зураарай.", "Draw the points of the first two angles on the unit circle."), [c])


@H.kind("reverse", 3, [("sin", Q(1, 6), Q(1, 2), 4, 3), ("cos", Q(1, 3), Q(0), 6, -2), ("sin", Q(1, 6), Q(3, 2), 2, 5)])
def _(f, q1, q2, a, k):
    fn = sp.sin if f == "sin" else sp.cos
    s1, s2 = fn(q1 * PI), fn(q2 * PI)
    y1, y2 = a * s1 + k, a * s2 + k
    s = lambda x, y: f"$({x},\\ {y})$"
    co_ = lambda z: "a" if z == 1 else "-a" if z == -1 else "\\frac{1}{2}a"
    eq = lambda z, y: f"{co_(z)} + k = {y}"
    return P(f"$y = a\\{f} x + k$ функцийн график ${pr(q1*PI, y1)}$ ба ${pr(q2*PI, y2)}$ цэгийг дайрна. $(a,\\ k)$ хосыг бичээрэй.", f"The graph of $y = a\\{f} x + k$ passes through ${pr(q1*PI, y1)}$ and ${pr(q2*PI, y2)}$. Write the pair $(a,\\ k)$.",
             s(a, k), [(s(k, a), "swap-xy", ("$a$ ба $k$-гийн байрыг сольжээ.", "$a$ and $k$ are swapped.")), (s(abs(y1 - y2), k), "arith", ("Орлуулж шалгаарай: энэ хос хоёр цэгийн аль алинд нь таарахгүй.", "Substitute and check: this pair does not fit both points.")), (s(y2, y1), "arith", ("Цэгийн $y$ утгууд нь $a$ ба $k$ биш.", "The $y$ values of the points are not $a$ and $k$.")), (s(-a, k), "sign", ("Орлуулж шалгаарай: $a$-гийн тэмдэг буруу байна.", "Substitute and check: the sign of $a$ is wrong.")), (s(a, -k), "sign", ("Орлуулж шалгаарай: $k$-гийн тэмдэг буруу байна.", "Substitute and check: the sign of $k$ is wrong."))],
             (f"${eq(s1, y1)}$ ба ${eq(s2, y2)}$. Системийг бодвол $a = {a}$, $k = {k}$.", f"${eq(s1, y1)}$ and ${eq(s2, y2)}$. Solving the system gives $a = {a}$, $k = {k}$."),
             ("Цэг бүрийг орлуулж хоёр тэгшитгэл гаргаарай.", "Substitute each point to get two equations."), [f"Eq({a}*{f}({S(q1)}*pi)+({k}), {y1})", f"Eq({a}*{f}({S(q2)}*pi)+({k}), {y2})"])


@H.kind("compare", 3, [("sin", (1, 2, 3)), ("cos", (1, 2, 3)), ("sin", (4, 5, 6))])
def _(f, ns):
    fn = math.sin if f == "sin" else math.cos
    v = dict(zip("abc", map(fn, ns)))
    o = sorted(v, key=v.get)
    how = {("sin", 1): ("Гурвуулаа эерэг. $\\frac{\\pi}{2} \\approx 1.57$ дээр синус хамгийн их. $2$ нь түүнд хамгийн ойр, $3$ нь хамгийн хол.", "All three are positive. Sine is greatest at $\\frac{\\pi}{2} \\approx 1.57$. $2$ is nearest to it and $3$ is farthest."),
           ("cos", 1): ("$0$-ээс $\\pi \\approx 3.14$ хүртэл косинус байнга буурна. Өнцөг их бол косинус нь бага.", "From $0$ to $\\pi \\approx 3.14$ cosine keeps falling. The larger the angle, the smaller the cosine."),
           ("sin", 4): ("Гурвуулаа сөрөг. $\\frac{3\\pi}{2} \\approx 4.71$ дээр синус хамгийн бага. $5$ нь түүнд хамгийн ойр, $6$ нь хамгийн хол.", "All three are negative. Sine is least at $\\frac{3\\pi}{2} \\approx 4.71$. $5$ is nearest to it and $6$ is farthest.")}[(f, ns[0])]
    return P(f"$a = \\{f} {ns[0]}$, $b = \\{f} {ns[1]}$, $c = \\{f} {ns[2]}$, өнцгүүд радианаар. $a$, $b$, $c$-г тооны машингүйгээр жишиж, $<$ тэмдгээр өсөх дарааллаар бичээрэй.", f"$a = \\{f} {ns[0]}$, $b = \\{f} {ns[1]}$, $c = \\{f} {ns[2]}$, with the angles in radians. Compare them without a calculator and write $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), orders(o, ("Өнцгүүдийг нэгж тойрог дээр тавиад координатыг нь жишээрэй.", "Put the angles on the unit circle and compare the coordinates.")), how,
             ("$\\frac{\\pi}{2} \\approx 1.57$, $\\pi \\approx 3.14$, $\\frac{3\\pi}{2} \\approx 4.71$.",) * 2, [f"{f}({ns['abc'.index(o[0])]}) < {f}({ns['abc'.index(o[1])]})", f"{f}({ns['abc'.index(o[1])]}) < {f}({ns['abc'.index(o[2])]})"])


@H.kind("figure", 3, [(2, 30), (5, 20), (10, 40)])
def _(h, mi):
    hh, mm = Q(30 * h) + Q(mi, 2), Q(6 * mi)
    d = abs(hh - mm)
    d = min(d, 360 - d)
    n = abs(Q(30 * h) - mm)
    n = min(n, 360 - n)
    fg = {"mode": "clockFace", "clockFace": {"hour": h, "minute": mi}}
    return P("Цагийн зүү ба минутын зүүний хоорондох бага өнцгийг радианаар олоорой. Цагийн зүү хоёр тооны хооронд аажим шилждэг.", "Find the smaller angle between the hour hand and the minute hand, in radians. The hour hand moves slowly between two numbers.",
             m(rad(d)), [(m(rad(n)), "arith", ("Цагийн зүүг яг тоон дээр байна гэж үзжээ.", "The hour hand was taken to point exactly at the number.")), (m(2 * PI - rad(d)), "arith", ("Энэ нь их өнцөг.", "That is the larger angle.")), (m(rad(d) / 2), "full-turn"), (m(sp.Rational(d) / 180), "no-pi")],
             (f"Цагийн зүү ${h} \\cdot 30^\\circ + {mi} \\cdot 0.5^\\circ = {dg(hh)}$, минутын зүү ${mi} \\cdot 6^\\circ = {dg(mm)}$. Хооронд нь ${dg(d)} = {L(rad(d))}$.", f"Hour hand: ${h} \\cdot 30^\\circ + {mi} \\cdot 0.5^\\circ = {dg(hh)}$. Minute hand: ${mi} \\cdot 6^\\circ = {dg(mm)}$. Between them: ${dg(d)} = {L(rad(d))}$."),
             ("Цагийн зүү нэг цагт $30^\\circ$, нэг минутад $0.5^\\circ$ эргэнэ.", "The hour hand turns $30^\\circ$ in an hour and $0.5^\\circ$ in a minute."), [f"Eq(Abs(30*{h}+Rational({mi},2)-6*{mi})*pi/180, {sp.sstr(rad(d))})"], fig=fg)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэцүү боловч зөвхөн энэ сэдвийн мэдлэгээр бодогдоно.", "Hard, but this unit is all you need."),
         ("Тэгш хэм, үелэх чанар, графикийг хослуулан сэтгэх.", "Think with symmetry, periods and graphs together."),
         ("Томьёо хайхаас өмнө тойрог эсвэл график зураарай.", "Draw the circle or the graph before looking for a formula."))


@X.kind("multi-step", 4, [(20, 0), (35, 90), (50, 30)])
def _(a, z5):
    b = [a, a + 90, a + 180, a + 270]
    e = " + ".join(f"\\sin^2 {dg(z)}" for z in b)
    ex = si(z5) ** 2
    v = 2 + ex
    if z5:
        e += f" + \\sin^2 {dg(z5)}"
    last = f" $\\sin^2 {dg(z5)} = {L(ex)}$, " if z5 else ""
    end = [(last + f"нийт ${L(v)}$.") if z5 else "", (last + f"so the total is ${L(v)}$.") if z5 else ""]
    return P(f"${e}$ нийлбэрийг олоорой.", f"Find the sum ${e}$.", m(v),
             [(m(v - 1), "arith", ("Эхний дөрвөн гишүүнийг хоёр хосолвол хос бүр $1$ болно.", "The first four terms make two pairs, and each pair gives $1$.")), (m(v + 2), "arith", ("Гишүүн бүр $1$ биш.", "The single terms are not equal to $1$.")), (m(v - 2), "sign", ("Квадратууд сөрөг биш тул бие биеэ устгахгүй.", "Squares are not negative, so they do not cancel."))],
             (f"$\\sin {dg(b[1])} = \\cos {dg(a)}$, $\\sin {dg(b[2])} = -\\sin {dg(a)}$, $\\sin {dg(b[3])} = -\\cos {dg(a)}$. Эдгээрийн квадратуудын нийлбэр $2(\\sin^2 {dg(a)} + \\cos^2 {dg(a)}) = 2$.{end[0]}", f"$\\sin {dg(b[1])} = \\cos {dg(a)}$, $\\sin {dg(b[2])} = -\\sin {dg(a)}$, $\\sin {dg(b[3])} = -\\cos {dg(a)}$. The squares add up to $2(\\sin^2 {dg(a)} + \\cos^2 {dg(a)}) = 2$.{end[1]}"),
             ("Эхний дөрвөн цэг тойргийг дөрвөн тэнцүү хэсэгт хуваана. Өндрүүдийг нь эхний цэгийн координатаар илэрхийлээрэй.", "The first four points cut the circle into four equal parts. Write their heights with the coordinates of the first point."), ["Eq(sin(pi/6)**2+sin(pi/6+pi/2)**2+sin(pi/6+pi)**2+sin(pi/6+3*pi/2)**2, 2)", f"Eq(simplify(sin({a}*pi/180+pi/2)-cos({a}*pi/180)), 0)"])


@X.kind("modelling", 4, [((1, 6), (1, 4)), ((1, 3), (1, 5)), ((1, 10), (1, 15))])
def _(p, q):
    p, q = Q(*p), Q(*q)
    v = 2 / (p + q)
    h = lambda z: (f"${rat(z)}$ с", f"${rat(z)}$ s")
    return P(f"Хоёр цэг нэгж тойргийн $(1,\\ 0)$ цэгээс зэрэг хөдөлж, нэг нь цагийн зүүний эсрэг секундэд ${pf(p)}$ радиан, нөгөө нь цагийн зүүний дагуу секундэд ${pf(q)}$ радиан эргэнэ. Хэдэн секундийн дараа анх уулзах вэ?",
             f"Two points leave $(1,\\ 0)$ on the unit circle at the same moment. One turns anticlockwise at ${pf(p)}$ radians a second and the other clockwise at ${pf(q)}$ radians a second. After how many seconds do they first meet?",
             h(v), [(h(v / 2), "full-turn", ("Уулзахдаа хамтдаа $\\pi$ биш, $2\\pi$ радиан эргэнэ.", "Until they meet they turn $2\\pi$ radians together, not $\\pi$.")), (h(2 / abs(p - q)), "arith", ("Энэ нь хоёул нэг зүгт эргэсэн үеийн хугацаа.", "That would be right if both turned the same way.")), (h(2 / p), "arith", ("Энэ нь эхний цэгийн бүтэн эргэлтийн хугацаа.", "That is the time of one full turn of the first point.")), (h(2 / q), "arith", ("Энэ нь хоёр дахь цэгийн бүтэн эргэлтийн хугацаа.", "That is the time of one full turn of the second point."))],
             (f"Секундэд хамтдаа ${pf(p)} + {pf(q)} = {pf(p+q)}$ радиан эргэнэ. $2\\pi \\div {pf(p+q)} = {rat(v)}$.", f"Together they turn ${pf(p)} + {pf(q)} = {pf(p+q)}$ radians a second. $2\\pi \\div {pf(p+q)} = {rat(v)}$."),
             ("Анх уулзах хүртэл хоёр цэг хамтдаа хэдэн радиан эргэх вэ?", "How many radians do the two points turn together until they first meet?"), [f"Eq(({S(p)}*pi+{S(q)}*pi)*{S(v)}, 2*pi)"])


@X.kind("explain", 5, [(10, 7), (5, 3), (20, 11)])
def _(n, v):
    h = (v - 1) // 2
    return P(f"$x$ радианаар өгөгдсөн. $\\sin x = \\frac{{x}}{{{n}}}$ тэгшитгэл хэдэн бодит шийдтэй вэ? График ашиглаарай.", f"$x$ is in radians. How many real solutions does $\\sin x = \\frac{{x}}{{{n}}}$ have? Use graphs.",
             f"${v}$", [(f"${h}$", "arith", ("Энэ нь зөвхөн $x > 0$ үеийн шийдийн тоо.", "That counts only the solutions with $x > 0$.")), (f"${2*h}$", "arith", ("$x = 0$ гэсэн шийдийг орхижээ.", "The solution $x = 0$ was left out.")), (f"${v+2}$", "arith", (f"$|x| > {n}$ үед шулуун долгионоос гадуур гарна. Захын огтлолцлыг дахин шалгаарай.", f"For $|x| > {n}$ the line has left the wave. Check the outermost crossings again.")), (f"${h+1}$", "arith", ("$x < 0$ үеийн шийдүүдийг орхижээ.", "The solutions with $x < 0$ were left out."))],
             (f"$|x| > {n}$ үед $\\left|\\frac{{x}}{{{n}}}\\right| > 1$ тул шийд байхгүй. $0 < x \\le {n}$ завсарт шулуун ба долгион ${h}$ удаа огтлолцоно. Тэгш хэмээр $x < 0$ үед мөн ${h}$, дээр нь $x = 0$. Нийт ${v}$.", f"When $|x| > {n}$, $\\left|\\frac{{x}}{{{n}}}\\right| > 1$, so there are no solutions. For $0 < x \\le {n}$ the line and the wave cross ${h}$ {'time' if h == 1 else 'times'}. By symmetry the number for $x < 0$ is also ${h}$, and $x = 0$ is one more. In all ${v}$."),
             (f"$y = \\frac{{x}}{{{n}}}$ шулуун хаана $1$ өндөрт хүрэх вэ? Тэр хүртэл хэдэн долгион багтах вэ?", f"Where does the line $y = \\frac{{x}}{{{n}}}$ reach the height $1$? How many waves fit before that?"),
             {10: ["sin(5*pi/2) > 5*pi/2/10", "sin(3) > 0.3 - 1", "sin(2*pi) < 2*pi/10", "4*pi > 10", "Eq(2*3+1, 7)"], 5: ["sin(pi/2) > pi/2/5", "sin(pi) < pi/5", "2*pi > 5", "Eq(2*1+1, 3)"], 20: ["sin(5*pi/2) > 5*pi/2/20", "sin(9*pi/2) > 9*pi/2/20", "sin(20) < 1", "13*pi/2 > 20", "Eq(2*5+1, 11)"]}[n])


PARTS = [A, B, C, D, E, F_, G_, H, X]
