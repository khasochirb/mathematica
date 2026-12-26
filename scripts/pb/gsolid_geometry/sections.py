# -*- coding: utf-8 -*-
"""Solid Geometry · Cross-sections and similar solids (the last unit).

Skill: find the true shape a plane cuts out of a solid and measure it flat,
run k, k², k³ both ways, share a solid out in a given ratio, and take a glued
or drilled solid apart.
What goes wrong: a section read from the slanted drawing, points joined
through the inside of the solid, an area or a volume scaled by k once, the
distance measured from the base instead of the tip, a hidden face counted or
an inner wall forgotten.
Can do it: build a section from three points, find its perimeter and area
with plane geometry, split a volume with no lengths known, and choose the one
flat triangle that solves an exam problem.

`cut` finds every section from space coordinates; the figures draw what it
returns, and the asserts compare its perimeter or area with the key.
"""
import random
from math import acos, atan2, cos, degrees, gcd, isclose, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, big, box_fig, circle, dec, geo_fig, note, poly3_fig, polygon, prism3, pyramid3, rat, seg, table

UNIT, PREFIX = "cross-sections-and-similar-solids", "sol-cs"
TITLE = ("Огтлол ба төстэй биет", "Cross-Sections & Similar Solids")
BLURB = ("Суурьтай параллель огтлол, кубын, призмийн, пирамидын огтлолын хэлбэр ба хэмжээ, төстэй биетийн k, k², k³ дүрэм, биетийг өгсөн харьцаагаар хуваах, нийлмэл биет.",
         "Sections parallel to the base, the shape and size of sections of cubes, prisms and pyramids, the rules k, k², k³ for similar solids, cutting a solid in a given ratio, and combined solids.")
MASTERY = {
    "skill": ("Огтлолын жинхэнэ хэлбэрийг тогтоож хэмжээг нь бодно, төстэй биетийн харьцааг хоёр тийш хэрэглэнэ, нийлмэл биетийг хэсэглэнэ.",
              "Find the true shape and size of a section, use the ratios of similar solids both ways, and take combined solids apart."),
    "mistakes": [
        ("Огтлолыг налуу зургаас шууд хэмжих.", "Measuring a section on the slanted drawing."),
        ("Нэг талс дээр оршихгүй хоёр цэгийг огтлолын талаар холбох.", "Joining two points that are not on one face as a side of the section."),
        ("Зайг оройгоос биш, сууриас хэмжиж харьцаа авах.", "Taking the ratio of distances from the base, not from the tip."),
        ("Талбай, эзэлхүүнийг $k$-аар ганц удаа үржүүлэх.", "Multiplying an area or a volume by $k$ only once."),
        ("Наалдсан талсыг тооцох, өрөмдсөн нүхний ханыг мартах.", "Counting a glued face, or forgetting the wall of a drilled hole."),
    ],
    "canDo": ("Гурван цэгээр огтлол байгуулж, периметр, талбайг нь хавтгайн геометрээр бодож, эзэлхүүнийг урт мэдэхгүйгээр харьцаагаар хуваана.",
              "Build a section from three points, find its perimeter and area with plane geometry, and split a volume by ratios with no lengths known."),
}
WHY.update({
    "from-base": ("Харьцааг сууриас хэмжсэн зайгаар авчээ. Төстэй пирамид, конусын хэмжээ оройгоос эхэлнэ.", "The ratio was taken with the distance from the base. Similar pyramids and cones start at the tip."),
    "k-once": ("Уртын харьцааг ганц удаа хэрэглэжээ.", "The ratio of lengths was used only once."),
    "k-squared": ("$k^2$ нь талбайн харьцаа. Эзэлхүүнд $k^3$ хэрэгтэй.", "$k^2$ is the ratio of areas. Volumes need $k^3$."),
    "other-part": ("Энэ нь нөгөө хэсгийн хэмжээ.", "That is the size of the other part."),
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "no-half": ("Гурвалжны талбайн $\\frac{1}{2}$ үржүүлэгчийг мартжээ.", "The factor $\\frac{1}{2}$ in the area of a triangle was forgotten."),
    "wrong-word": ("Өөр өөр хэлбэр, хэмжээтэй биет авч шалгаарай.", "Test it on solids of different shapes and sizes."),
    "no-root": ("Сүүлд нь язгуур гаргахаа мартжээ.", "The root at the end was forgotten."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
ASK = (" «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", " Answer with always, sometimes or never.")
PI = ("Хариуг $\\pi$-ээр илэрхийлээрэй.", "Give the answer in terms of $\\pi$.")
ROOT = ("Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in simplest radical form.")


# --- numbers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pi_(v):
    v = Q(v)
    top = "\\pi" if v.p == 1 else f"{v.p}\\pi"
    return top if v.q == 1 else F(top, v.q)


def p_(v):
    return f"${pi_(v)}$"


def sr(k, m, r=2):
    """k times the root of m, as printed; the square factors of m come out."""
    k = Q(k)
    if r == 2:
        for i in range(30, 1, -1):
            if m % (i * i) == 0:
                k, m = k * i, m // (i * i)
    if m == 1:
        return rat(k)
    root = f"\\sqrt{{{m}}}" if r == 2 else f"\\sqrt[{r}]{{{m}}}"
    top = root if k.p == 1 else f"{k.p}{root}"
    return top if k.q == 1 else F(top, k.q)


def rootq(v):
    """The square root of a fraction, simplified, with no root below."""
    v = Q(v)
    return sr(Q(1, v.q), v.p * v.q)


def s_(k, m, r=2):
    return f"${sr(k, m, r)}$"


def whole(x):
    """The square root of a square number."""
    v = sp.sqrt(sp.Rational(x))
    assert v.is_Rational, x
    return v


def near(a, b):
    assert isclose(float(a), float(b), abs_tol=1e-7, rel_tol=1e-9), (float(a), float(b))


# --- space ------------------------------------------------------------------
def sub(p, q):
    return tuple(float(a) - float(b) for a, b in zip(p, q))


def dot(p, q):
    return sum(a * b for a, b in zip(p, q))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dist(p, q):
    d = sub(p, q)
    return sqrt(dot(d, d))


def mix(p, q, t):
    """The point t of the way from p to q."""
    return tuple(float(a) + float(t) * (float(b) - float(a)) for a, b in zip(p, q))


def cut(pts, faces, p, q, r):
    """The section of a convex solid by the plane through three points: its corners in order."""
    nrm = cross(sub(q, p), sub(r, p))
    size = sqrt(dot(nrm, nrm))
    assert size > 1e-9, "the three points lie on one line"
    f = lambda x: dot(nrm, sub(x, p)) / size
    found, on = [], []

    def add(x):
        for i, y in enumerate(found):
            if dist(x, y) < 1e-7:
                return i
        found.append(tuple(map(float, x)))
        return len(found) - 1
    for face in faces:
        hit = set()
        for u, v in zip(face, [*face[1:], face[0]]):
            a, b = f(pts[u]), f(pts[v])
            if abs(a) < 1e-9:
                hit.add(add(pts[u]))
            elif abs(b) > 1e-9 and a * b < 0:
                hit.add(add(mix(pts[u], pts[v], a / (a - b))))
        if len(hit) == 2 and hit not in on:
            on.append(hit)
    assert found, "the plane misses the solid"
    walk = [0]
    while True:
        nxt = [next(iter(h - {walk[-1]})) for h in on if walk[-1] in h]
        assert len(nxt) == 2, "the plane does not cut the solid"
        step = next((x for x in nxt if x not in walk), None)
        if step is None:
            return [found[i] for i in walk]
        walk.append(step)


def perim(poly):
    return sum(dist(p, q) for p, q in zip(poly, [*poly[1:], poly[0]]))


def area(poly):
    t = (0.0, 0.0, 0.0)
    for p, q in zip(poly[1:], poly[2:]):
        t = tuple(a + b for a, b in zip(t, cross(sub(p, poly[0]), sub(q, poly[0]))))
    return sqrt(dot(t, t)) / 2


def show(pts, faces, *polys, letters=(), labels=None, extra=(), height=200, more=None):
    """The solid with shaded sections; a side of a section is solid where its face is in sight, dashed otherwise."""
    pts = {**pts, **(more or {})}
    ids_ = {x for f in faces for x in f}
    mid = [sum(float(pts[k][i]) for k in ids_) / len(ids_) for i in range(3)]
    front = []
    for fc in faces:
        a, b, c = (pts[q] for q in tuple(fc)[:3])
        nr = cross(sub(b, a), sub(c, a))
        if (nr[0] * 0.42 - nr[1] + nr[2] * 0.34) * dot(nr, sub(a, mid)) > 1e-9:
            front.append((a, nr))
    objs = []
    for k, poly in enumerate(polys):
        ids = []
        for i, x in enumerate(poly):
            name = next((q for q, y in pts.items() if dist(x, y) < 1e-6), None)
            if name is None:
                name = f"s{k}{i}_"
                pts[name] = x
            ids.append(name)
        objs.append(polygon(*ids, fill=True, dashed=True, color="accent"))
        for u, v in zip(ids, [*ids[1:], ids[0]]):
            if any(abs(dot(nr, sub(pts[w], a))) < 1e-6 for a, nr in front for w in [u] if abs(dot(nr, sub(pts[v], a))) < 1e-6):
                objs.append(seg(u, v, color="accent"))
    return poly3_fig(pts, faces, labels=labels, letters=letters, extra=[*objs, *extra], height=height)


CF = ["ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad"]
EDGES = ("AB", "BC", "CD", "DA", "ab", "bc", "cd", "da", "Aa", "Bb", "Cc", "Dd")
SUB = {**{k: k for k in "ABCDKLMNPQRS"}, "a": "A₁", "b": "B₁", "c": "C₁", "d": "D₁"}


def box(w, d=None, h=None):
    """A box with the lettering of the lessons: A, B, C, D below, a, b, c, d for A₁, B₁, C₁, D₁."""
    d, h = d or w, h or w
    return {"A": (0, 0, 0), "B": (w, 0, 0), "C": (w, d, 0), "D": (0, d, 0), "a": (0, 0, h), "b": (w, 0, h), "c": (w, d, h), "d": (0, d, h)}


def L_(ids):
    return {i: SUB[i] for i in ids}


def crossings(u, three, s):
    """An exact check that the plane through three points crosses s edges of the cube and passes through no corner."""
    ex = [[sp.nsimplify(c) for c in p] for p in three]
    v, w = [sp.Matrix([a - b for a, b in zip(ex[i], ex[0])]) for i in (1, 2)]
    nr = v.cross(w)
    val = lambda k: nr.dot(sp.Matrix([sp.nsimplify(c) - b for c, b in zip(u[k], ex[0])]))
    assert all(val(k) != 0 for k in u)
    return "Eq(" + " + ".join(f"Heaviside(-({val(e[0])})*({val(e[1])}))" for e in EDGES) + f", {s})"


def tri_pyr(ab, bc, ca, s):
    """A triangular pyramid with AB in front and the tip at s; asserts that the base exists."""
    x = (ab * ab + ca * ca - bc * bc) / (2 * ab)
    y2 = ca * ca - x * x
    assert y2 > 0
    pts = {"A": (0, 0, 0), "B": (ab, 0, 0), "C": (x, sqrt(y2), 0), "S": s}
    near(dist(pts["B"], pts["C"]), bc)
    return pts, ["ABC", "ABS", "BCS", "CAS"]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Суурьтай параллель огтлол", "Sections parallel to the base"),
         ("Пирамид, конусын огтлолыг оройгоос хэмжсэн зайгаар бодоорой.", "In a pyramid or a cone, work with the distance from the tip."),
         ("Суурьтай параллель огтлолын урт, периметр, талбайг олох.", "Find lengths, perimeters and areas of sections parallel to the base."),
         ("Огтлол суурьтай төстэй. Оройгоос огтлол хүртэлх зайг бүтэн өндөрт харьцуулсан харьцааг $k$ гэвэл суурийн урт $k$-аар, талбай $k^2$-аар үржигдэнэ.", "The section is similar to the base. If $k$ is the distance from the tip to the section divided by the whole height, the sides of the base are multiplied by $k$ and its area by $k^2$."))


@A.kind("figure", 1, [(6, 8, 10, 1, 2), (9, 10, 11, 2, 3), (8, 10, 14, 3, 1)])
def _(a, b, c, p, q):
    t, k = a + b + c, Q(p, p + q)
    pts, fc = tri_pyr(a, b, c, (a * 0.62, b * 0.3, 1.25 * a))
    K, L, M = (mix(pts["S"], pts[x], k) for x in "ABC")
    poly = cut(pts, fc, K, L, M)
    near(perim(poly), t * k)
    return P(f"$SABC$ пирамидын суурийн талууд ${a}$, ${b}$, ${c}$. Суурьтай параллель хавтгай $SA$ ирмэгийг $K$ цэгт огтлох ба $SK : KA = {p} : {q}$. Огтлолын периметрийг олоорой.",
             f"The sides of the base of the pyramid $SABC$ are ${a}$, ${b}$ and ${c}$. A plane parallel to the base meets the edge $SA$ at $K$, and $SK : KA = {p} : {q}$. Find the perimeter of the section.",
             n(t * k), [(n(Q(t * p, q)), "part-whole", ("$SK$-г $KA$-д биш, бүтэн $SA$-д харьцуулна.", "Compare $SK$ with the whole of $SA$, not with $KA$.")), (n(Q(t * q, p + q)), "from-base"), (n(t * k * k), "squared", ("Периметр бол урт. $k$-г квадрат зэрэгт дэвшүүлэхгүй.", "A perimeter is a length, so $k$ is not squared.")), (n(t), "same-as-base", ("Призмд л огтлол суурьтайгаа тэнцүү байдаг.", "Only in a prism is the section equal to the base."))],
             (f"$\\frac{{SK}}{{SA}} = \\frac{{{p}}}{{{p+q}}}$. Суурийн периметр ${a} + {b} + {c} = {t}$ тул огтлолынх ${t} \\cdot \\frac{{{p}}}{{{p+q}}} = {rat(t*k)}$.",
              f"$\\frac{{SK}}{{SA}} = \\frac{{{p}}}{{{p+q}}}$. The perimeter of the base is ${a} + {b} + {c} = {t}$, so that of the section is ${t} \\cdot \\frac{{{p}}}{{{p+q}}} = {rat(t*k)}$."),
             ("$SK$ нь $SA$-ийн ямар хэсэг болохыг олоорой.", "Find what part of $SA$ the segment $SK$ is."), [f"Eq(({a}+{b}+{c})*Rational({p},{p}+{q}), {S(t*k)})"],
             fig=show(pts, fc, poly, letters=L_("ABCSK"), more={"K": K}))


@A.kind("open", 2, [(48, 4, 3), (50, 5, 2), (45, 3, 5)])
def _(B, H, c):
    return P(f"Пирамидын суурийн талбай ${B}$, өндөр ${H}$. Оройгоос $x$ зайд суурьтай параллель хавтгай татав. Огтлолын талбайг $x$-ээр илэрхийлж хялбарчлаарай.",
             f"A pyramid has base area ${B}$ and height ${H}$. A plane parallel to the base is drawn at a distance $x$ from the tip. Write the area of the section in terms of $x$ and simplify it.",
             f"${c}x^2$", [(f"${rat(Q(B, H))}x$", "k-once", ("Талбай $x$-тэй биш, $x^2$-тай пропорционал.", "The area is proportional to $x^2$, not to $x$.")), (f"${B}x^2$", "no-height", ("$x$-ийг өндөрт харьцуулаагүй байна.", "$x$ was not compared with the height.")), (f"${c}({H} - x)^2$", "from-base", ("$x$-ийг сууриас хэмжсэн гэж үзжээ.", "This takes $x$ as measured from the base."))],
             (f"$k = \\frac{{x}}{{{H}}}$. Талбай ${B} \\cdot \\frac{{x^2}}{{{H*H}}} = {c}x^2$.", f"$k = \\frac{{x}}{{{H}}}$. The area is ${B} \\cdot \\frac{{x^2}}{{{H*H}}} = {c}x^2$."),
             (f"$x = {H}$ үед талбай ${B}$ болох ёстой.", f"At $x = {H}$ the area must be ${B}$."), [f"Eq({B}*(x/{H})**2, {c}*x**2)"])


@A.kind("reverse", 2, [(50, 18, 10), (48, 27, 12), (45, 5, 18)])
def _(B, s, H):
    k = whole(Q(s, B))
    x = H - k * H
    pts, fc = pyramid3(4, sqrt(B), H)
    Z = mix(pts["S"], pts["O"], k)
    poly = cut(pts, fc, *(mix(pts["S"], pts[c], k) for c in "ABC"))
    near(area(poly), s)
    return P(f"Пирамидын өндөр ${H}$, суурийн талбай ${B}$. Суурьтай параллель огтлолын талбай ${s}$. Огтлолын хавтгай сууриас ямар зайд байгаа вэ?",
             f"A pyramid has height ${H}$ and base area ${B}$. The area of a section parallel to the base is ${s}$. How far from the base is the plane of the section?",
             n(x), [(n(k * H), "other-part", ("Энэ нь оройгоос огтлол хүртэлх зай.", "That is the distance from the tip to the section.")), (n(H - k * k * H), "no-root", ("Талбайн харьцаанаас квадрат язгуур гаргаж уртын харьцааг олно.", "Take the square root of the ratio of areas to get the ratio of lengths.")), (n(k * k * H), "no-root", ("Талбайн харьцаагаар өндрийг шууд үржүүлжээ. Эхлээд квадрат язгуур гаргана.", "The height was multiplied by the ratio of areas. Take the square root first."))],
             (f"$k^2 = \\frac{{{s}}}{{{B}}} = {rat(k*k)}$, $k = {rat(k)}$. Оройгоос огтлол хүртэл ${H} \\cdot {rat(k)} = {rat(k*H)}$, сууриас ${H} - {rat(k*H)} = {rat(x)}$.",
              f"$k^2 = \\frac{{{s}}}{{{B}}} = {rat(k*k)}$, so $k = {rat(k)}$. From the tip to the section it is ${H} \\cdot {rat(k)} = {rat(k*H)}$, and from the base ${H} - {rat(k*H)} = {rat(x)}$."),
             ("Талбайн харьцаанаас уртын харьцаа руу шилжээрэй.", "Go from the ratio of areas to the ratio of lengths."), [f"Eq({H} - {H}*sqrt(Rational({s},{B})), {S(x)})"],
             fig=show(pts, fc, poly, letters={"S": "S", "O": "O"}, extra=[seg("S", "O", dashed=True)]))


@A.kind("find-the-mistake", 2, [(9, 54, 3), (10, 75, 4), (8, 64, 2)])
def _(H, B, d):
    k = Q(H - d, H)
    ans, st = B * k * k, B * Q(d, H) ** 2
    pts, fc = pyramid3(4, sqrt(B), H)
    Z = mix(pts["S"], pts["O"], k)
    poly = cut(pts, fc, *(mix(pts["S"], pts[x], k) for x in "ABC"))
    near(area(poly), ans)
    return P(f"Пирамидын өндөр ${H}$, суурийн талбай ${B}$. Сууриас ${d}$ зайд суурьтай параллель хавтгай татав. Билгүүн огтлолын талбайг ${B} \\cdot \\left(\\frac{{{d}}}{{{H}}}\\right)^2 = {rat(st)}$ гэж олжээ. Алдааг засаж, зөв талбайг олоорой.",
             f"A pyramid has height ${H}$ and base area ${B}$. A plane parallel to the base is drawn at a distance ${d}$ from the base. Bilguun found the area of the section as ${B} \\cdot \\left(\\frac{{{d}}}{{{H}}}\\right)^2 = {rat(st)}$. Correct the mistake and find the right area.",
             n(ans), [(n(st), "student"), (n(B * k), "k-once", ("Оройгоос хэмжсэн нь зөв, гэвч талбайд харьцааны квадрат орно.", "Measuring from the tip is right, but an area takes the square of the ratio.")), (n(B - st), "subtracted", ("Талбайг хасаж болохгүй. Огтлол нь суурьтай төстэй дүрс.", "Areas are not subtracted here. The section is a figure similar to the base."))],
             (f"Харьцааг оройгоос авна: $k = \\frac{{{H} - {d}}}{{{H}}} = {rat(k)}$. Талбай ${B} \\cdot \\left({rat(k)}\\right)^2 = {rat(ans)}$.", f"The ratio is taken from the tip: $k = \\frac{{{H} - {d}}}{{{H}}} = {rat(k)}$. The area is ${B} \\cdot \\left({rat(k)}\\right)^2 = {rat(ans)}$."),
             ("Дээд жижиг пирамидын өндөр хэд вэ?", "What is the height of the small pyramid on top?"), [f"Eq({B}*Rational({H}-{d},{H})**2, {S(ans)})"],
             fig=show(pts, fc, poly, letters={"S": "S"}, extra=[seg("S", "Z", dashed=True), seg("Z", "O", dashed=True, color="accent")], more={"Z": Z}))


CLAIMS_A = [
    ("Призмийн бүх хажуу ирмэгийг суурьтай нь параллель хавтгайгаар огтлоход огтлолын талбай суурийн талбайтай тэнцүү байна.", "A plane parallel to the bases of a prism cuts all its lateral edges. The area of the section is equal to the area of the base.", 0,
     "Хажуу ирмэгүүд хоорондоо параллель тул огтлол нь суурийг яг хуулна. Шулуун ч, налуу ч призмд үнэн.", "The lateral edges are parallel to each other, so the section is an exact copy of the base. This is true for right and oblique prisms.", "Призмийн хажуу ирмэгүүд хоорондоо ямар байрлалтай вэ?", "How do the lateral edges of a prism lie to each other?"),
    ("Пирамидын өндрийн дундаж цэгийг дайрсан, суурьтай параллель огтлолын талбай суурийн талбайн хагастай тэнцүү байна.", "A section of a pyramid is parallel to the base and passes through the midpoint of the height. Its area is half of the area of the base.", 2,
     "Уртууд $2$ дахин багасах тул талбай ямар ч пирамидад суурийн $\\frac{1}{4}$ нь болно.", "Lengths are halved, so in any pyramid the area is $\\frac{1}{4}$ of the base.", "Огтлолын талууд суурийн талуудаас хэд дахин бага вэ?", "How many times shorter than the sides of the base are the sides of the section?"),
    ("Хавтгай цилиндрийг огтлоход огтлолын хүрээ нь тойрог байна.", "When a plane cuts a cylinder, the edge of the section is a circle.", 1,
     "Суурьтай параллель хавтгай тойрог үүсгэнэ. Тэнхлэгийг дайрсан хавтгай тэгш өнцөгт үүсгэнэ.", "A plane parallel to the base gives a circle. A plane through the axis gives a rectangle.", "Хавтгайг суурьтай параллель, дараа нь тэнхлэгийг дайруулан татаж үзээрэй.", "Try a plane parallel to the base, then a plane through the axis."),
]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, j, w1, w2, h1, h2 = CLAIMS_A[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэзээ үнэн бэ?" + ASK[0], f"“{en}” When is this true?" + ASK[1],
             WORDS[j], [(w, "wrong-word") for k, w in enumerate(WORDS) if k != j] + [(("тодорхойлох боломжгүй", "cannot be decided"), "wrong-word", ("Огтлолын хэлбэрийг төсөөлбөл шийдэж болно.", "Picturing the section is enough to decide."))],
             (w1, w2), (h1, h2), None)


def rounds(r, h, x, gap=0.6):
    """A cylinder and a cone of the same radius and height, side by side, cut at the height x."""
    e, u = 0.3 * r, 2 * r + gap * r
    k = 1 - float(x) / h
    pts = {"O": (0, 0), "T": (0, h), "A": (-r, 0), "B": (r, 0), "C": (r, h), "D": (-r, h), "K": (0, x),
           "o": (u, 0), "t": (u, h), "p": (u - r, 0), "q": (u + r, 0), "k": (u, x)}
    return geo_fig(pts, [circle("T", r, ry=e), arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), seg("A", "D"), seg("B", "C"), circle("K", r, ry=e, fill=True, color="accent"),
                         arc("o", r, 180, 360, ry=e), arc("o", r, 0, 180, ry=e, dashed=True), seg("p", "t"), seg("q", "t"), circle("k", k * r, ry=k * e, fill=True, color="accent")], height=190)


@A.kind("compare", 3, [(16, 9, 20), (9, 4, 12), (25, 4, 15)])
def _(a, b, H):
    k = whole(Q(b, a))
    x = H - k * H
    return P(f"Ижил радиустай, ${H}$ см ижил өндөртэй цилиндр ба конус ширээн дээр сууриараа зогсоно. Ширээтэй параллель хавтгай хоёуланг нь огтлоход цилиндрийн огтлолын талбай конусынхаас $\\frac{{{a}}}{{{b}}}$ дахин их байв. Хавтгай ширээнээс хэдэн см өндөрт байгаа вэ?",
             f"A cylinder and a cone with equal radii and the same height of ${H}$ cm stand with their bases on a table. A plane parallel to the table cuts both of them, and the section of the cylinder has $\\frac{{{a}}}{{{b}}}$ times the area of the section of the cone. How many cm above the table is the plane?",
             n(x), [(n(k * H), "from-tip", ("Энэ нь конусын оройгоос хавтгай хүртэлх зай.", "That is the distance from the tip of the cone to the plane.")), (n(H - k * k * H), "no-root", ("Талбайн харьцаанаас язгуур гаргаагүй байна.", "The root of the ratio of areas was not taken.")), (n(k * k * H), "no-root", ("Талбайн харьцаагаар өндрийг шууд үржүүлжээ.", "The height was multiplied by the ratio of the areas."))],
             (f"Цилиндрийн огтлол суурьтайгаа тэнцүү тул конусын огтлол суурийн $\\frac{{{b}}}{{{a}}}$ нь. $k = {rat(k)}$, оройгоос ${rat(k*H)}$ см. Ширээнээс ${H} - {rat(k*H)} = {rat(x)}$ см.",
              f"The section of the cylinder equals its base, so the section of the cone is $\\frac{{{b}}}{{{a}}}$ of the base. $k = {rat(k)}$, which is ${rat(k*H)}$ cm from the tip. From the table it is ${H} - {rat(k*H)} = {rat(x)}$ cm."),
             ("Цилиндрийн огтлол конусын суурьтай тэнцүү.", "The section of the cylinder is equal to the base of the cone."), [f"Eq(Rational({a},{b})*(1-{S(x)}/{H})**2, 1)"],
             fig=rounds(0.42 * H, H, float(x)))


@A.kind("multi-step", 3, [(2, 5, 42, 10), (1, 3, 24, 6), (3, 4, 14, 9)])
def _(p, q, D, H):
    c = Q(D, q * q - p * p)
    return P(f"Өндөр нь ${H}$ пирамидыг оройгоос нь ${p}$ ба ${q}$ зайд, суурьтай параллель хоёр хавтгайгаар огтлов. Хоёр огтлолын талбайн ялгавар ${D}$. Суурийн талбайг олоорой.",
             f"A pyramid of height ${H}$ is cut by two planes parallel to the base, at distances ${p}$ and ${q}$ from the tip. The areas of the two sections differ by ${D}$. Find the area of the base.",
             n(c * H * H), [(n(Q(D * H, q - p)), "k-once", ("Талбай зайтай биш, зайн квадраттай пропорционал.", "Areas are proportional to the square of the distance, not to the distance.")), (n(c * H), "k-once", ("Сүүлийн алхамд өндрийг квадрат зэрэгт дэвшүүлээгүй байна.", "The height was not squared in the last step.")), (n(Q(D * H * H, (q - p) ** 2)), "square-difference", (f"${q}^2 - {p}^2$ нь $({q} - {p})^2$ биш.", f"${q}^2 - {p}^2$ is not $({q} - {p})^2$."))],
             (f"Оройгоос $x$ зайд талбай $cx^2$ гэе. ${q*q}c - {p*p}c = {D}$, $c = {rat(c)}$. Суурь дээр $x = {H}$: ${rat(c)} \\cdot {H}^2 = {rat(c*H*H)}$.",
              f"Let the area at a distance $x$ from the tip be $cx^2$. ${q*q}c - {p*p}c = {D}$, so $c = {rat(c)}$. At the base $x = {H}$: ${rat(c)} \\cdot {H}^2 = {rat(c*H*H)}$."),
             ("Огтлолын талбай нь оройгоос хэмжсэн зайн квадраттай пропорционал.", "The area of a section is proportional to the square of its distance from the tip."), [f"Eq({S(c*H*H)}*Rational({q},{H})**2 - {S(c*H*H)}*Rational({p},{H})**2, {D})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Огтлолыг байгуулах", "Building a section"),
         ("Зөвхөн нэг талс дээр байгаа хоёр цэгийг холбож болно.", "Join two points only when they lie on one face."),
         ("Гурван цэгээр өгсөн огтлолын оройнууд, хэлбэр, талын тоог тогтоох.", "Find the corners, the shape and the number of sides of a section given by three points."),
         ("Хавтгай параллель хоёр талсыг параллель хэрчмүүдээр огтлоно. Нэг талсын хавтгайд орших ирмэг ба хэрчмийг сунгаж шинэ цэг олно.", "A plane cuts two parallel faces in parallel segments. Extend an edge and a segment that lie in the plane of one face to find a new point."))


MIDS = [("$K$ нь $AB$-ийн, $L$ нь $BC$-ийн, $M$ нь $CC_1$-ийн дундаж цэг", "$K$ is the midpoint of $AB$, $L$ of $BC$ and $M$ of $CC_1$", ("AB", "BC", "Cc"), 6),
        ("$K$ нь $AB$-ийн, $L$ нь $AD$-ийн, $M$ нь $CC_1$-ийн дундаж цэг", "$K$ is the midpoint of $AB$, $L$ of $AD$ and $M$ of $CC_1$", ("AB", "AD", "Cc"), 5),
        ("$K$ нь $AB$-ийн, $L$ нь $CD$-ийн, $M$ нь $AA_1$-ийн дундаж цэг", "$K$ is the midpoint of $AB$, $L$ of $CD$ and $M$ of $AA_1$", ("AB", "CD", "Aa"), 4)]
MIDWHY = {6: ("$KL$, $LM$ хэрчмүүдийг эсрэг талсууд дээр параллелиар давтана. Огтлол $6$ талсыг бүгдийг огтолж, талууд нь ирмэгүүдийн дундаж цэгүүдийг холбоно.", "Repeat the segments $KL$ and $LM$ as parallels on the opposite faces. The section meets all $6$ faces, and its sides join midpoints of edges."),
          5: ("$KL$ шулуун $CB$, $CD$ ирмэгийн үргэлжлэлийг огтолно. Тэдгээр цэгийг $M$-тэй холбоход $BB_1$, $DD_1$ ирмэг дээр хоёр орой нэмэгдэнэ. Нийт $5$ орой.", "The line $KL$ meets the edges $CB$ and $CD$ extended. Joining those points to $M$ gives two more corners, on $BB_1$ and $DD_1$. That makes $5$ corners."),
          4: ("$KL \\parallel AD$ тул хавтгай $AA_1D_1D$ талсыг $M$ цэгийг дайрсан, $AD$-тэй параллель хэрчмээр огтолно. Дөрөв дэх орой нь $DD_1$-ийн дундаж цэг. Нийт $4$ орой.", "Since $KL \\parallel AD$, the plane cuts the face $AA_1D_1D$ in a segment through $M$ parallel to $AD$. The fourth corner is the midpoint of $DD_1$. That makes $4$ corners.")}


def under(fig, k):
    """The letter of the point k goes below it: a stroke that is not drawn takes the place above, where it would run into another letter."""
    p = next(p for p in fig["geo"]["points"] if p["id"] == k)
    fig["geo"]["points"].append({"id": "k_", "x": p["x"], "y": p["y"] + 0.5})
    fig["geo"]["hidePoints"].append("k_")
    fig["geo"]["objects"].append(seg(k, "k_", bare=True))
    return fig


@B.kind("recall", 1, [2, 0, 1])
def _(i):
    u = box(4)
    mn, en, ids, s = MIDS[i]
    M = {k: mix(u[e[0]], u[e[1]], .5) for k, e in zip("KLM", ids)}
    assert s == len(cut(u, CF, *M.values()))
    return P(f"$ABCDA_1B_1C_1D_1$ кубд {mn}. $K$, $L$, $M$ цэгийг дайрсан хавтгайн огтлол хэдэн талтай олон өнцөгт вэ?", f"In the cube $ABCDA_1B_1C_1D_1$, {en}. How many sides does the section by the plane through $K$, $L$ and $M$ have?",
             n(s), [(n(3), "joined-inside", ("$K$, $L$, $M$-ийг шууд холбожээ. Нэг талс дээр байхгүй хоёр цэгийг холбосон хэрчим кубын дотуур явна.", "$K$, $L$ and $M$ were simply joined. A segment between two points that share no face runs through the inside of the cube."))] +
             [(n(v), "missed-corner", ("Хавтгай огтолж буй ирмэгүүдийг нэг бүрчлэн шалгаарай.", "Check one by one which edges the plane crosses.")) for v in (4, 5, 6) if v != s],
             MIDWHY[s], ("Нэг талс дээр байгаа хоёр цэгээс эхлээд, эсрэг талс дээр параллель хэрчим татаарай.", "Start with two points on one face, then draw the parallel on the opposite face."),
             [crossings(u, list(M.values()), s)], fig=under(poly3_fig({**u, **M}, CF, letters=L_("ABCDabcdKLM"), height=215), "K"))


@B.kind("figure", 2, [(6, 2), (10, 3), (9, 5)])
def _(a, x):
    u = box(a)
    K, N = (a, 0, x), (0, a, a - x)
    poly = cut(u, CF, u["A"], u["c"], K)
    assert len(poly) == 4 and any(dist(N, q) < 1e-9 for q in poly)
    return P(f"${a}$ ирмэгтэй кубын $BB_1$ ирмэг дээр $BK = {x}$ байх $K$ цэг авав. $A$, $K$, $C_1$ цэгийг дайрсан хавтгай $DD_1$ ирмэгийг $N$ цэгт огтолно. $DN$-ийн уртыг олоорой.",
             f"On the edge $BB_1$ of a cube with edge ${a}$ the point $K$ is taken so that $BK = {x}$. The plane through $A$, $K$ and $C_1$ meets the edge $DD_1$ at $N$. Find the length of $DN$.",
             n(a - x), [(n(x), "symmetric", ("$BK$ ба $DN$ тэнцүү биш. $AK$ нь $NC_1$-тэй параллель, $AN$ нь $KC_1$-тэй параллель.", "$BK$ and $DN$ are not equal. $AK$ is parallel to $NC_1$, and $AN$ to $KC_1$.")), (n(Q(a, 2)), "midpoint", ("$K$ дундаж цэг байсан бол л $N$ дундаж цэг болно.", "$N$ would be the midpoint only if $K$ were the midpoint.")), (n(a), "corner", ("$D_1$ орой энэ хавтгайд оршихгүй.", "The corner $D_1$ is not on this plane."))],
             (f"Параллель талсуудыг параллель хэрчмээр огтлох тул $AKC_1N$ параллелограмм, $AK = NC_1$. Эндээс $D_1N = BK = {x}$, $DN = {a} - {x} = {a-x}$.", f"Parallel faces are cut in parallel segments, so $AKC_1N$ is a parallelogram and $AK = NC_1$. Hence $D_1N = BK = {x}$ and $DN = {a} - {x} = {a-x}$."),
             ("$ABB_1A_1$ ба $DCC_1D_1$ талс параллель.", "The faces $ABB_1A_1$ and $DCC_1D_1$ are parallel."), [f"Eq(det(Matrix([[{a},0,{x}],[{a},{a},{a}],[0,{a},{a-x}]])), 0)"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdKN"), more={"K": K, "N": N}, height=215))


NAMES = {"sq": ("квадрат", "square"), "re": ("тэгш өнцөгт", "rectangle"), "rh": ("ромб", "rhombus"), "pa": ("параллелограмм", "parallelogram"), "tr": ("трапец", "trapezoid")}
QUADS = [("$A$, $C$ ба $A_1B_1$ ирмэгийн $K$ дундаж цэгийг", "$A$, $C$ and the midpoint $K$ of the edge $A_1B_1$", "AC", (2, 0, 4), "tr"),
         ("$A$, $C_1$ ба $BB_1$ ирмэгийн $K$ дундаж цэгийг", "$A$, $C_1$ and the midpoint $K$ of the edge $BB_1$", "Ac", (4, 0, 2), "rh"),
         ("$A$, $B$ ба $CC_1$ ирмэгийн $K$ дундаж цэгийг", "$A$, $B$ and the midpoint $K$ of the edge $CC_1$", "AB", (4, 4, 2), "re")]
QWHY = {"tr": ("Доод тал нь $AC$. Дээд талс дээрх тал түүнтэй параллель боловч $A_1C_1$-ийн хагастай тэнцүү. Нэг хос тал нь параллель, тэнцүү биш тул трапец.", "The lower side is $AC$. The side on the upper face is parallel to it but only half of $A_1C_1$. One pair of sides is parallel and unequal, so it is a trapezoid."),
        "rh": ("Ирмэг $a$ бол дөрвөн тал бүгд $\\sqrt{a^2 + \\frac{a^2}{4}}$. Диагоналиуд $a\\sqrt{3}$ ба $a\\sqrt{2}$ тэнцүү биш тул квадрат биш, ромб.", "If the edge is $a$, all four sides are $\\sqrt{a^2 + \\frac{a^2}{4}}$. The diagonals $a\\sqrt{3}$ and $a\\sqrt{2}$ are not equal, so it is a rhombus and not a square."),
        "re": ("$AB$ нь $BB_1C_1C$ талст перпендикуляр тул $AB \\perp BK$. $BK > BC = AB$ тул квадрат биш, тэгш өнцөгт.", "$AB$ is perpendicular to the face $BB_1C_1C$, so $AB \\perp BK$. Since $BK > BC = AB$, it is a rectangle and not a square.")}
QWRONG = {"tr": {"pa": ("Зөвхөн нэг хос тал нь параллель.", "Only one pair of sides is parallel."), "re": ("Дээд ба доод тал нь тэнцүү биш.", "The upper and the lower side are not equal."), "rh": ("Талууд нь бүгд тэнцүү биш.", "The sides are not all equal.")},
          "rh": {"pa": ("Энэ нь үнэн боловч хамгийн нарийн нэр биш. Талуудын уртыг жишээрэй.", "That is true but not the most exact name. Compare the lengths of the sides."), "sq": ("Диагоналиудын уртыг жишээрэй.", "Compare the lengths of the diagonals."), "re": ("Диагоналиуд нь тэнцүү биш.", "The diagonals are not equal.")},
          "re": {"pa": ("Энэ нь үнэн боловч хамгийн нарийн нэр биш. Өнцгүүдийг шалгаарай.", "That is true but not the most exact name. Check the angles."), "sq": ("$BK$ ба $AB$-ийн уртыг жишээрэй.", "Compare the lengths of $BK$ and $AB$."), "rh": ("$BK$ ба $AB$ тэнцүү биш.", "$BK$ and $AB$ are not equal.")}}
QCHECK = {"tr": ["Ne(sqrt(4**2+4**2), sqrt(2**2+2**2))", "Eq(Matrix([4,4,0]).cross(Matrix([2,2,0])).norm(), 0)"], "rh": ["Eq(sqrt(4**2+2**2), sqrt(4**2+(4-2)**2))", "Ne(4*sqrt(3), 4*sqrt(2))"], "re": ["Ne(sqrt(4**2+2**2), 4)", "Eq(Matrix([4,0,0]).dot(Matrix([0,4,2])), 0)"]}


@B.kind("figure", 2, [0, 1, 2])
def _(i):
    u = box(4)
    mn, en, (p, q), K, key = QUADS[i]
    poly = cut(u, CF, u[p], u[q], K)
    side = [dist(*e) for e in zip(poly, poly[1:] + poly[:1])]
    d1, d2 = dist(poly[0], poly[2]), dist(poly[1], poly[3])
    assert len(poly) == 4
    assert {"tr": abs(side[0] - side[2]) > .1 or abs(side[1] - side[3]) > .1, "rh": max(side) - min(side) < 1e-9 and abs(d1 - d2) > .1, "re": abs(d1 - d2) < 1e-9 and max(side) - min(side) > .1}[key]
    return P(f"$ABCDA_1B_1C_1D_1$ кубыг {mn} дайрсан хавтгайгаар огтлоход зурагт үзүүлсэн дөрвөн өнцөгт гарав. Квадрат, тэгш өнцөгт, ромб, параллелограмм, трапец гэсэн нэрсээс түүний хамгийн нарийн нэрийг бичээрэй.",
             f"The cube $ABCDA_1B_1C_1D_1$ is cut by the plane through {en}. The section is the quadrilateral in the figure. Write its most exact name: square, rectangle, rhombus, parallelogram or trapezoid.",
             NAMES[key], [(NAMES[k], "shape", t) for k, t in QWRONG[key].items()], QWHY[key],
             ("Талуудын уртыг Пифагорын теоремоор олж жишээрэй. Зураг налуу тул нүдээр бүү хэмжээрэй.", "Find the sides with the Pythagorean theorem and compare them. The drawing is slanted, so do not judge by eye."), QCHECK[key],
             fig=show(u, CF, poly, letters=L_("ABCDabcdK"), more={"K": K}, height=215))


@B.kind("multi-step", 3, [(8, 3, 6), (9, 4, 6), (10, 6, 4)])
def _(a, x, y):
    u = box(a)
    c = Q(x * (a - y), y)
    K, L, Pp = (a - x, 0, 0), (a, y, 0), (a + float(c), a, 0)
    near(cross(sub(L, K), sub(Pp, K))[2], 0)
    return P(f"Огтлол байгуулахын тулд ${a}$ ирмэгтэй кубын $AB$, $BC$ ирмэг дээр $BK = {x}$, $BL = {y}$ байх $K$, $L$ цэгийг аваад $KL$ шулууныг сунгав. Энэ шулуун $DC$ ирмэгийн үргэлжлэлийг $P$ цэгт огтолно. $CP$-ийн уртыг олоорой.",
             f"To build a section of a cube with edge ${a}$, the points $K$ on $AB$ and $L$ on $BC$ are taken with $BK = {x}$ and $BL = {y}$, and the line $KL$ is extended. It meets the edge $DC$ extended at $P$. Find the length of $CP$.",
             n(c), [(n(Q(x * y, a - y)), "inverted", ("Харьцааг урвуугаар нь авчээ. $CP$ нь $BK$-д, $CL$ нь $BL$-д харгалзана.", "The ratio is upside down. $CP$ matches $BK$, and $CL$ matches $BL$.")), (n(a - y), "leg", ("Энэ нь $CL$. $PCL$ гурвалжин адил хажуут биш.", "That is $CL$. The triangle $PCL$ is not isosceles.")), (n(x), "equal", ("$KBL$, $PCL$ гурвалжин төстэй боловч тэнцүү биш.", "The triangles $KBL$ and $PCL$ are similar but not equal.")), (n(x + a - y), "sum", ("$BK$ ба $CL$-ийг нэмжээ. Төстэй гурвалжны харьцаа хэрэгтэй.", "$BK$ and $CL$ were added. Use the ratio of similar triangles."))],
             (f"$CL = {a} - {y} = {a-y}$. $AB \\parallel DC$ тул $\\triangle KBL \\sim \\triangle PCL$. $\\frac{{CP}}{{BK}} = \\frac{{CL}}{{BL}}$, $CP = {x} \\cdot \\frac{{{a-y}}}{{{y}}} = {rat(c)}$.", f"$CL = {a} - {y} = {a-y}$. Since $AB \\parallel DC$, $\\triangle KBL \\sim \\triangle PCL$. $\\frac{{CP}}{{BK}} = \\frac{{CL}}{{BL}}$, so $CP = {x} \\cdot \\frac{{{a-y}}}{{{y}}} = {rat(c)}$."),
             ("Суурийн хавтгай дээр төстэй хоёр гурвалжин хайгаарай.", "Look for two similar triangles in the plane of the base."), [f"Eq(Rational({a}-{y},{y})*{x}, {S(c)})", f"Eq(det(Matrix([[{x},{y}],[{S(c)},{a-y}]])), 0)"],
             fig=poly3_fig({**u, "K": K, "L": L, "P": Pp}, CF, letters=L_("ABCDabcdKLP"), extra=[seg("K", "L", dashed=True, color="accent"), seg("L", "P", color="accent"), seg("C", "P", color="accent")], height=215))


def most(pts, faces, tries=2500):
    """The largest number of sides found among many random plane sections."""
    rnd, best = random.Random(5), 0
    v = [p for k, p in pts.items() if any(k in f for f in faces)]
    for _ in range(tries):
        w = [mix(rnd.choice(v), rnd.choice(v), rnd.random()) for _ in range(3)]
        try:
            best = max(best, len(cut(pts, faces, *w)))
        except AssertionError:
            pass
    return best


@B.kind("explain", 2, [("pr", 6), ("py", 5), ("pr", 3)])
def _(t, m):
    pts, fc = prism3(m, 3, 4) if t == "pr" else pyramid3(m, 3, 4.5)
    f = m + (2 if t == "pr" else 1)
    assert most(pts, fc) == f == len(fc)
    nm = {3: ("Гурвалжин", "triangular"), 5: ("Таван өнцөгт", "pentagonal"), 6: ("Зургаан өнцөгт", "hexagonal")}[m]
    so = ("призмийг", "prism") if t == "pr" else ("пирамидыг", "pyramid")
    cnt = (f"${m}$ хажуу талс, $2$ суурь", f"${m}$ lateral faces and $2$ bases") if t == "pr" else (f"${m}$ хажуу талс, $1$ суурь", f"${m}$ lateral faces and $1$ base")
    return P(f"{nm[0]} {so[0]} хавтгайгаар огтлоход гарах олон өнцөгт хамгийн олондоо хэдэн талтай байж болох вэ?", f"A {nm[1]} {so[1]} is cut by a plane. What is the largest number of sides the section can have?",
             n(f), [(n(m), "lateral-only", ("Хавтгай сууриудыг бас огтолж болно.", "The plane can cut the bases as well.") if t == "pr" else ("Хавтгай суурийг бас огтолж болно.", "The plane can cut the base as well.")), (n(3 * m if t == "pr" else 2 * m), "edges", ("Энэ нь ирмэгийн тоо. Огтлолын тал бүр нэг талс дээр оршино.", "That is the number of edges. Each side of the section lies on one face."))] +
             ([(n(m + 1), "one-base", ("Нэг суурийг нь орхижээ.", "One of the bases was left out."))] if t == "pr" else [(n(m + 2), "apex", ("Нэгээр илүү байна. Орой бол талс биш.", "That is one too many. The tip is not a face."))]),
             (f"Огтлолын тал бүр өөр талс дээр оршино. Талс нь {cnt[0]}, нийт ${f}$. Бүх талсыг огтлох хавтгай байдаг.", f"Every side of the section lies on a different face. There are {cnt[1]}, ${f}$ faces in all, and some plane does cut every one of them."),
             ("Огтлолын нэг тал хэдэн талс дээр оршдог вэ?", "On how many faces does one side of the section lie?"), [f"Eq({m} + {2 if t == 'pr' else 1}, {f})"],
             fig=poly3_fig(pts, fc, height=170))


FAR = {6: ("$PQ$ шулуун $BC$, $CD$ ирмэгийг, $PR$ шулуун $BB_1$, $A_1B_1$ ирмэгийг, $QR$ шулуун $DD_1$, $A_1D_1$ ирмэгийг огтолно. Нийт $6$ орой.", "The line $PQ$ crosses the edges $BC$ and $CD$, $PR$ crosses $BB_1$ and $A_1B_1$, and $QR$ crosses $DD_1$ and $A_1D_1$. That makes $6$ corners."),
       3: ("$PQ$, $PR$, $QR$ шулуун кубыг огтлохгүй. Хавтгай зөвхөн $C_1$ оройд нийлсэн $B_1C_1$, $C_1D_1$, $CC_1$ ирмэгийг огтолно. Нийт $3$ орой.", "The lines $PQ$, $PR$ and $QR$ miss the cube. The plane crosses only the edges $B_1C_1$, $C_1D_1$ and $CC_1$, which meet at the corner $C_1$. That makes $3$ corners."),
       5: ("$PQ$ шулуун $BC$, $CD$ ирмэгийг, $PR$ шулуун $BB_1$-ийг, $QR$ шулуун $DD_1$-ийг огтолно. $R$ нь өөрөө $AA_1$ дээр байна. Нийт $5$ орой.", "The line $PQ$ crosses the edges $BC$ and $CD$, $PR$ crosses $BB_1$, and $QR$ crosses $DD_1$. $R$ itself is on $AA_1$. That makes $5$ corners.")}


@B.kind("figure", 3, [(4, 6, 6), (3, 7, 7), (4, 6, 3)])
def _(a, t, z):
    u = box(a)
    E = {"P": (t, 0, 0), "Q": (0, t, 0), "R": (0, 0, z)}
    s = len(cut(u, CF, *E.values()))
    assert s == {(4, 6, 6): 6, (3, 7, 7): 3, (4, 6, 3): 5}[(a, t, z)]
    fb = lambda v: ("$PQR$ гурвалжны зарим хэсэг кубын гадна байгааг тооцоогүй байна.", "Part of the triangle $PQR$ is outside the cube, and that was not taken into account.") if v == 3 else ("Хавтгай аль ирмэгүүдийг огтлохыг нэг бүрчлэн шалгаарай.", "Check one by one which edges the plane crosses.")
    return P(f"Кубын ирмэг ${a}$. $AB$, $AD$, $AA_1$ цацраг дээр $AP = {t}$, $AQ = {t}$, $AR = {z}$ байх $P$, $Q$, $R$ цэг авав. $PQR$ хавтгай кубыг огтлоход хэдэн талтай олон өнцөгт гарах вэ?",
             f"The edge of a cube is ${a}$. The points $P$, $Q$ and $R$ are on the rays $AB$, $AD$ and $AA_1$ with $AP = {t}$, $AQ = {t}$ and $AR = {z}$. How many sides does the section of the cube by the plane $PQR$ have?",
             n(s), [(n(v), "outside", fb(v)) for v in (3, 4, 6, 5) if v != s],
             FAR[s], ("$PQ$, $PR$, $QR$ шулуун кубын аль ирмэгүүдийг огтлохыг олоорой.", "Find which edges of the cube the lines $PQ$, $PR$ and $QR$ cross."),
             [crossings(u, list(E.values()), s)],
             fig=poly3_fig({**u, **E}, CF, letters=L_("ABCDabcdPQR"), extra=[seg("B", "P"), seg("D", "Q", dashed=True), *([seg("a", "R")] if z > a else [])], height=230))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Кубын огтлолын хэмжээ", "Measuring sections of a cube"),
         ("Огтлолыг хавтгай дээр жинхэнэ уртаар нь дахин зураарай.", "Draw the section again, flat and with its true lengths."),
         ("Кубын огтлолын периметр, талбайг ба огтлолоор нь ирмэгийг олох.", "Find perimeters and areas of sections of a cube, and the edge from a section."),
         ("Талуудыг нь талс дээрх тэгш өнцөгт гурвалжнаас Пифагорын теоремоор олно.", "Get the sides from right triangles on the faces with the Pythagorean theorem."))


@C.kind("direct", 1, [(4, 3), (8, 6), (12, 5)])
def _(a, x):
    s = whole(a * a + x * x)
    u, K = box(a), (a, a, x)
    poly = cut(u, CF, u["A"], u["B"], K)
    near(area(poly), a * s)
    return P(f"Кубын ирмэг ${a}$. $CC_1$ ирмэг дээрх $K$ цэгийн хувьд $CK = {x}$. $A$, $B$, $K$ цэгийг дайрсан огтлолын талбайг олоорой.", f"The edge of a cube is ${a}$. The point $K$ on the edge $CC_1$ has $CK = {x}$. Find the area of the section through $A$, $B$ and $K$.",
             n(a * s), [(n(a * a), "face", ("Энэ нь талсын талбай. $BK$ нь ирмэгээс урт.", "That is the area of a face. $BK$ is longer than the edge.")), (n(Q(a * s, 2)), "triangle", ("Огтлол нь гурвалжин биш. Дөрөв дэх орой нь $DD_1$ дээр байна.", "The section is not a triangle. Its fourth corner is on $DD_1$.")), (n(a * (a + x)), "added", ("$BK$ нь $BC + CK$ биш, гипотенуз.", "$BK$ is not $BC + CK$ but a hypotenuse."))],
             (f"Огтлол нь тэгш өнцөгт. Нэг тал нь $AB = {a}$, нөгөө нь $BK = \\sqrt{{{a}^2 + {x}^2}} = {s}$. Талбай ${a} \\cdot {s} = {a*s}$.", f"The section is a rectangle. One side is $AB = {a}$, the other $BK = \\sqrt{{{a}^2 + {x}^2}} = {s}$. The area is ${a} \\cdot {s} = {a*s}$."),
             ("$AB$ нь $BK$-д перпендикуляр.", "$AB$ is perpendicular to $BK$."), [f"Eq({a}*sqrt({a}**2+{x}**2), {a*s})"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdK"), more={"K": K}, height=215))


@C.kind("reverse", 2, [4, 6, 8])
def _(a):
    u = box(a)
    poly = cut(u, CF, u["A"], u["C"], u["b"])
    near(area(poly), a * a / 2 * sqrt(3))
    r = sr(Q(a * a, 2), 3)
    return P(f"Кубын $A$, $C$, $B_1$ оройг дайрсан огтлолын талбай ${r}$. Кубын ирмэгийг олоорой.", f"The section of a cube through the corners $A$, $C$ and $B_1$ has area ${r}$. Find the edge of the cube.",
             n(a), [(s_(a, 2), "side", ("Энэ нь гурвалжны тал буюу талсын диагональ.", "That is the side of the triangle, a diagonal of a face.")), (s_(Q(a, 2), 2), "area-formula", ("Адил талт гурвалжны талбай $\\frac{s^2\\sqrt{3}}{4}$. Хуваарьт $4$-ийн оронд $2$ авчээ.", "The area of an equilateral triangle is $\\frac{s^2\\sqrt{3}}{4}$. The denominator $2$ was used in place of $4$.")), (n(a * a), "no-root")],
             (f"Огтлол нь $s$ талтай адил талт гурвалжин: $\\frac{{s^2\\sqrt{{3}}}}{{4}} = {r}$, $s^2 = {2*a*a}$. Кубын ирмэг $a$ бол $s$ нь талсын диагональ: $s^2 = 2a^2$, $a^2 = {a*a}$, $a = {a}$.", f"The section is an equilateral triangle with side $s$: $\\frac{{s^2\\sqrt{{3}}}}{{4}} = {r}$, $s^2 = {2*a*a}$. If the edge of the cube is $a$, then $s$ is a diagonal of a face: $s^2 = 2a^2$, $a^2 = {a*a}$, $a = {a}$."),
             ("Огтлолын гурван тал бүгд талсын диагональ.", "All three sides of the section are diagonals of faces."), [f"Eq(sqrt(3)/4*(2*{a}**2), {S(Q(a*a, 2))}*sqrt(3))"],
             fig=show(u, CF, poly, letters=L_("ABCDabcd"), height=215))


@C.kind("figure", 2, [2, 4, 6])
def _(a):
    u, K, N = box(a), (a, 0, a / 2), (0, a, a / 2)
    poly = cut(u, CF, u["A"], u["c"], K)
    k = Q(a * a, 2)
    near(area(poly), float(k) * sqrt(6))
    return P(f"Кубын ирмэг ${a}$. $K$, $N$ нь $BB_1$, $DD_1$ ирмэгийн дундаж цэгүүд. $AKC_1N$ огтлолын талбайг олоорой. {ROOT[0]}", f"The edge of a cube is ${a}$, and $K$ and $N$ are the midpoints of the edges $BB_1$ and $DD_1$. Find the area of the section $AKC_1N$. {ROOT[1]}",
             s_(k, 6), [(s_(2 * k, 6), "no-half", ("Ромбын талбай нь диагоналиудын үржвэрийн хагас.", "The area of a rhombus is half the product of its diagonals.")), (n(Q(5 * a * a, 4)), "square", ("Огтлолыг квадрат гэж үзжээ. Талууд нь тэнцүү боловч өнцөг нь тэгш биш.", "The section was taken for a square. Its sides are equal but its angles are not right.")), (s_(2 * k, 2), "diagonal-section", ("Энэ нь $BDD_1B_1$ диагональ огтлолын талбай.", "That is the area of the diagonal section $BDD_1B_1$."))],
             (f"$AKC_1N$ нь ромб. $AC_1 = {sr(a, 3)}$, $KN = BD = {sr(a, 2)}$. Талбай $\\frac{{1}}{{2}} \\cdot {sr(a, 3)} \\cdot {sr(a, 2)} = {sr(k, 6)}$.", f"$AKC_1N$ is a rhombus. $AC_1 = {sr(a, 3)}$ and $KN = BD = {sr(a, 2)}$. The area is $\\frac{{1}}{{2}} \\cdot {sr(a, 3)} \\cdot {sr(a, 2)} = {sr(k, 6)}$."),
             ("Огтлолын хоёр диагоналийг олоорой.", "Find the two diagonals of the section."), [f"Eq(sqrt(3*{a}**2)*sqrt(2*{a}**2)/2, {S(k)}*sqrt(6))"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdKN"), more={"K": K, "N": N}, height=215))


@C.kind("multi-step", 2, [4, 6, 10])
def _(a):
    h = Q(a, 2)
    u, K = box(a), (a / 2, 0, a)
    poly = cut(u, CF, u["A"], u["C"], K)
    near(perim(poly), 3 * float(h) * sqrt(2) + a * sqrt(5))
    ans = lambda x, y: f"${sr(x, 2)} + {sr(y, 5)}$"
    return P(f"Кубын ирмэг ${a}$, $K$ нь $A_1B_1$ ирмэгийн дундаж цэг. $A$, $C$, $K$ цэгийг дайрсан огтлолын периметрийг олоорой. {ROOT[0]}", f"The edge of a cube is ${a}$ and $K$ is the midpoint of the edge $A_1B_1$. Find the perimeter of the section through $A$, $C$ and $K$. {ROOT[1]}",
             ans(3 * h, a), [(ans(2 * a, a), "parallelogram", ("Дээд тал нь $AC$-тэй тэнцүү биш, түүний хагас.", "The upper side is not equal to $AC$ but half of it.")), (ans(3 * h, h), "one-leg", ("Трапецын хажуу тал хоёр байдаг. Нэгийг нь орхижээ.", "The trapezoid has two legs. One was left out.")), (f"${sr(3*h, 2)} + {2*a}$", "slanted", ("$AK$ налуу хэрчим тул ирмэгээс урт.", "$AK$ is a slanted segment, so it is longer than the edge."))],
             (f"$AC = {sr(a, 2)}$, дээд тал нь түүний хагас ${sr(h, 2)}$. Хажуу талууд $\\sqrt{{{a}^2 + {rat(h)}^2}} = {sr(h, 5)}$. Периметр ${sr(a, 2)} + {sr(h, 2)} + 2 \\cdot {sr(h, 5)} = {sr(3*h, 2)} + {sr(a, 5)}$.", f"$AC = {sr(a, 2)}$ and the upper side is half of it, ${sr(h, 2)}$. The legs are $\\sqrt{{{a}^2 + {rat(h)}^2}} = {sr(h, 5)}$. The perimeter is ${sr(a, 2)} + {sr(h, 2)} + 2 \\cdot {sr(h, 5)} = {sr(3*h, 2)} + {sr(a, 5)}$."),
             ("Хавтгай дээд талсыг $AC$-тэй параллель хэрчмээр огтолно.", "The plane cuts the upper face in a segment parallel to $AC$."), [f"Eq({a}*sqrt(2) + {a}*sqrt(2)/2 + 2*sqrt({a}**2+Rational({a},2)**2), {S(3*h)}*sqrt(2)+{a}*sqrt(5))"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdK"), more={"K": K}, height=215))


@C.kind("reverse", 3, [4, 8, 10])
def _(a):
    u = box(a)
    poly = cut(u, CF, (a / 2, 0, 0), (a, a / 2, 0), (a, a, a / 2))
    k = Q(3 * a * a, 4)
    assert len(poly) == 6
    near(area(poly), float(k) * sqrt(3))
    return P(f"Зурагт кубын зургаан ирмэгийн дундаж цэгийг дайрсан огтлолыг үзүүлэв. Энэ нь зөв зургаан өнцөгт бөгөөд талбай нь ${sr(k, 3)}$. Кубын бүтэн гадаргуугийн талбайг олоорой.", f"The figure shows the section of a cube through the midpoints of six of its edges. It is a regular hexagon with area ${sr(k, 3)}$. Find the total surface area of the cube.",
             n(6 * a * a), [(n(3 * a * a), "side", ("Зургаан өнцөгтийн талыг кубын ирмэг гэж үзжээ.", "The side of the hexagon was taken for the edge of the cube.")), (n(a * a), "one-face", ("Энэ нь нэг талсын талбай.", "That is the area of one face.")), (n(a ** 3), "volume", ("Энэ нь кубын эзэлхүүн.", "That is the volume of the cube."))],
             (f"$s$ талтай зөв зургаан өнцөгтийн талбай $\\frac{{3\\sqrt{{3}}}}{{2}}s^2$ тул $s^2 = {rat(Q(a*a, 2))}$. Кубын ирмэг $a$ бол $s$ нь талсын диагоналийн хагас: $s^2 = \\frac{{a^2}}{{2}}$, $a^2 = {a*a}$. Гадаргуу $6 \\cdot {a*a} = {6*a*a}$.", f"A regular hexagon with side $s$ has area $\\frac{{3\\sqrt{{3}}}}{{2}}s^2$, so $s^2 = {rat(Q(a*a, 2))}$. If the edge of the cube is $a$, then $s$ is half a diagonal of a face: $s^2 = \\frac{{a^2}}{{2}}$, $a^2 = {a*a}$. The surface is $6 \\cdot {a*a} = {6*a*a}$."),
             ("Зургаан өнцөгтийн талыг кубын ирмэгээр илэрхийлээрэй.", "Write the side of the hexagon in terms of the edge of the cube."), [f"Eq(6*sqrt(3)/4*({a}*sqrt(2)/2)**2, {S(k)}*sqrt(3))", f"Eq(6*{a}**2, {6*a*a})"],
             fig=show(u, CF, poly, height=200))


@C.kind("find-the-mistake", 3, [(10, 8, 7), (14, 12, 7), (20, 12, 17)])
def _(a, p, q):
    h = whole(Q(p * p, 2) + q * q)
    st = Q(p * p + q * q, 2)
    u = box(a)
    M = {"K": (a, a - p, 0), "L": (a - p, a, 0), "M": (a, a, q)}
    poly = cut(u, CF, *M.values())
    near(area(poly), p * float(h) / sqrt(2))
    r = f"\\sqrt{{{p*p+q*q}}}"
    return P(f"Кубын $CB$, $CD$, $CC_1$ ирмэг дээр $CK = {p}$, $CL = {p}$, $CM = {q}$ байх $K$, $L$, $M$ цэг авав. Анужин: «$KM = LM = {r}$. $C$ орой дээр тэгш өнцөг байдаг тул $\\angle KML = 90^\\circ$. Талбай нь ${rat(st)}$.» Алдааг засаж, $KLM$ огтлолын зөв талбайг олоорой. {ROOT[0]}",
             f"The points $K$, $L$ and $M$ are on the edges $CB$, $CD$ and $CC_1$ of a cube with $CK = {p}$, $CL = {p}$ and $CM = {q}$. Anujin says, “$KM = LM = {r}$. There is a right angle at the corner $C$, so $\\angle KML = 90^\\circ$. The area is ${rat(st)}$.” Correct the mistake and find the right area of the section $KLM$. {ROOT[1]}",
             s_(Q(p * h, 2), 2), [(n(st), "student"), (n(Q(p * p, 2)), "projection", ("Энэ нь суурь дээрх $KCL$ гурвалжны талбай.", "That is the area of the triangle $KCL$ on the base.")), (s_(p * h, 2), "no-half")],
             (f"$\\angle KML$ нь $\\angle KCL$ биш. $KL = {sr(p, 2)}$, хагас нь ${sr(Q(p, 2), 2)}$. $M$-ээс $KL$-д буулгасан өндөр $\\sqrt{{{p*p+q*q} - {rat(Q(p*p, 2))}}} = {h}$. Талбай $\\frac{{1}}{{2}} \\cdot {sr(p, 2)} \\cdot {h} = {sr(Q(p*h, 2), 2)}$.", f"$\\angle KML$ is not $\\angle KCL$. $KL = {sr(p, 2)}$, and half of it is ${sr(Q(p, 2), 2)}$. The height from $M$ to $KL$ is $\\sqrt{{{p*p+q*q} - {rat(Q(p*p, 2))}}} = {h}$. The area is $\\frac{{1}}{{2}} \\cdot {sr(p, 2)} \\cdot {h} = {sr(Q(p*h, 2), 2)}$."),
             ("$KLM$ адил хажуут гурвалжин. $KL$ сууринд нь өндөр буулгаарай.", "$KLM$ is an isosceles triangle. Draw its height to the base $KL$."), [f"Eq(Rational(1,2)*sqrt(2*{p}**2)*sqrt({p}**2+{q}**2-Rational({p}**2,2)), {S(Q(p*h, 2))}*sqrt(2))"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdKLM"), more=M, height=215))


@C.kind("reverse", 4, [3, 5, 4])
def _(a):
    u, K = box(a), (a, 0, a * .3)
    poly = cut(u, CF, u["A"], u["c"], K)
    half = lambda t: sqrt(a * a + t * t) + sqrt(a * a + (a - t) ** 2)
    assert min(range(0, 101), key=lambda i: half(a * i / 100)) == 50
    near(perim(poly), 2 * half(a * .3))
    near(2 * half(a / 2), 2 * a * sqrt(5))
    return P(f"Кубын ирмэг ${a}$. $K$ цэг $BB_1$ ирмэгээр хөдөлнө. $A$, $K$, $C_1$ цэгийг дайрсан огтлолын периметрийн хамгийн бага утгыг олоорой. {ROOT[0]}", f"The edge of a cube is ${a}$. The point $K$ moves along the edge $BB_1$. Find the least possible perimeter of the section through $A$, $K$ and $C_1$. {ROOT[1]}",
             s_(2 * a, 5), [(s_(a, 5), "half", ("Энэ нь $AK + KC_1$. Периметр түүнээс хоёр дахин их.", "That is $AK + KC_1$. The perimeter is twice as much.")), (s_(2 * a, 3), "diagonal", ("$AC_1$ диагоналийг хоёр дахин авчээ. $K$ цэг энэ диагональ дээр оршихгүй.", "The diagonal $AC_1$ was doubled. The point $K$ is not on that diagonal.")), (f"${2*a} + {sr(2*a, 2)}$", "corner", ("$K$ ирмэгийн үзүүрт байх үеийн периметр. Энэ нь хамгийн бага биш.", "That is the value when $K$ is at an end of the edge. It is not the least."))],
             (f"Огтлол нь параллелограмм тул периметр $2(AK + KC_1)$. $BB_1$-ээр нийлсэн хоёр талсыг дэлгэвэл ${2*a} \\times {a}$ тэгш өнцөгт гарна. $AK + KC_1$-ийн хамгийн бага утга нь түүний диагональ $\\sqrt{{{4*a*a} + {a*a}}} = {sr(a, 5)}$. Периметр ${sr(2*a, 5)}$.", f"The section is a parallelogram, so its perimeter is $2(AK + KC_1)$. Unfold the two faces that meet in $BB_1$ into a rectangle ${2*a} \\times {a}$. The least $AK + KC_1$ is its diagonal $\\sqrt{{{4*a*a} + {a*a}}} = {sr(a, 5)}$. The perimeter is ${sr(2*a, 5)}$."),
             ("$BB_1$ ирмэгээр нийлсэн хоёр талсыг нэг хавтгайд дэлгээрэй.", "Unfold the two faces that meet in the edge $BB_1$ into one plane."), [f"Eq(2*sqrt((2*{a})**2+{a}**2), {2*a}*sqrt(5))"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdK"), more={"K": K}, height=215))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Призм, пирамидын огтлол", "Sections of prisms and pyramids"),
         ("Огтлолын тал бүр аль талс дээр байгааг нэрлээрэй.", "Name the face on which each side of the section lies."),
         ("Призм, пирамидын өгсөн цэгүүдийг дайрсан огтлолын периметр, талбайг олох.", "Find perimeters and areas of sections of prisms and pyramids through given points."),
         ("Хавтгай талсын нэг ирмэгтэй параллель бол тэр талсыг мөн тэр ирмэгтэй параллель хэрчмээр огтолно.", "If the plane is parallel to an edge of a face, it cuts that face in a segment parallel to the edge."))


@D.kind("direct", 1, [6, 4, 10])
def _(a):
    pts, fc = pyramid3(4, a, a / sqrt(2))
    near(dist(pts["S"], pts["A"]), a)
    poly = cut(pts, fc, pts["S"], pts["A"], pts["C"])
    v = Q(a * a, 2)
    near(area(poly), v)
    return P(f"$SABCD$ пирамидын суурь нь квадрат, найман ирмэг нь бүгд ${a}$. $SAC$ огтлолын талбайг олоорой.", f"The base of the pyramid $SABCD$ is a square and all eight edges are ${a}$. Find the area of the section $SAC$.",
             n(v), [(s_(v / 2, 3), "equilateral", ("Энэ нь хажуу талсын талбай. $AC$ нь ирмэгээс урт.", "That is the area of a lateral face. $AC$ is longer than an edge.")), (n(a * a), "no-half"), (s_(v, 2), "side-as-height", ("$SA$ ирмэгийг $AC$-д буулгасан өндөр гэж үзжээ.", "The edge $SA$ was taken for the height to $AC$."))],
             (f"$AC^2 = {a}^2 + {a}^2 = SA^2 + SC^2$ тул $\\angle ASC = 90^\\circ$. Талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {a} = {rat(v)}$.", f"$AC^2 = {a}^2 + {a}^2 = SA^2 + SC^2$, so $\\angle ASC = 90^\\circ$. The area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {a} = {rat(v)}$."),
             ("$SAC$ гурвалжны гурван талыг бичээд Пифагорын теоремоор шалгаарай.", "Write the three sides of the triangle $SAC$ and test them with the Pythagorean theorem."), [f"Eq(sqrt(2)*{a}/2*sqrt({a}**2-(sqrt(2)*{a}/2)**2), {S(v)})"],
             fig=show(pts, fc, poly, letters=L_("ABCDS")))


@D.kind("figure", 2, [(4, 2), (6, 3), (8, 1)])
def _(a, h):
    m = whole(h * h + Q(3 * a * a, 4))
    p0, _f = prism3(3, a, h)
    fc = ["ABC", "abc", "ABba", "BCcb", "CAac"]
    pts = {k: p0[k] for k in "ABCabc"}
    poly = cut(pts, fc, pts["A"], pts["B"], pts["c"])
    v = Q(a * m, 2)
    near(area(poly), v)
    return P(f"$ABCA_1B_1C_1$ шулуун призмийн суурь нь ${a}$ талтай адил талт гурвалжин, өндөр нь ${h}$. $A$, $B$, $C_1$ оройг дайрсан огтлолын талбайг олоорой.", f"The base of the right prism $ABCA_1B_1C_1$ is an equilateral triangle with side ${a}$, and its height is ${h}$. Find the area of the section through $A$, $B$ and $C_1$.",
             n(v), [(s_(Q(a * a, 4), 3), "base", ("Энэ нь суурийн талбай. Огтлол налуу тул түүнээс том.", "That is the area of the base. The section is slanted, so it is larger.")), (s_(Q(a, 2), a * a + h * h), "side-as-height", ("$AC_1$ нь гурвалжны тал. Өндрийг нь $AB$-ийн дундаж цэгээс авна.", "$AC_1$ is a side of the triangle. Its height starts at the midpoint of $AB$.")), (n(a * m), "no-half")],
             (f"$M$ нь $AB$-ийн дундаж цэг бол $CM = {sr(Q(a, 2), 3)}$. $C_1M = \\sqrt{{{h}^2 + {rat(Q(3*a*a, 4))}}} = {m}$. Талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {m} = {rat(v)}$.", f"Let $M$ be the midpoint of $AB$. Then $CM = {sr(Q(a, 2), 3)}$ and $C_1M = \\sqrt{{{h}^2 + {rat(Q(3*a*a, 4))}}} = {m}$. The area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {m} = {rat(v)}$."),
             ("$AB$-ийн дундаж цэгийг $C$ ба $C_1$-тэй холбоорой.", "Join the midpoint of $AB$ to $C$ and to $C_1$."), [f"Eq(Rational(1,2)*{a}*sqrt({h}**2+({a}*sqrt(3)/2)**2), {S(v)})"],
             fig=show(pts, fc, poly, letters=L_("ABCabc")))


@D.kind("figure", 2, [6, 12, 10])
def _(a):
    p0, fc = pyramid3(3, a, a * sqrt(2 / 3))
    pts = {k: p0[k] for k in "ABCS"}
    near(dist(pts["S"], pts["A"]), a)
    M = {"K": mix(pts["A"], pts["B"], .5), "L": mix(pts["B"], pts["C"], .5), "M": mix(pts["S"], pts["C"], .5)}
    poly = cut(pts, fc, *M.values())
    ans = Q(a * a, 4)
    assert len(poly) == 4
    near(area(poly), ans)
    return P(f"$SABC$ пирамидын зургаан ирмэг бүгд ${a}$. $K$, $L$, $M$ нь $AB$, $BC$, $SC$ ирмэгийн дундаж цэгүүд. Эдгээр цэгийг дайрсан огтлолын талбайг олоорой.", f"All six edges of the pyramid $SABC$ are ${a}$. $K$, $L$ and $M$ are the midpoints of the edges $AB$, $BC$ and $SC$. Find the area of the section through these points.",
             n(ans), [(n(ans / 2), "triangle", ("Энэ нь $KLM$ гурвалжны талбай. Хавтгай $SA$ ирмэгийг бас огтолно.", "That is the area of the triangle $KLM$. The plane crosses the edge $SA$ too.")), (s_(ans, 3), "face", ("Энэ нь талсын талбай.", "That is the area of a face.")), (n(2 * a), "perimeter", ("Энэ нь огтлолын периметр.", "That is the perimeter of the section."))],
             (f"Дундаж шугамаар $KL \\parallel AC$, $LM \\parallel SB$, хоёул ${rat(Q(a, 2))}$. Дөрөв дэх орой нь $SA$-ийн дундаж цэг. $AC \\perp SB$ тул огтлол квадрат: ${rat(Q(a, 2))}^2 = {rat(ans)}$.", f"By the midsegments, $KL \\parallel AC$ and $LM \\parallel SB$, both ${rat(Q(a, 2))}$ long. The fourth corner is the midpoint of $SA$. Since $AC \\perp SB$, the section is a square: ${rat(Q(a, 2))}^2 = {rat(ans)}$."),
             ("Огтлолын тал бүр нэг талсын дундаж шугам.", "Every side of the section is a midsegment of a face."), [f"Eq(Rational({a},2)**2, {S(ans)})", "Eq(Matrix([1,1,0]).dot(Matrix([1,-1,0])), 0)"],
             fig=show(pts, fc, poly, letters=L_("ABCSKLM"), more=M))


@D.kind("multi-step", 3, [(3, 60), (6, 30), (5, 60)])
def _(a, w):
    c = {60: "\\frac{1}{2}", 30: "\\frac{\\sqrt{3}}{2}"}[w]
    ans = {60: n(2 * a * a), 30: s_(Q(2 * a * a, 3), 3)}[w]
    less = {60: n(Q(a * a, 2)), 30: s_(Q(a * a, 2), 3)}[w]
    sine = {60: s_(Q(2 * a * a, 3), 3), 30: n(2 * a * a)}[w]
    t = sqrt(3) if w == 60 else 1 / sqrt(3)
    lo = 0.25 * a
    u = box(a, a, a * t + 2 * lo)
    poly = cut(u, CF, (0, 0, lo), (a, 0, lo), (0, a, lo + a * t))
    assert len(poly) == 4
    near(area(poly), a * a / cos(radians(w)))
    r = [" " + x if w == 30 else "" for x in ROOT]
    return P(f"Шулуун призмийн суурь нь ${a}$ талтай квадрат. Суурийн хавтгайтай ${w}^\\circ$ өнцөг үүсгэсэн хавтгай зөвхөн хажуу ирмэгүүдийг нь огтолно. Огтлолын талбайг олоорой.{r[0]}", f"The base of a right prism is a square with side ${a}$. A plane that makes an angle of ${w}^\\circ$ with the plane of the base cuts only the lateral edges. Find the area of the section.{r[1]}",
             ans, [(n(a * a), "base", ("Огтлолыг суурьтай тэнцүү гэж үзжээ. Энэ нь зөвхөн суурьтай параллель хавтгайд үнэн.", "The section was taken as equal to the base. That is true only for a plane parallel to the base.")), (less, "multiplied", ("Косинусаар үржүүлжээ. Огтлол нь проекцоосоо, өөрөөр хэлбэл сууриас том.", "The area was multiplied by the cosine. The section is larger than its projection, the base.")), (sine, "sine", ("Синусыг хэрэглэжээ. Проекцын талбайд косинус орно.", "The sine was used. The area of a projection takes the cosine."))],
             (f"Огтлолын суурь дээрх проекц нь бүтэн суурь: $S \\cos {w}^\\circ = {a}^2$. $S = {a*a} : {c} = {ans.strip('$')}$.", f"The projection of the section on the base is the whole base: $S \\cos {w}^\\circ = {a}^2$. $S = {a*a} : {c} = {ans.strip('$')}$."),
             ("Дүрсийн проекцын талбай нь дүрсийн талбайг хавтгай хоорондын өнцгийн косинусаар үржүүлсэнтэй тэнцүү. Огтлолын суурь дээрх проекц ямар дүрс вэ?", "The area of the projection of a figure is the area of the figure times the cosine of the angle between the planes. What figure is the projection of the section on the base?"), [f"Eq({a}**2/cos({w}*pi/180), {S(2*a*a) if w == 60 else S(Q(2*a*a, 3)) + '*sqrt(3)'})"],
             fig=show(u, CF, poly, labels={("A", "B"): str(a)}, height=215))


@D.kind("multi-step", 3, [4, 6, 8])
def _(a):
    pts, fc = pyramid3(4, a, a / sqrt(2))
    K = mix(pts["S"], pts["A"], .5)
    poly = cut(pts, fc, pts["B"], pts["C"], K)
    near(perim(poly), 1.5 * a + a * sqrt(3))
    ans = lambda x, y: f"${rat(x)} + {sr(y, 3)}$"
    h = Q(a, 2)
    return P(f"$SABCD$ пирамидын суурь нь квадрат, найман ирмэг нь бүгд ${a}$. $K$ нь $SA$ ирмэгийн дундаж цэг. $B$, $C$, $K$ цэгийг дайрсан огтлолын периметрийг олоорой. {ROOT[0]}", f"The base of the pyramid $SABCD$ is a square and all eight edges are ${a}$. $K$ is the midpoint of the edge $SA$. Find the perimeter of the section through $B$, $C$ and $K$. {ROOT[1]}",
             ans(3 * h, a), [(ans(2 * a, a), "parallelogram", ("$SAD$ талс дээрх тал нь дундаж шугам, $BC$-ийн хагастай тэнцүү.", "The side on the face $SAD$ is a midsegment, half as long as $BC$.")), (ans(a, a), "triangle", ("Огтлолыг гурвалжин гэж үзжээ. Хавтгай $SD$ ирмэгийг бас огтолно.", "The section was taken for a triangle. The plane crosses the edge $SD$ too.")), (n(5 * h), "half-edges", ("$BK$ нь ирмэгийн хагас биш, $SAB$ гурвалжны өндөр.", "$BK$ is not half an edge but the height of the triangle $SAB$."))],
             (f"$BC \\parallel AD$ тул хавтгай $SAD$ талсыг $AD$-тэй параллель, ${rat(h)}$ урттай дундаж шугамаар огтолно. $BK$ нь ${a}$ талтай адил талт гурвалжны өндөр: ${sr(h, 3)}$. Периметр ${a} + {rat(h)} + 2 \\cdot {sr(h, 3)} = {rat(3*h)} + {sr(a, 3)}$.", f"Since $BC \\parallel AD$, the plane cuts the face $SAD$ in the midsegment parallel to $AD$, ${rat(h)}$ long. $BK$ is the height of an equilateral triangle with side ${a}$: ${sr(h, 3)}$. The perimeter is ${a} + {rat(h)} + 2 \\cdot {sr(h, 3)} = {rat(3*h)} + {sr(a, 3)}$."),
             ("$BC$ нь $SAD$ хавтгайтай параллель.", "$BC$ is parallel to the plane $SAD$."), [f"Eq({a} + Rational({a},2) + 2*{a}*sin(pi/3), {S(3*h)} + {a}*sqrt(3))"],
             fig=show(pts, fc, poly, letters=L_("ABCDSK"), more={"K": K}))


@D.kind("figure", 3, [(9, 12, 1, 2), (10, 15, 2, 3), (8, 12, 3, 1)])
def _(sa, bc, p, q):
    k = Q(p, p + q)
    x, y = bc * k, sa * (1 - k)
    t = 2 * (x + y)
    s = (sa * 0.35, sa * 0.22, sa * sqrt(1 - 0.35 ** 2 - 0.22 ** 2))
    pts = {"A": (0, 0, 0), "B": (.75 * bc, -.4 * bc, 0), "C": (1.03 * bc, .56 * bc, 0), "S": s}
    near(dist(pts["B"], pts["C"]), bc)
    near(dist(s, pts["A"]), sa)
    fc = ["ABC", "ABS", "BCS", "CAS"]
    K, L = mix(pts["A"], pts["B"], k), mix(pts["A"], pts["C"], k)
    poly = cut(pts, fc, K, L, tuple(a + b for a, b in zip(K, s)))
    near(perim(poly), t)
    return P(f"$SABC$ пирамидад $SA = {sa}$, $BC = {bc}$. $AB$ ирмэг дээр $AK : KB = {p} : {q}$ байх $K$ цэг авав. $K$ цэгийг дайрсан, $SA$ ба $BC$-тэй параллель хавтгайн огтлолын периметрийг олоорой.", f"In the pyramid $SABC$, $SA = {sa}$ and $BC = {bc}$. The point $K$ on the edge $AB$ has $AK : KB = {p} : {q}$. Find the perimeter of the section by the plane through $K$ parallel to both $SA$ and $BC$.",
             n(t), [(n(2 * (bc * (1 - k) + sa * k)), "swapped", ("Хоёр харьцааг сольжээ. $BC$-тэй параллель тал $AK$-гаас, $SA$-тай параллель тал $KB$-ээс хамаарна.", "The two ratios were swapped. The side parallel to $BC$ depends on $AK$, the one parallel to $SA$ on $KB$.")), (n(x + y), "half", ("Параллелограммын хоёр талын нийлбэр. Периметр түүнээс хоёр дахин их.", "That is the sum of two sides of the parallelogram. The perimeter is twice that.")), (n(2 * (sa + bc) * k), "one-ratio", ("Хоёр талыг нэг харьцаагаар бодсон байна.", "Both sides were found with the same ratio.")), (n(2 * (sa + bc)), "edges", ("Ирмэгүүдийг өөрсдийг нь нэмжээ.", "The edges themselves were added."))],
             (f"Огтлол нь параллелограмм. $BC$-тэй параллель тал ${bc} \\cdot {rat(k)} = {rat(x)}$, $SA$-тай параллель тал ${sa} \\cdot {rat(1-k)} = {rat(y)}$. Периметр $2({rat(x)} + {rat(y)}) = {rat(t)}$.", f"The section is a parallelogram. The side parallel to $BC$ is ${bc} \\cdot {rat(k)} = {rat(x)}$ and the side parallel to $SA$ is ${sa} \\cdot {rat(1-k)} = {rat(y)}$. The perimeter is $2({rat(x)} + {rat(y)}) = {rat(t)}$."),
             ("$ABC$ ба $SAB$ талс дээр төстэй гурвалжин хайгаарай.", "Look for similar triangles on the faces $ABC$ and $SAB$."), [f"Eq(2*({bc}*Rational({p},{p+q}) + {sa}*Rational({q},{p+q})), {S(t)})"],
             fig=show(pts, fc, poly, letters=L_("ABCSK"), more={"K": K}))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Төстэй биет: k, k², k³", "Similar solids: k, k², k³"),
          ("Өгөгдсөн харьцаа урт, талбай, эзэлхүүний алиных болохыг эхэлж тогтоогоорой.", "Decide first whether the given ratio is one of lengths, areas or volumes."),
          ("Нэг харьцаанаас $k$-г олж, нөгөө хоёр харьцааг гаргах.", "Find $k$ from one ratio and get the other two from it."),
          ("Шинэ уртыг хуучин харгалзах уртад нь харьцуулсан харьцааг $k$ гэвэл талбай $k^2$-аар, эзэлхүүн $k^3$-аар үржигдэнэ.", "Let $k$ be a new length divided by the matching old length. Areas are multiplied by $k^2$ and volumes by $k^3$."))


@E_.kind("recall", 1, [(2, 6, 16, 4), (4, 10, 64, 32), (6, 8, 90, 54)])
def _(p, q, s, v):
    assert s ** 3 > 114 * v * v  # no solid has less surface than a sphere of its volume; boxes 1 x 2 x 2, 2 x 4 x 4 and 3 x 3 x 6 have these measures
    k = Q(q, p)
    x, y = s * k ** 2, v * k ** 3
    pr = lambda a, b: f"$({rat(a)},\\ {rat(b)})$"
    T = lambda head, rows: table(head, [[h, f"${a}$", b] for h, a, b in zip(rows, (p, s, v), (f"${q}$", "$x$", "$y$"))])
    return P("Хүснэгтэд төстэй хоёр биетийн хэмжээг өгөв." + T([" ", "Жижиг", "Том"], ("Өндөр, см", "Гадаргуу, см²", "Эзэлхүүн, см³")) + "Хариуг $(x,\\ y)$ хосоор бичээрэй.",
             "The table gives the measures of two similar solids." + T([" ", "Small", "Large"], ("Height, cm", "Surface, cm²", "Volume, cm³")) + "Write the answer as the pair $(x,\\ y)$.",
             pr(x, y), [(pr(s * k, v * k), "k-once"), (pr(s * k, v * k ** 2), "power-short", ("Хоёр зэргийг хоёуланг нь нэгээр дутуу авчээ.", "Both powers are one too small.")), (pr(x, v * k ** 2), "k-squared")],
             (f"$k = \\frac{{{q}}}{{{p}}} = {rat(k)}$. $x = {s} \\cdot {rat(k**2)} = {rat(x)}$, $y = {v} \\cdot {rat(k**3)} = {rat(y)}$.",) * 2,
             ("Өндрүүдээс $k$-г олоорой.", "Find $k$ from the heights."), [f"Eq({s}*Rational({q},{p})**2, {S(x)})", f"Eq({v}*Rational({q},{p})**3, {S(y)})"])


@E_.kind("find-the-mistake", 2, [(20, Q(1, 2)), (50, Q(2, 5)), (10, 3)])
def _(m, v):
    ans = v * m ** 3 / 1000
    num = lambda x: dec(x) if Q(x) < 10000 else big(x)
    u = lambda x: (f"${num(x)}$ м³", f"${num(x)}$ m³")
    return P(f"Усны цамхгийн савны загвар $1 : {m}$ масштабтай, дотор нь ${dec(v)}$ литр ус багтана. Наран «Жинхэнэ сав ${m} \\cdot {dec(v)} = {dec(m*v)}$ литр багтаана» гэв. Алдааг засаж, жинхэнэ сав хэдэн м³ ус багтаахыг олоорой.", f"A model of the tank of a water tower is made to the scale $1 : {m}$ and holds ${dec(v)}$ litres of water. Naran says, “The real tank holds ${m} \\cdot {dec(v)} = {dec(m*v)}$ litres.” Correct the mistake and find how many m³ of water the real tank holds.",
             u(ans), [(u(Q(v * m) / 1000), "student", ("Энэ нь Нарангийн хариуг м³ болгосон тоо.", "That is Naran's answer turned into m³.")), (u(Q(v * m ** 2) / 1000), "k-squared"), (u(v * m ** 3), "unit", ("Энэ нь литрээр гарсан тоо. $1$ м³ нь $1000$ литр.", "That is the number of litres. $1$ m³ is $1000$ litres."))],
             (f"Эзэлхүүн ${m}^3 = {big(m**3)}$ дахин их: ${dec(v)} \\cdot {big(m**3)} = {big(v*m**3)}$ литр буюу ${dec(ans)}$ м³.", f"The volume is ${m}^3 = {big(m**3)}$ times larger: ${dec(v)} \\cdot {big(m**3)} = {big(v*m**3)}$ litres, that is ${dec(ans)}$ m³."),
             ("Урт, өргөн, өндөр гурвуулаа томорно.", "The length, the width and the height all grow."), [f"Eq({S(v)}*{m}**3/1000, {S(ans)})"])


@E_.kind("multi-step", 2, [(44, Q(6, 5)), (21, Q(11, 10)), (125, Q(3, 2))])
def _(p, k):
    assert k * k == 1 + Q(p, 100)
    ans = (k ** 3 - 1) * 100
    pc = lambda v: f"${dec(v)}\\%$"
    return P(f"Биетийг төстэйгээр томруулахад гадаргуугийн талбай нь ${p}\\%$-иар нэмэгдэв. Эзэлхүүн нь хэдэн хувиар нэмэгдсэн бэ?", f"A solid is enlarged into a similar one, and its surface area grows by ${p}\\%$. By what percent does its volume grow?",
             pc(ans), [(pc(p * Q(3, 2)), "linear-percent", ("Хувийг $\\frac{3}{2}$-оор үржүүлж болохгүй. Эхлээд $k$-г олно.", "A percent cannot be multiplied by $\\frac{3}{2}$. Find $k$ first.")), (pc((k - 1) * 100), "length", ("Энэ нь уртын өсөлт.", "That is the growth of the lengths.")), (pc(k ** 3 * 100), "whole", ("Энэ нь шинэ эзэлхүүн хуучныхаа хэдэн хувь болохыг заана. Өсөлтийг асуусан.", "That is the new volume as a percent of the old one. The question asks for the growth."))],
             (f"$k^2 = {dec(1+Q(p, 100))}$, $k = {dec(k)}$. $k^3 = {dec(k**3)}$ тул эзэлхүүн ${dec(ans)}\\%$-иар нэмэгдэнэ.", f"$k^2 = {dec(1+Q(p, 100))}$, so $k = {dec(k)}$. $k^3 = {dec(k**3)}$, so the volume grows by ${dec(ans)}\\%$."),
             ("Гадаргуу хэд дахин ихэссэнийг бичээд $k$-г олоорой.", "Write how many times as large the surface has become, then find $k$."), [f"Eq((sqrt(1+Rational({p},100))**3-1)*100, {S(ans)})"])


@E_.kind("compare", 3, [(8, 12, 8000, 21600), (6, 12, 5000, 32000), (9, 12, 13500, 26000)])
def _(a, b, p, q):
    k = Q(b, a)
    even = p * k ** 3
    assert even.q == 1 and even > q
    T = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
    return P(f"Төстэй биет болох хоёр саванд зөгийн бал зарж байна. Жижиг савны диаметр ${a}$ см, үнэ нь ${big(p)}$ төгрөг. Том савны диаметр ${b}$ см, үнэ нь ${big(q)}$ төгрөг. Том савтай балыг авах нь тэр хэмжээний балыг жижиг саваар авахаас хэдэн төгрөгөөр хямд вэ?", f"Honey is sold in two jars that are similar solids. The small jar is ${a}$ cm across and costs ${big(p)}$ tugriks. The large jar is ${b}$ cm across and costs ${big(q)}$ tugriks. How many tugriks cheaper is the large jar than the same amount of honey bought in small jars?",
             T(even - q), [(T(q - p), "difference", ("Энэ нь хоёр савны үнийн ялгавар. Хоёр саванд багтах балын хэмжээ өөр.", "That is the difference of the two prices. The two jars do not hold the same amount of honey.")), (T(abs(p * k ** 2 - q)), "k-squared"), (T(abs(p * k - q)), "k-once")],
             (f"$k = {rat(k)}$ тул том саванд $k^3 = {rat(k**3)}$ дахин их бал багтана. Жижиг савны үнээр ${big(p)} \\cdot {rat(k**3)} = {big(even)}$ төгрөг. Ялгавар ${big(even)} - {big(q)} = {big(even-q)}$ төгрөг.", f"$k = {rat(k)}$, so the large jar holds $k^3 = {rat(k**3)}$ times as much honey. At the price of the small jar that is ${big(p)} \\cdot {rat(k**3)} = {big(even)}$ tugriks. The difference is ${big(even)} - {big(q)} = {big(even-q)}$ tugriks."),
             ("Том саванд жижгээсээ хэд дахин их бал багтахыг олоорой.", "Find how many times as much honey the large jar holds."), [f"Eq({p}*Rational({b},{a})**3 - {q}, {even-q})"])


@E_.kind("direct", 3, [2, 3, 5])
def _(m):
    return P(f"Биетийг төстэйгээр томруулахад гадаргуугийн талбай нь ${m}$ дахин ихэсэв. Эзэлхүүн нь хэд дахин ихэссэн бэ? {ROOT[0]}", f"A solid is enlarged into a similar one, and its surface area becomes ${m}$ times as large. How many times as large does its volume become? {ROOT[1]}",
             s_(m, m), [(n(m), "same-power", ("Гадаргуу ба эзэлхүүн өөр зэргээр өснө.", "Surface and volume grow by different powers.")), (n(m ** 3), "k-from-area", (f"${m}$ нь $k$ биш, $k^2$.", f"${m}$ is not $k$ but $k^2$.")), (s_(1, m), "length", ("Энэ нь уртын харьцаа $k$.", "That is the ratio of lengths $k$."))],
             (f"$k^2 = {m}$, $k = \\sqrt{{{m}}}$. $k^3 = k^2 \\cdot k = {sr(m, m)}$.",) * 2,
             ("$k^3$-ыг $k^2 \\cdot k$ гэж бичээрэй.", "Write $k^3$ as $k^2 \\cdot k$."), [f"Eq(sqrt({m})**3, {m}*sqrt({m}))"])


@E_.kind("reverse", 3, [(60, 20, 1), (48, 12, 2), (72, 12, Q(3, 2))])
def _(s, v, t):
    r0 = Q(s, v)
    k = r0 / t
    assert s ** 3 > 114 * v * v  # no solid has less surface than a sphere of its volume
    x = v * k ** 3
    u = lambda w: (f"${rat(w)}$ см³", f"${rat(w)}$ cm³")
    r = rat(t)
    return P(f"Биетийн гадаргуу ${s}$ см², эзэлхүүн ${v}$ см³. Түүнтэй төстэй том биетийн гадаргууг (см²) эзэлхүүнд нь (см³) хуваахад ${r}$ гарна. Том биетийн эзэлхүүнийг олоорой.", f"A solid has surface area ${s}$ cm² and volume ${v}$ cm³. For a larger similar solid, the surface area in cm² divided by the volume in cm³ is ${r}$. Find the volume of the larger solid.",
             u(x), [(u(v * k), "k-once"), (u(v * k ** 2), "k-squared"), (u(Q(v) / k ** 3), "smaller", ("Эзэлхүүнийг $k^3$-д хуваажээ. Томруулахад эзэлхүүн өснө.", "The volume was divided by $k^3$. Enlarging makes the volume grow."))],
             (f"Томруулахад $\\frac{{S}}{{V}}$ харьцаа $\\frac{{k^2}}{{k^3}} = \\frac{{1}}{{k}}$-аар үржигдэнэ, өөрөөр хэлбэл $k$ дахин багасна. ${s} : {v} = {rat(r0)}$, ${rat(r0)} : k = {r}$, $k = {rat(k)}$. Эзэлхүүн ${v} \\cdot {rat(k)}^3 = {rat(x)}$ см³.", f"Enlarging multiplies the ratio $\\frac{{S}}{{V}}$ by $\\frac{{k^2}}{{k^3}} = \\frac{{1}}{{k}}$, that is, divides it by $k$. ${s} : {v} = {rat(r0)}$ and ${rat(r0)} : k = {r}$, so $k = {rat(k)}$. The volume is ${v} \\cdot {rat(k)}^3 = {rat(x)}$ cm³."),
             ("Гадаргуу $S$ нь $k^2$, эзэлхүүн $V$ нь $k^3$ дахин өсөхөд $\\frac{S}{V}$ яаж өөрчлөгдөх вэ?", "The surface $S$ grows $k^2$ times and the volume $V$ grows $k^3$ times. How does $\\frac{S}{V}$ change?"), [f"Eq({s}*{S(k)}**2/({v}*{S(k)}**3), {S(t)})", f"Eq({v}*{S(k)}**3, {S(x)})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Биетийг хэсэглэн хуваах", "Cutting a solid into parts"),
          ("Хэсгүүд нь төстэй юу, эсвэл өндөр нь ижил үү гэдгийг эхэлж шийдээрэй.", "Decide first whether the parts are similar or share a height."),
          ("Хавтгайгаар хуваасан хэсгүүдийн эзэлхүүнийг харьцаагаар нь олох.", "Find the volumes of the parts made by a plane from ratios."),
          ("Өндөр нь ижил пирамидуудын эзэлхүүн суурийн талбайгаараа харьцана. Төстэй биетүүдийн эзэлхүүний харьцаа $k^3$.", "Volumes of pyramids with the same height are in the ratio of their bases. Volumes of similar solids are in the ratio $k^3$."))


@F_.kind("figure", 1, [(42, 2, 5), (60, 3, 1), (54, 4, 5)])
def _(V, p, q):
    k = Q(p, p + q)
    pts, fc = tri_pyr(7, 6.5, 10, (4.4, 2.4, 8))
    K = mix(pts["B"], pts["C"], k)
    poly = cut(pts, fc, pts["S"], pts["A"], K)
    return P(f"$SABC$ пирамидын эзэлхүүн ${V}$. $BC$ ирмэг дээр $BK : KC = {p} : {q}$ байх $K$ цэг авч $SAK$ хавтгайгаар хуваав. $SABK$ пирамидын эзэлхүүнийг олоорой.", f"The volume of the pyramid $SABC$ is ${V}$. The point $K$ on the edge $BC$ has $BK : KC = {p} : {q}$, and the plane $SAK$ cuts the pyramid in two. Find the volume of the pyramid $SABK$.",
             n(V * k), [(n(V * (1 - k)), "other-part", ("Энэ нь $SAKC$ пирамидын эзэлхүүн.", "That is the volume of the pyramid $SAKC$.")), (n(V * k ** 3), "cubed", ("Хэсгүүд нь бүхэлтэйгээ төстэй биш, зөвхөн өндөр нь ижил.", "The parts are not similar to the whole. They only share its height.")), (n(Q(V, 2)), "halves", ("Хавтгай суурийн талбайг тэнцүү хуваахгүй.", "The plane does not split the base into equal areas."))],
             (f"Хоёр хэсгийн $S$-ээс буулгасан өндөр ижил. $ABK$ ба $ABC$ гурвалжны талбай $BK : BC = {p} : {p+q}$ гэж харьцана. ${V} \\cdot \\frac{{{p}}}{{{p+q}}} = {rat(V*k)}$.", f"Both parts have the same height from $S$. The areas of the triangles $ABK$ and $ABC$ are in the ratio $BK : BC = {p} : {p+q}$. ${V} \\cdot \\frac{{{p}}}{{{p+q}}} = {rat(V*k)}$."),
             ("$S$-ийг хоёр хэсгийн нийтлэг орой гэж үзээрэй.", "Take $S$ as the common tip of the two parts."), [f"Eq({V}*Rational({p},{p+q}), {S(V*k)})"],
             fig=show(pts, fc, poly, letters=L_("ABCSK"), more={"K": K}))


@F_.kind("figure", 2, [(2, 1), (3, 2), (1, 3)])
def _(p, q):
    t = p + q
    pts, fc = pyramid3(4, 6, 8)
    K = mix(pts["S"], pts["A"], Q(p, t))
    poly = cut(pts, fc, *(mix(pts["S"], pts[x], Q(p, t)) for x in "ABC"))
    near(area(poly), 36 * p * p / t / t)
    r = lambda a, b: f"${a // gcd(a, b)} : {b // gcd(a, b)}$"
    a, b = p ** 3, t ** 3 - p ** 3
    g = gcd(a, b)
    return P(f"Суурьтай параллель хавтгай пирамидын $SA$ хажуу ирмэгийг $K$ цэгт огтлох ба $SK : KA = {p} : {q}$. Дээд хэсгийн эзэлхүүнийг доод хэсгийнхэд харьцуулсан харьцааг бүхэл тоогоор бичээрэй.", f"A plane parallel to the base meets the lateral edge $SA$ of a pyramid at $K$, and $SK : KA = {p} : {q}$. Write the ratio of the volume of the upper part to the volume of the lower part in whole numbers.",
             r(a, b), [(r(p, q), "k-once"), (r(p ** 3, q ** 3), "parts-cubed", ("Доод хэсэг нь пирамид биш тул $KA$-г куб зэрэгт дэвшүүлж болохгүй.", "The lower part is not a pyramid, so $KA$ cannot be cubed.")), (r(p ** 3, t ** 3), "to-whole", ("Энэ нь дээд хэсгийг бүтэн пирамидад харьцуулсан харьцаа.", "That compares the upper part with the whole pyramid."))],
             (f"$k = \\frac{{{p}}}{{{t}}}$ тул дээд хэсэг бүхлийн $\\frac{{{p**3}}}{{{t**3}}}$ нь. Доод хэсэгт $\\frac{{{b}}}{{{t**3}}}$ үлдэнэ. Харьцаа ${a//g} : {b//g}$.", f"$k = \\frac{{{p}}}{{{t}}}$, so the upper part is $\\frac{{{p**3}}}{{{t**3}}}$ of the whole. $\\frac{{{b}}}{{{t**3}}}$ is left for the lower part. The ratio is ${a//g} : {b//g}$."),
             ("Дээд хэсэг бүтэн пирамидтай төстэй.", "The upper part is similar to the whole pyramid."), [f"Eq(Rational({p},{t})**3/(1-Rational({p},{t})**3), Rational({a//g},{b//g}))"],
             fig=show(pts, fc, poly, letters=L_("ABCDSK"), more={"K": K}))


def conecut(r, h, k, labels=(None, None), tip=True):
    """A cone cut at k of the way down from the tip. tip=False: the frustum with a cylinder drilled down from the section."""
    r, h, k = float(r), float(h), float(k)
    e, z, s = 0.3 * r, h * (1 - k), k * r
    pts = {"O": (0, 0), "K": (0, z), "A": (-r, 0), "B": (r, 0), "D": (-s, z), "C": (s, z), "S": (0, h), "l1": (0.5 * s, z + 0.04 * h), "l2": (0.55 * r, 0.05 * h), "P": (-s, 0), "Q": (s, 0)}
    ob = [arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), circle("K", s, ry=k * e, fill=True, color="accent")]
    ob += [seg("A", "S"), seg("B", "S")] if tip else [seg("A", "D"), seg("B", "C"), seg("D", "P", dashed=True), seg("C", "Q", dashed=True), circle("O", s, ry=k * e, dashed=True)]
    if labels[0]:
        ob += [seg("K", "C", color="accent"), note("l1", labels[0])]
    if labels[1]:
        ob += [seg("O", "B", dashed=True), note("l2", labels[1])]
    keep = {q[x] for q in ob for x in ("from", "to", "at") if x in q}
    return geo_fig({i: v for i, v in pts.items() if i in keep}, ob, height=190)


@F_.kind("reverse", 2, [(2, 6, 52), (3, 6, 56), (4, 6, 57)])
def _(a, b, w):
    k = Q(a, b)
    V = w / (1 - k ** 3)
    x = V * k ** 3
    u = lambda v: (f"${rat(v)}$ см³", f"${rat(v)}$ cm³")
    return P(f"Суурийн радиус нь ${b}$ см конусыг суурьтай параллель хавтгайгаар огтлоход огтлолын радиус ${a}$ см гарав. Доод хэсгийн эзэлхүүн ${w}$ см³ бол дээд жижиг конусын эзэлхүүнийг олоорой.", f"A cone with base radius ${b}$ cm is cut by a plane parallel to the base, and the radius of the section is ${a}$ cm. The volume of the lower part is ${w}$ cm³. Find the volume of the small cone on top.",
             u(x), [(u(V), "whole", ("Энэ нь бүтэн конусын эзэлхүүн.", "That is the volume of the whole cone.")), (u(w * k ** 3), "of-lower", ("$k^3$ нь доод хэсгийн биш, бүтэн конусын ямар хэсэг болохыг заана.", "$k^3$ tells what part of the whole cone it is, not of the lower part.")), (u(w * k), "k-once")],
             (f"$k = {rat(k)}$, жижиг конус бүхлийн ${rat(k**3)}$ нь. Доод хэсэг ${rat(1-k**3)}$ нь тул бүтэн конус ${w} : {rat(1-k**3)} = {rat(V)}$ см³. Жижиг нь ${rat(V)} - {w} = {rat(x)}$ см³.", f"$k = {rat(k)}$, so the small cone is ${rat(k**3)}$ of the whole. The lower part is ${rat(1-k**3)}$ of it, so the whole cone is ${w} : {rat(1-k**3)} = {rat(V)}$ cm³. The small one is ${rat(V)} - {w} = {rat(x)}$ cm³."),
             ("Доод хэсэг бүтэн конусын ямар хэсэг вэ?", "What part of the whole cone is the lower part?"), [f"Eq({S(x)}/({S(x)}+{w}), Rational({a},{b})**3)"],
             fig=conecut(6, 8, k, (str(a), str(b))))


@F_.kind("multi-step", 3, [(48, 1, 1), (54, 1, 2), (36, 2, 1)])
def _(V, p, q):
    t = Q(p, p + q)
    one, two = Q(V, 2) * t, Q(V, 2) * t * t
    x = one + two
    pts, fc = pyramid3(4, 6, 8)
    M = {"K": mix(pts["S"], pts["A"], t), "N": mix(pts["S"], pts["D"], t)}
    poly = cut(pts, fc, pts["B"], pts["C"], M["K"])
    assert len(poly) == 4 and any(dist(M["N"], y) < 1e-9 for y in poly)
    vol = lambda a, b, c: abs(dot(sub(a, pts["S"]), cross(sub(b, pts["S"]), sub(c, pts["S"]))))
    near(sum(vol(poly[0], poly[i], poly[i + 1]) for i in (1, 2)) / vol(pts["A"], pts["B"], pts["C"]) / 2, x / V)
    r = rat(t)
    return P(f"$SABCD$ пирамидын суурь нь квадрат, эзэлхүүн нь ${V}$. $SA$ ирмэг дээр $SK : KA = {p} : {q}$ байх $K$ цэг авав. $B$, $C$, $K$ цэгийг дайрсан хавтгай $SD$ ирмэгийг $N$ цэгт огтолно. $SBCNK$ пирамидын эзэлхүүнийг олоорой.", f"The base of the pyramid $SABCD$ is a square, and its volume is ${V}$. The point $K$ on the edge $SA$ has $SK : KA = {p} : {q}$. The plane through $B$, $C$ and $K$ meets the edge $SD$ at $N$. Find the volume of the pyramid $SBCNK$.",
             n(x), [(n(V - x), "other-part"), (n(V * t ** 3), "similar", ("Дээд хэсэг бүтэн пирамидтай төстэй биш. Хавтгай суурьтай параллель биш, $B$, $C$ оройг дайрна.", "The upper part is not similar to the whole pyramid. The plane is not parallel to the base, it passes through $B$ and $C$.")), (n(V * t), "one-ratio", ("Энэ харьцаа зөвхөн $SABC$ хэсэгт тохирно. $SACD$ хэсэгт $SA$, $SD$ ирмэг хоёулаа богиносно.", "This ratio fits only the part $SABC$. In the part $SACD$ both edges $SA$ and $SD$ get shorter."))],
             (f"$BC \\parallel AD$ тул $KN \\parallel AD$, $\\frac{{SN}}{{SD}} = \\frac{{SK}}{{SA}} = {r}$. $SABC$, $SACD$ пирамидын эзэлхүүн тус бүр ${rat(Q(V, 2))}$. $SKBC$ нь $SABC$-ийн ${r}$ нь: ${rat(one)}$. $SKN$ гурвалжны талбай $SAD$-ийн $\\left({r}\\right)^2 = {rat(t*t)}$ нь тул $SKCN$ нь ${rat(two)}$. Нийт ${rat(one)} + {rat(two)} = {rat(x)}$.", f"Since $BC \\parallel AD$, also $KN \\parallel AD$ and $\\frac{{SN}}{{SD}} = \\frac{{SK}}{{SA}} = {r}$. The pyramids $SABC$ and $SACD$ have volume ${rat(Q(V, 2))}$ each. $SKBC$ is ${r}$ of $SABC$: ${rat(one)}$. The area of the triangle $SKN$ is $\\left({r}\\right)^2 = {rat(t*t)}$ of $SAD$, so $SKCN$ is ${rat(two)}$. In all ${rat(one)} + {rat(two)} = {rat(x)}$."),
             ("$SAC$ хавтгайгаар $SBCNK$ пирамидыг хоёр гурвалжин пирамидад хуваагаарай.", "Split the pyramid $SBCNK$ into two triangular pyramids by the plane $SAC$."), [f"Eq(Rational({V},2)*(Rational({p},{p+q}) + Rational({p},{p+q})**2), {S(x)})"],
             fig=show(pts, fc, poly, letters=L_("ABCDSKN"), more=M))


@F_.kind("reverse", 3, [(10, 1, 1), (9, 1, 2), (15, 4, 5)])
def _(L, a, b):
    x2 = Q(L * L * a, a + b)
    ans = rootq(x2)
    r = [" " + t if "sqrt" in ans else "" for t in ROOT]
    return P(f"Конусын байгуулагч ${L}$. Суурьтай параллель хавтгай хажуу гадаргууг нь хоёр хэсэгт хуваах ба дээд хэсгийн талбай доод хэсгийнхэд ${a} : {b}$ гэж харьцана. Дээд жижиг конусын байгуулагчийг олоорой.{r[0]}", f"The slant height of a cone is ${L}$. A plane parallel to the base cuts its lateral surface in two, and the area of the upper part is to the area of the lower part as ${a} : {b}$. Find the slant height of the small cone on top.{r[1]}",
             f"${ans}$", [(n(Q(L * a, a + b)), "no-root", ("Талбайн харьцаанаас квадрат язгуур гаргаагүй байна.", "The square root of the ratio of areas was not taken.")), (f"${rootq(Q(L*L*a, b))}$", "to-part", ("Дээд хэсгийг доод хэсэгтэй биш, бүтэн гадаргуутай харьцуулна.", "Compare the upper part with the whole surface, not with the lower part.")), (f"$\\sqrt[3]{{{rat(Q(L**3*a, a+b))}}}$", "cube-root", ("Куб язгуур эзэлхүүнд хэрэгтэй. Энд талбай өгсөн.", "A cube root is for volumes. Areas are given here."))],
             (f"Дээд хэсэг бүтэн хажуу гадаргуугийн $\\frac{{{a}}}{{{a+b}}}$ нь: $k^2 = \\frac{{{a}}}{{{a+b}}}$. Жижиг конусын байгуулагч $x$ бол $x^2 = {L}^2 \\cdot \\frac{{{a}}}{{{a+b}}} = {rat(x2)}$, $x = {ans}$.", f"The upper part is $\\frac{{{a}}}{{{a+b}}}$ of the whole lateral surface: $k^2 = \\frac{{{a}}}{{{a+b}}}$. If the slant height of the small cone is $x$, then $x^2 = {L}^2 \\cdot \\frac{{{a}}}{{{a+b}}} = {rat(x2)}$ and $x = {ans}$."),
             ("Дээд конусын хажуу гадаргууг бүтэн конусынхтай харьцуулаарай.", "Compare the lateral surface of the small cone with that of the whole cone."), [f"Eq({S(x2)}*({a}+{b}), {L}**2*{a})"],
             fig=conecut(5, 8, sqrt(float(x2)) / L))


@F_.kind("reverse", 4, [(4, 1, 1), (3, 1, 2), (4, 3, 5)])
def _(H, a, b):
    c = Q(H ** 3 * a, a + b)
    assert c.q == 1
    r = lambda v: f"$\\sqrt[3]{{{rat(v)}}}$"
    pts, fc = pyramid3(4, H * 1.1, H)
    k = float(c) ** (1 / 3) / H
    poly = cut(pts, fc, *(mix(pts["S"], pts[x], k) for x in "ABC"))
    near((area(poly) / area([pts[i] for i in "ABCD"])) ** 1.5, a / (a + b))
    inv = (r(Q(H ** 3 * b, a + b)), "inverted", ("Энэ нь доод хэсгийн эзэлхүүний харьцаагаар бодсон зай. Дээд хэсэг нь төстэй пирамид.", "The share of the lower part was used. The similar pyramid is the upper part.")) if a != b else (r(H ** 3), "whole", ("Энэ нь пирамидын бүтэн өндөр.", "That is the whole height of the pyramid."))
    return P(f"Өндөр нь ${H}$ пирамидыг суурьтай параллель хавтгайгаар огтлоход дээд хэсгийн эзэлхүүн доод хэсгийнхэд ${a} : {b}$ гэж харьцав. Огтлол оройгоос ямар зайд байгаа вэ? Хариуг $\\sqrt[3]{{n}}$ хэлбэрээр бичээрэй.", f"A pyramid of height ${H}$ is cut by a plane parallel to the base, and the volume of the upper part is to the volume of the lower part as ${a} : {b}$. How far from the tip is the section? Write the answer in the form $\\sqrt[3]{{n}}$.",
             r(c), [(n(Q(H * a, a + b)), "no-root", ("Эзэлхүүний харьцаагаар өндрийг шууд үржүүлжээ. Куб язгуур хэрэгтэй.", "The height was multiplied by the ratio of volumes. A cube root is needed.")), (f"$\\sqrt{{{rat(Q(H*H*a, a+b))}}}$", "square-root", ("Квадрат язгуур талбайд хэрэгтэй. Энд эзэлхүүн өгсөн.", "A square root is for areas. Volumes are given here.")), inv],
             (f"Дээд хэсэг бүхлийн $k^3 = \\frac{{{a}}}{{{a+b}}}$ нь. Оройгоос хэмжсэн зай $x$ бол $x^3 = {H}^3 \\cdot \\frac{{{a}}}{{{a+b}}} = {rat(c)}$, $x = \\sqrt[3]{{{rat(c)}}}$.", f"The upper part is $k^3 = \\frac{{{a}}}{{{a+b}}}$ of the whole. If its distance from the tip is $x$, then $x^3 = {H}^3 \\cdot \\frac{{{a}}}{{{a+b}}} = {rat(c)}$ and $x = \\sqrt[3]{{{rat(c)}}}$."),
             ("Дээд хэсэг бүтэн пирамидын эзэлхүүний ямар хэсэг болохыг бичээрэй.", "Write what part of the volume of the whole pyramid the upper part is."), [f"Eq(Rational({c},{H**3}), Rational({a},{a+b}))"],
             fig=show(pts, fc, poly))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Наасан ба өрөмдсөн биет", "Glued and drilled solids"),
         ("Аль талс алга болж, аль хана шинээр гарсныг бүртгээрэй.", "List which faces vanish and which walls appear."),
         ("Нийлмэл биетийн эзэлхүүн, гадаргууг хэсэглэн бодож, үл мэдэгдэх хэмжээг олох.", "Find volumes and surfaces of combined solids part by part, and find a missing length."),
         ("Эзэлхүүнийг нэмж, хасна. Гадаргууд зөвхөн гаднаас харагдах талс ба нүхний ханыг тооцно.", "Volumes are added and subtracted. The surface counts only outer faces and the walls of holes."))


def openings(a, b, deep=None):
    """A cube of edge a with a b by b square opening in the middle of its three faces in sight. deep: pits of that depth, with their inner edges."""
    m, M = (a - b) / 2, (a + b) / 2
    sq = {"f": [(m, 0, m), (M, 0, m), (M, 0, M), (m, 0, M)], "t": [(m, m, a), (M, m, a), (M, M, a), (m, M, a)], "r": [(a, m, m), (a, M, m), (a, M, M), (a, m, M)]}
    pts = {f"{k}{i}": p for k, q in sq.items() for i, p in enumerate(q)}
    ex = [polygon(*[f"{k}{i}" for i in range(4)], fill=True, color="accent") for k in sq]
    if deep:  # as much of each inner edge as the opening lets us see
        pts |= {"v": (m, deep, m), "v1": (m, deep, m + b - 0.34 * deep), "v2": (m + b - 0.42 * deep, deep, m), "w": (m, M, a - 0.34 * b), "z": (a - 0.42 * b, M, m)}
        ex += [seg(p, q, color="accent") for p, q in (("f0", "v"), ("v", "v1"), ("v", "v2"), ("t3", "w"), ("r1", "z"))]
    return poly3_fig({**box(a), **pts}, CF, labels={("A", "B"): a}, extra=ex, height=200)


@G.kind("figure", 1, [(5, 1), (6, 1), (10, 3)])
def _(a, b):
    assert a > 3 * b  # the pits do not meet
    s, w = 6 * a * a, 24 * b * b
    return P(f"${a}$ ирмэгтэй кубын зургаан талс бүрийн голоос ${b}$ ирмэгтэй жижиг кубыг ухаж авав. Жижиг кубуудын ирмэг том кубын ирмэгтэй параллель. Гарсан биетийн бүтэн гадаргуугийн талбайг олоорой.", f"A small cube with edge ${b}$ is hollowed out of the middle of each of the six faces of a cube with edge ${a}$. The edges of the small cubes are parallel to the edges of the large one. Find the total surface area of the solid that is left.",
             n(s + w), [(n(s), "no-walls", ("Энэ нь анхны кубын гадаргуу. Хонхор бүрийн дөрвөн хана шинээр нэмэгдсэн.", "That is the surface of the first cube. The four walls of each hollow are new.")), (n(s + 30 * b * b), "opening", ("Хонхрын ам дээр байсан талбайг хасаагүй байна.", "The area where each hollow opens was not taken away.")), (n(s - 6 * b * b), "only-lost", ("Зөвхөн хонхрын амыг хасжээ. Ёроол ба дөрвөн ханыг нэмнэ.", "Only the openings were taken away. Add the floor and the four walls."))],
             (f"Кубын гадаргуу $6 \\cdot {a}^2 = {s}$. Хонхор бүрийн ёроол нь амынхаа талбайг нөхнө. Дөрвөн хана нь $4 \\cdot {b}^2 = {4*b*b}$ талбай нэмнэ. Нийт ${s} + 6 \\cdot {4*b*b} = {s+w}$.", f"The surface of the cube is $6 \\cdot {a}^2 = {s}$. The floor of each hollow makes up for its opening. The four walls add $4 \\cdot {b}^2 = {4*b*b}$. In all ${s} + 6 \\cdot {4*b*b} = {s+w}$."),
             ("Нэг хонхор гадаргуугаас ямар талбай хасаж, ямар талбай нэмэх вэ?", "What area does one hollow take from the surface, and what area does it add?"), [f"Eq(6*{a}**2 - 6*{b}**2 + 6*5*{b}**2, {s+w})"],
             fig=openings(a, b, b))


@G.kind("figure", 2, [(3, 10), (2, 7), (5, 8)])
def _(r, h):
    assert h > r
    e = 0.3 * r
    pts = {"O": (0, 0), "T": (0, h), "A": (-r, 0), "B": (r, 0), "C": (r, h), "D": (-r, h), "m": (r / 2, h + e + 0.06 * (h + r))}
    fig = geo_fig(pts, [circle("T", r, ry=e), arc("T", r, 180, 360, dashed=True), seg("A", "D"), seg("B", "C", h), arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), arc("O", r, 180, 360), seg("T", "C"), note("m", r)], height=220)
    ans = 2 * r * h + 4 * r * r
    return P(f"${r}$ радиустай, ${h}$ өндөртэй цилиндрийн дээд талаас ${r}$ радиустай хагас бөмбөрцөг ухаж аваад, түүнийг доод сууринд нь хавтгай талаар нь наав. Шинэ биетийн бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"A hemisphere of radius ${r}$ is hollowed out of the top of a cylinder with radius ${r}$ and height ${h}$, and glued by its flat side to the bottom of the cylinder. Find the total surface area of the new solid. {PI[1]}",
             p_(ans), [(p_(2 * r * h + 2 * r * r), "same-surface", ("Энэ нь анхны цилиндрийн гадаргуу. Эзэлхүүн хэвээр үлдсэн ч хавтгай дугуй бүрийн оронд хагас бөмбөрцгийн гадаргуу гарсан.", "That is the surface of the first cylinder. The volume stays the same, but the surface of a hemisphere has taken the place of each flat disc.")), (p_(ans + 2 * r * r), "flat-discs", ("Хоёр хавтгай дугуй гадна харагдахгүй. Тэднийг нэмэхгүй.", "The two flat discs are not on the outside. They are not added.")), (p_(2 * r * h + 2 * r * r + r * r), "one-dome", ("Хагас бөмбөрцөг гадаргуу хоёр бий, нэг нь ухсан хонхор. Нэгийг нь хавтгай дугуйгаар сольжээ.", "There are two curved surfaces, one of them the hollow. One was replaced by a flat disc."))],
             (f"Хажуу гадаргуу $2\\pi \\cdot {r} \\cdot {h} = {2*r*h}\\pi$. Ухсан хонхрын ба доор наасан хагас бөмбөрцгийн гадаргуу тус бүр $2\\pi \\cdot {r}^2 = {2*r*r}\\pi$. Нийт ${2*r*h}\\pi + {4*r*r}\\pi = {ans}\\pi$.", f"The lateral surface is $2\\pi \\cdot {r} \\cdot {h} = {2*r*h}\\pi$. The curved surfaces of the hollow and of the hemisphere below are $2\\pi \\cdot {r}^2 = {2*r*r}\\pi$ each. In all ${2*r*h}\\pi + {4*r*r}\\pi = {ans}\\pi$."),
             ("Шинэ биет гурван хэсэг гадаргуутай: цилиндрийн хажуу гадаргуу, ухсан хонхор, доор наасан хагас бөмбөрцөг.", "The new solid has three surfaces: the side of the cylinder, the hollow and the hemisphere below."), [f"Eq(2*pi*{r}*{h} + 2*(2*pi*{r}**2), {ans}*pi)"], fig=fig)


@G.kind("reverse", 2, [(3, 11, 63), (2, 10, 32), (5, 13, 175)])
def _(r, H, v):
    t = Q(v, r * r)
    x = (H - t) * Q(3, 2)
    e, c, w = 0.3 * r, H - float(x), r * 1.55
    pts = {"O": (0, 0), "T": (0, c), "A": (-r, 0), "B": (r, 0), "C": (r, c), "D": (-r, c), "S": (0, H), "u": (w, 0), "v": (w, H), "u1": (w - .12 * r, 0), "u2": (w + .12 * r, 0), "v1": (w - .12 * r, H), "v2": (w + .12 * r, H), "l": (w + 0.075 * H, H / 2), "m": (r * 0.5, -e - 0.05 * H)}
    fig = geo_fig(pts, [arc("O", r, 180, 360, ry=e), arc("O", r, 0, 180, ry=e, dashed=True), arc("T", r, 180, 360, ry=e), arc("T", r, 0, 180, ry=e, dashed=True), seg("A", "D"), seg("B", "C"), seg("D", "S"), seg("C", "S"),
                        seg("O", "B", dashed=True), note("m", r), seg("u", "v"), seg("u1", "u2"), seg("v1", "v2"), note("l", H)], height=210)
    return P(f"Зурагт цилиндр дээр ижил радиустай конус наасан биетийг үзүүлэв. Радиус ${r}$, биетийн бүтэн өндөр ${H}$, эзэлхүүн ${v}\\pi$. Конусын өндрийг олоорой.", f"The figure shows a cylinder with a cone of the same radius glued on top. The radius is ${r}$, the whole height of the solid is ${H}$ and its volume is ${v}\\pi$. Find the height of the cone.",
             n(x), [(n(H - x), "other-part", ("Энэ нь цилиндрийн өндөр.", "That is the height of the cylinder.")), (n(t), "all-cylinder", ("Биетийг бүхэлд нь цилиндр гэж үзэхэд гарах өндөр.", "That is the height if the whole solid were a cylinder.")), (n(H - t), "no-third", ("Конусыг бүхэлд нь хоосон гэж үзжээ. Конус нь ижил өндөртэй цилиндрийн $\\frac{1}{3}$-тэй тэнцүү.", "The cone was treated as empty space. It holds $\\frac{1}{3}$ of a cylinder of the same height."))],
             (f"Конусын өндөр $x$ бол ${r*r}\\pi({H} - x) + \\frac{{1}}{{3}} \\cdot {r*r}\\pi x = {v}\\pi$. ${H} - \\frac{{2x}}{{3}} = {rat(t)}$, $x = {rat(x)}$.", f"Let the cone have height $x$: ${r*r}\\pi({H} - x) + \\frac{{1}}{{3}} \\cdot {r*r}\\pi x = {v}\\pi$. ${H} - \\frac{{2x}}{{3}} = {rat(t)}$, so $x = {rat(x)}$."),
             ("Цилиндрийн өндрийг конусын өндрөөр илэрхийлээрэй.", "Write the height of the cylinder in terms of the height of the cone."), [f"Eq({r}**2*({H}-{S(x)}) + {r}**2*{S(x)}/3, {v})", f"{S(x)} < {H}"], fig=fig)


@G.kind("figure", 2, [(4, 5, 8), (3, 2, 6), (5, 4, 16)])
def _(h, a, b):
    s = whole(h * h + (b - a) ** 2)
    ans = h * h + 2 * h * a + h * s
    w = 0.16 * b
    pts = {"A": (0, 0), "B": (b, 0), "C": (a, h), "D": (0, h), "x": (-w, 0), "y": (b + w, 0)}
    fig = geo_fig(pts, [polygon("A", "B", "C", "D", fill=True), seg("x", "y", dashed=True, color="accent"), seg("A", "B", b), seg("C", "D", a), seg("D", "A", h), ang("A", "B", "D", right=True)], height=165)
    return P(f"Тэгш өнцөгт трапецын сууриуд ${a}$ ба ${b}$, өндөр ${h}$. Түүнийг урт суурийг нь агуулсан шулууныг тойруулан нэг бүтэн эргүүлэв. Гарсан биетийн бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"A right trapezoid has parallel sides ${a}$ and ${b}$ and height ${h}$. It is turned a full circle about the line that contains its longer parallel side. Find the total surface area of the solid. {PI[1]}",
             p_(ans), [(p_(ans + h * h), "glued-disc", ("Цилиндр ба конусын наалдсан дугуйг тооцжээ. Тэр нь биетийн дотор байна.", "The disc where the cylinder and the cone meet was counted. It is inside the solid.")), (p_(ans - h * h), "no-base", ("Цилиндрийн гадна суурийг орхижээ.", "The outer base of the cylinder was left out.")), (p_(h * h + 2 * h * a + h * (b - a)), "height-as-slant", ("Конусын хажуу гадаргууд өндрийг нь биш, байгуулагчийг нь авна.", "The lateral surface of the cone takes its slant height, not its height."))],
             (f"${h}$ радиустай, ${a}$ өндөртэй цилиндр ба ${b-a}$ өндөртэй конус гарна. Байгуулагч $\\sqrt{{{h}^2 + {b-a}^2}} = {s}$. Гадаргуу $\\pi \\cdot {h}^2 + 2\\pi \\cdot {h} \\cdot {a} + \\pi \\cdot {h} \\cdot {s} = {ans}\\pi$.", f"The solid is a cylinder with radius ${h}$ and height ${a}$ and a cone with height ${b-a}$. The slant height is $\\sqrt{{{h}^2 + {b-a}^2}} = {s}$. The surface is $\\pi \\cdot {h}^2 + 2\\pi \\cdot {h} \\cdot {a} + \\pi \\cdot {h} \\cdot {s} = {ans}\\pi$."),
             ("Трапецыг тэгш өнцөгт ба гурвалжин болгон хуваагаад тус бүрийг нь эргүүлээрэй.", "Split the trapezoid into a rectangle and a triangle and turn each of them."), [f"Eq(pi*{h}**2 + 2*pi*{h}*{a} + pi*{h}*sqrt({h}**2+({b}-{a})**2), {ans}*pi)"], fig=fig)


@G.kind("reverse", 3, [(6, 2), (12, 3), (20, 4)])
def _(b, t):
    x = Q(b * t, b - t)
    fx = float(x)
    # the hole lies clear of the hidden edges of the board, which start 1.23t in from the left and end 2.94t before the back
    x0, y0 = 1.23 * t + 0.1 * b, 1.5 * fx
    w, d = x0 + 1.25 * b, y0 + 1.6 * fx + 2.94 * t
    M = {"p": (x0, y0, t), "q": (x0 + b, y0, t), "r": (x0 + b, y0 + fx, t), "s": (x0, y0 + fx, t), "s1": (x0, y0 + fx, t - min(t, 0.34 * fx))}
    px = (w + 0.42 * d) / 250
    M |= {"n1": (x0 + b / 2, y0, t - 9 * px), "n2": (x0 + b + 9 * px, y0 + fx / 2, t - 3 * px)}
    fig = poly3_fig({**box(w, d, t), **M}, CF, extra=[polygon("p", "q", "r", "s", fill=True, color="accent"), seg("s", "s1", color="accent"), note("n1", b), note("n2", "x")], labels={("A", "a"): t}, height=190)
    return P(f"${t}$ см зузаан модон хавтанг ${b}$ см урт, $x$ см өргөн тэгш өнцөгт нүхээр нэвт цоолов. Хавтангийн бүтэн гадаргуугийн талбай өөрчлөгдсөнгүй. $x$-ийг олоорой.", f"A rectangular hole ${b}$ cm long and $x$ cm wide is cut straight through a wooden board ${t}$ cm thick. The total surface area of the board does not change. Find $x$.",
             n(x), [(n(Q(2 * b * t, b - 2 * t)), "one-side", ("Нүх дээд, доод хоёр талаас талбай авна. Нэгийг нь орхижээ.", "The hole takes area from the top and from the bottom. One of them was left out.")), (n(Q(b * t, 2 * b - t)), "half-perimeter", ("Нүх дөрвөн ханатай. Хоёрыг нь л тооцжээ.", "The hole has four walls. Only two of them were counted.")), (n(t), "thickness", ("$x$-ийг зузаантай тэнцүү гэж таажээ. Тэгшитгэл зохиогоод шалгаарай.", "This guesses that $x$ equals the thickness. Set up an equation and test it."))],
             (f"Хавтангаас $2 \\cdot {b}x$ талбай алга болж, нүхний хана $2({b} + x) \\cdot {t}$ нэмэгдэнэ. ${2*b}x = {2*b*t} + {2*t}x$, ${2*(b-t)}x = {2*b*t}$, $x = {rat(x)}$.", f"The board loses $2 \\cdot {b}x$ and gains the walls of the hole, $2({b} + x) \\cdot {t}$. ${2*b}x = {2*b*t} + {2*t}x$, ${2*(b-t)}x = {2*b*t}$, $x = {rat(x)}$."),
             ("Алга болсон талбай ба шинээр гарсан хана тэнцүү.", "The area that is lost equals the walls that appear."), [f"Eq(2*{b}*{S(x)}, 2*({b}+{S(x)})*{t})"], fig=fig)


@G.kind("multi-step", 4, [(7, 1), (8, 2), (7, 3)])
def _(a, b):
    assert (a - b) % 2 == 0
    d = (a - b) // 2
    out, wall = 6 * (a * a - b * b), 24 * b * d
    ans = out + wall
    solid = {(i, j, k) for i in range(a) for j in range(a) for k in range(a) if sum(d <= t < d + b for t in (i, j, k)) < 2}
    assert ans == sum((i + x, j + y, k + z) not in solid for i, j, k in solid for x, y, z in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))  # counted in unit squares
    return P(f"${a}$ ирмэгтэй кубыг гурван хос эсрэг талсынх нь төвөөр ${b} \\times {b}$ хэмжээтэй квадрат нүхээр нэвт цоолов. Нүхний ирмэгүүд кубын ирмэгтэй параллель. Үлдсэн биетийн бүтэн гадаргуугийн талбайг нүхний ханын хамт олоорой.", f"Square holes of ${b} \\times {b}$ are cut straight through a cube with edge ${a}$, through the centres of all three pairs of opposite faces. The edges of the holes are parallel to the edges of the cube. Find the total surface area of the solid that is left, with the walls of the holes.",
             n(ans), [(n(out + 12 * b * a), "through-centre", (f"Нүхний ханыг ${a}$ урттай гэж үзжээ. Нүхнүүд төвдөө огтлолцох тул тэнд хана байхгүй.", f"The walls were taken to be ${a}$ long. The holes cross at the centre, and there are no walls there.")), (n(6 * a * a + wall), "openings", ("Гадна талсууд дээрх нүхний амыг хасаагүй байна.", "The openings on the outer faces were not taken away.")), (n(out), "no-walls", ("Нүхний ханыг тооцоогүй байна.", "The walls of the holes were not counted."))],
             (f"Гадна талсууд $6({a}^2 - {b}^2) = {out}$. Гурван нүх төвдөө огтлолцож, ${b}$ ирмэгтэй нэг хоосон куб үүсгэнэ. Иймд талс бүрээс орсон нүх төвийн куб хүртэл $\\frac{{{a} - {b}}}{{2}} = {d}$ урттай. Ханын талбай $6 \\cdot 4 \\cdot {b} \\cdot {d} = {wall}$. Нийт ${out} + {wall} = {ans}$.", f"The outer faces have area $6({a}^2 - {b}^2) = {out}$. The three holes cross at the centre in one empty cube with edge ${b}$. So the hole from each face is $\\frac{{{a} - {b}}}{{2}} = {d}$ long as far as that cube. The area of the walls is $6 \\cdot 4 \\cdot {b} \\cdot {d} = {wall}$. In all ${out} + {wall} = {ans}$."),
             ("Гурван нүх хаана огтлолцох вэ? Тэнд хана байх уу?", "Where do the three holes meet? Are there walls there?"), [f"Eq(6*({a}**2 - {b}**2) + 6*4*{b}*Rational({a}-{b},2), {ans})"], fig=openings(a, b))


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
          ("Өгөгдөл ба үл мэдэгдэгчийг хоёуланг нь агуулсан хавтгай дүрсийг олоорой.", "Find the flat figure that holds both the given lengths and the unknown."),
          ("Огтлол, төстэй байдал, эзэлхүүнийг нэг бодлогод хослуулах.", "Use sections, similarity and volumes together in one problem."),
          ("Биетээс нэг хавтгай гурвалжин эсвэл огтлолыг сугалж аваад тусад нь зураарай.", "Take one flat triangle or section out of the solid and draw it on its own."))


@H_.kind("figure", 2, [12, 20, 30])
def _(q):
    pts, fc = prism3(6, 4, 5)
    big_, small = cut(pts, fc, pts["A"], pts["D"], pts["a"]), cut(pts, fc, pts["A"], pts["C"], pts["a"])
    near(area(small) / area(big_), sqrt(3) / 2)
    return P(f"$ABCDEFA_1B_1C_1D_1E_1F_1$ нь зөв зургаан өнцөгт призм. $ADD_1A_1$ огтлолын талбай ${q}$. $ACC_1A_1$ огтлолын талбайг олоорой. {ROOT[0]}", f"$ABCDEFA_1B_1C_1D_1E_1F_1$ is a regular hexagonal prism. The section $ADD_1A_1$ has area ${q}$. Find the area of the section $ACC_1A_1$. {ROOT[1]}",
             s_(Q(q, 2), 3), [(n(q), "equal", ("Зөв зургаан өнцөгтийн $AC$, $AD$ диагональ тэнцүү биш.", "The diagonals $AC$ and $AD$ of a regular hexagon are not equal.")), (s_(q, 3), "side", ("$AD$-г суурийн талтай тэнцүү гэж үзжээ. $AD$ нь талаас хоёр дахин урт.", "$AD$ was taken as equal to the side of the base. It is twice as long.")), (n(Q(q, 2)), "half", ("$AC$-г суурийн талтай тэнцүү гэж үзжээ. $AC$ нь талаас $\\sqrt{3}$ дахин урт.", "$AC$ was taken as equal to the side of the base. It is $\\sqrt{3}$ times as long."))],
             (f"Суурийн тал $a$ бол $AD = 2a$, $AC = a\\sqrt{{3}}$. Хоёр огтлол нь ижил өндөртэй тэгш өнцөгт тул талбай нь $AC : AD = \\sqrt{{3}} : 2$ гэж харьцана. ${q} \\cdot \\frac{{\\sqrt{{3}}}}{{2}} = {sr(Q(q, 2), 3)}$.", f"If the side of the base is $a$, then $AD = 2a$ and $AC = a\\sqrt{{3}}$. The two sections are rectangles of the same height, so their areas are in the ratio $AC : AD = \\sqrt{{3}} : 2$. ${q} \\cdot \\frac{{\\sqrt{{3}}}}{{2}} = {sr(Q(q, 2), 3)}$."),
             ("Суурийн зургаан өнцөгтийг тусад нь зурж, $AC$, $AD$-г талаар нь илэрхийлээрэй.", "Draw the hexagon of the base on its own and write $AC$ and $AD$ in terms of its side."), [f"Eq({q}*(2*sin(pi/3))/2, Rational({q},2)*sqrt(3))"],
             fig=show(pts, fc, big_, small, letters={**{k: k for k in "ABCDEF"}, **{k.lower(): k + "₁" for k in "ABCDEF"}}, height=215))


@H_.kind("figure", 2, [(6, 3), (15, 10), (28, 21)])
def _(a, h):
    x = Q(a * h, a + h)
    pts, fc = pyramid3(4, a, h)
    k = 1 - float(x) / h
    M = {}
    for i, v in zip("pqrs", "ABCD"):
        M[i + "1"] = mix(pts["S"], pts[v], k)
        M[i] = (*M[i + "1"][:2], 0)
    near(dist(M["p1"], M["q1"]), x)
    ex = [seg(u + e, v + e, dashed=True, color="accent") for u, v in ("pq", "qr", "rs", "sp") for e in ("", "1")] + [seg(u, u + "1", dashed=True, color="accent") for u in "pqrs"]
    return P(f"Зөв дөрвөн өнцөгт пирамидын суурийн тал ${a}$, өндөр ${h}$. Кубын дөрвөн орой нь пирамидын суурь дээр, нөгөө дөрөв нь хажуу ирмэгүүд дээр байна. Кубын ирмэгийг олоорой.", f"A regular square pyramid has base side ${a}$ and height ${h}$. Four corners of a cube lie on the base of the pyramid and the other four on its lateral edges. Find the edge of the cube.",
             n(x), [(n(Q(h, 2)), "half", ("Дээд талсыг өндрийн дундуур гэж таажээ. Тэнд огтлолын тал өндрийн хагастай тэнцэхгүй.", "This guesses that the upper face is halfway up. There the side of the section is not half the height.")), (n(Q(a * h, a - h)), "sign", ("$x$-тэй гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь солиогүй байна. Кубын ирмэг пирамидын өндрөөс урт байж чадахгүй.", "The sign was not changed when the term with $x$ was moved to the other side. The edge of the cube cannot be longer than the height of the pyramid.")), (n(Q(a, 2)), "half", ("Огтлолын талыг суурийн хагас гэж таажээ.", "This guesses that the side of the section is half of the base."))],
             (f"Ирмэг $x$ бол кубын дээд талс нь оройгоос ${h} - x$ зайд байгаа огтлол. $\\frac{{x}}{{{a}}} = \\frac{{{h} - x}}{{{h}}}$, ${h}x = {a*h} - {a}x$, $x = {rat(x)}$.", f"If the edge is $x$, the upper face of the cube is the section at a distance ${h} - x$ from the tip. $\\frac{{x}}{{{a}}} = \\frac{{{h} - x}}{{{h}}}$, ${h}x = {a*h} - {a}x$, $x = {rat(x)}$."),
             ("Кубын дээд талс нь пирамидын суурьтай параллель огтлол.", "The upper face of the cube is a section parallel to the base of the pyramid."), [f"Eq({S(x)}/{a}, ({h}-{S(x)})/{h})"],
             fig=poly3_fig({**pts, **M}, fc, extra=ex, height=190))


CLAIMS_H = [
    ("Хоёр призмийн эзэлхүүн тэнцүү, өндөр тэнцүү бол тэдгээрийн суурьтай параллель огтлолуудын талбай тэнцүү байна.", "Two prisms have equal volumes and equal heights. Then their sections parallel to the bases have equal areas.", 0,
     "$V = B \\cdot h$ тул суурийн талбай $B$ тэнцүү. Суурьтай параллель огтлол нь суурьтайгаа тэнцүү.", "$V = B \\cdot h$, so the base areas $B$ are equal. A section parallel to the base equals the base.", "Эзэлхүүний томьёоноос суурийн талбайг илэрхийлээрэй.", "Write the area of the base from the formula for the volume."),
    ("Төстэй хоёр биетийн нэгнийх нь эзэлхүүн нөгөөгийнхөөс $2$ дахин их бол гадаргуугийн талбай нь мөн $2$ дахин их байна.", "One of two similar solids has $2$ times the volume of the other. Then it also has $2$ times the surface area.", 2,
     "$k^3 = 2$ тул гадаргуу $k^2 = \\sqrt[3]{4}$ дахин их. Энэ нь $2$-оос бага.", "$k^3 = 2$, so the surface is $k^2 = \\sqrt[3]{4}$ times as large. That is less than $2$.", "$k^3 = 2$ үед $k^2$ хэд болохыг бодоорой.", "Work out $k^2$ when $k^3 = 2$."),
    ("Хоёр пирамидын суурийн талбай тэнцүү, эзэлхүүн тэнцүү бол тэдгээр пирамид төстэй байна.", "Two pyramids have bases of equal area and equal volumes. Then the pyramids are similar.", 1,
     "Өндөр нь тэнцүү ч нэг нь гурвалжин, нөгөө нь квадрат суурьтай байж болно. Харин ижил хоёр пирамид авбал төстэй.", "Their heights are equal, but one base can be a triangle and the other a square. Two identical pyramids, on the other hand, are similar.", "Суурийн хэлбэр өөр байж болох уу?", "Can the bases have different shapes?"),
]


@H_.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, j, w1, w2, h1, h2 = CLAIMS_H[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэзээ үнэн бэ?" + ASK[0], f"“{en}” When is this true?" + ASK[1],
             WORDS[j], [(w, "wrong-word") for k, w in enumerate(WORDS) if k != j] + [(("тодорхойлох боломжгүй", "cannot be decided"), "wrong-word", ("Томьёо ба жишээгээр шийдэж болно.", "Formulas and examples are enough to decide."))],
             (w1, w2), (h1, h2), None)


@H_.kind("reverse", 3, [(4, 20, 3), (6, 60, 8), (5, 65, 12)])
def _(m, s, x):
    a, ok = m * sqrt(2), Q(s, m)
    assert ok ** 2 == m * m + x * x
    u, K = box(a, None, x * 1.5), (a, a, x)
    poly = cut(u, CF, u["B"], u["D"], K)
    near(area(poly), s)
    return P(f"$ABCDA_1B_1C_1D_1$ шулуун призмийн суурь нь ${sr(m, 2)}$ талтай квадрат. $K$ нь $CC_1$ ирмэг дээрх цэг бөгөөд $BDK$ огтлолын талбай ${s}$. $CK$-ийн уртыг олоорой.", f"The base of the right prism $ABCDA_1B_1C_1D_1$ is a square with side ${sr(m, 2)}$. $K$ is a point on the edge $CC_1$, and the area of the section $BDK$ is ${s}$. Find the length of $CK$.",
             n(x), [(n(ok), "slant", ("Энэ нь огтлолын өндөр. $CK$ нь тэгш өнцөгт гурвалжны катет.", "That is the height of the section. $CK$ is a leg of the right triangle.")), (n(ok / 2), "no-half", ("Талбайг $BD$-д хуваажээ. Энэ нь огтлолын өндрийн хагас.", "The area was divided by $BD$. That is only half of the height of the section.")), (n(ok - m), "subtracted", ("Гипотенузаас катетыг шууд хасжээ. Квадратуудыг нь хасна.", "The leg was subtracted from the hypotenuse. Subtract the squares."))],
             (f"$O$ нь $BD$-ийн дундаж цэг бол $BD = {2*m}$, $OC = {m}$. $\\frac{{1}}{{2}} \\cdot {2*m} \\cdot OK = {s}$, $OK = {rat(ok)}$. $CK = \\sqrt{{{rat(ok)}^2 - {m}^2}} = {x}$.", f"Let $O$ be the midpoint of $BD$. Then $BD = {2*m}$ and $OC = {m}$. $\\frac{{1}}{{2}} \\cdot {2*m} \\cdot OK = {s}$, so $OK = {rat(ok)}$. $CK = \\sqrt{{{rat(ok)}^2 - {m}^2}} = {x}$."),
             ("$K$-ээс $BD$-д буулгасан огтлолын өндрийг эхэлж олоорой.", "Find the height of the section from $K$ to $BD$ first."), [f"Eq(Rational(1,2)*2*{m}*sqrt({m}**2+{x}**2), {s})"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdK"), more={"K": K}, height=225))


@H_.kind("modelling", 4, [(20, 15), (30, 25), (40, 35)])
def _(a, h):
    t = Q(2 * (a - h), a)
    p, q = t.p, t.q
    assert t < 1  # the water still covers the whole bottom
    w = atan2(p, q)
    rot = lambda x, z: (x * cos(w) + z * sin(w), -x * sin(w) + z * cos(w))
    # the front face, turned clockwise about its lower right corner; the water stands level with the upper right edge
    A1, B1, C1, D1 = rot(-a, 0), rot(0, 0), rot(0, a), rot(-a, a)
    W1 = rot(-a, a - a * float(t))
    near(W1[1], C1[1])
    pts = {"A": A1, "B": B1, "C": C1, "D": D1, "W": W1, "g": (-1.2 * a, 0), "h": (0.75 * a, 0), "al": (-0.66 * a * cos(w / 2), 0.66 * a * sin(w / 2))}
    fig = geo_fig(pts, [polygon("A", "B", "C", "W", fill=True, color="accent"), seg("A", "B"), seg("B", "C"), seg("A", "D"), seg("g", "h"), arc("B", 0.5 * a, 180 - degrees(w), 180), note("al", "α")], height=190)
    near(a * h, area([(*x, 0) for x in (A1, B1, C1, W1)]))
    return P(f"${a}$ см ирмэгтэй, дээд таггүй куб саванд ${h}$ см гүн ус байв. Савыг доод нэг ирмэгээр нь тулган аажмаар хазайлгав. Хазайлтын өнцөг $\\alpha$ болоход ус савны амны ирмэгт дөнгөж хүрэв. Зурагт энэ үеийг хажуу талаас нь үзүүлэв. $\\text{{tg}}\\,\\alpha$-г олоорой.",
             f"An open tank in the shape of a cube with edge ${a}$ cm holds water ${h}$ cm deep. It is slowly tilted about one of its lower edges. When the angle of tilt is $\\alpha$, the water just reaches the rim. The figure shows this moment from the side. Find $\\text{{tan}}\\,\\alpha$.",
             n(t), [(n(t / 2), "no-half"), (n(1 / t), "upside-down", ("Катетуудын харьцааг урвуугаар нь авчээ.", "The ratio of the legs is upside down.")), (n(Q(h, a)), "depth", ("Энэ нь усны гүнийг савны ирмэгт харьцуулсан харьцаа.", "That is the depth of the water divided by the edge of the tank."))],
             (f"Ус асгараагүй тул хажуугаас харагдах усны талбай өөрчлөгдөхгүй: ${a} \\cdot {h} = {a*h}$ см². Хоосон хэсэг ${a}^2 - {a*h} = {a*(a-h)}$ см². Энэ нь ${a}$ ба ${a}\\,\\text{{tg}}\\,\\alpha$ катеттай тэгш өнцөгт гурвалжин. $\\frac{{1}}{{2}} \\cdot {a} \\cdot {a}\\,\\text{{tg}}\\,\\alpha = {a*(a-h)}$, $\\text{{tg}}\\,\\alpha = {rat(t)}$.",
              f"No water runs out, so the area of the water seen from the side stays ${a} \\cdot {h} = {a*h}$ cm². The empty part is ${a}^2 - {a*h} = {a*(a-h)}$ cm². It is a right triangle with legs ${a}$ and ${a}\\,\\text{{tan}}\\,\\alpha$. $\\frac{{1}}{{2}} \\cdot {a} \\cdot {a}\\,\\text{{tan}}\\,\\alpha = {a*(a-h)}$, so $\\text{{tan}}\\,\\alpha = {rat(t)}$."),
             ("Хазайлгахад усны эзэлхүүн өөрчлөгдөхгүй. Хоосон хэсэг хажуугаасаа ямар дүрс вэ?", "Tilting does not change the volume of the water. What figure is the empty part from the side?"), [f"Eq({a}**2 - Rational(1,2)*{a}*{a}*{S(t)}, {a}*{h})"], fig=fig)


@H_.kind("multi-step", 4, [(64, 1, 2), (54, 1, 3), (128, 1, 4)])
def _(V, p, q):
    k = Q(p, q)
    top, cyl = V * k ** 3, V * 3 * k ** 2 * (1 - k)
    x = V - top - cyl
    return P(f"Эзэлхүүн нь ${V}$ конусыг оройгоос нь өндрийн $\\frac{{{p}}}{{{q}}}$-тэй тэнцүү зайд суурьтай параллель огтолж дээд хэсгийг нь авав. Үлдсэн хэсгийг тэнхлэгийнх нь дагуу, огтлолын радиустай тэнцүү радиустай цилиндр нүхээр нэвт өрөмдөв. Одоо үлдсэн биетийн эзэлхүүнийг олоорой.", f"A cone of volume ${V}$ is cut parallel to its base at a distance from the tip equal to $\\frac{{{p}}}{{{q}}}$ of the height, and the upper part is removed. A cylindrical hole with the same radius as the section is then drilled right through the rest along its axis. Find the volume that is left now.",
             n(x), [(n(V - top), "no-hole", ("Энэ нь өрөмдөхийн өмнөх эзэлхүүн.", "That is the volume before the drilling.")), (n(V - cyl), "no-tip", ("Таслаад авсан дээд хэсгийг хасаагүй байна.", "The upper part that was removed was not taken away.")), (n(V - top - cyl / 3), "no-third", ("Нүх нь конус биш, цилиндр. Түүнд $\\frac{1}{3}$ орохгүй.", "The hole is a cylinder, not a cone. It has no factor $\\frac{1}{3}$."))],
             (f"Конусын радиус $r$, өндөр $h$ бол $\\pi r^2 h = 3 \\cdot {V} = {3*V}$. Дээд хэсэг ${V} \\cdot {rat(k**3)} = {rat(top)}$. Нүхний радиус ${rat(k)}r$, өндөр ${rat(1-k)}h$ тул эзэлхүүн нь ${3*V} \\cdot {rat(k**2)} \\cdot {rat(1-k)} = {rat(cyl)}$. Үлдсэн нь ${V} - {rat(top)} - {rat(cyl)} = {rat(x)}$.", f"If the cone has radius $r$ and height $h$, then $\\pi r^2 h = 3 \\cdot {V} = {3*V}$. The upper part is ${V} \\cdot {rat(k**3)} = {rat(top)}$. The hole has radius ${rat(k)}r$ and height ${rat(1-k)}h$, so its volume is ${3*V} \\cdot {rat(k**2)} \\cdot {rat(1-k)} = {rat(cyl)}$. What is left is ${V} - {rat(top)} - {rat(cyl)} = {rat(x)}$."),
             ("Нүхний радиус ба өндрийг конусын радиус ба өндрөөр илэрхийлээрэй.", "Write the radius and the height of the hole in terms of the radius and the height of the cone."), [f"Eq({V}*(1-Rational({p},{q})**3) - 3*{V}*Rational({p},{q})**2*(1-Rational({p},{q})), {S(x)})"],
             fig=conecut(5, 8, k, tip=False))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг хослуулна. Огтлолыг эхэлж байгуулаарай.", "Several ideas meet here. Build the section first."),
         ("Огтлол, проекц, төстэй байдал, эзэлхүүнийг хослуулсан хүнд бодлого бодох.", "Solve hard problems that combine sections, projections, similarity and volumes."),
         ("Огтлолын талбайг суурь дээрх проекцынх нь талбайг хавтгай хоорондын өнцгийн косинуст хувааж олно. Огтлогдсон хэсгийг бүтэн пирамид болгож нөхөөд хасвал эзэлхүүн нь гарна.", "The area of a section is the area of its projection on the base divided by the cosine of the angle between the planes. Complete a cut piece to a whole pyramid and subtract to get its volume."))


@X.kind("multi-step", 4, [6, 12, 3])
def _(a):
    k = Q(a * a, 6)
    u = box(a)
    poly = cut(u, CF, u["A"], u["b"], u["C"])
    c = tuple(sum(p[i] for p in poly) / 3 for i in range(3))
    o = (a / 2,) * 3
    near(a * a / 4 - dist(o, c) ** 2, k)
    M = mix(u["A"], u["C"], .5)
    near(dist(M, c) ** 2, k)
    e1, e2 = [tuple(t / sqrt(dot(w, w)) for t in w) for w in (sub(u["A"], u["C"]), sub(u["b"], M))]
    R = sqrt(float(k))
    rim = {f"z{i}": tuple(c[j] + R * (cos(2 * pi * i / 48) * e1[j] + sin(2 * pi * i / 48) * e2[j]) for j in range(3)) for i in range(48)}
    fig = show(u, CF, poly, letters=L_("ABCDabcd"), more=rim, extra=[polygon(*rim, color="accent", fill=True)], height=220)
    return P(f"${a}$ ирмэгтэй кубд бүх талсыг нь шүргэсэн бөмбөрцөг багтжээ. $AB_1C$ хавтгай бөмбөрцгийг дугуйгаар огтолно. Энэ дугуйн талбайг олоорой. {PI[0]}", f"A sphere inside a cube with edge ${a}$ touches all its faces. The plane $AB_1C$ cuts the sphere in a disc. Find the area of this disc. {PI[1]}",
             p_(k), [(p_(Q(a * a, 4)), "great-circle", ("Энэ нь бөмбөрцгийн төвийг дайрсан огтлолын талбай. Энэ хавтгай төвийг дайрахгүй.", "That is the area of a section through the centre of the sphere. This plane does not pass through the centre.")), (p_(Q(2 * a * a, 3)), "circumscribed", ("Энэ нь $AB_1C$ гурвалжныг багтаасан дугуйн талбай. Огтлолын дугуй харин гурвалжин дотор багтана.", "That is the area of the disc around the triangle $AB_1C$. The section lies inside the triangle.")), (p_(Q(a * a, 12)), "distance", ("Радиусын оронд төвөөс хавтгай хүртэлх зайг авчээ.", "The distance from the centre to the plane was used in place of the radius."))],
             (f"Бөмбөрцөг талс бүрийг төвд нь шүргэх тул дугуй $AB_1C$ гурвалжны гурван талыг дундаж цэгт нь шүргэнэ. Гурвалжны тал ${sr(a, 2)}$ тул багтсан дугуйн радиус $r = \\frac{{{sr(a, 2)} \\cdot \\sqrt{{3}}}}{{6}}$, $r^2 = {rat(k)}$. Талбай ${pi_(k)}$.", f"The sphere touches every face at its centre, so the disc touches the three sides of the triangle $AB_1C$ at their midpoints. The side of the triangle is ${sr(a, 2)}$, so the radius of the inscribed disc is $r = \\frac{{{sr(a, 2)} \\cdot \\sqrt{{3}}}}{{6}}$ and $r^2 = {rat(k)}$. The area is ${pi_(k)}$."),
             ("Бөмбөрцөг талс бүрийг төвд нь шүргэнэ. Тэр цэг $AB_1C$ гурвалжны хаана байгаа вэ?", "The sphere touches each face at its centre. Where is that point on the triangle $AB_1C$?"), [f"Eq(({a}*sqrt(2)*sqrt(3)/6)**2, {S(k)})", f"Eq(Rational({a},2)**2 - ({a}*sqrt(3)/6)**2, {S(k)})"], fig=fig)


@X.kind("explain", 4, [(6, 3), (8, 3), (10, 5)])
def _(a, h):
    e = Q(a, 2)
    joined = h == e
    f = 12 if joined else 24
    # the normals of two triangles that meet in an edge of the cube
    n1, n2 = sp.Matrix([h, 0, e]), sp.Matrix([e, 0, h])
    assert (n1.cross(n2) == sp.zeros(3, 1)) == joined and h <= e
    w = [("$\\varphi = 45^\\circ$ тул кубын ирмэг дээр $45^\\circ + 90^\\circ + 45^\\circ = 180^\\circ$. Хөрш хоёр гурвалжин нийлж нэг ромб болно: $24 : 2 = 12$ талс.", "$\\varphi = 45^\\circ$, so at an edge of the cube $45^\\circ + 90^\\circ + 45^\\circ = 180^\\circ$. Two neighbouring triangles join into one rhombus: $24 : 2 = 12$ faces.") if joined else
         ("$\\varphi < 45^\\circ$ тул хөрш гурвалжнууд нэг хавтгайд оршихгүй. Бүгд тусдаа талс: $24$.", "$\\varphi < 45^\\circ$, so neighbouring triangles are not in one plane. All $24$ are separate faces.")][0]
    return P(f"${a}$ ирмэгтэй кубын талс бүр дээр, тэр талсыг суурь болгосон ${h}$ өндөртэй зөв пирамидыг гадна талаас нь наав. Гарсан олон талст хэдэн талстай вэ?", f"On each face of a cube with edge ${a}$ a regular pyramid of height ${h}$ is glued on the outside, with that face as its base. How many faces does the new solid have?",
             n(f), [(n(36 - f), "coplanar", ("Кубын нэг ирмэгээр нийлсэн хоёр гурвалжин нэг хавтгайд орших эсэхийг шалгаарай.", "Check whether two triangles that meet in an edge of the cube lie in one plane.")), (n(30), "cube-faces", ("Кубын талсууд наалдаад дотор үлдсэн.", "The faces of the cube are glued and stay inside.")), (n(6), "pyramids", ("Энэ нь пирамидын тоо.", "That is the number of pyramids."))],
             (f"$6 \\cdot 4 = 24$ гурвалжин бий. Пирамидын хажуу талс кубын талстай үүсгэх өнцөг $\\varphi$ бол $\\text{{tg}}\\,\\varphi = {h} : {rat(e)} = {rat(h/e)}$. {w[0]}", f"There are $6 \\cdot 4 = 24$ triangles. If $\\varphi$ is the angle of a lateral face of a pyramid with the face of the cube, $\\text{{tan}}\\,\\varphi = {h} : {rat(e)} = {rat(h/e)}$. {w[1]}"),
             ("Кубын ирмэг дээр нийлсэн хоёр гурвалжны хоорондох өнцгийг олоорой.", "Find the angle between two triangles that meet in an edge of the cube."), [f"Eq(Piecewise((12, Eq(Rational(2*{h},{a}), 1)), (24, True)), {f})"])


@X.kind("multi-step", 5, [(6, 3), (6, 2), (12, 3)])
def _(a, c):
    V = Q(a * (a * a + a * c + c * c), 6)
    u = box(a)
    M = {"K": (a - c, 0, a), "L": (a, c, a)}
    poly = cut(u, CF, u["A"], u["C"], M["K"])
    assert len(poly) == 4 and any(dist(M["L"], q) < 1e-9 for q in poly)
    s1, s2, s3 = Q(a * a, 2), Q(c * c, 2), Q(a * c, 2)
    return P(f"${a}$ ирмэгтэй кубын $A_1B_1$, $B_1C_1$ ирмэг дээр $B_1K = B_1L = {c}$ байх $K$, $L$ цэг авав. $ACLK$ хавтгай кубыг хоёр хэсэгт хуваана. $B$ оройг агуулсан хэсгийн эзэлхүүнийг олоорой.", f"The points $K$ and $L$ on the edges $A_1B_1$ and $B_1C_1$ of a cube with edge ${a}$ have $B_1K = B_1L = {c}$. The plane $ACLK$ cuts the cube in two. Find the volume of the part that contains the corner $B$.",
             n(V), [(n(a ** 3 - V), "other-part"), (n(Q(a * (a * a + c * c), 4)), "average", ("Хоёр суурийн талбайн дунджийг өндрөөр үржүүлжээ. Энэ хэсэг нь призм биш, огтлогдсон пирамид.", "The mean of the two bases was multiplied by the height. This part is not a prism but a frustum of a pyramid.")), (n(Q(a ** 3, 6)), "pyramid", ("Энэ нь $B_1ABC$ пирамидын эзэлхүүн.", "That is the volume of the pyramid $B_1ABC$."))],
             (f"Энэ хэсэг $ABC$, $KB_1L$ суурьтай, ${a}$ өндөртэй огтлогдсон пирамид. $S_1 = {rat(s1)}$, $S_2 = {rat(s2)}$, $\\sqrt{{S_1S_2}} = {rat(s3)}$. $V = \\frac{{{a}}}{{3}}\\left({rat(s1)} + {rat(s2)} + {rat(s3)}\\right) = {rat(V)}$.", f"This part is a frustum of a pyramid with bases $ABC$ and $KB_1L$ and height ${a}$. $S_1 = {rat(s1)}$, $S_2 = {rat(s2)}$ and $\\sqrt{{S_1S_2}} = {rat(s3)}$. $V = \\frac{{{a}}}{{3}}\\left({rat(s1)} + {rat(s2)} + {rat(s3)}\\right) = {rat(V)}$."),
             ("$AK$, $CL$, $BB_1$ шулууныг сунгавал нэг цэгт огтлолцоно.", "The lines $AK$, $CL$ and $BB_1$ meet in one point when extended."), [f"Eq(integrate(({a}-({a}-{c})*x/{a})**2/2, (x, 0, {a})), {S(V)})"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdKL"), more=M, height=220))


@X.kind("multi-step", 5, [(8, 6), (10, 8), (12, 9)])
def _(p, q):
    ans = Q(p * q, 4)
    pts = {"A": (0, 0, 0), "B": (.75 * q, -.4 * q, 0), "C": (1.03 * q, .56 * q, 0), "S": (0, 0, p)}
    fc = ["ABC", "ABS", "BCS", "CAS"]
    near(dist(pts["B"], pts["C"]), q)
    near(dot(sub(pts["B"], pts["C"]), pts["S"]), 0)

    def sec(t):
        K = mix(pts["A"], pts["B"], t)
        return cut(pts, fc, K, mix(pts["A"], pts["C"], t), (K[0], K[1], K[2] + 1))
    assert max(range(1, 100), key=lambda i: area(sec(i / 100))) == 50
    near(area(sec(.5)), ans)
    return P(f"$SABC$ пирамидад $SA = {p}$, $BC = {q}$, $SA \\perp BC$. $AB$ ирмэг дээрх $K$ цэгийг дайруулж $SA$ ба $BC$-тэй параллель хавтгай татна. $K$ хөдлөхөд огтлолын талбайн хамгийн их утгыг олоорой.", f"In the pyramid $SABC$, $SA = {p}$, $BC = {q}$ and $SA \\perp BC$. A plane parallel to $SA$ and $BC$ is drawn through a point $K$ of the edge $AB$. Find the greatest area of the section as $K$ moves.",
             n(ans), [(n(Q(p * q, 2)), "half-once", ("$K$ дундаж цэг байхад огтлолын хоёр тал хоёулаа хагасална.", "When $K$ is the midpoint, both sides of the section are halved.")), (n(p * q), "edges", ("Ирмэгүүдийг өөрсдийг нь үржүүлжээ. Огтлолын талууд түүнээс богино.", "The edges themselves were multiplied. The sides of the section are shorter.")), (n(Q(p * q, 8)), "triangle", ("Огтлол нь гурвалжин биш, тэгш өнцөгт.", "The section is not a triangle but a rectangle."))],
             (f"$\\frac{{AK}}{{AB}} = t$ гэе. $SA \\perp BC$ тул огтлол нь ${q}t$ ба ${p}(1 - t)$ талтай тэгш өнцөгт. Талбай ${p*q}t(1 - t)$ нь $t = \\frac{{1}}{{2}}$ үед хамгийн их: $\\frac{{{p*q}}}{{4}} = {rat(ans)}$.", f"Let $\\frac{{AK}}{{AB}} = t$. Since $SA \\perp BC$, the section is a rectangle with sides ${q}t$ and ${p}(1 - t)$. The area ${p*q}t(1 - t)$ is greatest at $t = \\frac{{1}}{{2}}$: $\\frac{{{p*q}}}{{4}} = {rat(ans)}$."),
             ("Огтлолын хоёр талыг $\\frac{AK}{AB}$ харьцаагаар илэрхийлээрэй.", "Write the two sides of the section in terms of the ratio $\\frac{AK}{AB}$."), [f"Eq(diff({p}*(1-x)*{q}*x, x).subs(x, Rational(1,2)), 0)", f"Eq({p}*Rational(1,2)*{q}*Rational(1,2), {S(ans)})"],
             fig=show(pts, fc, sec(.38), letters=L_("ABCSK"), more={"K": mix(pts["A"], pts["B"], .38)}))


@X.kind("multi-step", 5, [(12, 6), (6, 4), (12, 8)])
def _(a, c):
    w = 2 * a - c
    m2 = w * w + 2 * a * a  # 1/cos = sqrt(m2)/w
    base, z = a * a - Q(c * c, 2), Q(a * a, w)
    ans, cs = sr(base / w, m2), rootq(Q(w * w, m2))
    half, tn = sr(Q(w, 2), 2), sr(Q(a, w), 2)
    near((w / 2 * sqrt(2)) ** 2, 2 * (a - c / 2) ** 2)
    near(1 + 2 * (a / w) ** 2, m2 / w ** 2)
    u = box(a)
    M = {"K": (a, a - c, a), "L": (a - c, a, a)}
    poly = cut(u, CF, u["A"], *M.values())
    assert len(poly) == 5 and any(dist(q, (a, 0, float(z))) < 1e-6 for q in poly)
    near(area(poly), float(base) / w * sqrt(m2))
    near(area([u["A"], *M.values()]), c * w / 2 / w * sqrt(m2))
    return P(f"${a}$ ирмэгтэй кубын $B_1C_1$, $C_1D_1$ ирмэг дээр $C_1K = C_1L = {c}$ байх $K$, $L$ цэг авав. $A$, $K$, $L$ цэгийг дайрсан огтлолын талбайг олоорой. {ROOT[0]}", f"The points $K$ and $L$ on the edges $B_1C_1$ and $C_1D_1$ of a cube with edge ${a}$ have $C_1K = C_1L = {c}$. Find the area of the section through $A$, $K$ and $L$. {ROOT[1]}",
             f"${ans}$", [(f"${sr(Q(c, 2), m2)}$", "triangle", ("Энэ нь $AKL$ гурвалжны талбай. Хавтгай $BB_1$, $DD_1$ ирмэгийг бас огтолно.", "That is the area of the triangle $AKL$. The plane crosses the edges $BB_1$ and $DD_1$ too.")), (f"${sr(Q(a*a, w), m2)}$", "whole-base", ("Проекцыг бүтэн суурь гэж үзжээ. $C$ орой орчмын гурвалжин түүнд орохгүй.", "The projection was taken as the whole base. The triangle at the corner $C$ is not part of it.")), (n(base), "projection", ("Энэ нь огтлолын суурь дээрх проекцын талбай.", "That is the area of the projection of the section on the base."))],
             (f"Хавтгай $BB_1$, $DD_1$ ирмэгийг сууриас ${rat(z)}$ өндөрт огтолж, таван өнцөгт гарна. Суурь дээрх проекц ${a}^2 - \\frac{{{c}^2}}{{2}} = {rat(base)}$. Хавтгайн суурьтай үүсгэх өнцөг $\\varphi$ байг. $KL$-ийн дундаж цэгийн проекц $A$-аас ${half}$ зайд тул $\\text{{tg}}\\,\\varphi = {a} : {half} = {tn}$, $\\cos\\varphi = {cs}$. Талбай ${rat(base)} : {cs} = {ans}$.", f"The plane crosses $BB_1$ and $DD_1$ at the height ${rat(z)}$, so the section is a pentagon. Its projection on the base is ${a}^2 - \\frac{{{c}^2}}{{2}} = {rat(base)}$. Let $\\varphi$ be the angle of the plane with the base. The projection of the midpoint of $KL$ is ${half}$ from $A$, so $\\text{{tan}}\\,\\varphi = {a} : {half} = {tn}$ and $\\cos\\varphi = {cs}$. The area is ${rat(base)} : {cs} = {ans}$."),
             ("Огтлолыг суурь дээр проекцлоорой. Дүрсийн проекцын талбай нь дүрсийн талбайг хавтгай хоорондын өнцгийн косинусаар үржүүлсэнтэй тэнцүү. Энэ өнцгийг $ACC_1A_1$ диагональ огтлол дээр олоорой.", "Project the section on the base. The area of the projection of a figure is the area of the figure times the cosine of the angle between the planes. Find this angle on the diagonal section $ACC_1A_1$."),
             [f"Eq({S(base)}*sqrt(1 + 2*Rational({a},{w})**2), {S(base/w)}*sqrt({m2}))", f"Eq(Rational({a},{w})*({a}+{a}-{c}), {a})", f"Eq(Rational({a},{w})*{a}, {S(z)})"],
             fig=show(u, CF, poly, letters=L_("ABCDabcdKL"), more=M, height=220))


PARTS = [A, B, C, D, E_, F_, G, H_, X]
