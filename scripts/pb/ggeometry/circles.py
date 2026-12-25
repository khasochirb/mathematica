# -*- coding: utf-8 -*-
"""Geometry · Circles.

Skill: read a circle through its arcs. Pass between a central angle, an arc, a
chord and an angle whose vertex is on, inside or outside the circle; use the
right angle at a point of tangency; find arc lengths and sector areas.
What goes wrong: an inscribed angle set equal to its arc, chords taken to grow
in step with arcs, the sum of arcs used outside the circle, the outside part of
a secant multiplied by the chord, the arc formula mixed with the area formula,
a second position forgotten.
Can do it: find the hidden equal angles, right triangles and similar triangles
in a figure with circles, and work out a length or an angle in several steps.

Lengths on chords and secants (part G) are worked out from similar triangles,
which the course has taught; the product rules are not assumed. Every figure is
computed from the given numbers and is to scale unless its statement says so.
"""
from math import acos, asin, atan, atan2, cos, degrees, hypot, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, circle, geo_fig, note, polygon, rat, seg, table

UNIT, PREFIX = "circles", "geo-cr"
TITLE = ("Тойрог", "Circles")
BLURB = ("Төв өнцөг ба нум, хөвч, тойрогт багтсан өнцөг ба дөрвөн өнцөгт, шүргэгч, огтлогч, хэрчмүүдийн хамаарал, нумын урт ба секторын талбай.",
         "Central angles and arcs, chords, inscribed angles and quadrilaterals, tangents, secants and their segments, arc length and sector area.")
MASTERY = {
    "skill": ("Тойрогтой холбоотой өнцгийг нумаар нь, хэрчмийг тэгш өнцөгт ба төстэй гурвалжнаар нь олж, нумын урт ба секторын талбайг бодно.",
              "Find angles from arcs, find segments from right and similar triangles, and work out arc lengths and sector areas."),
    "mistakes": [
        ("Тойрогт багтсан өнцгийг тулсан нумтай нь тэнцүү гэж авах.", "Setting an inscribed angle equal to its arc."),
        ("Нум хоёр дахин ихсэхэд хөвч нь мөн хоёр дахин уртсана гэж бодох.", "Thinking that a chord doubles when its arc doubles."),
        ("Орой нь тойргийн гадна байхад нумуудыг хасахын оронд нэмэх.", "Adding the arcs when the vertex is outside the circle, instead of subtracting."),
        ("Огтлогчийн гадна хэсгийг бүтэн хэрчмээр биш, хөвчөөр үржүүлэх.", "Multiplying the outside part of a secant by the chord instead of by the whole secant."),
        ("Нумын уртад дугуйн талбайн томьёог хэрэглэх.", "Using the area of the disc for the length of an arc."),
    ],
    "canDo": ("Зурагт нуугдсан тэнцүү өнцөг, тэгш өнцөгт ба төстэй гурвалжныг өөрөө олж, хэд хэдэн алхмаар өнцөг ба уртыг бодно.",
              "Find the hidden equal angles, right triangles and similar triangles in a figure, and reach an angle or a length in several steps."),
}
WHY.update({
    "wrong-word": ("Өөр өөр хэлбэртэй хэд хэдэн жишээ зурж шалгаарай.", "Draw examples of different shapes and test them."),
    "wrong-line": ("Энэ мөр үнэн. Мөр бүрийг зурагтай тулгаарай.", "That line is true. Compare every line with the figure."),
    "wrong-angle": ("Энэ өнцөг өөр нумд тулна.", "That angle stands on a different arc."),
    "wrong-order": ("Хөвч бүрийн уртыг олоод дахин жишээрэй.", "Find the length of every chord and compare again."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
R = 4.0
TH = "\\theta"


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def w(v, tag, mn=None, en=None):
    v = v if isinstance(v, (str, tuple)) else n(v)
    return (v, tag, (mn, en)) if mn else (v, tag)


def pi_(v):
    """v pi as printed."""
    v = Q(v)
    if v.q != 1:
        return F(f"{v.p if v.p != 1 else ''}\\pi", v.q)
    return "\\pi" if v == 1 else f"{v}\\pi"


def sq(v):
    """A simplified square root."""
    return sp.latex(sp.sqrt(v)).replace(" ", "")


def dg(v):
    return f"{rat(v)}^\\circ"


def mul(a, b):
    return f"{a} \\cdot {b}"


def lx(a, b):
    """ax + b"""
    return f"{'' if a == 1 else a}x" + (f" {'+' if b > 0 else '-'} {abs(b)}" if b else "")


def plain(t):
    return t.replace("-", "−")


def at(t, r=R, o=(0, 0)):
    return (o[0] + r * cos(radians(t)), o[1] + r * sin(radians(t)))


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def near(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (float(a), float(b))


def angle(v, a, b):
    """The angle a-v-b in degrees, measured from the drawing."""
    t = degrees(atan2(a[1] - v[1], a[0] - v[0]) - atan2(b[1] - v[1], b[0] - v[0])) % 360
    return min(t, 360 - t)


def meet(p, q, r, s):
    """Where the line pq meets the line rs."""
    a, b, c, e = q[0] - p[0], q[1] - p[1], s[0] - r[0], s[1] - r[1]
    t = ((r[0] - p[0]) * e - (r[1] - p[1]) * c) / (a * e - b * c)
    return (p[0] + a * t, p[1] + b * t)


def mix(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def foot(p, a, b):
    t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / dist(a, b) ** 2
    return mix(a, b, t)


def sides(*names, **kw):
    return [seg(s[0], s[1], **kw) for s in names]


def beside(pts, objs, notes):
    """notes: (p, q, side, text), text beside the middle of pq, on the left of p to q when side > 0."""
    for j, (p, q, side, text) in enumerate(notes):
        a, b = pts[p], pts[q]
        L = dist(a, b)
        o = side * (0.48 + 0.13 * (len(str(text)) - 1) * abs(b[1] - a[1]) / L)
        pts[f"n{j}"] = ((a[0] + b[0]) / 2 - (b[1] - a[1]) / L * o, (a[1] + b[1]) / 2 + (b[0] - a[0]) / L * o)
        objs.append(note(f"n{j}", text))


def wheel(on, objs, arcs=(), more=None, show="", notes=(), O=True, height=210):
    """A circle of radius 4 with points at the given degrees. arcs: (degree, text) written outside the circle."""
    pts = {"O": (0.0, 0.0), **{k: at(v) for k, v in on.items()}, **(more or {})}
    out = [circle("O", R), *objs]
    for i, (t, text) in enumerate(arcs):
        c, s_ = abs(cos(radians(t))), abs(sin(radians(t)))
        pts[f"w{i}"] = at(t, R + 0.35 + 0.19 * len(text) * c + 0.35 * s_)
        out.append(note(f"w{i}", text))
    beside(pts, out, notes)
    return geo_fig(pts, out, show=(["O"] if O else []) + list(on) + list(show), height=height)


def fit(pts, w_=9.0, h_=6.0):
    """Points shrunk evenly to the page, and the factor."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = min(w_ / max(max(xs) - min(xs), 1e-9), h_ / max(max(ys) - min(ys), 1e-9))
    return {i: (x * k, y * k) for i, (x, y) in pts.items()}, k


def two(a, b):
    return f"${rat(a)},\\ {rat(b)}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Төв өнцөг ба нум", "Central angles and arcs"),
         ("Төв өнцөг тулсан нумтайгаа тэнцүү. Бүтэн тойрог $360^\\circ$.", "A central angle equals its arc. The whole circle is $360^\\circ$."),
         ("Төв өнцгөөс нум, нумаас төв өнцгийг олох.", "Go from central angles to arcs and back."),
         ("Мэдэхгүй нумыг бүтэн буюу хагас тойргоос хасаж олно.", "Find an unknown arc by subtracting from the whole or half circle."))


@A.kind("figure", 1, [(40,), (64,), (76,)])
def _(t):
    v = Q(180 + t, 2)
    on = {"A": 180, "B": 0, "C": 180 - t, "D": (180 - t) / 2}
    return P(f"Зурагт $AB$ нь $O$ төвтэй тойргийн диаметр, $\\angle AOC = {t}^\\circ$. $CD$ нум $DB$ нумтай тэнцүү. $\\angle AOD$ хэдэн градус вэ?",
             f"In the figure $AB$ is a diameter of the circle with centre $O$, and $\\angle AOC = {t}^\\circ$. Arc $CD$ is equal to arc $DB$. How many degrees is $\\angle AOD$?",
             n(v), [w(180 - v, "other-part", "Энэ нь $\\angle DOB$.", "That is $\\angle DOB$."), w(180 - t, "other-part", "Энэ нь $\\angle COB$.", "That is $\\angle COB$."),
                    w(2 * t, "wrong-pair", "$\\angle COD$ нь $\\angle DOB$ өнцөгтэй тэнцүү, $\\angle AOC$ өнцөгтэй биш.", "$\\angle COD$ is equal to $\\angle DOB$, not to $\\angle AOC$.")],
             (f"$\\angle COB = 180^\\circ - {t}^\\circ = {180-t}^\\circ$. Тэнцүү нумд тулсан төв өнцгүүд тэнцүү тул $\\angle COD = {rat(180-v)}^\\circ$. $\\angle AOD = {t}^\\circ + {rat(180-v)}^\\circ = {rat(v)}^\\circ$.",
              f"$\\angle COB = 180^\\circ - {t}^\\circ = {180-t}^\\circ$. Equal arcs have equal central angles, so $\\angle COD = {rat(180-v)}^\\circ$. $\\angle AOD = {t}^\\circ + {rat(180-v)}^\\circ = {rat(v)}^\\circ$."),
             ("Эхлээд $\\angle COB$ өнцгийг олоорой.", "Find $\\angle COB$ first."), [f"Eq({t} + Rational(180-{t},2), {S(v)})"],
             fig=wheel(on, [*sides("AB", "OC", "OD"), ang("O", "A", "C", f"{t}°")]))


@A.kind("figure", 1, [((1, 20), (2, 10), (3, -30)), ((3, 5), (2, -15), (4, 10)), ((2, -20), (1, 50), (5, 10))])
def _(p, q, r):
    T = [p, q, r]
    sa, sb = sum(t[0] for t in T), sum(t[1] for t in T)
    x = Q(360 - sb, sa)
    v = [a * x + b for a, b in T]
    assert x.q == 1 and all(k > 0 for k in v) and v[2] == max(v)
    a0 = 150
    on = {"A": a0, "B": a0 - float(v[0]), "C": a0 - float(v[0] + v[1])}
    mids = [a0 - float(v[0]) / 2, a0 - float(v[0]) - float(v[1]) / 2, a0 + float(v[2]) / 2]
    s = sorted(v)
    return P("Зурагт $A$, $B$, $C$ цэг тойргийг гурван нумд хуваажээ. Нумуудыг градусаар өгөв. Хамгийн их нум хэдэн градус вэ?",
             "In the figure the points $A$, $B$ and $C$ divide a circle into three arcs, given in degrees. How many degrees is the largest arc?",
             n(v[2]), [w(x, "stopped-early", "Энэ нь $x$. Нумын илэрхийлэлд орлуулаарай.", "That is $x$. Put it into the expression for the arc."), w(s[0], "other-part", "Энэ нь хамгийн бага нум.", "That is the smallest arc."),
                       w(s[1], "other-part", "Энэ нь дунд хэмжээтэй нум.", "That is the middle arc.")],
             (f"Гурван нумын нийлбэр $360^\\circ$: ${lx(sa, sb)} = 360$, $x = {x}$. Нумууд ${s[0]}^\\circ$, ${s[1]}^\\circ$, ${s[2]}^\\circ$.", f"The three arcs add to $360^\\circ$: ${lx(sa, sb)} = 360$, $x = {x}$. The arcs are ${s[0]}^\\circ$, ${s[1]}^\\circ$, ${s[2]}^\\circ$."),
             ("Гурван нумын нийлбэрээр тэгшитгэл зохиогоорой.", "Write an equation for the sum of the three arcs."),
             ["Eq(" + " + ".join(f"({a}*{x}+({b}))" for a, b in T) + ", 360)", f"Eq({v[2]}, Max({v[0]},{v[1]},{v[2]}))"],
             fig=wheel(on, [], arcs=[(mids[i], plain(lx(*T[i]))) for i in range(3)], O=False, height=190))


@A.kind("modelling", 2, [(2, 20), (7, 10), (11, 40)])
def _(h, m):
    H, M = Q(30 * h) + Q(m, 2), 6 * m
    v = abs(H - M)
    assert v < 180 and v.q == 1 and h * 30 != M
    return P(f"Зүүтэй цаг ${h}$ цаг ${m}$ минутыг зааж байна. Цагийн зүү ба минутын зүүний хоорондох бага өнцөг хэдэн градус вэ?",
             f"A clock with hands shows ${h}$ hours ${m}$ minutes. How many degrees is the smaller angle between the hour hand and the minute hand?",
             n(v), [w(abs(Q(30 * h) - M), "hand-still", "Цагийн зүүг яг цагийн тоон дээр зогсож байгаа гэж үзжээ. Минут өнгөрөхөд тэр ч бас хөдөлнө.", "That takes the hour hand to stand exactly at the hour. It moves too as the minutes pass."),
                    w(360 - v, "reflex", "Энэ нь их өнцөг.", "That is the larger angle."), w(abs(Q(30 * h) - Q(m, 2) - M), "sign", "Цагийн зүү цагийн тооноос урагшилсан байна, ухраагүй.", "The hour hand has moved on past the hour, not back.")],
             (f"$12$ гэсэн тооноос хэмжвэл цагийн зүү ${h} \\cdot 30^\\circ + {m} \\cdot 0.5^\\circ = {rat(H)}^\\circ$, минутын зүү ${m} \\cdot 6^\\circ = {M}^\\circ$ эргэсэн. Ялгавар нь ${rat(v)}^\\circ$.",
              f"Measured from the number $12$, the hour hand has turned ${h} \\cdot 30^\\circ + {m} \\cdot 0.5^\\circ = {rat(H)}^\\circ$ and the minute hand ${m} \\cdot 6^\\circ = {M}^\\circ$. The difference is ${rat(v)}^\\circ$."),
             ("Цагийн зүү $1$ минутад хэдэн градус эргэдэг вэ?", "How many degrees does the hour hand turn in $1$ minute?"), [f"Eq(Abs(30*{h} + Rational({m},2) - 6*{m}), {rat(v)})"])


@A.kind("reverse", 2, [(5, 14, 2, 7), (4, 16, 3, 10), (3, 13, 1, 8)])
def _(p, q, i, j):
    st = Q(180, q - p)
    v = (j - i) * st
    assert st.q == 1 and v < 180
    return P(f"Тойргийг тэнцүү нумуудад хуваасан цэгүүдийг дарааллаар нь $1, 2, 3, \\ldots$ гэж дугаарлав. ${p}$ ба ${q}$ дугаартай цэг нэг диаметрийн хоёр үзүүр болжээ. ${i}$ ба ${j}$ дугаартай цэгт татсан хоёр радиусын хоорондох өнцөг хэдэн градус вэ?",
             f"Points that divide a circle into equal arcs are numbered $1, 2, 3, \\ldots$ in order. The points numbered ${p}$ and ${q}$ are the two ends of a diameter. How many degrees is the angle between the radii drawn to the points numbered ${i}$ and ${j}$?",
             n(v), [w((j - i + 1) * st, "off-by-one", "Цэгийг биш, цэгүүдийн хоорондох нумыг тоолно.", "Count the arcs between the points, not the points."), w(st, "stopped-early", "Энэ нь нэг жижиг нум.", "That is one small arc."),
                    w(v / 2, "halved", "Төв өнцөг тулсан нумтайгаа тэнцүү, хагас нь биш.", "A central angle equals its arc, not half of it.")],
             (f"Хагас тойрогт ${q} - {p} = {q-p}$ жижиг нум байна. Нэг нь ${F(dg(180), q-p)} = {st}^\\circ$. Хоёр цэгийн хооронд ${j} - {i} = {j-i}$ нум байгаа тул өнцөг ${j-i} \\cdot {st}^\\circ = {v}^\\circ$.",
              f"Half of the circle holds ${q} - {p} = {q-p}$ small arcs, so one is ${F(dg(180), q-p)} = {st}^\\circ$. There are ${j} - {i} = {j-i}$ arcs between the two points, so the angle is ${j-i} \\cdot {st}^\\circ = {v}^\\circ$."),
             ("Диаметрийн хоёр үзүүрийн хооронд хэдэн жижиг нум багтах вэ?", "How many small arcs are there between the two ends of the diameter?"), [f"Eq(Rational(180,{q}-{p})*({j}-{i}), {v})"])


@A.kind("figure", 2, [(35,), (28,), (55,)])
def _(a):
    v = 180 + 2 * a
    on = {"A": 180 + a, "B": -a, "C": 80}
    near(angle(at(180 + a), at(-a), (0, 0)), a)
    return P(f"Зурагт $A$, $B$, $C$ цэг $O$ төвтэй тойрог дээр оршино. $\\angle OAB = {a}^\\circ$ бол $C$ цэгийг агуулсан $AB$ нум хэдэн градус вэ?",
             f"In the figure $A$, $B$ and $C$ lie on the circle with centre $O$, and $\\angle OAB = {a}^\\circ$. How many degrees is the arc $AB$ that contains $C$?",
             n(v), [w(180 - 2 * a, "minor-arc", "Энэ нь $C$ цэгийг агуулаагүй нум.", "That is the arc without $C$."), w(180 - a, "one-angle", "$OAB$ гурвалжны $B$ орой дахь өнцгийг мартжээ.", "The angle at $B$ in triangle $OAB$ was left out."),
                    w(360 - 2 * a, "wrong-relation", f"${2*a}^\\circ$ нь $\\angle OAB$ ба $\\angle OBA$ өнцгийн нийлбэр. Нумыг $\\angle AOB$ өнцгөөр олно.", f"${2*a}^\\circ$ is $\\angle OAB$ and $\\angle OBA$ together. The arc comes from $\\angle AOB$.")],
             (f"$OA = OB$ тул $\\angle OBA = {a}^\\circ$, $\\angle AOB = 180^\\circ - 2 \\cdot {a}^\\circ = {180-2*a}^\\circ$. Бага нум ${180-2*a}^\\circ$, нөгөө нь $360^\\circ - {180-2*a}^\\circ = {v}^\\circ$.",
              f"$OA = OB$, so $\\angle OBA = {a}^\\circ$ and $\\angle AOB = 180^\\circ - 2 \\cdot {a}^\\circ = {180-2*a}^\\circ$. The smaller arc is ${180-2*a}^\\circ$ and the other is $360^\\circ - {180-2*a}^\\circ = {v}^\\circ$."),
             ("$OAB$ гурвалжны хоёр тал нь радиус.", "Two sides of triangle $OAB$ are radii."), [f"Eq(360 - (180 - 2*{a}), {v})"],
             fig=wheel(on, [*sides("OA", "OB", "AB"), ang("A", "O", "B", f"{a}°")]))


@A.kind("open", 3, [(4, 10), (3, 13), (5, 17)])
def _(a, b):
    i, o = Q(a + b, 2), Q(b - a, 2)
    return P(f"Тойрог дээр оршихгүй $P$ цэгээс тойргийн цэгүүд хүртэлх хамгийн бага зай ${a}$ см, хамгийн их зай ${b}$ см. Тойргийн радиус хэдэн см байж болох вэ? Боломжит хоёр утгыг бичээрэй.",
             f"A point $P$ is not on a circle. Its smallest distance to a point of the circle is ${a}$ cm and its largest is ${b}$ cm. How many cm can the radius of the circle be? Write both possible values.",
             two(o, i), [w(i, "one-of-two", "$P$ цэг тойргийн гадна бас байж болно.", "$P$ can also be outside the circle."), w(o, "one-of-two", "$P$ цэг тойргийн дотор бас байж болно.", "$P$ can also be inside the circle."),
                         w(two(b - a, a + b), "diameter", "Эдгээр нь диаметрүүд. Радиус нь диаметрийн хагас.", "Those are the diameters. A radius is half of a diameter.")],
             (f"$P$ цэг ба төвөөр дайрсан шулуун татъя. $P$ дотор байвал диаметр ${a} + {b} = {a+b}$, радиус ${rat(i)}$ см. $P$ гадна байвал диаметр ${b} - {a} = {b-a}$, радиус ${rat(o)}$ см.",
              f"Draw the line through $P$ and the centre. If $P$ is inside, the diameter is ${a} + {b} = {a+b}$ and the radius ${rat(i)}$ cm. If $P$ is outside, the diameter is ${b} - {a} = {b-a}$ and the radius ${rat(o)}$ cm."),
             ("$P$ цэг тойргийн дотор ба гадна байх хоёр тохиолдлыг зураарай.", "Draw two cases: $P$ inside the circle and $P$ outside it."), [f"Eq(2*{S(i)} - {a}, {b})", f"Eq(2*{S(o)} + {a}, {b})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нум ба хөвч", "Arcs and chords"),
         ("Төвөөс хөвчид татсан перпендикуляр хөвчийг ба нумыг нь хагаслана.", "The perpendicular from the centre to a chord halves the chord and its arc."),
         ("Хөвчийн урт, төвөөс хөвч хүртэлх зай, радиусыг холбох.", "Connect the length of a chord, its distance from the centre and the radius."),
         ("Радиус, хагас хөвч, төвөөс хөвч хүртэлх зайгаар тэгш өнцөгт гурвалжин байгуулна.", "Build a right triangle from the radius, half of the chord and the distance from the centre."))


@B.kind("figure", 1, [(50, 110), (36, 160), (70, 90)])
def _(x, y):
    m = Q(360 - x - y, 2)
    v = m + x
    assert v < 180
    b = 90 + x / 2
    on = {"A": b + float(m), "B": b, "C": b - x, "D": b - x - float(m)}
    top = F(f"360 - {x} - {y}", 2)
    return P(f"Зурагт $O$ нь тойргийн төв, $AB = CD$. $BC$ нум ${x}^\\circ$, $DA$ нум ${y}^\\circ$ бол $\\angle AOC$ хэдэн градус вэ?", f"In the figure $O$ is the centre of the circle and $AB = CD$. Arc $BC$ is ${x}^\\circ$ and arc $DA$ is ${y}^\\circ$. How many degrees is $\\angle AOC$?",
             n(v), [w(m, "stopped-early", "Энэ нь $AB$ нум. $\\angle AOC$ нь $AC$ нумд тулна.", "That is arc $AB$. $\\angle AOC$ stands on arc $AC$."), w(v / 2, "halved", "Төв өнцөг тулсан нумтайгаа тэнцүү, хагас нь биш.", "A central angle equals its arc, not half of it."),
                    w(360 - x - y, "stopped-early", "Энэ нь $AB$ ба $CD$ нумын нийлбэр.", "That is arcs $AB$ and $CD$ together.")],
             (f"Тэнцүү хөвч тэнцүү нум таслана. $AB$ нум $= {top} = {rat(m)}^\\circ$. $AC$ нум $= {rat(m)}^\\circ + {x}^\\circ = {rat(v)}^\\circ$, төв өнцөг түүнтэй тэнцүү.",
              f"Equal chords cut off equal arcs. Arc $AB$ $= {top} = {rat(m)}^\\circ$. Arc $AC$ $= {rat(m)}^\\circ + {x}^\\circ = {rat(v)}^\\circ$, and the central angle equals it."),
             ("$AB$ ба $CD$ хөвчийн таслах нумууд ямар хамааралтай вэ?", "How are the arcs of the chords $AB$ and $CD$ related?"), [f"Eq(2*({S(v)} - {x}) + {x} + {y}, 360)"],
             fig=wheel(on, [seg("A", "B", ticks=2), seg("C", "D", ticks=2), *sides("OA", "OC")], arcs=[(90, f"{x}°"), (270, f"{y}°")]))


@B.kind("figure", 2, [(4, 9), (5, 20), (9, 16)])
def _(a, b):
    h = int(sqrt(a * b))
    assert h * h == a * b
    v, r, m = 2 * h, Q(a + b, 2), Q(b - a, 2)
    k = R / float(r)
    M = (0, float(m) * k)
    A_, B_ = (-h * k, M[1]), (h * k, M[1])
    near(dist(A_, (0, 0)), R)
    return P(f"Зурагт $O$ төвтэй тойргийн $CD$ диаметр $AB$ хөвчид перпендикуляр бөгөөд түүнийг $M$ цэгт огтолно. $CM = {a}$, $MD = {b}$ бол $AB$ хөвчийн уртыг олоорой.",
             f"In the figure the diameter $CD$ of the circle with centre $O$ is perpendicular to the chord $AB$ and meets it at $M$. $CM = {a}$ and $MD = {b}$. Find the length of the chord $AB$.",
             n(v), [w(h, "half-chord", "Энэ нь $AM$, хөвчийн хагас.", "That is $AM$, half of the chord."), w(a + b, "diameter", "Энэ нь диаметр. $AB$ хөвч түүнээс богино.", "That is the diameter. The chord $AB$ is shorter."), w(b - a, "wrong-relation", "Энэ нь $MD$ ба $CM$ хэрчмийн ялгавар.", "That is the difference of $MD$ and $CM$.")],
             (f"$OA = {F(f'{a} + {b}', 2)} = {rat(r)}$, $OM = {rat(r)} - {a} = {rat(m)}$. $AM = \\sqrt{{OA^2 - OM^2}} = \\sqrt{{{a*b}}} = {h}$. Диаметр хөвчийг хагаслах тул $AB = {v}$.",
              f"$OA = {F(f'{a} + {b}', 2)} = {rat(r)}$ and $OM = {rat(r)} - {a} = {rat(m)}$. $AM = \\sqrt{{OA^2 - OM^2}} = \\sqrt{{{a*b}}} = {h}$. The diameter halves the chord, so $AB = {v}$."),
             ("Радиусыг олоод $OMA$ тэгш өнцөгт гурвалжныг авч үзээрэй.", "Find the radius, then look at the right triangle $OMA$."), [f"Eq(2*sqrt({S(r)}**2 - {S(m)}**2), {v})"],
             fig=wheel({"C": 90, "D": 270}, [*sides("CD", "AB"), ang("M", "A", "D", right=True)], more={"M": M, "A": A_, "B": B_}, show="MAB"))


@B.kind("modelling", 2, [(24, 6), (16, 4), (30, 9)])
def _(c, h):
    r = (Q(c * c, 4) + h * h) / (2 * h)
    assert r.q == 1 and r > h
    k = 8 / c
    rr, t = float(r) * k, degrees(asin(c / 2 / float(r)))
    pts = {"M": (0, (float(r) - h) * k), "K": (0, rr)}
    N = 24  # the arc in short steps: its centre is far below and would stretch the figure
    for i in range(N + 1):
        pts[f"a{i}"] = at(90 + t - 2 * t * i / N, rr)
    near(dist(pts["a0"], pts[f"a{N}"]), c * k)
    objs = [*[seg(f"a{i}", f"a{i+1}") for i in range(N)], seg("a0", f"a{N}"), seg("M", "K"), ang("M", "K", f"a{N}", right=True)]
    pts |= {"low": (0, pts["M"][1] - 0.45), "side": (-0.35, (pts["M"][1] + rr) / 2)}
    objs += [note("low", c), note("side", h)]
    return P(f"Археологич дугуй тавагны хагархай олжээ. Зурагт түүний захын нумыг харуулав. Нумын үзүүрүүдийг холбосон хэрчим ${c}$ см, уг хэрчмийн дундаж цэгээс нум хүртэлх өндөр ${h}$ см. Бүтэн тавагны радиус хэдэн см байсан бэ?",
             f"An archaeologist found a piece of a round plate. The figure shows the arc of its rim. The segment joining the ends of the arc is ${c}$ cm long, and the height from its midpoint to the arc is ${h}$ cm. How many cm was the radius of the whole plate?",
             n(r), [w(Q(c, 2), "half-chord", "Энэ нь хэрчмийн хагас.", "That is half of the segment."), w(2 * r, "diameter", "Энэ нь диаметр.", "That is the diameter."), w(r - h, "stopped-early", "Энэ нь төвөөс хэрчим хүртэлх зай.", "That is the distance from the centre to the segment.")],
             (f"Радиус $r$ бол төвөөс хэрчим хүртэлх зай $r - {h}$. $r^2 = {c//2}^2 + (r - {h})^2$, эндээс ${2*h}r = {c*c//4 + h*h}$, $r = {r}$.", f"With the radius $r$, the centre is $r - {h}$ from the segment. $r^2 = {c//2}^2 + (r - {h})^2$, so ${2*h}r = {c*c//4 + h*h}$ and $r = {r}$."),
             ("Радиусыг $r$ гээд төвөөс хэрчим хүртэлх зайг $r$-ээр илэрхийлээрэй.", "Call the radius $r$ and write the distance from the centre to the segment with it."), [f"Eq({r}**2, Rational({c},2)**2 + ({r}-{h})**2)"],
             fig=geo_fig(pts, objs, height=140))


@B.kind("compare", 2, [(10, 16, 5, 60, "EF < AB < CD"), (13, 24, 6, 90, "EF < CD < AB"), (5, 8, 2, 120, "AB < EF < CD")])
def _(r, ab, d, t, key):
    L2 = {"AB": ab * ab, "CD": 4 * (r * r - d * d), "EF": r * r * {60: 1, 90: 2, 120: 3}[t]}
    o = sorted(L2, key=L2.get)
    assert " < ".join(o) == key and len(set(L2.values())) == 3
    T = lambda h, e: table(h, [["$AB$", e[0]], ["$CD$", e[1]], ["$EF$", e[2]]])
    mn = T(["Хөвч", "Өгөгдсөн"], [f"урт нь ${ab}$ см", f"төвөөс ${d}$ см зайд", f"${t}^\\circ$ нум таслана"])
    en = T(["Chord", "Given"], [f"${ab}$ cm long", f"${d}$ cm from the centre", f"cuts off an arc of ${t}^\\circ$"])
    bad = [" < ".join(o[::-1]), " < ".join([o[1], o[0], o[2]]), " < ".join([o[0], o[2], o[1]])]
    chain = " < ".join(str(L2[i]) for i in o)
    return P(f"${r}$ см радиустай тойргийн гурван хөвчийн тухай хүснэгтэд өгөв. Хөвчүүдийг богиноос урт руу нь $<$ тэмдгээр жагсааж бичээрэй." + mn,
             f"The table describes three chords of a circle with radius ${r}$ cm. Write the chords from the shortest to the longest, with the sign $<$ between them." + en,
             f"${key}$", [w(f"${b}$", "wrong-order") for b in bad],
             (f"$AB = {ab}$. $CD = 2\\sqrt{{{r}^2 - {d}^2}} = {sq(L2['CD'])}$. ${t}^\\circ$ төв өнцөгтэй адил хажуут гурвалжнаас $EF = {sq(L2['EF'])}$. Уртуудын квадрат: ${chain}$.",
              f"$AB = {ab}$. $CD = 2\\sqrt{{{r}^2 - {d}^2}} = {sq(L2['CD'])}$. From the isosceles triangle with central angle ${t}^\\circ$, $EF = {sq(L2['EF'])}$. The squares of the lengths: ${chain}$."),
             ("Хөвч бүрийн уртыг олоорой. Язгууртай тоонуудыг квадратаар нь жишиж болно.", "Find the length of each chord. Square roots can be compared by their squares."),
             [f"Lt({L2[o[0]]}, {L2[o[1]]})", f"Lt({L2[o[1]]}, {L2[o[2]]})", f"Eq(4*({r}**2-{d}**2), {L2['CD']})", f"Eq((2*{r}*sin(pi*{t}/360))**2, {L2['EF']})"])


@B.kind("find-the-mistake", 2, [(60, 6, 2), (60, 5, 3), (90, 4, 2)])
def _(t, r, k):
    T = k * t
    ch = lambda g: {60: sq(r * r), 90: sq(2 * r * r), 120: sq(3 * r * r), 180: str(2 * r)}[g]
    c, key = ch(t), ch(T)
    claim = sp.latex(k * sp.sqrt(r * r * {60: 1, 90: 2}[t])).replace(" ", "")
    if T == 120:
        bad = [w(f"${sp.latex(sp.sqrt(3) * r / 2).replace(' ', '')}$", "half-chord", "Энэ нь хөвчийн хагас.", "That is half of the chord."), w(f"${ch(90)}$", "other-chord", "Энэ нь $90^\\circ$ нумын хөвч.", "That is the chord of an arc of $90^\\circ$.")]
        why = (f"$OA = OB = {r}$, $\\angle AOB = 120^\\circ$ гурвалжны суурь ${key}$.", f"The triangle with $OA = OB = {r}$ and $\\angle AOB = 120^\\circ$ has base ${key}$.")
    else:
        bad = [w(f"${ch(120)}$", "other-chord", "Энэ нь $120^\\circ$ нумын хөвч.", "That is the chord of an arc of $120^\\circ$."), w(r, "radius", "Энэ нь радиус. $180^\\circ$ нумын хөвч нь диаметр.", "That is the radius. The chord of an arc of $180^\\circ$ is a diameter.")]
        why = (f"$180^\\circ$ нумын хөвч нь диаметр: $2 \\cdot {r} = {key}$.", f"The chord of an arc of $180^\\circ$ is a diameter: $2 \\cdot {r} = {key}$.")
    base = ("адил талт", "an equilateral") if t == 60 else ("тэгш өнцөгт", "a right-angled")
    return P(f"Тойргийн ${t}^\\circ$ нумын хөвч ${c}$ см. Бат «${T}^\\circ$ нум ${k}$ дахин их тул хөвч нь ${k} \\cdot {c} = {claim}$ см» гэжээ. Энэ буруу. ${T}^\\circ$ нумын хөвч хэдэн см вэ? Бүхэл биш бол язгуураар бичээрэй.",
             f"In a circle the chord of an arc of ${t}^\\circ$ is ${c}$ cm long. Bat says “an arc of ${T}^\\circ$ is ${k}$ times as large, so its chord is ${k} \\cdot {c} = {claim}$ cm”. This is wrong. How many cm long is the chord of an arc of ${T}^\\circ$? Write a square root if it is not a whole number.",
             f"${key}$", [w(f"${claim}$", "chord-proportional", "Хөвч нумтайгаа ижил дахин уртасдаггүй.", "A chord does not grow in the same ratio as its arc."), *bad],
             (f"${t}^\\circ$ нумын хөвч ба хоёр радиус {base[0]} гурвалжин үүсгэх тул радиус ${r}$ см. " + why[0], f"The chord of the ${t}^\\circ$ arc and two radii form {base[1]} triangle, so the radius is ${r}$ cm. " + why[1]),
             ("Эхлээд радиусыг олоорой.", "Find the radius first."), [f"Eq((2*{r}*sin(pi*{T}/360))**2, {sp.sympify(4*r*r*{120: Q(3,4), 180: 1}[T])})", f"Eq((2*{r}*sin(pi*{t}/360))**2, {r*r*{60: 1, 90: 2}[t]})"])


@B.kind("open", 3, [(13, 10, 24), (10, 12, 16), (25, 30, 48)])
def _(r, a, b):
    x, y = int(sqrt(r * r - a * a / 4)), int(sqrt(r * r - b * b / 4))
    return P(f"Тойргийн радиус ${r}$ см. Түүний ${a}$ см ба ${b}$ см урттай хоёр хөвч параллель. Хөвчүүдийн хоорондох зай хэдэн см байж болох вэ? Боломжит бүх утгыг бичээрэй.",
             f"A circle has radius ${r}$ cm. Two of its chords, ${a}$ cm and ${b}$ cm long, are parallel. How many cm can the distance between the chords be? Write every possible value.",
             two(x - y, x + y), [w(x - y, "one-of-two", "Хөвчүүд төвийн хоёр талд бас байж болно.", "The chords can also be on opposite sides of the centre."), w(x + y, "one-of-two", "Хөвчүүд төвийн нэг талд бас байж болно.", "The chords can also be on the same side of the centre."),
                                 w(two(y, x), "stopped-early", "Эдгээр нь төвөөс хөвч бүр хүртэлх зай.", "Those are the distances from the centre to each chord.")],
             (f"Төвөөс хөвчүүд хүртэлх зай $\\sqrt{{{r}^2 - {a//2}^2}} = {x}$ ба $\\sqrt{{{r}^2 - {b//2}^2}} = {y}$. Төвийн нэг талд байвал ${x} - {y} = {x-y}$, хоёр талд нь байвал ${x} + {y} = {x+y}$.",
              f"The distances from the centre are $\\sqrt{{{r}^2 - {a//2}^2}} = {x}$ and $\\sqrt{{{r}^2 - {b//2}^2}} = {y}$. On the same side of the centre this gives ${x} - {y} = {x-y}$, on opposite sides ${x} + {y} = {x+y}$."),
             ("Төвөөс хөвч бүр хүртэлх зайг олоод хоёр байрлалыг зураарай.", "Find the distance from the centre to each chord and draw the two positions."), [f"Eq({x}**2 + Rational({a},2)**2, {r}**2)", f"Eq({y}**2 + Rational({b},2)**2, {r}**2)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тойрогт багтсан өнцөг", "Inscribed angles"),
         ("Тойрогт багтсан өнцөг тулсан нумынхаа хагастай тэнцүү.", "An inscribed angle is half of its arc."),
         ("Өнцөг ямар нумд тулж байгааг таньж, ижил нумд тулсан өнцгүүдийг ашиглах.", "See which arc an angle stands on and use angles on the same arc."),
         ("Өнцөг бүрийн тулсан нумыг эхэлж олоод дараа нь хагаслана.", "First find the arc of each angle, then halve it."))


@C.kind("stripped-drill", 1, [("ABCD", "CAD", "CBD", (150, 65, -10, 215)), ("KLMN", "LKM", "LNM", (120, 20, -60, 200)), ("PQRS", "PQS", "PRS", (165, 100, 0, 235))])
def _(q, g, key, deg):
    a, b, c, e = q
    pos = dict(zip(q, deg))
    x, v, z = g
    y = key[1]
    assert {x, v, y, z} == set(q) and {key[0], key[2]} == {x, z}
    near(angle(at(pos[v]), at(pos[x]), at(pos[z])), angle(at(pos[y]), at(pos[x]), at(pos[z])))
    L = (pos[z] - pos[x]) % 360
    side = [(pos[i] - pos[x]) % 360 for i in (v, y)]
    rel = "Gt" if side[0] > L else "Lt"
    bad = [f"{v}{x}{y}", f"{v}{z}{y}", f"{x}{z}{y}"]
    return P(f"Зурагт тойргийн ${a}$, ${b}$, ${c}$, ${e}$ цэгийг хөвчүүдээр холбожээ. $\\angle {g}$ өнцөгтэй ижил нумд тулсан, тойрогт багтсан нөгөө өнцгийг гурван үсгээр бичээрэй.",
             f"In the figure the points ${a}$, ${b}$, ${c}$ and ${e}$ of a circle are joined by chords. Write, with three letters, the other inscribed angle that stands on the same arc as $\\angle {g}$.",
             f"$\\angle {key}$", [w(f"$\\angle {o}$", "wrong-angle") for o in bad],
             (f"$\\angle {g}$ нь ${x}{z}$ нумд тулна. Нумын хоёр үзүүрийг ${y}$ цэгтэй холбоход $\\angle {key}$ гарна. Хоёр өнцөг нэг нумын хагас тул тэнцүү.",
              f"$\\angle {g}$ stands on arc ${x}{z}$. Joining the two ends of that arc to ${y}$ gives $\\angle {key}$. Both angles are half of the same arc, so they are equal."),
             (f"$\\angle {g}$ өнцгийн орой биш хоёр үсэг нумын үзүүрүүдийг заана.", f"The two letters of $\\angle {g}$ that are not its vertex name the ends of the arc."),
             [f"{rel}({s_}, {L})" for s_ in side], fig=wheel(pos, sides(a + b, b + c, c + e, e + a, a + c, b + e), O=False))


@C.kind("figure", 1, [((1, 10), (3, -5)), ((2, -5), (3, 14)), ((1, 24), (5, -18))])
def _(p, q):
    x = Q(q[1] - 2 * p[1], 2 * p[0] - q[0])
    i, c = p[0] * x + p[1], q[0] * x + q[1]
    assert x.q == 1 and c == 2 * i and c < 180
    on = {"A": 270 - float(c) / 2, "B": 270 + float(c) / 2, "C": 75}
    near(angle(at(75), at(on["A"]), at(on["B"])), i)
    return P(f"Зурагт $O$ нь тойргийн төв, $\\angle ACB = ({lx(*p)})^\\circ$, $\\angle AOB = ({lx(*q)})^\\circ$. $\\angle AOB$ хэдэн градус вэ?", f"In the figure $O$ is the centre of the circle, $\\angle ACB = ({lx(*p)})^\\circ$ and $\\angle AOB = ({lx(*q)})^\\circ$. How many degrees is $\\angle AOB$?",
             n(c), [w(i, "other-part", "Энэ нь $\\angle ACB$.", "That is $\\angle ACB$."), w(x, "stopped-early", "Энэ нь $x$. Өнцгийн илэрхийлэлд орлуулаарай.", "That is $x$. Put it into the expression for the angle."),
                    w(180 - c, "wrong-relation", "Энэ нь $AOB$ гурвалжны нөгөө хоёр өнцгийн нийлбэр.", "That is the other two angles of triangle $AOB$ together.")],
             (f"Хоёр өнцөг ижил $AB$ нумд тулна: ${lx(*q)} = 2({lx(*p)})$. $x = {x}$, $\\angle AOB = {c}^\\circ$.", f"Both angles stand on the same arc $AB$: ${lx(*q)} = 2({lx(*p)})$. $x = {x}$ and $\\angle AOB = {c}^\\circ$."),
             ("Ижил нумд тулсан төв өнцөг багтсан өнцгөөс хэд дахин их вэ?", "How many times as large as the inscribed angle is the central angle on the same arc?"), [f"Eq({q[0]}*{x}+({q[1]}), 2*({p[0]}*{x}+({p[1]})))", f"Eq({q[0]}*{x}+({q[1]}), {c})"],
             fig=wheel(on, [*sides("CA", "CB", "OA", "OB"), ang("C", "A", "B"), ang("O", "A", "B")]))


@C.kind("figure", 2, [(24,), (37,), (52,)])
def _(t):
    v = 90 - t
    on = {"A": 180, "B": 0, "C": 2 * t, "D": 248}
    near(angle(at(248), at(180), at(2 * t)), v)
    near(angle(at(180), at(0), at(2 * t)), t)
    return P(f"Зурагт $AB$ нь тойргийн диаметр, $\\angle BAC = {t}^\\circ$. $\\angle ADC$ хэдэн градус вэ?", f"In the figure $AB$ is a diameter of the circle and $\\angle BAC = {t}^\\circ$. How many degrees is $\\angle ADC$?",
             n(v), [w(t, "wrong-arc", "$\\angle BAC$ ба $\\angle ADC$ өөр нумд тулна.", "$\\angle BAC$ and $\\angle ADC$ stand on different arcs."), w(180 - 2 * t, "not-halved", "Энэ нь $AC$ нум. Багтсан өнцөг нь түүний хагас.", "That is arc $AC$. The inscribed angle is half of it."),
                    w(90, "wrong-arc", "$AC$ диаметр биш тул $\\angle ADC$ тэгш өнцөг биш.", "$AC$ is not a diameter, so $\\angle ADC$ is not a right angle.")],
             (f"$BC$ хөвчийг татъя. $AB$ диаметр тул $\\angle ACB = 90^\\circ$, $\\angle ABC = 90^\\circ - {t}^\\circ = {v}^\\circ$. $\\angle ADC$ ба $\\angle ABC$ ижил $AC$ нумд тулах тул $\\angle ADC = {v}^\\circ$.",
              f"Draw the chord $BC$. $AB$ is a diameter, so $\\angle ACB = 90^\\circ$ and $\\angle ABC = 90^\\circ - {t}^\\circ = {v}^\\circ$. $\\angle ADC$ and $\\angle ABC$ stand on the same arc $AC$, so $\\angle ADC = {v}^\\circ$."),
             ("$BC$ хөвчийг нэмж зураарай.", "Draw the chord $BC$ too."), [f"Eq((180 - 2*{t})/Integer(2), {v})"],
             fig=wheel(on, [*sides("AB", "AC", "AD", "DC"), ang("A", "B", "C", f"{t}°")], O=False))


@C.kind("find-the-mistake", 2, [(3,), (2,), (4,)])
def _(k):
    L = {1: "OA = OB", 2: "\\angle OAB = \\angle OBA", 3: "\\angle AOC = \\angle OAB + \\angle OBA", 4: "\\angle AOC = 2 \\cdot \\angle ABC"}
    L[k] = {2: "\\angle OAB = \\angle AOB", 3: "\\angle AOC = 180^\\circ - \\angle OAB - \\angle OBA", 4: "\\angle ABC = 2 \\cdot \\angle AOC"}[k]
    fix = {2: ("$OA = OB$ үед $AB$ талын хоёр үзүүр дэх өнцөг тэнцүү: $\\angle OAB = \\angle OBA$.", "When $OA = OB$, the angles at the two ends of side $AB$ are equal: $\\angle OAB = \\angle OBA$."),
           3: ("Баруун тал нь $\\angle AOB$ өнцгийг өгнө. Гадаад өнцөг нь $\\angle AOC = \\angle OAB + \\angle OBA$.", "The right-hand side gives $\\angle AOB$. The exterior angle is $\\angle AOC = \\angle OAB + \\angle OBA$."),
           4: ("Төв өнцөг нь багтсан өнцгөөс хоёр дахин их, эсрэгээрээ биш: $\\angle AOC = 2 \\cdot \\angle ABC$.", "The central angle is twice the inscribed angle, not the other way round: $\\angle AOC = 2 \\cdot \\angle ABC$.")}[k]
    T = lambda h: table(h, [[f"${i}$", f"${L[i]}$"] for i in L])
    return P("Зурагт $BC$ нь $O$ төвтэй тойргийн диаметр. $\\angle ABC$ нь $AC$ нумд тулсан төв өнцгийн хагас болохыг нотолсон тэмдэглэлийн нэг мөр буруу. Буруу мөрийн дугаарыг бичээрэй." + T(["Мөр", "Тэнцэтгэл"]),
             "In the figure $BC$ is a diameter of the circle with centre $O$. The notes prove that $\\angle ABC$ is half of the central angle on arc $AC$, but one line is wrong. Write the number of the wrong line." + T(["Line", "Equality"]),
             n(k), [w(i, "wrong-line") for i in L if i != k], fix,
             ("Мөр бүрийг $OAB$ гурвалжны өнцгүүдтэй тулгаарай.", "Compare every line with the angles of triangle $OAB$."), None,
             fig=wheel({"A": 62, "B": 180, "C": 0}, sides("BC", "BA", "OA")))


@C.kind("figure", 2, [(9, "ADF"), (10, "BGD"), (12, "AEH")])
def _(N, g):
    L = "ABCDEFGHIJKL"[:N]
    i, v, j = [L.index(c) for c in g]
    st = (j - i) % N
    if (v - i) % N < st:
        st = N - st
    r = Q(180 * st, N)
    one = Q(360, N)
    assert r.q == 1
    pos = {c: 90 + 360 / N * k for k, c in enumerate(L)}
    near(angle(at(pos[g[1]]), at(pos[g[0]]), at(pos[g[2]])), r)
    return P(f"Зурагт тойрогт багтсан зөв ${N}$ өнцөгт байна. $\\angle {g}$ хэдэн градус вэ?", f"The figure shows a regular polygon with ${N}$ sides inscribed in a circle. How many degrees is $\\angle {g}$?",
             n(r), [w(2 * r, "not-halved", f"Энэ нь $\\angle {g}$ өнцгийн тулсан нум. Багтсан өнцөг нь түүний хагас.", f"That is the arc on which $\\angle {g}$ stands. The inscribed angle is half of it."), w(180 - r, "wrong-arc", f"$\\angle {g}$ өнцгийн орой байгаа нумыг авчээ. Нөгөө нумыг нь авна.", f"The arc that holds the vertex of $\\angle {g}$ was used. Take the other arc."),
                    w(Q(180 * (N - 2), N), "whole-angle", "Энэ нь олон өнцөгтийн бүтэн дотоод өнцөг.", "That is a whole interior angle of the polygon."), w(r + one / 2, "off-by-one", "Оройг биш, оройн хоорондох нумыг тоолно.", "Count the arcs between the vertices, not the vertices.")],
             (f"Оройнууд тойргийг ${rat(one)}^\\circ$ байх ${N}$ тэнцүү нумд хуваана. $\\angle {g}$ өнцгийн тулсан нумд ${st}$ ийм нум байна: ${st} \\cdot {rat(one)}^\\circ = {rat(2*r)}^\\circ$. Өнцөг ${F(dg(2*r), 2)} = {r}^\\circ$.",
              f"The vertices divide the circle into ${N}$ equal arcs of ${rat(one)}^\\circ$. The arc of $\\angle {g}$ holds ${st}$ of them: ${st} \\cdot {rat(one)}^\\circ = {rat(2*r)}^\\circ$. The angle is ${F(dg(2*r), 2)} = {r}^\\circ$."),
             ("Нэг талын таслах нумыг олоод өнцөг хэдэн ийм нумд тулж байгааг тоолоорой.", "Find the arc of one side and count how many of them the angle stands on."), [f"Eq(Rational(360,{N})*{st}/2, {r})"],
             fig=wheel(pos, [polygon(*L), *sides(g[0] + g[1], g[1] + g[2]), ang(g[1], g[0], g[2])], O=False, height=230))


@C.kind("figure", 3, [(50, 70), (64, 48), (36, 82)])
def _(a, b):
    v = b + a // 2
    c = 180 - a - b
    pB = 270 - a
    on = {"B": pB, "D": 270, "C": 270 + a, "A": pB - 2 * c}
    near(angle(at(on["B"]), at(on["A"]), at(270)), v)
    near(angle(at(on["B"]), at(on["A"]), at(on["C"])), b)
    near(angle(at(on["A"]), at(on["B"]), at(on["C"])), a)
    return P(f"Зурагт $ABC$ гурвалжны $A$ өнцгийн биссектрис гурвалжныг багтаасан тойргийг $D$ цэгт огтолжээ. $\\angle BAC = {a}^\\circ$, $\\angle ABC = {b}^\\circ$ бол $\\angle ABD$ хэдэн градус вэ?",
             f"In the figure the bisector of the angle at $A$ of triangle $ABC$ meets the circle around the triangle at $D$. $\\angle BAC = {a}^\\circ$ and $\\angle ABC = {b}^\\circ$. How many degrees is $\\angle ABD$?",
             n(v), [w(b + a, "not-halved", "$\\angle CBD$ нь $\\angle BAC$ өнцгийн хагастай тэнцүү.", "$\\angle CBD$ equals half of $\\angle BAC$, not all of it."), w(180 - v, "other-part", "Энэ нь $\\angle ACD$.", "That is $\\angle ACD$."),
                    w(b, "part-for-whole", "Энэ нь $\\angle ABC$. $\\angle CBD$ өнцгийг нэмнэ.", "That is $\\angle ABC$. $\\angle CBD$ has to be added.")],
             (f"$\\angle CBD$ ба $\\angle CAD$ ижил $CD$ нумд тулах тул $\\angle CBD = {F(dg(a), 2)} = {a//2}^\\circ$. $\\angle ABD = {b}^\\circ + {a//2}^\\circ = {v}^\\circ$.",
              f"$\\angle CBD$ and $\\angle CAD$ stand on the same arc $CD$, so $\\angle CBD = {F(dg(a), 2)} = {a//2}^\\circ$. $\\angle ABD = {b}^\\circ + {a//2}^\\circ = {v}^\\circ$."),
             ("$\\angle CBD$ өнцөгтэй ижил нумд тулсан өнцгийг олоорой.", "Find an angle that stands on the same arc as $\\angle CBD$."), [f"Eq({b} + Rational({a},2), {v})"],
             fig=wheel(on, [*sides("AB", "BC", "CA", "AD", "BD"), ang("A", "B", "D", arcs=1), ang("A", "D", "C", arcs=1)], O=False))


@C.kind("figure", 3, [(30, 8), (45, 6), (60, 5)])
def _(t, r):
    k2 = {30: 1, 45: 2, 60: 3}[t]
    ab = sq(k2 * r * r)
    on = {"A": 270 - t, "B": 270 + t, "C": 105}
    near(angle(at(105), at(270 - t), at(270 + t)), t)
    near(dist(at(270 - t), at(270 + t)) / R, sqrt(k2))
    tri_ = {30: ("$AOB$ гурвалжин адил талт", "triangle $AOB$ is equilateral"), 45: ("$AOB$ гурвалжин тэгш өнцөгт, адил хажуут: $AB = OA\\sqrt{2}$", "triangle $AOB$ is right-angled and isosceles: $AB = OA\\sqrt{2}$"),
            60: ("$AOB$ гурвалжинд $AB = OA\\sqrt{3}$", "in triangle $AOB$, $AB = OA\\sqrt{3}$")}[t]
    return P(f"Зурагт $ABC$ гурвалжин $O$ төвтэй тойрогт багтсан. $\\angle ACB = {t}^\\circ$, $AB = {ab}$. Тойргийн радиусыг олоорой.", f"In the figure triangle $ABC$ is inscribed in a circle with centre $O$. $\\angle ACB = {t}^\\circ$ and $AB = {ab}$. Find the radius of the circle.",
             n(r), [w(2 * r, "diameter", "Энэ нь диаметр.", "That is the diameter."), w(Q(r, 2), "halved", "Энэ нь радиусын хагас.", "That is half of the radius."),
                    w(3 * r, "wrong-relation", f"$\\angle AOB = {2*t}^\\circ$ байх $AOB$ гурвалжнаас олоорой.", f"Work from triangle $AOB$ with $\\angle AOB = {2*t}^\\circ$.")],
             (f"$\\angle AOB = 2 \\cdot {t}^\\circ = {2*t}^\\circ$, $OA = OB$. Иймд {tri_[0]}. $OA = {r}$.", f"$\\angle AOB = 2 \\cdot {t}^\\circ = {2*t}^\\circ$ and $OA = OB$. So {tri_[1]}. $OA = {r}$."),
             ("$OA$, $OB$ радиусыг татаад $\\angle AOB$ өнцгийг олоорой.", "Draw the radii $OA$ and $OB$ and find $\\angle AOB$."), [f"Eq((2*{r}*sin(pi*{t}/180))**2, {k2*r*r})"],
             fig=wheel(on, [*sides("AB", "BC", "CA"), ang("C", "A", "B", f"{t}°")]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тойрогт багтсан дөрвөн өнцөгт", "Quadrilaterals in a circle"),
         ("Тойрогт багтсан дөрвөн өнцөгтийн эсрэг өнцгүүдийн нийлбэр $180^\\circ$.", "Opposite angles of a quadrilateral inscribed in a circle add to $180^\\circ$."),
         ("Эсрэг өнцгүүд ба диагоналийн үүсгэсэн тэнцүү өнцгийг ашиглах.", "Use opposite angles and the equal angles made by the diagonals."),
         ("Эсрэг хоёр өнцөг хамтдаа бүтэн тойрогт тулах тул нийлбэр нь $360^\\circ$ нумын хагас.", "Two opposite angles together stand on the whole circle, so they add to half of $360^\\circ$."))


@D.kind("reverse", 1, [(2, 3, 7), (3, 7, 6), (4, 5, 8)])
def _(a, b, c):
    k = Q(180, a + c)
    v = 180 - b * k
    assert k.q == 1 and 0 < v < 180
    return P(f"$ABCD$ дөрвөн өнцөгт тойрогт багтжээ. $\\angle A : \\angle B : \\angle C = {a} : {b} : {c}$ бол $\\angle D$ хэдэн градус вэ?", f"Quadrilateral $ABCD$ is inscribed in a circle, and $\\angle A : \\angle B : \\angle C = {a} : {b} : {c}$. How many degrees is $\\angle D$?",
             n(v), [w(b * k, "other-part", "Энэ нь $\\angle B$. $\\angle D$ нь түүний эсрэг өнцөг.", "That is $\\angle B$. $\\angle D$ is the angle opposite it."), w(c * k, "other-part", "Энэ нь $\\angle C$.", "That is $\\angle C$."),
                    w(k, "stopped-early", "Энэ нь харьцааны нэг хэсэг.", "That is one part of the ratio.")],
             (f"$\\angle A + \\angle C = {a}k + {c}k = 180^\\circ$, $k = {k}^\\circ$. $\\angle B = {b} \\cdot {k}^\\circ = {b*k}^\\circ$, $\\angle D = 180^\\circ - {b*k}^\\circ = {v}^\\circ$.", f"$\\angle A + \\angle C = {a}k + {c}k = 180^\\circ$, so $k = {k}^\\circ$. $\\angle B = {b} \\cdot {k}^\\circ = {b*k}^\\circ$ and $\\angle D = 180^\\circ - {b*k}^\\circ = {v}^\\circ$."),
             ("Аль хоёр өнцөг эсрэг байрласан бэ?", "Which two angles are opposite each other?"), [f"Eq(({a}+{c})*{k}, 180)", f"Eq({b}*{k} + {v}, 180)"])


@D.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Адил хажуут трапецын дөрвөн оройгоор нэг тойрог татаж болох уу?", "Can one circle be drawn through the four vertices of an isosceles trapezoid?"),
          ("Ромбын дөрвөн оройгоор нэг тойрог татаж болох уу?", "Can one circle be drawn through the four vertices of a rhombus?"),
          ("Тэгш өнцөггүй параллелограммын дөрвөн оройгоор нэг тойрог татаж болох уу?", "Can one circle be drawn through the four vertices of a parallelogram that has no right angle?")][i]
    why = [("Суурь дээрх өнцгүүд тэнцүү, хажуу талын хоёр өнцгийн нийлбэр $180^\\circ$. Тиймээс эсрэг өнцгүүдийн нийлбэр үргэлж $180^\\circ$.", "The base angles are equal and the two angles along a leg add to $180^\\circ$. So opposite angles always add to $180^\\circ$."),
           ("Ромбын эсрэг өнцгүүд тэнцүү. Нийлбэр нь $180^\\circ$ байхын тулд бүгд $90^\\circ$ байх ёстой. Тэгвэл ромб квадрат болно.", "Opposite angles of a rhombus are equal. They add to $180^\\circ$ only when all are $90^\\circ$, and then the rhombus is a square."),
           ("Параллелограммын эсрэг өнцгүүд тэнцүү. Аль нь ч $90^\\circ$ биш тул нийлбэр нь $180^\\circ$ болохгүй.", "Opposite angles of a parallelogram are equal. None of them is $90^\\circ$, so they cannot add to $180^\\circ$.")][i]
    # a rhombus that is a rectangle is a square, so "for a rectangle only" would be true for it
    only = ("зөвхөн диагональ нь тэнцүү биш үед", "only when the diagonals are unequal") if i == 1 else ("зөвхөн тэгш өнцөгт үед", "for a rectangle only")
    bad = [w(x, "wrong-word") for j, x in enumerate(WORDS) if j != i] + [w(only, "wrong-word")]
    return P(st[0] + " «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", st[1] + " Answer with always, sometimes or never.",
             WORDS[i], bad, why, ("Эсрэг хоёр өнцгийн нийлбэрийг шалгаарай.", "Check the sum of two opposite angles."), None)


@D.kind("figure", 2, [(7, 24, 25, 15, 20), (15, 20, 25, 7, 24), (39, 52, 65, 25, 60)])
def _(ab, bc, ac, cd, ad):
    assert ab * ab + bc * bc == ac * ac == cd * cd + ad * ad
    b_, d_ = degrees(2 * asin(ab / ac)), degrees(2 * asin(ad / ac))
    on = {"A": 180, "C": 0, "B": 180 - b_, "D": 180 + d_}
    near(dist(at(0), at(on["D"])) / (2 * R), cd / ac)
    return P(f"Зурагт $AC$ нь тойргийн диаметр. $AB = {ab}$, $BC = {bc}$, $CD = {cd}$ бол $AD$ хөвчийн уртыг олоорой.", f"In the figure $AC$ is a diameter of the circle. $AB = {ab}$, $BC = {bc}$ and $CD = {cd}$. Find the length of the chord $AD$.",
             n(ad), [w(ac, "stopped-early", "Энэ нь $AC$ диаметр.", "That is the diameter $AC$."), w(ab + bc - cd, "wrong-relation", "Талуудыг нэмж хасахгүй. $\\angle D$ тэгш өнцөг гэдгийг ашиглана.", "The sides cannot simply be added and subtracted. Use that $\\angle D$ is a right angle."),
                     w(ac - cd, "wrong-relation", "$ACD$ тэгш өнцөгт гурвалжны катет нь гипотенуз ба нөгөө катетын ялгавар биш.", "In the right triangle $ACD$ a leg is not the hypotenuse minus the other leg.")],
             (f"$\\angle B = \\angle D = 90^\\circ$. $AC = \\sqrt{{{ab}^2 + {bc}^2}} = {ac}$, $AD = \\sqrt{{{ac}^2 - {cd}^2}} = {ad}$.", f"$\\angle B = \\angle D = 90^\\circ$. $AC = \\sqrt{{{ab}^2 + {bc}^2}} = {ac}$ and $AD = \\sqrt{{{ac}^2 - {cd}^2}} = {ad}$."),
             ("Диаметрт тулсан багтсан өнцөг хэдэн градус вэ?", "How many degrees is an inscribed angle on a diameter?"), [f"Eq({ab}**2 + {bc}**2, {cd}**2 + {ad}**2)"],
             fig=wheel(on, sides("AB", "BC", "CD", "DA", "AC"), notes=[("A", "B", -1, ab), ("B", "C", -1, bc), ("C", "D", -1, cd)], O=False))


@D.kind("figure", 2, [(25,), (31,), (22,)])
def _(t):
    v = 90 - 2 * t
    on = {"A": 180, "B": 0, "C": 2 * t, "D": 180 - 2 * t}
    near(angle(at(180), at(2 * t), at(180 - 2 * t)), v)
    return P(f"Зурагт $AB \\parallel CD$ байх $ABCD$ трапец тойрогт багтсан. $AB$ нь тойргийн диаметр, $\\angle BAC = {t}^\\circ$. $\\angle CAD$ хэдэн градус вэ?", f"In the figure the trapezoid $ABCD$ with $AB \\parallel CD$ is inscribed in a circle. $AB$ is a diameter of the circle and $\\angle BAC = {t}^\\circ$. How many degrees is $\\angle CAD$?",
             n(v), [w(90 - t, "part-for-whole", "Энэ нь $\\angle BAD$.", "That is $\\angle BAD$."), w(180 - 4 * t, "not-halved", "Энэ нь $CD$ нум. Багтсан өнцөг нь түүний хагас.", "That is arc $CD$. The inscribed angle is half of it."),
                    w(t, "wrong-arc", "$\\angle BAC$ нь $BC$ нумд, $\\angle CAD$ нь $CD$ нумд тулна. Тэр нумууд тэнцүү биш.", "$\\angle BAC$ stands on arc $BC$ and $\\angle CAD$ on arc $CD$. Those arcs are not equal.")],
             (f"$BC$ нум $= 2 \\cdot {t}^\\circ = {2*t}^\\circ$. $AB \\parallel CD$ тул $\\angle ACD = \\angle BAC$, иймд $AD$ нум мөн ${2*t}^\\circ$. $CD$ нум $= 180^\\circ - 2 \\cdot {2*t}^\\circ = {2*v}^\\circ$, $\\angle CAD = {v}^\\circ$.",
              f"Arc $BC$ $= 2 \\cdot {t}^\\circ = {2*t}^\\circ$. $AB \\parallel CD$ gives $\\angle ACD = \\angle BAC$, so arc $AD$ is ${2*t}^\\circ$ as well. Arc $CD$ $= 180^\\circ - 2 \\cdot {2*t}^\\circ = {2*v}^\\circ$ and $\\angle CAD = {v}^\\circ$."),
             ("$AB$ ба $CD$ параллель тул $AC$ огтлогч ямар тэнцүү өнцгүүд үүсгэх вэ?", "$AB$ and $CD$ are parallel. What equal angles does the transversal $AC$ make?"), [f"Eq((180 - 4*{t})/Integer(2), {v})"],
             fig=wheel(on, [*sides("AB", "BC", "CD", "DA", "AC"), ang("A", "B", "C", f"{t}°")], O=False))


def second(p, g, o, r):
    """The other point of the circle (o, r) on the line through p, a point of it, in direction g degrees."""
    d = (cos(radians(g)), sin(radians(g)))
    t = -2 * ((p[0] - o[0]) * d[0] + (p[1] - o[1]) * d[1])
    return (p[0] + d[0] * t, p[1] + d[1] * t)


@D.kind("figure", 3, [(75, -4), (68, 3), (104, 5)])
def _(t, g):
    o1, r1, o2, r2 = (-2.6, 0.0), 3.4, (2.2, 0.0), 3.1
    x = (r1 ** 2 - r2 ** 2 - o1[0] ** 2 + o2[0] ** 2) / (2 * (o2[0] - o1[0]))
    y = sqrt(r1 ** 2 - (x - o1[0]) ** 2)
    P_, Q_ = (x, y), (x, -y)
    A_, C_ = second(P_, g, o1, r1), second(P_, g, o2, r2)
    # turn the line through Q until the angle at A is t
    f = lambda q: angle(A_, second(Q_, q, o1, r1), P_) - t
    lo, hi = -35.0, 35.0
    assert f(lo) * f(hi) < 0, (f(lo), f(hi))
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    B_, D_ = second(Q_, lo, o1, r1), second(Q_, lo, o2, r2)
    near(angle(A_, B_, P_), t)
    near(angle(C_, P_, D_), 180 - t)
    assert A_[0] < P_[0] < C_[0] and B_[0] < Q_[0] < D_[0]
    v = 180 - t
    pts = {"u": o1, "v": o2, "P": P_, "Q": Q_, "A": A_, "B": B_, "C": C_, "D": D_}
    return P(f"Зурагт хоёр тойрог $P$, $Q$ цэгт огтлолцоно. $A$, $P$, $C$ цэг нэг шулуун дээр, $B$, $Q$, $D$ цэг нэг шулуун дээр оршино. $\\angle BAC = {t}^\\circ$ бол $\\angle ACD$ хэдэн градус вэ?",
             f"In the figure two circles meet at $P$ and $Q$. The points $A$, $P$, $C$ lie on one line and $B$, $Q$, $D$ on another. $\\angle BAC = {t}^\\circ$. How many degrees is $\\angle ACD$?",
             n(v), [w(t, "wrong-relation", "Энэ нь $\\angle PQD$. $\\angle PCD$ нь түүний эсрэг өнцөг.", "That is $\\angle PQD$. $\\angle PCD$ is the angle opposite it."), w(90, "wrong-relation", "Тэгш өнцөг гарах үндэслэл алга. Диаметр өгөөгүй.", "There is no reason for a right angle. No diameter is given."),
                    w(360 - 2 * t, "not-halved", "Энэ нь $\\angle ACD$ өнцгийн тулсан нум. Өнцөг нь түүний хагас.", "That is the arc on which $\\angle ACD$ stands. The angle is half of it.")],
             (f"$ABQP$ тойрогт багтсан тул $\\angle PQB = 180^\\circ - {t}^\\circ$, хамар өнцөг нь $\\angle PQD = {t}^\\circ$. $PQDC$ мөн тойрогт багтсан тул $\\angle PCD = 180^\\circ - {t}^\\circ = {v}^\\circ$.",
              f"$ABQP$ is inscribed in a circle, so $\\angle PQB = 180^\\circ - {t}^\\circ$, and next to it $\\angle PQD = {t}^\\circ$. $PQDC$ is inscribed too, so $\\angle PCD = 180^\\circ - {t}^\\circ = {v}^\\circ$."),
             ("$PQ$ хөвчийн хоёр талд тойрогт багтсан дөрвөн өнцөгт тус бүр нэг байна.", "There is one inscribed quadrilateral on each side of the chord $PQ$."), [f"Eq(180 - (180 - (180 - {t})), {v})"],
             fig=geo_fig(pts, [circle("u", r1), circle("v", r2), *sides("AC", "BD", "AB", "CD"), seg("P", "Q", dashed=True), ang("A", "B", "C", f"{t}°")], show="PQABCD", height=200))


@D.kind("figure", 3, [(50, 60), (62, 45), (48, 58)])
def _(a, c):
    b = 180 - a - c
    assert max(a, b, c) < 90
    k = 8.0
    B_, C_ = (0.0, 0.0), (k, 0.0)
    A_ = meet(B_, (cos(radians(b)), sin(radians(b))), C_, (k - cos(radians(c)), sin(radians(c))))
    E_, F_ = foot(B_, A_, C_), foot(C_, A_, B_)
    near(angle(E_, A_, F_), b)
    pts = {"A": A_, "B": B_, "C": C_, "E": E_, "F": F_}
    return P(f"Зурагт $ABC$ гурвалжны $BE$, $CF$ өндрийг татжээ. $\\angle BAC = {a}^\\circ$, $\\angle ACB = {c}^\\circ$ бол $\\angle AEF$ хэдэн градус вэ?",
             f"In the figure $BE$ and $CF$ are altitudes of triangle $ABC$. $\\angle BAC = {a}^\\circ$ and $\\angle ACB = {c}^\\circ$. How many degrees is $\\angle AEF$?",
             n(b), [w(c, "wrong-pair", "$\\angle ACB$ нь $\\angle AFE$ өнцөгтэй тэнцүү.", "$\\angle ACB$ equals $\\angle AFE$."), w(Q(180 - a, 2), "assumed-isosceles", "$AE = AF$ гэж үзжээ. Ингэж өгөөгүй.", "That assumes $AE = AF$, which is not given."),
                    w(180 - b, "other-part", "Энэ нь $\\angle CEF$.", "That is $\\angle CEF$.")],
             (f"$\\angle BEC = \\angle BFC = 90^\\circ$ тул $E$, $F$ цэг $BC$ диаметртэй тойрог дээр оршино. $BCEF$ тойрогт багтсан: $\\angle CEF = 180^\\circ - \\angle ABC$, тиймээс $\\angle AEF = \\angle ABC = 180^\\circ - {a}^\\circ - {c}^\\circ = {b}^\\circ$.",
              f"$\\angle BEC = \\angle BFC = 90^\\circ$, so $E$ and $F$ lie on the circle with diameter $BC$. $BCEF$ is inscribed in it: $\\angle CEF = 180^\\circ - \\angle ABC$, so $\\angle AEF = \\angle ABC = 180^\\circ - {a}^\\circ - {c}^\\circ = {b}^\\circ$."),
             ("$BC$ диаметртэй тойрог зурвал ямар цэгүүдээр дайрах вэ?", "Draw the circle with diameter $BC$. What points does it pass through?"), [f"Eq(180 - {a} - {c}, {b})"],
             fig=geo_fig(pts, [*sides("AB", "BC", "CA", "BE", "CF", "EF"), ang("E", "B", "C", right=True), ang("F", "C", "B", right=True)], show="ABCEF", height=210))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Тойргийн шүргэгч", "Tangents to a circle"),
         ("Шүргэх цэгт татсан радиус шүргэгчид перпендикуляр. Нэг цэгээс татсан хоёр шүргэгч тэнцүү.", "The radius to the point of tangency is perpendicular to the tangent. Two tangents from one point are equal."),
         ("Шүргэгч ба радиусын тэгш өнцгөөр, тэнцүү шүргэгчээр хэрчим ба өнцгийг олох.", "Find segments and angles from the right angle at the tangent and from equal tangents."),
         ("Төвөөс шүргэх цэг бүрд радиус татаад тэгш өнцөгт гурвалжныг хайна.", "Draw the radius to every point of tangency and look for right triangles."))


@E.kind("figure", 1, [(8, 12), (4, 8), (6, 12)])
def _(a, b):
    r = Q(b * b - a * a, 2 * a)
    assert r.q == 1
    k = R / float(r)
    g = degrees(acos(float(r) / float(r + a)))
    Pp = (float(r + a) * k, 0)
    near(dist(Pp, at(g)) / k, b)
    return P(f"Зурагт $PT$ нь $O$ төвтэй тойргийн шүргэгч, $T$ нь шүргэх цэг. $PO$ хэрчим тойргийг $B$ цэгт огтолно. $PB = {a}$, $PT = {b}$ бол тойргийн радиусыг олоорой.",
             f"In the figure $PT$ is a tangent of the circle with centre $O$, and $T$ is the point of tangency. The segment $PO$ meets the circle at $B$. $PB = {a}$ and $PT = {b}$. Find the radius of the circle.",
             n(r), [w(2 * r, "diameter", "Энэ нь диаметр.", "That is the diameter."), w(r + a, "other-part", "Энэ нь $PO$. $PB$ хэсгийг хасаагүй байна.", "That is $PO$. The part $PB$ was not taken away."), w(b - a, "wrong-relation", "$PT$ ба $PB$ хэрчмийн ялгавар радиус биш. Пифагорын теорем хэрэглээрэй.", "The difference of $PT$ and $PB$ is not the radius. Use the Pythagorean theorem.")],
             (f"$\\angle PTO = 90^\\circ$, $PO = r + {a}$. $(r + {a})^2 = r^2 + {b}^2$ буюу ${2*a}r = {b*b - a*a}$, $r = {r}$.", f"$\\angle PTO = 90^\\circ$ and $PO = r + {a}$. $(r + {a})^2 = r^2 + {b}^2$, that is ${2*a}r = {b*b - a*a}$, so $r = {r}$."),
             ("$OT$ радиусыг татаад $PO$ хэрчмийг $r$-ээр илэрхийлээрэй.", "Draw the radius $OT$ and write $PO$ with $r$."), [f"Eq(({r}+{a})**2, {r}**2 + {b}**2)"],
             fig=wheel({"T": g, "B": 0}, sides("PT", "PO"), more={"P": Pp}, show="P", notes=[("T", "P", 1, b), ("B", "P", -1, a)], height=180))


@E.kind("figure", 2, [(9, 11, 8), (10, 14, 12), (13, 15, 14)])
def _(c, a, b):
    v = Q(b + c - a, 2)
    assert v.q == 1
    p = Q(a + b + c, 2)
    x = (c * c + a * a - b * b) / (2 * a)
    A_, B_, C_ = (x, sqrt(c * c - x * x)), (0.0, 0.0), (float(a), 0.0)
    r = A_[1] * a / 2 / float(p)
    pts, k = fit({"A": A_, "B": B_, "C": C_, "I": (float(p - b), r), "D": mix(A_, B_, float(v) / c)})
    near(dist(pts["D"], pts["I"]), r * k)
    objs = [circle("I", r * k), *sides("AB", "BC", "CA")]
    return P(f"Зурагт $ABC$ гурвалжинд багтсан тойрог $AB$ талыг $D$ цэгт шүргэнэ. $AB = {c}$, $BC = {a}$, $AC = {b}$ бол $AD$ хэрчмийн уртыг олоорой.", f"In the figure the circle inscribed in triangle $ABC$ touches side $AB$ at $D$. $AB = {c}$, $BC = {a}$ and $AC = {b}$. Find the length of $AD$.",
             n(v), [w(c - v, "other-part", "Энэ нь $DB$.", "That is $DB$."), w(Q(c, 2), "assumed-midpoint", "$D$ нь $AB$ талын дундаж цэг гэж өгөөгүй.", "It is not given that $D$ is the midpoint of $AB$."), w(2 * v, "stopped-early", "Энэ нь $A$ оройгоос гарсан тэнцүү хоёр шүргэгчийн нийлбэр.", "That is the two equal tangents from $A$ together."), w(b - v, "other-part", "Энэ нь $C$ оройгоос шүргэх цэг хүртэлх хэсэг.", "That is the part from $C$ to a point of tangency.")],
             (f"$AD = x$ гэе. Тойрог $BC$ талыг $E$ цэгт шүргэнэ гэвэл $BE = BD = {c} - x$, $CE = {b} - x$. $({c} - x) + ({b} - x) = {a}$, эндээс $x = {v}$.", f"Let $AD = x$, and let the circle touch $BC$ at $E$. Then $BE = BD = {c} - x$ and $CE = {b} - x$. $({c} - x) + ({b} - x) = {a}$, so $x = {v}$."),
             ("$AD = x$ гээд бусад шүргэгчийг $x$-ээр илэрхийлээрэй.", "Let $AD = x$ and write the other tangents with $x$."), [f"Eq(({c}-{v}) + ({b}-{v}), {a})"],
             fig=geo_fig(pts, objs, show="ABCD", height=200))


def tangential(ts):
    """A quadrilateral around a circle whose vertices are ts away from the points of tangency."""
    lo, hi = 1e-6, 1e4
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if sum(atan(t / r) for t in ts) > pi else (lo, r)
    th, V = 200.0, []
    for t in ts:
        g = degrees(atan(t / r))
        V.append(at(th - g, hypot(r, t)))
        th -= 2 * g
    return r, V


@E.kind("figure", 2, [((3, 4, 6, 2), 5, ((1, 2), (2, 0), 8, 5)), ((5, 3, 4, 6), 4, ((2, 0), (1, 3), 10, 11)), ((2, 6, 5, 4), 3, (8, (3, 2), (4, -3), 6))])
def _(ts, x, ex):
    L = [ts[i] + ts[(i + 1) % 4] for i in range(4)]
    val = lambda e: e if isinstance(e, int) else e[0] * x + e[1]
    assert [val(e) for e in ex] == L and L[0] + L[2] == L[1] + L[3]
    tx = lambda e: str(e) if isinstance(e, int) else lx(*e)
    r, V = tangential(ts)
    pts, k = fit({**dict(zip("ABCD", V)), "I": (0, 0)}, 8, 5.6)
    near(dist(pts["A"], pts["B"]) / k, L[0])
    near(dist(pts["D"], pts["A"]) / k, L[3])
    objs = [circle("I", r * k), *sides("AB", "BC", "CD", "DA")]
    beside(pts, objs, [(a, b, 1.15, plain(tx(e))) for (a, b), e in zip(("AB", "BC", "CD", "DA"), ex)])
    s = sum(L)
    raw = lambda e: f"{e}" if isinstance(e, int) else f"({e[0]}*{x}+({e[1]}))"
    eq = f"{tx(ex[0])} + {tx(ex[2])} = {tx(ex[1])} + {tx(ex[3])}"
    return P("Зурагт $ABCD$ дөрвөн өнцөгтийн дөрвөн тал бүгд тойргийг шүргэнэ. Талуудын уртыг зурагт өгөв. Дөрвөн өнцөгтийн периметрийг олоорой.", "In the figure all four sides of quadrilateral $ABCD$ touch the circle. The lengths of the sides are given in the figure. Find the perimeter of the quadrilateral.",
             n(s), [w(Q(s, 2), "stopped-early", "Энэ нь эсрэг хоёр талын нийлбэр. Нөгөө хоёр тал үлджээ.", "That is the sum of two opposite sides. The other two sides are missing."), w(x, "stopped-early", "Энэ нь $x$.", "That is $x$."), w(s - L[1], "part-for-whole", "Энэ нь $BC$ талаас бусад гурван талын нийлбэр.", "That is the three sides other than $BC$ together.")],
             (f"Орой бүрээс гарсан хоёр шүргэгч тэнцүү тул $AB + CD = BC + AD$: ${eq}$, $x = {x}$. Талууд ${L[0]}$, ${L[1]}$, ${L[2]}$, ${L[3]}$, периметр ${s}$.",
              f"The two tangents from each vertex are equal, so $AB + CD = BC + AD$: ${eq}$, $x = {x}$. The sides are ${L[0]}$, ${L[1]}$, ${L[2]}$, ${L[3]}$ and the perimeter is ${s}$."),
             ("Орой бүрээс тэнцүү хоёр шүргэгч гарна. Эсрэг талуудын нийлбэрийг жишээрэй.", "Two equal tangents leave every vertex. Compare the sums of opposite sides."), [f"Eq({raw(ex[0])} + {raw(ex[2])}, {raw(ex[1])} + {raw(ex[3])})", f"Eq({' + '.join(raw(e) for e in ex)}, {s})"],
             fig=geo_fig(pts, objs, show="ABCD", height=210))


@E.kind("figure", 2, [(13, 5, 12), (10, 6, 8), (17, 8, 15)])
def _(d, r, t):
    k = R / r
    g = degrees(acos(r / d))
    Pp = (d * k, 0.0)
    f = 12.0
    A_, B_, C_ = at(g), at(-g), at(f)
    tl = (C_[0] - sin(radians(f)), C_[1] + cos(radians(f)))
    D_, E_ = meet(C_, tl, Pp, A_), meet(C_, tl, Pp, B_)
    near(dist(D_, C_), dist(D_, A_))
    near((dist(Pp, D_) + dist(D_, E_) + dist(E_, Pp)) / k, 2 * t)
    return P(f"Зурагт $P$ цэгээс $O$ төвтэй тойрогт $PA$, $PB$ шүргэгч татжээ. $DE$ хэрчим тойргийг $C$ цэгт шүргэнэ. Радиус ${r}$, $PO = {d}$ бол $PDE$ гурвалжны периметрийг олоорой.",
             f"In the figure $PA$ and $PB$ are tangents from $P$ to the circle with centre $O$. The segment $DE$ touches the circle at $C$. The radius is ${r}$ and $PO = {d}$. Find the perimeter of triangle $PDE$.",
             n(2 * t), [w(t, "stopped-early", "Энэ нь $PA$. Периметр нь $PA + PB$ нийлбэртэй тэнцүү.", "That is $PA$. The perimeter equals $PA + PB$."), w(2 * d, "wrong-side", "$PO$ нь гипотенуз. Шүргэгч нь катет.", "$PO$ is the hypotenuse. The tangent is a leg."), w(d + r + t, "wrong-triangle", "Энэ нь $PAO$ гурвалжны периметр.", "That is the perimeter of triangle $PAO$.")],
             (f"$DC = DA$, $EC = EB$ тул $PD + DE + EP = PA + PB$. $PA = \\sqrt{{{d}^2 - {r}^2}} = {t}$, периметр $2 \\cdot {t} = {2*t}$.", f"$DC = DA$ and $EC = EB$, so $PD + DE + EP = PA + PB$. $PA = \\sqrt{{{d}^2 - {r}^2}} = {t}$, so the perimeter is $2 \\cdot {t} = {2*t}$."),
             ("$DC$ ба $EC$ хэрчмийг тэнцүү шүргэгчээр нь солиорой.", "Replace $DC$ and $EC$ by the tangents equal to them."), [f"Eq(2*sqrt({d}**2 - {r}**2), {2*t})"],
             fig=wheel({"A": g, "B": -g, "C": f}, sides("PA", "PB", "DE"), more={"P": Pp, "D": D_, "E": E_}, show="PDE", height=220))


@E.kind("figure", 3, [(40, 75), (56, 70), (35, 98)])
def _(t, b):
    v = 180 - t - b
    on = {"A": 270, "B": 270 + 2 * t, "C": 270 - 2 * b}
    T = (3.6, -R)
    near(angle(at(270), T, at(on["B"])), t)
    near(angle(at(on["B"]), at(270), at(on["C"])), b)
    near(angle(at(270), at(on["B"]), at(on["C"])), v)
    return P(f"Зурагт $AT$ шулуун $ABC$ гурвалжныг багтаасан тойргийг $A$ цэгт шүргэнэ. $\\angle TAB = {t}^\\circ$, $\\angle ABC = {b}^\\circ$ бол $\\angle BAC$ хэдэн градус вэ?",
             f"In the figure the line $AT$ touches the circle around triangle $ABC$ at $A$. $\\angle TAB = {t}^\\circ$ and $\\angle ABC = {b}^\\circ$. How many degrees is $\\angle BAC$?",
             n(v), [w(t, "other-part", "$\\angle TAB$ нь $\\angle ACB$ өнцөгтэй тэнцүү, $\\angle BAC$ өнцөгтэй биш.", "$\\angle TAB$ equals $\\angle ACB$, not $\\angle BAC$."), w(180 - b, "part-for-whole", "Энэ нь $\\angle BAC$ ба $\\angle ACB$ өнцгийн нийлбэр.", "That is $\\angle BAC$ and $\\angle ACB$ together."), w(90 - t, "wrong-angle", "Энэ нь $\\angle OAB$. $O$ нь тойргийн төв.", "That is $\\angle OAB$, where $O$ is the centre of the circle.")],
             (f"$O$ төв бол $\\angle OAB = 90^\\circ - {t}^\\circ = {90-t}^\\circ$, $\\angle AOB = 180^\\circ - 2 \\cdot {90-t}^\\circ = {2*t}^\\circ$, иймд $\\angle ACB = {t}^\\circ$. $\\angle BAC = 180^\\circ - {b}^\\circ - {t}^\\circ = {v}^\\circ$.",
              f"With the centre $O$, $\\angle OAB = 90^\\circ - {t}^\\circ = {90-t}^\\circ$ and $\\angle AOB = 180^\\circ - 2 \\cdot {90-t}^\\circ = {2*t}^\\circ$, so $\\angle ACB = {t}^\\circ$. $\\angle BAC = 180^\\circ - {b}^\\circ - {t}^\\circ = {v}^\\circ$."),
             ("Төвөөс $A$, $B$ цэгт радиус татаад төв өнцгийг олоорой.", "Draw radii to $A$ and $B$ and find the central angle."), [f"Eq({t} + {b} + {v}, 180)", f"Eq((180 - 2*(90 - {t}))/Integer(2), {t})"],
             fig=wheel(on, [*sides("AB", "BC", "CA"), seg("T2", "T"), ang("A", "T", "B"), ang("B", "A", "C", arcs=2)], more={"T": T, "T2": (-3.6, -R)}, show="T", O=False))


@E.kind("modelling", 3, [(8, 3, 13, 12), (12, 4, 17, 15), (15, 8, 25, 24)])
def _(a, b, d, v):
    assert a > b and d > a + b and (a - b) ** 2 + v * v == d * d
    g = degrees(acos((a - b) / d))
    pts, k = fit({"O": (0, 0), "K": (d, 0), "A": at(g, a), "B": at(g, b, (d, 0)), "C": at(-g, a), "D": at(-g, b, (d, 0))}, 9, 5)
    near(dist(pts["A"], pts["B"]) / k, v)
    objs = [circle("O", a * k), circle("K", b * k), seg("A", "B", color="accent"), seg("C", "D", color="accent"), *sides("OA", "KB", "OK")]
    return P(f"Зурагт ремнээр холбосон хоёр дугуйн радиус ${a}$ дм ба ${b}$ дм, $O$, $K$ төвийн хоорондох зай ${d}$ дм. Ремний шулуун $AB$ хэсэг хоёр дугуйг $A$, $B$ цэгт шүргэнэ. $AB$ хэдэн дм вэ?",
             f"In the figure a belt joins two wheels with radii ${a}$ dm and ${b}$ dm. The distance between the centres $O$ and $K$ is ${d}$ dm. The straight part $AB$ of the belt touches the wheels at $A$ and $B$. How many dm is $AB$?",
             n(v), [w(d, "wrong-relation", "Энэ нь төвүүдийн хоорондох зай. Радиусууд өөр тул $AB$ түүнтэй тэнцүү биш.", "That is the distance between the centres. The radii differ, so $AB$ is not equal to it."), w(d - a - b, "wrong-relation", "Энэ нь $OK$ хэрчмийн хоёр дугуйн хоорондох хэсэг.", "That is the part of $OK$ between the wheels."),
                    w(f"${sq(d*d - (a+b)**2)}$", "sum-of-radii", "Радиусуудын нийлбэрийг авчээ. $AB$ хоёр дугуйн нэг талд байгаа тул ялгаврыг нь авна.", "The sum of the radii was used. $AB$ lies on one side of both wheels, so their difference is needed.")],
             (f"$OA \\perp AB$, $KB \\perp AB$. $K$ цэгээс $OA$ хэрчимд перпендикуляр татвал катет нь ${a} - {b} = {a-b}$, гипотенуз нь ${d}$ байх тэгш өнцөгт гурвалжин гарна. $AB = \\sqrt{{{d}^2 - {a-b}^2}} = {v}$ дм.",
              f"$OA \\perp AB$ and $KB \\perp AB$. The perpendicular from $K$ to $OA$ makes a right triangle with leg ${a} - {b} = {a-b}$ and hypotenuse ${d}$. $AB = \\sqrt{{{d}^2 - {a-b}^2}} = {v}$ dm."),
             ("$K$ цэгээс $OA$ радиуст перпендикуляр татаарай.", "Draw the perpendicular from $K$ to the radius $OA$."), [f"Eq(sqrt({d}**2 - ({a}-{b})**2), {v})"],
             fig=geo_fig(pts, objs, show="OKAB", height=190))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Орой нь тойргийн дотор ба гадна байх өнцөг", "Angles with the vertex inside or outside"),
          ("Орой нь тойргийн дотор бол нумуудын нийлбэрийн, гадна бол ялгаврын хагас.", "Take half of the sum of the arcs when the vertex is inside, half of the difference when it is outside."),
          ("Хөвч, огтлогч, шүргэгчийн үүсгэсэн өнцгийг нумаар нь олох ба буцаах.", "Go between angles made by chords, secants and tangents and their arcs."),
          ("Орой тойргийн дотор, дээр, гадна байгааг эхэлж тогтооно.", "First settle whether the vertex is inside, on or outside the circle."))


def cross4(ab, bc, cd, turn):
    """A, B, C, D anticlockwise with the given arcs."""
    return {"A": turn, "B": turn + ab, "C": turn + ab + bc, "D": turn + ab + bc + cd}


def crossing(on):
    return meet(at(on["A"]), at(on["C"]), at(on["B"]), at(on["D"]))


@FF.kind("figure", 1, [(60, 80, 100), (75, 50, 125), (48, 94, 110)])
def _(bc, cd, da):
    ab = 360 - bc - cd - da
    v = Q(ab + cd, 2)
    on = cross4(ab, bc, cd, 270 - ab / 2)
    X = crossing(on)
    near(angle(X, at(on["A"]), at(on["B"])), v)
    half = F(f"{ab} + {cd}", 2)
    return P(f"Зурагт $AC$ ба $BD$ хөвч $E$ цэгт огтлолцоно. $BC$ нум ${bc}^\\circ$, $CD$ нум ${cd}^\\circ$, $DA$ нум ${da}^\\circ$ бол $\\angle AEB$ хэдэн градус вэ?", f"In the figure the chords $AC$ and $BD$ meet at $E$. Arc $BC$ is ${bc}^\\circ$, arc $CD$ is ${cd}^\\circ$ and arc $DA$ is ${da}^\\circ$. How many degrees is $\\angle AEB$?",
             n(v), [w(180 - v, "wrong-angle", "Энэ нь $\\angle BEC$.", "That is $\\angle BEC$."), w(ab, "central-angle", "Энэ нь $AB$ нум. $E$ нь тойргийн төв биш.", "That is arc $AB$. $E$ is not the centre of the circle."), w(Q(ab, 2), "one-arc", "Орой нь тойргийн дотор тул $CD$ нумыг бас нэмнэ.", "The vertex is inside the circle, so arc $CD$ has to be added too.")],
             (f"$AB$ нум $= 360^\\circ - {bc}^\\circ - {cd}^\\circ - {da}^\\circ = {ab}^\\circ$. $\\angle AEB = {half} = {rat(v)}^\\circ$.", f"Arc $AB$ $= 360^\\circ - {bc}^\\circ - {cd}^\\circ - {da}^\\circ = {ab}^\\circ$. $\\angle AEB = {half} = {rat(v)}^\\circ$."),
             ("$\\angle AEB$ ба түүний босоо өнцөг ямар хоёр нумыг таслах вэ?", "What two arcs do $\\angle AEB$ and its vertical angle cut off?"), [f"Eq(({ab} + {cd})/Integer(2), {S(v)})", f"Eq({ab}+{bc}+{cd}+{da}, 360)"],
             fig=wheel(on, [*sides("AC", "BD"), ang("E", "A", "B")], more={"E": X}, show="E", arcs=[(on["B"] + bc / 2, f"{bc}°"), (on["C"] + cd / 2, f"{cd}°"), (on["D"] + da / 2, f"{da}°")], O=False))


@FF.kind("reverse", 2, [(75, 2), (60, 3), (84, 5)])
def _(t, k):
    s = Q(2 * t, k + 1)
    v = k * s
    assert s.q == 1
    on = cross4(float(v), (360 - 2 * t) * 0.45, float(s), 270 - float(v) / 2)
    X = crossing(on)
    near(angle(X, at(on["A"]), at(on["B"])), t)
    half = F(f"{k}x + x", 2)
    return P(f"Зурагт $AC$ ба $BD$ хөвч $E$ цэгт огтлолцоно. $\\angle AEB = {t}^\\circ$, $AB$ нум $CD$ нумаас ${k}$ дахин их. $AB$ нум хэдэн градус вэ?", f"In the figure the chords $AC$ and $BD$ meet at $E$. $\\angle AEB = {t}^\\circ$, and arc $AB$ is ${k}$ times arc $CD$. How many degrees is arc $AB$?",
             n(v), [w(s, "other-part", "Энэ нь $CD$ нум.", "That is arc $CD$."), w(t, "central-angle", "$E$ нь тойргийн төв биш тул $AB$ нум $\\angle AEB$ өнцөгтэй тэнцүү биш.", "$E$ is not the centre of the circle, so arc $AB$ is not equal to $\\angle AEB$."), w(2 * t, "stopped-early", "Энэ нь хоёр нумын нийлбэр.", "That is the two arcs together.")],
             (f"$CD$ нумыг $x$ гэе. ${half} = {t}$, ${k+1}x = {2*t}$, $x = {s}$. $AB$ нум $= {k} \\cdot {s}^\\circ = {v}^\\circ$.", f"Let arc $CD$ be $x$. ${half} = {t}$, ${k+1}x = {2*t}$, $x = {s}$. Arc $AB$ $= {k} \\cdot {s}^\\circ = {v}^\\circ$."),
             ("Хоёр нумын нийлбэр өнцгөөс хоёр дахин их.", "The two arcs together are twice the angle."), [f"Eq(({v} + {s})/Integer(2), {t})", f"Eq({v}, {k}*{s})"],
             fig=wheel(on, [*sides("AC", "BD"), ang("E", "A", "B", f"{t}°")], more={"E": X}, show="E", O=False))


@FF.kind("figure", 2, [(5, 4), (7, 5), (3, 2)])
def _(m, k):
    v = Q(180 * (m - k), m + k)
    G_, sm = Q(360 * m, m + k), Q(360 * k, m + k)
    assert v.q == 1
    h = float(sm) / 2
    near(angle((R / cos(radians(h)), 0.0), at(h), at(-h)), v)
    half = F(f"{G_} - {sm}", 2)
    return P(f"$A$, $B$ цэг тойргийг ${m} : {k}$ харьцаатай хоёр нумд хуваана. Зурагт үзүүлснээр эдгээр цэгт татсан шүргэгчүүд $P$ цэгт огтлолцоно. $\\angle APB$ хэдэн градус вэ? Зураг масштабгүй.", f"The points $A$ and $B$ divide a circle into two arcs in the ratio ${m} : {k}$. As the figure shows, the tangents at these points meet at $P$. How many degrees is $\\angle APB$? The figure is not to scale.",
             n(v), [w(sm, "central-angle", "Энэ нь бага нум. $P$ цэг тойргийн төв биш.", "That is the smaller arc. $P$ is not the centre of the circle."), w(2 * v, "not-halved", "Энэ нь нумуудын ялгавар. Хагаслах үлджээ.", "That is the difference of the arcs. It still has to be halved."), w(sm / 2, "one-arc", "Энэ нь бага нумын хагас. $P$ цэг тойргийн гадна тул хоёр нумын ялгаврыг авна.", "That is half of the smaller arc. $P$ is outside the circle, so the difference of the two arcs is needed."), w(G_ / 2, "one-arc", "Энэ нь их нумын хагас. Хоёр нумын ялгаврыг авна.", "That is half of the larger arc. The difference of the two arcs is needed.")],
             (f"Нумууд $360^\\circ \\cdot {F(m, m+k)} = {G_}^\\circ$ ба $360^\\circ \\cdot {F(k, m+k)} = {sm}^\\circ$. $\\angle APB = {half} = {v}^\\circ$.", f"The arcs are $360^\\circ \\cdot {F(m, m+k)} = {G_}^\\circ$ and $360^\\circ \\cdot {F(k, m+k)} = {sm}^\\circ$. $\\angle APB = {half} = {v}^\\circ$."),
             ("Эхлээд хоёр нумыг тус тусад нь олоорой.", "Find the two arcs first."), [f"Eq((Rational(360*{m},{m+k}) - Rational(360*{k},{m+k}))/2, {v})"],
             fig=wheel({"A": 62, "B": -62}, sides("PA", "PB"), more={"P": (R / cos(radians(62)), 0.0)}, show="P", O=False, height=190))


@FF.kind("compare", 2, [(100, (62, 50, 43, 71), "KN"), (136, (68, 80, 90, 61), "LM"), (84, (42, 39, 47, 84), "MN")])
def _(a, g, key):
    h = a // 2
    ins = [l for l, x in zip("KLMN", g) if x > h]
    assert "".join(ins) == key and h in g
    lst = lambda s: "$" + ",\\ ".join(s) + "$"
    on_, out = ([l for l, x in zip("KLMN", g) if c(x)] for c in (lambda x: x == h, lambda x: x < h))
    T = lambda s, e: table([s, e], [[f"${l}$", f"$\\angle A{l}B = {x}^\\circ$"] for l, x in zip("KLMN", g)])
    return P(f"Тойргийн $AB$ хөвчийн бага нум ${a}^\\circ$. $K$, $L$, $M$, $N$ цэг $AB$ шулууны их нум байгаа талд оршино. Тойргийн дотор орших бүх цэгийн үсгийг бичээрэй." + T("Цэг", "Өнцөг"),
             f"The smaller arc of a chord $AB$ of a circle is ${a}^\\circ$. The points $K$, $L$, $M$ and $N$ are on the same side of the line $AB$ as the larger arc. Write the letters of all the points inside the circle." + T("Point", "Angle"),
             lst(ins), [w(lst(out), "wrong-side", "Өнцөг нь нумын хагасаас бага тул тойргийн гадна байна.", "The angle is less than half of the arc, so this is outside the circle."), w(lst(sorted(ins + on_)), "border", f"Өнцөг нь яг ${h}^\\circ$ байх цэг тойрог дээр оршино, дотор нь биш.", f"A point with an angle of exactly ${h}^\\circ$ is on the circle, not inside it."),
                        w(lst(ins[:1]), "one-of-two", "Нөхцөлд тохирох өөр цэг бас байна.", "Another point fits the condition too.")],
             (f"Орой нь тойрог дээр байвал өнцөг ${F(dg(a), 2)} = {h}^\\circ$. Орой нь дотор байвал үүнээс их, гадна байвал бага. Дотор орших цэгүүд: {lst(ins)}.", f"With the vertex on the circle the angle is ${F(dg(a), 2)} = {h}^\\circ$. Inside the circle it is larger, outside it is smaller. The points inside: {lst(ins)}."),
             ("Орой нь яг тойрог дээр байвал өнцөг хэд байх вэ?", "How large is the angle when the vertex is exactly on the circle?"), [f"Gt({x}, Rational({a},2))" for x in g if x > h] + [f"Le({x}, Rational({a},2))" for x in g if x <= h])


@FF.kind("figure", 3, [(30, 70), (24, 86), (36, 58)])
def _(p, a):
    v = 180 - a - p
    far = 2 * p + a
    ab = 360 - far - a
    assert ab == 2 * v and far < 180
    on = {"T": 130, "A": 130 + a, "B": 130 + a + ab}
    t = at(130)
    Pp = meet(t, (t[0] - sin(radians(130)), t[1] + cos(radians(130))), at(on["A"]), at(on["B"]))
    near(angle(Pp, t, at(on["A"])), p)
    near(angle(t, at(on["A"]), at(on["B"])), v)
    half = F(f"x - {a}", 2)
    return P(f"Зурагт $PT$ нь шүргэгч, $P$ цэгээс татсан огтлогч тойргийг $A$, $B$ цэгт огтолно. $\\angle TPB = {p}^\\circ$, $TA$ нум ${a}^\\circ$ бол $\\angle ATB$ хэдэн градус вэ?", f"In the figure $PT$ is a tangent, and a secant from $P$ meets the circle at $A$ and $B$. $\\angle TPB = {p}^\\circ$ and arc $TA$ is ${a}^\\circ$. How many degrees is $\\angle ATB$?",
             n(v), [w(2 * v, "not-halved", "Энэ нь $AB$ нум. $\\angle ATB$ нь түүний хагас.", "That is arc $AB$. $\\angle ATB$ is half of it."), w(Q(far, 2), "wrong-angle", "Энэ нь $\\angle TAB$.", "That is $\\angle TAB$."), w(Q(a, 2), "wrong-angle", "Энэ нь $\\angle TBA$.", "That is $\\angle TBA$.")],
             (f"$TB$ нумыг $x$ гэвэл ${half} = {p}$, $x = {far}^\\circ$. $AB$ нум $= 360^\\circ - {far}^\\circ - {a}^\\circ = {ab}^\\circ$, $\\angle ATB = {v}^\\circ$.", f"Let arc $TB$ be $x$: ${half} = {p}$, $x = {far}^\\circ$. Arc $AB$ $= 360^\\circ - {far}^\\circ - {a}^\\circ = {ab}^\\circ$ and $\\angle ATB = {v}^\\circ$."),
             ("Эхлээд $TB$ нумыг олоорой. $P$ цэг тойргийн гадна байна.", "Find arc $TB$ first. $P$ is outside the circle."), [f"Eq(({far} - {a})/Integer(2), {p})", f"Eq((360 - {far} - {a})/Integer(2), {v})"],
             fig=wheel(on, [*sides("PT", "PB", "TA", "TB"), ang("P", "T", "B", f"{p}°")], more={"P": Pp}, show="P", O=False))


@FF.kind("figure", 3, [(25, 65), (30, 75), (18, 60)])
def _(p, e):
    far, nr = e + p, e - p
    up = (360 - far - nr) * 0.48
    on = {"A": 180 - nr / 2, "C": 180 + nr / 2}
    on["B"], on["D"] = on["A"] - up, on["A"] - up - far
    a, b, c, d_ = (at(on[i]) for i in "ABCD")
    Pp, X_ = meet(a, b, c, d_), meet(a, d_, b, c)
    near(angle(Pp, b, d_), p)
    near(angle(X_, b, d_), e)
    return P(f"Зурагт $P$ цэгээс татсан хоёр огтлогч тойргийг $A$, $B$ ба $C$, $D$ цэгт огтолно. $AD$ ба $BC$ хөвч $E$ цэгт огтлолцоно. $\\angle BPD = {p}^\\circ$, $\\angle BED = {e}^\\circ$ бол $AC$ нум хэдэн градус вэ?",
             f"In the figure two secants from $P$ meet the circle at $A$, $B$ and at $C$, $D$. The chords $AD$ and $BC$ meet at $E$. $\\angle BPD = {p}^\\circ$ and $\\angle BED = {e}^\\circ$. How many degrees is arc $AC$?",
             n(nr), [w(far, "other-part", "Энэ нь $BD$ нум.", "That is arc $BD$."), w(Q(nr, 2), "forgot-half", "Энэ нь нумын хагас.", "That is half of the arc."), w(2 * nr, "arith", "Тэгшитгэлүүдийг хасахад $AC$ нум хоёр удаа орно.", "When the equations are subtracted, arc $AC$ appears twice.")],
             (f"$BD$ нумыг $x$, $AC$ нумыг $y$ гэвэл $x + y = 2 \\cdot {e} = {2*e}$, $x - y = 2 \\cdot {p} = {2*p}$. Хасвал $2y = {2*e - 2*p}$, $y = {nr}^\\circ$.", f"Let arc $BD$ be $x$ and arc $AC$ be $y$: $x + y = 2 \\cdot {e} = {2*e}$ and $x - y = 2 \\cdot {p} = {2*p}$. Subtracting gives $2y = {2*e - 2*p}$, $y = {nr}^\\circ$."),
             ("Өнцөг бүрээр нэг тэгшитгэл бичиж, хоёр нумын систем зохиогоорой.", "Write one equation for each angle and get a system for the two arcs."), [f"Eq(({far} + {nr})/Integer(2), {e})", f"Eq(({far} - {nr})/Integer(2), {p})"],
             fig=wheel(on, [*sides("PB", "PD", "AD", "BC"), ang("P", "B", "D", f"{p}°"), ang("E", "B", "D", f"{e}°")], more={"P": Pp, "E": X_}, show="PE", O=False, height=190))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Тойрог ба төстэй гурвалжин", "Circles and similar triangles"),
         ("Ижил нумд тулсан өнцгүүд төстэй гурвалжин үүсгэнэ. Пропорц зохиож хэрчмийг олоорой.", "Angles on the same arc give similar triangles. Write a proportion to find a segment."),
         ("Огтлолцсон хөвч, огтлогч, шүргэгчийн хэрчмүүдийг төстэй гурвалжнаар олох.", "Find segments of chords, secants and tangents with similar triangles."),
         ("Тойрог дээрх цэгүүдийг хөвчөөр холбож, хоёр тэнцүү өнцөгтэй гурвалжнуудыг олно.", "Join points of the circle by chords and find triangles with two equal angles."))


def secants(pa, pb, pc, pd):
    """Two secants from P, PA and PB on the upper one, PC and PD on the lower: to scale, the circle of radius 4.
    The angle at P is the one nearest 38 degrees that keeps the centre between the two lines."""
    near(pa * pb, pc * pd)
    best = None
    for i in range(200, 900, 5):
        g = radians(i / 10)
        ox, m = (pc + pd) / 2, (pa + pb) / 2
        oy = (m - ox * cos(g)) / sin(g)
        if 0 < oy < ox * sin(g) / cos(g):
            c = abs(i / 10 - 38)
            if best is None or c < best[0]:
                best = (c, g, ox, oy)
    _c, g, ox, oy = best
    k = R / hypot(ox - pc, oy)
    pts = {i: ((t * cos(u) - ox) * k, (t * sin(u) - oy) * k) for i, t, u in (("P", 0, 0), ("A", pa, g), ("B", pb, g), ("C", pc, 0), ("D", pd, 0))}
    for i in "ABCD":
        near(hypot(*pts[i]), R)
    return pts, k


def tansec(a, b, labels=()):
    """P outside, tangent PT and secant with PA = a, PB = b, PT = sqrt(ab): the figure to scale, and its points."""
    t, half = sqrt(a * b), (b - a) / 2
    r = half * 1.12
    d = sqrt(t * t + r * r)
    k = R / r
    Pp = (-d * k, 0.0)
    g, al = -asin(sqrt(r * r - half * half) / d), asin(r / d)
    go = lambda s, u: (Pp[0] + s * k * cos(u), s * k * sin(u))
    pts = {"P": Pp, "T": go(t, al), "A": go(a, g), "B": go(b, g)}
    for i in "TAB":
        near(hypot(*pts[i]), R)
    return wheel({}, sides("PT", "PB", "TA", "TB"), more=pts, show="PTAB", O=False, notes=labels, height=190), pts


@G.kind("stripped-drill", 2, [(0,), (1,), (2,)])
def _(i):
    if i == 0:
        pts = {"A": at(160), "B": at(-35), "C": at(85), "D": at(235)}
        pts["E"] = meet(*(pts[c] for c in "ABCD"))
        f = wheel({}, sides("AB", "CD", "AC", "DB"), more=pts, show="ABCDE", O=False)
        st = ("Зурагт $AB$ ба $CD$ хөвч $E$ цэгт огтлолцоно. $AEC$ ба $DEB$ гурвалжин төстэй.", "In the figure the chords $AB$ and $CD$ meet at $E$. Triangles $AEC$ and $DEB$ are similar.")
        up, lo, rhs, key, bad = "AE", "DE", "BE", "CE", ("AC", "CD", "AB")
        why = ("$\\angle A = \\angle D$ ба $\\angle C = \\angle B$, учир нь ижил нумд тулна. $AE$ тал $DE$ талд, $CE$ тал $BE$ талд харгалзана.", "$\\angle A = \\angle D$ and $\\angle C = \\angle B$ because they stand on the same arcs. So $AE$ matches $DE$, and $CE$ matches $BE$.")
    elif i == 1:
        pts, _k = secants(4, 9, 3, 12)
        f = wheel({}, sides("PB", "PD", "AD", "BC"), more=pts, show="PABCD", O=False)
        st = ("Зурагт $P$ цэгээс татсан огтлогчууд тойргийг $A$, $B$ ба $C$, $D$ цэгт огтолно. $PAD$ ба $PCB$ гурвалжин төстэй.", "In the figure the secants from $P$ meet the circle at $A$, $B$ and at $C$, $D$. Triangles $PAD$ and $PCB$ are similar.")
        up, lo, rhs, key, bad = "PA", "PC", "PB", "PD", ("CD", "AB", "AD")
        why = ("$\\angle P$ ерөнхий, $\\angle PDA = \\angle PBC$ нь ижил $AC$ нумд тулна. $PA$ тал $PC$ талд, $PD$ тал $PB$ талд харгалзана.", "$\\angle P$ is common, and $\\angle PDA = \\angle PBC$ because both stand on arc $AC$. So $PA$ matches $PC$, and $PD$ matches $PB$.")
    else:
        f, pts = tansec(4, 12)
        st = ("Зурагт $PT$ нь шүргэгч, $P$ цэгээс татсан огтлогч тойргийг $A$, $B$ цэгт огтолно. $PTA$ ба $PBT$ гурвалжин төстэй.", "In the figure $PT$ is a tangent, and a secant from $P$ meets the circle at $A$ and $B$. Triangles $PTA$ and $PBT$ are similar.")
        up, lo, rhs, key, bad = "PT", "PB", "PT", "PA", ("AB", "TA", "TB")
        why = ("$\\angle P$ ерөнхий, $\\angle PTA$ ба $\\angle PBT$ хоёулаа $TA$ нумын хагас. $PT$ тал $PB$ талд, $PA$ тал $PT$ талд харгалзана.", "$\\angle P$ is common, and $\\angle PTA$ and $\\angle PBT$ are both half of arc $TA$. So $PT$ matches $PB$, and $PA$ matches $PT$.")
    ln = lambda s: dist(pts[s[0]], pts[s[1]])
    near(ln(up) / ln(lo), ln(key) / ln(rhs))
    assert all(abs(ln(b) - ln(key)) > 0.05 for b in bad)
    r4 = lambda s: round(ln(s), 9)
    pr = f"{F(up, lo)} = {F('?', rhs)}"
    return P(st[0] + f" ${pr}$ пропорцод $?$ тэмдгийн оронд байх хэрчмийг бичээрэй.", st[1] + f" Write the segment that stands in place of $?$ in the proportion ${pr}$.",
             f"${key}$", [w(f"${b}$", "mismatch", f"Энэ хэрчим ${rhs}$ талд харгалзахгүй. Гурвалжнуудын тэнцүү өнцгүүдийг тулгаарай.", f"That segment does not match the side ${rhs}$. Compare the equal angles of the triangles.") for b in bad], why,
             ("Тэнцүү өнцгүүдийг олоод тэдгээрийн эсрэг талуудыг хослуулаарай.", "Find the equal angles and pair the sides opposite them."),
             [f"Lt(Abs({r4(up)}*{r4(rhs)} - {r4(lo)}*{r4(key)}), Rational(1,100000))"], fig=f)


@G.kind("figure", 2, [(9, 4, 15), (6, 4, 11), (5, 8, 14)])
def _(a, b, s):
    x = next(i for i in range(1, s) if i * (s - i) == a * b)
    y = s - x
    assert x < y
    # AB is horizontal with E at the origin; CD leans at u, C above. The centre is over the middle of AB.
    u = radians(70)
    ox = (b - a) / 2
    oy = (-(y - x) / 2 - ox * cos(u)) / sin(u)
    k = R / hypot(ox + a, oy)
    pts = {i: ((p - ox) * k, (q - oy) * k) for i, (p, q) in {"E": (0, 0), "A": (-a, 0), "B": (b, 0), "C": (x * cos(u), x * sin(u)), "D": (-y * cos(u), -y * sin(u))}.items()}
    for i in "ABCD":
        near(hypot(*pts[i]), R)
    return P(f"Зурагт $AB$ ба $CD$ хөвч $E$ цэгт огтлолцоно. $AE = {a}$, $EB = {b}$, $CD = {s}$, $CE < ED$. $CE$ хэрчмийн уртыг олоорой.", f"In the figure the chords $AB$ and $CD$ meet at $E$. $AE = {a}$, $EB = {b}$, $CD = {s}$ and $CE < ED$. Find the length of $CE$.",
             n(x), [w(y, "other-part", "Энэ нь $ED$.", "That is $ED$."), w(Q(min(a, b) * s, a + b), "wrong-relation", "Хөвчүүд ижил харьцаагаар хуваагдахгүй. Төстэй гурвалжны талуудыг хослуулаарай.", "The chords are not divided in the same ratio. Pair the sides of the similar triangles."), w(a * b, "stopped-early", "Энэ нь $CE \\cdot ED$ үржвэр.", "That is the product $CE \\cdot ED$.")],
             (f"$AEC$ ба $DEB$ гурвалжин төстэй: ${F('AE', 'ED')} = {F('CE', 'EB')}$. $CE = x$ бол $x({s} - x) = {a} \\cdot {b} = {a*b}$, шийдүүд ${x}$ ба ${y}$. $CE < ED$ тул $CE = {x}$.", f"Triangles $AEC$ and $DEB$ are similar: ${F('AE', 'ED')} = {F('CE', 'EB')}$. With $CE = x$, $x({s} - x) = {a} \\cdot {b} = {a*b}$, which has roots ${x}$ and ${y}$. $CE < ED$, so $CE = {x}$."),
             ("$AC$ ба $DB$ хөвчийг татаад төстэй гурвалжнуудаас пропорц зохиогоорой.", "Draw the chords $AC$ and $DB$ and write a proportion from the similar triangles."), [f"Eq({x}*({s}-{x}), {a}*{b})", f"Lt({x}, {s}-{x})"],
             fig=wheel({}, sides("AB", "CD"), more=pts, show="ABCDE", O=False, notes=[("A", "E", 1, a), ("E", "B", -1, b)]))


@G.kind("multi-step", 2, [(4, 5, 6), (4, 12, 8), (8, 10, 12)])
def _(a, c, t):
    assert a * (a + c) == t * t
    f, pts = tansec(a, a + c, labels=[("P", "A", 1, a), ("A", "B", -1, c)])
    near(dist(pts["P"], pts["T"]) / dist(pts["P"], pts["A"]), t / a)
    return P(f"Зурагт $PT$ нь шүргэгч, $P$ цэгээс татсан огтлогч тойргийг $A$, $B$ цэгт огтолно. $PA = {a}$, $AB = {c}$ бол $PT$ шүргэгчийн уртыг олоорой.", f"In the figure $PT$ is a tangent, and a secant from $P$ meets the circle at $A$ and $B$. $PA = {a}$ and $AB = {c}$. Find the length of the tangent $PT$.",
             n(t), [w(f"${sq(a*c)}$", "part-whole", "$PA$ ба $AB$ хэрчмийг үржүүлжээ. Төстэй гурвалжны тал нь бүтэн $PB$ хэрчим.", "$PA$ was multiplied by $AB$. The side of the similar triangle is the whole segment $PB$."),
                    w(t * t, "no-root", "Энэ нь $PT^2$.", "That is $PT^2$."), w(a + c, "other-part", "Энэ нь $PB$.", "That is $PB$.")],
             (f"$PTA$ ба $PBT$ гурвалжин төстэй: $\\angle P$ ерөнхий, $\\angle PTA = \\angle PBT$. ${F('PT', 'PB')} = {F('PA', 'PT')}$, $PT^2 = {a} \\cdot {a+c} = {t*t}$, $PT = {t}$.", f"Triangles $PTA$ and $PBT$ are similar: $\\angle P$ is common and $\\angle PTA = \\angle PBT$. ${F('PT', 'PB')} = {F('PA', 'PT')}$, $PT^2 = {a} \\cdot {a+c} = {t*t}$, $PT = {t}$."),
             ("$\\angle PTA$ ба $\\angle PBT$ хоёулаа $TA$ нумын хагас. Төстэй гурвалжнуудыг олоорой.", "$\\angle PTA$ and $\\angle PBT$ are both half of arc $TA$. Find the similar triangles."), [f"Eq({t}**2, {a}*({a}+{c}))"], fig=f)


@G.kind("find-the-mistake", 2, [(4, 5, 3), (4, 11, 5), (6, 10, 8)])
def _(a, c, e):
    d = Q(a * (a + c), e)
    v = d - e
    claim = Q(a * c, e)
    assert d.q == 1 and v > 0
    pts, k = secants(a, a + c, e, float(d))
    near(dist(pts["C"], pts["D"]) / k, v)
    pd = F(mul(a, a + c), e)
    return P(f"Зурагт $PA = {a}$, $AB = {c}$, $PC = {e}$. Сараа «$PA \\cdot AB = PC \\cdot CD$ тул $CD = {rat(claim)}$» гэжээ. Энэ буруу. $CD$ хөвчийн зөв уртыг олоорой.", f"In the figure $PA = {a}$, $AB = {c}$ and $PC = {e}$. Saraa says “$PA \\cdot AB = PC \\cdot CD$, so $CD = {rat(claim)}$”. This is wrong. Find the correct length of the chord $CD$.",
             n(v), [w(claim, "part-whole", "Хөвчүүдийг биш, $P$ цэгээс эхэлсэн бүтэн $PB$, $PD$ хэрчмийг авна.", "Take the whole segments $PB$ and $PD$ that start at $P$, not the chords."), w(d, "stopped-early", "Энэ нь $PD$. $PC$ хэсгийг хасах үлджээ.", "That is $PD$. The part $PC$ still has to be taken away."), w(a + c - e, "wrong-relation", "$PB$ ба $PD$ хэрчмийг тэнцүү гэж үзжээ.", "That takes $PB$ and $PD$ to be equal.")],
             (f"$PAD$ ба $PCB$ гурвалжин төстэй: ${F('PA', 'PC')} = {F('PD', 'PB')}$. $PD = {pd} = {d}$, $CD = {d} - {e} = {v}$.", f"Triangles $PAD$ and $PCB$ are similar: ${F('PA', 'PC')} = {F('PD', 'PB')}$. $PD = {pd} = {d}$ and $CD = {d} - {e} = {v}$."),
             ("$AD$ ба $BC$ хөвчийг татаарай. Аль гурвалжнууд төстэй вэ?", "Draw the chords $AD$ and $BC$. Which triangles are similar?"), [f"Eq({a}*({a}+{c}), {e}*({e}+{v}))"],
             fig=wheel({}, sides("PB", "PD"), more=pts, show="PABCD", O=False, notes=[("P", "A", 1, a), ("A", "B", -1, c), ("P", "C", -1, e)], height=200))


@G.kind("figure", 3, [(13, 5, 9, 16), (7, 3, 5, 8), (9, 3, 8, 9)])
def _(r, d, a, b):
    assert a * b == r * r - d * d and 2 * sqrt(r * r - d * d) <= a + b < 2 * r
    k = R / r
    al = asin(sqrt(r * r - ((a + b) / 2) ** 2) / d)
    u = (cos(al), sin(al))
    near((b - a) / 2, d * cos(al))
    Pp = (-d * k, 0.0)
    A_, B_ = (Pp[0] - a * k * u[0], -a * k * u[1]), (Pp[0] + b * k * u[0], b * k * u[1])
    near(hypot(*A_), R)
    near(hypot(*B_), R)
    return P(f"Зурагт $O$ төвтэй тойргийн радиус ${r}$, $OP = {d}$. $AB$ хөвч $P$ цэгээр дайрна, $AP = {a}$. $PB$ хэрчмийн уртыг олоорой.", f"In the figure the circle with centre $O$ has radius ${r}$, and $OP = {d}$. The chord $AB$ passes through $P$, and $AP = {a}$. Find the length of $PB$.",
             n(b), [w(2 * r - a, "assumed-diameter", "$AB$ төвөөр дайрахгүй тул диаметр биш.", "$AB$ does not pass through the centre, so it is not a diameter."), w(a, "assumed-midpoint", "$P$ нь $AB$ хөвчийн дундаж цэг биш.", "$P$ is not the midpoint of the chord $AB$."), w(a + b, "part-for-whole", "Энэ нь бүтэн $AB$ хөвч.", "That is the whole chord $AB$.")],
             (f"$P$ цэгээр диаметр татвал $P$ түүнийг ${r} - {d} = {r-d}$ ба ${r} + {d} = {r+d}$ хэсэгт хуваана. Төстэй гурвалжнуудаас ${a} \\cdot PB = {r-d} \\cdot {r+d} = {a*b}$, $PB = {b}$.", f"$P$ divides the diameter through it into ${r} - {d} = {r-d}$ and ${r} + {d} = {r+d}$. From similar triangles ${a} \\cdot PB = {r-d} \\cdot {r+d} = {a*b}$, so $PB = {b}$."),
             ("$P$ цэгээр диаметр татаарай. Одоо $P$ цэгт хоёр хөвч огтлолцоно.", "Draw the diameter through $P$. Now two chords cross at $P$."), [f"Eq({a}*{b}, ({r}-{d})*({r}+{d}))"],
             fig=wheel({}, sides("AB", "OP"), more={"P": Pp, "A": A_, "B": B_}, show="PAB"))


@G.kind("figure", 3, [(12, 7, 6), (10, 6, 5), (12, 8, 8)])
def _(c, b, d):
    ae = Q(c * b, d)
    v = ae - d
    a = sqrt((c + b) ** 2 * (1 - d * d / (c * b)))
    assert v.q == 1 and abs(b - c) < a < b + c
    x = (c * c + a * a - b * b) / (2 * a)
    A_, B_, C_, D_ = (x, sqrt(c * c - x * x)), (0.0, 0.0), (a, 0.0), (a * c / (b + c), 0.0)
    near(dist(A_, D_), d)
    o = (a / 2, (A_[0] ** 2 + A_[1] ** 2 - a * A_[0]) / (2 * A_[1]))
    k = R / hypot(*o)
    E_ = mix(A_, D_, float(ae) / d)
    near(dist(E_, o) * k, R)
    pts = {i: ((p[0] - o[0]) * k, (p[1] - o[1]) * k) for i, p in zip("ABCDE", (A_, B_, C_, D_, E_))}
    bad = [w(ae, "stopped-early", "Энэ нь $AE$. $AD$ хэсгийг хасах үлджээ.", "That is $AE$. The part $AD$ still has to be taken away."), w(d, "assumed-midpoint", "$D$ нь $AE$ хэрчмийн дундаж цэг гэж өгөөгүй.", "It is not given that $D$ is the midpoint of $AE$."),
           w(ae + d, "sign", "$AD$ хэсгийг хасахын оронд нэмжээ.", "The part $AD$ was added instead of subtracted."), w(Q(b * d, c), "wrong-relation", "$AB$ ба $AD$ харгалзах талууд биш. $ABD$ ба $AEC$ гурвалжныг тулгаарай.", "The sides were paired wrongly. Compare triangles $ABD$ and $AEC$.")]
    top = F(mul(c, b), d)
    return P(f"Зурагт $ABC$ гурвалжны $AD$ биссектрисийн үргэлжлэл гурвалжныг багтаасан тойргийг $E$ цэгт огтолно. $AB = {c}$, $AC = {b}$, $AD = {d}$ бол $DE$ хэрчмийн уртыг олоорой.", f"In the figure the bisector $AD$ of triangle $ABC$ is extended to meet the circle around the triangle at $E$. $AB = {c}$, $AC = {b}$ and $AD = {d}$. Find the length of $DE$.",
             n(v), bad,
             (f"$ABD$ ба $AEC$ гурвалжин төстэй: $\\angle BAD = \\angle EAC$, $\\angle ABC = \\angle AEC$. ${F('AB', 'AE')} = {F('AD', 'AC')}$, $AE = {top} = {ae}$, $DE = {ae} - {d} = {v}$.", f"Triangles $ABD$ and $AEC$ are similar: $\\angle BAD = \\angle EAC$ and $\\angle ABC = \\angle AEC$. ${F('AB', 'AE')} = {F('AD', 'AC')}$, $AE = {top} = {ae}$ and $DE = {ae} - {d} = {v}$."),
             ("$EC$ хөвчийг татаад $ABD$ гурвалжинтай төстэй гурвалжныг олоорой.", "Draw the chord $EC$ and find the triangle similar to $ABD$."), [f"Eq({d}*({d}+{v}), {c}*{b})"],
             fig=wheel({}, [*sides("AB", "BC", "CA", "AE"), ang("A", "B", "D", arcs=1), ang("A", "D", "C", arcs=1)], more=pts, show="ABCDE", O=False, height=220))


# ---------------------------------------------------------------- H
H = Part("H", 2, ("Нумын урт ба секторын талбай", "Arc length and sector area"),
         ("$\\theta$ төв өнцөг бүтэн тойргийн $\\frac{\\theta}{360^\\circ}$ хэсгийг таслана.", "A central angle $\\theta$ cuts off $\\frac{\\theta}{360^\\circ}$ of the whole circle."),
         ("Нумын урт, секторын талбай, радиус, өнцгийн аль нэгийг бусдаар нь олох.", "Find an arc length, a sector area, a radius or an angle from the others."),
         ("Нумын урт $\\frac{\\theta}{360^\\circ} \\cdot 2\\pi r$, секторын талбай $\\frac{\\theta}{360^\\circ} \\cdot \\pi r^2$.", "Arc length $\\frac{\\theta}{360^\\circ} \\cdot 2\\pi r$, sector area $\\frac{\\theta}{360^\\circ} \\cdot \\pi r^2$."))
PI = (" Хариуг $\\pi$-ээр илэрхийлээрэй.", " Give the answer in terms of $\\pi$.")


@H.kind("reverse", 1, [(120, 6), (45, 12), (72, 10)])
def _(t, r):
    l, s = Q(2 * r * t, 360), Q(r * r * t, 360)
    pts = {"O": (0, 0), "A": at(0), "B": at(t)}
    f = geo_fig(pts, [arc("O", R, 0, t, sector=True, fill=True, color="blue"), circle("O", R), *sides("OA", "OB"), ang("O", "A", "B", f"{t}°")], show="OAB", height=190)
    return P(f"Зурагт будсан секторын төв өнцөг ${t}^\\circ$, $AB$ нумын урт ${pi_(l)}$ см. Секторын талбай хэдэн см² вэ?" + PI[0], f"In the figure the shaded sector has central angle ${t}^\\circ$, and arc $AB$ is ${pi_(l)}$ cm long. How many cm² is the area of the sector?" + PI[1],
             f"${pi_(s)}$", [w(f"${pi_(r * r)}$", "whole-circle", "Энэ нь бүтэн дугуйн талбай.", "That is the area of the whole disc."), w(f"${pi_(l * r)}$", "forgot-half", "Нумын уртыг радиусаар үржүүлээд хагаслаагүй байна.", "The arc length was multiplied by the radius but not halved."), w(f"${pi_(r * r - s)}$", "wrong-part", "Энэ нь дугуйн будаагүй хэсгийн талбай.", "That is the area of the part that is not shaded."), w(f"${pi_(l)}$", "given", "Энэ нь өгөгдсөн нумын урт.", "That is the given arc length.")],
             (f"${F(t, 360)} \\cdot 2\\pi r = {pi_(l)}$ тул $r = {r}$ см. Талбай ${F(t, 360)} \\cdot \\pi \\cdot {r}^2 = {pi_(s)}$ см².", f"${F(t, 360)} \\cdot 2\\pi r = {pi_(l)}$, so $r = {r}$ cm. The area is ${F(t, 360)} \\cdot \\pi \\cdot {r}^2 = {pi_(s)}$ cm²."),
             ("Нумын уртаас эхлээд радиусыг олоорой.", "First find the radius from the arc length."), [f"Eq(Rational({t},360)*2*{r}, {S(l)})", f"Eq(Rational({t},360)*{r}**2, {S(s)})"], fig=f)


@H.kind("find-the-mistake", 1, [(60, 6), (90, 8), (36, 10)])
def _(t, r):
    l, s = Q(2 * r * t, 360), Q(r * r * t, 360)
    return P(f"${r}$ см радиустай тойргийн ${t}^\\circ$ нумын уртыг Номин ${F(t, 360)} \\cdot \\pi \\cdot {r}^2 = {pi_(s)}$ см гэж бодов. Энэ буруу. Нумын зөв урт хэдэн см вэ?" + PI[0], f"Nomin worked out the length of an arc of ${t}^\\circ$ in a circle of radius ${r}$ cm as ${F(t, 360)} \\cdot \\pi \\cdot {r}^2 = {pi_(s)}$ cm. This is wrong. How many cm is the correct arc length?" + PI[1],
             f"${pi_(l)}$", [w(f"${pi_(s)}$", "wrong-formula", "Энэ нь секторын талбай. Нумын уртад $2\\pi r$ хэрэгтэй.", "That is the area of the sector. An arc length needs $2\\pi r$."), w(f"${pi_(l / 2)}$", "forgot-two", "Тойргийн урт нь $\\pi r$ биш, $2\\pi r$.", "The circumference is $2\\pi r$, not $\\pi r$."), w(f"${pi_(2 * r - l)}$", "wrong-part", "Энэ нь тойргийн үлдсэн хэсгийн урт.", "That is the length of the rest of the circle.")],
             (f"Номин секторын талбайн томьёог хэрэглэжээ. Нумын урт ${F(t, 360)} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$ см.", f"Nomin used the formula for the area of a sector. The arc length is ${F(t, 360)} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$ cm."),
             ("Номины бодсон зүйл урт уу, талбай юу?", "Is what Nomin worked out a length or an area?"), [f"Eq(Rational({t},360)*2*{r}, {S(l)})", f"Eq(Rational({t},360)*{r}**2, {S(s)})"])


@H.kind("reverse", 2, [(9, 100), (6, 150), (12, 75)])
def _(r, t):
    l = Q(2 * r * t, 360)
    fr = F(TH, dg(360))
    return P(f"Секторын радиус ${r}$ см, периметр ${2*r} + {pi_(l)}$ см. Төв өнцөг хэдэн градус вэ?", f"A sector has radius ${r}$ cm and perimeter ${2*r} + {pi_(l)}$ cm. How many degrees is its central angle?",
             n(t), [w(2 * t, "forgot-two", "Тойргийн уртыг $\\pi r$ гэж авчээ. Зөв нь $2\\pi r$.", "The circumference was taken as $\\pi r$. It is $2\\pi r$."), w(360 - t, "wrong-part", "Энэ нь тойргийн үлдсэн хэсгийн өнцөг.", "That is the angle of the rest of the circle."), w(Q(t, 2), "halved", "Төв өнцөг нумтайгаа тэнцүү. Хагаслахгүй.", "A central angle equals its arc. There is nothing to halve.")],
             (f"Периметр нь хоёр радиус ба нумаас бүрдэнэ. Хоёр радиус ${2*r}$ см тул нум ${pi_(l)}$ см. ${fr} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$, $\\theta = {t}^\\circ$.", f"The perimeter is two radii and the arc. Two radii are ${2*r}$ cm, so the arc is ${pi_(l)}$ cm. ${fr} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$, $\\theta = {t}^\\circ$."),
             ("Периметрийн аль хэсэг нь нум вэ?", "Which part of the perimeter is the arc?"), [f"Eq(Rational({t},360)*2*{r}, {S(l)})"])


@H.kind("figure", 2, [(40, 9), (35, 18), (54, 10)])
def _(t, r):
    l = Q(4 * r * t, 360)
    on = {"A": 270 - t, "B": 270 + t, "C": 110}
    near(angle(at(110), at(270 - t), at(270 + t)), t)
    return P(f"Зурагт $O$ төвтэй тойргийн радиус ${r}$ см, $\\angle ACB = {t}^\\circ$. $AB$ бага нумын урт хэдэн см вэ?" + PI[0], f"In the figure the circle with centre $O$ has radius ${r}$ cm, and $\\angle ACB = {t}^\\circ$. How many cm long is the smaller arc $AB$?" + PI[1],
             f"${pi_(l)}$", [w(f"${pi_(l / 2)}$", "central-not-doubled", "Багтсан өнцгийг төв өнцөг мэт хэрэглэжээ. Нум нь хоёр дахин их.", "The inscribed angle was used as a central angle. The arc is twice as large."), w(f"${pi_(l * r / 2)}$", "wrong-formula", "Энэ нь $AOB$ секторын талбай.", "That is the area of the sector $AOB$."), w(f"${pi_(2 * r - l)}$", "major-arc", "Энэ нь их нумын урт.", "That is the length of the larger arc.")],
             (f"$\\angle AOB = 2 \\cdot {t}^\\circ = {2*t}^\\circ$. Нумын урт ${F(2*t, 360)} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$ см.", f"$\\angle AOB = 2 \\cdot {t}^\\circ = {2*t}^\\circ$. The arc length is ${F(2*t, 360)} \\cdot 2\\pi \\cdot {r} = {pi_(l)}$ cm."),
             ("$AB$ нум хэдэн градус вэ?", "How many degrees is arc $AB$?"), [f"Eq(Rational(2*{t},360)*2*{r}, {S(l)})"],
             fig=wheel(on, [*sides("CA", "CB"), ang("C", "A", "B", f"{t}°")]))


@H.kind("modelling", 2, [(3, 5), (4, 6), (7, 4)])
def _(N, r):
    s = {3: 3, 4: 4, 7: 6}[N]
    st = s * 2 * r
    k = 1.5 if N == 7 else 2.0
    cs = {3: [(0, 0), (2, 0), (1, sqrt(3))], 4: [(0, 0), (2, 0), (2, 2), (0, 2)], 7: [at(60 * i, 2) for i in range(6)]}[N]
    pts = {f"c{i}": (x * k, y * k) for i, (x, y) in enumerate(cs)}
    if N == 7:
        pts["m"] = (0.0, 0.0)
    objs = [circle(c, k) for c in list(pts)]
    for i in range(s):
        a, b = pts[f"c{i}"], pts[f"c{(i+1) % s}"]
        near(dist(a, b), 2 * k)
        nx, ny = (b[1] - a[1]) / 2, (a[0] - b[0]) / 2
        pts[f"p{i}"], pts[f"q{i}"] = (a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny)
        g = degrees(atan2(ny, nx))
        objs += [seg(f"p{i}", f"q{i}", color="accent"), arc(f"c{(i+1) % s}", k, g, g + 360 / s, color="accent")]
    return P(f"Тус бүр нь ${r}$ см радиустай ${N}$ ижил хоолойг зурагт үзүүлснээр шахаж тавиад туузаар чанга нэг удаа ороожээ. Туузны урт хэдэн см вэ? Хариуг $a + b\\pi$ хэлбэрээр бичээрэй.", f"The figure shows ${N}$ equal pipes, each with radius ${r}$ cm, pressed together and wrapped once by a tight band. How many cm long is the band? Write the answer in the form $a + b\\pi$.",
             f"${st} + {pi_(2 * r)}$", [w(f"${st} + {pi_(2 * r * s)}$", "too-many-arcs", "Захын хоолой бүр дээр тууз бүтэн тойрог биш, нэг нумаар л хүрнэ. Нумууд нийлээд нэг тойрог болно.", "On each outer pipe the band covers only an arc, not a whole circle. The arcs together make one circle."), w(f"${st}$", "no-arcs", "Булан дахь нумуудыг мартжээ.", "The arcs at the corners were left out."), w(f"${st // 2} + {pi_(2 * r)}$", "radius-for-diameter", "Шулуун хэсэг бүрийн урт нь радиус биш, диаметртэй тэнцүү.", "Each straight part is as long as a diameter, not a radius.")],
             (f"Шулуун хэсэг ${s}$ байна, тус бүр зэргэлдээ хоёр төвийн хоорондох зайтай тэнцүү: ${s} \\cdot {2*r} = {st}$ см. Захын хоолой бүр дээр тууз ${360//s}^\\circ$ нумаар хүрнэ, нумууд нийлээд нэг тойрог: $2\\pi \\cdot {r} = {pi_(2*r)}$ см.", f"There are ${s}$ straight parts, each as long as the distance between two neighbouring centres: ${s} \\cdot {2*r} = {st}$ cm. On each outer pipe the band covers an arc of ${360//s}^\\circ$, together one full circle: $2\\pi \\cdot {r} = {pi_(2*r)}$ cm."),
             ("Туузыг шулуун хэсэг ба нум болгож хуваагаарай.", "Split the band into straight parts and arcs."), [f"Eq({s}*2*{r}, {st})", f"Eq({s}*Rational(360,{s})*2*{r}/360, 2*{r})"],
             fig=geo_fig(pts, objs, height=190))


@H.kind("modelling", 3, [(4, 10, 8), (4, 9, 6), (6, 12, 10)])
def _(a, b, L):
    v = Q(3 * L * L + (L - a) ** 2, 4)
    assert a < L <= b and v.q == 1 and L - a < b
    k = 4.6 / L
    pts = {i: (x * k, y * k) for i, (x, y) in {"A": (0, 0), "B": (b, 0), "C": (b, -a), "D": (0, -a)}.items()}
    pts |= {"n1": (b * k / 2, -0.45), "n2": (0.45, -a * k / 2)}
    objs = [arc("A", L * k, 0, 270, sector=True, fill=True, color="blue"), arc("D", (L - a) * k, 270, 360, sector=True, fill=True, color="blue"), polygon("A", "B", "C", "D"), note("n1", b), note("n2", a)]
    big1, big2 = pi_(Q(3 * L * L, 4)), pi_(Q((L - a) ** 2, 4))
    return P(f"Тэгш өнцөгт суурьтай байшингийн суурийн хэмжээ ${a} \\times {b}$ м. Морийг байшингийн гадна талд, $A$ буланд ${L}$ м урт аргамжаагаар уяжээ. Зурагт морь идээшлэх газрыг будсан. Энэ газрын талбай хэдэн м² вэ?" + PI[0], f"The base of a building is a rectangle of ${a} \\times {b}$ m. A horse is tied outside the building, at the corner $A$, with a rope ${L}$ m long. The figure shades the ground where the horse can graze. How many m² is the area of this ground?" + PI[1],
             f"${pi_(v)}$", [w(f"${big1}$", "missed-sector", f"Аргамжаа ${a}$ м талаас урт тул морь булан тойроод бага сектор дотор бас идээшилнэ.", f"The rope is longer than the ${a}$ m side, so the horse also goes round the corner into a small sector."), w(f"${pi_(L * L)}$", "whole-circle", "Энэ нь бүтэн дугуйн талбай. Байшин нэг хэсгийг нь хаана.", "That is the area of the whole disc. The building blocks part of it."), w(f"${pi_(Q(3 * L * L + L * L - a * a, 4))}$", "wrong-radius", f"Бага секторын радиус ${L} - {a}$ м. Түүнийг квадрат болгохын оронд квадратуудын ялгаврыг авчээ.", f"The small sector has radius ${L} - {a}$ m. The difference of the squares was taken instead of the square of the difference.")],
             (f"Радиус ${L}$ м, $270^\\circ$ сектор: ${F(3, 4)} \\cdot \\pi \\cdot {L}^2 = {big1}$. Булан тойроход аргамжаанаас ${L} - {a} = {L-a}$ м үлдэж, $90^\\circ$ сектор нэмэгдэнэ: ${F(1, 4)} \\cdot \\pi \\cdot {L-a}^2 = {big2}$. Нийт ${pi_(v)}$ м².",
              f"A sector of $270^\\circ$ with radius ${L}$ m: ${F(3, 4)} \\cdot \\pi \\cdot {L}^2 = {big1}$. Round the next corner ${L} - {a} = {L-a}$ m of rope is left, which adds a $90^\\circ$ sector: ${F(1, 4)} \\cdot \\pi \\cdot {L-a}^2 = {big2}$. In all ${pi_(v)}$ m²."),
             ("Будсан газар ямар радиустай хоёр сектороос бүрдэх вэ?", "What two sectors make up the shaded ground, and what are their radii?"), [f"Eq(Rational(3,4)*{L}**2 + Rational(1,4)*({L}-{a})**2, {v})"],
             fig=geo_fig(pts, objs, show="A", height=210))


@H.kind("figure", 3, [(6,), (9,), (10,)])
def _(s):
    k = 5.0
    pts = {"A": (0, 0), "B": (k, 0), "C": (k / 2, k * sqrt(3) / 2)}
    one = pi_(Q(s, 3))
    return P(f"Зурагт $ABC$ нь ${s}$ см талтай адил талт гурвалжин. $A$, $B$, $C$ орой бүрийг төв болгож, нөгөө хоёр оройг холбосон нум татжээ. Гурван нумаар хүрээлэгдсэн дүрсийн периметр хэдэн см вэ?" + PI[0], f"In the figure $ABC$ is an equilateral triangle with side ${s}$ cm. With each of the vertices $A$, $B$ and $C$ as centre, an arc is drawn that joins the other two vertices. How many cm is the perimeter of the figure bounded by the three arcs?" + PI[1],
             f"${pi_(s)}$", [w(f"${pi_(2 * s)}$", "whole-circle", "Энэ нь бүтэн нэг тойргийн урт. Гурван нум нийлээд хагас тойрог болно.", "That is one whole circle. The three arcs together make half a circle."), w(f"${one}$", "one-of-three", "Энэ нь нэг нумын урт.", "That is the length of one arc."), w(3 * s, "polygon", "Энэ нь гурвалжны периметр. Нум хөвчөөсөө урт.", "That is the perimeter of the triangle. An arc is longer than its chord.")],
             (f"Нум бүрийн радиус ${s}$ см, төв өнцөг $60^\\circ$. Нэг нум ${F(60, 360)} \\cdot 2\\pi \\cdot {s} = {one}$ см, гурав нь $3 \\cdot {one} = {pi_(s)}$ см.", f"Every arc has radius ${s}$ cm and central angle $60^\\circ$. One arc is ${F(60, 360)} \\cdot 2\\pi \\cdot {s} = {one}$ cm, and three are $3 \\cdot {one} = {pi_(s)}$ cm."),
             ("Нэг нумын радиус ба төв өнцгийг олоорой.", "Find the radius and the central angle of one arc."), [f"Eq(3*Rational(60,360)*2*{s}, {s})"],
             fig=geo_fig(pts, [*sides("AB", "BC", "CA", dashed=True), arc("A", k, 0, 60), arc("B", k, 120, 180), arc("C", k, 240, 300)], show="ABC", height=200))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэнэ. Шаардлагатай туслах шугамаа өөрөө татаарай.", "Bring several ideas together. Draw the helping lines you need."),
         ("Тойргийн чанаруудыг төстэй ба тэгш өнцөгт гурвалжинтай хослуулах.", "Combine the properties of circles with similar and right triangles."),
         ("Шүргэх цэгт радиус татаж, ижил нумд тулсан өнцгүүдийг тэмдэглэнэ.", "Draw radii to the points of tangency and mark angles on the same arc."))


@X.kind("multi-step", 3, [(5, 3), (10, 6), (13, 12)])
def _(r, d):
    s = 2 * int(sqrt(r * r - d * d))
    assert s * s == 4 * (r * r - d * d)
    m = 2 * r - s - 1
    v = 2 * m + 2
    return P(f"${r}$ см радиустай тойргийн төвөөс ${d}$ см зайд $P$ цэг оршино. $P$ цэгээр дайрсан, сантиметрээр хэмжсэн урт нь бүхэл тоо байх хэдэн өөр хөвч байх вэ?", f"A point $P$ is ${d}$ cm from the centre of a circle of radius ${r}$ cm. How many different chords through $P$ have a length that is a whole number of centimetres?",
             n(v), [w(m + 2, "one-of-two", "Энэ нь боломжит уртын тоо. Зарим уртад хоёр хөвч тохирно.", "That is the number of possible lengths. Some lengths belong to two chords."), w(v + 2, "double-count", "Хамгийн богино ба хамгийн урт хөвч тус бүр ганц байна.", "There is only one shortest chord and only one longest chord."), w(v - 2, "ends-missed", "Хамгийн богино ба хамгийн урт хөвчийг орхижээ.", "The shortest and the longest chord were left out.")],
             (f"$O$ нь төв бол хамгийн богино хөвч $OP$ хэрчимд перпендикуляр: $2\\sqrt{{{r}^2 - {d}^2}} = {s}$ см. Хамгийн урт нь диаметр, ${2*r}$ см. Энэ хоёр тус бүр ганц. Тэдгээрийн хооронд ${m}$ бүхэл урт байх ба урт бүрд тэгш хэмтэй хоёр хөвч тохирно: $2 + 2 \\cdot {m} = {v}$.",
              f"With $O$ as the centre, the shortest chord is perpendicular to $OP$: $2\\sqrt{{{r}^2 - {d}^2}} = {s}$ cm. The longest is the diameter, ${2*r}$ cm. There is one of each. The number of whole lengths between them is ${m}$, and each belongs to two symmetric chords: $2 + 2 \\cdot {m} = {v}$."),
             ("$P$ цэгээр дайрсан хамгийн богино ба хамгийн урт хөвчийг олоорой.", "Find the shortest and the longest chord through $P$."), [f"Eq(2*sqrt({r}**2-{d}**2), {s})", f"Eq(2 + 2*(2*{r}-{s}-1), {v})"])


@X.kind("multi-step", 3, [(3, 6), (10, 15), (4, 12)])
def _(a, b):
    r = Q(a * b, a + b)
    assert r.q == 1
    pts, k = fit({"C": (0, 0), "A": (0, a), "B": (b, 0), "O": (float(r), float(r))}, 8.5, 5)
    near(dist(pts["A"], pts["O"]) + dist(pts["O"], pts["B"]), hypot(a, b) * k)
    g = degrees(atan2(a, b))
    h = F(1, 2)
    inr = sp.latex((a + b - sp.sqrt(a * a + b * b)) / 2)
    return P(f"Зурагт тэгш өнцөгт гурвалжны катетууд $CA = {a}$, $CB = {b}$. $O$ төв нь $AB$ гипотенуз дээр орших хагас тойрог хоёр катетыг шүргэнэ. Хагас тойргийн радиусыг олоорой.", f"In the figure the legs of a right triangle are $CA = {a}$ and $CB = {b}$. A semicircle with its centre $O$ on the hypotenuse $AB$ touches both legs. Find the radius of the semicircle.",
             n(r), [w(f"${inr}$", "incircle", "Энэ нь гурвалжинд багтсан тойргийн радиус. Тэр тойрог гипотенузыг шүргэдэг.", "That is the radius of the circle inscribed in the triangle, which touches the hypotenuse."),
                    w(Q(a, 2), "assumed-midpoint", "$O$ нь $AB$ гипотенузын дундаж цэг биш.", "$O$ is not the midpoint of the hypotenuse $AB$."), w(Q(a + b, 2), "wrong-relation", "Энэ нь катетуудын дундаж. Радиус нь катет бүрээс богино байна.", "That is the mean of the legs. The radius is shorter than either leg.")],
             (f"$O$ цэгээс хоёр катет хүртэлх зай $r$. $AOC$ ба $BOC$ гурвалжны талбайн нийлбэр: ${h} \\cdot {a}r + {h} \\cdot {b}r = {h} \\cdot {a} \\cdot {b}$. ${a+b}r = {a*b}$, $r = {r}$.", f"$O$ is $r$ away from both legs. Add the areas of triangles $AOC$ and $BOC$: ${h} \\cdot {a}r + {h} \\cdot {b}r = {h} \\cdot {a} \\cdot {b}$. ${a+b}r = {a*b}$, $r = {r}$."),
             ("$CO$ хэрчим гурвалжныг хоёр хэсэгт хуваана. Хэсэг бүрийн өндөр юутай тэнцүү вэ?", "The segment $CO$ divides the triangle into two parts. What is the height of each part?"), [f"Eq({r}*({a}+{b}), {a}*{b})", f"Eq(Rational({r},{a}) + Rational({r},{b}), 1)"],
             fig=geo_fig(pts, [*sides("CA", "CB", "AB"), arc("O", float(r) * k, 180 - g, 360 - g), ang("C", "A", "B", right=True)], show="ABCO", height=190))


@X.kind("multi-step", 3, [(3, 5, 7), (7, 8, 13), (5, 16, 19)])
def _(p, q, s):
    assert p * p + q * q + p * q == s * s
    r = s / sqrt(3)
    t = degrees(2 * asin(p / (2 * r)))
    on = {"A": 90, "B": 210, "C": 330, "P": 210 + t}
    near(dist(at(on["P"]), at(330)) / R * r, q)
    return P(f"Зурагт адил талт $ABC$ гурвалжин тойрогт багтсан. $P$ цэг $A$ оройг агуулаагүй $BC$ нум дээр оршино, $PB = {p}$, $PC = {q}$. $ABC$ гурвалжны талын уртыг олоорой.", f"In the figure the equilateral triangle $ABC$ is inscribed in a circle. $P$ lies on the arc $BC$ that does not contain $A$, with $PB = {p}$ and $PC = {q}$. Find the side of triangle $ABC$.",
             n(s), [w(p + q, "wrong-relation", "$BPC$ гурвалжны $BC$ тал $PB + PC$ нийлбэрээс богино.", "In triangle $BPC$ the side $BC$ is shorter than $PB + PC$."), w(f"${sq(p*p + q*q)}$", "assumed-right", "$\\angle BPC$ тэгш өнцөг биш.", "$\\angle BPC$ is not a right angle."),
                    w(f"${sq(p*p + q*q - p*q)}$", "wrong-angle", "$\\angle BPC$ өнцгийг $60^\\circ$ гэж авчээ. Тэр нь $\\angle BAC$ өнцгийн эсрэг өнцөг.", "$\\angle BPC$ was taken as $60^\\circ$. It is the angle opposite $\\angle BAC$.")],
             (f"$ABPC$ тойрогт багтсан тул $\\angle BPC = 180^\\circ - 60^\\circ = 120^\\circ$. Косинусын теоремоор $BC^2 = {p}^2 + {q}^2 - 2 \\cdot {p} \\cdot {q} \\cdot \\cos 120^\\circ = {p*p} + {q*q} + {p*q} = {s*s}$, $BC = {s}$.",
              f"$ABPC$ is inscribed in the circle, so $\\angle BPC = 180^\\circ - 60^\\circ = 120^\\circ$. By the law of cosines $BC^2 = {p}^2 + {q}^2 - 2 \\cdot {p} \\cdot {q} \\cdot \\cos 120^\\circ = {p*p} + {q*q} + {p*q} = {s*s}$, $BC = {s}$."),
             ("Эхлээд $\\angle BPC$ өнцгийг олоорой.", "Find $\\angle BPC$ first."), [f"Eq({p}**2 + {q}**2 - 2*{p}*{q}*cos(2*pi/3), {s}**2)"],
             fig=wheel(on, sides("AB", "BC", "CA", "PB", "PC"), O=False))


@X.kind("multi-step", 3, [(12, 9), (8, 8), (24, 16)])
def _(a, b):
    r = Q(a, 2)
    x = r * r / b
    v = b + x
    assert x.q == 1 and x < b and r <= b
    pts, k = fit({"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (0, float(x)), "M": (a / 2, 0), "T": mix((a, b), (0, float(x)), b / float(v))}, 8, 5.4)
    near(dist(pts["T"], pts["M"]), float(r) * k)
    near(dist(pts["C"], pts["E"]) / k, v)
    objs = [arc("M", float(r) * k, 0, 180), *sides("AB", "BC", "CD", "DA"), seg("C", "E", color="accent")]
    beside(pts, objs, [("A", "B", -1, a), ("B", "C", -1, b)])
    box = (f"$ABCD$ квадратын тал ${a}$.", "квадратын", f"a square with side ${a}$") if a == b else (f"$ABCD$ тэгш өнцөгтийн $AB = {a}$, $BC = {b}$.", "тэгш өнцөгтийн", f"a rectangle with $AB = {a}$ and $BC = {b}$")
    return P(f"Зурагт {box[0]} $AB$ диаметртэй хагас тойргийг {box[1]} дотор татжээ. $CE$ хэрчим хагас тойргийг шүргэнэ, $E$ нь $AD$ тал дээр оршино. $CE$ хэрчмийн уртыг олоорой.",
             f"In the figure $ABCD$ is {box[2]}. A semicircle with diameter $AB$ is drawn inside it. The segment $CE$ touches the semicircle, and $E$ lies on side $AD$. Find the length of $CE$.",
             n(v), [w(x, "stopped-early", "Энэ нь $AE$.", "That is $AE$."), w(b, "part-for-whole", "Энэ нь $C$ цэгээс шүргэх цэг хүртэлх хэсэг. Цааш нь $E$ хүртэл үргэлжилнэ.", "That is only the part from $C$ to the point of tangency. The segment goes on to $E$."), w(b + r, "wrong-relation", "$E$ цэгээс татсан шүргэгчийг радиустай тэнцүү гэж үзжээ.", "That takes the tangent from $E$ to be equal to the radius.")],
             (f"$C$ цэгээс татсан хоёр шүргэгч тус бүр ${b}$, $E$ цэгээс татсан хоёр шүргэгч тус бүр $AE = x$. $CE = {b} + x$, $DE = {b} - x$, $CD = {a}$ тул $({b} + x)^2 = {a}^2 + ({b} - x)^2$. ${4*b}x = {a*a}$, $x = {x}$, $CE = {v}$.",
              f"The two tangents from $C$ are ${b}$ each, and the two from $E$ are $AE = x$ each. $CE = {b} + x$, $DE = {b} - x$ and $CD = {a}$, so $({b} + x)^2 = {a}^2 + ({b} - x)^2$. ${4*b}x = {a*a}$, $x = {x}$, $CE = {v}$."),
             ("$BC$ ба $AE$ нь мөн шүргэгч. $CE$ хэрчмийг тэдгээрээр илэрхийлээрэй.", "$BC$ and $AE$ are tangents too. Write $CE$ with them."), [f"Eq(({b}+{x})**2, {a}**2 + ({b}-{x})**2)", f"Eq({b}+{x}, {v})"],
             fig=geo_fig(pts, objs, show="ABCDE", height=210))


@X.kind("multi-step", 3, [(36, 9), (9, 9), (16, 4)])
def _(a, b):
    ra, rb = int(sqrt(a)), int(sqrt(b))
    rc = Q(ra * rb, ra + rb)
    c = rc ** 2
    xb, xc = 2.0 * ra * rb, 2.0 * ra * float(rc)
    near(xb - xc, 2 * rb * float(rc))
    pts = {"a": (0, a), "b": (xb, b), "c": (xc, float(c)), "l": (-a * 1.05, 0), "r": (max(xb + b, a) * 1.03, 0)}
    near(dist(pts["a"], pts["b"]), a + b)
    near(dist(pts["a"], pts["c"]), a + float(c))
    near(dist(pts["b"], pts["c"]), b + float(c))
    k = min(9 / (pts["r"][0] - pts["l"][0]), 6 / (2 * a))
    pts = {i: (x * k, y * k) for i, (x, y) in pts.items()}
    two_ = (f"${a}$ радиустай хоёр ижил тойрог", f"two equal circles with radius ${a}$") if a == b else (f"${a}$ ба ${b}$ радиустай хоёр тойрог", f"two circles with radii ${a}$ and ${b}$")
    return P(f"Зурагт {two_[0]} бие биеэ гаднаас нь шүргэж, нэг шулууныг мөн шүргэнэ. Тэдгээрийн хооронд орших бага тойрог хоёр тойрог ба шулууныг шүргэнэ. Бага тойргийн радиусыг олоорой.",
             f"In the figure {two_[1]} touch each other from outside, and both touch the same line. The small circle between them touches both circles and the line. Find the radius of the small circle.",
             n(c), [w(rc, "no-square", "Энэ нь радиусын квадрат язгуур.", "That is the square root of the radius."), w(Q(a * b, a + b), "wrong-relation", "Радиусуудыг биш, шулуун дээрх шүргэх цэгүүдийн хоорондох зайг нэмнэ.", "Add the distances between the points of tangency on the line, not the radii."), w(2 * ra * rb, "stopped-early", "Энэ нь өгөгдсөн хоёр тойргийн шулуун дээрх шүргэх цэгүүдийн хоорондох зай.", "That is the distance between the points where the two given circles touch the line.")],
             (f"$R$, $r$ радиустай, бие биеэ шүргэсэн хоёр тойргийн шулуун дээрх шүргэх цэгүүдийн зай $\\sqrt{{(R + r)^2 - (R - r)^2}} = 2\\sqrt{{Rr}}$. Бага радиус $x$ бол $2\\sqrt{{{a}x}} + 2\\sqrt{{{b}x}} = 2\\sqrt{{{a} \\cdot {b}}}$. ${ra+rb}\\sqrt{{x}} = {ra*rb}$, $\\sqrt{{x}} = {rat(rc)}$, $x = {rat(c)}$.",
              f"For two touching circles with radii $R$ and $r$, the points where they touch the line are $\\sqrt{{(R + r)^2 - (R - r)^2}} = 2\\sqrt{{Rr}}$ apart. With the small radius $x$, $2\\sqrt{{{a}x}} + 2\\sqrt{{{b}x}} = 2\\sqrt{{{a} \\cdot {b}}}$. ${ra+rb}\\sqrt{{x}} = {ra*rb}$, $\\sqrt{{x}} = {rat(rc)}$, $x = {rat(c)}$."),
             ("Шулуун дээрх хоёр шүргэх цэгийн зайг радиусуудаар нь илэрхийлээрэй.", "Write the distance between two points of tangency on the line with the radii."), [f"Eq(2*sqrt({a}*{S(c)}) + 2*sqrt({b}*{S(c)}), 2*sqrt({a}*{b}))"],
             fig=geo_fig(pts, [circle("a", a * k), circle("b", b * k), circle("c", float(c) * k, color="accent"), seg("l", "r")], height=210))


@X.kind("multi-step", 3, [(4, 3, 5), (12, 5, 13), (15, 8, 17)])
def _(a, b, d):
    s = Q(a + b + d, 2)
    pts, k = fit({"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (a + b, 0), "F": (a + b, a), "G": (a, a), "l": (-0.15 * a, 0), "r": (a + b + 0.35 * a, 0)}, 9, 5)
    return P(f"${a} \\times {b}$ см тэгш өнцөгт шулууны дагуу баруун тийш гулсахгүйгээр өнхөрнө. Зурагт эхний ба дараагийн (тасархай) байрлалыг харуулав. $AB$ тал дахин шулуун дээр хэвтэх хүртэл $A$ оройн туулсан замын урт хэдэн см вэ?" + PI[0],
             f"A ${a} \\times {b}$ cm rectangle rolls to the right along a line without slipping. The figure shows its first position and the next one (dashed). How many cm does the vertex $A$ travel until side $AB$ lies on the line again?" + PI[1],
             f"${pi_(s)}$", [w(f"${pi_(Q(a + b, 2))}$", "missed-arc", "Нэг нумыг орхижээ. $C$ оройг тойрон эргэхэд $A$ орой диагональтай тэнцүү радиустай нумаар явна.", "One arc is missing. While the rectangle turns about $C$, $A$ moves on an arc whose radius is the diagonal."), w(f"${pi_(a + b + d)}$", "half-turn", "Эргэлт бүр $180^\\circ$ биш, $90^\\circ$.", "Each turn is $90^\\circ$, not $180^\\circ$."), w(2 * (a + b), "straight-path", "Энэ нь тэгш өнцөгтийн шилжсэн зай. $A$ орой нумаар явна.", "That is how far the rectangle moves along the line. The vertex $A$ travels along arcs.")],
             (f"$B$, $C$, $D$ оройг тойрон $90^\\circ$ эргэх бүрд $A$ орой ${a}$, $\\sqrt{{{a}^2 + {b}^2}} = {d}$, ${b}$ радиустай нум зурна. $A$ оройг тойрон эргэхэд өөрөө хөдлөхгүй. Зам: ${F(90, 360)} \\cdot 2\\pi({a} + {d} + {b}) = {pi_(s)}$ см.",
              f"During the turns of $90^\\circ$ about $B$, $C$ and $D$, the vertex $A$ draws arcs with radii ${a}$, $\\sqrt{{{a}^2 + {b}^2}} = {d}$ and ${b}$. During the turn about $A$ it stays still. The path is ${F(90, 360)} \\cdot 2\\pi({a} + {d} + {b}) = {pi_(s)}$ cm."),
             ("Алхам бүрд тэгш өнцөгт аль оройг тойрон эргэж байгааг тогтоогоорой.", "At each step, settle the vertex about which the rectangle is turning."), [f"Eq({a}**2 + {b}**2, {d}**2)", f"Eq(Rational(90,360)*2*({a}+{b}+{d}), {S(s)})"],
             fig=geo_fig(pts, [seg("l", "r"), *sides("BC", "CD", "DA"), *sides("EF", "FG", "GB", dashed=True)], show="ABCD", height=180))


PARTS = [A, B, C, D, E, FF, G, H, X]
