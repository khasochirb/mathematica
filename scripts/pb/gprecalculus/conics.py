# -*- coding: utf-8 -*-
"""Precalculus · Conic sections.

Skill: move between a distance rule, an equation, a graph and a story for the
circle, the parabola with focus and directrix, the ellipse and the hyperbola,
and tie them to the rest of the course (roots, |x|, exponentials,
logarithms, the number of solutions as a parameter moves).
What goes wrong: a half curve taken for the whole curve, a condition of
existence forgotten, half axes mixed with whole axes, a^2 read from the bigger
denominator of a hyperbola, the line a graph approaches read from the leading
term only, the focal rule not used where coordinates are long.
Can do it: chooses the distance rule before the algebra, reads how many common
points two curves have from a picture, and turns a described curve into numbers.
Grade 12 has a bank on the same curves; no idea of that bank is repeated here.
"""
import math
import re

import sympy as sp

from bank_kit import F, P, Part, Q, S, W, ang, circle, curve, dec, geo_fig, lin, plane, polygon, pt, rat, seg, sg, table
from graph_kit import ellipse, hyperbola, sideways, two

UNIT, PREFIX = "conic-sections", "pcl-co"
TITLE = ("Конусын огтлол", "Conic Sections")
BLURB = ("Тойрог, фокустай парабол, эллипс, гипербол: зайн нөхцөл, тэгшитгэл, график, бодит загвар, муруй ба шулууны ерөнхий цэгийн тоо.",
         "Circles, parabolas with a focus, ellipses and hyperbolas: distance rules, equations, graphs, models, and how many points curves and lines share.")
MASTERY = {
    "skill": ("Дөрвөн муруйг зайн нөхцөл, тэгшитгэл, график, өгүүлбэрийн аль алинаас нь таньж, үл мэдэгдэх тоог нь олно.",
              "Recognise the four curves from a distance rule, an equation, a graph or a story, and find their unknown numbers."),
    "mistakes": [
        ("Хагас муруйг бүтэн муруй гэж үзэх.", "Taking a half curve for the whole curve."),
        ("Муруй оршин байх нөхцөлийг мартах.", "Forgetting the condition under which the curve exists."),
        ("Хагас тэнхлэгийг бүтэн тэнхлэгтэй андуурах.", "Mixing up a half axis and a whole axis."),
        ("Гиперболын $a^2$-ыг том хуваариас авах.", "Reading $a^2$ of a hyperbola from the larger denominator."),
        ("Параболын фокус, директрисийг оройн буруу талд тавих.", "Putting the focus or the directrix of a parabola on the wrong side of the vertex."),
    ],
    "canDo": ("Эхлээд зайн нөхцөлийг хэрэглэж тооцоог богиносгон, параметрээс хамаарч ерөнхий цэгийн тоо хэрхэн өөрчлөгдөхийг зургаас уншина.",
              "Use the distance rule first to shorten the work, and read from a picture how the number of common points changes with a parameter."),
}
x, y = sp.symbols("x y")
G6, G8 = (-6, 6), (-8, 8)


# --- helpers ----------------------------------------------------------------
def w(text, tag, mn, en):
    return (text, tag, (mn, en))


def L(v):
    t = re.sub(r"(?<=\d) \\sqrt", r"\\sqrt", sp.latex(sp.nsimplify(v)))
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def E(v):
    """An exact value for a sympy check."""
    return f"({sp.sstr(sp.nsimplify(v))})"


def co(v):
    """A coefficient as printed: 1 is left out."""
    return "" if v == 1 else rat(v)


def bx(h, v="x"):
    return f"({v} {sg(-Q(h))})^2" if h else f"{v}^2"


def ci(h, k, r2):
    return f"{bx(h)} + {bx(k, 'y')} = {rat(r2)}"


def over(t, d):
    return t if d == 1 else F(t, rat(d))


def el(A, B, h=0, k=0, s="+"):
    return f"{over(bx(h), A)} {s} {over(bx(k, 'y'), B)} = 1"


def ud(A, B):
    """Opens up and down: y^2/A - x^2/B = 1."""
    return f"{over('y^2', A)} - {over('x^2', B)} = 1"


def poly(*terms, eq="0"):
    out = ""
    for c, v in terms:
        c = Q(c)
        if c == 0:
            continue
        a = abs(c)
        body = v if a == 1 and v else rat(a) + v
        out += (("-" if c < 0 else "") + body) if not out else f" {'-' if c < 0 else '+'} {body}"
    return out if eq is None else f"{out} = {eq}"


def pp(*ps):
    return ", ".join(f"${pt(*p)}$" for p in ps)


def ln(k, b):
    return f"$y = {lin(k, b)}$"


def para(q, h, k, side=False):
    """(x-h)^2 = q(y-k), or (y-k)^2 = q(x-h) with side=True."""
    a, b, v, u = (k, h, "y", "x") if side else (h, k, "x", "y")
    c = "-" if q == -1 else co(q)
    return f"{bx(a, v)} = {c}{f'({u} {sg(-Q(b))})' if b else u}"


def dist(a, b):
    return sp.sqrt((Q(a[0]) - b[0]) ** 2 + (Q(a[1]) - b[1]) ** 2)


def unit(v, u):
    t = v if isinstance(v, str) else L(v)
    return f"${t}$ {u[0]}", f"${t}$ {u[1]}"


CM, MT = ("см", "cm"), ("м", "m")
AW = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


def often(r, cl, extra, why, fb, hint, chk):
    """How often is the claim true? extra: a fourth reply (mn, en, feedback mn, feedback en)."""
    return P(f"«{cl[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{cl[1]}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.",
             AW[r], [(AW[k], "claim", fb[k]) for k in fb] + [w(extra[:2], "claim", *extra[2:])], why, hint, chk)


def oval(a, b, pts, objs, show):
    """An ellipse with its foci and other points, drawn to scale; F1 and F2 are printed as F₁ and F₂."""
    f = geo_fig({"O": (0, 0), **pts}, [circle("O", a, ry=b), *objs], show=show, height=170)
    for p in f["geo"]["points"]:
        if p["id"] in ("F1", "F2"):
            p["label"] = {"F1": "F₁", "F2": "F₂"}[p["id"]]
    return f


def halfcircle(h, k, r, s):
    return [(round(h - r * math.cos(math.pi * i / 80), 4), round(k + s * r * math.sin(math.pi * i / 80), 4)) for i in range(81)]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тойрог ба функц, муж, зай", "Circles, functions, regions and distances"),
         ("$(x - h)^2 + (y - k)^2 = r^2$ гэдэг нь цэгээс төв хүртэлх зай $r$ гэсэн үг. Тооны машин хэрэггүй.", "$(x - h)^2 + (y - k)^2 = r^2$ says that the distance to the centre is $r$. No calculator is needed."),
         ("Тойргийн тэгшитгэлийг график, муж, зайн хүснэгттэй холбох.", "Connect the equation of a circle with graphs, regions and tables of distances."),
         ("Төв $(h,\\ k)$, радиус $r$. Цэг тойргийн гадна байвал төв хүртэлх зай нь $r$-ээс их.", "The centre is $(h,\\ k)$ and the radius is $r$. A point is outside the circle when its distance to the centre is greater than $r$."))


@A.kind("figure", 1, [(1, -1, 3, 1), (-2, 3, 4, -1), (0, -2, 5, 1)])
def _(h, k, r, s):
    f = lambda h, k, q, s: f"$f(x) = {k} {'+' if s > 0 else '-'} \\sqrt{{{q} - {bx(h)}}}$"
    g = lambda t: k + s * math.sqrt(max(r * r - (t - h) ** 2, 0))
    path = halfcircle(h, k, r, s)
    assert all(abs(g(a) - b) < 2e-2 for a, b in path) and all(abs(a) <= 6 and abs(b) <= 6 for a, b in path)
    return P("Зурагт $y = f(x)$ функцийн бүтэн графикийг өгчээ. Энэ нь тойргийн хагас. $f(x)$-ийн томьёог бичээрэй.",
             "The figure shows the whole graph of $y = f(x)$. It is half of a circle. Write the formula of $f(x)$.",
             f(h, k, r * r, s),
             [w(f(h, k, r * r, -s), "wrong-half", "Энэ нь тойргийн нөгөө хагас. Язгуурын өмнөх тэмдгийг хараарай.", "That is the other half of the circle. Look at the sign before the root."),
              w(f(h, k, r, s), "r-not-squared", "Язгуур дотор радиусын квадрат байх ёстой.", "The square of the radius belongs under the root."),
              w(f(h, -k, r * r, s), "centre-sign", "Төвийн $y$ координатын тэмдгийг алджээ.", "The sign of the $y$-coordinate of the centre is wrong.")],
             (f"Төв ${pt(h, k)}$, $r = {r}$. ${ci(h, k, r*r)}$ тэгшитгэлээс $y$-ийг олоход хоёр хагас гарна. Зурагт {'дээд' if s > 0 else 'доод'} хагас байгаа тул язгуурын өмнө ${'+' if s > 0 else '-'}$ тэмдэг бичнэ.",
              f"The centre is ${pt(h, k)}$ and $r = {r}$. Solving ${ci(h, k, r*r)}$ for $y$ gives two halves. The figure shows the {'upper' if s > 0 else 'lower'} half, so the root has the sign ${'+' if s > 0 else '-'}$."),
             ("Бүтэн тойргийн төв ба радиусыг олоод тэгшитгэлээс $y$-ийг олоорой.", "Find the centre and radius of the whole circle, then solve its equation for $y$."),
             [f"Eq({k} + ({s})*sqrt({r*r} - ({a} - ({h}))**2), {b})" for a, b in ((h, k + s * r), (h + r, k), (h - r, k))], fig=plane(paths=[path]))


@A.kind("figure", 2, [(6, "|x|", 1, 90), (4, "-|x|", -1, 270), (6, "\\sqrt{3}|x|", 3, 60)])
def _(r, t, k2, deg):
    """k2: the slope of the right ray, squared and signed."""
    a0 = Q(180 - deg, 2)
    v = Q(deg, 360) * r * r
    q = lambda c: f"${rat(c)}\\pi$"
    k = math.copysign(math.sqrt(abs(k2)), k2)
    arc_ = [(round(r * math.cos(math.radians(a0 + deg * i / 80)), 4), round(r * math.sin(math.radians(a0 + deg * i / 80)), 4)) for i in range(81)]
    assert all(b >= k * abs(a) - 1e-3 for a, b in arc_) and abs(arc_[0][1] - k * abs(arc_[0][0])) < 1e-3
    z = 8 / max(1, abs(k))
    return P(f"Зурагт $x^2 + y^2 \\le {r*r}$ ба $y \\ge {t}$ нөхцөлийг зэрэг хангах мужийг будсан. Мужийн талбайг олоорой. Хариунд $\\pi$-г үлдээнэ.",
             f"The figure shades the region where both $x^2 + y^2 \\le {r*r}$ and $y \\ge {t}$. Find its area. Leave $\\pi$ in the answer.",
             q(v), [w(q(r * r - v), "wrong-part", "Энэ нь дугуйн будаагүй хэсгийн талбай.", "That is the area of the part of the disc that is not shaded."),
                    w(q(r * r), "whole", "Энэ нь бүтэн дугуйн талбай.", "That is the area of the whole disc."),
                    w(q(Q(r * r, 2)), "half", "Энэ нь $x$ тэнхлэгийн дээд талын хагас дугуйн талбай.", "That is the area of the half disc above the $x$-axis.")],
             (f"$y = {t}$ графикийн хоёр цацрагийн хоорондох, будсан талын өнцөг ${deg}^\\circ$. Талбай нь ${F(deg, 360)} \\cdot {r*r}\\pi = {rat(v)}\\pi$.",
              f"On the shaded side the two rays of the graph $y = {t}$ make an angle of ${deg}^\\circ$. The area is ${F(deg, 360)} \\cdot {r*r}\\pi = {rat(v)}\\pi$."),
             ("Будсан муж бол сектор. Төв өнцгийг нь олоорой.", "The shaded region is a sector. Find its central angle."),
             [f"Eq(pi*{r*r}*{deg}/360, {S(v)}*pi)", f"Eq(tan(pi*{S(a0)}/180)**2, {abs(k2)})"],
             fig=plane(x=G8, y=G8, paths=[*ellipse(0, 0, r, r), [(-z, k * z), (0, 0), (z, k * z)]], regions=[[(0, 0), *arc_]]))


@A.kind("reverse", 2, [(2, 6, 3), (-2, 6, 3), (-9, -2, 6)])
def _(a, b, c):
    v = Q(a * b, c)
    D, E_ = -(a + b), -(c + v)
    assert D * D / 4 + E_ * E_ / 4 - a * b > 0 and v != c
    return P(f"Тойрог $x$ тэнхлэгийг $x = {a}$ ба $x = {b}$, $y$ тэнхлэгийг $y = {c}$ үед огтолно. Тойрог $y$ тэнхлэгийг бас нэг цэгт огтолно. Тэр цэгийн $y$ координатыг олоорой.",
             f"A circle crosses the $x$-axis at $x = {a}$ and $x = {b}$, and the $y$-axis at $y = {c}$. It crosses the $y$-axis at one more point. Find the $y$-coordinate of that point.",
             f"${rat(v)}$", [w(f"${a+b-c}$", "sum-product", "Хоёр тэнхлэг дээрх огтлолцлын нийлбэрийг тэнцүүлжээ. Тэнцүү байдаг нь үржвэр.", "The sums of the crossings on the two axes were made equal. It is the products that are equal."),
                            w(f"${rat(-v)}$", "sign", "Тоо нь зөв, тэмдэг нь буруу. $x$-үүдийн үржвэрийн тэмдгийг шалгаарай.", "The size is right but the sign is wrong. Check the sign of the product of the two $x$ values."),
                            w(f"${a*b}$", "unfinished", "Энэ нь хоёр огтлолцлын үржвэр. Өгөгдсөн $y$-д хуваах үлджээ.", "That is the product of the two crossings. It still has to be divided by the given $y$.")],
             (f"$x^2 + y^2 + Dx + Ey + F = 0$ гэе. $y = 0$ үед шийдүүдийн үржвэр $F = {a*b}$. $x = 0$ үед ч шийдүүдийн үржвэр $F$ тул нөгөө $y$ нь ${rat(v)}$.",
              f"Let the circle be $x^2 + y^2 + Dx + Ey + F = 0$. For $y = 0$ the product of the roots is $F = {a*b}$. For $x = 0$ the product of the roots is $F$ too, so the other $y$ is ${rat(v)}$."),
             ("Ерөнхий тэгшитгэлд $y = 0$, дараа нь $x = 0$ гэж тавиад шийдүүдийн үржвэрийг хараарай.", "Put $y = 0$ and then $x = 0$ in the general equation and look at the product of the roots."),
             [f"Eq(({z})**2 + ({D})*({z}) + ({a*b}), 0)" for z in (a, b)] + [f"Eq(({S(z)})**2 + ({S(E_)})*({S(z)}) + ({a*b}), 0)" for z in (c, v)])


@A.kind("modelling", 2, [((3, 4), (0, 0), (15, 9), (-5, 10)), ((-2, 5), (1, 1), (6, -10), (-8, -3)), ((4, -1), (0, 2), (-4, -7), (9, 11))])
def _(p, a, b, c):
    d = [dist(p, t) for t in (a, b, c)]
    assert all(v.is_Integer for v in d)
    u = (Q(b[0] - a[0]), Q(b[1] - a[1]))
    t = ((p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]) / (u[0] ** 2 + u[1] ** 2)
    q = (2 * (a[0] + t * u[0]) - p[0], 2 * (a[1] + t * u[1]) - p[1])  # the other common point of the first two circles
    assert dist(q, a) == d[0] and dist(q, b) == d[1] and dist(q, c) != d[2]
    o = lambda k: table([("Станц", "Station")[k], "$A$", "$B$", "$C$"], [[("Координат", "Coordinates")[k], *[f"${pt(*t)}$" for t in (a, b, c)]], [("Зай, км", "Distance, km")[k], *[f"${v}$" for v in d]]])
    return P(f"Аврагчид төөрсөн аялагчийн дохиог гурван станцаар хүлээн авчээ. Хүснэгтэд станц бүрийн координат ба дохио хүртэлх зайг өгөв. Нэг нэгж нь $1$ км. Дохио гарсан цэгийн координатыг олоорой.{o(0)}",
             f"Rescuers receive the signal of a lost traveller at three stations. The table gives the coordinates of each station and its distance from the signal. One unit is $1$ km. Find the coordinates of the point the signal comes from.{o(1)}",
             f"${pt(*p)}$", [w(f"${pt(*q)}$", "one-of-two", "Энэ цэг $A$ ба $B$ хүртэлх зайг хангана, харин $C$ хүртэлх зай таарахгүй.", "This point fits the distances to $A$ and $B$, but not the distance to $C$."),
                            w(f"${pt(p[1], p[0])}$", "swap-xy", "$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates are swapped."),
                            w(f"${pt(-p[0], -p[1])}$", "sign", "Хоёр координатын тэмдэг эсрэг байна.", "Both signs are the wrong way round.")],
             (f"Станц бүр нэг тойрог өгнө. Тойргуудын тэгшитгэлийг хос хосоор нь хасахад $x^2$, $y^2$ устаж, хоёр шугаман тэгшитгэл үлдэнэ. Шийд нь ${pt(*p)}$.",
              f"Each station gives a circle. Subtracting the equations in pairs removes $x^2$ and $y^2$ and leaves two linear equations. Their solution is ${pt(*p)}$."),
             ("Гурван тойргийн тэгшитгэлийг бичээд нэгийг нь нөгөөгөөс нь хасаарай.", "Write the equations of the three circles and subtract one from another."),
             [f"Eq(({p[0]}-({t[0]}))**2 + ({p[1]}-({t[1]}))**2, {v}**2)" for t, v in zip((a, b, c), d)])


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    ex = ("зөвхөн $D = E$ үед", "only when $D = E$", "$D$ ба $E$ тэнцүү байх шаардлагагүй. Өөр утгаар шалгаарай.", "$D$ and $E$ need not be equal. Test other values.")
    gen = "$x^2 + y^2 + Dx + Ey + F = 0$"
    r2 = "$r^2 = \\frac{D^2 + E^2}{4} - F$"
    hint = ("Бүтэн квадрат ялгаад баруун талын тоо ямар тэмдэгтэй болохыг хараарай.", "Complete the squares and look at the sign of the number on the right.")
    if i == 0:
        return often("a", (f"Хэрэв $F < 0$ бол {gen} тэгшитгэлийн график тойрог байна.", f"If $F < 0$, the graph of {gen} is a circle."), ex,
                     (f"{r2}. Эхний нэмэгдэхүүн сөрөг биш, $-F$ эерэг тул $r^2 > 0$.", f"{r2}. The first term is not negative and $-F$ is positive, so $r^2 > 0$."),
                     {"s": ("$F < 0$ үед $r^2$ сөрөг болох жишээ олох гээд үзээрэй. Ийм жишээ байхгүй.", "Try to find an example with $F < 0$ and a negative $r^2$. There is none."), "n": ("$x^2 + y^2 - 1 = 0$ тойргийг шалгаарай.", "Test the circle $x^2 + y^2 - 1 = 0$.")}, hint,
                     ["Gt(Symbol('d', real=True)**2 + Symbol('e', real=True)**2 + Symbol('f', positive=True), 0)"])
    if i == 1:
        return often("s", (f"Хэрэв $F > 0$ бол {gen} тэгшитгэлийн график тойрог байна.", f"If $F > 0$, the graph of {gen} is a circle."), ex,
                     (f"{r2}. $D = 4$, $E = 0$, $F = 1$ үед $r^2 = 3$, тойрог. $D = E = 0$, $F = 1$ үед $r^2 = -1$, график хоосон.", f"{r2}. For $D = 4$, $E = 0$, $F = 1$ we get $r^2 = 3$, a circle. For $D = E = 0$, $F = 1$ we get $r^2 = -1$ and an empty graph."),
                     {"a": ("$x^2 + y^2 + 1 = 0$ тэгшитгэлийг шалгаарай.", "Test the equation $x^2 + y^2 + 1 = 0$."), "n": ("$x^2 + y^2 + 4x + 1 = 0$ тэгшитгэлийг шалгаарай.", "Test the equation $x^2 + y^2 + 4x + 1 = 0$.")}, hint, ["Eq(Rational(4**2 + 0, 4) - 1, 3)", "Lt(Rational(0, 4) - 1, 0)"])
    return often("n", (f"Хэрэв $D = 0$, $E = 0$, $F > 0$ бол {gen} тэгшитгэлийн график тойрог байна.", f"If $D = 0$, $E = 0$ and $F > 0$, the graph of {gen} is a circle."),
                 ("зөвхөн $F = 1$ үед", "only when $F = 1$", "$F = 1$ үед $x^2 + y^2 = -1$ болно. Квадратуудын нийлбэр сөрөг байж чадахгүй.", "For $F = 1$ the equation is $x^2 + y^2 = -1$. A sum of squares cannot be negative."),
                 ("Тэгшитгэл $x^2 + y^2 = -F$ болно. Зүүн тал сөрөг биш, баруун тал сөрөг тул нэг ч цэг хангахгүй.", "The equation becomes $x^2 + y^2 = -F$. The left side is not negative and the right side is, so no point satisfies it."),
                 {"a": ("$F = 4$ гэж аваад $x^2 + y^2$ хэдтэй тэнцэхийг хараарай.", "Take $F = 4$ and see what $x^2 + y^2$ must equal."), "s": ("$F$-ийн ямар ч эерэг утганд $r^2 = -F$ сөрөг байна.", "For every positive $F$ the value $r^2 = -F$ is negative.")}, hint, ["Lt(-Symbol('F', positive=True), 0)"])


@A.kind("reverse", 3, [(3, -2, 1, 1), (-1, 4, 2, 3), (2, 1, -1, -3)])
def _(h, k, a, b):
    s, q = h * h + k * k, (a - h) ** 2 + (b - k) ** 2
    lo = s - q
    assert lo < s and lo == -(a * a + b * b - 2 * a * h - 2 * b * k)
    g = poly((1, "x^2"), (1, "y^2"), (-2 * h, "x"), (-2 * k, "y"), eq=None) + " + F = 0"
    left = f"{bx(h)} + {bx(k, 'y')} = {s} - F"
    return P(f"$P{pt(a, b)}$ цэг ${g}$ тойргийн гадна оршино. $F$-ийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The point $P{pt(a, b)}$ lies outside the circle ${g}$. Write all possible values of $F$ as a double inequality.",
             f"${lo} < F < {s}$", [w(f"$F > {lo}$", "existence", "Тойрог оршин байх нөхцөлийг мартжээ. $r^2$ эерэг байх ёстой.", "The condition for the circle to exist was forgotten. $r^2$ must be positive."),
                                    w(f"$F < {lo}$", "flip", "Ийм $F$-ийн хувьд $P$ тойргийн дотор байна.", "For such $F$ the point $P$ is inside the circle."),
                                    w(f"$F < {s}$", "half", "Энэ нь зөвхөн тойрог оршин байх нөхцөл. $P$ гадна байх нөхцөлийг нэмээрэй.", "That is only the condition for a circle. Add the condition that $P$ is outside.")],
             (f"${left}$. Тойрог байхын тулд $F < {s}$. $P$-ээс төв хүртэлх зайн квадрат ${q}$. $P$ гадна байхын тулд ${q} > {s} - F$, эндээс $F > {lo}$.",
              f"${left}$. For a circle $F < {s}$. The squared distance from $P$ to the centre is ${q}$. For $P$ to be outside, ${q} > {s} - F$, so $F > {lo}$."),
             ("Хоёр нөхцөл хэрэгтэй: $r^2 > 0$ ба $P$-ээс төв хүртэлх зай $r$-ээс их.", "Two conditions are needed: $r^2 > 0$, and the distance from $P$ to the centre is greater than $r$."),
             [f"Eq(({a}-({h}))**2 + ({b}-({k}))**2, {s} - ({lo}))", f"Eq(({h})**2 + ({k})**2, {s})", f"Lt({lo}, {s})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Тойргийн шүргэгч, хөвч, тойргийн бүл", "Tangents, chords and families of circles"),
         ("Бүтэн квадрат ялгах, хоёр тэгшитгэлийг хасах, радиус шүргэгчид перпендикуляр гэдгийг хэрэглэнэ.", "Complete squares, subtract two equations, and use that the radius is perpendicular to the tangent."),
         ("Хоёр тойргийн ерөнхий хөвч, гадна цэгээс татсан шүргэгч, параметртэй тойргийг судлах.", "Work with common chords, tangents from outside points and circles with a parameter."),
         ("Шулуун тойргийг шүргэх нь төвөөс шулуун хүртэлх зай радиустай тэнцүү гэсэн үг.", "A line touches a circle when its distance from the centre equals the radius."))


@B.kind("find-the-mistake", 1, [(0,), (1,), (2,)])
def _(i):
    eq, sy, (h, k, r2), c, rows, bad, why = [
        ("2x^2 + 2y^2 + 12x - 8y - 6 = 0", "2*x**2 + 2*y**2 + 12*x - 8*y - 6", (-3, 2, 16), 2, ["x^2 + y^2 + 6x - 4y - 6 = 0", "(x + 3)^2 + (y - 2)^2 = 6 + 9 + 4", "(x + 3)^2 + (y - 2)^2 = 19", "(-3,\\ 2),\\ r = \\sqrt{19}"], 1,
         ("$2$-т хуваахад сул гишүүн $-3$ болох ёстой. Зөв үргэлжлүүлбэл $r^2 = 3 + 9 + 4 = 16$, $r = 4$.", "Dividing by $2$ must turn the constant into $-3$. Done correctly, $r^2 = 3 + 9 + 4 = 16$ and $r = 4$.")),
        ("3x^2 + 3y^2 - 6x + 24y - 57 = 0", "3*x**2 + 3*y**2 - 6*x + 24*y - 57", (1, -4, 36), 3, ["x^2 + y^2 - 2x + 8y - 19 = 0", "(x - 1)^2 + (y + 4)^2 = 19 + 1 + 4", "(x - 1)^2 + (y + 4)^2 = 24", "(1,\\ -4),\\ r = 2\\sqrt{6}"], 2,
         ("$y$-ийн хаалтад $4^2 = 16$ нэмэх ёстой байсан. Зөв үргэлжлүүлбэл $r^2 = 19 + 1 + 16 = 36$, $r = 6$.", "For the $y$ bracket $4^2 = 16$ had to be added. Done correctly, $r^2 = 19 + 1 + 16 = 36$ and $r = 6$.")),
        ("2x^2 + 2y^2 - 20x + 8y - 40 = 0", "2*x**2 + 2*y**2 - 20*x + 8*y - 40", (5, -2, 49), 2, ["x^2 + y^2 - 10x + 4y - 20 = 0", "(x - 5)^2 + (y + 2)^2 = 20 + 25 + 4", "(x - 5)^2 + (y + 2)^2 = 49", "(-5,\\ 2),\\ r = 7"], 4,
         ("Төв нь хаалтуудыг тэг болгодог цэг $(5,\\ -2)$. Радиус $7$ нь зөв.", "The centre is the point $(5,\\ -2)$ that makes the brackets zero. The radius $7$ is right.")),
    ][i]
    t = lambda q: table([("Мөр", "Line")[q], ("Бодолт", "Working")[q]], [[f"${j+1}$", f"${r}$"] for j, r in enumerate(rows)])
    fb = lambda j: ("Энэ мөр өгсөн тэгшитгэлээс зөв гарсан.", "This line follows correctly from the given equation.") if j == 1 else ("Энэ мөр өмнөх мөрөөсөө зөв гарсан. Алдаа өөр мөрөнд бий.", "This line follows correctly from the one before it. The mistake is in another line.")
    return P(f"Сурагч ${eq}$ тойргийн төв ба радиусыг олжээ. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{t(0)}",
             f"A pupil looked for the centre and radius of the circle ${eq}$. Write the number of the line where the first mistake is made.{t(1)}",
             f"${bad}$", [w(f"${j}$", "line", *fb(j)) for j in (1, 2, 3, 4) if j != bad], why,
             ("Мөр бүрийг зөвхөн өмнөх мөртэй нь харьцуулаарай.", "Compare each line only with the one before it."),
             [f"Eq(expand({c}*((x-({h}))**2 + (y-({k}))**2 - {r2}) - ({sy})), 0)"])


@B.kind("reverse", 2, [((-4, 1), (2, 1), 50), ((1, -3), (5, 1), 34), ((0, -4), (-2, 6), 60)])
def _(a, b, s):
    M = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    d2 = Q((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2, 4)
    r2 = Q(s, 2) - d2
    assert r2 > 0
    return P(f"$A{pt(*a)}$ ба $B{pt(*b)}$ цэгүүд өгчээ. $MA^2 + MB^2 = {s}$ байх бүх $M$ цэг тойрог үүсгэнэ. Энэ тойргийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"The points $A{pt(*a)}$ and $B{pt(*b)}$ are given. All points $M$ with $MA^2 + MB^2 = {s}$ form a circle. Write its equation in standard form.",
             f"${ci(*M, r2)}$", [w(f"${ci(*M, Q(s, 2))}$", "forgot-term", "Бүтэн квадрат ялгахад илүү гарсан тоог баруун тал руу шилжүүлээгүй байна.", "The number left over from completing the squares was not moved to the right."),
                                 w(f"${ci(*M, 2*r2)}$", "not-halved", "Нийлбэрт $2x^2 + 2y^2$ гарна. Баруун талыг $2$-т хуваагаагүй байна.", "The sum contains $2x^2 + 2y^2$. The right side was not divided by $2$."),
                                 w(f"${ci(-M[0], -M[1], r2)}$", "centre-sign", "Төвийн координатуудын тэмдгийг алджээ.", "The signs of the centre are wrong.")],
             (f"$M(x,\\ y)$ гэе. Зайн квадратуудыг нэмж $2$-т хуваагаад бүтэн квадрат ялгавал төв нь $AB$-ийн дундаж цэг ${pt(*M)}$, $r^2 = {F(s, 2)} - {rat(d2)} = {rat(r2)}$.",
              f"Let the point be $M(x,\\ y)$. Add the squared distances, divide by $2$ and complete the squares: the centre is the midpoint ${pt(*M)}$ of $AB$ and $r^2 = {F(s, 2)} - {rat(d2)} = {rat(r2)}$."),
             ("$M(x,\\ y)$ гэж аваад хоёр зайн квадратыг $x$, $y$-ээр бичээрэй.", "Take $M(x,\\ y)$ and write both squared distances with $x$ and $y$."),
             [f"Eq(expand((x-({a[0]}))**2 + (y-({a[1]}))**2 + (x-({b[0]}))**2 + (y-({b[1]}))**2 - {s} - 2*((x-({M[0]}))**2 + (y-({M[1]}))**2 - {S(r2)})), 0)"])


@B.kind("multi-step", 2, [((0, 0, -25), (-6, -2, 5)), ((4, 0, -10), (-2, 3, -4)), ((0, -4, -12), (2, -8, -4))])
def _(p, q):
    D, E_, F_ = (Q(u - v) for u, v in zip(p, q))
    k, b = -D / E_, -F_ / E_
    c1, c2 = (Q(-p[0], 2), Q(-p[1], 2)), (Q(-q[0], 2), Q(-q[1], 2))
    r2 = c1[0] ** 2 + c1[1] ** 2 - p[2]
    assert (k * c1[0] - c1[1] + b) ** 2 / (k * k + 1) < r2  # they really cross
    ck = (c2[1] - c1[1]) / (c2[0] - c1[0])
    assert ck * k == -1
    g = lambda t: poly((1, "x^2"), (1, "y^2"), (t[0], "x"), (t[1], "y"), (t[2], ""))
    rest = poly((D, "x"), (E_, "y"), (F_, ""))
    return P(f"${g(p)}$ ба ${g(q)}$ тойргууд хоёр цэгт огтлолцоно. Тэр хоёр цэгийг дайрсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"The circles ${g(p)}$ and ${g(q)}$ meet at two points. Write the equation of the line through these two points in the form $y = mx + b$.",
             ln(k, b), [w(ln(ck, c1[1] - ck * c1[0]), "centres", "Энэ нь хоёр төвийг дайрсан шулуун. Ерөнхий хөвч түүнд перпендикуляр.", "That is the line through the two centres. The common chord is perpendicular to it."),
                        w(ln(k, -b), "sign", "Сул гишүүний тэмдгийг алджээ.", "The sign of the constant term is wrong."), w(ln(-k, b), "sign", "Налалтын тэмдгийг алджээ.", "The sign of the slope is wrong.")],
             (f"Хоёр тэгшитгэлийг хасахад $x^2$ ба $y^2$ устаж ${rest}$ үлдэнэ. Огтлолцлын цэг бүр үүнийг хангана. Эндээс {ln(k, b)}.",
              f"Subtracting the equations removes $x^2$ and $y^2$ and leaves ${rest}$. Every common point satisfies it. Hence {ln(k, b)}."),
             ("Огтлолцлын цэгийг олох шаардлагагүй. Хоёр тэгшитгэлийг хасаж үзээрэй.", "There is no need to find the points. Subtract one equation from the other."),
             [f"Eq(simplify(({S(D)})*x + ({S(E_)})*({S(k)}*x + {S(b)}) + ({S(F_)})), 0)"])


@B.kind("figure", 2, [(4, 2), (-4, 4), (2, -1)])
def _(a, b):
    r2 = a * a + b * b
    X_, Y_ = Q(r2, a), Q(r2, b)
    v = abs(X_ * Y_) / 2
    g = (-12, 12) if max(abs(X_), abs(Y_)) > 6 else G6
    k, c = -Q(a, b), Y_
    return P(f"Зурагт $x^2 + y^2 = {r2}$ тойрог ба $P{pt(a, b)}$ цэгт татсан шүргэгчийг харуулав. Шүргэгч ба координатын хоёр тэнхлэгээр хүрээлэгдсэн гурвалжны талбайг олоорой.",
             f"The figure shows the circle $x^2 + y^2 = {r2}$ and its tangent at the point $P{pt(a, b)}$. Find the area of the triangle bounded by the tangent and the two coordinate axes.",
             f"${rat(v)}$", [w(f"${rat(2*v)}$", "no-half", "Хоёр катетыг үржүүлээд $2$-т хуваагаагүй байна.", "The two legs were multiplied but not divided by $2$."),
                             w(f"${rat(Q(abs(a*b), 2))}$", "wrong-triangle", "$P$ цэгийн координатуудыг катет болгожээ. Катетууд нь шүргэгчийн тэнхлэгүүдээс таслах хэрчмүүд.", "The coordinates of $P$ were taken as legs. The legs are the pieces the tangent cuts off on the axes."),
                             w(f"${rat(abs(a*b))}$", "wrong-triangle", "Энэ нь $P$ цэгийн координатуудын хэмжээний үржвэр. Шүргэгч тэнхлэгүүдийг хаана огтлохыг олоорой.", "That is the product of the sizes of the coordinates of $P$. Find where the tangent meets the axes.")],
             (f"$OP$ радиусын налалт ${rat(Q(b, a))}$ тул шүргэгчийн налалт ${rat(k)}$: {ln(k, c)}. Тэнхлэгүүдийг ${pt(X_, 0)}$ ба ${pt(0, Y_)}$ цэгт огтолно. Талбай нь ${F(1, 2)} \\cdot {rat(abs(X_))} \\cdot {rat(abs(Y_))} = {rat(v)}$.",
              f"The radius $OP$ has slope ${rat(Q(b, a))}$, so the tangent has slope ${rat(k)}$: {ln(k, c)}. It meets the axes at ${pt(X_, 0)}$ and ${pt(0, Y_)}$. The area is ${F(1, 2)} \\cdot {rat(abs(X_))} \\cdot {rat(abs(Y_))} = {rat(v)}$."),
             ("Шүргэгч нь $P$ цэг рүү татсан радиуст перпендикуляр.", "The tangent is perpendicular to the radius drawn to $P$."),
             [f"Eq(({a})*({S(X_)}), {r2})", f"Eq(({b})*({S(Y_)}), {r2})", f"Eq(Abs({S(X_)}*{S(Y_)})/2, {S(v)})"],
             fig=plane(x=g, y=g, paths=ellipse(0, 0, math.sqrt(r2), math.sqrt(r2)), lines=[(k, c)], points=[(a, b, "P")], **({"xStep": 2, "yStep": 2} if g[1] > 6 else {})))


@B.kind("reverse", 3, [(2, 2, -6), (-3, -4, -11), (1, 6, -33)])
def _(k, c, d):
    """x^2 + y^2 - 2tx + 2ky + ct + d = 0, so r^2 = t^2 - ct + k^2 - d."""
    t0, r2 = Q(c, 2), k * k - d - Q(c * c, 4)
    r = sp.sqrt(r2)
    assert r.is_Integer
    g = f"x^2 + y^2 - 2tx {sg(2*k)}y {sg(c)}t {sg(d)} = 0"
    q = f"r^2 = t^2 {sg(-c)}t {sg(k*k-d)} = (t {sg(-t0)})^2 {sg(r2)}"
    return P(f"$t$-ийн утга бүрд ${g}$ тэгшитгэл нэг тойрог өгнө. Эдгээр тойргоос хамгийн бага нь ямар радиустай вэ?",
             f"For every value of $t$ the equation ${g}$ gives a circle. What is the radius of the smallest of these circles?",
             f"${r}$", [w(f"${r2}$", "no-root", "Энэ нь $r^2$-ын хамгийн бага утга. Язгуур гаргах үлджээ.", "That is the least value of $r^2$. The root still has to be taken."),
                        w(f"${rat(t0)}$", "wrong-quantity", "Энэ нь радиус хамгийн бага байх $t$-ийн утга.", "That is the value of $t$ at which the radius is least."),
                        w(m(sp.sqrt(k * k - d)), "t-zero", "$t = 0$ үеийн радиусыг олжээ. $t$-г өөрчилбөл радиус багасаж чадна.", "That is the radius for $t = 0$. Another $t$ gives a smaller radius.")],
             (f"${q}$. Хамгийн бага утга нь $t = {rat(t0)}$ үед ${r2}$, тэгэхээр $r = {r}$.", f"${q}$. Its least value is ${r2}$, at $t = {rat(t0)}$, so $r = {r}$."),
             ("$r^2$-ыг $t$-ийн квадрат функц болгож бичээд хамгийн бага утгыг нь олоорой.", "Write $r^2$ as a quadratic function of $t$ and find its least value."),
             [f"Eq(expand((x-({S(t0)}))**2 + {r2} - (x**2 + ({k})**2 - ({c})*x - ({d}))), 0)", f"Eq({r}**2, {r2})"])


@B.kind("multi-step", 3, [(7, 1, 5), (5, 5, 7), (10, 10, 2)])
def _(h, k, r):
    a, b, c = h * h - r * r, -2 * h * k, k * k - r * r
    g = math.gcd(a, b, c) * (1 if a > 0 else -1)
    D = sp.sqrt(b * b - 4 * a * c)
    m1, m2 = sorted([(-b - D) / (2 * a), (-b + D) / (2 * a)])
    both = lambda p, q: f"$m = {rat(min(p, q))}$, $m = {rat(max(p, q))}$"
    e1 = f"(m^2 + 1)x^2 {sg(-2*h)}x {sg(-2*k)}mx {sg(h*h+k*k-r*r)} = 0"
    e2 = poly((a // g, "m^2"), (b // g, "m"), (c // g, ""))
    return P(f"$y = mx$ шулуун ${ci(h, k, r*r)}$ тойргийг шүргэнэ. $m$-ийн бүх утгыг олоорой.", f"The line $y = mx$ is tangent to the circle ${ci(h, k, r*r)}$. Find every value of $m$.",
             both(m1, m2), [w(f"$m = {rat(m2)}$", "one-of-two", "Тойргийн гадна байгаа цэгээс хоёр шүргэгч татна. Нэг нь дутуу байна.", "Two tangents can be drawn from a point outside a circle. One is missing."),
                            w(both(-m1, -m2), "sign", "Хоёр налалтын тэмдэг эсрэг байна.", "Both slopes have the wrong sign."),
                            w(f"$m = {rat(Q(k, h))}$", "centres", "Энэ шулуун тойргийн төвийг дайрна, тэгэхээр тойргийг огтолно.", "This line passes through the centre, so it cuts the circle.")],
             (f"$y = mx$-ийг орлуулбал ${e1}$. Дискриминант тэг байх нөхцөл ${e2}$. Шийд нь $m = {rat(m1)}$ ба $m = {rat(m2)}$.",
              f"Putting in $y = mx$ gives ${e1}$. The discriminant is zero when ${e2}$. The solutions are $m = {rat(m1)}$ and $m = {rat(m2)}$."),
             ("Шүргэх үед орлуулж гаргасан квадрат тэгшитгэл ганц шийдтэй байна.", "For a tangent, the quadratic equation you get by substituting has only one solution."),
             [f"Eq(({S(v)}*{h} - {k})**2, {r*r}*({S(v)}**2 + 1))" for v in (m1, m2)] + [f"Ne({S(m1)}, {S(m2)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Парабол: фокус ба директрис", "Parabolas: focus and directrix"),
         ("Парабол дээрх цэгээс фокус хүртэлх зай директрис хүртэлх зайтай тэнцүү. Үүнийг эхлээд хэрэглээд үзээрэй.", "The distance from a point of a parabola to the focus equals its distance to the directrix. Try this first."),
         ("Фокус ба директрисийн зайн нөхцөлийг график, замын урт, тойрогтой холбох.", "Link the focus and directrix rule to graphs, lengths of paths and circles."),
         ("$x^2 = 4py$: фокус $(0,\\ p)$, директрис $y = -p$. $y^2 = 4px$: фокус $(p,\\ 0)$, директрис $x = -p$.", "$x^2 = 4py$: focus $(0,\\ p)$, directrix $y = -p$. $y^2 = 4px$: focus $(p,\\ 0)$, directrix $x = -p$."))


@C.kind("figure", 1, [(-3, 1, 2, 3), (4, -1, -4, 3), (-4, 2, 3, 5)])
def _(h, k, q, y1):
    x1 = h + Q((y1 - k) ** 2, q)
    assert x1.q == 1 and abs(x1) <= 6
    f = f"{(y1-k)**2} = 4p \\cdot {rat(x1-h) if x1 > h else '(' + rat(x1-h) + ')'}"
    return P("Зурагт параболыг өгч, орой ба өөр нэг цэгийг нь тэмдэглэв. Тэгшитгэлийг $(y - k)^2 = 4p(x - h)$ хэлбэрээр, $4p$-ийн оронд тоо тавьж бичээрэй.",
             "The figure shows a parabola with its vertex and one more point marked. Write its equation in the form $(y - k)^2 = 4p(x - h)$, with a number in place of $4p$.",
             f"${para(q, h, k, True)}$", [w(f"${para(q, -h, -k, True)}$", "vertex-sign", "Оройн координатуудын тэмдгийг алджээ.", "The signs of the vertex are wrong."),
                                          w(f"${para(-q, h, k, True)}$", "wrong-side", "Ийм тэгшитгэлтэй парабол эсрэг тийш нээгдэнэ.", "A parabola with this equation opens the other way."),
                                          w(f"${para(Q(1, q), h, k, True)}$", "reciprocal", "Коэффициентийг урвуулжээ. Тэмдэглэсэн цэгийг орлуулж шалгаарай.", "The coefficient is turned upside down. Test the marked point.")],
             (f"Орой ${pt(h, k)}$. ${pt(x1, y1)}$ цэгийг орлуулбал ${f}$, эндээс $4p = {q}$.", f"The vertex is ${pt(h, k)}$. Putting in the point ${pt(x1, y1)}$ gives ${f}$, so $4p = {q}$."),
             ("Оройг уншаад хоёр дахь цэгийг тэгшитгэлд орлуулаарай.", "Read the vertex, then put the second point into the equation."),
             [f"Eq(({y1}-({k}))**2, {q}*({S(x1)}-({h})))"], fig=plane(paths=sideways(h, k, q / 4, G6, G6), points=[(h, k), (int(x1), y1)]))


@C.kind("direct", 1, [(3, 2), (4, 3), (2, 5)])
def _(p, n):
    v = Q(p, n - 1)
    word = {2: ("хоёр", "twice"), 3: ("гурав", "three times"), 5: ("тав", "five times")}[n]
    return P(f"$P$ цэг $y^2 = {4*p}x$ парабол дээр оршино. $P$-ээс фокус хүртэлх зай нь $P$-ээс $y$ тэнхлэг хүртэлх зайнаас {word[0]} дахин их. $P$-ийн $x$ координатыг олоорой.",
             f"The point $P$ lies on the parabola $y^2 = {4*p}x$. The distance from $P$ to the focus is {word[1]} the distance from $P$ to the $y$-axis. Find the $x$-coordinate of $P$.",
             f"${rat(v)}$", [w(f"${rat(Q(p, n+1))}$", "wrong-side", "Директрис хүртэлх зайг $p - x$ гэж авчээ. Директрис $y$ тэнхлэгийн нөгөө талд байгаа тул $x + p$ байна.", "The distance to the directrix was taken as $p - x$. The directrix is on the other side of the $y$-axis, so it is $x + p$."),
                             w(f"${rat(Q(p, n))}$", "forgot-x", "Фокус хүртэлх зайг $p$ гэж авчээ. Энэ нь зөвхөн оройн хувьд үнэн.", "The distance to the focus was taken as $p$. That is true only at the vertex."),
                             w(f"${rat(Q(4*p, n-1))}$", "four-p", "$p$-ийн оронд $4p$-г хэрэглэжээ.", "$4p$ was used in place of $p$.")],
             (f"$p = {p}$. Фокус хүртэлх зай директрис хүртэлх $x + {p}$ зайтай тэнцүү. $x + {p} = {n}x$, эндээс $x = {rat(v)}$.", f"$p = {p}$. The distance to the focus equals the distance $x + {p}$ to the directrix. From $x + {p} = {n}x$ we get $x = {rat(v)}$."),
             ("Фокус хүртэлх зайг директрис хүртэлх зайгаар солиорой.", "Replace the distance to the focus by the distance to the directrix."),
             [f"Eq(sqrt(({S(v)}-{p})**2 + {4*p}*{S(v)}), {n}*{S(v)})"])


@C.kind("recall", 2, [((2, -1), 3, 0), ((-3, 4), -2, 0), ((-1, 2), 5, 1)])
def _(f, d, side):
    a, b = f
    ver = (Q(a + d, 2), b) if side else (a, Q(b + d, 2))
    foot = (d, b) if side else (a, d)
    l = f"{'x' if side else 'y'} = {d}"
    e = f"\\sqrt{{{bx(a)} + {bx(b, 'y')}}} = |{'x' if side else 'y'} {sg(-d)}|"
    return P(f"${e}$ тэгшитгэлийн график парабол. Оройнх нь координатыг олоорой.",
             f"The graph of the equation ${e}$ is a parabola. Find the coordinates of its vertex.",
             f"${pt(*ver)}$", [w(f"${pt(a, b)}$", "focus-vertex", "Энэ нь фокус. Орой нь фокус ба директрисийн дунд байна.", "That is the focus. The vertex is halfway between the focus and the directrix."),
                               w(f"${pt(*foot)}$", "directrix", "Энэ цэг директрис дээр байна.", "This point is on the directrix."),
                               w(f"${pt(-ver[0], -ver[1])}$", "sign", "Хоёр координатын тэмдэг эсрэг байна.", "Both signs are the wrong way round.")],
             (f"Зүүн тал нь ${pt(a, b)}$ хүртэлх зай, баруун тал нь ${l}$ шулуун хүртэлх зай. Иймд ${pt(a, b)}$ нь фокус, шулуун нь директрис. Орой нь тэдгээрийн дунд: ${pt(*ver)}$.",
              f"The left side is the distance to ${pt(a, b)}$ and the right side is the distance to the line ${l}$. So ${pt(a, b)}$ is the focus and the line is the directrix. The vertex is halfway between them: ${pt(*ver)}$."),
             ("Хоёр талыг зай болгож уншаарай.", "Read both sides as distances."),
             [f"Eq(sqrt(({S(ver[0])}-({a}))**2 + ({S(ver[1])}-({b}))**2), Abs({S(ver[0] if side else ver[1])} - ({d})))"])


@C.kind("reverse", 2, [("up", (-1, 3), (7, 3)), ("down", (-6, -2), (6, -2)), ("right", (1, -3), (1, 1))])
def _(o, a, b):
    fx, fy = Q(a[0] + b[0], 2), Q(a[1] + b[1], 2)
    p = Q(abs(a[0] - b[0]) + abs(a[1] - b[1]), 4) * (-1 if o == "down" else 1)
    sd = o == "right"
    v = (fx - p, fy) if sd else (fx, fy - p)
    v2 = (fx + p, fy) if sd else (fx, fy + p)
    wd = {"up": ("дээш", "up"), "down": ("доош", "down"), "right": ("баруун тийш", "to the right")}[o]
    fo = "$(y - k)^2 = 4p(x - h)$" if sd else "$(x - h)^2 = 4p(y - k)$"
    chk = lambda t: f"Eq(({t[1]}-({v[1]}))**2, {4*p}*({t[0]}-({v[0]})))" if sd else f"Eq(({t[0]}-({v[0]}))**2, {4*p}*({t[1]}-({v[1]})))"
    return P(f"Парабол {wd[0]} нээгдэнэ. Фокусыг дайрсан, тэнхлэгт нь перпендикуляр хөвчийн төгсгөлүүд $A{pt(*a)}$ ба $B{pt(*b)}$. Параболын тэгшитгэлийг {fo} хэлбэрээр, $4p$-ийн оронд тоо тавьж бичээрэй.",
             f"A parabola opens {wd[1]}. The chord through its focus, perpendicular to its axis, has the ends $A{pt(*a)}$ and $B{pt(*b)}$. Write the equation of the parabola in the form {fo}, with a number in place of $4p$.",
             f"${para(4*p, *v, sd)}$", [w(f"${para(4*p, fx, fy, sd)}$", "focus-vertex", "Хөвчийн дундаж цэг нь орой биш, фокус.", "The midpoint of the chord is the focus, not the vertex."),
                                        w(f"${para(4*p, *v2, sd)}$", "wrong-side", "Оройг фокусын буруу талд тавьжээ. Парабол оройгоосоо фокус руугаа нээгдэнэ.", "The vertex is on the wrong side of the focus. A parabola opens from its vertex towards its focus."),
                                        w(f"${para(-4*p, *v2, sd)}$", "wrong-side", "Энэ парабол эсрэг тийш нээгдэнэ.", "This parabola opens the other way.")],
             (f"Дундаж цэг ${pt(fx, fy)}$ нь фокус. Хөвчийн урт ${4*abs(p)} = |4p|$ тул $p = {p}$. Орой нь ${pt(*v)}$.", f"The midpoint ${pt(fx, fy)}$ is the focus. The chord has length ${4*abs(p)} = |4p|$, so $p = {p}$. The vertex is ${pt(*v)}$."),
             ("$A$ цэгээс фокус ба директрис хүртэлх зай тэнцүү. Иймд хөвчийн хагас $2|p|$ байна.", "The distances from $A$ to the focus and to the directrix are equal, so half of the chord is $2|p|$."),
             [chk(a), chk(b), f"Eq({4*abs(p)}, {abs(a[0]-b[0]) + abs(a[1]-b[1])})"])


@C.kind("reverse", 2, [(Q(1, 4), -2), (Q(1, 8), 3), (Q(-1, 4), 2)])
def _(a, b):
    c = (b * b - 1) / (4 * a)
    v, u = Q(b * b) / (4 * a), (b * b + 1) / (4 * a)
    p = 1 / (4 * a)
    eq = f"{rat(a)}x^2 {sg(b)}x + c"
    fr = F(1, "4a")
    return P(f"$y = {eq}$ параболын фокус $x$ тэнхлэг дээр оршино. $c$-г олоорой.", f"The focus of the parabola $y = {eq}$ lies on the $x$-axis. Find $c$.",
             f"$c = {rat(c)}$", [w(f"$c = {rat(v)}$", "focus-vertex", "Энэ утганд фокус биш, орой нь $x$ тэнхлэг дээр байна.", "With this value the vertex, not the focus, is on the $x$-axis."),
                                 w(f"$c = {rat(u)}$", "wrong-side", "Энэ утганд директрис нь $x$ тэнхлэгтэй давхцана.", "With this value the directrix is the $x$-axis."),
                                 w(f"$c = {rat(-c)}$", "sign", "Тэмдгийг алджээ. Оройн $y$ координатыг дахин бодоорой.", "The sign is wrong. Work out the $y$-coordinate of the vertex again.")],
             (f"Оройн $y$ координат $c {sg(-v)}$. $x^2$-ын коэффициентийг $a$ гэвэл $p = {fr} = {rat(p)}$ тул фокусын $y$ координат $c {sg(-v)} {sg(p)}$. Үүнийг $0$-тэй тэнцүүлбэл $c = {rat(c)}$.",
              f"The vertex has $y$-coordinate $c {sg(-v)}$. If $a$ is the coefficient of $x^2$, then $p = {fr} = {rat(p)}$, so the focus has $y$-coordinate $c {sg(-v)} {sg(p)}$. Setting this equal to $0$ gives $c = {rat(c)}$."),
             ("Эхлээд оройн $y$ координатыг $c$-ээр илэрхийлээрэй. Дараа нь $p$ нэмнэ.", "First write the $y$-coordinate of the vertex with $c$. Then add $p$."),
             [f"Eq({S(c)} - ({b})**2/(4*{S(a)}) + 1/(4*{S(a)}), 0)"])


@C.kind("figure", 3, [(2, 4, 10), (1, 4, 9), (3, 6, 11)])
def _(p, a, h):
    b = Q(a * a, 4 * p)
    assert b.q == 1 and b < h
    v = h + p
    return P(f"Зурагт $x^2 = {4*p}y$ параболын хэлбэртэй толийг харуулав. $S{pt(a, h)}$ цэгээс босоогоор доош тусах туяа толийн $P$ цэгээс ойж, $F$ фокусыг дайрна. $S$-ээс $P$-ээр дамжин $F$ хүртэлх замын уртыг олоорой.",
             f"The figure shows a mirror in the shape of the parabola $x^2 = {4*p}y$. A ray goes straight down from $S{pt(a, h)}$, is reflected at the point $P$ of the mirror and passes through the focus $F$. Find the length of the path from $S$ through $P$ to $F$.",
             f"${v}$", [w(f"${h}$", "forgot-p", "Энэ нь $S$-ээс $x$ тэнхлэг хүртэлх зай. Зам нь $S$-ээс директрис хүртэлх зайтай тэнцүү.", "That is the distance from $S$ to the $x$-axis. The path is as long as the distance from $S$ to the directrix."),
                        w(f"${rat(h-b)}$", "one-part", "Энэ нь зөвхөн $SP$ хэсэг. $PF$-ийг нэмээрэй.", "That is only the part $SP$. Add $PF$."),
                        w(m(dist((a, h), (0, p))), "straight", "Энэ нь $S$-ээс $F$ хүртэлх шулуун зай. Туяа $P$ цэгээр дамжина.", "That is the straight distance from $S$ to $F$. The ray goes through $P$.")],
             (f"$PF$ нь $P$-ээс директрис хүртэлх зайтай тэнцүү. Иймд бүх зам $S$-ээс $y = {-p}$ директрис хүртэлх босоо зайтай тэнцүү: ${h} + {p} = {v}$.",
              f"$PF$ equals the distance from $P$ to the directrix. So the whole path is as long as the vertical distance from $S$ to the directrix $y = {-p}$: ${h} + {p} = {v}$."),
             ("$PF$-ийг $P$-ээс директрис хүртэлх зайгаар солиорой.", "Replace $PF$ by the distance from $P$ to the directrix."),
             [f"Eq({h} - {b} + sqrt({a}**2 + ({b}-{p})**2), {v})"],
             fig=plane(x=G8, y=(-2, 12), **two(curve(lambda t: t * t / (4 * p), G8, (-2, 12)), [[(a, h), (a, int(b)), (0, p)]]), points=[(a, h, "S"), (a, int(b), "P"), (0, p, "F")], xStep=2, yStep=4 if p == 1 else 2))


@C.kind("reverse", 3, [(0, 0, 2, 1), (0, 0, -3, 0), (2, -1, 2, 0)])
def _(h, k, p, side):
    f, d = ((h + p, k), h - p) if side else ((h, k + p), k - p)
    foot, far = ((d, k), (h + 4 * p, k)) if side else ((h, d), (h, k + 4 * p))
    e = para(4 * p, h, k, bool(side))
    l = f"{'x' if side else 'y'} = {d}"
    pts = [(h + Q(t * t, 4 * p), k + t) if side else (h + t, k + Q(t * t, 4 * p)) for t in (1, 4)]
    return P(f"Төв нь ${e}$ парабол дээр байх, ${l}$ шулууныг шүргэх бүх тойрог нэг цэгийг дайрна. Тэр цэгийн координатыг олоорой.",
             f"All circles that have their centre on the parabola ${e}$ and are tangent to the line ${l}$ pass through one point. Find the coordinates of that point.",
             f"${pt(*f)}$", [w(f"${pt(h, k)}$", "focus-vertex", "Энэ нь параболын орой. Төв нь оройгоос хол байх тойрог түүнийг дайрахгүй.", "That is the vertex. A circle with its centre far from the vertex does not pass through it."),
                             w(f"${pt(*foot)}$", "directrix", "Энэ цэг өгсөн шулуун дээр байна. Тойргууд шулууныг өөр өөр цэгт шүргэнэ.", "This point is on the given line. The circles touch the line at different points."),
                             w(f"${pt(*far)}$", "four-p", "Оройгоос $|4p|$ зайд тоолжээ. $|p|$ зай хэрэгтэй.", "The distance $|4p|$ from the vertex was used. It has to be $|p|$.")],
             (f"${l}$ нь параболын директрис. Радиус нь төвөөс директрис хүртэлх зай, энэ нь төвөөс фокус хүртэлх зайтай тэнцүү. Иймд тойрог бүр ${pt(*f)}$ фокусыг дайрна.",
              f"The line ${l}$ is the directrix. The radius is the distance from the centre to the directrix, which equals the distance to the focus. So every circle passes through the focus ${pt(*f)}$."),
             ("Өгсөн шулуун параболын хувьд ямар шулуун бэ?", "What is the given line for this parabola?"),
             [f"Eq(sqrt(({S(a)}-({f[0]}))**2 + ({S(b)}-({f[1]}))**2), Abs({S(a if side else b)}-({d})))" for a, b in pts])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Эллипс", "Ellipses"),
         ("Фокус хүртэлх хоёр зайн нийлбэр их тэнхлэгтэй тэнцүү. $a$, $b$, $c$ нь хагас уртууд гэдгийг санаарай.", "The sum of the two focal distances equals the major axis. Remember that $a$, $b$ and $c$ are half lengths."),
         ("Эллипсийг хүрээ, цэг, зүсэлт, өнцөг, фокусын зайгаар нь тодорхойлох.", "Determine an ellipse from its frame, points, a slanted cut, an angle or focal distances."),
         ("$PF_1 + PF_2 = 2a$, $c^2 = a^2 - b^2$, $e = \\frac{c}{a}$. Энд $a$ нь их, $b$ нь бага хагас тэнхлэг, $c$ нь төвөөс фокус хүртэлх зай.", "$PF_1 + PF_2 = 2a$, $c^2 = a^2 - b^2$, $e = \\frac{c}{a}$. Here $a$ is the longer and $b$ the shorter half axis, and $c$ is the distance from the centre to a focus."))


@D.kind("reverse", 1, [(-3, 7, -1, 5), (-4, 0, -6, 4), (1, 13, -2, 6)])
def _(x1, x2, y1, y2):
    h, k, a, b = Q(x1 + x2, 2), Q(y1 + y2, 2), Q(x2 - x1, 2), Q(y2 - y1, 2)
    return P(f"Эллипсийн тэнхлэгүүд координатын тэнхлэгүүдтэй параллель. Эллипс $x = {x1}$, $x = {x2}$, $y = {y1}$, $y = {y2}$ шулуунуудыг шүргэнэ. Эллипсийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"The axes of an ellipse are parallel to the coordinate axes. The ellipse is tangent to the lines $x = {x1}$, $x = {x2}$, $y = {y1}$ and $y = {y2}$. Write its equation in standard form.",
             f"${el(a*a, b*b, h, k)}$", [w(f"${el(4*a*a, 4*b*b, h, k)}$", "full-axis", "Тэнхлэгийн бүтэн уртыг квадрат зэрэгт дэвшүүлжээ. Хагас нь хэрэгтэй.", "The full lengths of the axes were squared. The halves are needed."),
                                         w(f"${el(b*b, a*a, h, k)}$", "swap-ab", "Хоёр хуваарийг сольжээ.", "The two denominators are swapped."),
                                         w(f"${el(a*a, b*b, -h, -k)}$", "centre-sign", "Төвийн координатуудын тэмдгийг алджээ.", "The signs of the centre are wrong.")],
             (f"Төв нь ${pt(h, k)}$. Хагас өргөн ${rat(a)}$, хагас өндөр ${rat(b)}$.", f"The centre is ${pt(h, k)}$. Half the width is ${rat(a)}$ and half the height is ${rat(b)}$."),
             ("Дөрвөн шулуун тэгш өнцөгт үүсгэнэ. Эллипс түүнд яг багтана.", "The four lines form a rectangle and the ellipse just fits into it."),
             [f"Eq(({x2}-({h}))**2, {a*a})", f"Eq(({y1}-({k}))**2, {b*b})", f"Eq({h}*2, {x1}+({x2}))"])


@D.kind("explain", 1, [(0,), (1,), (2,)])
def _(i):
    cl, r, why, fb = [
        (("Эллипсийн хоёр фокусын хоорондох зай бага тэнхлэгээс нь урт.", "The distance between the foci of an ellipse is greater than its minor axis."), "s",
         ("$a = 5$, $b = 3$ үед $c = 4 > b$. Харин $a = 5$, $b = 4$ үед $c = 3 < b$.", "For $a = 5$, $b = 3$ we have $c = 4 > b$. For $a = 5$, $b = 4$ we have $c = 3 < b$."),
         {"a": ("$a = 5$, $b = 4$ гэж аваад $c$-г олоорой.", "Take $a = 5$, $b = 4$ and find $c$."), "n": ("$a = 5$, $b = 3$ гэж аваад $c$-г олоорой.", "Take $a = 5$, $b = 3$ and find $c$.")}),
        (("Эллипсийн хоёр фокусын хоорондох зай их тэнхлэгээс нь богино.", "The distance between the foci of an ellipse is less than its major axis."), "a",
         ("$c^2 = a^2 - b^2 < a^2$ тул $c < a$, эндээс $2c < 2a$.", "Since $c^2 = a^2 - b^2 < a^2$, we have $c < a$ and so $2c < 2a$."),
         {"s": ("$c > a$ байх жишээ байхгүй. $c^2 = a^2 - b^2$ гэдгийг хараарай.", "There is no example with $c > a$. Look at $c^2 = a^2 - b^2$."), "n": ("$a = 5$, $b = 3$ гэж аваад $c$-г олоорой.", "Take $a = 5$, $b = 3$ and find $c$.")}),
        (("Эллипсийн нэг фокус нь эллипсийн гадна оршино.", "One focus of an ellipse lies outside the ellipse."), "n",
         ("Фокусууд их тэнхлэг дээр, төвөөс $c$ зайд байна. $c < a$ тул хоёулаа эллипсийн дотор байна.", "The foci are on the major axis at a distance $c$ from the centre. Since $c < a$, both are inside the ellipse."),
         {"a": ("$a = 5$, $b = 3$ үед фокус төвөөс $4$, орой нь $5$ зайд байна.", "For $a = 5$, $b = 3$ the focus is $4$ and the vertex is $5$ away from the centre."), "s": ("Маш сунасан эллипст ч $c < a$ хэвээр байна.", "Even in a very long ellipse $c < a$ still holds.")}),
    ][i]
    ex = ("зөвхөн $a = 2b$ үед", "only when $a = 2b$", "$a = 2b$ бол зөвхөн нэг жишээ. Өөр эллипсүүдийг ч шалгаарай.", "$a = 2b$ is only one example. Test other ellipses too.")
    chk = [["Gt(sqrt(5**2-3**2), 3)", "Lt(sqrt(5**2-4**2), 4)"], ["Lt(-Symbol('b', positive=True)**2, 0)", "Lt(sqrt(5**2-3**2), 5)"], ["Lt(-Symbol('b', positive=True)**2, 0)", "Lt(sqrt(100**2-1), 100)"]][i]
    return often(r, cl, ex, why, fb, ("$c^2 = a^2 - b^2$ томьёонд хоёр өөр эллипсийн тоог тавьж үзээрэй.", "Put the numbers of two different ellipses into $c^2 = a^2 - b^2$."), chk)


@D.kind("figure", 2, [(100, 25, (6, 4), (8, -3)), (25, 100, (-3, 8), (4, 6)), (225, 25, (9, -4), (12, 3))])
def _(A2, B2, p, q):
    g, st = ((-12, 12), 2) if A2 < 200 else ((-15, 15), 3)
    return P(f"Эллипсийн төв координатын эхэд, тэнхлэгүүд нь координатын тэнхлэгүүд дээр байна. Эллипс зурагт тэмдэглэсэн $A{pt(*p)}$ ба $B{pt(*q)}$ цэгийг дайрна. Тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"The centre of an ellipse is the origin and its axes lie on the coordinate axes. The ellipse passes through the points $A{pt(*p)}$ and $B{pt(*q)}$ marked in the figure. Write its equation in standard form.",
             f"${el(A2, B2)}$", [w(f"${el(B2, A2)}$", "swap-ab", "Хоёр хуваарийг сольжээ. $A$ цэгийг орлуулж шалгаарай.", "The two denominators are swapped. Test the point $A$."),
                                 w(f"${el(math.isqrt(A2), math.isqrt(B2))}$", "not-squared", "Хуваарьт хагас тэнхлэгүүдийн квадрат байх ёстой.", "The denominators must be the squares of the half axes."),
                                 w(f"${el(p[0]**2, p[1]**2)}$", "point-axis", "$A$ цэгийн координатуудыг хагас тэнхлэг болгожээ. Тэгвэл $A$ цэгийг орлуулахад зүүн тал $1$ биш, $2$ болно.", "The coordinates of $A$ were taken as half axes. Then the left side at $A$ is $2$, not $1$.")],
             (f"$x^2$-ын коэффициентийг $u$, $y^2$-ынхийг $v$ гэе. ${p[0]**2}u + {p[1]**2}v = 1$, ${q[0]**2}u + {q[1]**2}v = 1$. Энэ шугаман системийн шийд $u = {F(1, A2)}$, $v = {F(1, B2)}$.",
              f"Let $u$ be the coefficient of $x^2$ and $v$ the coefficient of $y^2$. Then ${p[0]**2}u + {p[1]**2}v = 1$ and ${q[0]**2}u + {q[1]**2}v = 1$. This linear system gives $u = {F(1, A2)}$ and $v = {F(1, B2)}$."),
             ("Хуваариудын урвуу тоог шинэ үл мэдэгдэгч болговол шугаман систем гарна.", "Take the reciprocals of the denominators as new unknowns; the system becomes linear."),
             [f"Eq(Rational({a**2},{A2}) + Rational({b**2},{B2}), 1)" for a, b in (p, q)], fig=plane(x=g, y=g, points=[(*p, "A"), (*q, "B")], xStep=st, yStep=st))


@D.kind("modelling", 2, [(12, 5), (24, 7), (8, 15)])
def _(d, h):
    """A log of diameter d sawn on a slant: 2b = d, 2a = sqrt(d^2 + h^2), so 2c = h."""
    L_ = sp.sqrt(d * d + h * h)
    assert L_.is_Integer and math.gcd(d, h) == 1
    q = lambda p, r: f"${F(p, r)}$"
    low = 4
    fig = geo_fig({"a": (0, 0), "b": (d, 0), "c": (d, low + h), "e": (0, low), "g": (d, low)}, [polygon("a", "b", "c", "e", fill=True), seg("a", "b", str(d)), seg("e", "g", dashed=True), seg("g", "c", str(h))], height=190)
    return P(f"Цилиндр хэлбэртэй модыг босоо тавьж, ташуу хөрөөджээ. Зүсэлт нь эллипс хэлбэртэй болов. Модны диаметр ${d}$ см, зүсэлтийн хамгийн дээд цэг хамгийн доод цэгээсээ ${h}$ см-ээр өндөр. Зурагт хажуугаас харсан байдлыг үзүүлэв. Эллипсийн эксцентриситет $e$-г энгийн бутархайгаар бичээрэй.",
             f"A log in the shape of a cylinder stands upright and is sawn on a slant. The cut is an ellipse. The diameter of the log is ${d}$ cm, and the highest point of the cut is ${h}$ cm higher than its lowest point. The figure shows a side view. Write the eccentricity $e$ of the ellipse as a fraction.",
             q(h, L_), [w(q(d, L_), "wrong-ratio", "Бага тэнхлэгийг их тэнхлэгт харьцуулжээ. Энэ нь $\\frac{b}{a}$, харин $e = \\frac{c}{a}$.", "The minor axis was compared with the major axis. That is $\\frac{b}{a}$, but $e = \\frac{c}{a}$."),
                        w(q(h, d), "wrong-ratio", "$\\frac{c}{b}$ харьцааг олжээ. Хуваарьт их тэнхлэг байх ёстой.", "That is the ratio $\\frac{c}{b}$. The major axis belongs in the denominator."),
                        w(q(h * h, L_ * L_), "no-root", "Энэ нь $e^2$. Язгуур гаргах үлджээ.", "That is $e^2$. The root still has to be taken.")],
             (f"Бага тэнхлэг модны диаметртэй тэнцүү: $2b = {d}$. Их тэнхлэг зүсэлтийн хамгийн доод, хамгийн дээд цэгийг холбоно: $2a = \\sqrt{{{d}^2 + {h}^2}} = {L_}$. Эндээс $2c = \\sqrt{{{L_}^2 - {d}^2}} = {h}$, $e = {F(h, L_)}$.",
              f"The minor axis equals the diameter of the log: $2b = {d}$. The major axis joins the lowest and the highest points of the cut: $2a = \\sqrt{{{d}^2 + {h}^2}} = {L_}$. Hence $2c = \\sqrt{{{L_}^2 - {d}^2}} = {h}$ and $e = {F(h, L_)}$."),
             ("Зүсэлтийн хамгийн урт, хамгийн богино тэнхлэгийг олоорой. Аль нь модны диаметртэй тэнцүү вэ?", "Find the longest and the shortest axis of the cut. Which one equals the diameter of the log?"),
             [f"Eq(sqrt(1 - Rational({d}**2, {d}**2 + {h}**2)), Rational({h}, {L_}))"], fig=fig)


@D.kind("figure", 2, [(50, 30), (26, 24), (34, 16)])
def _(s, t):
    d = sp.sqrt(s * s - t * t)
    assert d.is_Integer
    a, b, c, v = s / 2, t / 2, int(d) / 2, s - d
    th = math.radians(60)
    fig = oval(a, b, {"F1": (-c, 0), "F2": (c, 0), "P": (a * math.cos(th), b * math.sin(th))}, [seg("F1", "P"), seg("P", "F2"), seg("F1", "F2", dashed=True)], ("F1", "F2", "P"))
    return P(f"Танхимын шал эллипс хэлбэртэй, урт нь ${s}$ м, өргөн нь ${t}$ м. Нэг хүн $F_1$, нөгөө нь $F_2$ фокус дээр зогсоно. Зурагт дууны хоёр замыг харуулав: шууд зам, мөн ханын $P$ цэгээс ойх зам. Ойсон зам шууд замаас хэдэн метрээр урт вэ?",
             f"The floor of a hall is an ellipse ${s}$ m long and ${t}$ m wide. One person stands at the focus $F_1$ and another at the focus $F_2$. The figure shows two paths of the sound: the direct one, and the one reflected at the point $P$ of the wall. By how many metres is the reflected path longer than the direct one?",
             unit(v, MT), [w(unit(v / 2, MT), "half", "$a - c$ ялгаврыг олжээ. Замууд нь $2a$ ба $2c$.", "That is $a - c$. The paths are $2a$ and $2c$."),
                           w(unit(d, MT), "wrong-quantity", "Энэ нь шууд замын урт.", "That is the length of the direct path."),
                           w(unit(s, MT), "wrong-quantity", "Энэ нь ойсон замын урт.", "That is the length of the reflected path.")],
             (f"$P$ хаана ч байсан $PF_1 + PF_2 = 2a = {s}$. $F_1F_2 = \\sqrt{{{s}^2 - {t}^2}} = {d}$. Ялгавар нь ${s} - {d} = {v}$ м.",
              f"Wherever $P$ is, $PF_1 + PF_2 = 2a = {s}$. $F_1F_2 = \\sqrt{{{s}^2 - {t}^2}} = {d}$. The difference is ${s} - {d} = {v}$ m."),
             ("$P$ цэгийн байрлал хэрэггүй. Эллипсийн тодорхойлолтыг хэрэглээрэй.", "The position of $P$ does not matter. Use the definition of the ellipse."),
             [f"Eq({s} - sqrt({s}**2 - {t}**2), {v})"], fig=fig)


@D.kind("figure", 3, [(60,), (90,), (120,)])
def _(t):
    al = sp.pi * t / 360
    e, b = sp.sin(al), sp.cos(al)
    fig = oval(5, float(5 * b), {"F1": (float(-5 * e), 0), "F2": (float(5 * e), 0), "B": (0, float(5 * b))}, [seg("F1", "B"), seg("B", "F2"), seg("F1", "F2"), ang("B", "F1", "F2", f"{t}°", right=False)], ("F1", "F2", "B"))
    f = f"e = \\frac{{c}}{{a}} = \\sin {t//2}^\\circ = {L(e)}"
    return P(f"Зурагт $F_1$, $F_2$ нь эллипсийн фокусууд, $B$ нь бага тэнхлэгийн орой. $\\angle F_1BF_2 = {t}^\\circ$. Эллипсийн эксцентриситет $e$-г олоорой. Хуваарьт язгуур үлдээхгүй.",
             f"In the figure $F_1$ and $F_2$ are the foci of an ellipse and $B$ is an end of its minor axis. $\\angle F_1BF_2 = {t}^\\circ$. Find the eccentricity $e$ of the ellipse. Leave no root in the denominator.",
             m(e), [w(m(sp.tan(al)), "wrong-ratio", "$\\frac{c}{b}$ харьцааг олжээ. $e = \\frac{c}{a}$.", "That is the ratio $\\frac{c}{b}$. The eccentricity is $e = \\frac{c}{a}$."),
                    w(m(e ** 2), "no-root", "Энэ нь $e^2$. Язгуур гаргах үлджээ.", "That is $e^2$. The root still has to be taken."),
                    w(m(sp.radsimp(1 / e)), "reciprocal", "$\\frac{a}{c}$ харьцааг олжээ. Эллипсийн эксцентриситет $1$-ээс бага.", "That is the ratio $\\frac{a}{c}$. The eccentricity of an ellipse is less than $1$.")],
             (f"$BF_1 = BF_2$ ба нийлбэр нь $2a$ тул $BF_1 = a$. Төвийг $O$ гэвэл $BOF_1$ нь тэгш өнцөгт гурвалжин, $B$ орой дахь өнцөг нь ${t//2}^\\circ$. ${f}$.",
              f"$BF_1 = BF_2$ and their sum is $2a$, so $BF_1 = a$. With the centre $O$, triangle $BOF_1$ is right-angled and its angle at $B$ is ${t//2}^\\circ$. ${f}$."),
             ("$BF_1$ хэрчим $a$, $b$, $c$-гийн алинтай тэнцүү вэ?", "Is $BF_1$ equal to $a$, $b$ or $c$?"),
             [f"Eq(sin(pi*{t}/360), {E(e)})"], fig=fig)


@D.kind("reverse", 3, [(5, 4), (10, 8), (13, 5)])
def _(a, b):
    c = int(sp.sqrt(a * a - b * b))
    lo, hi = a - c, a + c
    return P(f"$F_1$ нь ${el(a*a, b*b)}$ эллипсийн нэг фокус. Эллипс дээр $PF_1 = d$ байх яг хоёр $P$ цэг байна. $d$-гийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"$F_1$ is a focus of the ellipse ${el(a*a, b*b)}$. There are exactly two points $P$ of the ellipse with $PF_1 = d$. Write all possible values of $d$ as a double inequality.",
             f"${lo} < d < {hi}$", [w(f"${lo} \\le d \\le {hi}$", "end-value", "Хоёр захын утганд ганц цэг, их тэнхлэгийн орой л байна.", "At each end value there is only one point, a vertex on the major axis."),
                                    w(f"$0 < d < {2*a}$", "too-wide", "Фокусаас хамгийн ойр ба хамгийн хол цэг хүртэлх зайг олоогүй байна.", "The distances from the focus to the nearest and the farthest points were not found."),
                                    w(f"${b} < d < {a}$", "half-axes", "Хагас тэнхлэгүүд нь фокусаас биш, төвөөс хэмжсэн зай.", "The half axes are distances from the centre, not from the focus.")],
             (f"$c = \\sqrt{{{a*a} - {b*b}}} = {c}$. Фокусаас хамгийн ойр цэг ${a} - {c} = {lo}$, хамгийн хол цэг ${a} + {c} = {hi}$ зайтай, хоёулаа их тэнхлэг дээр. Энэ хоёрын хоорондох зай бүрд тэнхлэгийн хоёр талд нэг нэг цэг бий.",
              f"$c = \\sqrt{{{a*a} - {b*b}}} = {c}$. The nearest point is ${a} - {c} = {lo}$ and the farthest is ${a} + {c} = {hi}$ from the focus, both on the major axis. For every distance in between there is one point on each side of the axis."),
             ("Эллипсийн фокусаас хамгийн ойр, хамгийн хол цэг хаана байна вэ?", "Where are the points of the ellipse nearest to the focus and farthest from it?"),
             [f"Eq({a} - sqrt({a*a}-{b*b}), {lo})", f"Eq({a} + sqrt({a*a}-{b*b}), {hi})"])


# ---------------------------------------------------------------- E
Ep = Part("E", 2, ("Гипербол", "Hyperbolas"),
          ("Эхлээд салаанууд аль тийш нээгдэхийг тогтооно. $a^2$ нь эерэг гишүүний хуваарь.", "First decide which way the branches open. $a^2$ is the denominator of the positive term."),
          ("Гиперболыг асимптот, төв тэгш өнцөгт, фокусын зайгаар нь судлах.", "Study a hyperbola through its asymptotes, central rectangle and focal distances."),
          ("$|PF_1 - PF_2| = 2a$, $c^2 = a^2 + b^2$. $a$ нь төвөөс орой хүртэлх, $c$ нь төвөөс фокус хүртэлх зай, $2b$ нь төв тэгш өнцөгтийн нөгөө тал. Асимптотууд энэ тэгш өнцөгтийн диагоналиудыг дайрна.", "$|PF_1 - PF_2| = 2a$, $c^2 = a^2 + b^2$. $a$ is the distance from the centre to a vertex, $c$ from the centre to a focus, and $2b$ is the other side of the central rectangle. The asymptotes run along the diagonals of this rectangle."))


@Ep.kind("figure", 1, [(4, 3, 0, 0, 0), (2, 4, 1, 0, 0), (4, 3, 0, 1, -1)])
def _(X_, Y_, up, h, k):
    """Half width X_, half height Y_ of the central rectangle."""
    c = sp.sqrt(X_ ** 2 + Y_ ** 2)
    f = lambda c, up: ", ".join(f"$({L(h + (0 if up else s * c))},\\ {L(k + (s * c if up else 0))})$" for s in (-1, 1))
    a, b = (Y_, X_) if up else (X_, Y_)
    box = [(h - X_, k - Y_), (h + X_, k - Y_), (h + X_, k + Y_), (h - X_, k + Y_), (h - X_, k - Y_)]
    s = Q(Y_, X_)
    q = f"c^2 = {X_*X_} + {Y_*Y_} = {X_*X_+Y_*Y_}"
    return P(f"Зурагт гиперболын төв тэгш өнцөгт ба асимптотуудыг харуулав. Гиперболын салаанууд {'дээш, доош' if up else 'баруун, зүүн тийш'} нээгдэнэ. Хоёр фокусын координатыг бичээрэй.",
             f"The figure shows the central rectangle and the asymptotes of a hyperbola. The branches open {'up and down' if up else 'to the left and to the right'}. Write the coordinates of both foci.",
             f(c, up), [w(f(sp.sqrt(abs(a * a - b * b)), up), "law", "Квадратуудыг хасчээ. Гиперболд $c^2 = a^2 + b^2$.", "The squares were subtracted. For a hyperbola $c^2 = a^2 + b^2$."),
                        w(f(a, up), "vertex", "Энэ нь гиперболын оройнууд. Фокусууд оройнуудаас цаана байна.", "Those are the vertices. The foci are beyond the vertices."),
                        w(f(c, not up), "wrong-axis", "Фокусууд салаанууд нээгдэх чиглэлийн тэнхлэг дээр байх ёстой.", "The foci must be on the axis along which the branches open.")],
             (f"Тэгш өнцөгтийн талуудын хагас ${X_}$ ба ${Y_}$. ${q}$, $c = {L(c)}$. Төв ${pt(h, k)}$-ээс салаанууд нээгдэх чиглэлийн дагуу $c$ зайд тавина.",
              f"Half the sides of the rectangle are ${X_}$ and ${Y_}$. ${q}$, so $c = {L(c)}$. Go this far from the centre ${pt(h, k)}$ in the directions in which the branches open."),
             ("Төвөөс фокус хүртэлх зай нь төвөөс тэгш өнцөгтийн орой хүртэлх зайтай тэнцүү.", "The distance from the centre to a focus equals the distance from the centre to a corner of the rectangle."),
             [f"Eq({X_}**2 + {Y_}**2, {E(c)}**2)"], fig=plane(paths=[box], lines=[(s, k - s * h, None, True), (-s, k + s * h, None, True)], points=[(h, k)]))


@Ep.kind("figure", 2, [(2, (5, 8)), (Q(1, 2), (6, 5)), (1, (-3, 5))])
def _(k, p):
    N = p[0] ** 2 * Q(k) ** 2 - Q(p[1]) ** 2
    up = N < 0
    X2, Y2 = abs(N) / Q(k) ** 2, abs(N)
    a2, b2 = (Y2, X2) if up else (X2, Y2)
    sq = lambda s, t: ud(s, t) if up else el(s, t, s="-")
    good, flip = sq(a2, b2), (el(b2, a2, s="-") if up else ud(b2, a2))
    e = poly((Q(k) ** 2, "x^2"), (-1, "y^2"), eq="N")
    return P("Зурагт гиперболын хоёр асимптот ба гипербол дээрх $P$ цэгийг өгчээ. Гиперболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             "The figure shows the two asymptotes of a hyperbola and a point $P$ of the hyperbola. Write the equation of the hyperbola in standard form.",
             f"${good}$", [w(f"${flip}$", "wrong-axis", "Энэ гиперболын асимптот нь мөн адил, гэхдээ салаанууд нь $P$ цэг байхгүй хэсэгт байна.", "This hyperbola has the same asymptotes, but its branches lie in the parts of the plane where $P$ is not."),
                           w(f"${sq(sp.sqrt(a2), sp.sqrt(b2))}$", "not-squared", "Хуваарьт хагас тэнхлэгүүдийн квадрат байх ёстой.", "The denominators must be the squares of the half axes."),
                           w(f"${sq(2*a2, 2*b2)}$", "scale", "Асимптот нь таарна, гэхдээ $P$ цэгийг орлуулахад $1$ гарахгүй.", "The asymptotes fit, but the point $P$ does not give $1$.")],
             (f"Асимптотууд {ln(k, 0)} ба {ln(-k, 0)} тул тэгшитгэлийг ${e}$ гэж бичиж болно. $P{pt(*p)}$ цэгээс $N = {rat(N)}$. Хоёр талыг $N$-д хуваавал ${good}$.",
              f"The asymptotes are {ln(k, 0)} and {ln(-k, 0)}, so the equation can be written ${e}$. The point $P{pt(*p)}$ gives $N = {rat(N)}$. Dividing by $N$ gives ${good}$."),
             ("Асимптотуудаас хоёр хагас тэнхлэгийн харьцааг, $P$ цэгээс хэмжээг нь олно.", "The asymptotes give the ratio of the half axes, and $P$ gives the size."),
             [f"Eq({'-' if up else ''}(Rational({p[0]**2})/{S(X2)} - Rational({p[1]**2})/{S(Y2)}), 1)", f"Eq({S(Y2)}/{S(X2)}, {S(k)}**2)"],
             fig=plane(x=G8, y=G8, lines=[(k, 0, None, True), (-k, 0, None, True)], points=[(*p, "P")]))


@Ep.kind("figure", 2, [((6, 5), 0), ((-4, 6), 0), ((5, 6), 1)])
def _(p, up):
    """P is straight above (or beside) one focus."""
    c = abs(p[1] if up else p[0])
    f1, f2 = ((0, -c), (0, c)) if up else ((-c, 0), (c, 0))
    d1, d2 = dist(p, f1), dist(p, f2)
    A2 = Q(abs(d1 - d2)) ** 2 / 4
    B2 = c * c - A2
    assert d1.is_Integer and d2.is_Integer and A2.q == 1
    g = ud if up else (lambda s, t: el(s, t, s="-"))
    s2 = Q(d1 + d2) ** 2 / 4
    ell = el(s2 - c * c, s2) if up else el(s2, s2 - c * c)
    return P("Зурагт гиперболын $F_1$, $F_2$ фокусууд ба гипербол дээрх $P$ цэгийг өгчээ. Гиперболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             "The figure shows the foci $F_1$ and $F_2$ of a hyperbola and a point $P$ of the hyperbola. Write its equation in standard form.",
             f"${g(A2, B2)}$", [w(f"${ell}$", "sum-difference", "Хоёр зайн нийлбэрийг авч эллипс бичжээ. Гиперболд ялгавар нь тогтмол.", "The sum of the distances was used, which gives an ellipse. For a hyperbola the difference is constant."),
                                w(f"${g(B2, A2)}$", "swap-ab", "$a^2$ ба $b^2$-ыг сольжээ. $a^2$ нь эерэг гишүүний доор байна.", "$a^2$ and $b^2$ are swapped. $a^2$ stands under the positive term."),
                                w(f"${g(A2, c*c)}$", "c-for-b", "$b^2$-ын оронд $c^2$ бичжээ.", "$c^2$ was written in place of $b^2$.")],
             (f"$PF_1 = {d1}$, $PF_2 = {d2}$. $2a = {abs(d1-d2)}$ тул $a^2 = {A2}$. $c = {c}$ тул $b^2 = {c*c} - {A2} = {B2}$.",
              f"$PF_1 = {d1}$ and $PF_2 = {d2}$. $2a = {abs(d1-d2)}$, so $a^2 = {A2}$. Since $c = {c}$, $b^2 = {c*c} - {A2} = {B2}$."),
             ("$P$ цэгээс хоёр фокус хүртэлх зайг олоод ялгаврыг нь аваарай.", "Find the distances from $P$ to both foci and take their difference."),
             [f"Eq(Rational({(p[1] if up else p[0])**2},{A2}) - Rational({(p[0] if up else p[1])**2},{B2}), 1)", f"Eq({A2} + {B2}, {c}**2)"],
             fig=plane(x=G8, y=G8, points=[(*f1, "F₁"), (*f2, "F₂"), (*p, "P")]))


@Ep.kind("recall", 2, [(1, 6, 25), (4, -8, 40), (1, -10, 9)])
def _(a, b, c):
    r = math.isqrt(a)
    k = Q(b, 2 * r)
    d = c - k * k
    q = poly((a, "x^2"), (b, "x"), (c, ""), eq=None)
    g = lambda t: math.sqrt(a * t * t + b * t + c)
    assert abs(g(1e6) - (r * 1e6 + float(k))) < 1e-4
    l = lin(r, k)
    sq = f"y^2 = ({l})^2 {sg(d)}"
    return P(f"$f(x) = \\sqrt{{{q}}}$ функцийн график нь гиперболын хэсэг. $x$ өсөхөд график нэг шулуунд улам ойртоно. Тэр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"The graph of $f(x) = \\sqrt{{{q}}}$ is part of a hyperbola. As $x$ grows, the graph comes closer and closer to one straight line. Write the equation of this line in the form $y = mx + b$.",
             ln(r, k), [w(ln(r, 0), "leading-only", "Зөвхөн $x^2$-той гишүүнийг харжээ. $x$-тэй гишүүн шулууныг шилжүүлнэ.", "Only the $x^2$ term was used. The term with $x$ shifts the line."),
                        w(ln(-r, -k), "other-side", "Энэ шулуунд график $x$ буурахад ойртоно.", "The graph approaches this line when $x$ decreases."),
                        w(f"$y = {lin(r, 0)} + {L(sp.sqrt(c))}$", "root-of-sum", "$x^2$-той гишүүн ба сул гишүүнээс тус тусад нь язгуур гаргаад нэмжээ. Нийлбэрийн язгуур язгууруудын нийлбэртэй тэнцүү биш.", "The roots of the $x^2$ term and of the constant were taken separately and added. The root of a sum is not the sum of the roots.")],
             (f"$y = f(x)$ гэвэл ${sq}$. Энэ гиперболын асимптотууд $y = \\pm({l})$. $x$ их үед $f(x) > 0$, ${l} > 0$ тул шулуун нь {ln(r, k)}.",
              f"With $y = f(x)$ we get ${sq}$. The asymptotes of this hyperbola are $y = \\pm({l})$. For large $x$ we have $f(x) > 0$ and ${l} > 0$, so the line is {ln(r, k)}."),
             ("Язгуур доторх илэрхийллээс бүтэн квадрат ялгаарай.", "Complete the square under the root."),
             [f"Eq(expand(({r}*x + {S(k)})**2 + {S(d)} - ({a}*x**2 + ({b})*x + {c})), 0)"])


@Ep.kind("figure", 2, [(9, 60, 0), (4, 120, 0), (12, 60, 1)])
def _(a2, t, up):
    f = Q(1, 3) if t == 60 else Q(3)
    b2 = a2 * f
    e = f"{over('y^2', a2)} - {F('x^2', 'b^2')} = 1" if up else f"{over('x^2', a2)} - {F('y^2', 'b^2')} = 1"
    a, b = math.sqrt(a2), math.sqrt(float(b2))
    s = a / b if up else b / a
    root = "b = \\frac{a}{\\sqrt{3}}" if t == 60 else "b = a\\sqrt{3}"
    return P(f"Зурагт ${e}$ гипербол ба асимптотуудыг нь харуулав. Асимптотуудын хоорондох, {'дээд' if up else 'баруун'} салааг агуулсан өнцөг ${t}^\\circ$. $b^2$-ыг олоорой.",
             f"The figure shows the hyperbola ${e}$ and its asymptotes. The angle between the asymptotes that contains the {'upper' if up else 'right'} branch is ${t}^\\circ$. Find $b^2$.",
             f"${rat(b2)}$", [w(f"${rat(a2 / f)}$", "reciprocal", "$a$ ба $b$-ийн үүргийг сольжээ. Өнцгийн хагасын эсрэг талд $b$ байна.", "The roles of $a$ and $b$ are swapped. $b$ is opposite half of the angle."),
                                     w(f"${rat(a2 + b2)}$", "law", "Энэ нь $c^2 = a^2 + b^2$.", "That is $c^2 = a^2 + b^2$."),
                                     w(f"${L(sp.sqrt(b2))}$", "no-square", "Энэ нь $b$. Асуулт $b^2$-ын тухай.", "That is $b$. The question asks for $b^2$.")],
             (f"Тэнхлэг өнцгийг хагаслана: ${t//2}^\\circ$. Энэ өнцөгтэй тэгш өнцөгт гурвалжны катетууд $a$ ба $b$, эсрэг катет нь $b$. ${root}$ тул $b^2 = {rat(b2)}$.",
              f"The axis halves the angle: ${t//2}^\\circ$. A right triangle with this angle has the legs $a$ and $b$, and $b$ is opposite the angle. ${root}$, so $b^2 = {rat(b2)}$."),
             ("Гиперболын тэнхлэг асимптотуудын хоорондох өнцгийг хагаслана.", "The axis of the hyperbola halves the angle between the asymptotes."),
             [f"Eq(tan(pi*{t}/360)**2*{a2}, {S(b2)})"], fig=plane(x=G8, y=G8, paths=hyperbola(0, 0, a, b, G8, G8, up=bool(up)), lines=[(s, 0, None, True), (-s, 0, None, True)]))


@Ep.kind("compare", 3, [(4, 9, Q(3, 2), 1), (9, 4, Q(2, 3), 0), (9, 16, 1, 3)])
def _(A2, B2, k, b):
    q = sp.Poly(sp.expand(x ** 2 / Q(A2) - (k * x + b) ** 2 / Q(B2) - 1), x)
    n = len(sp.real_roots(q)) if q.degree() > 0 else 0
    assert (n < 2) == (sp.sqrt(Q(B2, A2)) == k)
    three = ("Шулуун гиперболтой хамгийн ихдээ хоёр цэгт огтлолцоно.", "A straight line meets a hyperbola in at most two points.")
    cancel = ("Орлуулахад $x^2$ устана, тэгэхээр хоёр шийд гарахгүй.", "The $x^2$ terms cancel when you substitute, so there cannot be two solutions.")
    fb = {1: {0: ("Энэ шулуун асимптоттой параллель боловч асимптот биш. Орлуулж үзээрэй.", "This line is parallel to an asymptote but is not the asymptote itself. Substitute and see."), 2: cancel, 3: three},
          0: {1: ("Энэ шулуун өөрөө асимптот. Орлуулахад ямар тэнцэтгэл гарахыг хараарай.", "This line is itself an asymptote. See what equality you get by substituting."), 2: cancel, 3: three},
          2: {0: ("Налалт нь асимптотынхоос бага тул шулуун хоёр салааг хоёуланг нь огтолно.", "The slope is less than that of the asymptote, so the line cuts both branches."), 1: ("Орлуулахад квадрат тэгшитгэл гарна. Түүний хоёр шийдийг олоорой.", "Substituting gives a quadratic equation. Find both of its solutions."), 3: three}}[n]
    expl = [("Шулуун нь асимптот. Орлуулахад $0 = 1$ гарна, ерөнхий цэг байхгүй.", "The line is an asymptote. Substituting gives $0 = 1$, so there is no common point."),
            ("Шулуун асимптоттой параллель. Орлуулахад $x^2$ устаж, ганц шийдтэй шугаман тэгшитгэл үлдэнэ.", "The line is parallel to an asymptote. Substituting cancels $x^2$ and leaves a linear equation with one solution."),
            ("Шулууны налалт асимптотынхоос бага. Орлуулахад ялгаатай хоёр шийдтэй квадрат тэгшитгэл гарна.", "The slope of the line is less than that of the asymptote. Substituting gives a quadratic equation with two different solutions.")][n]
    c2, c1, c0 = (sp.expand(q.as_expr()).coeff(x, j) for j in (2, 1, 0))
    chk = [f"Eq(expand(x**2/{A2} - ({S(k)}*x+({b}))**2/{B2} - 1 - ({S(c2)}*x**2 + {S(c1)}*x + {S(c0)})), 0)", "Gt(({0})**2 - 4*({1})*({2}), 0)".format(S(c1), S(c2), S(c0)) if n == 2 else f"Eq({S(c2)}, 0)"]
    return P(f"{ln(k, b)} шулуун ${el(A2, B2, s='-')}$ гиперболтой хэдэн ерөнхий цэгтэй вэ?", f"How many points does the line {ln(k, b)} have in common with the hyperbola ${el(A2, B2, s='-')}$?",
             f"${n}$", [w(f"${j}$", "count", *b_) for j, b_ in fb.items()], expl,
             ("Шулууны налалтыг асимптотын налалттай жишээд, дараа нь орлуулж шалгаарай.", "Compare the slope of the line with that of the asymptotes, then substitute."), chk)


@Ep.kind("open", 3, [(15,), (12,), (9,)])
def _(n):
    al = [(a, b) for a in range(-40, 41) for b in range(-40, 41) if a * a - b * b == n]
    v, pos, right = len(al), sum(a > 0 and b > 0 for a, b in al), sum(a > 0 for a, b in al)
    fac = [(d, n // d) for d in range(1, n + 1) if n % d == 0 and d <= n // d and (d + n // d) % 2 == 0]
    ls = ", ".join(f"${p} \\cdot {q}$" for p, q in fac)
    zero = sum(b == 0 and a > 0 for a, b in al)
    return P(f"$x^2 - y^2 = {n}$ гипербол дээр хоёр координат нь хоёулаа бүхэл тоо байх хэдэн цэг байна вэ?", f"How many points of the hyperbola $x^2 - y^2 = {n}$ have two integer coordinates?",
             f"${v}$", [w(f"${right}$", "one-of-two", "Зөвхөн баруун салааны цэгүүдийг тоолжээ.", "Only the points of the right branch were counted."),
                        w(f"${pos}$", "one-of-two", "Зөвхөн хоёр координат нь эерэг цэгүүдийг тоолжээ.", "Only the points with two positive coordinates were counted."),
                        w(f"${2*v}$", "double", "Цэг бүрийг хоёр удаа тоолжээ.", "Every point was counted twice.")],
             (f"$(x - y)(x + y) = {n}$. Хоёр үржигдэхүүний ялгавар $2y$ тул хоёулаа тэгш эсвэл хоёулаа сондгой. Тохирох задаргаа: {ls}. Дараалал ба тэмдгийг өөрчилж нийт ${v}$ цэг олно.",
              f"$(x - y)(x + y) = {n}$. The two factors differ by $2y$, so both are even or both are odd. The factorings that work: {ls}. Changing the order and the signs gives ${v}$ points in all."),
             ("Зүүн талыг үржигдэхүүн болгон задлаарай.", "Factor the left side."), [f"Eq({a}**2 - {b}**2, {n})" for a, b in al if a > 0 and b >= 0] + [f"Eq(4*{pos} + 2*{zero}, {v})"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Муруйг тэгшитгэлээс нь таних", "Telling the curves apart"),
          ("Квадрат гишүүдийн тэмдэг муруйн төрлийг, хэмжээ нь хэлбэрийг заана.", "The signs of the squared terms give the type of the curve, and their sizes give its shape."),
          ("Параметр, хагас график, нөхцөлөөс муруйн төрөл, байрлалыг тогтоох.", "Decide the type and position of a curve from a parameter, a half graph or a condition."),
          ("Нэг квадрат: парабол. Ижил тэмдэгтэй хоёр квадрат: эллипс, коэффициент тэнцүү бол тойрог. Эсрэг тэмдэгтэй: гипербол.", "One square: a parabola. Two squares with the same sign: an ellipse, or a circle if the coefficients are equal. Opposite signs: a hyperbola."))


@Fp.kind("stripped-drill", 1, [(0,), (1,), (2,)])
def _(i):
    closed = ("Хоёр коэффициент эерэг бол график битүү муруй болно. Зурагт хоёр салаа байна.", "If both coefficients are positive, the graph is a closed curve. The figure shows two branches.")
    split = ("Тэмдэг нь эсрэг бол график хоёр салаатай болно. Зурагт битүү муруй байна.", "With opposite signs the graph would have two branches. The curve in the figure is closed.")
    A_, C_, N, ans, wr = [
        (4, 9, 100, "0 < A < C", [("0 < C < A", "swap", ("Урт тэнхлэг $x$ тэнхлэг дээр байна. Том коэффициент богино тэнхлэг өгдөг.", "The long axis is on the $x$-axis. A larger coefficient gives a shorter axis.")), ("A < 0 < C", "type", split), ("C < 0 < A", "type", split)]),
        (-1, 4, 16, "A < 0 < C", [("C < 0 < A", "wrong-axis", ("Ийм гипербол баруун, зүүн тийш нээгдэнэ.", "Such a hyperbola opens to the left and right.")), ("0 < A < C", "type", closed), ("0 < C < A", "type", closed)]),
        (4, -1, 16, "C < 0 < A", [("A < 0 < C", "wrong-axis", ("Ийм гипербол дээш, доош нээгдэнэ.", "Such a hyperbola opens up and down.")), ("0 < C < A", "type", closed), ("0 < A < C", "type", closed)])][i]
    path = ellipse(0, 0, math.sqrt(N / A_), math.sqrt(N / C_)) if i == 0 else hyperbola(0, 0, 2, 4, G6, G6, up=i == 1)
    assert all(abs(A_ * a * a + C_ * b * b - N) < 0.02 for p in path for a, b in p)
    why = [("Битүү муруй тул $A$, $C$ хоёулаа эерэг. График $x$ тэнхлэгийн дагуу илүү сунасан тул $A$ нь бага.", "The curve is closed, so $A$ and $C$ are both positive. It is longer along the $x$-axis, so $A$ is the smaller one."),
           ("График $y$ тэнхлэгийг огтолно: $Cy^2 = N$ тул $C > 0$. $x$ тэнхлэгийг огтлохгүй тул $A < 0$.", "The graph meets the $y$-axis: $Cy^2 = N$, so $C > 0$. It does not meet the $x$-axis, so $A < 0$."),
           ("График $x$ тэнхлэгийг огтолно: $Ax^2 = N$ тул $A > 0$. $y$ тэнхлэгийг огтлохгүй тул $C < 0$.", "The graph meets the $x$-axis: $Ax^2 = N$, so $A > 0$. It does not meet the $y$-axis, so $C < 0$.")][i]
    val = {"0": 0, "A": A_, "C": C_}
    a, b, c = ans.split(" < ")
    return P("Зурагт $Ax^2 + Cy^2 = N$ тэгшитгэлийн графикийг өгчээ. Энд $N > 0$, $C \\ne 0$, $A \\ne 0$. $0$, $A$, $C$ гурвыг $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
             "The figure shows the graph of the equation $Ax^2 + Cy^2 = N$, where $N > 0$, $C \\ne 0$ and $A \\ne 0$. Write $0$, $A$ and $C$ in increasing order with $<$ signs.",
             f"${ans}$", [w(f"${q}$", t, *fb) for q, t, fb in wr], why,
             ("График аль тэнхлэгийг огтолж байна вэ? $x = 0$, дараа нь $y = 0$ гэж тавиарай.", "Which axes does the graph meet? Put $x = 0$ and then $y = 0$."),
             [f"Lt({val[a]}, {val[b]})", f"Lt({val[b]}, {val[c]})"], fig=plane(paths=path))


@Fp.kind("reverse", 2, [("4x^2 + ky^2 = 36", "y", "$0 < k < 4$", 4, 36), ("kx^2 + 9y^2 = 36", "y", "$k > 9$", 9, 36), ("kx^2 + 5y^2 = 20", "x", "$0 < k < 5$", 5, 20)])
def _(e, ax, ans, c, N):
    kx, small = e.startswith("k"), ans.startswith("$0")
    test = lambda k: k > 0 and k != c and ((N / (k if kx else c) > N / (c if kx else k)) == (ax == "x"))
    assert all(test(k / 4) == ((0 < k / 4 < c) if small else k / 4 > c) for k in range(-40, 80))
    other = ("Энэ тохиолдолд фокусууд нөгөө тэнхлэг дээр байна.", "Then the foci are on the other axis.")
    wr = [w(f"$k < {c}$", "existence", "$k \\le 0$ үед эллипс биш болно. Энэ нөхцөлийг нэмээрэй.", "For $k \\le 0$ the curve is not an ellipse. Add this condition."), w(f"$k > {c}$", "wrong-axis", *other)] if small else \
         [w(f"$0 < k < {c}$", "wrong-axis", *other), w(f"$k < {c}$", "wrong-axis", "Ийм $k$-гийн хувьд фокусууд $y$ тэнхлэг дээр байхгүй, эсвэл эллипс огт гарахгүй.", "For such $k$ the foci are not on the $y$-axis, or there is no ellipse at all.")]
    wr.append(w("$k > 0$", "too-wide", "Энэ нь зөвхөн битүү муруй байх нөхцөл. Их тэнхлэг аль тэнхлэг дээр байхыг бас шалгаарай.", "That is only the condition for a closed curve. Check also on which axis the major axis lies."))
    kd, cd = F(N, "k"), rat(Q(N, c))
    first = kx == (ax == "x")
    big_, sm = (kd, cd) if first else (cd, kd)
    k1 = Q(c, 2) if small else 2 * c  # a sample value inside the answer
    a, b = (Q(N) / k1, Q(N, c)) if first else (Q(N, c), Q(N) / k1)
    return P(f"${e}$ нь фокусууд нь ${ax}$ тэнхлэг дээр байх эллипсийн тэгшитгэл. $k$-гийн бүх боломжит утгыг тэнцэтгэл бишээр бичээрэй.",
             f"${e}$ is the equation of an ellipse whose foci are on the ${ax}$-axis. Write all possible values of $k$ as an inequality.",
             ans, wr, (f"Стандарт хэлбэрт ${ax}^2$-ын хуваарь ${big_}$, нөгөө хуваарь ${sm}$. Фокусууд ${ax}$ тэнхлэг дээр байхын тулд $k > 0$ ба ${big_} > {sm}$ байх ёстой. Эндээс {ans}.",
                       f"In standard form the denominator of ${ax}^2$ is ${big_}$ and the other one is ${sm}$. For foci on the ${ax}$-axis we need $k > 0$ and ${big_} > {sm}$. Hence {ans}."),
             ("Тэгшитгэлийг стандарт хэлбэрт оруулж, хоёр хуваарийг жишээрэй.", "Bring the equation to standard form and compare the two denominators."),
             [f"Gt({S(a)}, {S(b)})", f"Eq(Rational({N},{c}), {S(Q(N, c))})"])


@Fp.kind("recall", 2, [(-2, 9, -1), (Q(1, 2), 16, 1), (3, -4, 1)])
def _(k, n, s):
    """y = k sqrt(n - x^2) for s = -1, k sqrt(x^2 + n) for s = 1."""
    k2, kn = Q(k) ** 2, abs(n)
    ins = f"{n} - x^2" if s < 0 else f"x^2 {sg(n)}"
    half = ("доод", "lower") if k < 0 else ("дээд", "upper")
    nsq = ("Язгуурын өмнөх тоог квадрат зэрэгт дэвшүүлээгүй байна.", "The number before the root was not squared.")
    isel = ("Энэ бол эллипс. $x^2$ ба $y^2$-ыг нэг талд гаргахад эсрэг тэмдэгтэй болно.", "This is an ellipse. When $x^2$ and $y^2$ are brought to one side, they have opposite signs.")
    if s < 0:
        good, wr = el(kn, kn * k2), [(el(kn, kn * abs(k)), "not-squared", nsq), (el(kn, kn * k2, s="-"), "type", ("Энэ бол гипербол. $x^2$ ба $y^2$-ыг нэг талд гаргахад ижил тэмдэгтэй болно.", "This is a hyperbola. When $x^2$ and $y^2$ are brought to one side, they have the same sign.")), (el(kn * k2, kn), "swap-ab", ("Хоёр хуваарийг сольжээ.", "The two denominators are swapped."))]
    elif n > 0:
        good, wr = ud(n * k2, n), [(ud(n * Q(k), n), "not-squared", nsq), (el(n, n * k2), "type", isel), (el(n, n * k2, s="-"), "wrong-axis", ("Энэ гипербол баруун, зүүн тийш нээгдэнэ. Харин функц $x = 0$ үед утгатай.", "This hyperbola opens left and right. But the function has a value at $x = 0$."))]
    else:
        good, wr = el(kn, kn * k2, s="-"), [(el(kn, kn * abs(k), s="-"), "not-squared", nsq), (el(kn, kn * k2), "type", isel), (ud(kn * k2, kn), "wrong-axis", ("Энэ гипербол дээш, доош нээгдэнэ. Харин функц $x = 0$ үед тодорхойлогдохгүй.", "This hyperbola opens up and down. But the function is not defined at $x = 0$."))]
    lhs = f"({S(k)})**2*({n} - x**2)" if s < 0 else f"({S(k)})**2*(x**2 + ({n}))"
    rhs = f"{S(kn*k2)}*(1 - x**2/{kn})" if s < 0 else f"{S(kn*k2)}*(x**2/{kn} {'+' if n > 0 else '-'} 1)"
    return P(f"$y = {rat(k)}\\sqrt{{{ins}}}$ функцийн график нь конусын огтлолын {half[0]} хагас. Бүтэн муруйн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"The graph of $y = {rat(k)}\\sqrt{{{ins}}}$ is the {half[1]} half of a conic section. Write the equation of the whole curve in standard form.",
             f"${good}$", [w(f"${a}$", t, *fb) for a, t, fb in wr],
             (f"Квадрат зэрэгт дэвшүүлбэл $y^2 = {rat(k2)}({ins})$. Гишүүдийг шилжүүлээд баруун талыг $1$ болговол ${good}$.", f"Squaring gives $y^2 = {rat(k2)}({ins})$. Move the terms and make the right side $1$: ${good}$."),
             ("Хоёр талыг квадрат зэрэгт дэвшүүлээрэй. Язгуурын өмнөх тоо ч квадрат болно.", "Square both sides, including the number before the root."), [f"Eq(expand({lhs} - {rhs}), 0)"])


@Fp.kind("figure", 2, [(10, [("+", 8), ("+", 12), ("-", 12), ("-", 6)]), (8, [("+", 8), ("-", 10), ("+", 6), ("-", 8)]), (12, [("-", 12), ("+", 20), ("-", 14), ("+", 10)])])
def _(d, c):
    no = [i + 1 for i, (o, v) in enumerate(c) if (v < d if o == "+" else v > d)]
    st = lambda l: ", ".join(f"${i}$" for i in l)
    f = lambda o, v: f"$PF_1 + PF_2 = {v}$" if o == "+" else f"$|PF_1 - PF_2| = {v}$"
    t = lambda k: table([("Дугаар", "Number")[k], ("Нөхцөл", "Condition")[k]], [[f"${i+1}$", f(*q)] for i, q in enumerate(c)])
    return P(f"$F_1$ ба $F_2$ цэгүүдийн хоорондох зай ${d}$. Хүснэгтийн нөхцөлүүдээс хавтгайн нэг ч $P$ цэг хангадаггүй бүх нөхцөлийн дугаарыг бичээрэй.{t(0)}",
             f"The points $F_1$ and $F_2$ are ${d}$ apart. Some conditions in the table are not satisfied by any point $P$ of the plane. Write the numbers of all such conditions.{t(1)}",
             st(no), [w(st([i for i in no if c[i - 1][0] == "+"]), "one-of-two", "Зөвхөн нийлбэрийн нөхцөлүүдийг шалгажээ. Ялгаврынхыг ч шалгаарай.", "Only the conditions with a sum were tested. Test those with a difference too."),
                      w(st([i for i in no if c[i - 1][0] == "-"]), "one-of-two", "Зөвхөн ялгаврын нөхцөлүүдийг шалгажээ. Нийлбэрийнхийг ч шалгаарай.", "Only the conditions with a difference were tested. Test those with a sum too."),
                      w(st([i for i in range(1, 5) if i not in no]), "flip", "Эдгээр нөхцөлийг хангах цэг бий. Асуулт эсрэгээрээ.", "There are points that satisfy these conditions. The question asks for the others.")],
             (f"Гурвалжны тэнцэтгэл биш ёсоор $|PF_1 - PF_2| \\le {d}$ ба $PF_1 + PF_2 \\ge {d}$. Нийлбэр нь ${d}$-{W(d, 'abl').split('-')[1]} бага, эсвэл ялгавар нь түүнээс их нөхцөл биелэхгүй: {st(no)}.",
              f"By the triangle inequality $|PF_1 - PF_2| \\le {d}$ and $PF_1 + PF_2 \\ge {d}$. A sum less than ${d}$ or a difference greater than it is impossible: {st(no)}."),
             ("$P$, $F_1$, $F_2$ цэгүүдийг гурвалжны орой гэж үзээрэй. Гурвалжны талууд ямар нөхцөл хангадаг вэ?", "Think of $P$, $F_1$ and $F_2$ as the corners of a triangle. What must its sides satisfy?"),
             [(f"Lt({v}, {d})" if o == "+" else f"Gt({v}, {d})") if i + 1 in no else (f"Ge({v}, {d})" if o == "+" else f"Le({v}, {d})") for i, (o, v) in enumerate(c)])


@Fp.kind("multi-step", 2, [(1, 1, 3, 2), (4, 1, -1, 3), (1, 9, 5, -1)])
def _(a, c, h, k):
    v = a * h * h - c * k * k
    eq = poly((a, "x^2"), (-c, "y^2"), (-2 * a * h, "x"), (2 * c * k, "y"), eq=None) + " + F = 0"
    sq = f"{co(a)}{bx(h)} - {co(c)}{bx(k, 'y')} = {rat(v)} - F"
    return P(f"${eq}$ тэгшитгэлийн график гипербол биш, огтлолцсон хоёр шулуун байна. $F$-ийг олоорой.", f"The graph of ${eq}$ is not a hyperbola but two lines that cross. Find $F$.",
             f"$F = {v}$", [w(f"$F = {a*h*h + c*k*k}$", "sign-in-bracket", "$y$-ийн хаалтын өмнөх хасах тэмдгийг мартжээ. Бүтэн квадратын тоо эсрэг тэмдэгтэй орно.", "The minus sign before the $y$ bracket was forgotten. The number added there comes in with the opposite sign."),
                            w(f"$F = {-v}$", "sign", "Тэмдгийг алджээ. $F$-ийг орлуулаад баруун тал тэг болохыг шалгаарай.", "The sign is wrong. Put $F$ back and check that the right side is zero."),
                            w(f"$F = {a*h*h}$", "one-of-two", "Зөвхөн $x$-ийн бүтэн квадратыг тооцжээ.", "Only the square with $x$ was taken into account.")],
             (f"Бүтэн квадрат ялгавал ${sq}$. Баруун тал тэг үед л зүүн тал хоёр шугаман үржигдэхүүнд задарч, хоёр шулуун гарна. $F = {v}$.",
              f"Completing the squares gives ${sq}$. Only when the right side is zero does the left side split into two linear factors, which gives two lines. So $F = {v}$."),
             ("Бүтэн квадрат ялгаад баруун тал ямар байх ёстойг бодоорой.", "Complete the squares and think what the right side has to be."),
             [f"Eq(expand({a}*(x-({h}))**2 - {c}*(y-({k}))**2 - ({a}*x**2 - {c}*y**2 + ({-2*a*h})*x + ({2*c*k})*y + ({v}))), 0)"])


@Fp.kind("compare", 3, [("(x^2 + y^2 - 25)(4x - 3y) = 0", 3, 0), ("(x^2 + 4y^2 - 25)(x + y) = 0", 3, 1), ("(x^2 - y^2 - 16)(y - x) = 0", 2, 2)])
def _(e, t, i):
    ys = [[4, -4], [2, -2, -3], [2]][i]
    sy = ["(x**2 + y**2 - 25)*(4*x - 3*y)", "(x**2 + 4*y**2 - 25)*(x + y)", "(x**2 - y**2 - 16)*(y - x)"][i]
    assert sorted(set(sp.Poly(sp.sympify(sy).subs(x, t), y).real_roots())) == sorted(ys)
    n = len(ys)
    why = [("Тэгшитгэл тойрог ба $4x - 3y = 0$ шулууныг хамтад нь өгнө. $x = 3$ үед тойргоос $y = 4$, $y = -4$, шулуунаас $y = 4$ гарна. Нэг цэг давхцсан.", "The equation gives a circle and the line $4x - 3y = 0$ together. At $x = 3$ the circle gives $y = 4$, $y = -4$ and the line gives $y = 4$. One point is common."),
           ("Тэгшитгэл эллипс ба $y = -x$ шулууныг хамтад нь өгнө. $x = 3$ үед эллипсээс $y = 2$, $y = -2$, шулуунаас $y = -3$ гарна.", "The equation gives an ellipse and the line $y = -x$ together. At $x = 3$ the ellipse gives $y = 2$, $y = -2$ and the line gives $y = -3$."),
           ("Тэгшитгэл гипербол ба $y = x$ шулууныг хамтад нь өгнө. $x = 2$ үед гиперболоос $y^2 = -12$ гарах тул тэнд цэг байхгүй. Шулуунаас $y = 2$ гарна.", "The equation gives a hyperbola and the line $y = x$ together. At $x = 2$ the hyperbola gives $y^2 = -12$, so it has no point there. The line gives $y = 2$.")][i]
    line = ("Зөвхөн шулууны цэгийг тоолжээ.", "Only the point of the line was counted.")
    fb = [{3: ("Нэг цэг тойрог, шулуун хоёрын аль алин дээр байгаа. Түүнийг хоёр удаа тоолжээ.", "One point is on both the circle and the line. It was counted twice."), 1: line, 4: ("Тойрог дээр хоёр, шулуун дээр нэг цэг бий. Давхцалыг шалгаарай.", "There are two points on the circle and one on the line. Check for a common point.")},
          {2: ("Зөвхөн эллипсийн цэгүүдийг тоолжээ.", "Only the points of the ellipse were counted."), 1: line, 4: ("Эллипс дээр хамгийн ихдээ хоёр, шулуун дээр нэг цэг бий.", "There are at most two points on the ellipse and one on the line.")},
          {3: ("$x = 2$ үед гиперболын цэг байхгүй. $y^2$ сөрөг гарна.", "The hyperbola has no points at $x = 2$. The value of $y^2$ comes out negative."), 2: ("Гиперболоос хоёр цэг авчээ. $y^2$-ын тэмдгийг шалгаарай.", "Two points were taken from the hyperbola. Check the sign of $y^2$."), 0: ("Шулууны цэгийг мартжээ.", "The point of the line was forgotten.")}][i]
    return P(f"${e}$ тэгшитгэлийн график дээр $x$ координат нь ${t}$ байх хэдэн цэг байна вэ?", f"How many points of the graph of ${e}$ have $x$-coordinate ${t}$?",
             f"${n}$", [w(f"${j}$", "count", *b) for j, b in fb.items()], why,
             ("Үржвэр тэг байхын тулд ядаж нэг үржигдэхүүн нь тэг байна.", "A product is zero when at least one factor is zero."),
             [f"Eq(({sy}).subs(x, {t}).subs(y, {v}), 0)" for v in ys] + [f"Eq({n}, Integer({len(ys)}))"])


@Fp.kind("figure", 3, [("tilt", 40), ("beam", 35), ("tilt", 64)])
def _(mode, g):
    """The full angle of the beam and the tilt α of its axis: the edge is a parabola when α is half of the beam."""
    v = Q(g, 2) if mode == "tilt" else Q(2 * g)
    T, W2, H_ = 55, 16, 5.0  # the drawn position: another tilt, both edge rays reach the floor
    X = lambda deg: H_ / math.tan(math.radians(deg))
    pts = {"T": (0, H_), "M": (X(T), 0), "A": (X(T + W2), 0), "B": (X(T - W2), 0), "l": (-1.5, 0), "r": (X(T - W2) + 1.5, 0)}
    fig = geo_fig(pts, [polygon("T", "A", "B", fill=True), seg("l", "r"), seg("T", "M", dashed=True), ang("M", "T", "l", "α")], show=("T",))
    dg = lambda t: f"${rat(t)}^\\circ$"
    if mode == "tilt":
        ask = (f"Захын хоёр туяаны хоорондох хамгийн том өнцөг ${g}^\\circ$. Толбоны зах парабол байхын тулд $\\alpha$ хэдэн градус байх ёстой вэ?", f"The greatest angle between two edge rays is ${g}^\\circ$. How many degrees must $\\alpha$ be for the edge of the spot to be a parabola?")
        wr = [w(dg(g), "not-halved", "Тэнхлэг хоёр захын туяаны дунд байгаа. Бүтэн өнцгийг хагаслах ёстой.", "The axis is halfway between the edge rays. The full angle has to be halved."), w(dg(90 - v), "from-vertical", "Энэ нь тэнхлэг ба босоо чиглэлийн хоорондох өнцөг. $\\alpha$-г шалнаас хэмжинэ.", "That is the angle between the axis and the vertical. $\\alpha$ is measured from the floor."), w(dg(90), "circle", "Ингэвэл гэрэл эгц доош тусаж, толбоны зах тойрог болно.", "Then the light points straight down and the edge of the spot is a circle.")]
        why = (f"Тэнхлэг ба захын туяаны хоорондох өнцөг ${rat(v)}^\\circ$. Дээд захын туяа шалтай параллель байхад тэнхлэг шалтай мөн ${rat(v)}^\\circ$ өнцөг үүсгэнэ.", f"The angle between the axis and an edge ray is ${rat(v)}^\\circ$. When the upper edge ray is parallel to the floor, the axis also makes an angle of ${rat(v)}^\\circ$ with the floor.")
    else:
        ask = (f"$\\alpha = {g}^\\circ$ үед толбоны зах парабол болжээ. Захын хоёр туяаны хоорондох хамгийн том өнцөг хэдэн градус вэ?", f"When $\\alpha = {g}^\\circ$, the edge of the spot is a parabola. How many degrees is the greatest angle between two edge rays?")
        wr = [w(dg(g), "not-doubled", "Энэ нь тэнхлэг ба нэг захын туяаны хоорондох өнцөг. Асуулт бүтэн өнцгийн тухай.", "That is the angle between the axis and one edge ray. The question asks for the full angle."), w(dg(90 - g), "from-vertical", "Энэ нь тэнхлэг ба босоо чиглэлийн хоорондох өнцөг.", "That is the angle between the axis and the vertical."), w(dg(180 - 2 * g), "supplement", "Энэ нь олох өнцгийг $180^\\circ$ хүртэл гүйцээх өнцөг.", "That is what remains when the wanted angle is taken from $180^\\circ$.")]
        why = (f"Дээд захын туяа шалтай параллель тул тэнхлэгтэй үүсгэх өнцөг нь $\\alpha = {g}^\\circ$. Доод захын туяа ч тэнхлэгтэй ийм өнцөг үүсгэнэ. Нийт $2 \\cdot {g}^\\circ = {v}^\\circ$.", f"The upper edge ray is parallel to the floor, so its angle with the axis is $\\alpha = {g}^\\circ$. The lower edge ray makes the same angle with the axis. Together $2 \\cdot {g}^\\circ = {v}^\\circ$.")
    return P("Гар чийдэнгийн гэрэл конус хэлбэртэй тархаж, шалан дээр гэрэлт толбо үүсгэнэ. Конусын гадаргуугаар явах туяаг захын туяа гэе. Захын нэг туяа шалтай параллель байхад толбоны зах парабол болдог. Зурагт хажуугаас харсан байрлалыг үзүүлэв, $\\alpha$ нь конусын тэнхлэг ба шалны хоорондох өнцөг. Зураг масштабгүй. " + ask[0],
             "The light of a torch is a cone and makes a bright spot on the floor. Call a ray along the surface of the cone an edge ray. When one edge ray is parallel to the floor, the edge of the spot is a parabola. The figure shows a side view, where $\\alpha$ is the angle between the axis of the cone and the floor. Not to scale. " + ask[1],
             dg(v), wr, why, ("Дээд захын туяаг шалтай параллель болгож зураад параллель шулуунууд дээрх өнцгүүдийг хараарай.", "Draw the upper edge ray parallel to the floor and look at the angles at the parallel lines."),
             [f"Eq({S(v)}*2, {g})" if mode == "tilt" else f"Eq({v}/2, {g})"], fig=fig)


# ---------------------------------------------------------------- G
Gp = Part("G", 3, ("Конусын огтлол бусад функцтэй уулзахад", "Where conics meet other functions"),
          ("Эхлээд зураг төсөөлж, ерөнхий цэгийн тоог харна. Дараа нь тэгшитгэл бодно.", "Picture the graphs first and see how many points they share. Then solve."),
          ("Тойрог, эллипс, гиперболыг язгуур, абсолют утга, илтгэгч функц, логарифм, параметртэй шулуунтай холбож бодох.", "Combine conics with roots, absolute value, exponentials, logarithms and lines with a parameter."),
          ("$y = \\sqrt{r^2 - x^2}$ бол $r$ радиустай тойргийн зөвхөн дээд хагас. Шийдийг тодорхойлогдох мужтай нь шалгаарай.", "$y = \\sqrt{r^2 - x^2}$ is only the upper half of the circle with radius $r$. Check every solution against the domain."))


@Gp.kind("multi-step", 1, [(0,), (1,), (2,)])
def _(i):
    """Equal powers of one base: the graph is a circle."""
    e, lhs, rhs, eq, (h, k, n), base = [
        ("2^{x^2 + 4x} \\cdot 2^{y^2} = 32", "2**(x**2 + 4*x) * 2**(y**2)", "32", "x^2 + 4x + y^2 = 5", (-2, 0, 5), 2),
        ("3^{x^2} \\cdot 3^{y^2 - 7} = 9^{3y}", "3**(x**2) * 3**(y**2 - 7)", "9**(3*y)", "x^2 + y^2 - 7 = 6y", (0, 3, 7), 3),
        ("5^{x^2 - 2x} \\cdot 5^{y^2} = 25^{4 - 4y}", "5**(x**2 - 2*x) * 5**(y**2)", "25**(4 - 4*y)", "x^2 - 2x + y^2 = 8 - 8y", (1, -4, 8), 5)][i]
    r2 = n + h * h + k * k
    r = math.isqrt(r2)
    L1, R1 = (sp.lambdify((x, y), sp.sympify(t, locals={"x": x, "y": y})) for t in (lhs, rhs))
    assert r * r == r2 and all(abs(math.log(L1(h + r * math.cos(t), k + r * math.sin(t))) - math.log(R1(h + r * math.cos(t), k + r * math.sin(t)))) < 1e-9 for t in range(12))
    return P(f"${e}$ тэгшитгэлийн график тойрог. Радиусыг нь олоорой.", f"The graph of ${e}$ is a circle. Find its radius.",
             f"${r}$", [w(f"${r2}$", "no-root", "Энэ нь $r^2$. Язгуур гаргах үлджээ.", "That is $r^2$. The root still has to be taken."),
                        w(m(sp.sqrt(n)), "no-square", "Бүтэн квадрат ялгахад нэмсэн тоог баруун талд нэмээгүй байна.", "The number added to complete the square was not added on the right."),
                        w(f"${2*r}$", "diameter", "Энэ нь диаметр.", "That is the diameter.")],
             (f"Хоёр талыг ${base}$ суурьтай зэрэг болговол илтгэгчүүд тэнцүү: ${eq}$. Бүтэн квадрат ялгавал ${ci(h, k, r2)}$, эндээс $r = {r}$.",
              f"Write both sides as powers of ${base}$. The exponents are equal: ${eq}$. Completing the square gives ${ci(h, k, r2)}$, so $r = {r}$."),
             ("Ижил суурьтай зэргүүдийг үржүүлэхэд илтгэгчүүд нь нэмэгдэнэ.", "When powers of the same base are multiplied, the exponents are added."),
             [f"Eq({n} + ({h})**2 + ({k})**2, {r}**2)"])


@Gp.kind("reverse", 2, [(2, 4, 1, 1), (3, 2, 1, 0), (6, 2, 2, 1)])
def _(b, n, c, up):
    """log_b(u - cv) + log_b(u + cv) = n; u = y when up."""
    u, v = ("y", "x") if up else ("x", "y")
    cv = v if c == 1 else f"{c}{v}"
    N = b ** n
    r = math.isqrt(N)
    assert r * r == N
    q = lambda t, f=0: f"${pt(0, t) if bool(up) != bool(f) else pt(t, 0)}$"
    wh = ("хамгийн доод", "lowest") if up else ("хамгийн зүүн талын", "leftmost")
    e = f"\\log_{{{b}}}({u} - {cv}) + \\log_{{{b}}}({u} + {cv}) = {n}"
    e2 = f"{u}^2 - {co(c*c)}{v}^2 = {b}^{n} = {N}"
    return P(f"${e}$ тэгшитгэлийн графикийн {wh[0]} цэгийн координатыг олоорой.", f"Find the coordinates of the {wh[1]} point of the graph of ${e}$.",
             q(r), [w(q(-r), "domain", "Энэ цэгт логарифмын доторх илэрхийлэл сөрөг болно. Гиперболын зөвхөн нэг салаа үлдэнэ.", "At this point the expressions inside the logarithms are negative. Only one branch of the hyperbola is left."),
                    w(q(N), "no-root", "Гиперболын оройг олохдоо язгуур гаргаагүй байна.", "The root was not taken when the vertex of the hyperbola was found."),
                    w(q(r, 1), "wrong-axis", "Координатуудыг сольжээ. Салаа аль тэнхлэгийг огтлохыг шалгаарай.", "The coordinates are swapped. Check which axis the branch meets.")],
             (f"${u} - {cv} > 0$ ба ${u} + {cv} > 0$ үед ${e2}$. Энэ нь гиперболын ${u} > 0$ байх салаа. ${v} = 0$ үед ${u} = {r}$.",
              f"For ${u} - {cv} > 0$ and ${u} + {cv} > 0$ we have ${e2}$. This is the branch of the hyperbola with ${u} > 0$. At ${v} = 0$ we get ${u} = {r}$."),
             ("Логарифмуудын нийлбэрийг үржвэрийн логарифм болгоорой. Тодорхойлогдох мужийг мартаж болохгүй.", "Turn the sum of logarithms into the logarithm of a product. Remember the domain."),
             [f"Eq({b}**{n}, {r}**2)", f"Gt({r}, 0)"])


@Gp.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    r = 5
    k, b, s, ans, xs = [(Q(1), Q(1), ">", "$-5 \\le x < 3$", [3]), (Q(1, 2), Q(5, 2), "<", "$3 < x \\le 5$", [-5, 3]), (Q(-1), Q(7), ">", "$3 < x < 4$", [3, 4])][i]
    f, g = (lambda t: math.sqrt(max(r * r - t * t, 0))), (lambda t: float(k) * t + float(b))
    ok = [lambda t: -5 <= t < 3, lambda t: 3 < t <= 5, lambda t: 3 < t < 4][i]
    for j in range(-499, 500):
        t = j / 100 + 0.003
        assert ((f(t) > g(t)) if s == ">" else (f(t) < g(t))) == ok(t), t
    above = ("Энэ хэсэгт шулуун хагас тойргийн дээр байна.", "On this part the line is above the half circle.")
    wr = [[w("$x < 3$", "domain", "$x < -5$ үед язгуур тодорхойлогдохгүй.", "For $x < -5$ the root is not defined."), w("$-1 < x < 3$", "positive-only", "Шулуун $x$ тэнхлэгийн доор байх хэсгийг мартжээ. Тэнд язгуур шулуунаас их хэвээр.", "The part where the line is below the $x$-axis was forgotten. There the root is still greater."), w("$3 < x \\le 5$", "flip", *above)],
          [w("$x > 3$", "domain", "$x > 5$ үед язгуур тодорхойлогдохгүй.", "For $x > 5$ the root is not defined."), w("$-5 < x < 3$", "flip", "Энэ хэсэгт хагас тойрог шулууны дээр байна.", "On this part the half circle is above the line."), w("$3 \\le x \\le 5$", "end-value", "$x = 3$ үед хоёр тал тэнцүү.", "At $x = 3$ the two sides are equal.")],
          [w("$3 \\le x \\le 4$", "end-value", "$x = 3$ ба $x = 4$ үед хоёр тал тэнцүү.", "At $x = 3$ and $x = 4$ the two sides are equal."), w("$4 < x \\le 5$", "flip", *above), w("$-5 \\le x \\le 5$", "domain", "Энэ нь зөвхөн язгуурын тодорхойлогдох муж.", "That is only the domain of the root.")]][i]
    cross = ", ".join(f"$x = {v}$" for v in xs)
    root, l = f"\\sqrt{{{r*r} - x^2}}", lin(k, b)
    return P(f"Зурагт $y = {root}$ хагас тойрог ба $y = {l}$ шулууныг харуулав. ${root} {s} {l}$ тэнцэтгэл бишийг бодож, хариуг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The figure shows the half circle $y = {root}$ and the line $y = {l}$. Solve ${root} {s} {l}$ and write the answer as a double inequality.",
             ans, wr, (f"Хоёр график {cross} үед огтлолцоно. Язгуур $-5 \\le x \\le 5$ үед тодорхойлогдоно. Хагас тойрог шулууны {'дээр' if s == '>' else 'доор'} байх хэсэг: {ans}.",
                       f"The graphs meet at {cross}. The root is defined for $-5 \\le x \\le 5$. The half circle is {'above' if s == '>' else 'below'} the line for {ans}."),
             ("Эхлээд огтлолцлын $x$-ийг олж, дараа нь аль график дээр байгааг зургаас хараарай.", "First find $x$ at the common points, then see in the figure which graph is higher."),
             [f"Eq({r*r} - ({v})**2, ({S(k)}*({v}) + {S(b)})**2)" for v in xs] + [f"Ge({S(k)}*({v}) + {S(b)}, 0)" for v in xs],
             fig=plane(y=(-4, 8), **two([halfcircle(0, 0, r, 1)], curve(g, G6, (-4, 8)))))


@Gp.kind("figure", 3, [(3, 0), (4, 1), (5, 2)])
def _(r, i):
    e = ["y = x^2 + k", "y = k - x^2", "x = y^2 + k"][i]
    v = [-r, r, -r][i]
    eq = lambda k: [y - x ** 2 - k, y - k + x ** 2, x - y ** 2 - k][i]
    n = lambda k: len({(a, b) for a, b in sp.solve([x ** 2 + y ** 2 - r * r, eq(k)], [x, y]) if abs(sp.im(sp.N(a))) < 1e-9 and abs(sp.im(sp.N(b))) < 1e-9})
    t = Q(4 * r * r + 1, 4) * (1 if i == 1 else -1)
    assert (n(v), n(-v), n(t), n(0)) == (3, 1, 2, 2)
    k0 = [2, -2, 3][i]  # the drawn position
    par = curve(lambda u: (k0 - u * u) if i == 1 else u * u + k0, G6, G6)
    par = [[(b, a) for a, b in run] for run in par] if i == 2 else par
    end = [("доод", "lowest"), ("дээд", "highest"), ("зүүн захын", "leftmost")][i]
    ax = "$x$" if i == 2 else "$y$"
    return P(f"Зурагт $x^2 + y^2 = {r*r}$ тойрог ба ${e}$ параболын нэг байрлалыг харуулав. $k$-гийн өөр нэг утганд парабол тойрогтой яг гурван ерөнхий цэгтэй болно. Тэр $k$-г олоорой.",
             f"The figure shows the circle $x^2 + y^2 = {r*r}$ and one position of the parabola ${e}$. For another value of $k$ the parabola has exactly three points in common with the circle. Find that $k$.",
             f"$k = {v}$", [w(f"$k = {-v}$", "other-side", "Энэ үед парабол тойрогт ганц цэгт, гаднаас нь хүрнэ.", "Then the parabola touches the circle at a single point, from outside."),
                            w(f"$k = {rat(t)}$", "two-tangent", "Энэ үед парабол тойргийг хоёр цэгт шүргэнэ, өөр ерөнхий цэггүй.", "Then the parabola touches the circle at two points and has no other common point with it."),
                            w("$k = 0$", "through-centre", "Энэ үед орой нь тойргийн төвд байх ба зөвхөн хоёр ерөнхий цэгтэй.", "Then the vertex is at the centre and there are only two common points.")],
             (f"Хоёр график {ax} тэнхлэгийн хувьд тэгш хэмтэй. Сондгой тооны ерөнхий цэгтэй байхын тулд орой нь тойрог дээр байх ёстой. Орой нь тойргийн {end[0]} цэг дээр байхад $k = {v}$, ерөнхий цэг гурав болно.",
              f"Both graphs are symmetric in the {ax}-axis. For an odd number of common points the vertex must be on the circle. With the vertex at the {end[1]} point of the circle, $k = {v}$ and there are three common points."),
             ("Зургийн тэгш хэмийг ажиглаарай. Гурав дахь цэг хаана байх ёстой вэ?", "Notice the symmetry of the picture. Where must the third point be?"),
             [f"Eq(({v})**2, {r*r})", f"Eq(({r}-1)**2 + (2*{r}-1), {r*r})"], fig=plane(**two(ellipse(0, 0, r, r), par)))


@Gp.kind("figure", 3, [(5, 1, 1), (2, 1, -1), (3, -1, 1)])
def _(r, s, d):
    """s sqrt(r^2 - x^2) = d x + c has two solutions."""
    fn = ("-" if s < 0 else "") + f"\\sqrt{{{r*r} - x^2}}"
    rhs = "x + c" if d > 0 else "c - x"
    q2 = f"{r}\\sqrt{{2}}"
    ans = f"${r} \\le c < {q2}$" if s > 0 else f"$-{q2} < c \\le -{r}$"

    def cnt(c, n=3000):
        v = [s * math.sqrt(max(r * r - a * a, 0)) - d * a - c for a in (-r * math.cos(math.pi * j / n) for j in range(n + 1))]
        return sum(p * q < 0 for p, q in zip(v, v[1:]))
    for z in range(-90, 90):
        c = z / 10 + 0.037
        assert (cnt(c) == 2) == ((r <= c < r * 2 ** .5) if s > 0 else (-r * 2 ** .5 < c <= -r)), (c, cnt(c))
    c0 = {5: 2, 2: 1, 3: 0}[r]
    end = f"x = {-r if (s > 0) == (d > 0) else r}"
    top = ("-" if s < 0 else "") + q2
    return P(f"Зурагт $y = {fn}$ хагас тойрог ба $y = {rhs}$ шулууны нэг байрлалыг харуулав. ${fn} = {rhs}$ тэгшитгэл яг хоёр шийдтэй байх $c$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The figure shows the half circle $y = {fn}$ and one position of the line $y = {rhs}$. Write, as a double inequality, all values of $c$ for which the equation ${fn} = {rhs}$ has exactly two solutions.",
             ans, [w(f"$-{q2} < c < {q2}$", "whole-circle", "Энэ нь бүтэн тойргийн хариу. Энд зөвхөн хагас тойрог байна.", "That is the answer for the whole circle. Here there is only half of it."),
                   w(f"${r} < c < {q2}$" if s > 0 else f"$-{q2} < c < -{r}$", "end-value", "Шулуун хагас тойргийн төгсгөлийг дайрах үед ч хоёр ерөнхий цэгтэй.", "When the line passes through the end of the half circle there are two common points as well."),
                   w(f"${r} \\le c \\le {q2}$" if s > 0 else f"$-{q2} \\le c \\le -{r}$", "end-value", "Шүргэх үед ганц ерөнхий цэгтэй.", "When the line is tangent there is only one common point.")],
             (f"Шулуун хагас тойргийн ${end}$ байх төгсгөлийг дайрахад $c = {s*r}$, хоёр ерөнхий цэгтэй. Цааш шилжүүлсээр $c = {top}$ үед шүргэж, ганц цэг үлдэнэ. Иймд {ans}.",
              f"When the line passes through the end of the half circle where ${end}$, $c = {s*r}$ and there are two common points. Moving on, the line becomes tangent at $c = {top}$ and only one point is left. Hence {ans}."),
             ("Шулууныг параллель зөөгөөрэй. Хоёр ерөнхий цэг хэзээ эхэлж, хэзээ дуусах вэ?", "Slide the line parallel to itself. When do two common points begin and when do they end?"),
             [f"Eq(({r}*sqrt(2))**2/2, {r}**2)", f"Eq({d}*({-r if (s > 0) == (d > 0) else r}) + ({s*r}), 0)"], fig=plane(**two([halfcircle(0, 0, r, s)], curve(lambda t: d * t + c0, G6, G6))))


@Gp.kind("compare", 3, [("x", 6, 0, 3), ("y", 10, 0, 5), ("x", 10, 9, 4)])
def _(u, q, c, r):
    cen = Q(q, 2)
    assert cen ** 2 - c == r * r and r <= cen
    e = f"x^2 + y^2 {'+ ' + str(c) + ' ' if c else ''}= {q}|{u}|"
    p = lambda t: f"${rat(t)}\\pi$"
    ce = pt(cen, 0) if u == "x" else pt(0, cen)
    return P(f"${e}$ тэгшитгэлийн график хоёр битүү муруйгаас тогтоно. Эдгээр муруйгаар хүрээлэгдсэн нийт талбайг олоорой. Хариунд $\\pi$-г үлдээнэ.",
             f"The graph of ${e}$ is made of two closed curves. Find the total area enclosed by them. Leave $\\pi$ in the answer.",
             p(2 * r * r), [w(p(r * r), "one-of-two", "Зөвхөн нэг муруйн доторх талбайг олжээ.", "Only the area inside one of the curves was found."),
                            w(p(8 * r * r), "diameter", "Диаметрийг радиус гэж авчээ.", "The diameter was used as the radius."),
                            w(p(4 * r), "length", "Энэ нь муруйнуудын нийт урт. Талбай хэрэгтэй.", "That is the total length of the curves. The area is needed."),
                            w(p(2 * cen * cen), "centre-distance", "Төвөөс координатын эх хүртэлх зайг радиус гэж авчээ.", "The distance from the centre to the origin was used as the radius.")],
             (f"${u} \\ge 0$ үед бүтэн квадрат ялгавал радиус нь ${r}$, төв нь ${ce}$ тойрог гарна. ${u} < 0$ үед түүнтэй тэгш хэмтэй хоёр дахь тойрог гарна. Тойргууд давхцахгүй тул талбай $2 \\cdot {r*r}\\pi = {2*r*r}\\pi$.",
              f"For ${u} \\ge 0$ completing the square gives a circle with radius ${r}$ and centre ${ce}$. For ${u} < 0$ there is a second circle, its mirror image. They do not overlap, so the area is $2 \\cdot {r*r}\\pi = {2*r*r}\\pi$."),
             (f"${u} \\ge 0$ ба ${u} < 0$ гэсэн хоёр тохиолдолд салгаарай.", f"Split into the two cases ${u} \\ge 0$ and ${u} < 0$."),
             [f"Eq({S(cen)}**2 - {c}, {r}**2)", f"Le({r}, {S(cen)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загвар ба олон алхамт бодлого", "Models and multi-step problems"),
         ("Бодлогод ямар зайн нөхцөл байгааг эхлээд олоорой.", "First find the distance rule in the problem."),
         ("Хэд хэдэн муруйн чанар, гурвалжин, хамгийн бага утгыг нэг бодлогод холбох.", "Join the properties of several curves, triangles and least values in one problem."),
         ("Координатын эхийг орой эсвэл төвд байрлуулбал тэгшитгэл хамгийн энгийн болно.", "Put the origin at the vertex or the centre and the equation is simplest."))


@H.kind("modelling", 1, [(20, 8, 6), (30, 10, 12), (10, 4, 4)])
def _(W_, h, t):
    a = Q(W_, 2)
    e = h * sp.sqrt(1 - (t / a) ** 2)
    p = h * (1 - (t / a) ** 2)
    v = e - p
    assert e.is_Rational and v > 0
    big, X_ = W_ >= 20, {20: (-12, 12), 30: (-16, 16), 10: G6}[W_]
    Yr = (0, 12) if big else (0, 6)
    f1 = [(round(float(a) * math.cos(math.pi * j / 80), 4), round(h * math.sin(math.pi * j / 80), 4)) for j in range(81)]
    f2 = curve(lambda u: h * (1 - (u / float(a)) ** 2), (-float(a), float(a)), Yr)
    fig = plane(x=X_, y=Yr, **two([f1], f2), **({"xStep": 4 if W_ == 30 else 2, "yStep": 2} if big else {}))
    y1, y2 = f"y = {h}\\sqrt{{1 - {F(f'{t}^2', f'{a}^2')}}} = {dec(e)}", f"y = {h}\\left(1 - {F(f'{t}^2', f'{a}^2')}\\right) = {dec(p)}"
    return P(f"Зурагт гүүрийн нумын хоёр хувилбарыг харуулав. Хоёулаа ${W_}$ м өргөн, ${h}$ м өндөр. Гаднах муруй нь хагас эллипс, доторх нь парабол. Нумын голоос хэвтээ чиглэлд ${t}$ м зайд эллипс нум параболоос хэдэн метрээр өндөр вэ? Аравтын бутархайгаар бичээрэй.",
             f"The figure shows two designs for the arch of a bridge. Both are ${W_}$ m wide and ${h}$ m high. The outer curve is half an ellipse and the inner one is a parabola. By how many metres is the elliptical arch higher than the parabola at a horizontal distance of ${t}$ m from the middle? Write a decimal.",
             unit(dec(v), MT), [w(unit(dec(e), MT), "wrong-quantity", "Энэ нь эллипс нумын өндөр. Параболын өндрийг хасаарай.", "That is the height of the elliptical arch. Subtract the height of the parabola."),
                                w(unit(dec(p), MT), "wrong-quantity", "Энэ нь парабол нумын өндөр.", "That is the height of the parabolic arch."),
                                w(unit(dec(h - e), MT), "from-top", "Эллипс нум дээд цэгээсээ хэдэн метр доошилсныг олжээ.", "That is how far the elliptical arch has dropped from its top.")],
             (f"Эллипс: ${y1}$. Парабол: ${y2}$. Ялгавар нь ${dec(v)}$ м.", f"Ellipse: ${y1}$. Parabola: ${y2}$. The difference is ${dec(v)}$ m."),
             ("Координатын эхийг суурийн голд авч, хоёр муруйн тэгшитгэлийг бичээрэй.", "Put the origin at the middle of the base and write both equations."),
             [f"Eq({h}*sqrt(1 - ({t}/{S(a)})**2) - {h}*(1 - ({t}/{S(a)})**2), {S(v)})"], fig=fig)


@H.kind("modelling", 2, [(80, 2, 18, 10, 30), (120, 3, 21, 20, 40), (60, 1, 10, 10, 20)])
def _(d, low, top, step, last):
    k = Q(4 * (top - low), d * d)
    f = lambda t: low + k * t * t
    xs = list(range(step, last + 1, step))
    one = sum(f(t) for t in xs)
    v, n = 2 * one + low, 2 * len(xs) + 1
    assert all(f(t).q == 1 for t in xs) and f(Q(d, 2)) == top and last + step == d // 2 + (0 if d // 2 % step == 0 else step)
    X_, Yt, st = (-d // 2, d // 2), (24 if top > 20 else 20 if top > 12 else 12), (8 if top > 20 else 10 if top > 12 else 6)
    fig = plane(x=X_, y=(0, Yt), **two(curve(lambda t: float(f(t)), X_, (0, Yt)), [[(s * t, 0), (s * t, int(f(t)))] for t in xs for s in (1, -1)] + [[(0, 0), (0, low)]]), xStep=step, yStep=st)
    row = ", ".join(f"${f(t)}$" for t in xs)
    return P(f"Дүүжин гүүрийн кабель парабол хэлбэртэй. Хоёр цамхгийн хоорондох зай ${d}$ м. Кабелийн хамгийн доод цэг замаас ${low}$ м, цамхаг дээрх үзүүр нь ${top}$ м өндөрт байна. Голд нэг, түүнээс хоёр тийш ${step}$ м тутамд босоо утас кабель ба замыг холбоно. Зурагт бүх ${n}$ утсыг харуулав. Утаснуудын нийт урт хэдэн метр вэ?",
             f"The cable of a suspension bridge has the shape of a parabola. The towers are ${d}$ m apart. The lowest point of the cable is ${low}$ m above the road and its ends on the towers are ${top}$ m above it. Vertical wires join the cable to the road: one in the middle and then every ${step}$ m on both sides. The figure shows all ${n}$ wires. How many metres long are the wires in total?",
             unit(v, MT), [w(unit(one, MT), "one-side", "Зөвхөн нэг талын утсыг нэмжээ.", "Only the wires on one side were added."),
                           w(unit(2 * one, MT), "no-middle", "Голын утсыг мартжээ.", "The wire in the middle was forgotten."),
                           w(unit(v - low * n, MT), "no-low", f"Кабелийн доод цэг замаас ${low}$ м өндөрт гэдгийг тооцоогүй байна.", f"The height of ${low}$ m of the lowest point above the road was not included.")],
             (f"$y = ax^2 + {low}$ гэе. ${pt(Q(d, 2), top)}$ цэгээс $a = {rat(k)}$. Голоос нэг тийш утаснууд {row} м. Нийт $2 \\cdot {one} + {low} = {v}$ м.", f"Let $y = ax^2 + {low}$. The point ${pt(Q(d, 2), top)}$ gives $a = {rat(k)}$. The wires on one side are {row} m long. In total $2 \\cdot {one} + {low} = {v}$ m."),
             ("Координатын эхийг кабелийн доод цэгийн яг доор, зам дээр аваарай.", "Put the origin on the road, right under the lowest point of the cable."),
             [f"Eq(2*({' + '.join(f'({low} + {S(k)}*{t}**2)' for t in xs)}) + {low}, {v})", f"Eq({low} + {S(k)}*{d//2}**2, {top})"], fig=fig)


@H.kind("multi-step", 2, [(100, 75, 16, 9), (169, 108, 25, 36), (49, 36, 4, 9)])
def _(a2, b2, p2, q2):
    assert a2 - b2 == p2 + q2
    a, p = math.isqrt(a2), math.isqrt(p2)
    return P(f"${el(a2, b2)}$ эллипс ба ${el(p2, q2, s='-')}$ гипербол ижил $F_1$, $F_2$ фокустай. $P$ нь тэдгээрийн нэг огтлолцлын цэг, $PF_1 > PF_2$. $PF_1$-ийг олоорой.",
             f"The ellipse ${el(a2, b2)}$ and the hyperbola ${el(p2, q2, s='-')}$ have the same foci $F_1$ and $F_2$. $P$ is one of their common points and $PF_1 > PF_2$. Find $PF_1$.",
             f"${a+p}$", [w(f"${a-p}$", "one-of-two", "Энэ нь $PF_2$, богино зай.", "That is $PF_2$, the shorter distance."),
                          w(f"${2*(a+p)}$", "not-halved", "Нийлбэр ба ялгаврыг нэмээд $2$-т хуваагаагүй байна.", "The sum and the difference were added but not divided by $2$."),
                          w(f"${2*(a-p)}$", "not-halved", "Ялгаврыг нийлбэрээс хасжээ. Энэ нь $PF_2$-ыг хоёр дахин авсантай тэнцүү.", "The difference was taken from the sum. That is $PF_2$ doubled.")],
             (f"Эллипсээс $PF_1 + PF_2 = {2*a}$, гиперболоос $PF_1 - PF_2 = {2*p}$. Нэмбэл $2PF_1 = {2*a+2*p}$, $PF_1 = {a+p}$.", f"The ellipse gives $PF_1 + PF_2 = {2*a}$ and the hyperbola gives $PF_1 - PF_2 = {2*p}$. Adding, $2PF_1 = {2*a+2*p}$ and $PF_1 = {a+p}$."),
             ("Огтлолцлын цэгийн координатыг олох шаардлагагүй. Хоёр муруйн тодорхойлолтыг бичээрэй.", "There is no need for the coordinates of the common point. Write down the definitions of the two curves."),
             [f"Eq({a2} - {b2}, {p2} + {q2})", f"Eq((2*sqrt({a2}) + 2*sqrt({p2}))/2, {a+p})"])


@H.kind("figure", 2, [("y^2 = 12x", 3, 0), ("x^2 = 8y", 2, 1), ("y^2 = -20x", 5, 2)])
def _(e, q, i):
    s3 = math.sqrt(3)
    rot = [lambda a, b: (a, b), lambda a, b: (b, a), lambda a, b: (-a, b)][i]
    pts = {"P": rot(3, 2 * s3), "H": rot(-1, 2 * s3), "F": rot(1, 0), "d1": rot(-1, -1.6), "d2": rot(-1, 4.6)}
    assert abs(math.dist(pts["P"], pts["F"]) - 4) < 1e-9 and abs(math.dist(pts["H"], pts["F"]) - 4) < 1e-9
    for j in range(31):
        t = -2.4 + 6.6 * j / 30
        pts[f"c{j}"] = rot(t * t / 4, t)
    fig = geo_fig(pts, [seg("d1", "d2", dashed=True), polygon(*[f"c{j}" for j in range(31)], *[f"c{j}" for j in range(29, 0, -1)], color="blue"), seg("P", "H"), seg("H", "F"), seg("F", "P")], show=("P", "H", "F"), height=190)
    return P(f"$F$ нь ${e}$ параболын фокус, $P$ нь парабол дээрх цэг. $P$-ээс директрист буулгасан перпендикулярын суурь нь $H$. Зурагт директрисийг тасархай шугамаар зурав. $PFH$ гурвалжин адил талт бол талынх нь уртыг олоорой.",
             f"$F$ is the focus of the parabola ${e}$ and $P$ is a point of the parabola. $H$ is the foot of the perpendicular from $P$ to the directrix. In the figure the directrix is dashed. The triangle $PFH$ is equilateral. Find the length of its side.",
             f"${4*q}$", [w(f"${2*q}$", "half", "Энэ нь фокус ба директрисийн хоорондох зай, гурвалжны талын хагастай тэнцүү.", "That is the distance between the focus and the directrix, which is half of the side."),
                          w(f"${q}$", "focal", "Энэ нь оройгоос фокус хүртэлх зай.", "That is the distance from the vertex to the focus."),
                          w(f"${2*q}\\sqrt{{3}}$", "height", "Энэ нь $P$-ээс параболын тэнхлэг хүртэлх зай, гурвалжны өндөртэй тэнцүү.", "That is the distance from $P$ to the axis of the parabola, equal to the height of the triangle.")],
             (f"$F$-ээс $PH$-д буулгасан өндөр адил талт гурвалжны талыг хагаслана. $H$ талын хагас нь фокусаас директрис хүртэлх зай ${2*q}$-{W(2*q, 'com').split('-')[1]} тэнцүү. Иймд тал нь ${4*q}$.",
              f"The height from $F$ to $PH$ halves the side of the equilateral triangle. The half next to $H$ equals the distance ${2*q}$ from the focus to the directrix. So the side is ${4*q}$."),
             ("$F$-ээс $PH$ талд өндөр буулгаарай. $PH$-ийн $H$ талын хагас нь ямар зайтай тэнцэх вэ?", "Drop the height from $F$ to the side $PH$. What distance equals the half of $PH$ next to $H$?"),
             [f"Eq(sqrt((3*{q}-{q})**2 + (2*{q}*sqrt(3))**2), {4*q})", f"Eq((2*{q}*sqrt(3))**2, 4*{q}*3*{q})"], fig=fig)


@H.kind("compare", 3, [(25, 9), (25, 16), (18, 9)])
def _(a2, b2):
    c2 = a2 - b2
    n = 4 if c2 > b2 else 2 if c2 == b2 else 0
    fb = {4: ("Дөрвөн цэг байхын тулд $c > b$ байх ёстой. $c$ ба $b$-г жишээрэй.", "For four points $c > b$ is needed. Compare $c$ with $b$."),
          2: ("Хоёр цэг байхын тулд $c = b$ байх ёстой. $c$ ба $b$-г жишээрэй.", "For two points $c = b$ is needed. Compare $c$ with $b$."),
          0: ("Нэг ч цэг байхгүй байхын тулд $c < b$ байх ёстой. $c$ ба $b$-г жишээрэй.", "For no points $c < b$ is needed. Compare $c$ with $b$."),
          1: ("Эллипс хоёр тэнхлэгийнхээ хувьд тэгш хэмтэй тул ийм цэг ганц байж чадахгүй.", "The ellipse is symmetric in both its axes, so there cannot be a single such point.")}
    rel = ">" if c2 > b2 else "=" if c2 == b2 else "<"
    end = ("тойрог эллипстэй ерөнхий цэггүй", "the circle and the ellipse have no common points") if n == 0 else (f"тойрог эллипстэй ${n}$ ерөнхий цэгтэй", f"the circle and the ellipse have ${n}$ common points")
    return P(f"$F_1$, $F_2$ нь ${el(a2, b2)}$ эллипсийн фокусууд. Эллипс дээр $\\angle F_1PF_2 = 90^\\circ$ байх хэдэн $P$ цэг байна вэ?",
             f"$F_1$ and $F_2$ are the foci of the ellipse ${el(a2, b2)}$. How many points $P$ of the ellipse are there with $\\angle F_1PF_2 = 90^\\circ$?",
             f"${n}$", [w(f"${j}$", "count", *fb[j]) for j in (4, 2, 0, 1) if j != n],
             (f"$\\angle F_1PF_2 = 90^\\circ$ байх $P$ цэг $F_1F_2$ диаметртэй $x^2 + y^2 = {c2}$ тойрог дээр оршино. $c^2 = {c2}$, $b^2 = {b2}$ тул $c {rel} b$. Иймд {end[0]}.",
              f"The points $P$ with $\\angle F_1PF_2 = 90^\\circ$ lie on the circle $x^2 + y^2 = {c2}$ with diameter $F_1F_2$. $c^2 = {c2}$ and $b^2 = {b2}$, so $c {rel} b$. Hence {end[1]}."),
             ("$F_1F_2$ хэрчим тэгш өнцгөөр харагдах цэгүүд ямар муруй үүсгэдэг вэ?", "What curve is formed by the points from which $F_1F_2$ is seen at a right angle?"),
             [f"Eq({a2} - {b2}, {c2})", f"{'Gt' if n == 4 else 'Eq' if n == 2 else 'Lt'}({c2}, {b2})"])


@H.kind("figure", 3, [(2, 5), (4, 5), (12, 4)])
def _(q, h):
    """x^2 = q y and A(0, h)."""
    ys = Q(h) - Q(q, 2)
    d2 = Q(h * h) - ys ** 2 if ys > 0 else Q(h * h)
    v = sp.sqrt(d2)
    assert abs(min(math.hypot(t / 500, (t / 500) ** 2 / q - h) for t in range(-8000, 8001)) - float(v)) < 1e-3
    noroot = ("Энэ нь зайн квадрат. Язгуур гаргах үлджээ.", "That is the square of the distance. The root still has to be taken.")
    if ys > 0:
        wr = [w(f"${h}$", "vertex", "Энэ нь орой хүртэлх зай. Хажуугийн цэгүүд илүү ойр байна.", "That is the distance to the vertex. Points to the side of it are nearer."), w(f"${rat(d2)}$", "no-root", *noroot),
              w(m(sp.sqrt(q * ys)), "wrong-quantity", "Энэ нь хамгийн ойр цэгийн $x$ координат.", "That is the $x$-coordinate of a nearest point.")]
        mid = f"PA^2 = {q}y + (y - {h})^2 = (y - {rat(ys)})^2 + {rat(d2)}"
        fin = f"\\sqrt{{{rat(d2)}}} = {L(v)}"
        why = (f"$P(x,\\ y)$ параболын цэг бол ${mid}$. Парабол дээр $y \\ge 0$ тул $y = {rat(ys)}$ байж болно. Хамгийн бага зай ${fin}$.",
               f"For a point $P(x,\\ y)$ of the parabola ${mid}$. On the parabola $y \\ge 0$, so $y = {rat(ys)}$ is possible. The least distance is ${fin}$.")
    else:
        f2 = q * h - Q(q * q, 4)
        wr = [w(m(sp.sqrt(f2)), "domain", f"Квадрат функцийн хамгийн бага утгыг $y = {rat(ys)}$ үед авчээ. Парабол дээр $y$ сөрөг байж чадахгүй.", f"The least value of the quadratic was taken at $y = {rat(ys)}$. On the parabola $y$ cannot be negative."), w(f"${h*h}$", "no-root", *noroot), w(f"${rat(abs(Q(q, 4) - h))}$", "focus", "Энэ нь $A$ цэгээс параболын фокус хүртэлх зай.", "That is the distance from $A$ to the focus of the parabola.")]
        mid = f"PA^2 = {q}y + (y - {h})^2 = y^2 + {q-2*h}y + {h*h}"
        why = (f"$P(x,\\ y)$ параболын цэг бол ${mid}$. Парабол дээр $y \\ge 0$ тул хамгийн бага утга $y = 0$ үед ${h*h}$. Хамгийн ойр цэг нь орой, зай нь ${h}$.",
               f"For a point $P(x,\\ y)$ of the parabola ${mid}$. On the parabola $y \\ge 0$, so the least value is ${h*h}$, at $y = 0$. The nearest point is the vertex and the distance is ${h}$.")
    y0 = max(ys, Q(0))
    return P(f"Зурагт $x^2 = {q}y$ парабол ба $A{pt(0, h)}$ цэгийг өгчээ. $A$-аас парабол дээрх хамгийн ойр цэг хүртэлх зайг олоорой.", f"The figure shows the parabola $x^2 = {q}y$ and the point $A{pt(0, h)}$. Find the distance from $A$ to the nearest point of the parabola.",
             f"${L(v)}$", wr, why, ("Зайн квадратыг зөвхөн $y$-ээр бичээрэй. $y$ ямар утга авч чадахыг бас тооцно.", "Write the squared distance with $y$ only. Keep in mind which values $y$ can take."),
             [f"Eq({q}*{S(y0)} + ({S(y0)} - {h})**2, {S(d2)})"], fig=plane(x=G8, y=(-2, 8), paths=curve(lambda t: t * t / q, G8, (-2, 8)), points=[(0, h, "A")], xStep=2, yStep=2))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Урт тооцооноос өмнө тэгш хэм, зайн нөхцөл, хялбар тохиолдлыг хайгаарай.", "Look for symmetry, a distance rule or a simple case before any long calculation."),
         ("Конусын огтлолын чанаруудыг шинэ нөхцөлд өөрөө олж хэрэглэх.", "Discover and use properties of conic sections in new situations."),
         ("Цэг, шулуун хөдлөхөд юу өөрчлөгдөхгүй үлдэхийг ажиглаарай.", "When a point or a line moves, watch what stays the same."))


@X.kind("multi-step", 3, [((1, 2), (2, -1)), ((3, 4), (-4, -3)), ((1, 3), (-3, 1))])
def _(p, q):
    r2 = p[0] ** 2 + p[1] ** 2
    assert q[0] ** 2 + q[1] ** 2 == r2
    a, b = q[1] - p[1], p[0] - q[0]
    g = math.gcd(a, b) * (-1 if a < 0 else 1)
    a, b = a // g, b // g
    c = -(a * p[0] + b * p[1])
    assert a * q[0] + b * q[1] + c == 0
    e = poly((1, "x^2"), (1, "y^2"), (a, "kx"), (b, "ky"), (c, "k"), (-r2, ""))
    l0, l1 = poly((a, "x"), (b, "y"), (c, ""), eq=None), poly((a, "x"), (b, "y"), (c, ""))
    ps, qs = sorted([p, q])
    axes = sorted([(Q(-c, a), 0), (0, Q(-c, b))])
    return P(f"$k$ ямар ч утгатай байсан ${e}$ тойрог ижил хоёр цэгийг дайрна. Тэр хоёр цэгийг олоорой.", f"Whatever the value of $k$, the circle ${e}$ passes through the same two points. Find these two points.",
             pp(ps, qs), [w(pp(p), "one-of-two", "Нэг цэг дутуу байна. Шулуун тойргийг хоёр цэгт огтолно.", "One point is missing. The line cuts the circle at two points."),
                          w(pp((-ps[0], -ps[1]), (-qs[0], -qs[1])), "sign", "Тэмдгүүд эсрэг байна. Цэгүүдийг $k$-тэй хэсэгт орлуулж тэг гарахыг шалгаарай.", "The signs are the wrong way round. Put the points into the part with $k$ and check that it is zero."),
                          w(pp((ps[1], ps[0]), (qs[1], qs[0])), "swap-xy", "$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates are swapped.") if {(ps[1], ps[0]), (qs[1], qs[0])} != {(-ps[0], -ps[1]), (-qs[0], -qs[1])} else
                          w(pp(*axes), "line-only", f"Эдгээр нь ${l1}$ шулуун тэнхлэгүүдийг огтлох цэгүүд. Цэгүүд $x^2 + y^2 = {r2}$ тойрог дээр ч байх ёстой.", f"These are the points where the line ${l1}$ meets the axes. The points must also be on the circle $x^2 + y^2 = {r2}$.")],
             (f"$x^2 + y^2 - {r2} + k({l0}) = 0$. $k$-гээс үл хамаарахын тулд $x^2 + y^2 = {r2}$ ба ${l1}$ зэрэг биелнэ. Системийн шийд: {pp(ps, qs)}.",
              f"$x^2 + y^2 - {r2} + k({l0}) = 0$. To hold for every $k$, both $x^2 + y^2 = {r2}$ and ${l1}$ must be true. The system gives {pp(ps, qs)}."),
             ("$k$-тэй бүх гишүүнийг нэг хаалтад цуглуулаарай.", "Collect all the terms with $k$ in one bracket."),
             [f"Eq(({u})**2 + ({v})**2, {r2})" for u, v in (p, q)] + [f"Eq({a}*({u}) + ({b})*({v}) + ({c}), 0)" for u, v in (p, q)])


@X.kind("figure", 3, [("y^2 = 6x", 6, 0), ("x^2 = 10y", 10, 1), ("y^2 = -4x", -4, 2)])
def _(e, f, i):
    q = abs(f)
    pt_ = lambda v: f"${pt(0, v) if i == 1 else pt(v, 0)}$"
    m0 = 0.85
    rot = [lambda a, b: (a, b), lambda a, b: (b, a), lambda a, b: (-a, b)][i]
    al, be = rot(1 / m0 ** 2, 1 / m0), rot(m0 ** 2, -m0)
    assert abs(al[0] * be[0] + al[1] * be[1]) < 1e-9
    pts = {"O": (0, 0), "A": al, "B": be, "x1": rot(-0.3, 0), "x2": rot(1.9, 0), "y1": rot(0, -1.25), "y2": rot(0, 1.5)}
    for j in range(41):
        t = -1.2 + 2.55 * j / 40
        pts[f"c{j}"] = rot(t * t, t)
    fig = geo_fig(pts, [seg("x1", "x2", color="#c5cad3"), seg("y1", "y2", color="#c5cad3"), polygon(*[f"c{j}" for j in range(41)], *[f"c{j}" for j in range(39, 0, -1)], color="blue"), seg("O", "A"), seg("O", "B"), seg("A", "B"), ang("O", "A", "B", right=True)], show=("O", "A", "B"), height=190)
    ax, u = ("y", "x") if i == 1 else ("x", "y")
    l1, l2 = ("x = my", "y") if i == 1 else ("y = mx", "x")
    fm = ("-" if f < 0 else "") + F(q, "m")
    return P(f"$A$, $B$ нь ${e}$ парабол дээрх цэгүүд, $O$ нь орой, $\\angle AOB = 90^\\circ$. Зурагт нэг ийм $AB$ хөвчийг үзүүлэв. Ийм бүх хөвч ${ax}$ тэнхлэгийг нэг цэгт огтолно. Тэр цэгийн координатыг олоорой.",
             f"$A$ and $B$ are points of the parabola ${e}$, $O$ is its vertex and $\\angle AOB = 90^\\circ$. The figure shows one such chord $AB$. All such chords cross the ${ax}$-axis at the same point. Find the coordinates of that point.",
             pt_(f), [w(pt_(Q(f, 4)), "focus", "Энэ нь фокус. Фокусыг дайрсан хөвчийн хувьд $\\angle AOB$ тэгш өнцөг биш.", "That is the focus. For a chord through the focus the angle $AOB$ is not a right angle."),
                      w(pt_(Q(f, 2)), "half", "Энэ цэг оройд хоёр дахин ойр байна. $OA$ шулуун тэнхлэгтэй $45^\\circ$ өнцөг үүсгэх тохиолдлыг шалгаарай.", "This point is twice as close to the vertex. Test the case where $OA$ makes an angle of $45^\\circ$ with the axis."),
                      w(pt_(-f), "wrong-side", "Энэ цэг оройн нөгөө талд, параболын гадна байна.", "This point is on the other side of the vertex, outside the parabola.")],
             (f"$OA$ шулууныг ${l1}$ гэвэл $OB$ түүнд перпендикуляр. Параболтой огтлолцуулахад $A$ ба $B$-ийн ${u}$ координатууд ${fm}$ ба ${-f}m$ гарна. $AB$ шулуун ${ax}$ тэнхлэгийг ${ax} = {f}$ үед огтолно, энэ нь $m$-ээс хамаарахгүй.",
              f"If the line $OA$ is ${l1}$, then $OB$ is perpendicular to it. Meeting the parabola, the ${u}$-coordinates of $A$ and $B$ are ${fm}$ and ${-f}m$. The line $AB$ crosses the ${ax}$-axis at ${ax} = {f}$, whatever $m$ is."),
             ("Эхлээд хялбар тохиолдлыг үзээрэй: $OA$ тэнхлэгтэй $45^\\circ$ өнцөг үүсгэнэ.", "Try a simple case first: $OA$ makes an angle of $45^\\circ$ with the axis."),
             [f"Eq(simplify({f}/x**2 - ({f}/x)*({f}*x**2 - {f}/x**2)/(-({f})*x - {f}/x)), {f})", f"Eq(simplify(({f}/x**2)*({f}*x**2) + ({f}/x)*(-({f})*x)), 0)"], fig=fig)


@X.kind("reverse", 3, [(12,), (4,), (20,)])
def _(q):
    r = Q(q, 2)
    for rr, inside in ((float(r), True), (float(r) + 0.05, False)):
        assert all(t * t + (t * t / q - rr) ** 2 >= rr * rr - 1e-9 for t in [j / 200 for j in range(0, 4000)]) == inside
    return P(f"Аяганы босоо огтлол $x^2 = {q}y$ парабол. Нэгж нь $1$ см. Бөмбөлгийг аяганд хийхэд аяганы хамгийн доод цэгт, параболын оройд хүрчээ. Бөмбөлгийн радиус хамгийн ихдээ хэдэн сантиметр байх вэ?",
             f"The vertical cross-section of a bowl is the parabola $x^2 = {q}y$. One unit is $1$ cm. A ball placed in the bowl touches its lowest point, the vertex of the parabola. How many centimetres long can the radius of the ball be at most?",
             unit(r, CM), [w(unit(Q(q, 4), CM), "focus", "Төвийг фокуст тавьжээ. Үүнээс том бөмбөлөг ч оройд хүрч чадна.", "The centre was put at the focus. A larger ball can still reach the vertex."),
                           w(unit(q, CM), "double", "Ийм бөмбөлөг хажуу хананд тээглэж, оройд хүрэхгүй.", "Such a ball is stopped by the sides and does not reach the vertex."),
                           w(unit(Q(3 * q, 4), CM), "too-big", "Ийм бөмбөлөг ч хажуу хананд тээглэнэ. Төвөөс параболын цэгүүд хүртэлх зайг шалгаарай.", "Such a ball is stopped by the sides too. Check the distances from the centre to the points of the parabola.")],
             (f"Радиусыг $r$ гэвэл төв нь $C(0,\\ r)$. Параболын $P(x,\\ y)$ цэгийн хувьд $PC^2 = {q}y + (y - r)^2 = r^2 + y(y + {q} - 2r)$. $y > 0$ бүрд $PC \\ge r$ байхын тулд $2r \\le {q}$, өөрөөр хэлбэл $r \\le {rat(r)}$.",
              f"If the radius is $r$, the centre is $C(0,\\ r)$. For a point $P(x,\\ y)$ of the parabola $PC^2 = {q}y + (y - r)^2 = r^2 + y(y + {q} - 2r)$. For $PC \\ge r$ at every $y > 0$ we need $2r \\le {q}$, that is $r \\le {rat(r)}$."),
             ("Бөмбөлгийн төвөөс параболын цэг бүр хүртэлх зай радиусаас багагүй байх ёстой.", "The distance from the centre of the ball to every point of the parabola must be at least the radius."),
             [f"Eq({q} - 2*{S(r)}, 0)", f"Eq(expand({q}*y + (y-{S(r)})**2 - ({S(r)}**2 + y*(y+{q}-2*{S(r)}))), 0)"])


@X.kind("figure", 3, [(1, 4, 36, Q(1)), (2, 1, 18, Q(1, 2)), (1, -3, 6, Q(1))])
def _(A_, C_, N, k):
    """Chords of slope k in A x^2 + C y^2 = N; the midpoints lie on y = -A x/(C k)."""
    s, plus = -Q(A_) / (C_ * k), C_ > 0
    paths = ellipse(0, 0, math.sqrt(N / A_), math.sqrt(N / C_)) if plus else hyperbola(0, 0, math.sqrt(N / A_), math.sqrt(N / -C_), G8, G8)
    chords = []
    for b in ([-3, 1, 3] if plus else [-4, -3, 3, 4]):
        a2, a1, a0 = A_ + C_ * float(k) ** 2, 2 * C_ * float(k) * b, C_ * b * b - N
        D_ = a1 * a1 - 4 * a2 * a0
        assert D_ > 0
        P2 = [(round(t, 4), round(float(k) * t + b, 4)) for t in sorted((-a1 + e * math.sqrt(D_)) / (2 * a2) for e in (-1, 1))]
        assert abs((P2[0][1] + P2[1][1]) - float(s) * (P2[0][0] + P2[1][0])) < 1e-3
        if all(abs(c) <= 8 for q in P2 for c in q):
            chords.append(P2)
    assert len(chords) >= 2
    e = poly((A_, "x^2"), (C_, "y^2"), eq=N)
    nm = ("эллипсийн", "ellipse") if plus else ("гиперболын", "hyperbola")
    sn, c_ = "+" if plus else "-", abs(C_)
    d1 = f"{co(A_)}(x_1 - x_2)(x_1 + x_2) {sn} {co(c_)}(y_1 - y_2)(y_1 + y_2) = 0"
    d2 = f"{co(A_)}x {sn} {co(c_ * k)}y = 0"
    return P(f"Зурагт ${e}$ {nm[0]} {ln(k, 0)} шулуунтай параллель хэдэн хөвчийг үзүүлэв. Ийм бүх хөвчийн дундаж цэг нэг шулуун дээр оршино. Тэр шулууны тэгшитгэлийг $y = mx$ хэлбэрээр бичээрэй.",
             f"The figure shows some chords of the {nm[1]} ${e}$ parallel to the line {ln(k, 0)}. The midpoints of all such chords lie on one line. Write the equation of that line in the form $y = mx$.",
             ln(s, 0), [w(ln(-1 / k, 0), "perpendicular", "Хөвчүүдэд перпендикуляр шулууныг авчээ. Тойрогт ингэж болно, энд болохгүй.", "The line perpendicular to the chords was taken. That works for a circle, but not here."),
                        w(ln(1 / s, 0), "reciprocal", "Налалтыг урвуулжээ.", "The slope is turned upside down."),
                        w(ln(-s, 0), "sign", "Налалтын тэмдгийг алджээ.", "The sign of the slope is wrong.")],
             (f"Хөвчийн төгсгөлүүд $(x_1,\\ y_1)$, $(x_2,\\ y_2)$ бол тэгшитгэлүүдийг хасахад ${d1}$. Хөвчийн налалт ${rat(k)}$ тул дундаж цэгийн хувьд ${d2}$, эндээс {ln(s, 0)}.",
              f"If the ends of a chord are $(x_1,\\ y_1)$ and $(x_2,\\ y_2)$, subtracting the equations gives ${d1}$. The chord has slope ${rat(k)}$, so the midpoint satisfies ${d2}$, hence {ln(s, 0)}."),
             ("Хөвчийн хоёр төгсгөл тэгшитгэлийг хангана. Гарсан хоёр тэнцэтгэлийг хасаарай.", "Both ends of a chord satisfy the equation. Subtract the two equalities you get."),
             [f"Eq({A_} + ({C_})*{S(k)}*{S(s)}, 0)"], fig=plane(x=G8, y=G8, **two(paths, chords)))


@X.kind("figure", 3, [(1, 7, -1), (7, 17, -1), (7, 23, 1)])
def _(c, b, s):
    """The ellipse with foci (±c, 0) that touches y = s x + b: reflect F2 in the line."""
    r = (-b, c + b) if s > 0 else (b, b - c)
    assert Q(r[1], r[0] - c) == -s and Q(r[1], 2) == s * Q(r[0] + c, 2) + b  # the mirror image of (c, 0)
    d = dist((-c, 0), r)
    a2 = Q(d * d, 4)
    b2 = a2 - c * c
    assert d.is_Integer and a2 + b2 == b * b  # tangency: a^2 s^2 + b^2 = (intercept)^2
    g, st = ((-10, 10), 2) if b == 7 else ((-24, 24), 4)
    return P(f"Зурагт $F_1{pt(-c, 0)}$, $F_2{pt(c, 0)}$ цэгүүд ба {ln(s, b)} шулууныг өгчээ. $F_1$, $F_2$ фокустай эллипс энэ шулууныг шүргэнэ. Эллипсийн их тэнхлэгийн уртыг олоорой.",
             f"The figure shows the points $F_1{pt(-c, 0)}$, $F_2{pt(c, 0)}$ and the line {ln(s, b)}. An ellipse with foci $F_1$ and $F_2$ is tangent to this line. Find the length of its major axis.",
             f"${d}$", [w(f"${rat(Q(d, 2))}$", "half", "Энэ нь хагас тэнхлэг. Асуулт бүтэн тэнхлэгийн тухай.", "That is the half axis. The question asks for the whole axis."),
                        w(m(2 * sp.sqrt(b * b + c * c)), "y-axis", "Шүргэх цэгийг $y$ тэнхлэг дээр гэж үзжээ. Шулууны өөр цэг дээр зайн нийлбэр бага байна.", "The point of contact was taken on the $y$-axis. Another point of the line gives a smaller sum of distances."),
                        w(f"${2*b}$", "x-axis", "Шүргэх цэгийг $x$ тэнхлэг дээр гэж үзжээ. Шулууны өөр цэг дээр зайн нийлбэр бага байна.", "The point of contact was taken on the $x$-axis. Another point of the line gives a smaller sum of distances.")],
             (f"$P$ нь шулууны цэг болог. Шүргэх цэгээс бусад нь эллипсийн гадна тул шүргэх цэг дээр $PF_1 + PF_2$ хамгийн бага, $2a$-тай тэнцүү. $F_2$-ыг шулууны хувьд тэгш хэмээр хувиргавал $F'{pt(*r)}$. Хамгийн бага нийлбэр нь $F_1F' = {d}$.",
              f"Let $P$ be a point of the line. All of them except the point of contact are outside the ellipse, so $PF_1 + PF_2$ is least at the point of contact, where it equals $2a$. Reflecting $F_2$ in the line gives $F'{pt(*r)}$. The least sum is $F_1F' = {d}$."),
             ("Шулууны цэгүүдээс фокус хүртэлх хоёр зайн нийлбэр шүргэх цэг дээр хамгийн бага. Нэг фокусыг шулууны хувьд тэгш хэмээр хувиргаарай.", "Among the points of the line, the sum of the distances to the foci is least at the point of contact. Reflect one focus in the line."),
             [f"Eq(sqrt(({r[0]}+{c})**2 + ({r[1]})**2), {d})", f"Eq({S(a2)} + {S(b2)}, {b}**2)", f"Eq({S(a2)} - {S(b2)}, {c}**2)"],
             fig=plane(x=g, y=g, lines=[(s, b)], points=[(-c, 0, "F₁"), (c, 0, "F₂")], xStep=st, yStep=st))


PARTS = [A, B, C, D, Ep, Fp, Gp, H, X]
