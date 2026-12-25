# -*- coding: utf-8 -*-
"""Geometry · Transformations.

Skill: move a figure by a translation, a reflection, a rotation or a dilation,
in a drawing and in coordinates; recognise which one was used; read symmetry as
a transformation that changes nothing; and do several one after another.
What goes wrong: the two numbers of a vector swapped, the wrong sign changed by
a mirror, a mirror x = a treated as the y-axis, a quarter turn the wrong way or
without the swap, a turn about P done about the origin, a scale factor added,
an area multiplied by k once, the two steps done in the wrong order.
Can do it: undo a transformation, find the mirror, the centre or the vector from
a drawing, and use a reflection, a turn or a slide to solve a problem that does
not mention one (shortest paths, folds, equal areas).
"""
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, W, ang, circle, lin, note, plane, polygon, pt, rat, seg, table
from bank_kit import geo_fig

UNIT, PREFIX = "transformations", "geo-tr"
TITLE = ("Хувиргалт", "Transformations")
BLURB = ("Параллель зөөлт, тэнхлэгийн тэгш хэм, эргүүлэлт, гомотет, дүрсийн тэгш хэм, дараалсан хувиргалт ба тэдгээрийг ашиглан бодох бодлого.",
         "Translations, reflections, rotations and dilations, the symmetry of figures, transformations done one after another, and problems solved with them.")
MASTERY = {
    "skill": ("Дүрсийг параллель зөөж, тэгш хэмээр хувиргаж, эргүүлж, гомотетээр хувиргаж, ямар хувиргалт хийснийг зураг ба координатаас таньж олно.",
              "Translate, reflect, rotate and dilate figures, and recognise from a drawing or from coordinates which transformation was used."),
    "mistakes": [
        ("$x$ тэнхлэгийн хувьд тэгш хэмээр хувиргахад $x$-ийн тэмдгийг солих.", "Changing the sign of $x$ when reflecting across the $x$-axis."),
        ("$90^\\circ$ эргүүлэхэд хоёр координатын байрыг солихгүй орхих.", "Forgetting to swap the two coordinates in a $90^\\circ$ rotation."),
        ("Эргэлтийн төв координатын эх биш байхад эхийг тойруулан эргүүлэх.", "Turning about the origin when the centre is another point."),
        ("Гомотетийн коэффициентийг координатад нэмэх.", "Adding the scale factor of a dilation to the coordinates."),
        ("Дараалсан хоёр хувиргалтын дарааллыг солих.", "Doing two transformations in the wrong order."),
    ],
    "canDo": ("Тэгш хэмийн тэнхлэг, эргэлтийн төв, зөөлтийн векторыг зургаас олж, хамгийн богино зам, нугалсан цаас зэрэг бодлогыг хувиргалт ашиглан бодно.",
              "Find a mirror line, a centre or a vector from a drawing, and use transformations to solve problems about shortest paths, folded paper and equal areas."),
}
WHY.update({
    "swapped": ("Хоёр координатын байрыг сольжээ. Эхнийх нь хэвтээ, хоёр дахь нь босоо чиглэлийнх.", "The two coordinates are swapped. The first is horizontal, the second vertical."),
    "backwards": ("Хувиргалтыг эсрэг чиглэлд хийжээ.", "The transformation was done in the opposite direction."),
    "sign": ("Нэг координатын тэмдэг буруу байна.", "One coordinate has the wrong sign."),
    "arith": ("Тооцоонд алдаа гарчээ.", "There is a slip in the arithmetic."),
    "other-turn": ("Эргүүлэх чиглэлийг эсрэгээр авчээ.", "This is a turn in the opposite direction."),
    "half-turn": ("Энэ нь $180^\\circ$ эргүүлэхэд гарах цэг.", "That is the point a turn of $180^\\circ$ gives."),
    "origin": ("Төвийг координатын эх гэж үзжээ. Энэ бодлогод төв нь өөр цэг.", "The origin was taken as the centre. Here the centre is another point."),
    "vector-only": ("Энэ нь төвөөс тоолсон шилжилт. Дээр нь төвийн координатыг нэмнэ.", "That is the step counted from the centre. The coordinates of the centre must be added."),
    "no-half": ("Хоёрт хуваахаа мартжээ.", "Dividing by two was forgotten."),
    "halved": ("Энэ нь зөв хариуны хагас.", "That is half of the right answer."),
    "inverted": ("Коэффициентийг урвуугаар нь авчээ.", "The scale factor was taken upside down."),
    "added": ("Гомотет коэффициентээр үржүүлнэ, нэмэхгүй.", "A dilation multiplies by the scale factor. It does not add it."),
    "area-for-length": ("Талбайн харьцааг шууд хэрэглэжээ. Урт, координат нь түүний квадрат язгуураар өөрчлөгдөнө.", "The ratio of the areas was used directly. Lengths and coordinates change by its square root."),
    "order": ("Хоёр хувиргалтын дарааллыг сольжээ.", "The two transformations were done in the wrong order."),
    "first-only": ("Энэ нь зөвхөн эхний хувиргалтын дараах цэг.", "That is the point after the first transformation only."),
    "second-only": ("Зөвхөн хоёр дахь хувиргалтыг хийжээ.", "Only the second transformation was done."),
    "given": ("Энэ нь бодлогод өгсөн алдаатай хариу өөрөө.", "That is the wrong answer given in the problem itself."),
    "count": ("Тоолохдоо алдсан байна. Зураг дээр дахин шалгаарай.", "That is a miscount. Check it again on a drawing."),
    "rule": ("Энэ дүрмээр хүснэгтийн эхний мөр гарахгүй.", "This rule does not give the first row of the table."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${rat(v)}^\\circ$"


def p(a, b=None):
    a, b = a if b is None else (a, b)
    return f"${pt(a, b)}$"


def vec(a, b):
    return f"\\langle {rat(a)},\\ {rat(b)} \\rangle"


def v_(a, b):
    return f"${vec(a, b)}$"


def pc(x, y, at):
    """Checks that the two sympy expressions give the point `at`."""
    return [f"Eq({x}, {S(at[0])})", f"Eq({y}, {S(at[1])})"]


def pr(v):
    """A number inside a check, always in brackets."""
    return f"({S(v)})"


def loop(q):
    return [*q, q[0]]


def lab(q, letters, prime=False):
    return [(float(x), float(y), l + ("′" if prime else "")) for (x, y), l in zip(q, letters)]


def fits(*shapes, x=(-6, 6), y=(-6, 6)):
    for s in shapes:
        assert all(x[0] <= a <= x[1] and y[0] <= b <= y[1] for a, b in s), s


def two(t, u, x=(-6, 6), y=(-6, 6), letters="ABC", **kw):
    """A figure outlined, its image shaded, letters at the corners."""
    fits(t, u, x=x, y=y)
    f = [[(float(a), float(b)) for a, b in s] for s in (t, u)]
    return plane(x=x, y=y, paths=[loop(s) for s in f], regions=[f[1]], points=lab(t, letters) + lab(u, letters, True), **kw)


def rot(q, a, c=(0, 0)):
    """q turned anticlockwise about c by a multiple of 90 degrees."""
    x, y = q[0] - c[0], q[1] - c[1]
    x, y = {0: (x, y), 90: (-y, x), 180: (-x, -y), 270: (y, -x)}[a % 360]
    return (x + c[0], y + c[1])


def ok(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (a, b)


def pol(r, a, c=(0, 0)):
    return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))


def rt(v):
    """The square root of a whole number in simplest form."""
    return f"${sp.latex(sp.sqrt(v))}$"


# transformations as data: (what it does, Mongolian "and then", Mongolian "did", English, coordinates as text)
def T_(a, b):
    m = f"{v_(a, b)} вектороор параллель "
    return (lambda q: (q[0] + a, q[1] + b), m + "зөөгөөд", m + "зөөв", f"translated by {v_(a, b)}")


def M_(line):
    f = {"x": lambda q: (q[0], -q[1]), "y": lambda q: (-q[0], q[1]), "y = x": lambda q: (q[1], q[0]), "y = -x": lambda q: (-q[1], -q[0])}[line]
    mn, en = (f"${line}$ тэнхлэгийн", f"the ${line}$-axis") if line in "xy" else (f"${line}$ шулууны", f"the line ${line}$")
    m = f"{mn} хувьд тэгш хэмээр "
    return (f, m + "хувиргаад", m + "хувиргав", f"reflected across {en}")


def R_(a):
    m = f"координатын эхийг тойруулан цагийн зүүний эсрэг ${a}^\\circ$-аар "
    return (lambda q: rot(q, a), m + "эргүүлээд", m + "эргүүлэв", f"rotated ${a}^\\circ$ counterclockwise about the origin")


def D_(k):
    k = Q(k)
    m = f"координатын эх дээр төвтэй, ${rat(k)}$ коэффициенттэй гомотетээр "
    return (lambda q: (k * q[0], k * q[1]), m + "хувиргаад", m + "хувиргав", f"dilated from the origin with scale factor ${rat(k)}$")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Параллель зөөлт", "Translations"),
         ("Цэг бүр ижил вектороор зөөгдөнө. Векторыг зургаас уншиж, буцааж, дүрсийн талбайд хэрэглэнэ.", "Every point moves by the same vector. Read it from a drawing, undo it and use it with areas."),
         ("Параллель зөөлтийн векторыг олж, зөөлтийг хийж, буцаах.", "Find the vector of a translation, use it and undo it."),
         ("Эхний тоо нь хэвтээ, хоёр дахь нь босоо шилжилт. Харгалзах хоёр цэгийг жишнэ.", "The first number is the horizontal step and the second the vertical one. Compare a point with its image."))


@A.kind("figure", 1, [([(-5, 1), (-2, 1), (-4, 5)], 6, -4), ([(1, 2), (5, 3), (2, 5)], -5, -6), ([(2, -5), (5, -4), (3, -1)], -7, 3)])
def _(t, a, b):
    u = [(x + a, y + b) for x, y in t]
    (x, y), (X, Y) = t[0], u[0]
    return P("Зурагт $ABC$ гурвалжныг параллель зөөж, будсан $A'B'C'$ гурвалжныг гаргажээ. Зөөлтийн векторыг $\\langle a,\\ b \\rangle$ хэлбэрээр бичээрэй.", "In the figure triangle $ABC$ was translated to the shaded triangle $A'B'C'$. Write the vector of the translation in the form $\\langle a,\\ b \\rangle$.",
             v_(a, b), [(v_(b, a), "swapped"), (v_(-a, -b), "backwards", ("Энэ вектор $A'$-ийг $A$ руу буцаана.", "This vector takes $A'$ back to $A$.")), (v_(a, -b), "sign")],
             (f"$A{pt(x, y)}$, $A'{pt(X, Y)}$. $a = {X} - {rat(x) if x >= 0 else f'({x})'} = {a}$, $b = {Y} - {rat(y) if y >= 0 else f'({y})'} = {b}$.",) * 2,
             ("$A$ ба $A'$ цэгийн координатыг уншиж жишээрэй.", "Read the coordinates of $A$ and $A'$ and compare them."), pc(f"{X}-({x})", f"{Y}-({y})", (a, b)), fig=two(t, u))


@A.kind("reverse", 1, [((2, -3), (-1, 4), (5, 6)), ((-4, 1), (3, -1), (2, -7)), ((0, 5), (-6, 2), (-3, -4))])
def _(a, a1, c1):
    v = (a1[0] - a[0], a1[1] - a[1])
    c = (c1[0] - v[0], c1[1] - v[1])
    return P(f"Параллель зөөлт $A{pt(*a)}$ цэгийг $A'{pt(*a1)}$ цэгт буулгана. Мөн энэ зөөлт $C$ цэгийг $C'{pt(*c1)}$ цэгт буулгасан бол $C$ цэгийн координатыг олоорой.", f"A translation takes $A{pt(*a)}$ to $A'{pt(*a1)}$. The same translation takes $C$ to $C'{pt(*c1)}$. Find the coordinates of $C$.",
             p(c), [(p(c1[0] + v[0], c1[1] + v[1]), "backwards", ("$C'$-ийг дахин нэг удаа зөөжээ. $C$-г олохын тулд буцаах ёстой.", "$C'$ was moved once more. To find $C$ the translation has to be undone.")), (p(c1[0] - v[0], c1[1] + v[1]), "sign"), (p(c1[0] - v[1], c1[1] - v[0]), "swapped")],
             (f"Вектор нь {v_(*v)}. $C$ цэгийг олохдоо $C'$-ийн координатаас векторыг хасна: {p(c)}.", f"The vector is {v_(*v)}. To get $C$, subtract the vector from the coordinates of $C'$: {p(c)}."),
             ("Эхлээд $A$-г $A'$ болгосон векторыг олоорой.", "First find the vector that takes $A$ to $A'$."), pc(f"{c1[0]}-(({a1[0]})-({a[0]}))", f"{c1[1]}-(({a1[1]})-({a[1]}))", c))


@A.kind("reverse", 1, [((5, -2), (-8, 6)), ((-3, -7), (9, 2)), ((-6, 4), (-1, -9))])
def _(u, v):
    s = (u[0] + v[0], u[1] + v[1])
    return P(f"Дүрсийг эхлээд {v_(*u)}, дараа нь {v_(*v)} вектороор параллель зөөв. Дүрсийг анхны байранд нь ганц зөөлтөөр буцаах векторыг бичээрэй.", f"A figure is translated by {v_(*u)} and then by {v_(*v)}. Write the single vector that brings the figure back to where it started.",
             v_(-s[0], -s[1]), [(v_(*s), "backwards", ("Энэ нь хоёр зөөлтийн нийлбэр вектор. Буцаах вектор үүний эсрэг.", "That is the sum of the two vectors. The way back is the opposite of it.")), (v_(-v[0], -v[1]), "second-only", ("Энэ вектор зөвхөн хоёр дахь зөөлтийг буцаана.", "This vector undoes the second translation only.")), (v_(-s[0], s[1]), "sign", ("Хоёр координатын тэмдгийг хоёуланг нь солих ёстой.", "Both signs have to change."))],
             (f"Хоёр зөөлт нийлээд {v_(*s)}. Буцаах вектор нь түүний эсрэг: {v_(-s[0], -s[1])}.", f"Together the two translations are {v_(*s)}. The way back is the opposite vector: {v_(-s[0], -s[1])}."),
             ("Хоёр зөөлтийг эхлээд нэг вектор болгоорой.", "First turn the two translations into one vector."), pc(f"-(({u[0]})+({v[0]}))", f"-(({u[1]})+({v[1]}))", (-s[0], -s[1])))


@A.kind("figure", 2, [((-5, -1, 6, 4), (2, 1)), ((0, -4, 5, 5), (-3, 1)), ((-2, -1, 4, 6), (3, -2))])
def _(r, v):
    x, y, w, h = r
    a, b = map(abs, v)
    box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    fits(box, [(i + v[0], j + v[1]) for i, j in box])
    return P(f"Зурагт өгсөн тэгш өнцөгтийг {v_(*v)} вектороор параллель зөөв. Анхны ба шинэ тэгш өнцөгтийн давхцсан хэсгийн талбай хэдэн квадрат нэгж вэ?", f"The rectangle in the figure is translated by {v_(*v)}. How many square units is the area where the old and the new rectangle overlap?",
             n((w - a) * (h - b)), [(n(w * h - a * b), "arith", ("Талбайгаас векторын хоёр тооны үржвэрийг хасаж болохгүй. Давхцсан хэсгийн хоёр талыг олоорой.", "Taking the product of the two numbers of the vector from the area does not work. Find the two sides of the overlap.")), (n(a * b), "arith", ("Векторын хоёр тоог үржүүлжээ. Энэ нь давхцсан хэсгийн талбай биш.", "The two numbers of the vector were multiplied. That is not the overlap.")), (n(w * h), "arith", ("Энэ нь бүтэн тэгш өнцөгтийн талбай.", "That is the area of the whole rectangle."))],
             (f"Тэгш өнцөгт ${w} \\times {h}$ хэмжээтэй. Давхцсан хэсэг нь мөн тэгш өнцөгт, талууд нь ${w} - {a} = {w-a}$ ба ${h} - {b} = {h-b}$. Талбай нь ${w-a} \\cdot {h-b} = {(w-a)*(h-b)}$.", f"The rectangle measures ${w} \\times {h}$. The overlap is a rectangle with sides ${w} - {a} = {w-a}$ and ${h} - {b} = {h-b}$. Its area is ${w-a} \\cdot {h-b} = {(w-a)*(h-b)}$."),
             ("Шинэ тэгш өнцөгтийг зураг дээр нэмж зураарай.", "Draw the new rectangle on the figure."), [f"Eq(({w}-{a})*({h}-{b}), {(w-a)*(h-b)})"], fig=plane(paths=[loop(box)]))


@A.kind("figure", 2, [((-4, -2), (-3, 2), (5, 0)), ((-3, 4), (2, 3), (0, -6)), ((5, -3), (4, 3), (-7, 0))])
def _(a, b, v):
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    s, h = (abs(v[0]), dy) if v[1] == 0 else (abs(v[1]), dx)
    o = dx + dy - h
    fits([a, b, (a[0] + v[0], a[1] + v[1]), (b[0] + v[0], b[1] + v[1])])
    area = s * h
    ok(abs((b[0] - a[0]) * v[1] - (b[1] - a[1]) * v[0]), area)
    side = ("$AA'$ ба $BB'$ талууд хэвтээ", "the sides $AA'$ and $BB'$ are horizontal") if v[1] == 0 else ("$AA'$ ба $BB'$ талууд босоо", "the sides $AA'$ and $BB'$ are vertical")
    return P(f"Зурагт өгсөн $AB$ хэрчмийг {v_(*v)} вектороор параллель зөөж $A'B'$ хэрчим гаргав. $ABB'A'$ параллелограммын талбайг олоорой.", f"Segment $AB$ in the figure is translated by {v_(*v)} to give segment $A'B'$. Find the area of the parallelogram $ABB'A'$.",
             n(area), [(n(Q(area, 2)), "halved", ("Энэ нь $ABA'$ гурвалжны талбай.", "That is the area of triangle $ABA'$.")), (n(s * o), "arith", ("Өндрийг буруу чиглэлд хэмжжээ. Өндөр нь $AA'$-д перпендикуляр.", "The height was measured the wrong way. It is perpendicular to $AA'$.")), (n(h * (s + o)), "arith", ("Энэ нь параллелограммыг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle drawn round the parallelogram."))],
             (f"$AA' = BB' = {s}$ бөгөөд {side[0]}. Тэдгээрийн хоорондох зай ${h}$. Талбай нь ${s} \\cdot {h} = {area}$.", f"$AA' = BB' = {s}$ and {side[1]}. The distance between them is ${h}$. The area is ${s} \\cdot {h} = {area}$."),
             ("$AA'$ талыг суурь болгож авбал өндөр нь хэд вэ?", "Take $AA'$ as the base. What is the height?"), [f"Eq(Abs((({b[0]})-({a[0]}))*({v[1]}) - (({b[1]})-({a[1]}))*({v[0]})), {area})"], fig=plane(paths=[[a, b]], points=[(*a, "A"), (*b, "B")]))


@A.kind("modelling", 3, [((3, 1), (-1, 2), 4, 3, (5, 6), (6, 2)), ((2, -1), (1, 3), 5, 2, (4, 4), (8, 3)), ((4, 1), (-3, 2), 3, 5, (6, 9), (1, 6))])
def _(u, v, a, b, wx, wy):
    X, Y = a * u[0] + b * v[0], a * u[1] + b * v[1]
    assert wx[0] * u[0] + wx[1] * v[0] == X and wx[0] * u[1] + wx[1] * v[1] != Y
    assert wy[0] * u[1] + wy[1] * v[1] == Y and wy[0] * u[0] + wy[1] * v[0] != X
    co = lambda k, l: "" if k == 1 else "-" if k == -1 else str(k)
    e = lambda i: f"{co(u[i], 0)}m {'-' if v[i] < 0 else '+'} {co(abs(v[i]), 0)}n = {(X, Y)[i]}"
    return P(f"Ханын цаасны хээ {v_(*u)} ба {v_(*v)} вектороор зөөхөд давтагддаг. $(0,\\ 0)$ цэг дээрх цэцгийг эхний вектороор $m$ удаа, хоёр дахиар нь $n$ удаа зөөхөд {p(X, Y)} цэг дээр буув. $(m,\\ n)$ хосыг олоорой.", f"A wallpaper pattern repeats when it is translated by {v_(*u)} or by {v_(*v)}. The flower at $(0,\\ 0)$ is moved $m$ times by the first vector and $n$ times by the second, and lands on the flower at {p(X, Y)}. Find the pair $(m,\\ n)$.",
             p(a, b), [(p(b, a), "swapped", ("$m$ ба $n$-ийн байрыг сольжээ.", "$m$ and $n$ are swapped.")), (p(wx), "arith", ("Энэ хос зөвхөн хэвтээ шилжилтэд таарна. Босоо шилжилтийг шалгаарай.", "This pair fits the horizontal step only. Check the vertical one.")), (p(wy), "arith", ("Энэ хос зөвхөн босоо шилжилтэд таарна. Хэвтээ шилжилтийг шалгаарай.", "This pair fits the vertical step only. Check the horizontal one."))],
             (f"Хэвтээ шилжилтээс ${e(0)}$, босоо шилжилтээс ${e(1)}$. Системийг бодоход $m = {a}$, $n = {b}$.", f"The horizontal steps give ${e(0)}$ and the vertical ones ${e(1)}$. Solving the system gives $m = {a}$, $n = {b}$."),
             ("Хэвтээ ба босоо шилжилт бүрд нэг тэгшитгэл бичээрэй.", "Write one equation for the horizontal steps and one for the vertical steps."), [f"Eq({a}*({u[0]})+{b}*({v[0]}), {X})", f"Eq({a}*({u[1]})+{b}*({v[1]}), {Y})", f"Ne(({u[0]})*({v[1]})-({u[1]})*({v[0]}), 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тэнхлэгийн тэгш хэм", "Reflections"),
         ("Анхны цэг ба гарсан цэг тэнхлэгээс ижил зайд, эсрэг талд нь оршино. Тэнхлэг нь координатын тэнхлэг биш ч байж болно.", "A point and its image are equally far from the mirror, on opposite sides. The mirror need not be an axis."),
         ("Тэгш хэмийн тэнхлэгийг олох, цэгийг дурын босоо, хэвтээ, налуу тэнхлэгийн хувьд хувиргах.", "Find the mirror line and reflect points in vertical, horizontal and slanted mirrors."),
         ("Тэнхлэг нь анхны цэг ба гарсан цэгийг холбосон хэрчмийг дундуур нь, тэгш өнцгөөр огтолно.", "The mirror cuts the segment from a point to its image in half, at a right angle."))


@B.kind("figure", 1, [("x", 1, [(2, 1), (5, 2), (4, 5), (2, 4)]), ("y", -1, [(-4, 1), (1, 0), (3, 3), (-2, 4)]), ("x", Q(-1, 2), [(1, -4), (5, -3), (3, 1), (1, 0)])])
def _(c, m, t):
    u = [(2 * m - x, y) if c == "x" else (x, 2 * m - y) for x, y in t]
    fits(t, u)
    i = 0 if c == "x" else 1
    a, b = t[0][i], u[0][i]
    o = "y" if c == "x" else "x"
    e = lambda k, v: f"${k} = {rat(v)}$"
    return P("Зурагт дөрвөн өнцөгтийг нэг шулууны хувьд тэгш хэмээр хувиргаж, будсан дөрвөн өнцөгтийг гаргажээ. Тэр шулууны тэгшитгэлийг бичээрэй.", "In the figure a quadrilateral was reflected across a line, and the shaded quadrilateral is its image. Write the equation of that line.",
             e(c, m), [(e(o, m), "swapped", (f"$x = c$ нь босоо, $y = c$ нь хэвтээ шулуун. Хоёрыг андуурчээ.", "$x = c$ is a vertical line and $y = c$ a horizontal one. They are mixed up.")), (e(c, 0), "origin", ("Координатын тэнхлэг хоёр дүрсээс ижил зайд биш байна.", "The coordinate axis is not equally far from the two figures.")), (e(c, 2 * m), "no-half"), (e(c, -m), "sign", ("Тэмдэг буруу байна. Шулуун хоёр дүрсийн яг дундуур өнгөрнө.", "The sign is wrong. The line passes exactly halfway between the two figures."))],
             (f"Харгалзах хоёр оройн ${c}$ координат ${rat(a)}$ ба ${rat(b)}$. Дундаж нь ${rat(m)}$ тул шулуун нь {e(c, m)}.", f"Two matching corners have ${c}$-coordinates ${rat(a)}$ and ${rat(b)}$. Halfway between them is ${rat(m)}$, so the line is {e(c, m)}."),
             ("Харгалзах хоёр оройг холбосон хэрчмийн дунд цэгийг олоорой.", "Find the middle of the segment joining two matching corners."), [f"Eq(({pr(a)}+{pr(b)})/2, {S(m)})"], fig=plane(paths=[loop(t), [(float(x), float(y)) for x, y in loop(u)]], regions=[[(float(x), float(y)) for x, y in u]]))


@B.kind("direct", 1, [((7, -2), "x", 3), ((-4, 5), "y", 2), ((-1, -6), "x", -5)])
def _(a, c, m):
    x, y = a
    r = (2 * m - x, y) if c == "x" else (x, 2 * m - y)
    i = 0 if c == "x" else 1
    k = abs(a[i] - m)
    ax = (-x, y) if c == "x" else (x, -y)
    on = (m, y) if c == "x" else (x, m)
    w = (x, 2 * m - y) if c == "x" else (2 * m - x, y)
    return P(f"$A{pt(x, y)}$ цэгийг ${c} = {m}$ шулууны хувьд тэгш хэмээр хувиргав. Гарсан цэгийн координатыг бичээрэй.", f"The point $A{pt(x, y)}$ is reflected across the line ${c} = {m}$. Write the coordinates of its image.",
             p(r), [(p(ax), "origin", ("Координатын тэнхлэгийн хувьд хувиргажээ. Тэнхлэг нь өөр шулуун.", "That is a reflection across a coordinate axis. The mirror here is another line.")), (p(on), "halved", ("Цэг тэнхлэг дээр зогсчээ. Цааш мөн тийм зайд явна.", "The point stopped on the mirror. It goes on by the same distance.")), (p(w), "swapped", ("Буруу координатыг өөрчилжээ. Босоо тэнхлэг $x$-ийг, хэвтээ тэнхлэг $y$-ийг өөрчилнө.", "The wrong coordinate was changed. A vertical mirror changes $x$ and a horizontal one changes $y$."))],
             (f"$A$ цэгээс шулуун хүртэл ${k}$ нэгж. Нөгөө талд нь мөн ${k}$ нэгж яваад ${c}$ координат ${r[i]}$ болно: {p(r)}.", f"$A$ is ${k}$ units from the line. Going ${k}$ units past it, the ${c}$-coordinate becomes ${r[i]}$: {p(r)}."),
             ("Цэгээс шулуун хүртэлх зайг олоорой.", "Find the distance from the point to the line."), [f"Eq(({a[i]}+({r[i]}))/Integer(2), {m})", f"Eq({k}, Abs({a[i]}-({m})))"])


@B.kind("reverse", 2, [("y = -x", [(2, 5), (-3, 1), (4, -6)]), ("y = x", [(3, -1), (-2, -4), (-5, 6)]), ("x = 2", [(5, 1), (0, -3), (7, 2)])])
def _(l, q):
    f = {"y = -x": lambda a, b: (-b, -a), "y = x": lambda a, b: (b, a), "x = 2": lambda a, b: (4 - a, b)}[l]
    im = [f(*r) for r in q]
    x, y = q[2]
    t = [table([("анхны цэг", "point")[k], ("гарсан цэг", "image")[k]], [[f"$A{pt(*q[0])}$", f"$A'{pt(*im[0])}$"], [f"$B{pt(*q[1])}$", f"$B'{pt(*im[1])}$"], [f"$C{pt(*q[2])}$", "$C'$"]]) for k in (0, 1)]
    cand = [((y, x), lambda a, b: (b, a)), ((-y, -x), lambda a, b: (-b, -a)), ((-x, y), lambda a, b: (-a, b)), ((-x, -y), lambda a, b: (-a, -b)), ((-y, x), lambda a, b: (-b, a))]
    wrong = [(p(r), "rule") for r, g in cand if r != im[2] and g(*q[0]) != im[0]]
    e = {"y = -x": (f"-({y})", f"-({x})"), "y = x": (f"{y}", f"{x}"), "x = 2": (f"2*2-({x})", f"{y}")}[l]
    rule = {"y = -x": "(x,\\ y) \\to (-y,\\ -x)", "y = x": "(x,\\ y) \\to (y,\\ x)", "x = 2": "(x,\\ y) \\to (4 - x,\\ y)"}[l]
    return P(f"Гурван цэгийг нэг шулууны хувьд тэгш хэмээр хувиргав. Хүснэгтэд дутуу байгаа $C'$ цэгийн координатыг олоорой.{t[0]}", f"Three points were reflected across the same line. Find the coordinates of $C'$, which are missing from the table.{t[1]}",
             p(im[2]), wrong, (f"$A$, $B$ хоёрт таарах дүрэм нь ${rule}$, тэнхлэг нь ${l}$. Иймд $C'$ нь {p(im[2])}.", f"The rule that fits both $A$ and $B$ is ${rule}$, a reflection across ${l}$. So $C'$ is {p(im[2])}."),
             ("$A$-г $A'$ болгосон дүрмийг бичээд $B$ дээр шалгаарай.", "Write the rule that takes $A$ to $A'$ and test it on $B$."), pc(*e, im[2]))


@B.kind("figure", 2, [((6, 2),), ((1, 5),), ((5, -2),)])
def _(a):
    x, y = a
    s = Q(abs(x * x - y * y), 2)
    r2 = lambda k: "\\sqrt{2}" if k == 1 else f"{rat(k)}\\sqrt{{2}}"
    aa, om = abs(x - y), Q(abs(x + y), 2)
    return P("Зурагт өгсөн $A$ цэгийг $y = x$ шулууны хувьд тэгш хэмээр хувиргаж $A'$ цэг гаргав. $O$ нь координатын эх. $OAA'$ гурвалжны талбайг олоорой.", "The point $A$ in the figure is reflected across the line $y = x$ to give the point $A'$, and $O$ is the origin. Find the area of triangle $OAA'$.",
             n(s), [(n(2 * s), "no-half"), (n(Q(x * x + y * y, 2)), "arith", ("$AOA'$ өнцгийг тэгш гэж үзжээ. Тэгш хэм ийм өнцөг өгдөггүй.", "Angle $AOA'$ was taken as a right angle. A reflection does not give that.")), (n(Q(abs(x * y), 2)), "arith", ("$A$ цэгийн хоёр координатыг катет болгож авчээ. Энэ нь өөр гурвалжин.", "The two coordinates of $A$ were used as legs. That is a different triangle."))],
             (f"$A{pt(x, y)}$, $A'{pt(y, x)}$. $AA' = {r2(aa)}$. $y = x$ шулуун $AA'$-ийг дундуур нь перпендикуляр огтолно, өндөр нь ${r2(om)}$. Талбай нь $\\frac{{1}}{{2}} \\cdot {r2(aa)} \\cdot {r2(om)} = {rat(s)}$.", f"$A{pt(x, y)}$, $A'{pt(y, x)}$. $AA' = {r2(aa)}$. The line $y = x$ cuts $AA'$ in half at a right angle, and the height along it is ${r2(om)}$. The area is $\\frac{{1}}{{2}} \\cdot {r2(aa)} \\cdot {r2(om)} = {rat(s)}$."),
             ("$OAA'$ нь адил хажуут гурвалжин. Өндөр нь $y = x$ шулуун дээр оршино.", "Triangle $OAA'$ is isosceles. Its height lies on the line $y = x$."), [f"Eq(Abs(({x})*({x})-({y})*({y}))/Integer(2), {S(s)})", f"Eq(({aa}*sqrt(2))*({S(om)}*sqrt(2))/2, {S(s)})"], fig=plane(lines=[(1, 0, None, True)], points=[(x, y, "A"), (0, 0, "O")]))


@B.kind("multi-step", 2, [(6, 8, 10), (5, 12, 13), (8, 15, 17)])
def _(h, b, c):
    ok(h * h + b * b, c * c)
    pts = {"A": (0, h), "D": (0, -h), "H": (0, 0), "B": (b, 0), "l": (-0.3 * b, 0), "r": (1.25 * b, 0), "z": (1.25 * b, 0.1 * h)}
    f = geo_fig(pts, [seg("l", "r"), seg("A", "D", dashed=True), seg("A", "B", color="accent"), seg("D", "B", color="accent"), ang("H", "A", "B", right=True), note("z", "m")], show="ADHB", height=190)
    for q in f["geo"]["points"]:
        if q["id"] == "D":
            q["label"] = "A′"
    return P(f"$A$ цэгийг $m$ шулууны хувьд тэгш хэмээр хувиргаж $A'$ цэг гаргав. $AA'$ хэрчим $m$ шулууныг $H$ цэгт огтолно. $B$ цэг $m$ дээр оршино. $AA' = {2*h}$, $HB = {b}$ бол $ABA'$ гурвалжны периметрийг олоорой.", f"The point $A$ is reflected across the line $m$ to give $A'$. The segment $AA'$ meets $m$ at $H$, and the point $B$ lies on $m$. $AA' = {2*h}$ and $HB = {b}$. Find the perimeter of triangle $ABA'$.",
             n(2 * c + 2 * h), [(n(2 * c), "arith", ("$AA'$ талыг нэмэхээ мартжээ.", "The side $AA'$ was not added.")), (n(c + 2 * h), "arith", ("$AB$ ба $A'B$ хоёр тэнцүү тал. Нэгийг нь л нэмжээ.", "$AB$ and $A'B$ are two equal sides. Only one was added.")), (n(2 * (h + b + c)), "arith", ("Энэ нь $AHB$, $A'HB$ хоёр гурвалжны периметрийн нийлбэр. $HB$ бол $ABA'$-ийн тал биш.", "That adds the perimeters of $AHB$ and $A'HB$. $HB$ is not a side of $ABA'$."))],
             (f"$m$ нь $AA'$-ийг таллан, перпендикуляр огтолно: $AH = {h}$. $AB = \\sqrt{{{h}^2 + {b}^2}} = {c}$, $A'B = AB = {c}$. Периметр нь $2 \\cdot {c} + {2*h} = {2*c+2*h}$.", f"$m$ cuts $AA'$ in half at a right angle: $AH = {h}$. $AB = \\sqrt{{{h}^2 + {b}^2}} = {c}$ and $A'B = AB = {c}$. The perimeter is $2 \\cdot {c} + {2*h} = {2*c+2*h}$."),
             ("$m$ шулуун $AA'$ хэрчмийг хэрхэн огтлох вэ?", "How does the line $m$ cut the segment $AA'$?"), [f"Eq(2*sqrt({h}**2+{b}**2)+2*{h}, {2*c+2*h})"], fig=f)


@B.kind("modelling", 2, [(4, 50), (1, 35), (8, 20)])
def _(h, m):
    t = 720 - 60 * h - m
    H, M = divmod(t, 60)
    a, b = 90 - (30 * h + m / 2), 90 - 6 * m
    pts = {"O": (0, 0), "h": pol(2, a), "m": pol(3.3, b)}
    obj = [circle("O", 4.3)]
    for i in range(12):
        pts[f"i{i}"], pts[f"j{i}"] = pol(3.7 if i else 3.5, 90 - 30 * i), pol(4.1, 90 - 30 * i)
        obj.append(seg(f"i{i}", f"j{i}"))
    obj += [seg("O", "h", color="blue"), seg("O", "m", color="accent")]
    c = lambda x, y: f"${x}:{y:02d}$"
    return P("Дугааргүй ханын цаг толинд зурагт үзүүлснээр харагдаж байна. Яг одоо хэдэн цаг болж байна вэ? Хариуг цаг:минут хэлбэрээр бичээрэй.", "A wall clock has no numbers on it. The figure shows how it looks in a mirror. What time is it really? Write the answer as hours:minutes.",
             c(H, M), [(c(h, m), "given", ("Энэ нь толин дахь дүрсээс шууд уншсан цаг.", "That is the time read straight from the mirror.")), (c(H, m), "arith", ("Богино зүүг хувиргаад, урт зүүг хувиргаагүй байна.", "The short hand was reflected but the long hand was not.")), (c(h, M), "arith", ("Урт зүүг хувиргаад, богино зүүг хувиргаагүй байна.", "The long hand was reflected but the short hand was not."))],
             (f"Толин дахь зүү {c(h, m)} гэж харагдана. Босоо тэнхлэгийн хувьд буцааж хувиргахад урт зүү ${M}$ минут, богино зүү ${H}$ ба ${H + 1}$-ийн хооронд заана: {c(H, M)}.", f"In the mirror the hands look like {c(h, m)}. Reflect them back across the vertical line: the long hand points to ${M}$ minutes and the short hand lies between ${H}$ and ${H + 1}$: {c(H, M)}."),
             ("Толь зүүн, баруун талыг сольж харуулна. $12$ нь дээрээ хэвээр үлдэнэ.", "A mirror swaps left and right. The $12$ stays at the top."), [f"Eq({h}*60+{m}+{H}*60+{M}, 12*60)"], fig=geo_fig(pts, obj, height=170))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Эргүүлэлт", "Rotations"),
         ("Эргүүлэлтийг төв, өнцөг, чиглэл гурав тодорхойлно. Төв нь координатын эх биш ч байж болно.", "A rotation needs a centre, an angle and a direction. The centre need not be the origin."),
         ("Дүрсийг эргүүлэх, эргэлтийн өнцөг ба төвийг олох.", "Rotate figures, and find the angle and the centre of a rotation."),
         ("$90^\\circ$ эргэхэд хэвтээ ба босоо шилжилт байраа солино. Төвөөс эхэлж тоолно.", "In a $90^\\circ$ turn the horizontal and vertical steps swap. Count from the centre."))


@C.kind("figure", 1, [([(1, 2), (5, 1), (3, 4)], 270, 1), ([(-5, 1), (-2, 2), (-4, 5)], 90, 2), ([(2, -1), (5, -3), (1, -4)], 180, 1)])
def _(t, a, i):
    x, y = t[i]
    r, L = rot(t[i], a), "ABC"[i]
    rule = {90: "(-y,\\ x)", 180: "(-x,\\ -y)", 270: "(y,\\ -x)"}[a]
    ex = {90: (f"-({y})", f"{x}"), 180: (f"-({x})", f"-({y})"), 270: (f"{y}", f"-({x})")}[a]
    o = [(p(rot(t[i], b)), "half-turn" if b == 180 else "other-turn", *([("Энэ нь $90^\\circ$ эргүүлэхэд гарах цэг.", "That is the point a turn of $90^\\circ$ gives.")] if b == 90 and a == 180 else [("Энэ нь $270^\\circ$ эргүүлэхэд гарах цэг.", "That is the point a turn of $270^\\circ$ gives.")] if a == 180 else [])) for b in (90, 180, 270) if b != a]
    return P(f"Зурагт өгсөн $ABC$ гурвалжныг координатын эхийг тойруулан цагийн зүүний эсрэг ${a}^\\circ$-аар эргүүлэв. ${L}'$ цэгийн координатыг бичээрэй.", f"Triangle $ABC$ in the figure is rotated ${a}^\\circ$ counterclockwise about the origin. Write the coordinates of ${L}'$.",
             p(r), [*o, (p(y, x), "sign", ("Координатуудын байрыг сольсон ч тэмдгийг тохируулаагүй байна.", "The coordinates were swapped, but the signs were left alone.")) if a != 180 else (p(-x, y), "sign")],
             (f"${L}{pt(x, y)}$. ${a}^\\circ$ эргэлтийн дүрэм $(x,\\ y) \\to {rule}$ тул ${L}'{pt(*r)}$.", f"${L}{pt(x, y)}$. The rule for ${a}^\\circ$ is $(x,\\ y) \\to {rule}$, so ${L}'{pt(*r)}$."),
             ("Эхлээд оройн координатыг зургаас уншаарай.", "First read the coordinates of the corner from the figure."), pc(*ex, r), fig=plane(paths=[loop(t)], points=lab(t, "ABC")))


@C.kind("figure", 2, [([(1, 1), (5, 2), (2, 4)], 90), ([(-1, 2), (-1, 6), (-4, 3)], 270), ([(1, -2), (4, -1), (3, -5)], 180)])
def _(t, a):
    u = [rot(q, a) for q in t]
    q, r = t[0], u[0]
    rule = {90: "(-y,\\ x)", 180: "(-x,\\ -y)", 270: "(y,\\ -x)"}[a]
    fb = {90: ("$90^\\circ$ эргэлт цэгийг $(-y,\\ x)$ болгоно. $A'$ үүнтэй таарахгүй.", "A turn of $90^\\circ$ gives $(-y,\\ x)$. That does not fit $A'$."), 180: ("$180^\\circ$ эргэлт цэгийг $(-x,\\ -y)$ болгоно. $A'$ үүнтэй таарахгүй.", "A turn of $180^\\circ$ gives $(-x,\\ -y)$. That does not fit $A'$."), 270: ("$270^\\circ$ эргэлт цэгийг $(y,\\ -x)$ болгоно. $A'$ үүнтэй таарахгүй.", "A turn of $270^\\circ$ gives $(y,\\ -x)$. That does not fit $A'$.")}
    return P("Зурагт $ABC$ гурвалжныг координатын эхийг тойруулан цагийн зүүний эсрэг эргүүлж, будсан $A'B'C'$ гурвалжныг гаргажээ. Хэдэн градус эргүүлсэн бэ? Өнцөг $360^\\circ$-аас бага.", "In the figure triangle $ABC$ was rotated counterclockwise about the origin to give the shaded triangle $A'B'C'$. Through how many degrees was it turned? The angle is less than $360^\\circ$.",
             d(a), [*[(d(b), "other-turn", fb[b]) for b in (90, 270, 180) if b != a], (d(45), "arith", ("$A$ ба $A'$-ийг координатын эхтэй холбоход үүсэх өнцөг $45^\\circ$-аас их.", "Join $A$ and $A'$ to the origin: the angle between them is more than $45^\\circ$."))],
             (f"$A{pt(*q)}$, $A'{pt(*r)}$. Энэ нь $(x,\\ y) \\to {rule}$ дүрэм тул ${a}^\\circ$.", f"$A{pt(*q)}$, $A'{pt(*r)}$. This is the rule $(x,\\ y) \\to {rule}$, so the angle is ${a}^\\circ$."),
             ("$A$ ба $A'$ цэгийг координатын эхтэй холбоод хоорондох өнцгийг хараарай.", "Join $A$ and $A'$ to the origin and look at the angle between them."), [f"Eq(simplify(re(({q[0]}+({q[1]})*I)*exp(I*pi*{a}/180)) - ({r[0]})), 0)", f"Eq(simplify(im(({q[0]}+({q[1]})*I)*exp(I*pi*{a}/180)) - ({r[1]})), 0)"], fig=two(t, u))


@C.kind("reverse", 2, [((4, 1), 2027), ((-3, 5), 1234), ((2, -7), 4041)])
def _(a, k):
    r = k % 4
    x, y = a
    e = {1: (f"-({y})", f"{x}"), 2: (f"-({x})", f"-({y})"), 3: (f"{y}", f"-({x})")}[r]
    A1 = rot(a, 90 * r)
    names = {0: ("Энэ нь анхны цэг. Дөрвөн эргэлт тутамд л цэг анхны байрандаа ирнэ.", "That is the starting point. The point is back there only after every fourth turn."), 1: ("Энэ нь нэг эргэлтийн дараах цэг.", "That is the point after one turn."), 2: ("Энэ нь хоёр эргэлтийн дараах цэг.", "That is the point after two turns."), 3: ("Энэ нь гурван эргэлтийн дараах цэг.", "That is the point after three turns.")}
    return P(f"$A{pt(*a)}$ цэгийг координатын эхийг тойруулан цагийн зүүний эсрэг $90^\\circ$-аар ${k}$ удаа дараалан эргүүлэв. Эцсийн цэгийн координатыг олоорой.", f"The point $A{pt(*a)}$ is rotated $90^\\circ$ counterclockwise about the origin ${k}$ times in a row. Find the coordinates of the final point.",
             p(A1), [(p(rot(a, 90 * j)), "arith", names[j]) for j in (3, 1, 2, 0) if j != r],
             (f"$4$ эргэлт цэгийг байранд нь буцаана. ${k} = 4 \\cdot {k // 4} + {r}$ тул нийт ${90*r}^\\circ$ эргүүлсэнтэй адил: {p(A1)}.", f"Every $4$ turns bring the point back. ${k} = 4 \\cdot {k // 4} + {r}$, so the result is the same as a turn of ${90*r}^\\circ$: {p(A1)}."),
             ("Хэдэн эргэлтийн дараа цэг анхны байрандаа ирэх вэ?", "After how many turns is the point back where it started?"), [f"Eq(Mod({k}, 4), {r})", *pc(*e, A1)])


@C.kind("figure", 3, [((1, 2), (4, 3), 90), ((-2, 1), (1, -1), 270), ((2, -1), (-1, -3), 90)])
def _(c, a, g):
    r = rot(a, g, c)
    u = (a[0] - c[0], a[1] - c[1])
    w = (r[0] - c[0], r[1] - c[1])
    dr = ("цагийн зүүний эсрэг", "counterclockwise") if g == 90 else ("цагийн зүүний дагуу", "clockwise")
    e = (f"{c[0]}-(({a[1]})-({c[1]}))", f"{c[1]}+(({a[0]})-({c[0]}))") if g == 90 else (f"{c[0]}+(({a[1]})-({c[1]}))", f"{c[1]}-(({a[0]})-({c[0]}))")
    fits([a, c, r])
    return P(f"Зурагт өгсөн $A$ цэгийг $P$ цэгийг тойруулан {dr[0]} $90^\\circ$-аар эргүүлэв. Гарсан цэгийн координатыг олоорой.", f"The point $A$ in the figure is rotated $90^\\circ$ {dr[1]} about the point $P$. Find the coordinates of its image.",
             p(r), [(p(rot(a, g)), "origin"), (p(w), "vector-only"), (p(rot(a, -g, c)), "other-turn")],
             (f"$P$-ээс $A$ хүртэлх шилжилт {v_(*u)}. {dr[0].capitalize()} $90^\\circ$ эргэхэд {v_(*w)} болно. $P{pt(*c)}$ дээр нэмбэл {p(r)}.", f"The step from $P$ to $A$ is {v_(*u)}. Turned $90^\\circ$ {dr[1]} it becomes {v_(*w)}. Added to $P{pt(*c)}$ it gives {p(r)}."),
             ("$P$-ээс $A$ хүртэл хэвтээ, босоо чиглэлд хэдэн нэгж вэ? Тэр шилжилтийг эргүүлээрэй.", "How many units across and up is it from $P$ to $A$? Turn that step."), pc(*e, r), fig=plane(points=[(*c, "P"), (*a, "A")]))


@C.kind("figure", 2, [([(-4, 0), (-1, 1), (-3, 4)], (1, -1)), ([(1, 1), (4, 2), (2, 5)], (-1, 0)), ([(0, 2), (3, 3), (1, 6)], (-1, 1))])
def _(t, c):
    u = [rot(q, 180, c) for q in t]
    (x, y), (X, Y) = t[0], u[0]
    h = ((X - x) // 2, (Y - y) // 2)
    return P("Зурагт $ABC$ гурвалжныг нэг цэгийг тойруулан $180^\\circ$-аар эргүүлж, будсан $A'B'C'$ гурвалжныг гаргажээ. Эргэлтийн төвийн координатыг олоорой.", "In the figure triangle $ABC$ was rotated $180^\\circ$ about a point to give the shaded triangle $A'B'C'$. Find the coordinates of the centre of the rotation.",
             p(c), [(p(2 * c[0], 2 * c[1]), "no-half"), (p(h), "arith", ("Координатуудыг хасаад хоёрт хуваажээ. Дунд цэгийг олохдоо нэмээд хоёрт хуваана.", "The coordinates were subtracted and halved. For the middle, add them and halve.")), (p(0, 0), "origin", ("Координатын эх $AA'$ хэрчмийн дунд цэг биш.", "The origin is not the middle of the segment $AA'$.")), (p(c[1], c[0]), "swapped")],
             (f"$180^\\circ$ эргэхэд төв нь $AA'$ хэрчмийн дунд цэг. $A{pt(x, y)}$, $A'{pt(X, Y)}$ тул төв нь {p(c)}.", f"In a turn of $180^\\circ$ the centre is the middle of the segment $AA'$. $A{pt(x, y)}$ and $A'{pt(X, Y)}$, so the centre is {p(c)}."),
             ("$AA'$, $BB'$, $CC'$ хэрчмүүд нэг цэгт огтлолцоно.", "The segments $AA'$, $BB'$ and $CC'$ all meet in one point."), pc(f"({x}+({X}))/Integer(2)", f"({y}+({Y}))/Integer(2)", c), fig=two(t, u))


@C.kind("reverse", 2, [((3, 1),), ((-2, 5),), ((4, -3),)])
def _(a):
    x, y = a
    L = lambda *q: "$" + ",\\ ".join(pt(*r) for r in q) + "$"
    r = [rot(a, k) for k in (90, 180, 270)]
    return P(f"Квадратын төв нь координатын эх, нэг орой нь {p(a)} цэг. Үлдсэн гурван оройн координатыг бичээрэй.", f"The centre of a square is the origin, and one of its corners is {p(a)}. Write the coordinates of the other three corners.",
             L(*r), [(L((-x, y), (-x, -y), (x, -y)), "sign", ("Эдгээр нь тэгш өнцөгтийн оройнууд боловч талууд нь тэнцүү биш.", "These are corners of a rectangle, but its sides are not equal.")), (L((y, x), (-x, -y), (-y, -x)), "swapped", ("Эдгээр нь тэгш өнцөгтийн оройнууд боловч талууд нь тэнцүү биш.", "These are corners of a rectangle, but its sides are not equal.")), (L((-y, x), (-x, -y), (y, x)), "sign", ("Сүүлчийн цэгийн тэмдэг буруу. Энэ орой координатын эхийн хувьд {0} цэгтэй тэгш хэмтэй байх ёстой.".replace("{0}", p(-y, x)), f"The last point has a wrong sign. It must be opposite {p(-y, x)} across the origin."))],
             (f"Квадратын оройнууд төвөө тойрч $90^\\circ$ тутамд байрлана. $(x,\\ y) \\to (-y,\\ x)$ дүрмийг гурван удаа хэрэглэнэ: {L(*r)}.", f"The corners of a square come every $90^\\circ$ round its centre. Use the rule $(x,\\ y) \\to (-y,\\ x)$ three times: {L(*r)}."),
             ("Квадратыг төвийг нь тойруулан $90^\\circ$ эргүүлэхэд юу болох вэ?", "What happens when a square is turned $90^\\circ$ about its centre?"), [f"Eq(({x})*({r[0][0]})+({y})*({r[0][1]}), 0)", f"Eq(({x})**2+({y})**2, ({r[0][0]})**2+({r[0][1]})**2)", f"Eq({r[1][0]}+({x}), 0)", f"Eq({r[2][0]}+({r[0][0]}), 0)", f"Eq({r[2][1]}+({r[0][1]}), 0)"])


@C.kind("multi-step", 3, [(70, 35, 6), (65, 40, 6), (58, 38, 6)])
def _(b, c, s):
    g = 180 - 2 * b
    bc = s * math.sin(math.radians(180 - b - c)) / math.sin(math.radians(c))
    ac = s * math.sin(math.radians(b)) / math.sin(math.radians(c))
    B1, C1, A1 = (0, 0), (bc, 0), pol(s, b)
    tc = math.degrees(math.atan2(C1[1] - A1[1], C1[0] - A1[0]))
    tb = 180 + b
    D1, E1 = pol(s, tb + g, A1), pol(ac, tc + g, A1)
    ok(D1[1], 0)
    assert 0 < D1[0] < bc
    f = geo_fig({"A": A1, "B": B1, "C": C1, "D": D1, "E": E1}, [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("A", "D", color="accent"), seg("D", "E", color="accent"), seg("E", "A", color="accent"), ang("B", "A", "C", f"{b}°")], show="ABCDE", height=210)
    for q in f["geo"]["points"]:
        q["label"] = {"D": "B′", "E": "C′"}.get(q["id"], q["id"])
    return P(f"$ABC$ гурвалжныг $A$ оройг тойруулан эргүүлэхэд $B'$ орой $BC$ тал дээр буув. $\\angle ABC = {b}^\\circ$ бол гурвалжныг хэдэн градус эргүүлсэн бэ?", f"Triangle $ABC$ is rotated about the vertex $A$ until $B'$ lands on the side $BC$. $\\angle ABC = {b}^\\circ$. Through how many degrees was the triangle turned?",
             d(g), [(d(b), "arith", ("$ABB'$ гурвалжны суурийн өнцгийг бичжээ. Эргүүлсэн өнцөг нь $A$ оройд байна.", "That is a base angle of triangle $ABB'$. The angle of rotation is at $A$.")), (d(180 - b), "arith", ("Суурийн хоёр өнцгийг хоёуланг нь хасах ёстой.", "Both base angles have to be subtracted.")), (d(90 - b), "halved")],
             (f"$AB = AB'$ тул $ABB'$ адил хажуут гурвалжин, $\\angle AB'B = {b}^\\circ$. Эргүүлсэн өнцөг $\\angle BAB' = 180^\\circ - 2 \\cdot {b}^\\circ = {g}^\\circ$.", f"$AB = AB'$, so triangle $ABB'$ is isosceles and $\\angle AB'B = {b}^\\circ$. The angle of rotation is $\\angle BAB' = 180^\\circ - 2 \\cdot {b}^\\circ = {g}^\\circ$."),
             ("Эргүүлэхэд $AB$ хэрчмийн урт өөрчлөгдөхгүй. $ABB'$ ямар гурвалжин бэ?", "Rotation does not change the length of $AB$. What kind of triangle is $ABB'$?"), [f"Eq({g}+2*{b}, 180)"], fig=f)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дүрсийн тэгш хэм", "Symmetry of figures"),
         ("Дүрсийг өөр дээр нь буулгадаг тэгш хэм ба эргүүлэлтийг олно.", "Find the reflections and rotations that carry a figure onto itself."),
         ("Тэгш хэмийн тэнхлэг, эргэлтийн тэгш хэм, тэгш хэмийн төвийг олж хэрэглэх.", "Find and use lines of symmetry, rotational symmetry and a centre of symmetry."),
         ("Тэнхлэгээр нугалахад давхцах уу? $360^\\circ$-аас бага эргүүлэхэд давхцах уу? Энэ хоёрыг тус тусад нь шалгана.", "Does it match when folded along the line? Does it match after a turn of less than $360^\\circ$? Check the two separately."))


@D.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    q, a = [([(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)], 4),
            ([(0, 0), (1, 0), (1, 1), (3, 1), (3, 0), (4, 0), (4, 3), (3, 3), (3, 2), (1, 2), (1, 3), (0, 3)], 2),
            ([(0, 0), (3, 0), (3, 1), (5, 1), (5, 2), (2, 2), (2, 1), (0, 1)], 0)][i]
    X, Y = max(x for x, _ in q), max(y for _, y in q)
    same = lambda f: {f(*v) for v in q} == set(q)
    hits = [same(lambda x, y: (X - x, y)), same(lambda x, y: (x, Y - y))] + ([same(lambda x, y: (y, x)), same(lambda x, y: (X - y, Y - x))] if X == Y else [])
    assert sum(hits) == a
    wrong = [[(2, ("Босоо, хэвтээ тэнхлэгээс гадна диагональ тэнхлэгүүд бий.", "Besides the upright and level lines there are slanted ones.")), (8, ("Нэг шулууныг хоёр удаа тоолжээ.", "Each line was counted twice.")), (1, ("Нэгээс олон тэнхлэг бий.", "There is more than one line."))],
             [(4, ("Диагональ шулуунаар нугалбал давхцахгүй.", "Folding along a slanted line does not match.")), (1, ("Босоо ба хэвтээ шулууны нэгийг нь орхижээ.", "Either the upright or the level line was missed.")), (0, ("Дүрсийг дундуур нь босоогоор нугалж төсөөлөөрэй.", "Imagine folding the figure down the middle."))],
             [(2, ("Хагас эргэлтээр давхцдаг ч нугалахад давхцахгүй.", "It matches after a half-turn, but not after folding.")), (1, ("Дүрсийг $180^\\circ$ эргүүлэхэд давхцана. Энэ нь тэгш хэмийн тэнхлэг биш.", "The figure matches after a turn of $180^\\circ$. That is not a line of symmetry.")), (4, "count")]][i]
    why = [("Босоо, хэвтээ, хоёр диагональ шулуун, нийт $4$ тэнхлэг.", "One upright, one level and two slanted lines, $4$ in all."), ("Босоо ба хэвтээ шулуунаар нугалахад давхцана. Диагональ шулуунаар давхцахгүй. Нийт $2$.", "It matches when folded along the upright or the level middle line, but not along a slanted line: $2$ in all."),
           ("Ямар ч шулуунаар нугалахад давхцахгүй. Дүрс зөвхөн $180^\\circ$ эргүүлэхэд давхцана. Тэнхлэгийн тоо $0$.", "No fold makes it match. The figure matches only after a turn of $180^\\circ$. The number of lines is $0$.")][i]
    return P("Зурагт өгсөн дүрс хэдэн тэгш хэмийн тэнхлэгтэй вэ?", "How many lines of symmetry does the figure have?",
             n(a), [(n(w[0]), "count", *([w[1]] if isinstance(w[1], tuple) else [])) for w in wrong], why, ("Босоо, хэвтээ, диагональ шулуунаар нугалж төсөөлөөрэй.", "Imagine folding along upright, level and slanted lines."), [f"Eq({'+'.join(str(int(h)) for h in hits)}, {a})"], fig=plane(x=(-1, X + 1), y=(-1, Y + 1), bare=True, paths=[loop(q)], regions=[q]))


@D.kind("figure", 1, [(5,), (8,), (9,)])
def _(k):
    t = Q(360, k)
    pts, obj = {"O": (0, 0)}, []
    for i in range(k):
        a = 90 + 360 * i / k
        pts[f"a{i}"], pts[f"b{i}"] = pol(3, a), pol(1.5, a - 280 / k)
        obj.append(polygon("O", f"a{i}", f"b{i}", fill=True, color="accent"))
    return P(f"Салхин тээрмийн ${k}$ ижил далавч төвөө тойрч жигд байрласан. Дүрсийг төвийг нь тойруулан хамгийн багадаа хэдэн градус эргүүлэхэд өөртэйгөө давхцах вэ?", f"A pinwheel has ${k}$ identical blades spaced evenly round its centre. What is the smallest angle, in degrees, through which it can be turned about the centre to fit onto itself?",
             d(t), [(d(t / 2), "halved", ("Ингэж эргүүлбэл далавч бүр хоёр далавчны завсарт очно.", "Then each blade would land between two blades.")), (d(k), "arith", ("Энэ нь далавчны тоо, өнцөг биш.", "That is the number of blades, not an angle.")), (d(2 * t), "arith", ("Ингэж эргүүлэхэд давхцах боловч үүнээс бага өнцөг бий.", "It does fit after this turn, but a smaller angle works too."))],
             (f"${k}$ далавч $360^\\circ$-ыг тэнцүү хуваана: $360^\\circ \\div {k} = {rat(t)}^\\circ$.", f"The ${k}$ blades divide $360^\\circ$ equally: $360^\\circ \\div {k} = {rat(t)}^\\circ$."),
             ("Нэг далавч дараагийнхынхаа байранд очиход хангалттай.", "It is enough for one blade to reach the place of the next."), [f"Eq({k}*{S(t)}, 360)"], fig=geo_fig(pts, obj, height=150))


@D.kind("figure", 2, [("v", [(0, 5), (1, 5), (1, 4), (4, 4), (2, 3), (3, 3), (2, 1), (0, 0), (5, 0)]), ("h", [(0, 5), (0, 0), (1, 4), (2, 4), (2, 1), (4, 3), (5, 2), (3, 0)]), ("p", [(0, 5), (5, 0), (1, 5), (2, 3), (3, 2), (4, 4), (1, 3), (5, 3), (2, 0)])])
def _(c, cells):
    f = {"v": lambda i, j: (5 - i, j), "h": lambda i, j: (i, 5 - j), "p": lambda i, j: (5 - i, 5 - j)}[c]
    s = set(cells)
    miss = [q for q in cells if f(*q) not in s]
    k = len(miss)
    fixed = len(cells) - k
    what = ("тасархай шулууны хувьд тэгш хэмтэй", "symmetric about the dashed line") if c != "p" else ("$O$ цэгийг тойруулан $180^\\circ$ эргүүлэхэд өөртэйгөө давхцдаг", "fit onto itself after a turn of $180^\\circ$ about the point $O$")
    kw = dict(verticals=[dict(x=3, dashed=True)]) if c == "v" else dict(lines=[(0, 3, None, True)]) if c == "h" else dict(points=[(3, 3, "O")])
    return P(f"Зурагт ${len(cells)}$ нүд будсан байна. Дүрсийг {what[0]} болгохын тулд хамгийн багадаа хэдэн нүд нэмж будах вэ?", f"In the figure ${len(cells)}$ squares are shaded. What is the smallest number of squares that must also be shaded to make the figure {what[1]}?",
             n(k), [(n(len(cells) + k), "count", ("Энэ нь эцэст нь будсан байх бүх нүдний тоо.", "That is the total number of shaded squares at the end.")), (n(len(cells)), "count", ("Зарим нүдний хос нь аль хэдийн будагдсан байна.", "Some squares already have a shaded partner.")), (n(fixed), "count", ("Энэ нь хос нь будагдсан нүднүүдийн тоо.", "That is the number of squares whose partner is already shaded.")), (n(k + 1), "count")],
             (f"${len(cells)}$ нүднээс ${fixed}$ нь хостойгоо будагдсан. Үлдсэн ${len(cells)} - {fixed} = {k}$ нүд бүрийн хосыг будна.", f"Of the ${len(cells)}$ squares, ${fixed}$ already have their partner shaded. For the other ${len(cells)} - {fixed} = {k}$ squares the partner must be shaded."),
             ("Будсан нүд бүр хувиргалтаар хаана очихыг шалгаарай.", "For every shaded square check where its image goes."), [f"Eq({len(cells)}-{fixed}, {k})"], fig=plane(x=(0, 6), y=(0, 6), bare=True, regions=[[(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)] for i, j in cells], **kw))


@D.kind("multi-step", 3, [(40, 60), (72, 90), (45, 30)])
def _(a, b):
    u, v = 360 // math.gcd(a, 360), 360 // math.gcd(b, 360)
    k = math.lcm(u, v)
    return P(f"Зөв $n$ өнцөгтийг төвийг нь тойруулан ${a}^\\circ$ эргүүлэхэд ч, ${b}^\\circ$ эргүүлэхэд ч өөртэйгөө давхцдаг. $n$-ийн хамгийн бага утгыг олоорой.", f"A regular polygon with $n$ sides fits onto itself after a turn of ${a}^\\circ$ about its centre, and also after a turn of ${b}^\\circ$. Find the smallest possible value of $n$.",
             n(k), [(n(u), "arith", (f"Энэ олон өнцөгт ${b}^\\circ$ эргүүлэхэд давхцахгүй.", f"This polygon does not fit onto itself after a turn of ${b}^\\circ$.")), (n(v), "arith", (f"Энэ олон өнцөгт ${a}^\\circ$ эргүүлэхэд давхцахгүй.", f"This polygon does not fit onto itself after a turn of ${a}^\\circ$.")), (n(2 * k), "arith", ("Энэ тоо тохирох боловч үүнээс бага нь бий.", "This number works, but there is a smaller one.")), (n(u + v), "added", ("Хоёр тоог нэмжээ. Хоёуланд нь хуваагддаг тоо хэрэгтэй.", "The two numbers were added. A number divisible by both is needed."))],
             (f"Зөв $n$ өнцөгт $\\frac{{360^\\circ}}{{n}}$ эргэх бүрд өөртэйгөө давхцана. ${a}^\\circ$ эргүүлэхэд давхцахын тулд $n$ нь ${u}$-д, ${b}^\\circ$ эргүүлэхэд давхцахын тулд ${v}$-д хуваагдах ёстой. Хамгийн бага нь ${k}$.".replace(f"${u}$-д", W(u, "dat")).replace(f"${v}$-д", W(v, "dat")), f"A regular polygon with $n$ sides fits every $\\frac{{360^\\circ}}{{n}}$. For ${a}^\\circ$ the number $n$ must be divisible by ${u}$, and for ${b}^\\circ$ by ${v}$. The smallest such number is ${k}$."),
             ("Өнцөг бүрийг $\\frac{360^\\circ}{n}$-д хуваахад бүхэл тоо гарах ёстой.", "Each angle must be a whole number of steps of $\\frac{360^\\circ}{n}$."), [f"Eq(ilcm(denom(Rational({a},360)), denom(Rational({b},360))), {k})"])


@D.kind("figure", 2, [((-4, -2), (1, -2), (0, 1)), ((-3, 4), (-3, -1), (1, 0)), ((5, 3), (-1, 3), (1, -1))])
def _(a, b, m):
    c, e = rot(a, 180, m), rot(b, 180, m)
    fits([a, b, c, e])
    s = abs(a[0] - b[0]) + abs(a[1] - b[1])
    h = abs(m[1] - a[1]) if a[1] == b[1] else abs(m[0] - a[0])
    L = f"$C{pt(*c)}$, $D{pt(*e)}$"
    return P("$ABCD$ дөрвөн өнцөгт $M$ цэгийн хувьд тэгш хэмтэй, өөрөөр хэлбэл $M$-ийг тойруулан $180^\\circ$ эргүүлэхэд өөртэйгөө давхцана. Зурагт $AB$ тал ба $M$ цэгийг өгөв. $ABCD$-ийн талбайг олоорой.", "The quadrilateral $ABCD$ is symmetric about the point $M$: a turn of $180^\\circ$ about $M$ carries it onto itself. The figure shows the side $AB$ and the point $M$. Find the area of $ABCD$.",
             n(2 * s * h), [(n(s * h), "halved"), (n(Q(s * h, 2)), "arith", ("Энэ нь $ABM$ гурвалжны талбай.", "That is the area of triangle $ABM$.")), (n(s * s), "arith", ("$AB$ талын квадратыг олжээ. $ABCD$ нь квадрат биш.", "That is the square of the side $AB$. $ABCD$ is not a square.")), (n(s * h * 4), "arith", ("$M$-ээс $AB$ хүртэлх зайг дөрөв авчээ. Хоёр дахин авах ёстой.", "The distance from $M$ to $AB$ was used four times. It should be doubled."))],
             (f"$A$, $B$-г $M$-ийг тойруулан $180^\\circ$ эргүүлбэл {L}. $ABCD$ нь параллелограмм, $AB = {s}$, өндөр нь $2 \\cdot {h} = {2*h}$. Талбай нь ${s} \\cdot {2*h} = {2*s*h}$.", f"Turning $A$ and $B$ through $180^\\circ$ about $M$ gives {L}. $ABCD$ is a parallelogram with $AB = {s}$ and height $2 \\cdot {h} = {2*h}$. The area is ${s} \\cdot {2*h} = {2*s*h}$."),
             ("Эхлээд $C$, $D$ цэгийг олоорой.", "First find the points $C$ and $D$."), [f"Eq(Abs((({b[0]})-({a[0]}))*(2*({m[1]})-2*({a[1]})) - (({b[1]})-({a[1]}))*(2*({m[0]})-2*({a[0]}))), {2*s*h})"], fig=plane(paths=[[a, b]], points=[(*a, "A"), (*b, "B"), (*m, "M")]))


@D.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    let, q, a, wr, why = [
        ("A, H, N, S, T, Z", ("тэгш хэмийн тэнхлэггүй, харин $180^\\circ$ эргүүлэхэд өөртэйгөө давхцдаг", "have no line of symmetry but fit onto themselves after a turn of $180^\\circ$"), "N, S, Z",
         [("H, N, S, Z", ("H үсэг $180^\\circ$ эргүүлэхэд давхцдаг ч тэгш хэмийн тэнхлэгтэй.", "H does match after a turn of $180^\\circ$, but it has lines of symmetry.")), ("N, Z", ("S үсгийг $180^\\circ$ эргүүлээд үзээрэй.", "Turn the letter S through $180^\\circ$ and look.")), ("A, H, T", ("Эдгээр үсэг бүгд тэгш хэмийн тэнхлэгтэй.", "All of these letters have a line of symmetry."))],
         ("A, H, T үсэг тэгш хэмийн тэнхлэгтэй. N, S, Z үсгийг нугалахад давхцахгүй, $180^\\circ$ эргүүлэхэд давхцана.", "A, H and T have a line of symmetry. N, S and Z do not match when folded, but they match after a turn of $180^\\circ$.")),
        ("A, C, H, M, T, X", ("зөвхөн ганц, босоо тэгш хэмийн тэнхлэгтэй", "have exactly one line of symmetry, a vertical one"), "A, M, T",
         [("A, H, M, T, X", ("H, X үсэг бас хэвтээ тэнхлэгтэй. Зөвхөн ганц тэнхлэгтэй үсэг хэрэгтэй.", "H and X have a horizontal line as well. The letters must have just one line.")), ("A, M", ("T үсгийг дундуур нь босоогоор нугалж үзээрэй.", "Fold the letter T down the middle and look.")), ("C, H, X", ("Эдгээр үсэг бүгд хэвтээ тэнхлэгтэй.", "All of these letters have a horizontal line."))],
         ("A, M, T үсэг зөвхөн босоо тэнхлэгтэй. C зөвхөн хэвтээ, H ба X хоёулантай нь.", "A, M and T have only a vertical line. C has only a horizontal one, and H and X have both.")),
        ("C, D, E, H, T, Z", ("зөвхөн ганц, хэвтээ тэгш хэмийн тэнхлэгтэй", "have exactly one line of symmetry, a horizontal one"), "C, D, E",
         [("C, D, E, H", ("H үсэг бас босоо тэнхлэгтэй.", "H has a vertical line as well.")), ("C, E", ("D үсгийг дундуур нь хэвтээгээр нугалж үзээрэй.", "Fold the letter D across the middle and look.")), ("H, T", ("Эдгээр үсэг босоо тэнхлэгтэй.", "These letters have a vertical line."))],
         ("C, D, E үсэг зөвхөн хэвтээ тэнхлэгтэй. T босоо, H хоёр тэнхлэгтэй, Z тэнхлэггүй.", "C, D and E have only a horizontal line. T has a vertical one, H has both and Z has none."))][i]
    return P(f"{let} гэсэн хэвлэмэл том үсгүүдээс {q[0]} бүх үсгийг бичээрэй.", f"Look at the printed capital letters {let}. Write all the letters that {q[1]}.",
             a, [(w[0], "count", w[1]) for w in wr], why, ("Үсэг бүрийг босоо, хэвтээ тэнхлэгээр нугалж, мөн $180^\\circ$ эргүүлж төсөөлөөрэй.", "Imagine folding each letter down the middle and across the middle, and turning it through $180^\\circ$."), None)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Гомотет координатын хавтгайд", "Dilations in the coordinate plane"),
         ("Гомотет төвөөс тоолсон шилжилт бүрийг $k$-гаар үржүүлнэ.", "A dilation multiplies every step counted from its centre by $k$."),
         ("Гомотетийн коэффициент, төвийг олж, цэг, шулуун, талбайд хэрэглэх.", "Find the scale factor and the centre of a dilation and use them for points, lines and areas."),
         ("Төв координатын эх бол координат хоёрыг $k$-гаар үржүүлнэ. Өөр төвтэй бол төвөөс нь тоолно.", "When the centre is the origin, multiply both coordinates by $k$. Otherwise count from the centre."))


@E.kind("figure", 1, [([(-2, 2), (3, 2), (-2, 3)], Q(2)), ([(3, -6), (6, -3), (3, 6)], Q(1, 3)), ([(-4, -4), (4, -2), (-2, 4)], Q(3, 2))])
def _(t, k):
    u = [(k * x, k * y) for x, y in t]
    a, b = t[1], u[1]
    return P("Зурагт координатын эх дээр төвтэй гомотет $ABC$ гурвалжныг будсан $A'B'C'$ гурвалжинд буулгажээ. Гомотетийн коэффициентийг олоорой.", "In the figure a dilation with centre at the origin takes triangle $ABC$ to the shaded triangle $A'B'C'$. Find the scale factor.",
             n(k), [(n(1 / k), "inverted"), (n(k * k), "arith", ("Энэ нь талбайн харьцаа.", "That is the ratio of the areas.")), (n(k + 1), "arith", ("$OB'$-ийг биш, $OB$ ба $OB'$-ийн нийлбэрийг $OB$-д харьцуулжээ.", "The sum of $OB$ and $OB'$, not $OB'$, was compared with $OB$."))],
             (f"$B{pt(*a)}$, $B'{pt(*b)}$. $k = {rat(b[0])} : {f'({a[0]})' if a[0] < 0 else a[0]} = {rat(k)}$.",) * 2, ("Харгалзах хоёр оройн, жишээ нь $B$ ба $B'$-ийн координатыг харьцуулаарай.", "Compare the coordinates of two matching corners, for example $B$ and $B'$."), [f"Eq({pr(b[0])}/({a[0]}), {S(k)})", f"Eq({pr(b[1])}/({a[1]}), {S(k)})"], fig=two(t, u))


@E.kind("multi-step", 2, [(12, 27, (4, 6)), (45, 5, (6, -9)), (8, 50, (-4, 2))])
def _(s, s1, b):
    r = Q(s1, s)
    k = sp.sqrt(r)
    m = lambda f: p(f * b[0], f * b[1])
    return P(f"Координатын эх дээр төвтэй, $k > 0$ коэффициенттэй гомотет ${s}$ квадрат нэгж талбайтай гурвалжныг ${s1}$ квадрат нэгж талбайтай гурвалжинд буулгав. Гурвалжны $B{pt(*b)}$ орой $B'$ цэгт очно. $B'$ цэгийн координатыг олоорой.", f"A dilation with centre at the origin and scale factor $k > 0$ takes a triangle of area ${s}$ square units to a triangle of area ${s1}$ square units. The vertex $B{pt(*b)}$ of the triangle goes to $B'$. Find the coordinates of $B'$.",
             m(k), [(m(r), "area-for-length"), (m(1 / k), "inverted"), (p(b[0] + k, b[1] + k), "added")],
             (f"$k^2 = \\frac{{{s1}}}{{{s}}} = {rat(r)}$, $k = {rat(k)}$. $B'$ нь {m(k)}.", f"$k^2 = \\frac{{{s1}}}{{{s}}} = {rat(r)}$, so $k = {rat(k)}$. $B'$ is {m(k)}."),
             ("Талбай $k^2$ дахин өөрчлөгдөнө. Эхлээд $k$-г олоорой.", "An area is multiplied by $k^2$. Find $k$ first."), [f"Eq({S(k)}**2, Rational({s1},{s}))", *pc(f"{S(k)}*({b[0]})", f"{S(k)}*({b[1]})", (k * b[0], k * b[1]))])


@E.kind("figure", 2, [((1, -2), (-1, 1), Q(2)), ((-1, 2), (5, -1), Q(1, 3)), ((-3, -1), (1, 1), Q(3, 2))])
def _(c, a, k):
    u = (a[0] - c[0], a[1] - c[1])
    w = (k * u[0], k * u[1])
    r = (c[0] + w[0], c[1] + w[1])
    fits([c, a, r])
    return P(f"Зурагт өгсөн $A$ цэгийг $P$ төвтэй, ${rat(k)}$ коэффициенттэй гомотетээр хувиргав. Гарсан цэгийн координатыг олоорой.", f"The point $A$ in the figure is dilated from the centre $P$ with scale factor ${rat(k)}$. Find the coordinates of its image.",
             p(r), [(p(k * a[0], k * a[1]), "origin"), (p(w), "vector-only"), (p(a[0] + w[0], a[1] + w[1]), "arith", ("Үржүүлсэн шилжилтийг $A$ дээр нэмжээ. $P$ дээр нэмэх ёстой.", "The multiplied step was added to $A$. It has to be added to $P$."))],
             (f"$P$-ээс $A$ хүртэлх шилжилт {v_(*u)}. ${rat(k)}$-ээр үржүүлбэл {v_(*w)}. $P{pt(*c)}$ дээр нэмбэл {p(r)}.".replace(f"${rat(k)}$-ээр үржүүлбэл", f"${rat(k)}$ дахин авбал"), f"The step from $P$ to $A$ is {v_(*u)}. Multiplied by ${rat(k)}$ it is {v_(*w)}. Added to $P{pt(*c)}$ it gives {p(r)}."),
             ("$P$-ээс $A$ хүртэлх шилжилтийг коэффициентээр үржүүлээрэй.", "Multiply the step from $P$ to $A$ by the scale factor."), pc(f"{c[0]}+{S(k)}*(({a[0]})-({c[0]}))", f"{c[1]}+{S(k)}*(({a[1]})-({c[1]}))", r), fig=plane(points=[(*c, "P"), (*a, "A")]))


@E.kind("figure", 3, [((-5, -3), (3, 0), (1, 3), Q(2)), ((5, 4), (-1, -1), (0, -3), Q(3)), ((0, -5), (-4, 8), (4, 6), Q(1, 2))])
def _(c, u, v, k):
    a, b = (c[0] + u[0], c[1] + u[1]), (c[0] + v[0], c[1] + v[1])
    a1, b1 = (int(c[0] + k * u[0]), int(c[1] + k * u[1])), (int(c[0] + k * v[0]), int(c[1] + k * v[1]))
    fits([a, b, a1, b1, c])
    assert (b1[0] - a1[0], b1[1] - a1[1]) == (k * (b[0] - a[0]), k * (b[1] - a[1]))
    m = (Q(a[0] + a1[0], 2), Q(a[1] + a1[1], 2))
    return P("Зурагт гомотет $AB$ хэрчмийг $A'B'$ хэрчимд буулгажээ. Гомотетийн төвийн координатыг олоорой.", "In the figure a dilation takes segment $AB$ to segment $A'B'$. Find the coordinates of the centre of the dilation.",
             p(c), [(p(m), "arith", ("Энэ нь $AA'$ хэрчмийн дунд цэг. Төв нь $AA'$ шулуун дээр ч, $BB'$ шулуун дээр ч орших ёстой.", "That is the middle of $AA'$. The centre lies on the line $AA'$ and also on the line $BB'$.")), (p(0, 0), "origin", ("$AA'$ ба $BB'$ шулуун координатын эхийг дайрахгүй.", "The lines $AA'$ and $BB'$ do not pass through the origin.")), (p(c[1], c[0]), "swapped")],
             (f"$AA'$ ба $BB'$ шулууныг үргэлжлүүлбэл {p(c)} цэгт огтлолцоно. Энэ цэгээс $A$ хүртэлх шилжилт {v_(*u)}, $A'$ хүртэлх нь {v_(k*u[0], k*u[1])}, $k = {rat(k)}$.", f"Extended, the lines $AA'$ and $BB'$ meet at {p(c)}. From there the step to $A$ is {v_(*u)} and the step to $A'$ is {v_(k*u[0], k*u[1])}, so $k = {rat(k)}$."),
             ("Төв, анхны цэг, гарсан цэг гурав нэг шулуун дээр оршино.", "The centre, a point and its image lie on one line."), [f"Eq((({a1[0]})-({c[0]})), {S(k)}*(({a[0]})-({c[0]})))", f"Eq((({a1[1]})-({c[1]})), {S(k)}*(({a[1]})-({c[1]})))", f"Eq((({b1[0]})-({c[0]})), {S(k)}*(({b[0]})-({c[0]})))", f"Eq((({b1[1]})-({c[1]})), {S(k)}*(({b[1]})-({c[1]})))"],
             fig=plane(paths=[[a, b], [a1, b1]], points=[(*a, "A"), (*b, "B"), (*a1, "A′"), (*b1, "B′")]))


@E.kind("reverse", 2, [(Q(3), 64), (Q(2), 45), (Q(5, 2), 42)])
def _(k, r):
    s = Q(r) / (k * k - 1)
    base = [(-1.4, -0.8), (1.2, -1.1), (1.7, 0.5), (0.1, 1.4), (-1.3, 0.7)]
    g = 1 if k > 2 else 1.3
    pts = {"O": (0, 0), **{f"a{i}": (g * x, g * y) for i, (x, y) in enumerate(base)}, **{f"b{i}": (g * float(k) * x, g * float(k) * y) for i, (x, y) in enumerate(base)}}
    A_, B_ = [f"a{i}" for i in range(5)], [f"b{i}" for i in range(5)]
    return P(f"Таван өнцөгтийг дотор нь орших $O$ цэгт төвтэй, ${rat(k)}$ коэффициенттэй гомотетээр хувиргав. Хоёр таван өнцөгтийн хоорондох будсан хэсгийн талбай ${r}$ см². Анхны таван өнцөгтийн талбай хэдэн см² вэ?", f"A pentagon is dilated from a point $O$ inside it with scale factor ${rat(k)}$. The shaded region between the two pentagons has area ${r}$ cm². What is the area of the original pentagon in cm²?",
             n(s), [(n(r / (k * k)), "arith", ("Будсан хэсэгт жижиг таван өнцөгт ороогүй. Том таван өнцөгтийн талбай нь будсан хэсгээс их.", "The shaded region does not include the small pentagon. The large pentagon is bigger than the shaded region.")), (n(r / (k - 1)), "area-for-length", ("Талбай $k$ дахин биш, $k^2$ дахин өөрчлөгдөнө.", "The area is multiplied by $k^2$, not by $k$.")), (n(r / k), "arith", ("Талбай $k^2$ дахин өөрчлөгдөнө, мөн будсан хэсэгт жижиг дүрс ороогүй.", "The area is multiplied by $k^2$, and the shaded region leaves out the small figure."))],
             (f"Анхны талбай $S$ бол том нь ${rat(k*k)}S$. Будсан хэсэг ${rat(k*k)}S - S = {rat(k*k-1)}S = {r}$, $S = {rat(s)}$.", f"If the original area is $S$, the large one is ${rat(k*k)}S$. The shaded region is ${rat(k*k)}S - S = {rat(k*k-1)}S = {r}$, so $S = {rat(s)}$."),
             ("Том таван өнцөгтийн талбайг анхныхаар илэрхийлээрэй.", "Write the area of the large pentagon in terms of the original."), [f"Eq({S(k)}**2*{S(s)}-{S(s)}, {r})"], fig=geo_fig(pts, [polygon(*B_, fill=True, color="accent"), polygon(*A_, fill="paper")], show=["O"], height=180))


@E.kind("multi-step", 3, [(2, 3, Q(2)), (-1, 4, Q(1, 2)), (3, -2, Q(3))])
def _(m, b, k):
    y = lambda a, c: f"$y = {lin(a, c)}$"
    return P(f"{y(m, b)} шулууныг координатын эх дээр төвтэй, ${rat(k)}$ коэффициенттэй гомотетээр хувиргав. Гарсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The line {y(m, b)} is dilated from the origin with scale factor ${rat(k)}$. Write the equation of its image in the form $y = mx + b$.",
             y(m, k * b), [(y(k * m, k * b), "arith", ("Гомотет шулууныг параллель шулуунд буулгадаг тул налалт өөрчлөгдөхгүй.", "A dilation takes a line to a parallel line, so the slope does not change.")), (y(k * m, b), "arith", ("Налалт хэвээр, харин $y$ тэнхлэгийг огтлох цэг өөрчлөгдөнө.", "The slope stays, and the $y$-intercept changes.")), (y(m, b + k), "added")],
             (f"Гомотет шулууныг өөртэй нь параллель шулуунд буулгана: налалт ${m}$. $(0,\\ {b})$ цэг {p(0, k*b)} цэгт очно. Иймд {y(m, k*b)}.", f"A dilation takes a line to a parallel line, so the slope is ${m}$. The point $(0,\\ {b})$ goes to {p(0, k*b)}. The image is {y(m, k*b)}."),
             ("Шулуун дээр хоёр цэг авч, тэднийг хувиргаж үзээрэй.", "Take two points on the line and dilate them."), [f"Eq({S(k)}*({m}*1+({b})), {m}*({S(k)}*1)+{S(k*b)})", f"Eq({S(k)}*({b}), {S(k*b)})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Дараалсан хувиргалт", "One transformation after another"),
          ("Эхний хувиргалтаар гарсан дүрс дээр дараагийнхыг хийнэ. Дараалал чухал.", "Do the second transformation to the result of the first. The order matters."),
          ("Дараалсан хувиргалтыг хийх, нэг хувиргалтаар солих, буцаах.", "Carry out several transformations, replace them by a single one and undo them."),
          ("Цэг бүрийн завсрын байрыг бичиж явна.", "Write down where the point is after every step."))


@G_.kind("direct", 1, [((2, -3), T_(4, 1), R_(90)), ((-1, 4), M_("y = x"), T_(-6, 3)), ((3, 5), D_(2), T_(-1, -7))])
def _(a, f, g):
    x, y = a
    b = f[0](a)
    c = g[0](b)
    e = {2: (f"-({y}+1)", f"{x}+4"), -1: (f"{y}-6", f"{x}+3"), 3: (f"2*{x}-1", f"2*{y}-7")}[x]
    return P(f"$A{pt(x, y)}$ цэгийг {f[1]}, дараа нь {g[2]}. Эцсийн цэгийн координатыг бичээрэй.", f"The point $A{pt(x, y)}$ is {f[3]}, and the image is then {g[3]}. Write the coordinates of the final point.",
             p(c), [(p(f[0](g[0](a))), "order"), (p(b), "first-only"), (p(g[0](a)), "second-only")],
             (f"$A{pt(x, y)}$, эхний хувиргалтын дараа {p(b)}, хоёр дахийн дараа {p(c)}.", f"$A{pt(x, y)}$, after the first transformation {p(b)}, after the second {p(c)}."),
             ("Эхний хувиргалтын дараах цэгийг бичээд дараагийнхыг хийгээрэй.", "Write the point after the first transformation, then do the second."), pc(*e, c))


@G_.kind("compare", 2, [((2, 1), M_("y"), T_(5, -2), 10, [5, 4, 0]), ((-3, 2), M_("x"), T_(3, 4), 8, [4, 6, 0]), ((1, 1), R_(180), T_(5, 12), 26, [13, 10, 0])])
def _(a, f, g, k, w):
    u, v = g[0](f[0](a)), f[0](g[0](a))
    ok(math.dist(u, v), k)
    fb = [("Энэ нь зөв хариуны хагас. Шилжилт хоёр хариунд эсрэг чиглэлд орж байна.", "That is half of it. The step enters the two results in opposite directions."), ("Зөвхөн нэг чиглэлийн шилжилтийг хоёр дахин авсан ч буруу чиглэлийг нь авчээ.", "One part of the step was doubled, but not the part that changes."), ("Дараалал солиход цэг өөрчлөгдөнө. Хоёр цэгийг тус тусад нь олоорой.", "The order changes the result. Find both points separately.")]
    if k == 26:
        fb[1] = ("Зөвхөн хэвтээ зөрүүг олжээ. Босоо зөрүү бас бий.", "That is only the horizontal difference. There is a vertical one too.")
    return P(f"$A{pt(*a)}$ цэгийг {f[1]}, дараа нь {g[2]}. Мөн $A$ цэгт эдгээр хоёр хувиргалтыг эсрэг дарааллаар хийв. Эцсийн хоёр цэгийн хоорондох зайг олоорой.", f"The point $A{pt(*a)}$ is {f[3]} and then {g[3]}. The same two transformations are also done to $A$ in the opposite order. Find the distance between the two final points.",
             n(k), [(n(x), "order", t) for x, t in zip(w, fb)],
             (f"Эхний дарааллаар {p(u)}, эсрэг дарааллаар {p(v)} цэг гарна. Хоорондох зай ${k}$.", f"The first order gives {p(u)} and the opposite order gives {p(v)}. The distance between them is ${k}$."),
             ("Хоёр дарааллаар тус тусад нь хувиргаарай.", "Work out both orders separately."), [f"Eq(sqrt((({u[0]})-({v[0]}))**2+(({u[1]})-({v[1]}))**2), {k})"])


@G_.kind("multi-step", 2, [(("y = x", "x"), "(y,\\ -x)", ["(-y,\\ x)", "(y,\\ x)", "(x,\\ -y)", "(-y,\\ -x)"]), ((90, "y"), "(y,\\ x)", ["(-y,\\ -x)", "(-y,\\ x)", "(-x,\\ y)", "(y,\\ -x)"]), (("y = -x", 90), "(x,\\ -y)", ["(-x,\\ y)", "(-y,\\ -x)", "(-y,\\ x)", "(-x,\\ -y)"])])
def _(o, a, w):
    f, g = [R_(q) if q == 90 else M_(q) for q in o]
    form = lambda q: "(" + ",\\ ".join({2: "x", -2: "-x", 7: "y", -7: "-y"}[t] for t in q) + ")"
    b = f[0]((2, 7))
    assert [form(g[0](b)), form(f[0](g[0]((2, 7)))), form(b), form(g[0]((2, 7)))] == [a, *w[:3]]
    c = g[0](b)
    mid = form(b)
    return P(f"$(x,\\ y)$ цэгийг {f[1]}, дараа нь {g[2]}. Эцсийн цэгийн координатыг $x$, $y$-ээр илэрхийлээрэй.", f"The point $(x,\\ y)$ is {f[3]}, and the image is then {g[3]}. Write the coordinates of the final point in terms of $x$ and $y$.",
             f"${a}$", [(f"${w[0]}$", "order"), (f"${w[1]}$", "first-only"), (f"${w[2]}$", "second-only")],
             (f"Эхний хувиргалт $(x,\\ y) \\to {mid}$. Хоёр дахийг үүн дээр хийвэл ${a}$.", f"The first transformation gives $(x,\\ y) \\to {mid}$. Doing the second to this gives ${a}$."),
             ("Эхний хувиргалтын дараах цэгийг $x$, $y$-ээр бичээрэй.", "Write the point after the first transformation in terms of $x$ and $y$."), [f"Eq(({b[0]})**2+({b[1]})**2, 2**2+7**2)", f"Eq(({c[0]})**2+({c[1]})**2, 2**2+7**2)"])


@G_.kind("figure", 2, [("x", 1, 4), ("x", 3, -2), ("y", -3, 2)])
def _(c, a, b):
    k = 2 * (b - a)
    V = (lambda t: v_(t, 0)) if c == "x" else (lambda t: v_(0, t))
    fig = plane(verticals=[dict(x=a, label="p"), dict(x=b, label="q")]) if c == "x" else plane(lines=[(0, a, "p"), (0, b, "q")])
    return P("Дүрсийг зурагт өгсөн $p$ шулууны хувьд, дараа нь $q$ шулууны хувьд тэгш хэмээр хувиргав. Энэ хоёр хувиргалтыг нэг параллель зөөлтөөр сольж болно. Зөөлтийн векторыг олоорой.", "A figure is reflected across the line $p$ in the picture, and then across the line $q$. The two reflections can be replaced by one translation. Find the vector of that translation.",
             V(k), [(V(b - a), "halved", ("Энэ нь $p$-ээс $q$ хүртэлх шилжилт. Дүрс үүнээс хоёр дахин хол явна.", "That is the step from $p$ to $q$. The figure moves twice as far.")), (V(-k), "order"), (V(2 * b), "arith", ("Зөвхөн $q$ шулууны байрыг хэрэглэжээ.", "Only the position of $q$ was used.")), (V(a + b), "arith")],
             (f"${c}$ координат эхлээд $2 \\cdot {f'({a})' if a < 0 else a} - {c}$, дараа нь $2 \\cdot {f'({b})' if b < 0 else b} - (2 \\cdot {f'({a})' if a < 0 else a} - {c}) = {c} {'+' if k > 0 else '-'} {abs(k)}$ болно. Вектор нь {V(k)}.", f"The ${c}$-coordinate first becomes $2 \\cdot {f'({a})' if a < 0 else a} - {c}$ and then $2 \\cdot {f'({b})' if b < 0 else b} - (2 \\cdot {f'({a})' if a < 0 else a} - {c}) = {c} {'+' if k > 0 else '-'} {abs(k)}$. The vector is {V(k)}."),
             ("Нэг цэг аваад хоёр удаа хувиргаж үзээрэй.", "Take one point and reflect it twice."), [f"Eq(2*({b})-(2*({a})-7)-7, {k})"], fig=fig)


@G_.kind("figure", 2, [([(1, 1), (4, 2), (2, 5)], "y", (-1, -6)), ([(-5, -1), (-2, -2), (-3, -5)], "x", (7, -1)), ([(1, -1), (4, -2), (2, -5)], 180, (-2, -1))])
def _(t, o, v):
    f = R_(180) if o == 180 else M_(o)
    b = [f[0](q) for q in t]
    u = [(x + v[0], y + v[1]) for x, y in b]
    q, r, s = t[0], b[0], u[0]
    w = (s[0] - q[0], s[1] - q[1])
    return P(f"Зурагт $ABC$ гурвалжныг эхлээд {f[1]}, дараа нь параллель зөөж, будсан $A'B'C'$ гурвалжныг гаргажээ. Зөөлтийн векторыг олоорой.", f"In the figure triangle $ABC$ was first {f[3]} and then translated to give the shaded triangle $A'B'C'$. Find the vector of the translation.",
             v_(*v), [(v_(*w), "first-only", ("$A$-г $A'$-тэй шууд жишжээ. Эхлээд эхний хувиргалтыг хийх ёстой.", "$A$ was compared with $A'$ directly. The first transformation has to be done before that.")), (v_(-v[0], -v[1]), "backwards"), (v_(v[1], v[0]), "swapped")],
             (f"Эхний хувиргалт $A{pt(*q)}$ цэгийг {p(r)} цэгт буулгана. Тэндээс $A'{pt(*s)}$ хүртэлх шилжилт нь {v_(*v)}.", f"The first transformation takes $A{pt(*q)}$ to {p(r)}. From there to $A'{pt(*s)}$ the step is {v_(*v)}."),
             ("$A$ цэг эхний хувиргалтын дараа хаана байх вэ?", "Where is $A$ after the first transformation?"), pc(f"{s[0]}-({r[0]})", f"{s[1]}-({r[1]})", v), fig=two(t, u))


@G_.kind("figure", 3, [((1, 1), 3, 20), ((1, -2), 2, 35), ((2, 3), 4, 50)])
def _(a, k, m):
    x, y = a[0] + k * (m - 1), a[1] * (-1) ** (m - 1)
    pr4 = [(a[0] + k * i, a[1] * (-1) ** i, str(i + 1)) for i in range(4)]
    X = pr4[-1][0] + 1
    return P(f"Цасан дээрх мөрүүдийг зурагт цэгээр тэмдэглэж дугаарлав. Дараагийн мөрийг гаргахын тулд өмнөх мөрийг $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаад, {v_(k, 0)} вектороор зөөнө. ${m}$ дугаартай мөрийн координатыг олоорой.", f"The numbered points in the figure show footprints in the snow. To get the next footprint, reflect the last one across the $x$-axis and translate it by {v_(k, 0)}. Find the coordinates of footprint number ${m}$.",
             p(x, y), [(p(x + k, y), "count", (f"${m}$ дугаартай мөр хүртэл ${m-1}$ алхам хийнэ.", f"It takes ${m-1}$ steps to reach footprint number ${m}$.")), (p(x, -y), "sign", ("Тэгш ба сондгой дугаартай мөрүүд $x$ тэнхлэгийн өөр өөр талд оршино.", "Footprints with even and odd numbers lie on different sides of the $x$-axis.")), (p(k * m, y), "count", (f"Эхний мөр $x = {a[0]}$ дээр байгааг тооцоогүй байна.", f"This leaves out that the first footprint is at $x = {a[0]}$."))],
             (f"${m}$ дугаартай мөр хүртэл ${m-1}$ алхам. $x = {a[0]} + {k} \\cdot {m-1} = {x}$. Алхам бүрд $y$-ийн тэмдэг солигдох тул $y = {y}$.", f"It takes ${m-1}$ steps to reach number ${m}$. $x = {a[0]} + {k} \\cdot {m-1} = {x}$. The sign of $y$ changes at every step, so $y = {y}$."),
             ("Нэгдүгээр мөрөөс хэдэн алхам хийх вэ? Тэмдэг хэдэн удаа солигдох вэ?", "How many steps are there from the first footprint? How often does the sign change?"), pc(f"{a[0]}+{k}*({m}-1)", f"({a[1]})*(-1)**({m}-1)", (x, y)), fig=plane(x=(0, X + X % 2), y=(-4, 4), points=pr4))


# ---------------------------------------------------------------- G
H = Part("G", 2, ("Алдааг олох, дүгнэлт шалгах", "Mistakes and claims"),
         ("Буруу алхмыг олж засаж, дүгнэлт хэзээ үнэн болохыг шалгана.", "Find and correct the wrong step, and check when a claim is true."),
         ("Хувиргалтын тухай алдаатай бодолт, дүгнэлтийг шалгаж засах.", "Check and correct wrong work and claims about transformations."),
         ("Нэг цэг авч мөр бүрийг шалгаарай. Нэг эсрэг жишээ «үргэлж» гэдгийг няцаана.", "Test every line with one point. A single counterexample is enough to rule out “always”."))


@H.kind("find-the-mistake", 1, [("Тэмүүлэн", "Temuulen", 3, (4, 6)), ("Номин", "Nomin", 4, (-2, 5)), ("Батаа", "Bataa", 2, (-3, -7))])
def _(m, e, k, a):
    w = (a[0] + k, a[1] + k)
    r = (a[0] * k, a[1] * k)
    return P(f"{m} $A$ цэгийг координатын эх дээр төвтэй, ${k}$ коэффициенттэй гомотетээр хувиргахдаа координат бүрийг үржүүлэхийн оронд ${k}$-г нэмж {p(w)} гэж олжээ. Зөв хариуг олоорой.".replace(f"${k}$-г нэмж", f"{W(k, 'acc')} нэмж"), f"{e} dilated the point $A$ from the origin with scale factor ${k}$, but added ${k}$ to each coordinate instead of multiplying, and got {p(w)}. Find the correct answer.",
             p(r), [(p(w), "given"), (p(a), "arith", ("Энэ нь $A$ цэг өөрөө. Одоо түүнийг хувиргаарай.", "That is the point $A$ itself. Now dilate it.")), (p(k * w[0], k * w[1]), "arith", ("Алдаатай хариуг үржүүлжээ. Эхлээд $A$ цэгийг олоорой.", "The wrong answer was multiplied. First find the point $A$."))],
             (f"$A$ цэгийг олохдоо нэмсэн тоог буцааж хасна: {p(a)}. ${k}$ дахин авбал {p(r)}.", f"To find $A$, take the added number away again: {p(a)}. Multiplied by ${k}$ this is {p(r)}."),
             ("Нэмсэн тоог буцааж, $A$ цэгийг эхлээд олоорой.", "Undo the adding and find $A$ first."), pc(f"{k}*(({w[0]})-{k})", f"{k}*(({w[1]})-{k})", r))


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    ref = lambda l: (f"${l}$ шулууны хувьд тэгш хэм", f"reflection across ${l}$") if "=" in l else (f"${l}$ тэнхлэгийн хувьд тэгш хэм", f"reflection across the ${l}$-axis")
    tr, dl = ("параллель зөөлт", "translation"), lambda k: (f"гомотет, $k = {k}$", f"dilation, $k = {k}$")
    ro = lambda a: (f"${a}^\\circ$ эргүүлэлт", f"rotation of ${a}^\\circ$")
    rows, bad, why, chk = [
        ([("(x + 3,\\ y)", tr), ("(x,\\ -y)", ref("y")), ("(-x,\\ -y)", ro(180)), ("(y,\\ x)", ref("y = x"))], 2,
         ("$2$-р мөрөнд $y$-ийн тэмдэг солигдсон, иймд цэг $x$ тэнхлэгийн хувьд тэгш хэмээр хувирна.", "In line $2$ the sign of $y$ changes, so this is a reflection across the $x$-axis."), ["Eq(5 + (-5), 0)", "Ne(-3, 3)"]),
        ([("(-y,\\ x)", ro(90)), ("(-x,\\ y)", ref("y")), ("(x - 2,\\ y - 2)", dl("\\frac{1}{2}")), ("(3x,\\ 3y)", dl("3"))], 3,
         ("$3$-р мөрөнд координатаас $2$-ыг хассан, үржүүлээгүй. Энэ нь параллель зөөлт.", "In line $3$ the number $2$ is subtracted from the coordinates, not multiplied. This is a translation."), ["Ne(6 - 2, Rational(1,2)*6)", "Eq((6-2) - (1-2), 6 - 1)"]),
        ([("(y,\\ -x)", ro(270)), ("(\\frac{x}{2},\\ \\frac{y}{2})", dl("\\frac{1}{2}")), ("(x,\\ y - 4)", tr), ("(-y,\\ -x)", ro(180))], 4,
         ("$4$-р мөрөнд координатууд байраа сольж, тэмдэг нь өөрчлөгдсөн. Энэ нь $y = -x$ шулууны хувьд тэгш хэм.", "In line $4$ the coordinates are swapped and both signs change. This is a reflection across the line $y = -x$."), ["Ne(-5, -2)", "Eq(-(-2), 2)"])][i]
    t = [table([("мөр", "line")[l], ("гарсан цэг", "image")[l], ("хувиргалт", "transformation")[l]], [[f"${j}$", f"${r}$", nm[l]] for j, (r, nm) in enumerate(rows, 1)]) for l in (0, 1)]
    return P("Хүснэгтэд $(x,\\ y)$ цэгийг хувиргахад гарсан цэг ба хувиргалтын нэрийг бичжээ. Эргүүлэлт нь координатын эхийг тойруулан цагийн зүүний эсрэг, гомотетийн төв нь координатын эх. Нэг мөрөнд хувиргалтын нэрийг буруу бичжээ. Тэр мөрний дугаарыг бичээрэй." + t[0], "The table gives the image of the point $(x,\\ y)$ and the name of the transformation. Rotations are counterclockwise about the origin, and dilations have their centre at the origin. One line has a wrong name. Write the number of that line." + t[1],
             n(bad), [(n(j), "arith", ("Энэ мөр зөв. $(5,\\ 2)$ цэг дээр шалгаад үзээрэй.", "This line is right. Test it on the point $(5,\\ 2)$.")) for j in range(1, 5) if j != bad], why, ("$(5,\\ 2)$ цэгийг мөр бүрийн дүрмээр хувиргаж зураарай.", "Move the point $(5,\\ 2)$ by the rule in each line and draw it."), chk)


@H.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    U = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    st, why, fb = [
        (("Гурвалжныг гомотетээр хувиргахад өнцгүүд нь хэвээр үлдэнэ.", "When a triangle is dilated, its angles stay the same."), ("Гарсан гурвалжин анхныхтайгаа төстэй тул өнцгүүд нь ямагт тэнцүү.", "The image is similar to the original triangle, so its angles are always equal to the old ones."), ("Төстэй гурвалжнуудын харгалзах өнцгүүд ямар байдаг вэ?", "What do you know about the matching angles of similar triangles?")),
        (("Цэгийг $x$ тэнхлэгийн хувьд тэгш хэмээр хувиргаад параллель зөөхөд, дарааллыг нь сольж хийсэнтэй ижил цэг гарна.", "Reflecting a point across the $x$-axis and then translating it gives the same point as doing the two in the opposite order."), ("Зөөлтийн вектор хэвтээ бол дараалал нөлөөлөхгүй. Вектор босоо чиглэлд шилжүүлдэг бол хоёр өөр цэг гарна.", "If the vector is horizontal, the order makes no difference. If the vector has a vertical part, the two results differ."), ("$\\langle 3,\\ 0 \\rangle$ ба $\\langle 0,\\ 3 \\rangle$ вектор тус бүр дээр шалгаарай.", "Test it with the vectors $\\langle 3,\\ 0 \\rangle$ and $\\langle 0,\\ 3 \\rangle$.")),
        (("Гурвалжныг тэгээс ялгаатай вектороор параллель зөөхөд дор хаяж нэг орой нь байрандаа үлдэнэ.", "When a triangle is translated by a vector other than zero, at least one vertex stays where it is."), ("Параллель зөөлт бүх цэгийг ижил вектороор шилжүүлнэ. Вектор тэгээс ялгаатай тул нэг ч цэг байрандаа үлдэхгүй.", "A translation moves every point by the same vector. The vector is not zero, so no point stays where it is."), ("Параллель зөөлтөд цэгүүдийн шилжилт өөр өөр байж болох уу?", "Can different points move by different amounts in a translation?"))][i]
    return P(f"«{st[0]}» Энэ дүгнэлт үнэн байдаг уу? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.", f"“{st[1]}” Is this true always, sometimes or never? Answer with one of these three words.",
             U[i], [(U[j], "arith", fb) for j in range(3) if j != i] + [(("мэдэх боломжгүй", "impossible to tell"), "arith", ("Хувиргалтын чанараас үүнийг шийдэж болно.", "The properties of the transformation settle it."))], why, ("Тодорхой нэг жишээ зурж, дараа нь жишээгээ өөрчилж үзээрэй.", "Draw one example, then change it."), None)


@H.kind("figure", 2, [("L", [0, 90, (0, 1), 270]), ("P", [0, (90, 1), 180, 90]), ("S", [0, 90, 180, (90, 1)])])
def _(s, turns):
    q = {"L": [(0, 0), (2, 0), (2, 1), (1, 1), (1, 3), (0, 3)], "P": [(0, 0), (1, 0), (1, 1), (2, 1), (2, 3), (0, 3)], "S": [(0, 0), (2, 0), (2, 1), (4, 1), (4, 2), (1, 2), (1, 1), (0, 1)]}[s]
    mx, my = max(x for x, _ in q) / 2, max(y for _, y in q) / 2
    pts, obj, good = {}, [], None
    for i, t in enumerate(turns):
        a, flip = t if isinstance(t, tuple) else (t, 0)
        if flip:
            good = i + 1
        ids = []
        for j, (x, y) in enumerate(q):
            x, y = x - mx, y - my
            x, y = rot((-x if flip else x, y), a)
            pts[f"p{i}_{j}"] = (x + 4.8 * i, y)
            ids.append(f"p{i}_{j}")
        obj.append(polygon(*ids, fill=True, color="accent"))
        pts[f"n{i}"] = (4.8 * i, -2.7)
        obj.append(note(f"n{i}", i + 1))
    return P("Зурагт тэнцүү дөрвөн дүрсийг дугаарлажээ. Нэг дүрсийг $1$ дугаартай дүрснээс зөвхөн параллель зөөлт ба эргүүлэлтээр гарган авах боломжгүй, тэгш хэмээр хувиргах шаардлагатай. Тэр дүрсийн дугаарыг бичээрэй.", "The figure shows four congruent shapes with numbers. One of them cannot be obtained from shape $1$ by translations and rotations alone: a reflection is needed. Write the number of that shape.",
             n(good), [(n(j), "arith", ("Энэ дүрсийг эргүүлэхэд $1$ дугаартай дүрстэй ижил болно.", "Turned, this shape becomes the same as shape $1$.")) for j in range(2, 5) if j != good] + [(n(1), "arith", ("$1$ бол эхэлж байгаа дүрс өөрөө.", "Shape $1$ is the one we start from."))],
             (f"Бусад дүрс нь $1$ дугаартай дүрсийг эргүүлэхэд гарна. ${good}$ дугаартай дүрсийг хэрхэн эргүүлсэн ч $1$ дугаартай дүрстэй давхцахгүй.", f"The other shapes are turned copies of shape $1$. However shape ${good}$ is turned, it never matches shape $1$."),
             ("Дүрс бүрийг $1$ дугаартайтай ижил байрлалд ортол бодлоороо эргүүлээрэй.", "Turn every shape in your mind until it stands like shape $1$."), [f"Eq({'+'.join(str((j + 1) * int(isinstance(t, tuple))) for j, t in enumerate(turns))}, {good})"], fig=geo_fig(pts, obj, height=120))


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    m, e, a, wr, why, rs = [
        ("Сараа «Ромб, тэгш өнцөгт биш параллелограмм хоёр диагональ болон хоёр тэгш хэмийн тэнхлэгтэй» гэв. Ийм параллелограмм үнэндээ хэдэн тэгш хэмийн тэнхлэгтэй вэ?", "Saraa says: “A parallelogram that is neither a rhombus nor a rectangle has two diagonals, so it has two lines of symmetry.” How many lines of symmetry does it really have?", 0, [2, 1, 4],
         ("Диагональ параллелограммыг тэнцүү хоёр гурвалжинд хуваах боловч нугалахад тэд давхцахгүй. Тэнхлэгийн тоо $0$.", "A diagonal cuts the parallelogram into two congruent triangles, but they do not match when it is folded. The number of lines is $0$."), ("Нугалаад давхцах эсэхийг шалгаарай. Зөвхөн хагас эргэлтээр давхцана.", "Check whether it matches when folded. It matches only after a half-turn.")),
        ("Ганаа «Зөв зургаан өнцөгтийн эсрэг оройг холбосон $3$ диагональ бий, тиймээс $3$ тэгш хэмийн тэнхлэгтэй» гэв. Үнэндээ хэдэн тэгш хэмийн тэнхлэгтэй вэ?", "Ganaa says: “A regular hexagon has $3$ diagonals joining opposite vertices, so it has $3$ lines of symmetry.” How many lines of symmetry does it really have?", 6, [3, 12, 9],
         ("Эсрэг оройг холбосон $3$ шулуунаас гадна эсрэг талуудын дундаж цэгийг холбосон $3$ шулуун бий. Нийт $6$.", "Besides the $3$ lines through opposite vertices there are $3$ lines through the midpoints of opposite sides. There are $6$ in all."), ("Орой дайрсан шулуунууд дээр талын дундаж цэг дайрсныг нэмж, шулуун бүрийг нэг удаа тоолоорой.", "Add the lines through midpoints of sides to those through vertices, and count every line once.")),
        ("Билгүүн «Квадрат биш тэгш өнцөгт хоёр диагональ, хоёр дунд шугамтай тул $4$ тэгш хэмийн тэнхлэгтэй» гэв. Үнэндээ хэдэн тэгш хэмийн тэнхлэгтэй вэ?", "Bilguun says: “A rectangle that is not a square has two diagonals and two middle lines, so it has $4$ lines of symmetry.” How many lines of symmetry does it really have?", 2, [4, 0, 1],
         ("Тэгш өнцөгтийг диагоналиар нугалахад давхцахгүй. Зөвхөн эсрэг талуудын дундаж цэгийг холбосон хоёр шулуун тэнхлэг болно.", "A rectangle does not match when folded along a diagonal. Only the two lines through the midpoints of opposite sides work: $2$ lines."), ("Дөрвөн шулуун бүрээр нугалж төсөөлөөд, давхцахыг нь тоолоорой.", "Imagine folding along each of the four lines and count those that match."))][i]
    if i == 2:
        why = (why[0] + " Нийт $2$.", why[1])
    return P(m, e, n(a), [(n(w), "given" if j == 0 else "count", rs) if j else (n(w), "given") for j, w in enumerate(wr)], why, ("Шулуунаар нугалахад хоёр хагас нь яг давхцах ёстой.", "When folded along the line, the two halves must match exactly."), None)


@H.kind("find-the-mistake", 3, [((2, 1), [T_(3, -2), M_("x"), R_(90), D_(2)], 2, (1, 5)), ((-3, 2), [M_("y"), R_(180), T_(4, 5), D_(3)], 1, (3, -2)), ((1, -4), [M_("y = x"), T_(6, 2), M_("y"), R_(90)], 0, (4, -1))])
def _(a, ops, bad, w):
    tr, x = [], a
    for f in ops:
        x = f[0](x)
        tr.append(x)
    sh, x = [], a
    for j, f in enumerate(ops):
        x = w if j == bad else f[0](x)
        sh.append(x)
    assert sh[bad] != tr[bad] and sh[-1] != tr[-1] and all(sh[j] == tr[j] for j in range(bad))
    nm = [(f[2], f[3]) for f in ops]
    t = [table([("алхам", "step")[l], ("юу хийсэн", "what was done")[l], ("цэг", "point")[l]], [[f"${j + 1}$", nm[j][l], p(sh[j])] for j in range(4)]) for l in (0, 1)]
    e = {2: ("2*-(-(1-2))", "2*(2+3)"), -3: ("3*(-(-(-3))+4)", "3*(-2+5)"), 1: ("-(1+2)", "-(-4+6)")}[a[0]]
    return P(f"$A{pt(*a)}$ цэгт дөрвөн хувиргалтыг дараалан хийжээ. Нэг алхмын цэг буруу, дараагийн алхмууд түүнээс үргэлжилсэн. Зөв эцсийн цэгийн координатыг олоорой.{t[0]}", f"Four transformations were done to the point $A{pt(*a)}$ one after another. The point of one step is wrong, and the later steps continue from it. Find the correct final point.{t[1]}",
             p(tr[-1]), [(p(sh[-1]), "given"), (p(tr[bad]), "arith", ("Энэ нь алдаатай алхмын зөв цэг. Цааш үргэлжлүүлээрэй.", "That is the right point for the wrong step. Carry on from there.")), (p(tr[-1][0], -tr[-1][1]), "sign"), (p(-tr[-1][0], tr[-1][1]), "sign")],
             (f"${bad+1}$ дугаартай алхамд {p(tr[bad])} гарах ёстой байсан. Үргэлжлүүлбэл эцэст нь {p(tr[-1])}.", f"Step ${bad+1}$ should give {p(tr[bad])}. Carrying on from there, the final point is {p(tr[-1])}."),
             ("Алхам бүрийн дүрмийг өмнөх мөрний цэг дээр шалгаарай.", "Check the rule of every step on the point in the line above."), pc(*e, tr[-1]))


# ---------------------------------------------------------------- H
J = Part("H", 3, ("Хувиргалт ашиглан бодох", "Solving with transformations"),
         ("Бодлогод хувиргалт гэж хэлээгүй ч тэгш хэм, эргүүлэлт, зөөлт замыг нь нээнэ.", "The problem does not mention a transformation, but a reflection, a turn or a slide opens the way."),
         ("Богино зам, нугалаа, талбайн бодлогод тохирох хувиргалтыг олж хэрэглэх.", "Pick the transformation that solves a problem about a short path, a fold or an area."),
         ("Тахир замыг шулуун болгодог, тэнцүү хэрчмийг нөгөөд нь буулгадаг хувиргалтыг хайгаарай.", "Look for a transformation that straightens a broken path or carries one equal segment onto another."))


@J.kind("reverse", 2, [("6 - y", "2 + x", 6, 2, 1), ("-4 - y", "2 + x", -4, 2, 1), ("5 + y", "1 - x", 5, 1, -1)])
def _(X, Y, a, b, s):
    c = (Q(a - b, 2), Q(a + b, 2)) if s == 1 else (Q(a + b, 2), Q(b - a, 2))
    dr = ("цагийн зүүний эсрэг", "counterclockwise") if s == 1 else ("цагийн зүүний дагуу", "clockwise")
    return P(f"{dr[0].capitalize()} $90^\\circ$ эргүүлэлт $(x,\\ y)$ цэгийг $({X},\\ {Y})$ цэгт буулгана. Эргэлтийн төвийн координатыг олоорой.", f"A rotation of $90^\\circ$ {dr[1]} takes the point $(x,\\ y)$ to the point $({X},\\ {Y})$. Find the coordinates of its centre.",
             p(c), [(p(a, b), "arith", ("Энэ нь координатын эхийн очих цэг. Төв бол байрандаа үлддэг цэг.", "That is where the origin goes. The centre is the point that stays where it is.")), (p(Q(a, 2), Q(b, 2)), "arith", ("Координатын эх ба түүний очих цэгийн дунд цэгийг авчээ. Тэр нь $180^\\circ$ эргэлтийн төв байх байсан.", "That is halfway between the origin and its image. It would be the centre of a half-turn.")), (p(c[1], c[0]), "swapped"), (p(0, 0), "origin", ("Координатын эх энэ эргүүлэлтээр байрандаа үлдэхгүй.", "The origin does not stay in place in this rotation."))],
             (f"Төв байрандаа үлдэнэ: $x = {X}$, $y = {Y}$. Системийг бодоход {p(c)}.", f"The centre stays where it is: $x = {X}$ and $y = {Y}$. Solving the system gives {p(c)}."),
             ("Эргүүлэхэд ямар цэг байрандаа үлдэх вэ?", "What point does not move in a rotation?"), [f"Eq({a} - ({s})*({c[1]}), {c[0]})", f"Eq({b} + ({s})*({c[0]}), {c[1]})"])


@J.kind("reverse", 2, [(0,), (1,), (2,)])
def _(i):
    st, a, wr, why, chk = [
        ((f"$A(1,\\ 4)$ цэгийг $x = m$ шулууны хувьд тэгш хэмээр хувиргаад, $\\langle m,\\ 0 \\rangle$ вектороор зөөхөд $(11,\\ 4)$ цэг гарав. $m$-ийг олоорой.", f"The point $A(1,\\ 4)$ is reflected across the line $x = m$ and then translated by $\\langle m,\\ 0 \\rangle$. The result is $(11,\\ 4)$. Find $m$."), 4,
         [(5, "arith", ("$1 + 2m = 11$ гэж бодсон байна. Тэгш хэмийн дараа $x$ координат $2m - 1$ болно, дараа нь $m$ нэмнэ.", "This comes from $1 + 2m = 11$. After the reflection the $x$-coordinate is $2m - 1$, and then $m$ is added.")), (6, "arith", ("$x = m$ шулууны хувьд хувиргахад $1$ нь $2m - 1$ болно. Зөөлтийг нэмэхээ мартжээ.", "The reflection takes $1$ to $2m - 1$. The translation was left out.")), (10, "arith", ("Тэгш хэмээр хувиргахыг алгасжээ.", "The reflection was left out."))],
         ("Тэгш хэмийн дараа $x$ координат $2m - 1$, зөөсний дараа $3m - 1$. $3m - 1 = 11$, $m = 4$.", "After the reflection the $x$-coordinate is $2m - 1$, and after the translation it is $3m - 1$. $3m - 1 = 11$, so $m = 4$."), ["Eq(2*4-1+4, 11)"]),
        (("$A(2,\\ -1)$ цэгийг $\\langle 3,\\ 0 \\rangle$ вектороор зөөгөөд, $x = m$ шулууны хувьд тэгш хэмээр хувиргахад $(-9,\\ -1)$ цэг гарав. $m$-ийг олоорой.", "The point $A(2,\\ -1)$ is translated by $\\langle 3,\\ 0 \\rangle$ and then reflected across the line $x = m$. The result is $(-9,\\ -1)$. Find $m$."), -2,
         [(-4, "no-half"), (Q(-7, 2), "arith", ("Параллель зөөлтийг алгасжээ.", "The translation was left out.")), (-7, "arith", ("Зөөсний дараах $x$ координат $5$. Тэнхлэг $5$ ба $-9$-ийн яг дунд байна. Хасаад хоёрт хуваавал зөвхөн зай гарна.", "After the translation the $x$-coordinate is $5$. The mirror is halfway between $5$ and $-9$. Subtracting and halving gives only a distance."))],
         ("Зөөсний дараа $x$ координат $5$, тэгш хэмийн дараа $2m - 5$. $2m - 5 = -9$, $m = -2$.", "After the translation the $x$-coordinate is $5$, and after the reflection it is $2m - 5$. $2m - 5 = -9$, so $m = -2$."), ["Eq(2*(-2)-(2+3), -9)"]),
        (("$A(2,\\ -1)$ цэгийг $y = m$ шулууны хувьд тэгш хэмээр хувиргаад, координатын эх дээр төвтэй, $3$ коэффициенттэй гомотетээр хувиргахад $(6,\\ 21)$ цэг гарав. $m$-ийг олоорой.", "The point $A(2,\\ -1)$ is reflected across the line $y = m$ and then dilated from the origin with scale factor $3$. The result is $(6,\\ 21)$. Find $m$."), 3,
         [(7, "arith", ("Энэ нь тэгш хэмийн дараах $y$ координат. Тэнхлэг нь $-1$ ба $7$-гийн дунд байна.", "That is the $y$-coordinate after the reflection. The mirror is halfway between $-1$ and $7$.")), (10, "arith", ("Гомотетийг буцаагаагүй байна.", "The dilation was not undone.")), (4, "arith", ("$-1$-ийн тэмдгийг алджээ. Тэгш хэмийн дараа $y$ координат $2m - 1$ биш, $2m + 1$.", "The sign of $-1$ was lost. After the reflection the $y$-coordinate is $2m + 1$, not $2m - 1$."))],
         ("Тэгш хэмийн дараа $y$ координат $2m + 1$, гомотетийн дараа $3(2m + 1)$. $3(2m + 1) = 21$, $m = 3$.", "After the reflection the $y$-coordinate is $2m + 1$, and after the dilation it is $3(2m + 1)$. $3(2m + 1) = 21$, so $m = 3$."), ["Eq(3*(2*3-(-1)), 21)"])][i]
    return P(*st, n(a), [(n(w[0]), *w[1:]) for w in wr], why, ("Хувиргалт бүрийн дараах координатыг $m$-ээр илэрхийлээрэй.", "Write the coordinate after each transformation in terms of $m$."), chk)


@J.kind("figure", 3, [((-5, 2), (4, 4), "x"), ((-3, 6), (5, 2), "x"), ((2, 6), (4, -3), "y")])
def _(a, b, c):
    i = 0 if c == "x" else 1
    u, v, s, t = a[i], b[i], a[1 - i], b[1 - i]
    x = Q(u * t + v * s, s + t)
    mk = lambda z: p(z, 0) if c == "x" else p(0, z)
    im = (a[0], -a[1]) if c == "x" else (-a[0], a[1])
    return P(f"Зурагт $A$ цэгээс гарсан гэрлийн туяа ${c}$ тэнхлэгийн дагуу тавьсан толины $P$ цэгт ойж, $B$ цэгт хүрнэ. Тусах ба ойх туяа толитой тэнцүү өнцөг үүсгэнэ. $P$ цэгийн координатыг олоорой.", f"In the figure a ray of light starts at $A$, bounces off a mirror lying along the ${c}$-axis at the point $P$ and reaches $B$. It leaves the mirror at the same angle at which it arrives. Find the coordinates of $P$.",
             mk(x), [(mk(Q(u + v, 2)), "arith", ("$A$, $B$ толиноос ижил зайд биш тул $P$ дунд нь байхгүй.", "$A$ and $B$ are not equally far from the mirror, so $P$ is not in the middle.")), (mk(Q(u * s + v * t, s + t)), "arith", ("Толинд ойр цэгт $P$ ойр байх ёстой. Харьцааг эсрэгээр авчээ.", "$P$ must be nearer to the point that is nearer to the mirror. The ratio was taken the wrong way round.")), (mk(u), "arith", ("Энэ нь $A$ цэгээс толинд буулгасан перпендикулярын суурь.", "That is the point of the mirror straight across from $A$."))],
             (f"$A$-г толины хувьд хувиргавал $A'{pt(*im)}$. $A'$, $P$, $B$ нэг шулуунд оршино. $A'$ ба $B$ толиноос ${s}$ ба ${t}$ нэгж зайтай тул $P$ нь $A'B$ хэрчмийг ${s} : {t}$ харьцаагаар хуваана: {mk(x)}.", f"Reflecting $A$ in the mirror gives $A'{pt(*im)}$. $A'$, $P$ and $B$ lie on one line. $A'$ and $B$ are ${s}$ and ${t}$ units from the mirror, so $P$ divides $A'B$ in the ratio ${s} : {t}$: {mk(x)}."),
             ("$A$ цэгийг толины хувьд тэгш хэмээр хувиргаж, $B$-тэй холбоорой.", "Reflect $A$ in the mirror and join the image to $B$."), [f"Eq(({S(x)}-({u}))*{t}, (({v})-{S(x)})*{s})"], fig=plane(points=[(*a, "A"), (*b, "B")]))


@J.kind("figure", 3, [([(2, 2), (6, 2), (6, 4), (2, 4)], (0, 8), (0, 8)), ([(-5, 1), (-2, 0), (-1, 3), (-4, 4)], (-6, 2), (-2, 6)), ([(0, -5), (3, -5), (4, -1), (1, -1)], (-2, 6), (-6, 2))])
def _(q, X, Y):
    c = (Q(q[0][0] + q[2][0], 2), Q(q[0][1] + q[2][1], 2))
    assert c == (Q(q[1][0] + q[3][0], 2), Q(q[1][1] + q[3][1], 2))
    m = c[1] / c[0]
    e = lambda t: n(t)
    far = Q(q[2][1], q[2][0])
    return P("$y = mx$ шулуун зурагт өгсөн параллелограммын талбайг таллан хуваана. $m$-ийг олоорой.", "The line $y = mx$ divides the area of the parallelogram in the figure into two equal parts. Find $m$.",
             n(m), [(e(1 / m), "swapped", ("Хэвтээ ба босоо шилжилтийг сольжээ. Налалт нь $y$-ийг $x$-д харьцуулсан харьцаа.", "The two steps are swapped. The slope is $y$ divided by $x$.")), (e(far), "arith", ("Энэ шулуун нэг оройг дайрна. Талбайг таллахын тулд өөр цэгийг дайрах ёстой.", "This line goes through a corner. To halve the area it must go through another point.")), (e(-m), "sign", ("Шулуун өөр тийш налжээ. Тэмдгийг шалгаарай.", "This line slopes the other way. Check the sign."))],
             (f"Параллелограмм төвийнхөө хувьд тэгш хэмтэй. Төвийг дайрсан шулуун бүр түүнийг $180^\\circ$ эргүүлэхэд давхцах хоёр хэсэгт хуваана. Төв нь {p(c)} тул $m = {rat(m)}$.", f"A parallelogram is symmetric about its centre. Any line through the centre cuts it into two parts that match after a turn of $180^\\circ$. The centre is {p(c)}, so $m = {rat(m)}$."),
             ("Ямар цэгийг дайрсан шулуун параллелограммыг тэнцүү хоёр хэсэгт хуваадаг вэ?", "Through what point must a line go to cut a parallelogram into two equal parts?"), [f"Eq({S(m)}*Rational(({q[0][0]})+({q[2][0]}),2), Rational(({q[0][1]})+({q[2][1]}),2))"], fig=plane(x=X, y=Y, paths=[loop(q)]))


@J.kind("modelling", 3, [(50, 70, 160, 30, 200), (20, 30, 120, 25, 130), (80, 70, 80, 40, 170)])
def _(a, b, dx, w, hyp):
    ok(hyp ** 2, dx ** 2 + (a + b) ** 2)
    t = Q(a, a + b) * dx
    pts = {"A": (0, w + a), "B": (dx, -b), "p": (-0.12 * dx, 0), "q": (1.12 * dx, 0), "r": (1.12 * dx, w), "s": (-0.12 * dx, w), "A0": (0, w), "B0": (dx, 0), "U": (float(t), w), "V": (float(t), 0), "n": (0.5 * dx, 0.5 * w)}
    f = geo_fig(pts, [polygon("p", "q", "r", "s", fill=True, color="blue"), seg("A", "A0", str(a), dashed=True), seg("B", "B0", str(b), dashed=True), ang("A0", "A", "s", right=True), ang("B0", "B", "q", right=True)], show=["A", "B"], height=230)
    return P(f"$A$, $B$ хоёр айл эрэг нь параллель голын хоёр талд байна (зураг). $A$ айл эргээс ${a}$ м, $B$ айл нөгөө эргээс ${b}$ м, голын өргөн ${w}$ м. Голын дагуу хэмжихэд хоёр айлын хоорондох зай ${dx}$ м. Голд перпендикуляр гүүр тавина. $A$-аас гүүрээр дамжин $B$-д хүрэх хамгийн богино зам хэдэн метр вэ?", f"Two homes $A$ and $B$ stand on opposite sides of a river with parallel banks, as in the figure. $A$ is ${a}$ m from its bank, $B$ is ${b}$ m from the other bank, and the river is ${w}$ m wide. Measured along the river, the homes are ${dx}$ m apart. A bridge will be built perpendicular to the river. How many metres long is the shortest path from $A$ over the bridge to $B$?",
             n(hyp + w), [(n(hyp), "arith", ("Гүүрний уртыг нэмэхээ мартжээ.", "The length of the bridge was not added.")), (rt(dx ** 2 + (a + b + w) ** 2), "arith", ("Энэ нь $A$-аас $B$ хүртэлх шууд зай. Тэр зам голыг налуу огтлох тул гүүрээр гарахгүй.", "That is the straight distance from $A$ to $B$. It crosses the river at a slant, not over the bridge.")), (n(a + b + w + dx), "arith", ("Энэ нь зөвхөн голын дагуу ба голд перпендикуляр явсан зам. Налуу явбал богиносно.", "That path goes only along the river and straight across. Walking at a slant is shorter."))],
             (f"$A$-г голд перпендикуляр чиглэлд гол руу ${w}$ м зөөж $A'$ цэг гаргавал гүүр замаас хасагдана. Үлдсэн зам нь $A'B$ хэрчим байхад хамгийн богино: $\\sqrt{{{dx}^2 + ({a} + {b})^2}} = {hyp}$. Гүүртэй нийлээд ${hyp} + {w} = {hyp+w}$ м.", f"Slide $A$ by ${w}$ m straight towards the river to $A'$. This takes the bridge out of the path. The rest is shortest when it is the straight segment $A'B$: $\\sqrt{{{dx}^2 + ({a} + {b})^2}} = {hyp}$. With the bridge it is ${hyp} + {w} = {hyp+w}$ m."),
             ("Ямар ч зам гүүрээр дайрна. $A$-г голын өргөнөөр параллель зөөгөөд үзээрэй.", "Every path crosses the bridge. Translate $A$ by the width of the river."), [f"Eq(sqrt({dx}**2+({a}+{b})**2)+{w}, {hyp+w})"], fig=f)


@J.kind("figure", 3, [(8, 6), (8, 4), (9, 3)])
def _(a, b):
    x = Q(a * a + b * b, 2 * a)
    l2 = Q(b * b * (a * a + b * b), a * a)
    l = sp.sqrt(l2)
    ltx = lambda v: f"${sp.latex(v)}$"
    c2 = a * a + b * b
    hc = sp.sqrt(c2)
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (float(x), 0), "F": (float(a - x), b)}
    ok(math.dist(pts["A"], pts["E"]), math.dist(pts["C"], pts["E"]))
    ok(math.dist(pts["A"], pts["F"]), math.dist(pts["C"], pts["F"]))
    ok(math.dist(pts["E"], pts["F"]), float(l))
    f = geo_fig(pts, [polygon("A", "B", "C", "D"), seg("E", "F", dashed=True, color="accent")], show="ABCDEF", height=170)
    return P(f"$ABCD$ тэгш өнцөгт цаасны $AB = {a}$, $BC = {b}$. Цаасыг $A$ орой $C$ оройтой давхцахаар нугалахад $EF$ нугалаас гарав (зураг). $EF$-ийн уртыг олоорой.", f"A rectangular sheet of paper $ABCD$ has $AB = {a}$ and $BC = {b}$. It is folded so that the corner $A$ lands on the corner $C$, and the crease is $EF$, as in the figure. Find the length of $EF$.",
             ltx(l), [(ltx(hc), "arith", ("Энэ нь $AC$ диагоналийн урт. Нугалаас түүнтэй перпендикуляр.", "That is the length of the diagonal $AC$. The crease is perpendicular to it.")), (ltx(l / 2), "halved", ("Энэ нь нугалаасын хагас.", "That is half of the crease.")), (n(x), "arith", ("Энэ нь $AE$ хэрчмийн урт.", "That is the length of $AE$.")), (n(b), "arith", ("Нугалаас цаасны талтай параллель биш.", "The crease is not parallel to a side of the paper."))],
             (f"$A$ ба $C$ нь $EF$ шулууны хувьд тэгш хэмтэй: $AE = CE = x$. $x^2 = ({a} - x)^2 + {b}^2$, $x = {rat(x)}$. $EF$ нь $AC$-ийн дундаж $M$ цэгийг перпендикуляр дайрна: $AM^2 = \\frac{{{c2}}}{{4}}$, $EM^2 = {rat(x*x)} - \\frac{{{c2}}}{{4}} = {rat(l2/4)}$, $EF = 2EM = {sp.latex(l)}$.", f"$A$ and $C$ are mirror images across $EF$, so $AE = CE = x$. $x^2 = ({a} - x)^2 + {b}^2$, $x = {rat(x)}$. $EF$ passes through the midpoint $M$ of $AC$ at a right angle: $AM^2 = \\frac{{{c2}}}{{4}}$, $EM^2 = {rat(x*x)} - \\frac{{{c2}}}{{4}} = {rat(l2/4)}$, $EF = 2EM = {sp.latex(l)}$."),
             ("Нугалаас бол $A$, $C$ хоёрын тэгш хэмийн тэнхлэг. $AE$ ямар хэрчимтэй тэнцүү вэ?", "The crease is the mirror line of $A$ and $C$. What segment is equal to $AE$?"), [f"Eq(({a}-{S(x)})**2+{b}**2, {S(x)}**2)", f"Eq(4*({S(x)}**2-Rational({c2},4)), ({l})**2)"], fig=f)


@J.kind("figure", 3, [(10, 130, 3.0), (14, 150, 4.6), (9, 135, 3.2)])
def _(g, ph, s):
    # B at angle 0, D at 90 (square of side s1); E at ph, G at ph + 90 (side s); BE = g
    co = math.cos(math.radians(ph))
    s1 = s * co + math.sqrt((s * co) ** 2 - s * s + g * g)
    B1, D1, E1, F1, G1 = (s1, 0), (0, s1), pol(s, ph), pol(s * math.sqrt(2), ph + 45), pol(s, ph + 90)
    ok(math.dist(B1, E1), g), ok(math.dist(D1, G1), g)
    side = lambda u, v, w: (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])
    assert side(D1, G1, B1) * side(D1, G1, E1) < 0 and side(B1, E1, D1) * side(B1, E1, G1) < 0  # the diagonals cross
    a = Q(g * g, 2)
    ok(a, abs(sum(p1[0] * p2[1] - p2[0] * p1[1] for p1, p2 in zip([B1, D1, E1, G1], [D1, E1, G1, B1]))) / 2)
    pts = {"A": (0, 0), "B": B1, "C": (s1, s1), "D": D1, "E": E1, "F": F1, "G": G1}
    f = geo_fig(pts, [polygon("A", "B", "C", "D"), polygon("A", "E", "F", "G"), seg("B", "E", color="accent"), seg("D", "G", color="accent"), seg("D", "E", dashed=True), seg("G", "B", dashed=True), seg("B", "D", dashed=True), seg("E", "G", dashed=True)], show="ABCDEFG", height=230)
    return P(f"Зурагт $ABCD$ ба $AEFG$ нь квадрат. $BE = {g}$ см бол $BDEG$ дөрвөн өнцөгтийн талбай хэдэн см² вэ?", f"In the figure $ABCD$ and $AEFG$ are squares. $BE = {g}$ cm. What is the area of the quadrilateral $BDEG$ in cm²?",
             n(a), [(n(g * g), "no-half"), (n(a / 2), "halved"), (n(4 * g), "arith", (f"${g}$-ийг тал гэж үзэн периметр олжээ. $BE$ бол $BDEG$-ийн диагональ.".replace(f"${g}$-ийг", W(g, "acc")), f"This takes ${g}$ for a side and finds a perimeter. $BE$ is a diagonal of $BDEG$."))],
             (f"$A$ цэгийг тойруулан $90^\\circ$ эргүүлбэл $B \\to D$, $E \\to G$. Иймд $BE \\to DG$, $DG = BE = {g}$, $BE \\perp DG$. Диагоналиуд нь перпендикуляр дөрвөн өнцөгтийн талбай $\\frac{{1}}{{2}} \\cdot {g} \\cdot {g} = {rat(a)}$.", f"A turn of $90^\\circ$ about $A$ takes $B \\to D$ and $E \\to G$. So $BE \\to DG$, $DG = BE = {g}$ and $BE \\perp DG$. A quadrilateral with perpendicular diagonals has area $\\frac{{1}}{{2}} \\cdot {g} \\cdot {g} = {rat(a)}$."),
             ("$A$ цэгийг тойруулсан ямар эргүүлэлт $B$-г $D$-д буулгах вэ? $E$ хаана очих вэ?", "What turn about $A$ takes $B$ to $D$? Where does $E$ go?"), [f"Eq(Rational({g}*{g}, 2), {S(a)})"], fig=f)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн хувиргалтыг хослуулж, нэг хувиргалтаар солино.", "Combine several transformations and replace them by a single one."),
         ("Хувиргалтуудыг хослуулж хүнд бодлого бодох.", "Solve hard problems by combining transformations."),
         ("Цэгийн замыг эхнээс нь дуустал мөрдөж, байрандаа үлдэх цэгийг хайгаарай.", "Follow a point from start to finish, and look for a point that stays where it is."))


@Z.kind("figure", 4, [(30, 14), (45, 6), (60, 8)])
def _(t, r):
    k = {30: sp.Integer(1), 45: sp.sqrt(2), 60: sp.sqrt(3)}[t]
    v = r * k
    ltx = lambda q: f"${sp.latex(q)}$"
    L = 1.35 * r
    s = 0.58 * t
    pts = {"O": (0, 0), "a": (L, 0), "b": pol(L, t), "P": pol(r, s), "M": (0.62 * r, 0), "N": pol(0.6 * r, t)}
    f = geo_fig(pts, [seg("O", "a"), seg("O", "b"), seg("P", "M", color="accent"), seg("M", "N", color="accent"), seg("N", "P", color="accent"), seg("O", "P", dashed=True)], show=["O", "P", "M", "N"], height=200)
    return P(f"$O$ оройтой ${t}^\\circ$ өнцгийн дотор $P$ цэг авав, $OP = {r}$. $M$, $N$ цэг өнцгийн хоёр тал дээр тус тусдаа хөдөлнө (зураг). $PMN$ гурвалжны периметрийн хамгийн бага утгыг олоорой.", f"A point $P$ lies inside an angle of ${t}^\\circ$ with vertex $O$, and $OP = {r}$. The points $M$ and $N$ move along the two sides of the angle, as in the figure. Find the smallest possible perimeter of triangle $PMN$.",
             ltx(v), [(ltx(sp.Integer(2 * r)), "arith", ("$OP_1$ ба $OP_2$-ыг нэмжээ. Хэрэгтэй нь $P_1P_2$ хэрчим.", "That adds $OP_1$ and $OP_2$. The segment $P_1P_2$ is what is needed.")), (ltx(sp.Integer(r)), "arith", ("$P_1OP_2$ гурвалжныг зөв гурвалжин гэж үзжээ. $O$ орой дахь өнцгийг шалгаарай.", "Triangle $P_1OP_2$ was taken as equilateral. Check its angle at $O$.")), (ltx(r * sp.sqrt(2)), "arith", ("$P_1OP_2$ өнцгийг $90^\\circ$ гэж үзжээ.", "Angle $P_1OP_2$ was taken as $90^\\circ$.")), (ltx(r * sp.sqrt(3)), "arith", ("$P_1OP_2$ өнцгийг $120^\\circ$ гэж үзжээ.", "Angle $P_1OP_2$ was taken as $120^\\circ$."))],
             (f"$P$-г өнцгийн хоёр талын хувьд тэгш хэмээр хувиргаж $P_1$, $P_2$ цэг гаргая. $PM = P_1M$, $PN = P_2N$ тул периметр нь $P_1M + MN + NP_2$, хамгийн багадаа $P_1P_2$. $OP_1 = OP_2 = {r}$, $\\angle P_1OP_2 = 2 \\cdot {t}^\\circ = {2*t}^\\circ$, иймд $P_1P_2 = {sp.latex(v)}$.", f"Reflect $P$ across the two sides of the angle to get $P_1$ and $P_2$. $PM = P_1M$ and $PN = P_2N$, so the perimeter is $P_1M + MN + NP_2$, and it is at least $P_1P_2$. $OP_1 = OP_2 = {r}$ and $\\angle P_1OP_2 = 2 \\cdot {t}^\\circ = {2*t}^\\circ$, so $P_1P_2 = {sp.latex(v)}$."),
             ("$P$ цэгийг өнцгийн тал бүрийн хувьд тэгш хэмээр хувиргаарай.", "Reflect $P$ across each side of the angle."), [f"Eq(simplify(2*{r}**2-2*{r}**2*cos(2*{t}*pi/180)), ({v})**2)"], fig=f)


@Z.kind("figure", 4, [((6, 2), (2, 4), 10), ((7, 1), (5, 4), 13), ((5, 3), (3, 12), 17)])
def _(a, b, k):
    u, v = a[0] + b[0], a[1] + b[1]
    ok(u * u + v * v, k * k)
    x0 = Q(a[0]) - Q(a[1] * u, v)
    y0 = Q(v * a[0], u) - a[1]
    assert x0 > 0 and 0 < y0
    hi = max(*a, *b) + 1
    hi += hi % 2
    return P("Зурагт бильярдын ширээний булан координатын эхэд, хоёр хана нь $x$, $y$ тэнхлэгийн дагуу байна. $A$ цэгээс цохисон бөмбөг эхлээд $x$ тэнхлэгийн дагуух хананд, дараа нь $y$ тэнхлэгийн дагуух хананд ойгоод $B$ цэгт хүрэв. Бөмбөгийн хананд ирсэн ба ойсон зам ханатай тэнцүү өнцөг үүсгэнэ. Бөмбөгийн явсан замын уртыг олоорой.", "The corner of a billiard table is at the origin, and two of its walls lie along the $x$-axis and the $y$-axis, as in the figure. A ball hit from $A$ bounces first off the wall along the $x$-axis, then off the wall along the $y$-axis, and reaches $B$. It leaves a wall at the same angle at which it arrives. Find the length of its path.",
             n(k), [(rt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2), "arith", ("Энэ нь $A$, $B$ хоёрын шууд зай.", "That is the straight distance from $A$ to $B$.")), (rt((a[0] - b[0]) ** 2 + v * v), "arith", ("Зөвхөн нэг ойлтыг тооцжээ.", "Only one bounce was taken into account.")), (n(u + v), "arith", ("Замын хэвтээ ба босоо хэсгийг шууд нэмжээ. Эдгээр нь тэгш өнцөгт гурвалжны катетууд.", "The horizontal and vertical parts were simply added. They are the legs of a right triangle."))],
             (f"Замыг шулуун болгохын тулд $B$-г эхлээд $y$ тэнхлэгийн, дараа нь $x$ тэнхлэгийн хувьд хувиргана: $B'{pt(-b[0], -b[1])}$. Замын урт $AB' = \\sqrt{{{u}^2 + {v}^2}} = {k}$.", f"To straighten the path, reflect $B$ across the $y$-axis and then across the $x$-axis: $B'{pt(-b[0], -b[1])}$. The length of the path is $AB' = \\sqrt{{{u}^2 + {v}^2}} = {k}$."),
             ("Ойлт бүрийг тэгш хэмээр солиод замыг нэг шулуун хэрчим болгоорой.", "Replace each bounce by a reflection so that the path becomes one straight segment."), [f"Eq(sqrt(({a[0]}+{b[0]})**2+({a[1]}+{b[1]})**2), {k})"], fig=plane(x=(0, hi), y=(0, hi), points=[(*a, "A"), (*b, "B")]))


@Z.kind("multi-step", 4, [((6, 2),), ((-2, 4),), ((5, -3),)])
def _(c):
    a, b = c
    m = (Q(a + b, 2), Q(b - a, 2))
    q = rot(rot((3, 7), 90), 90, c)
    assert q == (2 * m[0] - 3, 2 * m[1] - 7)
    o1 = rot((0, 0), 90, c)
    return P(f"Дүрсийг эхлээд координатын эхийг тойруулан, дараа нь $P{pt(*c)}$ цэгийг тойруулан тус бүр цагийн зүүний эсрэг $90^\\circ$-аар эргүүлэв. Энэ хоёрыг нэг $180^\\circ$ эргүүлэлтээр сольж болно. Түүний төвийн координатыг олоорой.", f"A figure is turned about the origin, and the result is turned about the point $P{pt(*c)}$, each time through $90^\\circ$ counterclockwise. The two can be replaced by one rotation of $180^\\circ$. Find the coordinates of its centre.",
             p(m), [(p(Q(a, 2), Q(b, 2)), "arith", ("Хоёр төвийн дунд цэгийг авчээ. Нэг цэгийг хоёр удаа эргүүлж шалгаарай.", "That is halfway between the two centres. Turn an actual point to check.")), (p(Q(a - b, 2), Q(a + b, 2)), "order", ("Энэ нь эхлээд $P$-г тойруулан эргүүлсэн үеийн төв.", "That is the centre when the turn about $P$ comes first.")), (p(o1), "no-half", ("Энэ нь координатын эхийн очих цэг. Төв нь эх ба энэ цэгийн дунд байна.", "That is where the origin goes. The centre is halfway between the origin and this point."))],
             (f"Координатын эх эхний эргэлтэд байрандаа үлдэж, хоёр дахь эргэлтээр {p(o1)} цэгт очно. $180^\\circ$ эргэлтийн төв нь анхны цэг ба гарсан цэгийн дунд байна: {p(m)}.", f"The origin stays put in the first turn, and the second takes it to {p(o1)}. The centre of a half-turn is halfway between a point and its image: {p(m)}."),
             ("Тохиромжтой нэг цэг, жишээ нь координатын эх хаана очихыг олоорой.", "Follow one convenient point, for example the origin."), [f"Eq(({a}+({b}))/Integer(2), {S(m[0])})", f"Eq(2*({S(m[1])}), ({b})+(0-({a})))"])


@Z.kind("multi-step", 4, [(Q(3), (6, -3)), (Q(2), (-4, 6)), (Q(1, 2), (5, 3))])
def _(k, c):
    a, b = c
    r = 1 / k
    v = ((1 - r) * a, (1 - r) * b)
    return P(f"Дүрсийг координатын эх дээр төвтэй, ${rat(k)}$ коэффициенттэй гомотетээр хувиргаад, дараа нь $P{pt(a, b)}$ төвтэй, ${rat(r)}$ коэффициенттэй гомотетээр хувиргав. Үр дүн нь нэг параллель зөөлттэй адил. Зөөлтийн векторыг олоорой.", f"A figure is dilated from the origin with scale factor ${rat(k)}$, and the result is dilated from the point $P{pt(a, b)}$ with scale factor ${rat(r)}$. Together this is the same as one translation. Find the vector of that translation.",
             v_(*v), [(v_(0, 0), "arith", ("Дүрсийн хэмжээ буцаж ирсэн ч төвүүд нь өөр тул байрандаа ирэхгүй.", "The size is back to what it was, but the centres differ, so the figure does not return to its place.")), (v_(a, b), "arith", ("Дүрс хоёр төвийн хоорондох зайгаар шилжихгүй. Нэг цэгийг мөрдөж үзээрэй.", "The figure does not move by the step from one centre to the other. Follow a point.")), (v_((1 - k) * a, (1 - k) * b), "arith", ("Хоёр дахь гомотетийн коэффициентийн оронд эхнийхийг хэрэглэжээ.", "The first scale factor was used in place of the second."))],
             (f"Координатын эх эхний гомотетод байрандаа үлдэнэ. Хоёр дахьд $P$-ээс координатын эх хүртэлх шилжилт {v_(-a, -b)} нь ${rat(r)}$ дахин өөрчлөгдөж {v_(-r*a, -r*b)} болно. Иймд координатын эх {p(v)} цэгт очно, вектор нь {v_(*v)}.", f"The origin stays put in the first dilation. In the second, the step from $P$ to the origin, {v_(-a, -b)}, is multiplied by ${rat(r)}$ and becomes {v_(-r*a, -r*b)}. So the origin goes to {p(v)}, and the vector is {v_(*v)}."),
             ("Координатын эх хаана очихыг олоорой.", "Find where the origin goes."), pc(f"{a}+{S(r)}*(0-({a}))", f"{b}+{S(r)}*(0-({b}))", v))


@Z.kind("figure", 4, [((-3, 1), (1, 3), (4, -2)), ((2, 4), (-1, 1), (-4, 3)), ((-2, -3), (3, -1), (1, 4))])
def _(a, b, c):
    f = lambda q: rot(rot(rot(q, 180, a), 180, b), 180, c)
    x = (a[0] - b[0] + c[0], a[1] - b[1] + c[1])
    assert f(x) == x
    fits([x])
    alt = lambda u, v, w: (u[0] + v[0] - w[0], u[1] + v[1] - w[1])
    x1 = rot(x, 180, a)
    x2 = rot(x1, 180, b)
    return P("$X$ цэгийг зурагт өгсөн $A$ цэгийг, дараа нь $B$ цэгийг, эцэст нь $C$ цэгийг тойруулан тус бүр $180^\\circ$ эргүүлэхэд анхны байрандаа буцаж ирэв. $X$ цэгийн анхны координатыг олоорой.", "The point $X$ is turned about the point $A$ in the figure, then about $B$ and finally about $C$, through $180^\\circ$ each time. It is then back where it started. Find the starting coordinates of $X$.",
             p(x), [(p(alt(a, b, c)), "order", ("Цэгүүдийн дарааллыг сольжээ. Гурван эргэлтийг дарааллаар нь хийж шалгаарай.", "The points were used in the wrong order. Do the three turns in order to check.")), (p(alt(b, c, a)), "order", ("Цэгүүдийн дарааллыг сольжээ. Гурван эргэлтийг дарааллаар нь хийж шалгаарай.", "The points were used in the wrong order. Do the three turns in order to check.")), (p(Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3)), "arith", ("Гурван цэгийн дундаж нь энэ хувиргалтаар байрандаа үлдэхгүй.", "The average of the three points does not come back to its place."))],
             (f"$X$-ийг $A$, $B$, $C$-г тойруулан дараалан эргүүлбэл $2A - X$, $2B - 2A + X$, $2C - 2B + 2A - X$ болно. Энэ нь $X$-тэй тэнцүү тул $X = A - B + C$. Координатаар {p(x)}. Шалгавал {p(x)}, {p(x1)}, {p(x2)}, {p(x)}.", f"Turning $X$ about $A$, $B$ and $C$ in order gives $2A - X$, $2B - 2A + X$ and $2C - 2B + 2A - X$. This equals $X$, so $X = A - B + C$. In coordinates this is {p(x)}. Check: {p(x)}, {p(x1)}, {p(x2)}, {p(x)}."),
             ("$180^\\circ$ эргүүлэхэд төв нь дунд цэг болно. $X$-ийн координатыг үл мэдэгдэгчээр тэмдэглээрэй.", "In a half-turn the centre is the midpoint. Use letters for the coordinates of $X$."), pc(f"2*({c[0]})-(2*({b[0]})-(2*({a[0]})-({x[0]})))", f"2*({c[1]})-(2*({b[1]})-(2*({a[1]})-({x[1]})))", x), fig=plane(points=[(*a, "A"), (*b, "B"), (*c, "C")]))


PARTS = [A, B, C, D, E, G_, H, J, Z]
