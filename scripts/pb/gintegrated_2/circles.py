# -*- coding: utf-8 -*-
"""Integrated Math 2 · Circles.

Skill: read a circle through its angles, its chords and tangents, its arcs and
sectors, and its equation, and turn what is read into an equation to solve.
What goes wrong: an inscribed angle is doubled instead of halved or the wrong
arc is taken, the whole chord is put into the right triangle, the outer part of
a secant is multiplied by the chord, r and r^2 are mixed up in the equation and
in the arc and sector formulas, the centre is read with the wrong signs.
Can do it: find the right triangle, the similar triangles or the arc that ties
the data together, write a linear or quadratic equation, reject the root that
does not fit, and say why the figure must be so.
"""
from math import acos, asin, atan, atan2, cos, degrees, hypot, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, ang, arc, circle, geo_fig, lin, note, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "circles", "im2-ci"
TITLE = ("Тойрог", "Circles")
BLURB = ("Төв өнцөг ба тойрогт багтсан өнцөг, хөвч, шүргэгч, огтлогч, нумын урт ба секторын талбай, тойргийн тэгшитгэл.",
         "Central and inscribed angles, chords, tangents and secants, arc length and sector area, and the equation of a circle.")
MASTERY = {
    "skill": ("Тойргийн өнцөг, хөвч, шүргэгч, нум, сектор, тэгшитгэлийг хооронд нь холбож, үл мэдэгдэх хэмжээг тэгшитгэлээр олно.",
              "Connect the angles, chords, tangents, arcs, sectors and the equation of a circle, and find unknown measures with an equation."),
    "mistakes": [
        ("Тойрогт багтсан өнцгийг хагаслахын оронд хоёр дахин авах, эсвэл буруу нумд тулгах.", "Doubling an inscribed angle instead of halving, or using the wrong arc."),
        ("Төвөөс буулгасан перпендикулярын гурвалжинд хөвчийн бүтэн уртыг ашиглах.", "Putting the whole chord into the right triangle with the centre."),
        ("Шүргэгчийн бодлогод радиусыг гипотенуз гэж үзэх.", "Taking the radius for the hypotenuse in a tangent problem."),
        ("Огтлогчийн гадна хэсгийг бүтэн огтлогчоор биш, хөвчөөр үржүүлэх.", "Multiplying the outer part of a secant by the chord instead of the whole secant."),
        ("Нумын урт ба секторын талбайн томьёог сольж хэрэглэх.", "Mixing up the formulas for arc length and sector area."),
        ("Тойргийн тэгшитгэлээс төвийн тэмдэг, эсвэл $r$ ба $r^2$-ыг буруу унших.", "Reading the signs of the centre, or $r$ and $r^2$, wrongly from the equation of a circle."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс тэгш өнцөгт гурвалжин, төстэй гурвалжин, тохирох нумыг олж, шугаман эсвэл квадрат тэгшитгэл зохиож бодоод, нөхцөлд тохирохгүй шийдийг хасна.",
              "Find the right triangle, the similar triangles or the arc in a figure, a table or a story, write and solve a linear or quadratic equation, and reject a root that does not fit."),
}
WHY.update({
    "other-row": ("Мөр бүрийг тус тусад нь шалгаарай.", "Check every row on its own."),
    "example": ("Гурван үгийн нэгээр хариулна. Хэд хэдэн жишээ зурж шалгаарай.", "Answer with one of the three words. Draw a few examples and test them."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${sx(v)}$"


def sx(v):
    """A number with roots as printed."""
    v = sp.nsimplify(v) if isinstance(v, float) else sp.sympify(v)
    if v.is_Rational:
        return rat(v)
    t = sp.latex(sp.radsimp(sp.expand(v))).replace(" ", "")
    if t[0] == "-" and "+" in t:  # -6 + 6 root 2 is printed 6 root 2 - 6
        a, b = t[1:].split("+")
        t = f"{b}-{a}"
    elif t.count("+") == 1 and t.split("+")[1].isdigit():  # the whole number first
        t = "+".join(reversed(t.split("+")))
    return t.replace("+", " + ").replace("-", " - ").strip()


def dg(v):
    return f"${rat(v)}^\\circ$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def at(t, r=4.0, o=(0, 0)):
    return (o[0] + r * cos(radians(t)), o[1] + r * sin(radians(t)))


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def near(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (float(a), float(b))


def angle(v, a, b):
    t = degrees(atan2(a[1] - v[1], a[0] - v[0]) - atan2(b[1] - v[1], b[0] - v[0])) % 360
    return min(t, 360 - t)


def mix(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def touch(p, c, r):
    """The two points where the tangents from p touch the circle (c, r)."""
    a, d = degrees(atan2(p[1] - c[1], p[0] - c[0])), degrees(acos(r / dist(p, c)))
    return at(a + d, r, c), at(a - d, r, c)


def sides(*names, **kw):
    return [seg(s[0], s[1], **kw) for s in names]


def draw(pts, objs, show="", notes=(), texts=(), height=200, plain=()):
    """notes: (p, q, side, text), text beside the middle of pq, on the left of p to q when side > 0. texts: (x, y, text).
    plain: points drawn as a dot without a letter."""
    pts, objs = dict(pts), list(objs)
    for j, (p, q, side, text) in enumerate(notes):
        a, b = pts[p], pts[q]
        L = dist(a, b)
        o = side * (0.46 + 0.13 * (len(str(text)) - 1) * abs(b[1] - a[1]) / L)
        pts[f"n{j}"] = ((a[0] + b[0]) / 2 - (b[1] - a[1]) / L * o, (a[1] + b[1]) / 2 + (b[0] - a[0]) / L * o)
        objs.append(note(f"n{j}", text))
    for j, (x, y, text) in enumerate(texts):
        pts[f"t{j}"] = (x, y)
        objs.append(note(f"t{j}", text))
    f = geo_fig(pts, objs, show=[*show, *plain], height=height)
    for p in f["geo"]["points"]:
        if p["id"] in plain:
            p["label"] = " "
    return f


def fit(pts, size=8.0):
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    return {i: (x * k, y * k) for i, (x, y) in pts.items()}, k


def cir(h, k, r, a=0, b=360, m=96):
    """A circle, or the part of it from a to b degrees, as a path of a grid."""
    return [(round(h + float(r) * cos(radians(a + (b - a) * i / m)), 4), round(k + float(r) * sin(radians(a + (b - a) * i / m)), 4)) for i in range(m + 1)]


def eq(h, k, r2):
    """(x - h)^2 + (y - k)^2 = r^2 as printed."""
    t = lambda v, c: f"{v}^2" if c == 0 else f"({v} {'-' if Q(c) > 0 else '+'} {rat(abs(Q(c)))})^2"
    return f"{t('x', h)} + {t('y', k)} = {rat(r2)}"


def coef(b, x="x"):
    return x if b == 1 else f"{b}{x}"


FORM = ("Хариуг $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрээр бичээрэй.", "Write it in the form $(x - h)^2 + (y - k)^2 = r^2$.")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Төв өнцөг ба тойрогт багтсан өнцөг", "Central and inscribed angles"),
         ("Төв өнцөг тулсан нумтайгаа тэнцүү, тойрогт багтсан өнцөг тулсан нумынхаа хагастай тэнцүү.", "A central angle equals its arc. An inscribed angle is half of its arc."),
         ("Өнцөг ба нумыг холбож, тоолол, дараалал, тэгшитгэлээр олох.", "Tie angles to arcs and find them by counting, with a sequence or with an equation."),
         ("Өнцөг бүрийн тулсан нумыг эхэлж тодорхойлно. Бүтэн тойрог $360^\\circ$.", "First decide which arc each angle stands on. The whole circle is $360^\\circ$."))


@A.kind("figure", 1, [(12, 2, False), (12, 4, True), (10, 3, False)])
def _(N, m, small):
    st = Q(360, N)
    half = m * st / 2
    t = 180 - half if small else half
    c, o = (m - 1, N - m - 1) if small else (N - m - 1, m - 1)
    P_ = {f"p{i}": at(90 - 360 * (i - m / 2) / N) for i in range(N)}
    cnt = sum(1 for i in range(N) if i not in (0, m) and abs(angle(P_[f"p{i}"], P_["p0"], P_[f"p{m}"]) - float(t)) < 1e-6)
    assert cnt == c
    pts = {"O": (0, 0), "A": P_.pop("p0"), "B": P_.pop(f"p{m}"), **P_}
    return P(f"Зурагт тойргийг ${N}$ тэнцүү нумд хуваасан цэгүүдийг харуулав. $A$, $B$-ээс бусад цэгүүд дотор $\\angle APB = {rat(t)}^\\circ$ байх хэдэн $P$ цэг байх вэ?",
             f"The figure shows points that divide a circle into ${N}$ equal arcs. Among the points other than $A$ and $B$, how many points $P$ have $\\angle APB = {rat(t)}^\\circ$?",
             n(c), [w(o, "wrong-arc", "$AB$ хөвчийн нөгөө талд байгаа цэгүүдийг тоолжээ. Тэндээс өөр өнцөг харагдана.", "These are the points on the other side of the chord $AB$. The angle there is different."),
                    w(N - 2, "all-points", "Хөвчийн хоёр талд өнцөг ижил биш.", "The angle is not the same on the two sides of the chord."),
                    w(c + 1, "arcs-for-points", "Цэгийг биш, цэгүүдийн хоорондох нумыг тоолжээ.", "This counts the arcs between the points, not the points."), w(N, "all-points", "Энэ бол бүх цэгийн тоо.", "That is the number of all the points.")],
             (f"Нэг жижиг нум $360^\\circ : {N} = {rat(st)}^\\circ$, $AB$ бага нум ${m} \\cdot {rat(st)}^\\circ = {rat(m*st)}^\\circ$. Их нум дээрх цэгээс $AB$ хөвч ${rat(half)}^\\circ$, бага нум дээрх цэгээс $180^\\circ - {rat(half)}^\\circ = {rat(180-half)}^\\circ$ өнцгөөр харагдана. Бидэнд хэрэгтэй нум дээр ${c}$ цэг бий.",
              f"One small arc is $360^\\circ : {N} = {rat(st)}^\\circ$, so the smaller arc $AB$ is ${m} \\cdot {rat(st)}^\\circ = {rat(m*st)}^\\circ$. From a point of the larger arc the chord $AB$ is seen at ${rat(half)}^\\circ$, from a point of the smaller arc at $180^\\circ - {rat(half)}^\\circ = {rat(180-half)}^\\circ$. The arc we need has ${c}$ points."),
             ("$P$ цэг $AB$ хөвчийн аль талд байхаас өнцөг хамаарна.", "The angle depends on which side of the chord $AB$ the point $P$ is."),
             [f"Eq({'180 - ' if small else ''}Rational({m}*360,{2*N}), {t})", f"Eq({c} + {o} + 2, {N})"],
             fig=draw(pts, [circle("O", 4), seg("A", "B")], show="AB", plain=list(P_), height=190))


@A.kind("multi-step", 2, [(20, 100, 6), (18, 54, 10), (10, 80, 8)])
def _(a, l, N):
    d = Q(l - a, N - 1)
    assert sum(a + i * d for i in range(N)) == 360
    return P(f"Дугуйг хэд хэдэн секторт хуваажээ. Тэдгээрийн төв өнцгүүд арифметик прогресс үүсгэнэ. Хамгийн бага өнцөг ${a}^\\circ$, хамгийн их нь ${l}^\\circ$. Дугуйг хэдэн секторт хуваасан бэ?",
             f"A circle is divided into sectors. Their central angles form an arithmetic sequence. The smallest angle is ${a}^\\circ$ and the largest is ${l}^\\circ$. Into how many sectors is the circle divided?",
             n(N), [w(N // 2, "half-count", f"${a}^\\circ + {l}^\\circ = {a+l}^\\circ$ нь хоёр секторын нийлбэр. Энэ бол ийм хосын тоо.", f"${a}^\\circ + {l}^\\circ = {a+l}^\\circ$ belongs to two sectors. This is the number of such pairs."),
                    w(N - 1, "off-by-one", "Энэ бол зэргэлдээ өнцгүүдийн зөрүүний тоо.", "That is the number of steps between neighbouring angles."),
                    w(Q(360, a), "all-equal", f"Бүх секторыг ${a}^\\circ$ гэж үзжээ.", f"This takes every sector to be ${a}^\\circ$.")],
             (f"Арифметик прогрессийн дундаж ${F(f'{a} + {l}', 2)} = {rat(Q(a+l,2))}$ градус. Бүх төв өнцгийн нийлбэр $360^\\circ$ тул секторын тоо $360 : {rat(Q(a+l,2))} = {N}$.",
              f"The mean of the arithmetic sequence is ${F(f'{a} + {l}', 2)} = {rat(Q(a+l,2))}$ degrees. All the central angles add to $360^\\circ$, so the number of sectors is $360 : {rat(Q(a+l,2))} = {N}$."),
             ("Бүх төв өнцгийн нийлбэр хэд вэ? Дундаж нь хэд вэ?", "What do all the central angles add to? What is their mean?"), [f"Eq({N}*Rational({a}+{l},2), 360)"])


@A.kind("figure", 2, [(36, 100, 3), (60, 80, 2), (20, 110, 4)])
def _(T, ab, z):
    v = Q(180, T)
    on = {"A": 270 - ab / 2, "B": 270 + ab / 2}
    m = 270 - ab / 2 - 130  # M on the way, clockwise from A along the larger arc
    on["M"] = m
    pts = {"O": (0, 0), **{k: at(t) for k, t in on.items()}}
    near(angle(pts["B"], pts["A"], pts["M"]), 65)
    return P(f"Зурагт $M$ цэг $A$-аас гарч, тойргийн их нумаар $B$ рүү жигд хурдтай хөдөлнө. Тойргийг бүтэн нэг тойрох хугацаа нь ${T}$ секунд. $M$ цэг $B$-д хүрэхээс өмнөх $\\angle ABM$-ийн градусыг хөдөлгөөн эхэлснээс хойших $t$ секундээр илэрхийлээрэй.",
             f"In the figure the point $M$ starts at $A$ and moves at a steady speed along the larger arc towards $B$. One whole lap of the circle would take it ${T}$ seconds. Write the number of degrees in $\\angle ABM$, before $M$ reaches $B$, in terms of the time $t$ in seconds since the start.",
             f"${rat(v)}t$", [w(f"${rat(2*v)}t$", "central-for-inscribed", "Энэ нь $AM$ нум буюу төв өнцөг. $B$ орой тойрог дээр байна.", "That is the arc $AM$, the central angle. The vertex $B$ is on the circle."),
                              w(f"${rat(v/2)}t$", "halved-twice", "Нумыг хоёр удаа хагаслажээ.", "The arc has been halved twice."),
                              w(f"$180 - {rat(v)}t$", "wrong-arc", "Энэ өнцөг $t = 0$ үед $180^\\circ$ болно. Гэтэл $\\angle ABM$ тэгээс эхэлж өсдөг.", "This would be $180^\\circ$ at $t = 0$, but $\\angle ABM$ grows from zero.")],
             (f"$M$ цэг $1$ секундэд $360^\\circ : {T} = {rat(2*v)}^\\circ$ нум туулна. $t$ секундэд $AM$ нум ${rat(2*v)}t$ градус болно. $\\angle ABM$ энэ нумд тулсан, тойрогт багтсан өнцөг тул ${rat(v)}t$ градус.",
              f"In $1$ second $M$ covers an arc of $360^\\circ : {T} = {rat(2*v)}^\\circ$. After $t$ seconds the arc $AM$ is ${rat(2*v)}t$ degrees. $\\angle ABM$ is an inscribed angle on this arc, so it is ${rat(v)}t$ degrees."),
             ("$\\angle ABM$ аль нумд тулсан бэ? Тэр нум $1$ секундэд хэдэн градусаар өсөх вэ?", "On which arc does $\\angle ABM$ stand? By how many degrees does this arc grow in $1$ second?"),
             [f"Eq({T}*{rat(v)}, 180)"], fig=draw(pts, [circle("O", 4), *sides("AB", "AM", "BM"), ang("B", "A", "M")], show="ABM", height=190))


@A.kind("figure", 2, [(2,), (4,), (7,)])
def _(p):
    x = Q(360, 2 * p + 1)
    c = p * x
    assert x.q == 1 and c == 180 - x / 2
    X = float(x)
    on = {"A": 90 + X / 2, "B": 90 - X / 2, "C": 90 + X * .12}
    pts = {"O": (0, 0), **{k: at(t) for k, t in on.items()}}
    near(angle(pts["C"], pts["A"], pts["B"]), c)
    return P(f"Зурагт $O$ нь тойргийн төв, $A$, $B$, $C$ цэг тойрог дээр оршино. $\\angle ACB$ нь $\\angle AOB$-ээс ${p}$ дахин их. $\\angle AOB$ хэдэн градус вэ?",
             f"In the figure $O$ is the centre of the circle, and $A$, $B$ and $C$ lie on the circle. $\\angle ACB$ is ${p}$ times $\\angle AOB$. How many degrees is $\\angle AOB$?",
             n(x), [w(Q(180, p + 1), "centre-on-circle", "$AOBC$-г тойрогт багтсан дөрвөн өнцөгт гэж үзжээ. $O$ орой нь тойрог дээр биш.", "This takes $AOBC$ for a quadrilateral inscribed in the circle. Its vertex $O$ is not on the circle."),
                    w(c, "other-angle", "Энэ нь $\\angle ACB$.", "That is $\\angle ACB$."), w(x / 2, "halved", "Энэ нь $\\angle AOB$-ийн хагас.", "That is half of $\\angle AOB$.")],
             (f"$\\angle AOB = x$ гэвэл $C$-г агуулаагүй $AB$ нум $360^\\circ - x$, $\\angle ACB = 180^\\circ - {F('x', 2)}$. Иймд $180 - {F('x', 2)} = {p}x$, $360 = {2*p+1}x$, $x = {rat(x)}$.",
              f"Let $\\angle AOB = x$. The arc $AB$ without $C$ is $360^\\circ - x$, so $\\angle ACB = 180^\\circ - {F('x', 2)}$. Then $180 - {F('x', 2)} = {p}x$, $360 = {2*p+1}x$ and $x = {rat(x)}$."),
             ("$\\angle ACB$ нь их нумд тулна. $\\angle AOB$-г $x$ гээд уг нумыг бичээрэй.", "$\\angle ACB$ stands on the larger arc. Call $\\angle AOB$ $x$ and write that arc."), [f"Eq(180 - Rational({x},2), {p}*{x})"],
             fig=draw(pts, [circle("O", 4), *sides("OA", "OB", "AC", "CB")], show="OABC", height=200))


@A.kind("figure", 2, [(30, 38), (36, 44), (34, 50)])
def _(a, b):
    x = Q(180 - a - b, 4)
    assert x.q == 1
    tips = [a, b, int(x), int(x), 2 * int(x)]
    p, t = [], 100.0
    arcs = [2 * tips[3], 2 * tips[4], 2 * tips[0], 2 * tips[1], 2 * tips[2]]  # P0P1, P1P2, P2P3, P3P4, P4P0
    for k in arcs:
        p.append(t)
        t -= k
    near(100 - t, 360)
    pts = {"O": (0, 0), **{c: at(v) for c, v in zip("ABCDE", p)}}
    for i, c in enumerate("ABCDE"):
        near(angle(pts[c], pts["ABCDE"[(i + 2) % 5]], pts["ABCDE"[(i + 3) % 5]]), tips[i])
    return P(f"Зурагт таван хошуут одны таван орой бүгд тойрог дээр оршино. Хошуунуудын өнцөг: $\\angle A = {a}^\\circ$, $\\angle B = {b}^\\circ$, $\\angle C = \\angle D = x^\\circ$, $\\angle E = (2x)^\\circ$. $E$ хошууны өнцөг хэдэн градус вэ?",
             f"In the figure all five points of the star lie on a circle. The angles at the points of the star are $\\angle A = {a}^\\circ$, $\\angle B = {b}^\\circ$, $\\angle C = \\angle D = x^\\circ$ and $\\angle E = (2x)^\\circ$. How many degrees is the angle at $E$?",
             n(2 * x), [w(x, "stopped-early", "Энэ нь $x$. $E$ дэх өнцөг $2x$.", "That is $x$. The angle at $E$ is $2x$."),
                        w(180 - a - b, "stopped-early", "Энэ нь $C$, $D$, $E$ хошууны гурван өнцгийн нийлбэр.", "That is the sum of the three angles at $C$, $D$ and $E$."),
                        w(Q(360 - a - b, 2), "arcs-for-angles", "Нумуудын нийлбэр $360^\\circ$, харин өнцгүүд нь тэдгээрийн хагас.", "The arcs add to $360^\\circ$, but the angles are half of them.")],
             (f"Таван хошууны өнцгийн тулсан таван нум нийлээд бүтэн тойрог болно. Иймд өнцгүүдийн нийлбэр $360^\\circ : 2 = 180^\\circ$. ${a} + {b} + x + x + 2x = 180$, $4x = {180-a-b}$, $x = {x}$, $2x = {2*x}$.",
              f"The five arcs on which the angles stand make up the whole circle, so the angles add to $360^\\circ : 2 = 180^\\circ$. ${a} + {b} + x + x + 2x = 180$, $4x = {180-a-b}$, $x = {x}$ and $2x = {2*x}$."),
             ("Хошуу бүрийн өнцөг аль нумд тулахыг зурагт тэмдэглээрэй. Таван нум нийлээд юу болох вэ?", "Mark the arc on which each angle stands. What do the five arcs make together?"), [f"Eq({a}+{b}+4*{x}, 180)"],
             fig=draw(pts, [circle("O", 4), *sides("AC", "CE", "EB", "BD", "DA"), *[ang(c, "ABCDE"[(i + 2) % 5], "ABCDE"[(i + 3) % 5]) for i, c in enumerate("ABCDE")]], show="ABCDE", height=220))


INFO = {
    "far": ("$C$-г агуулаагүй $AB$ нум $100^\\circ$", "the arc $AB$ without $C$ is $100^\\circ$", True),
    "aob": ("$\\angle AOB = 100^\\circ$", "$\\angle AOB = 100^\\circ$", False),
    "eq": ("$AB$ хөвч радиустай тэнцүү", "the chord $AB$ is as long as the radius", False),
    "dia": ("$AB$ нь диаметр", "$AB$ is a diameter", True),
    "same": ("$\\angle ADB = 50^\\circ$, $D$ тойрог дээр, $AB$-ийн $C$ байгаа талд", "$\\angle ADB = 50^\\circ$, $D$ is on the circle, on the same side of $AB$ as $C$", True),
    "small": ("$AB$ бага нум $80^\\circ$", "the smaller arc $AB$ is $80^\\circ$", False),
    "oab": ("$\\angle OAB = 40^\\circ$, $O$ ба $C$ нь $AB$-ийн нэг талд", "$\\angle OAB = 40^\\circ$, and $O$ and $C$ are on the same side of $AB$", True),
}


@A.kind("explain", 3, [(["far", "aob", "eq", "dia"],), (["small", "same", "oab", "eq"],), (["aob", "far", "small", "same"],)])
def _(ks):
    good = [i + 1 for i, k in enumerate(ks) if INFO[k][2]]
    bad = [i + 1 for i, k in enumerate(ks) if not INFO[k][2]]
    t = lambda j, h: table(h, [(f"${i + 1}$", INFO[k][j]) for i, k in enumerate(ks)])
    one = "Эдгээр мөрд $C$ цэг $AB$-ийн аль талд байх нь тодорхойгүй. Иймд хоёр өөр өнцөг гарч болно.", "These rows leave open on which side of $AB$ the point $C$ is. So two different angles are possible."
    return P(f"$A$, $B$, $C$ цэг $O$ төвтэй тойрог дээр оршино. Хүснэгтийн мөр бүр нэг мэдээлэл өгнө. Ганцаараа $\\angle ACB$-г нэг утгатай тодорхойлох мэдээлэлтэй бүх мөрийн дугаарыг бичээрэй.{t(0, ('Дугаар', 'Мэдээлэл'))}",
             f"The points $A$, $B$ and $C$ lie on a circle with centre $O$. Each row of the table gives one piece of information. Write the numbers of all rows that on their own fix the size of $\\angle ACB$.{t(1, ('Number', 'Information'))}",
             ls(good), [w(ls(bad), "opposite", *one), w(ls(sorted(good + bad[:1])), "one-too-many", f"${bad[0]}$ дугаартай мөрийг шалгаарай. Тэнд $C$ цэг $AB$-ийн аль ч талд байж болно.", f"Check row ${bad[0]}$. There $C$ can be on either side of $AB$."),
                        w(ls([1, 2, 3, 4]), "all-rows", "Зарим мөрд $C$ цэг $AB$-ийн аль талд байхаас хамаарч хоёр өөр өнцөг гарна.", "In some rows two different angles are possible, depending on the side of $AB$ on which $C$ is.")],
             (f"$C$ байрлах талыг мэдэхгүй бол $\\angle ACB$ хоёр утгатай байж болно, тэдгээрийн нийлбэр $180^\\circ$. $C$-ийн тал нь тодорхой, эсвэл хоёр талд өнцөг нь ижил $90^\\circ$ байх мөрүүд: {ls(good)}.",
              f"When the side on which $C$ lies is not known, $\\angle ACB$ can have two values that add to $180^\\circ$. The side is known, or the angle is $90^\\circ$ on both sides, in these rows: {ls(good)}."),
             ("Мөр бүрд $C$ цэгийг $AB$-ийн хоёр талд байрлуулж үзээрэй. Өнцөг өөрчлөгдөх үү?", "For each row try $C$ on both sides of $AB$. Does the angle change?"), None)


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Тойрогт багтсан олон өнцөгт", "Polygons inscribed in a circle"),
         ("Тойрогт багтсан дөрвөн өнцөгтийн эсрэг өнцгүүдийн нийлбэр $180^\\circ$. Энэ чанараар дөрвөн цэг нэг тойрог дээр байгааг ч таньж болно.", "Opposite angles of a quadrilateral inscribed in a circle add to $180^\\circ$. The same property tells when four points lie on one circle."),
         ("Багтсан олон өнцөгтийн өнцгийг нумаар олж, нуугдсан тойргийг таних.", "Find the angles of inscribed polygons from arcs and recognise a hidden circle."),
         ("Өнцөг бүрийг тулсан нумын хагасаар бичээд, нумуудаа нэмж үзээрэй.", "Write every angle as half of its arc, then add the arcs."))

ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
CLAIM = [
    (0, "Тойрогт багтсан параллелограмм нь тэгш өнцөгт байна.", "A parallelogram inscribed in a circle is a rectangle.",
     "Параллелограммын эсрэг өнцгүүд тэнцүү. Тойрогт багтсан тул тэдгээрийн нийлбэр $180^\\circ$. Иймд өнцөг бүр $90^\\circ$ байх ёстой.", "Opposite angles of a parallelogram are equal. In a circle they add to $180^\\circ$. So every angle must be $90^\\circ$.",
     {1: ("Налуу өнцөгтэй параллелограммын эсрэг өнцгүүдийн нийлбэр $180^\\circ$ биш тул тойрогт багтахгүй.", "In a slanted parallelogram opposite angles do not add to $180^\\circ$, so it does not fit in a circle."),
      2: ("Тэгш өнцөгт нь параллелограмм бөгөөд тойрогт багтдаг.", "A rectangle is a parallelogram and it can be inscribed in a circle.")}),
    (2, "Тойрогт багтсан дөрвөн өнцөгтийн хоёр эсрэг өнцөг хоёулаа хурц байна.", "Two opposite angles of a quadrilateral inscribed in a circle are both acute.",
     "Хурц хоёр өнцгийн нийлбэр $180^\\circ$-аас бага. Гэтэл тойрогт багтсан дөрвөн өнцөгтийн эсрэг өнцгүүдийн нийлбэр яг $180^\\circ$.", "Two acute angles add to less than $180^\\circ$, but opposite angles of an inscribed quadrilateral add to exactly $180^\\circ$.",
     {0: ("Тойрогт багтсан тэгш өнцөгтийг бодоорой. Түүний өнцгүүд хурц биш.", "Think of a rectangle in a circle. Its angles are not acute."), 1: ("Эсрэг хоёр өнцөг хурц бол нийлбэр нь $180^\\circ$-д хүрэхгүй.", "If two opposite angles are acute, their sum does not reach $180^\\circ$.")}),
    (1, "Тойрогт багтсан дөрвөн өнцөгтийн хоёр эсрэг өнцөг хоорондоо тэнцүү байна.", "Two opposite angles of a quadrilateral inscribed in a circle are equal.",
     "Эсрэг өнцгүүдийн нийлбэр $180^\\circ$. Тэдгээр $90^\\circ$ ба $90^\\circ$ байвал тэнцүү, $80^\\circ$ ба $100^\\circ$ байвал тэнцүү биш. Хоёр тохиолдол хоёулаа боломжтой.", "The opposite angles add to $180^\\circ$. They are equal when they are $90^\\circ$ and $90^\\circ$, and not equal when they are $80^\\circ$ and $100^\\circ$. Both cases are possible.",
     {0: ("Эсрэг өнцгүүд $80^\\circ$ ба $100^\\circ$ байж болно.", "The opposite angles can be $80^\\circ$ and $100^\\circ$."), 2: ("Тойрогт багтсан тэгш өнцөгтийн эсрэг өнцгүүд тэнцүү.", "In a rectangle in a circle the opposite angles are equal.")}),
]


@B.kind("explain", 1, [(0,), (1,), (2,)])
def _(i):
    r, mn, en, ym, ye, fb = CLAIM[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.", f"“{en}” How often is this true? Answer with one of these three: always, sometimes, never.",
             ASN[r], [(ASN[k], "claim", fb[k]) for k in range(3) if k != r] + [(("энэ мэдээллээр шийдэж болохгүй", "cannot be decided"), "example")], (ym, ye),
             ("Эсрэг хоёр өнцгийн нийлбэрийг ашиглаарай.", "Use the sum of two opposite angles."), None)


@B.kind("figure", 2, [(8, 7), (3, 8), (11, 12)])
def _(b, c):
    x = int((-b + sqrt(b * b + 720)) / 2)
    A_, B_, C_, D_ = x * x, c * x, b * x, 180 - c * x
    assert A_ + C_ == 180 and 0 < D_
    s = (max(0, 2 * B_ - 2 * C_) + 2 * min(A_, B_)) / 2  # arc CD, anywhere between the two bounds
    a2, a4 = 2 * A_ - s, 2 * B_ - s
    a1 = 360 - a2 - a4 - s
    assert min(a1, a2, a4) > 25
    t = 200.0
    on = {"A": t, "B": t - a1, "C": t - a1 - a2, "D": t - a1 - a2 - s}
    pts = {"O": (0, 0), **{k: at(v) for k, v in on.items()}}
    near(angle(pts["A"], pts["D"], pts["B"]), A_), near(angle(pts["B"], pts["A"], pts["C"]), B_), near(angle(pts["D"], pts["A"], pts["C"]), D_)
    y = x + b
    return P(f"Зурагт $ABCD$ дөрвөн өнцөгт тойрогт багтсан. $\\angle A = (x^2)^\\circ$, $\\angle B = ({c}x)^\\circ$, $\\angle C = ({b}x)^\\circ$. $\\angle D$ хэдэн градус вэ?",
             f"In the figure quadrilateral $ABCD$ is inscribed in a circle. $\\angle A = (x^2)^\\circ$, $\\angle B = ({c}x)^\\circ$ and $\\angle C = ({b}x)^\\circ$. How many degrees is $\\angle D$?",
             n(D_), [w(B_, "other-angle", "Энэ нь $\\angle B$. $\\angle D$ түүнийг $180^\\circ$ хүртэл гүйцээнэ.", "That is $\\angle B$. $\\angle D$ completes it to $180^\\circ$."), w(x, "stopped-early", "Энэ нь $x$.", "That is $x$."), w(A_, "other-angle", "Энэ нь $\\angle A$.", "That is $\\angle A$.")],
             (f"$\\angle A + \\angle C = 180^\\circ$ тул $x^2 + {b}x - 180 = 0$, $(x - {x})(x + {y}) = 0$. Өнцөг эерэг тул $x = {x}$. $\\angle B = {c} \\cdot {x} = {B_}$ градус, $\\angle D = 180^\\circ - {B_}^\\circ = {D_}^\\circ$.",
              f"$\\angle A + \\angle C = 180^\\circ$, so $x^2 + {b}x - 180 = 0$ and $(x - {x})(x + {y}) = 0$. The angles are positive, so $x = {x}$. $\\angle B = {c} \\cdot {x} = {B_}$ degrees and $\\angle D = 180^\\circ - {B_}^\\circ = {D_}^\\circ$."),
             ("$\\angle A$ ба $\\angle C$ эсрэг өнцгүүд. Эхлээд $x$-ийг олоорой.", "$\\angle A$ and $\\angle C$ are opposite angles. Find $x$ first."), [f"Eq({x}**2 + {b}*{x}, 180)", f"Eq({c}*{x} + {D_}, 180)"],
             fig=draw(pts, [circle("O", 4), *sides("AB", "BC", "CD", "DA"), ang("A", "D", "B", right=False), ang("B", "A", "C", right=False), ang("C", "B", "D", right=False)], show="ABCD", height=190))


@B.kind("reverse", 2, [(12, 5, 2), (1, 8, 5), (3, 10, 5)])
def _(a, b, c):
    z = lambda k: (k - 1) % 12 + 1
    pos = lambda k: (k - a) % 12
    s1 = pos(c)
    d = z(b + 6 - s1)
    q = {k: at(90 - 30 * k) for k in range(1, 13)}
    u, v = (q[b][0] - q[a][0], q[b][1] - q[a][1]), (q[d][0] - q[c][0], q[d][1] - q[c][1])
    near(u[0] * v[0] + u[1] * v[1], 0)
    assert pos(d) > pos(b)

    def bad(k):
        S = (s1 + (pos(k) - pos(b))) * 30
        assert pos(k) > pos(b) and S != 180
        return S
    e, f_, g = z(b + s1), z(c + 6), z(a + 6)
    say = lambda k: (f"Тэгвэл хоёр нумын нийлбэр ${bad(k)}^\\circ$ болж, хөвчүүд ${rat(Q(bad(k), 2))}^\\circ$ өнцгөөр огтлолцоно.", f"Then the two arcs add to ${bad(k)}^\\circ$ and the chords meet at an angle of ${rat(Q(bad(k), 2))}^\\circ$.") if pos(k) > pos(b) else ("Тэр хөвч өгөгдсөн хөвчтэй тойргийн дотор огтлолцохгүй.", "That chord does not cross the given chord inside the circle.")
    wr = [w(k, "wrong-arcs", *say(k)) for k in (e, f_, g, z(d + 1), z(d - 1)) if k != d]
    return P(f"Зурагт цагийн нүүрэн дээрх $12$ цэгийг харуулав. ${a}$ ба ${b}$ гэсэн цэгийг хөвчөөр холбожээ. ${c}$ гэсэн цэгээс энэ хөвчид перпендикуляр хөвч татав. Түүний нөгөө үзүүр аль тоон дээр байх вэ?",
             f"The figure shows the $12$ points of a clock face. The points ${a}$ and ${b}$ are joined by a chord. A chord perpendicular to it is drawn from the point ${c}$. At which number is its other end?",
             n(d), wr,
             (f"Хоёр хөвч перпендикуляр огтлолцоход эсрэг хоёр нумын нийлбэр $2 \\cdot 90^\\circ = 180^\\circ$ буюу $6$ жижиг нум байна. ${a}$-аас ${c}$ хүртэл ${s1}$ жижиг нум бий. Тэгэхээр ${b}$-аас нөгөө үзүүр хүртэл $6 - {s1} = {6-s1}$ жижиг нум байх ёстой. Энэ нь ${d}$ гэсэн цэг.".replace(f"${a}$-аас", W(a, "abl")).replace(f"${b}$-аас", W(b, "abl")),
              f"When two chords cross at a right angle, the two opposite arcs add to $2 \\cdot 90^\\circ = 180^\\circ$, which is $6$ small arcs. From ${a}$ to ${c}$ there are ${s1}$ small arcs. So from ${b}$ to the other end there must be $6 - {s1} = {6-s1}$ small arcs. That is the point ${d}$."),
             ("Дотроо огтлолцсон хоёр хөвчийн хоорондох өнцөг нь эсрэг хоёр нумын нийлбэрийн хагас.", "The angle between two chords that cross inside a circle is half the sum of the two opposite arcs."), [f"Eq(30*(({c}-{a})%12 + ({d}-{b})%12), 180)"],
             fig=draw({"O": (0, 0), **{str(k): p for k, p in q.items()}}, [circle("O", 4), seg(str(a), str(b))], show=[str(k) for k in q], height=210))


@B.kind("figure", 2, [(15, 20, 205), (10, 24, 250), (16, 30, 218)])
def _(a, b, t):
    c = int(sqrt(a * a + b * b))
    assert c * c == a * a + b * b
    B_ = 180 - 2 * degrees(asin(a / c))  # arc AB = 2 * angle ACB
    pts = {"A": at(180), "C": at(0), "B": at(B_), "D": at(t), "M": (0, 0)}
    near(dist(pts["A"], pts["B"]) / dist(pts["B"], pts["C"]), a / b)
    return P(f"Зурагт $\\angle ABC = \\angle ADC = 90^\\circ$, $AB = {a}$, $BC = {b}$. $M$ нь $AC$ хэрчмийн дундаж цэг. $MB + MD$ нийлбэрийг олоорой.",
             f"In the figure $\\angle ABC = \\angle ADC = 90^\\circ$, $AB = {a}$ and $BC = {b}$. $M$ is the midpoint of the segment $AC$. Find the sum $MB + MD$.",
             n(c), [w(Q(c, 2), "stopped-early", "Энэ нь зөвхөн нэг хэрчмийн урт.", "That is only one of the two segments."), w(a + b, "legs-added", "Энэ нь $AB$ ба $BC$ талын нийлбэр.", "That is the sum of the sides $AB$ and $BC$."),
                    w(Q(a + b, 2), "legs-added", "$MB$ нь $AB$ ба $BC$ талын дундаж биш.", "$MB$ is not the mean of the sides $AB$ and $BC$.")],
             (f"$B$ ба $D$ цэгээс $AC$ хэрчим $90^\\circ$ өнцгөөр харагдах тул хоёул $AC$ диаметртэй тойрог дээр оршино. Түүний төв нь $M$. Иймд $MB = MD = {F('AC', 2)}$, $MB + MD = AC = \\sqrt{{{a}^2 + {b}^2}} = {c}$.",
              f"From $B$ and from $D$ the segment $AC$ is seen at $90^\\circ$, so both lie on the circle with diameter $AC$. Its centre is $M$. So $MB = MD = {F('AC', 2)}$ and $MB + MD = AC = \\sqrt{{{a}^2 + {b}^2}} = {c}$."),
             ("Зурагт дутуу байгаа тойргийг олоорой. $A$, $B$, $C$, $D$ дөрвүүл түүн дээр оршино.", "Find the circle that is missing from the figure. $A$, $B$, $C$ and $D$ all lie on it."), [f"Eq(sqrt({a}**2 + {b}**2), {c})"],
             fig=draw(pts, [*sides("AB", "BC", "CD", "DA", "AC", "MB", "MD"), ang("B", "A", "C", right=True), ang("D", "A", "C", right=True)], show="ABCDM", notes=[("A", "B", 1, a), ("B", "C", 1, b)], height=190))


@B.kind("figure", 2, [(110, 135), (100, 125), (95, 140)])
def _(a, c):
    e = 360 - a - c
    fa, bc, de = 180 - a, 180 - c, 180 - e  # half of the two arcs next to A, C, E
    parts = {"FA": .8 * fa, "AB": 1.2 * fa, "BC": 1.1 * bc, "CD": .9 * bc, "DE": 1.15 * de, "EF": .85 * de}
    t, on = 150.0, {}
    for k in ("AB", "BC", "CD", "DE", "EF", "FA"):
        on[k[0]] = t
        t -= parts[k]
    near(150 - t, 360)
    pts = {"O": (0, 0), **{k: at(v) for k, v in on.items()}}
    near(angle(pts["A"], pts["F"], pts["B"]), a), near(angle(pts["E"], pts["D"], pts["F"]), e)
    return P(f"Зурагт $ABCDEF$ зургаан өнцөгт тойрогт багтсан. $\\angle A = {a}^\\circ$, $\\angle C = {c}^\\circ$ бол $\\angle E$ хэдэн градус вэ?",
             f"In the figure the hexagon $ABCDEF$ is inscribed in a circle. $\\angle A = {a}^\\circ$ and $\\angle C = {c}^\\circ$. How many degrees is $\\angle E$?",
             n(e), [w(Q(720 - a - c, 4), "all-equal", "Үлдсэн дөрвөн өнцгийг тэнцүү гэж үзжээ.", "This takes the other four angles to be equal."), w(180 - a, "quadrilateral-rule", "Эсрэг өнцгүүдийн нийлбэр $180^\\circ$ гэдэг нь зөвхөн дөрвөн өнцөгтийн чанар.", "That opposite angles add to $180^\\circ$ is a property of quadrilaterals only."),
                    w(Q(a + c, 2), "all-equal", "Энэ нь $\\angle A$ ба $\\angle C$-ийн дундаж.", "That is the mean of $\\angle A$ and $\\angle C$.")],
             (f"$\\angle A$ нь $FA$ ба $AB$-аас бусад дөрвөн нумд тулна. $\\angle C$, $\\angle E$ ч мөн адил. Гурван өнцгийн тулсан нумуудыг нэмэхэд нум бүр $2$ удаа орох тул нийлбэр нь $2 \\cdot 360^\\circ$, өнцгүүдийнх $360^\\circ$. $\\angle E = 360^\\circ - {a}^\\circ - {c}^\\circ = {e}^\\circ$.",
              f"$\\angle A$ stands on the four arcs other than $FA$ and $AB$, and $\\angle C$ and $\\angle E$ in the same way. When the arcs of the three angles are added, each arc is counted $2$ times. That is $2 \\cdot 360^\\circ$, so the angles add to $360^\\circ$. $\\angle E = 360^\\circ - {a}^\\circ - {c}^\\circ = {e}^\\circ$."),
             ("$\\angle A$, $\\angle C$, $\\angle E$ өнцгийн тулсан нумуудыг нэмэхэд нум бүр хэдэн удаа орох вэ?", "Add the arcs on which $\\angle A$, $\\angle C$ and $\\angle E$ stand. How many times is each arc counted?"), [f"Eq({a}+{c}+{e}, 360)"],
             fig=draw(pts, [circle("O", 4), *sides("AB", "BC", "CD", "DE", "EF", "FA"), ang("A", "F", "B"), ang("C", "B", "D")], show="ABCDEF", texts=[(*mix(pts["A"], (0, 0), .4), f"{a}°"), (*mix(pts["C"], (0, 0), .4), f"{c}°")], height=240))


@B.kind("figure", 3, [(40, 65, 60), (35, 50, 70), (30, 72, 66)])
def _(p, q, s):
    v = p + q
    t, on = 215.0, {}
    for k, z in zip("ABCD", (2 * p, 2 * q, s, 0)):
        on[k] = t
        t += z
    pts = {k: at(z) for k, z in on.items()}
    near(angle(pts["C"], pts["A"], pts["B"]), p), near(angle(pts["D"], pts["A"], pts["B"]), p), near(angle(pts["A"], pts["B"], pts["C"]), q), near(angle(pts["D"], pts["A"], pts["C"]), v)
    return P(f"Зурагт $\\angle ACB = \\angle ADB = {p}^\\circ$, $\\angle BAC = {q}^\\circ$. $\\angle ADC$ хэдэн градус вэ?", f"In the figure $\\angle ACB = \\angle ADB = {p}^\\circ$ and $\\angle BAC = {q}^\\circ$. How many degrees is $\\angle ADC$?",
             n(v), [w(q, "stopped-early", "Энэ нь $\\angle BDC$. $\\angle ADB$-г нэмээгүй байна.", "That is $\\angle BDC$. $\\angle ADB$ has not been added."), w(180 - v, "other-angle", "Энэ нь $ABC$ гурвалжны $\\angle ABC$. Асуусан нь $D$ оройн өнцөг.", "That is $\\angle ABC$ of triangle $ABC$. The question is about the angle at $D$."),
                    w(2 * p, "wrong-arc", "$BD$ нь $\\angle ADC$-г хагасладаг гэж үзжээ. Ийм нөхцөл өгөөгүй.", "This takes $BD$ to bisect $\\angle ADC$. That is not given.")],
             (f"$C$ ба $D$ цэгээс $AB$ хэрчим ижил ${p}^\\circ$ өнцгөөр, нэг талаас нь харагдаж байна. Иймд $A$, $B$, $C$, $D$ нэг тойрог дээр оршино. $\\angle BDC$ ба $\\angle BAC$ нэг $BC$ нумд тулах тул $\\angle BDC = {q}^\\circ$. $\\angle ADC = {p}^\\circ + {q}^\\circ = {v}^\\circ$.",
              f"From $C$ and $D$ the segment $AB$ is seen at the same angle ${p}^\\circ$, from the same side. So $A$, $B$, $C$ and $D$ lie on one circle. $\\angle BDC$ and $\\angle BAC$ stand on the same arc $BC$, so $\\angle BDC = {q}^\\circ$. $\\angle ADC = {p}^\\circ + {q}^\\circ = {v}^\\circ$."),
             ("Хоёр цэгээс нэг хэрчим ижил өнцгөөр харагдаж байвал дөрвөн цэгийн тухай юу хэлж болох вэ?", "One segment is seen from two points at the same angle. What does this say about the four points?"), [f"Eq({p}+{q}, {v})", f"Eq({v} + (180-{p}-{q}), 180)"],
             fig=draw(pts, [*sides("AB", "BC", "CD", "DA", "AC", "BD"), ang("C", "A", "B", f"{p}°"), ang("D", "A", "B", f"{p}°"), ang("A", "B", "C", f"{q}°")], show="ABCD", height=200))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хөвч ба төвөөс хөвч хүртэлх зай", "Chords and their distance from the centre"),
         ("Төвөөс хөвчид буулгасан перпендикуляр хөвчийг хагаслана. Радиус, хагас хөвч, зай гурав тэгш өнцөгт гурвалжин үүсгэнэ.", "The perpendicular from the centre halves a chord. The radius, half of the chord and the distance make a right triangle."),
         ("Хөвч, радиус, төвөөс хөвч хүртэлх зайг Пифагорын теоремоор холбож тэгшитгэл зохиох.", "Tie a chord, the radius and the distance from the centre together with an equation."),
         ("Гипотенуз нь радиус, катетууд нь хагас хөвч ба төвөөс хөвч хүртэлх зай.", "The hypotenuse is the radius. The legs are half of the chord and its distance from the centre."))


@C.kind("compare", 1, [([(6, 16), (8, 12), (5, 10 * sp.sqrt(3)), (4, 18)], 100), ([(5, 24), (9, 18), (7, 4 * sp.sqrt(30)), (12, 10)], 169), ([(6, 10), (1, 16), (4, 14), (7, 8)], 65)])
def _(T, r2):
    s = [Q(d) ** 2 + sp.expand((sp.sympify(c) / 2) ** 2) for d, c in T]
    bad = [i for i, v in enumerate(s) if v != r2]
    assert len(bad) == 1
    b = bad[0]
    t = lambda h: table(h, [(f"${i + 1}$", f"${d}$", n(c)) for i, (d, c) in enumerate(T)])
    calc = ", ".join(f"${d}^2 + {'(' + sx(sp.sympify(c)/2) + ')' if not sp.sympify(c).is_Rational else sx(sp.sympify(c)/2)}^2 = {v}$" for (d, c), v in zip(T, s))
    return P(f"Хүснэгтийн гурван мөр нэг тойргийн хөвчүүдийн тухай, нэг мөр нь өөр тойргийн хөвчийн тухай. Өөр тойргийн мөрийн дугаарыг бичээрэй.{t(('Дугаар', 'Төвөөс хөвч хүртэлх зай, см', 'Хөвчийн урт, см'))}",
             f"Three rows of the table are about chords of one circle, and one row is about a chord of a different circle. Write the number of that row.{t(('Number', 'Distance from the centre, cm', 'Length of the chord, cm'))}",
             n(b + 1), [w(i + 1, "other-row", f"Энэ мөрд радиусын квадрат ${r2}$ гарна. Өөр хоёр мөрд ч мөн адил.", f"In this row the square of the radius is ${r2}$, the same as in two other rows.") for i in range(4) if i != b],
             (f"Мөр бүрд зайн квадрат дээр хагас хөвчийн квадратыг нэмж $r^2$-ыг олно: {calc}. ${b+1}$ дугаартай мөр өөр.", f"In every row add the square of the distance and the square of half of the chord to get $r^2$: {calc}. Row ${b+1}$ is different."),
             ("Мөр бүрээс радиусын квадратыг олоорой. Хөвчийг хагаслахаа бүү мартаарай.", "Find the square of the radius from every row. Remember to halve the chord."),
             [f"Eq({d}**2 + (({sp.sstr(c)})/2)**2, {r2})" for i, (d, c) in enumerate(T) if i != b] + [f"Ne({T[b][0]}**2 + (({T[b][1]})/2)**2, {r2})"])


@C.kind("modelling", 2, [(25, [(20, 15), (24, 8), (18, 17), (22, 12)]), (30, [(26, 15), (24, 18), (21, 21), (28, 11)]), (20, [(16, 12), (19, 7), (14, 14), (18, 8)])])
def _(d, T):
    s = [a * a + b * b for a, b in T]
    good = [i + 1 for i, v in enumerate(s) if v <= d * d]
    strict = [i + 1 for i, v in enumerate(s) if v < d * d]
    bad = [i + 1 for i, v in enumerate(s) if v > d * d]
    assert strict != good
    calc = ", ".join(f"${a}^2 + {b}^2 = {v}$" for (a, b), v in zip(T, s))
    t = lambda h: table(h, [(f"${i + 1}$", f"${a} \\times {b}$") for i, (a, b) in enumerate(T)])
    return P(f"Дугуй гуалингийн хөндлөн огтлолын диаметр ${d}$ см. Үүнээс тэгш өнцөгт огтлолтой дам нуруу хөрөөдөж гаргана. Хүснэгтэд дам нурууны огтлолын хэмжээг өгөв. Гаргаж болох бүх дам нурууны дугаарыг бичээрэй.{t(('Дугаар', 'Хэмжээ, см'))}",
             f"The cross-section of a round log is a circle with diameter ${d}$ cm. A beam with a rectangular cross-section is to be sawn from it. The table gives the size of the cross-section of four beams. Write the numbers of all the beams that can be made.{t(('Number', 'Size, cm'))}",
             ls(good), [w(ls(strict), "boundary", "Огтлолын диагональ диаметртэй яг тэнцүү байхад ч болно. Дөрвөн орой нь тойрог дээр байна.", "A diagonal exactly equal to the diameter is still possible. The four corners are then on the circle."),
                        w(ls(bad), "opposite", "Тэнд огтлолын диагональ диаметрээс урт.", "The diagonal there is longer than the diameter."), w(ls([1, 2, 3, 4]), "sides-only", "Тал бүр нь диаметрээс богино байх нь хангалтгүй. Диагональ нь багтах ёстой.", "It is not enough that both sides are shorter than the diameter. The diagonal must fit.")],
             (f"Тэгш өнцөгт огтлолын диагональ нь диаметрээс урт байж болохгүй. Квадратуудыг ${d}^2 = {d*d}$ тоотой жишнэ: {calc}. Тохирох дугаарууд: {ls(good)}.", f"The diagonal of the rectangle must not be longer than the diameter. Compare the squares with ${d}^2 = {d*d}$: {calc}. The numbers that fit: {ls(good)}."),
             ("Тойрогт багтсан хамгийн том тэгш өнцөгтийн диагональ нь диаметр болно. Язгуур авалгүй квадратуудыг жишээрэй.", "In the largest rectangle that fits, a diagonal is a diameter. Compare the squares, no roots needed."),
             [f"{v} <= {d*d}" if i + 1 in good else f"{v} > {d*d}" for i, v in enumerate(s)])


@C.kind("figure", 2, [(13, 15, 24), (10, 17, 16), (25, 26, 48)])
def _(r, q, c):
    h = c // 2
    x, y = int(sqrt(r * r - h * h)), int(sqrt(q * q - h * h))
    assert x * x + h * h == r * r and y * y + h * h == q * q
    p, k = fit({"L": (-x - r, 0), "R": (y + q, 0)}, 11)
    p = {"O": (-x * k, 0), "K": (y * k, 0), "A": (0, h * k), "B": (0, -h * k)}
    return P(f"Зурагт $O$ ба $K$ төвтэй хоёр тойрог $A$, $B$ цэгт огтлолцоно. $OA = {r}$, $KA = {q}$, $AB = {c}$. Төвүүд $AB$ шулууны хоёр талд оршино. $OK$ зайг олоорой.",
             f"In the figure two circles with centres $O$ and $K$ meet at $A$ and $B$. $OA = {r}$, $KA = {q}$ and $AB = {c}$. The centres are on different sides of the line $AB$. Find the distance $OK$.",
             n(x + y), [w(r + q, "radii-added", "Энэ нь радиусуудын нийлбэр. $O$, $A$, $K$ нэг шулуун дээр оршихгүй.", "That is the sum of the radii. $O$, $A$ and $K$ are not on one line."), w(y - x if y != x else y, "wrong-side", "Төвүүд $AB$ шулууны нэг талд байсан бол ийм зай гарна.", "This would be the distance if the centres were on the same side of the line $AB$."),
                        w(y, "stopped-early", "Энэ нь $K$ төвөөс $AB$ хүртэлх зай.", "That is the distance from $K$ to $AB$.")],
             (f"$OK$ шулуун $AB$ хөвчид перпендикуляр бөгөөд түүнийг хагаслана. Хагас нь ${h}$. $O$-оос $AB$ хүртэл $\\sqrt{{{r}^2 - {h}^2}} = {x}$, $K$-аас $AB$ хүртэл $\\sqrt{{{q}^2 - {h}^2}} = {y}$. $OK = {x} + {y} = {x+y}$.",
              f"The line $OK$ is perpendicular to the chord $AB$ and halves it. The half is ${h}$. From $O$ to $AB$ it is $\\sqrt{{{r}^2 - {h}^2}} = {x}$, from $K$ to $AB$ it is $\\sqrt{{{q}^2 - {h}^2}} = {y}$. $OK = {x} + {y} = {x+y}$."),
             ("$AB$ нь хоёр тойргийн аль алиных нь хөвч. Төв бүрээс түүн хүртэлх зайг олоорой.", "$AB$ is a chord of both circles. Find its distance from each centre."), [f"Eq(sqrt({r}**2-{h}**2) + sqrt({q}**2-{h}**2), {x+y})"],
             fig=draw(p, [circle("O", r * k), circle("K", q * k), *sides("OA", "KA", "AB")], show="OKAB", height=200))


@C.kind("multi-step", 3, [(10, 10, 6), (5, 5, 3), (25, -10, 24)])
def _(r, e, d):
    L = d + e
    assert Q(L, 2) ** 2 + d * d == r * r
    p, q = Q(2 * e, 5), Q(e * e - 4 * r * r, 5)
    oth = -p - d
    assert d * d + p * d + q == 0 and oth < 0
    m, en = (f"Хөвч нь төвөөс хөвч хүртэлх зайнаас ${e}$ см урт.", f"The chord is ${e}$ cm longer than its distance from the centre.") if e > 0 else (f"Хөвч нь төвөөс хөвч хүртэлх зайнаас ${-e}$ см богино.", f"The chord is ${-e}$ cm shorter than its distance from the centre.")
    quad = f"d^2 {'+' if p > 0 else '-'} {coef(abs(p), 'd')} - {rat(-q)} = 0"
    return P(f"Тойргийн радиус ${r}$ см. {m} Хөвчийн урт хэдэн см вэ?", f"The radius of a circle is ${r}$ cm. {en} How many cm long is the chord?",
             n(L), [w(d, "stopped-early", "Энэ нь төвөөс хөвч хүртэлх зай.", "That is the distance from the centre to the chord."), w(Q(L, 2), "half-chord", "Энэ нь хөвчийн хагас.", "That is half of the chord."),
                    w(2 * r, "diameter", "Энэ нь диаметр. Диаметрийн төв хүртэлх зай тэг байна.", "That is the diameter. Its distance from the centre is zero.")],
             (f"Зайг $d$ гэвэл хөвч $d {'+' if e > 0 else '-'} {abs(e)}$. Пифагорын теоремоор $d^2 + \\left({F(f'd {chr(43) if e > 0 else chr(45)} {abs(e)}', 2)}\\right)^2 = {r*r}$. Хялбарчилбал ${quad}$, $d = {d}$ эсвэл $d = {rat(oth)}$. Зай эерэг тул $d = {d}$, хөвч ${L}$ см.",
              f"Call the distance $d$. The chord is $d {'+' if e > 0 else '-'} {abs(e)}$. By the Pythagorean theorem $d^2 + \\left({F(f'd {chr(43) if e > 0 else chr(45)} {abs(e)}', 2)}\\right)^2 = {r*r}$. This simplifies to ${quad}$, so $d = {d}$ or $d = {rat(oth)}$. A distance is positive, so $d = {d}$ and the chord is ${L}$ cm."),
             ("Зайг $d$ гэж тэмдэглээд хагас хөвчийг түүгээр илэрхийлээрэй.", "Call the distance $d$ and write half of the chord with it."), [f"Eq({d}**2 + Rational({L},2)**2, {r}**2)", f"Eq({L}-{d}, {e})"])


@C.kind("figure", 3, [(85, 9, 7), (125, 11, 10), (65, 8, 7)])
def _(r2, a, b):
    x, y = sp.sqrt(r2 - a * a), sp.sqrt(r2 - b * b)  # distances of the chords 2a (level) and 2b (upright)
    assert x.is_Integer and y.is_Integer and x * x + y * y < r2
    v = sp.sqrt(x * x + y * y)
    k = 4 / sqrt(r2)
    X, Y_ = float(y) * k, float(x) * k
    p = {"O": (0, 0), "A": (-a * k, Y_), "B": (a * k, Y_), "C": (X, b * k), "D": (X, -b * k), "P": (X, Y_)}
    near(dist(p["A"], (0, 0)), 4), near(dist(p["D"], (0, 0)), 4)
    return P(f"Зурагт $O$ төвтэй тойргийн радиус ${sx(sp.sqrt(r2))}$. $AB$ ба $CD$ хөвч $P$ цэгт перпендикуляр огтлолцоно. $AB = {2*a}$, $CD = {2*b}$. $OP$ зайг олоорой. Хариуг хялбарчилсан язгуураар бичээрэй.",
             f"In the figure the circle with centre $O$ has radius ${sx(sp.sqrt(r2))}$. The chords $AB$ and $CD$ meet at a right angle at $P$. $AB = {2*a}$ and $CD = {2*b}$. Find the distance $OP$. Write it as a simplified root.",
             n(v), [w(x + y, "legs-added", "Хоёр зайг шууд нэмжээ. $OP$ нь тэгш өнцөгтийн диагональ.", "The two distances were simply added. $OP$ is the diagonal of a rectangle."), w(y, "stopped-early", "Энэ нь $O$-оос $CD$ хөвч хүртэлх зай.", "That is the distance from $O$ to the chord $CD$."),
                    w(sp.sqrt(sp.Integer(a) ** 2 + b * b), "half-chords", "Хагас хөвчүүдийг катет гэж авчээ. Катет нь төвөөс хөвчүүд хүртэлх зай.", "Half of each chord was taken for a leg. The legs are the distances from the centre to the chords."), w(x, "stopped-early", "Энэ нь $O$-оос $AB$ хөвч хүртэлх зай.", "That is the distance from $O$ to the chord $AB$.")],
             (f"Төвөөс $AB$ хүртэлх зай $\\sqrt{{{r2} - {a}^2}} = {x}$, $CD$ хүртэлх зай $\\sqrt{{{r2} - {b}^2}} = {y}$. Эдгээр перпендикуляр ба хөвчүүд тэгш өнцөгт үүсгэх бөгөөд $OP$ нь түүний диагональ: $OP = \\sqrt{{{x}^2 + {y}^2}} = {sx(v)}$.",
              f"The distance from the centre to $AB$ is $\\sqrt{{{r2} - {a}^2}} = {x}$ and to $CD$ it is $\\sqrt{{{r2} - {b}^2}} = {y}$. These perpendiculars and the chords form a rectangle with the diagonal $OP$: $OP = \\sqrt{{{x}^2 + {y}^2}} = {sx(v)}$."),
             ("$O$-оос хоёр хөвчид перпендикуляр буулгаарай. Ямар дөрвөн өнцөгт үүсэх вэ?", "Draw the perpendiculars from $O$ to both chords. Which quadrilateral appears?"), [f"Eq(sqrt({r2}-{a}**2)**2 + sqrt({r2}-{b}**2)**2, ({sp.sstr(v)})**2)"],
             fig=draw(p, [circle("O", 4), *sides("AB", "CD"), ang("P", "B", "C", right=True)], show="OABCDP", height=200))


@C.kind("modelling", 3, [(16, 12, 6, 8), (48, 14, 7, 24), (24, 10, 5, 12)])
def _(a, b, x, y):
    H, r2 = x + y, x * x + a * a // 4
    r = int(sqrt(r2))
    assert r * r == r2 == y * y + b * b // 4
    k = 4 / r
    m = 0.1 * r
    p = {"O": (0, 0), "a": (-a / 2, -x), "b": (a / 2, -x), "c": (a / 2, m), "d": (-a / 2, m), "e": (-b / 2, m), "f": (b / 2, m), "g": (b / 2, y), "h": (-b / 2, y)}
    assert (a / 2) ** 2 + m * m < r2
    p = {i: (u * k, v * k) for i, (u, v) in p.items()}
    p |= {"u": (5.2, y * k), "v": (5.2, -x * k), "U": (p["g"][0], y * k), "V": (p["b"][0], -x * k)}
    top = (0, p["g"][1] - .45) if b * k > 1.6 else (0, p["g"][1] - .5)
    return P(f"Зурагт дугуй хоолойн хөндлөн огтлолыг харуулав. Дотор нь хоёр хайрцгийг давхарлаж тавьжээ. Доод хайрцаг ${a}$ см, дээд нь ${b}$ см өргөн, хоёулаа нийлээд ${H}$ см өндөр. Доод хайрцгийн доод хоёр булан, дээд хайрцгийн дээд хоёр булан хоолойд хүрнэ. Хоолойн дотор радиус хэдэн см вэ?",
             f"The figure shows the cross-section of a round pipe. Two boxes are stacked in it. The lower box is ${a}$ cm wide and the upper one ${b}$ cm, and together they are ${H}$ cm high. The two bottom corners of the lower box and the two top corners of the upper box touch the pipe. How many cm is the inner radius of the pipe?",
             n(r), [w(Q(H, 2), "half-height", "Төв нь өндрийн яг дунд байх албагүй, хайрцгуудын өргөн өөр.", "The centre need not be halfway up, since the widths are different."), w(x, "stopped-early", "Энэ нь төвөөс доод хайрцгийн суурь хүртэлх зай.", "That is the distance from the centre to the bottom of the lower box."),
                    w(y, "stopped-early", "Энэ нь төвөөс дээд хайрцгийн орой хүртэлх зай.", "That is the distance from the centre to the top of the upper box."), w(a // 2, "half-chord", "Энэ нь доод хайрцгийн өргөний хагас.", "That is half of the width of the lower box.")],
             (f"Төвөөс доод хайрцгийн суурь хүртэлх зайг $x$ гэе. Дээд ирмэг хүртэл ${H} - x$ болно. $r^2 = x^2 + {a//2}^2 = ({H} - x)^2 + {b//2}^2$. $x^2$ хураагдаж ${2*H}x = {H*H + b*b//4 - a*a//4}$, $x = {x}$. $r = \\sqrt{{{x}^2 + {a//2}^2}} = {r}$.",
              f"Let $x$ be the distance from the centre to the bottom of the lower box. To the top it is ${H} - x$. $r^2 = x^2 + {a//2}^2 = ({H} - x)^2 + {b//2}^2$. The terms $x^2$ cancel: ${2*H}x = {H*H + b*b//4 - a*a//4}$, $x = {x}$. $r = \\sqrt{{{x}^2 + {a//2}^2}} = {r}$."),
             ("Хоолойн төвөөс доод суурь хүртэлх зайг $x$ гээд $r^2$-ыг хоёр янзаар бичээрэй.", "Call the distance from the centre to the bottom $x$ and write $r^2$ in two ways."), [f"Eq({x}**2 + Rational({a},2)**2, {r}**2)", f"Eq(({H}-{x})**2 + Rational({b},2)**2, {r}**2)"],
             fig=draw(p, [circle("O", 4), *sides("ab", "bc", "cd", "da", "fg", "gh", "he"), seg("U", "u", dashed=True), seg("V", "v", dashed=True), seg("u", "v")],
                      texts=[(0, p["a"][1] + .45, a), (*top, b), (5.85, (y - x) * k / 2, H)], height=210))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тойргийн шүргэгч", "Tangents to a circle"),
         ("Шүргэх цэгт татсан радиус шүргэгчид перпендикуляр. Нэг цэгээс татсан хоёр шүргэгчийн хэрчим тэнцүү.", "The radius to the point of tangency is perpendicular to the tangent. The two tangent segments from one point are equal."),
         ("Шүргэгч ба радиусын тэгш өнцгөөр урт, өнцөг, радиусыг олох.", "Find lengths, angles and radii from the right angle between a tangent and a radius."),
         ("Төвийг шүргэх цэгүүдтэй холбоно. Гаднах цэгийг төвтэй холбосон хэрчим гипотенуз болно.", "Join the centre to the points of tangency. The segment from the outside point to the centre is the hypotenuse."))


@D.kind("figure", 1, [((4, 2, 3, 5, 2, 3),), ((5, 3, 2, 4, 3, 2),), ((3, 4, 2, 5, 3, 5),)])
def _(t):
    s = [t[i] + t[(i + 1) % 6] for i in range(6)]  # AB, BC, CD, DE, EF, FA
    lo, hi = .01, 50.0
    for _i in range(80):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if sum(2 * degrees(atan(z / r)) for z in t) > 360 else (lo, r)
    a, V, pts = 125.0, [], {}
    for i, c in enumerate("ABCDEF"):
        h = degrees(atan(t[i] / r))
        a -= h if i else 0
        pts[c] = at(a, hypot(r, t[i]))
        a -= h
    pts["O"] = (0, 0)
    for i in range(6):
        near(dist(pts["ABCDEF"[i]], pts["ABCDEF"[(i + 1) % 6]]), s[i])
    pts, k = fit(pts, 8.5)
    x, up, dn = s[5], s[0] + s[2] + s[4], s[1] + s[3]
    assert up == dn + x
    nm = ["AB", "BC", "CD", "DE", "EF"]
    return P("Зурагт $ABCDEF$ зургаан өнцөгтийн зургаан тал бүгд тойргийг шүргэнэ. Таван талын уртыг зурагт өгчээ. $FA$ талын уртыг олоорой.",
             "In the figure all six sides of the hexagon $ABCDEF$ are tangent to the circle. The lengths of five sides are given in the figure. Find the length of the side $FA$.",
             n(x), [w(s[2], "opposite-equal", "Эсрэг талууд тэнцүү байх албагүй.", "Opposite sides need not be equal."), w(up, "stopped-early", "Энэ нь $AB + CD + EF$ нийлбэр.", "That is the sum $AB + CD + EF$."), w(dn, "stopped-early", "Энэ нь $BC + DE$ нийлбэр.", "That is the sum $BC + DE$.")],
             (f"Орой бүрээс татсан хоёр шүргэгчийн хэрчим тэнцүү. Ийм тэнцүү хоёр хэрчмийн нэг нь $AB$, $CD$, $EF$ талд, нөгөө нь $BC$, $DE$, $FA$ талд орно. Иймд $AB + CD + EF = BC + DE + FA$. ${s[0]} + {s[2]} + {s[4]} = {s[1]} + {s[3]} + FA$, $FA = {x}$.",
              f"The two tangent segments from each vertex are equal. One of the two equal pieces is part of $AB$, $CD$ or $EF$, the other of $BC$, $DE$ or $FA$. So $AB + CD + EF = BC + DE + FA$. ${s[0]} + {s[2]} + {s[4]} = {s[1]} + {s[3]} + FA$ and $FA = {x}$."),
             ("Орой бүрээс шүргэх цэг хүртэлх тэнцүү хоёр хэрчмийг тэмдэглээд талуудыг нэг алгасаж нэмээрэй.", "Mark the two equal pieces at every vertex, then add every second side."), [f"Eq({s[0]}+{s[2]}+{s[4]}, {s[1]}+{s[3]}+{x})"],
             fig=draw(pts, [circle("O", r * k), *sides("AB", "BC", "CD", "DE", "EF", "FA")], show="ABCDEF", notes=[(q[0], q[1], 1, v) for q, v in zip(nm, s)], height=220))


@D.kind("figure", 2, [(6, 12, 30), (5, 5 * sp.sqrt(2), 45), (3, 2 * sp.sqrt(3), 60)])
def _(r, op, h):
    v = 2 * h
    assert sp.simplify(sp.sin(sp.pi * h / 180) * op - r) == 0
    k = 3 / r
    p = {"O": (0, 0), "P": (float(op) * k, 0)}
    p["A"], p["B"] = touch(p["P"], (0, 0), 3)
    near(angle(p["P"], p["A"], p["B"]), v)
    pa = sp.sqrt(op ** 2 - r * r)
    ym, ye = {30: (f"Гипотенуз $OP$ нь $OA$ катетаас $2$ дахин урт тул $\\angle APO = 30^\\circ$.", "The hypotenuse $OP$ is $2$ times the leg $OA$, so $\\angle APO = 30^\\circ$."),
              45: (f"$PA = \\sqrt{{OP^2 - OA^2}} = {sx(pa)}$ тул $PA = OA$, $\\angle APO = 45^\\circ$.", f"$PA = \\sqrt{{OP^2 - OA^2}} = {sx(pa)}$, so $PA = OA$ and $\\angle APO = 45^\\circ$."),
              60: (f"$PA = \\sqrt{{OP^2 - OA^2}} = {sx(pa)}$. Гипотенуз $OP$ нь $PA$ катетаас $2$ дахин урт тул $\\angle AOP = 30^\\circ$, $\\angle APO = 60^\\circ$.", f"$PA = \\sqrt{{OP^2 - OA^2}} = {sx(pa)}$. The hypotenuse $OP$ is $2$ times the leg $PA$, so $\\angle AOP = 30^\\circ$ and $\\angle APO = 60^\\circ$.")}[h]
    return P(f"Зурагт $PA$ ба $PB$ шулуун $O$ төвтэй тойргийг $A$, $B$ цэгт шүргэнэ. Радиус ${r}$, $OP = {sx(op)}$. $\\angle APB$ хэдэн градус вэ?",
             f"In the figure the lines $PA$ and $PB$ touch the circle with centre $O$ at $A$ and $B$. The radius is ${r}$ and $OP = {sx(op)}$. How many degrees is $\\angle APB$?",
             n(v), [w(h, "stopped-early", "Энэ нь $\\angle APO$, асуусан өнцгийн хагас.", "That is $\\angle APO$, half of the angle asked for."), w(180 + v, "wrong-arc", "Энэ нь $AB$ их нумын хэмжээ.", "That is the size of the larger arc $AB$."),
                    w(180 - v, "central-angle", "Энэ нь төв өнцөг $\\angle AOB$.", "That is the central angle $\\angle AOB$."), w(180 - h, "one-tangent", "Энэ нь $\\angle APO$-г $180^\\circ$ хүртэл гүйцээсэн өнцөг. $\\angle APB$ нь $\\angle APO$-оос $2$ дахин их.", "That completes $\\angle APO$ to $180^\\circ$. $\\angle APB$ is $2$ times $\\angle APO$."), w(90 - h, "wrong-angle", "Энэ нь $\\angle AOP$.", "That is $\\angle AOP$.")],
             (f"Радиус шүргэгчид перпендикуляр тул $\\angle OAP = 90^\\circ$. {ym} $PO$ нь $\\angle APB$-г хагаслах тул $\\angle APB = {v}^\\circ$.", f"A radius is perpendicular to the tangent, so $\\angle OAP = 90^\\circ$. {ye} $PO$ bisects $\\angle APB$, so $\\angle APB = {v}^\\circ$."),
             ("$OAP$ нь тэгш өнцөгт гурвалжин. Талуудын харьцаанаас өнцгийг нь таньж болно.", "$OAP$ is a right triangle. Its angles can be recognised from the ratio of its sides."), [f"Eq(2*asin({r}/({sp.sstr(op)}))*180/pi, {v})"],
             fig=draw(p, [circle("O", 3), *sides("PA", "PB", "OA", "OP")], show="OPAB", height=180))


@D.kind("figure", 3, [(3, 10, 2), (5, 12, 3), (6, 20, 4)])
def _(m, q, r):
    a, b, c = m + r, q + r, m + q
    assert a * a + b * b == c * c
    p, k = fit({"C": (0, 0), "A": (0, a), "B": (b, 0)}, 8.5)
    p["I"] = (r * k, r * k)
    p["K"] = mix(p["A"], p["B"], m / c)
    near(dist(p["I"], p["K"]), r * k)
    oth = m + q + r
    return P(f"Зурагт $C$ өнцөг нь тэгш $ABC$ гурвалжинд тойрог багтжээ. Тойрог $AB$ гипотенузыг $K$ цэгт шүргэнэ. $AK = {m}$, $KB = {q}$. Тойргийн радиусыг олоорой.",
             f"In the figure a circle is inscribed in triangle $ABC$ with the right angle at $C$. It touches the hypotenuse $AB$ at $K$. $AK = {m}$ and $KB = {q}$. Find the radius of the circle.",
             n(r), [w(oth, "other-root", "Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "The minus sign of the negative root was dropped."), w(Q(c, 2), "circumscribed", "Энэ нь гурвалжныг багтаасан тойргийн радиус.", "That is the radius of the circle around the triangle."), w(m * q, "area", "Энэ нь гурвалжны талбайтай тэнцүү тоо, радиус биш.", "This number equals the area of the triangle, not the radius.")],
             (f"Радиусыг $r$ гэе. Нэг оройгоос татсан шүргэгчийн хэрчмүүд тэнцүү тул $AC = r + {m}$, $BC = r + {q}$. $(r + {m})^2 + (r + {q})^2 = {c}^2$. Эндээс $r^2 + {c}r - {m*q} = 0$, $(r - {r})(r + {oth}) = 0$. $r > 0$ тул $r = {r}$.",
              f"Let the radius be $r$. The tangent segments from one vertex are equal, so $AC = r + {m}$ and $BC = r + {q}$. $(r + {m})^2 + (r + {q})^2 = {c}^2$. This gives $r^2 + {c}r - {m*q} = 0$, $(r - {r})(r + {oth}) = 0$. As $r > 0$, $r = {r}$."),
             ("$C$ оройгоос шүргэх цэг хүртэлх хэрчим радиустай тэнцүү. Катетуудыг $r$-ээр илэрхийлээрэй.", "The segment from $C$ to a point of tangency equals the radius. Write the legs with $r$."), [f"Eq(({r}+{m})**2 + ({r}+{q})**2, {c}**2)", f"Eq({r}**2 + {c}*{r}, {m*q})"],
             fig=draw(p, [circle("I", r * k), *sides("AB", "BC", "CA"), ang("C", "A", "B", right=True)], show="ABCK", notes=[("A", "K", 1, m), ("K", "B", 1, q)], height=190))


@D.kind("figure", 3, [(6,), (2 * sp.sqrt(2),), (sp.sqrt(2),)])
def _(g):
    r = sp.expand(g * (sp.sqrt(2) + 1))
    assert sp.simplify(r * sp.sqrt(2) - r - g) == 0
    R_ = 2.6
    p = {"V": (0, 0), "a": (7, 0), "b": (0, 6.4), "O": (R_, R_)}
    p["K"] = mix(p["O"], p["V"], 1 / sqrt(2))
    near(dist(p["K"], p["O"]), R_)
    G, Rr = sx(g), sx(r)
    return P(f"Зурагт $O$ төвтэй тойрог тэгш өнцгийн хоёр талыг шүргэнэ. $K$ нь өнцгийн $V$ оройд хамгийн ойр байгаа тойргийн цэг бөгөөд $VK = {G}$. Тойргийн радиусыг олоорой. Хуваарьт язгуур үлдээхгүй.",
             f"In the figure the circle with centre $O$ touches both sides of a right angle. $K$ is the point of the circle nearest to the vertex $V$ of the angle, and $VK = {G}$. Find the radius of the circle. Leave no root in the denominator.",
             n(r), [w(g * (sp.sqrt(2) - 1), "conjugate", "Хуваарийг язгуураас чөлөөлөхдөө $\\sqrt{2} - 1$ илэрхийллээр үржүүлжээ. Хосмог нь $\\sqrt{2} + 1$.", "The denominator was cleared with $\\sqrt{2} - 1$. The conjugate is $\\sqrt{2} + 1$."),
                    w(g * sp.sqrt(2), "one-missing", "Энд $VK$ хэрчмийг радиус гэж авч, төв хүртэлх зайг олжээ.", "Here $VK$ was taken for the radius and the distance to the centre was found."), w(g, "gap-as-radius", "Энэ нь $VK$. Радиус түүнээс урт.", "That is $VK$. The radius is longer.")],
             (f"Радиусыг $r$ гэе. Төвөөс өнцгийн хоёр талд татсан радиусууд $r$ талтай квадрат үүсгэх тул $VO = r\\sqrt{{2}}$. $VK = r\\sqrt{{2}} - r = {G}$. Эндээс $r = {F(G, chr(92) + 'sqrt{2} - 1')} = {G if g == 6 else G + ' ' + chr(92) + 'cdot '}(\\sqrt{{2}} + 1) = {Rr}$.",
              f"Let the radius be $r$. The radii to the two sides form a square with side $r$, so $VO = r\\sqrt{{2}}$. $VK = r\\sqrt{{2}} - r = {G}$. So $r = {F(G, chr(92) + 'sqrt{2} - 1')} = {G if g == 6 else G + ' ' + chr(92) + 'cdot '}(\\sqrt{{2}} + 1) = {Rr}$."),
             ("Төвөөс өнцгийн хоёр талд радиус татаарай. Ямар дүрс үүсэх вэ?", "Draw the radii to the two sides of the angle. Which figure appears?"), [f"Eq(({sp.sstr(r)})*sqrt(2) - ({sp.sstr(r)}) - ({sp.sstr(g)}), 0)" if g == 6 else f"Eq(expand(({sp.sstr(r)})*(sqrt(2)-1)), {sp.sstr(g)})"],
             fig=draw(p, [circle("O", R_), seg("V", "a"), seg("V", "b"), seg("V", "K")], show="OVK", height=190))


@D.kind("figure", 3, [(4, 5, 6), (8, 10, 12), (9, 16, 15)])
def _(a, b, r):
    assert r * r == a * (a + b)
    k = 3 / r
    p = {"O": (0, 0), "P": ((a + b) * k, 0), "M": (a * k, 0)}
    p["A"], p["B"] = touch(p["P"], (0, 0), 3)
    near(p["A"][0], a * k)
    am, pa = sp.sqrt(a * b), sp.sqrt(b * (a + b))
    return P(f"Зурагт $PA$ ба $PB$ нь $O$ төвтэй тойргийн шүргэгчид. $AB$ хөвч $OP$ хэрчмийг $M$ цэгт огтолно. $OM = {a}$, $MP = {b}$. Тойргийн радиусыг олоорой.",
             f"In the figure $PA$ and $PB$ are tangents of the circle with centre $O$. The chord $AB$ meets the segment $OP$ at $M$. $OM = {a}$ and $MP = {b}$. Find the radius of the circle.",
             n(r), [w(am, "wrong-pair", "Энэ нь $OAP$ гурвалжны $AM$ өндөр.", "That is the altitude $AM$ of triangle $OAP$."), w(pa, "wrong-pair", "Энэ нь $PA$ шүргэгчийн урт.", "That is the length of the tangent $PA$."), w(a + b, "hypotenuse", "Энэ нь $OP$ гипотенуз.", "That is the hypotenuse $OP$.")],
             (f"$\\angle OAP = 90^\\circ$, $AM \\perp OP$. $OAM$ ба $OPA$ гурвалжин төстэй тул ${F('OA', 'OP')} = {F('OM', 'OA')}$. $OA^2 = OM \\cdot OP = {a} \\cdot {a+b} = {r*r}$, $OA = {r}$.",
              f"$\\angle OAP = 90^\\circ$ and $AM \\perp OP$. Triangles $OAM$ and $OPA$ are similar, so ${F('OA', 'OP')} = {F('OM', 'OA')}$. $OA^2 = OM \\cdot OP = {a} \\cdot {a+b} = {r*r}$ and $OA = {r}$."),
             ("$OAP$ гурвалжны тэгш өнцгөөс гипотенузад буусан өндрийг олж хараарай.", "Find the altitude to the hypotenuse in the right triangle $OAP$."), [f"Eq(sqrt({a}*({a}+{b})), {r})"],
             fig=draw(p, [circle("O", 3), *sides("PA", "PB", "AB", "OP", "OA")], show="OPABM", height=180))


@D.kind("compare", 2, [([(5, 12, 8), (8, 15, 9), (7, 24, 17), (6, 9, 5)],), ([(3, 4, 2), (6, 8, 5), (9, 12, 6), (10, 24, 16)],), ([(4, 6, 4), (20, 21, 9), (5, 10, 6), (12, 16, 8)],)])
def _(T):
    f = lambda t: t[0] ** 2 + t[1] ** 2 == (t[0] + t[2]) ** 2
    good, bad = [i + 1 for i, t in enumerate(T) if f(t)], [i + 1 for i, t in enumerate(T) if not f(t)]
    k = .62
    p = {"O": (0, 0), "P": (5.6, 0)}
    p["T"] = touch(p["P"], (0, 0), 3)[0]
    p["B"] = (3, 0)
    t = lambda h: table(h, [(f"${i + 1}$", *[f"${v}$" for v in r]) for i, r in enumerate(T)])
    calc = ", ".join(f"${r}^2 + {q}^2 = {r*r+q*q}$ ба ${r+b}^2 = {(r+b)**2}$" for r, q, b in T)
    one = bad[0]
    return P(f"Зурагт $T$ цэг $O$ төвтэй тойрог дээр оршино. $PO$ хэрчим тойргийг $B$ цэгт огтолно. Мөр бүр нэг тохиолдлын уртуудыг өгнө. $PT$ шулуун үнэхээр шүргэгч болох бүх мөрийн дугаарыг бичээрэй. Зураг масштабгүй.{t(('Дугаар', '$OT$', '$PT$', '$PB$'))}",
             f"In the figure $T$ lies on the circle with centre $O$. The segment $PO$ meets the circle at $B$. Each row gives the lengths in one case. Write the numbers of all rows in which the line $PT$ really is a tangent. Not to scale.{t(('Number', '$OT$', '$PT$', '$PB$'))}",
             ls(good), [w(ls(bad), "opposite", "Тэнд $OTP$ гурвалжин тэгш өнцөгт биш.", "Triangle $OTP$ is not a right triangle there."), w(ls(sorted(good + [one])), "one-too-many", f"${one}$ дугаартай мөрд $OP$ хэд болохыг дахин бодоорой.", f"Work out $OP$ in row ${one}$ again."),
                        w(ls(good[:1]), "one-missing", "Өөр мөрд ч бас тэгш өнцөгт гурвалжин гарна.", "There is a right triangle in another row too."), w(ls([1, 2, 3, 4]), "all-rows", "Зурагт шүргэгч мэт харагдах нь баталгаа биш. Уртуудыг шалгаарай.", "Looking like a tangent in the figure is no proof. Check the lengths.")],
             (f"$PT$ шүргэгч байхын тулд $\\angle OTP = 90^\\circ$ буюу $OT^2 + PT^2 = OP^2$ байх ёстой. Энд $OP = OT + PB$. {calc}. Тэнцүү гарсан мөрүүд: {ls(good)}.", f"$PT$ is a tangent when $\\angle OTP = 90^\\circ$, that is when $OT^2 + PT^2 = OP^2$. Here $OP = OT + PB$. {calc.replace('ба', 'and')}. The two agree in these rows: {ls(good)}."),
             ("$OP$-ийн уртыг олоод Пифагорын теоремын урвууг хэрэглээрэй.", "Find $OP$ and use the converse of the Pythagorean theorem."), [f"{'Eq' if f(r) else 'Ne'}({r[0]}**2 + {r[1]}**2, ({r[0]}+{r[2]})**2)" for r in T],
             fig=draw(p, [circle("O", 3), *sides("OT", "PT", "OP")], show="OPTB", height=170))


# ---------------------------------------------------------------- E
E = Part("E", 3, ("Огтлогч, хөвч ба үржвэрийн хамаарал", "Secants, chords and products"),
         ("Огтлолцсон хөвчүүдийн хэсгүүдийн үржвэр тэнцүү. Гаднах цэгээс $PT^2 = PA \\cdot PB$ бөгөөд $PB$ нь бүтэн огтлогч.", "The products of the pieces of two crossing chords are equal. From an outside point $PT^2 = PA \\cdot PB$, where $PB$ is the whole secant."),
         ("Үржвэрийн хамаарлаас тэгшитгэл зохиож, хэрчим ба талбайг олох.", "Write an equation from the product rules and find segments and areas."),
         ("Энд $PT$ нь шүргэгч, $PA$ нь огтлогчийн гадна хэсэг, $PB$ нь бүтэн огтлогч. Үл мэдэгдэх хэрчмийг үсгээр тэмдэглэнэ.", "Here $PT$ is the tangent, $PA$ the outer part of the secant and $PB$ the whole secant. Call the unknown segment by a letter."))


@E.kind("figure", 2, [(4, 9), (2, 8), (3, 6)])
def _(a, b):
    h = sp.sqrt(a * b)
    v = 2 * h
    r = (a + b) * .62
    o = sqrt(r * r - ((a + b) / 2) ** 2)
    k = 4 / r
    p = {"O": (0, 0), "C": (-(a + b) / 2 * k, -o * k), "D": ((a + b) / 2 * k, -o * k), "E": ((a - b) / 2 * k, -o * k)}
    near(dist(p["C"], (0, 0)), 4), near(r * r - (dist(p["E"], (0, 0)) / k) ** 2, a * b)
    return P(f"Зурагт $CD$ хөвч дээр $E$ цэгийг авчээ. $CE = {a}$, $ED = {b}$. $E$ цэгээр тойргийн олон хөвч татаж болно. Тэдгээрийн хамгийн богинын уртыг олоорой. Язгуур гарвал хялбарчлаарай.",
             f"In the figure $E$ is a point of the chord $CD$. $CE = {a}$ and $ED = {b}$. Many chords of the circle can be drawn through $E$. Find the length of the shortest of them. Simplify a root if there is one.",
             n(v), [w(h, "half-chord", "Энэ нь хамгийн богино хөвчийн хагас.", "That is half of the shortest chord."), w(a + b, "given-chord", "Энэ нь $CD$. $E$ нь түүний дундаж цэг биш тул илүү богино хөвч бий.", "That is $CD$. $E$ is not its midpoint, so there is a shorter chord."),
                    w(a * b, "product", "Энэ нь хэсгүүдийн үржвэр, урт биш.", "That is the product of the pieces, not a length.")],
             (f"$E$-ээр дайрсан хөвч бүрийн хоёр хэсэг $x$, $y$-ийн үржвэр ${a} \\cdot {b} = {a*b}$. $(x + y)^2 = (x - y)^2 + 4xy$ тул $(x + y)^2 \\ge {4*a*b}$. Хөвч $x = y$ үед, өөрөөр хэлбэл $E$-ээр хагаслагдах үед хамгийн богино. $x^2 = {a*b}$, урт нь $2x = {sx(v)}$.",
              f"For every chord through $E$ the two pieces $x$ and $y$ have the product ${a} \\cdot {b} = {a*b}$. As $(x + y)^2 = (x - y)^2 + 4xy$, we have $(x + y)^2 \\ge {4*a*b}$. The chord is shortest when $x = y$, that is when $E$ halves it. $x^2 = {a*b}$ and the length is $2x = {sx(v)}$."),
             ("Хөвч бүрийн хоёр хэсгийн үржвэр ижил. Нийлбэр нь хэзээ хамгийн бага болох вэ?", "The two pieces of every chord have the same product. When is their sum the least?"), [f"Eq(({sp.sstr(h)})**2, {a*b})", f"{sp.sstr(v)} < {a+b}", *[f"{t} + Rational({a*b},{t}) >= {sp.sstr(v)}" for t in (1, 2, 3, 5, 7)]],
             fig=draw(p, [circle("O", 4), seg("C", "D")], show="CDE", height=180))


def secant_fig(p_a, a_b, r, h=3.0):
    """P on the right, a secant through A (near) and B, a tangent PT; the circle has radius r, everything in the units of the data."""
    m = p_a + a_b / 2
    o = sqrt(r * r - a_b * a_b / 4)
    pts = {"P": (0, 0), "A": (-p_a, 0), "B": (-p_a - a_b, 0), "O": (-m, o)}
    T = max(touch((0, 0), pts["O"], r), key=lambda q: q[1])
    near(dist(T, (0, 0)) ** 2, p_a * (p_a + a_b))
    pts["T"] = T
    q, k = fit({**pts, "l": (-m - r, 0)}, 9)
    q.pop("l")
    return q, r * k


@E.kind("figure", 2, [(6, 5, 4), (12, 10, 8), (8, 12, 4)])
def _(t, c, x):
    assert x * (x + c) == t * t
    y = x + c
    p, R_ = secant_fig(x, c, c * .62)
    return P(f"Зурагт $PT$ нь тойргийн шүргэгч, $P$-ээс татсан огтлогч тойргийг $A$, $B$ цэгт огтолно. $PT = {t}$, $AB = {c}$. $PA$ хэрчмийн уртыг олоорой.",
             f"In the figure $PT$ is a tangent of the circle, and a secant from $P$ meets the circle at $A$ and $B$. $PT = {t}$ and $AB = {c}$. Find the length of $PA$.",
             n(x), [w(Q(t * t, c), "chord-for-secant", "$PT^2 = PA \\cdot AB$ гэж бичжээ. $AB$-ийн оронд бүтэн огтлогч $PB$ байх ёстой.", "This uses $PT^2 = PA \\cdot AB$. Instead of $AB$ it must be the whole secant $PB$."), w(y, "other-segment", "Энэ нь бүтэн огтлогч $PB$.", "That is the whole secant $PB$."),
                    w(Q(t * t, c + 1), "unlike-terms", f"$x^2 + {c}x$-ийг ${c+1}x$ гэж нэгтгэжээ. Эдгээр төсөөтэй гишүүд биш.", f"$x^2 + {c}x$ was joined to ${c+1}x$. These are not like terms.")],
             (f"$PA = x$ гэвэл $PB = x + {c}$. $PT^2 = PA \\cdot PB$ тул $x(x + {c}) = {t*t}$, $x^2 + {c}x - {t*t} = 0$, $(x - {x})(x + {y}) = 0$. Урт эерэг тул $x = {x}$.", f"Let $PA = x$. Then $PB = x + {c}$. From $PT^2 = PA \\cdot PB$ we get $x(x + {c}) = {t*t}$, $x^2 + {c}x - {t*t} = 0$, $(x - {x})(x + {y}) = 0$. A length is positive, so $x = {x}$."),
             ("$PA = x$ гээд $PB$-г $x$-ээр илэрхийлээрэй.", "Let $PA = x$ and write $PB$ with $x$."), [f"Eq({x}*({x}+{c}), {t}**2)"],
             fig=draw(p, [circle("O", R_), seg("P", "T"), seg("P", "B")], show="PTAB", height=180))


@E.kind("multi-step", 2, [(10, 1), (9, 2), (10, 4)])
def _(t, m):
    v = sp.Integer(t) / sp.sqrt(1 + m)
    p, R_ = secant_fig(1, m, max(.62 * m, .9))
    rel = "$AB = PA$" if m == 1 else f"$AB = {m} \\cdot PA$"
    return P(f"Зурагт $PT$ нь тойргийн шүргэгч, $P$-ээс татсан огтлогч тойргийг $A$, $B$ цэгт огтолно. $PT = {t}$, {rel}. $PA$ хэрчмийн уртыг олоорой. Хуваарьт язгуур үлдээхгүй.",
             f"In the figure $PT$ is a tangent of the circle, and a secant from $P$ meets the circle at $A$ and $B$. $PT = {t}$ and {rel}. Find the length of $PA$. Leave no root in the denominator.",
             n(v), [w(sp.Integer(t) / sp.sqrt(m), "chord-for-secant", "$PT^2 = PA \\cdot AB$ гэж бичжээ. $AB$-ийн оронд бүтэн огтлогч $PB$ байх ёстой.", "This uses $PT^2 = PA \\cdot AB$. Instead of $AB$ it must be the whole secant $PB$."), w(v * (1 + m), "other-segment", "Энэ нь бүтэн огтлогч $PB$.", "That is the whole secant $PB$."),
                    w(Q(t, 1 + m), "root-forgotten", f"$PT = {1+m} \\cdot PA$ гэж бичжээ. Квадратууд нь ийм харьцаатай.", f"This uses $PT = {1+m} \\cdot PA$. It is the squares that are in this ratio.")],
             (f"$PA = x$ гэвэл $PB = x + {coef(m)} = {m+1}x$. $PT^2 = PA \\cdot PB = {m+1}x^2$, $x^2 = {F(t*t, m+1)}$, $x = {F(t, chr(92) + 'sqrt{' + str(m+1) + '}')} = {sx(v)}$.", f"Let $PA = x$. Then $PB = x + {coef(m)} = {m+1}x$. $PT^2 = PA \\cdot PB = {m+1}x^2$, $x^2 = {F(t*t, m+1)}$ and $x = {F(t, chr(92) + 'sqrt{' + str(m+1) + '}')} = {sx(v)}$."),
             ("$PB$ нь $PA$-аас хэд дахин урт вэ?", "How many times $PA$ is $PB$?"), [f"Eq(expand(({sp.sstr(v)})**2 * {m+1}), {t*t})"],
             fig=draw(p, [circle("O", R_), seg("P", "T"), seg("P", "B")], show="PTAB", height=190))


@E.kind("figure", 3, [(6, 18, 5, 15, 10), (4, 8, 3, 6, 4), (6, 15, 4, 10, 8)])
def _(pa, pd, pc, pb, S_):
    assert pa * pb == pc * pd
    s = 2 * S_ / (pa * pc)
    assert 0 < s < 1
    th = asin(s)
    k2 = Q(pd, pa) ** 2
    v = S_ * k2 - S_
    p = {"P": (0, 0), "A": (pa, 0), "B": (pb, 0), "C": (pc * cos(th), pc * sin(th)), "D": (pd * cos(th), pd * sin(th))}
    ax, bx, (cx, cy) = pa, pb, p["C"]
    ox = (ax + bx) / 2
    oy = ((cx - ox) ** 2 + cy ** 2 - (ax - ox) ** 2) / (2 * cy)
    p["O"] = (ox, oy)
    R_ = dist(p["O"], p["A"])
    near(dist(p["O"], p["D"]), R_)
    q, k = fit({**p, "l": (ox + R_, oy), "m": (ox, oy + R_), "n": (ox, oy - R_)}, 9)
    q = {i: q[i] for i in "PABCDO"}
    kk = Q(pd, pa)
    return P(f"Зурагт $P$-ээс татсан хоёр огтлогч тойргийг $A$, $B$ ба $C$, $D$ цэгт огтолно. $PA = {pa}$, $PD = {pd}$. $PAC$ гурвалжны талбай ${S_}$ бол $ABDC$ дөрвөн өнцөгтийн талбайг олоорой.",
             f"In the figure two secants from $P$ meet the circle at $A$, $B$ and at $C$, $D$. $PA = {pa}$ and $PD = {pd}$. The area of triangle $PAC$ is ${S_}$. Find the area of quadrilateral $ABDC$.",
             n(v), [w(S_ * k2, "stopped-early", "Энэ нь $PDB$ гурвалжны бүтэн талбай. $PAC$-г хасаагүй байна.", "That is the whole area of triangle $PDB$. $PAC$ has not been taken away."), w(S_ * kk - S_, "linear-scale", "Талбайг талуудын харьцаагаар ихэсгэжээ. Талбай харьцааны квадратаар өөрчлөгдөнө.", "The area was scaled by the ratio of the sides. Areas change with its square."),
                    w(S_ * kk, "linear-scale", "Талбайг талуудын харьцаагаар ихэсгээд, $PAC$-г хасахаа ч мартжээ.", "The area was scaled by the ratio of the sides, and $PAC$ was not taken away.")],
             (f"$ABDC$ тойрогт багтсан тул $\\angle PAC = 180^\\circ - \\angle BAC = \\angle PDB$. $P$ өнцөг ерөнхий учир $PAC$ ба $PDB$ гурвалжин төстэй, коэффициент нь ${F('PD', 'PA')} = {rat(kk)}$. $PDB$-ийн талбай ${S_} \\cdot {'(' + rat(kk) + ')' if kk.q > 1 else rat(kk)}^2 = {rat(S_*k2)}$. $ABDC$-ийн талбай ${rat(S_*k2)} - {S_} = {rat(v)}$.",
              f"$ABDC$ is inscribed in the circle, so $\\angle PAC = 180^\\circ - \\angle BAC = \\angle PDB$. The angle at $P$ is shared, so triangles $PAC$ and $PDB$ are similar with the scale factor ${F('PD', 'PA')} = {rat(kk)}$. The area of $PDB$ is ${S_} \\cdot {'(' + rat(kk) + ')' if kk.q > 1 else rat(kk)}^2 = {rat(S_*k2)}$. The area of $ABDC$ is ${rat(S_*k2)} - {S_} = {rat(v)}$."),
             ("$PAC$ гурвалжин $PDB$ гурвалжинтай төстэй. $PA$ талд $PD$ тал харгалзана.", "Triangle $PAC$ is similar to triangle $PDB$. The side $PA$ corresponds to $PD$."), [f"Eq({S_}*(Rational({pd},{pa})**2 - 1), {v})", f"Eq({pa}*{pb}, {pc}*{pd})"],
             fig=draw(q, [circle("O", R_ * k), *sides("PB", "PD"), *sides("AC", "BD")], show="PABCD", height=190))


@E.kind("figure", 3, [(4, 3, 4), (10, 3, 5), (8, 2, 4)])
def _(c, b, x):
    t = x * x - c
    assert t == b * x and t > 0
    y = b - x
    assert y * y - b * y - c == 0 and y < 0
    p = {"O": (-2.1, 0), "K": (1.5, 0)}
    r1 = 3.0
    h = sqrt(r1 * r1 - 2.1 ** 2)
    r2 = hypot(1.5, h)
    p |= {"A": (0, h), "B": (0, -h), "P": (0, 5.0)}
    p["T"] = min(touch(p["P"], p["O"], r1), key=lambda q: q[0])
    p["N"] = max(touch(p["P"], p["K"], r2), key=lambda q: q[0])
    near(dist(p["P"], p["T"]), dist(p["P"], p["N"]))
    return P(f"Зурагт хоёр тойрог $A$, $B$ цэгт огтлолцоно. $P$ цэг $AB$ шулуун дээр, хоёр тойргийн гадна оршино. $PT$ ба $PN$ шүргэгчийн урт $PT = x^2 - {c}$, $PN = {b}x$. $PT$-ийн уртыг олоорой.",
             f"In the figure two circles meet at $A$ and $B$. The point $P$ is on the line $AB$, outside both circles. The tangents $PT$ and $PN$ have the lengths $PT = x^2 - {c}$ and $PN = {b}x$. Find the length of $PT$.",
             n(t), [w(x, "stopped-early", "Энэ нь $x$. $PT$-г бодоогүй байна.", "That is $x$. $PT$ has not been worked out."), w(b * y, "negative-length", f"$x = {y}$ гэж авчээ. Урт сөрөг байж болохгүй.", f"This takes $x = {y}$. A length cannot be negative."), w(x * x, "stopped-early", f"Энэ нь $x^2$. ${c}$-ийг хасаагүй байна.".replace(f"${c}$-ийг", W(c, "acc")), f"That is $x^2$. ${c}$ has not been subtracted.")],
             (f"Нэг тойрогт $PT^2 = PA \\cdot PB$, нөгөөд нь $PN^2 = PA \\cdot PB$ тул $PT = PN$. $x^2 - {c} = {b}x$, $(x - {x})(x {'+' if y < 0 else '-'} {abs(y)}) = 0$. ${b}x > 0$ тул $x = {x}$, $PT = {b} \\cdot {x} = {t}$.",
              f"For one circle $PT^2 = PA \\cdot PB$, for the other $PN^2 = PA \\cdot PB$, so $PT = PN$. $x^2 - {c} = {b}x$, $(x - {x})(x + {abs(y)}) = 0$. As ${b}x > 0$, $x = {x}$ and $PT = {b} \\cdot {x} = {t}$."),
             ("$PT^2$ ба $PN^2$ хоёрыг хоёуланг нь $PA$, $PB$-ээр илэрхийлээрэй.", "Write both $PT^2$ and $PN^2$ with $PA$ and $PB$."), [f"Eq({x}**2 - {c}, {b}*{x})"],
             fig=draw(p, [circle("O", r1), circle("K", r2), *sides("PB", "PT", "PN")], show="ABPTN", height=220))


@E.kind("multi-step", 2, [(33, 65, 56), (55, 73, 48), (65, 97, 72)])
def _(r, d, t):
    assert r * r + t * t == d * d
    a, b = d - r, d + r
    k = 3 / r
    p = {"O": (0, 0), "P": (d * k, 0), "A": (3, 0), "B": (-3, 0)}
    p["T"] = touch(p["P"], (0, 0), 3)[0]
    how = f"{a} \\cdot {b} = {a*b} = {t}^2"
    return P(f"Зурагт $PT$ нь $O$ төвтэй тойргийн шүргэгч, $PO$ шулуун тойргийг $A$, $B$ цэгт огтолно. Радиус ${r}$, $OP = {d}$. $PA \\cdot PB$ үржвэрийг ашиглан $PT$-ийн уртыг олоорой.",
             f"In the figure $PT$ is a tangent of the circle with centre $O$, and the line $PO$ meets the circle at $A$ and $B$. The radius is ${r}$ and $OP = {d}$. Use the product $PA \\cdot PB$ to find the length of $PT$.",
             n(t), [w(a, "other-segment", "Энэ нь $PA$.", "That is $PA$."), w(b, "other-segment", "Энэ нь $PB$.", "That is $PB$."), w(a * b, "root-forgotten", "Энэ нь $PT^2$. Квадрат язгуур авна.", "That is $PT^2$. Take the square root.")],
             (f"$PA = {d} - {r} = {a}$, $PB = {d} + {r} = {b}$. $PT^2 = PA \\cdot PB = {how}$. Иймд $PT = {t}$. Энэ нь ${d}^2 - {r}^2$ ялгаврыг $({d} - {r})({d} + {r})$ гэж задалсантай адил.",
              f"$PA = {d} - {r} = {a}$ and $PB = {d} + {r} = {b}$. $PT^2 = PA \\cdot PB = {how}$, so $PT = {t}$. This is the same as factoring ${d}^2 - {r}^2$ as $({d} - {r})({d} + {r})$."),
             ("$AB$ нь диаметр. $PA$ ба $PB$-г $OP$ ба радиусаар илэрхийлээрэй.", "$AB$ is a diameter. Write $PA$ and $PB$ with $OP$ and the radius."), [f"Eq(sqrt({d}**2 - {r}**2), {t})"],
             fig=draw(p, [circle("O", 3), *sides("PT", "PB")], show="OPABT", height=180))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Нумын урт ба секторын талбай", "Arc length and sector area"),
          ("$\\theta$ градусын нум нь тойргийн уртын, сектор нь дугуйн талбайн $\\frac{\\theta}{360}$ хэсэг.", "An arc of $\\theta$ degrees is $\\frac{\\theta}{360}$ of the circumference, and its sector is the same part of the area."),
          ("Нумын урт, секторын талбайг хамтад нь ашиглаж, нөхцөлөөс радиус, өнцгийг олох.", "Use arc length and sector area together to find a radius, an angle or a length."),
          ("$l = \\frac{\\theta}{360} \\cdot 2\\pi r$, $S = \\frac{\\theta}{360} \\cdot \\pi r^2$. Эндээс $S = \\frac{1}{2}lr$. Энд $r$ радиус, $l$ нумын урт, $S$ талбай.", "$l = \\frac{\\theta}{360} \\cdot 2\\pi r$ and $S = \\frac{\\theta}{360} \\cdot \\pi r^2$. So $S = \\frac{1}{2}lr$. Here $r$ is the radius, $l$ the arc length and $S$ the area."))


@FF.kind("figure", 1, [(20, 15, 120), (16, 12, 96), (18, 10, 126)])
def _(r, q, S_):
    l = Q(2 * S_, r)
    v = l * q / 2
    a1, a2 = degrees(float(l) / r), degrees(float(l) / q)
    k = 5 / r
    p = {"O": (0, 0), "K": (6.3, 0)}
    objs = []
    for c, R_, a, i in (("O", r * k, a1, "a"), ("K", q * k, a2, "b")):
        p[i] = at(90 - a / 2, R_, p[c])
        p[i + "2"] = at(90 + a / 2, R_, p[c])
        objs += [arc(c, R_, 90 - a / 2, 90 + a / 2, sector=True, fill=True), seg(c, i), seg(c, i + "2")]
    f = draw(p, objs, notes=[("O", "a", -1, r), ("K", "b", -1, q)], height=170)
    return P(f"Хоёр дугуй пиццанаас сектор хэлбэртэй нэг нэг зүсэм авав. Зүсмүүдийн захын нум ижил урттай. Нэгийн радиус ${r}$ см, талбай ${S_}$ см². Нөгөөгийн радиус ${q}$ см. Хоёр дахь зүсмийн талбай хэдэн см² вэ?",
             f"One slice in the shape of a sector is taken from each of two round pizzas. The arcs along the edges of the slices are equally long. One slice has radius ${r}$ cm and area ${S_}$ cm². The other has radius ${q}$ cm. How many cm² is the area of the second slice?",
             n(v), [w(S_ * Q(q, r) ** 2, "square-scale", "Радиусын харьцааны квадратаар багасгажээ. Энэ нь төв өнцөг нь ижил үед зөв, гэтэл энд нумын урт нь ижил.", "This scales with the square of the ratio of the radii. That is right for equal angles, but here the arcs are equal."),
                    w(S_, "same-area", "Нум нь тэнцүү ч радиус нь өөр.", "The arcs are equal, but the radii are not."), w(S_ * Q(r, q), "upside-down", "Харьцааг урвуулжээ. Богино радиустай зүсмийн талбай бага.", "The ratio is upside down. The slice with the shorter radius has the smaller area.")],
             (f"$S = {F(1, 2)}lr$ тул нум $l = 2 \\cdot {S_} : {r} = {l}$ см. Хоёр дахь зүсмийн талбай ${F(1, 2)} \\cdot {l} \\cdot {q} = {rat(v)}$ см².", f"From $S = {F(1, 2)}lr$ the arc is $l = 2 \\cdot {S_} : {r} = {l}$ cm. The area of the second slice is ${F(1, 2)} \\cdot {l} \\cdot {q} = {rat(v)}$ cm²."),
             ("Нумын урт ижил үед талбай радиустайгаа ямар хамааралтай вэ?", "When the arc length stays the same, how does the area depend on the radius?"), [f"Eq({S_}*Rational({q},{r}), {v})"], fig=f)


UN = {"half": ("$\\frac{1}{2}rl$", 2), "per": ("$2r + l$", 1), "vol": ("$\\frac{1}{6}\\pi r^2 l$", 3), "l2": ("$\\frac{l^2}{4\\pi}$", 2), "cir": ("$2\\pi r$", 1), "six": ("$\\frac{1}{6}\\pi r^2$", 2), "prod": ("$l(r + l)$", 2), "ratio": ("$\\frac{l}{r}$", 0), "dif": ("$\\pi r^2 - rl$", 2), "r2l": ("$\\frac{1}{2}r^2 l$", 3), "mix": ("$r^2 + l$", None)}


@FF.kind("recall", 1, [(["half", "per", "vol", "l2"],), (["cir", "six", "prod", "ratio"],), (["dif", "r2l", "l2", "mix"],)])
def _(ks):
    bad, ok = [i + 1 for i, k in enumerate(ks) if UN[k][1] != 2], [i + 1 for i, k in enumerate(ks) if UN[k][1] == 2]
    t = lambda h: table(h, [(f"${i + 1}$", UN[k][0]) for i, k in enumerate(ks)])
    un = {0: ("нэгжгүй", "no unit"), 1: ("см", "cm"), 3: ("см³", "cm³"), None: ("см² ба см хольсон", "cm² mixed with cm")}
    lst = lambda j: ", ".join(f"${i}$: {un[UN[ks[i-1]][1]][j]}" for i in bad)
    return P(f"$r$ радиус ба $l$ нумын уртыг см-ээр хэмжжээ. Хүснэгтийн илэрхийллүүдийн зарим нь нэгжээрээ л талбай байж чадахгүй. Тийм бүх мөрийн дугаарыг бичээрэй.{t(('Дугаар', 'Илэрхийлэл'))}",
             f"The radius $r$ and the arc length $l$ are measured in cm. The units alone show that some of the expressions in the table cannot be an area. Write the numbers of all such rows.{t(('Number', 'Expression'))}",
             ls(bad), [w(ls(ok), "opposite", "Эдгээр мөрд нэгж нь см² гарна.", "In these rows the unit is cm²."), w(ls(bad[:1]), "one-missing", "Өөр мөрд ч нэгж нь см² биш.", "There is another row whose unit is not cm²."), w(ls([1, 2, 3, 4]), "all-rows", f"${ok[0]}$ дугаартай мөрийн нэгж нь см².", f"The unit in row ${ok[0]}$ is cm².")],
             (f"Талбайн нэгж см². $\\pi$ ба тоон үржигдэхүүн нэгжгүй. Тохирохгүй мөрүүдийн нэгж: {lst(0)}. Хариу: {ls(bad)}.", f"The unit of an area is cm². $\\pi$ and number factors have no unit. The units in the rows that do not fit: {lst(1)}. Answer: {ls(bad)}."),
             ("$r$ ба $l$ бүрийг см гээд үржвэрт нэгжийг нь хамт үржүүлээрэй.", "Write cm for every $r$ and $l$ and multiply the units too."), None)


@FF.kind("figure", 2, [(12, 20, 6), (10, 15, 4), (18, 30, 10)])
def _(a, b, h):
    v = Q(a + b, 2) * h
    r = Q(a * h, b - a)
    R_ = r + h
    assert r.q == 1 and Q(b * R_, 2) - Q(a * r, 2) == v
    th = degrees(a / float(r))
    k = 6 / float(R_)
    p = {"O": (0, 0), "a": at(270 - th / 2, float(r) * k), "b": at(270 - th / 2, 6), "c": at(270 + th / 2, float(r) * k), "d": at(270 + th / 2, 6)}
    m = 24  # the shaded region: along the outer arc, then back along the inner one
    for i in range(m + 1):
        p[f"u{i:02}"], p[f"v{i:02}"] = at(270 - th / 2 + th * i / m, 6), at(270 + th / 2 - th * i / m, float(r) * k)
    ring = [f"u{i:02}" for i in range(m + 1)] + [f"v{i:02}" for i in range(m + 1)]
    f = lambda s: draw({i: p[i] for i in ring}, [polygon(*ring, fill=True)],
                       texts=[(0, -float(r) * k + .5, f"{a} {s}"), (0, -6.5, f"{b} {s}"), ((p["c"][0] + p["d"][0]) / 2 + 1.1, (p["c"][1] + p["d"][1]) / 2 + .1, f"{h} {s}")], height=180)
    return P("Зурагт гэрлийн бүрхүүлийн дэлгээсийг будаж үзүүлэв. Энэ нь том сектороос ижил төвтэй бага секторыг хассан хэсэг. Хоёр нумын урт ба шулуун захын уртыг зурагт өгчээ. Будсан хэсгийн талбай хэдэн см² вэ?",
             "The shaded figure is the flat pattern of a lampshade. It is a large sector with a small sector with the same centre cut away. The lengths of the two arcs and of the straight edge are given in the figure. How many cm² is the shaded area?",
             n(v), [w(b * h, "outer-only", "Зөвхөн урт нумыг өргөнөөр үржүүлжээ. Дотор нум түүнээс богино.", "Only the longer arc was multiplied by the width. The inner arc is shorter."), w(a * h, "inner-only", "Зөвхөн богино нумыг өргөнөөр үржүүлжээ. Гадна нум түүнээс урт.", "Only the shorter arc was multiplied by the width. The outer arc is longer."),
                    w(Q(b * R_, 2), "stopped-early", "Энэ нь том секторын талбай. Бага секторыг хасаагүй байна.", "That is the area of the large sector. The small one has not been taken away.")],
             (f"Бага секторын радиус $r$ бол нумууд радиустайгаа пропорционал: ${F('r + ' + str(h), 'r')} = {F(b, a)}$, $r = {r}$, том радиус ${R_}$. $S = {F(1, 2)}lr$ томьёогоор ${F(1, 2)} \\cdot {b} \\cdot {R_} - {F(1, 2)} \\cdot {a} \\cdot {r} = {rat(v)}$ см².",
              f"Let the small radius be $r$. Arcs are proportional to their radii: ${F('r + ' + str(h), 'r')} = {F(b, a)}$, $r = {r}$, and the large radius is ${R_}$. By $S = {F(1, 2)}lr$ the area is ${F(1, 2)} \\cdot {b} \\cdot {R_} - {F(1, 2)} \\cdot {a} \\cdot {r} = {rat(v)}$ cm²."),
             ("Шулуун хоёр захыг төв хүртэл үргэлжлүүлээрэй. Нумууд радиустайгаа ижил харьцаатай.", "Extend the two straight edges to the centre. The arcs are in the same ratio as the radii."), [f"Eq(Rational({b}*{R_},2) - Rational({a}*{r},2), {v})", f"Eq({b}*{r}, {a}*{R_})"], fig=(f("см"), f("cm")))


@FF.kind("modelling", 3, [(Q(1, 2), 60), (Q(1, 4), 30), (Q(2, 3), 80)])
def _(d, th):
    g = Q(3, 2)
    assert d == Q(th, 180) * g
    D_ = F("\\pi" if d.p == 1 else f"{d.p}\\pi", d.q)
    k = 1.0
    p = {"O": (0, 0), "a": at(90 - th / 2, 5), "b": at(90 + th / 2, 5), "c": at(90 - th / 2, 6.2), "d": at(90 + th / 2, 6.2)}
    f = draw(p, [arc("O", 5, 90 - th / 2, 90 + th / 2), arc("O", 6.2, 90 - th / 2, 90 + th / 2), seg("O", "c", dashed=True), seg("O", "d", dashed=True)], show="O", height=170)
    return P(f"Төмөр зам тойргийн нумаар эргэж байна. Хоёр рельсийн хоорондох зай $1.5$ м. Энэ эргэлт дээр гадна рельс дотор рельсээс ${D_}$ м урт. Эргэлтийн төв өнцөг хэдэн градус вэ? Зураг масштабгүй.",
             f"A railway turns along an arc of a circle. The two rails are $1.5$ m apart. On this bend the outer rail is ${D_}$ m longer than the inner one. How many degrees is the central angle of the bend? Not to scale.",
             n(th), [w(2 * th, "area-formula", "Тойргийн уртыг $\\pi r$ гэж авчээ. $2\\pi r$ байх ёстой.", "The circumference was taken for $\\pi r$. It is $2\\pi r$."), w(Q(th, 2), "diameter", "Хоёр рельсийн радиусын зөрүүг $3$ м гэж авчээ.", "The difference of the radii was taken for $3$ m."), w(180 - th, "supplement", "Энэ өнцөг төв өнцгийг $180^\\circ$ хүртэл гүйцээнэ.", "This angle completes the central angle to $180^\\circ$."), w(360 - th, "wrong-arc", "Энэ нь тойргийн үлдсэн нум.", "That is the rest of the circle.")],
             (f"Дотор радиус $r$ бол гадна радиус $r + 1.5$. Нумуудын зөрүү ${F(chr(92) + 'theta', 360)} \\cdot 2\\pi(r + 1.5) - {F(chr(92) + 'theta', 360)} \\cdot 2\\pi r = {F(chr(92) + 'theta', 360)} \\cdot 3\\pi$. Радиус хураагдана. ${F(chr(92) + 'theta', 360)} \\cdot 3\\pi = {D_}$, $\\theta = {th}$.",
              f"With the inner radius $r$ the outer one is $r + 1.5$. The difference of the arcs is ${F(chr(92) + 'theta', 360)} \\cdot 2\\pi(r + 1.5) - {F(chr(92) + 'theta', 360)} \\cdot 2\\pi r = {F(chr(92) + 'theta', 360)} \\cdot 3\\pi$. The radius cancels. ${F(chr(92) + 'theta', 360)} \\cdot 3\\pi = {D_}$ gives $\\theta = {th}$."),
             ("Дотор радиусыг $r$ гээд хоёр нумын зөрүүг бичээрэй. $r$ яах вэ?", "Call the inner radius $r$ and write the difference of the two arcs. What happens to $r$?"), [f"Eq(Rational({th},360)*3, Rational({d.p},{d.q}))"], fig=f)


@FF.kind("figure", 3, [(1, 28), (2, 72), (3, 63)])
def _(s, T):
    N = next(i for i in range(1, 50) if Q(s * i * (i + 1), 2) >= T)
    assert Q(s * N * (N + 1), 2) == T
    p, objs, right, x = {}, [], True, 0.0
    ends = [0.0]
    for i in range(1, 5):  # half circles joined end to end: up, down, up, down
        up = i % 2 == 1
        e = x + 2 * i if up else x - 2 * i
        c = (x + e) / 2
        p[f"c{i}"] = (c * .95, 0)
        objs.append(arc(f"c{i}", i * .95, 0, 180) if up else arc(f"c{i}", i * .95, 180, 360))
        x = e
        ends.append(e)
    p["l"], p["m"] = (-4.6, 0), (4.6, 0)
    objs.append(seg("l", "m", dashed=True))
    tot = f"n(n + 1)" if s == 2 else F(f"{'' if s == 1 else s}n(n + 1)", 2)
    return P(f"Мушгиа шугамыг хагас тойргуудыг залгаж зурна. Эхний хагас тойргийн радиус ${s}$ см, дараагийн бүр нь өмнөхөөсөө ${s}$ см их радиустай. Зурагт эхний $4$ хагас тойргийг үзүүлэв. Шугамын нийт урт ${T}\\pi$ см болоход хэдэн хагас тойрог зурсан байх вэ?",
             f"A spiral is drawn by joining half circles. The radius of the first one is ${s}$ cm, and the radius of each next one is ${s}$ cm greater. The figure shows the first $4$ half circles. How many half circles are there when the whole line is ${T}\\pi$ cm long?",
             n(N), [w(N + 1, "other-root", "Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "The minus sign of the negative root was dropped."), w(N - 1, "off-by-one", "Нэг хагас тойрог дутуу байна. Нийлбэрийг шалгаарай.", "One half circle is missing. Check the sum."), w(Q(T, s), "all-equal", f"Бүх хагас тойргийг эхнийхтэй ижил ${s if s > 1 else ''}\\pi$ см урттай гэж үзжээ.", f"This takes every half circle to be ${s if s > 1 else ''}\\pi$ cm long like the first.")],
             (f"$n$ дугаар хагас тойргийн радиус ${coef(s, 'n')}$, урт нь ${coef(s, '')if s > 1 else ''}n\\pi$. Нийт урт ${s if s > 1 else ''}\\pi(1 + 2 + \\ldots + n) = {tot}\\pi$. {f'${tot} = {T}$ тул $n(n + 1) = {N*(N+1)}$' if s != 2 else f'$n(n + 1) = {T}$ тул $n^2 + n - {T} = 0$'}, $n = {N}$.",
              f"Half circle number $n$ has radius ${coef(s, 'n')}$ and length ${coef(s, '')if s > 1 else ''}n\\pi$. The whole length is ${s if s > 1 else ''}\\pi(1 + 2 + \\ldots + n) = {tot}\\pi$. {f'From ${tot} = {T}$ we get $n(n + 1) = {N*(N+1)}$' if s != 2 else f'From $n(n + 1) = {T}$ we get $n^2 + n - {T} = 0$'}, so $n = {N}$."),
             ("Радиус нь $r$ байх хагас тойргийн урт $\\pi r$. Уртуудын нийлбэрийг $n$-ээр илэрхийлээрэй.", "A half circle with radius $r$ is $\\pi r$ long. Write the sum of the lengths with $n$."), [f"Eq({s}*Sum(k, (k, 1, {N})).doit(), {T})"],
             fig=draw(p, objs, height=190))


@FF.kind("modelling", 3, [(20,), (24,), (32,)])
def _(T):
    r = Q(T, 4)
    v = r * (T - 2 * r) / 2
    assert v == max(Q(i, 20) * (T - 2 * Q(i, 20)) / 2 for i in range(1, 10 * T))
    return P(f"${T}$ см урт утсыг бүтнээр нь ашиглан хоёр радиус ба нэг нумаас тогтсон сектор үүсгэнэ. Секторын талбай хамгийн ихдээ хэдэн см² байж болох вэ?",
             f"A wire ${T}$ cm long is bent, all of it, into the outline of a sector: two radii and one arc. What is the greatest possible area of the sector, in cm²?",
             n(v), [w(2 * v, "half-forgotten", "$S = \\frac{1}{2}lr$ томьёоны $\\frac{1}{2}$ үржигдэхүүнийг орхижээ.", "The factor $\\frac{1}{2}$ of $S = \\frac{1}{2}lr$ was left out."), w(r, "stopped-early", "Энэ нь тохирох радиус, талбай биш.", "That is the best radius, not the area."), w(Q(T * T, 4), "one-radius", "Утсанд хоёр радиус ордог. $l = " + str(T) + " - 2r$ бөгөөд $\\frac{1}{2}$ үржигдэхүүнийг бас мартжээ.", "The wire holds two radii, $l = " + str(T) + " - 2r$, and the factor $\\frac{1}{2}$ was forgotten too.")],
             (f"Радиусыг $r$ гэвэл нум $l = {T} - 2r$. $S = {F(1, 2)}r({T} - 2r) = {T//2}r - r^2$. Энэ квадрат функцийн тэг нь $0$ ба ${T//2}$ тул хамгийн их утга $r = {r}$ үед гарна: $S = {T//2} \\cdot {r} - {r}^2 = {v}$ см².",
              f"With the radius $r$ the arc is $l = {T} - 2r$. $S = {F(1, 2)}r({T} - 2r) = {T//2}r - r^2$. The zeros of this quadratic function are $0$ and ${T//2}$, so the greatest value is at $r = {r}$: $S = {T//2} \\cdot {r} - {r}^2 = {v}$ cm²."),
             ("Талбайг зөвхөн $r$-ээр илэрхийлбэл ямар функц гарах вэ?", "Write the area with $r$ only. What kind of function is it?"), [f"Eq({r}*({T}-2*{r})/2, {v})", f"Eq(maximum(x*({T}-2*x)/2, x, Interval(0, {T//2})), {v})"])


@FF.kind("modelling", 3, [(2, 15, 20), (2, 10, 12), (1, 8, 9)])
def _(r, a, b):
    lin_ = 2 * r * (a + b) - r * r
    c = Q(5 * r * r, 4)
    cnt = 0  # a second way: count small squares of the union
    inside = lambda x, y: min(hypot(x - min(max(x, -a), 0), y), hypot(x, y - min(max(y, 0), b))) <= r
    m = 10
    for i in range(int((-a - r) * m), (r + 1) * m):
        for j in range(-r * m, (b + r + 1) * m):
            cnt += inside((i + .5) / m, (j + .5) / m)
    assert abs(cnt / m / m - (lin_ + float(c) * pi)) < .02 * lin_, (cnt / m / m, lin_ + float(c) * pi)
    C_ = rat(c) if c.q == 1 else ""
    ct = f"{C_}\\pi" if c.q == 1 else F(f"{c.p}\\pi", c.q)
    ans = f"${lin_} + {ct}$"
    k = 7 / (a + r)
    p = {"A": (-a * k, 0), "B": (0, 0), "C": (0, b * k), "o1": (-a * k, 0), "u1": (-a * k, r * k), "u2": (-r * k, r * k), "u3": (-r * k, b * k), "l1": (-a * k, -r * k), "l2": (0, -r * k), "l3": (r * k, 0), "l4": (r * k, b * k)}
    objs = [arc("A", r * k, 90, 270), arc("C", r * k, 0, 180), arc("B", r * k, 270, 360), *[seg(x, y) for x, y in (("u1", "u2"), ("u2", "u3"), ("l1", "l2"), ("l3", "l4"))], seg("A", "B", dashed=True), seg("B", "C", dashed=True)]
    fp = lambda t: draw(p, objs, plain="ABC", texts=[(-a * k / 2, -r * k - .5, f"{a} {t}"), (r * k + 1.25, b * k / 2, f"{b} {t}"), (-a * k - r * k - .5, 0, "A"), (.8 * r * k + .4, -.8 * r * k - .3, "B"), (0, b * k + r * k + .5, "C")], height=220)
    qt = lambda x: ("\\pi" if x == 1 else f"{x}\\pi") if Q(x).q == 1 else F(f"{Q(x).p}\\pi", Q(x).q)
    return P(f"Тоос сорогч робот ${r}$ дм радиустай дугуй хэлбэртэй. Түүний төв зурагт үзүүлсэн $A$-аас $B$ хүртэл ${a}$ дм, дараа нь $90^\\circ$ эргээд $B$-ээс $C$ хүртэл ${b}$ дм явав. Робот доогуураа орсон шалыг бүгдийг нь цэвэрлэдэг. Цэвэрлэсэн талбай хэдэн дм² вэ? Хариуг $a + b\\pi$ хэлбэрээр бичээрэй.",
             f"A robot vacuum cleaner is a circle with radius ${r}$ dm. As the figure shows, its centre moved ${a}$ dm from $A$ to $B$, then turned $90^\\circ$ and moved ${b}$ dm from $B$ to $C$. The robot cleans all of the floor that it covers. How many dm² did it clean? Write the answer in the form $a + b\\pi$.",
             ans, [w(f"${2*r*(a+b)} + {qt(c)}$", "overlap-twice", "Булангийн дотор талын квадратыг хоёр удаа тоолжээ.", "The square on the inner side of the corner was counted twice."), w(f"${lin_} + {qt(r*r)}$", "corner-missed", "Булангийн гадна талын дөрөвний нэг дугуйг орхижээ.", "The quarter circle on the outer side of the corner was left out."),
                   w(f"${2*r*(a+b)} + {qt(2*r*r)}$", "added-only", "Хоёр хэсгийн талбайг тус тусад нь олоод давхцлыг нь хасаагүй байна.", "The areas of the two parts were found separately and added without taking away their overlap.")],
             (f"Хоёр зурвас ${2*r} \\cdot {a}$ ба ${2*r} \\cdot {b}$ нь булангийн дотор талд ${r}$ талтай квадратаар давхцана: ${2*r} \\cdot {a} + {2*r} \\cdot {b} - {r}^2 = {lin_}$. Эхлэл, төгсгөлд хагас дугуй, булангийн гадна талд дөрөвний нэг дугуй нэмэгдэнэ: ${F(5, 4)} \\cdot \\pi \\cdot {r}^2 = {ct}$. Нийт ${lin_} + {ct}$ дм².",
              f"The two strips ${2*r} \\cdot {a}$ and ${2*r} \\cdot {b}$ overlap in a square with side ${r}$ on the inner side of the corner: ${2*r} \\cdot {a} + {2*r} \\cdot {b} - {r}^2 = {lin_}$. There is a half circle at the start and at the end, and a quarter circle on the outer side of the corner: ${F(5, 4)} \\cdot \\pi \\cdot {r}^2 = {ct}$. In all ${lin_} + {ct}$ dm²."),
             ("Дүрсийг зурвас ба дугуйн хэсгүүдэд хуваагаарай. $B$ буланд юу давхцаж, юу нэмэгдэх вэ?", "Cut the figure into strips and parts of circles. What overlaps and what is added at the corner $B$?"), [f"Eq(2*{r}*({a}+{b}) - {r}**2, {lin_})", f"Eq(2*Rational({r}**2,2) + Rational({r}**2,4), Rational({c.p},{c.q}))"], fig=(fp("дм"), fp("dm")))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Тойргийн тэгшитгэл", "The equation of a circle"),
         ("$(x - h)^2 + (y - k)^2 = r^2$ нь төв хүртэлх зай $r$ гэсэн үг. Төв нь $(h,\\ k)$.", "$(x - h)^2 + (y - k)^2 = r^2$ says that the distance to the centre is $r$. The centre is $(h,\\ k)$."),
         ("Зураг, нөхцөл, зүй тогтлоос тойргийн тэгшитгэлийг олох.", "Find the equation of a circle from a figure, a condition or a pattern."),
         ("Эхлээд төвийг, дараа нь радиусын квадратыг олно. Квадратуудын доторх $x$, $y$-ийн коэффициент $1$ байх ёстой.", "Find the centre first, then the square of the radius. Inside the squares the coefficients of $x$ and $y$ must be $1$."))


def gr(h, k, r2, rng=6, more=(), **kw):
    return plane(x=(-rng, rng), y=(-rng, rng), paths=[cir(h, k, sqrt(r2)), *more], **kw)


@G.kind("reverse", 1, [(2, 3, -2, 3), (3, -2, 1, 2), (2, -1, 4, 5)])
def _(m, h, k, r):
    t = lambda v, c: f"({m}{v} {'-' if c > 0 else '+'} {abs(m*c)})^2"
    R2 = m * m * r * r
    return P(f"${t('x', h)} + {t('y', k)} = {R2}$ тойргийн тэгшитгэлийг $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрт шилжүүлж бичээрэй.", f"Rewrite the equation of the circle ${t('x', h)} + {t('y', k)} = {R2}$ in the form $(x - h)^2 + (y - k)^2 = r^2$.",
             f"${eq(h, k, r*r)}$", [w(f"${eq(h, k, R2)}$", "right-side-kept", f"Зүүн талыг ${m*m}$-д хуваасан бол баруун талыг бас хуваана.".replace(f"${m*m}$-д", W(m * m, "dat")), f"When the left side is divided by ${m*m}$, the right side must be too."),
                                     w(f"${eq(h, k, Q(R2, m))}$", "factor-not-squared", f"Хаалтнаас ${m}$ гаргахад квадрат зэрэгтэй тул ${m}^2 = {m*m}$ болно.", f"When ${m}$ is taken out of a squared bracket, it becomes ${m}^2 = {m*m}$."),
                                     w(f"${eq(m*h, m*k, R2)}$", "factor-dropped", f"$x$ ба $y$-ийн коэффициент ${m}$ зүгээр алга болжээ.", f"The coefficient ${m}$ of $x$ and $y$ was simply dropped."), w(f"${eq(-h, -k, r*r)}$", "sign", "Төвийн координатын тэмдэг эсрэгээрээ болжээ.", "The signs of the centre are reversed.")],
             (f"${t('x', h)} = {m}^2{eq(h, 0, 1).split('^2 +')[0]}^2$, ${t('y', k)} = {m}^2{eq(k, 0, 1).split('^2 +')[0].replace('x', 'y')}^2$. Хоёр талыг ${m*m}$-д хуваахад $r^2 = {R2} : {m*m} = {r*r}$: ${eq(h, k, r*r)}$.".replace(f"${m*m}$-д", W(m * m, "dat")),
              f"${t('x', h)} = {m}^2{eq(h, 0, 1).split('^2 +')[0]}^2$ and ${t('y', k)} = {m}^2{eq(k, 0, 1).split('^2 +')[0].replace('x', 'y')}^2$. Dividing both sides by ${m*m}$ gives $r^2 = {R2} : {m*m} = {r*r}$: ${eq(h, k, r*r)}$."),
             (f"Хаалт бүрээс ${m}$ үржигдэхүүнийг гаргаарай. Квадрат зэргийг бүү мартаарай.", f"Take the factor ${m}$ out of each bracket. Do not forget the square."), [f"Eq(expand(({m}*x - {m*h})**2 + ({m}*y - {m*k})**2 - {m*m}*((x-({h}))**2 + (y-({k}))**2)), 0)", f"Eq({R2}/{m*m}, {r}**2)"])


@G.kind("figure", 2, [((4, 3), (5, -4), (-2, -5)), ((-2, 4), (2, 2), (-4, 0)), ((4, 2), (0, -4), (-1, 1))])
def _(a, b, c):
    V = {"A": a, "B": b, "C": c}
    d = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    L = {"BC": d(b, c), "CA": d(c, a), "AB": d(a, b)}
    hy = max(L, key=L.get)
    o1, o2 = [s for s in L if s != hy]
    assert L[hy] == L[o1] + L[o2]
    rt_ = next(q for q in "ABC" if q not in hy)
    P1, P2 = V[hy[0]], V[hy[1]]
    h, k, r2 = Q(P1[0] + P2[0], 2), Q(P1[1] + P2[1], 2), Q(L[hy], 4)
    assert all((Q(v[0]) - h) ** 2 + (Q(v[1]) - k) ** 2 == r2 for v in V.values()) and h.q == k.q == 1
    s1, s2 = [Q(V[s[1]][1] - V[s[0]][1], V[s[1]][0] - V[s[0]][0]) for s in (o1, o2)]
    assert s1 * s2 == -1
    leg = max((o1, o2), key=L.get)
    q1, q2 = V[leg[0]], V[leg[1]]
    return P(f"Зурагт координатын хавтгай дээрх $ABC$ гурвалжныг үзүүлэв. Гурван оройг нь дайрсан тойргийн тэгшитгэлийг бичээрэй. {FORM[0]}", f"The figure shows triangle $ABC$ on the coordinate plane. Write the equation of the circle through its three vertices. {FORM[1]}",
             f"${eq(h, k, r2)}$", [w(f"${eq(h, k, L[hy])}$", "diameter", "Баруун талд диаметрийн квадратыг бичжээ. Радиусын квадрат байх ёстой.", "The right side is the square of the diameter. It must be the square of the radius."),
                                    w(f"${eq(-h, -k, r2)}$", "sign", "Төвийн координатын тэмдэг эсрэгээрээ болжээ.", "The signs of the centre are reversed."),
                                    w(f"${eq(Q(q1[0]+q2[0], 2), Q(q1[1]+q2[1], 2), Q(L[leg], 4))}$", "leg-as-diameter", f"${leg}$ катетыг диаметр гэж авчээ. Диаметр нь тэгш өнцгийн эсрэг тал.", f"The leg ${leg}$ was taken for the diameter. The diameter is the side opposite the right angle.")],
             (f"${o1}$ ба ${o2}$ талын налалт ${rat(s1)}$ ба ${rat(s2)}$, үржвэр нь $-1$ тул $\\angle {rt_} = 90^\\circ$. Иймд ${hy}$ нь диаметр. Төв нь ${hy}$-ийн дундаж цэг ${pt(h, k)}$, $r^2 = {rat(L[hy])} : 4 = {rat(r2)}$. Тэгшитгэл: ${eq(h, k, r2)}$.",
              f"The slopes of ${o1}$ and ${o2}$ are ${rat(s1)}$ and ${rat(s2)}$. Their product is $-1$, so $\\angle {rt_} = 90^\\circ$ and ${hy}$ is a diameter. The centre is its midpoint ${pt(h, k)}$, and $r^2 = {rat(L[hy])} : 4 = {rat(r2)}$. The equation is ${eq(h, k, r2)}$."),
             ("Талуудын налалтыг олоорой. Гурвалжинд онцгой өнцөг байна уу?", "Find the slopes of the sides. Is there a special angle in the triangle?"), [f"Eq(({v[0]}-({h}))**2 + ({v[1]}-({k}))**2, {r2})" for v in V.values()],
             fig=plane(paths=[[a, b, c, a]], points=[(*v, l) for l, v in V.items()]))


@G.kind("reverse", 3, [(3, 2, -12, 2, -4), (-4, 3, -11, 1, 7), (1, -2, -4, -3, 1)])
def _(h, k, c, m, e):
    assert k == m * h + e
    r2 = h * h + k * k - c
    r = int(sqrt(r2))
    assert r * r == r2
    b = -2 * k
    E_ = f"x^2 + y^2 {'-' if h > 0 else '+'} {coef(abs(2*h))} + by - {-c} = 0"
    return P(f"$b$ нь тоо. ${E_}$ тойргийн төв $y = {lin(m, e)}$ шулуун дээр оршино. Тойргийн радиусыг олоорой.", f"$b$ is a number. The centre of the circle ${E_}$ lies on the line $y = {lin(m, e)}$. Find the radius of the circle.",
             n(r), [w(r2, "r-squared", "Энэ нь $r^2$. Квадрат язгуур авна.", "That is $r^2$. Take the square root."), w(sp.sqrt(-c), "squares-not-added", f"Бүтэн квадрат ялгахдаа нэмсэн ${h*h}$ ба ${k*k}$ тоог баруун талд нэмээгүй байна.", f"The numbers ${h*h}$ and ${k*k}$, added to complete the squares, were not added on the right side."),
                    w(b, "stopped-early", "Энэ нь $b$.", "That is $b$.")],
             (f"$x$-тэй гишүүдээс төвийн $x$ координат ${h}$. Төв шулуун дээр оршдог тул $y = {rat(m) if abs(m) != 1 else ('-' if m < 0 else '')}{' ' + chr(92) + 'cdot ' if abs(m) != 1 else ''}{'(' + str(h) + ')' if h < 0 and m != 1 else h} {'+' if e > 0 else '-'} {abs(e)} = {k}$. Бүтэн квадрат ялгахад $r^2 = {-c} + {h*h} + {k*k} = {r2}$, $r = {r}$.",
              f"The $x$ terms give the $x$-coordinate ${h}$ of the centre. The centre is on the line, so $y = {rat(m) if abs(m) != 1 else ('-' if m < 0 else '')}{' ' + chr(92) + 'cdot ' if abs(m) != 1 else ''}{'(' + str(h) + ')' if h < 0 and m != 1 else h} {'+' if e > 0 else '-'} {abs(e)} = {k}$. Completing the squares gives $r^2 = {-c} + {h*h} + {k*k} = {r2}$ and $r = {r}$."),
             ("Төвийн $x$ координатыг $b$-гүйгээр олж болно. Дараа нь шулууныг ашиглаарай.", "The $x$-coordinate of the centre can be found without $b$. Then use the line."), [f"Eq(expand((x-({h}))**2 + (y-({k}))**2 - {r2} - (x**2 + y**2 - 2*({h})*x + ({b})*y + ({c}))), 0)", f"Eq({m}*({h}) + ({e}), {k})"])


@G.kind("figure", 3, [("one", 10), ("two", 5), ("odd", 4)])
def _(kind, N):
    f = {"one": lambda i: i, "two": lambda i: 2 * i, "odd": lambda i: 2 * i - 1}[kind]
    cen = lambda i: 2 * sum(f(j) for j in range(1, i)) + f(i)
    c, r = cen(N), f(N)
    d = f(2) - f(1)
    show = 3 if kind != "two" else 2
    top = cen(show) + f(show)
    Y_ = f(show) + 1
    st = 2 if top > 12 else 1
    g = plane(x=(-2, top + 2), y=(-Y_ - (Y_ % 2 if st == 2 else 0), Y_ + (Y_ % 2 if st == 2 else 0)), xStep=st, yStep=st, paths=[cir(cen(i), 0, f(i)) for i in range(1, show + 1)])
    cs = ",\\ ".join(str(cen(i)) for i in range(1, 5))
    E2 = lambda a, q: f"${eq(a, 0, q)}$"
    return P(f"Төв нь $x$ тэнхлэг дээр орших тойргуудыг дараалуулан зурав. Эхний тойрог координатын эхийг дайрна, түүний радиус ${f(1)}$. Дараагийн тойрог бүрийн радиус өмнөхөөсөө ${d}$-ээр их бөгөөд өмнөх тойргоо баруун талаас нь шүргэнэ. Зурагт эхний ${show}$ тойргийг үзүүлэв. ${N}$ дугаар тойргийн тэгшитгэлийг бичээрэй. {FORM[0]}".replace(f"${d}$-ээр", W(d, "ins")),
             f"Circles with their centres on the $x$-axis are drawn one after another. The first circle passes through the origin and has radius ${f(1)}$. The radius of each next circle is greater by ${d}$, and it touches the circle before it on the right. The figure shows the first ${show}$ circles. Write the equation of circle number ${N}$. {FORM[1]}",
             E2(c, r * r), [w(E2(c + r, r * r), "end-for-centre", "Төвийн оронд тойргийн баруун захын цэгийг авчээ.", "The right end of the circle was taken for its centre."), w(E2(c - r, r * r), "end-for-centre", "Төвийн оронд тойргийн зүүн захын цэгийг авчээ.", "The left end of the circle was taken for its centre."), w(E2(c, r), "r-for-r2", "Баруун талд $r^2$ байх ёстой.", "The right side must be $r^2$."), w(E2(r, r * r), "from-origin", "Энэ тойрог координатын эхээс эхэлж байна. Өмнөх тойргуудыг тооцоогүй.", "This circle starts at the origin. The circles before it were ignored.")],
             (f"Эхний дөрвөн төвийн $x$ координат ${cs}$. {dict(one='$n$ дугаар төв $n^2$.', two='$n$ дугаар төв $2n^2$.', odd='$n$ дугаар тойргийн өмнөх диаметрүүдийн нийлбэр $2(n - 1)^2$, дээр нь радиус $2n - 1$ нэмэгдэнэ.')[kind]} ${N}$ дугаар тойргийн төв $({c},\\ 0)$, радиус ${r}$. Тэгшитгэл: {E2(c, r*r)}.",
              f"The $x$-coordinates of the first four centres are ${cs}$. {dict(one='Centre number $n$ is at $n^2$.', two='Centre number $n$ is at $2n^2$.', odd='The diameters before circle number $n$ add to $2(n - 1)^2$, and its radius $2n - 1$ comes on top.')[kind]} Circle number ${N}$ has centre $({c},\\ 0)$ and radius ${r}$. The equation is {E2(c, r*r)}."),
             ("Төвүүдийн $x$ координатыг дараалал болгон бичээд зүй тогтлыг нь олоорой.", "Write the $x$-coordinates of the centres as a sequence and look for the pattern."), [f"Eq({c}, {'+'.join(str(2*f(j)) for j in range(1, N))}+{r})"], fig=g)


@G.kind("figure", 3, [((-1, -1), (4, 3), (-3, 4)), ((1, 2), (3, -1), (-1, -3)), ((-1, -2), (3, 2), (-2, 3))])
def _(c, u, v):
    r2 = u[0] ** 2 + u[1] ** 2
    assert u[0] * v[0] + u[1] * v[1] == 0 and v[0] ** 2 + v[1] ** 2 == r2
    A_, B_ = (c[0] + u[0], c[1] + u[1]), (c[0] + v[0], c[1] + v[1])
    o = (c[0] + u[0] + v[0], c[1] + u[1] + v[1])
    a, b = degrees(atan2(u[1], u[0])), degrees(atan2(v[1], v[0]))
    if abs(a - b) > 180:
        a += 360 if a < b else -360
    near(abs(a - b), 90)
    m = (Q(A_[0] + B_[0], 2), Q(A_[1] + B_[1], 2))
    ab2 = (A_[0] - B_[0]) ** 2 + (A_[1] - B_[1]) ** 2
    return P(f"Зурагт тойргийн яг дөрөвний нэг болох $AB$ нумыг харуулав. $A$, $B$ нь торын зангилаа дээр. Бүтэн тойргийн тэгшитгэлийг бичээрэй. {FORM[0]}", f"The figure shows the arc $AB$, which is exactly a quarter of a circle. $A$ and $B$ are grid points. Write the equation of the whole circle. {FORM[1]}",
             f"${eq(*c, r2)}$", [w(f"${eq(*o, r2)}$", "other-centre", "Энэ төвтэй нум нөгөө тийшээ гүдгэр байна.", "With this centre the arc would bulge the other way."), w(f"${eq(-c[0], -c[1], r2)}$", "sign", "Төвийн координатын тэмдэг эсрэгээрээ болжээ.", "The signs of the centre are reversed."),
                                   w(f"${eq(*m, Q(ab2, 4))}$", "chord-as-diameter", "$AB$ хөвчийг диаметр гэж авчээ. Тэгвэл нум хагас тойрог болно.", "The chord $AB$ was taken for a diameter. The arc would then be half of the circle.")],
             (f"$C$ төвийн хувьд $CA = CB$, $\\angle ACB = 90^\\circ$. $A{pt(*A_)}$, $B{pt(*B_)}$. Ийм хоёр цэг бий. Төв нь нумын хотгор талд орших $C{pt(*c)}$ цэг. $C$-ээс $A$ хүртэл хэвтээ ${abs(u[0])}$, босоо ${abs(u[1])}$ нэгж, $B$ хүртэл хэвтээ ${abs(v[0])}$, босоо ${abs(v[1])}$ нэгж. $r^2 = {abs(u[0])}^2 + {abs(u[1])}^2 = {r2}$. Тэгшитгэл: ${eq(*c, r2)}$.",
              f"For the centre $C$ we need $CA = CB$ and $\\angle ACB = 90^\\circ$. $A{pt(*A_)}$ and $B{pt(*B_)}$. Two points are like this. The centre is the one on the hollow side of the arc, $C{pt(*c)}$. The horizontal and vertical steps from $C$ are ${abs(u[0])}$ and ${abs(u[1])}$ to $A$, and ${abs(v[0])}$ and ${abs(v[1])}$ to $B$. $r^2 = {abs(u[0])}^2 + {abs(u[1])}^2 = {r2}$. The equation is ${eq(*c, r2)}$."),
             ("Төвөөс $A$, $B$ хүртэлх радиусууд тэнцүү бөгөөд перпендикуляр. $90^\\circ$ эргүүлэхэд хэвтээ ба босоо шилжилт байраа солино.", "The radii to $A$ and $B$ are equal and perpendicular. In a turn of $90^\\circ$ the horizontal and vertical steps change places."),
             [f"Eq(({A_[0]}-({c[0]}))**2 + ({A_[1]}-({c[1]}))**2, {r2})", f"Eq(({B_[0]}-({c[0]}))**2 + ({B_[1]}-({c[1]}))**2, {r2})", f"Eq({ab2}, 2*{r2})"],
             fig=plane(paths=[cir(*c, sqrt(r2), a, b, 40)], points=[(*A_, "A"), (*B_, "B")]))


@G.kind("figure", 2, [("x", (2, 0), (1, 3), (5, 1)), ("y", (0, 1), (3, 5), (-4, 4)), ("d", (1, 1), (5, 2), (0, 5))])
def _(ax, c, a, b):
    d = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    r2 = d(c, a)
    assert d(c, b) == r2
    where = {"x": ("$x$ тэнхлэг", "the $x$-axis"), "y": ("$y$ тэнхлэг", "the $y$-axis"), "d": ("$y = x$ шулуун", "the line $y = x$")}[ax]
    T = {"x": "(t,\\ 0)", "y": "(0,\\ t)", "d": "(t,\\ t)"}[ax]
    t = sp.symbols("t")
    ct = {"x": (t, 0), "y": (0, t), "d": (t, t)}[ax]
    sol = sp.solve(d(ct, a) - d(ct, b), t)
    assert len(sol) == 1 and tuple(x.subs(t, sol[0]) if hasattr(x, "subs") else x for x in ct) == c
    pw = lambda p: " + ".join(("t^2" if v == 0 else f"(t {'-' if v > 0 else '+'} {abs(v)})^2") if q != 0 else f"{abs(v)}^2" for q, v in zip(ct, p))
    m = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    return P(f"Тойрог зурагт үзүүлсэн $A$, $B$ цэгийг дайрах бөгөөд төв нь {where[0]} дээр оршино. Тойргийн тэгшитгэлийг бичээрэй. {FORM[0]}", f"A circle passes through the points $A$ and $B$ shown in the figure, and its centre lies on {where[1]}. Write the equation of the circle. {FORM[1]}",
             f"${eq(*c, r2)}$", [w(f"${eq(*m, Q(d(a, b), 4))}$", "chord-as-diameter", f"$AB$ хөвчийн дундаж цэгийг төв гэж авчээ. Тэр цэг {where[0]} дээр оршихгүй.", f"The midpoint of the chord $AB$ was taken for the centre. It does not lie on {where[1]}."),
                                   w(f"${eq(-c[0], -c[1], r2)}$", "sign", "Төвийн координатын тэмдэг эсрэгээрээ болжээ.", "The signs of the centre are reversed."), w(f"${eq(*c, r2*r2)}$", "r2-squared", f"${r2}$ нь аль хэдийн $r^2$. Дахин квадрат зэрэгт дэвшүүлжээ.", f"${r2}$ is already $r^2$. It was squared once more."), w(f"${eq(*c, 4*r2)}$", "diameter", "Диаметрийн квадратыг бичжээ.", "This is the square of the diameter.")],
             (f"Төвийг ${T}$ гэе. $A$, $B$ хүртэлх зай тэнцүү: ${pw(a)} = {pw(b)}$. $t^2$ агуулсан гишүүд хураагдаж $t = {sol[0]}$. Төв ${pt(*c)}$, $r^2 = {r2}$. Тэгшитгэл: ${eq(*c, r2)}$.",
              f"Let the centre be ${T}$. Its distances from $A$ and $B$ are equal: ${pw(a)} = {pw(b)}$. The terms with $t^2$ cancel and $t = {sol[0]}$. The centre is ${pt(*c)}$ and $r^2 = {r2}$. The equation is ${eq(*c, r2)}$."),
             ("Төвийг нэг үсгээр бичээд хоёр цэг хүртэлх зайн квадратыг тэнцүүлээрэй.", "Write the centre with one letter and make the squares of its two distances equal."), [f"Eq(({c[0]}-({p[0]}))**2 + ({c[1]}-({p[1]}))**2, {r2})" for p in (a, b)],
             fig=plane(points=[(*a, "A"), (*b, "B")], **({"lines": [(1, 0)]} if ax == "d" else {})))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Тойрог шулуун, парабол, гомотеттой уулзахад", "Circles meet lines, parabolas and dilations"),
         ("Тойргийн тэгшитгэлийг өөр тэгшитгэлтэй хамт бодож, эсвэл геометрийн чанартай нь холбоно.", "Solve the equation of a circle together with another equation, or tie it to a fact from geometry."),
         ("Тойргийг шулуун, парабол, гомотет, бүхэл тоотой холбосон бодлого бодох.", "Solve problems that join a circle with a line, a parabola, a dilation or whole numbers."),
         ("Орлуулж гарсан квадрат тэгшитгэлийн хоёр шийдийг хоёуланг нь ашиглана.", "Use both roots of the quadratic equation that substitution gives."))


@H.kind("figure", 2, [(25, 1, 1), (20, 1, 2), (10, -2, 5)])
def _(r2, m, b):
    x = sp.symbols("x")
    xs = sorted(sp.solve(x ** 2 + (m * x + b) ** 2 - r2, x))
    A_, B_ = [(int(v), int(m * v + b)) for v in xs]
    S_ = Q(abs(A_[0] * B_[1] - A_[1] * B_[0]), 2)
    ab = sp.sqrt((A_[0] - B_[0]) ** 2 + (A_[1] - B_[1]) ** 2)
    assert S_ == abs(Q(b) * (A_[0] - B_[0])) / 2
    q2, q1, q0 = 1 + m * m, 2 * m * b, b * b - r2
    g = sp.gcd_list([q2, q1, q0])
    side = [abs(A_[0]), abs(B_[0])]
    opp = A_[0] * B_[0] < 0
    t1 = f"{F(1, 2)} \\cdot {b} \\cdot {side[0]} {'+' if opp else '-'} {F(1, 2)} \\cdot {b} \\cdot {side[1]}" if opp or side[0] > side[1] else f"{F(1, 2)} \\cdot {b} \\cdot {side[1]} - {F(1, 2)} \\cdot {b} \\cdot {side[0]}"
    return P(f"Зурагт $x^2 + y^2 = {r2}$ тойрог ба $y = {lin(m, b)}$ шулууныг үзүүлэв. Тэдгээр $A$, $B$ цэгт огтлолцоно. $O$ нь координатын эх. $OAB$ гурвалжны талбайг олоорой.",
             f"The figure shows the circle $x^2 + y^2 = {r2}$ and the line $y = {lin(m, b)}$. They meet at $A$ and $B$. $O$ is the origin. Find the area of triangle $OAB$.",
             n(S_), [w(2 * S_, "half-forgotten", "Гурвалжны талбайн $\\frac{1}{2}$ үржигдэхүүнийг орхижээ.", "The factor $\\frac{1}{2}$ of the area of a triangle was left out."), w(Q(b * b, 2 * abs(m)), "axis-triangle", "Энэ нь шулуун ба хоёр тэнхлэгийн хооронд үүсэх гурвалжны талбай.", "That is the area of the triangle between the line and the two axes."), w(ab, "length-for-area", "Энэ нь $AB$ хөвчийн урт.", "That is the length of the chord $AB$.")],
             (f"Орлуулахад $x^2 + ({lin(m, b)})^2 = {r2}$, $x = {xs[0]}$ эсвэл $x = {xs[1]}$. $A{pt(*A_)}$, $B{pt(*B_)}$. Шулуун $y$ тэнхлэгийг $D(0,\\ {b})$ цэгт огтолно, $OD = {b}$. $ODA$ ба $ODB$ гурвалжны өндөр нь ${side[0]}$ ба ${side[1]}$. Талбай ${t1} = {rat(S_)}$.",
              f"Substitution gives $x^2 + ({lin(m, b)})^2 = {r2}$, so $x = {xs[0]}$ or $x = {xs[1]}$. $A{pt(*A_)}$ and $B{pt(*B_)}$. The line crosses the $y$-axis at $D(0,\\ {b})$, so $OD = {b}$. The heights of triangles $ODA$ and $ODB$ are ${side[0]}$ and ${side[1]}$. The area is ${t1} = {rat(S_)}$."),
             ("Огтлолцлын цэгүүдийг олоорой. Дараа нь шулууны $y$ тэнхлэгээс таслах хэрчмийг ашиглаарай.", "Find the points where they meet. Then use the segment that the line cuts off on the $y$-axis."), [f"Eq(({A_[0]})**2 + ({A_[1]})**2, {r2})", f"Eq(({B_[0]})**2 + ({B_[1]})**2, {r2})", f"Eq(Abs(({A_[0]})*({B_[1]}) - ({A_[1]})*({B_[0]}))/2, {S_})"],
             fig=gr(0, 0, r2, lines=[(m, b)], points=[(*A_, "A"), (*B_, "B"), (0, 0, "O")]))


@H.kind("figure", 2, [((-1, 1), 5, (1, 2)), ((1, -1), 5, (0, 2)), ((0, 1), 4, (2, -1))])
def _(c, r, p):
    s = Q(p[1] - c[1], p[0] - c[0])
    m = -1 / s
    b = p[1] - m * p[0]
    assert (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 < r * r
    L = lambda k: f"$y = {lin(k, p[1] - k * p[0])}$"
    return P("Зурагт $C$ төвтэй тойрог ба түүний дотор орших $P$ цэгийг үзүүлэв. $P$ цэгээр дайрсан хөвчүүдээс хамгийн богиныг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             "The figure shows a circle with centre $C$ and a point $P$ inside it. Write the equation of the line that contains the shortest chord through $P$, in the form $y = mx + b$.",
             L(m), [w(L(s), "longest", "Энэ шулуун төвөөр дайрна. Түүн дээр хамгийн урт хөвч, диаметр оршино.", "This line passes through the centre. It contains the longest chord, a diameter."), w(L(1 / s), "only-flip", "Налалтын тэмдгийг солихоо мартжээ.", "The sign of the slope was not changed.") if abs(s) != 1 else w(f"$y = {p[1]}$", "level", "Хэвтээ хөвч хамгийн богино байх албагүй. $CP$-д перпендикуляр эсэхийг шалгаарай.", "The level chord need not be the shortest. Check whether it is perpendicular to $CP$."),
                    w(L(-s), "only-sign", "Налалтын тэмдгийг сольсон ч бутархайг урвуулаагүй байна.", "The sign of the slope was changed, but the fraction was not flipped.") if abs(s) != 1 else w(f"$y = {lin(m, c[1] - m * c[0])}$", "through-centre", "Энэ шулуун $C$-г дайрна, $P$-г дайрахгүй.", "This line passes through $C$, not through $P$."),
                    w(f"$y = {lin(m, 0)}$", "point-ignored", "Налалт зөв боловч шулуун $P$-г дайрахгүй.", "The slope is right, but the line does not pass through $P$.")],
             (f"Хөвч төвөөс хол байх тусам богино. $P$-г дайрсан хөвчүүдээс $CP$-д перпендикуляр нь хамгийн хол. $CP$-ийн налалт ${rat(s)}$, перпендикуляр шулууных ${rat(m)}$. $P{pt(*p)}$ цэгийг орлуулахад {L(m)}.",
              f"The farther a chord is from the centre, the shorter it is. Among the chords through $P$ the one perpendicular to $CP$ is the farthest. The slope of $CP$ is ${rat(s)}$, so the slope of the line is ${rat(m)}$. With the point $P{pt(*p)}$ we get {L(m)}."),
             ("$P$-г дайрсан аль хөвч төвөөс хамгийн хол байх вэ?", "Which chord through $P$ is the farthest from the centre?"), [f"Eq(({m})*({s}), -1)", f"Eq(({m})*({p[0]}) + ({b}), {p[1]})"],
             fig=gr(*c, r * r, points=[(*c, "C"), (*p, "P")]))


@H.kind("reverse", 3, [((-3, 0), (2, 1), 1, 3), ((-2, -2), (3, 2), 1, 2), ((4, -4), (-2, 2), 1, 3)])
def _(s, u, r, k):
    a, b = (s[0] + u[0], s[1] + u[1]), (s[0] + k * u[0], s[1] + k * u[1])
    R_ = k * r
    assert (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 > (r + R_) ** 2 and max(map(abs, b)) + R_ <= 6
    inner = (Q(k * a[0] + b[0], k + 1), Q(k * a[1] + b[1], k + 1))
    mid = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    sw = (Q(k * b[0] - a[0], k - 1), Q(k * b[1] - a[1], k - 1))
    q = lambda p: f"${pt(*p)}$"
    return P("Зурагт бага тойргийг том тойрогт буулгадаг, эерэг коэффициенттой гомотет бий. Энэ гомотетын төвийн координатыг олоорой.",
             "In the figure there is a dilation with a positive scale factor that takes the small circle to the large one. Find the coordinates of the centre of this dilation.",
             q(s), [w(q(mid), "midpoint", "Энэ нь хоёр төвийн дундаж цэг.", "That is the midpoint of the two centres."), w(q(inner), "between", "Энэ цэгээс харахад хоёр тойрог эсрэг талд байна. Эерэг коэффициенттой гомотетод тэд нэг талд байх ёстой.", "Seen from this point the circles are on opposite sides. With a positive scale factor they must be on the same side."),
                    w(q(sw), "wrong-side", "Энэ цэг том тойргийн цаад талд байна. Гомотетын төв бага тойрогт ойр байх ёстой.", "This point is beyond the large circle. The centre of the dilation must be nearer to the small circle.")],
             (f"Радиусууд ${r}$ ба ${R_}$ тул коэффициент ${k}$. Бага тойргийн төв ${pt(*a)}$, том тойргийнх ${pt(*b)}$. Гомотетын төв $S$ бол $S$-ээс том тойргийн төв хүртэлх шилжилт бага тойргийн төв хүртэлхээс ${k}$ дахин их. Хоёр төвийн хоорондох шилжилт ${pt(b[0]-a[0], b[1]-a[1])}$ нь $S$-ээс ${pt(*a)}$ хүртэлх шилжилтээс ${k-1}$ дахин их. Иймд тэр шилжилт ${pt(*u)}$, $S$ нь {q(s)}.".replace("ээс $1$ дахин их. Иймд", "тэй тэнцүү. Иймд") if k > 2 else
              f"Радиусууд ${r}$ ба ${R_}$ тул коэффициент ${k}$. Бага тойргийн төв ${pt(*a)}$, том тойргийнх ${pt(*b)}$. Гомотетын төв $S$ бол $S$-ээс том тойргийн төв хүртэлх шилжилт бага тойргийн төв хүртэлхээс ${k}$ дахин их. Тэгвэл бага тойргийн төв нь $S$ ба том тойргийн төвийн дундаж цэг. Шилжилт ${pt(*u)}$ тул $S$ нь {q(s)}.",
              f"The radii are ${r}$ and ${R_}$, so the scale factor is ${k}$. The small circle has centre ${pt(*a)}$ and the large one ${pt(*b)}$. If $S$ is the centre of the dilation, the step from $S$ to the large centre is ${k}$ times the step to the small centre. The step ${pt(b[0]-a[0], b[1]-a[1])}$ between the two centres is then ${k-1}$ times the step from $S$ to ${pt(*a)}$. So that step is ${pt(*u)}$ and $S$ is {q(s)}." if k > 2 else
              f"The radii are ${r}$ and ${R_}$, so the scale factor is ${k}$. The small circle has centre ${pt(*a)}$ and the large one ${pt(*b)}$. If $S$ is the centre of the dilation, the step from $S$ to the large centre is ${k}$ times the step to the small centre. So the small centre is halfway between $S$ and the large centre. The step is ${pt(*u)}$ and $S$ is {q(s)}."),
             ("Радиусуудын харьцаа коэффициентийг өгнө. Гомотетын төв хоёр тойргийн төвтэй нэг шулуун дээр оршино.", "The ratio of the radii gives the scale factor. The centre of the dilation is on one line with the two centres."),
             [f"Eq({s[i]} + {k}*(({a[i]}) - ({s[i]})), {b[i]})" for i in (0, 1)], fig=gr(*a, r * r, more=[cir(*b, R_)], points=[a, b]))


@H.kind("multi-step", 3, [(13, 7), (25, 13), (5, 3)])
def _(r2, c):
    y = sp.symbols("y")
    lo, hi = [int(v) for v in sorted(sp.solve(y ** 2 + y + c - r2, y))]
    a, b = int(sqrt(hi + c)), int(sqrt(lo + c))
    assert a * a == hi + c and b * b == lo + c and a * a + hi * hi == r2 == b * b + lo * lo
    h = hi - lo
    S_ = (a + b) * h
    return P(f"$x^2 + y^2 = {r2}$ тойрог ба $y = x^2 - {c}$ парабол дөрвөн цэгт огтлолцоно. Эдгээр цэг нэг трапецын оройнууд болно. Трапецын талбайг олоорой.", f"The circle $x^2 + y^2 = {r2}$ and the parabola $y = x^2 - {c}$ meet at four points. These points are the vertices of a trapezoid. Find its area.",
             n(S_), [w(2 * S_, "half-forgotten", "Сууриудын нийлбэрийг хагаслаагүй байна.", "The sum of the bases was not halved."), w(2 * a * h, "one-base", "Том суурийг өндрөөр үржүүлжээ. Энэ нь трапецыг багтаасан тэгш өнцөгт.", "The longer base was multiplied by the height. That is the rectangle around the trapezoid."), w(2 * b * h, "one-base", "Бага суурийг өндрөөр үржүүлжээ. Нөгөө суурь нь урт.", "The shorter base was multiplied by the height. The other base is longer.")],
             (f"Параболоос $x^2 = y + {c}$. Тойргийн тэгшитгэлд орлуулахад $y^2 + y + {c} = {r2}$, $y^2 + y - {r2-c} = 0$, $y = {hi}$ эсвэл $y = {lo}$. Харгалзах $x = \\pm {a}$ ба $x = \\pm {b}$. Сууриуд ${2*a}$ ба ${2*b}$, өндөр ${hi} - ({lo}) = {h}$. Талбай ${F(f'{2*a} + {2*b}', 2)} \\cdot {h} = {S_}$.",
              f"From the parabola $x^2 = y + {c}$. In the equation of the circle this gives $y^2 + y + {c} = {r2}$, $y^2 + y - {r2-c} = 0$, so $y = {hi}$ or $y = {lo}$. Then $x = \\pm {a}$ and $x = \\pm {b}$. The bases are ${2*a}$ and ${2*b}$, the height is ${hi} - ({lo}) = {h}$. The area is ${F(f'{2*a} + {2*b}', 2)} \\cdot {h} = {S_}$."),
             ("Параболын тэгшитгэлээс $x^2$-ыг $y$-ээр илэрхийлж, тойргийн тэгшитгэлд орлуулаарай.", "Write $x^2$ with $y$ from the equation of the parabola and put it into the equation of the circle."), [f"Eq({a}**2 + {hi}**2, {r2})", f"Eq({b}**2 + ({lo})**2, {r2})", f"Eq({a}**2 - {c}, {hi})", f"Eq({b}**2 - {c}, {lo})", f"Eq(({2*a}+{2*b})*{h}/2, {S_})"])


@H.kind("figure", 3, [(10, 5), (-15, 20), (20, -10)])
def _(a, b):
    r2 = Q(a * a * b * b, a * a + b * b)
    ab2 = a * a + b * b
    assert r2.q == 1
    r = sqrt(r2)
    A_, B_ = abs(a), abs(b)
    st = 5 if max(A_, B_) > 10 else 1
    E_ = lambda v: f"$x^2 + y^2 = {rat(v)}$"
    lo, hi = (-25, 25) if st == 5 else (-6, 12)
    g = plane(x=(lo, hi), y=(lo, hi), xStep=st, yStep=st, paths=[cir(0, 0, r)], lines=[(Q(-b, a), b)], points=[(a, 0, "A"), (0, b, "B")])
    return P("Зурагт төв нь координатын эх дээр байх тойрог $AB$ шулууныг шүргэнэ. $A$ ба $B$ нь шулууны тэнхлэгүүдтэй огтлолцсон цэг. Тойргийн тэгшитгэлийг $x^2 + y^2 = c$ хэлбэрээр бичээрэй, энд $c$ нь тоо.",
             "In the figure the circle with its centre at the origin is tangent to the line $AB$. $A$ and $B$ are the points where the line crosses the axes. Write the equation of the circle in the form $x^2 + y^2 = c$ with a number for $c$.",
             E_(r2), [w(E_(min(A_, B_) ** 2), "nearest-crossing", "Шулууны координатын эхэд хамгийн ойр цэг тэнхлэг дээр биш.", "The point of the line nearest to the origin is not on an axis."), w(E_(Q(ab2, 4)), "median-for-altitude", "$O$-оос $AB$-ийн дундаж цэг хүртэлх зайг авчээ. Радиус $AB$-д перпендикуляр байх ёстой.", "The distance from $O$ to the midpoint of $AB$ was used. The radius must be perpendicular to $AB$."), w(E_(ab2), "hypotenuse", "Энэ нь $AB^2$.", "That is $AB^2$."),
                      w(E_(Q(r2, 4)), "half-forgotten", "Гурвалжны талбайг $\\frac{1}{2} \\cdot OA \\cdot OB$, нөгөө талд $\\frac{1}{2}$-гүй бичжээ.", "The area had the factor $\\frac{1}{2}$ on one side only.")],
             (f"$OA = {A_}$, $OB = {B_}$, $AB^2 = {A_}^2 + {B_}^2 = {ab2}$. Радиус $r$ нь $OAB$ гурвалжны $AB$ талд буусан өндөр: ${F(1, 2)} \\cdot AB \\cdot r = {F(1, 2)} \\cdot {A_} \\cdot {B_}$. Иймд $r^2 = {F(f'({A_} {chr(92)}cdot {B_})^2', ab2)} = {rat(r2)}$. Тэгшитгэл: {E_(r2)}.",
              f"$OA = {A_}$, $OB = {B_}$ and $AB^2 = {A_}^2 + {B_}^2 = {ab2}$. The radius $r$ is the altitude of triangle $OAB$ to the side $AB$: ${F(1, 2)} \\cdot AB \\cdot r = {F(1, 2)} \\cdot {A_} \\cdot {B_}$. So $r^2 = {F(f'({A_} {chr(92)}cdot {B_})^2', ab2)} = {rat(r2)}$. The equation is {E_(r2)}."),
             ("$OAB$ гурвалжны талбайг хоёр янзаар бичээрэй.", "Write the area of triangle $OAB$ in two ways."), [f"Eq(Rational(({a}*({b}))**2, ({a})**2 + ({b})**2), {r2})"], fig=g)


@H.kind("explain", 3, [(10,), (20,), (30,)])
def _(N):
    g = [m for m in range(1, N + 1) if any(int(round(sqrt(m - a * a))) ** 2 == m - a * a for a in range(int(sqrt(m)) + 1))]
    v = len(g)
    pos = [m for m in range(1, N + 1) if any(b > 0 and b * b == m - a * a for a in range(1, 10) if m - a * a > 0 for b in [int(round(sqrt(m - a * a)))])]
    sq = [m for m in g if int(round(sqrt(m))) ** 2 == m]
    return P(f"$n$ нь $1$-ээс ${N}$ хүртэлх натурал тоо. $n$-ийн хэдэн утгад $x^2 + y^2 = n$ тойрог дээр хоёр координат нь хоёулаа бүхэл тоо байх цэг олдох вэ?", f"$n$ is a natural number from $1$ to ${N}$. For how many values of $n$ is there a point on the circle $x^2 + y^2 = n$ whose two coordinates are both integers?",
             n(v), [w(len(pos), "zero-forgotten", "Координатын нэг нь тэг байх цэгүүдийг орхижээ.", "The points with a coordinate equal to zero were left out."), w(len(sq), "axis-only", "Зөвхөн радиус нь бүхэл байх тойргуудыг тоолжээ.", "Only the circles with a whole-number radius were counted."), w(N - v, "opposite", "Энэ нь тийм цэггүй тойргуудын тоо.", "That is the number of circles without such a point.") if N - v != len(pos) else w(N, "all", "Жишээ нь $x^2 + y^2 = 3$ тойрогт тийм цэг алга.", "The circle $x^2 + y^2 = 3$, for example, has no such point."), w(N, "all", "Жишээ нь $x^2 + y^2 = 3$ тойрогт тийм цэг алга.", "The circle $x^2 + y^2 = 3$, for example, has no such point.")],
             (f"$n$ нь хоёр бүхэл тооны квадратын нийлбэр байх ёстой. Квадратууд: $0, 1, 4, 9, \\ldots$. Тэдгээрийг хосоор нь нэмэхэд ${N}$ хүртэл гарах тоонууд: {'$, $'.join(['$' + str(g[0])] + [str(m) for m in g[1:]])}$. Нийт ${v}$.",
              f"$n$ must be the sum of two squares of integers. The squares are $0, 1, 4, 9, \\ldots$. Adding them in pairs gives these numbers up to ${N}$: {'$, $'.join(['$' + str(g[0])] + [str(m) for m in g[1:]])}$. There are ${v}$ of them."),
             ("$0, 1, 4, 9, \\ldots$ тоонуудыг хос хосоор нь нэмж жагсаагаарай.", "List the sums of two numbers from $0, 1, 4, 9, \\ldots$"), [f"Eq({'+'.join('1' for _i in g)}, {v})", *[f"Eq({a}**2 + {int(round(sqrt(m - a*a)))}**2, {m})" for m in g for a in [next(a for a in range(10) if m - a * a >= 0 and int(round(sqrt(m - a * a))) ** 2 == m - a * a)]]])


WRONG = [
    (25, "x + 1", ["x^2 + (x + 1)^2 = 25", "x^2 + x^2 + 1 = 25", "2x^2 = 24", "x^2 = 12"], 2,
     ("$(x + 1)^2 = x^2 + 2x + 1$ тул $2x$ гишүүн алга болжээ. Зөв нь $2x^2 + 2x - 24 = 0$, шийд нь $x = 3$, $x = -4$.", "$(x + 1)^2 = x^2 + 2x + 1$, so the term $2x$ is missing. Correct is $2x^2 + 2x - 24 = 0$ with the solutions $x = 3$ and $x = -4$.")),
    (25, "x + 5", ["x^2 + (x + 5)^2 = 25", "2x^2 + 10x = 0", "2x + 10 = 0", "x = -5"], 3,
     ("Хоёр талыг $x$-д хуваахад $x = 0$ шийд алга болжээ. Зөв нь $2x(x + 5) = 0$, шийд нь $x = 0$, $x = -5$.", "Dividing by $x$ loses the solution $x = 0$. Correct is $2x(x + 5) = 0$ with the solutions $x = 0$ and $x = -5$.")),
    (13, "x - 1", ["x^2 + (x - 1)^2 = 13", "x^2 - x - 6 = 0", "(x - 3)(x + 2) = 0", "x = -3,\\ x = 2"], 4,
     ("$x - 3 = 0$ ба $x + 2 = 0$ тэгшитгэлээс $x = 3$, $x = -2$ гарна. Тэмдэг эсрэгээрээ болжээ.", "The equations $x - 3 = 0$ and $x + 2 = 0$ give $x = 3$ and $x = -2$. The signs are reversed.")),
]


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    r2, l, L, b, y = WRONG[i]
    X = sp.symbols("x")
    pr = lambda s: sp.sympify(__import__("re").sub(r"(\d)([x(])", r"\1*\2", s.replace("^", "**").replace(")(", ")*(")))
    sol = lambda t: set().union(*[set(sp.solve(sp.Eq(*map(pr, e.split(" = "))), X)) for e in t.split(",\\ ")])
    S0 = sol(L[0])
    assert [sol(t) == S0 for t in L].index(False) + 1 == b
    t = lambda h: table(h, [(f"${j + 1}$", f"${s}$") for j, s in enumerate(L)])
    return P(f"Сурагч $x^2 + y^2 = {r2}$ тойрог ба $y = {l}$ шулууны ерөнхий цэгүүдийн $x$ координатыг хүснэгтэд үзүүлснээр олов. Анхны алдаа гарсан мөрийн дугаарыг бичээрэй.{t(('Мөр', 'Бодолт'))}",
             f"A pupil looked for the $x$-coordinates of the common points of the circle $x^2 + y^2 = {r2}$ and the line $y = {l}$, as the table shows. Write the number of the line in which the first mistake appears.{t(('Line', 'Working'))}",
             n(b), [w(j, "later-line" if j > b else "right-line", *(("Энэ мөр өмнөхөөсөө зөв гарсан. Алдаа түүнээс өмнө байна.", "This line follows correctly from the one before it. The mistake is earlier.") if j > b else ("Энэ мөр зөв.", "This line is correct."))) for j in range(1, 5) if j != b],
             (f"Алдаа ${b}$ дугаар мөрд гарсан. {y[0]}", f"The mistake is in line ${b}$. {y[1]}"), ("Мөр бүрийг өмнөх мөрөөс нь өөрөө гаргаж үзээрэй.", "Work out every line yourself from the line before it."),
             [f"Eq(({sp.sstr(v)})**2 + ({l.replace('x', '(' + sp.sstr(v) + ')')})**2, {r2})" for v in S0])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Туслах радиус, хөвч эсвэл тэгш өнцгийг өөрөө олж зурна.", "Find and draw the helpful radius, chord or right angle yourself."),
         ("Тойргийн хэд хэдэн чанарыг нэг бодлогод нэгтгэх.", "Bring several properties of circles together in one problem."),
         ("Урт тооцооны өмнө нумыг шилжүүлэх, диаметр хайх, тэгш өнцөгт гурвалжин олох гэж оролдоорой.", "Before a long calculation try to move an arc, look for a diameter or find a right triangle."))


@X.kind("figure", 4, [(6, 8), (10, 24), (4, 2)])
def _(a, c):
    r = sp.sqrt(a * a + c * c) / 2
    k = 4 / float(r)
    ta, tc = 2 * degrees(asin(a / 2 / float(r))), 2 * degrees(asin(c / 2 / float(r)))
    near(ta + tc, 180)
    s = 74.0
    t = 205.0
    p = {"O": (0, 0), "A": at(t), "B": at(t - ta), "C": at(t - ta - s), "D": at(t - ta - s - tc)}
    near(dist(p["A"], p["B"]) / k, a), near(dist(p["C"], p["D"]) / k, c)
    u, v = (p["C"][0] - p["A"][0], p["C"][1] - p["A"][1]), (p["D"][0] - p["B"][0], p["D"][1] - p["B"][1])
    near(u[0] * v[0] + u[1] * v[1], 0)
    d2 = a * a + c * c
    lam = ((p["B"][0] - p["A"][0]) * -v[1] + (p["B"][1] - p["A"][1]) * v[0]) / (u[0] * -v[1] + u[1] * v[0])
    p["E"] = mix(p["A"], p["C"], lam)
    return P(f"Зурагт $ABCD$ дөрвөн өнцөгт тойрогт багтсан, $AC$ ба $BD$ диагональ нь перпендикуляр. $AB = {a}$, $CD = {c}$. Тойргийн радиусыг олоорой.", f"In the figure quadrilateral $ABCD$ is inscribed in a circle, and its diagonals $AC$ and $BD$ are perpendicular. $AB = {a}$ and $CD = {c}$. Find the radius of the circle.",
             n(r), [w(2 * r, "diameter", "Энэ нь диаметр.", "That is the diameter."), w(Q(a + c, 2), "mean", "Хоёр хөвчийн дундаж радиустай тэнцүү биш.", "The mean of the two chords is not the radius."), w(Q(max(a, c), 2), "chord-as-diameter", "Урт хөвчийг диаметр гэж авчээ.", "The longer chord was taken for a diameter."), w(a + c, "mean", "Энэ нь хоёр хөвчийн нийлбэр.", "That is the sum of the two chords.")],
             (f"Диагоналиудын хоорондох $90^\\circ$ өнцөг $AB$ ба $CD$ нумын нийлбэрийн хагас тул эдгээр нум нийлээд $180^\\circ$. $CD$ хөвчийг тойргийн дагуу эргүүлж $AB$-ийн $B$ үзүүрт залгавал хоёр хөвч хамтдаа хагас тойрог таслах бөгөөд тэдгээрийн хооронд $90^\\circ$ өнцөг үүснэ. Диаметр $\\sqrt{{{a}^2 + {c}^2}} = {sx(2*r)}$, радиус ${sx(r)}$.",
              f"The angle of $90^\\circ$ between the diagonals is half the sum of the arcs $AB$ and $CD$, so these arcs make $180^\\circ$ together. Turn the chord $CD$ round the circle until it starts at $B$, the end of $AB$. The two chords then cut off half of the circle, with an angle of $90^\\circ$ between them. The diameter is $\\sqrt{{{a}^2 + {c}^2}} = {sx(2*r)}$ and the radius is ${sx(r)}$."),
             ("$AB$ ба $CD$ нумын нийлбэр хэдэн градус вэ? Тэдгээрийг зэрэгцүүлж тавибал ямар дүрс гарах вэ?", "How many degrees are the arcs $AB$ and $CD$ together? What do you get if you put them side by side?"), [f"Eq((2*({sp.sstr(r)}))**2, {a}**2 + {c}**2)"],
             fig=draw(p, [circle("O", 4), *sides("AB", "BC", "CD", "DA", "AC", "BD"), ang("E", "A", "B", right=True)], show="ABCD", height=220))


@X.kind("figure", 4, [(16, 18, 5), (18, 25, Q(13, 2)), (25, 32, Q(17, 2))])
def _(a, b, r):
    x = 2 * r
    assert (a - x) ** 2 + (b - x) ** 2 == x * x
    s, q = 2 * (a + b), a * a + b * b
    o = s - x
    assert x * o == q and o > b
    k = 8 / b
    R_ = float(r) * k
    p = {"a": (0, 0), "b": (8, 0), "c": (8, a * k), "d": (0, a * k), "M": (R_, a * k - R_), "N": (8 - R_, R_)}
    near(dist(p["M"], p["N"]), 2 * R_)
    return P(f"Зурагт ${b} \\times {a}$ см тэгш өнцөгт дотор хоёр тэнцүү тойрог байна. Тойрог бүр тэгш өнцөгтийн хоёр талыг болон нөгөө тойргоо шүргэнэ. Тойргийн радиус хэдэн см вэ?", f"In the figure there are two equal circles in a rectangle of ${b} \\times {a}$ cm. Each circle touches two sides of the rectangle and the other circle. How many cm is the radius of the circles?",
             n(r), [w(o / 2, "other-root", "Энэ шийд тэгшитгэлд тохирох ч тийм тойрог тэгш өнцөгтөд багтахгүй.", "This root satisfies the equation, but such a circle does not fit in the rectangle."), w(x, "diameter", "Энэ нь диаметр.", "That is the diameter."), w(Q(b, 4), "side-by-side", "Тойргууд зэрэгцээ нэг эгнээнд байгаа мэт тооцжээ. Төвүүд нь ташуу байрлана.", "This takes the circles to lie in one row. Their centres are on a slant.")],
             (f"Диаметрийг $x$ гэе. Хоёр төвийн хоорондох зай $x$, хэвтээ зөрүү ${b} - x$, босоо зөрүү ${a} - x$. $({b} - x)^2 + ({a} - x)^2 = x^2$, эндээс $x^2 - {s}x + {q} = 0$, $x = {x}$ эсвэл $x = {o}$. $x < {a}$ тул $x = {x}$, радиус ${rat(r)}$ см.",
              f"Let $x$ be the diameter. The centres are $x$ apart, ${b} - x$ across and ${a} - x$ up. $({b} - x)^2 + ({a} - x)^2 = x^2$ gives $x^2 - {s}x + {q} = 0$, so $x = {x}$ or $x = {o}$. As $x < {a}$, $x = {x}$ and the radius is ${rat(r)}$ cm."),
             ("Төвүүдийг холбосон хэрчмийг гипотенуз болгосон тэгш өнцөгт гурвалжин зураарай.", "Draw a right triangle whose hypotenuse joins the two centres."), [f"Eq(({b}-{x})**2 + ({a}-{x})**2, {x}**2)"],
             fig=draw(p, [circle("M", R_), circle("N", R_), *sides("ab", "bc", "cd", "da")], height=190))


@X.kind("figure", 4, [(9, 20), (6, 4), (16, 15)])
def _(m, t):
    x = Q(-m, 2) + sp.sqrt(Q(m * m, 4) + t * t)
    assert x.is_Integer
    ab = x + m
    ac = sp.sqrt(m * ab)
    r = ac / 2
    assert sp.expand(ac ** 2 + t * t - ab ** 2) == 0
    p, k = fit({"C": (0, 0), "A": (0, float(ac)), "B": (t, 0), "l": (-float(r), 0)}, 9)
    p.pop("l")
    p["O"] = (0, float(r) * k)
    p["D"] = mix(p["A"], p["B"], m / float(ab))
    near(dist(p["O"], p["D"]), float(r) * k)
    return P(f"Зурагт $C$ өнцөг нь тэгш $ABC$ гурвалжны $AC$ катетыг диаметр болгон тойрог татжээ. Тойрог $AB$ гипотенузыг $D$ цэгт дахин огтолно. $AD = {m}$, $BC = {t}$. Тойргийн радиусыг олоорой.", f"In the figure triangle $ABC$ has its right angle at $C$, and a circle is drawn with the leg $AC$ as a diameter. It meets the hypotenuse $AB$ again at $D$. $AD = {m}$ and $BC = {t}$. Find the radius of the circle.",
             n(r), [w(ac, "diameter", "Энэ нь $AC$ диаметр.", "That is the diameter $AC$."), w(x, "stopped-early", "Энэ нь $BD$ хэрчмийн урт.", "That is the length of $BD$."), w(Q(ab, 2), "hypotenuse", "Энэ нь $AB$ гипотенузын хагас.", "That is half of the hypotenuse $AB$."), w(Q(m, 2), "wrong-chord", "$AD$ нь диаметр биш, хөвч.", "$AD$ is a chord, not a diameter.")],
             (f"$BC \\perp AC$ тул $BC$ нь шүргэгч, $BC^2 = BD \\cdot BA$. $BD = x$ гэвэл $x(x + {m}) = {t*t}$, $x = {x}$, $AB = {ab}$. $AC^2 = {ab}^2 - {t}^2 = {ab*ab - t*t}$, $AC = {sx(ac)}$, радиус ${sx(r)}$.",
              f"$BC \\perp AC$, so $BC$ is a tangent and $BC^2 = BD \\cdot BA$. Let $BD = x$. Then $x(x + {m}) = {t*t}$, $x = {x}$ and $AB = {ab}$. $AC^2 = {ab}^2 - {t}^2 = {ab*ab - t*t}$, $AC = {sx(ac)}$ and the radius is ${sx(r)}$."),
             ("$BC$ шулуун тойрогтой ямар харилцан байрлалтай вэ? $BD$-г үл мэдэгдэгч болгоорой.", "How does the line $BC$ lie to the circle? Take $BD$ as the unknown."), [f"Eq({x}*({x}+{m}), {t}**2)", f"Eq((2*({sp.sstr(r)}))**2, {m}*({m}+{x}))"],
             fig=draw(p, [circle("O", float(r) * k), *sides("AB", "BC", "CA"), ang("C", "A", "B", right=True)], show="ABCD", height=200))


@X.kind("explain", 4, [(12,), (10,), (8,)])
def _(N):
    from itertools import combinations
    v = sum(1 for t in combinations(range(N), 3) if any((b - a) % N == N // 2 for a in t for b in t))
    h = N // 2
    assert v == h * (N - 2)
    P_ = {f"p{i}": at(90 - 360 * i / N) for i in range(N)}
    return P(f"Зурагт тойргийг ${N}$ тэнцүү нумд хуваасан цэгүүдийг харуулав. Оройнууд нь эдгээр цэг дээр байх хэдэн өөр тэгш өнцөгт гурвалжин байх вэ?", f"The figure shows points that divide a circle into ${N}$ equal arcs. How many different right triangles have their vertices at these points?",
             n(v), [w(v // 2, "one-side", "Диаметрийн зөвхөн нэг талд байгаа цэгүүдийг авчээ.", "Only the points on one side of each diameter were used."), w(N * (N - 2), "counted-twice", "Диаметр бүрийг хоёр үзүүрээс нь хоёр удаа тоолжээ.", "Every diameter was counted twice, once from each end."), w(h, "diameters-only", "Энэ нь диаметрүүдийн тоо. Диаметр бүр олон гурвалжны гипотенуз болно.", "That is the number of diameters. Each of them is the hypotenuse of many triangles.")],
             (f"Тойрогт багтсан гурвалжны өнцөг $90^\\circ$ байхын тулд түүний тулсан нум $180^\\circ$, өөрөөр хэлбэл гипотенуз нь диаметр байна. Диаметр ${N} : 2 = {h}$ ширхэг. Гурав дахь оройг үлдсэн ${N} - 2 = {N-2}$ цэгийн аль ч дээр авч болно. ${h} \\cdot {N-2} = {v}$.",
              f"For an angle of $90^\\circ$ in an inscribed triangle its arc must be $180^\\circ$, so the hypotenuse is a diameter. There are ${N} : 2 = {h}$ diameters. The third vertex can be any of the other ${N} - 2 = {N-2}$ points. ${h} \\cdot {N-2} = {v}$."),
             ("Тойрогт багтсан тэгш өнцөгт гурвалжны гипотенуз ямар хэрчим байдаг вэ?", "What segment is the hypotenuse of a right triangle inscribed in a circle?"), [f"Eq({h}*({N}-2), {v})", f"Eq(binomial({N},3) - {sum(1 for t in combinations(range(N), 3) if not any((b - a) % N == h for a in t for b in t))}, {v})"],
             fig=draw({"O": (0, 0), **P_}, [circle("O", 4)], plain=list(P_), height=180))


@X.kind("modelling", 4, [(6, 12, 60), (4, 4 * sp.sqrt(2), 45), (9, 18, 60)])
def _(r, d, h):
    t = sp.sqrt(sp.Integer(d) ** 2 - r * r) if h == 60 else sp.Integer(r)
    assert sp.simplify(sp.cos(sp.pi * h / 180) * d - r) == 0 and sp.simplify(t ** 2 + r * r - d ** 2) == 0
    c = Q(180 - 2 * h, 180) * r
    assert c.q == 1
    k = 3 / r
    p = {"O": (0, 0), "A": (-float(d) * k, 0), "B": (float(d) * k, 0)}
    P_ = lambda v: "\\pi" if v == 1 else f"{rat(v)}\\pi"
    T2 = sx(2 * t)
    ans = f"${T2} + {P_(c)}$"
    big_ = P_(Q(r))
    return P(f"Зурагт ${r}$ м радиустай дугуй цөөрмийг дээрээс нь харуулав. $A$ ба $B$ цэг цөөрмийн төвийн хоёр талд, $AB$ шулуун төв $O$-г дайрна. $OA = OB = {sx(d)}$ м. $A$-аас $B$ хүртэл цөөрмийг тойрч явах хамгийн богино зам хэдэн метр вэ? Хариуг $\\pi$-тэй, хялбарчилсан хэлбэрээр яг бичээрэй.",
             f"The figure shows a round pond with radius ${r}$ m from above. $A$ and $B$ are on opposite sides of it, and the line $AB$ passes through the centre $O$. $OA = OB = {sx(d)}$ m. How many metres long is the shortest way from $A$ to $B$ around the pond? Give the exact answer in simplest form, with $\\pi$.",
             ans, [w(f"${sx(2*(d - r))} + {big_}$", "straight-to-edge", "Цөөрмийн эрэг рүү шулуун очоод хагас тойрог туулжээ. Шүргэгчээр явбал богино.", "This goes straight to the edge and then along half of the circle. Going along a tangent is shorter."),
                   w(f"${T2} + {big_}$", "whole-half", "Шүргэгчийн дараа хагас тойргийг бүтнээр нь туулах шаардлагагүй.", "After the tangent there is no need to walk half of the circle."), w(f"${T2}$", "arc-missed", "Хоёр шүргэх цэгийн хоорондох нумыг мартжээ.", "The arc between the two points of tangency was forgotten."), w(f"${sx(2*d)}$", "through-pond", "Энэ бол цөөрмийн дундуур гарах шулуун зам.", "That is the straight way through the pond.")],
             (f"Хамгийн богино зам шүргэгч, нум, шүргэгчээс тогтоно. Шүргэгчийн урт $\\sqrt{{OA^2 - r^2}} = {sx(t)}$. $T$ нь шүргэх цэг бол $OAT$ гурвалжны талуудын харьцаанаас $\\angle AOT = {h}^\\circ$. Нумын төв өнцөг $180^\\circ - 2 \\cdot {h}^\\circ = {180-2*h}^\\circ$, урт нь ${F(180-2*h, 360)} \\cdot 2\\pi \\cdot {r} = {P_(c)}$. Нийт {ans} м.",
              f"The shortest way is made of a tangent, an arc and a tangent. The tangent is $\\sqrt{{OA^2 - r^2}} = {sx(t)}$ m long. With $T$ the point of tangency, the ratio of the sides of triangle $OAT$ gives $\\angle AOT = {h}^\\circ$. The arc has the central angle $180^\\circ - 2 \\cdot {h}^\\circ = {180-2*h}^\\circ$ and the length ${F(180-2*h, 360)} \\cdot 2\\pi \\cdot {r} = {P_(c)}$. In all {ans} m."),
             ("$A$ ба $B$-ийн хооронд резин татаад цөөрмийг тойруулж чангалбал ямар хэлбэртэй болох вэ?", "Imagine a rubber band pulled tight from $A$ to $B$ around the pond. What shape does it take?"), [f"Eq(expand(({sp.sstr(t)})**2), {sp.sstr(sp.Integer(d)**2 - r*r if h == 60 else r*r)})", f"Eq(cos({h}*pi/180)*({sp.sstr(d)}), {r})", f"Eq(Rational({180-2*h},360)*2*{r}, {c})"],
             fig=draw(p, [circle("O", 3), seg("A", "B", dashed=True)], show="AOB", height=170))


PARTS = [A, B, C, D, E, FF, G, H, X]
