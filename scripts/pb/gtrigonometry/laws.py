# -*- coding: utf-8 -*-
"""Trigonometry · Laws of sines and cosines.

Skill: work with any triangle: S = (1/2)ab sin C, the law of sines with the
radius of the circumscribed circle, the law of cosines both ways, two sides
with an angle that is not between them, bearings and field measurement, and
quadrilaterals cut into triangles.
What goes wrong: an angle that is not between the two sides, a side paired
with the wrong angle, the minus sign of an obtuse cosine, the second angle
with the same sine forgotten or kept when it does not fit, 2R read as R,
the angle of a turn read straight off two bearings.
Can do it: say from the given facts how many triangles there are, pick the
law that starts, and chain two or three triangles to a length nobody measured.
"""
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, ang, circle, note, seg, table
from ggeometry.trigonometry import L, an, dist, geo_fig, loop, mid, n, ok, pol, r2, r3, third, tx, z

UNIT, PREFIX = "laws-of-sines-and-cosines", "tri-lw"
TITLE = ("Синусын ба косинусын теорем", "Laws of Sines & Cosines")
BLURB = ("Дурын гурвалжны талбай, синусын ба косинусын теорем, багтаасан тойргийн радиус, хэдэн гурвалжин байхыг тогтоох, азимут ба газрын хэмжилт, дөрвөн өнцөгтийг гурвалжинд хуваах.",
         "The area of any triangle, the laws of sines and cosines, the radius of the circumscribed circle, how many triangles fit, bearings and surveying, and quadrilaterals cut into triangles.")
MASTERY = {
    "skill": ("Синусын ба косинусын теорем, синустай талбайн томьёогоор дурын гурвалжны тал, өнцөг, талбайг олно.",
              "Find sides, angles and areas of any triangle with the laws of sines and cosines and the sine formula for area."),
    "mistakes": [
        ("Талбайн томьёонд хоёр талын хооронд оршдоггүй өнцгийг авах.", "Using an angle that is not between the two sides in the area formula."),
        ("Синусын теоремд талыг эсрэг биш өнцөгтэй нь хослуулах.", "Pairing a side with an angle that is not opposite it in the law of sines."),
        ("Мохоо өнцгийн косинусын сөрөг тэмдгийг алдах.", "Losing the minus sign of the cosine of an obtuse angle."),
        ("Ижил синустай хоёр өнцөг байдгийг мартах, эсвэл гурвалжинд багтахгүйг нь үлдээх.", "Forgetting that two angles have the same sine, or keeping one that does not fit in the triangle."),
        ("Синусын теоремын харьцааг $2R$ биш $R$ гэж унших.", "Reading the ratio in the law of sines as $R$, not $2R$."),
    ],
    "canDo": ("Өгөгдлөөс хэдэн гурвалжин гарахыг хэлж, тохирох теоремыг олж, хэд хэдэн гурвалжнаар дамжуулан хэмжээгүй уртыг олно.",
              "Say how many triangles the given facts allow, find the law that works, and reach a length nobody measured through two or three triangles."),
}
WHY.update({
    "not-between": ("Томьёоны өнцөг хоёр талын хооронд байх ёстой.", "The angle in the formula must lie between the two sides."),
    "forgot-half": ("Гурвалжны талбайд $\\frac{1}{2}$ үржигдэхүүн бий.", "The area of a triangle has the factor $\\frac{1}{2}$."),
    "half-twice": ("$\\frac{1}{2}$ үржигдэхүүнийг хоёр удаа авчээ.", "The factor $\\frac{1}{2}$ was used twice."),
    "no-sine": ("Өнцгийн синусаар үржүүлээгүй байна.", "The sine of the angle is missing."),
    "swapped": ("Тал бүр өөрийн эсрэг өнцгийн синустай хамт орно.", "Each side goes with the sine of its own opposite angle."),
    "one-ratio": ("Энд хоёр тал хоёулаа өөр. Зөвхөн нэгийг нь тооцжээ.", "Both sides are different here. Only one of them was counted."),
    "not-asked": ("Энэ нь завсрын утга. Бодлого өөр зүйл асуусан.", "That is a step on the way, not what the problem asks for."),
    "no-root": ("Энэ нь уртын квадрат. Язгуур аваагүй байна.", "That is the square of the length. The root was not taken."),
    "right-angle": ("Энэ өнцөг $90^\\circ$ биш тул Пифагорын теорем тохирохгүй.", "This angle is not $90^\\circ$, so the Pythagorean theorem does not fit."),
    "sign": ("Косинустай гишүүний тэмдгийг дахин шалгаарай.", "Check the sign of the term with the cosine again."),
    "one-of-two": ("Хоёр гурвалжин бий. Нэгийг нь орхижээ.", "There are two triangles. One is missing."),
    "special": ("Өнцгийн яг утгыг дахин шалгаарай.", "Check the exact value for the angle again."),
    "test-it": ("Тодорхой тоотой гурвалжин авч шалгаарай.", "Test it on triangles with real numbers."),
    "two-r": ("Синусын теоремын харьцаа $R$ биш, $2R$-тэй тэнцүү.", "The ratio in the law of sines equals $2R$, not $R$."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
})


# --- helpers ----------------------------------------------------------------
_p, _m = (sp.sqrt(6) + r2) / 4, (sp.sqrt(6) - r2) / 4
_SN = {15: _m, 30: Q(1, 2), 45: r2 / 2, 60: r3 / 2, 75: _p, 90: sp.Integer(1), 105: _p, 120: r3 / 2, 135: r2 / 2, 150: Q(1, 2), 165: _m}
_TX = {15: "\\frac{\\sqrt{6} - \\sqrt{2}}{4}", 75: "\\frac{\\sqrt{6} + \\sqrt{2}}{4}"}


def sn(a):
    return _SN[a] if a in _SN else sp.Float(math.sin(math.radians(a)), 15)


def cs(a):
    return -sn(a - 90) if a > 90 else sn(90 - a) if a < 90 else sp.Integer(0)


def ls(a):
    """The exact sine as printed."""
    a = 180 - a if a > 90 else a
    return _TX.get(a) or L(sn(a))


def lc(a):
    return ("-" if a > 90 else "") + ls(abs(90 - a))


def cl(v):
    """One exact value from any product or quotient of the values above."""
    return sp.expand(sp.radsimp(sp.expand(sp.sympify(v))))


def g_(a):
    return f"${a}^\\circ$"


def sd(a):
    return f"\\sin {a}^\\circ"


def cd(a):
    return f"\\cos {a}^\\circ"


def si(a):
    return f"sin(pi*{a}/180)"


def co(a):
    return f"cos(pi*{a}/180)"


def same(t):
    """(mn, en) when the working is maths only."""
    return (t, t)


def pl(v):
    """A term after an expression: + v or - |v|."""
    s = L(v)
    return f"- {s[1:]}" if s.startswith("-") else f"+ {s}"


def three(a):
    return f"{a:03d}"


def V2(a, b):
    return f"${L(a)},\\ {L(b)}$"


def closed(a, b, g):
    """The side opposite the angle g between a and b."""
    return cl(sp.sqrt(cl(sp.sympify(a) ** 2 + sp.sympify(b) ** 2 - 2 * a * b * cs(g))))


def bear(o, r, b):
    """The point r away from o on the bearing b."""
    return pol(o, r, 90 - b)


def both(make):
    """A figure with a north letter: Х in Mongolian, N in English."""
    return (make("Х"), make("N"))


def circum(p):
    """The centre of the circle through three points."""
    (ax, ay), (bx, by), (cx, cy) = p
    k = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    s = [x * x + y * y for x, y in p]
    return ((s[0] * (by - cy) + s[1] * (cy - ay) + s[2] * (ay - by)) / k, (s[0] * (cx - bx) + s[1] * (ax - cx) + s[2] * (bx - ax)) / k)


def ringed(P0, objs, rings, show, height):
    """A figure with circles (centre, radius). Hidden points keep each circle inside the frame,
    and hidden chords make the labels keep off it; the chords are taken out again."""
    pts, out, tmp = dict(P0), [], []
    for i, (o, r) in enumerate(rings):
        r = float(r)
        pts |= {f"o{i}": o, **{f"z{i}_{j}": pol(o, r, 7.5 * j) for j in range(48)}}
        out.append(circle(f"o{i}", r))
        tmp += [seg(f"z{i}_{j}", f"z{i}_{(j + 1) % 48}") for j in range(48)]
    f = geo_fig(pts, out + objs + tmp, show=show, height=height)
    g = f["geo"]
    keep = {f"z{i}_{j}" for i in range(len(rings)) for j in (0, 12, 24, 36)}
    g["objects"] = [x for x in g["objects"] if not str(x.get("from", "")).startswith("z")]
    g["points"] = [q for q in g["points"] if not q["id"].startswith("z") or q["id"] in keep]
    g["hidePoints"] = [i for i in g["hidePoints"] if not i.startswith("z") or i in keep]
    return f


def count(a, b, al):
    """How many triangles have the side a opposite the angle al, and the side b."""
    h = float(b) * math.sin(math.radians(al))
    a, b = float(a), float(b)
    if al >= 90:
        return 1 if a > b else 0
    if abs(a - h) < 1e-9:
        return 1
    return 0 if a < h else 2 if a < b else 1


AZ = ("Азимут гэдэг нь хойд зүгээс цагийн зүүний дагуу хэмжсэн өнцөг. Түүнийг гурван оронтой бичнэ.", "A bearing is an angle measured clockwise from north. It is written with three digits.")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дурын гурвалжны талбай", "The area of any triangle"),
         ("Хоёр тал ба тэдгээрийн хоорондох өнцгийг олж тэмдэглээрэй. Хариуг яг утгаар бичнэ.", "Find two sides and the angle between them. Give exact answers."),
         ("Гурвалжны талбайг хоёр тал ба хоорондох өнцгөөр олох, талбайнуудыг харьцуулах.", "Find the area of a triangle from two sides and the angle between them, and compare areas."),
         ("$S = \\frac{1}{2}ab\\sin C$, $C$ нь $a$ ба $b$ талын хоорондох өнцөг. $\\sin(180^\\circ - C) = \\sin C$.", "$S = \\frac{1}{2}ab\\sin C$, where $C$ is the angle between the sides $a$ and $b$. $\\sin(180^\\circ - C) = \\sin C$."))


@A.kind("figure", 1, [(12, sp.Integer(7), 150), (9, 4 * r2, 135), (10, sp.Integer(6), 120)])
def _(c, b, g):
    S = cl(c * b * sn(g) / 2)
    P0 = {"A": (0, 0), "B": (c, 0), "C": pol((0, 0), float(b), g)}
    ok(an(P0["A"], P0["B"], P0["C"]), g)
    fig = geo_fig(P0, loop("A", "B", "C", lab=(str(c), None, tx(b))) + [ang("A", "B", "C", f"{g}°")], show="ABC", height=150)
    return P("Зургийн тоогоор $ABC$ гурвалжны талбайн яг утгыг олоорой.", "Use the numbers in the figure to find the exact area of triangle $ABC$.",
             n(S), [(n(2 * S), "forgot-half"), (n(cl(c * b / 2)), "no-sine"), (n(S / 2), "half-twice"), (n(cl(-c * b * cs(g) / 2)), "special", ("Синусын оронд косинусын утгыг авчээ.", "The value of the cosine was used in place of the sine."))],
             same(f"${sd(g)} = {sd(180-g)} = {ls(g)}$, $S = \\frac{{1}}{{2}} \\cdot {c} \\cdot {L(b)} \\cdot {ls(g)} = {L(S)}$."),
             (f"${sd(g)} = {sd(180-g)}$ гэдгийг ашиглаарай.", f"Use ${sd(g)} = {sd(180-g)}$."), [z(f"{c}*({b})*{si(g)}/2", S)], fig=fig)


@A.kind("compare", 2, [(20, 20), (50, 20), (25, 40)])
def _(p, q):
    v = Q((100 + p) * (100 - q), 100)
    x, y = Q(100 + p, 100), Q(100 - q, 100)
    D = lambda t: f"{float(t):g}"
    pc = lambda t: f"${D(t)}\\%$"
    return P(f"Гурвалжны нэг талыг ${p}\\%$-иар уртасгаж, нөгөө талыг ${q}\\%$-иар богиносгов. Энэ хоёр талын хоорондох өнцөг өөрчлөгдөөгүй. Шинэ талбай хуучин талбайн хэдэн хувь вэ?", f"One side of a triangle is made ${p}\\%$ longer and another side ${q}\\%$ shorter. The angle between these two sides stays the same. What percent of the old area is the new area?",
             pc(v), [(pc(100 + p - q), "arith", ("Хувиудыг нэмж, хасаж болохгүй. Талбайд хоёр тал үржигдэж ордог.", "The percents cannot be added and subtracted. The two sides are multiplied in the area.")), (pc(100 + p), "one-ratio"), (pc(100 - q), "one-ratio"), (pc(v / 2), "half-twice", ("$\\frac{1}{2}$ үржигдэхүүн хоёр талбайд хоёуланд нь байгаа тул хураагдана.", "The factor $\\frac{1}{2}$ is in both areas, so it cancels."))],
             (f"$\\frac{{1}}{{2}} \\cdot {D(x)}a \\cdot {D(y)}b\\sin C = {D(x*y)} \\cdot \\frac{{1}}{{2}}ab\\sin C$. Шинэ талбай хуучин талбайн ${D(v)}\\%$.", f"$\\frac{{1}}{{2}} \\cdot {D(x)}a \\cdot {D(y)}b\\sin C = {D(x*y)} \\cdot \\frac{{1}}{{2}}ab\\sin C$. The new area is ${D(v)}\\%$ of the old one."),
             ("Шинэ талуудыг $a$, $b$-ээр илэрхийлж томьёонд орлуулаарай.", "Write the new sides in terms of $a$ and $b$ and put them into the formula."), [f"Eq(Rational({x.p},{x.q})*Rational({y.p},{y.q})*100, Rational({v.p},{v.q}))"])


@A.kind("find-the-mistake", 2, [(8, 30), (10, 75), (6, 45)])
def _(a, al):
    b = 180 - 2 * al
    S = cl(Q(a * a, 2) * sn(b))
    P0 = {"A": (0, 0), "B": pol((0, 0), a, al)}
    P0["C"] = (2 * P0["B"][0], 0)
    ok(dist(P0["B"], P0["C"]), a), ok(an(P0["B"], P0["A"], P0["C"]), b)
    fig = geo_fig(P0, loop("A", "B", "C", lab=(str(a), str(a))) + [ang("A", "B", "C", f"{al}°")], show="ABC", height=170)
    ex = f"\\frac{{1}}{{2}} \\cdot {a} \\cdot {a}{sd(al)}"
    return P(f"Зургийн гурвалжны талбайг Бат $S = {ex}$ гэж олов. Энэ буруу. Зөв талбайг олоорой.", f"Bat found the area of the triangle in the figure as $S = {ex}$. This is wrong. Find the correct area.",
             n(S), [(n(cl(Q(a * a, 2) * sn(al))), "not-between", (f"Энэ нь Батын хариу. ${al}^\\circ$ өнцөг $AB$ ба $AC$ талын хооронд байна, $AB$ ба $BC$ талын хооронд биш.", f"That is Bat's answer. The angle of ${al}^\\circ$ is between $AB$ and $AC$, not between $AB$ and $BC$.")), (n(2 * S), "forgot-half"), (n(S / 2), "half-twice"), (n(Q(a * a, 2)), "no-sine")],
             (f"$AB = BC$ тул $\\angle C = \\angle A = {al}^\\circ$, $\\angle B = {b}^\\circ$. $S = \\frac{{1}}{{2}} \\cdot {a} \\cdot {a}{sd(b)} = {L(S)}$.", f"$AB = BC$, so $\\angle C = \\angle A = {al}^\\circ$ and $\\angle B = {b}^\\circ$. $S = \\frac{{1}}{{2}} \\cdot {a} \\cdot {a}{sd(b)} = {L(S)}$."),
             ("$AB$ ба $BC$ талын хоорондох өнцөг хэдэн градус вэ?", "How many degrees is the angle between $AB$ and $BC$?"), [z(f"{a}**2*{si(b)}/2", S)], fig=fig)


@A.kind("figure", 2, [(6, 8, 9, 6, 16), (5, 12, 10, 9, 20), (10, 6, 4, 3, 25)])
def _(ab, bc, bd, be, S):
    s = Q(2 * S, ab * bc)
    assert s < 1
    w = math.degrees(math.asin(s))
    x, k = Q(S * bd * be, ab * bc), Q(bd * be, ab * bc)
    P0 = {"A": (-ab, 0), "B": (0, 0), "D": (bd, 0), "C": pol((0, 0), bc, 180 - w), "E": pol((0, 0), be, -w)}
    ok(ab * bc * math.sin(math.radians(an(P0["B"], P0["A"], P0["C"]))) / 2, S)
    ok(bd * be * math.sin(math.radians(an(P0["B"], P0["D"], P0["E"]))) / 2, x)
    fig = geo_fig(P0, [seg("A", "B", str(ab)), seg("B", "D", str(bd)), seg("B", "C", str(bc)), seg("B", "E", str(be)), seg("A", "C"), seg("D", "E")], show="ABCDE", height=210)
    return P(f"Зурагт $AD$ ба $CE$ хэрчим $B$ цэгт огтлолцоно. $AB = {ab}$, $BC = {bc}$, $BD = {bd}$, $BE = {be}$. $ABC$ гурвалжны талбай ${S}$. $DBE$ гурвалжны талбайг олоорой.", f"In the figure the segments $AD$ and $CE$ meet at $B$. $AB = {ab}$, $BC = {bc}$, $BD = {bd}$ and $BE = {be}$. The area of triangle $ABC$ is ${S}$. Find the area of triangle $DBE$.",
             n(x), [(n(Q(S * bd, ab)), "one-ratio"), (n(Q(S * be, bc)), "one-ratio"), (n(Q(S * ab * bc, bd * be)), "arith", ("Харьцааг урвуугаар нь авчээ.", "The ratio was taken upside down.")), (n(S), "test-it", ("$B$ орой дээрх өнцгүүд тэнцүү боловч талууд нь өөр.", "The angles at $B$ are equal, but the sides are different."))],
             (f"$\\angle ABC = \\angle DBE$ тул синус нь тэнцүү. Хоёр талбайн харьцаа $\\frac{{{bd} \\cdot {be}}}{{{ab} \\cdot {bc}}} = {L(k)}$, иймд $DBE$ гурвалжны талбай ${S} \\cdot {L(k)} = {L(x)}$.", f"$\\angle ABC = \\angle DBE$, so their sines are equal. The ratio of the areas is $\\frac{{{bd} \\cdot {be}}}{{{ab} \\cdot {bc}}} = {L(k)}$, and the area of triangle $DBE$ is ${S} \\cdot {L(k)} = {L(x)}$."),
             ("Хоёр талбайг $B$ орой дээрх өнцгөөр илэрхийлээд харьцуулаарай.", "Write both areas with the angle at $B$ and compare them."), [f"Eq(Rational({2*S},{ab*bc})*{bd}*{be}/2, Rational({x.p},{x.q}))"], fig=fig)


@A.kind("multi-step", 3, [(30, 45, 10, 10 * r2), (45, 60, 4 * r2, 4 * r3), (30, 120, 6, 6 * r3)])
def _(al, ga, a, c):
    be = 180 - al - ga
    a = sp.sympify(a)
    ok(a / sn(al), c / sn(ga))
    S = cl(a * c * sn(be) / 2)
    P0 = {"A": (0, 0), "B": pol((0, 0), float(c), al), "C": (float(a * sn(be) / sn(al)), 0)}
    ok(dist(P0["B"], P0["C"]), a), ok(an(P0["C"], P0["A"], P0["B"]), ga)
    fig = geo_fig(P0, loop("A", "B", "C", lab=(tx(c), tx(a))) + [ang("A", "B", "C", f"{al}°"), ang("C", "A", "B", f"{ga}°")], show="ABC", height=180)
    v = {105: f"${sd(105)} = {sd(75)} = \\sin(45^\\circ + 30^\\circ) = {ls(75)}$. ", 75: f"${sd(75)} = \\sin(45^\\circ + 30^\\circ) = {ls(75)}$. "}.get(be, "")
    return P("Зурагт өгсөн тоогоор $ABC$ гурвалжны талбайн яг утгыг олоорой.", "Find the exact area of triangle $ABC$ from the numbers given in the figure.",
             n(S), [(n(cl(a * c * sn(al) / 2)), "not-between", (f"${al}^\\circ$ өнцөг $AB$ ба $BC$ талын хооронд биш.", f"The angle of ${al}^\\circ$ is not between $AB$ and $BC$.")), (n(cl(a * c * sn(ga) / 2)), "not-between", (f"${ga}^\\circ$ өнцөг $AB$ ба $BC$ талын хооронд биш.", f"The angle of ${ga}^\\circ$ is not between $AB$ and $BC$.")), (n(2 * S), "forgot-half"), (n(S / 2), "half-twice")],
             same(f"$\\angle B = 180^\\circ - {al}^\\circ - {ga}^\\circ = {be}^\\circ$. {v}$S = \\frac{{1}}{{2}} \\cdot {L(c)} \\cdot {L(a)} \\cdot {ls(be)} = {L(S)}$."),
             ("Урт нь өгөгдсөн хоёр талын хоорондох өнцгийг эхэлж олоорой.", "First find the angle between the two sides whose lengths are given."), [z(f"({a})*({c})*{si(be)}/2", S)], fig=fig)


@A.kind("multi-step", 3, [(120, 3, 6), (60, 4, 12), (90, 10, 15)])
def _(g, b, c):
    h = g // 2
    x = cl(b * c * sn(g) / ((b + c) * sn(h)))
    P0 = {"A": (0, 0), "C": pol((0, 0), b, 270 - h), "B": pol((0, 0), c, 270 + h), "D": (0, -float(x))}
    ok(dist(P0["B"], P0["D"]) + dist(P0["D"], P0["C"]), dist(P0["B"], P0["C"]))
    fig = geo_fig(P0, [seg("A", "C", str(b)), seg("A", "B", str(c)), seg("C", "D"), seg("D", "B"), seg("A", "D", "x"), ang("A", "C", "D"), ang("A", "D", "B", f"{h}°")], show="ABCD", height=200)
    return P("Зурагт $AD$ нь $ABC$ гурвалжны биссектрис. $ABC$ гурвалжны талбай $ABD$ ба $ACD$ гурвалжны талбайн нийлбэртэй тэнцүү. Үүнийг ашиглан $AD$-ийн яг уртыг олоорой.", "In the figure $AD$ is a bisector of triangle $ABC$. The area of triangle $ABC$ is the sum of the areas of triangles $ABD$ and $ACD$. Use this to find the exact length of $AD$.",
             n(x), [(n(Q(2 * b * c, b + c)), "special", (f"${sd(g)}$ нь $2{sd(h)}$ биш.", f"${sd(g)}$ is not $2{sd(h)}$.")), (n(Q(b + c, 2)), "test-it", ("Биссектрис нь хоёр талын дундаж биш.", "The bisector is not the average of the two sides.")), (n(cl(b * c * sn(g) / 2)), "not-asked", ("Энэ нь $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$.")), (n(Q(b * c, b + c)), "special")],
             same(f"$\\frac{{1}}{{2}} \\cdot {b} \\cdot {c}{sd(g)} = \\frac{{1}}{{2}} \\cdot {b}x{sd(h)} + \\frac{{1}}{{2}} \\cdot {c}x{sd(h)}$, ${b*c} \\cdot {ls(g)} = {b+c}x \\cdot {ls(h)}$, $x = {L(x)}$."),
             ("Гурван талбайг гурвууланг нь синустай томьёогоор бичээрэй.", "Write all three areas with the sine formula."), [z(f"{b}*{c}*{si(g)}", f"{b+c}*({x})*{si(h)}")], fig=fig)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Синусын теорем", "The law of sines"),
         ("Тал бүрийг эсрэг орших өнцгийнх нь синустай хослуулаарай.", "Pair each side with the sine of the angle opposite it."),
         ("Тал ба эсрэг өнцгийн хосоор гурвалжны бусад хэсгийг олох.", "Find the other parts of a triangle from a side and its opposite angle."),
         ("$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C}$, $a$, $b$, $c$ нь $A$, $B$, $C$ өнцгийн эсрэг орших талууд.", "$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C}$, where $a$, $b$, $c$ are the sides opposite $A$, $B$, $C$."))


@B.kind("stripped-drill", 1, [("K", "L", "rpq", 55, 75), ("L", "M", "qrp", 40, 110), ("M", "K", "prq", 65, 35)])
def _(u, v, lab, a, b):
    P0 = {"K": (0, 0), "M": (6, 0)}
    P0["L"] = pol((0, 0), 6 * math.sin(math.radians(180 - a - b)) / math.sin(math.radians(b)), a)
    of = {"M": lab[0], "L": lab[1], "K": lab[2]}  # the sides KL, KM, LM lie opposite M, L, K
    fig = geo_fig(P0, [seg("K", "L", lab[0]), seg("K", "M", lab[1]), seg("L", "M", lab[2])], show="KLM", height=160)
    o = next(k for k in "KLM" if k not in (u, v))
    fr = lambda x, y: f"$\\frac{{{x}}}{{{y}}}$"
    return P(f"Зургийн гурвалжны талуудын урт $p$, $q$, $r$. $\\frac{{\\sin {u}}}{{\\sin {v}}}$ харьцааг эдгээр үсгээр илэрхийлж бичээрэй.", f"The side lengths of the triangle in the figure are $p$, $q$, $r$. Write the ratio $\\frac{{\\sin {u}}}{{\\sin {v}}}$ using these letters.",
             fr(of[u], of[v]), [(fr(of[v], of[u]), "arith", ("Харьцаа урвуу байна.", "The ratio is upside down.")), (fr(of[o], of[v]), "swapped"), (fr(of[u], of[o]), "swapped")],
             (f"${u}$ өнцгийн эсрэг ${of[u]}$ тал, ${v}$ өнцгийн эсрэг ${of[v]}$ тал оршино. $\\frac{{{of[u]}}}{{\\sin {u}}} = \\frac{{{of[v]}}}{{\\sin {v}}}$ тул $\\frac{{\\sin {u}}}{{\\sin {v}}} = \\frac{{{of[u]}}}{{{of[v]}}}$.", f"The side ${of[u]}$ is opposite angle ${u}$ and the side ${of[v]}$ is opposite angle ${v}$. From $\\frac{{{of[u]}}}{{\\sin {u}}} = \\frac{{{of[v]}}}{{\\sin {v}}}$ we get $\\frac{{\\sin {u}}}{{\\sin {v}}} = \\frac{{{of[u]}}}{{{of[v]}}}$."),
             (f"${u}$ оройг агуулаагүй тал ямар үсэгтэй вэ?", f"What letter is on the side that does not contain the vertex ${u}$?"),
             [f"Eq({z_side(P0, u, v)}, True)"], fig=fig)


def z_side(P0, u, v):
    """The drawing itself confirms the law: |opposite u| / |opposite v| = sin u / sin v."""
    op = {k: dist(*[P0[i] for i in "KLM" if i != k]) for k in "KLM"}
    si_ = {k: math.sin(math.radians(an(P0[k], *[P0[i] for i in "KLM" if i != k]))) for k in "KLM"}
    return f"Abs({op[u] / op[v]:.10f} - {si_[u] / si_[v]:.10f}) < 10**(-6)"


@B.kind("reverse", 2, [((3, 5, 7), 45, 1), ((4, 5, 6), 30, 0), ((2, 3, 4), 36, 1)])
def _(r, p, big):
    t = sum(r)
    k = p // t
    e, f = (r[2], r[0]) if big else (r[0], r[2])
    x = e * k
    wd = ("Хамгийн урт", "longest") if big else ("Хамгийн богино", "shortest")
    return P(f"Гурвалжны өнцгүүдийн хувьд $\\sin A : \\sin B : \\sin C = {r[0]} : {r[1]} : {r[2]}$, периметр нь ${p}$. {wd[0]} талыг олоорой.", f"The angles of a triangle satisfy $\\sin A : \\sin B : \\sin C = {r[0]} : {r[1]} : {r[2]}$, and its perimeter is ${p}$. Find the {wd[1]} side.",
             n(x), [(n(f * k), "not-asked", ("Энэ нь хамгийн богино тал.", "That is the shortest side.") if big else ("Энэ нь хамгийн урт тал.", "That is the longest side.")), (n(r[1] * k), "not-asked", ("Энэ нь дунд урттай тал.", "That is the side of middle length.")), (n(k), "not-asked", ("Энэ нь зөвхөн нэг хэсгийн урт.", "That is the length of one part only.")), (n(Q(p, 3)), "test-it", ("Талууд тэнцүү биш.", "The sides are not equal."))],
             (f"Синусын теоремоор $a : b : c = {r[0]} : {r[1]} : {r[2]}$. Нэг хэсэг нь ${p} : {t} = {k}$, иймд хайсан тал ${e} \\cdot {k} = {x}$.", f"By the law of sines $a : b : c = {r[0]} : {r[1]} : {r[2]}$. One part is ${p} : {t} = {k}$, so the side is ${e} \\cdot {k} = {x}$."),
             ("Талууд эсрэг өнцгийнхөө синустай пропорционал.", "The sides are proportional to the sines of their opposite angles."), [f"Eq(Rational({p}*{e},{t}), {x})", f"{r[0]}+{r[1]} > {r[2]}"])


@B.kind("find-the-mistake", 2, [(45, 30, 8), (30, 45, 4), (45, 60, 6)])
def _(al, be, a):
    ga = 180 - al - be
    x = cl(a * sn(ga) / sn(al))
    P0 = {"A": (0, 0), "B": (float(x), 0), "C": pol((0, 0), float(a * sn(be) / sn(al)), al)}
    ok(dist(P0["B"], P0["C"]), a), ok(an(P0["B"], P0["A"], P0["C"]), be)
    fig = geo_fig(P0, loop("A", "B", "C", lab=("x", str(a))) + [ang("A", "B", "C", f"{al}°"), ang("B", "A", "C", f"{be}°")], show="ABC", height=170)
    fr = f"\\frac{{x}}{{{sd(be)}}} = \\frac{{{a}}}{{{sd(al)}}}"
    return P(f"Зургийн $x$-ийг олохдоо Номин ${fr}$ гэж бичжээ. Энэ буруу. $x$-ийн зөв яг утгыг олоорой.", f"To find $x$ in the figure, Nomin wrote ${fr}$. This is wrong. Find the correct exact value of $x$.",
             n(x), [(n(cl(a * sn(be) / sn(al))), "swapped", (f"Энэ нь Номины хариу. $AB$ талын эсрэг ${be}^\\circ$ биш, $C$ өнцөг оршино.", f"That is Nomin's answer. The angle opposite $AB$ is $C$, not the angle of ${be}^\\circ$.")), (n(cl(a * sn(al) / sn(ga))), "arith", ("Пропорц урвуу байна.", "The proportion is upside down.")), (n(cl(a * (sn(al) + sn(be)) / sn(al))), "special", (f"${sd(ga)}$ нь ${sd(al)} + {sd(be)}$ биш.", f"${sd(ga)}$ is not ${sd(al)} + {sd(be)}$."))],
             (f"$x$-ийн эсрэг $\\angle C = {ga}^\\circ$ оршино. ${sd(ga)} = {ls(ga)}$ тул $x = \\frac{{{a}{sd(ga)}}}{{{sd(al)}}} = {L(x)}$.", f"The angle opposite $x$ is $\\angle C = {ga}^\\circ$. ${sd(ga)} = {ls(ga)}$, so $x = \\frac{{{a}{sd(ga)}}}{{{sd(al)}}} = {L(x)}$."),
             (("$\\sin 105^\\circ = \\sin 75^\\circ$ ба $75^\\circ = 45^\\circ + 30^\\circ$ гэдгийг ашиглаарай.", "Use $\\sin 105^\\circ = \\sin 75^\\circ$ and $75^\\circ = 45^\\circ + 30^\\circ$.") if ga == 105 else ("$75^\\circ = 45^\\circ + 30^\\circ$ гэдгийг ашиглаарай.", "Use $75^\\circ = 45^\\circ + 30^\\circ$.")), [z(f"{a}*{si(ga)}/{si(al)}", x)], fig=fig)


@B.kind("compare", 2, [([(5, 5 * r2, 30, 45), (6, 6 * r3, 30, 60), (4, 4 * r3, 45, 60), (9, 9, 50, 50)], 3), ([(8, 8 * r3, 60, 30), (7, 7 * r2, 45, 90), (3 * r2, 6, 30, 45), (10, 10 * r3, 30, 120)], 1), ([(5, 10, 30, 90), (6 * r2, 6, 90, 45), (2 * r3, 2, 120, 30), (6, 3 * r2, 30, 45)], 4)])
def _(rows, k):
    good = [abs(float(a / sn(p) - b / sn(q))) < 1e-9 and p + q < 180 for a, b, p, q in rows]
    assert good.count(False) == 1 and not good[k - 1]
    tb = lambda h: table([h, "$a$", "$b$", "$\\angle A$", "$\\angle B$"], [[f"${i+1}$", n(a), n(b), g_(p), g_(q)] for i, (a, b, p, q) in enumerate(rows)])
    a, b, p, q = rows[k - 1]
    wr = [(n(i), "test-it", ("Энэ гурвалжинд хоёр харьцаа тэнцүү тул ийм гурвалжин бий.", "In this triangle the two ratios are equal, so it exists.")) for i in range(1, 5) if i != k]
    return P(f"Хүснэгтэд дөрвөн гурвалжны $a$, $b$ тал ба эсрэг орших $A$, $B$ өнцгийг бичжээ. Нэг нь ийм хэмжээтэй байж чадахгүй. Түүний дугаарыг бичээрэй.{tb('Дугаар')}", f"The table gives the sides $a$, $b$ and the opposite angles $A$, $B$ of four triangles. One of them cannot have these measurements. Write its number.{tb('Number')}",
             n(k), wr, (f"${k}$ дугаарт $\\frac{{a}}{{\\sin A}} = {L(cl(a/sn(p)))}$, харин $\\frac{{b}}{{\\sin B}} = {L(cl(b/sn(q)))}$. Тэнцүү биш тул ийм гурвалжин байхгүй.", f"For number ${k}$, $\\frac{{a}}{{\\sin A}} = {L(cl(a/sn(p)))}$ but $\\frac{{b}}{{\\sin B}} = {L(cl(b/sn(q)))}$. They are not equal, so there is no such triangle."),
             ("Мөр бүрт $\\frac{a}{\\sin A}$ ба $\\frac{b}{\\sin B}$ харьцааг жишээрэй.", "Compare $\\frac{a}{\\sin A}$ and $\\frac{b}{\\sin B}$ in each row."), [f"Abs(N(({a})/{si(p)} - ({b})/{si(q)})) > 0.1"] + [z(f"({c})/{si(s)}", f"({d})/{si(t)}") for i, (c, d, s, t) in enumerate(rows) if i != k - 1])


@B.kind("reverse", 3, [(30, 45, 4), (45, 60, 1), (30, 60, 6)])
def _(al, be, k):
    a = cl(k * sn(al) / (sn(be) - sn(al)))
    ra = cl(sn(be) / sn(al))
    rt = {(30, 45): "a\\sqrt{2}", (45, 60): "\\frac{a\\sqrt{6}}{2}", (30, 60): "a\\sqrt{3}"}[(al, be)]
    ok(a * ra - a, k)
    return P(f"$ABC$ гурвалжинд $\\angle A = {al}^\\circ$, $\\angle B = {be}^\\circ$. $AC$ тал $BC$ талаас {W(k, 'ins')} урт. $BC$ талын яг уртыг олж, хуваарьт язгуургүй бичээрэй.", f"In triangle $ABC$, $\\angle A = {al}^\\circ$ and $\\angle B = {be}^\\circ$. The side $AC$ is ${k}$ longer than the side $BC$. Find the exact length of $BC$ and write it without a root in a denominator.",
             n(a), [(n(cl(a + k)), "not-asked", ("Энэ нь $AC$ талын урт.", "That is the length of $AC$.")), (n(cl(k * sn(al) / (sn(be) + sn(al)))), "sign", ("Талуудын нийлбэрийг биш, ялгаврыг өгсөн.", "The difference of the sides is given, not their sum.")), (n(cl(k * ra)), "arith", (f"${k}$ нь $BC$ тал биш, хоёр талын ялгавар.", f"${k}$ is the difference of the two sides, not the side $BC$.")), (n(cl(k / ra)), "arith", (f"${k}$ нь $AC$ тал биш, хоёр талын ялгавар.", f"${k}$ is the difference of the two sides, not the side $AC$."))],
             (f"$BC = a$ гэвэл $AC = \\frac{{a{sd(be)}}}{{{sd(al)}}} = {rt}$. ${rt} - a = {k}$ тэгшитгэлээс $a = {L(a)}$.", f"Let $BC = a$. Then $AC = \\frac{{a{sd(be)}}}{{{sd(al)}}} = {rt}$. From ${rt} - a = {k}$ we get $a = {L(a)}$."),
             ("$BC = a$ гээд $AC$ талыг $a$-аар илэрхийлээрэй.", "Call $BC = a$ and write $AC$ in terms of $a$."), [z(f"({a})*{si(be)}/{si(al)} - ({a})", k)])


@B.kind("figure", 3, [(30, 45, 8, 6 * r2), (60, 30, 4, 10 * r3), (90, 30, 3, 8)])
def _(u, v, c, b):
    p, q = cl(c * sn(u)), cl(b * sn(v))
    x = cl(p / q)
    b = sp.sympify(b)
    P0 = {"A": (0, 0), "B": pol((0, 0), c, 270 - u), "C": pol((0, 0), float(b), 270 + v)}
    P0["D"] = mid(P0["B"], P0["C"], float(p / (p + q)))
    ok(an(P0["A"], P0["B"], P0["D"]), u), ok(an(P0["A"], P0["C"], P0["D"]), v)
    ma = ang("A", "B", "D", right=True) if u == 90 else ang("A", "B", "D", f"{u}°")
    fig = geo_fig(P0, [seg("A", "B", str(c)), seg("A", "C", tx(b)), seg("B", "D"), seg("D", "C"), seg("A", "D"), ma, ang("A", "D", "C", f"{v}°")], show="ABCD", height=210)
    return P("Зурагт $D$ цэг $BC$ тал дээр оршино. $\\frac{BD}{DC}$ харьцааг олоорой.", "In the figure $D$ lies on side $BC$. Find the ratio $\\frac{BD}{DC}$.",
             n(x), [(n(1 / x), "arith", ("Харьцаа урвуу байна.", "The ratio is upside down.")), (n(cl(c / b)), "one-ratio", ("Энэ нь биссектрисийн үеийн харьцаа. $A$ орой дээрх хоёр өнцөг тэнцүү биш.", "That is the ratio for a bisector. The two angles at $A$ are not equal.")), (n(cl(sn(u) / sn(v))), "one-ratio", ("$AB$ ба $AC$ тэнцүү биш тул тэдгээрийг бас тооцно.", "$AB$ and $AC$ are not equal, so they count as well."))],
             (f"$BD = \\frac{{{c}{sd(u)}}}{{\\sin \\angle ADB}}$, $DC = \\frac{{{L(b)}{sd(v)}}}{{\\sin \\angle ADC}}$. $\\angle ADB + \\angle ADC = 180^\\circ$ тул хуваарь дахь синусууд тэнцүү. Харьцаа нь ${c}{sd(u)} = {L(p)}$ ба ${L(b)}{sd(v)} = {L(q)}$ хоёрын ногдвор буюу ${L(x)}$.", f"$BD = \\frac{{{c}{sd(u)}}}{{\\sin \\angle ADB}}$ and $DC = \\frac{{{L(b)}{sd(v)}}}{{\\sin \\angle ADC}}$. Since $\\angle ADB + \\angle ADC = 180^\\circ$, the sines in the denominators are equal. The ratio is the quotient of ${c}{sd(u)} = {L(p)}$ and ${L(b)}{sd(v)} = {L(q)}$, that is ${L(x)}$."),
             ("$D$ орой дээрх хоёр өнцгийн синусыг харьцуулаарай.", "Compare the sines of the two angles at $D$."), [z(f"{c}*{si(u)}/(({b})*{si(v)})", x)], fig=fig)


@B.kind("recall", 3, [((4, 3, 5), (12, 5, 13), 39), ((4, 3, 5), (15, 8, 17), 51), ((3, 4, 5), (12, 5, 13), 52)])
def _(p, q, a):
    sA, cA, sB, cB = Q(p[1], p[2]), Q(p[0], p[2]), Q(q[1], q[2]), Q(q[0], q[2])
    sC = sA * cB + cA * sB
    D = a / sA
    c, b = D * sC, D * sB
    P0 = {"A": (0, 0), "B": (float(c), 0), "C": (float(b * cA), float(b * sA))}
    ok(dist(P0["B"], P0["C"]), a)
    fig = geo_fig(P0, loop("A", "B", "C", lab=("x", str(a))), show="ABC", height=170)
    return P(f"Зургийн гурвалжинд $\\cos A = {L(cA)}$, $\\cos B = {L(cB)}$, $BC = {a}$. $x$-ийг олоорой.", f"In the triangle in the figure $\\cos A = {L(cA)}$, $\\cos B = {L(cB)}$ and $BC = {a}$. Find $x$.",
             n(c), [(n(b), "not-asked", ("Энэ нь $AC$ тал.", "That is the side $AC$.")), (n(D * (sA + sB)), "special", ("$\\sin(A + B)$ нь $\\sin A + \\sin B$ биш.", "$\\sin(A + B)$ is not $\\sin A + \\sin B$.")), (n(D * abs(sA * cB - cA * sB)), "sign", ("Нийлбэрийн томьёоны тэмдгийг сольжээ.", "The sign in the sum formula was changed.")), (n(D), "not-asked", ("Энэ нь $\\frac{BC}{\\sin A}$ харьцаа.", "That is the ratio $\\frac{BC}{\\sin A}$."))],
             same(f"$\\sin A = {L(sA)}$, $\\sin B = {L(sB)}$. $\\sin C = \\sin(A + B) = {L(sA)} \\cdot {L(cB)} + {L(cA)} \\cdot {L(sB)} = {L(sC)}$. $x = \\frac{{BC}}{{\\sin A}} \\cdot \\sin C = {L(D)} \\cdot {L(sC)} = {L(c)}$."),
             ("$C = 180^\\circ - (A + B)$ тул $\\sin C = \\sin(A + B)$.", "$C = 180^\\circ - (A + B)$, so $\\sin C = \\sin(A + B)$."), [z(f"{a}*sin(acos(Rational({cA.p},{cA.q}))+acos(Rational({cB.p},{cB.q})))/sin(acos(Rational({cA.p},{cA.q})))", c)], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Косинусын теорем: гурав дахь тал", "The law of cosines: the third side"),
         ("Хоорондох өнцөг мохоо бол косинус нь сөрөг.", "The cosine is negative when the angle between the sides is obtuse."),
         ("Хоёр тал ба хоорондох өнцгөөр гурав дахь талыг олох, буцааж бодох.", "Find the third side from two sides and the angle between them, and work backwards."),
         ("$c^2 = a^2 + b^2 - 2ab\\cos C$, $C$ нь $a$ ба $b$ талын хоорондох өнцөг, $c$ нь түүний эсрэг орших тал.", "$c^2 = a^2 + b^2 - 2ab\\cos C$, where $C$ is the angle between the sides $a$ and $b$, and $c$ is the side opposite it."))


@C.kind("compare", 1, [(4, 7, 60, 120), (5, 6, 90, 120), (3, 8 * r2, 45, 135)])
def _(a, b, u, v):
    b = sp.sympify(b)
    x = cl(2 * a * b * (cs(u) - cs(v)))
    fv = cl(a * a + b * b - 2 * a * b * cs(v))
    half = ("Косинустай гишүүний $2$ үржигдэхүүн дутуу байна.", "The factor $2$ in the term with the cosine is missing.") if u == 90 else ("Нэг өнцгийн косинустай гишүүн, эсвэл $2$ үржигдэхүүн дутуу байна.", "The term with the cosine of one angle, or the factor $2$, is missing.")
    return P(f"Гурвалжны хоёр тал ${a}$ ба ${L(b)}$, гурав дахь нь $c$. Хоёр талын хоорондох өнцөг ${v}^\\circ$ байх үеийн $c^2$ нь ${u}^\\circ$ байх үеийнхээс хэдээр их вэ?", f"Two sides of a triangle are ${a}$ and ${L(b)}$, and the third side is $c$. How much greater is $c^2$ when the angle between the two sides is ${v}^\\circ$ than when it is ${u}^\\circ$?",
             n(x), [(n(fv), "not-asked", (f"Энэ нь ${v}^\\circ$ үеийн $c^2$. Ялгаврыг асуусан.", f"That is $c^2$ for ${v}^\\circ$. The difference is asked for.")), (n(cl(x / 2)), "arith", half), (n(0) if u != 90 else n(-x), "sign", (f"${cd(v)}$ сөрөг тул гишүүн нь нэмэгдэнэ.", f"${cd(v)}$ is negative, so its term is added."))],
             (f"$a^2 + b^2$ хоёуланд нь ижил. Ялгавар нь $2 \\cdot {a} \\cdot {L(b)}({cd(u)} - {cd(v)}) = {L(x)}$.", f"The part $a^2 + b^2$ is the same in both. The difference is $2 \\cdot {a} \\cdot {L(b)}({cd(u)} - {cd(v)}) = {L(x)}$."),
             ("Хоёр удаа бүтнээр нь бодолгүй, өөрчлөгдөж буй гишүүнийг нь хараарай.", "Do not work out both in full. Look at the term that changes."), [z(f"2*{a}*({b})*({co(u)}-{co(v)})", x)])


@C.kind("reverse", 2, [(60, 3, 7), (120, 2, 7), (60, 7, 13)])
def _(g, k, c):
    m, e = (1, -1) if g == 60 else (3, 1)
    x = next(t for t in range(1, 60) if t * t + (t + k) ** 2 + e * t * (t + k) == c * c)
    P0 = {"C": (0, 0), "A": (x + k, 0), "B": pol((0, 0), x, g)}
    ok(dist(P0["A"], P0["B"]), c)
    fig = geo_fig(P0, loop("C", "A", "B", lab=(f"x + {k}", str(c), "x")) + [ang("C", "A", "B", f"{g}°")], show="ABC", height=180)
    s = "-" if g == 60 else "+"
    q = f"{'' if m == 1 else m}x^2 + {m*k}x + {k*k} = {c*c}"
    return P("Зургийн $x$-ийг олоорой.", "Find $x$ in the figure.",
             n(x), [(n(x + k), "not-asked", ("Энэ нь $AC$ тал.", "That is the side $AC$.")), (n(-x - k), "test-it", ("Тэгшитгэлийн энэ шийд сөрөг. Урт сөрөг байж болохгүй.", "This root of the equation is negative. A length cannot be negative.")), (n(Q(c - k, 2)), "arith", ("Гурвалжны хоёр талын нийлбэр гурав дахь талтай тэнцүү биш.", "Two sides of a triangle do not add up to the third.")), (n(c - k), "arith", ("$AC$ ба $AB$ тэнцүү биш.", "$AC$ and $AB$ are not equal."))],
             (f"$x^2 + (x + {k})^2 {s} x(x + {k}) = {c}^2$, ${q}$. Эерэг шийд нь $x = {x}$.", f"$x^2 + (x + {k})^2 {s} x(x + {k}) = {c}^2$, so ${q}$. The positive root is $x = {x}$."),
             (f"$2{cd(g)} = {-e}$ гэдгийг ашиглан тэгшитгэл зохиогоорой.", f"Write an equation, using $2{cd(g)} = {-e}$."), [f"Eq(simplify({x}**2+({x}+{k})**2-2*{x}*({x}+{k})*{co(g)}), {c}**2)"], fig=fig)


@C.kind("find-the-mistake", 2, [(3, 8, 120), (7, 8, 120), (3 * r2, 7, 135)])
def _(a, b, g):
    a = sp.sympify(a)
    t = cl(2 * a * b * cs(g))
    c = closed(a, b, g)
    s = cl(a * a + b * b)
    return P(f"Гурвалжны ${L(a)}$ ба ${b}$ урттай талын хоорондох өнцөг ${g}^\\circ$. Дорж гурав дахь $c$ талыг олохдоо $c^2 = {L(a*a)} + {b*b} - {L(-t)}$ гэж бичжээ. Энэ буруу. $c$-ийн зөв яг утгыг олоорой.", f"The angle between the sides ${L(a)}$ and ${b}$ of a triangle is ${g}^\\circ$. To find the third side $c$, Dorj wrote $c^2 = {L(a*a)} + {b*b} - {L(-t)}$. This is wrong. Find the correct exact value of $c$.",
             n(c), [(n(closed(a, b, 180 - g)), "sign", (f"Энэ нь Доржийн хариу. ${cd(g)}$ сөрөг.", f"That is Dorj's answer. ${cd(g)}$ is negative.")), (n(sp.sqrt(s)), "right-angle"), (n(cl(c * c)), "no-root"), (n(cl(a + b)), "test-it", ("Гурвалжны тал нөгөө хоёрынхоо нийлбэрээс бага.", "A side of a triangle is less than the sum of the other two."))],
             (f"${cd(g)} = {lc(g)}$ тул $-2 \\cdot {L(a)} \\cdot {b}{cd(g)} = {L(-t)}$. $c^2 = {L(s)} + {L(-t)} = {L(cl(c*c))}$, $c = {L(c)}$.", f"${cd(g)} = {lc(g)}$, so $-2 \\cdot {L(a)} \\cdot {b}{cd(g)} = {L(-t)}$. $c^2 = {L(s)} + {L(-t)} = {L(cl(c*c))}$ and $c = {L(c)}$."),
             (f"${cd(g)}$ ямар тэмдэгтэй вэ?", f"What is the sign of ${cd(g)}$?"), [z(f"sqrt(({a})**2+{b}**2-2*({a})*{b}*{co(g)})", c)])


@C.kind("figure", 2, [(5, 3, 60), (8, 7, 60), (7, 5 * r2, 45)])
def _(a, b, g):
    b = sp.sympify(b)
    x, y = closed(a, b, 180 - g), closed(a, b, g)
    P0 = {"A": (0, 0), "B": (a, 0), "D": pol((0, 0), float(b), g)}
    P0["C"] = (P0["D"][0] + a, P0["D"][1])
    ok(dist(P0["A"], P0["C"]), x)
    fig = geo_fig(P0, loop("A", "B", "C", "D", lab=(str(a), None, None, tx(b))) + [seg("A", "C", color="accent"), ang("A", "B", "D", f"{g}°")], show="ABCD", height=170)
    s, k = cl(a * a + b * b), cl(2 * a * b * cs(g))
    return P(f"Зурагт $ABCD$ параллелограмм, $\\angle BAD = {g}^\\circ$. $AC$ диагоналийн яг уртыг олоорой.", f"In the figure $ABCD$ is a parallelogram and $\\angle BAD = {g}^\\circ$. Find the exact length of the diagonal $AC$.",
             n(x), [(n(y), "sign", (f"Энэ нь $BD$ диагональ. $AC$-ийн эсрэг ${g}^\\circ$ биш, ${180-g}^\\circ$ өнцөг оршино.", f"That is the diagonal $BD$. The angle opposite $AC$ is ${180-g}^\\circ$, not ${g}^\\circ$.")), (n(sp.sqrt(s)), "right-angle"), (n(cl(x * x)), "no-root"), (n(cl(a + b)), "test-it", ("Диагональ хоёр талын нийлбэрээс богино.", "The diagonal is shorter than the two sides together."))],
             (f"$ABC$ гурвалжинд $BC = {L(b)}$, $\\angle B = {180-g}^\\circ$. $AC^2 = {a*a} + {L(cl(b*b))} - 2 \\cdot {a} \\cdot {L(b)}{cd(180-g)} = {L(s)} + {L(k)} = {L(cl(x*x))}$, $AC = {L(x)}$.", f"In triangle $ABC$, $BC = {L(b)}$ and $\\angle B = {180-g}^\\circ$. $AC^2 = {a*a} + {L(cl(b*b))} - 2 \\cdot {a} \\cdot {L(b)}{cd(180-g)} = {L(s)} + {L(k)} = {L(cl(x*x))}$, so $AC = {L(x)}$."),
             ("$ABC$ гурвалжны $B$ өнцөг хэдэн градус вэ?", "How many degrees is angle $B$ of triangle $ABC$?"), [z(f"sqrt({a}**2+({b})**2-2*{a}*({b})*{co(180-g)})", x)], fig=fig)


@C.kind("modelling", 2, [(5, 8, 2), (7, 8, 4), (9, 15, 8)])
def _(h, m, t):
    g = min(30 * t, 360 - 30 * t)
    x = closed(h, m, g)
    r = m * 1.18
    P0 = {"O": (0, 0), "M": (0, m), "H": pol((0, 0), h, 90 - 30 * t)}
    ok(dist(P0["M"], P0["H"]), x)
    objs = [circle("O", r)]
    for i in range(12):
        P0[f"a{i}"], P0[f"b{i}"] = pol((0, 0), r, 30 * i), pol((0, 0), r * 0.93, 30 * i)
        objs.append(seg(f"a{i}", f"b{i}"))
    fig = geo_fig(P0, objs + [seg("O", "M", str(m), color="accent"), seg("O", "H", str(h), color="accent"), seg("M", "H", dashed=True)], show="O", height=220)
    return P(f"Цамхагийн цагийн минутын зүү ${m}$ дм, цагийн зүү ${h}$ дм урт. Зурагт яг ${t}$ цагийг үзүүлэв. Энэ үед хоёр зүүний үзүүрийн хоорондох зай хэдэн дециметр вэ?", f"The minute hand of a tower clock is ${m}$ dm long and the hour hand is ${h}$ dm long. The figure shows exactly ${t}$ o'clock. How many decimeters apart are the tips of the hands at this time?",
             n(x), [(n(closed(h, m, 180 - g)), "sign", (f"Зүүнүүдийн хоорондох өнцөг ${g}^\\circ$. Косинусын тэмдгийг шалгаарай.", f"The angle between the hands is ${g}^\\circ$. Check the sign of its cosine.")), (n(sp.sqrt(h * h + m * m)), "right-angle"), (n(m - h), "test-it", ("Зүүнүүд давхцаагүй байна.", "The hands do not lie on each other.")), (n(cl(x * x)), "no-root")],
             (f"Нэг цагийн зай $30^\\circ$ тул зүүнүүдийн хоорондох өнцөг ${g}^\\circ$. Зайн квадрат ${h*h} + {m*m} - 2 \\cdot {h} \\cdot {m}{cd(g)} = {L(cl(x*x))}$, зай нь ${L(x)}$ дм.", f"One hour on the face is $30^\\circ$, so the angle between the hands is ${g}^\\circ$. The square of the distance is ${h*h} + {m*m} - 2 \\cdot {h} \\cdot {m}{cd(g)} = {L(cl(x*x))}$, so the distance is ${L(x)}$ dm."),
             ("Цагийн нүүрэн дээр хөрш хоёр тооны хоорондох өнцөг хэдэн градус вэ?", "How many degrees is the angle between two neighboring numbers on the clock face?"), [f"Eq(simplify({h}**2+{m}**2-2*{h}*{m}*cos(pi*{t}/6)), {x}**2)"], fig=fig)


@C.kind("compare", 3, [(5, 8), (3, 8), (7, 15)])
def _(a, b):
    lo, hi = a * a + b * b - a * b, a * a + b * b + a * b
    m = math.isqrt(lo)
    assert m * m == lo
    v = [t for t in range(1, a + b) if lo < t * t < hi]
    k = len(v)
    tri = len(range(b - a + 1, a + b))
    low = len([t for t in v if t * t < a * a + b * b])
    return P(f"Гурвалжны хоёр тал ${a}$ ба ${b}$. Тэдгээрийн хоорондох $\\gamma$ өнцөг $60^\\circ < \\gamma < 120^\\circ$ нөхцөлийг хангана. Гурав дахь талын урт натурал тоо бол хэдэн өөр утга авч болох вэ?", f"Two sides of a triangle are ${a}$ and ${b}$. The angle $\\gamma$ between them satisfies $60^\\circ < \\gamma < 120^\\circ$. The length of the third side is a natural number. How many different values can it take?",
             n(k), [(n(k + 1), "arith", (f"$\\gamma = 60^\\circ$ үеийн ${m}$ утгыг бас тоолжээ. Өнцөг $60^\\circ$-аас их.", f"The length ${m}$ for $\\gamma = 60^\\circ$ was counted too. The angle is greater than $60^\\circ$.")), (n(tri), "test-it", ("Энэ нь зөвхөн гурвалжны тэнцэтгэл бишээр гарсан тоо. Өнцгийн нөхцөлийг бас ашиглана.", "That comes from the triangle inequality only. The condition for the angle counts as well.")), (n(low), "one-ratio", ("Энэ нь зөвхөн $90^\\circ$-аас бага өнцөгт тохирох утгууд. $90^\\circ$-аас их өнцөг ч бий.", "That counts only angles below $90^\\circ$. The angle can also be greater than $90^\\circ$."))],
             (f"Гурав дахь талыг $c$ гэвэл ${lo} < c^2 < {hi}$. Тохирох натурал тоо: ${',\\ '.join(map(str, v))}$. Нийт ${k}$.", f"Call the third side $c$. Then ${lo} < c^2 < {hi}$. The natural numbers that fit are ${',\\ '.join(map(str, v))}$. There are ${k}$ of them."),
             ("Өнцөг ихсэхэд эсрэг тал нь уртасна. $60^\\circ$ ба $120^\\circ$ үеийн уртын квадратыг олоорой.", "As the angle grows, the opposite side grows. Find the square of its length for $60^\\circ$ and for $120^\\circ$."), [f"Eq({a}**2+{b}**2-{a*b}, {m}**2)", f"{v[-1]}**2 < {hi}", f"{v[-1]+1}**2 >= {hi}", f"Eq({v[-1]}-{m}, {k})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Гурван талаас өнцөг рүү", "From three sides to an angle"),
          ("Олох өнцгийн эсрэг орших талыг эхэлж тэмдэглээрэй.", "First mark the side opposite the angle you want."),
          ("Гурван талаар өнцгийн косинус, өнцөг, талбайг олох.", "Find the cosine of an angle, the angle and the area from three sides."),
          ("$\\cos C = \\frac{a^2 + b^2 - c^2}{2ab}$, $C$ нь $c$ талын эсрэг өнцөг. Косинус сөрөг бол өнцөг мохоо.", "$\\cos C = \\frac{a^2 + b^2 - c^2}{2ab}$, where $C$ is the angle opposite the side $c$. A negative cosine means an obtuse angle."))


@D_.kind("stripped-drill", 1, [("K", 7, 8, 5), ("M", 6, 10, 14), ("L", 9, 4, 7)])
def _(v, p, q, o):
    u, w = [k for k in "KLM" if k != v]
    P0 = {v: (0, 0), u: (p, 0)}
    P0[w] = third(P0[v], P0[u], q, o)
    N = p * p + q * q - o * o
    fig = geo_fig(P0, [seg(v, u, str(p)), seg(v, w, str(q)), seg(u, w, str(o))], show="KLM", height=170)
    return P(f"Зургийн гурвалжинд косинусын теоремоор $\\cos {v} = \\frac{{x}}{{{2*p*q}}}$. $x$ ямар тоо вэ?", f"In the triangle in the figure the law of cosines gives $\\cos {v} = \\frac{{x}}{{{2*p*q}}}$. What number is $x$?",
             n(N), [(n(-N), "sign", ("Зөвхөн эсрэг талын квадратыг хасна.", "Only the square of the opposite side is subtracted.")), (n(p * p + o * o - q * q), "swapped", (f"${v}$ өнцгийн эсрэг ${q}$ биш, ${o}$ урттай тал оршино.", f"The side opposite angle ${v}$ is ${o}$, not ${q}$.")), (n(q * q + o * o - p * p), "swapped", (f"${v}$ өнцгийн эсрэг ${p}$ биш, ${o}$ урттай тал оршино.", f"The side opposite angle ${v}$ is ${o}$, not ${p}$.")), (n(p * p + q * q), "right-angle", ("Эсрэг талын квадратыг хасаагүй байна.", "The square of the opposite side was not subtracted."))],
             (f"${v}$ орой дээр ${p}$ ба ${q}$ тал нийлнэ, хуваарь нь $2 \\cdot {p} \\cdot {q} = {2*p*q}$. Хүртвэр ${p}^2 + {q}^2 - {o}^2 = {N}$.", f"The sides ${p}$ and ${q}$ meet at ${v}$, and the denominator is $2 \\cdot {p} \\cdot {q} = {2*p*q}$. The numerator is ${p}^2 + {q}^2 - {o}^2 = {N}$."),
             (f"${2*p*q}$ хуваарьт ямар хоёр тал орсон бэ?", f"What two sides are in the denominator ${2*p*q}$?"), [f"Eq({p}**2+{q}**2-{o}**2, {N})"], fig=fig)


@D_.kind("find-the-mistake", 2, [(3 * r2, 1, 5, 45), (3, 5, 7, 60), (r3, 2, sp.sqrt(13), 30)])
def _(a, b, c, w):
    a, c = sp.sympify(a), sp.sympify(c)
    g = 180 - w
    k = cl((a * a + b * b - c * c) / (2 * a * b))
    ok(k, cs(g))
    oth = [x for x in (120, 150, 135) if x != g]
    sp_ = ("Косинусын яг утгаар өнцгийг дахин олоорой.", "Find the angle again from the exact value of its cosine.")
    return P(f"$ABC$ гурвалжинд $BC = {L(a)}$, $AC = {b}$, $AB = {L(c)}$. Дулмаа $\\sin C = {ls(g)}$ гэж зөв олоод, $\\angle C = {w}^\\circ$ гэж бичжээ. Энэ буруу. $\\angle C$ хэдэн градус вэ?", f"In triangle $ABC$, $BC = {L(a)}$, $AC = {b}$ and $AB = {L(c)}$. Dulmaa correctly found $\\sin C = {ls(g)}$ and wrote $\\angle C = {w}^\\circ$. This is wrong. How many degrees is $\\angle C$?",
             g_(g), [(g_(w), "one-of-two", ("Энэ нь Дулмаагийн хариу. $AB^2$-ыг нөгөө хоёр талын квадратын нийлбэртэй харьцуулаарай.", "That is Dulmaa's answer. Compare $AB^2$ with the sum of the squares of the other two sides.")), (g_(90), "right-angle", ("Талуудын квадрат Пифагорын теоремыг хангахгүй.", "The squares of the sides do not fit the Pythagorean theorem.")), (g_(oth[0]), "special", sp_), (g_(oth[1]), "special", sp_)],
             (f"$\\cos C = \\frac{{{L(cl(a*a))} + {b*b} - {L(cl(c*c))}}}{{2 \\cdot {L(a)} \\cdot {b}}} = {L(k)}$. Косинус сөрөг тул өнцөг мохоо: $\\angle C = 180^\\circ - {w}^\\circ = {g}^\\circ$.", f"$\\cos C = \\frac{{{L(cl(a*a))} + {b*b} - {L(cl(c*c))}}}{{2 \\cdot {L(a)} \\cdot {b}}} = {L(k)}$. The cosine is negative, so the angle is obtuse: $\\angle C = 180^\\circ - {w}^\\circ = {g}^\\circ$."),
             ("Синус нь хурц ба мохоо өнцгийг ялгадаггүй. Косинусыг нь олоорой.", "The sine cannot tell an acute angle from an obtuse one. Find the cosine."), [z(f"(({a})**2+{b}**2-({c})**2)/(2*({a})*{b})", co(g))])


@D_.kind("multi-step", 2, [(7, 8, 9), (5, 6, 7), (5, 8, 11)])
def _(a, b, c):
    k = Q(a * a + b * b - c * c, 2 * a * b)
    s = sp.sqrt(1 - k * k)
    S = cl(a * b * s / 2)
    return P(f"Гурвалжны талууд ${a}$, ${b}$, ${c}$. Хамгийн том өнцгийн косинусаар дамжуулан гурвалжны талбайн яг утгыг олоорой.", f"The sides of a triangle are ${a}$, ${b}$ and ${c}$. Find the exact area of the triangle, starting from the cosine of its largest angle.",
             n(S), [(n(Q(a * b, 2) * k), "special", ("Синусын оронд косинусыг орлуулжээ.", "The cosine was put in place of the sine.")), (n(2 * S), "forgot-half"), (n(Q(a * b, 2)), "right-angle", ("Хамгийн том өнцөг $90^\\circ$ биш.", "The largest angle is not $90^\\circ$.")), (n(cl(s)), "not-asked", ("Энэ нь хамгийн том өнцгийн синус.", "That is the sine of the largest angle."))],
             (f"Хамгийн том $\\gamma$ өнцөг ${c}$ талын эсрэг оршино. $\\cos \\gamma = \\frac{{{a*a} + {b*b} - {c*c}}}{{{2*a*b}}} = {L(k)}$, $\\sin \\gamma = \\sqrt{{1 - \\left({L(k)}\\right)^2}} = {L(s)}$. $S = \\frac{{1}}{{2}} \\cdot {a} \\cdot {b} \\cdot {L(s)} = {L(S)}$.", f"The largest angle $\\gamma$ is opposite the side ${c}$. $\\cos \\gamma = \\frac{{{a*a} + {b*b} - {c*c}}}{{{2*a*b}}} = {L(k)}$, $\\sin \\gamma = \\sqrt{{1 - \\left({L(k)}\\right)^2}} = {L(s)}$. $S = \\frac{{1}}{{2}} \\cdot {a} \\cdot {b} \\cdot {L(s)} = {L(S)}$."),
             ("$\\sin^2 \\gamma + \\cos^2 \\gamma = 1$ адилтгалыг ашиглаарай.", "Use the identity $\\sin^2 \\gamma + \\cos^2 \\gamma = 1$."), [z(f"{a}*{b}*sin(acos(Rational({a*a+b*b-c*c},{2*a*b})))/2", S)])


@D_.kind("figure", 3, [(7, 8, 10, 2), (12, 8, 16, 9), (8, 13, 15, 5)])
def _(c, b, a, x):
    k = Q(c * c + a * a - b * b, 2 * a * c)
    d2 = c * c + x * x - 2 * c * x * k
    v = math.isqrt(int(d2))
    assert v * v == d2
    P0 = {"B": (0, 0), "C": (a, 0), "D": (x, 0)}
    P0["A"] = third(P0["B"], P0["C"], c, b)
    ok(dist(P0["A"], P0["D"]), v)
    fig = geo_fig(P0, [seg("A", "B", str(c)), seg("A", "C", str(b)), seg("B", "D", str(x)), seg("D", "C", str(a - x)), seg("A", "D")], show="ABCD", height=180)
    return P("Зурагт $D$ цэг $BC$ тал дээр оршино. Өгсөн уртуудаар $AD$-г олоорой.", "In the figure $D$ lies on side $BC$. Use the given lengths to find $AD$.",
             n(v), [(n(d2), "no-root"), (n(sp.sqrt(c * c - x * x)), "right-angle", ("$AD$ нь $BC$ талд перпендикуляр биш.", "$AD$ is not perpendicular to $BC$.")), (n(sp.sqrt(c * c + x * x)), "right-angle", ("$B$ өнцөг $90^\\circ$ биш.", "Angle $B$ is not $90^\\circ$.")), (n(sp.sqrt(c * c + x * x + 2 * c * x * k)), "sign")],
             (f"$ABC$ гурвалжнаас $\\cos B = \\frac{{{c*c} + {a*a} - {b*b}}}{{2 \\cdot {c} \\cdot {a}}} = {L(k)}$. $ABD$ гурвалжнаас $AD^2 = {c*c} + {x*x} - 2 \\cdot {c} \\cdot {x} \\cdot {L(k)} = {d2}$, $AD = {v}$.", f"From triangle $ABC$, $\\cos B = \\frac{{{c*c} + {a*a} - {b*b}}}{{2 \\cdot {c} \\cdot {a}}} = {L(k)}$. From triangle $ABD$, $AD^2 = {c*c} + {x*x} - 2 \\cdot {c} \\cdot {x} \\cdot {L(k)} = {d2}$, so $AD = {v}$."),
             ("$B$ өнцөг хоёр гурвалжинд хоёуланд нь бий.", "Angle $B$ belongs to two triangles."), [f"Eq({c}**2+{x}**2-2*{c}*{x}*Rational({c*c+a*a-b*b},{2*a*c}), {v}**2)"], fig=fig)


@D_.kind("reverse", 3, [(2, Q(-1, 2)), (1, Q(1, 8)), (1, Q(1, 5))])
def _(k, t):
    x = next(v for v in range(k + 1, 60) if Q(v * v + (v + k) ** 2 - (v + 2 * k) ** 2, 2 * v * (v + k)) == t)
    lhs = f"\\frac{{x^2 + (x + {k})^2 - (x + {2*k})^2}}{{2x(x + {k})}}"
    red = f"\\frac{{x - {3*k}}}{{2x}}"
    kx = f"x + {k}"
    return P(f"Гурвалжны талууд $x$, $x + {k}$, $x + {2*k}$. Хамгийн том өнцгийн косинус ${L(t)}$. $x$-ийг олоорой.", f"The sides of a triangle are $x$, $x + {k}$ and $x + {2*k}$. The cosine of the largest angle is ${L(t)}$. Find $x$.",
             n(x), [(n(x + 2 * k), "not-asked", ("Энэ нь хамгийн урт тал.", "That is the longest side.")), (n(x + k), "not-asked", ("Энэ нь дунд урттай тал.", "That is the side of middle length.")), (n(3 * k), "right-angle", ("Энэ үед хамгийн том өнцөг $90^\\circ$ болно.", "With this value the largest angle would be $90^\\circ$."))],
             (f"Хамгийн том өнцөг $x + {2*k}$ талын эсрэг оршино. Хүртвэр нь $(x - {3*k})({kx})$ тул ${lhs} = {red}$. ${red} = {L(t)}$ тэгшитгэлээс $x = {x}$.", f"The largest angle is opposite the side $x + {2*k}$. The numerator is $(x - {3*k})({kx})$, so ${lhs} = {red}$. From ${red} = {L(t)}$ we get $x = {x}$."),
             ("Хамгийн том өнцөг аль талын эсрэг орших вэ? Косинусыг нь $x$-ээр бичээрэй.", "What side is the largest angle opposite? Write its cosine in terms of $x$."), [f"Eq(Rational({x}**2+({x}+{k})**2-({x}+{2*k})**2, 2*{x}*({x}+{k})), Rational({t.p},{t.q}))"])


@D_.kind("multi-step", 3, [("3ab", 60), ("ab", 120), ("(2 + \\sqrt{3})ab", 30)])
def _(r, g):
    oth = [x for x in (60, 120, 30, 150) if x not in (g, 180 - g)]
    ms = {60: "ab", 120: "-ab", 30: "\\sqrt{3}ab"}[g]
    sp_ = ("$\\cos C$ хэдтэй тэнцүү болохыг дахин бичээрэй.", "Write again what $\\cos C$ is equal to.")
    return P(f"Гурвалжны талууд $(a + b + c)(a + b - c) = {r}$ нөхцөлийг хангана. $c$ талын эсрэг орших $C$ өнцөг хэдэн градус вэ?", f"The sides of a triangle satisfy $(a + b + c)(a + b - c) = {r}$. How many degrees is the angle $C$ opposite the side $c$?",
             g_(g), [(g_(180 - g), "sign", ("$a^2 + b^2 - c^2$ илэрхийллийн тэмдгийг дахин шалгаарай.", "Check the sign of $a^2 + b^2 - c^2$ again.")), (g_(90), "right-angle", ("$a^2 + b^2 - c^2$ тэгтэй тэнцүү биш.", "$a^2 + b^2 - c^2$ is not zero.")), (g_(oth[0]), "special", sp_), (g_(oth[1]), "special", sp_)],
             (f"Зүүн тал $(a + b)^2 - c^2 = a^2 + b^2 - c^2 + 2ab$. Иймд $a^2 + b^2 - c^2 = {ms}$, $\\cos C = \\frac{{{ms}}}{{2ab}} = {lc(g)}$, $C = {g}^\\circ$.", f"The left side is $(a + b)^2 - c^2 = a^2 + b^2 - c^2 + 2ab$. So $a^2 + b^2 - c^2 = {ms}$, $\\cos C = \\frac{{{ms}}}{{2ab}} = {lc(g)}$ and $C = {g}^\\circ$."),
             ("Зүүн тал бол $a + b$ ба $c$ хоёрын квадратын ялгавар.", "The left side is a difference of squares, of $a + b$ and $c$."), [z(f"2+2*{co(g)}", {60: "3", 120: "1", 30: "2+sqrt(3)"}[g])])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хэдэн гурвалжин байх вэ", "How many triangles are there"),
          ("Ижил синустай хоёр өнцөг бий. Хоёулаа гурвалжинд багтах эсэхийг шалгаарай.", "Two angles have the same sine. Check whether both of them fit in the triangle."),
          ("Хоёр тал ба тэдгээрийн хооронд оршдоггүй өнцгөөр боломжит бүх гурвалжныг олох.", "Find every triangle with two given sides and an angle that is not between them."),
          ("$A$ хурц өнцөг $a$ талын эсрэг оршино. $a < b\\sin A$ бол гурвалжин байхгүй, $b\\sin A < a < b$ бол хоёр, $a = b\\sin A$ эсвэл $a \\ge b$ бол нэг гурвалжин.", "Let $A$ be the acute angle opposite the side $a$. If $a < b\\sin A$ there is no triangle, if $b\\sin A < a < b$ there are two, and if $a = b\\sin A$ or $a \\ge b$ there is one."))


@E_.kind("compare", 2, [(2, [(5, 12, 30), (7, 12, 30), (13, 12, 30), (14, 12, 150)]), (0, [(8, 10, 45), (12, 10, 60), (8, 10, 60), (15, 10, 120)]), (1, [(3, 8, 30), (5, 8, 30), (6, 8, 150), (4, 8, 30)])])
def _(w, rows):
    cn = [count(*r) for r in rows]
    assert cn.count(w) == 1, cn
    k = cn.index(w) + 1
    a, b, al = rows[k - 1]
    tb = lambda h: table([h, "$a$", "$b$", "$\\angle A$"], [[f"${i+1}$", n(p), n(q), g_(r)] for i, (p, q, r) in enumerate(rows)])
    ask = {2: ("Зөвхөн нэг дугаарын өгөгдлөөр хоёр өөр гурвалжин байгуулж болно.", "The measurements with one of the numbers can belong to two different triangles."), 0: ("Нэг дугаарын өгөгдлөөр гурвалжин огт байгуулж болохгүй.", "With one of the numbers there is no triangle at all."), 1: ("Зөвхөн нэг дугаарын өгөгдлөөр яг нэг гурвалжин байгуулж болно.", "With only one of the numbers there is exactly one triangle.")}[w]
    say = {0: ("гурвалжин байхгүй", "there is no triangle"), 1: ("нэг гурвалжин бий", "there is one triangle"), 2: ("хоёр гурвалжин бий", "there are two triangles")}
    h = cl(b * sn(al))
    why = {2: (f"${k}$ дугаарт $b\\sin A = {L(h)}$. ${L(h)} < {a} < {b}$ тул хоёр гурвалжин бий.", f"For number ${k}$, $b\\sin A = {L(h)}$. ${L(h)} < {a} < {b}$, so there are two triangles."),
           0: (f"${k}$ дугаарт $b\\sin A = {L(h)}$. ${a} < {L(h)}$ тул $a$ тал хэт богино, гурвалжин үүсэхгүй.", f"For number ${k}$, $b\\sin A = {L(h)}$. Since ${a} < {L(h)}$, the side $a$ is too short and there is no triangle."),
           1: (f"${k}$ дугаарт $b\\sin A = {L(h)}$, яг $a$-тай тэнцүү. Энэ үед $\\angle B = 90^\\circ$, гурвалжин ганц.", f"For number ${k}$, $b\\sin A = {L(h)}$, which is exactly $a$. Then $\\angle B = 90^\\circ$ and the triangle is the only one.")}[w]
    fb = lambda i: ("$a$ талыг $b\\sin A$ ба $b$ хоёртой харьцуулаарай.", "Compare $a$ with $b\\sin A$ and with $b$.") if rows[i][2] < 90 else ("Мохоо өнцгийн эсрэг хамгийн урт тал оршино.", "The longest side lies opposite an obtuse angle.")
    return P(f"$ABC$ гурвалжны $a$, $b$ тал ба $a$-ийн эсрэг $A$ өнцгийг дөрвөн янзаар өгчээ. {ask[0]} Тэр дугаарыг бичээрэй.{tb('Дугаар')}", f"The sides $a$, $b$ of a triangle $ABC$ and the angle $A$ opposite $a$ are given in four ways. {ask[1]} Write that number.{tb('Number')}",
             n(k), [(n(i + 1), "test-it", (f"Энд {say[cn[i]][0]}. {fb(i)[0]}", f"Here {say[cn[i]][1]}. {fb(i)[1]}")) for i in range(4) if i != k - 1], why,
             ("Хурц өнцөгтэй мөр бүрт $b\\sin A$ өндрийг олж, $a$-тай харьцуулаарай.", "Find the height $b\\sin A$ in each row with an acute angle and compare it with $a$."),
             {2: [f"{b}*sin(pi*{al}/180) < {a}", f"{a} < {b}"], 0: [f"{b}*sin(pi*{al}/180) > {a}"], 1: [f"Eq({b}*sin(pi*{al}/180), {a})"]}[w])


def swing(b, al, a, tail=1.5, base=None, dashed=False):
    """AC = b at the angle al over a ray, and both places B₁, B₂ of the side CB = a. base: a label for B₁B₂."""
    h, f = float(b) * math.sin(math.radians(al)), float(b) * math.cos(math.radians(al))
    t = math.sqrt(float(a) ** 2 - h * h)
    P0 = {"A": (0, 0), "C": (f, h), "B₁": (f - t, 0), "B₂": (f + t, 0), "x": (f + t + tail, 0)}
    ok(dist(P0["C"], P0["B₁"]), a), ok(dist(P0["C"], P0["B₂"]), a), ok(an(P0["A"], P0["x"], P0["C"]), al)
    kw = {"color": "accent", **({"dashed": True} if dashed else {})}
    objs = [seg("A", "C", tx(sp.sympify(b))), seg("A", "B₁"), seg("B₁", "B₂", base), seg("B₂", "x"), seg("C", "B₁", tx(sp.sympify(a)), **kw), seg("C", "B₂", tx(sp.sympify(a)), **kw), ang("A", "x", "C", f"{al}°")]
    return geo_fig(P0, objs, show=["A", "C", "B₁", "B₂"], height=200), 2 * t


@E_.kind("figure", 2, [(10, 30), (14, 30), (20, 60)])
def _(b, al):
    h = cl(b * sn(al))
    v = [t for t in range(1, b + 5) if count(t, b, al) == 2]
    k = len(v)
    f, hh = b * math.cos(math.radians(al)), b * math.sin(math.radians(al))
    P0 = {"A": (0, 0), "C": (f, hh), "x": (f * 1.9 + b * 0.25, 0)}
    ok(an(P0["A"], P0["x"], P0["C"]), al)
    fig = geo_fig(P0, [seg("A", "C", str(b)), {"kind": "ray", "from": "A", "to": "x"}, seg("A", "x"), ang("A", "x", "C", f"{al}°")], show="AC", height=170)
    return P(f"$ABC$ гурвалжинд $AC = {b}$, $\\angle A = {al}^\\circ$. $B$ орой зурагт үзүүлсэн туяан дээр оршино. $BC$ талын урт $n$ нь натурал тоо. $n$-ийн хэдэн утганд яг хоёр өөр гурвалжин гарах вэ?", f"In triangle $ABC$, $AC = {b}$ and $\\angle A = {al}^\\circ$. The vertex $B$ lies on the ray shown in the figure. The length of $BC$ is a natural number $n$. For how many values of $n$ are there exactly two different triangles?",
             n(k), [(n(k + 1), "test-it", (f"$n = {b}$ утгыг бас тоолжээ. Тэр үед нэг гурвалжин л гарна.", f"The value $n = {b}$ was counted too. It gives only one triangle.")), (n(b - 1), "test-it", ("$n$ хэт бага бол $BC$ тал туяанд хүрэхгүй.", "If $n$ is too small, the side $BC$ does not reach the ray.")), (n(v[0]), "not-asked", ("Энэ нь тохирох хамгийн бага $n$. Утгуудын тоог асуусан.", "That is the least $n$ that works. The question asks how many there are."))],
             (f"$C$-ээс туяа хүртэлх зай ${b}{sd(al)} = {L(h)}$. Хоёр гурвалжин гарах нөхцөл ${L(h)} < n < {b}$. Хамгийн бага нь ${v[0]}$, хамгийн их нь ${v[-1]}$, нийт ${k}$ утга.", f"The distance from $C$ to the ray is ${b}{sd(al)} = {L(h)}$. There are two triangles when ${L(h)} < n < {b}$. The least is ${v[0]}$ and the greatest is ${v[-1]}$, so there are ${k}$ values."),
             ("$C$ цэгээс туяа хүртэлх зайг олоорой.", "Find the distance from $C$ to the ray."), [f"{v[0]} > {b}*sin(pi*{al}/180)", f"{v[0]-1} <= {b}*sin(pi*{al}/180)", f"Eq({b}-{v[0]}, {k})"], fig=fig)


@E_.kind("find-the-mistake", 2, [(45, 6 * r2, 6, 30), (60, 5 * r3, 5 * r2, 45), (120, 4 * r3, 4, 30)])
def _(al, a, b, be):
    b = sp.sympify(b)
    ok(b * sn(al) / a, sn(be))
    w = 180 - be
    assert count(a, b, al) == 1 and al + w >= 180
    two = f"${be}^\\circ,\\ {w}^\\circ$"
    return P(f"$ABC$ гурвалжинд $\\angle A = {al}^\\circ$, $BC = {L(a)}$, $AC = {L(b)}$. Сараа $\\sin B = {ls(be)}$ гэж зөв олоод, $\\angle B$ нь ${be}^\\circ$ эсвэл ${w}^\\circ$ гэж дүгнэв. Дүгнэлт нь буруу. $\\angle B$-ийн боломжит бүх утгыг градусаар бичээрэй.", f"In triangle $ABC$, $\\angle A = {al}^\\circ$, $BC = {L(a)}$ and $AC = {L(b)}$. Saraa correctly found $\\sin B = {ls(be)}$ and concluded that $\\angle B$ is ${be}^\\circ$ or ${w}^\\circ$. Her conclusion is wrong. Write every possible value of $\\angle B$ in degrees.",
             g_(be), [(g_(w), "test-it", (f"${al}^\\circ + {w}^\\circ = {al+w}^\\circ$. Гурав дахь өнцөг үлдэхгүй.", f"${al}^\\circ + {w}^\\circ = {al+w}^\\circ$. Nothing is left for the third angle.")), (two, "test-it", ("Энэ нь Сараагийн хариу. $\\angle A + \\angle B$ нийлбэрийг хоёр тохиолдолд шалгаарай.", "That is Saraa's answer. Check the sum $\\angle A + \\angle B$ in both cases.")), (g_(60), "special", (f"Синус нь ${ls(be)}$ байх өнцгийг дахин олоорой.", f"Find again the angle whose sine is ${ls(be)}$."))],
             (f"$\\angle B = {w}^\\circ$ бол $\\angle A + \\angle B = {al+w}^\\circ$, $180^\\circ$-аас бага биш. Иймд зөвхөн $\\angle B = {be}^\\circ$.", f"If $\\angle B = {w}^\\circ$, then $\\angle A + \\angle B = {al+w}^\\circ$, which is not less than $180^\\circ$. So $\\angle B = {be}^\\circ$ only."),
             ("Гурвалжны хоёр өнцгийн нийлбэр $180^\\circ$-аас бага.", "Two angles of a triangle add up to less than $180^\\circ$."), [z(f"({b})*{si(al)}/({a})", si(be)), f"{al}+{w} >= 180", f"{al}+{be} < 180"])


@E_.kind("explain", 2, [(0, "s"), (1, "a"), (2, "n")])
def _(i, r):
    cl_ = [("$\\angle A$ хурц, $BC < AC$ бол $\\angle A$, $AC$, $BC$-ийн эдгээр утгаар яг хоёр өөр $ABC$ гурвалжин гарна.", "If $\\angle A$ is acute and $BC < AC$, there are exactly two different triangles $ABC$ with these values of $\\angle A$, $AC$ and $BC$."),
           ("$\\angle A$ мохоо, $BC > AC$ бол $\\angle A$, $AC$, $BC$-ийн эдгээр утгаар яг нэг $ABC$ гурвалжин гарна.", "If $\\angle A$ is obtuse and $BC > AC$, there is exactly one triangle $ABC$ with these values of $\\angle A$, $AC$ and $BC$."),
           ("$\\angle A$ мохоо байх $ABC$ гурвалжинд $BC < AC$.", "In a triangle $ABC$ with obtuse $\\angle A$, $BC < AC$.")][i]
    why = [("$\\angle A = 30^\\circ$, $AC = 10$ үед $BC = 7$ бол хоёр гурвалжин бий, $BC = 3$ бол нэг ч гурвалжин байхгүй. $BC$ өндрөөс урт эсэхээс шалтгаална.", "With $\\angle A = 30^\\circ$ and $AC = 10$, $BC = 7$ gives two triangles and $BC = 3$ gives none. It depends on whether $BC$ is longer than the height."),
           ("$BC > AC$ тул $\\sin B = \\frac{AC\\sin A}{BC} < \\sin A$. Ийм синустай хурц өнцөг ганц бөгөөд $180^\\circ - \\angle A$-аас бага тул гурвалжин гарна. $\\angle A$ мохоо тул $\\angle B$ мохоо байж чадахгүй.", "Since $BC > AC$, $\\sin B = \\frac{AC\\sin A}{BC} < \\sin A$. Only one acute angle has this sine, and it is less than $180^\\circ - \\angle A$, so there is a triangle. $\\angle A$ is obtuse, so $\\angle B$ cannot be obtuse."),
           ("Мохоо өнцөг гурвалжны хамгийн том өнцөг тул эсрэг орших $BC$ тал хамгийн урт.", "An obtuse angle is the largest angle of a triangle, so the side $BC$ opposite it is the longest.")][i]
    fb = [("$BC$ тал $AC\\sin A$ өндрөөс урт, богино хоёр тохиолдлыг туршаарай.", "Try $BC$ longer and shorter than the height $AC\\sin A$."), ("$BC > AC$ бол $\\angle B$ мохоо байж чадах уу?", "Can $\\angle B$ be obtuse when $BC > AC$?"), ("Мохоо өнцгийн эсрэг ямар тал оршдог вэ?", "What side lies opposite an obtuse angle?")][i]
    ck = [["10*sin(pi/6) < 7", "7 < 10", "10*sin(pi/6) > 3"], ["N(asin(sin(2*pi/3)*Rational(9,10))+2*pi/3) < N(pi)", "N(asin(sin(5*pi/6)*Rational(9,10))+5*pi/6) < N(pi)"], ["N(asin(sin(2*pi/3)*Rational(10,9))+2*pi/3) > N(pi)", "N(asin(sin(5*pi/6)*Rational(10,9))+5*pi/6) > N(pi)"]][i]
    asn = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
    return P(f"«{cl_[0]}» Энэ өгүүлбэр хэр үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурван хариултын нэгийг бичээрэй.", f"“{cl_[1]}” How often is this statement true? Write one of the three answers: always, sometimes, never.",
             asn[r], [(asn[q], "test-it", fb) for q in "asn" if q != r] + [(("тодорхойлох боломжгүй", "cannot be decided"), "test-it", fb)], why,
             [("$C$ цэгээс $AB$ шулуун хүртэлх өндрийг бодоорой.", "Think of the height from $C$ to the line $AB$."), ("Урт талын эсрэг том өнцөг оршино.", "The larger angle lies opposite the longer side."), ("Нэг гурвалжинд хэдэн мохоо өнцөг байж болох вэ?", "How many obtuse angles can a triangle have?")][i], ck)


@E_.kind("multi-step", 3, [(30, 4, 4 * r3, 60), (45, 4 * r2, 4 * r3, 60), (30, 4, 4 * r2, 45)])
def _(al, a, b, be):
    a = sp.sympify(a)
    ok(b * sn(al) / a, sn(be))
    assert count(a, b, al) == 2
    c1, c2 = 180 - al - be, be - al
    S1, S2 = cl(a * b * sn(c1) / 2), cl(a * b * sn(c2) / 2)
    fig, _t = swing(b, al, a)
    return P(f"$ABC$ гурвалжинд $\\angle A = {al}^\\circ$, $AC = {L(b)}$, $BC = {L(a)}$. Зурагт $B$ оройн боломжит хоёр байрлалыг $B_1$, $B_2$ гэж тэмдэглэв. $AB_1C$ ба $AB_2C$ гурвалжны талбайн яг утгыг хоёуланг нь бичээрэй.", f"In triangle $ABC$, $\\angle A = {al}^\\circ$, $AC = {L(b)}$ and $BC = {L(a)}$. The two possible positions of $B$ are marked $B_1$ and $B_2$ in the figure. Write the exact areas of both triangles $AB_1C$ and $AB_2C$.",
             V2(S2, S1), [(n(S1), "one-of-two"), (n(S2), "one-of-two"), (V2(2 * S2, 2 * S1), "forgot-half")],
             (f"$\\sin B = \\frac{{{L(b)}{sd(al)}}}{{{L(a)}}} = {ls(be)}$, $B$ нь ${be}^\\circ$ эсвэл ${180-be}^\\circ$. Тэгвэл $C$ нь ${c1}^\\circ$ эсвэл ${c2}^\\circ$. $S = \\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {L(b)}\\sin C$ томьёогоор талбайнууд ${L(S1)}$ ба ${L(S2)}$.", f"$\\sin B = \\frac{{{L(b)}{sd(al)}}}{{{L(a)}}} = {ls(be)}$, so $B$ is ${be}^\\circ$ or ${180-be}^\\circ$. Then $C$ is ${c1}^\\circ$ or ${c2}^\\circ$. From $S = \\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {L(b)}\\sin C$ the areas are ${L(S1)}$ and ${L(S2)}$."),
             ("Эхлээд $B$ өнцгийн, дараа нь $C$ өнцгийн хоёр утгыг олоорой.", "First find the two values of angle $B$, then those of angle $C$."), [z(f"({a})*({b})*{si(c1)}/2", S1), z(f"({a})*({b})*{si(c2)}/2", S2)], fig=fig)


@E_.kind("modelling", 3, [(24, 30, 13), (16, 30, 10), (15 * r2, 45, 17)])
def _(b, al, a):
    b = sp.sympify(b)
    h = cl(b * sn(al))
    assert count(a, b, al) == 2
    fig, w = swing(b, al, a, tail=2.5, base="x", dashed=True)
    x = round(w)
    ok(w, x)
    return P(f"${L(b)}$ м урт $AC$ налуу багана хэвтээ газартай ${al}^\\circ$ өнцөг үүсгэнэ. $C$ оройгоос ${a}$ м урт тросс чанга татаж, зурагт үзүүлсэн $B_1$ эсвэл $B_2$ цэгт газарт бэхэлж болно. Энэ хоёр цэгийн хоорондох зай хэдэн метр вэ?", f"A slanting pole $AC$ is ${L(b)}$ m long and makes an angle of ${al}^\\circ$ with the level ground. A cable ${a}$ m long is pulled tight from the top $C$ and can be fixed to the ground at $B_1$ or at $B_2$ in the figure. How many meters apart are these two points?",
             n(x), [(n(Q(x, 2)), "not-asked", ("Энэ нь өндрийн сууриас нэг цэг хүртэлх зай. Нөгөө цэг мөн адил зайд бий.", "That is the distance from the foot of the height to one point. The other point is just as far.")), (n(h), "not-asked", ("Энэ нь $C$ цэгийн газраас дээших өндөр.", "That is the height of $C$ above the ground.")), (n(2 * a), "test-it", ("Троссын хоёр байрлал нэг шулуун дээр оршихгүй.", "The two positions of the cable are not on one line."))],
             (f"$C$ цэгийн өндөр ${L(b)}{sd(al)} = {L(h)}$ м. $CB_1 = CB_2$ тул өндрийн суурь $B_1B_2$ хэрчмийн дундаж цэг. Зай нь $2\\sqrt{{{a}^2 - {L(h)}^2}} = {x}$ м.", f"The height of $C$ is ${L(b)}{sd(al)} = {L(h)}$ m. $CB_1 = CB_2$, so the foot of the height is the midpoint of $B_1B_2$. The distance is $2\\sqrt{{{a}^2 - {L(h)}^2}} = {x}$ m."),
             ("$C$ цэгээс газарт перпендикуляр буулгаарай.", "Drop a perpendicular from $C$ to the ground."), [z(f"2*sqrt({a}**2-(({b})*{si(al)})**2)", x)], fig=fig)


@E_.kind("multi-step", 3, [(60, 10, 9), (30, 12, 7), (45, 6 * r2, 7)])
def _(al, b, a):
    b = sp.sympify(b)
    s, p = cl(2 * b * cs(al)), cl(b * b - a * a)
    assert count(a, b, al) == 2
    fig, _t = swing(b, al, a)
    disc = f"sqrt({a}**2-(({b})*{si(al)})**2)"
    return P(f"$ABC$ гурвалжинд $\\angle A = {al}^\\circ$, $AC = {L(b)}$, $BC = {a}$. Зурагт үзүүлснээр ийм хоёр гурвалжин бий. $AB$ талын боломжит хоёр уртын нийлбэрийг олоорой.", f"In triangle $ABC$, $\\angle A = {al}^\\circ$, $AC = {L(b)}$ and $BC = {a}$. As the figure shows, there are two such triangles. Find the sum of the two possible lengths of $AB$.",
             n(s), [(n(p), "not-asked", ("Энэ нь хоёр уртын үржвэр.", "That is the product of the two lengths.")), (n(cl(s / 2)), "arith", ("Косинустай гишүүний $2$ үржигдэхүүнийг мартжээ.", "The factor $2$ in the term with the cosine was forgotten.")), (n(2 * a), "test-it", ("Энэ нь $CB_1$ ба $CB_2$ хэрчмийн нийлбэр.", "That is the sum of the segments $CB_1$ and $CB_2$."))],
             (f"$AB = x$ гэвэл ${a}^2 = x^2 + {L(cl(b*b))} - 2 \\cdot {L(b)}x{cd(al)}$ буюу $x^2 - {L(s)}x {pl(p)} = 0$. Виетийн теоремоор шийдүүдийн нийлбэр ${L(s)}$.", f"Let $AB = x$. Then ${a}^2 = x^2 + {L(cl(b*b))} - 2 \\cdot {L(b)}x{cd(al)}$, that is $x^2 - {L(s)}x {pl(p)} = 0$. By Vieta's theorem the sum of the roots is ${L(s)}$."),
             ("$AB = x$ гээд косинусын теоремыг $A$ өнцгөөр бичээрэй. Шийд бүрийг тусад нь олох шаардлагагүй.", "Let $AB = x$ and write the law of cosines with angle $A$. You do not need each root by itself."), [z(f"(({b})*{co(al)}+{disc})+(({b})*{co(al)}-{disc})", s), z(f"(({b})*{co(al)}+{disc})*(({b})*{co(al)}-{disc})", p), f"N(({b})*{si(al)}) < {a}", f"N({b}) > {a}"], fig=fig)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Багтаасан тойргийн радиус", "The radius of the circumscribed circle"),
          ("$R$ нь гурвалжны гурван оройг дайрсан тойргийн радиус.", "$R$ is the radius of the circle through the three vertices of the triangle."),
          ("Синусын теоремын харьцааг багтаасан тойргийн диаметртэй холбон хэрэглэх.", "Use the fact that the ratio in the law of sines is the diameter of the circumscribed circle."),
          ("$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$, иймд $a = 2R\\sin A$. $R$ нь багтаасан тойргийн радиус.", "$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$, so $a = 2R\\sin A$. $R$ is the radius of the circumscribed circle."))


@F_.kind("multi-step", 2, [(3, 5, 120), (3 * r2, 7, 45), (8, 15, 60)])
def _(a, b, g):
    a = sp.sympify(a)
    c = closed(a, b, g)
    R = cl(c / (2 * sn(g)))
    P0 = {"C": (0, 0), "A": (b, 0), "B": pol((0, 0), float(a), g)}
    ok(dist(P0["A"], P0["B"]), c)
    o = circum(list(P0.values()))
    ok(dist(o, P0["A"]), R)
    fig = ringed(P0, loop("C", "A", "B", lab=(str(b), None, tx(a))) + [ang("C", "A", "B", f"{g}°")], [(o, R)], "ABC", 220)
    return P("Зургийн гурвалжныг багтаасан тойргийн радиусын яг утгыг олоорой.", "Find the exact radius of the circle around the triangle in the figure.",
             n(R), [(n(cl(2 * R)), "two-r"), (n(c), "not-asked", ("Энэ нь $AB$ тал.", "That is the side $AB$.")), (n(cl(c / 2)), "test-it", ("$\\angle C$ нь $90^\\circ$ биш тул $AB$ диаметр биш.", "$\\angle C$ is not $90^\\circ$, so $AB$ is not a diameter.")), (n(cl(c * sn(g) / 2)), "arith", ("Синусаар үржүүлэх биш, хуваана.", "Divide by the sine, do not multiply."))],
             same(f"$AB^2 = {L(cl(a*a))} + {b*b} - 2 \\cdot {L(a)} \\cdot {b}{cd(g)} = {L(cl(c*c))}$, $AB = {L(c)}$. $2R = \\frac{{AB}}{{{sd(g)}}}$, $R = {L(R)}$."),
             ("Эхлээд өгөгдсөн өнцгийн эсрэг орших талыг олоорой.", "First find the side opposite the given angle."), [z(f"sqrt(({a})**2+{b}**2-2*({a})*{b}*{co(g)})/(2*{si(g)})", R)], fig=fig)


@F_.kind("direct", 2, [(6, 8, 10), (3, 5, 7), (9, 10, 17)])
def _(a, b, c):
    k = Q(a * a + b * b - c * c, 2 * a * b)
    S = cl(a * b * sp.sqrt(1 - k * k) / 2)
    pr = a * b * c
    R = cl(Q(pr, 4) / S)
    return P(f"Гурвалжны гурван талын уртын үржвэр ${pr}$, багтаасан тойргийн радиус ${L(R)}$. Гурвалжны талбайн яг утгыг олоорой.", f"The product of the three side lengths of a triangle is ${pr}$, and the radius of its circumscribed circle is ${L(R)}$. Find the exact area of the triangle.",
             n(S), [(n(cl(2 * S)), "forgot-half", ("$S = \\frac{1}{2}ab\\sin C$ ба $\\sin C = \\frac{c}{2R}$ хоёр томьёоны хуваарьт тус бүр $2$ бий.", "There is a $2$ in the denominator both of $S = \\frac{1}{2}ab\\sin C$ and of $\\sin C = \\frac{c}{2R}$.")), (n(cl(4 * S)), "arith", ("Хуваарьт $4$ үржигдэхүүн дутуу байна.", "The factor $4$ is missing in the denominator.")), (n(cl(Q(pr, 4) * R)), "arith", ("$R$-ээр үржүүлэх биш, хуваана.", "Divide by $R$, do not multiply."))],
             (f"$\\sin C = \\frac{{c}}{{2R}}$ тул $S = \\frac{{1}}{{2}}ab \\cdot \\frac{{c}}{{2R}} = \\frac{{abc}}{{4R}}$. $abc = {pr}$, $4R = {L(cl(4*R))}$ тул $S = {L(S)}$.", f"$\\sin C = \\frac{{c}}{{2R}}$, so $S = \\frac{{1}}{{2}}ab \\cdot \\frac{{c}}{{2R}} = \\frac{{abc}}{{4R}}$. With $abc = {pr}$ and $4R = {L(cl(4*R))}$ we get $S = {L(S)}$."),
             ("$S = \\frac{1}{2}ab\\sin C$ томьёон дахь синусыг $c$ ба $R$-ээр солиорой.", "In $S = \\frac{1}{2}ab\\sin C$ replace the sine using $c$ and $R$."), [z(f"{pr}/(4*({R}))", S)])


@F_.kind("figure", 3, [((3, 4, 5), 4, 1), ((2, 3, 7), 8, 1), ((1, 5, 6), 10, 0)])
def _(r, R, big):
    t = sum(r)
    ag = [180 * k // t for k in r]
    assert sum(ag) == 180
    g, o = (ag[2], ag[0]) if big else (ag[0], ag[2])
    x = cl(2 * R * sn(g))
    P0 = {"A": pol((0, 0), R, 250), "B": pol((0, 0), R, 250 + 2 * ag[0]), "C": pol((0, 0), R, 250 + 2 * ag[0] + 2 * ag[1])}
    ok(an(P0["C"], P0["A"], P0["B"]), ag[0]), ok(an(P0["A"], P0["B"], P0["C"]), ag[1])
    fig = ringed(P0, loop("A", "B", "C"), [((0, 0), R)], "ABC", 210)
    wd = ("урт", "longest") if big else ("богино", "shortest")
    wd2 = ("том", "largest") if big else ("бага", "smallest")
    lst = ",\\ ".join(f"{v}^\\circ" for v in ag)
    return P(f"Зургийн тойргийн радиус ${R}$. $ABC$ гурвалжны оройнууд тойргийг ${r[0]} : {r[1]} : {r[2]}$ харьцаатай гурван нумд хуваана. Гурвалжны хамгийн {wd[0]} талын яг уртыг олоорой.", f"The circle in the figure has radius ${R}$. The vertices of triangle $ABC$ divide the circle into three arcs in the ratio ${r[0]} : {r[1]} : {r[2]}$. Find the exact length of the {wd[1]} side of the triangle.",
             n(x), [(n(cl(x / 2)), "two-r"), (n(cl(2 * R * sn(o))), "not-asked", ("Энэ нь хамгийн богино тал. Том өнцгийн эсрэг урт тал оршино.", "That is the shortest side. The longer side is opposite the larger angle.") if big else ("Энэ нь хамгийн урт тал. Бага өнцгийн эсрэг богино тал оршино.", "That is the longest side. The shorter side is opposite the smaller angle.")), (n(cl(2 * R * sn(ag[1]))), "not-asked", ("Энэ нь дунд урттай тал.", "That is the side of middle length."))],
             (f"Багтсан өнцөг нумынхаа хагастай тэнцүү тул гурвалжны өнцгүүд ${lst}$. Хамгийн {wd2[0]} өнцөг ${g}^\\circ$, эсрэг тал нь $2 \\cdot {R} \\cdot {sd(g)} = {L(x)}$.", f"An inscribed angle is half of its arc, so the angles of the triangle are ${lst}$. The {wd2[1]} angle is ${g}^\\circ$, and the side opposite it is $2 \\cdot {R} \\cdot {sd(g)} = {L(x)}$."),
             ("Нумуудаас гурвалжны өнцгүүдийг олоорой. Багтсан өнцөг тулсан нумынхаа хагастай тэнцүү.", "Find the angles of the triangle from the arcs. An inscribed angle is half of its arc."), [z(f"2*{R}*sin(pi*Rational({r[2] if big else r[0]},{t}))", x)], fig=fig)


@F_.kind("figure", 3, [(6, 9, 4), (10, 8, Q(15, 2)), (12, 15, 8)])
def _(c, b, R1):
    x = R1 * Q(b, c)
    s = Q(c, 2) / R1  # the sine of angle ADB
    assert s < 1
    th, ad = math.asin(s), c * 0.6
    h = ad * math.sin(th)
    # D at the origin, B on the left, the angle ADB acute
    P0 = {"D": (0, 0), "A": (-ad * math.cos(th), h)}
    P0["B"], P0["C"] = (P0["A"][0] - math.sqrt(c * c - h * h), 0), (P0["A"][0] + math.sqrt(b * b - h * h), 0)
    assert P0["C"][0] > 0.8
    ok(dist(P0["A"], P0["B"]), c), ok(dist(P0["A"], P0["C"]), b)
    o1, o2 = circum([P0["A"], P0["B"], P0["D"]]), circum([P0["A"], P0["C"], P0["D"]])
    ok(dist(o1, P0["A"]), R1), ok(dist(o2, P0["A"]), x)
    fig = ringed(P0, [seg("A", "B"), seg("A", "C"), seg("B", "D"), seg("D", "C"), seg("A", "D")], [(o1, R1), (o2, x)], "ABCD", 240)
    return P(f"Зурагт $D$ цэг $BC$ тал дээр оршино. $ABD$ ба $ACD$ гурвалжныг багтаасан хоёр тойрог зуржээ. $AB = {c}$, $AC = {b}$. $ABD$ гурвалжныг багтаасан тойргийн радиус ${L(R1)}$. Нөгөө тойргийн радиусыг олоорой.", f"In the figure $D$ lies on side $BC$. The circles around triangles $ABD$ and $ACD$ are drawn. $AB = {c}$ and $AC = {b}$. The circle around triangle $ABD$ has radius ${L(R1)}$. Find the radius of the other circle.",
             n(x), [(n(R1 * Q(c, b)), "arith", ("Харьцаа урвуу байна.", "The ratio is upside down.")), (n(R1), "test-it", ("Хоёр тойрог тэнцүү биш. $AB$ ба $AC$ өөр урттай.", "The circles are not equal. $AB$ and $AC$ have different lengths.")), (n(R1 + b - c), "arith", ("Радиус талтай пропорционал өөрчлөгдөнө, ижил тоогоор биш.", "The radius changes in proportion to the side, not by the same amount.")), (n(Q(b, 2)), "right-angle", ("$AC$ нь диаметр биш.", "$AC$ is not a diameter."))],
             (f"$\\angle ADB + \\angle ADC = 180^\\circ$ тул $\\sin \\angle ADB = \\sin \\angle ADC$. Нөгөө радиус $R$ бол $\\frac{{{c}}}{{2 \\cdot {L(R1)}}} = \\frac{{{b}}}{{2R}}$, эндээс $R = {L(x)}$.", f"$\\angle ADB + \\angle ADC = 180^\\circ$, so $\\sin \\angle ADB = \\sin \\angle ADC$. If the other radius is $R$, then $\\frac{{{c}}}{{2 \\cdot {L(R1)}}} = \\frac{{{b}}}{{2R}}$ and $R = {L(x)}$."),
             ("$D$ орой дээрх хоёр өнцгийн синусыг $AB$, $AC$-ээр илэрхийлээрэй.", "Write the sines of the two angles at $D$ with $AB$ and $AC$."), [f"Eq({c}/(2*Rational({Q(R1).p},{Q(R1).q})), {b}/(2*Rational({x.p},{x.q})))"], fig=fig)


@F_.kind("multi-step", 3, [("+ \\sin A\\sin B", 120), ("- \\sin A\\sin B", 60), ("- \\sqrt{3}\\sin A\\sin B", 30)])
def _(t, g):
    tb = t.replace("\\sin A\\sin B", "ab")
    oth = [x for x in (30, 150, 60, 120) if x not in (g, 180 - g)]
    al, be = (180 - g) // 3, 2 * (180 - g) // 3
    sp_ = ("$\\cos C$ хэдтэй тэнцүү болохыг дахин бичээрэй.", "Write again what $\\cos C$ is equal to.")
    return P(f"$ABC$ гурвалжны өнцгүүд $\\sin^2 A + \\sin^2 B {t} = \\sin^2 C$ нөхцөлийг хангана. $C$ өнцөг хэдэн градус вэ?", f"The angles of triangle $ABC$ satisfy $\\sin^2 A + \\sin^2 B {t} = \\sin^2 C$. How many degrees is angle $C$?",
             g_(g), [(g_(180 - g), "sign"), (g_(90), "right-angle", ("$\\sin A\\sin B$ үржвэртэй гишүүн тэг биш.", "The term with $\\sin A\\sin B$ is not zero.")), (g_(oth[0]), "special", sp_), (g_(oth[1]), "special", sp_)],
             (f"$\\sin A = \\frac{{a}}{{2R}}$, $\\sin B = \\frac{{b}}{{2R}}$, $\\sin C = \\frac{{c}}{{2R}}$ гэж орлуулбал $a^2 + b^2 {tb} = c^2$. Косинусын теоремтой жишвэл $-2\\cos C = {L(cl(-2*cs(g)))}$, $C = {g}^\\circ$.", f"Putting $\\sin A = \\frac{{a}}{{2R}}$, $\\sin B = \\frac{{b}}{{2R}}$ and $\\sin C = \\frac{{c}}{{2R}}$ gives $a^2 + b^2 {tb} = c^2$. Comparing with the law of cosines, $-2\\cos C = {L(cl(-2*cs(g)))}$, so $C = {g}^\\circ$."),
             ("Синус бүрийг эсрэг тал ба $R$-ээр солиорой.", "Replace each sine using the opposite side and $R$."), [z(f"{si(al)}**2+{si(be)}**2-({cl(2*cs(g))})*{si(al)}*{si(be)}", f"{si(g)}**2"), f"Eq({al}+{be}+{g}, 180)"])


@F_.kind("recall", 3, [(6, 30, 70), (5, 45, 65), (4, 120, 25)])
def _(R, g, al):
    x = cl(2 * R * sn(g))
    be = 180 - g - al
    P0 = {"A": (0, 0), "B": (float(x), 0), "C": pol((0, 0), 2 * R * math.sin(math.radians(be)), al)}
    ok(an(P0["C"], P0["A"], P0["B"]), g)
    P0["H"] = (P0["C"][0], 0)
    fig = geo_fig(P0, [seg("A", "H"), seg("H", "B"), seg("B", "C", "a"), seg("C", "A", "b"), seg("C", "H", dashed=True), ang("H", "C", "B", right=True)], show="ABCH", height=210)
    return P(f"Зургийн $ABC$ гурвалжинд $\\angle C = {g}^\\circ$, багтаасан тойргийн радиус ${R}$. $a\\cos B + b\\cos A$ илэрхийллийн яг утгыг олоорой.", f"In the triangle $ABC$ in the figure $\\angle C = {g}^\\circ$, and the radius of the circumscribed circle is ${R}$. Find the exact value of the expression $a\\cos B + b\\cos A$.",
             n(x), [(n(cl(x / 2)), "two-r"), (n(2 * R), "test-it", ("Энэ нь зөвхөн диаметр. $C$ өнцгийн синус дутуу байна.", "That is only the diameter. The sine of angle $C$ is missing.")), ((n(cl(2 * R * abs(cs(g)))), "special", ("$C$ өнцгийн синусын оронд косинусыг авчээ.", "The cosine of angle $C$ was used in place of the sine.")) if g == 30 else (n(R), "two-r", ("Энэ нь зөвхөн радиус.", "That is only the radius.")))],
             (f"$HB = a\\cos B$, $AH = b\\cos A$ тул нийлбэр нь $AB$ талтай тэнцүү. $AB = 2 \\cdot {R} \\cdot {sd(g)} = {L(x)}$.", f"$HB = a\\cos B$ and $AH = b\\cos A$, so the sum is the side $AB$. $AB = 2 \\cdot {R} \\cdot {sd(g)} = {L(x)}$."),
             ("Зурагт урт нь $a\\cos B$ байх хэрчмийг олоорой.", "Find the segment in the figure whose length is $a\\cos B$."), [z(f"2*{R}*{si(al)}*{co(be)}+2*{R}*{si(be)}*{co(al)}", x)], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Азимут ба газрын хэмжилт", "Bearings and surveying"),
         ("Зураг зураад, гурвалжны өнцгүүдийг олоорой. Дараа нь теоремоо хэрэглэнэ.", "Draw the picture and find the angles of the triangle. Then use a law."),
         ("Азимут, харах өнцгөөс гурвалжин байгуулж, шууд хэмжих боломжгүй зайг олох.", "Build a triangle from bearings and sight lines and find a distance that cannot be measured directly."),
         ("Азимут нь хойд зүгээс цагийн зүүний дагуу хэмжсэн өнцөг, гурван оронтой бичнэ. Хойд зүг рүү татсан шугамууд параллель.", "A bearing is measured clockwise from north and written with three digits. Lines pointing north are parallel."))


@G.kind("stripped-drill", 2, [(50, 110), (70, 145), (40, 340)])
def _(u, v):
    bk = u + 180
    g = min(abs(bk - v), 360 - abs(bk - v))

    def make(N):
        P0 = {"A": (0, 0), "B": bear((0, 0), 6, u)}
        P0["C"] = bear(P0["B"], 5, v)
        ok(an(P0["B"], P0["A"], P0["C"]), g)
        o = []
        for q in "AB":
            P0[f"N{q}"], P0[f"t{q}"] = (P0[q][0], P0[q][1] + 2.6), (P0[q][0], P0[q][1] + 3.2)
            o += [seg(q, f"N{q}", dashed=True), note(f"t{q}", N)]
        o += [seg("A", "B"), seg("B", "C"), ang("A", "NA", "B", f"{u}°")] + ([ang("B", "NB", "C", f"{v}°")] if v < 180 else [])
        return geo_fig(P0, o, show="ABC", height=210)
    tu = v if v < 180 else 360 - v
    wr = [(g_(180 - g), "swapped", ("Энэ нь замын эргэсэн өнцөг. Гурвалжны өнцөг түүнийг $180^\\circ$ болтол гүйцээнэ.", "That is the angle of the turn. The angle of the triangle completes it to $180^\\circ$.")),
          (g_(tu), "swapped", ("Энэ өнцгийг хойд зүгээс хэмжсэн, $BA$ хэрчмээс биш.", "That angle is measured from north, not from the segment $BA$.")),
          (g_(180 - u), "swapped", ("Энэ нь $B$ цэг дээр $BA$ хэрчим ба хойд зүгийн хоорондох өнцөг.", "That is the angle at $B$ between the segment $BA$ and north."))]
    return P(f"{AZ[0]} Зурагт аялагч $A$-аас $B$ хүртэл ${three(u)}^\\circ$ азимутаар, дараа нь $B$-ээс $C$ хүртэл ${three(v)}^\\circ$ азимутаар явсан замыг үзүүлэв. $\\angle ABC$ хэдэн градус вэ?", f"{AZ[1]} The figure shows the path of a hiker who walks from $A$ to $B$ on a bearing of ${three(u)}^\\circ$ and then from $B$ to $C$ on a bearing of ${three(v)}^\\circ$. How many degrees is $\\angle ABC$?",
             g_(g), wr, (f"$B$-ээс $A$ руу харах азимут ${u}^\\circ + 180^\\circ = {bk}^\\circ$. $\\angle ABC = {max(bk,v)}^\\circ - {min(bk,v)}^\\circ = {g}^\\circ$.", f"The bearing of $A$ from $B$ is ${u}^\\circ + 180^\\circ = {bk}^\\circ$. $\\angle ABC = {max(bk,v)}^\\circ - {min(bk,v)}^\\circ = {g}^\\circ$."),
             ("$B$ цэгээс $A$ цэг ямар азимутад байгааг олоорой.", "Find the bearing of $A$ from $B$."), [f"Eq(Abs({u}+180-{v}), {g})"], fig=both(make))


@G.kind("modelling", 2, [(30, 75, 10), (45, 105, 6), (60, 105, 12)])
def _(u, v, s):
    w = v - u
    x, y = cl(s * sn(u) / sn(w)), cl(s * sn(v) / sn(w))

    def make(N):
        P0 = {"A": (0, 0), "B": (0, s), "L": bear((0, s), float(x), v), "NB": (0, s * 1.4), "tB": (0, s * 1.5)}
        ok(dist(P0["A"], P0["L"]), y), ok(an(P0["L"], P0["A"], P0["B"]), w)
        return geo_fig(P0, [seg("A", "B", str(s)), seg("B", "NB", dashed=True), note("tB", N), seg("A", "L"), seg("B", "L", "x"), ang("A", "B", "L", f"{u}°"), ang("B", "NB", "L", f"{v}°")], show="ABL", height=220)
    return P(f"{AZ[0]} Хөлөг яг хойд зүг рүү $A$-аас $B$ хүртэл ${s}$ км явав. $L$ гэрэлт цамхаг $A$-аас ${three(u)}^\\circ$, $B$-ээс ${three(v)}^\\circ$ азимутад харагдана. $B$-ээс цамхаг хүртэлх зайн яг утгыг километрээр олоорой.", f"{AZ[1]} A ship sails ${s}$ km due north from $A$ to $B$. The lighthouse $L$ is seen on a bearing of ${three(u)}^\\circ$ from $A$ and ${three(v)}^\\circ$ from $B$. Find the exact distance from $B$ to the lighthouse, in kilometers.",
             n(x), [(n(y), "not-asked", ("Энэ нь $A$-аас цамхаг хүртэлх зай.", "That is the distance from $A$ to the lighthouse.")), (n(cl(s * sn(u) / sn(v))), "swapped", (f"${s}$ км урт $AB$ талын эсрэг $L$ өнцөг оршино. Энд $B$ өнцгийг авчээ.", f"The side $AB$ of ${s}$ km is opposite the angle $L$. Here the angle at $B$ was used.")), (n(cl(s * sn(w) / sn(u))), "arith", ("Пропорц урвуу байна.", "The proportion is upside down.")), (n(cl(s * sn(u))), "arith", ("$L$ өнцгийн синуст хуваагаагүй байна.", "The division by the sine of angle $L$ is missing."))],
             same(f"$\\angle B = 180^\\circ - {v}^\\circ = {180-v}^\\circ$, $\\angle L = 180^\\circ - {u}^\\circ - {180-v}^\\circ = {w}^\\circ$. $BL = \\frac{{{s}{sd(u)}}}{{{sd(w)}}} = {L(x)}$."),
             ("$ABL$ гурвалжны $L$ өнцгийг эхэлж олоорой.", "First find the angle $L$ of triangle $ABL$."), [z(f"{s}*{si(u)}/{si(w)}", x)], fig=both(make))


@G.kind("modelling", 3, [(45, 75, 60), (30, 105, 40), (60, 75, 80)])
def _(al, be, c):
    ga = 180 - al - be
    t = cl(c * sn(be) / sn(ga))
    h = cl(t * sn(al))
    P0 = {"A": (0, 0), "B": (c, 0), "T": pol((0, 0), float(t), al)}
    ok(an(P0["B"], P0["A"], P0["T"]), be)
    x0, x1 = -0.25 * c, max(c * 1.25, P0["T"][0] + 0.2 * c)
    P0 |= {"p": (x0, 0), "q": (x1, 0), "r": (x0, float(h)), "s": (x1, float(h))}
    fig = geo_fig(P0, [seg("p", "A"), seg("A", "B", str(c)), seg("B", "q"), seg("r", "T"), seg("T", "s"), seg("A", "T"), seg("B", "T"), ang("A", "B", "T", f"{al}°"), ang("B", "A", "T", f"{be}°")], show="ABT", height=210)
    return P(f"Голын хоёр эрэг параллель. Нэг эргийн $A$, $B$ цэгээс нөгөө эргийн захад ургасан $T$ модыг харж, зурагт үзүүлсэн өнцгүүдийг хэмжив. $AB = {c}$ м. Голын өргөний яг утгыг метрээр олоорой.", f"The two banks of a river are parallel. From the points $A$ and $B$ on one bank, a tree $T$ on the edge of the other bank was sighted and the angles in the figure were measured. $AB = {c}$ m. Find the exact width of the river, in meters.",
             n(h), [(n(t), "not-asked", ("Энэ нь $AT$ зай. Өргөнийг эрэгт перпендикуляр хэмжинэ.", "That is the distance $AT$. The width is measured perpendicular to the bank.")), (n(cl(c * sn(al) / sn(ga))), "not-asked", ("Энэ нь $BT$ зай. Өргөнийг эрэгт перпендикуляр хэмжинэ.", "That is the distance $BT$. The width is measured perpendicular to the bank.")), (n(cl(c * sn(al))), "arith", (f"${c}$ м нь $AT$ биш, $AB$.", f"${c}$ m is $AB$, not $AT$."))],
             (f"$\\angle T = {ga}^\\circ$, $AT = \\frac{{{c}{sd(be)}}}{{{sd(ga)}}} = {L(t)}$ м. Өргөн нь $AT \\cdot {sd(al)} = {L(h)}$ м.", f"$\\angle T = {ga}^\\circ$ and $AT = \\frac{{{c}{sd(be)}}}{{{sd(ga)}}} = {L(t)}$ m. The width is $AT \\cdot {sd(al)} = {L(h)}$ m."),
             ("$AT$ зайг синусын теоремоор олоод, $T$ цэгээс $AB$ шулуунд өндөр буулгаарай.", "Find $AT$ with the law of sines, then drop a height from $T$ to the line $AB$."), [z(f"{c}*{si(be)}*{si(al)}/{si(ga)}", h)], fig=fig)


@G.kind("modelling", 3, [(10, 16, 20, 80, 35, 14), (6, 10, 100, 220, 42, 14), (16, 30, 350, 50, 39, 26)])
def _(p, q, u, v, d0, k):
    df = abs(u - v)
    g = min(df, 360 - df)
    ok(math.sqrt(p * p + q * q - 2 * p * q * float(cs(g))), k)
    t = Q(d0, k)
    T = lambda y: (f"${y}$ цаг", f"${y}$ hours")
    wr = [(T(L(Q(d0, p + q))), "test-it", ("Хөлгүүд эсрэг зүгт яваагүй. Хурдуудыг шууд нэмж болохгүй.", "The ships do not sail in opposite directions. The speeds cannot simply be added.")),
          (T(L(Q(d0, q - p))), "test-it", ("Хөлгүүд нэг зүгт яваагүй. Хурдуудыг шууд хасаж болохгүй.", "The ships do not sail in the same direction. The speeds cannot simply be subtracted.")),
          (T(L(Q(d0, k * k))), "no-root", ("Зайн квадратаас язгуур аваагүй байна.", "The root of the square of the distance was not taken."))]
    e1 = f"${max(u,v)}^\\circ - {min(u,v)}^\\circ = {df}^\\circ$."
    ex = (f"Азимутуудын ялгавар: {e1} Замуудын хоорондох өнцөг: $360^\\circ - {df}^\\circ = {g}^\\circ$.", f"The difference of the bearings: {e1} The angle between the paths: $360^\\circ - {df}^\\circ = {g}^\\circ$.") if df > 180 else (f"Замуудын хоорондох өнцөг: {e1}", f"The angle between the paths: {e1}")
    return P(f"{AZ[0]} Хоёр хөлөг нэг боомтоос зэрэг хөдлөв. Нэг нь ${three(u)}^\\circ$ азимутаар ${p}$ км/ц, нөгөө нь ${three(v)}^\\circ$ азимутаар ${q}$ км/ц хурдтай шулуун явна. Хэдэн цагийн дараа тэдгээрийн хоорондох зай ${d0}$ км болох вэ? Бүхэл тоо эсвэл аравтын бутархайгаар бичээрэй.", f"{AZ[1]} Two ships leave the same port at the same time and sail in straight lines. One sails on a bearing of ${three(u)}^\\circ$ at ${p}$ km/h and the other on a bearing of ${three(v)}^\\circ$ at ${q}$ km/h. After how many hours are they ${d0}$ km apart? Write a whole number or a decimal.",
             T(f"{float(t):g}"), wr, (f"{ex[0]} $t$ цагийн дараах зай $\\sqrt{{({p}t)^2 + ({q}t)^2 - 2 \\cdot {p}t \\cdot {q}t{cd(g)}}} = {k}t$. ${k}t = {d0}$, $t = {float(t):g}$.", f"{ex[1]} After $t$ hours the distance is $\\sqrt{{({p}t)^2 + ({q}t)^2 - 2 \\cdot {p}t \\cdot {q}t{cd(g)}}} = {k}t$. ${k}t = {d0}$, so $t = {float(t):g}$."),
             ("$t$ цагийн дараах гурвалжны хоёр талыг $t$-ээр илэрхийлээрэй.", "Write two sides of the triangle after $t$ hours in terms of $t$."), [f"Eq(simplify(sqrt({p}**2+{q}**2-2*{p}*{q}*{co(g)}))*Rational({t.p},{t.q}), {d0})"])


@G.kind("modelling", 3, [(15, 45, 40), (15, 60, 30), (30, 45, 20)])
def _(w, e, d0):
    u, tp = e - w, 90 - e
    h = cl(d0 * sn(u) / sn(tp))
    F0 = pol((0, 0), d0, w)
    P0 = {"A": (0, 0), "F": F0, "T": (F0[0], F0[1] + float(h)), "x": (F0[0], 0)}
    ok(an(P0["A"], P0["x"], P0["T"]), e), ok(an(P0["T"], P0["A"], P0["F"]), tp)
    fig = geo_fig(P0, [seg("A", "F", str(d0)), seg("F", "T", "h", color="accent"), seg("A", "T", dashed=True), seg("A", "x", dashed=True), seg("F", "x", dashed=True)], show="AFT", height=230 if w < 30 else 180)
    return P(f"Толгойн энгэр хэвтээ хавтгайтай ${w}^\\circ$ өнцөг үүсгэнэ. Энгэр дээр босоо $FT$ антенн бий. Антенны $F$ сууриас энгэрийн дагуу ${d0}$ м доор орших $A$ цэгээс $T$ оройг хэвтээ шугамаас дээш ${e}^\\circ$ өнцгөөр харна. Антенны өндрийн яг утгыг метрээр олоорой.", f"A hillside makes an angle of ${w}^\\circ$ with the horizontal. A vertical antenna $FT$ stands on it. From a point $A$ that is ${d0}$ m down the slope from the foot $F$, the angle of elevation of the top $T$ above the horizontal is ${e}^\\circ$. Find the exact height of the antenna, in meters.",
             n(h), [(n(cl(d0 * sn(tp) / sn(u))), "arith", ("Пропорц урвуу байна.", "The proportion is upside down.")), (n(cl(d0 * sn(e) / sn(tp))), "swapped", (f"$FT$-ийн эсрэг орших $\\angle FAT$ нь ${e}^\\circ$ биш. Энгэрийн өнцгийг хасна.", f"The angle $\\angle FAT$ opposite $FT$ is not ${e}^\\circ$. Subtract the angle of the slope.")), (n(cl(d0 * sn(u))), "right-angle", ("$FT$ нь $AT$ хэрчимд перпендикуляр биш.", "$FT$ is not perpendicular to $AT$.")), (n(d0), "test-it", ("$AFT$ гурвалжны $A$ ба $T$ өнцөг тэнцүү биш тул $FT$ ба $AF$ тэнцүү биш.", "The angles $A$ and $T$ of triangle $AFT$ are not equal, so $FT$ and $AF$ are not equal."))],
             (f"$\\angle FAT = {e}^\\circ - {w}^\\circ = {u}^\\circ$. $FT$ босоо тул $\\angle FTA = 90^\\circ - {e}^\\circ = {tp}^\\circ$. $FT = \\frac{{{d0}{sd(u)}}}{{{sd(tp)}}} = {L(h)}$ м.", f"$\\angle FAT = {e}^\\circ - {w}^\\circ = {u}^\\circ$. Since $FT$ is vertical, $\\angle FTA = 90^\\circ - {e}^\\circ = {tp}^\\circ$. $FT = \\frac{{{d0}{sd(u)}}}{{{sd(tp)}}} = {L(h)}$ m."),
             ("$AFT$ гурвалжны $A$ ба $T$ өнцгийг олоорой.", "Find the angles $A$ and $T$ of triangle $AFT$."), [z(f"{d0}*{si(u)}/{si(tp)}", h)], fig=fig)


@G.kind("modelling", 3, [(75, 30, 60, 120, 40), (90, 30, 30, 120, 30), (60, 30, 60, 90, 60)])
def _(a1, a2, b1, b2, c):
    AC, AD = cl(c * sn(b1) / sn(180 - a1 - b1)), cl(c * sn(b2) / sn(180 - a2 - b2))
    w = a1 - a2
    x = closed(AC, AD, w)
    P0 = {"A": (0, 0), "B": (c, 0), "C": pol((0, 0), float(AC), a1), "D": pol((0, 0), float(AD), a2)}
    ok(an(P0["B"], P0["A"], P0["C"]), b1), ok(an(P0["B"], P0["A"], P0["D"]), b2), ok(dist(P0["C"], P0["D"]), x)
    fig = geo_fig(P0, [seg("A", "B", str(c)), seg("A", "C"), seg("A", "D"), seg("B", "C"), seg("B", "D"), seg("C", "D", "x", dashed=True, color="accent")], show="ABCD", height=210)
    t = [f"$\\angle {k} = {v}^\\circ$" for k, v in zip(("CAB", "DAB", "CBA", "DBA"), (a1, a2, b1, b2))]
    s2, k2, x2 = cl(AC ** 2 + AD ** 2), cl(2 * AC * AD * cs(w)), cl(x * x)
    return P(f"Зургийн $C$, $D$ цэг нуурын нөгөө эрэгт байгаа тул тэдгээрийн хоорондох зайг шууд хэмжих боломжгүй. $AB = {c}$ м хэрчмийн хоёр үзүүрээс өнцгүүдийг хэмжив: {', '.join(t)}. $CD$ зайн яг утгыг метрээр олоорой.", f"The points $C$ and $D$ in the figure are on the far side of a lake, so the distance between them cannot be measured directly. The angles were measured from the ends of the segment $AB = {c}$ m: {', '.join(t)}. Find the exact distance $CD$, in meters.",
             n(x), [(n(AD), "not-asked", ("Энэ нь $AD$ зай.", "That is the distance $AD$.")), (n(closed(AC, AD, 180 - w)), "sign"), (n(cl(sp.sqrt(s2))), "right-angle", (f"$\\angle CAD$ нь $90^\\circ$ биш, ${w}^\\circ$.", f"$\\angle CAD$ is not $90^\\circ$. It is ${w}^\\circ$.")), (n(x2), "no-root")],
             (f"$ABC$ гурвалжнаас $AC = \\frac{{{c}{sd(b1)}}}{{{sd(180-a1-b1)}}} = {L(AC)}$. $ABD$ гурвалжнаас $AD = \\frac{{{c}{sd(b2)}}}{{{sd(180-a2-b2)}}} = {L(AD)}$. $\\angle CAD = {w}^\\circ$, $CD^2 = {L(cl(AC**2))} + {L(cl(AD**2))} - {L(k2)} = {L(x2)}$, $CD = {L(x)}$ м.", f"From triangle $ABC$, $AC = \\frac{{{c}{sd(b1)}}}{{{sd(180-a1-b1)}}} = {L(AC)}$. From triangle $ABD$, $AD = \\frac{{{c}{sd(b2)}}}{{{sd(180-a2-b2)}}} = {L(AD)}$. $\\angle CAD = {w}^\\circ$ and $CD^2 = {L(cl(AC**2))} + {L(cl(AD**2))} - {L(k2)} = {L(x2)}$, so $CD = {L(x)}$ m."),
             ("$AC$, $AD$ хоёрыг тус тусад нь олоод $ACD$ гурвалжин руу шилжээрэй.", "Find $AC$ and $AD$ separately, then move to triangle $ACD$."), [z(f"sqrt(({AC})**2+({AD})**2-2*({AC})*({AD})*{co(w)})", x), z(f"{c}*{si(b1)}/{si(a1+b1)}", AC), z(f"{c}*{si(b2)}/{si(a2+b2)}", AD)], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Дүрсийг гурвалжинд хуваах", "Cutting a shape into triangles"),
         ("Диагональ эсвэл өндөр татаад, нийтлэг тал ба нийтлэг өнцгийг хайгаарай.", "Draw a diagonal or a height and look for a shared side or a shared angle."),
         ("Олон өнцөгтийг гурвалжинд хувааж, хоёр теорем ба талбайн томьёог дараалан хэрэглэх.", "Cut a polygon into triangles and use the two laws and the area formula one after the other."),
         ("Нэг гурвалжнаас олсон талыг дараагийн гурвалжинд ашиглана.", "A side found in one triangle is used in the next."))


@H.kind("figure", 2, [(12, 4, None), (8, 6, None), (5, 10, "0.95")])
def _(k, R, dc):
    w = 360 // k
    s = Q(dc) if dc else sn(w)
    S = cl(k * R * R * s / 2)
    P0 = {"O": (0, 0), **{f"p{i}": pol((0, 0), R, 90 + w * i) for i in range(k)}}
    fig = geo_fig(P0, [seg(f"p{i}", f"p{(i+1)%k}") for i in range(k)] + [seg("O", "p0", str(R)), seg("O", "p1")], show="O", height=200)
    gv = (f" ${sd(w)} \\approx {dc}$ гэж аваарай.", f" Take ${sd(w)} \\approx {dc}$.") if dc else ("", "")
    T = (lambda v: f"{float(v):g}") if dc else L
    ck = [z(f"{k}*{R}**2*({s})/2", S), f"Eq(Rational(360,{k}), {w})"] + ([f"Abs(N(sin(2*pi/5))-{dc}) < 0.005"] if dc else [z(s, f"sin(2*pi/{k})")])
    return P(f"Зургийн зөв олон өнцөгт ${k}$ талтай, төв нь $O$, төвөөс орой хүртэлх зай ${R}$. {'Талбайг нь' if dc else 'Талбайн яг утгыг'} олоорой.{gv[0]}", f"The regular polygon in the figure has ${k}$ sides and center $O$, and its vertices are ${R}$ from the center. Find its {'' if dc else 'exact '}area.{gv[1]}",
             f"${T(S)}$", [(f"${T(cl(S / k))}$", "not-asked", ("Энэ нь нэг гурвалжны талбай.", "That is the area of one triangle.")), (f"${T(2 * S)}$", "forgot-half"), (f"${T(Q(k * R * R, 2))}$", "no-sine"), (f"${T(cl(S / 2))}$", "half-twice")],
             (f"Радиусууд олон өнцөгтийг ${k}$ тэнцүү гурвалжинд хуваана. Төв дээрх өнцөг $360^\\circ : {k} = {w}^\\circ$. $S = {k} \\cdot \\frac{{1}}{{2}} \\cdot {R} \\cdot {R} \\cdot {dc or L(s)} = {T(S)}$.", f"The radii cut the polygon into ${k}$ equal triangles. The angle at the center is $360^\\circ : {k} = {w}^\\circ$. $S = {k} \\cdot \\frac{{1}}{{2}} \\cdot {R} \\cdot {R} \\cdot {dc or L(s)} = {T(S)}$."),
             ("Төвийг оройнуудтай холбоорой. Нэг гурвалжны төв дээрх өнцөг хэд вэ?", "Join the center to the vertices. What is the angle of one triangle at the center?"), ck, fig=fig)


@H.kind("modelling", 2, [(8, 3, 7, 5, 3), (8, 15, 13, 7, 8), (3, 8, 7, 5, 8)])
def _(a, b, d0, c, e):
    def area(x, y):
        k = Q(x * x + y * y - d0 * d0, 2 * x * y)
        g = {Q(1, 2): 60, Q(-1, 2): 120}[k]
        return cl(x * y * sn(g) / 2), k, g
    (S1, k1, g1), (S2, k2, g2) = area(a, b), area(c, e)
    S = cl(S1 + S2)
    P0 = {"A": (0, 0), "C": (d0, 0)}
    P0["B"], P0["D"] = third(P0["A"], P0["C"], a, b), third(P0["A"], P0["C"], e, c, up=False)
    assert all(an(P0[v], P0["B"], P0["A" if v == "C" else "C"]) + an(P0[v], P0["D"], P0["A" if v == "C" else "C"]) < 170 for v in "AC")
    fig = geo_fig(P0, [seg("A", "B", str(a)), seg("B", "C", str(b)), seg("C", "D", str(c)), seg("D", "A", str(e)), seg("A", "C", str(d0), dashed=True)], show="ABCD", height=220)
    return P("Зурагт дөрвөн өнцөгт цэцгийн мандлын талууд ба $AC$ диагоналийн уртыг метрээр өгөв. Өнцөг хэмжээгүй. Мандлын талбайн яг утгыг квадрат метрээр олоорой.", "The figure gives the sides of a four-sided flower bed and its diagonal $AC$ in meters. No angle was measured. Find the exact area of the bed, in square meters.",
             n(S), [(n(S1), "one-ratio", ("Энэ нь зөвхөн $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$ only.")), (n(S2), "one-ratio", ("Энэ нь зөвхөн $ACD$ гурвалжны талбай.", "That is the area of triangle $ACD$ only.")), (n(cl(2 * S)), "forgot-half"), (n(Q(a * b + c * e, 2)), "right-angle", ("$B$ ба $D$ өнцөг $90^\\circ$ биш.", "The angles $B$ and $D$ are not $90^\\circ$."))],
             same(f"$\\cos B = \\frac{{{a*a} + {b*b} - {d0*d0}}}{{{2*a*b}}} = {L(k1)}$, $\\angle B = {g1}^\\circ$. $\\cos D = \\frac{{{c*c} + {e*e} - {d0*d0}}}{{{2*c*e}}} = {L(k2)}$, $\\angle D = {g2}^\\circ$. $S = {L(S1)} + {L(S2)} = {L(S)}$."),
             ("Диагоналийн эсрэг орших хоёр өнцгийг косинусын теоремоор олоорой.", "Find the two angles opposite the diagonal with the law of cosines."), [z(f"{a}*{b}*{si(g1)}/2+{c}*{e}*{si(g2)}/2", S), z(f"{a}**2+{b}**2-2*{a}*{b}*{co(g1)}", d0 * d0), z(f"{c}**2+{e}**2-2*{c}*{e}*{co(g2)}", d0 * d0)], fig=fig)


@H.kind("multi-step", 3, [(5, 8, 60), (3, 5, 120), (3 * r2, 7, 45)])
def _(a, b, g):
    a = sp.sympify(a)
    c = closed(a, b, g)
    h, S = cl(a * b * sn(g) / c), cl(a * b * sn(g) / 2)
    P0 = {"A": (0, 0), "B": (float(c), 0)}
    P0["C"] = third(P0["A"], P0["B"], b, float(a))
    ok(an(P0["C"], P0["A"], P0["B"]), g), ok(P0["C"][1], h)
    P0["H"] = (P0["C"][0], 0)
    fig = geo_fig(P0, [seg("A", "H"), seg("H", "B"), seg("B", "C", tx(a)), seg("C", "A", str(b)), seg("C", "H", dashed=True), ang("H", "C", "A", right=True)], show="ABCH", height=190)
    return P(f"Зургийн $ABC$ гурвалжинд $\\angle ACB = {g}^\\circ$. $CH$ өндрийн яг уртыг олоорой.", f"In the triangle $ABC$ in the figure $\\angle ACB = {g}^\\circ$. Find the exact length of the height $CH$.",
             n(h), [(n(cl(h / 2)), "forgot-half", ("$S = \\frac{1}{2}AB \\cdot CH$ тул $CH$ нь $2S$ ба $AB$ хоёрын ногдвор.", "$S = \\frac{1}{2}AB \\cdot CH$, so $CH$ is the quotient of $2S$ and $AB$.")), (n(c), "not-asked", ("Энэ нь $AB$ тал.", "That is the side $AB$.")), (n(S), "not-asked", ("Энэ нь гурвалжны талбай.", "That is the area of the triangle."))],
             (f"$AB^2 = {L(cl(a*a))} + {b*b} - 2 \\cdot {L(a)} \\cdot {b}{cd(g)} = {L(cl(c*c))}$, $AB = {L(c)}$. Талбай $\\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {b}{sd(g)} = \\frac{{1}}{{2}} \\cdot {L(c)} \\cdot CH$ тул $CH = {L(h)}$.", f"$AB^2 = {L(cl(a*a))} + {b*b} - 2 \\cdot {L(a)} \\cdot {b}{cd(g)} = {L(cl(c*c))}$, so $AB = {L(c)}$. The area is $\\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {b}{sd(g)} = \\frac{{1}}{{2}} \\cdot {L(c)} \\cdot CH$, so $CH = {L(h)}$."),
             ("$AB$ талыг олоод, талбайг хоёр янзаар бичээрэй.", "Find the side $AB$, then write the area in two ways."), [z(f"({a})*{b}*{si(g)}/sqrt(({a})**2+{b}**2-2*({a})*{b}*{co(g)})", h)], fig=fig)


@H.kind("multi-step", 3, [(3, 5, 30, 7), (5, 16, 30, 19), (7, 8 * r2, 45, 17)])
def _(a, b, g, x):
    b = sp.sympify(b)
    P0 = {"C": (0, 0), "A": (float(b), 0), "B": pol((0, 0), a, g), "D": (0, -float(b)), "E": (float(b), -float(b))}
    ok(dist(P0["B"], P0["D"]), x), ok(an(P0["C"], P0["B"], P0["D"]), 90 + g)
    fig = geo_fig(P0, [seg("C", "A"), seg("A", "B"), seg("B", "C", str(a)), seg("C", "D"), seg("D", "E"), seg("E", "A", tx(b)), seg("B", "D", color="accent"), ang("C", "A", "B")], show="ABCDE", height=230)
    s0, k = cl(a * a + b * b), cl(2 * a * b * sn(g))
    return P(f"Зурагт $ABC$ гурвалжны $\\angle C = {g}^\\circ$. $AC$ тал дээр гадагш нь $CAED$ квадрат байгуулжээ. $BD$-ийн уртыг олоорой.", f"In the figure triangle $ABC$ has $\\angle C = {g}^\\circ$, and the square $CAED$ is drawn outwards on its side $AC$. Find the length of $BD$.",
             n(x), [(n(x * x), "no-root"), (n(sp.sqrt(s0)), "right-angle", ("$\\angle BCD$ нь $90^\\circ$ биш. Гурвалжны $C$ өнцгийг нэмнэ.", "$\\angle BCD$ is not $90^\\circ$. Add the angle $C$ of the triangle.")), (n(sp.sqrt(cl(s0 - k))), "sign", (f"${cd(90+g)}$ сөрөг тул гишүүн нь нэмэгдэнэ.", f"${cd(90+g)}$ is negative, so its term is added.")), (n(cl(a + b)), "test-it", ("$B$, $C$, $D$ цэгүүд нэг шулуун дээр оршихгүй.", "The points $B$, $C$, $D$ are not on one line."))],
             same(f"$CD = CA = {L(b)}$, $\\angle BCD = {g}^\\circ + 90^\\circ = {90+g}^\\circ$. $BD^2 = {a*a} + {L(cl(b*b))} - 2 \\cdot {a} \\cdot {L(b)}{cd(90+g)} = {L(s0)} + {L(k)} = {x*x}$, $BD = {x}$."),
             ("$BCD$ гурвалжны $C$ орой дээрх өнцөг хэдэн градус вэ?", "How many degrees is the angle at $C$ in triangle $BCD$?"), [z(f"{a}**2+({b})**2-2*{a}*({b})*{co(90+g)}", x * x)], fig=fig)


@H.kind("reverse", 3, [(16, 10, 6, 120, 14), (21, 16, 5, 120, 19), (8, 15, 7, 60, 13)])
def _(a, b, c, D0, e):
    e_ = 1 if D0 == 120 else -1
    rs = [t for t in range(-60, 60) if t * t + e_ * t * c + c * c == e * e]
    assert len(rs) == 2 and rs[0] < 0 < rs[1] and a * a + b * b - a * b == e * e
    neg, y = rs
    P0 = {"A": (0, 0), "C": (e, 0)}
    P0["B"], P0["D"] = third(P0["A"], P0["C"], a, b), third(P0["A"], P0["C"], y, c, up=False)
    assert all(an(P0[v], P0["B"], P0["A" if v == "C" else "C"]) + an(P0[v], P0["D"], P0["A" if v == "C" else "C"]) < 170 for v in "AC")
    ok(an(P0["B"], P0["A"], P0["C"]), 60), ok(an(P0["D"], P0["A"], P0["C"]), D0)
    fig = geo_fig(P0, [seg("A", "B", str(a)), seg("B", "C", str(b)), seg("C", "D", str(c)), seg("D", "A", "x"), ang("B", "A", "C", "60°"), ang("D", "A", "C", f"{D0}°")], show="ABCD", height=220)
    q = f"x^2 {'+' if e_ > 0 else '-'} {c}x + {c*c} = {e*e}"
    return P("Зургийн дөрвөн өнцөгтийн $x$ талыг олоорой.", "Find the side $x$ of the quadrilateral in the figure.",
             n(y), [(n(e), "not-asked", ("Энэ нь $AC$ диагональ.", "That is the diagonal $AC$.")), (n(neg), "test-it", ("Тэгшитгэлийн энэ шийд сөрөг. Урт сөрөг байж болохгүй.", "This root of the equation is negative. A length cannot be negative.")), (n(sp.sqrt(e * e - c * c)), "right-angle", ("$D$ өнцөг $90^\\circ$ биш.", "Angle $D$ is not $90^\\circ$."))],
             (f"$ABC$ гурвалжнаас $AC^2 = {a*a} + {b*b} - {a*b} = {e*e}$, $AC = {e}$. $ACD$ гурвалжнаас ${q}$. Эерэг шийд нь $x = {y}$.", f"From triangle $ABC$, $AC^2 = {a*a} + {b*b} - {a*b} = {e*e}$ and $AC = {e}$. From triangle $ACD$, ${q}$. The positive root is $x = {y}$."),
             ("$AC$ диагональ хоёр гурвалжны нийтлэг тал.", "The diagonal $AC$ is a side of both triangles."), [f"Eq(simplify({y}**2+{c}**2-2*{y}*{c}*{co(D0)}), {e}**2)", f"Eq(simplify({a}**2+{b}**2-2*{a}*{b}*{co(60)}), {e}**2)"], fig=fig)


@H.kind("multi-step", 3, [(5, 8, 5, 3, 7, 60), (24, 15, 9, 15, 21, 60), (3 * r2, 7, 3 * r2, 1, 5, 45)])
def _(a, b, c, e, x, g):
    a, c = sp.sympify(a), sp.sympify(c)
    ok(closed(a, b, g), x), ok(closed(c, e, 180 - g), x)
    P0 = {"A": (0, 0), "C": (x, 0)}
    P0["B"], P0["D"] = third(P0["A"], P0["C"], float(a), b), third(P0["A"], P0["C"], e, float(c), up=False)
    o = circum([P0["A"], P0["B"], P0["C"]])
    ok(dist(o, P0["D"]), dist(o, P0["A"]))
    fig = ringed(P0, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", dashed=True)], [(o, dist(o, P0["A"]))], "ABCD", 240)
    k, M, N, ms, ns = cl(cs(g)), cl(a * a + b * b), cl(c * c + e * e), cl(2 * a * b), cl(2 * c * e)
    return P(f"Зурагт $ABCD$ дөрвөн өнцөгт тойрогт багтсан. $AB = {L(a)}$, $BC = {b}$, $CD = {L(c)}$, $DA = {e}$. $AC$ диагоналийг олоорой.", f"In the figure the quadrilateral $ABCD$ is inscribed in a circle. $AB = {L(a)}$, $BC = {b}$, $CD = {L(c)}$ and $DA = {e}$. Find the diagonal $AC$.",
             n(x), [(n(x * x), "no-root"), (n(sp.sqrt(M)), "right-angle", ("$B$ өнцөг $90^\\circ$ биш.", "Angle $B$ is not $90^\\circ$.")), (n(sp.sqrt(N)), "right-angle", ("$D$ өнцөг $90^\\circ$ биш.", "Angle $D$ is not $90^\\circ$."))],
             (f"$\\angle D = 180^\\circ - \\angle B$ тул $\\cos D = -\\cos B$. $AC^2 = {L(M)} - {L(ms)}\\cos B$ ба $AC^2 = {L(N)} + {L(ns)}\\cos B$. Эндээс $\\cos B = {L(k)}$, $AC^2 = {x*x}$, $AC = {x}$.", f"$\\angle D = 180^\\circ - \\angle B$, so $\\cos D = -\\cos B$. $AC^2 = {L(M)} - {L(ms)}\\cos B$ and $AC^2 = {L(N)} + {L(ns)}\\cos B$. So $\\cos B = {L(k)}$, $AC^2 = {x*x}$ and $AC = {x}$."),
             ("Тойрогт багтсан дөрвөн өнцөгтийн эсрэг өнцгүүдийн нийлбэр $180^\\circ$.", "Opposite angles of a quadrilateral inscribed in a circle add up to $180^\\circ$."), [z(f"(({M})-({N}))/(({ms})+({ns}))", k), z(f"({M})-({ms})*({k})", x * x)], fig=fig)


# ---------------------------------------------------------------- Challenge
CH = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Илүү хүнд бодлогууд. Юуг мэдвэл хангалттай болохыг эхэлж бодоорой.", "Harder problems. First think about what it would be enough to know."),
          ("Хоёр теорем, талбай, өнцгийн нийлбэрийн томьёог хослуулах.", "Combine the two laws, areas and the formula for the sine of a sum."),
          ("Талбайг хоёр янзаар бичих, эсвэл талуудыг синусаар солих нь тус болдог.", "It often helps to write an area in two ways or to replace sides by sines."))


@CH.kind("figure", 4, [(1, 5), (2, 2), (3, 4)])
def _(k, S):
    y = S * k * (k + 1)
    x = S + 3 * y
    A0, B0, C0 = (0, 0), (4, 0), (1.2, 3)
    ex = lambda p, q: (q[0] + k * (q[0] - p[0]), q[1] + k * (q[1] - p[1]))
    P0 = {"A": A0, "B": B0, "C": C0, "K": ex(A0, B0), "L": ex(B0, C0), "M": ex(C0, A0)}
    sh = lambda p, q, r: abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) / 2
    ok(sh(P0["K"], P0["L"], P0["M"]) / sh(A0, B0, C0) * S, x)
    fig = geo_fig(P0, [seg(p, q) for p, q in ("AB", "BK", "BC", "CL", "CA", "AM")] + loop("K", "L", "M"), show="ABCKLM", height=250)
    m = "" if k == 1 else k
    say = f"$BK = {m}AB$, $CL = {m}BC$, $AM = {m}CA$"
    return P(f"Зурагт $ABC$ гурвалжны $AB$, $BC$, $CA$ талыг харгалзан $K$, $L$, $M$ хүртэл сунгажээ. Энд {say}. $ABC$ гурвалжны талбай ${S}$. $KLM$ гурвалжны талбайг олоорой.", f"In the figure the sides $AB$, $BC$, $CA$ of triangle $ABC$ are extended to $K$, $L$, $M$. Here {say}. The area of triangle $ABC$ is ${S}$. Find the area of triangle $KLM$.",
             n(x), [(n(3 * y), "one-ratio", ("Энэ нь зөвхөн захын гурван гурвалжин. Дундах $ABC$ гурвалжныг бас нэмнэ.", "Those are only the three outer triangles. Add triangle $ABC$ in the middle as well.")), (n(S + y), "one-ratio", ("Захын гурвалжин гурав бий. Нэгийг нь л нэмжээ.", "There are three outer triangles. Only one was added.")), (n(S * (1 + 3 * k)), "one-ratio", ("$KBL$ гурвалжны $BL$ тал $BC$-ээс урт.", "The side $BL$ of triangle $KBL$ is longer than $BC$.")), (n(S * (k + 1) ** 2), "test-it", ("$KLM$ гурвалжин $ABC$-тэй төстэй байх албагүй.", "Triangle $KLM$ need not be similar to $ABC$."))],
             (f"$KBL$ гурвалжинд $BK = {m}AB$, $BL = {k+1}BC$, $\\angle KBL = 180^\\circ - \\angle B$. Синусууд тэнцүү тул талбай нь ${k} \\cdot {k+1} \\cdot {S} = {y}$. $LCM$ ба $MAK$ гурвалжных мөн адил. Нийт ${S} + 3 \\cdot {y} = {x}$.", f"In triangle $KBL$, $BK = {m}AB$, $BL = {k+1}BC$ and $\\angle KBL = 180^\\circ - \\angle B$. The sines are equal, so its area is ${k} \\cdot {k+1} \\cdot {S} = {y}$. Triangles $LCM$ and $MAK$ have the same area. In all ${S} + 3 \\cdot {y} = {x}$."),
             ("$KBL$ ба $ABC$ гурвалжны талбайг $B$ орой дээрх өнцгүүдээр харьцуулаарай.", "Compare the areas of triangles $KBL$ and $ABC$ using the angles at $B$."), [f"Eq({S}+3*{S}*{k}*({k}+1), {x})"], fig=fig)


@CH.kind("multi-step", 4, [((3, 5, 7), 2, 120), ((5, 7, 8), 1, 60), ((7, 8, 13), 2, 120)])
def _(s, i, g):
    m = math.lcm(*s)
    hs = [m // k for k in s]
    o = [s[j] for j in range(3) if j != i]
    ok((o[0] ** 2 + o[1] ** 2 - s[i] ** 2) / (2 * o[0] * o[1]), cs(g))
    wd = ("Түүний хамгийн том өнцөг хэдэн градус вэ?", "How many degrees is its largest angle?") if i == 2 else ("Хамгийн том ч биш, хамгийн бага ч биш өнцөг нь хэдэн градус вэ?", "How many degrees is the angle that is neither its largest nor its smallest?")
    sp_ = ("Косинусын утгаар өнцгийг дахин олоорой.", "Find the angle again from the value of its cosine.")
    return P(f"Гурвалжны гурван өндрийн урт ${hs[0]}$, ${hs[1]}$, ${hs[2]}$. {wd[0]}", f"The three heights of a triangle have lengths ${hs[0]}$, ${hs[1]}$ and ${hs[2]}$. {wd[1]}",
             g_(g), [(g_(180 - g), "sign"), (g_(90), "right-angle", ("Талуудын харьцаа Пифагорын теоремыг хангахгүй.", "The ratio of the sides does not fit the Pythagorean theorem.")), (g_(150 if g == 120 else 30), "special", sp_), (g_(135 if g == 120 else 45), "special", sp_)],
             (f"$2S = {hs[0]}a = {hs[1]}b = {hs[2]}c$ тул $a : b : c = {s[0]} : {s[1]} : {s[2]}$. ${s[i]}$ хэсэгтэй талын эсрэг өнцгийн косинус $\\frac{{{o[0]}^2 + {o[1]}^2 - {s[i]}^2}}{{2 \\cdot {o[0]} \\cdot {o[1]}}} = {lc(g)}$, өнцөг нь ${g}^\\circ$.", f"$2S = {hs[0]}a = {hs[1]}b = {hs[2]}c$, so $a : b : c = {s[0]} : {s[1]} : {s[2]}$. The cosine of the angle opposite the side with ${s[i]}$ parts is $\\frac{{{o[0]}^2 + {o[1]}^2 - {s[i]}^2}}{{2 \\cdot {o[0]} \\cdot {o[1]}}} = {lc(g)}$, so the angle is ${g}^\\circ$."),
             ("Талбайг гурван талаар нь илэрхийлж, талуудын харьцааг олоорой.", "Write the area with each side in turn and find the ratio of the sides."), [f"Eq({hs[0]}*{s[0]}, {hs[1]}*{s[1]})", f"Eq({hs[1]}*{s[1]}, {hs[2]}*{s[2]})", z(f"Rational({o[0]**2+o[1]**2-s[i]**2},{2*o[0]*o[1]})", co(g))])


@CH.kind("multi-step", 4, [(5, 12), (8, 15), (7, 24)])
def _(p, q):
    S = Q(p * q, 2)
    x = cl(4 * S / r3)
    P0 = {"C": (0.0, 0.0), "B": (float(q), 0.0), "A": (0.0, float(p))}
    pt = (q / 4, p / 4)
    for _i in range(6000):  # the point that sees every side at 120 degrees, by repeated weighting
        ws = {k: 1 / dist(pt, v) for k, v in P0.items()}
        pt = tuple(sum(ws[k] * P0[k][j] for k in "ABC") / sum(ws.values()) for j in (0, 1))
    m = {k: dist(pt, P0[k]) for k in "ABC"}
    for u, v in ("AB", "BC", "CA"):
        assert abs(an(pt, P0[u], P0[v]) - 120) < 1e-3
    assert abs(m["A"] * m["B"] + m["B"] * m["C"] + m["C"] * m["A"] - float(x)) < 1e-3
    fig = geo_fig(P0 | {"P": pt}, [seg("A", "B"), seg("B", "C", str(q)), seg("C", "A", str(p)), seg("P", "A"), seg("P", "B"), seg("P", "C"), ang("C", "A", "B", right=True)], show="ABCP", height=190)
    return P("Зурагт тэгш өнцөгт $ABC$ гурвалжны дотор $\\angle APB = \\angle BPC = \\angle CPA = 120^\\circ$ байх $P$ цэг авчээ. $PA \\cdot PB + PB \\cdot PC + PC \\cdot PA$ нийлбэрийн яг утгыг олж, хуваарьт язгуургүй бичээрэй.", "In the figure the point $P$ inside the right triangle $ABC$ is such that $\\angle APB = \\angle BPC = \\angle CPA = 120^\\circ$. Find the exact value of the sum $PA \\cdot PB + PB \\cdot PC + PC \\cdot PA$ and write it without a root in a denominator.",
             n(x), [(n(S), "not-asked", ("Энэ нь $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$.")), (n(4 * S), "special", ("$\\sin 120^\\circ$ нь $\\frac{1}{2}$ биш.", "$\\sin 120^\\circ$ is not $\\frac{1}{2}$.")), (n(cl(x / 2)), "forgot-half", ("$P$ оройтой гурвалжин бүрийн талбайд $\\frac{1}{2}$ үржигдэхүүн бий.", "The area of each triangle with vertex $P$ has the factor $\\frac{1}{2}$."))],
             (f"$ABC$ гурвалжны талбай ${L(S)}$. Энэ нь $P$ оройтой гурван гурвалжны талбайн нийлбэр: $\\frac{{1}}{{2}} \\cdot \\frac{{\\sqrt{{3}}}}{{2}}(PA \\cdot PB + PB \\cdot PC + PC \\cdot PA) = {L(S)}$. Хайсан нийлбэр $\\frac{{{4*S}}}{{\\sqrt{{3}}}} = {L(x)}$.", f"The area of triangle $ABC$ is ${L(S)}$. It is the sum of the areas of three triangles with vertex $P$: $\\frac{{1}}{{2}} \\cdot \\frac{{\\sqrt{{3}}}}{{2}}(PA \\cdot PB + PB \\cdot PC + PC \\cdot PA) = {L(S)}$. The sum is $\\frac{{{4*S}}}{{\\sqrt{{3}}}} = {L(x)}$."),
             ("$PA$, $PB$, $PC$ уртыг тус тусад нь олох шаардлагагүй. Талбайг хараарай.", "You do not need the lengths $PA$, $PB$ and $PC$ one by one. Look at areas."), [z(f"({x})*sin(2*pi/3)/2", S)], fig=fig)


@CH.kind("multi-step", 5, [("2AC", 2, 60, 30), ("\\sqrt{3}AC", r3, 30, 30), ("\\sqrt{3}AC", r3, 90, 30)])
def _(t, k, df, be):
    al = be + df
    ga = 180 - al - be
    ok(sn(al), k * sn(be))
    rh = t.replace("AC", "\\sin B")
    ex = {60: f"\\frac{{1}}{{2}}\\sin B + \\frac{{\\sqrt{{3}}}}{{2}}\\cos B = {rh}", 30: f"\\frac{{\\sqrt{{3}}}}{{2}}\\sin B + \\frac{{1}}{{2}}\\cos B = {rh}", 90: f"\\sin(B + 90^\\circ) = \\cos B"}[df]
    wr = [(g_(al), "not-asked", ("Энэ нь $\\angle A$.", "That is $\\angle A$."))]
    if be != ga:
        wr.append((g_(be), "not-asked", ("Энэ нь $\\angle B$.", "That is $\\angle B$.")))
    wr += [(g_(v), "arith", ("Энэ утгаар $\\sin A$ ба $\\sin B$-ийн харьцаа $BC$ ба $AC$-ийн харьцаатай тэнцэхгүй.", "With this value the ratio of $\\sin A$ to $\\sin B$ is not equal to the ratio of $BC$ to $AC$.")) for v in (45, 75)]
    return P(f"$ABC$ гурвалжинд $BC = {t}$, $\\angle A$ нь $\\angle B$-ээс ${df}^\\circ$-аар их. $\\angle C$ хэдэн градус вэ?", f"In triangle $ABC$, $BC = {t}$ and $\\angle A$ is ${df}^\\circ$ greater than $\\angle B$. How many degrees is $\\angle C$?",
             g_(ga), wr,
             (f"Синусын теоремоор $\\sin A = {rh}$, $A = B + {df}^\\circ$. Нийлбэрийн томьёогоор ${ex}$, эндээс $\\cos B = \\sqrt{{3}}\\sin B$, $B = {be}^\\circ$. Иймд $A = {al}^\\circ$, $C = {ga}^\\circ$.", f"By the law of sines $\\sin A = {rh}$, and $A = B + {df}^\\circ$. By the sum formula ${ex}$, so $\\cos B = \\sqrt{{3}}\\sin B$ and $B = {be}^\\circ$. Then $A = {al}^\\circ$ and $C = {ga}^\\circ$."),
             (f"$\\sin A = \\sin(B + {df}^\\circ)$ утгыг нийлбэрийн томьёогоор задлаарай.", f"Expand $\\sin A = \\sin(B + {df}^\\circ)$ with the sum formula."), [z(si(al), f"({k})*{si(be)}"), f"Eq({al}-{be}, {df})", f"Eq(180-{al}-{be}, {ga})"])


@CH.kind("reverse", 5, [(60, 6), (120, 6), (30, 2)])
def _(g, c):
    pr = cl(c * c / (2 - 2 * cs(g)))
    S = cl(pr * sn(g) / 2)
    lhs = {60: "- ab", 120: "+ ab", 30: "- \\sqrt{3}ab"}[g]
    low = {60: "ab", 120: "3ab", 30: "(2 - \\sqrt{3})ab"}[g]
    return P(f"Гурвалжны нэг тал ${c}$, түүний эсрэг өнцөг ${g}^\\circ$. Ийм гурвалжны талбай хамгийн ихдээ хэд байж болох вэ? Яг утгыг бичээрэй.", f"One side of a triangle is ${c}$, and the angle opposite it is ${g}^\\circ$. What is the greatest area such a triangle can have? Give the exact value.",
             n(S), [(n(cl(2 * S)), "forgot-half"), (n(pr), "not-asked", ("Энэ нь нөгөө хоёр талын үржвэрийн хамгийн их утга.", "That is the greatest product of the other two sides.")), (n(Q(c * c, 4)), "right-angle", ("Энэ нь эсрэг өнцөг $90^\\circ$ үеийн хамгийн их талбай.", "That is the greatest area when the opposite angle is $90^\\circ$.")), (n(cl(S / 2)), "half-twice")],
             (f"Нөгөө хоёр тал $a$, $b$ бол $a^2 + b^2 \\ge 2ab$ тул ${c*c} = a^2 + b^2 {lhs} \\ge {low}$, $ab \\le {L(pr)}$. $S = \\frac{{1}}{{2}}ab{sd(g)} \\le {L(S)}$. $a = b$ үед тэнцэтгэл биелнэ.", f"Let the other two sides be $a$ and $b$. Since $a^2 + b^2 \\ge 2ab$, ${c*c} = a^2 + b^2 {lhs} \\ge {low}$ and $ab \\le {L(pr)}$. $S = \\frac{{1}}{{2}}ab{sd(g)} \\le {L(S)}$, with equality when $a = b$."),
             ("Косинусын теорем дээр $a^2 + b^2 \\ge 2ab$ тэнцэтгэл бишийг ашиглаарай.", "Use the inequality $a^2 + b^2 \\ge 2ab$ in the law of cosines."), [z(f"{c}**2/(2-2*{co(g)})*{si(g)}/2", S)])


PARTS = [A, B, C, D_, E_, F_, G, H, CH]
