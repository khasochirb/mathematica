# -*- coding: utf-8 -*-
"""Vectors and Matrices · Determinants, inverses and systems (2 x 2).

Skill: find ad - bc and read it as an area with a direction, use it to decide
whether a matrix can be undone, undo it with the inverse, and solve equations and
systems with it, with whole structure (columns, rows, products) before arithmetic.
What goes wrong: ad + bc; a sign taken for a size or a size for a sign; the area
of a triangle not halved; the wrong diagonal swapped in the inverse, or the
division forgotten; the inverse put on the wrong side or a product undone in the
wrong order; det(kA) = k det A; "det = 0" read as "no solution".
Can do it: pass between a picture, a determinant and a system, find an unknown
from a determinant, undo a process of several steps, and answer from the
properties without finding any entry.
"""
import itertools
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, _suffix, ang, dec, geo_fig, par, plane, polygon, rat, seg, sg, table
from vector_kit import basis, col, ex, garrow, images, mat, ov, vc, vectors

UNIT, PREFIX = "determinants-and-inverses", "vec-de"
TITLE = ("Тодорхойлогч, урвуу матриц ба систем", "Determinants, Inverses & Systems")
BLURB = ("Тодорхойлогч ба талбай, урвуу матриц, матрицын тэгшитгэл, хоёр үл мэдэгдэгчтэй систем, тодорхойлогч тэг байх үе, хувиргалт ба үйл явцыг буцаах, тодорхойлогчийн чанарууд.",
         "The determinant and area, the inverse matrix, matrix equations, systems in two unknowns, what a determinant of zero means, undoing maps and processes, and the properties of determinants.")
MASTERY = {
    "skill": ("$2 \\times 2$ хэмжээстэй матрицын тодорхойлогчийг олж, талбай ба чиглэлээр тайлбарлана. Урвуу матриц ашиглан тэгшитгэл, систем бодож, хувиргалтыг буцаана.",
              "Find the determinant of a $2 \\times 2$ matrix and explain it through area and direction. Use the inverse to solve equations and systems and to undo a map."),
    "mistakes": [
        ("$ad - bc$-ийн оронд $ad + bc$ гэж бодох.", "Working out $ad + bc$ instead of $ad - bc$."),
        ("Урвуу матрицад буруу диагоналийн байрыг солих, эсвэл тодорхойлогчид хуваахаа мартах.", "Swapping the wrong diagonal in the inverse, or forgetting to divide by the determinant."),
        ("$AX = B$ тэгшитгэлд урвуу матрицыг буруу талд бичих.", "Putting the inverse on the wrong side in $AX = B$."),
        ("$\\det(kA)$-г $k\\det A$ гэж бодох.", "Taking $\\det(kA)$ to be $k\\det A$."),
        ("$\\det A = 0$ бол систем заавал шийдгүй гэж дүгнэх.", "Concluding from $\\det A = 0$ that a system must have no solution."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрээс матрицыг байгуулж, элемент бүрийг нь олохгүйгээр тодорхойлогчийн чанараар хариултад хүрнэ.",
              "Build the matrix from a figure, a table or a story, and reach an answer from the properties of the determinant without finding every entry."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "plus": ("Эсрэг диагоналийн үржвэрийг хасахын оронд нэмжээ.", "The product of the other diagonal was added instead of subtracted."),
    "sign": ("Тэмдэг нь эсрэг байна. $ad$-аас $bc$-г хасна.", "The sign is opposite. Take $bc$ away from $ad$."),
    "swapped": ("Хоёр тоо зөв боловч байр нь солигджээ.", "The two numbers are right but in the wrong places."),
    "one-only": ("Энэ зөв боловч өөр нэг утга бас бий.", "That one is right, but there is another value."),
    "half": ("Гурвалжны талбай параллелограммынхаас хоёр дахин бага гэдгийг тооцсонгүй.", "The area of a triangle is half that of the parallelogram. This was not used."),
    "transposed": ("Мөр ба багана солигджээ.", "Rows and columns are swapped."),
    "no-division": ("Тодорхойлогчид хуваахаа мартжээ.", "The division by the determinant was forgotten."),
    "order": ("Үржүүлэх дараалал буруу байна. Матрицын үржвэрт дараалал чухал.", "The order of the factors is wrong. It matters for matrices."),
    "wrong-side": ("Урвуу матрицыг буруу талд нь үржүүлжээ.", "The inverse was multiplied on the wrong side."),
    "not-undone": ("Урвуу матрицын оронд анхны матрицаар нь үржүүлжээ.", "This multiplies by the matrix itself, not by its inverse."),
})
FREQ = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}


# --- helpers ----------------------------------------------------------------
def M(*rows):
    return sp.Matrix(rows)


def d2(a, b, c, d):
    return a * d - b * c


def n(v):
    return f"${ex(v)}$"


def pr(a, b):
    return f"${vc(a, b)}$"


def rows(A):
    return [tuple(A.row(i)) for i in range(A.rows)]


def tx(A):
    """A sympy matrix as LaTeX, without dollars."""
    return mat(*rows(A))


def K(A):
    return f"${tx(A)}$"


def ck(A):
    """The same matrix as a check string."""
    return f"Matrix({sp.sstr(sp.Matrix(A).tolist())})"


def same(l, r):
    """A check string: two matrix expressions are equal."""
    return f"Eq(simplify({l} - ({r})), zeros{sp.sympify(r).shape})"


def t_(text, tag, mn, en):
    return (text, tag, (mn, en))


def pq(*f):
    """A product of numbers, brackets only round a negative factor that is not the first."""
    return " \\cdot ".join([rat(f[0]), *[par(x) for x in f[1:]]])


def dx(A):
    """ad - bc with its numbers."""
    a, b, c, d = A
    return f"{pq(a, d)} - {pq(b, c) if b >= 0 else f'({rat(b)}) \\cdot {par(c)}'}"


def l2(a, b, x="x", y="y"):
    """ax + by as a textbook prints it."""
    a, b = Q(a), Q(b)
    one = lambda k, v: v if abs(k) == 1 else rat(abs(k)) + v
    out = "" if a == 0 else ("-" if a < 0 else "") + one(a, x)
    if b:
        out += (f" {'-' if b < 0 else '+'} " if out else "-" if b < 0 else "") + one(b, y)
    return out or "0"


def cases(*lines):
    return "\\begin{cases} " + " \\\\ ".join(lines) + " \\end{cases}"


def system(A, B):
    return cases(*[f"{l2(A[i, 0], A[i, 1])} = {rat(B[i])}" for i in (0, 1)])


def often(r, claim, why, fb, hint, chk):
    """How often is a claim true? fb: feedback for the two wrong words."""
    third = t_(("зөвхөн $\\det A > 0$ үед", "only for $\\det A > 0$"), "claim", "Тодорхойлогчийн тэмдэг биш, тэг эсэх нь л чухал.", "The sign of the determinant does not matter, only whether it is zero.")
    return P(f"«{claim[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{claim[1]}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.",
             FREQ[r], [(FREQ[k], "claim", fb[k]) for k in fb] + [third], why, hint, chk)


def shoe(p):
    return abs(sum(Q(a[0]) * b[1] - Q(b[0]) * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тодорхойлогч", "The determinant"),
         ("$\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}$ матрицын тодорхойлогч нь $ad - bc$.", "The determinant of $\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}$ is $ad - bc$."),
         ("Тодорхойлогчийг зураг, хүснэгт, нөхцөлөөс олж, элемент бүрийн нөлөөг тайлбарлах.", "Find determinants from figures, tables and conditions, and say what each entry does."),
         ("Гол диагоналийн үржвэрээс эсрэг диагоналийн үржвэрийг хасна.", "Take the product of the other diagonal away from the product of the main diagonal."))


@A.kind("figure", 1, [(3, -1, 1, 2), (-2, 4, 3, 1), (-3, 2, -1, -2)])
def _(a, b, c, d):
    D = d2(a, b, c, d)
    return P("Зурагт $A$ матрицын эхний баганыг улбар шар, хоёр дахь баганыг цэнхэр вектороор дүрсэлжээ. $\\det A$-г олоорой.",
             "In the figure the orange vector is the first column of the matrix $A$ and the blue vector is the second. Find $\\det A$.",
             n(D), [t_(n(-D), "sign", "Баганууд солигдсон, эсвэл хасах дараалал эсрэг байна. Улбар шар вектор эхний баганад орно.", "The columns are swapped, or the subtraction is the wrong way round. The orange vector is the first column."), (n(a*d + b*c), "plus"),
                    t_(n(a*c - b*d), "columns", "Нэг баганын хоёр элементийг хооронд нь үржүүлжээ. Диагоналийн дагуу үржүүлнэ.", "The two entries of one column were multiplied together. Multiply along the diagonals."),
                    t_(n(a*b - c*d), "columns", "Нэг мөрийн хоёр элементийг хооронд нь үржүүлжээ. Диагоналийн дагуу үржүүлнэ.", "The two entries of one row were multiplied together. Multiply along the diagonals.")],
             (f"Улбар шар вектор ${vc(a, c)}$, цэнхэр вектор ${vc(b, d)}$. $A = {mat((a, b), (c, d))}$, $\\det A = {dx((a, b, c, d))} = {D}$.",
              f"The orange vector is ${vc(a, c)}$ and the blue one is ${vc(b, d)}$. $A = {mat((a, b), (c, d))}$, $\\det A = {dx((a, b, c, d))} = {D}$."),
             ("Векторын координатуудыг багана болгон, дээрээс доош бичээрэй.", "Write the components of each vector downwards, as a column."),
             [f"Eq({ck([[a, b], [c, d]])}.det(), {D})"], fig=basis(((a, b), (c, d)), (-5, 5), (-5, 5)))


@A.kind("multi-step", 2, [(2, 5, 7, 4), (-3, 4, -2, 3), (-2, 0, 5, -2)])
def _(a, b, c, d):
    D = d2(a, b, c, d)
    D1, D2 = d2(a + 1, b, c, d), d2(a, b + 1, c, d)
    assert D1 - D == d and D - D2 == c
    tb = lambda h1, h2: table([h1, h2], [["$a$", n(D1)], ["$b$", n(D2)]])
    return P(f"$A = {mat(('a', 'b'), ('c', 'd'))}$ матрицын тодорхойлогч ${D}$. Хүснэгтэд нэг элементийг нь $1$-ээр ихэсгэж, бусдыг хэвээр үлдээхэд гарах тодорхойлогчийг бичжээ.{tb('Ихэсгэсэн элемент', 'Шинэ тодорхойлогч')}$(c,\\ d)$ хосыг олоорой.",
             f"The determinant of $A = {mat(('a', 'b'), ('c', 'd'))}$ is ${D}$. The table shows the new determinant when one entry is made larger by $1$ and the others stay the same.{tb('Entry made larger', 'New determinant')}Find the pair $(c,\\ d)$.",
             pr(c, d), [(pr(d, c), "swapped"),
                        t_(pr(-c, d), "sign", "$b$ нь $-bc$ нэмэгдэхүүнд байгаа тул $b$-г $1$-ээр ихэсгэхэд тодорхойлогчоос $c$ хасагдана.", "$b$ stands in the term $-bc$, so making $b$ larger by $1$ takes $c$ away from the determinant."),
                        t_(pr(D2, D1), "value-not-change", "Шинэ тодорхойлогчийн утгыг өөрчлөлт гэж үзжээ. Эхлээд хуучин утгыг хасна.", "The new determinants were taken as the changes. Take the old value away first."),
                        t_(pr(c, -d), "sign", "$a$ нь $ad$ нэмэгдэхүүнд байгаа тул $a$-г $1$-ээр ихэсгэхэд тодорхойлогч дээр $d$ нэмэгдэнэ.", "$a$ stands in the term $ad$, so making $a$ larger by $1$ adds $d$ to the determinant.")],
             (f"$(a + 1)d - bc = (ad - bc) + d$ тул $d = {D1} - {par(D)} = {d}$. $ad - (b + 1)c = (ad - bc) - c$ тул $c = {D} - {par(D2)} = {c}$.",
              f"$(a + 1)d - bc = (ad - bc) + d$, so $d = {D1} - {par(D)} = {d}$. $ad - (b + 1)c = (ad - bc) - c$, so $c = {D} - {par(D2)} = {c}$."),
             ("$(a + 1)d - bc$ илэрхийллийн хаалтыг нээж, анхныхтай нь харьцуулаарай.", "Open the bracket in $(a + 1)d - bc$ and compare it with the old determinant."),
             [f"Eq({ck([[a+1, b], [c, d]])}.det() - {ck([[a, b], [c, d]])}.det(), {d})", f"Eq({ck([[a, b], [c, d]])}.det() - {ck([[a, b+1], [c, d]])}.det(), {c})"])


@A.kind("open", 2, [(2, 3, 5, 7), (1, 4, 6, 8), (-2, 1, 3, 5)])
def _(*s):
    al = {d2(*p) for p in itertools.permutations(s)}
    best = max(al)
    w, x, y, z = sorted(s)
    assert best == y*z - w*x and len(set(s)) == 4
    mid = max(w*z - x*y, x*z - w*y, key=lambda v: v)
    L = "$, $".join(map(str, s))
    return P(f"${L}$ тоо бүрийг яг нэг удаа ашиглан $2 \\times 2$ хэмжээстэй матриц зохионо. Ийм матрицын тодорхойлогчийн хамгийн их утгыг олоорой.",
             f"Each of the numbers ${L}$ is used exactly once to fill a $2 \\times 2$ matrix. Find the greatest possible value of the determinant.",
             n(best), [t_(n(-best), "sign", "Энэ бол хамгийн бага утга. Том үржвэрийг гол диагональ дээр байрлуулна.", "That is the smallest value. The large product belongs on the main diagonal."),
                       t_(n(y*z + w*x), "plus", "Хоёр үржвэрийг нэмжээ. Тодорхойлогчид хоёр дахийг нь хасна.", "The two products were added. In a determinant the second one is subtracted."),
                       t_(n(mid), "pairing", "Тоонуудыг өөрөөр хосолбол илүү их утга гарна.", "Another way of pairing the numbers gives more."),
                       t_(n(w*z - x*y), "pairing", "Хамгийн их ба хамгийн бага тоог нэг диагональд тавьжээ. Өөр хослол илүү их утга өгнө.", "The largest and the smallest number were put on one diagonal. Another pairing gives more.")],
             (f"Тоонуудыг гурван янзаар хоёр хос болгож болно. Хамгийн их утга гол диагоналийн үржвэр хамгийн их, эсрэг диагоналийнх хамгийн бага үед гарна: ${pq(y, z)} - {pq(w, x) if w >= 0 else f'({w}) \\cdot {x}'} = {best}$.",
              f"The numbers can be split into two pairs in three ways. The value is greatest when the product of the main diagonal is greatest and that of the other diagonal is smallest: ${pq(y, z)} - {pq(w, x) if w >= 0 else f'({w}) \\cdot {x}'} = {best}$."),
             ("$ad - bc$ их байхын тулд $ad$ ямар, $bc$ ямар байх ёстой вэ?", "For $ad - bc$ to be large, what should $ad$ be like, and what should $bc$ be like?"),
             [f"Eq({ck([[y, w], [x, z]])}.det(), {best})", f"{best} > {sorted(al)[-2]}"])


@A.kind("figure", 2, [(5, 102), (4, 201), (6, 304)])
def _(w, a):
    assert a % w and (a + w + 1) % w  # the block does not break at the end of a row
    D = d2(a, a + 1, a + w, a + w + 1)
    assert D == -w
    tb = table([n(k) for k in range(1, w + 1)], [[n(r*w + k) for k in range(1, w + 1)] for r in (1, 2)] + [["..."] * w])
    return P(f"Натурал тоонуудыг мөр бүрд ${w}$ тоо байхаар дарааллуулан бичжээ. Хүснэгтэд эхний гурван мөр харагдана.{tb}Хүснэгтийг цааш үргэлжлүүлж, зэргэлдээ хоёр мөр, хоёр баганын огтлолцол дахь дөрвөн тоог матриц болгон авав. Зүүн дээд элемент нь ${a}$ бол энэ матрицын тодорхойлогчийг олоорой.",
             f"The natural numbers are written in order, with ${w}$ numbers in every row. The table shows the first three rows.{tb}The table goes on. The four numbers where two neighbouring rows and two neighbouring columns cross are taken as a matrix. Its top left entry is ${a}$. Find the determinant of this matrix.",
             n(D), [(n(w), "sign"),
                    t_(n(-(w + 1)), "row-length", "Доод мөрийн тоонуудыг нэгээр их авчээ. Доод тоо нь дээд тооноосоо яг нэг мөрийн уртаар их.", "The numbers of the lower row were taken one too large. A number is larger than the one above it by exactly the length of a row."),
                    t_(n(-(w - 1)), "row-length", "Доод мөрийн тоонуудыг нэгээр бага авчээ. Доод тоо нь дээд тооноосоо яг нэг мөрийн уртаар их.", "The numbers of the lower row were taken one too small. A number is larger than the one above it by exactly the length of a row.")],
             (f"Зүүн дээд элемент $n$ бол матриц $\\begin{{pmatrix}} n & n + 1 \\\\ n + {w} & n + {w + 1} \\end{{pmatrix}}$. Тодорхойлогч $n(n + {w + 1}) - (n + 1)(n + {w}) = -{w}$. Энэ нь $n$-ээс хамаарахгүй, тиймээс $n = {a}$ үед ч ижил.",
              f"With $n$ in the top left the matrix is $\\begin{{pmatrix}} n & n + 1 \\\\ n + {w} & n + {w + 1} \\end{{pmatrix}}$. The determinant is $n(n + {w + 1}) - (n + 1)(n + {w}) = -{w}$. It does not depend on $n$, so it is the same for $n = {a}$."),
             ("Зүүн дээд элементийг $n$ гээд бусад гурвыг $n$-ээр илэрхийлээрэй.", "Call the top left entry $n$ and express the other three with it."),
             [f"Eq({ck([[a, a+1], [a+w, a+w+1]])}.det(), {D})", f"Eq({ck([[1, 2], [1+w, 2+w]])}.det(), {D})"])


@A.kind("multi-step", 2, [(("x", "5", "3", "x"), "x^2 - 15", "x^2 < 15"), (("x", "6", "x", "x"), "x^2 - 6x", "x(x - 6) < 0"), (("x + 1", "2", "8", "x - 5"), "x^2 - 4x - 21", "(x + 3)(x - 7) < 0")])
def _(e, d, q):
    x = sp.Symbol("x")
    E = [sp.sympify(s) for s in e]
    f = sp.lambdify(x, d2(*E))
    s = [k for k in range(-50, 51) if f(k) < 0]
    N = len(s)
    assert s == list(range(s[0], s[-1] + 1)) and sp.expand(d2(*E) - sp.sympify(d.replace("^", "**").replace("6x", "6*x").replace("4x", "4*x"))) == 0
    return P(f"${mat(e[:2], e[2:])}$ матрицын тодорхойлогч сөрөг байх хэдэн бүхэл тоо $x$ байдаг вэ?",
             f"For how many integers $x$ is the determinant of ${mat(e[:2], e[2:])}$ negative?",
             n(N), [t_(n(N + 2), "ends", f"Хоёр захаас нэг нэг илүү тоо тоолжээ. $x = {s[0] - 1}$ ба $x = {s[-1] + 1}$ үед тодорхойлогч сөрөг биш.", f"One number too many was counted at each end. For $x = {s[0] - 1}$ and $x = {s[-1] + 1}$ the determinant is not negative."),
                    t_(n(N - 1), "count", "Нэг тоог орхижээ. Бүгдийг нь эхнээс нь бичээд тоолоорой.", "One number was left out. Write them all down and count."),
                    t_(n(N + 1), "count", "Нэг илүү тоо тоолжээ. Хоёр захын тоог орлуулж шалгаарай.", "One number too many was counted. Test the numbers at both ends.")],
             (f"Тодорхойлогч ${d}$. ${q}$ нөхцөлийг ${s[0]}$-{_suffix(abs(s[0]), "abl")} ${s[-1]}$ хүртэлх бүхэл тоонууд хангана. Нийт ${N}$ тоо.",
              f"The determinant is ${d}$. The integers from ${s[0]}$ to ${s[-1]}$ satisfy ${q}$. That is ${N}$ numbers."),
             ("Тодорхойлогчийг $x$-ээр илэрхийлээд квадрат тэнцэтгэл биш бодоорой.", "Express the determinant with $x$ and solve a quadratic inequality."),
             [f"Eq(Sum(Piecewise((1, {sp.sstr(sp.expand(d2(*E)))} < 0), (0, True)), (x, -20, 20)).doit(), {N})"])


@A.kind("find-the-mistake", 2, [(3, 2, 5, 4), (2, -3, 4, 5), (4, 5, -1, 3)])
def _(a, b, c, d):
    D, S_ = a*d - b*c, a*d + b*c
    return P(f"$A = {mat((a, b), ('c', 'd'))}$ матрицын тодорхойлогчийг бодохдоо Бат хасахын оронд нэмж, ${S_}$ гэж гаргав. Зөв тодорхойлогч нь ${D}$. $(c,\\ d)$ хосыг олоорой.",
             f"To find the determinant of $A = {mat((a, b), ('c', 'd'))}$ Bat added instead of subtracting and got ${S_}$. The right determinant is ${D}$. Find the pair $(c,\\ d)$.",
             pr(c, d), [(pr(d, c), "swapped"),
                        t_(pr(-c, d), "roles", "Батын хариу ба зөв хариуг сольж хэрэглэжээ.", "Bat's number and the right determinant were used the wrong way round."),
                        t_(pr(2*c, 2*d), "no-half", "Хоёр тэгшитгэлийг нэмж, хасаад $2$-т хуваахаа мартжээ.", "The equations were added and subtracted, but the division by $2$ was forgotten.")],
             (f"Гол диагоналийн үржвэр $p$, эсрэг диагоналийнх $q$ гэе. $p + q = {S_}$, $p - q = {D}$. Эндээс $p = {a*d}$, $q = {b*c}$. $p = {rat(a)}d$, $q = {rat(b)}c$ тул $d = {d}$, $c = {c}$.",
              f"Let $p$ be the product of the main diagonal and $q$ that of the other one. $p + q = {S_}$ and $p - q = {D}$, so $p = {a*d}$ and $q = {b*c}$. As $p = {rat(a)}d$ and $q = {rat(b)}c$, we get $d = {d}$ and $c = {c}$."),
             ("Хоёр диагоналийн үржвэрийн нийлбэр ба ялгавар мэдэгдэж байна.", "You know the sum and the difference of the two diagonal products."),
             [f"Eq({a}*{d} + ({b})*({c}), {S_})", f"Eq({ck([[a, b], [c, d]])}.det(), {D})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тодорхойлогч ба талбай", "The determinant and area"),
         ("Матрицын баганууд болох хоёр вектор дээр байгуулсан параллелограммын талбай нь $|\\det A|$. Хувиргалт талбай бүрийг мөн $|\\det A|$ дахин өөрчилнө.", "The parallelogram on the two columns of $A$ has area $|\\det A|$. The map multiplies every area by $|\\det A|$ too."),
         ("Талбайг тодорхойлогчоор олж, тэмдгийг эргэх чиглэлээр тайлбарлах.", "Find areas with determinants and explain the sign by the direction of turning."),
         ("Нэг оройгоос гарсан хоёр талын векторыг багана болгоно. Гурвалжинд хариуг $2$-т хуваана.", "Take the two sides from one corner as columns. For a triangle divide by $2$."))


@B.kind("figure", 1, [((-4, -3), (5, 1), (2, 4)), ((-5, -1), (6, -1), (1, 5)), ((3, -4), (2, 6), (-7, 1))])
def _(p, u, v):
    k = d2(u[0], v[0], u[1], v[1])
    q, r, s = (p[0] + u[0], p[1] + u[1]), (p[0] + u[0] + v[0], p[1] + u[1] + v[1]), (p[0] + v[0], p[1] + v[1])
    pts = [p, q, r, s]
    assert k == shoe(pts) > 0 and all(-6 <= c <= 6 for z in pts for c in z)
    box = (max(z[0] for z in pts) - min(z[0] for z in pts)) * (max(z[1] for z in pts) - min(z[1] for z in pts))
    return P("Зурагт дүрсэлсэн $PQRS$ параллелограммын талбайг тодорхойлогч ашиглан олоорой.", "Use a determinant to find the area of the parallelogram $PQRS$ in the figure.",
             n(k), [t_(n(Q(k, 2)), "halved", "Гурвалжны томьёо хэрэглэжээ. Параллелограммд хагаслахгүй.", "That is the rule for a triangle. A parallelogram is not halved."),
                    (n(abs(u[0]*v[1] + v[0]*u[1])), "plus"),
                    t_(n(box), "box", "Энэ бол параллелограммыг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle around the parallelogram.")],
             (f"${ov('PQ')} = {vc(*u)}$, ${ov('PS')} = {vc(*v)}$. Талбай $\\left|\\det{mat((u[0], v[0]), (u[1], v[1]))}\\right| = |{dx((u[0], v[0], u[1], v[1]))}| = {k}$.",
              f"${ov('PQ')} = {vc(*u)}$, ${ov('PS')} = {vc(*v)}$. The area is $\\left|\\det{mat((u[0], v[0]), (u[1], v[1]))}\\right| = |{dx((u[0], v[0], u[1], v[1]))}| = {k}$."),
             (f"$P$ оройгоос гарсан хоёр талын векторыг бичээрэй.", "Write the vectors of the two sides that start at $P$."),
             [f"Eq(Abs({ck([[u[0], v[0]], [u[1], v[1]]])}.det()), {k})", f"Eq({Q(shoe(pts))}, {k})"],
             fig=plane(paths=[pts + [p]], points=[(*z, c) for z, c in zip(pts, "PQRS")]))


@B.kind("figure", 2, [([(0, 0), (4, 0), (4, 2), (2, 2), (2, 5), (0, 5)], (2, 1, -1, 3), 14), ([(-3, -2), (3, -2), (3, 2), (0, 5), (-3, 2)], (1, 3, 2, 2), 33), ([(-4, -3), (4, -3), (4, 3), (0, 0), (-4, 3)], (2, 1, 4, -1), 36)])
def _(s, m, a):
    assert shoe(s) == a
    k = d2(*m)
    r = abs(k) * a
    A_ = mat(m[:2], m[2:])
    return P(f"Зурагт өгсөн олон өнцөгтийг $M = {A_}$ матрицаар хувиргав. Гарсан дүрсийн талбайг олоорой.",
             f"The polygon in the figure is mapped by the matrix $M = {A_}$. Find the area of its image.",
             n(r), [t_(n(a * abs(m[0]*m[3] + m[1]*m[2])), "plus", "Тодорхойлогчид эсрэг диагоналийн үржвэрийг хасахын оронд нэмжээ.", "In the determinant the product of the other diagonal was added instead of subtracted."),
                    t_(n(a + abs(k)), "added", "Талбай дээр тодорхойлогчийг нэмжээ. Талбай $|\\det M|$ дахин өөрчлөгдөнө.", "The determinant was added to the area. The area is multiplied by $|\\det M|$."),
                    t_(n(a * k * k), "squared", "Талбайн коэффициент нь $|\\det M|$ өөрөө, түүний квадрат биш.", "The area factor is $|\\det M|$ itself, not its square."),
                    t_(n(a), "unscaled", "Энэ бол хувиргахаас өмнөх талбай.", "That is the area before the map.")],
             (f"Зураг дээрх дүрсийн талбай ${a}$. $\\det M = {dx(m)} = {k}$. Дүрсийн хэлбэр ямар ч байсан талбай ${abs(k)}$ дахин өөрчлөгдөнө: ${abs(k)} \\cdot {a} = {r}$.",
              f"The polygon in the figure has area ${a}$. $\\det M = {dx(m)} = {k}$. Whatever the shape is, its area is multiplied by ${abs(k)}$: ${abs(k)} \\cdot {a} = {r}$."),
             ("Оройнуудын дүрсийг олох шаардлагагүй. Эхлээд өгсөн дүрсийн талбайг тооцоолоорой.", "You do not need the images of the corners. First find the area of the polygon itself."),
             [f"Eq(Abs({ck([m[:2], m[2:]])}.det())*{a}, {r})", f"Eq({shoe([(m[0]*x + m[1]*y, m[2]*x + m[3]*y) for x, y in s])}, {r})"],
             fig=plane(paths=[s + [s[0]]]))


@B.kind("reverse", 3, [((0, 3), (4, 1), 4), ((-2, 1), (1, 4), 6), ((-3, -2), (3, 1), 6)])
def _(a, b, S_):
    u = (b[0] - a[0], b[1] - a[1])
    x = sp.Symbol("x")
    e = sp.expand(u[0] * (0 - a[1]) - u[1] * (x - a[0]))
    sol = lambda s: sorted(sp.solve(e - s, x) + sp.solve(e + s, x))
    r, f = sol(2*S_), sol(S_)
    assert all(shoe([a, b, (v, 0)]) == S_ for v in r)
    pair = lambda v: "$" + ",\\ ".join(rat(z) for z in v) + "$"
    ax = f"x {sg(-a[0])}" if a[0] else "x"
    return P(f"Зурагт $A$, $B$ цэгүүд өгөгдсөн. $C$ цэг $x$ тэнхлэг дээр оршино. $ABC$ гурвалжны талбай ${S_}$ бол $C$ цэгийн $x$ координатын бүх боломжит утгыг олоорой.",
             f"The points $A$ and $B$ are shown in the figure. The point $C$ lies on the $x$-axis. The area of the triangle $ABC$ is ${S_}$. Find all possible values of the $x$-coordinate of $C$.",
             pair(r), [(n(r[0]), "one-only"), (n(r[1]), "one-only"),
                       t_(pair(f), "half", "Гурвалжны талбайг тодорхойлогчийн хагас гэж аваагүй байна.", "The area of the triangle was not taken as half of the determinant."),
                       t_(pair(sorted(-v for v in r)), "sign", "Тэмдэг нь эсрэг байна. $C$ цэгийг зураг дээр байрлуулж шалгаарай.", "The signs are opposite. Put $C$ on the figure and check.")],
             (f"$C(x,\\ 0)$ гэвэл ${ov('AB')} = {vc(*u)}$, ${ov('AC')} = ({ax},\\ {rat(-a[1])})$. Тодорхойлогч нь ${sp.latex(e)}$ бөгөөд абсолют утга нь талбайг хоёр дахин авсантай тэнцүү: $|{sp.latex(e)}| = {2*S_}$. Эндээс $x = {rat(r[0])}$ эсвэл $x = {rat(r[1])}$.",
              f"With $C(x,\\ 0)$ we have ${ov('AB')} = {vc(*u)}$ and ${ov('AC')} = ({ax},\\ {rat(-a[1])})$. The determinant is ${sp.latex(e)}$, and its absolute value is twice the area: $|{sp.latex(e)}| = {2*S_}$. So $x = {rat(r[0])}$ or $x = {rat(r[1])}$."),
             ("$C$ цэг $AB$ шулууны хоёр талд байж болно.", "The point $C$ can be on either side of the line $AB$."),
             [f"Eq(Abs(({sp.sstr(e)}).subs(x, {v})), {2*S_})" for v in r],
             fig=plane(paths=[[a, b]], points=[(*a, "A"), (*b, "B")], x=(-6, 6), y=(-6, 6)))


@B.kind("figure", 2, [(4, 5, 30, -1, 60), (6, 3*sp.sqrt(2), 45, 1, 10), (8, 5, 150, -1, 160)])
def _(p, q, w, s, start):
    r = sp.simplify(p * q * sp.sin(sp.pi * w / 180)) * s
    c = sp.simplify(p * q * sp.cos(sp.pi * w / 180))
    f = lambda L, a: (float(L) * math.cos(math.radians(a)), float(L) * math.sin(math.radians(a)))
    pts = {"O": (0, 0), "A": f(p, start), "B": f(q, start + s*w)}
    assert abs(d2(pts["A"][0], pts["B"][0], pts["A"][1], pts["B"][1]) - float(r)) < 1e-9
    obs = [*garrow(pts, "O", "A", "a"), *garrow(pts, "O", "B", "b"), ang("O", "A", "B", f"{w}°")]
    side = ("цагийн зүүний эсрэг", "anticlockwise") if s > 0 else ("цагийн зүүний дагуу", "clockwise")
    return P(f"Зурагт $\\vec{{a}}$ ба $\\vec{{b}}$ векторуудыг дүрсэлжээ. $|\\vec{{a}}| = {ex(p)}$, $|\\vec{{b}}| = {ex(q)}$. $A$ матрицын эхний багана нь $\\vec{{a}}$, хоёр дахь багана нь $\\vec{{b}}$. $\\det A$-г олоорой.",
             f"The figure shows the vectors $\\vec{{a}}$ and $\\vec{{b}}$. $|\\vec{{a}}| = {ex(p)}$ and $|\\vec{{b}}| = {ex(q)}$. The first column of the matrix $A$ is $\\vec{{a}}$ and the second is $\\vec{{b}}$. Find $\\det A$.",
             n(r), [t_(n(-r), "orientation", f"Хэмжээ нь зөв, тэмдэг нь эсрэг. $\\vec{{a}}$-аас $\\vec{{b}}$ руу {side[0]} эргэж байна.", f"The size is right but the sign is not. The turn from $\\vec{{a}}$ to $\\vec{{b}}$ is {side[1]}."),
                    t_(n(r/2), "half", "Энэ бол гурвалжинд харгалзах утга. Тодорхойлогч параллелограммын талбайг өгнө.", "That belongs to the triangle. The determinant gives the area of the parallelogram."),
                    t_(n(s*p*q), "no-sine", "Зөвхөн уртуудыг үржүүлжээ. Хоорондох өнцгийн синус хэрэгтэй.", "Only the lengths were multiplied. The sine of the angle between them is needed.")],
             (f"Параллелограммын талбай ${ex(p)} \\cdot {ex(q)} \\cdot \\sin {w}^\\circ = {ex(abs(r))}$. $\\vec{{a}}$-аас $\\vec{{b}}$ руу {side[0]} эргэх тул тодорхойлогч {'эерэг' if s > 0 else 'сөрөг'}: $\\det A = {ex(r)}$.",
              f"The parallelogram has area ${ex(p)} \\cdot {ex(q)} \\cdot \\sin {w}^\\circ = {ex(abs(r))}$. The turn from $\\vec{{a}}$ to $\\vec{{b}}$ is {side[1]}, so the determinant is {'positive' if s > 0 else 'negative'}: $\\det A = {ex(r)}$."),
             ("Тодорхойлогчийн хэмжээ бол талбай. $(1,\\ 0)$-ээс $(0,\\ 1)$ руу цагийн зүүний эсрэг эргэдэг бөгөөд тэдгээрийн тодорхойлогч $1$. Эндээс тэмдгийг шийднэ.", "The size of the determinant is an area. The turn from $(1,\\ 0)$ to $(0,\\ 1)$ is anticlockwise and their determinant is $1$. This settles the sign."),
             [f"Eq({s}*{sp.sstr(p)}*{sp.sstr(q)}*sin(pi*{w}/180), {sp.sstr(r)})"], fig=geo_fig(pts, obs, height=170))


HEX = {"A": (1, 0), "B": (0, 1), "C": (-1, 1), "D": (-1, 0), "E": (0, -1), "F": (1, -1), "O": (0, 0)}


@B.kind("figure", 3, [(6, "AB", "AD"), (5, "AC", "AE"), (4, "FC", "DB")])
def _(D, s, t):
    v = lambda z: tuple(HEX[z[1]][i] - HEX[z[0]][i] for i in (0, 1))
    (a, c), (b, d) = v(s), v(t)
    k = d2(a, b, c, d)
    r = k * D
    pts = {q: (math.cos(math.radians(60*i)), math.sin(math.radians(60*i))) for i, q in enumerate("ABCDEF")} | {"O": (0, 0)}
    pv = lambda z: (pts[z[1]][0] - pts[z[0]][0], pts[z[1]][1] - pts[z[0]][1])
    assert abs(d2(pv(s)[0], pv(t)[0], pv(s)[1], pv(t)[1]) / (3**.5 / 2) - k) < 1e-9
    ab = lambda x, y: l2(x, y, "\\vec{a}", "\\vec{b}")
    return P(f"$ABCDEF$ нь $O$ төвтэй зөв зургаан өнцөгт. Багана нь ${ov('OA')}$, ${ov('OB')}$ байх матрицын тодорхойлогч ${D}$. Эхний багана нь ${ov(s)}$, хоёр дахь багана нь ${ov(t)}$ байх матрицын тодорхойлогчийг олоорой.",
             f"$ABCDEF$ is a regular hexagon with centre $O$. The matrix with the columns ${ov('OA')}$, ${ov('OB')}$ has determinant ${D}$. Find the determinant of the matrix whose first column is ${ov(s)}$ and whose second column is ${ov(t)}$.",
             n(r), [t_(n(-r), "orientation", f"Хэмжээ нь зөв. ${ov(s)}$ вектороос ${ov(t)}$ вектор руу аль зүгт эргэхийг зурагнаас шалгаарай.", f"The size is right. Check in the figure which way the turn from ${ov(s)}$ to ${ov(t)}$ goes."),
                    t_(n(D), "unscaled", "Энэ хоёр параллелограммын талбай тэнцүү биш. Векторуудыг $\\vec{a}$, $\\vec{b}$-ээр илэрхийлээрэй.", "The two parallelograms do not have the same area. Express the vectors with $\\vec{a}$ and $\\vec{b}$."),
                    t_(n(Q(r, 2)), "half", "Энэ бол гурвалжинд харгалзах утга.", "That is the value for the triangle."),
                    t_(n(2*r), "arith", "Хоёр дахин их гарчээ. Векторуудын илэрхийллийг шалгаарай.", "This is twice too large. Check how the vectors are expressed.")],
             (f"${ov('OA')} = \\vec{{a}}$, ${ov('OB')} = \\vec{{b}}$ гэвэл ${ov('OC')} = \\vec{{b}} - \\vec{{a}}$. Эндээс ${ov(s)} = {ab(a, c)}$, ${ov(t)} = {ab(b, d)}$. Шинэ матриц нь хуучныг ${mat((a, b), (c, d))}$ матрицаар үржүүлсэнтэй тэнцүү. Түүний тодорхойлогч ${k}$ тул хариу ${pq(k, D)} = {r}$.",
              f"With ${ov('OA')} = \\vec{{a}}$ and ${ov('OB')} = \\vec{{b}}$ we have ${ov('OC')} = \\vec{{b}} - \\vec{{a}}$. So ${ov(s)} = {ab(a, c)}$ and ${ov(t)} = {ab(b, d)}$. The new matrix is the old one times ${mat((a, b), (c, d))}$. Its determinant is ${k}$, so the answer is ${pq(k, D)} = {r}$."),
             (f"${ov(s)}$, ${ov(t)}$ векторуудыг ${ov('OA')}$, ${ov('OB')}$-ээр илэрхийлээрэй.", f"Express ${ov(s)}$ and ${ov(t)}$ with ${ov('OA')}$ and ${ov('OB')}$."),
             [f"Eq({D}*{ck([[a, b], [c, d]])}.det(), {r})"],
             fig=geo_fig(pts, [seg(p, q) for p, q in zip("ABCDEF", "BCDEFA")] + [seg("O", "A"), seg("O", "B")], show="ABCDEFO"))


@B.kind("figure", 2, [((-4, -2), (4, -3), (3, 4), (-2, 3)), ((-5, 0), (1, -4), (4, 1), (0, 5)), ((-3, -4), (5, 0), (2, 5), (-4, 1))])
def _(a, b, c, d):
    u, v = (c[0] - a[0], c[1] - a[1]), (d[0] - b[0], d[1] - b[1])
    k = abs(d2(u[0], v[0], u[1], v[1]))
    S_ = Q(k, 2)
    assert shoe([a, b, c, d]) == S_
    for p, q, r, s in ((a, c, b, d), (b, d, a, c)):  # the diagonals cross inside
        g = lambda z: d2(q[0] - p[0], z[0] - p[0], q[1] - p[1], z[1] - p[1])
        assert g(r) * g(s) < 0
    return P("Гүдгэр дөрвөн өнцөгтийн талбай нь хоёр диагоналийн вектор дээр байгуулсан параллелограммын талбайн хагастай тэнцүү. Зурагт $ABCD$ дөрвөн өнцөгтийн зөвхөн диагоналиудыг зуржээ. $ABCD$-гийн талбайг олоорой.",
             "The area of a convex quadrilateral is half the area of the parallelogram on the vectors of its two diagonals. The figure shows only the diagonals of the quadrilateral $ABCD$. Find the area of $ABCD$.",
             n(S_), [t_(n(k), "half", "Параллелограммын талбайг хагаслахаа мартжээ.", "The area of the parallelogram still has to be halved."),
                     t_(n(abs(Q(u[0]*v[1] + v[0]*u[1], 2))), "plus", "Тодорхойлогчид үржвэрүүдийг хасахын оронд нэмжээ.", "The products in the determinant were added instead of subtracted."),
                     t_(n(S_/2), "halved-twice", "Хоёр удаа хагасалжээ.", "It was halved twice.")],
             (f"${ov('AC')} = {vc(*u)}$, ${ov('BD')} = {vc(*v)}$. $\\det{mat((u[0], v[0]), (u[1], v[1]))} = {dx((u[0], v[0], u[1], v[1]))} = {d2(u[0], v[0], u[1], v[1])}$. Талбай ${k} : 2 = {rat(S_)}$.",
              f"${ov('AC')} = {vc(*u)}$, ${ov('BD')} = {vc(*v)}$. $\\det{mat((u[0], v[0]), (u[1], v[1]))} = {dx((u[0], v[0], u[1], v[1]))} = {d2(u[0], v[0], u[1], v[1])}$. The area is ${k} : 2 = {rat(S_)}$."),
             (f"${ov('AC')}$ ба ${ov('BD')}$ векторуудыг зурагнаас бичээрэй.", f"Read the vectors ${ov('AC')}$ and ${ov('BD')}$ from the figure."),
             [f"Eq(Abs({ck([[u[0], v[0]], [u[1], v[1]]])}.det())/2, {rat(S_) if S_.q == 1 else S_})", f"Eq({shoe([a, b, c, d])}, {S_})"],
             fig=plane(paths=[[a, c], [b, d]], points=[(*z, q) for z, q in zip((a, b, c, d), "ABCD")]))


@B.kind("figure", 3, [((3, -1), (2, 3), (-2, 2), (-2, -3)), ((2, 1), (6, 2), (5, 5), (1, 4)), ((-4, 1), (3, 2), (4, 5), (-3, 6))])
def _(*q):
    k = [d2(u[0], v[0], u[1], v[1]) for u, v in zip(q, q[1:] + q[:1])]
    t = sum(k)
    s = Q(t, 2)
    assert shoe(list(q)) == s and s.q == 1
    out = [i for i, z in enumerate(k) if z < 0]
    nm = ["AB", "BC", "CD", "DA"]
    tb = lambda h: table(h, [[f"${ov('O' + z[0])}$", f"${ov('O' + z[1])}$", n(v)] for z, v in zip(nm, k)])
    pts = {"O": (0, 0), **dict(zip("ABCD", q))}
    tri = "$, $".join("O" + nm[i] for i in out)
    end = (f"Сөрөг тэмдэг ${tri}$ гурвалжны талбайг хасна гэсэн үг: тэр нь дөрвөн өнцөгтийн гадна байна. ", f"A negative sign means that the area of the triangle ${tri}$ is taken away: it lies outside the quadrilateral. ") if len(out) == 1 else (f"Сөрөг тэмдэг ${tri}$ гурвалжнуудын талбайг хасна гэсэн үг: тэдгээр нь дөрвөн өнцөгтийн гадна байна. ", f"A negative sign means that the areas of the triangles ${tri}$ are taken away: they lie outside the quadrilateral. ") if out else ("Дөрвөн гурвалжин дөрвөн өнцөгтийг яг бүрхэнэ. ", "The four triangles cover the quadrilateral exactly. ")
    sm = " + ".join(par(v) if i else rat(v) for i, v in enumerate(k))
    return P(f"Зурагт $ABCD$ дөрвөн өнцөгт ба $O$ цэгийг дүрсэлжээ. Хүснэгтэд дөрвөн матрицын багана ба тодорхойлогчийг бичсэн.{tb(['Эхний багана', 'Хоёр дахь багана', 'Тодорхойлогч'])}$ABCD$-гийн талбайг олоорой.",
             f"The figure shows the quadrilateral $ABCD$ and the point $O$. The table gives the columns and the determinants of four matrices.{tb(['First column', 'Second column', 'Determinant'])}Find the area of $ABCD$.",
             n(s), [t_(n(t), "half", "Тодорхойлогч бүр параллелограммын талбайг өгнө. Гурвалжных нь түүний хагас.", "Each determinant gives the area of a parallelogram. The triangle is half of it."),
                    *([t_(n(Q(sum(map(abs, k)), 2)), "no-sign", "Тэмдгийг орхижээ. Сөрөг тодорхойлогчтой гурвалжин дөрвөн өнцөгтийн гадна байгаа тул талбайг нь хасна.", "The signs were dropped. A triangle with a negative determinant lies outside the quadrilateral, so its area is taken away.")] if out else [t_(n(Q(k[0] + k[1] + k[2], 2)), "half-done", "Сүүлийн мөрийг орхижээ. $ODA$ гурвалжны талбайг ч нэмнэ.", "The last row was left out. The area of the triangle $ODA$ has to be added too.")]),
                    t_(n(Q(t, 4)), "halved-twice", "Хоёр удаа хагасалжээ.", "It was halved twice.")],
             (f"Тодорхойлогч бүрийн хагас нь $O$ оройтой гурвалжны тэмдэгтэй талбай. {end[0]}Нийлбэр ${sm} = {t}$, талбай ${t} : 2 = {rat(s)}$.",
              f"Half of each determinant is the area, with a sign, of a triangle with the corner $O$. {end[1]}The sum is ${sm} = {t}$, and the area is ${t} : 2 = {rat(s)}$."),
             ("$OAB$, $OBC$, $OCD$, $ODA$ гурвалжнуудыг зурагнаас хараарай. Тэдгээрийн талбай тодорхойлогчтой ямар холбоотой вэ?", "Look at the triangles $OAB$, $OBC$, $OCD$, $ODA$ in the figure. How are their areas related to the determinants?"),
             [f"Eq(({' + '.join(ck([[u[0], v[0]], [u[1], v[1]]]) + '.det()' for u, v in zip(q, q[1:] + q[:1]))})/2, {s})", f"Eq({shoe(list(q))}, {s})"],
             fig=geo_fig(pts, [seg(a, b) for a, b in nm] + [seg("O", z, dashed=True, color="var(--fg-3)") for z in "ABCD"], show="ABCDO", height=190))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Урвуу матриц", "The inverse matrix"),
         ("Гол диагоналийн байрыг сольж, эсрэг диагоналийн тэмдгийг өөрчлөөд, тодорхойлогчид хуваана.", "Swap the main diagonal, change the signs of the other diagonal, and divide by the determinant."),
         ("Урвуу матрицыг олох, дутуу элементийг нөхөх, урвуу матрицаар буцааж бодох.", "Find inverses, fill in missing entries and work back from an inverse."),
         ("Хариугаа $A$-аар үржүүлж, нэгж матриц гарахыг шалгаарай.", "Multiply your answer by $A$ and check that the identity matrix comes out."))


@C.kind("reverse", 1, [((3, 2), (5, 4)), ((-1, 3), (2, 5)), ((6, -4), (-1, 2))])
def _(r1, r2):
    a, b, c, d = *r1, *r2
    A_, N = M(r1, r2), M((d, -b), (-c, a))
    return P(f"$A$ матрицын урвууг олохдоо Номин гол диагоналийн байрыг сольж, эсрэг диагоналийн тэмдгийг өөрчлөөд ${tx(N)}$ гэж зөв бичжээ. Тодорхойлогчид хуваах алхам үлдсэн. $A$ матрицыг олоорой.",
             f"To find the inverse of the matrix $A$, Nomin swapped the main diagonal and changed the signs of the other diagonal. She correctly got ${tx(N)}$. Only the division by the determinant is left. Find the matrix $A$.",
             K(A_), [t_(K(M((d, b), (c, a))), "half-done", "Зөвхөн тэмдгийг нь буцаажээ. Гол диагоналийн байрыг ч буцааж солино.", "Only the signs were put back. The main diagonal has to be swapped back too."),
                     t_(K(M((a, -b), (-c, d))), "half-done", "Зөвхөн гол диагоналийг буцаажээ. Эсрэг диагоналийн тэмдгийг ч буцаана.", "Only the main diagonal was put back. The signs of the other diagonal have to change back too."),
                     (K(A_.T), "transposed")],
             (f"Хоёр үйлдэл тус бүр өөрийгөө буцаадаг. Гол диагоналийг дахин солиод, эсрэг диагоналийн тэмдгийг дахин өөрчилбөл $A = {tx(A_)}$.",
              f"Each of the two actions undoes itself. Swap the main diagonal again and change the signs of the other diagonal again: $A = {tx(A_)}$."),
             ("Номингийн хийсэн үйлдлүүдийг буцаагаарай.", "Undo what Nomin did."),
             [same(f"{ck(A_)}*{ck(N)}", f"{ck(A_.det()*sp.eye(2))}")])


@C.kind("reverse", 2, [(6, 4, 5, 6), (3, 5, 4, 6), (-4, 3, 2, -2)])
def _(b, c, d, k):
    D = d2(k, b, c, d)
    r = Q(-b, D)
    assert M((k, b), (c, d)).inv()[0, 1] == r and b
    return P(f"$A = {mat(('k', b), (c, d))}$. $A^{{-1}}$ матрицын баруун дээд элемент ${rat(r)}$ бол $k$-г олоорой.",
             f"$A = {mat(('k', b), (c, d))}$. The top right entry of $A^{{-1}}$ is ${rat(r)}$. Find $k$.",
             n(k), [t_(n(Q(-D + b*c, d)), "sign", "Эсрэг диагоналийн элементийн тэмдгийг өөрчлөөгүй байна.", "The sign of the entry on the other diagonal was not changed."),
                    t_(n(Q(D - b*c, d)), "plus", "Тодорхойлогчийг $ad + bc$ гэж бичжээ.", "The determinant was written as $ad + bc$."),
                    t_(n(Q(r + b*c, d)), "value-as-det", "Өгсөн элементийг тодорхойлогч гэж үзжээ.", "The given entry was taken for the determinant.")],
             (f"$A^{{-1}}$-ийн баруун дээд элемент нь эсрэг тэмдэгтэй ${rat(b)}$-{_suffix(abs(b), "acc")} $\\det A$-д хуваасан тоо: $\\frac{{{-b}}}{{\\det A}} = {rat(r)}$, $\\det A = {D}$. ${l2(d, 0, 'k')} {sg(-b*c)} = {D}$, $k = {k}$.",
              f"The top right entry of $A^{{-1}}$ is ${rat(b)}$ with the opposite sign, divided by $\\det A$: $\\frac{{{-b}}}{{\\det A}} = {rat(r)}$, so $\\det A = {D}$. ${l2(d, 0, 'k')} {sg(-b*c)} = {D}$, $k = {k}$."),
             ("Энэ элементээс эхлээд тодорхойлогчийг олоорой.", "Use this entry to find the determinant first."),
             [f"Eq({ck([[k, b], [c, d]])}.inv()[0, 1], {r})"])


@C.kind("compare", 2, [(((2, 1), (5, 3)), ((1, 2), (1, 4)), ((3, 1), (5, 2)), "DAECB"), (((4, 3), (1, 1)), ((2, -1), (4, -1)), ((1, 3), (1, 4)), "CEBAD"), (((3, 2), (4, 3)), ((0, 2), (1, 3)), ((3, 4), (-2, 3)), "BDACE")])
def _(p, q, odd, pos):
    P1, Q1, R1 = M(*p), M(*q), M(*odd)
    L = dict(zip(pos, [P1, P1.inv(), Q1, Q1.inv(), R1]))
    pairs = [(a, b) for a in "ABCDE" for b in "ABCDE" if a < b and L[a] * L[b] == sp.eye(2)]
    key = pos[4]
    assert len(L) == 5 and len(pairs) == 2 and key not in "".join(map("".join, pairs)) and all(L[a] != L[b] for a in L for b in L if a != b)
    tb = lambda h: table(h, [[f"${a}$", K(L[a])] for a in "ABCDE"])
    # the letters that a pupil would leave over after a quick look
    others = [z for z in pos[:4]][:3]
    mate = {z: w for a, b in pairs for z, w in ((a, b), (b, a))}
    show = lambda a: f"$\\det {a} = {rat(L[a].det())}$"
    return P(f"Хүснэгтэд таван матриц өгсөн.{tb(['Нэр', 'Матриц'])}Тэдгээрийн дөрөв нь хоёр хос болох бөгөөд хос бүрийн матрицууд бие биеийнхээ урвуу юм. Хосгүй үлдэх матрицын үсгийг бичээрэй.",
             f"The table gives five matrices.{tb(['Name', 'Matrix'])}Four of them form two pairs, and the matrices of each pair are inverses of each other. Write the letter of the matrix that is left without a partner.",
             f"${key}$", [t_(f"${z}$", "has-partner", f"${z}{mate[z]}$ үржвэр нь нэгж матриц тул ${z}$ хостой.", f"The product ${z}{mate[z]}$ is the identity matrix, so ${z}$ has a partner.") for z in others],
             (f"Урвуу матрицуудын тодорхойлогчийн үржвэр $1$. {', '.join(show(a) for a in 'ABCDE')}. Тодорхойлогч нь тохирох матрицуудыг үржүүлж шалгавал ${pairs[0][0]}{pairs[0][1]}$ ба ${pairs[1][0]}{pairs[1][1]}$ нь нэгж матриц. ${key}$ хосгүй үлдэнэ: түүний урвуу ${tx(L[key].inv())}$ хүснэгтэд алга.",
              f"The determinants of two inverse matrices have the product $1$. {', '.join(show(a) for a in 'ABCDE')}. Multiplying the matrices whose determinants fit shows that ${pairs[0][0]}{pairs[0][1]}$ and ${pairs[1][0]}{pairs[1][1]}$ are the identity matrix. ${key}$ is left over: its inverse ${tx(L[key].inv())}$ is not in the table."),
             ("Эхлээд таван тодорхойлогчийг олоорой. Урвуу матрицуудын тодорхойлогч хоорондоо ямар холбоотой вэ?", "Find the five determinants first. How are the determinants of two inverse matrices related?"),
             [same(f"{ck(L[a])}*{ck(L[b])}", "Matrix([[1,0],[0,1]])") for a, b in pairs])


@C.kind("multi-step", 3, [(4, 5), (3, -2), (-5, 3)])
def _(a, b):
    c, d = Q(1 - a*a, b), -a
    assert M((a, b), (c, d))**2 == sp.eye(2)
    return P(f"$A = {mat((a, b), ('c', 'd'))}$ матриц өөрийнхөө урвуутай тэнцүү: $A^{{-1}} = A$. $(c,\\ d)$ хосыг олоорой.",
             f"The matrix $A = {mat((a, b), ('c', 'd'))}$ is equal to its own inverse: $A^{{-1}} = A$. Find the pair $(c,\\ d)$.",
             pr(c, d), [t_(pr(-c, a), "det-one", "Тодорхойлогчийг $1$ гэж бодсон бол эсрэг диагоналийн элементүүд тэмдгээ солих байсан. Баруун дээд элементийг харьцуулаарай.", "With determinant $1$ the entries of the other diagonal would change their signs. Compare the top right entries."),
                        t_(pr(c, a), "sign", "$d = a$ биш. $A^{-1}$-ийн зүүн дээд элемент $\\frac{d}{\\det A}$ бөгөөд энд $\\det A = -1$.", "$d$ is not $a$. The top left entry of $A^{-1}$ is $\\frac{d}{\\det A}$, and here $\\det A = -1$."),
                        t_(pr(-c, d), "sign", "$c$-гийн тэмдэг буруу. $ad - bc = -1$ нөхцөлөөр шалгаарай.", "The sign of $c$ is wrong. Check it with $ad - bc = -1$.")],
             (f"Баруун дээд элементүүд тэнцүү: $\\frac{{{-b}}}{{\\det A}} = {b}$, $\\det A = -1$. Зүүн дээд элементүүд тэнцүү: $\\frac{{d}}{{-1}} = {a}$, $d = {d}$. Одоо ${pq(a, d)} - {par(b)}c = -1$, $c = {rat(c)}$.",
              f"The top right entries are equal: $\\frac{{{-b}}}{{\\det A}} = {b}$, $\\det A = -1$. The top left entries are equal: $\\frac{{d}}{{-1}} = {a}$, $d = {d}$. Now ${pq(a, d)} - {par(b)}c = -1$, $c = {rat(c)}$."),
             ("$A^{-1}$ ба $A$-гийн баруун дээд элементийг харьцуулаад эхлээд $\\det A$-г олоорой.", "Compare the top right entries of $A^{-1}$ and $A$ to find $\\det A$ first."),
             [same(f"{ck([[a, b], [c, d]])}*{ck([[a, b], [c, d]])}", "Matrix([[1,0],[0,1]])")])


@C.kind("reverse", 3, [(("k", 3, 5, 2), "2k - 15"), (("k", 6, 2, 1), "k - 12"), ((9, "k", 2, 5), "45 - 2k")])
def _(m, e):
    k = sp.Symbol("k")
    E = [sp.sympify(v) for v in m]
    D = d2(*E)
    assert sp.expand(D - sp.sympify(e.replace("2k", "2*k"))) == 0
    r = [v for v in range(-200, 201) if D.subs(k, v) != 0 and all(z.is_integer for z in M(E[:2], E[2:]).subs(k, v).inv())]
    assert len(r) == 2 and all(abs(D.subs(k, v)) == 1 for v in r)
    bad = sorted(v for v in range(-200, 201) if abs((E[0]*E[3] + E[1]*E[2]).subs(k, v)) == 1)
    one, two = [v for v in r if D.subs(k, v) == 1][0], [v for v in r if D.subs(k, v) == -1][0]
    pair = lambda v: "$" + ",\\ ".join(map(str, v)) + "$"
    inv = M(E[:2], E[2:]).subs(k, one).inv()
    return P(f"$k$ бүхэл тоо, $A = {mat(m[:2], m[2:])}$. $A^{{-1}}$ матрицын бүх элемент бүхэл тоо байх $k$-ийн бүх утгыг олоорой.",
             f"$k$ is an integer and $A = {mat(m[:2], m[2:])}$. Find all values of $k$ for which every entry of $A^{{-1}}$ is an integer.",
             pair(r), [t_(n(one), "one-only", "Тодорхойлогч $1$ байх тохиолдлыг олжээ. $-1$ ч бас болно.", "That is the case with determinant $1$. The value $-1$ works too."),
                       t_(n(two), "one-only", "Тодорхойлогч $-1$ байх тохиолдлыг олжээ. $1$ ч бас болно.", "That is the case with determinant $-1$. The value $1$ works too."),
                       t_(pair(bad), "plus", "Тодорхойлогчийг $ad + bc$ гэж бичжээ.", "The determinant was written as $ad + bc$.")],
             (f"$A$ ба $A^{{-1}}$-ийн элементүүд бүхэл бол хоёр тодорхойлогч нь бүхэл тоо, үржвэр нь $1$. Тиймээс $\\det A = 1$ эсвэл $\\det A = -1$. $\\det A = {e}$ тул $k = {one}$ эсвэл $k = {two}$. Хуваагч $1$, $-1$ учир хоёр тохиолдолд хоёуланд нь урвуу матриц бүхэл элементтэй.",
              f"If $A$ and $A^{{-1}}$ both have integer entries, their determinants are integers with the product $1$. So $\\det A = 1$ or $\\det A = -1$. As $\\det A = {e}$, we get $k = {one}$ or $k = {two}$. Dividing by $1$ or $-1$ keeps the entries whole, so both work."),
             ("$\\det A \\cdot \\det(A^{-1}) = 1$ гэдгийг бодоорой.", "Think about $\\det A \\cdot \\det(A^{-1}) = 1$."),
             [f"Eq(Abs({ck(M(E[:2], E[2:]).subs(k, v))}.det()), 1)" for v in r])


@C.kind("find-the-mistake", 2, [(4, 6, 1, 2, 3), (3, -1, 2, 4, 1), (2, 5, 2, 8, 4)])
def _(a, b, c, d, bad):
    A_ = M((a, b), (c, d))
    D = A_.det() if bad != 1 else a*d + b*c
    s2 = M((d, b), (c, a))
    s3 = M((d, -b), (-c, a)) if bad != 3 else M((-d, b), (c, -a))
    s4 = s3 / D if bad != 4 else M((Q(d, D), Q(-b, D)), (-c, a))
    lines = [f"$\\det A = {D}$", K(s2), K(s3), K(s4)]
    what = {1: (f"тодорхойлогчид үржвэрүүдийг хасахын оронд нэмжээ. Зөв нь $\\det A = {A_.det()}$", f"the products were added instead of subtracted. The right value is $\\det A = {A_.det()}$"),
            3: ("эсрэг диагоналийн оронд гол диагоналийн тэмдгийг өөрчилжээ", "the signs of the main diagonal were changed instead of those of the other diagonal"),
            4: ("матрицын зөвхөн дээд хоёр элементийг тодорхойлогчид хуваажээ", "only the two upper entries of the matrix were divided by the determinant")}[bad]
    tb = lambda h: table(h, [[n(i + 1), l] for i, l in enumerate(lines)])
    others = [i for i in (1, 2, 3, 4) if i != bad]
    return P(f"$A = {tx(A_)}$ матрицын урвууг алхам алхмаар олжээ.{tb(['Мөр', 'Бичсэн зүйл'])}Анхны алдаа хэддүгээр мөрөнд гарсан бэ? Мөрийн дугаарыг бичээрэй.",
             f"The inverse of $A = {tx(A_)}$ was worked out step by step.{tb(['Line', 'What was written'])}In what line is the first mistake? Write the number of the line.",
             n(bad), [t_(n(i), "wrong-line", *(("Энэ мөр өмнөх мөрөөсөө зөв гарчээ. Алдаа түүнээс өмнө байна.", "This line follows correctly from the one before. The mistake is earlier.") if i > bad else ("Энэ мөрөнд алдаа алга. Цааш нь шалгаарай.", "There is no mistake in this line. Check the lines after it."))) for i in others],
             (f"${bad}$-р мөрөнд {what[0]}. Зөв урвуу матриц ${tx(A_.inv())}$.",
              f"In line ${bad}$ {what[1]}. The right inverse is ${tx(A_.inv())}$."),
             ("Мөр бүрийг өмнөх мөртэй нь харьцуулж, гурван дүрмийг ээлжлэн шалгаарай: байр солих, тэмдэг өөрчлөх, хуваах.", "Compare each line with the one before and check the three rules in turn: swap, change signs, divide."),
             [f"Ne({ck(A_)}.det(), {D})" if bad == 1 else f"Eq({ck(A_)}.det(), {D})", same(f"{ck(A_)}*{ck(A_.inv())}", "Matrix([[1,0],[0,1]])")])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Матрицын тэгшитгэл", "Matrix equations"),
         ("$AX = B$ тэгшитгэлд урвуу матрицыг зүүн талаас үржүүлнэ: $X = A^{-1}B$.", "In $AX = B$ the inverse is multiplied on the left: $X = A^{-1}B$."),
         ("Матрицын тэгшитгэлийг урвуу матрицаар, дарааллыг нь баримтлан бодох.", "Solve matrix equations with inverses, keeping the order of the factors."),
         ("Үл мэдэгдэх матрицын аль талд нь юу байгааг хараад, тэр талаас нь урвуугаар нь үржүүлээрэй.", "See what stands on each side of the unknown matrix and multiply by its inverse on that side."))


@D.kind("find-the-mistake", 2, [(((2, 1), (1, 1)), ((3, 1), (4, 2))), (((3, 2), (1, 1)), ((1, 4), (2, 1))), (((1, 2), (1, 3)), ((2, 1), (3, -1)))])
def _(a, b):
    A_, B_ = M(*a), M(*b)
    I_ = A_.inv()
    X, N = I_ * B_, B_ * I_
    assert X != N
    return P(f"$A = {tx(A_)}$, $B = {tx(B_)}$. Сараа $AX = B$ тэгшитгэлээс $X = {tx(N)}$ гэж олсон боловч шалгахад $AX$ нь $B$-тэй тэнцсэнгүй. Тэр урвуу матрицыг буруу талд үржүүлжээ. Зөв $X$ матрицыг олоорой.",
             f"$A = {tx(A_)}$ and $B = {tx(B_)}$. From $AX = B$ Saraa found $X = {tx(N)}$, but when she checked, $AX$ was not equal to $B$. She had multiplied by the inverse on the wrong side. Find the right matrix $X$.",
             K(X), [(K(A_ * B_), "not-undone"), (K(X.T), "transposed"), t_(K(N), "wrong-side", "Энэ бол Сараагийн олсон $BA^{-1}$.", "That is $BA^{-1}$, the matrix Saraa found."), t_(K(B_ * A_), "order", "Урвуу матрицын оронд $A$-г өөрийг нь, бас баруун талаас нь үржүүлжээ.", "This multiplies by $A$ itself and not by its inverse, and on the right.")],
             (f"$A^{{-1}} = {tx(I_)}$. $X = A^{{-1}}B = {tx(I_)}{tx(B_)} = {tx(X)}$. Сараа $BA^{{-1}}$-ийг бодсон байна.",
              f"$A^{{-1}} = {tx(I_)}$. $X = A^{{-1}}B = {tx(I_)}{tx(B_)} = {tx(X)}$. Saraa had worked out $BA^{{-1}}$."),
             ("$AX$-ийн зүүн талд $A$ байгаа тул $A^{-1}$ мөн зүүн талд бичигдэнэ.", "$A$ stands on the left in $AX$, so $A^{-1}$ is written on the left too."),
             [same(f"{ck(A_)}*{ck(X)}", ck(B_)), same(f"{ck(N)}*{ck(A_)}", ck(B_))])


@D.kind("multi-step", 2, [(((5, 3), (3, 2)), (2, -1)), (((4, 7), (1, 2)), (-3, 2)), (((3, -2), (-4, 3)), (1, 4))])
def _(a, x):
    A_, X = M(*a), sp.Matrix(x)
    B_ = A_ * X
    I_ = A_.inv()
    return P(f"$AX = B$, $A = {tx(A_)}$, $B = {mat(('p', B_[0]), ('q', B_[1]))}$. $p$, $q$ мэдэгдэхгүй. $X$ матрицын хоёр дахь баганыг олоорой.",
             f"$AX = B$ with $A = {tx(A_)}$ and $B = {mat(('p', B_[0]), ('q', B_[1]))}$. The numbers $p$ and $q$ are not known. Find the second column of the matrix $X$.",
             K(X), [(K(A_ * B_), "not-undone"), t_(K(sp.Matrix([x[1], x[0]])), "swapped", "Хоёр элементийн байр солигджээ.", "The two entries are in each other's places."),
                    t_(K(I_.T * B_), "transposed", "Урвуу матрицын баганаар үржүүлжээ. Мөрөөр нь үржүүлнэ.", "The columns of the inverse were used. Multiply by its rows."), t_(K(-X), "sign", "Тэмдэг нь эсрэг байна.", "The signs are opposite.")],
             (f"$X$-ийн хоёр дахь багана зөвхөн $B$-гийн хоёр дахь баганаас хамаарна: $A^{{-1}}{tx(B_)} = {tx(I_)}{tx(B_)} = {tx(X)}$. $p$, $q$ хэрэггүй.",
              f"The second column of $X$ depends only on the second column of $B$: $A^{{-1}}{tx(B_)} = {tx(I_)}{tx(B_)} = {tx(X)}$. The numbers $p$ and $q$ are not needed."),
             ("$A$-г $X$-ийн багана бүрээр тусад нь үржүүлдэг.", "$A$ multiplies each column of $X$ separately."),
             [same(f"{ck(A_)}*{ck(X)}", ck(B_))])


@D.kind("multi-step", 3, [(((3, 1), (1, 2)), (2, -1)), (((4, 5), (1, 3)), (-1, 2)), (((2, 3), (1, 3)), (4, -1))])
def _(a, x):
    A_, X = M(*a), sp.Matrix(x)
    N = A_ - sp.eye(2)
    B_ = N * X
    assert N.det() != 0 and A_.det() != 0
    return P(f"$X$ нь хоёр элементтэй багана бөгөөд $AX = X + B$, $A = {tx(A_)}$, $B = {tx(B_)}$. $X$-ийг олоорой.",
             f"$X$ is a column with two entries and $AX = X + B$, where $A = {tx(A_)}$ and $B = {tx(B_)}$. Find $X$.",
             K(X), [t_(K(A_.inv() * B_), "lost-term", "Баруун талын $X$-ийг орхижээ. Энэ бол $AX = B$-гийн шийд.", "The $X$ on the right was left out. This solves $AX = B$."),
                    t_(K((A_ + sp.eye(2)).inv() * B_), "moved-sign", "$X$-ийг нөгөө тал руу зөөхдөө тэмдгийг нь солиогүй байна.", "$X$ was taken to the other side without changing its sign."),
                    t_(K(sp.Matrix([x[1], x[0]])), "swapped", "Хоёр элементийн байр солигджээ.", "The two entries are in each other's places.")],
             (f"$X$-ийг зүүн тал руу зөөхөд $A$-гийн гол диагоналийн элемент бүрээс $1$ хасагдана: ${tx(N)}X = {tx(B_)}$. Энэ матрицын урвуу ${tx(N.inv())}$ тул $X = {tx(N.inv())}{tx(B_)} = {tx(X)}$.",
              f"Taking $X$ to the left side lowers each entry on the main diagonal of $A$ by $1$: ${tx(N)}X = {tx(B_)}$. The inverse of this matrix is ${tx(N.inv())}$, so $X = {tx(N.inv())}{tx(B_)} = {tx(X)}$."),
             ("$X$-ийг нэгж матрицаар үржүүлсэн $X$ гэж бичээд, $X$ агуулсан гишүүдийг нэг талд гаргаарай.", "Write $X$ as the identity matrix times $X$, and bring the terms with $X$ to one side."),
             [same(f"{ck(A_)}*{ck(X)} - {ck(X)}", ck(B_))])


@D.kind("multi-step", 3, [(((1, 1), (0, 1)), ((2, 1), (3, -1)), ((1, 0), (2, 1))), (((1, 0), (-2, 1)), ((1, 4), (-1, 2)), ((1, 3), (0, 1))), (((0, 1), (1, 0)), ((3, -2), (1, 5)), ((2, 1), (1, 1)))])
def _(a, x, b):
    A_, X, B_ = M(*a), M(*x), M(*b)
    C_ = A_ * X * B_
    iA, iB = A_.inv(), B_.inv()
    return P(f"$AXB = C$, $A = {tx(A_)}$, $B = {tx(B_)}$, $C = {tx(C_)}$. $X$ матрицыг олоорой.",
             f"$AXB = C$ with $A = {tx(A_)}$, $B = {tx(B_)}$ and $C = {tx(C_)}$. Find the matrix $X$.",
             K(X), [t_(K(iB * C_ * iA), "order", "$A^{-1}$ ба $B^{-1}$-ийн талыг сольжээ.", "$A^{-1}$ and $B^{-1}$ stand on each other's sides."),
                    t_(K(iA * C_), "half-done", "Зөвхөн $A$-г арилгажээ. Баруун талаас нь $B^{-1}$-ээр үржүүлэх үлдсэн.", "Only $A$ was removed. The factor $B^{-1}$ on the right is missing."),
                    t_(K(C_ * iB), "half-done", "Зөвхөн $B$-г арилгажээ. Зүүн талаас нь $A^{-1}$-ээр үржүүлэх үлдсэн.", "Only $B$ was removed. The factor $A^{-1}$ on the left is missing."),
                    t_(K(iA * iB * C_), "wrong-side", "Хоёр урвуу матрицыг хоёуланг нь зүүн талд бичжээ.", "Both inverses were written on the left.")],
             (f"Зүүн талаас $A^{{-1}}$, баруун талаас $B^{{-1}}$-ээр үржүүлнэ: $X = A^{{-1}}CB^{{-1}}$. $A^{{-1}} = {tx(iA)}$, $B^{{-1}} = {tx(iB)}$. $A^{{-1}}C = {tx(iA * C_)}$, $X = {tx(X)}$.",
              f"Multiply by $A^{{-1}}$ on the left and by $B^{{-1}}$ on the right: $X = A^{{-1}}CB^{{-1}}$. $A^{{-1}} = {tx(iA)}$, $B^{{-1}} = {tx(iB)}$. $A^{{-1}}C = {tx(iA * C_)}$, $X = {tx(X)}$."),
             ("$X$-ийн зүүн, баруун талыг нэг нэгээр нь чөлөөлөөрэй.", "Free $X$ from one side at a time."),
             [same(f"{ck(A_)}*{ck(X)}*{ck(B_)}", ck(C_))])


@D.kind("recall", 2, [(((2, 1), (1, 1)), ((1, 3), (0, 1))), (((1, 0), (4, 1)), ((3, 1), (2, 1))), (((0, 1), (-1, 2)), ((1, -2), (1, 0)))])
def _(a, b):
    a, b = M(*a), M(*b)
    r, w = b * a, a * b
    ent = M(*[tuple(a[i, j] * b[i, j] for j in (0, 1)) for i in (0, 1)])
    assert r != w
    return P(f"$A^{{-1}} = {tx(a)}$, $B^{{-1}} = {tx(b)}$. $(AB)^{{-1}}$ матрицыг олоорой.",
             f"$A^{{-1}} = {tx(a)}$ and $B^{{-1}} = {tx(b)}$. Find the matrix $(AB)^{{-1}}$.",
             K(r), [t_(K(w), "order", "$A^{-1}B^{-1}$-ийг бодсон байна. $AB$-г буцаахад сүүлд нь үйлчилсэн $A$-г түрүүлж буцаана.", "This is $A^{-1}B^{-1}$. To undo $AB$, the matrix $A$, which acted last, is undone first."),
                    t_(K(ent), "entrywise", "Харгалзах элементүүдийг нь үржүүлжээ. Мөрийг баганаар үржүүлнэ.", "The entries in the same places were multiplied. Multiply rows by columns."),
                    t_(K(a + b), "added", "Хоёр урвуу матрицыг нэмжээ. Тэдгээрийг үржүүлнэ.", "The two inverses were added. They have to be multiplied."), (K(r.T), "transposed")],
             (f"$AB$ нь эхлээд $B$, дараа нь $A$ үйлчилнэ гэсэн үг. Буцаахдаа эхлээд $A$-г, дараа нь $B$-г буцаана: $(AB)^{{-1}} = B^{{-1}}A^{{-1}} = {tx(b)}{tx(a)} = {tx(r)}$.",
              f"$AB$ means first $B$, then $A$. To go back, undo $A$ first and then $B$: $(AB)^{{-1}} = B^{{-1}}A^{{-1}} = {tx(b)}{tx(a)} = {tx(r)}$."),
             ("Оймс, гутлаа ямар дарааллаар өмсөж, ямар дарааллаар тайлдгаа бодоорой.", "Think of the order in which you put on socks and shoes, and the order in which you take them off."),
             [same(f"({ck(a)}.inv()*{ck(b)}.inv()).inv()", ck(r))])


@D.kind("explain", 2, [
    ("S", ("$AB = AC$ бол $B = C$.", "If $AB = AC$, then $B = C$."),
     ("$\\det A \\ne 0$ бол хоёр талыг зүүн талаас нь $A^{-1}$-ээр үржүүлж $B = C$ гарна. Харин $A = \\begin{pmatrix} 1 & 0 \\\\ 0 & 0 \\end{pmatrix}$ бол $B$, $C$-гийн зөвхөн доод мөр өөр байхад ч $AB = AC$. Иймд заримдаа үнэн.",
      "If $\\det A \\ne 0$, multiplying both sides by $A^{-1}$ on the left gives $B = C$. But for $A = \\begin{pmatrix} 1 & 0 \\\\ 0 & 0 \\end{pmatrix}$ we have $AB = AC$ even when $B$ and $C$ differ in the bottom row. So it is sometimes true."),
     {"A": ("Бүх элемент нь $0$ байх $A$ матриц дээр шалгаарай.", "Test it with the matrix $A$ whose entries are all $0$."), "N": ("$A$ нь нэгж матриц байх тохиолдолд шалгаарай.", "Test it with the identity matrix as $A$.")},
     [same("Matrix([[1,0],[0,0]])*Matrix([[1,2],[3,4]])", "Matrix([[1,0],[0,0]])*Matrix([[1,2],[5,6]])")]),
    ("A", ("$\\det A \\ne 0$ ба $BA = CA$ бол $B = C$.", "If $\\det A \\ne 0$ and $BA = CA$, then $B = C$."),
     ("$\\det A \\ne 0$ тул $A^{-1}$ оршино. $BA = CA$-гийн хоёр талыг баруун талаас нь $A^{-1}$-ээр үржүүлбэл $B = C$. Иймд үргэлж үнэн.",
      "As $\\det A \\ne 0$, the inverse $A^{-1}$ exists. Multiplying both sides of $BA = CA$ by $A^{-1}$ on the right gives $B = C$. So it is always true."),
     {"S": ("Биелэхгүй жишээ олдохгүй. $BA = CA$-г баруун талаас нь $A^{-1}$-ээр үржүүлээрэй.", "There is no example where it fails. Multiply $BA = CA$ by $A^{-1}$ on the right."), "N": ("$A$ нь нэгж матриц байх тохиолдолд шалгаарай.", "Test it with the identity matrix as $A$.")},
     ["Ne(Matrix([[2,1],[1,1]]).det(), 0)", same("Matrix([[1,2],[3,4]])*Matrix([[2,1],[1,1]])*Matrix([[2,1],[1,1]]).inv()", "Matrix([[1,2],[3,4]])")]),
    ("N", ("$\\det A = 0$ бөгөөд $AB$ нь нэгж матриц.", "$\\det A = 0$, and $AB$ is the identity matrix."),
     ("$\\det(AB) = \\det A \\cdot \\det B = 0$. Нэгж матрицын тодорхойлогч $1$ тул $AB$ нэгж матриц байж чадахгүй. Иймд хэзээ ч үнэн биш.",
      "$\\det(AB) = \\det A \\cdot \\det B = 0$. The identity matrix has determinant $1$, so $AB$ cannot be the identity matrix. It is never true."),
     {"A": ("Бүх элемент нь $0$ байх $A$ матриц дээр шалгаарай.", "Test it with the matrix $A$ whose entries are all $0$."), "S": ("Ийм жишээ олдохгүй. $AB$-гийн тодорхойлогч хэдтэй тэнцэхийг бодоорой.", "No such example exists. What is the determinant of $AB$?")},
     ["Eq((Matrix([[1,2],[2,4]])*Matrix([[5,3],[1,7]])).det(), 0)", "Eq(eye(2).det(), 1)"])])
def _(r, st, why, fb, chk):
    pre = ("$A$, $B$, $C$ нь $2 \\times 2$ хэмжээстэй матрицууд. ", "$A$, $B$ and $C$ are $2 \\times 2$ matrices. ") if "C" in st[0] else ("$A$, $B$ нь $2 \\times 2$ хэмжээстэй матрицууд. ", "$A$ and $B$ are $2 \\times 2$ matrices. ")
    p = often(r, st, why, fb, {"S": ("$A$ урвуутай, урвуугүй байх хоёр тохиолдлыг тусад нь бодоорой.", "Think separately about an $A$ that has an inverse and one that does not."), "A": ("$BA = CA$-гийн баруун талд байгаа $A$-г яаж арилгах вэ?", "How can you remove the $A$ on the right in $BA = CA$?"), "N": ("Хоёр матрицын тодорхойлогчийг харьцуулаарай.", "Compare the determinants of the two matrices.")}[r], chk)
    p["st"] = tuple(a + b for a, b in zip(pre, p["st"]))
    return p


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Систем ба тодорхойлогч", "Systems and determinants"),
         ("Систем бүр $AX = B$ хэлбэртэй. $\\det A \\ne 0$ бол Крамерын дүрмээр $x = \\frac{\\det A_x}{\\det A}$, $y = \\frac{\\det A_y}{\\det A}$. $A_x$, $A_y$ нь $A$-гийн эхний, хоёр дахь баганыг $B$-ээр сольсон матриц.", "Every system has the form $AX = B$. If $\\det A \\ne 0$, then by Cramer's rule $x = \\frac{\\det A_x}{\\det A}$ and $y = \\frac{\\det A_y}{\\det A}$. In $A_x$ and $A_y$ the first or the second column of $A$ is replaced by $B$."),
         ("Системийг урвуу матриц, Крамерын дүрмээр бодож, бүтцийг нь ашиглах.", "Solve systems with inverses and Cramer's rule, and use their structure."),
         ("Тооцоолохоос өмнө аль багана үнэхээр хэрэгтэйг хараарай.", "Before calculating, see which columns are really needed."))


@E.kind("find-the-mistake", 3, [(4, 3), (-3, -5), (6, Q(3, 2))])
def _(k, x):
    # the column B is added to the first column of A: det = det A + det A_x
    w = k + k*x
    A_ = M((1, 2), (3, 6 + k))
    B_ = A_ * sp.Matrix([x, 1])
    assert A_.det() == k and M((1 + B_[0], 2), (3 + B_[1], 6 + k)).det() == w and w == int(w)
    w = int(w)
    return P(f"Крамерын дүрмээр $x$-ийг олохдоо Сүрэн $A$ матрицын эхний баганыг $B$-ээр солихын оронд эхний багана дээр нь $B$-г нэмжээ. Гарсан матрицын тодорхойлогч ${w}$. $\\det A = {k}$ бол $x$-ийн зөв утгыг олоорой.",
             f"To find $x$ by Cramer's rule, Suren should have put $B$ in place of the first column of the matrix $A$, but he added $B$ to that column. The matrix he got has determinant ${w}$. Find the right value of $x$, given that $\\det A = {k}$.",
             n(x), [t_(n(Q(w, k)), "whole-det", "Сүрэнгийн тодорхойлогчийг $\\det A_x$ гэж үзжээ. Түүнд $\\det A$ өөрөө бас орсон байгаа.", "Suren's determinant was used as if it were $\\det A_x$. It also contains $\\det A$ itself."),
                    t_(n(w - k), "no-division", "Энэ бол $\\det A_x$. $\\det A$-д хуваах үлдсэн.", "That is $\\det A_x$. It still has to be divided by $\\det A$."),
                    t_(n(Q(w + k, k)), "sign", "$\\det A$-г хасахын оронд нэмжээ.", "$\\det A$ was added instead of subtracted.")],
             (f"$A$-гийн баганууд $(a,\\ c)$, $(b,\\ d)$, $B = (m,\\ n)$ гэе. Сүрэнгийн тодорхойлогч $(a + m)d - b(c + n) = (ad - bc) + (md - bn) = \\det A + \\det A_x$. Эндээс $\\det A_x = {w} - {par(k)} = {w - k}$, $x = {w - k} : {par(k)} = {rat(x)}$.",
              f"Let the columns of $A$ be $(a,\\ c)$ and $(b,\\ d)$, and let $B = (m,\\ n)$. Suren's determinant is $(a + m)d - b(c + n) = (ad - bc) + (md - bn) = \\det A + \\det A_x$. So $\\det A_x = {w} - {par(k)} = {w - k}$ and $x = {w - k} : {par(k)} = {rat(x)}$."),
             ("Матрицуудыг үсгээр бичээд, Сүрэнгийн тодорхойлогчийн хаалтыг нээгээрэй. Дотор нь ямар хоёр тодорхойлогч байна вэ?", "Write the matrices with letters and open the brackets in Suren's determinant. What two determinants are inside it?"),
             [f"Eq({ck([[1 + B_[0], 2], [3 + B_[1], 6 + k]])}.det(), {w})", f"Eq({ck([[B_[0], 2], [B_[1], 6 + k]])}.det()/({k}), {x})"])


@E.kind("multi-step", 2, [(5, 9, 2, 5, 2, 1), (-1, -1, -3, 4, -7, 2), (1, -2, 6, 2, -2, 1)])
def _(p, q, b, d, x, y):
    A_ = M((p, b), (q, d))
    B_ = A_ * sp.Matrix([x, y])
    k, kx = A_.det(), M((B_[0], b), (B_[1], d)).det()
    ky = M((p, B_[0]), (q, B_[1])).det()
    assert Q(kx, k) == x
    eq = lambda c, t, r: f"{c}x {'-' if t < 0 else '+'} {'' if abs(t) == 1 else abs(t)}y = {r}"
    return P(f"${cases(eq('p', b, B_[0]), eq('q', d, B_[1]))}$ системийн $p$, $q$ коэффициентүүд мэдэгдэхгүй, гэхдээ системийн матрицын тодорхойлогч ${k}$ гэж мэдэгдэж байна. $x$-ийг олоорой.",
             f"In the system ${cases(eq('p', b, B_[0]), eq('q', d, B_[1]))}$ the coefficients $p$ and $q$ are not known, but the determinant of the coefficient matrix is ${k}$. Find $x$.",
             n(x), [(n(kx), "no-division"), t_(n(-x), "sign", "Тэмдэг нь эсрэг байна. $B$ багана $A_x$-д эхний байранд орно.", "The sign is opposite. In $A_x$ the column $B$ stands in the first place."),
                    t_(n(Q(B_[0]*d + b*B_[1], k)), "plus", "$A_x$-ийн тодорхойлогчид хоёр үржвэрийг нэмжээ.", "The two products in the determinant of $A_x$ were added."),
                    t_(n(Q(1, x)), "upside-down", "Харьцааг урвуугаар нь бичжээ. $x = \\frac{\\det A_x}{\\det A}$.", "The quotient is upside down. $x = \\frac{\\det A_x}{\\det A}$.")],
             (f"$A_x$ матрицад $p$, $q$-гийн багана $B$-ээр солигдох тул тэдгээр хэрэггүй: $\\det A_x = \\det{mat((B_[0], b), (B_[1], d))} = {dx((B_[0], b, B_[1], d))} = {kx}$. $x = {kx} : {par(k)} = {x}$.",
              f"In $A_x$ the column of $p$ and $q$ is replaced by $B$, so they are not needed: $\\det A_x = \\det{mat((B_[0], b), (B_[1], d))} = {dx((B_[0], b, B_[1], d))} = {kx}$. $x = {kx} : {par(k)} = {x}$."),
             ("Крамерын дүрмээр $x$-ийг олоход матрицын аль багана солигдох вэ?", "In Cramer's rule for $x$, which column of the matrix is replaced?"),
             [f"Eq(({ck([[B_[0], b], [B_[1], d]])}.det())/({k}), {x})", f"Eq({ck(A_)}.det(), {k})"])


@E.kind("figure", 2, [(12, 3, -2), (5, -2, 4), (-4, Q(3, 2), 2)])
def _(k, x, y):
    kx, ky = k*x, k*y
    v = lambda s: f"$\\vec{{{s}}}$"
    tb = lambda h: table(h, [[v("a"), v("b"), n(k)], [v("c"), v("b"), n(kx)], [v("a"), v("c"), n(ky)]])
    return P(f"Гурван матрицын баганууд ба тодорхойлогчийг хүснэгтэд бичжээ.{tb(['Эхний багана', 'Хоёр дахь багана', 'Тодорхойлогч'])}$\\vec{{c}} = x\\vec{{a}} + y\\vec{{b}}$ бол $(x,\\ y)$ хосыг олоорой.",
             f"The table shows the columns and the determinants of three matrices.{tb(['First column', 'Second column', 'Determinant'])}Given that $\\vec{{c}} = x\\vec{{a}} + y\\vec{{b}}$, find the pair $(x,\\ y)$.",
             pr(x, y), [(pr(y, x), "swapped"),
                        t_(pr(kx, ky), "no-division", "Эхний тодорхойлогчид хуваагаагүй байна.", "These have not been divided by the first determinant."),
                        t_(pr(1/Q(x), 1/Q(y)), "upside-down", "Харьцааг урвуугаар нь авчээ. $\\vec{a}$, $\\vec{b}$-гийн тодорхойлогч хуваарьт байна.", "The quotients are upside down. The determinant with $\\vec{a}$ and $\\vec{b}$ goes below."),
                        t_(pr(-x, -y), "sign", "Тэмдэг нь эсрэг байна.", "The signs are opposite.")],
             (f"$\\vec{{c}} = x\\vec{{a}} + y\\vec{{b}}$ бол координатаар бичсэн систем бөгөөд системийн матрицын баганууд $\\vec{{a}}$, $\\vec{{b}}$. Крамерын дүрмээр $x = {kx} : {par(k)} = {rat(x)}$, $y = {ky} : {par(k)} = {rat(y)}$.",
              f"Written with components, $\\vec{{c}} = x\\vec{{a}} + y\\vec{{b}}$ is a system whose matrix has the columns $\\vec{{a}}$ and $\\vec{{b}}$. By Cramer's rule $x = {kx} : {par(k)} = {rat(x)}$ and $y = {ky} : {par(k)} = {rat(y)}$."),
             ("Векторын тэнцэтгэлийг координатаар бичвэл хоёр үл мэдэгдэгчтэй систем гарна.", "With components the vector equation becomes a system in two unknowns."),
             [f"Eq({kx}/Rational({k}), {x})", f"Eq({ky}/Rational({k}), {y})", f"Eq({ck([[x, 0], [y, 1]])}.det()*{k}, {kx})", f"Eq({ck([[1, x], [0, y]])}.det()*{k}, {ky})"])


@E.kind("multi-step", 3, [(2, 3, -2, 3, 7), (4, -1, 3, 1, 5), (3, 5, -4, 3, -2)])
def _(a, b, x, y, k):
    kx, ky, c = k*x, k*y, a*x + b*y
    f = l2(a, b)
    v = a*kx + b*ky
    assert Q(v, c) == k
    return P(f"Системийн эхний тэгшитгэл ${f} = {c}$. Хоёр дахь тэгшитгэлийг нь мэдэхгүй. Крамерын дүрэм хэрэглэхэд $\\det A_x = {kx}$, $\\det A_y = {ky}$ гарчээ. Системийн $(x,\\ y)$ шийдийг олоорой.",
             f"The first equation of a system is ${f} = {c}$. The second equation is not known. Cramer's rule gave $\\det A_x = {kx}$ and $\\det A_y = {ky}$. Find the solution $(x,\\ y)$ of the system.",
             pr(x, y), [t_(pr(kx, ky), "no-division", "Эдгээр нь тодорхойлогчид. $\\det A$-д хуваах үлдсэн.", "These are the determinants. They still have to be divided by $\\det A$."),
                        (pr(y, x), "swapped"), t_(pr(-x, -y), "sign", "Эхний тэгшитгэлд орлуулахад тэмдэг нь таарахгүй байна.", "The sign does not fit when you substitute in the first equation.")],
             (f"$\\det A = k$ гэвэл $x = \\frac{{{kx}}}{{k}}$, $y = \\frac{{{ky}}}{{k}}$. Эхний тэгшитгэлийг $k$-аар үржүүлбэл ${pq(a, kx)} {'-' if b < 0 else '+'} {pq(abs(b), ky)} = {rat(c)}k$, ${v} = {rat(c)}k$, $k = {k}$. $x = {x}$, $y = {y}$.",
              f"With $\\det A = k$ we have $x = \\frac{{{kx}}}{{k}}$ and $y = \\frac{{{ky}}}{{k}}$. Multiplying the first equation by $k$ gives ${pq(a, kx)} {'-' if b < 0 else '+'} {pq(abs(b), ky)} = {rat(c)}k$, ${v} = {rat(c)}k$, $k = {k}$. So $x = {x}$, $y = {y}$."),
             ("$x$ ба $y$-ийг мэдэгдэхгүй $\\det A$-аар илэрхийлж, эхний тэгшитгэлд орлуулаарай.", "Express $x$ and $y$ with the unknown $\\det A$ and substitute in the first equation."),
             [f"Eq({a}*({x}) + ({b})*({y}), {c})", f"Eq(({kx})*({y}), ({ky})*({x}))"])


@E.kind("figure", 3, [((2, 1), (1, -1), 6, 2), ((1, 2), (3, -2), 4, 6), ((1, 1), (1, -4), 5, 7)])
def _(u, v, p, q):
    A_ = M(u, v)
    k = abs(A_.det())
    s = Q(4*p*q, k)
    pts = [tuple(A_.inv() * sp.Matrix([e*p, f*q])) for e, f in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    assert shoe(pts) == s and s.q == 1 and all(abs(c) <= 6 for z in pts for c in z)
    L1, L2 = l2(*u), l2(*v)
    ls = f"${L1} = {p}$, ${L1} = -{p}$, ${L2} = {q}$, ${L2} = -{q}$"
    lines = [(Q(-w[0], w[1]), Q(e*r, w[1])) for w, r in ((u, p), (v, q)) for e in (1, -1)]
    return P(f"Зурагт {ls} гэсэн дөрвөн шулууныг дүрсэлжээ. Эдгээр шулуунаар хүрээлэгдсэн параллелограммын талбайг олоорой.",
             f"The figure shows the four lines {ls}. Find the area of the parallelogram they enclose.",
             n(s), [t_(n(4*p*q), "no-division", "Энэ бол $u$, $v$ координаттай хавтгай дахь тэгш өнцөгтийн талбай. Буцахдаа тодорхойлогчид хуваана.", "That is the area of the rectangle in the plane of $u$ and $v$. Going back means dividing by the determinant."),
                    t_(n(Q(p*q, k)), "quarter", f"$-{p}$-{_suffix(p, 'abl')} ${p}$ хүртэлх зай ${2*p}$ болохоос ${p}$ биш. Нөгөө тал нь ч мөн адил.", f"The distance from $-{p}$ to ${p}$ is ${2*p}$ and not ${p}$. The other side is the same."),
                    t_(n(4*p*q*k), "multiplied", "Тодорхойлогчоор үржүүлжээ. Тэгш өнцөгтөөс параллелограмм руу буцахдаа хуваана.", "It was multiplied by the determinant. Going back from the rectangle to the parallelogram means dividing.")],
             (f"$u = {L1}$, $v = {L2}$ гэвэл $M = {tx(A_)}$ матриц параллелограммыг $-{p} \\le u \\le {p}$, $-{q} \\le v \\le {q}$ тэгш өнцөгт рүү хувиргана. Түүний талбай ${2*p} \\cdot {2*q} = {4*p*q}$. $|\\det M| = {k}$ тул анхны талбай ${4*p*q} : {k} = {rat(s)}$.",
              f"With $u = {L1}$ and $v = {L2}$, the matrix $M = {tx(A_)}$ maps the parallelogram to the rectangle $-{p} \\le u \\le {p}$, $-{q} \\le v \\le {q}$. Its area is ${2*p} \\cdot {2*q} = {4*p*q}$. As $|\\det M| = {k}$, the area we started from is ${4*p*q} : {k} = {rat(s)}$."),
             (f"Оройнуудыг олох шаардлагагүй. $u = {L1}$, $v = {L2}$ гэж авбал параллелограмм ямар дүрс болох вэ?", f"You do not need the corners. What does the parallelogram become if you take $u = {L1}$ and $v = {L2}$?"),
             [f"Eq({4*p*q}/Abs({ck(A_)}.det()), {s})", f"Eq({shoe(pts)}, {s})"],
             fig=plane(lines=lines))


@E.kind("recall", 3, [(sp.sqrt(3), -1, 1, sp.sqrt(3), 4, 8), (sp.sqrt(2), -1, 1, sp.sqrt(2), 6, 3), (sp.sqrt(5), 2, 2, -sp.sqrt(5), 9, 18)])
def _(a, b, c, d, p, q):
    k = sp.expand(a*d - b*c)
    kx, ky = sp.expand(p*d - b*q), sp.expand(a*q - p*c)
    x, y = sp.expand(kx/k), sp.expand(ky/k)
    def f(v):  # the whole number first, then the root
        v = sp.expand(v)
        i = v.subs({sp.sqrt(j): 0 for j in (2, 3, 5)})
        w = v - i
        g = sp.latex(abs(w)).replace(" \\sqrt", "\\sqrt") if w else ""
        neg = w.could_extract_minus_sign()
        return (f"{i} {'-' if neg else '+'} {g}" if w else f"{i}") if i else ("-" if neg else "") + g
    t = lambda u, v, r: f"{'' if u == 1 else f(u)}x {'-' if v.could_extract_minus_sign() else '+'} {'' if abs(v) == 1 else f(abs(v))}y = {r}"
    m = lambda v: f"${f(sp.expand(v))}$"
    S1, S2 = t(sp.sympify(a), sp.sympify(b), p), t(sp.sympify(c), sp.sympify(d), q)
    return P(f"${cases(S1, S2)}$ системээс $x$-ийг олоорой. Хариуг язгуурыг нь үлдээж, хуваарьгүй бичээрэй.",
             f"Find $x$ from the system ${cases(S1, S2)}$. Leave the root in your answer and write it without a denominator.",
             m(x), [(m(kx), "no-division"),
                    t_(m((p*d + b*q)/k), "sign", "$\\det A_x$-ийн хоёр дахь үржвэрийг хасахын оронд нэмжээ.", "The second product of $\\det A_x$ was added instead of subtracted."),
                    t_(m(y), "y-not-x", "Энэ бол $y$-ийн утга.", "That is the value of $y$."),
                    t_(m(-x), "sign", "Тэмдэг нь эсрэг байна. $\\det A$-гийн тэмдгийг шалгаарай.", "The sign is opposite. Check the sign of $\\det A$.")],
             (f"$\\det A = {k}$: язгуурууд хоорондоо үржигдээд арилна. $\\det A_x = {f(kx)}$. Эндээс $x = {f(x)}$.",
              f"$\\det A = {k}$: the roots multiply together and disappear. $\\det A_x = {f(kx)}$. So $x = {f(x)}$."),
             ("Устгах аргаар эхлэхээс өмнө $\\det A$-г бодож үзээрэй.", "Work out $\\det A$ before you start eliminating."),
             [f"Eq(simplify(({sp.sstr(a)})*({sp.sstr(x)}) + ({sp.sstr(b)})*({sp.sstr(y)}) - {p}), 0)", f"Eq(simplify(({sp.sstr(c)})*({sp.sstr(x)}) + ({sp.sstr(d)})*({sp.sstr(y)}) - {q}), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тодорхойлогч тэг байх үе", "When the determinant is zero"),
          ("$\\det A = 0$ бол баганууд параллель, хавтгай бүхэлдээ нэг шулуун дээр буух бөгөөд систем цор ганц шийдтэй байж чадахгүй.", "If $\\det A = 0$, the columns are parallel, the whole plane lands on one line, and a system cannot have exactly one solution."),
          ("Урвуугүй матрицыг зураг, хүснэгт, системээр таньж, шийдийн тоог тогтоох.", "Recognise a matrix without an inverse in pictures, tables and systems, and find the number of solutions."),
          ("Эхлээд $\\det A = 0$ нөхцөлийг шалгаарай. Биелбэл хоёр тэгшитгэлийн зүүн тал пропорционал, баруун талыг тусад нь харьцуулна.", "First check $\\det A = 0$. If it holds, the left sides are proportional, and the right sides are compared separately."))


@F_.kind("figure", 2, [(Q(1, 2), 4, 3), (Q(-2), 3, 4), (Q(2, 3), 6, -2)])
def _(s, a, d):
    q, p = s*a, Q(d)/s
    assert d2(a, p, q, d) == 0
    return P(f"$M = {mat((a, 'p'), ('q', d))}$ матриц хавтгайн бүх цэгийг зурагт дүрсэлсэн шулуун дээр буулгадаг. $(p,\\ q)$ хосыг олоорой.",
             f"The matrix $M = {mat((a, 'p'), ('q', d))}$ sends every point of the plane to the line in the figure. Find the pair $(p,\\ q)$.",
             pr(p, q), [(pr(q, p), "swapped"),
                        t_(pr(s*d, Q(a)/s), "slope-inverted", "Налалтыг урвуугаар нь хэрэглэжээ. Багана бүрийн доод элементийг дээд элементэд нь хуваахад налалт гарна.", "The slope was used upside down. In each column the lower entry divided by the upper one gives the slope."),
                        t_(pr(-p, -q), "sign", "Тэмдэг нь эсрэг байна. Багануудыг цэг болгож зураг дээр шалгаарай.", "The signs are opposite. Mark the columns as points on the figure.")],
             (f"Зурагт шулуун $y = {l2(s, 0)}$. $(1,\\ 0)$, $(0,\\ 1)$ цэгүүд $({a},\\ q)$, $(p,\\ {d})$ дээр буух тул хоёр багана хоёулаа энэ шулуун дээр байна: $q = {rat(q)}$, $p = {rat(p)}$.",
              f"The line in the figure is $y = {l2(s, 0)}$. The points $(1,\\ 0)$ and $(0,\\ 1)$ go to $({a},\\ q)$ and $(p,\\ {d})$, so both columns lie on this line: $q = {rat(q)}$, $p = {rat(p)}$."),
             ("$(1,\\ 0)$ ба $(0,\\ 1)$ цэгүүд хаана буухыг матрицаас уншаарай.", "Read from the matrix where $(1,\\ 0)$ and $(0,\\ 1)$ go."),
             [f"Eq({ck([[a, p], [q, d]])}.det(), 0)", f"Eq(Rational({q})/{a}, {s})"], fig=plane(lines=[(s, 0)]))


@F_.kind("multi-step", 2, [((2, 4, 3, 6), (1, 5), 7, 2), ((-3, 1, 6, -2), (2, 3), 4, 9), ((5, -2, 10, -4), (4, 1), 8, 11)])
def _(m, p, k, y):
    A_ = M(m[:2], m[2:])
    im = A_ * sp.Matrix(p)
    assert A_.det() == 0 and A_ * sp.Matrix([k, y]) == im
    a, b = m[:2]
    dy = y - p[1]
    return P(f"$M = {tx(A_)}$ хувиргалтаар $P{vc(*p)}$ ба $Q(k,\\ {y})$ цэгүүд нэг цэг дээр буудаг. $k$-г олоорой.",
             f"The map with the matrix $M = {tx(A_)}$ sends the points $P{vc(*p)}$ and $Q(k,\\ {y})$ to the same point. Find $k$.",
             n(k), [t_(n(p[0]), "same-point", "Нэг цэг дээр буухын тулд $x$ координат тэнцүү байх шаардлагагүй. $P$ ба $Q$-гийн дүрсийг бодоод тэнцүүлээрэй.", "Two points can land together without having the same $x$-coordinate. Work out both images and make them equal."),
                    t_(n(p[0] + Q(b*dy, a)), "sign", "Гишүүнийг нөгөө тал руу зөөхдөө тэмдгийг нь солиогүй байна.", "A term was taken to the other side without changing its sign."),
                    t_(n(p[0] - Q(a*dy, b)), "slope-inverted", "$k$ ба мэдэгдэх координатын коэффициентийг сольжээ.", "The coefficients of $k$ and of the known coordinate were swapped."),],
             (f"$P$ цэг ${vc(*im)}$ дээр бууна. $Q$-гийн дүрсийн эхний координат: ${l2(a, 0, 'k')} {'-' if b*y < 0 else '+'} {abs(b*y)} = {im[0]}$, $k = {k}$. Хоёр дахь координат ч таарна, учир нь $\\det M = 0$, мөрүүд пропорционал.",
              f"The point $P$ goes to ${vc(*im)}$. For the first coordinate of the image of $Q$: ${l2(a, 0, 'k')} {'-' if b*y < 0 else '+'} {abs(b*y)} = {im[0]}$, $k = {k}$. The second coordinate fits too, because $\\det M = 0$ and the rows are proportional."),
             ("Хоёр цэгийн дүрсийн координатыг тэнцүүлээрэй.", "Make the coordinates of the two images equal."),
             [same(f"{ck(A_)}*{ck([[k], [y]])}", ck(im)), f"Eq({ck(A_)}.det(), 0)"])


@F_.kind("figure", 2, [((2, 3), 2, [(1, 2), (2, 1), (-2, -4), (3, 5), (-1, 2)]), ((2, -4), Q(-1, 2), [(2, 1), (4, -2), (-2, -1), (-4, 2), (-2, 4)]), ((1, -2), 3, [(1, 3), (3, 1), (-3, 1), (-1, -3), (2, 6)])])
def _(r, t, ps):
    ok = [L for L, (p, q) in zip("ABCDE", ps) if q == t*p]
    ls = lambda v: "$" + "$, $".join(v) + "$"
    inv = [L for L, (p, q) in zip("ABCDE", ps) if p == t*q]
    S_ = cases(f"{l2(*r)} = p", f"{l2(t*r[0], t*r[1])} = q")
    allr = [L for L in "ABCDE" if L not in ok]
    return P(f"${S_}$ систем $p$, $q$-гийн утгаас хамаарч шийдтэй ч, шийдгүй ч байж болно. Зурагт $(p,\\ q)$ хос тус бүрийг цэгээр тэмдэглэжээ. Систем шийдтэй байх бүх цэгийн үсгийг бичээрэй.",
             f"Depending on $p$ and $q$, the system ${S_}$ may or may not have solutions. Each point in the figure stands for a pair $(p,\\ q)$. Write the letters of all the points for which the system has solutions.",
             ls(ok), [t_(ls(ok[:1]), "one-only", "Өөр цэг ч бас нөхцөлийг хангана.", "There are other points that work too."),
                      t_(ls(allr), "opposite", "Эдгээр цэг дээр систем шийдгүй.", "At these points the system has no solution."),
                      t_(ls("ABCDE"), "always", "$\\det A = 0$ тул баруун тал дурын байж болохгүй.", "As $\\det A = 0$, the right sides cannot be just anything."),],
             (f"Хоёр дахь тэгшитгэлийн зүүн тал нь эхнийхийг ${rat(t)}$ гэсэн тоогоор үржүүлсэнтэй тэнцүү. Шийдтэй байхын тулд баруун тал нь ч мөн адил байна: $q = {l2(t, 0, 'p')}$. Энэ шулуун дээр {ls(ok)} цэгүүд оршино.",
              f"The left side of the second equation is ${rat(t)}$ times that of the first. For a solution the right sides must agree in the same way: $q = {l2(t, 0, 'p')}$. The points on this line are {ls(ok)}."),
             ("Хоёр тэгшитгэлийн зүүн талыг харьцуулаарай. $p$ ба $q$-гийн хооронд ямар хамаарал гарах вэ?", "Compare the left sides of the two equations. What does that say about $p$ and $q$?"),
             [f"Eq({ck([[r[0], r[1]], [t*r[0], t*r[1]]])}.det(), 0)"] + [f"Eq({t}*({p}), {q})" if L in ok else f"Ne({t}*({p}), {q})" for L, (p, q) in zip("ABCDE", ps)],
             fig=plane(points=[(*z, L) for z, L in zip(ps, "ABCDE")], x=(-6, 6), y=(-6, 6), xLabel="p", yLabel="q"))


@F_.kind("open", 3, [(6, 4, 9, 5), (4, 5, 6, 9), (3, 2, 5, -4)])
def _(a, b, c, d):
    v = [a, b, c, d]
    need = [Q(b*c, d), Q(a*d, c), Q(a*d, b), Q(b*c, a)]
    ok = [i for i in range(4) if need[i].q == 1]
    assert len(ok) == 1 and d2(*v)
    i = ok[0]
    put = lambda j, z: M(*[tuple((v[:j] + [z] + v[j + 1:])[r:r + 2]) for r in (0, 2)])
    R = put(i, need[i])
    # by trial: no other single whole number makes the determinant zero
    assert [(j, z) for j in range(4) for z in range(-200, 201) if put(j, z).det() == 0] == [(i, need[i])]
    w1, w2 = [j for j in range(4) if j != i][:2]
    x = [f"{rat(d)}x = {b*c}", f"{rat(c)}x = {a*d}", f"{rat(b)}x = {a*d}", f"{rat(a)}x = {b*c}"]
    mn = ["зүүн дээд", "баруун дээд", "зүүн доод", "баруун доод"]
    en = ["top left", "top right", "bottom left", "bottom right"]
    rest = [j for j in range(4) if j != i]
    fb = ("Тодорхойлогч нь тэг боловч шинэ элемент нь бүхэл тоо биш.", "The determinant is zero, but the new entry is not a whole number.")
    return P(f"$A = {mat((a, b), (c, d))}$ матрицын яг нэг элементийг өөр бүхэл тоогоор солиход урвуугүй матриц гарав. Шинэ матрицыг олоорой.",
             f"Exactly one entry of the matrix $A = {mat((a, b), (c, d))}$ was replaced by another integer, and the new matrix has no inverse. Find the new matrix.",
             K(R), [t_(K(put(w1, need[w1])), "not-whole", *fb), t_(K(put(i, -need[i])), "sign", "Шинэ элементийн тэмдэг эсрэг байна. $ad - bc = 0$ нөхцөлийг шалгаарай.", "The new entry has the wrong sign. Check $ad - bc = 0$."),
                    t_(K(put(w2, need[w2])), "not-whole", *fb)],
             (f"Урвуугүй матрицад $ad = bc$. Нэг элементийг $x$-ээр солиход нөгөө диагоналийн үржвэр хэвээр үлдэнэ. Байрлал бүрийг шалгавал: {', '.join(f'{mn[j]}: ${x[j]}$' for j in range(4))}. Зөвхөн {mn[i]} элементийн тэгшитгэл бүхэл шийдтэй: $x = {rat(need[i])}$.",
              f"A matrix without an inverse has $ad = bc$. When one entry is replaced by $x$, the product of the other diagonal stays the same. Test each place: {', '.join(f'{en[j]}: ${x[j]}$' for j in range(4))}. Only the {en[i]} entry gives an integer: $x = {rat(need[i])}$."),
             ("Аль элементийг сольсныг мэдэхгүй тул дөрвөн байрлалыг ээлжлэн шалгаарай. Тодорхойлогч тэг байх ёстой.", "You do not know what entry was replaced, so test the four places in turn. The determinant must be zero."),
             [f"Eq({ck(R)}.det(), 0)"] + [f"Ne(Mod({b*c if j in (0, 3) else a*d}, {abs([d, c, b, a][j])}), 0)" for j in rest])


@F_.kind("modelling", 2, [(12, 18, 16, 24, 3), (15, 21, 10, 14, 1), (20, 15, 24, 18, 0)])
def _(a, b, c, d, hide):
    assert a*d == b*c
    v = [a, b, c, d]
    ans = v[hide]
    s = [n(x) for x in v]
    s[hide] = "?"
    row, cl = hide // 2, hide % 2
    o, up, dg = v[2*row + 1 - cl], v[2*(1 - row) + cl], v[2*(1 - row) + 1 - cl]
    assert Q(o*up, dg) == ans
    tb = lambda h, r: table(h, [[r[0], s[0], s[1]], [r[1], s[2], s[3]]])
    return P(f"Хоёр ангийн сурагчид сургуульдаа явган эсвэл автобусаар ирдэг. Хүснэгт сурагчдын тоог харуулна.{tb(['Анги', 'Явган', 'Автобус'], ['Эхний', 'Хоёр дахь'])}Явган ирдэг сурагчдын эзлэх хувь хоёр ангид ижил. Хүснэгтийн тоонуудаас тогтох матрицын тодорхойлогчийг ашиглан дутуу тоог олоорой.",
             f"The pupils of two classes come to school on foot or by bus. The table shows the numbers of pupils.{tb(['Class', 'On foot', 'By bus'], ['First', 'Second'])}The percentage of pupils who walk is the same in both classes. Use the determinant of the matrix formed by the numbers in the table to find the missing number.",
             n(ans), [t_(n(up), "same-number", "Нөгөө ангийн тоог шууд авчээ. Ангиудын хэмжээ өөр тул хувь нь ижил болохгүй.", "The number of the other class was copied. The classes have different sizes, so the percentages would differ."),
                      t_(n(up + o - dg), "additive", "Ялгаврыг тэнцүүлжээ. Хувь тэнцүү байхад харьцаа нь тэнцүү байна.", "The differences were made equal. Equal percentages mean equal ratios."),
                      t_(n(o), "same-number", "Нэг ангийн хоёр тоог тэнцүү авчээ. Нөгөө ангид тэнцүү биш байна.", "The two numbers of one class were made equal. In the other class they are not.")],
             (f"Хувь ижил бол хүснэгтийн мөрүүд пропорционал, тодорхойлогч нь $0$. Диагоналийн хоёр үржвэр тэнцүү. Дутуу тоог $n$ гэвэл ${dg}n = {o} \\cdot {up}$, $n = {ans}$.",
              f"With equal percentages the rows of the table are proportional and the determinant is $0$. The two diagonal products are equal. With $n$ for the missing number, ${dg}n = {o} \\cdot {up}$, $n = {ans}$."),
             ("Хувь ижил үед хоёр мөр ямар холбоотой вэ? Тэгвэл тодорхойлогч хэд вэ?", "How are the two rows related when the percentages are equal? What is the determinant then?"),
             [f"Eq({ck([[a, b], [c, d]])}.det(), 0)", f"Eq(Rational({a},{a+b}), Rational({c},{c+d}))"])


@F_.kind("explain", 2, [
    ("S", ("$\\det A = 0$ бол $AX = B$ систем шийдгүй.", "If $\\det A = 0$, the system $AX = B$ has no solution."),
     ("$\\begin{cases} x + y = 1 \\\\ 2x + 2y = 3 \\end{cases}$ шийдгүй, харин $\\begin{cases} x + y = 1 \\\\ 2x + 2y = 2 \\end{cases}$ төгсгөлгүй олон шийдтэй. Хоёуланд нь $\\det A = 0$. Иймд заримдаа үнэн.",
      "$\\begin{cases} x + y = 1 \\\\ 2x + 2y = 3 \\end{cases}$ has no solution, but $\\begin{cases} x + y = 1 \\\\ 2x + 2y = 2 \\end{cases}$ has infinitely many. In both of them $\\det A = 0$. So it is sometimes true."),
     {"A": ("$B$-гийн хоёр элемент хоёулаа $0$ байвал яах вэ? $x = 0$, $y = 0$ шийд болно.", "What if both entries of $B$ are $0$? Then $x = 0$, $y = 0$ is a solution."), "N": ("Параллель хоёр шулууны систем дээр шалгаарай.", "Test it with the system of two parallel lines.")},
     ["Eq(Matrix([[1,1,1],[2,2,3]]).rank(), 2)", "Eq(Matrix([[1,1,1],[2,2,2]]).rank(), 1)"]),
    ("A", ("$AX = B$ систем хоёр өөр шийдтэй бол $\\det A = 0$.", "If the system $AX = B$ has two different solutions, then $\\det A = 0$."),
     ("$\\det A \\ne 0$ бол шийд нь зөвхөн $X = A^{-1}B$, өөрөөр хэлбэл цор ганц. Хоёр шийдтэй бол $\\det A \\ne 0$ байх боломжгүй. Иймд үргэлж үнэн.",
      "If $\\det A \\ne 0$, the only solution is $X = A^{-1}B$. With two solutions $\\det A \\ne 0$ is impossible. So it is always true."),
     {"S": ("Биелэхгүй жишээ олдохгүй. $\\det A \\ne 0$ үед систем хэдэн шийдтэй вэ?", "There is no example where it fails. How many solutions are there when $\\det A \\ne 0$?"), "N": ("$x + y = 1$, $2x + 2y = 2$ систем дээр шалгаарай.", "Test it with the system $x + y = 1$, $2x + 2y = 2$.")},
     ["Eq(Matrix([[1,1],[2,2]]).det(), 0)", "Eq(Matrix([[1,1,1],[2,2,2]]).rank(), 1)"]),
    ("N", ("$\\det A = 0$ бөгөөд $AX = B$ систем яг нэг шийдтэй.", "$\\det A = 0$, and the system $AX = B$ has exactly one solution."),
     ("$\\det A = 0$ бол зарим тэгээс ялгаатай $Y$ баганын хувьд $AY$ нь тэг багана болно. $X$ шийд бол $X + Y$ ч мөн шийд. Тиймээс шийд яг нэг байж чадахгүй. Иймд хэзээ ч үнэн биш.",
      "If $\\det A = 0$, there is a column $Y$, not zero, for which $AY$ is the zero column. If $X$ is a solution, so is $X + Y$. So there cannot be exactly one solution. It is never true."),
     {"A": ("Параллель хоёр шулууны систем дээр шалгаарай. Тэнд $\\det A = 0$, шийд байхгүй.", "Test it with the system of two parallel lines. There $\\det A = 0$ and there is no solution."), "S": ("Ийм жишээ олдохгүй. $\\det A = 0$ бол хоёр шулуун параллель эсвэл давхцана.", "No such example exists. With $\\det A = 0$ the two lines are parallel or the same.")},
     ["Eq(Matrix([[1,1],[2,2]]).det(), 0)", same("Matrix([[1,1],[2,2]])*Matrix([[1],[-1]])", "Matrix([[0],[0]])")])])
def _(r, st, why, fb, chk):
    p = often(r, st, why, fb, ("Хоёр тэгшитгэлийг хоёр шулуун гэж төсөөлөөрэй. $\\det A = 0$ үед тэдгээр хэрхэн байрлах вэ?", "Picture the two equations as two lines. How do they lie when $\\det A = 0$?"), chk)
    pre = ("$AX = B$ нь хоёр шугаман тэгшитгэл, хоёр үл мэдэгдэгчтэй систем бөгөөд $A$-гийн мөр бүр тэг биш элементтэй. ", "$AX = B$ is a system of two linear equations in two unknowns, and every row of $A$ has an entry that is not zero. ")
    p["st"] = tuple(a + b for a, b in zip(pre, p["st"]))
    return p


@F_.kind("compare", 3, [(1, 1, 2, "0.01", "2.01", "2.03"), (1, 1, 5, "0.02", "5.04", "5.1"), (2, 1, 6, "0.01", "6.02", "5.99")])
def _(a, b, c, e, d0, d1):
    e, d0, d1 = Q(e), Q(d0), Q(d1)
    sol = lambda d: ((c - b*(d - c)/e)/a, (d - c)/e)
    (x0, y0), (x, y) = sol(d0), sol(d1)
    pd = lambda u, v: f"$({dec(u)},\\ {dec(v)})$"
    ax = lambda k: l2(a, 0) + f" + {'' if k == 1 else dec(k)}y"
    S_ = lambda d: cases(f"{ax(Q(b))} = {c}", f"{ax(b + e)} = {dec(d)}")
    wy = y/10
    return P(f"${S_(d0)}$ системийн шийд ${pd(x0, y0)[1:-1]}$. Хоёр дахь тэгшитгэлийн баруун талыг хэмжиж олсон байв. Дахин хэмжихэд ${dec(d0)}$ биш, ${dec(d1)}$ болох нь тогтоогдов. Шинэ системийн $(x,\\ y)$ шийдийг олоорой.",
             f"The system ${S_(d0)}$ has the solution ${pd(x0, y0)[1:-1]}$. The right side of the second equation came from a measurement, and it turned out to be ${dec(d1)}$ and not ${dec(d0)}$. Find the solution $(x,\\ y)$ of the new system.",
             pd(x, y), [t_(pd(x0, y0), "unchanged", "Энэ бол хуучин шийд. Баруун талын өчүүхэн өөрчлөлт ч шийдийг өөрчилнө.", "That is the old solution. Even a tiny change on the right moves it."),
                        t_(pd((c - b*wy)/a, wy), "decimal", "Аравтын бутархайд хуваахдаа орны алдаа гаргажээ.", "A place was lost when dividing by the decimal."),
                        (pd(y, x), "swapped"),
                        t_(pd(x0, y0 + d1 - d0), "small-change", "Шийд баруун талтай адил бага зэрэг өөрчлөгдөнө гэж үзжээ. $\\det A$ маш бага тул өөрчлөлт олон дахин томорно.", "This assumes that the solution moves as little as the right side. As $\\det A$ is very small, the change is magnified many times.")],
             (f"Хоёр дахь тэгшитгэлээс эхнийхийг хасвал ${dec(e)}y = {dec(d1 - c)}$, $y = {dec(y)}$. Эхний тэгшитгэлээс $x = {dec(x)}$. $\\det A = {dec(a*e)}$ тэгтэй маш ойр, шулуунууд бараг параллель тул бага алдаа шийдийг хол зөөжээ.",
              f"Taking the first equation from the second gives ${dec(e)}y = {dec(d1 - c)}$, $y = {dec(y)}$. The first equation then gives $x = {dec(x)}$. $\\det A = {dec(a*e)}$ is very close to zero and the lines are almost parallel, so a small error moved the solution far."),
             ("Хоёр дахь тэгшитгэлээс эхнийхийг хасаарай.", "Take the first equation away from the second."),
             [f"Eq({a}*Rational({x}) + {b}*Rational({y}), {c})", f"Eq({a}*Rational({x}) + Rational({b + e})*Rational({y}), Rational({d1}))"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Буцаах: код, дүрс, үйл явц", "Going back: codes, figures, processes"),
         ("$A^{-1}$ нь $A$-гийн хийснийг буцаана. Хэд хэдэн алхмыг хамгийн сүүлчийнхээс нь эхэлж буцаана.", "$A^{-1}$ undoes what $A$ did. Several steps are undone from the last one back."),
         ("Дүн, дүрс, кодоос анхны утга руу урвуу матрицаар буцах.", "Go back from a result, an image or a code to the start with an inverse."),
         ("Эхлээд юу юу болсныг матрицаар бичээд, дараа нь урвуугаар нь үржүүлээрэй.", "First write what happened with a matrix, then multiply by its inverse."))


@G.kind("figure", 2, [(((2, 1), (1, 1)), (4, 2, 6, 1), "ьоахрн", "хонь", "baeltm", "lamb"),
                      (((3, 1), (2, 1)), (3, 5, 1, 6), "рамсоь", "морь", "lacsot", "colt"),
                      (((1, 2), (1, 3)), (5, 1, 4, 2), "асгрно", "нарс", "iesnpr", "pine")])
def _(m, s, amn, wmn, aen, wen):
    A_ = M(*m)
    c1, c2 = A_ * sp.Matrix(s[:2]), A_ * sp.Matrix(s[2:])
    I_ = A_.inv()
    rd = lambda al, q: "".join(al[i - 1] for i in q)
    assert rd(amn, s) == wmn and rd(aen, s) == wen, (amn, aen)
    assert len(set(amn)) == len(set(aen)) == 6 and len(set(s)) == 4
    al = lambda q: (rd(amn, q), rd(aen, q))
    tb = lambda h, L: table([h] + [n(i) for i in range(1, 7)], [["Үсэг" if h == "Тоо" else "Letter"] + list(L)])
    return P(f"Дөрвөн үсэгтэй үгийн үсгүүдийг хүснэгтийн дагуу тоогоор сольж, эхний хоёр тоог нэг багана, сүүлийн хоёр тоог өөр нэг багана болгожээ.{tb('Тоо', amn)}Багана бүрийг зүүн талаас нь $M = {tx(A_)}$ матрицаар үржүүлэхэд ${tx(c1)}$, ${tx(c2)}$ гарав. Анхны үгийг олоорой.",
             f"The letters of a four-letter word were replaced by numbers from the table. The first two numbers form one column and the last two form another.{tb('Number', aen)}Multiplying each column on the left by $M = {tx(A_)}$ gave ${tx(c1)}$ and ${tx(c2)}$. Find the word.",
             (wmn, wen), [t_(al(s[2:] + s[:2]), "pairs", "Хоёр баганын дарааллыг сольжээ.", "The two columns were read in the wrong order."),
                          t_(al((s[1], s[0], s[3], s[2])), "columns", "Багана бүрийг доороос нь дээш уншжээ. Дээд тоо нь эхний үсэг.", "Each column was read from the bottom up. The upper number is the first letter."),
                          t_(al(s[::-1]), "backwards", "Үгийг ард талаас нь уншжээ.", "The word was read backwards.")],
             (f"$M^{{-1}} = {tx(I_)}$. $M^{{-1}}{tx(c1)} = {col(*s[:2])}$, $M^{{-1}}{tx(c2)} = {col(*s[2:])}$. Тоонууд ${s[0]}$, ${s[1]}$, ${s[2]}$, ${s[3]}$, үг нь «{wmn}».",
              f"$M^{{-1}} = {tx(I_)}$. $M^{{-1}}{tx(c1)} = {col(*s[:2])}$, $M^{{-1}}{tx(c2)} = {col(*s[2:])}$. The numbers are ${s[0]}$, ${s[1]}$, ${s[2]}$, ${s[3]}$, and the word is “{wen}”."),
             ("Кодыг тайлахдаа $M$-ийн урвуу матрицыг ашиглаарай.", "Use the inverse of $M$ to undo the code."),
             [same(f"{ck(A_)}*{ck(M((s[0], s[2]), (s[1], s[3])))}", ck(M((c1[0], c2[0]), (c1[1], c2[1]))))])


@G.kind("figure", 3, [([(0, 0), (2, 0), (0, 2)], (2, 1, 1, 2), 2), ([(1, 0), (3, 0), (3, 1), (1, 1)], (1, 1, -1, 1), 3), ([(1, 1), (3, 1), (1, 2)], (-2, 0, 0, 2), 2)])
def _(s, m, back):
    k = abs(d2(*m))
    a = shoe(s)
    im = [(m[0]*x + m[1]*y, m[2]*x + m[3]*y) for x, y in s]
    assert shoe(im) == k*a
    r = a / Q(k)**back
    return P(f"Компьютер дэлгэц дээрх дүрсийг секунд тутам нэг л $M$ матрицаар хувиргана. Зурагт одоогийн дүрсийг улбар шараар, нэг секундийн дараах дүрсийг цэнхрээр дүрсэлжээ. Одоогоос ${back}$ секундийн өмнө дүрсийн талбай хэд байсан бэ?",
             f"Every second a computer maps the shape on its screen by the same matrix $M$. In the figure the shape now is orange and the shape one second later is blue. What was the area of the shape ${back}$ seconds ago?",
             n(r), [t_(n(a / k), "one-step", "Зөвхөн нэг секундийн өмнөх талбайг олжээ.", "That is the area only one second ago."),
                    t_(n(a * Q(k)**back), "forward", "Ирээдүй рүү тооцжээ. Буцахдаа талбайг хуваана.", "This goes into the future. Going back means dividing the area."),
                    t_(n(a / (k*back)), "added", "Коэффициентийг секундийн тоогоор үржүүлжээ. Секунд бүрд дахин хуваана.", "The factor was multiplied by the number of seconds. Divide again for each second."),
                    t_(n(k*a / Q(k)**back), "wrong-start", "Цэнхэр дүрсээс буцааж тоолжээ. Одоогийн дүрс нь улбар шар.", "This counts back from the blue shape. The shape now is the orange one.")],
             (f"Улбар шар дүрсийн талбай ${rat(a)}$, цэнхрийнх ${rat(k*a)}$ тул $|\\det M| = {k}$. Нэг секунд буцах бүрд талбай ${k}$ дахин багасна: ${rat(a)} : {k}^{back} = {rat(r)}$.",
              f"The orange shape has area ${rat(a)}$ and the blue one ${rat(k*a)}$, so $|\\det M| = {k}$. Each second back makes the area ${k}$ times smaller: ${rat(a)} : {k}^{back} = {rat(r)}$."),
             ("$M$ матрицыг олох шаардлагагүй. Хоёр дүрсийн талбайг харьцуулаарай.", "You do not need the matrix $M$. Compare the areas of the two shapes."),
             [f"Eq(Rational({a})/{k}**{back}, {r})", f"Eq({shoe(im)}/Rational({a}), {k})"],
             fig=images(s, (m[:2], m[2:]), (-6, 6), (-6, 6)))


@G.kind("figure", 3, [(((2, 1), (1, 1)), ((1, 2), (0, 1))), (((3, 1), (2, 1)), ((2, 1), (0, 1))), (((1, 2), (1, 3)), ((2, 0), (1, 1)))])
def _(m, k):
    M1, N1 = M(*m), M(*k)
    I_ = M1.inv()
    X = N1 * I_
    assert X * M1 == N1 and X != I_ * N1
    pts = {"P": (0, 0), "Q": (3, 2.4), "R": (6, 0)}
    obs = [*garrow(pts, "P", "Q", "M"), *garrow(pts, "P", "R", "N"), *garrow(pts, "Q", "R", "?")]
    return P(f"$P$ нь хавтгайн дурын цэг. $M = {tx(M1)}$ матриц $P$ цэгийг $Q$ цэг рүү, $N = {tx(N1)}$ матриц мөн $P$ цэгийг $R$ цэг рүү хувиргана (зураг). $P$ хаана ч байсан $Q$ цэгийг $R$ цэг рүү хувиргах матрицыг олоорой.",
             f"$P$ is any point of the plane. The matrix $M = {tx(M1)}$ takes $P$ to the point $Q$, and the matrix $N = {tx(N1)}$ takes the same point $P$ to the point $R$, as in the figure. Find the matrix that takes $Q$ to $R$ wherever $P$ is.",
             K(X), [t_(K(I_ * N1), "order", "Үржүүлэх дараалал эсрэг байна. Түрүүлж хийх үйлдлийн матриц баруун талд бичигдэнэ.", "The order is the wrong way round. The matrix of the step done first stands on the right."),
                    t_(K(N1 * M1), "not-undone", "$M$-ийг буцаасангүй. $Q$ цэгээс $P$ цэг рүү буцахад $M^{-1}$ хэрэгтэй.", "$M$ was not undone. Going from $Q$ back to $P$ needs $M^{-1}$."),
                    t_(K(M1 * N1.inv()), "wrong-way", "Энэ матриц эсрэгээр $R$ цэгийг $Q$ цэг рүү хувиргана.", "This matrix goes the other way, from $R$ to $Q$.")],
             (f"$Q$ цэгээс $P$ цэг рүү $M^{{-1}} = {tx(I_)}$ матриц буцаана. Дараа нь $N$ үйлчилнэ. Түрүүлж үйлчлэх матриц баруун талд бичигдэх тул хариу $NM^{{-1}} = {tx(N1)}{tx(I_)} = {tx(X)}$.",
              f"The matrix $M^{{-1}} = {tx(I_)}$ goes back from $Q$ to $P$. Then $N$ acts. The matrix that acts first stands on the right, so the answer is $NM^{{-1}} = {tx(N1)}{tx(I_)} = {tx(X)}$."),
             ("Зураг дээр $Q$ цэгээс $R$ цэг рүү $P$ цэгээр дамжиж яваарай. Аль сумын эсрэг явах вэ?", "In the figure go from $Q$ to $R$ through $P$. What arrow do you follow backwards?"),
             [same(f"{ck(X)}*{ck(M1)}", ck(N1))], fig=geo_fig(pts, obs, show="PQR", height=170))


@G.kind("modelling", 3, [((8, 3), (2, 7), 100, 60), ((9, 2), (1, 8), 80, 120), ((6, 1), (4, 9), 150, 50)])
def _(r1, r2, x, y):
    A_ = M(r1, r2) / 10
    now = A_ * sp.Matrix([x, y])
    fut = A_ * now
    assert all(v.is_integer for v in now) and r1[0] + r2[0] == r1[1] + r2[1] == 10
    assert all((Q(c, 10)*v).is_integer for c, v in ((r1[0], x), (r1[1], y)))
    p = lambda v: f"${10*v}\\%$"
    pd = lambda u, v: f"$({dec(u)},\\ {dec(v)})$"
    tb = lambda h, a, b: table(h, [[a, p(r1[0]), p(r1[1])], [b, p(r2[0]), p(r2[1])]])
    return P(f"Адуу $A$, $B$ хоёр хөндийд бэлчинэ. Өдрийн турш зарим нь нөгөө хөндий рүү шилждэг. Хүснэгтэд өглөө нэг хөндийд байсан адууны хэдэн хувь нь орой хаана байхыг харуулжээ.{tb(['Орой', 'Өглөө $A$-д байсан', 'Өглөө $B$-д байсан'], '$A$-д', '$B$-д')}Өнөө орой $A$ хөндийд ${now[0]}$, $B$ хөндийд ${now[1]}$ адуу байна. Өнөө өглөө $A$, $B$ хөндийд байсан адууны тоог $(x,\\ y)$ хосоор бичээрэй.",
             f"Horses graze in two valleys, $A$ and $B$, and during the day some of them cross to the other valley. The table shows where the horses of each valley are in the evening, as a percentage of their number in the morning.{tb(['In the evening', 'Morning in $A$', 'Morning in $B$'], 'in $A$', 'in $B$')}This evening there are ${now[0]}$ horses in valley $A$ and ${now[1]}$ in valley $B$. Write the numbers of horses that were in $A$ and in $B$ this morning as a pair $(x,\\ y)$.",
             pr(x, y), [t_(pd(*fut), "forward", "Энэ бол дахин нэг өдрийн дараах тооцоо. Өглөө рүү буцах хэрэгтэй.", "This goes one more day forward. You have to go back to the morning."),
                        (pr(y, x), "swapped"),
                        t_(pr(now[0], now[1]), "unchanged", "Энэ бол оройн тоо.", "Those are the numbers in the evening."),],
             (f"$M = {mat(*[[dec(v) for v in rows(A_)[i]] for i in (0, 1)])}$ бол $M{col('x', 'y')} = {tx(now)}$. $\\det M = {dec(A_.det())}$. Крамерын дүрмээр $x = \\frac{{{dec(d2(now[0], A_[0, 1], now[1], A_[1, 1]))}}}{{{dec(A_.det())}}} = {x}$, $y = \\frac{{{dec(d2(A_[0, 0], now[0], A_[1, 0], now[1]))}}}{{{dec(A_.det())}}} = {y}$.",
              f"With $M = {mat(*[[dec(v) for v in rows(A_)[i]] for i in (0, 1)])}$ we have $M{col('x', 'y')} = {tx(now)}$ and $\\det M = {dec(A_.det())}$. By Cramer's rule $x = \\frac{{{dec(d2(now[0], A_[0, 1], now[1], A_[1, 1]))}}}{{{dec(A_.det())}}} = {x}$, $y = \\frac{{{dec(d2(A_[0, 0], now[0], A_[1, 0], now[1]))}}}{{{dec(A_.det())}}} = {y}$."),
             ("Өглөөний тоог $x$, $y$ гээд, оройн тоог хувиар илэрхийлсэн хоёр тэгшитгэл бичээрэй.", "Let $x$ and $y$ be the numbers in the morning and write the evening numbers with the percentages."),
             [same(f"{ck(A_)}*{ck([[x], [y]])}", ck(now)), f"Eq({x} + {y}, {now[0] + now[1]})"])


@G.kind("modelling", 2, [((3, 4), (5, 7), ((4, 3), (2, 5), (6, 1))), ((2, 5), (3, 8), ((3, 4), (7, 2), (5, 6))), ((5, 8), (7, 11), ((2, 4), (6, 3), (3, 1)))])
def _(w, c, days):
    A_ = M(w, c)
    T = [A_ * sp.Matrix(d) for d in days]
    X, Y = sum(d[0] for d in days), sum(d[1] for d in days)
    s1, s2 = sum(t[0] for t in T), sum(t[1] for t in T)
    I_ = A_.inv()
    assert I_[1, 0]*s1 + I_[1, 1]*s2 == Y
    tb = lambda h: table(h, [[n(i + 1), n(t[0]), n(t[1])] for i, t in enumerate(T)])
    return P(f"Нэг жижиг хайрцаг ${w[0]}$ кг, том хайрцаг ${w[1]}$ кг жинтэй. Жижгийг хүргэхэд ${c[0]}$ мянган ₮, томыг хүргэхэд ${c[1]}$ мянган ₮ төлнө. Гурван өдрийн нийт жин ба төлбөрийг хүснэгтэд бичжээ.{tb(['Өдөр', 'Жин (кг)', 'Төлбөр (мянган ₮)'])}Гурван өдөрт нийтдээ хэдэн том хайрцаг хүргэсэн бэ?",
             f"A small box weighs ${w[0]}$ kg and a large one ${w[1]}$ kg. Delivering a small box costs ${c[0]}$ thousand ₮ and a large one ${c[1]}$ thousand ₮. The table shows the total mass and the total cost for three days.{tb(['Day', 'Mass (kg)', 'Cost (thousand ₮)'])}How many large boxes were delivered in the three days altogether?",
             n(Y), [t_(n(X), "other-unknown", "Энэ бол жижиг хайрцгийн тоо.", "That is the number of small boxes."),
                    t_(n(X + Y), "total", "Энэ бол бүх хайрцгийн тоо.", "That is the number of all the boxes."),
                    t_(n(days[0][1]), "one-day", "Зөвхөн эхний өдрийг тооцжээ.", "Only the first day was counted."),
                    t_(n(days[0][1] + days[1][1]), "two-days", "Гурав дахь өдрийг орхижээ.", "The third day was left out.")],
             (f"Гурван өдрийг нэг том ачаа гэж үзье. Нийт жин ${s1}$ кг, нийт төлбөр ${s2}$ мянган ₮. $M = {tx(A_)}$, $M^{{-1}} = {tx(I_)}$. Том хайрцгийн тоо $M^{{-1}}$-ийн хоёр дахь мөрөөр гарна: ${pq(I_[1, 0], s1)} + {pq(I_[1, 1], s2) if I_[1, 1] > 0 else f'({I_[1, 1]}) \\cdot {s2}'} = {Y}$.",
              f"Treat the three days as one big load. The total mass is ${s1}$ kg and the total cost ${s2}$ thousand ₮. $M = {tx(A_)}$, $M^{{-1}} = {tx(I_)}$. The number of large boxes comes from the second row of $M^{{-1}}$: ${pq(I_[1, 0], s1)} + {pq(I_[1, 1], s2) if I_[1, 1] > 0 else f'({I_[1, 1]}) \\cdot {s2}'} = {Y}$."),
             ("Өдөр бүрийг тусад нь бодох шаардлагагүй. Баганын нийлбэрүүдийг эхлээд олоорой.", "You do not have to solve for each day. Add up the columns first."),
             [same(f"{ck(A_)}*{ck([[X], [Y]])}", ck([[s1], [s2]]))])


@G.kind("multi-step", 2, [((2, 1, 1, 1), (3, -2), (2, 1)), ((3, 2, 1, 1), (-1, 4), (-2, 3)), ((1, 2, 1, 3), (5, 1), (4, -1))])
def _(m, t, p):
    A_ = M(m[:2], m[2:])
    q = A_ * sp.Matrix(p) + sp.Matrix(t)
    I_ = A_.inv()
    w = I_ * q - sp.Matrix(t)
    st = q - sp.Matrix(t)
    return P(f"$P$ цэгийг эхлээд $M = {tx(A_)}$ матрицаар хувиргаж, дараа нь гарсан цэгийг $\\vec{{t}} = {vc(*t)}$ вектороор зөөхөд ${vc(*q)}$ цэгт буужээ. $P$ цэгийн координатыг олоорой.",
             f"The point $P$ is first mapped by the matrix $M = {tx(A_)}$, and then the result is moved by the vector $\\vec{{t}} = {vc(*t)}$. It ends at the point ${vc(*q)}$. Find the coordinates of $P$.",
             pr(*p), [t_(pr(*w), "order", "Матрицыг түрүүлж буцаажээ. Хамгийн сүүлд хийсэн зөөлтийг эхэлж буцаана.", "The matrix was undone first. Undo the move first, because it was done last."),
                      t_(pr(*(I_ * q)), "lost-step", "Векторын зөөлтийг буцаагаагүй байна.", "The move by the vector was not undone."),
                      t_(pr(*(I_ * (q + sp.Matrix(t)))), "sign", "Векторыг хасахын оронд нэмжээ.", "The vector was added instead of subtracted."), (pr(p[1], p[0]), "swapped")],
             (f"Эхлээд зөөлтийг буцаана: ${vc(*q)} - {vc(*t)} = {vc(*st)}$. Дараа нь $M^{{-1}} = {tx(I_)}$: $M^{{-1}}{tx(st)} = {col(*p)}$. $P{vc(*p)}$.",
              f"First undo the move: ${vc(*q)} - {vc(*t)} = {vc(*st)}$. Then use $M^{{-1}} = {tx(I_)}$: $M^{{-1}}{tx(st)} = {col(*p)}$. $P{vc(*p)}$."),
             ("Аль алхам сүүлд хийгдсэн бэ? Түүнээс эхлээрэй.", "What step was done last? Start with that one."),
             [same(f"{ck(A_)}*{ck([[p[0]], [p[1]]])} + {ck([[t[0]], [t[1]]])}", ck(q))])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Чанарууд ба зүй тогтол", "Properties and patterns"),
         ("$\\det(AB) = \\det A \\cdot \\det B$, $\\det(A^{-1}) = \\frac{1}{\\det A}$. $2 \\times 2$ хэмжээстэй матрицыг $k$-аар үржүүлэхэд тодорхойлогч $k^2$ дахин өөрчлөгдөнө.", "$\\det(AB) = \\det A \\cdot \\det B$ and $\\det(A^{-1}) = \\frac{1}{\\det A}$. Multiplying a $2 \\times 2$ matrix by $k$ multiplies its determinant by $k^2$."),
         ("Элементүүдийг олохгүйгээр тодорхойлогч, урвуу матрицын чанараар бодох.", "Use the properties of determinants and inverses without finding the entries."),
         ("Үл мэдэгдэх матрицыг өөрийг нь олох гэж яарахгүй. Асуусан зүйл түүний ямар чанараас хамаарахыг хараарай.", "Do not rush to find the unknown matrix. See what property of it the answer depends on."))


@H.kind("recall", 2, [(3, -2, 2, -1, 2), (-3, 5, 3, -1, 1), (3, -6, -2, 2, -1)])
def _(da, db, k, i, j):
    r = Q(k)**2 * Q(da)**i * Q(db)**j
    sup = lambda s, e: s if e == 1 else f"{s}^{{{e}}}"
    ex_ = f"{k}{sup('A', i)}{sup('B', j)}"
    p = lambda v, e: par(v) if e == 1 else par(Q(1, v)) if e == -1 else f"{par(v)}^{e}"
    mis = Q(k) * Q(da)**i * Q(db)**j
    return P(f"$A$, $B$ нь $2 \\times 2$ хэмжээстэй матрицууд, $\\det A = {da}$, $\\det B = {db}$. $\\det\\left({ex_}\\right)$ тодорхойлогчийг олоорой.",
             f"$A$ and $B$ are $2 \\times 2$ matrices with $\\det A = {da}$ and $\\det B = {db}$. Find $\\det\\left({ex_}\\right)$.",
             n(r), [t_(n(mis), "scalar", f"${k}$ тоо хоёр мөрийг хоёуланг нь үржүүлдэг тул тодорхойлогчид квадратаараа орно.", f"The number ${k}$ multiplies both rows, so it enters the determinant as a square."),
                    t_(n(-r), "sign", "Тэмдгийг дахин шалгаарай.", "Check the sign again."),
                    t_(n(Q(k)**2 * da * db), "powers", "Матрицуудын зэргийг тооцсонгүй.", "The powers of the matrices were left out."),
                    t_(n(Q(da)**i * Q(db)**j), "scalar", f"${k}$ гэсэн үржигдэхүүнийг орхижээ.", f"The factor ${k}$ was left out.")],
             (f"$\\det\\left({ex_}\\right) = {par(k)}^2 \\cdot {p(da, i)} \\cdot {p(db, j)} = {rat(r)}$.", f"$\\det\\left({ex_}\\right) = {par(k)}^2 \\cdot {p(da, i)} \\cdot {p(db, j)} = {rat(r)}$."),
             ("Тоон үржигдэхүүн, урвуу, зэрэг тус бүр тодорхойлогчид хэрхэн нөлөөлөх вэ?", "What does each do to the determinant: the number in front, the inverse, the power?"),
             [f"Eq(({k}*Matrix([[{da},0],[0,1]])**({i})*Matrix([[1,0],[1,{db}]])**({j})).det(), {r})"])


@H.kind("multi-step", 3, [(((2, 1), (3, 0)), 5), (((1, -1), (1, 1)), 7), (((1, 3), (2, 1)), 4)])
def _(T, D_):
    N = M(*T)
    k = N.det()
    r = k * D_
    e = lambda i, x, y: l2(T[i][0], T[i][1], x, y)
    B_ = mat((e(0, "a", "c"), e(0, "b", "d")), (e(1, "a", "c"), e(1, "b", "d")))
    s = T[0][0]*T[1][1] + T[0][1]*T[1][0]
    return P(f"${mat(('a', 'b'), ('c', 'd'))}$ матрицын тодорхойлогч ${D_}$. ${B_}$ матрицын тодорхойлогчийг олоорой.",
             f"The determinant of ${mat(('a', 'b'), ('c', 'd'))}$ is ${D_}$. Find the determinant of ${B_}$.",
             n(r), [t_(n(-r), "sign", "Хэмжээ нь зөв, тэмдэг нь эсрэг байна. Үржвэрүүдийн дарааллыг шалгаарай.", "The size is right but the sign is opposite. Check the order of the products."),
                    t_(n(D_), "unchanged", "Энэ өөрчлөлт тодорхойлогчийг хадгалахгүй. Хаалтыг нээж шалгаарай.", "This change does not keep the determinant. Open the brackets and check."),
                    t_(n(s * D_) if s else n(2*r), "plus" if s else "arith", *(("Коэффициентүүдийн матрицын тодорхойлогчид нэмэх тэмдэг хэрэглэжээ.", "A plus sign was used in the determinant of the coefficients.") if s else ("Хоёр дахин их гарчээ. Хаалтыг дахин нээгээрэй.", "This is twice too large. Open the brackets again."))),
                    t_(n(2*r), "arith", "Хоёр дахин их гарчээ. Хаалтыг дахин нээгээрэй.", "This is twice too large. Open the brackets again.")],
             (f"Шинэ матрицын мөр бүр нь хуучин мөрүүдийг тоогоор үржүүлж нэмсэн мөр тул ${B_} = {tx(N)}{mat(('a', 'b'), ('c', 'd'))}$. Тодорхойлогчид үржигдэнэ: ${pq(k, D_)} = {r}$.",
              f"The new rows are combinations of the old rows, so ${B_} = {tx(N)}{mat(('a', 'b'), ('c', 'd'))}$. The determinants multiply: ${pq(k, D_)} = {r}$."),
             ("Шинэ матрицыг хоёр матрицын үржвэр болгон бичиж үзээрэй.", "Try to write the new matrix as a product of two matrices."),
             [f"Eq(expand(({ck(N)}*Matrix([[a, b],[c, d]])).det() - ({k})*(a*d - b*c)), 0)", f"Eq({k}*{D_}, {r})"])


@H.kind("multi-step", 3, [(1, 5, 1), (-1, 6, -1), (2, 7, 2)])
def _(D_, t, c):
    # A + c A^-1 with c = det A is A + (swapped and sign-changed A) = t * identity
    T = lambda *v: K(M(*v))
    ex_ = {1: "A + A^{-1}", -1: "A - A^{-1}", 2: "A + 2A^{-1}"}[c]
    adj = {1: "A^{-1}", -1: "-A^{-1}", 2: "2A^{-1}"}[c]
    a = sp.Symbol("a")
    A_ = M((2, 1), (2*(t - 2) - D_, t - 2))
    assert A_.det() == D_ and A_ + c*A_.inv() == t*sp.eye(2)
    return P(f"$2 \\times 2$ хэмжээстэй $A$ матрицын тодорхойлогч ${D_}$, гол диагоналийн элементүүдийн нийлбэр ${t}$. ${ex_}$ матрицыг олоорой.",
             f"A $2 \\times 2$ matrix $A$ has determinant ${D_}$, and the entries on its main diagonal add up to ${t}$. Find the matrix ${ex_}$.",
             T((t, 0), (0, t)), [t_(T((t, t), (t, t)), "all-same", "Эсрэг диагоналийн элемент бүр эсрэг тэмдэгтэй тоотойгоо нэмэгдэх тул тэг болно.", "On the other diagonal each entry meets its opposite, so the sum is zero there."),
                                 t_(T((2*t, 0), (0, 2*t)), "doubled", "Диагональ дээр $a + d$ нэг л удаа гарна.", "On the diagonal $a + d$ appears only once."),
                                 t_(T((0, t), (t, 0)), "swapped", "Гол ба эсрэг диагоналийг сольжээ.", "The two diagonals are swapped."),],
             (f"$A = {mat(('a', 'b'), ('c', 'd'))}$ бол $\\det A = {D_}$ тул ${adj} = {mat(('d', '-b'), ('-c', 'a'))}$. Эндээс ${ex_} = {mat(('a + d', 0), (0, 'a + d'))} = {mat((t, 0), (0, t))}$.",
              f"With $A = {mat(('a', 'b'), ('c', 'd'))}$ and $\\det A = {D_}$ we have ${adj} = {mat(('d', '-b'), ('-c', 'a'))}$. So ${ex_} = {mat(('a + d', 0), (0, 'a + d'))} = {mat((t, 0), (0, t))}$."),
             ("$A$-г үсгээр бичээд урвуу матрицын дүрмийг хэрэглээрэй.", "Write $A$ with letters and use the rule for the inverse."),
             [same(f"{ck(A_)} + ({c})*{ck(A_)}.inv()", ck([[t, 0], [0, t]])), f"Eq({ck(A_)}.det(), {D_})"])


@H.kind("open", 3, [(5, 6), (-3, 12), (2, -9)])
def _(t, k):
    C_ = M((1, t), (0, k))
    dv = [z for z in range(-abs(k), abs(k) + 1) if z and k % z == 0]
    # every divisor z really occurs: A = (1, 0; 0, z), B = (1, t; 0, k/z)
    assert all(M((1, 0), (0, z)) * M((1, t), (0, k // z)) == C_ for z in dv)
    N = len(dv)
    pos = "$, $".join(str(z) for z in dv if z > 0)
    return P(f"$A$, $B$ нь бүх элемент нь бүхэл тоо байх $2 \\times 2$ хэмжээстэй матрицууд. $AB = {tx(C_)}$. $\\det A$ нийт хэдэн өөр утга авч болох вэ?",
             f"$A$ and $B$ are $2 \\times 2$ matrices, and all their entries are integers. $AB = {tx(C_)}$. How many different values can $\\det A$ take?",
             n(N), [t_(n(N // 2), "positive-only", "Зөвхөн эерэг утгуудыг тоолжээ. Тодорхойлогч сөрөг ч байж болно.", "Only the positive values were counted. A determinant can be negative too."),
                    t_(n(N - 2), "trivial", f"Хоёр утгыг орхижээ. $1$, $-1$, ${k}$, ${-k}$ ч мөн тохирно.", f"Two values were left out. $1$, $-1$, ${k}$ and ${-k}$ are possible too."),
                    t_(n(2*abs(k)), "all-integers", f"$-{abs(k)}$-{_suffix(abs(k), 'abl')} ${abs(k)}$ хүртэлх тэгээс ялгаатай бүх бүхэл тоог тоолжээ. $\\det A$ нь ${k}$ гэсэн тооны хуваагч байна.", f"All the integers from $-{abs(k)}$ to ${abs(k)}$ except zero were counted. $\\det A$ has to be a divisor of ${k}$.")],
             (f"$\\det A \\cdot \\det B = \\det(AB) = {k}$. Элементүүд бүхэл тул хоёр тодорхойлогч бүхэл, иймд $\\det A$ нь ${k}$ гэсэн тооны хуваагч. Хуваагч $z$ бүр тохирно: $A = {mat((1, 0), (0, 'z'))}$, $B = {mat((1, t), (0, f'\\frac{{{k}}}{{z}}'))}$. Эерэг хуваагчид ${pos}$, тус бүр сөрөг тэмдэгтэйгээ хамт нийт ${N}$ утга.",
              f"$\\det A \\cdot \\det B = \\det(AB) = {k}$. The entries are integers, so both determinants are integers and $\\det A$ is a divisor of ${k}$. Every divisor $z$ is possible: $A = {mat((1, 0), (0, 'z'))}$, $B = {mat((1, t), (0, f'\\frac{{{k}}}{{z}}'))}$. The positive divisors are ${pos}$, and with the negative ones there are ${N}$ values."),
             ("Бүхэл элементтэй матрицын тодорхойлогч ямар тоо байх вэ? $\\det A \\cdot \\det B$ хэдтэй тэнцүү вэ?", "What kind of number is the determinant of a matrix with integer entries? What is $\\det A \\cdot \\det B$?"),
             [f"Eq({ck(C_)}.det(), {k})", f"Eq(2*divisor_count({abs(k)}), {N})"])


@H.kind("multi-step", 3, [(-5, 3), (4, 2), (-3, -6)])
def _(m, k):
    # A^2 + mA = k times the identity, so A(A + m) = k and A^-1 = (1/k)A + (m/k)
    p, q = Q(1, k), Q(m, k)
    A_ = M((0, 1), (k, -m))
    e = f"A^2 {sg(m)}A"
    assert A_**2 + m*A_ == k*sp.eye(2) and A_.inv() == p*A_ + q*sp.eye(2)
    return P(f"$A$ нь $2 \\times 2$ хэмжээстэй матриц. ${e}$ матриц нь нэгж матрицыг ${k}$ гэсэн тоогоор үржүүлсэнтэй тэнцүү. Ийм $A$ матриц бүрийн хувьд $A^{{-1}}$ нь $pA$ матриц дээр нэгж матрицыг $q$ тоогоор үржүүлж нэмсэнтэй тэнцүү. $(p,\\ q)$ хосыг олоорой.",
             f"$A$ is a $2 \\times 2$ matrix, and ${e}$ is equal to ${k}$ times the identity matrix. For every such $A$ the inverse $A^{{-1}}$ is equal to $pA$ plus $q$ times the identity matrix. Find the pair $(p,\\ q)$.",
             pr(p, q), [t_(pr(1, m), "no-division", f"Баруун талын ${k}$ гэсэн үржигдэхүүнд хуваагаагүй байна.", f"The factor ${k}$ on the right was not divided out."),
                        t_(pr(p, m), "half-done", "Зөвхөн эхний гишүүнийг хуваажээ. Хоёр гишүүнийг хоёуланг нь хуваана.", "Only the first term was divided. Both terms have to be divided."),
                        t_(pr(p, -q), "sign", "Хоёр дахь тооны тэмдэг эсрэг байна. $A$-г хаалтын гадна гаргахад тэмдэг нь хэвээр үлдэнэ.", "The sign of the second number is wrong. It stays the same when $A$ is taken out of the bracket.")],
             (f"$A$-г зүүн талаас нь хаалтын гадна гаргавал хаалт дотор $A$ дээр нэгж матрицыг ${m}$ гэсэн тоогоор үржүүлж нэмсэн матриц үлдэнэ. Энэ хоёрын үржвэр нэгж матрицыг ${k}$ гэсэн тоогоор үржүүлсэнтэй тэнцүү. Хаалт доторх матрицыг ${k}$ гэсэн тоонд хуваавал $A^{{-1}}$ гарна: $p = {rat(p)}$, $q = {rat(q)}$.",
              f"Take $A$ out of the bracket on the left. What stays in the bracket is $A$ plus ${m}$ times the identity matrix. The product of these two is ${k}$ times the identity matrix. So dividing the matrix in the bracket by ${k}$ gives $A^{{-1}}$: $p = {rat(p)}$, $q = {rat(q)}$."),
             ("$A$-г юугаар үржүүлбэл нэгж матриц гарах вэ? Зүүн талд $A$-г хаалтын гадна гаргаж үзээрэй.", "By what must $A$ be multiplied to give the identity matrix? Try taking $A$ out of the bracket on the left side."),
             [same(f"{ck(A_)}**2 + ({m})*{ck(A_)}", ck(k*sp.eye(2))), same(f"{ck(A_)}*(({p})*{ck(A_)} + ({q})*eye(2))", ck(sp.eye(2)))])


@H.kind("open", 2, [("x", 2, 3, "10 - x", 5), ("x + 1", -1, 4, "5 - x", 2), ("2x", 3, 5, "8 - x", 4)])
def _(p, b, c, q, x0):
    x = sp.Symbol("x")
    f = sp.expand(sp.sympify(p.replace("2x", "2*x")) * sp.sympify(q) - b*c)
    best = f.subs(x, x0)
    assert sp.diff(f, x).subs(x, x0) == 0 and sp.diff(f, x, 2) < 0
    pr0 = best + b*c
    g = sp.latex(f)
    return P(f"$x$ бодит тоо. ${mat((p, b), (c, q))}$ матрицын тодорхойлогчийн хамгийн их утгыг олоорой.",
             f"$x$ is a real number. Find the greatest value of the determinant of ${mat((p, b), (c, q))}$.",
             n(best), [t_(n(x0), "x-not-value", "Энэ бол $x$-ийн утга. Тодорхойлогчийн утгыг асуусан.", "That is the value of $x$. The question asks for the determinant."),
                       t_(n(pr0), "half-done", "Эсрэг диагоналийн үржвэрийг хасаагүй байна.", "The product of the other diagonal was not subtracted."),
                       t_(n(pr0 + b*c), "plus", "Эсрэг диагоналийн үржвэрийг хасахын оронд нэмжээ.", "The product of the other diagonal was added instead of subtracted."),],
             (f"Тодорхойлогч ${g}$. Энэ параболын салаанууд доош харсан, орой нь $x = {x0}$ дээр. Хамгийн их утга ${pr0} - {par(b*c)} = {best}$.",
              f"The determinant is ${g}$. This parabola opens downwards with its vertex at $x = {x0}$. The greatest value is ${pr0} - {par(b*c)} = {best}$."),
             ("Тодорхойлогчийг $x$-ийн квадрат функц болгон бичээрэй.", "Write the determinant as a quadratic function of $x$."),
             [f"Eq(expand({sp.sstr(f)} - ({best} - ({sp.sstr(-sp.Poly(f, x).LC())})*(x - {x0})**2)), 0)"])


@H.kind("recall", 3, [(("2\\sin x", 1, 1, "2\\cos x"), "2\\sin 2x - 1", "\\sin 2x = \\frac{1}{2}", (15, 75), 90, "2*sin(2*t) - 1"), (("2\\sin x", "\\sqrt{3}", 1, "2\\cos x"), "2\\sin 2x - \\sqrt{3}", "\\sin 2x = \\frac{\\sqrt{3}}{2}", (30, 60), 90, "2*sin(2*t) - sqrt(3)"), (("\\cos x", "\\sin x", "\\sin x", "\\cos x"), "\\cos^2 x - \\sin^2 x = \\cos 2x", "\\cos 2x = 0", (45, 135), 180, "cos(2*t)")])
def _(m, d, e, s, hi, chk):
    t = sp.Symbol("t")
    f = sp.lambdify(t, sp.sympify(chk), "math")
    v = [f(math.radians((i + .5)/10)) for i in range(10*hi)]
    assert sum(1 for a, b in zip(v, v[1:]) if a*b < 0) == 2
    pair = lambda *z: "$" + ",\\ ".join(f"{k}^\\circ" for k in z) + "$"
    oth = tuple(z + 10 for z in s)
    return P(f"$0^\\circ < x < {hi}^\\circ$ бол ${mat(m[:2], m[2:])}$ матриц урвуугүй байх бүх $x$-ийг градусаар олоорой.",
             f"Let $0^\\circ < x < {hi}^\\circ$. Find all $x$, in degrees, for which the matrix ${mat(m[:2], m[2:])}$ has no inverse.",
             pair(*s), [t_(pair(s[0]), "one-only", "Завсарт өөр нэг шийд бас бий.", "There is one more solution in the interval."),
                        t_(pair(s[1]), "one-only", "Завсарт өөр нэг шийд бас бий.", "There is one more solution in the interval."),
                        t_(pair(2*s[0], 2*s[1]), "not-halved", "Энэ бол $2x$-ийн утгууд. $2$-т хуваах үлдсэн.", "Those are the values of $2x$. They still have to be divided by $2$.")],
             (f"Тодорхойлогч ${d}$. Тэгтэй тэнцүүлбэл ${e}$. $0^\\circ < 2x < {2*hi}^\\circ$ тул $2x = {2*s[0]}^\\circ$ эсвэл $2x = {2*s[1]}^\\circ$. $x = {s[0]}^\\circ$, $x = {s[1]}^\\circ$.",
              f"The determinant is ${d}$. Setting it equal to zero gives ${e}$. As $0^\\circ < 2x < {2*hi}^\\circ$, $2x = {2*s[0]}^\\circ$ or $2x = {2*s[1]}^\\circ$. So $x = {s[0]}^\\circ$, $x = {s[1]}^\\circ$."),
             ("Матриц урвуугүй байх нөхцөл юу вэ? Давхар өнцгийн томьёог ашиглаарай.", "When does a matrix have no inverse? Use a double angle formula."),
             [f"Eq(simplify(({chk}).subs(t, pi*{z}/180)), 0)" for z in s])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооцоолохоос өмнө бүтцийг нь ажиглаарай.", "Look at the structure before you calculate."),
         ("Тодорхойлогч, урвуу матрицын санааг шинэ нөхцөлд хэрэглэх.", "Use the ideas of determinant and inverse in new situations."),
         ("Нөхцөлийг тодорхойлогчийн хэлээр бичээд, ямар утга авч болохыг бодоорой.", "Write the condition with a determinant and think about what values it can take."))


@X.kind("open", 4, [(("$0$", "$1$"), (0, 1)), (("$1$", "$-1$"), (1, -1)), (("$1$", "$2$"), (1, 2))])
def _(s, v):
    al = [d2(*p) for p in itertools.product(v, repeat=4)]
    N, Z = sum(1 for z in al if z), sum(1 for z in al if not z)
    pc = sorted({a*b for a in v for b in v})
    cnt = {p: sum(1 for a in v for b in v if a*b == p) for p in pc}
    sm = " + ".join(f"{cnt[p]}^2" for p in pc)
    ls = lambda w: "; ".join(f"${p}$ гэсэн үржвэр ${cnt[p]}$ янзаар" if w else f"the product ${p}$ in ${cnt[p]}$ {'way' if cnt[p] == 1 else 'ways'}" for p in pc)
    return P(f"$2 \\times 2$ хэмжээстэй матрицын элемент бүр {s[0]} эсвэл {s[1]}. Ийм ${len(al)}$ матрицын хэд нь урвуутай вэ?",
             f"Each entry of a $2 \\times 2$ matrix is {s[0]} or {s[1]}. How many of these ${len(al)}$ matrices have an inverse?",
             n(N), [t_(n(Z), "opposite", "Энэ бол урвуугүй матрицын тоо.", "That is the number of matrices without an inverse."),
                    t_(n(N // 2), "positive-only", "Зөвхөн эерэг тодорхойлогчтойг тоолжээ. Сөрөг байсан ч урвуутай.", "Only those with a positive determinant were counted. A negative one is fine too."),
                    t_(n(14), "all-equal", "Зөвхөн дөрвөн элемент нь тэнцүү хоёр матрицыг хасчээ. Урвуугүй матриц үүнээс олон.", "Only the two matrices with four equal entries were left out. There are more without an inverse."),
                    t_(n(N - 1), "count", "Нэг матрицыг орхижээ.", "One matrix was missed.")],
             (f"Урвуугүй байхад $ad = bc$. Хоёр тооны үржвэр: {ls(1)} гарна. $ad$ ба $bc$ ижил үржвэртэй байх нийт ${sm} = {Z}$ тохиолдол бий. Урвуутай нь ${len(al)} - {Z} = {N}$.",
              f"A matrix has no inverse when $ad = bc$. A product of two entries can be made like this: {ls(0)}. So $ad$ and $bc$ are equal in ${sm} = {Z}$ cases. With an inverse there are ${len(al)} - {Z} = {N}$."),
             ("$ad = bc$ байх тохиолдлыг тоолох нь амар. $ad$ ямар утга авч болох вэ?", "It is easier to count the cases with $ad = bc$. What values can $ad$ take?"),
             [f"Eq({len(al)} - ({'+'.join(f'{cnt[p]}**2' for p in pc)}), {N})", f"Eq({sum(1 for z in al if z)}, {N})"])


@X.kind("figure", 4, [((-4, -2), (3, 1)), ((-4, -3), (4, 3)), ((-5, -2), (4, 4))])
def _(a, b):
    u = (b[0] - a[0], b[1] - a[1])
    g = math.gcd(*u)
    r = Q(g, 2)
    best = min(abs(d2(u[0], x, u[1], y)) for x in range(-30, 31) for y in range(-30, 31) if d2(u[0], x, u[1], y))
    assert best == g
    x, y = next((x, y) for s in range(0, 20) for x in range(0, s + 1) for y in [s - x] if abs(d2(u[0], x, u[1], y)) == g)
    gm = f"${u[0]}y - {u[1]}x$ нь бүхэл тоо" if g == 1 else f"${u[0]}y - {u[1]}x$ нь {W(g, 'dat')} хуваагдах бүхэл тоо"
    ge = f"${u[0]}y - {u[1]}x$ is an integer" if g == 1 else f"${u[0]}y - {u[1]}x$ is an integer divisible by ${g}$"
    return P("Зурагт $AB$ хэрчмийг дүрсэлжээ. $C$ цэгийн координатууд бүхэл тоо бөгөөд энэ цэг $AB$ шулуун дээр оршихгүй. $ABC$ гурвалжны талбайн хамгийн бага боломжит утгыг олоорой.",
             "The figure shows the segment $AB$. The point $C$ has integer coordinates and does not lie on the line $AB$. Find the smallest possible area of the triangle $ABC$.",
             n(r), [t_(n(g), "half", "Энэ бол параллелограммын талбай. Гурвалжных хоёр дахин бага.", "That is the area of the parallelogram. The triangle has half of it."),
                    t_(n(r + Q(1, 2)), "not-smallest", "Үүнээс бага талбай гарна. Тодорхойлогч авч болох хамгийн бага эерэг утгыг хайгаарай.", "A smaller area is possible. Look for the smallest positive value the determinant can take."),
                    t_(n(Q(min(u), 2)), "nearest", "$C$-г $A$-гийн хөрш цэгээр авчээ. $AB$ шулуунд илүү ойр цэг бий.", "Here $C$ was taken right beside $A$. There are points closer to the line $AB$."),
                    t_(n(Q(g, 4)), "halved-twice", "Хоёр удаа хагасалжээ.", "It was halved twice.")],
             (f"${ov('AB')} = {vc(*u)}$, ${ov('AC')} = (x,\\ y)$ гэвэл талбай нь тодорхойлогчийн абсолют утгын хагас. {gm} тул тэгээс ялгаатай бол абсолют утга нь ${g}$-ээс багагүй. ${vc(x, y)}$ векторын хувьд яг ${g}$ гарна. Хамгийн бага талбай ${rat(r)}$.".replace(f"${g}$-ээс", W(g, "abl")),
              f"With ${ov('AB')} = {vc(*u)}$ and ${ov('AC')} = (x,\\ y)$ the area is half the absolute value of the determinant. {ge}, so when it is not zero its absolute value is at least ${g}$. The vector ${vc(x, y)}$ gives exactly ${g}$. The smallest area is ${rat(r)}$."),
             (f"${ov('AC')} = (x,\\ y)$ гээд талбайг тодорхойлогчоор бичээрэй. $x$, $y$ бүхэл бол тодорхойлогч ямар утга авах вэ?", f"Let ${ov('AC')} = (x,\\ y)$ and write the area with a determinant. What values can it take when $x$ and $y$ are integers?"),
             [f"Eq(gcd({u[0]}, {u[1]}), {g})", f"Eq(Abs({ck([[u[0], x], [u[1], y]])}.det())/2, {r})"],
             fig=plane(paths=[[a, b]], points=[(*a, "A"), (*b, "B")]))


@X.kind("multi-step", 4, [((2, 1), (3, 5)), ((6, 3), (3, 3)), ((3, 3), (1, 2))])
def _(a, b):
    A_ = M(a, b)
    N = A_ - sp.eye(2)
    B_ = N.inv() * A_
    assert A_ * B_ == A_ + B_ == B_ * A_
    return P(f"$A = {tx(A_)}$ ба $AB = A + B$. $B$ матрицыг олоорой.", f"$A = {tx(A_)}$ and $AB = A + B$. Find the matrix $B$.",
             K(B_), [t_(K(N.inv()), "lost-factor", "Урвуу матрицыг $A$-аар үржүүлэх үлдсэн.", "The inverse still has to be multiplied by $A$."),
                     t_(K(N * A_), "not-undone", "Урвуу матрицын оронд матрицаар нь үржүүлжээ.", "This multiplies by the matrix and not by its inverse."),
                     t_(K(N), "half-done", "Энэ бол $B$-гийн өмнөх үржигдэхүүн. Тэгшитгэл бодогдоогүй байна.", "That is the factor in front of $B$. The equation is not solved yet."),
                     (K(B_.T), "transposed")],
             (f"$AB - B = A$. $B$-г нэгж матрицаар үржүүлсэн $B$ гэж бичвэл зүүн тал ${tx(N)}B$ болно. Энд $A$-гийн гол диагоналийн элемент бүрээс $1$ хасагдсан. $B = {tx(N.inv())}{tx(A_)} = {tx(B_)}$.",
              f"$AB - B = A$. Writing $B$ as the identity matrix times $B$, the left side becomes ${tx(N)}B$, where each entry on the main diagonal of $A$ is lower by $1$. $B = {tx(N.inv())}{tx(A_)} = {tx(B_)}$."),
             ("$B$ агуулсан гишүүдийг нэг талд гаргаад баруун талаас нь $B$-г хаалтын гадна гаргаарай.", "Bring the terms with $B$ to one side and take $B$ out on the right."),
             [same(f"{ck(A_)}*{ck(B_)}", f"{ck(A_ + B_)}")])


@X.kind("figure", 4, [((1, 2), (1, 3), (1, 1), 72), ((2, 1), (1, 3), (1, 2), 54), ((1, 3), (1, 1), (2, 3), 80)])
def _(r1, r2, r3, S_):
    f = lambda r: Q(r[0], r[0] + r[1])
    la, mu, nu = f(r1), f(r2), f(r3)
    k, l, m = (la, Q(0)), (1 - mu, mu), (Q(0), 1 - nu)
    kl, km = (l[0] - k[0], l[1] - k[1]), (m[0] - k[0], m[1] - k[1])
    D_ = d2(kl[0], km[0], kl[1], km[1])
    r = abs(D_) * S_
    corners = la*(1 - nu), mu*(1 - la), nu*(1 - mu)
    assert r == S_ * (1 - sum(corners)) and r.is_integer
    pts = {"A": (0, 0), "B": (7, 0), "C": (2, 5)}
    at = lambda u: (7*float(u[0]) + 2*float(u[1]), 5*float(u[1]))
    pts |= {"K": at(k), "L": at(l), "M": at(m)}
    ab = lambda z: l2(z[0], z[1], "\\vec{b}", "\\vec{c}")
    z = lambda t: f"{t[0]} : {t[1]}"
    return P(f"$ABC$ гурвалжны талбай ${S_}$. $K$, $L$, $M$ цэгүүд $AB$, $BC$, $CA$ талууд дээр оршиж, $AK : KB = {z(r1)}$, $BL : LC = {z(r2)}$, $CM : MA = {z(r3)}$. $KLM$ гурвалжны талбайг олоорой.",
             f"The triangle $ABC$ has area ${S_}$. The points $K$, $L$, $M$ lie on the sides $AB$, $BC$, $CA$ with $AK : KB = {z(r1)}$, $BL : LC = {z(r2)}$ and $CM : MA = {z(r3)}$. Find the area of the triangle $KLM$.",
             n(r), [t_(n(S_ - r), "outside", "Энэ бол $KLM$-ийн гаднах гурван гурвалжны нийт талбай.", "That is the total area of the three triangles outside $KLM$."),
                    t_(n(Q(S_, 4)), "medians", "$K$, $L$, $M$ бүгд дундаж цэг биш.", "$K$, $L$ and $M$ are not all midpoints."),
                    t_(n(r / 2), "halved-twice", "Хоёр удаа хагасалжээ. $ABC$ ба $KLM$ хоёулаа гурвалжин тул хагаслах үржигдэхүүн хураагдана.", "It was halved once too often. Both $ABC$ and $KLM$ are triangles, so the halves cancel."),],
             (f"${ov('AB')} = \\vec{{b}}$, ${ov('AC')} = \\vec{{c}}$ гэе. ${ov('AK')} = {ab(k)}$, ${ov('AL')} = {ab(l)}$, ${ov('AM')} = {ab(m)}$. ${ov('KL')} = {ab(kl)}$, ${ov('KM')} = {ab(km)}$. Коэффициентүүдийн тодорхойлогч $\\det{mat((kl[0], km[0]), (kl[1], km[1]))} = {rat(D_)}$ нь хоёр талбайн харьцаа тул хариу ${rat(D_)} \\cdot {S_} = {rat(r)}$.",
              f"Let ${ov('AB')} = \\vec{{b}}$ and ${ov('AC')} = \\vec{{c}}$. ${ov('AK')} = {ab(k)}$, ${ov('AL')} = {ab(l)}$, ${ov('AM')} = {ab(m)}$. ${ov('KL')} = {ab(kl)}$, ${ov('KM')} = {ab(km)}$. The determinant of the coefficients, $\\det{mat((kl[0], km[0]), (kl[1], km[1]))} = {rat(D_)}$, is the ratio of the two areas, so the answer is ${rat(D_)} \\cdot {S_} = {rat(r)}$."),
             (f"${ov('KL')}$, ${ov('KM')}$ векторуудыг ${ov('AB')}$, ${ov('AC')}$-ээр илэрхийлээрэй. Талбайн харьцаа нь коэффициентүүдийн тодорхойлогч.", f"Express ${ov('KL')}$ and ${ov('KM')}$ with ${ov('AB')}$ and ${ov('AC')}$. The ratio of the areas is the determinant of the coefficients."),
             [f"Eq(Abs({ck([[kl[0], km[0]], [kl[1], km[1]]])}.det())*{S_}, {r})", f"Eq({S_}*(1 - {'-'.join(f'Rational({c.p},{c.q})' for c in corners)}), {r})"],
             fig=geo_fig(pts, [polygon("K", "L", "M", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("K", "L"), seg("L", "M"), seg("M", "K")], show="ABCKLM"))


@X.kind("figure", 4, [((3, 2), (1, 4)), ((2, 3), (-3, 6)), ((4, -2), (1, 6))])
def _(u, v):
    D_ = abs(d2(u[0], v[0], u[1], v[1]))
    g = math.gcd(u[1], v[1])
    r = D_ // g
    hit = {(m*u[0] + k*v[0]) for m in range(-60, 61) for k in range(-60, 61) if m*u[1] + k*v[1] == 0}
    assert min(h for h in hit if h > 0) == r and g > 1
    m, k = v[1] // g, -u[1] // g
    if m*u[0] + k*v[0] < 0:
        m, k = -m, -k
    return P("Робот $O$ цэгээс эхэлж, алхам бүртээ зургийн улбар шар эсвэл цэнхэр векторын дагуу, эсвэл тэдгээрийн эсрэг зүгт бүтэн нэг векторын хэмжээгээр зөөгдөнө. Робот $x$ тэнхлэг дээрх $(k,\\ 0)$ цэгт очиж чадах хамгийн бага эерэг $k$ тоог олоорой.",
             "A robot starts at $O$. In each step it moves by one whole orange or blue vector of the figure, or by its opposite. Find the smallest positive number $k$ for which the robot can reach the point $(k,\\ 0)$ on the $x$-axis.",
             n(r), [t_(n(D_), "not-smallest", "Энэ цэгт очиж болох ч үүнээс ойр цэг бий. Хоёр алхмын тооны ерөнхий хуваагчийг хураагаарай.", "This point can be reached, but there is a closer one. The two numbers of steps have a common divisor that can be cancelled."),
                    t_(n(2*r), "not-smallest", "Энэ цэгт очиж болох ч үүнээс хоёр дахин ойр цэг бий.", "This point can be reached, but there is one at half the distance."),
                    t_(n(1), "any-point", "Бүхэл координаттай цэг бүрт очиж чадахгүй, учир нь векторуудын тодорхойлогч $1$ эсвэл $-1$ биш.", "Not every point with integer coordinates can be reached, because the determinant of the vectors is not $1$ or $-1$."),
                    t_(n(u[0] + v[0]), "one-each", "Вектор бүрээр нэг нэг алхам хийхэд робот $x$ тэнхлэг дээр буухгүй.", "One step along each vector does not bring the robot to the $x$-axis.")],
             (f"Улбар шар вектороор $m$, цэнхрээр $n$ алхам хийвэл $m{vc(*u)} + n{vc(*v)} = (k,\\ 0)$. Хоёр дахь координатаас ${l2(u[1], v[1], 'm', 'n')} = 0$. Үүнийг хангах тэгээс ялгаатай хамгийн жижиг бүхэл хос нь $m = {m}$, $n = {k}$ (эсвэл эсрэг тэмдэгтэй), бусад нь үүнийг бүхэл тоогоор үржүүлсэн хосууд. Эндээс $k = {pq(m, u[0])} {'-' if k*1 < 0 else '+'} {pq(abs(k), v[0])} = {r}$.",
              f"With $m$ orange and $n$ blue steps, $m{vc(*u)} + n{vc(*v)} = (k,\\ 0)$. The second coordinate gives ${l2(u[1], v[1], 'm', 'n')} = 0$. The smallest integers other than zero that fit are $m = {m}$, $n = {k}$ (or both with the opposite sign), and all others are whole multiples of them. So $k = {pq(m, u[0])} {'-' if k*1 < 0 else '+'} {pq(abs(k), v[0])} = {r}$."),
             ("Улбар шар алхмын тоог $m$, цэнхрийг $n$ гээд, эхлээд хоёр дахь координат тэг байх нөхцөлийг бичээрэй.", "Let $m$ and $n$ be the numbers of orange and blue steps. First write the condition that the second coordinate is zero."),
             [f"Eq({m}*({u[1]}) + ({k})*({v[1]}), 0)", f"Eq({m}*({u[0]}) + ({k})*({v[0]}), {r})", f"Eq(gcd({m}, {abs(k)}), 1)"],
             fig=vectors((-6, 6), (-6, 6), [((0, 0), u), ((0, 0), v)], points=[(0, 0, "O")], blue=[1]))


PARTS = [A, B, C, D, E, F_, G, H, X]
