# -*- coding: utf-8 -*-
"""Algebra 2 · Quadratics and complex numbers.

Skill: complete the square to read the vertex and so the greatest or least
value, compute with a + bi, solve every real quadratic (also when D < 0), and
solve quadratic inequalities from the roots and the shape of the parabola.
What goes wrong: the number taken out of the bracket is not multiplied by a;
h read with the wrong sign; the end points of an interval trusted when the
vertex lies inside; i^2 left as +1; a fraction split over its denominator;
"no solution" or a real root for a negative square; x^2 < 5x divided by x;
the inside of the roots written for the outside.
Can do it: pass between a graph, a table, a story and the formula, find a
parameter from the number or kind of solutions, and solve a quartic by
seeing a quadratic in it. No modulus, no complex plane, no polar form.
"""
import math

import sympy as sp

from bank_kit import P, Part, Q, curve, geo_fig, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "quadratics-and-complex-numbers", "alg2-qc"
TITLE = ("Квадрат тэгшитгэл ба комплекс тоо", "Quadratics & Complex Numbers")
BLURB = ("Оройн хэлбэр ба бүтэн квадрат ялгах, хамгийн их ба бага утга, $i$ тоо ба комплекс тоон үйлдэл, комплекс шийд, дискриминант, квадрат тэнцэтгэл биш.",
         "Vertex form and completing the square, greatest and least values, the number $i$ and complex arithmetic, complex solutions, the discriminant, and quadratic inequalities.")
MASTERY = {
    "skill": ("Бүтэн квадрат ялгаж параболын оройг олох, комплекс тоогоор үйлдэл хийх, дурын квадрат тэгшитгэл ба квадрат тэнцэтгэл биш бодох.",
              "Complete the square to find a vertex, compute with complex numbers, and solve any quadratic equation or inequality."),
    "mistakes": [
        ("Хаалтнаас гарч байгаа тоог $x^2$-ын коэффициентээр үржүүлэхээ мартах.", "Forgetting to multiply the number that leaves the bracket by the coefficient of $x^2$."),
        ("$(x + 3)^2 - 8$ илэрхийллээс оройг $(3,\\ -8)$ гэж унших.", "Reading the vertex $(3,\\ -8)$ from $(x + 3)^2 - 8$."),
        ("$i^2$-ыг $-1$ болгохгүй орхих.", "Leaving $i^2$ without turning it into $-1$."),
        ("Сөрөг дискриминантын язгуурыг бодит тоо гэж авах.", "Treating the root of a negative discriminant as a real number."),
        ("$x^2 < 5x$ тэнцэтгэл бишийг $x$-д хуваах.", "Dividing the inequality $x^2 < 5x$ by $x$."),
    ],
    "canDo": ("График, хүснэгт, өгүүлбэрээс квадрат загвар гаргаж, параметрийн утгыг дискриминантаар олж, квадрат хэлбэрт шилжих тэгшитгэлийн бүх комплекс шийдийг бичнэ.",
              "Build a quadratic model from a graph, a table or a story, find a parameter with the discriminant, and write every complex solution of an equation that turns into a quadratic."),
}


# --- helpers ----------------------------------------------------------------
def m(t):
    return f"${rat(t) if isinstance(t, (int, sp.Rational)) else t}$"


def o(t, tag, mn, en):
    return (t, tag, (mn, en))


def pol(cs, x="x"):
    """[a, b, c] -> ax^2 + bx + c, any degree, zero terms left out."""
    out, n = "", len(cs) - 1
    for i, c in enumerate(map(Q, cs)):
        p = n - i
        if c == 0:
            continue
        v = "" if p == 0 else x if p == 1 else f"{x}^{p}"
        t = rat(abs(c)) if not v or abs(c) != 1 else ""
        out += (f" {'-' if c < 0 else '+'} " if out else "-" if c < 0 else "") + t + v
    return out or "0"


def br(h, x="x"):
    """(x - h), or x when h = 0."""
    return f"({x} {sg(-Q(h))})" if h else x


def cf(a):
    """A coefficient before a letter or a bracket."""
    a = Q(a)
    return "" if a == 1 else "-" if a == -1 else rat(a)


def vf(a, h, k, x="x"):
    """a(x - h)^2 + k."""
    return cf(a) + br(h, x) + "^2" + (f" {sg(k)}" if k else "")


def co(a, b):
    a, b = Q(a), Q(b)
    t = ("" if abs(b) == 1 else rat(abs(b))) + "i"
    if b == 0:
        return rat(a)
    if a == 0:
        return ("-" if b < 0 else "") + t
    return f"{rat(a)} {'-' if b < 0 else '+'} {t}"


def C(z):
    return f"${co(*z)}$"


def mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def div(z, w):
    n = w[0] ** 2 + w[1] ** 2
    a, b = mul(z, (w[0], -w[1]))
    return (Q(a, n), Q(b, n))


def ex(z):
    return f"({sp.sstr(Q(z[0]))} + ({sp.sstr(Q(z[1]))})*I)"


def pmi(a, b, x="x"):
    """x = a ± bi."""
    a, b = Q(a), abs(Q(b))
    return (f"{x} = " if x else "") + (f"{rat(a)} " if a else "") + "\\pm " + ("" if b == 1 else rat(b)) + "i"


def pmr(a, b, x="x"):
    return (f"{x} = " if x else "") + (f"{rat(a)} " if Q(a) else "") + f"\\pm {rat(b)}"


def sy(cs, x="x"):
    n = len(cs) - 1
    return " + ".join(f"({sp.sstr(Q(c))})*({x})**{n - i}" for i, c in enumerate(cs))


def S_(v):
    """An exact number for a sympy check."""
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def roots_c(cs, a, b):
    """a ± bi are the two solutions."""
    return [f"Eq(expand({sy(cs, f'({S_(a)} {s} {S_(b)}*I)')}), 0)" for s in "+-"]


def both(a, b, x="$"):
    """x < a or x > b, as a (mn, en) pair of answers."""
    return tuple(f"${a}${w}${b}$" for w in (" эсвэл ", " or "))


def solves(expr, sol):
    """The inequality expr has exactly the real solutions sol (sympy strings)."""
    return f"Eq(solve_univariate_inequality({expr}, Symbol('x'), relational=False), {sol})"


XY = dict(x=(-6, 6), y=(-6, 6))
AB = ("Хариуг $a + bi$ хэлбэрээр бичээрэй.", "Write the answer in the form $a + bi$.")
VF = ("$y = a(x - h)^2 + k$ хэлбэрээр", "in the form $y = a(x - h)^2 + k$")


def quad(a, h, k):
    return lambda x: float(a) * (x - float(h)) ** 2 + float(k)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Оройн хэлбэр ба бүтэн квадрат ялгах", "Vertex form and completing the square"),
         ("$x^2$-ын коэффициентийг эхлээд хаалтны гадна гаргаарай.", "Take the coefficient of $x^2$ outside the bracket first."),
         ("Бүтэн квадрат ялгаж параболын оройн хэлбэрийг бичих, түүгээр орой ба хамгийн бага утгыг унших.", "Complete the square to write the vertex form, and read the vertex and the least value from it."),
         ("$x^2 + bx = \\left(x + \\frac{b}{2}\\right)^2 - \\left(\\frac{b}{2}\\right)^2$. Хаалтнаас гарах тоо коэффициентээр үржинэ.", "$x^2 + bx = \\left(x + \\frac{b}{2}\\right)^2 - \\left(\\frac{b}{2}\\right)^2$. A number that leaves the bracket is multiplied by the coefficient."))


@A.kind("stripped-drill", 1, [(-2, 12, -5), (3, -24, 10), (-4, -20, 3)])
def _(a, b, c):
    p = Q(b, a)
    L = f"{pol([a, b, c])} = {a}(x^2 + px) {sg(c)}"
    return P(f"${L}$ тэнцэтгэл бүх $x$-д үнэн. $p$-г олоорой.", f"${L}$ is true for every $x$. Find $p$.",
             m(p), [o(m(-p), "sign", f"Хаалт нээж шалгаарай: ${a} \\cdot px$ нь ${pol([b, 0])}$ болох ёстой.", f"Open the bracket to check: ${a} \\cdot px$ must be ${pol([b, 0])}$."),
                    o(m(b), "a-forgotten", f"$x$-ийн коэффициентийг ${a}$ тоонд хуваагаагүй байна.", f"The coefficient of $x$ was not divided by ${a}$."),
                    o(m(p / 2), "halved-early", "Энэ нь $p$-ийн хагас. Хагаслах алхам дараа нь ирнэ.", "That is half of $p$. Halving is the next step, not this one."),
                    o(m(Q(b) - a), "subtracted", "Коэффициентийг хасах биш, хуваах хэрэгтэй.", "The coefficient is divided out, not subtracted.")],
             (f"${a} \\cdot p = {b}$ тул $p = {rat(p)}$.", f"${a} \\cdot p = {b}$, so $p = {rat(p)}$."),
             ("Хаалт нээхэд $x$-ийн өмнө ямар тоо гарах ёстой вэ?", "When the bracket is opened, what number must stand before $x$?"), [f"Eq(expand({a}*(x**2 + ({p})*x) + ({c}) - ({sy([a, b, c])})), 0)"])


@A.kind("direct", 2, [(-3, 2, 7), (Q(1, 2), -4, -3), (1, Q(5, 2), Q(-1, 4))])
def _(a, h, k):
    a, h, k = Q(a), Q(h), Q(k)
    cs = [a, -2 * a * h, a * h * h + k]
    c, s = cs[2], h * h
    y = lambda *t: m("y = " + vf(*t))
    B2 = f"\\left({br(h)[1:-1]}\\right)^2" if h.q > 1 else br(h) + "^2"
    fin = vf(a, h, k).replace(br(h) + "^2", B2)
    step = f"y = {cf(a)}({pol([1, -2 * h, 0])}) {sg(c)} = {cf(a)}\\left({B2} - {rat(s)}\\right) {sg(c)} = {fin}" if a != 1 else f"y = {B2} - {rat(s)} {sg(c)} = {fin}"
    big = lambda t: t.replace(br(h) + "^2", B2).replace(br(-h) + "^2", B2.replace(br(h)[1:-1], br(-h)[1:-1]))
    first = o(big(y(a, h, c - s)), "a-not-multiplied", f"Хаалтнаас гарах ${rat(s)}$ тоог ${rat(a)}$ тоогоор үржүүлээгүй байна.", f"The ${rat(s)}$ that leaves the bracket was not multiplied by ${rat(a)}$.")
    return P(f"$y = {pol(cs)}$ функцийг {VF[0]} бичээрэй.", f"Write $y = {pol(cs)}$ {VF[1]}.",
             big(y(a, h, k)), [first,
                               o(big(y(a, -h, k)), "h-sign", "Хаалтан дахь тэмдэг эсрэг байна. Хаалт нээж $x$-ийн коэффициентийг шалгаарай.", "The sign inside the bracket is wrong. Open it and check the coefficient of $x$."),
                               o(big(y(a, h, c)), "not-compensated", "Хаалтанд нэмсэн тоог буцааж хасаагүй байна.", "The number added inside the bracket was not taken away again."),
                               o(big(y(a, h, c + a * s)), "compensated-wrong-way", "Нөхөж хасах тооны тэмдгийг алджээ.", "The balancing number was given the wrong sign.")],
             (f"${step}$.",) * 2,
             ("$x$-тэй хоёр гишүүнийг хаалтад авч, доторх $x$-ийн коэффициентийн хагасыг олоорой.", "Put the two terms with $x$ in a bracket and take half of the coefficient of $x$ inside."), [f"Eq(expand(({a})*(x - ({h}))**2 + ({k}) - ({sy(cs)})), 0)"])


BAD = [
    ([2, -12, 7], (2, 3, -11), ["2(x^2 - 6x) + 7", "2(x^2 - 6x + 9) - 9 + 7", "2(x - 3)^2 - 2"], (2, 3, -2), [(2, -3, -11), (2, 3, 7)],
     ("Алхам $2$: хаалтанд нэмсэн $9$ нь гадна талын $2$-оор үржинэ. Иймд $9$ биш, $18$-ыг хасна.", "Step $2$: the $9$ added in the bracket is multiplied by the $2$ outside, so $18$ must be subtracted, not $9$."),
     "2(x - 3)^2 - 18 + 7 = 2(x - 3)^2 - 11", ("Хаалтан доторх $9$ үнэндээ хэдийг нэмсэн бэ?", "How much does the $9$ inside the bracket really add?")),
    ([-1, 8, -3], (-1, 4, 13), ["-(x^2 + 8x) - 3", "-(x^2 + 8x + 16) + 16 - 3", "-(x + 4)^2 + 13"], (-1, -4, 13), [(-1, 4, -19), (-1, 4, -3)],
     ("Алхам $1$: $-1$-ийг хаалтны гадна гаргахад $8x$ нь $-8x$ болно.", "Step $1$: when $-1$ is taken out, $8x$ turns into $-8x$."),
     "-(x^2 - 8x + 16) + 16 - 3 = -(x - 4)^2 + 13", ("Хаалт нээгээд алхам бүрийг анхны илэрхийлэлтэй жишээрэй.", "Open the brackets and compare each step with the first expression.")),
    ([3, 6, 10], (3, -1, 7), ["3(x^2 + 2x) + 10", "3(x^2 + 2x + 4) - 12 + 10", "3(x + 2)^2 - 2"], (3, -2, -2), [(3, 1, 7), (3, -1, 9)],
     ("Алхам $3$: $x^2 + 2x + 4$ нь $(x + 2)^2$-тай тэнцэхгүй. $2$-ын хагас нь $1$, квадрат нь $1$. Тиймээс хаалтанд $4$ биш, $1$ нэмнэ.", "Step $3$: $x^2 + 2x + 4$ is not equal to $(x + 2)^2$. Half of $2$ is $1$ and its square is $1$, so the number to add in the bracket is $1$, not $4$."),
     "3(x^2 + 2x + 1) - 3 + 10 = 3(x + 1)^2 + 7", ("$x^2 + 2x$ дээр ямар тоо нэмбэл бүтэн квадрат болох вэ?", "What number turns $x^2 + 2x$ into a perfect square?")),
]


@A.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    cs, good, steps, his, wr, why, fix, hint = BAD[i]
    y = lambda t: m("y = " + vf(*t))
    T = lambda a, b: table([a, b], [[m(n + 1), m("y = " + s)] for n, s in enumerate(steps)])
    ks = [("$x$ тэнхлэгийн дагуух байрлал буруу. Хаалтан дахь тэмдгийг шалгаарай.", "The position along the $x$-axis is wrong. Check the sign in the bracket."), ("Сүүлийн тоо буруу. $x = 0$ орлуулж анхны функцтэй жишээрэй.", "The last number is wrong. Put $x = 0$ and compare with the original function.")]
    fb = [ks[0] if t[1] != good[1] else ks[1] for t in wr]
    return P(f"Анужин $y = {pol(cs)}$ функцийг оройн хэлбэрт ингэж шилжүүлэв.{T('Алхам', 'Бичсэн нь')}Нэг алхамд алдаа бий. Оройн хэлбэрийг зөв бичээрэй.", f"Anujin turned $y = {pol(cs)}$ into vertex form like this.{T('Step', 'Written')}One step has a mistake. Write the correct vertex form.",
             y(good), [o(y(his), "copied-mistake", "Энэ нь Анужингийн хариу. $x = 1$ орлуулахад анхны функцийн утга гарахгүй.", "That is Anujin's answer. At $x = 1$ it does not give the value of the original function."), *[o(y(t), "check-by-opening", *f) for t, f in zip(wr, fb)]],
             tuple(f"{w} ${fix}$." for w in why), hint,
             [f"Eq(expand(({good[0]})*(x - ({good[1]}))**2 + ({good[2]}) - ({sy(cs)})), 0)", f"Ne(({his[0]})*(1 - ({his[1]}))**2 + ({his[2]}), {sum(cs)})"])


@A.kind("figure", 2, [(2, 1, -4, 1), (-1, -2, 3, 2), (Q(1, 2), 2, -3, 2)])
def _(a, h, k, dx):
    a = Q(a)
    q = (h + dx, a * dx * dx + k)
    y = lambda *t: m("y = " + vf(*t))
    fig = plane(**XY, paths=curve(quad(a, h, k), (-6, 6), (-6, 6)), points=[(h, k), (float(q[0]), float(q[1]))])
    fourth = o(y(-1 / a, h, k), "a-inverted", "$x^2$-ын коэффициентийг тэмдэглэсэн цэгээр дахин олоорой.", "Find the coefficient of $x^2$ again from the marked point.")
    return P(f"Зурагт параболын орой ба өөр нэг цэгийг тэмдэглэжээ. Параболыг оройг нь дайрсан хэвтээ шулууны хувьд тэгш хэмээр хувиргав. Гарсан параболын тэгшитгэлийг {VF[0]} бичээрэй.", f"In the figure the vertex of a parabola and one more point are marked. The parabola is reflected in the horizontal line through its vertex. Write the equation of the image {VF[1]}.",
             y(-a, h, k), [o(y(a, h, k), "not-reflected", "Энэ нь зурагт байгаа парабол өөрөө. Хувиргасны дараа эсрэг тийш нээгдэнэ.", "That is the parabola in the figure. The image opens the other way."),
                           o(y(-a, h, -k), "wrong-mirror", "Энэ нь $x$ тэнхлэгийн хувьд хувиргасан парабол. Энд орой байрандаа үлдэнэ.", "That is the reflection in the $x$-axis. Here the vertex stays where it is."),
                           o(y(-a, -h, k), "h-sign", "Оройн $x$ координатыг эсрэг тэмдгээр бичжээ.", "The $x$-coordinate of the vertex was written with the wrong sign."), fourth],
             (f"Орой $({h},\\ {k})$. ${pt(*q)}$ цэгээс ${rat(q[1])} = a \\cdot {dx*dx} {sg(k)}$, $a = {rat(a)}$. Хувиргахад орой хэвээр, $a$ эсрэг тэмдэгтэй болно: $y = {vf(-a, h, k)}$.", f"The vertex is $({h},\\ {k})$. The point ${pt(*q)}$ gives ${rat(q[1])} = a \\cdot {dx*dx} {sg(k)}$, $a = {rat(a)}$. The image has the same vertex and the opposite $a$: $y = {vf(-a, h, k)}$."),
             ("Тэгш хэмийн тэнхлэг болсон шулуун дээрх цэг хөдлөхгүй. Орой хаана үлдэх вэ?", "A point on the mirror line does not move. Where does the vertex stay?"), [f"Eq(({a})*({q[0]} - ({h}))**2 + ({k}), {q[1]})", f"Eq(2*({k}) - ({q[1]}), (-({a}))*({q[0]} - ({h}))**2 + ({k}))"], fig=fig)


@A.kind("multi-step", 2, [(-4, -3), (3, -5), (-1, 6)])
def _(h, k):
    cs = [1, -2 * h, h * h + k]
    A_ = lambda p, q: f"${pt(p, q)}$"
    f = vf(1, h, k)
    return P(f"$f(x) = {pol(cs)}$. $f(x - p) + q = x^2$ тэнцэтгэл бүх $x$-д үнэн байх $(p,\\ q)$ хосыг олоорой.", f"$f(x) = {pol(cs)}$. Find the pair $(p,\\ q)$ for which $f(x - p) + q = x^2$ is true for every $x$.",
             A_(-h, -k), [o(A_(h, k), "vertex-not-shift", "Энэ нь $f$-ийн графикийн орой. Оройг координатын эх рүү аваачих шилжилтийг асуусан.", "That is the vertex of the graph of $f$. The question asks for the shift that brings it to the origin."),
                          o(A_(h, -k), "p-sign", "$q$ зөв. $f(x - p)$ график $p$ нэгжээр баруун тийш шилждэг тул $p$-ийн тэмдгийг шалгаарай.", "$q$ is right. The graph of $f(x - p)$ moves $p$ units to the right, so check the sign of $p$."),
                          o(A_(-h, k), "q-sign", "$p$ зөв. $q$ нэмсний дараа тогтмол тоо $0$ болох ёстой.", "$p$ is right. After adding $q$ the constant must be $0$.")],
             (f"$f(x) = {f}$. $x$-ийг $x {sg(h)}$ гэж солиход $f(x {sg(h)}) = x^2 {sg(k)}$. Иймд $p = {-h}$, $q = {-k}$.", f"$f(x) = {f}$. Replacing $x$ by $x {sg(h)}$ gives $f(x {sg(h)}) = x^2 {sg(k)}$. So $p = {-h}$, $q = {-k}$."),
             ("Эхлээд $f(x)$-ийг оройн хэлбэрт бичээрэй.", "First write $f(x)$ in vertex form."), [f"Eq(expand({sy(cs, f'x - ({-h})')} + ({-k})), x**2)"])


MINS = [
    ([("x^2 - 4x + 7", 3, "x**2-4*x+7"), ("(x + 5)^2 + 1", 1, "(x+5)**2+1"), ("2x^2 - 20x + 52", 2, "2*x**2-20*x+52")], "BCA", "ABC", "BAC"),
    ([("3x^2 - 7", -7, "3*x**2-7"), ("x^2 + 6x + 4", -5, "x**2+6*x+4"), ("(x - 1)(x + 5)", -9, "(x-1)*(x+5)")], "CAB", "ACB", "BCA"),
    ([("x^2 - x + 1", Q(3, 4), "x**2-x+1"), ("\\frac{1}{2}x^2 - 2x + 4", 2, "x**2/2-2*x+4"), ("(x + 3)^2 + 1", 1, "(x+3)**2+1")], "ACB", "ABC", "CAB"),
]


@A.kind("compare", 2, MINS)
def _(fs, good, const, vx):
    assert good == "".join(sorted("ABC", key=lambda c: fs["ABC".index(c)][1]))
    ch = lambda w: m(" < ".join(w))
    T = lambda a, b: table([a, b], [[m(c), m("y = " + f[0])] for c, f in zip("ABC", fs)])
    vals = ",\\ ".join(f"{c} = {rat(f[1])}" for c, f in zip("ABC", fs))
    return P(f"Гурван функцийн хамгийн бага утгыг $A$, $B$, $C$ гэе.{T('Хамгийн бага утга', 'Функц')}$A$, $B$, $C$ тоог багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.", f"Let $A$, $B$, $C$ be the least values of three functions.{T('Least value', 'Function')}Write $A$, $B$, $C$ from least to greatest, joined by $<$ signs.",
             ch(good), [o(ch(const), "constant-terms", "$x = 0$ үеийн утгуудыг жишсэн байна. Хамгийн бага утга нь оройд гарна.", "These are in the order of the values at $x = 0$. The least value is taken at the vertex."),
                        o(ch(vx), "vertex-x", "Оройн $x$ координатуудыг жишсэн байна. Функцийн утга нь $y$ координат.", "These are in the order of the $x$-coordinates of the vertices. The value of a function is the $y$-coordinate."),
                        o(ch(good[::-1]), "reversed-order", "Ихээс нь бага руу бичжээ.", "This goes from greatest to least.")],
             (f"Бүтэн квадрат ялгаж оройг олбол ${vals}$.", f"Completing the squares to find each vertex gives ${vals}$."),
             ("Функц бүрийн оройн $y$ координатыг олоорой.", "Find the $y$-coordinate of each vertex."), [f"Eq(minimum({f[2]}, x), {f[1]})" for f in fs])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Хамгийн их ба хамгийн бага утга", "Greatest and least values"),
         ("Квадрат загвар зохиогоод оройг нь олоорой. Орой нөхцөлд багтаж байгаа эсэхийг шалгаарай.", "Build a quadratic model and find its vertex. Check that the vertex is allowed."),
         ("Квадрат функцээр загварчилж, хамгийн их эсвэл хамгийн бага утгыг олох.", "Model with a quadratic function and find its greatest or least value."),
         ("$y = a(x - h)^2 + k$ функц $x = h$ үед $k$ утгаа авна. $a > 0$ бол энэ нь хамгийн бага, $a < 0$ бол хамгийн их утга.", "$y = a(x - h)^2 + k$ takes the value $k$ at $x = h$. It is the least value if $a > 0$ and the greatest if $a < 0$."))


@B.kind("direct", 2, [([1, -6, 10], 4, 7), ([1, 4, -1], -3, 1), ([-1, 2, 5], 2, 4)])
def _(cs, lo, hi):
    a, b, c = cs
    f = lambda x: a * x * x + b * x + c
    h = Q(-b, 2 * a)
    ins = lo < h < hi
    vals = [f(lo), f(hi)] + ([f(h)] if ins else [])
    mn, mx = min(vals), max(vals)
    I = lambda p, q: m(f"{rat(p)} \\le y \\le {rat(q)}")
    ge = "\\ge" if a > 0 else "\\le"
    if ins:
        wr = [o(I(*sorted([f(lo), f(hi)])), "ends-only", "Зөвхөн хоёр захын утгыг авчээ. Орой энэ завсарт орж байна.", "Only the values at the two ends were used. The vertex is inside this interval.")]
        tm = (f"Орой $x = {rat(h)}$ үед, завсрын дотор: $f({rat(h)}) = {rat(f(h))}$. ", f"The vertex is at $x = {rat(h)}$, inside the interval: $f({rat(h)}) = {rat(f(h))}$. ")
    else:
        wr = [o(I(min(f(h), mn), max(f(h), mx)), "vertex-outside", f"Орой $x = {rat(h)}$ үед байгаа, энэ нь өгсөн завсарт орохгүй.", f"The vertex is at $x = {rat(h)}$, which is outside the given interval.")]
        tm = (f"Орой $x = {rat(h)}$ үед, завсраас гадна. Тиймээс захын утгууд л хэрэгтэй. ", f"The vertex is at $x = {rat(h)}$, outside the interval, so only the ends matter. ")
    wr += [o(m(f"y {ge} {rat(f(h))}"), "interval-ignored", "Энэ нь $x$ дурын бодит тоо байх үеийн утгын муж. Өгсөн завсрыг тооцоогүй байна.", "That is the range when $x$ can be any real number. The given interval was not used."),
           o(I(lo, hi), "domain-for-range", "Энэ нь $x$-ийн завсар. $y$-ийн утгуудыг олоорой.", "That is the interval of $x$. Find the values of $y$.")]
    return P(f"$f(x) = {pol(cs)}$ функцийг ${lo} \\le x \\le {hi}$ завсарт авч үзье. Утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.", f"The function $f(x) = {pol(cs)}$ is taken on the interval ${lo} \\le x \\le {hi}$. Write its range as a double inequality for $y$.",
             I(mn, mx), wr,
             (tm[0] + f"Захын утгууд $f({lo}) = {f(lo)}$, $f({hi}) = {f(hi)}$. Иймд ${rat(mn)} \\le y \\le {rat(mx)}$.", tm[1] + f"At the ends $f({lo}) = {f(lo)}$, $f({hi}) = {f(hi)}$. So ${rat(mn)} \\le y \\le {rat(mx)}$."),
             ("Параболын орой өгсөн завсарт орох уу?", "Is the vertex of the parabola inside the given interval?"), [f"Eq(minimum({sy(cs)}, x, Interval({lo}, {hi})), {mn})", f"Eq(maximum({sy(cs)}, x, Interval({lo}, {hi})), {mx})"])


@B.kind("multi-step", 2, [(2, 5, 11), (-4, 1, 9), (1, 3, 4, 12)])
def _(*ns):
    n, s = len(ns), sum(ns)
    a = Q(s, n)
    SQ = " + ".join(f"{br(k)}^2" for k in ns)
    med = Q(ns[(n - 1) // 2] + ns[n // 2], 2)
    full = pol([n, -2 * s, sum(k * k for k in ns)])
    lst = ",\\ ".join(map(str, ns))
    return P(f"$x$-ийн ямар утгад ${SQ}$ нийлбэр хамгийн бага байх вэ?", f"For what value of $x$ is the sum ${SQ}$ least?",
             m(a), [o(m(med), "median", "Энэ нь тоонуудын медиан. Хаалтуудыг нээж нэг квадрат функц болгоод шалгаарай.", "That is the median of the numbers. Open the brackets, collect one quadratic function and check."),
                    o(m(Q(ns[0] + ns[-1], 2)), "ends-only", "Зөвхөн хамгийн бага ба хамгийн их тоог ашигласан байна.", "Only the smallest and the largest number were used."),
                    o(m(s), "not-divided", "Тоонуудын нийлбэрийг тоонуудын тоонд хуваагаагүй байна.", "The sum of the numbers was not divided by how many there are.")],
             (f"Хаалтуудыг нээж нэмбэл ${full}$. Орой нь $x = \\frac{{{2*s}}}{{2 \\cdot {n}}} = {rat(a)}$ үед. Энэ нь ${lst}$ тоонуудын дундаж.", f"Opening the brackets and adding gives ${full}$. Its vertex is at $x = \\frac{{{2*s}}}{{2 \\cdot {n}}} = {rat(a)}$. This is the mean of ${lst}$."),
             ("Нийлбэр нь өөрөө нэг квадрат функц. Түүнийг $ax^2 + bx + c$ хэлбэрт оруулаарай.", "The sum is itself one quadratic function. Bring it to the form $ax^2 + bx + c$."), [f"Eq(diff({' + '.join(f'(x - ({k}))**2' for k in ns)}, x).subs(x, {S_(a)}), 0)"])


@B.kind("modelling", 2, [(120, 4), (60, 3), (200, 5)])
def _(L, k):
    x, y = Q(L, 2 * k), Q(L, 4)
    ar = x * y
    w, h = 6.0, 3.0
    pts, objs = {}, []
    for i in range(k):
        t = w * i / (k - 1)
        pts[f"p{i}"], pts[f"q{i}"] = (t, 0), (t, h)
        objs.append(seg(f"p{i}", f"q{i}", "x" if i == k - 1 else None))
    objs += [seg("p0", f"p{k-1}"), seg("q0", f"q{k-1}")]
    kh = "x" if k == 2 else rat(Q(k, 2)) + "x"
    F2 = f"x\\left({L//2} - {kh}\\right)"
    return P(f"Тэгш өнцөгт хашааг дотор талд нь хашаа барьж ${k-1}$ хэсэг болгожээ. Зурагт босоо байгаа хашаа бүр $x$ метр урттай. Гадна ба дотор талын хашаа нийт ${L}$ м. Хашаалсан нийт талбайн хамгийн их утгыг м²-ээр олоорой.", f"A rectangular yard is divided into ${k-1}$ pens by {'an inner fence' if k == 3 else 'inner fences'}. Every upright fence in the figure is $x$ metres long. All the fences together, outer and inner, are ${L}$ m long. Find the greatest possible total area in m².",
             m(ar), [o(m(Q(L * L, 16)), "inner-fence-ignored", "Дотор талын хашааг тооцоогүй байна.", "The fencing inside the yard was not counted."),
                     o(m(x), "not-asked", "Энэ нь талбай хамгийн их байх үеийн $x$. Талбайг нь асуусан.", "That is the $x$ that gives the greatest area. The question asks for the area."),
                     o(m(y), "not-asked", "Энэ нь нөгөө талын урт. Талбайг нь асуусан.", "That is the length of the other side. The question asks for the area.")],
             (f"Нөгөө тал $y$ бол ${k}x + 2y = {L}$, $y = {L//2} - {kh}$. Талбай ${F2}$ нь $x = 0$ ба $x = {rat(2*x)}$ үед тэг тул хамгийн их утгаа дунд нь, $x = {rat(x)}$ үед авна. Тэгвэл $y = {rat(y)}$, талбай ${rat(x)} \\cdot {rat(y)} = {rat(ar)}$ м².", f"With $y$ for the other side, ${k}x + 2y = {L}$, $y = {L//2} - {kh}$. The area ${F2}$ is zero at $x = 0$ and $x = {rat(2*x)}$, so it is greatest halfway, at $x = {rat(x)}$. Then $y = {rat(y)}$ and the area is ${rat(x)} \\cdot {rat(y)} = {rat(ar)}$ m²."),
             ("$x$ урттай хэдэн хашаа, нөгөө урттай хэдэн хашаа байгааг зургаас тоолоорой.", "Count in the figure how many fences have length $x$ and how many have the other length."), [f"Eq(maximum(x*({L} - {k}*x)/2, x, Interval(0, Rational({L},{k}))), {S_(ar)})"], fig=geo_fig(pts, objs, height=150))


@B.kind("figure", 3, [(12, 8), (10, 6), (16, 9)])
def _(a, b):
    ar = Q(a * b, 4)
    u = 0.36 * a
    pts = {"C": (0, 0), "A": (a, 0), "B": (0, b), "P": (u, b * (1 - u / a)), "D": (u, 0), "E": (0, b * (1 - u / a))}
    fig = geo_fig(pts, [polygon("C", "D", "P", "E", fill=True), seg("C", "A", str(a)), seg("C", "B", str(b)), seg("A", "B")], height=170)
    s = Q(a * b, a + b)
    k = Q(b, a)
    F2 = f"x\\left({b} - {rat(k)}x\\right)"
    hx, hy = rat(Q(a, 2)), rat(Q(b, 2))
    return P(f"Катетууд нь ${a}$ ба ${b}$ байх тэгш өнцөгт гурвалжны тэгш өнцгийн орой дээр нэг оройтой, эсрэг орой нь гипотенуз дээр байх тэгш өнцөгт зурав. Зурагт нэг боломжит байрлалыг үзүүлэв. Ийм тэгш өнцөгтийн талбайн хамгийн их утгыг олоорой.", f"A right triangle has legs ${a}$ and ${b}$. A rectangle has one vertex at the right angle of the triangle and the opposite vertex on the hypotenuse. The figure shows one possible position. Find the greatest possible area of the rectangle.",
             m(ar), [o(m(Q(a * b, 2)), "triangle-area", "Энэ нь гурвалжны талбай. Тэгш өнцөгт түүнээс бага.", "That is the area of the triangle. The rectangle is smaller."),
                     o(m(s * s), "assumed-square", "Квадрат байх үед талбай хамгийн их гэж үзсэн байна. Энд тийм биш.", "This assumes that the square is best. Here it is not."),
                     o(m(Q(a, 2)), "not-asked", "Энэ нь хамгийн том тэгш өнцөгтийн нэг тал.", "That is one side of the largest rectangle.")],
             (f"Тэгш өнцгийн оройг координатын эхэнд, ${a}$ урттай катетыг $x$ тэнхлэг дээр байрлуулъя. Гипотенуз $(0,\\ {b})$ ба $({a},\\ 0)$ цэгийг дайрах тул түүний тэгшитгэл $y = {b} - {rat(k)}x$. Тэгш өнцөгтийн талууд $x$ ба $y$. Талбай ${F2}$ нь $x = 0$ ба $x = {a}$ үед тэг тул $x = {hx}$ үед хамгийн их: ${hx} \\cdot {hy} = {rat(ar)}$.", f"Put the right angle at the origin and the leg of length ${a}$ on the $x$-axis. The hypotenuse passes through $(0,\\ {b})$ and $({a},\\ 0)$, so its equation is $y = {b} - {rat(k)}x$. The sides of the rectangle are $x$ and $y$. The area ${F2}$ is zero at $x = 0$ and $x = {a}$, so it is greatest at $x = {hx}$: ${hx} \\cdot {hy} = {rat(ar)}$."),
             ("Тэгш өнцгийн оройг координатын эхэнд байрлуулж, гипотенузын шулууны тэгшитгэлийг бичээрэй.", "Put the right angle at the origin and write the equation of the line along the hypotenuse."), [f"Eq(maximum(x*({b} - {S_(k)}*x), x, Interval(0, {a})), {S_(ar)})"], fig=fig)


@B.kind("modelling", 2, [(8, 20, 40, 112), (5, 11, 60, 87), (10, 30, 50, 150)])
def _(p, q, e, top):
    h = Q(p + q, 2)
    d = h - p
    a = Q(e - top) / d ** 2
    y = lambda *t: m("P = " + vf(*t))
    return P(f"Бялууны газар бялуугаа $x$ мянган төгрөгөөр зарвал өдөрт $P$ мянган төгрөгийн ашиг олно. $P$ нь $x$-ийн квадрат функц. Үнэ ${p}$ мянган эсвэл ${q}$ мянган төгрөг байхад ашиг ижил, ${e}$ мянган төгрөг. Хамгийн их ашиг нь ${top}$ мянган төгрөг. Энэ функцийг $P = a(x - h)^2 + k$ хэлбэрээр бичээрэй.", f"A cake shop that sells its cake for $x$ thousand tugriks makes a profit of $P$ thousand tugriks a day. $P$ is a quadratic function of $x$. At a price of ${p}$ thousand or ${q}$ thousand tugriks the profit is the same, ${e}$ thousand tugriks. The greatest profit is ${top}$ thousand tugriks. Write the function in the form $P = a(x - h)^2 + k$.",
             y(a, h, top), [o(y(-a, h, top), "a-sign", "Хамгийн их утгатай парабол доошоо нээгдэх ёстой.", "A parabola with a greatest value must open down."),
                            o(y(a, -h, top), "h-sign", "Хаалтан дахь тэмдэг эсрэг байна. Энэ функц сөрөг үнэд хамгийн их болно.", "The sign in the bracket is wrong. This function is greatest at a negative price."),
                            o(y(Q(e - top) / d, h, top), "distance-not-squared", "Оройгоос өгсөн үнэ хүртэлх зайг квадрат зэрэгт дэвшүүлээгүй байна.", "The distance from the vertex to the given price was not squared.")],
             (f"Тэгш хэмээр $h = \\frac{{{p} + {q}}}{{2}} = {rat(h)}$, $k = {top}$. $x = {p}$ үед ${e} = a \\cdot {rat(d*d)} + {top}$, $a = {rat(a)}$. Иймд $P = {vf(a, h, top)}$.", f"By symmetry $h = \\frac{{{p} + {q}}}{{2}} = {rat(h)}$, and $k = {top}$. At $x = {p}$ we get ${e} = a \\cdot {rat(d*d)} + {top}$, $a = {rat(a)}$. So $P = {vf(a, h, top)}$."),
             ("Ашиг ижил гарсан хоёр үнийн яг дунд юу байх вэ?", "What lies exactly halfway between the two prices with the same profit?"), [f"Eq(({a})*({t} - {h})**2 + {top}, {e})" for t in (p, q)] + [f"{a} < 0"])


@B.kind("modelling", 3, [(10, 3, 4, 0), (20, 8, 6, 1), (25, 12, 16, 1)])
def _(L, u, v, bike):
    n = u * u + v * v
    t = Q(L * u, n)
    r = math.isqrt(n)
    assert r * r == n
    D_ = Q(L * v, r)
    assert D_.q == 1
    act = ("дугуйгаар", "cycles") if bike else ("явган", "walks")
    cs = [n, -2 * L * u, L * L]
    return P(f"Хоёр шулуун зам тэгш өнцгөөр огтлолцоно. Тэмүүлэн уулзвараас ${L}$ км зайд байгаад уулзвар руу ${u}$ км/ц хурдтай {act[0]} хөдлөв. Яг тэр үед Номин уулзвараас нөгөө замаар ${v}$ км/ц хурдтай {act[0]} холдож эхлэв. Тэр хоёрын хоорондох шулуун зай хамгийн багадаа хэдэн километр болох вэ?", f"Two straight roads cross at a right angle. Temuulen is ${L}$ km from the crossing and {act[1]} towards it at ${u}$ km/h. At the same moment Nomin starts from the crossing and {act[1]} away along the other road at ${v}$ km/h. What is the least straight-line distance between them, in kilometres?",
             m(D_), [o(m(L), "start-distance", "Энэ нь эхний агшны зай. Дараа нь зай эхлээд багасна.", "That is the distance at the start. After that it first gets smaller."),
                     o(m(D_ * D_), "not-rooted", "Энэ нь зайн квадрат. Язгуур гаргах үлджээ.", "That is the square of the distance. The root is still to be taken."),
                     o(m(t), "not-asked", "Энэ нь хамгийн ойр байх үеийн хугацаа, цагаар.", "That is the time, in hours, when they are closest."),
                     ],
             (f"$t$ цагийн дараа тэд уулзвараас ${L} - {u}t$ ба ${v}t$ км зайд байна. Пифагорын теоремоор $d^2 = ({L} - {u}t)^2 + ({v}t)^2 = {pol(cs, 't')}$. Орой нь $t = {rat(t)}$ үед, $d^2 = {rat(D_*D_)}$, $d = {rat(D_)}$ км.", f"After $t$ hours they are ${L} - {u}t$ and ${v}t$ km from the crossing. By the Pythagorean theorem $d^2 = ({L} - {u}t)^2 + ({v}t)^2 = {pol(cs, 't')}$. The vertex is at $t = {rat(t)}$, where $d^2 = {rat(D_*D_)}$, $d = {rat(D_)}$ km."),
             ("$t$ цагийн дараах зайн квадратыг бичээрэй. Зай хамгийн бага бол квадрат нь ч хамгийн бага.", "Write the square of the distance after $t$ hours. When the distance is least, so is its square."), [f"Eq(minimum(({L} - {u}*x)**2 + ({v}*x)**2, x), {D_}**2)", f"{S_(t)} < Rational({L},{u})"])


# ---------------------------------------------------------------- C
C_ = Part("C", 1, ("i тоо ба түүний зэрэг", "The number i and its powers"),
          ("$i^2 = -1$. Сөрөг тооны язгуураас эхлээд $i$-г гаргаарай.", "$i^2 = -1$. Take $i$ out of the root of a negative number first."),
          ("Сөрөг тооны квадрат язгуурыг $i$-ээр бичих, $i$-гийн зэргийг хялбарчлах.", "Write square roots of negative numbers with $i$ and simplify powers of $i$."),
          ("$\\sqrt{-k} = i\\sqrt{k}$, $k > 0$. $i$-гийн зэрэг дөрвөн алхам тутамд давтагдана: $i,\\ -1,\\ -i,\\ 1$.", "$\\sqrt{-k} = i\\sqrt{k}$, $k > 0$. The powers of $i$ repeat every four steps: $i,\\ -1,\\ -i,\\ 1$."))


@C_.kind("direct", 1, [(2, 3, 3, 1), (5, 2, 2, -1), (4, 1, 5, -1)])
def _(p, q, r, s):
    a, b = p * p * r, q * q * r
    c = p + s * q
    sgn = "+" if s > 0 else "-"
    lk = lambda k: "" if k == 1 else str(k)
    return P(f"$\\sqrt{{-{a}}} {sgn} \\sqrt{{-{b}}}$ илэрхийллийг $i$ ба хураангуй язгуур ашиглан хялбарчлаарай.", f"Simplify $\\sqrt{{-{a}}} {sgn} \\sqrt{{-{b}}}$, using $i$ and a radical in simplest form.",
             m(f"{c}i\\sqrt{{{r}}}"), [o(m(f"i\\sqrt{{{a + s*b}}}"), "roots-added", f"Язгуур доорх тоонуудыг {'нэмж' if s > 0 else 'хасаж'} болохгүй.", f"The numbers under the roots cannot be {'added' if s > 0 else 'subtracted'}."),
                                       o(m(f"{c}\\sqrt{{{r}}}"), "lost-i", "$\\sqrt{-1} = i$ үржигдэхүүнийг алджээ.", "The factor $\\sqrt{-1} = i$ was lost."),
                                       o(m(f"-{c}\\sqrt{{{r}}}"), "minus-out", "Язгуур доорх хасах тэмдэг язгуурын өмнө хасах болж гарахгүй, $i$ болно.", "A minus sign under the root does not become a minus in front of it. It becomes $i$.")],
             (f"$\\sqrt{{-{a}}} = {lk(p)}i\\sqrt{{{r}}}$, $\\sqrt{{-{b}}} = {lk(q)}i\\sqrt{{{r}}}$. Хариу нь ${c}i\\sqrt{{{r}}}$.", f"$\\sqrt{{-{a}}} = {lk(p)}i\\sqrt{{{r}}}$, $\\sqrt{{-{b}}} = {lk(q)}i\\sqrt{{{r}}}$. The answer is ${c}i\\sqrt{{{r}}}$."),
             ("Язгуур бүрийг тусад нь хялбарчлаад ижил язгууртай гишүүдийг эмхэтгээрэй.", "Simplify each root on its own, then collect the like radicals."), [f"Eq(simplify(sqrt(-{a}) {sgn} sqrt(-{b}) - {c}*I*sqrt({r})), 0)"])


UN = {0: "1", 1: "i", 2: "-1", 3: "-i"}


@C_.kind("direct", 2, [(7,), (13,), (22,)])
def _(n):
    r = n % 4
    good = UN[(4 - r) % 4]
    q = n // 4
    wr = []
    for u in (UN[r], "1", "-1", "i", "-i"):
        if u == good:
            continue
        if u == UN[r]:
            wr.append(o(m(u), "denominator-only", f"Энэ нь хуваарь буюу $i^{{{n}}}$ өөрөө. $1$-ийг түүнд хуваах үлджээ.", f"That is the denominator $i^{{{n}}}$ itself. The division is still to be done."))
        else:
            wr.append(o(m(u), "cycle", "Илтгэгчийг $4$-т хуваасан үлдэгдлийг дахин олоорой.", "Find the remainder of the exponent on division by $4$ again."))
    last = {1: "\\frac{1}{i} = \\frac{i}{i^2} = -i", 2: "\\frac{1}{-1} = -1", 3: "\\frac{1}{-i} = \\frac{i}{-i^2} = i"}[r]
    return P(f"$\\frac{{1}}{{i^{{{n}}}}}$ илэрхийллийг хуваарьгүй болтол хялбарчлаарай.", f"Simplify $\\frac{{1}}{{i^{{{n}}}}}$ until there is no denominator.",
             m(good), wr,
             (f"${n} = 4 \\cdot {q} + {r}$ тул $i^{{{n}}} = {UN[r]}$. ${last}$.", f"${n} = 4 \\cdot {q} + {r}$, so $i^{{{n}}} = {UN[r]}$. ${last}$."),
             ("Эхлээд хуваарийг хялбарчлаарай. $i$ үлдвэл хүртвэр, хуваарийг $i$-гээр үржүүлээрэй.", "Simplify the denominator first. If an $i$ is left, multiply top and bottom by $i$."), [f"Eq(simplify(1/I**{n} - ({good.replace('i', 'I')})), 0)"])


ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
ASK = ("Энэ батламж хэзээ үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн үгсийн нэгээр хариулаарай.", "When is this claim true? Answer with one of the words always, sometimes, never.")


def claim(mn, en, key, fbs, extra, why, hint, check):
    """An always / sometimes / never question; fbs = feedback for the two other words."""
    others = [k for k in "asn" if k != key]
    return P(f"{mn} {ASK[0]}", f"{en} {ASK[1]}", ASN[key], [*[(ASN[k], "claim-" + k, f) for k, f in zip(others, fbs)], extra], why, hint, check)


@C_.kind("explain", 2, [(0,), (1,), (2,)])
def _(k):
    if k == 0:
        return claim("«$n$ натурал тоо бол $i^n + i^{n+2} = 0$».", "“If $n$ is a natural number, then $i^n + i^{n+2} = 0$.”", "a",
                     [("Энэ тэнцэтгэл биелэхгүй $n$ олдохгүй. $i^{n+2}$ зэргийг $i^n \\cdot i^2$ гэж бичээд үзээрэй.", "No $n$ makes it false. Write $i^{n+2}$ as $i^n \\cdot i^2$."), ("$n = 1$ үед $i + i^3 = i - i = 0$.", "For $n = 1$ we get $i + i^3 = i - i = 0$.")],
                     o(("зөвхөн $n$ тэгш үед", "only for even $n$"), "one-case", "$n = 1$ үед ч биелнэ: $i + i^3 = 0$.", "It also holds for $n = 1$: $i + i^3 = 0$."),
                     ("$i^{n+2} = i^n \\cdot i^2 = -i^n$ тул нийлбэр ямагт $0$.", "$i^{n+2} = i^n \\cdot i^2 = -i^n$, so the sum is $0$ every time."), ("$i^{n+2}$ зэргийг $i^n$ ашиглан бичээрэй.", "Write $i^{n+2}$ with the help of $i^n$."), [f"Eq(expand(I**{n} + I**{n+2}), 0)" for n in range(1, 5)])
    if k == 1:
        return claim("«$n$ натурал тоо бол $i^{2n} = 1$».", "“If $n$ is a natural number, then $i^{2n} = 1$.”", "s",
                     [("$n = 1$ үед $i^2 = -1$.", "For $n = 1$ we get $i^2 = -1$."), ("$n = 2$ үед $i^4 = 1$.", "For $n = 2$ we get $i^4 = 1$.")],
                     o(("зөвхөн $n$ сондгой үед", "only for odd $n$"), "one-case", "$n = 1$ үед $i^2 = -1$. Сондгой $n$-д биелэхгүй.", "For $n = 1$ we get $i^2 = -1$. It fails for odd $n$."),
                     ("$i^{2n} = (i^2)^n = (-1)^n$. $n$ тэгш бол $1$, сондгой бол $-1$.", "$i^{2n} = (i^2)^n = (-1)^n$. This is $1$ for even $n$ and $-1$ for odd $n$."), ("$i^{2n} = (i^2)^n$ гэж бичээрэй.", "Write $i^{2n} = (i^2)^n$."), ["Eq(I**4, 1)", "Ne(I**2, 1)"])
    return claim("«$n$ натурал тоо бол $i^n + i^{n+1} = 0$».", "“If $n$ is a natural number, then $i^n + i^{n+1} = 0$.”", "n",
                 [("$n = 1$ үед $i + i^2 = i - 1$, энэ нь $0$ биш.", "For $n = 1$ we get $i + i^2 = i - 1$, which is not $0$."), ("$n = 1,\\ 2,\\ 3,\\ 4$ гэж туршаарай. Аль нь ч $0$ өгөхгүй.", "Try $n = 1,\\ 2,\\ 3,\\ 4$. None of them gives $0$.")],
                 o(("зөвхөн $n$ сондгой үед", "only for odd $n$"), "one-case", "$n = 1$ үед $i + i^2 = i - 1$, энэ нь $0$ биш.", "For $n = 1$ we get $i + i^2 = i - 1$, which is not $0$."),
                 ("$i^n + i^{n+1} = i^n(1 + i)$. Хоёр үржигдэхүүний аль нь ч $0$ биш.", "$i^n + i^{n+1} = i^n(1 + i)$. Neither factor is $0$."), ("Нийлбэрийг $i^n$ үржигдэхүүнтэй үржвэр болгоорой.", "Write the sum as a product with the factor $i^n$."), [f"Ne(expand(I**{n} + I**{n+1}), 0)" for n in range(1, 5)])


@C_.kind("multi-step", 2, [(20,), (18,), (17,)])
def _(n):
    T = n * (n + 1) // 2
    r = T % 4
    wr = [o(m(UN[n % 4]), "last-power", f"Энэ нь зөвхөн сүүлийн үржигдэхүүн $i^{{{n}}}$.", f"That is only the last factor, $i^{{{n}}}$.")] if n % 4 != r else []
    wr += [o(m(UN[j]), "cycle", f"${T}$ илтгэгчийг $4$-т хуваасан үлдэгдлийг дахин олоорой.", f"Find the remainder of the exponent ${T}$ on division by $4$ again.") for j in range(4) if j != r]
    return P(f"$1 + 2 + 3 + \\ldots + {n} = {T}$ гэдгийг ашиглан $i \\cdot i^2 \\cdot i^3 \\cdot \\ldots \\cdot i^{{{n}}}$ үржвэрийг хялбарчлаарай.", f"Use $1 + 2 + 3 + \\ldots + {n} = {T}$ to simplify the product $i \\cdot i^2 \\cdot i^3 \\cdot \\ldots \\cdot i^{{{n}}}$.",
             m(UN[r]), wr,
             (f"Илтгэгчүүд нэмэгдэнэ: $i^{{{T}}}$. ${T} = 4 \\cdot {T//4} + {r}$ тул үржвэр ${UN[r]}$.", f"The exponents add: $i^{{{T}}}$. ${T} = 4 \\cdot {T//4} + {r}$, so the product is ${UN[r]}$."),
             ("Ижил суурьтай зэргүүдийг үржүүлэхэд илтгэгчүүд яах вэ?", "What happens to the exponents when powers of the same base are multiplied?"), [f"Eq(I**({'+'.join(map(str, range(1, n + 1)))}), {UN[r].replace('i', 'I')})"])


@C_.kind("reverse", 3, [(5, 10), (3, 12), (2, 8)])
def _(a, v):
    k = v * v // a
    assert k * a == v * v
    return P(f"$k$ бодит тоо ба $\\sqrt{{-{a}}} \\cdot \\sqrt{{k}} = -{v}$. $k$ сөрөг байж болно. $k$-г олоорой.", f"$k$ is a real number and $\\sqrt{{-{a}}} \\cdot \\sqrt{{k}} = -{v}$. $k$ may be negative. Find $k$.",
             m(-k), [o(m(k), "rule-for-negatives", f"$\\sqrt{{-{a}}} \\cdot \\sqrt{{{k}}} = {v}i$ болно. Энэ нь $-{v}$ биш.", f"$\\sqrt{{-{a}}} \\cdot \\sqrt{{{k}}} = {v}i$, which is not $-{v}$."),
                     o(m(Q(-v, a)), "not-squared", f"${v}$ тоог квадрат зэрэгт дэвшүүлээгүй байна.", f"The ${v}$ was not squared."),
                     o(m(-v * v), "not-divided", f"$-{v*v}$ тоог ${a}$ тоонд хуваах үлджээ.", f"The number $-{v*v}$ is still to be divided by ${a}$.")],
             (f"Үржвэр бодит гарсан тул $k < 0$. $k = -n$, $n > 0$ гэвэл $\\sqrt{{k}} = i\\sqrt{{n}}$. $i\\sqrt{{{a}}} \\cdot i\\sqrt{{n}} = -\\sqrt{{{a}n}} = -{v}$, ${a}n = {v*v}$, $n = {k}$. Иймд $k = -{k}$.", f"The product is real, so $k < 0$. With $k = -n$, $n > 0$, we have $\\sqrt{{k}} = i\\sqrt{{n}}$. Then $i\\sqrt{{{a}}} \\cdot i\\sqrt{{n}} = -\\sqrt{{{a}n}} = -{v}$, ${a}n = {v*v}$, $n = {k}$. So $k = -{k}$."),
             ("$k$ эерэг бол үржвэрт $i$ үлдэнэ. $k$ ямар тэмдэгтэй байх ёстой вэ?", "If $k$ is positive, an $i$ stays in the product. What sign must $k$ have?"), [f"Eq(simplify(sqrt(-{a})*sqrt(-{k})), -{v})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Комплекс тоон үйлдэл", "Arithmetic with complex numbers"),
         ("$i^2$ гарах бүрд $-1$ гэж солиорой. Хуваахдаа хуваарийн хосмогийг ашиглаарай.", "Replace every $i^2$ by $-1$. To divide, use the conjugate of the denominator."),
         ("Комплекс тоог нэмэх, хасах, үржүүлэх, хосмог ашиглан хуваах.", "Add, subtract and multiply complex numbers, and divide with the conjugate."),
         ("$(a + bi)(a - bi) = a^2 + b^2$ бодит тоо болдог.", "$(a + bi)(a - bi) = a^2 + b^2$ is a real number."))


@D.kind("figure", 1, [((2, 1), (1, -2), (4, -3)), ((-3, 2), (2, 1), (5, -1)), ((1, -4), (-2, 3), (6, 1))])
def _(a, x, c):
    top = (a[0] + 2 * x[0] + c[0], a[1] + 2 * x[1] + c[1])
    s = (a[0] + c[0], a[1] + c[1])
    pl = lambda z: co(*z).replace("-", "−")
    pts, ob = {}, []

    def box(n, x0, y0, t):
        for i, (u, v) in enumerate([(0, 0), (4, 0), (4, 1.5), (0, 1.5)]):
            pts[f"{n}{i}"] = (x0 + u, y0 + v)
        ob.append(polygon(*[f"{n}{i}" for i in range(4)]))
        if t:
            dy = 0.25 if y0 else 1.25  # labels are pushed away from the middle of the figure
            pts[f"{n}l"], pts[f"{n}r"] = (x0 + 1.9, y0 + dy), (x0 + 2.1, y0 + dy)
            ob.append(seg(f"{n}l", f"{n}r", t, bare=True))
    box("a", 0, 0, pl(a)), box("b", 4, 0, "z"), box("c", 8, 0, pl(c)), box("d", 2, 1.5, None), box("e", 6, 1.5, None), box("f", 4, 3, pl(top))
    d2 = (top[0] - s[0], top[1] - s[1])
    why = f"({co(*a)}) + 2z + ({co(*c)}) = {co(*top)}"
    return P(f"Зурагт дээд талын нүд бүрд доорх хоёр нүдний тооны нийлбэрийг бичдэг. $z$ комплекс тоог олоорой. {AB[0]}", f"In the figure each upper cell holds the sum of the numbers in the two cells below it. Find the complex number $z$. {AB[1]}",
             C(x), [o(C(d2), "not-halved", "Энэ нь $2z$. $z$ тоо хоёр замаар дээд нүдэнд хүрдэг.", "That is $2z$. The number $z$ reaches the top cell in two ways."),
                    o(C((x[0], -x[1])), "imaginary-sign", "Хуурмаг хэсгийн тэмдгийг шалгаарай.", "Check the sign of the imaginary part."),
                    o(C((-x[0], x[1])), "real-sign", "Бодит хэсгийн тэмдгийг шалгаарай.", "Check the sign of the real part.")],
             (f"Дээд нүд: ${why}$. $2z = {co(*top)} - ({co(*s)}) = {co(*d2)}$, $z = {co(*x)}$.", f"The top cell: ${why}$. $2z = {co(*top)} - ({co(*s)}) = {co(*d2)}$, $z = {co(*x)}$."),
             ("Дунд мөрийн хоёр нүдийг $z$-ээр илэрхийлээрэй.", "Write the two cells of the middle row in terms of $z$."), [f"Eq(expand({ex(a)} + 2*{ex(x)} + {ex(c)}), {ex(top)})"], fig=geo_fig(pts, ob, height=170))


@D.kind("stripped-drill", 1, [((7, 3), (4, -5)), ((1, -6), (6, 1)), ((2, 9), (-2, 7))])
def _(z, w):
    a, b = w
    n = a * a + b * b
    sb = f"({abs(b)}i)" if abs(b) > 1 else "i"
    return P(f"$\\frac{{{co(*z)}}}{{{co(*w)}}}$ бутархайн хүртвэр, хуваарийг хуваарийн хосмогоор үржүүлэв. Шинэ хуваарь ямар бүхэл тоо болох вэ? Хүртвэрийг бодох шаардлагагүй.", f"The top and bottom of $\\frac{{{co(*z)}}}{{{co(*w)}}}$ are multiplied by the conjugate of the denominator. What integer is the new denominator? There is no need to work out the numerator.",
             m(n), [o(m(a * a - b * b), "i2-plus", f"$-{sb}^2 = +{b*b}$. Энэ тоо хасагдахгүй, нэмэгдэнэ.", f"$-{sb}^2 = +{b*b}$. This number is added, not subtracted."),
                    o(m((a + b) ** 2), "squared-sum", "Бодит ба хуурмаг хэсгийг нэмээд квадрат зэрэгт дэвшүүлжээ. Квадратуудыг тус тусад нь олно.", "The real and imaginary parts were added and then squared. Each part is squared on its own."),
                    o(m(a * a), "i-dropped", "$i$-тэй гишүүний квадратыг орхижээ.", "The square of the term with $i$ was left out.")],
             (f"$({co(*w)})({co(a, -b)}) = {'(' + str(a) + ')' if a < 0 else a}^2 + {abs(b)}^2 = {n}$.",) * 2,
             ("Хосмог хоёр тооны үржвэрт $i$ үлдэхгүй.", "No $i$ is left in the product of two conjugates."), [f"Eq(expand({ex(w)}*{ex((a, -b))}), {n})"])


@D.kind("direct", 2, [((5, 2), (1, 1)), ((3, 1), (2, 3)), ((4, 1), (1, 2))])
def _(z, w):
    n1, n2 = (a * a + b * b for a, b in (z, w))
    d1, d2 = (a * a - b * b for a, b in (z, w))
    c = lambda t: (t[0], -t[1])
    PR = "".join(f"({co(*t)})" for t in (z, w, c(z), c(w)))
    return P(f"${PR}$ үржвэрийг олоорой. Үржигдэхүүнүүдийн байрыг сольвол хялбар болно.", f"Find the product ${PR}$. It gets easier if you change the order of the factors.",
             m(n1 * n2), [o(m(d1 * d2), "i2-plus", "$i^2$-ыг $1$ гэж авсан байна.", "Here $i^2$ was taken as $1$."),
                          o(m(n1 + n2), "added", "Хоёр хосын үржвэрийг хооронд нь нэмсэн байна. Үржүүлэх ёстой.", "The products of the two pairs were added. They must be multiplied."),
                          o(m(n1), "one-pair", "Энэ нь зөвхөн нэг хосмог хосын үржвэр.", "That is the product of only one conjugate pair.")],
             (f"$({co(*z)})({co(*c(z))}) = {n1}$, $({co(*w)})({co(*c(w))}) = {n2}$. Үржвэр нь ${n1} \\cdot {n2} = {n1*n2}$.", f"$({co(*z)})({co(*c(z))}) = {n1}$, $({co(*w)})({co(*c(w))}) = {n2}$. The product is ${n1} \\cdot {n2} = {n1*n2}$."),
             ("Хосмог хосуудыг олоорой.", "Find the pairs of conjugates."), [f"Eq(expand({ex(z)}*{ex(w)}*{ex(c(z))}*{ex(c(w))}), {n1*n2})"])


@D.kind("reverse", 2, [((2, 1), (3, 2)), ((3, -2), (-2, 3)), ((1, 4), (2, -1))])
def _(w, z):
    p = mul(w, z)
    n = w[0] ** 2 + w[1] ** 2
    top = (z[0] * n, z[1] * n)
    return P(f"$({co(*w)}) \\cdot z = {co(*p)}$ бол $z$ комплекс тоог олоорой. {AB[0]}", f"$({co(*w)}) \\cdot z = {co(*p)}$. Find the complex number $z$. {AB[1]}",
             C(z), [o(C((Q(p[0], w[0]), Q(p[1], w[1]))), "part-by-part", "Бодит хэсгийг бодитод, хуурмагийг хуурмагт нь хувааж болохгүй.", "Real by real and imaginary by imaginary is not how complex numbers are divided."),
                    o(C(top), "not-divided", f"${n}$ хуваарьт хуваах үлджээ.", f"This is still to be divided by the denominator ${n}$."),
                    o(C((z[0], -z[1])), "conjugate-given", "Энэ нь $z$-ийн хосмог. Үржүүлж шалгаарай.", "That is the conjugate of $z$. Multiply to check.")],
             (f"$z = \\frac{{{co(*p)}}}{{{co(*w)}}} = \\frac{{{'(' + co(*p) + ')' if p[0] else co(*p)}({co(w[0], -w[1])})}}{{{n}}} = \\frac{{{co(*top)}}}{{{n}}} = {co(*z)}$.",) * 2,
             ("$z$-ийг бутархайгаар бичээд хуваарийн хосмогоор үржүүлээрэй.", "Write $z$ as a fraction and multiply by the conjugate of the denominator."), [f"Eq(expand({ex(w)}*{ex(z)}), {ex(p)})"])


@D.kind("find-the-mistake", 2, [(1, 2, 1), (5, 1, -2), (10, 3, 1)])
def _(k, a, b):
    z = div((k, 0), (a, b))
    his = (Q(k, a), div((k, 0), (0, b))[1])
    n = a * a + b * b
    bi = ("" if abs(b) == 1 else str(abs(b))) + "i"
    first = str(k) if a == 1 else f"\\frac{{{k}}}{{{a}}}"
    fr = f"\\frac{{{k}}}{{{co(a, b)}}}"
    hf = f"{fr} = {first} {'+' if b > 0 else '-'} \\frac{{{k}}}{{{bi}}}"
    return P(f"Билгүүн ${hf}$ гэж бичсэн нь буруу. ${fr}$ тоог $a + bi$ хэлбэрээр зөв бичээрэй.", f"Bilguun wrote ${hf}$, which is wrong. Write ${fr}$ correctly in the form $a + bi$.",
             C(z), [o(C(his), "split-denominator", "Энэ нь Билгүүний илэрхийллийн утга. Хуваарийн гишүүн бүрээр бутархайг салгаж болохгүй.", "That is the value of Bilguun's expression. A fraction cannot be split over the terms of its denominator."),
                    o(C((z[0], -z[1])), "conjugate-sign", "Хүртвэрийг хуваарийн хосмогоор үржүүлнэ. Хуурмаг хэсгийн тэмдгийг шалгаарай.", "The numerator is multiplied by the conjugate of the denominator. Check the sign of the imaginary part."),
                    o(C((k * a, -k * b)), "not-divided", f"Хүртвэр зөв. ${n}$ хуваарьт хуваах үлджээ.", f"The numerator is right. It is still to be divided by ${n}$.")],
             (f"${fr} = \\frac{{{'' if k == 1 else k}{co(a, -b) if k == 1 else '(' + co(a, -b) + ')'}}}{{{n}}} = {co(*z)}$.",) * 2,
             (f"Хүртвэр, хуваарийг ${co(a, -b)}$ тоогоор үржүүлээрэй.", f"Multiply top and bottom by ${co(a, -b)}$."), [f"Eq(expand({ex(z)}*{ex((a, b))}), {k})"])


@D.kind("explain", 2, [(0,), (1,), (2,)])
def _(k):
    ra, rb = "Symbol('a', real=True)", "Symbol('b', real=True)"
    if k == 0:
        return claim("«Комплекс тоог хосмогоор нь үржүүлэхэд сөрөг тоо гарна».", "“The product of a complex number and its conjugate is a negative number.”", "n",
                     [("$1 + i$ тоог туршаарай: $(1 + i)(1 - i) = 2$.", "Try $1 + i$: $(1 + i)(1 - i) = 2$."), ("Хоёр бодит тооны квадратын нийлбэр сөрөг байж чадахгүй.", "The sum of the squares of two real numbers cannot be negative.")],
                     o(("зөвхөн хуурмаг хэсэг нь сөрөг үед", "only if the imaginary part is negative"), "one-case", "$1 - i$ тоог туршаарай: $(1 - i)(1 + i) = 2$.", "Try $1 - i$: $(1 - i)(1 + i) = 2$."),
                     ("$(a + bi)(a - bi) = a^2 + b^2 \\ge 0$.",) * 2, ("Үржвэрийг $a$ ба $b$-ээр бичээрэй.", "Write the product in terms of $a$ and $b$."), [f"Eq(expand(({ra} + {rb}*I)*({ra} - {rb}*I)), {ra}**2 + {rb}**2)", f"Eq(({ra}**2 + {rb}**2).is_nonnegative, True)"])
    if k == 1:
        return claim("«$b$ нь тэгээс ялгаатай бодит тоо бол $(bi)^2$ сөрөг тоо байна».", "“If $b$ is a real number other than zero, then $(bi)^2$ is a negative number.”", "a",
                     [("$b$ сөрөг байсан ч $b^2$ эерэг. Жишээ нь $(-3i)^2 = -9$.", "Even when $b$ is negative, $b^2$ is positive. For example $(-3i)^2 = -9$."), ("$b = 1$ үед $i^2 = -1$, энэ сөрөг.", "For $b = 1$ we get $i^2 = -1$, which is negative.")],
                     o(("зөвхөн $b$ эерэг үед", "only for positive $b$"), "one-case", "$b = -3$ үед ч $(-3i)^2 = -9$, сөрөг байна.", "For $b = -3$ too, $(-3i)^2 = -9$ is negative."),
                     ("$(bi)^2 = b^2i^2 = -b^2$. $b \\ne 0$ тул $b^2 > 0$, иймд $-b^2 < 0$.", "$(bi)^2 = b^2i^2 = -b^2$. Since $b \\ne 0$, $b^2 > 0$ and so $-b^2 < 0$."), ("$b$ ба $i$-г тус тусад нь квадрат зэрэгт дэвшүүлээрэй.", "Square $b$ and $i$ separately."), ["Eq(expand((Symbol('b')*I)**2), -Symbol('b')**2)", "Eq((-3*I)**2, -9)"])
    return claim("«Бодит биш хоёр комплекс тооны үржвэр бодит биш байна».", "“The product of two complex numbers that are not real is not real.”", "s",
                 [("$i \\cdot i = -1$ бодит тоо.", "$i \\cdot i = -1$ is a real number."), ("$i(1 + i) = -1 + i$ бодит биш.", "$i(1 + i) = -1 + i$ is not real.")],
                 o(("зөвхөн хоёр тоо хосмог үед", "only if the two numbers are conjugates"), "one-case", "Хосмог хоёр тооны үржвэр бодит гарна. Тэгэхээр батламж яг тэр үед худал.", "The product of two conjugates is real, so the claim is false just then."),
                 ("$i \\cdot i = -1$ бодит, харин $i(1 + i) = -1 + i$ бодит биш. Хоёр тохиолдол хоёулаа бий.", "$i \\cdot i = -1$ is real, but $i(1 + i) = -1 + i$ is not. Both cases happen."), ("Хэд хэдэн хос тоо авч үржүүлээрэй. $i$-г ч туршаарай.", "Multiply several pairs of numbers. Try $i$ as well."), ["Eq(I*I, -1)", "Eq(expand(I*(1+I)), -1+I)"])


@D.kind("modelling", 3, [((2, 4), (6, 2), (2, 2)), ((3, 1), (5, 5), (2, 1)), ((1, -5), (5, 1), (3, -2))])
def _(z, w, r):
    s = (z[0] + w[0], z[1] + w[1])
    p = mul(z, w)
    n = s[0] ** 2 + s[1] ** 2
    assert div(p, s) == r and min(z[0], w[0], r[0]) > 0
    top = (r[0] * n, r[1] * n)
    mid = f"({co(*p)})" if p[0] else co(*p)
    return P(f"Хувьсах гүйдлийн хэлхээний элементийн эсэргүүцлийг комплекс тоогоор бичиж болдог. $Z_1$, $Z_2$ эсэргүүцэлтэй хоёр элементийг зэрэгцээ холбоход нийт эсэргүүцэл нь $Z = \\frac{{Z_1 \\cdot Z_2}}{{Z_1 + Z_2}}$ болно. $Z_1 = {co(*z)}$ ом, $Z_2 = {co(*w)}$ ом бол томьёог ашиглан $Z$-ийг омоор, $a + bi$ хэлбэрээр олоорой.", f"In an alternating current circuit the resistance of a part can be written as a complex number, called its impedance. When two parts with impedances $Z_1$ and $Z_2$ are connected in parallel, the total impedance is $Z = \\frac{{Z_1 \\cdot Z_2}}{{Z_1 + Z_2}}$. If $Z_1 = {co(*z)}$ ohms and $Z_2 = {co(*w)}$ ohms, use the formula to find $Z$ in ohms in the form $a + bi$.",
             C(r), [o(C(s), "sum-only", "Энэ нь зөвхөн хуваарь буюу хоёр эсэргүүцлийн нийлбэр.", "That is only the denominator, the sum of the two impedances."),
                    o(C(p), "product-only", "Энэ нь зөвхөн хүртвэр буюу хоёр эсэргүүцлийн үржвэр.", "That is only the numerator, the product of the two impedances."),
                    o(C((r[0], -r[1])), "imaginary-sign", "Хуурмаг хэсгийн тэмдгийг шалгаарай.", "Check the sign of the imaginary part.")],
             (f"$Z_1 \\cdot Z_2 = {co(*p)}$, $Z_1 + Z_2 = {co(*s)}$. $Z = \\frac{{{mid}({co(s[0], -s[1])})}}{{{n}}} = \\frac{{{co(*top)}}}{{{n}}} = {co(*r)}$.",) * 2,
             ("Үржвэр, нийлбэрийг эхлээд тус тусад нь олоод дараа нь хуваагаарай.", "Find the product and the sum first, then divide."), [f"Eq(expand({ex(r)}*({ex(z)} + {ex(w)}) - {ex(z)}*{ex(w)}), 0)"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Комплекс шийдтэй квадрат тэгшитгэл", "Quadratic equations with complex solutions"),
          ("Сөрөг тооноос язгуур гарвал $i$ ашиглана. Бүх шийдийг бичээрэй.", "Use $i$ for the root of a negative number. Write every solution."),
          ("Квадрат тэгшитгэлийг бүтэн квадрат ялгаж эсвэл томьёогоор бодож комплекс шийдийг бичих.", "Solve a quadratic by completing the square or by the formula and write its complex solutions."),
          ("$D < 0$ бол $\\sqrt{D} = i\\sqrt{|D|}$ гэж бичээд томьёог үргэлжлүүлнэ.", "If $D < 0$, write $\\sqrt{D} = i\\sqrt{|D|}$ and go on with the formula."))


@E_.kind("direct", 1, [(1, 3, 4), (1, -5, 3), (2, 1, 5)])
def _(a, h, q):
    x0, y0 = Q(h, a), Q(q, a)
    inner = f"{cf(a)}x {sg(-h)}"
    L = f"({inner})^2 = -{q*q}"
    return P(f"${L}$ тэгшитгэлийн бүх комплекс шийдийг олоорой. Хаалт нээх хэрэггүй.", f"Find all complex solutions of ${L}$. There is no need to open the bracket.",
             m(pmi(x0, y0)), [o(m(pmr(x0, y0)), "lost-i", f"$(\\pm {q})^2 = {q*q}$, $-{q*q}$ биш. $i$-г мартжээ.", f"$(\\pm {q})^2 = {q*q}$, not $-{q*q}$. The $i$ is missing."),
                              o(m(pmi(-x0, y0)), "h-sign", "Хаалтан дахь тоог нөгөө талд гаргахад тэмдэг нь солигдоно.", "The number in the bracket changes its sign when it goes to the other side."),
                              o(m(pmi(x0, Q(q * q, a))), "not-rooted", f"${q*q}$ тооноос язгуур гаргаагүй байна.", f"The root of ${q*q}$ was not taken.")],
             (f"${inner} = \\pm {q}i$, эндээс ${pmi(x0, y0)}$.", f"${inner} = \\pm {q}i$, so ${pmi(x0, y0)}$."),
             (f"Ямар хоёр тооны квадрат $-{q*q}$ вэ?", f"What two numbers have the square $-{q*q}$?"), [f"Eq(expand(({a}*({S_(x0)} {s} {S_(y0)}*I) - ({h}))**2), -{q*q})" for s in "+-"])


@E_.kind("direct", 2, [([5, -6, 5], "5x^2 + 5 = 6x"), ([2, 6, 5], "2x^2 + 6x = -5"), ([10, -2, 1], "10x^2 + 1 = 2x")])
def _(cs, L):
    a, b, c = cs
    Dv = b * b - 4 * a * c
    r = math.isqrt(-Dv)
    assert Dv < 0 and r * r == -Dv
    x0, y0 = Q(-b, 2 * a), Q(r, 2 * a)
    work = f"{pol(cs)} = 0", f"D = {b*b} - {4*a*c} = {Dv}", f"\\sqrt{{D}} = {r}i", f"x = \\frac{{{-b} \\pm {r}i}}{{{2*a}}}"
    lead = ", ".join(f"${t}$" for t in work)
    return P(f"${L}$ тэгшитгэлийн бүх комплекс шийдийг олоорой.", f"Find all complex solutions of ${L}$.",
             m(pmi(x0, y0)), [o(m(pmi(x0, r)), "divided-one-term", f"Хуваарь ${2*a}$ нь хоёр гишүүнд хоёуланд нь хамаарна.", f"The denominator ${2*a}$ belongs to both terms."),
                              o(m(pmi(-x0, y0)), "b-sign", "Томьёонд $-b$ байдаг. Тэгшитгэлийг $ax^2 + bx + c = 0$ хэлбэрт оруулаад $b$-г уншаарай.", "The formula has $-b$. Bring the equation to $ax^2 + bx + c = 0$ and read $b$ there."),
                              o(m(pmr(x0, y0)), "lost-i", "Дискриминант сөрөг тул язгуураас $i$ гарна.", "The discriminant is negative, so an $i$ comes out of the root.")],
             (f"{lead}. Хураавал ${pmi(x0, y0)}$.", f"{lead}. In lowest terms ${pmi(x0, y0)}$."),
             ("Бүх гишүүнийг нэг талд гаргаад дискриминантыг олоорой.", "Bring every term to one side and find the discriminant."), roots_c(cs, x0, y0) + [f"Eq(expand(({L.split(' = ')[0].replace('^', '**').replace('0x', '0*x').replace('5x', '5*x').replace('2x', '2*x').replace('6x', '6*x')}) - ({L.split(' = ')[1].replace('x', '*x')}) - ({sy(cs)})), 0)"])


@E_.kind("find-the-mistake", 2, [(-1, 2), (3, 5), (-4, 1)])
def _(h, q):
    cs = [1, -2 * h, h * h + q * q]
    hs = sorted([h - q, h + q])
    his = tuple(w.join(f"$x = {t}$" for t in hs) for w in (" ба ", " and "))
    hw = tuple(w.join(f"$x = {t}$" for t in hs) for w in (" эсвэл ", " or "))
    H = f"(x {sg(-h)})^2 = -{q*q}"
    lq = "" if q == 1 else str(q)
    return P(f"Сарнай ${pol(cs)} = 0$ тэгшитгэлийг ${H}$ гэж зөв хувиргаад $x {sg(-h)} = \\pm {q}$ гэж бичжээ. Хариу нь {his[0]} гарав. Зөв шийдүүдийг олоорой.", f"Sarnai correctly rewrote ${pol(cs)} = 0$ as ${H}$ and then wrote $x {sg(-h)} = \\pm {q}$. She got {his[1]}. Find the correct solutions.",
             m(pmi(h, q)), [o(hw, "lost-i", f"${hs[0]}$ тоог анхны тэгшитгэлд орлуулаарай. Тэнцэхгүй.", f"Put ${hs[0]}$ into the original equation. The two sides are not equal."),
                            o(m(pmi(-h, q)), "h-sign", "Хаалтан дахь тоог нөгөө талд гаргахад тэмдэг нь солигдоно.", "The number in the bracket changes its sign when it goes to the other side."),
                            o(m(pmi(h, 2 * q)), "not-halved", "Хуурмаг хэсэг хоёр дахин их байна. Квадратыг нь шалгаарай.", "The imaginary part is twice too large. Check its square.")],
             (f"$(\\pm {q})^2 = {q*q}$ тул тэр алхам буруу. $(\\pm {lq}i)^2 = -{q*q}$ учраас $x {sg(-h)} = \\pm {lq}i$, ${pmi(h, q)}$.", f"$(\\pm {q})^2 = {q*q}$, so that step is wrong. $(\\pm {lq}i)^2 = -{q*q}$ gives $x {sg(-h)} = \\pm {lq}i$, ${pmi(h, q)}$."),
             (f"Бодит тооны квадрат $-{q*q}$ байж чадах уу?", f"Can the square of a real number be $-{q*q}$?"), roots_c(cs, h, q))


@E_.kind("reverse", 2, [(4, 29, 25), (10, 40, 15), (-6, 13, 4)])
def _(s, p, d):
    u = s // 2
    assert u * u + d == p
    r = math.isqrt(d)
    vr = str(r) if r * r == d else f"\\sqrt{{{d}}}"
    v = f"{r}i" if r * r == d else f"i\\sqrt{{{d}}}"
    form = ("Язгуурыг хэвээр үлдээгээрэй. ", "Leave the root as it is. ") if r * r != d else ("", "")
    return P(f"Хоёр комплекс тооны нийлбэр ${s}$, үржвэр ${p}$. Хоёр тоог олоорой. {form[0]}Хариуг $\\pm$ тэмдэг ашиглан нэг дор бичиж болно.", f"The sum of two complex numbers is ${s}$ and their product is ${p}$. Find both numbers. {form[1]}You may write them together with a $\\pm$ sign.",
             m(f"{u} \\pm {v}"), [o(m(f"{u} \\pm {vr}"), "lost-i", f"Эдгээр бодит тооны үржвэр ${u*u - d}$ болно, ${p}$ биш.", f"The product of these real numbers is ${u*u - d}$, not ${p}$."),
                                  o(m(f"{-u} \\pm {v}"), "sum-sign", f"Эдгээрийн нийлбэр ${-s}$ болно.", f"The sum of these numbers is ${-s}$."),
                                  o(m(f"{s} \\pm {v}"), "not-halved", f"Эдгээрийн нийлбэр ${2*s}$ болно. Нийлбэрийг хагаслаагүй байна.", f"The sum of these numbers is ${2*s}$. The sum was not halved.")],
             (f"Тоонууд ${pol([1, -s, p])} = 0$ тэгшитгэлийн шийд. $(x {sg(-u)})^2 = -{d}$, иймд $x = {u} \\pm {v}$.", f"The numbers are the solutions of ${pol([1, -s, p])} = 0$. $(x {sg(-u)})^2 = -{d}$, so $x = {u} \\pm {v}$."),
             ("Нийлбэр ба үржвэрээр нь квадрат тэгшитгэл зохиогоорой.", "Build a quadratic equation from the sum and the product."), [f"Eq(expand(({u} + I*sqrt({d}))*({u} - I*sqrt({d}))), {p})", f"Eq(2*({u}), {s})"])


@E_.kind("figure", 3, [(0, 2, -5, (0, 2)), (0, 4, -5, (0, 2)), (2, -2, -3, (-2, 1))])
def _(c, k, b, px):
    e = [1, -k, c - b]
    Dv = k * k - 4 * (c - b)
    r = math.isqrt(-Dv)
    assert Dv < 0 and r * r == -Dv
    x0, y0 = Q(k, 2), Q(r, 2)
    fig = plane(x=(-6, 6), y=(-6, 8), lines=[(k, b)], paths=curve(lambda x: x * x + c, (-6, 6), (-6, 8)), points=[(t, k * t + b) for t in px])
    st, pa = pol([k, b]), pol([1, 0, c])
    return P(f"Зурагт $y = {pa}$ парабол ба нэг шулууныг өгч, шулуун дээр хоёр цэг тэмдэглэжээ. График огтлолцохгүй ч хоёр тэгшитгэлийг зэрэг хангах комплекс тоо $x$ бий. $x$-ийн бүх утгыг олоорой.", f"The figure shows the parabola $y = {pa}$ and a line with two points marked on it. The graphs do not meet, but there are complex numbers $x$ that satisfy both equations at once. Find all values of $x$.",
             m(pmi(x0, y0)), [o(m(pmr(x0, y0)), "lost-i", "Эдгээр бодит тоо тохирдог байсан бол график огтлолцох байсан.", "If these real numbers worked, the graphs would meet."),
                              o(m(pmi(-x0, y0)), "line-sign", "Шулууны $x$-тэй гишүүнийг нөгөө талд гаргахдаа тэмдгийг алджээ.", "A sign was lost when the $x$ term of the line was moved to the other side."),
                              o(m(pmi(x0, r)), "divided-one-term", "Томьёоны $2$ хуваарь хуурмаг хэсэгт ч хамаарна.", "The denominator $2$ of the formula divides the imaginary part too.")],
             (f"Шулуун нь $y = {st}$. ${pa} = {st}$, ${pol(e)} = 0$, $D = {Dv}$. ${pmi(x0, y0)}$.", f"The line is $y = {st}$. ${pa} = {st}$, ${pol(e)} = 0$, $D = {Dv}$. ${pmi(x0, y0)}$."),
             ("Шулууны тэгшитгэлийг тэмдэглэсэн цэгүүдээр олоод параболын тэгшитгэлтэй тэнцүүлээрэй.", "Find the equation of the line from the marked points and set it equal to that of the parabola."), roots_c(e, x0, y0), fig=fig)


@E_.kind("multi-step", 3, [([1, 0, 5, 0, -36], 4, -9), ([1, 0, -3, 0, -4], 4, -1), ([1, 0, 10, 0, 9], -1, -9)])
def _(cs, u, v):
    def one(t, real=False):
        r = math.isqrt(abs(t))
        return "\\pm " + (("" if r == 1 else str(r)) + "i" if t < 0 and not real else str(r))
    J = lambda a, b: tuple(f"$x = {a}${w}$x = {b}$" for w in (" эсвэл ", " or "))
    a_, b_ = one(u), one(v)
    t2 = pol([1, cs[2], cs[4]], "t")
    return P(f"${pol(cs)} = 0$ тэгшитгэлийн дөрвөн комплекс шийдийг олоорой. $x^4 = (x^2)^2$ гэдгийг ашиглаарай.", f"Find the four complex solutions of ${pol(cs)} = 0$. Use $x^4 = (x^2)^2$.",
             J(a_, b_), [o(J(one(u, True), one(v, True)), "lost-i", f"$x^2 = {v}$ үед $x$ бодит тоо биш.", f"When $x^2 = {v}$, $x$ is not a real number."),
                         o(J(f"{u}", f"{v}"), "not-asked", "Энэ нь $x^2$-ын утгууд. $x$-ийг олох үлджээ.", "These are the values of $x^2$. It remains to find $x$."),
                         o(m(f"x = {a_}"), "half-lost", f"$x^2 = {v}$ тэгшитгэлийн шийдийг орхижээ.", f"The solutions of $x^2 = {v}$ are missing.")],
             (f"$t = x^2$ гэвэл ${t2} = 0$, $t = {u}$ эсвэл $t = {v}$. $x^2 = {u}$ үед $x = {a_}$, $x^2 = {v}$ үед $x = {b_}$.", f"With $t = x^2$ we get ${t2} = 0$, $t = {u}$ or $t = {v}$. $x^2 = {u}$ gives $x = {a_}$ and $x^2 = {v}$ gives $x = {b_}$."),
             ("$x^2$-ыг нэг үсгээр тэмдэглээрэй.", "Give $x^2$ a letter of its own."), [f"Eq(expand((x**2 - ({u}))*(x**2 - ({v})) - ({sy(cs)})), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Дискриминант, шийд ба график", "Discriminant, solutions and graph"),
          ("Коэффициентууд бодит бол бодит биш шийдүүд $p \\pm qi$ хосмог хос болдог.", "With real coefficients, solutions that are not real come as a conjugate pair $p \\pm qi$."),
          ("Дискриминант, шийдийн нийлбэр ба үржвэр, параболын байрлалыг хооронд нь холбох.", "Connect the discriminant, the sum and product of the solutions and the position of the parabola."),
          ("Шийдийн нийлбэр $-\\frac{b}{a}$, үржвэр $\\frac{c}{a}$. Энэ нь комплекс шийдэд ч үнэн.", "The sum of the solutions is $-\\frac{b}{a}$ and their product is $\\frac{c}{a}$. This holds for complex solutions too."))


@F_.kind("modelling", 2, [(4,), (3,), (2,)])
def _(b):
    good = [c for c in range(1, 7) if b * b - 4 * c < 0]
    n = len(good)
    pr = Q(n, 6)
    near = Q(n + 1, 6)
    wr = [o(m(1 - pr), "complement", "Энэ нь бодит шийдтэй байх магадлал.", "That is the probability that there is a real solution."),
          o(m(n), "count-not-probability", "Энэ нь тохирох тоонуудын тоо. Магадлал олохдоо бүх боломжийн тоонд хуваана.", "That is how many numbers fit. For the probability divide by the number of all outcomes."),
          o(m(near), "one-too-many", "Тохирохгүй нэг тоог тоолжээ. $c$-гийн утга бүрийг дискриминантад орлуулж шалгаарай.", "A number that does not fit was counted. Test each value of $c$ in the discriminant.")]
    lst = ",\\ ".join(map(str, good))
    tail = f"$\\frac{{{n}}}{{6}} = {rat(pr)}$" if pr.q != 6 else f"${rat(pr)}$"
    return P(f"Шоог нэг удаа хаяхад буусан тоог $c$ гэе. $x^2 + {b}x + c = 0$ тэгшитгэл бодит шийдгүй байх магадлалыг бутархайгаар олоорой.", f"A die is rolled once and $c$ is the number it shows. Find, as a fraction, the probability that $x^2 + {b}x + c = 0$ has no real solution.",
             m(pr), wr,
             (f"$D = {b*b} - 4c < 0$, $c > {rat(Q(b*b, 4))}$. Тохирох тоонууд нь ${lst}$. Магадлал нь {tail}.", f"$D = {b*b} - 4c < 0$, $c > {rat(Q(b*b, 4))}$. The numbers that fit are ${lst}$. The probability is {tail}."),
             ("Дискриминант сөрөг байх $c$-гийн утгуудыг тоолоорой.", "Count the values of $c$ that make the discriminant negative."), [f"{b*b} - 4*{c} {'<' if c in good else '>='} 0" for c in range(1, 7)])


@F_.kind("reverse", 2, [(2, 3, -2), (1, -4, 3), (-1, 2, 2)])
def _(a, p, q):
    k = a * q * q
    A_ = lambda x, y: f"${pt(x, y)}$"
    long_ = f"{cf(a)}\\left({br(p)}^2 + {q*q}\\right) = " if a != 1 else ""
    return P(f"$b$, $c$ бодит тоо, $f(x) = {cf(a)}x^2 + bx + c$. $f(x) = 0$ тэгшитгэлийн нэг шийд нь ${co(p, q)}$. $y = f(x)$ параболын оройг олоорой.", f"$b$, $c$ are real numbers and $f(x) = {cf(a)}x^2 + bx + c$. One solution of $f(x) = 0$ is ${co(p, q)}$. Find the vertex of the parabola $y = f(x)$.",
             A_(p, k), [o(A_(p, q), "parts-as-point", "Шийдийн хуурмаг хэсэг нь оройн $y$ координат биш.", "The imaginary part of the solution is not the $y$-coordinate of the vertex."),
                        o(A_(p, -k), "k-sign", "Парабол аль тийш нээгдэхийг бодоорой. $x$ тэнхлэгийг огтлохгүй байх ёстой.", "Think which way the parabola opens. It must not meet the $x$-axis."),
                        o(A_(-p, k), "h-sign", "Тэгш хэмийн тэнхлэг нь хоёр шийдийн нийлбэрийн хагас дээр байна.", "The axis of symmetry is at half the sum of the two solutions.")],
             (f"Нөгөө шийд нь ${co(p, -q)}$. $f(x) = {long_}{vf(a, p, k)}$. Орой нь {A_(p, k)}.", f"The other solution is ${co(p, -q)}$. $f(x) = {long_}{vf(a, p, k)}$. The vertex is {A_(p, k)}."),
             ("Нөгөө шийд нь ямар тоо вэ? Хоёр шийдээр нь $f(x)$-ийг оройн хэлбэрт бичээрэй.", "What is the other solution? Use both to write $f(x)$ in vertex form."), [f"Eq(expand(({a})*({ex((p, q))} - ({p}))**2 + ({k})), 0)"])


@F_.kind("explain", 2, [(0,), (1,), (2,)])
def _(k):
    pre = ("$a$, $b$, $c$ бодит тоо, $a \\ne 0$. $ax^2 + bx + c = 0$ тэгшитгэлийн тухай батламж өгөв.", "$a$, $b$, $c$ are real numbers and $a \\ne 0$. Here is a claim about the equation $ax^2 + bx + c = 0$.")
    if k == 0:
        return claim(pre[0] + " «$a$ ба $c$ ижил тэмдэгтэй бол тэгшитгэл бодит шийдгүй».", pre[1] + " “If $a$ and $c$ have the same sign, the equation has no real solution.”", "s",
                     [("$x^2 + 5x + 1 = 0$ үед $D = 21 > 0$.", "For $x^2 + 5x + 1 = 0$ we have $D = 21 > 0$."), ("$x^2 + x + 1 = 0$ үед $D = -3 < 0$.", "For $x^2 + x + 1 = 0$ we have $D = -3 < 0$.")],
                     o(("зөвхөн $b$ сөрөг үед", "only for negative $b$"), "one-case", "$D$-д $b^2$ ордог тул $b$-гийн тэмдэг нөлөөлөхгүй.", "$D$ contains $b^2$, so the sign of $b$ does not matter."),
                     ("$ac > 0$ үед $D = b^2 - 4ac$ нь $b$-ээс хамаарч эерэг ч, сөрөг ч байж болно. $x^2 + x + 1 = 0$ үед $D = -3$, $x^2 + 5x + 1 = 0$ үед $D = 21$.", "When $ac > 0$, $D = b^2 - 4ac$ can be positive or negative, depending on $b$. For $x^2 + x + 1 = 0$ $D = -3$, for $x^2 + 5x + 1 = 0$ $D = 21$."),
                     ("$a = 1$, $c = 1$ гэж аваад $b$-гийн хэд хэдэн утгыг туршаарай.", "Take $a = 1$, $c = 1$ and try several values of $b$."), ["discriminant(x**2 + 5*x + 1, x) > 0", "discriminant(x**2 + x + 1, x) < 0"])
    if k == 1:
        return claim(pre[0] + " «$b = 0$ ба $a$, $c$ ижил тэмдэгтэй бол тэгшитгэл бодит шийдгүй».", pre[1] + " “If $b = 0$ and $a$, $c$ have the same sign, the equation has no real solution.”", "a",
                     [("$D = -4ac$, $ac > 0$. Энэ тоо сөрөг биш байж чадах уу?", "$D = -4ac$, $ac > 0$. Can this number be anything but negative?"), ("$x^2 + 1 = 0$ тэгшитгэл бодит шийдгүй.", "The equation $x^2 + 1 = 0$ has no real solution.")],
                     o(("зөвхөн $a$ эерэг үед", "only for positive $a$"), "one-case", "$-x^2 - 1 = 0$ тэгшитгэл ч бодит шийдгүй.", "The equation $-x^2 - 1 = 0$ has no real solution either."),
                     ("$D = 0 - 4ac$. $a$, $c$ ижил тэмдэгтэй тул $ac > 0$, иймд $D < 0$.", "$D = 0 - 4ac$. Since $a$, $c$ have the same sign, $ac > 0$ and so $D < 0$."),
                     ("$b = 0$ үед дискриминант ямар болох вэ?", "What does the discriminant become when $b = 0$?"), ["Eq((-4*Symbol('a', positive=True)*Symbol('c', positive=True)).is_negative, True)", "Eq((-4*Symbol('a', negative=True)*Symbol('c', negative=True)).is_negative, True)"])
    return claim(pre[0] + " «Нэг шийд нь бодит, нөгөө шийд нь бодит биш».", pre[1] + " “One solution is real and the other is not real.”", "n",
                 [("$x^2 - 1 = 0$ тэгшитгэлийн хоёр шийд хоёулаа бодит.", "Both solutions of $x^2 - 1 = 0$ are real."), ("Бодит биш шийд хосмогтойгоо хамт гардаг. Ийм жишээ олдохгүй.", "A solution that is not real comes with its conjugate. There is no such example.")],
                 o(("зөвхөн $D$ сөрөг үед", "only for negative $D$"), "one-case", "$D < 0$ үед хоёр шийд хоёулаа бодит биш.", "When $D < 0$, neither solution is real."),
                 ("Томьёогоор хоёр шийдэд $\\sqrt{D}$ орно. $D \\ge 0$ бол хоёулаа бодит, $D < 0$ бол хоёулаа бодит биш.", "Both solutions in the formula contain $\\sqrt{D}$. If $D \\ge 0$ both are real, if $D < 0$ neither is."),
                 ("Хоёр шийдийн томьёог зэрэгцүүлж бичээд ялгааг нь хараарай.", "Write the formulas of the two solutions side by side and look at the difference."),
                 ["Eq(conjugate(Symbol('p', real=True) + Symbol('q', real=True)*I), Symbol('p', real=True) - Symbol('q', real=True)*I)"])


@F_.kind("multi-step", 2, [(-6, 13), (2, 10), (-5, 7)])
def _(b, c):
    s = -b
    v = s * s - 4 * c
    assert v < 0
    return P(f"${pol([1, b, c])} = 0$ тэгшитгэлийн хоёр шийдийг $p$, $q$ гэе. Тэгшитгэлийг бодолгүйгээр $(p - q)^2$-ыг олоорой.", f"The two solutions of ${pol([1, b, c])} = 0$ are $p$, $q$. Without solving the equation, find $(p - q)^2$.",
             m(v), [o(m(-v), "square-must-be-positive", "Бодит биш тооны квадрат сөрөг байж болно. $p - q$ энд бодит биш.", "The square of a number that is not real can be negative. Here $p - q$ is not real."),
                    o(m(s * s + 4 * c), "sign", "$(p + q)^2$ илэрхийллээс $4pq$-г хасах ёстой.", "$4pq$ must be subtracted from $(p + q)^2$."),
                    o(m(s * s), "sum-squared", "Энэ нь $(p + q)^2$.", "That is $(p + q)^2$.")],
             (f"$p + q = {s}$, $pq = {c}$. $(p - q)^2 = (p + q)^2 - 4pq = {s*s} - {4*c} = {v}$.",) * 2,
             ("$(p - q)^2$ ба $(p + q)^2$ хоёр хоорондоо хэдээр ялгаатай вэ?", "By how much do $(p - q)^2$ and $(p + q)^2$ differ?"), [f"Eq(discriminant({sy([1, b, c])}, x), {v})"])


@F_.kind("reverse", 3, [(1, -2, 5), (1, 4, 7), (2, -3, 4)])
def _(a, b, c):
    EQ = lambda *t: m(pol(t) + " = 0")
    assert b * b < 4 * a * c
    mid = f"\\frac{{{a}}}{{t^2}} {'-' if b < 0 else '+'} \\frac{{{abs(b)}}}{{t}} + {c} = 0"
    return P(f"${pol([a, b, c])} = 0$ тэгшитгэлийн хоёр шийдийн урвуу тоонууд шинэ квадрат тэгшитгэлийн шийд болно. Шинэ тэгшитгэлийг $x^2$-ын коэффициент нь ${c}$, баруун тал нь $0$ байхаар бичээрэй.", f"The reciprocals of the two solutions of ${pol([a, b, c])} = 0$ are the solutions of a new quadratic equation. Write the new equation with ${c}$ as the coefficient of $x^2$ and $0$ on the right side.",
             EQ(c, b, a), [o(EQ(c, -b, a), "middle-sign", "Урвуу тоонуудын нийлбэр анхны шийдүүдийн нийлбэртэй ижил тэмдэгтэй. Дунд гишүүнийг шалгаарай.", "The sum of the reciprocals has the same sign as the sum of the solutions. Check the middle term."),
                           o(EQ(c, b, -a), "last-sign", "Урвуу тоонуудын үржвэр эерэг. Сул гишүүнийг шалгаарай.", "The product of the reciprocals is positive. Check the constant term."),
                           o(EQ(c, a, b), "coefficients-mixed", "Коэффициентуудыг буруу байранд бичжээ. Дунд гишүүн нь шийдүүдийн нийлбэрээс гарна.", "The coefficients are in the wrong places. The middle one comes from the sum of the solutions.")],
             (f"$t$ нь шинэ тэгшитгэлийн шийд бол $x = \\frac{{1}}{{t}}$ нь анхны тэгшитгэлийг хангана: ${mid}$. $t^2$-аар үржүүлбэл ${pol([c, b, a], 't')} = 0$. Хувьсагчийг $x$ гэвэл ${pol([c, b, a])} = 0$.",
              f"If $t$ is a solution of the new equation, $x = \\frac{{1}}{{t}}$ satisfies the old one: ${mid}$. Multiplying by $t^2$ gives ${pol([c, b, a], 't')} = 0$. With $x$ as the variable, ${pol([c, b, a])} = 0$."),
             ("Анхны тэгшитгэлийн $x$-ийн оронд $\\frac{1}{t}$ бичээрэй.", "Write $\\frac{1}{t}$ in place of $x$ in the first equation."), [f"Eq(expand(x**2*(({a})/x**2 + ({b})/x + ({c})) - ({sy([c, b, a])})), 0)"])


@F_.kind("figure", 3, [(1, -4, 3), (-2, -1, 2), (2, 1, 3)])
def _(h, k0, q):
    k = q * q - k0
    fig = plane(x=(-6, 6), y=(-5, 7), paths=curve(quad(1, h, k0), (-6, 6), (-5, 7)), points=[(h, k0), (h + 2, k0 + 4)])
    sol = pmi(h, q, "x")
    return P(f"Зурагт $f$ квадрат функцийн график, түүний орой ба өөр нэг цэгийг өгчээ. $f(x) + k = 0$ тэгшитгэлийн шийд нь ${sol}$. $k$-г олоорой.", f"The figure shows the graph of a quadratic function $f$, with its vertex and one more point marked. The solutions of $f(x) + k = 0$ are ${sol}$. Find $k$.",
             m(k), [o(m(q * q), "shift-from-axis", "Энэ нь шинэ параболын оройн $y$ координат. $k$ нь хуучин оройгоос хэмжсэн шилжилт.", "That is the $y$-coordinate of the new vertex. $k$ is the shift from the old vertex."),
                    o(m(q * q + k0), "k-sign", "Хуучин оройн $y$ координатыг нэмэх биш, хасна.", "The $y$-coordinate of the old vertex is subtracted, not added."),
                    o(m(-q * q - k0), "i2-plus", "Энэ үед шийд бодит гарна. Шилжүүлсэн парабол $x$ тэнхлэгийг огтлохгүй байх ёстой.", "Then the solutions would be real. The shifted parabola must not meet the $x$-axis.")],
             (f"Тэмдэглэсэн хоёр цэгээс $f(x) = {vf(1, h, k0)}$. Шийд нь ${sol}$ бол $f(x) + k = {vf(1, h, q*q)}$. Иймд ${k0} + k = {q*q}$, $k = {k}$.", f"The two marked points give $f(x) = {vf(1, h, k0)}$. With solutions ${sol}$, $f(x) + k = {vf(1, h, q*q)}$. So ${k0} + k = {q*q}$, $k = {k}$."),
             (f"${sol}$ шийдтэй тэгшитгэлийг $(x - h)^2 + n = 0$ хэлбэрт бичээрэй.", f"Write the equation with solutions ${sol}$ in the form $(x - h)^2 + n = 0$."), [f"Eq(expand(({ex((h, q))} - ({h}))**2 + ({k0}) + ({k})), 0)"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Квадрат тэнцэтгэл биш", "Quadratic inequalities"),
         ("Эхлээд шийдийг нь олж, дараа нь параболын байрлалыг хараарай.", "Find the roots first, then look at the parabola."),
         ("Квадрат тэнцэтгэл бишийг график, хүснэгт, тооцоогоор бодож, шийдээр нь тэнцэтгэл бишийг сэргээх.", "Solve quadratic inequalities from graphs, tables and algebra, and rebuild one from its solutions."),
         ("$a > 0$ бол квадрат илэрхийлэл хоёр шийдийнхээ хооронд сөрөг, гадна нь эерэг.", "If $a > 0$, the quadratic expression is negative between its roots and positive outside them."))

ST = {">": "\\ge", "<": "\\le", "\\ge": ">", "\\le": "<"}
PY = {">": ">", "<": "<", "\\ge": ">=", "\\le": "<="}


def ans_ineq(r, s, up, rel, x="x"):
    """(answer, inside?) for a quadratic with roots r < s compared with 0 by rel."""
    eq = rel in ("\\ge", "\\le")
    a, b, k = rat(r), rat(s), "\\le" if eq else "<"
    if up == (rel in ("<", "\\le")):
        return m(f"{a} {k} {x} {k} {b}"), True
    return both(f"{x} {k} {a}", f"{x} {'\\ge' if eq else '>'} {b}"), False


def set_str(r, s, inside, eq):
    a, b = S_(r), S_(s)
    if inside:
        return f"Interval({a}, {b}, {not eq}, {not eq})"
    return f"Union(Interval(-oo, {a}, True, {not eq}), Interval({b}, oo, {not eq}, True))"


def say(t):
    return t if isinstance(t, tuple) else (t, t)


INOUT = ("Шийдүүдийн хооронд ба гадна хэсгийг сольжээ. ", "The part between the roots and the part outside them are swapped. ")
ENDS = ("Захын тоонууд дээр хоёр тал тэнцэнэ. Тэнцэтгэл бишийн тэмдэг үүнийг зөвшөөрөх эсэхийг шалгаарай.", "At the end numbers the two sides are equal. Check whether the inequality sign allows it.")


@G.kind("figure", 1, [(Q(-1, 2), -2, 4, "\\ge"), (1, -3, 1, ">"), (-1, -1, 3, "<")])
def _(a, r, s, rel):
    a = Q(a)
    good, ins = ans_ineq(r, s, a > 0, rel)
    eq = rel in ("\\ge", "\\le")
    fig = plane(**XY, paths=curve(lambda x: float(a) * (x - r) * (x - s), (-6, 6), (-6, 6)), points=[(r, 0), (s, 0)])
    pos = rel in (">", "\\ge")
    one = m(f"x \\ge {r}") if ins else m(f"x > {s}")
    g = say(good)
    return P(f"Зурагт $y = f(x)$ параболыг өгчээ. $f(x) {rel} 0$ байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The figure shows the parabola $y = f(x)$. Write all $x$ with $f(x) {rel} 0$ as an inequality.",
             good, [o(ans_ineq(r, s, a < 0, rel)[0], "inside-outside", f"Энэ хэсэгт график $x$ тэнхлэгээс {'доогуур' if pos else 'дээгүүр'} байна.", f"On this part the graph is {'below' if pos else 'above'} the $x$-axis."),
                    o(ans_ineq(r, s, a > 0, ST[rel])[0], "end-points", *ENDS), o(one, "one-root", "Зөвхөн нэг огтлолцлын цэгийг ашигласан байна. Парабол тэнхлэгийг хоёр газар огтолно.", "Only one crossing was used. The parabola crosses the axis twice.")],
             (f"График $x$ тэнхлэгийг $x = {r}$ ба $x = {s}$ үед огтолно. График тэнхлэгээс {'дээгүүр' if pos else 'доогуур'} байх хэсгийг авна, огтлолцлын цэгүүд {'орно' if eq else 'орохгүй'}. Хариу: {g[0]}.", f"The graph crosses the $x$-axis at $x = {r}$ and $x = {s}$. Take the part where it is {'above' if pos else 'below'} the axis, {'with' if eq else 'without'} the crossing points. Answer: {g[1]}."),
             (f"График $x$ тэнхлэгээс {'дээгүүр' if pos else 'доогуур'} байх хэсгийг хараарай.", f"Look at the part of the graph that is {'above' if pos else 'below'} the $x$-axis."), [solves(f"({S_(a)})*(x - ({r}))*(x - ({s})) {PY[rel]} 0", set_str(r, s, ins, eq))], fig=fig)


@G.kind("direct", 2, [("x^2 > 2x + 15", "x**2 > 2*x + 15", 1, -3, 5, ">"), ("2x^2 \\le 5x + 3", "2*x**2 <= 5*x + 3", 2, Q(-1, 2), 3, "\\le"), ("x^2 + 7x \\ge -10", "x**2 + 7*x >= -10", 1, -5, -2, "\\ge")])
def _(L, py, a, r, s, rel):
    r, s = Q(r), Q(s)
    cs = [a, -a * (r + s), a * r * s]
    good, ins = ans_ineq(r, s, True, rel)
    eq = rel in ("\\ge", "\\le")
    g = say(good)
    fac = f"(x {sg(-r)})(x {sg(-s)})" if a == 1 else f"(2x {sg(-2*r)})(x {sg(-s)})"
    zero_ok = "үнэн" if sp.sympify(py).subs(sp.Symbol("x"), 0) == sp.true else "худал"
    zen = {"үнэн": "true", "худал": "false"}[zero_ok]
    return P(f"${L}$ тэнцэтгэл бишийг бодоорой. Хариуг $x$-ийн тэнцэтгэл бишээр бичээрэй.", f"Solve ${L}$. Write the answer as an inequality for $x$.",
             good, [o(ans_ineq(r, s, False, rel)[0], "inside-outside", INOUT[0] + f"$x = 0$ гэж орлуулахад анхны тэнцэтгэл биш {zero_ok}.", INOUT[1] + f"At $x = 0$ the original inequality is {zen}."),
                    o(ans_ineq(-s, -r, True, rel)[0], "root-signs", "Шийдүүдийн тэмдэг эсрэг байна. Хаалт бүрийг тэгтэй тэнцүүлж шалгаарай.", "The signs of the roots are wrong. Set each bracket equal to zero."),
                    o(ans_ineq(r, s, True, ST[rel])[0], "end-points", *ENDS)],
             (f"${pol(cs)} {rel} 0$, ${fac} {rel} 0$. Тэгшитгэлийн шийд $x = {rat(r)}$, $x = {rat(s)}$, парабол дээшээ нээгдэнэ. Хариу: {g[0]}.", f"${pol(cs)} {rel} 0$, ${fac} {rel} 0$. The roots are $x = {rat(r)}$, $x = {rat(s)}$, and the parabola opens up. Answer: {g[1]}."),
             ("Бүх гишүүнийг зүүн талд гаргаад үржигдэхүүн болгон задлаарай.", "Bring every term to the left side and factor."), [solves(py, set_str(r, s, ins, eq))])


@G.kind("find-the-mistake", 2, [(1, 5, "<"), (1, 3, ">"), (2, 4, "\\le")])
def _(a, r, rel):
    L = f"{cf(a)}x^2 {rel} {a*r}x"
    good, ins = ans_ineq(0, r, True, rel)
    eq = rel == "\\le"
    g = say(good)
    test = (f"$x = -1$ энд орох ч ${a} {rel} {-a*r}$ худал.", f"It includes $x = -1$, but ${a} {rel} {-a*r}$ is false.") if ins else (f"$x = -1$ үед ${a} {rel} {-a*r}$ үнэн боловч энд орохгүй байна.", f"At $x = -1$ we get ${a} {rel} {-a*r}$, which is true, but it is left out here.")
    one = "худал" if not ins else "үнэн"
    return P(f"Ганаа ${L}$ тэнцэтгэл бишийн хоёр талыг {'$x$-д' if a == 1 else f'${a}x$-д'} хувааж $x {rel} {r}$ гэж бичжээ. Энэ буруу. Бүх шийдийг тэнцэтгэл бишээр зөв бичээрэй.", f"Ganaa divided both sides of ${L}$ by ${'x' if a == 1 else f'{a}x'}$ and wrote $x {rel} {r}$. This is wrong. Write all the solutions correctly as an inequality.",
             good, [o(m(f"x {rel} {r}"), "divided-by-x", "Энэ нь Ганаагийн хариу. " + test[0], "That is Ganaa's answer. " + test[1]),
                    o(ans_ineq(0, r, False, rel)[0], "inside-outside", INOUT[0] + f"$x = 1$ үед анхны тэнцэтгэл биш {one}.", INOUT[1] + f"At $x = 1$ the original inequality is {'true' if ins else 'false'}."),
                    o(ans_ineq(-r, r, True, rel)[0], "symmetric-roots", f"Энэ нь $x^2 {rel} {r*r}$ тэнцэтгэл бишийн шийд.", f"That solves $x^2 {rel} {r*r}$ instead.")],
             (f"$x$ сөрөг байж болох тул $x$-д хувааж болохгүй. ${cf(a)}x(x - {r}) {rel} 0$. Тэгшитгэлийн шийд $x = 0$, $x = {r}$, парабол дээшээ нээгдэнэ. Хариу: {g[0]}.", f"$x$ may be negative, so dividing by it is not allowed. ${cf(a)}x(x - {r}) {rel} 0$. The roots are $x = 0$, $x = {r}$, and the parabola opens up. Answer: {g[1]}."),
             ("$x$ сөрөг бол хуваахад тэнцэтгэл бишийн тэмдэг яах вэ? Хуваахын оронд бүгдийг нэг талд гаргаарай.", "What happens to the inequality sign if $x$ is negative? Bring everything to one side instead of dividing."), [solves(f"{a}*x**2 {PY[rel]} {a*r}*x", set_str(0, r, ins, eq))])


@G.kind("figure", 2, [([1, -3, -4], (-2, -1, 0, 3), "<"), ([-1, 2, 8], (-3, -2, 0, 2), "\\ge"), ([2, 8, -10], (-3, -1, 1, 2), ">")])
def _(cs, xs, rel):
    f = lambda x: cs[0] * x * x + cs[1] * x + cs[2]
    h = Q(-cs[1], 2 * cs[0])
    z = next(x for x in xs if f(x) == 0)
    z2 = 2 * h - z
    r, s = sorted([Q(z), z2])
    u, v = [(p, q) for p in xs for q in xs if p < q and f(p) == f(q)][0]
    up = cs[0] > 0
    good, ins = ans_ineq(r, s, up, rel)
    g = say(good)
    T = table(["$x$", *[m(x) for x in xs]], [["$f(x)$", *[m(f(x)) for x in xs]]])
    eq = rel in ("\\ge", "\\le")
    return P(f"Хүснэгтэд $f$ квадрат функцийн дөрвөн утгыг өгчээ.{T}$f(x) {rel} 0$ байх бүх бодит $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The table gives four values of a quadratic function $f$.{T}Write all real $x$ with $f(x) {rel} 0$ as an inequality.",
             good, [o(ans_ineq(r, s, not up, rel)[0], "inside-outside", "Хүснэгтийн утгуудын тэмдгийг дахин хараарай. Энэ хэсэгт $f(x)$-ийн тэмдэг эсрэг байна.", "Look at the signs in the table again. On this part $f(x)$ has the opposite sign."),
                    o(ans_ineq(*sorted([-r, -s]), up, rel)[0], "root-signs", "Захын тоонуудын тэмдэг эсрэг байна. Хүснэгтэд $f(x) = 0$ байх $x$-ийг хараарай.", "The end numbers have the wrong signs. Look for the $x$ with $f(x) = 0$ in the table."),
                    o(ans_ineq(r, s, up, ST[rel])[0], "end-points", *ENDS)],
             (f"$f({u}) = f({v})$ тул тэгш хэмийн тэнхлэг $x = {rat(h)}$. $f({z}) = 0$ тул $f$ бас $x = {rat(z2)}$ үед тэг болно. Утгуудаас харахад парабол {'дээшээ' if up else 'доошоо'} нээгдэнэ. Хариу: {g[0]}.", f"$f({u}) = f({v})$, so the axis of symmetry is $x = {rat(h)}$. $f({z}) = 0$, so $f$ is zero at $x = {rat(z2)}$ too. The values show that the parabola opens {'up' if up else 'down'}. Answer: {g[1]}."),
             ("Хоёр $x$-д функцийн утга тэнцүү байна. Эндээс тэгш хэмийн тэнхлэгийг олоорой.", "The function has equal values at two of the $x$. Find the axis of symmetry from them."), [solves(f"{sy(cs)} {PY[rel]} 0", set_str(r, s, ins, eq))])


@G.kind("multi-step", 2, [(3, 7, "\\le"), (-2, 11, "<"), (5, 19, "\\le")])
def _(h, n, rel):
    cs = [1, -2 * h, h * h - n]
    k = math.isqrt(n)
    c = 2 * k + 1
    lo, hi = h - k, h + k
    f = lambda x: x * x + cs[1] * x + cs[2]
    b1 = f"x {sg(-h)}"
    return P(f"${pol(cs)} {rel} 0$ тэнцэтгэл бишийг хангах хэдэн бүхэл тоо байна вэ?", f"How many integers satisfy ${pol(cs)} {rel} 0$?",
             m(c), [o(m(2 * k), "middle-missed", f"Нэг тоо дутуу. $x = {h}$ тоог ч тоолох ёстой.", f"One number is missing. $x = {h}$ counts too."),
                    o(m(k), "one-side", f"$x = {h}$ тооноос нэг талд байгаа тоонуудыг л тоолжээ.", f"Only the numbers on one side of $x = {h}$ were counted."),
                    o(m(2 * k + 3), "rounded-up", f"${b1}$ нь ${k+1}$ байж болохгүй, учир нь ${(k+1)**2} > {n}$.", f"${b1}$ cannot be ${k+1}$, because ${(k+1)**2} > {n}$.")],
             (f"$({b1})^2 {rel} {n}$. ${k}^2 < {n} < {k+1}^2$ тул бүхэл $x$-д $-{k} \\le {b1} \\le {k}$, өөрөөр хэлбэл ${lo} \\le x \\le {hi}$. Нийт ${c}$ тоо.", f"$({b1})^2 {rel} {n}$. Since ${k}^2 < {n} < {k+1}^2$, for an integer $x$ we have $-{k} \\le {b1} \\le {k}$, that is ${lo} \\le x \\le {hi}$. ${c}$ numbers in all."),
             (f"Бүтэн квадрат ялгаад, ямар бүхэл тоонуудын квадрат тохирохыг хараарай.", "Complete the square and see what integers have a square that fits."), [f"{f(lo - 1)} > 0", f"({lo})**2 + ({cs[1]})*({lo}) + ({cs[2]}) < 0", f"({hi})**2 + ({cs[1]})*({hi}) + ({cs[2]}) < 0", f"({hi + 1})**2 + ({cs[1]})*({hi + 1}) + ({cs[2]}) > 0", f"Eq({hi} - ({lo}) + 1, {c})"])


@G.kind("figure", 2, [([1, -2, -2], 1, 2, "<", (-5, 7)), ([-1, 0, 4], -1, -2, "\\le", (-6, 6)), ([1, 2, -1], 2, 3, ">", (-5, 8))])
def _(cs, k, b, rel, yr):
    f = lambda x: cs[0] * x * x + cs[1] * x + cs[2]
    d = [cs[0], cs[1] - k, cs[2] - b]
    q = math.isqrt(d[1] ** 2 - 4 * d[0] * d[2])
    r, s = sorted([Q(-d[1] - q, 2 * d[0]), Q(-d[1] + q, 2 * d[0])])
    assert f(r) == k * r + b and f(s) == k * s + b and yr[0] <= min(f(r), f(s)) and max(f(r), f(s)) <= yr[1]
    up = d[0] > 0
    good, ins = ans_ineq(r, s, up, rel)
    g = say(good)
    fig = plane(x=(-6, 6), y=yr, lines=[(k, b)], paths=curve(f, (-6, 6), yr), points=[(float(t), float(f(t))) for t in (r, s)])
    under = rel in ("<", "\\le")
    eq = rel in ("\\ge", "\\le")
    return P(f"Зурагт $y = f(x)$ парабол ба $y = g(x)$ шулууныг өгчээ. $f(x) {rel} g(x)$ байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The figure shows the parabola $y = f(x)$ and the line $y = g(x)$. Write all $x$ with $f(x) {rel} g(x)$ as an inequality.",
             good, [o(ans_ineq(r, s, not up, rel)[0], "inside-outside", f"Энэ хэсэгт парабол шулуунаас {'дээгүүр' if under else 'доогуур'} байна.", f"On this part the parabola is {'above' if under else 'below'} the line."),
                    o(ans_ineq(*sorted([f(r), f(s)]), up, rel)[0], "y-values", "Огтлолцлын цэгүүдийн $y$ координатыг бичжээ. $x$-ийн утгууд хэрэгтэй.", "These are the $y$-coordinates of the common points. The $x$-values are needed."),
                    o(ans_ineq(r, s, up, ST[rel])[0], "end-points", *ENDS)],
             (f"График $x = {rat(r)}$ ба $x = {rat(s)}$ үед огтлолцоно. Парабол шулуунаас {'доогуур' if under else 'дээгүүр'} байх хэсгийг авна, захын тоонууд {'орно' if eq else 'орохгүй'}. Хариу: {g[0]}.", f"The graphs meet at $x = {rat(r)}$ and $x = {rat(s)}$. Take the part where the parabola is {'below' if under else 'above'} the line, {'with' if eq else 'without'} the end numbers. Answer: {g[1]}."),
             ("Огтлолцлын цэгүүд графикийг гурван хэсэгт хуваана. Хэсэг бүрд парабол дээр нь байна уу, шулуун дээр нь байна уу?", "The common points divide the picture into three parts. In each part, is the parabola on top or the line?"), [solves(f"{sy(cs)} {PY[rel]} {k}*x + ({b})", set_str(r, s, ins, eq))], fig=fig)


TR = [
    [("x^2 + 4 > 0", 1, "x**2+4 > 0"), ("x^2 - 4x + 4 > 0", 0, "x**2-4*x+4 > 0"), ("x^2 + 2x + 5 > 0", 1, "x**2+2*x+5 > 0"), ("-x^2 - 1 < 0", 1, "-x**2-1 < 0")],
    [("x^2 - 6x + 9 \\ge 0", 1, "x**2-6*x+9 >= 0"), ("x^2 + x - 1 > 0", 0, "x**2+x-1 > 0"), ("x^2 + 3x + 3 > 0", 1, "x**2+3*x+3 > 0"), ("x^2 > x", 0, "x**2 > x")],
    [("-x^2 + 2x - 1 < 0", 0, "-x**2+2*x-1 < 0"), ("x^2 + 2x + 1 \\ge 0", 1, "x**2+2*x+1 >= 0"), ("x^2 \\ge x", 0, "x**2 >= x"), ("x^2 + 4x + 3 > 0", 0, "x**2+4*x+3 > 0")],
]
TX = [("Дугаар $2$: $(x - 2)^2$ нь $x = 2$ үед $0$ болох тул тэнд биелэхгүй. Бусад нь үргэлж биелнэ: $x^2 + 4 \\ge 4$, $(x + 1)^2 + 4 \\ge 4$, $-x^2 - 1 \\le -1$.", "Number $2$: $(x - 2)^2$ is $0$ at $x = 2$, so it fails there. The others always hold: $x^2 + 4 \\ge 4$, $(x + 1)^2 + 4 \\ge 4$, $-x^2 - 1 \\le -1$."),
      ("Дугаар $1$: $(x - 3)^2 \\ge 0$ үргэлж үнэн. Дугаар $3$: $D = 9 - 12 = -3$, парабол тэнхлэгээс дээгүүр. Дугаар $2$ нь $x = 0$ үед, дугаар $4$ нь $x = 1$ үед худал.", "Number $1$: $(x - 3)^2 \\ge 0$ is always true. Number $3$: $D = 9 - 12 = -3$, so the parabola stays above the axis. Number $2$ is false at $x = 0$ and number $4$ at $x = 1$."),
      ("Дугаар $2$: $(x + 1)^2 \\ge 0$ үргэлж үнэн. Дугаар $1$ нь $x = 1$ үед, дугаар $3$ нь $x = \\frac{1}{2}$ үед, дугаар $4$ нь $x = -2$ үед худал.", "Number $2$: $(x + 1)^2 \\ge 0$ is always true. Number $1$ is false at $x = 1$, number $3$ at $x = \\frac{1}{2}$, number $4$ at $x = -2$.")]


@G.kind("compare", 3, [(0,), (1,), (2,)])
def _(i):
    n = sum(t[1] for t in TR[i])
    T = lambda a, b: table([a, b], [[m(j + 1), m(t[0])] for j, t in enumerate(TR[i])])
    few = ("Үргэлж биелэх зарим тэнцэтгэл бишийг орхижээ. Параболын орой $x$ тэнхлэгээс дээгүүр, доогуур, эсвэл яг тэнхлэг дээр байгааг хараарай.", "Some that always hold were missed. See whether the vertex lies above, below or exactly on the $x$-axis.")
    many = ("Тоолсон зарим нь ядаж нэг $x$-д биелэхгүй. Бодит шийдтэй тэгшитгэлүүдийг анхаараарай.", "Some of those you counted fail for at least one $x$. Watch the ones with a real root.")
    chk = [f"Eq(solve_univariate_inequality({t[2]}, Symbol('x'), relational=False) == S.Reals, {bool(t[1])})" for t in TR[i]]
    return P(f"Дөрвөн тэнцэтгэл биш өгчээ.{T('Дугаар', 'Тэнцэтгэл биш')}Хэд нь бүх бодит $x$-д биелэх вэ? Тоог нь бичээрэй.", f"Here are four inequalities.{T('Number', 'Inequality')}How many of them hold for every real $x$? Write the number.",
             m(n), [o(m(j), "count-low" if j < n else "count-high", *(few if j < n else many)) for j in (n + 1, n - 1, n + 2, n - 2) if 0 <= j <= 4],
             (TX[i][0] + f" Нийт ${n}$.", TX[i][1] + f" The total is ${n}$."), ("Нэг ч гэсэн $x$-д худал болбол тэр тэнцэтгэл бишийг тоолохгүй.", "If it is false for even one $x$, do not count it."), chk)


@G.kind("reverse", 3, [(-2, -2, 5, ">"), (3, -4, 1, "\\le"), (-1, 1, 6, "<")])
def _(a, r, s, rel):
    b, c = -a * (r + s), a * r * s
    good, ins = ans_ineq(r, s, a > 0, rel)
    g = say(good)
    A_ = lambda p, q: f"${pt(p, q)}$"
    fac = f"{cf(a)}(x {sg(-r)})(x {sg(-s)})"
    first = o(A_(-(r + s), r * s), "a-forgotten", f"$x^2$-ын коэффициент ${a}$ гэдгийг тооцоогүй байна.", f"The coefficient ${a}$ of $x^2$ was not used.")
    return P(f"${cf(a)}x^2 + bx + c {rel} 0$ тэнцэтгэл бишийн бүх шийд нь {g[0]}. $(b,\\ c)$ хосыг олоорой.", f"The solutions of ${cf(a)}x^2 + bx + c {rel} 0$ are {g[1]}. Find the pair $(b,\\ c)$.",
             A_(b, c), [first,
                        o(A_(-b, c), "b-sign", "$b$-гийн тэмдгийг алджээ. Хаалт нээж шалгаарай.", "The sign of $b$ is wrong. Open the brackets to check."),
                        o(A_(b, -c), "c-sign", "$c$-гийн тэмдгийг алджээ. $x = 0$ үеийн утгыг шалгаарай.", "The sign of $c$ is wrong. Check the value at $x = 0$.")],
             (f"Захын тоонууд нь тэгшитгэлийн шийд. ${fac} = {pol([a, b, c])}$. Иймд $b = {b}$, $c = {c}$.", f"The end numbers are the roots of the equation. ${fac} = {pol([a, b, c])}$. So $b = {b}$, $c = {c}$."),
             ("Захын хоёр тоонд квадрат илэрхийлэл ямар утга авах вэ?", "What value does the quadratic expression take at the two end numbers?"), [solves(f"{sy([a, b, c])} {PY[rel]} 0", set_str(r, s, ins, rel in ("\\le", "\\ge")))])


@G.kind("modelling", 2, [(40, 96), (60, 200), (50, 150)])
def _(p, s):
    h = p // 2
    q = math.isqrt(h * h - 4 * s)
    r, t = (h - q) // 2, (h + q) // 2
    assert r * t == s and r + t == h
    return P(f"Тэгш өнцөгт талбайг тойруулан нийт ${p}$ м хашаа барина. Талбай нь ${s}$ м²-аас багагүй байх ёстой. Нэг талын урт $x$ метрийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"A fence ${p}$ m long goes all the way round a rectangular plot. The area must be at least ${s}$ m². Write all possible lengths $x$, in metres, of one side as a double inequality.",
             m(f"{r} \\le x \\le {t}"), [o(m(f"0 < x < {h}"), "area-ignored", "Энэ нь зөвхөн тал эерэг байх нөхцөл. Талбайн нөхцөлийг ашиглаагүй байна.", "This only makes the sides positive. The condition on the area was not used."),
                                          o(m(f"x \\ge {r}"), "one-root", "$x$ хэт том бол нөгөө тал богиносож, талбай багасна.", "If $x$ is too large, the other side becomes short and the area drops."),
                                          o(both(f"x \\le {r}", f"x \\ge {t}"), "inside-outside", f"Энэ хэсэгт талбай ${s}$ м²-аас ихгүй байна. Сөрөг тоонд хуваахад тэмдэг эргэнэ.", f"There the area is at most ${s}$ m². Dividing by a negative number turns the sign round.")],
             (f"Нөгөө тал ${h} - x$. $x({h} - x) \\ge {s}$, ${pol([1, -h, s])} \\le 0$, $(x - {r})(x - {t}) \\le 0$. Иймд ${r} \\le x \\le {t}$.", f"The other side is ${h} - x$. $x({h} - x) \\ge {s}$, ${pol([1, -h, s])} \\le 0$, $(x - {r})(x - {t}) \\le 0$. So ${r} \\le x \\le {t}$."),
             ("Зэргэлдээ хоёр талын нийлбэр хэд вэ? Нөгөө талыг $x$-ээр илэрхийлээрэй.", "What is the sum of two neighbouring sides? Express the other side in terms of $x$."), [solves(f"x*({h} - x) >= {s}", set_str(r, t, True, True))])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Параметр ба олон алхамт бодлого", "Parameters and multi-step problems"),
         ("Нөхцөлийг дискриминант эсвэл квадрат тэнцэтгэл биш болгож хувиргаарай.", "Turn the condition into a discriminant or a quadratic inequality."),
         ("Дискриминант, тэнцэтгэл биш, комплекс тоог нэг бодлогод хослуулж хэрэглэх.", "Combine discriminants, inequalities and complex numbers in one problem."),
         ("Бодит шийдгүй байх нөхцөл $D < 0$. $D$-д $k$ орсон бол энэ нь $k$-гийн тэнцэтгэл биш болно.", "No real solution means $D < 0$. If $D$ contains $k$, this is an inequality for $k$."))


@H.kind("multi-step", 2, [("x^2 - 3|x| - 10 < 0", -3, -10, 5, "<"), ("x^2 + 2|x| - 8 \\le 0", 2, -8, 2, "\\le"), ("x^2 - |x| - 12 > 0", -1, -12, 4, ">")])
def _(L, b, c, r, rel):
    other = Q(c, r)
    assert other < 0 and r + other == -b
    eq = rel == "\\le"
    good, ins = ans_ineq(-r, r, True, rel)
    g = say(good)
    ap = f"|x| + {-other}"
    k = "\\le" if eq else "<"
    zt = ("үнэн", "true") if ins else ("худал", "false")
    return P(f"${L}$ тэнцэтгэл бишийг бодоорой. Хариуг абсолют утгын тэмдэггүй тэнцэтгэл бишээр бичээрэй.", f"Solve ${L}$. Write the answer as an inequality without absolute value bars.",
             good, [o(ans_ineq(other, r, True, rel)[0], "bars-dropped", "Абсолют утгын тэмдгийг орхисон байна. Сөрөг $x$-д $|x| = -x$.", "The absolute value bars were dropped. For negative $x$, $|x| = -x$."),
                    o(m(f"0 {k} x {k} {r}") if ins else m(f"x > {r}"), "negative-side-lost", "Сөрөг $x$-ийн шийдийг орхижээ. $x$ тохирвол $-x$ ч тохирно.", "The negative solutions are missing. If $x$ works, so does $-x$."),
                    o(ans_ineq(-r, r, False, rel)[0], "inside-outside", INOUT[0] + f"$x = 0$ үед анхны тэнцэтгэл биш {zt[0]}.", INOUT[1] + f"At $x = 0$ the original inequality is {zt[1]}.")],
             (f"$x^2 = |x|^2$ тул $(|x| - {r})({ap}) {rel} 0$. ${ap} > 0$ учраас $|x| {rel} {r}$. Хариу: {g[0]}.", f"$x^2 = |x|^2$, so $(|x| - {r})({ap}) {rel} 0$. Since ${ap} > 0$, $|x| {rel} {r}$. Answer: {g[1]}."),
             ("$t = |x|$ гэж тэмдэглээрэй. Тэгвэл $x^2$ юу болох вэ?", "Write $t = |x|$. What does $x^2$ become?"), [f"Eq({r}**2 + ({b})*{r} + ({c}), 0)", f"({r + 1})**2 + ({b})*{r + 1} + ({c}) > 0", f"({r - 1})**2 + ({b})*{r - 1} + ({c}) < 0", f"Eq(expand((x - {r})*(x + {-other}) - (x**2 + ({b})*x + ({c}))), 0)"])


@H.kind("reverse", 3, [(-1, 1, 3, -2, 6), (1, 1, 8, -4, 8), (2, 5, -4, 1, 4)])
def _(u, v, w, lo, hi):
    """x^2 + u k x + (v k + w) has no real root for lo < k < hi."""
    kx = {-1: "- kx", 1: "+ kx", 2: "+ 2kx"}[u]
    L = f"x^2 {kx} + {cf(v)}k {sg(w)} = 0"
    d4 = [u * u, -4 * v, -4 * w]
    g = u * u
    mid = f", ${pol([Q(t, g) for t in d4], 'k')} < 0$" if g != 1 else ""
    fac = f"(k {sg(-lo)})(k {sg(-hi)}) < 0"
    ds = f"$D = {pol(d4, 'k')} < 0$" + mid
    return P(f"$k$ бодит тоо. ${L}$ тэгшитгэл бодит шийдгүй байх $k$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"$k$ is a real number. Write, as an inequality, all values of $k$ for which ${L}$ has no real solution.",
             m(f"{lo} < k < {hi}"), [o(both(f"k < {lo}", f"k > {hi}"), "inside-outside", "Энэ хэсэгт дискриминант эерэг, өөрөөр хэлбэл хоёр бодит шийдтэй.", "There the discriminant is positive, so there are two real solutions."),
                                     o(m(f"{lo} \\le k \\le {hi}"), "end-points", "Захын утгуудад $D = 0$ бөгөөд нэг бодит шийд бий.", "At the end values $D = 0$ and there is one real solution."),
                                     o(m(f"{-hi} < k < {-lo}"), "root-signs", "$k$-гийн квадрат гурван гишүүнтийг үржигдэхүүн болгон задлахдаа тэмдгийг алджээ.", "A sign was lost when the quadratic in $k$ was factored.")],
             (f"{ds}. ${fac}$ тул ${lo} < k < {hi}$.", f"{ds}. ${fac}$, so ${lo} < k < {hi}$."),
             ("Дискриминантыг $k$-гаар илэрхийлээрэй.", "Express the discriminant in terms of $k$."), [f"Eq(expand(discriminant(x**2 + ({u})*Symbol('k')*x + ({v})*Symbol('k') + ({w}), x) - {u*u}*(Symbol('k') - ({lo}))*(Symbol('k') - ({hi}))), 0)"])


@H.kind("multi-step", 3, [(1, -4, 2, -3), (1, 2, -2, 1), (-1, 6, 2, 1)])
def _(a, p, kk, b):
    q = p - kk
    lim = Q(q * q, 4 * a) + b
    rel = ">" if a > 0 else "<"
    par = f"{cf(a)}x^2 {'-' if p < 0 else '+'} {abs(p)}x + k"
    st = pol([kk, b])
    diff = f"{cf(a)}x^2 {'-' if q < 0 else '+'} {abs(q)}x + k {sg(-b)}"
    dd = f"{q*q} {'-' if a > 0 else '+'} 4(k {sg(-b)}) < 0"
    G_ = lambda s, v: m(f"k {s} {rat(v)}")
    return P(f"$y = {par}$ парабол бүхэлдээ $y = {st}$ шулуунаас {'дээгүүр' if a > 0 else 'доогуур'} байрлана. $k$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The whole parabola $y = {par}$ lies {'above' if a > 0 else 'below'} the line $y = {st}$. Write all values of $k$ as an inequality.",
             G_(rel, lim), [o(G_(ST[rel], lim), "end-points", f"$k = {rat(lim)}$ үед шулуун параболтой нэг ерөнхий цэгтэй болно.", f"At $k = {rat(lim)}$ the line and the parabola have one common point."),
                            o(G_("<" if a > 0 else ">", lim), "wrong-direction", "Энэ үед парабол, шулуун хоёр огтлолцоно. $k$-г өсгөхөд парабол дээшээ шилждэг.", "Then the parabola and the line cross. When $k$ grows, the parabola moves up."),
                            o(G_(rel, Q(p * p, 4 * a)), "axis-not-line", "Энэ нь парабол $x$ тэнхлэгийг огтлохгүй байх нөхцөл. Энд шулуунтай нь жишнэ.", "That keeps the parabola away from the $x$-axis. Here it is compared with the line.")],
             (f"${diff} {rel} 0$ тэнцэтгэл биш бүх $x$-д биелнэ. Тиймээс $D < 0$: ${dd}$, $k {rel} {rat(lim)}$.", f"${diff} {rel} 0$ must hold for every $x$. So $D < 0$: ${dd}$, $k {rel} {rat(lim)}$."),
             ("Хоёр функцийн ялгаврыг авч үзээрэй. Тэр ялгавар хэзээ ч тэг болж болохгүй.", "Look at the difference of the two functions. It may never be zero."), [f"Eq(discriminant({a}*x**2 + ({q})*x + {S_(lim)} - ({b}), x), 0)", f"discriminant({a}*x**2 + ({q})*x + {S_(lim + a)} - ({b}), x) < 0"])


@H.kind("multi-step", 3, [(([1, -1, -6], "\\le", -2, 3), ([1, -4, 3], ">", 1, 3), "-2 \\le x < 1", "Interval(-2, 1, False, True)", ("-2 \\le x \\le 1", "1 < x \\le 3")),
                          (([1, 0, -9], "<", -3, 3), ([1, -5, 4], "\\ge", 1, 4), "-3 < x \\le 1", "Interval(-3, 1, True, False)", ("-3 < x < 1", "1 < x < 3")),
                          (([1, -7, 6], "\\le", 1, 6), ([1, -1, -12], ">", -3, 4), "4 < x \\le 6", "Interval(4, 6, True, False)", ("4 \\le x \\le 6", "1 \\le x < 4"))])
def _(f1, f2, good, sset, wr):
    E1, E2 = (f"{pol(f[0])} {f[1]} 0" for f in (f1, f2))
    a1, a2 = (say(ans_ineq(f[2], f[3], True, f[1])[0]) for f in (f1, f2))
    si = lambda f: f"solve_univariate_inequality({sy(f[0])} {PY[f[1]]} 0, Symbol('x'), relational=False)"
    return P(f"${E1}$ ба ${E2}$ тэнцэтгэл биш зэрэг биелэх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"Write, as a double inequality, all $x$ for which ${E1}$ and ${E2}$ hold at the same time.",
             m(good), [o(a1[0], "one-condition", "Энэ нь зөвхөн эхний тэнцэтгэл бишийн шийд.", "That solves only the first inequality."),
                       o(m(wr[0]), "end-points", "Захын тоо бүрийг хоёр тэнцэтгэл бишид хоёуланд нь орлуулж шалгаарай.", "Test each end number in both inequalities."),
                       o(m(wr[1]), "inside-outside", "Энд хоёр дахь тэнцэтгэл биш биелэхгүй. Парабол нь дээшээ нээгдэнэ.", "Here the second inequality fails. Its parabola opens up.")],
             (f"Эхнийх нь {a1[0]}. Хоёр дахь нь {a2[0]}. Ерөнхий хэсэг нь ${good}$.", f"The first gives {a1[1]}. The second gives {a2[1]}. The common part is ${good}$."),
             ("Хоёр шийдийг нэг тоон шулуун дээр зурж, давхцах хэсгийг олоорой.", "Draw both solutions on one number line and find where they overlap."), [f"Eq(Intersection({si(f1)}, {si(f2)}), {sset})"])


@H.kind("modelling", 3, [(1, 10), (2, 15), (3, 20)])
def _(d, hh):
    v2 = 25 * d * d + 20 * hh
    v = math.isqrt(v2)
    assert v * v == v2
    U = lambda t: (f"${float(t):g}$ м/с", f"${float(t):g}$ m/s")
    r1, r2 = Q(v - 5 * d, 10), Q(v + 5 * d, 10)
    s4 = Q(4 * hh, 5)
    eq = f"5t^2 - vt + {hh} < 0"
    last = f"(t_2 - t_1)^2 = \\frac{{v^2}}{{25}} - {rat(s4)} = {d*d}"
    return P(f"Бөмбөгийг газраас босоо дээш $v$ м/с хурдтай шидэв. $t$ секундын дараах өндөр нь $h = vt - 5t^2$ метр. Бөмбөг нийт ${d}$ секундын турш ${hh}$ метрээс дээгүүр байжээ. $v$-г олоорой.", f"A ball is thrown straight up from the ground at $v$ m/s. After $t$ seconds its height is $h = vt - 5t^2$ metres. For ${d}$ {'second' if d == 1 else 'seconds'} in all it is higher than ${hh}$ metres. Find $v$.",
             U(v), [o(U(v2), "not-rooted", "Энэ нь $v^2$. Язгуур гаргах үлджээ.", "That is $v^2$. The root is still to be taken."),
                    o(U(Q(v, 10)), "time-not-speed", "Энэ тоо нь хамгийн өндөр цэгт хүрэх хугацаа, секундээр.", "This number is the time, in seconds, to the highest point."),
                    o(U(Q(v, 5)), "time-not-speed", "Энэ тоо нь бөмбөг газарт унах хүртэлх хугацаа, секундээр.", "This number is the time, in seconds, until the ball lands.")],
             (f"$vt - 5t^2 > {hh}$, ${eq}$. Энэ нь тэгшитгэлийн $t_1$, $t_2$ шийдийн хооронд биелэх тул $t_2 - t_1 = {d}$. $t_1 + t_2 = \\frac{{v}}{{5}}$, $t_1t_2 = {rat(Q(hh, 5))}$. ${last}$, $v^2 = {v2}$, $v = {v}$ м/с.", f"$vt - 5t^2 > {hh}$, ${eq}$. This holds between the roots $t_1$, $t_2$ of the equation, so $t_2 - t_1 = {d}$. $t_1 + t_2 = \\frac{{v}}{{5}}$, $t_1t_2 = {rat(Q(hh, 5))}$. ${last}$, $v^2 = {v2}$, $v = {v}$ m/s."),
             (f"Бөмбөг ${hh}$ метрийн өндөрт хоёр удаа очно. Тэр хоёр агшны ялгавар хэд вэ?", f"The ball is at ${hh}$ metres twice. How far apart are those two moments?"), [f"Eq({v}*{S_(t)} - 5*{S_(t)}**2, {hh})" for t in (r1, r2)] + [f"Eq({S_(r2)} - {S_(r1)}, {d})"])


@H.kind("reverse", 3, [(1, 2, 9, 5, 2), (1, -3, 1, -24, 5), (2, 1, 9, -9, 3)])
def _(a, h, k, val, t):
    cs = [a, -2 * a * h, a * h * h + k]
    assert k - a * t * t == val
    z = f"{h} + ti"
    return P(f"$f(x) = {pol(cs)}$, $t$ бодит тоо. $f({z}) = {val}$ байх $t$-гийн бүх утгыг олоорой.", f"$f(x) = {pol(cs)}$, and $t$ is a real number. Find all values of $t$ for which $f({z}) = {val}$.",
             m(f"t = \\pm {t}"), [o(m(f"t = {t}"), "one-of-two", "Хоёр хариутай. $t^2$-ын утгаас хоёр тоо гарна.", "There are two answers. The value of $t^2$ gives two numbers."),
                                  o(("ийм $t$ байхгүй", "there is no such $t$"), "i2-plus", f"$(ti)^2 = -t^2$ тул $f({z})$ нь ${k}$ тооноос бага байж болно.", f"$(ti)^2 = -t^2$, so $f({z})$ can be less than ${k}$."),
                                  o(m(f"t = \\pm {t*t}"), "not-rooted", "Энэ нь $t^2$-ын утга. Язгуур гаргах үлджээ.", "That is the value of $t^2$. The root is still to be taken.")],
             (f"$f(x) = {vf(a, h, k)}$. $f({z}) = {cf(a)}(ti)^2 + {k} = {k} - {cf(a)}t^2$. ${k} - {cf(a)}t^2 = {val}$, $t^2 = {t*t}$, $t = \\pm {t}$.",) * 2,
             ("$f(x)$-ийг оройн хэлбэрт бичвэл орлуулахад хялбар болно.", "In vertex form the substitution is much shorter."), [f"Eq(expand({sy(cs, f'({h}) + ({s}{t})*I')}), {val})" for s in ("", "-")])


# ---------------------------------------------------------------- Challenge
CH = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Эдгээр бодлого илүү хүнд. Далд байгаа квадратыг хайгаарай.", "These problems are harder. Look for the hidden quadratic."),
          ("Орлуулга, тэгш хэм, хосмог тооны чанарыг шинэ нөхцөлд хэрэглэх.", "Use substitution, symmetry and conjugates in new situations."),
          ("Давтагдаж байгаа илэрхийллийг нэг үсгээр тэмдэглэвэл бодлого танил хэлбэрт орно.", "Give a repeated expression one letter and the problem takes a familiar form."))


@CH.kind("multi-step", 4, [(1, 1, 2), (-1, 1, 3), (2, 1, 2)])
def _(h, p, q):
    u, v = -(h * h + p * p), -(h * h + q * q)
    e = pol([1, -2 * h, 0])
    b, c = -(u + v), u * v
    L = f"({e})^2 + {b}({e}) + {c} = 0"
    J = lambda s, t: tuple(f"${s}${w}${t}$" for w in (" эсвэл ", " or "))
    e1, e2 = (f"{pol([1, -2*h, -t])} = 0" for t in (u, v))
    return P(f"${L}$ тэгшитгэлийн дөрвөн комплекс шийдийг олоорой.", f"Find the four complex solutions of ${L}$.",
             J(pmi(h, p), pmi(h, q)), [o(J(f"x = {u}", f"x = {v}"), "not-asked", f"Энэ нь ${e}$ илэрхийллийн утгууд. $x$-ийг олох үлджээ.", f"These are the values of ${e}$. It remains to find $x$."),
                                       o(J(pmi(-h, p), pmi(-h, q)), "h-sign", "Бодит хэсгийн тэмдэг эсрэг байна. Бүтэн квадратыг дахин шалгаарай.", "The real part has the wrong sign. Check the completed square again."),
                                       o(J(pmr(h, p), pmr(h, q)), "lost-i", "Хоёр квадрат тэгшитгэлийн дискриминант хоёулаа сөрөг тул шийд бодит биш.", "Both quadratic equations have a negative discriminant, so the solutions are not real.")],
             (f"$t = {e}$ гэвэл ${pol([1, b, c], 't')} = 0$, $t = {u}$ эсвэл $t = {v}$. ${e1}$ тэгшитгэлээс ${pmi(h, p)}$, ${e2}$ тэгшитгэлээс ${pmi(h, q)}$.", f"With $t = {e}$ we get ${pol([1, b, c], 't')} = 0$, $t = {u}$ or $t = {v}$. ${e1}$ gives ${pmi(h, p)}$ and ${e2}$ gives ${pmi(h, q)}$."),
             (f"${e}$ хоёр удаа орсон байна. Түүнийг $t$ гэж тэмдэглээрэй.", f"${e}$ appears twice. Call it $t$."), [f"Eq(expand((({z})**2 - ({2*h})*({z}))**2 + {b}*(({z})**2 - ({2*h})*({z})) + {c}), 0)" for z in (ex((h, p)), ex((h, -p)), ex((h, q)), ex((h, -q)))])


@CH.kind("multi-step", 5, [(1, 3, 5, 7), (1, 2, 3, 4), (-4, -1, 2, 5)])
def _(a, b, c, d):
    s = a + d
    e = pol([1, -s, 0])
    p, q = a * d, b * c
    mid, val = -Q(p + q, 2), -Q(q - p, 2) ** 2
    low = -Q(s * s, 4)
    assert mid >= low
    h = Q(s, 2)
    fh = (h - a) * (h - b) * (h - c) * (h - d)
    L = "".join(f"(x {sg(-t)})" for t in (a, b, c, d))
    y2 = f"y = (t {sg(p)})(t {sg(q)}) = {vf(1, mid, val, 't')}"
    pr = f"({pol([1, -s, p])})({pol([1, -s, q])})"
    return P(f"$y = {L}$ функцийн хамгийн бага утгыг олоорой.", f"Find the least value of $y = {L}$.",
             m(val), [o(m(fh), "middle-point", f"Энэ нь $x = {rat(h)}$ үеийн утга. Тэнд функц хамгийн бага биш.", f"That is the value at $x = {rat(h)}$. The function is not least there."),
                      o(m(0), "zero-assumed", f"Функц сөрөг утга ч авна. ${a} < x < {b}$ завсарт шалгаарай.", f"The function takes negative values too. Look at ${a} < x < {b}$."),
                      o(m(-val), "sign", f"Функц ${a} < x < {b}$ завсарт сөрөг утга авдаг тул хамгийн бага утга сөрөг байна.", f"The function is negative for ${a} < x < {b}$, so its least value is negative.")],
             (f"Захын хоёр, дундын хоёр үржигдэхүүнийг үржүүлбэл ${pr}$. $t = {e}$ гэвэл ${y2.replace('- 0)', '+ 0)')}$. $t \\ge {rat(low)}$ тул $t = {rat(mid)}$ байж болно. Хамгийн бага утга нь ${rat(val)}$.", f"Multiplying the outer two and the inner two factors gives ${pr}$. With $t = {e}$, ${y2.replace('- 0)', '+ 0)')}$. Since $t \\ge {rat(low)}$, the value $t = {rat(mid)}$ is possible. The least value is ${rat(val)}$."),
             ("Эхний ба сүүлийн, дараа нь дундын хоёр үржигдэхүүнийг хослуулаарай. Ижил хэсэг гарна.", "Pair the first factor with the last, then the two in the middle. The same part appears in both."), [f"Eq(expand((x - ({a}))*(x - ({b}))*(x - ({c}))*(x - ({d})) - (x**2 - ({s})*x - {S_(mid)})**2 - ({S_(val)})), 0)", f"{S_(s)}**2 + 4*{S_(mid)} >= 0"])


@CH.kind("reverse", 5, [(2, 5, ">"), (3, 4, "<"), (-2, 4, ">")])
def _(r, s, rel):
    b, c = -(r + s), r * s
    u, v = sorted([Q(1, r), Q(1, s)])
    up = c > 0
    good, ins = ans_ineq(u, v, up, rel)
    g = say(good)
    ba = cf(b) + "a"
    return P(f"$ax^2 + bx + c < 0$ тэнцэтгэл бишийн бүх шийд нь ${r} < x < {s}$. $cx^2 + bx + a {rel} 0$ тэнцэтгэл бишийг бодож, хариуг $x$-ийн тэнцэтгэл бишээр бичээрэй.", f"The solutions of $ax^2 + bx + c < 0$ are ${r} < x < {s}$. Solve $cx^2 + bx + a {rel} 0$ and write the answer as an inequality for $x$.",
             good, [o(ans_ineq(u, v, not up, rel)[0], "inside-outside", "Шинэ илэрхийлэл $x = 0$ үед $a$ утгатай. $a$ ямар тэмдэгтэй вэ?", "At $x = 0$ the new expression has the value $a$. What is the sign of $a$?"),
                    o(ans_ineq(*sorted([-u, -v]), up, rel)[0], "root-signs", "Захын тоонуудын тэмдэг эсрэг байна. Нэгийг нь шинэ тэгшитгэлд орлуулж шалгаарай.", "The end numbers have the wrong signs. Put one of them into the new equation."),
                    o(ans_ineq(r, s, up, rel)[0], "roots-not-inverted", "Коэффициентын дараалал солигдоход шийд нь урвуу тоо болж өөрчлөгдөнө.", "When the coefficients change places, the roots turn into their reciprocals.")],
             (f"Шийд хоёр тооны хооронд байгаа тул $a > 0$, $ax^2 + bx + c = a(x {sg(-r)})(x {sg(-s)})$. Иймд $b = {ba}$, $c = {c}a$. $a$-д хуваавал ${pol([c, b, 1])} {rel} 0$. Тэгшитгэлийн шийд $x = {rat(u)}$, $x = {rat(v)}$, парабол {'дээшээ' if up else 'доошоо'} нээгдэнэ. Хариу: {g[0]}.", f"The solutions lie between two numbers, so $a > 0$, and $ax^2 + bx + c = a(x {sg(-r)})(x {sg(-s)})$. Hence $b = {ba}$, $c = {c}a$. Dividing by $a$ gives ${pol([c, b, 1])} {rel} 0$. The roots are $x = {rat(u)}$, $x = {rat(v)}$, and the parabola opens {'up' if up else 'down'}. Answer: {g[1]}."),
             ("$b$ ба $c$-г $a$-гаар илэрхийлээрэй. $a$-гийн тэмдгийг эхлээд тогтоогоорой.", "Express $b$ and $c$ in terms of $a$. Decide the sign of $a$ first."), [solves(f"{sy([c, b, 1])} {PY[rel]} 0", set_str(u, v, ins, False)), solves(f"{sy([1, b, c])} < 0", set_str(r, s, True, False))])


@CH.kind("multi-step", 5, [("(2 + 3i)(1 + 4i)(1 - 2i)", [(2, 3, 1), (1, 4, 1), (1, -2, 1)]), ("(3 + i)^4", [(3, 1, 4)]), ("(2 + i)^3(3 - 2i)", [(2, 1, 3), (3, -2, 1)])])
def _(L, fs):
    n, once, bad, ad, z = 1, 1, 1, 0, (1, 0)
    for a, b, k in fs:
        n, once, bad, ad = n * (a * a + b * b) ** k, once * (a * a + b * b), bad * (a * a - b * b) ** k, ad + k * (a * a + b * b)
        for _i in range(k):
            z = mul(z, (a, b))
    assert z[0] ** 2 + z[1] ** 2 == n
    ns = " \\cdot ".join(f"{a*a+b*b}" + (f"^{k}" if k > 1 else "") for a, b, k in fs)
    T = lambda v: f"{abs(v):,}".replace(",", "\\,") if abs(v) >= 10000 else rat(v)
    prod = "*".join(f"{ex((a, b))}**{k}" for a, b, k in fs)
    conj = ",\\ ".join(f"({co(a, b)})({co(a, -b)}) = {a*a+b*b}" for a, b, k in fs)
    return P(f"$a$, $b$ бодит тоо ба ${L} = a + bi$. $a^2 + b^2$-ыг олоорой.", f"$a$, $b$ are real numbers and ${L} = a + bi$. Find $a^2 + b^2$.",
             m(T(n)), [o(m(T(bad)), "i2-plus", "Хосмог хоёр тооны үржвэрт квадратууд хасагдахгүй, нэмэгдэнэ.", "In the product of two conjugates the squares are added, not subtracted."),
                       o(m(T(ad)), "added", "Үржигдэхүүн тус бүрээс гарах тоог нэмжээ. Тэдгээр нь үржигдэнэ.", "The numbers that come from the factors were added. They multiply."),
                       o(m(T(z[0] ** 2)), "one-part", "Энэ нь зөвхөн $a^2$.", "That is only $a^2$.")],
             (f"$a^2 + b^2 = (a + bi)(a - bi)$. Үржигдэхүүн бүрийг хосмогоор нь солиход үржвэр $a - bi$ болдог. Хос бүрийг тусад нь үржүүлбэл ${conj}$. Хариу: ${ns} = {T(n)}$.", f"$a^2 + b^2 = (a + bi)(a - bi)$. When every factor is replaced by its conjugate, the product becomes $a - bi$. Multiplying each pair separately gives ${conj}$. Answer: ${ns} = {T(n)}$."),
             ("Бүх хаалтыг нээх шаардлагагүй. $a^2 + b^2$-ыг хосмог хоёр тооны үржвэр болгоорой.", "There is no need to open all the brackets. Write $a^2 + b^2$ as a product of two conjugates."), [f"Eq(expand({prod}), {ex(z)})", f"Eq(({z[0]})**2 + ({z[1]})**2, {n})"])


PARTS = [A, B, C_, D, E_, F_, G, H, CH]
