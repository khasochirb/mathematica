# -*- coding: utf-8 -*-
"""Vectors and Matrices · Transformation matrices.

Skill: read a 2x2 matrix as a machine that moves the whole plane, from where
(1, 0) and (0, 1) go; write, compose and recognise reflections, rotations,
enlargements and (with a third coordinate) translations.
What goes wrong: rows read as destinations; a product written in reading order;
a centre other than the origin forgotten; determinant 1 taken for a rotation;
area scaled by k instead of k^2.
Can do it: find the matrix from any two images or from a picture, say what a
chain of moves amounts to, and use lengths, areas and points or lines that stay
to find an unknown entry.
"""
import itertools
import math
import re

import sympy as sp

import bank_kit as _bk
import vector_kit as _vk
from bank_kit import WHY, P, Part, Q, W, geo_fig, lin, note, rat, seg, table
from vector_kit import ex, garrow, mat, vc

UNIT, PREFIX = "transformation-matrices", "vec-tr"
TITLE = ("Хувиргалтын матриц", "Transformation Matrices")
BLURB = ("Матрицыг хоёр цэгийн дүрсээс унших, тэгш хэм, эргүүлэлт, гомотет, параллель зөөлтийг матрицаар бичих, дараалсан хувиргалт, хувиргалтыг таних, байрандаа үлдэх цэг ба шулуун.",
         "Reading a matrix from the images of two points, reflections, rotations, enlargements and translations as matrices, one transformation after another, naming a transformation, points and lines that stay in place.")
MASTERY = {
    "skill": ("Матрицыг $(1,\\ 0)$ ба $(0,\\ 1)$ цэгийн дүрсээр уншиж, хувиргалтыг матрицаар бичиж, дараалуулж, таньна.",
              "Read a matrix through the images of $(1,\\ 0)$ and $(0,\\ 1)$, and write, compose and recognise transformations as matrices."),
    "mistakes": [
        ("Матрицын мөрүүдийг $(1,\\ 0)$ ба $(0,\\ 1)$ цэгийн дүрс гэж унших.", "Reading the rows of the matrix as the images of $(1,\\ 0)$ and $(0,\\ 1)$."),
        ("Дараалсан хувиргалтын матрицуудыг унших дарааллаар нь үржүүлэх.", "Multiplying the matrices of a chain of transformations in reading order."),
        ("Төв нь координатын эх биш үед координатуудыг шууд үржүүлэх.", "Multiplying the coordinates directly when the centre is not the origin."),
        ("Тодорхойлогч нь $1$ матриц бүрийг эргүүлэлт гэх.", "Calling every matrix with determinant $1$ a rotation."),
        ("Гомотетод талбайг $k^2$ биш $k$ дахин өөрчлөх.", "Changing the area by $k$ instead of $k^2$ in an enlargement."),
    ],
    "canDo": ("Зургаас, хоёр цэгийн дүрсээс эсвэл шинж чанараас матрицыг олж, дараалсан хувиргалтыг нэг хувиргалтаар сольж, байрандаа үлдэх цэг, шулуун, дүрсийг тодорхойлно.",
              "Find the matrix from a picture, from two images or from a property, replace a chain of transformations by one, and find the points, lines and figures that stay in place."),
}
WHY.update({
    "rows": ("Дүрсүүдийг матрицын мөр болгож бичжээ. Дүрс нь багана болно.", "The images were written as rows of the matrix. An image is a column."),
    "cols-swapped": ("Хоёр багана байраа сольжээ. Эхний багана нь $(1,\\ 0)$ цэгийн дүрс.", "The two columns are swapped. The first column is the image of $(1,\\ 0)$."),
    "xy-swapped": ("Дүрс бүрийн $x$ ба $y$ координатыг сольжээ.", "The $x$- and $y$-coordinates of each image were swapped."),
    "swap": ("Координатуудын байрыг сольжээ.", "The two coordinates are swapped."),
    "sign": ("Тэмдэг алдагджээ. Хариугаа буцааж орлуулж шалгаарай.", "A sign was lost. Put your answer back and check."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "order": ("Үржвэрийг эсрэг дарааллаар бодсон байна. Эхний хувиргалтын матриц баруун талд зогсоно.", "The product was taken in the other order. The matrix of the first transformation stands on the right."),
    "missing": ("Нэг хариуг орхижээ.", "One of the answers is missing."),
    "example": ("Нэг хоёр энгийн матриц дээр шалгаарай.", "Test it on one or two simple matrices."),
    "count": ("Тооллого буруу байна. Нэг бүрчлэн жагсаагаарай.", "The count is wrong. List them one by one."),
})
r2, r3 = sp.sqrt(2), sp.sqrt(3)
D = "^\\circ"
CCW = ("цагийн зүүний эсрэг ", " counterclockwise")


# --- helpers ----------------------------------------------------------------
def _plain(o):
    """A figure with ordinary numbers in place of sympy ones."""
    if isinstance(o, dict):
        return {k: _plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_plain(v) for v in o]
    if isinstance(o, sp.Basic):
        return int(o) if o.is_Integer else round(float(o), 4)
    return o


def _native(f):
    return lambda *a, **k: _plain(f(*a, **k))


plane, basis, images, vectors = (_native(f) for f in (_bk.plane, _vk.basis, _vk.images, _vk.vectors))


def n(v):
    return f"${ex(v)}$"


def surd(e):
    """a + b sqrt(3) with the plain part first."""
    e = sp.expand(e)
    a, b = e.coeff(r3, 0), e.coeff(r3, 1)
    if not a or not b:
        return sp.latex(e)
    return f"{sp.latex(a)} {'-' if b < 0 else '+'} {sp.latex(abs(b) * r3)}"


def pr(*p):
    return f"${vc(*p)}$"


def mk(M):
    return f"${mat(*M)}$"


def act(M, p):
    return tuple(sp.simplify(sum(sp.sympify(a) * b for a, b in zip(row, p))) for row in M)


def mm(A, B):
    return tuple(tuple(sp.simplify(sum(sp.sympify(A[i][k]) * B[k][j] for k in (0, 1))) for j in (0, 1)) for i in (0, 1))


def tr(M):
    return ((M[0][0], M[1][0]), (M[0][1], M[1][1]))


def cs(M):
    return ((M[0][1], M[0][0]), (M[1][1], M[1][0]))


def rs(M):
    return (M[1], M[0])


def neg(M):
    return tuple(tuple(-sp.sympify(a) for a in r) for r in M)


def cols(p, q):
    return ((p[0], q[0]), (p[1], q[1]))


def det(M):
    return sp.simplify(sp.sympify(M[0][0]) * M[1][1] - sp.sympify(M[0][1]) * M[1][0])


def rot(d):
    c, s_ = sp.cos(sp.pi * d / 180), sp.sin(sp.pi * d / 180)
    return ((c, -s_), (s_, c))


def s(v):
    return "(" + sp.sstr(sp.sympify(v), sympy_integers=True) + ")"


def ck(M, p, q):
    """Check strings: M sends p to q."""
    return [f"Eq({s(M[i][0])}*{s(p[0])} + {s(M[i][1])}*{s(p[1])}, {s(q[i])})" for i in (0, 1)]


def b_(v):
    """A factor or summand, in brackets when negative."""
    v = ex(v)
    return v if not v.startswith("-") else f"\\left({v}\\right)" if "frac" in v else f"({v})"


def ap(M, p):
    """The two coordinates of the image written out."""
    q = act(M, p)
    f = lambda r, v: f"{ex(r[0])} \\cdot {b_(p[0])} + {b_(r[1])} \\cdot {b_(p[1])} = {ex(v)}"
    return f"$x' = {f(M[0], q[0])}$, $y' = {f(M[1], q[1])}$"


def hom(M, a, b):
    """A 3x3 homogeneous matrix without dollars."""
    return mat((*M[0], a), (*M[1], b), (0, 0, 1))


def ln(m, b=0):
    return f"$y = {lin(m, b)}$"


I2, FX, FY, FD, FA = ((1, 0), (0, 1)), ((1, 0), (0, -1)), ((-1, 0), (0, 1)), ((0, 1), (1, 0)), ((0, -1), (-1, 0))
R90, R180, R270 = ((0, -1), (1, 0)), ((-1, 0), (0, -1)), ((0, 1), (-1, 0))
EIGHT = {FX: ("$x$ тэнхлэгийн хувьд тэгш хэм", "the reflection in the $x$-axis"), FY: ("$y$ тэнхлэгийн хувьд тэгш хэм", "the reflection in the $y$-axis"),
         FD: ("$y = x$ шулууны хувьд тэгш хэм", "the reflection in the line $y = x$"), FA: ("$y = -x$ шулууны хувьд тэгш хэм", "the reflection in the line $y = -x$"),
         R90: (f"цагийн зүүний эсрэг $90{D}$-ын эргүүлэлт", f"the rotation through $90{D}$ counterclockwise"), R180: (f"$180{D}$-ын эргүүлэлт", f"the rotation through $180{D}$"),
         R270: (f"цагийн зүүний дагуу $90{D}$-ын эргүүлэлт", f"the rotation through $90{D}$ clockwise"), I2: ("байранд нь үлдээх хувиргалт", "the transformation that moves nothing")}
DO = {FX: ("$x$ тэнхлэгийн хувьд тэгш хэмтэй хувиргав", "reflected in the $x$-axis"), FD: ("$y = x$ шулууны хувьд тэгш хэмтэй хувиргав", "reflected in the line $y = x$"),
      R90: (f"координатын эхийг тойруулан цагийн зүүний эсрэг $90{D}$-аар эргүүлэв", f"rotated $90{D}$ counterclockwise about the origin")}


def named(M):
    return (f"Энэ матриц нь {EIGHT[M][0]}. Дүрсийн нэг оройг үржүүлж шалгаарай.", f"This matrix is {EIGHT[M][1]}. Multiply it by one corner of the figure and check.")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр цэгээс матриц руу", "From two points to the matrix"),
         ("Матрицын эхний багана нь $(1,\\ 0)$, хоёр дахь багана нь $(0,\\ 1)$ цэгийн дүрс. Энэ хоёр цэг бусад бүх цэгийг тодорхойлно.", "The first column of the matrix is the image of $(1,\\ 0)$ and the second is the image of $(0,\\ 1)$. These two points decide where every other point goes."),
         ("Матрицыг хоёр цэгийн дүрсээр уншиж, бусад цэгийн дүрсийг олох.", "Read a matrix through the images of two points and find the images of others."),
         ("$(x,\\ y) = x \\cdot (1,\\ 0) + y \\cdot (0,\\ 1)$ тул дүрс нь эхний баганыг $x$ удаа, хоёр дахь баганыг $y$ удаа авсан нийлбэр.", "Since $(x,\\ y) = x \\cdot (1,\\ 0) + y \\cdot (0,\\ 1)$, the image is $x$ times the first column plus $y$ times the second."))


@A.kind("figure", 1, [(((2, -1), (1, 3)),), (((-1, 3), (2, 1)),), (((0, -2), (-3, 1)),)])
def _(M):
    a, b = act(M, (1, 0)), act(M, (0, 1))
    return P("Зурагт улбар шар вектор нь $(1,\\ 0)$ цэгийн дүрсийг, цэнхэр вектор нь $(0,\\ 1)$ цэгийн дүрсийг заана. Хувиргалтын матрицыг бичээрэй.", "In the figure the orange vector points to the image of $(1,\\ 0)$ and the blue vector to the image of $(0,\\ 1)$. Write the matrix of the transformation.",
             mk(M), [(mk(tr(M)), "rows"), (mk(cs(M)), "cols-swapped"), (mk(rs(M)), "xy-swapped")],
             (f"$(1,\\ 0)$ цэгийн дүрс {pr(*a)} эхний багана, $(0,\\ 1)$ цэгийн дүрс {pr(*b)} хоёр дахь багана болно: {mk(M)}.", f"The image {pr(*a)} of $(1,\\ 0)$ is the first column and the image {pr(*b)} of $(0,\\ 1)$ is the second: {mk(M)}."),
             ("Улбар шар векторын төгсгөлийн координат матрицын хаана бичигдэх вэ?", "Where in the matrix do the coordinates of the end of the orange vector go?"),
             ck(M, (1, 0), a) + ck(M, (0, 1), b), fig=basis(M, (-4, 4), (-4, 4)))


RULES = {  # rule: is there a matrix, the matrix or the reason
    "(y,\\ 3x)": ((0, 1), (3, 0)), "(x - y,\\ 0)": ((1, -1), (0, 0)), "(2x,\\ 2y)": ((2, 0), (0, 2)), "(-x,\\ y)": FY, "(x + y,\\ x - y)": ((1, 1), (1, -1)), "(0,\\ 2x)": ((0, 0), (2, 0)),
    "(y,\\ y)": ((0, 1), (0, 1)), "(3y,\\ x)": ((0, 3), (1, 0)), "(x - 4y,\\ 2y)": ((1, -4), (0, 2)), "(x + 1,\\ y)": None, "(xy,\\ y)": None, "(x + 3,\\ y)": None, "(x + 2,\\ y + 2)": None, "(x^2,\\ y)": None, "(x,\\ xy)": None}


@A.kind("compare", 2, [
    (["(y,\\ 3x)", "(x + 1,\\ y)", "(x - y,\\ 0)", "(xy,\\ y)", "(2x,\\ 2y)"], 1),
    (["(-x,\\ y)", "(x + y,\\ x - y)", "(x + 3,\\ y)", "(0,\\ 2x)", "(y,\\ y)"], 2),
    (["(3y,\\ x)", "(x + 2,\\ y + 2)", "(x^2,\\ y)", "(x - 4y,\\ 2y)", "(x,\\ xy)"], 1)])
def _(L, z):
    x, y = sp.symbols("x y")
    val = lambda r: [sp.expand(sp.sympify(re.sub(r"(\d)([xy])", r"\1*\2", u).replace("xy", "x*y").replace("^", "**"))) for u in r[1:-1].split(",\\ ")]
    linear = lambda e: all(v.subs({x: 0, y: 0}) == 0 and all(sp.degree(v, w) < 2 for w in (x, y) if v.has(w)) and sp.diff(v, x, y) == 0 for v in e)
    yes, no = [r for r in L if RULES[r]], [r for r in L if not RULES[r]]
    assert all(linear(val(r)) and tuple(sp.expand(u) for u in act(RULES[r], (x, y))) == tuple(val(r)) for r in yes) and not any(linear(val(r)) for r in no)
    shift = [r for r in no if val(r)[0].subs({x: 0, y: 0}) != 0]
    bad = [r for r in no if r not in shift]
    k = len(yes)
    assert len(shift) == 1 and sum("0" in r or r == "(y,\\ y)" for r in yes) in (0, z)
    T = [table(h, [[f"${i}$", f"${r}$"] for i, r in enumerate(L, 1)]) for h in (["Дүрэм", "$(x,\\ y)$ цэгийн дүрс"], ["Rule", "Image of $(x,\\ y)$"])]
    ms = [f"${r}$: {mk(RULES[r])}" for r in yes]
    w = [(n(k + 1), "count", ("$(0,\\ 0)$ цэгийг шалгаарай. Матриц түүнийг үргэлж байранд нь үлдээнэ, харин параллель зөөлт хөдөлгөнө.", "Check the point $(0,\\ 0)$. A matrix always leaves it in place, but a translation moves it.")),
         (n(k - 1), "count", ("Нэг дүрмийг орхижээ. Матрицад $0$ элемент байж болно.", "One rule was missed. A matrix may have entries equal to $0$.")), (n(len(L)), "count", ("Бүх дүрмийг тоолжээ. $(0,\\ 0)$ цэгийн дүрсийг дүрэм бүрд шалгаарай.", "All the rules were counted. Check the image of $(0,\\ 0)$ under each rule."))]
    if k + 1 == len(L):
        w[2] = (n(k - 2), "count", ("Хоёр дүрмийг орхижээ. $x$ ба $y$-ийн коэффициент $0$ байж болно.", "Two rules were missed. The coefficients of $x$ and $y$ may be $0$."))
    trm = ", ".join("$x^2$" if "^" in r else "$xy$" for r in bad)
    pw = (f" ${bad[0]}$ дүрэмд" if len(bad) == 1 else f" {' ба '.join(f'${r}$' for r in bad)} дүрмүүдэд", f" In {' and '.join(f'${r}$' for r in bad)}") if bad else ("", "")
    pw = (pw[0] + f" {trm} гишүүн байгаа тул мөн болохгүй.", pw[1] + f" there {'is a term' if len(bad) == 1 else 'are terms'} {trm}, so no matrix gives {'that' if len(bad) == 1 else 'them'} either.") if bad else pw
    return P(f"Хүснэгтэд хавтгайн цэгийг хувиргах таван дүрэм өгчээ. Тэдгээрээс хэдийг нь $2 \\times 2$ матрицаар бичиж болох вэ?{T[0]}", f"The table gives five rules that move the points of the plane. How many of them can be written with a $2 \\times 2$ matrix?{T[1]}",
             n(k), w,
             (f"Матриц дүрсийн координат бүрийг $ax + by$ хэлбэртэй өгнө. Ийм дүрэм ба матрицууд нь: {', '.join(ms)}. ${shift[0]}$ дүрэм $(0,\\ 0)$ цэгийг хөдөлгөдөг тул матрицаар бичигдэхгүй.{pw[0]} Нийт ${k}$.", f"A matrix makes each coordinate of the image a sum $ax + by$. The rules of this kind and their matrices are {', '.join(ms)}. The rule ${shift[0]}$ moves the point $(0,\\ 0)$, so no matrix gives it.{pw[1]} That makes ${k}$."),
             ("Матрицаар хувиргахад дүрсийн координат бүр $x$ ба $y$-ээр хэрхэн илэрхийлэгддэг вэ? $(0,\\ 0)$ цэг хаана очих вэ?", "How is each coordinate of the image written in $x$ and $y$ when a matrix is used? Where does $(0,\\ 0)$ go?"),
             [c for r in yes for c in ck(RULES[r], (2, 5), [v.subs({x: 2, y: 5}) for v in val(r)])] + [f"Eq({len(yes)} + {len(no)}, {len(L)})"])


def _fits(rows):
    a, b, c, d = sp.symbols("a b c d")
    return sp.linsolve([e for (x, y), (u, v) in rows for e in (a*x + b*y - u, c*x + d*y - v)], [a, b, c, d]) != sp.S.EmptySet


@A.kind("find-the-mistake", 2, [(((2, -1), (1, 3)), [(1, 0), (0, 1), (1, 1), (2, 1)], 3, (3, 6)), (((1, 2), (-3, 1)), [(1, 0), (1, 2), (1, 1), (0, 1)], 1, (4, -1)), (((-1, 4), (2, 1)), [(1, 0), (2, 1), (0, 1), (1, -1)], 2, (4, 2))])
def _(M, ps, w, shown):
    rows = [(p, act(M, p)) for p in ps]
    good, p = rows[w][1], ps[w]
    rows[w] = (p, shown)
    assert [i for i in range(4) if _fits(rows[:i] + rows[i + 1:])] == [w] and not _fits(rows)
    o = (w + 1) % 4
    T = [table(h, [[pr(*a), pr(*b)] for a, b in rows]) for h in (["Цэг", "Дүрс"], ["Point", "Image"])]
    e1, e2 = act(M, (1, 0)), act(M, (0, 1))
    how, line = {(2, 1): ("(2,\\ 1) = 2 \\cdot (1,\\ 0) + (0,\\ 1)", f"2 \\cdot {vc(*e1)} + {vc(*e2)}"), (1, 2): ("(1,\\ 2) = (1,\\ 0) + 2 \\cdot (0,\\ 1)", f"{vc(*e1)} + 2 \\cdot {vc(*e2)}"),
                 (0, 1): ("(0,\\ 1) = (2,\\ 1) - 2 \\cdot (1,\\ 0)", f"{vc(*act(M, (2, 1)))} - 2 \\cdot {vc(*e1)}")}[p]
    line += f" = {vc(*good)}"
    return P(f"Хүснэгтэд нэг $2 \\times 2$ матрицаар хувиргасан дөрвөн цэгийн дүрсийг бичжээ. Яг нэг дүрс буруу. Тэр цэгийн зөв дүрсийг бичээрэй.{T[0]}", f"The table gives the images of four points under one $2 \\times 2$ matrix. Exactly one image is wrong. Write the correct image of that point.{T[1]}",
             pr(*good), [(pr(*shown), "arith", ("Энэ бол хүснэгтэд бичсэн буруу дүрс өөрөө.", "That is the wrong image itself, as printed in the table.")), (pr(*rs(good)), "swap"), (pr(*rows[o][1]), "arith", (f"Энэ бол {pr(*rows[o][0])} цэгийн дүрс. Тэр мөр бусадтайгаа нийцэж байна.", f"That is the image of {pr(*rows[o][0])}. That row agrees with the others."))],
             (f"Бусад гурван мөр хоорондоо нийцнэ. ${how}$ тул дүрс нь ${line}$ байх ёстой, харин хүснэгтэд {pr(*shown)} гэжээ.", f"The other three rows agree with each other. Since ${how}$, the image must be ${line}$, but the table says {pr(*shown)}."),
             ("Нэг цэгийг бусад цэгийн нийлбэр, ялгавраар илэрхийлээрэй. Дүрсүүд нь мөн тийм холбоотой байна.", "Write one point as a sum or difference of the others. The images are related in the same way."),
             ck(M, p, good) + [f"Ne({s(good[0])}*100 + {s(good[1])}, {s(shown[0])}*100 + {s(shown[1])})"])


@A.kind("compare", 2, [
    ((2, 3), (7, -1), [(4, 6), (3, 2), (-2, -3), (1, Q(3, 2)), (0, 0), (2, -3)]),
    ((3, -1), (2, 5), [(-6, 2), (3, 1), (-1, 3), (0, 0), (9, -3)]),
    ((4, 2), (-6, 1), [(2, 1), (4, 6), (2, 4), (-4, -2), (0, 1), (5, 3)])])
def _(p, q, L):
    a, b, c, d = sp.symbols("a b c d")
    base = [a*p[0] + b*p[1] - q[0], c*p[0] + d*p[1] - q[1]]
    so = sp.solve(base, [a, c], dict=True)[0]
    known = [r for r in L if not any(sp.expand((u*r[0] + v*r[1]).subs(so)).free_symbols for u, v in ((a, b), (c, d)))]
    t = [Q(r[1], p[1]) for r in known]
    assert known == [r for r in L if r[0]*p[1] == r[1]*p[0]] and all((v*p[0], v*p[1]) == r for v, r in zip(t, known))
    k, seq = len(known), ", ".join(pr(*r) for r in L)
    im = ", ".join(f"{pr(*r)} $\\to$ {pr(v*q[0], v*q[1])}" for v, r in zip(t, known))
    z = (0, 0) in known
    w = [(n(k - 1), "count", ("$(0,\\ 0)$ цэгийг орхижээ. Матриц түүнийг үргэлж байранд нь үлдээнэ.", "The point $(0,\\ 0)$ was missed. A matrix always leaves it in place.") if z else ("Нэг цэгийг орхижээ. Коэффициент сөрөг эсвэл бутархай байж болно.", "One point was missed. The factor may be negative or a fraction.")),
         (n(k + 1), "count", ("$P$-тэй төстэй боловч $P$-ийн үржвэр биш цэгийг тоолжээ. Хоёр координат ижил тоогоор үржигдэх ёстой.", "A point was counted that looks like $P$ but is not a multiple of $P$. Both coordinates must be multiplied by the same number.")),
         (n(len(L)), "count", ("Бүх цэгийг тоолжээ. Нэг цэгийн дүрс бүх матрицыг тодорхойлохгүй, хоёр цэг хэрэгтэй.", "All the points were counted. One image does not decide the whole matrix. Two are needed."))]
    return P(f"$2 \\times 2$ матрицын тухай зөвхөн нэг зүйл мэдэгдэж байна: тэр $P{vc(*p)}$ цэгийг $P'{vc(*q)}$ цэгт шилжүүлнэ. {seq} цэгүүдээс хэдийнх нь дүрсийг зөвхөн үүгээр олж болох вэ?", f"Only one thing is known about a $2 \\times 2$ matrix: it takes the point $P{vc(*p)}$ to $P'{vc(*q)}$. For how many of the points {seq} can the image be found from this alone?",
             n(k), w,
             (f"$P$-г $t$ тоогоор үржүүлбэл дүрс нь мөн $t$ тоогоор үржигдэнэ. Иймд $P$-ийн үржвэр болох цэгүүдийн дүрс мэдэгдэнэ: {im}. Бусад цэг $P$-ийн үржвэр биш тул матрицаас хамаарч өөр өөр газар очиж болно. Нийт ${k}$.", f"When $P$ is multiplied by a number $t$, the image is multiplied by $t$ too. So the images of the multiples of $P$ are known: {im}. The other points are not multiples of $P$, and different matrices can take them to different places. That makes ${k}$."),
             ("$2P$ цэгийн дүрсийг олж чадах уу? Өөр ямар цэгийн дүрс ингэж олдох вэ?", "Can you find the image of the point $2P$? Which other images can be found in this way?"),
             [f"Eq({s(r[0])}*({p[1]}), {s(r[1])}*({p[0]}))" for r in known] + [f"Ne({s(r[0])}*({p[1]}), {s(r[1])}*({p[0]}))" for r in L if r not in known])


@A.kind("figure", 2, [((-4, 5), (5, -1), 1, 2), ((-5, -3), (3, 5), 3, 1), ((5, 4), (-5, -1), 2, 3)])
def _(a, b, m, k):
    f = lambda t: tuple(Q(a[i]) + t * (b[i] - a[i]) for i in (0, 1))
    c, bad, mid = f(Q(m, m + k)), f(Q(k, m + k)), f(Q(1, 2))
    part = (c[0] - a[0], c[1] - a[1])
    return P(f"$AB$ хэрчим дээрх $C$ цэгийн хувьд $AC : CB = {m} : {k}$. Матрицаар хувиргахад $A$, $B$ цэгүүд зурагт өгсөн $A'$, $B'$ цэгт шилжив. $C$ цэгийн дүрс $C'$-ийн координатыг бичээрэй.", f"The point $C$ on the segment $AB$ satisfies $AC : CB = {m} : {k}$. A matrix moves $A$ and $B$ to the points $A'$ and $B'$ in the figure. Write the coordinates of the image $C'$ of $C$.",
             pr(*c), [(pr(*bad), "swap", ("Харьцааг $B'$ цэгээс эхэлж тоолжээ.", "The ratio was counted from $B'$.")), (pr(*mid), "arith", ("Энэ бол $A'B'$ хэрчмийн дундаж цэг.", "That is the midpoint of $A'B'$.")), (pr(*part), "arith", ("Энэ бол $\\overrightarrow{A'C'}$ вектор. Түүнийг $A'$ цэг дээр нэмээгүй байна.", "That is the vector $\\overrightarrow{A'C'}$. It was not added to the point $A'$."))],
             (f"Матриц хэрчмийг хэрчимд шилжүүлж, хэрчим дээрх харьцааг хадгална. Иймд $A'C' : C'B' = {m} : {k}$. $\\overrightarrow{{A'B'}} = {vc(b[0]-a[0], b[1]-a[1])}$, түүний $\\frac{{{m}}}{{{m + k}}}$ хэсгийг $A'{vc(*a)}$ дээр нэмбэл {pr(*c)}.", f"A matrix takes a segment to a segment and keeps ratios along it, so $A'C' : C'B' = {m} : {k}$. $\\overrightarrow{{A'B'}} = {vc(b[0]-a[0], b[1]-a[1])}$. Adding $\\frac{{{m}}}{{{m + k}}}$ of it to $A'{vc(*a)}$ gives {pr(*c)}."),
             ("Матрицыг мэдэх шаардлагагүй. $C$-г $A$ ба $B$-ээр илэрхийлбэл дүрсүүд нь мөн тийм холбоотой.", "The matrix is not needed. Write $C$ through $A$ and $B$: the images are related in the same way."),
             [f"Eq({k}*({s(c[i])} - ({a[i]})), {m}*({b[i]} - {s(c[i])}))" for i in (0, 1)],
             fig=plane(points=[(*a, "A'"), (*b, "B'")], paths=[[a, b]]))


FREQ = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}
ASK = ("Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", "How often is this true? Answer always, sometimes or never.")
FLAT = ((1, 0), (0, 0))


def freq(key, st, fb, why, hint, extra):
    """fb: feedback for the two other words, in the order A, S, N."""
    w = [(FREQ[k], "example", f) for k, f in zip([k for k in "ASN" if k != key], fb)]
    return P(f"{st[0]} {ASK[0]}", f"{st[1]} {ASK[1]}", FREQ[key], w + [extra], why, hint, None)


@A.kind("explain", 2, [
    ("S", ("$M$ нь $2 \\times 2$ матриц. «$M$ матрицаар хувиргахад хоёр өөр цэг нэг цэг дээр буудаг.»", "$M$ is a $2 \\times 2$ matrix. “When $M$ moves the plane, two different points land on the same point.”"),
     [("Нэгж матриц цэг бүрийг байранд нь үлдээнэ. Тэр үед хоёр өөр цэг нийлэхгүй.", "The identity matrix leaves every point where it is. Then no two points meet."), (f"{mk(FLAT)} матрицыг $(2,\\ 1)$ ба $(2,\\ 5)$ цэгт хэрэглээд үзээрэй.", f"Try the matrix {mk(FLAT)} on the points $(2,\\ 1)$ and $(2,\\ 5)$.")],
     (f"{mk(FLAT)} матриц $(2,\\ 1)$ ба $(2,\\ 5)$ цэгийг хоёуланг нь $(2,\\ 0)$ цэгт буулгана. Харин нэгж матриц юуг ч нийлүүлэхгүй. Иймд заримдаа үнэн.", f"The matrix {mk(FLAT)} sends both $(2,\\ 1)$ and $(2,\\ 5)$ to $(2,\\ 0)$. The identity matrix brings no points together. So it is sometimes true."),
     ("Тодорхойлогч нь $0$ байх матрицыг ч, $0$ биш байх матрицыг ч туршаарай.", "Try a matrix with determinant $0$ and one whose determinant is not $0$."),
     (("зөвхөн нэгж матрицын хувьд", "only for the identity matrix"), "example", ("Нэгж матриц цэгүүдийг нийлүүлэхгүй. Бусад матрицыг туршаарай.", "The identity matrix brings no points together. Try other matrices."))),
    ("N", ("$M$ нь $2 \\times 2$ матриц. «$M$ матрицаар хувиргахад $(1,\\ 0)$ ба $(0,\\ 1)$ цэг байрандаа үлдэж, өөр нэг цэг байрнаасаа хөдөлнө.»", "$M$ is a $2 \\times 2$ matrix. “When $M$ moves the plane, $(1,\\ 0)$ and $(0,\\ 1)$ stay in place and some other point moves.”"),
     [("Хоёр багана нь $(1,\\ 0)$, $(0,\\ 1)$ бол ямар матриц гарахыг бичээд үзээрэй.", "Write the matrix whose columns are $(1,\\ 0)$ and $(0,\\ 1)$ and look at it."), ("Хоёр цэг байрандаа үлдэх матриц нэг л байна. Түүгээр $(x,\\ y)$ хаана очихыг бодоорой.", "Only one matrix leaves both points in place. Work out where it sends $(x,\\ y)$.")],
     ("Хоёр багана нь $(1,\\ 0)$ ба $(0,\\ 1)$ бол $M$ нь нэгж матриц. Тэр бүх $(x,\\ y)$ цэгийг байранд нь үлдээнэ. Иймд хэзээ ч үнэн биш.", "If the columns are $(1,\\ 0)$ and $(0,\\ 1)$, then $M$ is the identity matrix. It leaves every point $(x,\\ y)$ in place. So it is never true."),
     ("$(1,\\ 0)$ ба $(0,\\ 1)$ цэгийн дүрс матрицыг бүрэн тодорхойлно.", "The images of $(1,\\ 0)$ and $(0,\\ 1)$ decide the matrix completely."),
     (("зөвхөн нэгж матрицын хувьд", "only for the identity matrix"), "example", ("Нэгж матриц ямар ч цэгийг хөдөлгөхгүй.", "The identity matrix moves no point at all."))),
    ("A", ("$M$ нь $2 \\times 2$ матриц, $O$ нь координатын эх. «$M$ матриц $A(1,\\ 2)$ цэгийг $B$ цэгт, $C(3,\\ 6)$ цэгийг $D$ цэгт шилжүүлсэн бол $\\overrightarrow{OD} = 3\\overrightarrow{OB}$.»", "$M$ is a $2 \\times 2$ matrix and $O$ is the origin. “If $M$ sends $A(1,\\ 2)$ to $B$ and $C(3,\\ 6)$ to $D$, then $\\overrightarrow{OD} = 3\\overrightarrow{OB}$.”"),
     [("Биелэхгүй матриц хайгаад үзээрэй. $(3,\\ 6)$ нь $3 \\cdot (1,\\ 2)$ гэдгийг ашиглаарай.", "Look for a matrix where it fails. Use that $(3,\\ 6)$ is $3 \\cdot (1,\\ 2)$."), ("Нэг матриц аваад $(1,\\ 2)$ ба $(3,\\ 6)$ цэгийг хоёуланг нь үржүүлээрэй.", "Take one matrix and multiply it by both $(1,\\ 2)$ and $(3,\\ 6)$.")],
     ("$(3,\\ 6) = 3 \\cdot (1,\\ 2)$. Мөрийг баганаар үржүүлсэн үржвэр бүр $3$ дахин өсөх тул $\\overrightarrow{OD} = 3\\overrightarrow{OB}$. Энэ нь матрицаас хамаарахгүй, иймд үргэлж үнэн.", "$(3,\\ 6) = 3 \\cdot (1,\\ 2)$. Every row times column product becomes $3$ times as large, so $\\overrightarrow{OD} = 3\\overrightarrow{OB}$. This does not depend on the matrix, so it is always true."),
     ("$M$-ийг $(3a,\\ 3b)$ цэгээр үржүүлээд $M$-ийг $(a,\\ b)$ цэгээр үржүүлсэнтэй харьцуулаарай.", "Multiply $M$ by the point $(3a,\\ 3b)$ and compare with $M$ times $(a,\\ b)$."),
     (("зөвхөн нэгж матрицын хувьд", "only for the identity matrix"), "example", ("Нэгж биш матрицууд дээр ч шалгаарай.", "Check matrices other than the identity too.")))])
def _(*a):
    return freq(*a)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дүрс ба шулууны хувиргалт", "Moving shapes and lines"),
         ("Тодорхойлогч нь $0$ биш матриц шулууныг шулуун, параллель шулуунуудыг параллель хэвээр үлдээдэг. Тиймээс цөөн цэгийг хувиргахад хангалттай.", "A matrix with a determinant other than $0$ keeps lines straight and parallel lines parallel, so a few points are enough."),
         ("Дүрс, шулууныг цэгүүдээр нь хувиргаж, буцааж матрицыг нь олох.", "Move shapes and lines point by point, and find the matrix back from them."),
         ("Олон өнцөгтийг оройгоор нь, шулууныг хоёр цэгээр нь хувиргана. Байрандаа үлдэх цэгийн дүрс нь өөрөө.", "Move a polygon by its corners and a line by two of its points. A point that stays in place is its own image."))


@B.kind("figure", 1, [(((2, 1), (Q(1, 2), 1)), 2, 3), (((Q(1, 2), -1), (1, 1)), 4, 2), (((-1, Q(3, 2)), (Q(1, 3), 2)), 3, 2)])
def _(M, w, h):
    a, c = act(M, (w, 0)), act(M, (0, h))
    e, f = act(M, (1, 0)), act(M, (0, 1))
    return P("Зурагт улбар шар $OABC$ тэгш өнцөгтийг $2 \\times 2$ матрицаар хувиргахад цэнхэр $OA'B'C'$ параллелограмм гарсан. $O$ нь координатын эх. Матрицыг бичээрэй.", "In the figure a $2 \\times 2$ matrix turned the orange rectangle $OABC$ into the blue parallelogram $OA'B'C'$. $O$ is the origin. Write the matrix.",
             mk(M), [(mk(cols(a, c)), "arith", (f"$A'$ ба $C'$-ийг шууд багана болгожээ. $A$ нь $(1,\\ 0)$ биш, {pr(w, 0)} цэг.", f"$A'$ and $C'$ were used directly as columns. $A$ is the point {pr(w, 0)}, not $(1,\\ 0)$.")), (mk(tr(M)), "rows"), (mk(cs(M)), "cols-swapped"), (mk(rs(M)), "xy-swapped")],
             (f"$A{vc(w, 0)}$ цэг $A'{vc(*a)}$ цэгт шилжсэн тул $(1,\\ 0)$ цэгийн дүрс нь координат бүрийг {W(w, 'dat')} хуваасан {pr(*e)}. $C{vc(0, h)}$ цэг $C'{vc(*c)}$ цэгт шилжсэн тул $(0,\\ 1)$ цэгийн дүрс нь {W(h, 'dat')} хуваасан {pr(*f)}. Матриц нь {mk(M)}.", f"$A{vc(w, 0)}$ went to $A'{vc(*a)}$. Dividing each coordinate by ${w}$ gives {pr(*e)}, the image of $(1,\\ 0)$. $C{vc(0, h)}$ went to $C'{vc(*c)}$. Dividing by ${h}$ gives {pr(*f)}, the image of $(0,\\ 1)$. The matrix is {mk(M)}."),
             ("$A$ цэг $(1,\\ 0)$-ээс хэд дахин хол байна вэ?", "How many times as far from the origin as $(1,\\ 0)$ is the point $A$?"),
             ck(M, (w, 0), a) + ck(M, (0, h), c), fig=images([(w, 0), (w, h), (0, h), (0, 0)], M, (-4, 8), (-5, 7), names="ABC"))


@B.kind("multi-step", 2, [(((1, 1), (0, 1)), 2, 3, (0, 3), (1, 5)), (((2, -1), (1, 1)), 1, -2, (0, -2), (2, 0)), (((1, 2), (-1, 1)), -1, 4, (0, 4), (4, 0))])
def _(M, m, b, p, q):
    p1, q1 = act(M, p), act(M, q)
    S_ = Q(q1[1] - p1[1], q1[0] - p1[0])
    c = p1[1] - S_ * p1[0]
    x = sp.Symbol("x")
    u, v = act(M, (x, m*x + b))
    assert sp.expand(v - S_*u - c) == 0  # every point of the line, not only two
    i0 = act(M, (0, b))
    return P(f"${mat(*M)}$ матрицтай хувиргалт $y = {lin(m, b)}$ шулууныг өөр шулуунд шилжүүлнэ. Тэр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The transformation with matrix ${mat(*M)}$ takes the line $y = {lin(m, b)}$ to another line. Write its equation in the form $y = mx + b$.",
             ln(S_, c), [(ln(m, i0[1] - m*i0[0]), "arith", ("Хуучин налалтыг хэвээр үлдээжээ. Налалт бас өөрчлөгдөнө, хоёр дахь цэг хэрэгтэй.", "The old slope was kept. The slope changes too, so a second point is needed.")), (ln(S_, b), "arith", ("Налалт зөв, харин $y$ тэнхлэгийг огтлох цэг хуучнаараа биш.", "The slope is right, but the line no longer meets the $y$-axis where it did.")), (ln(1 / S_, -c / S_), "swap", ("Дүрс цэгүүдийн $x$ ба $y$-г сольсон байна.", "The $x$ and $y$ of the image points were swapped."))],
             (f"Шулуунаас {pr(*p)} ба {pr(*q)} цэгийг авъя. Дүрсүүд нь {pr(*p1)} ба {pr(*q1)}. Эдгээрийг дайрсан шулууны налалт ${rat(S_)}$, тэгшитгэл нь {ln(S_, c)}.", f"Take the points {pr(*p)} and {pr(*q)} of the line. Their images are {pr(*p1)} and {pr(*q1)}. The line through these has slope ${rat(S_)}$ and equation {ln(S_, c)}."),
             ("Шулууны хоёр цэгийг авч хувиргаарай.", "Take two points of the line and move them."),
             ck(M, p, p1) + ck(M, q, q1) + [f"Eq({s(t[1])}, {s(S_)}*{s(t[0])} + {s(c)})" for t in (p1, q1)])


@B.kind("reverse", 2, [(((3, "k"), (1, 1)), (3, 1), 3, Q(-1, 3), "3^2 + 1^2 = k^2 + 1^2"), (((5, "k"), (2, 2)), (5, 2), 5, Q(-4, 5), "5^2 + 2^2 = k^2 + 2^2"), (((2, 2), (7, "k")), (2, 7), 7, Q(-4, 7), "2^2 + 7^2 = 2^2 + k^2")])
def _(rows, c1, K, perp, eq):
    c2 = lambda k: tuple(k if r[1] == "k" else r[1] for r in rows)
    k, dot = -K, lambda u, v: u[0]*v[0] + u[1]*v[1]
    assert dot(c1, c1) == dot(c2(k), c2(k)) and det(cols(c1, c2(k))) != 0 and det(cols(c1, c2(K))) == 0 and dot(c1, c2(perp)) == 0
    return P(f"Оройнууд нь $(0,\\ 0)$, $(1,\\ 0)$, $(1,\\ 1)$, $(0,\\ 1)$ цэгүүдэд байх квадрат ${mat(*rows)}$ матрицаар хувиргахад ромб болов. $k$-г олоорой.", f"The square with corners $(0,\\ 0)$, $(1,\\ 0)$, $(1,\\ 1)$, $(0,\\ 1)$ becomes a rhombus when it is moved by the matrix ${mat(*rows)}$. Find $k$.",
             n(k), [(n(K), "example", (f"$k = {K}$ үед хоёр багана адилхан болж, квадрат нэг хэрчим болно.", f"For $k = {K}$ the two columns are the same and the square is flattened to a segment.")), (n(perp), "example", ("Энэ утганд талууд перпендикуляр болно, харин урт нь тэнцэхгүй.", "For this value the sides are perpendicular, but their lengths differ.")), (n(K**2), "arith", ("Энэ бол $k^2$-ийн утга.", "That is the value of $k^2$."))],
             (f"Квадратын хоёр талын дүрс нь матрицын багануудтай тэнцүү векторууд. Ромбын талууд тэнцүү тул ${eq}$, эндээс $k = {K}$ эсвэл $k = {k}$. $k = {K}$ үед хоёр тал давхцана. Иймд $k = {k}$.", f"The images of two sides of the square are the columns of the matrix. The sides of a rhombus are equal, so ${eq}$, which gives $k = {K}$ or $k = {k}$. For $k = {K}$ the two sides fall on each other. So $k = {k}$."),
             ("Квадратын хоёр тал ямар векторуудад шилжих вэ? Гарсан утга бүрд жинхэнэ ромб гарч байгааг шалгаарай.", "To which vectors do two sides of the square go? For each value, check that a real rhombus appears."),
             [f"Eq({c1[0]}**2 + {c1[1]}**2, ({c2(k)[0]})**2 + ({c2(k)[1]})**2)", f"Ne({c1[0]}*({c2(k)[1]}) - ({c2(k)[0]})*{c1[1]}, 0)"])


@B.kind("figure", 3, [(((3, 1), (1, 2)),), (((2, -1), (1, 3)),), (((-1, 2), (3, 1)),)])
def _(M):
    c = [act(M, p) for p in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    e, f = act(M, (1, 0)), act(M, (0, 1))
    return P("$A(1,\\ 1)$, $B(-1,\\ 1)$, $C(-1,\\ -1)$, $D(1,\\ -1)$ оройтой квадратыг $2 \\times 2$ матрицаар хувиргахад зурагт өгсөн $A'B'C'D'$ параллелограмм гарав. Матрицыг бичээрэй.", "A $2 \\times 2$ matrix turned the square with corners $A(1,\\ 1)$, $B(-1,\\ 1)$, $C(-1,\\ -1)$, $D(1,\\ -1)$ into the parallelogram $A'B'C'D'$ in the figure. Write the matrix.",
             mk(M), [(mk(cols(c[0], c[1])), "rows", ("$A'$ ба $B'$-ийг багана болгожээ. $A$ ба $B$ нь $(1,\\ 0)$, $(0,\\ 1)$ цэг биш.", "$A'$ and $B'$ were used as columns. $A$ and $B$ are not the points $(1,\\ 0)$ and $(0,\\ 1)$.")), (mk(tuple(tuple(2*v for v in r) for r in M)), "arith", ("Талуудын векторыг бүтнээр нь авчээ. Квадратын тал $2$ урттай тул хагасыг нь авна.", "The whole side vectors were used. The side of the square has length $2$, so take half.")), (mk(cs(M)), "cols-swapped"), (mk(tr(M)), "rows")],
             (f"$(1,\\ 0)$ нь $AD$ талын дундаж цэг тул дүрс нь $A'D'$-ийн дундаж цэг {pr(*e)}. $(0,\\ 1)$ нь $AB$ талын дундаж цэг тул дүрс нь $A'B'$-ийн дундаж цэг {pr(*f)}. Матриц нь {mk(M)}.", f"$(1,\\ 0)$ is the midpoint of $AD$, so its image is the midpoint {pr(*e)} of $A'D'$. $(0,\\ 1)$ is the midpoint of $AB$, so its image is the midpoint {pr(*f)} of $A'B'$. The matrix is {mk(M)}."),
             ("$(1,\\ 0)$ ба $(0,\\ 1)$ цэг квадратын хаана байна вэ?", "Where on the square are the points $(1,\\ 0)$ and $(0,\\ 1)$?"),
             [f"Eq(({s(c[0][i])} + {s(c[3][i])})/2, {s(e[i])})" for i in (0, 1)] + [f"Eq(({s(c[0][i])} + {s(c[1][i])})/2, {s(f[i])})" for i in (0, 1)],
             fig=plane(paths=[[*c, c[0]]], blue=[0], points=[(*p, l + "'") for p, l in zip(c, "ABCD")]))


@B.kind("reverse", 3, [(((3, -1), (4, -1)), Q(2)), (((4, 1), (-3, 0)), Q(-3)), (((2, -2), (3, -5)), Q(1, 2))])
def _(M, m):
    x, y = sp.symbols("x y")
    e = act(M, (x, y))
    assert sp.solve([e[0] - x, e[1] - y], [y]) == {y: m*x}
    (a, b), (c, d) = M
    L = lambda u, v: f"{lin(u, 0)} {'-' if v < 0 else '+'} {lin(abs(v), 0, 'y')}" if v else lin(u, 0)
    im = Q(c, a)
    return P(f"${mat(*M)}$ матрицаар хувиргахад байрнаасаа хөдлөхгүй бүх цэг нэг шулуун дээр оршино. Тэр шулууны тэгшитгэлийг $y = kx$ хэлбэрээр бичээрэй.", f"All the points that the matrix ${mat(*M)}$ leaves in place lie on one line. Write the equation of that line in the form $y = kx$.",
             ln(m), [(ln(-m), "sign"), (ln(1 / m), "swap", ("$x$ ба $y$-г сольжээ. Шулуунаас нэг цэг авч шалгаарай.", "$x$ and $y$ were swapped. Take a point of the line and check it.")), (ln(im), "example", ("Энэ шулуунд $x$ тэнхлэг шилжинэ. Координатын эхээс бусад цэг нь байрандаа үлдэхгүй.", "This is the line to which the $x$-axis goes. Apart from the origin, its points do not stay in place."))],
             (f"$(x,\\ y)$ байрандаа үлдэх нөхцөл: ${L(a, b)} = x$ ба ${L(c, d)} = y$. Хоёр тэгшитгэл хоёулаа {ln(m)} болж хялбарчлагдана.", f"The point $(x,\\ y)$ stays when ${L(a, b)} = x$ and ${L(c, d)} = y$. Both equations simplify to {ln(m)}."),
             ("Байрандаа үлдэнэ гэдэг нь $x' = x$ ба $y' = y$ гэсэн үг.", "Staying in place means $x' = x$ and $y' = y$."),
             ck(M, (2, 2*m), (2, 2*m)) + [f"Ne({s(act(M, (1, 0))[0])}*10 + {s(act(M, (1, 0))[1])}, 10)"])


@B.kind("figure", 3, [(4, 4, "h", Q(1, 2)), (6, 6, "v", Q(1, 3)), (6, 4, "h", Q(1))])
def _(w, h, d, k):
    M = ((1, k), (0, 1)) if d == "h" else ((1, 0), (k, 1))
    a1, a2 = (h, k*h) if d == "h" else (w, k*w)
    cut, O = Q(a1 * a2, 2), [(0, 0), (w, 0), (w, h), (0, h)]
    assert a2 <= (w if d == "h" else h)
    # a second way: a fine count of points that lie in both
    N, hit, fk = 400, 0, float(k)
    for i in range(N):
        for j in range(N):
            x, y = w*(i + .5)/N, h*(j + .5)/N
            hit += 0 <= (x - fk*y if d == "h" else y - fk*x) <= (w if d == "h" else h)
    assert abs(hit / N**2 * w * h - float(w*h - cut)) < .1
    side = ("зүүн", "left") if d == "h" else ("доод", "lower")
    return P(f"Зурагт улбар шар тэгш өнцөгтийг ${mat(*M)}$ матрицаар хувиргахад цэнхэр параллелограмм гарсан. Хоёр дүрсийн давхцсан хэсгийн талбай хэд вэ?", f"In the figure the matrix ${mat(*M)}$ turned the orange rectangle into the blue parallelogram. What is the area of the region where the two overlap?",
             n(w*h - cut), [(n(w*h), "arith", ("Энэ бол тэгш өнцөгтийн бүтэн талбай. Нэг хэсэг нь параллелограммд багтахгүй.", "That is the area of the whole rectangle. Part of it lies outside the parallelogram.")), (n(cut), "arith", ("Энэ бол тэгш өнцөгтийн давхцаагүй үлдсэн гурвалжны талбай.", "That is the area of the triangle of the rectangle that is not covered.")), (n(w*h + cut), "sign", ("Гурвалжны талбайг нэмжээ. Түүнийг хасна.", "The area of the triangle was added. It is to be taken away.")), (n(w*h - 2*cut), "arith", ("Гурвалжны талбайд $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of the triangle was forgotten."))],
             (f"Тэгш өнцөгтийн {side[0]} талд катетууд нь ${rat(a1)}$ ба ${rat(a2)}$ байх тэгш өнцөгт гурвалжин давхцахгүй үлдэнэ. ${w} \\cdot {h} - \\frac{{1}}{{2}} \\cdot {rat(a1)} \\cdot {rat(a2)} = {rat(w*h - cut)}$.", f"On the {side[1]} side of the rectangle a right triangle with legs ${rat(a1)}$ and ${rat(a2)}$ stays uncovered. ${w} \\cdot {h} - \\frac{{1}}{{2}} \\cdot {rat(a1)} \\cdot {rat(a2)} = {rat(w*h - cut)}$."),
             ("Тэгш өнцөгтийн давхцаагүй хэсэг ямар дүрс вэ?", "What shape is the part of the rectangle that is not covered?"),
             [f"Eq({w}*{h} - Rational(1,2)*{s(a1)}*{s(a2)}, {s(w*h - cut)})"], fig=images(O, M, (-1, 11), (-1, 11) if d == "v" else (-1, 7)))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тэгш хэм ба эргүүлэлт", "Reflections and rotations"),
         ("Тэгш хэм ба эргүүлэлт уртыг хадгална. Тодорхойлогч нь эргүүлэлтэд $1$, шулууны хувьд тэгш хэмд $-1$.", "Reflections and rotations keep lengths. The determinant is $1$ for a rotation and $-1$ for a reflection in a line."),
         ("Тэгш хэм ба эргүүлэлтийн матрицыг зураг, шулуун, нэг цэгийн дүрсээс олох.", "Find the matrix of a reflection or rotation from a picture, a line or the image of one point."),
         (f"Координатын эхийг тойруулан цагийн зүүний эсрэг $\\theta$ өнцгөөр эргүүлэх матриц: ${mat(('\\cos\\theta', '-\\sin\\theta'), ('\\sin\\theta', '\\cos\\theta'))}$. Шулууны хувьд тэгш хэм шулуун дээрх цэгийг хөдөлгөхгүй, перпендикуляр векторыг эсрэг вектор болгоно.", f"Rotation through $\\theta$ counterclockwise about the origin: ${mat(('\\cos\\theta', '-\\sin\\theta'), ('\\sin\\theta', '\\cos\\theta'))}$. A reflection in a line leaves the points of the line in place and turns a perpendicular vector into its opposite."))
FLAG = [(2, 1), (2, 5), (5, 5), (5, 4), (3, 4), (3, 1)]


@C.kind("figure", 1, [(FA, [R90, R180, FD]), (R270, [R90, FD, FX]), (R90, [R270, FA, FY])])
def _(M, wr):
    a, b = act(M, (2, 1)), act(M, (2, 5))
    df = (b[0] - a[0], b[1] - a[1])
    e, f = act(M, (1, 0)), act(M, (0, 1))
    return P("Зурагт улбар шар дүрсийг $2 \\times 2$ матрицаар хувиргахад цэнхэр дүрс гарсан. Матрицыг бичээрэй.", "In the figure a $2 \\times 2$ matrix turned the orange shape into the blue one. Write the matrix.",
             mk(M), [(mk(w), "example", named(w)) for w in wr],
             (f"$\\overrightarrow{{AB}} = (0,\\ 4)$ нь $\\overrightarrow{{A'B'}} = {vc(*df)}$ болсон тул $(0,\\ 1)$ цэгийн дүрс {pr(*f)}. $A(2,\\ 1)$ цэгийн дүрс {pr(*a)} нь эхний баганыг $2$ удаа, хоёр дахь баганыг нэг удаа авсан нийлбэр тул $(1,\\ 0)$ цэгийн дүрс {pr(*e)}. Энэ бол {EIGHT[M][0]}: {mk(M)}.", f"$\\overrightarrow{{AB}} = (0,\\ 4)$ became $\\overrightarrow{{A'B'}} = {vc(*df)}$, so $(0,\\ 1)$ goes to {pr(*f)}. The image {pr(*a)} of $A(2,\\ 1)$ is $2$ times the first column plus the second, so $(1,\\ 0)$ goes to {pr(*e)}. This is {EIGHT[M][1]}: {mk(M)}."),
             ("$A$, $B$ хоёр цэгийг дагаарай. Дүрс толинд туссан мэт болсон уу?", "Follow the points $A$ and $B$. Is the shape mirrored?"),
             ck(M, (2, 1), a) + ck(M, (2, 5), b), fig=images(FLAG, M, (-6, 6), (-6, 6), names="AB"))


@C.kind("multi-step", 2, [((4, 2),), ((2, 6),), ((-2, 8),)])
def _(a):
    x, y = a
    b = tuple(sp.expand(v) for v in act(rot(60), a))
    assert sp.expand(b[0]**2 + b[1]**2) == x*x + y*y == sp.expand((b[0]-x)**2 + (b[1]-y)**2)
    bf = (round(float(b[0]), 3), round(float(b[1]), 3))
    e = lambda u, v: "$(" + surd(u) + ",\\ " + surd(v) + ")$"
    return P("Зурагт $OAB$ нь зөв гурвалжин, $O$ нь координатын эх. $O$, $A$, $B$ оройнууд цагийн зүүний эсрэг дараалалтай. $B$ цэгийн координатын яг утгыг бичээрэй.", "In the figure $OAB$ is an equilateral triangle and $O$ is the origin. The corners $O$, $A$, $B$ go round counterclockwise. Write the exact coordinates of $B$.",
             e(*b), [(e(*act(rot(-60), a)), "sign", ("Цагийн зүүний дагуу эргүүлжээ. Энэ нь $OA$ шулууны нөгөө талд гарна.", "This turns clockwise. It lands on the other side of the line $OA$.")), (e(*act(rot(30), a)), "arith", (f"$\\sin 60{D}$ ба $\\cos 60{D}$-ийг сольжээ.", f"$\\sin 60{D}$ and $\\cos 60{D}$ were swapped.")), (e(x*Q(1, 2) + y*r3/2, x*r3/2 + y*Q(1, 2)), "sign", ("Матрицын баруун дээд элементийн хасах тэмдэг алдагджээ.", "The minus sign of the upper right entry of the matrix was lost."))],
             (f"$A$-г координатын эхийг тойруулан цагийн зүүний эсрэг $60{D}$-аар эргүүлбэл $B$ гарна. Матриц нь {mk(rot(60))}, түүнийг {pr(*a)} цэгт хэрэглэвэл {e(*b)}.", f"Turning $A$ through $60{D}$ counterclockwise about the origin gives $B$. The matrix is {mk(rot(60))}. Applied to {pr(*a)} it gives {e(*b)}."),
             ("$A$ цэгийг $O$-г тойруулан хэдэн градус эргүүлбэл $B$ дээр буух вэ?", "Through how many degrees about $O$ must $A$ be turned to land on $B$?"),
             [f"Eq(expand({s(b[0])}**2 + {s(b[1])}**2), {x*x + y*y})", f"Eq(expand(({s(b[0])}-({x}))**2 + ({s(b[1])}-({y}))**2), {x*x + y*y})"],
             fig=plane(x=(-9, 6), y=(-1, 9), paths=[[(0, 0), a, bf, (0, 0)]], points=[(0, 0, "O"), (*a, "A"), (*bf, "B")]))


def refl(m):
    """The reflection in y = mx."""
    m = Q(m)
    d = 1 + m*m
    return (((1 - m*m)/d, 2*m/d), (2*m/d, (m*m - 1)/d))


@C.kind("multi-step", 3, [(Q(2),), (Q(3),), (Q(-1, 2),)])
def _(m):
    M = refl(m)
    v, w = (m.q, m.p), (-m.p, m.q)
    if m < 0:
        w = (1, 2)
    assert act(M, v) == tuple(v) and act(M, w) == (-w[0], -w[1]) and v[0]*w[0] + v[1]*w[1] == 0
    d = 1 + m*m
    proj = ((1/d, m/d), (m/d, m*m/d))
    e1, e2 = act(M, (1, 0)), act(M, (0, 1))
    lhs = lambda p: f"{p[0] if p[0] != 1 else ''}T(1,\\ 0) {'-' if p[1] < 0 else '+'} {abs(p[1]) if abs(p[1]) != 1 else ''}T(0,\\ 1)"
    return P(f"$y = {lin(m, 0)}$ шулууны хувьд тэгш хэмийн матрицыг бичээрэй.", f"Write the matrix of the reflection in the line $y = {lin(m, 0)}$.",
             mk(M), [(mk(proj), "arith", ("Энэ матриц цэгийг шулуун дээр буулгаад зогсоно. Тэгш хэм дахиад яг тийм зайд цааш үргэлжилнэ.", "This matrix drops a point onto the line and stops there. A reflection goes the same distance again to the other side.")), (mk(neg(M)), "sign", ("Энэ бол өгөгдсөн шулуунд перпендикуляр шулууны хувьд тэгш хэм.", "That is the reflection in the line perpendicular to the given one.")), (mk((M[0], (-M[1][0], -M[1][1]))), "sign", ("Энэ матрицын тодорхойлогч $1$ тул эргүүлэлт болно, тэгш хэм биш.", "The determinant of this matrix is $1$, so it is a rotation, not a reflection."))],
             (f"$T(x,\\ y)$ гэж $(x,\\ y)$ цэгийн дүрсийг тэмдэглэе. Шулуун дээрх {pr(*v)} байрандаа үлдэнэ: ${lhs(v)} = {vc(*v)}$. Перпендикуляр {pr(*w)} нь эсрэгээрээ болно: ${lhs(w)} = {vc(-w[0], -w[1])}$. Эндээс $T(1,\\ 0) = {vc(*e1)}$, $T(0,\\ 1) = {vc(*e2)}$. Матриц нь {mk(M)}.", f"Write $T(x,\\ y)$ for the image of $(x,\\ y)$. The point {pr(*v)} of the line stays: ${lhs(v)} = {vc(*v)}$. The perpendicular {pr(*w)} becomes its opposite: ${lhs(w)} = {vc(-w[0], -w[1])}$. So $T(1,\\ 0) = {vc(*e1)}$ and $T(0,\\ 1) = {vc(*e2)}$. The matrix is {mk(M)}."),
             ("Хоёр цэгийн дүрс хялбар: шулуун дээрх нэг цэг, шулуунд перпендикуляр чиглэлийн нэг цэг.", "Two images are easy: a point on the line and a point in the perpendicular direction."),
             ck(M, v, v) + ck(M, w, (-w[0], -w[1])))


@C.kind("figure", 3, [((3, 4), 5, (-2, 8), (-2, 6), {}), ((5, 12), 13, (-2, 14), (-2, 14), {"xStep": 2, "yStep": 2}), ((-6, 8), 10, (-8, 12), (-2, 10), {"xStep": 2, "yStep": 2})])
def _(a, r, X, Y, st):
    m = Q(a[1], a[0] + r)
    assert act(refl(m), a) == (r, 0)
    mid = (Q(a[0] + r, 2), Q(a[1], 2))
    return P("Зурагтай цаасыг координатын эхийг дайрсан шулуунаар нугалахад $A$ цэг $x$ тэнхлэгийн эерэг хэсэг дээр буув. Нугалаасны шулууны тэгшитгэлийг $y = kx$ хэлбэрээр бичээрэй.", "The sheet with this figure is folded along a line through the origin so that the point $A$ lands on the positive part of the $x$-axis. Write the equation of the fold line in the form $y = kx$.",
             ln(m), [(ln(-1 / m), "sign", ("Энэ шулуунаар нугалбал $A$ цэг $x$ тэнхлэгийн сөрөг хэсэгт бууна.", "Folding along this line puts $A$ on the negative part of the $x$-axis.")), (ln(Q(a[1], a[0])), "arith", ("Энэ бол $OA$ шулуун. Түүгээр нугалбал $A$ байрандаа үлдэнэ.", "That is the line $OA$. Folding along it leaves $A$ in place.")), (ln(Q(a[1], 2*a[0])), "arith", ("$OA$ шулууны налалтыг хагаслажээ. Өнцгийг хагаслахад налалт хагасалдаггүй.", "The slope of $OA$ was halved. Halving an angle does not halve the slope."))],
             (f"Тэгш хэм уртыг хадгална: $OA = {r}$, тэгэхээр $A' = {vc(r, 0)}$. $AA'$ хэрчмийн дундаж цэг {pr(*mid)} нугалаас дээр байна. Иймд шулуун нь {ln(m)}.", f"A reflection keeps lengths: $OA = {r}$, so $A' = {vc(r, 0)}$. The midpoint {pr(*mid)} of $AA'$ lies on the fold. So the line is {ln(m)}."),
             ("Нугалахад $OA$-ийн урт өөрчлөгдөхгүй. $A$ яг хаана буух вэ?", "Folding does not change the length of $OA$. Where exactly does $A$ land?"),
             [f"Eq(({a[0]})**2 + {a[1]}**2, {r}**2)", f"Eq({s(mid[1])}, {s(m)}*{s(mid[0])})", f"Eq(({r} - ({a[0]})) + {s(m)}*(0 - {a[1]}), 0)"],
             fig=plane(x=X, y=Y, points=[(0, 0, "O"), (*a, "A")], paths=[[(0, 0), a]], **st))


@C.kind("multi-step", 2, [((10, 0), (6, 8), (5, -10)), ((0, 5), (4, 3), (10, 5)), ((13, 0), (-5, 12), (13, -26))])
def _(a, a1, b):
    x, y = sp.symbols("x y")
    so = sp.solve([x*a[0] - y*a[1] - a1[0], y*a[0] + x*a[1] - a1[1]], [x, y])
    M = ((so[x], -so[y]), (so[y], so[x]))
    b1 = act(M, b)
    e1, e2 = act(M, (1, 0)), act(M, (0, 1))
    j = 1 if a[1] == 0 else 0  # the column that is not given directly
    mir = tuple(tuple(-v if i == j else v for i, v in enumerate(r)) for r in M)
    assert det(M) == 1 and det(mir) == -1 and act(mir, a) == a1
    first, second = (("$(1,\\ 0)$", e1), ("$(0,\\ 1)$", e2)) if j else (("$(0,\\ 1)$", e2), ("$(1,\\ 0)$", e1))
    dr = ("цагийн зүүний эсрэг", "counterclockwise") if j else ("цагийн зүүний дагуу", "clockwise")
    return P(f"Координатын эхийг тойрсон нэг эргүүлэлт {pr(*a)} цэгийг {pr(*a1)} цэгт шилжүүлэв. Энэ эргүүлэлт {pr(*b)} цэгийг хаана шилжүүлэх вэ?", f"A rotation about the origin takes {pr(*a)} to {pr(*a1)}. Where does the same rotation take the point {pr(*b)}?",
             pr(*b1), [(pr(*act(tr(M), b)), "sign", ("Эсрэг зүгт эргүүлсэн байна.", "This turns the opposite way.")), (pr(*act(mir, b)), "sign", ("Энд хэрэглэсэн матрицын тодорхойлогч $-1$, өөрөөр хэлбэл тэгш хэм авчээ. Нэг баганын тэмдэг буруу.", "The matrix used here has determinant $-1$, so it is a reflection. One of its columns has the wrong sign.")), (pr(b[0] + a1[0] - a[0], b[1] + a1[1] - a[1]), "arith", ("Цэгийг параллель зөөжээ. Эргүүлэхэд цэгүүд өөр өөр вектороор шилжинэ.", "The point was translated. In a rotation different points move by different vectors."))],
             (f"{first[0]} цэгийн дүрс {pr(*first[1])}. Түүнийг {dr[0]} $90{D}$ эргүүлбэл {second[0]} цэгийн дүрс {pr(*second[1])} гарна. Матриц нь {mk(M)}. {ap(M, b)}.", f"The image of {first[0]} is {pr(*first[1])}. Turned $90{D}$ {dr[1]} it gives {pr(*second[1])}, the image of {second[0]}. The matrix is {mk(M)}. {ap(M, b)}."),
             ("Өгсөн хос цэгээс матрицын нэг баганыг, эргүүлэлт гэдгээс нь нөгөөг олоорой.", "The given pair of points gives one column of the matrix. That it is a rotation gives the other."),
             ck(M, a, a1) + ck(M, b, b1) + [f"Eq({b[0]}**2 + ({b[1]})**2, {s(b1[0])}**2 + {s(b1[1])}**2)"])


_h = Q(1, 2)


@C.kind("compare", 2, [
    ([((Q(3, 5), Q(-4, 5)), (Q(4, 5), Q(3, 5))), ((1, 2), (0, 1)), FD, R180, R90],),
    ([((Q(4, 5), Q(3, 5)), (Q(-3, 5), Q(4, 5))), ((_h, _h), (-_h, _h)), ((Q(3, 5), Q(4, 5)), (Q(4, 5), Q(-3, 5))), ((_h, -r3/2), (r3/2, _h)), ((2, 0), (0, _h))],),
    ([R270, ((1, -1), (1, 1)), ((Q(-3, 5), Q(-4, 5)), (Q(4, 5), Q(-3, 5))), R180, ((r2/2, -r2/2), (r2/2, r2/2)), ((1, 0), (3, 1))],)])
def _(L):
    unit = lambda M: all(sp.simplify(M[0][j]**2 + M[1][j]**2 - 1) == 0 for j in (0, 1)) and sp.simplify(M[0][0]*M[0][1] + M[1][0]*M[1][1]) == 0
    r = [M for M in L if det(M) == 1 and unit(M)]
    d1, k = [M for M in L if det(M) == 1], len(r)
    assert len({len(d1), k, k - 1, len(L)}) == 4
    seq, good = (", ".join(mk(M) for M in t) for t in (L, r))
    return P(f"{seq} матрицуудаас хэд нь координатын эхийг тойрсон эргүүлэлт вэ?", f"How many of the matrices {seq} are rotations about the origin?",
             n(k), [(n(len(d1)), "count", ("Тодорхойлогч нь $1$ бүх матрицыг тоолжээ. Багануудын урт бас $1$ байх ёстой.", "Every matrix with determinant $1$ was counted. The columns must also have length $1$.")), (n(len(L)), "count", ("Бүх матрицыг тоолжээ.", "All the matrices were counted.")), (n(k - 1), "count", ("Нэг эргүүлэлтийг орхижээ. Матриц бүрийн баганын урт ба тодорхойлогчийг шалгаарай.", "One rotation was missed. Check the column lengths and the determinant of each matrix."))],
             (f"Эргүүлэлтийн баганууд $1$ урттай, хоорондоо перпендикуляр, тодорхойлогч нь $1$. Гурван нөхцөлийг хангах нь {good}. Нийт ${k}$.", f"The columns of a rotation have length $1$ and are perpendicular, and the determinant is $1$. These conditions hold for {good}. That makes ${k}$."),
             ("Тодорхойлогч $1$ байх нь хангалтгүй. Баганын уртыг бас шалгаарай.", "Determinant $1$ is not enough. Check the lengths of the columns too."),
             [f"Eq(simplify({s(M[0][0])}*{s(M[1][1])} - {s(M[0][1])}*{s(M[1][0])}), 1)" for M in r] + [f"Eq(simplify({s(M[0][0])}**2 + {s(M[1][0])}**2), 1)" for M in r])


# ---------------------------------------------------------------- D
DD = Part("D", 2, ("Гомотет, параллель зөөлт, гурав дахь координат", "Enlargement, translation and the third coordinate"),
          ("$2 \\times 2$ матриц координатын эхийг хөдөлгөж чадахгүй. Цэгийг $(x,\\ y,\\ 1)$ гэж бичвэл $3 \\times 3$ матриц параллель зөөлтийг ч багтаана.", "A $2 \\times 2$ matrix cannot move the origin. If a point is written as $(x,\\ y,\\ 1)$, a $3 \\times 3$ matrix can translate as well."),
          ("Параллель зөөлт, мөн төв нь координатын эх биш гомотет ба эргүүлэлтийг нэгэн төрлийн координатаар бичих.", "Write translations, and enlargements and rotations with another centre, in homogeneous coordinates."),
          ("$C$ төвтэй, $k$ коэффициенттэй гомотет: $P' = C + k(P - C)$. Төв цэг өөрөө байрандаа үлдэнэ.", "Enlargement with centre $C$ and ratio $k$: $P' = C + k(P - C)$. The centre itself stays in place."))
AB_ = ("a", "b")
COL3 = ("Цэгийг $(x,\\ y,\\ 1)$ хэлбэрээр бичнэ.", "Points are written in the form $(x,\\ y,\\ 1)$.")


@DD.kind("figure", 1, [(R90, (3, -4)), (FY, (2, -5)), (R180, (1, 6))])
def _(M, t):
    T = [(1, 1), (4, 1), (1, 3)]
    p = act(M, (1, 1))
    q = (p[0] + t[0], p[1] + t[1])
    b, b1 = act(M, (4, 1)), tuple(act(M, (4, 1))[i] + t[i] for i in (0, 1))
    return P(f"{COL3[0]} Зурагт улбар шар $ABC$ гурвалжинг ${hom(M, *AB_)}$ матрицаар хувиргахад цэнхэр $A'B'C'$ гурвалжин гарсан. $(a,\\ b)$ хосыг олоорой.", f"{COL3[1]} In the figure the matrix ${hom(M, *AB_)}$ turned the orange triangle $ABC$ into the blue triangle $A'B'C'$. Find the pair $(a,\\ b)$.",
             pr(*t), [(pr(q[0] - 1, q[1] - 1), "arith", ("$A$-аас $A'$ хүртэлх шилжилтийг авчээ. Матриц зөөхөөс өмнө гурвалжны чиглэлийг өөрчилдөг.", "That is the shift from $A$ to $A'$. The matrix turns or mirrors the triangle before it moves it.")), (pr(*q), "arith", ("Энэ бол $A'$ цэгийн координат.", "Those are the coordinates of $A'$.")), (pr(-t[0], -t[1]), "sign"), (pr(t[1], t[0]), "swap")],
             (f"Матрицыг $A(1,\\ 1)$ цэгээр үржүүлбэл $({ex(p[0])} + a,\\ {ex(p[1])} + b)$ гарна. Зурагт $A'{vc(*q)}$ тул $a = {t[0]}$, $b = {t[1]}$.", f"Multiplying the matrix by the point $A(1,\\ 1)$ gives $({ex(p[0])} + a,\\ {ex(p[1])} + b)$. In the figure $A'{vc(*q)}$, so $a = {t[0]}$ and $b = {t[1]}$."),
             ("Матрицыг $A$ цэгээр үржүүлээд зурагтай тулгаарай.", "Multiply the matrix by the point $A$ and compare with the figure."),
             [f"Eq({s(p[i])} + ({t[i]}), {s(q[i])})" for i in (0, 1)] + [f"Eq({s(b[i])} + ({t[i]}), {s(b1[i])})" for i in (0, 1)],
             fig=images(T, M, (-6, 6), (-6, 6), shift=t, names="ABC"))


@DD.kind("reverse", 2, [(3, (2, -3)), (-2, (1, 4)), (Q(1, 3), (6, -3))])
def _(k, c):
    k = Q(k)
    t = tuple((1 - k) * v for v in c)
    M = mat((k, 0, t[0]), (0, k, t[1]), (0, 0, 1))
    return P(f"{COL3[0]} ${M}$ матриц ${rat(k)}$ коэффициенттэй гомотетыг илэрхийлнэ. Түүний төвийн координатыг бичээрэй.", f"{COL3[1]} The matrix ${M}$ is an enlargement with ratio ${rat(k)}$. Write the coordinates of its centre.",
             pr(*c), [(pr(*t), "arith", ("Энэ бол координатын эхийн дүрс, төв биш.", "That is the image of the origin, not the centre.")), (pr(-c[0], -c[1]), "sign"), (pr(*(v / k for v in t)), "arith", ("Сүүлийн баганыг коэффициентэд хуваажээ. Төвийн нөхцөл нь $P' = P$.", "The last column was divided by the ratio. The condition for the centre is $P' = P$."))],
             (f"Төв цэг байрандаа үлдэнэ: $x = {lin(k, t[0])}$, $y = {lin(k, t[1], 'y')}$. Эндээс $x = {c[0]}$, $y = {c[1]}$.", f"The centre stays in place: $x = {lin(k, t[0])}$ and $y = {lin(k, t[1], 'y')}$. So $x = {c[0]}$ and $y = {c[1]}$."),
             ("Гомотетын аль цэг хөдөлдөггүй вэ?", "Which point does an enlargement leave in place?"),
             [f"Eq({s(k)}*({c[i]}) + {s(t[i])}, {c[i]})" for i in (0, 1)])


def ring(c, r, m=60, ry=None):
    return [(round(c[0] + r*math.cos(2*math.pi*i/m), 4), round(c[1] + (ry or r)*math.sin(2*math.pi*i/m), 4)) for i in range(m + 1)]


@DD.kind("figure", 3, [((1, 2), 2, (7, 5), 4, (-2, 12), (-3, 10)), ((-3, 1), 2, (5, -3), 6, (-6, 12), (-10, 4)), ((5, -1), 2, (-4, 2), 4, (-9, 8), (-4, 7))])
def _(p, r, q, R, X, Y):
    k = -Q(R, r)
    c = tuple((q[i] - k*p[i]) / (1 - k) for i in (0, 1))
    pos = tuple((q[i] + k*p[i]) / (1 + k) for i in (0, 1))
    rev = tuple((p[i] - k*q[i]) / (1 - k) for i in (0, 1))
    mid = tuple(Q(p[i] + q[i], 2) for i in (0, 1))
    assert all(v.q == 1 for v in c)
    return P("Зурагт гомотет $P$ төвтэй улбар шар тойргийг $Q$ төвтэй цэнхэр тойрогт шилжүүлсэн. Гомотетын коэффициент сөрөг. Гомотетын төвийн координатыг бичээрэй.", "In the figure an enlargement takes the orange circle with centre $P$ to the blue circle with centre $Q$. The ratio of the enlargement is negative. Write the coordinates of the centre of the enlargement.",
             pr(*c), [(pr(*pos), "sign", (f"Энэ бол ${rat(-k)}$ коэффициенттэй гомотетын төв. Коэффициент сөрөг байх ёстой.", f"That is the centre for the ratio ${rat(-k)}$. The ratio must be negative.")), (pr(*mid), "arith", ("Энэ бол $PQ$ хэрчмийн дундаж цэг. Радиусууд тэнцүү биш тул төв дунд нь байхгүй.", "That is the midpoint of $PQ$. The radii are not equal, so the centre is not in the middle.")), (pr(*rev), "swap", ("Төв жижиг тойрогт ойр байна. Харьцааг эсрэг талаас тоолжээ.", "The centre is closer to the small circle. The ratio was counted from the wrong end."))],
             (f"Радиусууд ${r}$ ба ${R}$ тул $k = {rat(k)}$. Төв $C$-ийн хувьд $\\overrightarrow{{CQ}} = {rat(k)}\\overrightarrow{{CP}}$, өөрөөр хэлбэл $C$ нь $PQ$ хэрчим дээр, $PC : CQ = 1 : {R // r}$. Иймд $C{vc(*c)}$.", f"The radii are ${r}$ and ${R}$, so $k = {rat(k)}$. For the centre $C$ we have $\\overrightarrow{{CQ}} = {rat(k)}\\overrightarrow{{CP}}$, so $C$ lies on the segment $PQ$ with $PC : CQ = 1 : {R // r}$. So $C{vc(*c)}$."),
             ("$P$-ийн дүрс $Q$ болно. Коэффициентийг радиусуудаас олоорой.", "The image of $P$ is $Q$. Find the ratio from the radii."),
             [f"Eq({s(c[i])} + {s(k)}*({p[i]} - {s(c[i])}), {q[i]})" for i in (0, 1)],
             fig=plane(x=X, y=Y, paths=[ring(p, r), ring(q, R)], blue=[1], points=[(*p, "P"), (*q, "Q")]))


@DD.kind("reverse", 2, [(3, (2, -3)), (-2, (4, -3)), (Q(1, 2), (10, -4))])
def _(k, t):
    k = Q(k)
    u = tuple(k*v for v in t)
    e = rat(k) if k > 0 else f"({rat(k)})"
    return P(f"Дүрсийг $(a,\\ b)$ вектороор параллель зөөгөөд, дараа нь координатын эх төвтэй ${rat(k)}$ коэффициенттэй гомотетоор хувиргав. Үр дүн нь эхлээд тэр гомотетоор хувиргаад, дараа нь {pr(*u)} вектороор параллель зөөсөнтэй ижил болов. $(a,\\ b)$ векторыг олоорой.", f"A figure is translated by the vector $(a,\\ b)$ and then enlarged from the origin with ratio ${rat(k)}$. The result is the same as enlarging it first in the same way and then translating it by {pr(*u)}. Find the vector $(a,\\ b)$.",
             pr(*t), [(pr(*u), "order", ("Хоёр зөөлт ижил биш. Эхний тохиолдолд зөөлтийн вектор бас гомотетоор өөрчлөгдөнө.", "The two translations are not the same. In the first case the translation vector is enlarged as well.")), (pr(*(k*v for v in u)), "arith", ("Коэффициентоор үржүүлжээ. Энд хуваах хэрэгтэй.", "This multiplies by the ratio. It should be divided by it.")), (pr(-t[0], -t[1]), "sign")],
             (f"Эхний дараалал: ${rat(k)}(P + (a,\\ b)) = {rat(k)}P + {e}(a,\\ b)$. Хоёр дахь дараалал: ${rat(k)}P + {vc(*u)}$. Иймд ${rat(k)}(a,\\ b) = {vc(*u)}$, $(a,\\ b) = {vc(*t)}$.", f"The first order gives ${rat(k)}(P + (a,\\ b)) = {rat(k)}P + {e}(a,\\ b)$. The second gives ${rat(k)}P + {vc(*u)}$. So ${rat(k)}(a,\\ b) = {vc(*u)}$ and $(a,\\ b) = {vc(*t)}$."),
             ("$(0,\\ 0)$ цэгийг хоёр дарааллаар явуулаад үзээрэй.", "Send the point $(0,\\ 0)$ through both orders."),
             [f"Eq({s(k)}*(7 + ({t[i]})), {s(k)}*7 + {s(u[i])})" for i in (0, 1)])


@DD.kind("modelling", 2, [(2, (60, 20), (70, 10)), (Q(3, 2), (30, 40), (20, 50)), (3, (80, 30), (100, 20))])
def _(k, p, q):
    k = Q(k)
    c = tuple((k*p[i] - q[i]) / (k - 1) for i in (0, 1))
    oth = tuple((k*q[i] - p[i]) / (k - 1) for i in (0, 1))
    assert 0 < c[0] < 150 and 0 < c[1] < 70 and all(v.q == 1 for v in c)
    e = "" if k == 2 else rat(k - 1)
    kk = "1.5" if k == Q(3, 2) else rat(k)
    return P(f"Хэвтээ барьсан утасны $150 \\times 70$ мм дэлгэц дээрх газрын зургийг хуруугаар ${kk}$ дахин томруулав. Томруулахад дэлгэцийн нэг цэг байрандаа үлдэж, бусад нь түүнээс холдсон. Зурагт $P$ нь нэг байшингийн анхны байрлал, $P'$ нь шинэ байрлал, координатууд миллиметрээр. Байрандаа үлдсэн цэгийн координатыг бичээрэй.", f"A phone is held sideways and its screen measures $150 \\times 70$ mm. A map on it is made ${kk}$ times as large with the fingers. One point of the screen stays in place and all the others move away from it. In the figure $P$ is the old position of a building and $P'$ the new one, with coordinates in millimetres. Write the coordinates of the point that stayed in place.",
             pr(*c), [(pr(*oth), "sign", ("Энэ цэг $P'$-ийн талд байна. Томруулахад цэг төвөөс холддог.", "This point lies on the side of $P'$. When a map is zoomed in, points move away from the centre.")), (pr(q[0] - p[0], q[1] - p[1]), "arith", ("Энэ бол $\\overrightarrow{PP'}$ шилжилтийн вектор.", "That is the displacement $\\overrightarrow{PP'}$.")), (pr(*(Q(p[i] + q[i], 2) for i in (0, 1))), "arith", ("Энэ бол $PP'$ хэрчмийн дундаж цэг.", "That is the midpoint of $PP'$."))],
             (f"Байрандаа үлдсэн $C$ цэг нь $k = {rat(k)}$ коэффициенттэй гомотетын төв: $P' - C = {rat(k)}(P - C)$. Эндээс ${e}C = {rat(k)}P - P'$, $C = {vc(*c)}$.", f"The point $C$ that stayed is the centre of an enlargement with ratio $k = {rat(k)}$: $P' - C = {rat(k)}(P - C)$. So ${e}C = {rat(k)}P - P'$ and $C = {vc(*c)}$."),
             ("Томруулалт нь гомотет. Байрандаа үлдсэн цэг, $P$, $P'$ гурав нэг шулуун дээр оршино.", "Zooming is an enlargement. The point that stays, $P$ and $P'$ lie on one line."),
             [f"Eq({s(c[i])} + {s(k)}*({p[i]} - {s(c[i])}), {q[i]})" for i in (0, 1)],
             fig=plane(x=(0, 150), y=(0, 70), xStep=10, yStep=10, points=[(*p, "P"), (*q, "P'")]))


@DD.kind("find-the-mistake", 2, [
    ((2, 1), (5, 3), 3, ["P - C = (3,\\ 2)", "3 \\cdot (3,\\ 2) = (9,\\ 6)", "P' = (9,\\ 6)"], (9, 6), ("Төвийг буцааж нэмээгүй.", "The centre was not added back.")),
    ((4, -1), (2, 2), -2, ["-2 \\cdot P = (-4,\\ -4)", "(-4,\\ -4) + C = (0,\\ -5)", "P' = (0,\\ -5)"], (0, -5), ("Эхлээд төвийг хасаагүй.", "The centre was not subtracted first.")),
    ((-1, 3), (3, 1), 2, ["C - P = (-4,\\ 2)", "2 \\cdot (-4,\\ 2) = (-8,\\ 4)", "P' = (-8,\\ 4) + C = (-9,\\ 7)"], (-9, 7), ("Векторыг эсрэг чиглэлд, $P$-ээс $C$ рүү авсан.", "The vector was taken the wrong way, from $P$ to $C$."))])
def _(c, p, k, lines, bad, slip):
    good = tuple(c[i] + k*(p[i] - c[i]) for i in (0, 1))
    T = [table(h, [[f"${i + 1}$", f"${l}$"] for i, l in enumerate(lines)]) for h in (["Алхам", "Тооцоо"], ["Step", "Working"])]
    w = (p[0] - c[0], p[1] - c[1])
    o, o2 = (k*p[0], k*p[1]), (p[0] + k*w[0], p[1] + k*w[1])
    assert len({good, bad, o2}) == 3 and (o == bad or o != good)
    extra = [(pr(*o), "arith", ("Төв нь координатын эх мэт координатуудыг шууд үржүүлжээ.", "The coordinates were multiplied directly, as if the centre were the origin."))]
    return P(f"$C{vc(*c)}$ төвтэй, ${k}$ коэффициенттэй гомотетоор $P{vc(*p)}$ цэгийн дүрсийг олохдоо Тэмүүлэн дараах тооцоог хийж, нэг алдаа гаргажээ. Зөв дүрсийг бичээрэй.{T[0]}", f"Temuulen worked out the image of $P{vc(*p)}$ under the enlargement with centre $C{vc(*c)}$ and ratio ${k}$ as below, and made one mistake. Write the correct image.{T[1]}",
             pr(*good), [(pr(*bad), "arith", (f"Энэ бол Тэмүүлэний хариу. {slip[0]}", f"That is Temuulen's answer. {slip[1]}")), *extra, (pr(*o2), "arith", ("Томруулсан векторыг $C$ биш $P$ дээр нэмжээ.", "The enlarged vector was added to $P$ instead of $C$."))],
             (f"{slip[0]} Зөв нь: $P - C = {vc(*w)}$, ${k} \\cdot {vc(*w)} = {vc(k*w[0], k*w[1])}$, $P' = {vc(k*w[0], k*w[1])} + {vc(*c)} = {vc(*good)}$.", f"{slip[1]} Correctly: $P - C = {vc(*w)}$, ${k} \\cdot {vc(*w)} = {vc(k*w[0], k*w[1])}$, $P' = {vc(k*w[0], k*w[1])} + {vc(*c)} = {vc(*good)}$."),
             ("Алхам бүрийг $P' = C + k(P - C)$ томьёотой тулгаарай.", "Compare each step with $P' = C + k(P - C)$."),
             [f"Eq({good[i]} - ({c[i]}), {k}*({p[i]} - ({c[i]})))" for i in (0, 1)])


@DD.kind("reverse", 3, [(90, R90, (3, 1)), (180, R180, (2, -5)), (270, R270, (-1, 4))])
def _(d, M, c):
    rc = act(M, c)
    t = (c[0] - rc[0], c[1] - rc[1])
    return P(f"{COL3[0]} ${hom(M, *AB_)}$ матриц хавтгайг $C{vc(*c)}$ цэгийг тойруулан {CCW[0] if d != 180 else ''}${d}{D}$-аар эргүүлнэ. $(a,\\ b)$ хосыг олоорой.", f"{COL3[1]} The matrix ${hom(M, *AB_)}$ rotates the plane ${d}{D}${CCW[1] if d != 180 else ''} about the point $C{vc(*c)}$. Find the pair $(a,\\ b)$.",
             pr(*t), [(pr(*c), "arith", ("Төвийн координатыг шууд бичжээ. Ингэвэл $C$ байрандаа үлдэхгүй.", "The coordinates of the centre were written directly. Then $C$ does not stay in place.")), (pr(-t[0], -t[1]), "sign", ("Хасах дараалал эсрэг байна. $C$-г буцааж орлуулж шалгаарай.", "The subtraction is the wrong way round. Put $C$ back and check.")), (pr(*rc), "arith", ("Энэ бол $C$ цэгийг координатын эхийг тойруулан эргүүлсэн дүрс.", "That is the image of $C$ under the rotation about the origin."))],
             (f"$C$ байрандаа үлдэнэ. Матрицын $2 \\times 2$ хэсэг нь $C$-г {pr(*rc)} цэгт шилжүүлэх тул ${vc(*rc)} + (a,\\ b) = {vc(*c)}$. Эндээс $(a,\\ b) = {vc(*t)}$.", f"$C$ stays in place. The $2 \\times 2$ part of the matrix takes $C$ to {pr(*rc)}, so ${vc(*rc)} + (a,\\ b) = {vc(*c)}$. This gives $(a,\\ b) = {vc(*t)}$."),
             ("Эргүүлэлтийн төв хаана шилжих ёстой вэ?", "Where must the centre of the rotation go?"),
             [f"Eq({s(rc[i])} + ({t[i]}), {c[i]})" for i in (0, 1)] + ck(M, c, rc))


# ---------------------------------------------------------------- E
EE = Part("E", 2, ("Дараалсан хувиргалт", "One transformation after another"),
          ("Эхлээд $A$, дараа нь $B$ хувиргалтыг хийх матриц нь $BA$. Цэгт хамгийн ойр зогсох матриц түрүүлж үйлчилнэ.", "Doing $A$ first and then $B$ has the matrix $BA$. The matrix that stands next to the point acts first."),
          ("Дараалсан хувиргалтын үржвэрийг зөв дарааллаар бичиж, нэг хувиргалтаар солих.", "Write a chain of transformations as a product in the right order and replace it by one."),
          ("Дарааллыг сольбол ихэвчлэн өөр үр дүн гарна. Нэг цэгийг алхам алхмаар дагаж шалгаарай.", "Changing the order usually changes the result. Follow one point step by step to check."))


@EE.kind("figure", 2, [(FX, R90), (R90, FX), (FD, R270)])
def _(F1, N):
    T = mm(N, F1)
    sh = [(2, 1), (5, 1), (2, 5)]
    mid, fin = [act(F1, p) for p in sh], [act(T, p) for p in sh]
    oth = [M for M in dict.fromkeys((T, neg(N), tr(N), FA, FD, R180)) if M != N and M != I2][:4]
    fb = lambda M: ("Энэ матриц улбар шар гурвалжныг шууд цэнхэрт шилжүүлнэ. Хоёр дахь алхмын матрицыг асуусан.", "This matrix takes the orange triangle straight to the blue one. The matrix of the second step is asked for.") if M == T else (f"Энэ бол {EIGHT[M][0]}. Завсрын гурвалжны нэг оройг үржүүлж шалгаарай.", f"This is {EIGHT[M][1]}. Multiply it by a corner of the triangle in between and check.")
    return P(f"Зурагт улбар шар $ABC$ гурвалжинг эхлээд {DO[F1][0]}. Гарсан гурвалжинг $M$ матрицаар хувиргахад цэнхэр $A'B'C'$ гурвалжин гарчээ. $M$ матрицыг олоорой.", f"The orange triangle $ABC$ in the figure was first {DO[F1][1]}. The matrix $M$ then turned the result into the blue triangle $A'B'C'$. Find the matrix $M$.",
             mk(N), [(mk(M), "example", fb(M)) for M in oth],
             (f"Эхний алхмын дараа $A$, $B$ цэг {pr(*mid[0])}, {pr(*mid[1])} цэгт очно. Тэдгээр нь дараа нь $A'{vc(*fin[0])}$, $B'{vc(*fin[1])}$ болсон. Хоёр дахь алхам нь {EIGHT[N][0]}: {mk(N)}.", f"After the first step $A$ and $B$ are at {pr(*mid[0])} and {pr(*mid[1])}. These then went to $A'{vc(*fin[0])}$ and $B'{vc(*fin[1])}$. The second step is {EIGHT[N][1]}: {mk(N)}."),
             ("Эхний алхмын дараах гурвалжинг ноорог дээр зураарай.", "Sketch the triangle after the first step."),
             ck(N, mid[0], fin[0]) + ck(N, mid[1], fin[1]) + ck(N, mid[2], fin[2]), fig=images(sh, T, (-6, 6), (-6, 6), names="ABC"))


@EE.kind("find-the-mistake", 1, [(FX, ((1, 2), (0, 1)), (3, 1)), (R90, ((3, 0), (0, 1)), (2, 1)), (((2, 1), (0, 1)), FD, (1, 3))])
def _(A1, B1, p):
    AB, BA = mm(A1, B1), mm(B1, A1)
    bad, good, m1 = act(AB, p), act(BA, p), act(A1, p)
    assert bad != good
    return P(f"Дүрсийг эхлээд $A = {mat(*A1)}$, дараа нь $B = {mat(*B1)}$ матрицаар хувиргав. Сараа нийлмэл хувиргалтын матрицыг $AB$ гэж бодоод {pr(*p)} цэгийн дүрсийг {pr(*bad)} гэжээ. Зөв дүрсийг бичээрэй.", f"A figure is moved first by the matrix $A = {mat(*A1)}$ and then by $B = {mat(*B1)}$. Saraa took $AB$ for the single matrix and got {pr(*bad)} for the image of {pr(*p)}. Write the correct image.",
             pr(*good), [(pr(*bad), "order", ("Энэ бол Сараагийн хариу. $AB$ үржвэрт $B$ түрүүлж үйлчилнэ.", "That is Saraa's answer. In the product $AB$ the matrix $B$ acts first.")), (pr(*m1), "arith", ("Зөвхөн $A$-г хэрэглэжээ.", "Only $A$ was used.")), (pr(*act(B1, p)), "arith", ("Зөвхөн $B$-г хэрэглэжээ.", "Only $B$ was used.")), (pr(*rs(good)), "swap")],
             (f"$A$ түрүүлж үйлчилнэ: {pr(*p)} цэг {pr(*m1)} болно. Дараа нь $B$ үүнийг {pr(*good)} болгоно. Нийлмэл матриц нь $BA = {mat(*BA)}$.", f"$A$ acts first: {pr(*p)} becomes {pr(*m1)}. Then $B$ turns this into {pr(*good)}. The single matrix is $BA = {mat(*BA)}$."),
             ("Цэгийг эхлээд $A$-аар, гарсан цэгийг $B$-ээр хувиргаарай.", "Move the point by $A$ first, then move the result by $B$."),
             ck(A1, p, m1) + ck(B1, m1, good) + ck(BA, p, good))


_big = lambda k: ((k, 0), (0, k))
CARD = {FX: ("$x$ тэнхлэгийн хувьд тэгш хэм", "reflection in the $x$-axis"), FY: ("$y$ тэнхлэгийн хувьд тэгш хэм", "reflection in the $y$-axis"),
        R90: (f"координатын эхийг тойрсон цагийн зүүний эсрэг $90{D}$-ын эргүүлэлт", f"rotation of $90{D}$ counterclockwise about the origin"), R180: (f"координатын эхийг тойрсон $180{D}$-ын эргүүлэлт", f"rotation of $180{D}$ about the origin"),
        **{_big(k): (f"координатын эх төвтэй, ${k}$ коэффициенттэй гомотет", f"enlargement from the origin with ratio ${k}$") for k in (2, 3)}}
ALL6 = ("Дараалал үр дүнг өөрчлөхгүй гэж үзжээ. Хоёр өөр дарааллыг цэг дээр шалгаарай.", "This takes the order not to matter. Check two different orders on the point.")
ONE6 = ("Нэг дарааллыг л олжээ. Байраа сольж болох үйлдэл бий.", "Only one order was found. Some of the moves can change places.")
MISS = ("Зарим дарааллыг орхижээ. Зургаан дарааллыг бүгдийг жагсаагаарай.", "Some orders were missed. List all six orders.")


@EE.kind("multi-step", 3, [
    ((FX, R90, _big(2)), (3, 1), (2, 6), [(6, ALL6), (1, ONE6), (2, MISS)],
     ("Гомотетыг хаана нь ч хийсэн үр дүн ижил, тиймээс $A$ ба $B$-ийн дараалал л чухал. $A$ нь $B$-ээс түрүүлбэл $(3,\\ 1) \\to (3,\\ -1) \\to (1,\\ 3)$, гомотеттой хамт $(2,\\ 6)$. $B$ түрүүлбэл $(3,\\ 1) \\to (-1,\\ 3) \\to (-1,\\ -3)$, гомотеттой хамт $(-2,\\ -6)$. $A$ нь $B$-ээс түрүүлэх дараалал $6 : 2 = 3$ бий",
      "The enlargement gives the same result wherever it stands, so only the order of $A$ and $B$ matters. With $A$ before $B$: $(3,\\ 1) \\to (3,\\ -1) \\to (1,\\ 3)$, and with the enlargement $(2,\\ 6)$. With $B$ before $A$: $(3,\\ 1) \\to (-1,\\ 3) \\to (-1,\\ -3)$, and with the enlargement $(-2,\\ -6)$. There are $6 : 2 = 3$ orders with $A$ before $B$")),
    ((FX, FY, R90), (3, 1), (1, -3), [(6, ALL6), (2, ("Эргүүлэлтийг хамгийн сүүлд хийх дарааллуудыг л тоолжээ. Түрүүлж хийхийг бас шалгаарай.", "Only the orders with the rotation last were counted. Check the rotation first too.")), (1, ONE6)],
     (f"$A$, $B$ дараалан орвол нийлээд $180{D}$-ын эргүүлэлт болно. $C$ тэдний өмнө эсвэл хойно байвал нийт $270{D}$, цэг $(1,\\ -3)$-д очно. Ийм дараалал $ABC$, $BAC$, $CAB$, $CBA$. $C$ дунд нь байвал $ACB$ ба $BCA$ хоёулаа цэгийг $(-1,\\ 3)$-д хүргэнэ",
      f"When $A$ and $B$ stand next to each other, together they are a rotation of $180{D}$. With $C$ before or after them the whole turn is $270{D}$ and the point goes to $(1,\\ -3)$. These orders are $ABC$, $BAC$, $CAB$, $CBA$. With $C$ in the middle, $ACB$ and $BCA$ both take the point to $(-1,\\ 3)$")),
    ((R90, R180, _big(3)), (4, 1), (3, -12), [(1, ("Нэг дарааллыг л олжээ. Хоёр үйлдлийг сольж үзээрэй.", "Only one order was found. Try two of the moves the other way round.")), (3, MISS), (2, MISS)],
     (f"Нэг төвтэй эргүүлэлтүүд ба гомотетыг ямар ч дарааллаар хийсэн үр дүн ижил: нийт $90{D} + 180{D} = 270{D}$ эргэж, $3$ дахин томорно. $(4,\\ 1) \\to (1,\\ -4) \\to (3,\\ -12)$. Бүх $6$ дараалал тохирно",
      f"Rotations and an enlargement with the same centre give the same result in any order: a turn of $90{D} + 180{D} = 270{D}$ and lengths $3$ times as long. $(4,\\ 1) \\to (1,\\ -4) \\to (3,\\ -12)$. All $6$ orders work"))])
def _(Ms, p, q, wr, why):
    ends = [act(o[2], act(o[1], act(o[0], p))) for o in itertools.permutations(Ms)]
    k = ends.count(q)
    assert k == {FX: 4 if FY in Ms else 3, R90: 6}[Ms[0]] and all(v != k for v, _f in wr)
    T = [table(h, [[f"${l}$", CARD[M][i]] for l, M in zip("ABC", Ms)]) for i, h in enumerate((["Нэр", "Үйлдэл"], ["Name", "Move"]))]
    o = next(o for o in itertools.permutations(Ms) if act(o[2], act(o[1], act(o[0], p))) == q)
    m1 = act(o[0], p)
    m2 = act(o[1], m1)
    return P(f"Хүснэгтийн гурван үйлдлийг нэг нэг удаа, дараалан хийнэ. Боломжит $6$ дарааллаас хэд нь {pr(*p)} цэгийг {pr(*q)} цэгт хүргэх вэ?{T[0]}", f"The three moves in the table are done one after another, each of them once. How many of the $6$ possible orders take the point {pr(*p)} to {pr(*q)}?{T[1]}",
             n(k), [(n(v), "count", f) for v, f in wr],
             (f"{why[0]}.", f"{why[1]}."),
             ("Цэгийг хоёр өөр дарааллаар дагаарай. Байраа сольсон ч үр дүнг өөрчлөхгүй үйлдэл байна уу?", "Follow the point through two different orders. Are there moves that can change places without changing the result?"),
             ck(o[0], p, m1) + ck(o[1], m1, m2) + ck(o[2], m2, q))


LINE = {0: "$y = 0$", 45: "$y = x$", 90: "$x = 0$", 135: "$y = -x$", 60: "$y = \\sqrt{3}x$", 120: "$y = -\\sqrt{3}x$", 30: "$y = \\frac{\\sqrt{3}}{3}x$"}


def mirror(d):
    """The reflection in the line through the origin at d degrees."""
    c, s_ = sp.cos(2*sp.pi*d/180), sp.sin(2*sp.pi*d/180)
    return ((c, s_), (s_, -c))


@EE.kind("reverse", 3, [(90, 45, (135, 90, 0)), (270, 135, (45, 90, 0)), (120, 60, (120, 90, 30))])
def _(d, a, wr):
    L = mirror(a)
    assert all(sp.simplify(mm(L, FX)[i][j] - rot(d)[i][j]) == 0 for i in (0, 1) for j in (0, 1))
    e, v = act(rot(d), (1, 0)), (sp.cos(sp.pi*a/180), sp.sin(sp.pi*a/180))
    assert all(sp.simplify(x - y) == 0 for x, y in zip(act(L, v), v))
    return P(f"Дүрсийг эхлээд $x$ тэнхлэгийн хувьд, дараа нь координатын эхийг дайрсан $l$ шулууны хувьд тэгш хэмтэй хувиргав. Үр дүн нь координатын эхийг тойрсон цагийн зүүний эсрэг ${d}{D}$-ын эргүүлэлттэй ижил болжээ. $l$ шулууны тэгшитгэлийг бичээрэй.", f"A figure is reflected first in the $x$-axis and then in a line $l$ through the origin. The result is the same as a rotation of ${d}{D}$ counterclockwise about the origin. Write the equation of $l$.",
             LINE[a], [(LINE[w], "example", ("Энэ шулуунтай бол хоёр тэгш хэм бие биеэ арилгаж, дүрс байрандаа үлдэнэ.", "With this line the two reflections undo each other and the figure stays in place.") if w == 0 else (f"Энэ шулуунтай бол нийлээд цагийн зүүний эсрэг ${2*w % 360}{D}$-ын эргүүлэлт гарна.", f"With this line the two together give a rotation of ${2*w % 360}{D}$ counterclockwise.")) for w in wr],
             (f"$x$ тэнхлэгийн хувьд тэгш хэм $(1,\\ 0)$ цэгийг хөдөлгөхгүй. Тэгэхээр $l$-ийн хувьд тэгш хэм түүнийг эргүүлэлтийн дүрс болох {pr(*e)} цэгт шилжүүлнэ. $l$ нь энэ хоёр цэгийн тэгш хэмийн тэнхлэг: {LINE[a]}.", f"The reflection in the $x$-axis leaves $(1,\\ 0)$ in place. So the reflection in $l$ takes it to its image under the rotation, {pr(*e)}. The line $l$ is the mirror line of these two points: {LINE[a]}."),
             ("$(1,\\ 0)$ цэгийг хоёр алхмаар дагаарай. Эхний алхамд тэр хөдлөхгүй.", "Follow the point $(1,\\ 0)$ through both steps. The first step does not move it."),
             [f"Eq(simplify({s(e[0])}*{s(v[0])} + {s(e[1])}*{s(v[1])} - {s(v[0])}), 0)", f"Eq(2*{a}, {d})", f"Eq(simplify({s(e[0])} - cos(pi*{d}/180)), 0)"])


@EE.kind("multi-step", 2, [(FX, 50), (FY, 130), (FD, 200)])
def _(F1, d):
    S1, R_ = sp.Matrix(F1), lambda t: sp.Matrix(2, 2, lambda i, j: rot(t)[i][j])
    assert max(abs(sp.N(v)) for v in (S1 * R_(d) * S1 - R_(360 - d))) < 1e-12
    who = {FX: ("$x$ тэнхлэгийн", "the $x$-axis"), FY: ("$y$ тэнхлэгийн", "the $y$-axis"), FD: ("$y = x$ шулууны", "the line $y = x$")}[F1]
    w = [d, abs(180 - d), (180 + d) % 360, 2*d % 360]
    why = [("Эргэлтийн чиглэл хэвээр үлдсэн гэж үзжээ. Нэг цэгийг гурван алхмаар дагаж шалгаарай.", "This takes the direction of the turn to be unchanged. Follow one point through the three steps and check."), *[(f"$180{D}$-ыг хэрэглэх шаардлагагүй. Нэг цэгийг гурван алхмаар дагаж шалгаарай.", f"There is no reason to use $180{D}$. Follow one point through the three steps and check.")] * 2, ("Эргэлт нэг л удаа хийгдсэн, хоёр дахин авахгүй.", "The figure is turned only once, so the angle is not doubled.")]
    return P(f"Дүрсийг {who[0]} хувьд тэгш хэмтэй хувиргаад, координатын эхийг тойруулан цагийн зүүний эсрэг ${d}{D}$-аар эргүүлээд, дахин {who[0]} хувьд тэгш хэмтэй хувиргав. Энэ гурвыг цагийн зүүний эсрэг хэдэн градусын нэг эргүүлэлтээр сольж болох вэ? $0{D}$-аас $360{D}$ хүртэлх утга бичээрэй.", f"A figure is reflected in {who[1]}, rotated ${d}{D}$ counterclockwise about the origin, and reflected in {who[1]} again. The three can be replaced by one counterclockwise rotation. Through how many degrees? Give a value from $0{D}$ to $360{D}$.",
             f"${360 - d}{D}$", [(f"${x}{D}$", "sign", y) for x, y in zip(w, why)],
             (f"Толинд цагийн зүүний эсрэг эргэлт цагийн зүүний дагуу харагдана. Гурвын үр дүн нь цагийн зүүний дагуу ${d}{D}$, өөрөөр хэлбэл цагийн зүүний эсрэг $360{D} - {d}{D} = {360 - d}{D}$-ын эргүүлэлт.", f"In a mirror a counterclockwise turn looks clockwise. The three together are a turn of ${d}{D}$ clockwise, which is $360{D} - {d}{D} = {360 - d}{D}$ counterclockwise."),
             ("Цагийн зүүний эсрэг эргэж байгаа зүйл толинд ямар чиглэлд эргэж харагдах вэ?", "In which direction does something turning counterclockwise seem to turn in a mirror?"),
             [f"Eq(simplify(cos(-pi*{d}/180) - cos(pi*{360 - d}/180)), 0)", f"Eq(simplify(sin(-pi*{d}/180) - sin(pi*{360 - d}/180)), 0)"])


@EE.kind("reverse", 2, [(((1, 2), (0, 1)), (1, 3), 4), (((1, 0), (-3, 1)), (2, 1), 5), (((1, Q(1, 2)), (0, 1)), (-5, 4), 7)])
def _(M, p, k):
    q = p
    for _i in range(k):
        q = act(M, q)
    p1 = act(M, p)
    i = 0 if p1[0] != p[0] else 1
    st, tot, x = p1[i] - p[i], q[i] - p[i], "xy"[i]
    assert p1[1 - i] == p[1 - i] and tot == k * st
    return P(f"{pr(*p)} цэгийг $M = {mat(*M)}$ матрицаар хувиргаж, гарсан цэгийг дахин $M$-ээр хувиргаж, ингэж үргэлжлүүлэхэд {pr(*q)} цэгт хүрэв. $M$-ийг нийт хэдэн удаа хэрэглэсэн бэ?", f"The point {pr(*p)} is moved by the matrix $M = {mat(*M)}$, the result is moved by $M$ again, and so on, until the point {pr(*q)} is reached. How many times was $M$ used in all?",
             n(k), [(n(abs(tot)), "arith", ("Энэ бол нийт шилжилтийн хэмжээ. Нэг удаад хэд шилжихийг олоод хуваагаарай.", "That is the size of the whole shift. Find the shift of one move and divide.")), (n(k + 1), "count", ("Эхний цэгийг бас нэг удаад тооцжээ.", "The starting point was counted as a move too.")), (n(k - 1), "count", ("Сүүлийн удааг тоолоогүй байна.", "The last move was not counted."))],
             (f"Нэг удаа хувиргахад {pr(*p)} цэг {pr(*p1)} болно. ${x}$ координатын өөрчлөлт ${ex(st)}$, нөгөө координат хэвээр. Тиймээс дараагийн удаа бүр яг ийм шилжилт гарна. Нийт өөрчлөлт ${ex(tot)}$, иймд ${ex(tot)} : {b_(st)} = {k}$ удаа.", f"One move takes {pr(*p)} to {pr(*p1)}. The coordinate ${x}$ changes by ${ex(st)}$ and the other one stays, so every later move gives the same shift. The whole change is ${ex(tot)}$, and ${ex(tot)} : {b_(st)} = {k}$ times."),
             ("Нэг удаа хувиргахад аль координат хэвээр үлдэж, нөгөө нь хэрхэн өөрчлөгдөх вэ?", "In one move, which coordinate stays, and how does the other change?"),
             [f"Eq({s(p[i])} + {k}*{s(st)}, {s(q[i])})"] + ck(M, p, p1))


@EE.kind("figure", 3, [((1, 3), 2, (7, -3), 2), ((-4, 1), 2, (5, -2), -1), ((4, 1), Q(1, 2), (2, 2), 4)])
def _(a, k, b, m):
    k, m = Q(k), Q(m)
    f = lambda A_, k_, B_, m_: tuple((B_[i]*(1 - m_) + m_*A_[i]*(1 - k_)) / (1 - k_*m_) for i in (0, 1))
    c, bad = f(a, k, b, m), f(b, m, a, k)
    x1 = tuple(a[i] + k*(c[i] - a[i]) for i in (0, 1))
    assert tuple(b[i] + m*(x1[i] - b[i]) for i in (0, 1)) == c
    p0 = tuple(a[i]*(1 - k) for i in (0, 1))
    t = tuple(b[i]*(1 - m) + m*p0[i] for i in (0, 1))
    mid = tuple(Q(a[i] + b[i], 2) for i in (0, 1))
    return P(f"Дүрсийг эхлээд зурагт өгсөн $A$ төвтэй ${rat(k)}$ коэффициенттэй гомотетоор, дараа нь $B$ төвтэй ${rat(m)}$ коэффициенттэй гомотетоор хувиргав. Хоёрыг нэг гомотетоор сольж болно. Түүний төвийн координатыг бичээрэй.", f"A figure is enlarged from the point $A$ in the figure with ratio ${rat(k)}$ and then from the point $B$ with ratio ${rat(m)}$. The two can be replaced by one enlargement. Write the coordinates of its centre.",
             pr(*c), [(pr(*bad), "order", ("Гомотетуудыг эсрэг дарааллаар хийжээ.", "The enlargements were done in the other order.")), (pr(*mid), "example", ("Энэ бол $AB$ хэрчмийн дундаж цэг. Түүнийг хоёр алхмаар дагаад үзээрэй, байрандаа буцаж ирэхгүй.", "That is the midpoint of $AB$. Follow it through both steps: it does not come back to its place.")), (pr(*t), "arith", ("Энэ бол координатын эхийн эцсийн дүрс, төв биш.", "That is where the origin ends up, not the centre."))],
             (f"Эхний алхам $(x,\\ y)$-г $({lin(k, p0[0])},\\ {lin(k, p0[1], 'y')})$ болгоно. Хоёр дахь алхмын дараа $({lin(k*m, t[0])},\\ {lin(k*m, t[1], 'y')})$. Төв байрандаа үлдэх тул $x = {lin(k*m, t[0])}$, $y = {lin(k*m, t[1], 'y')}$. Эндээс {pr(*c)}.", f"The first step turns $(x,\\ y)$ into $({lin(k, p0[0])},\\ {lin(k, p0[1], 'y')})$. After the second step it is $({lin(k*m, t[0])},\\ {lin(k*m, t[1], 'y')})$. The centre stays in place, so $x = {lin(k*m, t[0])}$ and $y = {lin(k*m, t[1], 'y')}$. This gives {pr(*c)}."),
             ("$(x,\\ y)$ цэгийг хоёр алхмаар дагаад, байрандаа буцаж ирэх нөхцөлийг бичээрэй.", "Follow a point $(x,\\ y)$ through both steps and write the condition that it returns to its place."),
             [f"Eq({s(b[i])} + {s(m)}*({s(a[i])} + {s(k)}*({s(c[i])} - {s(a[i])}) - {s(b[i])}), {s(c[i])})" for i in (0, 1)],
             fig=plane(points=[(*a, "A"), (*b, "B")], x=(-6, 8), y=(-6, 6)))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Хувиргалтыг таних", "Recognising a transformation"),
          ("Тодорхойлогч талбай ба чиглэлийг, баганын урт хэмжээ өөрчлөгдсөн эсэхийг, $(1,\\ 0)$ цэгийн дүрс өнцгийг хэлнэ.", "The determinant tells about area and orientation, the length of the columns about size, and the image of $(1,\\ 0)$ about the angle."),
          ("Матриц, зураг эсвэл шинж чанараар өгсөн хувиргалт юу хийдгийг тодорхойлох.", "Say what a transformation given by a matrix, a picture or a property does."),
          ("Шалгах дараалал: тодорхойлогч, багануудын урт ба перпендикуляр эсэх, дараа нь $(1,\\ 0)$ цэгийн дүрс.", "Check in this order: the determinant, the lengths of the columns and whether they are perpendicular, then the image of $(1,\\ 0)$."))


@FF.kind("figure", 2, [(((1, -1), (1, 1)), r2, 45), (((-2, -2), (2, -2)), 2*r2, 135), (((0, 3), (-3, 0)), 3, 270)])
def _(M, k, d):
    assert all(sp.simplify(k*rot(d)[i][j] - M[i][j]) == 0 for i in (0, 1) for j in (0, 1))
    f = lambda u, v: f"$({ex(u)},\\ {v}{D})$"
    a, b = M[0][0], M[1][0]
    return P(f"Зурагт улбар шар вектор нь $(1,\\ 0)$, цэнхэр вектор нь $(0,\\ 1)$ цэгийн дүрсийг заана. Энэ хувиргалт координатын эхийг тойрсон цагийн зүүний эсрэг $\\theta$ өнцгийн эргүүлэлт ба координатын эх төвтэй $k$ коэффициенттэй гомотет хоёроос бүтнэ. $k > 0$, $0{D} \\le \\theta < 360{D}$. $(k,\\ \\theta)$ хосыг бичээрэй.", f"In the figure the orange vector points to the image of $(1,\\ 0)$ and the blue vector to the image of $(0,\\ 1)$. The transformation is made of a rotation through $\\theta$ counterclockwise about the origin and an enlargement from the origin with ratio $k$. Here $k > 0$ and $0{D} \\le \\theta < 360{D}$. Write the pair $(k,\\ \\theta)$.",
             f(k, d), [(f(k, 360 - d), "sign", ("Өнцгийг цагийн зүүний дагуу хэмжсэн байна.", "The angle was measured clockwise.")), (f(k**2, d), "arith", ("Энэ бол $k^2$, талбайн өөрчлөлт. $k$ нь векторын урт.", "That is $k^2$, the change of area. The ratio $k$ is the length of the vector.")), (f(k, (d + 90) % 360), "swap", ("Энэ бол цэнхэр векторын өнцөг. $\\theta$ нь улбар шар векторын өнцөг.", "That is the angle of the blue vector. The angle $\\theta$ belongs to the orange one."))] + ([(f(k, 180 - d), "arith", (f"Энэ бол улбар шар векторын $x$ тэнхлэгийн сөрөг хэсэгтэй үүсгэх өнцөг. Эерэг хэсгээс нь хэмжинэ.", "That is the angle with the negative part of the $x$-axis. It is measured from the positive part."))] if d == 135 else []),
             (f"$(1,\\ 0)$ цэгийн дүрс {pr(a, b)}. Энэ векторын урт $k = {ex(k)}$, $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг хэмжсэн өнцөг $\\theta = {d}{D}$.", f"The image of $(1,\\ 0)$ is {pr(a, b)}. The length of this vector is $k = {ex(k)}$, and its angle with the positive $x$-axis, measured counterclockwise, is $\\theta = {d}{D}$."),
             ("Улбар шар вектор анх $1$ урттай, $x$ тэнхлэгийн дагуу байсан.", "The orange vector started with length $1$ along the $x$-axis."),
             [f"Eq(simplify({s(k)}*cos(pi*{d}/180)), {a})", f"Eq(simplify({s(k)}*sin(pi*{d}/180)), {b})"], fig=basis(M, (-4, 4), (-4, 4)))


@FF.kind("reverse", 3, [("r", (3, 4), 5, -1, (4, -3)), ("l", (5, 12), 13, -1, (-12, 5)), ("r", (-6, 8), 10, 1, (-8, -6))])
def _(side, c, L, sgn, km):
    K, m = sp.symbols("k m")
    M = ((c[0], "k"), (c[1], "m")) if side == "r" else (("k", c[0]), ("m", c[1]))
    dt = c[0]*m - K*c[1] if side == "r" else K*c[1] - c[0]*m
    sol = [t for t in sp.solve([K*c[0] + m*c[1], K**2 + m**2 - L*L], [K, m]) if dt.subs({K: t[0], m: t[1]}) * sgn > 0]
    assert sol == [km] and c[0]**2 + c[1]**2 == L*L
    o = ("дүрсийг толинд туссан мэт болгоно", "mirrors every figure") if sgn < 0 else ("дүрсийг толинд туссан мэт болгохгүй", "does not mirror any figure")
    dv = dt.subs({K: km[0], m: km[1]})
    return P(f"${mat(*M)}$ матриц бүх хэрчмийн уртыг ${L}$ дахин өсгөж, {o[0]}. $(k,\\ m)$ хосыг олоорой.", f"The matrix ${mat(*M)}$ makes every segment ${L}$ times as long and {o[1]}. Find the pair $(k,\\ m)$.",
             pr(*km), [(pr(-km[0], -km[1]), "sign", ("Урт зөв боловч тодорхойлогчийн тэмдэг эсрэг гарна.", "The lengths are right, but the determinant gets the opposite sign.")), (pr(c[1], c[0]), "swap", ("Хоёр багана хоорондоо перпендикуляр биш болно. Тэгвэл бүх хэрчим ижил дахин өсөхгүй.", "The two columns are then not perpendicular, so not every segment grows by the same factor.")), (pr(*c), "example", ("Хоёр багана ижил бол хавтгай нэг шулуун болж хавтгайрна.", "With two equal columns the plane is flattened onto a line."))],
             (f"Өгсөн баганын урт ${L}$. Нөгөө багана нь түүнд перпендикуляр, мөн ${L}$ урттай: {pr(*km)} эсвэл {pr(-km[0], -km[1])}. Тодорхойлогч {'сөрөг' if sgn < 0 else 'эерэг'} байх ёстой. {pr(*km)} үед тодорхойлогч ${dv}$, иймд энэ нь тохирно.", f"The given column has length ${L}$. The other column is perpendicular to it and also has length ${L}$: {pr(*km)} or {pr(-km[0], -km[1])}. The determinant must be {'negative' if sgn < 0 else 'positive'}. For {pr(*km)} it is ${dv}$, so this is the one."),
             ("Багануудын урт ба хоорондох өнцөг ямар байх ёстой вэ? Дараа нь тодорхойлогчийн тэмдгийг шалгаарай.", "What must the lengths of the columns and the angle between them be? Then check the sign of the determinant."),
             [f"Eq(({km[0]})**2 + ({km[1]})**2, {L}**2)", f"Eq(({km[0]})*({c[0]}) + ({km[1]})*({c[1]}), 0)", f"{dv} {'<' if sgn < 0 else '>'} 0"])


@FF.kind("reverse", 3, [
    (90, 3, 1, ("$O$ оройдоо тэгш өнцөгтэй гурвалжин бөгөөд $OP' = 3OP$", "has a right angle at $O$, and $OP' = 3OP$"), (f"$O$ дээрх өнцөг $90{D}$, $OP' = 3OP$", f"The angle at $O$ is $90{D}$ and $OP' = 3OP$"),
     [(((0, 3), (-3, 0)), ("Эсрэг зүгт эргүүлжээ. $(1,\\ 0)$ цэг $x$ тэнхлэгийн доод талд очно.", "This turns the other way. The point $(1,\\ 0)$ goes below the $x$-axis.")), (R90, ("Өнцөг зөв боловч $OP' = OP$ гарна.", "The angle is right, but here $OP' = OP$.")), (((0, 3), (3, 0)), ("$(1,\\ 1)$ цэгийг шалгаарай. Дүрс нь $OP$ шулуун дээр үлдэж, гурвалжин гарахгүй.", "Check the point $(1,\\ 1)$. Its image stays on the line $OP$ and there is no triangle."))]),
    (-60, 1, -1, ("зөв гурвалжин", "is equilateral"), (f"$O$ дээрх өнцөг $60{D}$, $OP' = OP$", f"The angle at $O$ is $60{D}$ and $OP' = OP$"),
     [(rot(60), ("Эсрэг зүгт эргүүлжээ. $(1,\\ 0)$ цэг $x$ тэнхлэгийн дээд талд очно.", "This turns the other way. The point $(1,\\ 0)$ goes above the $x$-axis.")), (rot(-30), (f"$O$ дээрх өнцөг $30{D}$ болно. Зөв гурвалжинд $60{D}$ байдаг.", f"The angle at $O$ is then $30{D}$. In an equilateral triangle it is $60{D}$.")), (mirror(-30), ("Энэ бол тэгш хэм. Тэнхлэг дээрх цэгүүд байрандаа үлдэж, гурвалжин гарахгүй.", "This is a reflection. The points of its axis stay in place and there is no triangle."))]),
    (45, r2, 1, ("$P$ оройдоо тэгш өнцөгтэй, адил хажуут гурвалжин", "is isosceles with its right angle at $P$"), (f"$O$ дээрх өнцөг $45{D}$, $OP$ нь катет, $OP'$ нь гипотенуз тул $OP' = \\sqrt{{2}}\\,OP$", f"The angle at $O$ is $45{D}$. $OP$ is a leg and $OP'$ the hypotenuse, so $OP' = \\sqrt{{2}}\\,OP$"),
     [(((1, 1), (-1, 1)), ("Эсрэг зүгт эргүүлжээ. $(1,\\ 0)$ цэг $x$ тэнхлэгийн доод талд очно.", "This turns the other way. The point $(1,\\ 0)$ goes below the $x$-axis.")), (rot(45), ("Ингэвэл $OP' = OP$ болно. Харин $OP'$ гипотенуз байх ёстой.", "Then $OP' = OP$, but $OP'$ has to be the hypotenuse.")), (R90, ("Тэгш өнцөг $O$ оройд гарна. $P$ оройд байх ёстой.", "The right angle is then at $O$. It has to be at $P$."))])])
def _(d, k, up, what, how, wr):
    M = tuple(tuple(sp.simplify(k*v) for v in r) for r in rot(d))
    x, y = sp.symbols("x y", real=True)
    f = lambda N: act(N, (x, y))

    def fits(N):
        """The triangle is the one described for every P, by the squares of its sides."""
        u, v = f(N)
        op, oq, pq = (sp.expand(e) for e in (x*x + y*y, u*u + v*v, (u - x)**2 + (v - y)**2))
        want = {90: (9*op, 10*op), -60: (op, op), 45: (2*op, op)}[d]
        return sp.simplify(oq - want[0]) == 0 and sp.simplify(pq - want[1]) == 0 and act(N, (1, 0))[1] * up > 0
    assert fits(M) and not any(fits(N) for N, _t in wr)
    e1, e2 = act(M, (1, 0)), act(M, (0, 1))
    side, turn = (("дээд", "above"), ("эсрэг", "counterclockwise")) if up > 0 else (("доод", "below"), ("дагуу", "clockwise"))
    size = (f", дараа нь {n(k)} коэффициенттэй гомотет хийх", f" followed by an enlargement with ratio {n(k)}") if k != 1 else ("", "")
    return P(f"$2 \\times 2$ хэмжээтэй $M$ матриц $P$ цэгийг $P'$ цэгт шилжүүлнэ. Координатын эх $O$-оос бусад ямар ч $P$ цэгийн хувьд $OPP'$ нь {what[0]} байна. $M$ нь $(1,\\ 0)$ цэгийг $x$ тэнхлэгийн {side[0]} талд гаргана. $M$ матрицыг олоорой.", f"A $2 \\times 2$ matrix $M$ takes a point $P$ to the point $P'$. For every point $P$ other than the origin $O$ the triangle $OPP'$ {what[1]}. $M$ takes $(1,\\ 0)$ to a point {side[1]} the $x$-axis. Find the matrix $M$.",
             mk(M), [(mk(N), "example", t) for N, t in wr],
             (f"{how[0]}. Энэ нь бүх цэгийн хувьд ижил тул $M$ нь координатын эхийг тойруулан цагийн зүүний {turn[0]} ${abs(d)}{D}$ эргүүлэх{size[0]} хувиргалт. $(1,\\ 0)$ цэгийн дүрс {pr(*e1)}, $(0,\\ 1)$ цэгийн дүрс {pr(*e2)}, иймд $M$ нь {mk(M)}.", f"{how[1]}. This is the same for every point, so $M$ is a rotation of ${abs(d)}{D}$ {turn[1]} about the origin{size[1]}. The image of $(1,\\ 0)$ is {pr(*e1)} and the image of $(0,\\ 1)$ is {pr(*e2)}, so $M$ is {mk(M)}."),
             ("$O$ дээрх өнцөг хэд вэ? $OP'$ урт $OP$-ээс хэд дахин их вэ?", "What is the angle at $O$? How many times as long as $OP$ is $OP'$?"),
             ck(M, (1, 0), e1) + ck(M, (0, 1), e2))


@FF.kind("figure", 3, [(((1, 1), (1, -1)), [(-2, 1), (1, 1), (-2, 3)]), (((2, -1), (1, 1)), [(1, -4), (2, -4), (0, -2)]), (((1, 2), (1, -1)), [(-1, 1), (1, 1), (-1, 3)])])
def _(M, T):
    im = [act(M, p) for p in T]
    ar = lambda t: Q((t[1][0]-t[0][0])*(t[2][1]-t[0][1]) - (t[2][0]-t[0][0])*(t[1][1]-t[0][1]), 2)
    d, u, v = det(M), ar(T), abs(ar(im))
    assert ar(im) == d * u and u > 0
    way = ("харин $A'$, $B'$, $C'$ нь цагийн зүүний дагуу", "and $A'$, $B'$, $C'$ clockwise") if d < 0 else ("$A'$, $B'$, $C'$ нь мөн адил", "and $A'$, $B'$, $C'$ do the same")
    return P("Зурагт $2 \\times 2$ матриц улбар шар $ABC$ гурвалжинг цэнхэр $A'B'C'$ гурвалжинд шилжүүлсэн. Матрицын тодорхойлогчийн утгыг олоорой.", "In the figure a $2 \\times 2$ matrix takes the orange triangle $ABC$ to the blue triangle $A'B'C'$. Find the determinant of the matrix.",
             n(d), [(n(-d), "sign", ("Тэмдгийг дахин шалгаарай. $A$, $B$, $C$ ба $A'$, $B'$, $C'$ оройнууд нэг зүгт эргэж байна уу?", "Check the sign again. Do $A$, $B$, $C$ and $A'$, $B'$, $C'$ go round the same way?")), (n(1 / Q(d)), "swap", ("Харьцааг эсрэгээр авчээ. Шинэ талбайг хуучинд хуваана.", "The ratio is upside down. Divide the new area by the old one.")), (n(Q(d)**2), "arith", ("Талбайн харьцааг квадрат зэрэгт дэвшүүлжээ.", "The ratio of the areas was squared."))],
             (f"$ABC$-ийн талбай ${rat(u)}$, $A'B'C'$-ийн талбай ${rat(v)}$, тиймээс $|\\det M| = {rat(v / u)}$. $A$, $B$, $C$ цагийн зүүний эсрэг дараалалтай, {way[0]}. Иймд $\\det M = {d}$.", f"The area of $ABC$ is ${rat(u)}$ and that of $A'B'C'$ is ${rat(v)}$, so $|\\det M| = {rat(v / u)}$. The corners $A$, $B$, $C$ go round counterclockwise, {way[1]}. So $\\det M = {d}$."),
             ("Матрицыг олох шаардлагагүй. Талбайн харьцаа ба оройнуудын эргэх зүгийг хараарай.", "There is no need to find the matrix. Look at the ratio of the areas and at the way the corners go round."),
             [f"Eq({s(M[0][0])}*{s(M[1][1])} - {s(M[0][1])}*{s(M[1][0])}, {d})", f"Eq({s(v)}/{s(u)}, Abs({d}))"], fig=images(T, M, (-3, 9), (-6, 5), names="ABC"))


SH = ((1, 2), (0, 1))


@FF.kind("explain", 2, [
    ("S", ("$M$ нь $2 \\times 2$ матриц. «$\\det M = 1$ бол $M$ нь координатын эхийг тойрсон эргүүлэлт.»", "$M$ is a $2 \\times 2$ matrix. “If $\\det M = 1$, then $M$ is a rotation about the origin.”"),
     [(f"{mk(SH)} матрицын тодорхойлогч $1$. Түүний хоёр дахь баганын уртыг олоод үзээрэй.", f"The determinant of {mk(SH)} is $1$. Find the length of its second column."), (f"{mk(R90)} матрицын тодорхойлогчийг бодоод үзээрэй.", f"Work out the determinant of {mk(R90)}.")],
     (f"{mk(R90)} нь эргүүлэлт, тодорхойлогч нь $1$. Харин {mk(SH)} матрицын тодорхойлогч бас $1$ боловч $(0,\\ 1)$ цэгийг $(2,\\ 1)$ цэгт шилжүүлж, уртыг өөрчилнө. Иймд заримдаа үнэн.", f"{mk(R90)} is a rotation and its determinant is $1$. But {mk(SH)} also has determinant $1$, and it takes $(0,\\ 1)$ to $(2,\\ 1)$, which changes the length. So it is sometimes true."),
     ("Тодорхойлогч зөвхөн талбай ба чиглэлийг хэлнэ. Уртыг хэлж чадах уу?", "The determinant only tells about area and orientation. Can it tell about lengths?"),
     (("зөвхөн нэгж матрицын хувьд", "only for the identity matrix"), "example", (f"{mk(R90)} матриц дээр шалгаарай.", f"Check the matrix {mk(R90)}."))),
    ("N", ("Дүрсийг координатын эхийг дайрсан нэг шулууны хувьд, дараа нь ийм өөр нэг шулууны хувьд тэгш хэмтэй хувиргав. «Үр дүнг координатын эхийг дайрсан гурав дахь шулууны хувьд тэгш хэмээр сольж болно.»", "A figure is reflected in one line through the origin and then in another line through the origin. “The result can be replaced by a reflection in some third line through the origin.”"),
     [("Хоёр матрицын үржвэрийн тодорхойлогчийн тэмдгийг олоод үзээрэй.", "Find the sign of the determinant of the product of the two matrices."), ("Нэг ч ийм хос байхгүй. Тодорхойлогчуудыг үржүүлээд үзээрэй.", "There is no such pair at all. Multiply the determinants.")],
     ("Тэгш хэм бүрийн тодорхойлогч $-1$. Үржвэрийн тодорхойлогч $(-1) \\cdot (-1) = 1$, харин тэгш хэмийнх $-1$ байх ёстой. Иймд хэзээ ч үнэн биш, үр дүн нь эргүүлэлт.", "Each reflection has determinant $-1$. The product has determinant $(-1) \\cdot (-1) = 1$, but a reflection must have $-1$. So it is never true: the result is a rotation."),
     ("Тэгш хэмийн тодорхойлогч хэд вэ? Хоёр матрицыг үржүүлэхэд юу болох вэ?", "What is the determinant of a reflection? What happens when two such matrices are multiplied?"),
     (("зөвхөн перпендикуляр шулуунуудын хувьд", "only for perpendicular lines"), "example", (f"Перпендикуляр хоёр шулууны үед $180{D}$-ын эргүүлэлт гарна, энэ нь шулууны хувьд тэгш хэм биш.", f"For two perpendicular lines the result is a rotation of $180{D}$, which is not a reflection in a line."))),
    ("A", ("Дүрсийг координатын эхийг тойруулан хоёр удаа, өөр өөр өнцгөөр эргүүлэв. «Хоёр эргүүлэлтийн дарааллыг сольсон ч үр дүн өөрчлөгдөхгүй.»", "A figure is rotated about the origin twice, through different angles. “Changing the order of the two rotations does not change the result.”"),
     [("Хоёр өнцгийг нэмэхэд дараалал нөлөөлөх эсэхийг бодоорой.", "Think whether the order matters when two angles are added."), (f"$30{D}$, дараа нь $50{D}$. Одоо $50{D}$, дараа нь $30{D}$. Нийт хэдэн градус эргэсэн бэ?", f"Turn $30{D}$, then $50{D}$. Now turn $50{D}$, then $30{D}$. How many degrees is it in all?")],
     ("Хоёр эргүүлэлт нэг төвтэй тул өнцгүүд нэмэгдэнэ. $\\alpha + \\beta = \\beta + \\alpha$ тул үр дүн ижил. Матрицын үржвэрт дараалал ихэвчлэн чухал ч энд үргэлж үнэн.", "Both rotations have the same centre, so the angles add. Since $\\alpha + \\beta = \\beta + \\alpha$, the result is the same. Order usually matters for matrices, but here the statement is always true."),
     ("Хоёр эргүүлэлт нийлээд ямар өнцгийн эргүүлэлт болох вэ?", "Through what angle do the two rotations turn the figure together?"),
     (("зөвхөн тэгш өнцгийн хувьд", "only for right angles"), "example", (f"$30{D}$ ба $50{D}$ дээр шалгаад үзээрэй.", f"Check it for $30{D}$ and $50{D}$.")))])
def _(*a):
    return freq(*a)


@FF.kind("multi-step", 2, [(5, 3, 2), (4, 2, -3), (3, 2, Q(1, 2))])
def _(f, r, k):
    k = Q(k)
    d = (-1)**f * k**2
    sq = (f"\\left({rat(k)}\\right)^2" if k.q > 1 else f"({rat(k)})^2" if k < 0 else f"{rat(k)}^2") + f" = {rat(k**2)}"
    return P(f"Дүрсэд дараалан ${f}$ удаа координатын эхийг дайрсан шулууны хувьд тэгш хэм, ${r}$ удаа координатын эхийг тойрсон эргүүлэлт, нэг удаа координатын эх төвтэй ${rat(k)}$ коэффициенттэй гомотет хийв. Бүгдийг нэг матрицаар бичвэл түүний тодорхойлогч хэд вэ?", f"A figure goes through ${f}$ reflections in lines through the origin, ${r}$ rotations about the origin and one enlargement from the origin with ratio ${rat(k)}$. All of them are written as one matrix. What is its determinant?",
             n(d), [(n(-d), "sign", ("Тэгш хэм бүр тодорхойлогчийн тэмдгийг нэг удаа солино. Тэдгээрийг дахин тоолоорой.", "Every reflection changes the sign of the determinant once. Count them again.")), (n((-1)**f * k), "arith", ("Гомотетын тодорхойлогч $k$ биш, $k^2$.", "The determinant of an enlargement is $k^2$, not $k$.")), (n((-1)**f), "arith", ("Гомотетыг тооцоогүй байна.", "The enlargement was left out."))],
             (f"Тодорхойлогчууд үржигдэнэ: тэгш хэм бүр $-1$, эргүүлэлт бүр $1$, гомотет ${sq}$. $(-1)^{f} \\cdot 1^{r} \\cdot {rat(k**2)} = {rat(d)}$.", f"The determinants multiply: $-1$ for each reflection, $1$ for each rotation, and ${sq}$ for the enlargement. $(-1)^{f} \\cdot 1^{r} \\cdot {rat(k**2)} = {rat(d)}$."),
             ("Үржвэрийн тодорхойлогч нь тодорхойлогчуудын үржвэр. Дараалал хамаагүй.", "The determinant of a product is the product of the determinants. The order does not matter."),
             [f"Eq((-1)**{f} * {s(k)}**2, {s(d)})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Матриц бодит байдалд", "Matrices at work"),
         ("Гэрэл зураг засах, робот, газрын зураг, сүүдэр бүгд хавтгайн хувиргалт. Эхлээд юу байрандаа үлдэхийг олоорой.", "Editing a photo, steering a robot, laying maps on each other and casting shadows are all transformations of the plane. First find what stays in place."),
         ("Бодит нөхцөлийг хувиргалт болгож, матрицаар эсвэл хоёр векторын дүрсээр бодох.", "Turn a real situation into a transformation and work it out with a matrix or two image vectors."),
         ("Координатын эхээс өөр цэгээс эхэлж байвал эхлээд тэр цэгээс гарах вектортой ажиллаж, дараа нь цэгийг буцааж нэмнэ.", "When things start from a point other than the origin, work with the vector from that point and add the point back at the end."))


@G.kind("figure", 2, [(2, 4, 8), (5, 6, 1), (-4, 4, 1)])
def _(x, h, t):
    k = Q(t - x, h)
    M = ((1, k), (0, 0))
    way = ("баруун", "right") if k > 0 else ("зүүн", "left")
    return P("Зурагт $x$ тэнхлэг нь газар, $AB$ нь босоо шон, $AC$ нь түүний сүүдэр. Нарны туяа бүгд параллель. Хавтгайн цэг бүрийг газар дээрх сүүдэрт нь шилжүүлдэг $2 \\times 2$ матрицыг бичээрэй.", "In the figure the $x$-axis is the ground, $AB$ is a vertical pole and $AC$ is its shadow. All the rays of the sun are parallel. Write the $2 \\times 2$ matrix that sends every point of the plane to its shadow on the ground.",
             mk(M), [(mk(((1, t - x), (0, 0))), "arith", ("Сүүдрийн шилжилтийг шонгийн өндөрт хуваагаагүй. Матрицад $1$ нэгж өндрийн шилжилт хэрэгтэй.", "The shift of the shadow was not divided by the height of the pole. The matrix needs the shift for a height of $1$.")), (mk(((1, k), (0, 1))), "arith", ("Энэ матриц өндрийг хэвээр үлдээнэ. Сүүдэр газар дээр байх тул $y' = 0$.", "This matrix keeps the height. A shadow lies on the ground, so $y' = 0$.")), (mk(((1, 0), (k, 0))), "rows"), (mk(((1, 1/k), (0, 0))), "swap", ("Өндрийг сүүдрийн шилжилтэд хуваажээ. Эсрэгээр нь хуваана.", "The height was divided by the shift. It should be the other way round."))],
             (f"$(1,\\ 0)$ газар дээр байгаа тул сүүдэр нь өөрөө. ${h}$ нэгж өндөр $B$ цэгийн сүүдэр {way[0]} тийш ${abs(t - x)}$ нэгж шилжсэн тул $1$ нэгж өндөр $(0,\\ 1)$ цэгийнх {way[0]} тийш ${rat(abs(k))}$ нэгж шилжиж $({rat(k)},\\ 0)$ болно. Матриц нь {mk(M)}.", f"$(1,\\ 0)$ is on the ground, so it is its own shadow. The shadow of $B$, ${h}$ units high, is shifted ${abs(t - x)}$ units to the {way[1]}, so that of $(0,\\ 1)$, $1$ unit high, is shifted ${rat(abs(k))}$ to the {way[1]} and is $({rat(k)},\\ 0)$. The matrix is {mk(M)}."),
             ("Газар дээрх $(1,\\ 0)$ цэгийн сүүдэр хаана вэ? $1$ нэгж өндөр $(0,\\ 1)$ цэгийнх хаана вэ?", "Where is the shadow of $(1,\\ 0)$, a point on the ground? And of $(0,\\ 1)$, one unit high?"),
             ck(M, (x, h), (t, 0)) + ck(M, (x, 0), (x, 0)),
             fig=plane(x=(-5, 9), y=(-1, 7), paths=[[(x, 0), (x, h)], [(x, h), (t, 0)]], blue=[1], points=[(x, h, "B"), (x, 0, "A"), (t, 0, "C")]))


@G.kind("figure", 2, [(8, 5, (6, 2), "l"), (7, 4, (2, 3), "r"), (8, 6, (3, 1), "u")])
def _(w, h, p, d):
    x, y = p
    M, t = {"l": (R90, (h, 0)), "r": (R270, (0, w)), "u": (R180, (w, h))}[d]
    raw = act(M, p)
    q = (raw[0] + t[0], raw[1] + t[1])
    cs_ = [act(M, c) for c in ((0, 0), (w, 0), (w, h), (0, h))]
    assert min(c[0] + t[0] for c in cs_) == 0 and min(c[1] + t[1] for c in cs_) == 0
    turn = {"l": (f"цагийн зүүний эсрэг $90{D}$-аар", f"$90{D}$ counterclockwise"), "r": (f"цагийн зүүний дагуу $90{D}$-аар", f"$90{D}$ clockwise"), "u": (f"$180{D}$-аар", f"through $180{D}$")}[d]
    M2, t2 = {"l": (R270, (0, w)), "r": (R90, (h, 0)), "u": (FX, (0, h))}[d]
    o = act(M2, p)
    slip = ("Гэрэл зургийг эсрэг зүгт эргүүлжээ.", "The photo was turned the other way.") if d != "u" else ("Гэрэл зургийг эргүүлээгүй, дээр доорыг нь толинд туссан мэт сольжээ.", "The photo was not turned but flipped upside down like a mirror image.")
    return P(f"Зурагт гэрэл зургийн зүүн доод булан координатын эх дээр байна. Програм түүнийг координатын эхийг тойруулан {turn[0]} эргүүлээд, дараа нь дахин нэгдүгээр мөчид, хоёр тал нь тэнхлэгүүд дээр байхаар параллель зөөв. $P$ цэг эцэст нь хаана очих вэ? Координатыг бичээрэй.", f"In the figure the lower left corner of a photo is at the origin. A program turns the photo {turn[1]} about the origin and then translates it so that it lies in the first quadrant again with two sides on the axes. Where does the point $P$ end up? Write its coordinates.",
             pr(*q), [(pr(*raw), "arith", ("Энэ бол зөөхөөс өмнөх байрлал. Гэрэл зураг одоогоор нэгдүгээр мөчөөс гадуур байна.", "That is the position before the translation. The photo is still outside the first quadrant.")), (pr(o[0] + t2[0], o[1] + t2[1]), "sign", slip), (pr(y, x), "swap", ("Координатыг зүгээр л сольжээ. Гэрэл зургийн хэмжээг ашиглаагүй байна.", "The coordinates were simply swapped. The size of the photo was not used."))],
             (f"Эргүүлсний дараа $P{vc(*p)}$ цэг {pr(*raw)} цэгт очно. Гэрэл зургийг тэнхлэгүүд рүү буцаахын тулд {pr(*t)} вектороор зөөнө. Иймд {pr(*q)}.", f"After the turn $P{vc(*p)}$ is at {pr(*raw)}. To bring the photo back to the axes it is translated by {pr(*t)}. So it ends at {pr(*q)}."),
             ("Эргүүлсний дараа гэрэл зургийн булангууд хаана байх вэ? Ямар вектороор зөөх хэрэгтэй вэ?", "Where are the corners of the photo after the turn? By which vector must it be translated?"),
             ck(M, p, raw) + [f"Eq({s(raw[i])} + {t[i]}, {s(q[i])})" for i in (0, 1)],
             fig=plane(x=(-1, 9), y=(-1, 7), paths=[[(0, 0), (w, 0), (w, h), (0, h), (0, 0)]], points=[(*p, "P")]))


@G.kind("figure", 3, [((3, 1), (4, 3), 10, 5, "l"), ((6, 9), (3, -4), 5, 5, "r"), ((12, 2), (-3, 4), 10, 5, "l")])
def _(t, u, f, sd, side):
    e = (Q(u[0], 5), Q(u[1], 5))
    lf = (-e[1], e[0]) if side == "l" else (e[1], -e[0])
    mv = lambda a, b: tuple(t[i] + a*e[i] + b*lf[i] for i in (0, 1))
    q = mv(f, sd)
    w = ("зүүн", "left", "цагийн зүүний эсрэг", "counterclockwise") if side == "l" else ("баруун", "right", "цагийн зүүний дагуу", "clockwise")
    term = lambda a, v: f"{a} \\cdot \\left({rat(v[0])},\\ {rat(v[1])}\\right)"
    return P(f"Зурагт агуулахын робот $R$ цэгт зогсоод векторын чиглэлд харж байна. Торын нэгж нь $1$ м. Мэдрэгч нь роботоос урагш ${f}$ м, {w[0]} тийш ${sd}$ м зайд хайрцаг байгааг заав. Хайрцгийн координатыг бичээрэй.", f"In the figure a warehouse robot stands at $R$ and faces in the direction of the vector. One unit of the grid is $1$ m. Its sensor shows a box ${f}$ m ahead of the robot and ${sd}$ m to its {w[1]}. Write the coordinates of the box.",
             pr(*q), [(pr(*mv(f, -sd)), "sign", ("Урагш явах хэсэг зөв, харин зүүн, баруун талыг сольжээ.", "The part ahead is right, but left and right were swapped.")), (pr(t[0] + f, t[1] + (sd if side == "l" else -sd)), "arith", ("Робот $x$ тэнхлэгийн дагуу харж байгаа мэт тооцжээ. Чиглэлийг зургаас уншаарай.", "This treats the robot as if it faced along the $x$-axis. Read its direction from the figure.")), (pr(*mv(f, 0)), "arith", ("Зөвхөн урагш явсан хэсгийг тооцжээ.", "Only the part ahead was counted."))],
             (f"Зурагт вектор {pr(*u)}, урт нь $5$. Урагш чиглэлийн нэгж вектор {pr(*e)}, түүнийг {w[2]} $90{D}$ эргүүлсэн {w[0]} тийш чиглэлийн нэгж вектор {pr(*lf)}. Хайрцаг: ${vc(*t)} + {term(f, e)} + {term(sd, lf)} = {vc(*q)}$.", f"The vector in the figure is {pr(*u)}, of length $5$. The unit vector ahead is {pr(*e)}. Turned $90{D}$ {w[3]} it gives the unit vector to the {w[1]}, {pr(*lf)}. The box: ${vc(*t)} + {term(f, e)} + {term(sd, lf)} = {vc(*q)}$."),
             ("Роботын урагш ба хажуу чиглэлийн нэгж векторыг олоорой. Тэдгээр нь эргүүлсэн $(1,\\ 0)$ ба $(0,\\ 1)$ юм.", "Find the unit vectors ahead of and beside the robot. They are $(1,\\ 0)$ and $(0,\\ 1)$ after a turn."),
             [f"Eq(({s(q[0])}-{t[0]})*({u[0]}) + ({s(q[1])}-{t[1]})*({u[1]}), {f}*5)", f"Eq(({s(q[0])}-{t[0]})**2 + ({s(q[1])}-{t[1]})**2, {f*f + sd*sd})", f"({u[0]})*({s(q[1])}-{t[1]}) - ({u[1]})*({s(q[0])}-{t[0]}) {'>' if side == 'l' else '<'} 0"],
             fig=vectors((0, 14), (0, 12), [(t, (t[0] + u[0], t[1] + u[1]))], points=[(*t, "R")], xStep=2, yStep=2))


@G.kind("figure", 3, [(((1, -1), (1, 1)), (-3, -6), [(1, 1), (3, 1), (2, 3)]), (((0, -2), (2, 0)), (4, 3), [(-4, 1), (-2, 1), (-3, 4)]), (((-1, -1), (1, -1)), (3, -5), [(2, 1), (5, 1), (4, 4)])])
def _(M, t, T):
    im = [tuple(act(M, p)[i] + t[i] for i in (0, 1)) for p in T]
    (a, b, c), (a1, b1, c1) = T, im
    w, v = b[0] - a[0], (c[0] - a[0], c[1] - a[1])
    side = (b1[0] - a1[0], b1[1] - a1[1])
    e1, e2 = act(M, (1, 0)), act(M, (0, 1))
    mir = tuple(a1[i] + v[0]*e1[i] - v[1]*e2[i] for i in (0, 1))
    one = "" if v[0] == 1 else f"{v[0]} \\cdot "
    return P("Хуучин зураглалыг эргүүлж, хэмжээг нь өөрчилж, зөөж байгаад шинэ газрын зурагтай давхцуулав. Толинд туссан мэт болгоогүй. Зурагт хуучин зураглалын $A$, $B$ худаг шинэ газрын зураг дээр $A'$, $B'$ цэгт таарсан. $C$ худаг таарах цэгийн координатыг бичээрэй.", "An old plan was turned, resized and moved until it fitted a new map. It was not mirrored. In the figure the wells $A$ and $B$ of the old plan fell on the points $A'$ and $B'$ of the new map. Write the coordinates of the point on which the well $C$ falls.",
             pr(*c1), [(pr(*mir), "sign", ("Энэ цэг $A'B'$ шулууны нөгөө талд байна. Тэгвэл зураглал толинд туссан мэт болно.", "This point is on the other side of the line $A'B'$. That would mirror the plan.")), (pr(*(a1[i] + v[i] for i in (0, 1))), "arith", ("$\\overrightarrow{AC}$ векторыг эргүүлэлгүй, хэмжээг нь өөрчлөлгүй $A'$ дээр нэмжээ.", "The vector $\\overrightarrow{AC}$ was added to $A'$ without turning or resizing it.")), (pr(*(b1[i] + v[i] for i in (0, 1))), "arith", ("$\\overrightarrow{AC}$ векторыг өөрчлөлгүй $B'$ дээр нэмжээ.", "The vector $\\overrightarrow{AC}$ was added to $B'$ unchanged."))],
             (f"$\\overrightarrow{{AB}} = {vc(w, 0)}$ нь $\\overrightarrow{{A'B'}} = {vc(*side)}$ болсон тул $(1,\\ 0)$ нь {pr(*e1)} болно. Түүнийг цагийн зүүний эсрэг $90{D}$ эргүүлсэн {pr(*e2)} нь $(0,\\ 1)$-ийн дүрс. $\\overrightarrow{{AC}} = {vc(*v)}$ нь ${one}{vc(*e1)} + {v[1]} \\cdot {vc(*e2)} = {vc(c1[0]-a1[0], c1[1]-a1[1])}$ болно. $A'{vc(*a1)}$ дээр нэмбэл {pr(*c1)}.", f"$\\overrightarrow{{AB}} = {vc(w, 0)}$ became $\\overrightarrow{{A'B'}} = {vc(*side)}$, so $(1,\\ 0)$ becomes {pr(*e1)}. Turned $90{D}$ counterclockwise this gives {pr(*e2)}, the image of $(0,\\ 1)$. So $\\overrightarrow{{AC}} = {vc(*v)}$ becomes ${one}{vc(*e1)} + {v[1]} \\cdot {vc(*e2)} = {vc(c1[0]-a1[0], c1[1]-a1[1])}$. Adding this to $A'{vc(*a1)}$ gives {pr(*c1)}."),
             ("$\\overrightarrow{AB}$ вектор хэрхэн эргэж, хэд дахин өөрчлөгдсөн бэ? $\\overrightarrow{AC}$ яг адилхан өөрчлөгдөнө.", "How did the vector $\\overrightarrow{AB}$ turn and change its length? $\\overrightarrow{AC}$ changes in just the same way."),
             [f"Eq({s(act(M, p)[i])} + ({t[i]}), {s(p1[i])})" for p, p1 in ((a, a1), (b, b1), (c, c1)) for i in (0, 1)],
             fig=plane(points=[(*a, "A"), (*b, "B"), (*c, "C"), (*a1, "A'"), (*b1, "B'")], paths=[[a, b], [a1, b1]], blue=[1]))


@G.kind("figure", 3, [(80, 40, (24, 32)), (90, 50, (-14, 48)), (100, 50, (48, -14))])
def _(H, L, v):
    x, y = v
    assert x*x + y*y == L*L
    f = lambda d: sp.expand(H + act(rot(d), v)[1])
    ans, w = f(120), sp.expand(f(120) - H)
    assert L < H and abs(float(ans) - H - L*math.sin(math.atan2(y, x) + 2*math.pi/3)) < 1e-9
    tx = lambda e: f"${surd(e)}$"
    pts = {"O": (0, 0), "H": (0, H), "T": (x, H + y), "a": (-30, 0), "b": (30, 0)}
    for k, d in (("U", 120), ("V", 240)):
        p = act(rot(d), v)
        pts[k] = (float(p[0]), H + float(p[1]))
    pts["h"] = (16, H * .22)
    fig = tuple(geo_fig(pts, [seg("a", "b"), seg("O", "H"), *[seg("H", k, color="accent") for k in "TUV"], note("h", f"{H} {u}")], show=["H", "T", "U"], height=230) for u in ("м", "m"))
    return P(f"Зурагт салхин цахилгаан үүсгүүрийн гурван далавч $H$ төвөөс $120{D}$ өнцгөөр салаалжээ. Төв нь газраас ${H}$ м өндөрт байна. Энэ агшинд $\\overrightarrow{{HT}} = {vc(*v)}$, координатууд метрээр, $y$ тэнхлэг дээш чиглэнэ. $T$-ээс цагийн зүүний эсрэг тоолоход дараагийн далавчны үзүүр $U$ газраас хэдэн метр өндөрт байна вэ? Яг утгыг бичээрэй.", f"In the figure the three blades of a wind turbine spread from the hub $H$ at angles of $120{D}$. The hub is ${H}$ m above the ground. At this moment $\\overrightarrow{{HT}} = {vc(*v)}$, with coordinates in metres and the $y$-axis pointing up. How many metres above the ground is $U$, the tip of the next blade counterclockwise from $T$? Give the exact value.",
             tx(ans), [(tx(f(240)), "sign", ("Энэ бол гурав дахь далавчны үзүүр. Цагийн зүүний дагуу эргүүлжээ.", "That is the tip of the third blade. This turns clockwise.")), (tx(w), "arith", ("Төвийн өндрийг нэмээгүй байна.", "The height of the hub was not added.")), (tx(f(60)), "arith", (f"$\\cos 120{D}$-ын тэмдэг буруу. Энэ нь $60{D}$-ын эргүүлэлт.", f"The sign of $\\cos 120{D}$ is wrong. This is a turn of $60{D}$."))],
             (f"$\\overrightarrow{{HT}}$ векторыг $120{D}$ эргүүлэхэд $y' = \\sin 120{D} \\cdot {b_(x)} + \\cos 120{D} \\cdot {b_(y)} = {surd(w)}$. Төвийн өндрийг нэмбэл {tx(ans)}.", f"Turning $\\overrightarrow{{HT}}$ through $120{D}$ gives $y' = \\sin 120{D} \\cdot {b_(x)} + \\cos 120{D} \\cdot {b_(y)} = {surd(w)}$. Adding the height of the hub gives {tx(ans)}."),
             ("Эргүүлэлтийн матрицын зөвхөн хоёр дахь мөр хэрэгтэй. Дараа нь төвийн өндрийг бүү мартаарай.", "Only the second row of the rotation matrix is needed. Then do not forget the height of the hub."),
             [f"Eq(simplify({H} + sin(2*pi/3)*({x}) + cos(2*pi/3)*({y}) - {s(ans)}), 0)"], fig=fig)


# ---------------------------------------------------------------- H
HH = Part("H", 3, ("Байрандаа үлдэх шулуун, муруй, дүрс", "Lines, curves and figures that stay"),
          ("Шулуун, муруй, дүрс бүхлээрээ байрандаа үлдэж, доторх цэгүүд нь хөдөлж болно.", "A line, a curve or a figure can stay in place as a whole while its points move along it."),
          ("Шулуун, муруй, дүрс хувиргалтаар өөртөө шилжих нөхцөлийг тэгшитгэл болгож бодох.", "Turn the condition that a line, curve or figure is taken to itself into an equation."),
          ("Дүрсийн дурын $(x,\\ y)$ цэгийг хувиргаад, дүрс нь шаардсан тэгшитгэлийг хангахыг бичнэ.", "Move a general point $(x,\\ y)$ and write that its image satisfies the equation it should."))


@HH.kind("reverse", 2, [
    ("y = x^2", 3, Q(9), [(3, ("Хоёр чиглэлд ижил сунгавал өөр муруй гарна. $(1,\\ 1)$ цэгийг дагаарай.", "Stretching equally both ways gives another curve. Follow the point $(1,\\ 1)$.")), (Q(1, 9), ("$(1,\\ 1)$ цэгийн дүрс параболын дээр биш доор нь гарна.", "The image of $(1,\\ 1)$ then lies below the parabola, not on it.")), (6, ("$3$-ыг $2$-оор үржүүлжээ. $x$-ийг квадрат зэрэгт дэвшүүлнэ.", "The $3$ was multiplied by $2$. The $x$ is squared."))], "(3x)^2 = 9x^2", "9y", lambda x: x**2),
    ("y = \\frac{1}{x}", 4, Q(1, 4), [(4, ("Тэгвэл $xy$ үржвэр $16$ дахин өснө. Энэ муруй дээр $xy = 1$ хэвээр байх ёстой.", "Then the product $xy$ becomes $16$ times as large. On this curve it must stay $xy = 1$.")), (-4, ("Тэгвэл муруйн $x > 0$ хэсэг $x$ тэнхлэгийн доор гарна.", "Then the part of the curve with $x > 0$ goes below the $x$-axis.")), (Q(1, 16), ("$4$-ийг квадрат зэрэгт дэвшүүлжээ. $(1,\\ 1)$ цэгийг дагаарай.", "The $4$ was squared. Follow the point $(1,\\ 1)$."))], "\\frac{1}{4x} = \\frac{1}{4} \\cdot \\frac{1}{x}", "\\frac{1}{4}y", lambda x: 1 / x),
    ("y = x^3", -2, Q(-8), [(8, ("Сөрөг тооны куб сөрөг байна.", "The cube of a negative number is negative.")), (-2, ("Хоёр чиглэлд ижил сунгавал өөр муруй гарна. $(1,\\ 1)$ цэгийг дагаарай.", "Stretching equally both ways gives another curve. Follow the point $(1,\\ 1)$.")), (-6, ("$-2$-ыг $3$-аар үржүүлжээ. $x$-ийг куб зэрэгт дэвшүүлнэ.", "The $-2$ was multiplied by $3$. The $x$ is cubed."))], "(-2x)^3 = -8x^3", "-8y", lambda x: x**3)])
def _(eq, k, m, wr, st, my, f):
    x = sp.Symbol("x")
    assert sp.simplify(f(k*x) - m*f(x)) == 0
    return P(f"${mat((k, 0), (0, 'm'))}$ матриц ${eq}$ муруйн цэгүүдийг хөдөлгөх боловч муруйг бүхэлд нь өөрт нь шилжүүлнэ. $m$-ийг олоорой.", f"The matrix ${mat((k, 0), (0, 'm'))}$ moves the points of the curve ${eq}$, but takes the whole curve to itself. Find $m$.",
             n(m), [(n(v), "example", fb) for v, fb in wr],
             (f"Муруйн $(x,\\ y)$ цэг $({k}x,\\ my)$ цэгт шилжинэ. Муруй дээр ${k}x$ утганд харгалзах өндөр нь ${st}$, өөрөөр хэлбэл ${my}$. Иймд $m = {rat(m)}$.", f"A point $(x,\\ y)$ of the curve goes to $({k}x,\\ my)$. On the curve the height at ${k}x$ is ${st}$, which is ${my}$. So $m = {rat(m)}$."),
             ("Муруйн $(1,\\ 1)$ цэгийн дүрс мөн муруй дээр байх ёстой.", "The image of the point $(1,\\ 1)$ of the curve must also lie on the curve."),
             [f"Eq(simplify({s(f(k*x))} - {s(m)}*{s(f(x))}), 0)"])


@HH.kind("figure", 3, [(3, 2), (5, 2), (4, 3)])
def _(a, b):
    e = ring((0, 0), a, 90, b)
    area = abs(sum(p[0]*q[1] - q[0]*p[1] for p, q in zip(e, e[1:]))) / 2
    assert abs(area - math.pi*a*b) < .1
    px = lambda v: f"${v}\\pi$"
    return P(f"Зурагт $1$ радиустай улбар шар тойргийг ${mat((a, 0), (0, b))}$ матрицаар хувиргахад цэнхэр битүү муруй гарсан. Түүний хүрээлсэн талбайг олоорой. Хариунд $\\pi$-г үлдээгээрэй.", f"In the figure the matrix ${mat((a, 0), (0, b))}$ turned the orange circle of radius $1$ into the blue closed curve. Find the area inside the blue curve. Leave $\\pi$ in your answer.",
             px(a*b), [(px(a*a*b*b), "arith", ("Тодорхойлогчийг квадрат зэрэгт дэвшүүлжээ.", "The determinant was squared.")), (px(a + b), "arith", (f"${a}$ ба {W(b, 'acc')} нэмжээ. Талбай хоёр чиглэлд дараалан үржигдэнэ.", f"The numbers ${a}$ and ${b}$ were added. The area is multiplied once for each direction.")), (px(a*a), "arith", (f"Энэ бол ${a}$ радиустай дугуйн талбай. Цэнхэр муруй босоо чиглэлд нарийн.", f"That is the area of a circle of radius ${a}$. The blue curve is narrower vertically."))],
             (f"Матриц бүх талбайг $|\\det| = {a} \\cdot {b} = {a*b}$ дахин өсгөнө. Улбар шар тойргийн хүрээлсэн талбай $\\pi \\cdot 1^2 = \\pi$, иймд цэнхэр муруйнх {px(a*b)}.", f"The matrix makes every area $|\\det| = {a} \\cdot {b} = {a*b}$ times as large. The area inside the orange circle is $\\pi \\cdot 1^2 = \\pi$, so that inside the blue curve is {px(a*b)}."),
             ("Тойргийн доторхыг жижиг квадратуудаар дүүргэсэн гэж төсөөлөөрэй. Квадрат бүрийн талбай хэд дахин өсөх вэ?", "Imagine the inside of the circle filled with tiny squares. By what factor does the area of each square grow?"),
             [f"Eq({a}*{b} - 0*0, {a*b})", f"Eq(4*{b}*integrate(sqrt(1 - x**2/{a*a}), (x, 0, {a})), {a*b}*pi)"], fig=plane(x=(-6, 6), y=(-4, 4), paths=[ring((0, 0), 1), e], blue=[1]))


@HH.kind("reverse", 3, [(((4, 1), (2, 3)), (-2, 1)), (((1, 2), (4, 3)), (-1, 2)), (((5, -2), (4, -1)), (1, 2))])
def _(M, r):
    m = sp.Symbol("m")
    (a, b), (c, d) = M
    assert sorted(sp.solve(c + d*m - m*(a + b*m), m)) == sorted(r)
    f = lambda *v: "$" + ",\\ ".join(f"m = {x}" for x in v) + "$"
    p1, p2 = act(M, (1, r[0])), act(M, (1, r[1]))
    t = lambda u, v: f"{u} {'-' if v < 0 else '+'} {'' if abs(v) == 1 else abs(v)}m"
    xx, yy = t(a, b), t(c, d)
    return P(f"${mat(*M)}$ матриц $y = mx$ шулууныг өөрт нь шилжүүлнэ. $m$-ийн бүх утгыг олоорой.", f"The matrix ${mat(*M)}$ takes the line $y = mx$ to itself. Find all values of $m$.",
             f(*r), [(f(-r[1], -r[0]), "sign", ("Хоёр утгын тэмдэг эсрэг гарчээ. $(1,\\ m)$ цэгийг хувиргаж шалгаарай.", "Both values have the wrong sign. Move the point $(1,\\ m)$ and check.")), (f(r[0]), "missing"), (f(r[1]), "missing")],
             (f"$(1,\\ m)$ цэгийн дүрс $({xx},\\ {yy})$ мөн шулуун дээр байх ёстой: ${yy} = m({xx})$. Эндээс $m = {r[0]}$ эсвэл $m = {r[1]}$. Шалгавал {pr(1, r[0])} цэг {pr(*p1)}, {pr(1, r[1])} цэг {pr(*p2)} болно.", f"The image $({xx},\\ {yy})$ of $(1,\\ m)$ must also lie on the line: ${yy} = m({xx})$. So $m = {r[0]}$ or $m = {r[1]}$. Check: {pr(1, r[0])} goes to {pr(*p1)} and {pr(1, r[1])} to {pr(*p2)}."),
             ("Шулуун дээр $(1,\\ m)$ цэгийг аваад дүрсийг нь олоорой.", "Take the point $(1,\\ m)$ of the line and find its image."),
             [f"Eq(({c}) + ({d})*({v}), ({v})*(({a}) + ({b})*({v})))" for v in r])


@HH.kind("reverse", 3, [
    (1, ((4, "a"), ("b", -1)), (-2, 3), "y' - x' = y - x", "b - 4 = -1", "-1 - a = 1", "x' = 4x + ay", "y' = bx - y"),
    (2, ((3, "a"), ("b", 5)), (2, 4), "y' - 2x' = y - 2x", "b - 6 = -2", "5 - 2a = 1", "x' = 3x + ay", "y' = bx + 5y"),
    (-1, ((-2, "a"), ("b", 4)), (-3, 3), "x' + y' = x + y", "-2 + b = 1", "a + 4 = 1", "x' = -2x + ay", "y' = bx + 4y")])
def _(m, Mk, ab, e0, e1, e2, x1, y1):
    a, b = ab
    M = tuple(tuple({"a": a, "b": b}.get(v, v) for v in r) for r in Mk)
    x, c = sp.symbols("x c")
    u, v = act(M, (x, m*x + c))
    assert sp.expand(v - m*u - c) == 0
    L = f"y = {lin(m, 0)} + c"
    return P(f"$c$-ийн утга бүрд ${mat(*Mk)}$ матриц ${L}$ шулууныг өөрт нь шилжүүлдэг. $(a,\\ b)$ хосыг олоорой.", f"For every value of $c$ the matrix ${mat(*Mk)}$ takes the line ${L}$ to itself. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(b, a), "swap", ("$a$ ба $b$-ийн байрыг сольжээ.", "The places of $a$ and $b$ are swapped.")), (pr(-a, b), "sign", ("$b$ зөв, харин $y$-ийн коэффициентийн тэнцэтгэлийг дахин шалгаарай.", "$b$ is right. Check again the equation for the coefficients of $y$.")), (pr(a, -b), "sign", ("$a$ зөв, харин $x$-ийн коэффициентийн тэнцэтгэлийг дахин шалгаарай.", "$a$ is right. Check again the equation for the coefficients of $x$."))],
             (f"Цэг бүр өөрийн шулуун дээр үлдэх тул ${e0}$. ${x1}$, ${y1}$ тул $x$-ийн коэффициентээс ${e1}$, $y$-ийн коэффициентээс ${e2}$. Иймд $a = {a}$, $b = {b}$.", f"Every point stays on its own line, so ${e0}$. With ${x1}$ and ${y1}$, the coefficients of $x$ give ${e1}$ and those of $y$ give ${e2}$. So $a = {a}$ and $b = {b}$."),
             ("Шулууны тэгшитгэлээс $c$-г $x$, $y$-ээр илэрхийлээрэй. Энэ утга хувиргалтын дараа өөрчлөгдөхгүй.", "Write $c$ through $x$ and $y$ from the equation of the line. This value does not change under the transformation."),
             [f"Eq({s(M[1][0])} - ({m})*{s(M[0][0])}, -({m}))", f"Eq({s(M[1][1])} - ({m})*{s(M[0][1])}, 1)"])


@HH.kind("figure", 3, [(90, R90, (Q(-1, 2), Q(5, 2)), (1, 2), (-1, 3), "(-y,\\ x)", "x = -y + 2"), (180, R180, (2, 1), (1, -4), (3, 7), "(-x,\\ -y)", "-y = -x - 4"), (270, R270, (1, 1), (2, -5), (1, 2), "(y,\\ -x)", "-x = 2y - 5")])
def _(d, M, l1, l2, p, f, sb):
    q, x = act(M, p), sp.Symbol("x")
    L = lambda l, t: Q(l[0])*t + Q(l[1])
    sol = lambda N: sp.solve(act(N, (x, L(l1, x)))[1] - L(l2, act(N, (x, L(l1, x)))[0]), x)
    assert sol(M) == [p[0]] and L(l1, p[0]) == p[1]
    cx = Q(l2[1] - l1[1]) / Q(l1[0] - l2[0])
    inter = (cx, L(l1, cx))
    assert act(M, inter)[1] != L(l2, act(M, inter)[0])
    w = [(pr(*q), "arith", ("Энэ бол дүрс цэг. Эхний цэг $P$-ийг асуусан.", "That is the image point. The original point $P$ is asked for.")), (pr(*inter), "example", ("Энэ бол хоёр шулууны огтлолцол. Эргүүлсний дараа тэр $b$ шулуун дээр байхгүй.", "That is where the two lines meet. After the turn it is not on the line $b$.")), (pr(*rs(p)), "swap")]
    if M != R180:
        z = sol(tr(M))[0]
        w.insert(0, (pr(z, L(l1, z)), "sign", ("Эсрэг зүгт эргүүлжээ.", "This turns the opposite way.")))
    return P(f"Зурагт $a$, $b$ хоёр шулуун өгчээ. $a$ шулуун дээрх $P$ цэгийг координатын эхийг тойруулан {CCW[0] if d != 180 else ''}${d}{D}$-аар эргүүлэхэд $b$ шулуун дээр буув. $P$ цэгийн координатыг олоорой.", f"The figure shows two lines $a$ and $b$. When the point $P$ of the line $a$ is rotated ${d}{D}${CCW[1] if d != 180 else ''} about the origin, it lands on the line $b$. Find the coordinates of $P$.",
             pr(*p), w,
             (f"Зургаас $a$: {ln(*l1)}, $b$: {ln(*l2)}. $P(x,\\ y)$ цэгийн дүрс ${f}$ нь $b$ дээр байна: ${sb}$. Үүнийг $a$ шулууны тэгшитгэлтэй хамт бодвол {pr(*p)}. Дүрс нь {pr(*q)}.", f"From the figure $a$: {ln(*l1)} and $b$: {ln(*l2)}. The image ${f}$ of $P(x,\\ y)$ lies on $b$: ${sb}$. Solving this with the equation of $a$ gives {pr(*p)}. Its image is {pr(*q)}."),
             ("$P(x,\\ y)$ цэгийн дүрсийн координатыг $x$, $y$-ээр бичээд $b$ шулууны тэгшитгэлд орлуулаарай.", "Write the coordinates of the image of $P(x,\\ y)$ in terms of $x$ and $y$ and put them into the equation of $b$."),
             [f"Eq({p[1]}, {s(l1[0])}*({p[0]}) + {s(l1[1])})", f"Eq({s(q[1])}, {s(l2[0])}*{s(q[0])} + {s(l2[1])})"] + ck(M, p, q),
             fig=plane(x=(-8, 4 if d == 270 else 6), y=(-6, 8), lines=[(*l1, "a"), (*l2, "b")]))


def group(d):
    """All the matrices that the rotation through d and the reflection in the x-axis can give."""
    key = lambda M: tuple(round(float(v), 6) + 0.0 for r in M for v in r)
    fl = lambda k: ((k[0], k[1]), (k[2], k[3]))
    mul = lambda A_, B_: tuple(tuple(sum(A_[i][k] * B_[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    gens = [tuple(tuple(float(v) for v in r) for r in M) for M in (rot(d), FX)]
    seen, new = {key(I2)}, {key(I2)}
    while new:
        new = {tuple(round(v, 4) + 0.0 for v in key(mul(g, fl(h)))) for g in gens for h in new} - seen
        seen |= new
        assert len(seen) < 60
    return len(seen)


@HH.kind("multi-step", 3, [(90,), (60,), (120,)])
def _(d):
    k = 360 // d
    return P(f"Дүрс дээр хоёр үйлдэл хийж болно: координатын эхийг тойруулан цагийн зүүний эсрэг ${d}{D}$-аар эргүүлэх, $x$ тэнхлэгийн хувьд тэгш хэмтэй хувиргах. Тэдгээрийг ямар ч дарааллаар, хэдэн ч удаа хийж болно. Нийлмэл хувиргалтын хэдэн өөр матриц гарч болох вэ? Нэгж матрицыг мөн тоолоорой.", f"Two moves are allowed: a rotation of ${d}{D}$ counterclockwise about the origin and a reflection in the $x$-axis. They may be done in any order and any number of times. How many different matrices can the combined transformation have? Count the identity matrix too.",
             n(2*k), [(n(k), "count", ("Зөвхөн эргүүлэлтүүдийг тоолжээ. Дүрс толинд туссан байж бас болно.", "Only the rotations were counted. The figure can also end up mirrored.")), (n(k + 1), "count", ("Толинд туссан байрлал нэг биш. Тэгш хэмийн дараа мөн эргүүлж болно.", "There is more than one mirrored position. The figure can be turned after the reflection too.")), (n(k*k), "count", ("Эргүүлэлтийн тоог өөрөөр нь үржүүлжээ. Олон өөр дараалал нэг матриц өгдөг.", "The number of rotations was multiplied by itself. Many different chains of moves give the same matrix."))],
             (f"Эргүүлэлт дангаараа ${k}$ матриц өгнө, учир нь ${k} \\cdot {d}{D} = 360{D}$. Тэгш хэмийг тэгш тооны удаа хийвэл эргүүлэлт, сондгой тооны удаа хийвэл толинд туссан байрлал гарна. Толинд туссан байрлал мөн ${k}$. Нийт $2 \\cdot {k} = {2*k}$.", f"The rotation alone gives ${k}$ matrices, because ${k} \\cdot {d}{D} = 360{D}$. An even number of reflections gives a rotation and an odd number gives a mirrored position. There are ${k}$ mirrored positions too. That makes $2 \\cdot {k} = {2*k}$."),
             ("Тэгш хэмийг тэгш тооны удаа хийсэн бол тодорхойлогч хэд вэ? Сондгой бол хэд вэ? Тохиолдол бүрд хэдэн матриц байх вэ?", "What is the determinant with an even number of reflections, and with an odd number? How many matrices are there in each case?"),
             [f"Eq(2*360/{d}, {2*k})", f"Eq({group(d)}, {2*k})"])


@HH.kind("multi-step", 3, [((0, 45, 90), 45, (135, 0, 90)), ((45, 0, 135), 0, (90, 45, 135)), ((60, 0, 60), 120, (60, 0, 90))])
def _(ds, r, wr):
    T, e = I2, [(1, 0)]
    for d in ds:
        T = mm(mirror(d), T)
        e.append(act(mirror(d), e[-1]))
    assert all(sp.simplify(T[i][j] - mirror(r)[i][j]) == 0 for i in (0, 1) for j in (0, 1))
    stays = lambda k: all(sp.simplify(x - y) == 0 for x, y in zip(act(T, (sp.cos(sp.pi*k/180), sp.sin(sp.pi*k/180))), (sp.cos(sp.pi*k/180), sp.sin(sp.pi*k/180))))
    assert stays(r) and not any(stays(k) for k in wr)
    nm = lambda k: {0: ("$x$ тэнхлэгийн", "the $x$-axis"), 90: ("$y$ тэнхлэгийн", "the $y$-axis")}.get(k, (LINE[k] + " шулууны", "the line " + LINE[k]))
    a, b, c = (nm(d) for d in ds)
    path = ", ".join(pr(*v) for v in e[1:])
    return P(f"Дүрсийг эхлээд {a[0]}, дараа нь {b[0]}, эцэст нь {c[0]} хувьд тэгш хэмтэй хувиргав. Энэ гурвыг нэг шулууны хувьд тэгш хэмээр сольж болно. Тэр шулууны тэгшитгэлийг бичээрэй.", f"A figure is reflected first in {a[1]}, then in {b[1]} and finally in {c[1]}. The three can be replaced by a reflection in one line. Write the equation of that line.",
             LINE[r], [(LINE[k], "example", ("Энэ шулуунаас нэг цэг аваад гурван алхмаар дагаарай. Байрандаа буцаж ирэхгүй.", "Take a point of this line and follow it through the three steps. It does not come back to its place.")) for k in wr],
             (f"$(1,\\ 0)$ цэг дараалан {path} цэгт очно. $(0,\\ 1)$ цэгийг мөн адил дагавал нэг матриц гарна: {mk(T)}. Энэ матриц {LINE[r]} шулууны цэгүүдийг байранд нь үлдээнэ.", f"The point $(1,\\ 0)$ goes in turn to {path}. Following $(0,\\ 1)$ in the same way gives one matrix: {mk(T)}. This matrix leaves the points of the line {LINE[r]} in place."),
             ("$(1,\\ 0)$ ба $(0,\\ 1)$ цэгийг гурван алхмаар дагаад нэг матриц болгоорой.", "Follow $(1,\\ 0)$ and $(0,\\ 1)$ through the three steps and write one matrix."),
             [f"Eq(simplify({s(T[0][0])} - cos(2*pi*{r}/180)), 0)", f"Eq(simplify({s(T[1][0])} - sin(2*pi*{r}/180)), 0)", f"Eq({ds[2]} - {ds[1]} + {ds[0]}, {r if r else 180})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Цаг гаргаж бодоорой. Цөөн цэгийг дагаж, давтамж эсвэл тэгш хэмийг хайгаарай.", "Take your time. Follow a few points and look for a cycle or a symmetry."),
         ("Матрицын хувиргалтын хэд хэдэн санааг нэг бодлогод хослуулах.", "Join several ideas about transformations and matrices in one problem."),
         ("Матрицыг $(1,\\ 0)$ ба $(0,\\ 1)$ шиг хоёр цэгийн дүрс бүрэн тодорхойлно. Эргүүлэлт, тэгш хэм давтагдах тусам анхны байрлал эргэж ирдэг.", "The images of two points such as $(1,\\ 0)$ and $(0,\\ 1)$ decide the matrix completely. When a move is repeated, the first position may come back."))


@Z.kind("multi-step", 3, [(60, (4, 0), 2026), (90, (3, 1), 2026), (120, (2, 0), 100)])
def _(d, p, N):
    k = 360 // d
    left, fl = (N + 1) % k, (N + 1) // k
    assert left == k - 1
    seq = [p]
    for _i in range(k - 1):
        seq.append(tuple(sp.expand(v) for v in act(rot(d), seq[-1])))
    assert all(sp.simplify(sum(v[i] for v in seq)) == 0 for i in (0, 1))
    last = seq[-1]
    ans = tuple(sp.expand(-v) for v in last)
    z, r_, tot = complex(*p), complex(math.cos(math.radians(d)), math.sin(math.radians(d))), 0
    for _i in range(N + 1):  # a second way: every term added up
        tot += z
        z *= r_
    assert abs(tot - complex(float(ans[0]), float(ans[1]))) < 1e-6
    sm = f"\\overrightarrow{{OP_0}} + \\overrightarrow{{OP_1}} + \\dots + \\overrightarrow{{OP_{{{N}}}}}"
    return P(f"$P_0{vc(*p)}$ цэгийг координатын эх $O$-г тойруулан цагийн зүүний эсрэг ${d}{D}$-аар эргүүлж $P_1$ цэгийг, түүнийг дахин ${d}{D}$-аар эргүүлж $P_2$ цэгийг гэх мэтээр $P_{{{N}}}$ хүртэл олов. ${sm}$ нийлбэрийг координатаар нь бичээрэй.", f"The point $P_0{vc(*p)}$ is rotated ${d}{D}$ counterclockwise about the origin $O$ to give $P_1$, that is rotated ${d}{D}$ again to give $P_2$, and so on up to $P_{{{N}}}$. Write the sum ${sm}$ with its components.",
             pr(*ans), [(pr(*last), "sign", ("Энэ бол бүтэн тойргоос дутуу байгаа вектор. Нийлбэр нь түүний эсрэг вектор.", "That is the vector missing from a full circle. The sum is its opposite.")), (pr(0, 0), "count", (f"Нэмэгдэхүүн ${N}$ биш, ${N + 1}$ байна. Сүүлийн тойрог дутуу.", f"There are ${N + 1}$ vectors, not ${N}$. The last circle is not complete.")), (pr(*p), "count", ("Сүүлийн тойрогт нэгээс олон вектор үлдэнэ. Векторуудыг $P_0$-оос эхэлж тоолоорой.", "More than one vector is left in the last circle. Count the vectors from $P_0$."))],
             (f"Дараалсан ${k}$ векторын нийлбэр $\\vec{{0}}$, учир нь ${d}{D}$ эргүүлэхэд энэ нийлбэр өөрчлөгдөхгүй. Нийт ${N + 1} = {k} \\cdot {fl} + {left}$ вектор байна. Үлдсэн ${left}$ вектор бүтэн тойргоос нэгээр дутуу, дутуу нь {pr(*last)}. Иймд нийлбэр нь {pr(*ans)}.", f"Any ${k}$ vectors in a row add up to $\\vec{{0}}$, because this sum does not change when it is turned through ${d}{D}$. There are ${N + 1} = {k} \\cdot {fl} + {left}$ vectors. The ${left}$ that are left make a full circle except for one, {pr(*last)}. So the sum is {pr(*ans)}."),
             ("Бүтэн нэг тойргийн векторуудын нийлбэрийг эхлээд олоорой. Нийт хэдэн вектор байна вэ?", "First find the sum of the vectors of one full circle. How many vectors are there in all?"),
             [f"Eq(Mod({N} + 1, {k}), {left})", f"Eq(simplify(cos(-pi*{d}/180)*({p[0]}) - sin(-pi*{d}/180)*({p[1]}) + {s(ans[0])}), 0)", f"Eq(simplify(sin(-pi*{d}/180)*({p[0]}) + cos(-pi*{d}/180)*({p[1]}) + {s(ans[1])}), 0)"])


def self_maps(pts):
    """How many 2x2 matrices send the set of corners to itself, by trying all of them."""
    q = [p for p in pts if p != (0, 0)]
    inv = sp.Matrix(cols(q[0], q[1])).inv()
    return sum(1 for u, v in itertools.permutations(q, 2) if {tuple(sp.Matrix(cols(u, v)) * inv * sp.Matrix(p)) for p in pts} == set(pts))


@Z.kind("figure", 3, [
    ([(4, 1), (-3, 3), (-1, -4)], 6, "3*2", "ABC", ("$ABC$ гурвалжны медианууд координатын эх $O$ дээр огтлолцоно", "the medians of the triangle $ABC$ meet at the origin $O$", "гурвалжинг", "triangle"),
     [(1, ("Нэгж матрицаас гадна оройнуудыг солих матриц байгаа.", "Besides the identity there are matrices that exchange the corners.")), (3, ("Оройнуудыг тойруулан шилжүүлэхийг л тоолжээ. Хоёр оройг сольж, нэгийг нь үлдээж бас болно.", "Only the ways to move the corners round were counted. Two corners can also change places while one stays.")), (2, ("Матриц уртыг хадгалах албагүй. Хоёр оройн дүрсийг хэдэн янзаар өгч болохыг тоолоорой.", "The matrix does not have to keep lengths. Count in how many ways the images of two corners can be given."))],
     ("Орой оройд шилжинэ. $A$ орой $3$ оройн нэгэнд, $B$ орой үлдсэн $2$ оройн нэгэнд очих ба энэ нь матрицыг тодорхойлно: $3 \\cdot 2 = 6$. $\\overrightarrow{OC} = -\\overrightarrow{OA} - \\overrightarrow{OB}$ тул $C$ үргэлж үлдсэн оройд очно. Иймд $6$ матриц.", "Corners go to corners. $A$ goes to one of the $3$ corners and $B$ to one of the $2$ that are left, and this decides the matrix: $3 \\cdot 2 = 6$. Since $\\overrightarrow{OC} = -\\overrightarrow{OA} - \\overrightarrow{OB}$, the corner $C$ always goes to the last corner. So there are $6$ matrices.")),
    ([(4, 2), (-1, 3), (-4, -2), (1, -3)], 8, "4*2", "ABCD", ("$ABCD$ параллелограммын диагоналиуд координатын эх $O$ дээр огтлолцоно", "the diagonals of the parallelogram $ABCD$ meet at the origin $O$", "параллелограммыг", "parallelogram"),
     [(2, ("Матриц уртыг хадгалах албагүй. $A$ орой $B$ оройд ч очиж болно.", "The matrix does not have to keep lengths. $A$ can also go to $B$.")), (4, ("$A$ оройн очих байр бүрд $B$ орой хоёр өөр байранд очиж болно.", "For each place of $A$ there are two possible places for $B$.")), (24, ("Оройнуудыг дурын байдлаар сольж болохгүй. $A$ ба $C$ эсрэг оройнууд хэвээр байна.", "The corners cannot be exchanged freely. $A$ and $C$ stay opposite."))],
     ("$A$ орой $4$ оройн нэгэнд очно. $\\overrightarrow{OC} = -\\overrightarrow{OA}$ тул $C$ түүний эсрэг оройд очно. $B$ орой үлдсэн $2$ оройн нэгэнд, $D$ эсрэг оройд нь очно. Хоёр оройн дүрс матрицыг тодорхойлох тул $4 \\cdot 2 = 8$ матриц байна.", "$A$ goes to one of the $4$ corners. Since $\\overrightarrow{OC} = -\\overrightarrow{OA}$, $C$ goes to the opposite one. $B$ goes to one of the $2$ corners that are left and $D$ opposite it. The images of two corners decide the matrix, so there are $4 \\cdot 2 = 8$ matrices.")),
    ([(0, 0), (5, 1), (2, 4)], 2, "2*1", "OAB", ("$OAB$ гурвалжны $O$ орой нь координатын эх", "the corner $O$ of the triangle $OAB$ is the origin", "гурвалжинг", "triangle"),
     [(6, ("$2 \\times 2$ матриц координатын эхийг хөдөлгөж чадахгүй, тиймээс $O$ орой байрандаа үлдэнэ.", "A $2 \\times 2$ matrix cannot move the origin, so the corner $O$ stays.")), (1, ("Нэгж матрицаас гадна $A$, $B$ оройг байраар нь сольдог матриц бий.", "Besides the identity there is a matrix that exchanges the corners $A$ and $B$.")), (3, ("$O$ орой байрандаа үлдэнэ. Үлдсэн хоёр оройг хэдэн янзаар байрлуулах вэ?", "The corner $O$ stays. In how many ways can the other two be placed?"))],
     ("$2 \\times 2$ матриц координатын эхийг хөдөлгөхгүй. Тиймээс $A$, $B$ орой байрандаа үлдэх эсвэл хоорондоо солигдоно. Хоёр оройн дүрс матрицыг тодорхойлох тул яг $2$ матриц байна.", "A $2 \\times 2$ matrix does not move the origin. So $A$ and $B$ either stay or exchange places. The images of two corners decide the matrix, so there are exactly $2$ matrices."))])
def _(T, k, count, names, st, wr, why):
    assert self_maps(T) == k
    return P(f"Зурагт {st[0]}. Энэ {st[2]} өөрт нь шилжүүлдэг хэдэн $2 \\times 2$ матриц байх вэ? Нэгж матрицыг мөн тоолоорой.", f"In the figure {st[1]}. How many $2 \\times 2$ matrices take this {st[3]} to itself? Count the identity matrix too.",
             n(k), [(n(v), "count", fb) for v, fb in wr], why,
             ("Матрицыг хоёр оройн дүрс бүрэн тодорхойлно. Тэр хоёр орой хаана хаана очиж болох вэ?", "The images of two corners decide the matrix completely. Where can those two corners go?"),
             [f"Eq({count}, {k})"], fig=plane(paths=[[*T, T[0]]], points=[(*p, c) for p, c in zip(T, names)] + ([(0, 0, "O")] if "O" not in names else [])))


@Z.kind("reverse", 3, [
    ((0, 1), (-1, -1), ("$M(0,\\ 1) = (b,\\ d)$ ба $M(b,\\ d) = b \\cdot (0,\\ 1) + d \\cdot (b,\\ d) = (bd,\\ b + d^2)$. Энэ нь $(1,\\ 0)$ байх ёстой: $bd = 1$, $b = -d^2$. Эндээс $d^3 = -1$, $d = -1$, $b = -1$", "$M(0,\\ 1) = (b,\\ d)$ and $M(b,\\ d) = b \\cdot (0,\\ 1) + d \\cdot (b,\\ d) = (bd,\\ b + d^2)$. This must be $(1,\\ 0)$: $bd = 1$ and $b = -d^2$. So $d^3 = -1$, $d = -1$, $b = -1$")),
    ((1, 1), (-3, -2), ("$M(1,\\ 1) = (1 + b,\\ 1 + d)$ ба $M(1 + b,\\ 1 + d) = (1 + 2b + bd,\\ 1 + b + d + d^2)$. Энэ нь $(1,\\ 0)$ байх ёстой: $b(2 + d) = 0$, $b = -1 - d - d^2$. $b = 0$ бол $d^2 + d + 1 = 0$, энэ нь шийдгүй. Иймд $d = -2$, $b = -3$", "$M(1,\\ 1) = (1 + b,\\ 1 + d)$ and $M(1 + b,\\ 1 + d) = (1 + 2b + bd,\\ 1 + b + d + d^2)$. This must be $(1,\\ 0)$: $b(2 + d) = 0$ and $b = -1 - d - d^2$. If $b = 0$, then $d^2 + d + 1 = 0$, which has no solution. So $d = -2$, $b = -3$")),
    ((-1, 1), (-1, 0), ("$M(-1,\\ 1) = (1 + b,\\ d - 1)$ ба $M(1 + b,\\ d - 1) = (-1 - 2b + bd,\\ 1 + b - d + d^2)$. Энэ нь $(1,\\ 0)$ байх ёстой: $b(d - 2) = 2$, $b = -1 + d - d^2$. Орлуулбал $d(d^2 - 3d + 3) = 0$. $d^2 - 3d + 3 = 0$ шийдгүй. Иймд $d = 0$, $b = -1$", "$M(-1,\\ 1) = (1 + b,\\ d - 1)$ and $M(1 + b,\\ d - 1) = (-1 - 2b + bd,\\ 1 + b - d + d^2)$. This must be $(1,\\ 0)$: $b(d - 2) = 2$ and $b = -1 + d - d^2$. Together $d(d^2 - 3d + 3) = 0$, and $d^2 - 3d + 3 = 0$ has no solution. So $d = 0$, $b = -1$"))])
def _(c1, c2, st):
    M = cols(c1, c2)
    b, d = sp.symbols("b d", real=True)
    X_ = sp.Matrix([[c1[0], b], [c1[1], d]])
    assert sp.solve(list(X_**3 - sp.eye(2)), [b, d], dict=True) == [{b: c2[0], d: c2[1]}]
    y = sp.expand(X_ * X_ * sp.Matrix(c1))
    if c1 != (0, 1):
        w3 = {(1, 1): (1 + 2*b + b*d, 1 + b + d + d*d), (-1, 1): (-1 - 2*b + b*d, 1 + b - d + d*d)}[c1]
        assert all(sp.expand(y[i] - w3[i]) == 0 for i in (0, 1))
    w, e = act(M, c1), act(M, (0, 1))
    cand = [cols(c1, (-c1[1], c1[0])), cols(c1, (-c2[0], -c2[1])), cols(c1, (c2[1], c2[0])), cols(c1, (1, 0)), cols(c1, (c2[0], -c2[1]))]
    cand = [Y for Y in dict.fromkeys(cand) if Y != M]
    assert all(sp.Matrix(Y)**3 * sp.Matrix([1, 0]) != sp.Matrix([1, 0]) for Y in cand)
    return P(f"$M$ матриц $(1,\\ 0)$ цэгийг {pr(*c1)} цэгт шилжүүлнэ. $M$-ийг гурван удаа дараалан хэрэглэхэд хавтгайн бүх цэг анхны байрандаа буцаж ирнэ. $M$ матрицыг олоорой.", f"The matrix $M$ takes $(1,\\ 0)$ to {pr(*c1)}. When $M$ is used three times in a row, every point of the plane is back where it started. Find the matrix $M$.",
             mk(M), [(mk(Y), "example", ("Энэ матрицыг гурван удаа хэрэглээд $(1,\\ 0)$ цэгийг дагаарай. Байрандаа буцаж ирэхгүй.", "Use this matrix three times and follow $(1,\\ 0)$. It does not come back to its place.")) for Y in cand],
             (f"Хоёр дахь баганыг $(b,\\ d)$, $(x,\\ y)$ цэгийн дүрсийг $M(x,\\ y)$ гэе. {st[0]}. Матриц нь {mk(M)}.", f"Let the second column be $(b,\\ d)$ and write $M(x,\\ y)$ for the image of $(x,\\ y)$. {st[1]}. The matrix is {mk(M)}."),
             ("Хоёр дахь баганыг $(b,\\ d)$ гэж тэмдэглээд $(1,\\ 0)$ цэгийг гурван алхмаар дагаарай.", "Call the second column $(b,\\ d)$ and follow $(1,\\ 0)$ through three steps."),
             ck(M, c1, w) + ck(M, w, (1, 0)) + ck(M, e, act(M, e)) + ck(M, act(M, e), (0, 1)))


@Z.kind("multi-step", 3, [(((4, 3), (0, 5)),), (((1, 2), (5, 2)),), (((0, 4), (4, 6)),)])
def _(M):
    (a, b), (c, d) = M
    p, q, r = a*a + c*c, b*b + d*d, a*b + c*d  # OB^2 = p cos^2 + 2r sin cos + q sin^2
    A0, B0 = Q(p + q, 2), Q(p - q, 2)
    R0 = sp.sqrt(B0**2 + r*r)
    assert R0.is_Rational and r > 0
    mx, mn = sp.sqrt(A0 + R0), sp.sqrt(A0 - R0)
    num = max(math.hypot(a*math.cos(t) + b*math.sin(t), c*math.cos(t) + d*math.sin(t)) for t in [i*math.pi/20000 for i in range(20000)])
    assert abs(num - float(mx)) < 1e-6
    tx = lambda e: "$" + sp.latex(e) + "$"
    one = lambda u, f: "" if u == 0 else ("" if u == 1 else str(u)) + f
    row = lambda u, v: " + ".join(x for x in (one(u, "\\cos t"), one(v, "\\sin t")) if x)
    L1 = f"{p}\\cos^2 t + {2*r}\\sin t \\cos t + {q}\\sin^2 t"
    L2 = f"{rat(A0)}" + (f" {'+' if B0 > 0 else '-'} {'' if abs(B0) == 1 else rat(abs(B0))}\\cos 2t" if B0 else "") + f" + {r}\\sin 2t"
    return P(f"$A$ цэг координатын эх $O$ төвтэй, $1$ радиустай тойргоор хөдөлнө. ${mat(*M)}$ матриц $A$ цэгийг $B$ цэгт шилжүүлнэ. $OB$ хэрчмийн хамгийн их уртын яг утгыг олоорой.", f"The point $A$ moves on the circle of radius $1$ whose centre is the origin $O$. The matrix ${mat(*M)}$ takes $A$ to $B$. Find the exact greatest length of the segment $OB$.",
             tx(mx), [(tx(mn), "sign", ("Энэ бол хамгийн бага урт.", "That is the least length.")), (tx(sp.sqrt(max(p, q))), "example", ("Энэ бол нэг баганын урт. $A$ цэг тэнхлэгүүд дээр байх албагүй.", "That is the length of a column. $A$ does not have to be on an axis.")), (tx(sp.sqrt(p + q)), "example", ("Хоёр баганын уртын квадратыг нэмжээ. $\\cos t$ ба $\\sin t$ зэрэг $1$ болохгүй.", "The squares of the lengths of both columns were added. $\\cos t$ and $\\sin t$ cannot both be $1$."))],
             (f"$A(\\cos t,\\ \\sin t)$ гэвэл $B({row(a, b)},\\ {row(c, d)})$. $OB^2 = {L1} = {L2}$. $\\cos 2t$, $\\sin 2t$-тэй хэсгийн хамгийн их утга $\\sqrt{{{rat(abs(B0))}^2 + {r}^2}} = {rat(R0)}$. Иймд $OB^2$-ийн хамгийн их утга ${rat(A0 + R0)}$, урт нь {tx(mx)}.", f"With $A(\\cos t,\\ \\sin t)$ we get $B({row(a, b)},\\ {row(c, d)})$. $OB^2 = {L1} = {L2}$. The greatest value of the part with $\\cos 2t$ and $\\sin 2t$ is $\\sqrt{{{rat(abs(B0))}^2 + {r}^2}} = {rat(R0)}$. So $OB^2$ is at most ${rat(A0 + R0)}$ and the length is {tx(mx)}."),
             ("$A(\\cos t,\\ \\sin t)$ гэж аваад $OB^2$-ийг давхар өнцгөөр бичээрэй.", "Take $A(\\cos t,\\ \\sin t)$ and write $OB^2$ with the double angle."),
             [f"Eq({s(mx)}**2, {s(A0)} + sqrt({s(B0)}**2 + {r}**2))"])


ALLP = (36, ("Бүх цэгийг тоолжээ. $(1,\\ 0)$ цэгт очих бүхэл координаттай цэг хайгаад үзээрэй.", "All the points were counted. Look for a point with whole coordinates that goes to $(1,\\ 0)$."))


@Z.kind("multi-step", 3, [
    (((1, 1), (1, -1)), 18, ("$x' = x + y$, $y' = x - y$. Нийлбэр нь $x' + y' = 2x$ тул $x' + y'$ тэгш байх ёстой. Тэгш бол $x$, $y$ хоёулаа бүхэл гарна. $36$ цэгийн яг хагаст нь нийлбэр тэгш", "$x' = x + y$ and $y' = x - y$. Their sum is $x' + y' = 2x$, so $x' + y'$ must be even. If it is even, both $x$ and $y$ are whole. The sum is even for exactly half of the $36$ points"),
     [ALLP, (9, ("Хоёр координат хоёулаа тэгш цэгийг л тоолжээ. Хоёулаа сондгой байж бас болно.", "Only the points with both coordinates even were counted. Both can also be odd.")), (6, ("Зөвхөн $x' = y'$ байх цэгүүдийг тоолжээ. Нийлбэр тэгш бусад цэг ч бий.", "Only the points with $x' = y'$ were counted. There are other points with an even sum."))]),
    (((1, 2), (1, -1)), 12, ("$x' = x + 2y$, $y' = x - y$. Ялгавар нь $x' - y' = 3y$ тул $x' - y'$ нь $3$-т хуваагдах ёстой. Тэгвэл $y$, $x$ хоёулаа бүхэл гарна. $y'$-ийн утга бүрд $x'$-ийн $6$ утгын $2$ нь тохирно: $6 \\cdot 2 = 12$", "$x' = x + 2y$ and $y' = x - y$. Their difference is $x' - y' = 3y$, so $x' - y'$ must be divisible by $3$. Then both $y$ and $x$ are whole. For each $y'$, $2$ of the $6$ values of $x'$ fit: $6 \\cdot 2 = 12$"),
     [ALLP, (6, ("Зөвхөн $x' = y'$ байх цэгүүдийг тоолжээ. Ялгавар $3$ эсвэл $-3$ байж бас болно.", "Only the points with $x' = y'$ were counted. The difference can also be $3$ or $-3$.")), (18, ("$x' - y'$ ялгаврыг тэгш байх ёстой гэж үзжээ. Нөхцөл нь $3$-т хуваагдах.", "The difference $x' - y'$ was taken to be even. The condition is that it is divisible by $3$."))]),
    (((2, 1), (0, 2)), 9, ("$x' = 2x + y$, $y' = 2y$. $y'$ нь $0$, $2$, $4$ байж, $y$ нь $0$, $1$, $2$ болно. $x' - y = 2x$ тул $x' - y$ тэгш байх ёстой. $y$-ийн утга бүрд $x'$-ийн $3$ утга тохирно: $3 \\cdot 3 = 9$", "$x' = 2x + y$ and $y' = 2y$. So $y'$ is $0$, $2$ or $4$ and $y$ is $0$, $1$ or $2$. Since $x' - y = 2x$, the difference $x' - y$ must be even. For each $y$ there are $3$ values of $x'$: $3 \\cdot 3 = 9$"),
     [(18, ("Зөвхөн $y'$ тэгш байх нөхцөлийг шалгажээ. $x'$ дээр бас нөхцөл бий.", "Only the condition that $y'$ is even was used. There is a condition on $x'$ too.")), ALLP, (3, ("$y'$-ийн $0$, $2$, $4$ утгыг тоолжээ. Утга бүрд $x'$-ийн хэд хэдэн утга тохирно.", "The values $0$, $2$, $4$ of $y'$ were counted. For each of them several values of $x'$ fit."))])])
def _(M, k, why, wr):
    im = {act(M, (x, y)) for x in range(-12, 13) for y in range(-12, 13)}
    assert sum((x, y) in im for x in range(6) for y in range(6)) == k
    inv = sp.Matrix(M).inv()
    f = lambda i: f"Eq(Mod({s(inv[i, 0])}*x + {s(inv[i, 1])}*y, 1), 0)"
    return P(f"Бүхэл координаттай бүх цэгийг ${mat(*M)}$ матрицаар хувиргав. $0 \\le x \\le 5$, $0 \\le y \\le 5$ байх бүхэл координаттай $36$ цэг бий. Тэдгээрээс хэд нь аль нэг цэгийн дүрс болох вэ?", f"Every point with whole coordinates is moved by the matrix ${mat(*M)}$. There are $36$ points with whole coordinates and $0 \\le x \\le 5$, $0 \\le y \\le 5$. How many of them are images of a point with whole coordinates?",
             n(k), [(n(v), "count", fb) for v, fb in wr], (f"{why[0]}. Хариу ${k}$.", f"{why[1]}. The answer is ${k}$."),
             ("Дүрс цэгийн $x'$, $y'$-ээс анхны $x$, $y$-г олоорой. Ямар үед тэдгээр бүхэл гарах вэ?", "Find the original $x$ and $y$ from $x'$ and $y'$. When are they whole?"),
             [f"Eq(Sum(Sum(Piecewise((1, {f(0)} & {f(1)}), (0, True)), (x, 0, 5)), (y, 0, 5)).doit(), {k})"])


PARTS = [A, B, C, DD, EE, FF, G, HH, Z]
