# -*- coding: utf-8 -*-
"""Geometry · Coordinate geometry.

Skill: turn a figure into numbers and back: lengths by the distance formula,
middles and division points by averages, directions by slopes, sides and
special lines by y = mx + b, circles by (x-h)^2 + (y-k)^2 = r^2, and with
these find or prove a property of a triangle, a quadrilateral or a circle.
What goes wrong: a sign lost with a negative coordinate, d^2 left as d, the
two coordinates of a midpoint subtracted, only half of the perpendicular rule
used, a median taken for an altitude, h and k read with the wrong sign, r^2
read as r, a figure placed so that it is no longer general.
Can do it: choose the right tool for a triangle or circle on the grid, carry
three or four steps to an exact answer, and check a coordinate proof.
"""
import math

from sympy import factorint

from bank_kit import WHY, F, P, Part, Q, S, br, geo_fig, lin, note, par, plane, pt, rat, seg, sg, table

UNIT, PREFIX = "coordinate-geometry", "geo-co"
TITLE = ("Координатын геометр", "Coordinate Geometry")
BLURB = ("Зай, дундаж цэг, налалт, шулуун ба тойргийн тэгшитгэл, гурвалжны медиан, өндөр, төвийг координатаар олох, координатын баталгаа.",
         "Distance, midpoint and slope, equations of lines and circles, medians, altitudes and centres of triangles, and coordinate proofs.")
MASTERY = {
    "skill": ("Координатаар өгсөн дүрсийн урт, дундаж цэг, налалт, шулуун ба тойргийн тэгшитгэлийг олж, дүрсийн чанарыг тогтооно.",
              "Find lengths, midpoints, slopes and equations of lines and circles in a figure given by coordinates, and establish its properties."),
    "mistakes": [
        ("Сөрөг координатыг хасахдаа тэмдгийг алдах.", "Losing a sign when a negative coordinate is subtracted."),
        ("Квадратуудын нийлбэрийг зай гэж авах, язгуур авахаа мартах.", "Taking the sum of the squares for the distance and forgetting the root."),
        ("Дундаж цэгийг олохдоо координатыг нэмэхийн оронд хасах.", "Subtracting the coordinates instead of adding them for a midpoint."),
        ("Перпендикуляр шулууны налалтад зөвхөн тэмдгийг солих, эсвэл зөвхөн урвууг нь авах.", "Changing only the sign, or only flipping the fraction, for a perpendicular slope."),
        ("Медиан, өндөр, перпендикуляр биссектрисийг хооронд нь андуурах.", "Mixing up a median, an altitude and a perpendicular bisector."),
        ("Тойргийн тэгшитгэлээс төвийн тэмдгийг буруу унших, $r^2$-ийг $r$ гэж авах.", "Reading the centre of a circle with the wrong sign, or $r^2$ as $r$."),
    ],
    "canDo": ("Гурвалжин, дөрвөн өнцөгт, тойргийн бодлогод тохирох томьёог сонгон авч, хэд хэдэн алхмаар яг хариуг олж, координатын баталгааг шалгана.",
              "Pick the right formula for a triangle, a quadrilateral or a circle, reach an exact answer in several steps, and check a coordinate proof."),
}
WHY.update({
    "legs-added": ("Хэвтээ ба босоо зөрүүг шууд нэмжээ. Эхлээд квадрат зэрэгт дэвшүүлнэ.", "The horizontal and vertical gaps were simply added. Square them first."),
    "no-root": ("Энэ нь зайн квадрат. Квадрат язгуур аваагүй байна.", "That is the square of the distance. The root was not taken."),
    "coord-sign": ("Координатын тэмдгийг алджээ. Өгөгдөлд буцааж шалгаарай.", "The sign of a coordinate is wrong. Check it against the data."),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "not-halved": ("Хоёрт хуваахаа мартжээ.", "The division by two was forgotten."),
    "midpoint-subtracted": ("Координатуудыг хасжээ. Дундаж цэгт тэдгээрийг нэмж хагаслана.", "The coordinates were subtracted. For a midpoint add them and halve."),
    "only-sign": ("Зөвхөн тэмдгийг сольжээ. Бутархайг бас урвуулах ёстой.", "Only the sign was changed. The fraction must be flipped too."),
    "only-flip": ("Зөвхөн урвууг нь авчээ. Тэмдгийг бас солих ёстой.", "The fraction was only flipped. The sign must change too."),
    "parallel-taken": ("Налалтыг хэвээр авчээ. Тийм шулуун параллель болно.", "The slope was kept. That gives a parallel line."),
    "b-sign": ("Сул гишүүний тэмдгийг алджээ. Цэгийн координатыг орлуулж шалгаарай.", "The sign of the constant term is wrong. Put in a point to check."),
    "slope-sign": ("Налалтын тэмдгийг алджээ.", "The sign of the slope is wrong."),
    "centre-sign": ("Төвийн координатын тэмдгийг алджээ. $(x-h)^2 + (y-k)^2 = r^2$ хэлбэрт $h$, $k$-г хасдаг.", "The sign of the centre is wrong. In $(x-h)^2 + (y-k)^2 = r^2$ both $h$ and $k$ are subtracted."),
    "r-for-r2": ("Баруун талд $r$ биш, $r^2$ байна.", "The right-hand side is $r^2$, not $r$."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "order": ("Дараалал эсрэгээрээ байна.", "The order is reversed."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def w(p):
    return f"${pt(*p)}$"


def nm(L_, p):
    return f"${L_}{pt(*p)}$"


def two(p, q):
    return f"${pt(*p)},\\ {pt(*q)}$"


def Y(m, b):
    return f"$y = {lin(m, b)}$"


def add(p, q, k=1):
    return (Q(p[0]) + Q(k) * q[0], Q(p[1]) + Q(k) * q[1])


def mid(p, q):
    return (Q(p[0] + q[0]) / 2, Q(p[1] + q[1]) / 2)


def d2(p, q):
    return Q(p[0] - q[0]) ** 2 + Q(p[1] - q[1]) ** 2


def sl(p, q):
    return Q(q[1] - p[1]) / Q(q[0] - p[0])


def thru(m, p):
    """b of the line with slope m through p."""
    return Q(p[1]) - Q(m) * p[0]


def line(p, q):
    m = sl(p, q)
    return m, thru(m, p)


def cr(u, v):
    return u[0] * v[1] - u[1] * v[0]


def area(a, b, c):
    return abs(Q(cr(add(b, a, -1), add(c, a, -1)))) / 2


def rt(v):
    """The square root of a whole number in simplest form."""
    o, i = 1, 1
    for p, e in factorint(int(v)).items():
        o, i = o * p ** (e // 2), i * p ** (e % 2)
    return str(o) if i == 1 else f"{'' if o == 1 else o}\\sqrt{{{i}}}"


def py(v):
    return f"sqrt({int(v)})"


def rn(v):
    return f"${rt(v)}$"


def whole(v):
    r = math.isqrt(int(v))
    assert r * r == v, v
    return r


def gaps(p, q):
    """(q - p) squared, term by term."""
    sq = lambda v: f"{br(v)}^2" if v < 0 or Q(v).q == 1 else f"\\left({rat(v)}\\right)^2"
    return f"{sq(q[0] - p[0])} + {sq(q[1] - p[1])}"


def ds(p, q):
    """The distance formula written out."""
    v = d2(p, q)
    return f"\\sqrt{{{gaps(p, q)}}} = \\sqrt{{{v}}}" + (f" = {rt(v)}" if rt(v) != f"\\sqrt{{{v}}}" else "")


def D2(p, q):
    """sympy text of the squared distance."""
    return f"(({S(p[0])}-({S(q[0])}))**2+({S(p[1])}-({S(q[1])}))**2)"


def X2(a, b, c):
    """sympy text of twice the area of a triangle."""
    return f"Abs(({b[0]-a[0]})*({c[1]-a[1]})-({b[1]-a[1]})*({c[0]-a[0]}))"


def on(m, b, p):
    return f"Eq({S(m)}*({S(p[0])})+({S(b)}), {S(p[1])})"


def ct(v, c):
    return f"{v}^2" if c == 0 else f"({v} {sg(-Q(c))})^2"


def circ(c, r2):
    return f"${ct('x', c[0])} + {ct('y', c[1])} = {r2}$"


def fl(p):
    return tuple(float(t) for t in p[:2])


def rnd(c, r, k=72):
    return [(round(float(c[0]) + r * math.cos(2 * math.pi * i / k), 4), round(float(c[1]) + r * math.sin(2 * math.pi * i / k), 4)) for i in range(k + 1)]


def gr(pts=(), paths=(), x=(-6, 6), y=(-6, 6), **kw):
    """pts: {"A": (x, y)}; paths: strings of its letters ("ABCA") or lists of points."""
    pts = dict(pts)
    if any(p[0] == x[1] and p[1] == 0 for p in pts.values()):  # keep the letter off the axis name
        x = (x[0], x[1] + 1)
    pp = [[fl(pts[c]) for c in p] if isinstance(p, str) else [fl(q) for q in p] for p in paths]
    for q in [fl(p) for p in pts.values()] + [q for p in pp for q in p]:
        assert x[0] - 1e-6 <= q[0] <= x[1] + 1e-6 and y[0] - 1e-6 <= q[1] <= y[1] + 1e-6, ("off the grid", q)
    return plane(x=x, y=y, points=[(*fl(v), k) for k, v in pts.items()], paths=pp, **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр цэгийн хоорондох зай", "The distance between two points"),
         ("Хэвтээ ба босоо зөрүүг катет болгож, гипотенузыг олоорой. Язгуурыг хялбарчилна.", "Take the horizontal and vertical gaps as legs and find the hypotenuse. Simplify roots."),
         ("Зайн томьёогоор уртыг олж, өгсөн зайд байгаа цэгийг буцааж олох.", "Find lengths with the distance formula and find points at a given distance."),
         ("$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$", "$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$"))


@A.kind("figure", 1, [((-3, -2), (3, 6)), ((-6, 5), (6, 0)), ((-1, 5), (2, 1))])
def _(a, b):
    dx, dy, v = abs(b[0] - a[0]), abs(b[1] - a[1]), d2(a, b)
    return P("Зурагт $AB$ хэрчмийг өгөв. $AB$ хэрчмийн уртыг олоорой.", "The figure shows the segment $AB$. Find the length of $AB$.",
             rn(v), [(n(dx + dy), "legs-added"), (n(v), "no-root"), (n(max(dx, dy)), "halfway", ("Энэ нь зөвхөн нэг чиглэлийн зөрүү. Нөгөө зөрүүг бас тооцно.", "That is the gap in one direction only. The other gap counts too."))],
             (f"$A{pt(*a)}$, $B{pt(*b)}$. $AB = {ds(a, b)}$.",) * 2,
             ("$AB$-г гипотенуз болгосон, катетууд нь тэнхлэгүүдтэй параллель гурвалжин зураарай.", "Draw a right triangle with hypotenuse $AB$ and legs parallel to the axes."), [f"Eq({py(v)}**2, {D2(a, b)})", f"Eq({py(v)}, {whole(v)})"], fig=gr({"A": a, "B": b}, ["AB"]))


SEGS = [([(-5, 4), (0, 5)], [(1, 1), (5, 4)], [(-4, -4), (-2, 1)]), ([(-5, 0), (-1, 4)], [(-4, -4), (2, -3)], [(1, 0), (4, 5)]), ([(-5, 1), (1, 4)], [(0, 2), (5, -2)], [(-5, -5), (1, -3)])]


@A.kind("compare", 2, [0, 1, 2])
def _(i):
    s = dict(zip(("AB", "CD", "EF"), SEGS[i]))
    v = {k: d2(*p) for k, p in s.items()}
    g = sorted(v, key=lambda k: v[k])
    ch = lambda q: "$" + " < ".join(q) + "$"
    ex = ", ".join(f"${k} = \\sqrt{{{v[k]}}}$" for k in v)
    return P("Зурагт гурван хэрчим байна. $AB$, $CD$, $EF$ уртуудыг $<$ тэмдгээр холбож, багаас их рүү бичээрэй.", "The figure shows three segments. Write the lengths $AB$, $CD$ and $EF$ from least to greatest, joined with $<$.",
             ch(g), [(ch(g[::-1]), "order"), (ch([g[1], g[0], g[2]]), "arith", ("Эхний хоёр уртыг дахин жишээрэй. Нүд тоолох биш, квадратуудыг нэмнэ.", "Compare the first two lengths again. Add squares instead of counting grid steps.")), (ch([g[0], g[2], g[1]]), "arith", ("Сүүлийн хоёр уртыг дахин жишээрэй. Нүд тоолох биш, квадратуудыг нэмнэ.", "Compare the last two lengths again. Add squares instead of counting grid steps."))],
             (f"{ex}. Иймд {ch(g)}.", f"{ex}. So {ch(g)}."),
             ("Язгуурыг бодох шаардлагагүй, язгуур доорх тоог жишихэд хангалттай.", "There is no need to work out the roots. Compare the numbers under them."), [f"{D2(*s[g[0]])} < {D2(*s[g[1]])}", f"{D2(*s[g[1]])} < {D2(*s[g[2]])}"],
             fig=gr({k[j]: p[j] for k, p in s.items() for j in (0, 1)}, ["AB", "CD", "EF"]))


@A.kind("reverse", 2, [((2, 3), 5, "x"), ((5, -4), 13, "y"), ((-2, 1), 10, 4)])
def _(p, r, ln):
    if ln == "x":
        where, f, g, c, u = ("$x$ тэнхлэг дээр", "on the $x$-axis"), lambda t: (t, 0), p[1], p[0], "x"
    else:
        x0 = 0 if ln == "y" else ln
        where = ("$y$ тэнхлэг дээр", "on the $y$-axis") if ln == "y" else (f"$x = {ln}$ шулуун дээр", f"on the line $x = {ln}$")
        f, g, c, u = lambda t: (x0, t), p[0] - x0, p[1], "y"
    k = whole(r * r - g * g)
    return P(f"{nm('P', p)} цэгээс ${r}$ нэгж зайд, {where[0]} орших хоёр цэг бий. Хоёуланг нь бичээрэй.", f"There are two points {where[1]} at a distance of ${r}$ units from {nm('P', p)}. Write both.",
             two(f(c - k), f(c + k)), [(two(f(c - r), f(c + r)), "arith", (f"${r}$ нэгжийг шулууны дагуу хэмжжээ. $P$ цэг өөрөө энэ шулуун дээр байхгүй.", f"The ${r}$ units were measured along the line. But $P$ itself is not on it.")), (w(f(c + k)), "one-of-two"), (two(f(-c - k), f(-c + k)), "coord-sign", (f"$P$ цэгийн ${u}$ координат ${c}$. Тэмдгийг нь алджээ.", f"The ${u}$-coordinate of $P$ is ${c}$. Its sign was lost."))],
             (f"$P$-ээс энэ шулуун хүртэлх зай ${abs(g)}$. Нөгөө катетыг $t$ гэвэл ${abs(g)}^2 + t^2 = {r}^2$, $t = {k}$. Иймд ${u} = {c} - {k} = {c-k}$ ба ${u} = {c} + {k} = {c+k}$.", f"The distance from $P$ to that line is ${abs(g)}$. If the other leg is $t$, ${abs(g)}^2 + t^2 = {r}^2$ gives $t = {k}$. So ${u} = {c} - {k} = {c-k}$ and ${u} = {c} + {k} = {c+k}$."),
             (f"Гипотенуз ${r}$, нэг катет нь $P$-ээс шулуун хүртэлх зай.", f"The hypotenuse is ${r}$ and one leg is the distance from $P$ to the line."), [f"Eq({D2(p, f(t))}, {r}**2)" for t in (c - k, c + k)])


@A.kind("find-the-mistake", 2, [("Батын", "Bat", (-2, 1), (4, 9), "\\sqrt{(4 - 2)^2 + (9 - 1)^2} = 2\\sqrt{17}", "2\\sqrt{17}", 0), ("Солонгын", "Solongo", (1, -3), (-11, 2), "12^2 + 5^2 = 169", "169", 1), ("Тэмүүлэнгийн", "Temuulen", (3, -5), (-1, -2), "\\sqrt{4^2 + 3^2} = 4 + 3 = 7", "7", 2)])
def _(mn, en, a, b, wk, bad, i):
    v, dx, dy = d2(a, b), abs(b[0] - a[0]), abs(b[1] - a[1])
    fix = [("Хэвтээ зөрүү $4 - (-2) = 6$ байх ёстой.", "The horizontal gap should be $4 - (-2) = 6$."), ("Энэ нь зайн квадрат. Язгуур авах ёстой.", "This is the square of the distance. The root must be taken."), ("Нийлбэрийн язгуур нь язгууруудын нийлбэртэй тэнцдэггүй.", "The root of a sum is not the sum of the roots.")][i]
    return P(f"{nm('P', a)} ба {nm('Q', b)} цэгийн хоорондох зайг олох {mn} бодолт буруу: ${wk}$. Зөв зайг олоорой.", f"{en} worked out the distance between {nm('P', a)} and {nm('Q', b)} like this: ${wk}$. This is wrong. Find the correct distance.",
             rn(v), [(f"${bad}$", ["coord-sign", "no-root", "legs-added"][i], (f"Энэ нь {mn} буруу хариу. {fix[0]}", f"That is {en}'s wrong answer. {fix[1]}")), (n(dx + dy), "legs-added"), (n(v), "no-root"), (n(max(dx, dy)), "halfway", ("Энэ нь зөвхөн нэг чиглэлийн зөрүү.", "That is the gap in one direction only."))],
             (f"{fix[0]} $PQ = {ds(a, b)}$.", f"{fix[1]} $PQ = {ds(a, b)}$."),
             ("Алхам бүрийг зайн томьёотой тулгаарай.", "Compare each step with the distance formula."), [f"Eq({py(v)}**2, {D2(a, b)})", f"Eq({py(v)}, {whole(v)})"])


@A.kind("multi-step", 3, [((-2, -3), (4, 3), "y"), ((-2, 4), (3, 1), "x"), ((5, -2), (-3, 4), "y")])
def _(a, b, ax):
    i = 1 if ax == "y" else 0
    o = 1 - i
    f = (lambda t: (0, t)) if i else (lambda t: (t, 0))
    s = lambda p: p[0] ** 2 + p[1] ** 2
    t = Q(s(b) - s(a), 2 * (b[i] - a[i]))
    k, c = line(a, b)
    PT = "(0,\\ y)" if i else "(x,\\ 0)"
    sq = lambda p: (f"{par(p[0])}^2 + (y {sg(-p[1])})^2" if i else f"(x {sg(-p[0])})^2 + {par(p[1])}^2")
    return P(f"Зурагт $A$ ба $B$ цэг байна. ${ax}$ тэнхлэг дээр тэдгээрээс ижил зайд байх цэгийн координатыг олоорой.", f"The figure shows the points $A$ and $B$. Find the coordinates of the point on the ${ax}$-axis that is equally far from them.",
             w(f(t)), [(w(f(mid(a, b)[i])), "halfway", (f"$AB$-ийн дундаж цэгийн нэг координатыг авчээ. Дундаж цэг өөрөө ${ax}$ тэнхлэг дээр байхгүй.", f"This takes one coordinate of the midpoint of $AB$. The midpoint itself is not on the ${ax}$-axis.")), (w(f(-t)), "coord-sign"), (w(f(c if i else -c / k)), "halfway", ("Энэ цэг $AB$ шулуун дээр байгаа ч $A$, $B$ хүртэлх зай нь тэнцүү биш.", "That point is on the line $AB$, but its distances from $A$ and $B$ are not equal.")), (w(f(t + 3)), "arith")],
             (f"$A{pt(*a)}$, $B{pt(*b)}$. Цэгийг ${PT}$ гэе. Зайн квадратууд тэнцүү: ${sq(a)} = {sq(b)}$. Эндээс ${ax} = {rat(t)}$.", f"$A{pt(*a)}$ and $B{pt(*b)}$. Let the point be ${PT}$. The squared distances are equal: ${sq(a)} = {sq(b)}$. So ${ax} = {rat(t)}$."),
             ("Үл мэдэгдэх координатыг үсгээр тэмдэглээд, хоёр зайн квадратыг тэнцүүлээрэй.", "Use a letter for the unknown coordinate and set the two squared distances equal."), [f"Eq({D2(a, f(t))}, {D2(b, f(t))})"], fig=gr({"A": a, "B": b}))


@A.kind("modelling", 2, [((1, 1), (5, 4), 100), ((1, 7), (9, 1), 150), ((2, 0), (7, 12), 200)])
def _(a, b, u):
    dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
    r = whole(d2(a, b))
    M = lambda t: (f"${t}$ м", f"${t}$ m")
    s = dx + dy - r
    return P(f"Зураг дээрх нэг нэгж нь ${u}$ м. Гудамжууд зөвхөн торны шугамын дагуу байна. Дрон $A$-аас $B$ хүртэл шулуун ниснэ, хүргэгч гудамжаар хамгийн дөт замаар явна. Дроны зам хэдэн метрээр богино вэ?", f"One unit on the plan is ${u}$ m. Streets run only along the grid lines. A drone flies straight from $A$ to $B$, and a courier takes the shortest way along the streets. By how many metres is the drone's path shorter?",
             M(s * u), [(M(r * u), "halfway", ("Энэ нь дроны зам өөрөө. Хоёр замын зөрүүг олно.", "That is the drone's own path. Find the difference of the two.")), (M((dx + dy) * u), "halfway", ("Энэ нь хүргэгчийн зам. Хоёр замын зөрүүг олно.", "That is the courier's path. Find the difference of the two.")), (M(s), "arith", ("Энэ нь нэгжээр гарсан зөрүү. Метрт шилжүүлээрэй.", "That is the difference in units. Change it to metres."))],
             (f"Гудамжаар ${dx} + {dy} = {dx+dy}$ нэгж, шулуунаар $\\sqrt{{{dx}^2 + {dy}^2}} = {r}$ нэгж. Зөрүү ${dx+dy} - {r} = {s}$ нэгж буюу ${s} \\cdot {u} = {s*u}$ м.", f"Along the streets it is ${dx} + {dy} = {dx+dy}$ units, straight it is $\\sqrt{{{dx}^2 + {dy}^2}} = {r}$ units. The difference is ${dx+dy} - {r} = {s}$ units, or ${s} \\cdot {u} = {s*u}$ m."),
             ("Хоёр замыг эхлээд нэгжээр олоорой.", "Find both paths in units first."), [f"Eq(({dx}+{dy}-sqrt({D2(a, b)}))*{u}, {s*u})"], fig=gr({"A": a, "B": b}, x=(0, 12 if b[1] == 12 else 10), y=(0, 12 if b[1] == 12 else 8)))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дундаж цэг ба хэрчмийг хуваах", "Midpoints and dividing a segment"),
         ("Дундаж цэгт координатыг нэмж хагаслана. $x$ ба $y$-ийг тусад нь бодоорой.", "For a midpoint add the coordinates and halve. Treat $x$ and $y$ separately."),
         ("Дундаж цэг, төгсгөлийн цэг, хэрчмийг өгсөн харьцаагаар хуваах цэгийг олох.", "Find midpoints, missing endpoints and points that divide a segment in a given ratio."),
         ("$M = \\left(\\frac{x_1 + x_2}{2},\\ \\frac{y_1 + y_2}{2}\\right)$, $B = 2M - A$.", "$M = \\left(\\frac{x_1 + x_2}{2},\\ \\frac{y_1 + y_2}{2}\\right)$, $B = 2M - A$."))


def avg(a, b):
    return f"\\left({F(f'{a[0]} + {par(b[0])}', 2)},\\ {F(f'{a[1]} + {par(b[1])}', 2)}\\right) = {pt(*mid(a, b))}"


@B.kind("figure", 1, [((-5, -2), (1, -3), (4, 3)), ((-5, 2), (-1, -4), (2, -1)), ((-3, -4), (4, -2), (5, 5))])
def _(a, b, c):
    d = add(add(a, c), b, -1)
    m = mid(a, c)
    return P("Зурагт $ABCD$ параллелограмм байна. Диагоналиудын огтлолцлын цэгийн координатыг олоорой.", "The figure shows the parallelogram $ABCD$. Find the coordinates of the point where its diagonals meet.",
             w(m), [(w(add(a, c)), "not-halved"), (w(mid(c, (-a[0], -a[1]))), "midpoint-subtracted"), (w(mid(a, b)), "halfway", ("Энэ нь $AB$ талын дундаж цэг. $AC$ диагоналийг аваарай.", "That is the midpoint of the side $AB$. Use the diagonal $AC$."))],
             (f"Параллелограммын диагоналиуд дундаж цэгээрээ огтлолцоно. $A{pt(*a)}$, $C{pt(*c)}$ тул ${avg(a, c)}$.", f"The diagonals of a parallelogram meet at their midpoints. $A{pt(*a)}$ and $C{pt(*c)}$ give ${avg(a, c)}$."),
             ("Параллелограммын диагоналиуд бие биеэ хэрхэн хуваадаг вэ?", "How do the diagonals of a parallelogram cut each other?"), [f"Eq(2*({S(m[i])}), {a[i]}+({c[i]}))" for i in (0, 1)] + [f"Eq(2*({S(m[i])}), {b[i]}+({S(d[i])}))" for i in (0, 1)], fig=gr({"A": a, "B": b, "C": c, "D": d}, ["ABCDA"]))


@B.kind("find-the-mistake", 1, [((-3, 8), (7, 2), 0), ((-6, 1), (2, 7), 1), ((4, -2), (8, 6), 2)])
def _(a, b, i):
    m = mid(a, b)
    sub = (Q(b[0] - a[0], 2), Q(b[1] - a[1], 2))
    tot = add(a, b)
    bad = [sub, tot, (Q(a[0] + a[1], 2), Q(b[0] + b[1], 2))][i]
    say = [("Координатуудыг нэмэхийн оронд хассан.", "The coordinates were subtracted instead of added."), ("Нийлбэрийг хагаслаагүй.", "The sums were not halved."), ("Нэг цэгийн $x$, $y$-ийг хооронд нь нэмсэн. $x$-ийг $x$-тэй, $y$-ийг $y$-тэй нэмнэ.", "The $x$ and $y$ of one point were added together. Add $x$ to $x$ and $y$ to $y$.")][i]
    return P(f"{nm('A', a)} ба {nm('B', b)} цэг өгөв. Анужин $AB$-ийн дундаж цэгийг {w(bad)} гэж олсон нь буруу. Зөв дундаж цэгийг бичээрэй.", f"The points are {nm('A', a)} and {nm('B', b)}. Anujin found {w(bad)} as the midpoint of $AB$, which is wrong. Write the correct midpoint.",
             w(m), [(w(bad), ["midpoint-subtracted", "not-halved", "arith"][i], ("Энэ нь Анужингийн буруу хариу. " + say[0], "That is Anujin's wrong answer. " + say[1])), (w(sub), "midpoint-subtracted"), (w(tot), "not-halved"), (w(m[::-1]), "order", ("$x$ ба $y$ координатын байрыг сольжээ.", "The $x$ and $y$ coordinates are swapped."))],
             (f"{say[0]} Зөв нь ${avg(a, b)}$.", f"{say[1]} The right working is ${avg(a, b)}$."),
             ("Дундаж цэг хоёр төгсгөлөөс ижил зайд байгаа эсэхийг шалгаарай.", "Check whether the point is equally far from both ends."), [f"Eq(2*({S(m[j])}), {a[j]}+({b[j]}))" for j in (0, 1)] + [f"Ne({S(bad[0])}, {S(m[0])})"])


@B.kind("reverse", 2, [(4, 5, (-1, 1)), (-2, -3, (2, 3)), (-5, 8, (3, -1))])
def _(y1, x2, m):
    a, b = 2 * m[0] - x2, 2 * m[1] - y1
    return P(f"$M{pt(*m)}$ нь $A(a,\\ {y1})$ ба $B({x2},\\ b)$ цэгийг холбосон хэрчмийн дундаж цэг. $(a,\\ b)$ эрэмбэлсэн хосыг бичээрэй.", f"$M{pt(*m)}$ is the midpoint of the segment joining $A(a,\\ {y1})$ and $B({x2},\\ b)$. Write the ordered pair $(a,\\ b)$.",
             w((a, b)), [(w((Q(m[0] + x2, 2), Q(m[1] + y1, 2))), "midpoint-subtracted", ("$M$ ба мэдэж байгаа тоог дунджилжээ. $M$ өөрөө дундаж нь.", "This averages $M$ with the known number. But $M$ is the average already.")), (w((m[0] - x2, m[1] - y1)), "not-halved", ("$M$-ийн координатыг эхлээд $2$-оор үржүүлэх ёстой.", "The coordinates of $M$ must first be multiplied by $2$.")), (w((2 * m[0] + x2, 2 * m[1] + y1)), "coord-sign", ("Мэдэж байгаа координатыг нэмжээ. Хасах ёстой.", "The known coordinate was added. It must be subtracted.")), (w((b, a)), "order", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped."))],
             (f"$\\frac{{a {sg(x2)}}}{{2}} = {m[0]}$ тул $a = {a}$. $\\frac{{{y1} + b}}{{2}} = {m[1]}$ тул $b = {b}$.", f"$\\frac{{a {sg(x2)}}}{{2}} = {m[0]}$ gives $a = {a}$, and $\\frac{{{y1} + b}}{{2}} = {m[1]}$ gives $b = {b}$."),
             ("$x$ координатуудад нэг, $y$ координатуудад нэг тэгшитгэл бичээрэй.", "Write one equation for the $x$-coordinates and one for the $y$-coordinates."), [f"Eq(({a}+({x2}))/Integer(2), {m[0]})", f"Eq(({b}+({y1}))/Integer(2), {m[1]})"])


@B.kind("figure", 2, [((-5, -2), (4, 4), 2, 1), ((-4, 5), (6, 0), 2, 3), ((5, -5), (-3, -1), 1, 3)])
def _(a, b, p, q):
    u = add(b, a, -1)
    Z, R_ = add(a, u, Q(p, p + q)), add(a, u, Q(q, p + q))
    fr = F(p, p + q)
    st = lambda i: f"{a[i]} + {fr} \\cdot {par(u[i])} = {rat(Z[i])}"
    return P(f"$P$ цэг зураг дээрх $AB$ хэрчим дээр $AP : PB = {p} : {q}$ байхаар оршино. $P$ цэгийн координатыг олоорой.", f"Point $P$ lies on the segment $AB$ in the figure so that $AP : PB = {p} : {q}$. Find the coordinates of $P$.",
             w(Z), [(w(R_), "order", ("$P$-г $B$ талаас нь тоолжээ. $AP$ нь эхний хэсэг.", "That counts from the $B$ end. $AP$ is the first part.")), (w(mid(a, b)), "halfway", ("Энэ нь дундаж цэг. Хоёр хэсэг тэнцүү биш.", "That is the midpoint, but the two parts are not equal.")), (w(add(a, u, Q(p, q))), "arith", (f"$AP$ нь $AB$-ээс ${rat(Q(p, q))}$ дахин урт биш, $AB$-ийн ${fr}$ хэсэг." if q == 1 else f"$AP$ нь бүх хэрчмийн ${rat(Q(p, q))}$ биш, ${fr}$ хэсэг.", f"$AP$ is ${fr}$ of the whole segment, not ${rat(Q(p, q))}$ of it."))],
             (f"$AP$ нь $AB$-ийн ${fr}$ хэсэг. $A$-аас $B$ хүртэл $x$-ийн өөрчлөлт {n(u[0])}, $y$-ийн өөрчлөлт {n(u[1])}. Иймд $P$-ийн $x = {st(0)}$, $y = {st(1)}$.", f"$AP$ is ${fr}$ of $AB$. From $A$ to $B$, $x$ changes by {n(u[0])} and $y$ changes by {n(u[1])}. So $P$ has $x = {st(0)}$ and $y = {st(1)}$."),
             (f"$AB$-г ${p+q}$ тэнцүү хэсэгт хуваагаад $A$-аас ${p}$ хэсэг яваарай.", f"Cut $AB$ into ${p+q}$ equal parts and go ${p}$ of them from $A$."), [f"Eq({q*q}*{D2(a, Z)}, {p*p}*{D2(Z, b)})", f"Eq({D2(a, Z)}*{(p+q)**2}, {p*p}*{D2(a, b)})"], fig=gr({"A": a, "B": b}, ["AB"]))


@B.kind("modelling", 2, [((-5, -1), (-3, 2), (2, 3)), ((4, 5), (2, 1), (-2, -1)), ((-2, -5), (-4, -1), (-1, 4))])
def _(p, a, b):
    q = add(add(a, a), p, -1)
    r = add(add(b, b), q, -1)
    j = lambda s, m, e: f"2 \\cdot {par(m[0])} - {par(s[0])} = {e[0]}$, $2 \\cdot {par(m[1])} - {par(s[1])} = {e[1]}"
    return P("Зураг дээрх $P$ цэгээс мэлхий $A$ чулууг давж үсрээд нөгөө талд нь яг тийм зайд буув, өөрөөр хэлбэл $A$ нь үсрэлтийн дундаж цэг. Дараа нь $B$ чулууг мөн ийм маягаар давж үсрэв. Мэлхий эцэст нь буусан цэгийн координатыг олоорой.", "A frog jumps from $P$ over the stone $A$ in the figure and lands just as far on its other side, so $A$ is the midpoint of the jump. Then it jumps over the stone $B$ in the same way. Find the coordinates of the point where it lands in the end.",
             w(r), [(w(q), "halfway", ("Энэ нь эхний үсрэлтийн дараах цэг.", "That is the point after the first jump.")), (w(add(add(b, b), p, -1)), "halfway", ("$P$-ээс шууд $B$-г давжээ. Эхлээд $A$-г давна.", "This jumps over $B$ straight from $P$. The jump over $A$ comes first.")), (w(add(p, add(a, b, -1), 2)), "order", ("Чулуунуудын дарааллыг сольжээ.", "The stones were taken in the wrong order."))],
             (f"Эхний үсрэлт: ${j(p, a, q)}$, буусан цэг ${pt(*q)}$. Хоёр дахь: ${j(q, b, r)}$, буусан цэг ${pt(*r)}$.", f"First jump: ${j(p, a, q)}$, landing at ${pt(*q)}$. Second jump: ${j(q, b, r)}$, landing at ${pt(*r)}$."),
             ("Үсрэлт бүрт нэг төгсгөл ба дундаж цэгийг мэднэ.", "For each jump you know one end and the midpoint."), [f"Eq({p[i]}+({S(q[i])}), 2*({a[i]}))" for i in (0, 1)] + [f"Eq({S(q[i])}+({S(r[i])}), 2*({b[i]}))" for i in (0, 1)], fig=gr({"P": p, "A": a, "B": b}))


@B.kind("figure", 2, [((-4, -1), (-1, 3), (5, 4)), ((1, 5), (-5, 2), (-3, -4)), ((-2, -4), (4, -3), (5, 3))])
def _(a, b, c):
    d = add(add(a, c), b, -1)
    m = mid(a, c)
    return P("Зурагт $ABCD$ параллелограммын $A$, $B$, $C$ орой байна. $D$ оройн координатыг олоорой.", "The figure shows the vertices $A$, $B$ and $C$ of the parallelogram $ABCD$. Find the coordinates of the vertex $D$.",
             w(d), [(w(add(add(a, b), c, -1)), "order", ("Энэ цэг өөр параллелограмм өгнө: тэнд $AC$ нь диагональ биш, тал болно.", "That point gives another parallelogram, in which $AC$ is a side and not a diagonal.")), (w(add(add(b, c), a, -1)), "order", ("Энэ цэгээр $ABDC$ параллелограмм гарна. Оройн дарааллыг хараарай.", "That point gives the parallelogram $ABDC$. Look at the order of the vertices.")), (w(m), "halfway", ("Энэ нь диагоналиудын огтлолцлын цэг.", "That is where the diagonals meet."))],
             (f"$AC$-ийн дундаж цэг ${pt(*m)}$ нь $BD$-ийн ч дундаж цэг. $D = (2 \\cdot {br(m[0])} - {par(b[0])},\\ 2 \\cdot {br(m[1])} - {par(b[1])}) = {pt(*d)}$.", f"The midpoint ${pt(*m)}$ of $AC$ is also the midpoint of $BD$. $D = (2 \\cdot {br(m[0])} - {par(b[0])},\\ 2 \\cdot {br(m[1])} - {par(b[1])}) = {pt(*d)}$."),
             ("$AC$ ба $BD$ диагональ нэг дундаж цэгтэй.", "The diagonals $AC$ and $BD$ have the same midpoint."), [f"Eq({a[i]}+({c[i]}), {b[i]}+({S(d[i])}))" for i in (0, 1)], fig=gr({"A": a, "B": b, "C": c}, ["ABC"]))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Налалт ба шулууны чиглэл", "Slope and direction"),
         ("Параллель бол налалт тэнцүү. Перпендикуляр бол бутархайг урвуулж, тэмдгийг солино.", "Parallel means equal slopes. Perpendicular means flip the fraction and change the sign."),
         ("Налалтаар шулуун ба талуудын параллель, перпендикуляр эсэхийг тогтоох.", "Use slopes to decide whether lines and sides are parallel or perpendicular."),
         ("Параллель: $m_1 = m_2$. Перпендикуляр: $m_1 \\cdot m_2 = -1$.", "Parallel: $m_1 = m_2$. Perpendicular: $m_1 \\cdot m_2 = -1$."))


@C.kind("stripped-drill", 1, [((-4, -1), (2, 3)), ((-3, 4), (1, -4)), ((-2, 5), (5, 3))])
def _(a, b):
    m = sl(a, b)
    f = f"{F(f'{b[1]} - {par(a[1])}', f'{b[0]} - {par(a[0])}')} = {rat(m)}"
    return P("Зураг дээрх $AB$ шулуунд перпендикуляр шулууны налалтыг олоорой.", "Find the slope of a line perpendicular to the line $AB$ in the figure.",
             n(-1 / m), [(n(m), "parallel-taken"), (n(-m), "only-sign"), (n(1 / m), "only-flip")],
             (f"$AB$-ийн налалт ${f}$. Урвуулж тэмдгийг солиход ${rat(-1/m)}$.", f"The slope of $AB$ is ${f}$. Flip it and change the sign: ${rat(-1/m)}$."),
             ("Эхлээд $AB$-ийн налалтыг зургаас олоорой.", "First find the slope of $AB$ from the figure."), [f"Eq(Rational({b[1]-a[1]}, {b[0]-a[0]})*({S(-1/m)}), -1)"], fig=gr({"A": a, "B": b}, lines=[line(a, b)]))


ROWS = [([("2", "-\\frac{1}{2}", 1), ("\\frac{2}{3}", "-\\frac{2}{3}", 1), ("\\frac{3}{4}", "0.75", 0), ("-5", "\\frac{1}{5}", 1)], 2, ("$\\frac{2}{3} \\cdot \\left(-\\frac{2}{3}\\right) = -\\frac{4}{9}$ нь $-1$ биш", "$\\frac{2}{3} \\cdot \\left(-\\frac{2}{3}\\right) = -\\frac{4}{9}$ is not $-1$"), "Ne(Rational(2,3)*Rational(-2,3), -1)"),
        ([("-\\frac{6}{4}", "-1.5", 0), ("\\frac{5}{2}", "-0.4", 1), ("-\\frac{1}{3}", "3", 1), ("\\frac{4}{5}", "\\frac{5}{4}", 1)], 4, ("$\\frac{4}{5} \\cdot \\frac{5}{4} = 1$ нь $-1$ биш", "$\\frac{4}{5} \\cdot \\frac{5}{4} = 1$ is not $-1$"), "Ne(Rational(4,5)*Rational(5,4), -1)"),
        ([("0.2", "\\frac{1}{2}", 0), ("-\\frac{7}{3}", "\\frac{3}{7}", 1), ("1", "-1", 1), ("-\\frac{4}{6}", "-\\frac{2}{3}", 0)], 1, ("$0.2 = \\frac{1}{5}$ нь $\\frac{1}{2}$ биш", "$0.2 = \\frac{1}{5}$ is not $\\frac{1}{2}$"), "Ne(Rational(1,5), Rational(1,2))")]


@C.kind("find-the-mistake", 1, [0, 1, 2])
def _(i):
    rows, bad, why, chk = ROWS[i]
    T = lambda h: table(h, [[f"${j+1}$", f"${a}$", f"${b}$", "$\\perp$" if o else "$\\parallel$"] for j, (a, b, o) in enumerate(rows)])
    fb = lambda j: (f"${j}$-р мөр зөв. " + ("Налалтуудын үржвэр $-1$." if rows[j - 1][2] else "Хоёр налалт тэнцүү."), f"Row ${j}$ is right. " + ("The product of the slopes is $-1$." if rows[j - 1][2] else "The two slopes are equal."))
    return P(f"Хүснэгтийн мөр бүрт хоёр өөр шулууны $m_1$, $m_2$ налалт ба байршлыг бичжээ. Нэг мөр нь буруу. Тэр мөрийн дугаарыг бичээрэй.{T(['Мөр', '$m_1$', '$m_2$', 'Байршил'])}", f"Each row of the table gives the slopes $m_1$ and $m_2$ of two different lines and says how the lines lie. One row is wrong. Write its number.{T(['Row', '$m_1$', '$m_2$', 'Position'])}",
             n(bad), [(n(j), "arith", fb(j)) for j in range(1, 5) if j != bad],
             (f"${bad}$-р мөрөнд {why[0]}. Бусад мөр зөв.", f"In row ${bad}$, {why[1]}. The other rows are right."),
             ("Параллель бол тэнцүү эсэхийг, перпендикуляр бол үржвэрийг шалгаарай.", "For parallel lines check equality, for perpendicular lines check the product."), [chk])


@C.kind("reverse", 2, [((-1, 2), (3, 4), (5, None)), ((-3, 1), (1, -5), (2, -1)), ((-4, -2), (4, 4), (None, -4))])
def _(a, b, c):
    m = sl(a, b)
    if None not in c:
        g = lambda t: c[0] + (5 - c[1]) / t
        k = g(m)
        eq = f"{F(f'5 - {par(c[1])}', f'k - {c[0]}')} = {rat(m)}"
        return P(f"{nm('A', a)}, {nm('B', b)}, {nm('C', c)}, $D(k,\\ 5)$ цэг өгөв. $AB \\parallel CD$ байх $k$-г олоорой.", f"The points are {nm('A', a)}, {nm('B', b)}, {nm('C', c)} and $D(k,\\ 5)$. Find $k$ if $AB \\parallel CD$.",
                 n(k), [(n(g(-1 / m)), "arith", ("Перпендикуляр шулууны налалтыг авчээ. Параллель шулуунд налалт тэнцүү.", "The perpendicular slope was used. Parallel lines have equal slopes.")), (n(g(-m)), "slope-sign"), (n(c[0] + (5 - c[1]) * m), "arith", ("$y$-ийн зөрүүг налалтаар үржүүлжээ. Хуваах ёстой.", "The change in $y$ was multiplied by the slope. It must be divided."))],
                 (f"$AB$-ийн налалт ${rat(m)}$. ${eq}$, $k - {c[0]} = {rat(k-c[0])}$, $k = {rat(k)}$.", f"The slope of $AB$ is ${rat(m)}$. ${eq}$ gives $k - {c[0]} = {rat(k-c[0])}$, so $k = {rat(k)}$."),
                 ("$CD$-ийн налалтыг $k$-гаар илэрхийлээрэй.", "Write the slope of $CD$ in terms of $k$."), [f"Eq(({b[1]-a[1]})*({S(k)}-({c[0]})), ({b[0]-a[0]})*(5-({c[1]})))"])
    if c[1] is None:
        g = lambda t: b[1] + t * (c[0] - b[0])
        C_, eq = f"C({c[0]},\\ k)", f"{F(f'k - {b[1]}', f'{c[0]} - {b[0]}')} = {rat(-1/m)}"
    else:
        g = lambda t: b[0] + (c[1] - b[1]) / t
        C_, eq = f"C(k,\\ {c[1]})", f"{F(f'{c[1]} - {b[1]}', f'k - {b[0]}')} = {rat(-1/m)}"
    k = g(-1 / m)
    z = tuple(k if t is None else t for t in c)
    return P(f"{nm('A', a)}, {nm('B', b)}, ${C_}$ цэг өгөв. $\\angle ABC = 90^\\circ$ байх $k$-г олоорой.", f"The points are {nm('A', a)}, {nm('B', b)} and ${C_}$. Find $k$ if $\\angle ABC = 90^\\circ$.",
             n(k), [(n(g(m)), "parallel-taken", ("Энэ $k$-д $A$, $B$, $C$ нэг шулуун дээр оршино.", "With this $k$ the points $A$, $B$ and $C$ lie on one line.")), (n(g(-m)), "only-sign"), (n(g(1 / m)), "only-flip")],
             (f"$AB$-ийн налалт ${rat(m)}$ тул $BC$-ийн налалт ${rat(-1/m)}$. ${eq}$, эндээс $k = {rat(k)}$.", f"The slope of $AB$ is ${rat(m)}$, so the slope of $BC$ is ${rat(-1/m)}$. ${eq}$ gives $k = {rat(k)}$."),
             ("$AB$ ба $BC$ перпендикуляр. $BC$-ийн налалт хэд байх ёстой вэ?", "$AB$ and $BC$ are perpendicular. What must the slope of $BC$ be?"), [f"Eq(({a[0]-b[0]})*({S(z[0])}-({b[0]}))+({a[1]-b[1]})*({S(z[1])}-({b[1]})), 0)"])


PENT = [((-5, -4), (1, -3), (2, 2), (-2, 4), (-4, 0)), ((-3, -2), (1, -5), (4, -1), (1, 5), (-5, 4)), ((3, 2), (-2, 3), (-5, -4), (-1, -5), (5, -2))]


@C.kind("figure", 3, [0, 1, 2])
def _(i):
    v, L_ = PENT[i], "ABCDE"
    nx = lambda j: (j + 1) % 5
    dot = [(v[j - 1][0] - v[j][0]) * (v[nx(j)][0] - v[j][0]) + (v[j - 1][1] - v[j][1]) * (v[nx(j)][1] - v[j][1]) for j in range(5)]
    assert dot.count(0) == 1, dot
    j = dot.index(0)
    near = sorted((t for t in range(5) if t != j), key=lambda t: abs(dot[t]) / math.sqrt(d2(v[t], v[t - 1]) * d2(v[t], v[nx(t)])))
    m1, m2 = sl(v[j - 1], v[j]), sl(v[j], v[nx(j)])
    fb = lambda t: (f"${L_[t]}$ оройд нийлэх хоёр талын налалт ${rat(sl(v[t-1], v[t]))}$ ба ${rat(sl(v[t], v[nx(t)]))}$. Үржвэр нь $-1$ биш.", f"The two sides that meet at ${L_[t]}$ have slopes ${rat(sl(v[t-1], v[t]))}$ and ${rat(sl(v[t], v[nx(t)]))}$. Their product is not $-1$.")
    p, q = L_[j - 1] + L_[j], L_[j] + L_[nx(j)]
    return P("Зураг дээрх $ABCDE$ таван өнцөгтийн яг нэг өнцөг тэгш. Налалтаар шалгаж, тэгш өнцгийн оройн үсгийг бичээрэй.", "Exactly one angle of the pentagon $ABCDE$ in the figure is a right angle. Check with slopes and write the letter of its vertex.",
             f"${L_[j]}$", [(f"${L_[t]}$", "arith", fb(t)) for t in near[:3]],
             (f"${p}$-ийн налалт ${rat(m1)}$, ${q}$-ийн налалт ${rat(m2)}$. ${br(m1)} \\cdot {br(m2)} = -1$.", f"The slope of ${p}$ is ${rat(m1)}$ and the slope of ${q}$ is ${rat(m2)}$. ${br(m1)} \\cdot {br(m2)} = -1$."),
             ("Таван талын налалтыг бүгдийг нь олж, хөрш хоёр бүрийг нь үржүүлээрэй.", "Find all five slopes and multiply each pair of neighbours."), [f"Eq({S(m1)}*({S(m2)}), -1)"] + [f"Ne({S(sl(v[t-1], v[t]))}*({S(sl(v[t], v[nx(t)]))}), -1)" for t in near], fig=gr(dict(zip(L_, v)), ["ABCDEA"]))


TANG = [((-3, 1), 45, "1", "4", "4", [("1", "halfway", ("Энэ нь $A$ цэгийн $y$. Шулуун $y$ тэнхлэг хүртэл өссөн.", "That is the $y$ of $A$. The line rises before it reaches the $y$-axis.")), ("-2", "slope-sign", 0), ("3", "halfway", 1)]),
        ((-2, 1), 60, "\\sqrt{3}", "1 + 2\\sqrt{3}", "1+2*sqrt(3)", [("1 + \\frac{2\\sqrt{3}}{3}", "arith", ("$\\tan 30^\\circ$-ийг авчээ. $x$ тэнхлэгтэй үүсгэх өнцөг $60^\\circ$.", "This uses $\\tan 30^\\circ$. The angle with the $x$-axis is $60^\\circ$.")), ("1 - 2\\sqrt{3}", "slope-sign", 0), ("2\\sqrt{3}", "halfway", 1)]),
        ((-3, 2), 30, "\\frac{\\sqrt{3}}{3}", "2 + \\sqrt{3}", "2+sqrt(3)", [("2 + 3\\sqrt{3}", "arith", ("$\\tan 60^\\circ$-ийг авчээ. $x$ тэнхлэгтэй үүсгэх өнцөг $30^\\circ$.", "This uses $\\tan 60^\\circ$. The angle with the $x$-axis is $30^\\circ$.")), ("2 - \\sqrt{3}", "slope-sign", 0), ("\\sqrt{3}", "halfway", 1)])]


@C.kind("multi-step", 3, [0, 1, 2])
def _(i):
    a, t, M, val, sy, wr = TANG[i]
    fb = [("Шулуун буурч байгаа мэт бодсон. Энэ шулуун баруун тийш өсдөг.", "This treats the line as falling, but it rises."), ("Энэ нь зөвхөн өсөлт. $A$ цэгийн $y$-г нэмнэ.", "That is only the rise. Add the $y$ of $A$.")]
    k = -a[0]
    return P(f"Баруун тийш өсдөг шулуун {nm('A', a)} цэгийг дайрч, $x$ тэнхлэгтэй ${t}^\\circ$ өнцөг үүсгэнэ. Энэ шулуун $y$ тэнхлэгийг огтлох цэгийн $y$ координатын яг утгыг олоорой.", f"A line that rises to the right passes through {nm('A', a)} and makes an angle of ${t}^\\circ$ with the $x$-axis. Find the exact $y$-coordinate of the point where it crosses the $y$-axis.",
             f"${val}$", [(f"${z}$", g, fb[f] if isinstance(f, int) else f) for z, g, f in wr],
             (f"Налалт нь өсөлт ба гүйлтийн харьцаа тул $m = \\tan {t}^\\circ = {M}$. $y$ тэнхлэг хүртэл гүйлт ${k}$ тул $y = {a[1]} + {k} \\cdot {M} = {val}$.", f"Slope is rise over run, so $m = \\tan {t}^\\circ = {M}$. The run to the $y$-axis is ${k}$, so $y = {a[1]} + {k} \\cdot {M} = {val}$."),
             ("Налалтын гурвалжинд өнцгийн тангенс юутай тэнцүү вэ?", "In the slope triangle, what is the tangent of the angle equal to?"), [f"Eq(simplify({a[1]}+{k}*tan(pi*{t}/180)-({sy})), 0)"])


ASN = [("Хоёр шулуун перпендикуляр бол тэдгээрийн налалтын үржвэр $-1$ байна.", "If two lines are perpendicular, the product of their slopes is $-1$.", 1, "Ихэнх хосод үнэн. Харин хэвтээ ба босоо шулуун перпендикуляр мөртөө босоо шулууны налалт тодорхойгүй.", "It is true for most pairs. But a horizontal and a vertical line are perpendicular, and the slope of the vertical one is undefined.",
        [("Хэвтээ ба босоо шулууны тохиолдлыг шалгаарай.", "Test a horizontal and a vertical line."), ("$2$ ба $-\\frac{1}{2}$ налалттай шулуунуудыг шалгаарай.", "Test lines with slopes $2$ and $-\\frac{1}{2}$.")], ["Eq(2*Rational(-1,2), -1)"]),
       ("Гурвалжны хоёр талын налалт $\\frac{a}{b}$ ба $-\\frac{b}{a}$ ($a$, $b$ эерэг) бол тэр гурвалжин тэгш өнцөгт байна.", "If two sides of a triangle have slopes $\\frac{a}{b}$ and $-\\frac{b}{a}$, with $a$ and $b$ positive, the triangle is right-angled.", 0, "Налалтын үржвэр $\\frac{a}{b} \\cdot \\left(-\\frac{b}{a}\\right) = -1$ тул энэ хоёр тал перпендикуляр.", "The product of the slopes is $\\frac{a}{b} \\cdot \\left(-\\frac{b}{a}\\right) = -1$, so these two sides are perpendicular.",
        [("Үржвэр нь $a$, $b$-ээс хамаарах уу?", "Does the product depend on $a$ and $b$?"), ("$a = 2$, $b = 1$ гэж шалгаарай.", "Test $a = 2$ and $b = 1$.")], ["Eq(simplify((a/b)*(-b/a)), -1)"]),
       ("Гурвалжны гурван талын налалт гурвуулаа эерэг бол тэр гурвалжин тэгш өнцөгт байна.", "If all three sides of a triangle have positive slopes, the triangle is right-angled.", 2, "Тэгш өнцөг үүсэхэд хоёр талын налалтын үржвэр $-1$ байх ёстой. Эерэг хоёр тооны үржвэр сөрөг болохгүй.", "For a right angle the slopes of two sides must have product $-1$. The product of two positive numbers is never negative.",
        [("Эерэг налалттай хоёр шулуун перпендикуляр байж болох уу?", "Can two lines with positive slopes be perpendicular?"), ("Эерэг хоёр тооны үржвэр $-1$ болж чадах уу?", "Can the product of two positive numbers be $-1$?")], ["Symbol('p', positive=True)*Symbol('q', positive=True) > 0"])]


@C.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, k, wm, we, fb, chk = ASN[i]
    opt = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    rest = [q for j, q in enumerate(opt) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариунаас нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of these: “always”, “sometimes”, “never”.",
             opt[k], [(rest[0], "arith", fb[0]), (rest[1], "arith", fb[1]), (("зураг дээрх уртаас хамаарна", "depends on the lengths in the figure"), "arith", ("Налалт уртаас хамаардаггүй.", "Slope does not depend on length."))],
             (wm, we), ("Энгийн ба онцгой тохиолдлыг хоёуланг нь шалгаарай.", "Test both an ordinary case and a special one."), chk)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дүрсийг координатаар таних", "Recognising figures from coordinates"),
         ("Урт хэрэгтэй бол зайн, чиглэл хэрэгтэй бол налалтын томьёог ашиглана.", "Use distance for lengths and slope for directions."),
         ("Гурвалжин, дөрвөн өнцөгтийн төрөл, талбай, медиан ба өндрийн уртыг координатаар олох.", "Find the type, the area, and the lengths of medians and altitudes of a figure on the grid."),
         ("Нүдээр бүү таамаглаарай. Урт, налалтыг тоогоор шалгаарай.", "Do not trust the eye. Check lengths and slopes with numbers."))


@D.kind("compare", 2, [((-4, -3), (4, -1), (0, 2)), ((-5, 0), (1, -4), (3, -1)), ((-4, -2), (4, -1), (-1, 3))])
def _(a, b, c):
    s = {"AB": d2(a, b), "BC": d2(b, c), "CA": d2(c, a)}
    g = sorted(s, key=lambda k: s[k])
    e = s[g[0]] + s[g[1]] - s[g[2]]
    N = [("мохоо", "obtuse"), ("тэгш", "right"), ("хурц", "acute")]
    k = 0 if e < 0 else 1 if e == 0 else 2
    sign = "<=>"[k]
    cmp_ = f"{s[g[0]]} + {s[g[1]]} = {s[g[0]]+s[g[1]]}" + ("" if e == 0 else f" {sign} {s[g[2]]}")
    fb = (f"Талуудын квадрат ${s[g[0]]}$, ${s[g[1]]}$, ${s[g[2]]}$. Жижиг хоёрынх нь нийлбэрийг томтой нь жишээрэй.", f"The squares of the sides are ${s[g[0]]}$, ${s[g[1]]}$ and ${s[g[2]]}$. Compare the sum of the smaller two with the largest.")
    ex = "$AB^2 = {}$, $BC^2 = {}$, $CA^2 = {}$.".format(*s.values())
    return P("Зурагт $ABC$ гурвалжин байна. Хамгийн том өнцөг хурц, тэгш, мохоо гурвын аль нь вэ? Талуудын квадратыг бодож шалгаад нэг үгээр бичээрэй.", "The figure shows triangle $ABC$. Is its largest angle acute, right or obtuse? Check with the squares of the sides and answer with one word.",
             N[k], [(q, "arith", fb) for j, q in enumerate(N) if j != k] + [(("тогтоох боломжгүй", "cannot be decided"), "arith", ("Гурван тал мэдэгдвэл гурвалжин бүрэн тодорхойлогдоно.", "Three sides determine the triangle completely."))],
             (f"{ex} ${cmp_}$ тул хамгийн том өнцөг {N[k][0]}.", f"{ex} ${cmp_}$, so the largest angle is {N[k][1]}."),
             ("Хамгийн том өнцөг хамгийн урт талын эсрэг байна. Пифагорын теоремыг бодоорой.", "The largest angle is opposite the longest side. Think of the Pythagorean theorem."),
             [f"Eq(sign({D2(a, b)}+{D2(b, c)}+{D2(c, a)} - 2*Max({D2(a, b)}, {D2(b, c)}, {D2(c, a)})), {k-1})"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@D.kind("figure", 2, [((-3, -2), (2, -1), (3, 4), "rh"), ((0, -4), (3, -1), (-1, 3), "re"), ((-2, -3), (3, -1), (1, 3), "pa")])
def _(a, b, c, t):
    d = add(add(a, c), b, -1)
    m1, m2, u, v = sl(a, b), sl(b, c), d2(a, b), d2(b, c)
    N = {"pa": ("параллелограмм", "parallelogram"), "re": ("тэгш өнцөгт", "rectangle"), "rh": ("ромб", "rhombus"), "sq": ("квадрат", "square")}
    assert (u == v) == (t == "rh") and (m1 * m2 == -1) == (t == "re")
    notright = (f"Хөрш талуудын налалт ${rat(m1)}$ ба ${rat(m2)}$. Үржвэр нь $-1$ биш тул тэгш өнцөг байхгүй.", f"The slopes of neighbouring sides are ${rat(m1)}$ and ${rat(m2)}$. Their product is not $-1$, so there is no right angle.")
    noteq = (f"Хөрш талуудын урт тэнцүү биш: $\\sqrt{{{u}}}$ ба $\\sqrt{{{v}}}$.", f"The neighbouring sides are not equal: $\\sqrt{{{u}}}$ and $\\sqrt{{{v}}}$.")
    f = {"pa": ("Энэ нь үнэн ч хамгийн тодорхой нэр биш. Хөрш талуудыг жишээрэй.", "That is true, but it is not the most exact name. Compare neighbouring sides."), "re": notright, "rh": noteq, "sq": noteq if t == "re" else notright}
    end = {"pa": ("Хөрш талууд тэнцүү ч биш, перпендикуляр ч биш.", "Neighbouring sides are neither equal nor perpendicular."), "re": ("Хөрш талууд перпендикуляр боловч тэнцүү биш.", "Neighbouring sides are perpendicular but not equal."), "rh": ("Хөрш талууд тэнцүү боловч перпендикуляр биш.", "Neighbouring sides are equal but not perpendicular.")}[t]
    return P("Зурагт $ABCD$ дөрвөн өнцөгт байна. Талуудын урт ба налалтыг шалгаад дараах нэрсээс хамгийн тодорхойг нь бичээрэй: параллелограмм, тэгш өнцөгт, ромб, квадрат.", "The figure shows the quadrilateral $ABCD$. Check the lengths and slopes of its sides and write its most exact name: parallelogram, rectangle, rhombus or square.",
             N[t], [(N[k], "arith", f[k]) for k in ("sq", "pa", "rh", "re") if k != t],
             (f"Эсрэг талууд параллель. $AB$-ийн налалт ${rat(m1)}$, урт $\\sqrt{{{u}}}$. $BC$-ийн налалт ${rat(m2)}$, урт $\\sqrt{{{v}}}$. {end[0]}", f"Opposite sides are parallel. $AB$ has slope ${rat(m1)}$ and length $\\sqrt{{{u}}}$. $BC$ has slope ${rat(m2)}$ and length $\\sqrt{{{v}}}$. {end[1]}"),
             ("Хөрш хоёр талын уртыг, дараа нь налалтыг жишээрэй.", "Compare the lengths of two neighbouring sides, then their slopes."), [f"{'Eq' if u == v else 'Ne'}({D2(a, b)}, {D2(b, c)})", f"{'Eq' if t == 're' else 'Ne'}({S(m1)}*({S(m2)}), -1)", f"Eq({D2(a, b)}, {D2(c, d)})"], fig=gr({"A": a, "B": b, "C": c, "D": d}, ["ABCDA"]))


LINES = [(((-2, -1), (4, 1), (3, 4), (-3, 2)), [("$AB = \\sqrt{6^2 + 2^2} = 2\\sqrt{10}$",) * 2, ("$BC = \\sqrt{(-1)^2 + 3^2} = \\sqrt{10}$",) * 2, ("$AB$-ийн налалт $\\frac{4 - (-2)}{1 - (-1)} = 3$", "slope of $AB$: $\\frac{4 - (-2)}{1 - (-1)} = 3$"), ("$BC$-ийн налалт $\\frac{4 - 1}{3 - 4} = -3$", "slope of $BC$: $\\frac{4 - 1}{3 - 4} = -3$")], 3,
          ("Өсөлт, гүйлтийн байрыг сольжээ. $AB$-ийн налалт $\\frac{1 - (-1)}{4 - (-2)} = \\frac{1}{3}$.", "Rise and run are swapped. The slope of $AB$ is $\\frac{1 - (-1)}{4 - (-2)} = \\frac{1}{3}$."), ["Eq(Rational(1+1, 4+2), Rational(1,3))", "Eq((4+2)**2+(1+1)**2, (2*sqrt(10))**2)", "Eq((3-4)**2+(4-1)**2, 10)", "Eq(Rational(4-1, 3-4), -3)"]),
         (((-3, 0), (1, -2), (5, 2), (1, 4)), [("$AC$-ийн дундаж цэг $\\left(\\frac{-3 + 5}{2},\\ \\frac{0 + 2}{2}\\right) = (1,\\ 1)$", "midpoint of $AC$: $\\left(\\frac{-3 + 5}{2},\\ \\frac{0 + 2}{2}\\right) = (1,\\ 1)$"), ("$BD$-ийн дундаж цэг $\\left(\\frac{1 + 1}{2},\\ \\frac{2 + 4}{2}\\right) = (1,\\ 3)$", "midpoint of $BD$: $\\left(\\frac{1 + 1}{2},\\ \\frac{2 + 4}{2}\\right) = (1,\\ 3)$"), ("$AB^2 = 4^2 + (-2)^2 = 20$",) * 2, ("$BC^2 = 4^2 + 4^2 = 32$",) * 2], 2,
          ("$B$ цэгийн $y$ координат $-2$. $BD$-ийн дундаж цэг $\\left(\\frac{1 + 1}{2},\\ \\frac{-2 + 4}{2}\\right) = (1,\\ 1)$.", "The $y$-coordinate of $B$ is $-2$. The midpoint of $BD$ is $\\left(\\frac{1 + 1}{2},\\ \\frac{-2 + 4}{2}\\right) = (1,\\ 1)$."), ["Eq(Rational(-2+4,2), 1)", "Eq(Rational(-3+5,2), 1)", "Eq((1+3)**2+(-2)**2, 20)", "Eq((5-1)**2+(2+2)**2, 32)"]),
         (((1, -1), (4, 1), (2, 4)), [("$AB^2 = 3^2 + 2^2 = 13$",) * 2, ("$BC^2 = (-2)^2 + 3^2 = 13$",) * 2, ("$CA^2 = (-1)^2 + (-5)^2 = 26$",) * 2, ("$13 + 13 = 26$ тул $\\angle A = 90^\\circ$", "$13 + 13 = 26$, so $\\angle A = 90^\\circ$")], 4,
          ("Тэгш өнцөг гипотенузын эсрэг байна. Гипотенуз нь $CA$ тул $\\angle B = 90^\\circ$.", "The right angle is opposite the hypotenuse. The hypotenuse is $CA$, so $\\angle B = 90^\\circ$."), ["Eq((4-1)**2+(1+1)**2, 13)", "Eq((2-4)**2+(4-1)**2, 13)", "Eq((1-2)**2+(-1-4)**2, 26)", "Eq((1-4)*(2-4)+(-1-1)*(4-1), 0)"])]


@D.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    v, rows, bad, why, chk = LINES[i]
    T = lambda k: table([("Мөр", "Line")[k], ("Бодолт", "Working")[k]], [[f"${j+1}$", r[k]] for j, r in enumerate(rows)])
    pts = ", ".join(nm(L_, p) for L_, p in zip("ABCD", v))
    return P(f"{pts} цэг өгөв. Номингийн бодолтын нэг мөр буруу. Тэр мөрийн дугаарыг бичээрэй.{T(0)}", f"The points are {pts}. One line of Nomin's working is wrong. Write its number.{T(1)}",
             n(bad), [(n(j), "arith", (f"${j}$-р мөр зөв. Координатуудыг тавьж шалгаарай.", f"Line ${j}$ is right. Put in the coordinates and check.")) for j in range(1, 5) if j != bad],
             (f"${bad}$-р мөр буруу. {why[0]}", f"Line ${bad}$ is wrong. {why[1]}"),
             ("Мөр бүрийг өгөгдсөн цэгүүдээс өөрөө дахин бодоорой.", "Work out each line again from the given points."), chk)


@D.kind("figure", 3, [((-4, -3), (5, -1), (1, 4)), ((-5, 2), (0, -4), (4, 5)), ((-3, -5), (4, 0), (-2, 5))])
def _(a, b, c):
    xs, ys = [p[0] for p in (a, b, c)], [p[1] for p in (a, b, c)]
    W_, H_ = max(xs) - min(xs), max(ys) - min(ys)
    t = [Q(abs((p[0] - q[0]) * (p[1] - q[1])), 2) for p, q in ((a, b), (b, c), (c, a))]
    s = W_ * H_ - sum(t)
    assert s == area(a, b, c)
    k = lambda v: f"{float(v):g}"
    N_ = lambda v: f"${k(v)}$"
    return P("Зураг дээрх $ABC$ гурвалжны талбайг олоорой. Торны нэг нүдний талбай $1$ кв нэгж.", "Find the area of triangle $ABC$ in the figure. One grid square has area $1$ square unit.",
             N_(s), [(N_(W_ * H_), "halfway", ("Энэ нь гурвалжныг багтаасан тэгш өнцөгтийн талбай. Булангийн гурвалжнуудыг хасна.", "That is the area of the rectangle around the triangle. Take away the corner triangles.")), (N_(sum(t)), "halfway", ("Энэ нь хасах ёстой булангийн гурвалжнуудын талбай.", "That is the area of the corner triangles to be taken away.")), (N_(Q(W_ * H_, 2)), "arith", ("Тэгш өнцөгтийн хагас биш. Гурвалжны аль ч тал тэгш өнцөгтийн тал дээр оршихгүй байна.", "It is not half of the rectangle. No side of the triangle lies along a side of the rectangle."))],
             (f"Гурвалжныг ${W_} \\times {H_}$ тэгш өнцөгтөд багтаавал талбай нь ${W_*H_}$. Булангийн гурван тэгш өнцөгт гурвалжны талбай ${' + '.join(map(k, t))} = {k(sum(t))}$. ${W_*H_} - {k(sum(t))} = {k(s)}$.", f"Put the triangle inside a ${W_} \\times {H_}$ rectangle of area ${W_*H_}$. The three right triangles in the corners have area ${' + '.join(map(k, t))} = {k(sum(t))}$. ${W_*H_} - {k(sum(t))} = {k(s)}$."),
             ("Гурвалжны гадуур талууд нь тэнхлэгүүдтэй параллель тэгш өнцөгт зураарай.", "Draw a rectangle around the triangle with sides parallel to the axes."), [f"Eq({X2(a, b, c)}/2, {S(s)})"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@D.kind("multi-step", 2, [((-5, -3), (3, -1), (2, 2)), ((-4, 5), (2, 1), (4, -2)), ((-1, -4), (5, 0), (-4, 1))])
def _(a, b, c):
    m = mid(a, b)
    v = d2(c, m)
    assert v.q == 1
    side = lambda s: (f"Энэ нь ${s}$ талын урт. Медиан $AB$-ийн дундаж цэгт очно.", f"That is the side ${s}$. The median goes to the midpoint of $AB$.")
    return P("Зураг дээрх $ABC$ гурвалжны $C$ оройгоос татсан медианы уртын яг утгыг олоорой.", "Find the exact length of the median of triangle $ABC$ in the figure, drawn from the vertex $C$.",
             rn(v), [(n(v), "no-root"), (rn(d2(c, b)), "halfway", side("CB")), (rn(d2(c, a)), "halfway", side("CA")), (rn(d2(a, m)), "halfway", ("Энэ нь $AB$ талын хагас.", "That is half of the side $AB$."))],
             (f"$AB$-ийн дундаж цэг $M{pt(*m)}$. $CM = {ds(m, c)}$.", f"The midpoint of $AB$ is $M{pt(*m)}$. $CM = {ds(m, c)}$."),
             ("Медиан оройг эсрэг талын дундаж цэгтэй холбоно.", "A median joins a vertex to the midpoint of the opposite side."), [f"Eq(4*({v}), ({a[0]+b[0]}-2*({c[0]}))**2+({a[1]+b[1]}-2*({c[1]}))**2)"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@D.kind("multi-step", 3, [((-4, -2), (4, 4), (-4, 3)), ((-5, 1), (-1, -2), (3, 5)), ((-6, -1), (6, 4), (0, -5))])
def _(a, b, c):
    s, L2 = area(a, b, c), d2(a, b)
    L_ = whole(L2)
    h = 2 * s / L_
    assert 0 < (c[0] - a[0]) * (b[0] - a[0]) + (c[1] - a[1]) * (b[1] - a[1]) < L2
    return P("Зураг дээрх $ABC$ гурвалжны $C$ оройгоос $AB$ талд татсан өндрийн уртыг олоорой.", "Find the length of the altitude of triangle $ABC$ in the figure from the vertex $C$ to the side $AB$.",
             n(h), [(n(h / 2), "not-halved", ("Талбайг $AB$-д шууд хуваажээ. $S = \\frac{1}{2} \\cdot AB \\cdot h$ тул $2S$-ийг хуваана.", "The area was divided by $AB$ directly. Since $S = \\frac{1}{2} \\cdot AB \\cdot h$, divide $2S$.")), (n(s), "halfway", ("Энэ нь гурвалжны талбай.", "That is the area of the triangle.")), (n(L_), "halfway", ("Энэ нь $AB$ талын урт.", "That is the length of the side $AB$."))],
             (f"Гурвалжныг тэгш өнцөгтөд багтааж талбайг олбол $S = {rat(s)}$. $AB = {ds(a, b)}$. $h = \\frac{{2S}}{{AB}} = {F(rat(2*s), L_)} = {rat(h)}$.", f"With a rectangle around the triangle, $S = {rat(s)}$. $AB = {ds(a, b)}$. $h = \\frac{{2S}}{{AB}} = {F(rat(2*s), L_)} = {rat(h)}$."),
             ("Талбай ба $AB$-ийн уртыг тусад нь олоорой.", "Find the area and the length of $AB$ separately."), [f"Eq({X2(a, b, c)}/sqrt({D2(a, b)}), {S(h)})"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Гурвалжны шулуунуудын тэгшитгэл", "Equations of lines in a triangle"),
         ("Шулууны дайрах цэг ба налалтыг олоод $y = mx + b$ гэж бичнэ.", "Find a point of the line and its slope, then write $y = mx + b$."),
         ("Медиан, өндөр, перпендикуляр биссектрисийн тэгшитгэлийг бичих.", "Write the equations of medians, altitudes and perpendicular bisectors."),
         ("Медиан: орой ба дундаж цэг. Өндөр: орой ба перпендикуляр налалт. Перпендикуляр биссектрис: дундаж цэг ба перпендикуляр налалт.", "Median: a vertex and a midpoint. Altitude: a vertex and the perpendicular slope. Perpendicular bisector: the midpoint and the perpendicular slope."))


def sub_b(m, p):
    """b = y - m x written out."""
    return f"b = {rat(p[1])} - {br(m)} \\cdot {br(p[0])} = {rat(thru(m, p))}"


@E.kind("figure", 2, [((-4, -2), (2, -4), (1, 5)), ((-5, 3), (1, 5), (4, -2)), ((0, -5), (6, -1), (-3, 1))])
def _(a, b, c):
    M = mid(a, b)
    m, k = line(c, M)
    pm = -1 / sl(a, b)
    return P("Зураг дээрх $ABC$ гурвалжны $C$ оройгоос татсан медианыг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "Write the equation of the line that contains the median from the vertex $C$ of triangle $ABC$ in the figure, in the form $y = mx + b$.",
             Y(m, k), [(Y(pm, thru(pm, c)), "arith", ("Энэ нь $C$ оройгоос татсан өндрийг агуулсан шулуун. Медиан дундаж цэгийг дайрна.", "That is the line of the altitude from $C$. A median passes through a midpoint.")), (Y(m, -k), "b-sign"), (Y(-m, thru(-m, c)), "slope-sign")],
             (f"$AB$-ийн дундаж цэг $M{pt(*M)}$. $C{pt(*c)}$ ба $M$-ийг дайрсан шулууны налалт $m = {rat(m)}$, ${sub_b(m, c)}$. {Y(m, k)}.", f"The midpoint of $AB$ is $M{pt(*M)}$. The line through $C{pt(*c)}$ and $M$ has slope $m = {rat(m)}$ and ${sub_b(m, c)}$. {Y(m, k)}."),
             ("Медиан $AB$ талыг хаана огтлох вэ?", "Where does the median meet the side $AB$?"), [on(m, k, c), on(m, k, M)], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@E.kind("figure", 2, [((-4, -3), (2, 0), (-1, 4)), ((-3, 4), (3, 2), (-1, -4)), ((-2, -4), (4, 0), (-2, 5))])
def _(a, b, c):
    s, M = sl(a, b), mid(a, b)
    m = -1 / s
    k = thru(m, c)
    return P("Зураг дээрх $ABC$ гурвалжны $C$ оройгоос татсан өндрийг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "Write the equation of the line that contains the altitude from the vertex $C$ of triangle $ABC$ in the figure, in the form $y = mx + b$.",
             Y(m, k), [(Y(m, thru(m, M)), "arith", ("Энэ нь $AB$-ийн перпендикуляр биссектрис. Өндөр $C$ оройг дайрна.", "That is the perpendicular bisector of $AB$. The altitude passes through $C$.")), (Y(s, thru(s, c)), "parallel-taken"), (Y(1 / s, thru(1 / s, c)), "only-flip"), (Y(-s, thru(-s, c)), "only-sign")],
             (f"$AB$-ийн налалт ${rat(s)}$ тул өндрийн налалт $m = {rat(m)}$. $C{pt(*c)}$ цэгээс ${sub_b(m, c)}$. {Y(m, k)}.", f"The slope of $AB$ is ${rat(s)}$, so the altitude has slope $m = {rat(m)}$. The point $C{pt(*c)}$ gives ${sub_b(m, c)}$. {Y(m, k)}."),
             ("Өндөр $AB$ талд перпендикуляр бөгөөд $C$-г дайрна.", "The altitude is perpendicular to $AB$ and passes through $C$."), [on(m, k, c), f"Eq({S(m)}*({S(s)}), -1)"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@E.kind("recall", 2, [((-3, 1), (5, 5)), ((-4, 3), (2, 1)), ((-1, -4), (5, 0))])
def _(a, c):
    s, M = sl(a, c), mid(a, c)
    m = -1 / s
    k = thru(m, M)
    return P("$ABCD$ ромбын $A$ ба $C$ орой зурагт байна. $BD$ диагоналийг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "The figure shows the vertices $A$ and $C$ of the rhombus $ABCD$. Write the equation of the line that contains the diagonal $BD$, in the form $y = mx + b$.",
             Y(m, k), [(Y(*line(a, c)), "halfway", ("Энэ нь $AC$ диагоналийг агуулсан шулуун.", "That is the line of the diagonal $AC$.")), (Y(m, thru(m, a)), "arith", ("Налалт зөв. Гэвч $BD$ нь $A$-г биш, $AC$-ийн дундаж цэгийг дайрна.", "The slope is right. But $BD$ passes through the midpoint of $AC$, not through $A$.")), (Y(1 / s, thru(1 / s, M)), "only-flip"), (Y(-s, thru(-s, M)), "only-sign")],
             (f"Ромбын диагоналиуд перпендикуляр бөгөөд дундаж цэгээрээ огтлолцоно. $AC$-ийн налалт ${rat(s)}$, дундаж цэг ${pt(*M)}$. Иймд $m = {rat(m)}$, ${sub_b(m, M)}$, {Y(m, k)}.", f"The diagonals of a rhombus are perpendicular and meet at their midpoints. $AC$ has slope ${rat(s)}$ and midpoint ${pt(*M)}$. So $m = {rat(m)}$, ${sub_b(m, M)}$ and {Y(m, k)}."),
             ("Ромбын диагоналийн хоёр чанарыг санаарай.", "Recall two properties of the diagonals of a rhombus."), [on(m, k, M), f"Eq({S(m)}*({S(s)}), -1)"], fig=gr({"A": a, "C": c}, ["AC"]))


@E.kind("compare", 3, [((-5, -2), (3, 0), (1, 5), (3, 2)), ((-4, -1), (2, -3), (1, 4), (3, 1)), ((-3, -4), (5, 0), (-1, 4), (-2, 2))])
def _(a, b, c, l):
    M, s = mid(a, b), sl(a, b)
    md, al = l[0] * M[0] + l[1] == M[1], l[0] * s == -1
    assert l[0] * c[0] + l[1] == c[1]
    N = {(1, 0): ("медиан", "median"), (0, 1): ("өндөр", "altitude"), (1, 1): ("хоёулаа", "both"), (0, 0): ("аль нь ч биш", "neither")}
    k = (int(md), int(al))
    dm = (f"$AB$-ийн дундаж цэг ${pt(*M)}$ шулуун дээр {'байна' if md else 'байхгүй'}", f"The midpoint ${pt(*M)}$ of $AB$ is {'on' if md else 'not on'} the line")
    da = (f"${br(l[0])} \\cdot {br(s)} = {rat(l[0]*s)}$ тул шулуун $AB$-д перпендикуляр {'байна' if al else 'биш'}", f"${br(l[0])} \\cdot {br(s)} = {rat(l[0]*s)}$, so the line is {'' if al else 'not '}perpendicular to $AB$")
    ex = (f"{dm[0]}. {da[0]}.", f"{dm[1]}. {da[1]}.")
    fb = lambda q: (ex if (q[0] != k[0]) == (q[1] != k[1]) else (dm[0] + ".", dm[1] + ".") if q[0] != k[0] else (da[0] + ".", da[1] + "."))
    return P(f"Зурагт $ABC$ гурвалжин ба $C$ оройг дайрсан {Y(*l)} шулуун байна. Энэ шулуун дээр $C$-ээс татсан медиан, өндрийн аль нь оршдог вэ? «Медиан», «өндөр», «хоёулаа», «аль нь ч биш» гэсэн хариунаас нэгийг бичээрэй.", f"The figure shows triangle $ABC$ and the line {Y(*l)} through its vertex $C$. Does the line contain the median or the altitude from $C$? Answer with one of these: “median”, “altitude”, “both”, “neither”.",
             N[k], [(v, "arith", fb(q)) for q, v in N.items() if q != k], ex,
             ("$AB$-ийн дундаж цэг ба налалтыг тус тусад нь шалгаарай.", "Check the midpoint of $AB$ and the slopes separately."), [f"{'Eq' if md else 'Ne'}({l[0]}*({S(M[0])})+({l[1]}), {S(M[1])})", f"{'Eq' if al else 'Ne'}({l[0]}*({S(s)}), -1)"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"], lines=[l]))


@E.kind("reverse", 3, [((-2, 4), 1, 1), ((5, 1), -1, 2), ((-3, 3), 2, -1)])
def _(a, m, k):
    pm = Q(-1, m)
    x = (thru(pm, a) - k) / (m - pm)
    f = (x, m * x + k)
    b = add(add(f, f), a, -1)
    return P(f"$AB$ хэрчмийн перпендикуляр биссектрис нь зурагт байгаа {Y(m, k)} шулуун. $B$ цэгийн координатыг олоорой.", f"The line {Y(m, k)} in the figure is the perpendicular bisector of the segment $AB$. Find the coordinates of $B$.",
             w(b), [(w(f), "halfway", ("Энэ нь $AB$-ийн дундаж цэг. $B$ үүнээс цааш мөн тийм зайд байна.", "That is the midpoint of $AB$. $B$ is just as far on the other side.")), (w((a[1], a[0])), "arith", ("Координатын байрыг л сольжээ. Ингэвэл $AB$-ийн дундаж цэг өгөгдсөн шулуун дээр гарахгүй.", "The coordinates were just swapped. Then the midpoint of $AB$ is not on the given line.")), (w((a[0], m * a[0] + k)), "arith", ("$A$-аас шулуун хүртэл босоо чиглэлд явжээ. $AB$ нь өгөгдсөн шулуунд перпендикуляр.", "This goes straight up or down from $A$ to the line. But $AB$ is perpendicular to the line."))],
             (f"$AB$ шулуун $A{pt(*a)}$ цэгийг дайрна, налалт нь ${rat(pm)}$: {Y(pm, thru(pm, a))}. Хоёр шулуун ${pt(*f)}$ цэгт огтлолцоно. Энэ нь $AB$-ийн дундаж цэг тул $B{pt(*b)}$.", f"The line $AB$ passes through $A{pt(*a)}$ with slope ${rat(pm)}$: {Y(pm, thru(pm, a))}. The two lines meet at ${pt(*f)}$. That is the midpoint of $AB$, so $B{pt(*b)}$."),
             ("Эхлээд $A$-г дайрсан, өгөгдсөн шулуунд перпендикуляр шулууны тэгшитгэлийг бичээрэй.", "First write the equation of the line through $A$ perpendicular to the given line."), [on(m, k, mid(a, b)), f"Eq(({S(b[1])}-({a[1]}))*({m}), -({S(b[0])}-({a[0]})))"], fig=gr({"A": a}, lines=[(m, k)]))


@E.kind("multi-step", 3, [((4, -2), (-2, 4), (4, 3), 1, 2), ((5, -1), (-3, 3), (2, 4), 1, 3), ((5, 5), (-5, -5), (3, -5), 2, 3)])
def _(a, b, c, p, q):
    u = add(b, a, -1)
    Z, R_, M = add(a, u, Q(p, p + q)), add(a, u, Q(q, p + q)), mid(a, b)
    m, k = line(c, Z)
    return P(f"Зураг дээрх $ABC$ гурвалжны $C$ оройг дайрсан шулуун $AB$ талыг $P$ цэгт огтолж, $ACP$ ба $PCB$ гурвалжны талбайн харьцаа ${p} : {q}$ болов. $CP$ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"A line through the vertex $C$ of triangle $ABC$ in the figure meets the side $AB$ at $P$, and the areas of triangles $ACP$ and $PCB$ are in the ratio ${p} : {q}$. Write the equation of the line $CP$ in the form $y = mx + b$.",
             Y(m, k), [(Y(*line(c, R_)), "order", ("$P$-г $B$ талаас нь тоолжээ. $ACP$ нь $A$ талын хэсэг.", "This counts $P$ from the $B$ end. $ACP$ is the part next to $A$.")), (Y(*line(c, M)), "halfway", ("Энэ нь медиан. Медиан талбайг тэнцүү хоёр хуваана.", "That is the median, which cuts the area into two equal parts.")), (Y(-m, thru(-m, c)), "slope-sign")],
             (f"Хоёр гурвалжин $C$-ээс татсан нэг өндөртэй тул $AP : PB = {p} : {q}$. $A{pt(*a)}$, $B{pt(*b)}$ тул $P{pt(*Z)}$. $C{pt(*c)}$ ба $P$-г дайрсан шулуун: {Y(m, k)}.", f"The two triangles have the same altitude from $C$, so $AP : PB = {p} : {q}$. With $A{pt(*a)}$ and $B{pt(*b)}$ this gives $P{pt(*Z)}$. The line through $C{pt(*c)}$ and $P$ is {Y(m, k)}."),
             ("Өндөр нь ижил бол талбайн харьцаа юутай тэнцүү вэ?", "If the altitude is the same, what is the ratio of the areas equal to?"), [on(m, k, c), on(m, k, Z), f"Eq({q}*{S(area(a, c, Z))}, {p}*{S(area(Z, c, b))})"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тойрог координатын хавтгайд", "Circles on the coordinate plane"),
          ("$(x - h)^2 + (y - k)^2 = r^2$ тойргийн төв $(h,\\ k)$, радиус $r$.", "The circle $(x - h)^2 + (y - k)^2 = r^2$ has centre $(h,\\ k)$ and radius $r$."),
          ("Тойргийн тэгшитгэлийг бичиж, уншиж, хөвч, шүргэгч, диаметрийн бодлогод хэрэглэх.", "Write and read the equation of a circle and use it with chords, tangents and diameters."),
          ("Тойргийн тэгшитгэл бол квадрат зэрэгт дэвшүүлсэн зайн томьёо.", "The equation of a circle is the distance formula squared."))


def cgrid(c, r, *more):
    """A grid that holds the circle, the points and both axes."""
    lo = [min([math.floor(c[i] - r - 0.1)] + [q[i] for q in more] + [-1]) for i in (0, 1)]
    hi = [max([math.ceil(c[i] + r + 0.1)] + [q[i] for q in more] + [1]) for i in (0, 1)]
    return dict(x=(int(lo[0]), int(hi[0])), y=(int(lo[1]), int(hi[1])))


@F_.kind("figure", 2, [((1, -1), (4, 1)), ((-2, 1), (0, 5)), ((2, 1), (-1, -2))])
def _(c, p):
    v = int(d2(c, p))
    g = abs(p[0] - c[0]) + abs(p[1] - c[1])
    return P("Зурагт $C$ төвтэй, $P$ цэгийг дайрсан тойрог байна. Тэгшитгэлийг нь $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрээр бичээрэй.", "The figure shows a circle with centre $C$ that passes through $P$. Write its equation in the form $(x - h)^2 + (y - k)^2 = r^2$.",
             circ(c, v), [(circ((-c[0], -c[1]), v), "centre-sign"), (circ(c, rt(v)), "r-for-r2"), (circ(c, g * g), "legs-added", ("Радиусыг олохдоо хэвтээ ба босоо зөрүүг шууд нэмжээ.", "The two gaps were simply added to get the radius."))],
             (f"Төв $C{pt(*c)}$. $r^2 = CP^2 = {gaps(c, p)} = {v}$. Иймд {circ(c, v)}.", f"The centre is $C{pt(*c)}$. $r^2 = CP^2 = {gaps(c, p)} = {v}$. So {circ(c, v)}."),
             ("$CP$ нь радиус. Тэгшитгэлд $r$ биш, $r^2$ хэрэгтэй.", "$CP$ is a radius. The equation needs $r^2$, not $r$."), [f"Eq({D2(p, c)}, {v})"], fig=gr({"C": c, "P": p}, [rnd(c, math.sqrt(v))], **cgrid(c, math.sqrt(v))))


CORN = {(1, 1): ("баруун дээд", "upper right"), (-1, -1): ("зүүн доод", "lower left"), (-1, 1): ("зүүн дээд", "upper left")}


@F_.kind("stripped-drill", 1, [((-3, 2), 5, (1, 1)), ((1, -4), 6, (-1, -1)), ((-2, -1), 7, (-1, 1))])
def _(c, r, s):
    at = lambda c, r: (c[0] + s[0] * r, c[1] + s[1] * r)
    t, z = CORN[s], at(c, r)
    return P(f"{circ(c, r*r)} тойргийг талууд нь тэнхлэгүүдтэй параллель квадратад багтаажээ. Квадратын дөрвөн тал тойргийг шүргэнэ. Квадратын {t[0]} оройн координатыг бичээрэй.", f"The circle {circ(c, r*r)} lies in a square whose sides are parallel to the axes. All four sides of the square touch the circle. Write the coordinates of the {t[1]} vertex of the square.",
             w(z), [(w(at((-c[0], -c[1]), r)), "centre-sign"), (w(at(c, r * r)), "r-for-r2", (f"Радиусыг ${r*r}$ гэж авчээ. Баруун талын тоо нь $r^2$.", f"The radius was taken as ${r*r}$. The number on the right is $r^2$.")), (w(c), "halfway", ("Энэ нь тойргийн төв.", "That is the centre of the circle."))],
             (f"Төв ${pt(*c)}$, $r = {r}$. Төвөөс энэ орой хүртэл хэвтээ ба босоо чиглэлд ${r}$ нэгж явна: ${pt(*z)}$.", f"The centre is ${pt(*c)}$ and $r = {r}$. From the centre this vertex is ${r}$ units away both horizontally and vertically: ${pt(*z)}$."),
             ("Төв ба радиусыг тэгшитгэлээс уншаад, квадратыг тоймлон зураарай.", "Read the centre and the radius from the equation and sketch the square."), [f"Eq({D2(c, z)}, 2*{r*r})", f"Eq(({z[0]}-({c[0]}))**2, {r*r})"])


@F_.kind("find-the-mistake", 2, [((-2, 1), (4, 3), 0), ((1, -8), (11, 16), 1), ((-7, 2), (1, -4), 2)])
def _(a, b, i):
    c, full = mid(a, b), int(d2(a, b))
    v = full // 4
    neg = (-c[0], -c[1])
    bad = [circ(c, full), circ(c, rt(v)), circ(neg, v)][i]
    say = [("Баруун талд $AB^2$ биш, радиусын квадрат байх ёстой.", "The right-hand side must be the square of the radius, not $AB^2$."), ("Баруун талд радиус өөрөө биш, түүний квадрат байх ёстой.", "The right-hand side must be the square of the radius, not the radius itself."), ("Төвийн координатын тэмдгийг алдсан.", "The signs of the centre were lost.")][i]
    return P(f"{nm('A', a)} ба {nm('B', b)} нь тойргийн диаметрийн төгсгөлүүд. Билгүүн тойргийн тэгшитгэлийг {bad} гэж бичсэн нь буруу. Зөв тэгшитгэлийг $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрээр бичээрэй.", f"{nm('A', a)} and {nm('B', b)} are the ends of a diameter of a circle. Bilguun wrote its equation as {bad}, which is wrong. Write the correct equation in the form $(x - h)^2 + (y - k)^2 = r^2$.",
             circ(c, v), [(bad, ["halfway", "r-for-r2", "centre-sign"][i], ("Энэ нь Билгүүний буруу хариу. " + say[0], "That is Bilguun's wrong answer. " + say[1])), (circ(c, full), "halfway", ("Баруун талд $AB^2$ байна. $AB$ нь диаметр болохоос радиус биш.", "The right-hand side is $AB^2$. But $AB$ is the diameter, not the radius.")), (circ(neg, v), "centre-sign"), (circ(c, rt(v)), "r-for-r2")],
             (f"{say[0]} Төв нь $AB$-ийн дундаж цэг ${pt(*c)}$, $r^2 = {gaps(c, b)} = {v}$. {circ(c, v)}.", f"{say[1]} The centre is the midpoint ${pt(*c)}$ of $AB$, and $r^2 = {gaps(c, b)} = {v}$. {circ(c, v)}."),
             ("Төв ба радиусыг өөрөө олж, тэгшитгэлтэй тулгаарай.", "Find the centre and the radius yourself and compare with the equation."), [f"Eq({D2(a, c)}, {v})", f"Eq({D2(b, c)}, {v})"])


@F_.kind("modelling", 2, [((3, 3), 2, (11, 9), 3), ((3, 11), 3, (15, 6), 4), ((4, 13), 4, (16, 4), 3)])
def _(a, r, b, q):
    d = whole(d2(a, b))
    M = lambda t: (f"${t}$ м", f"${t}$ m")
    up = lambda v: 2 * math.ceil(v / 2)
    return P(f"Зурагт цэцэрлэгийн хоёр дугуй цөөрмийн байрлал байна. Нэг нэгж нь $1$ м. $A$ төвтэй цөөрмийн радиус ${r}$ м, $B$ төвтэй цөөрмийнх ${q}$ м. Хоёр цөөрмийн эргийг холбох хамгийн богино гүүр хэдэн метр урт вэ?", f"The plan shows two round ponds in a park. One unit is $1$ m. The pond with centre $A$ has radius ${r}$ m and the pond with centre $B$ has radius ${q}$ m. How many metres long is the shortest bridge that joins the edges of the ponds?",
             M(d - r - q), [(M(d), "halfway", ("Энэ нь төвүүдийн хоорондох зай. Радиусуудыг хасна.", "That is the distance between the centres. Take away the radii.")), (M(d - r), "halfway", ("Зөвхөн нэг цөөрмийн радиусыг хасжээ.", "Only one radius was taken away.")), (M(d + r + q), "arith", ("Радиусуудыг нэмжээ. Энэ нь хамгийн хол хоёр цэгийн зай.", "The radii were added. That is the distance between the farthest points."))],
             (f"$AB = {ds(a, b)}$. Хамгийн богино гүүр $AB$ хэрчим дээр байрлана: ${d} - {r} - {q} = {d-r-q}$ м.", f"$AB = {ds(a, b)}$. The shortest bridge lies on the segment $AB$: ${d} - {r} - {q} = {d-r-q}$ m."),
             ("Хамгийн богино гүүр төвүүдийг холбосон шулуун дээр байрлана.", "The shortest bridge lies on the line that joins the centres."), [f"Eq(sqrt({D2(a, b)})-{r}-{q}, {d-r-q})"], fig=gr({"A": a, "B": b}, [rnd(a, r), rnd(b, q)], x=(0, up(b[0] + q)), y=(0, up(max(a[1] + r, b[1] + q)))))


def tang(c, r, p, side=1):
    """The point where a tangent from p touches."""
    w0, t = math.atan2(p[1] - c[1], p[0] - c[0]), math.acos(r / math.dist(c, p))
    q = (c[0] + r * math.cos(w0 + side * t), c[1] + r * math.sin(w0 + side * t))
    assert abs((q[0] - c[0]) * (q[0] - p[0]) + (q[1] - c[1]) * (q[1] - p[1])) < 1e-9
    return q


@F_.kind("recall", 3, [((-2, 1), 2, (3, -1), 1), ((-1, 0), 5, (5, 5), -1), ((-3, 1), 4, (4, -3), 1)])
def _(c, r, p, side):
    v = int(d2(c, p))
    t = whole(v - r * r)
    T = tang(c, r, p, side)
    return P(f"{nm('P', p)} цэгээс {circ(c, r*r)} тойрогт татсан шүргэгч тойргийг $T$ цэгт шүргэнэ. $PT$ хэрчмийн уртыг олоорой.", f"The tangent from {nm('P', p)} to the circle {circ(c, r*r)} touches it at $T$. Find the length of the segment $PT$.",
             n(t), [(rn(v), "halfway", ("Энэ нь $P$-ээс төв хүртэлх зай. Шүргэгч ба радиус тэгш өнцөг үүсгэнэ.", "That is the distance from $P$ to the centre. The tangent makes a right angle with the radius.")), (rn(v + r * r), "arith", ("Радиусын квадратыг нэмжээ. Төвөөс $P$ хүртэлх хэрчим нь гипотенуз.", "The square of the radius was added. But the segment from the centre to $P$ is the hypotenuse.")), (n(t * t), "no-root")],
             (f"Төв $C{pt(*c)}$, $r = {r}$. $PC^2 = {gaps(p, c)} = {v}$. $CT \\perp PT$ тул $PT^2 = {v} - {r}^2 = {t*t}$, $PT = {t}$.", f"The centre is $C{pt(*c)}$ and $r = {r}$. $PC^2 = {gaps(p, c)} = {v}$. Since $CT \\perp PT$, $PT^2 = {v} - {r}^2 = {t*t}$ and $PT = {t}$."),
             ("Шүргэх цэгт татсан радиус шүргэгчид перпендикуляр.", "The radius to the point of contact is perpendicular to the tangent."), [f"Eq({D2(c, p)}-{r}**2, {t}**2)"], fig=gr({"P": p, "T": T}, [rnd(c, r), [p, T]], **cgrid(c, r, p)))


@F_.kind("reverse", 3, [(-2, 8), (-1, 9), (-12, 3)])
def _(a, b):
    k = whole(-a * b)
    c, r = Q(a + b, 2), Q(b - a, 2)
    s1 = "k" if a == -1 else f"\\frac{{k}}{{{-a}}}"
    return P(f"$A({a},\\ 0)$ ба $B({b},\\ 0)$ нь тойргийн диаметрийн төгсгөлүүд. $C(0,\\ k)$ цэг энэ тойрог дээр оршино, $k > 0$. $k$-г олоорой.", f"$A({a},\\ 0)$ and $B({b},\\ 0)$ are the ends of a diameter of a circle. The point $C(0,\\ k)$ lies on this circle and $k > 0$. Find $k$.",
             n(k), [(n(r), "halfway", ("Энэ нь радиус. $C$ цэг төвийн яг дээр байрлаагүй.", "That is the radius. But $C$ is not straight above the centre.")), (n(k * k), "no-root", ("Энэ нь $k^2$. Квадрат язгуур аваарай.", "That is $k^2$. Take the square root.")), (n(b - a), "halfway", ("Энэ нь диаметрийн урт.", "That is the length of the diameter."))],
             (f"$C$ тойрог дээр байгаа тул $\\angle ACB = 90^\\circ$. $AC$ ба $BC$-ийн налалт ${s1}$ ба $-\\frac{{k}}{{{b}}}$, үржвэр нь $-1$. Эндээс $k^2 = {-a} \\cdot {b} = {k*k}$, $k = {k}$.", f"$C$ is on the circle, so $\\angle ACB = 90^\\circ$. The slopes of $AC$ and $BC$ are ${s1}$ and $-\\frac{{k}}{{{b}}}$, and their product is $-1$. So $k^2 = {-a} \\cdot {b} = {k*k}$ and $k = {k}$."),
             ("Диаметрт тулсан, тойрогт багтсан өнцөг хэдэн градус вэ?", "How many degrees is an inscribed angle that stands on a diameter?"), [f"Eq((0-({S(c)}))**2+{k}**2, ({S(r)})**2)"])


@F_.kind("multi-step", 3, [((-1, 2), (1, 3), 4), ((2, -1), (-1, 0), 5), ((1, 1), (3, -2), 5)])
def _(c, p, r):
    s = sl(c, p)
    m = -1 / s
    k = thru(m, p)
    assert d2(c, p) < r * r
    return P("Зурагт $C$ төвтэй тойрог байна. $M$ нь энэ тойргийн нэг хөвчийн дундаж цэг. Уг хөвчийг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "The figure shows a circle with centre $C$. $M$ is the midpoint of a chord of this circle. Write the equation of the line that contains the chord, in the form $y = mx + b$.",
             Y(m, k), [(Y(*line(c, p)), "parallel-taken", ("Энэ нь $CM$ шулуун. Хөвч түүнд перпендикуляр.", "That is the line $CM$. The chord is perpendicular to it.")), (Y(m, thru(m, c)), "arith", ("Энэ шулуун төвийг дайрч байна. Хөвч $M$-ийг дайрна.", "This line passes through the centre. The chord passes through $M$.")), (Y(1 / s, thru(1 / s, p)), "only-flip")],
             (f"Төвийг хөвчийн дундаж цэгтэй холбосон хэрчим хөвчид перпендикуляр. $CM$-ийн налалт ${rat(s)}$ тул хөвчийн налалт $m = {rat(m)}$. $M{pt(*p)}$ цэгээс ${sub_b(m, p)}$. {Y(m, k)}.", f"The segment from the centre to the midpoint of a chord is perpendicular to the chord. $CM$ has slope ${rat(s)}$, so the chord has slope $m = {rat(m)}$. The point $M{pt(*p)}$ gives ${sub_b(m, p)}$. {Y(m, k)}."),
             ("$CM$ ба хөвч хоорондоо ямар өнцөг үүсгэх вэ?", "What angle do $CM$ and the chord make?"), [on(m, k, p), f"Eq({S(m)}*({S(s)}), -1)"], fig=gr({"C": c, "M": p}, [rnd(c, r)], **cgrid(c, r)))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Координатын баталгаа", "Coordinate proofs"),
         ("Дүрсийг тэнхлэгт тохируулж байрлуулаад оройг $a$, $b$, $c$ үсгээр бичнэ.", "Place the figure on the axes and write its vertices with the letters $a$, $b$, $c$."),
         ("Үсгэн координаттай дүрсийн урт, оройг олж, баталгааг шалгах.", "Find lengths and vertices of figures with letters as coordinates, and check a proof."),
         ("Ерөнхий дүрсэд нэмэлт тэгш өнцөг, тэнцүү тал үүсгэж болохгүй.", "A general figure must not get an extra right angle or equal sides."))


def axes(pts, objs, w_, h_, left=0.0, down=0.0):
    """A drawing on axes without numbers, to scale for one choice of the letters."""
    g = {"color": "var(--fg-2)"}
    P_ = {**pts, "x0": (-left - 0.5, 0), "x1": (w_ + 0.9, 0), "y0": (0, -down - 0.5), "y1": (0, h_ + 0.9), "xl": (w_ + 0.9, 0.35), "yl": (0.35, h_ + 0.9)}
    return geo_fig(P_, [{"kind": "ray", "from": "x0", "to": "x1", **g}, {"kind": "ray", "from": "y0", "to": "y1", **g}, note("xl", "x"), note("yl", "y"), *objs], show=list(pts), height=180)


def poly(s, **kw):
    return [seg(p, q, **kw) for p, q in zip(s, s[1:] + s[0])]


PROOF = [("$ABC$ гурвалжны орой $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(0,\\ 2b)$. $M$ нь $BC$ гипотенузын дундаж цэг. $AM$", "Triangle $ABC$ has vertices $A(0,\\ 0)$, $B(2a,\\ 0)$ and $C(0,\\ 2b)$. $M$ is the midpoint of the hypotenuse $BC$. Write the length $AM$", "\\sqrt{a^2 + b^2}", "M(a,\\ b)", "AM = \\sqrt{(a - 0)^2 + (b - 0)^2} = \\sqrt{a^2 + b^2}", "a**2+b**2 - (((2*a+0)/2)**2+((0+2*b)/2)**2)",
          [("a^2 + b^2", "no-root"), ("a + b", "legs-added", ("$\\sqrt{a^2 + b^2}$ нь $a + b$-тэй тэнцүү биш.", "$\\sqrt{a^2 + b^2}$ is not equal to $a + b$.")), ("2\\sqrt{a^2 + b^2}", "halfway", ("Энэ нь $BC$ гипотенузын урт.", "That is the length of the hypotenuse $BC$."))],
          {"A": (0, 0), "B": (4, 0), "C": (0, 2.8), "M": (2, 1.4)}, "ABC", "AM", 0),
         ("Адил хажуут $ABC$ гурвалжны орой $A(-2a,\\ 0)$, $B(2a,\\ 0)$, $C(0,\\ 2b)$. $K$ нь $BC$ талын дундаж цэг. $AK$", "The isosceles triangle $ABC$ has vertices $A(-2a,\\ 0)$, $B(2a,\\ 0)$ and $C(0,\\ 2b)$. $K$ is the midpoint of the side $BC$. Write the length $AK$", "\\sqrt{9a^2 + b^2}", "K(a,\\ b)", "AK = \\sqrt{(a - (-2a))^2 + (b - 0)^2} = \\sqrt{9a^2 + b^2}", "9*a**2+b**2 - (((2*a+0)/2+2*a)**2+((0+2*b)/2)**2)",
          [("\\sqrt{a^2 + b^2}", "coord-sign", ("Хэвтээ зөрүү $a - (-2a)$. $A$ цэг $y$ тэнхлэгийн зүүн талд байна.", "The horizontal gap is $a - (-2a)$. The point $A$ is to the left of the $y$-axis.")), ("\\sqrt{3a^2 + b^2}", "arith", ("$(3a)^2 = 9a^2$. Тоог бас квадрат зэрэгт дэвшүүлнэ.", "$(3a)^2 = 9a^2$. The number is squared too.")), ("9a^2 + b^2", "no-root")],
          {"A": (-4, 0), "B": (4, 0), "C": (0, 3.6), "K": (2, 1.8)}, "ABC", "AK", 4),
         ("$ABCD$ тэгш өнцөгтийн орой $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(2a,\\ 2b)$, $D(0,\\ 2b)$. $K$ нь $CD$ талын дундаж цэг. $AK$", "The rectangle $ABCD$ has vertices $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(2a,\\ 2b)$ and $D(0,\\ 2b)$. $K$ is the midpoint of the side $CD$. Write the length $AK$", "\\sqrt{a^2 + 4b^2}", "K(a,\\ 2b)", "AK = \\sqrt{(a - 0)^2 + (2b - 0)^2} = \\sqrt{a^2 + 4b^2}", "a**2+4*b**2 - (((2*a+0)/2)**2+((2*b+2*b)/2)**2)",
          [("\\sqrt{a^2 + b^2}", "halfway", ("$K$ нь $CD$ тал дээр байгаа тул $y$ координат нь $2b$.", "$K$ is on the side $CD$, so its $y$-coordinate is $2b$.")), ("\\sqrt{a^2 + 2b^2}", "arith", ("$(2b)^2 = 4b^2$. Тоог бас квадрат зэрэгт дэвшүүлнэ.", "$(2b)^2 = 4b^2$. The number is squared too.")), ("a^2 + 4b^2", "no-root")],
          {"A": (0, 0), "B": (4, 0), "C": (4, 2.6), "D": (0, 2.6), "K": (2, 2.6)}, "ABCD", "AK", 0)]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    mn, en, val, mp, wk, sy, wr, v, out, sp_, left = PROOF[i]
    return P(f"{mn} хэрчмийн уртыг $a$, $b$-ээр илэрхийлж бичээрэй.", f"{en} in terms of $a$ and $b$.",
             f"${val}$", [(f"${q[0]}$", *q[1:]) for q in wr], (f"Дундаж цэг ${mp}$. ${wk}$.", f"The midpoint is ${mp}$. ${wk}$."),
             ("Дундаж цэгийн координатыг үсгээр олоод зайн томьёонд тавиарай.", "Find the midpoint in letters and put it into the distance formula."), [f"Eq(expand({sy}), 0)"], fig=axes(v, poly(out) + [seg(*sp_, color="accent")], 4, max(p[1] for p in v.values()), left=left))


VERT = [("$ABCD$ параллелограммын орой $A(0,\\ 0)$, $B(a,\\ 0)$, $D(b,\\ c)$. $C$ оройн координатыг $a$, $b$, $c$-ээр илэрхийлж бичээрэй.", "The parallelogram $ABCD$ has vertices $A(0,\\ 0)$, $B(a,\\ 0)$ and $D(b,\\ c)$. Write the coordinates of the vertex $C$ in terms of $a$, $b$ and $c$.", ("a + b", "c"),
         [(("a", "c"), "arith", ("Ингэвэл $BC$ тал босоо болж, $AD$-тэй параллель биш болно.", "Then the side $BC$ is vertical and not parallel to $AD$.")), (("a - b", "c"), "coord-sign", ("$D$-ээс $C$ хүртэл баруун тийш $a$ нэгж явна, $x$ нь $b$-ээс эхэлнэ.", "From $D$ to $C$ go $a$ units to the right, starting from $x = b$.")), (("a + b", "2c"), "arith", ("$DC \\parallel AB$ тул $C$ ба $D$-ийн $y$ координат ижил.", "$DC \\parallel AB$, so $C$ and $D$ have the same $y$-coordinate."))],
         "$DC$ нь $AB$-тэй параллель бөгөөд тэнцүү тул $D$-ээс баруун тийш $a$ нэгж явна: $C(a + b,\\ c)$.", "$DC$ is parallel and equal to $AB$, so go $a$ units to the right of $D$: $C(a + b,\\ c)$.",
         {"A": (0, 0), "B": (3.4, 0), "C": (4.7, 2.3), "D": (1.3, 2.3)}, ["Eq((0 + (a + b))/2, (a + b)/2)", "Eq((a + b) - b, a)"], ("$DC$ тал $AB$ талтай ямар холбоотой вэ?", "How is the side $DC$ related to the side $AB$?")),
        ("Адил хажуут $ABCD$ трапецын суурь $AB$ ба $CD$, хажуу тал $AD = BC$. Оройнууд нь $A(0,\\ 0)$, $B(a,\\ 0)$, $D(b,\\ c)$. $C$ оройн координатыг $a$, $b$, $c$-ээр илэрхийлж бичээрэй.", "The isosceles trapezoid $ABCD$ has bases $AB$ and $CD$ and legs $AD = BC$. Its vertices are $A(0,\\ 0)$, $B(a,\\ 0)$ and $D(b,\\ c)$. Write the coordinates of the vertex $C$ in terms of $a$, $b$ and $c$.", ("a - b", "c"),
         [(("a + b", "c"), "coord-sign", ("Энэ цэгээр параллелограмм гарна.", "That point gives a parallelogram.")), (("a", "c"), "arith", ("Ингэвэл $BC$ босоо, $AD$ налуу болж тэгш хэм алдагдана.", "Then $BC$ is vertical and $AD$ slants, so the symmetry is lost.")), (("-b", "c"), "arith", ("Тэгш хэмийн тэнхлэг нь $y$ тэнхлэг биш, $AB$-ийн дундаж цэгийг дайрсан босоо шулуун.", "The axis of symmetry is not the $y$-axis but the vertical line through the midpoint of $AB$."))],
         "$D$ цэг $A$-аас баруун тийш $b$ нэгж. Тэгш хэмээр $C$ цэг $B$-ээс зүүн тийш $b$ нэгж: $C(a - b,\\ c)$.", "$D$ is $b$ units to the right of $A$. By symmetry $C$ is $b$ units to the left of $B$: $C(a - b,\\ c)$.",
         {"A": (0, 0), "B": (4.6, 0), "C": (3.4, 2.3), "D": (1.2, 2.3)}, ["Eq(expand(((a - b) - a)**2 + c**2), b**2 + c**2)"], ("Адил хажуут трапец тэгш хэмийн тэнхлэгтэй.", "An isosceles trapezoid has a line of symmetry.")),
        ("$ABCD$ ромбын орой $A(0,\\ 0)$, $B(a,\\ b)$, $D(a,\\ -b)$. $C$ оройн координатыг $a$, $b$-ээр илэрхийлж бичээрэй.", "The rhombus $ABCD$ has vertices $A(0,\\ 0)$, $B(a,\\ b)$ and $D(a,\\ -b)$. Write the coordinates of the vertex $C$ in terms of $a$ and $b$.", ("2a", "0"),
         [(("a", "0"), "halfway", ("Энэ нь диагоналиудын огтлолцлын цэг.", "That is where the diagonals meet.")), (("2a", "b"), "arith", ("$AC$ диагональ $x$ тэнхлэг дээр оршино.", "The diagonal $AC$ lies on the $x$-axis.")), (("2a", "2b"), "coord-sign", ("$B$ ба $D$-ийн $y$ координатын нийлбэр $b + (-b) = 0$.", "The $y$-coordinates of $B$ and $D$ add to $b + (-b) = 0$."))],
         "$BD$-ийн дундаж цэг $(a,\\ 0)$ нь $AC$-ийн ч дундаж цэг. $A(0,\\ 0)$ тул $C(2a,\\ 0)$.", "The midpoint $(a,\\ 0)$ of $BD$ is also the midpoint of $AC$. As $A$ is $(0,\\ 0)$, we get $C(2a,\\ 0)$.".replace("As $A$ is $(0,\\ 0)$", "As $A(0,\\ 0)$ is the other end"),
         {"A": (0, 0), "B": (2.4, 1.5), "C": (4.8, 0), "D": (2.4, -1.5)}, ["Eq((0 + 2*a)/2, (a + a)/2)", "Eq(expand((2*a - a)**2 + b**2), a**2 + b**2)"], ("$B$ ба $D$-ийн дундаж цэгийг олоорой.", "Find the midpoint of $B$ and $D$."))]


@G.kind("open", 2, [0, 1, 2])
def _(i):
    mn, en, a, wr, ym, ye, v, chk, hint = VERT[i]
    p = lambda q: f"$({q[0]},\\ {q[1]})$"
    top, down = max(q[1] for q in v.values()), -min(q[1] for q in v.values())
    return P(mn, en, p(a), [(p(q), t, f) for q, t, f in wr], (ym, ye), hint, chk, fig=axes(v, poly("ABCD"), 4.9, top, down=down))


@G.kind("multi-step", 3, [0, 1, 2])
def _(i):
    ask = [("Гурвалжин адил талт", "the triangle is equilateral"), ("$\\angle ACB = 90^\\circ$", "$\\angle ACB = 90^\\circ$"), ("$A$ ба $B$ оройгоос татсан медианууд хоорондоо перпендикуляр", "the medians from $A$ and $B$ are perpendicular to each other")][i]
    ans = ["a\\sqrt{3}", "a", "3a"][i]
    x = [("$AC = AB$ байх ёстой: $a^2 + h^2 = (2a)^2$, $h^2 = 3a^2$, $h = a\\sqrt{3}$.", "$AC = AB$ is needed: $a^2 + h^2 = (2a)^2$, so $h^2 = 3a^2$ and $h = a\\sqrt{3}$."),
         ("$AC$ ба $BC$-ийн налалт $\\frac{h}{a}$ ба $-\\frac{h}{a}$. Үржвэр нь $-\\frac{h^2}{a^2} = -1$ тул $h = a$.", "The slopes of $AC$ and $BC$ are $\\frac{h}{a}$ and $-\\frac{h}{a}$. Their product is $-\\frac{h^2}{a^2} = -1$, so $h = a$."),
         ("$BC$-ийн дундаж цэг $\\left(\\frac{a}{2},\\ \\frac{h}{2}\\right)$. $A$-аас татсан медианы налалт $\\frac{h}{2} \\div \\frac{3a}{2} = \\frac{h}{3a}$, тэгш хэмээр $B$-ээс татсаных $-\\frac{h}{3a}$. $\\frac{h^2}{9a^2} = 1$ тул $h = 3a$.", "The midpoint of $BC$ is $\\left(\\frac{a}{2},\\ \\frac{h}{2}\\right)$. The median from $A$ has slope $\\frac{h}{2} \\div \\frac{3a}{2} = \\frac{h}{3a}$, and by symmetry the one from $B$ has slope $-\\frac{h}{3a}$. $\\frac{h^2}{9a^2} = 1$ gives $h = 3a$.")][i]
    H_ = lambda t: f"$h = {t}$"
    wr = [[(H_("a"), "arith", ("$h = a$ үед $C$ өнцөг тэгш болно.", "With $h = a$ the angle at $C$ is a right angle.")), (H_("3a"), "no-root", ("$h^2 = 3a^2$ тэгшитгэлээс квадрат язгуур аваарай.", "Take the square root of $h^2 = 3a^2$.")), (H_("2a"), "arith", ("$h$ бол өндөр, талын урт биш. Тал нь $2a$.", "$h$ is the altitude, not a side. The side is $2a$."))],
          [(H_("2a"), "arith", ("Гипотенуз $2a$. $C$-ээс татсан өндөр түүний хагас болно.", "The hypotenuse is $2a$. The altitude from $C$ is half of it.")), (H_("a\\sqrt{3}"), "arith", ("Энэ үед гурвалжин адил талт болно.", "Then the triangle is equilateral.")), (H_("a\\sqrt{2}"), "halfway", ("$a\\sqrt{2}$ нь катетын урт. $h$ бол өндөр.", "$a\\sqrt{2}$ is the length of a leg. But $h$ is the altitude."))],
          [(H_("a"), "arith", ("Энэ үед $AC$ ба $BC$ талууд перпендикуляр болно, медианууд биш.", "Then the sides $AC$ and $BC$ are perpendicular, not the medians.")), (H_("9a"), "no-root", ("$h^2 = 9a^2$ тэгшитгэлээс квадрат язгуур аваарай.", "Take the square root of $h^2 = 9a^2$.")), (H_("2a"), "arith", ("Медианы налалтыг дахин бодоорой. Хэвтээ зөрүү $\\frac{3a}{2}$.", "Work out the slope of a median again. Its run is $\\frac{3a}{2}$."))]][i]
    chk = [["Eq(expand(a**2 + (a*sqrt(3))**2), expand((2*a)**2))"], ["Eq(expand((0 + a)*(0 - a) + a*a), 0)"], ["Eq(expand((a/2 + a)*(-a/2 - a) + (3*a/2)**2), 0)"]][i]
    return P(f"$ABC$ гурвалжны орой $A(-a,\\ 0)$, $B(a,\\ 0)$, $C(0,\\ h)$, $a > 0$, $h > 0$. {ask[0]} байх $h$-ийг $a$-гаар илэрхийлээрэй.", f"Triangle $ABC$ has vertices $A(-a,\\ 0)$, $B(a,\\ 0)$ and $C(0,\\ h)$, with $a > 0$ and $h > 0$. Write $h$ in terms of $a$ if {ask[1]}.",
             H_(ans), wr, x, ("Нөхцөлийг зай эсвэл налалтын тэгшитгэлээр бичээрэй.", "Write the condition as an equation with distances or slopes."), chk)


ISO, RIGHT, EQUI, OBT = ("адил хажуут гурвалжин", "isosceles triangle"), ("тэгш өнцөгт гурвалжин", "right triangle"), ("адил талт гурвалжин", "equilateral triangle"), ("мохоо өнцөгт гурвалжин", "obtuse triangle")
ONAX = ("$(0,\\ 0)$ оройд нийлэх талууд тэнхлэгүүд дээр оршино. Тэнд өнцөг хэд вэ?", "The sides that meet at $(0,\\ 0)$ lie on the axes. What is the angle there?")
GEN = [("гурвалжны", "triangle", "$(0,\\ 0)$, $(2a,\\ 0)$, $(a,\\ b)$", ISO, [(RIGHT, ("$b = a$ үед л тэгш өнцөг гарна.", "There is a right angle only when $b = a$.")), (("хурц өнцөгт гурвалжин", "acute triangle"), ("$b$ нь $a$-аас бага үед $(a,\\ b)$ оройн өнцөг мохоо болно.", "When $b$ is less than $a$, the angle at $(a,\\ b)$ is obtuse.")), (OBT, ("$b$ том үед бүх өнцөг хурц болно.", "When $b$ is large, all the angles are acute."))],
        ("$(0,\\ 0)$ ба $(2a,\\ 0)$ оройгоос $(a,\\ b)$ хүртэлх зай хоёулаа $\\sqrt{a^2 + b^2}$.", "The distances from $(0,\\ 0)$ and from $(2a,\\ 0)$ to $(a,\\ b)$ are both $\\sqrt{a^2 + b^2}$."), "Eq(expand((2*a - a)**2 + b**2), a**2 + b**2)"),
       ("гурвалжны", "triangle", "$(0,\\ 0)$, $(a,\\ 0)$, $(0,\\ b)$", RIGHT, [(ISO, ("$a = b$ үед л хоёр тал тэнцүү.", "Two sides are equal only when $a = b$.")), (EQUI, ONAX), (OBT, ONAX)],
        ("$(0,\\ 0)$ оройд нийлэх хоёр тал $x$ ба $y$ тэнхлэг дээр оршино, тэдгээр нь перпендикуляр.", "The two sides that meet at $(0,\\ 0)$ lie on the $x$-axis and the $y$-axis, which are perpendicular."), "Eq(expand(a**2 + b**2 - ((a - 0)**2 + (0 - b)**2)), 0)"),
       ("параллелограммын", "parallelogram", "$(0,\\ 0)$, $(a,\\ 0)$, $(a,\\ b)$, $(0,\\ b)$", ("тэгш өнцөгт", "rectangle"), [(("ромб", "rhombus"), ("$a = b$ үед л бүх тал тэнцүү.", "All sides are equal only when $a = b$.")), (("квадрат", "square"), ("$a$ ба $b$ заавал тэнцүү биш.", "$a$ and $b$ need not be equal.")), (("трапец", "trapezoid"), ("Хоёр хос тал нь параллель байна.", "Both pairs of opposite sides are parallel."))],
        ("Талууд нь тэнхлэгүүдтэй параллель тул бүх өнцөг $90^\\circ$.", "The sides are parallel to the axes, so every angle is $90^\\circ$."), "Eq(expand(a**2 + b**2 - ((a - 0)**2 + (b - 0)**2)), 0)")]


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, v, ans, wr, x, chk = GEN[i]
    return P(f"Ануударь дурын {mn} чанарыг батлахдаа оройг нь {v} гэж авчээ. $a$, $b$ нь дурын эерэг тоо. Энэ байрлал бүх тохиолдлыг хамрахгүй. Ийм оройтой дүрс үргэлж ямар тусгай {'гурвалжин' if i < 2 else 'дөрвөн өнцөгт'} байх вэ? Нэрийг нь бичээрэй.", f"To prove a property of every {en}, Anudari took the vertices {v}, where $a$ and $b$ are any positive numbers. This choice does not cover every case. What special {en if i < 2 else 'quadrilateral'} do these vertices always give? Write its name.",
             ans, [(o, "arith", f) for o, f in wr],
             (f"{x[0]} Тэгэхээр баталгаа зөвхөн энэ тусгай тохиолдолд хүчинтэй.", f"{x[1]} So the proof covers only this special case."),
             ("$a$ ба $b$-г өөр өөр тоогоор сольж зураад юу өөрчлөгдөхгүй байгааг хараарай.", "Draw it for several values of $a$ and $b$ and see what does not change."), [chk])


@G.kind("figure", 3, [((-5, -2), (4, -4), (3, 4), (-2, 4)), ((-6, -3), (2, -3), (6, 2), (-1, 1)), ((-4, -4), (1, -1), (2, 4), (-3, 2))])
def _(a, b, c, d):
    p, q = whole(d2(a, c)), whole(d2(b, d))
    v = (a, b, c, d)
    assert all(cr(add(v[(j + 1) % 4], v[j], -1), add(v[(j + 2) % 4], v[(j + 1) % 4], -1)) > 0 for j in range(4)), "not convex"
    K = [mid(v[j], v[(j + 1) % 4]) for j in range(4)]
    return P("Зураг дээрх $ABCD$ дөрвөн өнцөгтийн дөрвөн талын дундаж цэгүүдийг дараалан холбож шинэ дөрвөн өнцөгт байгуулав. Түүний периметрийг олоорой.", "The midpoints of the four sides of the quadrilateral $ABCD$ in the figure are joined in order to make a new quadrilateral. Find its perimeter.",
             n(p + q), [(n(Q(p + q, 2)), "halfway", ("Энэ нь шинэ дөрвөн өнцөгтийн хөрш хоёр талын нийлбэр. Нийт дөрвөн тал бий.", "That is the sum of two neighbouring sides. There are four sides.")), (n(2 * (p + q)), "not-halved", ("Шинэ дөрвөн өнцөгтийн тал диагоналийн хагастай тэнцүү, бүтэн диагональтай биш.", "Each new side is half of a diagonal, not a whole one.")), (n(p), "halfway", ("Нэг диагоналийг л тооцжээ.", "Only one diagonal was used.")) if p != q else (n(2 * p + q), "halfway", ("Нэг хос талыг бүтэн диагональтай тэнцүү гэж авчээ.", "One pair of sides was taken as long as the whole diagonal."))],
             (f"Гурвалжны дундаж шугамын чанараар шинэ дөрвөн өнцөгтийн тал бүр $AC$ эсвэл $BD$ диагоналийн хагастай тэнцүү. $AC = {ds(a, c)}$, $BD = {ds(b, d)}$. Периметр $2 \\cdot \\frac{{{p}}}{{2}} + 2 \\cdot \\frac{{{q}}}{{2}} = {p+q}$.", f"By the midsegment theorem each side of the new quadrilateral is half of the diagonal $AC$ or $BD$. $AC = {ds(a, c)}$ and $BD = {ds(b, d)}$. The perimeter is $2 \\cdot \\frac{{{p}}}{{2}} + 2 \\cdot \\frac{{{q}}}{{2}} = {p+q}$."),
             ("$ABC$ гурвалжны хоёр талын дундаж цэгийг холбосон хэрчмийг юу гэдэг вэ?", "What do we call the segment that joins the midpoints of two sides of triangle $ABC$?"), ["Eq(" + "+".join(f"sqrt({D2(K[j], K[(j+1)%4])})" for j in range(4)) + f", {p+q})"], fig=gr(dict(zip("ABCD", v)), ["ABCDA"]))


@G.kind("recall", 3, [(7, 1, 4), (6, 9, 7), (2, 10, 11)])
def _(pa, pb, pc):
    e = pa * pa + pc * pc - pb * pb
    pd = whole(e)
    best = (0,)
    for t in range(1, 200):  # the squarest rectangle with these three distances
        y = min(pa, pb) * t / 200
        x, wx = math.sqrt(pa * pa - y * y), math.sqrt(pb * pb - y * y)
        z = pc * pc - wx * wx
        if z > 0:
            hy = math.sqrt(z)
            best = max(best, (min(x, wx, y, hy) / max(x + wx, y + hy), x, x + wx, y, y + hy))
    _s, x, wd, y, ht = best
    v = {"A": (0, 0), "B": (wd, 0), "C": (wd, ht), "D": (0, ht), "P": (x, y)}
    for k, r in zip("ABCD", (pa, pb, pc, pd)):
        assert abs(math.dist(v[k], v["P"]) - r) < 1e-6, (k, r)
    return P(f"$P$ цэг $ABCD$ тэгш өнцөгтийн дотор оршино. $PA = {pa}$, $PB = {pb}$, $PC = {pc}$. Оройг $A(0,\\ 0)$, $B(w,\\ 0)$, $C(w,\\ v)$, $D(0,\\ v)$, цэгийг $P(x,\\ y)$ гэж аваад $PD$-г олоорой.", f"Point $P$ is inside the rectangle $ABCD$, with $PA = {pa}$, $PB = {pb}$ and $PC = {pc}$. Take $A(0,\\ 0)$, $B(w,\\ 0)$, $C(w,\\ v)$, $D(0,\\ v)$ and $P(x,\\ y)$, and find $PD$.",
             n(pd), [(n(e), "no-root", ("Энэ нь $PD^2$.", "That is $PD^2$.")), (n(pa + pc - pb), "arith", ("Уртуудыг шууд нэмж хасжээ. Томьёонд уртын квадратууд орно.", "The lengths themselves were added and subtracted. The formula has their squares.")), (rn(pb * pb + pc * pc - pa * pa if pb * pb + pc * pc > pa * pa else pa * pa + pb * pb - pc * pc), "arith", ("Оройнуудыг буруу хослуулжээ. $A$-ийн эсрэг орой нь $C$.", "The wrong corners were paired. The corner opposite $A$ is $C$.")), (rn(pa * pa + pb * pb + pc * pc), "arith", ("Гурван квадратыг бүгдийг нь нэмжээ. $PB^2$-ийг хасах ёстой.", "All three squares were added. $PB^2$ must be subtracted."))],
             (f"$PA^2 + PC^2 = x^2 + y^2 + (w - x)^2 + (v - y)^2 = PB^2 + PD^2$. Иймд $PD^2 = {pa}^2 + {pc}^2 - {pb}^2 = {e}$, $PD = {pd}$.", f"$PA^2 + PC^2 = x^2 + y^2 + (w - x)^2 + (v - y)^2 = PB^2 + PD^2$. So $PD^2 = {pa}^2 + {pc}^2 - {pb}^2 = {e}$ and $PD = {pd}$."),
             ("$PA^2 + PC^2$ ба $PB^2 + PD^2$-ийг $x$, $y$, $w$, $v$-ээр бичээд жишээрэй.", "Write $PA^2 + PC^2$ and $PB^2 + PD^2$ with $x$, $y$, $w$, $v$ and compare them."), [f"Eq({pa}**2+{pc}**2, {pb}**2+{pd}**2)", "Eq(expand(x**2+y**2+(w-x)**2+(v-y)**2 - ((w-x)**2+y**2) - (x**2+(v-y)**2)), 0)"], fig=geo_fig(v, poly("ABCD") + [seg(k, "P", color="accent") for k in "ABCD"], show="ABCDP", height=180))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Алхам бүрт аль томьёо хэрэгтэйг эхлээд төлөвлөөрэй.", "Plan first which formula each step needs."),
         ("Гурвалжны төвүүд, параллель шулууны зай, байршил тогтоох бодлогод хэд хэдэн томьёог хослуулах.", "Combine several formulas for the centres of a triangle, parallel lines and locating a point."),
         ("Нөхцөл бүрийг тэгшитгэл болгож бичээд хамтад нь бодно.", "Turn each condition into an equation and solve them together."))


@H.kind("figure", 2, [((-4, -1), (2, -3), (0, 1)), ((5, 2), (-1, 4), (1, 1)), ((-3, 5), (1, -4), (-2, 1))])
def _(a, b, g):
    c = add(add(g, g, 2), add(a, b), -1)
    M = mid(a, b)
    st = lambda i: f"{g[i]} + 2 \\cdot \\left({g[i]} - {br(M[i])}\\right) = {c[i]}"
    return P("$ABC$ гурвалжны $A$, $B$ орой ба хүндийн төв $G$ зурагт байна. $C$ оройн координатыг олоорой.", "The figure shows the vertices $A$ and $B$ of triangle $ABC$ and its centroid $G$. Find the coordinates of the vertex $C$.",
             w(c), [(w(add(add(g, g), M, -1)), "arith", ("$G$-г медианы дундаж цэг гэж авчээ. $G$ медианыг оройгоос нь $2 : 1$ харьцаагаар хуваана.", "$G$ was taken as the middle of the median. It divides the median in the ratio $2 : 1$ from the vertex.")), (w(add(add(g, g), a, -1)), "arith", ("$G$-г $AC$ талын дундаж цэг гэж авчээ.", "$G$ was taken as the midpoint of the side $AC$.")), (w(M), "halfway", ("Энэ нь $AB$-ийн дундаж цэг.", "That is the midpoint of $AB$."))],
             (f"$AB$-ийн дундаж цэг $M{pt(*M)}$, $CG : GM = 2 : 1$. $C$-ийн $x$ координат ${st(0)}$, $y$ координат ${st(1)}$.", f"The midpoint of $AB$ is $M{pt(*M)}$, and $CG : GM = 2 : 1$. The $x$-coordinate of $C$ is ${st(0)}$ and the $y$-coordinate is ${st(1)}$."),
             ("$AB$-ийн дундаж цэгээс $G$ хүртэл яваад, цааш мөн чиглэлд хоёр дахин урт яваарай.", "Go from the midpoint of $AB$ to $G$, then twice as far again in the same direction."), [f"Eq({a[i]}+({b[i]})+({c[i]}), 3*({g[i]}))" for i in (0, 1)], fig=gr({"A": a, "B": b, "G": g}, ["AB"]))


def eqd(p, q):
    """The points equally far from p and q: ax + by = c, divided by what the numbers share."""
    a, b, c = 2 * (q[0] - p[0]), 2 * (q[1] - p[1]), q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2
    g = math.gcd(math.gcd(a, b), c)
    if a < 0 or (a == 0 and b < 0):
        g = -g
    a, b, c = a // g, b // g, c // g
    co = lambda k, t: ("" if k == 1 else str(k)) + t
    if not a:
        return f"{co(b, 'y')} = {c}"
    return co(a, "x") + ("" if not b else f" {'-' if b < 0 else '+'} {co(abs(b), 'y')}") + f" = {c}"


@H.kind("figure", 3, [((-2, 4), (6, 0), (-3, -3), (1, 0)), ((2, 2), (-4, 2), (0, -2), (-1, 1)), ((5, 3), (0, 4), (0, -2), (2, 1))])
def _(a, b, c, o):
    r = d2(o, a)
    assert r == d2(o, b) == d2(o, c)
    g = (Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3))
    L1, L2 = eqd(a, b), eqd(b, c)
    return P("Зураг дээрх $ABC$ гурвалжныг багтаасан тойргийн төв $O$-гийн координатыг олоорой.", "Find the coordinates of $O$, the centre of the circle through the vertices of triangle $ABC$ in the figure.",
             w(o), [(w(g), "arith", ("Энэ нь гурвалжны хүндийн төв. Оройнуудаас ижил зайд биш.", "That is the centroid. It is not equally far from the vertices.")), (w(mid(a, b)), "halfway", ("Энэ нь $AB$ талын дундаж цэг. $C$ хүртэлх зай нь өөр.", "That is the midpoint of the side $AB$. It is not as far from $C$.")), (w(mid(b, c)), "halfway", ("Энэ нь $BC$ талын дундаж цэг. $A$ хүртэлх зай нь өөр.", "That is the midpoint of the side $BC$. It is not as far from $A$."))],
             (f"$O(x,\\ y)$ гэе. $OA^2 = OB^2$ ба $OB^2 = OC^2$ нөхцөлийг хялбарчилбал ${L1}$, ${L2}$. Эндээс $O{pt(*o)}$. Шалгалт: $OA^2 = OB^2 = OC^2 = {r}$.", f"Let $O(x,\\ y)$. Simplifying $OA^2 = OB^2$ and $OB^2 = OC^2$ gives ${L1}$ and ${L2}$. So $O{pt(*o)}$. Check: $OA^2 = OB^2 = OC^2 = {r}$."),
             ("$O$ гурван оройгоос ижил зайд байна. Хоёр тэгшитгэл бичээрэй.", "$O$ is equally far from the three vertices. Write two equations."), [f"Eq({D2(o, a)}, {D2(o, b)})", f"Eq({D2(o, b)}, {D2(o, c)})"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@H.kind("figure", 3, [((-4, -2), (5, -2), (2, 4), (2, 1)), ((-3, -4), (-3, 5), (3, 2), (0, 2)), ((-5, 3), (4, 3), (-2, -3), (-2, 0))])
def _(a, b, c, h):
    s = sl(b, c)
    m = -1 / s
    hor = a[1] == b[1]
    g = (Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3))
    foot = (c[0], a[1]) if hor else (a[0], c[1])
    ln = f"x = {c[0]}" if hor else f"y = {c[1]}"
    pos = ("$AB$ хэвтээ тул $C$-ээс татсан өндөр босоо", "$AB$ is horizontal, so the altitude from $C$ is vertical") if hor else ("$AB$ босоо тул $C$-ээс татсан өндөр хэвтээ", "$AB$ is vertical, so the altitude from $C$ is horizontal")
    return P("Зураг дээрх $ABC$ гурвалжны өндрүүдийн огтлолцлын цэг $H$-ийн координатыг олоорой.", "Find the coordinates of $H$, the point where the altitudes of triangle $ABC$ in the figure meet.",
             w(h), [(w(g), "arith", ("Энэ нь медиануудын огтлолцлын цэг.", "That is where the medians meet.")), (w(foot), "halfway", ("$C$-ээс татсан өндөр $AB$ талыг энэ цэгт огтолно. Хоёр дахь өндрийг бас олоорой.", "This is where the altitude from $C$ meets the side $AB$. Find a second altitude too.")), (w(h[::-1]), "order", ("$x$ ба $y$ координатын байрыг сольжээ.", "The $x$ and $y$ coordinates are swapped."))],
             (f"{pos[0]}: ${ln}$. $BC$-ийн налалт ${rat(s)}$ тул $A$-аас татсан өндөр {Y(m, thru(m, a))}. Огтлолцол нь $H{pt(*h)}$.", f"{pos[1]}: ${ln}$. The slope of $BC$ is ${rat(s)}$, so the altitude from $A$ is {Y(m, thru(m, a))}. They meet at $H{pt(*h)}$."),
             ("Нэг өндөр тэнхлэгтэй параллель. Түүнээс эхлээрэй.", "One altitude is parallel to an axis. Start with it."), [f"Eq(({h[0]-c[0]})*({b[0]-a[0]})+({h[1]-c[1]})*({b[1]-a[1]}), 0)", f"Eq(({h[0]-a[0]})*({c[0]-b[0]})+({h[1]-a[1]})*({c[1]-b[1]}), 0)"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"]))


@H.kind("recall", 3, [((-3, -1), (3, 3)), ((-2, 4), (4, 2)), ((5, 1), (-3, -1))])
def _(a, c):
    M = mid(a, c)
    hx, hy = (c[0] - a[0]) // 2, (c[1] - a[1]) // 2
    b, d = sorted(((M[0] - hy, M[1] + hx), (M[0] + hy, M[1] - hx)))
    return P("Зураг дээрх $AC$ хэрчим нь квадратын диагональ. Квадратын нөгөө хоёр оройн координатыг бичээрэй.", "The segment $AC$ in the figure is a diagonal of a square. Write the coordinates of the other two vertices.",
             two(b, d), [(two((a[0], c[1]), (c[0], a[1])), "arith", ("Эдгээр цэгээр талууд нь тэнхлэгүүдтэй параллель тэгш өнцөгт гарна, квадрат биш.", "Those points give a rectangle with sides parallel to the axes, not a square.")), (w(b), "one-of-two"), (two((M[0] - hy, M[1] - hx), (M[0] + hy, M[1] + hx)), "only-flip", ("Хоёр зөрүүг сольсон ч тэмдгийг солиогүй. Диагоналиуд перпендикуляр биш болно.", "The two gaps were swapped but no sign was changed. The diagonals would not be perpendicular."))],
             (f"$AC$-ийн дундаж цэг $M{pt(*M)}$. $M$-ээс $C$ хүртэл $x$-ийн өөрчлөлт ${hx}$, $y$-ийн өөрчлөлт ${hy}$. Нөгөө диагональ перпендикуляр бөгөөд тэнцүү тул өөрчлөлт нь ${-hy}$ ба ${hx}$, эсвэл ${hy}$ ба ${-hx}$: {two(b, d)}.", f"The midpoint of $AC$ is $M{pt(*M)}$. From $M$ to $C$, $x$ changes by ${hx}$ and $y$ changes by ${hy}$. The other diagonal is equal and perpendicular, so its changes are ${-hy}$ and ${hx}$, or ${hy}$ and ${-hx}$: {two(b, d)}."),
             ("Квадратын диагоналиуд тэнцүү, перпендикуляр, нэг дундаж цэгтэй.", "The diagonals of a square are equal and perpendicular, and share a midpoint."), [f"Eq({D2(a, b)}, {D2(b, c)})", f"Eq({D2(a, b)}+{D2(b, c)}, {D2(a, c)})", f"Eq({D2(a, d)}, {D2(b, c)})", f"Eq({D2(a, d)}, {D2(d, c)})"], fig=gr({"A": a, "C": c}, ["AC"]))


@H.kind("multi-step", 3, [(Q(3, 4), 1, -4), (Q(-4, 3), 5, -5), (Q(2), 4, -1)])
def _(m, p, q):
    gap, pm = p - q, -1 / m
    x = Q(gap) / (m - pm)
    f = (x, pm * x + p)
    v = d2((0, p), f)
    assert v.q == 1 and f[1] == m * x + q
    return P(f"{Y(m, p)} ба {Y(m, q)} параллель шулуунуудын хоорондох зайн яг утгыг олоорой. Зайг хоёр шулуунд перпендикуляр хэрчмээр хэмжинэ.", f"Find the exact distance between the parallel lines {Y(m, p)} and {Y(m, q)}. It is measured along a segment perpendicular to both lines.",
             rn(v), [(n(gap), "halfway", ("Энэ нь босоо чиглэлийн зөрүү. Перпендикуляр зай үүнээс богино.", "That is the vertical gap. The perpendicular distance is shorter.")), (n(abs(gap / m)), "halfway", ("Энэ нь хэвтээ чиглэлийн зөрүү. Перпендикуляр зай үүнээс богино.", "That is the horizontal gap. The perpendicular distance is shorter.")), (n(v), "no-root"), (n(abs(p + q)), "arith", ("Нэг шулуун $y$ тэнхлэгийг координатын эхээс доогуур огтолдгийг анхаараарай.", "Notice that one line crosses the $y$-axis below the origin."))],
             (f"${pt(0, p)}$ цэгийг дайрсан перпендикуляр шулуун {Y(pm, p)}. Энэ нь хоёр дахь шулууныг ${pt(*f)}$ цэгт огтолно. Зай нь ${ds((0, p), f)}$.", f"The perpendicular line through ${pt(0, p)}$ is {Y(pm, p)}. It meets the second line at ${pt(*f)}$. The distance is ${ds((0, p), f)}$."),
             ("Нэг шулуун дээр цэг аваад түүгээр перпендикуляр татаарай.", "Take a point on one line and draw the perpendicular through it."), [f"Eq({D2((0, p), f)}, {v})", on(m, q, f), on(pm, p, f)], fig=gr(lines=[(m, p), (m, q)]))


@H.kind("modelling", 3, [(14, 13, 15), (21, 10, 17), (21, 20, 13)])
def _(c, r, q):
    x = Q(r * r - q * q + c * c, 2 * c)
    y = whole(r * r - x * x)
    assert x.q == 1 and 0 < x < c
    fig = geo_fig({"A": (0, 0), "B": (c, 0), "P": (x, y), "u": (-0.1 * c, 0), "v": (1.1 * c, 0)}, [seg("u", "A"), seg("A", "B", str(c)), seg("B", "v"), seg("A", "P", str(r), color="accent"), seg("B", "P", str(q), color="accent")], show="ABP", height=180)
    return P(f"Далайн эрэг $x$ тэнхлэгийн дагуу, нэг нэгж нь $1$ км. $A(0,\\ 0)$ ба $B({c},\\ 0)$ цэгт гэрэлт цамхаг байна. Далайд яваа $P$ завь $A$-аас ${r}$ км, $B$-ээс ${q}$ км зайтай, $y > 0$ талд байна. $P$-ийн координатыг олоорой.", f"A coast runs along the $x$-axis and one unit is $1$ km. There are lighthouses at $A(0,\\ 0)$ and $B({c},\\ 0)$. A boat $P$ at sea is ${r}$ km from $A$ and ${q}$ km from $B$, on the side where $y > 0$. Find the coordinates of $P$.",
             w((x, y)), [(w((c - x, y)), "order", ("$A$ ба $B$-ээс хэмжсэн зайг сольжээ.", "The distances from $A$ and $B$ are swapped.")), (w((Q(c, 2), y)), "arith", ("$PA \\ne PB$ тул завь $AB$-ийн яг дундын харалдаа байхгүй.", "As $PA \\ne PB$, the boat is not level with the middle of $AB$.")), (w((y, x)), "order", ("$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates are swapped."))],
             (f"$x^2 + y^2 = {r*r}$, $(x - {c})^2 + y^2 = {q*q}$. Эхнийхээс хоёр дахийг хасвал ${2*c}x - {c*c} = {r*r-q*q}$, $x = {x}$. $y^2 = {r*r} - {x*x} = {y*y}$, $y = {y}$.", f"$x^2 + y^2 = {r*r}$ and $(x - {c})^2 + y^2 = {q*q}$. Subtracting the second from the first gives ${2*c}x - {c*c} = {r*r-q*q}$, so $x = {x}$. $y^2 = {r*r} - {x*x} = {y*y}$, so $y = {y}$."),
             ("$P$ хоёр тойрог дээр зэрэг оршино. Тэгшитгэлүүдийг нь хасаарай.", "$P$ lies on two circles at once. Subtract their equations."), [f"Eq({x}**2+{y}**2, {r}**2)", f"Eq(({x}-{c})**2+{y}**2, {q}**2)"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг зурж, нөхцөл бүрийг тэгшитгэл болгоорой.", "Draw a picture and turn every condition into an equation."),
         ("Координатын аргыг шинэ нөхцөлд хэрэглэх.", "Use coordinates in a new situation."),
         ("Цэгийг үсгээр тэмдэглээд мэдэж байгаа зүйлээ зай, налалтаар бичнэ.", "Name the point with letters and write what you know with distances and slopes."))


@X.kind("reverse", 4, [(2, 1), (9, 2), (8, 1)])
def _(p, q):
    s, t = 2 * (p + q), p * p + q * q
    d = whole(s * s - 4 * t)
    r1, r2 = (s - d) // 2, (s + d) // 2
    assert r1 * r2 == t and r1 + r2 == s
    k = lambda a, b: f"$r = {a},\\ r = {b}$"
    return P(f"Тойрог $x$ ба $y$ тэнхлэгийг хоёуланг нь шүргэж, $P({p},\\ {q})$ цэгийг дайрна. Ийм тойргийн $r$ радиусын боломжит хоёр утгыг олоорой.", f"A circle touches both the $x$-axis and the $y$-axis and passes through $P({p},\\ {q})$. Find both possible values of its radius $r$.",
             k(r1, r2), [(f"$r = {r2}$", "one-of-two"), (f"$r = {r1}$", "one-of-two"), (k(q, p), "arith", ("$P$ цэгийн координат радиус биш. Төв нь $(r,\\ r)$.", "The coordinates of $P$ are not the radius. The centre is $(r,\\ r)$."))],
             (f"Төв нь $(r,\\ r)$ тул $({p} - r)^2 + ({q} - r)^2 = r^2$. Эндээс $r^2 - {s}r + {t} = 0$, $(r - {r1})(r - {r2}) = 0$.", f"The centre is $(r,\\ r)$, so $({p} - r)^2 + ({q} - r)^2 = r^2$. This gives $r^2 - {s}r + {t} = 0$, that is $(r - {r1})(r - {r2}) = 0$."),
             ("Хоёр тэнхлэгийг шүргэдэг тойргийн төв тэнхлэг бүрээс хэр хол вэ?", "How far from each axis is the centre of a circle that touches both?"), [f"Eq(({p}-{r})**2+({q}-{r})**2, {r}**2)" for r in (r1, r2)])


@X.kind("multi-step", 4, [((0, 0), (6, 0), (3, 4)), ((-2, 1), (4, 1), (-5, 5)), ((-6, -4), (6, -4), (-1, 8))])
def _(a, b, c):
    u, v = add(b, a, -1), add(c, a, -1)
    p, q = whole(d2(a, b)), whole(d2(a, c))
    e = add(a, u, Q(q, p))  # on the ray AB, as far from A as C
    N_, M, ls = mid(e, c), mid(b, c), sl(a, c)
    m, k = line(a, N_)
    assert p != q
    gd = dict(x=(-6, 6), y=(-6, 6)) if max(map(abs, a + b + c)) <= 6 else dict(x=(-8, 8), y=(-6, 10))
    return P("Зураг дээрх $ABC$ гурвалжны $A$ өнцгийн биссектрисийг агуулсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "Write the equation of the line that contains the bisector of the angle at $A$ of triangle $ABC$ in the figure, in the form $y = mx + b$.",
             Y(m, k), [(Y(*line(a, M)), "halfway", ("Энэ нь $A$-аас татсан медиан. $AB \\ne AC$ тул биссектрис биш.", "That is the median from $A$. As $AB \\ne AC$, it is not the bisector.")), (Y(ls / 2, thru(ls / 2, a)), "arith", ("$AC$-ийн налалтыг хагаслажээ. Өнцгийг хагаслахад налалт хагасладаггүй.", "The slope of $AC$ was halved. Halving an angle does not halve the slope.")), (Y(ls, thru(ls, a)), "halfway", ("Энэ нь $AC$ шулуун.", "That is the line $AC$."))],
             (f"$AC = {q}$. $AB$ цацраг дээр $AE = {q}$ байх $E{pt(*e)}$ цэгийг авна. Адил хажуут $AEC$ гурвалжинд $A$ оройн биссектрис нь медиан тул $EC$-ийн дундаж ${pt(*N_)}$ цэгийг дайрна. $A{pt(*a)}$-г мөн дайрах тул {Y(m, k)}.", f"$AC = {q}$. Take $E{pt(*e)}$ on the ray $AB$ with $AE = {q}$. In the isosceles triangle $AEC$ the bisector from $A$ is also the median, so it passes through the midpoint ${pt(*N_)}$ of $EC$. It also passes through $A{pt(*a)}$, so {Y(m, k)}."),
             ("$AB$ цацраг дээр $AC$-тэй тэнцүү хэрчим тавьж адил хажуут гурвалжин байгуулаарай.", "Mark off the length $AC$ on the ray $AB$ to make an isosceles triangle."),
             [on(m, k, a), f"Eq({p}*({v[0]}+({v[1]})*({S(m)})), {q}*({u[0]}+({u[1]})*({S(m)})))"], fig=gr({"A": a, "B": b, "C": c}, ["ABCA"], **gd))


@X.kind("multi-step", 4, [((8, 0), (0, 0), 4), ((6, -4), (0, 2), 6), ((-3, 5), (5, 1), 8)])
def _(a, c, r):
    m, v = mid(a, c), r * r // 4
    PP = f"({lin(2, -a[0])},\\ {lin(2, -a[1], 'y')})"
    sq = lambda i, t: f"({lin(2, -a[i]-c[i], t)})^2"
    return P(f"$P$ цэг {circ(c, r*r)} тойргоор хөдөлнө. $M$ нь {nm('A', a)} цэгийг $P$-тэй холбосон хэрчмийн дундаж цэг. $M$ цэг мөн тойрог зурна. Тэр тойргийн тэгшитгэлийг $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрээр бичээрэй.", f"Point $P$ moves along the circle {circ(c, r*r)}. $M$ is the midpoint of the segment that joins {nm('A', a)} to $P$. The point $M$ also draws a circle. Write the equation of that circle in the form $(x - h)^2 + (y - k)^2 = r^2$.",
             circ(m, v), [(circ(m, r * r), "not-halved", ("Төв зөв. $A$-аас хэмжсэн зай хоёр дахин багасдаг тул радиус бас хоёр дахин багасна.", "The centre is right. The distances from $A$ are halved, so the radius is halved too.")), (circ(m, r * r // 2), "arith", ("Радиус хоёр дахин багасахад $r^2$ дөрөв дахин багасна.", "When the radius is halved, $r^2$ becomes four times as small.")), (circ(c, v), "halfway", ("Төв нь хөдөлнө. Шинэ төв нь $A$ ба хуучин төвийн дундаж цэг.", "The centre moves. The new one is the midpoint of $A$ and the old centre."))],
             (f"$M(x,\\ y)$ бол $P$ цэг ${PP}$ байна. Тойргийн тэгшитгэлд тавибал ${sq(0, 'x')} + {sq(1, 'y')} = {r*r}$. $4$-т хуваахад {circ(m, v)}.", f"If $M(x,\\ y)$, then $P$ is ${PP}$. In the equation of the circle this gives ${sq(0, 'x')} + {sq(1, 'y')} = {r*r}$. Dividing by $4$ gives {circ(m, v)}."),
             ("$M(x,\\ y)$ гэж аваад $P$-г $x$, $y$-ээр илэрхийлээрэй.", "Take $M(x,\\ y)$ and write $P$ in terms of $x$ and $y$."),
             [f"Eq({D2(mid(a, q), m)}, {v})" for q in ((c[0] + r, c[1]), (c[0], c[1] - r))])


@X.kind("figure", 4, [((0, 0), (8, 6), (-1, 8), 3), ((-6, 3), (6, -2), (1, 12), 3), ((1, 1), (9, -5), (8, 7), 2)])
def _(a, b, c, r):
    L_, s0 = whole(d2(a, b)), area(a, b, c)
    h = 2 * s0 / L_
    s = Q(L_) * (h + r) / 2
    dt = (c[0] - a[0]) * (b[0] - a[0]) + (c[1] - a[1]) * (b[1] - a[1])
    assert h > r and 0 <= dt <= L_ * L_
    x = (min(a[0], b[0], c[0] - r) - 1, max(a[0], b[0], c[0] + r) + 1)
    y = (min(a[1], b[1], 0) - 1, max(a[1], b[1], c[1] + r) + 1)
    return P(f"$C$ цэг $K{pt(*c)}$ төвтэй, ${r}$ радиустай тойргоор хөдөлнө. $A{pt(*a)}$, $B{pt(*b)}$ бол $ABC$ гурвалжны талбайн хамгийн их утгыг олоорой.", f"Point $C$ moves along the circle with centre $K{pt(*c)}$ and radius ${r}$. The points $A{pt(*a)}$ and $B{pt(*b)}$ are fixed. Find the greatest possible area of triangle $ABC$.",
             n(s), [(n(s0), "halfway", ("Энэ нь $ABK$ гурвалжны талбай. Тойрог дээрх $C$ цэг шулуунаас илүү холдож чадна.", "That is the area of triangle $ABK$. A point $C$ on the circle can be farther from the line.")), (n(Q(L_) * (h - r) / 2), "arith", ("Энэ нь хамгийн бага талбай.", "That is the least possible area.")), (n(Q(L_) * (h + r)), "not-halved", ("Гурвалжны талбайн томьёонд $\\frac{1}{2}$ үржүүлэгч бий.", "The area formula of a triangle has the factor $\\frac{1}{2}$."))],
             (f"$AB = {L_}$. $ABK$ гурвалжны талбай ${rat(s0)}$ тул $K$-ээс $AB$ шулуун хүртэлх зай $\\frac{{2 \\cdot {rat(s0)}}}{{{L_}}} = {rat(h)}$. $C$-ээс $AB$ хүртэлх хамгийн их зай ${rat(h)} + {r} = {rat(h+r)}$. Талбай $\\frac{{1}}{{2}} \\cdot {L_} \\cdot {rat(h+r)} = {rat(s)}$.", f"$AB = {L_}$. Triangle $ABK$ has area ${rat(s0)}$, so the distance from $K$ to the line $AB$ is $\\frac{{2 \\cdot {rat(s0)}}}{{{L_}}} = {rat(h)}$. The greatest distance from $C$ to $AB$ is ${rat(h)} + {r} = {rat(h+r)}$. The area is $\\frac{{1}}{{2}} \\cdot {L_} \\cdot {rat(h+r)} = {rat(s)}$."),
             ("$AB$ суурь өөрчлөгдөхгүй. $C$ шулуунаас хамгийн хол хаана байх вэ?", "The base $AB$ does not change. Where is $C$ farthest from the line?"), [f"Eq(({X2(a, b, c)}/sqrt({D2(a, b)})+{r})*sqrt({D2(a, b)})/2, {S(s)})"], fig=gr({"A": a, "B": b, "K": c}, ["AB", rnd(c, r)], x=x, y=y))


CNT = [("(0,\\ 4)", "(3,\\ 0)", 4, "$AC = BC$: $x = -\\frac{7}{6}$. $AB = BC = 5$: $x = -2$, $x = 8$. $AB = AC = 5$: $x = -3$ ($x = 3$ нь $B$ цэг өөрөө). Нийт $4$ цэг.", "$AC = BC$: $x = -\\frac{7}{6}$. $AB = BC = 5$: $x = -2$, $x = 8$. $AB = AC = 5$: $x = -3$ ($x = 3$ is $B$ itself). That makes $4$ points.",
        [(1, "one-of-two", ("Зөвхөн $AC = BC$ тохиолдлыг авчээ. Тэнцүү хоёр тал өөр хос байж болно.", "Only the case $AC = BC$ was counted. Another pair of sides may be equal.")), (5, "arith", ("$x = 3$ цэг $B$-тэй давхцах тул гурвалжин үүсэхгүй.", "The point $x = 3$ is $B$ itself, so there is no triangle.")), (3, "arith", ("Нэг тохиолдол нь хоёр цэг өгнө.", "One of the cases gives two points."))],
        ["Eq(Rational(-7,6)**2+16, (Rational(-7,6)-3)**2)", "Eq((-2-3)**2, 25)", "Eq((8-3)**2, 25)", "Eq((-3)**2+16, 25)"]),
       ("(1,\\ \\sqrt{3})", "(0,\\ 0)", 2, "$AB = 2$. $AC = BC$: $x = 2$. $AB = BC$: $x = -2$, $x = 2$. $AB = AC$: $x = 2$ ($x = 0$ нь $B$ цэг өөрөө). $x = 2$ үед гурвалжин адил талт. Нийт $2$ цэг.", "$AB = 2$. $AC = BC$: $x = 2$. $AB = BC$: $x = -2$, $x = 2$. $AB = AC$: $x = 2$ ($x = 0$ is $B$ itself). At $x = 2$ the triangle is equilateral. That makes $2$ points.",
        [(1, "one-of-two", ("$x$ тэнхлэгийн сөрөг талыг бас шалгаарай.", "Check the negative side of the $x$-axis too.")), (4, "arith", ("$x = 2$ цэг гурван тохиолдолд гурвууланд нь гарна. Нэг удаа тоолно.", "The point $x = 2$ appears in all three cases. Count it once.")), (3, "arith", ("Нэг цэгийг давхар тоолсон, эсвэл $B$ цэгийг өөрийг нь оруулжээ.", "A point was counted twice, or the point $B$ itself was included."))],
        ["Eq((2-1)**2+3, 4)", "Eq((-2)**2, 1+3)", "Eq(solveset(Symbol('x')**2-((Symbol('x')-1)**2+3), Symbol('x')), {2})"]),
       ("(0,\\ 2)", "(4,\\ 2)", 5, "$AB = 4$. $AC = BC$: $x = 2$. $AB = AC$: $x = \\pm 2\\sqrt{3}$. $AB = BC$: $x = 4 \\pm 2\\sqrt{3}$. Нийт $5$ цэг.", "$AB = 4$. $AC = BC$: $x = 2$. $AB = AC$: $x = \\pm 2\\sqrt{3}$. $AB = BC$: $x = 4 \\pm 2\\sqrt{3}$. That makes $5$ points.",
        [(1, "one-of-two", ("Зөвхөн $AC = BC$ тохиолдлыг авчээ. Тэнцүү хоёр тал өөр хос байж болно.", "Only the case $AC = BC$ was counted. Another pair of sides may be equal.")), (3, "one-of-two", ("$AB = AC$ ба $AB = BC$ тохиолдол бүр хоёр цэг өгнө.", "Each of the cases $AB = AC$ and $AB = BC$ gives two points.")), (4, "arith", ("$AC = BC$ тохиолдлыг орхижээ.", "The case $AC = BC$ was left out."))],
        ["Eq((2*sqrt(3))**2+4, 16)", "Eq((4+2*sqrt(3)-4)**2+4, 16)", "Eq(2**2+4, (2-4)**2+4)"])]


@X.kind("open", 4, [0, 1, 2])
def _(i):
    A_, B_, k, ym, ye, wr, chk = CNT[i]
    return P(f"$A{A_}$ ба $B{B_}$ цэг өгөв. $C$ цэг $x$ тэнхлэг дээр оршино. $ABC$ адил хажуут гурвалжин болох $C$ цэг нийт хэд байх вэ? Адил талт гурвалжинг адил хажуутад тооцно.", f"The points are $A{A_}$ and $B{B_}$. Point $C$ lies on the $x$-axis. For how many points $C$ is $ABC$ an isosceles triangle? An equilateral triangle counts as isosceles.",
             n(k), [(n(t), *q) for t, *q in wr], (ym, ye),
             ("Гурван тохиолдлыг тусад нь үзээрэй: $AC = BC$, $AB = AC$, $AB = BC$.", "Look at three cases: $AC = BC$, $AB = AC$ and $AB = BC$."), chk)


PARTS = [A, B, C, D, E, F_, G, H, X]
