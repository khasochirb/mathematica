# -*- coding: utf-8 -*-
"""Grade 12 · Vectors (in the plane).

Skill: write a vector with components, add, subtract and scale vectors, find a
length, a unit vector and a direction, and use the dot product for angles,
right angles, geometry, motion, force and work.
What goes wrong: start minus end instead of end minus start; components added
instead of squared for a length; only one component scaled; the dot product
written as a vector; one of the two lengths left out of the cosine; the angle of
a triangle taken between vectors that do not start at the same vertex; lengths
added where vectors should be.
Can do it: pass between the picture and the components, choose the right
vectors for a figure, and turn a condition (parallel, perpendicular, equal
length) into an equation.
The lessons stay in two dimensions and teach neither a projection formula nor a
cross product, so no problem needs them.
"""
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, ang, geo_fig, plane, rat, seg, table

UNIT, PREFIX = "vectors", "g12-ve"
TITLE = ("Вектор", "Vectors")
BLURB = ("Координат, урт, нэмэх ба тоогоор үржүүлэх, нэгж вектор, скаляр үржвэр, өнцөг, геометр ба хөдөлгөөний бодлого.",
         "Components, length, adding and scaling, unit vectors, the dot product, angles, geometry and motion problems.")
MASTERY = {
    "skill": ("Векторыг координатаар бичиж, нэмэх, хасах, тоогоор үржүүлэх үйлдэл хийнэ. Урт, нэгж вектор, өнцгийг олж, скаляр үржвэрийг геометр, хөдөлгөөн, хүчний бодлогод хэрэглэнэ.",
              "Write vectors with components, add, subtract and scale them, find lengths, unit vectors and angles, and use the dot product in geometry, motion and force problems."),
    "mistakes": [
        ("Төгсгөлөөс эхлэлийг хасахын оронд эсрэгээр нь хасах.", "Subtracting the end from the start instead of the start from the end."),
        ("Уртыг олохдоо координатуудыг шууд нэмэх.", "Adding the components to get the length."),
        ("Тоогоор үржүүлэхдээ зөвхөн нэг координатыг үржүүлэх.", "Scaling only one of the components."),
        ("Скаляр үржвэрийг вектор гэж бичих.", "Writing the dot product as a vector."),
        ("Гурвалжны өнцгийг олохдоо нэг оройгоос эхлээгүй векторууд авах.", "Taking vectors that do not start at the same vertex for an angle of a triangle."),
    ],
    "canDo": ("Параллель, перпендикуляр, тэнцүү урттай гэсэн нөхцөлийг тэгшитгэл болгож, зургаас зөв векторуудыг олж бодлого бодно.",
              "Turn a condition such as parallel, perpendicular or equal length into an equation, and pick the right vectors from a figure."),
}
WHY.update({
    "reversed": ("Төгсгөлийн координатаас эхлэлийн координатыг хасна. Энд эсрэгээр нь хасжээ.", "Take the start away from the end. Here it was done the other way round."),
    "swapped": ("Хоёр координатын байрыг сольжээ.", "The two components are swapped."),
    "sign": ("Координат бүрийн тэмдгийг дахин шалгаарай.", "Check the sign of each component again."),
    "added-lengths": ("Уртыг координатуудын нийлбэрээр биш, Пифагорын теоремоор олно.", "A length comes from the Pythagorean theorem, not from adding the components."),
    "no-root": ("Энэ нь уртын квадрат. Язгуур гаргах үлджээ.", "That is the square of the length. The root still has to be taken."),
    "one-scaled": ("Тоогоор үржүүлэхэд хоёр координат хоёулаа үржигдэнэ.", "Both components are multiplied by the number."),
    "one-only": ("Өөр нэг хариу бас бий.", "There is one more answer."),
    "not-unit": ("Энэ векторын урт хэрэгтэй урттай тэнцэхгүй байна. Шалгаарай.", "This vector does not have the length that is wanted. Check it."),
    "opposite": ("Чиглэл нь эсрэг байна.", "The direction is opposite."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "dot-sign": ("Хоёр үржвэрийн хооронд нэмэх тэмдэг байна. Мөн тоонуудын тэмдгийг шалгаарай.", "The two products are added. Check the signs of the numbers too."),
    "check-sub": ("Хариугаа анхны нөхцөлд орлуулж шалгаарай. Нөхцөл биелэхгүй байна.", "Put the answer back into the condition. It does not hold."),
    "count": ("Нэг бүрчлэн дахин шалгаарай.", "Check them again one by one."),
    "one-length": ("Хуваарьт хоёр векторын уртын үржвэр байна.", "The denominator is the product of both lengths."),
    "cosine": ("Энэ өнцгийн косинус гарсан утгатай таарахгүй байна.", "The cosine of this angle does not agree with the value found."),
    "supplement": ("Косинусын тэмдгийг шалгаарай: эерэг бол хурц, сөрөг бол мохоо өнцөг.", "Check the sign of the cosine: positive means acute, negative means obtuse."),
    "lengths-added": ("Уртуудыг биш, векторуудыг нэмнэ.", "Add the vectors, not their lengths."),
})
U, V_, W_, A_, B_ = "\\vec{u}", "\\vec{v}", "\\vec{w}", "\\vec{a}", "\\vec{b}"


# --- helpers ----------------------------------------------------------------
def L(v):
    t = sp.latex(sp.sympify(v)).replace(" \\sqrt", "\\sqrt").replace(" \\pi", "\\pi")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def v2(a, b):
    return f"\\langle {L(a)},\\ {L(b)} \\rangle"


def vm(a, b):
    return f"${v2(a, b)}$"


def ov(s):
    return "\\overrightarrow{%s}" % s


def p2(n, a, b):
    return f"{n}({L(a)},\\ {L(b)})"


def n_(v):
    """A number inside a product: brackets when negative."""
    t = L(v)
    return f"({t})" if t.startswith("-") else t


def z(a, b):
    return f"Abs(N(({a}) - ({b}))) < 10**(-9)"


def s_(v):
    return "(" + sp.sstr(sp.nsimplify(v)) + ")"


def ln(a, b):
    return sp.sqrt(sp.nsimplify(a) ** 2 + sp.nsimplify(b) ** 2)


def dt(u, v):
    return u[0] * v[0] + u[1] * v[1]


def deg(v):
    return f"${v}^\\circ$"


def comb(p, q, a=A_, b=B_):
    """p a + q b with the coefficients written the usual way."""
    def t(c, x):
        c = Q(c)
        k = "" if abs(c) == 1 else L(abs(c))
        return ("-" if c < 0 else "+"), f"{k}{x}"
    s = [t(c, x) for c, x in ((p, a), (q, b)) if c != 0]
    out = ("-" if s[0][0] == "-" else "") + s[0][1]
    return out + "".join(f" {g} {x}" for g, x in s[1:])


def ar(a, b, size=0.42):
    """An arrow for plane(paths=...): the shaft and the two short strokes of the head."""
    d = math.atan2(b[1] - a[1], b[0] - a[0])
    e = [(round(b[0] - size * math.cos(d + s * 0.45), 3), round(b[1] - size * math.sin(d + s * 0.45), 3)) for s in (1, -1)]
    return [[a, b], [e[0], b, e[1]]]


def garrow(pts, a, b, label=None, size=0.32, **kw):
    """The same arrow for geo_fig: adds the points of the head to pts."""
    (x, y), (p, q) = pts[a], pts[b]
    d = math.atan2(q - y, p - x)
    out = [seg(a, b, label, **kw)]
    for i, s in enumerate((1, -1)):
        k = f"h{a}{b}{i}"
        pts[k] = (p - size * math.cos(d + s * 0.45), q - size * math.sin(d + s * 0.45))
        out.append(seg(k, b, **{t: w for t, w in kw.items() if t == "color"}))
    return out


def box(*pts, pad=1):
    """Grid limits round the points, the origin included."""
    x = [0] + [p[0] for p in pts]
    y = [0] + [p[1] for p in pts]
    return dict(x=(min(x) - pad, max(x) + pad), y=(min(y) - pad, max(y) + pad))


# === A: components and length =============================================
A = Part("A", 1, ("Вектор, координат, урт", "Vectors, components and length"),
         ("Векторыг төгсгөл хасах эхлэлээр байгуулж, уртыг Пифагорын теоремоор олно.", "A vector is end minus start, and its length comes from the Pythagorean theorem."),
         ("Векторын координат ба уртыг олж, тэнцүү векторуудыг таньна.", "Find the components and the length of a vector and recognize equal vectors."),
         ("$A(x_1,\\ y_1)$, $B(x_2,\\ y_2)$ бол $\\overrightarrow{AB} = \\langle x_2 - x_1,\\ y_2 - y_1 \\rangle$. Урт нь $|\\langle a,\\ b \\rangle| = \\sqrt{a^2 + b^2}$. Урт ба чиглэл нь ижил векторууд тэнцүү, хаанаас эхэлсэн нь хамаагүй.",
          "For $A(x_1,\\ y_1)$ and $B(x_2,\\ y_2)$, $\\overrightarrow{AB} = \\langle x_2 - x_1,\\ y_2 - y_1 \\rangle$. The length is $|\\langle a,\\ b \\rangle| = \\sqrt{a^2 + b^2}$. Vectors with the same length and direction are equal, wherever they start."))


@A.kind("figure", 1, [((-2, 3), (4, 1)), ((3, -1), (-2, 2)), ((-1, -2), (-4, 3))])
def _(a, b):
    x, y = b[0] - a[0], b[1] - a[1]
    return P(f"Зурагт өгсөн ${ov('AB')}$ векторыг координатаар нь бичээрэй.", f"Write the vector ${ov('AB')}$ in the figure with its components.", vm(x, y),
             [(vm(-x, -y), "reversed"), (vm(y, x), "swapped"), (vm(*b), "end-only", ("Энэ нь зөвхөн $B$ цэгийн координат.", "Those are the coordinates of $B$ only.")), (vm(x, -y), "sign")],
             (f"${p2('A', *a)}$, ${p2('B', *b)}$. ${ov('AB')} = {v2(x, y)}$.", f"${p2('A', *a)}$, ${p2('B', *b)}$. ${ov('AB')} = {v2(x, y)}$."),
             ("$A$-аас $B$ хүртэл хэвтээ, босоо чиглэлд хэдэн нэгж явах вэ?", "How many units across and how many up or down is it from $A$ to $B$?"), [f"{b[0]}-({a[0]}) == {x}", f"{b[1]}-({a[1]}) == {y}"],
             fig=plane(**box(a, b), points=[(*a, "A"), (*b, "B")], paths=ar(a, b)))


@A.kind("reverse", 1, [((4, -3), (-6, 5), "A"), ((-2, 7), (3, -9), "B"), ((5, 1), (-1, -4), "B")])
def _(k, v, given):
    if given == "A":
        r = (k[0] + v[0], k[1] + v[1])
        return P(f"${ov('AB')} = {v2(*v)}$ ба ${p2('A', *k)}$ бол $B$ цэгийн координатыг олоорой.", f"${ov('AB')} = {v2(*v)}$ and ${p2('A', *k)}$. Find the coordinates of $B$.", f"$({r[0]},\\ {r[1]})$",
                 [(f"$({k[0]-v[0]},\\ {k[1]-v[1]})$", "subtracted", ("$A$-аас $B$ рүү явахад векторыг нэмнэ.", "Going from $A$ to $B$ adds the vector.")), (f"$({v[0]-k[0]},\\ {v[1]-k[1]})$", "subtracted2", ("Вектороос $A$ цэгийн координатыг хасжээ. Нэмэх хэрэгтэй.", "The coordinates of $A$ were taken away from the vector. They should be added.")), (f"$({v[0]},\\ {v[1]})$", "vector-is-point", ("Энэ нь векторын координат. Вектор $A$ цэгээс эхэлсэн.", "Those are the components of the vector, which starts at $A$."))],
                 (f"$B$ нь $({k[0]} + {n_(v[0])},\\ {k[1]} + {n_(v[1])}) = ({r[0]},\\ {r[1]})$.".replace("$B$ нь $", "$B$ цэг $"), f"$B$ is $({k[0]} + {n_(v[0])},\\ {k[1]} + {n_(v[1])}) = ({r[0]},\\ {r[1]})$."),
                 ("$A$ цэгээс эхлээд векторын дагуу яваарай.", "Start at $A$ and follow the vector."), [f"{r[0]}-({k[0]}) == {v[0]}", f"{r[1]}-({k[1]}) == {v[1]}"])
    r = (k[0] - v[0], k[1] - v[1])
    return P(f"${ov('AB')} = {v2(*v)}$ ба ${p2('B', *k)}$ бол $A$ цэгийн координатыг олоорой.", f"${ov('AB')} = {v2(*v)}$ and ${p2('B', *k)}$. Find the coordinates of $A$.", f"$({r[0]},\\ {r[1]})$",
             [(f"$({k[0]+v[0]},\\ {k[1]+v[1]})$", "added", ("$B$-ээс $A$ руу буцахад векторыг хасна.", "Going back from $B$ to $A$ takes the vector away.")), (f"$({-r[0]},\\ {-r[1]})$", "reversed2", ("Хасах үйлдлийн дарааллыг сольжээ.", "The subtraction was done the wrong way round.")), (f"$({r[0]},\\ {k[1]+v[1]})$", "sign")],
             (f"${ov('AB')}$ нь $B$-ээс $A$-г хассантай тэнцүү тул $A$ цэг $({k[0]} - {n_(v[0])},\\ {k[1]} - {n_(v[1])}) = ({r[0]},\\ {r[1]})$.", f"${ov('AB')}$ is $B$ minus $A$, so $A$ is $({k[0]} - {n_(v[0])},\\ {k[1]} - {n_(v[1])}) = ({r[0]},\\ {r[1]})$."),
             ("$B$ цэгээс векторын эсрэг зүгт яваарай.", "From $B$ go against the vector."), [f"{k[0]}-({r[0]}) == {v[0]}", f"{k[1]}-({r[1]}) == {v[1]}"])


@A.kind("figure", 1, [((3, -2), [((0, 0), (3, -2)), ((5, 1), (8, -1)), ((2, 4), (-1, 6)), ((-4, -1), (-1, -3))], 3), ((-2, 5), [((1, 1), (-1, 6)), ((3, 0), (1, -5)), ((0, 2), (-2, 5)), ((-3, -4), (-1, 1))], 1), ((4, 1), [((-2, 3), (2, 4)), ((1, 0), (5, -1)), ((6, 2), (2, 1)), ((-7, -5), (-3, -4))], 2)])
def _(v, rows, n):
    good = [i + 1 for i, (a, b) in enumerate(rows) if (b[0] - a[0], b[1] - a[1]) == v]
    assert len(good) == n
    body = [[f"${i+1}$", f"$({a[0]},\\ {a[1]})$", f"$({b[0]},\\ {b[1]})$"] for i, (a, b) in enumerate(rows)]
    g = ", ".join(f"${i}$" for i in good)
    return P(f"Хүснэгтэд дөрвөн векторын эхлэл, төгсгөлийн цэгийг өгчээ. Тэдгээрийн хэд нь ${v2(*v)}$ вектортой тэнцүү вэ?" + table(["№", "Эхлэл", "Төгсгөл"], body), f"The table gives the start and the end point of four vectors. How many of them are equal to ${v2(*v)}$?" + table(["No.", "Start", "End"], body), f"${n}$",
             [(f"${k}$", "count", ("Вектор бүрт төгсгөлөөс эхлэлийг хасаж, тэмдгийг нь хараарай.", "For every vector subtract the start from the end and look at the signs.")) for k in (4, 2, 1, 3, 0) if k != n],
             (f"Төгсгөлөөс эхлэлийг хасвал дараах дугаартай нь ${v2(*v)}$ гарна: {g}.", f"End minus start gives ${v2(*v)}$ for number {g}." if n == 1 else f"End minus start gives ${v2(*v)}$ for numbers {g}."),
             ("Тэнцүү векторууд өөр өөр цэгээс эхэлж болно.", "Equal vectors may start at different points."), [f"{b[0]}-({a[0]}) == {v[0]}" for i, (a, b) in enumerate(rows) if i + 1 in good])


@A.kind("find-the-mistake", 1, [((2, 9), (7, -3)), ((-1, 4), (3, 7)), ((-8, 2), (7, -6))])
def _(a, b):
    x, y = b[0] - a[0], b[1] - a[1]
    r = L(ln(x, y))
    return P(f"${p2('A', *a)}$, ${p2('B', *b)}$. Билгүүн ${ov('AB')} = {v2(x, y)}$ гэж зөв олоод, уртыг нь ${x} + {n_(y)} = {x+y}$ гэж бодсон байна. Зөв уртыг олоорой.", f"${p2('A', *a)}$, ${p2('B', *b)}$. Bilguun correctly found ${ov('AB')} = {v2(x, y)}$ and then worked out its length as ${x} + {n_(y)} = {x+y}$. Find the correct length.", f"${r}$",
             [(f"${abs(x)+abs(y)}$" if abs(x) + abs(y) != x + y else f"${abs(x)*abs(y)}$", *(("added-lengths",) if abs(x) + abs(y) != x + y else ("multiplied", ("Энэ нь координатуудын үржвэр. Уртыг Пифагорын теоремоор олно.", "That is the product of the components. The length comes from the Pythagorean theorem.")))), (f"${x*x+y*y}$", "no-root"), (f"${x+y}$", "same-mistake", ("Энэ нь Билгүүний буруу хариу.", "That is Bilguun's wrong answer.")), (f"${L(sp.sqrt(abs(x*x-y*y)))}$", "minus", ("Квадратуудыг хасахгүй, нэмнэ.", "The squares are added, not subtracted."))],
             (f"$|{ov('AB')}| = \\sqrt{{{n_(x)}^2 + {n_(y)}^2}} = \\sqrt{{{x*x+y*y}}} = {r}$.", f"$|{ov('AB')}| = \\sqrt{{{n_(x)}^2 + {n_(y)}^2}} = \\sqrt{{{x*x+y*y}}} = {r}$."),
             ("Вектор нь тэгш өнцөгт гурвалжны гипотенуз болно.", "The vector is the hypotenuse of a right triangle."), [f"sqrt({x}**2+({y})**2) == {r}"])


@A.kind("multi-step", 2, [((-3, 1), (1, 3), (4, -1)), ((-2, -2), (3, -1), (4, 3)), ((-4, 2), (-1, 4), (3, 1))])
def _(a, b, c):
    d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    e, f = (a[0] + b[0] - c[0], a[1] + b[1] - c[1]), (b[0] + c[0] - a[0], b[1] + c[1] - a[1])
    x, y = b[0] - a[0], b[1] - a[1]
    return P("$ABCD$ нь параллелограмм. Гурван оройг нь зурагт өгчээ. $D$ оройн координатыг олоорой.", "$ABCD$ is a parallelogram. Three of its vertices are shown in the figure. Find the coordinates of $D$.", f"$({d[0]},\\ {d[1]})$",
             [(f"$({f[0]},\\ {f[1]})$", "order", ("Энэ цэгээр параллелограмм гарах боловч оройн дараалал нь $ABDC$ болно.", "This point does give a parallelogram, but its vertices go $ABDC$.")), (f"$({e[0]},\\ {e[1]})$", "order2", ("Энэ цэгээр параллелограмм гарах боловч оройн дараалал нь $ADBC$ болно.", "This point does give a parallelogram, but its vertices go $ADBC$.")), (f"$({x},\\ {y})$", "vector-is-point", (f"Энэ нь ${ov('AB')}$ векторын координат.", f"Those are the components of ${ov('AB')}$."))],
             (f"${ov('AB')} = {ov('DC')}$. ${ov('AB')} = {v2(x, y)}$ тул $D$ цэг $({c[0]} - {n_(x)},\\ {c[1]} - {n_(y)}) = ({d[0]},\\ {d[1]})$.", f"${ov('AB')} = {ov('DC')}$. Since ${ov('AB')} = {v2(x, y)}$, $D$ is $({c[0]} - {n_(x)},\\ {c[1]} - {n_(y)}) = ({d[0]},\\ {d[1]})$."),
             (f"${ov('AB')}$-тэй тэнцүү байх талыг хайгаарай. Чиглэлийг нь анхаараарай.", f"Find the side whose vector equals ${ov('AB')}$. Mind its direction."), [f"{c[0]}-({d[0]}) == {x}", f"{c[1]}-({d[1]}) == {y}"],
             fig=plane(x=(-5, 5), y=(-4, 5), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b], [b, c]]))


@A.kind("reverse", 2, [(8, 10), (12, 13), (-15, 17)])
def _(b, r):
    k = int(sp.sqrt(r * r - b * b))
    return P(f"$|\\langle k,\\ {b} \\rangle| = {r}$ байх $k$-гийн бүх утгыг олоорой.", f"Find all values of $k$ for which $|\\langle k,\\ {b} \\rangle| = {r}$.", f"$k = -{k},\\ {k}$",
             [(f"$k = {k}$", "one-only"), (f"$k = {r-abs(b)}$", "added-lengths"), (f"$k = -{k*k},\\ {k*k}$", "no-root2", ("Энэ нь $k^2$-ын утга. Язгуур гаргах үлджээ.", "That is the value of $k^2$. The root still has to be taken."))],
             (f"$k^2 + {b*b} = {r*r}$, $k^2 = {k*k}$. $k = -{k},\\ {k}$.", f"$k^2 + {b*b} = {r*r}$, so $k^2 = {k*k}$. $k = -{k},\\ {k}$."), ("Уртын томьёог бичээд хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Write the length formula and square both sides."), [f"{k}**2+({b})**2 == {r}**2"])


ASN = {"always": ("үргэлж үнэн", "always true"), "sometimes": ("заримдаа үнэн", "sometimes true"), "never": ("хэзээ ч үнэн биш", "never true")}
ASK = ("үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", "always true, sometimes true or never true?")


def asn(stm, sten, a, wh, hint, w4, only=("зөвхөн тэг векторын хувьд үнэн", "true only for the zero vector")):
    """An always / sometimes / never question; w4 is the feedback of the wrong answers."""
    return P(f"{stm} Энэ өгүүлбэр {ASK[0]}", f"{sten} Is this statement {ASK[1]}", ASN[a],
             [(ASN[k], "generalised", w4) for k in ("always", "sometimes", "never") if k != a] + [(only, "generalised", w4)], wh, hint, None)


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [
        lambda: asn(f"Хэрэв $|{U}| = |{V_}|$ бол ${U} = {V_}$.", f"If $|{U}| = |{V_}|$, then ${U} = {V_}$.", "sometimes",
                    (f"$\\langle 3,\\ 4 \\rangle$ ба $\\langle 5,\\ 0 \\rangle$ ижил урттай ч тэнцүү биш. Чиглэл нь бас ижил бол тэнцүү.", f"$\\langle 3,\\ 4 \\rangle$ and $\\langle 5,\\ 0 \\rangle$ have the same length but are not equal. If the direction is the same too, they are equal."),
                    ("Вектор урт, чиглэл хоёроор тодорхойлогдоно.", "A vector has a length and a direction."), ("Ижил урттай хоёр вектор зураад чиглэлийг нь жишээрэй.", "Draw two vectors of the same length and compare their directions.")),
        lambda: asn(f"$ABCD$ нь параллелограмм бол ${ov('AB')} = {ov('CD')}$.", f"If $ABCD$ is a parallelogram, then ${ov('AB')} = {ov('CD')}$.", "never",
                    (f"${ov('AB')}$ ба ${ov('CD')}$ ижил урттай боловч эсрэг чиглэлтэй. ${ov('AB')} = {ov('DC')}$ байна.", f"${ov('AB')}$ and ${ov('CD')}$ have the same length but opposite directions. It is ${ov('AB')} = {ov('DC')}$ that holds."),
                    ("Оройнуудыг дарааллаар нь тэмдэглээд хоёр сум зураарай.", "Letter the vertices in order and draw the two arrows."), ("Параллелограмм зураад хоёр сумны чиглэлийг жишээрэй.", "Draw a parallelogram and compare the directions of the two arrows.")),
        lambda: asn(f"Дурын $A$, $B$ цэгийн хувьд $|{ov('AB')}| = |{ov('BA')}|$.", f"For any points $A$ and $B$, $|{ov('AB')}| = |{ov('BA')}|$.", "always",
                    (f"${ov('BA')} = -{ov('AB')}$. Чиглэл нь эсрэг, харин урт нь ижил.", f"${ov('BA')} = -{ov('AB')}$. The direction is opposite but the length is the same."),
                    ("Хоёр векторын координат юугаараа ялгаатай вэ?", "How do the components of the two vectors differ?"), ("Хоёр цэг аваад хоёр уртыг бодож үзээрэй.", "Take two points and work out both lengths.")),
    ][i]()


# === B: adding and scaling ================================================
B = Part("B", 1, ("Нэмэх, хасах, тоогоор үржүүлэх", "Adding, subtracting and scaling"),
         ("Үйлдлийг координат бүр дээр тусад нь хийнэ.", "Every operation is done on each component separately."), ("Векторуудыг координатаар болон зураг дээр нэмж, хасаж, тоогоор үржүүлнэ.", "Add, subtract and scale vectors with components and in a picture."),
         ("$\\langle a,\\ b \\rangle + \\langle c,\\ d \\rangle = \\langle a + c,\\ b + d \\rangle$, $k\\langle a,\\ b \\rangle = \\langle ka,\\ kb \\rangle$. Зураг дээр хоёр дахь векторыг эхнийхийн төгсгөлөөс эхлүүлнэ. Нэг векторыг тоогоор үржүүлэхэд нөгөө нь гардаг бол хоёр вектор параллель.",
          "$\\langle a,\\ b \\rangle + \\langle c,\\ d \\rangle = \\langle a + c,\\ b + d \\rangle$ and $k\\langle a,\\ b \\rangle = \\langle ka,\\ kb \\rangle$. In a picture the second vector starts where the first one ends. Two vectors are parallel when one is a multiple of the other."))


@B.kind("direct", 1, [((4, -1), (2, -3), 3, 2), ((-2, 5), (3, 1), 2, 4), ((1, -6), (-5, 2), 4, 3)])
def _(u, v, p, q):
    r = (p * u[0] - q * v[0], p * u[1] - q * v[1])
    return P(f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$ бол ${p}{U} - {q}{V_}$ векторыг координатаар бичээрэй.", f"${U} = {v2(*u)}$ and ${V_} = {v2(*v)}$. Write ${p}{U} - {q}{V_}$ with its components.", vm(*r),
             [(vm(p * u[0] + q * v[0], p * u[1] + q * v[1]), "added", ("Хасахын оронд нэмжээ.", "The vectors were added instead of subtracted.")), (vm(p * u[0] - q * v[0], p * u[1] + q * v[1]), "sign"), (vm(p * u[0] - v[0], p * u[1] - v[1]), "not-scaled", (f"${V_}$ векторыг ${q}$-аар үржүүлээгүй байна.".replace(f"${q}$-аар", {2: "$2$-оор", 3: "$3$-аар", 4: "$4$-өөр"}[q]), f"${V_}$ was not multiplied by ${q}$."))],
             (f"${v2(p*u[0], p*u[1])} - {v2(q*v[0], q*v[1])} = {v2(*r)}$.", f"${v2(p*u[0], p*u[1])} - {v2(q*v[0], q*v[1])} = {v2(*r)}$."), ("Эхлээд вектор бүрийг тоогоор нь үржүүлээрэй.", "Multiply each vector by its number first."), [f"{p}*({u[0]})-{q}*({v[0]}) == {r[0]}", f"{p}*({u[1]})-{q}*({v[1]}) == {r[1]}"])


@B.kind("figure", 1, [((-3, -2), (1, 2), (3, -1), "+"), ((-2, 1), (2, 3), (1, -2), "-"), ((-3, 2), (-1, -2), (3, 0), "-")])
def _(a, b, c, op):
    u, v = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
    s, d = (u[0] + v[0], u[1] + v[1]), (u[0] - v[0], u[1] - v[1])
    r, o = (s, d) if op == "+" else (d, s)
    return P(f"Зурагт ${U} = {ov('AB')}$, ${V_} = {ov('BC')}$. ${U} {op} {V_}$ векторыг координатаар бичээрэй.", f"In the figure ${U} = {ov('AB')}$ and ${V_} = {ov('BC')}$. Write ${U} {op} {V_}$ with its components.", vm(*r),
             [(vm(*o), "wrong-op", (f"Энэ нь ${U} {'-' if op == '+' else '+'} {V_}$.", f"That is ${U} {'-' if op == '+' else '+'} {V_}$.")), (vm(-r[0], -r[1]), "opposite"), (vm(r[1], r[0]), "swapped"), (vm(r[0], o[1]), "sign")],
             (f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$. ${U} {op} {V_} = {v2(*r)}$.", f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$. ${U} {op} {V_} = {v2(*r)}$."),
             ("Эхлээд вектор бүрийг тороос координатаар уншаарай.", "Read each vector from the grid as components first."), [f"{u[0]}{op}({v[0]}) == {r[0]}", f"{u[1]}{op}({v[1]}) == {r[1]}"],
             fig=plane(x=(-4, 4), y=(-3, 4), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=ar(a, b) + ar(b, c)))


@B.kind("reverse", 2, [(2, (3, -5), (-1, 7)), (3, (4, 1), (-5, 10)), (-2, (5, 2), (-3, 8))])
def _(k, u, v):
    r = (Q(v[0] - u[0], k), Q(v[1] - u[1], k))
    assert r[0].q == r[1].q == 1
    X = "\\vec{x}"
    d = (v[0] - u[0], v[1] - u[1])
    return P(f"${k}{X} + {v2(*u)} = {v2(*v)}$ байх ${X}$ векторыг координатаар бичээрэй.", f"Write with its components the vector ${X}$ for which ${k}{X} + {v2(*u)} = {v2(*v)}$.", vm(*r),
             [(vm(*d), "not-divided", (f"Энэ нь ${k}{X}$. ${X}$-ийн коэффициентод хуваах үлджээ.", f"That is ${k}{X}$. It still has to be divided by the coefficient of ${X}$.")), (vm(Q(v[0] + u[0], k), Q(v[1] + u[1], k)), "sign-move", ("Векторыг нөгөө тал руу шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "A vector changes its sign when it moves to the other side.")), (vm(r[0], d[1]), "one-divided", ("Хоёр координатыг хоёуланг нь хуваана.", "Both components have to be divided.")), (vm(-r[0], -r[1]), "opposite")],
             (f"${k}{X} = {v2(*v)} - {v2(*u)} = {v2(*d)}$, ${X} = {v2(*r)}$.", f"${k}{X} = {v2(*v)} - {v2(*u)} = {v2(*d)}$, so ${X} = {v2(*r)}$."), ("Энгийн тэгшитгэл шиг бодоорой.", "Solve it like an ordinary equation."), [f"{k}*({r[0]})+({u[0]}) == {v[0]}", f"{k}*({r[1]})+({u[1]}) == {v[1]}"])


@B.kind("reverse", 2, [((4, -3), 20), ((-5, 12), 39), ((6, 8), 5)])
def _(v, r):
    n = int(ln(*v))
    c = Q(r, n)
    return P(f"$|k{v2(*v)}| = {r}$ байх $k$-гийн бүх утгыг олоорой.", f"Find all values of $k$ for which $|k{v2(*v)}| = {r}$.", f"$k = {L(-c)},\\ {L(c)}$",
             [(f"$k = {L(c)}$", "one-only"), (f"$k = {L(-r*n)},\\ {r*n}$", "multiplied", ("Уртаар үржүүлэхгүй, хуваана.", "Divide by the length, do not multiply.")), (f"$k = {L(-Q(r, abs(v[0])+abs(v[1])))},\\ {L(Q(r, abs(v[0])+abs(v[1])))}$", "added-lengths")],
             (f"$|{v2(*v)}| = {n}$ тул $|k| \\cdot {n} = {r}$, $|k| = {L(c)}$. $k = {L(-c)},\\ {L(c)}$.", f"$|{v2(*v)}| = {n}$, so $|k| \\cdot {n} = {r}$ and $|k| = {L(c)}$. $k = {L(-c)},\\ {L(c)}$."),
             (f"$|k{V_}| = |k| \\cdot |{V_}|$.", f"$|k{V_}| = |k| \\cdot |{V_}|$."), [f"sqrt(({s_(c)}*({v[0]}))**2+({s_(c)}*({v[1]}))**2) == {r}"])


@B.kind("reverse", 1, [((-4, 10), (6, None)), ((9, 6), (None, -8)), ((-3, -5), (None, 20))])
def _(u, v):
    i = v.index(None)
    j = 1 - i
    c = Q(v[j], u[j])
    k = c * u[i]
    t = "k" if i == 0 else str(v[0]), "k" if i == 1 else str(v[1])
    s = f"\\langle {t[0]},\\ {t[1]} \\rangle"
    return P(f"${s}$ ба ${v2(*u)}$ векторууд параллель бол $k$-г олоорой.", f"The vectors ${s}$ and ${v2(*u)}$ are parallel. Find $k$.", f"$k = {L(k)}$",
             [(f"$k = {L(-k)}$", "sign2", ("Тэмдгийг шалгаарай. Хоёр координатын үржүүлэгч ижил байх ёстой.", "Check the sign. Both components must have the same multiplier.")), (f"$k = {L(u[i] + v[j] - u[j])}$", "additive", ("Координатууд ижил тоогоор үржигдэнэ, ижил тоогоор нэмэгдэхгүй.", "The components are multiplied by the same number, not increased by the same number.")), (f"$k = {L(Q(-u[j]*v[j], u[i]))}$", "perpendicular", ("Энэ нь перпендикуляр байх нөхцөл.", "That is the condition for perpendicular vectors.")), (f"$k = {L(Q(u[i]*u[j], v[j]))}$", "inverted", ("Үржүүлэгчийг урвуу авчээ.", "The multiplier is upside down."))],
             (f"${v[j]} = {L(c) if c.q == 1 else L(c)} \\cdot {n_(u[j])}$. $k = {L(c)} \\cdot {n_(u[i])} = {L(k)}$.", f"${v[j]} = {L(c)} \\cdot {n_(u[j])}$. $k = {L(c)} \\cdot {n_(u[i])} = {L(k)}$."),
             ("Нэг векторыг ямар тоогоор үржүүлбэл нөгөө нь гарах вэ?", "What number turns one vector into the other?"), [f"Eq(({u[i]})*({v[j]}), ({u[j]})*{s_(k)})"])


@B.kind("multi-step", 2, [((2, 1), (1, -3), 3, 2), ((1, 4), (-2, 3), 2, -1), ((3, -2), (1, 5), -1, 4)])
def _(u, v, a, b):
    w = (a * u[0] + b * v[0], a * u[1] + b * v[1])
    dd = u[0] * v[1] - u[1] * v[0]
    assert dd
    return P(f"${v2(*w)} = a{v2(*u)} + b{v2(*v)}$ байх $(a,\\ b)$ хосыг олоорой.", f"Find the pair $(a,\\ b)$ for which ${v2(*w)} = a{v2(*u)} + b{v2(*v)}$.", f"$({a},\\ {b})$",
             [(f"$({b},\\ {a})$", "swapped2", ("$a$ ба $b$-ийн байрыг сольжээ.", "$a$ and $b$ are swapped.")), (f"$({-a},\\ {-b})$", "check-sub"), (f"$({w[0]},\\ {w[1]})$", "vector", ("Энэ нь өгсөн векторын координат. Үржүүлэгчдийг олох хэрэгтэй.", "Those are the components of the given vector. The multipliers are wanted.")), (f"$({a},\\ {-b})$", "check-sub")],
             (f"Координат бүрээр: ${comb(u[0], v[0], 'a', 'b')} = {w[0]}$, ${comb(u[1], v[1], 'a', 'b')} = {w[1]}$. Системээс $a = {a}$, $b = {b}$.", f"By components: ${comb(u[0], v[0], 'a', 'b')} = {w[0]}$, ${comb(u[1], v[1], 'a', 'b')} = {w[1]}$. The system gives $a = {a}$, $b = {b}$."),
             ("Координат бүрээс нэг тэгшитгэл гарна.", "Each component gives one equation."), [f"{a}*({u[0]})+({b})*({v[0]}) == {w[0]}", f"{a}*({u[1]})+({b})*({v[1]}) == {w[1]}"])


@B.kind("compare", 2, [((3, 4), (-3, -4), "<", "<"), ((1, 2), (2, 4), "=", "="), ((5, 0), (0, 12), "<", "<")])
def _(u, v, sg_, _x):
    s = ln(u[0] + v[0], u[1] + v[1])
    t = ln(*u) + ln(*v)
    assert (s < t) == (sg_ == "<") and (sp.simplify(s - t) == 0) == (sg_ == "=")
    other = ("Хоёр талын утгыг тус тусад нь бодоод жишээрэй.", "Work out the two sides separately and compare.")
    return P(f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$. $|{U} + {V_}|$ ба $|{U}| + |{V_}|$-г жишээрэй. Хооронд нь тавих $<$, $>$ эсвэл $=$ тэмдгийг бичээрэй.", f"${U} = {v2(*u)}$ and ${V_} = {v2(*v)}$. Compare $|{U} + {V_}|$ and $|{U}| + |{V_}|$. Write the sign $<$, $>$ or $=$ that goes between them.", f"${sg_}$",
             [(f"${c}$", "compare", other) for c in ("<", ">", "=") if c != sg_] + [(("жиших боломжгүй", "cannot be compared"), "compare", ("Хоёр тал хоёулаа тоо тул жишиж болно.", "Both sides are numbers, so they can be compared."))],
             (f"$|{U} + {V_}| = {L(s)}$, $|{U}| + |{V_}| = {L(ln(*u))} + {L(ln(*v))}$. " + (f"Векторууд ижил чиглэлтэй тул тэнцүү." if sg_ == "=" else "Векторууд ижил чиглэлтэй биш тул нийлбэрийнх нь урт бага."), f"$|{U} + {V_}| = {L(s)}$, $|{U}| + |{V_}| = {L(ln(*u))} + {L(ln(*v))}$. " + ("The vectors have the same direction, so the two are equal." if sg_ == "=" else "The vectors do not have the same direction, so their sum is shorter.")),
             ("Нийлбэр вектор ямар урттай вэ?", "How long is the sum of the vectors?"), [f"Eq({s_(s)}, sqrt(({u[0]+v[0]})**2+({u[1]+v[1]})**2))"])


# === C: unit vectors and direction ========================================
C = Part("C", 1, ("Нэгж вектор ба чиглэл", "Unit vectors and direction"),
         ("Чиглэлийг нэгж вектороор, хэмжээг тоогоор өгнө.", "A unit vector gives the direction and a number gives the size."), ("Нэгж вектор олж, өгсөн урт, чиглэлтэй векторыг бичнэ.", "Find a unit vector and write a vector with a given length and direction."),
         (f"${V_}$-ийн чиглэлтэй нэгж вектор нь $\\frac{{{V_}}}{{|{V_}|}}$. Үүнийг $r$-ээр үржүүлбэл ижил чиглэлтэй, $r$ урттай вектор гарна. $x$ тэнхлэгийн эерэг чиглэлээс $\\theta$ өнцөг үүсгэх $r$ урттай вектор $\\langle r\\cos\\theta,\\ r\\sin\\theta \\rangle$. $\\vec{{i}} = \\langle 1,\\ 0 \\rangle$, $\\vec{{j}} = \\langle 0,\\ 1 \\rangle$.",
          f"The unit vector in the direction of ${V_}$ is $\\frac{{{V_}}}{{|{V_}|}}$. Multiplied by $r$ it gives the vector of length $r$ in that direction. A vector of length $r$ at an angle $\\theta$ to the positive $x$-axis is $\\langle r\\cos\\theta,\\ r\\sin\\theta \\rangle$. $\\vec{{i}} = \\langle 1,\\ 0 \\rangle$, $\\vec{{j}} = \\langle 0,\\ 1 \\rangle$."))


@C.kind("direct", 1, [((9, -12),), ((-10, 24),), ((-16, -30),)])
def _(v):
    n = int(ln(*v))
    r = (Q(v[0], n), Q(v[1], n))
    big = max(abs(v[0]), abs(v[1]))
    return P(f"${v2(*v)}$ вектортой ижил чиглэлтэй нэгж векторыг координатаар бичээрэй.", f"Write with its components the unit vector in the same direction as ${v2(*v)}$.", vm(*r),
             [(vm(-r[0], -r[1]), "opposite"), (vm(Q(v[0], big), Q(v[1], big)), "divided-by-component", ("Координатын аль нэгэнд биш, векторын уртад хуваана.", "Divide by the length of the vector, not by one of its components.")), (vm(r[1], r[0]), "swapped"), (vm(Q(v[0], 2), Q(v[1], 2)), "not-unit")],
             (f"Урт нь ${n}$. Координат бүрийг ${n}$-д хуваавал ${v2(*r)}$.".replace(f"${n}$-д хуваавал", "уртад хуваавал"), f"The length is ${n}$. Dividing each component by the length gives ${v2(*r)}$."), ("Эхлээд векторын уртыг олоорой.", "Find the length of the vector first."), [f"Rational({v[0]},{n})**2+Rational({v[1]},{n})**2 == 1", f"sqrt(({v[0]})**2+({v[1]})**2) == {n}"])


@C.kind("multi-step", 2, [((3, -4), 15), ((-5, 12), 26), ((8, 6), 25)])
def _(v, r):
    n = int(ln(*v))
    c = Q(r, n)
    a = (-c * v[0], -c * v[1])
    return P(f"Урт нь ${r}$ бөгөөд ${v2(*v)}$ векторын эсрэг чиглэлтэй векторыг координатаар бичээрэй.", f"Write with its components the vector of length ${r}$ whose direction is opposite to ${v2(*v)}$.", vm(*a),
             [(vm(-a[0], -a[1]), "same-direction", ("Энэ вектор ижил чиглэлтэй. Эсрэг чиглэлтэй нь хэрэгтэй.", "This vector has the same direction. The opposite one is wanted.")), (vm(-r * v[0], -r * v[1]), "not-divided", ("Эхлээд нэгж вектор болгоогүй байна.", "It was not turned into a unit vector first.")), (vm(a[0], -a[1]), "sign"), (vm(-v[0], -v[1]), "not-unit")],
             (f"$|{v2(*v)}| = {n}$. Үржүүлэгч нь $-\\frac{{{r}}}{{{n}}} = {L(-c)}$. Вектор ${v2(*a)}$.".replace(f"-\\frac{{{r}}}{{{n}}} = {L(-c)}", f"-{r} \\div {n} = {L(-c)}"), f"$|{v2(*v)}| = {n}$. The multiplier is $-{r} \\div {n} = {L(-c)}$. The vector is ${v2(*a)}$."),
             ("Эсрэг чиглэлтэй нэгж векторыг хэд дахин уртасгах вэ?", "How many times must the opposite unit vector be stretched?"), [f"sqrt({s_(a[0])}**2+{s_(a[1])}**2) == {r}"])


@C.kind("direct", 1, [((3, -2), (-1, 4), 2), ((-4, 1), (2, -3), 3), ((5, 6), (7, -1), 2)])
def _(u, v, k):
    r = (k * u[0] - v[0], k * u[1] - v[1])
    I, J = "\\vec{i}", "\\vec{j}"
    c = lambda a: comb(a[0], a[1], I, J)
    return P(f"${U} = {c(u)}$, ${V_} = {c(v)}$ бол ${k}{U} - {V_}$ векторыг ${I}$, ${J}$-ээр илэрхийлээрэй.", f"${U} = {c(u)}$ and ${V_} = {c(v)}$. Write ${k}{U} - {V_}$ in terms of ${I}$ and ${J}$.", f"${c(r)}$",
             [(f"${c((k*u[0]+v[0], k*u[1]+v[1]))}$", "added", ("Хасахын оронд нэмжээ.", "The vectors were added instead of subtracted.")), (f"${c((r[0], k*u[1]+v[1]))}$", "sign3", ("Хасахдаа хаалт нээхэд тэмдэг бүр өөрчлөгдөнө.", "When a vector is subtracted, the sign of each of its terms changes.")), (f"${c((r[1], r[0]))}$", "swapped"), (f"${c((u[0]-v[0], u[1]-v[1]))}$", "not-scaled", (f"${U}$-г тоогоор үржүүлээгүй байна.", f"${U}$ was not multiplied by its number."))],
             (f"${k}{U} = {c((k*u[0], k*u[1]))}$. ${I}$-ийн коэффициент ${k*u[0]} - {n_(v[0])} = {r[0]}$, ${J}$-ийнх ${k*u[1]} - {n_(v[1])} = {r[1]}$.", f"${k}{U} = {c((k*u[0], k*u[1]))}$. The coefficient of ${I}$ is ${k*u[0]} - {n_(v[0])} = {r[0]}$ and that of ${J}$ is ${k*u[1]} - {n_(v[1])} = {r[1]}$."),
             (f"${I}$ ба ${J}$-г төсөөтэй гишүүд шиг эмхэтгээрэй.", f"Collect ${I}$ and ${J}$ the way you collect like terms."), [f"{k}*({u[0]})-({v[0]}) == {r[0]}", f"{k}*({u[1]})-({v[1]}) == {r[1]}"])


@C.kind("direct", 2, [(6, 150), (10, 300), (4, 225)])
def _(r, t):
    c, s = r * sp.cos(sp.rad(t)), r * sp.sin(sp.rad(t))
    return P(f"Вектор $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг ${t}^\\circ$ өнцөг үүсгэнэ. Урт нь ${r}$. Координатыг нь яг утгаар бичээрэй.", f"A vector has length ${r}$ and makes an angle of ${t}^\\circ$ with the positive $x$-axis, measured anticlockwise. Write its exact components.", vm(c, s),
             [(vm(-c, -s), "opposite"), (vm(s, c), "sin-cos", ("Эхний координат нь косинусаар, хоёр дахь нь синусаар гарна.", "The first component uses the cosine and the second the sine.")), (vm(abs(c), abs(s)), "sign4", ("Өнцөг аль мөчид байгааг хараад тэмдгийг тавиарай.", "Look at the quadrant of the angle for the signs.")), (vm(-c, s), "sign4", ("Өнцөг аль мөчид байгааг хараад тэмдгийг тавиарай.", "Look at the quadrant of the angle for the signs.")), (vm(c / r, s / r), "not-unit")],
             (f"$\\langle {r}\\cos {t}^\\circ,\\ {r}\\sin {t}^\\circ \\rangle = {v2(c, s)}$.", f"$\\langle {r}\\cos {t}^\\circ,\\ {r}\\sin {t}^\\circ \\rangle = {v2(c, s)}$."), ("Нэгж тойрог дээрх цэгийн координатыг уртаар нь үржүүлээрэй.", "Multiply the coordinates of the point on the unit circle by the length."), [z(f"{r}*cos({t}*pi/180)", s_(c)), z(f"{r}*sin({t}*pi/180)", s_(s))])


@C.kind("reverse", 2, [((-sp.sqrt(3), 1), 150), ((-2, -2), 225), ((3, -3 * sp.sqrt(3)), 300)])
def _(v, t):
    n = ln(*v)
    assert abs(math.degrees(math.atan2(float(v[1]), float(v[0]))) % 360 - t) < 1e-9
    ref = {150: 30, 225: 45, 300: 60}[t]
    rs = [ref, 180 - ref, 360 - ref, 180 + ref]
    return P(f"${v2(*v)}$ вектор $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг хэдэн градусын өнцөг үүсгэх вэ? $0^\\circ$-аас $360^\\circ$ хүртэлх утгыг бичээрэй.", f"How many degrees is the angle that ${v2(*v)}$ makes with the positive $x$-axis, measured anticlockwise? Give a value from $0^\\circ$ to $360^\\circ$.", deg(t),
             [(deg(k), "quadrant", ("Векторын координатын тэмдгээр мөчийг нь тогтоогоорой.", "Use the signs of the components to find the quadrant.")) for k in rs if k != t],
             (f"Урт нь ${L(n)}$. $\\cos\\theta = {L(sp.nsimplify(v[0])/n)}$, $\\sin\\theta = {L(sp.nsimplify(v[1])/n)}$ тул $\\theta = {t}^\\circ$.", f"The length is ${L(n)}$. $\\cos\\theta = {L(sp.nsimplify(v[0])/n)}$ and $\\sin\\theta = {L(sp.nsimplify(v[1])/n)}$, so $\\theta = {t}^\\circ$."),
             ("Векторыг нэгж болгоод нэгж тойрогтой жишээрэй.", "Turn it into a unit vector and compare with the unit circle."), [z(f"cos({t}*pi/180)", s_(sp.nsimplify(v[0]) / n)), z(f"sin({t}*pi/180)", s_(sp.nsimplify(v[1]) / n))])


@C.kind("reverse", 1, [("0.6", 0), ("-0.28", 0), ("0.96", 1)])
def _(a, i):
    k = sp.sqrt(1 - Q(a) ** 2)
    assert k.is_Rational
    ks = f"{float(k):g}"
    s = f"\\langle {a},\\ k \\rangle" if i == 0 else f"\\langle k,\\ {a} \\rangle"
    return P(f"${s}$ нь нэгж вектор. $k$-гийн бүх утгыг аравтын бутархайгаар бичээрэй.", f"${s}$ is a unit vector. Write all values of $k$ as decimals.", f"$k = -{ks},\\ {ks}$",
             [(f"$k = {ks}$", "one-only"), (f"$k = {float(1-abs(Q(a))):g}$", "added-lengths"), (f"$k = -{float(k*k):g},\\ {float(k*k):g}$", "no-root2", ("Энэ нь $k^2$-ын утга. Язгуур гаргах үлджээ.", "That is the value of $k^2$. The root still has to be taken."))],
             (f"$k^2 = 1 - {n_(sp.Symbol('q')) if 0 else ('(' + a + ')' if a[0] == '-' else a)}^2 = {float(k*k):g}$. $k = -{ks},\\ {ks}$.", f"$k^2 = 1 - {'(' + a + ')' if a[0] == '-' else a}^2 = {float(k*k):g}$. $k = -{ks},\\ {ks}$."), ("Нэгж векторын урт $1$.", "A unit vector has length $1$."), [f"{S_(a)}**2+{S_(ks)}**2 == 1"])


def S_(t):
    q = Q(t)
    return f"Rational({q.p},{q.q})"


@C.kind("compare", 2, [((4, 6), (1, 7), (-6, -3)), ((-4, 7), (8, 0), (-6, 5)), ((8, -3), (6, 7), (-3, 9))])
def _(u, v, w):
    d = {U: u, V_: v, W_: w}
    q = {k: a[0] ** 2 + a[1] ** 2 for k, a in d.items()}
    o = sorted(d, key=lambda k: q[k])
    assert len(set(q.values())) == 3
    ch = lambda s: "$" + " < ".join(f"|{k}|" for k in s) + "$"
    return P(f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$, ${W_} = {v2(*w)}$. $|{U}|$, $|{V_}|$, $|{W_}|$-г багаас их рүү $<$ тэмдгээр жагсаагаарай.", f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$, ${W_} = {v2(*w)}$. Write $|{U}|$, $|{V_}|$ and $|{W_}|$ in order from smallest to largest with $<$ signs.", ch(o),
             [(ch(x), "order", ("Уртын квадратуудыг бодоод дахин жишээрэй.", "Work out the squares of the lengths and compare again.")) for x in ([o[1], o[0], o[2]], [o[0], o[2], o[1]], [o[2], o[1], o[0]])],
             (f"Уртын квадрат: $|{U}|^2 = {q[U]}$, $|{V_}|^2 = {q[V_]}$, $|{W_}|^2 = {q[W_]}$. Квадрат нь их бол урт нь их.", f"The squares of the lengths are $|{U}|^2 = {q[U]}$, $|{V_}|^2 = {q[V_]}$, $|{W_}|^2 = {q[W_]}$. The larger the square, the longer the vector."),
             ("Язгуур гаргахгүйгээр жишиж болно.", "They can be compared without taking roots."), [f"{q[o[0]]} < {q[o[1]]}", f"{q[o[1]]} < {q[o[2]]}"])


@C.kind("figure", 2, [((-4, -2), (4, 4), 5), ((4, 5), (1, 1), 10), ((-3, 4), (5, -2), 5)])
def _(a, b, d):
    v = (b[0] - a[0], b[1] - a[1])
    n = int(ln(*v))
    c = Q(d, n)
    r = (a[0] + c * v[0], a[1] + c * v[1])
    o = (a[0] - c * v[0], a[1] - c * v[1])
    f = lambda t: f"$({L(t[0])},\\ {L(t[1])})$"
    return P(f"Дрон зурагт өгсөн $A$ цэгээс $B$ цэгийн чиглэлд шулуун нисэж, ${d}$ нэгж яваад зогсов. Зогссон цэгийн координатыг олоорой.", f"A drone flies in a straight line from the point $A$ in the figure, in the direction of $B$, and stops after ${d}$ units. Find the coordinates of the point where it stops.", f(r),
             [(f(o), "opposite"), (f((c * v[0], c * v[1])), "vector-is-point", ("Энэ нь шилжилтийн вектор. Түүнийг $A$ цэгийн координат дээр нэмнэ.", "That is the displacement. Add it to the coordinates of $A$.")), (f((a[0] + d, a[1] + d)), "both-added", (f"Координат бүр дээр ${d}$-ыг нэмж болохгүй. Чиглэлийг нэгж вектороор олоорой.", f"${d}$ cannot be added to each coordinate. Use a unit vector for the direction.")), (f((b[0] - v[0] * c * Q(1, 2), b[1] - v[1] * c * Q(1, 2))), "not-from-a", ("$A$ цэгээс явсан зай таарахгүй байна.", "The distance from $A$ is not right."))],
             (f"${ov('AB')} = {v2(*v)}$, урт нь ${n}$. Нэгж векторыг ${d}$-аар үржүүлбэл ${v2(c*v[0], c*v[1])}$. Үүнийг $A$ дээр нэмбэл {f(r)}.", f"${ov('AB')} = {v2(*v)}$ has length ${n}$. The unit vector times ${d}$ is ${v2(c*v[0], c*v[1])}$. Added to $A$ this gives {f(r)}."),
             (f"${ov('AB')}$-ийн чиглэлтэй нэгж векторыг олоорой.", f"Find the unit vector in the direction of ${ov('AB')}$."), [f"sqrt(({s_(r[0])}-({a[0]}))**2+({s_(r[1])}-({a[1]}))**2) == {d}"],
             fig=plane(x=(-5, 6), y=(-4, 6), points=[(*a, "A"), (*b, "B")], paths=[[a, b]]))


# === D: geometry with vectors =============================================
D = Part("D", 2, ("Геометр дэх вектор", "Vectors in geometry"),
         ("Зургийн талуудыг цөөн вектороор илэрхийлж, дүгнэлт гаргана.", "Write the sides of a figure with a few vectors and draw conclusions."), ("Геометрийн дүрсийн дүгнэлтийг вектороор батална.", "Use vectors to prove facts about geometric figures."),
         ("Нэг цэгээс нөгөө рүү очих замыг мэдэгдэж буй векторуудаар нийлүүлнэ: $\\overrightarrow{AC} = \\overrightarrow{AB} + \\overrightarrow{BC}$. $\\overrightarrow{AB}$ ба $\\overrightarrow{AC}$ параллель бол $A$, $B$, $C$ нэг шулуун дээр оршино. Дунд цэгт хүрэх вектор бүтэн векторын хагас.",
          "Build a path from one point to another out of known vectors: $\\overrightarrow{AC} = \\overrightarrow{AB} + \\overrightarrow{BC}$. If $\\overrightarrow{AB}$ and $\\overrightarrow{AC}$ are parallel, then $A$, $B$ and $C$ lie on one line. The vector to a midpoint is half of the whole vector."))


def hexagon():
    pts = {k: (3 * math.cos(math.radians(t)), 3 * math.sin(math.radians(t))) for k, t in zip("ABCDEF", (180, 120, 60, 0, 300, 240))}
    pts["O"] = (0, 0)
    ob = [seg("B", "C"), seg("C", "D"), seg("D", "E"), seg("E", "F")]
    ob += garrow(pts, "A", "B", "a", color="accent") + garrow(pts, "A", "F", "b", color="accent")
    return geo_fig(pts, ob, show=tuple("ABCDEF"), height=190)


@D.kind("figure", 2, [("AD", 2, 2, "Төвийг $O$ гэвэл $\\overrightarrow{AO} = \\vec{a} + \\vec{b}$. $\\overrightarrow{AD}$ нь үүнээс хоёр дахин урт.", "With $O$ the centre, $\\overrightarrow{AO} = \\vec{a} + \\vec{b}$. $\\overrightarrow{AD}$ is twice as long."),
                      ("AC", 2, 1, "Төвийг $O$ гэвэл $\\overrightarrow{BC} = \\overrightarrow{AO} = \\vec{a} + \\vec{b}$. $\\overrightarrow{AC} = \\overrightarrow{AB} + \\overrightarrow{BC}$.", "With $O$ the centre, $\\overrightarrow{BC} = \\overrightarrow{AO} = \\vec{a} + \\vec{b}$. $\\overrightarrow{AC} = \\overrightarrow{AB} + \\overrightarrow{BC}$."),
                      ("BF", -1, 1, "$B$-ээс $A$ руу $-\\vec{a}$, $A$-аас $F$ рүү $\\vec{b}$.", "From $B$ to $A$ is $-\\vec{a}$ and from $A$ to $F$ is $\\vec{b}$.")])
def _(s, p, q, mn, en):
    h = {k: (math.cos(math.radians(t)), math.sin(math.radians(t))) for k, t in zip("ABCDEF", (180, 120, 60, 0, 300, 240))}
    d = lambda a, b: (h[b][0] - h[a][0], h[b][1] - h[a][1])
    a, b, r = d("A", "B"), d("A", "F"), d(*s)
    assert abs(p * a[0] + q * b[0] - r[0]) < 1e-9 and abs(p * a[1] + q * b[1] - r[1]) < 1e-9
    ans = comb(p, q)
    bad = [x for x in [(1, 1), (q, p) if p != q else (2, 1), (1, -1), (2, 0), (1, 2)] if x != (p, q)]
    return P(f"$ABCDEF$ нь зөв зургаан өнцөгт, ${A_} = {ov('AB')}$, ${B_} = {ov('AF')}$. ${ov(s)}$ векторыг ${A_}$, ${B_}$-ээр илэрхийлээрэй.", f"$ABCDEF$ is a regular hexagon with ${A_} = {ov('AB')}$ and ${B_} = {ov('AF')}$. Write ${ov(s)}$ in terms of ${A_}$ and ${B_}$.", f"${ans}$",
             [(f"${comb(*x)}$", "path", (f"Энэ зам өөр цэгт хүргэнэ. ${s[0]}$-ээс ${s[1]}$ хүртэлх замыг зураг дээр дагаарай.".replace("$A$-ээс", "$A$-аас"), f"This path leads to a different point. Follow the path from ${s[0]}$ to ${s[1]}$ in the figure.")) for x in bad],
             (f"{mn} Иймд ${ov(s)} = {ans}$.", f"{en} So ${ov(s)} = {ans}$."), ("Зөв зургаан өнцөгт төвөөрөө зургаан адил талт гурвалжинд хуваагдана.", "The centre cuts a regular hexagon into six equilateral triangles."),
             [z(f"{p}*({a[0]:.12f})+({q})*({b[0]:.12f})", f"{r[0]:.12f}"), z(f"{p}*({a[1]:.12f})+({q})*({b[1]:.12f})", f"{r[1]:.12f}")], fig=hexagon())


@D.kind("figure", 2, [(1, 1), (1, 2), (3, 1)])
def _(p, q):
    n = p + q
    a, b = Q(q, n), Q(p, n)
    pts = {"O": (0, 0), "A": (6, 0.6), "B": (1.6, 4.2)}
    pts["M"] = tuple(float(a) * pts["A"][i] + float(b) * pts["B"][i] for i in (0, 1))
    ob = garrow(pts, "O", "A", "a") + garrow(pts, "O", "B", "b") + [seg("A", "B")] + garrow(pts, "O", "M", color="accent")
    wrong = [(b, a, "swapped-ratio", ("Коэффициентүүдийн байрыг сольжээ. Ойр оройн вектор том коэффициенттэй.", "The coefficients are swapped. The nearer vertex has the larger one.")) if p != q else (Q(-1, 2), Q(1, 2), "half", (f"Энэ нь $\\frac{{1}}{{2}}{ov('AB')}$. ${ov('OA')}$-г нэмээгүй байна.", f"That is $\\frac{{1}}{{2}}{ov('AB')}$. ${ov('OA')}$ was not added.")),
             (Q(1), Q(1), "sum", (f"Энэ нь $OA$, $OB$ талтай параллелограммын диагональ.", f"That is the diagonal of the parallelogram with sides $OA$ and $OB$.")), (Q(1), b, "minus-lost", (f"${ov('AB')} = {B_} - {A_}$. $-{A_}$ гишүүнийг мартжээ.", f"${ov('AB')} = {B_} - {A_}$. The term $-{A_}$ was forgotten.")), (a, -b, "sign", (f"${ov('AB')}$-г ${A_} - {B_}$ гэж авчээ. Эсэргээр байх ёстой.".replace("Эсэргээр", "Эсрэгээр"), f"${ov('AB')}$ was taken as ${A_} - {B_}$. It is the other way round."))]
    return P(f"${ov('OA')} = {A_}$, ${ov('OB')} = {B_}$. $M$ нь $AB$ хэрчим дээр оршино, $AM : MB = {p} : {q}$. ${ov('OM')}$-г ${A_}$, ${B_}$-ээр илэрхийлээрэй.", f"${ov('OA')} = {A_}$ and ${ov('OB')} = {B_}$. The point $M$ is on the segment $AB$ with $AM : MB = {p} : {q}$. Write ${ov('OM')}$ in terms of ${A_}$ and ${B_}$.", f"${comb(a, b)}$",
             [(f"${comb(x, y)}$", t, f) for x, y, t, f in wrong], (f"${ov('OM')} = {A_} + {L(b)}({B_} - {A_}) = {comb(a, b)}$.", f"${ov('OM')} = {A_} + {L(b)}({B_} - {A_}) = {comb(a, b)}$."),
             (f"$O$-оос $A$, дараа нь $A$-аас $M$ хүртэл яваарай.", f"Go from $O$ to $A$ and then from $A$ to $M$."), [f"1-Rational({p},{n}) == Rational({q},{n})"], fig=geo_fig(pts, ob, show=("O", "A", "B", "M"), height=180))


@D.kind("reverse", 2, [((1, 2), (4, 8), (6, None)), ((-3, 5), (1, -1), (None, -7)), ((2, -4), (-4, -1), (-10, None))])
def _(a, b, c):
    v = (b[0] - a[0], b[1] - a[1])
    i = c.index(None)
    j = 1 - i
    t = Q(c[j] - a[j], v[j])
    k = a[i] + t * v[i]
    cs = f"C({c[0]},\\ k)" if i else f"C(k,\\ {c[1]})"
    ac = f"\\langle {c[0]-a[0]},\\ k {'-' if a[1] > 0 else '+'} {abs(a[1])} \\rangle" if i else f"\\langle k {'-' if a[0] > 0 else '+'} {abs(a[0])},\\ {c[1]-a[1]} \\rangle"
    return P(f"${p2('A', *a)}$, ${p2('B', *b)}$, ${cs}$ цэгүүд нэг шулуун дээр оршино. $k$-г олоорой.", f"The points ${p2('A', *a)}$, ${p2('B', *b)}$ and ${cs}$ lie on one line. Find $k$.", f"$k = {L(k)}$",
             [(f"$k = {L(t*v[i])}$", "vector-only", (f"Энэ нь ${ov('AC')}$-ийн координат. $A$ цэгийн координатыг нэмээгүй байна.", f"That is a component of ${ov('AC')}$. The coordinate of $A$ was not added.")), (f"$k = {L(a[i] - t*v[i])}$", "sign2", ("Тэмдгийг шалгаарай. Энэ цэг шулуун дээр оршихгүй.", "Check the sign. This point is not on the line.")), (f"$k = {L(b[i] + v[i])}$" if b[i] + v[i] != k else f"$k = {L(b[i])}$", "equal-step", ("Хоёр алхмыг тэнцүү гэж үзжээ. Үржүүлэгчийг мэдэгдэж буй координатаас олоорой.", "The two steps were taken as equal. Find the multiplier from the known coordinate."))],
             (f"${ov('AB')} = {v2(*v)}$, ${ov('AC')} = {ac}$ параллель. Үржүүлэгч нь ${L(t)}$ тул ${L(t)} \\cdot {n_(v[i])} = {L(t*v[i])}$, $k = {L(k)}$.", f"${ov('AB')} = {v2(*v)}$ and ${ov('AC')} = {ac}$ are parallel. The multiplier is ${L(t)}$, so ${L(t)} \\cdot {n_(v[i])} = {L(t*v[i])}$ and $k = {L(k)}$."),
             (f"${ov('AB')}$ ба ${ov('AC')}$ параллель байна.", f"${ov('AB')}$ and ${ov('AC')}$ are parallel."), [f"Eq(({v[i]})*({c[j]-a[j]}), ({v[j]})*({s_(k)}-({a[i]})))"])


@D.kind("multi-step", 3, [((8, 2), (-2, 6)), ((10, -4), (4, 8)), ((3, 9), (-7, 1))])
def _(p, q):
    r = (Q(p[0] - q[0], 2), Q(p[1] - q[1], 2))
    s = (Q(p[0] + q[0], 2), Q(p[1] + q[1], 2))
    return P(f"$ABCD$ параллелограммын диагоналиуд ${ov('AC')} = {v2(*p)}$, ${ov('BD')} = {v2(*q)}$. ${ov('AB')}$ векторыг координатаар бичээрэй.", f"The diagonals of the parallelogram $ABCD$ are ${ov('AC')} = {v2(*p)}$ and ${ov('BD')} = {v2(*q)}$. Write ${ov('AB')}$ with its components.", vm(*r),
             [(vm(*s), "other-side", (f"Энэ нь ${ov('AD')}$.", f"That is ${ov('AD')}$.")), (vm(2 * r[0], 2 * r[1]), "not-halved", ("Диагоналиудын хагасыг авна. Хоёрт хуваагаагүй байна.", "Halves of the diagonals are needed. The division by two is missing.")), (vm(-r[0], -r[1]), "opposite")],
             (f"${ov('AB')} + {ov('AD')} = {ov('AC')}$, ${ov('AD')} - {ov('AB')} = {ov('BD')}$. Эхнийхээс хоёр дахийг хасвал $2{ov('AB')} = {v2(2*r[0], 2*r[1])}$, ${ov('AB')} = {v2(*r)}$.", f"${ov('AB')} + {ov('AD')} = {ov('AC')}$ and ${ov('AD')} - {ov('AB')} = {ov('BD')}$. Subtracting the second from the first gives $2{ov('AB')} = {v2(2*r[0], 2*r[1])}$, so ${ov('AB')} = {v2(*r)}$."),
             (f"Хоёр диагоналийг ${ov('AB')}$ ба ${ov('AD')}$-ээр илэрхийлээрэй.", f"Write both diagonals with ${ov('AB')}$ and ${ov('AD')}$."), [f"{s_(r[0])}+{s_(s[0])} == {p[0]}", f"{s_(s[1])}-{s_(r[1])} == {q[1]}"])


@D.kind("reverse", 3, [((-3, 1), (5, 2), (4, -6)), ((2, 7), (-4, 3), (-1, -1)), ((0, -5), (6, 4), (-3, 7))])
def _(a, b, c):
    x, y = Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3)
    O3 = "\\vec{0}"
    return P(f"${p2('A', *a)}$, ${p2('B', *b)}$, ${p2('C', *c)}$ цэгүүд өгөгдөв. ${ov('PA')} + {ov('PB')} + {ov('PC')} = {O3}$ байх $P$ цэгийн координатыг олоорой.", f"The points ${p2('A', *a)}$, ${p2('B', *b)}$ and ${p2('C', *c)}$ are given. Find the coordinates of the point $P$ for which ${ov('PA')} + {ov('PB')} + {ov('PC')} = {O3}$.", f"$({L(x)},\\ {L(y)})$",
             [(f"$({L(3*x)},\\ {L(3*y)})$", "not-divided", ("Энэ нь координатуудын нийлбэр. Гурвын нэгийг нь авна.", "Those are the sums of the coordinates. One third of them is needed.")), (f"$({L(-x)},\\ {L(-y)})$", "opposite2", ("Тэмдгийг шалгаарай: векторыг олохдоо $P$-г хасна.", "Check the signs: $P$ is the one subtracted in each vector.")), (f"$({L(3*x/2)},\\ {L(3*y/2)})$", "halved", ("Гурван вектор байгаа тул хоёрт биш, гурвад хуваана.", "There are three vectors, so divide by three, not by two."))],
             (f"$P(x,\\ y)$ гэвэл ${3*x} - 3x = 0$, ${3*y} - 3y = 0$. $P$ цэг $({L(x)},\\ {L(y)})$.", f"With $P(x,\\ y)$, ${3*x} - 3x = 0$ and ${3*y} - 3y = 0$. $P$ is $({L(x)},\\ {L(y)})$."),
             (f"$P(x,\\ y)$ гэж аваад координат тус бүрээр нэмээрэй.", f"Take $P(x,\\ y)$ and add component by component."), [f"{a[0]}+({b[0]})+({c[0]})-3*{s_(x)} == 0", f"{a[1]}+({b[1]})+({c[1]})-3*{s_(y)} == 0"])


@D.kind("figure", 2, [((3, 1), (-1, 2), (1, 5)), ((2, -1), (1, 2), (3, -4)), ((1, 3), (3, 1), (-3, 7))])
def _(a, b, c):
    dd = a[0] * b[1] - a[1] * b[0]
    p, q = Q(c[0] * b[1] - c[1] * b[0], dd), Q(a[0] * c[1] - a[1] * c[0], dd)
    assert p.q == q.q == 1 and p * q
    y = (min(-2, a[1] - 1, c[1] - 1), max(c[1], 3) + 1)
    return P(f"Зурагт өгсөн векторуудын хувьд ${ov('OC')} = p{ov('OA')} + q{ov('OB')}$. $(p,\\ q)$ хосыг олоорой.", f"For the vectors in the figure ${ov('OC')} = p{ov('OA')} + q{ov('OB')}$. Find the pair $(p,\\ q)$.", f"$({p},\\ {q})$",
             [(f"$({q},\\ {p})$" if p != q else f"$({p+1},\\ {q})$", "swapped2", ("Энэ хосыг орлуулбал $C$ цэгт хүрэхгүй. $p$, $q$-г шалгаарай.", "With this pair you do not reach $C$. Check $p$ and $q$.")), (f"$({c[0]},\\ {c[1]})$", "point", ("Энэ нь $C$ цэгийн координат.", "Those are the coordinates of $C$.")), (f"$({p},\\ {-q})$", "check-sub"), (f"$({-p},\\ {q})$", "check-sub")],
             (f"${ov('OA')} = {v2(*a)}$, ${ov('OB')} = {v2(*b)}$, ${ov('OC')} = {v2(*c)}$. ${comb(a[0], b[0], 'p', 'q')} = {c[0]}$, ${comb(a[1], b[1], 'p', 'q')} = {c[1]}$. $p = {p}$, $q = {q}$.",) * 2,
             ("Гурван векторыг координатаар уншаад хоёр тэгшитгэл бичээрэй.", "Read the three vectors as components and write two equations."), [f"{p}*({a[0]})+({q})*({b[0]}) == {c[0]}", f"{p}*({a[1]})+({q})*({b[1]}) == {c[1]}"],
             fig=plane(x=(-4, 5), y=y, points=[(0, 0, "O"), (*a, "A"), (*b, "B"), (*c, "C")], paths=ar((0, 0), a) + ar((0, 0), b) + ar((0, 0), c)))


@D.kind("figure", 2, [((-3, -1), (1, 1), (3, 4), (-3, 1)), ((-2, -2), (2, -1), (3, 3), (-1, 2)), ((-3, 0), (0, -2), (3, 1), (0, 4))])
def _(a, b, c, d):
    vs = [(q[0] - p[0], q[1] - p[1]) for p, q in ((a, b), (d, c), (b, c), (a, d))]
    par_ = lambda u, v: u[0] * v[1] == u[1] * v[0]
    n = par_(vs[0], vs[1]) + par_(vs[2], vs[3])
    ab, dc, bc, ad = (v2(*x) for x in vs)
    pc = lambda t, k: {"mn": ("параллель" if t else "параллель биш"), "en": ("parallel" if t else "not parallel")}[k]
    return P("Зурагт $ABCD$ дөрвөн өнцөгт өгчээ. Энэ дөрвөн өнцөгт хэдэн хос параллель талтай вэ?", "The figure shows the quadrilateral $ABCD$. How many pairs of parallel sides does it have?", f"${n}$",
             [(f"${k}$", "count", ("Эсрэг талуудыг вектороор бичээд, нэгийг нь ямар нэг тоогоор үржүүлэхэд нөгөө нь гарах эсэхийг шалгаарай.", "Write opposite sides as vectors and check whether one is a multiple of the other.")) for k in (0, 1, 2, 4) if k != n],
             (f"${ov('AB')} = {ab}$, ${ov('DC')} = {dc}$: {pc(par_(vs[0], vs[1]), 'mn')}. ${ov('BC')} = {bc}$, ${ov('AD')} = {ad}$: {pc(par_(vs[2], vs[3]), 'mn')}.", f"${ov('AB')} = {ab}$, ${ov('DC')} = {dc}$: {pc(par_(vs[0], vs[1]), 'en')}. ${ov('BC')} = {bc}$, ${ov('AD')} = {ad}$: {pc(par_(vs[2], vs[3]), 'en')}."),
             ("Нүдээр биш, координатаар шалгаарай.", "Check with components, not by eye."), [("Eq" if par_(vs[k], vs[k + 1]) else "Ne") + f"({vs[k][0]*vs[k+1][1]}, {vs[k][1]*vs[k+1][0]})" for k in (0, 2)],
             fig=plane(x=(-4, 4), y=(-3, 5), points=[(*a, "A"), (*b, "B"), (*c, "C"), (*d, "D")], paths=[[a, b, c, d, a]]))


# === E: dot product =======================================================
E = Part("E", 2, ("Скаляр үржвэр", "The dot product"),
         ("Скаляр үржвэр бол тоо. Тэмдэг нь өнцгийн төрлийг хэлнэ.", "The dot product is a number. Its sign tells the kind of angle."), ("Скаляр үржвэрийг бодож, векторууд перпендикуляр эсэхийг тогтооно.", "Work out a dot product and decide whether vectors are perpendicular."),
         ("$\\langle a,\\ b \\rangle \\cdot \\langle c,\\ d \\rangle = ac + bd$. Өнцгөөр: $\\vec{u} \\cdot \\vec{v} = |\\vec{u}||\\vec{v}|\\cos\\theta$. Тэг биш векторууд перпендикуляр байвал үржвэр нь $0$. $\\vec{u} \\cdot \\vec{u} = |\\vec{u}|^2$.",
          "$\\langle a,\\ b \\rangle \\cdot \\langle c,\\ d \\rangle = ac + bd$. With the angle: $\\vec{u} \\cdot \\vec{v} = |\\vec{u}||\\vec{v}|\\cos\\theta$. For perpendicular vectors that are not zero the product is $0$. $\\vec{u} \\cdot \\vec{u} = |\\vec{u}|^2$."))


@E.kind("find-the-mistake", 1, [((4, -3), (2, 5)), ((-6, 2), (3, 7)), ((5, 8), (-4, 1))])
def _(u, v):
    a, b = u[0] * v[0], u[1] * v[1]
    return P(f"Солонго ${v2(*u)} \\cdot {v2(*v)} = {v2(a, b)}$ гэж бичжээ. Скаляр үржвэрийн зөв утгыг олоорой.", f"Solongo wrote ${v2(*u)} \\cdot {v2(*v)} = {v2(a, b)}$. Find the correct value of the dot product.", f"${a+b}$",
             [(f"${a-b}$", "dot-sign"), (vm(a, b), "vector-answer", ("Энэ нь Солонгын буруу хариу. Скаляр үржвэр нь вектор биш, тоо.", "That is Solongo's wrong answer. A dot product is a number, not a vector.")), (f"${u[0]*v[1]+u[1]*v[0]}$", "crossed", ("Эхний координатыг эхнийхээр, хоёр дахийг хоёр дахиар үржүүлнэ.", "Multiply first by first and second by second.")), (f"${a*b}$", "multiplied", ("Хоёр үржвэрийг үржүүлэхгүй, нэмнэ.", "The two products are added, not multiplied."))],
             (f"${u[0]} \\cdot {n_(v[0])} + {n_(u[1])} \\cdot {n_(v[1])} = {a} + {n_(b)} = {a+b}$.",) * 2, ("Скаляр үржвэрийн хариу вектор уу, тоо юу?", "Is a dot product a vector or a number?"), [f"{u[0]}*({v[0]})+({u[1]})*({v[1]}) == {a+b}"])


@E.kind("direct", 1, [(6, 5, 60), (4, 7, 120), (8, 3, 135)])
def _(p, q, t):
    r = p * q * sp.cos(sp.rad(t))
    o = p * q * sp.sin(sp.rad(t))
    return P(f"$|{U}| = {p}$, $|{V_}| = {q}$, хоорондох өнцөг нь ${t}^\\circ$ бол ${U} \\cdot {V_}$-г яг утгаар олоорой.", f"$|{U}| = {p}$, $|{V_}| = {q}$ and the angle between the vectors is ${t}^\\circ$. Find the exact value of ${U} \\cdot {V_}$.", m(r),
             [(f"${p*q}$", "no-cosine", ("Өнцгийн косинусаар үржүүлээгүй байна.", "It was not multiplied by the cosine of the angle.")), (m(o) if sp.simplify(o + r) != 0 else m(-r / 2), "sine" if sp.simplify(o + r) != 0 else "cosine", ("Синусын биш, косинусын утга хэрэгтэй.", "The cosine is needed, not the sine.") if sp.simplify(o + r) != 0 else WHY["arith"]), (m(-r), "sign2", ("Косинусын тэмдгийг шалгаарай.", "Check the sign of the cosine.")), (m(r / 2), "arith")],
             (f"${p} \\cdot {q} \\cdot \\cos {t}^\\circ = {p*q} \\cdot {'(' + L(sp.cos(sp.rad(t))) + ')' if t > 90 else L(sp.cos(sp.rad(t)))} = {L(r)}$.".replace("(-\\frac{1}{2})", "\\left(-\\frac{1}{2}\\right)").replace("(-\\frac{\\sqrt{2}}{2})", "\\left(-\\frac{\\sqrt{2}}{2}\\right)"),) * 2, ("Координат өгөөгүй тул өнцөгтэй томьёог хэрэглээрэй.", "No components are given, so use the formula with the angle."), [z(f"{p}*{q}*cos({t}*pi/180)", s_(r))])


@E.kind("reverse", 1, [((3, None), (4, -6)), ((None, 5), (10, 4)), ((-2, None), (9, 3))])
def _(u, v):
    i = u.index(None)
    j = 1 - i
    k = Q(-u[j] * v[j], v[i])
    s = f"\\langle k,\\ {u[1]} \\rangle" if i == 0 else f"\\langle {u[0]},\\ k \\rangle"
    eq = f"{v[0]}k + {u[1]*v[1]} = 0" if i == 0 else f"{u[0]*v[0]} {'-' if v[1] < 0 else '+'} {abs(v[1])}k = 0"
    return P(f"${s}$ ба ${v2(*v)}$ векторууд перпендикуляр бол $k$-г олоорой.", f"The vectors ${s}$ and ${v2(*v)}$ are perpendicular. Find $k$.", f"$k = {L(k)}$",
             [(f"$k = {L(-k)}$", "sign2", ("Тэгшитгэлийг бодохдоо тэмдэг дээр алджээ.", "There is a sign slip in solving the equation.")), (f"$k = {L(Q(u[j]*v[i], v[j]))}$", "parallel", ("Энэ нь параллель байх нөхцөл.", "That is the condition for parallel vectors.")), (f"$k = {L(Q(1)/k)}$", "inverted", ("Хуваах үйлдлийн дарааллыг сольжээ.", "The division was done the wrong way round."))],
             (f"Скаляр үржвэр $0$: ${eq}$, $k = {L(k)}$.", f"The dot product is $0$: ${eq}$, so $k = {L(k)}$."), ("Перпендикуляр векторуудын скаляр үржвэр хэд вэ?", "What is the dot product of perpendicular vectors?"), [f"({u[j]})*({v[j]})+({v[i]})*{s_(k)} == 0"])


@E.kind("figure", 2, [("obtuse", [((3, 1), (-2, 5)), ((4, -2), (1, 3)), ((-1, 6), (6, 1)), ((2, 2), (3, -1))], 2), ("acute", [((1, -4), (2, -1)), ((-3, 2), (-5, -6)), ((7, 1), (-1, 6)), ((0, 5), (4, 3))], 3), ("right", [((6, -4), (2, 3)), ((5, 5), (-1, 2)), ((-8, 2), (1, 4)), ((3, 7), (7, 3))], 2)])
def _(t, rows, n):
    ds = [dt(*r) for r in rows]
    assert sum((x < 0) if t == "obtuse" else (x > 0) if t == "acute" else (x == 0) for x in ds) == n
    nm = {"obtuse": ("мохоо", "obtuse", "сөрөг", "negative"), "acute": ("хурц", "acute", "эерэг", "positive"), "right": ("тэгш", "a right angle", "тэг", "zero")}[t]
    body = [[f"${i+1}$", vm(*u), vm(*v)] for i, (u, v) in enumerate(rows)]
    lst = ", ".join(f"${x}$" for x in ds)
    return P(f"Хүснэгтийн хэдэн хос векторын хоорондох өнцөг {nm[0]} вэ?" + table(["№", f"${U}$", f"${V_}$"], body), f"For how many pairs of vectors in the table is the angle between them {nm[1]}?" + table(["No.", f"${U}$", f"${V_}$"], body), f"${n}$",
             [(f"${k}$", "count", ("Хос бүрийн скаляр үржвэрийн тэмдгийг хараарай: эерэг бол хурц, $0$ бол тэгш, сөрөг бол мохоо.", "Look at the sign of each dot product: positive means acute, $0$ means a right angle, negative means obtuse.")) for k in (1, 2, 3, 4, 0) if k != n],
             (f"Скаляр үржвэрүүд дарааллаараа: {lst}. Эдгээрийн ${n}$ нь {nm[2]}.", f"The dot products in order are {lst}. Of these ${n}$ {'is' if n == 1 else 'are'} {nm[3]}."), ("Өнцгийг бодох шаардлагагүй. Зөвхөн скаляр үржвэрийн тэмдэг хангалттай.", "The angle itself is not needed. The sign of the dot product is enough."), [f"({u[0]})*({v[0]})+({u[1]})*({v[1]}) == {x}" for (u, v), x in zip(rows, ds)])


@E.kind("multi-step", 2, [(3, 4, 5, "+"), (5, 2, -6, "-"), (2, 7, 3, "-")])
def _(p, q, d, s):
    v = p * p + q * q + (2 * d if s == "+" else -2 * d)
    e = f"{U} {s} {V_}"
    r = sp.sqrt(v)
    return P(f"$|{U}| = {p}$, $|{V_}| = {q}$, ${U} \\cdot {V_} = {d}$ бол $|{e}|$-г яг утгаар олоорой.", f"$|{U}| = {p}$, $|{V_}| = {q}$ and ${U} \\cdot {V_} = {d}$. Find the exact value of $|{e}|$.", m(r),
             [(f"${v}$", "no-root"), (m(sp.sqrt(p * p + q * q)), "no-middle", (f"$2{U} \\cdot {V_}$ гишүүнийг мартжээ.", f"The term $2{U} \\cdot {V_}$ was forgotten.")), (f"${p+q if s == '+' else abs(p-q)}$", "lengths-added2", ("Уртуудыг шууд нэмж, хасаж болохгүй. Векторууд нэг шулууны дагуу биш.", "The lengths cannot simply be added or subtracted. The vectors are not along one line.")), (m(sp.sqrt(2 * (p * p + q * q) - v)), "sign2", ("Дунд гишүүний тэмдгийг шалгаарай.", "Check the sign of the middle term."))],
             (f"$|{e}|^2 = |{U}|^2 {s} 2{U} \\cdot {V_} + |{V_}|^2 = {p*p} {s} 2 \\cdot {n_(d)} + {q*q} = {v}$. $|{e}| = {L(r)}$.",) * 2, (f"$|{e}|^2 = ({e}) \\cdot ({e})$. Хаалтыг ердийнхөөрөө задална.", f"$|{e}|^2 = ({e}) \\cdot ({e})$. The brackets expand in the usual way."), [f"{p}**2+{q}**2{s}2*({d}) == {v}"])


@E.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [
        lambda: asn(f"Хэрэв ${U} \\cdot {V_} = 0$ бол ${U}$, ${V_}$-ийн ядаж нэг нь тэг вектор.", f"If ${U} \\cdot {V_} = 0$, then at least one of ${U}$ and ${V_}$ is the zero vector.", "sometimes",
                    ("$\\langle 2,\\ 3 \\rangle \\cdot \\langle 3,\\ -2 \\rangle = 0$ боловч аль нь ч тэг вектор биш. Харин нэг нь тэг вектор бол үржвэр нь бас $0$.", "$\\langle 2,\\ 3 \\rangle \\cdot \\langle 3,\\ -2 \\rangle = 0$ although neither is zero. If one of them is the zero vector, the product is $0$ as well."),
                    ("Перпендикуляр векторуудыг бодоод үзээрэй.", "Think of perpendicular vectors."), ("Хоёр перпендикуляр вектор, мөн нэг тэг вектортой жишээ шалгаарай.", "Test two perpendicular vectors and also an example with a zero vector."), ("зөвхөн нэгж векторын хувьд үнэн", "true only for unit vectors")),
        lambda: asn(f"${U}$, ${V_}$ нь нэгж вектор бол ${U} \\cdot {V_} = 2$.", f"If ${U}$ and ${V_}$ are unit vectors, then ${U} \\cdot {V_} = 2$.", "never",
                    (f"${U} \\cdot {V_} = 1 \\cdot 1 \\cdot \\cos\\theta$. Энэ нь $1$-ээс их байж чадахгүй.", f"${U} \\cdot {V_} = 1 \\cdot 1 \\cdot \\cos\\theta$, which cannot be more than $1$."),
                    ("Өнцөгтэй томьёог бичээрэй.", "Write the formula with the angle."), ("Косинусын хамгийн их утга хэд болохыг бодоорой.", "Think of the greatest value a cosine can have.")),
        lambda: asn(f"Дурын ${U}$, ${V_}$ векторын хувьд $|{U} \\cdot {V_}| \\le |{U}||{V_}|$.", f"For any vectors ${U}$ and ${V_}$, $|{U} \\cdot {V_}| \\le |{U}||{V_}|$.", "always",
                    (f"${U} \\cdot {V_} = |{U}||{V_}|\\cos\\theta$ ба $-1 \\le \\cos\\theta \\le 1$.", f"${U} \\cdot {V_} = |{U}||{V_}|\\cos\\theta$ and $-1 \\le \\cos\\theta \\le 1$."),
                    ("Косинус ямар утга авдаг вэ?", "What values does a cosine take?"), ("Косинусын утга $-1$-ээс $1$ хүртэл байдгийг ашиглаарай.", "Use the fact that a cosine is between $-1$ and $1$.")),
    ][i]()


@E.kind("figure", 2, [(8, 5, "AB", "AC"), (6, 4, "AC", "BD"), (9, 7, "BA", "AC")])
def _(w, h, s, t):
    c = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h)}
    d = lambda x: (c[x[1]][0] - c[x[0]][0], c[x[1]][1] - c[x[0]][1])
    a, b = d(s), d(t)
    r = dt(a, b)
    k = 5 / w
    pts = {n: (x * k, y * k) for n, (x, y) in c.items()}
    ob = [seg("A", "B", str(w)), seg("B", "C", str(h)), seg("C", "D"), seg("D", "A"), seg("A", "C", dashed=True)] + ([seg("B", "D", dashed=True)] if "BD" in (s, t) else [])
    return P(f"$ABCD$ нь тэгш өнцөгт, $AB = {w}$, $BC = {h}$. ${ov(s)} \\cdot {ov(t)}$ скаляр үржвэрийг олоорой.", f"$ABCD$ is a rectangle with $AB = {w}$ and $BC = {h}$. Find the dot product ${ov(s)} \\cdot {ov(t)}$.", f"${r}$",
             [(f"${-r}$", "direction", ("Векторуудын чиглэлийг шалгаарай.", "Check the directions of the vectors.")), (f"${w*w+h*h}$", "sum-squares", (f"Энэ нь диагоналийн уртын квадрат.", "That is the square of the length of a diagonal.")), (f"${w*h}$", "area", ("Энэ нь тэгш өнцөгтийн талбай.", "That is the area of the rectangle.")), ("$0$", "right", ("Эдгээр вектор перпендикуляр биш.", "These vectors are not perpendicular."))],
             (f"$A$-г эх цэг, $AB$-г $x$ тэнхлэг гэвэл ${ov(s)} = {v2(*a)}$, ${ov(t)} = {v2(*b)}$. Үржвэр нь ${a[0]} \\cdot {n_(b[0])} + {n_(a[1])} \\cdot {n_(b[1])} = {r}$.", f"With $A$ at the origin and $AB$ along the $x$-axis, ${ov(s)} = {v2(*a)}$ and ${ov(t)} = {v2(*b)}$. The product is ${a[0]} \\cdot {n_(b[0])} + {n_(a[1])} \\cdot {n_(b[1])} = {r}$."),
             ("Тэгш өнцөгтийг координатын хавтгайд байрлуулаарай.", "Place the rectangle on a coordinate grid."), [f"{a[0]}*({b[0]})+({a[1]})*({b[1]}) == {r}"], fig=geo_fig(pts, ob, show=tuple("ABCD"), height=170))


@E.kind("reverse", 3, [((1, 2), (5, -1), 13), ((2, -1), (3, 4), -4), ((-1, 3), (2, 2), 10)])
def _(u, v, d):
    n = u[0] ** 2 + u[1] ** 2
    e = dt(u, v)
    t = Q(d - e, n)
    return P(f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$. $({V_} + t{U}) \\cdot {U} = {d}$ байх $t$-г олоорой.", f"${U} = {v2(*u)}$ and ${V_} = {v2(*v)}$. Find $t$ for which $({V_} + t{U}) \\cdot {U} = {d}$.", f"$t = {L(t)}$",
             [(f"$t = {L(Q(d, n))}$" if d != e else "$t = 1$", "lost-term", (f"${V_} \\cdot {U}$ гишүүнийг орхижээ.", f"The term ${V_} \\cdot {U}$ was left out.")), (f"$t = {L(-t)}$" if t else "$t = -1$", "sign2", ("Тэгшитгэлийг бодохдоо тэмдэг дээр алджээ.", "There is a sign slip in solving the equation.")), (f"$t = {L(Q(d-e))}$", "not-divided", (f"$t$-ийн коэффициент нь $|{U}|^2 = {n}$. Түүнд хуваагаагүй байна.", f"The coefficient of $t$ is $|{U}|^2 = {n}$. The division by it is missing.")), (f"$t = {L(Q(d+e, n))}$", "sign2", ("Тэгшитгэлийг бодохдоо тэмдэг дээр алджээ.", "There is a sign slip in solving the equation."))],
             (f"${V_} \\cdot {U} = {e}$, ${U} \\cdot {U} = {n}$. ${e} + {n}t = {d}$, $t = {L(t)}$.",) * 2, ("Хаалтыг задлаад хоёр скаляр үржвэрийг бодоорой.", "Expand the brackets and work out the two dot products."), [f"{e}+{n}*{s_(t)} == {d}"])


# === F: angles ============================================================
F_ = Part("F", 2, ("Векторуудын хоорондох өнцөг", "The angle between vectors"),
          ("Скаляр үржвэрийг хоёр уртын үржвэрт хувааж, косинусыг олно.", "Divide the dot product by the product of the lengths to get the cosine."), ("Хоёр векторын хоорондох өнцгийг скаляр үржвэрээр олно.", "Find the angle between two vectors with the dot product."),
          ("$\\cos\\theta = \\frac{\\vec{u} \\cdot \\vec{v}}{|\\vec{u}||\\vec{v}|}$, $0^\\circ \\le \\theta \\le 180^\\circ$. Гурвалжны өнцгийг олохдоо хоёр векторыг тэр оройгоос эхлүүлнэ.",
           "$\\cos\\theta = \\frac{\\vec{u} \\cdot \\vec{v}}{|\\vec{u}||\\vec{v}|}$ with $0^\\circ \\le \\theta \\le 180^\\circ$. For an angle of a triangle both vectors start at that vertex."))
R3 = sp.sqrt(3)


@F_.kind("direct", 2, [((3, 1), (1, 2)), ((-1, 3), (2, -1)), ((1, R3), (-R3, 1))])
def _(u, v):
    u, v = [tuple(sp.nsimplify(x) for x in w) for w in (u, v)]
    if dt(u, v) == 0:
        u, v = (sp.Integer(2), 2 * R3), (-R3, sp.Integer(1))
        v = (-sp.Integer(3), R3)
    d, p, q = sp.simplify(dt(u, v)), ln(*u), ln(*v)
    c = sp.simplify(d / (p * q))
    t = int(sp.deg(sp.acos(c)))
    return P(f"${v2(*u)}$ ба ${v2(*v)}$ векторуудын хоорондох өнцөг хэдэн градус вэ?", f"How many degrees is the angle between ${v2(*u)}$ and ${v2(*v)}$?", deg(t),
             ([(deg(180 - t), "supplement")] if t != 90 else []) + [(deg(k), "cosine") for k in (30, 60, 90, 45, 120, 150) if k not in (t, 180 - t)],
             (f"Скаляр үржвэр ${L(d)}$, уртууд ${L(p)}$, ${L(q)}$. $\\cos\\theta = {L(c)}$, $\\theta = {t}^\\circ$.", f"The dot product is ${L(d)}$ and the lengths are ${L(p)}$ and ${L(q)}$. $\\cos\\theta = {L(c)}$, so $\\theta = {t}^\\circ$."),
             ("Гурван тоо олоорой: скаляр үржвэр ба хоёр урт.", "Find three numbers: the dot product and the two lengths."), [z(f"cos({t}*pi/180)", s_(c))])


@F_.kind("figure", 2, [((-3, -1), (3, 2), (-1, 5), "A"), ((-2, 3), (0, -1), (3, -2), "B"), ((-3, 2), (3, 0), (1, 4), "C")])
def _(a, b, c, w):
    t = {"A": a, "B": b, "C": c}
    p, q = [k for k in "ABC" if k != w]
    u, v = [(t[k][0] - t[w][0], t[k][1] - t[w][1]) for k in (p, q)]
    d, x, y = dt(u, v), ln(*u), ln(*v)
    cs = sp.simplify(d / (x * y))
    an = sp.deg(sp.acos(cs))
    if not an.is_Integer:
        raise AssertionError((w, cs))
    an = int(an)
    return P(f"Зурагт өгсөн $ABC$ гурвалжны ${w}$ өнцөг хэдэн градус вэ?", f"How many degrees is the angle at ${w}$ of triangle $ABC$ in the figure?", deg(an),
             [(deg(180 - an), "wrong-start", (f"Хоёр векторыг ${w}$ оройгоос эхлүүлээрэй. Нэг векторын чиглэл эсрэг байна.", f"Start both vectors at ${w}$. One of them has the opposite direction."))] + [(deg(k), "cosine") for k in (60, 30, 90, 120) if k not in (an, 180 - an)],
             (f"${ov(w+p)} = {v2(*u)}$, ${ov(w+q)} = {v2(*v)}$. Скаляр үржвэр ${d}$, уртууд ${L(x)}$, ${L(y)}$. Косинус нь ${L(cs)}$, өнцөг ${an}^\\circ$.", f"${ov(w+p)} = {v2(*u)}$, ${ov(w+q)} = {v2(*v)}$. The dot product is ${d}$ and the lengths are ${L(x)}$ and ${L(y)}$. The cosine is ${L(cs)}$, so the angle is ${an}^\\circ$."),
             (f"${w}$ оройгоос эхэлсэн хоёр вектор аваарай.", f"Take two vectors that start at ${w}$."), [z(f"cos({an}*pi/180)", s_(cs))], fig=plane(x=(-4, 5), y=(-3, 6), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b, c, a]]))


@F_.kind("find-the-mistake", 2, [(18, 4, 9), (-20, 5, 8), (12, 3, 8)])
def _(d, p, q):
    c = Q(d, p * q)
    t = int(sp.deg(sp.acos(c)))
    b = Q(d, p)
    return P(f"${U} \\cdot {V_} = {d}$, $|{U}| = {p}$, $|{V_}| = {q}$. Анар $\\cos\\theta = {L(b)}$ гэж гаргаад, ийм өнцөг байхгүйг анзаарчээ. $\\theta$ хэдэн градус вэ?", f"${U} \\cdot {V_} = {d}$, $|{U}| = {p}$ and $|{V_}| = {q}$. Anar got $\\cos\\theta = {L(b)}$ and noticed that no such angle exists. How many degrees is $\\theta$?", deg(t),
             [(deg(180 - t), "supplement"), (deg(90), "cosine"), (deg({60: 30, 120: 150}[t]), "cosine"), (deg(45), "cosine")],
             (f"Анар зөвхөн $|{U}|$-д хуваажээ. $\\cos\\theta = \\frac{{{d}}}{{{p} \\cdot {q}}} = {L(c)}$, $\\theta = {t}^\\circ$.", f"Anar divided by $|{U}|$ only. $\\cos\\theta = \\frac{{{d}}}{{{p} \\cdot {q}}} = {L(c)}$, so $\\theta = {t}^\\circ$."), ("Анар юунд хуваасан бэ? Юу дутуу байна?", "What did Anar divide by? What is missing?"), [z(f"cos({t}*pi/180)", s_(c)), f"Abs({s_(b)}) > 1"])


@F_.kind("multi-step", 3, [(3, 5, 7), (7, 15, 13), (7, 8, 13)])
def _(p, q, s):
    d = Q(s * s - p * p - q * q, 2)
    c = d / (p * q)
    t = int(sp.deg(sp.acos(c)))
    return P(f"$|{U}| = {p}$, $|{V_}| = {q}$, $|{U} + {V_}| = {s}$. ${U}$ ба ${V_}$-ийн хоорондох өнцөг хэдэн градус вэ?", f"$|{U}| = {p}$, $|{V_}| = {q}$ and $|{U} + {V_}| = {s}$. How many degrees is the angle between ${U}$ and ${V_}$?", deg(t),
             [(deg(180 - t), "triangle-angle", (f"Дундах гишүүний тэмдгийг шалгаарай. Энэ нь ${U}$, ${V_}$, ${U} + {V_}$ талтай гурвалжны дотоод өнцөг. Векторуудын хоорондох өнцөгтэй нийлээд $180^\\circ$ болно.", f"Check the sign of the middle term. This is the inside angle of the triangle with sides ${U}$, ${V_}$ and ${U} + {V_}$. Together with the angle between the vectors it makes $180^\\circ$.")), (deg(90), "cosine"), (deg({60: 30, 120: 150}[t]), "cosine")],
             (f"${s*s} = {p*p} + 2{U} \\cdot {V_} + {q*q}$ тул ${U} \\cdot {V_} = {L(d)}$. $\\cos\\theta = {L(c)}$, $\\theta = {t}^\\circ$.", f"${s*s} = {p*p} + 2{U} \\cdot {V_} + {q*q}$, so ${U} \\cdot {V_} = {L(d)}$. $\\cos\\theta = {L(c)}$ and $\\theta = {t}^\\circ$."), (f"$|{U} + {V_}|^2$-ыг задлаад ${U} \\cdot {V_}$-г олоорой.", f"Expand $|{U} + {V_}|^2$ to find ${U} \\cdot {V_}$."), [f"{p*p}+{q*q}+2*{s_(d)} == {s*s}", z(f"cos({t}*pi/180)", s_(c))])


@F_.kind("reverse", 3, [((1, 2), 1, (3, 1, 2), None), ((2, 1), 3, None, None), ((3, 1), 4, None, None)])
def _(u, b, _a, _b):
    x = sp.Symbol("x")
    n = u[0] ** 2 + u[1] ** 2
    cand = sp.solve(2 * (u[0] * x + u[1] * b) ** 2 - n * (x ** 2 + b * b), x)
    good = sorted(k for k in cand if u[0] * k + u[1] * b > 0)
    bad = sorted(k for k in cand if u[0] * k + u[1] * b <= 0)
    A1, A2 = 2 * u[0] ** 2 - n, 4 * u[0] * u[1] * b
    A3 = 2 * u[1] ** 2 * b * b - n * b * b
    g = math.gcd(math.gcd(A1, A2), A3) * (1 if A1 > 0 else -1)
    A1, A2, A3 = A1 // g, A2 // g, A3 // g
    quad = f"{'' if A1 == 1 else A1}k^2 {'+' if A2 > 0 else '-'} {abs(A2)}k {'+' if A3 > 0 else '-'} {abs(A3)} = 0"
    show = lambda ks: "$k = " + ",\\ ".join(L(k) for k in sorted(ks)) + "$"
    if bad:
        ex = (f" $k = {L(bad[0])}$ үед скаляр үржвэр сөрөг, өнцөг $135^\\circ$ болно.", f" At $k = {L(bad[0])}$ the dot product is negative and the angle is $135^\\circ$.")
        wr = [(show(cand), "extra", ("Квадрат зэрэгт дэвшүүлэхэд илүү шийд орж ирсэн. Скаляр үржвэрийн тэмдгийг шалгаарай.", "Squaring brought in a false solution. Check the sign of the dot product.")), (show(bad), "obtuse", ("Энэ үед өнцөг $135^\\circ$ болно.", "Then the angle is $135^\\circ$.")), (show([-good[0]]), "check-sub")]
    else:
        ex = (" Хоёуланд нь скаляр үржвэр эерэг.", " The dot product is positive for both.")
        wr = [(show([good[1]]), "one-only"), (show([good[0]]), "one-only"), (show([-k for k in good]), "check-sub")]
    e = f"{'' if u[0] == 1 else u[0]}k + {u[1]*b}"
    return P(f"${v2(*u)}$ ба $\\langle k,\\ {b} \\rangle$ векторуудын хоорондох өнцөг $45^\\circ$ байх $k$-гийн бүх утгыг олоорой.", f"Find all values of $k$ for which the angle between ${v2(*u)}$ and $\\langle k,\\ {b} \\rangle$ is $45^\\circ$.", show(good), wr,
             (f"${e} = \\sqrt{{{n}}}\\sqrt{{k^2 + {b*b}}} \\cdot \\frac{{\\sqrt{{2}}}}{{2}}$. Квадрат зэрэгт дэвшүүлбэл ${quad}$.{ex[0]} {show(good)}.", f"${e} = \\sqrt{{{n}}}\\sqrt{{k^2 + {b*b}}} \\cdot \\frac{{\\sqrt{{2}}}}{{2}}$. Squaring gives ${quad}$.{ex[1]} {show(good)}."),
             ("Өнцгийн томьёог бичээд квадрат зэрэгт дэвшүүлж, эцэст нь шалгаарай.", "Write the angle formula, square it, and check at the end."), [z(f"({u[0]}*{s_(k)}+{u[1]*b})/sqrt({n}*({s_(k)}**2+{b*b}))", "sqrt(2)/2") for k in good])


@F_.kind("multi-step", 2, [((-2, 1), (4, 4), (6, 0)), ((1, -3), (3, 5), (-7, -1)), ((-5, 2), (-1, -4), (2, -2))])
def _(a, b, c):
    t = {"A": a, "B": b, "C": c}
    ds = {}
    for w in "ABC":
        p, q = [k for k in "ABC" if k != w]
        ds[w] = (w + p, w + q, dt(*[(t[k][0] - t[w][0], t[k][1] - t[w][1]) for k in (p, q)]))
    good = [w for w in "ABC" if ds[w][2] == 0]
    assert len(good) == 1, ds
    g = good[0]
    p, q, _z = ds[g]
    return P(f"${p2('A', *a)}$, ${p2('B', *b)}$, ${p2('C', *c)}$. $ABC$ нь тэгш өнцөгт гурвалжин. Тэгш өнцгийн оройг олоорой.", f"${p2('A', *a)}$, ${p2('B', *b)}$, ${p2('C', *c)}$. $ABC$ is a right triangle. Find the vertex of the right angle.", f"${g}$",
             [(f"${w}$", "vertex", (f"${ov(ds[w][0])} \\cdot {ov(ds[w][1])} = {ds[w][2]}$, $0$ биш.", f"${ov(ds[w][0])} \\cdot {ov(ds[w][1])} = {ds[w][2]}$, not $0$.")) for w in "ABC" if w != g] + [(("ийм орой байхгүй", "there is none"), "vertex", ("Орой бүрээс хоёр вектор аваад гурван скаляр үржвэрийг шалгаарай.", "Take two vectors from each vertex and check all three dot products."))],
             (f"${ov(p)} \\cdot {ov(q)} = {v2(t[p[1]][0]-t[g][0], t[p[1]][1]-t[g][1])} \\cdot {v2(t[q[1]][0]-t[g][0], t[q[1]][1]-t[g][1])} = 0$ тул тэгш өнцөг ${g}$ оройд байна.", f"${ov(p)} \\cdot {ov(q)} = {v2(t[p[1]][0]-t[g][0], t[p[1]][1]-t[g][1])} \\cdot {v2(t[q[1]][0]-t[g][0], t[q[1]][1]-t[g][1])} = 0$, so the right angle is at ${g}$."),
             ("Оройгоос гарсан хоёр векторын скаляр үржвэр $0$ байх оройг хайгаарай.", "Look for the vertex where the two vectors have dot product $0$."), [f"({t[p[1]][0]-t[g][0]})*({t[q[1]][0]-t[g][0]})+({t[p[1]][1]-t[g][1]})*({t[q[1]][1]-t[g][1]}) == 0"])


@F_.kind("compare", 3, [((1, 0), (2, 1), (1, 3), (-1, 4)), ((0, 1), (3, 1), (1, 2), (-5, -1)), ((1, 1), (1, -3), (0, 2), (3, 4))])
def _(u, a, b, c):
    nm = {"\\alpha": a, "\\beta": b, "\\gamma": c}
    an = {k: math.acos(dt(u, w) / float(ln(*u) * ln(*w))) for k, w in nm.items()}
    o = sorted(an, key=an.get)
    assert an[o[1]] - an[o[0]] > 0.05 and an[o[2]] - an[o[1]] > 0.05
    ch = lambda s: "$" + " < ".join(s) + "$"
    cosv = {k: L(sp.nsimplify(dt(u, w)) / (ln(*u) * ln(*w))) for k, w in nm.items()}
    sq = {k: sp.sign(dt(u, w)) * Q(dt(u, w) ** 2, (w[0] ** 2 + w[1] ** 2) * (u[0] ** 2 + u[1] ** 2)) for k, w in nm.items()}
    return P(f"${U} = {v2(*u)}$ векторын ${v2(*a)}$, ${v2(*b)}$, ${v2(*c)}$ векторуудтай үүсгэх өнцгүүд дарааллаараа $\\alpha$, $\\beta$, $\\gamma$. Өнцгүүдийг багаас их рүү $<$ тэмдгээр жагсаагаарай.", f"The angles that ${U} = {v2(*u)}$ makes with ${v2(*a)}$, ${v2(*b)}$ and ${v2(*c)}$ are $\\alpha$, $\\beta$ and $\\gamma$ in this order. Write the angles from smallest to largest with $<$ signs.", ch(o),
             [(ch(x), "order", ("Косинус их байх тусам өнцөг бага. Гурван косинусыг дахин жишээрэй.", "The larger the cosine, the smaller the angle. Compare the three cosines again.")) for x in (o[::-1], [o[1], o[0], o[2]], [o[0], o[2], o[1]])],
             (f"$\\cos\\alpha = {cosv['\\alpha']}$, $\\cos\\beta = {cosv['\\beta']}$, $\\cos\\gamma = {cosv['\\gamma']}$. Косинус их бол өнцөг бага: {ch(o)}.", f"$\\cos\\alpha = {cosv['\\alpha']}$, $\\cos\\beta = {cosv['\\beta']}$, $\\cos\\gamma = {cosv['\\gamma']}$. A larger cosine means a smaller angle: {ch(o)}."),
             ("Өнцгүүдийг биш, косинусыг нь жишээрэй.", "Compare the cosines, not the angles themselves."), [f"{s_(sq[o[0]])} > {s_(sq[o[1]])}", f"{s_(sq[o[1]])} > {s_(sq[o[2]])}"])


# === G: motion and force ==================================================
G = Part("G", 3, ("Хөдөлгөөн, хүч, ажил", "Motion, force and work"),
         ("Чиглэл бүхий хэмжигдэхүүнийг вектороор бичиж, дараа нь тоо руу буцаана.", "Write quantities with a direction as vectors, then go back to numbers."), ("Хөдөлгөөн, хүч, ажлын бодлогыг вектороор бодно.", "Solve problems about motion, force and work with vectors."),
         ("Тэнхлэгүүдээ тогтоогоод шилжилт, хурд, хүч бүрийг координатаар бичнэ. Хамтын үйлчлэл нь векторуудын нийлбэр. $\\theta$ өнцгөөр үйлчлэх $F$ хүч $\\langle F\\cos\\theta,\\ F\\sin\\theta \\rangle$. Ажил нь $\\vec{F} \\cdot \\vec{d}$.",
          "Fix the axes and write every displacement, velocity and force with components. Acting together means adding the vectors. A force $F$ at an angle $\\theta$ is $\\langle F\\cos\\theta,\\ F\\sin\\theta \\rangle$. Work is $\\vec{F} \\cdot \\vec{d}$."))


@G.kind("modelling", 2, [((5, 0), (0, 9), (3, 6), "Хонь хайсан малчин", "A herder looking for sheep"), ((0, 12), (-4, 0), (-5, 0), "Аялагч", "A hiker"), ((8, 6), (0, -5), (4, -6), "Мориор яваа хүн", "A rider")])
def _(a, b, c, mn, en):
    s = (a[0] + b[0] + c[0], a[1] + b[1] + c[1])
    d = ln(*s)
    far = sum(ln(*x) for x in (a, b, c))
    w = lambda x: v2(*x)
    return P(f"{mn} гурван шулуун хэсэгтэй зам туулав: ${w(a)}$, ${w(b)}$, ${w(c)}$ км. Эхэлсэн цэгээсээ хэдэн км-ийн зайд очсон бэ?", f"{en} covers three straight stretches: ${w(a)}$, ${w(b)}$ and ${w(c)}$ km. How many km from the starting point is the end point?", (f"${L(d)}$ км", f"${L(d)}$ km"),
             [((f"${L(far)}$ км", f"${L(far)}$ km"), "lengths-added", ("Энэ нь туулсан замын урт. Эхлэл, төгсгөлийн хоорондох зай биш.", "That is the length of the path, not the distance between its ends.")), ((f"${abs(s[0])+abs(s[1])}$ км", f"${abs(s[0])+abs(s[1])}$ km"), "added-lengths"), ((f"${L(d*d)}$ км", f"${L(d*d)}$ km"), "no-root"), ((f"${L(ln(*a))}$ км", f"${L(ln(*a))}$ km"), "first-only", ("Энэ нь зөвхөн эхний хэсгийн урт.", "That is the length of the first stretch only."))],
             (f"Нийт шилжилт ${w(s)}$. Зай ${L(d)}$ км.", f"The total displacement is ${w(s)}$. The distance is ${L(d)}$ km."), ("Гурван векторыг эхлээд нэмээрэй.", "Add the three vectors first."), [f"sqrt(({s[0]})**2+({s[1]})**2) == {s_(d)}"])


@G.kind("figure", 2, [(4, 3, 120), (6, 2, 90), (5, 2, 150)])
def _(b, c, w):
    t = Q(w, b)
    r = c * t
    pts = {"l1": (-3, 0), "r1": (5, 0), "l2": (-3, 3), "r2": (5, 3), "A": (0, 0), "B": (0, 3), "C": (3 * c / b, 3), "s": (-2.6, 1.5), "t": (-1.2, 1.5)}
    ob = [seg("l1", "r1"), seg("l2", "r2"), seg("A", "B", dashed=True)] + garrow(pts, "A", "C", color="accent") + garrow(pts, "s", "t")
    return P(f"Голын өргөн ${w}$ м, урсгалын хурд ${c}$ м/с. Завь $A$ цэгээс эсрэг эргийн $B$ цэг рүү эгц хөндлөн чиглэн, устай харьцангуй ${b}$ м/с хурдтай хөдлөв. Завь $B$ цэгээс урсгалын дагуу хэдэн метр доор эрэгт хүрэх вэ?", f"A river is ${w}$ m wide and flows at ${c}$ m/s. A boat leaves $A$ pointing straight across at $B$ and moves at ${b}$ m/s through the water. How many metres downstream of $B$ does it land?", (f"${L(r)}$ м", f"${L(r)}$ m"),
             [((f"${L(Q(w*b, c))}$ м", f"${L(Q(w*b, c))}$ m"), "swapped-speeds", ("Гатлах хугацааг урсгалын хурдаар биш, хөндлөн хурдаар олно.", "The crossing time comes from the speed across, not from the current.")), ((f"${L(t)}$ м", f"${L(t)}$ m"), "time", ("Энэ нь гатлах хугацаа, секундээр.", "That is the crossing time in seconds.")), ((f"${c*w}$ м", f"${c*w}$ m"), "not-time", ("Өргөнийг биш, хугацааг урсгалын хурдаар үржүүлнэ.", "Multiply the time by the current, not the width.")), ((f"${w}$ м", f"${w}$ m"), "width", ("Энэ нь голын өргөн.", "That is the width of the river."))],
             (f"Жинхэнэ хурд ${v2(c, b)}$ м/с. Гатлах хугацаа ${w} \\div {b} = {L(t)}$ с. Урсгалын дагуу ${c} \\cdot {L(t)} = {L(r)}$ м.", f"The true velocity is ${v2(c, b)}$ m/s. The crossing takes ${w} \\div {b} = {L(t)}$ s. Along the river this is ${c} \\cdot {L(t)} = {L(r)}$ m."),
             ("Хөндлөн хөдөлгөөн ба урсгалын дагуух хөдөлгөөнийг тусад нь бодоорой.", "Treat the motion across and the motion along the river separately."), [f"{c}*Rational({w},{b}) == {s_(r)}"], fig=geo_fig(pts, ob, show=("A", "B"), height=150))


@G.kind("multi-step", 3, [(5, 3, 80), (13, 5, 180), (10, 6, 200)])
def _(b, c, w):
    a = int(sp.sqrt(b * b - c * c))
    t = Q(w, a)
    return P(f"Голын өргөн ${w}$ м, урсгалын хурд ${c}$ м/с. Моторт завины устай харьцангуй хурд ${b}$ м/с. Урсгалд хазайлгүй, эгц хөндлөн гатлахаар завийг урсгалын өөд ташуу чиглүүлэв. Гатлахад хэдэн секунд зарцуулах вэ?", f"A river is ${w}$ m wide and flows at ${c}$ m/s. A motorboat moves at ${b}$ m/s through the water. It points partly upstream so that it goes straight across. How many seconds does the crossing take?", (f"${L(t)}$ с", f"${L(t)}$ s"),
             [((f"${L(Q(w, b))}$ с", f"${L(Q(w, b))}$ s"), "full-speed", ("Хурдны нэг хэсэг урсгалыг тэнцвэржүүлэхэд зарцуулагдана. Хөндлөн хурд нь бүтэн хурднаас бага.", "Part of the speed cancels the current. The speed across is less than the full speed.")), ((f"${L(Q(w, b-c))}$ с", f"${L(Q(w, b-c))}$ s"), "subtracted-speeds", ("Хурдууд перпендикуляр тул шууд хасахгүй. Пифагорын теорем хэрэглээрэй.", "The velocities are perpendicular, so they are not just subtracted. Use the Pythagorean theorem.")), ((f"${L(Q(w, b+c))}$ с", f"${L(Q(w, b+c))}$ s"), "added-speeds", ("Хурдууд нэг чиглэлтэй биш тул шууд нэмж болохгүй.", "The velocities do not have the same direction, so their sizes cannot be added."))],
             (f"Урсгалын дагуух хэсэг $-{c}$ м/с байх ёстой. Хөндлөн хурд $\\sqrt{{{b*b} - {c*c}}} = {a}$ м/с. Хугацаа ${w} \\div {a} = {L(t)}$ с.", f"The part along the river has to be $-{c}$ m/s. The speed across is $\\sqrt{{{b*b} - {c*c}}} = {a}$ m/s. The time is ${w} \\div {a} = {L(t)}$ s."),
             ("Завины хурдны урсгалын дагуух хэсэг урсгалыг яг арилгана.", "The part of the boat's velocity along the river exactly cancels the current."), [f"{a}**2+{c}**2 == {b}**2", f"{a}*{s_(t)} == {w}"])


@G.kind("reverse", 2, [((0, 240), (30, 280)), ((250, 0), (235, 20)), ((-180, 180), (-156, 170))])
def _(p, g):
    w = (g[0] - p[0], g[1] - p[1])
    n = int(ln(*w))
    s = (g[0] + p[0], g[1] + p[1])
    return P(f"Онгоцны агаартай харьцангуй хурд ${v2(*p)}$ км/ц, газартай харьцангуй хурд ${v2(*g)}$ км/ц. Салхины хурдны хэмжээ цагт хэдэн км вэ?", f"The velocity of a plane relative to the air is ${v2(*p)}$ km/h and relative to the ground ${v2(*g)}$ km/h. What is the speed of the wind, in km/h?", (f"${n}$ км/ц", f"${n}$ km/h"),
             [((f"${abs(w[0])+abs(w[1])}$ км/ц", f"${abs(w[0])+abs(w[1])}$ km/h"), "added-lengths"), ((f"${n*n}$ км/ц", f"${n*n}$ km/h"), "no-root"), ((f"${abs(abs(w[0])-abs(w[1]))}$ км/ц", f"${abs(abs(w[0])-abs(w[1]))}$ km/h"), "subtracted", ("Салхины векторын координатуудыг хасахгүй. Уртыг нь Пифагорын теоремоор олно.", "The components of the wind are not subtracted. Find the length with the Pythagorean theorem."))],
             (f"Салхи ${v2(*g)} - {n_('0') if 0 else v2(*p)} = {v2(*w)}$. Хэмжээ нь ${n}$ км/ц.", f"The wind is ${v2(*g)} - {v2(*p)} = {v2(*w)}$. Its speed is ${n}$ km/h."), ("Газартай харьцангуй хурд нь агаартай харьцангуй хурд, салхи хоёрын нийлбэр.", "The velocity over the ground is the velocity through the air plus the wind."), [f"sqrt(({w[0]})**2+({w[1]})**2) == {n}"])


@G.kind("figure", 2, [(40, 60, 15), (80, 30, 10), (60, 45, 20)])
def _(f, t, d):
    c = sp.cos(sp.rad(t))
    w = f * d * c
    sn = f * d * sp.sin(sp.rad(t))
    pts = {"a": (-1, 0), "b": (6, 0), "p": (0, 0), "q": (3, 0), "r": (3, 1.2), "s": (0, 1.2), "e": (5.6, 0.6), "m": (3, 0.6), "F": (3 + 2.4 * math.cos(math.radians(t)), 0.6 + 2.4 * math.sin(math.radians(t)))}
    ob = [seg("a", "b"), seg("p", "s"), seg("s", "r"), seg("q", "r"), seg("m", "e", dashed=True), ang("m", "e", "F", f"{t}°")] + garrow(pts, "m", "F", color="accent")
    alt = sp.simplify(sn - w) != 0
    return P(f"Чаргыг хэвтээ чиглэлтэй ${t}^\\circ$ өнцөг үүсгэсэн олсоор ${f}$ Н хүчээр татаж, тэгш газраар ${d}$ м чирэв. Хүчний хийсэн ажлыг яг утгаар олоорой.", f"A sledge is pulled ${d}$ m over level ground with a force of ${f}$ N by a rope that makes ${t}^\\circ$ with the horizontal. Find the exact work done by the force.", (f"${L(w)}$ Ж", f"${L(w)}$ J"),
             [((f"${f*d}$ Ж", f"${f*d}$ J"), "no-cosine", ("Хүчний зөвхөн хэвтээ хэсэг ажил хийнэ.", "Only the horizontal part of the force does work.")), ((f"${L(sn)}$ Ж", f"${L(sn)}$ J") if alt else (f"${L(w/2)}$ Ж", f"${L(w/2)}$ J"), "sine" if alt else "arith", ("Синус нь босоо хэсгийг өгнө. Хэвтээ хэсэгт косинус хэрэгтэй.", "The sine gives the upward part. The horizontal part needs the cosine.") if alt else WHY["arith"]), ((f"${L(f*c)}$ Ж", f"${L(f*c)}$ J"), "force-only", ("Энэ нь хүчний хэвтээ хэсэг. Замаар үржүүлээгүй байна.", "That is the horizontal part of the force. It was not multiplied by the distance."))],
             (f"${f} \\cdot {d} \\cdot \\cos {t}^\\circ = {L(w)}$ Ж.", f"${f} \\cdot {d} \\cdot \\cos {t}^\\circ = {L(w)}$ J."), ("Хүчний хөдөлгөөний дагуух хэсгийг олоорой.", "Find the part of the force along the motion."), [z(f"{f}*{d}*cos({t}*pi/180)", s_(w))], fig=geo_fig(pts, ob, height=160))


@G.kind("reverse", 2, [((7, -2), (1, 3), (6, 5)), ((4, 9), (-2, 1), (3, -1)), ((-3, 8), (5, 2), (1, 6))])
def _(f, p, q):
    d = (q[0] - p[0], q[1] - p[1])
    w = dt(f, d)
    return P(f"Биет ${p2('P', *p)}$ цэгээс ${p2('Q', *q)}$ цэг хүртэл шулуун шилжих үед түүнд $\\vec{{F}} = {v2(*f)}$ Н тогтмол хүч үйлчилжээ. Координатын нэгж нь метр. Энэ хүчний хийсэн ажил хэдэн жоуль вэ?", f"A constant force $\\vec{{F}} = {v2(*f)}$ N acts on a body that moves in a straight line from ${p2('P', *p)}$ to ${p2('Q', *q)}$. The coordinates are in metres. How many joules of work does this force do?", (f"${w}$ Ж", f"${w}$ J"),
             [((f"${-w}$ Ж", f"${-w}$ J"), "reversed"), ((f"${dt(f, q)}$ Ж", f"${dt(f, q)}$ J"), "end-only", ("Шилжилтийн оронд $Q$ цэгийн координатыг авчээ.", "The coordinates of $Q$ were used instead of the displacement.")), ((f"${f[0]*d[0]-f[1]*d[1]}$ Ж", f"${f[0]*d[0]-f[1]*d[1]}$ J"), "dot-sign"), ((f"${w+10}$ Ж", f"${w+10}$ J"), "arith")],
             (f"Шилжилт ${ov('PQ')} = {v2(*d)}$. Ажил ${f[0]} \\cdot {n_(d[0])} + {n_(f[1])} \\cdot {n_(d[1])} = {w}$ Ж.", f"The displacement is ${ov('PQ')} = {v2(*d)}$. The work is ${f[0]} \\cdot {n_(d[0])} + {n_(f[1])} \\cdot {n_(d[1])} = {w}$ J."), ("Эхлээд шилжилтийн векторыг олоорой.", "Find the displacement vector first."), [f"({f[0]})*({d[0]})+({f[1]})*({d[1]}) == {w}"])


@G.kind("multi-step", 2, [((7, 3), (-2, 9)), ((-4, 11), (12, 4)), ((5, -20), (3, 5))])
def _(a, b):
    s = (a[0] + b[0], a[1] + b[1])
    n = int(ln(*s))
    assert ln(*s) == n
    f = "\\vec{F}"
    return P(f"Биет гурван хүчний үйлчлэлээр тэнцвэрт байна: ${f}_1 = {v2(*a)}$ Н, ${f}_2 = {v2(*b)}$ Н, ${f}_3$ нь үл мэдэгдэх. $|{f}_3|$-г олоорой.", f"A body is in balance under three forces: ${f}_1 = {v2(*a)}$ N, ${f}_2 = {v2(*b)}$ N and an unknown force ${f}_3$. Find $|{f}_3|$.", (f"${n}$ Н", f"${n}$ N"),
             [((f"${abs(s[0])+abs(s[1])}$ Н", f"${abs(s[0])+abs(s[1])}$ N"), "added-lengths"), ((f"${n*n}$ Н", f"${n*n}$ N"), "no-root"), ((f"${L(ln(a[0]-b[0], a[1]-b[1]))}$ Н", f"${L(ln(a[0]-b[0], a[1]-b[1]))}$ N"), "difference", ("Хоёр хүчний ялгаврыг авчээ. Нийлбэр нь хэрэгтэй.", "The difference of the two forces was taken. The sum is needed.")), ((f"${-n}$ Н", f"${-n}$ N"), "negative", ("Урт сөрөг байж чадахгүй. Зөвхөн чиглэл нь эсрэг.", "A length cannot be negative. Only the direction is opposite."))],
             (f"Гурван хүчний нийлбэр тэг тул ${f}_3 = -{v2(*s)} = {v2(-s[0], -s[1])}$, урт нь ${n}$ Н.", f"The three forces add up to zero, so ${f}_3 = -{v2(*s)} = {v2(-s[0], -s[1])}$, and its length is ${n}$ N."), ("Тэнцвэрт байвал бүх хүчний нийлбэр тэг вектор.", "In balance all the forces add up to the zero vector."), [f"sqrt(({s[0]})**2+({s[1]})**2) == {n}"])


@G.kind("figure", 3, [(400, 60), (300, 120), (200, 90)])
def _(f, t):
    r = sp.sqrt(2 * f * f * (1 + sp.cos(sp.rad(t))))
    h = math.radians(t / 2)
    pts = {"O": (0, 0), "A": (3 * math.cos(h), 3 * math.sin(h)), "B": (3 * math.cos(h), -3 * math.sin(h))}
    ob = garrow(pts, "O", "A", f"{f} Н", color="accent") + garrow(pts, "O", "B", f"{f} Н", color="accent") + ([ang("O", "B", "A", f"{t}°")] if t != 90 else [ang("O", "B", "A", right=True)])
    ob2 = [dict(o, label=f"{f} N") if o.get("label") == f"{f} Н" else o for o in ob]
    other = {60: f, 120: f * sp.sqrt(3), 90: f * sp.sqrt(3)}[t]
    return P(f"Гацсан машиныг хоёр хүн ${f}$ Н, ${f}$ Н хүчээр зурагт үзүүлснээр татав. Олсуудын хоорондох өнцөг ${t}^\\circ$. Хоёр хүчний нийлбэрийн хэмжээг яг утгаар олоорой.", f"Two people pull a stuck car with forces of ${f}$ N and ${f}$ N as in the figure. The angle between the ropes is ${t}^\\circ$. Find the exact size of the sum of the two forces.", (f"${L(r)}$ Н", f"${L(r)}$ N"),
             [((f"${2*f}$ Н", f"${2*f}$ N"), "lengths-added", ("Хүчнүүд нэг чиглэлтэй байсан бол ийм гарна. Энд чиглэл нь өөр.", "That would be so if the forces had the same direction. Here they do not.")), ((f"${L(other)}$ Н", f"${L(other)}$ N"), "sign5", ("Дунд гишүүн $2\\vec{F}_1 \\cdot \\vec{F}_2$-ийн утга, тэмдгийг шалгаарай.", "Check the value and the sign of the middle term $2\\vec{F}_1 \\cdot \\vec{F}_2$.")), ((f"${L(r/2)}$ Н", f"${L(r/2)}$ N"), "half", ("Энэ нь зөвхөн нэг хүчний өгөх хэсэг. Хоёр хүч байна.", "That is the part from one force only. There are two forces.")), (("$0$ Н", "$0$ N"), "zero", ("Хүчнүүд эсрэг чиглэлтэй биш тул бүрэн арилахгүй.", "The forces are not opposite, so they do not cancel."))],
             (f"$|\\vec{{F}}_1 + \\vec{{F}}_2|^2 = {f}^2 + {f}^2 + 2 \\cdot {f} \\cdot {f} \\cdot \\cos {t}^\\circ = {L(r*r)}$. Хэмжээ ${L(r)}$ Н.", f"$|\\vec{{F}}_1 + \\vec{{F}}_2|^2 = {f}^2 + {f}^2 + 2 \\cdot {f} \\cdot {f} \\cdot \\cos {t}^\\circ = {L(r*r)}$. The size is ${L(r)}$ N."), ("Нийлбэрийн уртын квадратыг скаляр үржвэрээр задлаарай.", "Expand the square of the length of the sum with a dot product."), [z(f"2*{f}**2*(1+cos({t}*pi/180))", f"{s_(r)}**2")], fig=(geo_fig(pts, ob, show=("O",), height=170), geo_fig(pts, ob2, show=("O",), height=170)))


# === H: exam level ========================================================
H = Part("H", 3, ("Шалгалтын түвшний бодлого", "Exam-level problems"),
         ("Нөхцөл бүрийг вектороор бичиж, тэгшитгэл болгоно.", "Write every condition with vectors and turn it into an equation."), ("Урт, өнцөг, талбайн нөхцөлийг вектороор бичиж бодно.", "Write conditions on lengths, angles and areas with vectors and solve."),
         ("Урттай нөхцөлийг квадрат зэрэгт дэвшүүлбэл скаляр үржвэр гарна: $|\\vec{u} + \\vec{v}|^2 = |\\vec{u}|^2 + 2\\vec{u} \\cdot \\vec{v} + |\\vec{v}|^2$. Перпендикуляр нь тэг скаляр үржвэр, шулуун дээрх цэг нь $\\overrightarrow{AP} = t\\overrightarrow{AB}$. Гурвалжны талбай $\\frac{1}{2}|\\vec{u}||\\vec{v}|\\sin\\theta$.",
          "Squaring a condition on lengths brings in the dot product: $|\\vec{u} + \\vec{v}|^2 = |\\vec{u}|^2 + 2\\vec{u} \\cdot \\vec{v} + |\\vec{v}|^2$. Perpendicular means a zero dot product, and a point on a line is $\\overrightarrow{AP} = t\\overrightarrow{AB}$. The area of a triangle is $\\frac{1}{2}|\\vec{u}||\\vec{v}|\\sin\\theta$."))


@H.kind("multi-step", 3, [(5, 6, 18), (10, 13, 50), (17, 5, -40)])
def _(p, q, d):
    c = Q(d, p * q)
    s = sp.sqrt(1 - c * c)
    assert s.is_Rational
    r = p * q * s / 2
    return P(f"$ABC$ гурвалжинд $|{ov('AB')}| = {p}$, $|{ov('AC')}| = {q}$, ${ov('AB')} \\cdot {ov('AC')} = {d}$. Гурвалжны талбайг олоорой.", f"In triangle $ABC$, $|{ov('AB')}| = {p}$, $|{ov('AC')}| = {q}$ and ${ov('AB')} \\cdot {ov('AC')} = {d}$. Find the area of the triangle.", m(r),
             [(m(2 * r), "no-half", ("Энэ нь параллелограммын талбай. Гурвалжных түүний хагас.", "That is the area of a parallelogram. The triangle is half of it.")), (f"${L(Q(abs(d), 2))}$", "cosine-used", ("Косинусаар үржүүлжээ. Талбайд синус хэрэгтэй.", "The cosine was used. The area needs the sine.")), (f"${L(Q(p*q, 2))}$", "right-angle", ("$A$ өнцгийг тэгш гэж үзжээ. Скаляр үржвэр $0$ биш.", "The angle at $A$ was taken as a right angle, but the dot product is not $0$."))],
             (f"$\\cos A = {L(c)}$, $\\sin A = {L(s)}$. Талбай $\\frac{{1}}{{2}} \\cdot {p} \\cdot {q} \\cdot {L(s)} = {L(r)}$.", f"$\\cos A = {L(c)}$, so $\\sin A = {L(s)}$. The area is $\\frac{{1}}{{2}} \\cdot {p} \\cdot {q} \\cdot {L(s)} = {L(r)}$."), ("Скаляр үржвэрээс $\\cos A$-г, түүнээс $\\sin A$-г олоорой.", "Get $\\cos A$ from the dot product and then $\\sin A$."), [f"{s_(c)}**2+{s_(s)}**2 == 1", f"{p}*{q}*{s_(s)}/2 == {s_(r)}"])


@H.kind("figure", 3, [((-3, -1), (5, 3), (-1, 5)), ((-2, 4), (4, -2), (4, 2)), ((-4, 0), (2, 2), (-1, 6))])
def _(a, b, c):
    v, w = (b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1])
    n, e = v[0] ** 2 + v[1] ** 2, dt(v, w)
    t = Q(e, n)
    r = (a[0] + t * v[0], a[1] + t * v[1])
    assert 0 < t < 1
    f = lambda x: f"$({L(x[0])},\\ {L(x[1])})$"
    mid = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    if mid == r:
        mid = (a[0] + v[0] * Q(1, 4), a[1] + v[1] * Q(1, 4))
    return P(f"Зурагт өгсөн $C$ цэгээс $AB$ шулуунд буулгасан перпендикулярын суурь $H$ цэгийн координатыг олоорой.", f"In the figure a perpendicular is dropped from $C$ to the line $AB$. Find the coordinates of its foot $H$.", f(r),
             [(f((t * v[0], t * v[1])), "vector-is-point", (f"Энэ нь ${ov('AH')}$ вектор. $A$ цэгийн координатыг нэмээгүй байна.", f"That is the vector ${ov('AH')}$. The coordinates of $A$ were not added.")), (f(mid), "midpoint", (f"Энэ цэг шулуун дээр оршино, гэвч ${ov('CH')} \\cdot {ov('AB')}$ нь $0$ биш.", f"This point is on the line, but ${ov('CH')} \\cdot {ov('AB')}$ is not $0$.")), (f((b[0] - t * v[0], b[1] - t * v[1])) if t != Q(1, 2) else f((a[0] + 1, a[1] + 1)), "from-b", (f"Перпендикуляр мөн эсэхийг ${ov('CH')} \\cdot {ov('AB')}$-ээр шалгаарай.", f"Check with ${ov('CH')} \\cdot {ov('AB')}$ whether it is perpendicular.")), (f((r[1], r[0])), "swapped3", ("$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates are swapped."))],
             (f"${ov('AH')} = t{ov('AB')}$, ${ov('AB')} = {v2(*v)}$, ${ov('AC')} = {v2(*w)}$. $({ov('AC')} - t{ov('AB')}) \\cdot {ov('AB')} = 0$ буюу ${e} - {n}t = 0$, $t = {L(t)}$. $H$ цэг {f(r)}.", f"${ov('AH')} = t{ov('AB')}$, ${ov('AB')} = {v2(*v)}$, ${ov('AC')} = {v2(*w)}$. $({ov('AC')} - t{ov('AB')}) \\cdot {ov('AB')} = 0$, that is ${e} - {n}t = 0$, so $t = {L(t)}$. $H$ is {f(r)}."),
             (f"${ov('AH')} = t{ov('AB')}$ гэж аваад ${ov('CH')}$ нь ${ov('AB')}$-тэй перпендикуляр гэдгийг бичээрэй.", f"Take ${ov('AH')} = t{ov('AB')}$ and write that ${ov('CH')}$ is perpendicular to ${ov('AB')}$."), [f"({s_(r[0])}-({c[0]}))*({v[0]})+({s_(r[1])}-({c[1]}))*({v[1]}) == 0", f"({s_(r[0])}-({a[0]}))*({v[1]}) == ({s_(r[1])}-({a[1]}))*({v[0]})"],
             fig=plane(x=(-5, 6), y=(-3, 7), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b]]))


@H.kind("reverse", 3, [(5, 7, 8), (4, 6, 8), (9, 7, 4)])
def _(p, q, s):
    v = 2 * (p * p + q * q) - s * s
    r = sp.sqrt(v)
    return P(f"$|{U}| = {p}$, $|{V_}| = {q}$, $|{U} + {V_}| = {s}$ бол $|{U} - {V_}|$-г яг утгаар олоорой.", f"$|{U}| = {p}$, $|{V_}| = {q}$ and $|{U} + {V_}| = {s}$. Find the exact value of $|{U} - {V_}|$.", m(r),
             [(f"${v}$", "no-root"), (m(sp.sqrt(p * p + q * q)), "no-middle", (f"${U} \\cdot {V_}$ нь $0$ биш. Эхлээд түүнийг олоорой.", f"${U} \\cdot {V_}$ is not $0$. Find it first.")), (f"${abs(p-q)}$", "lengths-subtracted", ("Уртуудыг шууд хасаж болохгүй.", "The lengths cannot simply be subtracted.")), (m(sp.sqrt(2 * (p * p + q * q))), "forgot-given", (f"$|{U} + {V_}|^2$-ыг хасаагүй байна.", f"$|{U} + {V_}|^2$ was not subtracted."))],
             (f"$|{U} + {V_}|^2 + |{U} - {V_}|^2 = 2|{U}|^2 + 2|{V_}|^2 = {2*(p*p+q*q)}$. $|{U} - {V_}|^2 = {2*(p*p+q*q)} - {s*s} = {v}$, урт нь ${L(r)}$.", f"$|{U} + {V_}|^2 + |{U} - {V_}|^2 = 2|{U}|^2 + 2|{V_}|^2 = {2*(p*p+q*q)}$. $|{U} - {V_}|^2 = {2*(p*p+q*q)} - {s*s} = {v}$, so the length is ${L(r)}$."), ("Хоёр уртын квадратыг задлаад нэмээрэй. Юу устах вэ?", "Expand the squares of both lengths and add them. What cancels?"), [f"2*({p}**2+{q}**2)-{s}**2 == {v}", f"{abs(p-q)} < {s}", f"{s} < {p+q}"])


@H.kind("reverse", 3, [((4, 3), 0), ((-7, 1), 5), ((2, 9), 6)])
def _(u, b):
    n = u[0] ** 2 + u[1] ** 2
    k = sp.sqrt(n - b * b)
    s = f"\\langle k,\\ {b} \\rangle"
    assert k.is_Rational
    return P(f"${U} = {v2(*u)}$, ${V_} = {s}$. ${U} + {V_}$ ба ${U} - {V_}$ векторууд перпендикуляр байх $k$-гийн бүх утгыг олоорой.", f"${U} = {v2(*u)}$ and ${V_} = {s}$. Find all values of $k$ for which ${U} + {V_}$ and ${U} - {V_}$ are perpendicular.", f"$k = {-k},\\ {k}$",
             [(f"$k = {k}$", "one-only"), (f"$k = {L(Q(-u[1]*b, u[0]))}$" if b else "$k = 0$", "u-perp-v", (f"${U}$ ба ${V_}$ перпендикуляр гэж үзжээ.", f"This makes ${U}$ and ${V_}$ perpendicular, not their sum and difference.")), (f"$k = {-n+b*b},\\ {n-b*b}$", "no-root2", ("Энэ нь $k^2$-ын утга. Язгуур гаргах үлджээ.", "That is the value of $k^2$. The root still has to be taken.")), (f"$k = {-abs(u[0])},\\ {abs(u[0])}$", "check-sub")],
             (f"$({U} + {V_}) \\cdot ({U} - {V_}) = |{U}|^2 - |{V_}|^2 = 0$. ${n} = k^2 + {b*b}$, $k = {-k},\\ {k}$.",) * 2 if b else (f"$({U} + {V_}) \\cdot ({U} - {V_}) = |{U}|^2 - |{V_}|^2 = 0$. ${n} = k^2$, $k = {-k},\\ {k}$.",) * 2,
             (f"$({U} + {V_}) \\cdot ({U} - {V_})$ үржвэрийг задлаарай.", f"Expand $({U} + {V_}) \\cdot ({U} - {V_})$."), [f"{u[0]**2+u[1]**2} == {k}**2+{b}**2"])


@H.kind("figure", 3, [((-2, -1), (2, 0)), ((3, -2), (4, 2)), ((1, 4), (-3, 2))])
def _(a, b):
    v = (b[0] - a[0], b[1] - a[1])
    w = (-v[1], v[0])
    c = (b[0] + w[0], b[1] + w[1])
    o = (b[0] - w[0], b[1] - w[1])
    d = (a[0] + w[0], a[1] + w[1])
    f = lambda t: f"$({t[0]},\\ {t[1]})$"
    return P("$ABCD$ нь квадрат. Оройнууд нь энэ дарааллаараа цагийн зүүний эсрэг байрлана. $A$, $B$ оройг зурагт өгчээ. $C$ оройн координатыг олоорой.", "$ABCD$ is a square whose vertices go anticlockwise in this order. The vertices $A$ and $B$ are shown in the figure. Find the coordinates of $C$.", f(c),
             [(f(o), "clockwise", ("Энэ квадратын оройнууд цагийн зүүний дагуу байрлана.", "The vertices of this square go clockwise.")), (f(d), "vertex-d", ("Энэ нь $D$ орой.", "That is the vertex $D$.")), (f(w), "vector-is-point", (f"Энэ нь ${ov('BC')}$ вектор. $B$ цэгийн координатыг нэмээгүй байна.", f"That is the vector ${ov('BC')}$. The coordinates of $B$ were not added."))],
             (f"${ov('AB')} = {v2(*v)}$. Түүнийг цагийн зүүний эсрэг $90^\\circ$ эргүүлбэл ${ov('BC')} = {v2(*w)}$. $C$ цэг {f(c)}.", f"${ov('AB')} = {v2(*v)}$. Turned $90^\\circ$ anticlockwise it becomes ${ov('BC')} = {v2(*w)}$. $C$ is {f(c)}."),
             (f"${ov('BC')}$ нь ${ov('AB')}$-тэй перпендикуляр, ижил урттай.", f"${ov('BC')}$ is perpendicular to ${ov('AB')}$ and has the same length."), [f"({v[0]})*({w[0]})+({v[1]})*({w[1]}) == 0", f"{v[0]**2+v[1]**2} == {w[0]**2+w[1]**2}", f"({v[0]})*({w[1]})-({v[1]})*({w[0]}) > 0"],
             fig=plane(x=(-5, 6), y=(-4, 6), points=[(*a, "A"), (*b, "B")], paths=[[a, b]]))


@H.kind("modelling", 3, [((4, 8), (1, -3)), ((1, 8), (2, 1)), ((8, -6), (-3, 1))])
def _(u, v):
    n, e = v[0] ** 2 + v[1] ** 2, dt(u, v)
    t = Q(-e, n)
    r = ln(u[0] + t * v[0], u[1] + t * v[1])
    if not t:
        raise AssertionError
    return P(f"${U} = {v2(*u)}$, ${V_} = {v2(*v)}$. $t$ дурын тоо байхад $|{U} + t{V_}|$-ийн хамгийн бага утгыг яг утгаар олоорой.", f"${U} = {v2(*u)}$ and ${V_} = {v2(*v)}$. Find the exact least value of $|{U} + t{V_}|$, where $t$ can be any number.", m(r),
             [(m(sp.nsimplify(r) ** 2), "no-root"), (m(ln(*u)), "t-zero", ("Энэ нь $t = 0$ үеийн утга. Үүнээс бага утга бий.", "That is the value at $t = 0$. There is a smaller one.")), ("$0$", "zero", (f"${U}$ ба ${V_}$ параллель биш тул нийлбэр нь тэг вектор болохгүй.", f"${U}$ and ${V_}$ are not parallel, so the sum is never the zero vector.")), (m(ln(u[0] + v[0], u[1] + v[1])), "t-one", ("Энэ нь $t = 1$ үеийн утга.", "That is the value at $t = 1$."))],
             (f"$|{U} + t{V_}|^2 = {n}t^2 {'+' if e > 0 else '-'} {abs(2*e)}t + {u[0]**2+u[1]**2}$. Парабол $t = {L(t)}$ үед хамгийн бага буюу ${L(r**2)}$ утгаа авна. Урт нь ${L(r)}$.", f"$|{U} + t{V_}|^2 = {n}t^2 {'+' if e > 0 else '-'} {abs(2*e)}t + {u[0]**2+u[1]**2}$. The parabola is lowest at $t = {L(t)}$, where it is ${L(r**2)}$. The length is ${L(r)}$."),
             ("Уртын квадратыг $t$-ийн квадрат функц болгон бичээрэй.", "Write the square of the length as a quadratic function of $t$."), [f"({u[0]}+{s_(t)}*({v[0]}))*({v[0]})+({u[1]}+{s_(t)}*({v[1]}))*({v[1]}) == 0", z(f"sqrt(({u[0]}+{s_(t)}*({v[0]}))**2+({u[1]}+{s_(t)}*({v[1]}))**2)", s_(r))])


@H.kind("reverse", 2, [((3, 4), 10), ((-5, 12), 13), ((8, -6), 5)])
def _(v, r):
    n = int(ln(*v))
    c = Q(r, n)
    a, b = (c * v[1], -c * v[0]), (-c * v[1], c * v[0])
    a, b = sorted([a, b])
    pr = lambda x, y: f"{vm(*x)}, {vm(*y)}"
    par_ = (c * v[0], c * v[1])
    return P(f"${v2(*v)}$ вектортой перпендикуляр, ${r}$ урттай хоёр вектор бий. Хоёуланг нь координатаар бичээрэй.", f"There are two vectors of length ${r}$ perpendicular to ${v2(*v)}$. Write both with their components.", pr(a, b),
             [(pr(*sorted([par_, (-par_[0], -par_[1])])), "parallel", ("Эдгээр нь параллель вектор.", "These vectors are parallel to it.")), (vm(*b), "one-only"), (pr(*sorted([(c * abs(v[1]) * (1 if v[0] * v[1] < 0 else 1), c * abs(v[0]) * (1 if v[0] * v[1] > 0 else -1)), (-c * abs(v[1]), -c * abs(v[0]) * (1 if v[0] * v[1] > 0 else -1))])), "sign6", ("Скаляр үржвэрийг шалгаарай, $0$ гарахгүй байна.", "Check the dot product. It does not come out as $0$."))],
             (f"${v2(v[1], -v[0])}$ нь перпендикуляр, урт нь ${n}$. Уртыг ${r}$ болгохын тулд ${L(c)}$, $-{L(c)}$-ээр үржүүлнэ: {pr(a, b)}.".replace(f"${L(c)}$, $-{L(c)}$-ээр үржүүлнэ", f"${L(c)}$ ба $-{L(c)}$ үржүүлэгч авна"), f"${v2(v[1], -v[0])}$ is perpendicular and has length ${n}$. For length ${r}$ the multipliers are ${L(c)}$ and $-{L(c)}$: {pr(a, b)}."),
             ("Координатуудыг сольж, нэгнийх нь тэмдгийг өөрчлөөд үзээрэй.", "Try swapping the components and changing the sign of one."), [f"{s_(a[0])}*({v[0]})+{s_(a[1])}*({v[1]}) == 0", f"{s_(a[0])}**2+{s_(a[1])}**2 == {r}**2"])


# === Challenge ============================================================
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэнэ.", "Several ideas come together."), ("Векторын хэд хэдэн санааг нэг бодлогод нэгтгэн хэрэглэнэ.", "Combine several ideas about vectors in one problem."),
         ("Тохиромжтой цэг эсвэл вектор оруулж, нөхцөлүүдийг квадрат зэрэгт дэвшүүлж, скаляр үржвэрийн хамгийн их утгыг $|\\vec{u}||\\vec{v}|$-ээр үнэлнэ.",
          "Bring in a helpful point or vector, square the conditions, and use $|\\vec{u}||\\vec{v}|$ as the greatest value of a dot product."))


@X.kind("modelling", 3, [((0, 0), (3, 1), (10, 0), (1, 2), 2), ((0, 0), (2, 4), (14, -2), (-1, 3), None), ((0, 0), (4, 2), (8, 11), (2, -2), None)])
def _(a, va, b, vb, _t):
    p, w = (b[0] - a[0], b[1] - a[1]), (vb[0] - va[0], vb[1] - va[1])
    t = Q(-dt(p, w), w[0] ** 2 + w[1] ** 2)
    assert t > 0
    e = (p[0] + t * w[0], p[1] + t * w[1])
    r = ln(*e)
    n, k = w[0] ** 2 + w[1] ** 2, 2 * dt(p, w)
    unit = lambda x: (f"${L(x)}$ км", f"${L(x)}$ km")
    return P(f"Хөвсгөл нуур дээр хоёр завь зэрэг хөдлөв. Эхнийх нь $({a[0]},\\ {a[1]})$ цэгээс ${v2(*va)}$ км/ц, хоёр дахь нь $({b[0]},\\ {b[1]})$ цэгээс ${v2(*vb)}$ км/ц тогтмол хурдтай. Координатын нэгж нь км. Завиудын хоорондох хамгийн бага зайг яг утгаар олоорой.", f"Two boats set off at the same time on Lake Khuvsgul. The first starts at $({a[0]},\\ {a[1]})$ with constant velocity ${v2(*va)}$ km/h, the second at $({b[0]},\\ {b[1]})$ with ${v2(*vb)}$ km/h. The coordinates are in km. Find the exact smallest distance between the boats.", unit(r),
             [(unit(ln(*p)), "start", ("Энэ нь хөдлөх үеийн зай. Дараа нь завиуд ойртоно.", "That is the distance at the start. The boats get closer after that.")), (unit(r ** 2), "no-root"), (("$0$ км", "$0$ km"), "collide", ("Завиуд нэг агшинд нэг цэгт очихгүй.", "The boats are never at the same point at the same moment.")), (unit(ln(p[0] + w[0], p[1] + w[1])), "one-hour", ("Энэ нь $1$ цагийн дараах зай.", "That is the distance after $1$ hour."))],
             (f"$t$ цагийн дараа эхнийхээс хоёр дахь руу чиглэсэн вектор ${v2(*p)} + t{v2(*w)}$. Уртын квадрат ${n}t^2 - {-k}t + {p[0]**2+p[1]**2}$ нь $t = {L(t)}$ үед хамгийн бага ${L(r**2)}$. Зай ${L(r)}$ км.", f"After $t$ hours the vector from the first boat to the second is ${v2(*p)} + t{v2(*w)}$. The square of its length ${n}t^2 - {-k}t + {p[0]**2+p[1]**2}$ is least at $t = {L(t)}$, where it is ${L(r**2)}$. The distance is ${L(r)}$ km."),
             ("Нэг завинаас нөгөө рүү чиглэсэн векторыг $t$-ээр бичээрэй.", "Write the vector from one boat to the other with $t$."), [f"({p[0]}+{s_(t)}*({w[0]}))*({w[0]})+({p[1]}+{s_(t)}*({w[1]}))*({w[1]}) == 0", z(f"({p[0]}+{s_(t)}*({w[0]}))**2+({p[1]}+{s_(t)}*({w[1]}))**2", f"{s_(r)}**2")])


@X.kind("figure", 3, [(3, 5), (6, 4), (5, 13)])
def _(r, d):
    v = d * d - r * r
    k = 2.6 / max(r, d)
    th = math.radians(62)
    pts = {"O": (0, 0), "A": (-r * k, 0), "B": (r * k, 0), "P": (d * k * math.cos(th), d * k * math.sin(th))}
    from bank_kit import circle
    ob = [circle("O", r * k), seg("A", "B"), seg("O", "P", dashed=True)] + garrow(pts, "P", "A", size=0.25, color="accent") + garrow(pts, "P", "B", size=0.25, color="accent")
    return P(f"$AB$ нь $O$ төвтэй, ${r}$ радиустай тойргийн диаметр. $P$ цэгийн хувьд $OP = {d}$. ${ov('PA')} \\cdot {ov('PB')}$-г олоорой.", f"$AB$ is a diameter of the circle with centre $O$ and radius ${r}$. The point $P$ satisfies $OP = {d}$. Find ${ov('PA')} \\cdot {ov('PB')}$.", f"${v}$",
             [(f"${-v}$", "sign2", (f"Ялгаврын дарааллыг сольжээ: ${ov('OA')} \\cdot {ov('OB')} = -{r*r}$.", f"The difference is the wrong way round: ${ov('OA')} \\cdot {ov('OB')} = -{r*r}$.")), (f"${d*d+r*r}$", "plus", (f"${ov('OB')} = -{ov('OA')}$ тул $OA^2$-ыг нэмэхгүй, хасна.", f"Since ${ov('OB')} = -{ov('OA')}$, $OA^2$ is subtracted, not added.")), ("$0$", "right", ("$P$ тойрог дээр оршсон бол $0$ гарна. Энд $P$ тойрог дээр биш.", "It would be $0$ if $P$ were on the circle. Here it is not.")), (f"${d*d}$", "lost", (f"${ov('OA')} \\cdot {ov('OB')}$ гишүүнийг орхижээ.", f"The term ${ov('OA')} \\cdot {ov('OB')}$ was left out."))],
             (f"$({ov('PO')} + {ov('OA')}) \\cdot ({ov('PO')} - {ov('OA')}) = PO^2 - OA^2 = {d*d} - {r*r} = {v}$.",) * 2, (f"${ov('PA')}$, ${ov('PB')}$-г төвөөр дамжуулж бичээрэй. ${ov('OB')} = -{ov('OA')}$.", f"Write ${ov('PA')}$ and ${ov('PB')}$ through the centre. ${ov('OB')} = -{ov('OA')}$."),
             [z(f"({d}*cos(1)+{r})*({d}*cos(1)-{r})+({d}*sin(1))**2", v)], fig=geo_fig(pts, ob, show=("O", "A", "B", "P"), height=200))


@X.kind("compare", 3, [(3, 4), (5, 12), (8, 15)])
def _(a, b):
    r = int(sp.sqrt(a * a + b * b))
    e = f"{a}\\cos x + {b}\\sin x"
    return P(f"$x$ дурын өнцөг. ${e}$ илэрхийллийн хамгийн их утгыг $\\langle {a},\\ {b} \\rangle$ ба $\\langle \\cos x,\\ \\sin x \\rangle$ векторын тусламжтай олоорой.", f"$x$ is any angle. Use the vectors $\\langle {a},\\ {b} \\rangle$ and $\\langle \\cos x,\\ \\sin x \\rangle$ to find the greatest value of ${e}$.", f"${r}$",
             [(f"${a+b}$", "both-one", ("Синус ба косинус зэрэг $1$ болохгүй.", "Sine and cosine are never $1$ together.")), (f"${b}$", "one-term", ("Энэ нь $x = 90^\\circ$ үеийн утга. Үүнээс их утга бий.", "That is the value at $x = 90^\\circ$. There is a larger one.")), (f"${r*r}$", "no-root")],
             (f"Илэрхийлэл нь ${v2(a, b)}$ ба нэгж векторын скаляр үржвэр: ${r} \\cdot 1 \\cdot \\cos\\theta$. $\\theta = 0^\\circ$ үед хамгийн их, ${r}$.", f"The expression is the dot product of ${v2(a, b)}$ and a unit vector: ${r} \\cdot 1 \\cdot \\cos\\theta$. It is greatest at $\\theta = 0^\\circ$, where it is ${r}$."), ("Хоёр дахь вектор ямар урттай вэ? Скаляр үржвэр хэзээ хамгийн их байх вэ?", "How long is the second vector? When is a dot product greatest?"), [f"sqrt({a}**2+{b}**2) == {r}"])


@X.kind("multi-step", 3, [(1, 1, 1), (2, 3, 4), (3, 5, 6)])
def _(p, q, r):
    n = p * p + q * q + r * r
    v = Q(-n, 2)
    C_ = "\\vec{c}"
    assert r < p + q
    return P(f"${A_} + {B_} + {C_} = \\vec{{0}}$, $|{A_}| = {p}$, $|{B_}| = {q}$, $|{C_}| = {r}$ бол ${A_} \\cdot {B_} + {B_} \\cdot {C_} + {C_} \\cdot {A_}$-г олоорой.", f"${A_} + {B_} + {C_} = \\vec{{0}}$, $|{A_}| = {p}$, $|{B_}| = {q}$ and $|{C_}| = {r}$. Find ${A_} \\cdot {B_} + {B_} \\cdot {C_} + {C_} \\cdot {A_}$.", m(v),
             [(m(-v), "sign2", ("Тэмдгийг шалгаарай: квадратуудын нийлбэр эерэг, бүгдийн нийлбэр $0$.", "Check the sign: the squares are positive and everything adds up to $0$.")), (m(2 * v), "not-halved", ("Скаляр үржвэр бүр задаргаанд хоёр удаа орно. Хоёрт хуваагаарай.", "Every dot product appears twice in the expansion. Divide by two.")), ("$0$", "zero", ("Векторуудын нийлбэр $0$ боловч үржвэрүүдийн нийлбэр $0$ биш.", "The vectors add up to zero, but the products do not.")), (m(Q(p * q + q * r + r * p)), "same-direction", ("Векторуудыг бүгд ижил чиглэлтэй гэж үзжээ. Тэгвэл нийлбэр нь тэг болохгүй.", "This takes all the vectors in the same direction. Then their sum would not be zero."))],
             (f"$|{A_} + {B_} + {C_}|^2 = {p*p} + {q*q} + {r*r} + 2S = 0$, энд $S$ нь олох нийлбэр. $S = {L(v)}$.", f"$|{A_} + {B_} + {C_}|^2 = {p*p} + {q*q} + {r*r} + 2S = 0$, where $S$ is the sum wanted. $S = {L(v)}$."), (f"$|{A_} + {B_} + {C_}|^2$-ыг задлаарай.", f"Expand $|{A_} + {B_} + {C_}|^2$."), [f"{p}**2+{q}**2+{r}**2+2*{s_(v)} == 0"])


PARTS = [A, B, C, D, E, F_, G, H, X]
