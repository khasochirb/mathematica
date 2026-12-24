# -*- coding: utf-8 -*-
"""Grade 12 · Conic sections.

Skill: pass both ways between the distance story of a curve (one point, a point
and a line, a sum, a difference), its equation and its graph, for the circle,
the parabola, the ellipse and the hyperbola, also when the curve is shifted.
What goes wrong: the signs of the centre, r^2 read as r, 4p read as p, a full
axis taken for a half axis, c^2 = a^2 + b^2 used for the ellipse, the curve
that opens up and down treated as one that opens left and right, a coefficient
not multiplied through when a square is completed.
Can do it: find the hidden centre and foci of any equation without an xy term,
choose the curve from a story and get a number out of it, and use the focal
distances where coordinates would be long. Eccentricity is used for the ellipse
only, as in the lessons; no rotated axes and no parametric equations.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, R, S, ang, circle, curve, geo_fig, lin, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "conic-sections", "g12-cs"
TITLE = ("Конусын огтлол", "Conic Sections")
BLURB = ("Тойрог, парабол, эллипс, гиперболын тэгшитгэл, фокус, директрис, асимптот, шилжсэн муруйг таних, тодорхойлолтоор нь бодлого бодох.",
         "Equations of the circle, parabola, ellipse and hyperbola, foci, directrix and asymptotes, shifted curves, and problems solved from the definitions.")
MASTERY = {
    "skill": ("Тойрог, парабол, эллипс, гиперболын тодорхойлолт, тэгшитгэл, графикийг хооронд нь хөрвүүлж, фокус, төв, асимптотыг олно.",
              "Pass between the definition, the equation and the graph of a circle, parabola, ellipse or hyperbola, and find its centre, foci and asymptotes."),
    "mistakes": [
        ("Төвийн координатын тэмдгийг тэгшитгэлээс шууд хуулж бичих.", "Copying the signs of the centre straight from the equation."),
        ("$x^2 = 4py$ тэгшитгэлийн $4p$-г фокусын зай гэж авах.", "Taking $4p$ in $x^2 = 4py$ for the focal distance."),
        ("Тэнхлэгийн уртыг хагас тэнхлэгтэй андуурах.", "Taking the length of an axis for the half axis."),
        ("Эллипс ба гиперболын $c^2$-ын томьёог солих.", "Swapping the formulas for $c^2$ of the ellipse and the hyperbola."),
        ("Бүтэн квадрат ялгахдаа хаалтны өмнөх коэффициентийг мартах.", "Forgetting the coefficient before the bracket when completing the square."),
    ],
    "canDo": ("$xy$ гишүүнгүй хоёрдугаар зэргийн тэгшитгэлээс муруйг таньж, төв ба фокусыг нь олж, өгүүлбэрт тохирох муруйг тодорхойлолтоор нь сонгоно.",
              "Recognise the curve of a second-degree equation without an $xy$ term, find its centre and foci, and pick the curve that fits a story from its definition."),
}
WHY.update({
    "centre-sign": ("Төвийн тэмдгийг алджээ. $(x-h)^2$ дэх $h$ нь хаалтыг тэг болгодог тоо.", "The sign of the centre is wrong. In $(x-h)^2$ the number $h$ is the one that makes the bracket zero."),
    "r-not-squared": ("Тэгшитгэлийн баруун талд радиус биш, радиусын квадрат байна.", "The right-hand side is the square of the radius, not the radius."),
    "swap-xy": ("$x$ ба $y$ чиглэлийг сольжээ.", "The $x$ and $y$ directions are swapped."),
    "four-p": ("$p$-ийн оронд $4p$-г авчээ. Фокусын зайг олохдоо $4$-т хуваана.", "$4p$ was used in place of $p$. Divide it by $4$ to get the focal distance."),
    "wrong-side": ("Тэмдгийг алджээ. Парабол фокусын талд нээгдэж, директрис нөгөө талд нь байна.", "The sign is wrong. The parabola opens towards its focus and the directrix is on the other side."),
    "swap-ab": ("Хоёр хуваарийг сольжээ. $x^2$-ын доор $x$ тэнхлэгийн дагуух хагас тэнхлэгийн квадрат байна.", "The two denominators are swapped. Under $x^2$ stands the square of the half axis along the $x$-axis."),
    "not-squared": ("Хуваарьт хагас тэнхлэг биш, түүний квадрат байна.", "The denominators hold the squares of the half axes, not the half axes."),
    "full-axis": ("Тэнхлэгийн бүтэн уртыг авчээ. Тэгшитгэлд хагас тэнхлэг орно.", "The full length of the axis was used. The equation takes the half axis."),
    "law": ("$c^2$-ын томьёог сольжээ. Эллипст $c^2 = a^2 - b^2$, гиперболд $c^2 = a^2 + b^2$.", "The formulas for $c^2$ are mixed up. For an ellipse $c^2 = a^2 - b^2$, for a hyperbola $c^2 = a^2 + b^2$."),
    "wrong-axis": ("Фокусуудыг буруу тэнхлэг дээр тавьжээ.", "The foci are on the wrong axis."),
    "no-root": ("Энэ нь квадрат нь. Язгуур гаргах үлджээ.", "That is the square. The root still has to be taken."),
    "one-of-two": ("Хоёр хариутай. Нэгийг нь орхижээ.", "There are two answers. One is missing."),
    "sum-difference": ("Нийлбэр ба ялгаврыг сольжээ. Эллипст зайнуудын нийлбэр, гиперболд ялгавар нь тогтмол.", "The sum and the difference are mixed up: for an ellipse the sum of the distances is constant, for a hyperbola the difference is."),
    "half": ("Энэ нь хариуны хагас.", "That is half of the answer."),
    "double": ("Энэ нь хариунаас хоёр дахин их.", "That is twice the answer."),
    "flip": ("Тэнцэтгэл бишийн чиглэл эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "end-value": ("Хязгаарын утгыг тусад нь шалгаарай. Энэ нь тохирохгүй.", "Test the end value by itself. It does not work."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
})


# --- helpers ----------------------------------------------------------------
def L(v):
    """A sympy value in LaTeX."""
    return sp.latex(sp.nsimplify(v)).replace(" \\sqrt", "\\sqrt")


def m(v):
    return f"${L(v)}$"


def bx(h, x="x"):
    """The bracket squared: bx(3) -> (x - 3)^2, bx(0) -> x^2."""
    return f"({x} {sg(-Q(h))})^2" if h else f"{x}^2"


def ci(h, k, r2):
    """A circle in standard form."""
    return f"{bx(h)} + {bx(k, 'y')} = {rat(r2)}"


def over(t, d):
    return t if d == 1 else F(t, d)


def el(A, B, h=0, k=0, s="+", rhs="1"):
    """(x-h)^2/A s (y-k)^2/B = 1; A and B are the denominators."""
    return f"{over(bx(h), A)} {s} {over(bx(k, 'y'), B)} = {rhs}"


def ud(A, B):
    """A hyperbola that opens up and down: y^2/A - x^2/B = 1."""
    return f"{over('y^2', A)} - {over('x^2', B)} = 1"


def poly(*terms, eq="0"):
    """poly((1, 'x^2'), (4, 'y^2'), (-6, 'x'), (5, '')) -> x^2 + 4y^2 - 6x + 5 = 0."""
    out = ""
    for c, v in terms:
        c = Q(c)
        if c == 0:
            continue
        a = abs(c)
        body = v if a == 1 and v else rat(a) + v
        out += (("-" if c < 0 else "") + body) if not out else f" {'-' if c < 0 else '+'} {body}"
    return f"{out} = {eq}"


def gen(A, C, h, k, N):
    """A(x-h)^2 + C(y-k)^2 = N multiplied out."""
    return poly((A, "x^2"), (C, "y^2"), (-2 * A * h, "x"), (-2 * C * k, "y"), (A * h * h + C * k * k - N, ""))


def same(A, C, h, k, N):
    """The check that belongs to gen()."""
    return f"Eq(expand({A}*(x-({h}))**2 + ({C})*(y-({k}))**2 - ({N}) - (({A})*x**2 + ({C})*y**2 + ({-2*A*h})*x + ({-2*C*k})*y + ({A*h*h+C*k*k-N}))), 0)"


def pp(*ps):
    """A list of points, each in its own maths."""
    return ", ".join(f"${pt(*p)}$" for p in ps)


def ln(k, b):
    return f"$y = {lin(k, b)}$"


def ring(h, k, a, b, n=72):
    """The ellipse with half axes a and b as a path."""
    return [(round(h + a * math.cos(2 * math.pi * i / n), 4), round(k + b * math.sin(2 * math.pi * i / n), 4)) for i in range(n + 1)]


def hyp(a, b, lim, up=False):
    """Both branches of x^2/a^2 - y^2/b^2 = 1 inside a square grid of half-side lim; up: y^2/a^2 - x^2/b^2 = 1."""
    t = min(math.acosh(lim / a), math.asinh(lim / b))
    one = [(a * math.cosh(t * i / 30), b * math.sinh(t * i / 30)) for i in range(-30, 31)]
    out = [one, [(-x, y) for x, y in one]]
    return [[(round(y, 4), round(x, 4)) if up else (round(x, 4), round(y, 4)) for x, y in p] for p in out]


def oval(a, b, half=False, n=48):
    """An ellipse for geo_fig: its hidden points and the shape itself."""
    top = n // 2 if half else n
    p = {f"e{i}": (a * math.cos(2 * math.pi * i / n), b * math.sin(2 * math.pi * i / n)) for i in range(top + (1 if half else 0))}
    return p, polygon(*p)


CM, MT = ("см", "cm"), ("м", "m")


def un(v, u):
    t = v if isinstance(v, str) else L(v)
    return f"${t}$ {u[0]}", f"${t}$ {u[1]}"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тойргийн тэгшитгэл", "The equation of a circle"),
         ("Стандарт хэлбэр нь $(x-h)^2 + (y-k)^2 = r^2$. Тооны машин хэрэггүй.", "Standard form is $(x-h)^2 + (y-k)^2 = r^2$. No calculator is needed."),
         ("Төв ба радиусаас тэгшитгэл бичих, тэгшитгэлээс төв ба радиусыг унших.", "Write a circle from its centre and radius, and read them back from the equation."),
         ("Төв $(h,\\ k)$, баруун тал нь $r^2$.", "The centre is $(h,\\ k)$ and the right-hand side is $r^2$."))


@A.kind("figure", 1, [(2, -1, 3), (-3, 1, 2), (-1, -2, 4)])
def _(h, k, r):
    assert abs(h) + r <= 6 and abs(k) + r <= 6
    return P("Зурагт өгсөн тойргийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй. Төвийг тэмдэглэв.", "Write the equation of the circle in standard form. Its centre is marked.",
             f"${ci(h, k, r*r)}$", [(f"${ci(-h, -k, r*r)}$", "centre-sign"), (f"${ci(h, k, r)}$", "r-not-squared"), (f"${ci(k, h, r*r)}$", "swap-xy"), (f"${ci(h, k, 4*r*r)}$", "full-axis", ("Диаметрийг квадрат зэрэгт дэвшүүлжээ. Радиус хэрэгтэй.", "The diameter was squared. The radius is needed."))],
             (f"Төв ${pt(h, k)}$, радиус ${r}$, $r^2 = {r*r}$.", f"The centre is ${pt(h, k)}$ and the radius is ${r}$, so $r^2 = {r*r}$."),
             ("Төвөөс тойрог хүртэлх нүднүүдийг тоолоорой.", "Count the squares from the centre to the circle."), [f"Eq(({h}+{r}-({h}))**2, {r*r})", f"Eq({r}**2, {r*r})"],
             fig=plane(paths=[ring(h, k, r, r)], points=[(h, k)]))


@A.kind("find-the-mistake", 1, [(-4, 1, 3), (2, -5, 6), (-7, -3, 2)])
def _(h, k, r):
    e = ci(h, k, r * r)
    a = lambda x, y, q: f"${pt(x, y)},\\ r = {q}$"
    return P(f"Энхжин ${e}$ тойргийн төвийг ${pt(-h, -k)}$, радиусыг ${r*r}$ гэж уншжээ. Хоёуланг нь засаж, төвийн координат ба $r$-ийг бичээрэй.",
             f"Enkhjin read the centre of ${e}$ as ${pt(-h, -k)}$ and its radius as ${r*r}$. Correct both: write the coordinates of the centre and $r$.",
             a(h, k, r), [(a(h, k, r * r), "r-not-squared"), (a(-h, -k, r), "centre-sign"), (a(k, h, r), "swap-xy"), (a(-h, -k, r * r), "centre-sign", ("Энэ нь Энхжиний хариулт. Төв ч, радиус ч буруу.", "That is what Enkhjin wrote. Both the centre and the radius are wrong."))],
             (f"Хаалтууд $x = {h}$, $y = {k}$ үед тэг болно. $r = \\sqrt{{{r*r}}} = {r}$.", f"The brackets are zero at $x = {h}$ and $y = {k}$. $r = \\sqrt{{{r*r}}} = {r}$."),
             ("Хаалт бүр ямар утганд тэг болох вэ?", "What value makes each bracket zero?"), [f"Eq(sqrt({r*r}), {r})", f"Eq({h} + ({-h}), 0)"])


@A.kind("reverse", 2, [(-2, 1, 6, 7), (1, -3, -5, 5), (-7, 0, 3, 4)])
def _(a, b, c, d):
    h, k, D = (a + c) // 2, (b + d) // 2, (a - c) ** 2 + (b - d) ** 2
    r2 = Q(D, 4)
    assert r2.q == 1 and (a + c) % 2 == 0 and (b + d) % 2 == 0
    return P(f"$A{pt(a, b)}$ ба $B{pt(c, d)}$ цэгүүд тойргийн нэг диаметрийн төгсгөлүүд. Тойргийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"$A{pt(a, b)}$ and $B{pt(c, d)}$ are the ends of a diameter of a circle. Write the equation of the circle in standard form.",
             f"${ci(h, k, r2)}$", [(f"${ci(h, k, D)}$", "full-axis", ("$AB$ нь диаметр. Радиус түүний хагас.", "$AB$ is the diameter. The radius is half of it.")), (f"${ci(h, k, Q(D, 2))}$", "half", ("$AB^2$-ыг $2$-т хуваажээ. Радиус хоёр дахин бага бол квадрат нь дөрөв дахин бага.", "$AB^2$ was divided by $2$. When the radius is half as long, its square is four times as small.")), (f"${ci(-h, -k, r2)}$", "centre-sign"), (f"${ci(a, b, r2)}$", "arith", ("$A$ цэг төв биш, тойрог дээрх цэг.", "$A$ is a point of the circle, not its centre."))],
             (f"Төв нь дундаж цэг ${pt(h, k)}$. $AB^2 = {D}$, $r^2 = \\frac{{{D}}}{{4}} = {r2}$.", f"The centre is the midpoint ${pt(h, k)}$. $AB^2 = {D}$, so $r^2 = \\frac{{{D}}}{{4}} = {r2}$."),
             ("Диаметрийн дундаж цэг юу болох вэ?", "What is the midpoint of a diameter?"), [f"Eq(({a}-({h}))**2 + ({b}-({k}))**2, {r2})", f"Eq(({c}-({h}))**2 + ({d}-({k}))**2, {r2})"])


@A.kind("reverse", 2, [(2, -1, 25, 3), (-3, 2, 100, -4), (-1, -5, 20, -1)])
def _(h, k, r2, y):
    s = r2 - (y - k) ** 2
    q = math.isqrt(s)
    assert q * q == s and q
    two = lambda a, b: f"$k = {min(a, b)},\\ k = {max(a, b)}$"
    return P(f"$(k,\\ {y})$ цэг ${ci(h, k, r2)}$ тойрог дээр оршино. $k$-гийн бүх утгыг олоорой.", f"The point $(k,\\ {y})$ lies on the circle ${ci(h, k, r2)}$. Find every value of $k$.",
             two(h - q, h + q), [(f"$k = {h+q}$", "one-of-two"), (two(-h - q, -h + q), "centre-sign"), (two(-q, q), "arith", ("Энэ нь хаалтны доторх илэрхийллийн утга. $k$-г гаргах үлджээ.", "Those are the values of the bracket. $k$ still has to be found.")), (two(h - s, h + s), "no-root", ("Квадрат язгуур гаргаагүй байна.", "The square root was not taken."))],
             (f"${bx(h, 'k')} = {r2} - {(y-k)**2} = {s}$, хаалт нь ${q}$ эсвэл ${-q}$ байна.", f"${bx(h, 'k')} = {r2} - {(y-k)**2} = {s}$, so the bracket is ${q}$ or ${-q}$."),
             ("Цэгийн координатыг тэгшитгэлд орлуулаарай.", "Put the coordinates of the point into the equation."), [f"Eq(({h+q}-({h}))**2 + ({y}-({k}))**2, {r2})", f"Eq(({h-q}-({h}))**2 + ({y}-({k}))**2, {r2})"])


@A.kind("multi-step", 2, [(1, -2, 3, 7, 6), (-3, 1, 4, 9, 6), (2, 5, 13, 5, 1)])
def _(h, k, r, x, y):
    d = sp.sqrt((x - h) ** 2 + (y - k) ** 2)
    assert d.is_Integer and d != r
    d = int(d)
    v = abs(d - r)
    return P(f"$P{pt(x, y)}$ цэгээс ${ci(h, k, r*r)}$ тойрог дээрх хамгийн ойр цэг хүртэлх зайг олоорой.", f"Find the distance from $P{pt(x, y)}$ to the nearest point of the circle ${ci(h, k, r*r)}$.",
             f"${v}$", [(f"${d}$", "arith", ("Энэ нь төв хүртэлх зай. Асуулт тойрог хүртэлх зайн тухай.", "That is the distance to the centre. The question is about the circle itself.")), (f"${d+r}$", "arith", ("Энэ нь тойргийн хамгийн хол цэг хүртэлх зай.", "That is the distance to the farthest point of the circle.")), (f"${abs(d-r*r)}$", "r-not-squared")],
             (f"Төв хүртэлх зай ${d}$, радиус ${r}$. Хамгийн ойр цэг $P$ ба төвийг дайрсан шулуун дээр байна: ${max(d, r)} - {min(d, r)} = {v}$.", f"The distance to the centre is ${d}$ and the radius is ${r}$. The nearest point is on the line through $P$ and the centre: ${max(d, r)} - {min(d, r)} = {v}$."),
             ("Эхлээд $P$ цэгээс төв хүртэлх зайг олоорой.", "First find the distance from $P$ to the centre."), [f"Eq(Abs(sqrt(({x}-({h}))**2 + ({y}-({k}))**2) - {r}), {v})"])


@A.kind("open", 3, [(25,), (10,), (65,)])
def _(n):
    w = [(x, y) for x in range(-9, 10) for y in range(-9, 10) if x * x + y * y == n]
    v, q, up = len(w), sum(x > 0 and y > 0 for x, y in w), sum(y > 0 for x, y in w)
    base = sorted({tuple(sorted((abs(x), abs(y)))) for x, y in w})
    sums = ", ".join(f"${n} = {a}^2 + {b}^2$" for a, b in base)
    return P(f"$x^2 + y^2 = {n}$ тойрог дээр хоёр координат нь хоёулаа бүхэл тоо байх хэдэн цэг байна вэ?", f"How many points of the circle $x^2 + y^2 = {n}$ have two integer coordinates?",
             f"${v}$", [(f"${q}$", "one-of-two", ("Зөвхөн хоёр координат нь эерэг цэгүүдийг тоолжээ.", "Only the points with two positive coordinates were counted.")), (f"${up}$", "one-of-two", ("Зөвхөн $y$ нь эерэг цэгүүдийг тоолжээ.", "Only the points with positive $y$ were counted.")), (f"${2*v}$", "double", ("Цэг бүрийг хоёр удаа тоолжээ.", "Every point was counted twice."))],
             (f"{sums}. Дарааллыг нь сольж, тэмдгийг нь өөрчилбөл нийт ${v}$ цэг гарна.", f"{sums}. Swapping the two numbers and changing signs gives ${v}$ points in all."),
             (f"${n}$ тоог хоёр бүхэл тооны квадратын нийлбэр болгоорой.", f"Write ${n}$ as a sum of two squares of integers."), [f"Eq({v}, {len(w)})", *[f"Eq({a}**2 + {b}**2, {n})" for a, b in base]])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Нуугдсан төв, шүргэгч, хөвч", "Hidden centres, tangents and chords"),
         ("Бүтэн квадрат ялгаж төв ба радиусыг олоод, дараа нь асуултад хариулна.", "Complete the squares to find the centre and radius, then answer the question."),
         ("Хаалтыг нээсэн тойргийн тэгшитгэлээс төв ба радиусыг сэргээх, шулуун ба тойргийн байршлыг судлах.", "Recover the centre and radius from an expanded equation and work with lines and circles."),
         ("$x^2 - 2hx$ дээр $h^2$-ыг, $y^2 - 2ky$ дээр $k^2$-ыг нэмэхдээ хоёр талд нэмнэ.", "Add $h^2$ to $x^2 - 2hx$ and $k^2$ to $y^2 - 2ky$, on both sides."))


@B.kind("direct", 1, [(-4, 1, 20), (5, -3, 16), (2, 6, 9)])
def _(h, k, r2):
    f = h * h + k * k - r2
    return P(f"${gen(1, 1, h, k, r2)}$ тойргийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"Write the circle ${gen(1, 1, h, k, r2)}$ in standard form.",
             f"${ci(h, k, r2)}$", [(f"${ci(-h, -k, r2)}$", "centre-sign"), (f"${ci(h, k, -f)}$", "arith", ("Зүүн талд нэмсэн квадратуудыг баруун талд нэмээгүй байна.", "The squares added on the left were not added on the right.")), (f"${ci(2*h, 2*k, r2)}$", "double", ("$x$ ба $y$-ийн коэффициентийг хагаслаагүй байна.", "The coefficients of $x$ and $y$ were not halved."))],
             (f"Хоёр талд ${h*h} + {k*k}$ нэмбэл ${ci(h, k, r2)}$.", f"Add ${h*h} + {k*k}$ to both sides: ${ci(h, k, r2)}$."),
             ("$x$-ийн коэффициентийн хагасыг квадрат зэрэгт дэвшүүлж нэмнэ. $y$-ийн хувьд мөн адил.", "Halve the coefficient of $x$, square it and add it. Do the same for $y$."), [same(1, 1, h, k, r2)])


@B.kind("multi-step", 2, [(2, 3, -1, 5), (3, -2, 1, 3), (2, 1, -4, 6)])
def _(c, h, k, r):
    f = h * h + k * k - r * r
    raw = (c * h) ** 2 + (c * k) ** 2 - c * f
    return P(f"${gen(c, c, h, k, c*r*r)}$ тойргийн радиусыг олоорой.", f"Find the radius of the circle ${gen(c, c, h, k, c*r*r)}$.",
             f"${r}$", [(f"${r*r}$", "no-root", ("Энэ нь $r^2$. Язгуур гаргах үлджээ.", "That is $r^2$. The root still has to be taken.")), (m(sp.sqrt(raw)), "arith", (f"Бүтэн квадрат ялгахаас өмнө тэгшитгэлийн хоёр талыг ${c}$ тоонд хуваах ёстой.", f"Divide the equation by ${c}$ before completing the squares.")), (m(sp.sqrt(-f)), "arith", ("Зүүн талд нэмсэн квадратуудыг баруун талд нэмээгүй байна.", "The squares added on the left were not added on the right."))],
             (f"Хоёр талыг ${c}$ тоонд хуваавал ${gen(1, 1, h, k, r*r)}$. Эндээс ${ci(h, k, r*r)}$, $r = {r}$.", f"Dividing by ${c}$ gives ${gen(1, 1, h, k, r*r)}$. Hence ${ci(h, k, r*r)}$ and $r = {r}$."),
             ("Эхлээд $x^2$ ба $y^2$-ын коэффициентийг $1$ болгоорой.", "First make the coefficients of $x^2$ and $y^2$ equal to $1$."), [same(c, c, h, k, c * r * r), f"Eq(sqrt({r*r}), {r})"])


@B.kind("reverse", 2, [(2, -3, 4), (-5, 1, 3), (1, 4, 6)])
def _(h, k, r):
    s = h * h + k * k
    v = s - r * r
    e = f"x^2 + y^2 {sg(-2*h)}x {sg(-2*k)}y + c = 0".replace(" 1x", " x")
    return P(f"${e}$ тойргийн радиус ${r}$. $c$-г олоорой.", f"The circle ${e}$ has radius ${r}$. Find $c$.",
             f"${v}$", [(f"${s+r*r}$", "arith", ("$r^2$-ыг нэмжээ. $r^2 = h^2 + k^2 - c$ гэдгээс $c$-г гаргана.", "$r^2$ was added. Solve $r^2 = h^2 + k^2 - c$ for $c$.")), (f"${s-r}$", "r-not-squared"), (f"${-v}$", "arith", ("$c$-г нөгөө талд гаргахад тэмдэг нь өөрчлөгдөнө.", "The sign of $c$ changes when it is moved to the other side.")), (f"${4*s-r*r}$", "double", ("Коэффициентүүдийг хагаслахгүйгээр квадрат зэрэгт дэвшүүлжээ.", "The coefficients were squared without being halved first."))],
             (f"$r^2 = {h*h} + {k*k} - c$, ${r*r} = {s} - c$, $c = {v}$.",) * 2,
             ("Бүтэн квадрат ялгаад баруун талд юу үлдэхийг $c$-ээр илэрхийлээрэй.", "Complete the squares and write the right-hand side in terms of $c$."), [f"Eq(({h})**2 + ({k})**2 - ({v}), {r}**2)"])


@B.kind("explain", 2, [(3, -1), (-2, 4), (5, -3)])
def _(h, k):
    s = h * h + k * k
    e = f"x^2 + y^2 {sg(-2*h)}x {sg(-2*k)}y + k = 0"
    return P(f"$k$-гийн ямар утгуудад ${e}$ тэгшитгэл тойрог өгөх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.", f"For what values of $k$ is ${e}$ the equation of a circle? Write the answer as an inequality.",
             f"$k < {s}$", [(f"$k > {s}$", "flip"), (f"$k \\le {s}$", "end-value", (f"$k = {s}$ үед тэгшитгэл тойрог биш, ганц цэг өгнө.", f"For $k = {s}$ the equation gives a single point, not a circle.")), (f"$k < {4*s}$", "double", ("Коэффициентүүдийг хагаслахгүйгээр квадрат зэрэгт дэвшүүлжээ.", "The coefficients were squared without being halved first."))],
             (f"${bx(h)} + {bx(k, 'y')} = {s} - k$. Баруун тал нь $r^2$ тул эерэг байх ёстой.", f"${bx(h)} + {bx(k, 'y')} = {s} - k$. The right-hand side is $r^2$, so it must be positive."),
             ("Бүтэн квадрат ялгаад баруун талын тэмдгийг бодоорой.", "Complete the squares and think about the sign of the right-hand side."), [f"Eq(({h})**2 + ({k})**2, {s})", f"{s} - ({s-1}) > 0"])


@B.kind("recall", 3, [(1, 2, 4, 6), (-2, 1, 2, -1), (3, -1, 1, 3)])
def _(h, k, x, y):
    r2 = (x - h) ** 2 + (y - k) ** 2
    g = Q(y - k, x - h)
    t = -1 / g
    thr = lambda s: ln(s, y - s * x)
    return P(f"${ci(h, k, r2)}$ тойрогт ${pt(x, y)}$ цэгт нь татсан шүргэгчийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"Write the equation of the tangent to the circle ${ci(h, k, r2)}$ at the point ${pt(x, y)}$ in the form $y = mx + b$.",
             thr(t), [(thr(g), "arith", ("Энэ нь радиусыг агуулсан шулуун. Шүргэгч түүнд перпендикуляр.", "That is the line of the radius. The tangent is perpendicular to it.")), (thr(-g), "arith", ("Налалтын зөвхөн тэмдгийг сольжээ. Урвуу тоог нь бас авна.", "Only the sign of the slope was changed. The reciprocal is needed too.")), (thr(1 / g), "arith", ("Налалтын урвуу тоог авсан ч тэмдгийг нь солиогүй байна.", "The reciprocal of the slope was taken, but its sign was not changed."))],
             (f"Радиусын налалт ${rat(g)}$, шүргэгчийн налалт ${rat(t)}$. Шүргэгч ${pt(x, y)}$ цэгийг дайрна.", f"The radius has slope ${rat(g)}$, so the tangent has slope ${rat(t)}$. It passes through ${pt(x, y)}$."),
             ("Шүргэгч нь шүргэлтийн цэгт татсан радиуст перпендикуляр.", "The tangent is perpendicular to the radius drawn to the point of contact."), [f"Eq({S(g)}*{S(t)}, -1)", f"Eq({S(t)}*({x}) + {S(y - t*x)}, {y})"])


@B.kind("multi-step", 3, [(2, 1, 5, "y", 4), (-1, 3, 13, "x", 4), (4, -2, 10, "y", 6)])
def _(h, k, r, ax, c):
    d = abs(c - (k if ax == "y" else h))
    q = math.isqrt(r * r - d * d)
    assert q * q == r * r - d * d and d
    return P(f"${ax} = {c}$ шулуун ${gen(1, 1, h, k, r*r)}$ тойргийг огтолно. Шулуун дээр үүсэх хөвчийн уртыг олоорой.", f"The line ${ax} = {c}$ cuts the circle ${gen(1, 1, h, k, r*r)}$. Find the length of the chord it makes.",
             f"${2*q}$", [(f"${q}$", "half", ("Энэ нь хөвчийн хагас.", "That is half of the chord.")), (f"${2*r}$", "arith", ("Энэ нь диаметр. Шулуун төвийг дайрахгүй.", "That is the diameter. The line does not pass through the centre.")), (f"${d}$", "arith", ("Энэ нь төвөөс хөвч хүртэлх зай.", "That is the distance from the centre to the chord."))],
             (f"Төв ${pt(h, k)}$, $r = {r}$. Төвөөс шулуун хүртэл ${d}$, хөвчийн хагас $\\sqrt{{{r*r} - {d*d}}} = {q}$, хөвч ${2*q}$.", f"The centre is ${pt(h, k)}$ and $r = {r}$. The line is ${d}$ from the centre, half the chord is $\\sqrt{{{r*r} - {d*d}}} = {q}$ and the chord is ${2*q}$."),
             ("Төвөөс хөвч рүү перпендикуляр буулгаж, Пифагорын теоремыг хэрэглээрэй.", "Drop a perpendicular from the centre to the chord and use the theorem of Pythagoras."), [same(1, 1, h, k, r * r), f"Eq(2*sqrt({r}**2 - {d}**2), {2*q})"])


@B.kind("compare", 3, [(3, 4, 2, 3), (6, -8, 7, 5), (-5, 12, 4, 6)])
def _(h, k, r1, r2):
    d = math.isqrt(h * h + k * k)
    assert d * d == h * h + k * k and d > abs(r1 - r2)
    v = 1 if d == r1 + r2 else 2 if d < r1 + r2 else 0
    s = "=" if v == 1 else "<" if v == 2 else ">"
    fb = ("Төвүүдийн хоорондох зайг радиусуудын нийлбэр ба ялгавартай жишээрэй.", "Compare the distance between the centres with the sum and the difference of the radii.")
    return P(f"$x^2 + y^2 = {r1*r1}$ ба ${gen(1, 1, h, k, r2*r2)}$ тойргууд хэдэн ерөнхий цэгтэй вэ?", f"How many points do the circles $x^2 + y^2 = {r1*r1}$ and ${gen(1, 1, h, k, r2*r2)}$ have in common?",
             f"${v}$", [(f"${i}$", "arith", fb) for i in (0, 1, 2) if i != v] + [("$3$", "arith", ("Хоёр өөр тойрог хоёроос олон ерөнхий цэгтэй байж чадахгүй.", "Two different circles cannot share more than two points."))],
             (f"Төвүүдийн хоорондох зай ${d}$, радиусууд ${r1}$ ба ${r2}$: ${d} {s} {r1} + {r2}$.", f"The centres are ${d}$ apart and the radii are ${r1}$ and ${r2}$: ${d} {s} {r1} + {r2}$."),
             ("Хоёр төвийн хоорондох зайг олоорой.", "Find the distance between the two centres."), [f"Eq(sqrt(({h})**2 + ({k})**2), {d})", same(1, 1, h, k, r2 * r2), f"Eq({d}, {r1+r2})" if v == 1 else f"{d} {s} {r1+r2}", f"{d} > {abs(r1-r2)}"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Парабол: фокус ба директрис", "Parabolas: focus and directrix"),
         ("Парабол дээрх цэг бүр фокус ба директрисээс тэнцүү зайтай.", "Every point of a parabola is equally far from the focus and the directrix."),
         ("$x^2 = 4py$ хэлбэрээс фокус ба директрисийг олох, тэдгээрээр нь параболыг бичих.", "Find the focus and directrix from $x^2 = 4py$, and write a parabola from them."),
         ("$x^2 = 4py$: фокус $(0,\\ p)$, директрис $y = -p$. $x$ ба $y$-ийн үүргийг солибол $y^2 = 4px$.", "$x^2 = 4py$ has focus $(0,\\ p)$ and directrix $y = -p$. Swap the roles of $x$ and $y$ for $y^2 = 4px$."))


@C.kind("figure", 1, [(4, 4), (4, -2), (2, 2)])
def _(x, y):
    p = Q(x * x, 4 * y)
    lo, hi = ((-1, 7) if y > 0 else (-7, 1))
    return P(f"Зурагт орой нь координатын эх дээр байрлах параболыг өгчээ. Фокусынх нь координатыг олоорой.", "The vertex of the parabola in the graph is at the origin. Find the coordinates of its focus.",
             f"${pt(0, p)}$", [(f"${pt(0, 4*p)}$", "four-p"), (f"${pt(p, 0)}$", "swap-xy", ("Фокус параболын тэгш хэмийн тэнхлэг дээр, энд $y$ тэнхлэг дээр байна.", "The focus is on the axis of symmetry, which is the $y$-axis here.")), (f"${pt(0, -p)}$", "wrong-side"), (f"${pt(0, 2*p)}$", "double", ("Энэ нь фокусаас директрис хүртэлх зай. Фокус оройгоос түүний хагаст байна.", "That is the distance from the focus to the directrix. The focus is half as far from the vertex."))],
             (f"Парабол ${pt(x, y)}$ цэгийг дайрна: ${x*x} = 4p \\cdot {rat(y) if y > 0 else '('+rat(y)+')'}$, $p = {rat(p)}$.", f"The parabola passes through ${pt(x, y)}$: ${x*x} = 4p \\cdot {rat(y) if y > 0 else '('+rat(y)+')'}$, so $p = {rat(p)}$."),
             ("Тэмдэглэсэн цэгийн координатыг $x^2 = 4py$-д орлуулаарай.", "Put the marked point into $x^2 = 4py$."), [f"Eq({x}**2, 4*{S(p)}*({y}))"],
             fig=plane(x=(-6, 6), y=(lo, hi), paths=curve(lambda t: t * t / (4 * float(p)), (-6, 6), (lo, hi)), points=[(x, y)]))


@C.kind("direct", 1, [("y", -3), ("x", 2), ("x", -5)])
def _(ax, p):
    ot = "x" if ax == "y" else "y"
    f = pt(0, p) if ax == "y" else pt(p, 0)
    e = lambda u, v, c: f"${u}^2 = {rat(c)}{v}$"
    return P(f"Фокус нь ${f}$, директрис нь ${ax} = {-p}$ байх параболын тэгшитгэлийг $x^2 = 4py$ эсвэл $y^2 = 4px$ хэлбэрээр бичээрэй.", f"A parabola has focus ${f}$ and directrix ${ax} = {-p}$. Write its equation in the form $x^2 = 4py$ or $y^2 = 4px$.",
             e(ot, ax, 4 * p), [(e(ax, ot, 4 * p), "swap-xy", (f"Энэ параболын фокус ${ot}$ тэнхлэг дээр байна.", f"The focus of that parabola is on the ${ot}$-axis.")), (e(ot, ax, -4 * p), "wrong-side"), (e(ot, ax, p), "four-p", ("Коэффициент нь $p$ биш, $4p$.", "The coefficient is $4p$, not $p$.")), (e(ot, ax, 2 * p), "half", ("Коэффициент нь $2p$ биш, $4p$.", "The coefficient is $4p$, not $2p$."))],
             (f"Фокус ${ax}$ тэнхлэг дээр, $p = {p}$. Иймд $4p = {4*p}$.", f"The focus is on the ${ax}$-axis and $p = {p}$, so $4p = {4*p}$."),
             ("Фокус аль тэнхлэг дээр байна вэ? Парабол тэр тэнхлэгийн дагуу нээгдэнэ.", "On what axis is the focus? The parabola opens along that axis."), [f"Eq(expand(x**2 + (y-({p}))**2 - (y+({p}))**2 - (x**2 - ({4*p})*y)), 0)"])


@C.kind("direct", 2, [(2, 1), (1, 6), (-1, 12)])
def _(u, v):
    a = Q(u, v)
    p = 1 / (4 * a)
    fn = f"{rat(a)}x^2"
    e = lambda t: f"$y = {rat(t)}$"
    return P(f"$y = {fn}$ параболын директрисийн тэгшитгэлийг бичээрэй.", f"Write the equation of the directrix of the parabola $y = {fn}$.",
             e(-p), [(e(p), "wrong-side", ("Фокус энэ шулуун дээр байна. Директрис оройн нөгөө талд.", "The focus is on that line. The directrix is on the other side of the vertex.")), (e(-4 * p), "four-p"), (e(-a / 4), "arith", ("$p$-г $\\frac{a}{4}$ гэж авчээ. $p = \\frac{1}{4a}$.", "$p$ was taken as $\\frac{a}{4}$. In fact $p = \\frac{1}{4a}$.")), (e(-a), "arith", ("Энэ нь $x^2$-ын коэффициентийн эсрэг тоо. Фокусын зайг $p = \\frac{1}{4a}$ гэж олно.", "That is the coefficient of $x^2$ with its sign changed. The focal distance is $p = \\frac{1}{4a}$."))],
             (f"$x^2 = {rat(1/a)}y$, $4p = {rat(1/a)}$, $p = {rat(p)}$. Директрис $y = -p$.", f"$x^2 = {rat(1/a)}y$, so $4p = {rat(1/a)}$ and $p = {rat(p)}$. The directrix is $y = -p$."),
             ("Тэгшитгэлийг $x^2 = 4py$ хэлбэрт оруулаарай.", "Rewrite the equation as $x^2 = 4py$."), [f"Eq(4*{S(p)}*{S(a)}, 1)"])


@C.kind("compare", 2, [("y", 2, ((8, 8), (6, 10), (-4, 2), (3, 4))), ("y", -1, ((4, 4), (2, -1), (-3, -3), (-4, -4))), ("x", 3, ((3, 6), (6, 3), (0, 3), (12, -12)))])
def _(ax, p, T):
    fx = (0, p) if ax == "y" else (p, 0)
    dF = {n: sp.sqrt((x - fx[0]) ** 2 + (y - fx[1]) ** 2) for n, (x, y) in zip("ABCD", T)}
    dd = {n: abs((y if ax == "y" else x) + p) for n, (x, y) in zip("ABCD", T)}
    on = [n for n in "ABCD" if dF[n] == dd[n]]
    assert len(on) == 2
    off = [n for n in "ABCD" if n not in on]
    say = lambda *w: ", ".join(f"${n}$" for n in sorted(w))
    fb = lambda n: (f"${n}$ цэгээс фокус хүртэл ${L(dF[n])}$, директрис хүртэл ${dd[n]}$. Эдгээр тэнцүү биш.", f"From ${n}$ it is ${L(dF[n])}$ to the focus and ${dd[n]}$ to the directrix. These are not equal.")
    how = [f"{n}: {L(dF[n])} = {dd[n]}" for n in on]
    return P(f"Параболын фокус ${pt(*fx)}$, директрис ${ax} = {-p}$. Хүснэгтийн цэгүүдээс парабол дээр орших бүх цэгийн үсгийг бичээрэй." + table(["Цэг", *(f"${n}$" for n in "ABCD")], [["Координат", *(f"${pt(*q)}$" for q in T)]]),
             f"A parabola has focus ${pt(*fx)}$ and directrix ${ax} = {-p}$. Write the letters of all the points in the table that lie on it." + table(["Point", *(f"${n}$" for n in "ABCD")], [["Coordinates", *(f"${pt(*q)}$" for q in T)]]),
             say(*on), [(say(on[0], off[0]), "arith", fb(off[0])), (say(on[1], off[1]), "arith", fb(off[1])), (say(*off), "arith", fb(off[0])), (say(on[0]), "one-of-two", ("Өөр нэг цэг бас парабол дээр оршино.", "One more point lies on the parabola."))],
             (f"Хоёр зай тэнцүү байх цэгүүд: ${how[0]}$, ${how[1]}$.", f"The two distances are equal at two points: ${how[0]}$ and ${how[1]}$."),
             ("Цэг бүрээс фокус хүртэлх зайг директрис хүртэлх зайтай жишээрэй.", "For each point compare the distance to the focus with the distance to the directrix."), [f"Eq(sqrt(({x}-({fx[0]}))**2 + ({y}-({fx[1]}))**2), {dd[n]})" if n in on else f"Ne(sqrt(({x}-({fx[0]}))**2 + ({y}-({fx[1]}))**2), {dd[n]})" for n, (x, y) in zip("ABCD", T)])


@C.kind("reverse", 2, [(12, 10), (-20, 8), (6, 5)])
def _(c, d):
    p = Q(c, 4)
    s = 1 if p > 0 else -1
    y = s * (d - abs(p))
    assert d > abs(p)
    return P(f"$x^2 = {c}y$ парабол дээрх $P$ цэгээс фокус хүртэлх зай ${d}$. $P$ цэгийн $y$ координатыг олоорой.", f"A point $P$ of the parabola $x^2 = {c}y$ is ${d}$ away from the focus. Find the $y$-coordinate of $P$.",
             f"${rat(y)}$", [(f"${rat(s*(d+abs(p)))}$", "arith", ("Фокусын зайг нэмжээ. Цэг $x$ тэнхлэгт директрисээс илүү ойр тул хасах ёстой.", "The focal distance was added. The point is closer to the $x$-axis than to the directrix, so it has to be subtracted.")), (f"${s*d}$", "arith", ("Зайг директрисээс хэмжинэ, $x$ тэнхлэгээс биш.", "The distance is measured from the directrix, not from the $x$-axis.")), (f"${rat(-y)}$", "wrong-side", ("Тэмдгийг шалгаарай. Парабол аль тийш нээгдсэн бэ?", "Check the sign. Which way does the parabola open?"))],
             (f"$p = {rat(p)}$, директрис $y = {rat(-p)}$. $P$ цэг директрисээс мөн ${d}$ зайд байх тул $y = {rat(y)}$.", f"$p = {rat(p)}$ and the directrix is $y = {rat(-p)}$. $P$ is also ${d}$ from the directrix, so $y = {rat(y)}$."),
             ("Фокус хүртэлх зайг директрис хүртэлх зайгаар солиорой.", "Replace the distance to the focus by the distance to the directrix."), [f"Eq(sqrt({c}*{S(y)} + ({S(y)} - {S(p)})**2), {d})"])


@C.kind("find-the-mistake", 2, [(20,), (-12,), (14,)])
def _(c):
    p = abs(Q(c, 4))
    return P(f"Тэмүүлэн $x^2 = {c}y$ параболын фокус ба директрисийн хоорондох зайг ${rat(p)}$ гэж олжээ. Энэ буруу. Зөв хариуг бичээрэй.", f"Temuulen found that the distance between the focus and the directrix of $x^2 = {c}y$ is ${rat(p)}$. This is wrong. Write the correct distance.",
             f"${rat(2*p)}$", [(f"${rat(4*p)}$", "four-p", ("Энэ нь $4p$. Фокусаас директрис хүртэлх зай $2p$.", "That is $4p$. The distance from the focus to the directrix is $2p$.")), (f"${rat(p)}$", "half", ("Энэ нь зөвхөн оройгоос фокус хүртэлх зай.", "That is only the distance from the vertex to the focus.")), (f"${rat(p/2)}$", "arith", ("Орой нь фокус ба директрисийн дунд байгаа тул зайг хуваах биш, хоёр дахин авна.", "The vertex is halfway between the two, so the distance has to be doubled, not halved."))],
             (f"Фокус $y = {rat(Q(c, 4))}$ өндөрт, директрис $y = {rat(-Q(c, 4))}$ шулуун. Хоорондох зай ${rat(p)} + {rat(p)} = {rat(2*p)}$. Тэмүүлэн оройгоос фокус хүртэлх зайг олжээ.", f"The focus is at the height $y = {rat(Q(c, 4))}$ and the directrix is $y = {rat(-Q(c, 4))}$, so they are ${rat(p)} + {rat(p)} = {rat(2*p)}$ apart. Temuulen found the distance from the vertex to the focus."),
             ("Орой нь фокус ба директрисийн яг дунд оршино.", "The vertex is halfway between the focus and the directrix."), [f"Eq(Abs({S(Q(c, 4))} - ({S(-Q(c, 4))})), {S(2*p)})"])


@C.kind("multi-step", 3, [(3, 5, 1), (-2, 0, 6), (1, -1, -3)])
def _(h, f, d):
    k, p = Q(f + d, 2), Q(f - d, 2)
    e = lambda a, b, c: f"${bx(a)} = {rat(c)}(y {sg(-Q(b))})$" if b else f"${bx(a)} = {rat(c)}y$"
    return P(f"Параболын фокус ${pt(h, f)}$, директрис $y = {d}$. Тэгшитгэлийг $(x-h)^2 = 4p(y-k)$ хэлбэрээр бичээрэй.", f"A parabola has focus ${pt(h, f)}$ and directrix $y = {d}$. Write its equation in the form $(x-h)^2 = 4p(y-k)$.",
             e(h, k, 4 * p), [(e(h, f, 4 * p), "arith", ("Оройн оронд фокусын координатыг тавьжээ.", "The coordinates of the focus were used in place of the vertex.")), (e(h, k, 8 * p), "double", ("$p$ нь фокусаас директрис хүртэлх зайн хагас.", "$p$ is half of the distance from the focus to the directrix.")), (e(h, k, -4 * p), "wrong-side"), (e(-h, -k, 4 * p), "centre-sign", ("Оройн координатын тэмдгийг алджээ.", "The signs of the vertex are wrong."))],
             (f"Орой нь фокус ба директрисийн дунд: ${pt(h, k)}$. Фокусын $y$-ээс оройн $y$-ийг хасвал $p = {rat(p)}$, $4p = {rat(4*p)}$.", f"The vertex is halfway: ${pt(h, k)}$. The $y$ of the focus minus the $y$ of the vertex is $p = {rat(p)}$, so $4p = {rat(4*p)}$."),
             ("Эхлээд оройг олоорой. Орой нь фокус ба директрисийн яг дунд байна.", "Find the vertex first. It is halfway between the focus and the directrix."), [f"Eq(expand((x-({h}))**2 + (y-({f}))**2 - (y-({d}))**2 - ((x-({h}))**2 - {S(4*p)}*(y-{S(k)}))), 0)"])


@C.kind("modelling", 3, [(60, 9), (120, 20), (80, 10)])
def _(D, h):
    r = D // 2
    p = Q(r * r, 4 * h)
    s = 6 / D
    pts = {f"q{i}": ((i - 12) / 12 * r * s, h * s * ((i - 12) / 12) ** 2) for i in range(25)}
    pts["m"] = (0, h * s)
    fg = tuple(geo_fig(pts, [*[seg(f"q{i}", f"q{i+1}") for i in range(24)], seg("q0", "q24", f"{D} {CM[i]}", dashed=True), seg("q12", "m", f"{h} {CM[i]}", dashed=True)], height=130) for i in (0, 1))
    return P("Антенны огтлол парабол хэлбэртэй. Диаметр ба гүнийг зурагт өгчээ. Хүлээн авагчийг фокус дээр байрлуулна. Энэ нь антенны хамгийн доод цэгээс хэдэн сантиметр дээр байх вэ?",
             "The cross-section of a dish antenna is a parabola. The figure gives its diameter and depth. The receiver sits at the focus. How many centimetres above the lowest point of the dish is it?",
             un(p, CM), [(un(4 * p, CM), "four-p", ("Энэ тоо $4$ дахин их. Тэгшитгэлд диаметр биш радиус, $p$ биш $4p$ орохыг шалгаарай.", "That is $4$ times too large. Check that you used the radius, not the diameter, and $4p$, not $p$.")), (un(2 * p, CM), "double", ("Энэ нь фокусаас директрис хүртэлх зай.", "That is the distance from the focus to the directrix.")), (un(h, CM), "arith", ("Энэ нь антенны гүн. Фокус ирмэгийнх нь түвшинд байх албагүй.", "That is the depth of the dish. The focus need not be level with the rim.")), (un(p / 2, CM), "half")],
             (f"Ирмэгийн цэг ${pt(r, h)}$: ${r}^2 = 4p \\cdot {h}$, $p = \\frac{{{r*r}}}{{{4*h}}} = {rat(p)}$ см.", f"A point of the rim is ${pt(r, h)}$: ${r}^2 = 4p \\cdot {h}$, so $p = \\frac{{{r*r}}}{{{4*h}}} = {rat(p)}$ cm."),
             ("Оройг координатын эх дээр авбал ирмэгийн цэгийн координат ямар байх вэ?", "Put the vertex at the origin. What are the coordinates of a point of the rim?"), [f"Eq(({D}/2)**2, 4*{S(p)}*{h})"], fig=fg)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Эллипс", "Ellipses"),
         ("Фокус хүртэлх хоёр зайн нийлбэр $2a$. Фокусууд их тэнхлэг дээр, $c^2 = a^2 - b^2$.", "The two distances to the foci add up to $2a$. The foci are on the major axis, with $c^2 = a^2 - b^2$."),
         ("Хагас тэнхлэг, фокус, эксцентриситетийг олж, эллипсийг тодорхойлолтоор нь хэрэглэх.", "Find half axes, foci and eccentricity, and use the ellipse through its definition."),
         ("Их хуваарь нь $a^2$. Фокус тэр хувьсагчийн тэнхлэг дээр байна. $e = \\frac{c}{a}$.", "The larger denominator is $a^2$, and the foci are on the axis of that variable. $e = \\frac{c}{a}$."))


@D.kind("figure", 1, [(5, 3), (2, 4), (3, 5)])
def _(p, q):
    return P("Зурагт өгсөн эллипсийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", "Write the equation of the ellipse in the graph in standard form.",
             f"${el(p*p, q*q)}$", [(f"${el(q*q, p*p)}$", "swap-ab"), (f"${el(p, q)}$", "not-squared"), (f"${el(4*p*p, 4*q*q)}$", "full-axis"), (f"${el(p*p, q*q, s='-')}$", "sum-difference", ("Хасах тэмдэгтэй бол гипербол болно.", "With a minus sign it is a hyperbola."))],
             (f"$x$ тэнхлэгийг $\\pm {p}$, $y$ тэнхлэгийг $\\pm {q}$ дээр огтолно. Хуваарьт ${p}^2$ ба ${q}^2$ орно.", f"It meets the $x$-axis at $\\pm {p}$ and the $y$-axis at $\\pm {q}$. The denominators are ${p}^2$ and ${q}^2$."),
             ("Эллипс тэнхлэгүүдийг аль цэгүүдэд огтолж байна вэ?", "Where does the ellipse meet the axes?"), [f"Eq(Rational({p}**2, {p*p}), 1)", f"Eq(Rational({q}**2, {q*q}), 1)"], fig=plane(paths=[ring(0, 0, p, q)]))


@D.kind("direct", 2, [(16, 25, 25, 16, 400), (9, 5, 5, 9, 45), (36, 100, 25, 9, 900)])
def _(A2, B2, u, v, n):
    assert Q(n, u) == A2 and Q(n, v) == B2
    c = math.isqrt(abs(A2 - B2))
    assert c * c == abs(A2 - B2)
    vert = B2 > A2
    at = lambda t, up: ("$(0,\\ -%s)$, $(0,\\ %s)$" if up else "$(-%s,\\ 0)$, $(%s,\\ 0)$") % (L(t), L(t))
    return P(f"${poly((u, 'x^2'), (v, 'y^2'), eq=n)}$ эллипсийн хоёр фокусын координатыг бичээрэй.", f"Write the coordinates of both foci of the ellipse ${poly((u, 'x^2'), (v, 'y^2'), eq=n)}$.",
             at(c, vert), [(at(c, not vert), "wrong-axis"), (at(sp.sqrt(A2 + B2), vert), "law"), (at(c * c, vert), "no-root", ("$c$-ийн оронд $c^2$-ыг авчээ. Язгуур гаргах үлджээ.", "$c^2$ was used in place of $c$. The root still has to be taken.")), (at(math.isqrt(max(A2, B2)), vert), "arith", ("Эдгээр нь фокус биш, их тэнхлэгийн төгсгөлүүд.", "Those are the ends of the major axis, not the foci."))],
             (f"${n}$ тоонд хуваавал ${el(A2, B2)}$. $c^2 = {max(A2, B2)} - {min(A2, B2)} = {c*c}$, их тэнхлэг ${'y' if vert else 'x'}$ тэнхлэг дээр.", f"Dividing by ${n}$ gives ${el(A2, B2)}$. $c^2 = {max(A2, B2)} - {min(A2, B2)} = {c*c}$ and the major axis lies on the ${'y' if vert else 'x'}$-axis."),
             ("Баруун талыг $1$ болгоод хуваариудыг жишээрэй.", "Make the right-hand side $1$ and compare the denominators."), [f"Eq(Rational({n},{u}), {A2})", f"Eq(Rational({n},{v}), {B2})", f"Eq(sqrt(Abs({A2}-{B2})), {c})"])


@D.kind("reverse", 2, [(0, 6, 10, 8), (1, 12, 13, 5), (2, 8, 10, 6)])
def _(i, c, a, b):
    assert a * a == b * b + c * c
    foc = f"$(0,\\ \\pm {c})$" if i == 0 else f"$(\\pm {c},\\ 0)$"
    given = [(f"бага тэнхлэгийн урт ${2*b}$", f"its minor axis is ${2*b}$ long"), (f"их тэнхлэгийн урт ${2*a}$", f"its major axis is ${2*a}$ long"), (f"эксцентриситет ${rat(Q(c, a))}$", f"its eccentricity is ${rat(Q(c, a))}$")][i]
    E = lambda x, y: f"${el(y, x) if i == 0 else el(x, y)}$"
    bad = E(a * a, a * a + c * c) if i else E(abs(b * b - c * c), b * b)
    return P(f"Эллипсийн фокусууд {foc}, {given[0]}. Тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"The foci of an ellipse are {foc} and {given[1]}. Write its equation in standard form.",
             E(a * a, b * b), [(E(b * b, a * a), "swap-ab"), (E(a * a, c * c), "arith", ("$b^2$-ын оронд $c^2$-ыг тавьжээ. Фокусын координат хуваарьт шууд орохгүй.", "$c^2$ was put in place of $b^2$. The focus does not go straight into a denominator.")), (bad, "law"), (E(4 * a * a, 4 * b * b), "full-axis")],
             (f"$c = {c}$, " + (f"$b = {b}$, $a^2 = {b*b} + {c*c} = {a*a}$." if i == 0 else f"$a = {a}$, $b^2 = {a*a} - {c*c} = {b*b}$."),) * 2,
             ("$a$, $b$, $c$-ийн алийг нь мэдэж байгаагаа бичээд $c^2 = a^2 - b^2$-ыг хэрэглээрэй.", "Write down what you know of $a$, $b$ and $c$, then use $c^2 = a^2 - b^2$."), [f"Eq({c}**2, {a*a} - {b*b})"])


@D.kind("recall", 2, [(100, 36, 7), (169, 144, 9), (49, 24, 5)])
def _(A2, B2, d):
    a, c = math.isqrt(A2), math.isqrt(A2 - B2)
    assert a - c < d < a + c and c * c == A2 - B2
    v = 2 * a - d
    return P(f"$P$ цэг ${el(A2, B2)}$ эллипс дээр оршино. Энэ цэгээс нэг фокус хүртэл ${d}$. Нөгөө фокус хүртэлх зайг олоорой.", f"A point $P$ of the ellipse ${el(A2, B2)}$ is ${d}$ away from one focus. How far is it from the other focus?",
             f"${v}$", [(f"${abs(a-d)}$", "half", ("$a$-аас хасжээ. Нийлбэр нь $a$ биш, $2a$.", "It was subtracted from $a$. The sum is $2a$, not $a$.")), (f"${2*a+d}$", "sum-difference"), (f"${2*c}$", "arith", ("Энэ нь фокусуудын хоорондох зай.", "That is the distance between the foci.")), (f"${2*a}$", "arith", ("Энэ нь хоёр зайн нийлбэр.", "That is the sum of the two distances."))],
             (f"$PF_1 + PF_2 = 2a = {2*a}$, ${2*a} - {d} = {v}$.",) * 2, ("Фокус хүртэлх хоёр зайн нийлбэр хэдтэй тэнцүү вэ?", "What do the two distances to the foci add up to?"), [f"Eq(2*sqrt({A2}) - {d}, {v})", f"{a-c} < {v}", f"{v} < {a+c}"])


@D.kind("figure", 3, [(36, 20), (25, 16), (81, 45)])
def _(A2, B2):
    a, b, c = math.sqrt(A2), math.sqrt(B2), math.sqrt(A2 - B2)
    s = 4.5 / a
    k = 1.6
    # the chord y = k (x + c)
    q2, q1, q0 = B2 + A2 * k * k, 2 * A2 * k * k * c, A2 * k * k * c * c - A2 * B2
    w = math.sqrt(q1 * q1 - 4 * q2 * q0)
    x1, x2 = (-q1 + w) / (2 * q2), (-q1 - w) / (2 * q2)
    p, o = oval(a * s, b * s)
    p.update({"F₁": (-c * s, 0), "F₂": (c * s, 0), "A": (x1 * s, k * (x1 + c) * s), "B": (x2 * s, k * (x2 + c) * s)})
    v = 4 * math.isqrt(A2)
    c = math.isqrt(A2 - B2)
    return P(f"$F_1$, $F_2$ нь ${el(A2, B2)}$ эллипсийн фокусууд. $AB$ хөвч $F_1$-ийг дайрна. $ABF_2$ гурвалжны периметрийг олоорой.", f"$F_1$ and $F_2$ are the foci of the ellipse ${el(A2, B2)}$. The chord $AB$ passes through $F_1$. Find the perimeter of triangle $ABF_2$.",
             f"${v}$", [(f"${v//2}$", "half", ("Энэ нь зөвхөн нэг цэгийн хоёр зайн нийлбэр. $A$ ба $B$ хоёр цэг байна.", "That is the sum of the distances for one point only. There are two points, $A$ and $B$.")), (f"${v//2+2*c}$", "arith", ("Энэ нь $AF_1F_2$ гурвалжны периметр.", "That is the perimeter of triangle $AF_1F_2$.")), (f"${v+2*c}$", "arith", ("$F_1F_2$ хэрчим $ABF_2$ гурвалжны тал биш.", "The segment $F_1F_2$ is not a side of triangle $ABF_2$."))],
             (f"$AF_1 + AF_2 = {v//2}$, $BF_1 + BF_2 = {v//2}$. $AF_1 + BF_1 = AB$ тул периметр ${v//2} + {v//2} = {v}$.", f"$AF_1 + AF_2 = {v//2}$ and $BF_1 + BF_2 = {v//2}$. Since $AF_1 + BF_1 = AB$, the perimeter is ${v//2} + {v//2} = {v}$."),
             ("$AB$-г $AF_1 + F_1B$ гэж задлаарай.", "Split $AB$ into $AF_1 + F_1B$."), [f"Eq(4*sqrt({A2}), {v})"],
             fig=geo_fig(p, [o, seg("A", "B"), seg("A", "F₂"), seg("B", "F₂")], show=("A", "B", "F₁", "F₂"), height=190))


@D.kind("modelling", 2, [(20, 16), (26, 10), (34, 30)])
def _(s, d):
    h = 2 * math.isqrt((s // 2) ** 2 - (d // 2) ** 2)
    assert (h // 2) ** 2 + (d // 2) ** 2 == (s // 2) ** 2
    return P(f"Самбарт хоёр хадаасыг бие биеэс нь ${d}$ см зайд хаджээ. ${s}$ см утасны хоёр үзүүрийг хадааснуудад уяад, харандаагаар утсыг чангалж битүү муруй зурав. Гарсан эллипсийн бага тэнхлэгийн урт хэдэн сантиметр вэ?",
             f"Two nails are ${d}$ cm apart on a board. The ends of a ${s}$ cm string are tied to the nails, and a pencil draws a closed curve while keeping the string tight. The curve is an ellipse. How many centimetres long is its minor axis?",
             un(h, CM), [(un(h // 2, CM), "half", ("Энэ нь хагас тэнхлэг. Тэнхлэгийн бүтэн уртыг асуусан.", "That is the half axis. The question asks for the whole axis.")), (un(s, CM), "arith", ("Энэ нь их тэнхлэгийн урт.", "That is the length of the major axis.")), (un(s - d, CM), "arith", ("Уртуудыг шууд хасжээ. Пифагорын теорем хэрэгтэй.", "The lengths were simply subtracted. The theorem of Pythagoras is needed.")), (un(sp.sqrt(s * s + d * d), CM), "law")],
             (f"$2a = {s}$, $2c = {d}$. $b^2 = {s//2}^2 - {d//2}^2 = {(h//2)**2}$, $2b = {h}$ см.", f"$2a = {s}$ and $2c = {d}$. $b^2 = {s//2}^2 - {d//2}^2 = {(h//2)**2}$, so $2b = {h}$ cm."),
             ("Утасны урт ба хадаасны хоорондох зай эллипсийн ямар хэмжээ вэ?", "What sizes of the ellipse are the length of the string and the gap between the nails?"), [f"Eq(2*sqrt(({s}/2)**2 - ({d}/2)**2), {h})"])


@D.kind("compare", 2, [((25, 16), (100, 36), (144, 169)), ((64, 100), (169, 25), (25, 24)), ((9, 8), (100, 64), (25, 9))])
def _(*T):
    e = [sp.sqrt(Q(max(t) - min(t), max(t))) for t in T]
    assert all(x.is_Rational for x in e) and len(set(e)) == 3
    o = sorted(range(3), key=lambda i: e[i])
    ch = lambda q: "$" + " < ".join(f"e_{i+1}" for i in q) + "$"
    how = ", ".join(f"$e_{i+1} = {rat(e[i])}$" for i in range(3))
    a, b, c = o
    fb = (f"Эксцентриситетүүд: {how}. Дахин эрэмбэлээрэй.", f"The eccentricities are {how}. Put them in order again.")
    return P("Гурван эллипсийн эксцентриситетийг $e_1$, $e_2$, $e_3$ гэе. Эдгээрийг $<$ тэмдгээр өсөх дарааллаар бичээрэй." + table(["$e_1$", "$e_2$", "$e_3$"], [[f"${el(*t)}$" for t in T]]),
             "The eccentricities of three ellipses are $e_1$, $e_2$ and $e_3$. Write them in increasing order with $<$ signs." + table(["$e_1$", "$e_2$", "$e_3$"], [[f"${el(*t)}$" for t in T]]),
             ch(o), [(ch(q), "arith", fb) for q in ((c, b, a), (a, c, b), (b, a, c))], (how + ".",) * 2,
             ("Эллипс бүрийн их хуваарийг $a^2$ гэж аваарай.", "In each ellipse the larger denominator is $a^2$."), [f"{S(e[a])} < {S(e[b])}", f"{S(e[b])} < {S(e[c])}", *[f"Eq(sqrt(1 - Rational({min(t)},{max(t)})), {S(x)})" for t, x in zip(T, e)]])


@D.kind("find-the-mistake", 2, [(25, 9), (169, 25), (100, 64)])
def _(A2, B2):
    a, b, c = math.isqrt(A2), math.isqrt(B2), math.isqrt(A2 - B2)
    assert c * c == A2 - B2
    return P(f"Ануужин ${el(A2, B2)}$ эллипсийн эксцентриситетийг $c^2 = {A2} + {B2}$ гэж олоод $1$-ээс их тоо гаргажээ. Зөв эксцентриситетийг бутархайгаар бичээрэй.", f"Anujin worked out the eccentricity of ${el(A2, B2)}$ from $c^2 = {A2} + {B2}$ and got a number greater than $1$. Write the correct eccentricity as a fraction.",
             f"${rat(Q(c, a))}$", [(f"${rat(Q(b, a))}$", "arith", ("Энэ нь $\\frac{b}{a}$. Эксцентриситет $\\frac{c}{a}$.", "That is $\\frac{b}{a}$. The eccentricity is $\\frac{c}{a}$.")), (f"${rat(Q(a, c))}$", "arith", ("Бутархай урвуу байна. Эллипсийн эксцентриситет $1$-ээс бага.", "The fraction is upside down. The eccentricity of an ellipse is less than $1$.")), (f"${rat(Q(c*c, A2))}$", "no-root", ("Энэ нь $\\frac{c^2}{a^2}$. Язгуур гаргах үлджээ.", "That is $\\frac{c^2}{a^2}$. The root still has to be taken.")), (f"${c}$", "arith", ("Энэ нь $c$. $a$-д хуваах үлджээ.", "That is $c$. It still has to be divided by $a$."))],
             (f"Эллипсийн фокус дотор нь тул $c < a$: $c^2 = {A2} - {B2} = {c*c}$, $e = {rat(Q(c, a))}$.", f"The foci lie inside the ellipse, so $c < a$: $c^2 = {A2} - {B2} = {c*c}$ and $e = {rat(Q(c, a))}$."),
             ("Эллипсийн фокус муруйн дотор байна. $c$ ба $a$-ийн аль нь их вэ?", "The foci are inside the curve. What is larger, $c$ or $a$?"), [f"Eq(sqrt({A2}-{B2})/sqrt({A2}), {S(Q(c, a))})", f"sqrt({A2}+{B2})/sqrt({A2}) > 1"])


@D.kind("explain", 3, [((-5, 0), (5, 0)), ((0, -7), (0, 7)), ((-2, 1), (6, 1))])
def _(f, g):
    d = max(abs(f[0] - g[0]), abs(f[1] - g[1]))
    return P(f"$F_1{pt(*f)}$, $F_2{pt(*g)}$ цэгүүд өгчээ. $PF_1 + PF_2 = s$ байх $P$ цэгүүд эллипс үүсгэнэ. $s$-ийн боломжит бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The points $F_1{pt(*f)}$ and $F_2{pt(*g)}$ are given. The points $P$ with $PF_1 + PF_2 = s$ form an ellipse. Write all possible values of $s$ as an inequality.",
             f"$s > {d}$", [(f"$s > {d//2}$", "half", ("Нийлбэрийг фокусуудын хоорондох зайн хагастай биш, бүтэн зайтай нь жишнэ.", "The sum has to be compared with the whole distance between the foci, not with half of it.")), (f"$s < {d}$", "flip"), (f"$s \\ge {d}$", "end-value", (f"$s = {d}$ үед зөвхөн $F_1F_2$ хэрчмийн цэгүүд тохирно, эллипс үүсэхгүй.", f"For $s = {d}$ only the points of the segment $F_1F_2$ work, and that is not an ellipse."))],
             (f"$F_1F_2 = {d}$. Гурвалжны хоёр талын нийлбэр гурав дахь талаасаа их тул $s > {d}$.", f"$F_1F_2 = {d}$. Two sides of a triangle are together longer than the third, so $s > {d}$."),
             ("$PF_1F_2$ гурвалжны талуудын уртыг бодоорой.", "Think about the sides of triangle $PF_1F_2$."), [f"Eq(sqrt(({f[0]}-({g[0]}))**2 + ({f[1]}-({g[1]}))**2), {d})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Гипербол", "Hyperbolas"),
         ("Фокус хүртэлх хоёр зайн ялгавар $2a$. Энд $c^2 = a^2 + b^2$.", "The two distances to the foci differ by $2a$. Here $c^2 = a^2 + b^2$."),
         ("Гиперболын орой, асимптот, фокусыг олж, салаануудынх нь байрлалыг тодорхойлох.", "Find the vertices, asymptotes and foci of a hyperbola and place its branches."),
         ("Эерэг гишүүний хувьсагч гиперболын нээгдэх чиглэлийг заана. Асимптотыг олохдоо баруун талд $0$ тавина.", "The variable of the positive term shows the direction in which the branches open. Put $0$ on the right to get the asymptotes."))


def hy(a2, b2, up=False):
    return ud(a2, b2) if up else el(a2, b2, s="-")


@E.kind("figure", 1, [(2, 3, False), (4, 2, False), (2, 3, True)])
def _(a, b, up):
    s = Q(a, b) if up else Q(b, a)
    fg = plane(paths=hyp(a, b, 6, up), lines=[(s, 0, None, True), (-s, 0, None, True)], points=[(0, a), (0, -a)] if up else [(a, 0), (-a, 0)])
    return P("Зурагт гипербол, түүний асимптотууд ба оройнуудыг өгчээ. Гиперболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", "The graph shows a hyperbola with its asymptotes and vertices. Write its equation in standard form.",
             f"${hy(a*a, b*b, up)}$", [(f"${hy(b*b, a*a, up)}$", "swap-ab", ("Хоёр хуваарийг сольжээ. Эерэг гишүүний доор оройн координатын квадрат байна.", "The two denominators are swapped. Under the positive term stands the square of the coordinate of the vertex.")), (f"${hy(a*a, b*b, not up)}$", "wrong-axis", ("Энэ гипербол өөр чиглэлд нээгдэнэ. Оройнууд аль тэнхлэг дээр байна вэ?", "That hyperbola opens the other way. On what axis are the vertices?")), (f"${hy(a, b, up)}$", "not-squared"), (f"${el(b*b, a*a) if up else el(a*a, b*b)}$", "sum-difference", ("Нэмэх тэмдэгтэй бол эллипс болно.", "With a plus sign it is an ellipse."))],
             (f"Орой координатын эхээс ${a}$ зайд, асимптотын налалт ${rat(s)}$. Иймд хуваариуд ${a*a}$ ба ${b*b}$.", f"The vertices are ${a}$ from the origin and the asymptotes have slope ${rat(s)}$, so the denominators are ${a*a}$ and ${b*b}$."),
             ("Оройгоос эхний хуваарийг, асимптотын налалтаас нөгөөг нь олоорой.", "Get one denominator from a vertex and the other from the slope of an asymptote."), [f"Eq({S(s)}, Rational({a if up else b},{b if up else a}))"], fig=fg)


@E.kind("direct", 2, [(9, 4, 36, False), (4, 25, 100, False), (16, 25, 400, True)])
def _(u, v, n, up):
    s = Q(math.isqrt(u), math.isqrt(v))
    assert s * s == Q(u, v)
    e = poly((v, "y^2"), (-u, "x^2"), eq=n) if up else poly((u, "x^2"), (-v, "y^2"), eq=n)
    w = lambda k: f"$y = \\pm {rat(k) if k != 1 else ''}x$"
    return P(f"${e}$ гиперболын хоёр асимптотын тэгшитгэлийг $y = \\pm mx$ хэлбэрээр бичээрэй.", f"Write the equations of the two asymptotes of the hyperbola ${e}$ in the form $y = \\pm mx$.",
             w(s), [(w(1 / s), "swap-ab", ("Налалт урвуу байна. $y$-ийг $x$-ээр илэрхийлээрэй.", "The slope is upside down. Solve for $y$ in terms of $x$.")), (w(s * s), "no-root", ("Язгуур гаргаагүй байна.", "The root was not taken.")), (w(math.isqrt(u)), "arith", ("$y^2$-ын коэффициентэд хуваахаа мартжээ.", "The division by the coefficient of $y^2$ was forgotten."))],
             (f"Баруун талд $0$ тавибал ${v}y^2 = {u}x^2$, $y = \\pm {rat(s)}x$.", f"Putting $0$ on the right gives ${v}y^2 = {u}x^2$, so $y = \\pm {rat(s)}x$."),
             ("Асимптот дээр тэгшитгэлийн зүүн тал тэг болно.", "On the asymptotes the left-hand side of the equation is zero."), [f"Eq({v}*{S(s)}**2, {u})"])


@E.kind("direct", 2, [(9, 16), (144, 25), (64, 36)])
def _(A2, B2):
    c = math.isqrt(A2 + B2)
    assert c * c == A2 + B2
    vv = lambda t: f"$(0,\\ -{L(t)})$, $(0,\\ {L(t)})$"
    hh = lambda t: f"$(-{L(t)},\\ 0)$, $({L(t)},\\ 0)$"
    b = math.isqrt(B2)
    e = el(A2, B2, s="-", rhs="-1")
    return P(f"${e}$ гиперболын хоёр фокусын координатыг бичээрэй.", f"Write the coordinates of both foci of the hyperbola ${e}$.",
             vv(c), [(hh(c), "wrong-axis", ("Баруун талд $-1$ байна. Тэгшитгэлийг $-1$-ээр үржүүлбэл аль гишүүн эерэг болох вэ?", "The right-hand side is $-1$. Multiply the equation by $-1$: what term becomes positive?")), (vv(sp.sqrt(abs(A2 - B2))), "law"), (vv(b), "arith", ("Эдгээр нь фокус биш, оройнууд.", "Those are the vertices, not the foci.")), (vv(c * c), "no-root", ("$c$-ийн оронд $c^2$-ыг авчээ. Язгуур гаргах үлджээ.", "$c^2$ was used in place of $c$. The root still has to be taken."))],
             (f"$-1$-ээр үржүүлбэл ${ud(B2, A2)}$, дээш доош нээгдэнэ. $c^2 = {B2} + {A2} = {c*c}$, $c = {c}$.", f"Multiplying by $-1$ gives ${ud(B2, A2)}$, which opens up and down. $c^2 = {B2} + {A2} = {c*c}$, so $c = {c}$."),
             ("Эхлээд баруун талыг $1$ болгоорой.", "First make the right-hand side equal to $1$."), [f"Eq(sqrt({A2}+{B2}), {c})"])


@E.kind("reverse", 3, [(10, 6, 8, False), (13, 12, 5, False), (5, 3, 4, True)])
def _(c, a, b, up):
    assert a * a + b * b == c * c
    s = Q(a, b) if up else Q(b, a)
    foc = f"$(0,\\ \\pm {c})$" if up else f"$(\\pm {c},\\ 0)$"
    return P(f"Гиперболын фокусууд {foc}, асимптотууд $y = \\pm {rat(s)}x$. Гиперболын тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"A hyperbola has foci {foc} and asymptotes $y = \\pm {rat(s)}x$. Write its equation in standard form.",
             f"${hy(a*a, b*b, up)}$", [(f"${hy(b*b, a*a, up)}$", "swap-ab", ("Хуваариудыг сольжээ. Энэ гиперболын асимптотын налалт өөр.", "The denominators are swapped. The asymptotes of that hyperbola have a different slope.")), (f"${hy(a*a, b*b, not up)}$", "wrong-axis", ("Энэ гиперболын фокусууд нөгөө тэнхлэг дээр байна.", "The foci of that hyperbola are on the other axis.")), (f"${hy(a*a, c*c, up)}$", "arith", ("$b^2$-ын оронд $c^2$-ыг тавьжээ.", "$c^2$ was put in place of $b^2$."))],
             (f"${'a' if up else 'b'} : {'b' if up else 'a'} = {F(s.p, s.q)}$, $a^2 + b^2 = {c*c}$. Эндээс $a = {a}$, $b = {b}$.", f"${'a' if up else 'b'} : {'b' if up else 'a'} = {F(s.p, s.q)}$ and $a^2 + b^2 = {c*c}$, so $a = {a}$ and $b = {b}$."),
             ("$a$ ба $b$-г нэг $t$ хувьсагчаар илэрхийлээд $a^2 + b^2 = c^2$-д орлуулаарай.", "Write $a$ and $b$ with one variable $t$ and put them into $a^2 + b^2 = c^2$."), [f"Eq({a}**2 + {b}**2, {c}**2)", f"Eq({S(s)}, Rational({a if up else b},{b if up else a}))"])


@E.kind("explain", 3, [(9, 16, 7), (16, 20, 9), (25, 144, 15)])
def _(A2, B2, d):
    a, c = math.isqrt(A2), math.isqrt(A2 + B2)
    w = d - 2 * a
    assert c * c == A2 + B2 and 0 < w < c - a <= d
    v = d + 2 * a
    return P(f"${el(A2, B2, s='-')}$ гипербол дээрх $P$ цэгээс нэг фокус хүртэл ${d}$. Нөгөө фокус хүртэлх зайг олоорой.", f"A point $P$ of the hyperbola ${el(A2, B2, s='-')}$ is ${d}$ away from one focus. How far is it from the other focus?",
             f"${v}$", [(f"${w}$", "arith", (f"Ялгавар нь зөв боловч ийм цэг байхгүй. Гиперболын цэгээс фокус хүртэлх хамгийн бага зай $c - a = {c-a}$.", f"The difference is right, but there is no such point. The smallest distance from a point of the hyperbola to a focus is $c - a = {c-a}$.")), (f"${d+a}$", "half", ("Ялгавар нь $a$ биш, $2a$.", "The difference is $2a$, not $a$.")), (f"${2*c-d}$", "arith", ("Фокусуудын хоорондох зайнаас хасжээ. Ялгавар нь $2a$.", "It was subtracted from the distance between the foci. The difference is $2a$."))],
             (f"Нөгөө зай ${d} + {2*a} = {v}$ эсвэл ${d} - {2*a} = {w}$. Гиперболын цэгээс фокус хүртэлх хамгийн бага зай $c - a = {c-a}$ тул ${w}$ болохгүй.", f"The other distance is ${d} + {2*a} = {v}$ or ${d} - {2*a} = {w}$. No point is closer to a focus than the vertex, at $c - a = {c-a}$, so ${w}$ is impossible."),
             ("Ялгаврын чанар хоёр боломж өгнө. Аль нь үнэхээр байж болохыг шалгаарай.", "The difference property gives two possibilities. Check whether each can really happen."), [f"Eq({v} - {d}, 2*sqrt({A2}))", f"{w} < sqrt({A2}+{B2}) - sqrt({A2})", f"{v} >= {a+c}"])


@E.kind("explain", 3, [(16, 9), (4, 25), (9, 64)])
def _(A2, B2):
    s = Q(math.isqrt(B2), math.isqrt(A2))
    r = lambda t, o="<": f"$-{rat(t)} {o} m {o} {rat(t)}$"
    return P(f"$y = mx$ шулуун ${el(A2, B2, s='-')}$ гиперболтой огтлолцоно. $m$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The line $y = mx$ meets the hyperbola ${el(A2, B2, s='-')}$. Write all possible values of $m$ as a double inequality.",
             r(s), [(r(s, "\\le"), "end-value", (f"$m = {rat(s)}$ үед шулуун нь асимптот болох тул гиперболтой огтлолцохгүй.", f"For $m = {rat(s)}$ the line is an asymptote, so it does not meet the hyperbola.")), (r(1 / s), "swap-ab", ("Асимптотын налалтыг урвуу авчээ.", "The slope of the asymptote is upside down.")), (f"$0 < m < {rat(s)}$", "one-of-two", ("Сөрөг налалттай ба хэвтээ шулууныг орхижээ.", "Lines with a negative slope and the horizontal line were left out."))],
             (f"$y = mx$-ийг орлуулбал $x^2\\left(\\frac{{1}}{{{A2}}} - \\frac{{m^2}}{{{B2}}}\\right) = 1$. Хаалт эерэг байх ёстой: $m^2 < {rat(s*s)}$.", f"Substituting $y = mx$ gives $x^2\\left(\\frac{{1}}{{{A2}}} - \\frac{{m^2}}{{{B2}}}\\right) = 1$. The bracket must be positive: $m^2 < {rat(s*s)}$."),
             ("Шулууныг эргүүлэн, асимптоттой нь жишээд бодоорой.", "Turn the line about the origin and compare it with the asymptotes."), [f"Eq({S(s)}**2, Rational({B2},{A2}))"])


@E.kind("multi-step", 3, [(3, 6, 5), (6, 9, 10), (8, 4, 10)])
def _(a, b, x):
    y, z = Q(b, a) * math.isqrt(x * x - a * a), Q(b * x, a)
    assert math.isqrt(x * x - a * a) ** 2 == x * x - a * a and y.q == z.q == 1
    return P(f"$x = {x}$ шулуун ${el(a*a, b*b, s='-')}$ гиперболыг $y$ координат нь эерэг $A$ цэгт, эерэг налалттай асимптотыг $B$ цэгт огтолно. $AB$-г олоорой.", f"The line $x = {x}$ meets the hyperbola ${el(a*a, b*b, s='-')}$ at the point $A$ with positive $y$, and the asymptote with positive slope at $B$. Find $AB$.",
             f"${z-y}$", [(f"${y}$", "arith", ("Энэ нь $A$ цэгийн $y$ координат.", "That is the $y$-coordinate of $A$.")), (f"${z}$", "arith", ("Энэ нь $B$ цэгийн $y$ координат.", "That is the $y$-coordinate of $B$.")), ("$0$", "arith", ("Гипербол асимптотод ойртох боловч хүрэхгүй.", "The hyperbola comes close to its asymptote but never reaches it.")), (f"${z+y}$", "arith", ("Хоёр координатыг нэмжээ. Зайг олохдоо хасна.", "The two coordinates were added. Subtract them to get the distance."))],
             (f"$A$: $y^2 = {b*b}\\left(\\frac{{{x*x}}}{{{a*a}}} - 1\\right) = {y*y}$, $y = {y}$. $B$: $y = {rat(Q(b, a))} \\cdot {x} = {z}$. $AB = {z} - {y} = {z-y}$.",) * 2,
             ("Хоёр цэгийн $y$ координатыг тус тусад нь олоорой.", "Find the $y$-coordinate of each point separately."), [f"Eq(Rational({x*x},{a*a}) - Rational({y*y},{b*b}), 1)", f"Eq(Rational({b},{a})*{x} - {y}, {z-y})"])


# ---------------------------------------------------------------- F
G_ = {"C": ("тойрог", "circle"), "E": ("эллипс", "ellipse"), "H": ("гипербол", "hyperbola"), "P": ("парабол", "parabola")}
GEN = {"E": "эллипсийн", "H": "гиперболын", "P": "параболын"}
Fp = Part("F", 2, ("Муруйг таних ба шилжсэн муруй", "Recognising curves and shifted curves"),
          ("Эхлээд $x^2$ ба $y^2$-ын коэффициентийг, дараа нь бүтэн квадратуудыг харна.", "Look at the coefficients of $x^2$ and $y^2$ first, then complete the squares."),
          ("Хоёрдугаар зэргийн тэгшитгэлээс муруйн төрөл, төв, фокусыг олох.", "Find the type, the centre and the foci of a curve from its second-degree equation."),
          ("Коэффициентүүд тэнцүү бол тойрог, ижил тэмдэгтэй бол эллипс, эсрэг тэмдэгтэй бол гипербол, нэг нь байхгүй бол парабол.", "Equal coefficients give a circle, the same sign an ellipse, opposite signs a hyperbola, and one missing square a parabola."))


@Fp.kind("compare", 1, [
    ("H", (("4x^2 = 20 + 5y^2", 4, -5), ("y^2 = 8 - 2x^2", 2, 1), ("y^2 - 7 = 3x", 0, 1), ("3 - x^2 = -2y^2", 1, -2))),
    ("E", (("3x^2 = 12 - 3y^2", 3, 3), ("5x^2 = 10 - y^2", 5, 1), ("x^2 = 9 - 2y", 1, 0), ("4y^2 = 7 - x^2", 1, 4))),
    ("P", (("2x^2 - y = x", 2, 0), ("x^2 + 4y = y^2", 1, -1), ("y^2 + x = 5", 0, 1), ("x^2 - 6 = 2x - y^2", 1, 1)))])
def _(want, T):
    kind = lambda a, c: "P" if a * c == 0 else "H" if a * c < 0 else "C" if a == c else "E"
    ks = [kind(a, c) for _, a, c in T]
    on, off = [i + 1 for i in range(4) if ks[i] == want], [i + 1 for i in range(4) if ks[i] != want]
    assert len(on) == 2
    say = lambda *w: ", ".join(f"${i}$" for i in sorted(w))
    fb = lambda i: (f"${i}$ дугаартай нь {G_[ks[i-1]][0]}.", f"Number ${i}$ is {'an' if ks[i-1] == 'E' else 'a'} {G_[ks[i-1]][1]}.")
    extra = (" Тойргийг оруулахгүй.", " Do not include circles.") if want == "E" else ("", "")
    ck = {"H": lambda a, c: f"{a}*({c}) < 0", "E": lambda a, c: f"{a}*({c}) > 0", "P": lambda a, c: f"Eq({a}*({c}), 0)"}[want]
    return P(f"Хүснэгтэд байгаа бүх {GEN[want]} дугаарыг бичээрэй.{extra[0]}" + table(["Дугаар", "Тэгшитгэл"], [[f"${i+1}$", f"${t[0]}$"] for i, t in enumerate(T)]),
             f"Write the numbers of all the {G_[want][1]}s in the table.{extra[1]}" + table(["Number", "Equation"], [[f"${i+1}$", f"${t[0]}$"] for i, t in enumerate(T)]),
             say(*on), [(say(on[0], off[0]), "arith", fb(off[0])), (say(on[1], off[1]), "arith", fb(off[1])), (say(*off), "arith", fb(off[0])), (say(on[0]), "one-of-two", ("Өөр нэг дугаар бас тохирно.", "One more number fits."))],
             ("Квадрат гишүүдийг нэг талд цуглуулна. " + ", ".join(f"${i+1}$: {G_[k][0]}" for i, k in enumerate(ks)) + ".", "Collect the squared terms on one side. " + ", ".join(f"${i+1}$: {G_[k][1]}" for i, k in enumerate(ks)) + "."),
             ("$x^2$ ба $y^2$-ыг нэг талд гаргаад " + ("коэффициентүүдийг" if want == "E" else "тэмдгийг") + " нь жишээрэй.", "Bring $x^2$ and $y^2$ to one side and compare their " + ("coefficients." if want == "E" else "signs.")), [ck(*T[i-1][1:]) for i in on])


@Fp.kind("reverse", 2, [("(k-3)x^2 + 2y^2 = 8", 3, "<"), ("(5-k)x^2 + 4y^2 = 20", 5, ">"), ("3x^2 + (k+2)y^2 = 12", -2, "<")])
def _(e, v, s):
    o = ">" if s == "<" else "<"
    q = {3: 5, 5: 1, -2: 1}[v]
    val = {3: "k - 3", 5: "5 - k", -2: "k + 2"}[v]
    test = {3: f"{v-1}-3 < 0", 5: f"5-{v+1} < 0", -2: f"{v-1}+2 < 0"}[v]
    return P(f"$k$-гийн ямар утгуудад ${e}$ тэгшитгэл гипербол өгөх вэ? Хариуг тэнцэтгэл бишээр бичээрэй.", f"For what values of $k$ is ${e}$ the equation of a hyperbola? Write the answer as an inequality.",
             f"$k {s} {v}$", [(f"$k {o} {v}$", "flip", ("Энэ үед хоёр коэффициент хоёулаа эерэг болох тул эллипс эсвэл тойрог гарна.", "Then both coefficients are positive, which gives an ellipse or a circle.")), (f"$k {'\\le' if s == '<' else '\\ge'} {v}$", "end-value", (f"$k = {v}$ үед нэг квадрат гишүүн алга болж, хоёр параллель шулуун үлдэнэ.", f"For $k = {v}$ one squared term disappears and two parallel lines are left.")), (f"$k = {q}$", "arith", ("Энэ утганд коэффициентүүд тэнцүү тул тойрог гарна.", "For that value the coefficients are equal, which gives a circle."))],
             (f"Коэффициентүүд эсрэг тэмдэгтэй байх ёстой: ${val} < 0$, $k {s} {v}$.", f"The coefficients must have opposite signs: ${val} < 0$, so $k {s} {v}$."),
             ("Гиперболын $x^2$ ба $y^2$-ын коэффициентүүд ямар тэмдэгтэй вэ?", "What signs do the coefficients of $x^2$ and $y^2$ have in a hyperbola?"), [test])


@Fp.kind("multi-step", 2, [(9, 4, 2, -1, 36), (4, -9, -3, 1, 36), (1, 4, -1, 3, 16)])
def _(u, v, h, k, n):
    A2, B2, s = Q(n, u), Q(n, abs(v)), "+" if v > 0 else "-"
    e = lambda a, b, x, y, z=s, r="1": f"${el(a, b, x, y, z, r)}$"
    return P(f"${gen(u, v, h, k, n)}$ муруйн тэгшитгэлийг стандарт хэлбэрээр, баруун талд нь $1$ байхаар бичээрэй.", f"Write the curve ${gen(u, v, h, k, n)}$ in standard form, with $1$ on the right-hand side.",
             e(A2, B2, h, k), [(e(A2, B2, -h, -k), "centre-sign"), (e(B2, A2, h, k), "swap-ab", ("Хуваариудыг сольжээ. Хаалт бүрийн коэффициентийг баруун талын тоонд хуваана.", "The denominators are swapped. Divide the coefficient of each bracket by the number on the right.")), (e(A2, B2, h, k, "-" if s == "+" else "+"), "sum-difference", ("$y^2$-ын өмнөх тэмдгийг алджээ. Муруйн төрөл өөрчлөгдсөн байна.", "The sign before $y^2$ was lost, and that changes the type of the curve."))],
             (f"${rat(u) if u != 1 else ''}{bx(h)} {sg(v) if abs(v) != 1 else s}{bx(k, 'y')} = {n}$. Хоёр талыг ${n}$ тоонд хуваана.", f"${rat(u) if u != 1 else ''}{bx(h)} {sg(v) if abs(v) != 1 else s}{bx(k, 'y')} = {n}$. Divide both sides by ${n}$."),
             ("$x$-тэй гишүүдийг, $y$-тэй гишүүдийг тус тусад нь бүлэглэж, коэффициентийг хаалтны өмнө гаргаарай.", "Group the terms with $x$ and the terms with $y$, and take the coefficients out of the brackets."), [same(u, v, h, k, n)])


@Fp.kind("find-the-mistake", 2, [(3, -2, 3), (2, 3, 10), (5, -1, -15)])
def _(c, k, f):
    n, w = c * k * k - f, k * k - f
    e = lambda t, q=c, z=k: f"$x^2 + {q}{bx(z, 'y')} = {t}$"
    g = poly((1, "x^2"), (c, "y^2"), (-2 * c * k, "y"), (f, ""))
    return P(f"Билгүүн ${g}$ тэгшитгэлээс {e(w)} гэж гаргажээ. Баруун талын тоо буруу. Зөв тэгшитгэлийг мөн ийм хэлбэрээр бичээрэй.", f"From ${g}$ Bilguun got {e(w)}. The number on the right is wrong. Write the correct equation in the same form.",
             e(n), [(e(-f), "arith", ("Бүтэн квадрат ялгахад нэмсэн тоог баруун талд огт нэмээгүй байна.", "The number added to complete the square was not added on the right at all.")), (e(w), "arith", (f"Энэ нь Билгүүний хариулт. Хаалт дотор ${k*k}$ нэмэхэд зүүн тал ${c} \\cdot {k*k}$ тоогоор ихэснэ.", f"That is what Bilguun wrote. Adding ${k*k}$ inside the bracket adds ${c} \\cdot {k*k}$ to the left-hand side.")), (e(c * k * k + f), "arith", ("Сул гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь солиогүй байна.", "The constant was moved to the other side without changing its sign.")), (e(n, c, -k), "centre-sign", ("Хаалтны доторх тэмдгийг алджээ.", "The sign inside the bracket is wrong."))],
             (f"${poly((c, 'y^2'), (-2*c*k, 'y'), eq='')[:-3]} = {c}{bx(k, 'y')} - {c} \\cdot {k*k}$. Билгүүн ${c}$ тоогоор үржүүлэхээ мартжээ. Баруун тал ${c*k*k} {sg(-f)} = {n}$.", f"${poly((c, 'y^2'), (-2*c*k, 'y'), eq='')[:-3]} = {c}{bx(k, 'y')} - {c} \\cdot {k*k}$. Bilguun forgot to multiply by ${c}$. The right-hand side is ${c*k*k} {sg(-f)} = {n}$."),
             ("Гаргасан хаалтыг буцааж нээгээд анхны тэгшитгэлтэй жишээрэй.", "Expand the bracket again and compare with the first equation."), [same(1, c, 0, k, n)])


@Fp.kind("multi-step", 3, [(1, -2, 25, 9, "+"), (-3, 4, 16, 25, "+"), (2, 1, 9, 16, "-")])
def _(h, k, A2, B2, s):
    c2 = A2 + B2 if s == "-" else abs(A2 - B2)
    c = math.isqrt(c2)
    assert c * c == c2
    up = s == "+" and B2 > A2
    at = lambda x, y, d, u: f"${pt(x, y-d) if u else pt(x-d, y)}$, ${pt(x, y+d) if u else pt(x+d, y)}$"
    name = ("эллипсийн", "ellipse") if s == "+" else ("гиперболын", "hyperbola")
    a = math.isqrt(max(A2, B2) if s == "+" else A2)
    return P(f"${el(A2, B2, h, k, s)}$ {name[0]} хоёр фокусын координатыг бичээрэй.", f"Write the coordinates of both foci of the {name[1]} ${el(A2, B2, h, k, s)}$.",
             at(h, k, c, up), [(at(0, 0, c, up), "arith", ("Муруй шилжсэн болохыг анхаараарай. Фокусыг координатын эхээс биш, төвөөс хэмжинэ.", "The curve is shifted. Measure the foci from the centre, not from the origin.")), (at(h, k, c, not up), "wrong-axis", ("Фокусуудыг буруу чиглэлд байрлуулжээ.", "The foci were placed in the wrong direction.")), (at(-h, -k, c, up), "centre-sign"), (at(h, k, a, up), "arith", ("Эдгээр нь фокус биш, оройнууд." if s == "-" else "Эдгээр нь фокус биш, их тэнхлэгийн төгсгөлүүд.", "Those are the vertices, not the foci." if s == "-" else "Those are the ends of the major axis, not the foci."))],
             (f"Төв ${pt(h, k)}$, $c^2 = {max(A2, B2) if s == '+' else A2} {'-' if s == '+' else '+'} {min(A2, B2) if s == '+' else B2} = {c2}$, $c = {c}$. Төвөөс {'босоо' if up else 'хэвтээ'} чиглэлд хоёр тийш ${c}$ нэгж авна.", f"The centre is ${pt(h, k)}$ and $c^2 = {max(A2, B2) if s == '+' else A2} {'-' if s == '+' else '+'} {min(A2, B2) if s == '+' else B2} = {c2}$, $c = {c}$. Go ${c}$ units both ways from the centre, {'vertically' if up else 'horizontally'}."),
             ("Төв ба $c$-г олоод төвөөс хоёр тийш хэмжээрэй.", "Find the centre and $c$, then measure both ways from the centre."), [f"Eq(sqrt({c2}), {c})", f"Eq({A2} + {B2}, {c2})" if s == "-" else f"Eq(Abs({A2} - {B2}), {c2})"])


@Fp.kind("multi-step", 3, [("y", 3, 1, 2), ("y", -2, 2, -3), ("x", 1, -2, 1)])
def _(ax, u, w, p):
    """(o - u)^2 = 4p (ax - w): the squared variable is o."""
    o = "x" if ax == "y" else "y"
    e = poly((1, f"{o}^2"), (-2 * u, o), (-4 * p, ax), (u * u + 4 * p * w, ""))
    at = lambda a, b: f"${pt(a, b) if ax == 'y' else pt(b, a)}$"
    return P(f"${e}$ параболын фокусын координатыг олоорой.", f"Find the coordinates of the focus of the parabola ${e}$.",
             at(u, w + p), [(at(u, w), "arith", ("Энэ нь орой. Фокус оройгоос $p$ зайд байна.", "That is the vertex. The focus is $p$ away from it.")), (at(u, w - p), "wrong-side", ("Фокус параболын нээгдэх талд байна. Тэмдгийг шалгаарай.", "The focus is on the side towards which the parabola opens. Check the sign.")), (at(u, w + 4 * p), "four-p", ("Оройгоос $4p$ зайд тавьжээ. Фокус $p$ зайд байна.", "It was placed $4p$ from the vertex. The focus is at the distance $p$.")), (at(-u, -w + p), "centre-sign", ("Оройн координатын тэмдгийг алджээ.", "The signs of the vertex are wrong."))],
             (f"${bx(u, o)} = {rat(4*p)}({ax} {sg(-w)})$. Орой {at(u, w)}, $p = {p}$, фокус {at(u, w+p)}.", f"${bx(u, o)} = {rat(4*p)}({ax} {sg(-w)})$. The vertex is {at(u, w)} and $p = {p}$, so the focus is {at(u, w+p)}."),
             (f"${o}$-тэй гишүүдийг бүтэн квадрат болгож, үлдсэнийг нь нөгөө талд гаргаарай.", f"Complete the square in ${o}$ and move the rest to the other side."), [f"Eq(expand((x-({u}))**2 - 4*({p})*(y-({w})) - (x**2 + ({-2*u})*x + ({-4*p})*y + ({u*u+4*p*w}))), 0)"])


@Fp.kind("explain", 3, [(2, 3), (3, -1), (4, 2)])
def _(s, b):
    e = f"{s*s}x^2 - (y {sg(-b)})^2 = 0"
    two = lambda p, q, r, t: f"$y = {lin(p, q)}$, $y = {lin(r, t)}$"
    return P(f"${e}$ тэгшитгэл гипербол биш, хоёр шулуун өгнө. Хоёр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The equation ${e}$ does not give a hyperbola but two straight lines. Write the equations of both lines in the form $y = mx + b$.",
             two(s, b, -s, b), [(f"$y = {lin(s, b)}$", "one-of-two", ("Нэг шулууныг орхижээ. Квадрат язгуур хоёр тэмдэгтэй.", "One line is missing. A square root has two signs.")), (two(s, -b, -s, -b), "centre-sign", ("Сул гишүүний тэмдгийг алджээ.", "The sign of the constant is wrong.")), (two(s * s, b, -s * s, b), "no-root", ("Коэффициентээс язгуур гаргаагүй байна.", "The root of the coefficient was not taken."))],
             (f"$(y {sg(-b)})^2 = {s*s}x^2$, $y {sg(-b)} = \\pm {s}x$.",) * 2,
             ("Зүүн талыг квадратуудын ялгаврын томьёогоор үржигдэхүүн болгон задлаарай.", "Factor the left-hand side as a difference of squares."), [f"Eq(expand({s*s}*x**2 - (({s})*x + ({b}) - ({b}))**2), 0)", f"Eq(expand({s*s}*x**2 - ((-{s})*x + ({b}) - ({b}))**2), 0)"])


@Fp.kind("open", 3, [(1, 4, 3, -1), (1, 3, -2, 1), (2, 1, 1, -5)])
def _(u, v, h, k):
    none = ("ийм цэг байхгүй", "there are no such points")
    return P(f"${gen(u, v, h, k, 0)}$ тэгшитгэлийг хангах бүх $(x,\\ y)$ цэгийг олоорой. Ийм цэг байхгүй бол тэгж бичээрэй.", f"Find all points $(x,\\ y)$ that satisfy ${gen(u, v, h, k, 0)}$. If there are none, say so.",
             f"${pt(h, k)}$", [(none, "arith", ("Хоёр квадрат хоёулаа тэг байж болно. Тэр үед тэнцэтгэл биелнэ.", "Both squares can be zero at the same time, and then the equality holds.")), (f"${pt(-h, -k)}$", "centre-sign", ("Координатын тэмдгийг алджээ. Орлуулж шалгаарай.", "The signs of the coordinates are wrong. Check by substituting.")), (f"${pt(-2*u*h, -2*v*k)}$", "arith", ("Эдгээр нь $x$ ба $y$-ийн коэффициентүүд. Бүтэн квадрат ялгаарай.", "Those are the coefficients of $x$ and $y$. Complete the squares."))],
             (f"${u if u != 1 else ''}{bx(h)} + {v if v != 1 else ''}{bx(k, 'y')} = 0$. Нийлбэр тэг байхын тулд квадрат бүр тэг байх ёстой.", f"${u if u != 1 else ''}{bx(h)} + {v if v != 1 else ''}{bx(k, 'y')} = 0$. The sum is zero only when each square is zero."),
             ("Бүтэн квадрат ялгаад баруун талд ямар тоо үлдэхийг хараарай.", "Complete the squares and see what number is left on the right."), [same(u, v, h, k, 0)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Тодорхойлолтоос загвар руу", "From definitions to models"),
         ("Зайн тухай өгүүлбэр муруйг заана. Координатын эхийг тохиромжтой байрлуулаарай.", "The story about distances names the curve. Place the origin where it helps."),
         ("Өгүүлбэрээс муруйг таньж, тэгшитгэлийг нь зохиож, асуултад тоогоор хариулах.", "Recognise the curve in a story, set up its equation and answer with a number."),
         ("Нэг цэг: тойрог. Цэг ба шулуун: парабол. Нийлбэр: эллипс. Ялгавар: гипербол.", "One point: circle. A point and a line: parabola. A sum: ellipse. A difference: hyperbola."))


@G.kind("recall", 1, [("E",), ("H",), ("P",)])
def _(w):
    st = {"E": ("Хоёр мод бие биеэсээ $8$ м зайтай. Сараа хоёр мод хүртэлх зайнуудынхаа нийлбэрийг үргэлж $12$ м байлгаж алхана. Түүний зам ямар муруй вэ? Нэрийг нь бичээрэй.",
                "Two trees are $8$ m apart. Saraa walks so that her distances from the two trees always add up to $12$ m. What curve is her path? Write its name."),
          "H": ("Бат ба Дорж бие биеэсээ $2000$ м зайтай. Аянга буухад Бат тэнгэрийн дууг Доржоос яг $3$ секундын өмнө сонсов. Дууны хурд $330$ м/с. Аянга буусан байж болох цэгүүд ямар муруйн салаа дээр орших вэ? Нэрийг нь бичээрэй.",
                "Bat and Dorj are $2000$ m apart. When lightning strikes, Bat hears the thunder exactly $3$ seconds before Dorj. The speed of sound is $330$ m/s. The possible points of the strike lie on a branch of what curve? Write its name."),
          "P": ("Робот гэрлийн шон ба шулуун ханаас үргэлж тэнцүү зайтай байхаар явна. Шон хананаас $4$ м зайд байна. Роботын зам ямар муруй вэ? Нэрийг нь бичээрэй.",
                "A robot moves so that it is always equally far from a lamp post and a straight wall. The post is $4$ m from the wall. What curve is its path? Write its name.")}[w]
    own = {"C": ("Тойрогт зөвхөн нэг цэг хүртэлх зай тогтмол байна.", "For a circle the distance from one single point is constant."), "E": ("Эллипст хоёр цэг хүртэлх зайн нийлбэр тогтмол байна.", "For an ellipse the sum of the distances from two points is constant."),
           "H": ("Гиперболд хоёр цэг хүртэлх зайн ялгавар тогтмол байна.", "For a hyperbola the difference of the distances from two points is constant."), "P": ("Параболд нэг цэг ба нэг шулуун хүртэлх зай тэнцүү байна.", "For a parabola the distances from one point and one line are equal.")}
    ck = {"E": ["12 > 8"], "H": ["Eq(3*330, 990)", "990 < 2000"], "P": ["Eq(expand(x**2 + (y-2)**2 - (y+2)**2 - (x**2 - 8*y)), 0)"]}[w]
    why = {"E": ("Хоёр цэг хүртэлх зайн нийлбэр тогтмол, $12 > 8$. Энэ бол эллипс.", "The sum of the distances from two points is constant and $12 > 8$. This is an ellipse."),
           "H": ("Хоёр хүн хүртэлх зайн ялгавар тогтмол: $3 \\cdot 330 = 990$ м, $990 < 2000$. Энэ бол гипербол.", "The difference of the distances from the two people is constant: $3 \\cdot 330 = 990$ m, and $990 < 2000$. This is a hyperbola."),
           "P": ("Шон бол фокус, хана бол директрис. Энэ бол парабол.", "The post is the focus and the wall is the directrix. This is a parabola.")}[w]
    return P(*st, G_[w], [(G_[k], "arith", own[k]) for k in "CPEH" if k != w], why, ("Ямар зайнууд тогтмол эсвэл тэнцүү байгааг нэг өгүүлбэрээр хэлээрэй.", "Say in one sentence what distances are constant or equal."), ck)


@G.kind("multi-step", 3, [("x", 6, 2), ("y", 8, 3), ("x", -9, 2)])
def _(ax, d, k):
    q = k * k - 1
    c, r = Q(k * k * d, q), abs(Q(k * d, q))
    C_ = lambda t, r2: f"${ci(t, 0, r2) if ax == 'x' else ci(0, t, r2)}$"
    Bp = pt(d, 0) if ax == "x" else pt(0, d)
    return P(f"$O(0,\\ 0)$ ба $B{Bp}$ цэгүүд өгчээ. $PO = {k} \\cdot PB$ байх бүх $P$ цэг тойрог үүсгэнэ. Энэ тойргийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.", f"The points $O(0,\\ 0)$ and $B{Bp}$ are given. All points $P$ with $PO = {k} \\cdot PB$ form a circle. Write the equation of this circle in standard form.",
             C_(c, r * r), [(C_(Q(k * d, k - 1), Q(k * d * d, (k - 1) ** 2)), "not-squared", (f"Зайг квадрат зэрэгт дэвшүүлэхэд ${k}$ бас квадрат зэрэгт дэвшинэ.", f"When the distances are squared, the factor ${k}$ is squared too.")), (C_(-c, r * r), "centre-sign"), (C_(c, r), "r-not-squared")],
             (f"$PO^2 = {k*k} \\cdot PB^2$: $x^2 + y^2 = {k*k}({ci(d, 0, 0)[:-4] if ax == 'x' else ci(0, d, 0)[:-4]})$. Бүтэн квадрат ялгавал төв ${pt(c, 0) if ax == 'x' else pt(0, c)}$, $r^2 = {rat(r*r)}$.", f"$PO^2 = {k*k} \\cdot PB^2$: $x^2 + y^2 = {k*k}({ci(d, 0, 0)[:-4] if ax == 'x' else ci(0, d, 0)[:-4]})$. Completing the square gives the centre ${pt(c, 0) if ax == 'x' else pt(0, c)}$ and $r^2 = {rat(r*r)}$."),
             ("Нөхцөлийг квадрат зэрэгт дэвшүүлээд зайн томьёогоор бичээрэй.", "Square the condition and write it with the distance formula."), [f"Eq(expand((x**2 + y**2 - {k*k}*((x-({d}))**2 + y**2)) + {q}*((x-({c}))**2 + y**2 - {S(r*r)})), 0)"])


@G.kind("modelling", 3, [(800, 4400), (350, 4850), (600, 6600)])
def _(u, v):
    r1, r2 = 6400 + u, 6400 + v
    a, c = Q(r1 + r2, 2), Q(r2 - r1, 2)
    e = c / a
    d = lambda t: f"{float(t):g}"
    assert Q(d(e)) == e
    return P(f"Дагуулын зам эллипс бөгөөд Дэлхийн төв нэг фокус дээр нь байна. Дагуул газрын гадаргаас хамгийн багадаа ${u}$ км, хамгийн ихдээ ${v}$ км өндөрт нисдэг. Дэлхийн радиусыг $6400$ км гэж авна. Замын эксцентриситетийг аравтын бутархайгаар бичээрэй.",
             f"A satellite moves on an ellipse with the centre of the Earth at one focus. Its height above the surface is least ${u}$ km and greatest ${v}$ km. Take the radius of the Earth as $6400$ km. Write the eccentricity of the orbit as a decimal.",
             f"${d(e)}$", [(f"${rat(Q(v-u, v+u))}$", "arith", ("Зайг Дэлхийн гадаргаас биш, төвөөс нь хэмжинэ. Радиусыг нэмээгүй байна.", "Distances are measured from the centre of the Earth, not from the surface. The radius was not added.")), (f"${d(e/2)}$", "half", ("Хоёр зайн нийлбэр $2a$, ялгавар $2c$. Тэдний нэгийг нь л хагасалжээ.", "The two distances add up to $2a$ and differ by $2c$. Only one of these was halved.")), (f"${rat(Q(r1, r2))}$", "arith", ("Энэ нь хамгийн бага ба хамгийн их зайн харьцаа. $e = \\frac{c}{a}$.", "That is the ratio of the least and the greatest distance. $e = \\frac{c}{a}$."))],
             (f"$a - c = {r1}$, $a + c = {r2}$. Эндээс $a = {a}$, $c = {c}$, $e = \\frac{{{c}}}{{{a}}} = {d(e)}$.", f"$a - c = {r1}$ and $a + c = {r2}$. Hence $a = {a}$, $c = {c}$ and $e = \\frac{{{c}}}{{{a}}} = {d(e)}$."),
             ("Фокус хүртэлх хамгийн бага зай $a - c$, хамгийн их зай $a + c$.", "The least distance from the focus is $a - c$ and the greatest is $a + c$."), [f"Eq(({v}-{u})/2/((2*6400+{u}+{v})/2), {S(e)})"])


@G.kind("figure", 2, [(20, 6, 8), (10, 3, 3), (30, 8, 12)])
def _(w, b, x):
    a = w // 2
    q = math.isqrt(a * a - x * x)
    v = Q(b * q, a)
    assert q * q == a * a - x * x and a != b
    s = 5 / a
    p, _o = oval(a * s, b * s, half=True)
    ids = list(p)
    p.update(O=(0, 0), M=(x * s, 0), T=(x * s, float(v) * s), H=(0, b * s))
    p["l"], p["r"] = p.pop(ids[-1]), p.pop(ids[0])
    ch = ["r", *ids[1:-1], "l"]
    fg = tuple(geo_fig(p, [*[seg(i, j) for i, j in zip(ch, ch[1:])], seg("l", "r"), seg("O", "H", f"{b} {MT[i]}", dashed=True), seg("M", "T", "h"), seg("O", "M", f"{x} {MT[i]}", bare=True)], height=150) for i in (0, 1))
    dc = lambda t: f"{float(t):g}"
    return P(f"Гүүрний нуман хэсэг хагас эллипс хэлбэртэй, суурийн өргөн ${w}$ м. Нумын хамгийн их өндрийг зурагт өгчээ. $h$ өндрийг суурийн дундаас ${x}$ м зайд хэмжсэн. $h$-ийг метрээр, аравтын бутархайгаар бичээрэй.", f"The arch of a bridge is half an ellipse, ${w}$ m wide at its base. Its greatest height is in the figure. The height $h$ is measured ${x}$ m from the middle of the base. Find $h$ in metres, as a decimal.",
             un(dc(v), MT), [(un(dc(b * (1 - Q(x, a))), MT), "arith", ("Нумыг шулуун хэрчмээр сольжээ. Нумын өндөр жигд буурахгүй.", "The arch was replaced by a straight line. The height does not fall linearly.")), (un(dc(b * (1 - Q(x * x, a * a))), MT), "no-root", ("Язгуур гаргаагүй байна. Ингэвэл эллипс биш, парабол гарна.", "The root was not taken. That would be a parabola, not an ellipse.")), (un(dc(Q(b * x, a)), MT), "arith", ("Энэ нь $\\frac{bx}{a}$. $x$-ийг эллипсийн тэгшитгэлд орлуулах хэрэгтэй.", "That is $\\frac{bx}{a}$. Put $x$ into the equation of the ellipse."))],
             (f"${el(a*a, b*b)}$. $x = {x}$ үед $y^2 = {b*b}\\left(1 - \\frac{{{x*x}}}{{{a*a}}}\\right)$, $h = {dc(v)}$ м.", f"${el(a*a, b*b)}$. At $x = {x}$, $y^2 = {b*b}\\left(1 - \\frac{{{x*x}}}{{{a*a}}}\\right)$, so $h = {dc(v)}$ m."),
             ("Координатын эхийг суурийн дунд авч, эллипсийн тэгшитгэлийг бичээрэй.", "Put the origin at the middle of the base and write the equation of the ellipse."), [f"Eq(Rational({x*x},{a*a}) + ({S(v)})**2/{b*b}, 1)"], fig=fg)


@G.kind("modelling", 3, [(50, 30, 30, "B"), (65, 25, 45, "B"), (100, 60, 60, "A")])
def _(c, a, y, near):
    b = math.isqrt(c * c - a * a)
    x = a * sp.sqrt(1 + Q(y * y, b * b))
    assert b * b == c * c - a * a and x.is_Rational
    x = x if near == "B" else -x
    d = lambda t: f"{float(t):g}"
    far = "A" if near == "B" else "B"
    sgn = 1 if near == "B" else -1
    cs = {"A": ("$A$", "$A$"), "B": ("$B$", "$B$")}
    return P(f"$A{pt(-c, 0)}$ ба $B{pt(c, 0)}$ цэгүүдэд радио станц байрлана. Нэг нэгж нь $1$ км. Хөлөг онгоц ${near}$ станцад ${far}$ станцаас ${2*a}$ км-ээр ойр байна. Хөлөг онгоцны $y$ координат ${y}$. $x$ координатыг нь аравтын бутархайгаар олоорой." if d(x) != str(x) else f"$A{pt(-c, 0)}$ ба $B{pt(c, 0)}$ цэгүүдэд радио станц байрлана. Нэг нэгж нь $1$ км. Хөлөг онгоц ${near}$ станцад ${far}$ станцаас ${2*a}$ км-ээр ойр байна. Хөлөг онгоцны $y$ координат ${y}$. $x$ координатыг нь олоорой.",
             f"Radio stations stand at $A{pt(-c, 0)}$ and $B{pt(c, 0)}$. One unit is $1$ km. A ship is ${2*a}$ km closer to ${near}$ than to ${far}$. Its $y$-coordinate is ${y}$. Find its $x$-coordinate" + (" as a decimal." if d(x) != str(x) else "."),
             f"${d(x)}$", [(f"${d(-x)}$", "wrong-side", (f"Энэ нь нөгөө салаан дээрх цэг. Хөлөг ${near}$ станцад илүү ойр.", f"That point is on the other branch. The ship is closer to ${near}$.")), (f"${sgn*a}$", "arith", ("Энэ нь оройн $x$ координат. Хөлөг онгоц $x$ тэнхлэг дээр биш.", "That is the $x$-coordinate of the vertex. The ship is not on the $x$-axis.")), (f"${sgn*c}$", "arith", ("Энэ нь станцын $x$ координат.", "That is the $x$-coordinate of the station.")), (f"${sgn*2*a}$", "full-axis")],
             (f"$2a = {2*a}$, $c = {c}$, $b^2 = {c*c} - {a*a} = {b*b}$. ${el(a*a, b*b, s='-')}$, $y = {y}$ үед $x^2 = {rat(x*x)}$. Хөлөг ${near}$ станцад ойр тул $x = {d(x)}$.", f"$2a = {2*a}$, $c = {c}$ and $b^2 = {c*c} - {a*a} = {b*b}$. In ${el(a*a, b*b, s='-')}$, $y = {y}$ gives $x^2 = {rat(x*x)}$. The ship is closer to ${near}$, so $x = {d(x)}$."),
             ("Хоёр станц хүртэлх зайн ялгавар тогтмол. Станцууд ямар муруйн фокусууд вэ?", "The difference of the distances is constant. The stations are the foci of what curve?"), [f"Eq(Abs(sqrt(({S(x)}+{c})**2 + {y}**2) - sqrt(({S(x)}-{c})**2 + {y}**2)), {2*a})", f"{S(x)} {'>' if near == 'B' else '<'} 0"])


@G.kind("modelling", 3, [(30, 50, 80, 45), (24, 40, 64, 20), (30, 34, 32, 25)])
def _(a, R0, down, up):
    b2 = Q(down * down) / (Q(R0 * R0, a * a) - 1)
    b = sp.sqrt(b2)
    v = 2 * a * sp.sqrt(1 + Q(up * up) / b2)
    assert b.is_Integer and v.is_Rational
    li = 2 * (a + Q(R0 - a, down) * up)
    return P(f"Цахилгаан станцын хөргөх цамхгийн босоо огтлолын хажуу шугам гипербол юм. Хамгийн нарийн хэсгийн диаметр ${2*a}$ м. Түүнээс ${down}$ м доор диаметр нь ${2*R0}$ м. Хамгийн нарийн хэсгээс ${up}$ м дээр диаметр нь хэдэн метр вэ?",
             f"The sides of a cooling tower of a power station form a hyperbola in the vertical cross-section. At its narrowest the tower is ${2*a}$ m across. At ${down}$ m below that level it is ${2*R0}$ m across. How many metres across is it ${up}$ m above the narrowest level?",
             un(v, MT), [(un(f"{float(v/2):g}", MT), "half", ("Энэ нь радиус. Диаметрийг асуусан.", "That is the radius. The question asks for the diameter.")), (un(2 * a, MT), "arith", ("Энэ нь хамгийн нарийн хэсгийн диаметр. Дээшлэх тусам цамхаг дахин өргөсөнө.", "That is the narrowest diameter. Higher up the tower becomes wider again.")), (un(f"{float(li):g}", MT), "arith", ("Хажуу шугамыг шулуун гэж үзжээ. Гиперболын тэгшитгэлийг хэрэглээрэй.", "The side was treated as a straight line. Use the equation of the hyperbola."))],
             (f"$a = {a}$. ${pt(R0, -down)}$ цэгээс $b = {b}$. $y = {up}$ үед $x^2 = {a*a}\\left(1 + \\frac{{{up*up}}}{{{b2}}}\\right)$, $2x = {L(v)}$ м.", f"$a = {a}$. The point ${pt(R0, -down)}$ gives $b = {b}$. At $y = {up}$, $x^2 = {a*a}\\left(1 + \\frac{{{up*up}}}{{{b2}}}\\right)$, so $2x = {L(v)}$ m."),
             ("Координатын эхийг хамгийн нарийн хэсгийн төвд авбал $a$ хэд вэ?", "Put the origin at the centre of the narrowest level. What is $a$?"), [f"Eq(Rational({R0**2},{a*a}) - Rational({down**2},{b2}), 1)", f"Eq(({S(v)}/2)**2/{a*a} - Rational({up**2},{b2}), 1)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Фокусын чанар, уламжлал, огтлолцлын цэг, талбайг хослуулж хэрэглэнэ.", "Combine focal properties, derivatives, points of intersection and areas."),
         ("Конусын огтлолын чанарыг өмнөх сэдвүүдтэй холбож, хэд хэдэн алхмаар бодох.", "Join the properties of conics with earlier topics in problems of several steps."),
         ("Координат урт болох бол эхлээд тодорхойлолтыг, өөрөөр хэлбэл фокус хүртэлх зайг хэрэглээрэй.", "When coordinates get long, try the definition first: the distances to the foci."))


@H.kind("compare", 2, [("n",), ("s",), ("a",)])
def _(w):
    T = {"n": ("«Гипербол өөрийн асимптоттой ерөнхий цэгтэй».", "“A hyperbola has a point in common with its asymptote.”"),
         "s": ("«Эллипстэй ижил төвтэй тойрог уг эллипсийг яг $4$ цэгт огтолно».", "“A circle with the same centre as an ellipse meets the ellipse at exactly $4$ points.”"),
         "a": ("«Параболын бүх цэгээс директристэй хамгийн ойр нь орой юм».", "“Of all the points of a parabola, the vertex is the closest to the directrix.”")}[w]
    A_ = {"a": ("үргэлж үнэн", "always true"), "s": ("заримдаа үнэн", "sometimes true"), "n": ("хэзээ ч үнэн биш", "never true")}
    only = ("зөвхөн $p = 1$ үед үнэн", "only true when $p = 1$") if w == "a" else ("зөвхөн $a = b$ үед үнэн", "only true when $a = b$")
    why = {"n": ("Асимптот дээр $\\frac{x^2}{a^2} - \\frac{y^2}{b^2} = 0$, гипербол дээр энэ нь $1$. Хоёулаа зэрэг биелэхгүй.", "On an asymptote $\\frac{x^2}{a^2} - \\frac{y^2}{b^2} = 0$, on the hyperbola it is $1$. Both cannot hold at once."),
           "s": ("Радиус $b$ ба $a$-ийн хооронд байвал $4$ цэг, $a$-аас их бол нэг ч цэг байхгүй.", "If the radius is between $b$ and $a$ there are $4$ points; if it is greater than $a$ there are none."),
           "a": ("$x^2 = 4py$, $p > 0$ гэе. Директрис хүртэлх зай $y + p$, $y \\ge 0$. Энэ зай зөвхөн оройд, $y = 0$ үед хамгийн бага.", "Take $x^2 = 4py$ with $p > 0$. The distance to the directrix is $y + p$, and $y \\ge 0$. It is least only at the vertex, where $y = 0$.")}[w]
    fb = {"n": ("Хоёр тэгшитгэлийн зүүн тал ижил. Баруун талыг нь жишээрэй.", "The two equations have the same left-hand side. Compare the right-hand sides."),
          "s": ("Маш бага, дунд, маш их радиустай гурван тойрог зураад үзээрэй.", "Sketch three circles: with a very small, a medium and a very large radius."),
          "a": ("$x^2 = 4py$ параболын $y$ ямар утгууд авах вэ?", "What values does $y$ take on the parabola $x^2 = 4py$?")}[w]
    ck = {"n": ["Ne(0, 1)"], "s": ["Rational(16-9, 1)/(1 - Rational(9,25)) < 16", "Rational(36-9, 1)/(1 - Rational(9,25)) > 25"], "a": ["Eq(solveset(x**2/8 + 2 < 2, x, Reals), EmptySet)"]}[w]
    return P(f"{T[0]} Энэ өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"{T[1]} Is this always, sometimes or never true?", A_[w],
             [(A_[k], "arith", fb) for k in "asn" if k != w] + [(only, "arith", fb)], why, fb, ck)


@H.kind("multi-step", 3, [(18, 8, 3, 2), (20, 5, 4, 1), (12, 24, 2, 4)])
def _(A2, B2, x, y):
    assert Q(x * x, A2) + Q(y * y, B2) == 1
    v = 4 * x * y
    return P(f"${el(A2, B2)}$ эллипс ба $x^2 + y^2 = {x*x+y*y}$ тойрог дөрвөн цэгт огтлолцоно. Эдгээр цэгт оройтой тэгш өнцөгтийн талбайг олоорой.", f"The ellipse ${el(A2, B2)}$ and the circle $x^2 + y^2 = {x*x+y*y}$ meet at four points. Find the area of the rectangle with its corners at these points.",
             f"${v}$", [(f"${x*y}$", "arith", ("Энэ нь зөвхөн нэг мөчид байгаа хэсгийн талбай.", "That is the area of the part in one quadrant only.")), (f"${2*x*y}$", "half", ("Тэгш өнцөгтийн тал бүр координатаас хоёр дахин урт.", "Each side of the rectangle is twice as long as the coordinate.")), (f"${4*x*x*y*y}$", "no-root", ("Координатын квадратуудыг үржүүлжээ. Эхлээд язгуур гаргана.", "The squares of the coordinates were multiplied. Take the roots first.")), (f"${4*(x+y)}$", "arith", ("Энэ нь периметр.", "That is the perimeter."))],
             (f"Системээс $x^2 = {x*x}$, $y^2 = {y*y}$. Талууд ${2*x}$ ба ${2*y}$, талбай ${v}$.", f"The system gives $x^2 = {x*x}$ and $y^2 = {y*y}$. The sides are ${2*x}$ and ${2*y}$, and the area is ${v}$."),
             ("$x^2$ ба $y^2$-ыг шинэ хоёр үл мэдэгдэгч гэж үзээрэй.", "Treat $x^2$ and $y^2$ as two new unknowns."), [f"Eq(Rational({x*x},{A2}) + Rational({y*y},{B2}), 1)", f"Eq({x}**2 + {y}**2, {x*x+y*y})", f"Eq((2*{x})*(2*{y}), {v})"])


@H.kind("multi-step", 3, [(2, 4), (4, 6), (12, -12)])
def _(c, x):
    p, y = Q(c, 4), Q(x * x, c)
    s = Q(2 * x, c)
    v = (p + y) * abs(x) / 2
    assert y - s * x == -y
    return P(f"$x^2 = {c}y$ параболын фокус $F$. ${pt(x, y)}$ координаттай $P$ цэгт татсан шүргэгч $y$ тэнхлэгийг $T$ цэгт огтолно. $FPT$ гурвалжны талбайг олоорой.", f"$F$ is the focus of the parabola $x^2 = {c}y$. The tangent at the point $P$ with coordinates ${pt(x, y)}$ meets the $y$-axis at $T$. Find the area of triangle $FPT$.",
             f"${rat(v)}$", [(f"${rat(2*v)}$", "double", ("Гурвалжны талбайн томьёоны $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of a triangle was forgotten.")), (f"${rat((p+y)*y/2)}$", "swap-xy", ("Өндрийг буруу авчээ. $FT$ суурь босоо тул өндөр нь $P$ цэгийн $x$ координатаар хэмжигдэнэ.", "The height is wrong. The base $FT$ is vertical, so the height is measured by the $x$-coordinate of $P$.")), (f"${rat(p*abs(x)/2)}$", "arith", ("$T$ цэгийг координатын эхэд авчээ. Шүргэгчийн тэгшитгэлийг бичээрэй.", "$T$ was taken at the origin. Write the equation of the tangent.")), (f"${rat(y*abs(x)/2)}$", "arith", ("$F$ цэгийг координатын эхэд авчээ. Фокус $(0,\\ p)$ цэг.", "$F$ was taken at the origin. The focus is $(0,\\ p)$."))],
             (f"$y' = {lin(Q(2, c), 0)}$, налалт ${rat(s)}$, $T{pt(0, -y)}$. $F{pt(0, p)}$, $FT = {rat(p+y)}$. Талбай $\\frac{{1}}{{2}} \\cdot {rat(p+y)} \\cdot {abs(x)} = {rat(v)}$.", f"$y' = {lin(Q(2, c), 0)}$, the slope is ${rat(s)}$ and $T{pt(0, -y)}$. With $F{pt(0, p)}$, $FT = {rat(p+y)}$. The area is $\\frac{{1}}{{2}} \\cdot {rat(p+y)} \\cdot {abs(x)} = {rat(v)}$."),
             ("$FT$-г суурь гэж авбал өндөр нь $P$ цэгийн ямар координат вэ?", "Take $FT$ as the base. What coordinate of $P$ gives the height?"), [f"Eq({S(y)} - diff(x**2/{c}, x).subs(x, {x})*({x}), {S(-y)})", f"Eq(({S(p)} + {S(y)})*Abs({x})/2, {S(v)})"])


@H.kind("modelling", 3, [(8, 8), (4, 6), (12, -4)])
def _(c, x):
    p, y = Q(c, 4), Q(x * x, c)
    s = (y - p) / x
    t = Q(2 * x, c)
    return P(f"Огтлол нь $x^2 = {c}y$ парабол байх толинд $x = {x}$ шулуун дагуу дээрээс туяа тусав. Парабол дээр ойсон туяаг агуулах шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"A mirror has the parabola $x^2 = {c}y$ as its cross-section. A ray comes down along the line $x = {x}$ and is reflected at the parabola. Write the equation of the line that contains the reflected ray in the form $y = mx + b$.",
             ln(s, p), [(ln(t, -y), "arith", ("Энэ нь туяа туссан цэгт татсан шүргэгч.", "That is the tangent at the point where the ray lands.")), (ln(-s, p), "arith", ("Налалтын тэмдгийг алджээ. Шулуун туяа туссан цэгийг дайрах ёстой.", "The sign of the slope is wrong. The line has to pass through the point where the ray lands.")), (ln((y - 4 * p) / x, 4 * p), "four-p", ("Фокусыг $(0,\\ 4p)$ цэгт авчээ. Фокус нь $(0,\\ p)$.", "The focus was taken at $(0,\\ 4p)$. It is at $(0,\\ p)$.")), (ln(1 / s, p), "arith", ("Налалт урвуу байна. $y$-ийн өөрчлөлтийг $x$-ийн өөрчлөлтөд хуваана.", "The slope is upside down. Divide the change in $y$ by the change in $x$."))],
             (f"Туяа ${pt(x, y)}$ цэгт тусаж, ойгоод $F{pt(0, p)}$ фокусыг дайрна. Налалт ${rat(s)}$.", f"The ray lands at ${pt(x, y)}$ and is reflected through the focus $F{pt(0, p)}$. The slope is ${rat(s)}$."),
             ("Тэнхлэгтэй параллель туяа ойгоод ямар цэгийг дайрдаг вэ?", "Through what point does a ray parallel to the axis pass after reflection?"), [f"Eq({S(s)}*({x}) + {S(p)}, Rational({x*x},{c}))", f"Eq(4*{S(p)}, {c})"])


@H.kind("figure", 3, [(25, 9), (49, 20), (100, 36)])
def _(A2, B2):
    c2 = A2 - B2
    assert c2 >= B2
    a, b, c = math.sqrt(A2), math.sqrt(B2), math.sqrt(c2)
    y = B2 / c
    x = math.sqrt(c2 - y * y)
    s = 4.5 / a
    p, o = oval(a * s, b * s)
    p.update({"F₁": (-c * s, 0), "F₂": (c * s, 0), "P": (x * s, y * s)})
    ai = math.isqrt(A2)
    return P(f"$P$ цэг ${el(A2, B2)}$ эллипс дээр оршино. $F_1$, $F_2$ нь фокусууд, $\\angle F_1PF_2 = 90^\\circ$. $F_1PF_2$ гурвалжны талбайг олоорой.", f"The point $P$ lies on the ellipse ${el(A2, B2)}$ with foci $F_1$ and $F_2$, and $\\angle F_1PF_2 = 90^\\circ$. Find the area of triangle $F_1PF_2$.",
             f"${B2}$", [(f"${2*B2}$", "double", ("Энэ нь катетуудын үржвэр. Талбай түүний хагас.", "That is the product of the legs. The area is half of it.")), (m(sp.sqrt(c2 * B2)), "arith", ("$P$-г бага тэнхлэгийн төгсгөлд авчээ. Тэнд өнцөг тэгш биш.", "$P$ was taken at an end of the minor axis, where the angle is not a right angle.")), (f"${4*B2}$", "arith", ("Энэ нь катетуудын үржвэрээс хоёр дахин их. Талбай нь үржвэрийн хагас.", "That is twice the product of the legs. The area is half of the product."))],
             (f"Катетуудыг $m$ ба $n$ гэе. $m + n = {2*ai}$, $m^2 + n^2 = 4c^2 = {4*c2}$. $2mn = {4*A2} - {4*c2} = {4*B2}$, талбай $\\frac{{mn}}{{2}} = {B2}$.", f"Let the legs be $m$ and $n$: $m + n = {2*ai}$ and $m^2 + n^2 = 4c^2 = {4*c2}$. $2mn = {4*A2} - {4*c2} = {4*B2}$, so the area is $\\frac{{mn}}{{2}} = {B2}$."),
             ("$PF_1 + PF_2$ нийлбэрийг квадрат зэрэгт дэвшүүлж, Пифагорын теоремтой хослуулаарай.", "Square the sum $PF_1 + PF_2$ and combine it with the theorem of Pythagoras."), [f"Eq(((2*sqrt({A2}))**2 - 4*({A2}-{B2}))/4, {B2})", f"{c2} >= {B2}"],
             fig=geo_fig(p, [o, seg("F₁", "P"), seg("P", "F₂"), seg("F₁", "F₂"), ang("P", "F₁", "F₂", right=True)], show=("P", "F₁", "F₂"), height=180))


@H.kind("reverse", 3, [(16, 9, (1, 1)), (9, 13, (2, 1)), (20, 4, (1, 2))])
def _(A2, B2, g):
    g = Q(*g)
    k2 = A2 * g * g + B2
    k = int(sp.sqrt(k2))
    assert k * k == k2
    two = lambda t: f"$k = -{L(t)},\\ k = {L(t)}$"
    gx = lin(g, 0)
    return P(f"$y = {gx} + k$ шулуун ${el(A2, B2)}$ эллипсийг шүргэнэ. $k$-гийн бүх утгыг олоорой.", f"The line $y = {gx} + k$ is tangent to the ellipse ${el(A2, B2)}$. Find every value of $k$.",
             two(k), [(f"$k = {k}$", "one-of-two", ("Ижил налалттай хоёр шүргэгч бий.", "There are two tangents with this slope.")), (two(k * k), "no-root", ("$k$-гийн оронд $k^2$-ыг авчээ. Язгуур гаргах үлджээ.", "$k^2$ was used in place of $k$. The root still has to be taken.")), (two(sp.sqrt(B2)), "arith", ("Энэ нь эллипс $y$ тэнхлэгийг огтлох цэгийн координат. Налуу шүргэгч $y$ тэнхлэгийг өөр цэгт огтолно.", "That is where the ellipse meets the $y$-axis. A slanted tangent meets the $y$-axis somewhere else."))],
             (f"Орлуулахад гарах квадрат тэгшитгэл нэг шийдтэй байна. Дискриминантыг тэгтэй тэнцүүлбэл $k^2 = {A2} \\cdot {rat(g*g)} + {B2} = {k*k}$." if g != 1 else f"Орлуулахад гарах квадрат тэгшитгэл нэг шийдтэй байна. Дискриминантыг тэгтэй тэнцүүлбэл $k^2 = {A2} + {B2} = {k*k}$.", f"The quadratic equation after substituting has one root. Setting the discriminant to zero gives $k^2 = {A2} \\cdot {rat(g*g)} + {B2} = {k*k}$." if g != 1 else f"The quadratic equation after substituting has one root. Setting the discriminant to zero gives $k^2 = {A2} + {B2} = {k*k}$."),
             ("Шүргэгч эллипстэй ганц ерөнхий цэгтэй. Орлуулаад дискриминантыг бичээрэй.", "A tangent has one common point with the ellipse. Substitute and write the discriminant."), [f"Eq(discriminant({B2}*x**2 + {A2}*({S(g)}*x + {k})**2 - {A2*B2}, x), 0)", f"Eq(discriminant({B2}*x**2 + {A2}*({S(g)}*x - {k})**2 - {A2*B2}, x), 0)"])


@H.kind("multi-step", 3, [(12,), (4,), (24,)])
def _(c):
    p = Q(c, 4)
    v = 8 * p * p / 3
    return P(f"$x^2 = {c}y$ параболын фокусыг дайруулж директристэй нь параллель шулуун татав. Энэ шулуун ба параболоор хүрээлэгдсэн дүрсийн талбайг олоорой.", f"A line parallel to the directrix is drawn through the focus of the parabola $x^2 = {c}y$. Find the area of the region between this line and the parabola.",
             f"${rat(v)}$", [(f"${rat(v/2)}$", "half", ("Энэ нь парабол ба $x$ тэнхлэгийн хоорондох талбай. Парабол ба шулууны хоорондох талбайг асуусан.", "That is the area between the parabola and the $x$-axis. The question asks for the area between the parabola and the line.")), (f"${rat(4*p*p)}$", "arith", ("Энэ нь тэгш өнцөгтийн талбай. Параболын доорх хэсгийг хасах үлджээ.", "That is the area of the rectangle. The part below the parabola still has to be subtracted.")), (f"${rat(v*2)}$", "double", ("Хоёр тэгш хэмтэй хэсгийг хоёр удаа тоолжээ.", "The two symmetric halves were counted twice."))],
             (f"$p = {p}$, шулуун $y = {p}$, огтлолцол $x = \\pm {2*p}$. Талбай $\\int_{{-{2*p}}}^{{{2*p}}} \\left({p} - \\frac{{x^2}}{{{c}}}\\right) dx = {rat(v)}$.", f"$p = {p}$, the line is $y = {p}$ and it meets the parabola at $x = \\pm {2*p}$. The area is $\\int_{{-{2*p}}}^{{{2*p}}} \\left({p} - \\frac{{x^2}}{{{c}}}\\right) dx = {rat(v)}$."),
             ("Шулууны тэгшитгэл ба огтлолцлын хоёр цэгийг олоод интегралаа бичээрэй.", "Find the equation of the line and the two points of intersection, then write the integral."), [f"Eq(integrate({p} - x**2/{c}, (x, -{2*p}, {2*p})), {S(v)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Санаагаа өөрөө олох бодлого. Эхлээд зураг зураарай.", "Problems where you have to find the idea. Draw a picture first."),
         ("Конусын огтлолын тодорхойлолтыг шинэ нөхцөлд таньж хэрэглэх.", "Recognise the definition of a conic in a new situation."),
         ("Асуусан зайг фокус эсвэл директрис хүртэлх зайгаар солиж болох эсэхийг хараарай.", "See whether a distance can be replaced by a distance to a focus or to the directrix."))


@X.kind("multi-step", 4, [(8, 3, 6), (4, -2, 5), (12, 5, 4)])
def _(c, x, y):
    p = c // 4
    assert x * x < c * y
    v = y + p
    af = sp.sqrt(x * x + (y - p) ** 2)
    return P(f"$P$ цэг $x^2 = {c}y$ парабол дээгүүр хөдөлнө. $F$ нь параболын фокус, $A{pt(x, y)}$. $PA + PF$ нийлбэрийн хамгийн бага утгыг олоорой.", f"A point $P$ moves along the parabola $x^2 = {c}y$. $F$ is the focus and $A{pt(x, y)}$. Find the least value of $PA + PF$.",
             f"${v}$", [(m(af), "arith", ("Энэ нь $AF$. $A$ ба $F$ хоёулаа параболын дотор байгаа тул $AF$ хэрчим дээр параболын цэг байхгүй.", "That is $AF$. Both $A$ and $F$ are inside the parabola, so no point of the parabola is on the segment $AF$.")), (f"${y}$", "arith", ("Зайг $x$ тэнхлэг хүртэл биш, директрис хүртэл хэмжинэ.", "Measure to the directrix, not to the $x$-axis.")), (f"${y+4*p}$", "four-p", ("Директрисийг $y = -4p$ гэж авчээ. Энэ нь $y = -p$.", "The directrix was taken as $y = -4p$. It is $y = -p$.")), (f"${y-p}$" if y - p != 0 else f"${y+2*p}$", "wrong-side", ("Директрис оройгоос доош, $y = -p$ дээр байна.", "The directrix is below the vertex, at $y = -p$."))],
             (f"$PF$ нь $P$-ээс $y = {-p}$ директрис хүртэлх зайтай тэнцүү. Нийлбэр хамгийн бага үедээ $A$-аас директрис хүртэлх зай болно: ${y} + {p} = {v}$.", f"$PF$ equals the distance from $P$ to the directrix $y = {-p}$. The least sum is the distance from $A$ to the directrix: ${y} + {p} = {v}$."),
             ("$PF$-ийг директрис хүртэлх зайгаар солиорой. $P$ цэг хаана байвал зам шулуун болох вэ?", "Replace $PF$ by the distance to the directrix. Where must $P$ be for the path to be straight?"), [f"Eq({y} - Rational({x*x},{c}) + sqrt({x}**2 + (Rational({x*x},{c}) - {p})**2), {v})".replace(f"sqrt({x}**2", f"sqrt(({x})**2"), f"{x*x} < {c*y}"])


@X.kind("figure", 4, [(6, 2), (5, 3), (10, 4)])
def _(l, v):
    u = l - v
    t = math.radians(52)
    s = 5 / l
    p = {"O": (0, 0), "x": (l * s * 1.02, 0), "y": (0, l * s * 1.02), "B": (l * s * math.cos(t), 0), "A": (0, l * s * math.sin(t)), "M": (u * s * math.cos(t), v * s * math.sin(t))}
    fg = tuple(geo_fig(p, [seg("O", "x"), seg("O", "y"), seg("A", "M"), seg("M", "B", f"{v} {MT[i]}")], show=("A", "B", "M", "O"), height=190) for i in (0, 1))
    return P(f"${l}$ м урт $AB$ шатны $A$ үзүүр босоо хана дагуу, $B$ үзүүр хэвтээ шал дагуу гулсана. Шатны $M$ цэгийг $BM = {v}$ м байхаар тэмдэглэв. Шалыг $x$ тэнхлэг, ханыг $y$ тэнхлэг гэж үзье. $M$ цэг дагаж хөдлөх муруйн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"A ladder $AB$ is ${l}$ m long. Its end $A$ slides along a vertical wall and its end $B$ along the level floor. A point $M$ of the ladder is marked so that $BM = {v}$ m. Take the floor as the $x$-axis and the wall as the $y$-axis. Write the equation, in standard form, of the curve along which $M$ moves.",
             f"${el(u*u, v*v)}$", [(f"${el(v*v, u*u)}$", "swap-ab", ("Хуваариудыг сольжээ. Шат бараг хэвтээ болоход $M$ цэг хананаас хэр хол байхыг бодоорой.", "The denominators are swapped. Think how far $M$ is from the wall when the ladder is almost flat.")), (f"${el(u, v)}$", "not-squared"), (f"${el(l*l, v*v)}$", "arith", ("$M$ цэг хананаас шатны бүтэн уртын зайд хүрэхгүй. $AM$-ийг ашиглана.", "$M$ never gets as far from the wall as the whole ladder. Use $AM$.")), (f"$x^2 + y^2 = {v*v if v*2 != l else l*l}$", "arith", ("Ингэвэл тойрог гарна. $M$ шатны дунд цэг биш тул муруй нь тойрог биш.", "That is a circle. $M$ is not the middle of the ladder, so the curve is not a circle."))],
             (f"$AM = {u}$. Шат шалтай $\\theta$ өнцөг үүсгэвэл $x = {u}\\cos\\theta$, $y = {v}\\sin\\theta$. $\\cos^2\\theta + \\sin^2\\theta = 1$ тул ${el(u*u, v*v)}$.", f"$AM = {u}$. If the ladder makes the angle $\\theta$ with the floor, $x = {u}\\cos\\theta$ and $y = {v}\\sin\\theta$. Since $\\cos^2\\theta + \\sin^2\\theta = 1$, ${el(u*u, v*v)}$."),
             ("$M$ цэгийн $x$ ба $y$-ийг шатны шалтай үүсгэх өнцгөөр илэрхийлээрэй.", "Write $x$ and $y$ of $M$ with the angle between the ladder and the floor."), [f"Eq(simplify(({u}*cos(t))**2/{u*u} + ({v}*sin(t))**2/{v*v}), 1)", f"Eq({u} + {v}, {l})"], fig=fg)


@X.kind("figure", 4, [(3, 10), (4, 12), (6, 20)])
def _(c, R0):
    a = R0 // 2
    b2 = a * a - c * c
    assert 2 * c < R0
    # M on the ellipse at a comfortable angle
    t = math.radians(65)
    mx, my = a * math.cos(t), math.sqrt(b2) * math.sin(t)
    rr = math.hypot(mx - c, my)
    s = 5 / R0
    p = {"A": (0, 0), "B": (2 * c * s, 0), "M": ((mx + c) * s, my * s), "u": (0, 5), "r": (5, 0), "d": (0, -5), "l": (-5, 0)}
    fg = geo_fig(p, [circle("A", 5), circle("M", rr * s, dashed=True)], show=("A", "B", "M"), height=200)
    return P(f"$A{pt(-c, 0)}$ төвтэй, ${R0}$ радиустай тойргийн дотор $B{pt(c, 0)}$ цэг байна. Хоёр дахь тойрог $B$-г дайрч, эхний тойргийг дотроос нь шүргэнэ. Ийм бүх тойргийн $M$ төв нэг эллипс дээр оршино. Эллипсийн тэгшитгэлийг стандарт хэлбэрээр бичээрэй.",
             f"The point $B{pt(c, 0)}$ is inside the circle with centre $A{pt(-c, 0)}$ and radius ${R0}$. A second circle passes through $B$ and touches the first circle from the inside. The centres $M$ of all such circles lie on one ellipse. Write the equation of the ellipse in standard form.",
             f"${el(a*a, b2)}$", [(f"${el(R0*R0, R0*R0-c*c)}$", "full-axis", (f"$MA + MB = {R0}$ нь $a$ биш, $2a$.", f"$MA + MB = {R0}$ is $2a$, not $a$.")), (f"${el(a*a, a*a+c*c)}$", "law"), (f"${el(b2, a*a)}$", "swap-ab"), (f"${el(a*a, c*c)}$", "arith", ("$b^2$-ын оронд $c^2$-ыг тавьжээ.", "$c^2$ was put in place of $b^2$."))],
             (f"$MB$ нь хоёр дахь тойргийн радиус. Дотроос шүргэх тул $MA = {R0} - MB$, $MA + MB = {R0}$. Иймд $a = {a}$, $c = {c}$, $b^2 = {a*a} - {c*c} = {b2}$.", f"$MB$ is the radius of the second circle. The circles touch from the inside, so $MA = {R0} - MB$ and $MA + MB = {R0}$. Hence $a = {a}$, $c = {c}$ and $b^2 = {a*a} - {c*c} = {b2}$."),
             ("Тойргууд дотроос шүргэхэд төвүүдийн хоорондох зай радиусуудаар хэрхэн илэрхийлэгдэх вэ?", "When one circle touches another from the inside, how far apart are the centres?"), [f"Eq(({R0}/2)**2 - {c}**2, {b2})", f"2*{c} < {R0}"], fig=fg)


@X.kind("figure", 4, [(25, 9), (36, 4), (12, 3)])
def _(A2, B2):
    v = int(2 * sp.sqrt(A2 * B2))
    assert v * v == 4 * A2 * B2
    sq = Q(4 * A2 * B2, A2 + B2)
    a, b = math.sqrt(A2), math.sqrt(B2)
    s = 4.5 / a
    p, o = oval(a * s, b * s)
    x, y = a * s * 0.45, b * s * math.sqrt(1 - 0.45 ** 2)
    p.update(K=(x, y), L=(-x, y), M=(-x, -y), N=(x, -y))
    return P(f"${el(A2, B2)}$ эллипст талууд нь тэнхлэгүүдтэй параллель тэгш өнцөгтийг багтаажээ. Зурагт нэг жишээг харуулав. Ийм тэгш өнцөгтийн талбай хамгийн ихдээ хэд байх вэ?", f"A rectangle with sides parallel to the axes is inscribed in the ellipse ${el(A2, B2)}$. The figure shows one example. What is the greatest area such a rectangle can have?",
             f"${v}$", [(f"${2*v}$", "double", ("Энэ нь эллипсийг хүрээлсэн тэгш өнцөгтийн талбай. Түүний оройнууд эллипс дээр байхгүй.", "That is the area of the rectangle around the ellipse. Its corners are not on the ellipse.")), (f"${v//2}$", "half", ("Энэ нь хариуны хагас. Тал бүр координатаас хоёр дахин урт.", "That is half of the answer. Each side is twice the coordinate.")), (f"${rat(sq)}$", "arith", ("Энэ нь багтсан квадратын талбай. Илүү их талбайтай тэгш өнцөгт бий.", "That is the area of the inscribed square. There are rectangles with a larger area."))],
             (f"Талбай $S = 4xy$. $y^2 = {B2} - {rat(Q(B2, A2))}x^2$ тул $S^2 = 16\\left({B2}x^2 - {rat(Q(B2, A2))}x^4\\right)$. Уламжлал $x^2 = {rat(Q(A2, 2))}$ үед тэг, тэр үед $S = {v}$.", f"The area is $S = 4xy$. Since $y^2 = {B2} - {rat(Q(B2, A2))}x^2$, $S^2 = 16\\left({B2}x^2 - {rat(Q(B2, A2))}x^4\\right)$. Its derivative is zero at $x^2 = {rat(Q(A2, 2))}$, and then $S = {v}$."),
             ("Талбайн квадратыг $x$-ээр илэрхийлээд уламжлалыг нь тэгтэй тэнцүүлээрэй.", "Write the square of the area in terms of $x$ and set its derivative to zero."), [f"Eq(16*{S(Q(A2, 2))}*({B2} - {S(Q(B2, A2))}*{S(Q(A2, 2))}), {v*v})", f"Eq(diff({B2}*x**2 - {S(Q(B2, A2))}*x**4, x).subs(x, sqrt({S(Q(A2, 2))})), 0)"],
             fig=geo_fig(p, [o, polygon("K", "L", "M", "N", fill=True)], height=170))


@X.kind("multi-step", 4, [(8, 6), (12, 12), (16, 20)])
def _(c, d):
    p = c // 4
    y1 = d - p
    y2 = Q(p * p, y1)
    v = y2 + p
    assert Q(1, d) + 1 / Q(v) == Q(1, p) and v != d
    return P(f"$x^2 = {c}y$ параболын $AB$ хөвч $F$ фокусыг дайрна. $AF = {d}$ бол $BF$-ийг олоорой.", f"The chord $AB$ of the parabola $x^2 = {c}y$ passes through the focus $F$, and $AF = {d}$. Find $BF$.",
             f"${v}$", [(f"${d}$", "arith", ("Хөвч тэнхлэгт перпендикуляр үед л хоёр хэсэг тэнцүү байна.", "The two parts are equal only when the chord is perpendicular to the axis.")), (f"${y2}$", "arith", ("Энэ нь $B$ цэгийн $y$ координат. Фокусын зайг нэмэх үлджээ.", "That is the $y$-coordinate of $B$. The focal distance still has to be added.")), (f"${p}$", "arith", ("Энэ нь фокусын зай $p$. Хөвчийн $B$ төгсгөл орой дээр биш.", "That is the focal distance $p$. The end $B$ of the chord is not the vertex."))],
             (f"$p = {p}$, $AF = y_A + p$ тул $y_A = {y1}$. $y = kx + {p}$ шулууны хувьд $x_A x_B = {-4*p*p}$, эндээс $y_A y_B = p^2 = {p*p}$, $y_B = {y2}$. $BF = {y2} + {p} = {v}$.", f"$p = {p}$ and $AF = y_A + p$, so $y_A = {y1}$. For a line $y = kx + {p}$ the product is $x_A x_B = {-4*p*p}$, hence $y_A y_B = p^2 = {p*p}$ and $y_B = {y2}$. $BF = {y2} + {p} = {v}$."),
             ("$AF$-ийг директрис хүртэлх зайгаар солиод $A$ цэгийн $y$-ийг олоорой.", "Replace $AF$ by the distance to the directrix and find $y$ of the point $A$."), [f"Eq({y1}*{S(y2)}, {p*p})", f"Eq(Rational(1,{d}) + 1/{S(v)}, Rational(1,{p}))", f"Eq((sqrt({c*y1}) + sqrt({c}*{S(y2)}))**2 + ({y1}-{S(y2)})**2, ({d} + {S(v)})**2)"])


PARTS = [A, B, C, D, E, Fp, G, H, X]
