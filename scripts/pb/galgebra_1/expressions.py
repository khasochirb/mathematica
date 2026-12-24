# -*- coding: utf-8 -*-
"""Algebra 1 · Expressions and operations.

Skill: read an expression by its terms, find its value in the right order of
operations, work with powers, open brackets and collect like terms, and turn a
story, a table or a drawing into one simplified expression.
What goes wrong: -x^2 taken for (-x)^2, a division done after the product that
follows it, exponents and bases both combined, only the first sign in a bracket
changed, only the first term multiplied, x and x^2 added together, "a less than
b" written the wrong way round.
Can do it: see structure before calculating (a value that does not depend on x,
a chunk whose value is known, terms that pair off), test a claim about
expressions, and prove a number trick by simplifying it.
"""
import re
from itertools import permutations

from bank_kit import WHY, F, P, Part, Q, S, W, _named, big, geo_fig, lin, nline, polygon, rat, seg, sg, table

UNIT, PREFIX = "expressions-and-operations", "alg1-ex"
TITLE = ("Илэрхийлэл ба үйлдлүүд", "Expressions & Operations")
BLURB = ("Илэрхийллийн утгыг олох, үйлдлийн дараалал, зэрэг, хаалт нээж төсөөтэй гишүүдийг нэгтгэх, өгүүлбэр ба зургаас илэрхийлэл зохиох.",
         "Evaluating expressions, order of operations, powers, opening brackets and combining like terms, and writing expressions from stories and drawings.")
MASTERY = {
    "skill": ("Илэрхийллийн утгыг зөв дарааллаар олж, хаалт нээж хялбарчлан, өгүүлбэр, хүснэгт, зургийг илэрхийлэл болгож бичнэ.",
              "Evaluate an expression in the right order, open brackets and simplify, and write an expression from a story, a table or a drawing."),
    "mistakes": [
        ("$-x^2$ ба $(-x)^2$ хоёрыг адил гэж үзэх.", "Taking $-x^2$ and $(-x)^2$ for the same thing."),
        ("Үржүүлэх, хуваахыг зүүнээс баруун тийш хийхгүй байх.", "Not doing multiplication and division from left to right."),
        ("Зэргүүдийг үржүүлэхдээ суурийг нь бас үржүүлэх.", "Multiplying the bases as well when powers are multiplied."),
        ("Хасах тэмдэгтэй хаалтыг нээхдээ зөвхөн эхний гишүүний тэмдгийг өөрчлөх.", "Changing only the first sign when a bracket with a minus in front is opened."),
        ("Төсөөгүй гишүүдийг нэгтгэх.", "Combining terms that are not like terms."),
    ],
    "canDo": ("Бодохын өмнө бүтцийг нь харж, илэрхийллийн тухай дүгнэлтийг шалгаж, тооны тоглоомын нууцыг хялбарчлан тайлбарлана.",
              "See the structure before calculating, test a claim about expressions, and explain a number trick by simplifying."),
}
WHY.update({
    "sign": ("Нэг тэмдгийг алджээ.", "A sign was lost."),
    "bracket-sign": ("Урд нь хасах тэмдэгтэй хаалтыг нээхэд доторх бүх гишүүний тэмдэг өөрчлөгдөнө.", "When a bracket with a minus in front is opened, the sign of every term inside changes."),
    "first-only": ("Хаалт доторх гишүүн бүрийг үржүүлнэ. Зөвхөн эхнийхийг үржүүлжээ.", "Every term in the bracket is multiplied. Only the first one was."),
    "unlike": ("Төсөөгүй гишүүдийг нэгтгэжээ.", "Terms that are not alike were combined."),
    "order": ("Үйлдлийн дараалал буруу байна.", "The operations were done in the wrong order."),
    "left-right": ("Үржүүлэх, хуваах үйлдлийг зүүнээс баруун тийш хийнэ.", "Multiply and divide from left to right."),
    "square": ("Квадрат нь тоог өөрөөр нь үржүүлсэн үржвэр.", "A square is the number times itself."),
    "swapped": ("Дарааллыг нь сольжээ.", "The order is swapped."),
    "exp-mult": ("Ижил суурьтай зэргүүдийг үржүүлэхэд илтгэгчийг нэмнэ.", "When powers with the same base are multiplied, the exponents are added."),
    "exp-add": ("Зэргийг зэрэг дэвшүүлэхэд илтгэгчийг үржүүлнэ.", "When a power is raised to a power, the exponents are multiplied."),
    "halfway": ("Энэ нь завсрын үр дүн.", "That is a result from halfway."),
    "count": ("Нэг нь дутуу буюу илүү байна.", "One is missing or extra."),
    "reversed": ("Хамаарлыг эсрэгээр нь бичжээ.", "The relation is written the wrong way round."),
    "test": ("Хэд хэдэн тоо орлуулж шалгаарай.", "Test it with several numbers."),
    "part-missed": ("Нэг хэсгийг орхижээ.", "One part is left out."),
})


def n(v):
    return f"${rat(v)}$"


def star(t):
    """3a -> 3*a, for sympy."""
    return re.sub(r"(\d)([a-z])", r"\1*\2", t)


def m(t):
    return f"${t}$"


def pr(a, b):
    """An ordered pair."""
    return f"$({rat(a)},\\ {rat(b)})$"


def end(t, v, case):
    """$t$ with the ending of the whole number v."""
    return f"${t}$-{W(abs(v), case).rsplit('-', 1)[1]}"


DOT, STAR = "\\cdot", "\\star"


def LX(a, b, x="x"):
    return f"${lin(a, b, x)}$"


def lab(t):
    return t.replace("-", "−")


def rect(i, x0, y0, x1, y1):
    return {f"{i}a": (x0, y0), f"{i}b": (x1, y0), f"{i}c": (x1, y1), f"{i}d": (x0, y1)}


def sides(i, bottom=None, right=None, top=None, left=None, **kw):
    return [seg(f"{i}a", f"{i}b", bottom, **kw), seg(f"{i}b", f"{i}c", right, **kw), seg(f"{i}c", f"{i}d", top, **kw), seg(f"{i}d", f"{i}a", left, **kw)]


def ev(s):
    """The value of a line of numbers written in LaTeX, exactly."""
    return eval(re.sub(r"(\d+)", r"Q(\1)", s.replace("\\cdot", "*").replace("\\div", "/")))


# ---------------------------------------------------------------- A
pA = Part("A", 1, ("Гишүүд ба илэрхийллийн утга", "Terms and the value of an expression"),
          ("Сөрөг тоог хаалттай орлуулаарай. Гишүүний өмнөх тэмдэг гишүүнтэйгээ хамт явна.", "Substitute negative numbers in brackets. The sign in front of a term belongs to it."),
          ("Илэрхийллийн гишүүдийг таньж, өгсөн тоонд утгыг нь олох.", "Name the terms of an expression and find its value for a given number."),
          ("$-x^2$ гэдэг нь эхлээд квадратыг олоод, дараа нь тэмдгийг нь өөрчилнө гэсэн үг.", "$-x^2$ means square first and change the sign after that."))


@pA.kind("direct", 1, [(5, 3), (-4, 2), (-7, 5)])
def _(b, c):
    v = -c * c - b * c
    e = f"-x^2 {'+' if b > 0 else '-'} {abs(b)}x"
    return P(f"$x = -{c}$ үед ${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$ when $x = -{c}$.",
             n(v), [(n(c * c - b * c), "square", (f"$-x^2$ нь $-(-{c})^2 = -{c*c}$, эерэг тоо биш.", f"$-x^2$ is $-(-{c})^2 = -{c*c}$, not a positive number.")),
                    (n(-c * c + b * c), "sign", (f"Хоёр дахь гишүүнд $x$-ийн оронд $-{c}$ биш, ${c}$ орлуулжээ.", f"In the second term ${c}$ was put in place of $x$, not $-{c}$.")),
                    (n(-v), "sign", ("Хоёр гишүүний тэмдэг хоёулаа эсрэгээр гарчээ.", "Both terms came out with the opposite sign."))],
             (f"$-(-{c})^2 {'+' if b > 0 else '-'} {abs(b)} \\cdot (-{c}) = -{c*c} {sg(-b*c)} = {v}$.",) * 2,
             (f"Эхлээд $(-{c})^2$ хэд болохыг олоорой.", f"Find $(-{c})^2$ first."), [f"Eq(-(-{c})**2 + ({b})*(-{c}), {v})"])


@pA.kind("stripped-drill", 1, [("7 - x^2 - 4x", -4, 7, -1), ("5x^2 - x - 9", -1, -9, 5), ("\\frac{x}{2} - 6 + 3x^2", Q(1, 2), -6, 3)])
def _(e, p, q, s):
    return P(f"${e}$ илэрхийлэлд $x$-ийн коэффициентийг $p$, тогтмол гишүүнийг $q$ гэе. $(p,\\ q)$ хосыг бичээрэй.", f"In ${e}$ let $p$ be the coefficient of $x$ and $q$ the constant term. Write the pair $(p,\\ q)$.",
             pr(p, q), [(pr(q, p), "swapped", ("Хосын дараалал солигджээ. Эхэнд нь $x$-ийн коэффициентийг бичнэ.", "The pair is in the wrong order. The coefficient of $x$ comes first.")),
                        (pr(abs(p), abs(q)), "sign", ("Гишүүний өмнөх хасах тэмдэг түүнд харьяалагдана.", "A minus in front of a term belongs to that term.")),
                        (pr(s, q), "swapped", ("Эхний тоо нь $x^2$-ийн коэффициент байна.", "The first number is the coefficient of $x^2$."))],
             (f"$x$-тэй гишүүний коэффициент ${rat(p)}$, хувьсагчгүй гишүүн нь ${q}$.", f"The coefficient of the term with $x$ is ${rat(p)}$, and the term without a variable is ${q}$."),
             ("Илэрхийллийг гишүүдэд нь хуваагаад, тэмдэгтэй нь бичээрэй.", "Split the expression into terms, each with its sign."), [f"Eq(expand({S(s)}*x**2 + {S(p)}*x + ({q})).coeff(x, 1), {S(p)})"])


@pA.kind("figure", 1, [(-3, 2, -2), (4, -5, 3), (-2, -4, -4)])
def _(a, b, k):
    v = a * a + k * b
    e = f"a^2 {'+' if k > 0 else '-'} {abs(k)}b"
    return P(f"Тоон шулуунаас $a$, $b$ тоог уншаад ${e}$ илэрхийллийн утгыг олоорой.", f"Read the numbers $a$ and $b$ from the number line and find the value of ${e}$.",
             n(v), [(n(b * b + k * a), "swapped", ("$a$ ба $b$ хоёрыг сольж орлуулжээ.", "$a$ and $b$ were put in each other's place.")),
                    (n(-a * a + k * b), "square", (f"$a^2$ нь эерэг тоо, ${a*a}$.", f"$a^2$ is the positive number ${a*a}$.")),
                    (n(a * a - k * b), "sign", ("$b$-тэй гишүүний тэмдэг буруу гарчээ.", "The term with $b$ came out with the wrong sign."))],
             (f"$a = {a}$, $b = {b}$. ${a*a} {sg(k*b)} = {v}$.",) * 2,
             ("$a$ ба $b$ хоёулаа бүхэл тоон дээр байна.", "Both $a$ and $b$ stand on whole numbers of the line."), [f"Eq(({a})**2 + ({k})*({b}), {v})"], fig=nline(-5, 5, 1, [("a", a), ("b", b)]))


@pA.kind("explain", 2, [("\\frac{x}{x + 3}", "x/(x+3)", [-6, -3, 0, 3], -3, 0), ("\\frac{x - 4}{2x - 10}", "(x-4)/(2*x-10)", [-5, 0, 4, 5], 5, 4), ("\\frac{x - 2}{x^2 - 16}", "(x-2)/(x**2-16)", [2, -4, 8, 16], -4, 2)])
def _(e, py, xs, a, z):
    num, den = py.split("/", 1)
    o = [x for x in xs if x not in (a, z)]
    T = table(["$x$", *map(n, xs)], [[m(e), "", "", "", ""]])
    f = lambda x: Q(eval(den, {"x": x}))
    wh = lambda x: (f"$x = {x}$ үед хуваарь нь ${f(x)}$, тэг биш.", f"At $x = {x}$ the denominator is ${f(x)}$, not zero.")
    return P(f"Хүснэгтийг бөглөхөд нэг нүд хоосон үлдэнэ. Тэр нүдний $x$-ийг бичээрэй.{T}", f"When the table is filled in, one box has to stay empty. Write the $x$ of that box.{T}",
             n(a), [(n(z), "swapped", (f"$x = {z}$ үед хүртвэр тэг. Илэрхийллийн утга нь $0$, олдоно.", f"At $x = {z}$ the numerator is zero. The expression has the value $0$."))] + [(n(x), "test", wh(x)) for x in o],
             (f"$x = {a}$ үед хуваарь тэг болно. Тэгд хуваах боломжгүй.", f"At $x = {a}$ the denominator is zero, and division by zero is impossible."),
             ("Ямар үйлдлийг хийх боломжгүй вэ?", "What operation is impossible?"), [f"Eq({den.replace('x', f'({a})')}, 0)", *[f"Ne({den.replace('x', f'({x})')}, 0)" for x in xs if x != a]])


@pA.kind("reverse", 2, [("10 - x^2", lambda x: 10 - x * x, -4, 3), ("x^2 - 5", lambda x: x * x - 5, -3, 4), ("8 - (x - 1)^2", lambda x: 8 - (x - 1) ** 2, -3, 4)])
def _(e, f, lo, hi):
    V = {x: f(x) for x in range(lo, hi + 1)}
    a, b = min(V.values()), max(V.values())
    xa, xb = [x for x in V if V[x] == a][0], [x for x in V if V[x] == b][0]
    py = e.replace("^", "**")
    return P(f"$x$ нь ${lo} \\le x \\le {hi}$ байх бүхэл тоо. ${e}$ илэрхийллийн хамгийн бага утга $p$, хамгийн их утга $q$ бол $(p,\\ q)$ хосыг олоорой.",
             f"$x$ is an integer with ${lo} \\le x \\le {hi}$. The least value of ${e}$ is $p$ and the greatest is $q$. Find the pair $(p,\\ q)$.",
             pr(a, b), [(pr(*sorted([V[lo], V[hi]])), "test", (f"Зөвхөн $x = {lo}$ ба {end(f'x = {hi}', hi, 'acc')} шалгажээ. Дунд нь өөр утга гарна.", f"Only $x = {lo}$ and $x = {hi}$ were tested. There is another value in between.")),
                        (pr(xa, xb), "swapped", ("Эдгээр нь $x$-ийн утга. Илэрхийллийн утгыг бичнэ.", "Those are values of $x$. Write the values of the expression.")),
                        (pr(b, a), "swapped", ("Хосын эхэнд хамгийн бага утгыг бичнэ.", "The least value comes first in the pair."))],
             (f"Хамгийн бага утга $x = {xa}$ үед ${a}$, хамгийн их утга $x = {xb}$ үед ${b}$.", f"The least value is ${a}$, at $x = {xa}$. The greatest is ${b}$, at $x = {xb}$."),
             ("Квадрат нь хэзээ ч сөрөг гарахгүй. Хэзээ тэг болох вэ?", "A square is never negative. When is it zero?"), [f"Eq(Min(*[{', '.join('(' + py.replace('x', f'({x})') + ')' for x in V)}]), {a})", f"Eq(Max(*[{', '.join('(' + py.replace('x', f'({x})') + ')' for x in V)}]), {b})"])


@pA.kind("compare", 3, [("5(x - 4)", "-2(x - 4)", lambda x: 5 * (x - 4), lambda x: -2 * (x - 4), 4), ("(x + 3)^2", "-(x + 3)^2", lambda x: (x + 3) ** 2, lambda x: -(x + 3) ** 2, -3), ("7(x - 6)^2", "3(x - 6)^2", lambda x: 7 * (x - 6) ** 2, lambda x: 3 * (x - 6) ** 2, 6)])
def _(e, g, f1, f2, r):
    wh = lambda x: (f"$x = {x}$ үед утга нь ${f1(x)}$ ба ${f2(x)}$, тэнцүү биш.", f"At $x = {x}$ the values are ${f1(x)}$ and ${f2(x)}$, which are not equal.")
    return P(f"${e}$ ба ${g}$ илэрхийллийн утга зөвхөн нэг $x$-д тэнцүү. Тэр $x$-ийг олоорой.", f"${e}$ and ${g}$ have equal values for only one $x$. Find that $x$.",
             f"$x = {r}$", [(f"$x = {t}$", "test", wh(t)) for t in (0, -r, 1)],
             (f"Нэг тоог хоёр өөр тоогоор үржүүлэхэд ижил гарах нь зөвхөн тэр тоо $0$ үед. Хаалт $x = {r}$ үед тэг болно.", f"Multiplying one number by two different numbers gives equal results only if it is $0$. The bracket is zero at $x = {r}$."),
             ("Ямар тоог хоёр өөр тоогоор үржүүлэхэд ижил гардаг вэ?", "What number gives the same result when multiplied by two different numbers?"),
             [f"Eq({f1(r)}, {f2(r)})", f"Ne({f1(r+1)}, {f2(r+1)})", f"Ne({f1(r-1)}, {f2(r-1)})"])


# ---------------------------------------------------------------- B
pB = Part("B", 1, ("Үйлдлийн дараалал", "The order of operations"),
          ("Хаалт, зэрэг, үржүүлэх ба хуваах, нэмэх ба хасах. Нэг зэрэглэлийн үйлдлийг зүүнээс баруун тийш.", "Brackets, powers, multiply and divide, add and subtract. Equal ranks go from left to right."),
          ("Олон үйлдэлтэй илэрхийллийг зөв дарааллаар бодох, хаалтын үүргийг ойлгох.", "Work out a long expression in the right order and see what brackets do."),
          ("Зураас нь хуваах тэмдэг бөгөөд хүртвэр, хуваарийг тус бүрд нь хаалтад авсантай адил.", "A fraction bar divides, and it acts as brackets round the top and round the bottom."))


@pB.kind("direct", 1, [(48, 6, 2, 3), (60, 5, 3, 4), (72, 9, 4, 6)])
def _(a, b, c, d):
    u = a // b * c
    v = u - d * d
    return P(f"${a} \\div {b} \\cdot {c} - (-{d})^2$ илэрхийллийн утгыг олоорой.", f"Find the value of ${a} \\div {b} \\cdot {c} - (-{d})^2$.",
             n(v), [(n(Q(a, b * c) - d * d), "left-right", (f"{end(f'{b} {DOT} {c}', c, 'acc')} түрүүлж бодсон байна. Хуваах нь зүүн талд байгаа тул эхэлнэ.", f"${b} \\cdot {c}$ was done first. The division stands to the left, so it goes first.")),
                    (n(u + d * d), "sign", (f"{end(f'(-{d})^2 = {d*d}', d * d, 'acc')} хасах ёстой, нэмжээ.", f"$(-{d})^2 = {d*d}$ has to be subtracted, not added.")),
                    (n(u + 2 * d), "square", (f"$(-{d})^2$ нь $-{d} \\cdot 2$ биш.", f"$(-{d})^2$ is not $-{d} \\cdot 2$."))],
             (f"${a//b} \\cdot {c} - {d*d} = {u} - {d*d} = {v}$.",) * 2,
             ("Зэргийг эхэлж олоод, хуваах, үржүүлэхийг зүүнээс баруун тийш хийгээрэй.", "Find the power first, then divide and multiply from left to right."), [f"Eq({a}/{b}*{c} - (-{d})**2, {v})"])


@pB.kind("stripped-drill", 1, [("20 - 8", "2 + 4", "20", "- 8", "2", "+ 4"), ("30 + 6", "9 - 5", "30", "+ 6", "9", "- 5"), ("7 - 16", "4 - 1", "7", "- 16", "4", "- 1")])
def _(t, b, t1, t2, b1, b2):
    return P(f"$\\frac{{{t}}}{{{b}}}$ илэрхийллийг бутархайн зураасгүйгээр, $\\div$ тэмдэг ба хаалт ашиглан нэг мөрөнд бичээрэй. Утгыг нь олохгүй.", f"Write $\\frac{{{t}}}{{{b}}}$ on one line without a fraction bar, using $\\div$ and brackets. Do not work it out.",
             m(f"({t}) \\div ({b})"), [(m(f"{t} \\div {b}"), "order", (f"Хаалтгүй бол эхлээд ${t2[2:]} \\div {b1}$ хийгдэнэ.", f"Without brackets ${t2[2:]} \\div {b1}$ is done first.")),
                                        (m(f"({t}) \\div {b}"), "order", (f"Зөвхөн ${b1}$-д хуваагдана. Хуваарь бүхэлдээ хаалтад орно.", f"This divides by ${b1}$ alone. The whole denominator goes in brackets.")),
                                        (m(f"{t} \\div ({b})"), "order", (f"Зөвхөн ${t2[2:]}$ хуваагдана. Хүртвэр бүхэлдээ хаалтад орно.", f"Only ${t2[2:]}$ is divided. The whole numerator goes in brackets."))],
             (f"Зураас хүртвэрийг бүхэлд нь хуваарьт бүхэлд нь хуваана: $({t}) \\div ({b})$.", f"The bar divides the whole top by the whole bottom: $({t}) \\div ({b})$."),
             ("Зураасны дээд ба доод хэсгийг тус тусад нь эхэлж боддог.", "The top and the bottom are each worked out first."), [f"Eq(({t})/({b}), {S(Q(eval(t), eval(b)))})", f"Ne({t}/{b}, ({t})/({b}))"])


@pB.kind("compare", 2, [(96, 4, 2), (90, 5, 3), (800, 5, 4)])
def _(a, b, c):
    u, v = a // b * c, a // (b * c)
    assert a % (b * c) == 0
    return P(f"${a} \\div {b} \\cdot {c}$ илэрхийллийн утга ${a} \\div ({b} \\cdot {c})$ илэрхийллийн утгаас хэд дахин их вэ?", f"The value of ${a} \\div {b} \\cdot {c}$ is how many times the value of ${a} \\div ({b} \\cdot {c})$?",
             n(c * c), [(n(1), "left-right", ("Хоёр утга тэнцүү биш. Нэгд нь үржүүлж, нөгөөд нь хуваана.", "The two values are not equal. One multiplies where the other divides.")),
                        (n(c), "halfway", (f"Нэгд нь {W(c, 'ins')} үржүүлсэн, нөгөөд нь {W(c, 'dat')} хуваасан. Хоёр өөрчлөлтийг хамт тооцно.", f"One is multiplied by ${c}$ and the other is divided by ${c}$. Count both changes.")),
                        (n(u - v), "swapped", ("Энэ нь хоёр утгын ялгавар. Хэд дахин гэвэл хуваана.", "That is the difference of the values. “How many times” asks for a quotient."))],
             (f"${a} \\div {b} \\cdot {c} = {u}$, ${a} \\div ({b} \\cdot {c}) = {v}$. ${u} \\div {v} = {c*c}$.",) * 2,
             ("Хоёр утгыг тус тусад нь олоод хуваагаарай.", "Find both values, then divide."), [f"Eq(({a}/{b}*{c})/({a}/({b}*{c})), {c*c})"])


OPN = {"+": ("нийлбэр", "sum"), "-": ("ялгавар", "difference"), "*": ("үржвэр", "product"), "/": ("ногдвор", "quotient")}


@pB.kind("figure", 2, [("-", ("*", 4, 6), ("+", 5, 9)), ("*", ("-", 3, 8), ("+", -2, 6)), ("/", ("+", 15, 21), ("-", 7, 3))])
def _(o, l, r):
    ap = lambda op, x, y: {"+": x + y, "-": x - y, "*": x * y, "/": Q(x) / y}[op]
    L_, R_ = ap(*l), ap(*r)
    v = ap(o, L_, R_)
    par_ = lambda x: f"({x})" if x < 0 else str(x)
    flat = Q(eval(f"Q({l[1]}){l[0]}Q({l[2]}){o}Q({r[1]}){r[0]}Q({r[2]})"))
    T = {"*": "\\cdot", "/": "\\div", "+": "+", "-": "-"}
    ln = f"({l[1]} {T[l[0]]} {l[2]}) {T[o]} ({r[1]} {T[r[0]]} {r[2]})"
    fig = tuple(_named([("t", 0, 6, OPN[o][k]), ("l", -4, 3, OPN[l[0]][k]), ("r", 4, 3, OPN[r[0]][k]), ("a", -6, 0, lab(str(l[1]))), ("b", -2, 0, lab(str(l[2]))), ("c", 2, 0, lab(str(r[1]))), ("d", 6, 0, lab(str(r[2])))],
                       [seg("t", "l"), seg("t", "r"), seg("l", "a"), seg("l", "b"), seg("r", "c"), seg("r", "d")], [], 190) for k in (0, 1))
    return P("Схемийг доороос дээш бодно. Цэг бүрд доорх хоёр тоогоор, зүүн талынхаас нь эхлэн, нэрлэсэн үйлдлийг хийнэ. Хамгийн дээд цэгт ямар тоо гарах вэ?",
             "Work the diagram from the bottom up. At each point take the two numbers below it, the left one first, and find the result named there. What number comes out at the top?",
             n(v), [(n(flat), "order", ("Тоонуудыг хаалтгүй нэг мөрөнд бичиж бодсон байна. Доод үйлдлүүд эхэлж хийгдэнэ.", "The numbers were written in one line without brackets. The lower operations come first.")),
                    (n(L_), "halfway", ("Энэ нь зөвхөн зүүн салааны үр дүн.", "That is the result of the left branch only.")), (n(R_), "halfway", ("Энэ нь зөвхөн баруун салааны үр дүн.", "That is the result of the right branch only."))],
             (f"${ln} = {par_(L_)} {T[o]} {par_(R_)} = {v}$.",) * 2,
             ("Доод хоёр үйлдлийг эхэлж хийгээрэй.", "Do the two lower operations first."), [f"Eq(({l[1]}{l[0]}({l[2]})){o}(({r[1]}){r[0]}({r[2]})), {v})"], fig=fig)


@pB.kind("multi-step", 2, [(5, 2, 3, 1, 4), (-4, 3, 5, 2, 5), (12, 5, 6, -1, 2)])
def _(a, b, c, d, e):
    i = c - (d - e) ** 2
    v = a - b * i
    s = (d - e) ** 2
    return P(f"${a} - {b}\\left({c} - ({d} - {e})^2\\right)$ илэрхийллийн утгыг олоорой.", f"Find the value of ${a} - {b}\\left({c} - ({d} - {e})^2\\right)$.",
             n(v), [(n(a + b * i), "sign", (f"$-{b} \\cdot ({i})$ үржвэр эерэг гарна.", f"The product $-{b} \\cdot ({i})$ is positive.")),
                    (n((a - b) * i), "order", (f"{end(f'{a} - {b}', b, 'acc')} эхэлж бодсон байна. Үржүүлэх нь хасахаас өмнө.", f"${a} - {b}$ was done first. Multiplying comes before subtracting.")),
                    (n(a - b * (c + s)), "square", (f"$({d} - {e})^2$ нь эерэг тоо, ${s}$.", f"$({d} - {e})^2$ is the positive number ${s}$."))],
             (f"$({d} - {e})^2 = {s}$, ${c} - {s} = {i}$, ${a} - {b} \\cdot ({i}) = {v}$.",) * 2,
             ("Хамгийн дотор талын хаалтнаас эхлээрэй.", "Start from the innermost bracket."), [f"Eq({a} - {b}*({c} - ({d} - {e})**2), {v})"])


def one_pair(ns, ops):
    """Every value that one pair of brackets can give, and the line that gives it."""
    out = {}
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            if (i, j) == (0, len(ns) - 1):
                continue
            t = []
            for k, x in enumerate(ns):
                t.append(("(" if k == i else "") + str(x) + (")" if k == j else ""))
                if k < len(ops):
                    t.append({"*": "\\cdot"}.get(ops[k], ops[k]))
            s = " ".join(t)
            out.setdefault(ev(s), s)
    return out


@pB.kind("open", 3, [([2, 3, 4, 1], "+*-", 1, 15), ([20, 6, 3, 2], "-*+", 0, None), ([5, 4, 3, 2], "*-*", 1, None)])
def _(ns, ops, big_, two):
    V = one_pair(ns, ops)
    v = max(V) if big_ else min(V)
    line = " ".join(str(x) + (" " + {"*": "\\cdot"}.get(o, o) if o else "") for x, o in zip(ns, [*ops, ""]))
    w = ("их", "greatest") if big_ else ("бага", "least")
    rest = [x for x in V if x != v]
    wr = ([(n(two), "count", ("Хоёр хос хаалт тавьсан байна. Нэг л хосыг тавина.", "Two pairs of brackets were used. Only one pair is allowed."))] if two else []) + [
        (n(x), "test", (f"${V[x]}$ бичвэл энэ утга гарна. Өөр байрлал үүнээс {w[0]} утга өгнө.", f"${V[x]}$ gives this value. Another position gives a {'greater' if big_ else 'smaller'} one.")) for x in rest]
    return P(f"${line}$ илэрхийлэлд нэг хос хаалт тавина. Гарч болох хамгийн {w[0]} утга хэд вэ?", f"One pair of brackets is put into ${line}$. What is the {w[1]} value that can come out?",
             n(v), wr, (f"${V[v]} = {v}$. Бусад байрлал үүнээс {w[0]} утга өгөхгүй.", f"${V[v]} = {v}$. No other position gives a {'greater' if big_ else 'smaller'} value."),
             ("Хаалт тавьж түрүүлж хийлгэж болох үйлдэл бүрийг туршаарай.", "Try every operation that the brackets could bring forward."), [f"Eq({V[v].replace(chr(92)+'cdot', '*')}, {v})"] + [f"{x} {'<' if big_ else '>'} {v}" for x in rest])


def fills(ns, ops):
    out = []
    for p in permutations(ops):
        s = " ".join(str(x) + (" " + o if o else "") for x, o in zip(ns, [*p, ""]))
        out.append((ev(s), s))
    return out


@pB.kind("reverse", 3, [([12, 3, 5, 4], ("+", "-", "\\cdot"), 1), ([18, 6, 2, 7], ("+", "-", "\\div"), 22), ([4, 9, 3, 5], ("+", "\\cdot", "\\div"), 17)])
def _(ns, ops, t):
    fs = fills(ns, ops)
    hit = [s for v, s in fs if v == t]
    assert len(hit) == 1, (fs, t)
    bad = [(v, s) for v, s in fs if v != t]
    box = "\\ \\square\\ ".join(map(str, ns))
    lst = ", ".join(m(o) for o in ops)
    return P(f"${box} = {t}$ үнэн байхаар нүднүүдэд {lst} тэмдэг тус бүрийг нэг удаа тавиарай. Зүүн талыг бүтнээр нь бичээрэй.", f"Put {lst} into the boxes, each once, so that ${box} = {t}$ is true. Write the whole left side.",
             m(hit[0]), [(m(s), "order", (f"Энэ илэрхийллийн утга ${rat(v)}$.", f"The value of this is ${rat(v)}$.")) for v, s in bad[:3]],
             (f"${hit[0]} = {t}$. Бусад байрлуулалт өөр утга өгнө.", f"${hit[0]} = {t}$. Every other arrangement gives another value."),
             ("Үржүүлэх, хуваах тэмдгийг хаана тавихаас эхэлж туршаарай.", "Begin with where the multiplication or division sign goes."), [f"Eq({hit[0].replace(chr(92)+'cdot', '*').replace(chr(92)+'div', '/')}, {t})"])


# ---------------------------------------------------------------- C
pC = Part("C", 2, ("Зэрэг", "Powers"),
          ("Суурь ижил үед л илтгэгчтэй ажиллана.", "Work with the exponents only when the bases are the same."),
          ("Зэргийн үржвэр, ногдвор, зэргийн зэргийг хэрэглэх, тэг илтгэгч ба сөрөг суурийг ялгах.", "Use products, quotients and powers of powers, and handle zero exponents and negative bases."),
          ("$a^m \\cdot a^n = a^{m+n}$, $\\frac{a^m}{a^n} = a^{m-n}$, $(a^m)^n = a^{mn}$, $a \\ne 0$ үед $a^0 = 1$.", "$a^m \\cdot a^n = a^{m+n}$, $\\frac{a^m}{a^n} = a^{m-n}$, $(a^m)^n = a^{mn}$, and $a^0 = 1$ when $a \\ne 0$."))


@pC.kind("direct", 1, [(6, 5, 2, 3, 2), (2, 9, 4, 2, 5), (10, 3, 7, 4, 2)])
def _(b, p, q, r, s):
    e = p + q - r * s
    assert e > 0 and p + q - r - s > 0
    return P(f"$\\frac{{{b}^{p} \\cdot {b}^{q}}}{{({b}^{r})^{s}}}$ илэрхийллийн утгыг олоорой.", f"Find the value of $\\frac{{{b}^{p} \\cdot {b}^{q}}}{{({b}^{r})^{s}}}$.",
             n(b ** e), [(m(big(b ** (p + q - r - s))), "exp-add", (f"$({b}^{r})^{s} = {b}^{{{r*s}}}$, илтгэгчийг үржүүлнэ.", f"$({b}^{r})^{s} = {b}^{{{r*s}}}$: the exponents are multiplied.")),
                         (n(e), "halfway", (f"Энэ нь зөвхөн илтгэгч. {W(b, 'gen')} зэргийг олно.", f"That is only the exponent. Find the power of ${b}$.")),
                         (m(f"{b}^{{{p*q-r*s}}}"), "exp-mult", (f"${b}^{p} \\cdot {b}^{q}$ үржвэрт илтгэгчийг нэмнэ, үржүүлэхгүй.", f"In ${b}^{p} \\cdot {b}^{q}$ the exponents are added, not multiplied."))],
             (f"$\\frac{{{b}^{{{p+q}}}}}{{{b}^{{{r*s}}}}} = {b}^{{{e}}} = {b**e}$.",) * 2,
             ("Хүртвэр, хуваарийг тус бүрд нь нэг зэрэг болгоорой.", "Turn the top and the bottom into one power each."), [f"Eq({b}**{p}*{b}**{q}/({b}**{r})**{s}, {b**e})"])


@pC.kind("reverse", 1, [(2, 20, 2, ("тал", "half")), (3, 15, 3, ("гуравны нэг", "one third")), (2, 32, 4, ("дөрөвний нэг", "one quarter"))])
def _(b, e, d, w):
    k = 1 if b == d else 2
    pw = lambda x: m(f"{b}^{{{x}}}")
    bd = m(f"1^{{{e}}}") if b == d else m(f"\\left(\\frac{{1}}{{2}}\\right)^{{{e}}}")
    return P(f"${b}^{{{e}}}$ тооны {w[0]} хэд вэ? {W(b, 'gen')} зэрэг хэлбэрээр бичээрэй.", f"What is {w[1]} of ${b}^{{{e}}}$? Write it as a power of ${b}$.",
             pw(e - k), [(pw(e // d), "exp-mult", (f"Илтгэгчийг биш, тоог өөрийг нь {W(d, 'dat')} хуваана.", f"Divide the number itself by ${d}$, not its exponent.")),
                         (bd, "exp-mult", (f"Суурийг {W(d, 'dat')} хуваажээ. Суурь хэвээр үлдэнэ.", f"The base was divided by ${d}$. The base stays the same.")),
                         (pw(e - d), "count", (f"${d} = {b}^{{{k}}}$ тул илтгэгчээс {W(k, 'acc')} хасна, {W(d, 'acc')} биш.", f"${d} = {b}^{{{k}}}$, so subtract ${k}$ from the exponent, not ${d}$."))],
             (f"$\\frac{{{b}^{{{e}}}}}{{{d}}} = \\frac{{{b}^{{{e}}}}}{{{b}^{{{k}}}}} = {b}^{{{e-k}}}$.",) * 2,
             (f"{W(d, 'acc')} бас {W(b, 'gen')} зэрэг хэлбэрээр бичээрэй.", f"Write ${d}$ as a power of ${b}$ too."), [f"Eq({b}**{e}/{d}, {b}**{e-k})"])


@pC.kind("direct", 2, [("3x^0 + 5^0", 4, "3*1+1", [(0, ("Тэг илтгэгчтэй зэрэг $1$, $0$ биш.", "A power with exponent zero is $1$, not $0$.")), (2, ("$3x^0$ илэрхийлэлд зөвхөн $x$ нь тэг зэрэгтэй. $3$ үржүүлэгч хэвээр.", "In $3x^0$ only the $x$ has the exponent zero. The factor $3$ stays.")), (8, ("$5^0$ нь $5$ биш, $1$.", "$5^0$ is $1$, not $5$."))]),
                       ("-4^0 + (-4)^0 + 6x^0", 6, "-1+1+6*1", [(0, ("Тэг илтгэгчтэй зэрэг $1$, $0$ биш.", "A power with exponent zero is $1$, not $0$.")), (8, ("$-4^0$ илэрхийлэлд хасах тэмдэг зэргийн гадна байгаа тул $-1$ гарна.", "In $-4^0$ the minus stands outside the power, so it gives $-1$.")), (1, ("$6x^0$ илэрхийлэлд зөвхөн $x$ нь тэг зэрэгтэй. $6$ үржүүлэгч хэвээр.", "In $6x^0$ only the $x$ has the exponent zero. The factor $6$ stays."))]),
                       ("(5x)^0 - 5x^0 + 2^3", 4, "1-5*1+2**3", [(8, ("$(5x)^0 = 1$, харин $5x^0 = 5$. Хоёр нь ижил биш.", "$(5x)^0 = 1$ but $5x^0 = 5$. They are not the same.")), (2, ("$2^3$ нь $2 \\cdot 3$ биш.", "$2^3$ is not $2 \\cdot 3$.")), (3, ("$(5x)^0$ нь $1$, $0$ биш.", "$(5x)^0$ is $1$, not $0$."))])])
def _(e, v, py, wr):
    return P(f"$x \\ne 0$ бол ${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$, where $x \\ne 0$.",
             n(v), [(n(a), "exp-add", w) for a, w in wr], (f"${py.replace('*1', ' * 1').replace('2**3', '8').replace('*', chr(92)+'cdot').replace('+', ' + ').replace('1-5', '1 - 5').replace('-1 +', '-1 +')} = {v}$.",) * 2,
             ("Тэг илтгэгч яг юунд хамаарч байгааг ажиглаарай.", "Look at exactly what the exponent zero belongs to."), [f"Eq({py}, {v})"])


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


@pC.kind("figure", 2, [(2, 7, 3), (3, 5, 2), (2, 9, 4)])
def _(b, s, w):
    L_, w_ = b ** (s - w), b ** w
    v = 2 * (L_ + w_)
    r = L_ / w_
    return P(f"Тэгш өнцөгтийн талбай ${b}^{s}$ см², нэг талын уртыг зураг дээр см-ээр өгчээ. Периметрийг олж, энгийн тоогоор бичээрэй.", f"The area of the rectangle is ${b}^{s}$ cm² and one side is marked in cm. Find the perimeter as an ordinary number.",
             (f"${v}$ см", f"${v}$ cm"), [((f"${L_}$ см", f"${L_}$ cm"), "halfway", ("Энэ нь нөгөө талын урт.", "That is the length of the other side.")), ((f"${L_+w_}$ см", f"${L_+w_}$ cm"), "part-missed", ("Энэ нь периметрийн тал. Дөрвөн талыг бүгдийг нь нэмнэ.", "That is half of the perimeter. Add all four sides.")),
                                         ((f"${big(2*(b**(s+w)+w_))}$ см", f"${big(2*(b**(s+w)+w_))}$ cm"), "exp-mult", ("Нөгөө талыг олохдоо талбайг хуваах ёстой, үржүүлжээ.", "To find the other side divide the area. It was multiplied."))],
             (f"Нөгөө тал ${b}^{s} \\div {b}^{w} = {b}^{s-w} = {L_}$ см. $2 \\cdot ({L_} + {w_}) = {v}$ см.", f"The other side is ${b}^{s} \\div {b}^{w} = {b}^{s-w} = {L_}$ cm. $2 \\cdot ({L_} + {w_}) = {v}$ cm."),
             ("Талбайг мэдэгдэж буй талд хуваахад илтгэгчид хасагдана.", "Dividing the area by the known side subtracts the exponents."), [f"Eq(2*({b}**{s}/{b}**{w} + {b}**{w}), {v})"],
             fig=geo_fig(rect("r", 0, 0, 3 * r, 3), sides("r", left=f"{b}{str(w).translate(SUP)}"), height=150))


@pC.kind("figure", 2, [(2, [[4, 9, 2], [3, 5, 7], [8, 1, 6]], [(0, 0), (0, 1), (0, 2), (2, 2), (1, 0)], (1, 2), (2, 6)), (3, [[9, 4, 5], [2, 6, 10], [7, 8, 3]], [(0, 0), (1, 0), (2, 0), (0, 2), (2, 1)], (1, 1), (7, 5)),
                       (5, [[12, 2, 16], [14, 10, 6], [4, 18, 8]], [(2, 0), (2, 1), (2, 2), (1, 0), (0, 2)], (0, 0), (14, 4))])
def _(b, g, show, x, pq):
    s = sum(g[0])
    assert all(sum(l) == s for l in [*g, *zip(*g), [g[i][i] for i in range(3)], [g[i][2 - i] for i in range(3)]])
    v, (p, q) = g[x[0]][x[1]], pq
    assert v + p + q == s
    full = g[0] if (0, 1) in show else [r[0] for r in g] if (1, 0) in show and (2, 1) in show and x == (1, 1) else g[2]
    cell = lambda i, j: "$x$" if (i, j) == x else f"${b}^{{{g[i][j]}}}$" if (i, j) in show else "$\\square$"
    T = table([cell(0, j) for j in range(3)], [[cell(i, j) for j in range(3)] for i in (1, 2)])
    pw = lambda e: m(f"{b}^{{{e}}}")
    pd = " \\cdot ".join(f"{b}^{{{e}}}" for e in full)
    return P(f"Мөр, багана, диагональ бүр дэх гурван тооны үржвэр тэнцүү.{T}$x$-ийг {W(b, 'gen')} зэрэг хэлбэрээр бичээрэй.", f"The product of the three numbers is the same in every row, column and diagonal.{T}Write $x$ as a power of ${b}$.",
             pw(v), [(pw(s), "halfway", ("Энэ нь мөр бүрийн үржвэр, $x$ биш.", "That is the product in every line, not $x$.")), (pw(p + q), "halfway", ("Энэ нь $x$-тэй нэг мөр, багана эсвэл диагональд байгаа хоёр тооны үржвэр.", "That is the product of the two numbers in line with $x$.")), (pw(s - q), "part-missed", (f"${b}^{{{p}}}$ үржүүлэгчид бас хуваана.", f"Divide by the factor ${b}^{{{p}}}$ as well."))],
             (f"${pd} = {b}^{{{s}}}$. $x \\cdot {b}^{{{p}}} \\cdot {b}^{{{q}}} = {b}^{{{s}}}$ тул $x = {b}^{{{v}}}$.", f"${pd} = {b}^{{{s}}}$. As $x \\cdot {b}^{{{p}}} \\cdot {b}^{{{q}}} = {b}^{{{s}}}$, $x = {b}^{{{v}}}$."),
             ("Гурван тоо нь бүгд өгөгдсөн мөр, багана эсвэл диагоналиас үржвэрийг олоорой.", "Find the product from a line in which all three numbers are given."), [f"Eq({b}**{v}*{b}**{p}*{b}**{q}, {'*'.join(f'{b}**{e}' for e in full)})"])


@pC.kind("explain", 3, [(1, 50), (1, 75), (10, 40)])
def _(p, q):
    c = q - p + 1
    v = sum((-1) ** k for k in range(p, q + 1))
    e = f"(-1)^{{{p}}} + (-1)^{{{p+1}}} + (-1)^{{{p+2}}} + \\ldots + (-1)^{{{q}}}"
    pair = ("Хөрш хоёр гишүүний нийлбэр $0$. Хосгүй үлдэх гишүүн байгаа эсэхийг дахин шалгаарай.", "Two neighbouring terms add up to $0$. Check again whether a term is left without a partner.")
    end_ = (("бүгд хос болно", "all of them pair off") if v == 0 else (f"нэг гишүүн үлдэнэ, тэр нь ${v}$", f"one term is left over, and it is ${v}$"))
    return P(f"${e}$ нийлбэрийг олоорой.", f"Find the sum ${e}$.",
             n(v), [(n(c), "sign", ("Бүх гишүүнийг $1$ гэж авчээ. Сондгой илтгэгчтэй нь $-1$.", "Every term was taken as $1$. Those with an odd exponent are $-1$.")), (n(-c), "sign", ("Бүх гишүүнийг $-1$ гэж авчээ. Тэгш илтгэгчтэй нь $1$.", "Every term was taken as $-1$. Those with an even exponent are $1$."))] + [(n(t), "count", pair) for t in (0, 1, -1) if t != v],
             (f"Гишүүд ээлжлэн ${(-1)**p}$ ба ${-(-1)**p}$. Нийт ${c}$ гишүүнийг хосолбол {end_[0]}. Нийлбэр нь ${v}$.", f"The terms are ${(-1)**p}$ and ${-(-1)**p}$ in turn. There are ${c}$ terms: {end_[1]}. The sum is ${v}$."),
             ("Эхний хэдэн гишүүний утгыг бичээд хослоорой.", "Write the values of the first few terms and pair them."), [f"Eq(Sum((-1)**k, (k, {p}, {q})).doit(), {v})"])


CL = [[("2^3 \\cdot 2^5 = 2^8", None), ("2^3 \\cdot 3^2 = 6^5", ("Суурь нь ч, илтгэгч нь ч өөр тул нэг зэрэг болгож нэгтгэхгүй.", "Both the bases and the exponents differ, so the powers cannot be joined.")), ("\\frac{5^6}{5^2} = 5^3", ("Хуваахад илтгэгчийг хасна: $5^4$.", "Dividing subtracts the exponents: $5^4$.")), ("(4^2)^3 = 4^6", None)],
      [("7^2 + 7^3 = 7^5", ("Нийлбэрт илтгэгчийг нэмэхгүй: $49 + 343 = 392$.", "The exponents are not added in a sum: $49 + 343 = 392$.")), ("(-2)^4 = 2^4", None), ("3^4 \\cdot 2^4 = 6^4", None), ("(5^3)^2 = 5^5", ("Зэргийн зэрэгт илтгэгчийг үржүүлнэ: $5^6$.", "A power of a power multiplies the exponents: $5^6$."))],
      [("\\frac{10^8}{10^4} = 10^2", ("Хуваахад илтгэгчийг хасна: $10^4$.", "Dividing subtracts the exponents: $10^4$.")), ("4^3 = 2^6", None), ("(-3)^3 = 3^3", ("Гурван сөрөг тооны үржвэр сөрөг: $-27$.", "A product of three negative numbers is negative: $-27$.")), ("9 \\cdot 3^4 = 3^6", None)]]

CL_WHY = [("", ""),
          (" $C$ үнэн, учир нь илтгэгч ижил үед сууриудыг үржүүлж болно: $(3 \\cdot 2)^4 = 6^4$.", " $C$ is true, because with equal exponents the bases can be multiplied: $(3 \\cdot 2)^4 = 6^4$."),
          (" $4 = 2^2$ тул $4^3 = 2^6$, $9 = 3^2$ тул $9 \\cdot 3^4 = 3^6$.", " As $4 = 2^2$, $4^3 = 2^6$. As $9 = 3^2$, $9 \\cdot 3^4 = 3^6$.")]


@pC.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    c = CL[i]
    L4 = "ABCD"
    T = [L4[k] for k in range(4) if c[k][1] is None]
    N = [k for k in range(4) if c[k][1]]
    ls = lambda s: "$" + ",\\ ".join(sorted(s)) + "$"
    py = lambda s: re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s).replace("\\cdot", "*").replace("^", "**").split(" = ")
    tm, te = (table(["Үсэг", "Бичсэн нь"], [[m(L4[k]), m(c[k][0])] for k in range(4)]), table(["Letter", "What is written"], [[m(L4[k]), m(c[k][0])] for k in range(4)]))
    return P(f"Дөрвөн тэнцэтгэлээс хоёр нь үнэн. Тэдгээрийн үсгийг бичээрэй.{tm}", f"Two of the four equalities are true. Write their letters.{te}",
             ls(T), [(ls([T[0], L4[k]]), "exp-mult", (f"${L4[k]}$ худал. {c[k][1][0]}", f"${L4[k]}$ is false. {c[k][1][1]}")) for k in N] + [(ls([L4[k] for k in N]), "reversed", ("Эдгээр нь худал хоёр тэнцэтгэл.", "Those are the two false ones."))],
             (f"${T[0]}$ ба ${T[1]}$ үнэн. ${L4[N[0]]}$ худал, учир нь {c[N[0]][1][0][0].lower() + c[N[0]][1][0][1:]} ${L4[N[1]]}$ худал, учир нь {c[N[1]][1][0][0].lower() + c[N[1]][1][0][1:]}{CL_WHY[i][0]}", f"${T[0]}$ and ${T[1]}$ are true. ${L4[N[0]]}$ is false, because {c[N[0]][1][1][0].lower() + c[N[0]][1][1][1:]} ${L4[N[1]]}$ is false, because {c[N[1]][1][1][0].lower() + c[N[1]][1][1][1:]}{CL_WHY[i][1]}"),
             ("Суурь ижил үү, илтгэгч ижил үү, ямар үйлдэл байна вэ гэдгийг эхэлж хараарай.", "First look whether the bases are the same, whether the exponents are the same, and what the operation is."), [f"{'Eq' if c[k][1] is None else 'Ne'}({py(c[k][0])[0]}, {py(c[k][0])[1]})" for k in range(4)])


# ---------------------------------------------------------------- D
pD = Part("D", 1, ("Дасгал: тэмдэг ба төсөөтэй гишүүд", "Drill: signs and like terms"),
          ("Зөвхөн асуусан нэг алхмыг хийнэ.", "Do only the one step that is asked for."),
          ("Хаалтны өмнөх хасах тэмдгийг зөв ашиглах, төсөөтэй гишүүдийг таних.", "Handle a minus in front of a bracket and recognise like terms."),
          ("Төсөөтэй гишүүдийн үсэг ба үсгийн зэрэг нь ижил, коэффициент нь өөр байж болно.", "Like terms have the same letters with the same powers. Their coefficients may differ."))


@pD.kind("stripped-drill", 1, [("3a - (2b - 5c + 4)", "3a - 2b + 5c - 4", "3a - 2b - 5c + 4", "3a + 2b - 5c + 4", "3a - 2b + 5c + 4"), ("7 - (-p + q - 2r)", "7 + p - q + 2r", "7 + p + q - 2r", "7 - p + q - 2r", "7 + p - q - 2r"), ("-(m - n) - (k + 6)", "-m + n - k - 6", "-m - n - k + 6", "m - n + k + 6", "-m + n - k + 6")])
def _(e, k, w1, w2, w3):
    py = lambda s: star(s)
    return P(f"${e}$ илэрхийллийн хаалтыг нээж бичээрэй.", f"Write ${e}$ without brackets.",
             m(k), [(m(w1), "bracket-sign", ("Хаалт доторх зөвхөн эхний гишүүний тэмдгийг өөрчилжээ.", "Only the first term in a bracket had its sign changed.")), (m(w2), "bracket-sign", ("Хаалтыг авсан ч доторх тэмдгүүд хэвээр үлджээ.", "The brackets were taken away but the signs inside stayed the same.")), (m(w3), "bracket-sign", ("Сүүлийн гишүүний тэмдэг өөрчлөгдөөгүй байна.", "The sign of the last term was not changed."))],
             (f"${e} = {k}$.",) * 2, ("Хаалт доторх гишүүн бүрийн тэмдэг өөрчлөгдөнө.", "The sign of every term in the bracket changes."), [f"Eq(expand(({py(e)}) - ({py(k)})), 0)"])


@pD.kind("recall", 1, [("4x^2y", ["3xy^2", "-yx^2", "x^2", "\\frac{x^2y}{5}"], (1, 3)), ("5ab", ["-ba", "5a", "a^2b", "\\frac{ab}{2}"], (0, 3)), ("-2k^3", ["2k", "k^3", "-2k^2", "-\\frac{k^3}{4}"], (1, 3))])
def _(t, ts, ok):
    T = [ts[i] for i in ok]
    N = [x for i, x in enumerate(ts) if i not in ok]
    ls = lambda s: "$" + ",\\ ".join(s) + "$"
    al = ls(ts)
    nt = lambda x: (f"${x}$ гишүүний үсгийн хэсэг өөр.", f"The letter part of ${x}$ is different.")
    return P(f"{al} гишүүдээс ${t}$-тэй төсөөтэй бүх гишүүнийг бичээрэй.", f"From the terms {al} write every one that is like ${t}$.",
             ls(T), [(ls([T[1]]), "part-missed", (f"${T[0]}$ бас төсөөтэй.", f"${T[0]}$ is a like term too.")), (ls([N[0], *T]), "unlike", nt(N[0])), (ls([N[1], *T]), "unlike", nt(N[1]))],
             (f"${T[0]}$ ба ${T[1]}$ гишүүний үсгийн хэсэг ${t}$-ийнхтэй ижил. Үржигдэхүүний дараалал, коэффициент нөлөөлөхгүй.", f"${T[0]}$ and ${T[1]}$ have the same letter part as ${t}$. The order of the factors and the coefficient do not matter."),
             ("Үсэг бүр хэдэн удаа үржигдэж байгааг тоолоорой.", "Count how many times each letter is a factor."), None)


@pD.kind("stripped-drill", 2, [("3a + 2b - 3a + a^2 + b", 5, 2, "a^2 + 3b", (3, 1)), ("x^2 + x + 2x^2 - 4 + x", 5, 3, "3x^2 + 2x - 4", (4, 2)), ("5 - y + 3y^2 - 7 + y - 3y^2", 6, 1, "-2", (2, 3))])
def _(e, c, k, s, o):
    py = lambda z: star(z).replace("^", "**")
    wh = lambda x: ("Төсөөтэй бүх гишүүнийг нэгтгээд дахин тоолоорой.", "Combine all the like terms and count again.") if x > k else ("Төсөөгүй гишүүдийг нэгтгэж болохгүй.", "Terms that are not alike cannot be combined.")
    return P(f"${e}$ илэрхийллийг хялбарчилсны дараа хэдэн гишүүн үлдэх вэ?", f"How many terms are left when ${e}$ is simplified?",
             n(k), [(n(c), "halfway", ("Энэ нь хялбарчлахын өмнөх гишүүдийн тоо.", "That is the number of terms before simplifying."))] + [(n(x), "unlike", wh(x)) for x in o],
             (f"Хялбарчилбал ${s}$.", f"It simplifies to ${s}$."), ("Нийлбэр нь тэг болох гишүүдийг хайгаарай.", "Look for terms that add up to zero.") if k != 3 else ("Ижил зэрэгтэй гишүүдийг нэгтгээрэй.", "Combine the terms with the same power."),
             [f"Eq(expand(({py(e)}) - ({py(s)})), 0)", f"Eq(len(Add.make_args(expand({py(e)}))), {k})"])


@pD.kind("reverse", 2, [("x - 2y + 3z", "x", "2y - 3z", "-2y + 3z", "2y + 3z", "-2y - 3z"), ("5a + b - 4", "5a", "-b + 4", "b - 4", "-b - 4", "b + 4"), ("m - n - 6", "m", "n + 6", "-n - 6", "n - 6", "-n + 6")])
def _(e, a, k, w1, w2, w3):
    py = lambda z: star(z)
    return P(f"${e} = {a} - (\\square)$ үргэлж үнэн байхын тулд хаалтад ямар илэрхийлэл бичих вэ?", f"What must stand in the bracket to make ${e} = {a} - (\\square)$ true for all values?",
             m(k), [(m(w1), "bracket-sign", ("Гишүүдийг тэмдгээр нь хуулжээ. Хаалтны өмнө хасах тэмдэг байгаа тул тэмдгүүд эсрэгээрээ байна.", "The terms were copied with their signs. With a minus in front of the bracket the signs must be opposite.")), (m(w2), "sign", ("Хоёр дахь гишүүний тэмдэг буруу байна.", "The sign of the second term is wrong.")), (m(w3), "sign", ("Эхний гишүүний тэмдэг буруу байна.", "The sign of the first term is wrong."))],
             (f"${a} - ({k}) = {e}$.",) * 2, ("Хариугаа хаалтыг нь нээж шалгаарай.", "Check your answer by opening the bracket."), [f"Eq(expand(({py(e)}) - ({a.replace('5a', '5*a')} - ({py(k)}))), 0)"])


@pD.kind("figure", 2, [((5, 4), (2, -1), 2), ((7, -2), (3, 4), 4), ((6, 1), (5, -3), 5)])
def _(p, q, x):
    t = (p[0] - q[0], p[1] - q[1])
    A_, B_ = p[0] * x + p[1], q[0] * x + q[1]
    k = 9 / A_
    fig = geo_fig({**rect("t", 0, 2, 9, 3.2), **rect("u", 0, 0, max(B_ * k, 2.4), 1.2), **rect("v", max(B_ * k, 2.4), 0, 9, 1.2)}, sides("t", top=lab(lin(*p))) + sides("u", bottom=lab(lin(*q))) + sides("v", bottom="?"), height=160)
    return P("Дээд, доод туузны нийт урт тэнцүү. «?» тэмдэгтэй хэсгийн уртыг $x$-ээр илэрхийлж хялбарчлаарай.", "The upper strip and the lower strip have the same total length. Write the length of the part marked “?” in terms of $x$ and simplify.",
             LX(*t), [(LX(t[0], p[1] + q[1]), "bracket-sign", (f"$-({lin(*q)})$ хаалтыг нээхэд сүүлийн гишүүний тэмдэг бас өөрчлөгдөнө.", f"When $-({lin(*q)})$ is opened, the last term changes its sign too.")), (LX(p[0] + q[0], p[1] + q[1]), "reversed", ("Хоёр уртыг нэмжээ. Мэдэгдэж буй хэсгийг нийт уртаас хасна.", "The two lengths were added. Subtract the known part from the total.")), (LX(t[0], p[1]), "part-missed", ("Хасагч илэрхийллийн тогтмол гишүүнийг орхижээ.", "The constant term of the part taken away was left out."))],
             (f"${lin(*p)} - ({lin(*q)}) = {lin(*t)}$.",) * 2, ("Нийт уртаас мэдэгдэж буй хэсгийг хаалттай хасаарай.", "Subtract the known part, in brackets, from the whole."), [f"Eq(expand(({p[0]}*x+({p[1]})) - ({q[0]}*x+({q[1]})) - ({t[0]}*x+({t[1]}))), 0)"], fig=fig)


# ---------------------------------------------------------------- E
pE = Part("E", 2, ("Хаалт нээж хялбарчлах", "Opening brackets and simplifying"),
          ("Эхлээд хаалтыг нээж, дараа нь төсөөтэй гишүүдийг нэгтгээрэй.", "Open the brackets first, then combine like terms."),
          ("Олон хаалттай илэрхийллийг хялбарчилж, бүтцийг нь ашиглан дүгнэлт гаргах.", "Simplify an expression with several brackets and use its structure."),
          ("$a(b + c) = ab + ac$. Хаалт доторх гишүүн бүрийг тэмдэгтэй нь үржүүлнэ.", "$a(b + c) = ab + ac$. Multiply every term in the bracket, with its sign."))


@pE.kind("direct", 1, [(3, 2, -5, 4, 1, -3), (5, 1, 2, 2, 3, -4), (4, 3, -1, 3, 2, 5)])
def _(p, a, b, q, c, d):
    e = f"{p}({lin(a, b)}) - {q}({lin(c, d)})"
    k = (p * a - q * c, p * b - q * d)
    return P(f"${e}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${e}$.",
             LX(*k), [(LX(k[0], p * b + q * d), "bracket-sign", (f"$-{q} \\cdot {'(' + str(d) + ')' if d < 0 else d} = {-q*d}$. Сүүлийн үржвэрийн тэмдэг буруу байна.", f"$-{q} \\cdot {'(' + str(d) + ')' if d < 0 else d} = {-q*d}$. The last product has the wrong sign.")), (LX(k[0], b - d), "first-only"), (LX(p * a + q * c, k[1]), "sign", (f"$x$-тэй хоёр дахь гишүүн $-{lin(q*c, 0)}$. Хасах тэмдгийг орхижээ.", f"The second term with $x$ is $-{lin(q*c, 0)}$. Its minus was left out."))],
             (f"${lin(p*a, p*b)} - {lin(q*c, 0)} {sg(-q*d)} = {lin(*k)}$.",) * 2,
             (f"Хоёр дахь хаалтыг $-{q}$-{W(q, 'ins').rsplit('-', 1)[1]} үржүүлнэ гэж бодоорой.", f"Think of the second bracket as multiplied by $-{q}$."), [f"Eq(expand({p}*({a}*x+({b})) - {q}*({c}*x+({d})) - ({k[0]}*x+({k[1]}))), 0)"])


@pE.kind("multi-step", 2, [(2, 3, 1, -4, -5), (3, 2, 5, 1, 4), (5, 4, 3, -2, -7)])
def _(p, a, c, d, e):
    ex = f"{p}\\left({lin(a, 0)} - ({lin(c, d)})\\right) {sg(e)}"
    k = (p * (a - c), -p * d + e)
    return P(f"${ex}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${ex}$.",
             LX(*k), [(LX(k[0], p * d + e), "bracket-sign", ("Дотор талын хаалтыг нээхэд сүүлийн гишүүний тэмдэг өөрчлөгдөнө.", "When the inner bracket is opened, its last term changes sign.")), (LX(k[0], -d + e), "first-only", (f"Дотор талын тогтмол гишүүнийг {W(p, 'ins')} үржүүлээгүй байна.", f"The constant term inside was not multiplied by ${p}$.")), (LX(p * (a + c), k[1]), "sign", (f"${lin(c, 0)}$-ийг нэмжээ. Түүнийг хасах ёстой.", f"${lin(c, 0)}$ was added. It has to be subtracted."))],
             (f"${p}({lin(a-c, -d)}) {sg(e)} = {lin(p*(a-c), -p*d)} {sg(e)} = {lin(*k)}$.",) * 2, ("Дотор талын хаалтыг эхэлж нээгээрэй.", "Open the inner bracket first."), [f"Eq(expand({p}*({a}*x - ({c}*x+({d}))) + ({e}) - ({k[0]}*x+({k[1]}))), 0)"])


@pE.kind("explain", 2, [(6, 2, -5, 4, 3, -1, "187.35"), (5, 3, 2, 3, 5, -4, "-\\frac{17}{29}"), (2, 7, -3, 7, 2, 1, "2026")])
def _(p, a, b, q, c, d, x):
    assert p * a == q * c
    v = p * b - q * d
    e = f"{p}({lin(a, b)}) - {q}({lin(c, d)})"
    sx = {"187.35": "Rational(18735,100)", "2026": "2026"}.get(x, "Rational(-17,29)")
    return P(f"$x = {x}$ үед ${e}$ илэрхийллийн утгыг хялбар аргаар олоорой.", f"Find an easy way to work out ${e}$ when $x = {x}$.",
             n(v), [(n(p * b + q * d), "bracket-sign", ("Хоёр дахь хаалтын тогтмол гишүүний тэмдэг өөрчлөгдөөгүй байна.", "The constant term of the second bracket kept its sign.")), (n(b - d), "first-only", ("Тогтмол гишүүдийг хаалтны өмнөх тоогоор үржүүлээгүй байна.", "The constant terms were not multiplied by the numbers in front of the brackets.")), (n(p * b), "part-missed", ("Хоёр дахь хаалтын тогтмол гишүүнийг орхижээ.", "The constant term of the second bracket was left out."))],
             (f"${lin(p*a, p*b)} - {lin(q*c, 0)} {sg(-q*d)} = {v}$. $x$ хасагдаж алга болсон тул утга нь $x$-ээс хамаарахгүй.", f"${lin(p*a, p*b)} - {lin(q*c, 0)} {sg(-q*d)} = {v}$. The $x$ cancels, so the value does not depend on $x$."),
             ("Орлуулахын өмнө хялбарчлаарай.", "Simplify before you substitute."), [f"Eq({p}*({a}*({sx})+({b})) - {q}*({c}*({sx})+({d})), {v})"])


@pE.kind("compare", 2, [(4, -3, 2, 3, 2, -5), (5, 2, -2, 3, 1, -1), (2, -7, 6, 4, 2, -6)])
def _(p, a, q, r, s, b):
    assert p + q == r * s
    A_ = f"{p}({lin(1, a)}) {'+' if q > 0 else '-'} {abs(q)}x"
    B_ = f"{r}({lin(s, b)})"
    v = p * a - r * b
    return P(f"$A = {A_}$, $B = {B_}$. $A$ нь ямар ч $x$-д $B$-ээс ижил тоогоор их. Хэдээр их вэ?", f"$A = {A_}$ and $B = {B_}$. For every $x$, $A$ is greater than $B$ by the same number. By how much?",
             n(v), [(n(p * a + r * b), "bracket-sign", ("$B$-г хасахад тогтмол гишүүнийх нь тэмдэг өөрчлөгдөнө.", "When $B$ is subtracted, its constant term changes sign.")), (n(a - b), "first-only", ("Хаалтны өмнөх тоогоор тогтмол гишүүдийг үржүүлээгүй байна.", "The constant terms were not multiplied by the numbers in front of the brackets.")), (n(-v), "reversed", ("Энэ нь $B - A$. Харин $A - B$-г олно.", "That is $B - A$. Find $A - B$."))],
             (f"$A = {lin(p+q, p*a)}$, $B = {lin(r*s, r*b)}$. $A - B = {v}$.",) * 2, ("Хоёуланг нь хялбарчлаад ялгаврыг нь олоорой.", "Simplify both and find the difference."), [f"Eq(expand({p}*(x+({a})) + ({q})*x - {r}*({s}*x+({b}))), {v})"])


@pE.kind("reverse", 3, [(4, 3, -2, 1, 1), (5, 2, 1, 2, -3), (3, 4, -1, 6, 5)])
def _(p, b, c, d, e):
    a = p * b // d
    v = p * c - a * e
    ex = f"{p}({lin(b, c)}) - a({lin(d, e)})"
    return P(f"$a$-ийн нэг утганд ${ex}$ илэрхийллийг хялбарчлахад $x$ үлдэхгүй, зөвхөн тоо гарна. Тэр тоог олоорой.", f"For one value of $a$, simplifying ${ex}$ leaves no $x$, only a number. Find that number.",
             n(v), [(n(a), "halfway", ("Энэ нь $a$-ийн утга. Илэрхийллээс үлдэх тоог асуусан.", "That is the value of $a$. The question asks for the number that is left.")), (n(p * c + a * e), "bracket-sign", ("Хоёр дахь хаалтын тогтмол гишүүний тэмдэг буруу гарчээ.", "The constant term of the second bracket has the wrong sign.")), (n(c - a * e), "first-only", (f"Эхний хаалтын тогтмол гишүүнийг {W(p, 'ins')} үржүүлээгүй байна.", f"The constant term of the first bracket was not multiplied by ${p}$.")), (n(p * c), "part-missed", ("Хоёр дахь хаалтын тогтмол гишүүнийг орхижээ.", "The constant term of the second bracket was left out."))],
             (f"$x$-тэй гишүүд хасагдаж алга болохын тулд $a = {a}$. Тэгвэл ${p*c} {sg(-a*e)} = {v}$ үлдэнэ.", f"The terms with $x$ cancel when $a = {a}$. Then ${p*c} {sg(-a*e)} = {v}$ is left."),
             (f"Эхний хаалтаас ${lin(p*b, 0)}$ гарна. Хоёр дахь хаалт үүнтэй яг тэнцүү хэсгийг хасах ёстой.", f"The first bracket gives ${lin(p*b, 0)}$. The second has to take away exactly as much."), [f"Eq(expand({p}*({b}*x+({c})) - {a}*({d}*x+({e}))), {v})"])


@pE.kind("figure", 2, [(7, 4, 3), (8, 3, 5), (6, 5, 2)])
def _(H, w, h):
    v = -H * w + w * h
    X = 11
    pts = {"a": (0, 0), "b": (X, 0), "c": (X, h), "d": (X - w, h), "e": (X - w, H), "f": (0, H)}
    return P("Дүрсийн бүх өнцөг тэгш, хэмжээсийг см-ээр өгчээ. Талбайг $x$-ээр илэрхийлж хялбарчлаарай.", "All the corners of the shape are right angles and the lengths are in cm. Write its area in terms of $x$ and simplify.",
             LX(H, v), [(LX(H, w * h), "swapped", (f"Өндөр хэсгийн өргөн $x$ биш, $x - {w}$.", f"The tall part is $x - {w}$ wide, not $x$.")), (LX(H, -w * h), "part-missed", (f"Бүтэн тэгш өнцөгтөөс хасах хэсгийн өндөр ${h}$ биш, ${H} - {h}$.", f"The piece missing from the full rectangle is not ${h}$ high. It is ${H} - {h}$ high.")), (LX(2, 2 * H), "reversed", ("Энэ нь периметр. Талбайг асуусан.", "That is the perimeter. The question asks for the area."))],
             (f"${H}(x - {w}) + {w} \\cdot {h} = {lin(H, -H*w)} + {w*h} = {lin(H, v)}$ (см²).", f"${H}(x - {w}) + {w} \\cdot {h} = {lin(H, -H*w)} + {w*h} = {lin(H, v)}$ (cm²)."),
             ("Дүрсийг хоёр тэгш өнцөгт болгож хуваагаарай.", "Cut the shape into two rectangles."), [f"Eq(expand({H}*(x-{w}) + {w}*{h} - ({H}*x+({v}))), 0)", f"Eq(expand({H}*x - {w}*({H}-{h}) - ({H}*x+({v}))), 0)"],
             fig=geo_fig(pts, [seg("a", "b", "x"), seg("b", "c", str(h)), seg("c", "d", str(w)), seg("d", "e"), seg("e", "f"), seg("f", "a", str(H))], height=190))


@pE.kind("figure", 3, [(6, 2, 2), (5, 2, 3), (4, 3, 2)])
def _(c, r, k):
    off = [i * c + j for i in range(r) for j in range(k)]
    N, s = r * k, sum(off)
    T = table([n(j + 1) for j in range(c)], [[n(i * c + j + 1) for j in range(c)] for i in (1, 2)])
    ad = " + ".join("n" if o == 0 else f"(n + {o})" for o in off)
    return P(f"Энэ хүснэгт доош цааш үргэлжилнэ.{T}Хүснэгтээс ${r}$ мөр, ${k}$ баганатай тэгш өнцөгт хэсгийг авахад хамгийн бага тоо нь $n$ байв. Хэсэгт орсон бүх тооны нийлбэрийг $n$-ээр илэрхийлж хялбарчлаарай.",
             f"This table goes on downwards.{T}A rectangle of ${r}$ rows and ${k}$ columns is cut out of it, and its smallest number is $n$. Write the sum of all the numbers in the rectangle in terms of $n$ and simplify.",
             LX(N, s, "n"), [(LX(N, N * (N - 1) // 2, "n"), "test", (f"Дараагийн мөрний тоо {W(c, 'ins')} их. Бүх тоо дараалсан биш.", f"A number in the next row is ${c}$ greater. The numbers are not all consecutive.")), (LX(1, s, "n"), "unlike", (f"${N}$ тоо бүрд $n$ байгаа. Тэдгээрийг бас нэмнэ.", f"Each of the ${N}$ numbers contains an $n$. Add those as well.")), (LX(N, 0, "n"), "part-missed", ("Бүх тоог $n$ гэж авчээ.", "Every number was taken as $n$."))],
             (f"${ad} = {lin(N, s, 'n')}$.",) * 2, (f"$n$-ийн яг доор байгаа тоо $n + {c}$.", f"The number right below $n$ is $n + {c}$."), [f"Eq(expand({ad} - ({N}*n+{s})), 0)"])


# ---------------------------------------------------------------- F
pF = Part("F", 2, ("Өгүүлбэрээс илэрхийлэл рүү", "From words to an expression"),
          ("Хувьсагч юуг орлож байгааг эхэлж тодорхойлоод, хэллэгийг хэсэгчлэн бичээрэй.", "First say what the variable stands for, then translate piece by piece."),
          ("Өгүүлбэр, хүснэгт, зургаар өгсөн хэмжигдэхүүнийг нэг хялбар илэрхийллээр бичих.", "Write a quantity given in words, a table or a drawing as one simple expression."),
          ("«$x$-ээс $5$-аар бага» гэдэг нь $x - 5$. Тэр тооноос эхэлж хасна.", "“$5$ less than $x$” is $x - 5$. Start from that number and subtract."))


@pF.kind("direct", 1, [(20, 3, 2), (15, 4, 7), (8, 5, 3)])
def _(a, b, c):
    return P(f"$n$ тоог {W(b, 'ins')} үржүүлж, гарсан тоог {W(a, 'abl')} хасаад, ялгаврыг {W(c, 'dat')} хуваав. Гарах илэрхийллийг бичээрэй.", f"The number $n$ is multiplied by ${b}$, the result is subtracted from ${a}$, and the difference is divided by ${c}$. Write the expression.",
             m(F(f"{a} - {b}n", c)), [(m(F(f"{b}n - {a}", c)), "reversed", (f"${b}n$-ийг {W(a, 'abl')} хасна. Хасах дараалал эсрэг байна.", f"${b}n$ is subtracted from ${a}$. The subtraction is the wrong way round.")), (m(f"{a} - {F(f'{b}n', c)}"), "order", (f"Ялгавар бүхэлдээ {W(c, 'dat')} хуваагдана.", f"The whole difference is divided by ${c}$.")), (m(F(f"{b}({a} - n)", c)), "order", (f"Эхлээд $n$-ийг үржүүлээд, дараа нь {W(a, 'abl')} хасна.", f"First multiply $n$, then subtract from ${a}$."))],
             (f"${b}n$, дараа нь ${a} - {b}n$, эцэст нь ${F(f'{a} - {b}n', c)}$.", f"${b}n$, then ${a} - {b}n$, and at the end ${F(f'{a} - {b}n', c)}$."),
             ("Алхам бүрийн үр дүнг тус тусад нь бичээрэй.", "Write down the result of each step."), [f"Eq(({a} - {b}*x)/{c}, Rational({a},{c}) - Rational({b},{c})*x)", f"Ne(({a} - {b}*2)/{c}, ({b}*2 - {a})/{c})"])


@pF.kind("compare", 2, [(4, 5), (6, 7), (3, 8)])
def _(k, d):
    v = (k - 1) * d
    return P(f"$A$ нь $n$ ба {W(d, 'gen')} нийлбэрийг {W(k, 'ins')} үржүүлсэн тоо. $B$ нь $n$-ийг {W(k, 'ins')} үржүүлээд {W(d, 'acc')} нэмсэн тоо. $A$ нь $B$-ээс хэдээр их вэ?", f"$A$ is the sum of $n$ and ${d}$, multiplied by ${k}$. $B$ is $n$ multiplied by ${k}$, with ${d}$ added. By how much is $A$ greater than $B$?",
             n(v), [(n(0), "order", (f"Хоёр илэрхийлэл өөр: ${k}(n + {d})$ ба ${k}n + {d}$.", f"The two expressions are different: ${k}(n + {d})$ and ${k}n + {d}$.")), (n(k * d), "part-missed", (f"$B$-д нэмсэн {W(d, 'acc')} бас хасна.", f"The ${d}$ added in $B$ has to be subtracted too.")), (n(d), "halfway", (f"$A$-д ${d}$ нь {W(k, 'ins')} үржигдэнэ.", f"In $A$ the ${d}$ is multiplied by ${k}$."))],
             (f"$A = {k}(n + {d}) = {k}n + {k*d}$, $B = {k}n + {d}$. $A - B = {v}$.",) * 2, ("Хоёуланг нь илэрхийллээр бичээд хасаарай.", "Write both as expressions and subtract."), [f"Eq(expand({k}*(x+{d}) - ({k}*x+{d})), {v})"])


@pF.kind("modelling", 1, [(240, 6, 2), (500, 15, 8), (120, 3, 5)])
def _(V, o, i):
    d = i - o
    s = lambda c: m(f"{V} {'+' if c > 0 else '-'} {abs(c)}t")
    return P(f"Саванд ${V}$ л ус байв. Минут тутамд ${o}$ л ус гоожиж гарах ба ${i}$ л ус нэмж орно. $t$ минутын дараа саванд байх усны хэмжээг литрээр илэрхийлж хялбарчлаарай.", f"A tank held ${V}$ L of water. Every minute ${o}$ L runs out and ${i}$ L runs in. Write the amount of water after $t$ minutes, in litres, and simplify.",
             s(d), [(s(-o - i), "sign", ("Орж байгаа усыг хасжээ. Түүнийг нэмнэ.", "The water running in was subtracted. It is added.")), (s(-d), "reversed", ("Савны ус нэмэгдэж байна уу, хорогдож байна уу гэдгийг эсрэгээр авчээ.", "Whether the water in the tank rises or falls was taken the wrong way round.")), (m(f"{V + d}t"), "unlike", (f"${V}$ нь $t$-тэй гишүүн биш тул түүнтэй нэгтгэхгүй.", f"${V}$ is not a term with $t$, so it cannot be combined with one."))],
             (f"${V} - {o}t + {i}t = {V} {'+' if d > 0 else '-'} {abs(d)}t$.",) * 2, ("$1$ минутад ус нийт хэдэн литрээр өөрчлөгдөх вэ?", "By how many litres does the water change in $1$ minute altogether?"), [f"Eq(expand({V} - {o}*t + {i}*t - ({V} + ({d})*t)), 0)"])


@pF.kind("modelling", 2, [(("Нараа", "Naraa"), 4, 5), (("Болд", "Bold"), -5, 10), (("Сараа", "Saraa"), 7, 3)])
def _(nm, d, k):
    v = d + 2 * k
    el = ("ах", "older brother", "older") if d > 0 else ("дүү", "younger brother", "younger")
    return P(f"{nm[0]} одоо $x$ настай, {el[0]} нь түүнээс ${abs(d)}$ насаар {'том' if d > 0 else 'бага'}. ${k}$ жилийн дараах хоёулангийнх нь насны нийлбэрийг $x$-ээр илэрхийлж хялбарчлаарай.", f"{nm[1]} is $x$ years old now, and {'his' if nm[1] == 'Bold' else 'her'} {el[1]} is ${abs(d)}$ years {el[2]}. Write the sum of their ages in ${k}$ years' time in terms of $x$ and simplify.",
             LX(2, v), [(LX(2, d + k), "count", (f"${k}$ жилийн дараа хоёулаа ${k}$ нас нэмнэ. Нэгийнх нь насыг л нэмжээ.", f"In ${k}$ years both of them are ${k}$ years older. The years were added for only one.")), (LX(2, d), "part-missed", ("Энэ нь одоогийн насны нийлбэр.", "That is the sum of their ages now.")), (LX(1, d + k), "part-missed", (f"Энэ нь {el[0]}гийнх нь ${k}$ жилийн дараах нас." if d < 0 else f"Энэ нь ахынх нь ${k}$ жилийн дараах нас.", f"That is the brother's age in ${k}$ years."))],
             (f"$(x + {k}) + ({lin(1, d)} + {k}) = {lin(2, v)}$.",) * 2, ("Хүн бүрийн ирээдүйн насыг тус тусад нь бичээрэй.", "Write each person's future age separately."), [f"Eq(expand((x+{k}) + (x+({d})+{k}) - (2*x+({v}))), 0)"])


@pF.kind("figure", 2, [(3000, 2, 5), (4000, 3, 4), (2500, 4, 20)])
def _(d, a, c):
    N = a + c
    s = lambda k, b: m(f"{'' if k == 1 else k}x {'-' if b < 0 else '+'} {big(abs(b))}")
    ds = big(d)
    return P(f"Музейн тасалбарын үнийг төгрөгөөр өгчээ.{table(['', 'Нэгийн үнэ', 'Тоо'], [['Том хүн', '$x$', n(a)], ['Хүүхэд', f"том хүнийхээс {W(d, 'ins')} бага", n(c)]])}Нийт төлөх мөнгийг $x$-ээр илэрхийлж хялбарчлаарай.", f"Museum ticket prices are given in tugriks.{table(['', 'Price of one', 'Number'], [['Adult', '$x$', n(a)], ['Child', f'${ds}$ less than an adult', n(c)]])}Write the total cost in terms of $x$ and simplify.",
             s(N, -c * d), [(s(N, -d), "first-only", ("Хөнгөлөлт хүүхэд бүрд үйлчилнэ, нэг удаа биш.", "The lower price holds for every child, not just once.")), (s(N, c * d), "sign", ("Хүүхдийн тасалбар хямд, илүү үнэтэй биш.", "A child's ticket is cheaper, not dearer.")), (s(N, -N * d), "count", ("Том хүмүүсийн үнийг бас бууруулжээ.", "The adults' price was lowered as well."))],
             (f"${a}x + {c}(x - {ds}) = {N}x - {big(c*d)}$.",) * 2, ("Хүүхдийн нэг тасалбарын үнийг эхэлж бичээрэй.", "First write the price of one child's ticket."), [f"Eq(expand({a}*x + {c}*(x-{d}) - ({N}*x-{c*d})), 0)"])


@pF.kind("figure", 3, [((30, 20, "h"), 40), (("w", 25, 10), 30), ((35, "b", 12), 45)])
def _(D, bow):
    z = [i for i, v in enumerate(D) if isinstance(v, str)][0]
    x = D[z]
    cf = (2, 2, 4)
    con = sum(cf[i] * D[i] for i in range(3) if i != z)
    con1 = sum(2 * D[i] for i in range(3) if i != z)
    w, d, h, s = 6, 2.6, 3.2, 1.9
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "f": (w + d, s), "g": (w + d, h + s), "k": (d, h + s),
           "p": (w / 2, 0), "q": (w / 2, h), "r": (w / 2 + d, h + s), "t": (d / 2, h + s / 2), "u": (w + d / 2, h + s / 2), "v": (w + d / 2, s / 2)}
    L_ = [str(v) for v in D]
    ob = [seg("a", "b", L_[0]), seg("b", "c"), seg("c", "d"), seg("d", "a", L_[2]), seg("b", "f", L_[1]), seg("f", "g"), seg("c", "g"), seg("g", "k"), seg("d", "k"),
          *[seg(*e, color="accent") for e in ("pq", "qr", "tu", "uv")]]
    nm = {0: ("урт", "length"), 1: ("өргөн", "width"), 2: ("өндөр", "height")}[z]
    sm = " + ".join(f"{cf[i]} \\cdot {D[i]}" if i != z else f"{cf[i]}{x}" for i in range(3))
    return P(f"Хайрцгийг туузаар зурагт үзүүлснээр хоёр чиглэлд бүтэн тойруулан боож, зангилаанд ${bow}$ см тууз нэмж хэрэглэв. Хэмжээс нь см-ээр. Нийт туузны уртыг ${x}$-ээр илэрхийлж хялбарчлаарай.",
             f"A ribbon goes all the way round a box in two directions, as in the picture, and ${bow}$ cm more is used for the bow. The lengths are in cm. Write the total length of the ribbon in terms of ${x}$ and simplify.",
             LX(cf[z], con + bow, x), [(LX(cf[z], con, x), "part-missed", ("Зангилааны туузыг орхижээ.", "The ribbon for the bow is left out.")), (LX(2, con1 + bow, x), "count", ("Тууз босоогоор хоёр биш, дөрвөн талсаар явна.", "The ribbon runs up and down four faces, not two.")), (LX(1 if z < 2 else 2, con // 2 + bow, x), "part-missed", ("Зөвхөн зурагт харагдаж байгаа хэсгийг тоолжээ. Ард ба доод талд ч тууз бий.", "Only the part seen in the picture was counted. There is ribbon at the back and underneath too."))],
             (f"${sm} + {bow} = {lin(cf[z], con + bow, x)}$.",) * 2, ("Доод ба ард талаар явсан туузыг бас тоолоорой.", "Count the ribbon underneath and at the back as well."), [f"Eq(expand(2*{'x' if z == 0 else D[0]} + 2*{'x' if z == 1 else D[1]} + 4*{'x' if z == 2 else D[2]} + {bow} - ({cf[z]}*x+{con+bow})), 0)"], fig=geo_fig(pts, ob, height=190))


# ---------------------------------------------------------------- G
pG = Part("G", 2, ("Алдааг олж засах", "Find and correct the mistake"),
          ("Бодолт бүрд нэг алдаа бий. Асуусан зүйлийг зөвөөр нь бичээрэй.", "Each piece of work has one mistake. Give the correct version of what is asked."),
          ("Бусдын бодолтыг шалгаж, алдааг олж засах.", "Check someone else's work, find the mistake and correct it."),
          ("Хоёр илэрхийлэл тэнцүү эсэхэд эргэлзвэл хэд хэдэн тоо орлуулж шалгана.", "If you doubt that two expressions are equal, test several numbers."))


@pG.kind("find-the-mistake", 1, [(5, 3, -4, 2, "s", ("Анужин", "Anujin")), (2, 4, -1, -3, "s", ("Тэмүүлэн", "Temuulen")), (7, 2, 5, 8, "c", ("Номин", "Nomin"))])
def _(a, b, c, d, kind, nm):
    k = (a - b, -b * c + d)
    e = f"{a}x - {b}({lin(1, c)}) {sg(d)}"
    l2 = f"{a}x - {b}x {sg(b*c if kind == 's' else -b*c)} {sg(d)}"
    bad = b * c + d if kind == "s" else -(b * c + d)
    l3 = lin(a - b, bad)
    ln = 2 if kind == "s" else 3
    T = lambda h, w: table([h, w], [[n(1), m(e)], [n(2), m(l2)], [n(3), m(l3)]])
    ex = (f"${b}$-ийг хаалт доторх хоёр дахь гишүүнээр үржүүлэхэд тэмдэг нь буруу гарчээ", "the second product has the wrong sign") if kind == "s" else (f"${-b*c} + {d}$ нийлбэр буруу бодогджээ", f"the sum ${-b*c} + {d}$ is worked out wrongly")
    exm = "хоёр дахь үржвэрийн тэмдэг буруу" if kind == "s" else ex[0]
    return P(f"{nm[0]} илэрхийллийг ингэж хялбарчилжээ.{T('Мөр', 'Бодолт')}Алдааг олоод, зөв хялбарчилсан илэрхийллийг бичээрэй.", f"{nm[1]} simplified an expression.{T('Line', 'Working')}Find the mistake and write the correct simplified expression.",
             LX(*k), [(m(l3), "bracket-sign", (f"Энэ нь алдаатай хариу өөрөө. Алдаа ${ln}$ дугаар мөрөнд байна.", f"That is the wrong result itself. The mistake is in line ${ln}$.")), (LX(a + b, k[1]), "sign", (f"${b}x$-ийг хасах ёстой.", f"${b}x$ has to be subtracted.")), (LX(a - b, -c + d), "first-only")],
             (f"${ln}$ дугаар мөрөнд {exm}. Зөв нь ${a}x - {b}x {sg(-b*c)} {sg(d)} = {lin(*k)}$.", f"In line ${ln}$ {ex[1]}. It should be ${a}x - {b}x {sg(-b*c)} {sg(d)} = {lin(*k)}$."),
             ("Мөр бүрийг өмнөхтэй нь тулгаарай.", "Compare each line with the one before it."), [f"Eq(expand({a}*x - {b}*(x+({c})) + ({d}) - ({k[0]}*x+({k[1]}))), 0)", f"Ne({bad}, {k[1]})"])


@pG.kind("find-the-mistake", 2, [("6x + 12", 6, "x + 2", "x + 12", "6x + 2", "3x", ("Билгүүн", "Bilguun")), ("8x - 20", 4, "2x - 5", "2x - 20", "8x - 5", "-3x", ("Марал", "Maral")), ("15 - 10x", 5, "3 - 2x", "3 - 10x", "15 - 2x", "x", ("Ананд", "Anand"))])
def _(t, d, k, bad, w2, w3, nm):
    py = lambda z: star(z)
    return P(f"{nm[0]} $\\frac{{{t}}}{{{d}}} = {bad}$ гэж бичжээ. Баруун талыг засаж бичээрэй.", f"{nm[1]} wrote $\\frac{{{t}}}{{{d}}} = {bad}$. Correct the right side.",
             m(k), [(m(bad), "first-only", (f"Энэ нь алдаатай хариу өөрөө. Хоёр дахь гишүүн {W(d, 'dat')} хуваагдаагүй.", f"That is the wrong result itself. The second term was not divided by ${d}$.")), (m(w2), "first-only", (f"Эхний гишүүнийг бас {W(d, 'dat')} хуваана.", f"The first term is divided by ${d}$ too.")), (m(w3), "unlike", ("Хүртвэрийн төсөөгүй гишүүдийг нэгтгэжээ.", "Terms of the numerator that are not alike were combined."))],
             (f"Хүртвэрийн гишүүн бүрийг {W(d, 'dat')} хуваана: ${k}$.", f"Every term of the numerator is divided by ${d}$: ${k}$."), ("Нийлбэр эсвэл ялгаврыг хуваахад гишүүн бүр нь хуваагдана.", "When a sum or a difference is divided, every term is divided."), [f"Eq(expand(({py(t)})/{d} - ({py(k)})), 0)", f"Ne((({py(t)})/{d} - ({py(bad)})).subs(x, 1), 0)"])


@pG.kind("explain", 2, [("3x + 5x^2", "8x^3", ("Мишээл", "Misheel")), ("2x + 4x", "6x^2", ("Дөлгөөн", "Dulguun")), ("7x^2 - 3x", "4x", ("Ариун", "Ariun"))])
def _(l, r, nm):
    py = lambda z: star(z).replace("^", "**")
    f = lambda z, x: eval(py(z), {"x": x})
    a, b, c = f(l, 2), f(r, 2), f(l, 1)
    assert c == f(r, 1) and a != b
    return P(f"{nm[0]} «$x = 1$ үед хоёр тал тэнцүү тул ${l} = {r}$ үргэлж үнэн» гэв. $x = 2$ үед зүүн талын утга $p$, баруун талынх $q$ бол $(p,\\ q)$ хосыг бичээрэй.", f"{nm[1]} said: “Both sides are equal at $x = 1$, so ${l} = {r}$ is always true.” At $x = 2$ the left side has the value $p$ and the right side $q$. Write the pair $(p,\\ q)$.",
             pr(a, b), [(pr(a, a), "test", ("Баруун талыг тусад нь бодоогүй байна. Хоёр тал тэнцүү биш.", "The right side was not worked out by itself. The two sides are not equal.")), (pr(b, a), "swapped", ("Зүүн талын утгыг эхэнд нь бичнэ.", "The value of the left side comes first.")), (pr(c, c), "halfway", ("Эдгээр нь $x = 1$ үеийн утга.", "Those are the values at $x = 1$."))],
             (f"$x = 2$ үед ${a}$ ба ${b}$. Тэнцүү биш тул дүгнэлт буруу. Нэг тоогоор шалгах нь хангалтгүй.", f"At $x = 2$ the values are ${a}$ and ${b}$. They differ, so the claim is wrong. Testing one number is not enough."),
             ("Зэргийг эхэлж олоод, дараа нь үржүүлээрэй.", "Find the power first, then multiply."), [f"Eq({py(l).replace('x', '(2)')}, {a})", f"Eq({py(r).replace('x', '(2)')}, {b})", f"Ne({a}, {b})"])


@pG.kind("find-the-mistake", 2, [(12, 8, 4), (30, 6, 3), (45, 15, 5)])
def _(a, b, c):
    bad, ok = a + b // c, (a + b) // c
    return P(f"Энхжин $\\frac{{{a} + {b}}}{{{c}}}$ илэрхийллийн утгыг бодохдоо тооны машинд ${a} + {b} \\div {c}$ гэж оруулав. Машин үйлдлийн дарааллыг баримталдаг. Гарсан тоо нь зөв хариунаас хэдээр их вэ?", f"To find $\\frac{{{a} + {b}}}{{{c}}}$, Enkhjin typed ${a} + {b} \\div {c}$ into a calculator that follows the order of operations. By how much was the result greater than the right answer?",
             n(bad - ok), [(n(bad), "halfway", ("Энэ нь машинд гарсан тоо.", "That is the number the calculator showed.")), (n(ok), "halfway", ("Энэ нь зөв хариу. Хоёр тооны ялгаврыг асуусан.", "That is the right answer. The question asks for the difference of the two.")), (n(0), "order", (f"Машин эхлээд ${b} \\div {c}$ үйлдлийг хийнэ. Хоёр үр дүн өөр.", f"The calculator does ${b} \\div {c}$ first. The two results differ."))],
             (f"Машинд ${a} + {b//c} = {bad}$ гарсан. Зөв нь ${a+b} \\div {c} = {ok}$. ${bad} - {ok} = {bad-ok}$.", f"The calculator showed ${a} + {b//c} = {bad}$. The right answer is ${a+b} \\div {c} = {ok}$. ${bad} - {ok} = {bad-ok}$."),
             ("Машин аль үйлдлийг түрүүлж хийсэн бэ?", "What did the calculator do first?"), [f"Eq({a} + {b}/{c} - ({a}+{b})/{c}, {bad-ok})"])


@pG.kind("find-the-mistake", 2, [(15, "S", "T", ("Сургуулийн нэг багшид $15$ сурагч ногддог. Сурагчдын тоо $S$, багш нарын тоо $T$.", "A school has $15$ students for every teacher. It has $S$ students and $T$ teachers."), ("Сувд", "Suvd")),
                                (4, "D", "K", ("Кафены ширээ бүрийн дэргэд $4$ сандал бий. Сандлын тоо $D$, ширээний тоо $K$.", "Each café table has $4$ chairs. There are $D$ chairs and $K$ tables."), ("Хулан", "Khulan")),
                                (3, "H", "G", ("Нэг ямаанд $3$ хонь ногдох сүрэг байв. Хонины тоо $H$, ямааны тоо $G$.", "A herd has $3$ sheep for every goat. There are $H$ sheep and $G$ goats."), ("Төгс", "Tugs"))])
def _(k, a, b, st, nm):
    more = {"S": ("Сурагч", "students"), "D": ("Сандал", "chairs"), "H": ("Хонь", "sheep")}[a]
    return P(f"{st[0]} {nm[0]} «${k}{a} = {b}$» гэж бичжээ. Зөв тэнцэтгэлийг ${a} = \\ldots$ хэлбэрээр бичээрэй.", f"{st[1]} {nm[1]} wrote “${k}{a} = {b}$”. Write the correct equation in the form ${a} = \\ldots$",
             m(f"{a} = {k}{b}"), [(m(f"{a} = {F(b, k)}"), "reversed", (f"Энэ нь алдаатай бичлэгтэй адил утгатай. {more[0]} олон байх ёстой.", f"This says the same as the wrong equation. There must be more {more[1]}.")), (m(f"{a} = {b} + {k}"), "order", (f"Нэмэх биш, {W(k, 'ins')} үржүүлнэ.", f"Multiply by ${k}$. Do not add.")), (m(f"{a} = {b} - {k}"), "order", (f"Хасах биш, {W(k, 'ins')} үржүүлнэ.", f"Multiply by ${k}$. Do not subtract."))],
             (f"${b} = 10$ гэвэл ${a} = {10*k}$ байх ёстой. Иймд ${a} = {k}{b}$.", f"If ${b} = 10$, then ${a} = {10*k}$. So ${a} = {k}{b}$."), (f"${b}$-ийн оронд $10$ тавьж шалгаарай.", f"Test it with ${b} = 10$."), [f"Eq(({k}*x).subs(x, 10), {10*k})", f"Ne({k}*{10*k}, 10)"])


@pG.kind("find-the-mistake", 3, [(3, 2, 4, ("Отгон", "Otgon")), (2, 3, 5, ("Гэрэл", "Gerel")), (5, 4, 3, ("Тэнгис", "Tengis"))])
def _(b, p, q, nm):
    s = p + q
    pw = lambda e: m(f"{b}^{{{e}}}")
    return P(f"{nm[0]} ${b}^{p} \\cdot {b}^{q} = {b*b}^{s}$ гэж бичжээ. Бичсэн тоо нь зөв үржвэрээс хэд дахин их вэ? {W(b, 'gen')} зэрэг хэлбэрээр бичээрэй.", f"{nm[1]} wrote ${b}^{p} \\cdot {b}^{q} = {b*b}^{s}$. How many times the right product is the number written? Give a power of ${b}$.",
             pw(s), [(n(b), "count", (f"Суурь {W(b, 'ins')} үржигдсэн боловч энэ нь ${s}$ үржигдэхүүн бүрд тохиолдоно.", f"The base was multiplied by ${b}$, but that happens in each of the ${s}$ factors.")), (pw(2 * s), "halfway", (f"Энэ нь бичсэн тоо өөрөө: ${b*b}^{s}$. Үүнийг зөв үржвэрт хуваана.", f"That is the written number itself, ${b*b}^{s}$. Divide it by the right product.")), (pw(p * q), "exp-mult", (f"Зөв үржвэр нь ${b}^{{{s}}}$. Илтгэгчдийг нэмнэ.", f"The right product is ${b}^{{{s}}}$. The exponents are added."))],
             (f"Зөв үржвэр ${b}^{s}$. ${b*b}^{s} = ({b}^2)^{s} = {b}^{{{2*s}}}$ тул ${b}^{{{2*s}}} \\div {b}^{s} = {b}^{s}$ дахин их.", f"The right product is ${b}^{s}$. As ${b*b}^{s} = ({b}^2)^{s} = {b}^{{{2*s}}}$, the ratio is ${b}^{{{2*s}}} \\div {b}^{s} = {b}^{s}$."),
             (f"{W(b*b, 'acc')} {W(b, 'gen')} зэрэг болгож бичээрэй.", f"Write ${b*b}$ as a power of ${b}$."), [f"Eq({b*b}**{s}/({b}**{p}*{b}**{q}), {b}**{s})"])


# ---------------------------------------------------------------- H
pH = Part("H", 3, ("Бүтцийг харах, олон алхамт бодлого", "Seeing structure and problems with several steps"),
          ("Бодож эхлэхийн өмнө илэрхийллийн бүтцийг ажиглаарай.", "Look at the structure of the expression before you start."),
          ("Илэрхийллийн бүтцийг ашиглан утга олох, дүгнэлт шалгах, тооны зүй тогтлыг тайлбарлах.", "Use structure to find values, test claims and explain number patterns."),
          ("Ямар ч тоонд үнэн эсэхийг үсгээр бичиж хялбарчлаад харна.", "To see whether something holds for every number, write it with a letter and simplify."))


@pH.kind("multi-step", 1, [("x - 3y", 7, "2x - 6y + 5", 2, 5, "ийг"), ("2a + b", -4, "5 - 6a - 3b", -3, 5, "г"), ("m - 4n", 3, "12n - 3m + 10", -3, 10, "ийг")])
def _(e, v, g, k, c, acc):
    r = k * v + c
    py = lambda z: star(z)
    return P(f"${e} = {v}$ бол ${g}$ илэрхийллийн утгыг олоорой.", f"If ${e} = {v}$, find the value of ${g}$.",
             n(r), [(n(v + c), "part-missed", (f"${e}$ нь {end(k, k, 'ins')} үржигдсэнийг тооцоогүй байна.", f"It was not noticed that ${e}$ is multiplied by ${k}$.")), (n(-k * v + c), "sign", ("Үржүүлэгчийн тэмдэг буруу байна.", "The multiplier has the wrong sign.")), (n(k * v), "part-missed", (f"Тогтмол гишүүн {W(c, 'acc')} нэмээгүй байна.", f"The constant term ${c}$ was not added."))],
             (f"${g} = {k}({e}) + {c} = {k} \\cdot {v if v > 0 else f'({v})'} + {c} = {r}$.",) * 2, (f"${g}$ дотроос ${e}$-{acc} олж хараарай.", f"Look for ${e}$ inside ${g}$."), [f"Eq(expand({py(g)} - (({k})*({py(e)}) + {c})), 0)", f"Eq({k}*({v}) + {c}, {r})"])


ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


@pH.kind("explain", 2, [("s", ("$-a$ тоо $a$ тооноос бага.", "The number $-a$ is less than the number $a$."), ("$a = 5$ үед $-5 < 5$ үнэн. Харин $a = -5$ үед $5 < -5$ худал.", "For $a = 5$, $-5 < 5$ is true. For $a = -5$, $5 < -5$ is false."), ["-5 < 5", "Not(5 < -5)"], ("зөвхөн тэгд", "only for zero"), ("$a = 0$ үед хоёр тоо тэнцүү, бага биш.", "For $a = 0$ the two numbers are equal, not less.")),
                        ("n", ("Дараалсан хоёр бүхэл тооны нийлбэр тэгш тоо байна.", "The sum of two consecutive integers is even."), ("$n + (n + 1) = 2n + 1$. $2n$ тэгш тул $2n + 1$ сондгой.", "$n + (n + 1) = 2n + 1$. As $2n$ is even, $2n + 1$ is odd."), ["Eq(expand(n+(n+1)), 2*n+1)", "Eq(Mod(2*7+1, 2), 1)"], ("зөвхөн тэгш $n$-д", "only for even $n$"), ("$n = 4$ үед $4 + 5 = 9$ сондгой.", "For $n = 4$, $4 + 5 = 9$ is odd.")),
                        ("a", ("$(3 - x)^2$ ба $(x - 3)^2$ илэрхийллийн утга тэнцүү.", "$(3 - x)^2$ and $(x - 3)^2$ have equal values."), ("$3 - x = -(x - 3)$. Эсрэг тоонуудын квадрат тэнцүү.", "$3 - x = -(x - 3)$. Opposite numbers have equal squares."), ["Eq(expand((3-x)**2-(x-3)**2), 0)"], ("зөвхөн $x = 3$ үед", "only for $x = 3$"), ("$x = 5$ үед $(-2)^2 = 2^2$ тул бас тэнцүү.", "For $x = 5$, $(-2)^2 = 2^2$, so they are equal there too."))])
def _(k, cl, why, ch, o, ow):
    wh = {"a": ("Худал болох нэг тоо олж чадах уу? Сөрөг тоо, тэгийг туршаарай.", "Can you find a number that makes it false? Try negatives and zero."), "s": ("Үсгээр бичиж шалгаарай. Бүх тоонд ижил дүгнэлт гарна.", "Write it with a letter. The result is the same for every number."), "n": ("Үнэн болох тоо бий. Хэд хэдэн тоо туршаарай.", "There are numbers that make it true. Try several.")}
    return P(f"«{cl[0]}» Энэ дүгнэлт хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгийг бичээрэй.", f"“{cl[1]}” How often is this true? Answer with one of the words always, sometimes, never.",
             ASN[k], [(ASN[j], "test", wh[j]) for j in "asn" if j != k] + [(o, "test", ow)], why, ("Эерэг тоо, сөрөг тоо, тэгийг туршаад, дараа нь шалтгааныг нь бодоорой.", "Try a positive number, a negative number and zero, then look for the reason."), ch)


@pH.kind("reverse", 2, [(5, 3, 46, ("Тэмүүжин", "Temuujin")), (4, 6, 35, ("Ундрал", "Undral")), (-2, 4, -27, ("Есүй", "Yesui"))])
def _(a, p, r, nm):
    x = Q(r, p - 1)
    assert x.q == 1
    ad = lambda v: ((f"{W(v, 'acc')} нэмнэ", f"add ${v}$") if v > 0 else (f"{W(-v, 'acc')} хасна", f"subtract ${-v}$"))
    st = [("нэг бүхэл тоо санана", "think of an integer"), ad(a), (f"{W(p, 'ins')} үржүүлнэ", f"multiply by ${p}$"), ("санасан тоогоо хасна", "subtract the number you thought of"), ad(-a * p)]
    T = lambda k, h: table(h, [[n(i + 1), s[k]] for i, s in enumerate(st)])
    return P(f"Тооны тоглоомын алхмууд:{T(0, ['Алхам', 'Юу хийх'])}{nm[0]} эцэст нь ${r}$ гаргажээ. Тэр ямар тоо санасан бэ?", f"The steps of a number trick:{T(1, ['Step', 'What to do'])}{nm[1]} got ${r}$ at the end. What number was it at the start?",
             n(x), [(n(Q(r, p)), "part-missed", ("Санасан тоогоо хассан алхмыг тооцоогүй байна.", "The step where the first number is subtracted was not counted.")), (n(r * (p - 1)), "reversed", (f"Эцсийн тоо нь санасан тоог {W(p-1, 'ins')} үржүүлсэнтэй тэнцүү. Буцаахдаа хуваана.", f"The last number is ${p-1}$ times the first one. To go back, divide.")), (n(r), "halfway", ("Энэ нь эцсийн тоо. Эхний тоог асуусан.", "That is the last number. The question asks for the first."))],
             (f"Санасан тоо $x$ бол ${p}({lin(1, a)}) - x {sg(-a*p)} = {p-1}x$. ${p-1}x = {r}$ тул $x = {x}$.", f"If the number is $x$, then ${p}({lin(1, a)}) - x {sg(-a*p)} = {p-1}x$. From ${p-1}x = {r}$, $x = {x}$."),
             ("Санасан тоог $x$ гээд бүх алхмыг нэг илэрхийллээр бичээрэй.", "Call the number $x$ and write all the steps as one expression."), [f"Eq({p}*(({x})+({a})) - ({x}) - ({a*p}), {r})"])


@pH.kind("figure", 2, [(8, 2), (10, 3), (15, 4)])
def _(w, v):
    k = 0.4 if w < 12 else 0.27
    pts, ob = {}, []
    for i in range(3):
        x0 = i * (w - v) * k
        pts.update(rect("prs"[i], x0, 0, x0 + w * k, 1.6))
        ob += [seg(f"{'prs'[i]}a", f"{'prs'[i]}b"), seg(f"{'prs'[i]}b", f"{'prs'[i]}c"), seg(f"{'prs'[i]}c", f"{'prs'[i]}d"), seg(f"{'prs'[i]}d", f"{'prs'[i]}a", **({"dashed": True} if i else {}))]
    top, bot = 2.1, -0.5
    pts.update({"m1": (0, top), "m2": (w * k, top), "k1": ((w - v) * k, bot), "k2": (w * k, bot)})
    ob += [seg("m1", "m2", str(w), color="accent"), seg("k1", "k2", str(v), color="accent")]
    return P(f"${w}$ см урт цаасан туузнуудыг ${v}$ см давхцуулан нааж нэг урт тууз болгоно. Зурагт $3$ тууз наасныг үзүүлэв. $n$ тууз наахад гарах уртыг см-ээр илэрхийлж хялбарчлаарай.", f"Paper strips ${w}$ cm long are glued into one long strip, each overlapping the next by ${v}$ cm. The picture shows $3$ strips. Write the length made from $n$ strips, in cm, and simplify.",
             LX(w - v, v, "n"), [(LX(w, 0, "n"), "part-missed", ("Давхцсан хэсгийг хасаагүй байна.", "The overlaps were not taken off.")), (LX(w - v, 0, "n"), "count", (f"$n$ тууз дунд $n$ биш, $n - 1$ давхцал гарна.", f"Between $n$ strips there are $n - 1$ overlaps, not $n$.")), (LX(w - v, -v, "n"), "bracket-sign", (f"$-{v}(n - 1)$ хаалтыг нээхэд сүүлийн гишүүн $+{v}$ болно.", f"When $-{v}(n - 1)$ is opened, the last term is $+{v}$."))],
             (f"${w}n - {v}(n - 1) = {w}n - {v}n + {v} = {w-v}n + {v}$.",) * 2, ("$3$ туузанд хэдэн давхцал байна вэ? $n$ туузанд хэд байх вэ?", "How many overlaps are there with $3$ strips? And with $n$ strips?"), [f"Eq(expand({w}*n - {v}*(n-1) - ({w-v}*n+{v})), 0)", f"Eq({w}*3 - {v}*2, {(w-v)*3+v})"], fig=geo_fig(pts, ob, height=140))


@pH.kind("explain", 2, [4, 6, 10])
def _(k):
    s = k * (k - 1) // 2
    r = s % k
    sm = f"n + (n + 1) + \\ldots + (n + {k-1})"
    return P(f"Дараалсан ${k}$ натурал тооны нийлбэрийг {W(k, 'dat')} хуваахад үлдэгдэл хэд гарах вэ?", f"The sum of ${k}$ consecutive natural numbers is divided by ${k}$. What is the remainder?",
             n(r), [(n(0), "test", (f"${k}n$ нь {W(k, 'dat')} хуваагдана, харин нэмж бичсэн тоонуудын нийлбэр хуваагдахгүй.", f"${k}n$ is divisible by ${k}$, but the numbers added to it have a sum that is not.")), (n(s), "halfway", (f"${s}$ нь {W(k, 'abl')} их тул дотор нь ${k}$ бас багтана.", f"${s}$ is greater than ${k}$, so it still contains a ${k}$.")), (n(1), "test", (f"$1 + 2 + \\ldots + {k}$ нийлбэр дээр шалгаарай.", f"Check it on $1 + 2 + \\ldots + {k}$."))],
             (f"${sm} = {k}n + {s}$. ${s} = {k} \\cdot {s//k} + {r}$ тул үлдэгдэл ${r}$.", f"${sm} = {k}n + {s}$. As ${s} = {k} \\cdot {s//k} + {r}$, the remainder is ${r}$."),
             ("Хамгийн бага тоог $n$ гээд нийлбэрийг хялбарчлаарай.", "Call the smallest number $n$ and simplify the sum."), [f"Eq(Mod(Sum(k, (k, 1, {k})).doit(), {k}), {r})", f"Eq(Mod(Sum(k, (k, 8, {k+7})).doit(), {k}), {r})"])


@pH.kind("multi-step", 3, [4, 7, 2])
def _(d):
    v = 99 * d
    return P(f"Гурван оронтой тооны зуутын орны цифр нь нэгжийн орны цифрээс {W(d, 'ins')} их, нэгжийн цифр нь $0$ биш. Энэ тооноос цифрүүдийг нь эсрэг дарааллаар бичсэн тоог хасав. Ялгаврыг олоорой.", f"In a three-digit number the hundreds digit is ${d}$ more than the units digit, and the units digit is not $0$. The number with its digits written in the opposite order is subtracted from it. Find the difference.",
             n(v), [(n(100 * d), "part-missed", ("Нэгжийн орны өөрчлөлтийг орхижээ.", "The change in the units place was left out.")), (n(101 * d), "sign", ("Зуутын орны ялгаварт нэгжийнхийг нэмжээ. Нэгжийн орны ялгавар сөрөг.", "The units were added to the hundreds. The difference in the units place is negative.")), (n(9 * d), "count", ("Хоёр оронтой тооны хувьд ийм гарна. Энд зуутын орон байна.", "That is what a two-digit number would give. Here there is a hundreds place."))],
             (f"$(100a + 10b + c) - (100c + 10b + a) = 99a - 99c = 99(a - c)$. $a - c = {d}$ тул ${v}$.", f"$(100a + 10b + c) - (100c + 10b + a) = 99a - 99c = 99(a - c)$. As $a - c = {d}$, it is ${v}$."),
             ("Цифрүүдийг $a$, $b$, $c$ гээд тоог $100a + 10b + c$ гэж бичээрэй.", "Call the digits $a$, $b$, $c$ and write the number as $100a + 10b + c$."), [f"Eq(expand((100*(c+{d})+10*b+c) - (100*c+10*b+(c+{d}))), {v})"])


@pH.kind("figure", 3, [((1, 0), (0, 3), (0, 1)), ((2, 4), (1, 2), (-1, 3)), ((-1, 3), (2, -5), (-1, 1))])
def _(c, u, v):
    ad = lambda *t: (sum(k * p[0] for k, p in t), sum(k * p[1] for k, p in t))
    G = [[ad((1, c), (1, u)), ad((1, c), (-1, u), (-1, v)), ad((1, c), (1, v))], [ad((1, c), (-1, u), (1, v)), c, ad((1, c), (1, u), (-1, v))], [ad((1, c), (-1, v)), ad((1, c), (1, u), (1, v)), ad((1, c), (-1, u))]]
    t = ad((3, c))
    assert all(ad(*[(1, p) for p in l]) == t for l in [*G, *zip(*G), [G[i][i] for i in range(3)], [G[i][2 - i] for i in range(3)]])
    k = G[2][2]
    sh = lambda i, j: LX(*G[i][j]) if i == 0 or (i, j) == (2, 0) else "?" if (i, j) == (2, 2) else ""
    T = table([sh(0, j) for j in range(3)], [[sh(i, j) for j in range(3)] for i in (1, 2)])
    b = lambda p: f"({lin(*p)})" if p[1] else lin(*p)
    return P(f"Мөр, багана, диагональ бүр дэх гурван илэрхийллийн нийлбэр тэнцүү.{T}«?» нүдэнд байх илэрхийллийг олоорой.", f"The three expressions in every row, column and diagonal have the same sum.{T}Find the expression in the box marked “?”.",
             LX(*k), [(LX(*c), "halfway", ("Энэ нь голын нүдний илэрхийлэл. Нэг алхам үлджээ.", "That is the expression in the middle box. One more step is needed.")), (LX(*t), "halfway", ("Энэ нь мөр бүрийн нийлбэр.", "That is the sum of every line.")), (LX(*G[1][2]), "swapped", ("Энэ нь «?» нүдний яг дээрх нүднийх.", "That belongs in the box right above “?”."))],
             (f"Дээд мөрний нийлбэр ${lin(*t)}$. Нөгөө диагоналиас голын нүд нь ${lin(*c)}$. Тэгвэл «?» нь ${lin(*t)} - {b(G[0][0])} - {b(c)} = {lin(*k)}$.", f"The top row adds up to ${lin(*t)}$. The other diagonal gives ${lin(*c)}$ in the middle. So “?” is ${lin(*t)} - {b(G[0][0])} - {b(c)} = {lin(*k)}$."),
             ("Дээд мөрний нийлбэрийг олоод, голын нүдийг эхэлж бөглөөрэй.", "Find the sum of the top row, then fill in the middle box first."), [f"Eq(expand(3*({c[0]}*x+({c[1]})) - ({G[0][0][0]}*x+({G[0][0][1]})) - ({c[0]}*x+({c[1]})) - ({k[0]}*x+({k[1]}))), 0)", f"Eq(expand({'+'.join(f'({p[0]}*x+({p[1]}))' for p in G[0])} - ({t[0]}*x+({t[1]}))), 0)"])


# ---------------------------------------------------------------- Challenge
pZ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Олон тооцоо хийхээс өмнө товч зам хайгаарай.", "Look for a short way before doing a long calculation."),
          ("Шинэ нөхцөлд илэрхийлэл, зэргийн чанарыг ашиглах.", "Use what you know about expressions and powers in a new situation."),
          ("Тэнцүү илэрхийллүүд ямар ч $x$-д ижил утгатай.", "Equal expressions have the same value for every $x$."))


@pZ.kind("multi-step", 4, [(5, -2, 4), (3, -1, 7), (2, -3, -2)])
def _(p, q, c):
    k = (p + q * p, q * q * c)
    df = f"a \\star b = {p}a - {'' if q == -1 else -q}b"
    cs = str(c) if c > 0 else f"({c})"
    i = lin(p, q * c)
    o = "" if q == -1 else str(-q)
    return P(f"$\\star$ үйлдлийг ${df}$ гэж тодорхойлов. $x \\star (x \\star {cs})$ илэрхийллийг хялбарчлаарай.", f"The operation $\\star$ is defined by ${df}$. Simplify $x \\star (x \\star {cs})$.",
             LX(*k), [(LX(p * (p + q), q * c), "order", (f"{end(f'(x {STAR} x) {STAR} {cs}', c, 'acc')} бодсон байна. Хаалт нь баруун талд.", f"That is $(x \\star x) \\star {cs}$. The bracket is on the right.")), (LX(k[0], -k[1]), "bracket-sign", ("Хасах тэмдгийг хаалт доторх хоёр дахь гишүүнд хэрэглээгүй байна.", "The minus was not applied to the second term in the bracket.")), (LX(p, q * c), "halfway", (f"Энэ нь зөвхөн $x \\star {cs}$.", f"That is only $x \\star {cs}$."))],
             (f"$x \\star {cs} = {i}$. $x \\star ({i}) = {p}x - {o}({i}) = {lin(*k)}$.",) * 2, ("Хаалт доторхыг эхэлж олоод, гарсан илэрхийллийг $b$-ийн оронд бичээрэй.", "Work out the bracket first and put the result in place of $b$."), [f"Eq(expand({p}*x + ({q})*({p}*x + ({q})*({c})) - ({k[0]}*x+({k[1]}))), 0)"])


@pZ.kind("multi-step", 4, [(11, 8), (7, 10), (14, 12)])
def _(a, b):
    t = min(a, b)
    r = 2 ** (a - t) * 5 ** (b - t)
    v = t + len(str(r))
    assert len(str(2 ** a * 5 ** b)) == v
    lf = f"2^{{{a-t}}}" if a > b else f"5^{{{b-t}}}"
    return P(f"$2^{{{a}}} \\cdot 5^{{{b}}}$ үржвэр хэдэн оронтой тоо вэ?", f"How many digits does the number $2^{{{a}}} \\cdot 5^{{{b}}}$ have?",
             n(v), [(n(t), "part-missed", ("Энэ нь зөвхөн төгсгөлийн тэгийн тоо. Өмнөх цифрүүдийг бас тоолно.", "That is only the number of zeros at the end. Count the digits in front of them too.")), (n(a + b), "exp-mult", ("Суурь нь өөр тул илтгэгчийг нэмэхгүй.", "The bases differ, so the exponents are not added.")), (n(t + a + b - 2 * t if t + a + b - 2 * t != v else v + 1), "count", ("Үлдсэн зэргийн утгыг олоод, хэдэн цифртэйг нь тоолоорой.", "Find the value of the power that is left and count its digits."))],
             (f"$2^{{{a}}} \\cdot 5^{{{b}}} = {lf} \\cdot (2 \\cdot 5)^{{{t}}} = {r} \\cdot 10^{{{t}}}$. Үүнийг бичихэд ${r}$, дараа нь ${t}$ тэг болох тул ${v}$ оронтой.", f"$2^{{{a}}} \\cdot 5^{{{b}}} = {lf} \\cdot (2 \\cdot 5)^{{{t}}} = {r} \\cdot 10^{{{t}}}$. It is written as ${r}$ followed by ${t}$ zeros, so it has ${v}$ digits."),
             ("Нэг $2$, нэг $5$-ын үржвэр $10$. Хэдэн ийм хос гарах вэ?", "One $2$ times one $5$ is $10$. How many such pairs are there?"), [f"10**{v-1} <= 2**{a}*5**{b}", f"2**{a}*5**{b} < 10**{v}"])


@pZ.kind("figure", 5, [((5, 1), {1: (1, 2), 5: (2, -5)}, 6), ((4, 3), {4: (3, -1), 6: (-1, 6)}, 2), ((6, -2), {3: (2, 5), 5: (1, -3)}, 1)])
def _(s, kn, z):
    (i, a), (j, b) = kn.items()
    assert len({i % 3, j % 3, z % 3}) == 3
    k = (s[0] - a[0] - b[0], s[1] - a[1] - b[1])
    T = lambda h, w: table([h, *[n(c) for c in range(1, 7)]], [[w, *[LX(*kn[c]) if c in kn else "?" if c == z else "" for c in range(1, 7)]]])
    pl = lambda p: f"({lin(*p)})"
    return P(f"Зургаан нүдэнд илэрхийлэл бичжээ. Дараалсан ямар ч гурван нүдний нийлбэр ${lin(*s)}$ байна.{T('Нүд', 'Утга')}«?» нүдний илэрхийллийг олоорой.", f"An expression is written in each of six boxes. Any three boxes in a row have the sum ${lin(*s)}$.{T('Box', 'Value')}Find the expression in the box marked “?”.",
             LX(*k), [(LX(s[0] - a[0], s[1] - a[1]), "part-missed", (f"Зөвхөн {end(lin(*a), a[1], 'acc')} хасжээ. Гурван нүдний нийлбэр гэдгийг санаарай.", f"Only ${lin(*a)}$ was subtracted. The sum is of three boxes.")), (LX(s[0] - a[0] - b[0], s[1] + a[1] + b[1]), "bracket-sign", ("Илэрхийллийг хасахад тогтмол гишүүний тэмдэг бас өөрчлөгдөнө.", "When an expression is subtracted, its constant term changes sign too.")), (LX(a[0] + b[0], a[1] + b[1]), "halfway", ("Энэ нь өгөгдсөн хоёр илэрхийллийн нийлбэр. Түүнийг нийт нийлбэрээс хасна.", "That is the sum of the two given expressions. Subtract it from the whole."))],
             (f"Хөрш гурвалуудын нийлбэр тэнцүү тул гурван нүдний зайтай хоёр нүд ижил. Иймд «?» нь ${lin(*s)} - {pl(a)} - {pl(b)} = {lin(*k)}$.", f"Neighbouring triples have equal sums, so boxes three places apart are equal. So “?” is ${lin(*s)} - {pl(a)} - {pl(b)} = {lin(*k)}$."),
             ("$1$, $2$, $3$ дугаар нүдний нийлбэрийг $2$, $3$, $4$ дүгээр нүдний нийлбэртэй жишээрэй.", "Compare the sum of boxes $1$, $2$, $3$ with the sum of boxes $2$, $3$, $4$."), [f"Eq(expand(({a[0]}*x+({a[1]})) + ({b[0]}*x+({b[1]})) + ({k[0]}*x+({k[1]})) - ({s[0]}*x+({s[1]}))), 0)"])


@pZ.kind("multi-step", 5, [(5, -3, 4), (2, -3, 5), (4, 1, 3)])
def _(a, b, e):
    v = (a + b) ** e
    return P(f"$({lin(a, b)})^{e}$ илэрхийллийн бүх хаалтыг нээж, төсөөтэй гишүүдийг нэгтгэнэ. Гарах бүх коэффициент ба тогтмол гишүүний нийлбэрийг хаалтыг нээхгүйгээр олоорой.", f"All the brackets in $({lin(a, b)})^{e}$ are opened and like terms are combined. Without doing that, find the sum of all the coefficients and the constant term.",
             n(v), [(n(a ** e + b ** e), "part-missed", ("Зөвхөн эхний ба сүүлийн гишүүнийг авчээ. Дунд нь өөр гишүүд бий.", "Only the first and the last term were taken. There are others in between.")), (n((a + b) * e), "square", (f"Энэ нь ${a+b if a+b > 0 else f'({a+b})'} \\cdot {e}$. Харин зэргийг олно.", f"That is ${a+b if a+b > 0 else f'({a+b})'} \\cdot {e}$. Find the power instead.")), (n(b ** e), "test", ("Энэ нь зөвхөн тогтмол гишүүн, $x = 0$ үеийн утга.", "That is only the constant term, the value at $x = 0$."))],
             (f"$x = 1$ үед $x$-ийн бүх зэрэг $1$ тул утга нь коэффициентүүд ба тогтмол гишүүний нийлбэр болно: $({a} {sg(b)})^{e} = {v}$.", f"At $x = 1$ every power of $x$ is $1$, so the value is the sum of the coefficients and the constant term: $({a} {sg(b)})^{e} = {v}$."),
             ("$x$-ийн ямар утганд $2x^3 - 7x + 4$-ийн утга $2 - 7 + 4$ болох вэ?", "For what $x$ is the value of $2x^3 - 7x + 4$ equal to $2 - 7 + 4$?"), [f"Eq(sum(Poly(({a}*x+({b}))**{e}, x).all_coeffs()), {v})"])


PARTS = [pA, pB, pC, pD, pE, pF, pG, pH, pZ]
