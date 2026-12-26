# -*- coding: utf-8 -*-
"""Vectors and Matrices · Systems in three unknowns.

Skill: write a linear system in three unknowns as an augmented matrix, solve it
by row operations and back substitution, decide how many solutions it has, and
use 3x3 determinants, inverses and Cramer's rule where they save work.
What goes wrong: a missing unknown not written as 0; the constant left out of a
row operation; an operation undone in the wrong order; the middle minus of an
expansion lost; D = 0 read as "no solution"; the inverse of a matrix taken entry
by entry; det(kA) taken for k det A.
Can do it: build the system from a picture, a table or a story, say what a zero
row means, find the parameter that changes the number of solutions, and see the
symmetry or the combination of rows that makes the calculation short.
No problem needs a cross product, rank, eigenvalues or the equation of a line in
space.
"""
import itertools
import re
import math

import sympy as sp

from bank_kit import W, WHY, P, Part, Q, S, br, circle, curve, flat, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table
from vector_kit import aug, garrow, mat, space, vc

UNIT, PREFIX = "systems-in-three-unknowns", "vec-su"
TITLE = ("Гурван үл мэдэгдэгчтэй систем", "Systems in Three Unknowns")
BLURB = ("Өргөтгөсөн матриц ба мөрийн үйлдлүүд, Гауссын арга, шийдийн тоо, $3 \\times 3$ хэмжээстэй матрицын тодорхойлогч ба урвуу матриц, Крамерын дүрэм.",
         "Augmented matrices and row operations, Gauss's method, the number of solutions, $3 \\times 3$ determinants and inverses, and Cramer's rule.")
MASTERY = {
    "skill": ("Гурван үл мэдэгдэгчтэй шугаман системийг матрицаар бичиж бодоод, шийдийн тоог тогтооно.",
              "Write a linear system in three unknowns with matrices, solve it and decide how many solutions it has."),
    "mistakes": [
        ("Дутуу үл мэдэгдэгчийн оронд $0$ бичихээ мартах.", "Forgetting to write $0$ for a missing unknown."),
        ("Мөрийн үйлдлийг сул гишүүнд хэрэглэхгүй орхих.", "Leaving the constant out of a row operation."),
        ("Тодорхойлогчийг задлахдаа дунд гишүүний хасах тэмдгийг алдах.", "Losing the minus sign of the middle term of an expansion."),
        ("$D = 0$ бол систем заавал шийдгүй гэж дүгнэх.", "Concluding from $D = 0$ that the system must have no solution."),
        ("Урвуу матрицыг элемент бүрийн урвуугаар бичих.", "Inverting a matrix entry by entry."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс систем зохиож, хамгийн богино аргыг олж бодоод, параметрээс хамаарсан шийдийн тоог тайлбарлана.",
              "Build a system from a picture, a table or a story, find the shortest way to solve it, and explain how the number of solutions depends on a parameter."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "check-sub": ("Энэ гурвалыг тэгшитгэл бүрд орлуулж шалгаарай. Дор хаяж нэг нь биелэхгүй байна.", "Put this triple into every equation. At least one of them does not hold."),
    "order-swapped": ("Тоонууд зөв, харин бичсэн дараалал нь буруу байна.", "The numbers are right, but they are in the wrong order."),
    "one-missing": ("Нэг хариуг орхижээ.", "One of the answers is missing."),
    "sign": ("Тэмдэг алдагджээ. Хариугаа буцааж орлуулж шалгаарай.", "A sign was lost. Put your answer back and check."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def lf(c, names="xyz"):
    """A linear expression: lf((2, -1, 0)) -> '2x - y'."""
    out = ""
    for a, v in zip(c, names):
        a = Q(a)
        if a == 0:
            continue
        body = ("" if abs(a) == 1 else rat(abs(a))) + v
        out += (f" {'-' if a < 0 else '+'} " if out else "-" if a < 0 else "") + body
    return out or "0"


def eq(r, names="xyz"):
    return f"{lf(r[:3], names)} = {rat(r[3])}"


def sy(rows, names="xyz"):
    """A system in one brace; a row is (a, b, c, d) or ready LaTeX."""
    return "\\begin{cases} " + " \\\\ ".join(r if isinstance(r, str) else eq(r, names) for r in rows) + " \\end{cases}"


def tr(v):
    return f"${vc(*v)}$"


def row(r):
    """One row of an augmented matrix; letters are kept."""
    e = [x if isinstance(x, str) else rat(x) for x in r]
    return " \\;\\; ".join(e[:-1]) + " \\mid " + e[-1]


def ms(rows):
    """The matrix as a check string."""
    return "Matrix([" + ", ".join("[" + ", ".join(S(v) for v in r) + "]" for r in rows) + "])"


def cdet(rows, v):
    return f"Eq({ms(rows)}.det(), {S(v)})"


def csol(rows, s):
    """The triple s solves every row, and it is the only one."""
    return [f"Eq({'+'.join(f'({S(a)})*({S(b)})' for a, b in zip(r[:3], s))}, {S(r[3])})" for r in rows] + [f"Ne({ms([r[:3] for r in rows])}.det(), 0)"]


def det(rows):
    return sp.Matrix(rows).det()


def full(A, s):
    """The rows of the system with coefficients A and solution s."""
    return [(*r, sum(Q(a) * Q(b) for a, b in zip(r, s))) for r in A]


def solve(rows):
    m = sp.Matrix(rows)
    return tuple(m[:, :3].LUsolve(m[:, 3]))


def d2(a, b, c, d):
    """ad - bc with the numbers put in."""
    return f"{rat(a)} \\cdot {par(d)} - {par(b)} \\cdot {par(c)}"


X3 = "$(x,\\ y,\\ z)$"
AS3 = (f"Хариуг {X3} хэлбэрээр бичээрэй.", f"Write the answer as {X3}.")


def lin_k(s):
    """'\\frac{14 - 2k}{3}' as a sympy expression in k."""
    m = re.fullmatch(r"\\frac\{(.+)\}\{(\d+)\}", s)
    return sp.sympify(re.sub(r"(\d)k", r"\1*k", m[1])) / int(m[2])


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өргөтгөсөн матриц ба мөрийн үйлдлүүд", "Augmented matrices and row operations"),
         ("Зурааснаас зүүн тийш $x$, $y$, $z$-ийн коэффициентүүд, баруун тийш сул гишүүд байрлана. $R_2 + kR_1$ гэвэл $R_2$ мөрийн оронд энэ нийлбэрийг бичнэ.",
          "The coefficients of $x$, $y$, $z$ stand left of the bar and the constants right of it. $R_2 + kR_1$ means that this sum is written in place of row $R_2$."),
         ("Системийг матрицаар бичиж, мөрийн үйлдлийг урагш, буцааж гүйцэтгэх.", "Write a system as a matrix and carry out or undo row operations."),
         ("Зөвшөөрөх гурван үйлдэл: хоёр мөрийн байрыг солих, мөрийг $k \\ne 0$ тоогоор үржүүлэх, нэг мөрийн $k$ дахиныг нөгөөд нэмэх.",
          "Three operations are allowed: swap two rows, multiply a row by $k \\ne 0$, add $k$ times one row to another."))


def strips(words, size):
    """Strips made of pieces x, y, z, drawn to scale, with the whole length at the right."""
    def draw(k):
        pts, objs = {}, []
        for i, w in enumerate(words):
            x, y = 0.0, -1.9 * i
            for j, c in enumerate(w):
                ids = [f"p{i}{j}{t}" for t in range(4)]
                for t, (u, v) in zip(ids, ((x, y), (x + size[c], y), (x + size[c], y + 1), (x, y + 1))):
                    pts[t] = (u, v)
                objs.append(polygon(*ids))
                pts[f"n{i}{j}"] = (x + size[c] / 2, y + .5)
                objs.append(note(f"n{i}{j}", c))
                x += size[c]
            pts[f"t{i}"] = (x + 1.3, y + .5)
            objs.append(note(f"t{i}", f"{sum(size[c] for c in w)} {('см', 'cm')[k]}"))
        return geo_fig(pts, objs, height=170)
    return draw(0), draw(1)


@A.kind("figure", 1, [(("yxxz", "zyy", "xzzz"), dict(x=3, y=2, z=1)), (("zyz", "xyxx", "zyyx"), dict(x=2, y=1, z=3)), (("zxz", "yzyy", "xzyx"), dict(x=3, y=1, z=2))])
def _(w, size):
    C = [[t.count(c) for c in "xyz"] for t in w]
    assert det(C) != 0
    seen = [c for i, c in enumerate("".join(w)) if c not in "".join(w)[:i]]
    app = [[t.count(c) for c in seen] for t in w]
    cyc = [[r[0], r[2], r[1]] for r in C]
    k = lambda m: f"${mat(*m)}$"
    return P(f"Зурагт гурван туузыг $x$, $y$, $z$ см урттай хэсгүүдээс угсарчээ. Дээд, дунд, доод туузад энэ дарааллаар нэг нэг тэгшитгэл зохиож, үл мэдэгдэгчдийг $x$, $y$, $z$ гэж эрэмбэлбэл коэффициентүүдийн ямар матриц гарах вэ?",
             f"In the figure three strips are put together from pieces of length $x$, $y$ and $z$ cm. Write one equation for the top, the middle and the bottom strip in this order, with the unknowns in the order $x$, $y$, $z$. What matrix of coefficients comes out?",
             k(C), [(k(list(zip(*C))), "transposed", ("Тууз бүр нэг мөр болно. Энд тэгшитгэлүүдийг багана болгон бичжээ.", "Each strip is one row. Here the equations were written as columns.")),
                    (k(app if app != C else C[::-1]), "column-order", ("Баганууд $x$, $y$, $z$ гэсэн дараалалтай байх ёстой. Туузан дээр харагдах дараалал хамаагүй.", "The columns must follow the order $x$, $y$, $z$, whatever the order on the strips.")),
                    (k(cyc), "column-order", ("$y$ ба $z$-ийн баганын байр солигджээ.", "The columns of $y$ and $z$ are swapped.")),
                    (k(C[::-1]), "row-order", ("Дээд тууз эхний мөр болно.", "The top strip is the first row."))],
             (f"Хэсгүүдийг тоолбол ${lf(C[0])}$, ${lf(C[1])}$, ${lf(C[2])}$. Коэффициентүүдийг мөр мөрөөр бичнэ. Туузад ороогүй хэсгийн оронд $0$ бичнэ.",
              f"Counting the pieces gives ${lf(C[0])}$, ${lf(C[1])}$, ${lf(C[2])}$. Write the coefficients row by row, with $0$ for a piece that is not in the strip."),
             ("Тууз бүрд $x$, $y$, $z$ хэсэг тус бүр хэдэн удаа орсныг тоолоорой.", "Count how many pieces $x$, $y$ and $z$ there are in each strip."),
             [f"Eq({'+'.join(f'{a}*{size[c]}' for a, c in zip(r, 'xyz'))}, {sum(size[c] for c in t)})" for r, t in zip(C, w)],
             fig=strips(w, size))


@A.kind("reverse", 2, [((2, 3, -2, 4), (5, 5, 1, 2), -3), ((1, -4, 3, 2), (2, 7, -5, 1), 2), ((3, 2, -1, -2), (1, -3, 4, 5), 4)])
def _(r1, r2, k):
    new = [b + k * a for a, b in zip(r1, r2)]
    a, b = r2[1], new[3]
    mn_, en_ = f"$R_1 = {row(r1)}$, $R_2 = {row((r2[0], 'a', r2[2], r2[3]))}$", f"${row(('c', new[1], new[2], 'b'))}$"
    key = lambda *v: tr(v)
    return P(f"Өргөтгөсөн матрицын хоёр мөр: {mn_}. $R_2 + kR_1$ үйлдлийн дараа $R_2$ нь {en_} болов. $a$, $b$, $c$, $k$ нь тоо. $(k,\\ a,\\ b)$-г олоорой.",
             f"Two rows of an augmented matrix are {mn_}. After the operation $R_2 + kR_1$ the row $R_2$ became {en_}. Here $a$, $b$, $c$, $k$ are numbers. Find $(k,\\ a,\\ b)$.",
             key(k, a, b), [(key(-k, a, b), "sign", (f"$k = {-k}$ үед гурав дахь багана ${r2[2]} {sg(-k * r1[2])} = {r2[2] - k * r1[2]}$ болно, ${new[2]}$ биш.", f"With $k = {-k}$ the third column gives ${r2[2]} {sg(-k * r1[2])} = {r2[2] - k * r1[2]}$, not ${new[2]}$.")),
                            (key(k, new[1] + k * r1[1], b), "undone-wrong", ("$a$-г олохдоо үйлдлийг буцаах ёстой байтал дахин нэг удаа хийжээ.", "To find $a$ the operation must be undone, but it was done once more.")),
                            (key(k, a, r2[3]), "constant-left", ("Сул гишүүн ч мөн адил өөрчлөгдөнө.", "The constant changes in the same way as the other entries."))],
             (f"Гурав дахь баганад зөвхөн $k$ мэдэгдэхгүй: ${r2[2]} + k \\cdot {par(r1[2])} = {new[2]}$, эндээс $k = {k}$. Хоёр дахь баганад $a + {par(k)} \\cdot {par(r1[1])} = {new[1]}$ тул $a = {a}$. Сул гишүүн: $b = {r2[3]} + {par(k)} \\cdot {par(r1[3])} = {b}$.",
              f"In the third column only $k$ is unknown: ${r2[2]} + k \\cdot {par(r1[2])} = {new[2]}$, so $k = {k}$. In the second column $a + {par(k)} \\cdot {par(r1[1])} = {new[1]}$, so $a = {a}$. The constants give $b = {r2[3]} + {par(k)} \\cdot {par(r1[3])} = {b}$."),
             ("Өмнөх, дараах утга нь хоёулаа мэдэгдэж байгаа баганаас эхлээрэй.", "Start with the column in which the old and the new entry are both known."),
             [f"Eq({r2[2]}+({k})*({r1[2]}), {new[2]})", f"Eq({a}+({k})*({r1[1]}), {new[1]})", f"Eq({r2[3]}+({k})*({r1[3]}), {b})"])


def _op(d, o):
    """('add', i, j, k): R_i + k R_j; ('swap', i, j); ('mul', i, k)."""
    d = list(d)
    if o[0] == "add":
        d[o[1] - 1] += o[3] * d[o[2] - 1]
    elif o[0] == "swap":
        d[o[1] - 1], d[o[2] - 1] = d[o[2] - 1], d[o[1] - 1]
    else:
        d[o[1] - 1] *= o[2]
    return d


def _back(o):
    return ("add", o[1], o[2], -o[3]) if o[0] == "add" else o if o[0] == "swap" else ("mul", o[1], 1 / Q(o[2]))


def _tex(o):
    k = lambda v: "" if abs(Q(v)) == 1 else rat(abs(Q(v)))
    if o[0] == "add":
        return f"R_{o[1]} {'-' if o[3] < 0 else '+'} {k(o[3])}R_{o[2]}"
    return f"R_{o[1]} \\leftrightarrow R_{o[2]}" if o[0] == "swap" else ("-" if o[2] < 0 else "") + f"{k(o[2])}R_{o[1]}"


@A.kind("reverse", 2, [((5, -4, 11), ("add", 3, 1, -2), ("swap", 2, 3)), ((4, 1, -3), ("swap", 1, 2), ("add", 3, 1, 3)), ((2, 3, 7), ("mul", 2, 4), ("add", 1, 2, -1))])
def _(d, o1, o2):
    m = _op(d, o1)
    e = _op(m, o2)
    good = _op(_op(e, _back(o2)), _back(o1))
    assert list(good) == list(d)
    wo = _op(_op(e, _back(o1)), _back(o2))
    again = _op(_op(e, o1), o2)
    half = m
    return P(f"Өргөтгөсөн матрицад эхлээд ${_tex(o1)}$, дараа нь ${_tex(o2)}$ үйлдэл хийжээ. Үүний дараа сул гишүүд дээрээс доош {', '.join(n(v) for v in e)} болов. Анхны системийн сул гишүүдийг $(d_1,\\ d_2,\\ d_3)$ хэлбэрээр бичээрэй.",
             f"First ${_tex(o1)}$ and then ${_tex(o2)}$ was carried out on an augmented matrix. After that the constants, from top to bottom, were {', '.join(n(v) for v in e)}. Write the constants of the original system as $(d_1,\\ d_2,\\ d_3)$.",
             tr(d), [(tr(wo), "undo-order", ("Сүүлд хийсэн үйлдлийг эхэлж буцаана. Энд эсрэг дарааллаар буцаажээ.", "The last operation is undone first. Here they were undone in the opposite order.")),
                     (tr(half), "undo-half", ("Зөвхөн сүүлийн үйлдлийг буцаажээ.", "Only the last operation was undone.")),
                     (tr(again), "undo-again", ("Үйлдлүүдийг буцаахын оронд дахин хийжээ.", "The operations were done again instead of being undone."))],
             (f"Сүүлийнхээс нь эхлэн буцаана. ${_tex(_back(o2))}$: {', '.join(n(v) for v in m)}. Дараа нь ${_tex(_back(o1))}$: {', '.join(n(v) for v in d)}.",
              f"Undo the last one first. ${_tex(_back(o2))}$ gives {', '.join(n(v) for v in m)}. Then ${_tex(_back(o1))}$ gives {', '.join(n(v) for v in d)}."),
             ("Аль үйлдлийг нь түрүүлж буцаах вэ? Үйлдэл бүрийн эсрэг үйлдлийг бичээрэй.", "Which operation has to be undone first? Write the opposite of each operation."),
             [f"Eq({S(a)}, {S(b)})" for a, b in zip(_op(_op(d, o1), o2), e)])


@A.kind("find-the-mistake", 2, [((2, -2, 1, 5), (4, 1, -3, 2), -2, 1, -3, ("$1 - 2 \\cdot (-2)$ гэхэд хасахыг хасвал нэмэх болно.", "In $1 - 2 \\cdot (-2)$, taking away a negative number means adding.")),
                                ((1, 3, -1, 4), (3, 5, 2, 7), -3, 3, 7, ("Үйлдлийг сул гишүүнд хэрэглээгүй байна.", "The operation was not carried out on the constant.")),
                                ((3, -1, 2, -2), (-6, 4, 1, 3), 2, 2, 3, ("$R_1$-ийн элементийг $2$ дахин авалгүй нэмжээ.", "The entry of $R_1$ was added without being doubled."))])
def _(r1, r3, k, j, bad, why):
    new = [b + k * a for a, b in zip(r1, r3)]
    shown = list(new)
    shown[j] = bad
    assert bad != new[j] and shown.count(new[j]) == 0
    op = f"R_3 {'-' if k < 0 else '+'} {abs(k)}R_1"
    t = lambda h: table(["", "$x$", "$y$", "$z$", h], [["$R_1$", *map(n, r1)], ["$R_3$", *map(n, r3)], [f"${op}$", *map(n, shown)]])
    oth = [v for i, v in enumerate(new) if i != j]
    return P(f"Тэмүүлэн ${op}$ үйлдэл хийж, шинэ мөрийг хүснэгтийн сүүлийн мөрөнд бичжээ.{t('Сул гишүүн')}Шинэ мөрийн яг нэг тоо буруу. Түүний оронд байх ёстой зөв тоог бичээрэй.",
             f"Temuulen carried out ${op}$ and wrote the new row in the last line of the table.{t('Constant')}Exactly one number of the new row is wrong. Write the correct number for its place.",
             n(new[j]), [(n(bad), "copied-mistake", (f"Энэ бол алдаатай тоо өөрөө. {why[0]}", f"That is the wrong number itself. {why[1]}")),
                         *[(n(v), "other-entry", ("Энэ тоо зөв бодогдсон байгаа. Бусад баганыг шалгаарай.", "This number is correct as it stands. Check the other columns.")) for v in oth if v != new[j]]],
             (f"Багана бүрийг шалгавал зөвхөн нэг газар зөрнө: ${r3[j]} {'-' if k < 0 else '+'} {abs(k)} \\cdot {par(r1[j])} = {new[j]}$. {why[0]}",
              f"Checking every column, only one place differs: ${r3[j]} {'-' if k < 0 else '+'} {abs(k)} \\cdot {par(r1[j])} = {new[j]}$. {why[1]}"),
             ("Дөрвөн багана тус бүрд үйлдлийг дахин хийгээрэй.", "Carry out the operation again in each of the four columns."),
             [f"Eq({b}+({k})*({a}), {v})" for i, (a, b, v) in enumerate(zip(r1, r3, new))] + [f"Ne({r3[j]}+({k})*({r1[j]}), {bad})"])


@A.kind("multi-step", 3, [((("add", 1, 2, 1), ("add", 2, 1, -1), ("add", 1, 2, 1)),), ((("add", 1, 2, -1), ("add", 2, 1, 1), ("add", 1, 2, -1)),), ((("add", 1, 2, 1), ("add", 2, 1, -1), ("add", 1, 2, 2)),)])
def _(ops):
    a, b = sp.symbols("a b")
    d, st = [a, b], []
    for o in ops:
        d = [sp.expand(v) for v in _op(d, o)]
        st.append(tuple(d))
    t = lambda v: "b - a" if v == b - a else "3b - a" if v == 3*b - a else re.sub(r"^- ", "-", re.sub(r"(\d) (?=[ab])", r"\1", sp.latex(v)))
    k = lambda p: f"$({t(p[0])},\\ {t(p[1])})$"
    # every operation done with the old rows
    old = [a, b]
    for o in ops[:2]:
        old[o[1] - 1] = sp.expand([a, b][o[1] - 1] + o[3] * [a, b][o[2] - 1])
    old = [sp.expand(v) for v in _op(old, ops[2])]
    w = [(k(st[1]), "stopped-early", ("Гурав дахь үйлдлийг хийгээгүй байна.", "The third operation is still missing.")),
         (k(old), "old-row-used", ("Хоёр дахь үйлдэлд аль хэдийн өөрчлөгдсөн $R_1$ мөрийг хэрэглэнэ, анхныхыг нь биш.", "The second operation uses the row $R_1$ that has already changed, not the old one.")),
         (k((b, a)), "just-swapped", ("Мөрүүд зүгээр байраа солиогүй. Алхам бүрийг бичиж үзээрэй.", "The rows did not simply change places. Write out every step.")),
         (k((a, b)), "nothing-changed", ("Гурван үйлдэл бие биеэ цуцлахгүй. Алхам бүрийг бичиж үзээрэй.", "The three operations do not cancel. Write out every step."))]
    return P(f"Өргөтгөсөн матрицын $R_1$, $R_2$ мөрийн сул гишүүд $a$ ба $b$. ${_tex(ops[0])}$, ${_tex(ops[1])}$, ${_tex(ops[2])}$ үйлдлийг энэ дарааллаар, эхнийх ба гурав дахийг $R_1$-д, хоёр дахийг $R_2$-т хийв. Үйлдэл бүр тухайн үеийн мөрүүдийг ашиглана. Төгсгөлд $R_1$, $R_2$ мөрийн сул гишүүд ямар болох вэ? Хариуг $a$, $b$-ээр илэрхийлсэн эрэмбэлэгдсэн хосоор бичээрэй."
             , f"The constants of the rows $R_1$ and $R_2$ of an augmented matrix are $a$ and $b$. The operations ${_tex(ops[0])}$, ${_tex(ops[1])}$, ${_tex(ops[2])}$ are carried out in this order, the first and the third on $R_1$, the second on $R_2$. Each one uses the rows as they are at that moment. What are the constants of $R_1$ and $R_2$ at the end? Write an ordered pair in terms of $a$ and $b$.",
             k(d), w,
             (f"Алхам алхмаар бичвэл {k(st[0])}, дараа нь {k(st[1])}, эцэст нь {k(st[2])}.", f"Step by step the pair becomes {k(st[0])}, then {k(st[1])}, and at last {k(st[2])}."),
             ("Үйлдэл бүрийн дараа хоёр сул гишүүнийг шинээр бичээд, дараагийнхад шинэ утгыг ашиглаарай.", "After each operation write both constants again and use the new ones in the next step."),
             [f"Eq(expand({sp.sstr(_op(_op(_op([a, b], ops[0]), ops[1]), ops[2])[i])}), {sp.sstr(d[i])})" for i in (0, 1)])


@A.kind("explain", 3, [(2, 6), (3, -6), (4, 2)])
def _(m, q):
    k = Q(q, m)
    assert sp.Matrix([[1, k], [m, q]]).det() == 0
    e2 = f"{m}R_1 {'-' if q < 0 else '+'} {abs(q)}R_2"
    return P(f"Өргөтгөсөн матрицын $R_1$ ба $R_2$ мөр пропорционал биш. Энх тэдгээрийг $R_1 + kR_2$ ба ${e2}$ гэсэн хоёр шинэ мөрөөр зэрэг сольжээ. $k$-ийн нэг утгаас бусад үед шинэ хоёр тэгшитгэл хуучин хоёр тэгшитгэлтэйгээ ижил шийдүүдтэй. $k$-ийн тэр утгыг олоорой.",
             f"The rows $R_1$ and $R_2$ of an augmented matrix are not proportional. Enkh replaced them at the same time by two new rows, $R_1 + kR_2$ and ${e2}$. For every $k$ except one, the two new equations have the same solutions as the two old ones. Find that value of $k$.",
             n(k), [(n(-k), "sign", (f"Энэ утганд шинэ хоёр мөр пропорционал биш хэвээр байна.", f"For this value the two new rows are still not proportional.")),
                    (n(0), "zero-only", (f"$k = 0$ үед $R_1$ хэвээр үлдэх тул ${e2}$-ээс $R_2$-ыг буцааж олж болно.", f"With $k = 0$ the row $R_1$ stays, so $R_2$ can be found again from ${e2}$.")),
                    (n(1 / k), "ratio-inverted", ("Харьцааг эсрэгээр нь авчээ.", "The ratio was taken the wrong way round.")), (n(q), "not-divided", ("$R_1$-ийн коэффициентүүд ч өөр болохыг тооцоорой.", "The coefficients of $R_1$ are different too."))],
             (f"$k = {rat(k)}$ үед ${e2} = {m}(R_1 {'-' if k < 0 else '+'} {'' if abs(k) == 1 else rat(abs(k))}R_2)$. Хоёр шинэ мөр пропорционал болж, нэг тэгшитгэл алдагдана. Бусад $k$-д $R_1$ ба $R_2$-ыг шинэ мөрүүдээс буцааж олж болно.",
              f"When $k = {rat(k)}$, ${e2} = {m}(R_1 {'-' if k < 0 else '+'} {'' if abs(k) == 1 else rat(abs(k))}R_2)$. The two new rows are proportional and one equation is lost. For any other $k$, $R_1$ and $R_2$ can be found again from the new rows."),
             ("Мэдээлэл алдагдах нь шинэ хоёр мөр пропорционал болно гэсэн үг.", "Information is lost when the two new rows are proportional."),
             [f"Eq(Matrix([[1, {S(k)}], [{m}, {q}]]).det(), 0)", f"Ne(Matrix([[1, {S(k + 1)}], [{m}, {q}]]).det(), 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гауссын арга", "Gauss's method"),
         ("Тулгуур элементийн доор тэг үүсгэж шаталсан хэлбэрт оруулаад, доороос дээш буцааж орлуулна.", "Make zeros below the pivots until the matrix is in echelon form, then substitute back from the bottom up."),
         ("Гурван үл мэдэгдэгчтэй системийг хасаж, буцааж орлуулж бодох.", "Solve a system in three unknowns by elimination and back substitution."),
         ("Эхлээд тоонуудыг ажиглаарай: зарим мөрийг солих эсвэл бие биеэс нь хасах нь ажлыг богиносгоно. Олсон гурвалаа анхны гурван тэгшитгэлд орлуулж шалгаарай.",
          "Look at the numbers first: swapping rows or subtracting one from another can shorten the work. Check the triple in all three original equations."))


def towers(words, size):
    def draw(k):
        pts, objs = {}, []
        for i, w in enumerate(words):
            x, y = 3.4 * i, 0.0
            for j, c in enumerate(w):
                ids = [f"p{i}{j}{t}" for t in range(4)]
                for t, (u, v) in zip(ids, ((x, y), (x + 1.7, y), (x + 1.7, y + size[c]), (x, y + size[c]))):
                    pts[t] = (u, v)
                objs.append(polygon(*ids))
                pts[f"n{i}{j}"] = (x + .85, y + size[c] / 2)
                objs.append(note(f"n{i}{j}", c))
                y += size[c]
            pts[f"t{i}"] = (x + .85, y + .75)
            objs.append(note(f"t{i}", f"{sum(size[c] for c in w)} {('см', 'cm')[k]}"))
        return geo_fig(pts, objs, height=230)
    return draw(0), draw(1)


@B.kind("figure", 1, [(("yzz", "xyz", "zzz"), dict(x=5, y=3, z=2), "xyz"), (("xx", "yxz", "xzx"), dict(x=2, y=6, z=4), "yzx"), (("xyy", "yyyy", "zxx"), dict(x=3, y=2, z=4), "zxy")])
def _(w, s, order):
    ask, mid, first = order
    t1 = next(t for t in w if set(t) == {first})
    t2 = next(t for t in w if set(t) == {first, mid})
    t3 = next(t for t in w if ask in t)
    h = lambda t: sum(s[c] for c in t)
    q2, q3 = t2.count(mid), {c: t3.count(c) for c in "xyz"}
    known = h(t3) - q3[ask] * s[ask]
    assert q3[ask] == 1
    return P(f"Зурагт блокуудыг давхарлан гурван цамхаг босгож, өндрийг нь дээр нь бичжээ. $x$, $y$, $z$ нь блокийн өндөр, см. ${ask}$-ийг олоорой.",
             f"In the figure blocks are stacked into three towers, and the height of each tower is written on top. The heights of the blocks are $x$, $y$ and $z$ cm. Find ${ask}$.",
             n(s[ask]), [(n(s[mid]), "other-unknown", (f"Энэ бол ${mid}$.", f"That is ${mid}$.")), (n(s[first]), "other-unknown", (f"Энэ бол ${first}$. Үүнийг олоод зогсож болохгүй.", f"That is ${first}$. It is only the first step.")),
                         (n(h(t3) - s[mid]), "one-not-removed", (f"Цамхгийн өндрөөс ${first}$ блокийг бүгдийг нь хасаагүй байна.", f"Not all the ${first}$ blocks were taken away from the height of the tower.")), (n(h(t3)), "arith"), (n(known), "arith", (f"Энэ бол цамхгийн бусад блокийн нийт өндөр.", "That is the height of the other blocks of the tower."))],
             (f"Нэг төрлийн блоктой цамхгаас ${len(t1)}{first} = {h(t1)}$, ${first} = {s[first]}$. ${mid}$ ба ${first}$ блоктой цамхгаас ${mid} = {s[mid]}$. Үлдсэн цамхгийн өндөр ${h(t3)}$, иймд ${ask} = {h(t3)} - {known} = {s[ask]}$.",
              f"The tower with only one kind of block gives ${len(t1)}{first} = {h(t1)}$ and ${first} = {s[first]}$. The tower of ${mid}$ and ${first}$ blocks gives ${mid} = {s[mid]}$. The last tower is ${h(t3)}$ high, so ${ask} = {h(t3)} - {known} = {s[ask]}$."),
             ("Аль цамхагт ганцхан үл мэдэгдэгч байна вэ? Тэндээс эхлээрэй.", "Which tower has only one unknown in it? Start there."),
             csol([(*[t.count(c) for c in "xyz"], h(t)) for t in w], [s[c] for c in "xyz"]),
             fig=towers(w, s))


@B.kind("direct", 1, [(((3, 1, 2), (0, 4, 0), (5, 2, 0)), (2, -1, 3), "yxz"), (((0, 3, 0), (4, -1, 2), (0, 2, 5)), (1, -2, 3), "yzx"), (((2, 0, 3), (-1, 2, 4), (6, 0, 0)), (-2, 3, 1), "xzy")])
def _(C, s, order):
    R = full(C, s)
    v = dict(zip("xyz", s))
    trip = tuple(v[c] for c in order)
    return P(f"Системийн өргөтгөсөн матриц нь ${aug(*R)}$. Мөрийн нэг ч үйлдэл хийлгүйгээр бодож болно. {AS3[0]}", f"The augmented matrix of a system is ${aug(*R)}$. It can be solved without a single row operation. {AS3[1]}",
             tr(s), [(tr(trip), "order-swapped", (f"Үл мэдэгдэгчид ${order[0]}$, ${order[1]}$, ${order[2]}$ гэсэн дарааллаар олдоно. Хариуг $x$, $y$, $z$ дарааллаар бичнэ.", f"The unknowns are found in the order ${order[0]}$, ${order[1]}$, ${order[2]}$. The answer goes in the order $x$, $y$, $z$.")),
                     (tr([-a for a in s]), "sign"), (tr((s[0], s[1], s[2] + 1)), "check-sub"), (tr((s[0] + 1, s[1], s[2])), "check-sub")],
             (f"Хоёр тэгтэй мөр ${order[0]} = {v[order[0]]}$ гэж өгнө. Нэг тэгтэй мөрөнд орлуулбал ${order[1]} = {v[order[1]]}$, сүүлийн мөрөөс ${order[2]} = {v[order[2]]}$.",
              f"The row with two zeros gives ${order[0]} = {v[order[0]]}$. In the row with one zero this gives ${order[1]} = {v[order[1]]}$, and the row left over gives ${order[2]} = {v[order[2]]}$."),
             ("Шат нь доороосоо эхлэх албагүй. Хамгийн олон тэгтэй мөрийг хайгаарай.", "The staircase need not start at the bottom. Look for the row with the most zeros."),
             csol(R, s))


@B.kind("find-the-mistake", 2, [(((1, 2, -1), (3, -1, 2), (2, 1, 1)), (2, 1, 3), 2, 4), (((2, -1, 1), (1, 1, 3), (1, 2, -2)), (3, 2, -1), 3, 6), (((4, 1, -2), (1, -3, 1), (2, 2, 5)), (1, -1, 2), 1, -3)])
def _(C, s, j, true):
    R = [list(r) for r in full(C, s)]
    got = R[j - 1][3]
    R[j - 1][3] = true
    assert got != true
    k = lambda a, b: f"$({a},\\ {rat(b)})$"
    o = 1 if j != 1 else 2
    return P(f"Сарангоо ${sy(R)}$ системийг дэвтэртээ хуулахдаа нэг сул гишүүнийг буруу бичжээ. Дараа нь алдаагүй бодоод {tr(s)} шийдийг олов. Тэр хэддүгээр тэгшитгэлд ямар тоо бичсэн бэ? Хариуг (тэгшитгэлийн дугаар, түүний бичсэн тоо) гэсэн хосоор бичээрэй.",
             f"Copying the system ${sy(R)}$ into her notebook, Sarangoo wrote one constant wrongly. After that she made no mistake and found the solution {tr(s)}. In what equation did she slip, and what number did she write? Answer with the pair (number of the equation, number she wrote).",
             k(j, got), [(k(j, true), "copied-given", ("Энэ бол системд өгсөн зөв тоо. Түүний дэвтэрт бичсэн тоог асуусан.", "That is the correct number given in the system. The number in her notebook is asked for.")),
                         (k(o, R[o - 1][3]), "wrong-equation", ("Энэ тэгшитгэл түүний шийдээр биелнэ. Бусдыг нь шалгаарай.", "Her solution satisfies this equation. Check the others.")),
                         (k(j, 2 * true - got), "sign", ("Зөрүүг эсрэг тал руу нь авчээ. Гурвалыг тэгшитгэлийн зүүн талд орлуулаарай.", "The difference was taken the wrong way. Put the triple into the left side."))],
             (f"{tr(s)} гурвалыг орлуулбал нөгөө хоёр тэгшитгэл биелнэ. ${j}$-р тэгшитгэлийн зүүн тал ${lf(C[j-1])} = {rat(got)}$ гарна, харин системд ${true}$ байсан. Тиймээс тэр ${rat(got)}$ гэж бичжээ.",
              f"Put {tr(s)} into the system. The other two equations hold. In equation ${j}$ the left side is ${lf(C[j-1])} = {rat(got)}$, while the system has ${true}$. So she wrote ${rat(got)}$."),
             ("Түүний шийд түүний дэвтэрт байгаа системийг бүрэн хангана. Өгсөн системийг хангах уу?", "Her solution fits the system in her notebook. Does it fit the given one?"),
             [f"Eq({'+'.join(f'({a})*({b})' for a, b in zip(r, s))}, {S(R[i][3] if i != j - 1 else got)})" for i, r in enumerate(C)] + [f"Ne({S(got)}, {true})"])


@B.kind("multi-step", 2, [(((17, 18, 19), (18, 19, 21), (19, 21, 22)), (2, -1, 1)), (((33, 31, 30), (34, 32, 30), (35, 32, 31)), (1, 2, -3)), (((24, 25, 26), (25, 27, 27), (26, 28, 29)), (-1, 3, -1))])
def _(C, s):
    R = full(C, s)
    e1, e2 = [b - a for a, b in zip(R[0], R[1])], [b - a for a, b in zip(R[1], R[2])]
    z = sp.Symbol("z")
    x, y = sp.symbols("x y")
    so = sp.solve([e1[0]*x + e1[1]*y + e1[2]*z - e1[3], e2[0]*x + e2[1]*y + e2[2]*z - e2[3]], [x, y])
    L = lambda e: _zl(e, z)
    assert solve(R) == tuple(s)
    return P(f"Системийг бодоорой: ${sy(R)}$ {AS3[0]}", f"Solve the system: ${sy(R)}$ {AS3[1]}",
             tr(s), [(tr([-a for a in s]), "sign"), (tr((s[1], s[0], s[2])), "order-swapped", ("$x$ ба $y$-ийн утгын байр солигджээ.", "The values of $x$ and $y$ are swapped.")), (tr((s[0], s[1], s[2] + 1)), "check-sub"), (tr((s[0] + 1, s[1] - 1, s[2])), "check-sub")],
             (f"Том тоотой мөрүүдийг хасвал багасна. $R_2 - R_1$: ${eq(e1)}$. $R_3 - R_2$: ${eq(e2)}$. Эндээс $x = {L(so[x])}$, $y = {L(so[y])}$. Эхний тэгшитгэлд орлуулбал $z = {s[2]}$, иймд $x = {s[0]}$, $y = {s[1]}$.",
              f"Subtracting makes the large numbers small. $R_2 - R_1$: ${eq(e1)}$. $R_3 - R_2$: ${eq(e2)}$. These give $x = {L(so[x])}$ and $y = {L(so[y])}$. The first equation then gives $z = {s[2]}$, so $x = {s[0]}$ and $y = {s[1]}$."),
             ("Том тоогоор үржүүлж эхлэхийн өмнө зэргэлдээ хоёр тэгшитгэлийг хооронд нь хасаарай.", "Before multiplying by large numbers, subtract neighbouring equations from each other."),
             csol(R, s))


def _zl(e, z):
    e = sp.expand(e)
    m, b = e.coeff(z, 1), e.coeff(z, 0)
    if m == 0:
        return rat(b)
    t = ("-" if m < 0 else "") + ("" if abs(m) == 1 else rat(abs(m))) + "z"
    return t if b == 0 else f"{rat(b)} {'-' if m < 0 else '+'} {t.lstrip('-')}"


@B.kind("recall", 3, [(2, ("xyz", "\\frac{xy}{z}", "\\frac{x^2z}{y}"), ((1, 1, 1), (1, 1, -1), (2, -1, 1)), (1, 2, 3)),
                      (3, ("xyz", "xy^2z", "xz^2"), ((1, 1, 1), (1, 2, 1), (1, 0, 2)), (2, -1, 1)),
                      (2, ("\\frac{xy}{z^2}", "\\frac{x}{y}", "yz"), ((1, 1, -2), (1, -1, 0), (0, 1, 1)), (3, 1, 2))])
def _(p, L, C, e):
    v = [Q(p) ** k for k in e]
    c = [sum(a * b for a, b in zip(r, e)) for r in C]
    rhs = [Q(p) ** k for k in c]
    rows = [f"{t} = {rat(q)}" for t, q in zip(L, rhs)]
    lin_ = [(*r, q) for r, q in zip(C, c)]
    return P(f"$x$, $y$, $z$ эерэг тоонууд. Системийг бодоорой: ${sy(rows)}$ {AS3[0]}", f"$x$, $y$ and $z$ are positive numbers. Solve the system: ${sy(rows)}$ {AS3[1]}",
             tr(v), [(tr(e), "exponents-given", (f"Эдгээр нь ${p}$ суурьтай зэргийн илтгэгчүүд. $x$, $y$, $z$-ийг өөрсдийг нь бичээрэй.", f"These are the exponents of ${p}$. Write $x$, $y$ and $z$ themselves.")),
                     (tr([p * k for k in e]), "power-as-product", (f"${p}^k$-г ${p} \\cdot k$ гэж бодсон байна.", f"${p}^k$ was worked out as ${p} \\cdot k$.")), (tr(v[::-1]), "order-swapped"), (tr((v[1], v[0], v[2])), "order-swapped")],
             (f"$x = {p}^a$, $y = {p}^b$, $z = {p}^c$ гэвэл үржих нь илтгэгчийг нэмэх болж, шугаман систем гарна: ${sy(lin_, 'abc')}$. Эндээс $a = {e[0]}$, $b = {e[1]}$, $c = {e[2]}$, иймд {tr(v)}.",
              f"Put $x = {p}^a$, $y = {p}^b$, $z = {p}^c$. Multiplying becomes adding exponents and the system is linear: ${sy(lin_, 'abc')}$. So $a = {e[0]}$, $b = {e[1]}$, $c = {e[2]}$, which gives {tr(v)}."),
             (f"Баруун талын тоо бүр ${p}$-ын зэрэг. Тэгшитгэлүүдийг үржүүлж, хуваахад юу болох вэ?", f"Every number on the right is a power of ${p}$. What happens when equations are multiplied or divided?"),
             [f"Eq({'*'.join(f'({S(b)})**({a})' for a, b in zip(r, v))}, {S(q)})" for r, q in zip(C, rhs)] + [f"Ne({ms(C)}.det(), 0)"])


@B.kind("recall", 3, [(((1, 2, 0), (0, 1, 1), (1, 0, 2)), (2, -1, 1)), (((2, 1, 1), (1, 0, -1), (0, 1, 2)), (1, 3, -2)), (((1, 0, -1), (2, 1, 0), (1, 1, 3)), (3, -1, 2))])
def _(V, s):
    d = [sum(a * v[i] for a, v in zip(s, V)) for i in range(3)]
    R = [(*[v[i] for v in V], d[i]) for i in range(3)]
    assert det(V) != 0
    bad = solve([(*V[i], d[i]) for i in range(3)])
    assert bad != tuple(s)
    a, b, c = V
    return P(f"$\\vec{{a}} = {vc(*a)}$, $\\vec{{b}} = {vc(*b)}$, $\\vec{{c}} = {vc(*c)}$, $\\vec{{d}} = {vc(*d)}$ векторууд өгөв. $\\vec{{d}} = x\\vec{{a}} + y\\vec{{b}} + z\\vec{{c}}$ байх {X3}-ийг олоорой.",
             f"The vectors $\\vec{{a}} = {vc(*a)}$, $\\vec{{b}} = {vc(*b)}$, $\\vec{{c}} = {vc(*c)}$ and $\\vec{{d}} = {vc(*d)}$ are given. Find the {X3} for which $\\vec{{d}} = x\\vec{{a}} + y\\vec{{b}} + z\\vec{{c}}$.",
             tr(s), [(tr(bad), "rows-not-columns", ("Векторуудыг мөр болгон бичжээ. Нэг координатын тэгшитгэлд гурван векторын тэр координатыг авна.", "The vectors were written as rows. The equation of one coordinate takes that coordinate from all three vectors.")),
                     (tr([-k for k in s]), "sign"), (tr((s[0], s[2], s[1])), "order-swapped"), (tr(d), "copied-given", ("Энэ бол $\\vec{d}$ вектор өөрөө.", "That is the vector $\\vec{d}$ itself."))],
             (f"Координат бүрээр нэг тэгшитгэл: ${sy(R)}$. Векторууд матрицын багана болно. Бодвол {tr(s)}.", f"Each coordinate gives one equation: ${sy(R)}$. The vectors become the columns of the matrix. The solution is {tr(s)}."),
             ("$x$ координатуудыг тусад нь жишиж эхний тэгшитгэлээ бичээрэй.", "Compare the first coordinates alone to get the first equation."),
             csol(R, s))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Шийдийн тоо ба чөлөөт үл мэдэгдэгч", "The number of solutions and the free unknown"),
         ("$0 \\;\\; 0 \\;\\; 0 \\mid k$ мөр $k \\ne 0$ үед шийдгүйг, $k = 0$ үед нэг тэгшитгэл илүүц болохыг хэлнэ.", "The row $0 \\;\\; 0 \\;\\; 0 \\mid k$ says that there is no solution when $k \\ne 0$, and that one equation adds nothing when $k = 0$."),
         ("Систем нэг шийдтэй, шийдгүй, төгсгөлгүй олон шийдтэйг ялгаж, бүх шийдийг $t$-ээр бичих.", "Tell one solution, no solution and infinitely many apart, and write all solutions with $t$."),
         ("Чөлөөт үл мэдэгдэгчийг $z = t$ гэж аваад $x$, $y$-ийг $t$-ээр илэрхийлээрэй. Тэгшитгэл бүр огторгуйд нэг хавтгай, шийд бол гурван хавтгайн ерөнхий цэг.",
          "Put $z = t$ for the free unknown and express $x$ and $y$ with $t$. Each equation is a plane in space, and a solution is a point common to the three planes."))
NONE, ONE, INF = ("шийдгүй", "no solution"), ("яг нэг шийдтэй", "exactly one solution"), ("төгсгөлгүй олон шийдтэй", "infinitely many solutions")


@C.kind("figure", 1, [("tri",), ("star",), ("par",)])
def _(w):
    # each line: two end points; its name stands beyond the second one
    ends = {"tri": [((-3, -.8), (3.4, -.8)), ((-2.4, -2), (1, 3)), ((2.6, -2), (-.9, 3))],
            "star": [((-3.2, -1.2), (3.2, 1.2)), ((-1.6, -2.4), (1.6, 2.4)), ((2.5, -2), (-2.5, 2))],
            "par": [((-3.2, -1.5), (3, -.3)), ((-3.2, .9), (3, 2.1)), ((-1.2, -2.6), (1.4, 3))]}[w]
    pts, objs, rows = {}, [], []
    for m, (a, b) in zip("pqr", ends):
        d = math.dist(a, b)
        pts[m + "0"], pts[m + "1"] = a, b
        pts[m + "n"] = (b[0] + .4 * (b[0] - a[0]) / d, b[1] + .4 * (b[1] - a[1]) / d)
        objs += [seg(m + "0", m + "1"), note(m + "n", m)]
        A_, B_ = sp.Matrix([Q(str(v)) for v in a]), sp.Matrix([Q(str(v)) for v in b])
        nx, ny = A_[1] - B_[1], B_[0] - A_[0]
        rows.append((nx, ny, nx * A_[0] + ny * A_[1]))
    D = det(rows)
    par_ = rows[0][0] * rows[1][1] == rows[0][1] * rows[1][0]
    assert (D == 0) == (w == "star") and par_ == (w == "par")
    key = INF if w == "star" else NONE
    f = {"tri": ("Хос бүр шулуунаар огтлолцох боловч тэр гурван шулуун параллель бөгөөд гурван хавтгайд нэгэн зэрэг орших цэг байхгүй.", "Every two planes meet in a line, but these three lines are parallel, and no point lies on all three planes."),
         "star": ("Зургийн ерөнхий цэг нь хуудсанд перпендикуляр бүхэл шулуун. Түүний цэг бүр шийд болно.", "The common point of the picture is a whole line perpendicular to the page. Every point of it is a solution."),
         "par": ("$p$ ба $q$ хавтгай параллель тул ерөнхий цэггүй. Гурав дахь хавтгай үүнийг өөрчлөхгүй.", "The planes $p$ and $q$ are parallel and have no common point. The third plane cannot change that.")}[w]
    cnt = ("гурван шийдтэй", "three solutions") if w == "tri" else ("яг хоёр шийдтэй", "two solutions")
    wrong = [(ONE, "point-in-picture", ("Бүх хавтгай хуудсанд перпендикуляр тул зургийн нэг цэг огторгуйд бүхэл шулуун болно. Ганц шийд хэзээ ч гарахгүй.", "All the planes are perpendicular to the page, so one point of the picture is a whole line in space. A single solution is impossible.")),
             (cnt, "pairs-counted", ("Шугаман систем яг хоёр шийдтэй байж чадахгүй: хоёр шийдийг холбосон шулууны цэг бүр мөн шийд болно.", "A linear system never has exactly two solutions: every point of the line through two solutions is a solution too.") if w == "star" else ("Хоёр хоёроороо огтлолцохыг тоолжээ. Шийд гурван хавтгайд зэрэг орших ёстой.", "This counts where pairs meet. A solution must lie on all three planes.")),
             (NONE if w == "star" else INF, "none-infinite", f)]
    return P("Зурагт гурван хавтгайг үзүүлэв. Хавтгай бүр хуудсанд перпендикуляр бөгөөд хажуугаас нь харахад $p$, $q$, $r$ шулуун болж харагдана. Гурван хавтгайн тэгшитгэлээс тогтсон $x$, $y$, $z$ үл мэдэгдэгчтэй систем хэдэн шийдтэй вэ? «Шийдгүй», «яг нэг шийдтэй», «төгсгөлгүй олон шийдтэй» гэсэн хариултын нэгийг бичээрэй.",
             "The figure shows three planes. Each is perpendicular to the page, so they are seen edge-on as the lines $p$, $q$ and $r$. How many solutions has the system in $x$, $y$, $z$ made of the equations of the three planes? Write “no solution”, “exactly one solution” or “infinitely many solutions”.",
             key, wrong, f, ("Зургийн цэг бүрийн ард хуудсанд перпендикуляр шулуун байна. Гурван хавтгайд зэрэг орших цэг бий юу?", "Behind each point of the picture there is a line perpendicular to the page. Is there a point on all three planes?"),
             [f"{'Eq' if w == 'star' else 'Ne'}({ms(rows)}.det(), 0)"] + ([f"Eq({S(rows[0][0]*rows[1][1])}, {S(rows[0][1]*rows[1][0])})"] if w == "par" else []),
             fig=geo_fig(pts, objs, height=180))


@C.kind("reverse", 2, [("a - b", "a + b - 6", 5, "none"), ("ab - 6", "a - 2", 6, "none"), ("a + b - 6", "ab - 8", 5, "inf")])
def _(u, v, N, w):
    f, g = (eval("lambda a, b: " + t.replace("ab", "a*b")) for t in (u, v))
    al = [(a, b) for a in range(1, N + 1) for b in range(1, N + 1)]
    zero = [p for p in al if f(*p) == 0]
    inf, none = [p for p in zero if g(*p) == 0], [p for p in zero if g(*p) != 0]
    key, oth = (none, inf) if w == "none" else (inf, none)
    W1 = NONE if w == "none" else INF
    lst = ", ".join(f"$({a},\\ {b})$" for a, b in zero)
    return P(f"Хасалтын дараа өргөтгөсөн матриц ${aug((1, 2, -1, 4), (0, 1, 3, 2), (0, 0, u, v))}$ болов. $a$ ба $b$ тус бүр $1$-ээс ${N}$ хүртэлх натурал тоо. Хэдэн $(a,\\ b)$ хосын хувьд систем {W1[0]} вэ?".replace("шийдгүй вэ", "шийдгүй байх вэ").replace("шийдтэй вэ", "шийдтэй байх вэ"),
             f"After elimination the augmented matrix is ${aug((1, 2, -1, 4), (0, 1, 3, 2), (0, 0, u, v))}$. Each of $a$ and $b$ is a natural number from $1$ to ${N}$. For how many pairs $(a,\\ b)$ does the system have {W1[1]}?",
             n(len(key)), [(n(len(zero)), "constant-ignored", ("Зөвхөн зүүн талыг тэг болгох хосуудыг тоолжээ. Сул гишүүнийг бас хараарай.", "This counts every pair that makes the left side zero. Look at the constant too.")),
                           (n(len(oth)), "none-infinite", ("$0 = 0$ ба $0 = k$ ($k \\ne 0$) хоёр тохиолдлыг сольжээ.", "The cases $0 = 0$ and $0 = k$ with $k \\ne 0$ are mixed up.")),
                           (n(len(al) - len(zero)), "opposite", ("Эдгээр хосод зүүн тал тэг биш тул систем яг нэг шийдтэй.", "For these pairs the left side is not zero and the system has exactly one solution.")),
                           (n(len(key) + 2), "arith")],
             (f"${u} = 0$ байх хосууд: {lst}. Эдгээрийн {len(inf)} нь ${v} = 0$ нөхцөлийг хангаж төгсгөлгүй олон шийд өгнө, бусад {len(none)} нь шийдгүй.".replace(f"Эдгээрийн {len(inf)} нь", f"Эдгээрээс ${len(inf)}$ нь").replace(f"бусад {len(none)} нь", f"үлдсэн ${len(none)}$ нь"),
              f"The pairs with ${u} = 0$ are {lst}. Of these, ${len(inf)}$ also {'satisfies' if len(inf) == 1 else 'satisfy'} ${v} = 0$ and {'gives' if len(inf) == 1 else 'give'} infinitely many solutions; the other ${len(none)}$ give no solution."),
             (f"Эхлээд ${u} = 0$ байх бүх хосыг бичээрэй.", f"First list all the pairs with ${u} = 0$."),
             [f"Eq(Sum(Sum(Piecewise((1, And(Eq({u.replace('ab', 'a*b')}, 0), {'Ne' if w == 'none' else 'Eq'}({v.replace('ab', 'a*b')}, 0))), (0, True)), (a, 1, {N})), (b, 1, {N})).doit(), {len(key)})"])


@C.kind("reverse", 2, [((1, 2, 3), (3, 1, 7), "y", 3), ((4, 0, 1), (1, 2, 3), "x", -1), ((2, 5, -1), (3, 3, 2), "z", 4)])
def _(p, q, c, t):
    s = [a + t * (b - a) for a, b in zip(p, q)]
    i = "xyz".index(c)
    d = [b - a for a, b in zip(p, q)]
    one = [a + (t - 1) * b for a, b in zip(p, d)]
    tb = table(["$x$", "$y$", "$z$"], [[n(v) for v in p], [n(v) for v in q], [n(s[j]) if j == i else "$?$" for j in range(3)]])
    return P(f"Гурван үл мэдэгдэгчтэй шугаман системийн шийдүүд бүхэл шулууныг дүүргэнэ. Хүснэгтийн мөр бүр нэг шийд.{tb}Сүүлийн мөрийн шийдийг {X3} хэлбэрээр бичээрэй.",
             f"The solutions of a linear system in three unknowns fill a whole line. Each row of the table is one solution.{tb}Write the solution in the last row as {X3}.",
             tr(s), [(tr([s[j] if j == i else q[j] for j in range(3)]), "one-changed", (f"Зөвхөн ${c}$-ийг өөрчилжээ. Шулуунаар явахад бусад координат ч өөрчлөгдөнө.", f"Only ${c}$ was changed. The other coordinates change too along the line.")),
                     (tr([s[j] if j == i else p[j] + q[j] for j in range(3)]), "added", ("Хоёр шийдийн нийлбэр ерөнхийдөө шийд биш.", "The sum of two solutions is in general not a solution.")),
                     (tr([s[j] if j == i else one[j] for j in range(3)]), "step-count", ("Алхмын тоог буруу тоолжээ.", "The steps were counted wrongly.")),
                     (tr([s[j] if j == i else p[j] for j in range(3)]), "one-changed", (f"Зөвхөн ${c}$ өөрчлөгдсөн байна. Шулуунаар явахад бусад координат ч өөрчлөгдөнө.", f"Only ${c}$ was changed. The other coordinates change too along the line."))],
             (f"Эхний шийдээс хоёр дахь руу {tr(d)} вектороор шилжинэ. Шийд бүр {tr(p)} цэгээс энэ векторын $t$ дахинаар зайтай. ${p[i]} {sg(d[i])}t = {s[i]}$ буюу $t = {t}$, эндээс {tr(s)}.".replace("цэгээс энэ векторын $t$ дахинаар зайтай", "дээр энэ векторын $t$ дахиныг нэмэхэд гарна").replace("+ 1t", "+ t").replace("- 1t", "- t"),
              f"The step from the first solution to the second is the vector {tr(d)}. Every solution is {tr(p)} plus $t$ times this vector. ${p[i]} {sg(d[i])}t = {s[i]}$, that is $t = {t}$, which gives {tr(s)}.".replace("+ 1t", "+ t").replace("- 1t", "- t")),
             (f"Нэг шийдээс нөгөө рүү шилжихэд $x$, $y$, $z$ тус бүр хэдээр өөрчлөгдсөн бэ?", "By how much do $x$, $y$ and $z$ change from one solution to the other?"),
             [f"Eq({p[j]}+({t})*({q[j]}-({p[j]})), {s[j]})" for j in range(3)])


@C.kind("modelling", 3, [((1, 2, 3), (2, 3, 4), 2, 1, (2, 3, 1)), ((2, 1, 3), (3, 2, 5), -1, 2, (4, 2, 3)), ((1, 1, 2), (1, 3, 1), 3, 2, (5, 2, 4))])
def _(a, b, u, v, pr):
    c = [u * p + v * q for p, q in zip(a, b)]
    T = [sum(p * q for p, q in zip(r, pr)) for r in (a, b, c)]
    assert a[0] * b[1] != a[1] * b[0] and min(c) > 0
    t = lambda h, w: table(h, [[w[0], *map(n, a), n(T[0])], [w[1], *map(n, b), n(T[1])], [w[2], n(c[0]), n(c[1]), "$k$", "$S$"]])
    k = lambda p, q: f"$({p},\\ {q})$"
    comb = " + ".join(f"{'' if m == 1 else m}R_{i}" for i, m in ((1, u), (2, v)) if m > 0) if min(u, v) > 0 else f"{v}R_2 - R_1"
    return P(f"Нэг дэлгүүрээс хийсэн гурван худалдан авалт (ширхэг) ба төлсөн мөнгө (мянган ₮):{t(['', 'Цай', 'Сүү', 'Талх', 'Нийт'], ('Болд', 'Цэцэг', 'Дорж'))}Барааны үнийг олж болохгүй ч Болд, Цэцэг хоёрын баримтаас Доржийн төлсөн $S$ мөнгө $k$-ийн ганц утгад яг тодорхойлогдоно. $(k,\\ S)$-ийг олоорой.",
             f"Three purchases in one shop (number of items) and the money paid (thousand ₮):{t(['', 'Tea', 'Milk', 'Bread', 'Total'], ('Bold', 'Tsetseg', 'Dorj'))}The prices cannot be found, but for one value of $k$ the receipts of Bold and Tsetseg still fix the amount $S$ that Dorj paid. Find $(k,\\ S)$.",
             k(c[2], T[2]), [(k(c[2], T[0] + T[1]), "just-added", ("Доржийн худалдан авалт нөгөө хоёрын энгийн нийлбэр биш.", "Dorj's purchase is not simply the sum of the other two.")),
                             (k(a[2] + b[2], T[2]), "just-added", ("$k$-г мөн л тэр хоёр мөрийн эвлүүлгээр олно.", "$k$ comes from the same combination of the two rows.")),
                             (k(c[2] + 1, T[2] + pr[2]), "price-assumed", ("Энэ $k$-д талхны үнэ хэрэгтэй, харин түүнийг баримтаас олж болохгүй.", "For this $k$ the price of bread is needed, and the receipts do not give it."))],
             (f"Цай, сүүний баганад Доржийн мөр ${comb}$ байна. Талхны баганад мөн ийм байвал үнэ хэрэггүй болно: $k = {c[2]}$. Тэгвэл $S = {par(u)} \\cdot {T[0]} + {v} \\cdot {T[1]} = {T[2]}$ мянган ₮.".replace("Доржийн мөр", "Доржийн мөр нь"),
              f"In the columns of tea and milk Dorj's row is ${comb}$. If this also holds for bread, no price is needed: $k = {c[2]}$. Then $S = {par(u)} \\cdot {T[0]} + {v} \\cdot {T[1]} = {T[2]}$ thousand ₮."),
             ("Эхний хоёр мөрийг ямар тоогоор үржүүлж нэмбэл Доржийн цай, сүүний тоо гарах вэ?", "By what numbers must the first two rows be multiplied so that their sum gives Dorj's tea and milk?"),
             [f"Eq({u}*{p}+{v}*{q}, {r})" for p, q, r in zip((*a, T[0]), (*b, T[1]), (*c, T[2]))] + [f"Ne({a[0] * b[1]}, {a[1] * b[0]})"])


@C.kind("multi-step", 3, [(((1, 2, 1, 9), (1, 1, 0, 5)), (1, 4), (1, -1)), (((1, 1, 2, 12), (0, 1, 1, 7)), (5, 7), (-1, -1)), (((1, 1, 3, 5), (2, 1, 4, 9)), (4, 1), (-1, -2))])
def _(R, p0, d):
    t = sp.Symbol("t", real=True)
    x, y = p0[0] + d[0] * t, p0[1] + d[1] * t
    assert all(sp.expand(r[0]*x + r[1]*y + r[2]*t - r[3]) == 0 for r in R)
    f = sp.expand(x**2 + y**2 + t**2)
    t0 = sp.solve(sp.diff(f, t), t)[0]
    m = f.subs(t, t0)
    assert m.is_integer
    c = sp.Poly(f, t).all_coeffs()
    L = lambda e, v: rat(e) if v == 0 else (f"{rat(e)} " if e else "") + (("- " if e else "-") if v < 0 else "+ " if e else "") + ("" if abs(v) == 1 else rat(abs(v))) + "t"
    fx = f"{c[0]}t^2 {sg(c[1])}t {sg(c[2])}"
    s0 = [e.subs(t, t0) for e in (x, y, t)]
    return P(f"${sy(R)}$ систем төгсгөлгүй олон шийдтэй. Бүх шийдийн дунд $x^2 + y^2 + z^2$ илэрхийллийн авах хамгийн бага утгыг олоорой.",
             f"The system ${sy(R)}$ has infinitely many solutions. Find the least value of $x^2 + y^2 + z^2$ over all of its solutions.",
             n(m), [(n(c[2]), "t-zero", ("Энэ бол зөвхөн $z = 0$ байх шийд дээрх утга.", "That is only the value at the solution with $z = 0$.")),
                    (n(t0) if t0 != m else n(c[2] + 1), "place-not-value", ("Энэ бол $z$-ийн утга. Илэрхийллийн утгыг асуусан.", "That is the value of $z$. The value of the expression is asked for.")),
                    (n(sum(s0)) if sum(s0) not in (m, t0, c[2]) else n(c[2] + 3), "arith"), (n(0), "zero-assumed", ("$0$ гарахын тулд $(0,\\ 0,\\ 0)$ шийд байх ёстой, гэтэл шийд биш.", "For $0$ the triple $(0,\\ 0,\\ 0)$ would have to be a solution, and it is not."))],
             (f"$z = t$ гэвэл $x = {L(*[p0[0], d[0]])}$, $y = {L(p0[1], d[1])}$. $x^2 + y^2 + z^2 = {fx}$. Квадрат функц $t = {rat(t0)}$ үед хамгийн бага утгаа авна: ${rat(m)}$.",
              f"Put $z = t$. Then $x = {L(*[p0[0], d[0]])}$ and $y = {L(p0[1], d[1])}$, so $x^2 + y^2 + z^2 = {fx}$. This quadratic is least at $t = {rat(t0)}$, where it equals ${rat(m)}$."),
             ("Бүх шийдийг $t$-ээр илэрхийлээд нэг хувьсагчтай квадрат функц гаргаарай.", "Express all the solutions with $t$ and get a quadratic in one variable."),
             [f"Eq({'+'.join(f'({S(a)})*({S(b)})' for a, b in zip(r, s0))}, {r[3]})" for r in R] + [f"Eq(({sp.sstr(f)}).subs(t, {S(t0)}), {S(m)})", f"Eq(diff({sp.sstr(f)}, t).subs(t, {S(t0)}), 0)", f"{c[0]} > 0"])


ALW, SOM, NEV = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


def asn(mn_, en_, key, why, hint, bad, check):
    """How often is it true? bad: {word index: feedback}."""
    w = [(o, "wrong-frequency", bad[i]) for i, o in enumerate((ALW, SOM, NEV)) if o != key]
    w.append((("тодорхойлох боломжгүй", "it cannot be decided"), "wrong-frequency", ("Жишээ авч, ерөнхий тохиолдлыг бодвол шийдэж болно.", "Examples and a general argument decide it.")))
    return P(f"«{mn_}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.", f"“{en_}” How often is this true? Answer with one of the words “always”, “sometimes”, “never”.",
             key, w, why, hint, check)


@C.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [lambda: asn("Гурван үл мэдэгдэгчтэй хоёр шугаман тэгшитгэлийн систем яг нэг шийдтэй байна.", "A system of two linear equations in three unknowns has exactly one solution.", NEV,
                        ("Хоёр тэгшитгэл хоёр хавтгай өгнө. Хоёр хавтгай параллель, давхацсан, эсвэл шулуунаар огтлолцоно. Ганц цэгээр хэзээ ч огтлолцохгүй.", "Two equations are two planes. They are parallel, or the same, or they meet in a line. They never meet in a single point."),
                        ("Хоёр хавтгай огторгуйд хэрхэн байрлаж болох вэ?", "How can two planes lie in space?"),
                        {0: ("Хоёр хавтгайн огтлолцлыг төсөөлөөрэй: нэг цэг байж чадах уу?", "Picture where two planes meet: can it be one point?"), 1: ("Нэг жишээ олох гэж оролдоод үзээрэй. Чөлөөт үл мэдэгдэгч үргэлж үлдэнэ.", "Try to find one example. A free unknown is always left.")}, 
                        ["Eq(Matrix([[1, 0, 1], [0, 1, 1]])*Matrix([-1, -1, 1]), Matrix([0, 0]))", "Eq(Matrix([[1, 2, 3], [2, 4, 5]])*Matrix([-2, 1, 0]), Matrix([0, 0]))"]),
            lambda: asn("Гурван үл мэдэгдэгчтэй гурван шугаман тэгшитгэлийн бүх сул гишүүн $0$ бол систем шийдтэй байна.", "If all the constants of three linear equations in three unknowns are $0$, the system has a solution.", ALW,
                        ("$x = y = z = 0$ нь тэгшитгэл бүрийг хангана. Тиймээс ийм систем хэзээ ч шийдгүй байхгүй.", "The triple $x = y = z = 0$ satisfies every equation, so such a system is never without a solution."),
                        ("Хамгийн энгийн гурвалыг орлуулаад үзээрэй.", "Try the simplest triple of all."),
                        {1: ("Шийдгүй жишээ олох гэж үзээрэй. $(0,\\ 0,\\ 0)$ саад болно.", "Try to find an example without a solution. The triple $(0,\\ 0,\\ 0)$ stands in the way."), 2: ("$(0,\\ 0,\\ 0)$ гурвалыг орлуулаарай.", "Put in the triple $(0,\\ 0,\\ 0)$.")},
                        ["Eq((a*x + b*y + c*z).subs({x: 0, y: 0, z: 0}), 0)"]),
            lambda: asn("Гурван үл мэдэгдэгчтэй гурван шугаман тэгшитгэлийн системийн тодорхойлогч $D = 0$ бол систем төгсгөлгүй олон шийдтэй байна.", "If the determinant of a system of three linear equations in three unknowns is $D = 0$, the system has infinitely many solutions.", SOM,
                        ("$x + y + z = 1$ тэгшитгэлийг гурван удаа бичвэл төгсгөлгүй олон шийдтэй. Баруун талыг $1$, $2$, $3$ болговол шийдгүй. Хоёуланд $D = 0$.", "Write $x + y + z = 1$ three times and there are infinitely many solutions. Change the right sides to $1$, $2$, $3$ and there is none. In both cases $D = 0$."),
                        ("Зүүн тал нь ижил гурван тэгшитгэл аваад баруун талыг нь өөрчлөөрэй.", "Take three equations with the same left side and change the right sides."),
                        {0: ("$D = 0$ үед систем шийдгүй ч байж болно.", "With $D = 0$ the system may also have no solution."), 2: ("Нэг тэгшитгэлийг гурван удаа бичээд үзээрэй.", "Try writing the same equation three times.")},
                        ["Eq(Matrix([[1, 1, 1], [1, 1, 1], [1, 1, 1]]).det(), 0)", "Ne(2 - 1, 0)"])][i]()


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Зураг, хүснэгтээс систем зохиох", "Building a system from a figure or a table"),
         ("Үл мэдэгдэгч бүрийг нэрлээд, нөхцөл бүрээс нэг тэгшитгэл гаргана. Нөхцөл олон байвал илүүц нь ч бий.", "Name every unknown and turn each condition into one equation. Some conditions may repeat others."),
         ("Сүлжээ, шилжилт, холимог, зүй тогтлыг гурван үл мэдэгдэгчтэй систем болгох.", "Turn a network, a movement, a mixture or a pattern into a system in three unknowns."),
         ("Системийг бодохын өмнө ажиглаарай: бүх тэгшитгэлийг нэмэх, эсвэл нэг үл мэдэгдэгчээр бусдыг илэрхийлэх нь хурдан байж болно.",
          "Look before you eliminate: adding all the equations, or expressing everything with one unknown, may be quicker."))


def net(outer, kind):
    """Joints joined by wires: the inner ones carry x, y, z, the outer ones a number."""
    at = {"x": (-1.7, -1), "y": (0, 1.7), "z": (1.7, -1)} if kind == "tri" else {"x": (-2.6, 0), "y": (0, 0), "z": (2.6, 0)}
    pos = {"tri": {"x": (-4.2, -2.2), "y": (0, 4.2), "z": (4.2, -2.2)}, "path": {"x": (-5.2, 0), "y": (0, 2.4), "z": (5.2, 0)}}[kind]
    pts, objs = {}, []
    for k, p in at.items():
        pts[k + "c"] = p
        pts[k + "o"] = pos[k]
        objs.append(seg(k + "c", k + "o"))
    pairs = ("xy", "yz", "xz") if kind == "tri" else ("xy", "yz")
    objs += [seg(a + "c", b + "c") for a, b in pairs]
    for k in "xyz":
        objs += [circle(k + "c", .72, fill="paper"), circle(k + "c", .72), circle(k + "o", .72, fill="paper", dashed=True), note(k + "c", k), note(k + "o", outer[k])]
    return geo_fig(pts, objs, height=230 if kind == "tri" else 150)


@D.kind("figure", 2, [("tri", (12, 20, 28), "x"), ("path", (12, 32, 28), "y"), ("tri", (30, 6, 18), "y")])
def _(kind, o, ask):
    a, b, c = o
    R = [(3, -1, -1, a), (-1, 3, -1, b), (-1, -1, 3, c)] if kind == "tri" else [(2, -1, 0, a), (-1, 3, -1, b), (0, -1, 2, c)]
    s = solve(R)
    assert all(v.q == 1 for v in s)
    i = "xyz".index(ask)
    oth = [v for j, v in enumerate(s) if j != i]
    if kind == "tri":
        why = (f"Тэгшитгэлүүд: ${eq(R[0])}$, ${eq(R[1])}$, ${eq(R[2])}$. Гурвыг нэмбэл $x + y + z = {sum(o)}$. ${ask}$-тэй тэгшитгэл дээр үүнийг нэмбэл $4{ask} = {o[i]} + {sum(o)} = {o[i] + sum(o)}$, ${ask} = {s[i]}$.",
               f"The equations are ${eq(R[0])}$, ${eq(R[1])}$, ${eq(R[2])}$. Adding all three gives $x + y + z = {sum(o)}$. Add this to the equation of the joint ${ask}$: $4{ask} = {o[i]} + {sum(o)} = {o[i] + sum(o)}$, so ${ask} = {s[i]}$.")
    else:
        why = (f"Тэгшитгэлүүд: ${eq(R[0])}$, ${eq(R[1])}$, ${eq(R[2])}$. $x = \\frac{{{a} + y}}{{2}}$, $z = \\frac{{y + {c}}}{{2}}$ утгыг хоёр дахь тэгшитгэлд орлуулбал $2y = {b + (a + c) // 2}$, $y = {s[1]}$.",
               f"The equations are ${eq(R[0])}$, ${eq(R[1])}$, ${eq(R[2])}$. Put $x = \\frac{{{a} + y}}{{2}}$ and $z = \\frac{{y + {c}}}{{2}}$ into the second one: $2y = {b + (a + c) // 2}$, so $y = {s[1]}$.")
    m = Q(sum(o), 3)
    return P(f"Зурагт утсан торны загварын холбоосуудын температурыг (°C) өгөв. Тасархай дугуйтай холбоосын температур тогтмол. $x$, $y$, $z$ холбоос бүрийн температур түүнтэй утсаар шууд холбогдсон бүх холбоосын температурын арифметик дундажтай тэнцүү. ${ask}$-ийг олоорой.",
             f"The figure shows the temperatures (°C) of the joints in a model of a wire net. The joints with a dashed circle keep a fixed temperature. The temperature of each of the joints $x$, $y$, $z$ equals the mean of the temperatures of all joints joined to it directly by a wire. Find ${ask}$.",
             n(s[i]), [(n(v), "other-unknown", (f"Энэ бол ${k}$. ${ask}$-ийг асуусан.", f"That is ${k}$. The question asks for ${ask}$.")) for k, v in zip([q for q in "xyz" if q != ask], oth) if v != s[i]]
             + [(n(m), "outer-mean", ("Захын гурван холбоосын температурын дунджийг олох нь хангалтгүй. Нөхцөл бүрээс тэгшитгэл бичээрэй.", "The mean of the three outer temperatures is not enough. Write an equation for each joint.")), (n(o[i]), "copied-given", ("Энэ бол хажуугийн холбоосын тогтмол температур.", "That is the fixed temperature of the neighbouring joint."))],
             why, (f"${ask}$ холбоостой хэдэн холбоос шууд холбогдсон бэ? Дунджийн тэгшитгэлийг хуваарьгүй болгож бичээрэй.", f"How many joints are joined directly to ${ask}$? Write the equation of the mean without a fraction."),
             csol(R, s), fig=net(dict(zip("xyz", o)), kind))


def ring(io):
    """A one-way ring A -> B -> C -> A with one side street at each corner; io > 0 cars come in, < 0 go out."""
    P0 = {"A": (-2.3, -1.4), "B": (0, 2.5), "C": (2.3, -1.4)}
    out = {"A": (-5.2, -3), "B": (0, 5.6), "C": (5.2, -3)}
    pts, objs = {}, []
    for k, p in P0.items():
        q = out[k]
        pts[k], pts[k + "o"] = p, q
    sz = .55
    objs += [*garrow(pts, "A", "B", None, sz, color="accent"), *garrow(pts, "B", "C", None, sz, color="accent"), *garrow(pts, "C", "A", None, sz, color="accent")]
    for k in "ABC":
        objs += garrow(pts, *((k + "o", k) if io[k] > 0 else (k, k + "o")), None, sz)
    pts |= {"nx": (-1.9, 1), "ny": (1.9, 1), "nz": (0, -2.1), "ia": (-4.6, -1.55), "ib": (1.05, 4.5), "ic": (4.6, -1.55)}
    objs += [note("nx", "x"), note("ny", "y"), note("nz", "z")] + [note("i" + k.lower(), abs(io[k])) for k in "ABC"]
    return geo_fig(pts, objs, show=list("ABC"), height=250)


@D.kind("figure", 3, [(300, -500, 200), (600, -250, -350), (-400, 700, -300)])
def _(a, b, c):
    assert a + b + c == 0
    # x = z + a, y = x + b, z = y + c
    base = [a, a + b, 0]
    low = max(0, -min(base))
    s = [v + low for v in base]
    tot = sum(s)
    neg = "xyz"[s.index(0)]
    zz = lambda v: "z" if v == 0 else f"z {sg(v)}"
    return P("Зурагт тойрог замыг үзүүлэв. Машинууд тойргоор зөвхөн улбар шар сумны чиглэлд явна. Гурван уулзвар бүрд нэг нэг чиглэлтэй гудамж залгажээ. Сумны дэргэдэх тоо нь цагт өнгөрөх машины тоо. Уулзварт орсон машин бүр гарна. $x + y + z$ хамгийн багадаа хэд байх вэ?",
             "The figure shows a ring road. Cars go round it only in the direction of the orange arrows. At each of the three junctions there is one side street, also one-way. The number beside an arrow is the number of cars per hour. Every car that enters a junction leaves it. What is the least possible value of $x + y + z$?",
             n(tot), [(n(sum(base)) if sum(base) > 0 else n(tot + 300), "negative-flow", ("Аль нэг замд сөрөг тооны машин гарч байна, эсвэл нэг зам хоосон байж болохыг ашиглаагүй байна.", "This makes a flow negative, or it does not use the fact that one road can be empty.")),
                      (n(max(map(abs, (a, b, c)))), "one-flow", ("Энэ бол нэг гудамжны тоо. Тойргийн гурван хэсгийн нийлбэрийг асуусан.", "That is the number of one side street. The sum of the three parts of the ring is asked for.")),
                      (n(sum(map(abs, (a, b, c)))), "streets-added", ("Гудамжны тоонуудыг нэмжээ. $x$, $y$, $z$ бол тойргийн хэсгүүд.", "The side streets were added. $x$, $y$ and $z$ are the parts of the ring.")),
                      (n(tot + 150), "not-least", ("Гурван урсгалыг зэрэг багасгаж болно.", "All three flows can still be made smaller together."))],
             (f"Уулзвар бүрд орох нь гарахтай тэнцүү: $x = {zz(a)}$, $y = {zz(a + b)}$, $z$ чөлөөт үл мэдэгдэгч. Бүгд $0$-ээс багагүй байх тул $z \\ge {low}$. $z = {low}$ үед ${vc(*s)}$, нийлбэр ${tot}$.",
              f"At each junction what enters equals what leaves: $x = {zz(a)}$, $y = {zz(a + b)}$, and $z$ is a free unknown. None of the three may be below $0$, so $z \\ge {low}$. At $z = {low}$ we get ${vc(*s)}$, and the sum is ${tot}$."),
             ("Гурван тэгшитгэлийн нэг нь илүүц. $x$, $y$-ийг $z$-ээр илэрхийлээд, аль нэг хэсэг хоосон байж болохыг бодоорой.", "One of the three equations is redundant. Express $x$ and $y$ with $z$, and remember that a road may be empty."),
             [f"Eq({s[0]}, {s[2]}+({a}))", f"Eq({s[1]}, {s[0]}+({b}))", f"Eq({s[2]}, {s[1]}+({c}))", f"Eq(Min({', '.join(map(str, s))}), 0)", f"Eq({'+'.join(map(str, s))}, {tot})"],
             fig=ring(dict(A=a, B=b, C=c)))


@D.kind("modelling", 3, [(((50, 25, 25), (50, 50, 0), (50, 25, 25)), (60, 40, 20)), (((50, 50, 0), (30, 50, 20), (50, 0, 50)), (50, 50, 20)), (((80, 10, 10), (20, 70, 10), (20, 20, 60)), (100, 60, 40))])
def _(T, s):
    assert all(sum(r) == 100 for r in T) and all(sum(Q(T[i][j] * s[i], 100) for i in range(3)) == s[j] for j in range(3))
    R = [tuple(Q(T[i][j], 100) - int(i == j) for i in range(3)) for j in range(2)] + [(1, 1, 1)]
    assert det(R) != 0
    tb = lambda h: table([h, "$A$", "$B$", "$C$"], [[f"${k}$", *[f"${v}\\%$" for v in r]] for k, r in zip("ABC", T)])
    N = sum(s)
    eA = [T[1][0], T[2][0], 100 - T[0][0]]
    # percent equation for A, divided by the common factor
    g = math.gcd(*eA)
    ea = lf([v // g for v in (eA[2], -eA[0], -eA[1])])
    eB = [T[0][1], T[2][1], 100 - T[1][1]]
    g = math.gcd(*eB)
    eb = lf([-eB[0] // g, eB[2] // g, -eB[1] // g])
    third = Q(N, 3)
    return P(f"Дугуй түрээслэх гурван цэгт нийт ${N}$ дугуй бий. Хүснэгтийн мөр нь өглөө байсан цэгийг, багана нь орой буцаж ирсэн цэгийг заана.{tb('Хаанаас')}Өдөр бүр ингэж шилжсэн ч цэг тус бүрийн дугуйн тоо өдрөөс өдөрт өөрчлөгдсөнгүй. $A$, $B$, $C$ цэгийн дугуйн тоог $(x,\\ y,\\ z)$ хэлбэрээр бичээрэй.",
             f"Three bicycle hire points have ${N}$ bicycles in all. In the table the row is the point where a bicycle was in the morning, the column the point where it came back in the evening.{tb('From')}They move like this every day, and yet the number of bicycles at each point does not change from day to day. Write the numbers of bicycles at $A$, $B$ and $C$ as $(x,\\ y,\\ z)$.",
             tr(s), [(tr((third, third, third)) if third.q == 1 else tr((s[1], s[0], s[2])), "equal-shares", ("Тэнцүү хуваавал дараагийн өглөө тоо өөрчлөгдөнө. Шалгаад үзээрэй.", "With equal shares the numbers change by the next morning. Check it.") if third.q == 1 else ("Ингэж хуваавал дараагийн өглөө тоо өөрчлөгдөнө. Шалгаад үзээрэй.", "With these numbers the points do not have the same numbers the next morning. Check it.")),
                     (tr((T[0][0] * N // 100, T[0][1] * N // 100, T[0][2] * N // 100)), "row-as-answer", ("Зөвхөн $A$ мөрийн хувиар хуваажээ.", "Only the percentages of the row $A$ were used.")),
                     (tr((s[2], s[1], s[0])), "order-swapped"), (tr((s[0] + 10, s[1] - 10, s[2])), "check-sub", ("Нэг өдрийн шилжилтийг тооцвол тоо өөрчлөгдөнө.", "Work out one day of moving: the numbers change."))],
             (f"$A$ цэгээс гарсан, ирсэн дугуй тэнцүү: ${ea} = 0$. $B$ цэгт: ${eb} = 0$. Мөн $x + y + z = {N}$. Бодвол {tr(s)}.",
              f"As many bicycles leave $A$ as arrive there: ${ea} = 0$. For $B$: ${eb} = 0$. Also $x + y + z = {N}$. The solution is {tr(s)}."),
             ("Цэгийн дугуйн тоо өөрчлөгдөхгүй бол тэндээс гарсан ба тэнд ирсэн дугуйн тоо ямар байх вэ?", "If the number at a point does not change, how do the bicycles leaving and arriving compare?"),
             [f"Eq({'+'.join(f'Rational({T[i][j]}, 100)*{s[i]}' for i in range(3))}, {s[j]})" for j in range(3)] + [f"Eq({'+'.join(map(str, s))}, {N})", f"Ne({ms(R)}.det(), 0)"])


@D.kind("modelling", 2, [(((60, 40, 0), (80, 0, 20), (50, 30, 20)), (50, 20, 30)), (((90, 10, 0), (70, 0, 30), (50, 30, 20)), (40, 20, 40)), (((70, 30, 0), (60, 0, 40), (80, 10, 10)), (30, 50, 20))])
def _(T, s):
    mix = [sum(Q(T[i][j] * s[i], 100) for i in range(3)) for j in range(3)]
    assert sum(s) == 100 and all(v.q == 1 for v in mix) and det(T) != 0 and all(sum(r) == 100 for r in T)
    tb = lambda h: table(h, [[f"${k}$", *[f"${v}\\%$" for v in r]] for k, r in zip("PQR", T)])
    R = [tuple(T[i][j] for i in range(3)) + (100 * mix[j],) for j in (1, 2)] + [(1, 1, 1, 100)]
    red = lambda r: tuple(v / math.gcd(*map(int, r)) for v in map(Q, r))
    r1, r2 = red(R[0]), red(R[1])
    return P(f"Гурван хайлшийн найрлага:{tb(['', 'Зэс', 'Цайр', 'Цагаан тугалга'])}Эдгээрийг хольж, ${mix[0]}\\%$ зэс, ${mix[1]}\\%$ цайр, ${mix[2]}\\%$ цагаан тугалгатай $100$ кг шинэ хайлш гаргах хэрэгтэй. $P$, $Q$, $R$ хайлшаас авах килограммыг $(x,\\ y,\\ z)$ хэлбэрээр бичээрэй.",
             f"The composition of three alloys:{tb(['', 'Copper', 'Zinc', 'Tin'])}They are melted together to make $100$ kg of a new alloy with ${mix[0]}\\%$ copper, ${mix[1]}\\%$ zinc and ${mix[2]}\\%$ tin. Write the kilograms of $P$, $Q$ and $R$ that are needed as $(x,\\ y,\\ z)$.",
             tr(s), [(tr(mix), "copied-given", ("Эдгээр нь шинэ хайлшийн найрлагын хувь. Хайлшуудын жинг асуусан.", "These are the percentages of the new alloy. The masses of the three alloys are asked for.")),
                     (tr((s[1], s[0], s[2])), "order-swapped"), (tr((s[0], s[2], s[1])) if s[1] != s[2] else tr((s[2], s[1], s[0])), "order-swapped"), (tr((s[0] + 10, s[1] - 10, s[2])), "check-sub", ("Цайр, цагаан тугалганы жинг шалгаарай.", "Check the masses of zinc and tin."))],
             (f"Цайр: ${eq(r1)}$. Цагаан тугалга: ${eq(r2)}$. Нийт жин: $x + y + z = 100$. Зэсийн тэгшитгэл эдгээрээс гарах тул илүүц. Бодвол {tr(s)}.",
              f"Zinc: ${eq(r1)}$. Tin: ${eq(r2)}$. Total mass: $x + y + z = 100$. The equation for copper follows from these, so it adds nothing. The solution is {tr(s)}."),
             ("Шинэ хайлшид цайр хэдэн кг байх ёстой вэ? Тэр нь аль аль хайлшаас ирэх вэ?", "How many kilograms of zinc must the new alloy contain, and what alloys does it come from?"),
             [f"Eq({'+'.join(f'Rational({T[i][j]}, 100)*{s[i]}' for i in range(3))}, {mix[j]})" for j in range(3)] + [f"Ne({ms(T)}.det(), 0)"])


@D.kind("figure", 2, [(((10, 3, 8), (5, 7, 9), (6, 11, 4)), {(0, 0): "x", (1, 1): "y", (2, 0): "z"}, [(0, 1), (0, 2), (2, 2)]),
                      (((5, 0, 1), (-2, 2, 6), (3, 4, -1)), {(0, 1): "x", (1, 1): "y", (2, 2): "z"}, [(0, 0), (1, 2), (2, 0)]),
                      (((11, 4, 15), (14, 10, 6), (5, 16, 9)), {(0, 2): "x", (1, 0): "y", (2, 1): "z"}, [(0, 0), (0, 1), (2, 2)])])
def _(M, L, G):
    v = sp.symbols("m0:9")
    lines = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)] + [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
    T = sp.Symbol("T")
    so = sp.solve([sum(v[3*i + j] for i, j in l) - T for l in lines] + [v[3*i + j] - M[i][j] for i, j in G], [*v, T], dict=True)[0]
    assert all(so[v[3*i + j]] == M[i][j] for i in range(3) for j in range(3)), "not fixed by the given cells"
    s = [next(M[i][j] for (i, j), c in L.items() if c == k) for k in "xyz"]
    cell = lambda i, j: f"${L[(i, j)]}$" if (i, j) in L else n(M[i][j]) if (i, j) in G else " "
    t = table([cell(0, j) for j in range(3)], [[cell(i, j) for j in range(3)] for i in (1, 2)])
    tot = 3 * M[1][1]
    return P(f"Квадратын мөр бүрийн, багана бүрийн, хоёр диагоналийн тоонуудын нийлбэр бүгд тэнцүү.{t}$x$, $y$, $z$-ийг олж, {X3} хэлбэрээр бичээрэй. Хоосон нүдний тоог бичихгүй.",
             f"In the square the numbers of every row, every column and both diagonals have the same sum.{t}Find $x$, $y$, $z$ and write them as {X3}. The empty cells need not be given.",
             tr(s), [(tr((s[0], s[1] + 1, s[2])), "check-sub", ("Нийлбэрүүд тэнцэхгүй. Хоосон нүднүүдийг бөглөөд мөр, багана, диагональ бүрийг шалгаарай.", "The sums do not agree. Fill in the empty cells and check every row, column and diagonal.")), (tr((s[1], s[0], s[2])), "order-swapped"), (tr((s[0] + 1, s[1], s[2] - 1)), "check-sub", ("Бүх мөр, баганын нийлбэрийг шалгаарай.", "Check the sum of every row and column.")), (tr((s[2], s[1], s[0])), "order-swapped")],
             (f"Мөр, багана, диагональ бүрийн ижил нийлбэрийг $s$ гэе. Дунд мөр, дунд багана, хоёр диагоналийг нэмбэл бүх тоо нэг удаа, төвийнх дөрвөн удаа орно: $4s = 3s + 3c$, $s = 3c$ ($c$ нь төвийн тоо). Үүнийг ашиглан хоосон нүдийг $c$-ээр илэрхийлбэл $c = {M[1][1]}$, $s = {tot}$. Квадрат мөрөөрөө: {', '.join(tr(r) for r in M)}.",
              f"Let $s$ be the common sum. Add the middle row, the middle column and both diagonals: every number is counted once and the centre four times, so $4s = 3s + 3c$ and $s = 3c$, where $c$ is the centre. Express the empty cells with $c$ to get $c = {M[1][1]}$ and $s = {tot}$. The rows of the square are {', '.join(tr(r) for r in M)}."),
             ("Хоосон нүднүүдийг ч үсгээр тэмдэглээд, нийлбэр нь төвийн тооны хэд дахин болохыг эхлээд олоорой.", "Give letters to the empty cells too, and first find how the common sum depends on the centre."),
             [f"Eq({'+'.join(f'({M[i][j]})' for i, j in l)}, {tot})" for l in lines])


@D.kind("multi-step", 3, [("sq", (1, 5, 14), (Q(1, 3), Q(1, 2), Q(1, 6))), ("tri", (1, 4, 10), (Q(1, 6), Q(1, 2), Q(1, 3))), ("rect", (2, 8, 20), (Q(1, 3), 1, Q(2, 3)))])
def _(w, N, s):
    g = {"sq": lambda k: k * k, "tri": lambda k: k * (k + 1) // 2, "rect": lambda k: k * (k + 1)}[w]
    assert [sum(g(i) for i in range(1, m + 1)) for m in (1, 2, 3)] == list(N) and sum(Q(c) * 6 ** (3 - i) for i, c in enumerate(s)) == sum(g(i) for i in range(1, 7))
    d = {"sq": ("дээрээсээ $k$ дахь давхар нь $k \\times k$ бөмбөгтэй", "the $k$-th layer from the top has $k \\times k$ balls"), "tri": ("дээрээсээ $k$ дахь давхар нь $1 + 2 + \\cdots + k$ бөмбөгтэй", "the $k$-th layer from the top has $1 + 2 + \\cdots + k$ balls"), "rect": ("дээрээсээ $k$ дахь давхар нь $k \\times (k + 1)$ бөмбөгтэй", "the $k$-th layer from the top has $k \\times (k + 1)$ balls")}[w]
    t = lambda h, r: table([h, "$1$", "$2$", "$3$"], [[r, *map(n, N)]])
    R = [(m**3, m**2, m, q) for m, q in zip((1, 2, 3), N)]
    r2, r3 = (6, 2, 0, N[1] - 2 * N[0]), (24, 6, 0, N[2] - 3 * N[0])
    return P(f"Бөмбөгөөр овоолго хийхэд {d[0]}.{t('Давхрын тоо $n$', 'Нийт бөмбөг')}$n$ давхар овоолгын бөмбөгний тоог $an^3 + bn^2 + cn$ гэж бичиж болдог. $(a,\\ b,\\ c)$-г олоорой.",
             f"Balls are piled up so that {d[1]}.{t('Number of layers $n$', 'Balls in all')}The number of balls in a pile of $n$ layers can be written as $an^3 + bn^2 + cn$. Find $(a,\\ b,\\ c)$.",
             tr(s), [(tr(s[::-1]), "order-swapped"), (tr((s[0], s[1], s[2] + 1)), "check-sub", ("$n = 1$ үед бөмбөгний тоо таарахгүй байна.", "The number for $n = 1$ does not agree.")), (tr([6 * v for v in s]), "not-divided", ("Коэффициентүүд бүгд $6$ дахин их байна. $n = 1$ үед шалгаарай.", "All the coefficients are $6$ times too large. Check $n = 1$.")), (tr((s[1], s[0], s[2])), "order-swapped")],
             (f"$n = 1, 2, 3$ гэж орлуулбал ${sy(R, 'abc')}$. $R_2 - 2R_1$: ${eq(r2, 'abc')}$. $R_3 - 3R_1$: ${eq(r3, 'abc')}$. Эндээс $6a = {rat(6 * s[0])}$ буюу $a = {rat(s[0])}$, дараа нь $b = {rat(s[1])}$, $c = {rat(s[2])}$.",
              f"Putting in $n = 1, 2, 3$ gives ${sy(R, 'abc')}$. $R_2 - 2R_1$: ${eq(r2, 'abc')}$. $R_3 - 3R_1$: ${eq(r3, 'abc')}$. So $6a = {rat(6 * s[0])}$, that is $a = {rat(s[0])}$, and then $b = {rat(s[1])}$, $c = {rat(s[2])}$."),
             ("Хүснэгтийн багана бүр $a$, $b$, $c$-ийн нэг тэгшитгэл өгнө.", "Each column of the table gives one equation in $a$, $b$, $c$."),
             csol(R, s) + [f"Eq({S(s[0])}*216+{S(s[1])}*36+{S(s[2])}*6, {sum(g(i) for i in range(1, 7))})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Гуравдугаар эрэмбийн тодорхойлогч", "Determinants of three by three matrices"),
          ("Элементийн мөр, баганыг хасахад үлдэх $2 \\times 2$ тодорхойлогч нь түүний минор. Эхний мөрөөр: $\\det A = a_{11}M_{11} - a_{12}M_{12} + a_{13}M_{13}$.", "The minor of an entry is the $2 \\times 2$ determinant left when its row and column are deleted. Along the first row $\\det A = a_{11}M_{11} - a_{12}M_{12} + a_{13}M_{13}$."),
          ("Тодорхойлогчийг аль ч мөр, баганаар задалж, минор ба тэмдгийг зөв ашиглах.", "Expand a determinant along any row or column with the right minors and signs."),
          ("Тэмдэг зүүн дээд булангаас эхэлж $+, -, +$, дараагийн мөрөнд $-, +, -$ гэж ээлжилнэ. Хамгийн олон тэгтэй мөр, баганаар задлаарай.",
           "The signs alternate from the top left corner: $+, -, +$, then $-, +, -$ in the next row. Expand along the row or column with the most zeros."))


def minor(A, i, j):
    return [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]


@E_.kind("direct", 1, [(((0, 3, 0), (4, 6, -2), (5, 8, 1)), "r", 0, 1), (((2, 7, -1), (0, -3, 0), (4, 9, 3)), "r", 1, 1), (((4, 0, 7), (9, -2, 5), (1, 0, 3)), "c", 1, 1)])
def _(A, w, i, j):
    m = minor(A, i, j)
    (a, b), (c, d) = m
    M_ = a * d - b * c
    sgn = (-1) ** (i + j)
    v = sgn * A[i][j] * M_
    assert v == det(A)
    e = A[i][j]
    where = ({"r0": "Эхний мөр", "r1": "Хоёр дахь мөр", "c1": "Хоёр дахь багана"}[w + str(i if w == "r" else j)], {"r0": "The first row", "r1": "The second row", "c1": "The second column"}[w + str(i if w == "r" else j)])
    return P(f"Хамгийн богино замаар бодоорой: $\\det {mat(*A)}$.", f"Work it out in the shortest way: $\\det {mat(*A)}$.",
             n(v), [(n(-v), "minor-sign", ("Элементийн байрны тэмдгийг буруу авчээ.", "The sign that belongs to the place of the entry is wrong.")),
                    (n(sgn * e * (a * d + b * c)), "plus-in-minor", ("Минорыг $ad + bc$ гэж бодсон байна. $ad - bc$ байх ёстой.", "The minor was worked out as $ad + bc$. It should be $ad - bc$.")),
                    (n(M_), "entry-forgotten", ("Минорыг олсон ч элементээр нь үржүүлээгүй байна.", "The minor is right, but it was not multiplied by the entry.")), (n(0), "zeros-kill", ("Хоёр тэг байгаа ч мөр бүхэлдээ тэг биш.", "There are two zeros, but not the whole row is zero."))],
             (f"{where[0]} хоёр тэгтэй тул нэг л гишүүн үлдэнэ: ${'-' if sgn < 0 else ''}{par(e) if sgn < 0 else rat(e)} \\cdot ({d2(a, b, c, d)}) = {'-' if sgn < 0 else ''}{par(e) if sgn < 0 else rat(e)} \\cdot {par(M_)} = {v}$.",
              f"{where[1]} has two zeros, so a single term is left: ${'-' if sgn < 0 else ''}{par(e) if sgn < 0 else rat(e)} \\cdot ({d2(a, b, c, d)}) = {'-' if sgn < 0 else ''}{par(e) if sgn < 0 else rat(e)} \\cdot {par(M_)} = {v}$."),
             ("Хоёр тэгтэй мөр эсвэл баганыг хайгаарай.", "Look for a row or a column with two zeros."),
             [cdet(A, v)])


@E_.kind("stripped-drill", 1, [(((2, 1, -3), (4, 5, 0), (1, 7, 2)), 2, 1), (((3, -2, 1), (6, 0, 4), (-1, 2, 5)), 1, 0), (((1, 4, 2), (3, 2, -5), (8, -1, 0)), 2, 0)])
def _(A, i, j):
    e = A[i][j]
    assert sum(r.count(e) for r in A) == 1
    (a, b), (c, d) = minor(A, i, j)
    M_, sgn = a * d - b * c, (-1) ** (i + j)
    v = sgn * e * M_
    near = [A[r][c_] for r in range(3) for c_ in range(3) if r != i and c_ != j]
    return P(f"${mat(*A)}$ матрицын тодорхойлогчийг ${e}$ гэсэн элемент орсон мөрөөр задлав. Зөвхөн ${e}$ элементээс гарах гишүүнийг тэмдэгтэй нь бодоорой. Тодорхойлогчийг бүтнээр нь бодох хэрэггүй.",
             f"The determinant of ${mat(*A)}$ is expanded along the row that contains the entry ${e}$. Work out only the term that comes from the entry ${e}$, with its sign. The whole determinant is not needed.",
             n(v), [(n(-v), "minor-sign", ("Байрны тэмдгийг алджээ. Тэмдгүүд зүүн дээд булангаас ээлжилнэ.", "The sign of the place is wrong. The signs alternate from the top left corner.")),
                    (n(M_), "entry-forgotten", ("Энэ бол минор өөрөө. Элемент ба тэмдгээр нь үржүүлээгүй байна.", "That is the minor alone. It was not multiplied by the entry and the sign.")),
                    (n(sgn * e * (a * d + b * c)), "plus-in-minor", ("Минорыг $ad + bc$ гэж бодсон байна.", "The minor was worked out as $ad + bc$.")), (n(det(A)), "whole-determinant", ("Энэ бол бүтэн тодорхойлогч. Нэг гишүүнийг асуусан.", "That is the whole determinant. Only one term is asked for."))],
             (f"${i + 1}$-р мөр, ${j + 1}$-р баганыг хасвал минор ${d2(a, b, c, d)} = {M_}$. Энэ байрны тэмдэг ${'+' if sgn > 0 else '-'}$, иймд гишүүн ${'-' if sgn < 0 else ''}{e} \\cdot {par(M_)} = {v}$.",
              f"Deleting row ${i + 1}$ and column ${j + 1}$ leaves the minor ${d2(a, b, c, d)} = {M_}$. The sign of this place is ${'+' if sgn > 0 else '-'}$, so the term is ${'-' if sgn < 0 else ''}{e} \\cdot {par(M_)} = {v}$."),
             (f"${e}$-ийн мөр, баганыг дараад үлдсэн дөрвөн тоог бичээрэй.".replace("$8$-ийн", "$8$-ын").replace("$6$-ийн", "$6$-гийн").replace("$7$-ийн", "$7$-гийн"), f"Cover the row and the column of ${e}$ and write the four numbers that remain."),
             [f"Eq({sgn}*{e}*{ms(minor(A, i, j))}.det(), {v})"])


@E_.kind("reverse", 2, [((2, "k", 3), (5, -2, 4), 4), ((-1, 4, "k"), (3, 2, -5), -3), (("k", 5, -2), (4, 1, -6), 3)])
def _(r, M_, k):
    v = [k if t == "k" else t for t in r]
    D_ = v[0] * M_[0] - v[1] * M_[1] + v[2] * M_[2]
    i = r.index("k")
    allp = Q(D_ - sum(a * b for j, (a, b) in enumerate(zip(v, M_)) if j != i), M_[i])
    sg_ = [1, -1, 1]
    rest = sum(sg_[j] * v[j] * M_[j] for j in range(3) if j != i)
    co = sg_[i] * M_[i]
    t = lambda h: table(["", "$M_{11}$", "$M_{12}$", "$M_{13}$"], [[h, *map(n, M_)]])
    return P(f"$A$ матрицын эхний мөр ${' \\;\\; '.join(map(str, r))}$. Доод хоёр мөр нь бүдгэрсэн боловч эхний мөрийн миноруудыг хүснэгтэд бичжээ.{t('Минор')}$\\det A = {D_}$ бол $k$-г олоорой.",
             f"The first row of a matrix $A$ is ${' \\;\\; '.join(map(str, r))}$. The other two rows can no longer be read, but the minors of the first row are in the table.{t('Minor')}Find $k$ if $\\det A = {D_}$.",
             n(k), [(n(allp), "middle-minus", ("Дунд гишүүний өмнөх хасах тэмдгийг орхижээ.", "The minus sign before the middle term was left out.")), (n(-k), "sign"),
                    (n(D_ - rest), "not-divided", (f"$k$-ийн коэффициент ${co}$-д хуваах үлджээ.", f"It still has to be divided by ${co}$, the coefficient of $k$.")), (n(k + 1), "arith")],
             (f"$\\det A = {par(r[0]) if r[0] != 'k' else 'k'} \\cdot {par(M_[0])} - {par(r[1]) if r[1] != 'k' else 'k'} \\cdot {par(M_[1])} + {par(r[2]) if r[2] != 'k' else 'k'} \\cdot {par(M_[2])}$. Нөхцөлөөс ${co}k {sg(rest)} = {D_}$, $k = {k}$.",
              f"$\\det A = {par(r[0]) if r[0] != 'k' else 'k'} \\cdot {par(M_[0])} - {par(r[1]) if r[1] != 'k' else 'k'} \\cdot {par(M_[1])} + {par(r[2]) if r[2] != 'k' else 'k'} \\cdot {par(M_[2])}$. By the condition ${co}k {sg(rest)} = {D_}$, so $k = {k}$."),
             ("Эхний мөрөөр задлах томьёонд минорыг шууд орлуулна. Гурван гишүүний тэмдгийг санаарай.", "Put the minors straight into the expansion along the first row. Remember the three signs."),
             [f"Eq(({v[0]})*({M_[0]}) - ({v[1]})*({M_[1]}) + ({v[2]})*({M_[2]}), {D_})"])


@E_.kind("find-the-mistake", 2, [(25, 3, 4), (-7, -2, 5), (10, 4, -3)])
def _(N, a, m):
    v = N - 2 * a * m
    return P(f"Баатар $3 \\times 3$ хэмжээстэй матрицын тодорхойлогчийг эхний мөрөөр задлахдаа гурван гишүүнийг бүгдийг нь нэмэх тэмдэгтэй авч ${N}$ гэж олов. Матрицад $a_{{12}} = {a}$, $M_{{12}} = {m}$. Тодорхойлогчийн зөв утгыг олоорой.",
             f"Expanding a $3 \\times 3$ determinant along the first row, Baatar gave all three terms a plus sign and got ${N}$. In the matrix $a_{{12}} = {a}$ and $M_{{12}} = {m}$. Find the correct value of the determinant.",
             n(v), [(n(N - a * m), "subtracted-once", ("Дунд гишүүнийг нэг удаа хасвал тэр зөвхөн алга болно. Дахин нэг удаа хасах хэрэгтэй.", "Taking the middle term away once only removes it. It has to be taken away once more.")),
                    (n(-N), "all-signs", ("Гурван гишүүнээс зөвхөн дундынх нь тэмдэг буруу байсан.", "Only the sign of the middle term was wrong, not all three.")),
                    (n(N + 2 * a * m), "wrong-way", ("Засварыг эсрэг тал руу хийжээ.", "The correction was made in the wrong direction.")), (n(N), "copied-mistake", ("Энэ бол Баатарын буруу хариу.", "That is Baatar's wrong answer."))],
             (f"Дунд гишүүн ${par(a)} \\cdot {par(m)} = {a * m}$. Түүнийг нэмсэн, харин хасах ёстой байсан тул хоёр дахиныг хасна: ${N} - 2 \\cdot {par(a * m)} = {v}$.",
              f"The middle term is ${par(a)} \\cdot {par(m)} = {a * m}$. It was added but should have been subtracted, so twice as much must be taken away: ${N} - 2 \\cdot {par(a * m)} = {v}$."),
             ("Буруу нийлбэр зөв утгаас юугаар ялгаатай вэ?", "By what does the wrong sum differ from the right value?"),
             [f"Eq(solve(t - ({a})*({m}) + ({a})*({m}) + ({a})*({m}) - ({N}), t)[0] - ({a})*({m}), {v})"])


@E_.kind("compare", 2, [((0, 10), (3, 16), Q(-5)), ((1, 6), (4, -3), Q(3)), ((-1, 12), (3, 4), Q(5))])
def _(p, q, z0):
    m = Q(q[1] - p[1], q[0] - p[0])
    assert p[1] + m * (z0 - p[0]) == 0
    b = p[1] - m * p[0]
    t = table(["$x$", n(p[0]), n(q[0])], [["$\\det A$", n(p[1]), n(q[1])]])
    return P(f"$A$ нь $3 \\times 3$ хэмжээстэй матриц. Түүний нэг элемент нь $x$, бусад найм нь тогтмол тоо. Хүснэгтэд $x$-ийн хоёр утганд $\\det A$-г өгөв.{t}$x$-ийн ямар утгад $A$ урвуугүй болох вэ?",
             f"$A$ is a $3 \\times 3$ matrix. One of its entries is $x$ and the other eight are fixed numbers. The table gives $\\det A$ for two values of $x$.{t}For what value of $x$ has $A$ no inverse?",
             n(z0), [(n(b) if b != z0 else n(-z0), "constant-not-zero", ("Энэ бол $x = 0$ үеийн тодорхойлогчийн утга.", "That is the value of the determinant at $x = 0$.") if b != z0 else ("Тэмдэг алдагджээ.", "A sign was lost.")),
                     (n(-z0), "sign", ("Тэгшитгэл бодохдоо тэмдгийг нь алджээ.", "A sign was lost in solving the equation.")), (n(m), "slope", ("Энэ бол $x$ нэгээр өсөхөд тодорхойлогчийн өөрчлөлт.", "That is the change of the determinant when $x$ grows by one.")), (n(q[0]), "copied-given", ("Энэ утгад тодорхойлогч тэг биш гэдэг нь хүснэгтээс харагдана.", "The table shows that the determinant is not zero there."))],
             (f"$x$ орсон мөрөөр задалбал $\\det A = mx + b$ хэлбэртэй шугаман функц гарна. Хүснэгтээс $m = {rat(m)}$, $b = {rat(b)}$. $\\det A = 0$ үед урвуугүй: $x = {rat(z0)}$.",
              f"Expand along the row that contains $x$: $\\det A = mx + b$ is a linear function. The table gives $m = {rat(m)}$ and $b = {rat(b)}$. There is no inverse when $\\det A = 0$, that is $x = {rat(z0)}$."),
             ("$x$ орсон мөрөөр задлахад $x$ хэддүгээр зэрэгтэй орох вэ?", "Expand along the row with $x$. To what power does $x$ appear?"),
             [f"Eq({S(m)}*({p[0]})+({S(b)}), {p[1]})", f"Eq({S(m)}*({q[0]})+({S(b)}), {q[1]})", f"Eq({S(m)}*({S(z0)})+({S(b)}), 0)"])


@E_.kind("figure", 3, [((-3, -1), (4, 1), (1, 5)), ((-2, 4), (3, 2), (-1, -3)), ((-4, 2), (2, -4), (5, 3))])
def _(a, b, c):
    R = [(*p, 1) for p in (a, b, c)]
    v = det(R)
    u, w = (b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1])
    assert v == u[0] * w[1] - u[1] * w[0]
    add = u[0] * w[1] + u[1] * w[0]
    return P("Зурагт $ABC$ гурвалжин өгөв. Матрицын эхний мөр нь $A$ цэгийн $x$ координат, $y$ координат, $1$ гэсэн гурван тоо. Хоёр, гурав дахь мөрийг $B$ ба $C$ цэгээс мөн ингэж бичнэ. Энэ $3 \\times 3$ матрицын тодорхойлогчийг олоорой.",
             "The figure shows the triangle $ABC$. The first row of a matrix is the $x$-coordinate of $A$, its $y$-coordinate and $1$. The second and the third row are made from $B$ and $C$ in the same way. Find the determinant of this $3 \\times 3$ matrix.",
             n(v), [(n(-v), "row-order", ("Мөрүүдийн дараалал $A$, $B$, $C$ байх ёстой. Хоёр мөр солигдвол тэмдэг өөрчлөгдөнө.", "The rows must follow the order $A$, $B$, $C$. Swapping two rows changes the sign.")),
                    (n(Q(v, 2)), "area-given", ("Энэ нь гурвалжны талбайтай холбоотой тоо. Тодорхойлогч үүнээс хоёр дахин их.", "That number belongs to the area of the triangle. The determinant is twice as large.")),
                    (n(add), "plus-in-minor", ("Минорыг $ad + bc$ гэж бодсон байна.", "The minor was worked out as $ad + bc$.")), (n(v + 2), "arith")],
             (f"$A{pt(*a)}$, $B{pt(*b)}$, $C{pt(*c)}$. $R_2 - R_1$, $R_3 - R_1$ хийхэд тодорхойлогч өөрчлөгдөхгүй, мөрүүд ${u[0]} \\;\\; {u[1]} \\;\\; 0$ ба ${w[0]} \\;\\; {w[1]} \\;\\; 0$ болно. Гурав дахь баганаар задалбал ${d2(u[0], u[1], w[0], w[1])} = {v}$. Модуль нь гурвалжны талбайг хоёр дахин авсантай тэнцүү.".replace("Модуль нь", "Абсолют утга нь"),
              f"$A{pt(*a)}$, $B{pt(*b)}$, $C{pt(*c)}$. The operations $R_2 - R_1$ and $R_3 - R_1$ keep the determinant and give the rows ${u[0]} \\;\\; {u[1]} \\;\\; 0$ and ${w[0]} \\;\\; {w[1]} \\;\\; 0$. Expanding along the third column gives ${d2(u[0], u[1], w[0], w[1])} = {v}$. Its absolute value is twice the area of the triangle."),
             ("Гурав дахь багананд хоёр тэг гаргахын тулд эхний мөрийг бусдаас нь хасаарай.", "To get two zeros in the third column, subtract the first row from the other two."),
             [cdet(R, v)], fig=plane(paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тодорхойлогчийн чанар ба геометр утга", "Properties and meaning of the determinant"),
          ("Нэг мөрийн $k$ дахиныг өөр мөрөнд нэмэхэд тодорхойлогч өөрчлөгдөхгүй. Хоёр мөрийг солиход тэмдэг нь эсрэг болж, нэг мөрийг $k$-аар үржүүлэхэд $k$ дахин өөрчлөгдөнө.",
           "Adding $k$ times one row to another keeps the determinant. Swapping two rows changes its sign, and multiplying one row by $k$ multiplies it by $k$."),
          ("Чанаруудыг ашиглан тодорхойлогчийг задлалгүй олох, эзэлхүүнтэй холбох.", "Use the properties to find a determinant without expanding it, and link it to a volume."),
          ("$\\det A = 0$ бол мөрүүдийн нэг нь бусдаасаа гарна. $|\\det A|$ нь мөрүүд нь ирмэг болсон параллелепипедийн эзэлхүүн. Багануудад ижил чанар үйлчилнэ.",
           "If $\\det A = 0$, one of the rows can be made from the others. $|\\det A|$ is the volume of the parallelepiped whose edges are the rows. The same rules hold for columns."))


@F_.kind("figure", 2, [(4, (("swap", 1, 3), ("mul", 2, 3), ("add", 2, 1, -5))), (5, (("mul", 1, 2), ("add", 1, 3, 4), ("mul", 3, -1))), (-6, (("mul", 3, Q(1, 2)), ("swap", 1, 2), ("add", 3, 1, -1)))])
def _(d0, ops):
    d = d0
    st = []
    M_ = sp.Matrix([[d0, 1, 2], [0, 1, 3], [0, 0, 1]])
    for o in ops:
        i = o[1] - 1
        if o[0] == "swap":
            M_ = M_.elementary_row_op("n<->m", row1=i, row2=o[2] - 1)
            d *= -1
        elif o[0] == "mul":
            M_[i, :] = M_[i, :] * o[2]
            d *= o[2]
        else:
            M_[i, :] = M_[i, :] + o[3] * M_[o[2] - 1, :]
        st.append(d)
    assert M_.det() == d
    addk = next(o[3] for o in ops if o[0] == "add")
    mulk = next(o[2] for o in ops if o[0] == "mul")
    t = lambda h: table([h[0], "$1$", "$2$", "$3$"], [[h[1], *[f"${_tex(o)}$" for o in ops]]])
    return P(f"$3 \\times 3$ хэмжээстэй $A$ матрицын $\\det A = {d0}$. Түүн дээр хүснэгтийн үйлдлүүдийг дарааллаар нь хийв.{t(('Алхам', 'Үйлдэл'))}Гарсан матрицын тодорхойлогчийг олоорой.",
             f"For a $3 \\times 3$ matrix $A$, $\\det A = {d0}$. The operations of the table are carried out on it in order.{t(('Step', 'Operation'))}Find the determinant of the matrix that comes out.",
             n(d), [(n(-d), "sign", ("Тэмдгийг өөрчилдөг үйлдлийг дахин шалгаарай.", "Look again at the operation that changes the sign.")), (n(d * addk), "add-as-scale", ("Өөр мөрийн хэдэн дахиныг нэмэхэд тодорхойлогч өөрчлөгдөхгүй.", "Adding a multiple of another row does not change the determinant.")),
                    (n(d0), "nothing-changed", ("Зөвхөн нэмэх үйлдэл тодорхойлогчийг хэвээр үлдээнэ.", "Only the adding operation keeps the determinant.")), (n(d * mulk * mulk), "cubed", ("Зөвхөн нэг мөр үржигдсэн тул нэг л удаа үржинэ.", "Only one row was multiplied, so the factor counts once."))],
             (f"Утга алхам бүрийн дараа: ${rat(st[0])}$, ${rat(st[1])}$, ${rat(st[2])}$. Мөр солих нь тэмдгийг, үржүүлэх нь утгыг өөрчилнө, нэмэх нь юуг ч өөрчлөхгүй.",
              f"The value after each step is ${rat(st[0])}$, ${rat(st[1])}$, ${rat(st[2])}$. A swap changes the sign, multiplying a row changes the value, adding changes nothing."),
             ("Гурван төрлийн үйлдэл тус бүр тодорхойлогчид юу хийдгийг бичээрэй.", "Write down what each of the three kinds of operation does to the determinant."),
             [cdet(M_.tolist(), d)])


MON = [("Да", "Mon"), ("Мя", "Tue"), ("Лх", "Wed"), ("Пү", "Thu"), ("Ба", "Fri"), ("Бя", "Sat"), ("Ня", "Sun")]


@F_.kind("figure", 3, [(3, (2, 2), 35, 1), (9, (0, 2), -28, 2), (1, (1, 1), 56, 3)])
def _(a, pos, D_, wd):
    B0 = [[a + 7 * i + j for j in range(3)] for i in range(3)]
    assert det(B0) == 0 and B0[2][2] <= 31
    i, j = pos
    c = (-1) ** (i + j) * det(minor(B0, i, j))
    k = B0[i][j] + Q(D_, c)
    assert k.q == 1 and 1 <= k <= 31 and k != B0[i][j] and all(k != v for r in B0 for v in r)
    B1 = [list(r) for r in B0]
    B1[i][j] = k
    assert det(B1) == D_
    cell = lambda u, v: "$k$" if (u, v) == pos else n(B0[u][v])
    t = lambda q: table([MON[wd + v][q] for v in range(3)], [[cell(u, v) for v in range(3)] for u in range(3)])
    ok = B0[i][j]
    return P(f"Нэг сарын календарийн хэсгийг $3 \\times 3$ матриц гэж үзье. Нэг өдрийг буруу хэвлэж, оронд нь $k$ тоо гарчээ.{t(0)}Энэ матрицын тодорхойлогч ${D_}$ бол $k$-г олоорой.",
             f"Take a part of a month in a calendar as a $3 \\times 3$ matrix. One day was misprinted and the number $k$ stands in its place.{t(1)}The determinant of this matrix is ${D_}$. Find $k$.",
             n(k), [(n(ok), "correct-day", ("Энэ бол байх ёстой өдөр. Тэр үед тодорхойлогч $0$ байна.", "That is the day that should be there. With it the determinant is $0$.")), (n(2 * ok - k), "sign", ("Зөрүүг эсрэг тал руу нь авчээ.", "The difference was taken the wrong way.")), (n(k + 1), "arith"), (n(k - 1), "arith")],
             (f"Зөв календарьт $R_2 - R_1$ ба $R_3 - R_2$ хоёулаа $7 \\;\\; 7 \\;\\; 7$ тул тодорхойлогч $0$. Байрны тэмдэгтэй минор нь ${rat(c)}$ тул ${ok}$-ын оронд $k$ бичвэл тодорхойлогч ${rat(c)}(k - {ok})$ болно. ${rat(c)}(k - {ok}) = {D_}$, $k = {k}$.".replace(f"${ok}$-ын оронд", f"${ok}$ гэсэн тооны оронд"),
              f"In the correct calendar $R_2 - R_1$ and $R_3 - R_2$ are both $7 \\;\\; 7 \\;\\; 7$, so the determinant is $0$. The minor of this place with its sign is ${rat(c)}$, so putting $k$ in place of ${ok}$ makes the determinant ${rat(c)}(k - {ok})$. From ${rat(c)}(k - {ok}) = {D_}$ we get $k = {k}$."),
             ("Зөв хэвлэсэн календарийн ийм хэсгийн тодорхойлогч хэд вэ? Зэргэлдээ мөрүүдийг хасаж үзээрэй.", "What is the determinant when the calendar is printed correctly? Subtract neighbouring rows."),
             [cdet(B1, D_), cdet(B0, 0)])


@F_.kind("reverse", 2, [(((0, 2, 2), (2, 0, 2), (2, 2, 0)), (-4, 2)), (((0, 1, 3), (1, 0, 3), (1, 3, 0)), (-4, 1, 3)), (((0, -3, -3), (-3, 0, -3), (-3, -3, 0)), (-3, 6))])
def _(A, rt):
    x = sp.Symbol("x")
    p = sp.expand((sp.Matrix(A) + x * sp.eye(3)).det())
    assert sorted(sp.solve(p, x)) == list(rt)
    M_ = [[("x" if i == j else rat(A[i][j])) for j in range(3)] for i in range(3)]
    s = sum(A[0])
    k = lambda *v: "$" + ",\\ ".join(f"x = {rat(q)}" for q in v) + "$"
    oth = [r for r in rt if r != -s]
    fac = f"(x {sg(s)})" + ("".join(f"(x {sg(-r)})" for r in oth) if len(oth) == 2 else f"(x {sg(-oth[0])})^2")
    return P(f"$\\det {mat(*M_)} = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of the equation $\\det {mat(*M_)} = 0$.",
             k(*rt), [(k(*[-r for r in rt][::-1]), "sign", ("Үржигдэхүүн бүрийг тэгтэй тэнцүүлэхдээ тэмдгийг алджээ.", "The signs were lost when the factors were set equal to zero.")), (k(*oth), "one-missing", ("Мөр бүрийн нийлбэр тэг болох $x$-ийг орхижээ.", "The $x$ that makes the sum of every row zero is missing.")), (k(-s), "one-missing", ("Хоёр мөр ижил болох $x$-ийн утга ч шийд болно.", "An $x$ that makes two rows equal is a solution too.")), (k(0), "arith")],
             (f"Мөр бүрийн нийлбэр $x {sg(s)}$. Бүх баганыг эхний баганад нэмж, энэ нийлбэрийг гаргаад мөрүүдийг хасвал тодорхойлогч ${fac}$ болно. Шийд: {k(*rt)}.",
              f"The sum of every row is $x {sg(s)}$. Add all the columns to the first one, take this sum out and subtract the rows: the determinant is ${fac}$. The solutions are {k(*rt)}."),
             ("Мөр бүрийн гурван элементийг нэмээд үзээрэй. Юу ажиглагдаж байна вэ?", "Add the three entries of each row. What do you notice?"),
             [f"Eq(({sp.sstr(p)}).subs(x, {r}), 0)" for r in rt] + [f"Eq((Matrix({[list(r) for r in A]}) + x*eye(3)).det().expand(), {sp.sstr(p)})"])


@F_.kind("figure", 2, [((-2, 5), (3, -5)), ((-4, -3), (2, 3)), ((-1, -4), (2, 5))])
def _(a, b):
    m = Q(b[1] - a[1], b[0] - a[0])
    q = a[1] - m * a[0]
    assert m.q == 1
    k = lambda u, v: f"$y = {lin(u, v)}$"
    x, y = sp.symbols("x y")
    p = sp.expand(sp.Matrix([[x, y, 1], [*a, 1], [*b, 1]]).det())
    assert sp.simplify(p.subs(y, m * x + q)) == 0
    M_ = "\\begin{pmatrix} x & y & 1 \\\\ x_A & y_A & 1 \\\\ x_B & y_B & 1 \\end{pmatrix}"
    return P(f"Зурагт $A(x_A,\\ y_A)$ ба $B(x_B,\\ y_B)$ цэгийг өгөв. $\\det {M_} = 0$ нөхцөлийг хангах бүх $(x,\\ y)$ цэг нэг шулуун үүсгэнэ. Тэр шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"The figure shows the points $A(x_A,\\ y_A)$ and $B(x_B,\\ y_B)$. All the points $(x,\\ y)$ with $\\det {M_} = 0$ form a line. Write the equation of that line in the form $y = mx + b$.",
             k(m, q), [(k(-m, a[1] + m * a[0]), "sign", ("Налалтын тэмдэг буруу байна. $B$ цэгийг орлуулж шалгаарай.", "The sign of the slope is wrong. Put in the point $B$.")), (k(m, -q) if q != 0 else k(m, 1), "sign", ("Сул гишүүн буруу байна. $A$ цэгийг орлуулж шалгаарай.", "The constant is wrong. Put in the point $A$.")), (k(1 / m, a[1] - a[0] / m), "slope-inverted", ("Налалтыг эсрэгээр нь хуваажээ.", "The slope was divided the wrong way round.")), (k(m, q + 1), "arith")],
             (f"$(x,\\ y)$ нь $A$ эсвэл $B$ бол хоёр мөр ижил болж тодорхойлогч $0$ гарна. Тиймээс шулуун $A{pt(*a)}$, $B{pt(*b)}$ цэгийг дайрна: $m = {rat(m)}$, ${k(m, q).strip('$')}$.",
              f"When $(x,\\ y)$ is $A$ or $B$, two rows are equal and the determinant is $0$. So the line passes through $A{pt(*a)}$ and $B{pt(*b)}$: $m = {rat(m)}$ and ${k(m, q).strip('$')}$."),
             ("Тодорхойлогчийг задлахын өмнө бодоорой: ямар хоёр цэг энэ нөхцөлийг шууд хангах вэ?", "Before expanding, think: what two points satisfy the condition at once?"),
             [cdet([(u, m * u + q, 1), (*a, 1), (*b, 1)], 0) for u in (0, 7)],
             fig=plane(points=[(*a, "A"), (*b, "B")]))


@F_.kind("figure", 3, [((2, 1, 0), (0, 3, 1), (1, 0, "k"), 4), ((3, 0, 1), (0, 2, 1), (1, 1, "k"), 4), ((4, 1, 0), (1, 3, 0), (1, 2, "k"), 3)])
def _(a, b, c, k):
    x = sp.Symbol("k")
    p = sp.expand(sp.Matrix([a, b, [*c[:2], x]]).det())
    V = p.subs(x, k)
    al, be = p.coeff(x, 1), p.coeff(x, 0)
    other = Q(-V - be, al)
    assert V > 0 and other < 0
    C_ = (*c[:2], k)
    add = lambda *v: tuple(map(sum, zip(*v)))
    pts = {"A": a, "B": b, "C": C_, "D": add(a, b), "E": add(a, C_), "F": add(b, C_), "G": add(a, b, C_)}

    def ob(_p):
        e = [("O", "A"), ("O", "C"), ("A", "D"), ("A", "E"), ("C", "E"), ("C", "F"), ("E", "G"), ("F", "G"), ("D", "G")]
        return [seg(u, v) for u, v in e] + [seg(u, v, dashed=True) for u, v in (("O", "B"), ("B", "D"), ("B", "F"))]
    tot = pts["G"]
    f = space(pts, (tot[0] + 1, tot[1] + 1, tot[2] + 1), objects=ob, ticks=False, letters="OABC", height=250)
    naive = Q(V, a[0] * b[1])
    return P(f"Параллелепипедийн нэг оройгоос гарсан гурван ирмэг нь $\\overrightarrow{{OA}} = {vc(*a)}$, $\\overrightarrow{{OB}} = {vc(*b)}$, $\\overrightarrow{{OC}} = {vc(*c)}$, энд $k > 0$. Түүний эзэлхүүн ${V}$. $k$-г олоорой.",
             f"The three edges of a parallelepiped from one corner are $\\overrightarrow{{OA}} = {vc(*a)}$, $\\overrightarrow{{OB}} = {vc(*b)}$ and $\\overrightarrow{{OC}} = {vc(*c)}$ with $k > 0$. Its volume is ${V}$. Find $k$.",
             n(k), [(n(naive) if naive != k else n(k + 1), "as-a-box", ("Ирмэгүүд хоорондоо перпендикуляр биш тул тэгш өнцөгт параллелепипедийн томьёо таарахгүй.", "The edges are not perpendicular, so the rule for a rectangular box does not fit.")), (n(other), "negative-k", ("$\\det = -V$ тохиолдол $k > 0$ нөхцөлийг хангахгүй.", "The case $\\det = -V$ does not satisfy $k > 0$.")),
                    (n(Q(V + be, al)) if be else n(k + 2), "sign" if be else "arith"), (n(V - be), "not-divided", (f"$k$-ийн коэффициент ${rat(al)}$-д хуваагаагүй байна.", f"It was not divided by ${rat(al)}$, the coefficient of $k$."))],
             (f"$\\det {mat(a, b, c)} = {rat(al)}k{' ' + sg(be) if be else ''}$. Эзэлхүүн нь тодорхойлогчийн абсолют утга. $k > 0$ үед ${rat(al)}k{' ' + sg(be) if be else ''} = {V}$, $k = {k}$. Нөгөө тэгшитгэл ${rat(al)}k{' ' + sg(be) if be else ''} = -{V}$ сөрөг $k$ өгнө.",
              f"$\\det {mat(a, b, c)} = {rat(al)}k{' ' + sg(be) if be else ''}$. The volume is the absolute value of the determinant. With $k > 0$, ${rat(al)}k{' ' + sg(be) if be else ''} = {V}$ and $k = {k}$. The other equation, ${rat(al)}k{' ' + sg(be) if be else ''} = -{V}$, gives a negative $k$."),
             ("Гурван векторыг матрицын мөр болгож, тодорхойлогчийг $k$-аар илэрхийлээрэй.", "Make the three vectors the rows of a matrix and express its determinant with $k$."),
             [f"Eq(Abs({ms([a, b, C_])}.det()), {V})", f"{S(other)} < 0"], fig=f)


@F_.kind("compare", 2, [(5, 2, 40), (2, -3, -54), (-4, Q(1, 2), Q(-1, 2))])
def _(d, k, v):
    assert d * Q(k) ** 3 == v
    kP = f"({rat(k)}A)" if Q(k).q == 1 else "\\left(\\frac{1}{2}A\\right)"
    cu = "2^3" if k == 2 else f"({k})^3" if Q(k).q == 1 else "\\left(\\frac{1}{2}\\right)^3"
    return P(f"$A$ нь $3 \\times 3$ хэмжээстэй матриц, $\\det A = {d}$. $\\det {kP}$-г олоорой.", f"$A$ is a $3 \\times 3$ matrix with $\\det A = {d}$. Find $\\det {kP}$.",
             n(v), [(n(d * Q(k)), "one-row", ("Энэ нь зөвхөн нэг мөр үржигдэх тохиолдол. Матрицыг үржүүлэхэд гурван мөр бүгд үржигдэнэ.", "That is the case when one row is multiplied. In a multiple of the matrix all three rows are.")), (n(d * Q(k) ** 2), "two-rows", ("$2 \\times 2$ матрицад ийм байна. Энд мөр гурав байна.", "That is so for a $2 \\times 2$ matrix. Here there are three rows.")), (n(d * Q(k) * 3), "times-three", ("Үржигдэхүүн гурван удаа үржигдэнэ, гурваар үржигдэхгүй.", "The factor is used three times; it is not multiplied by three.")), (n(d), "nothing-changed", ("Матриц өөрчлөгдсөн тул тодорхойлогч ч өөрчлөгдөнө.", "The matrix changed, and so does the determinant."))],
             (f"Гурван мөр тус бүр ${rat(k)}$ дахин болсон тул тодорхойлогч ${cu} = {rat(Q(k) ** 3)}$ дахин өөрчлөгдөнө: ${d} \\cdot {br(Q(k) ** 3)} = {rat(v)}$.",
              f"Each of the three rows is multiplied by ${rat(k)}$, so the determinant is multiplied by ${cu} = {rat(Q(k) ** 3)}$: ${d} \\cdot {br(Q(k) ** 3)} = {rat(v)}$."),
             ("Матрицыг тоогоор үржүүлэхэд хэдэн мөр өөрчлөгдөх вэ?", "How many rows change when a matrix is multiplied by a number?"),
             [f"Eq((({S(k)})*{ms([[d, 1, 4], [0, 1, 2], [0, 0, 1]])}).det(), {S(v)})"])


@F_.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    pm = [sp.Matrix(3, 3, v).det() for v in itertools.product((1, -1), repeat=9)] if i == 1 else []
    assert i != 1 or set(pm) == {0, 4, -4}
    sk = "\\begin{pmatrix} 0 & a & b \\\\ -a & 0 & c \\\\ -b & -c & 0 \\end{pmatrix}"
    return [lambda: asn(f"$a$, $b$, $c$ гэсэн тоонуудаар бичсэн ${sk}$ матриц урвуугүй.", f"The matrix ${sk}$ with numbers $a$, $b$, $c$ has no inverse.", ALW,
                        ("Эхний мөрөөр задалбал $0 - a(0 + bc) + b(ac - 0) = -abc + abc = 0$. Тодорхойлогч нь үргэлж $0$ тул урвуу матриц хэзээ ч оршихгүй.", "Expanding along the first row gives $0 - a(0 + bc) + b(ac - 0) = -abc + abc = 0$. The determinant is always $0$, so there is never an inverse."),
                        ("Тодорхойлогчийг $a$, $b$, $c$-ээр бичээрэй.", "Write the determinant with $a$, $b$, $c$."),
                        {1: ("Урвуутай жишээ олохын тулд тодорхойлогч тэгээс ялгаатай байх ёстой. Түүнийг задлаарай.", "For an example with an inverse the determinant must differ from zero. Expand it."), 2: ("$a = b = c = 0$ үед шалгаарай.", "Check $a = b = c = 0$.")},
                        ["Eq(expand(Matrix([[0, a, b], [-a, 0, c], [-b, -c, 0]]).det()), 0)"]),
            lambda: asn("Бүх элемент нь $1$ эсвэл $-1$ байх $3 \\times 3$ хэмжээстэй матрицын тодорхойлогч $2$-той тэнцүү байна.", "The determinant of a $3 \\times 3$ matrix whose entries are all $1$ or $-1$ equals $2$.", NEV,
                        ("Эхний мөрийг нөгөө хоёрт нэмэхэд тэдгээрийн элементүүд $0$, $2$, $-2$ болж, мөр бүрээс $2$ гарна. Тиймээс тодорхойлогч $4$-т хуваагдах бүхэл тоо, $2$ байж чадахгүй.", "Add the first row to the other two. Their entries become $0$, $2$ or $-2$, and a factor $2$ comes out of each. So the determinant is a multiple of $4$ and cannot be $2$."),
                        ("Эхний мөрийг хоёр, гурав дахь мөрөнд нэмээд элементүүдийг нь хараарай.", "Add the first row to the second and the third, and look at their entries."),
                        {0: ("Бүх элемент нь $1$ бол тодорхойлогч $0$ болно.", "If all the entries are $1$, the determinant is $0$."), 1: ("Жишээ олох гэж үзээрэй. Гарсан бүх утга $4$-т хуваагдана.", "Try to find an example. Every value you get is a multiple of $4$.")},
                        ["Eq(Matrix([[1, 1, 1], [1, -1, 1], [1, 1, -1]]).det(), 4)", "Eq(expand(Matrix([[1, 1, 1], [2*a, 2*b, 2*c], [2*x, 2*y, 2*z]]).det() - 4*Matrix([[1, 1, 1], [a, b, c], [x, y, z]]).det()), 0)"]),
            lambda: asn("Яг гурван элемент нь $0$ байх $3 \\times 3$ хэмжээстэй матрицын тодорхойлогч $0$ байна.", "The determinant of a $3 \\times 3$ matrix with exactly three entries equal to $0$ is $0$.", SOM,
                        ("Гурван тэг нэг мөрөнд байвал тодорхойлогч $0$. Харин гурвалжин матрицад диагоналийн доор гурван тэг байгаа ч тодорхойлогч нь диагоналийн үржвэр, тэг биш байж болно.", "If the three zeros fill one row, the determinant is $0$. A triangular matrix also has three zeros below the diagonal, but its determinant is the product of the diagonal and need not be $0$."),
                        ("Гурван тэгийг хоёр өөр байдлаар байрлуулж үзээрэй.", "Place the three zeros in two different ways."),
                        {0: ("Гурвалжин матрицыг бодож үзээрэй.", "Think of a triangular matrix."), 2: ("Бүх тэгийг нэг мөрөнд бичээд үзээрэй.", "Put all the zeros into one row.")},
                        ["Eq(Matrix([[0, 0, 0], [1, 2, 3], [4, 5, 7]]).det(), 0)", "Ne(Matrix([[1, 2, 3], [0, 1, 4], [0, 0, 2]]).det(), 0)"])][i]()


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Гуравдугаар эрэмбийн урвуу матриц", "Inverses of three by three matrices"),
         ("$AA^{-1}$ үржвэр нь нэгж матриц: диагоналийн элементүүд $1$, бусад нь $0$. Урвуу матриц зөвхөн $\\det A \\ne 0$ үед оршино.", "The product $AA^{-1}$ is the identity matrix: $1$ on the diagonal and $0$ elsewhere. The inverse exists only when $\\det A \\ne 0$."),
         ("Урвуу матрицын утгыг ойлгож, түүгээр систем бодох, дутуу элемент олох.", "Know what an inverse does, solve a system with it and find missing entries."),
         ("$AX = B$ бол $X = A^{-1}B$. Хариугаа магадлахдаа хоёр матрицыг үржүүлж нэгж матриц гарч байгааг шалгаарай.",
          "If $AX = B$, then $X = A^{-1}B$. To check an inverse, multiply the two matrices and see whether the identity matrix comes out."))


@G.kind("explain", 1, [(("add", 3, 1, -4),), (("add", 1, 3, 2),), (("mul", 2, 3),)])
def _(o):
    def el(q):
        m = sp.eye(3)
        if q[0] == "add":
            m[q[1] - 1, q[2] - 1] = q[3]
        else:
            m[q[1] - 1, q[1] - 1] = q[2]
        return m
    M_, I_ = el(o), el(_back(o))
    assert M_ * I_ == sp.eye(3)
    k = lambda m: f"${mat(*[tuple(r) for r in m.tolist()])}$"
    if o[0] == "add":
        w = [(k(M_), "same-operation", ("Энэ бол $M$ өөрөө. Тэр үйлдлийг дахин хийхээс биш, буцаахгүй.", "That is $M$ itself. It does the operation again instead of undoing it.")),
             (k(I_.T), "transposed", ("Мөр, баганын байр солигджээ. Энэ матриц өөр мөрийг өөрчилнө.", "Row and column are swapped. This matrix changes another row.")),
             (k(el(("add", o[1], o[2], 1 / Q(-o[3])))), "reciprocal", ("Нэмэхийг буцаахад эсрэг тоог нь нэмнэ, урвуу тоог нь биш.", "Adding is undone by adding the opposite number, not the reciprocal."))]
    else:
        w = [(k(M_), "same-operation", ("Энэ бол $M$ өөрөө. Тэр үйлдлийг дахин хийхээс биш, буцаахгүй.", "That is $M$ itself. It does the operation again instead of undoing it.")),
             (k(el(("mul", o[1], -o[2]))), "opposite", ("Үржүүлэхийг буцаахад хуваана, тэмдгийг нь өөрчлөхгүй.", "Multiplying is undone by dividing, not by changing the sign.")),
             (k(sp.eye(3) / o[2]), "all-rows", ("Зөвхөн нэг мөр өөрчлөгдсөн.", "Only one row was changed."))]
    return P(f"$M$ нь $3 \\times 3$ хэмжээстэй матриц. Ямар ч $3 \\times 3$ хэмжээстэй $A$ матрицын хувьд $MA$ нь $A$ дээр ${_tex(o)}$ үйлдэл хийсэнтэй ижил матриц байна. $M^{{-1}}$ матрицыг бичээрэй.",
             f"$M$ is a $3 \\times 3$ matrix. For every $3 \\times 3$ matrix $A$, the product $MA$ is the matrix that the operation ${_tex(o)}$ makes out of $A$. Write the matrix $M^{{-1}}$.",
             k(I_), w, (f"$M^{{-1}}$ үйлдлийг буцаана: ${_tex(_back(o))}$. Энэ үйлдлийг нэгж матриц дээр хийвэл {k(I_)}.", f"$M^{{-1}}$ undoes the operation, so it does ${_tex(_back(o))}$. Doing this to the identity matrix gives {k(I_)}."),
             ("Урвуу матриц ямар мөрийн үйлдэл хийх ёстой вэ? Түүнийг нэгж матриц дээр хийгээрэй.", "What row operation must the inverse do? Do it to the identity matrix."),
             [f"{ms(M_.tolist())}*{ms(I_.tolist())} == eye(3)"])


@G.kind("reverse", 2, [(((1, 2, 0), (0, 1, 3), (1, 2, 1)), (1, 2), (0, 1)), (((2, 1, 0), (1, 1, 1), (0, 1, 3)), (2, 2), (0, 0)), (((1, 0, -1), (2, 1, 0), (0, 1, 1)), (1, 0), (2, 1))])
def _(A, a, b):
    I_ = sp.Matrix(A).inv()
    p, q = sp.symbols("p q")
    X_, Y_ = sp.Matrix(A), I_.copy()
    X_[a], Y_[b] = p, q
    e = list(X_ * Y_ - sp.eye(3))
    vp, vq = A[a[0]][a[1]], I_[b]
    assert sp.solve(e, [p, q], dict=True) == [{p: vp, q: vq}]
    # a row of A times a column of the inverse with one unknown only
    ep = next((i, j) for i, j in itertools.product(range(3), repeat=2) if (X_ * Y_)[i, j].free_symbols == {p} and (X_ * Y_)[i, j].coeff(p) != 0)
    eq_ = next((i, j) for i, j in itertools.product(range(3), repeat=2) if (X_ * Y_)[i, j].free_symbols == {q})
    sh = lambda m: mat(*[tuple(str(v) if v in (p, q) else v for v in m.row(i)) for i in range(3)])
    ex_ = lambda i, j: " + ".join(f"{par(X_[i, t]) if X_[i, t] not in (p, q) else X_[i, t]} \\cdot {par(Y_[t, j]) if Y_[t, j] not in (p, q) else Y_[t, j]}" for t in range(3)) + f" = {int(i == j)}"
    k = lambda u, v: f"$({rat(u)},\\ {rat(v)})$"
    return P(f"$A = {sh(X_)}$, $A^{{-1}} = {sh(Y_)}$. $(p,\\ q)$-г олоорой.", f"$A = {sh(X_)}$ and $A^{{-1}} = {sh(Y_)}$. Find $(p,\\ q)$.",
             k(vp, vq), [(k(vq, vp), "order-swapped"), (k(vp, -vq), "sign"), (k(-vp, vq), "sign"), (k(vp + 1, vq), "arith"), (k(vp, vq + 1), "arith")],
             (f"$AA^{{-1}}$ нь нэгж матриц. ${ep[0] + 1}$-р мөр ба ${ep[1] + 1}$-р баганаас: ${ex_(*ep)}$, $p = {rat(vp)}$. ${eq_[0] + 1}$-р мөр ба ${eq_[1] + 1}$-р баганаас: ${ex_(*eq_)}$, $q = {rat(vq)}$.",
              f"$AA^{{-1}}$ is the identity matrix. Row ${ep[0] + 1}$ and column ${ep[1] + 1}$ give ${ex_(*ep)}$, so $p = {rat(vp)}$. Row ${eq_[0] + 1}$ and column ${eq_[1] + 1}$ give ${ex_(*eq_)}$, so $q = {rat(vq)}$."),
             ("$A$-ийн нэг мөрийг $A^{-1}$-ийн нэг баганаар үржүүлэхэд $0$ эсвэл $1$ гарна. Нэг л үл мэдэгдэгчтэй байхаар мөр, баганаа аваарай.", "A row of $A$ times a column of $A^{-1}$ gives $0$ or $1$. Take a row and a column with only one unknown in them."),
             [f"{ms(A)}*{ms(I_.tolist())} == eye(3)"])


@G.kind("modelling", 2, [(((1, 1, 2), (0, 1, 1), (1, 1, 3)), (7, 9, 4), 1), (((2, 1, 1), (1, 1, 1), (1, 2, 3)), (8, 6, 5), 2), (((1, 2, 1), (1, 3, 2), (0, 1, 2)), (12, 5, 8), 0)])
def _(A, pr, i):
    I_ = sp.Matrix(A).inv()
    T = [sum(a * b for a, b in zip(r, pr)) for r in A]
    g = [("бууз", "a plate of buuz"), ("цуйван", "a plate of tsuivan"), ("салат", "a salad")]
    r = [int(v) for v in I_.row(i)]
    c = [int(v) for v in I_.col(i)]
    ans = pr[i]
    u = lambda v: (f"${v}$ мянган ₮", f"${v}$ thousand ₮")
    by = sum(a * b for a, b in zip(c, T))
    t = lambda k: table([("Ширээ", "Table")[k], ("Нийт дүн (мянган ₮)", "Bill (thousand ₮)")[k]], [[f"${j + 1}$", n(v)] for j, v in enumerate(T)])
    S_ = lambda q: " + ".join(f"{par(a) if j else rat(a)} \\cdot {b}" for j, (a, b) in enumerate(zip(q, T)))
    N_ = ("буузны", "цуйвангийн", "салатны")[i]
    return P(f"Хоолны газрын гурван ширээний захиалгын порцын тоог $A$ матрицаар бичжээ: мөр нь ширээ, багана нь дарааллаараа бууз, цуйван, салат. $A^{{-1}} = {mat(*[tuple(q) for q in I_.tolist()])}$. Нийт дүнг хүснэгтэд өгөв.{t(0)}Нэг порц {N_} үнийг олоорой.",
             f"The numbers of portions ordered at three tables of a canteen form the matrix $A$: the rows are the tables, the columns are buuz, tsuivan and salad in this order. $A^{{-1}} = {mat(*[tuple(q) for q in I_.tolist()])}$. The bills are in the table.{t(1)}Find the price of {g[i][1].replace('a plate of', 'one portion of').replace('a salad', 'one portion of salad')}.",
             u(ans), [(u(by), "column-used", (f"Урвуу матрицын ${i + 1}$-р баганыг авчээ. Мөрийг нь авна.", f"Column ${i + 1}$ of the inverse was used. It should be the row.")) if by != ans and by > 0 else (u(ans + 1), "arith"),
                      *[(u(pr[j]), "other-row", ("Энэ бол өөр хоолны үнэ. Урвуу матрицын мөр бүр нэг хоолонд харгалзана.", "That is the price of another dish. Each row of the inverse belongs to one dish.")) for j in range(3) if j != i],
                      (u(ans + 2), "arith")],
             (f"$AX = B$ тул $X = A^{{-1}}B$. {N_.capitalize()} үнэд $A^{{-1}}$-ийн ${i + 1}$-р мөр л хэрэгтэй: ${S_(r)} = {ans}$ (мянган ₮).", f"From $AX = B$ we get $X = A^{{-1}}B$. Only row ${i + 1}$ of $A^{{-1}}$ is needed for this price: ${S_(r)} = {ans}$ (thousand ₮)."),
             ("Гурван үнийг бүгдийг нь олох шаардлагагүй. $A^{-1}$-ийн аль мөр хэрэгтэй вэ?", "You need not find all three prices. What row of $A^{-1}$ do you need?"),
             [f"Eq({'+'.join(f'({a})*({b})' for a, b in zip(r, T))}, {ans})", f"{ms(A)}*{ms(I_.tolist())} == eye(3)"])


@G.kind("find-the-mistake", 2, [(((0, 0, 2), (0, 4, 0), (5, 0, 0)),), (((0, 3, 0), (0, 0, -2), (4, 0, 0)),), (((0, 0, -3), (2, 0, 0), (0, 5, 0)),)])
def _(A):
    I_ = sp.Matrix(A).inv()
    f = lambda g_: [[g_(i, j) for j in range(3)] for i in range(3)]
    k = lambda m: f"${mat(*[tuple(r) for r in m])}$"
    bad = f(lambda i, j: 1 / Q(A[i][j]) if A[i][j] else 0)
    tr_ = f(lambda i, j: A[j][i])
    neg = f(lambda i, j: -I_[i, j])
    assert bad != I_.tolist()
    return P(f"$A = {mat(*A)}$ матрицын урвууг Төгөлдөр тэгээс ялгаатай элемент бүрийн оронд урвуу тоог нь бичиж {k(bad)} гэж олжээ. Энэ буруу. $A^{{-1}}$-ийг зөв бичээрэй.",
             f"To find the inverse of $A = {mat(*A)}$, Tuguldur put the reciprocal in place of every non-zero entry and wrote {k(bad)}. This is wrong. Write the correct $A^{{-1}}$.",
             k(I_.tolist()), [(k(bad), "copied-mistake", ("Энэ бол Төгөлдөрийн буруу хариу. $A$-аар үржүүлж шалгаарай.", "That is Tuguldur's wrong answer. Multiply it by $A$ to check.")), (k(tr_), "not-reciprocal", ("Байрлал зөв ч тоонуудын урвууг аваагүй байна.", "The places are right, but the numbers are not reciprocals.")), (k(neg), "sign", ("Тэмдэг буруу байна. Үржвэрийн диагональ дээр $-1$ гарна.", "The signs are wrong. The product has $-1$ on its diagonal."))],
             (f"$A$ матриц $x$, $y$, $z$-ийг үржүүлэхийн зэрэгцээ байрыг нь сольдог. Урвуу нь байрыг буцааж солих ёстой: $i$ мөр, $j$ баганын $a$ элементийн оронд $j$ мөр, $i$ баганад $\\frac{{1}}{{a}}$ бичнэ. Иймд $A^{{-1}} = {mat(*[tuple(r) for r in I_.tolist()])}$.",
              f"$A$ not only multiplies $x$, $y$, $z$ but also changes their places. The inverse must put them back: for an entry $a$ in row $i$, column $j$, write $\\frac{{1}}{{a}}$ in row $j$, column $i$. So $A^{{-1}} = {mat(*[tuple(r) for r in I_.tolist()])}$."),
             ("$AX = B$ системийг гурван тэгшитгэлээр бичээд $x$, $y$, $z$-ийг $B$-ийн элементүүдээр илэрхийлээрэй.", "Write $AX = B$ as three equations and express $x$, $y$, $z$ with the entries of $B$."),
             [f"{ms(A)}*{ms(I_.tolist())} == eye(3)", f"Ne({ms(A)}*{ms(bad)}, eye(3))"])


@G.kind("multi-step", 3, [(((1, 1, 0), (0, 2, 1), (1, 0, 2)), (2, -1, 1)), (((2, 1, 1), (0, 1, 2), (1, 0, 1)), (1, 3, -1)), (((1, 2, 0), (1, 0, -1), (0, 1, 2)), (3, 1, -2))])
def _(A, s):
    m = det(A)
    sgn = 1 if m > 0 else -1
    B_ = sp.Matrix(A).adjugate() * sgn
    m = abs(m)
    assert m > 1 and sp.Matrix(A) * B_ == m * sp.eye(3)
    C_ = [sum(a * b for a, b in zip(r, s)) for r in A]
    raw = tuple(B_ * sp.Matrix(C_))
    tw = tuple(B_.T * sp.Matrix(C_) / m)
    return P(f"$A$ ба $B = {mat(*[tuple(r) for r in B_.tolist()])}$ матрицын үржвэр $AB = {mat((m, 0, 0), (0, m, 0), (0, 0, m))}$. $A$-г олохгүйгээр $A {mat(('x',), ('y',), ('z',))} = {mat(*[(v,) for v in C_])}$ системийг бодоорой. {AS3[0]}",
             f"The product of $A$ and $B = {mat(*[tuple(r) for r in B_.tolist()])}$ is $AB = {mat((m, 0, 0), (0, m, 0), (0, 0, m))}$. Solve the system $A {mat(('x',), ('y',), ('z',))} = {mat(*[(v,) for v in C_])}$ without finding $A$. {AS3[1]}",
             tr(s), [(tr(raw), "not-divided", (f"$B$ бол $A^{{-1}}$ биш, түүний ${m}$ дахин. Хуваах үлджээ.", f"$B$ is not $A^{{-1}}$ but ${m}$ times it. The division is still missing.")), (tr(tw) if tw != tuple(s) else tr([-v for v in s]), "columns-used", ("$B$-ийн мөрийн оронд баганыг нь ашигласан байна.", "The columns of $B$ were used instead of its rows.")), (tr([v * m * m for v in s]), "multiplied", (f"${m}$-д хуваахын оронд үржүүлжээ.", f"It was multiplied by ${m}$ instead of divided.")), (tr([-v for v in s]), "sign")],
             (f"$AB$ нь нэгж матрицын ${m}$ дахин тул $A^{{-1}} = \\frac{{1}}{{{m}}}B$. $B {mat(*[(v,) for v in C_])} = {mat(*[(v,) for v in raw])}$. ${m}$-д хуваавал {tr(s)}.",
              f"$AB$ is ${m}$ times the identity matrix, so $A^{{-1}} = \\frac{{1}}{{{m}}}B$. $B {mat(*[(v,) for v in C_])} = {mat(*[(v,) for v in raw])}$, and dividing by ${m}$ gives {tr(s)}."),
             ("$B$-г ямар тоонд хуваавал $A$-ийн урвуу болох вэ?", "By what number must $B$ be divided to become the inverse of $A$?"),
             [f"{ms(A)}*{ms(B_.tolist())} == {m}*eye(3)"] + [f"Eq({'+'.join(f'({a})*({b})' for a, b in zip(B_.row(i), C_))}, {m}*({s[i]}))" for i in range(3)])


@G.kind("reverse", 3, [(1, 3, 1, 1, "2"), (2, 2, 5, 1, "3"), (2, 1, 3, 1, "\\sqrt{5}")])
def _(a, b, c, d, r):
    x = sp.Symbol("k")
    M_ = [[x, a, 0], [b, x, c], [0, d, x]]
    p = sp.expand(sp.Matrix(M_).det())
    q = a * b + c * d
    assert p == x**3 - q * x and sp.latex(sp.sqrt(q)).replace(" ", "") == r.replace(" ", "")
    key = f"$k = -{r},\\ k = 0,\\ k = {r}$"
    return P(f"$k$-ийн ямар утгуудад ${mat(('k', a, 0), (b, 'k', c), (0, d, 'k'))}$ матриц урвуугүй вэ? Бүх утгыг бичээрэй.", f"For what values of $k$ does the matrix ${mat(('k', a, 0), (b, 'k', c), (0, d, 'k'))}$ have no inverse? Write all of them.",
             key, [(f"$k = -{r},\\ k = {r}$", "divided-by-k", ("$k$-д хуваахад $k = 0$ шийд алдагдана.", "Dividing by $k$ loses the solution $k = 0$.")), (f"$k = 0,\\ k = {r}$", "one-missing", ("Сөрөг шийдийг орхижээ.", "The negative solution is missing.")), (f"$k = 0,\\ k = {q}$", "no-root", (f"$k^2 = {q}$ тэгшитгэлээс язгуур гаргаагүй байна.", f"The root was not taken in $k^2 = {q}$."))],
             (f"Эхний мөрөөр задалбал $k(k^2 - {c * d}) - {'' if a == 1 else str(a) + ' \\cdot '}{b}k = k^3 - {q}k = k(k^2 - {q})$. Энэ нь $k = 0$ ба $k^2 = {q}$ үед тэг болно.",
              f"Expanding along the first row gives $k(k^2 - {c * d}) - {'' if a == 1 else str(a) + ' \\cdot '}{b}k = k^3 - {q}k = k(k^2 - {q})$. This is zero when $k = 0$ and when $k^2 = {q}$."),
             ("Тодорхойлогчийг $k$-аар бичээд үржигдэхүүн болгон задлаарай.", "Write the determinant with $k$ and factor it."),
             [f"Eq(expand(Matrix([[k, {a}, 0], [{b}, k, {c}], [0, {d}, k]]).det().subs(k, {v})), 0)" for v in (0, f"sqrt({q})", f"-sqrt({q})")])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Крамерын дүрэм ба параметр", "Cramer's rule and parameters"),
         ("$x = \\frac{D_x}{D}$, $y = \\frac{D_y}{D}$, $z = \\frac{D_z}{D}$, $D \\ne 0$. $D_x$-д $x$-ийн баганыг сул гишүүдийн баганаар солино.", "$x = \\frac{D_x}{D}$, $y = \\frac{D_y}{D}$, $z = \\frac{D_z}{D}$ when $D \\ne 0$. In $D_x$ the column of $x$ is replaced by the constants."),
         ("Нэг үл мэдэгдэгчийг тусад нь олох, шийд сул гишүүн ба параметрээс хэрхэн хамаарахыг тогтоох.", "Find one unknown alone and see how the solution depends on the constants and on a parameter."),
         ("$D = 0$ үед дүрэм хэрэглэгдэхгүй: хасалтаар шийдгүй, төгсгөлгүй олон шийдтэйг ялгаарай.", "When $D = 0$ the rule cannot be used: decide between no solution and infinitely many by elimination."))


@H.kind("reverse", 1, [((3, -2, 4), 4, 0), ((-2, 5, 3), -3, 1), ((Q(1, 2), -3, 2), 6, 2)])
def _(s, D_, i):
    ds = [D_ * Q(v) for v in s]
    nm = ["$D_x$", "$D_y$", "$D_z$"]
    oth = [j for j in range(3) if j != i]
    t = table(["$D$", *nm], [["$?$", *[n(ds[j]) if j == i else "$?$" for j in range(3)]]])
    nd = ["D_x", "D_y", "D_z"]
    k = lambda *v: tr(v)
    ob = [ds[j] for j in oth]
    return P(f"Системийн шийд {tr(s)}. Крамерын дүрмийн дөрвөн тодорхойлогчоос зөвхөн нэг нь мэдэгдэж байна.{t}$(D,\\ {nd[oth[0]]},\\ {nd[oth[1]]})$-ийг олоорой.",
             f"The solution of a system is {tr(s)}. Only one of the four determinants of Cramer's rule is known.{t}Find $(D,\\ {nd[oth[0]]},\\ {nd[oth[1]]})$.",
             k(D_, *ob), [(k(D_, *ob[::-1]), "order-swapped", ("Сүүлийн хоёр тодорхойлогчийн байр солигджээ.", "The last two determinants are swapped.")), (k(ds[i] * s[i], *[ds[i] * s[i] * s[j] for j in oth]), "multiplied", (f"$D$-г олохдоо ${nd[i]}$-{"г" if i == 1 else "ийг"} үл мэдэгдэгчийн утгаар хуваах ёстой, үржүүлэхгүй.", f"To find $D$, divide ${nd[i]}$ by the value of the unknown instead of multiplying.")),
                          (k(D_, *[s[j] for j in oth]), "copied-given", ("Эдгээр нь үл мэдэгдэгчдийн утга, тодорхойлогч биш.", "Those are the values of the unknowns, not the determinants.")), (k(-D_, *[-v for v in ob]), "sign")],
             (f"$D = \\frac{{{rat(ds[i])}}}{{{rat(s[i])}}} = {D_}$. Дараа нь ${nd[oth[0]]} = {par(s[oth[0]])} \\cdot {par(D_)} = {rat(ob[0])}$, ${nd[oth[1]]} = {par(s[oth[1]])} \\cdot {par(D_)} = {rat(ob[1])}$.",
              f"$D = \\frac{{{rat(ds[i])}}}{{{rat(s[i])}}} = {D_}$. Then ${nd[oth[0]]} = {par(s[oth[0]])} \\cdot {par(D_)} = {rat(ob[0])}$ and ${nd[oth[1]]} = {par(s[oth[1]])} \\cdot {par(D_)} = {rat(ob[1])}$."),
             ("Мэдэгдэж байгаа тодорхойлогч ба түүнд харгалзах үл мэдэгдэгчээс $D$-г эхлээд олоорой.", "First find $D$ from the known determinant and the unknown it belongs to."),
             [f"Eq({S(ds[j])}/({D_}), {S(s[j])})" for j in range(3)])


@H.kind("compare", 2, [(((17, 5, 29), (23, -8, 6), (31, 14, -11)), (1, 0, 1)), (((13, 38, 7), (-9, 21, 16), (25, 44, 19)), (-1, 1, 0)), (((41, 12, -15), (18, 37, 22), (-7, 26, 33)), (0, 0, -2))])
def _(A, s):
    R = full(A, s)
    assert solve(R) == tuple(s)
    d = {(1, 0, 1): ("$x$ ба $z$-ийн баганын нийлбэр", "the sum of the columns of $x$ and $z$"), (-1, 1, 0): ("$y$-ийн баганаас $x$-ийн баганыг хассантай тэнцүү", "the column of $y$ minus the column of $x$"), (0, 0, -2): ("$z$-ийн баганыг $-2$-оор үржүүлсэнтэй тэнцүү", "$-2$ times the column of $z$")}[s]
    one = [int(v != 0) for v in s]
    return P(f"$D \\ne 0$ гэдэг нь мэдэгдэж байгаа. Урт тооцоо хийлгүйгээр системийг бодоорой: ${sy(R)}$ {AS3[0]}", f"It is known that $D \\ne 0$. Solve the system without a long calculation: ${sy(R)}$ {AS3[1]}",
             tr(s), [(tr([-v for v in s]), "sign", ("Сул гишүүдийн багана эсрэг тэмдэгтэй гарна. Орлуулж шалгаарай.", "This gives the constants with the opposite sign. Put it back and check.")), (tr((s[2], s[0], s[1])) if s != (0, 0, -2) else tr((-2, 0, 0)), "wrong-column", ("Баганууд андуурагджээ. Багана бүр өөрийн үл мэдэгдэгчтэй.", "The columns are mixed up. Each column belongs to its own unknown.")), (tr((1, 1, 1)), "guess", ("Энэ нь сул гишүүд гурван баганын нийлбэр байх үед зөв байх байсан.", "That would be right if the constants were the sum of all three columns.")), (tr((0, 0, 0)), "check-sub")],
             (f"Сул гишүүдийн багана нь {d[0]}. Тиймээс {tr(s)} системийг хангана. $D \\ne 0$ тул өөр шийд байхгүй.", f"The column of constants is {d[1]}. So {tr(s)} satisfies the system, and since $D \\ne 0$ there is no other solution."),
             ("Сул гишүүдийн баганыг коэффициентүүдийн багануудтай жишээрэй.", "Compare the column of constants with the columns of the coefficients."),
             csol(R, s))


@H.kind("find-the-mistake", 2, [("sign", (2, -1, 3), (-2, 1, -3)), ("right", (6, -2, 4), (3, -1, 2)), ("left", (1, -2, 5), (3, -6, 15))])
def _(w, got, s):
    st = {"sign": ("Систем $a_1x + b_1y + c_1z + d_1 = 0$ хэлбэртэй гурван тэгшитгэлээр өгөгджээ. Номин $d_1$, $d_2$, $d_3$-ыг тэмдгийг нь өөрчлөлгүй сул гишүүдийн баганад бичээд, цааш алдаагүй бодож",
                   "A system is given by three equations of the form $a_1x + b_1y + c_1z + d_1 = 0$. Nomin wrote $d_1$, $d_2$, $d_3$ into the column of constants without changing their signs. After that she made no mistake and got"),
          "right": ("Номин гурван тэгшитгэл бүрийг $2$-оор үржүүлэх гэж байгаад зөвхөн баруун талын тоонуудыг үржүүлжээ. Цааш алдаагүй бодож", "Nomin wanted to multiply each of the three equations of a system by $2$, but she multiplied only the right sides. After that she made no mistake and got"),
          "left": ("Номин гурван тэгшитгэл бүрийг $3$-аар үржүүлэх гэж байгаад зөвхөн зүүн талыг үржүүлжээ. Цааш алдаагүй бодож", "Nomin wanted to multiply each of the three equations of a system by $3$, but she multiplied only the left sides. After that she made no mistake and got")}[w]
    why = {"sign": ("Сул гишүүд бүгд эсрэг тэмдэгтэй болсон тул $D_x$, $D_y$, $D_z$ бүгд тэмдгээ сольж, $D$ хэвээр үлдэнэ. Зөв шийд бүх координатаараа эсрэг тэмдэгтэй", "All the constants got the opposite sign, so $D_x$, $D_y$, $D_z$ change sign while $D$ stays. The correct solution has the opposite sign in every coordinate"),
           "right": ("Сул гишүүд $2$ дахин их болоход $D_x$, $D_y$, $D_z$ бүгд $2$ дахин өсөж, $D$ хэвээр үлдэнэ. Зөв шийд $2$ дахин бага", "With the constants doubled, $D_x$, $D_y$, $D_z$ are all doubled while $D$ stays. The correct solution is half as large"),
           "left": ("Зүүн тал $3$ дахин их бол $AX = B$-ийн оронд $3AX = B$ бодсон болно. Тиймээс түүний шийд зөв шийдээс $3$ дахин бага", "With the left sides tripled she solved $3AX = B$ instead of $AX = B$. So her solution is one third of the correct one")}[w]
    F3 = {"sign": -1, "right": 2, "left": Q(1, 3)}[w]
    assert all(Q(a) == F3 * b for a, b in zip(got, s))
    A = ((1, 2, 1), (0, 1, 3), (2, 0, 1))
    R = full(A, s)
    L_ = {"sign": 1, "right": 1, "left": 3}[w]
    c = {"sign": -1, "right": 2, "left": 1}[w]
    alt = {"sign": [(got, "copied-mistake"), ((got[0], -got[1], got[2]), "one-only"), ([2 * v for v in got], "scaled")], "right": [(got, "copied-mistake"), ([2 * v for v in got], "scaled"), ([v - 2 for v in got], "shifted")], "left": [(got, "copied-mistake"), ([Q(v, 3) for v in got], "scaled"), ([v + 3 for v in got], "shifted")]}[w]
    fb = {"copied-mistake": ("Энэ бол Номингийн олсон буруу шийд.", "That is Nomin's wrong solution."), "one-only": ("Бүх гурван утга ижил аргаар өөрчлөгдөнө.", "All three values change in the same way."), "scaled": ("Засварыг буруу тийш эсвэл буруу хэмжээгээр хийжээ.", "The correction goes the wrong way or by the wrong amount."), "shifted": ("Шийд нэмэх, хасахаар биш, үржих, хуваахаар өөрчлөгдөнө.", "The solution changes by multiplying or dividing, not by adding.")}
    return P(f"{st[0]} {tr(got)} гэж олов. Анхны системийн $D \\ne 0$. Зөв шийдийг {X3} хэлбэрээр бичээрэй.", f"{st[1]} {tr(got)}. The original system has $D \\ne 0$. Write its correct solution as {X3}.",
             tr(s), [(tr(v), t, fb[t]) for v, t in alt], (f"{why[0]}: {tr(s)}.", f"{why[1]}: {tr(s)}."),
             ("Алдаа нь $D$, $D_x$, $D_y$, $D_z$-ийн алийг хэрхэн өөрчилсөн бэ?", "How did the slip change $D$, $D_x$, $D_y$ and $D_z$?"),
             [f"Eq({L_}*({'+'.join(f'({a})*({S(b)})' for a, b in zip(r[:3], got))}), {c}*({S(r[3])}))" for r in R] + csol(R, s)[:3])


@H.kind("multi-step", 2, [((("x + y = k", "y + z = 8", "x + z = 6"), ((1, 1, 0, "k"), (0, 1, 1, 8), (1, 0, 1, 6)), ("\\frac{k - 2}{2}", "\\frac{k + 2}{2}", "\\frac{14 - k}{2}"), 0)),
                          ((("x + y + z = 12", "y - x = k", "z - y = 1"), ((1, 1, 1, 12), (-1, 1, 0, "k"), (0, -1, 1, 1)), ("\\frac{11 - 2k}{3}", "\\frac{k + 11}{3}", "\\frac{k + 14}{3}"), 1)),
                          ((("x + y + z = 10", "x - y = 3", "x + 2z = k"), ((1, 1, 1, 10), (1, -1, 0, 3), (1, 0, 2, "k")), ("\\frac{26 - k}{3}", "\\frac{17 - k}{3}", "\\frac{2k - 13}{3}"), 1))])
def _(show, rows, tex, drop):
    """How many integers k make all three unknowns positive; drop is the condition forgotten in one wrong answer."""
    k = sp.Symbol("k")
    s = solve([[k if v == "k" else v for v in r] for r in rows])
    assert all(sp.simplify(v - lin_k(u)) == 0 for v, u in zip(s, tex))
    R = [sp.Integer(v) for v in range(-60, 61)]
    val = {v: [e.subs(k, v) for e in s] for v in R}
    key = [v for v in R if min(val[v]) > 0]
    ends = [v for v in R if min(val[v]) >= 0]
    whole = [v for v in key if all(e.is_integer for e in val[v])]
    loose = [v for v in R if all(e > 0 for i, e in enumerate(val[v]) if i != drop)]
    assert key == list(range(int(key[0]), int(key[-1]) + 1)) and -50 < loose[0] and loose[-1] < 50
    assert len({len(key), len(ends), len(whole), len(loose)}) == 4
    cuts = [sp.solve(e, k)[0] for e in s]
    lo = max(c for c, e in zip(cuts, s) if e.diff(k) > 0)
    hi = min(c for c, e in zip(cuts, s) if e.diff(k) < 0)
    iv = f"${rat(Q(str(lo)))} < k < {rat(Q(str(hi)))}$"
    f = "\\begin{cases} " + " \\\\ ".join(show) + " \\end{cases}"
    sol = f"$x = {tex[0]}$, $y = {tex[1]}$, $z = {tex[2]}$"
    u = "xyz"[drop]
    return P(f"${f}$ системийн шийдийн $x$, $y$, $z$ гурвуулаа эерэг байх хэдэн бүхэл тоо $k$ байдаг вэ? $x$, $y$, $z$ бүхэл байх албагүй.",
             f"For how many integers $k$ are $x$, $y$ and $z$ all positive in the solution of the system ${f}$? The numbers $x$, $y$, $z$ need not be integers.",
             n(len(key)), [(n(len(ends)), "end-included", ("Завсрын захын $k$-г ч тоолжээ. Тэнд үл мэдэгдэгчдийн нэг нь $0$ болно, эерэг биш.", "An end of the interval was counted too. There one of the unknowns is $0$, which is not positive.")),
                           (n(len(whole)), "integers-only", ("Зөвхөн $x$, $y$, $z$ нь бүхэл гарах $k$-г тоолжээ. Тийм нөхцөл байхгүй.", "Only the values of $k$ with integer $x$, $y$, $z$ were counted. There is no such condition.")),
                           (n(len(loose)), "condition-forgotten", (f"${u} > 0$ нөхцөлийг ашиглаагүй байна.", f"The condition ${u} > 0$ was not used."))],
             (f"Шийдийг $k$-аар илэрхийлбэл {sol}. Гурвуулаа эерэг байх нөхцөл нь {iv}. Энэ завсарт {W(key[0], 'abl')} ${key[-1]}$ хүртэл ${len(key)}$ бүхэл тоо бий.",
              f"In terms of $k$ the solution is {sol}. All three are positive when {iv}. This interval holds ${len(key)}$ integers, from ${key[0]}$ to ${key[-1]}$."),
             ("$x$, $y$, $z$-ийг $k$-аар илэрхийлээд гурван тэнцэтгэл биш бичээрэй.", "Express $x$, $y$ and $z$ with $k$ and write three inequalities."),
             [f"Eq({ms([r[:3] for r in rows])}*Matrix([{', '.join(sp.sstr(e) for e in s)}]), Matrix([{', '.join(str(r[3]) for r in rows)}]))", f"Eq({len(key)}, {key[-1]} - ({key[0]}) + 1)"])


@H.kind("figure", 3, [((1, 1), (-1, 3), 1, 1), ((1, -2), (2, -1), -1, 1), ((1, -1), (1, 1), 2, 3)])
def _(d, e, x0, k):
    # D = d0 k + d1, D_x = e0 k + e1
    f, g = (lambda t: d[0] * t + d[1]), (lambda t: e[0] * t + e[1])
    assert g(k) == x0 * f(k) and f(k) != 0
    z, zx = Q(-d[1], d[0]), Q(-e[1], e[0])
    ln = lambda h: next(iter(curve(h, (-6, 6), (-6, 6), 24)))
    ends = lambda h: [ln(h)[0], ln(h)[-1]]
    w = [(n(z), "d-zero", ("Энэ утганд $D = 0$ тул Крамерын дүрэм хэрэглэгдэхгүй.", "Here $D = 0$, so Cramer's rule cannot be used.")), (n(zx), "dx-zero", ("Энэ утганд $D_x = 0$ тул $x = 0$.", "Here $D_x = 0$, so $x = 0$.")), (n(f(k)) if f(k) != k else n(k + 2), "value-given", ("Энэ нь хэрэгтэй $k$ биш. $D$ ба $D_x$-ийн утгыг уншиж харьцаагаар нь шалгаарай.", "That is not the $k$ wanted. Read $D$ and $D_x$ there and check their quotient.")), (n(-k), "sign"), (n(k + 4), "arith")]
    rel = {1: ("$D_x = D$, өөрөөр хэлбэл хоёр шулуун огтлолцоно", "$D_x = D$, where the two lines meet"), -1: ("$D_x = -D$, өөрөөр хэлбэл хоёр шулууны өндөр эсрэг тоонууд байна", "$D_x = -D$, where the heights of the two lines are opposite numbers"), 2: ("$D_x = 2D$, өөрөөр хэлбэл улбар шар шулууны өндөр хоёр дахин их байна", "$D_x = 2D$, where the orange line is twice as high as the blue one")}[x0]
    return P(f"Системийн коэффициентүүд $k$ параметрээс хамаарна. Зурагт $D$-г цэнхэр, $D_x$-ийг улбар шар шулуунаар $k$-аас хамааруулан дүрслэв. $k$-ийн ямар утгад $x = {x0}$ байх вэ?", f"The coefficients of a system depend on a parameter $k$. The figure shows $D$ (blue) and $D_x$ (orange) as functions of $k$. For what value of $k$ is $x = {x0}$?",
             n(k), w, (f"$x = \\frac{{D_x}}{{D}} = {x0}$ нөхцөл нь {rel[0]}. Зургаас $k = {k}$ үед $D = {f(k)}$, $D_x = {g(k)}$.", f"The condition $x = \\frac{{D_x}}{{D}} = {x0}$ means {rel[1]}. In the figure at $k = {k}$ we read $D = {f(k)}$ and $D_x = {g(k)}$."),
             ("Крамерын дүрмээр $x$-ийг бичээд $D$ ба $D_x$ хэрхэн холбогдохыг олоорой.", "Write $x$ with Cramer's rule and see how $D$ and $D_x$ must be related."),
             [f"Eq(solve(({e[0]}*k+({e[1]})) - ({x0})*({d[0]}*k+({d[1]})), k)[0], {k})", f"Ne({f(k)}, 0)"],
             fig=plane(paths=[ends(g), ends(f)], blue=[1], xLabel="k", yLabel=""))


@H.kind("reverse", 3, [(2, 1, 1, 1), (3, 2, -1, 1), (1, 3, -1, 2)])
def _(m, e, u, p):
    """x+y+z = p; x+2y+kz = p+e; x+ky+(1+m^2)z = p + u m e: (m^2 - w^2) z = e(u m - w) with w = k - 1."""
    k = sp.Symbol("k")
    R = ["x + y + z = %d" % p, "x + 2y + kz = %d" % (p + e), f"x + ky + {1 + m * m}z = {p + u * m * e}"]
    inf, none = 1 + u * m, 1 - u * m
    A = lambda v: sp.Matrix([[1, 1, 1], [1, 2, v], [1, v, 1 + m * m]])
    b = sp.Matrix([p, p + e, p + u * m * e])
    assert sp.solve(A(k).det(), k) and set(sp.solve(A(k).det(), k)) == {inf, none}
    assert sp.Matrix.hstack(A(inf), b).rank() == 2 and sp.Matrix.hstack(A(none), b).rank() == 3
    K = lambda a, c: f"$({a},\\ {c})$"
    lhs = f"({m} - (k - 1))({m} + (k - 1))z"
    rhs = ("" if e == 1 else str(e)) + (f"({m} - (k - 1))" if e > 1 else f"{m} - (k - 1)") if u > 0 else f"-{e}({m} + (k - 1))"
    r3 = f"(k - 1)y + {m * m}z = {rat(u * m * e)}"
    return P(f"${sy(R)}$ систем $k = k_1$ үед шийдгүй, $k = k_2$ үед төгсгөлгүй олон шийдтэй, бусад $k$-д яг нэг шийдтэй. $(k_1,\\ k_2)$-ыг олоорой.",
             f"The system ${sy(R)}$ has no solution for $k = k_1$, infinitely many solutions for $k = k_2$ and exactly one solution for every other $k$. Find $(k_1,\\ k_2)$.",
             K(none, inf), [(K(inf, none), "none-infinite", ("Хоёр утга зөв, харин аль нь аль болохыг сольжээ. Сул гишүүнийг шалгаарай.", "The two values are right, but they are mixed up. Look at the constant.")), (K(none - 1, inf - 1), "shift-forgotten", ("Энэ бол $k - 1$-ийн утгууд. $1$-ийг нэмээгүй байна.", "Those are the values of $k - 1$. The $1$ was not added back.")), (K(-none, -inf), "sign"), (K(none, inf + 1), "arith")],
             (f"$R_2 - R_1$: $y + (k - 1)z = {e}$. $R_3 - R_1$: ${r3}$. Хоёр дахиас $y$-ийг арилгавал ${lhs} = {rhs}$. $k = {inf}$ үед $0 = 0$, $k = {none}$ үед зүүн тал $0$, баруун тал ${rat(e * (u * m - (none - 1)))}$ болно.",
              f"$R_2 - R_1$: $y + (k - 1)z = {e}$. $R_3 - R_1$: ${r3}$. Eliminating $y$ gives ${lhs} = {rhs}$. For $k = {inf}$ this reads $0 = 0$. For $k = {none}$ the left side is $0$ and the right side is ${rat(e * (u * m - (none - 1)))}$."),
             ("Эхний мөрөөр $x$-ийг, дараа нь $y$-ийг арилгаад сүүлийн мөрийг үржигдэхүүн болгон задлаарай.", "Clear $x$ with the first row, then $y$, and factor what is left in the last row."),
             [f"Eq(Matrix([[1, 1, 1], [1, 2, {v}], [1, {v}, {1 + m * m}]]).det(), 0)" for v in (inf, none)] + [f"{'Eq' if v == inf else 'Ne'}(Matrix([[1, 1, {p}], [1, 2, {p + e}], [1, {v}, {p + u * m * e}]]).det(), 0)" for v in (inf, none)])


@H.kind("multi-step", 3, [(1, (1, 0, 0), "z", "-\\frac{a}{1 + a^3}"), (-1, (0, 1, 0), "x", "\\frac{a}{1 - a^3}"), (1, (0, 0, 1), "x", "\\frac{a^2}{1 + a^3}")])
def _(s, d, v, key):
    a, x, y, z = sp.symbols("a x y z")
    so = sp.solve([x + s*a*y - d[0], y + s*a*z - d[1], z + s*a*x - d[2]], [x, y, z], dict=True)[0]
    D_ = 1 + s * a**3
    num = sp.expand(sp.simplify(so[sp.Symbol(v)] * D_))
    c = "+" if s > 0 else "-"
    den = f"1 {c} a^3"
    tx = lambda e: sp.latex(e).replace("- ", "-").replace("{2}", "2")
    fr = lambda t, q=den: ("-" if t.startswith("-") else "") + f"\\frac{{{t.lstrip('-')}}}{{{q}}}"
    assert fr(tx(num)) == key, (num, key)
    R = [f"x {c} ay = {d[0]}", f"y {c} az = {d[1]}", f"z {c} ax = {d[2]}"]
    vals = {k: tx(sp.expand(sp.simplify(so[sp.Symbol(k)] * D_))) for k in "xyz"}
    w = [(f"${fr(vals[k])}$", "other-unknown", (f"Энэ бол ${k}$. Асуусан үл мэдэгдэгчийн баганыг солино.", f"That is ${k}$. Replace the column of the unknown that is asked for.")) for k in "xyz" if k != v]
    w += [(f"${fr(tx(num), f'1 {chr(45) if s > 0 else chr(43)} a^3')}$", "sign", ("$D$-г задлахад $a^3$-ын тэмдгийг алджээ.", "The sign of $a^3$ in $D$ is wrong.")), (f"${fr(tx(-num))}$", "sign", ("Хүртвэрийн тэмдэг буруу байна. Баганыг сольсон тодорхойлогчийг дахин бодоорой.", "The sign of the numerator is wrong. Work out the determinant with the replaced column again."))]
    M_ = [["1", f"{'' if s > 0 else '-'}a", 0], [0, "1", f"{'' if s > 0 else '-'}a"], [f"{'' if s > 0 else '-'}a", 0, "1"]]
    i = "xyz".index(v)
    Mx = [[(d[r] if j == i else M_[r][j]) for j in range(3)] for r in range(3)]
    return P(f"$a \\ne {-s}$ бол ${sy(R)}$ системээс зөвхөн ${v}$-ийг $a$-аар илэрхийлж, нэг бутархай болгон бичээрэй.", f"For $a \\ne {-s}$, find only ${v}$ from the system ${sy(R)}$. Write it with $a$ as a single fraction.",
             f"${key}$", w,
             (f"$D = \\det {mat(*M_)} = {den}$. ${v}$-ийн баганыг сул гишүүдээр сольвол $D_{v} = \\det {mat(*Mx)} = {tx(num)}$. Иймд ${v} = {key}$.", f"$D = \\det {mat(*M_)} = {den}$. With the constants in the column of ${v}$, $D_{v} = \\det {mat(*Mx)} = {tx(num)}$. So ${v} = {key}$."),
             (f"Нэг үл мэдэгдэгч, үсэгтэй коэффициент: Крамерын дүрэм тохиромжтой. $D$ ба $D_{v}$-ийг бодоорой.", f"One unknown and coefficients with a letter: Cramer's rule suits this. Work out $D$ and $D_{v}$."),
             [f"Eq(simplify(solve([x + ({s})*a*y - {d[0]}, y + ({s})*a*z - {d[1]}, z + ({s})*a*x - {d[2]}], [x, y, z])[{v}] - ({sp.sstr(num)})/(1 + ({s})*a**3)), 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооцоо эхлэхээс өмнө тэгш хэм, зүй тогтол, өөрчлөгдөхгүй хэмжигдэхүүнийг хайгаарай.", "Before calculating, look for symmetry, a pattern or a quantity that does not change."),
         ("Систем ба тодорхойлогчийг шинэ нөхцөлд хэрэглэх.", "Use systems and determinants in new situations."),
         ("Нэг сайн ажиглалт урт хасалтыг орлоно. Олсноо жижиг жишээгээр шалгаарай.", "One good observation can replace a long elimination. Check what you find on a small example."))


@X.kind("multi-step", 4, [((1, 2, 4),), ((1, 3, -2),), ((-1, 2, 5),)])
def _(r):
    a, b, c = r
    s = (a * b * c, -(a * b + b * c + c * a), a + b + c)
    R = [(1, t, t * t, t**3) for t in r]
    assert solve(R) == s
    t = sp.Symbol("t")
    p = sp.expand((t - a) * (t - b) * (t - c))
    pl = re.sub(r"(\d) (?=t)", r"\1", sp.latex(p)).replace("{3}", "3").replace("{2}", "2")
    fac = "".join(f"(t {sg(-v)})" for v in r)
    return P(f"Системийг бодоорой: ${sy(R)}$ {AS3[0]}", f"Solve the system: ${sy(R)}$ {AS3[1]}",
             tr(s), [(tr((s[0], -s[1], s[2])), "middle-sign", ("Дунд коэффициентийн тэмдэг буруу байна. Нэг тэгшитгэлд орлуулж шалгаарай.", "The sign of the middle coefficient is wrong. Check it in one equation.")), (tr(s[::-1]), "order-swapped"), (tr([-v for v in s]), "sign", ("Олон гишүүнтийн коэффициентүүдийг нөгөө тал руу шилжүүлээгүй байна.", "The coefficients of the polynomial were not moved to the other side.")), (tr(r), "roots-given", ("Эдгээр нь туслах тэгшитгэлийн шийд. $x$, $y$, $z$ нь түүний коэффициентүүд.", "Those are the roots of the helping equation. $x$, $y$, $z$ are its coefficients."))],
             (f"Тэгшитгэл бүр $t^3 = zt^2 + yt + x$ хэлбэртэй, $t = {a}$, ${b}$, ${c}$. Иймд $t^3 - zt^2 - yt - x = {fac} = {pl}$. Коэффициентүүдийг жишвэл {tr(s)}.",
              f"Each equation has the form $t^3 = zt^2 + yt + x$ with $t = {a}$, ${b}$, ${c}$. So $t^3 - zt^2 - yt - x = {fac} = {pl}$. Comparing the coefficients gives {tr(s)}."),
             ("Мөр бүрд нэг тооны нэг, хоёр, гуравдугаар зэрэг байна. Тэр тоог $t$ гэвэл ямар тэгшитгэл гарах вэ?", "Each row holds the first, second and third power of one number. Call it $t$: what equation do you get?"),
             csol(R, s))


@X.kind("multi-step", 5, [(3, "ne", 6), (4, "ne", 36), (4, "one", 18)])
def _(m, w, v):
    ms_ = [sp.Matrix(3, 3, [int(i in c) for i in range(9)]).det() for c in itertools.combinations(range(9), m)]
    assert sum(1 for q in ms_ if (q != 0 if w == "ne" else q == 1)) == v and set(ms_) <= {0, 1, -1}
    con = ("тодорхойлогч нь $0$-ээс ялгаатай", "a determinant different from $0$") if w == "ne" else ("тодорхойлогч нь $1$-тэй тэнцүү", "a determinant equal to $1$")
    zer = 9 - m
    tot = math.comb(9, m)
    ex_ = ("", "") if m == 3 else (" Дөрөв дэх $1$-ийг үлдсэн $6$ нүдний аль нэгэнд тавина. Энэ нь шинэ үржвэр үүсгэхгүй: шинэ үржвэрт дор хаяж хоёр шинэ $1$ хэрэгтэй.", " The fourth $1$ goes into one of the other $6$ places. It makes no new product, since a new product would need at least two new entries $1$.")
    fin = {(3, "ne"): ("Нийт $6$ матриц.", "That makes $6$ matrices."), (4, "ne"): ("Нийт $6 \\cdot 6 = 36$ матриц.", "That makes $6 \\cdot 6 = 36$ matrices."), (4, "one"): ("$6$ байрлалын $3$ нь $1$, $3$ нь $-1$ өгөх тул $3 \\cdot 6 = 18$ матриц.", "Of the $6$ placements $3$ give $1$ and $3$ give $-1$, so there are $3 \\cdot 6 = 18$ matrices.")}[(m, w)]
    wr = [(n(tot), "all-counted", ("Энэ бол бүх байрлалын тоо. Ихэнхэд нь тодорхойлогч $0$ байна.", "That is the number of all placements. In most of them the determinant is $0$.")), (n(2 * v), "both-signs", ("Энд тодорхойлогч нь $-1$ байх матрицууд ч орсон байна.", "This also counts the matrices whose determinant is $-1$.")) if w == "one" else (n(2 * v), "arith"), (n(v // 2 if v // 2 != v else 1), "half", ("Зарим тохиолдлыг орхижээ.", "Some of the cases are missing.")), (n(v + 3), "arith")]
    return P(f"$3 \\times 3$ хэмжээстэй матрицын яг ${m}$ элемент нь $1$, үлдсэн ${zer}$ нь $0$. {con[0][0].upper() + con[0][1:]} ийм матриц хэд байх вэ?", f"Exactly ${m}$ entries of a $3 \\times 3$ matrix are $1$ and the other ${zer}$ are $0$. How many such matrices have {con[1]}?",
             n(v), wr, (f"Тодорхойлогч тэгээс ялгаатай байхын тулд мөр, багана бүрээс нэг нэгээр авсан гурван $1$ хэрэгтэй. Ийм байрлал $3 \\cdot 2 \\cdot 1 = 6$.{ex_[0]} {fin[0]}", f"For a non-zero determinant there must be three entries $1$, one in each row and each column. There are $3 \\cdot 2 \\cdot 1 = 6$ such placements.{ex_[1]} {fin[1]}"),
             ("Аль нэг мөр эсвэл багана бүхэлдээ тэг бол тодорхойлогч хэд вэ?", "What is the determinant if some row or column is all zeros?"),
             [f"Eq(factorial(3){'' if m == 3 else '*6'}{'/2' if w == 'one' else ''}, {v})", "Eq(Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]]).det(), -1)"])


@X.kind("figure", 4, [((2, 3, 4), 14), ((3, 4, 2), 21), ((4, 2, 5), 18)])
def _(q, N):
    w = [q[0], q[1] - 1, q[2] - 1]
    t = Q(N, sum(w))
    s = [v * t for v in w]
    x, y, z = map(Q, s)
    p = x / q[0]; x -= p; y += p
    p2 = y / q[1]; y -= p2; z += p2
    p3 = z / q[2]; z -= p3; x += p3
    assert [x, y, z] == s and t.q == 1 and p == p2 == p3 == t
    pts = {"A": (-3, 0), "B": (0, 3.4), "C": (3, 0)}
    P_ = {}
    objs = []
    for k, (u, v) in pts.items():
        P_[k + "c"], P_[k + "n"] = (u, v), (u, v)
    order = [("A", "B", q[0]), ("B", "C", q[1]), ("C", "A", q[2])]
    for i, (a, b, m) in enumerate(order):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        d = math.dist(pts[a], pts[b])
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        P_[f"s{i}"], P_[f"e{i}"] = (x1 + .8 * ux, y1 + .8 * uy), (x2 - .85 * ux, y2 - .85 * uy)
        objs += garrow(P_, f"s{i}", f"e{i}", None, .4, color="accent")
        off = 1.0
        nx, ny = -uy, ux
        P_[f"l{i}"] = ((x1 + x2) / 2 + off * nx, (y1 + y2) / 2 + off * .8 * ny)
        objs.append(note(f"l{i}", f"1/{m}"))
    for k in "ABC":
        objs += [circle(k + "c", .7), note(k + "n", k)]
    eq3 = [Q(N, 3)] * 3
    return P(f"$A$, $B$, $C$ саванд нийт ${N}$ л ус бий. Эхлээд $A$-аас $B$ руу, дараа нь $B$-ээс $C$ руу, эцэст нь $C$-ээс $A$ руу ус хийв. Зурагт сум бүр дээр тухайн савнаас тэр үед байсан усны ямар хэсгийг хийснийг бичжээ. Төгсгөлд сав бүрд эхэндээ байсан хэмжээний ус байв. Эхний хэмжээг литрээр $(A,\\ B,\\ C)$ дарааллаар бичээрэй.",
             f"The vessels $A$, $B$, $C$ hold ${N}$ L of water in all. First water is poured from $A$ to $B$, then from $B$ to $C$, at last from $C$ to $A$. Each arrow in the figure shows what part of the water that is in the vessel at that moment is poured out. At the end every vessel holds as much as at the start. Write the first amounts in litres in the order $(A,\\ B,\\ C)$.",
             tr(s), [(tr(eq3) if all(v.q == 1 for v in eq3) else tr((q[0] * t, q[1] * t, N - (q[0] + q[1]) * t)), "equal-shares", ("Энэ хуваарилалтад шилжүүлэх гурван хэмжээ тэнцэхгүй. Алхам бүрийг бодож шалгаарай.", "With this distribution the three amounts poured are not equal. Work out each step.")),
                     (tr((s[1], s[0], s[2])) if s[0] != s[1] else tr((s[2], s[1], s[0])), "order-swapped"), (tr((s[0] + 1, s[1] - 1, s[2])), "check-sub", ("Гурван шилжүүлгийг дарааллаар нь хийж шалгаарай.", "Check by carrying out the three pourings in order."))],
             (f"$B$-д орсон ус гарсантай тэнцүү, $C$-д ч мөн адил. Тиймээс гурван удаа ижил $t$ литр хийжээ. $A = {q[0]}t$. $B + t = {q[1]}t$ тул $B = {'' if w[1] == 1 else w[1]}t$. $C + t = {q[2]}t$ тул $C = {'' if w[2] == 1 else w[2]}t$. Нийт ${sum(w)}t = {N}$, $t = {t}$, иймд {tr(s)}.",
              f"What enters $B$ equals what leaves it, and the same holds for $C$. So the same amount, $t$ litres, is poured all three times. $A = {q[0]}t$. From $B + t = {q[1]}t$ we get $B = {'' if w[1] == 1 else w[1]}t$. From $C + t = {q[2]}t$ we get $C = {'' if w[2] == 1 else w[2]}t$. In all ${sum(w)}t = {N}$, so $t = {t}$ and the amounts are {tr(s)}."),
             ("$B$ саванд орсон ба гарсан усыг жишээрэй. Гурван удаагийн хэмжээ хоорондоо ямар байх вэ?", "Compare the water that enters $B$ with the water that leaves it. What does this say about the three pourings?"),
             [f"Eq(Rational({s[0]}, {q[0]}), {t})", f"Eq(({s[1]} + {t})/{q[1]}, {t})", f"Eq(({s[2]} + {t})/{q[2]}, {t})", f"Eq({'+'.join(map(str, s))}, {N})"],
             fig=geo_fig(P_, objs, height=230))


@X.kind("figure", 4, [(1, 1, 1), (3, 1, 3), (1, 2, 8)])
def _(m, step, v):
    ar = lambda a, b, c: abs(sp.Matrix([[a, m * a * a, 1], [b, m * b * b, 1], [c, m * c * c, 1]]).det()) / 2
    R = range(-6, 7) if step == 1 else range(-7, 8, 2)
    assert min(ar(*t) for t in itertools.combinations(R, 3)) == v
    tri = {(1, 1): (-2, 1, 2), (3, 1): (-1, 0, 1), (1, 2): (-3, -1, 3)}[(m, step)]
    if m == 3:
        tri = (-2, 0, 1)
    f = lambda t: m * t * t
    top = 14 if m == 3 else 10
    cond = ("бүхэл тоо", "integers") if step == 1 else ("сондгой бүхэл тоо", "odd integers")
    y = "x^2" if m == 1 else f"{m}x^2"
    mm = "" if m == 1 else m
    return P(f"$ABC$ гурвалжны гурван орой $y = {y}$ парабол дээр оршино. Зурагт нэг жишээг үзүүлэв. Оройнуудын $x$ координатууд бүгд {cond[0]}. Ийм гурвалжны талбайн хамгийн бага утгыг олоорой. Гурвалжны талбай нь $\\frac{{1}}{{2}}|\\det M|$, $M$ матрицын мөр бүр нэг оройн $x$ координат, $y$ координат, $1$ гэсэн тоо.",
             f"The three corners of a triangle $ABC$ lie on the parabola $y = {y}$. The figure shows one example. The $x$-coordinates of the corners are all {cond[1]}. Find the least possible area of such a triangle. The area of a triangle is $\\frac{{1}}{{2}}|\\det M|$, where each row of the matrix $M$ is the $x$-coordinate of a corner, its $y$-coordinate and the number $1$.",
             n(v), [(n(2 * v), "half-forgotten", ("Энэ бол тодорхойлогчийн абсолют утга. Хагасыг нь авна.", "That is the absolute value of the determinant. Take half of it.")), (n(Q(v, 2)), "difference-twice", ("Гурван ялгавар бүгд хамгийн бага байж чадахгүй: гурав дахь нь эхний хоёрынхоо нийлбэр.", "The three differences cannot all be the least: the third is the sum of the other two.")), (n(ar(*tri)) if ar(*tri) not in (v, 2 * v) else n(v * 4), "example-area", ("Үүнээс бага талбайтай гурвалжин бий. Зэргэлдээ боломжит $x$ координатуудыг аваарай.", "There is a triangle with a smaller area. Take neighbouring possible values of $x$."))],
             (f"$x$ координатууд $a < b < c$ бол мөрүүдийг хасаж $|\\det M| = {mm}(b - a)(c - a)(c - b)$ гэж олно. $b - a \\ge {step}$, $c - b \\ge {step}$, $c - a \\ge {2 * step}$ тул талбай хамгийн багадаа $\\frac{{1}}{{2}} \\cdot {m} \\cdot {step} \\cdot {2 * step} \\cdot {step} = {v}$. Зэргэлдээ гурван утга авахад энэ нь биелнэ.",
              f"With $x$-coordinates $a < b < c$, subtracting rows gives $|\\det M| = {mm}(b - a)(c - a)(c - b)$. Since $b - a \\ge {step}$, $c - b \\ge {step}$ and $c - a \\ge {2 * step}$, the area is at least $\\frac{{1}}{{2}} \\cdot {m} \\cdot {step} \\cdot {2 * step} \\cdot {step} = {v}$. Three neighbouring values reach it."),
             ("Мөрүүдийг хасаад $b - a$, $c - a$ үржигдэхүүнийг тодорхойлогчийн гадна гаргаарай.", "Subtract rows and take the factors $b - a$ and $c - a$ out of the determinant."),
             [f"Eq(expand(Matrix([[a, {m}*a**2, 1], [b, {m}*b**2, 1], [c, {m}*c**2, 1]]).det() - {m}*(b-a)*(c-a)*(c-b)), 0)", f"Eq(Abs(Matrix([[1, {m}, 1], [{1 + step}, {m * (1 + step) ** 2}, 1], [{1 + 2 * step}, {m * (1 + 2 * step) ** 2}, 1]]).det())/2, {v})"],
             fig=plane(x=(-4, 4), y=(-1, top), paths=curve(lambda t: m * t * t, (-4, 4), (-1, top)) + [[(a, f(a)) for a in (*tri, tri[0])]], blue=[1], points=[(a, f(a), c) for a, c in zip(tri, "ABC")], **({"yStep": 2} if top > 10 else {})))


@X.kind("explain", 5, [(4, "r", 1), (-6, "c", 1), (5, "r", 2)])
def _(s, w, p):
    A = {4: ((1, 2, 1), (0, 1, 3), (2, 0, 2)), -6: ((-1, -2, -3), (-5, 0, -1), (0, -4, -2)), 5: ((2, 2, 1), (1, 0, 4), (3, 1, 1))}[s]
    M_ = sp.Matrix(A)
    assert M_.det() != 0 and all(sum(M_[i, j] if w == "r" else M_[j, i] for j in range(3)) == s for i in range(3))
    v = sum(M_.inv() ** p)
    assert v == Q(3, s ** p)
    r = ("мөр", "row") if w == "r" else ("багана", "column")
    what = "A^{-1}" if p == 1 else "(A^{-1})^2"
    pw = "" if p == 1 else f"^{p}"
    one = f"\\frac{{1}}{{{s}}}" if s > 0 else f"-\\frac{{1}}{{{-s}}}"
    full_ = rat(Q(1, s ** p))
    ex_ = ("", "") if p == 1 else (f" Дахин нэг удаа үржүүлбэл ${full_}$.", f" Multiplying once more gives ${full_}$.")
    why = (f"$U$ нь гурван элемент нь $1$ байх багана гэе. Мөр бүрийн нийлбэр ${s}$ тул $AU = {s}U$, эндээс $A^{{-1}}U = {rat(Q(1, s))}U$: урвуу матрицын мөр бүрийн нийлбэр ${rat(Q(1, s))}$.", f"Let $U$ be the column with three entries $1$. Every row adds up to ${s}$, so $AU = {s}U$ and $A^{{-1}}U = {rat(Q(1, s))}U$: every row of the inverse adds up to ${rat(Q(1, s))}$.") if w == "r" else \
          (f"$U$ нь гурван элемент нь $1$ байх мөр гэе. Багана бүрийн нийлбэр ${s}$ тул $UA = {s}U$, эндээс $UA^{{-1}} = {rat(Q(1, s))}U$: урвуу матрицын багана бүрийн нийлбэр ${rat(Q(1, s))}$.", f"Let $U$ be the row with three entries $1$. Every column adds up to ${s}$, so $UA = {s}U$ and $UA^{{-1}} = {rat(Q(1, s))}U$: every column of the inverse adds up to ${rat(Q(1, s))}$.")
    return P(f"$3 \\times 3$ хэмжээстэй $A$ матрицын {r[0]} бүрийн элементүүдийн нийлбэр ${s}$, $\\det A \\ne 0$. ${what}$ матрицын бүх есөн элементийн нийлбэрийг олоорой.",
             f"In a $3 \\times 3$ matrix $A$ the entries of every {r[1]} add up to ${s}$, and $\\det A \\ne 0$. Find the sum of all nine entries of ${what}$.",
             n(v), [(n(Q(1, 3 * s)), "reciprocal-of-sum", ("Нийлбэрийн урвуу нь урвуу матрицын нийлбэр биш.", "The reciprocal of the sum is not the sum of the inverse.")), (n(Q(1, s ** p)), "one-line", (f"Энэ бол зөвхөн нэг {'мөрийн' if w == 'r' else 'баганын'} нийлбэр.", f"That is the sum of a single {r[1]}.")), (n(3 * s), "sum-of-a", ("Энэ бол $A$-ийн бүх элементийн нийлбэр.", "That is the sum of the entries of $A$.")), (n(Q(-3, s ** p)), "sign")],
             (f"{why[0]}{ex_[0]} Гурвыг нэмбэл $3 \\cdot {br(Q(1, s ** p))} = {rat(v)}$.", f"{why[1]}{ex_[1]} Three of them give $3 \\cdot {br(Q(1, s ** p))} = {rat(v)}$."),
             (f"$A$-г {'баруун' if w == 'r' else 'зүүн'} талаас нь бүх элемент нь $1$ байх {'баганаар' if w == 'r' else 'мөрөөр'} үржүүлэхэд юу гарах вэ?", f"What do you get when $A$ is multiplied on the {'right by a column' if w == 'r' else 'left by a row'} whose entries are all $1$?"),
             [f"Eq(Matrix([[1, 1, 1]])*({ms(A)}**(-{p}))*Matrix([1, 1, 1]), Matrix([{S(v)}]))"])


PARTS = [A, B, C, D, E_, F_, G, H, X]
