# -*- coding: utf-8 -*-
"""Integrated Math 2 · Polynomials and factoring.

Skill: add, subtract and multiply polynomials and know that the result is again
a polynomial; read a product backwards: a common factor, two numbers with a
given sum and product, a difference of squares, a perfect square, a trinomial
with a leading coefficient other than 1.
What goes wrong: a minus sign reaches only the first term, the middle term of a
square is forgotten, a minus is lost when a common factor is taken out, the two
numbers of the ac-method are put straight into the brackets, a sum of squares is
"factored", the work stops before every factor is prime.
Can do it: write the polynomial hidden in a drawing, a table, a graph or a
story, and choose the form (sum or product) that answers the question.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, big, box_fig, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "polynomials-and-factoring", "im2-pf"
TITLE = ("Олон гишүүнт ба үржигдэхүүнд задлах", "Polynomials & Factoring")
BLURB = ("Олон гишүүнтийн үйлдлүүд ба битүү чанар, хураангуй үржүүлэх, ерөнхий үржигдэхүүн, гурван гишүүнт, онцгой хэлбэрүүд.",
         "Polynomial arithmetic and closure, special products, common factors, trinomials and special forms.")
MASTERY = {
    "skill": ("Олон гишүүнтүүдийг нэмж, хасаж, үржүүлэх, мөн үржвэрийг ухрааж уншин үржигдэхүүнд задлах.",
              "Add, subtract and multiply polynomials, and read a product backwards to factor."),
    "mistakes": [
        ("Хасах тэмдгийг хаалтын зөвхөн эхний гишүүнд хэрэглэх.", "Giving the minus sign only to the first term in the brackets."),
        ("$(a + b)^2$-ыг $a^2 + b^2$ гэж бичиж, $2ab$ гишүүнийг орхих.", "Writing $(a + b)^2$ as $a^2 + b^2$ and losing the term $2ab$."),
        ("Бүлэглэхдээ хасах тэмдгийг гаргаад хаалтан доторх тэмдгийг солихгүй үлдээх.", "Taking out a minus sign in grouping without changing the signs in the brackets."),
        ("Үржвэр нь $ac$, нийлбэр нь $b$ байх хоёр тоог шууд хаалтад бичих.", "Putting the two numbers with product $ac$ and sum $b$ straight into the brackets."),
        ("Квадратуудын нийлбэрийг бүхэл коэффициенттэй хаалтуудад задлахыг оролдох.", "Trying to factor a sum of squares into brackets with integer coefficients."),
        ("Цааш задрах үржигдэхүүн үлдээж зогсох.", "Stopping while a factor can still be factored."),
    ],
    "canDo": ("Зураг, хүснэгт, график, өгүүлбэрт нуугдсан олон гишүүнтийг бичиж, асуултад хариулахад нийлбэр, үржвэр хоёр хэлбэрийн аль нь тохирохыг өөрөө шийднэ.",
              "Write the polynomial hidden in a drawing, a table, a graph or a story, and decide whether the sum or the product answers the question."),
}
WHY.update({
    "minus-first-term": ("Хасах тэмдгийг зөвхөн эхний гишүүнд хэрэглэжээ.", "The minus sign was given only to the first term."),
    "middle-term-lost": ("Дунд гишүүнийг орхижээ. $(a + b)^2 = a^2 + 2ab + b^2$.", "The middle term is lost. $(a + b)^2 = a^2 + 2ab + b^2$."),
    "middle-not-doubled": ("Дунд гишүүнийг $2$ дахин авах ёстой.", "The middle term has to be doubled."),
    "sign": ("Тэмдгийг алджээ. Хаалтыг нээж шалгаарай.", "A sign is wrong. Open the brackets and check."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "half-forgotten": ("$2$-т хуваахаа мартжээ.", "The division by $2$ is missing."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
    "not-finished": ("Гүйцэд задлаагүй. Хаалтан дотор ерөнхий үржигдэхүүн үлджээ.", "This is not finished. There is still a common factor inside the brackets."),
})
ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


# --- helpers ----------------------------------------------------------------
def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def add(p, q, k=1):
    """p + k*q, the constant terms lined up."""
    n_ = max(len(p), len(q))
    p, q = [0] * (n_ - len(p)) + list(p), [0] * (n_ - len(q)) + list(q)
    return [a + k * b for a, b in zip(p, q)]


def pol(c, x="x"):
    """[2, 0, -3] -> 2x^2 - 3."""
    out, d = "", len(c) - 1
    for i, a in enumerate(c):
        a = Q(a)
        if a == 0:
            continue
        e = d - i
        v = "" if e == 0 else x if e == 1 else f"{x}^{{{e}}}" if e > 9 else f"{x}^{e}"
        co = "" if abs(a) == 1 and e else big(abs(a)) if a.q == 1 else rat(abs(a))
        out += ("-" if a < 0 else "") + co + v if not out else (" - " if a < 0 else " + ") + co + v
    return out or "0"


def pm(c, x="x"):
    return f"${pol(c, x)}$"


def sy(c, x="x"):
    d = len(c) - 1
    return "(" + " + ".join(f"({Q(a)})*{x}**{d - i}" for i, a in enumerate(c)) + ")"


def same(a, b):
    return f"Eq(expand({a}), expand({b}))"


def b2(a, b, x="x"):
    return f"({lin(a, b, x)})"


def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def uni(s):
    """A label inside a figure: plain text."""
    return s.replace("^2", "²").replace("^3", "³").replace("-", "−").replace("\\pi", "π")


def ls(xs):
    return "$" + ",\\ ".join(xs) + "$"


def st(rows, head=("Алхам", "Step"), h2=("Үр дүн", "Result")):
    """A table of numbered steps, Mongolian and English."""
    return tuple(table([head[k], h2[k]], [[f"${i + 1}$", r[k] if isinstance(r, tuple) else r] for i, r in enumerate(rows)]) for k in (0, 1))


def rect(i, x, y, w, h, **kw):
    """Four corner points and the polygon of a rectangle."""
    p = {f"{i}a": (x, y), f"{i}b": (x + w, y), f"{i}c": (x + w, y + h), f"{i}d": (x, y + h)}
    return p, polygon(*p, **kw)


X = sp.Symbol("x")


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Олон гишүүнт бол тооны систем", "Polynomials as a number system"),
         ("Олон гишүүнтүүдийг бүхэл тоо шиг нэмж, хасна. Хариуг стандарт хэлбэрт бичнэ.", "Polynomials are added and subtracted like integers. Write answers in standard form."),
         ("Олон гишүүнтийг нэмж, хасаж, аль үйлдэл дахин олон гишүүнт өгөхийг тогтоох.", "Add and subtract polynomials and see which operations give a polynomial again."),
         ("Зөвхөн төсөөтэй гишүүдийг нэгтгэнэ. Хасахдаа хасагдаж буй олон гишүүнтийн гишүүн бүрийн тэмдгийг солино.", "Only like terms are combined. When you subtract, change the sign of every term of the polynomial taken away."))


@A.kind("figure", 1, [((2, -3, 1, 4), (5, 2, -6, 1), "pqdq"), ((1, 4, -2, -5), (-3, 1, 5, 2), "qpqd"), ((-2, 6, 3, -1), (4, -1, -2, 7), "pdqp")])
def _(p, q, hide):
    d = add(p, q, -1)
    s = add(p, q)
    c = lambda row, v: ["?" if h == row else f"${rat(t)}$" for h, t in zip(hide, v)]
    T = table(["", "$x^3$", "$x^2$", "$x$", "$1$"], [["$P$", *c("p", p)], ["$Q$", *c("q", q)], ["$P - Q$", *c("d", d)]])
    badq = [a + (d_ - a if h == "q" else b) for a, b, d_, h in zip(p, q, d, hide)]
    badp = [(d_ - b if h == "p" else a) + b for a, b, d_, h in zip(p, q, d, hide)]
    i = hide.index("p") if "p" in hide else 0
    return P(f"Хүснэгтэд $P(x)$, $Q(x)$ ба $P(x) - Q(x)$ олон гишүүнтийн коэффициентүүдийг бичжээ. Сүүлийн багана нь сул гишүүн. Зарим тоо дутуу байна.{T}$P(x) + Q(x)$ олон гишүүнтийг стандарт хэлбэрт бичээрэй.",
             f"The table holds the coefficients of the polynomials $P(x)$, $Q(x)$ and $P(x) - Q(x)$. The last column is the constant term. Some numbers are missing.{T}Write the polynomial $P(x) + Q(x)$ in standard form.",
             pm(s), [(pm(badp), "sum-for-difference", ("$P$-ийн дутуу тоог олохдоо гурав дахь мөрөөс $Q$-г хасжээ. $P - Q$-гаас $P$ рүү буцахдаа $Q$-г нэмнэ.", "For the missing numbers of $P$ this subtracts $Q$ from the third row. To go back from $P - Q$ to $P$, add $Q$.")),
                     (pm(badq), "sum-for-difference", ("$Q$-гийн дутуу тоог олохдоо $P - Q$-гаас $P$-г хасжээ. Харин $Q = P - (P - Q)$.", "For the missing numbers of $Q$ this subtracts $P$ from $P - Q$. But $Q = P - (P - Q)$.")),
                     (pm(d), "wrong-question", ("Энэ нь ялгавар. Нийлбэрийг асуусан.", "That is the difference. The question asks for the sum.")),
                     (pm([*s[:3], -s[3]]), "sign")],
             (f"Багана бүрийг тусад нь бодно. Жишээ нь {['эхний', 'хоёр дахь', 'гурав дахь', 'сүүлийн'][i]} баганад $P$-ийн тоо ${rat(d[i])} + {rat(q[i]) if q[i] >= 0 else f'({q[i]})'} = {p[i]}$. Ингэвэл $P(x) = {pol(p)}$, $Q(x) = {pol(q)}$ бөгөөд нийлбэр нь {pm(s)}.",
              f"Each column is worked out on its own. In the {['first', 'second', 'third', 'last'][i]} column, for example, the number of $P$ is ${rat(d[i])} + {rat(q[i]) if q[i] >= 0 else f'({q[i]})'} = {p[i]}$. This gives $P(x) = {pol(p)}$ and $Q(x) = {pol(q)}$, and the sum is {pm(s)}."),
             ("Багана бүрд дээд тооноос дунд тоог хасахад доод тоо гарна.", "In every column the top number minus the middle number is the bottom number."),
             [same(f"{sy(p)} - {sy(q)}", sy(d)), same(f"{sy(p)} + {sy(q)}", sy(s))])


CLO = [
    ("гишүүн бүрийнх нь коэффициент эерэг тоо байдаг бүх олон гишүүнт", "all polynomials in which the coefficient of every term is positive", "AC",
     [("AB", ("$(x + 1) - (2x + 1) = -x$. Хасахад сөрөг коэффициент гарч болно.", "$(x + 1) - (2x + 1) = -x$. Subtraction can give a negative coefficient.")), ("ABC", ("Хасах үйлдлийг жишээгээр шалгаарай: бага коэффициентээс их коэффициентийг хасвал юу гарах вэ?", "Test subtraction with an example: what happens when a greater coefficient is taken from a smaller one?")), ("A", ("Үржүүлэхэд эерэг тоонууд үржиж, нэмэгддэг. Энэ үйлдлийг бас шалгаарай.", "In a product positive numbers are multiplied and added. Test that operation too."))],
     ("Эерэг тоонуудын нийлбэр, үржвэр эерэг тул A, C тохирно. Харин $(x + 1) - (2x + 1) = -x$ тул B тохирохгүй.", "Sums and products of positive numbers are positive, so A and C work. But $(x + 1) - (2x + 1) = -x$, so B does not.")),
    ("зэрэг нь $2$-оос ихгүй бүх олон гишүүнт (тоо $0$ ч үүнд багтана)", "all polynomials of degree at most $2$ (the number $0$ is included)", "AB",
     [("ABC", ("$x^2 \\cdot x^2 = x^4$. Үржүүлэхэд зэрэг нь ихэсдэг.", "$x^2 \\cdot x^2 = x^4$. Multiplication raises the degree.")), ("AC", ("$x^2 \\cdot x = x^3$ олонлогоос гарна. Харин хасахад зэрэг ихэсдэггүй.", "$x^2 \\cdot x = x^3$ leaves the set. Subtraction, though, never raises the degree.")), ("A", ("Хасахад зэрэг ихсэх үү? Энэ үйлдлийг бас шалгаарай.", "Can subtraction raise the degree? Test that operation too."))],
     ("Нэмэх, хасахад зэрэг ихэсдэггүй тул A, B тохирно. Харин $x^2 \\cdot x = x^3$ тул C тохирохгүй.", "Adding and subtracting never raise the degree, so A and B work. But $x^2 \\cdot x = x^3$, so C does not.")),
    ("сул гишүүн нь $1$-тэй тэнцүү бүх олон гишүүнт", "all polynomials whose constant term equals $1$", "C",
     [("A", ("$(x + 1) + (x + 1) = 2x + 2$. Сул гишүүн нь $2$ болжээ.", "$(x + 1) + (x + 1) = 2x + 2$. The constant term has become $2$.")), ("ABC", ("$(x + 1) + (x + 1)$ нийлбэрийн сул гишүүнийг хараарай.", "Look at the constant term of $(x + 1) + (x + 1)$.")), ("AB", ("Нэмэхэд сул гишүүн $2$, хасахад $0$ болно.", "The constant term becomes $2$ after adding and $0$ after subtracting."))],
     ("Нэмэхэд сул гишүүн $1 + 1 = 2$, хасахад $1 - 1 = 0$, үржүүлэхэд $1 \\cdot 1 = 1$ болно. Зөвхөн C тохирно.", "The constant term is $1 + 1 = 2$ after adding, $1 - 1 = 0$ after subtracting and $1 \\cdot 1 = 1$ after multiplying. Only C works.")),
]


@A.kind("recall", 2, [0, 1, 2])
def _(i):
    mn, en, ans, wr, why = CLO[i]
    L = lambda s: ", ".join(s)
    return P(f"$S$ бол {mn} багтсан олонлог. $S$-ийн дурын хоёр гишүүнд үйлдэл хийхэд үр дүн нь үргэлж $S$-д байвал $S$ тэр үйлдлийн хувьд битүү гэнэ. Үйлдлүүдийг A нэмэх, B хасах, C үржүүлэх гэж үсэглэв. $S$ битүү байх бүх үйлдлийн үсгийг бичээрэй.",
             f"$S$ is the set of {en}. The set $S$ is closed under an operation if the result for any two members of $S$ is always in $S$ again. The operations are lettered: A addition, B subtraction, C multiplication. Write the letters of all the operations under which $S$ is closed.",
             (L(ans), L(ans)), [((L(w), L(w)), "closure", t) for w, t in wr], why,
             ("Үйлдэл бүрд үр дүн нь $S$-ээс гарах жишээ олохыг оролдоорой.", "For each operation try to find an example that leaves $S$."), None)


@A.kind("reverse", 2, [(8, 5, 6, 2, 2), (9, 7, 9, 3, 2), (12, 6, 4, 4, 1)])
def _(a, p, b, c, q):
    D = p - q
    ok = [m for m in range(0, 15) if m >= q and (sp.degree(sp.expand((a * X ** p - b * X ** m) / (c * X ** q)), X) if a * X ** p - b * X ** m != 0 else -1) == D]
    k = len(ok)
    lo = [m for m in range(0, 15) if m not in ok and m < q]
    assert ok == list(range(q, p + (a != b)))
    den = pol([c] + [0] * q)
    qn = pol([Q(a, c)] + [0] * D)
    top = (f"$n = {p}$ үед хоёр гишүүн төсөөтэй: хүртвэр ${pol([a - b] + [0] * p)}$, ногдвор ${pol([Q(a - b, c)] + [0] * D)}$ болно. Ногдворын зэрэг мөн ${D}$.", f"For $n = {p}$ the two terms are alike: the numerator is ${pol([a - b] + [0] * p)}$ and the quotient is ${pol([Q(a - b, c)] + [0] * D)}$. The degree of the quotient is still ${D}$.") if a != b else (f"$n = {p}$ үед хоёр гишүүн бүрэн хорогдож $0$ үлдэнэ.", f"For $n = {p}$ the two terms cancel and leave $0$.")
    return P(f"$n$ нь сөрөг биш бүхэл тоо. $\\frac{{{pol([a] + [0]*p)} - {b}x^n}}{{{den}}}$ ногдвор нь зэрэг нь ${D}$ байх олон гишүүнт байжээ. Ийм $n$ хэдэн ширхэг байх вэ?",
             f"$n$ is a non-negative integer. The quotient $\\frac{{{pol([a] + [0]*p)} - {b}x^n}}{{{den}}}$ is a polynomial of degree ${D}$. How many such numbers $n$ are there?",
             n(k), [(n(k - 1) if a != b else n(k + 1), "like-terms", top),
                    (n(k + q), "closure", (f"$n < {q}$ үед хуваахад сөрөг илтгэгч гарна. Тийм илэрхийлэл олон гишүүнт биш.", f"For $n < {q}$ the division gives a negative exponent. That is not a polynomial.")),
                    (n(k - 2), "arith", ("Захын утгуудыг орхижээ. Хамгийн бага, хамгийн их $n$-ийг тусад нь шалгаарай.", "The values at the ends are missing. Test the least and the greatest $n$ separately.")),
                    (n(p + 5), "closure", (f"$n > {p}$ үед зэрэг нь {W(D, 'abl')} их болно.", f"For $n > {p}$ the degree is greater than ${D}$."))],
             (f"Ногдвор нь ${qn} - {rat(Q(b, c)) if b != c else ''}x^{{n - {q}}}$. Олон гишүүнт байхын тулд $n \\ge {q}$, зэрэг нь ${D}$ байхын тулд $n \\le {p}$ байна. {top[0]} Иймд $n = {ok[0]},\\ \\ldots,\\ {ok[-1]}$, нийт ${k}$.",
              f"The quotient is ${qn} - {rat(Q(b, c)) if b != c else ''}x^{{n - {q}}}$. To be a polynomial it needs $n \\ge {q}$, and for degree ${D}$ it needs $n \\le {p}$. {top[1]} So $n = {ok[0]},\\ \\ldots,\\ {ok[-1]}$, which is ${k}$ numbers."),
             ("Гишүүн бүрийг тусад нь хуваагаад $x$-ийн илтгэгчийг хараарай.", "Divide each term separately and look at the exponent of $x$."),
             [f"Eq({len(ok)}, {k})", f"Eq({ok[-1] - ok[0] + 1}, {k})"])


@A.kind("figure", 2, [((1, -3, 1), (2, 1, -2)), ((-1, 2, 5), (1, -1, 8)), ((2, -5, 3), (3, -1, -1))])
def _(a, b):
    c = add([2 * t for t in b], a, -1)
    d = add(b, a, -1)
    assert all(sum(t * Q(v, 4) ** (2 - i) for i, t in enumerate(d)) > 0 for v in range(4, 200))
    pts = {"L": (-1, 0), "R": (11, 0), "A": (1, 0), "B": (5, 0), "C": (9, 0), "a_": (1, -1.0), "b_": (5, -1.0)}
    fig = geo_fig(pts, [seg("L", "A"), seg("A", "B", ticks=1), seg("B", "C", ticks=1), seg("C", "R"), note("a_", uni(pol(a))), note("b_", uni(pol(b)))], show="ABC", height=110)
    bad = [2 * b[0] - a[0], 2 * b[1] + a[1], 2 * b[2] + a[2]]
    return P("Тоон шулуун дээр $B$ нь $AC$ хэрчмийн дундаж цэг. $A$, $B$ цэгийн координатыг зурагт бичжээ, $x \\ge 1$. $C$ цэгийн координатыг стандарт хэлбэрийн олон гишүүнтээр бичээрэй.",
             "On the number line $B$ is the midpoint of $AC$. The coordinates of $A$ and $B$ are written in the figure, and $x \\ge 1$. Write the coordinate of $C$ as a polynomial in standard form.",
             pm(c), [(pm(bad), "minus-first-term"), (pm(d), "halfway", ("Энэ нь $AB$ хэрчмийн урт. $B$-ээс цааш ийм урт явна.", "That is the length of $AB$. Go that far on from $B$.")),
                     (pm(add(a, b)), "wrong-operation", ("Хоёр координатыг нэмжээ. $B$ нь $A$ ба $C$-ийн дундаж.", "The two coordinates were added. $B$ is the mean of $A$ and $C$.")), (pm(add(d, a, 1)), "halfway")],
             (f"$AB = ({pol(b)}) - ({pol(a)}) = {pol(d)}$. $BC$ мөн ийм урттай тул $C$-ийн координат $({pol(b)}) + ({pol(d)}) = {pol(c)}$.",
              f"$AB = ({pol(b)}) - ({pol(a)}) = {pol(d)}$. $BC$ has the same length, so the coordinate of $C$ is $({pol(b)}) + ({pol(d)}) = {pol(c)}$."),
             ("$AB$ хэрчмийн уртыг эхлээд олоорой.", "First find the length of $AB$."),
             [same(f"({sy(a)} + {sy(c)})/2", sy(b))], fig=fig)


@A.kind("multi-step", 3, [((6, -5, 1), (2, 3, -4), -3), ((4, 1, -3), (-2, 3, 4), 2), ((-5, 2, 8), (1, -4, 3), 5)])
def _(p, q, a):
    r = add(p, q, a)
    assert r[0] == 0 and r[1] != 0
    r = r[1:]
    pa = f"({a})" if a < 0 else str(a)
    return P(f"$P(x) = {pol(p)}$, $Q(x) = {pol(q)}$ ба $a$ нь тоо. $P(x) + a \\cdot Q(x)$ олон гишүүнтийн зэрэг $1$ байв. Энэ олон гишүүнтийг бичээрэй.",
             f"$P(x) = {pol(p)}$, $Q(x) = {pol(q)}$ and $a$ is a number. The polynomial $P(x) + a \\cdot Q(x)$ has degree $1$. Write this polynomial.",
             pm(r), [(pm([p[1], p[2]]), "distribute-first-term-only", ("$Q$-гийн зөвхөн эхний гишүүнийг $a$-аар үржүүлжээ.", "Only the first term of $Q$ was multiplied by $a$.")),
                     (pm([r[0], p[2] + q[2]]), "distribute-first-term-only", ("$Q$-гийн сул гишүүнийг $a$-аар үржүүлээгүй байна.", "The constant term of $Q$ was not multiplied by $a$.")),
                     (pm([p[1] - a * q[1], p[2] - a * q[2]]), "sign", ("Сүүлийн хоёр гишүүнд $a$-ийн тэмдгийг эсрэгээр авчээ.", "In the last two terms $a$ was taken with the opposite sign.")), (n(a), "halfway", ("Энэ нь $a$. Олон гишүүнтийг бичнэ.", "That is $a$. Write the polynomial."))],
             (f"$x^2$ гишүүн хорогдох ёстой: ${p[0]} {'+' if q[0] > 0 else '-'} {'' if abs(q[0]) == 1 else abs(q[0])}a = 0$, эндээс $a = {a}$. Тэгвэл $({pol(p)}) + {pa} \\cdot ({pol(q)}) = {pol(r)}$.",
              f"The $x^2$ terms must cancel: ${p[0]} {'+' if q[0] > 0 else '-'} {'' if abs(q[0]) == 1 else abs(q[0])}a = 0$, so $a = {a}$. Then $({pol(p)}) + {pa} \\cdot ({pol(q)}) = {pol(r)}$."),
             ("Зэрэг $1$ байхын тулд аль гишүүн алга болох ёстой вэ?", "Which term has to disappear for the degree to be $1$?"),
             [same(f"{sy(p)} + ({a})*{sy(q)}", sy(r))])


@A.kind("figure", 2, [((1, 4, 70), 6), ((2, -1, 60), 6), ((-1, 3, 80), 8)])
def _(e, hi):
    r = add([180], e, -1)
    assert all(0 < sum(t * Q(v, 4) ** (2 - i) for i, t in enumerate(e)) < 180 for v in range(0, 4 * hi + 1))
    t = math.radians(65)
    pts = {"A": (0, 3), "B": (8, 3), "C": (0, 0), "D": (8, 0), "M": (3 + 3 / math.tan(t), 3), "N": (3, 0)}
    pts["U"], pts["V"] = (pts["M"][0] + 1.2 / math.tan(t), 4.2), (3 - 1.2 / math.tan(t), -1.2)
    # the angles between the lines, on the right of the transversal: at N 65°, at M 115°
    pts["n_"], pts["m_"] = (6.1, .6), (5.5, 2.0)
    objs = [seg("A", "B", arrows=1), seg("C", "D", arrows=1), seg("V", "U"), {"kind": "angle", "at": "N", "from": "D", "to": "U"}, {"kind": "angle", "at": "M", "from": "V", "to": "B"}, note("n_", f"({uni(pol(e))})°"), note("m_", "?")]
    fig = geo_fig(pts, objs, height=170)
    q180 = [-e[0], e[1], 180 + e[2]]
    return P(f"Зурагт хоёр параллель шулууныг гурав дахь шулуун огтолжээ. Нэг өнцгийн хэмжээг градусаар бичсэн, $0 \\le x \\le {hi}$. «?» өнцгийг градусаар илэрхийлсэн олон гишүүнтийг стандарт хэлбэрт бичээрэй. Зураг масштабгүй.",
             f"In the figure two parallel lines are cut by a third line. One angle is given in degrees, and $0 \\le x \\le {hi}$. Write the angle marked “?”, in degrees, as a polynomial in standard form. Not to scale.",
             pm(r), [(pm(e), "angle-pair", ("Эдгээр өнцөг тэнцүү биш. Хоёулаа параллель шулуунуудын хооронд, огтлогчийн нэг талд байна.", "These angles are not equal. Both lie between the parallel lines on the same side of the third line.")),
                     (pm(q180), "minus-first-term"), (pm(add([90], e, -1)), "angle-pair", ("Хоёр өнцгийн нийлбэр $90°$ биш, $180°$ байна.", "The two angles add up to $180°$, not $90°$.")), (pm(add([360], e, -1)), "angle-pair", ("Нийлбэр нь $360°$ биш, $180°$.", "The sum is $180°$, not $360°$."))],
             (f"Нэг талын дотоод өнцгүүдийн нийлбэр $180°$. $180 - ({pol(e)}) = {pol(r)}$.", f"The two interior angles on the same side add up to $180°$. $180 - ({pol(e)}) = {pol(r)}$."),
             ("Хоёр өнцөг параллель шулуунуудын хооронд, огтлогчийн нэг талд байна.", "The two angles lie between the parallel lines, on the same side of the third line."),
             [same(f"{sy(r)} + {sy(e)}", "180")], fig=fig)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гишүүн бүрийг гишүүн бүрээр", "Every term by every term"),
         ("Нэгтгэхийн өмнө хэдэн үржвэр гарах ёстойг тоолоорой.", "Count how many products there must be before you combine."),
         ("Зураг, хүснэгт, графикаас гарсан олон гишүүнтүүдийг үржүүлж, хариуг шалгах.", "Multiply polynomials that come from drawings, tables and graphs, and check the result."),
         ("Нэг хаалтын гишүүн бүрийг нөгөө хаалтын гишүүн бүрээр үржүүлнэ. Үржвэрийн зэрэг нь зэргүүдийн нийлбэр.", "Multiply every term of one bracket by every term of the other. The degree of a product is the sum of the degrees."))

CHAIN = [(lambda i: i, 50, "(x + 1)(x^2 + 1)(x^3 + 1)(x^4 + 1) \\cdots"), (lambda i: 2 * i - 1, 60, "(x + 1)(x^3 + 1)(x^5 + 1)(x^7 + 1) \\cdots"), (lambda i: 2 * i, 70, "(x^2 + 1)(x^4 + 1)(x^6 + 1)(x^8 + 1) \\cdots")]


@B.kind("multi-step", 2, [0, 1, 2])
def _(j):
    e, N, s = CHAIN[j]
    T = lambda m: sum(e(i) for i in range(1, m + 1))
    k = next(m for m in range(1, 99) if T(m) > N)
    one = next(m for m in range(1, 99) if e(m) > N)
    return P(f"${s}$ үржвэрт хаалтын илтгэгчид нэг ижил зүй тогтлоор үргэлжилнэ. Үржвэрийн зэрэг {W(N, 'abl')} их байхын тулд хамгийн багадаа хэдэн хаалт авах вэ?",
             f"In the product ${s}$ the exponents in the brackets go on in the same pattern. What is the least number of brackets for which the degree of the product is greater than ${N}$?",
             n(k), [(n(k - 1), "arith", (f"Тэгвэл зэрэг нь ${T(k-1)}$. Энэ нь ${N}$ тооноос их биш.", f"Then the degree is ${T(k-1)}$, which is not greater than ${N}$.")), (n(k + 1), "not-least", (f"Нэг хаалтаар цөөн авахад л хангалттай: зэрэг нь ${T(k)}$.", f"One bracket fewer is already enough: the degree is ${T(k)}$.")),
                    (n(one), "last-degree-only", ("Зөвхөн сүүлийн хаалтын зэргийг авчээ. Үржүүлэхэд бүх зэрэг нэмэгдэнэ.", "That uses only the degree of the last bracket. In a product all the degrees are added."))],
             (f"Үржвэрийн зэрэг нь зэргүүдийн нийлбэр. ${k-1}$ хаалтад ${' + '.join(str(e(i)) for i in range(1, 4))} + \\ldots + {e(k-1)} = {T(k-1)}$, ${k}$ хаалтад ${T(k-1)} + {e(k)} = {T(k)} > {N}$.",
              f"The degree of a product is the sum of the degrees. For ${k-1}$ brackets it is ${' + '.join(str(e(i)) for i in range(1, 4))} + \\ldots + {e(k-1)} = {T(k-1)}$, and for ${k}$ brackets ${T(k-1)} + {e(k)} = {T(k)} > {N}$."),
             ("Үржүүлэхэд тэргүүлэх гишүүдийн илтгэгч нэмэгдэнэ.", "When you multiply, the exponents of the leading terms are added."),
             [f"{T(k)} > {N}", f"{T(k-1)} <= {N}", f"Eq({'+'.join(str(e(i)) for i in range(1, k + 1))}, {T(k)})"])


def cells(j, m):
    if j == 0:  # (m+1) by (m+2) without a corner
        return [(a, b) for a in range(m + 2) for b in range(m + 1) if (a, b) != (m + 1, m)]
    if j == 1:  # m rows of m+2 and two tiles on top
        return [(a, b) for a in range(m + 2) for b in range(m)] + [(0, m), (1, m)]
    return [(a, b) for a in range(2 * m + 1) for b in range(m + 2) if (a, b) not in ((0, 0), (2 * m, 0), (0, m + 1), (2 * m, m + 1))]


@B.kind("figure", 2, [(0, (1, 3, 1), "(n + 2)(n + 1) - 1", (1, 3, 2), (1, 2, 1)), (1, (1, 2, 2), "n(n + 2) + 2", (1, 2, 0), (1, 1, 2)), (2, (2, 5, -2), "(2n + 1)(n + 2) - 4", (2, 5, 2), (2, 4, -2))])
def _(j, r, w, full, slip):
    for m in range(1, 9):
        assert len(set(cells(j, m))) == len(cells(j, m)) == r[0] * m * m + r[1] * m + r[2]
    pts, objs, ox = {}, [], 0
    for m in (1, 2, 3):
        for i, (a, b) in enumerate(cells(j, m)):
            p, o = rect(f"t{m}_{i}", ox + a, b, 1, 1, fill=True)
            pts |= p
            objs.append(o)
        wd = max(a for a, _ in cells(j, m)) + 1
        pts[f"c{m}"] = (ox + wd / 2, -1.0 if j != 2 else -1.2)
        objs.append(note(f"c{m}", str(m)))
        ox += wd + 1.6
    N = [len(cells(j, m)) for m in (1, 2, 3)]
    how = [("баруун дээд буланд нэг хавтан дутсан, $n + 2$ урт, $n + 1$ өндөр тэгш өнцөгт", "a rectangle $n + 2$ long and $n + 1$ high with one tile missing at the top right"),
           ("$n + 2$ урт, $n$ өндөр тэгш өнцөгт дээр хоёр хавтан нэмсэн", "a rectangle $n + 2$ long and $n$ high with two extra tiles on top"),
           ("дөрвөн буланг нь авсан, $2n + 1$ урт, $n + 2$ өндөр тэгш өнцөгт", "a rectangle $2n + 1$ long and $n + 2$ high without its four corners")][j]
    return P("Зурагт хавтангаар эвлүүлсэн эхний гурван дүрсийг дугаартай нь үзүүлэв. Дараагийн дүрсүүд ижил зарчмаар томорно. $n$ дугаартай дүрст хэдэн хавтан байхыг $n$-ийн олон гишүүнтээр, стандарт хэлбэрт бичээрэй.",
             "The figure shows the first three shapes made of tiles, with their numbers. The next shapes grow in the same way. Write the number of tiles in shape number $n$ as a polynomial in $n$, in standard form.",
             pm(r, "n"), [(pm(full, "n"), "correction-forgotten", ("Бүтэн тэгш өнцөгтийн хавтанг тоолжээ. Дутуу эсвэл илүү хавтанг тооцоорой.", "That counts the tiles of the whole rectangle. Allow for the missing or extra tiles.")),
                          (pm(slip, "n"), "cross-terms", (f"Дунд гишүүн буруу. $n = 2$ үед хавтангийн тоо {W(N[1], 'com')} таарах эсэхийг шалгаарай.", f"The middle term is wrong. Check $n = 2$ against the ${N[1]}$ tiles in the figure.")),
                          (pm([N[1] - N[0], 2 * N[0] - N[1]], "n"), "linear-pattern", (f"Эхний хоёр дүрсэд таарна, харин $n = 3$ үед {W(N[2], 'acc')} өгөхгүй. Өсөлт нь тогтмол биш.", f"That fits the first two shapes but does not give ${N[2]}$ for $n = 3$. The growth is not constant."))],
             (f"$n$ дугаартай дүрс нь {how[0]}. Иймд ${w} = {pol(r, 'n')}$. Шалгавал $n = 1, 2, 3$ үед ${N[0]}$, ${N[1]}$, ${N[2]}$ гарна.",
              f"Shape number $n$ is {how[1]}. So there are ${w} = {pol(r, 'n')}$ tiles. Check: $n = 1, 2, 3$ gives ${N[0]}$, ${N[1]}$, ${N[2]}$."),
             ("Дүрсийг тэгш өнцөгт болгож гүйцээгээд талуудыг нь $n$-ээр илэрхийлээрэй.", "See the shape as part of a rectangle and write its sides in terms of $n$."),
             [same(w.replace(")(", ")*(").replace("n(", "n*(").replace("2n", "2*n"), sy(r, "n")), *[f"Eq({r[0]}*{m}**2 + ({r[1]})*{m} + ({r[2]}), {len(cells(j, m))})" for m in (1, 2, 3)]], fig=geo_fig(pts, objs, height=140))


@B.kind("figure", 3, [(6, 4), (8, 2), (10, 4)])
def _(b, c):
    # rectangle x+b by x+c, triangle from the bottom left corner to (x+b, x) and (x, x+c)
    r = [Q(b + c, 2), Q(b * c, 2)]
    full = mul([1, b], [1, c])
    v = 6.0
    pts = {"A": (0, 0), "B": (v + b, 0), "C": (v + b, v + c), "D": (0, v + c), "E": (v + b, v), "F": (v, v + c)}
    gap = .055 * (v + b)
    pts |= {"e1": (v + b + gap, v / 2), "e2": (v + b + gap, v + c / 2), "f1": (v / 2, v + c + gap), "f2": (v + b / 2, v + c + gap)}
    fig = geo_fig(pts, [polygon("A", "E", "F", fill=True), seg("A", "B"), seg("B", "E"), seg("E", "C"), seg("C", "F"), seg("F", "D"), seg("D", "A"), note("e1", "x"), note("e2", c), note("f1", "x"), note("f2", b)], show=("E", "F"), height=190)
    for p in fig["geo"]["points"]:
        p["label"] = ""
    three = [Q(1, 2) * t for t in add(add([1, b, 0], [1, c, 0]), [b * c])]
    assert add(full, three, -1)[1:] == r
    return P("Зурагт тэгш өнцөгтийн дотор гурвалжныг будсан. Тэгш өнцөгтийн баруун ба дээд талыг гурвалжны оройнууд хоёр хэсэгт хуваана, уртуудыг см-ээр бичсэн. Будсан гурвалжны талбайг (см²) $x$-ээр илэрхийлж, стандарт хэлбэрт бичээрэй.",
             "In the figure a triangle is shaded inside a rectangle. Its vertices cut the right side and the top side into two parts, with lengths in centimetres. Write the area of the shaded triangle (cm²) in terms of $x$, in standard form.",
             pm(r), [(pm([2 * t for t in r]), "half-forgotten", ("Захын гурван гурвалжны талбайг олохдоо $2$-т хуваасан эсэхээ шалгаарай. Энэ хариу хоёр дахин их.", "Check that the areas were divided by $2$. This answer is twice too large.")),
                     (pm([Q(t, 2) for t in full]), "guess-half", ("Тэгш өнцөгтийн яг хагас гэж үзжээ. Будаагүй гурван гурвалжныг хасаарай.", "This takes exactly half of the rectangle. Subtract the three white triangles.")),
                     (pm(add(full, [Q(1, 2) * t for t in add([1, b, 0], [1, c, 0])], -1)), "part-forgotten", ("Баруун дээд булангийн гурвалжныг хасаагүй байна.", "The triangle in the top right corner was not subtracted.")),
                     (pm(three), "wrong-part", ("Энэ нь будаагүй гурван гурвалжны нийт талбай.", "That is the total area of the three white triangles."))],
             (f"Тэгш өнцөгтийн талбай $(x + {b})(x + {c}) = {pol(full)}$. Будаагүй гурвалжнууд: $\\frac{{x(x + {b})}}{{2}}$, $\\frac{{x(x + {c})}}{{2}}$, $\\frac{{{b} \\cdot {c}}}{{2}}$, нийлбэр нь ${pol(three)}$. Хасвал ${pol(r)}$.",
              f"The rectangle has area $(x + {b})(x + {c}) = {pol(full)}$. The white triangles are $\\frac{{x(x + {b})}}{{2}}$, $\\frac{{x(x + {c})}}{{2}}$ and $\\frac{{{b} \\cdot {c}}}{{2}}$, together ${pol(three)}$. The difference is ${pol(r)}$."),
             ("Тэгш өнцөгтийн талбайгаас будаагүй гурван тэгш өнцөгт гурвалжныг хасаарай.", "Subtract the three white right triangles from the rectangle."),
             [same(f"(x+{b})*(x+{c}) - x*(x+{b})/2 - x*(x+{c})/2 - {b*c}/2", sy(r)), *[f"Eq({abs((t + b) * (t + c) - t * t)}, 2*({r[0]}*{t} + {r[1]}))" for t in (1, 4)]], fig=fig)


@B.kind("modelling", 2, [((2, 10), (-1, 21)), ((3, 12), (-2, 30)), ((1, 15), (-1, 25))])
def _(s, p):
    f = lambda c, i: c[0] * i + c[1]
    r = mul(s, p)
    T = lambda a: table([a[0], *[f"${i}$" for i in range(1, 5)]], [[a[1], *[f"${f(s, i)}$" for i in range(1, 5)]], [a[2], *[f"${f(p, i)}$" for i in range(1, 5)]]])
    off = mul([s[0], f(s, 1)], [p[0], f(p, 1)])
    return P(f"Танхимын эхний дөрвөн эгнээний суудал ба тасалбарын үнийг хүснэгтэд өгөв. Хоёулаа цаашдаа мөн жигд өөрчлөгдөнө.{T(('Эгнээ', 'Суудал', 'Үнэ, мянган ₮'))}$n$-р эгнээ бүрэн дүүрэхэд орох орлогыг (мянган ₮) $n$-ийн олон гишүүнтээр, стандарт хэлбэрт бичээрэй.",
             f"The table gives the seats and the ticket price for the first four rows of a hall. Both go on changing evenly.{T(('Row', 'Seats', 'Price, thousand ₮'))}Write the income from a full row number $n$, in thousand ₮, as a polynomial in $n$, in standard form.",
             pm(r, "n"), [(pm(off, "n"), "off-by-one", (f"$n = 1$ үед ${f(s, 1)}$ суудал гарах ёстой. ${f(s, 1)}$ дээр ${s[0] if s[0] > 1 else ''}n$ биш, ${s[0] if s[0] > 1 else ''}(n - 1)$ нэмнэ.", f"For $n = 1$ there must be ${f(s, 1)}$ seats. Add ${s[0] if s[0] > 1 else ''}(n - 1)$ to ${f(s, 1)}$, not ${s[0] if s[0] > 1 else ''}n$.")),
                          (pm([r[0], 0, r[2]], "n"), "cross-terms", ("Дундах хоёр үржвэрийг орхижээ.", "The two middle products are missing.")), (pm(add(s, p), "n"), "wrong-operation", ("Суудлын тоо ба үнийг нэмжээ. Орлогод үржүүлнэ.", "The seats and the price were added. For the income they are multiplied.")),
                          (pm([r[0], -r[1], r[2]], "n"), "sign")],
             (f"Суудал ${pol(s, 'n')}$, үнэ ${pol(p, 'n')}$. Орлого $({pol(s, 'n')})({pol(p, 'n')}) = {pol(r, 'n')}$. $n = 1$ үед ${f(s, 1)} \\cdot {f(p, 1)} = {f(s, 1) * f(p, 1)}$, томьёогоор ч мөн адил.",
              f"The seats are ${pol(s, 'n')}$ and the price is ${pol(p, 'n')}$. The income is $({pol(s, 'n')})({pol(p, 'n')}) = {pol(r, 'n')}$. For $n = 1$ this is ${f(s, 1)} \\cdot {f(p, 1)} = {f(s, 1) * f(p, 1)}$, and the formula agrees."),
             ("Мөр бүр арифметик прогресс. $n$-р гишүүнийг нь бичээрэй.", "Each row of the table is an arithmetic sequence. Write the term with number $n$."),
             [same(f"{sy(s, 'n')}*{sy(p, 'n')}", sy(r, "n")), *[f"Eq({f(s, i)}*{f(p, i)}, {r[0]}*{i}**2 + ({r[1]})*{i} + ({r[2]}))" for i in (1, 4)]])


@B.kind("explain", 2, [((2, -3), (1, 4, -1), [(2, 5, -14, 3), (2, 11, -14, -3), (2, 5, -10, 3), (2, -5, -4, 3)]), ((1, 2), (3, -1, -4), [(3, 5, -6, -8), (3, -2, -4, -8), (3, 5, -8, -6), (3, 7, -6, -8)]), ((3, -2), (2, -1, 5), [(6, -7, 13, -10), (6, -7, 17, -10), (6, 1, 9, -10), (6, -1, 17, -10)])])
def _(p, q, A4):
    r = mul(p, q)
    v = sum(r)
    ok = [c for c, a in zip("ABCD", A4) if sum(a) == v]
    right = [c for c, a in zip("ABCD", A4) if list(a) == r]
    assert len(right) == 1 and right[0] in ok and 1 < len(ok) < 4
    no = [c for c in "ABCD" if c not in ok]
    T = lambda a, b: table([a, b], [[f"${c}$", pm(t)] for c, t in zip("ABCD", A4)])
    return P(f"Дөрвөн сурагч $({lin(*p)})({pol(q)})$ үржвэрийн хаалтыг нээв.{T('Сурагч', 'Хариу')}Багш хариуг зөвхөн $x = 1$ үед шалгав. Энэ шалгалтад буруу нь илрээгүй бүх хариуны үсгийг бичээрэй.",
             f"Four students opened the brackets in $({lin(*p)})({pol(q)})$.{T('Student', 'Answer')}The teacher checked the answers only at $x = 1$. Write the letters of all the answers that this check does not reject.",
             ls(ok), [(ls(right), "check-is-not-proof", ("Энэ бол цорын ганц зөв хариу. Гэхдээ буруу хариу ч $x = 1$ үед таарч болно.", "That is the only right answer. But a wrong answer can also fit at $x = 1$.")), (ls(no), "opposite", ("Энэ нь шалгалтад няцаагдана. Няцаагдахгүй хариуг асуусан.", "The check rejects what is written here. The question asks for the answers that pass.")),
                      (ls("ABCD"), "check-is-not-proof", (f"$x = 1$ үед ${v}$ өгөхгүй хариу бий.", f"Not every answer gives ${v}$ at $x = 1$."))],
             (f"$x = 1$ үед үржвэр ${sum(p)} \\cdot {par(sum(q))} = {v}$. Хариу бүрийн коэффициентүүдийн нийлбэр: " + ", ".join(f"${c}$: ${sum(a)}$" for c, a in zip("ABCD", A4)) + f". Няцаагдахгүй нь {ls(ok)}, гэвч үнэхээр зөв нь зөвхөн ${right[0]}$.",
              f"At $x = 1$ the product is ${sum(p)} \\cdot {par(sum(q))} = {v}$. The sums of the coefficients of the answers: " + ", ".join(f"${c}$: ${sum(a)}$" for c, a in zip("ABCD", A4)) + f". The check passes {ls(ok)}, although only ${right[0]}$ is really right."),
             ("$x = 1$ үед олон гишүүнтийн утга нь коэффициентүүдийн нийлбэр.", "At $x = 1$ the value of a polynomial is the sum of its coefficients."),
             [*[f"Eq({sum(a)}, {v})" if c in ok else f"Ne({sum(a)}, {v})" for c, a in zip("ABCD", A4)], same(f"{sy(p)}*{sy(q)}", sy(A4["ABCD".index(right[0])]))])


@B.kind("reverse", 3, [(3, -2), (2, 3), (5, -3)])
def _(p, q):
    a = -q
    b = -(a * q) - p
    full = mul([1, a, p], [1, q, b])
    assert full[1] == full[2] == 0
    qx = pol([1, q, 0])
    qt = f"({q}x)" if q < 0 else f"{q}x"
    w = lambda s, t: f"$({s},\\ {t})$"
    return P(f"$(x^2 + ax + {p})({qx} + b)$ үржвэрийг стандарт хэлбэрт бичихэд $x^3$ ба $x^2$ агуулсан гишүүн гарсангүй. $(a,\\ b)$ хосыг олоорой.",
             f"When the product $(x^2 + ax + {p})({qx} + b)$ is written in standard form, there is no term with $x^3$ and no term with $x^2$. Find the pair $(a,\\ b)$.",
             w(a, b), [(w(a, -p), "cross-terms", (f"$x^2$ гишүүн гурван үржвэрээс гарна: $ax \\cdot {qt}$-ийг орхижээ.", f"The $x^2$ term comes from three products: $ax \\cdot {qt}$ is left out.")), (w(-a, b), "sign", ("$x^3$-ийн коэффициентийг дахин бичээрэй: $a$-ийн тэмдэг буруу.", "Write the coefficient of $x^3$ again: the sign of $a$ is wrong.")), (w(a, -b), "sign", ("$b$-ийн тэмдэг буруу. $x^2$-ийн коэффициентийг тэгтэй тэнцүүлээрэй.", "The sign of $b$ is wrong. Set the coefficient of $x^2$ equal to zero.")), (w(a, a * q - p), "sign", ("$b$-г олохдоо $a$ агуулсан гишүүнийг тэмдгийг нь солилгүй шилжүүлжээ.", "The term with $a$ was moved across without changing its sign."))],
             (f"$x^3$-ийн коэффициент: ${q} + a = 0$, эндээс $a = {a}$. $x^2$-ийн коэффициент: $b + a \\cdot {par(q)} + {p} = b - {a * a} + {p} = 0$, эндээс $b = {b}$.",
              f"The coefficient of $x^3$: ${q} + a = 0$, so $a = {a}$. The coefficient of $x^2$: $b + a \\cdot {par(q)} + {p} = b - {a * a} + {p} = 0$, so $b = {b}$."),
             ("Бүх үржвэрийг бичих шаардлагагүй. $x^3$ өгөх хоёр үржвэрээс эхлээрэй.", "You do not need every product. Start with the two that give $x^3$."),
             [same(f"(x**2 + ({a})*x + {p})*(x**2 + ({q})*x + ({b}))", sy(full)), f"Eq({full[1]}, 0)", f"Eq({full[2]}, 0)"])


@B.kind("figure", 3, [((-1, 5), (-2, -1), 2, (-6, 6)), ((-2, 4), (-1, -2), 1, (-6, 6)), ((1, 3), (-5, -1), -1, (-6, 6))])
def _(L, A0, x0, ax):
    m, b = L
    r = mul([1, -A0[0]], [m, b - A0[1]])
    y0 = m * x0 + b
    assert x0 > A0[0] and y0 > A0[1]
    lo, hi = A0[0], Q(A0[1] - b, m)
    dom = f"{lo} < x < {rat(hi)}" if m < 0 else f"x > {rat(max(lo, hi))}"
    h = lin(m, b - A0[1])
    c = [(A0[0], A0[1]), (x0, A0[1]), (x0, y0), (A0[0], y0)]
    return P(f"Зурагт $P(x,\\ y)$ цэг $a$ шулуун дээр хөдөлж, ${dom}$ байна. Тэнхлэгүүдтэй параллель талуудтай тэгш өнцөгтийн эсрэг хоёр орой нь $A$ ба $P$. Тэгш өнцөгтийн талбайг $x$-ийн олон гишүүнтээр, стандарт хэлбэрт бичээрэй.",
             f"In the figure the point $P(x,\\ y)$ moves along the line $a$, with ${dom}$. The points $A$ and $P$ are opposite corners of a rectangle whose sides are parallel to the axes. Write the area of the rectangle as a polynomial in $x$, in standard form.",
             pm(r), [(pm(mul([1, 0], [m, b])), "corner-at-origin", ("Тэгш өнцөгтийг координатын эхээс эхэлнэ гэж үзжээ. Талуудыг $A$ цэгээс хэмжинэ.", "This takes the rectangle from the origin. Its sides are measured from $A$.")),
                     (pm(mul([1, A0[0]], [m, b + A0[1]])), "sign", ("$A$-ийн координатыг хасах ёстой. Сөрөг тоог хасвал нэмэх болно.", "The coordinates of $A$ have to be subtracted. Subtracting a negative number adds.")),
                     (pm([r[0], 0, r[2]]), "cross-terms", ("Дундах хоёр үржвэрийг орхижээ.", "The two middle products are missing.")), (pm(add([1, -A0[0]], [m, b - A0[1]])), "wrong-operation", ("Хоёр талыг нэмжээ. Талбайд үржүүлнэ.", "The two sides were added. For the area they are multiplied."))],
             (f"$A{pt(*A0)}$, шулуун нь $y = {lin(m, b)}$. Өргөн $x - ({A0[0]}) = x + {-A0[0]}$, өндөр $y - ({A0[1]}) = {h}$. Талбай $(x + {-A0[0]})({h}) = {pol(r)}$.",
              f"$A{pt(*A0)}$ and the line is $y = {lin(m, b)}$. The width is $x - ({A0[0]}) = x + {-A0[0]}$ and the height is $y - ({A0[1]}) = {h}$. The area is $(x + {-A0[0]})({h}) = {pol(r)}$."),
             ("Шулууны тэгшитгэлийг графикаас уншаад $y$-ийг $x$-ээр илэрхийлээрэй.", "Read the equation of the line from the graph and write $y$ in terms of $x$."),
             [same(f"(x - ({A0[0]}))*(({m})*x + {b} - ({A0[1]}))", sy(r)), f"Eq({(x0 - A0[0]) * (y0 - A0[1])}, {sum(t * x0 ** (2 - i) for i, t in enumerate(r))})"],
             fig=plane(x=ax, y=(-6, 6), lines=[(m, b, "a")], paths=[[(float(p), float(q)) for p, q in [*c, c[0]]]], blue=[0], points=[(*A0, "A"), (x0, y0, "P")]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Квадрат ба квадратын ялгавар", "Squares and differences of squares"),
         ("Нийлбэрийн квадратын дунд гишүүн юунаас гардгийг санаарай.", "Remember where the middle term of a square comes from."),
         ("Хураангуй үржүүлэхийн адилтгалуудыг зай, талбай, тооны чанарт ашиглах.", "Use the special products for distances, areas and facts about numbers."),
         ("$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$.", "$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$."))


@C.kind("reverse", 1, [(2, 3), (3, 4), (4, 5)])
def _(a, b):
    r = mul([a, b], [a, b])
    v = (a + b) ** 2
    T = table(["$x$", "$0$", "$1$"], [["$f(x)$", n(b * b), n(v)]])
    return P(f"$f(x) = (ax + b)^2$ функцэд $a$ ба $b$ эерэг тоо.{T}$f(x)$-ийг хаалтгүйгээр стандарт хэлбэрт бичээрэй.", f"In the function $f(x) = (ax + b)^2$ both $a$ and $b$ are positive.{T}Write $f(x)$ without brackets, in standard form.",
             pm(r), [(pm([a * a, 0, b * b]), "middle-term-lost"), (pm([a * a, a * b, b * b]), "middle-not-doubled"), (pm([(v - b * b), 0, b * b]), "linear-pattern", ("$x = 0$ ба $x = 1$ үед таарч байгаа ч энэ нь хоёр гишүүнтийн квадрат биш.", "That fits at $x = 0$ and $x = 1$, but it is not the square of a binomial.")), (pm(mul([a + b, b], [a + b, b])), "halfway", (f"$a + b = {a+b}$. $a$-г олохын тулд $b$-г хасаарай.", f"$a + b = {a+b}$. Subtract $b$ to find $a$."))],
             (f"$f(0) = b^2 = {b*b}$ тул $b = {b}$. $f(1) = (a + b)^2 = {v}$ тул $a + b = {a+b}$, $a = {a}$. $({lin(a, b)})^2 = {pol(r)}$.", f"$f(0) = b^2 = {b*b}$, so $b = {b}$. $f(1) = (a + b)^2 = {v}$, so $a + b = {a+b}$ and $a = {a}$. $({lin(a, b)})^2 = {pol(r)}$."),
             ("$x = 0$ үед функцийн утга юутай тэнцүү вэ?", "What is the value of the function at $x = 0$?"),
             [same(f"({a}*x+{b})**2", sy(r)), f"Eq({b}**2, {b*b})", f"Eq(({a}+{b})**2, {v})"])


@C.kind("figure", 2, [((2, -1), (3, 4)), ((1, 2), (4, 1)), ((-1, 3), (-2, 2))])
def _(L, A0):
    m, b = L
    d = b - A0[1]
    s1, s2 = mul([1, -A0[0]], [1, -A0[0]]), mul([m, d], [m, d])
    r = add(s1, s2)
    br = lambda p: f"({pol(p)})^2"
    return P("Зурагт $P(x,\\ y)$ цэг $a$ шулуун дээр хөдөлнө. $A$ нь тогтмол цэг. $PA^2$-ыг $x$-ийн олон гишүүнтээр, стандарт хэлбэрт бичээрэй.", "In the figure the point $P(x,\\ y)$ moves along the line $a$, and $A$ is a fixed point. Write $PA^2$ as a polynomial in $x$, in standard form.",
             pm(r), [(pm([r[0], 0, r[2]]), "middle-term-lost"), (pm(add(s1, mul([m, b], [m, b]))), "coordinate-forgotten", ("Босоо зөрүү нь $y$ биш. $A$-ийн $y$ координатыг хасаарай.", "The vertical difference is not $y$ itself. Subtract the $y$-coordinate of $A$.")),
                     (pm(add(s1, s2, -1)), "wrong-operation", ("Зайн томьёонд хоёр квадратыг нэмнэ.", "In the distance formula the two squares are added.")), (pm([r[0], Q(r[1], 2), r[2]]), "middle-not-doubled")],
             (f"$y = {lin(m, b)}$, $A{pt(*A0)}$. $PA^2 = {br([1, -A0[0]])} + {br([m, d])} = ({pol(s1)}) + ({pol(s2)}) = {pol(r)}$.", f"$y = {lin(m, b)}$ and $A{pt(*A0)}$. $PA^2 = {br([1, -A0[0]])} + {br([m, d])} = ({pol(s1)}) + ({pol(s2)}) = {pol(r)}$."),
             ("Шулууны тэгшитгэлийг уншаад хэвтээ ба босоо зөрүүг $x$-ээр бичээрэй.", "Read the equation of the line and write the horizontal and vertical differences in terms of $x$."),
             [same(f"(x-({A0[0]}))**2 + (({m})*x+({b})-({A0[1]}))**2", sy(r))], fig=plane(lines=[(m, b, "a")], points=[(*A0, "A")]))


@C.kind("figure", 3, [(2, 6, 1.7), (2, 10, 1.6), (4, 6, 1.9)])
def _(k, d, sx):
    """Three half circles on one line: diameters kx, d and kx + d."""
    r1, r2 = Q(k, 2), Q(d, 2)
    c = r1 * r2
    a1, a2 = float(k * sx) / 2, float(r2)
    R = a1 + a2
    half = lambda cx, r, back: [(cx + r * math.cos(math.pi * t / 40), r * math.sin(math.pi * t / 40)) for t in (range(40, -1, -1) if back else range(41))]
    out = half(R, R, False) + half(a1, a1, True)[1:] + half(2 * a1 + a2, a2, True)[1:-1]
    pts = {f"h{i}": p for i, p in enumerate(out)}
    gap = R * .13
    pts |= {"A": (0, 0), "B": (2 * a1, 0), "C": (2 * R, 0), "l1": (a1, -gap), "l2": (2 * a1 + a2, -gap)}
    fig = geo_fig(pts, [polygon(*[f"h{i}" for i in range(len(out))], fill=True), seg("A", "B"), seg("B", "C"), note("l1", lin(k, 0)), note("l2", d)], height=150)
    pi = lambda v, t="": f"${'' if v == 1 else rat(v)}\\pi {t}$"
    big_ = [t for t in mul([r1, r2], [r1, r2])]
    return P("Зурагт гурван хагас дугуйн диаметр нэг шулуун дээр байрлана. Хоёр бага хагас дугуйн диаметрийг см-ээр бичжээ. Будсан хэсгийн талбайг (см²) $x$-ээр илэрхийлж хялбарчлаарай. $\\pi$-г үлдээнэ.",
             "In the figure the diameters of three half discs lie on one line. The diameters of the two smaller ones are given in centimetres. Write the area of the shaded part (cm²) in terms of $x$, simplified. Leave $\\pi$ in the answer.",
             pi(c, "x"), [(pi(2 * c, "x"), "half-forgotten", ("Бүтэн дугуйгаар бодожээ. Хагас дугуйн талбай $\\frac{1}{2}\\pi r^2$.", "That uses whole circles. A half disc has area $\\frac{1}{2}\\pi r^2$.")), (pi(4 * c, "x"), "diameter-as-radius", ("Диаметрийг радиус гэж авчээ.", "The diameters were taken for radii.")),
                          (("$0$", "$0$"), "middle-term-lost", ("Том хагас дугуйн радиусын квадратад дунд гишүүн бий, тэр нь хорогдохгүй.", "The square of the large radius has a middle term, and it does not cancel."))],
             (f"Радиусууд ${lin(r1, 0)}$, ${r2}$ ба ${lin(r1, r2)}$. Талбай $\\frac{{1}}{{2}}\\pi(({lin(r1, r2)})^2 - {f'({lin(r1, 0)})^2' if r1 != 1 else 'x^2'} - {r2}^2)$. Хаалтан дотор зөвхөн ${pol([big_[1], 0])}$ үлдэх тул талбай ${pi(c, 'x')[1:-1]}$.",
              f"The radii are ${lin(r1, 0)}$, ${r2}$ and ${lin(r1, r2)}$. The area is $\\frac{{1}}{{2}}\\pi(({lin(r1, r2)})^2 - {f'({lin(r1, 0)})^2' if r1 != 1 else 'x^2'} - {r2}^2)$. Only ${pol([big_[1], 0])}$ is left in the brackets, so the area is ${pi(c, 'x')[1:-1]}$."),
             ("Том хагас дугуйн радиус нь хоёр бага радиусын нийлбэр.", "The radius of the large half disc is the sum of the two smaller radii."),
             [same(f"(({r1})*x+{r2})**2/2 - (({r1})*x)**2/2 - {r2}**2/2", f"({c})*x")], fig=fig)


@C.kind("explain", 2, [(4, 6), (3, 7), (2, 8)])
def _(p, q):
    assert p + q == 10 and all((10 * t + p) * (10 * t + q) == 100 * t * t + 100 * t + p * q for t in range(1, 10))
    return P(f"Хоёр оронтой хоёр тооны аравтын орны цифр хоёулаа $n$, нэгжийн орны цифр нь ${p}$ ба ${q}$. Эдгээр хоёр тооны үржвэрийг $n$-ийн олон гишүүнтээр, стандарт хэлбэрт бичээрэй.",
             f"Two two-digit numbers have the same tens digit $n$, and their ones digits are ${p}$ and ${q}$. Write the product of the two numbers as a polynomial in $n$, in standard form.",
             pm([100, 100, p * q], "n"), [(pm([1, 10, p * q], "n"), "place-value", (f"Тоог $n + {p}$ гэж бичжээ. Аравтын орны цифр $n$ нь $10n$-ийг илэрхийлнэ.", f"The number was written as $n + {p}$. A tens digit $n$ stands for $10n$.")), (pm([100, 0, p * q], "n"), "cross-terms", ("Дундах хоёр үржвэрийг орхижээ.", "The two middle products are missing.")),
                                          (pm([100, 10, p * q], "n"), "place-value", (f"Дунд гишүүн нь $10n \\cdot {q} + {p} \\cdot 10n$.", f"The middle term is $10n \\cdot {q} + {p} \\cdot 10n$."))],
             (f"Тоонууд нь $10n + {p}$ ба $10n + {q}$. Үржвэр $(10n + {p})(10n + {q}) = 100n^2 + 100n + {p*q}$. Жишээ нь $n = 3$ үед ${30+p} \\cdot {30+q} = {(30+p)*(30+q)}$.",
              f"The numbers are $10n + {p}$ and $10n + {q}$. The product is $(10n + {p})(10n + {q}) = 100n^2 + 100n + {p*q}$. For $n = 3$, for example, ${30+p} \\cdot {30+q} = {(30+p)*(30+q)}$."),
             (f"Аравтын орны цифр $n$, нэгжийн орны цифр ${p}$ бол тоог яаж бичих вэ?", f"How do you write a number with tens digit $n$ and ones digit ${p}$?"),
             [same(f"(10*n+{p})*(10*n+{q})", f"100*n**2+100*n+{p*q}")])


@C.kind("multi-step", 2, [(49, 7), (36, 6), (81, 9)])
def _(D, d):
    return P(f"Тэгш өнцөгт ба квадратын периметр тэнцүү. Тэгш өнцөгтийн талбай квадратынхаас ${D}$ см²-аар бага. Тэгш өнцөгтийн урт өргөнөөсөө хэдэн сантиметрээр их вэ?",
             f"A rectangle and a square have equal perimeters. The area of the rectangle is ${D}$ cm² less than the area of the square. By how many centimetres is the length of the rectangle greater than its width?",
             u(2 * d, "см", "cm"), [(u(d, "см", "cm"), "halfway", ("Энэ нь нэг тал нь квадратын талаас хэдээр урт болохыг заана. Нөгөө тал нь мөн төдийгөөр богино.", "That is how much longer one side is than the side of the square. The other side is shorter by the same amount.")), (u(D, "см", "cm"), "root-forgotten", ("Энэ нь талбайн зөрүү. Уртын зөрүү биш.", "That is the difference of the areas, not of the lengths.")),
                                    (u(Q(D, 2), "см", "cm"), "arith", ("Талбайн зөрүүг $2$-т хуваасан нь утгагүй. Квадратын ялгаврыг бичээрэй.", "Halving the difference of the areas has no meaning here. Write a difference of squares.")), (u(4 * d, "см", "cm"), "arith", ("Хоёр талын зөрүүг дахин хоёр дахин авчээ.", "The difference of the sides was doubled once more."))],
             (f"Квадратын тал $a$ см, тэгш өнцөгтийн урт нь түүнээс $d$ см-ээр их. Периметр тэнцүү тул өргөн нь мөн төдийгөөр бага: талууд нь $a + d$ ба $a - d$. Талбайн зөрүү $a^2 - (a + d)(a - d) = d^2 = {D}$, $d = {d}$. Талуудын зөрүү $2d = {2*d}$ см.",
              f"Let the side of the square be $a$ cm and the length of the rectangle greater by $d$ cm. The perimeters are equal, so the width is less by the same amount: the sides are $a + d$ and $a - d$. The areas differ by $a^2 - (a + d)(a - d) = d^2 = {D}$, so $d = {d}$. The sides differ by $2d = {2*d}$ cm."),
             ("Квадратын талыг $a$ гэе. Тэгш өнцөгтийн урт нь түүнээс $d$-ээр их буюу $a + d$ бол өргөн нь ямар байх вэ?", "Call the side of the square $a$. If the length of the rectangle is greater by $d$, so it is $a + d$, what is the width?"),
             [same("a**2 - (a+d)*(a-d)", "d**2"), f"Eq({d}**2, {D})", f"Eq(20**2 - (20+{d})*(20-{d}), {D})"])


@C.kind("figure", 3, [3, 5, 2])
def _(a):
    x = next(t for t in range(a + 1, 400) if math.isqrt(4 * a * t) ** 2 == 4 * a * t)
    leg = math.isqrt(4 * a * x)
    assert x == 4 * a and leg == 4 * a and (x - a, leg, x + a) == (3 * a, 4 * a, 5 * a)
    fig = geo_fig({"A": (0, 0), "B": (5.6, 0), "C": (5.6, 3.4)}, [seg("A", "B", "?"), seg("B", "C", f"x − {a}"), seg("A", "C", f"x + {a}"), {"kind": "angle", "at": "B", "from": "A", "to": "C", "right": True}], height=160)
    return P("Зурагт тэгш өнцөгт гурвалжны гипотенуз ба нэг катетийг бичжээ. $x$ нь натурал тоо, нөгөө катетийн урт мөн натурал тоо байв. Ийм хамгийн бага $x$-ийг олоорой. Зураг масштабгүй.",
             "The figure gives the hypotenuse and one leg of a right triangle. $x$ is a natural number, and the length of the other leg is a natural number too. Find the least such $x$. Not to scale.",
             n(x), [(n(a), "degenerate", (f"$x = {a}$ үед $x - {a} = 0$ болж, гурвалжин үүсэхгүй.", f"For $x = {a}$ the leg $x - {a}$ is $0$ and there is no triangle.")), (n(5 * a), "halfway", ("Энэ нь гипотенузын урт.", "That is the length of the hypotenuse.")), (n(3 * a), "halfway", (f"Энэ нь $x - {a}$ катетийн урт.", f"That is the length of the leg $x - {a}$.")), (n(9 * a), "not-least", ("Нөхцөл биелнэ, гэхдээ хамгийн бага нь биш.", "The condition holds, but this is not the least one."))],
             (f"Нөгөө катетийн квадрат $(x + {a})^2 - (x - {a})^2 = {4*a}x$. ${4*a}x$ бүтэн квадрат ба $x > {a}$ байх хамгийн бага утга $x = {x}$: ${4*a} \\cdot {x} = {leg}^2$. Талууд нь ${3*a}$, ${4*a}$, ${5*a}$.",
              f"The square of the other leg is $(x + {a})^2 - (x - {a})^2 = {4*a}x$. The least $x > {a}$ that makes ${4*a}x$ a perfect square is $x = {x}$: ${4*a} \\cdot {x} = {leg}^2$. The sides are ${3*a}$, ${4*a}$, ${5*a}$."),
             ("Пифагорын теоремоор нөгөө катетийн квадратыг $x$-ээр бичээд хялбарчлаарай.", "Use the Pythagorean theorem to write the square of the other leg in terms of $x$, and simplify."),
             [same(f"(x+{a})**2-(x-{a})**2", f"{4*a}*x"), f"Eq({leg}**2 + {x-a}**2, {x+a}**2)", *[f"Ne(floor(sqrt({4*a*t}))**2, {4*a*t})" for t in range(a + 1, x)]], fig=fig)


# ---------------------------------------------------------------- D
D = Part("D", 1, ("Ерөнхий үржигдэхүүн ба бүлэглэх", "Common factors and grouping"),
         ("Өөр аргаас өмнө бүх гишүүнд нийтлэг юу байгааг хараарай.", "Before anything else, look for what all the terms share."),
         ("Ерөнхий үржигдэхүүнийг тоо, томьёо, зураг дотроос олж гаргах.", "Find and take out a common factor in numbers, formulas and drawings."),
         ("$ab + ac = a(b + c)$. ХИЕХ гэдэг нь хамгийн их ерөнхий хуваагч. Хаалтын өмнө хасах тэмдэг гаргавал дотор нь бүх тэмдэг солигдоно.", "$ab + ac = a(b + c)$. GCF is the greatest common factor. When a minus sign is taken out, every sign inside the brackets changes."))

FLOOR = [("12xy", "18x^2", "6x", "2y", "3x", "6xy", "36x^2y", "2y + 3x", "6", "6x^3y"), ("20x^2", "8xy", "4x", "5x", "2y", "10xy", "40x^2y", "5x + 2y", "4", "10x^3y"), ("15xy", "25y^2", "5y", "3x", "5y", "15xy", "75xy^2", "3x + 5y", "5", "15xy^3")]


@D.kind("figure", 1, [0, 1, 2])
def _(i):
    a, b, g, p, q, N, lcm_, per, num, slip = FLOOR[i]
    e = lambda t: sp.sympify("*".join(re.findall(r"\d+|[a-z](?:\^\d)?", t)).replace("^", "**"))
    assert sp.gcd(e(a), e(b)) == e(g) and sp.expand(e(a) / e(g) * e(b) / e(g) - e(N)) == 0 and e(a) / e(g) == e(p) and e(b) / e(g) == e(q)
    pts, o = rect("r", 0, 0, 6, 3.6)
    fig = geo_fig(pts, [seg("ra", "rb", uni(a)), seg("rb", "rc", uni(b)), seg("rc", "rd"), seg("rd", "ra")], height=150)
    return P("Зурагт тэгш өнцөгт шалны талуудыг см-ээр бичжээ, $x$ ба $y$ нь натурал тоо. Шалыг ижил квадрат хавтангаар зайгүй, зүсэлтгүй хучна. Хавтангийн тал нь хоёр илэрхийллийн хамгийн их ерөнхий хуваагч. Хэдэн хавтан орох вэ?",
             "The figure gives the sides of a rectangular floor in centimetres, and $x$ and $y$ are natural numbers. The floor is covered with equal square tiles, without gaps or cutting. The side of a tile is the greatest common factor of the two expressions. How many tiles are needed?",
             f"${N}$", [(f"${g}$", "halfway", ("Энэ нь хавтангийн тал.", "That is the side of a tile.")), (f"${per}$", "wrong-operation", ("Хоёр талд багтах хавтангийн тоог нэмжээ. Үржүүлэх ёстой.", "The numbers of tiles along the two sides were added. They have to be multiplied.")),
                        (f"${slip}$", "variable-forgotten", (f"Хавтангийн талыг зөвхөн ${num}$ гэж авчээ. Хоёр талд нийтлэг хувьсагч бас бий.", f"The side of a tile was taken as ${num}$ only. The two sides also share a variable."))],
             (f"ХИЕХ нь ${g}$. Нэг талд $\\frac{{{a}}}{{{g}}} = {p}$, нөгөө талд $\\frac{{{b}}}{{{g}}} = {q}$ хавтан багтана. Нийт ${p} \\cdot {q} = {N}$.", f"The GCF is ${g}$. Along one side there are $\\frac{{{a}}}{{{g}}} = {p}$ tiles and along the other $\\frac{{{b}}}{{{g}}} = {q}$. In all ${p} \\cdot {q} = {N}$."),
             ("Тоонуудын ХИЕХ-ийг, дараа нь нийтлэг хувьсагчийг олоорой.", "Find the GCF of the numbers and then the variable they share."),
             [f"Eq(({e(a)})*({e(b)})/({e(g)})**2, {e(N)})"], fig=fig)


@D.kind("figure", 2, [0, 1, 2])
def _(i):
    r = 1.5
    a = 5.0
    half = lambda cx, s, k: [(cx + s * k * r * math.sin(math.pi * t / 30), k and r * math.cos(math.pi * t / 30)) for t in range(31)]
    if i == 1:  # rectangle a by 2r, two half discs cut out of its short sides
        a = 6.0
        out = [(0, r), *half(0, 1, 1)[1:-1], (0, -r), (a, -r), *half(a, -1, 1)[::-1][1:-1], (a, r)]
    else:
        out = [*half(a, 1, 1), *half(0, -1, 1)[::-1]]
    pts = {f"p{j}": p for j, p in enumerate(out)}
    pts |= {"L1": (0, r), "L2": (a, r), "L3": (0, -r), "L4": (a, -r), "c": (a, 0) if i != 1 else (0, 0), "e": (a + r, 0) if i != 1 else (r, 0)}
    lab = ["r", "r", "2r"][i]
    pts["rl"] = (a + r / 2 - .05, .3) if i != 1 else (r / 2, .3)
    objs = [polygon(*[f"p{j}" for j in range(len(out))], fill=True), seg("L4", "L3", "a"), seg("c", "e"), note("rl", lab)]
    objs += [seg("L1", "L3", dashed=True), seg("L2", "L4", dashed=True)]
    fig = geo_fig(pts, objs, show=("c",), height=140)
    for p in fig["geo"]["points"]:
        p["label"] = " "
    ans, two, e1, e2, w = [("r(\\pi r + 2a)", ("\\pi r^2", "2ar"), "r*(pi*r+2*a)", "pi*r**2+2*a*r", ["r(\\pi r^2 + 2a)", "r(2\\pi r + 2a)", "r(\\pi r + 2ar)", "r(\\pi r + a)"]),
                           ("r(2a - \\pi r)", ("2ar", "\\pi r^2"), "r*(2*a-pi*r)", "2*a*r-pi*r**2", ["r(2a - \\pi r^2)", "r(2a - 2\\pi r)", "r(2ar - \\pi r)", "r(a - \\pi r)"]),
                           ("4r(\\pi r + a)", ("4\\pi r^2", "4ar"), "4*r*(pi*r+a)", "pi*(2*r)**2+a*4*r", ["4r(\\pi r^2 + a)", "4r(2\\pi r + a)", "4r(\\pi r + ar)", "2r(\\pi r + 2a)"])][i]
    sign = "-" if i == 1 else "+"
    d = ["2r", "2r", "4r"][i]
    st_ = [("Дүрс нь тэгш өнцөгтийн хоёр үзүүрт хагас дугуй залгасан хэлбэртэй.", "The shape is a rectangle with a half disc attached at each end."), ("Дүрс нь тэгш өнцөгтийн хоёр үзүүрээс хагас дугуй огтолж авсан хэлбэртэй.", "The shape is a rectangle with a half disc cut out of each end."), ("Дүрс нь тэгш өнцөгтийн хоёр үзүүрт хагас дугуй залгасан хэлбэртэй.", "The shape is a rectangle with a half disc attached at each end.")][i]
    return P(f"{st_[0]} Радиус ба шулуун хэсгийн уртыг зурагт тэмдэглэжээ. Будсан дүрсийн талбайг хамгийн их ерөнхий хуваагч ба нэг хаалтын үржвэр болгон бичээрэй. $\\pi$-г үлдээнэ.",
             f"{st_[1]} The radius and the length of the straight part are marked in the figure. Write the area of the shaded shape as the product of the greatest common factor and one bracket. Leave $\\pi$ in the answer.",
             f"${ans}$", [(f"${w[0]}$", "one-term-divided", ("Ерөнхий үржигдэхүүнийг нэг гишүүнээс нь гаргаагүй байна.", "The common factor was not divided out of one of the terms.")), (f"${w[1]}$", "half-forgotten", ("Хоёр хагас дугуй нийлээд нэг дугуй болно, хоёр биш.", "The two half discs make one disc, not two.")),
                          (f"${w[2]}$", "one-term-divided", ("Тэгш өнцөгтийн талбайгаас үржигдэхүүнийг бүрэн гаргаагүй байна.", "The factor was not fully taken out of the area of the rectangle.")), (f"${w[3]}$", "arith")],
             (f"Тэгш өнцөгтийн талбай $a \\cdot {d}$, хоёр хагас дугуй нийлээд нэг дугуй. Талбай ${two[0]} {sign} {two[1]} = {ans}$.", f"The rectangle has area $a \\cdot {d}$, and the two half discs together make one disc. The area is ${two[0]} {sign} {two[1]} = {ans}$."),
             ("Талбайг хоёр гишүүний нийлбэр эсвэл ялгавар болгож бичээд, нийтлэг хэсгийг нь хараарай.", "Write the area as a sum or a difference of two terms and look for what they share."),
             [same(e1, e2)], fig=fig)


@D.kind("modelling", 2, [(3, 1, 3), (2, 1, 4), (2, 2, 5)])
def _(b, i, j):
    k = b ** j - b ** i
    T = lambda a: table([a[0], *[f"${t}$" for t in range(4)]], [[a[1], *[f"${b ** t}$" for t in range(4)]]])
    return P(f"Лабораторид өсгөж буй бактерийн тоог цаг тутам тоолов.{T(('Цаг', 'Тоо, мянга'))}Өсөлт цаашид ч ижил байна. $n$ цагийн үеийн тоог $N$ гэе. $n + {i}$ цагаас $n + {j}$ цаг хүртэлх хугацаанд нэмэгдсэн бактерийн тоо $N$-ээс хэд дахин их вэ?",
             f"The bacteria in a laboratory dish were counted every hour.{T(('Hour', 'Number, thousands'))}They go on growing in the same way. Let $N$ be the number at hour $n$. From hour $n + {i}$ to hour $n + {j}$ the number grew by how many times $N$?",
             n(k), [(n(b ** (j - i)), "subtracted-exponents", ("Илтгэгчүүдийг хасжээ. Энэ нь тоо хэд дахин өссөнийг заана, нэмэгдсэн хэсгийг биш.", "The exponents were subtracted. That tells how many times the number grew, not by how much.")), (n(b ** j), "halfway", (f"$n + {j}$ цагийн үеийн тоо нь ${b ** j}N$. Үүнээс $n + {i}$ цагийн үеийн тоог хасаарай.", f"The number at hour $n + {j}$ is ${b ** j}N$. Subtract the number at hour $n + {i}$ from it.")),
                    (n(b ** j + b ** i), "wrong-operation", ("Хоёр тоог нэмжээ. Нэмэгдсэн хэсэг нь ялгавар.", "The two numbers were added. The growth is a difference.")), (n(b * (j - i)), "linear-pattern", ("Өсөлтийг шугаман гэж үзжээ.", "This treats the growth as linear."))],
             (f"Мянгаар тоолбол $N = {b}^n$. Нэмэгдсэн тоо ${b}^{{n + {j}}} - {b}^{{n + {i}}} = {b}^n({b}^{j} - {b}^{i}) = {b}^n \\cdot {k} = {k}N$.", f"In thousands, $N = {b}^n$. The growth is ${b}^{{n + {j}}} - {b}^{{n + {i}}} = {b}^n({b}^{j} - {b}^{i}) = {b}^n \\cdot {k} = {k}N$."),
             (f"${b}^{{n + {j}}}$ зэргийг ${b}^n$ үржигдэхүүнтэй үржвэр болгоорой.", f"Write ${b}^{{n + {j}}}$ as a product with the factor ${b}^n$."),
             [f"Eq({b}**(5+{j}) - {b}**(5+{i}), {k}*{b}**5)", f"Eq({b}**(2+{j}) - {b}**(2+{i}), {k}*{b}**2)"])


@D.kind("find-the-mistake", 2, [(1, -4, 7), (1, 5, 2), (2, -3, 5)])
def _(a, h, c):
    # (x + h)(a x^2 - c)
    full = mul([1, h], [a, 0, -c])
    g1, g2 = pol([full[0], full[1], 0, 0]), pol([full[2], full[3]])
    ax = pol([a, 0, 0])
    A_, Z = f"(x {'+' if h > 0 else '-'} {abs(h)})", f"(x {'-' if h > 0 else '+'} {abs(h)})"
    sq = f"({ax} - {c})"
    T = st([f"$({g1}) + ({g2})$", f"${ax}{A_} - {c}{Z}$", ("Хаалтууд ижил биш тул задрахгүй.", "The brackets differ, so it cannot be factored.")])
    return P(f"Мөнхөө ${pol(full)}$ олон гишүүнтийг бүлэглэх аргаар задлахыг оролдов.{T[0]}Алдааг засаж, бүхэл коэффициенттэй хоёр хаалтын үржвэр болгон задлаарай.",
             f"Munkhuu tried to factor the polynomial ${pol(full)}$ by grouping.{T[1]}Correct the mistake and factor it into two brackets with integer coefficients.",
             f"${A_}{sq}$", [(f"${Z}{sq}$", "minus-inside", ("Алдаатай хаалтыг авчээ. Хаалтыг нээвэл хоёр гишүүний тэмдэг таарахгүй.", "That uses the wrong bracket. When you open it, two of the signs do not fit.")), (f"${A_}({ax} + {c})$", "sign", (f"$x$ агуулсан гишүүний тэмдэг таарахгүй: {W(-c, 'acc')} гаргасан.", f"The sign of the $x$ term does not fit: the factor taken out was $-{c}$.")),
                             (f"${Z}({ax} + {c})$", "minus-inside", ("Хаалтыг нээж, анхны олон гишүүнттэй жишээрэй.", "Open the brackets and compare with the first polynomial.")), (f"${A_}({pol([a, -c])})$", "power-lost", (f"${ax}$-ийн зэргийг алджээ.", f"The power in ${ax}$ is lost."))],
             (f"Хоёр дахь алхамд алдсан. ${g2} = -{c}{A_}$, учир нь {W(-c, 'acc')} гаргахад дотор нь тэмдэг солигдоно. Иймд ${ax}{A_} - {c}{A_} = {A_}{sq}$.", f"The mistake is in the second step. ${g2} = -{c}{A_}$, because taking out $-{c}$ changes the signs inside. So ${ax}{A_} - {c}{A_} = {A_}{sq}$."),
             (f"$-{c}{Z}$ хаалтыг буцааж нээгээд анхны гишүүдтэй жишээрэй.", f"Open $-{c}{Z}$ again and compare with the first terms."),
             [same(f"(x+({h}))*({a}*x**2-{c})", sy(full))])


@D.kind("multi-step", 2, [(12, 7), (20, 9), (24, 10)])
def _(p, s):
    assert any(t * (s - t) == p for t in range(1, s))
    return P(f"Тэгш өнцөгтийн талууд $x$ см ба $y$ см, талбай нь ${p}$ см². $x^2y + xy^2 = {p*s}$ бол тэгш өнцөгтийн периметрийг олоорой.", f"The sides of a rectangle are $x$ cm and $y$ cm, and its area is ${p}$ cm². It is known that $x^2y + xy^2 = {p*s}$. Find the perimeter of the rectangle.",
             u(2 * s, "см", "cm"), [(u(s, "см", "cm"), "halfway", ("Энэ нь $x + y$ буюу хагас периметр.", "That is $x + y$, half of the perimeter.")), (u(2 * (p * s - p), "см", "cm"), "wrong-operation", ("Талбайг хасжээ. $xy$ нь үржигдэхүүн тул хуваана.", "The area was subtracted. But $xy$ is a factor, so divide.")), (u(4 * s, "см", "cm"), "arith", ("Периметр нь $2(x + y)$.", "The perimeter is $2(x + y)$.")), (u(p * s, "см", "cm"), "halfway")],
             (f"$x^2y + xy^2 = xy(x + y) = {p}(x + y) = {p*s}$, эндээс $x + y = {s}$. Периметр $2 \\cdot {s} = {2*s}$ см.", f"$x^2y + xy^2 = xy(x + y) = {p}(x + y) = {p*s}$, so $x + y = {s}$. The perimeter is $2 \\cdot {s} = {2*s}$ cm."),
             ("$x$, $y$-г тусад нь олох шаардлагагүй. Нийлбэрээс ерөнхий үржигдэхүүнийг гаргаарай.", "You do not need $x$ and $y$ themselves. Take the common factor out of the sum."),
             [same("x**2*y + x*y**2", "x*y*(x+y)"), f"Eq({p}*{s}, {p*s})", *[f"Eq({t}**2*{s-t} + {t}*{s-t}**2, {p*s})" for t in range(1, s) if t * (s - t) == p][:1]])


DIG = [("\\overline{abba}", 11, lambda a, b: 1001 * a + 110 * b, "1000a + 100b + 10b + a = 1001a + 110b", "11(91a + 10b)", [(1001, ("Энэ нь зөвхөн $a$-ийн коэффициент. $110b$-г бас хуваах ёстой.", "That is only the coefficient of $a$. It must divide $110b$ too.")), (110, ("Энэ нь зөвхөн $b$-ийн коэффициент. $1001a$-г бас хуваах ёстой.", "That is only the coefficient of $b$. It must divide $1001a$ too.")), (1, ("$1001$ ба $110$-ын ерөнхий хуваагчийг дахин хайгаарай.", "Look again for a common factor of $1001$ and $110$."))]),
       ("\\overline{abab}", 101, lambda a, b: 1010 * a + 101 * b, "1000a + 100b + 10a + b = 1010a + 101b", "101(10a + b)", [(1010, ("$101b$-г үргэлж хуваахгүй.", "It does not always divide $101b$.")), (11, ("$1010$ нь $11$-д хуваагдахгүй.", "$1010$ is not divisible by $11$.")), (1, ("$1010$ ба $101$-ийн ерөнхий хуваагчийг дахин хайгаарай.", "Look again for a common factor of $1010$ and $101$."))]),
       ("\\overline{aabb}", 11, lambda a, b: 1100 * a + 11 * b, "1000a + 100a + 10b + b = 1100a + 11b", "11(100a + b)", [(1100, ("$11b$-г үргэлж хуваахгүй.", "It does not always divide $11b$.")), (110, ("$11b$-г үргэлж хуваахгүй.", "It does not always divide $11b$.")), (1, ("$1100$ ба $11$-ийн ерөнхий хуваагчийг дахин хайгаарай.", "Look again for a common factor of $1100$ and $11$."))])]


@D.kind("explain", 3, [0, 1, 2])
def _(i):
    N, g, f, s1, s2, wr = DIG[i]
    vals = [f(a, b) for a in range(1, 10) for b in range(10)]
    assert math.gcd(*vals) == g
    return P(f"$a$ ба $b$ цифрээр ${N}$ хэлбэрийн дөрвөн оронтой тоо зохиов. Ийм бүх тоог хуваадаг хамгийн их натурал тоог олоорой.", f"Four-digit numbers of the form ${N}$ are written with the digits $a$ and $b$. Find the greatest natural number that divides every number of this form.",
             n(g), [(n(w), "coefficient-of-one", t) for w, t in wr],
             (f"${s1} = {s2}$. Хаалтан доторх коэффициентүүдэд $1$-ээс өөр ерөнхий хуваагч байхгүй тул хариу ${g}$.", f"${s1} = {s2}$. The coefficients inside the brackets have no common factor but $1$, so the answer is ${g}$."),
             ("Тоог орон бүрийнх нь утгаар задалж, $a$ ба $b$-ийн олон гишүүнт болгоорой.", "Write the number by place value, as a polynomial in $a$ and $b$."),
             [f"Eq(gcd({f(1, 0)}, gcd({f(1, 1)}, {f(2, 3)})), {g})", *[f"Eq(Mod({f(a, b)}, {g}), 0)" for a, b in ((3, 7), (9, 4))]])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Нийлбэр ба үржвэр нь тохирох хоёр тоо", "Two numbers with the right sum and product"),
          ("$x^2 + bx + c$ хэлбэрийн гурван гишүүнтэд үржвэр нь $c$, нийлбэр нь $b$ байх хоёр тоо хэрэгтэй.", "A trinomial $x^2 + bx + c$ needs two numbers with product $c$ and sum $b$."),
          ("Тэргүүлэх коэффициент нь $1$ байх гурван гишүүнтийг задалж, хоёр тоог график, гурвалжин, тоонд ашиглах.", "Factor trinomials with leading coefficient $1$ and use the two numbers in graphs, triangles and arithmetic."),
          ("$x^2 + bx + c = (x + p)(x + q)$, үүнд $pq = c$, $p + q = b$.", "$x^2 + bx + c = (x + p)(x + q)$, where $pq = c$ and $p + q = b$."))


@E_.kind("figure", 1, [(7, 10, [(1, 6), (2, 5), (3, 4), (5, 2)], (-1, 8)), (3, -10, [(-4, 7), (-1, 4), (-2, 5), (5, -2)], (-5, 8)), (-2, -15, [(-5, 3), (-6, 4), (-4, 2), (3, -5)], (-7, 5))])
def _(b, c, V, ax):
    good = [L for L, (p, q) in zip("ABCD", V) if p * q == c and p < q]
    assert len(good) == 1 and all(p + q == b for p, q in V)
    g = good[0]
    p, q = V["ABCD".index(g)]
    fb = lambda L, v: ("$p < q$ нөхцөл биелэхгүй.", "The condition $p < q$ does not hold.") if v[0] * v[1] == c else (f"${v[0]} \\cdot {par(v[1])} = {v[0]*v[1]}$, харин сул гишүүн ${c}$.", f"${v[0]} \\cdot {par(v[1])} = {v[0]*v[1]}$, but the constant term is ${c}$.")
    return P(f"${pol([1, b, c])} = (x + p)(x + q)$ задаргаанд $p < q$. Зурагт $p + q = {b}$ шулуун ба түүн дээрх дөрвөн цэг байна. $(p,\\ q)$ цэгийн үсгийг бичээрэй.",
             f"In the factoring ${pol([1, b, c])} = (x + p)(x + q)$ we have $p < q$. The figure shows the line $p + q = {b}$ and four points on it. Write the letter of the point $(p,\\ q)$.",
             f"${g}$", [(f"${L}$", "product", fb(L, v)) for L, v in zip("ABCD", V) if L != g],
             (f"Шулууны цэг бүрийн координатын нийлбэр ${b}$. Үржвэр нь ${c}$ байх цэг ${g}{pt(p, q)}$: ${p} \\cdot {par(q)} = {c}$. Иймд ${pol([1, b, c])} = {b2(1, p)}{b2(1, q)}$.",
              f"At every point of the line the coordinates add up to ${b}$. Their product is ${c}$ at ${g}{pt(p, q)}$: ${p} \\cdot {par(q)} = {c}$. So ${pol([1, b, c])} = {b2(1, p)}{b2(1, q)}$."),
             ("Цэг бүрийн координатыг хооронд нь үржүүлээрэй.", "Multiply the two coordinates of each point."),
             [same(f"(x+({p}))*(x+({q}))", sy([1, b, c])), f"{p} < {q}"], fig=plane(x=ax, y=ax, xLabel="p", yLabel="q", lines=[(-1, b)], points=[(*v, L) for L, v in zip("ABCD", V)]))


@E_.kind("figure", 2, [(3, 8), (2, 7), (2, 10)])
def _(p, q):
    A0 = mul([1, p], [1, q])
    d = q - p
    r = [d, d * p]
    v = 5
    h, w = v + p, v + q
    pts, o = rect("s", 0, 0, h, h, fill=True)
    pts |= {"E": (w, 0), "F": (w, h)}
    fig = geo_fig(pts, [o, seg("sb", "E"), seg("E", "F"), seg("F", "sc")], height=150)
    return P(f"Тэгш өнцөгт цаасны талбай ${pol(A0)}$ см², $x > 0$. Талууд нь бүхэл коэффициенттэй хоёр гишүүнт. Зурагт үзүүлснээр богино талаар нь квадрат (будсан) тайрч авав. Үлдсэн цаасны талбайг $x$-ээр илэрхийлж, хаалтгүй бичээрэй.",
             f"A rectangular sheet of paper has area ${pol(A0)}$ cm², where $x > 0$. Its sides are binomials with integer coefficients. A square on the shorter side (shaded in the figure) is cut off. Write the area of the paper that is left in terms of $x$, without brackets.",
             pm(r), [(pm([d, d * q]), "wrong-side", ("Урт талаар нь үржүүлжээ. Үлдсэн хэсгийн өндөр нь богино тал.", "This multiplies by the longer side. The height of the piece left is the shorter side.")), (n(d), "halfway", ("Энэ нь хоёр талын зөрүү. Талбайг асуусан.", "That is the difference of the sides. The question asks for an area.")),
                     (pm([p + q, p * q - p * p]), "middle-term-lost", (f"${b2(1, p)}^2$-ын дунд гишүүнийг орхижээ.", f"The middle term of ${b2(1, p)}^2$ is lost.")), (pm(mul([1, p], [1, p])), "wrong-part", ("Энэ нь тайрч авсан квадратын талбай.", "That is the area of the square that was cut off."))],
             (f"${pol(A0)} = {b2(1, p)}{b2(1, q)}$. Квадратын тал $x + {p}$, үлдсэн хэсгийн өргөн $(x + {q}) - (x + {p}) = {d}$. Талбай ${d}(x + {p}) = {pol(r)}$.", f"${pol(A0)} = {b2(1, p)}{b2(1, q)}$. The side of the square is $x + {p}$, and the piece left is $(x + {q}) - (x + {p}) = {d}$ wide. Its area is ${d}(x + {p}) = {pol(r)}$."),
             ("Цаасны хоёр талыг олохын тулд талбайг задлаарай.", "Factor the area to find the two sides of the paper."),
             [same(f"{sy(A0)} - (x+{p})**2", sy(r)), same(f"(x+{p})*(x+{q})", sy(A0))], fig=fig)


@E_.kind("reverse", 2, [(2, 3), (4, 6), (-3, 2)])
def _(p, q):
    N = (100 + p) * (100 + q)
    sols = [(a, N // a) for a in range(90, 111) if N % a == 0 and a <= N // a <= 110]
    a, b = 100 + p, 100 + q
    assert sols == [(a, b)]
    c = [1, p + q, p * q]
    w = lambda s, t: f"${s},\\ {t}$"
    num = f"100^2 {'+' if p + q > 0 else '-'} {'' if abs(p+q) == 1 else str(abs(p+q)) + ' \\cdot '}100 {'+' if p*q > 0 else '-'} {abs(p*q)}"
    return P(f"${big(N)}$ тоо нь $90$ ба $110$-ын хоорондох хоёр натурал тооны үржвэр. ${big(N)} = {num}$ болохыг ашиглан эдгээр хоёр тоог олоорой. Багаас нь эхлэн, таслалаар зааглаж бичээрэй.",
             f"The number ${big(N)}$ is the product of two natural numbers between $90$ and $110$. Use ${big(N)} = {num}$ to find the two numbers. Write the smaller one first, with a comma between them.",
             w(a, b), [(w(p, q) if p > 0 else w(p, q), "halfway", ("Эдгээр нь хаалтан дахь тоонууд. $x = 100$-г нэмээрэй.", "Those are the numbers in the brackets. Add $x = 100$.")), (w(100 - q, 100 - p), "sign", ("Тэмдгийг эсрэгээр авчээ. Үржүүлж шалгаарай.", "The signs are the wrong way round. Multiply and check.")), (w(a - 1, b + 1), "product", ("Нийлбэр нь таарна, харин үржвэр нь таарахгүй.", "The sum fits, but the product does not."))],
             (f"$x = 100$ гэвэл ${pol(c)} = {b2(1, p)}{b2(1, q)}$. Иймд ${big(N)} = {a} \\cdot {b}$.", f"With $x = 100$ we have ${pol(c)} = {b2(1, p)}{b2(1, q)}$. So ${big(N)} = {a} \\cdot {b}$."),
             ("$100$-г $x$ гэж үзээд гарсан гурван гишүүнтийг задлаарай.", "Write $x$ for $100$ and factor the trinomial."),
             [f"Eq({a}*{b}, {N})", same(f"(x+({p}))*(x+({q}))", sy(c))])


@E_.kind("figure", 2, [(6, 8), (5, 12), (8, 15)])
def _(p, q):
    h = math.isqrt(p * p + q * q)
    assert h * h == p * p + q * q
    b, c = p + q, p * q
    fig = geo_fig({"A": (0, 0), "B": (5.2, 0), "C": (0, 3.6)}, [seg("A", "B", "q"), seg("A", "C", "p"), seg("B", "C", "?"), {"kind": "angle", "at": "A", "from": "B", "to": "C", "right": True}], height=160)
    return P(f"${pol([1, b, c])} = (x + p)(x + q)$ байх $p$, $q$ тоонууд тэгш өнцөгт гурвалжны катетууд болно. Гипотенузыг нь олоорой. Зураг масштабгүй.", f"${pol([1, b, c])} = (x + p)(x + q)$, and the numbers $p$ and $q$ are the legs of a right triangle. Find its hypotenuse. Not to scale.",
             n(h), [(n(b), "legs-added", ("Хоёр катетийг нэмжээ.", "The two legs were added.")), (n(h * h), "root-forgotten", ("Квадрат язгуур авахаа мартжээ.", "The square root was forgotten.")), (n(q), "halfway", ("Энэ нь урт катет.", "That is the longer leg."))],
             (f"Үржвэр нь ${c}$, нийлбэр нь ${b}$ байх тоонууд ${p}$ ба ${q}$. Гипотенуз $\\sqrt{{{p}^2 + {q}^2}} = \\sqrt{{{h*h}}} = {h}$.", f"The numbers with product ${c}$ and sum ${b}$ are ${p}$ and ${q}$. The hypotenuse is $\\sqrt{{{p}^2 + {q}^2}} = \\sqrt{{{h*h}}} = {h}$."),
             ("Гурван гишүүнтийг задлаад Пифагорын теорем хэрэглээрэй.", "Factor the trinomial and use the Pythagorean theorem."),
             [f"Eq({p}+{q}, {b})", f"Eq({p}*{q}, {c})", f"Eq({b}**2 - 2*{c}, {h}**2)"], fig=fig)


@E_.kind("explain", 3, [(10,), (13,), (16,)])
def _(b):
    V = sorted({p * (b - p) for p in range(1, b)})
    k = len(V)
    assert k == b // 2
    return P(f"$x^2 + {b}x + c = (x + p)(x + q)$ бөгөөд $c$, $p$, $q$ нь натурал тоо. $c$ хэдэн өөр утга авч чадах вэ?", f"$x^2 + {b}x + c = (x + p)(x + q)$, where $c$, $p$ and $q$ are natural numbers. How many different values can $c$ have?",
             n(k), [(n(b - 1), "counted-twice", ("Хос бүрийг хоёр удаа тоолжээ. $p$, $q$-ийн байрыг солиход $c$ өөрчлөгдөхгүй.", "Each pair was counted twice. Swapping $p$ and $q$ does not change $c$.")), (n(k - 1), "arith", ("Нэг хосыг орхижээ. $p$-г $1$-ээс эхлэн дэс дараатай авч үзээрэй.", "One pair is missing. Go through $p = 1, 2, \\ldots$ in order.")), (n(V[-1]), "wrong-question", ("Энэ нь $c$-ийн хамгийн их утга. Утгуудын тоог асуусан.", "That is the greatest value of $c$. The question asks how many values there are."))],
             (f"$p + q = {b}$ байна. $p \\le q$ гэвэл $p = 1,\\ 2,\\ \\ldots,\\ {k}$. Харгалзах $c = p({b} - p)$ утгууд: ${',\\ '.join(map(str, V[:3]))},\\ \\ldots,\\ {V[-1]}$, бүгд өөр. Нийт ${k}$.", f"We need $p + q = {b}$. Taking $p \\le q$ gives $p = 1,\\ 2,\\ \\ldots,\\ {k}$. The values $c = p({b} - p)$ are ${',\\ '.join(map(str, V[:3]))},\\ \\ldots,\\ {V[-1]}$, all different. That makes ${k}$."),
             (f"Нийлбэр нь ${b}$ байх натурал тоонуудын хосыг жагсаагаарай.", f"List the pairs of natural numbers with sum ${b}$."),
             [f"Eq({k}, floor(Rational({b}, 2)))", f"Eq({V[0]}, {b}-1)", f"Eq({V[-1]}, {b // 2}*{b - b // 2})"])


PAR = [
    ("$b$ ба $c$ хоёр сондгой натурал тоо бол $x^2 + bx + c$ бүхэл коэффициенттэй хоёр хаалтын үржвэрт задарна.", "If $b$ and $c$ are both odd natural numbers, then $x^2 + bx + c$ factors into two brackets with integer coefficients.", 2,
     ("$pq = c$ сондгой тул $p$, $q$ хоёулаа сондгой. Тэгвэл $p + q$ тэгш болж, сондгой $b$-тэй тэнцэж чадахгүй.", "$pq = c$ is odd, so $p$ and $q$ are both odd. Then $p + q$ is even and cannot equal the odd number $b$."),
     ("$x^2 + 3x + 1$ задрах уу?", "Does $x^2 + 3x + 1$ factor?"), ("Задардаг жишээ олохыг оролдоорой: $p$, $q$ сондгой байх ёстой. Нийлбэр нь ямар болох вэ?", "Try to find one that factors: $p$ and $q$ must be odd. What is their sum like?"),
     lambda b, c: b % 2 and c % 2),
    ("$c$ анхны тоо ба $b = c + 1$ бол $x^2 + bx + c$ бүхэл коэффициенттэй хоёр хаалтын үржвэрт задарна.", "If $c$ is a prime number and $b = c + 1$, then $x^2 + bx + c$ factors into two brackets with integer coefficients.", 0,
     ("$1 \\cdot c = c$, $1 + c = b$ тул $x^2 + bx + c = (x + 1)(x + c)$. Ийм $c$ бүрд биелнэ.", "$1 \\cdot c = c$ and $1 + c = b$, so $x^2 + bx + c = (x + 1)(x + c)$. This works for every such $c$."),
     ("Задрахгүй жишээ олж чадах уу? $p = 1$, $q = c$ хосыг туршаарай.", "Can you find one that does not factor? Try the pair $p = 1$, $q = c$."), ("$c = 5$, $b = 6$ үед $x^2 + 6x + 5$ задрах уу?", "Take $c = 5$ and $b = 6$: does $x^2 + 6x + 5$ factor?"),
     lambda b, c: sp.isprime(c) and b == c + 1),
    ("$b$ тэгш, $c$ сондгой натурал тоо бол $x^2 + bx + c$ бүхэл коэффициенттэй хоёр хаалтын үржвэрт задарна.", "If $b$ is an even and $c$ an odd natural number, then $x^2 + bx + c$ factors into two brackets with integer coefficients.", 1,
     ("$x^2 + 4x + 3 = (x + 1)(x + 3)$ задарна. Харин $x^2 + 2x + 5$ задрахгүй: үржвэр нь $5$ байх натурал тоонуудын нийлбэр $6$.", "$x^2 + 4x + 3 = (x + 1)(x + 3)$ factors. But $x^2 + 2x + 5$ does not: natural numbers with product $5$ have sum $6$."),
     ("$x^2 + 2x + 5$ задрах уу?", "Does $x^2 + 2x + 5$ factor?"), ("$x^2 + 4x + 3$ задрах уу?", "Does $x^2 + 4x + 3$ factor?"),
     lambda b, c: b % 2 == 0 and c % 2),
]


def splits(b, c):
    return any(p * (b - p) == c for p in range(-60, 61))


def claim(mn, en, k, why, fb, hint, check):
    """fb: feedback for the two wrong words, in the order always, sometimes, never without the right one."""
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, check)


@E_.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, k, why, f1, f2, cond = PAR[i]
    R = [splits(b, c) for b in range(1, 25) for c in range(1, 41) if cond(b, c)]
    assert (all(R), any(R)) == [(True, True), (False, True), (False, False)][k]
    fb = (f1, f2)
    chk = [["Eq((3+5) % 2, 0)", "Eq((3*5) % 2, 1)"], [same("(x+1)*(x+c)", "x**2+(c+1)*x+c")], [same("(x+1)*(x+3)", "x**2+4*x+3"), "Ne(1+5, 2)"]][i]
    return claim(mn, en, k, why, fb, ("$c$-г хоёр тооны үржвэр болгоод, нийлбэрийг нь $b$-тэй жишээрэй.", "Write $c$ as a product of two numbers and compare their sum with $b$."), chk)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тэргүүлэх коэффициент ба онцгой хэлбэр", "Leading coefficients and special forms"),
          ("Эхлээд хэлбэрийг нь таних, дараа нь аргаа шийдэх.", "Recognise the shape first, then decide on the method."),
          ("Тэргүүлэх коэффициент нь $1$ биш гурван гишүүнт, квадратын ялгавар, бүтэн квадратыг гүйцэд задлах.", "Factor completely trinomials with a leading coefficient other than $1$, differences of squares and perfect squares."),
          ("ac-арга: үржвэр нь $ac$, нийлбэр нь $b$ байх хоёр тоогоор $bx$-ийг хоёр гишүүнд салгаад бүлэглэнэ.", "The ac-method: split $bx$ into two terms with the numbers whose product is $ac$ and sum is $b$, then group."))


@F_.kind("figure", 2, [(2, 6), (3, 4), (2, 9)])
def _(a, c):
    opts = {}
    for p in range(1, c + 1):
        if c % p == 0:
            for s in range(1, a + 1):
                if a % s == 0:
                    opts.setdefault(s * (c // p) + (a // s) * p, (s, p, a // s, c // p))
    k = min(opts)
    s, p, t, q = opts[k]
    if s < t:
        s, p, t, q = t, q, s, p
    one = [t2 for t2 in sorted(opts) if t2 != k]
    pts, objs, v = {}, [], 2.6
    ox = 0
    for i in range(a):
        pp, o = rect(f"s{i}", ox, 0, v, v, fill=True)
        pts |= pp
        objs.append(o)
        pts[f"sl{i}"] = (ox + v / 2, v / 2)
        objs.append(note(f"sl{i}", "x²"))
        ox += v + .5
    pp, o = rect("st", ox, 0, 1, v)
    pts |= pp
    pts["stl"] = (ox + .5, v / 2)
    objs += [o, note("stl", "x")]
    ox += 1.6
    for i in range(c):
        pp, o = rect(f"u{i}", ox + 1.2 * (i // 2), .1 + 1.3 * (i % 2), 1, 1)
        pts |= pp
        pts[f"ul{i}"] = (ox + 1.2 * (i // 2) + .5, .6 + 1.3 * (i % 2))
        objs += [o, note(f"ul{i}", "1")]
    return P(f"Талууд нь $x$ ба $x$ байх ${a}$ хавтан, $1$ ба $1$ байх ${c}$ хавтан бий. $1$ ба $x$ талтай туузыг хэдийг ч авч болно (зурагт нэгийг үзүүлэв). Бүх хавтан ба туузыг зайгүй, давхардуулалгүй эвлүүлж, хоёр тал нь $x$ агуулсан тэгш өнцөгт хийнэ. Хамгийн цөөндөө хэдэн тууз хэрэгтэй вэ?",
             f"There are ${a}$ tiles with sides $x$ and $x$, and ${c}$ tiles with sides $1$ and $1$. Any number of strips with sides $1$ and $x$ may be added (the figure shows one). All the tiles and strips are to make a rectangle without gaps or overlaps, and both of its sides are to contain $x$. What is the least number of strips?",
             n(k), [*[(n(w), "not-least", ("Ийм тооны туузаар эвлүүлж болно, гэхдээ үүнээс цөөн тууз хүрэлцэнэ.", "A rectangle can be made with this many strips, but fewer are enough.")) for w in one[:2]], (n(k - 1), "product", (f"Ийм тооны туузаар тэгш өнцөгт гарахгүй. ac-аргаар үржвэр нь ${a*c}$ байх хоёр тооны нийлбэрийг шалгаарай.", f"No rectangle comes out with this many strips. Test the sums of two numbers with product ${a*c}$.")), (n(a + c), "wrong-operation", ("Хавтангуудыг тоолжээ. Туузны тоо нь $x$-ийн коэффициент.", "That counts the tiles. The number of strips is the coefficient of $x$."))],
             (f"${a}x^2 + bx + {c}$ нь хоёр хаалтын үржвэр байх ёстой. ac-аргаар $b$ нь үржвэр нь ${a*c}$ байх хоёр тооны нийлбэр. Хамгийн бага нь $b = {k}$: ${b2(s, p)}{b2(t, q)} = {pol([a, k, c])}$.", f"${a}x^2 + bx + {c}$ must be a product of two brackets. By the ac-method $b$ is the sum of two numbers with product ${a*c}$. The least is $b = {k}$: ${b2(s, p)}{b2(t, q)} = {pol([a, k, c])}$."),
             ("Тэгш өнцөгтийн талбай нь ямар гурван гишүүнт вэ?", "What trinomial is the area of the rectangle?"),
             [same(f"({s}*x+{p})*({t}*x+{q})", sy([a, k, c])), f"Eq({k}, Min({', '.join(str(d + a * c // d) for d in range(1, a * c + 1) if a * c % d == 0)}))"], fig=geo_fig(pts, objs, height=120))


@F_.kind("recall", 2, [([(1, 0, 16), (1, 10, 16), (4, 0, 16), (1, 2, 16), (-1, 0, 16)],), ([(9, 0, -25), (1, 1, 25), (1, 0, 25), (1, -25, 0), (1, -10, 25)],), ([(1, -6, 12), (1, -6, -12), (1, -7, 12), (3, 0, 12), (1, 0, -12)],)])
def _(V):
    def ok(c):
        f = sp.factor_list(sum(t * X ** (2 - i) for i, t in enumerate(c)), X)
        return abs(f[0]) != 1 or sum(e for _, e in f[1]) > 1
    L = "ABCDE"
    P_ = [c for c, v in zip(L, V) if not ok(v)]
    show = lambda v: "16 - x^2" if v == (-1, 0, 16) else pol(v)
    T = lambda a, b: table([a, b], [[f"${c}$", f"${show(v)}$"] for c, v in zip(L, V)])
    sq = [c for c, v in zip(L, V) if v[1] == 0 and v[2] > 0 and v[0] > 0]
    tri = [c for c, v in zip(L, V) if c in P_ and v[1] != 0]
    fac = [(c, v, sp.factor(sum(t * X ** (2 - i) for i, t in enumerate(v)))) for c, v in zip(L, V) if c not in P_]
    tx = {(1, 10, 16): "(x + 2)(x + 8)", (4, 0, 16): "4(x^2 + 4)", (-1, 0, 16): "(4 - x)(4 + x)", (9, 0, -25): "(3x - 5)(3x + 5)", (1, -25, 0): "x(x - 25)", (1, -10, 25): "(x - 5)^2", (1, -7, 12): "(x - 3)(x - 4)", (3, 0, 12): "3(x^2 + 4)"}
    shown = ", ".join(f"${c} = {tx[v]}$" for c, v, _ in fac)
    chk = [same(tx[v].replace("^", "**").replace(")(", ")*(").replace("4(", "4*(").replace("3(", "3*(").replace("x(", "x*(").replace("3x", "3*x"), sy(v)) for _, v, _ in fac]
    return P(f"Хүснэгтэд таван олон гишүүнт байна.{T('Үсэг', 'Олон гишүүнт')}Бүхэл коэффициенттэй үржигдэхүүнд огт задрахгүй бүх олон гишүүнтийн үсгийг бичээрэй. $1$-ээс өөр тоон үржигдэхүүн гаргахыг ч задаргаа гэж үзнэ.",
             f"The table lists five polynomials.{T('Letter', 'Polynomial')}Write the letters of all the polynomials that cannot be factored at all with integer coefficients. Taking out a number other than $1$ also counts as factoring.",
             ls(P_), [(ls(sorted(set(P_) | set(sq))) if set(sq) - set(P_) else ls(sq), "sum-of-squares", ("Квадратуудын нийлбэр хаалтуудад задрахгүй ч тоон ерөнхий үржигдэхүүнтэй байж болно. Дунд гишүүнтэйг нь ч шалгаарай.", "A sum of squares does not split into brackets, but it can have a common number. Check the ones with a middle term too.")),
                      (ls(tri), "sum-of-squares", ("Хоёр гишүүнтүүдийг бас шалгаарай. Тэдний дунд ч задрахгүй нь бий.", "Check the ones with two terms as well. There is one among them that cannot be factored.")),
                      (ls([c for c in L if c not in P_]), "opposite", ("Эдгээр нь задарна. Задрахгүйг нь асуусан.", "These can be factored. The question asks for the ones that cannot."))],
             (f"Задрах нь: {shown}. Үлдсэн {ls(P_)} дээр тохирох бүхэл тоо олдохгүй.", f"These factor: {shown}. For the others, {ls(P_)}, there are no suitable integers."),
             ("Олон гишүүнт бүрд ерөнхий үржигдэхүүн, квадратын ялгавар, тохирох хоёр тоог дарааллаар нь шалгаарай.", "For each one check in turn: a common factor, a difference of squares, two suitable numbers."),
             chk)


@F_.kind("find-the-mistake", 2, [((2, 1), (1, 3), 6, 1), ((3, 4), (1, 2), 6, 4), ((2, 3), (1, -4), -8, 3)])
def _(p, q, s, t):
    r = mul(p, q)
    assert s * t == r[0] * r[2] and s + t == r[1]
    ff = lambda a, b: f"${b2(*a)}{b2(*b)}$"
    return P(f"Дөлгөөн ${pol(r)}$ гурван гишүүнтийг задлахын тулд үржвэр нь ${r[0]*r[2]}$, нийлбэр нь ${r[1]}$ байх ${s}$ ба ${t}$ тоог зөв олоод, {ff((1, s), (1, t))} гэж бичсэн нь буруу. Зөв задаргааг бичээрэй.",
             f"To factor ${pol(r)}$, Dulguun correctly found the numbers ${s}$ and ${t}$ with product ${r[0]*r[2]}$ and sum ${r[1]}$, and wrote {ff((1, s), (1, t))}. That is wrong. Write the correct factoring.",
             ff(p, q), [(f"${r[0]}{b2(1, s)}{b2(1, t)}$", "ac-into-brackets", (f"Тэргүүлэх коэффициент таарсан ч сул гишүүн ${r[0]*s*t}$ болно.", f"The leading coefficient fits now, but the constant term becomes ${r[0]*s*t}$.")), (ff((p[0], q[1]), (1, p[1])), "swapped", ("Сул гишүүнүүдийн байр солигджээ. Дунд гишүүнийг шалгаарай.", "The constants are in the wrong brackets. Check the middle term.")),
                        (ff((r[0], s), (r[0], t)), "ac-into-brackets", (f"Хаалтыг нээвэл бүх гишүүн ${r[0]}$ дахин их гарна.", f"When you open the brackets, every term is ${r[0]}$ times too large."))],
             (f"${s}$ ба ${t}$ нь хаалтад шууд орохгүй, харин дунд гишүүнийг салгана: ${pol([r[0], s, 0])} {'+' if t > 0 else '-'} {lin(abs(t), 0)} {'+' if r[2] > 0 else '-'} {abs(r[2])}$. Бүлэглэвэл {ff(p, q)}.", f"The numbers ${s}$ and ${t}$ do not go into the brackets. They split the middle term: ${pol([r[0], s, 0])} {'+' if t > 0 else '-'} {lin(abs(t), 0)} {'+' if r[2] > 0 else '-'} {abs(r[2])}$. Grouping gives {ff(p, q)}."),
             ("Дөлгөөний хаалтуудыг нээж үзээрэй. Тэргүүлэх коэффициент нь хэд гарах вэ?", "Open Dulguun's brackets. What leading coefficient comes out?"),
             [same(f"({p[0]}*x+({p[1]}))*({q[0]}*x+({q[1]}))", sy(r)), same(f"{r[0]}*(x+({s}))*(x+({t}))*{r[0]}/{r[0]}", f"{r[0]}*x**2+({r[0]*(s+t)})*x+({r[0]*s*t})")])


@F_.kind("figure", 3, [0, 1, 2])
def _(i):
    A_, B_ = [(8, 4), (7, 4), (9, 4)][i]
    if i == 1:
        h = A_ - B_
        c = [(0, 0), (A_, 0), (B_, h), (0, h)]
    else:
        h = (A_ - B_) / 2
        c = [(0, 0), (A_, 0), (A_ - h, h), (h, h)]
    P_ = dict(zip("KLMN", c))
    la, lb = ("2a", "2b") if i == 2 else ("a", "b")
    objs = [seg("K", "L", la), seg("L", "M"), seg("M", "N", lb), seg("N", "K"), {"kind": "angle", "at": "L", "from": "M", "to": "K", "right": False}]
    P_["d1"] = (A_ - 1.75, .42)
    objs.append(note("d1", "45°"))
    if i == 1:
        objs.append({"kind": "angle", "at": "K", "from": "L", "to": "N", "right": True})
    else:
        P_["d2"] = (1.75, .42)
        objs += [{"kind": "angle", "at": "K", "from": "L", "to": "N", "right": False}, note("d2", "45°")]
    fig = geo_fig(P_, objs, height=140)
    den = [4, 2, 1][i]
    ans = "(a + b)(a - b)" if den == 1 else f"\\frac{{(a + b)(a - b)}}{{{den}}}"
    ht = ["\\frac{a - b}{2}", "a - b", "a - b"][i]
    area = ["\\frac{a + b}{2} \\cdot \\frac{a - b}{2}", "\\frac{a + b}{2} \\cdot (a - b)", "\\frac{2a + 2b}{2} \\cdot (a - b)"][i]
    w = [("\\frac{(a + b)(a - b)}{2}", ("Адил хажуут трапецын өндөр $a - b$ биш, түүний хагас.", "In an isosceles trapezoid the height is not $a - b$ but half of it.")), ("\\frac{(a + b)(a - b)}{4}", ("Нэг л өнцөг $45°$. Өндрийг $2$-т хуваах шаардлагагүй.", "Only one angle is $45°$. The height does not have to be halved.")), ("2(a + b)(a - b)", ("Трапецын талбайг олохдоо $2$-т хуваахаа мартжээ.", "The division by $2$ in the area of a trapezoid is missing."))][i]
    alt = lambda t: t if den == 1 else f"\\frac{{{t}}}{{{den}}}"
    ex = f"(a+b)*(a-b)/{den}"
    return P(f"Зурагт {'тэгш өнцөгт' if i == 1 else 'адил хажуут'} трапецын суурийн уртууд ба {'хурц өнцгийг' if i == 1 else 'доод суурийн өнцгүүдийг'} тэмдэглэжээ. Трапецын талбайг $a$, $b$-ээр илэрхийлж, гүйцэд задалсан хэлбэрээр бичээрэй.",
             f"The figure shows {'a trapezoid with two right angles' if i == 1 else 'an isosceles trapezoid'}, with the lengths of its bases and {'its acute angle' if i == 1 else 'the angles at the lower base'}. Write the area of the trapezoid in terms of $a$ and $b$, completely factored.",
             f"${ans}$", [(f"${w[0]}$", "height", w[1]), (f"${alt('(a - b)^2')}$", "wrong-operation", ("Хоёр суурийг хасжээ. Трапецын талбайд суурийн нийлбэр орно.", "The two bases were subtracted. The area of a trapezoid uses their sum.")), (f"${alt('(a + b)^2')}$", "wrong-operation", ("Өндөр нь суурийн нийлбэрээр биш, зөрүүгээр илэрхийлэгдэнэ.", "The height depends on the difference of the bases, not on their sum.")), (f"${alt('ab')}$", "wrong-operation", ("Хоёр суурийг хооронд нь үржүүлжээ. Өндрийг олоорой.", "The two bases were multiplied. Find the height."))],
             (f"$45°$ өнцөгтэй тэгш өнцөгт гурвалжны катетууд тэнцүү тул өндөр ${ht}$. Талбай ${area} = {ans}$.", f"A right triangle with a $45°$ angle has equal legs, so the height is ${ht}$. The area is ${area} = {ans}$."),
             ("Дээд суурийн үзүүрээс өндөр буулгаарай. Үүссэн гурвалжны катетууд ямар байх вэ?", "Drop a height from an end of the upper base. What are the legs of the triangle you get?"),
             [same([f"(a+b)/2*(a-b)/2", "(a+b)/2*(a-b)", "(2*a+2*b)/2*(2*a-2*b)/2"][i], ex)], fig=fig)


@F_.kind("direct", 3, [0, 1, 2])
def _(i):
    s, a, sq, wr, e = [
        ("x^2 + 6x + 9 - y^2", "(x + 3 - y)(x + 3 + y)", "(x + 3)^2 - y^2", [("(x - 3 - y)(x - 3 + y)", "sign"), ("(x + 3 - y)^2", "square-for-difference"), ("(x + 3)(x + 3 - y^2)", "stuck")], "(x+3)**2-y**2"),
        ("x^2 - y^2 + 10y - 25", "(x - y + 5)(x + y - 5)", "x^2 - (y - 5)^2", [("(x - y - 5)(x + y - 5)", "minus-inside"), ("(x - y + 5)^2", "square-for-difference"), ("(x - y)(x + y + 10y - 25)", "stuck")], "x**2-(y-5)**2"),
        ("4x^2 + 4x + 1 - 9y^2", "(2x + 1 - 3y)(2x + 1 + 3y)", "(2x + 1)^2 - (3y)^2", [("(2x + 1 - 9y)(2x + 1 + 9y)", "root-forgotten"), ("(2x + 1 - 3y)^2", "square-for-difference"), ("(2x - 1 - 3y)(2x - 1 + 3y)", "sign")], "(2*x+1)**2-(3*y)**2"),
    ][i]
    FB = {"square-for-difference": ("Квадратын ялгавар нэг хаалтын квадрат болохгүй. Нэг хаалтад хасах, нөгөөд нь нэмэх тэмдэг байна.", "A difference of squares is not the square of one bracket. One bracket has a minus and the other a plus."),
          "stuck": ("Хаалтыг нээвэл анхны илэрхийлэл гарахгүй. Эхлээд бүтэн квадрат гурван гишүүнтийг хайгаарай.", "Opening the brackets does not give the first expression. Look for a perfect-square trinomial first."),
          "sign": ("Бүтэн квадратын дунд гишүүний тэмдгийг шалгаарай.", "Check the sign of the middle term of the perfect square."),
          "minus-inside": ("Хасах тэмдгийг гаргахад хаалтан доторх тэмдэг солигдоно: $-y^2 + 10y - 25 = -(y - 5)^2$.", "Taking out the minus sign changes the signs inside: $-y^2 + 10y - 25 = -(y - 5)^2$."),
          "root-forgotten": ("$9y^2$ нь $9y$-ийн биш, $3y$-ийн квадрат.", "$9y^2$ is the square of $3y$, not of $9y$.")}
    py = lambda t: re.sub(r"(\d)([xy])", r"\1*\2", t.replace("^", "**").replace(")(", ")*("))
    assert all(sp.expand(sp.sympify(py(w)) - sp.sympify(e)) != 0 for w, _ in wr)
    return P(f"${s}$ илэрхийллийг хоёр хаалтын үржвэрт задлаарай.", f"Factor ${s}$ into two brackets.",
             f"${a}$", [(f"${w}$", t, FB[t]) for w, t in wr],
             (f"Гурван гишүүн нь бүтэн квадрат үүсгэнэ: ${sq}$. Энэ бол квадратын ялгавар тул ${a}$.", f"Three of the terms make a perfect square: ${sq}$. This is a difference of squares, so it equals ${a}$."),
             ("Хосоор биш, гурван гишүүнээр нь бүлэглэж үзээрэй.", "Instead of pairs, try grouping three of the terms."),
             [same(py(a), e), same(py(s), e)])


@F_.kind("direct", 2, [((1, 2), -7, 10, "x(x - 3)", "(x - 2)(x - 5)", "(x - 4)(x - 7)", "x(x + 3)"), ((1, -1), 6, 8, "(x + 1)(x + 3)", "(x + 2)(x + 4)", "(x + 3)(x + 5)", "(x - 1)(x + 3)"), ((2, 1), -9, 20, "2(x - 2)(2x - 3)", "(x - 4)(x - 5)", "(2x - 4)(2x - 3)", "2(x - 2)(2x + 3)")])
def _(u_, b, c, ans, w1, w2, w3):
    t = lin(*u_)
    py = lambda s: s.replace(")(", ")*(").replace("x(", "x*(").replace("2(", "2*(").replace("2x", "2*x")
    e = f"({py(t)})**2 + ({b})*({py(t)}) + {c}"
    p, q = next((p, b - p) for p in range(-9, 10) if p * (b - p) == c)
    return P(f"$({t})^2 {'+' if b > 0 else '-'} {abs(b)}({t}) + {c}$ илэрхийллийг гүйцэд задлаарай.", f"Factor $({t})^2 {'+' if b > 0 else '-'} {abs(b)}({t}) + {c}$ completely.",
             f"${ans}$", [(f"${w1}$", "substitution-not-undone", (f"$x$-ийн оронд ${t}$ байсан. Хариунд үүнийг буцааж тавиарай.", f"In place of $x$ there was ${t}$. Put it back into the answer.")),
                          (f"${w2}$", "not-finished" if i_(w2, e) else "sign", *([] if i_(w2, e) else [(f"${t}$-ийн тоог эсрэг тэмдэгтэй авчээ. Хаалт бүр дотор төсөөтэй гишүүдийг дахин нэгтгээрэй.", f"The number in ${t}$ was taken with the opposite sign. Combine the like terms in each bracket again.")])), (f"${w3}$", "sign")],
             (f"$t = {t}$ гэвэл ${pol([1, b, c], 't')} = {b2(1, p, 't')}{b2(1, q, 't')}$. Буцааж орлуулбал $({t} {'+' if p > 0 else '-'} {abs(p)})({t} {'+' if q > 0 else '-'} {abs(q)}) = {ans}$.", f"With $t = {t}$ this is ${pol([1, b, c], 't')} = {b2(1, p, 't')}{b2(1, q, 't')}$. Putting the bracket back gives $({t} {'+' if p > 0 else '-'} {abs(p)})({t} {'+' if q > 0 else '-'} {abs(q)}) = {ans}$."),
             ("Давтагдаж буй хаалтыг нэг үсгээр тэмдэглээрэй.", "Write one letter for the bracket that repeats."),
             [same(py(ans), e)])


def i_(s, e):
    """Is the factored text s equal to the expression e?"""
    py = s.replace(")(", ")*(").replace("x(", "x*(").replace("2(", "2*(").replace("2x", "2*x")
    return sp.expand(sp.sympify(py) - sp.sympify(e)) == 0


@F_.kind("figure", 3, [((-1, 3), -2, 1), ((2, 1), 3, None), ((-2, 4), -3, 1)])
def _(L, a, sgn):
    m, b = L
    S_ = mul([m, b], [1, -a])
    root = Q(-b, m)
    assert root > a if m < 0 else m * a + b >= 0
    h = lin(m, b)
    return P(f"$P(x,\\ y)$ цэг зурагт өгсөн шулуун дээр, $x$ тэнхлэгээс дээгүүр хөдөлнө. Тэгш өнцөгтийн доод тал $x$ тэнхлэг дээр, $(a,\\ 0)$-ээс $(x,\\ 0)$ хүртэл байрлана, $x > a$. Түүний баруун дээд орой нь $P$. Тэгш өнцөгтийн талбай ${pol(S_)}$ бол $a$ тоог олоорой.",
             f"The point $P(x,\\ y)$ moves along the line in the figure, above the $x$-axis. The lower side of a rectangle lies on the $x$-axis from $(a,\\ 0)$ to $(x,\\ 0)$, where $x > a$, and its upper right corner is $P$. The area of the rectangle is ${pol(S_)}$. Find the number $a$.",
             n(a), [(n(-a), "sign", ("Өргөн нь $x - a$. Хоёр дахь хаалтыг яг $x - a$ хэлбэртэй жишээрэй.", "The width is $x - a$. Compare the second bracket with exactly $x - a$.")), (n(root), "wrong-factor", ("Энэ нь шулуун $x$ тэнхлэгийг огтлох цэгийн $x$ координат. Нөгөө хаалтыг хараарай.", "That is where the line crosses the $x$-axis. Look at the other bracket.")), (n(S_[2]), "constant-read", ("Энэ нь талбайн олон гишүүнтийн сул гишүүн. Олон гишүүнтийг задлаарай.", "That is the constant term of the area. Factor the polynomial.")), (n(b), "halfway", ("Энэ нь шулуун $y$ тэнхлэгийг огтлох цэгийн $y$ координат.", "That is where the line crosses the $y$-axis."))],
             (f"Графикаас $y = {h}$. Энэ нь тэгш өнцөгтийн өндөр. ${pol(S_)} = ({h}){b2(1, -a)}$ тул өргөн $x - a = {lin(1, -a)}$, $a = {a}$.", f"From the graph $y = {h}$, and this is the height of the rectangle. ${pol(S_)} = ({h}){b2(1, -a)}$, so the width is $x - a = {lin(1, -a)}$ and $a = {a}$."),
             ("Өндрийг графикаас бичээд, талбайг тэр хаалттай үржвэрт задлаарай.", "Write the height from the graph and factor the area with that bracket."),
             [same(f"(({m})*x+{b})*(x-({a}))", sy(S_))], fig=plane(lines=[(m, b)]))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Загвар ба геометр", "Models and geometry"),
         ("Хэмжээг үсгээр тэмдэглэж, олон гишүүнтийг бичээд, асуултад тохирох хэлбэрт оруулна.", "Name the quantity with a letter, write the polynomial and put it in the form that answers the question."),
         ("Үнэ, нэгж, зай, эзлэхүүн, тооллын бодлогыг олон гишүүнтээр загварчлах.", "Model prices, units, distances, solids and counting problems with polynomials."),
         ("Олон гишүүд хорогдож болно. Хялбарчилсны дараа юу үлдэхийг хараарай.", "Many terms may cancel. See what is left after you simplify."))


@G.kind("modelling", 2, [(4, 20), (1, 10), (9, 30)])
def _(d, p):
    return P(f"Тасалбарын үнийг эхлээд $p\\%$-иар нэмж, дараа нь шинэ үнийг мөн $p\\%$-иар хямдруулав. Эцсийн үнэ анхныхаас ${d}\\%$-иар бага болжээ. $p$-г олоорой.", f"The price of a ticket was first raised by $p\\%$, and then the new price was lowered by the same $p\\%$. The final price was ${d}\\%$ below the first one. Find $p$.",
             n(p), [(n(0), "cancel", ("Нэмсэн ба хямдруулсан хувь бие биеэ устгахгүй: хоёр дахь хувийг өссөн үнээс боддог.", "The two changes do not cancel: the second percentage is taken from the raised price.")), (n(math.isqrt(d)), "percent-as-number", ("Хувийг бутархай болгоогүй байна. $p\\%$ нь $\\frac{p}{100}$.", "The percentage was not turned into a fraction. $p\\%$ is $\\frac{p}{100}$.")), (n(Q(d, 2)), "linear-pattern", ("Бууралтыг хоёр алхамд хувааж болохгүй. Үржүүлэгчдийг нь бичээрэй.", "The loss cannot be shared between the two steps. Write the two multipliers.")), (n(d), "wrong-question", ("Энэ нь нийт бууралт. Нэг алхмын хувийг асуусан.", "That is the total loss. The question asks for the percentage of one step."))],
             (f"$r = \\frac{{p}}{{100}}$ гэвэл үнэ $(1 + r)(1 - r) = 1 - r^2$ үржүүлэгчээр өөрчлөгдөнө. $r^2 = \\frac{{{d}}}{{100}}$ тул $r = \\frac{{{p//10}}}{{10}}$, $p = {p}$.", f"With $r = \\frac{{p}}{{100}}$ the price is multiplied by $(1 + r)(1 - r) = 1 - r^2$. $r^2 = \\frac{{{d}}}{{100}}$, so $r = \\frac{{{p//10}}}{{10}}$ and $p = {p}$."),
             ("$r = \\frac{p}{100}$ гээд хоёр үржүүлэгчийг хооронд нь үржүүлээрэй.", "Let $r = \\frac{p}{100}$ and multiply the two multipliers."),
             [f"Eq((1+Rational({p},100))*(1-Rational({p},100)), 1-Rational({d},100))"])


@G.kind("explain", 2, [((1, 5, 6),), ((1, 7, 10),), ((2, 9, 4),)])
def _(c):
    r = [c[0], 10 * c[1], 100 * c[2]]
    return P(f"Тэгш өнцөгтийн талбай ${pol(c)}$ см², энд $x$ нь см-ээр хэмжсэн урт. Одоо яг тэр уртыг мм-ээр хэмжиж $x$ гэж тэмдэглэе. Тэр тэгш өнцөгтийн талбайг мм²-ээр илэрхийлэх олон гишүүнтийг стандарт хэлбэрт бичээрэй.",
             f"The area of a rectangle is ${pol(c)}$ cm², where $x$ is a length measured in centimetres. Now measure the same length in millimetres and call that number $x$. Write the polynomial that gives the area of the same rectangle in mm², in standard form.",
             pm(r), [(pm([10 * t for t in c]), "units", ("$1$ см² нь $10$ мм² биш, $100$ мм². Мөн $x$ өөрөө өөрчлөгдсөн.", "$1$ cm² is not $10$ mm² but $100$ mm². And $x$ itself has changed.")), (pm([100 * t for t in c]), "units", ("Талбайн нэгжийг солисон ч $x$-ийг см-ээр үлдээжээ. $x$ мм нь $\\frac{x}{10}$ см.", "The unit of area was changed, but $x$ was left in centimetres. $x$ mm is $\\frac{x}{10}$ cm.")),
                     (pm([c[0], 10 * c[1], 10 * c[2]]), "units", ("Сул гишүүн нь см²-ээр хэмжсэн талбай. $1$ см² нь $100$ мм².", "The constant term is an area in cm². $1$ cm² is $100$ mm².")), (pm(c), "units", ("Коэффициентүүд нэгжээс хамаарна.", "The coefficients depend on the units."))],
             (f"$x$ мм нь $\\frac{{x}}{{10}}$ см, $1$ см² нь $100$ мм². $100\\left({'2 \\cdot ' if c[0] == 2 else ''}\\frac{{x^2}}{{100}} + {c[1]} \\cdot \\frac{{x}}{{10}} + {c[2]}\\right) = {pol(r)}$.", f"$x$ mm is $\\frac{{x}}{{10}}$ cm, and $1$ cm² is $100$ mm². $100\\left({'2 \\cdot ' if c[0] == 2 else ''}\\frac{{x^2}}{{100}} + {c[1]} \\cdot \\frac{{x}}{{10}} + {c[2]}\\right) = {pol(r)}$."),
             ("Шинэ $x$ нь мм-ээр өгөгдсөн. Түүнийг эхлээд см-ээр илэрхийлээрэй.", "The new $x$ is in millimetres. First write it in centimetres."),
             [same(f"100*({c[0]}*(x/10)**2 + {c[1]}*(x/10) + {c[2]})", sy(r))])


@G.kind("figure", 3, [((-3, 0), (3, 0), 24), ((-1, 0), (5, 0), 12), ((-4, 1), (2, 1), -24)])
def _(A0, B0, D):
    k = 2 * (B0[0] - A0[0])
    c0 = A0[0] ** 2 - B0[0] ** 2
    x = Q(D - c0, k)
    assert x.q == 1
    sq = lambda t: f"(x {'-' if t > 0 else '+'} {abs(t)})^2"
    mid = Q(A0[0] + B0[0], 2)
    Lx = pol([k, c0])
    return P(f"Зурагт $A$ ба $B$ цэг байна. $P(x,\\ y)$ цэгийн хувьд $PA^2 - PB^2 = {D}$. $P$ цэгийн $x$ координатыг олоорой.", f"The figure shows the points $A$ and $B$. For a point $P(x,\\ y)$ it is known that $PA^2 - PB^2 = {D}$. Find the $x$-coordinate of $P$.",
             n(x), [(n(mid), "halfway", ("Энэ нь $AB$-ийн дундаж цэгийн $x$ координат. Тэнд ялгавар $0$ байна.", "That is the $x$-coordinate of the midpoint of $AB$. There the difference is $0$.")), (n(2 * mid - x), "swapped", ("Ялгаврыг эсрэгээр авчээ: $PB^2 - PA^2$.", "The difference was taken the other way round: $PB^2 - PA^2$.")), (n(Q(2 * (D - c0), k)), "middle-not-doubled", ("Квадратуудын дунд гишүүн $2ab$ гэдгийг шалгаарай.", "Check that the middle terms of the squares are $2ab$."))],
             (f"$y$ агуулсан гишүүд хорогдоно. ${sq(A0[0])} - {sq(B0[0])} = {Lx}$. ${Lx} = {D}$ тул $x = {rat(x)}$, $y$ нь дурын тоо.", f"The terms with $y$ cancel. ${sq(A0[0])} - {sq(B0[0])} = {Lx}$. From ${Lx} = {D}$ we get $x = {rat(x)}$, and $y$ can be any number."),
             ("Хоёр зайн квадратыг бичээд хасаарай. $y$ агуулсан гишүүд юу болох вэ?", "Write the squares of the two distances and subtract. What happens to the terms with $y$?"),
             [same(f"(x-({A0[0]}))**2+(y-{A0[1]})**2-(x-({B0[0]}))**2-(y-{B0[1]})**2", f"{k}*x+({c0})"), *[f"Eq({(x - A0[0]) ** 2 + (yy - A0[1]) ** 2 - (x - B0[0]) ** 2 - (yy - B0[1]) ** 2}, {D})" for yy in (0, 5)]],
             fig=plane(points=[(*A0, "A"), (*B0, "B")]))


@G.kind("figure", 3, [("n + 1", lambda t: t + 1, (3, -4), "(n - 1)"), ("n + 2", lambda t: t + 2, (3, -2), "n"), ("2n", lambda t: 2 * t, (5, -6), "(2n - 2)")])
def _(lab, H, f, side):
    ans = f"2(n - 2)({pol(f, 'n')})"
    val = lambda t: 2 * (t - 2) * (f[0] * t + f[1])
    for t in range(3, 8):
        h = H(t)
        k = sum(1 for a in range(t) for b in range(t) for c in range(h) if (a in (0, t - 1)) + (b in (0, t - 1)) + (c in (0, h - 1)) == 1)
        assert k == val(t), (t, k, val(t))
    hs = lab.replace("2n", "2*n")
    tot = [2 * f[0], 2 * f[1]]
    sd = side.strip("()")
    fig = box_fig(3, 3, 4, labels=("n", "n", lab), height=180)
    s4 = f"4(n - 2){side}"
    inner = {"(n - 1)": "2n - 4 + 4n - 4", "n": "2n - 4 + 4n", "(2n - 2)": "2n - 4 + 8n - 8"}[side]
    wr = [(f"(n - 2)({pol(tot, 'n')})", "not-finished"), (f"2(n - 2)({pol([f[0], f[1] + 4], 'n')})" if f[1] != -4 else f"{2 * f[0]}n(n - 2)", "edges-counted", ("Ирмэг дагуух кубуудыг тооцооноос бүрэн хасаагүй байна. Тэднийх хоёр буюу түүнээс олон тал нь будагтай.", "The cubes along the edges are not fully left out. They have two or more painted faces.")), ("2(n - 2)^2", "part-forgotten", ("Зөвхөн дээд, доод талыг тооцжээ. Хажуугийн дөрвөн тал бас бий.", "Only the top and the bottom were counted. There are four side faces too."))]
    return P("Ирмэгүүд нь зурагт өгсөн урттай модон тэгш өнцөгт параллелепипедийн бүх талыг будаад, $1$ нэгж ирмэгтэй кубуудад хуваав, $n \\ge 3$. Яг нэг тал нь будагтай кубийн тоог $n$-ээр илэрхийлж, гүйцэд задалсан хэлбэрээр бичээрэй.",
             "All the faces of a wooden rectangular box are painted. Its edges have the lengths given in the figure. Then it is cut into cubes with edge $1$, where $n \\ge 3$. Write the number of cubes with exactly one painted face in terms of $n$, completely factored.",
             f"${ans}$", [(f"${w[0]}$", *w[1:]) for w in wr],
             (f"Дээд, доод тал тус бүрд $(n - 2)^2$, хажуугийн дөрвөн тал тус бүрд $(n - 2){side}$ ийм куб бий. $2(n - 2)^2 + {s4} = (n - 2)({inner}) = {ans}$.", f"The top and the bottom have $(n - 2)^2$ such cubes each, and each of the four side faces has $(n - 2){side}$. $2(n - 2)^2 + {s4} = (n - 2)({inner}) = {ans}$."),
             ("Тал бүр дээр ирмэгт хүрээгүй кубуудыг тоолоорой. Дараа нь нийтлэг хаалтыг гаргаарай.", "On each face count the cubes that do not touch an edge. Then take out the common bracket."),
             [same(f"2*(n-2)**2 + 4*(n-2)*({hs}-2)", f"2*(n-2)*({f[0]}*n+({f[1]}))")], fig=fig)


@G.kind("modelling", 3, [(2, 13), (3, 11), (4, 10)])
def _(k, m):
    inc = (m + k) * (m + k - 1) - m * (m - 1)
    c = [2 * k, k * k - k]
    assert c[0] * m + c[1] == inc
    return P(f"Лигт баг бүр бусад баг бүртэй нэг удаа талбайдаа, нэг удаа зочноор тоглоно. Дараа жил нь ${k}$ шинэ баг нэмэгдэхэд нийт тоглолтын тоо {W(inc, 'ins')} өсөв. Эхний жил хэдэн баг тоглосон бэ?",
             f"In a league every team plays every other team once at home and once away. The next year ${k}$ new teams joined, and the total number of games grew by ${inc}$. How many teams played in the first year?",
             n(m), [(n(m + k), "wrong-question", ("Энэ нь дараа жилийн багийн тоо.", "That is the number of teams in the next year.")), (n(Q(inc, 2 * k)) if Q(inc, 2 * k).q == 1 else n(m + k + 1), "terms-forgotten" if Q(inc, 2 * k).q == 1 else "arith", ("Шинэ багуудын хоорондын тоглолтыг тооцоогүй байна.", "The games between the new teams are left out.") if Q(inc, 2 * k).q == 1 else ("Тооцоогоо шалгаарай: эхний жилийн тоглолтын тоог бодоод нэмэгдлийг нэмж үзээрэй.", "Check it: work out the games of the first year and add the growth.")),
                    (n(m - 1), "arith", ("Тоглолтын тоог $n(n + 1)$ гэж авчээ. $n$ баг байвал баг бүр $n - 1$ өрсөлдөгчтэй.", "This counts $n(n + 1)$ games. With $n$ teams each team has $n - 1$ opponents."))],
             (f"$n$ баг байвал $n(n - 1)$ тоглолт болно. $(n + {k})(n + {k-1}) - n(n - 1) = {pol(c, 'n')} = {inc}$, эндээс $n = {m}$.", f"With $n$ teams there are $n(n - 1)$ games. $(n + {k})(n + {k-1}) - n(n - 1) = {pol(c, 'n')} = {inc}$, so $n = {m}$."),
             ("$n$ багтай үед нийт хэдэн тоглолт болохыг үржвэрээр бичээрэй.", "Write the number of games for $n$ teams as a product."),
             [same(f"(n+{k})*(n+{k-1})-n*(n-1)", sy(c, "n")), f"Eq({(m - 1 + k) * (m + k)} - {(m - 1) * m}, {inc})", f"Eq({(m+k)*(m+k-1)} - {m*(m-1)}, {inc})"])


@G.kind("figure", 3, [((1, 2), (-1, 4), 50), ((2, -1), (-2, 5), 30), ((-1, 3), (1, 2), 40)])
def _(f, g, t):
    s, d = f[1] + g[1], [f[0] - g[0], f[1] - g[1]]
    assert f[0] + g[0] == 0
    F1, G1 = f[0] * t + f[1], g[0] * t + g[1]
    v = F1 ** 2 - G1 ** 2
    dv = d[0] * t + d[1]
    assert v == s * dv
    return P(f"Зурагт $f$ ба $g$ шугаман функцийн графикийг өгөв. $(f({t}))^2 - (g({t}))^2$-ын утгыг олоорой.", f"The figure shows the graphs of the linear functions $f$ and $g$. Find the value of $(f({t}))^2 - (g({t}))^2$.",
             n(v), [(n(dv ** 2), "square-of-difference", ("Ялгаврын квадрат нь квадратын ялгавар биш.", "The square of the difference is not the difference of the squares.")), (n(dv), "halfway", (f"Энэ нь $f({t}) - g({t})$. Нийлбэрээр нь үржүүлээрэй.", f"That is $f({t}) - g({t})$. Multiply it by the sum.")), (n(-v), "sign", ("Хасах дарааллыг сольжээ.", "The order of the subtraction was changed.")), (n(F1 ** 2 + G1 ** 2), "wrong-operation", ("Квадратуудыг нэмжээ.", "The squares were added."))],
             (f"$f(x) = {lin(*f)}$, $g(x) = {lin(*g)}$. $f(x) + g(x) = {s}$ нь тогтмол, $f({t}) - g({t}) = {F1} - {par(G1)} = {dv}$. Үржвэр нь ${s} \\cdot {par(dv)} = {v}$.", f"$f(x) = {lin(*f)}$ and $g(x) = {lin(*g)}$. The sum $f(x) + g(x) = {s}$ is constant, and $f({t}) - g({t}) = {F1} - {par(G1)} = {dv}$. The product is ${s} \\cdot {par(dv)} = {v}$."),
             ("Квадратын ялгаврыг задлаарай. $f(x) + g(x)$ нийлбэр юу болох вэ?", "Factor the difference of squares. What is the sum $f(x) + g(x)$?"),
             [f"Eq(({F1})**2 - ({G1})**2, {v})", f"Eq(({f[0]}*{t}+({f[1]}))+({g[0]}*{t}+({g[1]})), {s})"], fig=plane(lines=[(*f, "f"), (*g, "g")]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Баталгаа, батламж, холимог бодлого", "Proofs, claims and mixed problems"),
         ("Нийлбэр, үржвэр хоёр хэлбэрийн аль нь асуултад хариулахыг бодоорой.", "Think about which form, the sum or the product, answers the question."),
         ("Задалсан хэлбэрийг хуваагдал, баталгаа, талбайн бодлогод ашиглах.", "Use the factored form for divisibility, proofs and areas."),
         ("Үржвэр хуваагдлыг, бүтэн квадратыг харуулна. Нийлбэр коэффициентийг харуулна.", "A product shows divisibility and perfect squares. A sum shows the coefficients."))

SQD = [
    ("Дараалсан хоёр сондгой натурал тооны квадратуудын ялгавар (ихээс нь багыг хасахад) $8$-д хуваагдана.", "The difference of the squares of two consecutive odd natural numbers, the greater minus the smaller, is divisible by $8$.", 0,
     ("$(2n + 1)^2 - (2n - 1)^2 = 2 \\cdot 4n = 8n$. Энэ нь үргэлж $8$-д хуваагдана.", "$(2n + 1)^2 - (2n - 1)^2 = 2 \\cdot 4n = 8n$. This is always divisible by $8$."),
     ("$3^2 - 1^2$, $5^2 - 3^2$, $7^2 - 5^2$-ыг бодоорой. Үл хуваагдах нь бий юу?", "Work out $3^2 - 1^2$, $5^2 - 3^2$, $7^2 - 5^2$. Is there one that is not divisible?"), ("$3^2 - 1^2 = 8$ хуваагдана.", "$3^2 - 1^2 = 8$ is divisible."), [(2 * t + 1, 2 * t - 1) for t in range(1, 30)], 8, same("(2*n+1)**2-(2*n-1)**2", "8*n")),
    ("Дараалсан хоёр натурал тооны квадратуудын ялгавар (ихээс нь багыг хасахад) тэгш тоо байна.", "The difference of the squares of two consecutive natural numbers, the greater minus the smaller, is an even number.", 2,
     ("$(n + 1)^2 - n^2 = 2n + 1$. Энэ нь үргэлж сондгой.", "$(n + 1)^2 - n^2 = 2n + 1$. This is always odd."),
     ("$2^2 - 1^2 = 3$ тэгш биш.", "$2^2 - 1^2 = 3$ is not even."), ("Тэгш гарах жишээ байхгүй: нэг квадрат нь тэгш, нөгөө нь сондгой.", "There is no example with an even result: one square is even and the other odd."), [(t + 1, t) for t in range(1, 40)], 2, same("(n+1)**2-n**2", "2*n+1")),
    ("Зөрүү нь $3$ байх хоёр натурал тооны квадратуудын ялгавар (ихээс нь багыг хасахад) $9$-д хуваагдана.", "The difference of the squares of two natural numbers that differ by $3$, the greater minus the smaller, is divisible by $9$.", 1,
     ("$(n + 3)^2 - n^2 = 3(2n + 3)$. $n = 3$ үед $27$ хуваагдана, $n = 1$ үед $15$ хуваагдахгүй.", "$(n + 3)^2 - n^2 = 3(2n + 3)$. For $n = 3$ it is $27$, which is divisible, but for $n = 1$ it is $15$, which is not."),
     ("$4^2 - 1^2 = 15$ нь $9$-д хуваагдахгүй.", "$4^2 - 1^2 = 15$ is not divisible by $9$."), ("$6^2 - 3^2 = 27$ нь $9$-д хуваагдана.", "$6^2 - 3^2 = 27$ is divisible by $9$."), [(t + 3, t) for t in range(1, 30)], 9, same("(n+3)**2-n**2", "3*(2*n+3)")),
]


@H.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, f1, f2, V, d, chk = SQD[i]
    R = [(a * a - b * b) % d == 0 for a, b in V]
    assert (all(R), any(R)) == [(True, True), (False, True), (False, False)][k]
    return claim(mn, en, k, why, (f1, f2), ("Тоонуудыг $n$-ээр тэмдэглээд ялгаврыг хялбарчлаарай.", "Name the numbers with $n$ and simplify the difference."), [chk])


PRF = [
    ("Дараалсан хоёр тэгш тооны үржвэр дээр $1$ нэмэхэд сондгой тооны квадрат гарна.", "If $1$ is added to the product of two consecutive even numbers, the result is the square of an odd number.",
     ["$2n(2n + 2) + 1$", "$4n^2 + 4n + 1$", "$(\\ ?\\ )^2$"], "2n + 1", "4*n**2+4*n+1", "(2*n+1)**2",
     [("2n + 2", "sign", ("Энэ илэрхийллийн квадрат $4n^2 + 8n + 4$ болно.", "The square of that is $4n^2 + 8n + 4$.")), ("4n + 1", "root-forgotten", ("$4n^2$ нь $4n$-ийн биш, $2n$-ийн квадрат.", "$4n^2$ is the square of $2n$, not of $4n$.")), ("n + 1", "root-forgotten", ("Энэ илэрхийллийн квадрат $n^2$-ээс эхэлнэ.", "The square of that starts with $n^2$."))],
     ("$4n^2 = (2n)^2$, $4n = 2 \\cdot 2n \\cdot 1$, $1 = 1^2$ тул $4n^2 + 4n + 1 = (2n + 1)^2$. $2n + 1$ нь сондгой.", "$4n^2 = (2n)^2$, $4n = 2 \\cdot 2n \\cdot 1$ and $1 = 1^2$, so $4n^2 + 4n + 1 = (2n + 1)^2$. The number $2n + 1$ is odd.")),
    ("Сондгой тооны квадратаас $1$-ийг хасахад $8$-д хуваагдана.", "If $1$ is subtracted from the square of an odd number, the result is divisible by $8$.",
     ["$(2n + 1)^2 - 1$", "$4n^2 + 4n$", "$4n \\cdot (\\ ?\\ )$", ("$n$ ба түүний дараагийн тооны нэг нь тэгш тул үржвэр $8$-д хуваагдана.", "One of $n$ and the number after it is even, so the product is divisible by $8$.")], "n + 1", "4*n**2+4*n", "4*n*(n+1)",
     [("4n", "one-term-divided", ("$4n \\cdot 4n = 16n^2$. Хаалтыг нээж шалгаарай.", "$4n \\cdot 4n = 16n^2$. Open the brackets and check.")), ("n + 4", "one-term-divided", ("Хоёр дахь гишүүнийг $4n$-д хуваагаагүй байна.", "The second term was not divided by $4n$.")), ("n", "one-term-divided", ("$\\frac{4n}{4n} = 1$. Энэ гишүүн алга болохгүй.", "$\\frac{4n}{4n} = 1$. That term does not disappear."))],
     ("$4n^2 + 4n = 4n(n + 1)$. $n$ ба $n + 1$-ийн нэг нь тэгш тул үржвэр $4 \\cdot 2 = 8$-д хуваагдана.", "$4n^2 + 4n = 4n(n + 1)$. One of $n$ and $n + 1$ is even, so the product is divisible by $4 \\cdot 2 = 8$.")),
    ("Дараалсан хоёр натурал тооны квадратуудын нийлбэр дээр тэдгээрийн үржвэрийн квадратыг нэмэхэд бүтэн квадрат гарна.", "If the square of the product of two consecutive natural numbers is added to the sum of their squares, the result is a perfect square.",
     ["$n^2 + (n + 1)^2 + (n(n + 1))^2$", ("$2t + 1 + t^2$, энд $t = n^2 + n$", "$2t + 1 + t^2$, where $t = n^2 + n$"), "$(\\ ?\\ )^2$"], "n^2 + n + 1", "n**2+(n+1)**2+(n*(n+1))**2", "(n**2+n+1)**2",
     [("n^2 + n", "halfway", ("Энэ нь $t$. Харин $2t + 1 + t^2 = (t + 1)^2$.", "That is $t$. But $2t + 1 + t^2 = (t + 1)^2$.")), ("2n^2 + 2n + 1", "wrong-operation", ("Энэ нь зөвхөн хоёр квадратын нийлбэр.", "That is only the sum of the two squares.")), ("n^2 + 1", "middle-term-lost", ("$t = n^2 + n$-ийг бүтнээр нь орлуулаарай.", "Put in the whole of $t = n^2 + n$."))],
     ("$n^2 + (n + 1)^2 = 2n^2 + 2n + 1 = 2t + 1$. Нийлбэр нь $t^2 + 2t + 1 = (t + 1)^2 = (n^2 + n + 1)^2$.", "$n^2 + (n + 1)^2 = 2n^2 + 2n + 1 = 2t + 1$. The total is $t^2 + 2t + 1 = (t + 1)^2 = (n^2 + n + 1)^2$.")),
]


@H.kind("explain", 3, [0, 1, 2])
def _(i):
    mn, en, rows, ans, e1, e2, wr, why = PRF[i]
    T = st(rows, h2=("Бичсэн зүйл", "What is written"))
    tail = [("сөрөг биш бүхэл тоо", "a non-negative integer"), ("сөрөг биш бүхэл тоо", "a non-negative integer"), ("натурал тоо", "a natural number")][i]
    return P(f"«{mn}» Үүний баталгааг хүснэгтэд өгөв, $n$ нь {tail[0]}.{T[0]}«?» тэмдгийн оронд байх, эерэг коэффициенттэй олон гишүүнтийг бичээрэй.", f"“{en}” The table gives a proof, where $n$ is {tail[1]}.{T[1]}Write the polynomial with positive coefficients that stands in place of “?”.",
             f"${ans}$", [(f"${w}$", t, f) for w, t, f in wr], why,
             ("Өмнөх алхмын илэрхийллийг задлаарай.", "Factor the expression in the step before it."), [same(e1, e2), *[f"Eq({sp.sympify(e1).subs('n', v)}, {sp.sympify(e2).subs('n', v)})" for v in (3, 8)]])


@H.kind("explain", 3, [(4, 2, 6, 8, 2, 4), (9, 3, -1, -12, 3, -4), (25, 5, 3, -10, 5, -2)])
def _(B0, b, m, c, p, q):
    assert B0 == b * b and p + q == m and p * q == c
    t = lambda v: f"{b}^x {'+' if v > 0 else '-'} {abs(v)}"
    mid = "" if abs(m) == 1 else f"{abs(m)} \\cdot "
    ans = f"({t(p)})({t(q)})"
    s = f"{B0}^x {'+' if m > 0 else '-'} {mid}{b}^x {'+' if c > 0 else '-'} {abs(c)}"
    py = lambda s_: s_.replace("^x", "**x")
    return P(f"${s}$ илэрхийллийг $({b}^x + p)({b}^x + q)$ хэлбэрийн үржвэрт задлаарай. $p$, $q$ нь бүхэл тоо.", f"Factor ${s}$ into a product of the form $({b}^x + p)({b}^x + q)$, where $p$ and $q$ are integers.",
             f"${ans}$", [(f"$({t(-p)})({t(-q)})$", "sign"), (f"$({t(1 if c > 0 else -1)})({t(abs(c))})$", "sum", (f"Үржвэр нь ${c}$ боловч нийлбэр нь ${m}$ биш.", f"The product is ${c}$, but the sum is not ${m}$.")), (f"$({t(p*1)})({t(q)[:-len(str(abs(q)))]}{abs(q)+1})$", "product", (f"Тоонуудын үржвэр ${c}$ болж байгаа эсэхийг шалгаарай.", f"Check whether the product of the numbers is ${c}$.")), (f"$({t(p)})({t(-q)})$", "sign")],
             (f"${B0}^x = ({b}^2)^x = ({b}^x)^2$. $t = {b}^x$ гэвэл ${pol([1, m, c], 't')} = {b2(1, p, 't')}{b2(1, q, 't')}$. Иймд ${ans}$.", f"${B0}^x = ({b}^2)^x = ({b}^x)^2$. With $t = {b}^x$ this is ${pol([1, m, c], 't')} = {b2(1, p, 't')}{b2(1, q, 't')}$. So the answer is ${ans}$."),
             (f"${B0}^x$-ийг ${b}^x$-ээр илэрхийлээрэй.", f"Write ${B0}^x$ in terms of ${b}^x$."),
             [same(f"(t+({p}))*(t+({q}))", sy([1, m, c], "t")), *[f"Eq({B0 ** v + m * b ** v + c}, {(b ** v + p) * (b ** v + q)})" for v in (1, 2, 3)]])


@H.kind("figure", 2, [((9, 18), (2, 4), (3, 6)), ((9, 9), (8, 8), (6, 6)), ((18, 9), (4, 2), (6, 3))])
def _(p, q, s):
    r = [Q(t, 2) for t in mul(p, q)]
    assert r == mul(s, s)
    k = Q(p[0], q[0])
    w, h = 6.4, 6.4 / float(k)
    pts = {"K": (0, 0), "L": (w * .36, h / 2), "M": (w, 0), "N": (w * .36, -h / 2), "O": (w * .36, 0)}
    fig = geo_fig(pts, [polygon("K", "L", "M", "N"), seg("K", "M", dashed=True), seg("L", "N", dashed=True), {"kind": "angle", "at": "O", "from": "M", "to": "L", "right": True}], height=170 if k < 2 else 110)
    g = math.gcd(*s)
    base = [Q(t, g) for t in s]
    c = lambda v: f"{math.gcd(*v)}({pol([Q(t, math.gcd(*v)) for t in v])})"
    return P(f"Зурагт перпендикуляр хоёр диагональтай дөрвөн өнцөгтийг үзүүлэв. Диагоналиуд нь $({pol(p)})$ см ба $({pol(q)})$ см, $x > 0$. Энэ дөрвөн өнцөгттэй тэнцүү талбайтай квадратын талыг $x$-ээр илэрхийлж, хаалтгүй бичээрэй.",
             f"The quadrilateral in the figure has perpendicular diagonals of $({pol(p)})$ cm and $({pol(q)})$ cm, where $x > 0$. A square has the same area as this quadrilateral. Write the side of the square in terms of $x$, without brackets.",
             u(pol(s), "см", "cm"), [(u(pol(r), "см", "cm"), "halfway", ("Энэ нь талбай. Квадратын талыг асуусан.", "That is the area. The question asks for the side of the square.")), (u(pol([Q(a + b, 2) for a, b in zip(p, q)]), "см", "cm"), "mean", ("Диагоналиудын дунджийг авчээ. Талбайгаар нь бодоорой.", "This is the mean of the diagonals. Work with the area.")), (u(pol([Q(t, 2) for t in r]), "см", "cm"), "half-as-root", ("Талбайг $2$-т хуваажээ. Квадратын тал нь талбайн язгуур.", "The area was divided by $2$. The side of a square is the root of its area.")), (u(pol([Q(t, 2) for t in s]), "см", "cm"), "arith")],
             (f"Талбай нь диагоналиудын үржвэрийн хагас: $\\frac{{1}}{{2}} \\cdot {c(p)} \\cdot {c(q)} = {g*g}({pol(base)})^2 = ({pol(s)})^2$. Квадратын тал ${pol(s)}$ см.", f"The area is half of the product of the diagonals: $\\frac{{1}}{{2}} \\cdot {c(p)} \\cdot {c(q)} = {g*g}({pol(base)})^2 = ({pol(s)})^2$. The side of the square is ${pol(s)}$ cm."),
             ("Диагоналиуд нь перпендикуляр бол талбай нь үржвэрийнх нь хагас. Диагональ бүрийг задлаарай.", "With perpendicular diagonals the area is half of their product. Factor each diagonal."),
             [same(f"{sy(p)}*{sy(q)}/2", f"{sy(s)}**2")], fig=fig)


@H.kind("reverse", 3, [((3, -2), 15), ((-4, 3), 20), ((5, -3), -10)])
def _(ab, c2):
    a, b = ab
    A1 = [1, a + b, a * b]
    ok = [t for t in ab if c2 % abs(t) == 0]
    assert ok == [a]
    o = c2 // a
    k = a + o
    ks = [t + c2 // t for t in ab if c2 % abs(t) == 0]
    assert len(ks) == 1
    return P(f"${pol(A1)}$ ба $x^2 + px {'+' if c2 > 0 else '-'} {abs(c2)}$ гурван гишүүнтийн задаргаанд нэг ижил хаалт байв. Бүх хаалтын коэффициентүүд бүхэл тоо. $p$-г олоорой.", f"The factorings of ${pol(A1)}$ and $x^2 + px {'+' if c2 > 0 else '-'} {abs(c2)}$ share one bracket. All the coefficients in the brackets are integers. Find $p$.",
             f"$p = {k}$", [(f"$p = {-k}$", "sign"), (f"$p = {o}$", "halfway", ("Энэ нь хоёр дахь гурван гишүүнтийн нөгөө хаалтын тоо. $p$ нь хоёр тооны нийлбэр.", "That is the number in the other bracket of the second trinomial. $p$ is the sum of the two numbers.")), (f"$p = {a}$", "halfway", ("Энэ нь ерөнхий хаалтын тоо.", "That is the number in the shared bracket.")), (f"$p = {a - o}$", "sign", ("Хоёр тоог нэмэх ёстой.", "The two numbers have to be added."))],
             (f"${pol(A1)} = {b2(1, a)}{b2(1, b)}$. Ерөнхий хаалтын тоо {W(c2, 'acc')} хуваах ёстой: ${b}$ хуваахгүй, ${a}$ хуваана. ${c2} = {a} \\cdot {par(o)}$ тул $p = {a} {'+' if o > 0 else '-'} {abs(o)} = {k}$.", f"${pol(A1)} = {b2(1, a)}{b2(1, b)}$. The number in the shared bracket must divide ${c2}$: ${b}$ does not, ${a}$ does. ${c2} = {a} \\cdot {par(o)}$, so $p = {a} {'+' if o > 0 else '-'} {abs(o)} = {k}$."),
             ("Эхний гурван гишүүнтийг задлаад, хоёр дахийн сул гишүүнтэй аль хаалт нь тохирохыг шалгаарай.", "Factor the first trinomial and see which of its brackets can fit the constant term of the second."),
             [same(f"(x+({a}))*(x+({b}))", sy(A1)), same(f"(x+({a}))*(x+({o}))", sy([1, k, c2])), f"Ne(Mod({abs(c2)}, {abs(b)}), 0)"])


@H.kind("multi-step", 3, [((3, 5), 14), ((1, 6), 22), ((2, 7), 26)])
def _(pq, d):
    p, q = pq
    f = lambda t: (t + p) * (t + q)
    k = next(t for t in range(1, 999) if f(t) % d == 0)
    pr = d // 2
    nx = next(t for t in range(k + 1, 999) if f(t) % d == 0)
    one = next(t for t in range(1, 99) if (t + p) % d == 0)
    hv = next((t for t in range(1, k) if f(t) % pr == 0), None)
    same_par = (q - p) % 2 == 0
    par_ = (f"Хоёр хаалт хоёулаа тэгш эсвэл хоёулаа сондгой тул $n$ сондгой байна.", f"The two brackets are both even or both odd, so $n$ must be odd.") if same_par else ("Хаалтуудын нэг нь үргэлж тэгш тул үржвэр $2$-т хуваагдана.", "One of the brackets is always even, so the product is divisible by $2$.")
    cand = [t for t in range(1, nx + 1) if f(t) % pr == 0]
    cs = ",\\ ".join(map(str, cand)) + ",\\ \\ldots"
    return P(f"$n^2 + {p+q}n + {p*q}$ нь {W(d, 'dat')} хуваагдах хамгийн бага натурал тоо $n$-ийг олоорой.", f"Find the least natural number $n$ for which $n^2 + {p+q}n + {p*q}$ is divisible by ${d}$.",
             n(k), [(n(nx), "not-least", ("Хуваагдана, гэхдээ үүнээс бага $n$ бий.", "It is divisible, but there is a smaller $n$.")), (n(one), "one-factor", (f"Нэг хаалт дангаараа {W(d, 'dat')} хуваагдах албагүй. ${d} = 2 \\cdot {pr}$ үржигдэхүүнүүд хоёр хаалтад хуваарилагдаж болно.", f"One bracket does not have to be divisible by ${d}$ on its own. The factors of ${d} = 2 \\cdot {pr}$ may be shared between the brackets.")),
                    (n(hv) if hv else n(k - 1), "arith", (f"Энд үржвэр {W(pr, 'dat')} хуваагдана, харин $2$-т хуваагдахгүй.", f"Here the product is divisible by ${pr}$ but not by $2$.") if hv else (f"Энэ үед хаалтуудын аль нь ч {W(pr, 'dat')} хуваагдахгүй.", f"For this $n$ neither bracket is divisible by ${pr}$.")), (n(k + 1), "arith", ("Орлуулж шалгаарай.", "Put it in and check."))],
             (f"$n^2 + {p+q}n + {p*q} = (n + {p})(n + {q})$. ${d} = 2 \\cdot {pr}$ тул нэг хаалт {W(pr, 'dat')} хуваагдана: $n = {cs}$. {par_[0]} Хамгийн бага нь $n = {k}$: ${k+p} \\cdot {k+q} = {f(k)} = {d} \\cdot {f(k)//d}$.", f"$n^2 + {p+q}n + {p*q} = (n + {p})(n + {q})$. As ${d} = 2 \\cdot {pr}$, one of the brackets is divisible by ${pr}$: $n = {cs}$. {par_[1]} The least is $n = {k}$: ${k+p} \\cdot {k+q} = {f(k)} = {d} \\cdot {f(k)//d}$."),
             (f"Гурван гишүүнтийг задлаад, {W(d, 'acc')} анхны тоонуудын үржвэр болгоорой.", f"Factor the trinomial, and write ${d}$ as a product of primes."),
             [same(f"(n+{p})*(n+{q})", f"n**2+{p+q}*n+{p*q}"), f"Eq(Mod({f(k)}, {d}), 0)", *[f"Ne(Mod({f(t)}, {d}), 0)" for t in range(1, k)]])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооцоо эхлэхээс өмнө бүтцийг нь ажиглаарай.", "Look at the structure before you calculate."),
         ("Олон гишүүнтийн адилтгалыг шинэ нөхцөлд өөрөө олж хэрэглэх.", "Find and use a polynomial identity in a new situation by yourself."),
         ("Тоог үсгээр сольж үзээрэй. Адилтгал нь том тооцоог богино болгодог.", "Try writing a letter for a number. An identity turns a long calculation into a short one."))


@Z.kind("figure", 4, [(20,), (16,), (19,)])
def _(N):
    v = sum((-1) ** (N - t) * t * t for t in range(1, N + 1))
    assert v == N * (N + 1) // 2
    pts, objs = {"o": (0, 0)}, []
    for t in range(N, 0, -1):
        pts |= {f"a{t}": (t, 0), f"b{t}": (t, t), f"c{t}": (0, t)}
        objs.append(polygon("o", f"a{t}", f"b{t}", f"c{t}", fill=True if (N - t) % 2 == 0 else "paper"))
    end = f"{'+ (2^2 - 1^2)' if N % 2 == 0 else '+ (3^2 - 2^2) + 1^2'}"
    lst = "2 + 1" if N % 2 == 0 else "3 + 2 + 1"
    sm = f"{N} + {N-1} + {N-2} + {N-3} + \\ldots + {lst}"
    return P(f"Нэг ерөнхий оройтой, талууд нь $1,\\ 2,\\ 3,\\ \\ldots,\\ {N}$ см байх квадратуудыг дотор дотор нь зурж, зурагт үзүүлснээр нэг алгасан тууз будав. Хамгийн гаднах тууз будагтай. Будсан хэсгийн нийт талбайг олоорой.",
             f"Squares with sides $1,\\ 2,\\ 3,\\ \\ldots,\\ {N}$ cm share one corner and lie one inside another. Every second strip between them is shaded as in the figure, starting with the outermost strip. Find the total shaded area.",
             u(v, "см²", "cm²"), [(u(Q(N * N, 2), "см²", "cm²"), "guess-half", ("Том квадратын яг хагас гэж үзжээ. Будсан тууз бүр дотор талынхаа цагаан туузнаас том.", "This takes exactly half of the large square. Each shaded strip is larger than the white one inside it.")), (u(v - N, "см²", "cm²"), "arith", ("Нэг нэмэгдэхүүнийг орхижээ. Нийлбэрт хамгийн том тал ч орно.", "One term is missing. The longest side is in the sum too.")), (u(N * N - v, "см²", "cm²"), "wrong-part", ("Энэ нь будаагүй хэсгийн талбай.", "That is the area that is not shaded.")), (u(2 * v, "см²", "cm²"), "arith", ("Дараалсан тоонуудын нийлбэрийн томьёонд $2$-т хуваах үйлдлийг орхижээ.", "The division by $2$ in the formula for the sum of consecutive numbers was left out."))],
             (f"Будсан туузнууд: $({N}^2 - {N-1}^2) + ({N-2}^2 - {N-3}^2) + \\ldots {end}$. Квадратын ялгавар бүрд хоёр талын зөрүү $1$ тул тууз бүрийн талбай нь хоёр талын нийлбэр. Нийт ${sm} = \\frac{{{N} \\cdot {N+1}}}{{2}} = {v}$ см².",
              f"The shaded strips are $({N}^2 - {N-1}^2) + ({N-2}^2 - {N-3}^2) + \\ldots {end}$. In each difference of squares the two sides differ by $1$, so the area of a strip is the sum of the two sides. In all ${sm} = \\frac{{{N} \\cdot {N+1}}}{{2}} = {v}$ cm²."),
             ("Нэг будсан туузны талбайг квадратын ялгавраар бичээд задлаарай.", "Write the area of one shaded strip as a difference of squares and factor it."),
             [f"Eq({' + '.join(f'({(-1) ** (N - t)})*{t}**2' for t in range(1, N + 1))}, {v})"], fig=geo_fig(pts, objs, height=200))


@Z.kind("reverse", 4, [(3, 2), (-2, 3), (5, -1)])
def _(a, b):
    f = mul([1, a, b], [1, a, b])
    w = lambda s, t: f"$({s},\\ {t})$"
    return P(f"${pol([*f[:3], 0, 0])} + px + q$ нь ямар нэг олон гишүүнтийн бүтэн квадрат. $(p,\\ q)$ хосыг олоорой.", f"${pol([*f[:3], 0, 0])} + px + q$ is the square of some polynomial. Find the pair $(p,\\ q)$.",
             w(f[3], f[4]), [(w(-f[3], f[4]), "sign", ("$p$-ийн тэмдэг буруу. $x$ агуулсан гишүүн нь $2 \\cdot ax \\cdot b$.", "The sign of $p$ is wrong. The $x$ term is $2 \\cdot ax \\cdot b$.")), (w(a * b, f[4]), "middle-not-doubled", ("$x$ агуулсан гишүүн хоёр удаа гарна.", "The $x$ term comes up twice.")), (w(f[1] * f[2], f[2] ** 2), "arith", ("$x^2$-ийн коэффициент нь $b$ биш, $a^2 + 2b$.", "The coefficient of $x^2$ is not $b$ but $a^2 + 2b$.")), (w(a * f[2], Q(f[2], 2) ** 2) if f[2] % 2 == 0 else w(f[1], 1), "arith")],
             (f"$(x^2 + ax + b)^2 = x^4 + 2ax^3 + (a^2 + 2b)x^2 + 2abx + b^2$. $2a = {f[1]}$ тул $a = {a}$. ${a*a} + 2b = {f[2]}$ тул $b = {b}$. Иймд $p = 2ab = {f[3]}$, $q = b^2 = {f[4]}$.", f"$(x^2 + ax + b)^2 = x^4 + 2ax^3 + (a^2 + 2b)x^2 + 2abx + b^2$. From $2a = {f[1]}$ we get $a = {a}$, and from ${a*a} + 2b = {f[2]}$ we get $b = {b}$. So $p = 2ab = {f[3]}$ and $q = b^2 = {f[4]}$."),
             ("Дөрвөн зэргийн олон гишүүнт нь $x^2 + ax + b$ гурван гишүүнтийн квадрат байна.", "The polynomial of degree four is the square of a trinomial $x^2 + ax + b$."),
             [same(f"(x**2+({a})*x+({b}))**2", sy(f))])


@Z.kind("multi-step", 5, [(20, 1), (30, 2), (25, 3)])
def _(k, j):
    N = 10 ** k - j
    s = sum(map(int, str(N * N)))
    sm = 10 ** 3 - j
    last = 10 - j
    show = f"\\underbrace{{99 \\ldots 9{last if j > 1 else ''}}}"
    word = (f"${k}$ ширхэг $9$ цифрээр бичигдсэн натурал тоог $N$ гэе.", f"Let $N$ be the natural number written with ${k}$ digits, all of them $9$.") if j == 1 else (f"$N$ натурал тооны сүүлийн цифр ${last}$, өмнөх ${k-1}$ цифр нь бүгд $9$.", f"The last digit of the natural number $N$ is ${last}$, and the ${k-1}$ digits before it are all $9$.")
    lead, tail = 10 - 2 * j, j * j  # 10^2k - 2j*10^k + j^2 = 99..9 lead 00..0 tail
    assert s == 9 * (k - 1) + lead + tail and tail < 10
    return P(f"{word[0]} $N^2$ тооны цифрүүдийн нийлбэрийг олоорой.", f"{word[1]} Find the sum of the digits of $N^2$.",
             n(s), [(n(9 * k if j > 1 else 81 * k), "digits-squared" if j == 1 else "arith", ("Цифр бүрийг тусад нь квадрат зэрэгт дэвшүүлж болохгүй.", "The digits cannot be squared one by one.") if j == 1 else ("Сүүлийн цифрийн нөлөөг тооцоогүй байна.", "The effect of the last digit is left out.")), (n(9 * (k - 1) + tail), "arith", (f"Эхний ${k-1}$ ширхэг $9$-ийн дараах цифрийг орхижээ.", f"The digit after the first ${k-1}$ nines is left out.")), (n(s + 9), "arith", ("$9$ цифр нэгээр олон тоологджээ. Жижиг тоогоор шалгаарай.", "One nine too many was counted. Check with a shorter number.")), (n(18 * k), "arith", ("$N^2$-ын бүх цифр $9$ биш.", "Not all the digits of $N^2$ are $9$."))],
             (f"$N = 10^{{{k}}} - {j}$ тул $N^2 = 10^{{{2*k}}} - {2*j} \\cdot 10^{{{k}}} + {tail}$. Энэ тоо ${k-1}$ ширхэг $9$, дараа нь ${lead}$, ${k-1}$ ширхэг $0$, эцэст нь ${tail}$ цифрээр бичигдэнэ. Нийлбэр нь $9 \\cdot {k-1} + {lead} + {tail} = {s}$.",
              f"$N = 10^{{{k}}} - {j}$, so $N^2 = 10^{{{2*k}}} - {2*j} \\cdot 10^{{{k}}} + {tail}$. It is written with ${k-1}$ digits $9$, then ${lead}$, then ${k-1}$ zeros and at the end ${tail}$. The sum is $9 \\cdot {k-1} + {lead} + {tail} = {s}$."),
             (f"Эхлээд ижил бүтэцтэй ${sm}^2$-ыг бодоод зүй тогтлыг хараарай.", f"First work out ${sm}^2$, which is built in the same way, and look for the pattern."),
             [f"Eq({N}**2, 10**{2*k} - {2*j}*10**{k} + {tail})", f"Eq({'+'.join(str(N * N))}, {s})"])


@Z.kind("figure", 5, [(4, 7), (5, 8), (3, 8)])
def _(a, b):
    c = a + b
    r = (-c + math.sqrt(c * c + 4 * a * b)) / 2
    assert abs((r + a) ** 2 + (r + b) ** 2 - c * c) < 1e-9 and math.isqrt(c * c + 4 * a * b) ** 2 != c * c + 4 * a * b
    assert abs((r + a) * (r + b) / 2 - a * b) < 1e-9
    fig = geo_fig({"A": (0, 0), "B": (r + b, 0), "C": (0, r + a)}, [seg("A", "B", f"r + {b}"), seg("A", "C", f"r + {a}"), seg("B", "C", c), {"kind": "angle", "at": "A", "from": "B", "to": "C", "right": True}], height=170)
    return P("Тэгш өнцөгт гурвалжны талуудыг зурагт см-ээр бичжээ. $r$-ийг олохгүйгээр гурвалжны талбайг олоорой.", "The sides of a right triangle are given in the figure, in centimetres. Find the area of the triangle without finding $r$.",
             u(a * b, "см²", "cm²"), [(u(Q(a * b, 2), "см²", "cm²"), "r-ignored", ("$r$-ийг тэг гэж үзжээ. Катетууд $r$-ээр урт.", "This takes $r$ as zero. The legs are longer by $r$.")), (u(2 * a * b, "см²", "cm²"), "half-forgotten", ("Энэ нь катетуудын үржвэр. $2$-т хуваана.", "That is the product of the legs. Divide it by $2$.")), (u(c * c // 2 if c * c % 2 == 0 else c * c, "см²", "cm²"), "wrong-operation", ("Гипотенузын квадрат нь талбай биш.", "The square of the hypotenuse is not the area."))],
             (f"Пифагорын теоремоор $(r + {a})^2 + (r + {b})^2 = {c}^2$. Эндээс $2r^2 + {2*c}r + {a*a + b*b} = {c*c}$ буюу $r^2 + {c}r = {a*b}$. Талбай $\\frac{{1}}{{2}}(r + {a})(r + {b}) = \\frac{{1}}{{2}}(r^2 + {c}r + {a*b}) = \\frac{{1}}{{2}}({a*b} + {a*b}) = {a*b}$ см².",
              f"By the Pythagorean theorem $(r + {a})^2 + (r + {b})^2 = {c}^2$. This gives $2r^2 + {2*c}r + {a*a + b*b} = {c*c}$, that is $r^2 + {c}r = {a*b}$. The area is $\\frac{{1}}{{2}}(r + {a})(r + {b}) = \\frac{{1}}{{2}}(r^2 + {c}r + {a*b}) = \\frac{{1}}{{2}}({a*b} + {a*b}) = {a*b}$ cm²."),
             ("Талбай ба Пифагорын теоремд хоёуланд нь орох нэг илэрхийллийг хайгаарай.", "Look for one expression that appears both in the area and in the Pythagorean theorem."),
             [f"Eq({c*c} - {a*a} - {b*b}, 2*{a*b})", same(f"(r+{a})*(r+{b}) - {a*b}", f"r**2+{c}*r"), same(f"(r+{a})**2+(r+{b})**2-{c}**2", f"2*(r**2+{c}*r-{a*b})")], fig=fig)


@Z.kind("multi-step", 4, [(3, [2, 4, 10, 82, 6562], 16), (2, [3, 5, 17, 257, 65537], 32), (5, [4, 6, 26, 626, 390626], 16)])
def _(b, V, e):
    pr = math.prod(V)
    assert pr == b ** e - 1
    s = " \\cdot ".join(big(v) for v in V)
    f = [f"({b}^{{{e // 2 ** i}}} + 1)".replace(f"{b}^{{1}}", str(b)) for i in range(len(V) - (b != 2), 0, -1)]
    f = [f"({b if 2 ** j == 1 else f'{b}^{{{2 ** j}}}'} + 1)" for j in range(len(V) - (0 if b == 2 else 1))]
    assert math.prod(b ** (2 ** j) + 1 for j in range(len(f))) * (b - 1) == pr
    start = f"({b} - 1)" + "".join(f)
    return P(f"${s} = {b}^n - 1$ тэнцэтгэлийг биелүүлэх натурал тоо $n$-ийг олоорой.", f"Find the natural number $n$ for which ${s} = {b}^n - 1$.",
             f"$n = {e}$", [(f"$n = {e // 2}$", "arith", (f"Сүүлийн үржигдэхүүн ${b}^{{{e//2}}} + 1$. Түүгээр үржүүлэхэд илтгэгч дахин хоёр дахин ихэснэ.", f"The last factor is ${b}^{{{e//2}}} + 1$. Multiplying by it doubles the exponent once more.")), (f"$n = {e - 1}$", "arith", ("Энэ нь зөвхөн нэмэх тэмдэгтэй хаалтууд дахь илтгэгчдийн нийлбэр. Эхний хоёр үржигдэхүүнээр шалгаж үзээрэй.", "This adds only the exponents in the brackets with a plus sign. Test the idea on the first two factors.")), (f"$n = {e * 2}$", "arith", ("Хоёр дахин авах алхмыг нэг илүү хийжээ.", "The exponent was doubled one time too many."))],
             (f"Үржвэрийг ${start}$ гэж бичнэ{'' if b != 2 else ', $2 - 1 = 1$'}. $({b} - 1)({b} + 1) = {b}^2 - 1$, $({b}^2 - 1)({b}^2 + 1) = {b}^4 - 1$ гэх мэтээр үржүүлбэл ${b}^{{{e}}} - 1$ гарна. $n = {e}$.", f"Write the product as ${start}${'' if b != 2 else ', where $2 - 1 = 1$'}. $({b} - 1)({b} + 1) = {b}^2 - 1$, then $({b}^2 - 1)({b}^2 + 1) = {b}^4 - 1$, and so on up to ${b}^{{{e}}} - 1$. So $n = {e}$."),
             (f"Үржигдэхүүн бүрийг {W(b, 'gen')} зэргээр илэрхийлээрэй. Эхний хоёрыг нь үржүүлбэл юу гарах вэ?", f"Write each factor with a power of ${b}$. What do the first two give?"),
             [f"Eq({'*'.join(map(str, V))}, {b}**{e} - 1)"])


PARTS = [A, B, C, D, E_, F_, G, H, Z]
