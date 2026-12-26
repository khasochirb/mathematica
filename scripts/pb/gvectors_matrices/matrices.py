# -*- coding: utf-8 -*-
"""Vectors and Matrices · Matrices and operations.

Skill: read a table of numbers by its addresses, add and scale it, multiply rows
by columns, and use the product for what it means: amounts times prices, routes
with a stop, a month passing, a pattern in the powers.
What goes wrong: row and column swapped in an address or a size; the product
taken entry by entry; AB and BA taken for the same; squares opened as if the
order did not matter; a power raised entry by entry.
Can do it: work back from a product to an unknown entry, read a map or a table
as a matrix, and find a high power from a pattern instead of by calculation.
"""
import itertools
import math

import sympy as sp

from bank_kit import WHY, W, Part, Q, big, circle, geo_fig, note, par, polygon, rat, seg, table
from bank_kit import P as _P
from vector_kit import basis, col, garrow, mat, vc, vectors

UNIT, PREFIX = "matrices-and-operations", "vec-ma"
TITLE = ("Матриц ба үйлдлүүд", "Matrices & Operations")
BLURB = ("Матрицын элемент ба хэмжээс, матрицыг нэмэх, тоогоор үржүүлэх, мөрийг баганаар үржүүлэх, үржвэрийн утга, дарааллын нөлөө, зам ба шилжилтийн матриц, нэгж матриц ба зэрэг.",
         "Entries and sizes, adding and scaling, rows times columns, what a product means, why the order matters, matrices of routes and of change, the identity and powers.")
MASTERY = {
    "skill": ("Хүснэгт, зураг, өгүүлбэрийг матрицаар бичиж, матрицуудыг нэмж үржүүлэн, үржвэр ба зэргийн утгыг тайлбарлана.",
              "Write a table, a map or a story as a matrix, add and multiply matrices, and say what a product or a power means."),
    "mistakes": [
        ("Элементийн хаяг, матрицын хэмжээст мөр ба баганыг солих.", "Swapping row and column in an address or in a size."),
        ("Үржвэрийг харгалзах элементүүдийг үржүүлж олох.", "Multiplying two matrices entry by entry."),
        ("$AB$ ба $BA$-г тэнцүү гэж үзэх.", "Taking $AB$ and $BA$ to be equal."),
        ("$(A + B)^2$ ба $(AB)^2$-ийг тооны томьёогоор бодох.", "Expanding $(A + B)^2$ and $(AB)^2$ as if $A$ and $B$ were numbers."),
        ("Диагональ биш матрицын элемент бүрийг зэрэгт дэвшүүлэх.", "Raising each entry to the power when the matrix is not diagonal."),
    ],
    "canDo": ("Үржвэрээс үл мэдэгдэх элементийг буцааж олж, зам ба шилжилтийн зургийг матрицаар бодож, өндөр зэргийг зүй тогтлоор нь олно.",
              "Work back from a product to an unknown entry, treat a map of routes or changes as a matrix, and find a high power from its pattern."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "transposed": ("Мөр ба баганыг сольжээ.", "Rows and columns are swapped."),
    "swapped": ("Хоёр тооны дарааллыг сольжээ.", "The two numbers are in the wrong order."),
    "order": ("Матрицуудыг эсрэг дарааллаар үржүүлжээ.", "The matrices were multiplied in the opposite order."),
    "entrywise": ("Харгалзах элементүүдийг үржүүлжээ. Үржвэрт мөрийг баганаар үржүүлж нэмнэ.", "Matching entries were multiplied. In a product, a row is multiplied by a column and the results are added."),
    "check-all": ("Энэ хариу бүх элементэд таарахгүй. Орлуулж шалгаарай.", "This does not fit every entry. Put it back and check."),
    "sizes": ("Хэмжээсүүдийг дарааллаар нь бичиж, зэргэлдээ хоёр тоог тулгаарай.", "Write the sizes in order and compare the two numbers that stand next to each other."),
})


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    """The kit's P with ~ for the identity matrix: E in the Mongolian lessons, I in the English ones."""
    def f(x, k):
        return f(x[k], k) if isinstance(x, tuple) else x.replace("~", "\\text{%s}" % "EI"[k])
    d = lambda x: (f(x, 0), f(x, 1))
    return _P(f(mn, 0), f(en, 1), d(ans), [(d(w[0]), w[1], *map(d, w[2:])) for w in wrong], d(why), d(hint), check, fig)


# --- helpers ----------------------------------------------------------------
MX = sp.Matrix
E2, O2 = sp.eye(2), sp.zeros(2)


def m(M):
    """A sympy matrix as LaTeX."""
    return mat(*MX(M).tolist())


def K(M):
    return f"${m(M)}$"


def c(M):
    """A matrix as a check string."""
    return "Matrix(" + str(MX(M).tolist()) + ")"


def ew(A, B):
    """The entry by entry product: the usual mistake."""
    return MX(A).multiply_elementwise(MX(B))


def n(v):
    return f"${rat(v)}$"


def pr(*v):
    return "$" + vc(*v) + "$"


def lin(k, x):
    """k times a letter: p, -p, 3p; nothing at all for 0."""
    k = Q(k)
    return "0" if k == 0 else x if k == 1 else "-" + x if k == -1 else rat(k) + x


def sgt(k, x):
    """A further term with a letter: + 3q, - q."""
    return ("- " if k < 0 else "+ ") + lin(abs(k), x)


def sg2(k):
    return ("- " if k < 0 else "+ ") + rat(abs(k))


def lin2(a, b, u, v, dot=False):
    """a u + b v for two named vectors or, with dot=True, two pairs of numbers."""
    f = lambda k, x: x if k == 1 else (("-" + x) if k == -1 else f"{k} \\cdot {x}" if dot else f"{k}{x}")
    return f(a, u) + (" + " if b > 0 else " - ") + f(abs(b), v)


def dots(v, w):
    """u1 \\cdot v1 + u2 \\cdot v2 + … with brackets round negative numbers."""
    return " + ".join(f"{par(a)} \\cdot {par(b)}" for a, b in zip(v, w))


def net(nodes, edges, height=190, r=.42, lab=.34, size=.26, labels=None):
    """A map: lettered circles and arrows. nodes = {name: (x, y)}, edges = [(from, to, text or None, where along)]; a pair of
    opposite arrows is drawn side by side. An edge with two=True as fifth item is a plain two-way road."""
    pts, objs = {}, []
    pairs = {(e[0], e[1]) for e in edges}
    for i, e in enumerate(edges):
        a, b = e[0], e[1]
        t, where = (list(e[2:]) + [None, .5])[:2] if len(e) > 3 else ((e[2] if len(e) > 2 else None), .5)
        (x, y), (p, q) = nodes[a], nodes[b]
        d = math.hypot(p - x, q - y)
        ux, uy = (p - x) / d, (q - y) / d
        s = .17 if (b, a) in pairs else 0
        ox, oy = -uy * s, ux * s
        k = math.sqrt(r * r - s * s) + .04
        pts[f"s{i}"], pts[f"e{i}"] = (x + ux * k + ox, y + uy * k + oy), (p - ux * k + ox, q - uy * k + oy)
        if len(e) > 4:
            objs.append(seg(f"s{i}", f"e{i}"))
        else:
            objs += garrow(pts, f"s{i}", f"e{i}", size=size)
        if t is not None:
            pts[f"t{i}"] = (x + (p - x) * where - uy * (s + lab), y + (q - y) * where + ux * (s + lab))
            objs.append(note(f"t{i}", t))
    for k, v in nodes.items():
        pts[f"n{k}"] = v
        objs += [circle(f"n{k}", r), note(f"n{k}", (labels or {}).get(k, k))]
    return geo_fig(pts, objs, height=height)


def pixels(M, height=130):
    """A picture of shaded and white squares: 1 is shaded."""
    M, pts, objs = MX(M), {}, []
    for i in range(M.rows):
        for j in range(M.cols):
            for k, (a, b) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                pts[f"p{i}_{j}_{k}"] = (j + a, -i - b)
            if M[i, j]:
                objs.append(polygon(*[f"p{i}_{j}_{k}" for k in range(4)], fill=True))
    for i in range(M.rows):
        for j in range(M.cols):
            objs.append(polygon(*[f"p{i}_{j}_{k}" for k in range(4)]))
    return geo_fig(pts, objs, height=height)


ROT = {"cw": lambda M: MX(M.cols, M.rows, lambda i, j: M[M.rows - 1 - j, i]),
       "ccw": lambda M: MX(M.cols, M.rows, lambda i, j: M[j, M.cols - 1 - i]),
       "half": lambda M: MX(M.rows, M.cols, lambda i, j: M[M.rows - 1 - i, M.cols - 1 - j])}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Матрицыг унших", "Reading a matrix"),
         ("Хэмжээс ба хаягт эхлээд мөр, дараа нь багана бичнэ. $a_{ij}$ нь $i$-р мөр, $j$-р баганын элемент.", "In a size and in an address the row comes first, then the column. $a_{ij}$ stands in row $i$, column $j$."),
         ("Матрицын хэмжээс, элементийн хаягийг хүснэгт, зураг, нөхцөлөөс унших.", "Read sizes and addresses from a table, a picture or a condition."),
         ("$m \\times n$ матрицад $mn$ элемент бий. Мөр бүрт $n$, багана бүрт $m$ элемент байна.", "An $m \\times n$ matrix has $mn$ entries: $n$ in every row and $m$ in every column."))


@A.kind("reverse", 1, [(4, 5), (7, 3), (2, 8)])
def _(a, b):
    return P(f"Матрицаас нэг мөр хасахад элементийн тоо нь {W(b, 'ins')} цөөрөв. Дараа нь үлдсэнээс нь нэг багана хасахад элементийн тоо дахин {W(a-1, 'ins')} цөөрөв. Анхны матрицын хэмжээсийг (мөрийн тоо, баганын тоо) хосоор бичээрэй.", f"When one row is removed from a matrix, the number of entries falls by ${b}$. Then one column is removed from what is left, and the number of entries falls by another ${a-1}$. Write the size of the original matrix as the pair (rows, columns).",
             pr(a, b), [(pr(b, a), "swapped"), (pr(a - 1, b), "one-off", ("Багана хасах үед нэг мөр аль хэдийн хасагдсан байсан. Тэр мөрийг буцааж нэмнэ.", "One row was already gone when the column was removed. Count that row again.")),
                        (pr(a, b + 1), "one-off", (f"Хасагдсан мөрөнд яг ${b}$ элемент байсан тул багана ${b}$ байна.", f"The removed row had exactly ${b}$ entries, so there are ${b}$ columns."))],
             (f"Нэг мөрөнд баганын тоотой тэнцүү элемент бий, тиймээс багана ${b}$. Багана хасах үед мөр ${a-1}$ байсан тул анх ${a-1} + 1 = {a}$ мөртэй байжээ.", f"A row has as many entries as there are columns, so there are ${b}$ columns. When the column was removed there were ${a-1}$ rows, so at first there were ${a-1} + 1 = {a}$."),
             ("Нэг мөрөнд хэдэн элемент байдаг вэ?", "How many entries are there in one row?"),
             [f"Eq({a}*{b}-({a}-1)*{b}, {b})", f"Eq(({a}-1)*{b}-({a}-1)*({b}-1), {a-1})"])


@A.kind("reverse", 2, [("row", 3, 5, 17, 24), ("col", 2, 4, 17, 30), ("row", 4, 3, 27, 40)])
def _(how, i, j, v, last):
    r = how == "row"
    if r:
        b = Q(v - j, i - 1); a = Q(last, b)
    else:
        a = Q(v - i, j - 1); b = Q(last, a)
    assert a.q == b.q == 1 and a > i - 1 and b > j - 1
    off = (f"Ийм хэмжээстэй матрицад яг ${last}$ элемент багтахгүй.", f"A matrix of this size does not have exactly ${last}$ entries.")
    w = ("мөр мөрөөр, зүүнээс баруун тийш", "row by row, from left to right") if r else ("багана баганаар, дээрээс доош", "column by column, from top to bottom")
    full, step = (i - 1, b) if r else (j - 1, a)
    return P(f"$1, 2, 3, \\ldots, {last}$ тоонуудыг $A$ матрицад {w[0]} дарааллаар нь бичиж дүүргэжээ. $a_{{{i}{j}}} = {v}$ бол матрицын хэмжээсийг (мөрийн тоо, баганын тоо) хосоор бичээрэй.", f"The numbers $1, 2, 3, \\ldots, {last}$ are written in order into a matrix $A$, {w[1]}, and fill it. It is known that $a_{{{i}{j}}} = {v}$. Write the size of the matrix as the pair (rows, columns).",
             pr(a, b), [(pr(b, a), "swapped"), (pr(a - 1, b), "count", off), (pr(a, b - 1), "count", off), (pr(a + 1, b), "count", off)],
             ((f"$a_{{{i}{j}}}$-ийн өмнө ${full}$ бүтэн " + ("мөр" if r else "багана") + f" бий. Тэдгээрт ${v} - {j if r else i} = {full*step}$ тоо орсон тул нэг " + ("мөрөнд" if r else "баганад") + f" ${full*step} : {full} = {step}$ тоо байна. Нөгөө хэмжээс нь ${last} : {step} = {last//step}$."),
              (f"Before $a_{{{i}{j}}}$ there are ${full}$ full " + ("rows" if r else "columns") + f". They hold ${v} - {j if r else i} = {full*step}$ numbers, so one " + ("row" if r else "column") + f" holds ${full*step} : {full} = {step}$. The other size is ${last} : {step} = {last//step}$.")),
             (f"${v}$ гэсэн тооны өмнө хэдэн бүтэн " + ("мөр" if r else "багана") + " дүүрсэн бэ?", f"How many full " + ("rows" if r else "columns") + f" come before the number ${v}$?"),
             [f"Eq({full}*{step}+{j if r else i}, {v})", f"Eq({a}*{b}, {last})"])


@A.kind("recall", 2, [("x^2", "x + y", "xy", -3, 4, 0), ("x^2", "2x + y", "y^2", 2, -5, 1), ("xy", "x - y", "x^2", -4, 1, 2)])
def _(p, q, r, x, y, k):
    X, Y = sp.symbols("x y")
    ex = [(X**2, X+Y, X*Y), (X**2, 2*X+Y, Y**2), (X*Y, X-Y, X**2)][k]
    v = [e.subs({X: x, Y: y}) for e in ex]
    sol = sp.solve([e - w for e, w in zip(ex, v)], [X, Y], dict=True)
    assert len(sol) == 1 and sol[0] == {X: x, Y: y}
    o = sp.solve(ex[1].subs(X, -x) - v[1], Y)[0]
    third = {0: ("xy", -x*o), 1: ("y^2", o*o), 2: ("xy", -x*o)}[k]
    return P(f"${mat((p, q), (r, 7))} = {mat((v[0], v[1]), (v[2], 7))}$ тэнцэтгэл биелэх $(x,\\ y)$ хосыг олоорой.", f"Find the pair $(x,\\ y)$ for which ${mat((p, q), (r, 7))} = {mat((v[0], v[1]), (v[2], 7))}$.",
             pr(x, y), [(pr(-x, o), "check-all"), (pr(y, x), "swapped"), (pr(-x, -y), "check-all")],
             (f"$x^2 = {x*x}$ тул $x = {abs(x)}$ эсвэл $x = {-abs(x)}$. ${q} = {v[1]}$ гэдгээс $x = {x}$ үед $y = {y}$, $x = {-x}$ үед $y = {o}$. Хоёр дахь хос дээр ${third[0]} = {rat(third[1])}$ болж таарахгүй. Иймд ${vc(x, y)}$.", f"$x^2 = {x*x}$, so $x = {abs(x)}$ or $x = {-abs(x)}$. From ${q} = {v[1]}$, $x = {x}$ gives $y = {y}$ and $x = {-x}$ gives $y = {o}$. The second pair makes ${third[0]} = {rat(third[1])}$, which does not match. So the pair is ${vc(x, y)}$."),
             ("Тэнцүү матрицын харгалзах элемент бүр тэнцүү. Олсон утгаа бүх элементэд шалгаарай.", "In equal matrices every pair of matching entries is equal. Test your values in all of them."),
             [f"Eq(({e}).subs(x, {x}).subs(y, {y}), {w})" for e, w in zip(ex, v)] + [f"Ne({third[1]}, {v[0 if k == 2 else 2]})"])


@A.kind("figure", 2, [((0, 4, 11, 17), "AC AD BC", "BD", ("AD - BC", "AD + BC", "AD - AC")), ((0, 6, 9, 20), "AB BD AC", "CD", ("AB + BD", "BD - AC", "AC + BD")), ((0, 5, 13, 16), "AC BD BC", "AD", ("AC + BD", "BD + BC", "AC + BC"))])
def _(pos, given, ask, wr):
    D = {a + b: pos[j] - pos[i] for i, a in enumerate("ABCD") for j, b in enumerate("ABCD") if i < j}
    giv = given.split()
    g = lambda a, b: "$0$" if a == b else f"${D[min(a, b) + max(a, b)]}$" if min(a, b) + max(a, b) in giv else "$x$" if min(a, b) + max(a, b) == ask else ""
    t = table(["", *[f"${k}$" for k in "ABCD"]], [[f"${a}$", *[g(a, b) for b in "ABCD"]] for a in "ABCD"])
    x = D[ask]
    f = {"BD": ("AD - AC + BC", D["AD"] - D["AC"] + D["BC"]), "CD": ("AB + BD - AC", D["AB"] + D["BD"] - D["AC"]), "AD": ("AC + BD - BC", D["AC"] + D["BD"] - D["BC"])}[ask]
    assert f[1] == x
    e = f[0]
    for k in giv:
        e = e.replace(k, str(D[k]))
    val = lambda q: int(sp.sympify(q, locals={k: sp.Integer(v) for k, v in D.items()}))
    bad = lambda q: (f"Энэ бол ${q}$. Замыг зураад, энэ нь ${ask}$-тэй тэнцүү биш болохыг хараарай.", f"That is ${q}$. Draw the road and see why it is not equal to ${ask}$.")
    return P(f"$A$, $B$, $C$, $D$ суурин нэг шулуун зам дагуу энэ дарааллаар оршино. Хүснэгтэд хоорондын зайг километрээр бичсэн, зарим нүд нь хоосон. $x$-ийг олоорой.{t}", f"The towns $A$, $B$, $C$, $D$ lie along one straight road in this order. The table gives the distances between them in kilometres, and some cells are empty. Find $x$.{t}",
             n(x), [(n(val(w)), "road", bad(w)) for w in wr],
             (f"$x$ нь ${ask[0]}$, ${ask[1]}$ хоёрын хоорондын зай. ${ask} = {f[0]} = {e} = {x}$.", f"$x$ is the distance between ${ask[0]}$ and ${ask[1]}$. ${ask} = {f[0]} = {e} = {x}$."),
             ("Замыг зураад, хүснэгтээс мэдэгдэж байгаа хэсгүүдийг тэмдэглээрэй.", "Draw the road and mark the distances that the table gives."),
             [f"Eq({e}, {x})"])


@A.kind("figure", 2, [("cw", ((1, 1, 0), (0, 1, 0))), ("half", ((1, 0, 0), (1, 1, 0))), ("ccw", ((0, 1, 1), (1, 0, 0)))])
def _(h, M):
    M = MX(M)
    R = ROT[h](M)
    say = {"cw": ("цагийн зүүний дагуу $90^\\circ$", "$90^\\circ$ clockwise"), "ccw": ("цагийн зүүний эсрэг $90^\\circ$", "$90^\\circ$ anticlockwise"), "half": ("$180^\\circ$", "through $180^\\circ$")}[h]
    mir = ("Энэ зураг эргэсэн биш, толинд туссан зураг болжээ.", "This picture is a mirror image, not a turned one.")
    if h == "half":
        wr = [(K(M[:, ::-1]), "mirror", mir), (K(M[::-1, :]), "mirror", mir), (K(M), "same", ("Энэ бол эргүүлэхээс өмнөх зураг.", "That is the picture before the turn."))]
        ex = ("Доод мөр дээр гарч, мөр бүрийн дараалал урвуу болно.", "The bottom row comes to the top, and the order in every row is reversed.")
    else:
        o = ROT["ccw" if h == "cw" else "cw"](M)
        wr = [(K(o), "turn", ("Зургийг эсрэг зүгт эргүүлжээ.", "The picture was turned the other way.")), (K(M.T), "mirror", mir), (K(M.T[::-1, ::-1]), "mirror", mir)]
        ex = ("Доод мөр шинэ зургийн зүүн багана болж, зүүн захын тоо нь дээрээ гарна.", "The bottom row becomes the left column of the new picture, with its left number at the top.") if h == "cw" else ("Дээд мөр шинэ зургийн зүүн багана болж, баруун захын тоо нь дээрээ гарна.", "The top row becomes the left column of the new picture, with its right number at the top.")
    return P(f"Зураг $2 \\times 3$ матрицаар хадгалагддаг: будсан нүд $1$, цагаан нүд $0$. Зургийг {say[0]} эргүүлэв. Шинэ зургийн матрицыг бичээрэй.", f"The picture is stored as a $2 \\times 3$ matrix: a shaded square is $1$, a white one $0$. The picture is turned {say[1]}. Write the matrix of the new picture.",
             K(R), wr, (f"Анхны матриц: {K(M)}. {ex[0]} Шинэ матриц: {K(R)}.", f"The original matrix is {K(M)}. {ex[1]} The new matrix is {K(R)}."),
             ("Эргүүлсний дараа анхны дээд мөр хаана очих вэ?", "Where does the top row go after the turn?"),
             [f"Eq({c(R)}[{i},{j}], {M[{'cw': (1-j, i), 'ccw': (j, 2-i), 'half': (1-i, 2-j)}[h]]})" for i in range(R.rows) for j in range(R.cols)],
             fig=pixels(M))


@A.kind("figure", 2, [("12 23 31 13",), ("21 23 32",), ("12 13 32",)])
def _(e):
    e = e.split()
    M = MX(3, 3, lambda i, j: int(f"{i+1}{j+1}" in e))
    N = {"1": (0, 0), "2": (4, 0), "3": (2, 2.9)}
    s = MX(3, 3, lambda i, j: max(M[i, j], M[j, i]))
    assert M.T != M and s != M
    rows = [[j + 1 for j in range(3) if M[i, j]] for i in range(3)]
    t = lambda k: " ".join((f"${i+1}$-ээс ".replace("3$-ээс", "3$-аас") if k == 0 else f"From ${i+1}$: ") + (", ".join(f"${j}$" for j in r) + ({1: " рүү.", 2: " луу.", 3: " руу."}[r[-1]] if k == 0 else ".") if r else ("зам гарахгүй." if k == 0 else "no road.")) for i, r in enumerate(rows))
    return P("Зурагт гурван суурингийн хоорондох нэг чиглэлийн замуудыг сумаар үзүүлжээ. $m_{ij}$ нь $i$-р суурингаас $j$-р суурин руу шууд очих замын тоо. $M$ матрицыг бичээрэй.", "The arrows in the figure are one-way roads between three towns. The entry $m_{ij}$ is the number of roads that go straight from town $i$ to town $j$. Write the matrix $M$.",
             K(M), [(K(M.T), "transposed", ("Сумны чиглэлийг эсрэгээр уншжээ. Мөр нь замын эхлэлийг заана.", "The arrows were read backwards. The row is where a road starts.")), (K(s), "one-way", ("Замуудыг хоёр чиглэлтэй мэт уншжээ.", "The roads were read as if they went both ways.")), (K(M + sp.eye(3)), "loop", ("Суурингаас өөр рүү нь буцдаг зам зурагт алга тул диагональ дээр $0$ байна.", "There is no road from a town to itself, so the diagonal holds $0$."))],
             (f"{t(0)} Мөр бүрт эдгээр баганад $1$, бусдад $0$ бичнэ.", f"{t(1)} Each row has $1$ in these columns and $0$ in the others."),
             ("$1$-р мөрөнд зөвхөн $1$-р суурингаас гарсан сумыг бичнэ.", "Row $1$ holds only the arrows that leave town $1$."),
             [f"Eq(sum({c(M)}), {len(e)})"] + [f"Eq({c(M)}[{int(x[0])-1},{int(x[1])-1}], 1)" for x in e],
             fig=net(N, [(x[0], x[1]) for x in e], height=170))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэмэх ба тоогоор үржүүлэх", "Adding and scaling"),
         ("Ижил хэмжээстэй матрицуудыг элемент бүрээр нэмнэ. $kA$ элемент бүрийг $k$ дахин авна.", "Matrices of the same size are added entry by entry. $kA$ multiplies every entry by $k$."),
         ("Матрицын нийлбэр, ялгавар, тоогоор үржүүлснийг өгөгдөл ба тэгшитгэлд хэрэглэх.", "Use sums, differences and multiples of matrices in data and in equations."),
         ("Матрицын тэгшитгэлийг тооных шиг хувиргаж болно: $2X + B = C$ бол $X = \\frac{1}{2}(C - B)$.", "A matrix equation is rearranged like one with numbers: if $2X + B = C$, then $X = \\frac{1}{2}(C - B)$."))


@B.kind("modelling", 1, [(((30, 25), (18, 40)), ((20, 10), (15, 0)), ((12, 17), (9, 22))), (((45, 12), (20, 33)), ((0, 30), (25, 10)), ((19, 14), (31, 8))), (((16, 50), (27, 24)), ((24, 0), (10, 20)), ((11, 35), (20, 16)))])
def _(S, R, L):
    S, R, L = map(MX, (S, R, L))
    V = S + R - L
    assert min(V) > 0 and V != S - L
    return P(f"Хоёр дэлгүүрт байгаа уутыг матрицаар бичжээ: мөр нь дэлгүүр, $1$-р багана нь гурил, $2$-р багана нь будаа. Өглөө $S = {m(S)}$ уут байв, өдөр нь $R = {m(R)}$ уут нэмж ирэв, орой $L = {m(L)}$ уут үлдэв. Тэр өдөр зарагдсан уутны матрицыг бичээрэй.", f"The sacks in two shops are written as matrices: the rows are the shops, column $1$ is flour, column $2$ is rice. In the morning there were $S = {m(S)}$ sacks, during the day $R = {m(R)}$ more arrived, and in the evening $L = {m(L)}$ were left. Write the matrix of the sacks sold that day.",
             K(V), [(K(S - L), "arrivals", ("Өдөр нь ирсэн уутыг тооцоогүй байна.", "The sacks that arrived during the day are left out.")), (K(S + R), "left", ("Орой үлдсэн уутыг хасаагүй байна.", "The sacks left in the evening are not taken away.")), (K(V.T), "transposed"), (K(S + L - R), "sign", ("Ирсэн уутыг нэмж, үлдсэнийг хасна.", "What arrived is added and what was left is subtracted."))],
             (f"Зарагдсан тоо нь $S + R - L = {m(S+R)} - {m(L)} = {m(V)}$.", f"The number sold is $S + R - L = {m(S+R)} - {m(L)} = {m(V)}$."),
             ("Нэг дэлгүүрийн гурилыг эхлээд бодоод үзээрэй.", "Work out the flour of one shop first."),
             [f"Eq({c(S)} + {c(R)} - {c(L)}, {c(V)})"])


@B.kind("reverse", 2, [(((12, 9), (7, 15)), ((20, 13), (11, 9))), (((30, 18), (25, 16)), ((14, 22), (25, 10))), (((8, 21), (13, 6)), ((18, 11), (7, 16)))])
def _(X, Y):
    X, Y = MX(X), MX(Y)
    T, D = X + Y, Y - X
    return P(f"Цайны газарт өглөө зарсан аяганы тоог $X$, оройныхыг $Y$ матрицаар бичжээ. Мөр нь цай ба кофе, багана нь бямба ба ням гараг. $X + Y = {m(T)}$, $Y - X = {m(D)}$ бол $X$ матрицыг олоорой.", f"In a café the cups sold in the morning are written in the matrix $X$ and those sold in the evening in $Y$. The rows are tea and coffee, the columns are Saturday and Sunday. It is known that $X + Y = {m(T)}$ and $Y - X = {m(D)}$. Find the matrix $X$.",
             K(X), [(K(Y), "other", ("Энэ бол $Y$. Бодлого $X$-ийг асуусан.", "That is $Y$. The question asks for $X$.")), (K(T - D), "not-halved", ("Энэ бол $2X$. Хоёрт хуваахаа мартжээ.", "That is $2X$. It still has to be halved.")), (K(T / 2), "half", ("Нийт тоог тэнцүү хуваажээ. Өглөө, оройн тоо тэнцүү биш.", "The total was shared equally, but the morning and the evening are not equal."))],
             (f"Нэгдүгээр тэнцэтгэлээс хоёрдугаарыг хасвал $2X = {m(T-D)}$, иймд $X = {m(X)}$.", f"Subtracting the second equation from the first gives $2X = {m(T-D)}$, so $X = {m(X)}$."),
             ("Хоёр тэнцэтгэлээс $Y$-г зайлуулаарай.", "Remove $Y$ from the two equations."),
             [f"Eq({c(X)} + {c(Y)}, {c(T)})", f"Eq({c(Y)} - {c(X)}, {c(D)})"])


@B.kind("reverse", 2, [(2, 15, 48), (3, 12, 21), (-1, 18, 3)])
def _(p, s, t):
    k = Q(t - p*s, 3)
    assert k.q == 1
    pm = {2: "2M", 3: "3M", -1: "-M"}[p]
    return P(f"$3 \\times 3$ хэмжээстэй $M$ матрицын мөр бүрийн нийлбэр ${s}$. $J$ нь бүх элемент нь $1$ байх $3 \\times 3$ матриц. ${pm} + kJ$ матрицын мөр бүрийн нийлбэр ${t}$ бол $k$-г олоорой.", f"In the $3 \\times 3$ matrix $M$ every row adds up to ${s}$. $J$ is the $3 \\times 3$ matrix with all entries $1$. In the matrix ${pm} + kJ$ every row adds up to ${t}$. Find $k$.",
             n(k), [(n(3*k), "not-divided", ("$k$ нэг мөрөнд гурван удаа нэмэгдэнэ.", "In one row $k$ is added three times.")), (n(Q(t - s, 3)), "not-scaled", (f"${p}$ гэсэн үржигдэхүүн мөрийн нийлбэрийг ч үржүүлнэ.", f"The factor ${p}$ multiplies the sum of the row too.")), (n(-k), "sign", ("Тэмдэг алдагджээ. Буцааж орлуулж шалгаарай.", "The sign was lost. Put the answer back and check."))],
             (f"${pm}$-ийн мөрийн нийлбэр ${p} \\cdot {s} = {p*s}$. $kJ$ мөр бүрт $3k$ нэмнэ. ${p*s} + 3k = {t}$, эндээс $k = {k}$.", f"A row of ${pm}$ adds up to ${p} \\cdot {s} = {p*s}$. $kJ$ adds $3k$ to every row. ${p*s} + 3k = {t}$, so $k = {k}$."),
             ("$M$-ийн элементүүдийг мэдэх шаардлагагүй. Нэг мөрийн нийлбэр хэрхэн өөрчлөгдөх вэ?", "You do not need the entries of $M$. How does the sum of one row change?"),
             [f"Eq({p}*{s} + 3*({k}), {t})"])


@B.kind("figure", 2, [(((40, 100), (200, 90)), ((200, 60), (120, 10)), 80), (((150, 80), (20, 60)), ((50, 30), (90, 160)), 110), (((30, 140), (75, 210)), ((180, 50), (105, 60)), 80)])
def _(X, Y, f):
    X, Y = MX(X), MX(Y)
    t = Q(f - X[0], Y[0] - X[0])
    v = (1 - t)*X[3] + t*Y[3]
    assert 0 < t < 1 and v.q == 1 and all(0 <= z <= 255 for z in [*X, *Y])
    w1, w2, w3 = t*X[3] + (1 - t)*Y[3], Q(X[3] + Y[3], 2), X[3] + f - X[0]
    return P(f"Видеонд нэг зураг нөгөө рүү аажим уусна. Дөрвөн цэгийн гэрэлтэлтийг $A = {m(X)}$ (эхний зураг), $B = {m(Y)}$ (сүүлийн зураг) матрицаар өгчээ. Завсрын зураг $F = (1 - t)A + tB$, $0 < t < 1$. $f_{{11}} = {f}$ байх агшинд $f_{{22}}$-г олоорой.", f"In a video one picture slowly changes into another. The brightness of four points is given by the matrices $A = {m(X)}$ (first picture) and $B = {m(Y)}$ (last picture). A picture in between is $F = (1 - t)A + tB$ with $0 < t < 1$. Find $f_{{22}}$ at the moment when $f_{{11}} = {f}$.",
             n(v), [(n(w1), "swapped-t", ("$t$ ба $1 - t$-г сольжээ.", "$t$ and $1 - t$ are swapped.")), (n(w3), "same-shift", ("Цэг бүр ижил хэмжээгээр өөрчлөгдөхгүй. Замынхаа ижил хэсгийг туулна.", "The points do not change by the same amount. Each covers the same part of its own way.")), (n(w2), "half", ("Энэ бол яг дундах зураг, $t = \\frac{1}{2}$ үеийнх.", "That is the picture exactly halfway, at $t = \\frac{1}{2}$."))],
             (f"$f_{{11}} = {X[0]} + t({Y[0]} - {X[0]}) = {f}$, эндээс $t = {rat(t)}$. Тэгвэл $f_{{22}} = {rat(1-t)} \\cdot {X[3]} + {rat(t)} \\cdot {Y[3]} = {v}$.", f"$f_{{11}} = {X[0]} + t({Y[0]} - {X[0]}) = {f}$, so $t = {rat(t)}$. Then $f_{{22}} = {rat(1-t)} \\cdot {X[3]} + {rat(t)} \\cdot {Y[3]} = {v}$."),
             ("Эхлээд $f_{11}$-ээс $t$-г олоорой.", "Find $t$ from $f_{11}$ first."),
             [f"Eq((1-Rational({t.p},{t.q}))*{X[0]}+Rational({t.p},{t.q})*{Y[0]}, {f})", f"Eq((1-Rational({t.p},{t.q}))*{X[3]}+Rational({t.p},{t.q})*{Y[3]}, {v})"])


@B.kind("reverse", 3, [((3, 8), (2, 5)), ((-1, 1), (7, 4)), ((6, -3), (-9, 2))])
def _(r1, r2):
    M = MX([r1, r2])
    S, N = (M + M.T)/2, (M - M.T)/2
    return P(f"$A = {m(M)}$ матрицыг $A = S + K$ нийлбэр болгон бичжээ. Энд $s_{{12}} = s_{{21}}$, харин $k_{{11}} = k_{{22}} = 0$ ба $k_{{21}} = -k_{{12}}$. $S$ матрицыг олоорой.", f"The matrix $A = {m(M)}$ is written as a sum $A = S + K$. Here $s_{{12}} = s_{{21}}$, while $k_{{11}} = k_{{22}} = 0$ and $k_{{21}} = -k_{{12}}$. Find the matrix $S$.",
             K(S), [(K(N), "other", ("Энэ бол $K$.", "That is $K$.")), (K(MX([[M[0], M[1]+M[2]], [M[1]+M[2], M[3]]])), "not-halved", (f"$a_{{12}} + a_{{21}} = 2s_{{12}}$ тул хоёрт хуваана.", f"$a_{{12}} + a_{{21}} = 2s_{{12}}$, so it has to be halved.")), (K(MX([[M[0], M[1]], [M[1], M[3]]])), "one-entry", ("$K$ нь $a_{12}$-ыг ч өөрчилнө. $a_{12}$ ба $a_{21}$ хоёуланг хэрэглээрэй.", "$K$ changes $a_{12}$ too. Use both $a_{12}$ and $a_{21}$."))],
             (f"Диагональ дээр $K$ тэг тул $s_{{11}} = {M[0]}$, $s_{{22}} = {M[3]}$. $a_{{12}} = s_{{12}} + k_{{12}}$, $a_{{21}} = s_{{12}} - k_{{12}}$. Нэмбэл $2s_{{12}} = {M[1]+M[2]}$, $s_{{12}} = {S[1]}$.", f"On the diagonal $K$ is zero, so $s_{{11}} = {M[0]}$ and $s_{{22}} = {M[3]}$. $a_{{12}} = s_{{12}} + k_{{12}}$ and $a_{{21}} = s_{{12}} - k_{{12}}$. Adding gives $2s_{{12}} = {M[1]+M[2]}$, $s_{{12}} = {S[1]}$."),
             ("$a_{12}$ ба $a_{21}$-ийг $s_{12}$, $k_{12}$-оор илэрхийлээрэй.", "Write $a_{12}$ and $a_{21}$ with $s_{12}$ and $k_{12}$."),
             [f"Eq({c(S)} + {c(N)}, {c(M)})", f"Eq({c(S)}[0,1], {c(S)}[1,0])", f"Eq({c(N)}[0,1], -{c(N)}[1,0])"])


@B.kind("find-the-mistake", 2, [(2, 3, ((4, -1), (3, 2)), ((1, -2), (5, -3)), 1, -8), (3, 2, ((2, 5), (-1, 0)), ((4, 1), (-3, 6)), 2, -9), (4, 5, ((1, -2), (3, 5)), ((-6, 1), (2, 3)), 3, -10)])
def _(p, q, X, Y, at, bad):
    X, Y = MX(X), MX(Y)
    R = p*X - q*Y
    wr = MX(R); wr[at] = bad
    a, b, v = X[at], Y[at], R[at]
    assert v != bad
    i, j = at//2 + 1, at % 2 + 1
    return P(f"$A = {m(X)}$, $B = {m(Y)}$. Оюун ${p}A - {q}B = {m(wr)}$ гэж бичжээ. Дөрвөн элементийн яг нэг нь буруу. Тэр элементийн зөв утгыг бичээрэй.", f"$A = {m(X)}$ and $B = {m(Y)}$. Oyuna writes ${p}A - {q}B = {m(wr)}$. Exactly one of the four entries is wrong. Write its correct value.",
             n(v), [(n(bad), "written", ("Энэ бол Оюуны бичсэн буруу утга.", "That is the wrong value Oyuna wrote.")), (n(p*a - b), "b-not-scaled", (f"$B$-ийн элементийг ${q}$ дахин авахаа мартжээ.", f"The entry of $B$ was not multiplied by ${q}$.")), (n(a - q*b), "a-not-scaled", (f"$A$-ийн элементийг ${p}$ дахин авахаа мартжээ.", f"The entry of $A$ was not multiplied by ${p}$.")), (n(p*a), "b-forgotten", ("$B$-ийн элементийг хасаагүй байна.", "The entry of $B$ was not subtracted."))],
             (f"Элемент бүрийг шалгавал ${i}$-р мөр, ${j}$-р баганынх буруу: ${p} \\cdot {par(a)} - {q} \\cdot {par(b)} = {v}$, харин ${bad}$ биш.", f"Checking every entry shows that the one in row ${i}$, column ${j}$ is wrong: ${p} \\cdot {par(a)} - {q} \\cdot {par(b)} = {v}$, not ${bad}$."),
             ("Нүд бүрийг дарааллаар нь бодож шалгаарай. Сөрөг тоотой үед тэмдгийг анхаараарай.", "Work out the cells one after another. Watch the signs where there are negative numbers."),
             [f"Eq({p}*{c(X)} - {q}*{c(Y)}, {c(R)})", f"Ne({v}, {bad})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Мөрийг баганаар үржүүлэх", "Rows times columns"),
         ("$AB$ үржвэрийн $i$-р мөр, $j$-р баганын элемент нь $A$-ийн $i$-р мөр ба $B$-ийн $j$-р баганын скаляр үржвэр.", "The entry of $AB$ in row $i$, column $j$ is the dot product of row $i$ of $A$ and column $j$ of $B$."),
         ("Үржвэрийн хэмжээс, элементийг шалгаж, үл мэдэгдэх элементийг буцааж олох.", "Check the size and the entries of a product, and work back to an unknown entry."),
         ("$(m \\times n)(n \\times p) = m \\times p$. Дотор талын хоёр тоо тэнцүү байх ёстой.", "$(m \\times n)(n \\times p) = m \\times p$. The two inner numbers must be equal."))


@C.kind("reverse", 1, [(4, 2, 1, 3, (3, 1, 2, 5)), (-2, 3, 4, 1, (5, 2, 3, -1)), (5, -1, 2, -3, (2, 4, 3, 6))])
def _(p, a, b, q, B4):
    X, Y = MX([[p, a], [b, q]]), MX(2, 2, B4)
    Z = X*Y
    r = Z[1]
    return P(f"Бэх асгарч гурван элемент харагдахгүй болсныг $p$, $q$, $r$ гэж тэмдэглэв: ${mat(('p', a), (b, 'q'))}{m(Y)} = {mat((Z[0], 'r'), (Z[2], Z[3]))}$. $r$-ийг олоорой.", f"Ink has covered three entries, which are called $p$, $q$ and $r$: ${mat(('p', a), (b, 'q'))}{m(Y)} = {mat((Z[0], 'r'), (Z[2], Z[3]))}$. Find $r$.",
             n(r), [(n(a*Y[1]), "entrywise"), (n(p*Y[2] + a*Y[3]), "row-by-row", ("Мөрийг мөрөөр үржүүлжээ. $r$ нь $1$-р мөр ба $2$-р баганаас гарна.", "A row was multiplied by a row. $r$ comes from row $1$ and column $2$.")), (n(p), "other", ("Энэ бол $p$-ийн утга. Одоо $r$-ийг олоорой.", "That is the value of $p$. Now find $r$."))],
             (f"$1$-р мөр ба $1$-р багана: ${Y[0]}p + {par(a)} \\cdot {par(Y[2])} = {Z[0]}$, эндээс $p = {p}$. Тэгвэл $r = {dots((p, a), (Y[1], Y[3]))} = {r}$.", f"Row $1$ and column $1$: ${Y[0]}p + {par(a)} \\cdot {par(Y[2])} = {Z[0]}$, so $p = {p}$. Then $r = {dots((p, a), (Y[1], Y[3]))} = {r}$."),
             ("$r$-ийг олоход $p$ хэрэгтэй. Үржвэрийн өөр элементээс $p$-г олоорой.", "You need $p$ for $r$. Another entry of the product gives $p$."),
             [f"Eq({c(X)}*{c(Y)}, {c(Z)})"])


@C.kind("figure", 1, [((2, 3), (3, 4), (4, 2)), ((3, 3), (3, 3), (3, 1)), ((2, 4), (4, 3), (2, 2))])
def _(*s):
    z = dict(zip("ABC", s))
    good = ["".join(o) for o in itertools.permutations("ABC") if z[o[0]][1] == z[o[1]][0] and z[o[1]][1] == z[o[2]][0]]
    k = len(good)
    two = sum(1 for x, y in itertools.permutations("ABC", 2) if z[x][1] == z[y][0])
    t = lambda a, b: table(["", "$A$", "$B$", "$C$"], [[a, *[f"${v[0]}$" for v in s]], [b, *[f"${v[1]}$" for v in s]]])
    chain = "$, $".join(good)
    return P("Гурван матрицын хэмжээс хүснэгтэд байна. Гурвууланг нь нэг нэг удаа авч үржүүлэх зургаан дараалал бий. Тэдгээрийн хэдэд нь үржвэр оршин байх вэ?" + t("Мөр", "Багана"), "The table gives the sizes of three matrices. There are six orders in which all three can be multiplied, each used once. In how many of them does the product exist?" + t("Rows", "Columns"),
             n(k), [(n(v), "sizes") for v in (6, 2 if k != 2 else 4, 3 if k != 3 else 1, 4)],
             (f"Зэргэлдээ хоёр матрицын эхнийхийн багана дараагийнхын мөртэй тэнцүү байх ёстой. Ийм дараалал: ${chain}$.", f"For neighbours, the columns of the first must equal the rows of the next. The orders that work: ${chain}$."),
             ("Эхлээд хоёр матрицын ямар үржвэр оршин байхыг жагсаагаарай.", "First list the products of two matrices that exist."),
             [f"Eq(sum([{', '.join(str(int(z[o[0]][1] == z[o[1]][0] and z[o[1]][1] == z[o[2]][0])) for o in itertools.permutations('ABC'))}]), {k})"] + [f"Eq({z[g[0]][1]}, {z[g[1]][0]})" for g in good])


@C.kind("reverse", 2, [(2, 3, 4, 7), (5, 2, 4, 3), (4, 3, 5, 2)])
def _(a, b, d, e):
    return P(f"$ABC$ үржвэр ${a} \\times {e}$ хэмжээстэй. $A$ матрицад ${a*b}$, $C$ матрицад ${d*e}$ элемент бий. $B$ матриц хэдэн элементтэй вэ?", f"The product $ABC$ is a ${a} \\times {e}$ matrix. $A$ has ${a*b}$ entries and $C$ has ${d*e}$ entries. How many entries has $B$?",
             n(b*d), [(n(a*e), "outer", ("Энэ бол $ABC$ үржвэрийн элементийн тоо.", "That is the number of entries of the product $ABC$.")), (n(b + d), "added", ("Мөр, баганын тоог нэмсэн байна. Элементийн тоо нь үржвэр нь.", "The numbers of rows and columns were added. The number of entries is their product.")), (n(a*b*d*e), "all", ("$A$ ба $C$-ийн элементийн тоог үржүүлжээ. Энэ нь $B$-д хамаагүй мөр, баганыг ч оруулна.", "The entry counts of $A$ and $C$ were multiplied. That brings in rows and columns that $B$ does not have.")), (n(b*b), "square", ("$B$ квадрат матриц биш.", "$B$ is not a square matrix."))],
             (f"$A$ нь ${a}$ мөртэй тул баганын тоо ${a*b} : {a} = {b}$. $C$ нь ${e}$ баганатай тул мөрийн тоо ${d*e} : {e} = {d}$. $B$ нь ${b} \\times {d}$ хэмжээстэй, ${b*d}$ элементтэй.", f"$A$ has ${a}$ rows, so it has ${a*b} : {a} = {b}$ columns. $C$ has ${e}$ columns, so it has ${d*e} : {e} = {d}$ rows. $B$ is ${b} \\times {d}$ and has ${b*d}$ entries."),
             ("Үржвэрийн мөр $A$-аас, багана $C$-ээс ирдэг.", "The rows of the product come from $A$, its columns from $C$."),
             [f"Eq(({a*b}/{a})*({d*e}/{e}), {b*d})"])


@C.kind("find-the-mistake", 2, [((2, 4, 1, 5), (3, 6, 2, 3), (1, 2)), ((2, 1, 3, -3), (8, 5, 4, 2), (2, 1)), ((3, 2, 0, 4), (1, 5, 6, 2), (2, 2))])
def _(X, Y, at):
    X, Y = MX(2, 2, X), MX(2, 2, Y)
    T, H = X*Y, ew(X, Y)
    ok = [(i+1, j+1) for i in range(2) for j in range(2) if T[i, j] == H[i, j]]
    assert ok == [at]
    i, j = at
    return P(f"$A = {m(X)}$, $B = {m(Y)}$. Тэмүүлэн $AB$-г олохдоо харгалзах элементүүдийг үржүүлж ${m(H)}$ гэж бичжээ. Арга нь буруу ч нэг элемент нь санамсаргүй зөв гарчээ. Тэр элементийн хаягийг (мөр, багана) хосоор бичээрэй.", f"$A = {m(X)}$ and $B = {m(Y)}$. To find $AB$, Temuulen multiplies the matching entries and writes ${m(H)}$. The method is wrong, but by luck one entry is right. Write its address as the pair (row, column).",
             pr(i, j), [(pr(a+1, b+1), "wrong-cell", (f"Энэ нүдэнд жинхэнэ үржвэр нь ${T[a, b]}$.", f"In this cell the true product has ${T[a, b]}$.")) for a in range(2) for b in range(2) if (a+1, b+1) != at],
             (f"Жинхэнэ үржвэр: $AB = {m(T)}$. Зөвхөн ${i}$-р мөр, ${j}$-р баганын элемент давхцана: ${T[i-1, j-1]}$.", f"The true product is $AB = {m(T)}$. Only the entry in row ${i}$, column ${j}$ agrees: ${T[i-1, j-1]}$."),
             ("$AB$-г зөв бодоод хоёр матрицыг харьцуулаарай.", "Work out $AB$ correctly and compare the two matrices."),
             [f"Eq({c(X)}*{c(Y)}, {c(T)})", f"Eq({T[i-1, j-1]}, {X[i-1, j-1]}*({Y[i-1, j-1]}))"] + [f"Ne({T[a, b]}, {H[a, b]})" for a in range(2) for b in range(2) if (a+1, b+1) != at])


@C.kind("compare", 2, [(5, 2, 6, 1), (1, 4, 5, 3), (3, 5, 2, 4)])
def _(a, b, d, e):
    L, R_ = a*b*d + a*d*e, b*d*e + a*b*e
    v = abs(L - R_)
    t = lambda x, y: table(["", "$A$", "$B$", "$C$"], [[x, f"${a}$", f"${b}$", f"${d}$"], [y, f"${b}$", f"${d}$", f"${e}$"]])
    lo, hi = ("A(BC)", "(AB)C") if R_ < L else ("(AB)C", "A(BC)")
    return P(f"$m \\times n$ матрицыг $n \\times p$ матрицаар үржүүлэхэд тоо үржүүлэх үйлдэл $mnp$ удаа хийнэ. $ABC$ үржвэрийг $(AB)C$ эсвэл $A(BC)$ гэж бодож болно. Үйлдэл цөөтэй арга нь нөгөөгөөсөө хэдэн үржүүлэх үйлдлээр цөөн бэ?" + t("Мөр", "Багана"), f"To multiply an $m \\times n$ matrix by an $n \\times p$ matrix, numbers are multiplied $mnp$ times. The product $ABC$ can be worked out as $(AB)C$ or as $A(BC)$. How many fewer multiplications does the shorter way need?" + t("Rows", "Columns"),
             n(v), [(n(min(L, R_)), "count", (f"Энэ бол ${lo}$ аргын бүх үйлдэл. Ялгаврыг асуусан.", f"That is the full count for ${lo}$. The difference is asked for.")), (n(max(L, R_)), "count", (f"Энэ бол ${hi}$ аргын бүх үйлдэл. Ялгаврыг асуусан.", f"That is the full count for ${hi}$. The difference is asked for.")), (n(abs(a*b*d - b*d*e)), "first-only", ("Зөвхөн эхний үржүүлгийг харьцуулжээ. Хоёр дахь үржүүлгийг ч тоолно.", "Only the first multiplications were compared. Count the second ones too."))],
             (f"$(AB)C$: ${a} \\cdot {b} \\cdot {d} + {a} \\cdot {d} \\cdot {e} = {L}$. $A(BC)$: ${b} \\cdot {d} \\cdot {e} + {a} \\cdot {b} \\cdot {e} = {R_}$. Ялгавар нь ${v}$.", f"$(AB)C$: ${a} \\cdot {b} \\cdot {d} + {a} \\cdot {d} \\cdot {e} = {L}$. $A(BC)$: ${b} \\cdot {d} \\cdot {e} + {a} \\cdot {b} \\cdot {e} = {R_}$. The difference is ${v}$."),
             ("$AB$ ба $BC$ ямар хэмжээстэй вэ?", "What are the sizes of $AB$ and $BC$?"),
             [f"Eq(Abs({a}*{b}*{d}+{a}*{d}*{e}-{b}*{d}*{e}-{a}*{b}*{e}), {v})"])


@C.kind("reverse", 3, [((2, 3, 5), (4, 1, 6)), ((1, -2, 4), (3, 5, -1)), ((6, 2, 3), (2, 5, 4))])
def _(u, v):
    M = MX(3, 1, u)*MX(1, 3, v)
    s = "\\ast"
    x = M[2, 2]
    show = mat((M[0, 0], s, M[0, 2]), (M[1, 0], M[1, 1], s), (s, M[2, 1], "x"))
    assert Q(M[1, 0]*M[0, 2], M[0, 0]) == M[1, 2]
    return P(f"$3 \\times 1$ баганыг $1 \\times 3$ мөрөөр үржүүлэхэд ${show}$ гарсан. $\\ast$ нь арилсан элементийг заана. $x$-ийг олоорой.", f"A $3 \\times 1$ column is multiplied by a $1 \\times 3$ row, and the result is ${show}$. The sign $\\ast$ marks an entry that has been rubbed out. Find $x$.",
             n(x), [(n(M[1, 2] + M[2, 1] - M[1, 1]), "additive", ("Мөрүүд тогтмол тоогоор биш, тогтмол харьцаагаар ялгаатай.", "The rows differ by a constant ratio, not by a constant number.")), (n(M[1, 2]*M[2, 1]), "not-divided", (f"Энэ үржвэрийг ${M[1, 1]}$-д хуваах үлдсэн.", f"This product still has to be divided by ${M[1, 1]}$.")), (n(M[1, 2]), "wrong-cell", ("Энэ бол $x$-ийн дээрх элемент.", "That is the entry above $x$.")), (n(M[0, 2]*Q(M[2, 1], M[1, 1])), "wrong-row", ("Харьцааг $2$-р мөрөөс авсан тул үржүүлэх элемент нь ч $2$-р мөрийнх байна.", "The ratio was taken from row $2$, so the entry to multiply must be from row $2$ too."))],
             (f"Ийм үржвэрт мөрүүд пропорциональ. $1$-р мөрийг ${rat(Q(M[1, 0], M[0, 0]))}$ тоогоор үржүүлбэл $2$-р мөр гарах тул түүний сүүлийн элемент ${rat(Q(M[1, 0], M[0, 0]))} \\cdot {par(M[0, 2])} = {M[1, 2]}$. $2$-р мөрийг ${rat(Q(M[2, 1], M[1, 1]))}$ тоогоор үржүүлбэл $3$-р мөр гарна: $x = {rat(Q(M[2, 1], M[1, 1]))} \\cdot {par(M[1, 2])} = {x}$.",
              f"In such a product the rows are proportional. Row $2$ is ${rat(Q(M[1, 0], M[0, 0]))}$ times row $1$, so its last entry is ${rat(Q(M[1, 0], M[0, 0]))} \\cdot {par(M[0, 2])} = {M[1, 2]}$. Row $3$ is ${rat(Q(M[2, 1], M[1, 1]))}$ times row $2$, so $x = {rat(Q(M[2, 1], M[1, 1]))} \\cdot {par(M[1, 2])} = {x}$."),
             ("Мөр бүр нэг ижил мөрийг ямар нэг тоогоор үржүүлснээс гарсан.", "Every row is the same row multiplied by some number."),
             [f"Eq({c(MX(3, 1, u))}*{c(MX(1, 3, v))}, {c(M)})", f"Eq(Rational({M[1, 0]*M[0, 2]}, {M[0, 0]})*Rational({M[2, 1]}, {M[1, 1]}), {x})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Үржвэрийн утга", "What a product means"),
         ("Мөрийг баганаар үржүүлэхэд юуг юугаар үржүүлж нэмж байгааг үргэлж нэрлээрэй.", "When a row meets a column, always say what is multiplied by what and then added."),
         ("Матрицын үржвэрийг өгөгдөл, вектор, мөр баганын үйлдэл болгон тайлбарлах.", "Read a matrix product in data, with vectors and as an operation on rows and columns."),
         ("$A\\begin{pmatrix} x \\\\ y \\end{pmatrix}$ нь $A$-ийн $1$-р баганыг $x$ дахин, $2$-р баганыг $y$ дахин авч нэмсэнтэй тэнцүү.", "$A\\begin{pmatrix} x \\\\ y \\end{pmatrix}$ is $x$ times column $1$ of $A$ plus $y$ times column $2$."))


@D.kind("modelling", 2, [((2, 1), (3, 4), (4, 2), 3, 5), ((1, 2), (4, 3), (6, 1), 5, 2), ((3, 2), (2, 5), (2, 4), 4, 3)])
def _(ch, tb, mon, a, t):
    paint, saw = a*ch[1] + t*tb[1], a*ch[0] + t*tb[0]
    H = lambda v: (f"${v}$ цаг", f"${v}$ hours")
    t1 = lambda w: table(["", w[0], w[1]], [[w[2], *map(n, mon)], [w[3], n(a), "$x$"]])
    t2 = lambda w: table(["", w[4], w[5]], [[w[0], *map(n, ch)], [w[1], *map(n, tb)]])
    mn = ("Сандал", "Ширээ", "Даваа", "Мягмар", "Хөрөөдөх", "Будах")
    en = ("Chairs", "Tables", "Monday", "Tuesday", "Sawing", "Painting")
    return P(f"Эхний хүснэгтэд цехийн хоёр өдөр хийсэн сандал, ширээний тоог, дараагийнхад нэг бүтээгдэхүүнд шаардагдах цагийг өгчээ. Мягмар гарагт будахад нийт ${paint}$ цаг орсон. Тэр өдөр хөрөөдөхөд нийт хэдэн цаг орсон бэ?{t1(mn)}{t2(mn)}", f"The first table gives the number of chairs and tables a workshop made on two days, the second the hours needed for one item. On Tuesday painting took ${paint}$ hours in all. How many hours did sawing take that day?{t1(en)}{t2(en)}",
             H(saw), [(H(paint), "given", ("Энэ бол өгөгдсөн будах цаг.", "Those are the painting hours that were given.")), (H(t), "other", ("Энэ бол $x$, ширээний тоо. Одоо хөрөөдөх цагийг бодоорой.", "That is $x$, the number of tables. Now work out the sawing hours.")), (H(mon[0]*ch[0] + mon[1]*tb[0]), "wrong-row", ("Энэ бол даваа гарагийн хөрөөдөх цаг.", "Those are the sawing hours of Monday.")), (H(saw + paint), "all", ("Хөрөөдөх, будах цагийг нэмжээ.", "The sawing and painting hours were added."))],
             (f"Будах: ${a} \\cdot {ch[1]} + x \\cdot {tb[1]} = {paint}$, эндээс $x = {t}$. Хөрөөдөх: ${a} \\cdot {ch[0]} + {t} \\cdot {tb[0]} = {saw}$ цаг.", f"Painting: ${a} \\cdot {ch[1]} + x \\cdot {tb[1]} = {paint}$, so $x = {t}$. Sawing: ${a} \\cdot {ch[0]} + {t} \\cdot {tb[0]} = {saw}$ hours."),
             ("Мягмар гарагийн мөрийг будах цагийн баганаар үржүүлээрэй.", "Multiply the row of Tuesday by the column of painting."),
             [f"Eq({c([list(mon), [a, t]])}*{c([ch, tb])}, {c(MX([mon, [a, t]])*MX([ch, tb]))})", f"Eq({a}*{ch[0]}+{t}*{tb[0]}, {saw})", f"Eq({a}*{ch[1]}+{t}*{tb[1]}, {paint})"])


@D.kind("modelling", 2, [((5, 2, 1), (1, 4, 3), (1200, 800, 500), (1000, 900, 700)), ((2, 6, 0), (4, 1, 3), (1500, 600, 400), (1100, 800, 500)), ((3, 1, 5), (6, 1, 0), (900, 700, 600), (1000, 500, 300))])
def _(p, q, u, v):
    N, R_ = MX([p, q]), MX([u, v]).T
    T = N*R_
    best = [min(T[i, 0], T[i, 1]) for i in range(2)]
    assert (T[0, 0] < T[0, 1]) != (T[1, 0] < T[1, 1])
    tot = sum(best)
    M_ = lambda x: (f"${big(x)}$ төгрөг", f"${big(x)}$ tugrik")
    ta = lambda w: table(["", *w[:3]], [[w[3], *map(n, p)], [w[4], *map(n, q)]])
    tb = lambda w: table(["", w[5], w[6]], [[w[i], f"${u[i]}$", f"${v[i]}$"] for i in range(3)])
    mn, en = ("Дэвтэр", "Үзэг", "Баллуур", "Ану", "Бат", "$A$ дэлгүүр", "$B$ дэлгүүр"), ("Notebooks", "Pens", "Erasers", "Anu", "Bat", "Shop $A$", "Shop $B$")
    return P(f"Эхний хүснэгтэд хоёр хүүхдийн авах зүйлийн тоог, дараагийнхад нэг ширхгийн үнийг төгрөгөөр өгчээ. Хүүхэд бүр бүх зүйлээ нэг дэлгүүрээс, өөртөө хямд тусахаар нь авна. Хоёулаа нийт хэдэн төгрөг төлөх вэ?{ta(mn)}{tb(mn)}", f"The first table gives how many things two children need, the second the price of one piece in tugrik. Each child buys everything in one shop, the cheaper one for that child. How much do the two pay together?{ta(en)}{tb(en)}",
             M_(tot), [(M_(T[0, 0] + T[1, 0]), "one-shop", ("Хоёулаа $A$ дэлгүүрээс авсан үеийн дүн. Хүүхэд бүрт тусад нь харьцуулаарай.", "That is the total if both buy in shop $A$. Compare the shops for each child separately.")), (M_(T[0, 1] + T[1, 1]), "one-shop", ("Хоёулаа $B$ дэлгүүрээс авсан үеийн дүн. Хүүхэд бүрт тусад нь харьцуулаарай.", "That is the total if both buy in shop $B$. Compare the shops for each child separately.")), (M_(sum(T) - tot), "dearer", ("Хүүхэд бүрт үнэтэй тусах дэлгүүрийг авчээ.", "The dearer shop was taken for each child."))],
             (f"Тооны матрицыг үнийн матрицаар үржүүлбэл ${m(N)}{m(R_)} = {m(T)}$. Мөр нь хүүхэд, багана нь дэлгүүр. Мөр бүрийн бага тоог авбал ${big(best[0])} + {big(best[1])} = {big(tot)}$ төгрөг.", f"The numbers times the prices: ${m(N)}{m(R_)} = {m(T)}$. The rows are the children, the columns the shops. The smaller number of each row gives ${big(best[0])} + {big(best[1])} = {big(tot)}$ tugrik."),
             ("Дөрвөн дүн гарна: хоёр хүүхэд, хоёр дэлгүүр.", "There are four totals: two children and two shops."),
             [f"Eq({c(N)}*{c(R_)}, {c(T)})", f"Eq(Min({T[0,0]},{T[0,1]})+Min({T[1,0]},{T[1,1]}), {tot})"])


@D.kind("figure", 2, [((2, 1), (-1, 2), 2, -1), ((1, 2), (3, -1), -2, 1), ((3, 1), (1, -2), 1, -2)])
def _(a, b, x, y):
    T = (a[0]*x + b[0]*y, a[1]*x + b[1]*y)
    M = MX([[a[0], b[0]], [a[1], b[1]]])
    assert M*MX([x, y]) == MX(T) and M.det() != 0 and max(map(abs, T)) <= 6
    alt = (x + y, y) if (x + y, y) != (y, x) else (x, x + y)
    return P(f"$A$ матрицын $1$-р багана нь $\\overrightarrow{{OP}}$ (улбар шар), $2$-р багана нь $\\overrightarrow{{OQ}}$ (цэнхэр) векторын координатууд. $A{col('x', 'y')}$ нь зурагт тэмдэглэсэн $T$ цэгийн координатууд бол $(x,\\ y)$ хосыг олоорой.", f"Column $1$ of the matrix $A$ holds the coordinates of $\\overrightarrow{{OP}}$ (orange), column $2$ those of $\\overrightarrow{{OQ}}$ (blue). The product $A{col('x', 'y')}$ gives the coordinates of the point $T$ in the figure. Find the pair $(x,\\ y)$.",
             pr(x, y), [(pr(*T), "given", ("Энэ бол $T$ цэгийн координат. $x$, $y$ нь векторуудыг хэд дахин авахыг заана.", "Those are the coordinates of $T$. The numbers $x$ and $y$ say how many times each vector is taken.")), (pr(y, x), "swapped"), (pr(-x, -y), "sign", ("Чиглэл эсрэгээрээ болжээ.", "The directions are reversed.")), (pr(*alt), "arith")],
             (f"$T = {vc(*T)}$ байх ёстой: $x \\cdot {vc(*a)} + y \\cdot {vc(*b)} = {vc(*T)}$. $x = {x}$, $y = {y}$ үед ${vc(a[0]*x, a[1]*x)} + {vc(b[0]*y, b[1]*y)} = {vc(*T)}$.", f"We need $T = {vc(*T)}$: $x \\cdot {vc(*a)} + y \\cdot {vc(*b)} = {vc(*T)}$. With $x = {x}$, $y = {y}$ we get ${vc(a[0]*x, a[1]*x)} + {vc(b[0]*y, b[1]*y)} = {vc(*T)}$."),
             ("Үржвэр нь $x\\overrightarrow{OP} + y\\overrightarrow{OQ}$. $O$-оос $T$ хүртэл хоёр векторын дагуу алхаж үзээрэй.", "The product is $x\\overrightarrow{OP} + y\\overrightarrow{OQ}$. Walk from $O$ to $T$ along the two vectors."),
             [f"Eq({c(M)}*{c([[x], [y]])}, {c([[T[0]], [T[1]]])})", f"Ne({a[0]*b[1] - a[1]*b[0]}, 0)"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), a), ((0, 0), b)], blue=[1], points=[(0, 0, "O"), (*a, "P"), (*b, "Q"), (*T, "T")]))


@D.kind("reverse", 2, [((1, 2, 3, 6), "4x/y5"), ((2, -1, -4, 2), "x3/8y"), ((3, -2, 6, -4), "2x/y9")])
def _(X, k):
    X = MX(2, 2, X)
    x, y = {"4x/y5": (-10, -2), "x3/8y": (4, 6), "2x/y9": (6, 3)}[k]
    show = {"4x/y5": ((4, "x"), ("y", 5)), "x3/8y": (("x", 3), (8, "y")), "2x/y9": ((2, "x"), ("y", 9))}[k]
    Y = MX([[{"x": x, "y": y}.get(v, v) for v in r] for r in show])
    a, b = X[0], X[1]
    assert X*Y == O2
    eq = lambda j: " + ".join(f"{par(p)} \\cdot {par(v) if not isinstance(v, str) else v}" for p, v in zip((a, b), (show[0][j], show[1][j])))
    return P(f"${m(X)}{mat(*show)}$ үржвэр тэг матриц байв. Хоёр үржигдэхүүний аль нь ч тэг матриц биш. $(x,\\ y)$ хосыг олоорой.", f"The product ${m(X)}{mat(*show)}$ is the zero matrix, although neither factor is. Find the pair $(x,\\ y)$.",
             pr(x, y), [(pr(y, x), "swapped"), (pr(-x, -y), "sign", ("Тэмдэг алдагджээ. Мөр баганын нийлбэр тэг болохыг шалгаарай.", "The signs are lost. Check that each row times column adds up to zero.")), (pr(0, 0), "zero", ("$x = y = 0$ үед үржвэр тэг матриц болохгүй. Мөрийг баганаар үржүүлж шалгаарай.", "With $x = y = 0$ the product is not the zero matrix. Check with rows times columns.")), (pr(x, -y), "check-all")],
             (f"$1$-р мөрийг хоёр баганаар үржүүлбэл ${eq(0)} = 0$, ${eq(1)} = 0$. Эндээс $x = {x}$, $y = {y}$. $2$-р мөр нь $1$-р мөрийг ${rat(X[2]/a)}$ тоогоор үржүүлсэн тул тэнд ч тэг гарна.", f"Row $1$ times the two columns gives ${eq(0)} = 0$ and ${eq(1)} = 0$. So $x = {x}$ and $y = {y}$. Row $2$ is ${rat(X[2]/a)}$ times row $1$, so it gives zeros too."),
             ("Нэгдүгээр мөрийг багана бүрээр үржүүлж тэгтэй тэнцүүлээрэй.", "Multiply the first row by each column and set the result equal to zero."),
             [f"Eq({c(X)}*{c(Y)}, {c(O2)})"])


@D.kind("open", 3, [("right", ((1, 3), (0, 1)), 0), ("left", ((1, -2), (0, 1)), 1), ("right", ((0, 1), (2, 0)), 2)])
def _(side, T, i):
    T = MX(T)
    X = MX(sp.symbols("p q r s")).reshape(2, 2)
    goal = [(("p", "q + 3p"), ("r", "s + 3r")), (("p - 2r", "q - 2s"), ("r", "s")), (("2q", "p"), ("2s", "r"))][i]
    res = X*T if side == "right" else T*X
    want = MX([[sp.sympify(v.replace("3p", "3*p").replace("3r", "3*r").replace("2r", "2*r").replace("2s", "2*s").replace("2q", "2*q")) for v in r] for r in goal])
    assert (res - want).expand() == O2
    L = "AT" if side == "right" else "TA"
    g = mat(*goal)
    sy = mat(("p", "q"), ("r", "s"))
    step = [("$1$-р багана хэвээр, $2$-р багана дээр $1$-рийг гурав дахин авч нэмсэн", "Column $1$ stays, and three times column $1$ is added to column $2$"),
            ("$2$-р мөр хэвээр, $1$-р мөрөөс $2$-рыг хоёр дахин авч хассан", "Row $2$ stays, and twice row $2$ is taken away from row $1$"),
            ("Багануудын байр солигдож, шинэ $1$-р багана хоёр дахин авагдсан", "The columns change places, and the new column $1$ is doubled")][i]
    wr = [(K(T.T), "transposed"), (K(T.inv()), "undo", ("Энэ матриц эсрэг үйлдлийг хийнэ.", "This matrix does the opposite operation.")),
          (K([((1, 1), (3, 1)), ((1, 0), (2, 1)), ((0, 2), (2, 0))][i]), "check-all"), (K([((3, 1), (0, 1)), ((-2, 1), (0, 1)), ((2, 0), (0, 1))][i]), "check-all")]
    return P(f"$p$, $q$, $r$, $s$ ямар ч тоо байсан $A = {sy}$ матрицын хувьд ${L} = {g}$. $T$ матрицыг олоорой.", f"For the matrix $A = {sy}$ with any numbers $p$, $q$, $r$, $s$, the product is ${L} = {g}$. Find the matrix $T$.",
             K(T), wr,
             (f"{step[0]}. $A$-ийн оронд нэгж матриц $~$ тавибал үржвэр нь $T$ өөрөө гарна: $p = s = 1$, $q = r = 0$ үед $T = {m(T)}$.", f"{step[1]}. Put the identity matrix $~$ in place of $A$: then the product is $T$ itself. With $p = s = 1$, $q = r = 0$ we get $T = {m(T)}$."),
             ("$A$-ийн оронд нэгж матриц авбал үржвэр юу болох вэ?", "What does the product become if $A$ is the identity matrix?"),
             [f"Eq({c(X)}*{c(T)}, {c(res)})" if side == "right" else f"Eq({c(T)}*{c(X)}, {c(res)})", f"Eq({c(res)}.subs([(Symbol('p'),1),(Symbol('q'),0),(Symbol('r'),0),(Symbol('s'),1)]), {c(T)})"])


@D.kind("compare", 2, [((1, 0, 1), (0, 1, 1), ((14, 23, 9), (31, 12, 27), (18, 6, 22))), ((1, -1, 0), (1, 1, 1), ((25, 17, 30), (12, 28, 19), (21, 8, 16))), ((0, 1, 1), (1, 0, -1), ((13, 26, 11), (35, 18, 20), (24, 15, 17)))])
def _(u, v, M):
    M, u_, v_ = MX(M), MX(1, 3, u), MX(3, 1, v)
    r = (u_*M*v_)[0]
    w1 = (v_.T*M*u_.T)[0]
    w2 = sum(M)
    k = next(i for i in range(3) if u[i])
    w3 = sum(M[k, j]*v[j] for j in range(3))
    um = (u_*M).tolist()[0]
    return P(f"$M = {m(M)}$ матрицын мөр нь гурван дэлгүүр, багана нь $1$, $2$, $3$-р сар, элемент нь зарсан унадаг дугуйн тоо. ${m(u_)}M{m(v_)}$ үржвэр ямар тоо вэ?", f"In the matrix $M = {m(M)}$ the rows are three shops, the columns are months $1$, $2$, $3$, and the entries are the numbers of bicycles sold. What number is the product ${m(u_)}M{m(v_)}$?",
             n(r), [(n(w1), "transposed", ("Мөр, баганын үүргийг сольжээ. Зүүн талын мөр нь дэлгүүрүүдийг, баруун талын багана нь саруудыг тооцно.", "The roles are swapped. The row on the left works on the shops, the column on the right on the months.")), (n(w3), "one-row", ("Зөвхөн нэг дэлгүүрийг авчээ. Зүүн талын мөрөнд тэг биш хоёр тоо бий.", "Only one shop was used. The row on the left has two numbers that are not zero.")), (n(w2), "all", ("Энэ бол бүх элементийн нийлбэр.", "That is the sum of all entries.")), (n(r + 10), "arith")],
             (f"Зүүн талын мөр дэлгүүрүүдийг нэгтгэнэ: ${m([um])}$. Дараа нь саруудаар: ${dots([a for a, b in zip(um, v)], v)} = {r}$.", f"The row on the left combines the shops: ${m([um])}$. Then the months: ${dots([a for a, b in zip(um, v)], v)} = {r}$."),
             ("$0$, $1$, $-1$ гэсэн тоонууд мөр эсвэл баганыг орхих, нэмэх, хасахыг заана.", "The numbers $0$, $1$ and $-1$ say which rows or columns are left out, added or subtracted."),
             [f"Eq({c(u_)}*{c(M)}*{c(v_)}, {c([[r]])})"])


@D.kind("figure", 3, [((2, 1), (1, -2), (1, 1), (1, 3), (-4, 1)), ((1, 3), (3, -1), (2, -1), (2, 2), (5, -1)), ((3, 1), (2, 2), (-1, 2), (-2, 3), (1, -1))])
def _(u, v, k, Au, Av):
    a, b = k
    w = tuple(a*p + b*q for p, q in zip(u, v))
    im = tuple(a*p + b*q for p, q in zip(Au, Av))
    M = MX([Au, Av]).T * MX([u, v]).T.inv()
    assert M*MX(w) == MX(im)
    U = lin2(a, b, "\\overrightarrow{OU}", "\\overrightarrow{OV}")
    return P(f"$A$ матриц $U$ цэгийг $P$ цэгт, $V$ цэгийг $Q$ цэгт буулгана: $A{m(MX(u))}$ нь $P$-ийн, $A{m(MX(v))}$ нь $Q$-ийн координат. Зургийг ашиглан $A{m(MX(w))}$ үржвэрийг хос тоогоор бичээрэй.", f"The matrix $A$ sends the point $U$ to $P$ and the point $V$ to $Q$: $A{m(MX(u))}$ gives the coordinates of $P$ and $A{m(MX(v))}$ those of $Q$. Use the figure to find $A{m(MX(w))}$ and write it as a pair.",
             pr(*im), [(pr(*[p + q for p, q in zip(Au, Av)]) if k != (1, 1) else pr(*[p - q for p, q in zip(Au, Av)]), "arith", ("Өгөгдсөн вектор $\\overrightarrow{OU}$, $\\overrightarrow{OV}$-ээр хэрхэн илэрхийлэгдэхийг дахин шалгаарай.", "Check again how the given vector is built from $\\overrightarrow{OU}$ and $\\overrightarrow{OV}$.")), (pr(*w), "not-mapped", ("Энэ бол $A$-аар үржүүлэхээс өмнөх вектор.", "That is the vector before it is multiplied by $A$.")), (pr(*im[::-1]), "swapped"), (pr(-im[0], -im[1]), "sign", ("Тэмдэг эсрэгээрээ болжээ.", "The signs are reversed."))],
             (f"${vc(*w)} = {U}$. Матрицаар үржүүлэхэд векторуудын нийлбэр ба тоон үржигдэхүүн хадгалагдах тул үр дүн нь ${lin2(a, b, vc(*Au), vc(*Av), dot=True)} = {vc(*im)}$.", f"${vc(*w)} = {U}$. Multiplying by a matrix keeps sums and multiples of vectors, so the result is ${lin2(a, b, vc(*Au), vc(*Av), dot=True)} = {vc(*im)}$."),
             (f"${vc(*w)}$ векторыг $\\overrightarrow{{OU}}$ ба $\\overrightarrow{{OV}}$-ээр илэрхийлээрэй. $A$-г олох шаардлагагүй.", f"Write the vector ${vc(*w)}$ with $\\overrightarrow{{OU}}$ and $\\overrightarrow{{OV}}$. There is no need to find $A$."),
             [f"Eq({a}*{c(MX(u))} + ({b})*{c(MX(v))}, {c(MX(w))})", f"Eq({c(M)}*{c(MX(u))}, {c(MX(Au))})", f"Eq({c(M)}*{c(MX(v))}, {c(MX(Av))})", f"Eq({c(M)}*{c(MX(w))}, {c(MX(im))})"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), u), ((0, 0), v), ((0, 0), Au), ((0, 0), Av)], blue=[2, 3], points=[(0, 0, "O"), (*u, "U"), (*v, "V"), (*Au, "P"), (*Av, "Q")]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дараалал ба үйлдлийн хуулиуд", "Order and the laws"),
         ("Матрицыг үржүүлэхэд хаалтыг зөөж болно, дарааллыг сольж болохгүй.", "In a product of matrices brackets may be moved, but the order may not be changed."),
         ("$AB$ ба $BA$-г ялгаж, хуулиудыг зөв хэрэглэн тооцоог хялбарчлах.", "Keep $AB$ and $BA$ apart and use the laws to save work."),
         ("$A(BC) = (AB)C$, $A(B + C) = AB + AC$. Харин $AB = BA$ ерөнхийдөө биелэхгүй.", "$A(BC) = (AB)C$ and $A(B + C) = AB + AC$. But $AB = BA$ is not true in general."))


@E.kind("reverse", 2, [((1, 2, 3, 4), 2, -3), ((2, -1, 4, 3), -1, 5), ((0, 3, 1, -2), 2, 1)])
def _(X, t, e):
    X = MX(2, 2, X)
    Y = t*X + e*E2
    p, q = Y[0], Y[2]
    s = sp.symbols("p q")
    B_ = MX([[s[0], Y[1]], [s[1], Y[3]]])
    sol = sp.solve(list(X*B_ - B_*X), s, dict=True)
    assert sol == [{s[0]: p, s[1]: q}]
    return P(f"$A = {m(X)}$, $B = {mat(('p', Y[1]), ('q', Y[3]))}$ матрицын хувьд $AB = BA$. $(p,\\ q)$ хосыг олоорой.", f"For $A = {m(X)}$ and $B = {mat(('p', Y[1]), ('q', Y[3]))}$ we have $AB = BA$. Find the pair $(p,\\ q)$.",
             pr(p, q), [(pr(q, p), "swapped"), (pr(t*X[0], q), "check-all"), (pr(-p, q), "check-all"), (pr(p, -q), "check-all")],
             (f"$1$-р мөр, $1$-р багана: ${lin(X[0], 'p')} {sgt(X[1], 'q')} = {lin(X[0], 'p')} {sg2(Y[1]*X[2])}$, эндээс $q = {q}$. $1$-р мөр, $2$-р багана: ${X[0]} \\cdot {par(Y[1])} + {par(X[1])} \\cdot {par(Y[3])} = {lin(X[1], 'p')} {sg2(Y[1]*X[3])}$, эндээс $p = {p}$.".replace("0p ", ""), f"Row $1$, column $1$: ${lin(X[0], 'p')} {sgt(X[1], 'q')} = {lin(X[0], 'p')} {sg2(Y[1]*X[2])}$, so $q = {q}$. Row $1$, column $2$: ${X[0]} \\cdot {par(Y[1])} + {par(X[1])} \\cdot {par(Y[3])} = {lin(X[1], 'p')} {sg2(Y[1]*X[3])}$, so $p = {p}$.".replace("0p ", "")),
             ("$AB$ ба $BA$-ийн $1$-р мөрийн элементүүдийг тэнцүүлээрэй.", "Set the entries in the first rows of $AB$ and $BA$ equal."),
             [f"Eq({c(X)}*{c(Y)}, {c(Y)}*{c(X)})"])


@E.kind("reverse", 3, [((1, 2, 3), (2, 2), -5), ((2, 1, -3), (5, 3), 3), ((-1, 4, 2), (3, 2), 7)])
def _(x, y, k):
    a, b, d = x
    e, f = y
    X, Y = MX([[a, b], [d, -a]]), MX([[k, e], [f, -k]])
    assert X*Y + Y*X == O2
    return P(f"$A = {m(X)}$, $B = {mat(('k', e), (f, '-k'))}$ матрицын хувьд $(A + B)^2 = A^2 + B^2$ тэнцэтгэл биелнэ. $k$-г олоорой.", f"For $A = {m(X)}$ and $B = {mat(('k', e), (f, '-k'))}$ the equality $(A + B)^2 = A^2 + B^2$ is true. Find $k$.",
             n(k), [(n(-k), "sign", ("Тэмдэг алдагджээ. $AB + BA$-г дахин шалгаарай.", "The sign was lost. Check $AB + BA$ again.")), (n(Q(-b*f, a)), "one-order", ("Зөвхөн $AB$-г тэгтэй тэнцүүлжээ. $BA$ гишүүн ч бий.", "Only $AB$ was set equal to zero. There is a term $BA$ too.")), (n(2*a*k), "not-divided", ("$k$-ийн өмнөх коэффициентод хуваахаа мартжээ.", "The result was not divided by the coefficient of $k$."))],
             (f"$(A + B)^2 = A^2 + AB + BA + B^2$ тул $AB + BA$ тэг матриц байна. Түүний $1$-р мөр, $1$-р баганын элемент: $({lin(a, 'k')} {sg2(b*f)}) + ({lin(a, 'k')} {sg2(e*d)}) = 0$, эндээс $k = {k}$. Бусад элемент ч тэг болно.", f"$(A + B)^2 = A^2 + AB + BA + B^2$, so $AB + BA$ must be the zero matrix. Its entry in row $1$, column $1$: $({lin(a, 'k')} {sg2(b*f)}) + ({lin(a, 'k')} {sg2(e*d)}) = 0$, so $k = {k}$. The other entries are zero as well."),
             ("$(A + B)(A + B)$-ийн хаалтыг дараалал солихгүйгээр нээгээрэй.", "Open $(A + B)(A + B)$ without changing any order."),
             [f"Eq(({c(X)}+{c(Y)})**2, {c(X)}**2+{c(Y)}**2)", f"Eq(solve(2*({a})*Symbol('k')+({b*f+e*d}), Symbol('k'))[0], {k})"])


AW = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


@E.kind("explain", 2, [("d", 0), ("s", 1), ("r", 2)])
def _(k, i):
    st = {"d": ("$A$, $B$ нь $2 \\times 2$ диагональ матриц бол $AB = BA$.", "$A$ and $B$ are $2 \\times 2$ diagonal matrices. Then $AB = BA$."),
          "s": ("$A$, $B$ нь $2 \\times 2$ матриц бол $(A + B)(A - B) = A^2 - B^2$.", "$A$ and $B$ are $2 \\times 2$ matrices. Then $(A + B)(A - B) = A^2 - B^2$."),
          "r": ("$A$ нь $2 \\times 3$, $B$ нь $3 \\times 2$ матриц бол $AB = BA$.", "$A$ is a $2 \\times 3$ matrix and $B$ is a $3 \\times 2$ matrix. Then $AB = BA$.")}[k]
    ex = {"d": ("Хоёр дарааллаар ч диагональ дээрх харгалзах тоонууд үржигдэнэ, тоог үржүүлэхэд дараалал хамаагүй.", "In both orders the matching numbers on the diagonal are multiplied, and for numbers the order does not matter."),
          "s": ("$(A + B)(A - B) = A^2 - AB + BA - B^2$. Энэ нь $AB = BA$ үед $A^2 - B^2$-тэй тэнцүү, бусад үед тэнцүү биш.", "$(A + B)(A - B) = A^2 - AB + BA - B^2$. This equals $A^2 - B^2$ when $AB = BA$ and does not otherwise."),
          "r": ("$AB$ нь $2 \\times 2$, $BA$ нь $3 \\times 3$ хэмжээстэй. Хэмжээс нь өөр матрицууд тэнцүү байж чадахгүй.", "$AB$ is $2 \\times 2$ and $BA$ is $3 \\times 3$. Matrices of different sizes cannot be equal.")}[k]
    fb = {"d": ("Хоёр диагональ матриц аваад хоёр дарааллаар нь үржүүлж үзээрэй.", "Take two diagonal matrices and multiply them in both orders."), "s": ("$B = A$ үеийг, дараа нь $AB \\ne BA$ байх жишээг шалгаарай.", "Test $B = A$, and then an example with $AB \\ne BA$."), "r": ("$AB$ ба $BA$-ийн хэмжээсийг бичээрэй.", "Write down the sizes of $AB$ and $BA$.")}[k]
    ch = {"d": ["Eq(Matrix([[Symbol('a'),0],[0,Symbol('b')]])*Matrix([[Symbol('u'),0],[0,Symbol('v')]]), Matrix([[Symbol('u'),0],[0,Symbol('v')]])*Matrix([[Symbol('a'),0],[0,Symbol('b')]]))"],
          "s": ["Ne(Matrix([[1,1],[0,1]])*Matrix([[1,0],[1,1]]), Matrix([[1,0],[1,1]])*Matrix([[1,1],[0,1]]))", "Eq(Matrix([[3,0],[0,4]])*Matrix([[1,0],[0,2]]), Matrix([[3,0],[0,4]])*Matrix([[1,0],[0,2]]))"],
          "r": ["Ne(2, 3)"]}[k]
    return P(f"«{st[0]}» Энэ нь хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.", f"“{st[1]}” How often is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             AW[i], [(AW[j], "example", fb) for j in range(3) if j != i] + [(("шийдэх боломжгүй", "it cannot be decided"), "example", fb)], ex,
             ("Энгийн тоонуудтай жишээ зохиож шалгаарай.", "Make an example with simple numbers and test it."), ch)


@E.kind("reverse", 3, [(2, 5), (3, 4), (-2, 6)])
def _(t, k):
    X = MX([[1, 0], [0, 1], [2, 3]]); Y = MX([[t, 0, 0], [0, t, 0]])
    assert Y*X == t*E2 and (X*Y)**k == t**(k-1)*(X*Y) and X*Y != sp.zeros(3)
    v = t**(k-1)
    return P(f"$A$ нь $3 \\times 2$, $B$ нь $2 \\times 3$ матриц, $BA = {m(t*E2)}$. $C = AB$ гэж тэмдэглэе. $C^{k} = tC$ байх $t$ тоог олоорой.", f"$A$ is a $3 \\times 2$ matrix, $B$ is a $2 \\times 3$ matrix, and $BA = {m(t*E2)}$. Let $C = AB$. Find the number $t$ for which $C^{k} = tC$.",
             n(v), [(n(t**k), "one-more", (f"$A$ ба $B$-ийн хооронд $BA$ хос ${k-1}$ удаа гарна, ${k}$ удаа биш.", f"The pair $BA$ appears ${k-1}$ times between the outer $A$ and $B$, not ${k}$ times.")), (n(t*(k-1)), "added", (f"$BA$ бүр ${t}$ гэсэн үржигдэхүүн өгнө. Тэдгээрийг нэмэхгүй, үржүүлнэ.", f"Every $BA$ gives the factor ${t}$. These factors are multiplied, not added.")), (n(t), "one-only", ("Энэ нь зөвхөн $C^2$-д тохирно.", "That is right only for $C^2$.")), (n(-v), "sign", ("Тэмдгийг шалгаарай.", "Check the sign."))],
             (f"$C^2 = ABAB = A(BA)B = {t}AB = {t}C$. Нэг удаа үржүүлэх бүрд ${t}$ гэсэн үржигдэхүүн нэмэгдэх тул $C^{k} = {par(t)}^{k-1}C = {v}C$. Иймд $t = {v}$.", f"$C^2 = ABAB = A(BA)B = {t}AB = {t}C$. Each further multiplication brings another factor ${t}$, so $C^{k} = {par(t)}^{k-1}C = {v}C$. Hence $t = {v}$."),
             ("$C^2 = ABAB$ гэж бичээд хаалтыг дундуур нь тавиарай.", "Write $C^2 = ABAB$ and put the brackets in the middle."),
             [f"Eq({c(Y)}*{c(X)}, {c(t*E2)})", f"Eq(({c(X)}*{c(Y)})**{k}, {v}*({c(X)}*{c(Y)}))"])


@E.kind("compare", 2, [("AX+BX", (17, -8, 23, 41), (-7, 8, -23, -31), (3, -2, 4, 5)), ("XA-XB", (36, 48, 29, 57), (36, 47, 28, 57), (6, -1, 2, 9)), ("AX+BX", (45, 19, -37, 52), (-43, -19, 37, -49), (4, 7, -1, 6))])
def _(k, X, Y, Z):
    X, Y, Z = (MX(2, 2, v) for v in (X, Y, Z))
    left = k == "AX+BX"
    s = X + Y if left else X - Y
    r = s*Z if left else Z*s
    sh = "AX + BX" if left else "XA - XB"
    f = "(A + B)X" if left else "X(A - B)"
    d = s[0, 0] == s[1, 1] and s[0, 1] == 0
    return P(f"$A = {m(X)}$, $B = {m(Y)}$, $X = {m(Z)}$. ${sh}$ матрицыг олоорой.", f"$A = {m(X)}$, $B = {m(Y)}$, $X = {m(Z)}$. Find the matrix ${sh}$.",
             K(r), [(K(Z*s if left else s*Z), "order", ("$X$ матриц буруу талд нь оржээ.", "$X$ was put on the wrong side.")), (K(ew(s, Z)), "entrywise"), (K(Z), "factor-lost", (f"Энэ бол $X$ өөрөө. ${f[1:6] if left else 'A - B'}$ матрицаар үржүүлэх үлдсэн.", f"That is $X$ itself. It still has to be multiplied by ${f[1:6] if left else 'A - B'}$.")), (K(MX([[r[0], r[1]], [Z[2], Z[3]]])), "one-row", ("Хоёр дахь мөрийг үржүүлээгүй байна.", "The second row was not multiplied.")), (K(s), "factor-lost", (f"$X$-ээр үржүүлэх үлдсэн.", f"It still has to be multiplied by $X$."))],
             (f"${sh} = {f}$ бөгөөд ${f[1:6] if left else 'A - B'} = {m(s)}$. Иймд үр дүн нь " + (f"${m(s)}{m(Z)}" if left else f"${m(Z)}{m(s)}") + f" = {m(r)}$.", f"${sh} = {f}$, and ${f[1:6] if left else 'A - B'} = {m(s)}$. So the result is " + (f"${m(s)}{m(Z)}" if left else f"${m(Z)}{m(s)}") + f" = {m(r)}$."),
             ("$X$-ийг хаалтын гадна гаргаарай. Ямар талд нь гарах вэ?", "Take $X$ outside a bracket. On which side does it stand?"),
             [f"Eq({c(X)}*{c(Z)}+{c(Y)}*{c(Z)}, {c(r)})" if left else f"Eq({c(Z)}*{c(X)}-{c(Z)}*{c(Y)}, {c(r)})"])


@E.kind("find-the-mistake", 2, [((1, 0, 0, -1), (0, 1, 1, 0)), ((1, 0, 0, -1), (1, 2, 0, -1)), ((0, 1, 1, 0), (1, 0, 1, -1))])
def _(X, Y):
    X, Y = MX(2, 2, X), MX(2, 2, Y)
    assert X*X == E2 and Y*Y == E2
    T = X*Y
    r = T*T
    assert r != E2
    w = [(K(E2), "opened", ("Энэ бол $A^2B^2$, Доржийн хариу.", "That is $A^2B^2$, the answer of Dorj.")), (K(T), "not-squared", ("Энэ бол $AB$. Квадрат зэрэгт дэвшүүлэх үлдсэн.", "That is $AB$. It still has to be squared."))]
    if (Y*X)**2 != r:
        w.append((K((Y*X)**2), "order"))
    w += [(K(ew(T, T)), "entrywise"), (K(2*T), "doubled", ("$(AB)^2$-ийг $2AB$-гээр сольжээ.", "$(AB)^2$ was replaced by $2AB$.")), (K(-r), "sign", ("Тэмдэг бүгд эсрэгээрээ болжээ.", "All the signs are reversed."))]
    return P(f"$A = {m(X)}$, $B = {m(Y)}$. Дорж $A^2$ ба $B^2$ хоёул нэгж матриц болохыг хараад «$(AB)^2 = A^2B^2$ тул энэ ч нэгж матриц» гэж бичжээ. Энэ нь буруу. $(AB)^2$ матрицын зөв утгыг бичээрэй.", f"$A = {m(X)}$ and $B = {m(Y)}$. Dorj sees that $A^2$ and $B^2$ are both the identity matrix and writes “$(AB)^2 = A^2B^2$, so this is the identity matrix too”. This is wrong. Write the correct matrix $(AB)^2$.",
             K(r), w, (f"$(AB)^2 = ABAB$, дунд талын $BA$-г $AB$-ээр сольж болохгүй. $AB = {m(T)}$ тул $(AB)^2 = {m(r)}$.", f"$(AB)^2 = ABAB$, and the $BA$ in the middle may not be changed into $AB$. $AB = {m(T)}$, so $(AB)^2 = {m(r)}$."),
             ("Эхлээд $AB$-г олоод, дараа нь өөрөөр нь үржүүлээрэй.", "Find $AB$ first and then multiply it by itself."),
             [f"Eq({c(X)}**2, {c(E2)})", f"Eq({c(Y)}**2, {c(E2)})", f"Eq(({c(X)}*{c(Y)})**2, {c(r)})"])


# ---------------------------------------------------------------- F
F = Part("F", 2, ("Замын ба шилжилтийн матриц", "Matrices of routes and of change"),
         ("Зургаас матрицыг нь бичээд үржүүлээрэй. Үржвэр завсрын цэг бүрээр дамжих боломжийг нэмдэг.", "Write the matrix of the figure and multiply. A product adds up what passes through each point in between."),
         ("Замын зураг, холбоосын зураг, хувийн шилжилтийг матрицаар бодох.", "Use matrices for maps, networks and moves given in percent."),
         ("$M$ нь шууд замын матриц бол $M^2$-ийн $i$-р мөр, $j$-р баганын элемент нь $i$-ээс $j$ хүртэл яг хоёр замаар очих аргын тоо.", "If $M$ is the matrix of direct roads, the entry of $M^2$ in row $i$, column $j$ is the number of ways to go from $i$ to $j$ by exactly two roads."))


@F.kind("figure", 1, [((2, 3, 1, 4), (3, 1, 2, 2)), ((1, 2, 5, 3), (4, 2, 1, 3)), ((3, 1, 2, 4), (1, 5, 2, 3))])
def _(X, Y):
    X, Y = MX(2, 2, X), MX(2, 2, Y)
    T = X*Y
    N = {"A1": (0, 3), "A2": (0, 0), "B1": (4.6, 3), "B2": (4.6, 0), "C1": (9.2, 3), "C2": (9.2, 0)}
    ed = [(f"{p}{i+1}", f"{q}{j+1}", str(Z[i, j]), .5 if i == j else .3) for p, q, Z in (("A", "B", X), ("B", "C", Y)) for i in range(2) for j in range(2)]
    return P("Зурагт $A$ хотууд, $B$ өртөөнүүд, $C$ хотуудын хоорондох автобусны өөр өөр чиглэлийн тоог сум бүр дээр бичжээ. $w_{ij}$ нь $A_i$-ээс $C_j$ хүртэл нэг өртөөгөөр дамжин очих аргын тоо. $W$ матрицыг бичээрэй.", "In the figure the number on an arrow is the number of different bus lines from the towns $A$ to the stations $B$ and from there to the towns $C$. The entry $w_{ij}$ is the number of ways to go from $A_i$ to $C_j$ through one station. Write the matrix $W$.",
             K(T), [(K(Y*X), "order"), (K(T.T), "transposed", ("Мөр нь $A$ хотыг, багана нь $C$ хотыг заана.", "The row is the town $A$, the column is the town $C$.")), (K(X + Y), "added", ("Хоёр хэсгийн чиглэлийг нэмжээ. Эхний хэсгийн сонголт бүр дараагийнх бүртэй хослоно.", "The lines of the two parts were added. Every line of the first part can be followed by every line of the second.")), (K(ew(X, Y)), "entrywise")],
             (f"$W = {m(X)}{m(Y)} = {m(T)}$. Жишээ нь $w_{{11}} = {dots(X[0, :], Y[:, 0])} = {T[0]}$: $B_1$-ээр ба $B_2$-оор дамжих аргуудыг нэмжээ.", f"$W = {m(X)}{m(Y)} = {m(T)}$. For example $w_{{11}} = {dots(X[0, :], Y[:, 0])} = {T[0]}$: the ways through $B_1$ and through $B_2$ are added."),
             ("$A_1$-ээс $C_1$ хүртэл $B_1$-ээр хэдэн арга, $B_2$-оор хэдэн арга байна вэ?", "How many ways lead from $A_1$ to $C_1$ through $B_1$, and how many through $B_2$?"),
             [f"Eq({c(X)}*{c(Y)}, {c(T)})"],
             fig=net(N, ed, labels={k: k[0] + "₁₂"[int(k[1]) - 1] for k in N}, height=150, r=.5, lab=.4, size=.3))


@F.kind("figure", 2, [("12 23 34 45 15 13", 5), ("12 23 34 45 15 14 24", 5), ("12 23 34 45 56 16 14 25", 6)])
def _(e, k):
    e = e.split()
    M = sp.zeros(k)
    for x in e:
        i, j = int(x[0]) - 1, int(x[1]) - 1
        M[i, j] = M[j, i] = 1
    r = (M*M).trace()
    assert r == 2*len(e)
    N = {str(i+1): (3*math.cos(math.pi/2 - 2*math.pi*i/k), 3*math.sin(math.pi/2 - 2*math.pi*i/k)) for i in range(k)}
    deg = [sum(M[i, :]) for i in range(k)]
    return P(f"Зурагт ${k}$ суурин ба тэдгээрийг холбосон хоёр чиглэлийн замуудыг үзүүлжээ. $m_{{ij}}$ нь $i$, $j$ суурингийн хооронд шууд зам байвал $1$, үгүй бол $0$. $M^2$ матрицын гол диагональ дээрх элементүүдийн нийлбэрийг олоорой.", f"The figure shows ${k}$ towns and the two-way roads between them. The entry $m_{{ij}}$ is $1$ if a road joins the towns $i$ and $j$ directly, and $0$ if not. Find the sum of the entries on the main diagonal of $M^2$.",
             n(r), [(n(len(e)), "once", ("Зам бүр хоёр үзүүртэй тул хоёр удаа тоологдоно.", "Every road has two ends, so it is counted twice.")), (n(0), "m-not-square", ("$M$-ийн диагональ тэг. $M^2$-ийнх өөр: суурингаас гараад буцаж ирж болно.", "The diagonal of $M$ is zero. That of $M^2$ is not: you can leave a town and come back.")), (n(k), "identity", (f"Диагональ дээр $1$ биш, тухайн суурингаас гарсан замын тоо байна.", f"The diagonal does not hold $1$ but the number of roads at each town.")), (n(sum(M*M)), "all", ("$M^2$-ийн бүх элементийг нэмжээ.", "All the entries of $M^2$ were added."))],
             (f"$M^2$-ийн $i$-р диагональ элемент нь $i$-ээс гараад хоёр замаар буцаж $i$-д ирэх аргын тоо, өөрөөр хэлбэл $i$-д нийлсэн замын тоо. ${' + '.join(map(str, deg))} = {r}$.", f"The diagonal entry number $i$ of $M^2$ counts the ways to leave $i$ and return in two roads, which is the number of roads at $i$. ${' + '.join(map(str, deg))} = {r}$."),
             ("Суурингаас гараад яг хоёр замаар буцаж ирэх хэдэн арга байна вэ?", "In how many ways can you leave a town and be back after exactly two roads?"),
             [f"Eq(trace({c(M)}*{c(M)}), {r})"],
             fig=net(N, [(x[0], x[1], None, .5, True) for x in e], height=200))


SQ = {"1": (0, 3), "2": (4.2, 3), "3": (4.2, 0), "4": (0, 0)}


@F.kind("figure", 2, [("12 23 24 32 34 41",), ("12 13 21 23 34 41",), ("13 14 21 32 34 43",)])
def _(e):
    e = e.split()
    M = MX(4, 4, lambda i, j: int(f"{i+1}{j+1}" in e))
    S = M + M*M
    zero = [(i+1, j+1) for i in range(4) for j in range(4) if i != j and S[i, j] == 0]
    assert len(zero) == 1, zero
    i, j = zero[0]
    oth = [(a, b) for a in range(1, 5) for b in range(1, 5) if a != b and (a, b) not in ((i, j), (j, i)) and M[a-1, b-1] == 0]
    via = lambda a, b: next(x for x in range(1, 5) if M[a-1, x-1] and M[x-1, b-1])
    fb = lambda a, b: (f"Ингэж очиж болно: ${a} \\to {via(a, b)} \\to {b}$.", f"This trip is possible: ${a} \\to {via(a, b)} \\to {b}$.")
    rev = ("Чиглэлийг сольжээ. Эхлээд гарах, дараа нь очих суурингийг бичнэ.", "The direction is reversed. The town you leave comes first.")
    out = [x for x in range(1, 5) if M[i-1, x-1]]
    reach = [x for x in range(1, 5) if x != i and any(M[o-1, x-1] for o in out)]
    s = lambda L: "$, $".join(map(str, L))
    return P("Зурагт дөрвөн суурингийн хоорондох нэг чиглэлийн замуудыг үзүүлжээ. Нэг суурингаас нөгөө рүү шууд эсвэл яг нэг суурингаар дамжин очиж болно. Ингэж очиж чадахгүй цорын ганц хосыг (гарах суурин, очих суурин) гэж бичээрэй.", "The figure shows the one-way roads between four towns. You may travel from one town to another directly or through exactly one other town. Write the only pair (town you leave, town you want to reach) for which this is impossible.",
             pr(i, j), [(pr(j, i), "swapped", rev)] + [(pr(a, b), "reachable", fb(a, b)) for a, b in oth],
             (f"Диагоналиас бусад байранд $M + M^2$ матрицын ганц тэг нь ${i}$-р мөр, ${j}$-р баганад бий. ${i}$-ээс шууд ${s(out)}$ руу, дамжаад ${s(reach)}$ руу очно. ${j}$ эдгээрт алга.".replace(f"${i}$-ээс", W(i, "abl")).replace("$ руу, дамжаад", "$ дугаартай суурин руу, дамжаад").replace("$ руу очно", "$ дугаартай суурин руу очно"), f"Off the diagonal, the only zero of $M + M^2$ stands in row ${i}$, column ${j}$. From ${i}$ you reach town ${s(out)}$ directly and town ${s(reach)}$ with one stop. Town ${j}$ is not among them."),
             ("Суурин бүрээс нэг ба хоёр сумаар хүрэх газруудыг жагсаагаарай.", "For each town list the places you can reach with one arrow and with two."),
             [f"Eq(({c(M)}+{c(M)}**2)[{i-1},{j-1}], 0)", f"Eq({'*'.join(str(S[a, b]) for a in range(4) for b in range(4) if a != b and (a+1, b+1) != (i, j))}, {sp.prod([S[a, b] for a in range(4) for b in range(4) if a != b and (a+1, b+1) != (i, j)])})"],
             fig=net(SQ, [(x[0], x[1]) for x in e], height=180))


@F.kind("figure", 3, [((2, 1, 3, 4), (4, 1), (2, -1)), ((3, -1, 2, 5), (2, 3), (1, 2)), ((1, 4, -2, 3), (3, 2), (-1, 4))])
def _(w, p, q):
    """w: x to u, y to u, x to v (hidden), y to v."""
    a, b, k, d = w
    X, Y = MX([[a, b], [k, d]]), MX([p, q])
    T = Y*X
    N = {"x": (0, 3), "y": (0, 0), "u": (4.6, 3), "v": (4.6, 0), "p": (9.2, 3), "q": (9.2, 0)}
    ed = [("x", "u", a, .5), ("y", "v", d, .5), ("y", "u", b, .28), ("x", "v", "k", .28), ("u", "p", p[0], .5), ("v", "q", q[1], .5), ("v", "p", p[1], .28), ("u", "q", q[0], .28)]
    ed = [(s, t, str(v).replace("-", "−"), z) for s, t, v, z in ed]
    ex = lambda r: f"{lin(r[0], 'x')} {sgt(r[1], 'y')}"
    return P(f"Зурагт тоо сумаар дамжихдаа сум дээрх тоогоор үржигдэж, нэг цэгт орж ирсэн тоонууд нэмэгдэнэ. Нэг сум дээрх тоог $k$ гэжээ. $p = {ex(T[0, :])}$ бол $q = ax + by$ байх $(a,\\ b)$ хосыг олоорой.", f"In the figure a number that goes along an arrow is multiplied by the number on the arrow, and the numbers that arrive at one point are added. The number on one arrow is $k$. If $p = {ex(T[0, :])}$, find the pair $(a,\\ b)$ for which $q = ax + by$.",
             pr(T[1, 0], T[1, 1]), [(pr(T[0, 0], T[0, 1]), "other", ("Эдгээр нь $p$-ийн коэффициентүүд.", "Those are the coefficients of $p$.")), (pr(T[1, 1], T[1, 0]), "swapped"), (pr(q[0]*a, q[1]*d), "one-path", ("$x$-ээс $q$ хүртэл хоёр зам бий, $y$-ээс ч мөн адил.", "There are two paths from $x$ to $q$, and two from $y$.")), (pr(q[0]*a + q[1]*b, q[0]*k + q[1]*d), "check-all", ("$u$ ба $v$-ийн коэффициентүүдийг хольжээ.", "The coefficients of $u$ and $v$ were mixed up."))],
             (f"$x$-ээс $p$ хүртэл хоёр зам: ${par(a)} \\cdot {par(p[0])} + k \\cdot {par(p[1])} = {T[0, 0]}$, эндээс $k = {k}$. $q$-ийн коэффициентүүд: $a = {dots((a, k), q)} = {T[1, 0]}$, $b = {dots((b, d), q)} = {T[1, 1]}$.", f"Two paths lead from $x$ to $p$: ${par(a)} \\cdot {par(p[0])} + k \\cdot {par(p[1])} = {T[0, 0]}$, so $k = {k}$. The coefficients of $q$: $a = {dots((a, k), q)} = {T[1, 0]}$, $b = {dots((b, d), q)} = {T[1, 1]}$."),
             ("$x$-ээс $p$ хүрэх хоёр замын үржвэрүүдийг нэмж $k$-г олоорой.", "Add the products along the two paths from $x$ to $p$ to find $k$."),
             [f"Eq({c(Y)}*{c(X)}, {c(T)})"],
             fig=net(N, ed, height=160, r=.5, lab=.4, size=.3))


def pc(v):
    return f"{v}%"


@F.kind("figure", 2, [((300, 100), 20, 10), ((100, 200), 30, 20), ((200, 100), 40, 10)])
def _(s, a, b):
    M = MX([[Q(100-a, 100), Q(b, 100)], [Q(a, 100), Q(100-b, 100)]])
    s0 = MX(s); s1 = M*s0; s2 = M*s1
    assert all(v.q == 1 for v in [*s1, *s2])
    D = lambda v: (f"${v}$ дугуй", f"${v}$ bicycles")
    ex = s0[0]*Q(100-a, 100)**2
    wr = [(D(s1[0]), "one-day", ("Энэ бол нэг өдрийн дараах тоо.", "That is the number after one day.")), (D(s2[1]), "other", ("Энэ бол $B$ зогсоол дээрх тоо.", "That is the number at station $B$."))]
    if ex.q == 1:
        wr.append((D(ex), "no-inflow", ("$B$-ээс ирсэн дугуйг тооцоогүй байна.", "The bicycles that came from $B$ are left out.")))
    d2 = s0[0] + 2*(s1[0] - s0[0])
    wr.append((D(d2), "same-change", ("Хоёр дахь өдөр эхнийхтэй ижил тоогоор өөрчлөгдөхгүй. Хувийг шинэ тооноос авна.", "The second day does not change the number by the same amount. The percent is taken of the new number.")))
    wr.append((D(sum(s0)//2), "half", ("Дугуй тэнцүү хуваагдахгүй. Хоёр чиглэлийн хувь өөр.", "The bicycles are not shared equally. The two percentages differ.")))
    return P(f"Хоёр зогсоолын хооронд дугуй шилждэг. Өдөр бүр $A$ дахь дугуйн ${a}\\%$ нь $B$ руу, $B$ дахь дугуйн зурагт заасан хувь нь $A$ руу шилжиж, бусад нь байрандаа үлдэнэ. Эхлээд $A$-д ${s[0]}$, $B$-д ${s[1]}$ дугуй байв. Хоёр өдрийн дараа $A$-д хэдэн дугуй байх вэ?", f"Bicycles move between two stations. Every day ${a}\\%$ of the bicycles at $A$ go to $B$, the percentage in the figure goes from $B$ to $A$, and the rest stay where they are. At first there are ${s[0]}$ at $A$ and ${s[1]}$ at $B$. How many are at $A$ after two days?",
             D(s2[0]), wr,
             (f"$1$ өдрийн дараа $A$-д ${rat(M[0, 0])} \\cdot {s0[0]} + {rat(M[0, 1])} \\cdot {s0[1]} = {s1[0]}$, $B$-д ${s1[1]}$. $2$ өдрийн дараа $A$-д ${rat(M[0, 0])} \\cdot {s1[0]} + {rat(M[0, 1])} \\cdot {s1[1]} = {s2[0]}$.", f"After $1$ day $A$ has ${rat(M[0, 0])} \\cdot {s0[0]} + {rat(M[0, 1])} \\cdot {s0[1]} = {s1[0]}$ and $B$ has ${s1[1]}$. After $2$ days $A$ has ${rat(M[0, 0])} \\cdot {s1[0]} + {rat(M[0, 1])} \\cdot {s1[1]} = {s2[0]}$."),
             ("Нэг өдрийн дараах хоёр тоог олоод ижил үйлдлийг давтаарай.", "Find both numbers after one day, then do the same step again."),
             [f"Eq({c(M)}**2*{c(s0)}, {c(s2)})"],
             fig=net({"A": (0, 0), "B": (5, 0)}, [("A", "B", pc(a)), ("B", "A", pc(b))], height=110, r=.55, lab=.45))


@F.kind("figure", 3, [((50, 20, 25), 110), ((10, 30, 15), 120), ((20, 50, 40), 190)])
def _(f, tot):
    w = [Q(100, v) for v in f]
    x = [v*tot/sum(w) for v in w]
    assert all(v.q == 1 and (v*g/100).q == 1 for v, g in zip(x, f))
    flow = x[0]*f[0]/100
    u = sp.ilcm(*[v.q for v in w])
    w, flow = [v*u for v in w], flow/u
    us = "s" if u == 1 else f"{u}s"
    M = MX([[Q(100-f[0], 100), 0, Q(f[2], 100)], [Q(f[0], 100), Q(100-f[1], 100), 0], [0, Q(f[1], 100), Q(100-f[2], 100)]])
    assert M*MX(x) == MX(x)
    t = Q(tot, 3)
    pw = [Q(v*tot, sum(f)) for v in f]
    wr = [(pr(*x[::-1]), "swapped", ("Дараалал буруу. Хариуг $A$, $B$, $C$ дарааллаар бичнэ.", "The order is wrong. The answer goes $A$, $B$, $C$."))]
    rot = [x[1], x[2], x[0]]
    bad = ("Энэ тоонуудаар зогсоол бүрээс гарах, орох дугуй тэнцүү биш.", "With these numbers the bicycles that leave a station and those that arrive are not equal.")
    wr += [(pr(*rot), "balance", bad), (pr(x[2], x[0], x[1]), "balance", bad), (pr(x[1], x[0], x[2]), "balance", bad)]
    return P(f"Гурван зогсоолд нийт ${tot}$ дугуй бий. Өдөр бүр зогсоол бүрийн дугуйн зурагт заасан хувь нь сумны дагуу шилжиж, бусад нь үлдэнэ. Зогсоол бүр дээрх тоо өдрөөс өдөрт өөрчлөгдөхгүй. $A$, $B$, $C$ зогсоол дээр хэдэн дугуй байгааг $(x_A,\\ x_B,\\ x_C)$ хэлбэрээр бичээрэй.", f"There are ${tot}$ bicycles at three stations. Every day the percentage in the figure moves from each station along the arrow, and the rest stay. The number at each station does not change from day to day. Write the numbers of bicycles at $A$, $B$ and $C$ as $(x_A,\\ x_B,\\ x_C)$.",
             pr(*x), wr,
             (f"Гарах, орох тоо тэнцүү: ${rat(Q(f[0], 100))}x_A = {rat(Q(f[1], 100))}x_B = {rat(Q(f[2], 100))}x_C$. Энэ тоог ${us}$ гэвэл $x_A = {rat(w[0])}s$, $x_B = {rat(w[1])}s$, $x_C = {rat(w[2])}s$, нийлбэр нь ${rat(sum(w))}s = {tot}$, $s = {rat(flow)}$.", f"What leaves equals what arrives: ${rat(Q(f[0], 100))}x_A = {rat(Q(f[1], 100))}x_B = {rat(Q(f[2], 100))}x_C$. Call this number ${us}$. Then $x_A = {rat(w[0])}s$, $x_B = {rat(w[1])}s$, $x_C = {rat(w[2])}s$, their sum is ${rat(sum(w))}s = {tot}$ and $s = {rat(flow)}$."),
             ("Нэг өдөр $B$ рүү орж ирсэн, $B$-ээс гарсан дугуйн тоог харьцуулаарай.", "Compare the bicycles that arrive at $B$ in a day with those that leave it."),
             [f"Eq({c(M)}*{c(MX(x))}, {c(MX(x))})", f"Eq({sum(x)}, {tot})"],
             fig=net({"A": (0, 0), "B": (2.6, 3.1), "C": (5.2, 0)}, [("A", "B", pc(f[0])), ("B", "C", pc(f[1])), ("C", "A", pc(f[2]))], height=170, r=.5, lab=.62))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Нэгж матриц ба зэрэг", "The identity and powers"),
         ("$A^2$-г мөр баганаар нь зөв бодоод хараарай: диагональ уу, $A$-г үржүүлсэн үү, эсвэл тэг үү?", "Work out $A^2$ properly and look at it: is it diagonal, a multiple of $A$, or zero?"),
         ("Матрицын зэргийн зүй тогтлыг олж, их зэргийг богино аргаар бодох.", "Find the pattern in the powers of a matrix and use it for high powers."),
         ("$~A = A~ = A$, $A^mA^n = A^{m+n}$. Энд $~$ нь нэгж матриц.", "$~A = A~ = A$ and $A^mA^n = A^{m+n}$. Here $~$ is the identity matrix."))
G.method = tuple(v.replace("~", "\\text{%s}" % "EI"[k]) for k, v in enumerate(G.method))


@G.kind("reverse", 2, [("1", 20), ("odd", 12), ("two", 8)])
def _(k, N):
    f = {"1": lambda i: i, "odd": lambda i: 2*i - 1, "two": lambda i: 2**i}[k]
    s = sum(f(i) for i in range(1, N+1))
    sh = lambda v: mat((1, v), (0, 1))
    last = {"1": "n", "odd": "2n - 1", "two": "2^n"}[k]
    fm = {"1": "\\frac{n(n + 1)}{2}", "odd": "n^2", "two": "2^{n+1} - 2"}[k]
    wr = {"1": [N+1, N-1, 2*N+1, N//2], "odd": [2*N-1, N+1, N-1, 2*N], "two": [N+1, 2**N, N-1, 2*N]}[k]
    prod = f"{sh(f(1))}{sh(f(2))}{sh(f(3))}$ $\\cdots {sh(last)}"
    def fb(v):
        if k != "1" and v == f(N):
            return (f"Энэ бол сүүлчийн матрицын буланд байгаа тоо. $n$-ийг өөрийг нь асуусан.", f"That is the number in the corner of the last matrix. The question asks for $n$ itself.")
        return (f"$n = {v}$ үед буланд ${sum(f(i) for i in range(1, v+1))}$ гарна.", f"With $n = {v}$ the corner would be ${big(sum(f(i) for i in range(1, v+1)))}$.")
    return P(f"$n$ матрицын үржвэр ${prod} = {sh(s)}$ бол $n$-ийг олоорой.", f"The product of $n$ matrices is ${prod} = {sh(s)}$. Find $n$.",
             n(N), [(n(v), "count", tuple(z.replace(f"${sum(f(i) for i in range(1, v+1))}$", f"${big(sum(f(i) for i in range(1, v+1)))}$") for z in fb(v))) for v in wr],
             (f"${sh('a')}{sh('b')} = {sh('a + b')}$ тул булангийн тоонууд нэмэгдэнэ: ${f(1)} + {f(2)} + {f(3)} + \\cdots + {last if k != "odd" else "(2n - 1)"} = {fm} = {s}$, эндээс $n = {N}$.", f"${sh('a')}{sh('b')} = {sh('a + b')}$, so the numbers in the corner are added: ${f(1)} + {f(2)} + {f(3)} + \\cdots + {last if k != "odd" else "(2n - 1)"} = {fm} = {s}$, so $n = {N}$."),
             ("Эхний хоёр матрицыг үржүүлж, баруун дээд буланг хараарай.", "Multiply the first two matrices and look at the top right corner."),
             [f"Eq(Sum({ {'1': 'i', 'odd': '2*i-1', 'two': '2**i'}[k] }, (i, 1, {N})).doit(), {s})"])


@G.kind("figure", 2, [((-1, 1, -1, 0), 3), ((1, -2, 1, -1), 4), ((0, 1, -1, 1), 6)])
def _(X, N):
    X = MX(2, 2, X)
    assert X**N == E2 and all(X**i != E2 for i in range(1, N))
    def fb(v):
        Z = X**v
        if Z == E2:
            return (f"$A^{{{v}}}$ нэгж матриц мөн ч үүнээс бага зэрэг бий.", f"$A^{{{v}}}$ is the identity matrix, but a smaller power is too.")
        return (f"$A^{v} = {m(Z)}$ нь нэгж матриц биш.", f"$A^{v} = {m(Z)}$ is not the identity matrix.")
    pw = "$, $".join(f"A^{i} = {m(X**i)}" for i in range(2, N if N < 5 else 4))
    end = {3: (f"$A^3 = A^2A = {m(E2)}$.", f"$A^3 = A^2A = {m(E2)}$."), 4: (f"$A^4 = (A^2)^2 = {m(E2)}$.", f"$A^4 = (A^2)^2 = {m(E2)}$."), 6: (f"$A^6 = (A^3)^2 = {m(E2)}$, харин $A^4 = -A$, $A^5 = -A^2$ нэгж матриц биш.", f"$A^6 = (A^3)^2 = {m(E2)}$, while $A^4 = -A$ and $A^5 = -A^2$ are not the identity.")}[N]
    p, q = tuple(map(int, X[:, 0])), tuple(map(int, X[:, 1]))
    return P("Зурагт $A$ матрицын $1$-р баганыг улбар шар $\\overrightarrow{OP}$, $2$-р баганыг цэнхэр $\\overrightarrow{OQ}$ вектороор үзүүлжээ. $A^n$ нэгж матриц болох хамгийн бага натурал $n$ тоог олоорой.", "In the figure column $1$ of the matrix $A$ is drawn as the orange vector $\\overrightarrow{OP}$ and column $2$ as the blue vector $\\overrightarrow{OQ}$. Find the smallest positive integer $n$ for which $A^n$ is the identity matrix.",
             n(N), [(n(v), "power", fb(v)) for v in (2, 2*N, 4 if N != 4 else 3, 3, 5) if v != N],
             (f"Зургаас $A = {m(X)}$. ${pw}$. {end[0]}", f"From the figure $A = {m(X)}$. ${pw}$. {end[1]}"),
             ("$A$-г баганаар нь бичээд $A^2$, $A^3$-ийг дараалан бодоорой.", "Write $A$ column by column and work out $A^2$, $A^3$ in turn."),
             [f"Eq({c(X)}**{N}, {c(E2)})"] + [f"Ne({c(X)}**{i}, {c(E2)})" for i in range(1, N)],
             fig=basis([[int(v) for v in r] for r in X.tolist()], (-3, 3), (-3, 3), points=[(0, 0, "O"), (*p, "P"), (*q, "Q")]))


@G.kind("multi-step", 3, [((2, -1, 4, -2), 10), ((3, 9, -1, -3), 7), ((-2, 1, -4, 2), 100)])
def _(X, N):
    X = MX(2, 2, X)
    assert X*X == O2
    Y, r = X + E2, N*X + E2
    assert Y**N == r
    return P(f"$A = {m(X)}$ ба $B = {m(Y)}$ матрицын хувьд $B = ~ + A$. $B^{{{N}}}$ матрицыг олоорой. $~$ нь нэгж матриц.", f"For $A = {m(X)}$ and $B = {m(Y)}$ we have $B = ~ + A$, where $~$ is the identity matrix. Find the matrix $B^{{{N}}}$.",
             K(r), [(K(N*X), "identity-lost", ("Нэгж матрицыг нэмэхээ мартжээ.", "The identity matrix was not added.")), (K(N*Y), "scaled", (f"Энэ бол ${N}B$, харин $B^{{{N}}}$ биш.", f"That is ${N}B$, not $B^{{{N}}}$.")), (K(E2), "all-gone", ("$A^2$ тэг боловч $A$ өөрөө тэг биш.", "$A^2$ is zero, but $A$ itself is not.")), (K((N-1)*X + E2), "count", (f"Энэ бол $B^{{{N-1}}}$.", f"That is $B^{{{N-1}}}$."))],
             (f"$A^2 = {m(O2)}$. Иймд $B^2 = ~ + 2A + A^2 = ~ + 2A$, $B^3 = (~ + 2A)(~ + A) = ~ + 3A$ гэх мэт. $B^{{{N}}} = ~ + {N}A = {m(r)}$.", f"$A^2 = {m(O2)}$. So $B^2 = ~ + 2A + A^2 = ~ + 2A$, $B^3 = (~ + 2A)(~ + A) = ~ + 3A$ and so on. $B^{{{N}}} = ~ + {N}A = {m(r)}$."),
             ("$A^2$-г бодоод, дараа нь $(~ + A)^2$-ийн хаалтыг нээгээрэй.", "Work out $A^2$, then open $(~ + A)^2$."),
             [f"Eq({c(X)}**2, {c(O2)})", f"Eq({c(Y)}**{N}, {c(r)})"])


@G.kind("reverse", 2, [((1, 2, 2, 4), 5), ((2, -1, -2, 1), 6), ((1, 3, -1, -3), 7)])
def _(X, N):
    X = MX(2, 2, X)
    t = X.trace()
    assert X*X == t*X
    r = X**N
    f = t**(N-1)
    def fb(v):
        return (f"$A^{{{v}}} = {par(t)}^{{{v-1}}}A$, энэ нь өгөгдсөн матриц биш.", f"$A^{{{v}}} = {par(t)}^{{{v-1}}}A$, which is not the given matrix.")
    return P(f"$A = {m(X)}$ матрицын хувьд $A^n = {m(r)}$ бол $n$-ийг олоорой.", f"For $A = {m(X)}$ we have $A^n = {m(r)}$. Find $n$.",
             n(N), [(n(N-1), "one-less", fb(N-1)), (n(N+1), "one-more", fb(N+1)), (n(N+2), "count", fb(N+2))],
             (f"$A^2 = {m(X*X)} = {t}A$. Нэг удаа үржүүлэх бүрд ${t}$ тоогоор үржигдэнэ: $A^n = {par(t)}^{{n-1}}A$. $A^n$ нь $A$-г ${f}$ дахин авсантай тэнцүү, ${f} = {par(t)}^{N-1}$ тул $n - 1 = {N-1}$, $n = {N}$.", f"$A^2 = {m(X*X)} = {t}A$. Every further multiplication brings the factor ${t}$: $A^n = {par(t)}^{{n-1}}A$. The given matrix is ${f}$ times $A$, and ${f} = {par(t)}^{N-1}$, so $n - 1 = {N-1}$ and $n = {N}$."),
             ("$A^2$-г $A$-тай харьцуулаарай.", "Compare $A^2$ with $A$."),
             [f"Eq({c(X)}**{N}, {c(r)})", f"Eq({c(X)}**2, {t}*{c(X)})"])


@G.kind("reverse", 2, [((2, 3, 1, 4),), ((1, -2, 3, 0),), ((3, -1, 2, -1),)])
def _(X):
    X = MX(2, 2, X)
    p, q = X.trace(), -X.det()
    X2 = X*X
    assert X2 == p*X + q*E2 and p != q
    return P(f"$A = {m(X)}$ матрицын хувьд $A^2 = pA + q~$ тэнцэтгэл биелнэ, $~$ нь нэгж матриц. $(p,\\ q)$ хосыг олоорой.", f"The matrix $A = {m(X)}$ satisfies $A^2 = pA + q~$, where $~$ is the identity matrix. Find the pair $(p,\\ q)$.",
             pr(p, q), [(pr(p, -q), "check-all"), (pr(q, p), "swapped"), (pr(p, X2[0]), "check-all"), (pr(-p, q), "check-all")],
             (f"$A^2 = {m(X2)}$. Диагоналийн гадна $q~$ нөлөөлөхгүй: ${lin(X[1], 'p')} = {X2[1]}$, $p = {p}$. Диагональ дээр: ${X[0]} \\cdot {par(p)} + q = {X2[0]}$, $q = {q}$. Нөгөө хоёр элемент ч таарна.", f"$A^2 = {m(X2)}$. Off the diagonal $q~$ has no effect: ${lin(X[1], 'p')} = {X2[1]}$, so $p = {p}$. On the diagonal ${X[0]} \\cdot {par(p)} + q = {X2[0]}$, so $q = {q}$. The other two entries fit as well."),
             ("Диагоналийн гаднах элементээс $p$ шууд гарна.", "An entry off the diagonal gives $p$ at once."),
             [f"Eq({c(X)}**2, {p}*{c(X)} + ({q})*{c(E2)})"])


@G.kind("find-the-mistake", 3, [("u", 2, 3), ("l", -1, 7), ("u", 4, -6)])
def _(k, a, d):
    b = a + d
    mk = lambda v: ((a, v), (0, d)) if k == "u" else ((a, 0), (v, d))
    X = MX(mk(b))
    assert X*X == ew(X, X) and b != 0
    sq = lambda v: f"Квадратад энэ байранд ${v} \\cdot ({par(a)} {sg2(d)}) = {v*(a+d)}$ гарах ч Тэмүүлэнд ${v*v}$ гарна.".replace(f"${v} \\", f"${par(v)} \\")
    sqe = lambda v: f"The square has ${par(v)} \\cdot ({par(a)} {sg2(d)}) = {v*(a+d)}$ in this place, but Temuulen gets ${v*v}$."
    cand = [d - a, a*d, -b, 2*b]
    return P(f"Тэмүүлэн $A = {mat(*mk('b'))}$ матрицын элемент бүрийг квадрат зэрэгт дэвшүүлж $A^2$-г «олжээ». Арга нь буруу боловч хариу нь зөв гарсан, мөн $b \\ne 0$. $b$-г олоорой.", f"Temuulen “finds” $A^2$ for $A = {mat(*mk('b'))}$ by squaring every entry. The method is wrong, but the answer is right, and $b \\ne 0$. Find $b$.",
             n(b), [(n(v), "check", (sq(v), sqe(v))) for v in cand],
             (f"Жинхэнэ $A^2$-д энэ байранд ${lin(a, 'b')} {sgt(d, 'b')} = {lin(b, 'b')}$ байна, Тэмүүлэнд $b^2$. $b^2 = {lin(b, 'b')}$ ба $b \\ne 0$ тул $b = {b}$. Бусад элемент дээр хоёр арга үргэлж давхцана.", f"The true $A^2$ has ${lin(a, 'b')} {sgt(d, 'b')} = {lin(b, 'b')}$ in this place, Temuulen has $b^2$. As $b^2 = {lin(b, 'b')}$ and $b \\ne 0$, $b = {b}$. In the other places the two ways always agree."),
             ("$A^2$-г мөр баганаар нь бодож, $b$-тэй элементийг харьцуулаарай.", "Work out $A^2$ with rows and columns and compare the entry with $b$."),
             [f"Eq({c(X)}**2, {c(ew(X, X))})", f"Eq({b}*({a}+({d})), ({b})**2)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Үр дүнгээс буцаж бодох", "Working back from the result"),
         ("Эхлээд матрицын шинж чанарыг олоорой: юу юуг юу болгож байна вэ, юу давтагдаж байна вэ?", "Find the property first: what is sent where, and what repeats?"),
         ("Матрицыг түүний үйлчлэл, зэрэг, мөрийн нийлбэрээс сэргээж олох.", "Recover a matrix or its power from what it does, from a square or from row sums."),
         ("$A$-ийн $1$-р багана нь $A\\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix}$, $2$-р багана нь $A\\begin{pmatrix} 0 \\\\ 1 \\end{pmatrix}$.", "Column $1$ of $A$ is $A\\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix}$ and column $2$ is $A\\begin{pmatrix} 0 \\\\ 1 \\end{pmatrix}$."))


@H.kind("modelling", 2, [(3, -2), (1, 2), (2, -3)])
def _(p, q):
    X = MX([[p, q], [1, 0]])
    r = X*X
    t = lambda i: "x_n" if i == 0 else f"x_{{n{'+' if i > 0 else '-'}{abs(i)}}}"
    ex = f"{lin(p, t(0))} {sgt(q, t(-1))}"
    return P(f"Дарааллын гишүүн бүр ${t(1)} = {ex}$ дүрмээр гарна. Эхний хоёр гишүүн ба $n$ ямар ч байсан ${col(t(2), t(1))} = B{col(t(0), t(-1))}$ байх $B$ матрицыг олоорой.", f"Each term of a sequence comes from the rule ${t(1)} = {ex}$. Find the matrix $B$ for which ${col(t(2), t(1))} = B{col(t(0), t(-1))}$ for every $n$, whatever the first two terms are.",
             K(r), [(K(X), "one-step", ("Энэ матриц дарааллыг нэг алхам урагшлуулна. $B$ хоёр алхам урагшлуулна.", "This matrix moves the sequence one step on. $B$ moves it two steps.")), (K(ew(X, X)), "entrywise"), (K(2*X), "doubled", ("Хоёр алхам гэдэг нь хоёр дахин авах биш, хоёр удаа үржүүлэх.", "Two steps mean multiplying twice, not doubling.")), (K(MX([list(r[1, :]), list(r[0, :])])), "rows", ("Мөрүүдийн байр солигджээ.", "The rows have changed places."))],
             (f"${t(1)} = {ex}$. Нэг алхам урагшлуулбал ${t(2)} = {lin(p, t(1))} {sgt(q, t(0))} = {lin(r[0], t(0))} {sgt(r[1], t(-1))}$. Иймд $B = {m(r)}$. Энэ нь нэг алхмын ${m(X)}$ матрицын квадрат.", f"${t(1)} = {ex}$. One step further, ${t(2)} = {lin(p, t(1))} {sgt(q, t(0))} = {lin(r[0], t(0))} {sgt(r[1], t(-1))}$. So $B = {m(r)}$, which is the square of the one-step matrix ${m(X)}$."),
             ("$x_{n+2}$-ыг $x_n$, $x_{n-1}$-ээр илэрхийлээрэй.", "Write $x_{n+2}$ with $x_n$ and $x_{n-1}$."),
             [f"Eq({c(X)}**2, {c(r)})", f"Eq(expand(({p})*(({p})*Symbol('a')+({q})*Symbol('b'))+({q})*Symbol('a')), ({r[0]})*Symbol('a')+({r[1]})*Symbol('b'))"])


@H.kind("figure", 3, [((2, 1), (-1, 1)), ((1, -1), (2, 3)), ((-1, 2), (2, -1))])
def _(p, s):
    X = MX([p, s]).T
    q = tuple(map(int, X*MX(p)))
    assert p[1] != 0 and max(map(abs, q)) <= 6
    assert X*MX([1, 0]) == MX(p)
    return P(f"$A$ матриц $K(1,\\ 0)$ цэгийг $P$ цэгт, $P$ цэгийг $Q$ цэгт буулгана. Зургийг ашиглан $A$ матрицыг олоорой.", f"The matrix $A$ sends the point $K(1,\\ 0)$ to $P$ and the point $P$ to $Q$. Use the figure to find the matrix $A$.",
             K(X), [(K(MX([p, q]).T), "images-only", (f"$2$-р багана нь $Q$ биш, $(0,\\ 1)$ цэгийн буух газар.", f"Column $2$ is not $Q$ but the place where $(0,\\ 1)$ goes.")), (K(X.T), "transposed", ("$P$-ийн координатыг баганаар биш, мөрөөр бичжээ.", "The coordinates of $P$ were written in a row, not in a column.")), (K(MX([p, [q[i] - p[i] for i in range(2)]]).T), "difference", ("$Q$-г $1$-р багана ба $2$-р баганаар илэрхийлэхдээ $P$-ийн координатуудыг коэффициент болгоно.", "To build $Q$ from column $1$ and column $2$, use the coordinates of $P$ as the coefficients.")), (K(MX([s, p]).T), "columns", ("Багануудын байр солигджээ.", "The columns have changed places."))],
             (f"$1$-р багана нь $P{vc(*p)}$. $2$-р баганыг ${col('u', 'v')}$ гэвэл $A{m(MX(p))} = {lin2(p[0], p[1], m(MX(p)), col('u', 'v'))} = {m(MX(q))}$. Эндээс $u = {s[0]}$, $v = {s[1]}$, $A = {m(X)}$.", f"Column $1$ is $P{vc(*p)}$. Call column $2$ ${col('u', 'v')}$. Then $A{m(MX(p))} = {lin2(p[0], p[1], m(MX(p)), col('u', 'v'))} = {m(MX(q))}$, so $u = {s[0]}$, $v = {s[1]}$ and $A = {m(X)}$."),
             ("Эхлээд $1$-р баганыг зургаас уншаарай. Дараа нь $P$-г $A$-аар үржүүлснийг $Q$-тэй тэнцүүлээрэй.", "Read column $1$ from the figure first. Then set $A$ times $P$ equal to $Q$."),
             [f"Eq({c(X)}*{c(MX([1, 0]))}, {c(MX(p))})", f"Eq({c(X)}*{c(MX(p))}, {c(MX(q))})"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), (1, 0)), ((0, 0), p), ((0, 0), q)], points=[(0, 0, "O"), (1, 0, "K"), (*p, "P"), (*q, "Q")]))


@H.kind("multi-step", 3, [((3, -5, 2, -3), 4, 2026), ((1, -3, 1, -2), 3, 100), ((2, -3, 1, -1), 6, 50)])
def _(X, per, N):
    X = MX(2, 2, X)
    assert X**per == E2 and all(X**i != E2 for i in range(1, per))
    tot = sum((X**i for i in range(per)), O2)
    assert tot == O2
    left = (N + 1) % per
    r = sum((X**i for i in range(left)), O2)
    full = O2
    for i in range(N + 1):
        full += X**i
    assert full == r
    tl = " + ".join(["~", "A", "A^2", "A^3"][:left])
    why = {4: ("$A^2 = -~$ тул дараалсан дөрвөн гишүүн $~ + A - ~ - A$ тэг болно.", "$A^2 = -~$, so four terms in a row, $~ + A - ~ - A$, add up to zero."),
           3: (f"$A^2 = {m(X**2)}$ тул $~ + A + A^2$ тэг болно, мөн $A^3 = ~$.", f"$A^2 = {m(X**2)}$, so $~ + A + A^2$ is zero, and $A^3 = ~$."),
           6: ("$A^3 = -~$ тул дараалсан зургаан гишүүн $~ + A + A^2 - ~ - A - A^2$ тэг болно.", "$A^3 = -~$, so six terms in a row, $~ + A + A^2 - ~ - A - A^2$, add up to zero.")}[per]
    oth = [(sum((X**i for i in range(j)), O2)) for j in range(per) if j != left]
    fb = ("Сүүлд хоцрох гишүүдийн тоо буруу байна. Нийлбэрийг нэгж матрицаас эхэлж тоолоорой.", "The number of terms left over is wrong. The sum begins with the identity matrix: count that term too.")
    return P(f"$A = {m(X)}$ ба $~$ нь нэгж матриц. $~ + A + A^2 + \\cdots + A^{{{N}}}$ нийлбэрийг нэг матриц болгон бичээрэй.", f"Let $A = {m(X)}$ and let $~$ be the identity matrix. Write the sum $~ + A + A^2 + \\cdots + A^{{{N}}}$ as one matrix.",
             K(r), [(K(z), "count", fb) for z in oth] + [(K(X**(N % per)), "last-only", ("Энэ бол зөвхөн сүүлчийн гишүүн.", "That is only the last term.")), (K(-r), "sign", ("Тэмдгийг шалгаарай.", "Check the signs.")), (K(2*r), "doubled", ("Хоцорсон гишүүдийг хоёр удаа тоолжээ.", "The terms left over were counted twice."))],
             (f"{why[0]} Нийт ${N + 1}$ гишүүн бий, ${N + 1} = {per} \\cdot {(N + 1)//per} + {left}$. Тиймээс ${tl} = {m(r)}$ үлдэнэ.", f"{why[1]} There are ${N + 1}$ terms, and ${N + 1} = {per} \\cdot {(N + 1)//per} + {left}$. So ${tl} = {m(r)}$ is left."),
             ("$A^2$, $A^3$-ийг бодоод, хэдэн гишүүний нийлбэр тэг болохыг олоорой.", "Work out $A^2$ and $A^3$ and see how many terms in a row add up to zero."),
             [f"Eq({c(X)}**{per}, {c(E2)})", f"Eq({'+'.join(f'{c(X)}**{i}' for i in range(per))}, {c(O2)})", f"Eq({'+'.join(f'{c(X)}**{i}' for i in range(left))}, {c(r)})"])


@H.kind("reverse", 3, [(3, 2, 5), (4, 3, 3), (3, -2, 4)])
def _(k, s, N):
    r = k*s**N
    X = MX(k, k, lambda i, j: s - 0 if i == j else 0) + MX(k, k, lambda i, j: (1 if (j - i) % k == 1 else -1 if (j - i) % k == 2 else 0)*(i + 1))
    assert all(sum(X[i, :]) == s for i in range(k)) and sum(X**N) == r
    one = m(MX([1]*k)) if k == 3 else None
    sq = f"{k} \\times {k}"
    return P(f"${sq}$ хэмжээстэй $A$ матрицын мөр бүрийн элементүүдийн нийлбэр ${s}$. $A^{N}$ матрицын бүх элементийн нийлбэрийг олоорой.", f"In a ${sq}$ matrix $A$ the entries of every row add up to ${s}$. Find the sum of all the entries of $A^{N}$.",
             n(r), [(n(s**N), "one-row", (f"Энэ бол $A^{N}$-ийн нэг мөрийн нийлбэр. Мөр ${k}$ бий.", f"That is the sum of one row of $A^{N}$. There are ${k}$ rows.")), (n((k*s)**N), "sum-power", (f"$A$-ийн бүх элементийн нийлбэрийг зэрэгт дэвшүүлжээ. Мөрийн нийлбэрийг дэвшүүлнэ.", f"The sum of all the entries of $A$ was raised to the power. Raise the sum of a row instead.")), (n(k*s*N), "added", (f"Зэрэг бүрд нийлбэр ${par(s)}$-аар үржигдэнэ, нэмэгдэхгүй.".replace(f"${par(s)}$-аар үржигдэнэ", f"мөрийн нийлбэрээр үржигдэнэ"), f"With each power the sum is multiplied by the row sum, not increased by it.")), (n(k*s**(N-1)), "one-less", (f"Энэ бол $A^{N-1}$-ийн бүх элементийн нийлбэр.", f"That is the sum of all the entries of $A^{N-1}$."))],
             (f"Бүх элемент нь $1$ байх $v$ баганын хувьд $Av = {'-' if s == -1 else ''}{s}v$, учир нь мөр бүрийн нийлбэр ${s}$. Тэгвэл $A^{N}v = {par(s)}^{N}v = {s**N}v$, өөрөөр хэлбэл $A^{N}$-ийн мөр бүрийн нийлбэр ${s**N}$. Нийт ${k} \\cdot {par(s**N)} = {r}$.", f"For the column $v$ whose entries are all $1$, $Av = {s}v$, because every row adds up to ${s}$. Then $A^{N}v = {par(s)}^{N}v = {s**N}v$, so every row of $A^{N}$ adds up to ${s**N}$. In all ${k} \\cdot {par(s**N)} = {r}$."),
             ("$A$-г бүх элемент нь $1$ байх баганаар үржүүлбэл юу гарах вэ?", "What do you get when $A$ is multiplied by the column of ones?"),
             [f"Eq({k}*({s})**{N}, {r})", f"Eq(sum({c(X)}**{N}), {r})"])


@H.kind("reverse", 2, [(5, 3, "a > b > 0"), (3, -2, "a > 0,\\ a + b > 0"), (3, 4, "0 < a < b")])
def _(a, b, cond):
    X = MX([[a, b], [b, a]])
    r = X*X
    A_, B_ = sp.symbols("a b", integer=True)
    ok = [(x, y) for x in range(-30, 31) for y in range(-30, 31) if x*x + y*y == r[0] and 2*x*y == r[1]]
    test = {"a > b > 0": lambda x, y: x > y > 0, "a > 0,\\ a + b > 0": lambda x, y: x > 0 and x + y > 0, "0 < a < b": lambda x, y: 0 < x < y}[cond]
    assert [z for z in ok if test(*z)] == [(a, b)]
    p, q = r[0] + r[1], r[0] - r[1]
    d = a - b
    return P(f"$A = {mat(('a', 'b'), ('b', 'a'))}$, ${cond}$ ба $A^2 = {m(r)}$. $(a,\\ b)$ хосыг олоорой.", f"$A = {mat(('a', 'b'), ('b', 'a'))}$, where ${cond}$, and $A^2 = {m(r)}$. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(b, a), "condition", ("$A^2$ таарах ч өгөгдсөн тэнцэтгэл биш биелэхгүй.", "$A^2$ is right, but the given inequality is not satisfied.")), (pr(-a, -b), "condition", ("$A^2$ таарах ч өгөгдсөн тэнцэтгэл биш биелэхгүй.", "$A^2$ is right, but the given inequality is not satisfied.")), (pr(r[0]//2, r[1]//2) if r[0] % 2 == 0 else pr(a, -b), "check-all"), (pr(a + b, abs(d)), "sum-difference", ("Эдгээр нь $a + b$ ба $a - b$-ийн абсолют утга. $a$, $b$-г олох үлдсэн.", "Those are $a + b$ and the absolute value of $a - b$. You still have to find $a$ and $b$."))],
             (f"$A^2 = {mat(('a^2 + b^2', '2ab'), ('2ab', 'a^2 + b^2'))}$ тул $a^2 + b^2 = {r[0]}$, $2ab = {r[1]}$. Нэмж, хасвал $(a + b)^2 = {p}$, $(a - b)^2 = {q}$. Нөхцөлөөс $a + b = {a+b}$, $a - b = {d}$, иймд $a = {a}$, $b = {b}$.", f"$A^2 = {mat(('a^2 + b^2', '2ab'), ('2ab', 'a^2 + b^2'))}$, so $a^2 + b^2 = {r[0]}$ and $2ab = {r[1]}$. Adding and subtracting, $(a + b)^2 = {p}$ and $(a - b)^2 = {q}$. The condition gives $a + b = {a+b}$ and $a - b = {d}$, so $a = {a}$, $b = {b}$."),
             ("$A^2$-ийн хоёр өөр элементийг нэмж, хасаж үзээрэй.", "Add and subtract the two different entries of $A^2$."),
             [f"Eq({c(X)}**2, {c(r)})"])


@H.kind("figure", 3, [((1, -1, 1, 1), (1, 0), 10), ((1, 1, -1, 1), (0, 1), 9), ((-1, -1, 1, -1), (1, 0), 11)])
def _(X, s, N):
    X = MX(2, 2, X)
    ps = [tuple(map(int, X**i*MX(s))) for i in range(5)]
    assert ps[4] == tuple(-4*v for v in s) and X**4 == -4*E2
    r = tuple(X**N*MX(s))
    k, j = divmod(N, 4)
    f = (-4)**k
    assert r == tuple(f*v for v in ps[j])
    lab = [(*p, "P" + "₀₁₂₃₄"[i]) for i, p in enumerate(ps)]
    prev, nxt = tuple(X**(N-1)*MX(s)), tuple(X**(N+1)*MX(s))
    return P(f"$P_0, P_1, P_2, \\ldots$ цэг бүр өмнөх цэгийг нэг ижил $A$ матрицаар үржүүлж гарна: $P_{{n+1}} = AP_n$. Эхний таван цэг зурагт байна. $P_{{{N}}}$ цэгийн координатыг олоорой.", f"Each of the points $P_0, P_1, P_2, \\ldots$ comes from the one before by multiplying with the same matrix $A$: $P_{{n+1}} = AP_n$. The figure shows the first five points. Find the coordinates of $P_{{{N}}}$.",
             pr(*r), [(pr(-r[0], -r[1]), "sign", (f"Тэмдгийг шалгаарай: $(-4)^{k} = {f}$.", f"Check the sign: $(-4)^{k} = {f}$.")), (pr(*prev), "one-off", (f"Энэ бол $P_{{{N-1}}}$.", f"That is $P_{{{N-1}}}$.")), (pr(*nxt), "one-off", (f"Энэ бол $P_{{{N+1}}}$.", f"That is $P_{{{N+1}}}$.")), (pr(*[-4*k*v for v in ps[j]]), "added", ("$-4$-үүд нэмэгдэхгүй, үржигдэнэ.", "The factors $-4$ are multiplied, not added."))],
             (f"Зургаас $P_4 = -4P_0$. Хоёр талыг $A$-аар дахин дахин үржүүлбэл $P_{{n+4}} = -4P_n$ гарна. ${N} = 4 \\cdot {k} + {j}$ тул $P_{{{N}}} = (-4)^{k}P_{j} = {f} \\cdot {vc(*ps[j])} = {vc(*r)}$.", f"From the figure $P_4 = -4P_0$. Multiplying both sides by $A$ again and again gives $P_{{n+4}} = -4P_n$. As ${N} = 4 \\cdot {k} + {j}$, $P_{{{N}}} = (-4)^{k}P_{j} = {f} \\cdot {vc(*ps[j])} = {vc(*r)}$."),
             ("$P_4$-ийг $P_0$-тэй харьцуулаарай.", "Compare $P_4$ with $P_0$."),
             [f"Eq({c(X)}**{N}*{c(MX(s))}, {c(MX(r))})", f"Eq({c(X)}**4*{c(MX(s))}, -4*{c(MX(s))})"],
             fig=vectors((-5, 5), (-5, 5), [(ps[i], ps[i+1]) for i in range(4)], points=[(0, 0, "O")] + lab))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Үржүүлж эхлэхээсээ өмнө тэгш хэм, давталт, хадгалагдах хэмжигдэхүүн хайгаарай.", "Before you multiply, look for symmetry, for something that repeats and for something that stays the same."),
         ("Матрицын үржвэр, зэргийг тоолох болон батлах бодлогод ашиглах.", "Use products and powers of matrices in counting and in proofs."),
         ("$M^n$-ийн элемент нь яг $n$ алхмын аргын тоо. $A(BA) = (AB)A$ гэх мэт хаалт зөөх нь олон зүйлийг хялбарчилна.", "An entry of $M^n$ counts the ways with exactly $n$ steps. Moving a bracket, as in $A(BA) = (AB)A$, often settles a problem."))


@Z.kind("reverse", 3, [(((1, 2), (3, 1)), ((2, 1), (0, 3)), 0), (((2, -1), (1, 3)), ((1, 4), (-2, 1)), 1), (((1, 2, 0), (3, 1, 2)), ((2, 1), (1, 0), (-1, 4)), 2)])
def _(X, Y, at):
    X, Y = MX(X), MX(Y)
    T, S = X*Y, Y*X
    k = S.rows
    v = S[at, at]
    show = [[("k" if (i, j) == (at, at) else S[i, j]) for j in range(k)] for i in range(k)]
    a, b = X.shape
    assert T.trace() == S.trace()
    o = sum(T) - sum(S) + v
    rest = [S[i, i] for i in range(k) if i != at]
    return P((f"$A$, $B$ нь ${a} \\times {b}$ матриц." if a == b else f"$A$ нь ${a} \\times {b}$, $B$ нь ${b} \\times {a}$ матриц.") + f" $AB = {m(T)}$, $BA = {mat(*show)}$ бол $k$-г олоорой.", (f"$A$ and $B$ are ${a} \\times {b}$ matrices." if a == b else f"$A$ is a ${a} \\times {b}$ matrix and $B$ is a ${b} \\times {a}$ matrix.") + f" It is known that $AB = {m(T)}$ and $BA = {mat(*show)}$. Find $k$.",
             n(v), [(n(T[at, at] if at < 2 else T[1, 1]), "same-entry", ("Энэ тоог $AB$-ээс шууд авчээ. $AB$ ба $BA$-ийн элементүүд ижил байх албагүй.", "This number was taken straight from $AB$. The entries of $AB$ and $BA$ need not be the same.")), (n(o), "all-sum", ("Бүх элементийн нийлбэр хадгалагдахгүй. Зөвхөн диагоналийнх хадгалагдана.", "The sum of all entries is not kept. Only that of the diagonal is.")), (n(T.trace()), "not-subtracted", ("Энэ бол диагоналийн нийт нийлбэр. Мэдэгдэж байгаа элементийг хасаарай.", "That is the whole sum of the diagonal. Subtract the known entries.")), (n(-v), "sign", ("Тэмдгийг шалгаарай.", "Check the sign.")), (n(v + 1), "arith")],
             (f"$AB$-ийн диагоналийн нийлбэрт бүх $a_{{ij}}b_{{ji}}$ үржвэр нэг нэг удаа орно. $BA$-ийн диагоналийн нийлбэрт ч яг эдгээр үржвэр орно. Иймд ${T[0]} + {par(T[1, 1])} = " + " + ".join(["k"] + [par(z) for z in rest]) + f"$, $k = {v}$.", f"The sum of the diagonal of $AB$ holds every product $a_{{ij}}b_{{ji}}$ once. The sum of the diagonal of $BA$ holds exactly the same products. So ${T[0]} + {par(T[1, 1])} = " + " + ".join(["k"] + [par(z) for z in rest]) + f"$ and $k = {v}$."),
             ("$AB$ ба $BA$-ийн диагональ дээр ямар үржвэрүүд гарахыг үсгээр бичиж харьцуулаарай.", "Write with letters which products stand on the diagonals of $AB$ and of $BA$, and compare them."),
             [f"Eq({c(X)}*{c(Y)}, {c(T)})", f"Eq({c(Y)}*{c(X)}, {c(S)})"])


@Z.kind("multi-step", 3, [((3, 1), 5), ((2, 1), 6), ((1, 2), 7)])
def _(ab, N):
    a, b = ab
    X = MX([[a, b], [b, a]])
    r = (X**N)[0]
    s, d = a + b, a - b
    assert r == Q(s**N + d**N, 2)
    return P(f"$A = {m(X)}$ бол $A^{N}$ матрицын $1$-р мөр, $1$-р баганын элементийг олоорой.", f"Let $A = {m(X)}$. Find the entry of $A^{N}$ in row $1$, column $1$.",
             n(r), [(n((X**N)[1]), "other-entry", ("Энэ бол $1$-р мөр, $2$-р баганын элемент.", "That is the entry in row $1$, column $2$.")), (n(a**N), "entrywise-power", ("Элементийг дангаар нь зэрэгт дэвшүүлжээ. Диагональ матрицад ингэж болно, харин энэ матриц диагональ биш.", "Only the entry itself was raised to the power. That works for a diagonal matrix, but this one is not diagonal.")), (n(s**N), "not-halved", ("Энэ бол нэг мөрийн хоёр элементийн нийлбэр.", "That is the sum of the two entries of a row.")), (n((X**(N-1))[0]), "one-less", (f"Энэ бол $A^{N-1}$-ийн элемент.", f"That is the entry of $A^{N-1}$."))],
             (f"$A^n$ нь ${mat(('p_n', 'q_n'), ('q_n', 'p_n'))}$ хэлбэртэй. $A$-аар үржүүлэхэд $p_n + q_n$ нь {W(s, "ins")}, $p_n - q_n$ нь {W(abs(d), "ins").replace(f"${abs(d)}$", f"${d}$")} үржигдэнэ. Иймд $p_{N} + q_{N} = {s}^{N} = {s**N}$, $p_{N} - q_{N} = {par(d)}^{N} = {d**N}$, $p_{N} = {r}$.", f"$A^n$ has the form ${mat(('p_n', 'q_n'), ('q_n', 'p_n'))}$. Multiplying by $A$ multiplies $p_n + q_n$ by ${s}$ and $p_n - q_n$ by ${d}$. So $p_{N} + q_{N} = {s}^{N} = {s**N}$, $p_{N} - q_{N} = {par(d)}^{N} = {d**N}$ and $p_{N} = {r}$."),
             ("$A^n$-д хоёр л өөр тоо бий. Тэдгээрийн нийлбэр ба ялгавар үржүүлэх бүрд хэрхэн өөрчлөгдөх вэ?", "$A^n$ has only two different numbers. How do their sum and their difference change with each multiplication?"),
             [f"Eq(({c(X)}**{N})[0,0], {r})", f"Eq(({s}**{N}+({d})**{N})/2, {r})"])


@Z.kind("multi-step", 3, [("01", "A"), ("101", "E"), ("101", "O")])
def _(ent, k):
    vals = (0, 1) if ent == "01" else (-1, 0, 1)
    allm = [MX(2, 2, v) for v in itertools.product(vals, repeat=4)]
    goal = {"A": lambda M: M*M == M, "E": lambda M: M*M == E2, "O": lambda M: M*M == O2}[k]
    N = sum(map(goal, allm))
    assert N == {"A": 8, "E": 14, "O": 9}[k]
    es = "$0$ эсвэл $1$" if ent == "01" else "$-1$, $0$ эсвэл $1$"
    ee = "$0$ or $1$" if ent == "01" else "$-1$, $0$ or $1$"
    say = {"A": ("$A^2 = A$", "$A^2 = A$"), "E": ("$A^2$ нэгж матриц", "$A^2$ is the identity matrix"), "O": ("$A^2$ тэг матриц", "$A^2$ is the zero matrix")}[k]
    head = "$A = " + mat("ab", "cd") + "$"
    why = {"A": ("$b(a + d) = b$, $c(a + d) = c$ байна. $b = c = 0$ бол $a$, $d$ дурын: $4$ матриц. Үгүй бол $a + d = 1$, нэгдүгээр элементээс $bc = 0$: $(a,\\ d)$ хоёр янз, $(b,\\ c)$ хоёр янз, $4$ матриц. Нийт $4 + 4 = 8$.", "We need $b(a + d) = b$ and $c(a + d) = c$. If $b = c = 0$, then $a$ and $d$ are free: $4$ matrices. Otherwise $a + d = 1$, and the first entry gives $bc = 0$: two choices of $(a,\\ d)$ and two of $(b,\\ c)$, $4$ matrices. In all $4 + 4 = 8$."),
           "E": ("$b(a + d) = c(a + d) = 0$ байна. $a + d \\ne 0$ бол $b = c = 0$, $a^2 = d^2 = 1$, $a = d$: $2$ матриц. $d = -a$ бол $a^2 + bc = 1$: $a = \\pm 1$ үед $bc = 0$, тус бүр $5$ хос; $a = 0$ үед $bc = 1$, $2$ хос. Нийт $2 + 10 + 2 = 14$.", "We need $b(a + d) = c(a + d) = 0$. If $a + d \\ne 0$, then $b = c = 0$, $a^2 = d^2 = 1$, $a = d$: $2$ matrices. If $d = -a$, then $a^2 + bc = 1$: for $a = \\pm 1$ we need $bc = 0$, $5$ pairs each; for $a = 0$ we need $bc = 1$, $2$ pairs. In all $2 + 10 + 2 = 14$."),
           "O": ("$b(a + d) = c(a + d) = 0$ байна. $a + d \\ne 0$ бол $b = c = 0$, тэгвэл $a^2 = d^2 = 0$ болж зөрчилдөнө. Иймд $d = -a$, $a^2 + bc = 0$: $a = \\pm 1$ үед $bc = -1$, тус бүр $2$ хос; $a = 0$ үед $bc = 0$, $5$ хос. Нийт $4 + 5 = 9$.", "We need $b(a + d) = c(a + d) = 0$. If $a + d \\ne 0$, then $b = c = 0$ and $a^2 = d^2 = 0$, a contradiction. So $d = -a$ and $a^2 + bc = 0$: for $a = \\pm 1$ we need $bc = -1$, $2$ pairs each; for $a = 0$ we need $bc = 0$, $5$ pairs. In all $4 + 5 = 9$.")}[k]
    wr = {"A": [(4, "diagonal"), (6, "count"), (16, "all")], "E": [(4, "diagonal"), (12, "count"), (81, "all")], "O": [(1, "zero"), (4, "count"), (5, "zero-trace")]}[k]
    fbs = {"diagonal": ("Зөвхөн диагональ матрицуудыг тоолжээ.", "Only the diagonal matrices were counted."), "all": ("Энэ бол нөхцөлгүйгээр зохиож болох бүх матрицын тоо.", "That is the number of all such matrices, without the condition."), "zero": ("Тэг матрицаас өөр ийм матриц бий.", "The zero matrix is not the only one."), "zero-trace": ("Диагональ нь тэг биш байж болно: $a = 1$, $d = -1$ үеийг шалгаарай.", "The diagonal need not be zero: test $a = 1$, $d = -1$."),
           "count": {"A": ("$b$, $c$-ийн нэг нь $1$ байх дөрвөн матрицаас зарим нь дутжээ.", "Some of the four matrices in which one of $b$, $c$ is $1$ are missing."), "E": ("$a = 0$, $bc = 1$ эсвэл $a = d$ байх тохиолдлыг орхижээ.", "The case $a = 0$, $bc = 1$ or the case $a = d$ is left out."), "O": ("$a = 0$ байх матрицуудыг орхижээ.", "The matrices with $a = 0$ are left out.")}[k]}
    chk = " + ".join(f"0**({'+'.join(f'Abs({z})' for z in (M*M - {'A': M, 'E': E2, 'O': O2}[k]))})" for M in allm) if ent == "01" else {"E": "2 + 2*5 + 2", "O": "2*2 + 5"}[k]
    return P(f"$2 \\times 2$ хэмжээстэй $A$ матрицын элемент бүр {es}. {say[0]} байх хэдэн ийм матриц бий вэ?", f"Every entry of a $2 \\times 2$ matrix $A$ is {ee}. For how many of these matrices is it true that {say[1]}?".replace("is it true that $A^2 = A$", "is $A^2 = A$"),
             n(N), [(n(v), t, fbs[t]) for v, t in wr],
             (f"{head} гэе. {why[0]}", f"Let {head}. {why[1]}"),
             ("$A^2$-ийн диагоналийн гаднах элементүүд $b(a + d)$, $c(a + d)$ байна. Эндээс тохиолдлуудад хуваагаарай.", "The entries of $A^2$ off the diagonal are $b(a + d)$ and $c(a + d)$. Split into cases from there."),
             [f"Eq({chk}, {N})"])


@Z.kind("figure", 3, [("tri", 6), ("sq", 6), ("k4", 5)])
def _(k, N):
    P3 = {"A": (0, 0), "B": (4, 0), "C": (2, 3.2)}
    PS = {"A": (0, 0), "B": (3.6, 0), "C": (3.6, 3.2), "D": (0, 3.2)}
    P4 = {"A": (0, 0), "B": (5, 0), "C": (2.5, 4.2), "D": (2.5, 1.5)}
    N_, ed = {"tri": (P3, "AB BC CA"), "sq": (PS, "AB BC CD DA"), "k4": (P4, "AB BC CA AD BD CD")}[k]
    ed = ed.split()
    ks = sorted(N_)
    M = MX(len(ks), len(ks), lambda i, j: int(ks[i] + ks[j] in ed or ks[j] + ks[i] in ed))
    r = (M**N)[0, 0]
    d = sum(M[0, :])
    # home h, not home o
    if k == "sq":
        seq = [2**(2*i - 1) for i in (1, 2, 3)]
        ex = (f"Хоёр алхмын дараа явган хүн $A$ эсвэл $C$ дээр байна. $A$-аас хоёр алхмаар $A$ руу $2$, $C$ рүү $2$ арга бий, $C$-ээс ч мөн адил. Иймд хоёр алхам бүрд аргын тоо $A$, $C$ дээр тэнцүү бөгөөд $4$ дахин өснө: ${seq[0]}$, ${seq[1]}$, ${seq[2]}$.",
              f"After every two steps the walker is at $A$ or $C$. In two steps there are $2$ ways from $A$ to $A$ and $2$ from $A$ to $C$, and the same from $C$. So the numbers for $A$ and $C$ are equal and grow $4$ times with every two steps: ${seq[0]}$, ${seq[1]}$, ${seq[2]}$.")
    else:
        hs = [(M**i)[0, 0] for i in range(1, N+1)]
        os_ = [(M**i)[0, 1] for i in range(1, N+1)]
        assert all(hs[i+1] == d*os_[i] and os_[i+1] == hs[i] + (d-1)*os_[i] for i in range(N-1))
        ex = (f"$n$ алхмын дараа $A$ дээр байх аргын тоог $h_n$, өөр нэг тодорхой цэг дээр байхыг $s_n$ гэе. $h_{{n+1}} = {d}s_n$, $s_{{n+1}} = h_n + {lin(d-1, 's_n')}$. $h_1 = 0$, $s_1 = 1$-ээс эхэлбэл $h_n$: ${'$, $'.join(map(str, hs))}$.",
              f"Let $h_n$ be the number of ways to be at $A$ after $n$ steps and $s_n$ the number for one particular other point. Then $h_{{n+1}} = {d}s_n$ and $s_{{n+1}} = h_n + {lin(d-1, 's_n')}$. Starting from $h_1 = 0$, $s_1 = 1$, the values of $h_n$ are ${'$, $'.join(map(str, hs))}$.")
    o = (M**N)[0, 1] if k != "sq" else 2**N
    return P(f"Зурагт цэгүүдийг замаар холбожээ. $A$-аас гарч, нэг алхамд нэг замаар дараагийн цэг рүү явна. Зам, цэгийг дахин дайрч болно. Яг ${N}$ алхмын дараа $A$ дээр байх хэдэн янзын явалт бий вэ?", f"The points in the figure are joined by roads. A walk starts at $A$, and each step goes along one road to the next point. Roads and points may be used again. How many different walks are at $A$ after exactly ${N}$ steps?",
             n(r), [(n(d**N), "all", (f"Энэ бол ${N}$ алхмын бүх явалт. Зөвхөн $A$ дээр дуусахыг тоолно.", f"That is the number of all walks of ${N}$ steps. Count only those that end at $A$.")), (n((M**(N-1))[0, 0]) if k != "sq" else n(8), "earlier", (f"Энэ бол ${N-1 if k != 'sq' else 4}$ алхмынх.", f"That is the number for ${N-1 if k != 'sq' else 4}$ steps.")), (n((M**N)[0, 1]) if k != "sq" else n(16), "other" if k != "sq" else "shared", (f"Энэ бол $B$ дээр дуусах явалтын тоо.", f"That is the number of walks that end at $B$.") if k != "sq" else ("Явалтыг дөрвөн цэгт тэнцүү хуваажээ. Тэгш тооны алхмын дараа $B$, $D$ дээр байж болохгүй.", "The walks were shared equally among four points. After an even number of steps you cannot be at $B$ or $D$.")), (n(r + 1), "arith")],
             ex, (f"$A$ дээр байх аргын тоо өмнөх алхмаас хэрхэн гарах вэ? Энэ нь $M^{N}$ матрицын диагоналийн элемент.", f"How does the number of ways to be at $A$ follow from the step before? It is a diagonal entry of $M^{N}$."),
             [f"Eq(({c(M)}**{N})[0,0], {r})"],
             fig=net(N_, [(x[0], x[1], None, .5, True) for x in ed], height=170))


@Z.kind("figure", 3, [((2, 1, 4, 5, 3), 6), ((3, 4, 5, 6, 1, 7, 2), 12), ((2, 3, 4, 1, 6, 5), 4)])
def _(s, r):
    k = len(s)
    M = MX(k, k, lambda i, j: int(s[i] == j + 1))
    assert M**r == sp.eye(k) and all(M**i != sp.eye(k) for i in range(1, r))
    cyc, seen = [], set()
    for i in range(1, k+1):
        if i not in seen:
            t = [i]
            while s[t[-1]-1] != i:
                t.append(s[t[-1]-1])
            seen |= set(t); cyc.append(t)
    assert sorted(map(len, cyc))[-1] != k and all(len(t) > 1 for t in cyc)
    st = "$, $".join(" \\to ".join(map(str, t + t[:1])) for t in cyc)
    L = [len(t) for t in cyc]
    N = {}
    for i in range(k):
        N[f"a{i+1}"], N[f"b{i+1}"] = (1.7*i, 2.6), (1.7*i, 0)
    wr = [(L[0]*L[1], "product", (f"Нэг бүлэг ${L[0]}$, нөгөө нь ${L[1]}$ хоногт эргэж ирнэ. Энэ үржвэрээс өмнө хоёул таарах өдөр бий.", f"One group returns every ${L[0]}$ days, the other every ${L[1]}$. They meet earlier than this product.")), (sum(L), "sum", ("Хоёр бүлгийн хоногийг нэмжээ. Хоёуланд нь хуваагдах тоо хэрэгтэй.", "The days of the two groups were added. You need a number divisible by both.")), (max(L), "longest", ("Энэ өдөр зөвхөн нэг бүлэг ном байрандаа ирнэ.", "On this day only one group of books is back in place.")), (min(L), "shortest", ("Энэ өдөр зөвхөн нэг бүлэг ном байрандаа ирнэ.", "On this day only one group of books is back in place.")), (2*r, "twice", ("Үүнээс өмнө бүх ном байрандаа ирсэн байна.", "All the books are back earlier than this."))]
    wr = [w for w in wr if w[0] != r]
    return P(f"Тавиур дээрх ${k}$ номын байрыг өдөр бүр зурагт үзүүлсэн ижил дүрмээр сольдог: дээд мөр нь одоогийн байр, доод мөр нь шинэ байр. Энэ дүрмийн матрицыг $M$ гэвэл $M^n$ нэгж матриц болох хамгийн бага натурал $n$-ийг, өөрөөр хэлбэл бүх ном анхны байрандаа эргэж ирэх эхний өдрийг олоорой.", f"Every day the ${k}$ books on a shelf are moved by the same rule, shown in the figure: the top row is the present place, the bottom row the new place. If $M$ is the matrix of this rule, find the smallest positive integer $n$ for which $M^n$ is the identity matrix, that is, the first day on which all the books are back in their first places.",
             n(r), [(n(v), t, z) for v, t, z in wr],
             (f"Сумны дагуу явбал: ${st}$. Нэг бүлэг ${L[0]}$, нөгөө нь ${L[1]}$ хоног тутам байрандаа ирнэ. Хоёул таарах эхний өдөр нь хамгийн бага ерөнхий хуваагдагч: ${r}$.", f"Follow the arrows: ${st}$. One group returns every ${L[0]}$ days, the other every ${L[1]}$. The first day that suits both is the least common multiple, ${r}$."),
             ("$1$-р байрны номыг өдөр өдрөөр мөрдөөрэй. Хэзээ эргэж ирэх вэ?", "Follow the book in place $1$ day by day. When does it return?"),
             [f"Eq({c(M)}**{r}, {c(sp.eye(k))})", f"Eq(ilcm({L[0]}, {L[1]}), {r})"],
             fig=net(N, [(f"a{i+1}", f"b{s[i]}") for i in range(k)], labels={x: x[1:] for x in N}, height=150, size=.24))


@Z.kind("reverse", 3, [(2, 5), (1, 4), (3, 3)])
def _(p, N):
    """AB = A, BA = B gives A^2 = A, B^2 = B, so (uA + vB)^2 = (u + v)(uA + vB)."""
    X, Y = MX([[1, 0], [2, 0]]), MX([[1, 0], [5, 0]])
    assert X*Y == X and Y*X == Y and X != Y
    if p == 1:
        r = 2**(N-1)
        lhs = f"(A + B)^{N} = k(A + B)"
        chk = f"Eq(({c(X)}+{c(Y)})**{N}, {r}*({c(X)}+{c(Y)}))"
        wr = [(2**N, "one-more"), (N, "cube"), (1, "idempotent")]
        ex = f"(A + B)^2 = A^2 + AB + BA + B^2 = 2A + 2B"
        last = (f"${ex}$. Нэг үржүүлэлт бүр $2$ гэсэн үржигдэхүүн өгөх тул $k = 2^{N-1} = {r}$.", f"${ex}$. Each multiplication gives another factor $2$, so $k = 2^{N-1} = {r}$.")
    elif p == 2:
        r = N
        lhs = "(A + 2B)^2 = k(A + 2B)"
        r = 3
        chk = f"Eq(({c(X)}+2*{c(Y)})**2, {r}*({c(X)}+2*{c(Y)}))"
        wr = [(5, "count"), (9, "one-more"), (1, "idempotent")]
        ex = "(A + 2B)^2 = A^2 + 2AB + 2BA + 4B^2 = A + 2A + 2B + 4B = 3A + 6B"
        last = (f"${ex}$, иймд $k = 3$.", f"${ex}$, so $k = 3$.")
    else:
        r = 25
        lhs = "(2A + 3B)^3 = k(2A + 3B)"
        chk = f"Eq((2*{c(X)}+3*{c(Y)})**3, {r}*(2*{c(X)}+3*{c(Y)}))"
        wr = [(5, "one-less"), (125, "one-more"), (1, "idempotent")]
        ex = "(2A + 3B)^2 = 4A^2 + 6AB + 6BA + 9B^2 = 10A + 15B = 5(2A + 3B)"
        last = (f"${ex}$. Дахин нэг удаа үржүүлбэл $k = 5 \\cdot 5 = 25$.", f"${ex}$. One more multiplication gives $k = 5 \\cdot 5 = 25$.")
    fbs = {"one-more": ("Үржигдэхүүнийг нэгээр илүү авчээ. Квадратад коэффициентуудын нийлбэр нэг л удаа гарна.", "One factor too many: in the square the sum of the coefficients comes out only once."),
           "one-less": ("Энэ бол квадратынх. Дахин нэг удаа үржүүлэх үлдсэн.", "That belongs to the square. One more multiplication is left."),
           "cube": ("Энэ бол куб зэргийнх. Дахин нэг удаа үржүүлэх үлдсэн.", "That belongs to the cube. One more multiplication is left."),
           "count": ("$A^2$, $4B^2$ гишүүний коэффициентуудыг л нэмжээ. Хаалтыг нээхэд $AB$, $BA$ гишүүд ч гарна.", "Only the coefficients of $A^2$ and $4B^2$ were added. When the brackets are opened there are terms $AB$ and $BA$ too."),
           "idempotent": ("$A^2 = A$, $B^2 = B$ боловч нийлбэрт энэ чанар шилжихгүй.", "$A^2 = A$ and $B^2 = B$, but the sum does not have this property.")}
    return P(f"Тэгээс ялгаатай $A$, $B$ матрицын хувьд $AB = A$, $BA = B$. ${lhs}$ байх $k$ тоог олоорой.", f"For the matrices $A$ and $B$, which are not zero, $AB = A$ and $BA = B$. Find the number $k$ for which ${lhs}$.",
             n(r), [(n(v), t, fbs[t]) for v, t in wr],
             (f"$A^2 = (AB)A = A(BA) = AB = A$, мөн ижлээр $B^2 = B$. {last[0]}", f"$A^2 = (AB)A = A(BA) = AB = A$, and in the same way $B^2 = B$. {last[1]}"),
             ("$A^2$-ийн нэг $A$-г $AB$-ээр сольж үзээрэй.", "In $A^2$ replace one $A$ by $AB$."),
             [f"Eq({c(X)}*{c(Y)}, {c(X)})", f"Eq({c(Y)}*{c(X)}, {c(Y)})", chk])


PARTS = [A, B, C, D, E, F, G, H, Z]
