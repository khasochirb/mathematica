# -*- coding: utf-8 -*-
"""Vectors and Matrices · The dot product.

Skill: find a dot product from components, from lengths and an angle, or from
how far one vector goes along another, and turn right angles, lengths and
angles into equations with it.
What goes wrong: a vector given as the answer; the angle taken between vectors
that do not share a start; |u + v| found by adding lengths, or its middle term
lost; cancelling a vector as if it were a number; the parallel and the
perpendicular test swapped; k = 0 forgotten where the vectors turn opposite.
Can do it: read a dot product from a figure without coordinates, expand
products of sums, and measure or prove a geometric fact with it.
The lessons teach no projection formula, so part B explains the length along a
vector in its method line.
"""
import itertools
import math

import sympy as sp

from bank_kit import W, WHY, P, Part, Q, S, ang, arc, circle, geo_fig, par, plane, polygon, rat, seg, table
from vector_kit import arrow, ex, garrow, ov, vc, vectors

UNIT, PREFIX = "the-dot-product", "vec-dp"
TITLE = ("Скаляр үржвэр", "The Dot Product")
BLURB = ("Скаляр үржвэрийг координатаар, урт ба өнцгөөр, зургаас олох, өнцөг ба перпендикуляр байх нөхцөл, нийлбэрийн уртын квадратыг задлах, геометрийн бодлогод хэрэглэх.",
         "The dot product from components, from lengths and angles and from figures, angles and perpendicularity, expanding the square of a length, and geometry with vectors.")
MASTERY = {
    "skill": ("Скаляр үржвэрийг координатаар, урт ба өнцгөөр, зургаас олж, өнцөг, урт, перпендикуляр байх нөхцөлийг түүгээр илэрхийлнэ.",
              "Find a dot product from components, from lengths and an angle or from a figure, and express angles, lengths and right angles with it."),
    "mistakes": [
        ("Скаляр үржвэрийн хариуг вектор гэж бичих.", "Writing the result of a dot product as a vector."),
        ("Нэг цэгээс эхлээгүй хоёр векторын хоорондох өнцгийг буруу авах.", "Taking the wrong angle for two vectors that do not start at one point."),
        ("$|\\vec{u} + \\vec{v}|^2$-ыг задлахдаа $2\\vec{u} \\cdot \\vec{v}$ гишүүнийг орхих.", "Leaving out the term $2\\vec{u} \\cdot \\vec{v}$ when $|\\vec{u} + \\vec{v}|^2$ is expanded."),
        ("$\\vec{u} \\cdot \\vec{v} = \\vec{u} \\cdot \\vec{w}$ тэнцэтгэлийг $\\vec{u}$-д хураах.", "Cancelling $\\vec{u}$ in $\\vec{u} \\cdot \\vec{v} = \\vec{u} \\cdot \\vec{w}$."),
        ("Параллель ба перпендикуляр байх нөхцөлийг андуурах.", "Mixing up the conditions for parallel and for perpendicular."),
    ],
    "canDo": ("Координатгүй зургаас скаляр үржвэрийг олж, нийлбэрүүдийн үржвэрийг задалж, геометрийн чанарыг вектороор хэмжиж, баталж чадна.",
              "Find a dot product in a figure without coordinates, expand products of sums, and measure or prove a geometric fact with vectors."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "sign": ("Тэмдэг буруу болжээ. Өнцөг хурц уу, мохоо юу гэдгийг хараарай.", "The sign is wrong. Look whether the angle is acute or obtuse."),
    "minus": ("Хоёр үржвэрийг нэмэхийн оронд хасжээ.", "The two products were subtracted instead of added."),
    "missing": ("Нэг хариуг орхижээ.", "One of the answers is missing."),
    "not-perp": ("Энэ хариунд скаляр үржвэр нь тэг гарахгүй. Орлуулж шалгаарай.", "With this answer the dot product is not zero. Put it in and check."),
    "angle-only": ("Зөвхөн векторуудын чиглэл эсвэл зөвхөн уртыг харсан байна. Скаляр үржвэрт хоёулаа нөлөөлнө.", "Only the directions or only the lengths were looked at. Both matter for the dot product."),
    "count": ("Нэг бүрчлэн дахин шалгаарай.", "Check them again one by one."),
})
u, v, w, a_, b_ = "\\vec{u}", "\\vec{v}", "\\vec{w}", "\\vec{a}", "\\vec{b}"


# --- helpers ----------------------------------------------------------------
def n(x):
    return f"${ex(x)}$"


def V(*c):
    return f"${vc(*c)}$"


def dot(p, q):
    return sum(sp.nsimplify(i) * sp.nsimplify(j) for i, j in zip(p, q))


def ds(p, q):
    """The dot product written out: 2 \\cdot (-1) + 3 \\cdot 4."""
    return " + ".join(f"{ex(i)} \\cdot {par(j)}" for i, j in zip(p, q)).replace("+ -", "- ")


def sub(p, q):
    return (q[0] - p[0], q[1] - p[1])


def cs(p, q):
    return f"({p[0]})*({q[0]})+({p[1]})*({q[1]})"


def pol(r, d):
    return (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))


def same(x, y):
    return abs(float(x) - float(y)) < 1e-9


def alt(right, pool, word):
    """The other answers of a short list of words."""
    return [(t, "count", word) for t in pool if t != right]


def lp(name, p):
    return f"{name}{vc(*p)}"


OA, OB, OP_ = ov("OA"), ov("OB"), ov("OP")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Скаляр үржвэрийг олох", "Finding a dot product"),
         ("Скаляр үржвэр нь вектор биш, тоо.", "A dot product is a number, not a vector."),
         ("Скаляр үржвэрийг координатаар, мөн урт ба өнцгөөр олж, утгыг нь ойлгох.", "Find a dot product from components or from lengths and an angle, and know what kind of thing it is."),
         ("$(x_1,\\ y_1) \\cdot (x_2,\\ y_2) = x_1x_2 + y_1y_2$. Мөн $\\vec{u} \\cdot \\vec{v} = |\\vec{u}||\\vec{v}|\\cos\\theta$, энд $\\theta$ нь нэг цэгээс эхлүүлсэн хоёр векторын хоорондох өнцөг.",
          "$(x_1,\\ y_1) \\cdot (x_2,\\ y_2) = x_1x_2 + y_1y_2$. Also $\\vec{u} \\cdot \\vec{v} = |\\vec{u}||\\vec{v}|\\cos\\theta$, where $\\theta$ is the angle between the two vectors drawn from one point."))


@A.kind("figure", 1, [((-5, 1), (-1, 3), (1, 4), (4, -1)), ((-4, -2), (-5, 4), (0, 1), (5, 3)), ((5, 5), (2, 1), (-5, 0), (-3, -4))])
def _(a, b, c, d):
    p, q = sub(a, b), sub(c, d)
    r = dot(p, q)
    return P(f"Зурагт хоёр векторыг үзүүлжээ. ${ov('AB')} \\cdot {ov('CD')}$ скаляр үржвэрийг олоорой.", f"The figure shows two vectors. Find the dot product ${ov('AB')} \\cdot {ov('CD')}$.", n(r),
             [(n(dot(b, d)), "arith", ("$B$ ба $D$ цэгийн координатыг үржүүлжээ. Вектор бүрээс эхлэлийг нь хасах хэрэгтэй.", "The coordinates of $B$ and $D$ were multiplied. Take the start away from the end first.")), (n(p[0]*q[0] - p[1]*q[1]), "minus"), (n(p[0]*q[1] + p[1]*q[0]), "arith", ("Нэгийн $x$-ийг нөгөөгийн $y$-ээр үржүүлжээ. Ижил нэртэй координатуудыг үржүүлнэ.", "The $x$ of one was multiplied by the $y$ of the other. Multiply components of the same kind.")), (n(-r), "sign", ("Нэг векторыг төгсгөлөөс нь эхлэл рүү уншжээ.", "One of the vectors was read from its end to its start.")), (n(r + 1), "arith")],
             (f"${ov('AB')} = {vc(*p)}$, ${ov('CD')} = {vc(*q)}$. ${ds(p, q)} = {r}$.", f"${ov('AB')} = {vc(*p)}$ and ${ov('CD')} = {vc(*q)}$. ${ds(p, q)} = {r}$."),
             ("Вектор бүрийг эхлэлээс нь төгсгөл хүртэл нүдээр тоолж координатаар бичээрэй.", "Count squares from the start to the end of each vector and write its components."), [f"Eq({cs(p, q)}, {r})"],
             fig=vectors((-6, 6), (-6, 6), [(a, b), (c, d)], blue=[1], points=[(*a, "A"), (*b, "B"), (*c, "C"), (*d, "D")]))


@A.kind("reverse", 1, [("5x - (y - 2x)", (7, -1), "7x - y", (3, -1), (5, -1)), ("3(x - 2y) + 4y", (3, -2), "3x - 2y", (3, 2), (3, -6)), ("2(y - x) - 5(x + y)", (-7, -3), "-7x - 3y", (3, 7), (-7, 7))])
def _(t, r, s, w1, w2):
    X, Y = sp.symbols("x y")
    e = {(7, -1): 5*X-(Y-2*X), (3, -2): 3*(X-2*Y)+4*Y, (-7, -3): 2*(Y-X)-5*(X+Y)}[r]
    assert sp.expand(e - r[0]*X - r[1]*Y) == 0
    slip = ("Хаалтыг нээхдээ тэмдэг эсвэл коэффициентыг алджээ. $x = 1$, $y = 1$ гэж авч шалгаарай.", "A sign or a coefficient was lost when the brackets were opened. Test with $x = 1$ and $y = 1$.")
    assert sum(w1) != sum(r) and sum(w2) != sum(r)
    return P(f"${w}$ бол тогтмол вектор. Дурын ${v} = (x,\\ y)$ векторын хувьд ${v} \\cdot {w} = {t}$ бол ${w}$ векторыг олоорой.", f"${w}$ is a fixed vector. For every vector ${v} = (x,\\ y)$, ${v} \\cdot {w} = {t}$. Find ${w}$.", V(*r),
             [(V(*w1), "arith", slip), (V(*w2), "arith", slip), (V(r[1], r[0]), "arith", ("Хоёр координатын байрыг сольжээ. Эхний координат нь $x$-ийн коэффициент.", "The two components are swapped. The first one is the coefficient of $x$."))],
             (f"${t} = {s}$. Энэ нь $(x,\\ y) \\cdot {vc(*r)}$ тул ${w} = {vc(*r)}$.", f"${t} = {s}$. This is $(x,\\ y) \\cdot {vc(*r)}$, so ${w} = {vc(*r)}$."),
             ("Илэрхийллийг хялбарчлаад $x$ ба $y$-ийн коэффициентыг хараарай.", "Simplify the expression and look at the coefficients of $x$ and $y$."),
             [f"Eq(expand({sp.sstr(e)} - ({r[0]}*x+({r[1]})*y)), 0)"])


@A.kind("reverse", 1, [((2, 1), 7, (1, 3), 11, 1, 1), ((5, 2), 9, (1, -3), 4, 1, -1), ((1, 4), 6, (3, -2), -5, 2, 1)])
def _(p, x, q, y, s, t):
    r = (s*p[0] + t*q[0], s*p[1] + t*q[1])
    val = s*x + t*y
    how = ("" if s == 1 else str(s)) + vc(*p) + (" + " if t == 1 else " - ") + vc(*q)
    hw = f"{'' if s == 1 else f'{s} \\cdot '}{x} {'+' if t == 1 else '-'} {par(y)}"
    M = sp.Matrix([p, q]).LUsolve(sp.Matrix([x, y]))
    assert dot(M, r) == val
    return P(f"${u} \\cdot {vc(*p)} = {x}$, ${u} \\cdot {vc(*q)} = {y}$ бол ${u} \\cdot {vc(*r)}$ хэд вэ?", f"${u} \\cdot {vc(*p)} = {x}$ and ${u} \\cdot {vc(*q)} = {y}$. What is ${u} \\cdot {vc(*r)}$?", n(val),
             [(n(s*x - t*y), "arith", ("Хоёр дахь тоог буруу тэмдэгтэй авчээ.", "The second number was taken with the wrong sign.")), (n(x*y), "arith", ("Хоёр тоог үржүүлжээ. Векторууд хэрхэн нийлж байгааг хараарай.", "The two numbers were multiplied. Look at how the vectors combine.")), (n(x + 2*y), "arith"), (n(val + 1), "arith")],
             (f"${vc(*r)} = {how}$. Скаляр үржвэрт хаалт нээж болдог тул ${u} \\cdot {vc(*r)} = {hw} = {val}$.", f"${vc(*r)} = {how}$. A dot product can be opened over a sum, so ${u} \\cdot {vc(*r)} = {hw} = {val}$."),
             (f"${vc(*r)}$ векторыг өгсөн хоёр вектороор илэрхийлж үзээрэй. ${u}$-г олох албагүй.", f"Try to build ${vc(*r)}$ from the two given vectors. You need not find ${u}$."),
             [f"Eq(Matrix([[{p[0]},{p[1]}],[{q[0]},{q[1]}]]).solve(Matrix([{x},{y}])).dot(Matrix([{r[0]},{r[1]}])), {val})"])


@A.kind("open", 2, [((1, 2, 3, 5), 1), ((-2, 1, 3, 4), -1), ((-3, -1, 2, 6), 1)])
def _(c, s):
    a, b, d, e = c
    al = {a*b + d*e: ((a, d), (b, e)), a*d + b*e: ((a, b), (d, e)), a*e + b*d: ((a, b), (e, d))}
    r = max(al) if s == 1 else min(al)
    assert len(al) == 3 and r == (max if s == 1 else min)(t[0]*t[2] + t[1]*t[3] for t in itertools.permutations(c))
    p, q = al[r]
    W1 = ("хамгийн их", "greatest") if s == 1 else ("хамгийн бага", "least")
    lst = ",\\ ".join(map(str, c))
    lst = f"${lst}$"
    return P(f"{lst} гэсэн дөрвөн тоог $(\\square,\\ \\square) \\cdot (\\square,\\ \\square)$ скаляр үржвэрийн дөрвөн нүдэнд нэг нэгээр нь бичнэ. Гарч болох {W1[0]} утгыг олоорой.", f"The four numbers {lst} are written into the four boxes of $(\\square,\\ \\square) \\cdot (\\square,\\ \\square)$, one in each box. Find the {W1[1]} possible value.", n(r),
             [(n(k), "arith", (f"${vc(*al[k][0])} \\cdot {vc(*al[k][1])}$ нь ийм утгатай, харин илүү сайн байрлал бий.", f"${vc(*al[k][0])} \\cdot {vc(*al[k][1])}$ has this value, but there is a better arrangement.")) for k in al if k != r] + [(n(r + s), "arith", ("Энэ утга гарахгүй. Дөрвөн тоог хосоор нь хуваах гурван аргыг бүгдийг шалгаарай.", "This value cannot be reached. Check all three ways of pairing the numbers."))],
             (f"Дөрвөн тоог хосоор хуваах гурван арга бий: " + ", ".join(f"${par(i) if i > 0 else i} \\cdot {par(j)} + {par(k) if k > 0 else par(k)} \\cdot {par(m)} = {i*j+k*m}$" for i, j, k, m in ((a, b, d, e), (a, d, b, e), (a, e, b, d))) + f". Тэдний {W1[0]} нь ${r}$.",
              f"There are three ways to pair the numbers: " + ", ".join(f"${par(i) if i > 0 else i} \\cdot {par(j)} + {par(k) if k > 0 else par(k)} \\cdot {par(m)} = {i*j+k*m}$" for i, j, k, m in ((a, b, d, e), (a, d, b, e), (a, e, b, d))) + f". The {W1[1]} is ${r}$."),
             ("Чухал нь зөвхөн аль тоо алинтай нь үржигдэх вэ гэдэг.", "All that matters is which number is multiplied by which."),
             [f"Eq({'Max' if s == 1 else 'Min'}({a*b}+{d*e}, {a*d}+{b*e}, {a*e}+{b*d}), {r})"])


KN = {"n": ("тоо", "a number"), "v": ("вектор", "a vector"), "x": ("утгагүй", "meaningless")}


@A.kind("recall", 2, [("n", [(f"{u} \\cdot ({v} + {w})", "n"), (f"({u} \\cdot {v}){w}", "v"), (f"|{u}| - {u} \\cdot {v}", "n"), (f"{v} \\cdot {v}", "n"), (f"|{u} + {v}|", "n")]),
                      ("v", [(f"({u} \\cdot {v}){w}", "v"), (f"{u} \\cdot ({v} - {w})", "n"), (f"|{u}|{v}", "v"), (f"{v} \\cdot {v} + |{v}|", "n"), (f"({u} + {v}) \\cdot {w}", "n")]),
                      ("x", [(f"{u} + {u} \\cdot {v}", "x"), (f"|{u}|^2 - {v} \\cdot {v}", "n"), (f"({u} - {v}) \\cdot ({u} + {v})", "n"), (f"{u} \\cdot {v} - {w}", "x"), (f"|{v}| + {v}", "x")])])
def _(k, L):
    g = [i + 1 for i, (_, t) in enumerate(L) if t == k]
    r = len(g)
    q = {"n": ("хэд нь тоо вэ", "How many of them are numbers"), "v": ("хэд нь вектор вэ", "How many of them are vectors"), "x": ("хэд нь утгагүй вэ", "How many of them have no meaning")}[k]
    t = [[f"${i+1}$", f"${e}$"] for i, (e, _) in enumerate(L)]
    lst = lambda s: ", ".join(f"${i+1}$" for i, (_, c) in enumerate(L) if c == s) or "$0$"
    pm = [("тоо", "Numbers", "n"), ("вектор", "vectors", "v"), ("утгагүй", "no meaning", "x")]
    use = [x for x in pm if any(c == x[2] for _, c in L)]
    return P(f"${u}$, ${v}$, ${w}$ нь вектор. Хүснэгтийн илэрхийлэл бүр тоо, вектор, эсвэл утгагүй бичлэг байна. Тэдний {q[0]}?" + table(["№", "Илэрхийлэл"], t), f"${u}$, ${v}$ and ${w}$ are vectors. Each expression in the table is a number, a vector, or has no meaning. {q[1]}?" + table(["No.", "Expression"], t), n(r),
             [(n(j), "count", ("Хаалтын доторхоос эхлээд үр дүн бүр тоо юу, вектор уу гэдгийг бичээрэй.", "Work from the brackets outwards and note whether each result is a number or a vector.")) for j in range(1, 6) if j != r],
             ("Дугаараар нь ялгавал " + "; ".join(f"{m}: {lst(c)}" for m, _, c in use) + ".", "Rows of the table by kind. " + "; ".join(f"{e}: {lst(c)}" for _, e, c in use) + "."),
             ("Хоёр векторын скаляр үржвэр нь тоо. Тоо ба векторыг нэмж болохгүй.", "The dot product of two vectors is a number. A number and a vector cannot be added."), None)


@A.kind("figure", 2, [(4, 1, 5), (6, 12, 10), (2, 2, 7)])
def _(r, h, k):
    f = abs(h - k) * 30
    f = min(f, 360 - f)
    val = sp.nsimplify(r*r*sp.cos(sp.rad(f)))
    A1, B1 = pol(1, 90 - 30*h), pol(1, 90 - 30*k)
    assert same(r*r*(A1[0]*B1[0] + A1[1]*B1[1]), val)
    pts = {"O": (0, 0), "A": pol(3, 90 - 30*h), "B": pol(3, 90 - 30*k)}
    obj = [circle("O", 3)]
    for i in range(12):
        pts[f"_s{i}"], pts[f"_e{i}"] = pol(2.8, 30*i), pol(3.2, 30*i)
        obj.append(seg(f"_s{i}", f"_e{i}"))
    obj += garrow(pts, "O", "A", color="accent") + garrow(pts, "O", "B", color="accent")
    si = sp.nsimplify(r*r*sp.sin(sp.rad(f)))
    return P(f"$O$ төвтэй, ${r}$ радиустай тойргийг ижил $12$ нумд хуваажээ. Зурагт өгсөн векторуудын ${OA} \\cdot {OB}$ скаляр үржвэрийн яг утгыг олоорой.", f"The circle with centre $O$ and radius ${r}$ is divided into $12$ equal arcs. Find the exact value of ${OA} \\cdot {OB}$ for the vectors in the figure.", n(val),
             [(n(-val), "sign"), (n(val / r), "arith", ("Радиусыг нэг л удаа үржүүлжээ. Хоёр вектор хоёулаа радиустай тэнцүү урттай.", "The radius was used only once. Both vectors are as long as the radius.")), (n(si), "arith", ("Косинусын оронд синус авчээ.", "The sine was used instead of the cosine.")), (n(r*r), "arith", ("Өнцгийг тооцоогүй байна.", "The angle was left out."))],
             (f"Нэг нум ${30}^\\circ$ тул $\\angle AOB = {f}^\\circ$. ${r} \\cdot {r} \\cdot \\cos {f}^\\circ = {ex(val)}$.", f"One arc is ${30}^\\circ$, so $\\angle AOB = {f}^\\circ$. ${r} \\cdot {r} \\cdot \\cos {f}^\\circ = {ex(val)}$."),
             ("Нэг нумд хэдэн градусын төв өнцөг харгалзах вэ?", "How many degrees at the centre belong to one arc?"), [f"Eq({r}**2*cos({f}*pi/180), {val})"], fig=geo_fig(pts, obj, show=["O", "A", "B"], height=190))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэг векторын нөгөөгийн дагуух хэсэг", "How far one vector goes along another"),
         ("Скаляр үржвэр зөвхөн нэг векторын нөгөөгийн дагуух хэсгээс хамаарна.", "A dot product depends only on the part of one vector that lies along the other."),
         ("Скаляр үржвэрийг перпендикуляр буулгаж тайлбарлах, векторыг хоёр хэсэгт задлах.", "Read a dot product by dropping a perpendicular, and split a vector into two parts."),
         ("${OA} \\cdot {OB} = |{OA}| \\cdot |{OB}|\\cos\\theta$. Энд $|{OB}|\\cos\\theta$ нь $B$-ээс $OA$ шулуунд буулгасан перпендикулярын суурь $O$-гоос $OA$-ийн дагуу хэр зайд буухыг заана: $A$-гийн талд бол эерэг, эсрэг талд бол сөрөг.".replace("{OA}", OA).replace("{OB}", OB),
          "${OA} \\cdot {OB} = |{OA}| \\cdot |{OB}|\\cos\\theta$. Here $|{OB}|\\cos\\theta$ tells how far from $O$ along the line $OA$ the foot of the perpendicular from $B$ lies: positive on the side of $A$, negative on the other side.".replace("{OA}", OA).replace("{OB}", OB)))


@B.kind("figure", 1, [(5, 3, (4, 2, -2)), (4, 6, (3, -1, -3)), (6, -2, (4, 2.4, -2))])
def _(a, h, hs):
    t = 20
    at = lambda x, y: (x*math.cos(math.radians(t)) - y*math.sin(math.radians(t)), x*math.sin(math.radians(t)) + y*math.cos(math.radians(t)))
    pts = {"O": (0, 0), "A": at(a, 0), "H": at(h, 0), "B": at(h, hs[0]), "C": at(h, hs[1]), "D": at(h, hs[2])}
    pts |= {"_1": at(min(h, 0) - .6, 0), "_2": at(max(a, h) + .6, 0), "_3": at(h, hs[0] + .5), "_4": at(h, hs[2] - .5), "_5": at(h + .01, 0)}
    assert all(same(pts["A"][0]*pts[k][0] + pts["A"][1]*pts[k][1], a*h) for k in "BCD")
    obj = [seg("_1", "_2", dashed=True), seg("_3", "_4", dashed=True), ang("H", "_2", "_4", right=True)] + garrow(pts, "O", "A", color="accent")
    r = 3*a*h
    beh = h < 0
    ohs = f"$OA = {a}$, $OH = {abs(h)}$"
    return P(f"Зурагт $B$, $C$, $D$ цэг $OA$ шулуунд $H$ цэгт татсан перпендикуляр дээр оршино. {ohs} бол ${OA} \\cdot {OB} + {OA} \\cdot {ov('OC')} + {OA} \\cdot {ov('OD')}$ нийлбэрийг олоорой.", f"In the figure $B$, $C$ and $D$ lie on the perpendicular to the line $OA$ at $H$. {ohs}. Find the sum ${OA} \\cdot {OB} + {OA} \\cdot {ov('OC')} + {OA} \\cdot {ov('OD')}$.", n(r),
             [(n(a*h), "arith", ("Энэ бол зөвхөн нэг скаляр үржвэр. Гурвыг нэмэх хэрэгтэй.", "That is one dot product only. Three of them are added.")), (n(-r), "sign", ("$H$ цэг $O$-гийн аль талд байгааг хараарай.", "Look on which side of $O$ the point $H$ lies.")), (n(3*a*a), "arith", ("Дагуух хэсэг нь $OA$ биш, $OH$.", "The part along the line is $OH$, not $OA$."))],
             (f"Гурван цэгээс $OA$ шулуунд буулгасан перпендикулярын суурь нь нэг цэг $H$. " + (f"$H$ нь $A$-гийн эсрэг талд тул дагуух хэсэг ${h}$. " if beh else "") + f"Иймд үржвэр бүр ${a} \\cdot {par(h)} = {a*h}$, нийлбэр $3 \\cdot {par(a*h)} = {r}$.", f"The perpendiculars from all three points to the line $OA$ have the same foot $H$. " + (f"$H$ is on the side away from $A$, so the part along is ${h}$. " if beh else "") + f"Each product is ${a} \\cdot {par(h)} = {a*h}$ and the sum is $3 \\cdot {par(a*h)} = {r}$."),
             ("Гурван векторын $OA$ шулууны дагуух хэсгийг жишээрэй.", "Compare the parts of the three vectors along the line $OA$."), [f"Eq(3*{a}*({h}), {r})"], fig=geo_fig(pts, obj, show=["O", "A", "B", "C", "D", "H"], height=200))


@B.kind("figure", 2, [((3, 1), (2, 6), "x"), ((2, -3), (5, 4), "x"), ((4, 2), (-3, 1), "y")])
def _(a, b, ax):
    d = dot(a, b)
    i = 0 if ax == "x" else 1
    t = Q(d, a[i])
    assert t.q == 1
    p, wrongp = ((t, 0), (b[0], 0)) if i == 0 else ((0, t), (0, b[1]))
    mk = lambda z: (z, 0) if i == 0 else (0, z)
    return P(f"$A$, $B$ цэгийг зурагт үзүүлжээ. $P$ цэг ${ax}$ тэнхлэг дээр оршино. ${OA} \\cdot {OP_} = {OA} \\cdot {OB}$ бол $P$ цэгийн координатыг олоорой.", f"The figure shows the points $A$ and $B$. The point $P$ lies on the ${ax}$-axis and ${OA} \\cdot {OP_} = {OA} \\cdot {OB}$. Find the coordinates of $P$.", V(*p),
             [(V(*wrongp), "arith", ("$B$-ээс тэнхлэг рүү перпендикуляр буулгажээ. Перпендикулярыг $OA$ шулуунтай холбож бодно.", "A perpendicular was dropped from $B$ to the axis. It is the line $OA$ that matters.")), (V(*mk(d)), "arith", (f"${OA} \\cdot {OB} = {W(d, 'acc')[1:]} $A$-гийн координатад хуваах үлджээ.", f"${OA} \\cdot {OB} = {d}$ still has to be divided by the coordinate of $A$.")), (V(*mk(-t)), "sign", ("Орлуулж шалгаарай: скаляр үржвэрийн тэмдэг таарахгүй байна.", "Put it back: the sign of the dot product does not agree.")), (V(*p[::-1]), "arith", ("Энэ цэг нөгөө тэнхлэг дээр байна.", "This point is on the other axis."))],
             (f"${OA} \\cdot {OB} = {ds(a, b)} = {d}$. $P{('(t,\\ 0)' if i == 0 else '(0,\\ t)')}$ гэвэл ${a[i]}t = {d}$, $t = {t}$. ($BP$ ба $OA$ перпендикуляр байна.)", f"${OA} \\cdot {OB} = {ds(a, b)} = {d}$. With $P{('(t,\\ 0)' if i == 0 else '(0,\\ t)')}$ we get ${a[i]}t = {d}$ and $t = {t}$. ($BP$ is perpendicular to $OA$.)"),
             ("$P$ цэгийн нэг координат тэг. Нөгөөг нь $t$ гэж тэмдэглээрэй.", "One coordinate of $P$ is zero. Call the other one $t$."), [f"Eq({cs(a, p)}, {cs(a, b)})", f"Eq({cs(a, sub(b, p))}, 0)"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), a), ((0, 0), b)], blue=[1], points=[(0, 0, "O"), (*a, "A"), (*b, "B")]))


@B.kind("multi-step", 2, [((1, 2), (7, 4)), ((3, -1), (5, -5)), ((2, 1), (-5, 0))])
def _(a, b):
    t = Q(dot(a, b), dot(a, a))
    p = (t*a[0], t*a[1])
    q = sub(p, b)
    assert dot(q, a) == 0 and t.q == 1
    PQ = "\\vec{p}", "\\vec{q}"
    return P(f"${v} = {vc(*b)}$ векторыг ${v} = {PQ[0]} + {PQ[1]}$ гэж задалжээ. ${PQ[0]}$ нь ${u} = {vc(*a)}$ вектортой параллель, ${PQ[1]}$ нь ${u}$-д перпендикуляр. ${PQ[0]}$ векторыг олоорой.", f"The vector ${v} = {vc(*b)}$ is split as ${v} = {PQ[0]} + {PQ[1]}$, where ${PQ[0]}$ is parallel to ${u} = {vc(*a)}$ and ${PQ[1]}$ is perpendicular to ${u}$. Find ${PQ[0]}$.", V(*p),
             [(V(*q), "arith", (f"Энэ бол перпендикуляр хэсэг ${PQ[1]}$.", f"That is the perpendicular part ${PQ[1]}$.")), (V(*(dot(a, b)*x for x in a)), "arith", (f"${u} \\cdot {u}$-д хуваагаагүй байна.", f"It was not divided by ${u} \\cdot {u}$.")), (V(-p[0], -p[1]), "sign", (f"Чиглэл нь эсрэг байна. ${v} - {PQ[0]}$ нь ${u}$-д перпендикуляр болохгүй.", f"The direction is opposite. Then ${v} - {PQ[0]}$ is not perpendicular to ${u}$."))],
             (f"${PQ[0]} = t{u}$ гэвэл $({v} - t{u}) \\cdot {u} = 0$, эндээс ${dot(a, b)} - {dot(a, a)}t = 0$, $t = {t}$. ${PQ[0]} = {vc(*p)}$. Шалгавал ${PQ[1]} = {vc(*q)}$ ба ${PQ[1]} \\cdot {u} = 0$.", f"Let ${PQ[0]} = t{u}$. Then $({v} - t{u}) \\cdot {u} = 0$, so ${dot(a, b)} - {dot(a, a)}t = 0$ and $t = {t}$. ${PQ[0]} = {vc(*p)}$. Check: ${PQ[1]} = {vc(*q)}$ and ${PQ[1]} \\cdot {u} = 0$."),
             (f"${PQ[0]}$ нь ${u}$-г ямар нэг $t$ тоогоор үржүүлсэнтэй тэнцүү.", f"${PQ[0]}$ is ${u}$ multiplied by some number $t$."), [f"Eq({cs(a, q)}, 0)", f"Eq(({p[0]})*({a[1]}), ({p[1]})*({a[0]}))"])


@B.kind("multi-step", 2, [(5, 13, 25), (4, 10, -24), (3, 7, 15)])
def _(a, b, d):
    h = Q(d, a)
    r = sp.sqrt(b*b - h*h)
    assert abs(h) < b
    return P(f"$OA = {a}$, $OB = {b}$, ${OA} \\cdot {OB} = {d}$. $B$ цэгээс $OA$ шулуун хүртэлх зай{'н яг утгыг' if not r.is_Integer else 'г'} олоорой.", f"$OA = {a}$, $OB = {b}$ and ${OA} \\cdot {OB} = {d}$. Find the distance from $B$ to the line $OA$. Give an exact value." if not r.is_Integer else f"$OA = {a}$, $OB = {b}$ and ${OA} \\cdot {OB} = {d}$. Find the distance from $B$ to the line $OA$.", n(r),
             [(n(abs(h)), "arith", ("Энэ бол шулууны дагуух хэсгийн урт. Перпендикулярын урт хэрэгтэй.", "That is the length along the line. The length of the perpendicular is wanted.")), (n(b*b - h*h), "arith", ("Язгуур гаргах үлджээ.", "The square root still has to be taken.")), (n(b - abs(h)), "arith", ("Уртуудыг хасжээ. Пифагорын теоремд квадратуудыг хасна.", "The lengths were subtracted. The Pythagorean theorem subtracts squares.")), (n(sp.sqrt(b*b + h*h)), "arith", ("Квадратуудыг нэмжээ. $OB$ нь гипотенуз.", "The squares were added. $OB$ is the hypotenuse."))],
             (f"$B$-ээс буулгасан перпендикулярын суурийг $H$ гэвэл $OH = \\frac{{{abs(d)}}}{{{a}}} = {abs(h)}$. $BH = \\sqrt{{{b}^2 - {abs(h)}^2}} = {ex(r)}$.", f"Let $H$ be the foot of the perpendicular from $B$. $OH = \\frac{{{abs(d)}}}{{{a}}} = {abs(h)}$. $BH = \\sqrt{{{b}^2 - {abs(h)}^2}} = {ex(r)}$."),
             ("Эхлээд $B$-ээс буулгасан перпендикулярын суурь $O$-гоос хэр зайд байхыг олоорой.", "First find how far from $O$ the foot of the perpendicular from $B$ lies."), [f"Eq(sqrt({b}**2 - ({S(h)})**2), {r})", f"Eq({a}*({S(h)}), {d})"])


@B.kind("figure", 2, [(-25, 4, {"P": (2.2, 4.4), "Q": (4.6, -1), "R": (-1.8, 3)}, "rpq"), (35, 4, {"P": (-1.5, -3.8), "Q": (1.2, 4), "R": (3.2, 1.2)}, "pqr"), (155, 3.5, {"P": (3.8, 1.6), "Q": (1.2, -4.4), "R": (2.4, 3.6)}, "qrp")])
def _(t, a, L, order):
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
    at = lambda x, y: (x*c - y*s, x*s + y*c)
    pts = {"O": (0, 0), "A": at(a, 0), **{k: at(*p) for k, p in L.items()}}
    dots = {k: pts["A"][0]*pts[k][0] + pts["A"][1]*pts[k][1] for k in L}
    assert "".join(sorted(L, key=dots.get)).lower() == order
    far = "".join(sorted(L, key=lambda k: math.hypot(*L[k]))).lower()
    assert far != order
    ch = lambda o: "$" + " < ".join(o) + "$"
    obj = garrow(pts, "O", "A", color="accent", size=.4) + [o for k in L for o in garrow(pts, "O", k, size=.4)]
    al = [("".join(o), "count", ("Цэг бүрээс $OA$ шулуунд перпендикуляр буулгаад суурь цэгүүдийг жишээрэй.", "Drop a perpendicular from each point to the line $OA$ and compare the feet.")) for o in itertools.permutations("pqr")]
    pool = [(ch(far), "angle-only", ("Векторуудын уртаар нь эрэмбэлжээ. Чухал нь $OA$-ийн дагуух хэсэг.", "They were ordered by length. What matters is the part along $OA$.")), (ch(order[::-1]), "sign", ("Дарааллыг эсрэгээр нь бичжээ.", "The order is the wrong way round."))] + [(ch(o), t_, f) for o, t_, f in al]
    return P(f"Зурагт $p = {OA} \\cdot {OP_}$, $q = {OA} \\cdot {ov('OQ')}$, $r = {OA} \\cdot {ov('OR')}$ гэж тэмдэглэе. $p$, $q$, $r$ тоог $<$ тэмдгээр багаас нь их рүү эрэмбэлж бичээрэй.", f"For the figure let $p = {OA} \\cdot {OP_}$, $q = {OA} \\cdot {ov('OQ')}$ and $r = {OA} \\cdot {ov('OR')}$. Write $p$, $q$ and $r$ from least to greatest with $<$ signs.", ch(order), pool,
             (f"$OA$-ийн урт гурвууланд нь ижил тул зөвхөн перпендикулярын сууриудын байрлалыг жишнэ. $A$-гийн чиглэлд хамгийн хол буух нь ${order[2].upper()}$, хамгийн ар талд нь ${order[0].upper()}$. {ch(order)}.", f"$OA$ is the same in all three, so only the feet of the perpendiculars matter. The foot from ${order[2].upper()}$ is farthest in the direction of $A$ and the foot from ${order[0].upper()}$ is farthest back. {ch(order)}."),
             ("$OA$ шулууныг хоёр тийш нь сунгаад цэг бүрээс перпендикуляр буулгаарай.", "Extend the line $OA$ both ways and drop a perpendicular from each point."),
             [f"{round(L[x][0], 3)} < {round(L[y][0], 3)}" for x, y in zip(order.upper(), order.upper()[1:])], fig=geo_fig(pts, obj, show=["O", "A", *L], height=200))


@B.kind("figure", 3, [((3, 1), [(-4, 5), (-3, -2), (3, -3), (2, 4)], 1), ((-1, 2), [(-5, -1), (1, -4), (5, 3), (-2, 4)], -1), ((2, -3), [(-5, 1), (-2, -4), (5, -2), (3, 5)], 1)])
def _(a, L, s):
    vals = [int(dot(a, p)) for p in L]
    r = max(vals) if s == 1 else min(vals)
    o = min(vals) if s == 1 else max(vals)
    i = vals.index(r)
    assert vals.count(r) == 1
    from random import Random
    rn = Random(1)
    for _ in range(3000):
        z = [rn.random() for _ in L]
        p = [sum(k*q[j] for k, q in zip(z, L)) / sum(z) for j in (0, 1)]
        assert (a[0]*p[0] + a[1]*p[1] - r) * s <= 1e-9
    cr = [(L[(j+1) % 4][0]-L[j][0])*(L[(j+2) % 4][1]-L[(j+1) % 4][1]) - (L[(j+1) % 4][1]-L[j][1])*(L[(j+2) % 4][0]-L[(j+1) % 4][0]) for j in range(4)]
    assert all(c > 0 for c in cr) or all(c < 0 for c in cr)
    W1 = ("хамгийн их", "greatest", "farthest") if s == 1 else ("хамгийн бага", "least", "least far")
    others = sorted(set(vals) - {r, o}, reverse=(s == 1))
    lst = ", ".join(n(x) for x in vals)
    fa = max(L, key=lambda p: math.hypot(*p))
    return P(f"$P$ нь зурагт өгсөн дөрвөн өнцөгтийн дотор эсвэл тал дээр орших дурын цэг, ${u} = {vc(*a)}$. ${u} \\cdot {OP_}$-ийн {W1[0]} утгыг олоорой.", f"$P$ is any point inside or on the sides of the quadrilateral in the figure, and ${u} = {vc(*a)}$. Find the {W1[1]} value of ${u} \\cdot {OP_}$.", n(r),
             [(n(x), "arith", (f"Энэ утга нэг орой дээр гарна, гэхдээ {W1[0]} нь биш.", f"This value belongs to one of the vertices, but it is not the {W1[1]}.")) for x in others] + [(n(o), "arith", ("Эсрэг захын утгыг олжээ.", "That is the value at the opposite end.")), (n(r + s), "arith", ("Дөрвөн өнцөгтийн ямар ч цэгт ийм утга гарахгүй.", "No point of the quadrilateral gives this value."))],
             (f"${u}$-ийн чиглэлд перпендикуляр шулуун дээрх бүх цэгт утга ижил. Тэр шулууныг зөөвөл {W1[0]} утга орой дээр гарна. Дөрвөн оройд {lst} гарах тул хариу ${r}$, $P{vc(*L[i])}$ үед.", f"The value is the same on every line perpendicular to ${u}$. Sliding such a line shows that the {W1[1]} value is at a vertex. The four vertices give {lst}, so the answer is ${r}$, at $P{vc(*L[i])}$."),
             (f"${u}$-д перпендикуляр шулуун дээгүүр $P$ хөдлөхөд утга өөрчлөгдөхгүй. Тэгвэл хамгийн захын цэг хаана байх вэ?", f"The value stays the same when $P$ moves perpendicular to ${u}$. So where is the last point?"), [f"Eq({'Max' if s == 1 else 'Min'}({', '.join(cs(a, p) for p in L)}), {r})"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[[*L, L[0]]]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Векторуудын хоорондох өнцөг", "The angle between vectors"),
         ("Хоёр векторыг нэг цэгээс эхлүүлж зураад өнцгийг нь авна.", "The angle is taken with both vectors drawn from one point."),
         ("Өнцгийг скаляр үржвэрийн тэмдэг ба косинусаар олж, буруу өнцгөөс сэргийлэх.", "Find angles from the sign of a dot product and from the cosine, and avoid the wrong angle."),
         ("$\\cos\\theta = \\frac{\\vec{u} \\cdot \\vec{v}}{|\\vec{u}||\\vec{v}|}$. Эерэг бол хурц, тэг бол тэгш, сөрөг бол мохоо өнцөг ($180^\\circ$-аас бусад үед).", "$\\cos\\theta = \\frac{\\vec{u} \\cdot \\vec{v}}{|\\vec{u}||\\vec{v}|}$. Positive means acute, zero means right, negative means obtuse (unless the angle is $180^\\circ$)."))
KIND = {"acute": ("хурц", "acute"), "right": ("тэгш", "right"), "obtuse": ("мохоо", "obtuse")}


@C.kind("explain", 1, [("AB", "BC", "B", 7, "obtuse"), ("BC", "CA", "C", -3, "acute"), ("CA", "AB", "A", 12, "obtuse")])
def _(p, q, V0, d, k):
    th = 1 if d < 0 else -1  # the sign of the dot product of the two sides that leave the vertex
    assert (th > 0) == (k == "acute")
    rev = p[::-1]
    ex_ = {"obtuse": ((0, 0), (4, 0), (5, 2)), "acute": ((0, 0), (4, 0), (3, 2))}[k]
    x, y, z = ex_
    assert (dot(sub(x, y), sub(y, z)) > 0) == (d > 0)
    return P(f"$ABC$ гурвалжинд ${ov(p)} \\cdot {ov(q)} = {d}$. ${V0}$ өнцөг хурц уу, тэгш үү, мохоо юу? Нэг үгээр бичээрэй.", f"In triangle $ABC$, ${ov(p)} \\cdot {ov(q)} = {d}$. Is the angle ${V0}$ acute, right or obtuse? Write one word.", KIND[k],
             [(KIND[o], "sign", (f"${ov(p)}$ нь ${V0}$ оройд төгсөж байна, харин ${ov(q)}$ тэндээс эхэлж байна. Энэ хоёрын хоорондох өнцөг гурвалжны ${V0}$ өнцөг биш.", f"${ov(p)}$ ends at ${V0}$ while ${ov(q)}$ starts there. The angle between these two is not the angle ${V0}$ of the triangle.")) for o in KIND if o != k] + [(("тодорхойлох боломжгүй", "it cannot be decided"), "sign", (f"Боломжтой. ${ov(p)} = -{ov(rev)}$ гэдгийг хэрэглээрэй.", f"It can. Use ${ov(p)} = -{ov(rev)}$."))],
             (f"${V0}$ өнцгийг ${ov(rev)}$ ба ${ov(q)}$ үүсгэнэ. ${ov(rev)} \\cdot {ov(q)} = -{ov(p)} \\cdot {ov(q)} = {-d}$. Энэ нь {'эерэг' if -d > 0 else 'сөрөг'} тул өнцөг {KIND[k][0]}.", f"The angle ${V0}$ is formed by ${ov(rev)}$ and ${ov(q)}$. ${ov(rev)} \\cdot {ov(q)} = -{ov(p)} \\cdot {ov(q)} = {-d}$. This is {'positive' if -d > 0 else 'negative'}, so the angle is {KIND[k][1]}."),
             (f"Хоёр векторыг ${V0}$ оройгоос эхлүүлж бичээрэй.", f"Write both vectors so that they start at ${V0}$."), [f"-({d}) {'>' if k == 'acute' else '<'} 0", f"({cs(sub(x, y), sub(y, z))})*({d}) > 0"])


@C.kind("reverse", 1, [(Q(2, 7), -3, 5), (Q(-1, 4), -2, -1), (Q(3, 5), 4, Q(-1, 2))])
def _(c, p, q):
    s = 1 if p*q > 0 else -1
    t = lambda k, x: ("-" if k < 0 else "") + ("" if abs(k) == 1 else rat(abs(k))) + x
    r = s*c
    uu, vv = (1, 0), (c, sp.sqrt(1 - c*c))
    chk = dot([p*x for x in uu], [q*x for x in vv]) / (abs(p)*abs(q))
    assert sp.simplify(chk - r) == 0
    return P(f"${u}$ ба ${v}$ векторын хоорондох өнцгийн косинус ${rat(c)}$. ${t(p, u)}$ ба ${t(q, v)}$ векторын хоорондох өнцгийн косинусыг олоорой.", f"The cosine of the angle between ${u}$ and ${v}$ is ${rat(c)}$. Find the cosine of the angle between ${t(p, u)}$ and ${t(q, v)}$.", n(r),
             [(n(-r), "sign", ("Нэг векторын чиглэл эсрэг болоход өнцгийн косинусын тэмдэг солигдоно. Хоёулаа эсрэг болбол солигдохгүй.", "Reversing one vector changes the sign of the cosine. Reversing both does not.")), (n(p*q*c), "arith", ("Үржүүлсэн тоонууд уртад ч орох тул косинусаас хураагдана.", "The factors also enter the lengths, so they cancel in the cosine.")), (n(abs(p*q)*c if abs(p*q)*c not in (r, -r, p*q*c) else c/2), "arith", ("Урт нь өөрчлөгдсөн ч өнцгийн хэмжээ уртаас хамаарахгүй.", "The lengths change, but the size of the angle does not depend on them.")), (n(1 - abs(c)), "arith")],
             (f"Урт нь өөрчлөгдөх нь өнцөгт нөлөөлөхгүй. " + (f"Хоёр вектор хоёулаа эсрэг эргэсэн тул өнцөг өөрчлөгдөхгүй, косинус нь ${rat(r)}$ хэвээр." if s == 1 else f"Яг нэг вектор эсрэг эргэсэн тул өнцөг $180^\\circ - \\theta$, косинус нь ${rat(r)}$."), f"The change of length does not affect the angle. " + (f"Both vectors are reversed, so the angle stays the same and its cosine is still ${rat(r)}$." if s == 1 else f"Exactly one vector is reversed, so the angle becomes $180^\\circ - \\theta$ and its cosine is ${rat(r)}$.")),
             ("Тоогоор үржүүлэхэд векторын урт ба чиглэл яаж өөрчлөгдөх вэ?", "What happens to the length and to the direction when a vector is multiplied by a number?"), [f"Eq(({S(p)})*({S(q)})*({S(c)})/(Abs({S(p)})*Abs({S(q)})), {S(r)})"])


@C.kind("multi-step", 2, [((5, 2), 1, 1, 45), ((3, 4), 1, sp.sqrt(3), 60), ((2, 7), sp.sqrt(3), 1, 30)])
def _(a, p, q, r):
    b = (-a[1], a[0])
    s = [p*x + q*y for x, y in zip(a, b)]
    m = sp.sqrt(dot(a, a))
    assert sp.simplify(dot(a, s) / (m*sp.sqrt(sp.expand(dot(s, s)))) - sp.cos(sp.rad(r))) == 0
    t = f"{'' if p == 1 else '\\sqrt{3}'}{u} + {'' if q == 1 else '\\sqrt{3}'}{v}"
    return P(f"${u} = {vc(*a)}$ векторыг цагийн зүүний эсрэг $90^\\circ$ эргүүлэхэд ${v} = {vc(*b)}$ гарчээ. ${u}$ ба ${t}$ векторын хоорондох өнцгийг градусаар олоорой.", f"Turning ${u} = {vc(*a)}$ by $90^\\circ$ anticlockwise gives ${v} = {vc(*b)}$. Find in degrees the angle between ${u}$ and ${t}$.", f"${r}^\\circ$",
             [(f"${x}^\\circ$", "arith", ("Нэг квадрат эсвэл тэгш өнцөгт зурж шалгаарай: талууд нь нэмж байгаа хоёр вектор.", "Draw the square or rectangle whose sides are the two vectors that are added.")) for x in (30, 45, 60, 90) if x != r],
             (f"${u} \\perp {v}$, $|{u}| = |{v}|$. Нэмж байгаа хоёр вектор тэгш өнцөгтийн талууд, нийлбэр нь диагональ болно. Зэргэлдээ тал ба диагоналийн харьцаанаас $\\cos\\theta = {ex(sp.cos(sp.rad(r)))}$ тул $\\theta = {r}^\\circ$.", f"${u} \\perp {v}$ and $|{u}| = |{v}|$. The two vectors added are the sides of a rectangle and the sum is its diagonal. The ratio of the side to the diagonal gives $\\cos\\theta = {ex(sp.cos(sp.rad(r)))}$, so $\\theta = {r}^\\circ$."),
             ("Хоёр вектор ижил урттай, перпендикуляр. Координат нь хэрэггүй.", "The two vectors are equally long and perpendicular. Their components are not needed."), [f"Eq(atan({q}/({p}))*180/pi, {r})"])


@C.kind("open", 3, [(3, -12), (-2, 8), (5, -5)])
def _(a, b):
    m = -a*b
    g = [k for k in range(-30, 31) if k*k + a*b < 0 and k != 0]
    r = len(g)
    top = max(g)
    return P(f"Хэдэн бүхэл $k$ тооны хувьд $(k,\\ {a})$ ба $(k,\\ {b})$ векторын хоорондох өнцөг мохоо байх вэ? Мохоо өнцөг $90^\\circ$-аас их, $180^\\circ$-аас бага.", f"For how many whole numbers $k$ (positive, negative or zero) is the angle between $(k,\\ {a})$ and $(k,\\ {b})$ obtuse? An obtuse angle is greater than $90^\\circ$ and less than $180^\\circ$.", n(r),
             [(n(r + 1), "count", ("$k = 0$ үед хоёр вектор яг эсрэг чиглэлтэй, өнцөг $180^\\circ$. Энэ мохоо өнцөг биш.", "For $k = 0$ the vectors point in opposite directions and the angle is $180^\\circ$, which is not obtuse.")), (n(top), "missing", ("Сөрөг утгуудыг тоолоогүй байна.", "The negative values were not counted.")), (n(r + 3), "count", (f"$k = {-top-1}$ ба $k = {top+1}$ үед өнцөг яг тэгш болно.", f"For $k = {-top-1}$ and $k = {top+1}$ the angle is exactly a right angle."))],
             (f"$k^2 - {m} < 0$ тул $-{top+1} < k < {top+1}$, ийм бүхэл тоо ${2*top+1}$. $k = 0$ үед өнцөг $180^\\circ$ тул хасна. Үлдэх нь ${r}$.", f"$k^2 - {m} < 0$ gives $-{top+1} < k < {top+1}$, which holds for ${2*top+1}$ whole numbers. For $k = 0$ the angle is $180^\\circ$, so it is taken out. That leaves ${r}$."),
             ("Скаляр үржвэр сөрөг байх $k$-г олоод дараа нь эсрэг чиглэлтэй болох тохиолдлыг шалгаарай.", "Find where the dot product is negative, then check for vectors in opposite directions."), [f"Eq(2*(ceiling(sqrt({m})) - 1), {r})"])


@C.kind("multi-step", 3, [(Q(7, 25), Q(4, 5)), (Q(-7, 25), Q(3, 5)), (Q(1, 8), Q(3, 4))])
def _(c, r):
    assert sp.sqrt((1 + c)/2) == r
    U1, V1 = (1, 0), (c, sp.sqrt(1 - c*c))
    s = (1 + c, V1[1])
    assert sp.simplify(s[0]/sp.sqrt(sp.expand(dot(s, s))) - r) == 0
    return P(f"$|{u}| = |{v}|$ бөгөөд ${u}$ ба ${v}$ векторын хоорондох өнцгийн косинус ${rat(c)}$. ${u}$ ба ${u} + {v}$ векторын хоорондох өнцгийн косинусыг олоорой.", f"$|{u}| = |{v}|$ and the cosine of the angle between ${u}$ and ${v}$ is ${rat(c)}$. Find the cosine of the angle between ${u}$ and ${u} + {v}$.", n(r),
             [(n(c/2), "arith", ("Өнцөг хоёр дахин багасахад косинус нь хоёр дахин багасдаггүй.", "Halving an angle does not halve its cosine.")), (n(1 + c), "arith", (f"Энэ бол ${u} \\cdot ({u} + {v})$-ийн утга ($|{u}| = 1$ үед). $|{u} + {v}|$-д хуваах үлджээ.", f"That is ${u} \\cdot ({u} + {v})$ when $|{u}| = 1$. It still has to be divided by $|{u} + {v}|$.")), (n(sp.sqrt(1 - r*r)), "arith", ("Энэ бол тэр өнцгийн синус.", "That is the sine of this angle.")), (n(r*r), "arith", ("Язгуур гаргах үлджээ.", "The square root still has to be taken."))],
             (f"$|{u}| = |{v}| = 1$ гэж авч болно. ${u} \\cdot ({u} + {v}) = {rat(1+c)}$, $|{u} + {v}|^2 = 2 + 2 \\cdot {par(c) if c > 0 else f'\\left({rat(c)}\\right)'} = {rat(2+2*c)}$. Косинус нь ${rat(1+c)} : {ex(sp.sqrt(2+2*c))} = {rat(r)}$.", f"We may take $|{u}| = |{v}| = 1$. ${u} \\cdot ({u} + {v}) = {rat(1+c)}$ and $|{u} + {v}|^2 = 2 + 2 \\cdot {par(c) if c > 0 else f'\\left({rat(c)}\\right)'} = {rat(2+2*c)}$. The cosine is ${rat(1+c)} : {ex(sp.sqrt(2+2*c))} = {rat(r)}$."),
             (f"Хоёр векторын уртыг $1$ гэж аваад ${u} \\cdot ({u} + {v})$ ба $|{u} + {v}|$-ийг тусад нь олоорой.", f"Take both lengths as $1$ and find ${u} \\cdot ({u} + {v})$ and $|{u} + {v}|$ separately."), [f"Eq((1+{S(c)})/sqrt(2+2*{S(c)}), {S(r)})"])


@C.kind("figure", 3, [((-4, -3), (2, 1), 45, {"A": (-2, 4), "B": (3, 5), "C": (5, -1), "D": (-2, -5), "E": (1, -3)}, 3), ((0, -5), (-1, 3), 45, {"A": (5, 1), "B": (-3, 5), "C": (-5, -4), "D": (-4, 0), "E": (5, -4)}, 2), ((4, 0), (-3, 0), 60, {"A": (-5, 2), "B": (2, 5), "C": (-1, -5), "D": (-4, -3), "E": (-2, 5)}, 4)])
def _(k, d, f, L, _r):
    lim = math.cos(math.radians(f))
    cv = {x: float(dot(d, sub(k, p)) / sp.sqrt(dot(d, d)*dot(sub(k, p), sub(k, p)))) for x, p in L.items()}
    assert all(abs(c - lim) > .02 for c in cv.values())
    ok = [x for x in L if cv[x] > lim]
    r = len(ok)
    assert r == _r, ok
    lst = ", ".join(f"${x}$" for x in ok)
    row = ", ".join(f"${x}$: ${cv[x]:.2f}$" for x in L)
    hc = "\\frac{\\sqrt{2}}{2} \\approx 0.71" if f == 45 else "\\frac{1}{2}"
    half = sum(1 for x in L if cv[x] > 0)
    return P(f"Зурагт $K$ цэгт байрлуулсан камер сумны чиглэлд харж байна. Камер энэ чиглэлээс хоёр тийш ${f}^\\circ$ хүртэл өнцгөөр хазайсан цэгийг харна. $A$, $B$, $C$, $D$, $E$ цэгийн хэд нь харагдах вэ?", f"In the figure a camera at $K$ points in the direction of the arrow. It sees every point whose direction is at most ${f}^\\circ$ away from the arrow on either side. How many of the points $A$, $B$, $C$, $D$, $E$ does it see?", n(r),
             [(n(half), "count", ("Скаляр үржвэр нь эерэг бүх цэгийг тоолжээ. Энэ нь $90^\\circ$ хүртэлх өнцөг.", "This counts every point with a positive dot product. That allows angles up to $90^\\circ$."))] + [(n(j), "count", (f"Цэг бүрд косинусыг $\\cos {f}^\\circ$-тай жишээрэй.", f"Compare the cosine for each point with $\\cos {f}^\\circ$.")) for j in range(1, 6) if j not in (r, half)],
             (f"$K$-ээс цэг бүр рүү татсан вектор ба сумны хоорондох өнцгийн косинус (ойролцоогоор): {row}. Харагдахын тулд $\\cos {f}^\\circ = {hc}$-ээс багагүй байх ёстой: {lst}.", f"The cosines of the angles between the arrow and the vectors from $K$ (rounded): {row}. To be seen a point needs at least $\\cos {f}^\\circ = {hc}$: {lst}."),
             (f"$K$-ээс цэг рүү татсан вектор ба сум ${f}^\\circ$-аас ихгүй өнцөг үүсгэх нөхцөлийг косинусаар бичээрэй.", f"Use the cosine to say when the vector from $K$ to a point makes at most ${f}^\\circ$ with the arrow."),
             [f"({cs(d, sub(k, L[x]))}) {'>' if x in ok else '<'} cos({f}*pi/180)*sqrt({dot(d, d)}*{dot(sub(k, L[x]), sub(k, L[x]))})" for x in L],
             fig=vectors((-6, 6), (-6, 6), [(k, (k[0]+d[0], k[1]+d[1]))], points=[(*k, "K"), *((*p, x) for x, p in L.items())]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Перпендикуляр байх нөхцөл", "The perpendicular condition"),
         ("Тэг биш хоёр вектор перпендикуляр байх нь скаляр үржвэр нь тэг байхтай ижил утгатай.", "Two nonzero vectors are perpendicular exactly when their dot product is zero."),
         ("Перпендикуляр байх нөхцөлийг тэгшитгэл болгож, цэг, координат, тэгш өнцгийг олох.", "Turn a right angle into an equation and find points, components and right angles."),
         ("$x_1x_2 + y_1y_2 = 0$ бол перпендикуляр, $x_1y_2 = x_2y_1$ бол параллель.", "$x_1x_2 + y_1y_2 = 0$ means perpendicular, $x_1y_2 = x_2y_1$ means parallel."))


@D.kind("multi-step", 1, [(("a", 4), (2, -3), ("b", -6)), ((5, "a"), (4, 2), ("b", 4)), (("a", -3), (-2, -4), (-8, "b"))])
def _(p, q, s):
    i = p.index("a")
    j = 1 - i
    a = Q(-p[j]*q[j], q[i])
    pp = tuple(a if x == "a" else x for x in p)
    m = s.index("b")
    b = Q(pp[m]*s[1-m], pp[1-m])
    ss = tuple(b if x == "b" else x for x in s)
    assert dot(pp, q) == 0 and pp[0]*ss[1] == pp[1]*ss[0]
    a2 = Q(p[j]*q[i], q[j])  # parallel to q instead
    pa = tuple(a2 if x == "a" else x for x in p)
    b2 = Q(-pp[1-m]*s[1-m], pp[m])
    eq0 = " + ".join(f"{par(y) if i_ else y} \\cdot {x if x == 'a' else par(x)}" for i_, (x, y) in enumerate(zip(p, q)))
    return P(f"${vc(*p)}$ вектор ${vc(*q)}$ вектортой перпендикуляр, ${vc(*s)}$ вектортой параллель. $(a,\\ b)$ хосыг олоорой.", f"The vector ${vc(*p)}$ is perpendicular to ${vc(*q)}$ and parallel to ${vc(*s)}$. Find the pair $(a,\\ b)$.", V(a, b),
             [(V(a, b2), "not-perp", ("$b$-г олохдоо параллелийн оронд перпендикуляр байх нөхцөл хэрэглэжээ.", "The perpendicular condition was used for $b$ instead of the parallel one.")), (V(-a, -b), "sign", ("Тэг болох тэгшитгэлд нэг гишүүнийг шилжүүлэхдээ тэмдгийг нь сольсонгүй.", "A term was moved in the equation without changing its sign.")), (V(a2, Q(pa[m]*s[1-m], pa[1-m])), "not-perp", ("$a$-г олохдоо перпендикулярын оронд параллель байх нөхцөл хэрэглэжээ.", "The parallel condition was used for $a$ instead of the perpendicular one.")), (V(b, a), "arith", ("Хосын дараалал солигджээ.", "The order of the pair is swapped."))],
             (f"${eq0} = 0$, $a = {rat(a)}$. Дараа нь ${vc(*pp)}$ ба ${vc(*s)}$ параллель тул $b = {rat(b)}$.", f"${eq0} = 0$, so $a = {rat(a)}$. Then ${vc(*pp)}$ and ${vc(*s)}$ are parallel, so $b = {rat(b)}$."),
             ("Эхлээд скаляр үржвэрийг тэг гэж бичээд $a$-г олоорой.", "First set the dot product equal to zero and find $a$."), [f"Eq({cs(pp, q)}, 0)", f"Eq(({S(pp[0])})*({S(ss[1])}), ({S(pp[1])})*({S(ss[0])}))"])


@D.kind("figure", 2, [((-3, 2), (4, 6)), ((-5, 3), (3, 4)), ((-5, 2), (3, 8))])
def _(a, b):
    x = sp.Symbol("x")
    e = sp.expand((a[0]-x)*(b[0]-x) + a[1]*b[1])
    r = sorted(sp.solve(e, x))
    one = len(r) == 1
    m = Q(a[0]+b[0], 2)
    co = lambda L: "$" + ",\\ ".join(f"x = {ex(t)}" for t in L) + "$"
    eq = sp.latex(e)
    pool = [(co([a[0], b[0]]), "arith", ("Эдгээр нь $A$ ба $B$-ээс тэнхлэгт буулгасан перпендикулярын суурь.", "Those are the feet of the perpendiculars from $A$ and $B$ to the axis.")), (co([-t for t in r]) if not one or r[0] else co([1]), "sign", ("Тэгшитгэлийн шийдийн тэмдгийг буруу авчээ.", "The signs of the solutions are wrong.")), (co([m + 1] if one else [m]), "not-perp"), (co(r[:1]) if not one else co([r[0], r[0] + 2]), "missing" if not one else "not-perp")]
    return P(f"Зурагт $A$, $B$ цэгийг үзүүлжээ. $P$ цэг $x$ тэнхлэг дээр оршиж, $\\angle APB = 90^\\circ$ байна. $P$ цэгийн $x$ координатын бүх боломжит утгыг олоорой.", f"The figure shows the points $A$ and $B$. The point $P$ lies on the $x$-axis and $\\angle APB = 90^\\circ$. Find all possible values of the $x$-coordinate of $P$.", co(r), pool,
             (f"$P(x,\\ 0)$ гэвэл ${ov('PA')} \\cdot {ov('PB')} = ({a[0]} - x)({b[0]} - x) + {a[1]} \\cdot {b[1]} = 0$. Эндээс ${eq} = 0$, {co(r)}.", f"With $P(x,\\ 0)$ we have ${ov('PA')} \\cdot {ov('PB')} = ({a[0]} - x)({b[0]} - x) + {a[1]} \\cdot {b[1]} = 0$. This gives ${eq} = 0$, so {co(r)}."),
             (f"$P(x,\\ 0)$ гэж тэмдэглээд ${ov('PA')}$ ба ${ov('PB')}$-г бичээрэй.", f"Call the point $P(x,\\ 0)$ and write ${ov('PA')}$ and ${ov('PB')}$."), [f"Eq(({a[0]}-({t}))*({b[0]}-({t})) + {a[1]}*{b[1]}, 0)" for t in r] + [f"Eq(discriminant(({a[0]}-x)*({b[0]}-x) + {a[1]*b[1]}, x), {sp.discriminant(e, x)})"],
             fig=plane(x=(-6, 6), y=(-2, 10), points=[(*a, "A"), (*b, "B")]))


@D.kind("figure", 2, [((-4, 1), (0, -4), (4, 3), (-2, 4), "v"), ((-3, -4), (4, -2), (3, 5), (-5, 4), "h"), ((-5, 2), (-2, -4), (4, -1), (1, 5), "v")])
def _(a, b, c, d, k):
    ac, bd = sub(a, c), sub(b, d)
    assert dot(ac, bd) == 0
    ln = dict(verticals=[dict(x=d[0], dashed=True)]) if k == "v" else dict(lines=[(0, d[1], None, True)])
    i = 1 if k == "v" else 0
    # the point that would make BD parallel to AC, and two slips
    t = lambda z: (d[0], z) if k == "v" else (z, d[1])
    par_ = t(b[i] + Q(bd[1-i]*ac[i], ac[1-i]))
    sgn = t(2*b[i] - d[i])
    D0 = vc(*(("t" if j == i else d[j]) for j in (0, 1)))
    diff = [bd[j] if j != i else f"t {'-' if b[i] >= 0 else '+'} {abs(b[i])}" if b[i] else "t" for j in (0, 1)]
    return P("$ABCD$ дөрвөн өнцөгтийн диагоналиуд перпендикуляр. $D$ орой зургийн тасархай шулуун дээр оршино. $D$ цэгийн координатыг олоорой.", "The diagonals of the quadrilateral $ABCD$ are perpendicular. The vertex $D$ lies on the dashed line in the figure. Find the coordinates of $D$.", V(*d),
             [(V(*par_), "not-perp", (f"Энэ цэгт ${ov('BD')}$ нь ${ov('AC')}$-тэй перпендикуляр биш, параллель болно.", f"With this point ${ov('BD')}$ is parallel to ${ov('AC')}$, not perpendicular.")), (V(*sgn), "sign", ("Тэгшитгэлийг бодохдоо тэмдэг алджээ. Скаляр үржвэрт орлуулж шалгаарай.", "A sign was lost in the equation. Put the point into the dot product.")), (V(*t(d[i] + 1)), "not-perp"), (V(*bd), "arith", (f"Энэ бол ${ov('BD')}$ векторын координат.", f"Those are the components of ${ov('BD')}$."))],
             (f"${ov('AC')} = {vc(*ac)}$, $D{D0}$ гэвэл ${ov('BD')} = {vc(*diff)}$. ${ov('AC')} \\cdot {ov('BD')} = 0$ тул $t = {d[i]}$, $D{vc(*d)}$.", f"${ov('AC')} = {vc(*ac)}$. With $D{D0}$, ${ov('BD')} = {vc(*diff)}$. Since ${ov('AC')} \\cdot {ov('BD')} = 0$, $t = {d[i]}$ and $D{vc(*d)}$."),
             ("Тасархай шулуун $D$ цэгийн нэг координатыг өгнө. Нөгөөг нь $t$ гэж тэмдэглээрэй.", "The dashed line gives one coordinate of $D$. Call the other one $t$."), [f"Eq({cs(ac, bd)}, 0)"],
             fig=plane(x=(-6, 6), y=(-6, 6), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b, c]], **ln))


@D.kind("explain", 2, [("OAP", "A", "OA", "OP", "OA"), ("ABC", "C", "AB", "AC", "AC"), ("KLM", "K", "LK", "LM", "LK")])
def _(T, r, p, q, s):
    # p·q = |s|²; s is p or q; the right angle is at the end of s
    o = q if s == p else p
    assert s[1] == r
    z = {s[0]: (0, 0), s[1]: (3, 1), o[1]: (3 - 2, 1 + 6)}
    ve = lambda t: sub(z[t[0]], z[t[1]])
    assert dot(ve(p), ve(q)) == dot(ve(s), ve(s)) and dot(sub(z[r], z[s[0]]), sub(z[r], z[o[1]])) == 0
    d3 = s[1] + o[1]
    return P(f"${T}$ гурвалжинд ${ov(p)} \\cdot {ov(q)} = |{ov(s)}|^2$. Энэ гурвалжны тэгш өнцгийн оройг нэрлээрэй.", f"In triangle ${T}$, ${ov(p)} \\cdot {ov(q)} = |{ov(s)}|^2$. Name the vertex of its right angle.", f"${r}$",
             [(f"${x}$", "not-perp", (f"${x}$ оройд тэгш өнцөгтэй бол ${ov(p)} \\cdot {ov(q)}$ өөр утгатай гарна.", f"With the right angle at ${x}$ the product ${ov(p)} \\cdot {ov(q)}$ would have another value.")) for x in T if x != r] + [(("тэгш өнцөггүй", "it has no right angle"), "not-perp", ("Тэгш өнцөг заавал бий. Бүгдийг нэг талд гаргаад үржигдэхүүн болгон бичээрэй.", "It must have one. Move everything to one side and write it as a product."))],
             (f"$|{ov(s)}|^2 = {ov(s)} \\cdot {ov(s)}$ тул ${ov(s)} \\cdot ({ov(o)} - {ov(s)}) = 0$, өөрөөр хэлбэл ${ov(s)} \\cdot {ov(d3)} = 0$. Тэгш өнцөг ${r}$ оройд байна.", f"$|{ov(s)}|^2 = {ov(s)} \\cdot {ov(s)}$, so ${ov(s)} \\cdot ({ov(o)} - {ov(s)}) = 0$. This means ${ov(s)} \\cdot {ov(d3)} = 0$. The right angle is at ${r}$."),
             (f"$|{ov(s)}|^2$-ыг ${ov(s)} \\cdot {ov(s)}$ гэж бичээд ${ov(s)}$-г хаалтын гадна гаргаарай.", f"Write $|{ov(s)}|^2$ as ${ov(s)} \\cdot {ov(s)}$ and take ${ov(s)}$ out of the bracket."),
             [f"Eq({cs(ve(p), ve(q))}, {cs(ve(s), ve(s))})", f"Eq({cs(ve(s), ve(d3))}, 0)"])


@D.kind("figure", 3, [(5, 2, (0, 1, 4, 5)), (10, 3, (0, 1, 9, 10)), (6, 3, (0, 3, 6))])
def _(b, h, r):
    x = sp.Symbol("x")
    assert sorted({0, b, *sp.solve(x*(x-b) + h*h, x)}) == list(r)
    co = lambda L: "$k = " + ",\\ ".join(map(str, L)) + "$"
    mid = [t for t in r if t not in (0, b)]
    return P(f"$A(0,\\ 0)$, $B({b},\\ 0)$, $C(k,\\ {h})$ цэгүүд тэгш өнцөгт гурвалжны орой болох $k$-гийн бүх утгыг олоорой. $C$ нь зургийн тасархай шулуун дээр оршино.", f"Find all values of $k$ for which $A(0,\\ 0)$, $B({b},\\ 0)$ and $C(k,\\ {h})$ are the vertices of a right triangle. $C$ lies on the dashed line in the figure.", co(r),
             [(co((0, b)), "missing", ("Тэгш өнцөг $C$ оройд байх тохиолдлыг орхижээ.", "The case with the right angle at $C$ is missing.")), (co(mid), "missing", ("Тэгш өнцөг $A$ эсвэл $B$ оройд байх тохиолдлыг орхижээ.", "The cases with the right angle at $A$ or at $B$ are missing.")), (co(r[:-1]), "missing", ("Тэгш өнцөг $B$ оройд байх тохиолдлыг орхижээ.", "The case with the right angle at $B$ is missing.")), (co(r[1:]), "missing", ("Тэгш өнцөг $A$ оройд байх тохиолдлыг орхижээ.", "The case with the right angle at $A$ is missing."))],
             (f"$A$ оройд: ${b}k = 0$, $k = 0$. $B$ оройд: $k = {b}$. $C$ оройд: $k(k - {b}) + {h*h} = 0$, " + (f"$k = {mid[0]}$ эсвэл $k = {mid[1]}$." if len(mid) == 2 else f"$k = {mid[0]}$."), f"At $A$: ${b}k = 0$, so $k = 0$. At $B$: $k = {b}$. At $C$: $k(k - {b}) + {h*h} = 0$, so " + (f"$k = {mid[0]}$ or $k = {mid[1]}$." if len(mid) == 2 else f"$k = {mid[0]}$.")),
             ("Тэгш өнцөг аль оройд ч байж болно. Гурван тохиолдлыг тус тусад нь бодоорой.", "The right angle can be at any of the vertices. Work through three cases."), [f"Eq({t}*({t}-{b})*({t}*({t}-{b})+{h*h}), 0)" for t in r],
             fig=plane(x=(-2, 12), y=(-4, 8), xStep=2, yStep=2, lines=[(0, h, None, True)], points=[(0, 0, "A"), (b, 0, "B")]))


@D.kind("figure", 2, [({"A": (4, 2), "B": (-2, 4), "C": (-3, -1), "D": (1, -3), "E": (5, -1)}, 2), ({"A": (2, 5), "B": (5, -2), "C": (-5, 2), "D": (-3, -4), "E": (4, -3)}, 3), ({"A": (3, 3), "B": (-4, 4), "C": (4, -4), "D": (-2, -2), "E": (-1, 5)}, 4)])
def _(L, r):
    g = [x + y for x, y in itertools.combinations(L, 2) if dot(L[x], L[y]) == 0]
    assert len(g) == r
    lst = lambda e: ", ".join(f"${ov('O' + p[0])}$ {e} ${ov('O' + p[1])}$" for p in g)
    return P(f"Зурагт $O$ цэгээс гарсан таван вектор бий. Тэдний хэдэн хос нь хоорондоо перпендикуляр вэ?", f"The figure shows five vectors that start at $O$. How many pairs of them are perpendicular?", n(r),
             [(n(r - 1), "count", ("Нэг хосыг орхижээ. Хос бүрийн скаляр үржвэрийг шалгаарай.", "One pair is missing. Test the dot product of each pair.")), (n(r + 1), "count", ("Нэг илүү хос тоолжээ. Нүдэнд тэгш мэт харагдсан өнцгийг скаляр үржвэрээр шалгаарай.", "One pair too many. Test angles that only look right with the dot product.")), (n(r + 2), "count", ("Хоёр илүү хос тоолжээ. Хос бүрийн скаляр үржвэрийг бодоорой.", "Two pairs too many. Work out the dot product of each pair."))],
             (f"Координатыг нь зургаас уншиж хос бүрийг шалгахад скаляр үржвэр нь тэг байх нь: {lst('ба')}.", f"Read the components and test every pair. The dot product is zero for {lst('and')}."),
             ("$(a,\\ b)$ вектортой перпендикуляр векторууд $(-b,\\ a)$-тай параллель байна.", "Vectors perpendicular to $(a,\\ b)$ are parallel to $(-b,\\ a)$."), [f"Eq({cs(L[x], L[y])}, 0)" if x + y in g else f"Ne({cs(L[x], L[y])}, 0)" for x, y in itertools.combinations(L, 2)],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), p) for p in L.values()], points=[(*p, x) for x, p in L.items()]))


@D.kind("reverse", 2, [((3, -2), (1, 1), 10), ((1, 4), (2, 3), -15), ((-5, 3), (4, -2), 4)])
def _(p, q, d):
    s = (-p[1], p[0])
    if sum(1 for x in s if x < 0) == 2 or (s[0] < 0 < s[1]):
        s = (-s[0], -s[1])
    c = dot(s, q)
    t = Q(d, c)
    r = (t*s[0], t*s[1])
    assert dot(r, p) == 0 and dot(r, q) == d and t.q == 1
    bad = lambda z: dot(z, p) != 0
    return P(f"${w}$ вектор ${vc(*p)}$ вектортой перпендикуляр бөгөөд ${w} \\cdot {vc(*q)} = {d}$. ${w}$ векторыг олоорой.", f"The vector ${w}$ is perpendicular to ${vc(*p)}$, and ${w} \\cdot {vc(*q)} = {d}$. Find ${w}$.", V(*r),
             [(V(*s), "arith", (f"Перпендикуляр чиглэл зөв, харин ${vc(*q)}$ вектортой скаляр үржвэр нь ${rat(c)}$ гарна.", f"The direction is right, but the dot product with ${vc(*q)}$ is ${rat(c)}$.")), (V(-r[0], -r[1]), "sign", (f"Чиглэл нь эсрэг: ${vc(*q)}$ вектортой скаляр үржвэр нь ${-d}$ гарна.", f"The direction is opposite: the dot product with ${vc(*q)}$ is ${-d}$.")), (V(r[0], -r[1]), "not-perp", (f"Энэ вектор ${vc(*p)}$ вектортой перпендикуляр биш.", f"This vector is not perpendicular to ${vc(*p)}$."))],
             (f"${vc(*p)}$ вектортой перпендикуляр векторууд $t{vc(*s)}$ хэлбэртэй. $t{vc(*s)} \\cdot {vc(*q)} = {'' if c == 1 else ex(c)}t = {d}$, $t = {t}$. ${w} = {vc(*r)}$.", f"The vectors perpendicular to ${vc(*p)}$ are $t{vc(*s)}$. $t{vc(*s)} \\cdot {vc(*q)} = {'' if c == 1 else ex(c)}t = {d}$, so $t = {t}$ and ${w} = {vc(*r)}$."),
             (f"${vc(*p)}$ вектортой перпендикуляр нэг векторыг олоод $t$ тоогоор үржүүлээрэй.", f"Find one vector perpendicular to ${vc(*p)}$ and multiply it by a number $t$."), [f"Eq({cs(r, p)}, 0)", f"Eq({cs(r, q)}, {d})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Скаляр үржвэрийн алгебр", "The algebra of the dot product"),
          ("Скаляр үржвэрийг ердийн үржвэр шиг задална, $\\vec{v} \\cdot \\vec{v} = |\\vec{v}|^2$.", "Dot products expand like ordinary products, and $\\vec{v} \\cdot \\vec{v} = |\\vec{v}|^2$."),
          ("Координатгүйгээр урт, скаляр үржвэр, перпендикуляр байх нөхцөлийг холбох.", "Link lengths, dot products and right angles without any components."),
          ("$|\\vec{u} \\pm \\vec{v}|^2 = |\\vec{u}|^2 \\pm 2\\vec{u} \\cdot \\vec{v} + |\\vec{v}|^2$. Урт асуусан бол эхлээд уртын квадратыг олно.", "$|\\vec{u} \\pm \\vec{v}|^2 = |\\vec{u}|^2 \\pm 2\\vec{u} \\cdot \\vec{v} + |\\vec{v}|^2$. When a length is wanted, find its square first."))


@E_.kind("figure", 2, [(10, 6, 16), (6, 14, -40), (9, 5, 14)])
def _(p, q, r):
    assert Q(p*p - q*q, 4) == r
    f = 65
    x, y = pol(p/2, 25), pol(q/2, 25 + (f if p > q else 60))
    pts = {"A": (-x[0], -x[1]), "C": x, "D": y, "B": (-y[0], -y[1])}
    ab, ad = [pts["B"][i]-pts["A"][i] for i in (0, 1)], [pts["D"][i]-pts["A"][i] for i in (0, 1)]
    assert same(ab[0]*ad[0] + ab[1]*ad[1], r)
    AB, AD = ov("AB"), ov("AD")
    return P(f"$ABCD$ параллелограммын диагоналиуд $AC = {p}$, $BD = {q}$. ${AB} \\cdot {AD}$ скаляр үржвэрийг олоорой.", f"The diagonals of the parallelogram $ABCD$ are $AC = {p}$ and $BD = {q}$. Find the dot product ${AB} \\cdot {AD}$.", n(r),
             [(n(Q(p*p-q*q, 2)), "arith", (f"$AC^2 - BD^2 = 4{AB} \\cdot {AD}$ тул $4$-т хуваана, $2$-т биш.", f"$AC^2 - BD^2 = 4{AB} \\cdot {AD}$, so divide by $4$, not by $2$.")), (n(p*p-q*q), "arith", (f"Энэ бол $4{AB} \\cdot {AD}$. $4$-т хуваах үлджээ.", f"That is $4{AB} \\cdot {AD}$. It still has to be divided by $4$.")), (n(-r), "sign", ("Диагоналиудыг эсрэг дарааллаар хасжээ.", "The diagonals were subtracted in the wrong order.")), (n(p*q), "arith", ("Диагоналиудыг үржүүлжээ. Асуусан векторууд нь талууд.", "The diagonals were multiplied. The vectors asked about are the sides."))],
             (f"${ov('AC')} = {AB} + {AD}$, ${ov('BD')} = {AD} - {AB}$. Квадратуудыг хасвал ${p*p} - {q*q} = 4{AB} \\cdot {AD}$, эндээс ${r}$.", f"${ov('AC')} = {AB} + {AD}$ and ${ov('BD')} = {AD} - {AB}$. Subtracting the squares gives ${p*p} - {q*q} = 4{AB} \\cdot {AD}$, so the product is ${r}$."),
             (f"Хоёр диагоналийг ${AB}$ ба ${AD}$-ээр илэрхийлж, квадратыг нь задлаарай.", f"Write both diagonals with ${AB}$ and ${AD}$ and expand their squares."), [f"Eq(Rational({p}**2-{q}**2, 4), {r})"],
             fig=geo_fig(pts, [polygon("A", "B", "C", "D"), seg("A", "C"), seg("B", "D")], show="ABCD", height=170))


@E_.kind("find-the-mistake", 2, [
    (2, 3, 60, f"2{u} - {v}", [f"|2{u} - {v}|^2 = 4|{u}|^2 - 2{u} \\cdot {v} + |{v}|^2", f"{u} \\cdot {v} = 2 \\cdot 3 \\cdot \\frac{{1}}{{2}} = 3", f"|2{u} - {v}|^2 = 16 - 6 + 9 = 19", f"|2{u} - {v}| = \\sqrt{{19}}"], 1, (2, -1), ("Дунд гишүүн $-4\\vec{u} \\cdot \\vec{v}$ байх ёстой.", "The middle term should be $-4\\vec{u} \\cdot \\vec{v}$.")),
    (4, 1, 120, f"{u} + 3{v}", [f"|{u} + 3{v}|^2 = |{u}|^2 + 6{u} \\cdot {v} + 9|{v}|^2", f"{u} \\cdot {v} = 4 \\cdot 1 \\cdot \\frac{{1}}{{2}} = 2", f"|{u} + 3{v}|^2 = 16 + 12 + 9 = 37", f"|{u} + 3{v}| = \\sqrt{{37}}"], 2, (1, 3), ("$\\cos 120^\\circ = -\\frac{1}{2}$ тул $\\vec{u} \\cdot \\vec{v} = -2$.", "$\\cos 120^\\circ = -\\frac{1}{2}$, so $\\vec{u} \\cdot \\vec{v} = -2$.")),
    (3, 2, 60, f"{u} - 2{v}", [f"|{u} - 2{v}|^2 = |{u}|^2 - 4{u} \\cdot {v} + 4|{v}|^2", f"{u} \\cdot {v} = 3 \\cdot 2 \\cdot \\frac{{1}}{{2}} = 3", f"|{u} - 2{v}|^2 = 9 - 12 + 8 = 5", f"|{u} - 2{v}| = \\sqrt{{5}}"], 3, (1, -2), ("$4|\\vec{v}|^2 = 4 \\cdot 4 = 16$ байх ёстой, $8$ биш.", "$4|\\vec{v}|^2 = 4 \\cdot 4 = 16$, not $8$."))])
def _(a, b, f, t, L, r, k, fix):
    d = a*b*sp.cos(sp.rad(f))
    sq = k[0]**2*a*a + 2*k[0]*k[1]*d + k[1]**2*b*b
    cor = sp.sqrt(sq)
    tb = [[f"${i+1}$", f"${x}$"] for i, x in enumerate(L)]
    return P(f"$|{u}| = {a}$, $|{v}| = {b}$, хоорондох өнцөг ${f}^\\circ$. Нэг сурагч $|{t}|$-г дөрвөн мөрөөр олжээ. Анхны алдаа гарсан мөрийн дугаарыг бичээрэй." + table(["Мөр", "Бодолт"], tb), f"$|{u}| = {a}$, $|{v}| = {b}$ and the angle between them is ${f}^\\circ$. A pupil found $|{t}|$ in four lines. Write the number of the first line with a mistake." + table(["Line", "Working"], tb), n(r),
             [(n(j), "count", (f"${j}$ дугаартай мөр өмнөх мөрүүдээсээ зөв гарсан. Анхны алдаа өмнө нь байна.", f"Line ${j}$ follows correctly from the lines above it. The first mistake is earlier.") if j > r else (f"${j}$ дугаартай мөр зөв. Дараагийн мөрүүдийг шалгаарай.", f"Line ${j}$ is correct. Check the lines after it.")) for j in (1, 2, 3, 4) if j != r],
             (f"{fix[0]} Зөв хариу нь $|{t}| = {ex(cor)}$.", f"{fix[1]} The correct result is $|{t}| = {ex(cor)}$."),
             ("Мөр бүрийг өмнөх мөрөөсөө зөв гарсан эсэхээр нь шалгаарай.", "Test each line: does it follow from the ones before it?"), [f"Eq({k[0]}**2*{a}**2 + 2*({k[0]*k[1]})*{a}*{b}*cos({f}*pi/180) + {k[1]**2}*{b}**2, {sq})", f"Ne({sq}, {[19, 37, 5][r-1]})"])


@E_.kind("reverse", 2, [(1, 1, 1, 2), (1, -2, 1, -1), (2, 1, 2, 4)])
def _(p, q, m, r):
    # |p u + q v| = m|u|  =>  2pq u·v + q² v² = 0 (p = m)
    assert p == m
    c = Q(-q*q, 2*p*q)  # u·v = c |v|²
    assert -1/c == r
    t = lambda k, x: ("-" if k < 0 else "+", ("" if abs(k) == 1 else str(abs(k))) + x)
    ex1 = f"{'' if p == 1 else p}{u} {t(q, v)[0]} {t(q, v)[1]}"
    rhs = ("" if m == 1 else str(m)) + f"|{u}|"
    # numeric proof with v = (2, 0) and u at that dot product
    V1 = (2, 0)
    U1 = (Q(4*c, 2), 3)
    s = (p*U1[0] + q*V1[0], p*U1[1])
    assert dot(s, s) == m*m*dot(U1, U1) and dot(V1, (V1[0] + r*U1[0], r*U1[1])) == 0
    return P(f"Тэг биш ${u}$, ${v}$ векторын хувьд $|{ex1}| = {rhs}$. ${v}$ ба ${v} + k{u}$ векторууд перпендикуляр байх $k$ тоог олоорой.", f"For the nonzero vectors ${u}$ and ${v}$, $|{ex1}| = {rhs}$. Find the number $k$ for which ${v}$ and ${v} + k{u}$ are perpendicular.", n(r),
             [(n(-r), "sign", ("Тэгшитгэлийн нэг гишүүнийг шилжүүлэхдээ тэмдгийг нь сольсонгүй.", "A term was moved across without changing its sign.")), (n(Q(1, 1)/r if abs(r) != 1 else 2), "arith", ("Хоёр нөхцөлийг нийлүүлэхдээ коэффициент алджээ. Дахин орлуулаарай.", "A coefficient was lost when the two conditions were joined. Substitute again.")), (n(0), "not-perp", (f"$k = 0$ үед ${v} \\cdot {v} = |{v}|^2$, энэ нь тэг биш.", f"For $k = 0$ the product is ${v} \\cdot {v} = |{v}|^2$, which is not zero.")), (n(r + 1), "arith")],
             (f"Квадрат зэрэгт дэвшүүлбэл ${'' if 2*p*q > 0 else '-'}{abs(2*p*q)}{u} \\cdot {v} + {'' if q*q == 1 else q*q}|{v}|^2 = 0$, эндээс ${u} \\cdot {v} = {'-' if c == -1 else '' if c == 1 else rat(c)}|{v}|^2$. ${v} \\cdot ({v} + k{u}) = |{v}|^2 + k{u} \\cdot {v} = 0$ тул $k = {r}$.", f"Squaring gives ${'' if 2*p*q > 0 else '-'}{abs(2*p*q)}{u} \\cdot {v} + {'' if q*q == 1 else q*q}|{v}|^2 = 0$, so ${u} \\cdot {v} = {'-' if c == -1 else '' if c == 1 else rat(c)}|{v}|^2$. From ${v} \\cdot ({v} + k{u}) = |{v}|^2 + k{u} \\cdot {v} = 0$ we get $k = {r}$."),
             ("Өгсөн тэнцэтгэлийн хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides of the given equality."), [f"Eq(1 + ({r})*({S(c)}), 0)", f"Eq(2*{p}*({q})*({S(c)}) + ({q})**2, 0)"])


@E_.kind("reverse", 3, [(3, 2), (2, -3), (sp.sqrt(5), 4)])
def _(b, t):
    b2 = sp.Integer(b*b)
    r = -t*b2
    x = sp.Symbol("x")
    f = 1000 + 2*x*r + x*x*b2
    assert sp.solve(sp.diff(f, x), x) == [t] and all(f.subs(x, t) < f.subs(x, t + s) for s in (-1, 1, Q(1, 10), -Q(1, 10)))
    tv = f"{u} {'+' if t > 0 else '-'} {'' if abs(t) == 1 else abs(t)}{v}"
    return P(f"$|{v}| = {ex(b)}$. Бүх $t$ тооноос яг $t = {t}$ үед $|{u} + t{v}|$ хамгийн бага байдаг. ${u} \\cdot {v}$ скаляр үржвэрийг олоорой.", f"$|{v}| = {ex(b)}$. Among all numbers $t$ the length $|{u} + t{v}|$ is least at $t = {t}$. Find ${u} \\cdot {v}$.", n(r),
             [(n(-r), "sign", (f"$({tv}) \\cdot {v} = 0$ тэгшитгэлээс тэмдгийг дахин шалгаарай.", f"Check the sign in $({tv}) \\cdot {v} = 0$ again.")), (n(-t*b), "arith", (f"$|{v}|$-г квадрат зэрэгт дэвшүүлээгүй байна.", f"$|{v}|$ was not squared.")), (n(-2*t*b2), "arith", (f"${u} \\cdot {v}$-ийн өмнөх $2$ хоёр гишүүнд хоёуланд нь гарч хураагдана.", f"The factor $2$ appears in both terms and cancels.")), (n(0), "not-perp", (f"${u}$ биш, ${tv}$ вектор ${v}$-д перпендикуляр.", f"It is ${tv}$, not ${u}$, that is perpendicular to ${v}$."))],
             (f"${u} + t{v}$ векторын төгсгөл ${v}$-тэй параллель шулуунаар хөдөлнө. Хамгийн богино үедээ ${v}$-д перпендикуляр: $({tv}) \\cdot {v} = 0$. ${u} \\cdot {v} = {-t} \\cdot {b2} = {r}$.", f"The end of ${u} + t{v}$ moves along a line parallel to ${v}$. It is shortest when it is perpendicular to ${v}$: $({tv}) \\cdot {v} = 0$. So ${u} \\cdot {v} = {-t} \\cdot {b2} = {r}$."),
             (f"${u} + t{v}$ хамгийн богино үедээ ${v}$-тэй ямар өнцөг үүсгэх вэ?", f"What angle does ${u} + t{v}$ make with ${v}$ when it is shortest?"), [f"Eq(({r}) + ({t})*({b})**2, 0)"])


NAMES = {"rect": ("тэгш өнцөгт", "rectangle"), "rhomb": ("ромб", "rhombus"), "sq": ("квадрат", "square")}


@E_.kind("explain", 2, [("rect", lambda a, b: f"|{a} + {b}| = |{a} - {b}|"), ("rhomb", lambda a, b: f"({a} + {b}) \\cdot ({a} - {b}) = 0"), ("sq", lambda a, b: f"{a} \\cdot {b} = 0,\\ {ov('AC')} \\cdot {ov('BD')} = 0")])
def _(k, c):
    AB, AD = ov("AB"), ov("AD")
    why = {"rect": (f"Квадрат зэрэгт дэвшүүлбэл $4{AB} \\cdot {AD} = 0$. Зэргэлдээ талууд перпендикуляр тул тэгш өнцөгт. Талууд нь тэнцүү байх албагүй.", f"Squaring gives $4{AB} \\cdot {AD} = 0$. Neighbouring sides are perpendicular, so it is a rectangle. The sides need not be equal."),
           "rhomb": (f"Задалбал $|{AB}|^2 - |{AD}|^2 = 0$. Зэргэлдээ талууд тэнцүү тул ромб. Өнцөг нь тэгш байх албагүй.", f"Expanding gives $|{AB}|^2 - |{AD}|^2 = 0$. Neighbouring sides are equal, so it is a rhombus. Its angles need not be right."),
           "sq": (f"Эхний нөхцөлөөс талууд перпендикуляр. Хоёр дахь нь $|{AD}|^2 - |{AB}|^2 = 0$ болох тул талууд тэнцүү. Иймд квадрат.", f"By the first condition the sides are perpendicular. The second becomes $|{AD}|^2 - |{AB}|^2 = 0$, so the sides are equal. It is a square.")}[k]
    ax, bx, by = sp.symbols("a b c")
    return P(f"$ABCD$ параллелограммд ${c(AB, AD)}$. Энэ нь заавал ямар дүрс болох вэ? Тэгш өнцөгт, ромб, квадрат гурвын нэгийг бичээрэй.".replace(",\\ ", "$, $"), f"In the parallelogram $ABCD$, ${c(AB, AD)}$. What must it be? Write one of the words rectangle, rhombus, square.".replace(",\\ ", "$, $"), NAMES[k],
             [(NAMES[o], "sign", ("Нөхцөлийг задалж, зөвхөн юу гарч байгааг бичээрэй: талууд тэнцүү юу, перпендикуляр уу, эсвэл хоёулаа юу?", "Expand the condition and write down only what follows: equal sides, perpendicular sides, or both.")) for o in NAMES if o != k] + [(("дурын параллелограмм", "any parallelogram"), "sign", ("Энэ нөхцөл дурын параллелограммд биелэхгүй.", "The condition does not hold in every parallelogram."))],
             why, (f"Нөхцөлийг ${AB}$ ба ${AD}$-ийн урт, скаляр үржвэрээр бичээрэй.", f"Write the condition with the lengths and the dot product of ${AB}$ and ${AD}$."),
             {"rect": ["Eq(expand((a+b)**2+c**2-((a-b)**2+c**2)), 4*a*b)"], "rhomb": ["Eq(expand((a+b)*(a-b)+c*(-c)), a**2-b**2-c**2)"], "sq": ["Eq(expand((b+a)*(b-a)+c*c), b**2+c**2-a**2)"]}[k])


@E_.kind("open", 2, [("np", 3, 5, 15, 29), ("all", 2, sp.sqrt(10), None, 13), ("ac", 4, 2, 8, 7)])
def _(k, a, b, m, r):
    top = float(a*b)
    if k == "ac":
        g = [i for i in range(-60, 60) if 0 < i < top]
    elif k == "np":
        g = [i for i in range(-60, 60) if -top < i < top]
    else:
        g = [i for i in range(-60, 60) if -top <= i <= top]
    assert len(g) == r
    cond = {"np": (f"${u}$ ба ${v}$ параллель биш бол", f"${u}$ and ${v}$ are not parallel."), "all": (f"${u}$, ${v}$-ийн чиглэл дурын байж болох бол", f"The directions of ${u}$ and ${v}$ can be anything."), "ac": (f"${u}$ ба ${v}$-ийн хоорондох өнцөг хурц ($0^\\circ$-аас их) бол", f"The angle between ${u}$ and ${v}$ is acute (greater than $0^\\circ$).")}[k]
    M = ex(a*b)
    rng = {"np": f"-{M} < {u} \\cdot {v} < {M}", "all": f"-{M} \\le {u} \\cdot {v} \\le {M}", "ac": f"0 < {u} \\cdot {v} < {M}"}[k]
    ends = {"np": [(n(r + 2), "count", (f"${M}$ ба $-{M}$ утга зөвхөн параллель үед гарна.", f"The values ${M}$ and $-{M}$ occur only for parallel vectors.")), (n(14), "missing", ("Зөвхөн эерэг утгуудыг тоолжээ.", "Only the positive values were counted.")), (n(28), "count", ("Тэг утгыг орхижээ. Тэр нь перпендикуляр үед гарна.", "Zero was left out. It occurs when the vectors are perpendicular."))],
            "all": [(n(r - 1), "count", ("Тэг утгыг орхижээ. Тэр нь перпендикуляр үед гарна.", "Zero was left out. It occurs when the vectors are perpendicular.")), (n(6), "missing", ("Зөвхөн эерэг утгуудыг тоолжээ.", "Only the positive values were counted.")), (n(r + 2), "count", (f"$7 > {M}$ тул $7$ ба $-7$ гарахгүй.", f"$7 > {M}$, so $7$ and $-7$ cannot occur."))],
            "ac": [(n(r + 1), "count", (f"Захын нэг утгыг оруулжээ. ${M}$ нь өнцөг $0^\\circ$ үед, $0$ нь $90^\\circ$ үед гарна.", f"One end value was counted. ${M}$ needs an angle of $0^\\circ$ and $0$ needs $90^\\circ$.")), (n(2*r + 1), "count", ("Сөрөг утга ба тэгийг оруулжээ. Хурц өнцөгт скаляр үржвэр эерэг.", "Zero and the negative values were counted. For an acute angle the dot product is positive.")), (n(r - 1), "count", ("Нэг утгыг орхижээ.", "One value is missing."))]}[k]
    return P(f"$|{u}| = {ex(a)}$, $|{v}| = {ex(b)}$. {cond[0]} ${u} \\cdot {v}$ хэдэн өөр бүхэл утга авч чадах вэ?", f"$|{u}| = {ex(a)}$ and $|{v}| = {ex(b)}$. {cond[1]} How many different whole number values (positive, negative or zero) can ${u} \\cdot {v}$ take?", n(r), ends,
             (f"${u} \\cdot {v} = {M}\\cos\\theta$ тул ${rng}$. Энэ завсрын бүхэл тоо бүр ямар нэг өнцөгт гарна. Нийт ${r}$.", f"${u} \\cdot {v} = {M}\\cos\\theta$, so ${rng}$. Every whole number in this interval occurs for some angle. There are ${r}$ of them."),
             ("$\\cos\\theta$ ямар утгуудыг авч чадах вэ?", "What values can $\\cos\\theta$ take?"), [{"np": f"Eq(2*({a}*{b}-1)+1, {r})", "all": f"Eq(2*floor({a}*({b}))+1, {r})", "ac": f"Eq({a}*{b}-1, {r})"}[k]])


# ---------------------------------------------------------------- F
G6 = [(1, 0), (Q(1, 2), sp.sqrt(3)/2)]
F_ = Part("F", 2, ("Координатгүй зураг", "Figures without coordinates"),
          ("Талын урт, өнцгөөс скаляр үржвэрийг олно. Координат байхгүй.", "Use side lengths and angles. No coordinates are given."),
          ("Дүрсийн талуудаар бусад векторыг илэрхийлж, скаляр үржвэрийг олох.", "Write other vectors with the sides of a figure and find their dot products."),
          ("Хоёр векторыг дүрсийн хоёр талаар илэрхийлж задлах, нэг цэгээс эхлүүлж өнцгийг авах, эсвэл перпендикуляр буулгах гурван арга бий.", "There are three ways: write both vectors with two sides and expand, draw them from one point and take the angle, or drop a perpendicular."))


@F_.kind("figure", 2, [(2, "AB", "AD"), (4, "AC", "AE"), (2, "AB", "CF")])
def _(s, p, q):
    pts = {c: pol(1, 240 + 60*i) for i, c in enumerate("ABCDEF")}
    ex_ = {c: (s*sp.cos(sp.rad(240+60*i)), s*sp.sin(sp.rad(240+60*i))) for i, c in enumerate("ABCDEF")}
    vv = [tuple(ex_[t[1]][i] - ex_[t[0]][i] for i in (0, 1)) for t in (p, q)]
    r = sp.simplify(vv[0][0]*vv[1][0] + vv[0][1]*vv[1][1])
    l = [sp.sqrt(sp.simplify(x[0]**2 + x[1]**2)) for x in vv]
    th = {("AB", "AD"): 60, ("AC", "AE"): 60, ("AB", "CF"): 180}[(p, q)]
    assert l[0]*l[1]*sp.cos(sp.rad(th)) == r
    return P(f"$ABCDEF$ нь ${s}$ талтай зөв зургаан өнцөгт. ${ov(p)} \\cdot {ov(q)}$ скаляр үржвэрийг олоорой.", f"$ABCDEF$ is a regular hexagon with side ${s}$. Find the dot product ${ov(p)} \\cdot {ov(q)}$.", n(r),
             [(n(-r), "sign", ("Хоёр вектор яг эсрэг чиглэлтэй, өнцөг нь $180^\\circ$ тул үржвэр сөрөг.", "The two vectors point in opposite directions. The angle is $180^\\circ$, so the product is negative.") if th == 180 else WHY["sign"]), (n(s*s*sp.cos(sp.rad(th))), "arith", ("Диагоналийн уртыг талтай тэнцүү гэж авчээ.", "A diagonal was taken to be as long as a side.")), (n(l[0]*l[1]), "arith", ("Өнцгийг буруу тооцжээ. Хоёр векторыг нэг цэгээс эхлүүлээрэй.", "The angle was not taken into account correctly. Draw both vectors from one point.")), (n(r + s), "arith")],
             (f"$|{ov(p)}| = {ex(l[0])}$, $|{ov(q)}| = {ex(l[1])}$, хоорондох өнцөг ${th}^\\circ$. ${ex(l[0])} \\cdot {ex(l[1])} \\cdot \\cos {th}^\\circ = {ex(r)}$.", f"$|{ov(p)}| = {ex(l[0])}$, $|{ov(q)}| = {ex(l[1])}$ and the angle between them is ${th}^\\circ$. ${ex(l[0])} \\cdot {ex(l[1])} \\cdot \\cos {th}^\\circ = {ex(r)}$."),
             ("Зөв зургаан өнцөгтийг төвөөс нь зургаан зөв гурвалжинд хуваагаарай.", "Split the hexagon from its centre into six equilateral triangles."), [f"Eq({l[0]}*{l[1]}*cos({th}*pi/180), {r})"], fig=geo_fig(pts, [polygon(*"ABCDEF")], show="ABCDEF", height=190))


@F_.kind("figure", 2, [(2, (2, 1), (-1, 3)), (2, (2, -2), (1, 2)), (2, (3, -1), (-2, 3))])
def _(s, a, b):
    at = lambda i, j: (i + j/2, j*3**.5/2)
    r = s*s*(a[0]*b[0] + a[1]*b[1] + Q(a[0]*b[1] + a[1]*b[0], 2))
    pa, pb = at(*a), at(*b)
    assert same(s*s*(pa[0]*pb[0] + pa[1]*pb[1]), r)
    lo, hi = min(0, a[1], b[1]) - 1, max(0, a[1], b[1]) + 1
    xs = [0, pa[0], pb[0]]
    x0, x1 = min(xs) - .8, max(xs) + .8
    pts, obj = {}, []
    ok = lambda i, j: x0 <= at(i, j)[0] <= x1 and lo <= j <= hi
    for i in range(-9, 10):
        for j in range(lo, hi + 1):
            for di, dj in ((1, 0), (0, 1), (-1, 1)):
                if ok(i, j) and ok(i + di, j + dj):
                    for z in ((i, j), (i + di, j + dj)):
                        pts[f"_{z[0]}_{z[1]}"] = at(*z)
                    obj.append(seg(f"_{i}_{j}", f"_{i+di}_{j+dj}", color="var(--fg-3)"))
    pts |= {"O": (0, 0), "A": pa, "B": pb}
    obj += garrow(pts, "O", "A", color="accent", size=.3) + garrow(pts, "O", "B", color="accent", size=.3)
    e1, e2 = "\\vec{e}_1", "\\vec{e}_2"

    def co(c):
        t = [(x, e) for x, e in zip(c, (e1, e2)) if x]
        out = ("-" if t[0][0] < 0 else "") + ("" if abs(t[0][0]) == 1 else str(abs(t[0][0]))) + t[0][1]
        return out + "".join(f" {'-' if x < 0 else '+'} {'' if abs(x) == 1 else abs(x)}{e}" for x, e in t[1:])
    mid = a[0]*b[1] + a[1]*b[0]
    return P(f"Зургийн тор ${s}$ талтай зөв гурвалжнуудаас тогтоно. ${OA} \\cdot {OB}$ скаляр үржвэрийг олоорой.", f"The grid in the figure is made of equilateral triangles with side ${s}$. Find the dot product ${OA} \\cdot {OB}$.", n(r),
             [(n(s*s*(a[0]*b[0] + a[1]*b[1])), "arith", ("Торын хоёр чиглэлийг перпендикуляр мэт тооцжээ. Тэдний хоорондох өнцөг $60^\\circ$.", "The two directions of the grid were treated as perpendicular. The angle between them is $60^\\circ$.")), (n(Q(r, s*s)), "arith", (f"Гурвалжны талыг $1$ гэж авчээ. Энд тал нь ${s}$.", f"The side of a triangle was taken as $1$. Here it is ${s}$.")), (n(s*s*(a[0]*b[0] + a[1]*b[1] + mid)), "arith", ("Холимог гишүүдийг $\\cos 60^\\circ$-аар үржүүлээгүй байна.", "The mixed terms were not multiplied by $\\cos 60^\\circ$.")), (n(-r), "sign")],
             (f"Торын нэг алхмыг баруун тийш ${e1}$, баруун дээш ${e2}$ гэвэл ${e1} \\cdot {e1} = {e2} \\cdot {e2} = {s*s}$, ${e1} \\cdot {e2} = {s*s//2}$. ${OA} = {co(a)}$, ${OB} = {co(b)}$. Задлаад бодвол ${ex(r)}$.", f"Let one step of the grid to the right be ${e1}$ and one step up to the right ${e2}$. Then ${e1} \\cdot {e1} = {e2} \\cdot {e2} = {s*s}$ and ${e1} \\cdot {e2} = {s*s//2}$. ${OA} = {co(a)}$ and ${OB} = {co(b)}$. Expanding gives ${ex(r)}$."),
             ("Хоёр векторыг торын хоёр чиглэлийн алхмаар илэрхийлээрэй.", "Write both vectors with steps in two directions of the grid."), [f"Eq({s*s}*({a[0]*b[0]+a[1]*b[1]}) + {s*s}*({mid})*cos(pi/3), {r})"], fig=geo_fig(pts, obj, show="OAB", height=200))


@F_.kind("figure", 3, [(4, "BC", Q(1, 2), -4), (6, "BC", Q(1, 3), -12), (2, "CD", Q(1, 2), 1)])
def _(s, side, t, r):
    aa, bb, ab = s*s, s*s, Q(s*s, 2)
    # AM = a + t b (on BC) or b + t a (on CD, t = DM/DC); BD = b - a
    ca, cb = (1, t) if side == "BC" else (t, 1)
    val = -ca*aa + cb*bb + (ca - cb)*ab
    assert val == r
    A1, B1, D1 = (0, 0), (s, 0), pol(s, 60)
    C1 = (s + D1[0], D1[1])
    M1 = tuple(float(ca)*B1[i] + float(cb)*D1[i] for i in (0, 1))
    assert same(M1[0]*(D1[0]-B1[0]) + M1[1]*(D1[1]-B1[1]), r)
    pts = {"A": A1, "B": B1, "C": C1, "D": D1, "M": M1}
    where = ("$M$ нь $" + side + "$ талын дундаж цэг", f"$M$ is the midpoint of ${side}$") if t == Q(1, 2) else ("$M$ нь $BC$ тал дээр, $BM : MC = 1 : 2$", "$M$ lies on $BC$ with $BM : MC = 1 : 2$")
    co = lambda c, x: ("" if c == 1 else rat(c)) + x
    am = f"{a_} + {co(t, b_)}" if side == "BC" else f"{b_} + {co(t, a_)}"
    M, BD = ov("AM"), ov("BD")
    return P(f"$ABCD$ нь ${s}$ талтай ромб, $\\angle A = 60^\\circ$. {where[0]}. ${M} \\cdot {BD}$ скаляр үржвэрийг олоорой.", f"$ABCD$ is a rhombus with side ${s}$ and $\\angle A = 60^\\circ$. {where[1]}. Find the dot product ${M} \\cdot {BD}$.", n(r),
             [(n(-r), "sign", (f"${BD} = {ov('AD')} - {ov('AB')}$. Эсрэгээр нь хасжээ.", f"${BD} = {ov('AD')} - {ov('AB')}$. It was subtracted the other way round.")), (n(0), "not-perp", ("Ромбын диагоналиуд перпендикуляр, харин $AM$ диагональ биш.", "The diagonals of a rhombus are perpendicular, but $AM$ is not a diagonal.")), (n(-ca*aa + cb*bb), "arith", (f"${ov('AB')} \\cdot {ov('AD')}$-г тэг гэж авчээ. $\\angle A = 60^\\circ$, тэгш биш.", f"${ov('AB')} \\cdot {ov('AD')}$ was taken as zero. The angle $A$ is $60^\\circ$, not a right angle.")), (n(r + ab), "arith")],
             (f"${a_} = {ov('AB')}$, ${b_} = {ov('AD')}$ гэвэл ${a_} \\cdot {a_} = {b_} \\cdot {b_} = {aa}$, ${a_} \\cdot {b_} = {ab}$. ${M} = {am}$, ${BD} = {b_} - {a_}$. Үржүүлж задлаад ${r}$.", f"Let ${a_} = {ov('AB')}$ and ${b_} = {ov('AD')}$. Then ${a_} \\cdot {a_} = {b_} \\cdot {b_} = {aa}$ and ${a_} \\cdot {b_} = {ab}$. ${M} = {am}$ and ${BD} = {b_} - {a_}$. Multiplying out gives ${r}$."),
             (f"${ov('AB')}$ ба ${ov('AD')}$-г суурь болгож хоёр векторыг илэрхийлээрэй.", f"Write both vectors with ${ov('AB')}$ and ${ov('AD')}$."), [f"Eq(-({S(ca)})*{aa} + ({S(cb)})*{bb} + (({S(ca)})-({S(cb)}))*{ab}, {r})"],
             fig=geo_fig(pts, [polygon(*"ABCD"), seg("A", "M"), seg("B", "D")], show="ABCDM", height=170))


@F_.kind("figure", 2, [(8, 6, 4, None, 3), (12, 8, 3, None, 2), (10, 5, None, 2, 4)])
def _(a, h, e, x, r):
    if e is None:
        e, ask, giv, gv = r, "BE", "CF", x
    else:
        x, ask, giv, gv = r, "CF", "BE", e
    AE, BF = (a, e), (-x, h)
    assert dot(AE, BF) == 0 and e <= h and x <= a
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, h), "D": (0, h), "E": (a, e), "F": (a - x, h)}
    AB, BC = ov("AB"), ov("BC")
    return P(f"$ABCD$ тэгш өнцөгтийн талууд $AB = {a}$, $BC = {h}$. $E$ цэг $BC$ тал дээр, $F$ цэг $CD$ тал дээр оршино. $AE$ ба $BF$ перпендикуляр, ${giv} = {gv}$ бол ${ask}$-г олоорой.", f"The rectangle $ABCD$ has sides $AB = {a}$ and $BC = {h}$. The point $E$ is on $BC$ and $F$ is on $CD$. $AE$ and $BF$ are perpendicular and ${giv} = {gv}$. Find ${ask}$.", n(r),
             [(n(gv), "arith", ("$ABCD$ квадрат байсан бол ингэж тэнцэх байсан.", "They would be equal if $ABCD$ were a square.")), (n(Q(gv*a, h) if ask == "CF" else Q(gv*h, a)), "arith", ("Талуудын харьцааг урвуугаар авчээ. Скаляр үржвэрийг дахин бичээрэй.", "The ratio of the sides was used upside down. Write the dot product again.")), (n((h if ask == "BE" else a) - r), "arith", ("Энэ бол талын нөгөө хэсэг.", "That is the other part of the side.")), (n(r + 1), "arith")],
             (f"${ov('AE')} = {AB} + {ov('BE')}$, ${ov('BF')} = {BC} + {ov('CF')}$. Перпендикуляр хосуудын үржвэр тэг тул ${ov('AE')} \\cdot {ov('BF')} = -AB \\cdot CF + BE \\cdot BC = 0$. " + (f"${a} \\cdot CF = {e} \\cdot {h}$" if ask == "CF" else f"${h} \\cdot BE = {a} \\cdot {x}$") + f", ${ask} = {r}$.", f"${ov('AE')} = {AB} + {ov('BE')}$ and ${ov('BF')} = {BC} + {ov('CF')}$. The products of perpendicular pairs vanish, so ${ov('AE')} \\cdot {ov('BF')} = -AB \\cdot CF + BE \\cdot BC = 0$. " + (f"${a} \\cdot CF = {e} \\cdot {h}$" if ask == "CF" else f"${h} \\cdot BE = {a} \\cdot {x}$") + f", so ${ask} = {r}$."),
             (f"${ov('AE')}$ ба ${ov('BF')}$-г тэгш өнцөгтийн талуудын дагуух хэсгүүдэд задлаарай.", f"Split ${ov('AE')}$ and ${ov('BF')}$ into parts along the sides of the rectangle."), [f"Eq(-{a}*{x} + {e}*{h}, 0)"],
             fig=geo_fig(pts, [polygon(*"ABCD"), seg("A", "E", color="accent"), seg("B", "F", color="accent")], show="ABCDEF", height=170))


NG = {5: ("таван", "pentagon"), 8: ("найман", "octagon"), 9: ("есөн", "nonagon")}


@F_.kind("figure", 3, [(9, 3, "I"), (5, 4, "E"), (8, 2, "H")])
def _(m, R_, last):
    L = "ABCDEFGHI"[:m]
    assert L[-1] == last
    pts = {c: pol(1, 90 + 360*i/m) for i, c in enumerate(L)}
    r = -R_*R_
    assert same(sum(R_*R_*math.cos(2*math.pi*i/m) for i in range(1, m)), r)
    pts["O"] = (0, 0)
    s = f"{OA} \\cdot {OB} + {OA} \\cdot {ov('OC')} + \\dots + {OA} \\cdot {ov('O' + last)}"
    return P(f"$O$ нь зөв {NG[m][0]} өнцөгт ${L}$-ийн төв, $OA = {R_}$. ${s}$ нийлбэрийг олоорой.", f"$O$ is the centre of the regular {NG[m][1]} ${L}$ and $OA = {R_}$. Find the sum ${s}$.", n(r),
             [(n(0), "arith", (f"Бүх оройн векторын нийлбэр тэг. Гэвч энэ нийлбэрт ${OA} \\cdot {OA}$ ороогүй.", f"The vectors to all vertices add up to zero. But ${OA} \\cdot {OA}$ is not in this sum.")), (n(-r), "sign", (f"${OB} + \\dots + {ov('O' + last)} = -{OA}$. Тэмдгийг орхижээ.", f"${OB} + \\dots + {ov('O' + last)} = -{OA}$. The sign was lost.")), (n((m - 1)*R_*R_), "arith", ("Бүх өнцгийг $0^\\circ$ гэж тооцжээ.", "All angles were taken as $0^\\circ$.")), (n(-R_), "arith", ("$OA$-г квадрат зэрэгт дэвшүүлээгүй байна.", "$OA$ was not squared."))],
             (f"Зөв олон өнцөгтийг төвийг нь тойруулан нэг оройгоор эргүүлэхэд өөртэйгөө давхцах тул ${OA} + {OB} + \\dots + {ov('O' + last)} = \\vec{{0}}$. Иймд нийлбэр нь ${OA} \\cdot (-{OA}) = -{R_}^2 = {r}$.", f"Turning the regular polygon about its centre by one vertex maps it to itself, so ${OA} + {OB} + \\dots + {ov('O' + last)} = \\vec{{0}}$. The sum is ${OA} \\cdot (-{OA}) = -{R_}^2 = {r}$."),
             (f"${OA}$-г хаалтын гадна гаргаарай. Хаалтын доторх нийлбэр хэдтэй тэнцүү вэ?", f"Take ${OA}$ out of the bracket. What is the sum inside?"), [f"Abs(N(Sum({R_*R_}*cos(2*pi*k/{m}), (k, 1, {m-1})).doit()) - ({r})) < 10**(-9)"],
             fig=geo_fig(pts, [polygon(*L), *garrow(pts, "O", "A", color="accent")], show=[*L, "O"], height=200))


@F_.kind("figure", 2, [(2, "AB", "BE"), (4, "AD", "BE"), (2, "AC", "BE")])
def _(s, p, q):
    z = {"A": (0, 0), "B": (s, 0), "C": (s, s), "D": (0, s), "E": (s + s*sp.sqrt(3)/2, sp.Rational(s, 2))}
    ve = lambda t: tuple(z[t[1]][i] - z[t[0]][i] for i in (0, 1))
    r = sp.expand(ve(p)[0]*ve(q)[0] + ve(p)[1]*ve(q)[1])
    pts = {k: (float(x), float(y)) for k, (x, y) in z.items()}
    s3 = sp.sqrt(3)
    if p == "AB":
        w1 = [(n(-r), "sign"), (n(s*s//2), "arith", ("$60^\\circ$-ын өнцөг авчээ. $AB$ ба $BE$-ийн хоорондох өнцөг $30^\\circ$.", "The angle was taken as $60^\\circ$. Between $AB$ and $BE$ it is $30^\\circ$.")), (n(0), "not-perp", ("$AB$ нь $BC$-д перпендикуляр, $BE$-д биш.", "$AB$ is perpendicular to $BC$, not to $BE$.")), (n(-s*s//2), "arith")]
        why = (f"$AB$-г үргэлжлүүлбэл $BE$-тэй $90^\\circ - 60^\\circ = 30^\\circ$ өнцөг үүсгэнэ. ${s} \\cdot {s} \\cdot \\cos 30^\\circ = {ex(r)}$.", f"The extension of $AB$ makes $90^\\circ - 60^\\circ = 30^\\circ$ with $BE$. ${s} \\cdot {s} \\cdot \\cos 30^\\circ = {ex(r)}$.")
    elif p == "AD":
        w1 = [(n(-r), "sign"), (n(s*s*s3/2), "arith", ("$30^\\circ$-ын өнцөг авчээ. $AD$-г $B$ цэгээс эхлүүлбэл $BC$ болно.", "The angle was taken as $30^\\circ$. Moved to $B$, the vector $AD$ becomes $BC$.")), (n(s*s), "arith", ("Өнцгийг тооцоогүй байна.", "The angle was left out.")), (n(0), "not-perp", ("$AD$ ба $BE$ перпендикуляр биш.", "$AD$ and $BE$ are not perpendicular."))]
        why = (f"${ov('AD')} = {ov('BC')}$ ба $\\angle CBE = 60^\\circ$. ${s} \\cdot {s} \\cdot \\cos 60^\\circ = {ex(r)}$.", f"${ov('AD')} = {ov('BC')}$ and $\\angle CBE = 60^\\circ$. ${s} \\cdot {s} \\cdot \\cos 60^\\circ = {ex(r)}$.")
    else:
        w1 = [(n(2*s3), "arith", (f"Энэ бол зөвхөн ${ov('AB')} \\cdot {ov('BE')}$. ${ov('BC')} \\cdot {ov('BE')}$-г нэмэх үлджээ.", f"That is only ${ov('AB')} \\cdot {ov('BE')}$. The part ${ov('BC')} \\cdot {ov('BE')}$ is missing.")), (n(2), "arith", (f"Энэ бол зөвхөн ${ov('BC')} \\cdot {ov('BE')}$. ${ov('AB')} \\cdot {ov('BE')}$-г нэмэх үлджээ.", f"That is only ${ov('BC')} \\cdot {ov('BE')}$. The part ${ov('AB')} \\cdot {ov('BE')}$ is missing.")), (n(2 - 2*s3), "sign", ("$\\cos 30^\\circ$ эерэг тул хоёр хэсэг хоёулаа эерэг.", "Both parts are positive, because $\\cos 30^\\circ$ is positive."))]
        why = (f"${ov('AC')} = {ov('AB')} + {ov('BC')}$. ${ov('AB')} \\cdot {ov('BE')} = 4\\cos 30^\\circ = 2\\sqrt{{3}}$, ${ov('BC')} \\cdot {ov('BE')} = 4\\cos 60^\\circ = 2$. Нийлбэр нь ${ex(r)}$.", f"${ov('AC')} = {ov('AB')} + {ov('BC')}$. ${ov('AB')} \\cdot {ov('BE')} = 4\\cos 30^\\circ = 2\\sqrt{{3}}$ and ${ov('BC')} \\cdot {ov('BE')} = 4\\cos 60^\\circ = 2$. The sum is ${ex(r)}$.")
    return P(f"${s}$ талтай $ABCD$ квадратын $BC$ тал дээр гадагш нь $BCE$ зөв гурвалжин байгуулжээ. ${ov(p)} \\cdot {ov(q)}$ скаляр үржвэрийн яг утгыг олоорой.", f"An equilateral triangle $BCE$ is built outwards on the side $BC$ of the square $ABCD$ with side ${s}$. Find the exact value of ${ov(p)} \\cdot {ov(q)}$.", n(r), w1, why,
             ("Нэг векторыг зөөж хоёуланг нь $B$ цэгээс эхлүүлээрэй.", "Move one vector so that both start at $B$."), [f"Eq(simplify(({ve(p)[0]})*({ve(q)[0]}) + ({ve(p)[1]})*({ve(q)[1]}) - ({r})), 0)"],
             fig=geo_fig(pts, [polygon(*"ABCD"), seg("B", "E"), seg("C", "E")], show="ABCDE", height=170))


@F_.kind("figure", 2, [(6, "AB", "AO", 1), (10, "BA", "BO", 1), (8, "AB", "BO", -1)])
def _(c, p, q, s):
    r = Q(s*c*c, 2)
    for R_ in (c*.6, c*.9):
        hh = math.sqrt(R_*R_ - c*c/4)
        z = {"A": (-c/2, 0), "B": (c/2, 0), "O": (0, hh)}
        d = lambda t: (z[t[1]][0] - z[t[0]][0], z[t[1]][1] - z[t[0]][1])
        assert same(d(p)[0]*d(q)[0] + d(p)[1]*d(q)[1], r)
    pts = dict(z)
    pts["_t"] = (0, hh)
    return P(f"$O$ төвтэй тойргийн $AB$ хөвчийн урт ${c}$. Тойргийн радиус мэдэгдэхгүй. ${ov(p)} \\cdot {ov(q)}$ скаляр үржвэрийг олоорой.", f"The chord $AB$ of a circle with centre $O$ has length ${c}$. The radius is not known. Find the dot product ${ov(p)} \\cdot {ov(q)}$.", n(r),
             [(n(-r), "sign", ("Хоёр векторыг нэг цэгээс эхлүүлээд өнцөг нь хурц уу, мохоо юу гэдгийг хараарай.", "Draw both vectors from one point and see whether the angle is acute or obtuse.")), (n(s*c*c), "arith", ("$O$-гоос буулгасан перпендикуляр хөвчийг таллан хуваана. Хагасыг нь авах ёстой.", "The perpendicular from $O$ cuts the chord in half. Only the half counts.")), (n(Q(s*c*c, 4)), "arith", ("Хоёр үржигдэхүүнийг хоёуланг нь хагасалжээ. Хөвчийн бүтэн урт ба дагуух хагасыг үржүүлнэ.", "Both factors were halved. Multiply the whole chord by the half along it.")), (n(Q(s*c, 2)), "arith", ("Энэ бол зөвхөн дагуух хэсэг. Хөвчийн уртаар үржүүлэх үлджээ.", "That is only the part along the chord. It still has to be multiplied by the chord."))],
             (f"$O$-гоос $AB$-д буулгасан перпендикуляр хөвчийг таллана. ${ov(q)}$-ийн ${ov(p)}$-ийн дагуух хэсэг ${rat(Q(s*c, 2))}$. Иймд ${c} \\cdot {par(Q(s*c, 2))} = {rat(r)}$. Радиусаас хамаарахгүй.", f"The perpendicular from $O$ to $AB$ halves the chord. The part of ${ov(q)}$ along ${ov(p)}$ is ${rat(Q(s*c, 2))}$. So the product is ${c} \\cdot {par(Q(s*c, 2))} = {rat(r)}$, whatever the radius."),
             ("$O$-гоос хөвчид перпендикуляр буулгаарай.", "Drop the perpendicular from $O$ to the chord."), [f"Eq({c}*Rational({s*c}, 2), {r})"], fig=geo_fig(pts, [circle("O", R_), seg("A", "B", color="accent"), seg("A" if "A" in q else "B", "O")], show="ABO", height=190))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Утга, хэрэглээ, дүгнэлт", "Meaning, uses and judgement"),
         ("Скаляр үржвэр ажил, өртөг, төсөөтэй байдлыг хэмждэг.", "A dot product measures work, cost and similarity."),
         ("Бодит нөхцөлийг скаляр үржвэрээр илэрхийлж, буруу дүгнэлтийг илрүүлэх.", "Express a real situation with a dot product, and catch a wrong conclusion."),
         ("Тогтмол $\\vec{F}$ хүчний $\\vec{d}$ шилжилт дээр хийсэн ажил $W = \\vec{F} \\cdot \\vec{d}$. Хүчийг ньютон, шилжилтийг метрээр авбал ажил жоулиар гарна.", "The work of a constant force $\\vec{F}$ on a displacement $\\vec{d}$ is $W = \\vec{F} \\cdot \\vec{d}$. With newtons and metres the work is in joules."))


@G.kind("figure", 2, [((3, -1), [(-4, -2), (-2, 3), (1, 1), (3, 4)]), ((-2, 5), [(4, -3), (5, 2), (0, 4), (-3, 1)]), ((4, 3), [(-5, 4), (-1, 5), (2, -4), (5, -1)])])
def _(f, L):
    d = sub(L[0], L[-1])
    r = dot(f, d)
    st = [int(dot(f, sub(p, q))) for p, q in zip(L, L[1:])]
    assert sum(st) == r
    F = "\\vec{F}"
    sm = " + ".join(par(x) for x in st)
    if st[0] < 0:
        sm = str(st[0]) + sm[len(par(st[0])):]
    pt_ = [(*p, c) for p, c in zip(L, "ABCD")]
    return P(f"Биет зурагт өгсөн $A \\to B \\to C \\to D$ замаар явахад түүнд ${F} = {vc(*f)}$ Н тогтмол хүч үйлчилжээ. Торын нэгж нь $1$ м. Энэ хүч замын туршид нийт хэдэн жоуль ажил хийсэн бэ?", f"A body moves along the path $A \\to B \\to C \\to D$ in the figure while the constant force ${F} = {vc(*f)}$ N acts on it. One unit of the grid is $1$ m. How many joules of work does this force do on the whole path?", n(r),
             [(n(sum(abs(x) for x in st)), "sign", ("Хэсэг бүрийн ажлыг эерэгээр авч нэмжээ. Хүчний эсрэг явахад ажил сөрөг.", "The work on every part was taken as positive. It is negative against the force.")), (n(st[0]), "arith", ("Энэ бол зөвхөн $AB$ хэсэг дээрх ажил.", "That is the work on $AB$ only.")), (n(-r), "sign", ("Шилжилтийг $D$-ээс $A$ руу авчээ.", "The displacement was taken from $D$ to $A$.")), (n(dot(f, L[-1])), "arith", ("$D$ цэгийн координатыг авчээ. $A$-г хасах хэрэгтэй.", "The coordinates of $D$ were used. Those of $A$ must be taken away."))],
             (f"Ажлын нийлбэрээс ${F}$-г гадагш гаргавал ${F} \\cdot ({ov('AB')} + {ov('BC')} + {ov('CD')}) = {F} \\cdot {ov('AD')}$. ${ov('AD')} = {vc(*d)}$ тул ${ds(f, d)} = {r}$ Ж.", f"Taking ${F}$ out of the sum gives ${F} \\cdot ({ov('AB')} + {ov('BC')} + {ov('CD')}) = {F} \\cdot {ov('AD')}$. ${ov('AD')} = {vc(*d)}$, so the work is ${ds(f, d)} = {r}$ J."),
             ("Гурван шилжилтийг нэмбэл ямар вектор гарах вэ?", "What vector do the three displacements add up to?"), [f"Eq({' + '.join(f'({x})' for x in st)}, {r})", f"Eq({cs(f, d)}, {r})"],
             fig=vectors((-6, 6), (-6, 6), list(zip(L, L[1:])), points=pt_))


@G.kind("modelling", 2, [(2400, None, -4, 3, ("талх", "loaves of bread"), ("литр сүү", "litres of milk"), ("талхны", "a loaf"), ("литр сүүний", "a litre of milk")),
                         (None, 4500, -3, 2, ("кг төмс", "kg of potatoes"), ("кг алим", "kg of apples"), ("кг төмсний", "a kilogram of potatoes"), ("кг алимны", "a kilogram of apples")),
                         (1500, None, -4, 5, ("дэвтэр", "notebooks"), ("үзэг", "pens"), ("дэвтрийн", "a notebook"), ("үзэгний", "a pen"))])
def _(p, q, a, b, x, y, gx, gy):
    k = Q(-(p*a), b) if q is None else Q(-(q*b), a)
    assert k.q == 1
    pr = ("p" if p is None else str(p), "p" if q is None else str(q))
    known, un = (gx, gy) if q is None else (gy, gx)
    kv = p or q
    na, nb = abs(a), b
    coef, tot = (nb, kv*na) if q is None else (na, kv*nb)
    vecp = f"({pr[0]},\\ {pr[1]})"
    bad = Q(kv*nb, na) if q is None else Q(kv*na, nb)
    return P(f"$x$ {x[0]}, $y$ {y[0]} авахад нийт $(x,\\ y) \\cdot {vecp}$ төгрөг төлнө. Хэрэв ${na}$ {x[0]} хасаж, оронд нь ${nb}$ {y[0]} нэмж авбал төлөх мөнгө огт өөрчлөгддөггүй. Нэг {un[0]} үнэ $p$ хэдэн төгрөг вэ?", f"For $x$ {x[1]} and $y$ {y[1]} you pay $(x,\\ y) \\cdot {vecp}$ tugriks. If you take ${na}$ {x[1]} {'less' if 'kg' in x[1] else 'fewer'} and ${nb}$ {y[1]} more instead, the amount you pay does not change at all. What is the price $p$ of {un[1]}, in tugriks?", n(k),
             [(n(bad), "arith", ("Тоо хэмжээг солиж үржүүлжээ. Хямд бараанаас илүү олныг авч болно.", "The amounts were used the wrong way round. More can be bought of the cheaper thing.")), (n(kv), "arith", ("Хоёр үнэ тэнцүү бол тоо хэмжээ нь ч тэнцүү байх байсан.", "If the prices were equal, the amounts would be equal too.")), (n(tot), "arith", (f"Энэ бол ${coef}p$. {W(coef, 'dat')} хуваах үлджээ.", f"That is ${coef}p$. It still has to be divided by ${coef}$."))],
             (f"Өөрчлөлт нь ${vc(a, b)}$ вектор. Мөнгө өөрчлөгдөхгүй тул ${vc(a, b)} \\cdot {vecp} = 0$, өөрөөр хэлбэл үнийн вектор үүнд перпендикуляр. ${coef}p = {tot}$, $p = {k}$ төгрөг.", f"The change is the vector ${vc(a, b)}$. The amount paid stays the same, so ${vc(a, b)} \\cdot {vecp} = 0$: the price vector is perpendicular to the change. ${coef}p = {tot}$, so $p = {k}$ tugriks."),
             ("Авах барааны өөрчлөлтийг вектор болгож бичээрэй.", "Write the change in what you buy as a vector."), [f"Eq(({a})*{p or k} + {b}*{q or k}, 0)"])


FR = [("Номин", "Nomin"), ("Тэмүүлэн", "Temuulen"), ("Болор", "Bolor")]


@G.kind("compare", 3, [((3, 4), [(4, 3), (9, 12), (2, 5)], 1), ((4, 3), [(3, 4), (12, 5), (0, 10)], 1), ((8, 15), [(4, 3), (12, 5), (3, 4)], 2)])
def _(a, L, r):
    c2 = [sp.Rational(dot(a, p)**2, dot(a, a)*dot(p, p)) for p in L]
    assert max(c2) == c2[r] and sorted(c2)[-2] < c2[r]
    cs_ = [dot(a, p)/sp.sqrt(dot(a, a)*dot(p, p)) for p in L]
    rows = lambda k: [[("Саран", "Saran")[k], n(a[0]), n(a[1])]] + [[FR[i][k], n(p[0]), n(p[1])] for i, p in enumerate(L)]
    va = lambda k: ", ".join(f"{FR[i][k]} ${ex(c)} \\approx {float(c):.3f}$" if not c == 1 else f"{FR[i][k]} $1$" for i, c in enumerate(cs_))
    near = min(range(3), key=lambda i: dot(sub(a, L[i]), sub(a, L[i])))
    wr = [(FR[i], "count", (("Цагийн тоо нь ойр боловч харьцаа нь илүү зөрүүтэй. Косинусыг бодоорой.", "The hours are close, but the proportion differs more. Work out the cosine.") if i == near and max(abs(e) for e in sub(a, L[i])) <= 1 else ("Косинус нь хамгийн их биш. Гурвыг бодож жишээрэй.", "This cosine is not the greatest. Work out all three and compare."))) for i in range(3) if i != r]
    return P("Хүснэгтэд дөрвөн сурагч нэг сард хэдэн цаг хөгжим, хэдэн цаг подкаст сонссоныг өгчээ. Хоёр сурагчийн сонирхол хэр төстэйг (хөгжим, подкаст) векторуудынх нь хоорондох өнцгийн косинусаар хэмжинэ: косинус их байх тусам төстэй. Сарантай хамгийн төстэй сонирхолтой сурагчийг нэрлээрэй." + table(["Сурагч", "Хөгжим", "Подкаст"], rows(0)),
             "The table shows how many hours of music and of podcasts four pupils listened to in a month. How alike two pupils are is measured by the cosine of the angle between their vectors (music, podcasts): the greater the cosine, the more alike. Name the pupil whose taste is most like Saran's." + table(["Pupil", "Music", "Podcasts"], rows(1)), FR[r],
             wr + [(("гурвуулаа адилхан", "all three equally"), "count", ("Гурван косинус өөр өөр гарна.", "The three cosines are different."))],
             (f"Сарантай үүсгэх өнцгийн косинус: {va(0)}. Хамгийн их нь {FR[r][0]}.", f"The cosines with Saran's vector: {va(1)}. The greatest belongs to {FR[r][1]}."),
             ("Нийт цаг биш, харьцаа чухал. Уртууд нь бүхэл тоо эсвэл энгийн язгуур гарна.", "The proportion matters, not the total. The lengths are whole numbers or simple roots."),
             [f"{c2[r]} > {c2[i]}" for i in range(3) if i != r] + [f"Eq(Rational(({cs(a, L[r])})**2, {dot(a, a)*dot(L[r], L[r])}), {c2[r]})"])


@G.kind("figure", 3, [(1000, (4, -3), (0, 5), 800), (900, (4, -2), (4, 2), 720), (1000, (4, 3), (-4, 3), 960)])
def _(p0, d, s, r):
    nn = (-d[1], d[0])
    if nn[1] < 0:
        nn = (-nn[0], -nn[1])
    c = dot(nn, s) / sp.sqrt(dot(nn, nn)*dot(s, s))
    si = abs(dot(d, s)) / sp.sqrt(dot(d, d)*dot(s, s))
    assert p0*c == r and c > 0
    A1, B1 = (-d[0], -d[1]), d
    return P(f"Зурагт нарны хавтанг хажуугаас нь харуулжээ: улбар шар $AB$ хэрчим нь хавтан, цэнхэр сум $O$ цэгээс нар руу чиглэнэ. Хавтангийн чадал ${p0}\\cos\\theta$ Вт. Энд $\\theta$ нь нар руу чиглэсэн сум ба хавтанд татсан перпендикулярын хоорондох өнцөг. Чадлыг ваттаар олоорой.", f"The figure shows a solar panel from the side: the orange segment $AB$ is the panel and the blue arrow points from $O$ towards the Sun. The power of the panel is ${p0}\\cos\\theta$ watts, where $\\theta$ is the angle between the arrow and the perpendicular to the panel. Find the power in watts.", n(r),
             [(n(sp.nsimplify(p0*si)), "arith", ("Өнцгийг хавтангаас нь хэмжжээ. Хавтанд перпендикуляр вектороос хэмжинэ.", "The angle was measured from the panel itself. Measure it from the perpendicular to the panel.")), (n(p0), "arith", ("Нарны туяа хавтанд перпендикуляр тусахгүй байна.", "The light does not meet the panel at a right angle.")), (n(Q(p0, 2)), "arith"), (n(p0 - r), "arith", ("Энэ бол дутуу байгаа чадал.", "That is the power that is lost."))],
             (f"${ov('AB')}$ нь ${vc(*d)}$ вектортой параллель тул хавтанд перпендикуляр вектор ${vc(*nn)}$. Нар руу чиглэсэн вектор ${vc(*s)}$. $\\cos\\theta = {ex(c)}$, чадал ${p0} \\cdot {ex(c)} = {r}$ Вт.", f"${ov('AB')}$ is parallel to ${vc(*d)}$, so ${vc(*nn)}$ is perpendicular to the panel. The vector towards the Sun is ${vc(*s)}$. $\\cos\\theta = {ex(c)}$ and the power is ${p0} \\cdot {ex(c)} = {r}$ watts."),
             ("Хавтангийн дагуух векторыг уншаад, түүнд перпендикуляр векторыг олоорой.", "Read a vector along the panel and find a vector perpendicular to it."), [f"Eq({p0}*({cs(nn, s)})/sqrt({dot(nn, nn)*dot(s, s)}), {r})", f"Eq({cs(nn, d)}, 0)"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[[A1, B1], *arrow((0, 0), s, .6)], blue=[1, 2], points=[(*A1, "A"), (*B1, "B"), (0, 0, "O")]))


@G.kind("find-the-mistake", 2, [((2, 1), (3, 1), (1, None), 5), ((3, -2), (1, 4), (5, None), 10), ((1, 4), (6, -1), (None, 2), -6)])
def _(a, b, c, k):
    d = dot(a, b)
    i = c.index(None)
    cc = tuple(k if x is None else x for x in c)
    assert dot(a, cc) == d and cc != b
    s = vc(*("k" if x is None else x for x in c))
    o = 1 - i
    return P(f"Тэмүүлэн «${u} \\cdot {v} = {u} \\cdot {w}$ бол ${v} = {w}$» гэж үзжээ. ${u} = {vc(*a)}$, ${v} = {vc(*b)}$, ${w} = {s}$ векторууд түүний алдааг харуулах $k$-г олоорой.", f"Temuulen believes: “If ${u} \\cdot {v} = {u} \\cdot {w}$, then ${v} = {w}$”. Find the $k$ for which ${u} = {vc(*a)}$, ${v} = {vc(*b)}$ and ${w} = {s}$ show that he is wrong.", n(k),
             [(n(b[i]), "arith", (f"$k = {b[i]}$ үед ${u} \\cdot {w}$ нь ${dot(a, tuple(b[i] if x is None else x for x in c))}$ болж, {W(d, 'com')} тэнцэхгүй.", f"With $k = {b[i]}$ the product ${u} \\cdot {w}$ is ${dot(a, tuple(b[i] if x is None else x for x in c))}$, not ${d}$.")), (n(Q(-a[o]*c[o], a[i])), "not-perp", (f"Энэ үед ${u} \\cdot {w} = 0$. Тэг биш, ${d}$ гарах ёстой.", f"This makes ${u} \\cdot {w} = 0$. It has to be ${d}$, not zero.")), (n(-k), "sign", ("Тэмдэг алджээ. Орлуулж шалгаарай.", "A sign was lost. Put it back and check.")), (n(k + 1), "arith")],
             (f"${u} \\cdot {v} = {ds(a, b)} = {d}$. ${u} \\cdot {w} = {d}$ байх $k = {k}$. Хоёр үржвэр тэнцүү ч ${v} \\ne {w}$. Тэнцэтгэлээс зөвхөн ${v} - {w}$ нь ${u}$-д перпендикуляр гэдэг нь гарна.", f"${u} \\cdot {v} = {ds(a, b)} = {d}$, and ${u} \\cdot {w} = {d}$ gives $k = {k}$. The products are equal although ${v} \\ne {w}$. The equality only says that ${v} - {w}$ is perpendicular to ${u}$."),
             (f"Хоёр скаляр үржвэр тэнцүү, харин ${v}$ ба ${w}$ өөр байх ёстой.", f"The two dot products must be equal while ${v}$ and ${w}$ differ."), [f"Eq({cs(a, cc)}, {cs(a, b)})"])


FQ = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}


@G.kind("explain", 3, [("sometimes",), ("always",), ("never",)])
def _(k):
    st = {"sometimes": (f"«$({u} \\cdot {v}){w} = {u}({v} \\cdot {w})$»", f"“$({u} \\cdot {v}){w} = {u}({v} \\cdot {w})$”"),
          "always": (f"«${u} \\cdot {v} > 0$ бол $|{u} + {v}| > |{u} - {v}|$»", f"“If ${u} \\cdot {v} > 0$, then $|{u} + {v}| > |{u} - {v}|$”"),
          "never": (f"«${u} \\cdot {v} = -7$»", f"“${u} \\cdot {v} = -7$”")}[k]
    given = {"sometimes": (f"${u}$, ${v}$, ${w}$ нь тэг биш вектор.", f"${u}$, ${v}$ and ${w}$ are nonzero vectors."),
             "always": (f"${u}$ ба ${v}$ нь тэг биш вектор.", f"${u}$ and ${v}$ are nonzero vectors."),
             "never": (f"${u}$ ба ${v}$ векторын урт $|{u}| = 2$, $|{v}| = 3$.", f"The vectors ${u}$ and ${v}$ have lengths $|{u}| = 2$ and $|{v}| = 3$.")}[k]
    why = {"sometimes": (f"Зүүн тал ${w}$-тэй, баруун тал ${u}$-тэй параллель. ${u}$, ${v}$, ${w}$ гурвуулаа параллель бол тэнцэнэ. ${u} = {vc(1, 0)}$, ${v} = {vc(1, 1)}$, ${w} = {vc(0, 1)}$ үед тэнцэхгүй.", f"The left side is parallel to ${w}$ and the right side to ${u}$. They agree when all three vectors are parallel. They differ for ${u} = {vc(1, 0)}$, ${v} = {vc(1, 1)}$ and ${w} = {vc(0, 1)}$."),
           "always": (f"$|{u} + {v}|^2 - |{u} - {v}|^2 = 4{u} \\cdot {v} > 0$.", f"$|{u} + {v}|^2 - |{u} - {v}|^2 = 4{u} \\cdot {v} > 0$."),
           "never": (f"${u} \\cdot {v} = 6\\cos\\theta$ тул $-6$-аас бага байж чадахгүй.", f"${u} \\cdot {v} = 6\\cos\\theta$, so it cannot be less than $-6$.")}[k]
    fb = {"sometimes": ("Гурван параллель вектор, дараа нь гурван өөр чиглэлтэй вектор авч шалгаарай.", "Try three parallel vectors and then three vectors with different directions."), "always": ("Хоёр уртын квадратын ялгаврыг задлаарай.", "Expand the difference of the squares of the two lengths."), "never": ("$\\cos\\theta$ ямар завсарт байдгийг санаарай.", "Remember between which values $\\cos\\theta$ lies.")}[k]
    ck = {"sometimes": ["Eq(1*1+0*1, 1)", "Ne(Matrix([0, 1]), Matrix([1, 0]))", "Eq((2*3)*5, 2*(3*5))"], "always": ["Eq(expand((a+c)**2+(b+d)**2-(a-c)**2-(b-d)**2), expand(4*(a*c+b*d)))"], "never": ["-7 < -2*3"]}[k]
    return P(f"{given[0]} {st[0]} гэсэн өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гурвын нэгийг бичээрэй.", f"{given[1]} How often is this true: {st[1]}? Write one of the words always, sometimes, never.", FQ[k],
             [(FQ[o], "count", fb) for o in FQ if o != k] + [(("зөвхөн перпендикуляр үед", "only for perpendicular vectors"), "count", fb)], why,
             ({"sometimes": ("Хоёр талын вектор ямар чиглэлтэй вэ?", "What direction does the vector on each side have?"), "always": ("Урт бүрийг квадрат зэрэгт дэвшүүлж жишээрэй.", "Compare the squares of the lengths."), "never": ("Энэ скаляр үржвэрийн хамгийн бага утга хэд вэ?", "What is the least possible value of this dot product?")}[k]), ck)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Геометрийг вектороор", "Geometry with vectors"),
         ("Уртын квадратыг $\\vec{v} \\cdot \\vec{v}$ гэж бичээд задална.", "Write the square of a length as $\\vec{v} \\cdot \\vec{v}$ and expand."),
         ("Өндөр, дундаж цэг, тойрог, ойлтын бодлогыг скаляр үржвэрээр бодох.", "Solve problems on heights, midpoints, circles and reflection with dot products."),
         ("Тохиромжтой цэгээс эхлэх хоёр векторыг авч, бусдыг түүгээр илэрхийлнэ.", "Take two vectors from a convenient point and write all the others with them."))


@H.kind("figure", 3, [((5, 2), (-1, 4), (1, -2), (2, 1)), ((-5, -4), (-2, 5), (5, 1), (-1, 3)), ((2, 2), (-1, -4), (-4, 0), (-2, -1))])
def _(a, b, c, h):
    bc, ac = sub(b, c), sub(a, c)
    assert dot(sub(a, h), bc) == 0 and dot(sub(b, h), ac) == 0 and dot(sub(c, h), sub(a, b)) == 0
    g = lambda v: math.gcd(int(v[0]), int(v[1]))
    pa, pb = (-bc[1]//g(bc), bc[0]//g(bc)), (-ac[1]//g(ac), ac[0]//g(ac))
    n1, n2 = (h[0]+pa[0], h[1]+pa[1]), (h[0]+pb[0], h[1]+pb[1])
    cen = (Q(a[0]+b[0]+c[0], 3), Q(a[1]+b[1]+c[1], 3))
    assert dot(sub(b, n1), ac) != 0 and dot(sub(a, n2), bc) != 0
    def eqn(v, p):
        X, Y = sp.symbols("x y")
        k = math.gcd(math.gcd(int(v[0]), int(v[1])), int(dot(v, p)))
        s = 1 if v[0] > 0 else -1
        return f"{sp.latex(s*(v[0]*X + v[1]*Y)/k)} = {s*dot(v, p)//k}"
    return P("Зурагт $ABC$ гурвалжныг үзүүлжээ. Өндрүүдийн огтлолцлын цэг $H$-ийн координатыг олоорой.", "The figure shows triangle $ABC$. Find the coordinates of $H$, the point where its altitudes (heights) meet.", V(*h),
             [(V(*cen), "arith", ("Энэ бол медиануудын огтлолцол. Өндрүүд перпендикуляраар тодорхойлогдоно.", "That is where the medians meet. Heights are given by perpendicularity.")), (V(*n1), "not-perp", ("Энэ цэг $A$-гаас буулгасан өндөр дээр байгаа ч $B$-гийнх дээр биш.", "This point is on the height from $A$ but not on the one from $B$.")), (V(*n2), "not-perp", ("Энэ цэг $B$-ээс буулгасан өндөр дээр байгаа ч $A$-гийнх дээр биш.", "This point is on the height from $B$ but not on the one from $A$.")), (V(-h[0], -h[1]), "sign", ("Хоёр координатын тэмдэг эсрэг болжээ.", "Both signs are the wrong way round."))],
             (f"$H(x,\\ y)$ гэе. ${ov('AH')} \\cdot {ov('BC')} = 0$-ээс ${eqn(bc, a)}$, ${ov('BH')} \\cdot {ov('AC')} = 0$-ээс ${eqn(ac, b)}$. Системийн шийд $x = {h[0]}$, $y = {h[1]}$.", f"Let the point be $H(x,\\ y)$. From ${ov('AH')} \\cdot {ov('BC')} = 0$ we get ${eqn(bc, a)}$, and from ${ov('BH')} \\cdot {ov('AC')} = 0$ we get ${eqn(ac, b)}$. The solution is $x = {h[0]}$, $y = {h[1]}$."),
             (f"${ov('AH')}$ ба ${ov('BH')}$ тус бүр эсрэг талдаа перпендикуляр.", f"${ov('AH')}$ and ${ov('BH')}$ are each perpendicular to the opposite side."), [f"Eq({cs(sub(a, h), bc)}, 0)", f"Eq({cs(sub(b, h), ac)}, 0)", f"Eq({cs(sub(c, h), sub(a, b))}, 0)"],
             fig=plane(x=(-6, 6), y=(-6, 6), paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


def tri(c, b, a):
    """A at the origin, AB = c along x, C with AC = b and BC = a."""
    assert c < a + b and a < b + c and b < a + c
    x = (c*c + b*b - a*a) / (2*c)
    return {"A": (0, 0), "B": (c, 0), "C": (x, math.sqrt(b*b - x*x))}


@H.kind("figure", 3, [(4, 7, 9, 1, 2), (5, 5, 8, 1, 3), (6, 9, 5, 2, 3)])
def _(c, b, a, m, k):
    # BP : PC = m : k
    s = m + k
    ab = Q(c*c + b*b - a*a, 2)
    r2 = Q(k*k*c*c + m*m*b*b + 2*m*k*ab, s*s)
    r = sp.sqrt(r2)
    z = tri(c, b, a)
    z["P"] = tuple((k*z["B"][i] + m*z["C"][i])/s for i in (0, 1))
    assert same(math.hypot(*z["P"]), r)
    # draw with BC as the base
    th = -math.atan2(z["C"][1]-z["B"][1], z["C"][0]-z["B"][0])
    rot = lambda p: ((p[0]-z["B"][0])*math.cos(th) - (p[1]-z["B"][1])*math.sin(th), -((p[0]-z["B"][0])*math.sin(th) + (p[1]-z["B"][1])*math.cos(th)))
    pts = {q: rot(p) for q, p in z.items()}
    if pts["A"][1] < 0:
        pts = {q: (x, -y) for q, (x, y) in pts.items()}
    AB, AC, AP = ov("AB"), ov("AC"), ov("AP")
    co = lambda x: "" if x == 1 else str(x)
    return P(f"$ABC$ гурвалжинд $AB = {c}$, $AC = {b}$, $BC = {a}$. $P$ цэг $BC$ тал дээр, $BP : PC = {m} : {k}$. $AP$-ийн уртын яг утгыг олоорой.", f"In triangle $ABC$, $AB = {c}$, $AC = {b}$ and $BC = {a}$. The point $P$ is on $BC$ with $BP : PC = {m} : {k}$. Find the exact length of $AP$.", n(r),
             [(n(r2), "arith", ("Энэ бол уртын квадрат. Язгуур гаргах үлджээ.", "That is the square of the length. The root still has to be taken.")), (n(Q(k*c + m*b, s)), "arith", ("Уртуудыг харьцаагаар нэмжээ. Векторуудыг нэмж, квадратыг нь задлах хэрэгтэй.", "The lengths were combined in the ratio. Combine the vectors and expand the square.")), (n(sp.sqrt(Q(m*m*c*c + k*k*b*b + 2*m*k*ab, s*s))), "arith", (f"Харьцааг эсрэгээр нь авчээ: $P$ цэг $B$ ба $C$-ийн алинд ойр вэ?", f"The ratio was used the wrong way round: is $P$ nearer to $B$ or to $C$?")), (n(sp.sqrt(Q(k*k*c*c + m*m*b*b, s*s))), "arith", (f"Дунд гишүүн $2 \\cdot {m*k}{AB} \\cdot {AC}$-г орхижээ.", f"The middle term $2 \\cdot {m*k}{AB} \\cdot {AC}$ was left out."))],
             (f"$|{AC} - {AB}|^2 = {a*a}$ тул ${AB} \\cdot {AC} = {rat(ab)}$. ${AP} = \\frac{{1}}{{{s}}}({co(k)}{AB} + {co(m)}{AC})$. $AP^2 = \\frac{{{k*k} \\cdot {c*c} + {2*m*k} \\cdot {par(ab)} + {m*m} \\cdot {b*b}}}{{{s*s}}} = {rat(r2)}$, $AP = {ex(r)}$.", f"From $|{AC} - {AB}|^2 = {a*a}$ we get ${AB} \\cdot {AC} = {rat(ab)}$. ${AP} = \\frac{{1}}{{{s}}}({co(k)}{AB} + {co(m)}{AC})$. $AP^2 = \\frac{{{k*k} \\cdot {c*c} + {2*m*k} \\cdot {par(ab)} + {m*m} \\cdot {b*b}}}{{{s*s}}} = {rat(r2)}$, so $AP = {ex(r)}$."),
             (f"Гурван талаас ${AB} \\cdot {AC}$-г, харьцаанаас ${AP}$-г олоорой.", f"Get ${AB} \\cdot {AC}$ from the three sides and ${AP}$ from the ratio."), [f"Eq(Rational({k*k*c*c + m*m*b*b} + {2*m*k}*({ab}), {s*s}), ({r})**2)"],
             fig=geo_fig(pts, [polygon("A", "B", "C"), seg("A", "P", color="accent")], show="ABCP", height=170))


@H.kind("figure", 3, [(6, 10, 9, 32), (9, 7, 8, -16), (4, 8, 8, 24)])
def _(c, b, a, r):
    assert Q(b*b - c*c, 2) == r
    z = tri(c, b, a)
    # circumcentre
    x3, y3 = z["C"]
    o = (c/2, (x3*x3 + y3*y3 - c*x3) / (2*y3))
    R_ = math.hypot(*o)
    assert same(o[0]*(x3 - c) + o[1]*y3, r)
    th = math.atan2(y3, x3 - c)
    rot = lambda p: ((p[0]-o[0])*math.cos(-th) - (p[1]-o[1])*math.sin(-th), (p[0]-o[0])*math.sin(-th) + (p[1]-o[1])*math.cos(-th))
    pts = {k: rot(p) for k, p in z.items()}
    if pts["A"][1] < 0:
        pts = {k: (x, -y) for k, (x, y) in pts.items()}
    pts["O"] = (0, 0)
    AO, BC, AB, AC = map(ov, ("AO", "BC", "AB", "AC"))
    return P(f"$O$ нь $ABC$ гурвалжныг багтаасан тойргийн төв. $AB = {c}$, $AC = {b}$ бол ${AO} \\cdot {BC}$ скаляр үржвэрийг олоорой.", f"$O$ is the centre of the circle through the vertices of triangle $ABC$. $AB = {c}$ and $AC = {b}$. Find the dot product ${AO} \\cdot {BC}$.", n(r),
             [(n(-r), "sign", (f"${BC} = {AC} - {AB}$. Эсрэгээр нь хасжээ.", f"${BC} = {AC} - {AB}$. It was subtracted the other way round.")), (n(b*b - c*c), "arith", ("Хөвч бүрд $O$-гоос буулгасан перпендикуляр хөвчийг таллана. $2$-т хуваах үлджээ.", "The perpendicular from $O$ halves each chord. It still has to be divided by $2$.")), (n(0), "not-perp", ("$AO$ нь $BC$-д перпендикуляр байх нь зөвхөн $AB = AC$ үед.", "$AO$ is perpendicular to $BC$ only when $AB = AC$.")), (n(Q(b*b + c*c, 2)), "arith", ("Хоёр хэсгийг хасахын оронд нэмжээ.", "The two parts were added instead of subtracted."))],
             (f"${AO} \\cdot {BC} = {AO} \\cdot {AC} - {AO} \\cdot {AB}$. $O$-гоос хөвчид буулгасан перпендикуляр түүнийг таллах тул ${AO} \\cdot {AC} = \\frac{{{b*b}}}{{2}}$, ${AO} \\cdot {AB} = \\frac{{{c*c}}}{{2}}$. Ялгавар нь ${r}$.", f"${AO} \\cdot {BC} = {AO} \\cdot {AC} - {AO} \\cdot {AB}$. The perpendicular from $O$ halves each chord, so ${AO} \\cdot {AC} = \\frac{{{b*b}}}{{2}}$ and ${AO} \\cdot {AB} = \\frac{{{c*c}}}{{2}}$. The difference is ${r}$."),
             (f"${BC}$-г $A$ оройгоос гарсан хоёр вектороор илэрхийлээрэй.", f"Write ${BC}$ with two vectors that start at $A$."), [f"Eq(Rational({b}**2 - {c}**2, 2), {r})"],
             fig=geo_fig(pts, [circle("O", R_), polygon("A", "B", "C"), seg("A", "O", dashed=True)], show="ABCO", height=200))


@H.kind("figure", 3, [((1, 2), (4, 3)), ((2, 1), (1, -7)), ((3, -1), (5, 5))])
def _(m, d):
    t = Q(dot(d, m), dot(m, m))
    p = (t*m[0], t*m[1])
    r = (2*p[0] - d[0], 2*p[1] - d[1])
    q = sub(p, d)
    assert dot(r, r) == dot(d, d) and dot(r, m) == dot(d, m) and dot(sub(d, r), m) == 0 and t.q == 1
    k = 3 if max(map(abs, m)) == 2 else 2
    st = (-d[0], -d[1])
    lim = 8 if max(map(abs, d)) > 5 else 6
    return P(f"Бөмбөг ${vc(*d)}$ векторын дагуу шулуун хөдөлж, зургийн улбар шар ханыг $O$ цэгт мөргөөд ижил хурдаар ойжээ. Ойхдоо ханатай үүсгэх өнцөг нь хэвээр үлдэнэ. Ойсны дараах хөдөлгөөний векторыг олоорой. Түүний урт өмнөх векторын урттай тэнцүү.", f"A ball moves in a straight line along the vector ${vc(*d)}$, hits the orange wall in the figure at $O$ and bounces off at the same speed. It leaves the wall at the angle at which it came. Find the vector of its motion after the bounce. Its length equals the length of the first vector.", V(*r),
             [(V(-d[0], -d[1]), "arith", ("Бөмбөг ирсэн замаараа буцахгүй. Ханын дагуух хэсэг хэвээр үлдэнэ.", "The ball does not go back the way it came. The part along the wall stays the same.")), (V(-r[0], -r[1]), "sign", ("Перпендикуляр хэсэг биш, ханын дагуух хэсгийн тэмдгийг сольжээ.", "The part along the wall was reversed instead of the perpendicular part.")), (V(*p), "arith", ("Энэ бол зөвхөн ханын дагуух хэсэг.", "That is only the part along the wall.")), (V(d[0], -d[1]), "arith", ("Ингэвэл хана хэвтээ байх ёстой.", "That would be right for a horizontal wall."))],
             (f"Ханын дагуух вектор ${vc(*m)}$. ${vc(*d)}$ векторыг хоёр хэсэгт задалбал ханын дагуух нь ${vc(*p)}$, перпендикуляр нь ${vc(*q)}$. Ойход зөвхөн перпендикуляр хэсэг эсрэг болно: ${vc(*p)} - {vc(*q)} = {vc(*r)}$.", f"A vector along the wall is ${vc(*m)}$. Split ${vc(*d)}$ into the part ${vc(*p)}$ along the wall and the perpendicular part ${vc(*q)}$. Only the perpendicular part is reversed: ${vc(*p)} - {vc(*q)} = {vc(*r)}$."),
             ("Хөдөлгөөний векторыг ханын дагуух ба ханад перпендикуляр хоёр хэсэгт задлаарай.", "Split the motion into a part along the wall and a part perpendicular to it."), [f"Eq({cs(r, r)}, {cs(d, d)})", f"Eq({cs(r, m)}, {cs(d, m)})", f"Ne({r[0]}, {d[0]})"],
             fig=plane(x=(-lim, lim), y=(-lim, lim), paths=[[(-k*m[0], -k*m[1]), (k*m[0], k*m[1])], *arrow(st, (0, 0), .05*2*lim)], blue=[1, 2], points=[(0, 0, "O")]))


@H.kind("figure", 3, [((-3, 1), (5, 2)), ((-4, 5), (0, 3)), ((-1, 4), (5, 2))])
def _(a, b):
    m = Q(a[0]+b[0], 2)
    hf = Q(b[0]-a[0], 2)
    r = a[1]*b[1] - hf**2
    assert min((a[0]-Q(x, 10))*(b[0]-Q(x, 10)) + a[1]*b[1] for x in range(-100, 101)) == r
    x = sp.Symbol("x")
    e = sp.latex(sp.expand((a[0]-x)*(b[0]-x) + a[1]*b[1]))
    sq = "x^2" if m == 0 else f"(x {'-' if m > 0 else '+'} {rat(abs(m))})^2"
    PA, PB = ov("PA"), ov("PB")
    tail = f"{'-' if r < 0 else '+'} {rat(abs(r))}"
    return P(f"Зурагт $A$, $B$ цэгийг үзүүлжээ. $P$ цэг $x$ тэнхлэгээр хөдөлнө. ${PA} \\cdot {PB}$ скаляр үржвэрийн хамгийн бага утгыг олоорой.", f"The figure shows the points $A$ and $B$. The point $P$ moves along the $x$-axis. Find the least value of the dot product ${PA} \\cdot {PB}$.", n(r),
             [(n(0), "not-perp", ("Скаляр үржвэрийн хамгийн бага утга тэг байх албагүй. $x$-ээс хамаарсан функцийг бичээрэй.", "The least value of a dot product need not be zero. Write it as a function of $x$.")), (n(a[1]*b[1]), "arith", ("$x$ координатуудын үржвэрийг тооцоогүй байна.", "The product of the $x$-components was left out.")), (n(m if m not in (r, 0, a[1]*b[1]) else m + 2), "arith", ("Энэ нь $P$-ийн байрлалтай холбоотой тоо. Скаляр үржвэрийн утгыг асуусан.", "That is about where $P$ is. The value of the dot product is asked for.")), (n(a[1]*b[1] + hf**2), "sign", ("Бүтэн квадрат ялгахдаа тэмдэг алджээ.", "A sign was lost in completing the square."))],
             (f"$P(x,\\ 0)$ гэвэл ${PA} \\cdot {PB} = ({a[0]} - x)({b[0]} - x) + {a[1]} \\cdot {b[1]} = {e}".replace("(0 - x)", "(-x)") + (f" = {sq} {tail}" if m != 0 else "") + f"$. Хамгийн бага утга $x = {rat(m)}$ үед ${rat(r)}$.", f"With $P(x,\\ 0)$, ${PA} \\cdot {PB} = ({a[0]} - x)({b[0]} - x) + {a[1]} \\cdot {b[1]} = {e}".replace("(0 - x)", "(-x)") + (f" = {sq} {tail}" if m != 0 else "") + f"$. The least value is ${rat(r)}$, at $x = {rat(m)}$."),
             ("Скаляр үржвэрийг $P$-ийн $x$ координатаар илэрхийлбэл квадрат функц гарна.", "Written with the $x$-coordinate of $P$ the dot product is a quadratic function."), [f"Eq(({a[0]}-{S(m)})*({b[0]}-{S(m)}) + {a[1]*b[1]}, {r})", f"Eq(diff(({a[0]}-x)*({b[0]}-x), x).subs(x, {S(m)}), 0)"],
             fig=plane(x=(-6, 6), y=(-4, 8), points=[(*a, "A"), (*b, "B")]))


@H.kind("figure", 3, [(8, 5, "dot", 9), (None, 6, "ang", 12), (10, 3, "dot", -16)])
def _(a, b, k, r):
    aa = a or r
    AM, BM, AB, AD = map(ov, ("AM", "BM", "AB", "AD"))
    val = b*b - Q(aa*aa, 4)
    for f in (55, 100):
        z = {"A": (0, 0), "B": (aa, 0), "D": pol(b, f)}
        z["C"] = (aa + z["D"][0], z["D"][1])
        z["M"] = ((z["C"][0]+z["D"][0])/2, z["D"][1])
        assert same(z["M"][0]*(z["M"][0]-aa) + z["M"][1]**2, val)
    pts = {**z, "D": pol(b, 70)}
    pts["C"] = (aa + pts["D"][0], pts["D"][1])
    pts["M"] = (aa/2 + pts["D"][0], pts["D"][1])
    ident = f"{AM} \\cdot {BM} = \\left({AD} + \\frac{{1}}{{2}}{AB}\\right) \\cdot \\left({AD} - \\frac{{1}}{{2}}{AB}\\right) = AD^2 - \\frac{{1}}{{4}}AB^2"
    fg = geo_fig(pts, [polygon(*"ABCD"), seg("A", "M", color="accent"), seg("B", "M", color="accent")], show="ABCDM", height=170)
    base = ("$M$ нь $ABCD$ параллелограммын $CD$ талын дундаж цэг.", "$M$ is the midpoint of the side $CD$ of the parallelogram $ABCD$.")
    if k == "ang":
        assert val == 0
        return P(f"{base[0]} $\\angle AMB = 90^\\circ$, $AD = {b}$ бол $AB$-г олоорой.", f"{base[1]} $\\angle AMB = 90^\\circ$ and $AD = {b}$. Find $AB$.", n(r),
                 [(n(b), "arith", ("Зэргэлдээ талууд тэнцүү байх албагүй. $AM \\perp BM$ нөхцөлийг задлаарай.", "Neighbouring sides need not be equal. Expand the condition $AM \\perp BM$.")), (n(4*b), "arith", ("$AB^2 = 4AD^2$ тул $AB = 2AD$, $4AD$ биш.", "$AB^2 = 4AD^2$ gives $AB = 2AD$, not $4AD$.")), (n(Q(b, 2)), "arith", ("Харьцааг урвуугаар авчээ.", "The ratio was used upside down."))],
                 (f"${ident} = 0$. Иймд $AB = 2AD = {r}$. $A$ өнцгөөс хамаарахгүй.", f"${ident} = 0$. So $AB = 2AD = {r}$, whatever the angle $A$."),
                 (f"${AM}$ ба ${BM}$-г ${AD}$, ${AB}$-ээр илэрхийлээрэй.", f"Write ${AM}$ and ${BM}$ with ${AD}$ and ${AB}$."), [f"Eq({b}**2 - Rational({r}**2, 4), 0)"], fig=fg)
    return P(f"{base[0]} $AB = {a}$, $AD = {b}$ бол ${AM} \\cdot {BM}$ скаляр үржвэрийг олоорой.", f"{base[1]} $AB = {a}$ and $AD = {b}$. Find the dot product ${AM} \\cdot {BM}$.", n(r),
             [(n(-r), "sign", ("Хоёр квадратыг эсрэг дарааллаар хасжээ.", "The two squares were subtracted in the wrong order.")), (n(b*b - a*a), "arith", (f"$DM$ нь $AB$-ийн хагас. Квадратад $\\frac{{1}}{{4}}$ үржигдэхүүн гарна.", f"$DM$ is half of $AB$, so the square carries the factor $\\frac{{1}}{{4}}$.")), (n(b*b + Q(a*a, 4)), "arith", ("Хоёр квадратыг хасахын оронд нэмжээ.", "The two squares were added instead of subtracted.")), (n(0), "not-perp", ("$AM$ ба $BM$ перпендикуляр байх нь зөвхөн $AB = 2AD$ үед.", "$AM$ and $BM$ are perpendicular only when $AB = 2AD$."))],
             (f"${ident} = {b*b} - {a*a//4} = {r}$. $A$ өнцгөөс хамаарахгүй.", f"${ident} = {b*b} - {a*a//4} = {r}$, whatever the angle $A$."),
             (f"${AM}$ ба ${BM}$-г ${AD}$, ${AB}$-ээр илэрхийлээрэй.", f"Write ${AM}$ and ${BM}$ with ${AD}$ and ${AB}$."), [f"Eq({b}**2 - Rational({a}**2, 4), {r})"], fig=fg)


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Координат оруулахаас өмнө векторуудыг нэмж, задлах аргыг туршаарай.", "Before bringing in coordinates, try adding vectors and expanding."),
          ("Скаляр үржвэрийн хэд хэдэн санааг нэг бодлогод хослуулах.", "Combine several dot product ideas in one problem."),
          ("Аль нэг цэгийг эхлэл болгож авбал ($O$ төв, $A$ орой) бүх урт скаляр үржвэрээр илэрхийлэгдэнэ.", "Once a starting point is fixed (a centre $O$, a vertex $A$), every length can be written with dot products."))


@X_.kind("figure", 4, [(5, 6, 7, 8, 9, 13), (4, 7, 6, 5, 7, 11), (9, 5, 7, 3, 8, -48)])
def _(p, q, s, t, ac, r):
    # AB, BC, CD, DA; ac only for the drawing
    assert Q(t*t + q*q - p*p - s*s, 2) == r
    for g in (ac, ac - .7):
        x = (g*g + p*p - q*q) / (2*g)
        y = (g*g + t*t - s*s) / (2*g)
        z = {"A": (0, 0), "C": (g, 0), "B": (x, -math.sqrt(p*p - x*x)), "D": (y, math.sqrt(t*t - y*y))}
        assert same(g*(z["D"][0] - z["B"][0]), r)
    pts = z
    AC, BD, AD, AB = map(ov, ("AC", "BD", "AD", "AB"))
    return P(f"$ABCD$ дөрвөн өнцөгтийн талууд $AB = {p}$, $BC = {q}$, $CD = {s}$, $DA = {t}$. ${AC} \\cdot {BD}$ скаляр үржвэрийг олоорой.", f"The quadrilateral $ABCD$ has sides $AB = {p}$, $BC = {q}$, $CD = {s}$ and $DA = {t}$. Find the dot product ${AC} \\cdot {BD}$.", n(r),
             [(n(-r), "sign", (f"${BD} = {AD} - {AB}$. Эсрэгээр нь хасжээ.", f"${BD} = {AD} - {AB}$. It was subtracted the other way round.")), (n(2*r), "arith", ("$2$-т хуваах үлджээ.", "It still has to be divided by $2$.")), (n(0), "not-perp", ("Диагоналиуд перпендикуляр байх нь зөвхөн эсрэг талуудын квадратын нийлбэрүүд тэнцүү үед.", "The diagonals are perpendicular only when the two sums of squares of opposite sides are equal.")), (n(r + 1), "arith")],
             (f"$DC^2 = |{AC} - {AD}|^2$ тул ${AC} \\cdot {AD} = \\frac{{AC^2 + {t*t} - {s*s}}}{{2}}$. Мөн ${AC} \\cdot {AB} = \\frac{{AC^2 + {p*p} - {q*q}}}{{2}}$. Хасахад $AC^2$ хураагдаж, ${AC} \\cdot {BD} = \\frac{{{t*t} - {s*s} - {p*p} + {q*q}}}{{2}} = {r}$.", f"$DC^2 = |{AC} - {AD}|^2$, so ${AC} \\cdot {AD} = \\frac{{AC^2 + {t*t} - {s*s}}}{{2}}$. In the same way ${AC} \\cdot {AB} = \\frac{{AC^2 + {p*p} - {q*q}}}{{2}}$. On subtracting, $AC^2$ cancels and ${AC} \\cdot {BD} = \\frac{{{t*t} - {s*s} - {p*p} + {q*q}}}{{2}} = {r}$."),
             (f"${BD} = {AD} - {AB}$. ${AC} \\cdot {AD}$ ба ${AC} \\cdot {AB}$-г гурвалжны гурван талаар илэрхийлээрэй. $AC$ мэдэгдэхгүй ч болно.", f"${BD} = {AD} - {AB}$. Write ${AC} \\cdot {AD}$ and ${AC} \\cdot {AB}$ with the three sides of a triangle. $AC$ may stay unknown."), [f"Eq(Rational({t}**2 + {q}**2 - {p}**2 - {s}**2, 2), {r})"],
             fig=geo_fig(pts, [polygon(*"ABCD"), seg("A", "C", dashed=True), seg("B", "D", dashed=True)], show="ABCD", height=180))


@X_.kind("figure", 4, [(4, 6, 60, 12), (5, 8, 120, -20), (3, 2*sp.sqrt(2), 45, 6)])
def _(p, q, f, r):
    assert sp.nsimplify(p*q*sp.cos(sp.rad(f))) == r
    B1, D1 = (float(p), 0.0), pol(float(q), f)
    M = ((B1[0]+D1[0])/2, (B1[1]+D1[1])/2)
    R_ = math.dist(B1, M)
    th = math.atan2(B1[1]-M[1], B1[0]-M[0])
    fl = {60: 60, 120: 75, 45: 110}[f]
    A1 = (M[0] + R_*math.cos(th - math.radians(fl)), M[1] + R_*math.sin(th - math.radians(fl)))
    C1 = (2*M[0]-A1[0], 2*M[1]-A1[1])
    assert same(A1[0]*C1[0] + A1[1]*C1[1], r)
    pts = {"P": (0, 0), "A": A1, "B": B1, "C": C1, "D": D1}
    PA, PB, PC, PD, PO = map(ov, ("PA", "PB", "PC", "PD", "PO"))
    return P(f"$ABCD$ тэгш өнцөгтийн хавтгайд $P$ цэг авахад $PB = {ex(p)}$, $PD = {ex(q)}$, $\\angle BPD = {f}^\\circ$ байв. ${PA} \\cdot {PC}$ скаляр үржвэрийг олоорой.", f"$P$ is a point in the plane of the rectangle $ABCD$ with $PB = {ex(p)}$, $PD = {ex(q)}$ and $\\angle BPD = {f}^\\circ$. Find the dot product ${PA} \\cdot {PC}$.", n(r),
             [(n(-r), "sign"), (n(p*q), "arith", (f"Өнцгийн косинусыг үржүүлээгүй байна.", f"The cosine of the angle was left out.")), (n(sp.nsimplify(p*q*sp.sin(sp.rad(f)))) if f != 45 else n(2*r + 1), "arith", ("Косинусын оронд синус авчээ.", "The sine was used instead of the cosine.") if f != 45 else ("Тооцоонд алдаа гарсан байна.", "There is a slip in the arithmetic.")), (n(0), "not-perp", (f"$P$ нь $AC$ диаметртэй тойрог дээр байх албагүй тул $PA \\perp PC$ гэж хэлж болохгүй.", f"$P$ need not lie on the circle with diameter $AC$, so $PA \\perp PC$ is not given."))],
             (f"$O$ нь тэгш өнцөгтийн төв бол ${PA} \\cdot {PC} = ({PO} + {OA}) \\cdot ({PO} - {OA}) = PO^2 - OA^2$. Мөн ${PB} \\cdot {PD} = PO^2 - OB^2$. $OA = OB$ тул хоёр үржвэр тэнцүү: ${ex(p)} \\cdot {ex(q)} \\cdot \\cos {f}^\\circ = {r}$.", f"Let $O$ be the centre of the rectangle. ${PA} \\cdot {PC} = ({PO} + {OA}) \\cdot ({PO} - {OA}) = PO^2 - OA^2$. In the same way ${PB} \\cdot {PD} = PO^2 - OB^2$. Since $OA = OB$, the two products are equal: ${ex(p)} \\cdot {ex(q)} \\cdot \\cos {f}^\\circ = {r}$."),
             ("Тэгш өнцөгтийн төвийг $O$ гээд дөрвөн векторыг $O$-гоор дамжуулж бичээрэй.", "Let $O$ be the centre of the rectangle and write all four vectors through $O$."), [f"Eq({p}*{q}*cos({f}*pi/180), {r})"],
             fig=geo_fig(pts, [polygon(*"ABCD"), seg("P", "A", dashed=True), seg("P", "C", dashed=True), seg("P", "B", color="accent"), seg("P", "D", color="accent"), ang("P", "B", "D", right=False)], show="ABCDP", height=200))


@X_.kind("multi-step", 4, [(12, 2, 3, "sum"), (5, 3, 1, "sum"), (10, 4, 3, "op")])
def _(m, R_, d, k):
    tot = m*(R_*R_ + d*d)
    for f in (0, 17, 101):
        z = pol(d, f)
        assert same(sum((z[0]-pol(R_, 360*i/m)[0])**2 + (z[1]-pol(R_, 360*i/m)[1])**2 for i in range(m)), tot)
    An = f"A_{{{m}}}" if m > 9 else f"A_{m}"
    s = f"PA_1^2 + PA_2^2 + \\dots + P{An}^2"
    V0 = f"$A_1$, $A_2$, $\\dots$, ${An}$"
    base = (f"$O$ төвтэй зөв олон өнцөгт {V0} гэсэн ${m}$ оройтой, $OA_1 = {R_}$.", f"A regular polygon with centre $O$ has the ${m}$ vertices {V0}, and $OA_1 = {R_}$.")
    ident = f"{ov('PA_i')} = {ov('PO')} + {ov('OA_i')}"
    why = (f"${ident}$ тул $PA_i^2 = d^2 + 2{ov('PO')} \\cdot {ov('OA_i')} + {R_*R_}$, энд $d = OP$. Нэмэхэд ${ov('OA_1')} + \\dots + {ov('O' + An)} = \\vec{{0}}$ тул дунд гишүүд арилна. Нийлбэр нь ${m}(d^2 + {R_*R_})$.", f"${ident}$, so $PA_i^2 = d^2 + 2{ov('PO')} \\cdot {ov('OA_i')} + {R_*R_}$, where $d = OP$. On adding, the middle terms vanish because ${ov('OA_1')} + \\dots + {ov('O' + An)} = \\vec{{0}}$. The sum is ${m}(d^2 + {R_*R_})$.")
    if k == "sum":
        return P(f"{base[0]} $OP = {d}$ бол ${s}$ нийлбэрийг олоорой.", f"{base[1]} $OP = {d}$. Find the sum ${s}$.", n(tot),
                 [(n(m*(R_+d)**2), "arith", ("Бүх орой $P$-ээс хамгийн хол байгаа мэт тооцжээ.", "Every vertex was treated as if it were at the greatest distance from $P$.")), (n(R_*R_ + d*d), "arith", (f"Энэ бол нэг оройд ногдох дундаж. ${m}$ оройгоор үржүүлнэ.", f"That is the mean for one vertex. Multiply by the ${m}$ vertices.")), (n(m*d*d), "arith", ("Оройнуудын төвөөс алслагдсан зайг тооцоогүй байна.", "The distance of the vertices from the centre was left out.")), (n(m*R_*R_), "arith", ("$OP$-г тооцоогүй байна.", "$OP$ was left out."))],
                 (why[0] + f" ${m}({d*d} + {R_*R_}) = {tot}$.", why[1] + f" ${m}({d*d} + {R_*R_}) = {tot}$."),
                 (f"${ident}$ гэж бичээд квадратыг задлаарай.", f"Write ${ident}$ and expand the square."), [f"Eq({m}*({R_}**2 + {d}**2), {tot})", f"Abs(N(Sum(({d}-{R_}*cos(2*pi*k/{m}))**2 + ({R_}*sin(2*pi*k/{m}))**2, (k, 1, {m})).doit()) - {tot}) < 10**(-9)"])
    return P(f"{base[0]} ${s} = {tot}$ бол $OP$-г олоорой.", f"{base[1]} It is given that ${s} = {tot}$. Find $OP$.", n(d),
             [(n(d*d), "arith", ("Энэ бол $OP^2$. Язгуур гаргах үлджээ.", "That is $OP^2$. The root still has to be taken.")), (n(5), "arith", (f"$OA_1$-ийн квадратыг хасаагүй байна.", f"The square of $OA_1$ was not taken away.")), (n(1), "arith", ("Уртуудыг хасжээ. Квадратуудыг хасна.", "The lengths were subtracted. It is the squares that are subtracted.")), (n(R_), "arith", ("Энэ бол $OA_1$.", "That is $OA_1$."))],
             (why[0] + f" ${m}(d^2 + {R_*R_}) = {tot}$, $d = {d}$.", why[1] + f" ${m}(d^2 + {R_*R_}) = {tot}$, so $d = {d}$."),
             (f"${ident}$ гэж бичээд квадратыг задлаарай.", f"Write ${ident}$ and expand the square."), [f"Eq({m}*({R_}**2 + {d}**2), {tot})"])


@X_.kind("open", 4, [("lt0", 3), ("le0", 4), ("lt12", 5)])
def _(k, r):
    # equal steps do best: with m vectors the smallest gap is at most 360/m degrees
    lim = {"lt0": (90, True), "le0": (90, False), "lt12": (60, True)}[k]
    ok = lambda m: 360/m > lim[0] if lim[1] else 360/m >= lim[0]
    assert ok(r) and not ok(r + 1)
    c = {"lt0": ("дурын хоёрынх нь скаляр үржвэр сөрөг", "the dot product of any two of them is negative", "$90^\\circ$-аас их", "greater than $90^\\circ$"),
         "le0": ("дурын хоёрынх нь скаляр үржвэр эерэг биш", "the dot product of any two of them is not positive", "$90^\\circ$-аас багагүй", "at least $90^\\circ$"),
         "lt12": ("дурын хоёрынх нь скаляр үржвэр $\\frac{1}{2}$-ээс бага", "the dot product of any two of them is less than $\\frac{1}{2}$", "$60^\\circ$-аас их", "greater than $60^\\circ$")}[k]
    ste = 360 // r
    f0 = "60" if k == "lt12" else "90"
    hi = (f"${r+1}$ вектор авбал хөрш хоёрын нэг өнцөг ${rat(Q(360, r+1))}^\\circ$-аас ихгүй болж, нөхцөл биелэхгүй.", f"With ${r+1}$ vectors some neighbouring angle is at most ${rat(Q(360, r+1))}^\\circ$, and the condition fails.")
    return P(f"Хавтгайд нэг цэгээс гарсан хэдэн нэгж вектор авахад {c[0]} байжээ. Хамгийн олондоо хэдэн вектор авч болох вэ?", f"Some unit vectors in the plane start at one point, and {c[1]}. What is the greatest possible number of vectors?", n(r),
             [(n(r + 1), "count", hi), (n(r - 1), "count", (f"Нэгийг нэмж болно: ${r}$ векторыг ижил өнцгөөр тарааж үзээрэй.", f"One more is possible: spread ${r}$ vectors at equal angles.")), (n(r + 3), "count", (f"Хөрш хоёр векторын өнцөг {c[2]} байх ёстой. Өнцгүүдийн нийлбэр $360^\\circ$.", f"Neighbouring vectors must make an angle {'of ' if k == 'le0' else ''}{c[3]}. These angles add up to $360^\\circ$."))],
             (f"Нөхцөл ёсоор дурын хоёрын хоорондох өнцөг {c[2]}. Хөрш өнцгүүдийн нийлбэр $360^\\circ$ тул {W(r, 'abl')} олон байж чадахгүй. ${r}$ векторыг ${ste}^\\circ$ зайтай байрлуулбал нөхцөл биелнэ.", f"The condition says that the angle between any two is {c[3]}. The neighbouring angles add up to $360^\\circ$, so there cannot be more than ${r}$. With ${r}$ vectors ${ste}^\\circ$ apart the condition holds."),
             ("Нөхцөлийг өнцгөөр илэрхийлээд бүтэн эргэлт $360^\\circ$ гэдгийг хэрэглээрэй.", "Turn the condition into angles and use the full turn of $360^\\circ$."),
             [f"Rational(360, {r}) {'>' if lim[1] else '>='} {lim[0]}", f"Rational(360, {r+1}) {'<=' if lim[1] else '<'} {lim[0]}"])


@X_.kind("multi-step", 4, [((1, 2, 3), 14), ((2, 3, sp.sqrt(5)), 18), ((1, 2, 2, 4), 25)])
def _(L, r):
    N_ = 2**len(L)
    nm = ["\\vec{a}", "\\vec{b}", "\\vec{c}", "\\vec{d}"][:len(L)]
    vs = [(float(l)*math.cos(1.3*i + .4), float(l)*math.sin(1.3*i + .4)) for i, l in enumerate(L)]
    t = sum(sum(s*p[0] for s, p in zip(S_, vs))**2 + sum(s*p[1] for s, p in zip(S_, vs))**2 for S_ in itertools.product((1, -1), repeat=len(L)))
    assert same(t/N_, r)
    ln_ = ", ".join(f"$|{x}| = {ex(l)}$" for x, l in zip(nm, L))
    sm = "\\pm " + " \\pm ".join(nm)
    sq = " + ".join(f"{ex(sp.nsimplify(l*l))}" for l in L)
    s1 = int(sum(L)) if all(sp.nsimplify(l).is_Integer for l in L) else None
    return P(f"{ln_}. Тэдний хоорондох өнцгүүд мэдэгдэхгүй. ${sm}$ илэрхийллийн тэмдгүүдийг бүх боломжоор авбал ${N_}$ вектор гарна. Энэ ${N_}$ векторын уртын квадратуудын арифметик дунджийг олоорой.", f"{ln_}. The angles between these vectors are not known. Taking the signs in ${sm}$ in all possible ways gives ${N_}$ vectors. Find the mean of the squares of the lengths of these ${N_}$ vectors.", n(r),
             [(n(r*N_), "arith", (f"Энэ бол квадратуудын нийлбэр. ${N_}$-д хуваах үлджээ.".replace(f"${N_}$-д", W(N_, "dat")), f"That is the sum of the squares. It still has to be divided by ${N_}$.")), (n(s1**2 if s1 else 2*r), "arith", ("Энэ нь бүх вектор нэг чиглэлтэй байх үеийн хамгийн их квадрат." if s1 else "Уртын квадрат бүрийг хоёр удаа тоолжээ.", "That is the greatest square, when all the vectors point one way." if s1 else "Each square was counted twice.")), (n(0), "arith", ("Векторуудын нийлбэр тэг ч уртын квадратууд сөрөг биш.", "The vectors add up to zero, but the squares of their lengths are not negative.")), (n(sp.sqrt(r) if s1 != 5 and sp.sqrt(r) != r else r + 1), "arith", ("Язгуур гаргах шаардлагагүй. Квадратуудын дунджийг асуусан.", "No root is needed. The mean of the squares is asked for."))],
             (f"Квадратыг задлахад $2{nm[0]} \\cdot {nm[1]}$ мэтийн гишүүн бүр тал тохиолдолд нэмэх, талд нь хасах тэмдэгтэй тул нийлбэрт арилна. Дундаж нь ${sq} = {r}$.", f"When the squares are expanded, every term such as $2{nm[0]} \\cdot {nm[1]}$ has a plus sign in half of the cases and a minus sign in the other half, so it cancels in the total. The mean is ${sq} = {r}$."),
             (f"Эхлээд хоёр векторын хувьд үзээрэй: $|{nm[0]} + {nm[1]}|^2 + |{nm[0]} - {nm[1]}|^2$ хэд вэ?", f"Try two vectors first: what is $|{nm[0]} + {nm[1]}|^2 + |{nm[0]} - {nm[1]}|^2$?"), [f"Eq({' + '.join(f'({l})**2' for l in L)}, {r})"])


PARTS = [A, B, C, D, E_, F_, G, H, X_]
