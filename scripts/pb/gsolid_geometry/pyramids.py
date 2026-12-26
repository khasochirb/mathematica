# -*- coding: utf-8 -*-
"""Solid geometry · Pyramids.

Skill: find the right triangle that holds the height of a pyramid, and from it
the lengths, the surface and the volume of a pyramid or a frustum; use one
volume in two ways to reach a distance.
What goes wrong: slant height, lateral edge and height taken for one another,
half a side used as the base apothem of a triangle or a hexagon, the foot of
the height put at the centre when it is elsewhere, the third forgotten, the
two bases of a frustum averaged.
Can do it: say where the height lands and why, choose the face that makes the
best base, and get a distance or a ratio from volumes alone.

Every solid is set up with coordinates and the key is asserted against them.
Used from earlier: Pythagoras, special triangles, perpendicularity of a line
and a plane, volume of a prism, similar triangles.
"""
from itertools import combinations
from math import acos, cos, degrees, isclose, radians, sin, sqrt, tan

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, ang, geo_fig, poly3_fig, polygon, pyramid3, rat, seg

UNIT, PREFIX = "pyramids", "sol-py"
TITLE = ("Пирамид", "Pyramids")
BLURB = ("Пирамидын бүтэц, өндөр ба хажуу талсын өндөр, гадаргуу, эзэлхүүн, эзэлхүүнээр зай олох, кубаас тайрсан пирамид, огтлогдсон пирамид.",
         "The parts of a pyramid, height and slant height, surface, volume, distances found from volumes, pyramids cut from a cube, and frustums.")
MASTERY = {
    "skill": ("Пирамидын өндөр хаана буухыг тогтоож, доторх тэгш өнцөгт гурвалжнаар урт, гадаргуу, эзэлхүүнийг олно.",
              "Decide where the height of a pyramid lands, and use the right triangles inside it to find lengths, surface and volume."),
    "mistakes": [
        ("Өндөр, хажуу талсын өндөр, хажуу ирмэгийг хооронд нь андуурах.", "Mixing up the height, the slant height and the lateral edge."),
        ("Гурвалжин, зургаан өнцөгт суурийн апофемийг талын хагас гэж авах.", "Taking half a side as the base apothem of a triangle or a hexagon."),
        ("Орой нь төвийн дээр биш пирамидад зөв пирамидын томьёог хэрэглэх.", "Using the formulas of a regular pyramid when the apex is not above the centre."),
        ("Эзэлхүүнд $\\frac{1}{3}$-ийг мартах.", "Forgetting the $\\frac{1}{3}$ in the volume."),
        ("Огтлогдсон пирамидын хоёр суурийн талбайг дундажлах.", "Averaging the two base areas of a frustum."),
    ],
    "canDo": ("Өндрийн суурийг олж, тохиромжтой талсыг суурь болгож, эзэлхүүнийг хоёр аргаар бичээд зай, харьцааг олно.",
              "Find the foot of the height, take the most convenient face as the base, and write one volume in two ways to get a distance or a ratio."),
}
WHY.update({
    "no-third": ("$\\frac{1}{3}$-ийг мартжээ. Пирамид нь ижил суурь, ижил өндөртэй призмийн гуравны нэг.", "The $\\frac{1}{3}$ is missing. A pyramid is a third of the prism with the same base and height."),
    "edge-as-height": ("Хажуу ирмэгийг өндөр болгожээ. Эзэлхүүнд суурьт перпендикуляр өндөр хэрэгтэй.", "The lateral edge was used as the height. The volume needs the height perpendicular to the base."),
    "edge-as-slant": ("Хажуу ирмэгийг талсын өндөр болгожээ. Талсын өндөр суурийн талын дундаж цэгт бууна.", "The lateral edge was used as the height of a face. That height ends at the midpoint of a base side."),
    "side-only": ("Энэ нь зөвхөн хажуу гадаргуу. Суурийг нэмээгүй байна.", "That is only the lateral surface. The base was not added."),
    "with-base": ("Суурийн талбайг нэмжээ. Зөвхөн хажуу гадаргууг асуусан.", "The base area was added. Only the lateral surface is asked for."),
    "no-half": ("Гурвалжны талбайн $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ in the area of a triangle was left out."),
    "one-face": ("Зөвхөн нэг талсыг тооцжээ.", "Only one face was counted."),
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "added": ("Пифагорын теоремд гипотенузын квадратаас катетын квадратыг хасах ёстой байв.", "In the Pythagorean theorem the square of the leg should be subtracted from the square of the hypotenuse."),
    "subtracted": ("Уртуудыг шууд хасжээ. Тэгш өнцөгт гурвалжинд квадратуудыг нь хасна.", "The lengths were subtracted. In a right triangle it is their squares that are subtracted."),
    "claim": ("Хэд хэдэн өөр пирамид дээр шалгаарай.", "Test it on several different pyramids."),
    "order": ("Гурван хэмжээг ижил өгөгдлөөр бодож жишээрэй.", "Work out the three measures from the same data and compare them."),
    "averaged": ("Хоёр суурийн талбайг дундажилжээ. Огтлогдсон пирамидын томьёонд геометр дундаж $\\sqrt{B_1B_2}$ бас орно.", "The two base areas were averaged. The frustum formula also has the geometric mean $\\sqrt{B_1B_2}$."),
    "no-mean": ("$\\sqrt{B_1B_2}$ гишүүнийг орхижээ.", "The term $\\sqrt{B_1B_2}$ was left out."),
    "other-part": ("Энэ нь нөгөө хэсгийнх нь эзэлхүүн.", "That is the volume of the other part."),
})
R2, R3, R6 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
S2, S3, S6 = "\\sqrt{2}", "\\sqrt{3}", "\\sqrt{6}"
THIRD, HALF, X_ = F(1, 3), F(1, 2), " \\cdot "
SQ, TR, HX = ("Зөв дөрвөн өнцөгт", "regular square"), ("Зөв гурвалжин", "regular triangular"), ("Зөв зургаан өнцөгт", "regular hexagonal")
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
RAD = ("Язгуур гарвал хураангуйлж, хуваарийг язгуургүй бичээрэй.", "If a root appears, simplify it and leave no root in a denominator.")
COS = {60: F(1, 2), 45: F(S2, 2), 30: F(S3, 2)}
D_ = dict(dashed=True)
CL = {"A": "A", "B": "B", "C": "C", "D": "D", "a": "A₁", "b": "B₁", "c": "C₁", "d": "D₁"}


# --- helpers ----------------------------------------------------------------
def tx(v):
    """An exact number k*sqrt(m) as printed, without dollars."""
    v = sp.radsimp(sp.sympify(v))
    k, r = v.as_coeff_Mul()
    m = sp.simplify(r ** 2)
    assert k.is_Rational and m.is_Integer and k >= 0, v
    if m == 1 or k == 0:
        return rat(k)
    top = ("" if k.p == 1 else str(k.p)) + f"\\sqrt{{{m}}}"
    return top if k.q == 1 else F(top, k.q)


def n(v):
    return f"${tx(v)}$"


def sq(v):
    """A length squared as printed: 5^2, (3\\sqrt{3})^2."""
    t = tx(v)
    return f"{t}^2" if t.isdigit() else f"({t})^2"


def d1(v):
    """A short decimal: 6.5, 13."""
    return str(float(v)).replace(".0", "") if float(v).is_integer() else str(float(v))


def eq(a, b):
    return f"Eq(simplify(({a}) - ({b})), 0)"


def same(a, b):
    assert isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9), (float(a), float(b))


def sub(p, q):
    return [float(a) - float(b) for a, b in zip(p, q)]


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def dist(p, q):
    return sqrt(dot(sub(p, q), sub(p, q)))


def area(p, q, r):
    c = cross(sub(q, p), sub(r, p))
    return sqrt(dot(c, c)) / 2


def vol(p, q, r, s):
    return abs(dot(cross(sub(q, p), sub(r, p)), sub(s, p))) / 6


def dpl(x, p, q, r):
    """The distance from x to the plane pqr."""
    return 3 * vol(x, p, q, r) / area(p, q, r)


def surf(pts, faces):
    """The total area of the faces (each convex, corners in order)."""
    return sum(area(pts[f[0]], pts[f[i]], pts[f[i + 1]]) for f in faces for i in range(1, len(f) - 1))


def angle(p, at, q):
    u, v = sub(p, at), sub(q, at)
    return degrees(acos(max(-1, min(1, dot(u, v) / sqrt(dot(u, u) * dot(v, v))))))


def mix(p, q, t):
    """The point t of the way from p to q."""
    return tuple(float(a) + (float(b) - float(a)) * float(t) for a, b in zip(p, q))


def cube(a):
    p = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0), "a": (0, 0, a), "b": (a, 0, a), "c": (a, a, a), "d": (0, a, a)}
    return p, ["ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad"]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Пирамидын бүтэц", "The anatomy of a pyramid"),
         ("Эхлээд суурь нь хэдэн өнцөгт болохыг, дараа нь хэрчим суурийн аль цэгт буухыг олоорой.", "Decide first how many sides the base has, then where on the base a segment lands."),
         ("Пирамидын элементүүдийг тоолж, хажуу ирмэг, хажуу талсын өндөр, өндрийг ялгах.", "Count the parts of a pyramid and tell the lateral edge, the slant height and the height apart."),
         ("$n$ өнцөгт суурьтай пирамид $n + 1$ оройтой, $2n$ ирмэгтэй, $n + 1$ талстай. Хажуу талсын өндөр (ЭШ-д апофем гэж бас нэрлэдэг) суурийн талын дундаж цэгт, хажуу ирмэг суурийн оройд бууна.",
          "A pyramid on a base with $n$ sides has $n + 1$ vertices, $2n$ edges and $n + 1$ faces. The slant height ends at the midpoint of a base side, the lateral edge at a vertex of the base."))


@A.kind("reverse", 1, [5, 8, 11])
def _(d):
    k = d + 1
    return P(f"Пирамидын ирмэгийн тоо талсын тооноос {W(d, 'ins')} их. Суурь нь хэдэн талтай вэ?", f"A pyramid has ${d}$ more edges than faces. How many sides does its base have?",
             n(k), [(n(d), "arith", ("Талсын тоонд суурийг оруулахаа мартжээ.", "The base was not counted among the faces.")), (n(d - 1), "arith", ("Тэгшитгэлд $1$-ийн тэмдгийг алджээ. $2n - (n + 1) = n - 1$.", "The sign of the $1$ was lost. $2n - (n + 1) = n - 1$.")), (n(2 * k), "halfway", ("Энэ нь ирмэгийн тоо.", "That is the number of edges."))],
             (f"Суурь $n$ талтай бол ирмэг $2n$, талс $n + 1$. $2n - (n + 1) = {d}$, $n - 1 = {d}$, $n = {k}$.", f"With $n$ sides in the base there are $2n$ edges and $n + 1$ faces. $2n - (n + 1) = {d}$, $n - 1 = {d}$, $n = {k}$."),
             ("Ирмэг, талсын тоог суурийн талын тоо $n$-ээр бичээрэй.", "Write the numbers of edges and faces with $n$, the number of sides of the base."), [f"Eq(2*{k} - ({k}+1), {d})"])


@A.kind("figure", 1, [(13, 12, 10), (10, 8, 12), (17, 15, 16)])
def _(e, m, a):
    h2 = m * m - Q(a, 2) ** 2
    pts, fc = pyramid3(4, a, sp.sqrt(h2))
    same(dist(pts["S"], pts["B"]), e), same(dist(pts["S"], pts["M"]), m)
    return P(f"Зөв дөрвөн өнцөгт $SABCD$ пирамидын хажуу ирмэг $SB = {e}$, хажуу талсын өндөр $SM = {m}$. Суурийн талыг олоорой.", f"In the regular square pyramid $SABCD$ the lateral edge is $SB = {e}$ and the slant height is $SM = {m}$. Find the side of the base.",
             n(a), [(n(Q(a, 2)), "halfway", ("Энэ нь $MB$, суурийн талын хагас.", "That is $MB$, half the side of the base.")), (n(2 * (e - m)), "subtracted"), (n(2 * sp.sqrt(e * e + m * m)), "added")],
             (f"$SMB$ гурвалжинд $M$ өнцөг тэгш. $MB = \\sqrt{{{e}^2 - {m}^2}} = {a//2}$. $M$ нь $AB$-ийн дундаж цэг тул $AB = 2 \\cdot {a//2} = {a}$.", f"The triangle $SMB$ has a right angle at $M$. $MB = \\sqrt{{{e}^2 - {m}^2}} = {a//2}$. $M$ is the midpoint of $AB$, so $AB = 2 \\cdot {a//2} = {a}$."),
             ("Зөвхөн $SAB$ талсыг хараарай. Тэр нь адил хажуут гурвалжин.", "Look only at the face $SAB$. It is an isosceles triangle."), [f"Eq(2*sqrt({e}**2-{m}**2), {a})", f"{h2} > 0"],
             fig=poly3_fig(pyramid3(4, a, sp.sqrt(h2), turn=-120 if a == 12 else None)[0], fc, letters="ABCDSM", extra=[seg("S", "M", color="accent"), ang("M", "S", "B", right=True)], height=200))


CLAIMS = [
    ("Зөв дөрвөн өнцөгт пирамидын хажуу ирмэг нь суурийн талаас урт.", "In a regular square pyramid the lateral edge is longer than the side of the base.", 1,
     ("Суурийн тал $10$ байг. Өндөр $12$ бол хажуу ирмэг $\\sqrt{12^2 + (5\\sqrt{2})^2} = \\sqrt{194}$, энэ нь $10$-аас урт. Өндөр $1$ бол $\\sqrt{1 + 50} = \\sqrt{51}$, энэ нь $10$-аас богино. Тиймээс заримдаа.",
      "Let the side of the base be $10$. With height $12$ the lateral edge is $\\sqrt{12^2 + (5\\sqrt{2})^2} = \\sqrt{194}$, longer than $10$. With height $1$ it is $\\sqrt{1 + 50} = \\sqrt{51}$, shorter than $10$. So sometimes."),
     ["sqrt(194) > 10", "sqrt(1+(5*sqrt(2))**2) < 10"], ("Маш намхан ба маш өндөр пирамидыг жишээрэй.", "Compare a very low pyramid with a very tall one.")),
    ("Пирамидын ирмэгийн тоо сондгой.", "The number of edges of a pyramid is odd.", 2,
     ("Суурь $n$ талтай бол суурьт $n$ ирмэг, мөн $n$ хажуу ирмэг бий. Нийт $2n$ нь тэгш тоо. Тиймээс хэзээ ч үгүй.",
      "If the base has $n$ sides, there are $n$ edges in the base and $n$ lateral edges. The total $2n$ is even. So never."),
     ["Eq(Mod(2*Symbol('n', integer=True), 2), 0)"], ("Суурийн ирмэг ба хажуу ирмэгийг тусад нь тоолоорой.", "Count the base edges and the lateral edges separately.")),
    ("Пирамидын нийт оройн тоо талсын тоотой тэнцүү.", "The number of vertices of a pyramid equals the number of its faces.", 0,
     ("Суурь $n$ талтай бол суурийн $n$ орой дээр нэг орой нэмэгдэж $n + 1$ орой, $n$ хажуу талс дээр нэг суурь нэмэгдэж $n + 1$ талс болно. Тиймээс үргэлж.",
      "If the base has $n$ sides, its $n$ vertices and the apex make $n + 1$ vertices, and the $n$ lateral faces and the base make $n + 1$ faces. So always."),
     ["Eq(simplify((n+1) - 2*n + (n+1)), 2)"], ("Суурь $n$ талтай гэж үзээд хоёуланг нь тоолоорой.", "Let the base have $n$ sides and count both.")),
]


@A.kind("explain", 1, [0, 1, 2])
def _(i):
    mn, en, k, why, chk, hint = CLAIMS[i]
    four = ((("зөвхөн өндөр нь суурийн талаас урт үед", "only when the height is longer than the base side"), "height", ("Өндөр нь суурийн талаас богино байхад ч хажуу ирмэг нь урт байж болно.", "The lateral edge can be longer even when the height is shorter than the base side.")) if i == 0
            else (("зөвхөн гурвалжин суурьтай үед", "only when the base is a triangle"), "claim"))
    return P(f"«{mn}» Энэ өгүүлбэр хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” When is this true? Write one of the three answers: always, sometimes, never.",
             WORDS[k], [*[(w, "claim") for j, w in enumerate(WORDS) if j != k], four], why, hint, chk)


@A.kind("figure", 2, [(16, 15, 17), (10, 12, 13), (12, 8, 10)])
def _(d, h, e):
    a = d // 2
    pts, fc = pyramid3(6, a, h)
    same(dist(pts["A"], pts["D"]), d), same(dist(pts["S"], pts["A"]), e)
    return P(f"Зөв зургаан өнцөгт $SABCDEF$ пирамидын суурийн урт диагональ $AD = {d}$, өндөр $SO = {h}$. Хажуу ирмэгийг олоорой.", f"In the regular hexagonal pyramid $SABCDEF$ the long diagonal of the base is $AD = {d}$ and the height is $SO = {h}$. Find the lateral edge.",
             n(e), [(n(sp.sqrt(h * h + d * d)), "whole", ("$AO$-гийн оронд $AD$-г бүтнээр нь авчээ.", "The whole of $AD$ was used in place of $AO$.")), (n(sp.sqrt(h * h + Q(3 * a * a, 4))), "slant", ("Энэ нь хажуу талсын өндөр. Хажуу ирмэг суурийн оройд бууна.", "That is the slant height. The lateral edge ends at a vertex of the base.")), (n(h + a), "added-lengths", ("Катетуудыг шууд нэмжээ.", "The legs were simply added."))],
             (f"$O$ нь $AD$-ийн дундаж цэг: $AO = {a}$. $SAO$ тэгш өнцөгт гурвалжнаас $SA = \\sqrt{{{h}^2 + {a}^2}} = {e}$.", f"$O$ is the midpoint of $AD$: $AO = {a}$. In the right triangle $SAO$, $SA = \\sqrt{{{h}^2 + {a}^2}} = {e}$."),
             ("$O$ цэг $AD$ диагоналийг хэрхэн хуваах вэ?", "How does the point $O$ divide the diagonal $AD$?"), [f"Eq(sqrt({h}**2+Rational({d},2)**2), {e})"],
             fig=poly3_fig(pyramid3(6, a, h, turn=-105 if h > 2 * a else None)[0], fc, letters="ABCDEFSO", extra=[seg("A", "D", **D_), seg("S", "O", **D_), ang("O", "S", "D", right=True)], height=210))


@A.kind("figure", 2, [(9, 8, 10), (18, 5, 13), (12, 15, 17)])
def _(k, h, e):
    pts, fc = pyramid3(3, 2 * k / sqrt(3), h)
    same(dist(pts["C"], pts["M"]), k), same(dist(pts["S"], pts["C"]), e)
    c = 2 * k // 3
    return P(f"Зөв гурвалжин $SABC$ пирамидын суурийн медиан $CM = {k}$, өндөр $SO = {h}$. $SC$ хажуу ирмэгийг олоорой.", f"In the regular triangular pyramid $SABC$ the median of the base is $CM = {k}$ and the height is $SO = {h}$. Find the lateral edge $SC$.",
             n(e), [(n(sp.sqrt(h * h + Q(k, 3) ** 2)), "short-part", ("$CO$-гийн оронд $OM$-ийг авчээ. Энэ нь хажуу талсын өндөр $SM$.", "$OM$ was used in place of $CO$. That gives the slant height $SM$.")), (n(sp.sqrt(h * h + Q(k, 2) ** 2)), "half", ("$O$ цэг медианыг таллан хуваахгүй, $2 : 1$ харьцаагаар хуваана.", "$O$ does not halve the median. It divides it in the ratio $2 : 1$.")), (n(sp.sqrt(h * h + k * k)), "whole", ("Медианыг бүтнээр нь авчээ.", "The whole median was used."))],
             (f"Зөв гурвалжны төв $O$ медианыг оройгоос нь $2 : 1$ харьцаагаар хуваана: $CO = {F(2, 3)} \\cdot {k} = {c}$. $SC = \\sqrt{{{h}^2 + {c}^2}} = {e}$.", f"The centre $O$ of an equilateral triangle divides the median in the ratio $2 : 1$ from the vertex: $CO = {F(2, 3)} \\cdot {k} = {c}$. $SC = \\sqrt{{{h}^2 + {c}^2}} = {e}$."),
             ("Медиануудын огтлолцлын цэг медианыг ямар харьцаагаар хуваадаг вэ?", "In what ratio does the common point of the medians divide each median?"), [f"Eq(sqrt({h}**2+Rational(2*{k},3)**2), {e})"],
             fig=poly3_fig(pts, fc, letters="ABCSOM", extra=[seg("C", "M", **D_), seg("S", "O", **D_), ang("O", "S", "C", right=True)], height=210))


@A.kind("multi-step", 2, [4, 6, 5])
def _(k):
    t = (2 * k - 2) * 180
    return P(f"Пирамидын бүх талсын, суурийг нь оруулаад, бүх өнцгийг нэмэхэд ${t}^\\circ$ гарав. Пирамид хэдэн ирмэгтэй вэ?", f"The angles of all the faces of a pyramid, with the base included, add up to ${t}^\\circ$. How many edges does the pyramid have?",
             n(2 * k), [(n(k), "halfway", ("Энэ нь суурийн талын тоо. Ирмэг хоёр дахин олон.", "That is the number of sides of the base. There are twice as many edges.")), (n(2 * (2 * k - 2)), "all-triangles", ("Суурийн өнцгүүдийг тооцоогүй байна. Тэдгээрийн нийлбэр $180^\\circ(n - 2)$.", "The angles of the base were left out. They add up to $180^\\circ(n - 2)$.")), (n(2 * k - 2), "one-step", (f"${t}^\\circ$-ыг $180^\\circ$-т хуваахад ирмэгийн тоо $2n$ биш, $2n - 2$ гарна.", f"Dividing ${t}^\\circ$ by $180^\\circ$ gives $2n - 2$, not the number of edges $2n$."))],
             (f"Суурь $n$ талтай бол $n$ хажуу талсын өнцгүүд $180^\\circ n$, суурийнх $180^\\circ(n - 2)$. Нийт $180^\\circ(2n - 2) = {t}^\\circ$, $2n - 2 = {2*k-2}$. Ирмэгийн тоо $2n = {2*k}$.", f"If the base has $n$ sides, the angles of the $n$ lateral faces add up to $180^\\circ n$ and those of the base to $180^\\circ(n - 2)$. In all $180^\\circ(2n - 2) = {t}^\\circ$, $2n - 2 = {2*k-2}$. The number of edges is $2n = {2*k}$."),
             ("Хажуу талсуудын өнцөг ба суурийн өнцгийн нийлбэрийг $n$-ээр бичээрэй.", "Write the angle sums of the lateral faces and of the base with $n$."), [f"Eq(180*{k} + 180*({k}-2), {t})"])


@A.kind("figure", 3, [4, 5, 6])
def _(k):
    pts, fc = pyramid3(k, 4, 6)
    low = "ABCDEF"[:k]
    edges = [(low[i], low[(i + 1) % k]) for i in range(k)] + [(c, "S") for c in low]
    cnt = sum(1 for e, f in combinations(edges, 2) if vol(pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]) > 1e-9)
    assert cnt == k * (k - 2)
    nm = {4: ("дөрвөн", "square"), 5: ("таван", "pentagonal"), 6: ("зургаан", "hexagonal")}[k]
    return P(f"Зурагт зөв {nm[0]} өнцөгт пирамид өгөв. Огтлолцдоггүй, параллель ч биш хоёр ирмэгийг солбисон ирмэг гэнэ. Пирамидад солбисон ирмэгийн хэдэн хос байгаа вэ?", f"The figure shows a regular {nm[1]} pyramid. Two edges are skew if they do not meet and are not parallel. How many pairs of skew edges does the pyramid have?",
             n(cnt), [(n(k * k), "touching", ("Хажуу ирмэг суурийн хоёр ирмэгтэй огтлолцдогийг тооцоогүй байна.", "Each lateral edge meets two of the base edges. That was not taken into account.")), (n(k * (k - 1)), "touching", ("Хажуу ирмэгийн доод үзүүрт суурийн нэг биш, хоёр ирмэг нийлдэг.", "Two base edges, not one, meet at the lower end of a lateral edge.")), (n(2 * cnt), "twice", ("Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice.")), (n(k - 2), "one-edge", ("Энэ нь зөвхөн нэг хажуу ирмэгтэй солбисон ирмэгийн тоо.", "That is the count for one lateral edge only."))],
             (f"Суурийн ирмэгүүд нэг хавтгайд, хажуу ирмэгүүд бүгд $S$-ийг дайрна. Тиймээс хосын нэг нь хажуу ирмэг, нөгөө нь суурийн ирмэг. $SA$ суурийн ${k}$ ирмэгээс $A$-д нийлдэг $2$-той нь огтлолцож, үлдсэн ${k} - 2 = {k-2}$ ирмэгтэй солбино. Нийт ${k} \\cdot {k-2} = {cnt}$.", f"The base edges lie in one plane and the lateral edges all pass through $S$. So a skew pair has one lateral edge and one base edge. Of the ${k}$ base edges $SA$ meets the $2$ that end at $A$ and is skew to the other ${k} - 2 = {k-2}$. In all ${k} \\cdot {k-2} = {cnt}$."),
             ("Нэг хажуу ирмэгийг аваад түүнтэй солбисон ирмэгийг тоолоорой.", "Take one lateral edge and count the edges skew to it."), [f"Eq({k}*({k}-2), {cnt})"],
             fig=poly3_fig(pts, fc, letters=low + "S", height=190))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Зөв пирамидын гурвалжнууд", "The triangles inside a regular pyramid"),
         ("Суурийн төвөөс тал хүртэл үү, орой хүртэл үү гэдгийг эхэлж тогтоогоорой.", "Decide first whether you need the distance from the centre to a side or to a vertex."),
         ("Суурийн апофем, багтаасан тойргийн радиусыг ялгаж, өндөр, ирмэг, өнцгийг олох.", "Tell the base apothem from the circumradius, and find heights, edges and angles."),
         ("$m^2 = h^2 + r^2$, $\\ell^2 = h^2 + R^2$. $h$ нь өндөр, $m$ нь хажуу талсын өндөр, $\\ell$ нь хажуу ирмэг, $r$ нь суурийн апофем, $R$ нь суурийн төвөөс орой хүртэлх зай. Суурийн тал $a$ бол гурвалжинд $r = \\frac{a\\sqrt{3}}{6}$, $R = \\frac{a\\sqrt{3}}{3}$, квадратад $r = \\frac{a}{2}$, $R = \\frac{a\\sqrt{2}}{2}$, зургаан өнцөгтөд $r = \\frac{a\\sqrt{3}}{2}$, $R = a$.",
          "$m^2 = h^2 + r^2$, $\\ell^2 = h^2 + R^2$, where $h$ is the height, $m$ the slant height, $\\ell$ the lateral edge, $r$ the base apothem and $R$ the distance from the centre of the base to a vertex. For base side $a$: triangle $r = \\frac{a\\sqrt{3}}{6}$, $R = \\frac{a\\sqrt{3}}{3}$; square $r = \\frac{a}{2}$, $R = \\frac{a\\sqrt{2}}{2}$; hexagon $r = \\frac{a\\sqrt{3}}{2}$, $R = a$."))


@B.kind("stripped-drill", 1, [(3, 12), (6, 10), (3, 30)])
def _(k, a):
    r = a * R3 / (6 if k == 3 else 2)
    pts, _f = pyramid3(k, a, 5)
    same(dist(pts["O"], pts["M"]), r)
    nm = TR if k == 3 else HX
    med = F(f"{a}{S3}", 2)
    if k == 3:
        w = [(n(a * R3 / 3), "to-vertex", ("Энэ нь төвөөс суурийн орой хүртэлх зай.", "That is the distance from the centre to a vertex.")), (n(a * R3 / 2), "whole", ("Энэ нь суурийн бүтэн медиан. Төвөөс тал хүртэл түүний гуравны нэг.", "That is the whole median. From the centre to the side is a third of it.")), (n(Q(a, 2)), "half-side", ("Талын хагас нь квадрат суурийн апофем.", "Half the side is the apothem of a square base."))]
        st = (f"Зөв гурвалжны медиан ${med} = {tx(a*R3/2)}$. Төвөөс тал хүртэлх зай нь түүний гуравны нэг: ${tx(r)}$.", f"The median of the equilateral triangle is ${med} = {tx(a*R3/2)}$. The distance from the centre to a side is a third of it: ${tx(r)}$.")
    else:
        w = [(n(a), "to-vertex", ("Энэ нь төвөөс суурийн орой хүртэлх зай.", "That is the distance from the centre to a vertex.")), (n(Q(a, 2)), "half-side", ("Талын хагас нь квадрат суурийн апофем.", "Half the side is the apothem of a square base.")), (n(a * R3), "whole", ("Энэ нь эсрэг хоёр талын хоорондох зай. Төвөөс нэг тал хүртэл түүний хагас.", "That is the distance between two opposite sides. The centre is half of it from one side."))]
        st = (f"Суурь нь ${a}$ талтай $6$ зөв гурвалжнаас тогтоно. Апофем нь нэг гурвалжны өндөр: ${med} = {tx(r)}$.", f"The base is made of $6$ equilateral triangles with side ${a}$. The apothem is the height of one of them: ${med} = {tx(r)}$.")
    return P(f"{nm[0]} пирамидын суурийн тал ${a}$. Суурийн апофемийг, өөрөөр хэлбэл суурийн төвөөс тал хүртэлх зайг олоорой. {RAD[0]}", f"The base side of a {nm[1]} pyramid is ${a}$. Find the base apothem, that is, the distance from the centre of the base to a side. {RAD[1]}",
             n(r), w, st, ("Суурийг дангаар нь хавтгай дээр зураарай. Зөв гурвалжны төв медианыг ямар харьцаагаар хуваадаг вэ?", "Draw the base alone, flat. In what ratio does the centre of an equilateral triangle divide its median?") if k == 3 else ("Суурийг дангаар нь хавтгай дээр зураарай. Төвийг оройнуудтай холбоход ямар гурвалжнууд гарах вэ?", "Draw the base alone, flat. What triangles appear when the centre is joined to the vertices?"), [eq(f"{a}/2/tan(pi/{k})", r)])


@B.kind("figure", 1, [(60, sp.Integer(8), 4), (45, 6 * R2, 6), (30, 6 * R3, 9)])
def _(t, e, a):
    h = e * sp.sin(sp.rad(t))
    pts, fc = pyramid3(6, a, h)
    same(dist(pts["S"], pts["A"]), e), same(angle(pts["S"], pts["A"], pts["O"]), t)
    return P(f"Зөв зургаан өнцөгт пирамидын хажуу ирмэг ${tx(e)}$ бөгөөд суурийн хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. Суурийн талыг олоорой.", f"The lateral edge of a regular hexagonal pyramid is ${tx(e)}$ and makes an angle of ${t}^\\circ$ with the plane of the base. Find the side of the base.",
             n(a), [(n(h), "height", ("Энэ нь пирамидын өндөр. Синусын оронд косинус хэрэгтэй.", "That is the height of the pyramid. The cosine is needed, not the sine.")), (n(2 * a), "diagonal", ("Энэ нь суурийн урт диагональ. Тал нь түүний хагас.", "That is the long diagonal of the base. The side is half of it.")), (n(e), "edge", ("Хажуу ирмэг суурийн талтай тэнцвэл зургаан өнцөгт пирамидын өндөр $0$ болно.", "If the lateral edge equalled the base side, the height of a hexagonal pyramid would be $0$.")), (n(e / sp.cos(sp.rad(t))), "divided", ("Косинусаар үржүүлэхийн оронд хуваажээ.", "The edge was divided by the cosine instead of multiplied.")), (n(e / 2), "wrong-cosine", (f"Энэ нь $\\cos 60^\\circ$-ын утгаар үржүүлсэн үр дүн. Өнцөг нь ${t}^\\circ$.", f"That uses the value of $\\cos 60^\\circ$. The angle is ${t}^\\circ$."))],
             (f"$\\angle SAO = {t}^\\circ$ нь хажуу ирмэг ба суурийн хоорондох өнцөг. $AO = {tx(e)} \\cdot {COS[t]} = {a}$. Зөв зургаан өнцөгтийн төвөөс орой хүртэлх зай талтай нь тэнцүү тул тал нь ${a}$.", f"$\\angle SAO = {t}^\\circ$ is the angle between the lateral edge and the base. $AO = {tx(e)} \\cdot {COS[t]} = {a}$. In a regular hexagon the centre is as far from a vertex as the side is long, so the side is ${a}$."),
             ("$O$ нь суурийн төв. $AO$ нь зургаан өнцөгтийн талтай ямар холбоотой вэ?", "$O$ is the centre of the base. How is $AO$ related to the side of the hexagon?"), [eq(f"{e}*cos({t}*pi/180)", a)],
             fig=poly3_fig(pts, fc, letters="ASO", extra=[seg("S", "O", **D_), seg("A", "O", **D_), ang("A", "S", "O", f"{t}°")], height=210))


@B.kind("compare", 2, [0, 1, 2])
def _(i):
    ks, size = (3, 4, 6), {}
    for k in ks:
        c = 1 / (2 * sp.sin(sp.pi / k))  # circumradius for side 1
        size[k] = (sp.sqrt(4 - c ** 2), sp.sqrt(4 + c ** 2), sp.sqrt(4 + sp.cos(sp.pi / k) ** 2))[i]
    order = sorted(ks, key=lambda k: float(size[k]))
    v = ("h", "\\ell", "m")[i]
    ch = lambda o, s=" < ": "$" + s.join(f"{v}_{k}" for k in o) + "$"
    given = [("суурийн тал нь ижил, хажуу ирмэг нь ижил", "have the same base side and the same lateral edge"), ("суурийн тал нь ижил, өндөр нь ижил", "have the same base side and the same height"), ("өндөр нь ижил, суурийг багтаасан тойргийн радиус нь ижил", "have the same height, and the circles through their base vertices have the same radius")][i]
    what = [("өндрүүд", "heights"), ("хажуу ирмэгүүд", "lateral edges"), ("хажуу талсын өндрүүд", "slant heights")][i]
    grow = ("Ижил $a$ талтай үед $R$ нь гурвалжинд $\\frac{a\\sqrt{3}}{3}$, квадратад $\\frac{a\\sqrt{2}}{2}$, зургаан өнцөгтөд $a$ болж өснө.", "For the same side $a$, $R$ grows: $\\frac{a\\sqrt{3}}{3}$ for the triangle, $\\frac{a\\sqrt{2}}{2}$ for the square, $a$ for the hexagon.")
    why = [(f"$h^2 = \\ell^2 - R^2$. {grow[0]} $R$ их байх тусам өндөр бага.", f"$h^2 = \\ell^2 - R^2$. {grow[1]} A larger $R$ gives a smaller height."),
           (f"$\\ell^2 = h^2 + R^2$. {grow[0]} $R$ их байх тусам ирмэг урт.", f"$\\ell^2 = h^2 + R^2$. {grow[1]} A larger $R$ gives a longer edge."),
           ("$m^2 = h^2 + r^2$. Ижил $R$ радиустай үед $r$ нь гурвалжинд $\\frac{R}{2}$, квадратад $\\frac{R\\sqrt{2}}{2}$, зургаан өнцөгтөд $\\frac{R\\sqrt{3}}{2}$ болж өснө. $r$ их байх тусам $m$ их.", "$m^2 = h^2 + r^2$. For the same $R$, $r$ grows: $\\frac{R}{2}$ for the triangle, $\\frac{R\\sqrt{2}}{2}$ for the square, $\\frac{R\\sqrt{3}}{2}$ for the hexagon. A larger $r$ gives a larger $m$.")][i]
    hint = [("Төвөөс суурийн орой хүртэлх зайг жишээрэй.", "Compare the distances from the centre to a vertex of the base."), ("Төвөөс суурийн тал хүртэлх зайг жишээрэй.", "Compare the distances from the centre to a side of the base.")][i == 2]
    s3 = ", ".join(f"${v}_{k}$" for k in ks)
    return P(f"Зөв гурвалжин, зөв дөрвөн өнцөгт, зөв зургаан өнцөгт гурван пирамидын {given[0]}. Тэдгээрийн {what[0]} харгалзан {s3}. Эдгээрийг багаас нь эхлэн $<$ тэмдгээр холбож бичээрэй.", f"A regular triangular, a regular square and a regular hexagonal pyramid {given[1]}. Their {what[1]} are {s3} in that order. Write these from smallest to largest, joined by $<$.",
             ch(order), [(ch(order[::-1]), "order", ("Дарааллыг яг эсрэгээр нь бичжээ.", "The order is exactly the wrong way round.")), (ch(ks, " = "), "order", ("Суурийн хэлбэр өөр тул төвөөс орой ба тал хүртэлх зай өөр өөр.", "The bases differ in shape, so the distances from the centre to a vertex and to a side differ too.")), (ch([order[1], order[0], order[2]]), "order")],
             why, hint, [f"{size[order[0]]} < {size[order[1]]}", f"{size[order[1]]} < {size[order[2]]}"])


@B.kind("find-the-mistake", 2, [(6, 4, 3, 5, "Сарнай", "Sarnai"), (10, 12, 5, 13, "Билгүүн", "Bilguun"), (16, 6, 8, 10, "Номин", "Nomin")])
def _(k, h, r, m, mn, en):
    a = k * R3
    pts, fc = pyramid3(3, float(a), h)
    same(dist(pts["S"], pts["M"]), m)
    bad = sp.sqrt(h * h + (a / 2) ** 2)
    rr = f"r = {F('a' + S3, 6)} = {F(tx(a) + X_ + S3, 6)} = {r}"
    return P(f"Зөв гурвалжин пирамидын суурийн тал ${tx(a)}$, өндөр ${h}$. {mn} хажуу талсын өндрийг $\\sqrt{{{h}^2 + {sq(a/2)}}} = {tx(bad)}$ гэж бодов. Алдааг засаж, хажуу талсын өндрийг олоорой.", f"A regular triangular pyramid has base side ${tx(a)}$ and height ${h}$. {en} worked out the slant height as $\\sqrt{{{h}^2 + {sq(a/2)}}} = {tx(bad)}$. Correct the mistake and find the slant height.",
             n(m), [(n(bad), "student"), (n(sp.sqrt(h * h + 4 * r * r)), "to-vertex", ("Төвөөс суурийн орой хүртэлх зайг авчээ. Энэ нь хажуу ирмэг.", "The distance to a vertex was used. That gives the lateral edge.")), (n(sp.sqrt(h * h + 9 * r * r)), "whole", ("Суурийн медианыг бүтнээр нь авчээ.", "The whole median of the base was used."))],
             (f"Талын хагас нь квадрат суурийн апофем. Суурийн тал $a$ бол гурвалжинд ${rr}$. $m = \\sqrt{{{h}^2 + {r}^2}} = {m}$.", f"Half the side is the apothem of a square base. For a triangle with side $a$, ${rr}$. $m = \\sqrt{{{h}^2 + {r}^2}} = {m}$."),
             ("Зөв гурвалжны төвөөс тал хүртэлх зай талын хагастай тэнцүү юу?", "Is the centre of an equilateral triangle half a side away from its sides?"), [eq(f"sqrt({h}**2+({a}*sqrt(3)/6)**2)", m)],
             fig=poly3_fig(pts, fc, letters="ABCSOM", extra=[seg("S", "O", **D_), seg("O", "M", **D_), seg("S", "M", color="accent"), ang("O", "S", "M", right=True)], height=200))


@B.kind("figure", 2, [(4, 60, 6), (3, 90, 6), (3, 90, 9)])
def _(k, t, e):
    a = 2 * e * sp.sin(sp.rad(t) / 2)
    c = sp.radsimp(a / (2 * sp.sin(sp.pi / k)))
    h = sp.sqrt(e * e - c ** 2)
    pts, fc = pyramid3(k, float(a), float(h))
    same(angle(pts["A"], pts["S"], pts["B"]), t), same(dist(pts["S"], pts["A"]), e)
    nm = {4: ("дөрвөн өнцөгт $SABCD$", "square pyramid $SABCD$"), 3: ("гурвалжин $SABC$", "triangular pyramid $SABC$")}[k]
    base = (f"$SAB$ гурвалжин зөв тул $AB = {e}$. Суурийн хагас диагональ $AO = {tx(c)}$.", f"The triangle $SAB$ is equilateral, so $AB = {e}$. Half the diagonal of the base is $AO = {tx(c)}$.") if t == 60 else (f"$SAB$ тэгш өнцөгт, адил хажуут тул $AB = {tx(a)}$. Зөв гурвалжны төвөөс орой хүртэлх зай $AO = {F('AB', S3)} = {tx(c)}$.", f"$SAB$ is a right isosceles triangle, so $AB = {tx(a)}$. The distance from the centre of the equilateral base to a vertex is $AO = {F('AB', S3)} = {tx(c)}$.")
    return P(f"Зөв {nm[0]} пирамидад $\\angle ASB = {t}^\\circ$, хажуу ирмэг ${e}$. Өндрийг олоорой. {RAD[0]}", f"In the regular {nm[1]}, $\\angle ASB = {t}^\\circ$ and the lateral edge is ${e}$. Find the height. {RAD[1]}",
             n(h), [(n(sp.sqrt(e * e - a * a / 4)), "slant", ("Энэ нь хажуу талсын өндөр, пирамидын өндөр биш.", "That is the slant height, not the height of the pyramid.")), *([(n(c), "halfway", ("Энэ нь суурийн төвөөс орой хүртэлх зай.", "That is the distance from the centre of the base to a vertex."))] if k == 3 else []), (n(a), "halfway", ("Энэ нь суурийн тал.", "That is the side of the base.")), (n(sp.sqrt(e * e + c ** 2)), "added")],
             tuple(b + f" $h = \\sqrt{{{e}^2 - {sq(c)}}} = {tx(h)}$." for b in base),
             ("Эхлээд $SAB$ талснаас суурийн талыг олоорой.", "Find the side of the base from the face $SAB$ first."), [eq(f"sqrt({e}**2 - ({a}/(2*sin(pi/{k})))**2)", h)],
             fig=poly3_fig(pts, fc, letters="ABCD"[:k] + "SO", extra=[seg("S", "O", **D_), seg("A", "O", **D_), ang("S", "A", "B", right=False)], height=210))


@B.kind("figure", 3, [(sp.Integer(6), sp.Integer(6), 90), (sp.Integer(6), 6 * R2, 60), (3 * R2, 2 * R3, 120)])
def _(a, e, t):
    h2 = sp.simplify(e * e - a * a / 2)
    assert h2 > 0
    d = sp.simplify(a * R2)
    pts, fc = pyramid3(4, float(a), float(sp.sqrt(h2)))
    same(angle(pts["A"], pts["S"], pts["C"]), t)
    half = ("Энэ нь $\\angle ASO$, асуусан өнцгийн хагас. $O$ нь суурийн төв.", "That is $\\angle ASO$, half of the angle asked for, with $O$ the centre of the base.")
    w = {90: [(45, *half), (60, "Энэ нь $\\angle ASB$. $AC$ нь $AB$-ээс урт.", "That is $\\angle ASB$. $AC$ is longer than $AB$."), (120, "$AC^2$ ба $SA^2 + SC^2$-ыг жишээрэй.", "Compare $AC^2$ with $SA^2 + SC^2$.")],
         60: [(30, *half), (90, "$AC^2$ нь $SA^2 + SC^2$-аас бага тул тэгш өнцөг биш.", "$AC^2$ is less than $SA^2 + SC^2$, so the angle is not right."), (45, "$SAC$ гурвалжны гурван талыг жишээрэй.", "Compare the three sides of the triangle $SAC$.")],
         120: [(60, *half), (30, "Энэ нь $\\angle SAC$.", "That is $\\angle SAC$."), (90, "$AC^2$ нь $SA^2 + SC^2$-аас их тул тэгш өнцөг биш.", "$AC^2$ is greater than $SA^2 + SC^2$, so the angle is not right.")]}[t]
    A2, E2 = sp.simplify(d * d), sp.simplify(e * e)
    cs = f"\\cos \\angle ASC = {F(f'{E2} + {E2} - {A2}', f'2{X_}{E2}')} = -{HALF}"
    end = {90: (f"$SA^2 + SC^2 = {E2} + {E2} = {A2} = AC^2$ тул $\\angle ASC = 90^\\circ$.", f"$SA^2 + SC^2 = {E2} + {E2} = {A2} = AC^2$, so $\\angle ASC = 90^\\circ$."),
           60: ("$SA = SC = AC$ тул $SAC$ зөв гурвалжин, $\\angle ASC = 60^\\circ$.", "$SA = SC = AC$, so $SAC$ is equilateral and $\\angle ASC = 60^\\circ$."),
           120: (f"Косинусын теоремоор ${cs}$ тул $\\angle ASC = 120^\\circ$.", f"By the law of cosines ${cs}$, so $\\angle ASC = 120^\\circ$.")}[t]
    return P(f"Зөв дөрвөн өнцөгт $SABCD$ пирамидын суурийн тал ${tx(a)}$, хажуу ирмэг ${tx(e)}$. $\\angle ASC$ хэдэн градус вэ?", f"The regular square pyramid $SABCD$ has base side ${tx(a)}$ and lateral edge ${tx(e)}$. How many degrees is $\\angle ASC$?",
             f"${t}^\\circ$", [(f"${v}^\\circ$", "angle", (x, y)) for v, x, y in w],
             (f"$AC = {tx(a)} \\cdot \\sqrt{{2}} = {tx(d)}$. {end[0]}", f"$AC = {tx(a)} \\cdot \\sqrt{{2}} = {tx(d)}$. {end[1]}"),
             ("$SAC$ гурвалжны гурван талыг мэдвэл өнцөг нь олдоно.", "Once the three sides of the triangle $SAC$ are known, so is the angle."), [eq(f"(2*({e})**2 - 2*({a})**2)/(2*({e})**2)", f"cos({t}*pi/180)")],
             fig=poly3_fig(pyramid3(4, float(a), float(sp.sqrt(h2)), turn=-120 if t == 120 else None)[0], fc, letters="ABCDS", extra=[seg("A", "C", **D_)], height=190))


@B.kind("explain", 3, [4, 5, 6])
def _(k):
    lim = 360 // k
    nm = {4: ("дөрвөн", "square"), 5: ("таван", "pentagonal"), 6: ("зургаан", "hexagonal")}[k]
    return P(f"Зөв {nm[0]} өнцөгт пирамидын хажуу талсуудын $S$ орой дээрх өнцөг бүр бүхэл тооны градустай. Энэ өнцөг хамгийн ихдээ хэдэн градус байж болох вэ?", f"In a regular {nm[1]} pyramid each lateral face has an angle at the apex $S$, and it is a whole number of degrees. What is the largest it can be?",
             f"${lim-1}^\\circ$", [(f"${lim}^\\circ$", "flat", (f"Тэгвэл ${k}$ өнцгийн нийлбэр $360^\\circ$ болж, пирамид хавтгайд дэлгэгдэнэ.", f"Then the ${k}$ angles add up to $360^\\circ$ and the pyramid is flat.")), (f"${180 // k}^\\circ$", "half", ("Орой дээрх өнцгүүдийн нийлбэрийн хязгаар $180^\\circ$ биш, $360^\\circ$.", "The limit for the sum of the angles at the apex is $360^\\circ$, not $180^\\circ$.")), (f"${180 * (k-2) // k}^\\circ$", "base-angle", ("Энэ нь суурийн өнцөг.", "That is an angle of the base.")), ("$60^\\circ$", "not-largest", ("Ийм пирамид байж болно, гэхдээ илүү их өнцөг ч боломжтой.", "Such a pyramid exists, but a larger angle is possible too."))],
             (f"Орой дээрх ${k}$ өнцөг тэнцүү бөгөөд нийлбэр нь $360^\\circ$-аас бага. $360^\\circ$ болбол талсууд нэг хавтгайд хэвтэнэ. Тиймээс нэг өнцөг $360^\\circ : {k} = {lim}^\\circ$-аас бага. Хамгийн их бүхэл утга ${lim-1}^\\circ$.", f"The ${k}$ angles at the apex are equal and add up to less than $360^\\circ$. At $360^\\circ$ the faces would lie flat. So each is less than $360^\\circ : {k} = {lim}^\\circ$. The largest whole value is ${lim-1}^\\circ$."),
             ("Пирамидыг оройгоос нь дарж хавтгай болгоход орой дээрх өнцгүүдийн нийлбэр хэд болох вэ?", "Push the apex down until the pyramid is flat. What do the angles at the apex add up to then?"), [f"{k}*{lim-1} < 360", f"{k}*{lim} >= 360"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Өндөр хаана буух вэ", "Where the height lands"),
         ("Томьёо бичихээс өмнө өндрийн суурь аль цэгт буухыг тогтоогоорой.", "Before any formula, decide where the foot of the height is."),
         ("Орой нь төвийн дээр биш, эсвэл төв нь өгөгдөөгүй пирамидыг бодох.", "Work with pyramids whose apex is not above the centre, or whose centre must first be found."),
         ("Хажуу ирмэгүүд тэнцүү бол өндөр суурийг багтаасан тойргийн төвд бууна. Хажуу талсын өндрүүд тэнцүү бөгөөд өндөр суурийн дотор буувал өндрийн суурь нь суурьт багтсан тойргийн төв байна. Хажуу ирмэг суурьт перпендикуляр бол тэр ирмэг нь өөрөө өндөр.",
          "If the lateral edges are equal, the height lands at the centre of the circle through the base vertices. If the heights of the lateral faces are equal and the foot is inside the base, it is the centre of the inscribed circle. If a lateral edge is perpendicular to the base, that edge is the height."))


@C.kind("explain", 1, [(30, 40, 110), (35, 55, 90), (50, 60, 70)])
def _(x, y, z):
    ws = [("гадна", "outside"), ("тал дээр", "on a side"), ("дотор", "inside")]
    i = 0 if z > 90 else 1 if z == 90 else 2
    assert x + y + z == 180
    base = ("Хажуу ирмэгүүд тэнцүү тул өндрийн суурь $A$, $B$, $C$-ээс тэнцүү зайд, өөрөөр хэлбэл суурийг багтаасан тойргийн төвд бууна. ", "The lateral edges are equal, so the foot of the height is equally far from $A$, $B$ and $C$: it is the centre of the circle through them. ")
    end = [(f"${z}^\\circ$ нь $90^\\circ$-аас их, гурвалжин мохоо өнцөгт. Ийм гурвалжинд энэ төв гадна байна.", f"${z}^\\circ$ is more than $90^\\circ$, so the triangle is obtuse. In such a triangle this centre is outside."),
           ("Гурвалжин тэгш өнцөгт. Ийм гурвалжинд энэ төв гипотенузын дундаж цэг тул тал дээр байна.", "The triangle is right-angled. In such a triangle this centre is the midpoint of the hypotenuse, so it is on a side."),
           ("Гурван өнцөг бүгд $90^\\circ$-аас бага, гурвалжин хурц өнцөгт. Ийм гурвалжинд энэ төв дотор байна.", "All three angles are less than $90^\\circ$, so the triangle is acute. In such a triangle this centre is inside.")][i]
    fb = [("Тэгвэл гурвалжин мохоо өнцөгт байх ёстой.", "For that the triangle would have to be obtuse."), ("Тэгвэл гурвалжин тэгш өнцөгт байх ёстой.", "For that the triangle would have to be right-angled."), ("Тэгвэл гурвалжин хурц өнцөгт байх ёстой.", "For that the triangle would have to be acute.")]
    return P(f"$SABC$ пирамидын хажуу ирмэгүүд тэнцүү. Суурийн өнцгүүд нь ${x}^\\circ$, ${y}^\\circ$, ${z}^\\circ$. Пирамидын өндрийн суурь $ABC$ гурвалжны хаана буух вэ? «дотор», «тал дээр», «гадна» гэсэн гурван хариултын нэгийг бичээрэй.", f"The lateral edges of the pyramid $SABC$ are equal. The angles of its base are ${x}^\\circ$, ${y}^\\circ$ and ${z}^\\circ$. Where is the foot of the height of the pyramid: inside the triangle $ABC$, on a side of it or outside it? Write one of the three answers: inside, on a side, outside.",
             ws[i], [*[(ws[j], "foot", fb[j]) for j in range(3) if j != i], (("гурвалжны орой дээр", "at a vertex of the triangle"), "foot", ("Тэгвэл тэр оройгоос гарсан хажуу ирмэг нь өндөр болж, бусад ирмэгээс богино болно.", "Then the lateral edge at that vertex would be the height, shorter than the other two."))],
             tuple(a + b for a, b in zip(base, end)), ("Гурван оройгоос тэнцүү зайтай цэг ямар тойргийн төв вэ?", "Of which circle is the point equally far from the three vertices the centre?"), [f"Eq({x}+{y}+{z}, 180)", [f"{z} > 90", f"Eq({z}, 90)", f"{z} < 90"][i]])


@C.kind("reverse", 1, [(10, 12, 6, 10), (13, 10, 9, 15), (17, 16, 8, 17)])
def _(s, b, h, d):
    k = int(sp.sqrt(s * s - (b // 2) ** 2))
    ar = b * d // 2
    co, si = cos(radians(20)), sin(radians(20))  # turned a little, so that A and C do not fall on one upright line
    pts = {"B": (-b / 2, 0, 0), "C": (b / 2, 0, 0), "A": (0, k, 0), "S": (0, k, h)}
    same(dist(pts["A"], pts["B"]), s), same(area(pts["S"], pts["B"], pts["C"]), ar)
    pic = {c: (x * co - y * si, x * si + y * co, z) for c, (x, y, z) in pts.items()}
    return P(f"$SABC$ пирамидын $SA$ ирмэг суурьт перпендикуляр, $AB = AC = {s}$, $BC = {b}$. $SBC$ талсын талбай ${ar}$. Пирамидын өндрийг олоорой.", f"In the pyramid $SABC$ the edge $SA$ is perpendicular to the base, $AB = AC = {s}$ and $BC = {b}$. The area of the face $SBC$ is ${ar}$. Find the height of the pyramid.",
             n(h), [(n(d), "halfway", ("Энэ нь $SBC$ талсын $S$-ээс буулгасан өндөр. Пирамидын өндөр нь $SA$.", "That is the height of the face $SBC$ from $S$. The height of the pyramid is $SA$.")), (n(k), "halfway", ("Энэ нь $A$-аас $BC$ хүртэлх зай.", "That is the distance from $A$ to $BC$.")), (n(d - k), "subtracted"), (n(sp.sqrt(d * d + k * k)), "added")],
             (f"$M$ нь $BC$-ийн дундаж цэг байг. $AB = AC$ тул $AM \\perp BC$, $AM = \\sqrt{{{s}^2 - {b//2}^2}} = {k}$. $SB = SC$ тул $SM \\perp BC$, $SM = 2 \\cdot {ar} : {b} = {d}$. $SA \\perp AM$ тул $SA = \\sqrt{{{d}^2 - {k}^2}} = {h}$.", f"Let $M$ be the midpoint of $BC$. $AB = AC$, so $AM \\perp BC$ and $AM = \\sqrt{{{s}^2 - {b//2}^2}} = {k}$. $SB = SC$, so $SM \\perp BC$ and $SM = 2 \\cdot {ar} : {b} = {d}$. $SA \\perp AM$, so $SA = \\sqrt{{{d}^2 - {k}^2}} = {h}$."),
             ("Талбайгаас нь $SBC$ талсын өндрийг олоорой. Тэр өндөр $BC$-ийн аль цэгт буух вэ?", "Find the height of the face $SBC$ from its area. At which point of $BC$ does it end?"), [f"Eq(sqrt((Rational(2*{ar},{b}))**2 - ({s}**2 - Rational({b},2)**2)), {h})"],
             fig=poly3_fig(pic, ["ABC", "SAB", "SBC", "SCA"], letters="ABCS", height=190))


@C.kind("figure", 2, [(6, 8, 45), (12, 16, 60), (18, 24, 30)])
def _(p, q, t):
    c = int(sp.sqrt(p * p + q * q))
    tg = {45: "1", 60: S3, 30: F(S3, 3)}[t]
    h = sp.radsimp(Q(c, 2) * sp.tan(sp.rad(t)))
    pts = {"C": (0, 0, 0), "A": (q, 0, 0), "B": (0, p, 0), "S": (q / 2, p / 2, float(h))}
    for v in "ABC":
        same(angle(pts["S"], pts[v], (q / 2, p / 2, 0)), t)
    return P(f"$SABC$ пирамидын суурь нь ${p}$ ба ${q}$ катеттай тэгш өнцөгт гурвалжин. Хажуу ирмэг бүр суурийн хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. Пирамидын өндрийг олоорой. {RAD[0]}", f"The base of the pyramid $SABC$ is a right triangle with legs ${p}$ and ${q}$. Every lateral edge makes an angle of ${t}^\\circ$ with the plane of the base. Find the height of the pyramid. {RAD[1]}",
             n(h), [(n(Q(c, 2) / sp.cos(sp.rad(t))), "edge", ("Энэ нь хажуу ирмэгийн урт.", "That is the length of a lateral edge.")), (n(2 * h), "whole", ("Гипотенузын хагасын оронд бүтэн гипотенузыг авчээ.", "The whole hypotenuse was used in place of half of it.")), (n(sp.radsimp(Q(p, 2) * sp.tan(sp.rad(t)))), "half-leg", ("Катетын хагасыг авчээ. Өндөр катетын дундаж цэгт буухгүй.", "Half a leg was used. The height does not land at the midpoint of a leg.")), *([(n(Q(c, 2)), "halfway", ("Энэ нь өндрийн сууриас суурийн орой хүртэлх зай.", "That is the distance from the foot of the height to a vertex of the base."))] if t != 45 else [])],
             (f"$O$ нь өндрийн суурь байг. $SO$ нь ерөнхий, хажуу ирмэгүүдийн налуу ижил тул $OA = OB = OC$. Тэгэхээр $O$ нь гипотенузын дундаж цэг. Гипотенуз $\\sqrt{{{p}^2 + {q}^2}} = {c}$, $OA = {c//2}$. $SO = OA \\cdot \\text{{tg}}\\,{t}^\\circ = {c//2} \\cdot {tg} = {tx(h)}$.", f"Let $O$ be the foot of the height. $SO$ is shared and the lateral edges are equally steep, so $OA = OB = OC$, and $O$ is the midpoint of the hypotenuse. The hypotenuse is $\\sqrt{{{p}^2 + {q}^2}} = {c}$ and $OA = {c//2}$. $SO = OA \\cdot \\text{{tan}}\\,{t}^\\circ = {c//2} \\cdot {tg} = {tx(h)}$."),
             ("Өнцгүүд тэнцүү бол өндрийн сууриас $A$, $B$, $C$ хүртэлх зайнууд ямар байх вэ?", "If the angles are equal, what can you say about the distances from the foot of the height to $A$, $B$ and $C$?"), [eq(f"sqrt({p}**2+{q}**2)/2*tan({t}*pi/180)", h)],
             fig=poly3_fig(pts, ["ABC", "SAB", "SBC", "SCA"], letters="ABCS", extra=[ang("C", "A", "B", right=True)], height=190))


@C.kind("multi-step", 2, [(9, 12, 4, 5), (15, 20, 12, 13), (24, 32, 15, 17)])
def _(p, q, h, d):
    c = int(sp.sqrt(p * p + q * q))
    r = (p + q - c) // 2
    pts = {"C": (0, 0, 0), "A": (q, 0, 0), "B": (0, p, 0), "S": (r, r, h)}
    ar, s = p * q // 2, (p + q + c) // 2
    t = s * d
    same(surf(pts, ["SAB", "SBC", "SCA"]), t)
    return P(f"Пирамидын суурь нь ${p}$, ${q}$, ${c}$ талтай гурвалжин, өндөр нь ${h}$. Өндрийн суурь гурвалжны дотор, гурван талаас нь тэнцүү зайд бууна. Хажуу гадаргуугийн талбайг олоорой.", f"The base of a pyramid is a triangle with sides ${p}$, ${q}$ and ${c}$, and its height is ${h}$. The height lands inside the triangle, equally far from its three sides. Find the lateral surface area.",
             n(t), [(n(s * h), "height", ("Талсын өндрийн оронд пирамидын өндрийг хэрэглэжээ.", "The height of the pyramid was used in place of the heights of the faces.")), (n(t + ar), "with-base"), (n(2 * t), "no-half"), (n(ar), "base-only", ("Энэ нь суурийн талбай.", "That is the area of the base."))],
             (f"Өндрийн суурь нь суурьт багтсан тойргийн төв. ${p}^2 + {q}^2 = {c}^2$ тул гурвалжин тэгш өнцөгт. Талбай ${ar}$, хагас периметр ${s}$, багтсан тойргийн радиус $r = {F(ar, s)} = {r}$. Гурван хажуу талсын өндөр бүгд $\\sqrt{{{h}^2 + {r}^2}} = {d}$. Хажуу гадаргуу ${HALF} \\cdot ({p} + {q} + {c}) \\cdot {d} = {t}$.", f"The foot of the height is the centre of the inscribed circle. ${p}^2 + {q}^2 = {c}^2$, so the triangle is right-angled. Its area is ${ar}$, half its perimeter ${s}$, and the radius of the inscribed circle is $r = {F(ar, s)} = {r}$. The heights of the three lateral faces are all $\\sqrt{{{h}^2 + {r}^2}} = {d}$. The lateral surface is ${HALF} \\cdot ({p} + {q} + {c}) \\cdot {d} = {t}$."),
             ("Гурвалжны гурван талаас тэнцүү зайтай дотор цэг ямар тойргийн төв вэ?", "Of which circle is the inner point equally far from the three sides the centre?"), [f"Eq(Rational({p}+{q}+{c},2)*sqrt({h}**2 + (Rational({p}*{q},2)/Rational({p}+{q}+{c},2))**2), {t})"])


@C.kind("explain", 3, [0, 1, 2])
def _(i):
    base = [("параллелограмм", "parallelogram"), ("ромбо", "rhombus"), ("трапец", "trapezoid")]
    ans = [("тэгш өнцөгт", "rectangle"), ("квадрат", "square"), ("адил хажуут трапец", "isosceles trapezoid")][i]
    cyc = ("Хажуу ирмэгүүд тэнцүү бол өндрийн суурь суурийн дөрвөн оройгоос тэнцүү зайтай, өөрөөр хэлбэл суурь тойрогт багтана. Тойрогт багтсан дөрвөн өнцөгтийн эсрэг өнцгүүдийн нийлбэр $180^\\circ$. ", "If the lateral edges are equal, the foot of the height is equally far from the four vertices, so the base fits in a circle. Opposite angles of such a quadrilateral add up to $180^\\circ$. ")
    tail = [("Параллелограммын эсрэг өнцгүүд тэнцүү тул тус бүр $90^\\circ$: тэгш өнцөгт.", "Opposite angles of a parallelogram are equal, so each is $90^\\circ$: a rectangle."), ("Ромбын эсрэг өнцгүүд тэнцүү тул тус бүр $90^\\circ$, талууд нь тэнцүү: квадрат.", "Opposite angles of a rhombus are equal, so each is $90^\\circ$, and the sides are equal: a square."), ("Трапецын хажуу тал дээрх өнцгүүдийн нийлбэр бас $180^\\circ$ тул суурь дээрх өнцгүүд нь тэнцүү: адил хажуут трапец.", "The two angles along a leg of a trapezoid also add up to $180^\\circ$, so the base angles are equal: an isosceles trapezoid.")][i]
    any_ = ((f"ямар ч {base[i][0]}", f"any {base[i][1]}"), "any", ("Суурийн дөрвөн орой нэг цэгээс тэнцүү зайтай байх ёстой. Энэ нь үргэлж биелэхгүй.", "The four vertices of the base must be equally far from one point. That does not always hold."))
    given = lambda k, j: (base[k], "not-cyclic", (f"Суурь нь {base[j][0]} гэж өгсөн.", f"The base is given as a {base[j][1]}."))
    w = [[any_, (base[1], "not-cyclic", ("Квадрат биш ромбын диагоналиуд тэнцүү биш тул төвөөс оройнууд хүртэлх зай өөр.", "The diagonals of a rhombus that is not a square differ, so its vertices are not equally far from the centre.")), given(2, 0)],
         [any_, (("$60^\\circ$ өнцөгтэй ромбо", "a rhombus with a $60^\\circ$ angle"), "not-cyclic", ("Ийм ромбын диагоналиуд тэнцүү биш.", "The diagonals of such a rhombus are not equal.")), given(2, 1)],
         [any_, (("тэгш өнцөгт трапец", "right trapezoid"), "not-cyclic", ("Нэг хажуу тал нь суурьтай тэгш, нөгөө нь тэгш биш өнцөг үүсгэвэл трапец тойрогт багтахгүй.", "A trapezoid with one upright and one slanted leg does not fit in a circle.")), given(0, 2)]][i]
    return P(f"Пирамидын бүх хажуу ирмэг тэнцүү, суурь нь {base[i][0]}. Ийм {base[i][0]} заавал ямар тусгай дүрс байх вэ? Нэрийг нь бичээрэй.", f"All the lateral edges of a pyramid are equal and its base is a {base[i][1]}. What special {base[i][1]} must the base be? Write its name.",
             ans, w, tuple(a + b for a, b in zip(cyc, tail)), ("Өндрийн сууриас суурийн орой бүр хүртэлх зайг жишээрэй.", "Compare the distances from the foot of the height to the vertices of the base."), None)


@C.kind("figure", 3, [3, 6, 9])
def _(d):
    a = d * R2
    h, c = sp.radsimp(a * R6 / 3), sp.radsimp(a / R3)
    pts, fc = pyramid3(3, float(a), float(h))
    pts |= {"K": pts["M"], "L": mix(pts["S"], pts["C"], 0.5)}
    same(dist(pts["K"], pts["L"]), d), same(dist(pts["S"], pts["A"]), a)
    a2 = 2 * d * d
    return P(f"$SABC$ нь зөв тетраэдр, өөрөөр хэлбэл бүх талс нь зөв гурвалжин байх пирамид. $K$ ба $L$ нь $AB$ ба $SC$ ирмэгийн дундаж цэг, $KL = {d}$. Тетраэдрийн өндрийг олоорой. {RAD[0]}", f"$SABC$ is a regular tetrahedron, a pyramid whose faces are all equilateral triangles. $K$ and $L$ are the midpoints of the edges $AB$ and $SC$, and $KL = {d}$. Find the height of the tetrahedron. {RAD[1]}",
             n(h), [(n(a), "halfway", ("Энэ нь тетраэдрийн ирмэг.", "That is the edge of the tetrahedron.")), (n(sp.radsimp(a * R3 / 2)), "slant", ("Энэ нь талсын өндөр $CK$.", "That is $CK$, the height of a face.")), (n(c), "halfway", ("Энэ нь суурийн төвөөс орой хүртэлх зай.", "That is the distance from the centre of the base to a vertex.")), (n(sp.sqrt(a2 + Q(a2, 3))), "added")],
             (f"Ирмэгийг $a$ гэе. $SKC$ гурвалжинд $SK = CK = {F('a' + S3, 2)}$ тул $KL \\perp SC$. $KL^2 = {F('3a^2', 4)} - {F('a^2', 4)} = {F('a^2', 2)}$, эндээс $a^2 = 2 \\cdot {d}^2 = {a2}$. Суурийн төвөөс орой хүртэлх зайн квадрат ${F('a^2', 3)} = {a2//3}$. $h = \\sqrt{{{a2} - {a2//3}}} = {tx(h)}$.", f"Let the edge be $a$. In the triangle $SKC$, $SK = CK = {F('a' + S3, 2)}$, so $KL \\perp SC$. $KL^2 = {F('3a^2', 4)} - {F('a^2', 4)} = {F('a^2', 2)}$, which gives $a^2 = 2 \\cdot {d}^2 = {a2}$. The square of the distance from the centre of the base to a vertex is ${F('a^2', 3)} = {a2//3}$. $h = \\sqrt{{{a2} - {a2//3}}} = {tx(h)}$."),
             ("Эхлээд $SKC$ гурвалжнаас ирмэгийг олоорой.", "Find the edge from the triangle $SKC$ first."), [eq(f"sqrt((sqrt(2)*{d})**2 - (sqrt(2)*{d}/sqrt(3))**2)", h)],
             fig=poly3_fig(pts, fc, letters="ABCSKL", extra=[seg("K", "L", color="accent", **D_)], height=210))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Гадаргуугийн талбай", "Surface area"),
         ("Талс бүрийн жинхэнэ өндрийг олоод, аль талсууд тэнцүү болохыг шалгаарай.", "Find the true height of each face and check which faces are equal."),
         ("Пирамидын хажуу ба бүтэн гадаргууг олж, дэлгээс, өнцгөөр бодох.", "Find lateral and total surface, also from a net or an angle."),
         ("Зөв пирамидад $S_{\\text{хаж}} = \\frac{1}{2}Pm$, $P$ нь суурийн периметр, $m$ нь хажуу талсын өндөр. Бүтэн гадаргуу нь үүн дээр нэг суурийг нэмсэн нь. Зөв биш пирамидад талс бүрийг тусад нь бодно.",
          "In a regular pyramid $S_{\\text{lat}} = \\frac{1}{2}Pm$, with $P$ the perimeter of the base and $m$ the slant height. The total surface adds one base. If the pyramid is not regular, work out each face separately."))


@D.kind("figure", 1, [(10, 13, 12), (16, 17, 15), (14, 25, 24)])
def _(a, e, m):
    pts, fc = pyramid3(6, a, sqrt(e * e - a * a))
    s = 3 * a * m
    same(surf(pts, fc[1:]), s)
    return P(f"Зөв зургаан өнцөгт пирамидын суурийн тал ${a}$, хажуу ирмэг ${e}$. Хажуу гадаргуугийн талбайг олоорой.", f"A regular hexagonal pyramid has base side ${a}$ and lateral edge ${e}$. Find its lateral surface area.",
             n(s), [(n(3 * a * e), "edge-as-slant"), (n(6 * a * m), "no-half"), (n(Q(a * m, 2)), "one-face")],
             (f"Хажуу талс нь ${e}$, ${e}$, ${a}$ талтай адил хажуут гурвалжин. Өндөр нь $m = \\sqrt{{{e}^2 - {a//2}^2}} = {m}$. $6 \\cdot {HALF} \\cdot {a} \\cdot {m} = {s}$.", f"A lateral face is an isosceles triangle with sides ${e}$, ${e}$, ${a}$. Its height is $m = \\sqrt{{{e}^2 - {a//2}^2}} = {m}$. $6 \\cdot {HALF} \\cdot {a} \\cdot {m} = {s}$."),
             ("Нэг хажуу талсыг дангаар нь зурж, өндрийг нь олоорой.", "Draw one lateral face by itself and find its height."), [f"Eq(6*Rational(1,2)*{a}*sqrt({e}**2-Rational({a},2)**2), {s})", f"{e} > {a}"],
             fig=poly3_fig(pts, fc, labels={("A", "B"): str(a)}, height=190))


@D.kind("figure", 2, [(3, 4, 5), (5, 12, 13), (8, 6, 10)])
def _(a, h, c):
    pts = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0), "S": (0, 0, h)}
    fc = ["ABCD", "SAB", "SBC", "SCD", "SDA"]
    t = a * a + a * h + a * c
    same(surf(pts, fc), t)
    return P(f"$SABCD$ пирамидын суурь нь ${a}$ талтай квадрат. $SA$ ирмэг суурьт перпендикуляр, $SA = {h}$. Бүтэн гадаргуугийн талбайг олоорой.", f"The base of the pyramid $SABCD$ is a square with side ${a}$. The edge $SA$ is perpendicular to the base and $SA = {h}$. Find the total surface area.",
             n(t), [(n(a * a + 2 * a * h), "all-equal", ("Дөрвөн талсыг бүгдийг нь $SAB$-тэй тэнцүү гэж үзжээ.", "All four faces were taken equal to $SAB$.")), (n(a * h + a * c), "side-only"), (n(a * a + 2 * a * c), "all-equal", ("Дөрвөн талсыг бүгдийг нь $SBC$-тэй тэнцүү гэж үзжээ.", "All four faces were taken equal to $SBC$.")), (n(a * a + 2 * (a * h + a * c)), "no-half")],
             (f"$SAB$, $SAD$ нь ${a}$ ба ${h}$ катеттай, хоёулаа нийлээд ${a} \\cdot {h} = {a*h}$. $SB = \\sqrt{{{a}^2 + {h}^2}} = {c}$ бөгөөд $BC \\perp SB$ тул $SBC$, $SCD$ хоёр нийлээд ${a} \\cdot {c} = {a*c}$. Суурь ${a*a}$. Нийт ${a*h} + {a*c} + {a*a} = {t}$.", f"$SAB$ and $SAD$ have legs ${a}$ and ${h}$, together ${a} \\cdot {h} = {a*h}$. $SB = \\sqrt{{{a}^2 + {h}^2}} = {c}$ and $BC \\perp SB$, so $SBC$ and $SCD$ together have ${a} \\cdot {c} = {a*c}$. The base is ${a*a}$. In all ${a*h} + {a*c} + {a*a} = {t}$."),
             ("Дөрвөн хажуу талс хос хосоороо тэнцүү. $SBC$ талсад аль өнцөг тэгш вэ?", "The four lateral faces come in two equal pairs. Which angle of $SBC$ is right?"), [f"Eq({a}**2 + 2*Rational({a}*{h},2) + 2*Rational(1,2)*{a}*sqrt({a}**2+{h}**2), {t})"],
             fig=poly3_fig(pts, fc, letters="ABCDS", labels={("A", "B"): str(a), ("S", "A"): str(h)}, extra=[ang("A", "S", "B", right=True)], height=200))


@D.kind("figure", 2, [(18, 10, 12, 13, 15), (30, 12, 8, 10, 17), (32, 10, 12, 13, 20)])
def _(a, b, h, p, q):
    pts = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, b, 0), "D": (0, b, 0), "S": (a / 2, b / 2, h), "O": (a / 2, b / 2, 0)}
    fc = ["ABCD", "SAB", "SBC", "SCD", "SDA"]
    s = a * p + b * q
    same(surf(pts, fc[1:]), s)
    return P(f"Пирамидын суурь нь ${a} \\times {b}$ хэмжээтэй тэгш өнцөгт. Өндөр ${h}$ бөгөөд суурийн диагоналиудын огтлолцлын $O$ цэгт бууна. Хажуу гадаргуугийн талбайг олоорой.", f"The base of a pyramid is a rectangle measuring ${a} \\times {b}$. The height is ${h}$ and lands at the point $O$ where the diagonals of the base meet. Find the lateral surface area.",
             n(s), [(n(a * q + b * p), "swapped", ("Талсын өндрүүдийг солин хэрэглэжээ. Урт тал руу буух өндөр суурийн богино талын хагасаар олдоно.", "The heights of the faces were swapped. The one that lands on the long side comes from half the short side.")), (n((a + b) * h), "height", ("Талсын өндрийн оронд пирамидын өндрийг хэрэглэжээ.", "The height of the pyramid was used in place of the heights of the faces.")), (n(s + a * b), "with-base")],
             (f"${a}$ урттай тал руу буух талсын өндөр $\\sqrt{{{h}^2 + {b//2}^2}} = {p}$, ${b}$ урттай тал руу буух нь $\\sqrt{{{h}^2 + {a//2}^2}} = {q}$. Хоёр хос талс: ${a} \\cdot {p} + {b} \\cdot {q} = {a*p} + {b*q} = {s}$.", f"The face height to the side of length ${a}$ is $\\sqrt{{{h}^2 + {b//2}^2}} = {p}$, and to the side of length ${b}$ it is $\\sqrt{{{h}^2 + {a//2}^2}} = {q}$. The two pairs of faces give ${a} \\cdot {p} + {b} \\cdot {q} = {a*p} + {b*q} = {s}$."),
             ("Хажуу талсын өндөр хоёр янз байна. $O$-оос тал бүр хүртэлх зайг олоорой.", "There are two different face heights. Find how far $O$ is from each side."), [f"Eq({a}*sqrt({h}**2+Rational({b},2)**2) + {b}*sqrt({h}**2+Rational({a},2)**2), {s})"],
             fig=poly3_fig(pts, fc, letters="SO", labels={("A", "B"): str(a), ("B", "C"): str(b)}, extra=[seg("S", "O", **D_), seg("A", "C", **D_), seg("B", "D", **D_)], height=180))


@D.kind("modelling", 2, [(12, Q(5, 2), Q(13, 2), 40), (6, 4, 5, 25), (8, 3, 5, 30)])
def _(a, h, m, c):
    s = 2 * a * Q(m)
    same(sqrt(float(h) ** 2 + a * a / 4), m)
    up = lambda v: int(sp.ceiling(Q(v)))
    t, q = up(2 * s / c), 2 * s / c
    hh, mm = d1(h), d1(m)
    return P(f"Цамхгийн төмөр дээвэр нь ${a}$ м суурийн талтай, ${hh}$ м өндөр зөв дөрвөн өнцөгт пирамид хэлбэртэй. Дээврийн гаднах дөрвөн талсыг $2$ давхар будна. Нэг лааз будаг ${c}$ м² талбайг нэг давхар будахад хүрнэ. Хамгийн багадаа хэдэн бүтэн лааз авах вэ?", f"The metal roof of a tower is a regular square pyramid with base side ${a}$ m and height ${hh}$ m. Its four outer faces get $2$ coats of paint. One tin of paint covers ${c}$ m² with one coat. What is the smallest number of whole tins to buy?",
             n(t), [(n(up(s / c)), "one-coat", ("Нэг давхар будахад хүрэх тоо. Хоёр давхар будна.", "That is enough for one coat. There are two.")), (n(t - 1), "rounded-down", ("Доош тоймлосон тул будаг дутна.", "That was rounded down, so the paint runs out.")), (n(up(2 * (s + a * a) / c)), "with-base", ("Дээврийн доод суурийг будахгүй.", "The bottom of the roof is not painted."))],
             (f"Хажуу талсын өндөр $\\sqrt{{{hh}^2 + {a//2}^2}} = {mm}$ м. Дөрвөн талс ${HALF} \\cdot {4*a} \\cdot {mm} = {rat(s)}$ м², хоёр давхарт ${rat(2*s)}$ м². ${rat(2*s)} : {c}$ нь {W(t-1, 'abl')} их, {W(t, 'abl')} бага тул ${t}$ лааз хэрэгтэй.", f"The slant height is $\\sqrt{{{hh}^2 + {a//2}^2}} = {mm}$ m. The four faces have ${HALF} \\cdot {4*a} \\cdot {mm} = {rat(s)}$ m², and two coats need ${rat(2*s)}$ m². ${rat(2*s)} : {c}$ is more than ${t-1}$ and less than ${t}$, so ${t}$ tins are needed."),
             ("Эхлээд дээврийн хажуу талсын өндрийг олоорой.", "Find the slant height of the roof first."), [f"Eq(ceiling(2*2*{a}*sqrt(Rational('{hh}')**2+Rational({a},2)**2)/{c}), {t})", f"Rational({q.p},{q.q}) < {t}", f"Rational({q.p},{q.q}) > {t-1}"])


@D.kind("figure", 2, [12, 18, 24])
def _(L):
    a = L // 2
    h = a * R6 / 3
    pts, _f = pyramid3(3, a, float(h))
    same(dist(pts["S"], pts["A"]), a)
    H = L * sqrt(3) / 2
    f = geo_fig({"A": (0, 0), "B": (L, 0), "C": (L / 2, H), "K": (L / 2, 0), "M": (3 * L / 4, H / 2), "N": (L / 4, H / 2)},
                [*[seg(p, q) for p, q in ("AK", "KB", "BM", "MC", "CN", "NA")], *[seg(p, q, color="accent", **D_) for p, q in ("KM", "MN", "NK")]], show="ABCKMN", height=180)
    return P(f"${L}$ талтай зөв $ABC$ гурвалжин цаасыг талуудынх нь $K$, $M$, $N$ дундаж цэгийг холбосон тасархай шугамуудаар нугалж пирамид хийв. Пирамидын өндрийг олоорой. {RAD[0]}", f"A sheet of paper is an equilateral triangle $ABC$ with side ${L}$. It is folded along the dashed lines joining the midpoints $K$, $M$, $N$ of its sides to make a pyramid. Find the height of the pyramid. {RAD[1]}",
             n(h), [(n(2 * h), "whole-side", (f"Пирамидын ирмэгийг ${L}$ гэж авчээ. Нугалсны дараа ирмэг хоёр дахин богино.", f"The edge of the pyramid was taken as ${L}$. After folding it is half as long.")), (n(a * R3 / 2), "slant", ("Энэ нь талсын өндөр.", "That is the height of a face.")), (n(a * R3 / 3), "halfway", ("Энэ нь суурийн төвөөс орой хүртэлх зай.", "That is the distance from the centre of the base to a vertex."))],
             (f"Дөрвөн тэнцүү зөв гурвалжин гарах тул бүх ирмэг ${L} : 2 = {a}$, энэ нь зөв тетраэдр. Суурийн төвөөс орой хүртэлх зай ${F(a, S3)}$. $h = \\sqrt{{{a}^2 - {a*a//3}}} = \\sqrt{{{a*a*2//3}}} = {tx(h)}$.", f"Four equal equilateral triangles appear, so every edge is ${L} : 2 = {a}$: a regular tetrahedron. The centre of the base is ${F(a, S3)}$ from each vertex. $h = \\sqrt{{{a}^2 - {a*a//3}}} = \\sqrt{{{a*a*2//3}}} = {tx(h)}$."),
             ("Нугалсны дараа $A$, $B$, $C$ гурван орой нэг цэгт нийлнэ. Ирмэг бүр хэд болох вэ?", "After folding, $A$, $B$ and $C$ meet at one point. How long is each edge?"), [eq(f"sqrt({a}**2 - ({a}/sqrt(3))**2)", h)], fig=f)


@D.kind("figure", 3, [(6, 60, 15), (3, 45, 8), (4, 30, 9)])
def _(k, t, b):
    s = sp.radsimp(b / sp.cos(sp.rad(t)))
    a = sqrt(4 * b * tan(radians(180 / k)) / k)
    r = a / 2 / tan(radians(180 / k))
    pts, fc = pyramid3(k, a, r * tan(radians(t)))
    same(surf(pts, fc[:1]), b), same(surf(pts, fc[1:]), s), same(angle(pts["S"], pts["M"], pts["O"]), t)
    nm = {6: HX, 3: TR, 4: SQ}[k]
    tot = f"${tx(b + s)}$" if s.is_Rational else f"${b} + {tx(s)}$"
    return P(f"{nm[0]} пирамидын суурийн талбай ${b}$. $M$ нь суурийн талын дундаж цэг, $O$ нь суурийн төв, $\\angle SMO = {t}^\\circ$. Хажуу гадаргуугийн талбайг олоорой. {RAD[0]}", f"The base of a {nm[1]} pyramid has area ${b}$. $M$ is the midpoint of a base side, $O$ is the centre of the base, and $\\angle SMO = {t}^\\circ$. Find the lateral surface area. {RAD[1]}",
             n(s), [(n(b * sp.cos(sp.rad(t))), "multiplied", ("Суурийн талбайг косинусаар үржүүлжээ. Хажуу гадаргуу сууриас их байх ёстой.", "The base area was multiplied by the cosine. The lateral surface must be larger than the base.")), (n(b / sp.sin(sp.rad(t))), "sine", ("$OM = SM \\cdot \\cos \\angle SMO$ тул синус биш, косинус хэрэгтэй.", "$OM = SM \\cdot \\cos \\angle SMO$, so the cosine is needed, not the sine.")), (tot, "with-base"), (n(b), "equal", ("Налуу талсууд суурь дээрх проекцоосоо том.", "The sloping faces are larger than their projections on the base."))],
             (f"$SM = m$, $OM = r$, суурийн периметр $P$ байг. $r = m\\cos {t}^\\circ$ тул суурийн талбай ${HALF}Pr = {HALF}Pm \\cdot \\cos {t}^\\circ$, өөрөөр хэлбэл хажуу гадаргуу ба ${COS[t]}$ хоёрын үржвэртэй тэнцүү. Хажуу гадаргуу ${b} : {COS[t]} = {tx(s)}$.", f"Let $SM = m$, $OM = r$ and let $P$ be the perimeter of the base. As $r = m\\cos {t}^\\circ$, the base area is ${HALF}Pr = {HALF}Pm \\cdot \\cos {t}^\\circ$, that is, the lateral surface times ${COS[t]}$. The lateral surface is ${b} : {COS[t]} = {tx(s)}$."),
             ("Талыг олох шаардлагагүй. Нэг хажуу талсыг түүний доорх суурийн хэсэгтэй жишээрэй.", "There is no need for the side. Compare one lateral face with the part of the base below it."), [eq(f"{b}/cos({t}*pi/180)", s)],
             fig=poly3_fig(pts, fc, letters="SOM", extra=[seg("S", "O", **D_), seg("O", "M", **D_), seg("S", "M", color="accent"), ang("M", "S", "O")], height=200))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Эзэлхүүн", "Volume"),
         ("Аль талсыг суурь болговол өндөр нь шууд мэдэгдэхийг бодоорой.", "Think which face, taken as the base, makes the height easiest to see."),
         ("Пирамидын эзэлхүүнийг тохиромжтой суурь, жинхэнэ өндрөөр олох, хэсгүүдийг жиших.", "Find a pyramid's volume from a convenient base and the true height, and compare parts."),
         ("$V = \\frac{1}{3}Bh$. $B$ нь суурь болгосон талсын талбай, $h$ нь түүн рүү эсрэг оройгоос буулгасан перпендикуляр.", "$V = \\frac{1}{3}Bh$. $B$ is the area of the face taken as the base, and $h$ is the perpendicular to it from the opposite vertex."))


@E.kind("figure", 1, [(54, (0.55, 0.3)), (120, (0.65, 0.4)), (84, (0.45, 0.35))])
def _(v, k):
    p, f = cube(1)
    p["K"] = (*k, 1)
    same(vol(p["K"], p["A"], p["B"], p["C"]), 1 / 6)
    x = v // 6
    big = {c: tuple(4 * t for t in q) for c, q in p.items()}
    vv = f"{THIRD}{X_}{F('a^2', 2)}{X_}a = {F('a^3', 6)} = {v} : 6 = {x}"
    return P(f"$ABCDA_1B_1C_1D_1$ кубын эзэлхүүн ${v}$. $K$ нь $A_1B_1C_1D_1$ талсын дурын цэг. $K$ оройтой, $ABC$ гурвалжин суурьтай пирамидын эзэлхүүнийг олоорой.", f"The cube $ABCDA_1B_1C_1D_1$ has volume ${v}$. $K$ is any point of the face $A_1B_1C_1D_1$. Find the volume of the pyramid with apex $K$ and base the triangle $ABC$.",
             n(x), [(n(Q(v, 3)), "whole-base", ("Энэ нь $ABCD$ бүтэн квадрат суурьтай пирамидын эзэлхүүн.", "That is the pyramid on the whole square $ABCD$.")), (n(Q(v, 2)), "no-third"), (n(Q(v, 4)), "quarter", ("$\\frac{1}{3}$ ба $\\frac{1}{2}$-ийн үржвэр $\\frac{1}{4}$ биш.", "The product of $\\frac{1}{3}$ and $\\frac{1}{2}$ is not $\\frac{1}{4}$."))],
             (f"$K$ хаана ч байсан суурийн хавтгай хүртэлх зай нь кубын ирмэг $a$. $ABC$-ийн талбай ${F('a^2', 2)}$. $V = {vv}$.", f"Wherever $K$ is, its distance from the base is the edge $a$ of the cube. The area of $ABC$ is ${F('a^2', 2)}$. $V = {vv}$."),
             ("$K$ цэг дээд талсаар хөдлөхөд пирамидын өндөр өөрчлөгдөх үү?", "Does the height of the pyramid change when $K$ moves about the upper face?"), [f"Eq(Rational(1,3)*Rational(1,2)*{v}, {x})"],
             fig=poly3_fig(big, f, letters={**CL, "K": "K"}, extra=[polygon("A", "B", "C", fill=True), seg("A", "C", **D_), *[seg("K", c, color="accent", **D_) for c in "ABC"]], height=200))


@E.kind("figure", 1, [(6, 10, 8), (4, 5, 3), (5, 13, 12)])
def _(a, e, h):
    pts, fc = pyramid3(6, a, h)
    same(dist(pts["S"], pts["A"]), e)
    b = 3 * a * a * R3 / 2
    v = b * h / 3
    st = f"B = 6{X_}{F(f'{a}^2{S3}', 4)} = {tx(b)}"
    return P(f"Зөв зургаан өнцөгт пирамидын суурийн тал ${a}$, хажуу ирмэг ${e}$. Эзэлхүүнийг олоорой. {RAD[0]}", f"A regular hexagonal pyramid has base side ${a}$ and lateral edge ${e}$. Find its volume. {RAD[1]}",
             n(v), [(n(3 * v), "no-third"), (n(b * e / 3), "edge-as-height"), (n(v / 6), "one-part", ("Суурийг бүрдүүлэх зургаан гурвалжны зөвхөн нэгийг нь авчээ.", "Only one of the six triangles of the base was used."))],
             (f"Зургаан өнцөгтийн төвөөс орой хүртэлх зай ${a}$ тул $h = \\sqrt{{{e}^2 - {a}^2}} = {h}$. ${st}$. $V = {THIRD} \\cdot {tx(b)} \\cdot {h} = {tx(v)}$.", f"In a regular hexagon the centre is ${a}$ from each vertex, so $h = \\sqrt{{{e}^2 - {a}^2}} = {h}$. ${st}$. $V = {THIRD} \\cdot {tx(b)} \\cdot {h} = {tx(v)}$."),
             ("Суурийг төвөөс нь зургаан зөв гурвалжин болгон хуваагаарай.", "Cut the base into six equilateral triangles from its centre."), [eq(f"Rational(1,3)*6*sqrt(3)/4*{a}**2*sqrt({e}**2-{a}**2)", v)],
             fig=poly3_fig(pts, fc, labels={("A", "B"): str(a)}, extra=[seg("S", "O", **D_), seg("A", "D", **D_), seg("B", "E", **D_), seg("C", "F", **D_)], height=200))


@E.kind("modelling", 2, [(12, 10, 8, 6, 10), (9, 8, 6, 6, 6), (15, 8, 12, 10, 5)])
def _(a, h, p, q, x):
    v = a * a * h // 3
    return P(f"Оройгоороо доош харсан пирамид хэлбэртэй савны ам нь ${a}$ см талтай квадрат, гүн нь ${h}$ см. Савыг усаар дүүргээд, ёроол нь ${p} \\times {q}$ см, өндөр нь $20$ см хоосон хайрцагт бүгдийг юүлэв. Хайрцагт ус хэдэн см гүн болох вэ?", f"A vessel is a pyramid with its apex pointing down. Its opening is a square with side ${a}$ cm and it is ${h}$ cm deep. It is filled with water and emptied into an empty box with a floor of ${p} \\times {q}$ cm and a height of $20$ cm. How many centimetres deep is the water in the box?",
             n(x), [(n(3 * x), "no-third"), (n(Q(x, 3)), "third-twice", ("$\\frac{1}{3}$-ийг хоёр удаа хэрэглэжээ. Хайрцаг бол призм.", "The $\\frac{1}{3}$ was used twice. The box is a prism.")), (n(v), "halfway", ("Энэ нь усны эзэлхүүн, см³-ээр.", "That is the volume of the water in cm³."))],
             (f"Усны эзэлхүүн $V = {THIRD} \\cdot {a}^2 \\cdot {h} = {v}$ см³. Хайрцгийн ёроол ${p} \\cdot {q} = {p*q}$ см². Гүн ${v} : {p*q} = {x}$ см.", f"The volume of the water is $V = {THIRD} \\cdot {a}^2 \\cdot {h} = {v}$ cm³. The floor of the box is ${p} \\cdot {q} = {p*q}$ cm². The depth is ${v} : {p*q} = {x}$ cm."),
             ("Юүлэхэд усны эзэлхүүн өөрчлөгдөхгүй.", "Pouring does not change the volume of the water."), [f"Eq(Rational({a}**2*{h},3)/({p}*{q}), {x})", f"{x} < 20"])


@E.kind("find-the-mistake", 2, [(6, 4, 2, "Тэмүүлэн", "Temuulen"), (12, 7, 1, "Анужин", "Anujin"), (18, 12, 6, "Энхтуяа", "Enkhtuya")])
def _(a, e, h, mn, en):
    pts, fc = pyramid3(3, a, h)
    same(dist(pts["S"], pts["A"]), e)
    b = a * a * R3 / 4
    v, c = b * h / 3, a * R3 / 3
    bad = sp.sqrt(e * e - Q(a, 2) ** 2)
    rr = f"R = {F(f'{a}{S3}', 3)} = {tx(c)}"
    return P(f"Зөв гурвалжин пирамидын суурийн тал ${a}$, хажуу ирмэг ${e}$. {mn} пирамидын өндрийг $\\sqrt{{{e}^2 - {a//2}^2}} = {tx(bad)}$ гэж авч эзэлхүүнийг бодов. Алдааг засаж, эзэлхүүнийг олоорой. {RAD[0]}", f"A regular triangular pyramid has base side ${a}$ and lateral edge ${e}$. {en} took the height of the pyramid to be $\\sqrt{{{e}^2 - {a//2}^2}} = {tx(bad)}$ and worked out the volume. Correct the mistake and find the volume. {RAD[1]}",
             n(v), [(n(sp.sqrt((b * bad / 3) ** 2)), "student", ("Энэ нь хажуу талсын өндрөөр бодсон, алдаатай эзэлхүүн.", "That is the faulty volume, found with the slant height.")), (n(3 * v), "no-third"), (n(b * e / 3), "edge-as-height")],
             (f"${tx(bad)}$ нь хажуу талсын өндөр. Хажуу ирмэгийн доод үзүүр суурийн төвөөс ${rr}$ зайд бий. $h = \\sqrt{{{e}^2 - {sq(c)}}} = {h}$. $V = {THIRD} \\cdot {tx(b)} \\cdot {h} = {tx(v)}$.", f"${tx(bad)}$ is the slant height. The lower end of a lateral edge is ${rr}$ from the centre of the base. $h = \\sqrt{{{e}^2 - {sq(c)}}} = {h}$. $V = {THIRD} \\cdot {tx(b)} \\cdot {h} = {tx(v)}$."),
             ("Хажуу ирмэг, өндөр хоёртой тэгш өнцөгт гурвалжны гурав дахь тал юу вэ?", "What is the third side of the right triangle with the lateral edge and the height?"), [eq(f"Rational(1,3)*sqrt(3)/4*{a}**2*sqrt({e}**2-({a}/sqrt(3))**2)", v)])


@E.kind("figure", 2, [(6, 5, 4), (12, 10, 8), (10, 13, 12)])
def _(a, e, h):
    pts = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, a, 0), "D": (0, a, 0), "S": (a / 2, 0, h)}
    same(dist(pts["S"], pts["A"]), e)
    v = Q(a * a * h, 3)
    return P(f"$SABCD$ пирамидын суурь нь ${a}$ талтай квадрат. $SAB$ талс суурьт перпендикуляр, $SA = SB = {e}$. Эзэлхүүнийг олоорой.", f"The base of the pyramid $SABCD$ is a square with side ${a}$. The face $SAB$ is perpendicular to the base and $SA = SB = {e}$. Find the volume.",
             n(v), [(n(3 * v), "no-third"), (n(Q(a * a * e, 3)), "edge-as-height"), (n(v / 2), "half-base", ("Суурийг гурвалжин гэж тооцжээ. Суурь нь бүтэн квадрат.", "The base was taken as a triangle. It is the whole square."))],
             (f"Хавтгайнууд перпендикуляр тул $S$-ээс $AB$-д буулгасан перпендикуляр суурьт бас перпендикуляр. $SA = SB$ тул тэр нь $AB$-ийн дундаж цэгт бууна. $h = \\sqrt{{{e}^2 - {a//2}^2}} = {h}$. $V = {THIRD} \\cdot {a}^2 \\cdot {h} = {rat(v)}$.", f"The planes are perpendicular, so the perpendicular from $S$ to $AB$ is perpendicular to the base too. As $SA = SB$, it ends at the midpoint of $AB$. $h = \\sqrt{{{e}^2 - {a//2}^2}} = {h}$. $V = {THIRD} \\cdot {a}^2 \\cdot {h} = {rat(v)}$."),
             ("Өндөр квадратын төвд биш, $AB$ ирмэг дээр бууна.", "The height lands on the edge $AB$, not at the centre of the square."), [f"Eq(Rational(1,3)*{a}**2*sqrt({e}**2-Rational({a},2)**2), Rational({v.p},{v.q}))"],
             fig=poly3_fig(pts, ["ABCD", "SAB", "SBC", "SCD", "SDA"], letters="ABCDS", labels={("A", "B"): str(a), ("S", "A"): str(e)}, height=200))


@E.kind("figure", 2, [(1, 1, 48), (2, 3, 60), (1, 2, 36)])
def _(p, q, v):
    pts, fc = pyramid3(4, 6, 7)
    t = Q(p, p + q)
    pts["M"] = mix(pts["S"], pts["C"], t)
    x = v * (1 - t) / 2
    same(vol(pts["M"], pts["B"], pts["C"], pts["D"]) / (2 * vol(pts["S"], pts["A"], pts["B"], pts["C"])) * v, x)
    return P(f"Квадрат суурьтай $SABCD$ пирамидын эзэлхүүн ${v}$. $SC$ ирмэг дээр $SM : MC = {p} : {q}$ байх $M$ цэг авав. $M$ оройтой, $BCD$ суурьтай пирамидын эзэлхүүнийг олоорой.", f"The pyramid $SABCD$ with a square base has volume ${v}$. The point $M$ on the edge $SC$ satisfies $SM : MC = {p} : {q}$. Find the volume of the pyramid with apex $M$ and base $BCD$.",
             n(x), [(n(v * (1 - t)), "whole-base", ("Суурь нь $ABCD$ биш, түүний хагас $BCD$.", "The base is not $ABCD$ but its half $BCD$.")), (n(v * t / 2), "wrong-part", ("$MC$-ийн оронд $SM$-ийг авчээ. Өндөр $C$-ээс дээш хэмжигдэнэ.", "$SM$ was used in place of $MC$. The height is measured up from $C$.")), (n(Q(v, 2)), "same-height", ("$M$ нь $S$-ээс доор байгаа тул өндөр нь бага.", "$M$ is lower than $S$, so the height is smaller.")), (n(v - x), "other-part"), (n(x / 3), "third-twice", ("$\\frac{1}{3}$ өгсөн эзэлхүүнд аль хэдийн орсон.", "The $\\frac{1}{3}$ is already in the given volume."))],
             (f"$BCD$ нь суурийн хагас. $M$-ээс суурь хүртэлх зай нь пирамидын өндрийн ${F('MC', 'SC')} = {rat(1-t)}$ хэсэг. Эзэлхүүн ${v} \\cdot {HALF} \\cdot {rat(1-t)} = {rat(x)}$.", f"$BCD$ is half of the base. The distance of $M$ from the base is ${F('MC', 'SC')} = {rat(1-t)}$ of the height of the pyramid. The volume is ${v} \\cdot {HALF} \\cdot {rat(1-t)} = {rat(x)}$."),
             ("Суурийн талбай ба өндөр тус бүр хэд дахин багассан бэ?", "How many times smaller is the base area, and how many times smaller the height?"), [f"Eq({v}*Rational(1,2)*Rational({q},{p+q}), Rational({x.p},{x.q}))"],
             fig=poly3_fig(pts, fc, letters="ABCDSM", extra=[seg("B", "D", **D_), seg("M", "B", color="accent"), seg("M", "D", color="accent", **D_)], height=200))


@E.kind("reverse", 3, [(8, 4, 3), (9, 6, 2), (6, 5, 4)])
def _(x, y, z):
    p, q, r = x * y // 2, y * z // 2, z * x // 2
    v = x * y * z // 6
    pts = {"S": (0, 0, 0), "A": (x, 0, 0), "B": (0, y, 0), "C": (0, 0, z)}
    same(area(pts["S"], pts["A"], pts["B"]), p), same(area(pts["S"], pts["B"], pts["C"]), q), same(area(pts["S"], pts["C"], pts["A"]), r), same(vol(*pts.values()), v)
    vv = f"{THIRD}{X_}{F('xy', 2)}{X_}z = {F('xyz', 6)} = {v}"
    return P(f"$SABC$ пирамидын $SA$, $SB$, $SC$ ирмэгүүд хос хосоороо перпендикуляр. $SAB$, $SBC$, $SCA$ талсын талбай харгалзан ${p}$, ${q}$, ${r}$. Эзэлхүүнийг олоорой.", f"In the pyramid $SABC$ the edges $SA$, $SB$, $SC$ are perpendicular to each other. The faces $SAB$, $SBC$, $SCA$ have areas ${p}$, ${q}$ and ${r}$ in that order. Find the volume.",
             n(v), [(n(6 * v), "product", ("Энэ нь гурван ирмэгийн үржвэр. Пирамидын эзэлхүүн түүний зургааны нэг.", "That is the product of the three edges. The volume of the pyramid is a sixth of it.")), (n(3 * v), "no-third"), (n(2 * v), "no-half")],
             (f"$SA = x$, $SB = y$, $SC = z$ байг. $xy = {2*p}$, $yz = {2*q}$, $zx = {2*r}$. Гурвыг үржүүлбэл $(xyz)^2 = {(x*y*z)**2}$, $xyz = {x*y*z}$. $V = {vv}$.", f"Let $SA = x$, $SB = y$, $SC = z$. $xy = {2*p}$, $yz = {2*q}$, $zx = {2*r}$. Multiplying the three gives $(xyz)^2 = {(x*y*z)**2}$, $xyz = {x*y*z}$. $V = {vv}$."),
             ("Ирмэг бүрийг олох албагүй. Гурван тэнцэтгэлийг хооронд нь үржүүлээрэй.", "You need not find each edge. Multiply the three equations together."), [f"Eq(sqrt((2*{p})*(2*{q})*(2*{r}))/6, {v})"],
             fig=poly3_fig(pts, ["SAB", "SBC", "SCA", "ABC"], letters="SABC", extra=[ang("S", "A", "C", right=True), ang("S", "A", "B", right=True)], height=190))


# ---------------------------------------------------------------- F
Fp = Part("F", 3, ("Эзэлхүүнээр зай олох", "Distances from volumes"),
          ("Нэг эзэлхүүнийг хоёр өөр суурьтайгаар бичиж тэнцүүлээрэй.", "Write one volume with two different bases and set the two equal."),
          ("Цэгээс хавтгай хүртэлх зайг эзэлхүүн, параллель шулуун, харьцаагаар олох.", "Find the distance from a point to a plane with volumes, parallels and ratios."),
          ("Гурвалжин пирамидын аль ч талсыг суурь болгож болно. $d = \\frac{3V}{S}$, $V$ нь эзэлхүүн, $S$ нь хавтгай дээр байгаа талсын талбай, $d$ нь эсрэг оройгоос тэр хавтгай хүртэлх зай.", "Any face of a triangular pyramid can be its base. $d = \\frac{3V}{S}$, where $V$ is the volume, $S$ the area of the face in the plane, and $d$ the distance to that plane from the opposite vertex."))


@Fp.kind("reverse", 1, [(60, 36, 5), (48, 18, 8), (70, 30, 7)])
def _(v, s, d):
    dd = F(f"3{X_}{v}", s)
    return P(f"$SABC$ пирамидын эзэлхүүн ${v}$, $SBC$ талсын талбай ${s}$. $A$ оройгоос $SBC$ хавтгай хүртэлх зайг олоорой.", f"The pyramid $SABC$ has volume ${v}$ and the area of its face $SBC$ is ${s}$. Find the distance from the vertex $A$ to the plane $SBC$.",
             n(d), [(n(Q(v, s)), "no-third", ("$\\frac{1}{3}$-ийг мартаж, призм шиг бодсон байна.", "The $\\frac{1}{3}$ was forgotten, as if the solid were a prism.")), (n(Q(v, 3 * s)), "divided", ("$3$-аар үржүүлэхийн оронд хуваажээ.", "This divides by $3$ instead of multiplying.")), (n(Q(2 * v, s)), "area-formula", ("Гурвалжны талбайн томьёоны $2$-ыг хэрэглэжээ. Эзэлхүүнд $3$ орно.", "The $2$ from the area of a triangle was used. A volume has a $3$."))],
             (f"Асуусан зайг $d$ гэе. $SBC$-г суурь гэвэл ${THIRD} \\cdot {s} \\cdot d = {v}$. $d = {dd} = {d}$.", f"Let the distance be $d$. Take $SBC$ as the base: ${THIRD} \\cdot {s} \\cdot d = {v}$. $d = {dd} = {d}$."),
             ("$SBC$ суурь болбол $A$ нь орой болно.", "With $SBC$ as the base, $A$ becomes the apex."), [f"Eq(Rational(1,3)*{s}*{d}, {v})"])


@Fp.kind("figure", 2, [(6, 1, 2), (10, 3, 2), (8, 3, 1)])
def _(k, p, q):
    a = k * R2
    pts, fc = pyramid3(4, float(a), k * 1.3)
    t = Q(p, p + q)
    pts["K"] = mix(pts["S"], pts["B"], t)
    d = k * t
    same(dpl(pts["K"], pts["S"], pts["A"], pts["C"]), d)
    bo = f"BO = {tx(a)}{X_}{F(S2, 2)} = {k}"
    return P(f"Зөв дөрвөн өнцөгт $SABCD$ пирамидын суурийн тал ${tx(a)}$. $SB$ ирмэг дээр $SK : KB = {p} : {q}$ байх $K$ цэг авав. $K$ цэгээс $SAC$ хавтгай хүртэлх зайг олоорой.", f"The regular square pyramid $SABCD$ has base side ${tx(a)}$. The point $K$ on the edge $SB$ satisfies $SK : KB = {p} : {q}$. Find the distance from $K$ to the plane $SAC$.",
             n(d), [(n(k), "from-B", ("Энэ нь $B$-ээс $SAC$ хүртэлх зай.", "That is the distance from $B$ to $SAC$.")), (n(k * (1 - t)), "wrong-part", ("$SK$-ийн оронд $KB$-г авчээ. Хавтгай $S$-ийг дайрах тул зай $S$-ээс эхэлж өснө.", "$KB$ was used in place of $SK$. The plane passes through $S$, so the distance grows from $S$.")), (n(a * t), "side", ("$BO$-гийн оронд суурийн талыг авчээ. Тал нь $SAC$ хавтгайд перпендикуляр биш.", "The base side was used in place of $BO$. It is not perpendicular to the plane $SAC$."))],
             (f"$O$ нь суурийн төв. $BO \\perp AC$, $BO \\perp SO$ тул $BO$ нь $B$-ээс $SAC$ хүртэлх зай: ${bo}$. $S$ нь хавтгай дээр байгаа тул $K$-ийн зай $BO$-гийн ${F('SK', 'SB')} = {rat(t)}$ хэсэг: ${k} \\cdot {rat(t)} = {rat(d)}$.", f"$O$ is the centre of the base. $BO \\perp AC$ and $BO \\perp SO$, so $BO$ is the distance from $B$ to $SAC$: ${bo}$. $S$ lies in the plane, so the distance of $K$ is ${F('SK', 'SB')} = {rat(t)}$ of $BO$: ${k} \\cdot {rat(t)} = {rat(d)}$."),
             ("$B$ цэгээс $SAC$ хүртэлх зайг эхэлж олоорой.", "Find the distance from $B$ to $SAC$ first."), [eq(f"{a}/sqrt(2)*Rational({p},{p+q})", d)],
             fig=poly3_fig(pts, fc, letters="ABCDSKO", extra=[polygon("S", "A", "C", fill=True), seg("A", "C", **D_), seg("B", "D", **D_), seg("S", "O", **D_)], height=210))


@Fp.kind("figure", 2, [(6, 4, 5), (10, 12, 13), (12, 8, 10)])
def _(a, h, m):
    pts, fc = pyramid3(4, a, h)
    d = Q(a * h, m)
    same(dpl(pts["A"], pts["S"], pts["C"], pts["D"]), d), same(dpl(pts["B"], pts["S"], pts["C"], pts["D"]), d)
    va, ar = Q(a * a * h, 6), Q(a * m, 2)
    v1, dd = f"{THIRD}{X_}{F(f'{a}^2', 2)}{X_}{h} = {rat(va)}", F(f"3{X_}{rat(va)}", rat(ar))
    return P(f"Зөв дөрвөн өнцөгт $SABCD$ пирамидын суурийн тал ${a}$, өндөр ${h}$. $AB$ шулуунаас $SCD$ хавтгай хүртэлх зайг олоорой.", f"The regular square pyramid $SABCD$ has base side ${a}$ and height ${h}$. Find the distance from the line $AB$ to the plane $SCD$.",
             n(d), [(n(d / 2), "from-centre", ("Энэ нь суурийн төвөөс $SCD$ хүртэлх зай. $AB$ хоёр дахин хол.", "That is the distance from the centre of the base to $SCD$. $AB$ is twice as far.")), (n(a), "in-base", ("Энэ нь $AB$-ээс $CD$ хүртэлх зай. $SCD$ хавтгай налуу.", "That is the distance from $AB$ to $CD$. The plane $SCD$ is slanted.")), (n(m), "halfway", ("Энэ нь хажуу талсын өндөр.", "That is the slant height."))],
             (f"$AB \\parallel CD$ тул $AB$-ийн бүх цэг $SCD$-ээс $A$-тай ижил $d$ зайд. $SACD$ пирамидын эзэлхүүн ${v1}$. Хажуу талсын өндөр $\\sqrt{{{h}^2 + {a//2}^2}} = {m}$, $SCD$-ийн талбай ${rat(ar)}$. $d = {dd} = {rat(d)}$.", f"$AB \\parallel CD$, so every point of $AB$ is at the same distance $d$ from $SCD$ as $A$. The pyramid $SACD$ has volume ${v1}$. The slant height is $\\sqrt{{{h}^2 + {a//2}^2}} = {m}$ and the area of $SCD$ is ${rat(ar)}$. $d = {dd} = {rat(d)}$."),
             ("$A$ цэгээс хавтгай хүртэлх зайг $SACD$ пирамидын эзэлхүүнээр олоорой.", "Find the distance of the point $A$ from the plane with the volume of the pyramid $SACD$."), [f"Eq(3*Rational({a}**2*{h},6)/(Rational({a},2)*sqrt({h}**2+Rational({a},2)**2)), Rational({d.p},{d.q}))"],
             fig=poly3_fig(pts, fc, letters="ABCDS", extra=[polygon("S", "C", "D", fill=True)], height=200))


@Fp.kind("figure", 3, [(6, 3), (12, 3), (8, 7)])
def _(a, c):
    pts = {"S": (0, 0, 0), "A": (a, 0, 0), "B": (0, a, 0), "C": (0, 0, c)}
    v = Q(a * a * c, 6)
    H = sp.sqrt(c * c + Q(a * a, 2))
    ar = sp.radsimp(a * R2 * H / 2)
    d = sp.radsimp(3 * v / ar)
    same(dpl(pts["S"], pts["A"], pts["B"], pts["C"]), d), same(area(pts["A"], pts["B"], pts["C"]), ar)
    v1 = f"V = {THIRD}{X_}{F(f'{a}{X_}{a}', 2)}{X_}{c} = {rat(v)}"
    ck = f"CK = \\sqrt{{{c}^2 + {sq(a*R2/2)}}} = {tx(H)}"
    a1 = f"{HALF}{X_}{tx(a*R2)}{X_}{tx(H)} = {tx(ar)}"
    dd = f"d = {F(f'3{X_}{rat(v)}', tx(ar))} = {tx(d)}"
    return P(f"$SABC$ пирамидын $SA$, $SB$, $SC$ ирмэгүүд хос хосоороо перпендикуляр, $SA = SB = {a}$, $SC = {c}$. $S$ оройгоос $ABC$ хавтгай хүртэлх зайг олоорой. {RAD[0]}", f"In the pyramid $SABC$ the edges $SA$, $SB$, $SC$ are perpendicular to each other, $SA = SB = {a}$ and $SC = {c}$. Find the distance from the vertex $S$ to the plane $ABC$. {RAD[1]}",
             n(d), [(n(d / 3), "no-third", ("$d = \\frac{3V}{S}$ томьёоны $3$-ыг мартжээ.", "The $3$ in $d = \\frac{3V}{S}$ was forgotten.")), (n(c), "edge", ("$SC$ нь $ABC$ хавтгайд биш, $SAB$-д перпендикуляр.", "$SC$ is perpendicular to $SAB$, not to $ABC$.")), (n(v), "halfway", ("Энэ нь эзэлхүүн.", "That is the volume."))],
             (f"$SAB$ суурьтай гэвэл ${v1}$. $K$ нь $AB$-ийн дундаж цэг бол $AB = {tx(a*R2)}$, $SK = {tx(a*R2/2)}$, ${ck}$. $ABC$-ийн талбай ${a1}$. Асуусан зай ${dd}$.", f"With $SAB$ as the base ${v1}$. Let $K$ be the midpoint of $AB$. Then $AB = {tx(a*R2)}$, $SK = {tx(a*R2/2)}$ and ${ck}$. The area of $ABC$ is ${a1}$. The distance is ${dd}$."),
             ("Эзэлхүүнийг $SAB$ суурьтайгаар олоод, дараа нь $ABC$-г суурь болгоорой.", "Find the volume with $SAB$ as the base, then take $ABC$ as the base."), [eq(f"1/sqrt(Rational(1,{a}**2)+Rational(1,{a}**2)+Rational(1,{c}**2))", d)],
             fig=poly3_fig(pts, ["SAB", "SBC", "SCA", "ABC"], letters="SABC", extra=[ang("S", "A", "C", right=True), ang("S", "A", "B", right=True)], height=180))


@Fp.kind("multi-step", 3, [(6, 2), (12, 4), (9, 3)])
def _(a, d):
    v, ar, hf = Q(a ** 3, 24), Q(3 * a * a, 8), Q(a, 2)
    f3 = {"T": (0, 0, 0), "A": (a, 0, 0), "M": (0, a / 2, 0), "N": (0, 0, a / 2)}
    same(dpl(f3["T"], f3["A"], f3["M"], f3["N"]), d), same(area(f3["A"], f3["M"], f3["N"]), ar)
    f = geo_fig({"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a), "M": (a, a / 2), "N": (a / 2, a)},
                [*[seg(p, q) for p, q in ("AB", "BM", "MC", "CN", "ND", "DA")], *[seg(p, q, color="accent", **D_) for p, q in ("AM", "MN", "NA")]], show="ABCDMN", height=180)
    v1 = f"V = {THIRD}{X_}{F(rat(hf) + X_ + rat(hf), 2) if hf.q == 1 else rat(hf*hf/2)}{X_}{a} = {rat(v)}"
    a1 = f"{a*a} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 8))} = {rat(ar)}"
    return P(f"$ABCD$ нь ${a}$ талтай квадрат цаас. $M$ ба $N$ нь $BC$ ба $CD$ талын дундаж цэг. Цаасыг $AM$, $MN$, $NA$ шугамаар нугалахад $B$, $C$, $D$ гурван булан нэг $T$ цэгт нийлж пирамид болов. $T$ цэгээс $AMN$ хавтгай хүртэлх зайг олоорой.", f"$ABCD$ is a square sheet of paper with side ${a}$. $M$ and $N$ are the midpoints of the sides $BC$ and $CD$. The sheet is folded along $AM$, $MN$ and $NA$ so that the corners $B$, $C$ and $D$ meet at one point $T$ and make a pyramid. Find the distance from $T$ to the plane $AMN$.",
             n(d), [(n(Q(d, 3)), "no-third", ("$d = \\frac{3V}{S}$ томьёоны $3$-ыг мартжээ.", "The $3$ in $d = \\frac{3V}{S}$ was forgotten.")), (n(v), "halfway", ("Энэ нь пирамидын эзэлхүүн.", "That is the volume of the pyramid.")), (n(a), "edge", ("$TA$ нь $AMN$-д биш, $TMN$-д перпендикуляр.", "$TA$ is perpendicular to $TMN$, not to $AMN$.")), (n(hf), "edge", ("$TM$ нь $AMN$ хавтгайд перпендикуляр биш.", "$TM$ is not perpendicular to the plane $AMN$."))],
             (f"$B$, $C$, $D$ өнцгүүд тэгш тул $TA$, $TM$, $TN$ хос хосоороо перпендикуляр: $TA = {a}$, $TM = TN = {rat(hf)}$. $TMN$ суурьтай гэвэл ${v1}$. $AMN$-ийн талбай ${a1}$. Асуусан зай $3 \\cdot {rat(v)} : {rat(ar)} = {d}$.", f"The angles at $B$, $C$ and $D$ are right, so $TA$, $TM$, $TN$ are perpendicular to each other: $TA = {a}$, $TM = TN = {rat(hf)}$. With $TMN$ as the base ${v1}$. The area of $AMN$ is ${a1}$. The distance is $3 \\cdot {rat(v)} : {rat(ar)} = {d}$."),
             ("$AMN$-ийн талбайг квадратаас гурван гурвалжин хасаж олоорой.", "Get the area of $AMN$ by taking three triangles away from the square."), [f"Eq(3*Rational({a}**3,24)/({a}**2 - 2*Rational({a}**2,4) - Rational({a}**2,8)), {d})"], fig=f)


@Fp.kind("reverse", 3, [(3, (1, 2, 1)), (6, (2, 3, 5)), (5, (1, 2, 4))])
def _(k, ds):
    a, h = k * R6, 2 * k
    s = sum(ds)
    x = h - s
    assert x > 0
    pts, fc = pyramid3(3, float(a), h)
    same(dist(pts["S"], pts["A"]), a)
    # the point with these distances: the weights of the four vertices
    w = [Q(d, h) for d in (*ds, x)]
    pt = tuple(sum(float(c) * pts[v][i] for c, v in zip(w, "SABC")) for i in range(3))
    same(dpl(pt, pts["A"], pts["B"], pts["C"]), ds[0]), same(dpl(pt, pts["S"], pts["A"], pts["B"]), x)
    l_ = ", ".join(f"${d}$" for d in ds)
    hh = f"h = {F(tx(a) + X_ + S6, 3)} = {h}"
    eq4 = f"{THIRD}S(d_1 + d_2 + d_3 + d_4) = {THIRD}Sh"
    return P(f"Зөв тетраэдрийн ирмэг ${tx(a)}$. Дотор нь авсан цэгээс гурван талс хүртэлх зай {l_}. Энэ цэгээс дөрөв дэх талс хүртэлх зайг олоорой.", f"A regular tetrahedron has edge ${tx(a)}$. A point inside it is at the distances {l_} from three of the faces. Find its distance from the fourth face.",
             n(x), [(n(h), "halfway", ("Энэ нь тетраэдрийн өндөр, дөрвөн зайн нийлбэр.", "That is the height of the tetrahedron, the sum of all four distances.")), (n(s), "sum", ("Энэ нь өгсөн гурван зайн нийлбэр.", "That is the sum of the three given distances.")), (n(Q(s, 3)), "average", ("Дөрөв дэх зай бусдынхаа дундажтай тэнцэх албагүй.", "The fourth distance need not be the average of the others."))],
             (f"Цэгийг дөрвөн оройтой холбоход тетраэдр дөрвөн пирамидад хуваагдана. Талс бүрийн талбай $S$, тетраэдрийн өндөр $h$, зайнууд $d_1$, $d_2$, $d_3$, $d_4$ бол ${eq4}$, өөрөөр хэлбэл зайнуудын нийлбэр өндөртэй тэнцүү. ${hh}$. Дөрөв дэх зай ${h} - {s} = {x}$.", f"Joining the point to the four vertices cuts the tetrahedron into four pyramids. If each face has area $S$, the height of the tetrahedron is $h$ and the distances are $d_1$, $d_2$, $d_3$, $d_4$, then ${eq4}$: the distances add up to the height. ${hh}$. The fourth distance is ${h} - {s} = {x}$."),
             ("Цэгийг дөрвөн оройтой холбож, дөрвөн пирамидын эзэлхүүнийг нэмээрэй.", "Join the point to the four vertices and add the volumes of the four pyramids."), [eq(f"sqrt(({a})**2 - (({a})/sqrt(3))**2) - {s}", x)])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Огтлогдсон пирамид", "The frustum"),
         ("Хоёр суурь, тэдгээрийн хоорондох өндрийг эхэлж олоорой.", "Find the two bases and the height between them first."),
         ("Огтлогдсон пирамидын эзэлхүүн, гадаргууг томьёогоор болон бүтэн пирамид болгон гүйцээж олох.", "Find the volume and surface of a frustum by formula or by completing the pyramid."),
         ("$V = \\frac{h}{3}(B_1 + B_2 + \\sqrt{B_1B_2})$, $S_{\\text{хаж}} = \\frac{1}{2}(P_1 + P_2)m$. $B_1$, $B_2$ нь суурийн талбай, $P_1$, $P_2$ нь периметр, $h$ нь өндөр, $m$ нь хажуу талсын өндөр.", "$V = \\frac{h}{3}(B_1 + B_2 + \\sqrt{B_1B_2})$, $S_{\\text{lat}} = \\frac{1}{2}(P_1 + P_2)m$. $B_1$, $B_2$ are the base areas, $P_1$, $P_2$ the perimeters, $h$ the height and $m$ the slant height."))
NO3 = ("$\\frac{1}{3}$-ийг мартжээ.", "The $\\frac{1}{3}$ is missing.")


@G.kind("direct", 1, [(18, 2, 3), (12, 3, 5), (20, 5, 6)])
def _(b, c, h):
    g = int(sp.sqrt(b * c))
    v = Q(h * (b + c + g), 3)
    return P(f"Огтлогдсон пирамидын суурийн талбайнууд ${b}$ ба ${c}$, өндөр ${h}$. Эзэлхүүнийг олоорой.", f"The bases of a frustum of a pyramid have areas ${b}$ and ${c}$, and its height is ${h}$. Find the volume.",
             n(v), [(n(Q(h * (b + c), 3)), "no-mean"), (n(Q(h * (b + c), 2)), "averaged"), (n(3 * v), "no-third", NO3)],
             (f"$\\sqrt{{{b} \\cdot {c}}} = {g}$. $V = \\frac{{1}}{{3}} \\cdot {h} \\cdot ({b} + {c} + {g}) = {rat(v)}$.",) * 2,
             ("Суурь хоёрын талбайн үржвэрээс язгуур гаргаарай. Суурийн хэлбэр хамаагүй.", "Take the square root of the product of the base areas. The shape of the bases does not matter."), [f"Eq(Rational({h},3)*({b}+{c}+sqrt({b}*{c})), Rational({v.p},{v.q}))"])


@G.kind("figure", 2, [(6, 4, 3), (10, 4, 9), (8, 6, 5)])
def _(a, b, h):
    x = Q(b * h, a - b)
    pts, fc = pyramid3(4, a, h, top=b)
    pts["S"] = (0, 0, float(x + h))
    same(dist(mix(pts["S"], pts["A"], x / (x + h)), pts["a"]), 0)
    rr = f"{F('x', f'x + {h}')} = {F(b, a)}"
    lead = "" if a - b == 1 else str(a - b)
    return P(f"Пирамидыг суурьтай параллель хавтгайгаар огтолж, дээд хэсгийг авав. Үлдсэн огтлогдсон пирамидын суурь нь ${a}$ ба ${b}$ талтай квадратууд, өндөр ${h}$. Авсан жижиг пирамидын өндрийг олоорой.", f"A pyramid is cut by a plane parallel to its base and the top is taken away. The frustum that is left has square bases with sides ${a}$ and ${b}$ and height ${h}$. Find the height of the small pyramid taken away.",
             n(x), [(n(x + h), "whole", ("Энэ нь анхны бүтэн пирамидын өндөр.", "That is the height of the whole original pyramid.")), (n(Q(h * b, a)), "wrong-ratio", ("Жижиг пирамидыг бүтэн пирамидтай биш, огтлогдсон пирамидтай харьцуулжээ.", "The small pyramid was compared with the frustum, not with the whole pyramid.")), (n(h), "same", ("Дээд, доод хэсгийн өндөр тэнцэх албагүй.", "The two parts need not have equal heights."))],
             (f"Жижиг пирамидын өндөр $x$ бол бүтнийх $x + {h}$. Тэдгээр төстэй: ${rr}$. ${a}x = {b}x + {b*h}$, ${lead}x = {b*h}$, $x = {rat(x)}$.", f"If the small pyramid has height $x$, the whole one has height $x + {h}$. They are similar: ${rr}$. ${a}x = {b}x + {b*h}$, ${lead}x = {b*h}$, $x = {rat(x)}$."),
             ("Жижиг ба бүтэн пирамидын өндрийн харьцаа суурийн талынх нь харьцаатай тэнцүү.", "The heights of the small and the whole pyramid are in the ratio of their base sides."), [f"Eq(Rational({x.p},{x.q})/(Rational({x.p},{x.q})+{h}), Rational({b},{a}))"],
             fig=poly3_fig(pts, fc, labels={("A", "B"): str(a), ("a", "b", -1): str(b)}, extra=[seg(k, "S", **D_) for k in "abcd"], height=210))


@G.kind("find-the-mistake", 2, [(6, 2, 3, "Энхжин", "Enkhjin"), (5, 1, 6, "Ганзориг", "Ganzorig"), (8, 5, 3, "Солонго", "Solongo")])
def _(a, b, h, mn, en):
    v, bad = Q(h * (a * a + a * b + b * b), 3), Q(h * (a * a + b * b), 2)
    wrong = f"{F(f'{a*a} + {b*b}', 2)}{X_}{h} = {d1(bad)}"
    vv = f"V = {THIRD}{X_}{h}{X_}({a*a} + {b*b} + {a*b}) = {rat(v)}"
    return P(f"Огтлогдсон пирамидын суурь нь ${a}$ ба ${b}$ талтай квадратууд, өндөр ${h}$. {mn} эзэлхүүнийг ${wrong}$ гэж олов. Алдааг засаж, эзэлхүүнийг олоорой.", f"A frustum of a pyramid has square bases with sides ${a}$ and ${b}$ and height ${h}$. {en} found the volume as ${wrong}$. Correct the mistake and find the volume.",
             n(v), [(f"${d1(bad)}$", "student"), (n(Q(h * (a * a + b * b), 3)), "no-mean"), (n(Q(h * (a + b) ** 2, 4)), "mean-side", ("Талуудыг дундажлаад квадрат зэрэгт дэвшүүлжээ. Ингэхэд эзэлхүүн дутуу гарна.", "The sides were averaged and squared. That makes the volume too small."))],
             (f"Суурийн талбайг дундажилж болохгүй. $B_1 = {a*a}$, $B_2 = {b*b}$, $\\sqrt{{B_1B_2}} = {a} \\cdot {b} = {a*b}$. ${vv}$.", f"The base areas may not be averaged. $B_1 = {a*a}$, $B_2 = {b*b}$, $\\sqrt{{B_1B_2}} = {a} \\cdot {b} = {a*b}$. ${vv}$."),
             ("Дээд суурь цэг болтлоо багасвал энэ аргаар пирамидын эзэлхүүн зөв гарах уу?", "If the upper base shrank to a point, would this method give the right volume of a pyramid?"), [f"Eq(Rational({h},3)*({a}**2+{b}**2+{a}*{b}), Rational({v.p},{v.q}))"])


@G.kind("figure", 2, [(6, 2, 3), (8, 2, 6), (4, 2, 6)])
def _(a, b, h):
    pts, fc = pyramid3(3, a, h, top=b)
    v = Q(h * (a * a + a * b + b * b), 12) * R3
    A1, A2, g = Q(a * a, 4) * R3, Q(b * b, 4) * R3, Q(a * b, 4) * R3
    H = Q(a * h, a - b)  # the whole pyramid minus its top
    same(v, (A1 * H - A2 * (H - h)) / 3)
    st = f"$B_1 = {F(f'{a}^2{S3}', 4)} = {tx(A1)}$, $B_2 = {F(f'{b}^2{S3}', 4)} = {tx(A2)}$, $\\sqrt{{B_1B_2}} = {tx(g)}$. $V = {THIRD} \\cdot {h} \\cdot ({tx(A1)} + {tx(A2)} + {tx(g)}) = {tx(v)}$."
    return P(f"Зөв гурвалжин огтлогдсон пирамидын суурийн талууд ${a}$ ба ${b}$, өндөр ${h}$. Эзэлхүүнийг олоорой. {RAD[0]}", f"A frustum of a regular triangular pyramid has base sides ${a}$ and ${b}$ and height ${h}$. Find its volume. {RAD[1]}",
             n(v), [(n(Q(h, 3) * (A1 + A2)), "no-mean"), (n(3 * v), "no-third", NO3), (n(Q(h, 2) * (A1 + A2)), "averaged"), (n(v * 4 / R3), "square-bases", ("Суурийг квадрат гэж үзжээ. Зөв гурвалжны талбай $\\frac{a^2\\sqrt{3}}{4}$.", "The bases were treated as squares. An equilateral triangle has area $\\frac{a^2\\sqrt{3}}{4}$."))],
             (st, st),
             ("Хоёр зөв гурвалжны талбайг олоод, үржвэрээс нь язгуур гаргаарай.", "Find the areas of the two equilateral triangles, then the square root of their product."), [eq(f"Rational({h},3)*({a}**2*sqrt(3)/4 + {b}**2*sqrt(3)/4 + sqrt(({a}**2*sqrt(3)/4)*({b}**2*sqrt(3)/4)))", v)],
             fig=poly3_fig(pts, fc, labels={("A", "B"): str(a), ("a", "b", -1): str(b)}, height=190))


@G.kind("figure", 2, [(10, 4, 5, 4), (16, 6, 13, 12), (20, 10, 13, 12)])
def _(a, b, e, m):
    h = sqrt(e * e - (a - b) ** 2 / 2)
    pts, fc = pyramid3(4, a, h, top=b)
    lat = 2 * (a + b) * m
    t = lat + a * a + b * b
    same(dist(pts["A"], pts["a"]), e), same(surf(pts, fc), t)
    k = (a - b) // 2
    four = f"4{X_}{F(f'{a} + {b}', 2)}{X_}{m} = {lat}"
    return P(f"Зөв дөрвөн өнцөгт огтлогдсон пирамидын суурийн талууд ${a}$ ба ${b}$, хажуу ирмэг ${e}$. Бүтэн гадаргуугийн талбайг олоорой.", f"A frustum of a regular square pyramid has base sides ${a}$ and ${b}$ and lateral edge ${e}$. Find its total surface area.",
             n(t), [(n(2 * (a + b) * e + a * a + b * b), "edge-as-slant", ("Хажуу ирмэгийг трапецын өндөр болгожээ.", "The lateral edge was used as the height of the trapezoid.")), (n(lat), "side-only", ("Энэ нь зөвхөн хажуу гадаргуу. Хоёр суурийг нэмнэ.", "That is only the lateral surface. Add the two bases.")), (n(lat + a * a), "one-base", ("Дээд суурийг нэмээгүй байна.", "The upper base was not added."))],
             (f"Хажуу талс нь ${a}$ ба ${b}$ суурьтай, ${e}$ хажуу талтай адил хажуут трапец. $({a} - {b}) : 2 = {k}$ тул түүний өндөр $m = \\sqrt{{{e}^2 - {k}^2}} = {m}$. Дөрвөн талс ${four}$. Нийт ${lat} + {a*a} + {b*b} = {t}$.", f"A lateral face is an isosceles trapezoid with bases ${a}$ and ${b}$ and legs ${e}$. $({a} - {b}) : 2 = {k}$, so its height is $m = \\sqrt{{{e}^2 - {k}^2}} = {m}$. The four faces make ${four}$. In all ${lat} + {a*a} + {b*b} = {t}$."),
             ("Нэг хажуу талсыг, трапецыг, дангаар нь зураарай.", "Draw one lateral face, a trapezoid, by itself."), [f"Eq(2*({a}+{b})*sqrt({e}**2-Rational({a}-{b},2)**2) + {a}**2 + {b}**2, {t})", f"{e}**2 > Rational(({a}-{b})**2, 2)"],
             fig=poly3_fig(pyramid3(4, a, h, turn=-120 if a == 10 else None, top=b)[0], fc, labels={("A", "B"): str(a), ("c", "d"): str(b)}, height=180))


@G.kind("modelling", 3, [(20, 10, 3), (30, 18, 6), (24, 12, 4)])
def _(a, b, h):
    c, hh = (a + b) // 2, Q(h, 2)
    v = hh / 3 * (b * b + c * c + b * c)
    tot = Q(h, 3) * (a * a + b * b + a * b)
    pts, fc = pyramid3(4, b, h, top=a)
    lvl = {"p": "a", "q": "b", "r": "c", "s": "d"}
    pts |= {k: mix(pts[w.upper()], pts[w], 0.5) for k, w in lvl.items()}
    same(dist(pts["p"], pts["q"]), c)
    side = F(f"{a} + {b}", 2)
    vv = f"V = {THIRD}{X_}{d1(hh)}{X_}({b}^2 + {c}^2 + {b}{X_}{c}) = {d1(v)}"
    return P(f"Усан сан нь доошоо нарийссан зөв дөрвөн өнцөгт огтлогдсон пирамид хэлбэртэй. Дээд ам нь ${a}$ м, ёроол нь ${b}$ м талтай квадрат, гүн нь ${h}$ м. Усны гүн сангийн гүний хагастай тэнцүү бол санд хэдэн м³ ус байна вэ?", f"A pond is a frustum of a regular square pyramid that gets narrower downwards. Its opening is a square with side ${a}$ m, its floor a square with side ${b}$ m, and it is ${h}$ m deep. The water is half as deep as the pond. How many m³ of water are in it?",
             f"${d1(v)}$", [(f"${d1(tot/2)}$", "half-volume", ("Бүтэн эзэлхүүнийг хагаслажээ. Доод хагас нь дээд хагасаасаа нарийн.", "The full volume was halved. The lower half is narrower than the upper half.")), (f"${d1(tot)}$", "full", ("Энэ нь дүүрэн сангийн эзэлхүүн.", "That is the volume of the full pond.")), (f"${d1(hh/2*(b*b+c*c))}$", "averaged"), (f"${d1(tot-v)}$", "other-part", ("Энэ нь усны дээрх хоосон хэсгийн эзэлхүүн.", "That is the empty part above the water."))],
             (f"Усны гадаргуу дунд өндөрт байгаа тул талын урт ${side} = {c}$ м. Усны гүн ${d1(hh)}$ м. ${vv}$ м³.", f"The surface of the water is halfway up, so its side is ${side} = {c}$ m. The water is ${d1(hh)}$ m deep. ${vv}$ m³."),
             ("Усны гадаргуу ямар талтай квадрат вэ?", "How long is the side of the square surface of the water?"), [f"Eq(Rational('{d1(hh)}')/3*({b}**2 + Rational({a}+{b},2)**2 + {b}*Rational({a}+{b},2)), Rational('{d1(v)}'))"],
             fig=poly3_fig(pts, fc, labels={("c", "d"): str(a), ("A", "B"): str(b)}, extra=[polygon("p", "q", "r", "s", fill=True), seg("p", "q", color="accent"), seg("q", "r", color="accent"), seg("r", "s", color="accent", **D_), seg("s", "p", color="accent", **D_)], height=170))


@G.kind("reverse", 3, [(5, 3, 39, 2), (4, 6, 74, 3), (7, 3, 109, 5)])
def _(a, h, v, b):
    c = Q(3 * v, h) - a * a
    assert c == a * b + b * b
    return P(f"Огтлогдсон пирамидын суурь нь квадратууд. Том суурийн тал ${a}$, өндөр ${h}$, эзэлхүүн ${v}$. Жижиг суурийн талыг олоорой.", f"The bases of a frustum of a pyramid are squares. The larger base has side ${a}$, the height is ${h}$ and the volume is ${v}$. Find the side of the smaller base.",
             n(b), [(n(sp.sqrt(c)), "no-mean", ("Тэгшитгэлд $\\sqrt{B_1B_2}$ гишүүнийг оруулаагүй байна.", "The equation was written without the term $\\sqrt{B_1B_2}$.")), (n(a + b), "sign", (f"Тэгшитгэлийн нөгөө язгуур $-{a+b}$. Тэмдгийг нь хасаж болохгүй.", f"The other root of the equation is $-{a+b}$. Its sign cannot simply be dropped.")), (n(b * b), "area", ("Энэ нь жижиг суурийн талбай.", "That is the area of the smaller base."))],
             (f"Жижиг тал $x$ бол $B_2 = x^2$, $\\sqrt{{B_1B_2}} = {a}x$. ${THIRD} \\cdot {h} \\cdot ({a*a} + x^2 + {a}x) = {v}$, $x^2 + {a}x - {c} = 0$, $(x - {b})(x + {a+b}) = 0$. Урт эерэг тул $x = {b}$.", f"If the smaller side is $x$, then $B_2 = x^2$ and $\\sqrt{{B_1B_2}} = {a}x$. ${THIRD} \\cdot {h} \\cdot ({a*a} + x^2 + {a}x) = {v}$, $x^2 + {a}x - {c} = 0$, $(x - {b})(x + {a+b}) = 0$. A length is positive, so $x = {b}$."),
             ("Жижиг талыг $x$ гэж авбал хоёр талбайн геометр дундаж юутай тэнцэх вэ?", "If the smaller side is $x$, what is the geometric mean of the two areas?"), [f"Eq(Rational({h},3)*({a}**2 + {b}**2 + {a}*{b}), {v})", f"{b} < {a}"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Кубаас тайрсан пирамид ба холимог бодлого", "Pyramids cut from a cube, and mixed problems"),
         ("Биетийг хэсгүүдэд хувааж, эсвэл дэлгэж, эсвэл хувьсагчаар бичиж үзээрэй.", "Try cutting the solid into parts, unfolding it, or writing it with a variable."),
         ("Хэд хэдэн алхмыг холбож кубын хэсэг, эзэлхүүний харьцаа, гадаргуу дээрх замыг олох.", "Link several steps: parts of a cube, ratios of volumes, paths on a surface."),
         ("Кубын буланг тайрсан пирамидад перпендикуляр гурван ирмэгийн хоёр нь суурийг, гурав дахь нь өндрийг өгнө. Гадаргуу дээрх замыг дэлгээс дээр шулуун болгоно.", "In a pyramid cut from the corner of a cube, two of the three perpendicular edges give the base and the third is the height. A path on a surface becomes a straight line on the net."))


@H.kind("figure", 1, [4, 6, 8])
def _(a):
    p, f = cube(a)
    p |= {"K": (a / 2, 0, 0), "L": (a, a / 2, 0)}
    v = Q(a ** 3, 8)
    same(vol(p["d"], p["D"], p["K"], p["L"]), v)
    t = Q(3 * a * a, 8)
    return P(f"$ABCDA_1B_1C_1D_1$ кубын ирмэг ${a}$. $K$ ба $L$ нь $AB$ ба $BC$ ирмэгийн дундаж цэг. $D_1$ оройтой, $DKL$ суурьтай пирамидын эзэлхүүнийг олоорой.", f"The cube $ABCDA_1B_1C_1D_1$ has edge ${a}$. $K$ and $L$ are the midpoints of the edges $AB$ and $BC$. Find the volume of the pyramid with apex $D_1$ and base $DKL$.",
             n(v), [(n(3 * v), "no-third"), (n(Q(a ** 3, 6)), "half-square", ("$DKL$-ийн талбай квадратын хагас биш. Гурван гурвалжин хасаарай.", "The area of $DKL$ is not half the square. Take away three triangles.")), (n(Q(a ** 3, 24)), "corner", ("$DKL$-ийн оронд $KBL$ гурвалжныг суурь болгожээ.", "The triangle $KBL$ was used as the base in place of $DKL$."))],
             (f"$DKL$-ийн талбай ${a*a} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 8))} = {rat(t)}$. Өндөр $DD_1 = {a}$. $V = {THIRD} \\cdot {rat(t)} \\cdot {a} = {rat(v)}$.", f"The area of $DKL$ is ${a*a} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 4))} - {rat(Q(a*a, 8))} = {rat(t)}$. The height is $DD_1 = {a}$. $V = {THIRD} \\cdot {rat(t)} \\cdot {a} = {rat(v)}$."),
             ("$ABCD$ квадратаас $ADK$, $KBL$, $DCL$ гурвалжнуудыг хасаарай.", "Take the triangles $ADK$, $KBL$ and $DCL$ away from the square $ABCD$."), [f"Eq(Rational(1,3)*({a}**2 - 2*Rational({a}**2,4) - Rational({a}**2,8))*{a}, Rational({v.p},{v.q}))"],
             fig=poly3_fig(p, f, letters={**CL, "K": "K", "L": "L"}, extra=[polygon("D", "K", "L", fill=True), seg("D", "K", **D_), seg("D", "L", **D_), seg("K", "L", **D_), seg("d", "K", color="accent", **D_), seg("d", "L", color="accent", **D_)], height=200))


@H.kind("figure", 2, [(6, 3), (10, 3), (12, 6)])
def _(a, c):
    p, f = cube(a)
    v = Q(4 * c ** 3, 3)
    r = a ** 3 - v
    ex, i = [], 0
    for q in ("ABba", "abcd", "BCcb"):  # the three faces in sight
        for j in range(4):
            x, y, z = p[q[j]], p[q[(j + 1) % 4]], p[q[j - 1]]
            p[f"u{i}"], p[f"v{i}"] = mix(x, y, Q(c, a)), mix(x, z, Q(c, a))
            ex.append(seg(f"u{i}", f"v{i}", color="accent"))
            i += 1
    same(8 * vol((0, 0, 0), (c, 0, 0), (0, c, 0), (0, 0, c)), v)
    where = ("тэр оройгоос гарсан гурван ирмэгийн дундаж цэгийг", "the midpoints of the three edges that meet there") if 2 * c == a else (f"тэр оройгоос гарсан гурван ирмэг дээр оройгоос ${c}$ зайд авсан цэгүүдийг", f"the points at distance ${c}$ from that corner on the three edges that meet there")
    one = f"{THIRD}{X_}{F(f'{c}^2', 2)}{X_}{c} = {rat(Q(c**3, 6))}"
    return P(f"${a}$ ирмэгтэй кубын $8$ булан бүрийг {where[0]} дайрсан хавтгайгаар тайрав. Үлдсэн биетийн эзэлхүүнийг олоорой.", f"Each of the $8$ corners of a cube with edge ${a}$ is cut off by the plane through {where[1]}. Find the volume of the solid that is left.",
             n(r), [(n(v), "other-part", ("Энэ нь тайрсан найман булангийн эзэлхүүн.", "That is the volume of the eight corners cut off.")), (n(a ** 3 - Q(v, 8)), "one-corner", ("Зөвхөн нэг буланг хасжээ.", "Only one corner was taken away.")), (n(a ** 3 - 2 * v), "no-half", ("Булангийн суурь нь квадрат биш, тэгш өнцөгт гурвалжин.", "The base of a corner piece is a right triangle, not a square.")), (n(a ** 3 - Q(v, 2)), "four", ("Дөрвөн буланг хасжээ. Куб найман оройтой.", "Four corners were taken away. A cube has eight vertices."))],
             (f"Нэг булан нь ${c}$ урттай перпендикуляр гурван ирмэгтэй пирамид: ${one}$. Найм нь ${rat(v)}$. ${a}^3 - {rat(v)} = {rat(r)}$.", f"One corner is a pyramid with three perpendicular edges of length ${c}$: ${one}$. Eight of them make ${rat(v)}$. ${a}^3 - {rat(v)} = {rat(r)}$."),
             ("Нэг булангийн эзэлхүүнийг олоод найм дахин аваарай.", "Find the volume of one corner and take it eight times."), [f"Eq({a}**3 - 8*Rational({c}**3,6), {r})", f"2*{c} <= {a}"],
             fig=poly3_fig(p, f, extra=ex, height=170))


@H.kind("modelling", 2, [(4, "l", 6), (4, "m", 5), (6, "l", 4)])
def _(k, w, e):
    key, e2 = (k, w), e * e
    co, ck = {(4, "l"): (F(2, 3), "Rational(2,3)"), (4, "m"): (F(4, 3), "Rational(4,3)"), (6, "l"): (F(S3, 2), "sqrt(3)/2")}[key]
    body = f"x({e2} - x^2)"
    nm = SQ if k == 4 else HX
    wn = ("хажуу ирмэг", "lateral edge") if w == "l" else ("хажуу талсын өндөр", "slant height")
    hexa = F("3" + S3, 2)
    big = {(4, "l"): "2", (4, "m"): "4", (6, "l"): hexa}[key]
    alt = {(4, "l"): THIRD, (4, "m"): THIRD, (6, "l"): F(S3, 12)}[key]
    base = {(4, "l"): (f"Хагас диагоналийн квадрат ${e2} - x^2$, суурийн талбай түүнээс $2$ дахин их: $B = 2({e2} - x^2)$.", f"The square of half the diagonal is ${e2} - x^2$, and the base area is $2$ times that: $B = 2({e2} - x^2)$."),
            (4, "m"): (f"Суурийн апофемийн квадрат ${e2} - x^2$, тал нь апофемоос $2$ дахин урт: $B = 4({e2} - x^2)$.", f"The square of the base apothem is ${e2} - x^2$, and the side is $2$ times the apothem: $B = 4({e2} - x^2)$."),
            (6, "l"): (f"Төвөөс орой хүртэлх зай суурийн тал $a$-тай тэнцүү тул $a^2 = {e2} - x^2$, $B = {hexa}a^2 = {hexa}({e2} - x^2)$.", f"The centre is as far from a vertex as the side $a$ is long, so $a^2 = {e2} - x^2$ and $B = {hexa}a^2 = {hexa}({e2} - x^2)$.")}[key]
    chk = {(4, "l"): f"Rational(1,3)*(sqrt(2)*sqrt({e2}-x**2))**2*x", (4, "m"): f"Rational(1,3)*(2*sqrt({e2}-x**2))**2*x", (6, "l"): f"Rational(1,3)*6*sqrt(3)/4*(sqrt({e2}-x**2))**2*x"}[key]
    altw = {(4, "l"): ("Хагас диагоналийг суурийн тал болгожээ.", "Half the diagonal was used as the side of the base."), (4, "m"): ("Суурийн апофемийг бүтэн тал болгожээ.", "The base apothem was used as the whole side."), (6, "l"): ("Суурийн зургаан гурвалжны зөвхөн нэгийг авчээ.", "Only one of the six triangles of the base was used.")}[key]
    return P(f"{nm[0]} пирамидын {wn[0]} ${e}$, өндөр $x$. Эзэлхүүн $V$-г $x$-ээр илэрхийлж, $V = \\ldots$ хэлбэрээр бичээрэй.", f"A {nm[1]} pyramid has {wn[1]} ${e}$ and height $x$. Express the volume $V$ in terms of $x$, in the form $V = \\ldots$",
             f"$V = {co}{body}$", [(f"$V = {big}{body}$", "no-third"), (f"$V = {alt}{body}$", "base", altw), (f"$V = {co}x({e2} + x^2)$", "added", ("Пифагорын теоремд $x^2$-ыг нэмжээ. Өндөр нь катет тул хасна.", "$x^2$ was added in the Pythagorean theorem. The height is a leg, so subtract."))],
             tuple(b + f" $V = {THIRD}Bx = {co}{body}$." for b in base),
             ("Суурийн талбайг эхлээд $x$-ээр бичээрэй.", "Write the base area with $x$ first."), [f"Eq(simplify({chk} - {ck}*x*({e2}-x**2)), 0)"])


@H.kind("figure", 3, [((1, 1), (2, 1), (3, 1), 40, 10), ((1, 2), (1, 1), (2, 1), 72, 8), ((2, 1), (2, 3), (1, 3), 60, 4)])
def _(k, l, m, v, x):
    pts, fc = pyramid3(3, 6, 6.5)
    fr = [Q(a, a + b) for a, b in (k, l, m)]
    for c, w, t in zip("KLM", "ABC", fr):
        pts[c] = mix(pts["S"], pts[w], t)
    same(vol(pts["S"], pts["K"], pts["L"], pts["M"]) / vol(pts["S"], pts["A"], pts["B"], pts["C"]) * v, x)
    pts["M"] = mix(pts["S"], pts["C"], 0.55)  # the ratio asked for is not drawn
    f1, f2, f3 = map(rat, fr)
    ab, al = rat(fr[0] * fr[1]), rat(Q(x, v))
    rr = lambda p: f"{p[0]} : {p[1]}"
    pair = lambda q: f"${q.p} : {q.q}$"
    return P(f"$SABC$ пирамидын эзэлхүүн ${v}$. $SA$, $SB$, $SC$ ирмэг дээр $K$, $L$, $M$ цэгийг авав. $SK : KA = {rr(k)}$, $SL : LB = {rr(l)}$. $SKLM$ пирамидын эзэлхүүн ${x}$ бол $SM : MC$ харьцааг хамгийн бага бүхэл тоонуудаар бичээрэй. Зураг масштабгүй.", f"The pyramid $SABC$ has volume ${v}$. The points $K$, $L$, $M$ are on the edges $SA$, $SB$, $SC$, with $SK : KA = {rr(k)}$ and $SL : LB = {rr(l)}$. The pyramid $SKLM$ has volume ${x}$. Write the ratio $SM : MC$ in the smallest whole numbers. The figure is not to scale.",
             f"${rr(m)}$", [(f"${m[1]} : {m[0]}$", "swapped", ("Энэ нь $MC : SM$ харьцаа.", "That is the ratio $MC : SM$.")), (pair(fr[2]), "whole-edge", ("Энэ нь $SM : SC$ харьцаа. $MC$ нь ирмэгийн үлдсэн хэсэг.", "That is the ratio $SM : SC$. $MC$ is the rest of the edge.")), (pair(Q(x, v)), "volumes-only", ("Энэ нь эзэлхүүний харьцаа. $SA$, $SB$ ирмэг дээрх харьцааг бас тооцно.", "That is the ratio of the volumes. The ratios on the edges $SA$ and $SB$ count too."))],
             (f"$SKL$ ба $SAB$ гурвалжны $S$ өнцөг ерөнхий тул талбайн харьцаа ${f1} \\cdot {f2} = {ab}$. $M$ ба $C$-ээс $SAB$ хавтгай хүртэлх зайн харьцаа ${F('SM', 'SC')}$. Тиймээс ${ab} \\cdot {F('SM', 'SC')} = {F(x, v)} = {al}$, ${F('SM', 'SC')} = {f3}$. $SM : MC = {rr(m)}$.", f"The triangles $SKL$ and $SAB$ share the angle at $S$, so their areas are in the ratio ${f1} \\cdot {f2} = {ab}$. The distances of $M$ and $C$ from the plane $SAB$ are in the ratio ${F('SM', 'SC')}$. So ${ab} \\cdot {F('SM', 'SC')} = {F(x, v)} = {al}$ and ${F('SM', 'SC')} = {f3}$. $SM : MC = {rr(m)}$."),
             ("$SAB$ хавтгай дээрх талсуудыг суурь болгоорой. $M$ ба $C$ хоёр орой болно.", "Take the faces in the plane $SAB$ as bases. $M$ and $C$ are then the apexes."), [f"Eq({v}*Rational({k[0]},{sum(k)})*Rational({l[0]},{sum(l)})*Rational({m[0]},{sum(m)}), {x})"],
             fig=poly3_fig(pts, fc, letters="SABCKLM", extra=[seg("K", "L", color="accent"), seg("L", "M", color="accent"), seg("M", "K", color="accent", **D_)], height=230))


@H.kind("figure", 3, [(3, 30, 6), (4, 15, 8), (6, 20, 5)])
def _(k, t, e):
    tot = k * t
    a = 2 * e * sin(radians(t / 2))
    pts, fc = pyramid3(k, a, sqrt(e * e - (a / 2 / sin(radians(180 / k))) ** 2))
    same(angle(pts["A"], pts["S"], pts["B"]), t)
    v = {90: e * R2, 60: sp.Integer(e), 120: e * R3}
    d = v[tot]
    same(2 * e * sin(radians(tot / 2)), d)
    nm = {3: ("гурвалжин $SABC$", "triangular pyramid $SABC$"), 4: ("дөрвөн өнцөгт $SABCD$", "square pyramid $SABCD$"), 6: ("зургаан өнцөгт $SABCDEF$", "hexagonal pyramid $SABCDEF$")}[k]
    st = f"{k}{X_}{t}^\\circ = {tot}^\\circ"
    fb = lambda x: (f"Дэлгээс дээр $S$ өнцгийг ${x}^\\circ$ гэж авчээ. Зөв нь ${st}$.", f"The angle at $S$ on the net was taken as ${x}^\\circ$. It is ${st}$.")
    end = {90: (f"тэгш өнцөгт гурвалжнаас $\\sqrt{{{e}^2 + {e}^2}} = {tx(d)}$.", f"from the right triangle it is $\\sqrt{{{e}^2 + {e}^2}} = {tx(d)}$."), 60: (f"${e}$ талтай зөв гурвалжин гарах тул урт нь ${tx(d)}$.", f"the triangle is equilateral with side ${e}$, so the length is ${tx(d)}$."), 120: (f"косинусын теоремоор $\\sqrt{{{e}^2 + {e}^2 + {e} \\cdot {e}}} = {tx(d)}$.", f"by the law of cosines it is $\\sqrt{{{e}^2 + {e}^2 + {e} \\cdot {e}}} = {tx(d)}$.")}[tot]
    return P(f"Зөв {nm[0]} пирамидын хажуу ирмэг ${e}$, $\\angle ASB = {t}^\\circ$. Шоргоолж $A$ оройгоос гарч, бүх хажуу талсыг дайран пирамидыг тойроод $A$-д буцаж ирэв. Хамгийн богино замын уртыг олоорой. {RAD[0]}", f"The regular {nm[1]} has lateral edge ${e}$ and $\\angle ASB = {t}^\\circ$. An ant starts at the vertex $A$, walks round the pyramid across all the lateral faces and comes back to $A$. Find the length of its shortest path. {RAD[1]}",
             n(d), [(n(2 * e), "through-S", ("Энэ нь $S$ хүртэл яваад буцах зам. Дэлгээс дээрх шулуун зам богино.", "That is the way up to $S$ and back. The straight line on the net is shorter.")), *[(n(v[x]), "net-angle", fb(x)) for x in v if x != tot]],
             (f"Хажуу гадаргууг $SA$-аар зүсэж дэлгэе. $A$ цэг хоёр газар гарна, $S$ дээрх өнцөг ${st}$. Хамгийн богино зам нь тэр хоёр цэгийг холбосон хэрчим: {end[0]}", f"Cut the lateral surface along $SA$ and unfold it. $A$ appears twice, and the angle at $S$ is ${st}$. The shortest path is the segment joining the two copies: {end[1]}"),
             ("Хажуу гадаргууг $SA$ ирмэгээр зүсэж хавтгайд дэлгээрэй.", "Cut the lateral surface along the edge $SA$ and lay it flat."), [eq(f"sqrt(2*{e}**2 - 2*{e}**2*cos({tot}*pi/180))", d)],
             fig=poly3_fig(pts, fc, letters="ABCDEF"[:k] + "S", height=230))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодохоосоо өмнө биетийг өөрөөр харах арга хайгаарай.", "Before you calculate, look for another way to see the solid."),
         ("Пирамидыг хайрцагт багтаах, хэсэглэх, туйлын байрлалыг нь олох замаар бодох.", "Solve by placing a pyramid in a box, cutting it up, or finding its extreme position."),
         ("Тохиромжтой талсыг суурь болгож, эзэлхүүнийг хэсгүүдийн нийлбэр эсвэл ялгавраар бичнэ.", "Choose a convenient face as the base and write a volume as a sum or difference of parts."))


@X.kind("figure", 3, [(4, 8), (2, 1), (6, 27)])
def _(a, v):
    m = a * sqrt(3) / 2
    pts = {"A": (0, -a / 2, 0), "B": (0, a / 2, 0), "C": (m, 0, 0), "S": (0, 0, m)}
    for u, w in ("AB", "BC", "CA", "SA", "SB"):
        same(dist(pts[u], pts[w]), a)
    same(vol(*pts.values()), v)
    b = Q(a * a, 4) * R3
    th, w = radians(65), radians(-25)  # drawn in another position, so that the picture gives nothing away
    pic = {"A": (-a / 2, 0, 0), "B": (a / 2, 0, 0), "C": (0, m, 0), "S": (0, m * cos(th), m * sin(th))}
    pic = {c: (x * cos(w) - y * sin(w), x * sin(w) + y * cos(w), z) for c, (x, y, z) in pic.items()}
    return P(f"$SABC$ пирамидын $SC$-ээс бусад таван ирмэг бүр ${a}$. $SC$ өөрчлөгдөхөд пирамидын эзэлхүүн хамгийн ихдээ хэд хүрэх вэ?", f"In the pyramid $SABC$ all five edges except $SC$ are ${a}$. As $SC$ changes, what is the greatest volume the pyramid can have?",
             n(v), [(n(Q(a ** 3, 12) * R2), "regular", ("Энэ нь $SC$ ч бусадтай тэнцүү үеийн эзэлхүүн. Өндөр нь түүнээс их байж болно.", "That is the volume when $SC$ equals the others. The height can be greater than that.")), (n(3 * v), "no-third"), (n(b * a / 3), "edge-as-height", (f"Өндөр {W(a, 'dat')} хүрэхгүй. $S$ цэг $AB$-ээс ${tx(a*R3/2)}$ зайд байдаг.", f"The height cannot reach ${a}$. $S$ is ${tx(a*R3/2)}$ away from $AB$."))],
             (f"$ABC$ суурь тогтмол: $B = {tx(b)}$. $SAB$ зөв гурвалжин $AB$-г тойрон эргэнэ. Түүний өндөр ${tx(a*R3/2)}$ тул пирамидын өндөр үүнээс хэтрэхгүй, $SAB \\perp ABC$ үед яг тэнцэнэ. $V = {THIRD} \\cdot {tx(b)} \\cdot {tx(a*R3/2)} = {v}$.", f"The base $ABC$ is fixed: $B = {tx(b)}$. The equilateral triangle $SAB$ turns about $AB$. Its height is ${tx(a*R3/2)}$, so the height of the pyramid cannot exceed that, and equals it when $SAB \\perp ABC$. $V = {THIRD} \\cdot {tx(b)} \\cdot {tx(a*R3/2)} = {v}$."),
             ("$SAB$ талсыг $AB$ ирмэг дээр эргэдэг хаалга гэж төсөөлөөрэй.", "Think of the face $SAB$ as a door that turns on the edge $AB$."), [eq(f"Rational(1,3)*({a}**2*sqrt(3)/4)*({a}*sqrt(3)/2)", v)],
             fig=poly3_fig(pic, ["ABC", "SAB", "SBC", "SCA"], letters="ABCS", height=200))


@X.kind("figure", 3, [(18, 8, 12), (27, 3, 9), (32, 18, 24)])
def _(u, w, g):
    k = sqrt(w / u)  # ratio of the sides of the two bases
    pts, fc = pyramid3(3, 6, 5, top=6 * k)
    lo, up, mid = vol(pts["a"], pts["A"], pts["B"], pts["C"]), vol(pts["C"], pts["a"], pts["b"], pts["c"]), vol(pts["a"], pts["B"], pts["C"], pts["b"])
    same(up / lo * u, w), same(mid / lo * u, g)
    B1, B2, h = 9 * sqrt(3), 9 * k * k * sqrt(3), 5
    t = u + w + g
    same(h / 3 * (B1 + B2 + sqrt(B1 * B2)) / lo * u, t)
    gm = f"{F('h', 3)}\\sqrt{{B_1B_2}} = \\sqrt{{{u}{X_}{w}}} = {g}"
    return P(f"$ABCA_1B_1C_1$ огтлогдсон пирамидын суурь нь $ABC$ ба $A_1B_1C_1$. $A_1ABC$ пирамидын эзэлхүүн ${u}$, $CA_1B_1C_1$ пирамидын эзэлхүүн ${w}$. Огтлогдсон пирамидын эзэлхүүнийг олоорой.", f"The bases of the frustum $ABCA_1B_1C_1$ are $ABC$ and $A_1B_1C_1$. The pyramid $A_1ABC$ has volume ${u}$ and the pyramid $CA_1B_1C_1$ has volume ${w}$. Find the volume of the frustum.",
             n(t), [(n(u + w), "two-parts", ("Энэ хоёр пирамид огтлогдсон пирамидыг бүтэн дүүргэхгүй. Дунд нь $A_1BCB_1$ үлдэнэ.", "The two pyramids do not fill the frustum. $A_1BCB_1$ is left between them.")), (n(Q(3 * (u + w), 2)), "averaged", ("Дунд хэсгийг хоёрын энгийн дундаж гэж авчээ. Энэ нь геометр дундаж.", "The middle part was taken as the ordinary average of the two. It is their geometric mean.")), (n(3 * u), "prism", ("Энэ нь ижил өндөртэй, $ABC$ суурьтай призмийн эзэлхүүн.", "That is the volume of the prism with base $ABC$ and the same height."))],
             (f"Өндөр $h$, суурийн талбай $B_1$, $B_2$ байг. ${F('B_1h', 3)} = {u}$, ${F('B_2h', 3)} = {w}$. Томьёоны үлдсэн гишүүн ${gm}$. $V = {u} + {w} + {g} = {t}$.", f"Let the height be $h$ and the base areas $B_1$, $B_2$. ${F('B_1h', 3)} = {u}$ and ${F('B_2h', 3)} = {w}$. The remaining term of the formula is ${gm}$. $V = {u} + {w} + {g} = {t}$."),
             ("Хоёр пирамидын өндөр огтлогдсон пирамидынхтай тэнцүү. Томьёоны гурван гишүүнтэй харьцуулаарай.", "Both pyramids are as high as the frustum. Compare them with the three terms of the formula."), [f"Eq({u} + {w} + sqrt({u}*{w}), {t})"],
             fig=poly3_fig(pts, fc, letters={k_: CL[k_] for k_ in "ABCabc"}, extra=[seg("a", "B", color="accent"), seg("a", "C", color="accent", **D_), seg("b", "C", color="accent")], height=210))


@X.kind("figure", 3, [(1, 2, 3), (2, 3, 4), (3, 4, 5)])
def _(x, y, z):
    pts = {"S": (0, 0, 0), "A": (x, y, 0), "B": (x, 0, z), "C": (0, y, z)}
    v = Q(x * y * z, 3)
    p, q, r = sp.sqrt(x * x + y * y), sp.sqrt(x * x + z * z), sp.sqrt(y * y + z * z)
    for (s, t), e in zip(("SA", "BC", "SB", "AC", "SC", "AB"), (p, p, q, q, r, r)):
        same(dist(pts[s], pts[t]), e)
    same(vol(*pts.values()), v)
    # the same solid stood on ABC, with AB in front
    fp, fq, fr = float(p), float(q), float(r)
    cx = (fq ** 2 + fr ** 2 - fp ** 2) / (2 * fr)
    cy = sqrt(fq ** 2 - cx ** 2)
    sx = fr - cx
    sy = (fp ** 2 - fr ** 2 + cx ** 2 + cy ** 2 - 2 * sx * cx) / (2 * cy)
    pic = {"A": (0, 0, 0), "B": (fr, 0, 0), "C": (cx, cy, 0), "S": (sx, sy, sqrt(fp ** 2 - sx ** 2 - sy ** 2))}
    for c, d in ("SA", "SB", "SC", "AB", "BC", "CA"):
        same(dist(pic[c], pic[d]), dist(pts[c], pts[d]))
    a2, b2, c2 = p ** 2, q ** 2, r ** 2
    end = f"V = xyz - {F('2xyz', 3)} = {F('xyz', 3)} = {rat(v)}"
    return P(f"$SABC$ пирамидад $SA = BC = {tx(p)}$, $SB = AC = {tx(q)}$, $SC = AB = {tx(r)}$. Эзэлхүүнийг олоорой.", f"In the pyramid $SABC$, $SA = BC = {tx(p)}$, $SB = AC = {tx(q)}$ and $SC = AB = {tx(r)}$. Find its volume.",
             n(v), [(n(3 * v), "box", ("Энэ нь пирамидыг багтаасан хайрцгийн эзэлхүүн. Дөрвөн буланг хасах ёстой.", "That is the volume of the box around the pyramid. Its four corners must be taken away.")), (n(v / 2), "one-corner", ("Энэ нь хайрцгаас тайрагдах нэг булангийн эзэлхүүн.", "That is the volume of one corner cut from the box.")), (n(2 * v), "corners", ("Энэ нь хайрцгаас тайрагдах дөрвөн булангийн нийт эзэлхүүн.", "That is the volume of the four corners cut from the box."))],
             (f"Пирамидыг хайрцагт хийвэл зургаан ирмэг нь зургаан талсын диагональ болно. Хайрцгийн хэмжээ $x$, $y$, $z$ бол $x^2 + y^2 = {a2}$, $x^2 + z^2 = {b2}$, $y^2 + z^2 = {c2}$. Эндээс $x = {x}$, $y = {y}$, $z = {z}$. Дөрвөн булангийн эзэлхүүн $4 \\cdot {F('xyz', 6)}$ тул ${end}$.", f"Put the pyramid in a box so that its six edges are diagonals of the six faces. If the box measures $x$, $y$, $z$, then $x^2 + y^2 = {a2}$, $x^2 + z^2 = {b2}$, $y^2 + z^2 = {c2}$. So $x = {x}$, $y = {y}$, $z = {z}$. The four corners take $4 \\cdot {F('xyz', 6)}$, so ${end}$."),
             ("Эсрэг ирмэгүүд тэнцүү. Тэдгээрийг нэг хайрцгийн эсрэг талсуудын диагональ гэж төсөөлөөрэй.", "Opposite edges are equal. Picture them as diagonals of opposite faces of one box."), [f"Eq({x}**2+{y}**2, {a2})", f"Eq({x}**2+{z}**2, {b2})", f"Eq({y}**2+{z}**2, {c2})", f"Eq({x}*{y}*{z} - 4*Rational({x}*{y}*{z},6), Rational({v.p},{v.q}))"],
             fig=poly3_fig(pic, ["SAB", "SBC", "SCA", "ABC"], letters="SABC", height=200))


@X.kind("reverse", 3, [12, 9, 18])
def _(a):
    h = Q(6 * a * a, a * a - 36)
    m = sp.sqrt(h * h + Q(a * a, 4))
    same(Q(a * a) * h / 3, a * a + 2 * a * m)
    e1 = f"{F(f'{a*a}h', 3)} = {a*a} + {2*a}m"
    return P(f"Зөв дөрвөн өнцөгт пирамидын суурийн тал ${a}$. Эзэлхүүний тоон утга нь бүтэн гадаргуугийн талбайн тоон утгатай тэнцүү. Пирамидын өндрийг олоорой.", f"A regular square pyramid has base side ${a}$. Its volume and its total surface area are the same number. Find the height of the pyramid.",
             n(h), [(n(m), "slant", ("Энэ нь хажуу талсын өндөр.", "That is the slant height.")), (n(Q(3 * a, a - 6)), "height-for-slant", ("Хажуу талсын өндрийн оронд пирамидын өндрийг хэрэглэжээ.", "The height of the pyramid was used in place of the slant height.")), (n(3 * a / sp.sqrt(a * a - 36)), "side-only", ("Суурийг тооцолгүй зөвхөн хажуу гадаргуутай тэнцүүлжээ.", "The volume was set equal to the lateral surface only, without the base."))],
             (f"$h$ нь өндөр, $m = \\sqrt{{h^2 + {rat(Q(a*a, 4))}}}$ нь хажуу талсын өндөр байг. ${e1}$, эндээс ${a}(h - 3) = 6m$. Квадрат зэрэгт дэвшүүлбэл ${a*a}(h - 3)^2 = 36h^2 + {9*a*a}$, ${a*a}(h^2 - 6h) = 36h^2$. $h \\ne 0$ тул ${a*a}(h - 6) = 36h$, $h = {rat(h)}$.", f"Let $h$ be the height and $m = \\sqrt{{h^2 + {rat(Q(a*a, 4))}}}$ the slant height. ${e1}$, so ${a}(h - 3) = 6m$. Squaring gives ${a*a}(h - 3)^2 = 36h^2 + {9*a*a}$, ${a*a}(h^2 - 6h) = 36h^2$. As $h \\ne 0$, ${a*a}(h - 6) = 36h$ and $h = {rat(h)}$."),
             ("Хажуу талсын өндрийг $h$-ээр бичиж, язгуурыг нэг талд үлдээгээд квадрат зэрэгт дэвшүүлээрэй. $h$ нь пирамидын өндөр.", "Let $h$ be the height. Write the slant height with $h$, leave the root alone on one side, and square."), [f"Eq(Rational({a}**2,3)*Rational({h.p},{h.q}), {a}**2 + 2*{a}*sqrt(Rational({h.p},{h.q})**2+Rational({a}**2,4)))"])


PARTS = [A, B, C, D, E, Fp, G, H, X]
